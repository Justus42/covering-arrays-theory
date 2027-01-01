from itertools import product, permutations, combinations
from fractions import Fraction as F
from collections import Counter
import math
from bp import block_words

def mask_spectrum(A,q,n):
    # For U subset of axes, squared norm of expectation onto U.
    # Möbius inversion gives the ANOVA mass.
    V=q**n
    e=[]
    for u in range(1<<n):
        ii=[i for i in range(n) if u>>i&1]
        C=Counter(tuple(x[i] for i in ii) for x in A)
        e.append(F(sum(c*c for c in C.values())*q**len(ii),V*V))
    for i in range(n):
        for u in range(1<<n):
            if u>>i&1:e[u]-=e[u^(1<<i)]
    assert min(e)>=0 and sum(e)==F(len(A),V)
    return e

def top_norm(A,q,n):
    return mask_spectrum(A,q,n)[-1]

def and_top(e,f,q,n):
    full=(1<<n)-1;b=F(q-2,q-1)
    return sum(e[i]*f[j]*b**((i&j).bit_count()) for i in range(full+1) for j in range(full+1) if i|j==full)

def union_top(e,q,n,k):
    # recursively combine complement covariance coefficients, using k^2 decomposition
    p=sum(e);m=len(e)-1;g=e[:];g[0]=(1-p)**2
    v=[F(0)]*len(e);v[0]=1
    a=F(1,q-1);b=1-a
    for _ in range(k):
        w=[F(0)]*len(e)
        for i,x in enumerate(v):
            if not x:continue
            for j,y in enumerate(g):
                if not y:continue
                both=i&j;union=i|j
                z=both
                while True:
                    w[union^z]+=x*y*a**z.bit_count()*b**(both^z).bit_count()
                    if not z:break
                    z=(z-1)&both
        v=w
    assert sum(v)==(1-p)**k
    return v[m]

def brute(q,n,A):
    e=mask_spectrum(A,q,n);p=sum(e);E=p-e[-1];ps=list(permutations(range(q)))
    k=0;tand=F(0);dc=F(0)
    for pp in product(ps,repeat=n):
        B={tuple(pp[i][x[i]] for i in range(n)) for x in A}
        C=A&B;D=A|B
        ec=F(len(C),q**n)-top_norm(C,q,n)
        ed=F(len(D),q**n)-top_norm(D,q,n)
        dc+=ec+ed-2*E
        tand+=top_norm(C,q,n);k+=1
    and_t=and_top(e,e,q,n);Eand=p*p-and_t
    assert tand/k==and_t
    assert dc/k==2*(p*p+Eand-2*p*E)
    assert union_top(e,q,n,2)==2*(1-2*p)*e[-1]+and_t # OR = f+g-fg
    print('exact group',q,n,k,'p',str(p),'E/p',str(E/p),'AND top',str(and_t),'cost increase',str(dc/k))

def blocker(q,n,A):
    return all(len({x[:i]+x[i+1:] for x in A})==len(A) for i in range(n)) and all(len({tuple(x[i] for i in I) for x in A})==q**(n-2) for I in combinations(range(n),n-2))
def excess(q,n,A,T,j,b):
    # free coordinates T triple, fix others b. j fixed inside T
    out=[-1]*q
    for x in A:
        if tuple(x[i] for i in range(n) if i not in T)==b:out[x[j]]+=1
    return out

def marginal_counter():
    q=2;n=4;words=list(product(range(q),repeat=n))
    arr=[]
    for mask in range(1<<(q**n)):
        if mask.bit_count()<q**(n-2):continue
        S={x for i,x in enumerate(words) if mask>>i&1}
        if blocker(q,n,S):arr.append(S)
    print('genuine binary blockers',len(arr),'size distribution',sorted(Counter(map(len,arr)).items()))
    count=0;demo=None
    for A in arr:
        for B in arr:
            if len(A)!=len(B):continue
            # join/meet on rows at equal size may fail
            for T in combinations(range(n),3):
                for b in product(range(q),repeat=n-3):
                    a=[excess(q,n,A,T,j,b) for j in T]
                    c=[excess(q,n,B,T,j,b) for j in T]
                    m=[sum(min(x,y) for x,y in zip(u,v)) for u,v in zip(a,c)]
                    assert all(min(u)>=0 for u in a+c)
                    if len(set(m))>1:
                        count+=1
                        if demo is None:demo=(sorted(A),sorted(B),T,b,a,c,m)
    assert demo and count
    print('same-size marginal meet failures',count,'explicit witness',demo)

def more():
    for s,b in ((2,2),(3,1),(4,1)):
        q=s*s;n=s*b
        A=set(block_words(s,b))
        e=mask_spectrum(A,q,n)
        p=sum(e);top=e[-1];t=and_top(e,e,q,n)
        assert t>=top**2*F(q-2,q-1)**n and t<=top**2*F(q-2,q-1)**n+ p*p-top**2
        k=math.ceil(1/p)
        # small exact powers only, calculate k copies using pair kernel powers via subset formula (log k)
        # direct recursion 2 copies and 4 copies as finite sanity, not massive rational for k~64.
        u=union_top(e,q,n,4);pd=1-(1-p)**4
        print('BP',q,n,len(A),'p',str(p),'E/p',str((p-top)/p),'AND E/p^2',f'{float(1-t/p**2):.7f}','OR4 centered loss',f'{float(1-u/(pd*(1-pd))):.7f}')
    # limiting centered loss at lambda=1; for larger q evaluate ideal top polynomial
    for q in (4,16,64,256,1024,4096):
        # ideal concentrated spectrum, p=1/q^3, k=q^3, binomial contributions l>=0;
        # use 40 terms; omitted mass bounded by 1/40! times a geometric sum.
        p=1/q**3;k=q**3;b=(1-p)**2
        # exact combinatorial identity for all terms; floating demonstration only
        t=b**k;v=0.
        for ell in range(1,41):
            t*= (k-ell+1)/ell*p/b
            if ell>k:break
            c=(1+(q-1)*(-1/(q-1))**ell)/q
            v+=t*(1-c)**q
        r=1-(1-p)**k
        print('ideal amplification q',q,'occupancy',f'{r:.7f}','centered loss',f'{1-v/(r*(1-r)):.7f}')
    l=1
    r=1-math.exp(-l)
    top=math.exp(-2*l)*(l+math.exp(-1)*(math.exp(l)-1-l))
    print('limit lambda=1 centered loss',f'{1-top/(r*(1-r)):.7f}')

if __name__=='__main__':
    brute(2,3,{x for x in product(range(2),repeat=3) if sum(x)%2==0})
    brute(3,3,{x for x in product(range(3),repeat=3) if sum(x)%3==0})
    marginal_counter()
    more()
