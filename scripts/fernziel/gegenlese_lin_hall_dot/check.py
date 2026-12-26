from itertools import permutations,combinations
from collections import defaultdict, Counter

# Independent prime-field table: normalize permutation by subtracting constant and scaling theta(1).
for p in (3,5,7,11):
    cnt=Counter(); ex=None
    for tail in permutations(range(2,p)):
        th=(0,1)+tail
        if th==tuple(range(p)): continue
        mates=[b for b in range(p) if len({(th[z]-b*z)%p for z in range(p)})==p]
        cnt[len(mates)]+=1
        if len(mates)>1 and ex is None: ex=(th,mates)
    L5=sum(v*(r-1)*(r-2)//2 for r,v in cnt.items())
    L6=sum(v*(r-1)*(r-2)*(r-3)//6 for r,v in cnt.items())
    print('PF',p,'free slopes:',dict(sorted(cnt.items())),'L5/L6',L5,L6,'example',ex,flush=True)

# F_p^2 using a+b*sqrt(d); tables independent of repo.
def hall(p):
    Q=p*p; d=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
    A=range(Q); nonzero=range(1,Q)
    add=[[((i%p+j%p)%p)+p*((i//p+j//p)%p) for j in A] for i in A]
    mul=[[((i%p*(j%p)+d*(i//p)*(j//p))%p)+p*((i%p*(j//p)+i//p*(j%p))%p) for j in A] for i in A]
    neg=[(-i%p if i<p else (-i%p)+p*(-(i//p)%p)) for i in A]
    sub=[[add[i][neg[j]] for j in A] for i in A]
    inv=[0]+[mul[i].index(1) for i in nonzero]
    sq={mul[i][i] for i in nonzero}; ns=next(i for i in nonzero if i not in sq)
    # all derived line cosets by imaginary parts after alpha^-1.
    reps=[1]+[p+x for x in range(p)]
    proj=[[mul[inv[a]][x]//p for x in A] for a in reps]
    def deltest(pts):
        possible=set(pts); good=True; ex=[]
        for pr in proj:
            buckets=defaultdict(list)
            for x,y in pts:buckets[pr[x],pr[y]].append((x,y))
            for hits in buckets.values():
                if len(hits)>=3:
                    good=False
                    possible.intersection_update(hits)
                    if len(hits)>3:possible.clear()
                    if not possible:return False,False
        return good,bool(possible)
    counts=Counter()
    for v,u in combinations(range(p,Q),2):
        vi=inv[sub[u][v]]
        for c in (1,ns):
            pts=[]
            for w in nonzero:
                # y-vx=w, y-ux=c/w
                x=mul[sub[w][mul[c][inv[w]]]][vi]; y=add[w][mul[v][x]]
                pts.append((x,y))
            got=deltest(pts)
            expect=u==add[v%p][neg[(v//p)*p]] and c==ns
            assert got==(expect,expect),(p,v,u,c,got,expect)
            counts['A all']+=1;counts['A surviving']+=got[0]
    for v in range(p,Q):
        for a in (1,ns):
            # x=a*(y-vx)^2, param w=y-vx
            pts=[(x:=mul[a][mul[w][w]],add[w][mul[v][x]]) for w in A]
            got=deltest(pts)
            counts['B all']+=1;counts['B surviving after del']+=got[1]
        for c in (1,ns):
            pts=[(x,add[mul[v][x]][mul[c][inv[x]]]) for x in nonzero]
            got=deltest(pts)
            counts['C all']+=1;counts['C surviving after del']+=got[1]
    if p>=5:assert counts['B surviving after del']==counts['C surviving after del']==0
    # IIb: q^2-1 affine conics through same two infinity points,
    # remove E at y=1 for type a; curve x=h+c/y in coordinates
    # where V is y=0 direction and conjugate is x=0 direction.
    # pure pencil of Q through u consists of fixed c, all h;
    # every c non-square, every h admissible, exactly Q*(Q-1)/2 per type.
    print('Hall',p,dict(counts),flush=True)
for p in (3,5,7): hall(p)
