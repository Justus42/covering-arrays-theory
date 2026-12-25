# Verify the seven order-27 representatives: spread property (partition of F_3^6 \ 0), and
# identify the semifield plane: is there a component A such that, with A as x=0, the spread set is additive?
import itertools, sys
p=3
def mat(v,g):
    rows=[v,g//27,g%27]
    return tuple(tuple((r//9,(r//3)%3,r%3)) for r in rows)
def mul(a,b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%3 for j in range(3)) for i in range(3))
def sub(a,b): return tuple(tuple((a[i][j]-b[i][j])%3 for j in range(3)) for i in range(3))
def det(a): return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))%3
def inv(a):
    d=det(a); assert d
    c=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            m=[[a[r][s] for s in range(3) if s!=j] for r in range(3) if r!=i]
            c[i][j]=((-1)**(i+j))*(m[0][0]*m[1][1]-m[0][1]*m[1][0])
    return tuple(tuple((c[j][i]*d)%3 for j in range(3)) for i in range(3))
Z=((0,0,0),)*3
vecs=list(itertools.product(range(3),repeat=3))
for n,line in enumerate(open('reps27.txt'),1):
    g=list(map(int,line.split())); S=[mat(v,g[v]) for v in range(27)]
    seen=set()
    for s in S:
        for x in vecs:
            if x==(0,0,0): continue
            y=tuple(sum(x[k]*s[k][j] for k in range(3))%3 for j in range(3))
            assert (x,y) not in seen; seen.add((x,y))
    for y in vecs:
        if y!=(0,0,0): seen.add(((0,0,0),y))
    assert len(seen)==3**6-1
    # shear classes: component A such that the spread set relative to A=infinity is closed under addition
    shear=[]
    # A = infinity (index 27)
    setS=set(S)
    if all(tuple(tuple((a[i][j]+b[i][j])%3 for j in range(3)) for i in range(3)) in setS for a in S for b in S): shear.append(27)
    for A in range(27):
        T=[inv(sub(S[c],S[A])) for c in range(27) if c!=A]+[Z]
        setT=set(T)
        if all(tuple(tuple((a[i][j]+b[i][j])%3 for j in range(3)) for i in range(3)) in setT for a in T for b in T): shear.append(A)
    print("rep",n,"spread ok; shear classes:",shear)
