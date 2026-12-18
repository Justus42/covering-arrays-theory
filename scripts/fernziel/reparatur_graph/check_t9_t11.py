import itertools as it
def holes(T):
    pairs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; out={}
    for a,b in pairs:
        have={(r[a],r[b]) for r in T}
        out[(a,b)]=[(x,y) for x in range(3) for y in range(3) if (x,y) not in have]
    return out
def chi(H):
    V=[(p,v) for p,l in H.items() for v in l]
    for k in range(0,len(V)+1):
        for rows in it.product(it.product(range(3),repeat=4),repeat=k):
            if all(any(r[p[0]]==v[0] and r[p[1]]==v[1] for r in rows) for p,v in V): return k
def sub(H,keys): return {k:H[k] for k in keys}
for name,s in [("T11","0000,0111,0112,0221,1002,1120,1202,2012,2020,2101,2210"),("T9","0001,0112,0200,1012,1121,1202,2022,2101,2210")]:
    T=[tuple(int(c) for c in w) for w in s.split(",")]
    H=holes(T); print(name,len(T),{"ij"if k==(0,1) else "".join("ijuv"[x] for x in k):v for k,v in H.items() if v})
    mixed=[(0,2),(0,3),(1,2),(1,3)]
    print(" mixed",chi(sub(H,mixed))," uv",chi(sub(H,[(2,3)]))," all",chi(H))
