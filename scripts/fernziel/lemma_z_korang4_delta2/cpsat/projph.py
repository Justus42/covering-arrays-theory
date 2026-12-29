# projected pure 2-phantom along column k_0: Y in F_p^3 (=E/k_0), |Y|=p^2+2, y1=0,y2 given, y_i not in Y (tau=0)
# lines in direction d_b=(1,b,b^2) (b!=0): count 1+[y1 on]+[y2 on]; all affine planes: |Y cap P|-#{y_i in P} = 0 mod p
import itertools, sys
from ortools.sat.python import cp_model
p=int(sys.argv[1]); T=float(sys.argv[2]); tau=int(sys.argv[3]) if len(sys.argv)>3 else 0
pts=list(itertools.product(range(p),repeat=3)); idx={x:i for i,x in enumerate(pts)}
def normp(v):
    f=next(c for c in v if c); iv=pow(f,p-2,p); return tuple(c*iv%p for c in v)
norms=sorted({normp(u) for u in pts if any(u)})
dirs=[(1,b,b*b%p) for b in range(1,p)]
# orbits of y2 under (x1,x2,x3)->(l x1, l^2 x2, l^3 x3) and scalars
for g in range(2,p):
    if len({pow(g,k,p) for k in range(p-1)})==p-1: break
def act(v,l,s): return tuple(s*c*pow(l,i+1,p)%p for i,c in enumerate(v))
seen=set(); reps=[]
for v in pts:
    if v in seen: continue
    orb={act(v,pow(g,i,p),pow(g,j,p)) for i in range(p-1) for j in range(p-1)}
    seen|=orb; reps.append(v)
print("reps",len(reps),flush=True)
def solve(y2):
    y1=(0,0,0); ys=[y1,y2]
    m=cp_model.CpModel(); x=[m.NewBoolVar("") for _ in pts]
    if tau==0:
        for y in ys: m.Add(x[idx[y]]==0)
    elif tau==1:
        m.Add(x[idx[y1]]==1)
        if y2!=y1: m.Add(x[idx[y2]]==0)
    m.Add(sum(x)==p*p+2)
    for d in dirs:
        done=set()
        for w in pts:
            if w in done: continue
            line=[tuple((w[i]+s*d[i])%p for i in range(3)) for s in range(p)]
            done|=set(line)
            c=1+sum(1 for y in ys if y in line)
            m.Add(sum(x[idx[q]] for q in line)==c)
    for u in norms:
        for t in range(p):
            pl=[i for i,y in enumerate(pts) if sum(a*b for a,b in zip(u,y))%p==t]
            c=sum(1 for y in ys if sum(a*b for a,b in zip(u,y))%p==t)
            k=m.NewIntVar(0,p+1,"")
            m.Add(sum(x[i] for i in pl)-c==p*k)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=T; s.parameters.num_workers=4
    r=s.Solve(m); print("y2",y2,s.StatusName(r),round(s.WallTime(),1),flush=True)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE): print([pts[i] for i in range(len(pts)) if s.Value(x[i])],flush=True)
for y2 in reps: solve(y2)
