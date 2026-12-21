# R4, obere Kante `t = q − 2`: Reicht die lokale Struktur bei `q = 7`?

21.12.2026 · Lauf-ID `R4-OK7-OPUS` · Opus (Claude Code, Stufe medium) · Basis `main` @ `9e8de0b` · Auftrag 3 aus [`R4_MDS_MOONSHOT_FABLE.md`](R4_MDS_MOONSHOT_FABLE.md) §4 · Code: [`scripts/fernziel/obere_kante_q7/`](../../scripts/fernziel/obere_kante_q7/) · **nicht gegengelesen**

Testfall: ein hypothetischer `(9, 7⁵, 5)_7`-Code, also ein `OA(7⁵; 5, 9, 7)`. Dass es ihn nicht gibt, ist bekannt (Kokkala–Krotov–Östergård). Geprüft wird hier nur die Methode.

| Ergebnis | Belegart | Abschnitt |
|---|---|---|
| **Radius 1, ohne jede Zusatzannahme** (Umgebung von `c₀`, mit und ohne Lemma T): nicht entschieden. Kissat lief 66 bzw. 27 Minuten ohne Ergebnis. | Zeitlimit, kein Befund | §5.1 |
| **Radius 1, ohne Lemma T, dazu eine Annahme:** Die 36 Gewicht-5-Wörter auf einer 6-Menge `V` haben RS-Gestalt. Unter dieser Annahme **UNSAT**. Der Kern hat 1783 Klauseln und 9 Träger. Gebraucht wird nur die Packungsbedingung aus Lemma F (1) mit lateinischen Spalten. Bei `n = 8` ist dieselbe Festlegung erfüllbar (Kontrolle). | **DRAT** (Kissat + drat-trim `VERIFIED`) | §5.2, §6 |
| **Radius 2 (und damit 3): UNSAT, bedingt auf Literatur.** Die Verkürzung auf drei Nullen ist ein `OA(49; 2, 6, 7)`, also nach Bruck (1963) und der Eindeutigkeit der Ebene der Ordnung 7 linear. Damit ist die Annahme oben ohne Einschränkung erfüllt. | DRAT + Literatur (Bruck 1963; Ebene der Ordnung 7 desarguessch, wie in Korollar A1 benutzt) | §5.3 |
| Radius 1 plus OA-Vervollständigung **einer** Verkürzung (`OA(49)` auf `V`), ohne Literatur: nicht entschieden (Kissat 40 min je Variante) | Zeitlimit, kein Befund | §5.4 |
| Fables lokale Axiome (Lemma T, Kreise, Hüllen, Momente) **werden für den Widerspruch nicht gebraucht**. Einzeln und je Spaltenpaar sind sie erfüllbar (Stufe 0). | gerechnet | §6 |
| Kontrollen: Wiederholungscode `(5, 3, 5)_3` (gleiche Parameterlinie) erfüllt alle Bedingungen. RS `[8, 4, 5]_7` erfüllt die Code-Axiome aller Radien, und die Nachschlage-Literale sind in beiden Richtungen korrekt. `q = 5` ist schon bei Radius 1 UNSAT, mit und ohne Lemma T (DRAT). | gerechnet, DRAT | §4 |
| Übertrag auf `q = 9, 11`: nicht über diesen Weg. Der Linearitätsschritt bricht (Brucks Schranke `p(3) = 81 > 9`, vier Ebenen der Ordnung 9). | Einschätzung | §7 |

## 1. Einschätzung

- **Die Frage aus Auftrag 3 ist nur halb beantwortet.** Unbedingt, also nur mit den lokalen Bedingungen, ist Radius 1 im Zeitbudget nicht entschieden. Radius 2 ist UNSAT, sobald man einen klassischen Satz über Netze dazunimmt (Bruck 1963 mit der Eindeutigkeit der Ebene der Ordnung 7).
- **Der Widerspruch kommt nicht aus Fables Struktur.** Lemma T, die Kreise, die Hüllen und die Momente trägt keiner der gefundenen Widersprüche. Es genügen die Packungsbedingung der Tripelsysteme (Lemma F (1)) und die lateinischen Spalten (Lemma F (2)) auf der ersten Schale, zusammen mit **einer** linearen Verkürzung. Der Mechanismus ist ein Schubfachschluss: Eine lineare Verkürzung auf 6 Stellen belegt 6 der 8 Punkte von `PG(1, 7)`. Die drei übrigen Stellen finden nur zwei freie „Plätze“ (§6). Das ist das Bogenargument (`n ≤ q + 1`) in lokaler Form.
- **Der Weg A3 ist damit für `q = 7` im Ergebnis bestätigt, in der Begründung aber nicht.** Die Rechnung findet die Nichtexistenz über Linearität einer Verkürzung, also über dieselbe Klasse von Argumenten wie Kokkala–Krotov–Östergård, nur mit einer viel kleineren Rechnung. Für `q ≥ 9` fehlt genau dieser Linearitätsschritt. Dort wäre eine unbedingte lokale Unerfüllbarkeit nötig, und die ist schon bei `q = 7` nicht in Reichweite eines direkten SAT-Laufs.
- **Abbruchkriterium (d).** Erfüllbar war keine Stufe bei `q = 7`. Das Kriterium „Weg ohne neue Idee beendet“ greift also nicht. Der Widerspruch braucht aber eine globale Zutat, die Linearität eines Schnitts. Für `q = 9, 11` ist er so nicht übertragbar (§7).

## 2. Bedingungen und ihr Beleg

Bezeichnungen wie bei Fable: `n = q + 2`, `t = q − 2`, `d = 5`, `c₀ = 0ⁿ ∈ C`, `X_r` die Wörter im Abstand `r` von `C`, `T(x)` das Tripelsystem, `Λ(x)` der Restgraph. Jede Bedingung habe ich am Beweis nachvollzogen. Verwendet werden nur bewiesene Bedingungen.

| Nr. | Bedingung | Beleg (eigene Prüfung) | Status | verwendet |
|---|---|---|---|---|
| A0 | Code-Axiome im Ball: je zwei kodierte Codewörter stimmen an höchstens `t − 1 = 4` Stellen überein. Jede Verkürzung auf die Nullen eines Trägers ist ein OA vom Index 1: Schale 5 hat je Träger 6 Wörter mit lateinischen Spalten, Schale 6 je 12, Schale 7 je 132. | Definition, MDS-Gewichtsverteilung `A₅ = 756`, `A₆ = 1008`, `A₇ = 4752` | bewiesen | ja |
| A1 | Lemma F (1): Die Familien `ℛ_αβ` sind packend, ihre Komplemente bilden ein partielles Steiner-Tripelsystem auf `P = [n] \ {i, j}`. Lemma F (2): Spalten sind Permutationen. | Fables Beweis §3.1. In der Kodierung entspricht (1) der Klauselfamilie „s4“ (zwei Träger mit 4 gemeinsamen Stellen teilen höchstens einen Wert). Das `X₂`-Wort `x = c₀` mit `(x_i, x_j) = (α, β)` hat `T(x)` = Komplemente von `ℛ_αβ`. | bewiesen (Teil von A0) | ja |
| A2 | Lemma T (Nr. 322) für die Punktierungen `C^(a)`: An `x ∈ X₂ ∪ X₃` hat jeder Punkt in `Λ(x)` den Grad 0 oder 2. Gleichwertig: Durch jeden Punkt gehen mindestens `(q−3)/2` Tripel (`x ∈ X₂`, Punkt außerhalb des Paars) bzw. `(q−1)/2` Tripel (`x ∈ X₃`). | Für `x ∈ X₃` ist `y = x^(a)` im Abstand `≥ 2` von `E = C^(a)`, und `u(y) = (q+1) − 2·#{Tripel durch a}`. Für `x ∈ X₂` mit Paar `{i, j}` und `a ∉ {i, j}` liegt `y` im Abstand **genau 2** von `E` (also in `Y`). `M(y)` enthält `{i, j}`, daher `u(y) = (q−1) − 2·#{Tripel durch a}`. Fable schreibt das nur für `X₃` aus; der `X₂`-Fall stimmt. Lemma T ist von Gemini abgenommen (trägt). | bewiesen | ja (Variante „mit Lemma T“) |
| A3 | `Λ(x)` ist eine disjunkte Vereinigung von Kreisen. `ℓ ≡ C(q,2)` bzw. `C(q+2,2) (mod 3)`. | folgt aus A1 und A2 durch Kantenzählen | bewiesen (Folgerung) | implizit |
| A4 | Überdeckungsradius 3 (`X₄ = ∅`) | Folgerung T2 für `C^(a)`: `d(x^(a), E) ≤ 2 ⇒ d(x, C) ≤ 3` | bewiesen | ja, ab Radius 3 |
| A5 | Hüllen `L_ab` lateinisch, Raum-Gestalt um jedes Loch | Folgerung T1. Lokal folgt sie aus A0 und A2 an den Wörtern `(w, s)`. „Mindestens eins je Gerade“ ist ein reines Abstandsargument (7 Codewörter mit paarweise verschiedenen Abweichungsstellen unter 6 Stellen geht nicht). | bewiesen (Folgerung) | implizit; `check.py` prüft sie an Zeugen |
| A6 | Erstes Moment `𝔼_{X₂}[ℓ] = q/2` | Je Codewort festgelegt: `Σ ℓ = 1296·21 − 3·7560 = 4536 = 3,5·1296`. Folgt aus A0 (`A₅`). | bewiesen | implizit |
| A7 | `𝔼_{X₃}[ℓ]` und zweites Moment `Σ_{X₂∪X₃} ℓ²` | Summen über **alle** Wörter des Raums. Für ein einzelnes Codewort sind sie nicht festgelegt, weil sie Tripel von Codewörtern zählen und `X₃`-Wörter mehreren Codewörtern gehören. | als globale Aussage plausibel, Herleitung nicht nachgerechnet; **lokal nicht formulierbar** | nein |

Heuristische Bedingungen werden nicht verwendet. Der Skalar-Ansatz in §5.1 ist nur eine Suchhilfe für Zeugen und nie Grundlage einer UNSAT-Aussage.

## 3. Kodierung

[`encode.py`](../../scripts/fernziel/obere_kante_q7/encode.py), Python mit PySAT (CaDiCaL 1.9.5). Die Endformeln gehen als DIMACS an Kissat (Git `33c079a`) und drat-trim (Git `2e3b2dc`).

- **Nur die Struktur, nicht der Code.** Kodiert werden die Codewörter in den Schalen `k = 5, …, R + 4` um `c₀`, je Träger `K` (`|K| = k`) als Zeilen. Eine Zeile ist durch ihre Werte auf den ersten `k − 4` Stellen von `K` indiziert. Schale 5 hat 126 Träger mit je 6 Zeilen. Die Familien `ℛ_αβ` aller 36 Spaltenpaare sind gerade diese 126 lateinischen `6 × 5`-Felder, zusammen mit ihrer Verklebung (§2, A1).
- **Radius `R`** heißt: Bedingungen an allen Wörtern `x` mit `d(x, c₀) ≤ R + 1`. Die dafür nötigen Codewörter liegen im Abstand `≤ R + 4`.
  - `R = 1`: die 1296 `X₂`-Wörter von `c₀`, also die Umgebung eines Codeworts. Dazu Schale 5, 756 Codewörter.
  - `R = 2`: dazu die 18 144 Wörter im Abstand 3. Darunter sind die `X₂`-Wörter der Nachbarcodewörter, das ist die Verträglichkeit benachbarter Codewörter. Dazu Schale 6 (1008) mit OA-Vervollständigung an allen 84 Dreiermengen.
  - `R = 3`: dazu die 163 296 Wörter im Abstand 4 und die Überdeckung (A4). Dazu Schale 7 (4752) mit Deckungsbedingung.
- **Klauseln.**
  - Schale 5 und Radius 1 sind eager kodiert: lateinische Spalten, „s4“, „s3“ (zwei Träger mit 3 gemeinsamen Stellen stimmen nicht an allen drei überein) und Lemma T an den `X₂`-Wörtern als Mindestzahlen (Sequenzzähler).
  - Schale 6 ist eager: je Stellenpaar jedes Wertepaar genau einmal (Schale 5 und Schale 6 zusammen).
  - Alles andere wird gegenbeispielgeführt nachgeladen: übrige Abstände, Lemma T an Wörtern im Abstand 3 und 4, Überdeckung. Jede nachgeladene Klausel gilt in jedem echten Code. Ein UNSAT der Teilformel ist daher ein UNSAT des Ganzen.
  - Nachschlage-Literale (`L ⇒ Codewort existiert`) benutzen, dass `k − 4` Werte ein Codewort im Träger bestimmen. Ihre Korrektheit in beiden Richtungen prüft K3.
- **Symmetriebrechung** (nur Symbolumbenennung je Stelle, also ohne Verlust): Zeile `r` von `(0,…,4)` und von `(0,5,6,7,8)` hat überall den Wert `r`. Bei Festlegungen auf RS-Gestalt (§5.2, §5.3) ist sie ausgeschaltet.
- **Prüfer** [`check.py`](../../scripts/fernziel/obere_kante_q7/check.py), unabhängig geschrieben (importiert `encode.py` nicht). Er rechnet direkt mit den Wörtern: Schalengrößen, Vollvergleich der Übereinstimmungen, `T(x)`, `Λ(x)`, Kreistypen, Überdeckung und (ab `R = 2`) Raum-Gestalt der Hüllen.

## 4. Kontrollen

[`controls.py`](../../scripts/fernziel/obere_kante_q7/controls.py), Ausgabe in [`output.txt`](../../scripts/fernziel/obere_kante_q7/output.txt) Teil 1–2.

| Kontrolle | Warum diese | Ergebnis |
|---|---|---|
| **K1** Wiederholungscode `(5, 3, 5)_3` | Einziges existierendes Objekt mit `n = q + 2`, `t = q − 2` und ungeradem `q`. Alle Bedingungen A0–A5 gelten für ihn, dieselbe Lemma-T-Regel (Mindestzahlen `(q−3)/2 = 0`, `(q−1)/2 = 1`). Gerades `q` scheidet aus: Die Regel lautet dort anders (`u ∈ {1, q+1}`), und `(q+2, q^{q−2}, 5)` existiert für `q = 4, 8` nicht. | `R = 1, 2, 3`: Formel mit dem echten Code als Annahme SAT; freier Löser SAT |
| **K2** RS `[8, 4, 5]_7` | Gleiche Schalenmaschinerie bei `q = 7` (Zeilen je Träger 6/12/132, OA-Vervollständigung, Deckung Schale 7, nachgeladene Abstände). Lemma T aus, denn es gilt nur bei Länge `q + 2`. | `R = 1, 2, 3`: mit dem echten Code SAT in 1 Iteration (337/673/1729 Wörter im Ball) |
| **K3** Nachschlage-Literale am RS-Code | Prüft die Literale der Lemma-T-Klauseln für Schalen 5–7 in beiden Richtungen, mit `q = 7` und echten Tripelzahlen. | 3600 (Wort, Punkt)-Paare mit echter Tripelzahl erzwungen: SAT. 40 Stichproben mit Tripelzahl + 1: alle UNSAT |
| **K4** `q = 5`, Radius 1 | Fable: Widerspruch modulo 3. | UNSAT mit Lemma T und **auch ohne**: Mittel `|T(x)| = 2,5` gegen höchstens 2 packende Tripel auf 5 Punkten. Das ist dieselbe Zählung wie Fables `ℓ ≡ 1 (mod 3) ⇒ ℓ = 4`. Bei `q = 5` ist `t = q − 2 = 3` zugleich die untere Kante (Bush). DRAT für beide Formeln: `VERIFIED` |

Kontrolle zur Festlegung in §5.2: Bei `n = 8` (RS-Code existiert) ist „Radius 1 + `V` linear“ SAT. Den Zeugen (337 Wörter) prüft `check.py` (Teil 3 der Ausgabe).

## 5. Ergebnisse je Radius (`q = 7`)

Hardware: Intel Xeon 2,30 GHz, 4 Kerne, 15 GB. Ein Löser je Kern.

### 5.1 Radius 1, unbedingt

| Formel | Größe | Löser | Ergebnis |
|---|---|---|---|
| Radius 1, ohne Lemma T | 45 361 Var., 1 512 049 Kl. | Kissat 66 min, CaDiCaL 10 min | **offen** (Zeitlimit) |
| Radius 1, mit Lemma T | 335 665 Var., 2 119 873 Kl. | Kissat 27 min, CaDiCaL 10 min | **offen** (abgebrochen) |
| Radius 1, Skalar-Ansatz (Ball invariant unter `w ↦ λw`; nur Suchhilfe) | wie oben + 90 720 Kl. | CaDiCaL | UNSAT in 28 s (mit Lemma T) bzw. 65 s (ohne). Es gibt also keinen „linearen“ Zeugen. Kein Befund für den allgemeinen Fall. |
| Stufe 0: ein Spaltenpaar allein (35 Permutationen, Lemma F + Lemma T) | klein | CaDiCaL | SAT (Zellgrößen 7/6/5). Ohne Verklebung kein Widerspruch. |

Zeugen gibt es für keine `q = 7`-Formel. Zu (d): Die Erfüllbarkeit ist nicht gezeigt, also gibt es auch keinen Zeugen zu beschreiben.

### 5.2 Radius 1 mit linearer 6-Menge

[`vlinear.py`](../../scripts/fernziel/obere_kante_q7/vlinear.py): Radius 1 ohne Lemma T und ohne Symmetriebrechung. Dazu 864 Einheitsklauseln: Die 36 Codewörter mit Nullen auf `{6, 7, 8}` und genau einer Null in `V = {0,…,5}` sind die des RS-Netzes (Auswertung an `0,…,5` von `PG(1,7)`; frei bleiben die Punkte `6` und `∞`).

- CaDiCaL: **UNSAT** in 0,1 s. Kissat: UNSAT in 4 s, DRAT 18 MB. drat-trim: `s VERIFIED` in 14 s, Kern 1783 von 1 512 865 Klauseln, 1608 Lemmata.
- CNF-SHA-256 `3e41772182e4d0a26968e2daa46fd5546109c5a253c0266b288ba405ba3b5021`. Die Formel wird von `vlinear.py` deterministisch erzeugt und ist nicht im Repo (36 MB).
- Kontrolle `n = 8`, gleiche Festlegung: SAT, Zeuge geprüft.

### 5.3 Radius 2 und 3, bedingt auf Literatur

Die Radius-2-Formel enthält die OA-Vervollständigung an jeder Dreiermenge. Für `R = {6, 7, 8}` heißt das: Die 49 Codewörter mit Nullen auf `R` bilden auf `V` einen `(6, 7², 5)`-Code, also ein `OA(49; 2, 6, 7)`, ein Netz der Ordnung 7 mit 6 Parallelklassen (Defizienz 2).

- Nach **Bruck (1963)** lässt sich ein Netz der Ordnung `n` mit Defizienz `δ` zu einer affinen Ebene ergänzen, wenn `n > p(δ − 1)` mit `p(x) = x⁴/2 + x³ + x² + 3x/2`. Hier ist `7 > p(1) = 4`.
- Die affine Ebene der Ordnung 7 ist desarguessch. Das ist dieselbe Tatsache, die Korollar A1 für `q = 7` benutzt.
- Also ist das Netz die Einschränkung von `AG(2, 7)` auf 6 der 8 Parallelklassen. `PGL(2, 7)` ist 2-transitiv auf den 8 Klassen, die Stellen von `V` dürfen beliebig nummeriert werden (Symmetrie der Formel), und eine Translation bringt `c₀|_V` auf `0`.
- Bis auf Umbenennung ist das genau die Festlegung aus §5.2. Weil die Radius-2-Formel die Radius-1-Formel enthält, ist sie **UNSAT**, ebenso Radius 3.

Belegart: DRAT für den rechnerischen Teil. Der Schritt „`OA(49; 2, 6, 7)` ist linear“ ist Literatur (Bruck; Eindeutigkeit der Ebene der Ordnung 7), hier nicht nachgeschlagen. Er ist in Nr. 320 (Korollar A1) im Repo schon mit „B“ benutzt.

Direkte Radius-2-Läufe (CaDiCaL im Nachladeverfahren, erste Lösung) blieben nach 25 min (mit Lemma T) bzw. 15 min (ohne) ohne Ergebnis und wurden abgebrochen.

### 5.4 Radius 1 plus OA an einer Dreiermenge, ohne Literatur

Die Formel ([`oa_v.py`](../../scripts/fernziel/obere_kante_q7/oa_v.py)) enthält Radius 1 und dazu die Bedingung, dass die 49 Codewörter mit Nullen auf `{6, 7, 8}` auf `V` ein `OA(49; 2, 6, 7)` bilden (Schale-6-Träger `V`, je Stellenpaar jedes Wertepaar genau einmal). Das ist eine Teilmenge der Radius-2-Bedingungen, ohne Linearität und ohne Literatur.

| Formel | Größe | Löser | Ergebnis |
|---|---|---|---|
| ohne Lemma T | 65 053 Var., 1 571 989 Kl. | Kissat, 40 min | **offen** (Zeitlimit) |
| mit Lemma T | 355 357 Var., 2 179 813 Kl. | Kissat, 40 min | **offen** (Zeitlimit) |

Der Löser findet hier also selbst die Linearität nicht. Wahrscheinlich müsste er dafür Brucks Ergänzungsargument nachbauen. Die unbedingte Aussage für Radius 2 bleibt damit an der Literatur hängen (§5.3).

## 6. Was der Widerspruch braucht

[`run_all.py`](../../scripts/fernziel/obere_kante_q7/run_all.py) Teil 4–6. Alle Aussagen gelten mit linearer 6-Menge `V`.

- **Klauselfamilien:**
  - nur „s4“ (Lemma F (1)) und lateinische Spalten (Lemma F (2)): UNSAT
  - nur „s3“: SAT
  - „s3“ und „s4“: UNSAT
  - „s4“ und Lemma T: UNSAT

  Lemma T, Kreise, Hüllen, Momente und „s3“ werden **nicht gebraucht**.
- **DRAT-Kern:** 9 Träger. Das sind die 6 Träger in `V` und `U ∪ {6}`, `U ∪ {7}`, `U ∪ {8}` für `U = {1, 2, 3, 5}`. Zusammen mit den Trägern `U ∪ {0}` und `U ∪ {4}` aus `V` sind das alle 5 Träger durch die Viermenge `U`.
- **Mechanismus:**
  - Es gibt genau **82** Muster auf `U`, die ein einzelner Träger `U ∪ {y}` (`y ∉ V`) mit den linearen `V`-Trägern annehmen kann.
  - Der Verträglichkeitsgraph dieser Muster („s4“ zwischen zwei äußeren Trägern) hat 198 Kanten, **kein Dreieck** und ist **bipartit** (12 isolierte Muster).
  - Zwei äußere Stellen passen also zusammen (`U ∪ {6, 7}`: SAT), drei nicht (`U ∪ {6, 7, 8}`: UNSAT).
  - Das ist der lokale Schatten von „`V` belegt 6 der 8 Punkte von `PG(1, 7)`, für 3 weitere Stellen bleiben 2 Punkte“. Fables Lemma T spielt dabei keine Rolle.
- **Ohne Linearität trägt dieser Kern nicht.** Dieselben 9 Träger mit freiem `V` sind SAT.
- **Stichprobe:** 12 zufällige nichtlineare Radius-1-Strukturen auf `V` ließen sich alle nicht auf `n = 9` fortsetzen (je UNSAT in < 0,3 s). Keine davon lässt sich zu einem `OA(49)` ergänzen. Das deutet darauf, dass schon Radius 1 unbedingt UNSAT ist, ist aber kein Beweis: Die Zahl der Strukturen auf `V` ist unbekannt.

## 7. Übertrag auf `q = 9, 11`

- **Der Schubfachteil überträgt sich formal.** Mit linearer 6-Menge belegt `V` 6 der `q + 1` Punkte von `PG(1, q)`. Es bleiben `q − 5`, aber `q − 4` Stellen liegen außerhalb. Gerechnet ist das nur für `q = 7`.
- **Der Linearitätsschritt überträgt sich nicht.** Die Verkürzung auf `q − 4` Nullen ist ein `OA(q²; 2, 6, q)`, ein Netz der Defizienz `q − 5`.
  - Für `q = 9` verlangt Bruck `9 > p(3) = 81`, das gilt nicht. Es gibt vier Ebenen der Ordnung 9 und Netze mit 4 MOLS(9), die nicht aus `AG(2, 9)` kommen.
  - Für `q = 11` ist `p(5)` noch größer, und die Eindeutigkeit der Ebene der Ordnung 11 ist offen.
- Man bräuchte also entweder eine Fallunterscheidung über alle `OA(q²; 2, 6, q)` (für `q = 9` vermutlich nicht machbar) oder die unbedingte Unerfüllbarkeit von Radius 1. Diese ist schon für `q = 7` außerhalb dessen, was ein direkter SAT-Lauf in einer Stunde schafft.
- Größe für `q = 9`: Radius 1 hat 330 Träger mit je 8 Zeilen (Schale 5), etwa 0,5 Mio. Variablen. Die Symmetrie (`S₁₁ × S₈¹¹`) ist das eigentliche Hindernis.
- **Mein Urteil:** Für `q = 9, 11` bringt die Methode in dieser Form nichts Neues. Aussichtsreicher wäre eine Klassifikation der Radius-1-Strukturen auf einer 6-Menge mit Symmetriereduktion (für `q = 7` zuerst), um die Bedingung „`V` linear“ durch eine endliche Fallliste zu ersetzen.

## 8. Laufzeiten und Reproduktion

Siehe [`laeufe.txt`](../../scripts/fernziel/obere_kante_q7/laeufe.txt) für alle Läufe (Formel, Laufzeit, Ergebnis). Rechenzeit: 02:25–03:45 UTC, also 1 h 20 min Wanduhr auf 4 Kernen (rund 4,5 Kernstunden), davon der größte Teil in den drei offenen Kissat-Läufen. Schnelle Rechnungen:

```bash
cd scripts/fernziel/obere_kante_q7
sha256sum -c SHA256SUMS
python3 run_all.py | diff -u output.txt -          # ca. 10–15 min, ein Kern; braucht python-sat, numpy
python3 vlinear.py /tmp/vlin.cnf /tmp/vlin_n8.txt   # Formel aus §5.2
sha256sum /tmp/vlin.cnf                             # 3e41772182e4...
kissat --no-binary /tmp/vlin.cnf /tmp/vlin.drat && drat-trim /tmp/vlin.cnf /tmp/vlin.drat   # s VERIFIED
```

Nicht geändert: `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/`.
