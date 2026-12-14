# Gegenlese Stern q = 6 — Nr. 149

**Lesestand:** `Justus42/covering-arrays-theory`, `main`, Commit [`2c4d7f20d5adab6aa459d762202c8b490537734c`](https://github.com/Justus42/covering-arrays-theory/commit/2c4d7f20d5adab6aa459d762202c8b490537734c). Nur gelesen; keine Repo-Änderung. Gegenlese, kein eigener Statuswechsel.

**Ergebnis:** Die Umformung aus Lemma K, die Normierung und die volle CNF sind korrekt. Insbesondere gibt es keine zu starke Nebenbedingung. Die lokal erzeugte q=6-CNF stimmt bytebezogen (SHA-256) mit der im DRAT-Prüfprotokoll bezeichneten CNF überein. Die drei geforderten Kontrollen liefern UNSAT, UNSAT und SAT; die SAT-Belegung wurde zusätzlich direkt an der Definition geprüft. Empfehlung: Nr. 149 nach den Kriterien des Auftrags **B (Rechnung mit geprüftem Zertifikat und gegengelesener Kodierung)**. Die ursprüngliche DRAT-Prüfung wurde hier nicht wiederholt; der große Beweis ist laut Bericht nicht gespeichert. Die Empfehlung stützt sich insofern auf das vorhandene Prüfprotokoll, nicht auf eine zweite Zertifikatsprüfung.

## 1. Quellen

Alle auf dem genannten Commit:

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/2c4d7f20d5adab6aa459d762202c8b490537734c/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_STERN_Q6.md)
- [Stern q=6, §§1–3, 5](https://github.com/Justus42/covering-arrays-theory/blob/2c4d7f20d5adab6aa459d762202c8b490537734c/docs/fernziel/R3_TQ_STERN_Q6.md)
- [Schubfach 2, §§0, 5.1–5.2](https://github.com/Justus42/covering-arrays-theory/blob/2c4d7f20d5adab6aa459d762202c8b490537734c/docs/fernziel/claude/R3_TQ_SCHUBFACH2_FABLE.md)
- [CNF-Generator](https://github.com/Justus42/covering-arrays-theory/blob/2c4d7f20d5adab6aa459d762202c8b490537734c/scripts/fernziel/stern_q6/stern_cnf.py), Git-Blob `145b735149f7cfd4ed6b3a5e0f7e924d74e77171`.
- [DRAT-Prüfprotokoll des vollen Modells q=6](https://github.com/Justus42/covering-arrays-theory/blob/2c4d7f20d5adab6aa459d762202c8b490537734c/scripts/fernziel/stern_q6/roh/voll_q6_drat.txt)
- [Abnahme, Nachtrag 31](https://github.com/Justus42/covering-arrays-theory/blob/2c4d7f20d5adab6aa459d762202c8b490537734c/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md).

## 2. Umformungen (§2a, b) und Anschluss an Lemma K

Sei A eine q-elementige Menge, K ein 4-Flach der lateinischen Hülle, S die eingeschränkte Überdeckung jeder 2-Fläche. Nach Umnummerierung der vier freien Koordinaten hat das Kreuz die Form F12 und F13 durch denselben Punkt. Die Projektion auf die letzten drei Koordinaten ist eine Bijektion L_K → A³: Für jede Festlegung der letzten drei Koordinaten gibt es genau einen Hüllenpunkt, da die Gerade der ersten Koordinate genau einmal getroffen wird. Schreibe ihn als (λ(x,y,z),x,y,z). Die Hülleneigenschaft in den übrigen drei Richtungen ist genau die Bijektivität von λ auf jeder Achsengeraden. Umgekehrt definiert jede solche λ eine lokale lateinische Hülle in A⁴.

Mit W = π₁(S) gilt |W| = |S|. Die Basisschranke des 4-Flachs ist q², also e_K=|W|−q². Folglich ist e_K=q−1 exakt die Bedingung (K) |W|=q²+q−1. Die sechs Typen von 2-Flächen werden vollständig erfasst:

- Drei Typen mit freier Koordinate 1: Die zwei festen Raumkoordinaten bezeichnen eine Gerade in A³; deren Schnitt mit W ist nichtleer (G).
- Drei Typen ohne freie Koordinate 1: Fest sind der Farbwert a und eine Raumkoordinate i mit Wert c. Ein Treffer ist genau p∈W mit p_i=c und λ(p)=a (E).

Keine Überdeckungsbedingung fehlt. Eine volle Fläche F1j bedeutet die ganze entsprechende Gerade in W, denn L_K enthält in dieser Fläche genau q Punkte.

### 2.1 Kreuz ⇒ Stern (Lemma K, Teil 1)

Nach Umbenennung liege das projizierte Kreuz im Ursprung, mit vollen x- und y-Achsen. In jeder der beiden Richtungen zerlegen q² parallele Geraden den Raum. Die volle Achse verbraucht alle q−1 Einheiten Überschuss. Alle anderen Geraden der Richtung tragen genau einen W-Punkt, da (G) gilt.

In der Ebene z=0 sind daher genau die beiden Achsen enthalten. Für jedes d≠0 ist W in der Ebene z=d eine Permutationsmatrix: Jede x-Gerade und jede y-Gerade in dieser Ebene ist nicht die entsprechende Achse und trägt genau einen Punkt. Sei m die Anzahl der d≠0, für die (0,0,d) fehlt. In jeder solchen Ebene gibt es zwei verschiedene W-Punkte (β,0,d) und (0,γ,d), mit β,γ≠0. Deren z-Geraden enthalten bereits die Punkte (β,0,0) und (0,γ,0) aus dem Kreuz. Jede der übrigen q−1−m Ebenen enthält (0,0,d), einen Zusatzpunkt auf der z-Achse, welche (0,0,0) enthält. Alle so gezählten Zusatzpunkte sind verschieden; auch wenn mehrere auf derselben Geraden liegen, erhöht jeder deren Überschuss um eins. Weil alle z-Geraden getroffen werden, ist ihr Gesamtüberschuss mindestens 2m+(q−1−m)=q−1+m. Also m=0. Die dritte Achse ist voll.

Dies benutzt nur (G), die Kardinalität und das Kreuz, nicht (E) oder Gruppeneigenschaften. Der Wechsel vom Kreuz zum Stern ist damit zulässig; rückwärts enthält jeder Stern ein Kreuz. Eine globale Fortsetzbarkeit der lokalen Hülle wird nicht vorausgesetzt und ist für eine Ausschlussaussage auch nicht erforderlich.

### 2.2 (K) als Klauseln

Nach (S) hat eine ausgewählte Achse q Punkte. Wegen (G) tragen die anderen q²−1 Geraden mindestens je einen Punkt. Daher

`|W| = q + (q²−1) + Σ_{l≠Achse} (|W∩l|−1)`.

Alle Summanden sind nichtnegativ. (K) ist also äquivalent dazu, dass jede andere Gerade dieser einen Richtung genau einen Punkt trägt. (G) plus „höchstens einer“ genügt. Die gleiche Folgerung gilt automatisch für die beiden anderen Richtungen; entsprechende zusätzliche Klauseln sind redundant. Für q=6 ist |W|=41.

### 2.3 Normierung

Seien nach einer ersten unabhängigen Umbenennung der Raumwerte der Sternpunkt 0 und die drei Achsen die üblichen Achsen. Schreibe f_i(c)=λ(c e_i). Alle f_i sind Permutationen und f_1(0)=f_2(0)=f_3(0). Wähle die Farbumbenennung ρ=f_1⁻¹ und die Raumumbenennungen π₁=id, π₂=ρ∘f₂, π₃=ρ∘f₃. Dann π_i(0)=0. Definiere W' durch Anwendung der π_i und λ'(π₁(x),π₂(y),π₃(z))=ρ(λ(x,y,z)). Für alle i gilt λ'(c e_i)=c. Die Abbildungen sind bijektiv, transportieren Geraden, Ebenen, Farben, Stern und Kardinalität exakt. Damit bleibt Lateinizität erhalten. Keine gemeinsame Gruppenstruktur oder zusätzliche Symmetrie wird angenommen.

Auch für die Positivkontrolle ohne volle Lateinizität ist die Normierung legitim: Die Achsen liegen in W und besitzen q paarweise verschiedene Farben, also sind die f_i auch dort bijektiv.

## 3. Kodierung (`stern_cnf.py`, Zweig `voll`)

Der Generator nummeriert disjunkt s(p), L(p,a), t(p,a). Er benutzt ausschließlich Booleans. Die Funktion `linien(i)` fügt an Position i den freien Wert in ein Paar fester Werte ein; sie durchläuft damit jede Gerade genau einmal pro Richtung. Python-Index 0 ist die erste Raumrichtung, nicht die wegprojizierte Farbkoordinate.

| Klauselblock | Bedeutung und Urteil |
|---|---|
| `genau_eins([L(p,a) ...])` | Jede Zelle hat genau einen Farbwert. Positive Disjunktion plus alle negativen Paare ist exakt. |
| `[-T,S]`, `[-T,L]`, `[T,-S,-L]` | t ↔ (s ∧ L), in beiden Richtungen; keine Hilfsvariable kann einen Treffer vortäuschen. |
| `genau_eins([L(p,a) for p in line])` für alle Richtungen und a | Jede Farbe genau einmal je Gerade, also beliebiger lateinischer Würfel. Keine Beschränkung auf Gruppen oder lineare Hüllen. |
| `[S(p) for p in line]` | (G) für sämtliche 3q² Geraden. |
| `[T(p,a) for p in plane]` | (E) für sämtliche 3q² Kombinationen aus Ebene und Farbe. |
| `[S(p)]` auf allen drei Achsen | (S). Der Ursprung wird dreifach gesetzt, was logisch redundant ist. |
| `[L(p,c)]` auf allen drei Achsen | Exakt die nach §2.3 zulässige Normierung. |
| `hoechstens_eins([S(p) ...])` in `linien(0)`, `rest != (0,0)` | (K') exakt gemäß §2.2. Die volle Achse ist ausgenommen. |
| `--nur-W` | Ersetzt lediglich die Geraden-Lateinizität durch paarweise verschiedene Farben unter den W-Punkten der Geraden. Die Farben außerhalb W sind beliebig; die dortige One-hot-Bedingung ist ohne Einschränkung erfüllbar. |

**Beide Richtungen:** Jede geometrische Lösung lässt sich normieren, dann setzt man s und L nach W bzw. λ sowie t nach ihrer Konjunktion; jede Klausel ist erfüllt. Jede erfüllende Belegung liefert umgekehrt ein W und eine λ durch die One-hot-Klauseln; die übrigen Klauseln liefern (S),(G),(E),(K) und Lateinizität. Der Graph von λ liefert die lokale Hülle und W die entsprechende 2-Flächen-Überdeckung. Es gibt also genau die normierten Lösungen (mit eindeutig festgelegten t-Variablen), nicht bloß eine Relaxation oder eine Verengung.

Insbesondere keine zu starke Nebenbedingung, keine Abbruchregel ausgelöst. Die Modelle `kern` und die 283 Klassen werden nicht zur Begründung benötigt und wurden hier nicht eigens gegengelesen.

## 4. Kontrollen und Bindung an das Zertifikatsprotokoll

Den aus GitHub gelesenen Generator lokal bytegenau rekonstruiert und anhand des Git-Blob-Hashs geprüft. Der Prüfcode ruft dessen CLI auf; keine neue CNF-Kodierung. Mangels Kissat/Minisat und Python-SAT-Paketen nutze ich die vorhandene Bibliothek `libz3.so.4`, Z3 4.13.3.0, über die C-API mittels Python ctypes. Die DIMACS-Klauseln werden ohne logische Änderungen als Boolesche SMT-LIB-Disjunktionen an `check-sat-using sat` übergeben. Zeitlimit 15 s je Instanz. Alle drei Läufe waren entschieden. Kein DRAT-Zertifikat für diese kleinen eigenen Läufe erzeugt.

| Instanz | Variablen | Klauseln | Urteil |
|---|---:|---:|---|
| q=4 voll | 576 | 2770 | UNSAT |
| q=5 voll | 1375 | 7795 | UNSAT |
| q=5 voll --nur-W | 1375 | 7420 | SAT; alle Klauseln und Definition unabhängig geprüft |
| q=6 voll | 2808 | 18489 | CNF erzeugt; SHA-256 stimmt mit DRAT-Protokoll überein; kein eigener SAT-Lauf |

Die Positivbelegung besitzt 29 W-Punkte, erfüllt alle 75 Geradenbelegungen (je Achse fünf, sonst genau einen), die 75 Ebene-Farbe-Trefferbedingungen, die Normierung und verschiedene Farben der W-Punkte jeder Geraden. Der Prüfer benutzt für die geometrischen Tests allein die aus DIMACS-Kommentaren dekodierten s/L-Werte, nicht die Klauselerzeugungsfunktionen. Zusätzlich wurden alle 7420 Klauseln gegen die vollständige Belegung geprüft. Das ausgegebene W mit Farben genügt als direkt kontrollierbarer Zeuge der Positivkontrolle; es ist keine volle lateinische Fortsetzung.

Besonders: Der SHA-256 der neu erzeugten vollständigen q=6-Datei lautet `cf331eab9b6f04c9b784fb769a5d92164528a0df9adc3a973a5499b373649461`. Das ist genau der Hash in `roh/voll_q6_drat.txt`, nicht bloß eine Übereinstimmung der Klauselzahl. Für diesen Lauf ist keine nachträgliche Anpassung der Kommentarzeile erforderlich. Das Originalprotokoll meldet `s UNSATISFIABLE` und `# drat-trim: s VERIFIED`. Der 1,37-GB-DRAT-Beweis wurde laut Bericht gelöscht; die eigentliche Zertifikatsprüfung bleibt daher eine übernommene, dokumentierte Prüfung. Meine Kontrolle verifiziert die Eingabedatei, nicht die Echtheit des gelöschten Beweises.

## 5. Abnahmetabelle

| Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|
| W-Bild (a),(b), Kardinalität | trägt; Bijektion und alle sechs Flächentypen | C (Handargument) |
| Lemma K, Kreuz ⇒ Stern bei e=q−1 | trägt; keine Gruppenannahme | C (Handargument) |
| §2a, (K') nur in einer Richtung | trägt, exakt äquivalent | C (Handargument) |
| §2b, Normierung | trägt, unabhängige Bijektionen | C (Handargument) |
| CNF `voll` | trägt in beiden Richtungen; keine fehlende oder überstarke Nebenbedingung | gegengelesene Kodierung |
| q=4,5 voll UNSAT | unabhängig reproduziert | Löserkontrolle, ohne eigenes Zertifikat |
| q=5 nur-W SAT | unabhängig reproduziert; Zeuge an Definition geprüft | expliziter überprüfter Zeuge |
| q=6 voll UNSAT | übernommenes DRAT-Prüfprotokoll; CNF-Hash unabhängig bestätigt | Rechnung mit dokumentiert geprüftem DRAT-Zertifikat |
| Nr. 149: Kein Kreuz mit e_K=5 in Ordnung 6 | trägt auf Basis der dokumentierten DRAT-Prüfung | **B nach Auftrag/Abnahme**, kein eigener Statuswechsel |
| q≥7 bzw. robuste Kostenadditivität | nicht Gegenstand, keine Folgerung | offen |

Da ein Kreuz bereits mindestens q−1 kostet, folgt für Ordnung 6 die ganzzahlige Schranke e_K≥6. Keine Aussage über die Kosten 2q−3 oder beliebige q aus diesem Test. Keine neue Mathematik außerhalb der Reduktion.

## 6. Reproduktion, Code und unveränderte Rohausgabe

Die Begleitdateien `stern_cnf.py` (unveränderter Repo-Generator, Git-Blob geprüft) und `check_stern.py` (eigener Prüfcode) im selben Verzeichnis ablegen. Python 3 und libz3.so.4 erforderlich. Ausgeführt wurden die folgenden Aufrufe, die ersten drei parallel:

```sh
python check_stern.py 4 > voll_q4.txt 2>&1
python check_stern.py 5 > voll_q5.txt 2>&1
python check_stern.py 5 --nur-W > nurW_q5.txt 2>&1
python check_stern.py 6 --hash-only > hash_q6.txt 2>&1
```

### Eigener Prüfcode (`check_stern.py`)

```python
#!/usr/bin/env python3
import ctypes as C
import hashlib, re, subprocess, sys
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'stern_cnf.py'
EXPECTED_BLOB = '145b735149f7cfd4ed6b3a5e0f7e924d74e77171'
EXPECTED_Q6 = 'cf331eab9b6f04c9b784fb769a5d92164528a0df9adc3a973a5499b373649461'

def check_source():
    b = SOURCE.read_bytes()
    h = hashlib.sha1(f'blob {len(b)}\0'.encode() + b).hexdigest()
    print('git blob:', h, flush=True)
    assert h == EXPECTED_BLOB

def cnf(q, only_w):
    args = [sys.executable, str(SOURCE), str(q), '--modell', 'voll']
    if only_w: args += ['--nur-W']
    raw = subprocess.check_output(args)
    name = f'{"nurW" if only_w else "voll"}_q{q}.cnf'
    (HERE / name).write_bytes(raw)
    digest = hashlib.sha256(raw).hexdigest()
    mapping = {}; clauses = []
    for line in raw.decode().splitlines():
        x = line.split()
        if line.startswith('c var '): mapping[tuple(x[2:-2])] = int(x[-1])
        elif line.startswith('p cnf '): nv, nc = map(int,x[2:])
        elif not line.startswith('c'): clauses.append([int(k) for k in x[:-1]])
    assert len(clauses) == nc and all(0 < abs(x) <= nv for c in clauses for x in c)
    print(f'{name}: {nv} variables, {nc} clauses, sha256={digest}', flush=True)
    if q == 6 and not only_w:
        print('matches q6 DRAT log:', digest == EXPECTED_Q6, flush=True)
        assert digest == EXPECTED_Q6
    return nv, clauses, mapping

def solve(nv, clauses):
    z = C.CDLL('libz3.so.4')
    def bind(name, result, *args):
        f = getattr(z,name); f.restype = result; f.argtypes = args; return f
    p = C.c_void_p; s = C.c_char_p
    print('Z3:',bind('Z3_get_full_version',s)().decode(),flush=True)
    cfg = bind('Z3_mk_config',p)()
    ctx = bind('Z3_mk_context',p,p)(cfg)
    bind('Z3_del_config',None,p)(cfg)
    evaluate = bind('Z3_eval_smtlib2_string',s,p,s)
    def run(x): return evaluate(ctx,x.encode()).decode()
    def lit(x): return f'v{x}' if x>0 else f'(not v{-x})'
    smt = ['(set-option :timeout 15000)']
    smt += [f'(declare-const v{i} Bool)' for i in range(1,nv+1)]
    smt += ['(assert (or '+ ' '.join(map(lit,c))+'))' for c in clauses]
    smt += ['(check-sat-using sat)']
    result=run('\n'.join(smt)); print(result,end='',flush=True)
    if result.strip() != 'sat': return result.strip(), None
    vals=run('(get-value ('+' '.join(f'v{i}' for i in range(1,nv+1))+'))')
    truth={int(i):v=='true' for i,v in re.findall(r'\(v(\d+) (true|false)\)',vals)}
    assert len(truth)==nv
    assert all(any(truth[abs(x)]==(x>0) for x in c) for c in clauses)
    print('all CNF clauses satisfied:',len(clauses),flush=True)
    return 'sat',truth

def check_definition(q, mapping, truth, only_w):
    P=list(product(range(q),repeat=3)); colors=set(range(q))
    def bit(k,*coords): return truth[mapping[(k,)+tuple(map(str,coords))]]
    W={p for p in P if bit('s',*p)}
    lam={}
    for p in P:
        a=[c for c in colors if bit('lam',*p,c)]
        assert len(a)==1; lam[p]=a[0]
    assert len(W)==q*q+q-1
    print('cardinality:',len(W),flush=True)
    for i in range(3):
        for c in colors:
            p=tuple(c if j==i else 0 for j in range(3))
            assert p in W and lam[p]==c
        other=[j for j in range(3) if j!=i]
        for a,b in product(colors,repeat=2):
            line=[p for p in P if p[other[0]]==a and p[other[1]]==b]
            subset=[p for p in line if p in W]
            assert len(subset)==(q if a==b==0 else 1)
            if only_w: assert len({lam[p] for p in subset})==len(subset)
            else: assert {lam[p] for p in line}==colors
        for c in colors:
            assert {lam[p] for p in W if p[i]==c}==colors
    print('geometry, normalization, line occupancy, color-plane coverage: OK',flush=True)
    print('W with colors (x,y,z,a):',flush=True)
    for p in sorted(W): print(*p,lam[p])

if __name__=='__main__':
    q=int(sys.argv[1]); only_w='--nur-W' in sys.argv
    check_source(); nv,clauses,mapping=cnf(q,only_w)
    if '--hash-only' not in sys.argv:
        result,truth=solve(nv,clauses)
        if truth is not None: check_definition(q,mapping,truth,only_w)

```

### Rohausgabe `voll_q4.txt`

```text
git blob: 145b735149f7cfd4ed6b3a5e0f7e924d74e77171
voll_q4.cnf: 576 variables, 2770 clauses, sha256=5b716f3de2193a6080fcc9f00231176d730140df74baa77d065dd8c11c5a6fe3
Z3: 4.13.3.0
unsat
```

### Rohausgabe `voll_q5.txt`

```text
git blob: 145b735149f7cfd4ed6b3a5e0f7e924d74e77171
voll_q5.cnf: 1375 variables, 7795 clauses, sha256=90702cbff2fc6a38cbbae9638d4eea1b0464b605d5e22d855f409b0cd5fd03aa
Z3: 4.13.3.0
unsat
```

### Rohausgabe `nurW_q5.txt`

```text
git blob: 145b735149f7cfd4ed6b3a5e0f7e924d74e77171
nurW_q5.cnf: 1375 variables, 7420 clauses, sha256=fcae8ff2ed50aef97e0fbad7fc259cca5c93bc024f466d5f4de54dc5cb91456a
Z3: 4.13.3.0
sat
all CNF clauses satisfied: 7420
cardinality: 29
geometry, normalization, line occupancy, color-plane coverage: OK
W with colors (x,y,z,a):
0 0 0 0
0 0 1 1
0 0 2 2
0 0 3 3
0 0 4 4
0 1 0 1
0 2 0 2
0 3 0 3
0 4 0 4
1 0 0 1
1 1 1 0
1 2 3 4
1 3 4 2
1 4 2 3
2 0 0 2
2 1 4 3
2 2 2 1
2 3 1 4
2 4 3 0
3 0 0 3
3 1 2 4
3 2 4 0
3 3 3 1
3 4 1 2
4 0 0 4
4 1 3 2
4 2 1 3
4 3 2 0
4 4 4 1
```

### Rohausgabe `hash_q6.txt`

```text
git blob: 145b735149f7cfd4ed6b3a5e0f7e924d74e77171
voll_q6.cnf: 2808 variables, 18489 clauses, sha256=cf331eab9b6f04c9b784fb769a5d92164528a0df9adc3a973a5499b373649461
matches q6 DRAT log: True
```
