import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import familie as F
import gegenprobe as G
p=11
H=[[pow(3,i,p) for i in range(5)],[pow(4,i,p) for i in range(5)],[1]*5]
S={(0,0,0)}|{(i*i%p,0,0) for i in range(1,p)}|{(0,2*i*i%p,0) for i in range(1,p)}
def enc(v):return sum(x*p**i for i,x in enumerate(v))
orbit={frozenset(enc(tuple(a*(x-y)%p for x,y in zip(v,s))) for v in S) for a in (1,2) for s in S}
sols,cnt=F.run(p,3,F.functionals(H,p))
got={frozenset([0]+s) for d,s in sols if d>1}
assert len(got)==len(orbit)==22 and got==orbit
assert G.count(H,p,3)==(65,43)
print('Pentagon H: 22 nonlinear normalized S = two translation classes under scalar 1,2; total 65, lines 43')
