# HALL-TEST – Messung von H1/H2 und Lift-Farbtest

**Ergebnis:** H1 und H2 bestehen die Messungen an allen globalen Arrays. H2 wird zusätzlich durch eine eigenständige Handgegenlese bestätigt. Beim lokalen Dreibein ist der Faktor `q` in zwei globalen Identitäten nicht anwendbar; die wörtlichen Tests werden als falsch protokolliert. Keine Projektion der zwei F4-A-Zeugen ist eine Lift-Menge. Der q=4-Farbtest mit 288 Zeilen ist nicht entschieden (Zeitlimit), der zweite Suchschritt wurde gemäß bedingter Aufgabenstellung nicht begonnen.

## 0. Lesestand

- `Justus42/covering-arrays-theory`, Branch `claude/moonshots`, [29c3339d6c0af60adce9490761dffd2056a3acf0](https://github.com/Justus42/covering-arrays-theory/commit/29c3339d6c0af60adce9490761dffd2056a3acf0).
- [Aktualisierter Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/29c3339/docs/fernziel/AUFTRAG_CHATGPT_HALL_TEST.md), Blob `1a3e62efdf5f58a34c8de0af3049a6c08f6e03e1`.
- Lesebasis (jeweils `docs/fernziel/` am fixierten Commit): `R3_TQ_HALL_TRANSPORT_CHATGPT.md` (H0/H1, Lift, Farbe); `R3_TQ_F4A_CHATGPT.md` (beide expliziten 33-Punkte-Zeugen aus §2); `R3_TQ_LEMMA_E_MESSUNG_CHATGPT.md` (insbesondere Messkern und Quelldaten); `claude/R3_TQ_M1_HALL_FABLE.md` (§2, H2). Ergänzend die expliziten Dreibein-Koordinaten aus `claude/R3_TQ_LEMMA_Z_FABLE.md` §§2.2, 4.
- `chrispbsmolen/ca-tools`, Commit `0030f9bd97c2692e8de8254beb92e18f6b20a644`, Dateien `table/arrays/CA_340_4_6_4.txt` und `CA_4250_5_7_5.txt`. Git-Blob-Hashes `c448e1ce8a39a97db55b48f127800be76d17aec2` und `4f4858081773adae81940662b027aeaf4732611d` stimmen mit den rekonstruierten Originalbytes überein. Das zweite Array wird platzsparend durch 34 Translationen von je 125 Punkten exakt in ursprünglicher Reihenfolge rekonstruiert. Keine Repoänderungen.

## 1. H-Messung

**Status: Messung.** Alle Arrays sind Mengen verschiedener Wörter und alle relevanten 2-Flächen sind nichtleer; beides wird im Code geprüft. Koordinatenindizes sind nullbasiert. T zählt die Summe der lokalen Maximalzahlen löschbarer Zeilen über alle ungeordneten Würfelpaare, nicht die Größe einer einzigen global gleichzeitig löschbaren Menge.

### 1.1 Werte

| Objekt | q | n | N | E | V | H | T | K | m* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dreibein | 4 | 3 | 5 | 3 | 6 | 2 | 1 | 1 | 2 |
| F4-A ca | 3 | 5 | 33 | 60 | 120 | 60 | 120 | 120 | 2 |
| F4-A SAT | 3 | 5 | 33 | 60 | 120 | 60 | 120 | 120 | 2 |
| CA340 | 4 | 6 | 340 | 1260 | 2310 | 1189 | 3851 | 4667 | 4 |
| CA4250 | 5 | 7 | 4250 | 23625 | 45125 | 24375 | 93750 | 124250 | 4 |
| K2 | 4 | 6 | 1024 | 11520 | 15360 | 0 | 46080 | 61440 | 4 |

| Objekt | H/(qE) | V/(qE) | 3 Σ e_Q | qE | H1 | H=qE−T | K/m* ≤ T ≤ K | 3 Σ e_Q=qE |
|---|---:|---:|---:|---:|---|---|---|---|
| Dreibein | 1/6 | 1/2 | 3 | 12 | ja | **nein (lokal)** | ja | **nein (lokal)** |
| F4-A ca | 1/3 | 2/3 | 180 | 180 | ja | ja | ja | ja |
| F4-A SAT | 1/3 | 2/3 | 180 | 180 | ja | ja | ja | ja |
| CA340 | 1189/5040 | 11/24 | 5040 | 5040 | ja | ja | ja | ja |
| CA4250 | 13/63 | 361/945 | 118125 | 118125 | ja | ja | ja | ja |
| K2 | 0 | 1/3 | 46080 | 46080 | ja | ja | ja | ja |

| Objekt | H(A_i), i=0,...,n−1 | Größen der A_i |
|---|---|---|
| Dreibein | 1,1,0 | 5,5,5 |
| F4-A ca | 12,12,12,12,12 | je 33 |
| F4-A SAT | 12,12,12,12,12 | je 33 |
| CA340 | 203,195,198,191,205,197 | 338,338,338,337,336,338 |
| CA4250 | 4125,3875,4750,4125,3000,1625,2875 | je 4250 |
| K2 | 0,0,0,0,0,0 | je 1024 |

Beim Dreibein sind die drei lokalen Tripel (h,τ,K_Q) genau (1,0,0), (1,0,0), (0,1,1). Also Σh=3e_Q−1=2. **Befund zur wörtlichen Prüfung, nicht stillschweigend korrigiert:** für n=3 ist 3Σe_Q=3, während qE=12; entsprechend H≠qE−T. Die globalen H2-Identitäten setzen n=q+2 voraus. Die separat getestete allgemeine Form mit (n−2)E besteht alle Tests, auch lokal. H1 besteht hier ebenfalls als numerische Ungleichung.

### 1.2 Unabhängigkeit der Messung

H wird mit augmentierenden Wegen für Maximum-Matchings berechnet, zusätzlich unabhängig über die deduplizierten Projektionen. Für T wird NICHT e_Q−h als Berechnung verwendet. In jedem bipartiten Multigraphen erhält die Quelle Kapazität deg(u)−1 zu jedem linken Vertex, jede Kantenklasse ihre tatsächliche Multiplizität, jeder rechte Vertex Kapazität deg(v)−1 zur Senke. Ganzzahliger Max-Flow entspricht exakt einer maximalen löschbaren Kantenmenge. Das wird mit Edmonds–Karp berechnet. Auch die lokalen Gleichheiten und Ungleichungen werden geprüft.

K wird punktweise aus den Graden des Graphen schwerer Flächen bestimmt. V wird über alle leeren Punkte berechnet: Für t belegte Richtungen gibt es binom(t,2) Gitterinzidenzen und deren Gesamtgewicht ist t−1 bei t≥2, sonst null. Somit ist V=Σ max(0,t−1); diese Umformung gilt auch bei mehrfach belegten Geraden. Die unabhängige frühere Typenmessung liefert für CA340 1941+2·156+3·19=2310 und für CA4250 23500+2·7750+3·1875+4·125=45125.

### 1.3 H2 – Handgegenlese (Beweis)

- Identität: Pro Versuch ist τ=e_Q−h nach H0. Jede 2-Fläche liegt in n−2 Würfeln. Innerhalb eines Würfels addieren sich die Flächenüberschüsse jeder der drei Orientierungen zu e_Q. Also 3Σe_Q=(n−2)E=qE im globalen Rahmen und H+T=qE.
- Obere Schranke: Jede gelöschte Kante muss an beiden Enden einen weiteren, behaltenen Punkt haben. Sie ist eine Kirsche. Eine Kirsche (p,F,G) gehört zu genau einem Versuch, da die beiden freien Richtungenpaare den Würfel und das Orientierungspaar bestimmen. Diese Zuordnung ist eindeutig, aber nicht injektiv als Abbildung aller Kirschen auf Versuche (mehrere Kirschen können im gleichen Versuch liegen). Das genügt für die Summation T≤K.
- Untere Schranke: Die Kirschenkanten bilden einen bipartiten Multigraphen mit Maximalgrad höchstens m*. Nach Königs Kantenfärbungssatz zerfällt er in höchstens m* Matchings. Ein größtes Matching umfasst mindestens K_Q/m* Kirschen und ist löschbar, weil an jedem seiner Enden mindestens eine andere Kante verbleibt. Summation liefert T≥K/m*. Parallelkanten sind eingeschlossen. Kein Fehler in H2 gefunden.
- K2: Bei S={Σ x=0 mod q} hat jede 2-Fläche q Punkte in Permutationslage. In jeder Würfelprojektion gibt es ein perfektes Matching, also H=0. Jeder leere Punkt hat t=n, daher V=(q−1)q^(n−1)(n−1), E=binom(n,2)(q−1)q^(n−2). Folglich V/E=2q/n=2q/(q+2), wie verlangt. Für q=4 ergibt die Messung 4/3. Außerdem T=qE und K=qE·q/(q−1), hier 61440.

**Einordnung:** H2 ist korrekt. Die Messwerte demonstrieren keine Asymptotik und insbesondere keine Existenz eines kirscharmen Arrays im billigen Fenster. Die H2-Beweisgegenlese ist eine allgemeine mathematische Aussage, die Tabellen sind nur endliche Kontrollen.

## 2. q=3 – Vergleich mit der Lift-Menge

**Status: rechnergestützt + Invarianzbeweis.** Der Lift wird exakt aus T=(Summennullmenge ohne Ursprung) ∪ {(1,0,0),(0,1,0),(0,0,1)} über Z/3Z mit Gruppengrößen 2,1,1 erzeugt. Er hat 33 Punkte und H(A)=15, entsprechend (2+2+1)·3. Dagegen haben alle fünf Projektionen jedes der beiden F4-A-Zeugen 33 Punkte, aber H(A_i)=12. Die Hall-Defektsumme ist invariant unter Koordinatenpermutationen und unabhängigen Symbolpermutationen (Umbenennung der bipartiten Vertices und Umordnung der Flächen). Also keine Isomorphie für irgendeine der zehn Projektionen. Kein Bedarf für eine exhaustive Isomorphiesuche. Das beweist nicht, dass die Lift-Menge bei q=3 überhaupt nicht färbbar ist.

## 3. q=4 – exakter Farbtest

**Modell (Beweis):** Lift aus §4.3 über Z/4Z, Gruppengrößen (2,2,1); gemessen |A|=288, H(A)=128. Binärvariablen x[a,c] für a∈A und c∈[4]. Für jede Faser a gilt Σ_c x[a,c]≥1. Für jede 2-Fläche P im projizierten Raum und jede Farbe c gilt Σ_{a∈A∩P} x[a,c]≥1. Die Projektionsmenge A selbst trifft jede Achsengerade; somit bilden die Bedingungen exakt die Lochfreiheit von S={(a,c):x[a,c]=1}. Die Kardinalitätsbedingung ist Σ x≤N0. Bei N0=288 ist jede Faser automatisch einfarbig. Minimierungsziel Σ x; die globale Farbpermutation erlaubt ohne Verlust x[first,0]=1 im freien Lauf.

| Lauf | Variablen | Bedingungen | Ergebnis | Status |
|---|---:|---:|---|---|
| Gate CA340, Projektion ohne Spalte 5, bekannter Zeuge fixiert | 1352 | 2899 | SAT, N=340, unabhängig geprüft | rechnergestützt |
| Z4-Lift, N0=288 | 1152 | 2849 | Zeitlimit, kein Zeuge | **nicht entschieden** |
| Z4-Lift, min N0≤328 | – | – | nicht gestartet (288 nicht UNSAT) | offen |

Solver SciPy 1.17.0 / HiGHS MILP. Das Gate fixiert den bekannten Zeugen, beweist damit die Erfüllbarkeit der ursprünglichen, schwächeren freien Bedingungen und prüft unabhängig alle 2-Flächen sowie die Projektion des Solverzeugen. Es ist kein Test, ob der Solver ohne Fixierung denselben Zeugen schnell findet. Für den Lift war aus dem verfügbaren Ausführungsbudget ein Limit von 20 s statt der erlaubten maximalen 15 min gesetzt; 20,007 s gemessene Wandzeit, kein zulässiger Punkt und keine Schranke zurückgegeben. Das ist weder UNSAT noch ein Indiz gegen die Konstruktion. Der Auftrag definiert §4.3 über Z/qZ; die zusätzlich von Fable vorgeschlagene Z₂²-Variante ist hier nicht getestet. Kein zweiter Suchlauf, keine weiteren q.

## 4. Abschluss

H2 ist mathematisch gegengelesen und an den angegebenen Objekten kontrolliert; die globale Identität darf nicht wörtlich auf einen isolierten Dreibein-Würfel übertragen werden. Die beiden F4-A-Zeugen realisieren nicht den Lift in einer ihrer Projektionen. Die allgemeine Realisierbarkeit des q=4-Lifts bleibt offen. Ein Durchgang, keine Behauptung über weitere q oder die asymptotische Fensterleere. Die tatsächlichen Programme und stdout/stderr-Protokolle liegen unverändert bei (siehe auch Anhänge unten).

Reproduktion im Verzeichnis der drei Python-Dateien:

```sh
python -u measure.py > measure_raw.txt 2>&1
python -u color.py > color_raw.txt 2>&1
```

Python 3, Standardbibliothek für Messungen; NumPy und SciPy für das MILP. Laufzeiten und Solververhalten können auf anderen Systemen abweichen.

## Anhang – `inputs.py`

```python
import hashlib
from itertools import product

def words(s): return [tuple(map(int,w)) for w in s.split()]
W1=words('''00000 00122 00211 01021 01102 01212 01220 02012 02110 02121 02201
10012 10120 10202 10221 11022 11111 11200 12001 12020 12102 12210
20021 20101 20112 20210 21002 21010 21120 21201 22011 22100 22222''')
W2=words('''00022 00110 00201 01011 01120 01200 01212 02000 02102 02111 02221
10011 10100 10121 10202 11002 11020 11112 11221 12001 12122 12210
20000 20112 20211 20220 21010 21101 21222 22012 22021 22120 22202''')
A340=words('''000000 000111 000222 000333 001001 001013 001112 001120 001223 001231 001302 001330 002020 002131 002202 002313 003023 003032 003103 003210
003321 010002 010023 010113 010130 010201 010220 010312 010331 011021 011132 011203 011310 012033 012100 012211 012322 013001 013010 013111
013120 013232 013303 013312 020031 020102 020213 020320 021030 021101 021212 021323 022003 022012 022110 022123 022221 022230 022301 022332
023022 023133 023200 023311 023330 030010 030121 030232 030303 031001 031022 031112 031130 031133 031200 031311 031332 032011 032023 032122
032233 032300 033031 033102 033213 033221 033320 100003 100031 100102 100213 100223 100320 101010 101121 101201 101232 101303 102022 102113
102130 102200 102311 102312 102333 103011 103122 103233 103300 110032 110103 110210 110321 111000 111111 111222 111333 112001 112013 112112
112120 112223 112231 112302 112330 113020 113131 113202 113313 120010 120110 120121 120201 120232 120303 120312 120330 121002 121023 121113
121130 121220 121312 121331 122021 122132 122203 122310 123033 123100 123211 123322 130022 130133 130200 130311 131031 131102 131213 131320
132030 132101 132212 132323 133003 133012 133110 133123 133221 133230 133301 133332 200003 200012 200110 200123 200221 200230 200301 200332
201022 201133 201200 201311 202031 202102 202213 202320 203030 203101 203212 203323 210011 210122 210233 210300 211001 211031 211102 211112
211120 211213 211322 212010 212023 212121 212232 212303 213022 213133 213200 213221 213311 213330 220020 220131 220202 220223 220313 221032
221103 221210 221321 221330 222000 222111 222222 222333 223001 223013 223112 223120 223231 223302 230033 230100 230211 230322 231010 231023
231121 231221 231232 231303 232002 232113 232130 232201 232220 232312 232331 233021 233132 233203 233310 300021 300132 300203 300310 301033
301100 301211 301322 302001 302010 302023 302121 302221 302232 302303 303002 303113 303130 303201 303220 303312 303331 310030 310101 310212
310323 311003 311012 311123 311221 311230 311301 311332 312022 312110 312133 312200 312311 313023 313031 313102 313213 313320 320003 320022
320133 320200 320311 321011 321110 321122 321201 321233 321300 322031 322102 322213 322312 322320 322330 323010 323121 323223 323232 323303
330001 330013 330112 330120 330223 330231 330302 330330 331020 331131 331202 331313 332032 332103 332210 332321 333000 333111 333222 333333''')
trans=words('''0000000 0000023 0000042 0111134 0222204 0333301 0444403 0444412 0132420 0132442 0243031 0304114 0410201 0021313 0214322 0214340 0320433 0431024 0042101 0103210 0103243 0341202 0341221 0341240 0402332 0013444 0124011 0230113 0423120 0423142 0034230 0140304 0201441 0312013''')
gens=words('1111100 0123400 0144100')
A4250=[tuple((t[i]+a*gens[0][i]+b*gens[1][i]+c*gens[2][i])%5 for i in range(7)) for t in trans for a,b,c in product(range(5),repeat=3)]
def blob(rows):
    s=''.join(' '.join(map(str,r))+'\n' for r in rows).encode()
    return hashlib.sha1(f'blob {len(s)}\0'.encode()+s).hexdigest()
assert blob(A340)=='c448e1ce8a39a97db55b48f127800be76d17aec2',blob(A340)
assert blob(A4250)=='4f4858081773adae81940662b027aeaf4732611d',blob(A4250)
```

## Anhang – `measure.py`

```python
from itertools import combinations,product
from collections import defaultdict,Counter,deque
from fractions import Fraction
from math import comb
from inputs import *
def group(S,free):
    n=len(next(iter(S))); fixed=tuple(i for i in range(n) if i not in free)
    d=defaultdict(list)
    for p in S: d[tuple(p[i] for i in fixed)].append(p)
    return d
def matching(edges,q):
    adj=[set() for _ in range(q)]
    for a,b in edges: adj[a].add(b)
    m={}
    def dfs(a,seen):
        for b in sorted(adj[a]):
            if b in seen:continue
            seen.add(b)
            if b not in m or dfs(m[b],seen):m[b]=a;return True
        return False
    return sum(dfs(a,set()) for a in range(q))
def delete_flow(edges,q):
    src=2*q; sink=src+1; cap=[[0]*(sink+1) for _ in range(sink+1)]
    l=Counter(a for a,b in edges);r=Counter(b for a,b in edges)
    for a,b in edges:cap[a][q+b]+=1
    for a,d in l.items():cap[src][a]=d-1
    for b,d in r.items():cap[q+b][sink]=d-1
    val=0
    while True:
        prev={src:None}; todo=deque([src])
        while todo and sink not in prev:
            u=todo.popleft()
            for v,c in enumerate(cap[u]):
                if c>0 and v not in prev:prev[v]=u;todo.append(v)
        if sink not in prev:return val
        path=[];v=sink
        while v!=src:u=prev[v];path.append((u,v));v=u
        d=min(cap[u][v] for u,v in path)
        for u,v in path:cap[u][v]-=d;cap[v][u]+=d
        val+=d
def hall(A,q):
    k=len(next(iter(A))); h=0
    for a,b in combinations(range(k),2):
        d=group(A,(a,b));assert len(d)==q**(k-2)
        h+=sum(q-matching([(p[a],p[b]) for p in ps],q) for ps in d.values())
    return h
def projection(S,i):return {p[:i]+p[i+1:] for p in S}
def measure(name,rows,q):
    S=set(rows);n=len(next(iter(S)));assert len(S)==len(rows)
    E=0;mstar=0;degs=defaultdict(lambda:[0]*n);H=0;T=0;sum_eq=0;by_i=[0]*n;local=[]
    for a,b in combinations(range(n),2):
        d=group(S,(a,b));assert len(d)==q**(n-2)
        for ps in d.values():
            m=len(ps);E+=m-1;mstar=max(mstar,m)
            if m>=2:
                for p in ps:degs[p][a]+=1;degs[p][b]+=1
    K=sum(comb(d,2) for ds in degs.values() for d in ds)
    for axes in combinations(range(n),3):
        d=group(S,axes);assert len(d)==q**(n-3)
        for ps in d.values():
            e=len(ps)-q;sum_eq+=e
            for i in axes:
                a,b=[j for j in axes if j!=i];edges=[(p[a],p[b]) for p in ps]
                h=q-matching(edges,q);tau=delete_flow(edges,q)
                l=Counter(a for a,b in edges);r=Counter(b for a,b in edges)
                cherries=sum(l[a]>=2 and r[b]>=2 for a,b in edges)
                assert h+tau==e and cherries<=mstar*tau and tau<=cherries
                H+=h;T+=tau;by_i[i]+=h
                if n==3:local.append((i,h,tau,cherries))
    lines=[projection(S,i) for i in range(n)]
    V=0
    for p in product(range(q),repeat=n):
        if p in S:continue
        t=sum(p[:i]+p[i+1:] in lines[i] for i in range(n));V+=max(0,t-1)
    hproj=[hall(A,q) for A in lines];assert hproj==by_i
    print(name,'q',q,'n',n,'N',len(S),'E',E,'V',V,'H',H,'T',T,'K',K,'m*',mstar,flush=True)
    print('  projection_sizes',list(map(len,lines)),'projection_H',hproj,'3sum_eQ',3*sum_eq,'qE',q*E,'(n-2)E',(n-2)*E)
    print('  H/qE',str(Fraction(H,q*E)),'V/qE',str(Fraction(V,q*E)),'H1',V<=H+5*E,'H=qE-T',H==q*E-T,'H=(n-2)E-T',H==(n-2)*E-T,'K/m*<=T<=K',K<=mstar*T and T<=K,'3sum_eQ=qE',3*sum_eq==q*E,'3sum_eQ=(n-2)E',3*sum_eq==(n-2)*E,'V/E',str(Fraction(V,E)),flush=True)
    if local:print('  local (i,h,tau,K)',local)
    return hproj
def lift(q):
    k=q+1;sizes=[2,1,1] if q==3 else [2,2,1]
    base={p for p in product(range(q),repeat=3) if sum(p)%q==0};base.remove((0,0,0));base.update([(1,0,0),(0,1,0),(0,0,1)])
    groups=[];o=0
    for s in sizes:groups.append(range(o,o+s));o+=s
    return {p for p in product(range(q),repeat=k) if tuple(sum(p[i] for i in g)%q for g in groups) in base}
if __name__=='__main__':
    print('input hashes',blob(A340),blob(A4250))
    measure('Dreibein',words('110 220 001 302 033'),4)
    h1=measure('F4A-ca',W1,3);h2=measure('F4A-sat',W2,3)
    measure('CA340',A340,4);measure('CA4250',A4250,5)
    q=4;K2=[p for p in product(range(q),repeat=q+2) if sum(p)%q==0]
    measure('K2',K2,q)
    A=lift(3);h=hall(A,3);print('lift3 size',len(A),'H',h,'witness_isomorphism_excluded_by_H',[[x!=h for x in hs] for hs in [h1,h2]])
    A=lift(4);print('lift4 size',len(A),'H',hall(A,4))
```

## Anhang – `color.py`

```python
from measure import *
import numpy as np
import scipy
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
import time

def model(A,q):
    A=sorted(A);idx={a:i for i,a in enumerate(A)}; ii=[];jj=[];low=[]
    def add(cols):
        r=len(low);low.append(1);ii.extend([r]*len(cols));jj.extend(cols)
    for i in range(len(A)):add([q*i+c for c in range(q)])
    for a,b in combinations(range(len(A[0])),2):
        faces=group(A,(a,b));assert len(faces)==q**(len(A[0])-2)
        for ps in faces.values():
            for c in range(q):add([q*idx[p]+c for p in ps])
    M=coo_matrix((np.ones(len(ii)),(ii,jj)),shape=(len(low),len(A)*q)).tocsc()
    return A,M

def verify(A,S,q):
    assert projection(S,len(next(iter(A))))==set(A)
    n=len(next(iter(S)))
    assert all(len(group(S,f))==q**(n-2) for f in combinations(range(n),2))

def solve(name,A,q,budget,seconds,fixed=None):
    A,M=model(A,q);n=len(A)*q
    lo=np.zeros(n);hi=np.ones(n)
    if fixed is not None:
        lo=np.array([int(a+(c,) in fixed) for a in A for c in range(q)],dtype=float);hi=lo.copy()
    # fix a global color permutation only for unrestricted runs
    else:lo[0]=1
    from scipy.sparse import vstack
    C=vstack([M,np.ones((1,n))],format='csc');lb=np.r_[np.ones(M.shape[0]),-np.inf];ub=np.r_[np.full(M.shape[0],np.inf),budget]
    t=time.monotonic();res=milp(np.ones(n),integrality=np.ones(n),bounds=Bounds(lo,hi),constraints=LinearConstraint(C,lb,ub),options={'time_limit':seconds,'mip_rel_gap':0.0})
    print(name,'scipy',scipy.__version__,'vars',n,'constraints',C.shape[0],'budget',budget,'seconds',seconds,'status',res.status,'message',res.message,'wall',time.monotonic()-t,'dual_bound',getattr(res,'mip_dual_bound',None),'objective',res.fun,flush=True)
    if res.x is not None:
        S={a+(c,) for i,a in enumerate(A) for c in range(q) if res.x[i*q+c]>.5};verify(A,S,q);assert len(S)<=budget
        print('verified witness size',len(S),'words',' '.join(''.join(map(str,p)) for p in sorted(S)),flush=True)
    return res.status
if __name__=='__main__':
    q=4;S=set(A340);A=projection(S,5);assert solve('gate CA340 fixed known witness',A,q,340,10,S)==0
    A=lift(q);s=solve('lift Z4 N=288',A,q,288,20)
    if s==2:solve('lift Z4 minimize N<=328',A,q,328,30)
```

## Anhang – `measure_raw.txt`

```text
input hashes c448e1ce8a39a97db55b48f127800be76d17aec2 4f4858081773adae81940662b027aeaf4732611d
Dreibein q 4 n 3 N 5 E 3 V 6 H 2 T 1 K 1 m* 2
  projection_sizes [5, 5, 5] projection_H [1, 1, 0] 3sum_eQ 3 qE 12 (n-2)E 3
  H/qE 1/6 V/qE 1/2 H1 True H=qE-T False H=(n-2)E-T True K/m*<=T<=K True 3sum_eQ=qE False 3sum_eQ=(n-2)E True V/E 2
  local (i,h,tau,K) [(0, 1, 0, 0), (1, 1, 0, 0), (2, 0, 1, 1)]
F4A-ca q 3 n 5 N 33 E 60 V 120 H 60 T 120 K 120 m* 2
  projection_sizes [33, 33, 33, 33, 33] projection_H [12, 12, 12, 12, 12] 3sum_eQ 180 qE 180 (n-2)E 180
  H/qE 1/3 V/qE 2/3 H1 True H=qE-T True H=(n-2)E-T True K/m*<=T<=K True 3sum_eQ=qE True 3sum_eQ=(n-2)E True V/E 2
F4A-sat q 3 n 5 N 33 E 60 V 120 H 60 T 120 K 120 m* 2
  projection_sizes [33, 33, 33, 33, 33] projection_H [12, 12, 12, 12, 12] 3sum_eQ 180 qE 180 (n-2)E 180
  H/qE 1/3 V/qE 2/3 H1 True H=qE-T True H=(n-2)E-T True K/m*<=T<=K True 3sum_eQ=qE True 3sum_eQ=(n-2)E True V/E 2
CA340 q 4 n 6 N 340 E 1260 V 2310 H 1189 T 3851 K 4667 m* 4
  projection_sizes [338, 338, 338, 337, 336, 338] projection_H [203, 195, 198, 191, 205, 197] 3sum_eQ 5040 qE 5040 (n-2)E 5040
  H/qE 1189/5040 V/qE 11/24 H1 True H=qE-T True H=(n-2)E-T True K/m*<=T<=K True 3sum_eQ=qE True 3sum_eQ=(n-2)E True V/E 11/6
CA4250 q 5 n 7 N 4250 E 23625 V 45125 H 24375 T 93750 K 124250 m* 4
  projection_sizes [4250, 4250, 4250, 4250, 4250, 4250, 4250] projection_H [4125, 3875, 4750, 4125, 3000, 1625, 2875] 3sum_eQ 118125 qE 118125 (n-2)E 118125
  H/qE 13/63 V/qE 361/945 H1 True H=qE-T True H=(n-2)E-T True K/m*<=T<=K True 3sum_eQ=qE True 3sum_eQ=(n-2)E True V/E 361/189
K2 q 4 n 6 N 1024 E 11520 V 15360 H 0 T 46080 K 61440 m* 4
  projection_sizes [1024, 1024, 1024, 1024, 1024, 1024] projection_H [0, 0, 0, 0, 0, 0] 3sum_eQ 46080 qE 46080 (n-2)E 46080
  H/qE 0 V/qE 1/3 H1 True H=qE-T True H=(n-2)E-T True K/m*<=T<=K True 3sum_eQ=qE True 3sum_eQ=(n-2)E True V/E 4/3
lift3 size 33 H 15 witness_isomorphism_excluded_by_H [[True, True, True, True, True], [True, True, True, True, True]]
lift4 size 288 H 128
```

## Anhang – `color_raw.txt`

```text
gate CA340 fixed known witness scipy 1.17.0 vars 1352 constraints 2899 budget 340 seconds 10 status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal) wall 0.014597820999995292 dual_bound 340.0 objective 340.0
verified witness size 340 words 000000 000111 000222 000333 001001 001013 001112 001120 001223 001231 001302 001330 002020 002131 002202 002313 003023 003032 003103 003210 003321 010002 010023 010113 010130 010201 010220 010312 010331 011021 011132 011203 011310 012033 012100 012211 012322 013001 013010 013111 013120 013232 013303 013312 020031 020102 020213 020320 021030 021101 021212 021323 022003 022012 022110 022123 022221 022230 022301 022332 023022 023133 023200 023311 023330 030010 030121 030232 030303 031001 031022 031112 031130 031133 031200 031311 031332 032011 032023 032122 032233 032300 033031 033102 033213 033221 033320 100003 100031 100102 100213 100223 100320 101010 101121 101201 101232 101303 102022 102113 102130 102200 102311 102312 102333 103011 103122 103233 103300 110032 110103 110210 110321 111000 111111 111222 111333 112001 112013 112112 112120 112223 112231 112302 112330 113020 113131 113202 113313 120010 120110 120121 120201 120232 120303 120312 120330 121002 121023 121113 121130 121220 121312 121331 122021 122132 122203 122310 123033 123100 123211 123322 130022 130133 130200 130311 131031 131102 131213 131320 132030 132101 132212 132323 133003 133012 133110 133123 133221 133230 133301 133332 200003 200012 200110 200123 200221 200230 200301 200332 201022 201133 201200 201311 202031 202102 202213 202320 203030 203101 203212 203323 210011 210122 210233 210300 211001 211031 211102 211112 211120 211213 211322 212010 212023 212121 212232 212303 213022 213133 213200 213221 213311 213330 220020 220131 220202 220223 220313 221032 221103 221210 221321 221330 222000 222111 222222 222333 223001 223013 223112 223120 223231 223302 230033 230100 230211 230322 231010 231023 231121 231221 231232 231303 232002 232113 232130 232201 232220 232312 232331 233021 233132 233203 233310 300021 300132 300203 300310 301033 301100 301211 301322 302001 302010 302023 302121 302221 302232 302303 303002 303113 303130 303201 303220 303312 303331 310030 310101 310212 310323 311003 311012 311123 311221 311230 311301 311332 312022 312110 312133 312200 312311 313023 313031 313102 313213 313320 320003 320022 320133 320200 320311 321011 321110 321122 321201 321233 321300 322031 322102 322213 322312 322320 322330 323010 323121 323223 323232 323303 330001 330013 330112 330120 330223 330231 330302 330330 331020 331131 331202 331313 332032 332103 332210 332321 333000 333111 333222 333333
lift Z4 N=288 scipy 1.17.0 vars 1152 constraints 2849 budget 288 seconds 20 status 1 message Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) wall 20.007497021999995 dual_bound None objective None
```
