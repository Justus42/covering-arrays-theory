# F4-A – Kern und Belegung bei q=3 exakt

**Ergebnis (B, rechnergestützt):** Die Klasse aus Fable §3 ist bei N=33 nichtleer. Das W2-Profil gilt für alle geprüften Zeugen. Alle sechs Ein-Spalten-Streichungen des ca-tools-CA(33;3,6,3) gehören zur Klasse. Bei N=34 und N=35 ist bereits das unbeschränkte F4-A-Modell mit der jeweiligen exakten Kardinalität UNSAT – also erst recht die Fassung mit n₀>0. Kein Schluss auf andere q oder asymptotisches Lemma Z.

## 0. Lesestand

- Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, fixierter Commit [`56a250fd6d05993dd79e3c4ff52ca9e5f65e40df`](https://github.com/Justus42/covering-arrays-theory/commit/56a250fd6d05993dd79e3c4ff52ca9e5f65e40df).
- [`docs/fernziel/AUFTRAG_CHATGPT_F4A.md`](https://github.com/Justus42/covering-arrays-theory/blob/56a250fd6d05993dd79e3c4ff52ca9e5f65e40df/docs/fernziel/AUFTRAG_CHATGPT_F4A.md) vollständig, Blob `0186f85948e266db7e49a2768c1768c5435b831c`.
- [`docs/fernziel/claude/R3_TQ_KERN_BELEGUNG_FABLE.md`](https://github.com/Justus42/covering-arrays-theory/blob/56a250fd6d05993dd79e3c4ff52ca9e5f65e40df/docs/fernziel/claude/R3_TQ_KERN_BELEGUNG_FABLE.md), insbesondere §1 Lemma Bel, §2 Lemma N, W und W2, §3 F4-A.
- [`docs/fernziel/R3_TQ_GEGENLESE_KERN_BELEGUNG_CHATGPT.md`](https://github.com/Justus42/covering-arrays-theory/blob/56a250fd6d05993dd79e3c4ff52ca9e5f65e40df/docs/fernziel/R3_TQ_GEGENLESE_KERN_BELEGUNG_CHATGPT.md), insbesondere §2 zum bedingten q=3-Profil, Blob `9c14fa61239562d6a35d70a603f7ce5834c50132`.
- Für die im Auftrag geforderte Prüfung Q1/Q2 ergänzend allein deren explizite Definition und Zeugenprüferbeschreibung aus [`docs/fernziel/R3_TQ_F3_KERN_CHATGPT.md`](https://github.com/Justus42/covering-arrays-theory/blob/56a250fd6d05993dd79e3c4ff52ca9e5f65e40df/docs/fernziel/R3_TQ_F3_KERN_CHATGPT.md), §§0, 2.3. Q1: Punktgrad 0 oder 2; Q2: Mindestabstand 2 zwischen verschiedenen parallelen Kerngeraden in ihren festen Koordinaten.
- ca-tools `chrispbsmolen/ca-tools`, Commit [`0030f9bd97c2692e8de8254beb92e18f6b20a644`](https://github.com/chrispbsmolen/ca-tools/commit/0030f9bd97c2692e8de8254beb92e18f6b20a644), `table/arrays`. Der vollständige Git-Baum ist nicht abgeschnitten; es gibt dort keine Datei `CA_33_3_5_3*`. Stattdessen liegt [`CA_33_3_6_3.txt`](https://github.com/chrispbsmolen/ca-tools/blob/0030f9bd97c2692e8de8254beb92e18f6b20a644/table/arrays/CA_33_3_6_3.txt) vor, Blob `5f5e497af2c1a0f720f810cb923ef0c0aa4e7f1e`. Die lokal gespeicherte Kopie `ca33_6.txt` hat denselben Git-Blob-Hash. Um nicht willkürlich eine Spalte auszuwählen, werden alle sechs Projektionen geprüft; keine Annahme über Optimalität aus der Tabelle.

Nullbasierte Koordinaten, Alphabet {0,1,2}. Nur lesender Zugriff auf beide Repos.

## 1. Gate (bestanden)

### 1.1 Modell wörtlich nach Fable §3

243 boolesche Variablen s_x für x∈[3]^5. Klauseln:

- jede Gerade höchstens ein Punkt;
- jede 2-Fläche mindestens ein Punkt;
- Zellregel: Für je zwei Punkte p,p′ einer Fläche, jede ihrer zwei Zellen x und jede dritte Richtung c ist die c-Gerade durch x leer.

m≤2, Typ≤2 und D^rob werden **nicht** als zusätzliche Klauseln kodiert. Der Prüfer kontrolliert sie am Zeugen.

**Exakte Klauselübersetzung.** Je Gerade werden alle Punktpaare verboten (405 Geraden, 1.215 binäre Klauseln). Je Fläche gibt es eine positive Neunerliteralklausel (270 Flächen). Für jeden x, jede Auswahl dreier verschiedener Richtungen und je einen Nachbarpunkt auf jeder der drei Geraden durch x wird eine negative Dreierklausel eingefügt: 243·10·8=19.440. Unter Geradeneinfachheit sind alle drei Nachbarn von x verschieden, und wenn sie gleichzeitig gewählt würden, wäre x leer. Zwei der Nachbarn liegen in der von ihren Richtungen erzeugten 2-Fläche und machen x zu einer leeren Gitterzelle; der dritte ist gerade der durch die Zellregel verbotene Zeuge. Umgekehrt entsteht jede Verletzung der Zellregel auf diese Weise (die Wahl x selbst auf der dritten Geraden ist bereits durch Geradeneinfachheit verboten). Damit sind diese Dreierklauseln äquivalent zur Zellregel, keine Verstärkung. Die N-Bedingung ist eine exakte pseudo-boolesche Kardinalität.

### 1.2 N≤32: exakter Inzidenzbeweis direkt für das Modell

**Status B (Beweis + lokale vollständige Enumeration).** Jedes zulässige globale Array hat N≥27, da eine Orientierung 27 disjunkte nichtleere Flächen liefert. Jede Fläche ist eine Teilpermutation (Geradeneinfachheit), also enthält sie höchstens drei Punkte. Enthielte sie drei, so wären alle neun Positionen entweder einer ihrer drei gewählten Punkte oder eine der sechs leeren Gitterzellen. In jedem 3-Würfel durch diese Fläche wären die drei senkrechten Geraden durch die gewählten Punkte schon belegt (Geradeneinfachheit); die sechs übrigen müssten nach der Zellregel leer sein. Die zwei parallelen anderen Flächen dieses Würfels wären leer, Widerspruch. Somit hat jede Fläche genau einen oder zwei Punkte, ohne dies in das Modell einzuschreiben.

Ein leerer Punkt kann wegen der Zellregel nicht auf drei belegten Richtungsgeraden liegen. Ein Typ-2-Punkt bestimmt eindeutig die beiden belegten Richtungen und die beiden zugehörigen Arraypunkte. Er ist eine der zwei leeren Gitterzellen der eindeutig bestimmten schweren Fläche; umgekehrt erzeugt jede Zweipunktfläche genau zwei Typ-2-Punkte. Also bei d=N−27:

```
H′ = d (je Orientierung), H = 10d,
n₂ = 2H = 20d,
n₀+n₁+n₂ = 243−N,
n₁+2n₂ = 5·2·N = 10N,
n₀ = 243−11N+n₂ = 9d−54.
```

Für 27≤N≤32 ist n₀<0. Für N<27 scheitert die Lochfreiheit. Damit ist das verlangte Gate N≤32 UNSAT exakt, nicht bloß eine Solverbehauptung. In `check.py` werden zusätzlich sämtliche lokal zulässigen 3-Würfel ohne m-Deckel enumeriert; es wird anschließend kontrolliert, dass keiner eine Dreipunktfläche besitzt. Die Inzidenzrechnung ist für N=27,…,33 explizit ausgegeben. Dieser Gate-Nachweis benutzt keinen SAT-Lauf und nicht W2 als Existenzannahme.

### 1.3 Positiv- und Negativkontrolle

Der vorgegebene Positivwürfel `{001,010,102,220}` hat weder doppelte Geraden noch Löcher noch Zellverletzungen; alle Flächen haben Größe 1 oder 2. Er ist in der vollständigen lokalen Mustermenge enthalten.

Die Negativkontrolle wird so gewählt, dass nicht schon ein Loch die Ablehnung verursacht: `{000,011,022,110,220}`. Sie ist geradeneinfach und lochfrei im lokalen Würfel, enthält zwei Dreipunktflächen und verletzt sechsmal die (orientiert gezählte) Zellregel. Sie ist nicht in der Mustermenge enthalten. Das Gate ist damit vollständig bestanden.

## 2. N=33

### 2.1 Existenz und Profil

**Status B, konstruktiv.** Bereits die Streichung der ersten Spalte des ca-tools-Arrays liefert folgenden Zeugen (33 verschiedene Wörter):

```text
00000 00122 00211 01021 01102 01212 01220 02012 02110 02121 02201
10012 10120 10202 10221 11022 11111 11200 12001 12020 12102 12210
20021 20101 20112 20210 21002 21010 21120 21201 22011 22100 22222
```

Der unabhängige Prüfer enumeriert alle Geraden und Flächen, prüft die Zellregel ausdrücklich an jeder Zweipunktfläche, zählt die Typen über sämtliche 243 Punkte und prüft jeden 3-Würfel. Die Zahl der schweren Flächen ist je Orientierung 6 (gesamt 60), 30 Würfel sind lateinisch (3 Punkte), 60 Kreuzwürfel haben je vier Punkte, alle mit (τ,o)=(0,2). Die Typzahlen leerer Punkte sind (n₀,n₁,n₂)=(0,90,120). Es gibt keine Geradenverdopplung, keine leere 2-Fläche, keine Dreipunktfläche und keine Zellverletzung.

Für jedes i wird O=π_i(S) tatsächlich gebildet, die Familie der Geraden in [3]^4 mit |g∩O|≥2 unmittelbar bestimmt und Q1/Q2 auf der ganzen Projektion geprüft. Jede der vier Kernrichtungen enthält genau sechs Geraden. 36 Punkte der Projektion haben Kerngrad 2, die übrigen 45 Grad 0. Jede Paarung verschiedener paralleler Geraden hat festen Hamming-Abstand mindestens 2. Alle fünf Kerne bestehen Q1 und Q2; dies ist genau das Minimalprofil aus F3. Damit W2 vollständig erfüllt.

### 2.2 ca-tools-Vergleich

**Status B, endliche Prüfung.** Am vorgegebenen Stand fehlt eine eigenständige 33×5-Datei. Deshalb prüfen wir die aus der vorhandenen 33×6-Datei erhältlichen sechs 33×5-Projektionen. Bei keiner Projektion muss eine doppelte Zeile entfernt werden. Sämtliche Projektionen bestehen sämtliche oben beschriebenen Prüfungen. Die Antwort für jede der sechs möglichen Spaltenstreichungen lautet also Ja: keine der drei genannten Bedingungen wird verletzt. Dies ist ein konkreter Bezug auf die tatsächlich gelesene Datei, keine Behauptung über eine nicht vorhandene 33×5-Quelldatei oder beliebige optimale Arrays.

| gestrichene Spalte (0-basiert) | N | doppelte Geraden | Dreipunktflächen | Zellverletzungen | W2 und Q1/Q2 |
|---:|---:|---:|---:|---:|---:|
|0|33|0|0|0|bestanden|
|1|33|0|0|0|bestanden|
|2|33|0|0|0|bestanden|
|3|33|0|0|0|bestanden|
|4|33|0|0|0|bestanden|
|5|33|0|0|0|bestanden|

Alle Wortlisten und die fünf Kernprofile je Zeuge stehen in `gate_raw.txt`. Als zusätzliche Kontrolle der später verwendeten SAT-Kodierung wurde nach den beiden Suchläufen für 34/35 dieselbe Kodierung mit N=33 ausgeführt. Sie liefert SAT und einen weiteren vollständig geprüften Zeugen (ohne Behauptung einer neuen Symmetrieklasse):

```text
00022 00110 00201 01011 01120 01200 01212 02000 02102 02111 02221
10011 10100 10121 10202 11002 11020 11112 11221 12001 12122 12210
20000 20112 20211 20220 21010 21101 21222 22012 22021 22120 22202
```

Auch dieser Zeuge erfüllt das gesamte W2-Profil und Q1/Q2 in allen fünf Sichten. Der SAT-Lauf war eine positive Kontrolle des gleichen Modells, keine zusätzliche Forschungsrichtung oder vollständige Isomorphieklassifikation.

## 3. N=34 und N=35

### 3.1 Exakte Suche und Symmetrie

Für beide N wird die gesamte Klasse geprüft, nicht nur eine Relaxation und nicht nur Kandidaten mit n₀>0. Nach der Gate-Rechnung müsste bei Existenz n₀=9(N−33) gelten. Also ist die verlangte zusätzliche Eigenschaft bei diesen beiden N automatisch. Auf der Basis der drei Modellregeln und exakter Kardinalität wird Z3 4.13.3.0 über `libz3.so.4` (ctypes) mit QF_FD benutzt.

Die einzige Symmetriebrechung wird aus der vollständigen lokalen Enumeration hergeleitet, nicht aus D^rob oder W2. Ein 3-Würfel enthält wenigstens drei Punkte (drei nichtleere parallele 2-Flächen). Jede fest gewählte Orientierung in [3]^5 partitioniert in neun Würfel, deren Größen zu N summieren. Bei N>27 existiert somit ein Würfel mit mehr als drei Punkten. Durch Koordinaten- und unabhängige Symbolpermutationen kann dieser Würfel auf die ersten drei freien Koordinaten und die letzten beiden festen Werte 0,0 abgebildet werden. Sein lokales Muster kann in einem weiteren solchen Schritt auf einen Vertreter seiner Bahn unter S₃ wr S₃ gebracht werden. Die globale Zulässigkeit und N sind invariant unter diesen Permutationen.

Der Generator enumeriert vollständig alle Mengen, die pro z-Gerade höchstens einen Punkt enthalten: neun (x,y)-Positionen mit der Wahl leer oder z∈{0,1,2}. Die beiden anderen Geradeneinfachheiten werden beim Verzweigen geprüft. Von den 11.776 geradeneinfachen Blättern behalten wir genau die lochfreien mit erfüllter lokaler Zellregel. Die Dreierklauseln prüfen die Zellregel in der äquivalenten oben erläuterten Form. Alle 1.152 behaltenen Muster werden zusätzlich mit dem wörtlichen Zellregelprüfer geprüft. Anschließend werden ihre Bahnen vollständig erzeugt (Koordinatenpermutationen und unabhängige Symbolpermutationen). Es gibt:

| Größe | Zahl der Muster | Bahnvertreter |
|---:|---:|---|
|3|36|022,111,200|
|4|648|012,020,101,200|
|4|216|001,022,111,200|
|5|216|010,022,102,111,200|
|6|36|012,021,102,120,201,210|

Die Summe ist 1.152. Der erste Würfel wird auf **die Disjunktion aller vier** Bahnen der Größen >3 eingeschränkt. Insbesondere werden die lokal möglichen Größen 5 und 6 nicht aufgrund von D^rob vorab ausgeschlossen. Keine Kodierung des m-Deckels, der globalen Typbedingung, D^rob, W2 oder der Kernbedingungen als zusätzliche Axiome. Die Einschränkung entfernt keine globale Lösung bis auf Symmetrie: Jede Lösung lässt sich wie oben bewiesen in diese Disjunktion normalisieren. Die Solverdateien `case33.smt2`, `case34.smt2`, `case35.smt2` enthalten das vollständige tatsächlich erzeugte Modell.

### 3.2 Resultate

| N bzw. Bereich | Status | Zeuge | Profil / hypothetisches Profil falls existent |
|---|---|---|---|
|≤32|UNSAT (Beweis, Gate)|–|n₀<0 für 27≤N≤32; sonst Loch|
|33|SAT (explizit + Z3)|ca-tools-Projektionen; Solverzeuge oben|(0,90,120), H′=6; 60 Kreuzwürfel, alle τ=0 und o=2; Q1/Q2|
|34|UNSAT (Z3)|–|hypothetisch (9,60,140), H′=7; nicht realisierbar|
|35|UNSAT (Z3)|–|hypothetisch (18,30,160), H′=8; nicht realisierbar|

| N | Z3-Status | gemessene Solverwandzeit (s) | Timeout (ms) |
|---:|---|---:|---:|
|34|unsat|0.1762883079999824|60000|
|35|unsat|0.13210698099999263|60000|
|33 (zusätzliche Modellkontrolle)|sat|0.20979927099995166|60000|

**Status B (rechnergestützt):** Für N=34,35 gibt es in diesem Modell überhaupt keine Mitglieder, also keine Zeugen mit n₀>0. Die Zahl der Zeugen ist in beiden Fällen null, auch bis auf Symmetrie. Die UNSAT-Angaben sind reproduzierbare Solverresultate, **kein separat unabhängig validiertes DRAT-/LRAT-Zertifikat**. Die SAT-Zeugen sind unabhängig vom Solver direkt verifiziert. Die Solverlaufzeiten sind Wandzeiten des einzelnen Aufrufs; keine Zeitlimits wurden erreicht. Die Gate-UNSAT-Aussage ist zusätzlich ein direkter mathematischer Beweis.

## 4. Schluss und Abgrenzung

F4-A liefert ein Ja zur Kern-Belegungs-Verträglichkeit ohne Aufpreis bei q=3. Das bedingte Profil W2 ist tatsächlich realisierbar; die 33-Punkte-Zeugen haben n₀=0 und alle fünf projizierten Kerne erfüllen Q1/Q2. Der Nachweis bei 34 und 35 schließt die beiden unmittelbar folgenden Größen im exakten F4-A-Modell aus. Er beweist weder Monotonie noch Leere für N≥36, weder Eindeutigkeit der 33-Punkte-Klasse noch irgendeine Aussage für q>3. Kein F4-B, keine weiteren q, keine Repoänderung. Es wurde ein Durchgang durch die drei Fragestellungen durchgeführt; der abschließende N=33-Solverlauf dient allein der positiven Kontrolle der identischen Kodierung. Konfigurierte Solverzeiten je Fall 60 s und tatsächlich deutlich kleiner. Das Aufgabenbudget ist eingehalten.

## 5. Reproduktion und Originalprotokolle

Im ZIP liegen die zwei ausgeführten Python-Programme, der unveränderte ca-tools-Input, die drei vollständigen SMT-LIB-Modelle und die vier tatsächlich umgeleiteten Rohprotokolle. Python 3; `check.py` benutzt nur die Standardbibliothek; `search.py` benötigt zusätzlich die auf diesem System installierte Z3-Shared-Library `libz3.so.4`. Die Dateien `*_raw.txt` sind die stdout/stderr-Umleitungen der ausgeführten Programme (einschließlich der wörtlich ausgegebenen Solverantworten und der Zeitmessungen), nicht aus Ergebnistabellen rekonstruiert. Die Reproduktionsreihenfolge entspricht den abschließenden ausgeführten Prüfungen:

```sh
python -u check.py > gate_raw.txt 2>&1
python -u search.py 34 60000 > search34_raw.txt 2>&1
python -u search.py 35 60000 > search35_raw.txt 2>&1
python -u search.py 33 60000 > search33_raw.txt 2>&1
```

Die Laufzeiten können naturgemäß variieren. Die eigentliche N=33-Existenzprüfung ist bereits im ersten Lauf enthalten. Im Folgenden stehen Code, Quelldaten und die unveränderten Ausgaben auch direkt im Markdown-Anhang.

### `check.py`

```python
#!/usr/bin/env python3
from itertools import product, combinations, permutations
from collections import Counter, defaultdict
from pathlib import Path
import time

def words(S): return [''.join(map(str,p)) for p in sorted(S)]
def fixed(p,I): return tuple(x for j,x in enumerate(p) if j not in I)
def faces(n,r):
    P=list(product(range(3),repeat=n))
    return {(I,f):tuple(p for p in P if fixed(p,I)==f)
            for I in combinations(range(n),r) for f in product(range(3),repeat=n-r)}

def check(S,n):
    S=set(S); P=list(product(range(3),repeat=n)); L=faces(n,1); F=faces(n,2)
    lc={k:len(S.intersection(v)) for k,v in L.items()}; fc={k:len(S.intersection(v)) for k,v in F.items()}
    cell=[]; typ=Counter(); badline=[k for k,v in lc.items() if v>1]; holes=[k for k,v in fc.items() if v==0]; triple=[k for k,v in fc.items() if v>=3]
    for (I,f),points in F.items():
        a,b=I
        for p,p1 in combinations(sorted(S.intersection(points)),2):
            if p[a]==p1[a] or p[b]==p1[b]: continue
            for u,v in [(p,p1),(p1,p)]:
                x=list(u); x[b]=v[b]; x=tuple(x)
                for c in set(range(n))-set(I):
                    if lc[((c,),fixed(x,(c,)))]: cell.append((p,p1,x,c))
    for p in P:
        if p not in S: typ[sum(lc[((i,),fixed(p,(i,)))]>0 for i in range(n))]+=1
    return badline,holes,triple,cell,typ,fc

def local_patterns():
    # Enumerate ALL sets with at most one point on each z-line, including empty.
    P=list(product(range(3),repeat=3)); ix={p:i for i,p in enumerate(P)}
    lm=[sum(1<<ix[p] for p in v) for v in faces(3,1).values()]
    fm=[sum(1<<ix[p] for p in v) for v in faces(3,2).values()]
    nei=[[sum(1<<ix[v] for v in P if v!=p and fixed(v,(i,))==fixed(p,(i,))) for i in range(3)] for p in P]
    zlines=list(product(range(3),repeat=2)); out=[]; leaves=0
    def rec(k,s,usedx,usedy):
        nonlocal leaves
        if k==9:
            leaves+=1
            if not all(s&f for f in fm): return
            if any(all(s&a for a in ns) for ns in nei): return
            out.append(s); return
        x,y=zlines[k]; rec(k+1,s,usedx,usedy)
        for z in range(3):
            a=1<<(y*3+z); b=1<<(x*3+z)
            if not (a&usedx or b&usedy): rec(k+1,s|(1<<ix[x,y,z]),usedx|a,usedy|b)
    rec(0,0,0,0)
    print('local line-simple leaves',leaves,'admissible cubes',len(out),'sizes',sorted(Counter(s.bit_count() for s in out).items()),flush=True)
    # independently verify every enumerated pattern against the literal three rules
    for s in out:
        S={p for i,p in enumerate(P) if s>>i&1}; a,b,c,d,_,_=check(S,3); assert not(a or b or d)
    return P,out

def orbit_reps(P,patterns):
    ix={p:i for i,p in enumerate(P)}; perm=list(permutations(range(3))); remaining=set(patterns); reps=[]
    while remaining:
        s=min(remaining); S=[p for i,p in enumerate(P) if s>>i&1]; orbit=set()
        for axes in perm:
            for A in product(perm,repeat=3):
                orbit.add(sum(1<<ix[tuple(A[j][p[axes[j]]] for j in range(3))] for p in S))
        assert orbit<=set(patterns)
        remaining-=orbit; reps.append((s,len(orbit))); print('local orbit',s.bit_count(),len(orbit),words(S),flush=True)
    return reps

def gate(P,patterns):
    pos={(0,0,1),(0,1,0),(1,0,2),(2,2,0)}; neg={(0,0,0),(1,1,0),(2,2,0),(0,1,1),(0,2,2)}
    for name,S in [('positive',pos),('negative',neg)]:
        a,b,c,d,t,f=check(S,3); mask=sum(1<<P.index(p) for p in S)
        print(name,words(S),'line violations',len(a),'holes',len(b),'three-point faces',len(c),'cell violations',len(d),'pattern admitted',mask in patterns,flush=True)
        if name=='positive': assert not(a or b or c or d) and mask in patterns
        else: assert not(a or b) and c and d and mask not in patterns
    # Verify no admissible cube has a 3-point face, without imposing this in generation.
    assert all(max(check({p for i,p in enumerate(P) if s>>i&1},3)[-1].values())<=2 for s in patterns)
    # Exact incidence certificate: 270 faces, 10 orientations, all 1 or 2;
    # at most two occupied lines through any unoccupied point; type-2 points
    # correspond bijectively to the two empty cells of a double face.
    for N in range(27,34):
        d=N-27; H=10*d; n2=2*H; n0=243-N-10*N+n2
        print('gate incidence N',N,'H',H,'n2',n2,'forced n0',n0,flush=True)
        assert (n0<0)==(N<=32)
    print('GATE N<=32 UNSAT (incidence certificate on literal clauses); N<27 violates coverage',flush=True)

def profile(S,label,expect=None):
    a,b,c,d,t,fc=check(S,5); S=set(S); print(label,'N',len(S),'words',words(S),flush=True)
    print('line violations',len(a),'holes',len(b),'three-point faces',len(c),'cell violations',len(d),'types',sorted(t.items()),flush=True)
    if a or b or d: return False
    assert not c
    H=[sum(fc[k]==2 for k in fc if k[0]==I) for I in combinations(range(5),2)]
    cube=faces(5,3); hist=Counter(); cross=Counter()
    for (I,f),Q in cube.items():
        T=S.intersection(Q); hist[len(T)]+=1
        heavy=[]
        for i in I:
            K=tuple(j for j in I if j!=i)
            z=[v for v in range(3) if sum(p[i]==v for p in T)==2]
            if z: assert len(z)==1; heavy.append((i,z[0]))
        if heavy:
            assert len(heavy)==3 and len(T)==4
            u=tuple(dict(heavy)[i] if i in I else Q[0][i] for i in range(5)); tau=int(u in S)
            o=sum(any(fixed(p,(i,))==fixed(u,(i,)) for p in T) for i in I)
            cross[tau,o]+=1
        else: assert len(T)==3
    print('H per orientation',H,'cube sizes',sorted(hist.items()),'cross (tau,o)',sorted(cross.items()),flush=True)
    for i in range(5):
        O={fixed(p,(i,)) for p in S}; L=faces(4,1); K={k:v for k,v in L.items() if len(O.intersection(v))>=2}
        deg=Counter(sum(p in v for v in K.values()) for p in product(range(3),repeat=4))
        par=[sorted(f for (I,f) in K if I==(j,)) for j in range(4)]
        q1=set(deg)<= {0,2}; q2=all(sum(x!=y for x,y in zip(f,g))>=2 for fam in par for f,g in combinations(fam,2))
        print('kernel omit',i,'Hprime',[len(fam) for fam in par],'degrees',sorted(deg.items()),'Q1',q1,'Q2',q2,flush=True)
        assert q1 and q2
    if expect==33: assert H==[6]*10 and cross=={(0,2):60} and t=={1:90,2:120}
    if expect in (34,35): assert t[0]>0 and len(S)==expect
    return True

if __name__=='__main__':
    P,patterns=local_patterns(); reps=orbit_reps(P,patterns); gate(P,patterns)
    S=[tuple(map(int,l.split())) for l in Path(__file__).with_name('ca33_6.txt').read_text().splitlines()]
    for i in range(6):
        T={fixed(p,(i,)) for p in S}; print('ca-tools omit',i,'duplicate rows removed',len(S)-len(T),flush=True); assert profile(T,'ca-tools projection',33)
    print('ALL GATE AND N33 CHECKS PASSED',flush=True)
```

### `search.py`

```python
#!/usr/bin/env python3
# Exact Boolean model of Fable §3; symmetry only, no m/type/Drob axioms.
import ctypes as C
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import sys,time
from check import faces, fixed, local_patterns, orbit_reps, profile

def smt(n, reps, P3, timeout):
    P=list(product(range(3),repeat=5)); V={p:'s'+''.join(map(str,p)) for p in P}
    buf=['(set-option :timeout %d)'%timeout,'(set-option :produce-models true)','(set-logic QF_FD)']
    buf += [f'(declare-const {v} Bool)' for v in V.values()]
    L=faces(5,1); F=faces(5,2)
    clause=set()
    for points in L.values():
        for p,q in combinations(points,2): clause.add(tuple(sorted((V[p],V[q]))))
    # In a cell, the row and column witnesses differ from x along two axes;
    # any third-axis witness must be prohibited. Each triple is exactly one
    # instance of the literal Fable cell rule (up to order).
    for x in P:
        N=[[p for p in L[((i,),fixed(x,(i,)))] if p!=x] for i in range(5)]
        for I in combinations(range(5),3):
            for T in product(*(N[i] for i in I)): clause.add(tuple(sorted(V[p] for p in T)))
    buf += ['(assert (or '+' '.join('(not '+v+')' for v in c)+'))' for c in sorted(clause)]
    buf += ['(assert (or '+' '.join(V[p] for p in points)+'))' for points in F.values()]
    # Every orientation of 3-cubes partitions the space into nine cubes,
    # each >=3 by coverage; N>27 ensures a >3 cube. Map it to the first
    # cube (last two coords 0), and its local mask to one of ALL orbit reps >3.
    opts=[]
    for m,_ in reps:
        if m.bit_count()==3: continue
        lits=[V[p+(0,0)] if m>>j&1 else '(not '+V[p+(0,0)]+')' for j,p in enumerate(P3)]
        opts.append('(and '+' '.join(lits)+')')
    buf += ['(assert (or '+' '.join(opts)+'))']
    buf += ['(assert ((_ pbeq '+str(n)+' '+' '.join('1' for _ in P)+') '+' '.join(V.values())+'))']
    print('model',len(P),'variables',Counter(map(len,clause)),'cover clauses',len(F),'symmetry orbits',len(opts),'N',n,'timeout_ms',timeout,flush=True)
    return '\n'.join(buf),P,V

def z3run(s):
    lib=C.CDLL('libz3.so.4'); ptr=C.c_void_p
    def fn(name,restype,*argtypes):
        f=getattr(lib,name); f.restype=restype; f.argtypes=argtypes; return f
    mkcfg=fn('Z3_mk_config',ptr); mkctx=fn('Z3_mk_context',ptr,ptr); dc=fn('Z3_del_config',None,ptr); ctxdel=fn('Z3_del_context',None,ptr)
    evals=fn('Z3_eval_smtlib2_string',C.c_char_p,ptr,C.c_char_p)
    ver=fn('Z3_get_full_version',C.c_char_p); print('Z3 version',ver().decode(),flush=True)
    cfg=mkcfg(); ctx=mkctx(cfg); dc(cfg)
    t=time.monotonic(); ans=evals(ctx,(s+'\n(check-sat)').encode()).decode(); print('check-sat raw:',repr(ans),'seconds',time.monotonic()-t,flush=True)
    if ans.strip()=='sat':
        vals=evals(ctx,('(get-value ('+' '.join('s'+''.join(map(str,p)) for p in product(range(3),repeat=5))+'))').encode()).decode(); print('get-value raw:',vals,flush=True)
    else:
        vals=''; print('reason raw:',repr(evals(ctx,b'(get-info :reason-unknown)').decode()),flush=True)
    ctxdel(ctx); return ans.strip(),vals

if __name__=='__main__':
    import re
    N=int(sys.argv[1]); timeout=int(sys.argv[2]); P3,pat=local_patterns(); reps=orbit_reps(P3,pat)
    sm,P,V=smt(N,reps,P3,timeout)
    Path(__file__).with_name(f'case{N}.smt2').write_text(sm+'\n(check-sat)\n')
    status,vals=z3run(sm)
    if status=='sat':
        pairs=re.findall(r'\(s([012]{5}) (true|false)\)',vals); assert len(pairs)==243
        S={tuple(map(int,p)) for p,v in pairs if v=='true'}; assert profile(S,'solver witness',N)
    print('FINAL',N,status,flush=True)
```

### `ca33_6.txt`

```text
0 1 2 2 1 0
1 2 2 1 0 0
2 2 1 0 1 0
2 1 0 1 2 0
1 0 1 2 2 0
1 2 0 0 2 1
2 0 0 2 1 1
0 0 2 1 2 1
0 2 1 2 0 1
2 1 2 0 0 1
2 0 1 1 0 2
0 1 1 0 2 2
1 1 0 2 0 2
1 0 2 0 1 2
0 2 0 1 1 2
0 2 1 1 2 0
2 1 1 2 0 0
1 1 2 0 2 0
1 2 0 2 1 0
2 0 2 1 1 0
1 0 2 2 0 1
0 2 2 0 1 1
2 2 0 1 0 1
2 0 1 0 2 1
0 1 0 2 2 1
2 1 0 0 1 2
1 0 0 1 2 2
0 0 1 2 1 2
0 1 2 1 0 2
1 2 1 0 0 2
0 0 0 0 0 0
1 1 1 1 1 1
2 2 2 2 2 2
```

### `gate_raw.txt`

```text
local line-simple leaves 11776 admissible cubes 1152 sizes [(3, 36), (4, 864), (5, 216), (6, 36)]
local orbit 4 648 ['012', '020', '101', '200']
local orbit 3 36 ['022', '111', '200']
local orbit 4 216 ['001', '022', '111', '200']
local orbit 5 216 ['010', '022', '102', '111', '200']
local orbit 6 36 ['012', '021', '102', '120', '201', '210']
positive ['001', '010', '102', '220'] line violations 0 holes 0 three-point faces 0 cell violations 0 pattern admitted True
negative ['000', '011', '022', '110', '220'] line violations 0 holes 0 three-point faces 2 cell violations 6 pattern admitted False
gate incidence N 27 H 0 n2 0 forced n0 -54
gate incidence N 28 H 10 n2 20 forced n0 -45
gate incidence N 29 H 20 n2 40 forced n0 -36
gate incidence N 30 H 30 n2 60 forced n0 -27
gate incidence N 31 H 40 n2 80 forced n0 -18
gate incidence N 32 H 50 n2 100 forced n0 -9
gate incidence N 33 H 60 n2 120 forced n0 0
GATE N<=32 UNSAT (incidence certificate on literal clauses); N<27 violates coverage
ca-tools omit 0 duplicate rows removed 0
ca-tools projection N 33 words ['00000', '00122', '00211', '01021', '01102', '01212', '01220', '02012', '02110', '02121', '02201', '10012', '10120', '10202', '10221', '11022', '11111', '11200', '12001', '12020', '12102', '12210', '20021', '20101', '20112', '20210', '21002', '21010', '21120', '21201', '22011', '22100', '22222']
line violations 0 holes 0 three-point faces 0 cell violations 0 types [(1, 90), (2, 120)]
H per orientation [6, 6, 6, 6, 6, 6, 6, 6, 6, 6] cube sizes [(3, 30), (4, 60)] cross (tau,o) [((0, 2), 60)]
kernel omit 0 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 1 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 2 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 3 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 4 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
ca-tools omit 1 duplicate rows removed 0
ca-tools projection N 33 words ['00000', '00112', '00221', '01022', '01120', '01201', '01212', '02011', '02102', '02121', '02210', '10021', '10122', '10202', '10210', '11002', '11111', '11220', '12012', '12020', '12100', '12201', '20012', '20101', '20120', '20211', '21010', '21021', '21102', '21200', '22001', '22110', '22222']
line violations 0 holes 0 three-point faces 0 cell violations 0 types [(1, 90), (2, 120)]
H per orientation [6, 6, 6, 6, 6, 6, 6, 6, 6, 6] cube sizes [(3, 30), (4, 60)] cross (tau,o) [((0, 2), 60)]
kernel omit 0 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 1 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 2 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 3 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 4 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
ca-tools omit 2 duplicate rows removed 0
ca-tools projection N 33 words ['00000', '00121', '00212', '01022', '01102', '01210', '01221', '02011', '02112', '02120', '02201', '10012', '10122', '10201', '10220', '11020', '11111', '11202', '12002', '12021', '12100', '12210', '20021', '20102', '20110', '20211', '21001', '21012', '21120', '21200', '22010', '22101', '22222']
line violations 0 holes 0 three-point faces 0 cell violations 0 types [(1, 90), (2, 120)]
H per orientation [6, 6, 6, 6, 6, 6, 6, 6, 6, 6] cube sizes [(3, 30), (4, 60)] cross (tau,o) [((0, 2), 60)]
kernel omit 0 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 1 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 2 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 3 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 4 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
ca-tools omit 3 duplicate rows removed 0
ca-tools projection N 33 words ['00000', '00112', '00221', '01021', '01122', '01202', '01210', '02012', '02101', '02120', '02211', '10022', '10120', '10201', '10212', '11002', '11111', '11220', '12010', '12021', '12102', '12200', '20011', '20102', '20121', '20210', '21012', '21020', '21100', '21201', '22001', '22110', '22222']
line violations 0 holes 0 three-point faces 0 cell violations 0 types [(1, 90), (2, 120)]
H per orientation [6, 6, 6, 6, 6, 6, 6, 6, 6, 6] cube sizes [(3, 30), (4, 60)] cross (tau,o) [((0, 2), 60)]
kernel omit 0 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 1 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 2 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 3 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 4 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
ca-tools omit 4 duplicate rows removed 0
ca-tools projection N 33 words ['00000', '00122', '00211', '01021', '01102', '01212', '01220', '02012', '02110', '02121', '02201', '10012', '10120', '10202', '10221', '11022', '11111', '11200', '12001', '12020', '12102', '12210', '20021', '20101', '20112', '20210', '21002', '21010', '21120', '21201', '22011', '22100', '22222']
line violations 0 holes 0 three-point faces 0 cell violations 0 types [(1, 90), (2, 120)]
H per orientation [6, 6, 6, 6, 6, 6, 6, 6, 6, 6] cube sizes [(3, 30), (4, 60)] cross (tau,o) [((0, 2), 60)]
kernel omit 0 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 1 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 2 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 3 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 4 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
ca-tools omit 5 duplicate rows removed 0
ca-tools projection N 33 words ['00000', '00121', '00212', '01022', '01102', '01210', '01221', '02011', '02112', '02120', '02201', '10012', '10122', '10201', '10220', '11020', '11111', '11202', '12002', '12021', '12100', '12210', '20021', '20102', '20110', '20211', '21001', '21012', '21120', '21200', '22010', '22101', '22222']
line violations 0 holes 0 three-point faces 0 cell violations 0 types [(1, 90), (2, 120)]
H per orientation [6, 6, 6, 6, 6, 6, 6, 6, 6, 6] cube sizes [(3, 30), (4, 60)] cross (tau,o) [((0, 2), 60)]
kernel omit 0 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 1 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 2 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 3 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 4 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
ALL GATE AND N33 CHECKS PASSED
```

### `search34_raw.txt`

```text
local line-simple leaves 11776 admissible cubes 1152 sizes [(3, 36), (4, 864), (5, 216), (6, 36)]
local orbit 4 648 ['012', '020', '101', '200']
local orbit 3 36 ['022', '111', '200']
local orbit 4 216 ['001', '022', '111', '200']
local orbit 5 216 ['010', '022', '102', '111', '200']
local orbit 6 36 ['012', '021', '102', '120', '201', '210']
model 243 variables Counter({3: 19440, 2: 1215}) cover clauses 270 symmetry orbits 4 N 34 timeout_ms 60000
Z3 version 4.13.3.0
check-sat raw: 'unsat\n' seconds 0.1762883079999824
reason raw: '(:reason-unknown "no reason given")\n'
FINAL 34 unsat
```

### `search35_raw.txt`

```text
local line-simple leaves 11776 admissible cubes 1152 sizes [(3, 36), (4, 864), (5, 216), (6, 36)]
local orbit 4 648 ['012', '020', '101', '200']
local orbit 3 36 ['022', '111', '200']
local orbit 4 216 ['001', '022', '111', '200']
local orbit 5 216 ['010', '022', '102', '111', '200']
local orbit 6 36 ['012', '021', '102', '120', '201', '210']
model 243 variables Counter({3: 19440, 2: 1215}) cover clauses 270 symmetry orbits 4 N 35 timeout_ms 60000
Z3 version 4.13.3.0
check-sat raw: 'unsat\n' seconds 0.13210698099999263
reason raw: '(:reason-unknown "no reason given")\n'
FINAL 35 unsat
```

### `search33_raw.txt`

```text
local line-simple leaves 11776 admissible cubes 1152 sizes [(3, 36), (4, 864), (5, 216), (6, 36)]
local orbit 4 648 ['012', '020', '101', '200']
local orbit 3 36 ['022', '111', '200']
local orbit 4 216 ['001', '022', '111', '200']
local orbit 5 216 ['010', '022', '102', '111', '200']
local orbit 6 36 ['012', '021', '102', '120', '201', '210']
model 243 variables Counter({3: 19440, 2: 1215}) cover clauses 270 symmetry orbits 4 N 33 timeout_ms 60000
Z3 version 4.13.3.0
check-sat raw: 'sat\n' seconds 0.20979927099995166
get-value raw: ((s00000 false)
 (s00001 false)
 (s00002 false)
 (s00010 false)
 (s00011 false)
 (s00012 false)
 (s00020 false)
 (s00021 false)
 (s00022 true)
 (s00100 false)
 (s00101 false)
 (s00102 false)
 (s00110 true)
 (s00111 false)
 (s00112 false)
 (s00120 false)
 (s00121 false)
 (s00122 false)
 (s00200 false)
 (s00201 true)
 (s00202 false)
 (s00210 false)
 (s00211 false)
 (s00212 false)
 (s00220 false)
 (s00221 false)
 (s00222 false)
 (s01000 false)
 (s01001 false)
 (s01002 false)
 (s01010 false)
 (s01011 true)
 (s01012 false)
 (s01020 false)
 (s01021 false)
 (s01022 false)
 (s01100 false)
 (s01101 false)
 (s01102 false)
 (s01110 false)
 (s01111 false)
 (s01112 false)
 (s01120 true)
 (s01121 false)
 (s01122 false)
 (s01200 true)
 (s01201 false)
 (s01202 false)
 (s01210 false)
 (s01211 false)
 (s01212 true)
 (s01220 false)
 (s01221 false)
 (s01222 false)
 (s02000 true)
 (s02001 false)
 (s02002 false)
 (s02010 false)
 (s02011 false)
 (s02012 false)
 (s02020 false)
 (s02021 false)
 (s02022 false)
 (s02100 false)
 (s02101 false)
 (s02102 true)
 (s02110 false)
 (s02111 true)
 (s02112 false)
 (s02120 false)
 (s02121 false)
 (s02122 false)
 (s02200 false)
 (s02201 false)
 (s02202 false)
 (s02210 false)
 (s02211 false)
 (s02212 false)
 (s02220 false)
 (s02221 true)
 (s02222 false)
 (s10000 false)
 (s10001 false)
 (s10002 false)
 (s10010 false)
 (s10011 true)
 (s10012 false)
 (s10020 false)
 (s10021 false)
 (s10022 false)
 (s10100 true)
 (s10101 false)
 (s10102 false)
 (s10110 false)
 (s10111 false)
 (s10112 false)
 (s10120 false)
 (s10121 true)
 (s10122 false)
 (s10200 false)
 (s10201 false)
 (s10202 true)
 (s10210 false)
 (s10211 false)
 (s10212 false)
 (s10220 false)
 (s10221 false)
 (s10222 false)
 (s11000 false)
 (s11001 false)
 (s11002 true)
 (s11010 false)
 (s11011 false)
 (s11012 false)
 (s11020 true)
 (s11021 false)
 (s11022 false)
 (s11100 false)
 (s11101 false)
 (s11102 false)
 (s11110 false)
 (s11111 false)
 (s11112 true)
 (s11120 false)
 (s11121 false)
 (s11122 false)
 (s11200 false)
 (s11201 false)
 (s11202 false)
 (s11210 false)
 (s11211 false)
 (s11212 false)
 (s11220 false)
 (s11221 true)
 (s11222 false)
 (s12000 false)
 (s12001 true)
 (s12002 false)
 (s12010 false)
 (s12011 false)
 (s12012 false)
 (s12020 false)
 (s12021 false)
 (s12022 false)
 (s12100 false)
 (s12101 false)
 (s12102 false)
 (s12110 false)
 (s12111 false)
 (s12112 false)
 (s12120 false)
 (s12121 false)
 (s12122 true)
 (s12200 false)
 (s12201 false)
 (s12202 false)
 (s12210 true)
 (s12211 false)
 (s12212 false)
 (s12220 false)
 (s12221 false)
 (s12222 false)
 (s20000 true)
 (s20001 false)
 (s20002 false)
 (s20010 false)
 (s20011 false)
 (s20012 false)
 (s20020 false)
 (s20021 false)
 (s20022 false)
 (s20100 false)
 (s20101 false)
 (s20102 false)
 (s20110 false)
 (s20111 false)
 (s20112 true)
 (s20120 false)
 (s20121 false)
 (s20122 false)
 (s20200 false)
 (s20201 false)
 (s20202 false)
 (s20210 false)
 (s20211 true)
 (s20212 false)
 (s20220 true)
 (s20221 false)
 (s20222 false)
 (s21000 false)
 (s21001 false)
 (s21002 false)
 (s21010 true)
 (s21011 false)
 (s21012 false)
 (s21020 false)
 (s21021 false)
 (s21022 false)
 (s21100 false)
 (s21101 true)
 (s21102 false)
 (s21110 false)
 (s21111 false)
 (s21112 false)
 (s21120 false)
 (s21121 false)
 (s21122 false)
 (s21200 false)
 (s21201 false)
 (s21202 false)
 (s21210 false)
 (s21211 false)
 (s21212 false)
 (s21220 false)
 (s21221 false)
 (s21222 true)
 (s22000 false)
 (s22001 false)
 (s22002 false)
 (s22010 false)
 (s22011 false)
 (s22012 true)
 (s22020 false)
 (s22021 true)
 (s22022 false)
 (s22100 false)
 (s22101 false)
 (s22102 false)
 (s22110 false)
 (s22111 false)
 (s22112 false)
 (s22120 true)
 (s22121 false)
 (s22122 false)
 (s22200 false)
 (s22201 false)
 (s22202 true)
 (s22210 false)
 (s22211 false)
 (s22212 false)
 (s22220 false)
 (s22221 false)
 (s22222 false))

solver witness N 33 words ['00022', '00110', '00201', '01011', '01120', '01200', '01212', '02000', '02102', '02111', '02221', '10011', '10100', '10121', '10202', '11002', '11020', '11112', '11221', '12001', '12122', '12210', '20000', '20112', '20211', '20220', '21010', '21101', '21222', '22012', '22021', '22120', '22202']
line violations 0 holes 0 three-point faces 0 cell violations 0 types [(1, 90), (2, 120)]
H per orientation [6, 6, 6, 6, 6, 6, 6, 6, 6, 6] cube sizes [(3, 30), (4, 60)] cross (tau,o) [((0, 2), 60)]
kernel omit 0 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 1 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 2 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 3 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
kernel omit 4 Hprime [6, 6, 6, 6] degrees [(0, 45), (2, 36)] Q1 True Q2 True
FINAL 33 sat
```
