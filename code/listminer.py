# ListMiner through its public API (https://listminer.com/docs/api), the way a customer uses it.
# usage: python3 listminer.py 6   (6 companies)   |   python3 listminer.py all
# You pay 2 tokens ($0.02) per person who comes back with an email. Job ids are saved first, so you can stop and start again without paying twice.
import json,os,sys,time,threading,collections,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
from titles import T,EXC
BASE=os.environ.get('LISTMINER_BASE','https://api.prod.cold-email.softwaredoes.com/api/v1').rstrip('/'); KEY=os.environ['LISTMINER_API_KEY']
JOBS,OUT='listminer/jobs.jsonl','listminer/answers.jsonl'; os.makedirs('listminer',exist_ok=True); lock=threading.Lock(); stop=threading.Event()
def http(method,path,body=None):
    q=urllib.request.Request(BASE+path,data=json.dumps(body).encode() if body else None,method=method,headers={'X-API-Key':KEY,'Content-Type':'application/json','User-Agent':'people-finder-test'})
    try: r=urllib.request.urlopen(q,timeout=90); return r.status,json.load(r),r.headers
    except urllib.error.HTTPError as e: return e.code,e.read()[:500].decode('utf8','replace'),e.headers
    except Exception as e: return 0,repr(e)[:300],{}
load=lambda f:[json.loads(l) for l in open(f)] if os.path.exists(f) else []
def save(f,r):
    with lock: open(f,'a').write(json.dumps(r)+'\n')
def collect(j):
    while not stop.is_set():
        s,r,h=http('GET',f"/batch/super/{j['job']}?wait_seconds=25")
        if s in(401,403): stop.set(); print('key refused',s); return
        if s!=200: time.sleep(float((h or {}).get('Retry-After') or 10)); continue
        if r['status'] in('COMPLETED','COMPLETED_WITH_ERRORS'):
            by={x['url'].split('//')[-1].strip('/').lower():x for x in r['results']}
            for k in j['ks']:
                if k in by: save(OUT,dict(k=k,job=j['job'],r=by[k]))
            print(len(j['ks']),'companies done, tokens',r.get('tokens_spent'),flush=True); return
        if r['status']=='FAILED': print('batch failed',j['job'],str(r.get('error'))[:200]); return
def send(x):
    niche,L=x
    while not stop.is_set():
        s,r,h=http('POST','/batch/super',dict(items=[dict(url='https://'+c['domain']+'/',company_name=c['name']) for c in L],sources=['LINKEDIN','TEAM_PAGE'],titles=T[niche][:10],exclude_titles=EXC[niche],people_per_company=3,team_people_per_site=3))
        if s==202: j=dict(job=r['job_id'],ks=[c['domain'] for c in L],t=time.time()); save(JOBS,j); return collect(j)
        if s==429: time.sleep(float(h.get('Retry-After') or 15)); continue
        stop.set(); print('stopped',s,str(r)[:300])
if __name__=='__main__':
    A=json.load(open('../data/companies.json')); n=sys.argv[1]; C=A if n=='all' else A[::len(A)//int(n)][:int(n)]
    done={r['k'] for r in load(OUT)}; fin={r['job'] for r in load(OUT)}; J=[j for j in load(JOBS) if j['job'] not in fin and time.time()-j['t']<86000]; busy={k for j in J for k in j['ks']}
    g=collections.defaultdict(list)
    for c in C:
        if c['domain'] not in done|busy: g[c['niche']].append(c)
    S=[(k,v[i:i+25]) for k,v in g.items() for i in range(0,len(v),25)]
    with ThreadPoolExecutor(5) as e: list(e.map(collect,J)); list(e.map(send,S))
    print(len(load(OUT)),'companies saved in',OUT)
