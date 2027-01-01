from itertools import combinations
from starter import starter

class F:
    def __init__(self,p):
        self.p=p;self.q=p*p
        self.d=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)
        self.inv=[0]+[self.pow(x,self.q-2) for x in range(1,self.q)]
    def add(self,x,y):
        p=self.p;return (x%p+y%p)%p+p*((x//p+y//p)%p)
    def neg(self,x):
        p=self.p;return -x%p+p*(-(x//p)%p)
    def sub(self,x,y):return self.add(x,self.neg(y))
    def mul(self,x,y):
        p=self.p;a,b=x%p,x//p;c,d=y%p,y//p
        return (a*c+self.d*b*d)%p+p*((a*d+b*c)%p)
    def pow(self,x,n):
        r=1
        while n:
            if n&1:r=self.mul(r,x)
            x=self.mul(x,x);n//=2
        return r
    def div(self,x,y):
        assert y
        return self.mul(x,self.inv[y])
    def sum(self,xs):
        v=0
        for x in xs:v=self.add(v,x)
        return v

def edge(j,k):return tuple(sorted((j,k)))

def maxholes(f,labels):
    J=sorted({x for e in labels for x in e})
    miss={j:set(range(f.q))-{labels[edge(j,k)] for k in J if k!=j} for j in J}
    assert set(map(len,miss.values()))=={2}
    common=set.intersection(*miss.values())
    # missing degrees even and moment identity
    counts=[sum(c in miss[j] for j in J) for c in range(f.q)]
    assert all(c%2==0 for c in counts)
    assert sum(counts)==2*(f.q-1)
    assert sum(1+c for c in counts)==3*f.q-2
    for j in J:
        vals=[labels[edge(j,k)] for k in J if k!=j]
        a,b=sorted(miss[j]);s=f.neg(f.sum(vals));s2=f.neg(f.sum(f.mul(v,v) for v in vals))
        assert s==f.add(a,b) and s2==f.add(f.mul(a,a),f.mul(b,b))
        disc=f.sub(f.mul(2,s2),f.mul(s,s))
        assert disc==f.mul(f.sub(a,b),f.sub(a,b))!=0
    return common, max(counts)

def room(f,st):
    q=f.q;A={};B={}
    for r in range(q):
        for x,y in st:
            a,b=f.add(x,r),f.add(y,r);e=edge(a,b)
            assert e not in A
            A[e]=r;B[e]=f.div(f.add(a,b),2)
        A[edge(r,q)]=r;B[edge(r,q)]=r
    J=list(range(1,q)) # remove 0 and infinity
    E=list(combinations(J,2))
    A={e:A[e] for e in E};B={e:B[e] for e in E}
    assert len(set(zip(A.values(),B.values())))==len(E)
    return A,B

def exact(f,A,B):
    J=sorted({x for e in A for x in e});s=f.sub;d=f.div;m=f.mul
    # all local rank at ordinary vertices, all triangle compatibility
    tri=badtri=0
    mismatchA=mismatchB=0
    r,t=J[:2];M={r:0,t:1};X={r:0,t:A[edge(r,t)]};Y={r:0,t:B[edge(r,t)]}
    for k in J[2:]:
        M[k]=d(s(A[edge(t,k)],A[edge(r,t)]),s(A[edge(t,k)],A[edge(r,k)]))
        X[k]=m(A[edge(r,k)],M[k]);Y[k]=m(B[edge(r,k)],M[k])
    distinct=len(set(M.values()))
    for j,k in combinations(J,2):
        mismatchA+=s(X[j],X[k])!=m(A[j,k],s(M[j],M[k]))
        mismatchB+=s(Y[j],Y[k])!=m(B[j,k],s(M[j],M[k]))
    for j,k,l in combinations(J,3):
        e1,e2,e3=(j,k),(j,l),(k,l)
        tri+=1
        badtri+=m(s(B[e1],B[e2]),s(A[e2],A[e3]))!=m(s(B[e2],B[e3]),s(A[e1],A[e2]))
    local=badlocal=0
    for j in J:
        for k,l,n in combinations([k for k in J if k!=j],3):
            e1,e2,e3=edge(j,k),edge(j,l),edge(j,n)
            local+=1
            badlocal+=m(s(B[e1],B[e2]),s(A[e1],A[e3]))==m(s(B[e1],B[e3]),s(A[e1],A[e2]))
    return distinct,mismatchA,mismatchB,badtri,tri,badlocal,local

def line_law(f,A,B):
    # Scalar maps: multiplying all values by w preserves F_p collinearity.
    J=sorted({x for e in A for x in e})
    count={e:0 for e in A}
    for j,k,l in combinations(J,3):
        e1,e2,e3=(j,k),(j,l),(k,l)
        ratio=f.div(f.sub(A[e2],A[e1]),f.sub(A[e3],A[e1]))
        yes=ratio<f.p and f.sub(B[e2],B[e1])==f.mul(ratio,f.sub(B[e3],B[e1]))
        if yes:
            for e in (e1,e2,e3):count[e]+=1
    hist={d:sum(v==d for v in count.values()) for d in sorted(set(count.values()))}
    bad=sum(v not in (f.p-3,f.p-2) for v in count.values())
    deficit=sum(f.p-2-v for v in count.values())*(f.p+1)
    target=(f.p+1)**2*((f.p-1)*(f.p-2)//2)
    return hist,bad,deficit,target

def rs(f,flip=False):
    # U_A,U_B axes; U_j=(j², 1/j, 1, j), j ∈ K*
    # multiplying columns by j gives (j³,1,j,j²): all four independent.
    # W= infinity: A(j,k)=j+k, B(j,k)= -1/(jk).
    # W= zero: A(j,k)= -jk, B(j,k)= (j+k)/(jk).
    E=list(combinations(range(1,f.q),2))
    if not flip:
        A={e:f.add(*e) for e in E};B={e:f.neg(f.inv[f.mul(*e)]) for e in E}
    else:
        A={e:f.neg(f.mul(*e)) for e in E};B={e:f.div(f.add(*e),f.mul(*e)) for e in E}
    assert len(set(zip(A.values(),B.values())))==len(E)
    return A,B

def main():
    for p in (3,5,7):
        f=F(p)
        for flip in (False,True):
            A,B=rs(f,flip)
            ma,ca=maxholes(f,A);mb,cb=maxholes(f,B)
            res=exact(f,A,B)
            assert res==(f.q-1,0,0,0,res[4],0,res[6])
            assert (len(ma),len(mb))==((1,0) if flip else (0,1))
            law=line_law(f,A,B)
            assert law[1]==0 and law[2]==law[3]
            print('RS',p,flip,'max',sorted(ma),sorted(mb),'maxdegrees',ca+1,cb+1,'test',res,'line_law',law,flush=True)
        st,nodes=starter(p)
        print('starter',p,nodes,st,flush=True)
        if st is None:continue
        A,B=room(f,st)
        ma,ca=maxholes(f,A);mb,cb=maxholes(f,B)
        res=exact(f,A,B)
        assert not ma and not mb and res[3]>0 and res[5]>0
        print('room',p,'max',sorted(ma),sorted(mb),'maxdegrees',ca+1,cb+1,'test',res,'line_law',line_law(f,A,B),flush=True)
        # One complete scalar pseudo-arc side, plus orthogonal Room colouring.
        C,_=rs(f,False)
        assert len(set(zip(C.values(),A.values())))==len(C)
        mc,cc=maxholes(f,C)
        mh,ch=maxholes(f,A)
        hybrid=exact(f,C,A)
        assert not mc and not mh and hybrid[0]==f.q-1 and hybrid[1]==0 and hybrid[2]>0 and hybrid[3]>0
        print('hybrid',p,'max',sorted(mc),sorted(mh),'maxdegrees',cc+1,ch+1,'test',hybrid,'line_law',line_law(f,C,A),flush=True)
if __name__=='__main__':main()
