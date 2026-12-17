# turn every raw answer into rows: tool, company, name, title, linkedin, company on profile. First 3 after the excludes.
import json,os,re,glob,collections
from titles import T as TT,EXC
C={c['domain']:c for c in json.load(open('../data/companies.json'))}
def raw(t): return {r['k']:r for r in map(json.loads,open(f'out/{t}.jsonl'))}
j2=lambda *a:' '.join(x for x in a if x)
def cur(L):
    L=L or []; return next((x for x in L if x.get('is_current') or x.get('current') or x.get('job_is_current')),L[0] if L else {}) 
def rows(t,j):
    if not isinstance(j,(dict,list)): return []
    if t=='leadsforge': return [(j2(p.get('firstName'),p.get('lastName')),p.get('jobTitle'),'',(p.get('company') or {}).get('domain')) for p in j.get('leads') or []]
    if t=='dropleads': return [(p['fullName'],p.get('title'),p.get('linkedinUrl'),p.get('companyName')) for p in (j.get('data') or {}).get('leads') or []]
    if t=='apollo': return [(j2(p.get('first_name'),p.get('last_name_obfuscated')),p.get('title'),'',(p.get('organization') or {}).get('name')) for p in j.get('people') or []]
    if t=='crawl4ai': return [((p.get('person') or p).get('name'),(p.get('person') or p).get('title') or (p.get('insight') or {}).get('title'),(p.get('person') or p).get('linkedin_url') or (p.get('person') or p).get('linkedin'),(p.get('company') or {}).get('name')) for p in j.get('data') or []]
    if t=='hunter': return [(j2(p.get('first_name'),p.get('last_name')),p.get('position_raw') or p.get('position'),p.get('linkedin'),'') for p in (j.get('data') or {}).get('emails') or [] if p.get('last_name')]
    if t=='crustdata': return [(p['basic_profile'].get('name'),p['basic_profile'].get('current_title'),((p.get('social_handles') or {}).get('professional_network_identifier') or {}).get('profile_url'),'; '.join(x.get('name') or '' for x in ((p.get('experience') or {}).get('employment_details') or {}).get('current') or [])) for p in j.get('profiles') or []]
    if t=='datalegion': return [(p['person'].get('full_name'),p['person'].get('job_title'),p['person'].get('linkedin_url'),p['person'].get('company_name')) for p in j.get('matches') or []]
    if t=='oceanio': return [(p.get('name'),p.get('jobTitle'),p.get('linkedinUrl'),p.get('domain')) for p in j.get('people') or []]
    if t=='findymail': return [(p.get('name'),p.get('jobTitle'),p.get('linkedinUrl'),p.get('companyName')) for p in (j if isinstance(j,list) else [])]
    if t in('descovo','fiber'): return [(p.get('name'),(p.get('current_job') or {}).get('title'),p.get('url'),(p.get('current_job') or {}).get('company_name')) for p in ((j.get('data') or j.get('output') or {}).get('data') or [])]
    if t=='contactout': x=j.get('profiles') or {}; return [(p.get('full_name'),p.get('title'),u,(p.get('company') or {}).get('name')) for u,p in (x.items() if isinstance(x,dict) else [])]
    if t=='leadmagic': return [(p.get('full_name') or p.get('contact_full_name') or j2(p.get('contact_first_name') or p.get('first_name'),p.get('contact_last_name') or p.get('last_name')),p.get('job_title') or p.get('contact_job_title') or p.get('title'),p.get('contact_linkedin_url'),p.get('company_name')) for p in j.get('people') or []]
    if t=='companyenrich': return [(p.get('name'),p.get('position'),((p.get('socials') or {}).get('linkedin_url')),'') for p in j.get('items') or []]
    if t=='lusha': return [(j2(p.get('firstName'),p.get('lastName')),(p.get('jobTitle') or {}).get('title'),'',(p.get('company') or {}).get('name')) for p in j.get('results') or []]
    if t=='pdl': return [(p.get('full_name'),p.get('job_title'),p.get('linkedin_url'),p.get('job_company_name')) for p in j.get('data') or []]
    if t=='leadocean': return [(p['profile_data'].get('profile_full_name'),(p.get('job_data') or {}).get('job_title') or p['profile_data'].get('profile_headline'),p['profile_data'].get('profile_url'),(p.get('company_data') or {}).get('company_name')) for p in j.get('data') or []]
    if t=='wiza': return [(p.get('full_name'),p.get('job_title'),p.get('linkedin_url'),p.get('job_company_website') or p.get('job_company_name')) for p in j.get('profiles') or []]
    if t=='quickenrich': return [(j2(p.get('first_name'),p.get('last_name')),p.get('title'),'' if p.get('employee_linkedin')=='N/A' else p.get('employee_linkedin'),p.get('company_name')) for p in j.get('data') or []]
    if t=='getleads': return [(p.get('full_name'),p.get('current_title'),p.get('linkedin_url'),p.get('company_name')) for p in j.get('contacts') or []]
    if t=='aiark': return [(p['profile'].get('full_name'),p['profile'].get('title'),(p.get('link') or {}).get('linkedin'),((p.get('company') or {}).get('summary') or {}).get('name')) for p in j.get('content') or []]
    if t=='icypeas': return [(j2(p.get('firstname'),p.get('lastname')),p.get('lastJobTitle'),p.get('profileUrl'),p.get('lastCompanyName')) for p in j.get('leads') or []]
    if t=='prospeo': return [(p['person'].get('full_name'),p['person'].get('current_job_title'),p['person'].get('linkedin_url'),(p.get('company') or {}).get('name')) for p in j.get('results') or []]
    if t=='blitz': return [(p['person'].get('full_name'),next((x.get('job_title') for x in p['person'].get('experiences') or [] if x.get('job_is_current') and x.get('company_linkedin_url','')==j.get('company_linkedin_url')),cur(p['person'].get('experiences')).get('job_title')),p['person'].get('linkedin_url'),'') for p in j.get('results') or []]
T10=lambda c:TT[c['niche']][:10]
def build():
    R=[]
    for f in sorted(glob.glob('out/*.jsonl')):
        t=f[4:-6]
        for d,r in raw(t).items():
            c=C[d]; bad=re.compile(r'\b('+'|'.join(EXC[c['niche']])+r')',re.I); k=0; seen=set()
            for n,ti,li,co in (rows(t,r['j']) if r['s']==200 else []):
                if not n or n.lower() in seen or (ti and bad.search(ti)): continue
                seen.add(n.lower()); R.append(dict(tool=t,domain=d,name=n.strip(),title=ti or '',li=li or '',co=co or '')); k+=1
                if k==3: break
    def take(tool,d,L):
        bad=re.compile(r'\b('+'|'.join(EXC[C[d]['niche']])+r')',re.I); seen=set(); k=0
        for n,ti,li,co in L:
            if not n or n.lower() in seen or (ti and bad.search(ti)): continue
            seen.add(n.lower()); R.append(dict(tool=tool,domain=d,name=n.strip(),title=ti or '',li=li or '',co=co or '')); k+=1
            if k==3: break
    for f in glob.glob('clay/raw_*.json'):
        d=f[9:-5]; j=json.load(open(f)); N=j['nodes']; N=N.values() if isinstance(N,dict) else N
        if d not in C: continue
        for x in N:
            nm=x.get('name') or x.get('nodeName'); P=((x.get('output') or x.get('outputs') or {}).get('result') or {}).get('people') or []
            if nm in('clay','surfe','forager','openmart'): take(nm,d,[(p.get('fullName') or p.get('full_name') or p.get('name'),p.get('jobTitle') or p.get('job_title') or p.get('title'),p.get('linkedInUrl') or p.get('linkedin_url') or p.get('url'),p.get('companyName') or p.get('org')) for p in P])
    if os.path.exists('listminer/answers.jsonl'):   # from listminer.py
        for d,r in {r['k']:r['r'] for r in map(json.loads,open('listminer/answers.jsonl'))}.items():
            if d in C: take('listminer',d,[(p.get('full_name'),p.get('position'),p.get('linkedin_url'),'') for p in r.get('results') or []])
    # to add another tool, write extra.json: [{tool,domain,name,title,li,co}]
    if os.path.exists('extra.json'): R+=json.load(open('extra.json'))
    return R
if __name__=='__main__':
    R=build(); json.dump(R,open('people.json','w')); by=collections.defaultdict(list)
    for r in R: by[r['tool']].append(r)
    for t,v in sorted(by.items(),key=lambda x:-len({r['domain'] for r in x[1]})): print(t.ljust(19),'companies',len({r['domain'] for r in v}),'people',len(v))
