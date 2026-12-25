# Sanity check of Lemma 1, Lemma D and the counting identities (section 3.3) on a concrete additive near-plane:
# N = quadratic polynomials over GF(9), evaluated at the 9 points t in GF(9) (conic minus the point at infinity).
import itertools
p=3
def add(a,b): return ((a[0]+b[0])%3,(a[1]+b[1])%3)
def mul(a,b): return ((a[0]*b[0]-a[1]*b[1])%3,(a[0]*b[1]+a[1]*b[0])%3)   # i^2 = -1
F=[(a,b) for a in range(3) for b in range(3)]
words={}
for c0,c1,c2 in itertools.product(F,repeat=3):
    w=tuple(add(add(c0,mul(c1,t)),mul(c2,mul(t,t))) for t in F)
    words[(c0,c1,c2)]=w
key=lambda c: c[0]+c[1]+c[2]            # coefficient vector in F_3^6
zeros=lambda w: tuple(i for i,x in enumerate(w) if x==(0,0))
cls={}                                   # hidden classes: words with exactly one zero, split into two subspaces
for i in range(9):
    W=[c for c,w in words.items() if zeros(w)==(i,)]
    assert len(W)==2*(9-1)
    # split: d lies in the class of c iff c+d is again a word with exactly this zero, or 0
    A=None
    for c in W:
        S={d for d in W if all((tuple(add(x,y) for x,y in zip(d,e)) in W) or d==tuple(((-x[0])%3,(-x[1])%3) for x in e) for e in [c])}
        S.add(c)
        if A is None: A=S
    B=set(W)-A
    for S in (A,B):
        assert len(S)==8
        for d in S:
            for e in S:
                s=tuple(add(x,y) for x,y in zip(d,e))
                assert s in S or s==((0,0),)*3
    cls[i]=(A,B)
print("Lemma 1: at each of the 9 positions the 16 words with exactly that zero form two subspaces of order 9: ok")
# thin 2h-dimensional subspace: sum of one class at 0 and one class at 1
thin=0
for X in cls[0]:
    for Y in cls[1]:
        D={tuple(add(x,y) for x,y in zip(d,e)) for d in X|{((0,0),)*3} for e in Y|{((0,0),)*3}}
        if all(len(zeros(words[c]))<=1 for c in D if c!=((0,0),)*3): thin+=1
print("Lemma D: thin sums among the four pairs of classes at positions 0,1:",thin)
# hyperplanes of N = F_3^6 and number of hidden classes contained
from collections import Counter
H=[]
for f in itertools.product(range(3),repeat=6):
    if any(f) and next(x for x in f if x)==1: H.append(f)
def val(f,c): return sum(a*b for a,b in zip(f,key(c)))%3
Hi=[[c for c,w in words.items() if w[i]==(0,0)] for i in range(9)]
dist=Counter()
for f in H:
    if any(all(val(f,c)==0 for c in Hi[i]) for i in range(9)): continue
    t=sum(all(val(f,c)==0 for c in S) for i in range(9) for S in cls[i])
    dist[t]+=1
q=9;theta=(q-1)//(p-1)
n=sum(dist.values());s1=sum(t*k for t,k in dist.items());s2=sum(t*(t-1)*k for t,k in dist.items())
print("hyperplanes:",n,"expected",theta*(q*q+1),"| sum t:",s1,"expected",2*q*q*theta,"| sum t(t-1):",s2,"expected",4*q*(q-1)*theta)
print("distribution of t:",dict(sorted(dist.items())),"expected {1:",theta*(q*q+1)-theta-theta*q*(q-1)//2,", 3:",theta*q*(q-1)//2,",",q,":",theta,"}")
