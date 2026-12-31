from itertools import combinations
from math import comb
from collections import Counter

q,p,n=49,7,51
pairs=comb(n,2)
triples=comb(n,3)
assert n-5+1==47 and pairs*q==3*triples
assert p**4-1-(q-1)**2==2*(q-1)
print("Code",n,q,5,n-5+1)
print("Fastebenen",pairs,"Dreierschnitte",triples,"Inzidenzen",pairs*q)

# Sharp graph-only bound: a balanced complete bipartite graph.
E={ (i,j) for i in range(25) for j in range(25,51) }
def is_edge(i,j):
    return tuple(sorted((i,j))) in E
assert all(not (is_edge(i,j) and is_edge(i,k) and is_edge(j,k))
           for i,j,k in combinations(range(n),3))
assert len(E)==n*n//4
print("Mantel",len(E),"mindestens nicht ergaenzbar",pairs-len(E))
# Counterprobe: adding any valid edge within either side creates triangles.
assert sum(is_edge(0,k) and is_edge(1,k) for k in range(n))==26
assert sum(is_edge(25,k) and is_edge(26,k) for k in range(n))==25
print("Mantel Gegenprobe",26,25)

# Bose construction of STS(51), a combinatorial pair-cover witness,
# NOT a spread or an MDS-code.
vertices=list(range(n))
v=lambda x,i:3*x+i
sts={tuple(sorted(v(x,i) for i in range(3))) for x in range(17)}
for x,y in combinations(range(17),2):
    z=(x+y)*pow(2,-1,17)%17
    for i in range(3):
        sts.add(tuple(sorted((v(x,i),v(y,i),v(z,(i+1)%3)))))
c=Counter(pair for t in sts for pair in combinations(t,2))
assert len(sts)==425 and len(c)==pairs and set(c.values())=={1}
print("STS",len(sts),"Paarabdeckung",len(c))
t=min(sts)
assert len({pair for t0 in sts-{t} for pair in combinations(t0,2)})==pairs-3
print("STS Gegenprobe fehlende Paare",3)

# Orbit arithmetic only: the passage to geometric spread types
# uses the cited classification, not this test.
def orbit(U):
    all6=set(range(6))
    return {frozenset((x+k)%6 for x in V)
            for V in (set(U),all6-set(U)) for k in range(6)}
unseen={frozenset(x for x in range(6) if s>>x&1) for s in range(64)}
counts=Counter()
while unseen:
    U=min(unseen,key=lambda a: (len(a),tuple(sorted(a))))
    o=orbit(U)
    counts[min(len(U),6-len(U))]+=1
    unseen-=o
assert dict(counts)=={0:1,1:1,2:3,3:3}
print("Normmengenorbits",*[counts[i] for i in range(4)])

# 404: b15 and mixed residual arithmetic, conditional on H15.
for t in range(12,16):
    x=max(x for x in range(t+1) if 2*t+8*x<=34)
    print("b15",t,"max hoch",x,"min niedrig-alt",t-x)
    assert x<=1
low={}
for b in range(16,20):
    ell=min(l for l in range(b+1) if (b-l)*(25-b)+l*max(0,17-b)<=49-b)
    low[b]=ell
assert low=={16:14,17:13,18:14,19:14}
print("b16-19 min niedrig-alt",*[low[b] for b in range(16,20)])
assert (49-15+2)//3==12 and (49-16+2)//3==11
assert [b for b,l in low.items() if l<=13]==[17]
assert 4*(24-16)==49-17
print("Homogene Anfangsschwelle s<=15; hoch-hoch und s<=12 kein Rest; s=13 b=17")
print("s=13 Aussensaettigung",4*(24-16))

# D34 is a deduction from the Abstand+ theorem, not enumeration.
ds=[d for d in range(20) if d%8==0]
assert ds==[0,8,16] and 50-max(ds)==34
print("Abstand+ (<20):",*ds,"nach Ausschluss 0,8: Schnitt 34")
assert 32*(34-2-31)>49-32
print("b32 Bedarf",32*(34-2-31),"verfuegbar",49-32)
for b in range(33,36):
    hmax=min(2,35-b)
    summin=max(0,b*(35-b)-(49-b))
    print("b",b,"aussen",49-b,"h_i max",hmax,"sum h min",summin)
