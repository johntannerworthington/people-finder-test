import json,collections,re,sys; sys.path[:0]=['.','check']
from judge import pid
C={c['domain']:c for c in json.load(open('../data/companies.json'))}; P=json.load(open('persons.json')); ST=json.load(open('check/status.json'))
R=collections.defaultdict(lambda:collections.defaultdict(list))
for p in P:
    s=ST.get(pid(p),{}).get('s','unconfirmed'); 
    if p.get('hidden') and s=='unconfirmed': s='hidden name'
    for t in p['tools']: R[t][p['domain']].append((pid(p),s))
if __name__=='__main__':
    out=[]
    for t,D in R.items():
        c=collections.Counter(s for L in D.values() for _,s in L); n=sum(c.values()); ok={d for d,L in D.items() if any(s=='right' for _,s in L)}; g=collections.Counter(C[d]['group'] for d in ok); k=n-c['unconfirmed']-c['hidden name']
        out.append((len(ok),t,len(D),n,round(100*c['right']/max(1,k)),dict(g),dict(c)))
    for o in sorted(out,reverse=True): print(*o)
