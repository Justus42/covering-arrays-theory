# structured weighted Z: m=1_Y - 1_0 on F_p^3, every vertical line (dir e3) has m-mass 1,
# all affine planes mass = 0 mod p. 0 not in Y.
import itertools, sys
from ortools.sat.python import cp_model
p=int(sys.argv[1])
pts=list(itertools.product(range(p),repeat=3)); idx={x:i for i,x in enumerate(pts)}
norms=[]
for u in itertools.product(range(p),repeat=3):
    if u==(0,0,0): continue
    f=next(c for c in u if c); inv=pow(f,p-2,p)
    if tuple(c*inv%p for c in u)==u: norms.append(u)
m=cp_model.CpModel(); x=[m.NewBoolVar("") for _ in pts]
m.Add(x[idx[(0,0,0)]]==0)
for a in range(p):
    for b in range(p):
        m.Add(sum(x[idx[(a,b,c)]] for c in range(p)) == 1+(1 if (a,b)==(0,0) else 0))
for u in norms:
    for t in range(p):
        pl=[i for i,y in enumerate(pts) if sum(a*b for a,b in zip(u,y))%p==t]
        c=1 if t==0 else 0
        k=m.NewIntVar(0,p+1,"")
        m.Add(sum(x[i] for i in pl)-c==p*k)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=float(sys.argv[2]) if len(sys.argv)>2 else 600; s.parameters.num_workers=4
r=s.Solve(m); print(p,s.StatusName(r), s.WallTime())
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE): print([pts[i] for i in range(len(pts)) if s.Value(x[i])])
