#!/usr/bin/env python3
"""Erzeuger fuer gsa.c: jede Gruppe als Liste von Abbildungen (Spalte,Symbol)->(Spalte,Symbol),
kodiert als Liste der Laenge k*q mit Eintrag c'*q+s' fuer Index c*q+s.
Aufruf: groups.py <name> <datei>"""
import sys

def gf(p, n):
    """Elemente von GF(p^n) als Ints 0..p^n-1 (Basis-p-Ziffern), Addition/Multiplikation."""
    polys = {(2,3):[1,1,0,1], (3,2):[2,2,1]}   # x^3+x+1 ; x^2+2x+2 (primitiv ueber F3: x^2 = x+1 -> x^2-x-1 = x^2+2x+2)
    Q = p**n
    if n == 1:
        return Q, (lambda a,b:(a+b)%p), (lambda a,b:(a*b)%p)
    mod = polys[(p,n)]  # Koeffizienten von niedrig nach hoch, monisch
    def dig(a): return [(a//p**i)%p for i in range(n)]
    def und(d): return sum(x*p**i for i,x in enumerate(d))
    def add(a,b): return und([(x+y)%p for x,y in zip(dig(a),dig(b))])
    def mul(a,b):
        da,db=dig(a),dig(b); r=[0]*(2*n)
        for i,x in enumerate(da):
            for j,y in enumerate(db): r[i+j]=(r[i+j]+x*y)%p
        for d in range(2*n-1,n-1,-1):
            c=r[d]
            if c:
                for i in range(n+1): r[d-n+i]=(r[d-n+i]-c*mod[i])%p
        return und(r[:n])
    return Q, add, mul

def mk(k,q,colperm,symperms):
    """colperm: Liste k; symperms: Liste von k Listen (Symbolperm je Quellspalte)."""
    return [colperm[c]*q+symperms[c][s] for c in range(k) for s in range(q)]

def ident_sym(k,q): return [list(range(q)) for _ in range(k)]

def build(name):
    gens=[]
    if name.startswith('triv'):
        q,k=map(int,name.split('_')[1:]); gens=[mk(k,q,list(range(k)),ident_sym(k,q))]
    elif name.startswith('symshift'):          # Z_q: s->s+1 in allen Spalten (q prim)
        q,k=map(int,name.split('_')[1:]); gens=[mk(k,q,list(range(k)),[[(s+1)%q for s in range(q)]]*k)]
    elif name.startswith('symaff'):            # AGL(1,q) auf Symbolen, alle Spalten gleich (q prim)
        q,k=map(int,name.split('_')[1:]); g=next(a for a in range(2,q) if len({pow(a,i,q) for i in range(q-1)})==q-1)
        gens=[mk(k,q,list(range(k)),[[(s+1)%q for s in range(q)]]*k), mk(k,q,list(range(k)),[[(g*s)%q for s in range(q)]]*k)]
    elif name.startswith('agl'):               # agl_P_N_q_k: AGL(1,P^N) auf den ersten P^N Spalten, Rest fest; Symbole fest
        P,N,q,k=map(int,name.split('_')[1:]); Q,add,mul=gf(P,N)
        prim=next(a for a in range(2,Q) if len({_pow(mul,a,i) for i in range(Q-1)})==Q-1)
        for amap in ([add(x,1) for x in range(Q)], [mul(x,prim) for x in range(Q)]):
            gens.append(mk(k,q,amap+list(range(Q,k)),ident_sym(k,q)))
        if name.endswith('_sq'): pass
    elif name.startswith('cyc'):               # cyc_n_q_k: Z_n zyklisch auf ersten n Spalten, Symbole fest
        n,q,k=map(int,name.split('_')[1:])
        gens=[mk(k,q,[(c+1)%n for c in range(n)]+list(range(n,k)),ident_sym(k,q))]
    elif name.startswith('cycsh'):
        pass
    else: raise SystemExit('unknown '+name)
    return k,q,gens

def _pow(mul,a,i):
    r=1
    for _ in range(i): r=mul(r,a)
    return r

if __name__=='__main__':
    name,out=sys.argv[1],sys.argv[2]
    if name.startswith('cycsh'):   # cycsh_n_q_k: Spalten zyklisch (erste n) UND Symbol +1 in allen Spalten (q prim)
        n,q,k=map(int,name.split('_')[1:])
        gens=[mk(k,q,[(c+1)%n for c in range(n)]+list(range(n,k)),[[(s+1)%q for s in range(q)]]*k)]
    elif name.startswith('frob'):  # frob_p_d_q_k: x->a x + b auf F_p-Spalten, a in Untergruppe Ordnung d; Symbole fest
        p,d,q,k=map(int,name.split('_')[1:])
        g=next(a for a in range(2,p) if len({pow(a,i,p) for i in range(p-1)})==p-1); a=pow(g,(p-1)//d,p)
        gens=[mk(k,q,[(c+1)%p for c in range(p)]+list(range(p,k)),ident_sym(k,q)),
              mk(k,q,[(c*a)%p for c in range(p)]+list(range(p,k)),ident_sym(k,q))]
    else:
        k,q,gens=build(name)
    with open(out,'w') as fh:
        fh.write(f"{len(gens)}\n")
        for g in gens: fh.write(' '.join(map(str,g))+'\n')
