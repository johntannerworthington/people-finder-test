# Is this person right? One blind question per unique person: live LinkedIn profile first, then the company's own website and Google. The judge never sees which tool found them.
import hashlib,json,os,re,sys,collections; sys.path[:0]=['.','check']
from titles import T,EXC
C={c['domain']:c for c in json.load(open('../data/companies.json'))}
def load(f,k):
    D={}
    if os.path.exists(f):
        for l in open(f):
            r=json.loads(l)
            if f.endswith('li.jsonl') and r[k] in D and D[r[k]]['found'] and not r['found']: continue
            D[r[k]]=r
    return D
LI=load('check/li.jsonl','k'); FI=load('check/find.jsonl','id'); P=json.load(open('persons.json'))
pid=lambda p:p['domain']+'|'+re.sub('[^a-z* ]','',p['names'][0].lower())
def known():   # LinkedIn pages known to belong to each company
    K=collections.defaultdict(set); s=lambda u:(re.search(r'/company/([^/?#]+)',u or '') or [0,''])[1].lower()
    for d,c in C.items(): K[d].add(s(c.get('linkedin')))
    for l in (open('out/blitz.jsonl') if os.path.exists('out/blitz.jsonl') else []): r=json.loads(l); K[r['k']].add(s((r['j'] or {}).get('company_linkedin_url') if isinstance(r['j'],dict) else ''))
    for l in (open('out/icypeas.jsonl') if os.path.exists('out/icypeas.jsonl') else []):
        r=json.loads(l)
        for p in (r['j'].get('leads') or []) if isinstance(r['j'],dict) else []:
            if r['k'] in (p.get('lastCompanyWebsite') or ''): K[r['k']].add(s(p.get('lastCompanyUrl')))
    return {d:v-{''} for d,v in K.items()}
KN=known()
SYS='''You check whether a person works at a target company TODAY. You get the target company and evidence: numbered current and past positions from the person's live LinkedIn profile, and/or website and Google snippets.
Each item is one person. For each give {"n":item number,"works":"yes|left|never|unclear","at":[numbers of the CURRENT positions that are at the target company],"title":"<only when there is no LinkedIn profile: their current job title at the target company, copied from the evidence, or empty>"}
- yes: a current position (Present) is at the target company. Accept a shorter or longer form of the name, the brand name, or a parent, subsidiary or office of the same group. [SAME PAGE] means that position links to the company's own LinkedIn page. A different company that only shares a common word is not the target: compare the trade, the country and the rest of the name. Most targets are US companies; a same-named company in another trade or country is not the target. If the person's own surname is in the target's name and they do that work under their own practice, that is yes.
- With no LinkedIn profile: the company's own website naming the person in a current role is yes (a staff or attorney page about them, a team list, a role next to their name). A Google result clearly naming the person in a current role at this company is yes. A review, a customer quote, or old news about a former role is not.
- left: the target company appears only as a past position. never: the person works elsewhere and the target does not appear. unclear: only when the evidence really does not settle it; make the most likely call a careful researcher would.'''
def ev(p):
    E=[]; PL=[]; S=[k for k in p['li']]+[x[0].lower() for x in (FI.get(pid(p)) or {}).get('li',[]) if x[0]]
    for k in S[:3]:
        r=LI.get(k)
        if not r or not r['found']: continue
        q=r['p']; pos=[]; seen=set()
        for x in (q['cur'] or [])+(q['exp'] or []):
            i=(x['position'],x['companyName']); 
            if i in seen: continue
            seen.add(i); sl=(re.search(r'/company/([^/?#]+)',x.get('companyLinkedinUrl') or '') or [0,''])[1].lower()
            now=(x.get('endDate') or 'Present')=='Present'; PL.append(dict(t=x['position'] or '',co=x['companyName'],now=now,same=bool(sl and sl in KN[p['domain']])))
            pos.append(f"{len(PL)}. {x['position'] or '(no title)'} at {x['companyName']}{' [SAME PAGE]' if sl and sl in KN[p['domain']] else ''}, {x.get('endDate') or 'Present'}, {x.get('duration') or ''}")
        E.append(f"LIVE LINKEDIN PROFILE: {q['name']} | headline: {q['headline']} | {q['loc']}\n"+'\n'.join(pos[:9]))
    f=FI.get(pid(p))
    if f and not E:
        for n,L in(('THE COMPANY WEBSITE',f.get('site')),('GOOGLE',f.get('google'))):
            if L: E.append(n+':\n'+'\n'.join(f"- {x['t']} | {x['u']} | {x['s']}" for x in L[:5]))
    return E,PL,[LI[k]['p']['headline'] for k in S[:3] if (LI.get(k) or {}).get('found')]
F='check/judge.jsonl'
if __name__=='__main__':
    import batch
    I=[]; X={}; R=[]
    for p in P:
        c=C[p['domain']]; E,PL,H=ev(p); X[pid(p)]=(p,E,PL,H)
        if E and not any(x['now'] and x['same'] for x in PL): I.append((pid(p),f"TARGET COMPANY: {c['name']} ({c['domain']}), {c['niche']}\nPERSON: {p['names'][0]}\n"+'\n'.join(E)))
    h=lambda i,t:i+'#'+hashlib.md5(t.encode()).hexdigest()[:8]; KEY={i:h(i,t) for i,t in I}; I=list({h(i,t):(h(i,t),t) for i,t in I}.values()); N=int(sys.argv[1]) if len(sys.argv)>1 else None
    batch.run(I[:N] if N else I,SYS,'check/works.jsonl','sonnet')
    W=load('check/works.jsonl','id')
    for i,(p,E,PL,H) in X.items():
        same=[x['t'] for x in PL if x['now'] and x['same']]; nm=C[p['domain']]['name'].lower()
        if not E: r=dict(works='unclear',titles=[],by='no evidence')
        elif same: r=dict(works='yes',titles=same+[x['t'] for x in PL if x['now'] and not x['same'] and x['co'] and x['co'].lower()==nm],by='rule')
        elif KEY.get(i) in W:
            q=W[KEY[i]]; at=[PL[k-1] for k in q.get('at') or [] if isinstance(k,int) and 0<k<=len(PL)]; w=q.get('works') if q.get('works') in('yes','left','never') else 'unclear'
            if PL and w=='yes' and not any(x['now'] for x in at): w='left' if at else 'unclear'
            r=dict(works=w,titles=[x['t'] for x in at if x['now']] if PL else [q.get('title') or ''],by='read')
        else: continue
        R.append(dict(id=i,src='linkedin' if PL or H else 'web' if E else 'none',head=H[:2],other=[x['t']+' at '+str(x['co']) for x in PL if x['now'] and x['t'] not in r['titles']][:4],npos=len(PL),**r))
    open(F,'w').write(''.join(json.dumps(r)+'\n' for r in R)); print(len(P),len(R),collections.Counter((r['src'],r['works'],r['by']) for r in R).most_common())
