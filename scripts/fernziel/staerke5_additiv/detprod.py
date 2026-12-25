import sys, itertools
p=int(sys.argv[1]); q=p*p
def inv(x): return pow(x,p-2,p)
def mdet(m): return (m[0]*m[3]-m[1]*m[2])%p
def minv(m):
    d=inv(mdet(m)); return ((m[3]*d)%p,(-m[1]*d)%p,(-m[2]*d)%p,(m[0]*d)%p)
def msub(a,b): return tuple((x-y)%p for x,y in zip(a,b))
res={}
for line in open(sys.argv[2]):
    head,rest=line.split(':'); g=list(map(int,rest.split())); cid=int(head.split()[0])
    S=[(v//p,v%p,g[v]//p,g[v]%p) for v in range(q)]
    vals=set()
    # A = infinity, B = beta
    for B in range(q):
        pr=1
        for c in range(q):
            if c!=B: pr=pr*mdet(msub(S[c],S[B]))%p
        vals.add(pr)
    # A = alpha finite: components become (s-alpha)^-1 and 0 (old infinity)
    for A in range(q):
        T=[minv(msub(S[c],S[A])) for c in range(q) if c!=A]+[(0,0,0,0)]
        for B in range(len(T)):
            pr=1
            for c in range(len(T)):
                if c!=B: pr=pr*mdet(msub(T[c],T[B]))%p
            vals.add(pr)
    res[cid]=vals
print(res)
