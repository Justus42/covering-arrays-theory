import json, itertools, time, sys, numpy as np
from scipy.sparse import csc_matrix
from scipy.optimize import linprog
from step import run_cand2
q,k,t=9,6,3
sp=dict((n,X) for n,X in json.load(open('species4.json')))
subs=list(itertools.combinations(range(k),t))
def pat(w): return [si*729 + w[S[0]]*81+w[S[1]]*9+w[S[2]] for si,S in enumerate(subs)]
for name in sys.argv[1:]:
    X=sp[name]; t0=time.time()
    C,_=run_cand2(X,q,k,t-1)
    hit=set(p for w in X for p in pat(w))
    need=[p for p in range(len(subs)*729) if p not in hit]; idx={p:i for i,p in enumerate(need)}
    rows=[];cols=[]
    for j,w in enumerate(C):
        for p in pat(w): rows.append(idx[p]); cols.append(j)
    A=csc_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(need),len(C)))
    r=linprog(np.zeros(len(C)),A_eq=A,b_eq=np.ones(len(need)),bounds=(0,None),method='highs-ipm',options={'time_limit':900,'presolve':True})
    print(name,len(C),'LP status',r.status,r.message[:60],f'{time.time()-t0:.1f}s',flush=True)
