import sys, itertools
sys.path.insert(0, sys.argv[1]); import planes
# --- planes: export flags data
out=open('planes.txt','w')
for name,lines in planes.all_planes(9).items():
    lines=[tuple(L) for L in lines]; pts=sorted({p for L in lines for p in L})
    assert len(lines)==91 and len(pts)==91
    # own axiom check
    for a,b in itertools.combinations(pts,2):
        assert sum(1 for L in lines if a in L and b in L)==1
    for L,M in itertools.combinations(lines,2): assert len(set(L)&set(M))==1
    out.write(f"{name}\n")
    for L in lines: out.write(' '.join(map(str,sorted(L)))+'\n')
out.close()
# --- GF(9) = F3[i]/(i^2+1); element a+b i -> 3a+b
def add(x,y): return 3*((x//3+y//3)%3)+(x%3+y%3)%3
def mul(x,y):
    a,b,c,d=x//3,x%3,y//3,y%3
    return 3*((a*c-b*d)%3)+(a*d+b*c)%3
def neg(x): return 3*((-(x//3))%3)+(-(x%3))%3
inv={x:y for x in range(1,9) for y in range(1,9) if mul(x,y)==1}
cols=[(1,x,mul(x,x)) for x in range(9)]+[(0,0,1)]
def det3(m):
    (a,b,c),(d,e,f),(g,h,i)=m
    t=lambda *z: mul(mul(z[0],z[1]),z[2])
    s=0
    for v in (t(a,e,i),t(b,f,g),t(c,d,h)): s=add(s,v)
    for v in (t(c,e,g),t(b,d,i),t(a,f,h)): s=add(s,neg(v))
    return s
for T in itertools.combinations(range(10),3): assert det3([cols[j] for j in T])!=0  # MDS
rel=open('rel.txt','w')
for S in itertools.combinations(range(10),4):
    # coefficients via Cramer: a_j = (-1)^j det(others)
    a=[]
    for j in range(4):
        d=det3([cols[S[k]] for k in range(4) if k!=j]); a.append(d if j%2==0 else neg(d))
    for r in range(3):
        s=0
        for j in range(4): s=add(s,mul(a[j],cols[S[j]][r]))
        assert s==0
    rel.write(' '.join(map(str,S))+' '+' '.join(map(str,a))+'\n')
rel.close()
open('gf.txt','w').write('\n'.join(' '.join(str(add(x,y)) for y in range(9)) for x in range(9))+'\n'+'\n'.join(' '.join(str(mul(x,y)) for y in range(9)) for x in range(9))+'\n')
print("ok")
