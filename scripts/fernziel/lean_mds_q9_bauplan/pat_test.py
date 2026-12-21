# Je Spezies: Kandidatenzahl, Muster ohne Kandidat (trivialer Unmöglichkeitsbeleg), Zählschranken
import json, itertools, time
from step import run_cand2
q,k,t=9,6,3
sp=json.load(open('species4.json'))
subs=list(itertools.combinations(range(k),t))
def pat(w): return [si*729 + w[S[0]]*81+w[S[1]]*9+w[S[2]] for si,S in enumerate(subs)]
out=[]
for name,X in sp:
    C,_=run_cand2(X,q,k,t-1)
    hit=set(p for w in X for p in pat(w))
    cnt={}
    for w in C:
        for p in pat(w): cnt[p]=cnt.get(p,0)+1
    need=[p for p in range(len(subs)*729) if p not in hit]
    zero=sum(1 for p in need if p not in cnt)
    one=sum(1 for p in need if cnt.get(p,0)==1)
    out.append((name,len(C),zero,one))
    print(name,len(C),'ohne_kand',zero,'genau1',one,flush=True)
json.dump(out,open('pat_res.json','w'))
print('Spezies mit trivialem Beleg (Muster ohne Kandidat):',sum(1 for o in out if o[2]>0),'von',len(out))
