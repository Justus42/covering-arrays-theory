# Weg 3 – MDS-Nähe minimaler kurzer Arrays

**Urteil: Abbruch nach Teilfrage 2.** Kein anwendbarer Stabilitätssatz gefunden. Die elf vorgegebenen q=3-Zeugen haben Abstand 4–7 von der nächstgelegenen perfekten Struktur (b=9), obwohl h/q² nur 2/3–2 beträgt. Die Schnitt-Reparatur bei q=5 hat dagegen exakt D=25=b/q². Das ist ein negativer Pilot für den allgemeinen MDS-Nähe-Hebel, kein asymptotischer Gegenbeweis gegen ihn oder gegen KV-H.

## 0. Lesestand und Ziel

Repo Justus42/covering-arrays-theory, Branch `claude/kv-wege`, fixierter [Commit 6dcf7179e9c256b2bc8f9f698b1d7e5e279718ee](https://github.com/Justus42/covering-arrays-theory/commit/6dcf7179e9c256b2bc8f9f698b1d7e5e279718ee). Gelesen und am Commit nachverifiziert (identische Blob-SHAs):

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/6dcf7179e9c256b2bc8f9f698b1d7e5e279718ee/docs/fernziel/AUFTRAG_CHATGPT_MDS_NAEHE.md), Blob `dfb97912d16ab5c037dbd0c3e9d26fb5b391177b`.
- [Synthese §§6–8](https://github.com/Justus42/covering-arrays-theory/blob/6dcf7179e9c256b2bc8f9f698b1d7e5e279718ee/docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md), Blob `157b91ff723c8c76a8c0b9a75c9e0f6e9d481116`.
- [Gegenmodell](https://github.com/Justus42/covering-arrays-theory/blob/6dcf7179e9c256b2bc8f9f698b1d7e5e279718ee/docs/fernziel/R3_TQ_KVH_GEGENMODELL_CHATGPT.md), Notation, §§2.1–2.4 und Rohausgabe §4, Blob `1cad052782dbd16c2653a804bffc77ec743727b6`.

Notation: n=q+1, b=q^(q−1), |T|=b+s, D(T)=min_C |C\T| über alle perfekten Codes C derselben Parameter, einschließlich nichtlinearer. T trifft jede 2-Fläche und ist inklusionsminimal. h zählt die nicht von Radius-1-Bällen um T bedeckten Punkte. Keine Repo-Änderung.

**Prüfung der Implikation:** Jede Menge C der Größe b, die alle 2-Flächen trifft, trifft jede genau einmal (je Orientierung gibt es b Flächen). Zwei verschiedene Punkte können also nicht Abstand ≤2 haben. Die Radius-1-Bälle sind disjunkt; jeder hat Größe 1+(q+1)(q−1)=q², zusammen bq²=q^n. Somit sind sie eine Partition. Für jeden von T unbedeckten Punkt liegt sein eindeutiger C-Ballmittelpunkt in C\T. Folglich h≤q²|C\T| und h≤q²D(T). Wenn D(T)=o(b/q) gleichmäßig über die minimale Klasse im Fenster s≤C₀b/q² für festes C₀, folgt h=o(qb). Die Reduktion der allgemeinen auf die minimale Klasse benutzt die bereits gegengelesene Monotonie von h. Die Implikation ist korrekt; ihre Umkehrung ist nicht hergeleitet.

## 1. Literatur-Gate

Websuche am 11.12.2026 nach `orthogonal array index one stability near MDS code covering array near optimal edit distance completion`, `partial MDS codes completion distance 3 orthogonal arrays`, `almost orthogonal arrays index unity covering arrays excess stability completion orthogonal arrays`, `near perfect codes Hamming space repair` und verwandten Varianten. Geprüft wurden insbesondere die folgenden konkret nummerierten Aussagen. Kein Treffer liefert die verlangte Garantie. Dies ist ein begrenzter Literaturbefund, kein Beweis der Nichtexistenz einer Publikation.

### 1.1 Martínez–Merino–Montoya–Tonelli-Cueto, Almost Orthogonal Arrays: Search Three Ways

[arXiv:2406.19516](https://arxiv.org/abs/2406.19516), [geprüfter PDF-Volltext](https://arxiv.org/pdf/2406.19516), Theorems 7.1 und 7.2, S. 22–23; §6.2. Die Sätze erzeugen bestimmte Arrays über Primzahlpotenzalphabeten mit kontrollierten Abweichungen für Stärke 2; enthaltene OA-Strukturen betreffen Spalten, nicht fast alle Zeilen eines beliebigen Eingabearrays. §6.2 verwendet Hammingabstand zwischen als Tabellen aufgefassten Arrays für eine lokale Heuristik. Weder dies noch die Konstruktionen liefern D(T)=o(b/q). Auch der Index-1-Spezialfall von Theorem 7.1 (ℓ=2) liefert keinen Reparatursatz. Die Satzformulierungen wurden im PDF auf S. 22 visuell geprüft.

### 1.2 Potapov, Embedding in MDS codes and Latin cubes

[arXiv:2109.14962v1](https://arxiv.org/abs/2109.14962), [PDF](https://arxiv.org/pdf/2109.14962), Theorem 1, S. 1; J. Combin. Designs 30 (2022), 626–633, [DOI](https://doi.org/10.1002/jcd.21849). Ein Code mit vorgegebenem Mindestabstand lässt sich bei unveränderter Länge in einen MDS-Code über einem eventuell größeren Alphabet einbetten. Zwei Hindernisse: T besitzt nicht notwendig Mindestabstand 3, und q darf hier nicht wachsen. Kein Schluss auf einen perfekten Code in [q]^(q+1). Theorem 1 visuell im PDF geprüft.

### 1.3 Excess coverage arrays and Levenshtein's conjecture

[Designs, Codes and Cryptography, DOI 10.1007/s10623-025-01722-9](https://link.springer.com/article/10.1007/s10623-025-01722-9), Volltext §4, Lemma 11 und Lemma 13. Lemma 11 charakterisiert bei speziellen Stärke-2-Arrays der Größe v(v+1) den Fall eines enthaltenen OA durch die Existenz sämtlicher konstanter Zeilen. Lemma 13 gibt eine Spaltenlöschungsreduktion für solche Arrays ohne OA. Der Überschuss beträgt v statt O(1) bei b=v²; außerdem ist die Art der Mehrfachdeckung vorgegeben. Ein Satz über fast vollständige Überlappung mit irgendeinem OA fehlt in diesen Aussagen. Relevant als Warnung vor wörtlicher OA-Inklusion, nicht als Stabilitätsbeweis.

### 1.4 Bereits bekannte Diskrepanzarbeit

Grishin–Zabokritskiy, [arXiv:2608.25716](https://arxiv.org/abs/2608.25716), Thm. 4.2 in der in der Synthese verwendeten Fassung. Der frühere Brückenbericht und Synthese §6 dokumentieren den Unterschied: Kontrolle der Ballvielfachheit aus Diskrepanz, nicht Kontrolle der fehlenden Codepunkte aus Kardinalität. Der Auftrag setzt diese Arbeit bereits als ausgewertet voraus. Keine erneute Behauptung über Satznummern einer neueren Fassung: deren PDF/HTML war in diesem Lauf nicht abrufbar.

**Teilurteil 1:** Keine nachprüfbare passende Stabilitätsaussage für beliebiges nichtlineares T, festes q,n, Stärke n−2 und s=O(b/q²). Insbesondere ist eine Embedding-Aussage nicht mit einer Reparatur im selben Hammingraum zu verwechseln. Keine Übernahme eines bloßen Suchtreffers als Beleg.

## 2. Daten

### 2.1 q=3: vollständige Enumeration aller perfekten Codes

Jede Projektion auf die ersten zwei Koordinaten eines perfekten Codes ist bijektiv. Für jedes der neun Paare (a,b) wird in fester Reihenfolge genau ein Paar (c,d) gewählt. Die Rekursion verwirft einen Kandidaten genau dann, wenn er zu einer schon gewählten Zeile Abstand ≤2 besitzt. Keine Symmetriequotientierung, keine Linearitätsannahme, kein Solver und keine Heuristik. Vollständigkeit folgt aus der Bijektion und dem notwendigen und hinreichenden Paarabstand ≥3. Jeder Blattcode hat neun Wörter. Alle 72 Blattcodes sind verschieden und separat auf Flächenüberdeckung, Privatheit und h=0 geprüft.

Unabhängige Kontrolle: alle 12 lateinischen Quadrate der Ordnung 3 durch Zeilenpermutationen erzeugen; alle geordneten Paare testen, ob die neun Symbolpaare verschieden sind. Die resultierende Menge der 72 OA stimmt exakt mit der ersten Enumeration überein. Das ist ein unabhängiger Konstruktionsweg mit derselben mathematischen Charakterisierung, kein unabhängiger externer Prüfer.

Alle elf minimalen Zeugen wurden aus den beiden `minimal`-Zeilenfolgen der Rohausgabe des Gegenmodellberichts übernommen und erneut auf Größe, Flächenüberdeckung, Inklusionsminimalität und h geprüft. Danach wurde jeder mit jedem der 72 Codes verglichen. Kein Anspruch, dass die Zeugen D(T) unter allen T maximieren (sie waren nach h ausgewählt).

| s | N | h | h/q² | D(T) | D/b | qD/b | Anzahl nächster C |
|---:|---:|---:|---:|---:|---:|---:|---:|
|2|11|6|2/3|4|4/9|4/3|4|
|3|12|9|1|5|5/9|5/3|4|
|4|13|14|14/9|6|2/3|2|8|
|5|14|15|5/3|6|2/3|2|8|
|6|15|18|2|7|7/9|7/3|48|
|7|16|15|5/3|6|2/3|2|8|
|8|17|16|16/9|7|7/9|7/3|64|
|9|18|15|5/3|7|7/9|7/3|72|
|10|19|13|13/9|4|4/9|4/3|1|
|11|20|14|14/9|5|5/9|5/3|6|
|12|21|14|14/9|6|2/3|2|34|

Jeder Zeuge verfehlt mindestens vier von neun Punkten jedes perfekten Codes; bei s=9 fehlen exakt sieben Punkte gegenüber **jedem** perfekten Code. Die untere Schranke h/q² ist deutlich schwächer als D(T). Im relevanten Fenster C₀=2 liegt unter den vorgelegten Zeugen nur s=2; dort D=4>b/q=3 und h=6. Schon dieser Zeuge ist im endlichen Sinn fern vom perfekten Code. Für s>2 gilt bei q=3 nicht mehr C₀=2. Kein Schluss auf die Ordnung bei q→∞ aus einer einzelnen Alphabetgröße. 

### 2.2 q=5: Schnitt-Reparatur, exaktes Minimum über alle Codes

Setze H mit Spalten v_a=(1,a), a=0,…,4, und v_5=(0,1). C=ker H, j=0,k=1,i=2, l=3. R={c∈C:c_j=c_k=0}, A=(R+e_i)∪(R+e_j)∪(R+e_k), T=(C\R)∪A. Das ist exakt die Familie des Gegenmodellberichts. Der Code bestätigt b=625, |R|=25, |A|=75, |T|=675, s=50, h=150, jede 2-Fläche getroffen, jede Zeile privat. Die Wahl des Ausgangscodes liefert zunächst nur D≤25, nicht automatisch Gleichheit.

**Untere Schranke durch Konflikt-Matching (Nachweis der verlangten Gleichheit, keine neue allgemeine Stabilitätsbehauptung).** Jedem neuen Punkt x∈A ordnen wir injektiv einen alten Punkt y∈C\R mit Abstand 2 zu. Für c∈R sind die drei Zuordnungen

- c+e_i ↦ c+(1,3,1,0,0,0),
- c+e_j ↦ c+(1,0,2,2,0,0),
- c+e_k ↦ c+(0,1,3,1,0,0).

Alle drei Translationsvektoren liegen in ker H (direkt modulo 5); die ersten zwei Koordinaten der Bilder sind (1,3), (1,0) und (0,1). Damit liegen die Bilder außerhalb R und sind zwischen den Klassen disjunkt. Innerhalb jeder Klasse ist die Translation injektiv. Der Abstand zum jeweiligen neuen Punkt beträgt exakt 2. Der Code prüft alle 75 Paare explizit.

Ein beliebiger perfekter Code C' (auch nichtlinear) kann aus jedem der 75 disjunkten Paare höchstens einen Punkt enthalten. Die übrigen 525 Punkte von T sind unpaarig. Also |C'∩T|≤75+525=600. Gleichheit erreicht C. Damit

D(T)=625−600=25=b/q², h/q²=6, D/b=1/25, qD/b=1/5.

Keine Enumeration sämtlicher q=5-Codes nötig: das Matching ist ein exaktes universelles Zertifikat für das Minimum. Die Familie ist also bei q=5 tatsächlich deutlich näher an einem perfekten Code als die q=3-Zeugen (keine direkte Vergleichbarkeit der unterschiedlichen s/b und q).

## 3. Abschluss gemäß Abbruchregel

Der Literatur-Gate liefert keinen verwendbaren Satz. Die q=3-Daten zeigen mit 4/9≤D/b≤7/9 große relative Defekte, bereits bei s=2. Damit ist das operative Abbruchsignal erfüllt. Die q=5-Familie zeigt zugleich, dass ein strukturierter Bau im Fenster C₀=2 die gewünschte Nähe erreichen kann. Das ist weder eine Bestätigung noch eine Widerlegung der universellen asymptotischen Vermutung.

**Für die Synthese:** Weg 3 parken (negativer Pilot, kein allgemeines MDS-Stabilitätslemma verfügbar); KV-H bleibt offen. Der geprüfte Schluss h≤q²D bleibt korrekt. Keine weiteren Beweisversuche, keine zusätzlichen Suchinstanzen, keine Lean- oder Repo-Änderungen. Einschränkung: die Literaturrecherche ist nicht exhaustiv, q=3 nur die vorgegebenen Zeugen, q=5 nur die eine Familie. Alle berichteten Minima für diese Instanzen sind exakt.

## 4. Vollständiger ausgeführter Code

Aufruf: `python /mnt/data/mds_naehe.py > /mnt/data/mds_naehe_raw.txt 2>&1` (Exit 0). Standardbibliothek Python, deterministisch, keine numerische Toleranz. Der Eingabetext wurde aus den veröffentlichten minimalen Zeugen übernommen; für q=5 werden die Punkte neu konstruiert. Die zweite Enumeration und das Matching sind selbst gewählte Zertifikate zur zusätzlichen Absicherung.

```python
from itertools import product, combinations
from collections import Counter
from fractions import Fraction

# Minimal witnesses, transcribed from the two raw logs, section 4.
W = {
2:'0000 0111 0222 1012 1100 1121 1210 2011 2020 2102 2201',
3:'0000 0021 0111 0222 1012 1100 1122 1211 2002 2110 2201 2220',
4:'0000 0111 0222 1001 1010 1022 1100 1202 2020 2122 2200 2212 2221',
5:'0000 0102 0111 0222 1010 1022 1100 1121 1220 2011 2101 2200 2212 2221',
6:'0000 0012 0021 0111 0201 1022 1100 1112 1121 1202 2020 2110 2200 2212 2221',
7:'0000 0012 0101 0111 0122 0202 1000 1011 1022 1121 1201 2010 2120 2200 2211 2222',
8:'0000 0100 0101 0111 0122 0202 1000 1010 1011 1022 1111 1212 2020 2121 2200 2211 2222',
9:'0000 0100 0101 0111 0122 0202 1000 1011 1020 1022 1121 1222 2010 2111 2200 2211 2212 2222',
10:'0000 0002 0011 0021 0111 0212 0222 1000 1100 1102 1121 1210 1220 2001 2101 2200 2202 2211 2221',
11:'0000 0001 0021 0102 0111 0202 0211 1000 1020 1021 1110 1122 1210 1222 2002 2010 2011 2022 2112 2212',
12:'0000 0012 0021 0102 0111 0201 1000 1002 1011 1021 1101 1201 2010 2020 2022 2100 2121 2200 2202 2211 2221'}
H = [6,9,14,15,18,15,16,15,13,14,14]

def dist(x,y):
    return sum(a!=b for a,b in zip(x,y))

def verify(q,n,T):
    P = list(product(range(q),repeat=n))
    O = list(combinations(range(n),n-2))
    proj=lambda x,J:tuple(x[j] for j in J)
    counts=[Counter(proj(x,J) for x in T) for J in O]
    assert all(len(D)==q**(n-2) for D in counts)
    assert all(any(D[proj(x,J)]==1 for J,D in zip(O,counts)) for x in T)
    covered=set(T)
    for x in T:
        for j in range(n):
            for a in range(q):
                covered.add(x[:j]+(a,)+x[j+1:])
    return len(P)-len(covered)

def codes3():
    # Each first-coordinate pair occurs exactly once. Assign last two
    # coordinates in lexicographic order, enforcing all six projections
    # by pairwise distance >=3. No symmetry reductions.
    P=list(product(range(3),repeat=2))
    def dfs(k,rows):
        if k==len(P):
            yield frozenset(rows)
            return
        for tail in P:
            x=P[k]+tail
            if all(dist(x,y)>=3 for y in rows):
                yield from dfs(k+1,rows+[x])
    return list(dfs(0,[]))

C3=codes3()
assert len(C3)==len(set(C3))
assert all(verify(3,4,C)==0 for C in C3)
# Independent enumeration via every pair of orthogonal Latin squares.
from itertools import permutations
latin=[]
for rows in product(list(permutations(range(3))),repeat=3):
    if all(len({rows[i][j] for i in range(3)})==3 for j in range(3)):
        latin.append(rows)
other=set()
for L,M in product(latin,repeat=2):
    C=frozenset((i,j,L[i][j],M[i][j]) for i,j in product(range(3),repeat=2))
    if len({x[2:] for x in C})==9:
        other.add(C)
assert other==set(C3)
print('q=3 codes',len(C3),'Latin squares',len(latin),'independent enumeration agrees',True)
for s,words in W.items():
    T={tuple(map(int,w)) for w in words.split()}
    assert len(T)==9+s
    h=verify(3,4,T)
    assert h==H[s-2]
    ds=[len(C-T) for C in C3]
    d=min(ds)
    assert 9*d>=h
    C=min((tuple(sorted(C)) for C,z in zip(C3,ds) if z==d))
    print('s',s,'N',len(T),'h',h,'min_missing',d,'h/q^2',Fraction(h,9),
          'd/b',Fraction(d,9),'q*d/b',Fraction(d,3),'minimizers',ds.count(d))
    print('  nearest',' '.join(''.join(map(str,x)) for x in C))

# q=5: same parity check columns as the Gegenmodell code.
q=5;n=6;b=q**4
V=[(1,a) for a in range(q)]+[(0,1)]
def syn(x):
    return tuple(sum(a*v[k] for a,v in zip(x,V))%q for k in (0,1))
def add(x,y):return tuple((a+c)%q for a,c in zip(x,y))
def e(j):return tuple(int(k==j) for k in range(n))
C={x for x in product(range(q),repeat=n) if syn(x)==(0,0)}
j,k,i,l=0,1,2,3
R={x for x in C if x[j]==x[k]==0}
A={add(x,e(a)) for x in R for a in (i,j,k)}
T=(C-R)|A
assert len(C)==b and len(R)==25 and len(A)==75 and not A&C
assert verify(q,n,C)==0
h=verify(q,n,T)
assert h==150 and len(T)==675
# Construct a disjoint conflict matching A -> C\R via 3 translations.
matching={}
for a,f,g in [(i,j,k),(j,i,l),(k,i,l)]:
    ds=[]
    for u,v in product(range(1,q),repeat=2):
        d=list(e(a));d[f]=u;d[g]=v;d=tuple(d)
        if syn(d)==(0,0):ds.append(d)
    assert len(ds)==1
    d=ds[0]
    print('q=5 shift',a,'kernel translation',d)
    for x in sorted(R):
        z=add(x,e(a));y=add(x,d)
        assert y in C-R and dist(z,y)==2 and z not in matching
        matching[z]=y
assert set(matching)==A and len(set(matching.values()))==len(A)
# Any distance-3 code contains at most one endpoint of each pair.
upper=len(C-R)-len(A)+len(matching)
assert upper==len(C&T)==600
print('q=5 b',b,'N',len(T),'s',len(T)-b,'h',h,'h/q^2',Fraction(h,25),
      'matching',len(matching),'max_overlap',upper,'min_missing',b-upper,
      'd/b',Fraction(b-upper,b),'q*d/b',Fraction(q*(b-upper),b))
print('PASS')
```

## 5. Unveränderte Rohausgabe (stdout + stderr)

```text
q=3 codes 72 Latin squares 12 independent enumeration agrees True
s 2 N 11 h 6 min_missing 4 h/q^2 2/3 d/b 4/9 q*d/b 4/3 minimizers 4
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
s 3 N 12 h 9 min_missing 5 h/q^2 1 d/b 5/9 q*d/b 5/3 minimizers 4
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
s 4 N 13 h 14 min_missing 6 h/q^2 14/9 d/b 2/3 q*d/b 2 minimizers 8
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
s 5 N 14 h 15 min_missing 6 h/q^2 5/3 d/b 2/3 q*d/b 2 minimizers 8
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
s 6 N 15 h 18 min_missing 7 h/q^2 2 d/b 7/9 q*d/b 7/3 minimizers 48
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
s 7 N 16 h 15 min_missing 6 h/q^2 5/3 d/b 2/3 q*d/b 2 minimizers 8
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
s 8 N 17 h 16 min_missing 7 h/q^2 16/9 d/b 7/9 q*d/b 7/3 minimizers 64
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
s 9 N 18 h 15 min_missing 7 h/q^2 5/3 d/b 7/9 q*d/b 7/3 minimizers 72
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
s 10 N 19 h 13 min_missing 4 h/q^2 13/9 d/b 4/9 q*d/b 4/3 minimizers 1
  nearest 0000 0111 0222 1021 1102 1210 2012 2120 2201
s 11 N 20 h 14 min_missing 5 h/q^2 14/9 d/b 5/9 q*d/b 5/3 minimizers 6
  nearest 0000 0111 0222 1021 1102 1210 2012 2120 2201
s 12 N 21 h 14 min_missing 6 h/q^2 14/9 d/b 2/3 q*d/b 2 minimizers 34
  nearest 0000 0111 0222 1012 1120 1201 2021 2102 2210
q=5 shift 2 kernel translation (1, 3, 1, 0, 0, 0)
q=5 shift 0 kernel translation (1, 0, 2, 2, 0, 0)
q=5 shift 1 kernel translation (0, 1, 3, 1, 0, 0)
q=5 b 625 N 675 s 50 h 150 h/q^2 6 matching 75 max_overlap 600 min_missing 25 d/b 1/25 q*d/b 1/5
PASS
```
