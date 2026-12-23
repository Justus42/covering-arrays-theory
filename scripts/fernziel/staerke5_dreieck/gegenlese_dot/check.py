from itertools import product, combinations
from collections import Counter
def run(q, orbit_only=False):
    coeff=list(product(range(q),repeat=3))
    rows=[tuple((a*x*x+b*x+c)%q for x in range(q)) for a,b,c in coeff]
    n=len(rows)
    I=[[sum(x==y for x,y in zip(r,s)) for s in rows] for r in rows]
    assert len(set(rows))==q**3 and all(I[i][j]<=2 for i in range(n) for j in range(i))
    # Derive two partitions independently directly from polynomial coordinates.
    # c in row = polynomial constant, not circle label in the prose.
    blocks={(x,y,kind):{} for x in range(q) for y in range(q) for kind in (0,1)}
    for i,(a,b,c) in enumerate(coeff):
        for x,y in enumerate(rows[i]):
            for k,val in enumerate((a,(2*a*x+b)%q)):
                blocks[x,y,k].setdefault(val,[]).append(i)
    for d in blocks.values():
        assert len(d)==q and all(len(L)==q and all(I[i][j]==1 for i,j in combinations(L,2)) for L in d.values())
    for x,y in product(range(q),repeat=2):
        for L in blocks[x,y,0].values():
            for M in blocks[x,y,1].values():
                assert len(set(L)&set(M))==1
    def line(i,x,k):
        a,b,_=coeff[i]; return blocks[x,rows[i][x],k][a if k==0 else (2*a*x+b)%q]
    prof=Counter()
    for i in ([0] if orbit_only else range(n)):
        for x,y in combinations(range(q),2):
            for k,l in product(range(2),repeat=2):
                for j in line(i,x,k):
                    if j==i: continue
                    v=Counter(I[j][h] for h in line(i,y,l) if h!=i)
                    got=tuple(v[a] for a in (2,1,0))
                    expected=(0,q-2,1) if k==l==0 else ((q-3)//2,1,(q-1)//2)
                    assert got==expected, (q,i,x,y,k,l,j,got)
                    prof[(k,l,got)]+=1
    print('q=',q, 'circles checked=',1 if orbit_only else n,'profile frequencies=',sorted(prof.items()))
    # FL for each two nonparallel points, irrespective of individual c.
    masks=Counter()
    for x,y in combinations(range(q),2):
        for u,v in product(range(q),repeat=2):
            mask=[]
            cs=[i for i in range(n) if rows[i][x]==u and rows[i][y]==v]
            for k,l in product(range(2),repeat=2):
                if all(I[j][h]<=1 for i in cs for j in line(i,x,k) if j!=i for h in line(i,y,l) if h!=i):
                    mask.append((k,l))
            masks[tuple(mask)]+=1
    assert len(masks)==1
    print('FL masks',dict(masks))
    if q==3:
        solutions=Counter()
        for bits in product(range(2),repeat=q*q):
            nbr=[set() for _ in rows]
            for i in range(n):
                for x in range(q):
                    nbr[i].update(j for j in line(i,x,bits[x*q+rows[i][x]]) if i!=j)
            fl=sy=True
            for i in range(n):
                for j,h in combinations(nbr[i],2):
                    if I[j][h]>1: fl=sy=False; break
                    if I[j][h]==1 and h not in nbr[j]: sy=False
                if not fl: break
            if fl: solutions['FL']+=1
            if sy:
                solutions['SY']+=1
                seen=set(); comps=[]
                for i in range(n):
                    if i in seen: continue
                    comp={i}; todo=[i]
                    while todo:
                        for j in nbr[todo.pop()]-comp: comp.add(j);todo.append(j)
                    seen|=comp;comps.append(comp)
                assert len(comps)==q and all(len(L)==q*q and all(I[i][j]<=1 for i,j in combinations(L,2)) for L in comps)
                solutions['SY + OA partition']+=1
        print('all class assignments q=3:',dict(solutions))
        assert solutions=={'FL':512,'SY':4,'SY + OA partition':4}
    else:
        assert masks=={((0,0),):q*q*q*(q-1)//2}
for q in (3,5,7,11): run(q,q==11)
for q in range(5,1000):
    assert (q-1)**2>(q*q+q)//2
for q in (15,17,19,21):
    total=q*q*(q+2)*(q+1)//2
    m=(q*(q+2))**2//4
    assert total-m==(q**3*(q+2)+1)//4
    print('Mantel q=',q,'total',total,'nonextendible >=',total-m)

