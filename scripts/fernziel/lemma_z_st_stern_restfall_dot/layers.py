from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import *
from functools import lru_cache

def near_w(p,d,h):
    assert 0<=h<=d and 2*d<p
    f=[t+h if t<h else t for t in range(p)]
    A=[(0,t,f[t]) for t in range(p)]
    if h:
        R=[(1,t,t%h) for t in range(d)]
    else:
        R=[(1,(t-1)%p,t) for t in range(d)]
    return A+R
def graph(K,W,p):
    S,C,_=geom(K,p)
    assert len(set(W))==len(W)
    assert all(len({dot(l,w,p) for w in W})==p for l in S)
    n=len(W); d=n-p; E=[0]*n
    for i,j in combinations(range(n),2):
        u=norm(difference(W[i],W[j],p),p)
        assert u not in K
        if C[u]:E[i]|=1<<j; E[j]|=1<<i
    B=comb(d+1,2)
    assert all(sum(comb(n,2) for n in Counter(dot(l,w,p) for w in W).values())<=B for l in S)
    assert sum(x.bit_count() for x in E)//2<=budget(p,d,C,len(S))
    return E
def graph_exact(E):
    n=len(E)
    @lru_cache(None)
    def alpha(S):
        if not S:return 0
        v=max((i for i in range(n) if S>>i&1),key=lambda i:(E[i]&S).bit_count())
        if not E[v]&S:return S.bit_count()
        T=S^(1<<v)
        return max(alpha(T),1+alpha(T&~E[v]))
    @lru_cache(None)
    def match(S):
        if not S:return 0
        v=min((i for i in range(n) if S>>i&1),key=lambda i:((E[i]&S).bit_count(),i))
        T=S^(1<<v)
        ans=match(T)
        N=E[v]&T
        while N and ans<S.bit_count()//2:
            b=N&-N;N^=b
            ans=max(ans,1+match(T^b))
        return ans
    F=(1<<n)-1
    return n-alpha(F),match(F)
def g_w(K,p,d):
    S,C,_=geom(K,p)
    Z=[x for x in points(p) if C[x]==0]
    assert Z
    z=Z[0]
    empty=[l for l in points(p) if dot(l,z,p)==0 and not any(dot(l,k,p)==0 for k in K)]
    assert len(empty)==1
    l=empty[0]; v=next(x for x in points(p) if x!=z and dot(l,x,p)==0)
    W=[tuple(c*a%p for a in z) for c in range(p)]+[tuple((a+c*b)%p for a,b in zip(v,z)) for c in range(d)]
    return W,z,v,l
def product_top(vals,d,p):
    # polynomial product (1-X*a) mod X^{d+1}
    h=[1]+[0]*d
    for a in vals:
        for j in range(d,0,-1):h[j]=(h[j]-a*h[j-1])%p
    return h
def powers(h,t,p):
    d=len(h)-1;s=[d%p]
    for k in range(1,t+1):
        a=sum(h[i]*s[k-i] for i in range(1,min(d,k-1)+1))
        if k<=d:a+=k*h[k]
        s.append(-a%p)
    return s
def all_forms(W,p,d,t,expected=None,others=None):
    fails=0; checked=0
    for u in product(range(p),repeat=3):
        vs=[dot(u,w,p) for w in W]
        G=product_top(vs,d,p)
        a=[sum(pow(x,n,p) for x in vs)%p for n in range(t+1)]
        b=powers(G,t,p)
        fails+=a!=b;checked+=1
        if expected is not None:
            # Expected linear factors; check all coefficients, not only moments.
            assert G==product_top([dot(u,w,p) for w in expected],d,p)
        if others is not None:
            # G factorization after separating the actual off-plane points;
            # verify in this concrete model by multiplying top coefficients.
            R,G0=others
            F=product_top([dot(u,w,p) for w in R],len(R),p)
            D=product_top([dot(u,w,p) for w in G0],len(G0),p)
            assert G==[sum(F[i]*D[j-i] for i in range(len(F)) if 0<=j-i<len(D))%p for j in range(d+1)]
    return checked,fails
if __name__=='__main__':
    for p in (11,13,17):
        K=near(p)
        for d in (2,3):
            for h in range(d+1):
                W=near_w(p,d,h)
                E=graph(K,W,p)
                a,b=graph_exact(E)
                assert a==b==d+h
                print('near',p,d,'h',h,'tau',a,'M',b,'edges',sum(x.bit_count() for x in E)//2)
            # h=d construction disproves unqualified high-moment assumption.
            N,F=all_forms(near_w(p,d,d),p,d,2*d+1)
            assert F>0
            print('near omitted hypothesis',p,d,'failed forms',F,'/',N)
        for name,K in [('grid',grid(p)),('two',two(p))]:
            for d in (2,3):
                W,z,v,l=g_w(K,p,d)
                E=graph(K,W,p);a,b=graph_exact(E)
                assert a==d
                # A second plane through the full safe line avoids every extra:
                u=next(x for x in points(p) if dot(x,z,p)==0 and dot(x,v,p)!=0)
                assert sum(dot(u,w,p)!=0 for w in W)==d
                N,F=all_forms(W,p,d,2*d,expected=W[p:],others=(W[p:],[]))
                assert F==0
                print('nonnear',p,name,d,'tau',a,'M',b,'all forms',N,'factor extraction r=d passes')
    # Negative control: duplicate one point by replacing an extra with a K-direction neighbor.
    p=11;K=near(p);W=near_w(p,2,2);W[-1]=(0,0,9)
    try:graph(K,W,p)
    except AssertionError:print('negative control B/G rejected')
    else:raise AssertionError('bad layer accepted')
