#!/usr/bin/env python3
"""SAT-Kodierung einer Zeile bei p = 11 mit erzwungener Symmetrie (Dokument §5).

Zeile: Faerbung der 165 Tripel aus {0..10} mit zehn Farben, jede Farbklasse
paar-disjunkt, jede Ecke in jeder Farbe Grad >= 4 (<= 5 folgt).  Symmetrie:
  SYM=2 (Vorgabe): Punktinvolution sigma = (0 1)(2 3)(4 5)(6 7)(8 9), 10 fest;
        Farbwirkung tau mit Fixfarben 0,1 und Paaren (2 3)(4 5)(6 7)(8 9)
        (nach Astra §3 hat jede Zeileninvolution genau einen Fixpunkt und
        genau zwei feste Farben; jede solche Lage ist hierzu konjugiert).
  SYM=5: Astras Rotation x -> x+2 mod 10 (10 fest), Farbe c -> c+2 (Kontrolle).
Optional argv[1]: zehn Zellgroessen (Komma-Liste) als exakte Vorgabe.
Variablen: Tripel n (lexikographisch), Farbe c -> Variable 10 n + c + 1.
"""
import itertools, sys
p=11;q=10;lo=4
sizes=list(map(int,sys.argv[1].split(','))) if len(sys.argv)>1 else None
TR=list(itertools.combinations(range(p),3)); TI={T:i for i,T in enumerate(TR)}
import os
if os.environ.get('SYM','2')=='5':
    sig=lambda x: x if x==10 else (x+2)%10   # Astras R: (j,u)->(j+1,u) mit Punkt 2j+u
    tau=lambda c: (c+2)%10
else:
    sig=lambda x: x if x==10 else x^1
    tau=lambda c: c if c<2 else c^1
nv=0; cl=[]
def new():
    global nv; nv+=1; return nv
def amo(l):
    for x,y in itertools.combinations(l,2): cl.append([-x,-y])
def card(lits,k,exact=False):
    # sequential counter: at least k (and at most k if exact)
    n=len(lits); s=[[new() for j in range(k+2)] for i in range(n+1)]
    # s[i][j] <-> among first i at least j
    for i in range(n+1):
        cl.append([s[i][0]])
    for j in range(1,k+2): cl.append([-s[0][j]])
    for i in range(1,n+1):
        x=lits[i-1]
        for j in range(1,k+2):
            cl.append([-s[i-1][j],s[i][j]]); cl.append([-x,-s[i-1][j-1],s[i][j]])
            cl.append([-s[i][j],s[i-1][j],x]); cl.append([-s[i][j],s[i-1][j],s[i-1][j-1]])
    cl.append([s[n][k]])
    if exact: cl.append([-s[n][k+1]])
X={(T,c):new() for T in TR for c in range(q)}
for T in TR:
    cl.append([X[(T,c)] for c in range(q)]); amo([X[(T,c)] for c in range(q)])
    sT=tuple(sorted(sig(x) for x in T))
    for c in range(q): cl.append([-X[(T,c)],X[(sT,tau(c))]])
for i,j in itertools.combinations(range(p),2):
    sup=[T for T in TR if i in T and j in T]
    for c in range(q): amo([X[(T,c)] for T in sup])
for i in range(p):
    sup=[T for T in TR if i in T]
    for c in range(q): card([X[(T,c)] for T in sup],lo)
if sizes:
    for c in range(q): card([X[(T,c)] for T in TR],sizes[c],exact=True)
print("p cnf",nv,len(cl))
for c in cl: print(*c,0)
