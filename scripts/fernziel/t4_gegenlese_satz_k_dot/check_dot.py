from itertools import product, combinations
from collections import Counter
from math import comb
from functools import reduce
from operator import or_

def bits(mask):
    while mask:
        l=mask&-mask
        yield l.bit_length()-1
        mask-=l

def mask(indices):
    return reduce(or_, (1<<i for i in indices), 0)

class Plane:
    def __init__(self,q,rows):
        self.q=q; self.rows=rows
        self.points=[mask(j*q+r[j] for j in range(q+1)) for r in rows]
        self.all=(1<<len(rows))-1
        self.touch=[mask(j for j,B in enumerate(self.points) if i!=j and (A&B).bit_count()==1) for i,A in enumerate(self.points)]
        self.inc=[mask(i for i,A in enumerate(self.points) if A>>u&1) for u in range(q*(q+1))]
        assert len(rows)==len(set(rows))==q**3
        assert all((A&B).bit_count()<=2 for A,B in combinations(self.points,2))
        for cols in combinations(range(q+1),3):
            assert len({tuple(r[j] for j in cols) for r in rows})==q**3

    def local(self,P):
        q=self.q; g=P//q; Z=self.inc[P]; ES=self.all^Z
        z=list(bits(Z)); e=list(bits(ES)); assert len(z)==q*q and len(e)==q*q*(q-1)
        pencils={(self.touch[c]|(1<<c))&Z for c in z}
        assert len(pencils)==q and sum(p.bit_count() for p in pencils)==q*q and reduce(or_,pencils)==Z
        for pencil in pencils:
            assert pencil.bit_count()==q
            assert all((pencil&self.inc[u]).bit_count()==1 for u in range(q*(q+1)) if u//q!=g)
            for c in bits(pencil): assert (self.touch[c]|(1<<c))&Z==pencil
            for E in e: assert (self.touch[E]&pencil).bit_count()==1
        counts=Counter(F1=len(pencils),F2=len(pencils)*len(e))
        for E,F in combinations(e,2):
            m=(self.touch[E]&self.touch[F]&Z).bit_count()
            same=self.rows[E][g]==self.rows[F][g]
            meet=(self.points[E]&self.points[F]).bit_count()
            if same: assert m==meet-1
            else: assert m<=2 and m%2==meet%2
            counts['F3']+=1
        # Independently add the rule-(3)/(4) moments within each parallel slice.
        groups={a:[E for E in e if self.rows[E][g]==a] for a in range(q) if a!=P%q}
        for a,L in groups.items():
            for E in L:
                h=[(self.touch[E]&self.touch[F]&Z).bit_count() for F in L if E!=F]
                assert sum(h)==q*(q-1)
                counts['R3sum']+=1
                for b,M in groups.items():
                    if a==b: continue
                    h=[(self.touch[E]&self.touch[F]&Z).bit_count() for F in M]
                    assert (sum(h),sum(v*v for v in h),sum(v%2 for v in h))==(q*q,2*q*q-q,q)
                    counts['R4moments']+=1
        for c in z:
            B=self.touch[c]&ES
            assert B.bit_count()==q*(q-1)
            counts['Va']+=1
            for u in range(q*(q+1)):
                if u//q!=g:
                    assert (B&self.inc[u]).bit_count()==q-1
                    counts['Vd']+=1
        for c,d in combinations(z,2):
            if (self.points[c]&self.points[d]).bit_count()==2:
                assert (self.touch[c]&self.touch[d]&ES).bit_count()==q-1
                counts['Vb']+=1
        for c,d,f in combinations(z,3):
            A,B,C=[self.points[i] for i in (c,d,f)]
            if all((U&V).bit_count()==2 for U,V in ((A,B),(A,C),(B,C))) and (A&B&C).bit_count()==1:
                assert (self.touch[c]&self.touch[d]&self.touch[f]&ES).bit_count()==1
                counts['Vc']+=1
        return counts

    def oval(self,P,K,require_arc):
        q=self.q; Z=self.inc[P]; ES=self.all^Z; KO=K^(1<<P)
        assert K>>P&1 and K.bit_count()==q+1
        assert all((self.points[c]&KO).bit_count()<=2 for c in bits(Z))
        T=mask(c for c in bits(Z) if (self.points[c]&KO).bit_count()==1)
        assert T.bit_count()==q
        assert all((T&self.inc[u]).bit_count()==1 for u in bits(KO))
        assert all((self.points[c]&self.points[d]).bit_count()==2 for c,d in combinations(bits(T),2))
        assert all((self.points[c]&self.points[d]&self.points[f]).bit_count()==1 for c,d,f in combinations(bits(T),3))
        kt=[((self.points[E]&KO).bit_count(),(self.touch[E]&T).bit_count()) for E in bits(ES)]
        assert all(k%2==t%2 for k,t in kt)
        a=[(self.points[c]&KO).bit_count() for c in bits(Z)]
        for E,(k,t) in zip(bits(ES),kt):
            mixed=sum(v*(self.points[c]&self.points[E]).bit_count() for c,v in zip(bits(Z),a))
            assert mixed==q*k+q*(q-1) and mixed%2==t%2
        assert all(sum(comb(p[i],j) for p in kt)==v for i in (0,1) for j,v in enumerate((0,q*q*(q-1),comb(q,2)*(q-1),comb(q,3))) if j)
        assert sum(k*t for k,t in kt)==q*q*(q-1)
        assert sum((k-t)**2 for k,t in kt)==2*q*(q-1)**2
        if require_arc:
            assert max(max(k,t) for k,t in kt)<=3
            assert sum(k!=t for k,t in kt)<=2*comb(q+1,3)
            assert sum((t%2)-t+2*comb(t,2)-4*comb(t,3) for k,t in kt)==0
        return Counter(kt)

def mk(q):
    return Plane(q,[tuple((a*x*x+b*x+c)%q for x in range(q))+(a,) for a,b,c in product(range(q),repeat=3)])

for q in (5,7):
    pl=mk(q); counts=Counter()
    for P in range(q*(q+1)): counts.update(pl.local(P))
    print('q=',q,'all points',q*(q+1),dict(sorted(counts.items())))
    P=q*q # infinity, leading coefficient 0
    dist=Counter(); n=0
    for a,b,c in product(range(q),repeat=3):
        if a==0: continue
        K=(1<<P)|mask(x*q+(a*x*x+b*x+c)%q for x in range(q))
        d=pl.oval(P,K,False)
        assert d[(q,q)]==1
        if not n: dist=d
        else: assert d==dist
        n+=1
    print('  parabolic controls',n,'distribution',sorted(dist.items()))
    print('  moment triples',tuple(sum(v*comb(k,j) for (k,t),v in dist.items()) for j in (1,2,3)),tuple(sum(v*comb(t,j) for (k,t),v in dist.items()) for j in (1,2,3)))
    print('  cross',sum(k*t*v for (k,t),v in dist.items()),'var',sum((k-t)**2*v for (k,t),v in dist.items()))

q=3; code=[r for r in product(range(q),repeat=5) if sum(r)%q==0]; tests=0; d0=None
for s in range(5):
    cols=[j for j in range(5) if j!=s]
    for b in range(q):
        pl=Plane(q,[tuple(r[j] for j in cols) for r in code if r[s]==b])
        for r in code:
            if r[s]==b: continue
            K=mask(i*q+r[j] for i,j in enumerate(cols))
            for P in bits(K):
                d=pl.oval(P,K,True)
                if d0 is None: d0=d
                else: assert d==d0
                tests+=1
print('q=3 full code',tests,'distribution',sorted(d0.items()))
print('  moments',tuple(sum(v*comb(k,j) for (k,t),v in d0.items()) for j in (1,2,3)))
print('  cross',sum(k*t*v for (k,t),v in d0.items()),'var',sum((k-t)**2*v for (k,t),v in d0.items()))
for q in (3,5,7,9,11,13,99):
    N=q*q*(q-1); n3=comb(q,3); n2=comb(q,2); n1=N//2; n0=N-n1-n2-n3
    assert sum(j*v for j,v in enumerate((n0,n1,n2,n3)))==N
    assert n0>=n2 and n1>=n3
    lower=n1+5*n3 # optimal antidiagonal matching separately within each parity
    assert lower-N==q*(q-1)*(q-5)//3
    print('q=',q,'n=',(n0,n1,n2,n3),'cross required',N,'minimum',lower,'gap',lower-N)

