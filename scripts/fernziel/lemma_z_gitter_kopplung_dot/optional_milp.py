from itertools import product,combinations
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
import json,sys
def solve(q,k,mode,limit=15):
    pairs=list(combinations(range(4),2)); words=list(product(range(q),repeat=4)); N=len(words)
    maps={(i,j):list(range(k)) for i,j in pairs}
    if mode=='even':
        assert k%2==0
        for i,j in pairs:
            if i>0: maps[(i,j)]=[a^1 for a in range(k)]
    elif mode=='cyclic':
        for i,j in pairs:
            if i>0: maps[(i,j)]=[(a+1)%k for a in range(k)]
    a=[];b=[];lb=[];ub=[]
    for i,j in pairs:
        off=len(lb)
        for u,v in product(range(q),repeat=2):
            m=(q//2 if u<k and maps[(i,j)][u]==v else 1)
            lb.append(m);ub.append(m)
        for t,w in enumerate(words):
            a.append(off+q*w[i]+w[j]);b.append(t)
    for I in combinations(range(4),3):
        off=len(lb);lb.extend([0]*(q**3));ub.extend([1]*(q**3))
        for t,w in enumerate(words):
            a.append(off+q*q*w[I[0]]+q*w[I[1]]+w[I[2]]);b.append(t)
    mat=coo_matrix((np.ones(len(a)),(a,b)),shape=(len(lb),N)).tocsr()
    # Optional exploit a fixed disjoint crossing between vertices k=2, l=3 (zero-based axes)
    # when k>=4. F fixed (0,2); row fixed j=f_{1,3}^-1(2)=3, col fixed i=f_{0,2}^-1(0)=0.
    # Require empty chosen lines at crossing: F's unique word neither in that row nor col.
    mask=np.ones(N)
    if mode=='even' and k>=4:
        for t,w in enumerate(words):
            if w[2]==0 and w[3]==2 and (w[1]==3 or w[0]==0):
                mask[t]=0
    res=milp(np.zeros(N),integrality=np.ones(N),bounds=Bounds(np.zeros(N),mask),constraints=LinearConstraint(mat,lb,ub),
             options={'time_limit':limit, 'presolve':True})
    out={'q':q,'k':k,'mode':mode,'status':int(res.status)}
    if res.x is not None:
        x=(res.x>.5)
        assert np.all(mat@x>=lb) and np.all(mat@x<=ub)
        out['words']=[w for w,s in zip(words,x) if s]
    print(q,k,mode,res.status,len(out.get('words',[])),flush=True)
    return out
cases=[(4,1,'id'),(6,1,'id'),(8,1,'id'),(4,2,'even'),(6,2,'even'),(8,2,'even'),(6,4,'even'),(8,4,'even'),(10,4,'even'),(8,3,'cyclic'),(8,4,'id')]
out=[]
for case in cases:
    out.append(solve(*case))
    open('solver_out.json','w').write(json.dumps(out))
