# t = 4: SAT mit echtem Budget (Opus, 21.12.2026)

Grundlage: [Zwei Erzeuger (Astra)](T4_ZWEI_ERZEUGER_ASTRA.md), [Gemini-Gegenlese zu #625](GEMINI_GEGENLESE_625_2026-12-21.md), Nachtrag 167 in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md#nachtrag-167--t--4-zwei-erzeuger-c₅-ausschluss-skelett-astra-pr-625-gemini-material-und-literaturwache-21122026).
Code: [`scripts/fernziel/t4_sat/`](../../scripts/fernziel/t4_sat/) mit
[`run_all.sh`](../../scripts/fernziel/t4_sat/run_all.sh),
[`output.txt`](../../scripts/fernziel/t4_sat/output.txt),
[`SHA256SUMS`](../../scripts/fernziel/t4_sat/SHA256SUMS).

## Teil 1 · Ergebnis

**Kurz (Rechnung).** Kein Lauf hat eine Lösung gefunden, bei keinem `q` und keinem Modell.

* **Negativkontrollen `q = 4, 5, 7, 8`:** beide Modelle UNSAT, alle Fälle, LRAT von `cake_lsr` geprüft, DRAT zusätzlich von `drat-trim`.
* **Kalibrierung `q = 9` (4 h je Fall, `--sym 4`): nicht entschieden.**
  Zwei Erzeuger: 4 von 7 Fällen UNSAT mit geprüftem Zertifikat (die Fälle mit 2-Kreis außerhalb von `∗`, siehe Lemma in 3.2); Fälle 0, 3, 6 Budget erschöpft.
  Skelett: Fall 2 `(9;–)` UNSAT mit geprüftem Zertifikat (18,9 Mio. Konflikte, 2,2 h); Fälle 0, 1 Budget erschöpft.
  Damit ist die Kalibrierung bei 9 **nicht bestanden**, aber auch nicht gescheitert: kein SAT, also kein Hinweis auf eine fehlende Bedingung. Das Budget reicht nicht.
* **`q = 11`: nur Teilläufe.** Zwei Erzeuger: 7 von 12 Fällen UNSAT mit geprüftem Zertifikat (2-Kreis-Fälle); Fall 0 (1,6 h) und Fall 11 (4 h) Budget erschöpft; Fälle 2, 5, 8 nicht gestartet. Skelett: Fall 4 (1,7 h) Budget erschöpft; Fälle 0–3 nicht gestartet. Die vollen 8-h-Läufe stehen als kopierbare Teilaufträge in Teil 5.

Zusammenfassung je Modell und `q` (Einzelfälle in Teil 5):

| Modell | q | Fälle | Ergebnis | Konflikte (Summe) | CPU-Zeit | Zertifikat |
|---|---:|---:|---|---:|---:|---|
| `two` | 4 | 1 | UNSAT | 1 | 0,00 s | LRAT + DRAT, geprüft |
| `two` | 5 | 2 | UNSAT | 2 | 0,00 s | LRAT + DRAT, geprüft |
| `two` | 7 | 4 | UNSAT | 3 258 | 0,14 s | LRAT + DRAT, geprüft |
| `two` | 8 | 1 | UNSAT | 748 875 | 90 s | LRAT + DRAT, geprüft; Datei > 50 MiB (Befehl + SHA) |
| `two` | 9 | 7 | 4 UNSAT, 3 Budget erschöpft (Fälle 0, 3, 6) | 98 443 604 | 11,1 h | 4 × LRAT geprüft |
| `two` | 11 | 12 | 7 UNSAT, 2 Budget erschöpft (Fälle 0, 11), 3 nicht gestartet (2, 5, 8) | 56 247 100 | 5,3 h | 7 × LRAT geprüft |
| `skel` | 4 | 1 | UNSAT | 1 | 0,00 s | LRAT + DRAT, geprüft |
| `skel` | 5 | 1 | UNSAT | 1 | 0,00 s | LRAT + DRAT, geprüft |
| `skel` | 7 | 2 | UNSAT | 3 050 | 0,22 s | LRAT + DRAT, geprüft |
| `skel` | 8 | 1 | UNSAT | 1 021 302 | 230 s | LRAT + DRAT, geprüft; Datei > 50 MiB (Befehl + SHA) |
| `skel` | 9 | 3 | 1 UNSAT (Fall 2), 2 Budget erschöpft (Fälle 0, 1) | 77 396 238 | 9,7 h | 1 × LRAT geprüft; Datei > 50 MiB (Befehl + SHA) |
| `skel` | 11 | 5 | 1 Budget erschöpft (Fall 4), 4 nicht gestartet | 21 662 979 | 1,5 h | — |
| `one` | 4 | 1 | UNSAT | 1 | 0,00 s | LRAT geprüft |
| `one` | 5 | 1 | UNSAT | 3 | 0,00 s | LRAT geprüft |

**Belegart.** UNSAT-Einträge: Rechnung mit LRAT-Zertifikat, geprüft vom
verifizierten Prüfer `cake_lsr` (CakeML), bei `q ≤ 8` zusätzlich DRAT mit
`drat-trim`. Die Symmetriebrechung und die zugefügten Folgerungsklauseln
beruhen auf den Handbeweisen in Abschnitt 3 (C) und auf den Rechenkontrollen
in Abschnitt 4 (Rechnung). „Budget erschöpft“ ist **kein Befund**.

## Teil 2 · Kodierungen

Gemeinsam: `encode.py MODELL q --sym S --case K` schreibt DIMACS; die
Variablennummern sind deterministisch, `controls.py` baut sie zum Dekodieren nach.
Kardinalitäten: paarweise bis 6 Literale, sonst sequentieller Zähler (Sinz).

### (a) Zwei-Erzeuger-Modell (`two`)

Je Seite `P`, `Q` eine Färbung `c` der Paare und Tripel von `q` Punkten
(`0 … q−2` = `U`, `q−1` = der andere Anker) mit Farben `0 … q−2`, eine
Variable je (Seite, Block, Farbe), wie Astras `general.py`:

1. genau eine Farbe je Block;
2. Paargleichung: je Paar `e` und Farbe `X` genau ein Block aus `{e} ∪ {e+z}` mit Farbe `X`;
3. Restgrad je Punkt `A` und Farbe `X`: ungerades `q` **genau 0 oder 2**
   (Astra kodierte nur `≤ 2`; neu ist die Klausel „nicht genau 1“, die die
   Parität direkt für die Einheitspropagation sichtbar macht), gerades `q` genau 1;
4. Zellbedingung: zwei Blöcke in `U` mit genau einem gemeinsamen Punkt
   haben nicht zugleich gleiche `P`- und gleiche `Q`-Farbe (je Paar zwei
   Hilfsbits „gleich auf `P`“, „gleich auf `Q`“ und die Klausel `¬e₀ ∨ ¬e₁`).

Astras Rekonstruktion (§2 seines Berichts) zeigt, dass Ränder, Einzelpunkte
und leere Kreise keine weiteren Variablen brauchen. Die Produktkodierung
der Zellen (`--cellenc`) ist eingebaut, brachte bei `q = 7` nichts Messbares
und wird nicht verwendet.

### (b) Skelett über alle Erzeuger (`skel`)

Für jede 2- oder 3-Menge `S` der `q+1` Koordinaten ein Wort `w_S` mit
Nullstellen genau `S`, Werte sonst `1 … q−1` (one-hot). Je zwei Wörter
stimmen in höchstens `2 − |S∩T|` Stellen außerhalb `S∪T` überein
(Übereinstimmungsbits, Kardinalität `≤ 1` bzw. `≤ 2`, bei `|S∩T| = 2`
direkt verboten). Das umfasst die Bedingung für disjunkte Nullstellen.

Folgerungsklauseln (`--implied 1`, Begründung in 3.1):

* Permutation (ALO): Die `q−1` Wörter über einem Paar `e` nehmen an jeder
  Stelle `x ∉ e` jeden Wert an.
* Restgrad je Stelle `x`, Punkt `A`, Wert `c`: ungerades `q` genau 0 oder 2, gerades genau 1.
* Ungerades `q`: zwei Paarwörter mit gemeinsamer Null stimmen **genau**
  einmal zusätzlich überein (volle Definition des Übereinstimmungsbits und
  eine ALO-Klausel über die Stellen).

### Teilmodelle für Kontrollen

* `one`: eine Seite von (a), Astras Ein-Erzeuger-Modell.
* `pairs`: nur die Paarwörter `x_e` von (b), ohne `x_T`; Bedingung für
  disjunkte Paare nur mit `--disjoint 1`; Restgrad und „genau einmal“ an.

### Solver und Zertifikate

CaDiCaL 2.1.3 (`rel-2.1.3`, `f13d744`) mit binärem LRAT (`--lrat=1`).
`solve_cert.sh` leitet den Beweis live durch eine benannte Pipe in
`cake_lsr` (cake_lpr `2f20b14`, verifizierter Prüfer) und gleichzeitig in
`sha256sum` und `xz`. Komprimierte Beweise über 50 MiB werden verworfen;
dann stehen Erzeugungsbefehl, SHA-256 der CNF und SHA-256 des
unkomprimierten LRAT-Stroms in `results/` (CaDiCaL ist bei gleichem Build
deterministisch). Zweiter Prüfweg bei `q ≤ 8`: DRAT aus CaDiCaL, geprüft
mit `drat-trim` (`2e3b2dc`). Kissat 4.0.5 nur für Zeitvergleiche (ohne LRAT).

## Teil 3 · Symmetriebrechung und Folgerungsklauseln (Handbeweise, C)

Die Gruppe ist `S_{q+1}` auf den Koordinaten (Skelett) bzw. `S_{q−2}` auf
`U` (zwei Erzeuger) mal Symbolpermutationen je Spalte mit Fixpunkt 0 bzw.
Farbpermutationen je Seite. Keine Aussage nimmt an, dass eine Lösung selbst
symmetrisch ist. Jede Stufe sagt: **Jede Lösung hat ein Bild unter der
Gruppe, das die Zusatzklauseln erfüllt.** Erfüllbarkeit des Modells
impliziert also Erfüllbarkeit mindestens eines Falls.

### 3.1 Folgerungen im Skelett

Fixiere Stelle `P`, Punkt `A ≠ P`, Wert `X`. Sei `d_X(A)` die Zahl der `B`
mit `w_{AB}(P) = X` und `t_X(A)` die Zahl der Tripel `ABZ ∌ P` mit Wert
`X` an `P`. Die `q−1` Wörter über `{A,B}` ohne `P` stimmen paarweise schon
in `A, B` überein, haben an `P` also verschiedene Werte, d. h. jeden Wert
genau einmal (das ist die ALO-Klausel). Summiert über `B`:
`d_X(A) + 2t_X(A) = q−1`. Bei geradem `q` ist `d_X(A)` ungerade, wegen
`Σ_X d_X(A) = q−1` also genau 1. Bei ungeradem `q` ist `d_X(A)` gerade, und
Astras Doppelzählung (§1 seines Berichts, „Restgrad, beide Paritäten“)
gibt `d_X(A) ∈ {0, 2}` und genau eine zusätzliche Übereinstimmung je zwei
Paarwörtern mit gemeinsamer Null. Für das Zwei-Erzeuger-Modell sind diese
Grade Teil der Modelldefinition (Astra).

### 3.2 Die Stufen (`--sym`)

* **S1 (Symbole, `--sym ≥ 1`).** Skelett: Für Stelle `x` seien `p < r` die
  beiden kleinsten Koordinaten `≠ x`. Die Wörter über `{p,r}` haben an `x`
  alle Werte genau einmal (3.1); man benennt um zu `w_{prz}(x) =` Rang von
  `z`, `w_{pr}(x) = q−1`. Je Spalte unabhängig. Zwei Erzeuger: je Seite die
  Paargleichung über `{0,1}`: Tripel `01z` Farbe `z−2`, Paar `01` Farbe `q−2`.
  Spätere Stufen benutzen nur symbolfreie Eigenschaften, S1 wird also immer
  zuletzt angewandt.
* **S2 (Skelett, ungerades `q`).** Nach 3.1 ist
  `M_{A,C} = {{B,B'} : w_{AB}(C) = w_{AB'}(C)}` ein perfektes Matching von
  `K ∖ {A, C}`, und die `M_{A,C}` (`C ≠ A`) zerlegen die Paare von `K∖{A}`
  (Fast-Einfaktorisierung). `S_{q+1}` wirkt transitiv auf
  (Punkt, Stelle, perfektes Matching): o. B. d. A. `A = 0`, `C = 3`,
  `M_{0,3} = {12, 45, 67, …}`.
* **S4 (Skelett, Fälle).** Zusätzlich `M_{0,1}`, wobei `1` ein Endpunkt der
  Kante `12` von `M_{0,3}` ist. In `M_{0,3} ∪ M_{0,1}` auf `{1 … q}` haben `1`
  (nur in `M_{0,3}`) und `3` (nur in `M_{0,1}`) Grad 1, alle anderen Grad 2;
  die Matchings sind kantendisjunkt. Also ein alternierender Weg
  `1 – 2 – … – 3` mit ungerader Eckenzahl `p ≥ 3` und alternierende Kreise
  der Länge `≥ 4`. Der Typ `(p; Kreislängen)` bestimmt das Paar bis auf eine
  Umbenennung, die `0, 1, 2, 3` festhält. Fälle: `q = 9`: `(3;6)`, `(5;4)`,
  `(9;–)`; `q = 11`: `(3;8)`, `(3;4,4)`, `(5;6)`, `(7;4)`, `(11;–)`.
* **S3/S5 (zwei Erzeuger, ungerades `q`).** Für `A ∈ U` ist
  `M_A = {{x,y} : c_P(Ax) = c_P(Ay)}` ein perfektes Matching auf
  `V_P ∖ {A}` (Grade 0 oder 2), ebenso `N_A` auf Seite `Q`. Den jeweils
  anderen Anker (in beiden Seiten Index `q−1`) nennen wir `∗`.
  **Lemma:** `M_A` und `N_A` haben keine gemeinsame
  Kante in `U ∖ {A}`; sonst lägen `Ax` und `Ay` in derselben Zelle.
  `M_A ∪ N_A` zerfällt in alternierende Kreise gerader Länge; Länge 2 ist
  nur für den Kreis durch `∗` möglich. Fall = (Länge `ℓ` des `∗`-Kreises;
  übrige Kreislängen) bei `A = 0`. `q = 9`: 7 Fälle, davon 4 mit einem
  2-Kreis außerhalb von `∗` (nach dem Lemma unerfüllbar, vom Solver in
  Sekunden bestätigt); `q = 11`: 12 Fälle, davon 7 dieser Art.
* **S6 (Minimalität, `--sym 4`).** Skelett: Man wählt `(A, C, B)` mit
  kleinster Weglänge `p`; dann hat kein Tripel `(A', C', B')` einen kürzeren
  Weg. Kodiert wird das Verbot von `p' ∈ {3, 5}` unterhalb des Falls.
  Zwei Erzeuger: Man wählt `A ∈ U` mit kleinstem `ℓ(A)`; kodiert wird das
  Verbot von `ℓ' ≤ min(ℓ−2, 6)` an allen Punkten.

Die Fallzerlegung ist zusätzlich gerechnet: `cases_check.py` erzeugt alle
Matchingpaare (S5: `q = 9`: 11 025, `q = 11`: 893 025; S4: 1 020 bzw.
63 420) und bildet jedes mit einer expliziten Umbenennung auf das Layout
seines Falls ab.

## Teil 4 · Kontrollen (Rechnung)

Alle Erfüllbarkeitsantworten werden dekodiert und von einfachen
Python-Prüfern (`controls.py`, nur Definitionen, nicht die CNF) nachgeprüft.
87 von 87 Kontrollen bestanden ([`output.txt`](../../scripts/fernziel/t4_sat/output.txt)).

**Positiv.**

* Echtes Objekt bei `q = 3` (Zeilen `(a,b,c,a+b+c)` mod 3, Bogen `(0,0,0,1)`):
  erfüllt `skel`, `pairs`, `one`, `two` als feste Belegung; alle vier Modelle
  sind auf allen Stufen `--sym 0 … 4` erfüllbar, Lösung geprüft.
* **Harmonisches Gegenbeispiel (Gemini), nachgerechnet** für `q = 5, 7, 9, 11`
  (für 9 über `GF(9)`): Es erfüllt das reine Paarwortmodell mit Restgrad
  `{0,2}` und „genau einmal“, als Einheitsklauseln in `pairs` → SAT.
  Disjunkte Paarwörter stimmen bei `q = 5` in höchstens 2, bei `7, 9, 11` in
  bis zu 4 Stellen überein; mit `--disjoint 1` daher UNSAT bei `7, 9, 11`.
  Als feste Paarwörter im vollen Skelett (Tripelwörter frei): UNSAT für alle
  vier `q`.
* **Astras `C₅`-Zeugen (q = 11):** `five.cpp` neu erzeugt, SHA-256 der Liste
  `403f0ae4…` wie in Astras `output.txt`; die ersten 20 Färbungen erfüllen
  `one` mit `--sym 0` und (umbenannt) `--sym 1`.
* **Symmetriebrechung:** Das harmonische Beispiel wird nach S2/S4/S6
  kanonisch umbenannt und erfüllt `pairs` mit `--sym 2, 3, 4` im
  berechneten Fall (`q = 5, 7, 9, 11`: Fälle 0, 1, 0, 4). Je drei Paare
  unabhängiger Ein-Erzeuger-Färbungen (`q = 7, 9`) werden nach S1/S5/S6
  kanonisiert und erfüllen `two --nocell` mit `--sym 1, 3, 4`.

**Negativ (wie bei Astra), LRAT + `cake_lsr` und DRAT + `drat-trim`.**

| Modell | q | sym | Fall | Ergebnis | Konflikte | CPU-s | Zertifikat |
|---|---:|---:|---:|---|---:|---:|---|
| two | 4 | 1 | 0 | UNSAT | 1 | 0.00 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `0820824c…`; Datei |
| two | 5 | 4 | 0 | UNSAT | 1 | 0.00 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `10a35db1…`; Datei |
| two | 5 | 4 | 1 | UNSAT | 1 | 0.00 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `775cbd87…`; Datei |
| two | 7 | 4 | 0 | UNSAT | 1 702 | 0.07 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `af90e92c…`; Datei |
| two | 7 | 4 | 1 | UNSAT | 309 | 0.02 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `d9348c5b…`; Datei |
| two | 7 | 4 | 2 | UNSAT | 98 | 0.01 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `b87f41f8…`; Datei |
| two | 7 | 4 | 3 | UNSAT | 1 149 | 0.04 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `30c73019…`; Datei |
| two | 8 | 1 | 0 | UNSAT | 748 875 | 90.02 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `0d423984…`; Datei > 50 MiB (Befehl + SHA) |
| skel | 4 | 1 | 0 | UNSAT | 1 | 0.00 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `97b2f523…`; Datei |
| skel | 5 | 4 | 0 | UNSAT | 1 | 0.00 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `bc1d9b50…`; Datei |
| skel | 7 | 4 | 0 | UNSAT | 1 778 | 0.12 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `3d2b45ec…`; Datei |
| skel | 7 | 4 | 1 | UNSAT | 1 272 | 0.10 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `d119efd3…`; Datei |
| skel | 8 | 1 | 0 | UNSAT | 1 021 302 | 229.78 | LRAT, cake_lsr: VERIFIED; DRAT, drat-trim VERIFIED; SHA `ac9c7384…`; Datei > 50 MiB (Befehl + SHA) |
| one | 4 | 1 | 0 | UNSAT | 1 | 0.00 | LRAT, cake_lsr: VERIFIED; SHA `81d3bfd7…`; Datei |
| one | 5 | 1 | 0 | UNSAT | 3 | 0.00 | LRAT, cake_lsr: VERIFIED; SHA `037ff0ea…`; Datei |

**Nebenbefund zu Geminis Pilot (Rechnung).** Das reine Paarwort-Skelett
**mit** Disjunkt-Paar-Regel, Restgrad `{0,2}` und „genau einmal“ ist bei
`q = 7` erfüllbar (Fall 1, 47 s; Zeuge in
[`data/pairs_disjoint_q7_witness.txt`](../../scripts/fernziel/t4_sat/data/pairs_disjoint_q7_witness.txt),
unabhängig geprüft). Dieser Zeuge lässt sich nicht um Tripelwörter
ergänzen. Die Tripelwörter `x_T` werden also gebraucht; ohne sie fällt das
Modell schon bei 7 nicht.

## Teil 5 · Läufe q = 9 und q = 11

Alle Läufe: `--sym 4`, CaDiCaL 2.1.3 mit Standardoptionen, ein Thread je
Fall, LRAT live in `cake_lsr` (Ausnahmen unten), Statuszeilen in
[`output.txt`](../../scripts/fernziel/t4_sat/output.txt) und
`results/q9/`, `results/q11/` (Status, SHA-256 der CNF und des LRAT-Stroms,
Prüferausgabe, gzip-Log, Beweis als `.lrat.xz` bis 50 MiB).

| Modell | q | sym | Fall | Ergebnis | Konflikte | CPU-s | Zertifikat |
|---|---:|---:|---:|---|---:|---:|---|
| two | 9 | 4 | 0 | Budget erschöpft (14400 s) | 34 800 126 | 13346.95 | — |
| two | 9 | 4 | 1 | UNSAT | 4 933 | 0.48 | LRAT, cake_lsr: VERIFIED; SHA `3a419aa1…`; Datei |
| two | 9 | 4 | 2 | UNSAT | 4 926 | 0.38 | LRAT, cake_lsr: VERIFIED; SHA `cffd2c8b…`; Datei |
| two | 9 | 4 | 3 | Budget erschöpft (14400 s) | 29 699 800 | 13108.41 | — |
| two | 9 | 4 | 4 | UNSAT | 4 936 | 0.47 | LRAT, cake_lsr: VERIFIED; SHA `e16ebf76…`; Datei |
| two | 9 | 4 | 5 | UNSAT | 5 001 | 0.37 | LRAT, cake_lsr: VERIFIED; SHA `54742bc9…`; Datei |
| two | 9 | 4 | 6 | Budget erschöpft (14400 s) | 33 923 882 | 13358.78 | — |
| two | 11 | 4 | 0 | Budget erschöpft (5700 s) | 18 273 729 | 5274.01 | — |
| two | 11 | 4 | 1 | UNSAT | 5 000 | 1.19 | LRAT, cake_lsr: VERIFIED; SHA `5fd5e9fe…`; Datei |
| two | 11 | 4 | 3 | UNSAT | 5 001 | 1.15 | LRAT, cake_lsr: VERIFIED; SHA `111b0877…`; Datei |
| two | 11 | 4 | 4 | UNSAT | 5 001 | 1.43 | LRAT, cake_lsr: VERIFIED; SHA `5589ead8…`; Datei |
| two | 11 | 4 | 6 | UNSAT | 5 000 | 1.40 | LRAT, cake_lsr: VERIFIED; SHA `99edb166…`; Datei |
| two | 11 | 4 | 7 | UNSAT | 5 001 | 1.08 | LRAT, cake_lsr: VERIFIED; SHA `ac6bb56b…`; Datei |
| two | 11 | 4 | 9 | UNSAT | 5 006 | 0.81 | LRAT, cake_lsr: VERIFIED; SHA `4257bfef…`; Datei |
| two | 11 | 4 | 10 | UNSAT | 5 003 | 0.87 | LRAT, cake_lsr: VERIFIED; SHA `cedf3314…`; Datei |
| two | 11 | 4 | 11 | Budget erschöpft (14400 s) | 37 938 359 | 13929.78 | — |
| skel | 9 | 4 | 0 | Budget erschöpft (14400 s) | 28 986 903 | 13459.77 | — |
| skel | 9 | 4 | 1 | Budget erschöpft (14400 s) | 29 485 711 | 13272.94 | — |
| skel | 9 | 4 | 2 | UNSAT | 18 923 624 | 8043.96 | LRAT, cake_lsr: VERIFIED; SHA `bd127f64…`; Datei > 50 MiB (Befehl + SHA) |
| skel | 11 | 4 | 4 | Budget erschöpft (6000 s) | 21 662 979 | 5563.97 | — |

Fälle (Typ nach 3.2): Skelett `q = 9`: 0 = `(3;6)`, 1 = `(5;4)`, 2 = `(9;–)`;
`q = 11`: 0 = `(3;8)`, 1 = `(3;4,4)`, 2 = `(5;6)`, 3 = `(7;4)`, 4 = `(11;–)`.
Zwei Erzeuger `q = 9`: 0 = `(2;6)`, 3 = `(4;4)`, 6 = `(8;–)`, übrige mit
2-Kreis; `q = 11`: 0 = `(2;8)`, 2 = `(2;4,4)`, 5 = `(4;6)`, 8 = `(6;4)`,
11 = `(10;–)`, übrige mit 2-Kreis.

**Beobachtungen (Rechnung, ohne Deutung als Befund).**

* Durchsatz bei `q = 9` mit Live-Prüfung: `two` 2 300–2 600, `skel`
  2 150–2 350 Konflikte/s; ohne LRAT (Piloten, `--sym 3`, 360 s) 6 700 bzw.
  4 900–5 500 Konflikte/s. Mit Beweisstrom und Prüfer sinkt der Durchsatz
  also auf etwa 35–45 % (Last während der Piloten nicht gleich).
  `q = 11` ohne Live-Prüfung: `two` 2 700–3 500, `skel` 3 900 Konflikte/s.
* Skelett Fall 2 brauchte 18,9 Mio. Konflikte. Die beiden anderen
  Skelett-Fälle liefen mit 29,0 bzw. 29,5 Mio. Konflikten ohne Ergebnis.
  Ob sie in 8 h fallen, ist offen.
* Die drei schweren Zwei-Erzeuger-Fälle bei 9 liefen mit 30–35 Mio.
  Konflikten ohne Ergebnis.
* **Würfelversuch (`cubes.py`).** 210 Würfel je Fall (Farben bzw. Werte der
  freien Klassen an Punkt 0 / Stelle 3; Vollständigkeit über `taut.cnf`
  UNSAT geprüft). Die schwersten Würfel fielen in 15 min nicht. Nicht für
  die Hauptläufe benutzt.
* **Seitenaufzählung (`enum_side.py`).** Färbungen einer Seite nach S1 + M:
  `q = 7` vollständig 224 (= 3 360 / 15), `q = 9` in 600 s 816 ohne
  Abschluss. Ein Einzelfall „Seite `P` fest“ ist in etwa 0,1 s UNSAT (alle
  getesteten). Für einen zertifizierten Aufbau fehlt der Beweis, dass die
  Aufzählung vollständig ist.

**Abweichungen und Zwischenfälle.**

* **Budget.** `q = 9`: 4 h je Fall wie verlangt. `q = 11`: nur 1,6 h
  (`two` Fall 0), 1,7 h (`skel` Fall 4) und 4 h (`two` Fall 11), weil die
  Sitzung vier Kerne hat und `q = 9` Vorrang hatte. Die `q = 11`-Läufe mit
  erschöpftem Budget liefen ohne Live-Prüfer (`NOCHECK=1`); ihre
  `lrat_sha256` betrifft nur den abgebrochenen Strom und belegt nichts.
* **Prüfer bei Abbruch.** Bei Läufen mit erschöpftem Budget endet der
  LRAT-Strom mitten im Beweis; `cake_lsr` meldet dann „Checking failed at
  line …“ an der Abbruchstelle (`skel` 9 Fälle 0, 1; `two` 9 Fall 3). Das
  ist erwartet und kein Befund. Bei `two` 9 Fälle 0 und 6 hat der
  Speicherwächter den Prüfer (Standard-Heap 4 GB, vier Prüfer parallel)
  beendet; seither `HEAP=3072` als Vorgabe.
* **Überschriebene Hashes.** Während der ersten `q = 9`-Welle habe ich
  `solve_cert.sh` an Ort und Stelle geändert; laufende Shells lasen den
  neuen Text weiter. Dadurch wurden SHA-256 und `.xz` von `two` 9 Fälle 0,
  3, 6 und vom ersten Lauf `skel` 9 Fall 2 mit dem leeren Strom
  überschrieben. Diese Werte stehen jetzt als `n/a`. Der Prüfer lief
  unabhängig davon: erster Lauf `skel` 9 Fall 2 `s VERIFIED UNSAT`
  ([`results/q9/erstlauf/`](../../scripts/fernziel/t4_sat/results/q9/erstlauf/)).
  Der Fall wurde wiederholt: gleiche Konfliktzahl (18 923 624), erneut
  `s VERIFIED UNSAT`, SHA-256 des LRAT-Stroms
  `bd127f6448ab69a908be5ea84e53c1ab7c3750d764400240a50f653ac2c88182`.
  Spätere Änderungen nur noch über neue Datei + `mv`.

**Große Zertifikate (> 50 MiB komprimiert), Erzeugung.** CaDiCaL ist bei
gleichem Build deterministisch; der Befehl erzeugt CNF und LRAT-Strom neu
und prüft beide Hashes gegen `results/`:

```sh
./run_all.sh job skel 9 4 2 14400     # CNF a8857575…6bff, LRAT bd127f64…8182
NEGQ=8 ./run_all.sh neg               # two8: CNF 9a4b0bce…946b, LRAT 0d423984…cda8
                                      # skel8: CNF efd6ce27…e4f2, LRAT ac9c7384…701c
```

Volle Hashes in den `.cnfsha`- und `.lrat.sha256`-Dateien.

### Teilaufträge q = 11 (kopierbar)

Je Block eine frische Cloud-Sitzung mit 4 Kernen und 16 GB; je Fall ein
Thread, Budget 8 h je Fall. Der Prüfer `cake_lsr` läuft live mit; bei
Speichermangel `HEAP=2048` setzen. Die Statuszeile `lrat_sha256` gilt nur bei UNSAT. Die 7 Fälle mit 2-Kreis außerhalb von
`∗` (`two`, Fälle 1, 3, 4, 6, 7, 9, 10) sind hier schon zertifiziert UNSAT.

**Block T11-A (zwei Erzeuger, Fälle 0, 2, 5, 8)**

```text
Claude Code – t = 4, q = 11, Teilauftrag T11-A. Repo Justus42/covering-arrays-theory,
Branch claude/t4-sat-budget auschecken, eigener Branch claude/t4-sat-q11-a, kein PR ohne Freigabe.
cd scripts/fernziel/t4_sat && sha256sum -c SHA256SUMS && ./tools.sh
mkdir -p out && OUT=$PWD/out PAR=4 HEAP=2048 setsid nohup ./run_all.sh jobs \
  "two 11 4 0 28800" "two 11 4 2 28800" "two 11 4 5 28800" "two 11 4 8 28800" \
  > out/campaign.log 2>&1 < /dev/null &
Alle 20–30 min nachsehen (nicht abbrechen), bis vier Statuszeilen in out/campaign.log stehen
(ca. 8 h). Dann ./collect.sh out results/q11 ausführen, results/q11 committen und pushen.
Melden: je Fall die Statuszeile. UNSAT nur, wenn in der .check-Datei "s VERIFIED UNSAT" steht;
bei SAT den Zeugen mit controls.py prüfen. RUN_LOG/STATUS nicht ändern.
```

**Block T11-B (zwei Erzeuger Fall 11; Skelett Fälle 0, 1)**

```text
wie T11-A, Branch claude/t4-sat-q11-b, aber
  ./run_all.sh jobs "two 11 4 11 28800" "skel 11 4 0 28800" "skel 11 4 1 28800"
(PAR=3; gemessen: CaDiCaL bei skel 11 knapp 1 GB, dazu der Prüfer bis HEAP, Vorgabe 3 GB).
```

**Block T11-C (Skelett Fälle 2, 3, 4)**

```text
wie T11-A, Branch claude/t4-sat-q11-c, aber
  ./run_all.sh jobs "skel 11 4 2 28800" "skel 11 4 3 28800" "skel 11 4 4 28800"
(PAR=3).
```


## Teil 6 · Reproduktion

```sh
cd scripts/fernziel/t4_sat
sha256sum -c SHA256SUMS
./tools.sh                       # baut die vier Werkzeuge (gepinnte Commits)
./run_all.sh controls            # ~1 min
./run_all.sh neg                 # ~10 min
./run_all.sh q9 14400            # je Fall 4 h, 4 parallel
./run_all.sh q11 28800           # je Fall 8 h, 4 parallel
```

Hardware: Intel Xeon @ 2,10 GHz, 4 Kerne, 16 GB, je Lauf ein Thread.
Python 3, GCC (Cloud-Container). Laufzeiten schwanken je nach Last.

## Teil 7 · Offene Entscheidung

Die Kalibrierung bei `q = 9` ist mit 4 h je Fall nicht abgeschlossen
(5 Fälle offen: `two` 0, 3, 6; `skel` 0, 1). Optionen:

1. **Längere Einzelläufe** (`q = 9`, 24 h je offenem Fall, Live-Prüfer).
   Rechenzeit gering, Ausgang offen; Beweise > 50 MiB nur als Befehl + SHA.
2. **Zertifiziertes Würfeln über Seitenfärbungen** (`enum_side.py`): erst
   die Vollständigkeit der Aufzählung als eigene UNSAT-Aussage (Sperrklauseln
   + LRAT) belegen, dann je Färbung ein kurzer LRAT-Lauf. Mehr Code, jeder
   Teilbeweis klein.
3. **`q = 11` erst nach bestandener Kalibrierung** starten; die Blöcke
   T11-A … C bleiben bis dahin liegen.
