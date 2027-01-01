from itertools import combinations
from check import F,edge

def add(A,B,p):return tuple(tuple((a+b)%p for a,b in zip(x,y)) for x,y in zip(A,B))
def sub(A,B,p):return tuple(tuple((a-b)%p for a,b in zip(x,y)) for x,y in zip(A,B))
def mul(A,B,p):return tuple(tuple(sum(a*b for a,b in zip(r,c))%p for c in zip(*B)) for r in A)
def cols(*As):return tuple(tuple(x for a in row for x in a) for row in zip(*As))
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def rank(A,p):
    A=[list(x) for x in A];k=0
    for j in range(len(A[0])):
        t=next((i for i in range(k,len(A)) if A[i][j]%p),None)
        if t is None:continue
        A[k],A[t]=A[t],A[k];z=pow(A[k][j]%p,-1,p)
        A[k]=[z*x%p for x in A[k]]
        for i in range(k+1,len(A)):
            z=A[i][j];A[i]=[(a-z*b)%p for a,b in zip(A[i],A[k])]
        k+=1
        if k==len(A):break
    return k
def inv(A,p):
    n=len(A);B=[list(x+y) for x,y in zip(A,eye(n))]
    for j in range(n):
        t=next(i for i in range(j,n) if B[i][j]%p)
        B[j],B[t]=B[t],B[j];z=pow(B[j][j]%p,-1,p);B[j]=[z*x%p for x in B[j]]
        for i in range(n):
            if i==j:continue
            z=B[i][j];B[i]=[(a-z*b)%p for a,b in zip(B[i],B[j])]
    return tuple(tuple(r[n:]) for r in B)
def blocks(A):return A[:2],A[2:4],A[4:6],A[6:8]
def hermite(f):
    p=f.p;out=[]
    for b in range(1,(p+1)//2):
        for a in range(p):
            x=a+p*b
            out.append(tuple((f.pow(x,i)%p,f.pow(x,i)//p) for i in range(8)))
    for a in range(p):
        out.append(tuple((pow(a,i,p),0 if i==0 else i*pow(a,i-1,p)%p) for i in range(8)))
    out.append(tuple((int(i==6),int(i==7)) for i in range(8)))
    return out
def reg(f):
    p=f.p;out=[]
    for t in range(f.q):
        # multiplication maps for evaluation columns, basis of K over Fp
        out.append(tuple(r for i in range(4) for r in ((f.pow(t,i)%p,f.mul(f.pow(t,i),p)%p),(f.pow(t,i)//p,f.mul(f.pow(t,i),p)//p))))
    out.append(tuple((int(i==6),int(i==7)) for i in range(8)))
    return out

def verify(P,p,name):
    n=len(P);a,b,r,w=0,1,2,3
    T=inv(cols(P[a],P[b],P[r],P[w]),p);J=[j for j in range(n) if j not in (a,b,w)]
    X={};Y={};M={}
    for j in J:
        x,y,v,z=blocks(mul(T,P[j],p));u=inv(v,p)
        X[j]=mul(x,u,p);Y[j]=mul(y,u,p);M[j]=mul(z,u,p)
    A={};B={}
    for j,k in combinations(J,2):
        I=inv(sub(M[j],M[k],p),p)
        A[j,k]=mul(sub(X[j],X[k],p),I,p)
        B[j,k]=mul(sub(Y[j],Y[k],p),I,p)
    s=J[1];N=inv(sub(M[s],M[r],p),p)
    Frs=A[edge(r,s)]
    for k in J[2:]:
        mk=mul(inv(sub(A[edge(s,k)],A[edge(r,k)],p),p),sub(A[edge(s,k)],Frs,p),p)
        assert mk==mul(sub(M[k],M[r],p),N,p)
        assert mul(A[edge(r,k)],mk,p)==mul(sub(X[k],X[r],p),N,p)
        assert mul(B[edge(r,k)],mk,p)==mul(sub(Y[k],Y[r],p),N,p)
    tri=0
    for j,k,l in combinations(J,3):
        e1,e2,e3=edge(j,k),edge(j,l),edge(k,l)
        Q1=mul(sub(B[e1],B[e2],p),inv(sub(A[e1],A[e2],p),p),p)
        Q2=mul(sub(B[e2],B[e3],p),inv(sub(A[e2],A[e3],p),p),p)
        assert Q1==Q2
        tri+=1
    # For every triangle and each projective direction of W, compare
    # F_p-collinearity of its 3 edge cells with source collinearity.
    dirs=[((1,),(t,)) for t in range(p)]+[((0,),(1,))]
    def cat(A,B):return A+B
    def det(A):
        return (A[0][0]*A[1][1]-A[0][1]*A[1][0])%p
    invs={e:inv(sub(M[e[0]],M[e[1]],p),p) for e in A}
    C={e:cat(A[e],B[e]) for e in A}
    hits=0;cells=0
    for j,k,l in combinations(J,3):
        e1,e2,e3=edge(j,k),edge(j,l),edge(k,l)
        for w0 in dirs:
            v=mul(invs[e1],w0,p)
            r1=mul(sub(M[j],M[k],p),v,p);r2=mul(sub(M[j],M[l],p),v,p)
            source=det(cols(r1,r2))==0
            c1=mul(sub(C[e2],C[e1],p),w0,p);c2=mul(sub(C[e3],C[e1],p),w0,p)
            # If c1 != 0, collinearity iff any scalar in F_p takes it to c2.
            assert any(row[0] for row in c1)
            t=next(i for i,row in enumerate(c1) if row[0])
            r=c2[t][0]*pow(c1[t][0],-1,p)%p
            target=all((x[0]*r-y[0])%p==0 for x,y in zip(c1,c2))
            assert source==target
            hits+=source;cells+=1
    # Compare residual rank with direct 8x8 block rank for every 37th quadruple.
    tests=0
    for t,(j,k,l,m) in enumerate(combinations(J,4)):
        if t%37:continue
        e0,e1,e2=edge(j,k),edge(j,l),edge(j,m)
        R=cols(sub(A[e1],A[e0],p)+sub(B[e1],B[e0],p),sub(A[e2],A[e0],p)+sub(B[e2],B[e0],p))
        rr=rank(R,p);dr=rank(cols(P[j],P[k],P[l],P[m]),p)
        assert dr==rr+4==8
        tests+=1
    # gauge independent: matrices are not all in the same 2D affine carrier if Hermite
    v=list(A.values())[0]
    affine_rank=rank([tuple(x for row in sub(z,v,p) for x in row) for z in A.values()],p)
    print('matrix',name,p,'code_length',n,'ordinary',len(J),'triples',tri,'direct4',tests,'F_affine_rank',affine_rank,'triangle-directions',hits,cells,flush=True)

for p in (3,5,7):
    f=F(p)
    verify(reg(f),p,'RS')
    verify(hermite(f),p,'Hermite')
