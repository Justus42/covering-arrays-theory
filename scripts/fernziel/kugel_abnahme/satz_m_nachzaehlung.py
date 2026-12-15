import itertools,sys
def run(q,r):
    # M1: (0,1),(2,3),...; M2: (1,2),(3,4),...,(r-1,0)
    g1=[i//2 for i in range(r)]; g2=[((i+1)%r)//2 for i in range(r)]
    c1,c2=1,2
    def inS(y): return (sum(a*b for a,b in zip(g1,y))%q==c1) or (sum(a*b for a,b in zip(g2,y))%q==c2)
    S=set(y for y in itertools.product(range(q),repeat=r) if sum(y)%q==0 and inS(y))
    b=q**(r-2); e=len(S)-b
    # Überdeckung: jede 2-Fläche {x+t(e_i-e_j)} trifft S
    ok=True
    L=[y for y in itertools.product(range(q),repeat=r) if sum(y)%q==0]
    for i in range(r):
        for j in range(i+1,r):
            seen=set()
            for x in L:
                key=tuple(x[k] for k in range(r) if k!=j) # Repräsentant: Koordinaten ohne j, mit x_i+x_j fest
                key=tuple(x[k] for k in range(r) if k not in (i,j))+((x[i]+x[j])%q,)
                if x in S: seen.add(key)
            if len(seen)!=q**(r-2): ok=False
    N2=0
    for a in itertools.product(range(q),repeat=r):
        d=sum(a)%q
        if d==0: continue
        k=sum(1 for j in range(r) if tuple((a[t]-(d if t==j else 0))%q for t in range(r)) in S)
        if k>=2: N2+=1
    print(q,r,"Ueberdeckung",ok,"e",e,"erwartet",q**(r-3)*(q-1),"N2/e",N2/e,"erwartet",r*q-r*r/4)
for q,r in [(5,4),(7,4),(5,6),(7,6)]: run(q,r)
