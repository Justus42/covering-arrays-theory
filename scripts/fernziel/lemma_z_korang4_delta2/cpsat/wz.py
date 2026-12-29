import itertools, sys
from ortools.sat.python import cp_model
p=int(sys.argv[1]); neg=int(sys.argv[2]) if len(sys.argv)>2 else 1
pts=list(itertools.product(range(p),repeat=3))
idx={x:i for i,x in enumerate(pts)}
# normals up to scalar
norms=[]
for u in itertools.product(range(p),repeat=3):
    if u==(0,0,0): continue
    f=next(c for c in u if c)
    inv=pow(f,p-2,p)
    if tuple(c*inv%p for c in u)==u: norms.append(u)
m=cp_model.CpModel()
x=[m.NewBoolVar(f"x{i}") for i in range(len(pts))]
m.Add(x[idx[(0,0,0)]]==0)
if neg==2:
    z2=(1,0,0) ; m.Add(x[idx[z2]]==0)
    negs=[(0,0,0),z2]
else: negs=[(0,0,0)]
m.Add(sum(x)==p*p+len(negs))
for u in norms:
    for t in range(p):
        pl=[i for i,y in enumerate(pts) if sum(a*b for a,b in zip(u,y))%p==t]
        c=sum(1 for z in negs if sum(a*b for a,b in zip(u,z))%p==t)
        k=m.NewIntVar(0,p,"k")
        m.Add(sum(x[i] for i in pl)-c==p*k)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=600; s.parameters.num_workers=4
r=s.Solve(m); print(p,neg,s.StatusName(r))
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    S=[pts[i] for i in range(len(pts)) if s.Value(x[i])]; print(S)
