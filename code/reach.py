# last step: which tools get you a right person with a working email
import json,sys; sys.path[:0]=['.','check']
from score import R,C
BB=json.load(open('check/bb.json')); F={r['id']:r['email'] for r in map(json.loads,open('check/findymail.jsonl'))}
good=lambda i:bool(F.get(i)) and BB.get(F[i],{}).get('r') in('deliverable','risky')
if __name__=='__main__':
    O=[]
    for t,D in R.items():
        ok=[(d,i) for d,L in D.items() for i,s in L if s=='right']; rr=[(d,i) for d,i in ok if good(i)]
        O.append((len({d for d,_ in rr}),t,len(D),len({d for d,_ in ok}),len(rr)))
    print('tool'.ljust(14),'anyone named','right person','right + email','people you can email',sep=' | ')
    for a,t,f,k,n in sorted(O,reverse=True): print(t.ljust(14),f,k,a,n,sep=' | ')
