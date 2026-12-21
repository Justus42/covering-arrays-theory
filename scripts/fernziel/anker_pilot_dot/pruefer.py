#!/usr/bin/env python3
from collections import Counter
from itertools import combinations, product
from random import Random

def project(x, keep):
    return tuple(x[i] for i in keep)

def arrays(q,thin=False):
    n=q+2; h=q//2
    cube={tuple(h*b for b in eps) for eps in product((0,1), repeat=n)}
    plus={x for x in cube if sum(x)%q==0}
    minus=cube-plus
    base={x+((-sum(x))%q,) for x in product(range(q),repeat=n-1)}
    remove=set()
    for z in product((0,h),repeat=q-4):
        # The common center has even cube parity and anchors 0,0.
        y=(sum(z)%q,0,0,0)+z+(0,0)
        for e in ((0,1),(2,3)):
            i,j=e
            r=list(y);r[i]=1;r[j]=(y[i]+y[j]-1)%q
            r=tuple(r)
            assert all(r[k] not in (0,h) for k in e)
            assert r in base-cube
            remove.add(r)
    back=base-plus-remove
    if thin:
        assert q==4
        keep=list(combinations(range(n),q))
        m=Counter((k,project(x,k)) for x in back|plus for k in keep)
        seq=sorted(back);Random(17).shuffle(seq)
        for x in seq:
            keys=[(k,project(x,k)) for k in keep]
            if min(m[k] for k in keys)>1:
                back.remove(x)
                for k in keys:m[k]-=1
    return back|plus,back|minus

def audit(q,thin=False):
    a,b=arrays(q,thin);n=q+2;ds=list(combinations(range(q),2))
    K=list(combinations(range(n),q))
    all_m=[]
    for s in (a,b):
        for k in combinations(range(n),n-1):
            assert len({project(x,k) for x in s})==len(s)
        m={k:Counter(project(x,k) for x in s) for k in K}
        assert all(len(v)==q**q for v in m.values())
        all_m.append(m)
    assert all_m[0]==all_m[1]
    assert all({project(x,k) for x in a}=={project(x,k) for x in b}
               for k in combinations(range(n),n-1))
    m=all_m[0]
    fe={e:tuple(i for i in range(n) if i not in e) for e in ds}
    U={e:Counter() for e in ds}; V={e:Counter() for e in ds}
    for e,k in fe.items():
        for key,c in m[k].items():
            U[e][key[:-1]]+=c-1
            V[e][key[:-2]+(key[-1],)]+=c-1
    E=((0,1),(2,3)); e,f=E
    def data(s,cut):
        I=P=Wnear=Wfar=Wfocus=T=Tfocus=0; table=Counter()
        for x in s:
            ids={e:project(x,k) for e,k in fe.items()}
            heavy=[e for e,key in ids.items() if m[fe[e]][key]>=cut]
            I+=len(heavy)
            for d1,d2 in combinations(heavy,2):
                if set(d1)&set(d2):Wnear+=1
                else:Wfar+=1
            if e in heavy and f in heavy:
                table[x[-2:]]+=1;Wfocus+=1
            for d1,d2 in combinations(ds,2):
                key=ids[d2]
                u=U[d1][ids[d1][:-1]]
                v=V[d2][key[:-2]+(key[-1],)]
                T+=u*v
                if (d1,d2)==E:Tfocus+=u*v
        return I,Wnear,Wfar,Wfocus,T,Tfocus,dict(sorted(table.items()))
    print(f'q={q}, ausgeduennt={thin}, N={len(a)}, d={len(a)-q**q}, '
          f'|Differenz|={len(a^b)}, alle Projektionen auf {q} und {q+1} Spalten gleich')
    print('  tuple: I, W_angrenzend, W_getrennt, W_Fokus, Summe_T, T_Fokus')
    for cut in ([2,3,4] if thin else [q]):
        vals=[data(s,cut) for s in (a,b)]
        print('  Schwelle',cut,'plus',vals[0][:6],'minus',vals[1][:6])
        print('  Fokus-Labeldelta', {k: vals[0][6].get(k,0)-vals[1][6].get(k,0)
              for k in sorted(vals[0][6].keys()|vals[1][6].keys())
              if vals[0][6].get(k,0)!=vals[1][6].get(k,0)})
        if not thin:
            assert tuple(x-y for x,y in zip(vals[0][:6],vals[1][:6]))==(0,0,2**(q-4),2**(q-4),2**(q-4),2**(q-4))

if __name__=='__main__':
    audit(4)
    audit(4,True)
