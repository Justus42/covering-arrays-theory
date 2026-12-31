#!/usr/bin/env python3
"""Independent exact controls for the agreement pilot. Pure Python standard library."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from fractions import Fraction as F
from math import comb, factorial
import random

def e(a,j,v):
    return a[:j]+(v,)+a[j+1:]

def perm_faces(q,twist=False):
    """Special axis 0; ordinary axes 1..q+1. Distinguished letter 0."""
    n=q+2
    faces=set()
    for j in range(1,n):
        rest=[k for k in range(1,n) if k!=j]
        for vals in permutations(range(q)):
            w=[-1]*n
            for k,v in zip(rest,vals): w[k]=v
            faces.add(tuple(w))
    for j,k in combinations(range(1,n),2):
        rest=[l for l in range(1,n) if l not in (j,k)]
        for t in range(q):
            for vals in permutations(v for v in range(q) if v!=t):
                w=[-1]*n
                for l,v in zip(rest,vals): w[l]=v
                w[0]=lab(q,t,tuple(w),twist)
                faces.add(tuple(w))
    assert len(faces)==comb(n,2)*factorial(q)
    return faces

def lab(q,t,w,twist=True):
    # w has axis 0=-1; ordinary two holes, missing t.
    if not twist or t==0: return t
    pos=w.index(0,1)
    return (t%(q-1)+1) if pos <= (q+1)//2 else t

def analyse_faces(q,faces):
    n=len(next(iter(faces)))
    # Exact lists of faces in every 3-cube and all 1D-line degrees.
    cub=defaultdict(list); lines=Counter()
    for w in sorted(faces):
        hs=[k for k,v in enumerate(w) if v==-1]
        assert len(hs)==2
        for k in range(n):
            if k not in hs: cub[e(w,k,-1)].append((k,w))
        for k in hs:
            for a in range(q): lines[e(w,k,a)]+=1
    assert sum(map(len,cub.values()))==(n-2)*len(faces)
    assert sum(lines.values())==2*q*len(faces)
    regular=[]; degrees=Counter(); ports=defaultdict(set)
    for u,L in cub.items():
        assert len(set(k for k,w in L))==len(L)
        if len(L)==3:
            regular.append((u,L))
            for k,w in L:
                degrees[w]+=1
                for l,z in L:
                    if k==l: continue
                    i=next(i for i,v in enumerate(w) if v==-1 and z[i]==-1)
                    a=z[next(i2 for i2,v in enumerate(w) if v==-1 and i2!=i)]
                    key=(i,w)
                    assert a not in ports[key]
                    ports[key].add(a)
    assert max(lines.values())<=2
    assert all(degrees[w]>=n-3 for w in faces)
    return cub,regular,lines,degrees

def check_guard(q,faces,regular,R,allowed):
    # Finite port-count inequality, using the true link function of the selected triples.
    n=len(next(iter(faces))); V=q**n; cap=n-2
    vf=[(i,w) for w in faces for i,v in enumerate(w) if v==-1]
    E=len(regular)*3
    Delta=len(vf)*cap-2*E
    C=0
    for i,w in vf:
        j=next(j for j,v in enumerate(w) if v==-1 and j!=i)
        if j in R[i]: continue
        if tuple(w[k] for k in R[i]) in allowed[i]: C+=1
    # Guard compatible regular edges (both incident vertices have same guarded word).
    ec=0
    for u,L in regular:
        hs=[i for i,v in enumerate(u) if v==-1]
        for i in hs:
            if set(hs)&set(R[i]): continue
            if tuple(u[k] for k in R[i]) in allowed[i]: ec+=1
    assert (cap-max(map(len,R.values())))*C-Delta<=2*ec
    # Compute guard-restricted link mean directly, even where guard meets free axes.
    z=F(0); aa=F(0)
    for i in range(n):
        aa+=F(len(allowed[i]),q**len(R[i]))
    for u,L in regular:
        hs=[i for i,v in enumerate(u) if v==-1]
        for i in hs:
            k=sum(u[j]==-1 for j in R[i])
            choices=sum(all(u[j]==-1 or u[j]==a for j,a in zip(R[i],val)) for val in allowed[i])
            z+=F(choices*q**(3-k),V)
    assert F(ec*q**3,V)<=z
    if V<=50000:
        HH=Counter()
        for u,LL in regular:
            hs=[i for i,v in enumerate(u) if v==-1]
            for a in product(range(q),repeat=3):
                w=list(u)
                for j,v in zip(hs,a):w[j]=v
                w=tuple(w)
                for i in hs:HH[i,w]+=1
        L=F(4*n*V+sum(abs(x-4)-4 for x in HH.values()),V)
        assert z<=4*aa+L
        assert (cap-max(map(len,R.values())))*C<=Delta+2*F(V,q**3)*(4*aa+L)
    # Uniformity of colors conditional on guard: sum of absolute deviations bound.
    md=F(0)
    for i in range(n):
        J=[j for j in range(n) if j!=i and j not in R[i]]
        cnt=Counter()
        for ii,w in vf:
            if ii!=i: continue
            j=next(j for j,v in enumerate(w) if v==-1 and j!=i)
            if j in J: cnt[j,tuple(w[k] for k in R[i])]+=1
        for a in {a for j,a in cnt}:
            mu=F(sum(cnt[j,a] for j in J),len(J))
            md+=sum(abs(cnt[j,a]-mu) for j in J)
    assert md<=F(2*Delta,n-1-max(map(len,R.values())))
    return C,Delta,ec,str(md),str(z)

def doublepair_test(q,twist):
    # enumerate all states with two holes and the 4-corner family; all t simultaneously.
    m=q+1
    bad=tot=changes=edges=0
    counts=[]
    for t in range(q):
        alph=[a for a in range(q) if a!=t]
        vals=Counter()
        for holes in combinations(range(1,m+1),2):
            rest=[j for j in range(1,m+1) if j not in holes]
            for perm in permutations(alph):
                w=[-1]*(m+1)
                for j,a in zip(rest,perm): w[j]=a
                w=tuple(w); l0=lab(q,t,w,twist); vals[l0]+=1
                # Check all edges by swapping a hole with occupied position.
                for hole in holes:
                    for j in rest:
                        z=e(e(w,hole,w[j]),j,-1)
                        changes+=lab(q,t,z,twist)!=l0; edges+=1
                # four corner states from distinct fill letters
                for j,k in permutations(rest,2):
                    a,b=holes
                    zz=e(e(w,a,w[j]),b,w[k])
                    Q=[e(e(zz,x,-1),y,-1) for x in (a,j) for y in (b,k)]
                    assert w in Q
                    bad+=len({lab(q,t,u,twist) for u in Q})!=1;tot+=1
        counts.append((sum(vals.values()),max(vals.values())))
    # Verify injection of lambda at every full (one hole) vertex
    for j in range(1,m+1):
        for vals in permutations(range(q)):
            w=[-1]*(m+1)
            for k,v in zip((k for k in range(1,m+1) if k!=j),vals): w[k]=v
            labs=[lab(q,w[k],e(tuple(w),k,-1),twist) for k in range(1,m+1) if k!=j]
            assert len(set(labs))==q
    if not twist: assert bad==changes==0
    else:
        # location of 0 uniform among m; move of 0 changes half with prob 2*h*(m-h)/(m*(m-1)).
        h=m//2
        expected=F(q-1,q)*F(1,q-1)*F(2*h*(m-h),m*(m-1))
        assert F(changes,edges)==expected
        assert F(bad,tot)==2*expected # double-pair contains 0 with prob 2/(q-1), cross half.
        for t,(N,big) in enumerate(counts):
            assert F(big,N)==(1 if t==0 else F(m-h,m))
    return str(F(changes,edges)),str(F(bad,tot)),str(sum(F(N-big,N) for N,big in counts)/q)

def v4(q):
    r=q//2; S=set()
    for a,b in permutations(range(r),2):
        for u,v in product(range(2),repeat=2):
            A=2*a+u; B=2*b+v; BB=B^1
            if u==v: S.add((A,A,B,BB)); S.add((A,B,BB,A))
            else: S.add((A,B,A,BB))
    for a in range(r):
        for b in product(range(2),repeat=4):
            if sum(b)%2==0:S.add(tuple(2*a+x for x in b))
    faces=Counter()
    for x in S:
        for i,j in combinations(range(4),2):
            faces[e(e(x,i,-1),j,-1)]+=1
    assert len(faces)==6*q*q
    heavy={w for w,a in faces.items() if a==r+1}
    reg=defaultdict(list)
    for w in heavy:
        for k,v in enumerate(w):
            if v!=-1: reg[e(w,k,-1)].append((k,w))
    regular=[(u,L) for u,L in reg.items() if len(L)==3 and len(set(k for k,w in L))==3]
    assert len(regular)==4*q
    return S,heavy,regular

def main():
    for q in (3,4,5,6):
        for twist in (False,True):
            faces=perm_faces(q,twist)
            cub,regular,lines,deg=analyse_faces(q,faces)
            n=q+2;m=q+1;h=m//2
            split=(comb(m,3)-comb(h,3)-comb(m-h,3))*factorial(q-1) if twist else 0
            assert len(regular)==comb(n,3)*q*factorial(q-1)-split
            assert len(cub)-len(regular)==2*split
            assert sum(deg[w]==q-1 for w in faces)==3*split
            assert sum(d==1 for d in lines.values())==4*split
            R={i:((i+1)%n,) for i in range(n)}
            A={i:{(0,),(1,)} for i in range(n)}
            C,delta,ec,md,z=check_guard(q,faces,regular,R,A)
            print("FACES",q,int(twist),len(faces),"regular",len(regular),"nonreg",len(cub)-len(regular),"degrees",sorted(Counter(deg[w] for w in faces).items()),"lines",sorted(Counter(lines.values()).items()),"guard",C,delta,ec,md,z)
            print("TRANSPORT",q,int(twist),*doublepair_test(q,twist))
    for q in (3,4):
        S=perm_faces(q,True); _,reg,_,_=analyse_faces(q,S);n=q+2
        R={i:tuple(sorted(((i+1)%n,(i+2)%n))) for i in range(n)}
        A={i:{(a,b) for a,b in product(range(q),repeat=2) if (a+b+i)%q==0} for i in range(n)}
        print("GUARD2",q,*check_guard(q,S,reg,R,A))
    for q in (4,6,8,16,32):
        S,faces,regular=v4(q)
        R={i:((i+1)%4,) for i in range(4)}
        A={i:{(0,),(1,)} for i in range(4)}
        print("V4",q,len(S),len(faces),len(regular),*check_guard(q,faces,regular,R,A))

if __name__=="__main__":main()
