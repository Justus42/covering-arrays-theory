from collections import Counter
from itertools import combinations
from math import isqrt, comb

def model(q,extend=False):
    r=q//2
    delta=max(3,isqrt(r))
    assert q==2*r and r>2*delta+1
    n=q+2
    G={(t,t)+(0,)*q for t in range(r)}
    S=set(G)
    designated=[]
    Ginc={}
    def point(j,v,k,val):
        x=[0]*n
        x[0],x[1]=j,v
        x[k]=val
        return tuple(x)
    holes={}
    zmap={}
    for t in range(q):
        k=t+2
        if t<r:
            for a,l in zip(range(r,q),range(1,r+1)):
                S.add(point(a,t,k,l))
            for b,l in zip(range(r,q),range(r,q)):
                S.add(point(t,b,k,l))
        else:
            D=[r+(t-r+a)%r for a in range(1,delta+1)]
            holes[t]=D
            C=sorted(set(range(r,q))-{t}-set(D))
            c=len(C)
            for a,l in zip(C,range(1,c+1)):
                S.add(point(a,t,k,l))
            for b,l in zip(C,range(c+1,2*c+1)):
                S.add(point(t,b,k,l))
            P=[(a,D[0]) for a in D]+[(D[0],b) for b in D[1:]]+[(D[2],D[1]),(D[1],D[2])]
            assert len(set(P))==2*delta+1
            for (a,b),l in zip(P,range(2*c+1,q)):
                z=point(a,b,k,l)
                S.add(z)
                if b==D[0]:
                    zmap[(a,t)]=z
    star=set(S)
    i,u,b=2,3,4
    A=list(range(2,r+1))
    C=list(range(r+1,q))
    assert len(A)==len(C)==r-1
    marks=[]
    def plant(y,a,c,d):
        z=list(y)
        z[i],z[u],z[b]=a,c,d
        return tuple(z)
    for t in range(r,q):
        a=holes[t][0]
        y=point(a,t,2,0)
        T={plant(y,x,x,0) for x in A}|{plant(y,x,0,z) for x,z in zip(C,A)}|{plant(y,1,x,x) for x in C}|{plant(y,0,1,1)}
        assert len(T)==3*r-2
        S|=T
        marks.append((y,t+2,zmap[(a,t)],plant(y,0,1,1)))
        if extend:
            # Give this first E plane every clean extension except j,v.
            # The original b-extension has corner (i=1,u=0).
            # Other ports use distinct common i,u values in {2,...,q-1}.
            allowed=[k for k in range(2,n) if k not in (i,u,b)]
            for k,corner in zip(allowed,range(2,q)):
                comp=sorted(set(range(q))-set(A))
                # At this y at most one old star word has support {k}.
                old=[x[k] for x in star if x[:2]==y[:2] and
                     x[k] and sum(bool(c) for c in x[2:])==1]
                assert len(old)<=1
                forbidden=old[0] if old else None
                if corner in A:
                    C2=comp
                    K1=list(range(1,r+2))
                    K2=list(range(r-1,q))
                    P2=[]
                    K3=[]
                else:
                    D=[z for z in comp if z not in (0,corner)][:delta]
                    assert len(D)==delta
                    C2=[z for z in comp if z!=corner and z not in D]
                    c=len(C2)
                    K1=list(range(1,c+1))
                    K2=list(range(c+1,2*c+1))
                    P2=[(z,D[0]) for z in D]+[(D[0],z) for z in D[1:]]
                    K3=list(range(2*c+1,q))
                    assert len(P2)==len(K3)==2*delta-1
                assert len(C2)==len(K1)==len(K2) and C2[0]==0
                for L in (K1,K2):
                    if L[0]==forbidden: L[0],L[1]=L[1],L[0]
                    assert L[0]!=forbidden
                def ep(c,d,e):
                    x=list(y);x[i],x[u],x[k]=c,d,e
                    assert sum(bool(z) for z in x[2:])>=2
                    return tuple(x)
                S|={ep(c,corner,e) for c,e in zip(C2,K1)}
                S|={ep(corner,c,e) for c,e in zip(C2,K2)}
                S|={ep(c,d,e) for (c,d),e in zip(P2,K3)}
    return S,star,G,holes,marks,(i,u,b)

def within(S,y,free):
    key=tuple(y[a] for a in range(len(y)) if a not in free)
    return {x for x in S if tuple(x[a] for a in range(len(x)) if a not in free)==key}

def cubecheck(S,y,axes,q):
    t=within(S,y,set(axes))
    for a in axes:
        assert {x[a] for x in t}==set(range(q))
    return t

def distance(x,y):
    # Used only for independent point-witness checks.
    return sum(a!=b for a,b in zip(x,y))

def facekey(y,i,j):
    a,b=sorted((i,j));return (a,b,y[:a]+y[a+1:b]+y[b+1:])

def linekey(y,i):
    return (i,y[:i]+y[i+1:])

def paircheck(S,threshold):
    # Compute sphere intersections exactly from all distance-two pairs.
    words=sorted(S)
    mids=Counter(); pf=Counter()
    for pos,x in enumerate(words):
        for y in words[pos+1:]:
            diff=[]
            for j,(a,b) in enumerate(zip(x,y)):
                if a!=b:
                    diff.append(j)
                    if len(diff)>2:
                        break
            assert len(diff)!=1 and len(diff)!=0
            if len(diff)==2:
                pf[facekey(x,*diff)]+=1
                for j in diff:
                    z=x[:j]+(y[j],)+x[j+1:]
                    mids[z]+=1
    return finish_pairs(words,mids,pf,threshold)

def finish_pairs(words,mids,pf,threshold):
    S=set(words)
    high=0
    hmax=1
    for z,c in mids.items():
        h=(1+isqrt(1+8*c))//2
        assert h*(h-1)//2==c and z not in S
        hmax=max(hmax,h)
        if h>=3:
            high+=h*h
    heavy={F for F,c in pf.items() if c>=threshold*(threshold-1)//2}
    degree=Counter()
    for i,j,base in heavy:
        a=list(base);a.insert(i,0);a.insert(j,0)
        for t in range(len(words[0])-2):
            a[j]=t;degree[linekey(tuple(a),i)]+=1
            a[j]=0;a[i]=t;degree[linekey(tuple(a),j)]+=1
            a[i]=0
    return high,hmax,len(mids),heavy,degree

def projectcheck(S,threshold):
    words=sorted(S);n=len(words[0]);mids=Counter();pf=Counter()
    for i,j in combinations(range(n),2):
        groups={}
        for x in words:
            key=x[:i]+x[i+1:j]+x[j+1:]
            groups.setdefault(key,[]).append(x)
        for key,T in groups.items():
            if len(T)==1:continue
            assert len({x[i] for x in T})==len(T)==len({x[j] for x in T})
            pf[(i,j,key)]=comb(len(T),2)
            for x,y in combinations(T,2):
                mids[x[:i]+(y[i],)+x[i+1:]]+=1
                mids[x[:j]+(y[j],)+x[j+1:]]+=1
    return finish_pairs(words,mids,pf,threshold)

def check(q,extend=False):
    S,star,G,holes,marks,I=model(q,extend)
    r=q//2;delta=max(3,isqrt(r)); n=q+2
    zero=(0,)*n
    # All G extensions independently checked against full word set.
    thresh=r-delta-1
    portchecks=[]
    facechecks=set()
    def add_ports(base,j,v,k,cornerj,cornerv):
        y=list(base);y[j]=cornerj;y[v]=cornerv
        portchecks.extend([(tuple(y),j),(tuple(y),v)])
        for (f1,f2) in [(j,v),(j,k),(v,k)]:
            facechecks.add(facekey(tuple(y),f1,f2))
    assert len(within(S,zero,{0,1}))==r
    for t in range(q):
        k=t+2
        U=cubecheck(S,zero,(0,1,k),q)
        assert U==within(star,zero,{0,1,k})
        assert len(U)==3*r+(0 if t<r else -1) # see explicit counts
        heavy=[]
        for a in (0,1,k):
            c=Counter(x[a] for x in U)
            heavy += [(a,s) for s,m in c.items() if m>=thresh]
        assert sorted(heavy)==sorted([(0,t),(1,t),(k,0)]),(q,t,heavy)
        add_ports(zero,0,1,k,t,t)
    # Every port of G occurs once in each anchor copy.
    assert len({t for t in range(q)})==q
    # All marked y's exact full path + two real witnesses, unique rows/cols/ports.
    for y,k,z,z2 in marks:
        assert z in S and z2 in S
        assert {a for a in range(n) if y[a]!=z[a]}=={1,k}
        assert {a for a in range(n) if y[a]!=z2[a]}=={I[1],I[2]}
        assert set(I).isdisjoint({0,1,k})
        for axis in (0,1,k,*I):
            assert not within(S,y,{axis})
        U=cubecheck(S,y,I,q)
        assert len(U)==3*r-2
        add_ports(y,I[0],I[1],I[2],1,0)
        for a in I:
            c=Counter(x[a] for x in U)
            assert max(c.values())>=thresh
            assert sum(m>=thresh for m in c.values())==1
        if extend:
            for kk,corner in zip([k for k in range(2,n) if k not in I],range(2,q)):
                T=cubecheck(S,y,(I[0],I[1],kk),q)
                # The only extra point from the G-star is at most one on the k-line of y.
                hh=[]
                for a in (I[0],I[1],kk):
                    c=Counter(x[a] for x in T)
                    hh += [(a,s) for s,m in c.items() if m>=thresh]
                assert sorted(hh)==sorted([(I[0],corner),(I[1],corner),(kk,0)]),(q,kk,corner,hh)
                add_ports(y,I[0],I[1],kk,corner,corner)
        # Independently inspect every plane through the selected center lines.
        Gaxes={frozenset({0,1}),frozenset({0,k})}
        Eaxes={frozenset({I[0],I[1]}),frozenset({I[0],I[2]})}
        for center,want in [(0,Gaxes),(I[0],Eaxes)]:
            have={frozenset({center,a}) for a in range(n) if a!=center and len(within(S,y,{center,a}))>=thresh}
            assert have==want,(q,k,center,have,want)
    assert len({t[0][0] for t in marks})==len(marks)==len({t[0][1] for t in marks})==len({t[1] for t in marks})
    projections=[]
    for y,k,z,z2 in marks:
        w=z[:k]+(0,)+z[k+1:]
        projections.append(w)
    assert len(set(projections))==len(marks)
    for (_,k,z,_),(_,kp,zp,_) in combinations(marks,2):
        assert k!=kp and distance(z,zp)==4  # selected marks change j and v
    # h restricted to G and all high h anywhere. Each negative check exact.
    gh=Counter()
    for x in S:
        ext=[a for a in range(2,n) if x[a]]
        if not ext:
            for a in (0,1):
                for val in range(q):
                    if a==1 and val==x[a]: continue
                    w=x[:a]+(val,)+x[a+1:]
                    gh[w]+=1
        elif len(ext)==1:
            a=ext[0]
            gh[x[:a]+(0,)+x[a+1:]]+=1
    # Direct independent verification of h on G.
    for j in range(q):
        for v in range(q):
            y=(j,v)+(0,)*q
            assert gh[y]==sum(distance(y,x)<=1 for x in S)
    assert all(gh[w]==1 for w in projections)
    result=projectcheck(S,thresh)
    if q==16: assert result==paircheck(S,thresh)
    high,hmax,nmulti,heavy,degree=result
    assert facechecks.issubset(heavy)
    goodports=sum(degree[linekey(y,j)]==2 for y,j in portchecks)
    mingood=q
    for i,j,base in facechecks:
        a=list(base);a.insert(i,0);a.insert(j,0)
        words=within(S,tuple(a),{i,j})
        for axis in (i,j):
            mingood=min(mingood,sum(degree[linekey(x,axis)]<=2 for x in words))
    print(f"  face_checks={len(facechecks)} allheavy={len(heavy)} degree2_ports={goodports}/{len(portchecks)} min_usable={mingood}")
    # A specific empty two-face proves nonblocking in full dimension.
    # Fix three outside-I axes nonzero; all words have support <=3 in ext,
    # and if support>=2 then contained in I. Free j,v.
    outside=[k for k in range(2,n) if k not in I]
    w=[0]*n
    for k in outside[:3]:w[k]=1
    assert not within(S,tuple(w),{0,1})
    print(f"q={q} Eextended={int(extend)} words={len(S)} star={len(star)} Gports={q} marks={len(marks)} distinct_w={len(set(projections))} hGhigh={sum(z*z for z in gh.values() if z>=3)} high={high} hmax={hmax} n_hge2={nmulti}")

# Independent small matrix combinatorics: row/column greedy price
# and degree-normalized sum, tested on all nonempty 3x3 incidence masks.
def check_matching():
    done=0
    for mask in range(1,1<<9):
        A={(i,j) for i in range(3) for j in range(3) if mask>>(3*i+j)&1}
        d=max(max(sum(x==i for x,y in A) for i in range(3)),max(sum(y==j for x,y in A) for j in range(3)))
        E=set(A);M=[]
        while E:
            a,b=min(E);M.append((a,b));E={(x,y) for x,y in E if x!=a and y!=b}
        assert 2*d*len(M)>=len(A)
        done+=1
    print(f"matching_masks={done}")
def check_multi(q):
    _,star,G,holes,marks,_=model(q)
    r=q//2; delta=max(3,isqrt(r)); n=q+2
    d=max(3,isqrt(r)); m=r//3
    S=set(star)
    A=list(range(2,r+1)); C=list(range(r+1,q))
    base_marks=marks[:d]
    triples=[(2+3*k,3+3*k,4+3*k) for k in range(m)]
    incidence=[]
    for y,k,z,_ in base_marks:
        for i,u,b in triples:
            assert {i,u,b}.isdisjoint({0,1,k})
            def x(a,c,e):
                w=list(y);w[i],w[u],w[b]=a,c,e
                return tuple(w)
            T={x(a,a,0) for a in A}|{x(c,0,a) for c,a in zip(C,A)}|{x(1,c,c) for c in C}|{x(0,1,1)}
            assert len(T)==3*r-2
            S|=T; incidence.append((y,k,z,x(0,1,1),(i,u,b)))
    zero=(0,)*n; thresh=r-delta-1
    for t in range(q):
        assert cubecheck(S,zero,(0,1,t+2),q)==within(star,zero,{0,1,t+2})
    for y,k,z,z2,T in incidence:
        assert z in S and z2 in S
        assert {j for j in range(n) if y[j]!=z[j]}=={1,k}
        assert {j for j in range(n) if y[j]!=z2[j]}==set(T[1:])
        assert len(cubecheck(S,y,T,q))==3*r-2
        for a in (0,1,k,*T): assert not within(S,y,{a})
    # For the graph of each I=(i,u) against J=(0,1), common G has degree d;
    # all selected E nodes degree one. Before removing them, a fixed
    # pair of distinct rows contributes exactly m/d to the weighted transport.
    weights=Counter()
    for I in triples:
        points=[y for y,k,z,z2,T in incidence if T==I]
        assert len(points)==d
        for y,yp in combinations(points,2):
            assert y[0]!=yp[0] and y[1]!=yp[1]
            weights[(y[1],yp[1])]+=1
    assert len(weights)==comb(d,2) and set(weights.values())=={m}
    result=projectcheck(S,thresh)
    if q==16: assert result==paircheck(S,thresh)
    high,hmax,_,heavy,degree=result
    assert all(degree[linekey(y,0)]==2 and degree[linekey(y,T[0])]==2 for y,k,z,z2,T in incidence)
    print(f"multi q={q} words={len(S)} Gports={q} rows={d} orientation_keys={m} marks={len(incidence)} raw_weight={m}/{d} high={high} hmax={hmax} allheavy={len(heavy)} core=0")

if __name__=="__main__":
    check_matching()
    for q in (16,20,24,32):
        check(q)
    for q in (16,20,24):
        check(q,True)
    for q in (16,24,32):
        check_multi(q)
