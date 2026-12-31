# Exact arithmetic and MR/W controls from the earlier own transport checker.

from itertools import product,combinations

def plus(a,b):return tuple((x+y)%p for x,y in zip(a,b))

def sub(a,b):return tuple((x-y)%p for x,y in zip(a,b))

def neg(a):return tuple(-x%p for x in a)

def scale(t,a):return tuple(t*x%p for x in a)

def det(a):return (a[0]*a[3]-a[1]*a[2])%p

def mm(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))

def inv(a):return scale(pow(det(a),-1,p),(a[3],-a[1],-a[2],a[0]))

def col(a,w):return tuple(sum(a[2*i+k]*w[k] for k in range(2))%p for i in range(2))

def fm(x,y):return ((x[0]*y[0]+N*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)

def fi(x):
    d=pow((x[0]*x[0]-N*x[1]*x[1])%p,-1,p)
    return (d*x[0]%p,-d*x[1]%p)

def fd(x,y):return fm(x,fi(y))

def field(x):return (x[0],x[1],N*x[1]%p,x[0])

def rankmod(H):
    A=[list(v) for v in H];r=0
    for j in range(len(A[0])):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];i=pow(A[r][j],-1,p)
        A[r]=[i*x%p for x in A[r]]
        for k in range(r+1,len(A)):
            c=A[k][j];A[k]=[(x-c*y)%p for x,y in zip(A[k],A[r])]
        r+=1
        if r==len(A):break
    return r

def blockrank(H):
    return rankmod([sum((list(x[(2*k):(2*k+2)])for x in row),[])for row in H for k in range(2)])

def edge_data(S,C):
    n=len(S);D=[];B=[]
    for c in C:
        d=[[None]*n for _ in range(n)];b=[[None]*n for _ in range(n)]
        for i,j in combinations(range(n),2):
            d[i][j]=d[j][i]=mm(sub(c[i],c[j]),inv(sub(S[j],S[i])))
            h=plus(c[i],mm(d[i][j],S[i]))
            assert h==plus(c[j],mm(d[i][j],S[j]))
            b[i][j]=b[j][i]=h
        D.append(d);B.append(b)
    return D,B

def exact_common_transport(S,C,D,B):
    n=len(S);count=0
    for s,charts in [(S,D),([inv(a)for a in S],B)]:
        for i,j in combinations(range(1,n),2):
            target=mm(sub(s[j],s[0]),inv(sub(s[i],s[0])))
            for d in charts:
                r=mm(inv(sub(d[0][j],d[i][j])),sub(d[0][i],d[i][j]))
                assert r==target;count+=1
        # exact (TH) on all edges to reconstruct from 0,1 is equivalent to above.
    return count

def check_rank(D,R,L):
    # k active families, k+2 visible columns; literal Fp block rank.
    i,j0,*right=L
    H=[[sub(D[r][i][j],D[r][i][j0])for j in right]for r in R]
    return blockrank(H)==2*len(R)

def check_pivots(S,C,D):
    # Change common visible anchor pair (i,k) to (i,j).
    # Read ratios via independently rebuilt residuals in the second chart.
    n=len(S);cnt=0
    i,k=0,1
    def residual(i,k,l,r):
        return sub(sub(C[r][l],C[r][i]),mm(mm(sub(C[r][k],C[r][i]),inv(sub(S[k],S[i]))),sub(S[l],S[i])))
    R=[[residual(i,k,l,r)for l in range(n)]for r in range(len(C))]
    for j in range(2,n):
        for l in range(2,n):
            if l==j:continue
            R2=[residual(i,j,l,r)for r in range(len(C))]
            E=mm(inv(sub(S[j],S[i])),sub(S[l],S[i]))
            for r in range(len(C)):
                assert R2[r]==sub(R[r][l],mm(R[r][j],E))
            for s in range(len(C)):
                z=mm(mm(R[s][j],E),inv(R2[s]))
                for r in range(len(C)):
                    if r==s:continue
                    a=mm(R[r][l],inv(R[s][l]));b=mm(R[r][j],inv(R[s][j]))
                    c=mm(R2[r],inv(R2[s]))
                    assert c==plus(a,mm(sub(a,b),z))
                    assert mm(inv(sub(a,b)),sub(c,a))==z
                    assert det(z) and det(plus(I,z))
                    cnt+=1
    return cnt

def rs_model(remove=None):
    # 5-dimensional extended RS over F_(p^2), T=(0,1,infty);
    # f(s)=s(s-1)(-y+xs)+t0(1-s)+t1 s+tinf(s^4-s).
    V=[x for x in F if x not in (Z,J0,remove)]
    S=[field(x)for x in V]
    C=[[field(neg(fi(x)))for x in V],
       [field(fi(sub(x,J0)))for x in V],
       [field(plus(plus(fm(x,x),x),J0))for x in V]]
    return S,C,V
