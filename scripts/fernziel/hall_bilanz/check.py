import itertools as it
from fractions import Fraction as Fr
# Pilot Hall-Bilanz: Spalten k,l,u,v
K=[tuple(map(int,w)) for w in "0001 0112 0200 1012 1121 1202 2022 2101 2210".split()]
E=[tuple(map(int,w)) for w in "0010 0120 1211 1220".split()]
S=K+E
cov=all(len({(r[a],r[b]) for r in S})==9 for a,b in it.combinations(range(4),2))
ls=all(len({tuple(x for t,x in enumerate(r) if t!=c) for r in S})==len(S) for c in range(4))
print("pilot cover",cov,"geradeneinfach",ls)
# (H) fuer festen Kern K, Richtung k: Fasern w = l
tot=0
for l in range(3):
    A=[a for a in range(3) if not any(r[1]==l and r[2]==a for r in K)]
    B=[b for b in range(3) if not any(r[1]==l and r[3]==b for r in K)]
    edges=[(r[2],r[3]) for r in E if r[1]==l and r[2] in A and r[3] in B]
    best=0
    for m in range(len(edges),-1,-1):
        for sub in it.combinations(edges,m):
            if len({e[0] for e in sub})==m and len({e[1] for e in sub})==m: best=m;break
        if best==m and m>0: break
    tot+=len(A)+len(B)-best; print(" l",l,"A",A,"B",B,"nu",best)
print("(H) gesamt",tot)
# (G): Vertreter zufaellig aus P_x, x=(k,l)
P={}
for r in S: P.setdefault((r[0],r[1]),[]).append(r)
XY={0:([0],[0]),1:([1],[0]),2:([2],[1,2])}
G=Fr(0)
for l,(X,Y) in XY.items():
    assert not any(r[1]==l and r[2] in X and r[3] in Y for r in S)
    for col,vals in ((2,X),(3,Y)):
        for val in vals:
            p=Fr(1)
            for k in range(3):
                L=P[(k,l)]; p*=Fr(sum(1 for r in L if r[col]!=val),len(L))
            G+=p
print("(G) =",G)
# Report 2 §5: q=5 Modell
q=5; F=range(q)
b=list(F)
pts=[x for x in it.product(F,repeat=q) if sum(x)%q==0 and sum(bi*xi for bi,xi in zip(b,x))%q==0]
s=(q-2)//2
for p in range(s):
    i,j=2*p,2*p+1  # Anker = letzte zwei Achsen
    for a in range(1,q):
        x=[0]*q; x[i]=a; x[j]=(-a)%q; pts.append(tuple(x))
from collections import Counter
cnt=Counter()
for a,c in it.combinations(range(q),2):
    for r in pts: cnt[(a,c,tuple(v for t,v in enumerate(r) if t not in (a,c)))]+=1
nfaces=len(list(it.combinations(range(q),2)))*q**(q-2)
h=Counter(cnt.values()); print("q=5 Flaechen",nfaces,"getroffen",len(cnt),"Histogramm",dict(h))
