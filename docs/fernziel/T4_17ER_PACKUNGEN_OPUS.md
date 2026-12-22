# t = 4, q = 11: maximale 17er-Packungen (Astras Ansatz 2) · Opus, 22.12.2026

Grundlage: [Zwei Erzeuger (Astra)](T4_ZWEI_ERZEUGER_ASTRA.md) §§1–3,
[Strategie Astra](astra-strategie-nl-mds-ideen.md) §2, [SAT mit Budget (Opus)](T4_SAT_OPUS.md).
Code: [`scripts/fernziel/t4_17er_packungen/`](../../scripts/fernziel/t4_17er_packungen/) mit
[`run_all.sh`](../../scripts/fernziel/t4_17er_packungen/run_all.sh),
[`output.txt`](../../scripts/fernziel/t4_17er_packungen/output.txt),
[`SHA256SUMS`](../../scripts/fernziel/t4_17er_packungen/SHA256SUMS).

Belegart: **B** Handbeweis, **B-r(n)** Rechnung mit n unabhängigen Programmen
(B-r ohne Zahl: ein Programm), **C** Einschätzung. „Knuth“ heißt Schätzung der
Baumgröße durch Zufallspfade (Mittel von ∏ Verzweigungszahlen); das ist ein
Messwert, kein Befund.

## Teil 1 · Ergebnis

**Der allgemeine Fall q = 11 bleibt offen.** Schritt 1 ist erledigt. Schritt 2
löst die Abbruchregel aus, um rund acht Größenordnungen. Der Engpass ist die
**Zahl der Einzelfärbungen**, nicht die Partnersuche.

1. **17er-Packungen (B-r(2)).** Es gibt genau **zwei** Isomorphietypen einer
   17er-Packung auf 11 Punkten: Typ A mit $|\mathrm{Aut}| = 4$ und Typ B mit
   $|\mathrm{Aut}| = 8$. Bei festem Restzyklus $0\text{–}1\text{–}2\text{–}3$
   gibt es 15 120 Zerlegungen, insgesamt 14 968 800 beschriftete Packungen.
   Unterscheidung (B-r): Die Tripel durch die beiden Diagonalen des
   Restzyklus haben bei Typ B **denselben** dritten Punkt, bei Typ A
   verschiedene.
2. **Schritt 2: Abbruch (B-r, Messung).**
   * Zu jedem Typvertreter $C_1$ gibt es etwa 2,18 Mio. verträgliche
     zweite 17er-Klassen $C_2$. Bis auf $\mathrm{Aut}(C_1)$ sind das
     **817 692 Fälle**.
   * Die Ergänzung eines Falls kostet nach Knuth etwa $2\cdot10^{19}$ Knoten
     (Elementsuche) bzw. $4$–$9\cdot10^{14}$ Knoten (Klassensuche, rund
     $1{,}4\cdot10^5$ Knoten/s).
   * Zusammen ergibt das etwa $10^{12}$ Thread-Stunden, gegenüber der Schwelle
     von $10^4$.
   * Drei andere Reihenfolgen und eine SAT-Kontrolle senken das nicht
     (Teil 3). Die Kopplung zweier einzelner 17er-Klassen beider Seiten
     ist schwach: 62,5 % aller Paare sind verträglich.
3. **Wo es hängt (B-r).**
   * In der Klassensuche sterben die Zufallspfade erst in Tiefe 4, also nach
     sechs Klassen. Die ersten Ebenen verzweigen etwa
     $10^{5{,}9} \cdot 10^{4{,}5} \cdot 10^{2{,}9}$-fach.
   * Einzelfärbungen sind zahlreich und fast immer asymmetrisch. Aus Paaren
     von 17er-Klassen bekannter $C_5$-Färbungen entstehen mit festen
     Knotenlimits **1 389 + 197 paarweise nicht isomorphe Färbungen mit
     $|\mathrm{Aut}| = 1$**. Alle drei Häufigkeiten kommen vor:
     (5,5,0), (6,3,1) und (7,1,2).
   * Bisher waren bei 11 nur die 550 Typen mit $C_5$-Symmetrie bekannt.
4. **Stichprobe zu Schritt 3 (B-r).** Keine der 1 586 asymmetrischen
   Färbungen hat einen Partner $c_Q$ (17 468 Tests aus Färbung und
   Ankerlage, darunter zwei Färbungen aus Astras Liste; 0 Partner).
   Geprüft wurde in allen 11 Lagen des zweiten Ankers mit Astras
   `partner.cpp`, ohne Symmetrie der Gegenseite. Das ist eine Stichprobe,
   kein Ausschluss.
5. **Kalibrierung (B-r).** Dieselbe Pipeline gibt bei q = 7 genau 3 360
   Einzelfärbungen (zwei Typen, je $|\mathrm{Aut}| = 3$) ohne Partner, bei q = 5
   keine. Das stimmt mit Astra (`small.py`) und #644 überein.
6. **Vorschlag (C, Teil 5).** Die Kopplung muss greifen, **bevor** $c_P$
   fertig ist, und zwar mit mehreren Farben zugleich.
   * Mit vier fixierten 17er-Klassen ist die Ergänzung in etwa 1 s
     vollständig, der Partnertest kostet 0,05 s je Lage.
   * Die Zahl der Viererfälle (~$2\cdot10^{15}$ je $C_1$) lässt sich nur
     durch eine neue Aussage über die gegenseitige Lage der 17er-Klassen
     senken. Alternativ hilft eine Zellprüfung, die schon nach drei bis
     vier Farben greift.

**Budget.** Erstläufe etwa 8 Thread-h: Messungen etwa 2, SAT etwa 2,5,
Stichprobe etwa 3, Kontrollen und Fehlversuche etwa 0,5. Reproduktion
`run_all.sh exact` etwa 0,6 Thread-h. Kein Einzellauf dauerte über 1 h.

## Teil 2 · Schritt 1: Typen der 17er-Packungen

**Lemma 1 (B).** Jede Isomorphie zweier 17er-Packungen bildet den Rest auf den
Rest ab, denn der Rest ist das Komplement der Tripelkanten. Nach Astra §1 ist
er ein Viererzyklus. Die Isomorphietypen sind daher die Bahnen von
$G = \mathrm{Stab}_{S_{11}}(C_4) \cong D_4 \times S_7$ ($|G| = 40\,320$) auf den
Dreieckszerlegungen von $K_{11} - C_4(0123)$. Die Automorphismengruppe einer
Packung ist ihr Stabilisator in $G$.

**Rechnung.**

* `packings.cpp` zerlegt jeweils die offene Kante mit den wenigsten
  Möglichkeiten in alle passenden Dreiecke. Das ist vollständig und ergibt
  **15 120** Zerlegungen in 0,04 s. SHA-256 der Liste: `a5a18091…5d7c`.
* **Weg A**, `canon_nauty.cpp`: Kanonisierung des Inzidenzgraphen
  (Punkte | Tripel) mit nauty 2.8.8. Ergebnis: **2 Typen**, $|\mathrm{Aut}| = 4$
  (10 080 Zeilen) und $|\mathrm{Aut}| = 8$ (5 040 Zeilen).
* **Weg B**, `burnside.cpp`, ohne nauty: Alle 40 320 Elemente von $G$ werden
  auf alle Zerlegungen angewandt. Dass jedes Bild wieder in der Liste liegt,
  wird geprüft. Burnside gibt $(1/|G|)\sum_g \mathrm{Fix}(g) = 2$ mit Rest 0.
  Union-Find liefert zwei Bahnen der Größen 10 080 und 5 040 mit
  Stabilisatorordnung 4 bzw. 8, Probe $|\text{Bahn}|\cdot|\text{Stab}| = |G|$.
* **Masse:** $15\,120 \cdot 990 / 11! = 3/8 = 1/4 + 1/8$. Dabei ist 990 die
  Zahl der Viererzyklen in $K_{11}$.
* **Diagonalenregel** (`diagonal.py`): 5 040 Zerlegungen haben gleiche, 10 080
  verschiedene dritte Punkte. Die Regel ist unter $G$ invariant, weil $D_4$ das
  Diagonalenpaar $\{02, 13\}$ erhält. Sie ist also auf Bahnen konstant und
  trennt deshalb genau die beiden Typen.

Vertreter (Punkte hexadezimal, a = 10, Rest $0\text{–}1\text{–}2\text{–}3\text{–}0$):

| Typ | $\|\mathrm{Aut}\|$ | Tripel | Punktbahnen unter Aut |
|---|---:|---|---|
| A | 4 | 024 056 078 09a 138 149 15a 167 257 269 28a 345 36a 379 468 47a 589 | {0,1,2,3} {4,8} {5,7,9,a} {6} |
| B | 8 | 024 056 078 09a 134 15a 167 189 257 269 28a 358 36a 379 459 468 47a | {0,1,2,3} {4} {5,7,9,a} {6,8} |

Literaturabgleich: nicht gemacht. Die Zahl der Typen maximaler Packungen der
Ordnung 11 ist vermutlich bekannt (Packungen mit Viererzyklus als Rest);
ein Abgleich gehört vor jede Verwendung nach außen.

## Teil 3 · Schritt 2: Messung und Abbruch

### 3.1 Fallzerlegung (B) und Fallzahl (B-r)

**Lemma 2 (B, Vollständigkeit).** Sei $c$ eine Einzelfärbung. Sie hat
mindestens fünf 17er-Klassen (Astra §1). Wähle eine davon als $C_1$, vom Typ
$T$, und $\pi \in S_{11}$ mit $\pi(C_1) = \mathrm{rep}(T)$.

* Für jede zweite 17er-Klasse $C_2$ ist $\pi(C_2)$ mit $\mathrm{rep}(T)$
  verträglich: Die Tripel sind disjunkt, und die Reste sind kantendisjunkt,
  weil jedes Paar genau eine Farbe hat.
* Ein $\alpha \in \mathrm{Aut}(\mathrm{rep}(T))$ führt $\pi(C_2)$ in den
  Bahnvertreter über.
* Die übrigen acht Farben werden über die freien Objekte am Paar 01 benannt.

Also erscheint jede Einzelfärbung bis auf Isomorphie in einem der Fälle.
Symmetrie der fertigen Färbung wird nirgends angenommen; die Symmetrie von
$C_1$ dient nur zur Wahl der Vertreter.

| $C_1$ | verträgliche $C_2$ | Fälle bis auf $\mathrm{Aut}(C_1)$ |
|---|---:|---:|
| Typ A | 2 181 416 | 545 354 |
| Typ B | 2 178 704 | 272 338 |
| zusammen | | **817 692** |

`count_c2.cpp` zählt die verträglichen $C_2$, `pair_cases.cpp` die Fälle per
Burnside über das explizit berechnete $\mathrm{Aut}(C_1)$ (Rest 0).

### 3.2 Ergänzung eines Falls (Knuth)

Beide Löser verwenden dieselbe Modelldefinition (Astra §1): Paargleichung je
(Paar, Farbe) und Restgrad ≤ 2; die Parität folgt.

* **Elementsuche** (`complete.hpp`, `knuth2.cpp`): Sie verzweigt auf das
  Objekt oder die Stelle (Paar, Farbe) mit den wenigsten Optionen. Gemessen
  je Typ an 5 zufälligen Fällen mit je 2 000 Pfaden.
* **Klassensuche** (`xcover.cpp`, Prinzip wie Astras `partner.cpp`):
  * Sie erzeugt alle möglichen Restklassen aus dem Vorrat. Das sind etwa
    **8,6 Mio.** je Fall: 262 837 / 3 125 561 / 5 216 154 mit 17 / 16 / 15
    Tripeln (`count_classes.cpp`), erzeugt in 10–20 s.
  * Danach folgt eine exakte Überdeckung der übrigen 178 Objekte durch acht
    Klassen. Verzweigt wird am Objekt mit den wenigsten Klassen.
  * Gemessen je Typ an 4 Fällen mit je 40 Pfaden.

| Messung | Knuth je Fall | Einzelwerte | Durchsatz |
|---|---:|---|---:|
| Elementsuche, Typ A | $2{,}7\cdot10^{19}$ | $8\cdot10^{18}$ – $6\cdot10^{19}$ | 1,1–1,6 Mio. Knoten/s |
| Elementsuche, Typ B | $2{,}6\cdot10^{19}$ | $1{,}6\cdot10^{19}$ – $4{,}2\cdot10^{19}$ | 1,2–1,5 Mio. Knoten/s |
| Klassensuche, Typ A | $6{,}4\cdot10^{14}$ | $4{,}5$ – $7{,}5\cdot10^{14}$ | $1{,}2$–$1{,}6\cdot10^5$ Knoten/s |
| Klassensuche, Typ B | $5{,}9\cdot10^{14}$ | $4{,}1$ – $8{,}9\cdot10^{14}$ | ebenso |

Den Durchsatz der Klassensuche geben die Läufe mit festem Knotenlimit:
$2\cdot10^7$ Knoten in 124–162 s.

**Tiefenprofil der Klassensuche** (mittleres $\log_{10}$ der Verzweigung je
Tiefe, 320 Pfade):

| Tiefe | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $\log_{10}$ Verzweigung | 5,9 | 4,5 | 2,9 | 0,9–1,0 | – |
| Pfade gestorben | 0 | 0 | 0 | 0–3 von 40 | 37–40 von 40 |

**Abbruchrechnung.** $817\,692 \cdot 6\cdot10^{14} \approx 5\cdot10^{20}$ Knoten.
Bei $1{,}4\cdot10^5$ Knoten/s sind das rund $10^{12}$ Thread-Stunden; die
Elementsuche liegt noch höher. Die Schwelle von $10^4$ Thread-h ist um etwa
acht Größenordnungen überschritten. **Die Abbruchregel greift. Schritt 3 lief
nur als Stichprobe (Teil 4).**

### 3.3 Gegenproben zur Messung (B-r)

* **Positivkontrolle der Elementsuche** (`poscheck.cpp`). Aus drei
  $C_5$-Färbungen werden die ersten $m$ 17er-Klassen fixiert.
  * Mit $m = 5$ findet der Löser die bekannte Färbung nach 52 388–90 309
    Knoten wieder (3/3).
  * Mit $m = 4$ gelingt das innerhalb von $2\cdot10^7$ Knoten nicht (0/3).
  * Die Elementsuche ist also korrekt, aber schwach.
* **Positivkontrolle der Klassensuche** (`xcover.cpp`, die erste
  $C_5$-Färbung, Knotenlimit $2\cdot10^7$).
  * Mit $m = 4$ ist die Suche vollständig: 225 026 Knoten in 1,2 s,
    3 Ergänzungen.
  * Mit $m = 3$ gibt es 160 Ergänzungen, mit $m = 2$ deren 36, jeweils bis
    zum Limit.
  * Zusammen sind das **199 Typen**: 197 mit $|\mathrm{Aut}| = 1$, verteilt
    auf (7,1,2): 20, (6,3,1): 119 und (5,5,0): 58, dazu 2 mit
    $|\mathrm{Aut}| = 5$. Diese beiden liegen in Astras Liste: Zusammen mit
    den 550 $C_5$-Typen ergeben sich 747 Typen.
  * Ein Erstlauf mit $m = 2$ und 600 s ergab 143 asymmetrische Typen.
* **SAT** (`one_sat.py`: CaDiCaL 1.9.5 über python-sat, Modell wie Astras
  `general.py`, eine Seite). Kein Lauf endete mit einem Ergebnis:

  | Vorgabe | Konfliktbudget | Ergebnis | Zeit |
  |---|---:|---|---:|
  | nur Farbnamen am Paar 01 | $2\cdot10^6$ | UNKNOWN | 181 s |
  | 5 zufällige $(C_1, C_2)$ | je $2\cdot10^5$ | 5 × UNKNOWN | je 11–13 s |
  | bekannte Färbung, $m = 2, 3, 4$ Klassen fest | je $3\cdot10^6$ | 3 × UNKNOWN | 331–428 s |

  CDCL findet hier also nicht einmal eine Ergänzung, die die Klassensuche in
  1,2 s vollständig aufzählt. Diese Kodierung ist kein Ausweg.
* **Reihenfolge „alle 17er-Klassen zuerst“** (`clique_est.cpp`, 20 Pfade je
  Typ). Je $C_1$ gibt es etwa $2{,}4\cdot10^{15}$ Mengen $\{C_2, C_3, C_4\}$
  und $1{,}0\cdot10^{18}$ Mengen $\{C_2, \ldots, C_5\}$ paarweise verträglicher
  17er-Packungen. Einheitspropagation der Einzelfärbung streicht in der
  Stichprobe von 200 Kandidaten je Stufe keine.
* **Gemeinsame Suche $(c_P, c_Q)$ mit Zellbedingung**, nur $C_1$ fixiert
  (`joint.hpp`, `knuth_joint.cpp`, je Bahn der Lage von $Q$).
  * Knuth ergibt $4{,}6\cdot10^{24}$ bis $5{,}3\cdot10^{25}$ Knoten.
  * Für eine feste $C_5$-Färbung findet dieser Elementlöser in
    $5\cdot10^7$ Knoten (104 s) keinen Abschluss. `partner.cpp` schließt
    dieselbe Färbung in allen 11 Lagen in 0,6 s aus.
  * Für Schritt 3 ist deshalb `partner.cpp` das Werkzeug.
* **Kopplung auf 17er-Ebene** (`cell17.cpp`). Geprüft werden Paare aus einer
  17er-Klasse von $c_P$ (Typvertreter, $Q$ in jeder Bahn) und einer
  beliebigen beschrifteten 17er-Packung von $c_Q$. Verträglich heißt: Die
  gemeinsamen Blöcke in $U$ sind punktfremd. Das gilt für 62,46–62,60 % der
  Paare, bei beiden Typen und allen vier Lagen.

## Teil 4 · Stichprobe zu Schritt 3 (B-r)

`sample.py` arbeitet in drei Runden zu je 40 Ergänzungsläufen von `xcover`.
Jeder Lauf hat das Knotenlimit $3\cdot10^6$ und eine zufällige
Verzweigungsreihenfolge (Seed 2026).

* Runde 0 startet von $C_5$-Vertretern.
* Jede weitere Runde startet von den Funden der vorigen, jeweils mit einem
  zufälligen anderen 17er-Paar.

Die Funde werden kanonisiert (`canon_col.cpp`, nauty auf Punkte × Farben).
Der Partnertest läuft mit Astras `partner.cpp` in allen 11 Lagen des zweiten
Ankers (`to_astra.py` vertauscht die Lage mit Punkt 10).

| Quelle | Färbungen | Typen | $\|\mathrm{Aut}\|$ | (5,5,0) / (6,3,1) / (7,1,2) | Tests (Färbung × Lage) | Partner |
|---|---:|---:|---|---|---:|---:|
| Astras $C_5$-Liste | 22 000 | 550 | 5 | 550 / 0 / 0 | (Astra) | 0 |
| bekannte Färbung, $m = 4, 3, 2$ | 199 | 199 | 1 (197×), 5 (2×) | 60 / 119 / 20 | 2 189 | **0** |
| `sample.py`, 3 Runden | 1 389 | 1 389 | 1 | 602 / 707 / 80 | 15 279 | **0** |

Die 199 und die 1 389 Typen überschneiden sich nicht; zusammen sind es
1 588 Typen (`canon_col` auf die Vereinigung, Erstlauf). Die 1 389 Vertreter
liegen als
[`stichprobe_faerbungen.txt.gz`](../../scripts/fernziel/t4_17er_packungen/stichprobe_faerbungen.txt.gz)
bei (220 Objektfarben je Zeile, unkomprimiert SHA-256 `b1dce5a3…0c94`).

**Lesart (C).** Die Einzelfärbungen bilden einen großen, fast nur
asymmetrischen Raum; seine Aufzählung ist mit den gemessenen Bäumen
ausgeschlossen. Bei vollständig bekanntem $c_P$ ist die Partnerbedingung
dagegen sehr scharf: Keine der rund 2 100 getesteten Färbungen, symmetrisch
oder nicht, hat einen Partner. Ein Beweis oder eine vollständige Rechnung
muss die Kopplung deshalb einsetzen, solange $c_P$ erst zu einem Teil
feststeht. Mit zwei Klassen und paarweise ist sie dafür zu schwach (62,5 %).
Das Tiefenprofil zeigt, an welcher Stelle sie greifen müsste: zwischen der
dritten und der sechsten Klasse.

## Teil 5 · Vorschläge für zusätzliche Einschränkungen (C)

1. **Zellbits aus mehreren Farben, früh angewandt.**
   * Fixiere auf Seite P vier 17er-Klassen; dann sind 68 der 165 Tripel und
     16 der 55 Paare gefärbt.
   * Erzeuge die 17er-Klassen der Gegenseite wie in `partner.cpp`, mit
     Zellbits nur für diese vier Farben.
   * Zu messen ist der verbleibende Anteil. Bei einer vollen Färbung bleibt
     nach Astra fast nichts.
   * Liegt der Anteil schon bei vier Farben unter etwa $10^{-3}$, wird eine
     gemeinsame Suche „17er-Klassen zuerst“ auf beiden Seiten denkbar. Der
     Wert ist unbekannt.
2. **Lage der 17er-Reste zueinander.**
   * Die fünf bis sieben Restzyklen einer Färbung sind kantendisjunkt.
   * Eine Handaussage über ihre Lage, etwa über Diagonalen, Typ A/B und die
     Punkte mit Restgrad 2, würde die rund $2\cdot10^{15}$ Viererfälle je
     $C_1$ direkt beschneiden.
   * Die 1 586 asymmetrischen Färbungen dieser Lieferung sind Material für
     eine solche Mustersuche. Diese Auswertung wurde hier nicht gemacht.
3. **Dritter Erzeuger erst nach 1. oder 2.** Die Bedingung für disjunkte
   Nullstellen (Astra Teil 2 §2) braucht fertige Seiten. Sie hilft erst, wenn
   Paare $(c_P, c_Q)$ überleben; bisher überlebt keines.
4. **Nicht empfohlen** ist mehr Budget für die Elementsuche oder für SAT auf
   dieser Kodierung, aus zwei Gründen:
   * SAT fand keine Ergänzung, die die Klassensuche in 1,2 s vollständig
     liefert.
   * Die Elementsuche ist um fünf Größenordnungen schwächer als die
     Klassensuche.

## Teil 6 · Kalibrierung q = 5, 7 (B-r, `calib.cpp`)

**Größenform (B).**

* Bei q = 7 hat jede Färbung eine Klasse mit 6 Tripeln und einem Dreieck als
  Rest. Für die Häufigkeiten $(a,b,c)$ der Größen 7, 6, 5 gilt $c = a+1$ und
  $b = 5-2a \ge 1$.
* Bei q = 5 ist jede Klasse vom Typ „2 Tripel + $C_4$“.

**Ablauf wie bei 11:**

1. Startklassen typisieren, mit nauty und mit Union-Find unter $S_q$.
2. $C_1$ als Typvertreter fixieren, $C_2$ als beliebige verträgliche Klasse
   bis auf $\mathrm{Aut}(C_1)$, dann vollständig ergänzen (`complete.hpp`).
3. Kanonisieren und die Masse $\sum q!/|\mathrm{Aut}|$ bilden.
4. Partnersuche mit `joint.hpp` in allen $q$ Ankerlagen, mit und ohne
   Zellbedingung.

| q | Klassen (nach Tripelzahl) | Starttypen | Fälle $C_2$ | Färbungen: Typen ($\|\mathrm{Aut}\|$) | beschriftet | Partner | ohne Zellbedingung |
|---|---|---|---:|---|---:|---:|---:|
| 5 | 15 (2:15) | 1 ($\|\mathrm{Aut}\| = 8$) | 0 | 0 | 0 | 0 | 0 |
| 7 | 660 (5:420, 6:210, 7:30) | 1 ($\|\mathrm{Aut}\| = 24$) | 10 | 2 (3, 3) | **3 360** | **0** | 47 040 = 2·7·3 360 |

Astra kam mit `small.py` auf 0 und 3 360 Färbungen ohne verträgliches Paar;
#644 meldete UNSAT bei 5 und 7. Beides wird reproduziert. Bei q = 11 dient
außerdem Astras $C_5$-Liste als Kontrolle: SHA-256 `403f0ae4…` und 550 Typen
wie bei Astra. Damit sind Kanonisierung und Formatwandlung geprüft.

## Teil 7 · Dateien und Reproduktion

| Datei | Zweck |
|---|---|
| `common.hpp`, `lib17.hpp` | Punkte, Kanten, Tripel; alle 17er-Packungen, $\mathrm{Aut}$, Punktbahnen |
| `packings.cpp`, `canon_nauty.cpp`, `burnside.cpp`, `diagonal.py` | Schritt 1 (Wege A, B, Diagonalenregel) |
| `complete.hpp`, `knuth2.cpp`, `poscheck.cpp`, `dump_pair.cpp` | Elementsuche, Knuth, Positivkontrolle |
| `xcover.cpp`, `count_classes.cpp` | Klassensuche (Knuth, Zeit- oder Knotenlimit), Klassenzahlen |
| `count_c2.cpp`, `pair_cases.cpp`, `clique_est.cpp` | Fallzahlen |
| `joint.hpp`, `knuth_joint.cpp`, `partner_joint.cpp`, `cell17.cpp` | gemeinsame Suche, Zellbedingung |
| `calib.cpp` | Kalibrierung q = 5, 7 |
| `canon_col.cpp`, `convert_five.py`, `to_astra.py`, `sample.py` | Kanonisierung, Formate, Stichprobe |
| `one_sat.py` | SAT-Messung einer Seite |
| `stichprobe_faerbungen.txt.gz` | 1 389 asymmetrische Einzelfärbungen (Vertreter) |

```sh
cd scripts/fernziel/t4_17er_packungen
sha256sum -c SHA256SUMS
./run_all.sh exact     # ~35 min, 1 Thread; nauty aus PyPI-Quellpaket
./run_all.sh sample    # ~70 min, 2 Threads
python3 -m pip install python-sat && ./run_all.sh sat   # ~25 min
```

* **Umgebung:** Linux x86-64, GCC 13.3, Python 3.13, Intel Xeon @ 2,1 GHz
  (4 Threads). nauty 2.8.8 stammt aus `pynauty-2.8.8.1.tar.gz`
  (SHA-256 `454d3b0e…83f2`, in `run_all.sh` geprüft).
* **Zufall:** Alle Zufallsstarts haben feste Seeds.
* **Was schwankt:** Zählungen und Läufe mit Knotenlimit sind deterministisch.
  Knuth-Werte hängen nur vom Seed ab, Durchsätze und Zeiten vom Rechner.
* **Astras Programme:** `five.cpp` und `partner.cpp` werden unverändert aus
  `../t4_zwei_erzeuger/` übersetzt.
* **Herkunft von `output.txt`:** Der Teil `exact` stammt aus einem
  vollständigen Lauf von `run_all.sh exact`. Die Teile `sample` und `sat`
  stammen aus den Erstläufen mit denselben Programmen, Parametern und Seeds.
  Sie sind als solche gekennzeichnet.
