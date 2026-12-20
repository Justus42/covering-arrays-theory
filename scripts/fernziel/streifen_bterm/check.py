from itertools import product, combinations

q=4
V=range(q)

# A table of 16 quadruples (t,v,A,B) with each two-column projection exact.
A=((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0))
B=((0,2,3,1),(1,3,2,0),(2,0,1,3),(3,1,0,2))
base=[(t,v,A[t][v],B[t][v]) for t,v in product(V,repeat=2)]
def proj(x,I):
    return tuple(x[i] for i in I)
for I in combinations(range(4),2):
    assert len({proj(x,I) for x in base})==q*q

# Tuple order: old a,b,i,j, then strip label v. Cyclic Latin parameter grid.
S=set()
for i,j in product(V,repeat=2):
    t=(i+j)%q
    for v in V:
        opts=([(A[t][v],B[t][v])] if (i,j)!=(0,0) else
              [(A[r][v],B[s][v]) for r,s in product(V,repeat=2) if r!=s])
        S.update((a,b,i,j,v) for a,b in opts)
for I in combinations(range(5),3):
    assert len({proj(x,I) for x in S})==q**3

for v in V:
    D=sorted([x[:4] for x in S if x[-1]==v])
    clean=[x for x in D if x[2:]!=(0,0)]
    opt=[x for x in D if x[2:]==(0,0)]
    vals=[]
    for row in opt:
        T=clean+[row]
        vals.append(sum(q*q-len({proj(x,I) for x in T})
                        for I in [(0,2),(0,3),(1,2),(1,3)]))
    assert len(D)==27 and set(vals)=={2,4}
    # Unrestricted E for each (a,b) choice: can all four cross projections be exact?
    # Exact when 16 selected rows cover each of 64 features exactly once.
    def exact(ab):
        U=set(V)-set(ab)
        cross=sorted({tuple(sorted((i,j))) for i in ab for j in U})
        masks=[sum(1<<(16*k+4*row[i]+row[j]) for k,(i,j) in enumerate(cross)) for row in D]
        full=(1<<64)-1
        bybit=[[m for m in masks if 1<<b & m] for b in range(64)]
        def visit(covered):
            if covered==full: return True
            opts=min(([m for m in bybit[b] if not m & covered]
                       for b in range(64) if not (covered>>b)&1),key=len)
            return any(visit(covered | m) for m in opts)
        return visit(0)
    zeros=[ab for ab in combinations(V,2) if exact(ab)]
    print(v, len(D), min(vals),max(vals),zeros)
print("rows in full strip",len(S))
