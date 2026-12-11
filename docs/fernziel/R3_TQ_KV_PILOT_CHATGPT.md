# KV-PILOT — Gate und Rang-4-Gegenmodelltest

**Ergebnis:** Gate bestanden, alle 59 Verkürzungen und 26 vorgegebenen Paar-Lochschnitte geprüft, alle drei Hammingcode-Kontrollen bestanden. Im periodischen Rang-4-Modell gibt es **keine** Folge mit beschränktem Quotientenüberschuss δ und Ω(q³) Quotientenlöchern: eine elementare Kollisionsschranke ergibt gleichmäßig O_δ(q²), für δ=1 sogar höchstens q. Die endlichen Maximierungsaufgaben sind für q=3 exakt, für q=4,5,7 nicht entschieden. Kein Gegenbeispiel zu KV-H; kein Beweis von KV-H für allgemeine kurze Arrays.

## 0. Lesestand, Modellwahl und Budget

Repo `Justus42/covering-arrays-theory`, Zweig `claude/synthese-kv`, fixierter Commit [`e6854425f3bfaf71d31d40b53f3842c0bbae03de`](https://github.com/Justus42/covering-arrays-theory/commit/e6854425f3bfaf71d31d40b53f3842c0bbae03de).

Gelesen an diesem Commit (Pfade unter `docs/fernziel/`):

- `AUFTRAG_CHATGPT_KV_PILOT.md` (Blob `59daa0d1a98900e20c3ec649e3714862be1a20ae`);
- `R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md`, KV1, KV-H, KV-A, §4 (Blob `ea1e252b87195d12c4333d9a9976b7c57e34eb67`);
- `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §§3–4 (Blob `b4b892d5b05a9dc590784a8c4cf499832ee406e3`);
- `R3_TQ_GEGENLESE_MK_KAPAZITAET_CHATGPT.md` §7, Eingaben (Blob `d7c1011e9b0fee45d8cd40e1497585fe9b548723`).

Originalarrays: `chrispbsmolen/ca-tools @ 0030f9bd97c2692e8de8254beb92e18f6b20a644`, `table/arrays/CA_340_4_6_4.txt` und `CA_4250_5_7_5.txt`. Die Originaldateien wurden im früheren MK-Bericht in verlustfreier Form abgelegt; hier werden genau diese Eingaben expandiert und mit den dort aus dem Original bestimmten Prüfwerten (Git-Blob für q=4, kanonisches FNV1a32 für beide) abgeglichen. Der Git-Blob der q=5-Quelldatei ist `4f4858081773adae81940662b027aeaf4732611d`; aus der umsortierten Menge wird dieser nicht erneut rekonstruiert.

Ein Durchgang in Teilfragenreihenfolge. Für den endlichen Maximierungstest ist δ=1 gewählt (kleinster positiver Überschuss). Je q eine explizite Spaltenkonfiguration, keine Enumeration aller Rang-4-Matrizen; bei q=3 sind sämtliche zulässigen Matrizen wegen k=4 und Rang 4 äquivalent. Die allgemeine Kontrollschranke in §2.3 gilt dagegen für **alle** zulässigen Spaltenkonfigurationen und alle δ. Keine q+2-Spalten-Suche. q=7 nur Kurztests. Keine Repoänderung.

Rechenbudget: Z3 QF_FD über die installierte C-API, Laufzeitlimits 8 s bzw. 5 s pro Entscheidung; anschließend für q=3 eine vollständige kleine C++-Enumeration innerhalb desselben Piloten. Die im Log gemessenen Solverzeiten summieren sich auf etwa 21,1 s (q=3), 21,0 s (q=4), 15,2 s (q=5), 10,6 s (q=7); jeweils weit unter 15 min. Nach der analytischen Kontrollschranke keine weiteren Optimierungsläufe. Zeitlimit = nicht entschieden, kein UNSAT. Keine Behauptung, das volle erlaubte Budget ausgeschöpft zu haben. Die C++-Enumeration ist kein Solver-UNSAT-Zertifikat, sondern ein separater vollständiger Suchalgorithmus für q=3 mit einsehbarer Abbruchlogik.

## 1. Gate KV1 (Messung)

### 1.1 Verfahren

Für jedes globale Array S wird die 2-Flächenlochfreiheit unabhängig aus dem Booleschen Belegungstensor geprüft. Für jede gestrichene Koordinate i wird `A=π_{−i}(S)` per OR gebildet. `P` enthält genau die Punkte mit einfacher Faser und mit je einem A-Punkt auf allen k=q+1 Geraden durch den Punkt. Die Fasergröße ist eine Summe in i; die Geradengrößen in A sind unabhängig davon berechnet.

Für jede Farbe a wird die verkürzte Menge T_a auf 2-Flächenlochfreiheit geprüft. `s_a=|T_a|−b`, `r_a=|T_a\P|`; die Lochmaske H_a ist das Komplement der Vereinigung aller belegten Koordinatengeraden von T_a (Radius 1 einschließlich Zentrum). Geprüft werden:

- `|P| ≥ B−d−2qδ ≥ B−(2q+1)d`, `δ=|A|−B`;
- `h_a ≥ (q−1)b−(2q+1)d−s_a` sowie die schärfere lokale Schranke `h_a ≥ |P|−|T_a|`;
- punktweise `P\T_a ⊆ H_a`, `Σ_a s_a=d`, `Σ_a r_a=|S|−|P|`;
- für zwei feste Farbpaare pro i: `|H_a∩H_{a'}| ≥ (q−2)b−(2q+1)d−s_a−s_{a'}`; auch die exakte Anzahl privater Punkte in diesem Schnitt, `|P|−|T_a|−|T_{a'}|+r_a+r_{a'}`, ist eine geprüfte Untergrenze.

`B=q^q`, `b=B/q`. Die Paarwahl ist (0,1) und (q−2,q−1). Koordinaten i sind 1-basiert, Farben 0-basiert. Die Zahlen in den Vektoren stehen in Farbreihenfolge.

### 1.2 CA(340;4,6,4), B=256, b=64, d=84

| i | δ | P | P-Untergrenze | s je a | h je a | r je a | Lochschnitte |
|---:|---:|---:|---:|---|---|---|---|
| 1 | 82 | 27 | -484 | 23, 21, 19, 21 | 71, 67, 64, 68 | 80, 77, 75, 81 | 20, 20 |
| 2 | 82 | 25 | -484 | 21, 22, 22, 19 | 67, 79, 71, 68 | 78, 81, 80, 76 | 22, 19 |
| 3 | 82 | 26 | -484 | 20, 23, 22, 19 | 70, 68, 75, 66 | 77, 80, 79, 78 | 19, 22 |
| 4 | 81 | 24 | -476 | 22, 20, 20, 22 | 72, 69, 73, 67 | 79, 79, 77, 81 | 20, 21 |
| 5 | 80 | 27 | -468 | 20, 22, 23, 19 | 66, 71, 73, 67 | 76, 79, 81, 77 | 19, 21 |
| 6 | 82 | 24 | -484 | 21, 22, 20, 21 | 71, 67, 68, 72 | 79, 81, 78, 78 | 23, 20 |

### 1.3 CA(4250;5,7,5), B=3125, b=625, d=1125

| i | δ | P | P-Untergrenze | s je a | h je a | r je a | Lochschnitte |
|---:|---:|---:|---:|---|---|---|---|
| 1 | 1125 | 0 | -9250 | 225, 225, 225, 225, 225 | 1275, 1275, 1275, 1275, 1275 | 850, 850, 850, 850, 850 | 600, 600 |
| 2 | 1125 | 125 | -9250 | 225, 225, 225, 225, 225 | 1250, 1250, 1250, 1250, 1250 | 825, 825, 825, 825, 825 | 500, 500 |
| 3 | 1125 | 250 | -9250 | 225, 225, 225, 225, 225 | 1200, 1200, 1200, 1200, 1200 | 800, 800, 800, 800, 800 | 575, 575 |
| 4 | 1125 | 125 | -9250 | 225, 225, 225, 225, 225 | 1200, 1200, 1200, 1200, 1200 | 825, 825, 825, 825, 825 | 575, 575 |
| 5 | 1125 | 125 | -9250 | 225, 225, 225, 225, 225 | 1325, 1325, 1325, 1325, 1325 | 825, 825, 825, 825, 825 | 625, 625 |
| 6 | 1125 | 0 | -9250 | 375, 250, 125, 0, 375 | 1875, 1000, 500, 0, 1500 | 1000, 875, 750, 625, 1000 | 375, 0 |
| 7 | 1125 | 625 | -9250 | 250, 250, 250, 250, 125 | 1000, 1000, 1000, 1000, 500 | 750, 750, 750, 750, 625 | 375, 375 |

**Urteil (Messung):** beide Gates bestanden. Alle arithmetischen KV1-Untergrenzen sind an diesen relativ überschussreichen Arrays negativ (q=4: h-Untergrenzen −587 bis −583; q=5: −10250 bis −9875). Ihre Erfüllung allein wäre eine schwache Kontrolle. Deshalb prüft der Code zusätzlich die punktweise private Inklusion und die schärferen privaten Paaruntergrenzen. Auch diese bestehen. In q=5, i=6, a=3 liegt tatsächlich ein kurzes Array mit s=0 und h=0 vor. Aus den Messwerten folgt keine Aussage über das asymptotische billige Fenster.

### 1.4 Hammingcode-Positivkontrolle (Messung)

Unabhängige Konstruktion über F_q mit Prüfmatrix der Länge q+1, deren Spalten (1,a) für alle a∈F_q und (0,1) sind. Für q=4 verwendet der Code F_2[X]/(X²+X+1), nicht Z/4Z. Der vollständige Raum wird enumeriert; die Codewörter, alle 2-Flächen und die Radius-1-Überdeckung werden direkt gezählt.

| q | Länge | b | s | h | Gate |
|---:|---:|---:|---:|---:|---|
| 3 | 4 | 9 | 0 | 0 | bestanden |
| 4 | 5 | 64 | 0 | 0 | bestanden |
| 5 | 6 | 625 | 0 | 0 | bestanden |

## 2. Periodischer Pilot

### 2.1 Modell und exaktes Minimum δ (Beweis + Messung)

Sei k=q+1. In F_q⁴ bezeichne L_i=F_q λ_i für die nichtparallelen Spaltenrichtungen, U=∪_i L_i. Weil L_i∩L_j={0} für i≠j, gilt |U|=1+(q+1)(q−1)=q². Der Quotient eines Radius-1-Balls um einen Punkt mit Syndrom w ist w+U. Das Modell verlangt, dass W jede der q² Nebenklassen jedes L_i+L_j trifft. Der minimale mögliche Überschuss ist δ≥0.

Die getestete Spaltenfamilie lautet

`λ_a=(1,a,[a=0],[a=1])` für a∈F_q, `λ_∞=(0,1,0,0)`.

Die ersten zwei Komponenten sind die q+1 projektiven Richtungen in F_q²; die gesamte Matrix hat Rang 4, weil λ_2 und λ_∞ die ersten beiden Koordinaten aufspannen und λ_0, λ_1 die beiden weiteren erzeugen. Das ist auch im Code per vollständiger Spannenumeration geprüft. `W0={(0,0,u,v):u,v∈F_q}` trifft jede Nebenklasse jedes 2-Raums exakt einmal: die Projektion auf die ersten zwei Komponenten ist auf jedem L_i+L_j ein Isomorphismus, und W0 ist ihr Kern. Also ist **δ_min=0**, global über die zulässigen Matrizen und bei jeder ausgewählten Matrix. Jede Nebenklasse der Quotientenbälle ist dann überdeckt (auch direkt gezählt). Addition eines beliebigen Punkts außerhalb W0 liefert δ=1 und immer noch h_quot=0. Das zeigt, dass das Modell mit δ=1 nicht leer ist; es ist keine positive Lochkontrolle.

### 2.2 Endlicher Maximierungstest (rechnergestützt)

Das Z3-Modell hat Boolesche Variablen X_w für w∈W und Y_x für unbedeckte Quotientenpunkte. Bedingungen:

1. `Σ X_w=q²+1`;
2. jede Nebenklasse aller 2-Räume enthält mindestens ein X_w;
3. `Y_x ↔ ¬∨_{w∈x+U} X_w` (U ist symmetrisch);
4. für den Entscheidungstest `Σ Y_x≥t`. Bei t>0 darf durch Translation von W ein Loch auf 0 normiert werden; daher `Y_0=true` ohne Einschränkung.

Der Code prüft SAT-Zeugen (falls einer gefunden wird) nochmals direkt durch Nebenklassenabdeckung und Vereinigungsbildung. Die theoretische Obergrenze q bei δ=1 wird unten unabhängig bewiesen. Die ganzzahligen Intervalle sind garantierte Schranken, keine Schätzungen.

| q | q² | δ_min | h_quot(δ=0) | größtes h_quot bei δ=1 | Status |
|---:|---:|---:|---:|---:|---|
| 3 | 9 | 0 | 0 | 0 | exakt, vollständige Enumeration |
| 4 | 16 | 0 | 0 | [0,4] | nicht entschieden |
| 5 | 25 | 0 | 0 | [0,5] | nicht entschieden |
| 7 | 49 | 0 | 0 | [0,7] | nicht entschieden, Kurztest |

Die Z3-Einzelentscheidungen laufen sämtlich ins gesetzte Kurzzeitlimit (auch q=3). Sie sind nicht als UNSAT gewertet. Für q=3 schließt der folgende zusätzliche vollständige Suchlauf diese Lücke:

Da k=4, ist jede Rang-4-Matrix ein Basiswechsel. Wir rechnen daher im Koordinatenbasis-Modell: 81 Punkte, Hammingradius 1, sechs Paarprojektionen. Bei einem Loch ist 0 durch Translation als Loch annehmbar; alle ausgewählten Wörter haben Gewicht ≥2. Jede der sechs Projektionen hat 9 Zellen, bei 10 Wörtern genau eine doppelt belegte Zelle und sonst einfache Belegung. Ein Wort darf folglich in einer Orientierung, in der bereits eine Doppelbelegung entstanden ist, keine weitere belegte Projektionszelle treffen. Der C++-Algorithmus verzweigt über alle zulässigen Wörter in einer noch ungedeckten Zelle (mit möglichst wenigen Kandidaten), aktualisiert die Projektionsmaske und das sechsstellige Duplikatbitfeld. Jede mögliche Lösung hat ein Wort in der gewählten Zelle, sodass die Verzweigung vollständig ist; die Zahl noch leerer Zellen ist höchstens sechsmal die Anzahl noch verfügbarer Wörter, sonst Abbruch. Ein schon gewähltes Wort kann nicht erneut gewählt werden, weil es keine neue Zelle deckt. Die Suche kann nicht versehentlich einen gültigen Satz von 10 Wörtern übergehen, indem sie bereits bei 9 vollständigen Wörtern stoppt: 9 deckende Wörter bilden einen perfekten Code und sind mit Loch 0 unvereinbar. Der Lauf besucht 1597 Knoten, keine vollständige Lösung mit 10 Wörtern; ein Loch ist unmöglich. Die konstruktive δ=1-Kontrolle realisiert h=0, also ist das Maximum exakt 0. Keine Extrapolation dieser Enumeration.

### 2.3 Kontrollschranke: kein asymptotisches Rang-4-Gegenmodell (Beweis, eigene Handherleitung)

Der Auftrag verlangt einen Hinweis, warum das Pilotmodell gegebenenfalls nicht funktioniert. Hier genügt eine kleine, universelle Paar-Kollisionsrechnung; sie ist unabhängig von Solver, q-Wahl und Spaltenfamilie. Die obere Schranke für den Solver in §2.2 beruht auf derselben Rechnung. Dies ist ein mathematischer Hinweis innerhalb des Pilotmodells, keine allgemeine neue Theorie für kurze Arrays.

Schreibe `H=|F_q⁴\(W+U)|`, `N_W=q²+δ`, und `r_x=#{w∈W:x∈w+U}`. Dann ist

`Σ_x r_x=(q²+δ)q²` und `#{x:r_x>0}=q⁴−H`.

Also exakt

`H+δq²=Σ_x (r_x−1)_+ ≤ Σ_x binom(r_x,2)`.

Für jedes ungeordnete Paar verschiedener Spalten i,j bezeichne mit `C_ij` die Summe der Anzahlen ungeordneter W-Paare in den einzelnen Nebenklassen von L_i+L_j. In jeder Orientierung sind alle q² Nebenklassen nichtleer. Mit Größen `1+e_c`, `e_c≥0`, `Σ_c e_c=δ` gilt

`C_ij=Σ_c binom(1+e_c,2) ≤ binom(1+δ,2)`.

Setze `C=Σ_{i<j} C_ij`. Wir zeigen `Σ_x binom(r_x,2)≤2C`. Dazu fixiere verschiedene w,w'∈W und z=w'−w≠0; sei `p(z)=#{ {i,j}: z∈L_i+L_j }` (mit Orientierungsmultiplizität, auch wenn zwei erzeugte Räume gleich sind). Die Zahl der gemeinsamen Punkte von w+U und w'+U ist höchstens `2p(z)`:

- Liegt z auf keiner Spaltengeraden L_i, kann ein gemeinsamer Punkt x weder w noch w' sein. Die von null verschiedenen Richtungen von x−w und x−w' sind eindeutig und verschieden. Für jedes geordnete Paar (i,j) ist die Darstellung eindeutig, weil L_i∩L_j={0}; höchstens zwei gemeinsame Punkte je ungeordnetem Paar, nur wenn z∈L_i+L_j.
- Liegt z auf L_l, sind die q Punkte der gemeinsamen affinen l-Geraden (einschließlich w,w') sämtlich gemeinsame Punkte. Die q Orientierungspaare mit l gehören zu p(z). Außerhalb dieser Geraden müssen die beiden Richtungen verschieden von l und voneinander sein, liefern also höchstens `2(p(z)−q)` weitere gemeinsame Punkte. Insgesamt höchstens `q+2(p(z)−q)≤2p(z)`.

Doppelte Zählung der gemeinsamen Punkte über W-Paare ergibt die behauptete Ungleichung, denn `Σ_{w<w'} p(w'−w)=C`. Somit

**`H+δq² ≤ 2 C ≤ 2 binom(q+1,2) binom(δ+1,2)`.**

Explizit:

**`H ≤ q(q+1) δ(δ+1)/2 − δq² = δ[(δ−1)q²+(δ+1)q]/2`.**

Für δ=0 folgt H=0; für δ=1 folgt H≤q; für jede feste Obergrenze C₀ von δ gilt H=O_{C₀}(q²). Diese Rechnung wird im Code an sämtlichen ausgegebenen W-Kontrollen durch direkt gezählte Kugelüberlappungen und Nebenklassenpaarzahlen geprüft. Der Beweis selbst ist universell und benutzt keine endliche Extrapolation. Die Herleitung ist noch nicht unabhängig gegengelesen.

Für T=Λ⁻¹(W) ist der Fasermultiplikator `f=q^(q−3)`, also `b=q²f`, `s=δf`, `h(T)=Hf`. Aus dem billigen Kurzarrayfenster `s≤C₀ b/q²` folgt `δ≤C₀`, und deshalb

`h(T)/(qb)=H/q³=O_{C₀}(1/q) → 0`.

Sogar `h(T)≤O_{C₀}(q²s)` für δ≥1 (und h=0 für δ=0). **KV-H ist damit im gesamten vorgeschriebenen Rang-4-Pilotmodell mit paarweise unabhängigen Spalten bewiesen**, nicht allein für die vier getesteten Alphabetgrößen oder eine feste Spaltenfamilie. Das Resultat gilt nicht automatisch für höhere Quotientenränge oder nichtperiodische Mengen; dort ist die Summe der Paarüberschüsse nicht durch eine konstante δ beschränkt. Keine Aussage über die allgemeine Wahrheit von KV-H.

## 3. Kurze Deutung (zwei Sätze)

KV-H wird durch den periodischen Pilot nicht verworfen: Die universelle Kollisionsschranke verhindert sogar unabhängig von den teilweise nicht entschiedenen kleinen Maximierungsaufgaben jede Ω(q³)-Lochzahl bei δ=O(1) im Rang-4-Modell. Für allgemeine kurze Arrays bleibt KV-H offen, da der Pilot nur die Klasse mit beschränktem Quotientenüberschuss und paarweise unabhängigen Richtungen abdeckt.

## 4. Vollständiger ausgeführter Code

Aufruf 1: `OPENBLAS_NUM_THREADS=1 python kv_pilot.py > kv_pilot_raw.txt 2>&1`.

### 4.1 kv_pilot.py (inklusive exakter Eingabekodierung)

```python
Q4_HEX = """
0100200000040080820040010028041000010020040080000048080010000002
0408801002014020000200400800100000800100200000041200200100404800
0020040080000001001002004000000848001008001202400004008001002010
1000000200400800020440900100204020080004008001000020040080020001
0820040080080001100000020240080000048010010060802000000400800100
0040080010000002010020000004008082004001002804100001002004008000
1000100202404810040880100001402000020040080010000080010020000004
0004008001002000002004008000000100100200400000084800100800120240
4800100800120240000400800100200000200400800000010010020040000008
2000000400800100022044018000000410080002004008000004008001022010
0001002004088000004008001000001201002000000400808200400100200400
0080010020000004100800020042080004008010020140200002004008001000
0002004008001000008001002000000412080002004208000400801002014020
0010020040000008480000080012024000041080010020000028040080000001
0804008001002000200010040280010000200400800040111000000200480800
8200400100280410000100200400800000400800100000020100200000040080
"""
K5 = '0144100 0123400 1111100'
R5 = '0000000 0000023 0000042 0111134 0222204 0333301 0444403 0444412 0132420 0132442 0243031 0304114 0410201 0021313 0214322 0214340 0320433 0431024 0042101 0103210 0103243 0341202 0341221 0341240 0402332 0013444 0124011 0230113 0423120 0423142 0034230 0140304 0201441 0312013'

def parse(s): return [tuple(map(int,x)) for x in s.split()]
def fnv(S):
    h=2166136261
    for b in ''.join(''.join(map(str,p))+'\n' for p in sorted(S)).encode(): h=((h^b)*16777619)&0xffffffff
    return f'{h:08x}'

import sys,time,ctypes as C,ctypes.util,re
from itertools import product,combinations
from hashlib import sha1
from math import comb
import numpy as np

def unpack():
    z=bytes.fromhex(Q4_HEX)
    S4=[tuple(map(int,np.base_repr(i,base=4).zfill(6))) for i in range(4096) if z[i//8]>>(i%8)&1]
    K={tuple(sum(c*b[j] for c,b in zip(cs,parse(K5)))%5 for j in range(7)) for cs in product(range(5),repeat=3)}
    S5=[tuple((x+y)%5 for x,y in zip(r,k)) for r in parse(R5) for k in K]
    raw=''.join(' '.join(map(str,p))+'\n' for p in S4).encode()
    assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='c448e1ce8a39a97db55b48f127800be76d17aec2'
    assert len(S4)==340 and len(S5)==len(set(S5))==4250
    assert fnv(S4)=='5db70234' and fnv(S5)=='c1a300af'
    return [(4,6,S4),(5,7,S5)]

def check_short(T):
    k=T.ndim
    assert all(np.all(T.sum(axis=ij)>=1) for ij in combinations(range(k),2))
    return ~np.logical_or.reduce([np.broadcast_to(T.any(axis=j,keepdims=True),T.shape) for j in range(k)])

def gate():
    for q,n,S in unpack():
        a=np.zeros((q,)*n,dtype=bool); a[tuple(np.array(S).T)]=True
        assert all(np.all(a.sum(axis=ij)>=1) for ij in combinations(range(n),2))
        B=q**q;b=B//q;d=len(S)-B
        print(f'GATE q={q} N={len(S)} d={d} fnv={fnv(S)}',flush=True)
        for i in range(n):
            v=np.moveaxis(a,i,0); A=v.any(axis=0); delta=int(A.sum())-B
            P=(v.sum(axis=0)==1)
            for j in range(n-1): P &= A.sum(axis=j,keepdims=True)==1
            p=int(P.sum()); pl=B-d-2*q*delta
            assert p>=pl and p>=B-(2*q+1)*d
            ss=[];rs=[];holes=[]
            print(f' i={i+1} delta={delta} P={p} P_lower={pl}')
            for j in range(q):
                T=v[j]; s=int(T.sum())-b; r=int((T&~P).sum()); H=check_short(T); h=int(H.sum()); lb=(q-1)*b-(2*q+1)*d-s
                assert h>=lb and h>=p-int(T.sum()) and np.all(H[P&~T])
                ss.append(s);rs.append(r);holes.append(H)
                print(f'  a={j} s={s} h={h} r={r} h_lower={lb} private_lower={p-int(T.sum())}')
            assert sum(ss)==d and sum(rs)==len(S)-p
            for u,w in [(0,1),(q-2,q-1)]:
                inter=int((holes[u]&holes[w]).sum()); lb=(q-2)*b-(2*q+1)*d-ss[u]-ss[w]; exact=p-(b+ss[u])-(b+ss[w])+rs[u]+rs[w]
                assert inter>=lb and inter>=exact
                print(f'  pair={u},{w} intersection={inter} lower={lb} private_exact={exact}')
        print(' KV1 checks PASS',flush=True)

class Field:
    def __init__(self,q): self.q=q
    def add(self,a,b): return a^b if self.q==4 else (a+b)%self.q
    def mul(self,a,b):
        if self.q!=4:return a*b%self.q
        c=0
        while b:
            if b&1:c^=a
            a<<=1
            if a&4:a^=7
            b>>=1
        return c
    def va(self,a,b):return tuple(self.add(x,y) for x,y in zip(a,b))
    def sc(self,a,v):return tuple(self.mul(a,x) for x in v)
    def sum(self,vs,n):
        u=(0,)*n
        for v in vs:u=self.va(u,v)
        return u

def hamming():
    for q in (3,4,5):
        f=Field(q); cols=[(1,a) for a in range(q)]+[(0,1)]
        T=np.zeros((q,)*(q+1),dtype=bool)
        for x in product(range(q),repeat=q+1):
            if f.sum((f.sc(a,v) for a,v in zip(x,cols)),2)==(0,0):T[x]=True
        h=int(check_short(T).sum()); s=int(T.sum())-q**(q-1)
        assert (s,h)==(0,0)
        print(f'HAMMING q={q} N={T.sum()} s={s} h={h}',flush=True)

def setup(q):
    f=Field(q); V=list(product(range(q),repeat=4)); idx={v:i for i,v in enumerate(V)}
    cols=[(1,a,int(a==0),int(a==1)) for a in range(q)]+[(0,1,0,0)]
    lines=[{f.sc(a,c) for a in range(q)} for c in cols]; U=set.union(*lines);assert len(U)==q*q
    planes=[{f.va(a,b) for a in lines[i] for b in lines[j]} for i,j in combinations(range(q+1),2)]
    assert all(len(p)==q*q for p in planes)
    span={f.sum((f.sc(a,c) for a,c in zip(x,cols[:3]+[cols[-1]])),4) for x in product(range(q),repeat=4)};assert len(span)==q**4
    cosets=[]
    for plane in planes:
        todo=set(V); blocks=[]
        while todo:
            x=min(todo); p={f.va(x,v) for v in plane}; todo-=p; blocks.append(sorted(idx[v] for v in p))
        assert len(blocks)==q*q;cosets.append(blocks)
    balls=[sorted(idx[f.va(v,u)] for u in U) for v in V]
    W0={i for i,v in enumerate(V) if v[:2]==(0,0)}
    return cols,V,cosets,balls,W0

def verify(q,W,cosets,balls):
    assert all(any(w in W for w in c) for cs in cosets for c in cs)
    covered=set().union(*(set(balls[w]) for w in W)); h=q**4-len(covered); delta=len(W)-q*q
    mult=np.zeros(q**4,dtype=int)
    for w in W:mult[balls[w]]+=1
    pairs=int((mult*(mult-1)//2).sum()); pc=sum(comb(sum(w in W for w in c),2) for cs in cosets for c in cs)
    assert h+delta*q*q==int(np.maximum(mult-1,0).sum())<=pairs<=2*pc<=2*comb(q+1,2)*comb(delta+1,2)
    return h,pairs,pc

z=C.CDLL(ctypes.util.find_library('z3'));z.Z3_mk_config.restype=C.c_void_p;z.Z3_mk_context.argtypes=[C.c_void_p];z.Z3_mk_context.restype=C.c_void_p;z.Z3_del_config.argtypes=[C.c_void_p];z.Z3_del_context.argtypes=[C.c_void_p];z.Z3_eval_smtlib2_string.argtypes=[C.c_void_p,C.c_char_p];z.Z3_eval_smtlib2_string.restype=C.c_char_p;z.Z3_get_full_version.restype=C.c_char_p

def solve(q,delta,target,cosets,balls,timeout):
    n=q**4; X=[f'x{i}' for i in range(n)];Y=[f'y{i}' for i in range(n)]
    def card(op,k,names):return f'((_ {op} {k}) '+ ' '.join(names)+')'
    s=['(set-logic QF_FD)',f'(set-option :timeout {timeout})']+[f'(declare-const {v} Bool)' for v in X+Y]
    k=q*q+delta;s += [f'(assert {card(op,k,X)})' for op in ('at-least','at-most')]
    for cs in cosets:
        for b in cs:s.append('(assert (or '+' '.join(X[j] for j in b)+'))')
    for i,b in enumerate(balls):s.append(f'(assert (= {Y[i]} (not (or '+ ' '.join(X[j] for j in b)+'))))')
    s += [f'(assert {card("at-least",target,Y)})','(assert y0)','(check-sat)']
    cfg=z.Z3_mk_config();ctx=z.Z3_mk_context(cfg);z.Z3_del_config(cfg); t=time.monotonic()
    res=z.Z3_eval_smtlib2_string(ctx,'\n'.join(s).encode()).decode().strip();W=None
    if res=='sat':
        ans=z.Z3_eval_smtlib2_string(ctx,('(get-value ('+' '.join(X)+'))').encode()).decode();W={int(j) for j in re.findall(r'\(x(\d+) true\)',ans)};assert len(W)==k
    elif res=='unknown':
        reason=z.Z3_eval_smtlib2_string(ctx,b'(get-info :reason-unknown)').decode().strip();print(' reason',reason,flush=True)
    else: assert res=='unsat',res
    z.Z3_del_context(ctx);print(f' solve q={q} delta={delta} target={target} result={res} seconds={time.monotonic()-t:.3f}',flush=True)
    if W is not None:
        h,pairs,pc=verify(q,W,cosets,balls);assert h>=target;print(f' witness h={h} pairs={pairs} plane_pairs={pc} W={sorted(W)}',flush=True)
    return res,W

def pilot(q):
    cols,V,cosets,balls,W0=setup(q);print(f'PILOT q={q} cols={cols}',flush=True)
    print(' delta=0 control',verify(q,W0,cosets,balls),'N=',len(W0),flush=True);assert verify(q,W0,cosets,balls)[0]==0
    W=W0|{min(set(range(q**4))-W0)};print(' delta=1 constructive',verify(q,W,cosets,balls),'N=',len(W),flush=True)
    lo=0;hi=q;unknown=[]
    for target in [q,1]:
        if target<=lo or target>hi:continue
        res,W=solve(q,1,target,cosets,balls,8000 if q<=4 else 5000)
        if res=='sat':lo=max(lo,verify(q,W,cosets,balls)[0])
        elif res=='unsat':hi=min(hi,target-1)
        else:unknown.append(target)
        if lo==hi:break
    if q<=5:
        while lo<hi:
            t=(lo+hi+1)//2
            if t in unknown:break
            res,W=solve(q,1,t,cosets,balls,5000)
            if res=='sat':lo=max(lo,verify(q,W,cosets,balls)[0])
            elif res=='unsat':hi=t-1
            else:unknown.append(t);break
    print(f' MAX q={q} delta=1 interval=[{lo},{hi}] status={"exact" if lo==hi else "not decided"}',flush=True)

if __name__=='__main__':
    print('Python',sys.version.split()[0],'numpy',np.__version__,'Z3',z.Z3_get_full_version().decode(),flush=True)
    gate();hamming()
    for q in (3,4,5,7):pilot(q)
```

### 4.2 q3_exact.cpp

Aufruf 2: `g++ -O3 -std=c++17 q3_exact.cpp -o q3_exact && ./q3_exact > q3_exact_raw.txt 2>&1`.

```cpp
#include <array>
#include <vector>
#include <cstdint>
#include <iostream>
#include <algorithm>
using namespace std;
using U=uint64_t;
const U full=(1ULL<<54)-1;
array<U,6> om; vector<array<int,4>> pts; vector<U> masks; vector<int> inv[54], sel,best;
long long nodes=0,leaves=0; int mx=0;
int dist(array<int,4> a,array<int,4> b){int d=0;for(int i=0;i<4;i++)d+=a[i]!=b[i];return d;}
array<int,4> dec(int z){array<int,4>a{};for(int j=3;j>=0;j--){a[j]=z%3;z/=3;}return a;}
int enc(array<int,4>a){int z=0;for(int x:a)z=z*3+x;return z;}
int dup(U m){int r=0;for(int i=0;i<6;i++)if(m&om[i])r|=1<<i;return r;}
bool allowed(int a,U cover,int used){return !(dup(masks[a]&cover)&used);}
void dfs(U cover,int used){
    ++nodes;
    if(cover==full){
        if(sel.size()!=10)return;
        ++leaves;int h=0;
        for(int x=0;x<81;x++){bool hit=false;for(int a:sel)if(dist(pts[a],dec(x))<=1){hit=true;break;}h+=!hit;}
        if(h>mx){mx=h;best=sel;cout<<"new max "<<mx<<" W=";for(int a:best)cout<<enc(pts[a])<<",";cout<<"\n"<<flush;}
        return;
    }
    if(sel.size()>=10||__builtin_popcountll(full^cover)>6*(10-sel.size()))return;
    vector<int> cand;int minsz=100;
    for(int c=0;c<54;c++)if(!(cover>>c&1)){
        vector<int> a;for(int p:inv[c])if(allowed(p,cover,used))a.push_back(p);
        if(a.empty())return;
        if((int)a.size()<minsz){minsz=a.size();cand=a;if(minsz==1)break;}
    }
    for(int p:cand){sel.push_back(p);dfs(cover|masks[p],used|dup(masks[p]&cover));sel.pop_back();if(mx==3)return;}
}
int main(){for(int o=0;o<6;o++)om[o]=511ULL<<(9*o);
    for(int z=0;z<81;z++){auto a=dec(z);if(dist(a,{0,0,0,0})<=1)continue;U m=0;int o=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)m|=1ULL<<(9*o+++3*a[i]+a[j]);int p=pts.size();pts.push_back(a);masks.push_back(m);for(int c=0;c<54;c++)if(m>>c&1)inv[c].push_back(p);}
    dfs(0,0);cout<<"Q3 exact max="<<mx<<" nodes="<<nodes<<" leaves="<<leaves<<" stopped_at_bound="<<(mx==3)<<"\n";
}
```

## 5. Unveränderte Rohausgaben

### 5.1 kv_pilot_raw.txt (stdout + stderr)

```text
Python 3.13.5 numpy 2.3.5 Z3 4.13.3.0
GATE q=4 N=340 d=84 fnv=5db70234
 i=1 delta=82 P=27 P_lower=-484
  a=0 s=23 h=71 r=80 h_lower=-587 private_lower=-60
  a=1 s=21 h=67 r=77 h_lower=-585 private_lower=-58
  a=2 s=19 h=64 r=75 h_lower=-583 private_lower=-56
  a=3 s=21 h=68 r=81 h_lower=-585 private_lower=-58
  pair=0,1 intersection=20 lower=-672 private_exact=12
  pair=2,3 intersection=20 lower=-668 private_exact=15
 i=2 delta=82 P=25 P_lower=-484
  a=0 s=21 h=67 r=78 h_lower=-585 private_lower=-60
  a=1 s=22 h=79 r=81 h_lower=-586 private_lower=-61
  a=2 s=22 h=71 r=80 h_lower=-586 private_lower=-61
  a=3 s=19 h=68 r=76 h_lower=-583 private_lower=-58
  pair=0,1 intersection=22 lower=-671 private_exact=13
  pair=2,3 intersection=19 lower=-669 private_exact=12
 i=3 delta=82 P=26 P_lower=-484
  a=0 s=20 h=70 r=77 h_lower=-584 private_lower=-58
  a=1 s=23 h=68 r=80 h_lower=-587 private_lower=-61
  a=2 s=22 h=75 r=79 h_lower=-586 private_lower=-60
  a=3 s=19 h=66 r=78 h_lower=-583 private_lower=-57
  pair=0,1 intersection=19 lower=-671 private_exact=12
  pair=2,3 intersection=22 lower=-669 private_exact=14
 i=4 delta=81 P=24 P_lower=-476
  a=0 s=22 h=72 r=79 h_lower=-586 private_lower=-62
  a=1 s=20 h=69 r=79 h_lower=-584 private_lower=-60
  a=2 s=20 h=73 r=77 h_lower=-584 private_lower=-60
  a=3 s=22 h=67 r=81 h_lower=-586 private_lower=-62
  pair=0,1 intersection=20 lower=-670 private_exact=12
  pair=2,3 intersection=21 lower=-670 private_exact=12
 i=5 delta=80 P=27 P_lower=-468
  a=0 s=20 h=66 r=76 h_lower=-584 private_lower=-57
  a=1 s=22 h=71 r=79 h_lower=-586 private_lower=-59
  a=2 s=23 h=73 r=81 h_lower=-587 private_lower=-60
  a=3 s=19 h=67 r=77 h_lower=-583 private_lower=-56
  pair=0,1 intersection=19 lower=-670 private_exact=12
  pair=2,3 intersection=21 lower=-670 private_exact=15
 i=6 delta=82 P=24 P_lower=-484
  a=0 s=21 h=71 r=79 h_lower=-585 private_lower=-61
  a=1 s=22 h=67 r=81 h_lower=-586 private_lower=-62
  a=2 s=20 h=68 r=78 h_lower=-584 private_lower=-60
  a=3 s=21 h=72 r=78 h_lower=-585 private_lower=-61
  pair=0,1 intersection=23 lower=-671 private_exact=13
  pair=2,3 intersection=20 lower=-669 private_exact=11
 KV1 checks PASS
GATE q=5 N=4250 d=1125 fnv=c1a300af
 i=1 delta=1125 P=0 P_lower=-9250
  a=0 s=225 h=1275 r=850 h_lower=-10100 private_lower=-850
  a=1 s=225 h=1275 r=850 h_lower=-10100 private_lower=-850
  a=2 s=225 h=1275 r=850 h_lower=-10100 private_lower=-850
  a=3 s=225 h=1275 r=850 h_lower=-10100 private_lower=-850
  a=4 s=225 h=1275 r=850 h_lower=-10100 private_lower=-850
  pair=0,1 intersection=600 lower=-10950 private_exact=0
  pair=3,4 intersection=600 lower=-10950 private_exact=0
 i=2 delta=1125 P=125 P_lower=-9250
  a=0 s=225 h=1250 r=825 h_lower=-10100 private_lower=-725
  a=1 s=225 h=1250 r=825 h_lower=-10100 private_lower=-725
  a=2 s=225 h=1250 r=825 h_lower=-10100 private_lower=-725
  a=3 s=225 h=1250 r=825 h_lower=-10100 private_lower=-725
  a=4 s=225 h=1250 r=825 h_lower=-10100 private_lower=-725
  pair=0,1 intersection=500 lower=-10950 private_exact=75
  pair=3,4 intersection=500 lower=-10950 private_exact=75
 i=3 delta=1125 P=250 P_lower=-9250
  a=0 s=225 h=1200 r=800 h_lower=-10100 private_lower=-600
  a=1 s=225 h=1200 r=800 h_lower=-10100 private_lower=-600
  a=2 s=225 h=1200 r=800 h_lower=-10100 private_lower=-600
  a=3 s=225 h=1200 r=800 h_lower=-10100 private_lower=-600
  a=4 s=225 h=1200 r=800 h_lower=-10100 private_lower=-600
  pair=0,1 intersection=575 lower=-10950 private_exact=150
  pair=3,4 intersection=575 lower=-10950 private_exact=150
 i=4 delta=1125 P=125 P_lower=-9250
  a=0 s=225 h=1200 r=825 h_lower=-10100 private_lower=-725
  a=1 s=225 h=1200 r=825 h_lower=-10100 private_lower=-725
  a=2 s=225 h=1200 r=825 h_lower=-10100 private_lower=-725
  a=3 s=225 h=1200 r=825 h_lower=-10100 private_lower=-725
  a=4 s=225 h=1200 r=825 h_lower=-10100 private_lower=-725
  pair=0,1 intersection=575 lower=-10950 private_exact=75
  pair=3,4 intersection=575 lower=-10950 private_exact=75
 i=5 delta=1125 P=125 P_lower=-9250
  a=0 s=225 h=1325 r=825 h_lower=-10100 private_lower=-725
  a=1 s=225 h=1325 r=825 h_lower=-10100 private_lower=-725
  a=2 s=225 h=1325 r=825 h_lower=-10100 private_lower=-725
  a=3 s=225 h=1325 r=825 h_lower=-10100 private_lower=-725
  a=4 s=225 h=1325 r=825 h_lower=-10100 private_lower=-725
  pair=0,1 intersection=625 lower=-10950 private_exact=75
  pair=3,4 intersection=625 lower=-10950 private_exact=75
 i=6 delta=1125 P=0 P_lower=-9250
  a=0 s=375 h=1875 r=1000 h_lower=-10250 private_lower=-1000
  a=1 s=250 h=1000 r=875 h_lower=-10125 private_lower=-875
  a=2 s=125 h=500 r=750 h_lower=-10000 private_lower=-750
  a=3 s=0 h=0 r=625 h_lower=-9875 private_lower=-625
  a=4 s=375 h=1500 r=1000 h_lower=-10250 private_lower=-1000
  pair=0,1 intersection=375 lower=-11125 private_exact=0
  pair=3,4 intersection=0 lower=-10875 private_exact=0
 i=7 delta=1125 P=625 P_lower=-9250
  a=0 s=250 h=1000 r=750 h_lower=-10125 private_lower=-250
  a=1 s=250 h=1000 r=750 h_lower=-10125 private_lower=-250
  a=2 s=250 h=1000 r=750 h_lower=-10125 private_lower=-250
  a=3 s=250 h=1000 r=750 h_lower=-10125 private_lower=-250
  a=4 s=125 h=500 r=625 h_lower=-10000 private_lower=-125
  pair=0,1 intersection=375 lower=-11000 private_exact=375
  pair=3,4 intersection=375 lower=-10875 private_exact=375
 KV1 checks PASS
HAMMING q=3 N=9 s=0 h=0
HAMMING q=4 N=64 s=0 h=0
HAMMING q=5 N=625 s=0 h=0
PILOT q=3 cols=[(1, 0, 1, 0), (1, 1, 0, 1), (1, 2, 0, 0), (0, 1, 0, 0)]
 delta=0 control (0, 0, 0) N= 9
 delta=1 constructive (0, 9, 6) N= 10
 reason (:reason-unknown "timeout")
 solve q=3 delta=1 target=3 result=unknown seconds=8.018
 reason (:reason-unknown "timeout")
 solve q=3 delta=1 target=1 result=unknown seconds=8.030
 reason (:reason-unknown "timeout")
 solve q=3 delta=1 target=2 result=unknown seconds=5.027
 MAX q=3 delta=1 interval=[0,3] status=not decided
PILOT q=4 cols=[(1, 0, 1, 0), (1, 1, 0, 1), (1, 2, 0, 0), (1, 3, 0, 0), (0, 1, 0, 0)]
 delta=0 control (0, 0, 0) N= 16
 delta=1 constructive (0, 16, 10) N= 17
 reason (:reason-unknown "timeout")
 solve q=4 delta=1 target=4 result=unknown seconds=8.011
 reason (:reason-unknown "timeout")
 solve q=4 delta=1 target=1 result=unknown seconds=8.014
 reason (:reason-unknown "timeout")
 solve q=4 delta=1 target=2 result=unknown seconds=5.013
 MAX q=4 delta=1 interval=[0,4] status=not decided
PILOT q=5 cols=[(1, 0, 1, 0), (1, 1, 0, 1), (1, 2, 0, 0), (1, 3, 0, 0), (1, 4, 0, 0), (0, 1, 0, 0)]
 delta=0 control (0, 0, 0) N= 25
 delta=1 constructive (0, 25, 15) N= 26
 reason (:reason-unknown "timeout")
 solve q=5 delta=1 target=5 result=unknown seconds=5.046
 reason (:reason-unknown "timeout")
 solve q=5 delta=1 target=1 result=unknown seconds=5.046
 reason (:reason-unknown "timeout")
 solve q=5 delta=1 target=3 result=unknown seconds=5.040
 MAX q=5 delta=1 interval=[0,5] status=not decided
PILOT q=7 cols=[(1, 0, 1, 0), (1, 1, 0, 1), (1, 2, 0, 0), (1, 3, 0, 0), (1, 4, 0, 0), (1, 5, 0, 0), (1, 6, 0, 0), (0, 1, 0, 0)]
 delta=0 control (0, 0, 0) N= 49
 delta=1 constructive (0, 49, 28) N= 50
 reason (:reason-unknown "timeout")
 solve q=7 delta=1 target=7 result=unknown seconds=5.323
 reason (:reason-unknown "timeout")
 solve q=7 delta=1 target=1 result=unknown seconds=5.246
 MAX q=7 delta=1 interval=[0,7] status=not decided
```

### 5.2 q3_exact_raw.txt (stdout + stderr)

```text
Q3 exact max=0 nodes=1597 leaves=0 stopped_at_bound=0
```
