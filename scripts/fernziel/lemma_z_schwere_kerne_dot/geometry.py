#!/usr/bin/env python3
"""Exakte PG(2,p)-Inzidenz, Kern-Abschälung und Radialzertifikate."""
from itertools import combinations, product
from collections import Counter

def norm(v,p):
    v=tuple(x%p for x in v)
    a=next(x for x in v if x)
    return tuple(x*pow(a,-1,p)%p for x in v)

def cross(a,b,p):
    return norm((a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]),p)

def dot(a,b,p): return sum(x*y for x,y in zip(a,b))%p

class PG:
    def __init__(self,p):
        self.p=p
        self.P=[(1,x,y) for x in range(p) for y in range(p)]+[(0,1,x) for x in range(p)]+[(0,0,1)]
        self.L={l:{x for x in self.P if dot(l,x,p)==0} for l in self.P}
        assert all(len(s)==p+1 for s in self.L.values())
    def data(self,K):
        S={cross(x,y,self.p) for x,y in combinations(sorted(K),2)}
        Z=set(self.P)-set.union(*(self.L[l] for l in S))
        # Unabhängiger Weg: durch z muss jede K-Verbindung verschiedene Richtung haben.
        Z2={z for z in self.P if z not in K and len({cross(z,k,self.p) for k in K})==len(K)}
        assert Z==Z2
        mk=Counter(sum(k in self.L[l] for l in S) for k in K)
        return S,Z,mk
    def rho(self,D):
        out=dict.fromkeys(D,0)
        for L in self.L.values():
            Q=L&D; s=len(Q)
            if s>=3:
                for z in Q: out[z]+=(s-1)*(s-2)
        return out
    def core(self,D,a=3,b=4):
        D=set(D); sizes=[len(D)]
        while D:
            Q={z for z,r in self.rho(D).items() if b*r>a*self.p}
            if Q==D: break
            sizes.append(len(Q));D=Q
        return D,sizes
    def components(self,D):
        edges={x:set() for x in D}
        for L in self.L.values():
            Q=L&D
            if len(Q)>=3:
                for x in Q: edges[x].update(Q-{x})
        res=[];rest=set(D)
        while rest:
            root=min(rest);C={root};q=[root];rest.remove(root)
            while q:
                for z in sorted(edges[q.pop()]&rest):
                    rest.remove(z);C.add(z);q.append(z)
            col=len(C)<=2 or any(C<=L for L in self.L.values())
            res.append((len(C),col))
        return sorted(res)
def graph(p,f):return {(1,x,f(x)%p) for x in range(p)}

def main():
    p=17; P=PG(p)
    K=graph(p,lambda x:pow(x,13,p)+6*pow(x,5,p))
    S,Z,mk=P.data(K)
    print("p17 K:",len(K),"sekanten",len(S),"m_k",sorted(mk.items()),"M0",max(len(L&K) for L in P.L.values()))
    print("Z:",sorted(Z),"rho",sorted(Counter(P.rho(Z).values()).items()))
    print("triple components",P.components(Z),"core >p/4",P.core(Z,1,4)[1],"core >3p/4",P.core(Z)[1])
    richlines=[l for l,L in P.L.items() if len(L&Z)>=3]
    assert len(richlines)==3 and all(len(P.L[l]&Z)==4 for l in richlines)
    assert all(cross(l,m,p) not in Z for l,m in combinations(richlines,2))
    print("three disjoint heavy blocks",richlines,"intersections",sorted(cross(l,m,p) for l,m in combinations(richlines,2)))
    assert P.components(Z)==[(4,True)]*3 and not P.core(Z)[0]
    assert mk==Counter({9:16,4:1})
    t=max(t for t in range(p-1) if sum(n for m,n in mk.items() if m>t)>t)
    assert t==8
    print("moment window from actual K",t)
    # Exact signed LP certificate (integers, no LP solver needed).
    types={l:len(P.L[l]&K) for l in S}
    assert Counter(types.values())==Counter({2:48,4:8,5:4})
    central=(1,0,0); neg4={(1,1,15),(1,4,9),(1,13,8),(1,16,2)}
    assert all(types[l]==4 for l in neg4)
    A={l:{2:1,4:0,5:-2}[types[l]] for l in S}
    B={l:1 if types[l]==2 else -2 if l in neg4 else 0 for l in S}
    def loads(w):
        h={x:sum(w[l] for l in S if x in P.L[l]) for x in P.P}
        assert sum(w.values())==40 and max(h.values())==4
        return h
    hA,hB=loads(A),loads(B)
    print("cert A",sorted(Counter(hA.values()).items()))
    print("cert B",sorted(Counter(hB.values()).items()),"central",hA[central],hB[central])
    assert hA[central]==-8 and min(v for x,v in hA.items() if x!=central)==-1 and hB[central]==0
    # Radial targets: no other ghost; two at center with/without center W;
    # then all 307 possible directions for the second ghost.
    assert 2*40>4*18 and 3*40>4*19 and 2*40>4*18
    nums=[max(2*40+hA[x],2*40+hB[x]) for x in P.P]
    assert min(nums)>4*19
    print("d1,d2 negative-ghost certificates: baseline",80,"3-fold",120,
          "all second directions",len(nums),"minimum",min(nums),"required >",4*19)
    # Gegenprobe: single certificate does NOT exclude second ghost at center.
    assert 2*40+hA[central]<=4*19
    print("counterprobe A alone central:",2*40+hA[central],"<=",4*19)
    # Generate normals, used by full independent C discriminant scan.
    with open("sec17.generated","w") as out:
        for l in sorted(S,key=P.P.index): print(*l,file=out)
    # Positive witness W for each d; full safe line plus off-line points in its K-free plane.
    z=min(Z); l=next(l for l,L in P.L.items() if z in L and not (L&K)); v=next(x for x in sorted(P.L[l]) if x!=z)
    g={tuple(a*x%p for x in z) for a in range(p)}
    for d in (1,2,3):
        W=g|{tuple((v[i]+a*z[i])%p for i in range(3)) for a in range(d)}
        assert len(W)==p+d
        assert all({dot(l,x,p) for x in W}==set(range(p)) for l in S)
        assert all(norm(tuple(x[i]-y[i] for i in range(3)),p) not in K for x,y in combinations(sorted(W),2))
        assert all(norm(tuple(x[i]-y[i] for i in range(3)),p) in Z for x,y in combinations(sorted(g),2))
        print("positive W",d,"tau exactly",d,"(g independent, B lower bound)")
    # Geometry controls: near-collinear true K (excluded by I); artificial core.
    for q in (11,13,17,31):
        Q=PG(q);K2={(1,i,0) for i in range(q-1)}|{(0,0,1)}
        _,Z2,_=Q.data(K2)
        assert len(Z2)==2*(q-1) and Q.components(Z2)==[(q-1,True)]*2
        print("near-collinear control",q,len(Z2),Q.core(Z2)[1],Q.components(Z2))
    # A two-line crossed core really survives, although not asserted to be Z(K).
    a=(1,0,0);b=(0,1,0)
    D=set(sorted(P.L[a])[:9])|set(sorted(P.L[b])[:9])|{cross(a,b,p)}
    C,sizes=P.core(D)
    assert C==D and P.components(C)==[(len(D),False)]
    print("artificial crossed core",len(D),sizes,P.components(D),"rho min",min(P.rho(D).values()))
if __name__=="__main__":main()
