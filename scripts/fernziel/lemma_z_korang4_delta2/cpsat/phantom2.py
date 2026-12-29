# delta=2 layers of the normal curve with prescribed correction points z1=0, z2 (cases C, D')
import itertools, sys
from ortools.sat.python import cp_model
p=int(sys.argv[1]); T=float(sys.argv[2])
K=[(1,a,a*a%p,a**3%p) for a in range(p)]
def dot(u,w): return sum(x*y for x,y in zip(u,w))%p
def normp(v):
    f=next(c for c in v if c); inv=pow(f,p-2,p); return tuple(c*inv%p for c in v)
def ann(vecs):
    # basis of annihilator in F_p^4 by brute force
    sol=[u for u in itertools.product(range(p),repeat=4) if all(dot(u,v)==0 for v in vecs)]
    # pick basis
    B=[]
    for u in sol:
        if u==(0,0,0,0): continue
        span={tuple(sum(c*b[i] for c,b in zip(cs,B))%p for i in range(4)) for cs in itertools.product(range(p),repeat=len(B))}
        if u not in span: B.append(u)
    return B
pts=list(itertools.product(range(p),repeat=4)); idx={x:i for i,x in enumerate(pts)}
# orbit reps of PG(3,p) under PGL(2,p) (sym^3 action)
def act(g,v):
    # g=(a,b,c,d): t -> (a t + b)/(c t + d); action on cubic coefficient vectors via k_t mapping
    # use action on points via representation: k_t=(1,t,t^2,t^3) ~ (s^3, s^2 t, s t^2, t^3) homogeneous (s,t)
    a,b,c,d=g
    # (s,t)->(d s + c t?,...) build matrix M with M k_(s,t) = k_(g(s,t)), g(s,t)=(c t+d s, a t + b s)
    # monomials s^{3-i} t^i ; new s'= d s + c t, t'= b s + a t
    M=[[0]*4 for _ in range(4)]
    # coefficient of s^{3-j}t^j in s'^{3-i} t'^i
    from math import comb
    for i in range(4):
        # expand (d s + c t)^{3-i} (b s + a t)^i
        poly=[0]*4
        for k1 in range(3-i+1):  # t-power from first
            for k2 in range(i+1):
                coef=comb(3-i,k1)*pow(c,k1)*pow(d,3-i-k1)*comb(i,k2)*pow(a,k2)*pow(b,i-k2)
                poly[k1+k2]+=coef
        for j in range(4): M[i][j]=poly[j]%p
    return tuple(sum(M[i][j]*v[j] for j in range(4))%p for i in range(4))
gens=[(1,1,0,1),(0,1,1,0),(2 if p>2 else 1,0,0,1)]
# find primitive root for scaling gen
for gch in range(2,p):
    if len({pow(gch,k,p) for k in range(p-1)})==p-1: break
gens=[(1,1,0,1),(gch,0,0,1)]
P3=sorted({normp(v) for v in pts if any(v)})
seen=set(); reps=[]
for v in P3:
    if v in seen: continue
    orb={v}; st=[v]
    while st:
        x=st.pop()
        for g in gens:
            y=normp(act(g,x))
            if y not in orb: orb.add(y); st.append(y)
    seen|=orb; reps.append((v,len(orb)))
print("orbits",[(r,n) for r,n in reps],flush=True)
pairs=[(a,b) for a in range(p) for b in range(a+1,p)]
coset_forms={pr:ann([K[pr[0]],K[pr[1]]]) for pr in pairs}
def solve(z2,case):
    m=cp_model.CpModel(); x=[m.NewBoolVar("") for _ in pts]
    z1=(0,0,0,0)
    m.Add(x[idx[z1]]==0); m.Add(x[idx[z2]]==0)
    for pr in pairs:
        u1,u2=coset_forms[pr]
        cells={}
        for i,w in enumerate(pts): cells.setdefault((dot(u1,w),dot(u2,w)),[]).append(i)
        for key,lst in cells.items():
            c=1+((key==(dot(u1,z1),dot(u2,z1))))+((key==(dot(u1,z2),dot(u2,z2))))
            m.Add(sum(x[i] for i in lst)==c)
    for a in range(p):
        k=K[a]; done=set()
        for w in pts:
            if w in done: continue
            line=[tuple((w[i]+s*k[i])%p for i in range(4)) for s in range(p)]
            done|=set(line); m.AddAtMostOne(x[idx[y]] for y in line)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=T; s.parameters.num_workers=4
    r=s.Solve(m); print(case,z2,s.StatusName(r),round(s.WallTime(),1),flush=True)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        print([pts[i] for i in range(len(pts)) if s.Value(x[i])],flush=True)
solve((0,0,0,0),"D'")
for r,n in reps: solve(r,"C")
