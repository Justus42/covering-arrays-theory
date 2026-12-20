#!/usr/bin/env python3
"""Machbarkeitsrechnung: fuer jede Gruppe G (Datei aus groups.py) Ordnung, Bahnen auf Spaltentripeln,
Zahl der Tupelklassen (Bahnen von G auf (Tripel, Symboltripel)), Suchvariablen und noetige Deckungsquote.
Aufruf: feasibility.py q k Ziel-N grpfile m f const ..."""
import sys, itertools
def closure(gens,kq):
    I=tuple(range(kq)); el={I}; fr=[I]
    while fr:
        h=fr.pop(); 
        for g in gens:
            x=tuple(g[h[i]] for i in range(kq))
            if x not in el: el.add(x); fr.append(x)
    return list(el)
def main():
    q,k,N=map(int,sys.argv[1:4]); rest=sys.argv[4:]
    T=list(itertools.combinations(range(k),3)); need=len(T)*q**3
    print(f"q={q} k={k} Ziel N<={N}: Tupel {need}, pro Zeile {len(T)} Tripel, Mindestdeckung N*C(k,3)/Tupel = {N*len(T)/need:.3f}")
    for i in range(0,len(rest),4):
        fn,m,f,cst=rest[i],int(rest[i+1]),int(rest[i+2]),int(rest[i+3])
        L=open(fn).read().split('\n'); ng=int(L[0]); gens=[list(map(int,L[1+j].split())) for j in range(ng)]
        G=closure(gens,k*q)
        # Bahnen auf Spaltentripeln
        corb=set()
        for t in T:
            corb.add(min(tuple(sorted(g[c*q]//q for c in t)) for g in G))
        # Tupelklassen (Burnside: Fixpunkte zaehlen)
        fix=0
        for g in G:
            for t in T:
                im=tuple(sorted(g[c*q]//q for c in t))
                if im!=t: continue
                # Symboltripel s mit g(t,s)=(t,s)
                for s in itertools.product(range(q),repeat=3):
                    ok=True; img={}
                    for c,v in zip(t,s):
                        y=g[c*q+v]; img[y//q]=y%q
                    if all(img[c]==v for c,v in zip(t,s)): fix+=1
        ncls=fix//len(G)
        N=m*len(G)+f+(q if cst else 0)
        print(f"{fn}: |G|={len(G)}  Tripelbahnen={len(corb)}  Tupelklassen={ncls}  Variablen={(m+f)*k} (m={m}, f={f}, const={cst})  N={N}  Deckungsquote={N*len(T)/need:.3f}")
main()
