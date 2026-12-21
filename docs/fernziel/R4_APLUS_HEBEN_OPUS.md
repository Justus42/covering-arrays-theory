# R4: Satz A⁺ heben, `CAN(4, q+2, q)` für q = 5, 7, 9

21.12.2026 · APLUS-HEBEN · Opus (Claude Code, Cloud-Sitzung) · Basis `9e8de0b` · Handbeweise **nicht gegengelesen (C bis zur Gegenlese)**, Rechnungen B-r-Kandidaten mit zwei Programmen. Code: [`scripts/fernziel/aplus_heben/`](../../scripts/fernziel/aplus_heben/).

## Ergebnis

| Nr. | Aussage | Belegart | Bereich |
|---|---|---|---|
| 1 | **Lemma 1 (Einbettung genügt, μ statt 1).** Enthält eine Symbolschicht eines `CA(q⁴+d; 4, q+2, q)` alle Zeilen einer miquelschen Laguerre-Ebene `O` bis auf `r`, so gilt `(C(q+1,4) − μ)(d + r) ≥ μ(q⁴ − q³)`. Dabei ist `μ(q)` die kleinste Zahl von Viererspaltenmengen, auf denen ein Wort außerhalb von `O` mit einem Kreis übereinstimmt: `μ = 2, 5, 9` für q = 5, 7, 9. Mit `r = 0`: **d ≥ 77, 159, 262** statt Dots 34, 30, 28. | bewiesen (§1); μ rechnerisch mit zwei Programmen | q = 5, 7, 9 |
| 2 | **Satz B (Zweischicht ohne exakte Schicht).** Ist die Faser `W_ab` (Spalten 1, 2 gleich `(a, b)`) exakt, hat also `q²` Zeilen, und ist ihre affine Ebene desarguessch, so gilt `d ≥ (q−1)q² − (C(q,3) − 1)(e_a + e'_b)`. Dabei sind `e_a`, `e'_b` die Überschüsse der Schichten `a` in Spalte 1 und `b` in Spalte 2. | bewiesen (§2) | q ≥ 5 ungerade |
| 3 | **Folgerung.** **`CAN(4, 7, 5) ≥ 646`**, **`CAN(4, 9, 7) ≥ 2429`** (bisher 630, 2408). Für q = 9: `CAN(4, 11, 9) ≥ 6597` unter der Annahme, dass exakte Fasern desarguessche Ebenen tragen. Ohne diese Annahme bleibt es bei 6570. | bewiesen relativ zu Satz B und einer endlichen Gegenspieler-Rechnung (§2.3) | q = 5, 7; q = 9 bedingt |
| 4 | **c₀.** `c₀(q) ≤ 3` für alle q ≥ 4 (Konstruktion `O − r + 4` Nachbarn, für q = 5, 7, 9 mit beiden Verifiern geprüft). **`c₀(5) = 3`.** `c₀(3) ∈ {2, 3}`. Für q = 7, 9 gilt nur `1 ≤ c₀ ≤ 3`; die SAT-Läufe dazu blieben im Zeitbudget offen. | Konstruktion B-r-Kandidat; `c₀(5) ≥ 3` aus Reduktion (bewiesen) plus SAT mit zwei Programmen (B-r-Kandidat) | q = 3, 5, 7, 9 |
| 5 | **(c) Zweischicht mit eingebetteten OAs.** Enthalten Schichten zweier verschiedener Spalten je eine Laguerre-Ebene und hat eine der beiden Schichten Überschuss `≤ q − 1`, so gilt `N ≥ q⁴ + (q−1)q²`. | bewiesen (§4), mit de Bruijn–Erdős | q = 5, 7, 9 |

Der eigentliche Gewinn ist Satz B. Er braucht weder exakte noch eingebettete Schichten und ersetzt die Fallunterscheidung über c₀. Der c₀-Weg aus dem Auftrag ergäbe für q = 5 nur `d ≥ 15`. Für q = 7, 9 ergäbe er nichts über `d ≥ q` hinaus, solange c₀ offen ist.

| q | Satz A⁺ (Nr. 321) | Dot, eine eingebettete Schicht | Lemma 1, eine eingebettete Schicht | q·c₀ | Satz B | **neu** |
|---|---|---|---|---|---|---|
| 5 | 630 | 659 | 702 | 640 | 646 | **646** |
| 7 | 2408 | 2431 | 2560 | ≥ 2408 | 2429 | **2429** |
| 9 | 6570 | 6589 | 6823 | ≥ 6570 | 6597 (bedingt) | 6570 (6597 bedingt) |

Spalten 3 und 4 gelten nur im Fall „eine Schicht enthält eine Laguerre-Ebene“. Spalte 5 gilt nur im Fall „keine Schicht enthält eine“. Die neue Schranke ist das Minimum über beide Fälle, also Satz B, weil Satz B ohne Fallunterscheidung gilt.

## 0. Bezeichnungen

`A` ist ein `CA(N; 4, q+2, q)` mit `N = q⁴ + d`. Die Schicht eines Symbols `a` in Spalte `c` ist die Multimenge der Zeilen mit `a` in Spalte `c`, eingeschränkt auf die übrigen `q+1` Spalten. Sie ist ein `CA(q³ + e; 3, q+1, q)` mit `e ≥ 0`, und je Spalte ist die Summe der Überschüsse `d`. `O` ist der erweiterte RS-Code `[q+1, 3]` über `𝔽_q`: Polynome vom Grad `≤ 2` auf `𝔽_q ∪ {∞}`, das ist die miquelsche Laguerre-Ebene. Für q = 5, 7, 9 ist jede Laguerre-Ebene der Ordnung q miquelsch (Voraussetzung von Nr. 321; q = 5, 7 über Chen–Kaerlein, q = 9 Steinke 1992). Jedes `OA(q³; 3, q+1, q)` ist also bis auf Spalten- und Symbolumbenennung gleich `O`.

## 1. Lemma 1: „enthält“ genügt, und μ statt 1

**Antwort auf die Vorfrage.** Dots Abzählung braucht nur „enthält“. Sie liefert dann sogar `(C(q+1,4) − 1)d ≥ (q−1)q³`, also `d ≥ 36, 30, 28`. Die Zeilen außerhalb des eingebetteten OA sind `N − q³ = (q−1)q³ + d`, nicht nur `(q−1)q³`.

**Definition.** Für ein Wort `w ∈ [q]^{q+1}` sei `m(w)` die Zahl der 4-Mengen `S` von Spalten, auf denen `w|_S` mit einem Kreis von `O` übereinstimmt. Weil zwei Kreise an höchstens zwei Stellen übereinstimmen, hat jedes 4-Tupel auf `S` höchstens einen Kreis. Es ist `m(w) = Σ_c C(a_c(w), 4)`, wobei `a_c(w)` die Zahl der Übereinstimmungen mit dem Kreis `c` ist. `m` hängt nur von der Nebenklasse `w + O` ab. Sei `μ(q) = min_{w ∉ O} m(w)`. Dürs Überdeckungsradius `q − 3` heißt `μ ≥ 1`.

**Rechnung (§5, zwei Programme).** Histogramm von `m` über alle `q^{q−2}` Nebenklassen:

| q | C(q+1,4) | μ(q) | kleinste Werte von m (Anzahl Nebenklassen) |
|---|---|---|---|
| 3 | 1 | 0 | 0 (2), 1 (1) |
| 5 | 15 | **2** | 2 (60), 3 (40), 5 (24) |
| 7 | 70 | **5** | 5 (504), 7 (2016), 8 (2184) |
| 9 | 210 | **9** | 9 (640), 12 (80), 14 (11520) |

**Lemma 1.** Sei `L` die Schicht von `a` in Spalte `c`, `O'` eine Laguerre-Ebene auf den übrigen Spalten und `R = O' ∖ L` mit `r = |R|`. Dann gilt `(C(q+1,4) − μ)(d + r) ≥ μ(q⁴ − q³)`.

*Beweis.* Sei `O'' = O' ∩ L`. Das sind `q³ − r` Zeilen. Außerhalb von `O''` liegen `N − q³ + r` Zeilen von `A`. Fixiere eine 4-Menge `S` der übrigen Spalten. Die Kreise von `O'` haben auf `S` paarweise verschiedene Tupel. Für ein Tupel `τ` aus `O''_S` liegen `A_S(τ) − 1` Zeilen mit Tupel `τ` außerhalb von `O''`. Für `τ` aus `R_S` sind es `A_S(τ) = (A_S(τ) − 1) + 1`. Die Summe von `A_S(τ) − 1` über alle `τ` ist `N − q⁴ = d`, denn `A` deckt jedes 4-Tupel. Also gilt `Σ_{w ∉ O''} [w_S ∈ O'_S] ≤ d + r`. Summiert über `S` folgt `Σ_{w ∉ O''} m(w) ≤ C(q+1,4)(d + r)`. Jedes `m(w)` ist mindestens μ, und für `w ∈ O'` gilt `m(w) = C(q+1,4) ≥ μ`. Also `μ(q⁴ − q³ + d + r) ≤ C(q+1,4)(d + r)`. `□`

Mit `r = 0` folgt `d ≥ ⌈μ(q⁴−q³)/(C(q+1,4)−μ)⌉ = ⌈1000/13⌉, ⌈10290/65⌉, ⌈52488/201⌉ = 77, 159, 262`. Die Form mit `r` zeigt außerdem: Jede Schicht, der nur wenige Kreise einer Laguerre-Ebene fehlen, erzwingt fast dieselbe Schranke.

## 2. Satz B: Zweischichtschranke ohne exakte Schichten

### 2.1 Aussage und Beweis

Seien Spalten 1, 2 und Symbole `a`, `b` gewählt, `P'` die übrigen `q` Spalten und `W = W_ab` die Zeilen mit `(a, b)` auf den Spalten 1, 2. Es gilt `|W| ≥ q²`. Sei `n_a = q³ + e_a` die Zahl der Zeilen mit `a` in Spalte 1 und `n'_b = q³ + e'_b` die mit `b` in Spalte 2.

**Satz B.** Sei `q ≥ 5` ungerade, `|W| = q²`, und die unten definierte affine Ebene `𝔄_W` sei desarguessch (für q = 5, 7 immer). Dann gilt

`d ≥ (q−1)q² + e_a + e'_b − |Bad₁| − |Bad₂| ≥ (q−1)q² − (C(q,3) − 1)(e_a + e'_b).`

*Beweis.*
1. *Ebene.* Bei `|W| = q²` ist `W|_{P'}` ein `OA(q²; 2, q, q)`: Jedes Paar-Tupel auf `P'` kommt höchstens einmal vor, weil `A` die 4-Tupel mit `(a, b)` deckt und es nur `q²` Zeilen gibt. Punkte `P' × [q]`, Geraden die Graphen der Zeilen von `W` und die `q` Senkrechten bilden eine affine Ebene `𝔄_W` der Ordnung q. Ist sie desarguessch, wählt man Koordinaten wie in Satz A (Nr. 320): Die Senkrechten werden `x = const`, die Graphen genau alle `y = mx + k`.
2. *Familien.* Familie 1 sind die Zeilen mit `a` in Spalte 1 und nicht `b` in Spalte 2: `q³ + e_a − q²` Stück. Familie 2 entsprechend mit `b` in Spalte 2 und nicht `a` in Spalte 1. Eine Zeile `c` einer Familie heiße *gut*, wenn sie mit jedem `w ∈ W` an höchstens zwei Spalten von `P'` übereinstimmt. Dann ist ihr Graph über `P'` zusammen mit dem Fernpunkt `V` der Senkrechten ein `(q+1)`-Bogen. Nach Segre ist er ein Kegelschnitt durch `V` mit Tangente `ℓ_∞`, also eine Parabel `ux² + vx + w`, `u ≠ 0` (wörtlich wie in Satz A).
3. *Viererspalten.* Fixiere 4 Spalten `S ⊆ P'` (es gilt `q ≥ 5`). Genau `q³` Tupel auf `S` sind quadratisch, also durch ein Polynom vom Grad `≤ 2` interpolierbar. Die Zeilen von `W` und die guten Zeilen liefern nur quadratische Tupel. Die `q⁴ − q³` übrigen brauchen andere Zeilen. Diese drei Zeilenmengen sind disjunkt, also gilt `N ≥ q² + |Good₁| + |Good₂| + q⁴ − q³`. Mit `|Good_i| = |Fam_i| − |Bad_i|` folgt die erste Ungleichung.
4. *Schlechte Zeilen.* Sei `c ∈ Bad₁`. Dann gibt es `w ∈ W` und 3 Spalten `T ⊆ P'` mit `c_T = w_T`. Ordne `c` dem Paar `(T, w_T)` zu. In der Schicht `G_a` (Spalte 1 gleich `a`, ein `CA(q³ + e_a; 3, q+1, q)`) kommt `w_T` dann mindestens zweimal vor. Die Zeilen von `W` haben auf `T` paarweise verschiedene Tupel. Also werden `T` höchstens so viele Zeilen zugeordnet, wie `G_a` auf `T` Überschuss hat, und das sind genau `e_a`. Es folgt `|Bad₁| ≤ C(q,3)·e_a`, ebenso `|Bad₂| ≤ C(q,3)·e'_b`. `□`

Bei `e_a = e'_b = 0` ist das genau die Zweischichtschranke aus Satz A⁺.

### 2.2 Wahl von (a, b)

Die Faserüberschüsse `E_ab = |W_ab| − q² ≥ 0` haben die Zeilensummen `e_a` und die Spaltensummen `e'_b`. Höchstens `d` Paare sind nicht exakt. Satz B braucht ein exaktes Paar mit kleinem `e_a + e'_b`. Der Gegenspieler wählt `e`, `e'` (Summe je `d`) und `E`. Er gewinnt bei `d`, wenn jedes Paar mit `e_a + e'_b < s_min(d) = ⌈((q−1)q² − d)/(C(q,3) − 1)⌉` ein `E_ab ≥ 1` trägt. Weil `E` keine Obergrenzen hat, ist das genau dann möglich, wenn jede Zeile `a` mindestens so viel Masse `e_a` hat, wie sie solche billigen Paare enthält, und ebenso jede Spalte `b`. Das ist ein Transportproblem mit Untergrenzen 1. Gewinnt er nicht, liefert Satz B ein `d' > d`, also einen Widerspruch.

### 2.3 Rechnung (`satz_b_bound.py`, vollständige Aufzählung der Partitionen)

| q | C(q,3) − 1 | kleinstes d, bei dem der Gegenspieler gewinnt | Schranke |
|---|---|---|---|
| 5 | 9 | 21 | `CAN(4,7,5) ≥ 646` |
| 7 | 34 | 28 | `CAN(4,9,7) ≥ 2429` |
| 9 | 83 | 36 | `CAN(4,11,9) ≥ 6597`, falls die exakte Faser desarguessch ist |

Bei q = 9 kann `𝔄_W` eine der drei nicht-desarguesschen Ebenen der Ordnung 9 sein. Dann fehlt Segre. Unbedingt gilt für q = 9: Enthält irgendeine Schicht eine Laguerre-Ebene (insbesondere bei einem exakten Symbol), so folgt `d ≥ 262` (Lemma 1). Sonst bleibt `d ≥ 9·c₀(9) ≥ 9`, also Nr. 321.

**Kontrolle.** `check_satz_b.py --raw` prüft den Segre-Schritt K1/K3 an 80 bzw. 150 exakten Fasern von RS-Daten mit einer siebten Spalte. Geprüft wird, dass `W ∪ Good₁ ∪ Good₂` auf jeder 4-Menge `S ⊆ P'` höchstens `q³` Tupel hat: erfüllt. Das ist eine schwache Kontrolle. Ein echtes `CA(N; 4, 7, 5)` mit exakten Fasern lag nicht vor. Das gierig ergänzte Testarray (`N = 1196`) hat keine.

## 3. c₀: Phantome der Stärke 3 auf q+1 Spalten

`c₀(q)` ist der kleinste Überschuss `e`, für den ein `CA(q³+e; 3, q+1, q)` ohne eingebettetes `OA(q³; 3, q+1, q)` existiert.

**Zu Nr. 286–307.** Sie beantworten die Frage nicht direkt. Dort sind die Schichten `S ⊆ [q]^q` von der Stärke `q − 2`, also „MDS-Code mit Abstand 3 plus c Zeilen“. Hier geht es um Stärke 3 auf `q+1` Spalten, also Abstand `q − 1`. Beides fällt nur bei q = 4 zusammen. Übertragen lassen sich die Mechanismen: das gemeinsame Phantomwort bei `c = 1` (Nr. 286, hier Lemma 2) und das Korrekturmuster (Nr. 287, hier für `e = 2`). Bei `e = 3` ist das Korrekturmuster im Allgemeinen nur noch eine *vorzeichenbehaftete* Multimenge (Bemerkung 5).

**Lemma 2 (Phantomwort, bewiesen).** Sei `L` ein `CA(q³+1; t, k, q)` mit `k ≥ t + 1`. Dann gibt es ein Wort `x`, dessen `t`-Projektionen genau die doppelten Tupel sind. `L` enthält genau dann ein OA, wenn `x` eine Zeile ist.
*Beweis.* Für jede Spaltenmenge `Q` mit `|Q| = t − 1` hat genau ein Wert eine Faser der Größe `q + 1`, alle anderen haben `q`. Das doppelte Tupel auf `T ⊃ Q` setzt diesen Wert fort. Diese Werte sind auf Durchschnitten verträglich, das ergibt `x`. Ist `x` eine Zeile, ist `L − x` ein OA. Ist umgekehrt `L = O + y`, so sind die doppelten Tupel die von `y`, also `y = x`. `□`

**Lemma 3 (Ableitung, bewiesen).** Ist `L` ein Phantom (`t = 3`, `e = 1`, `x` keine Zeile), so ist für jede Spalte `i` die Schicht von `x_i` ein `CA(q²+1; 2, q, q)` mit Phantom `x|_{[q+1]∖i}`. Für jedes `α ≠ x_i` ist die Schicht von `α` ein exaktes `OA(q²; 2, q, q)`.

**Lemma 4 (Abstieg, bewiesen).** Ein Phantom der Stärke 2 auf `k ≥ 5` Spalten liefert durch Streichen einer Spalte eines auf `k − 1` Spalten. Ein Doppelphantom (Nulltupel dreimal, `x` keine Zeile) auf `k ≥ 4` Spalten liefert ein Doppelphantom oder ein Phantom auf `k − 1` Spalten.
*Beweis.* Sei `c_p` die Zahl der Zeilen, die außer in Spalte `p` mit `x` übereinstimmen. Beim Streichen von `p` mit `c_p = 0` bleibt `x` Phantom. Wäre `c_p ≥ 1` für alle `p`, so läge jedes Paar in `k − 2 ≤ 2` solchen Übereinstimmungsmengen, also `k ≤ 4`. Beim Doppelphantom: `c_p ≤ 1` für ein `p`, sonst `2(k−2) ≤ 3`. Bei `c_p = 1` entfernt man diese Zeile und erhält ein Phantom. `□`

**Lemma 5 (e = 2, bewiesen).** Jedes `CA(q³+2; 3, q+1, q)` hat ein Korrekturmuster `{u, v}`. Die Überschussfamilien `E_i`, `E_ij`, `E_T` sind projektionsverträglich, und die Paare über Spalten mit `|E_i| = 2` verschiedenen Symbolen tragen ein konsistentes Vorzeichen. Kein OA eingebettet heißt: Entweder fehlt ein Musterwort `u` mit `u_i ≠ v_i` für ein `i` (dann ist die Schicht von `u_i` ein Phantom der Stärke 2 auf q Spalten), oder `u = v` kommt höchstens einmal vor (dann folgt ein Phantom mit `e = 1` oder ein Doppelphantom der Stärke 2 auf q Spalten).

**Folgerung.** Gibt es weder Phantome noch Doppelphantome der Stärke 2 auf 5 Spalten, so gilt `c₀ ≥ 3` (für `q ≥ 5`, Lemmas 2–5).

**Rechnungen (B-r-Kandidat).** Normierung (zulässig): Die `q` Zeilen mit `1` in Spalte 0 stimmen sonst nirgends überein. Durch Symbolumbenennung je Spalte, die `x = 0` festhält, wird ihre Permutation in Spalte `l` zur Identität oder zu einer Transposition `(0 r_l)`. Die Vertreter von `(r_l)` unter Umbenennung und Spaltentausch liefert `patterns.py`.

| Instanz | Programm 1 (`phantom_grid_sat.py`, Gitter, CaDiCaL 1.5.3) | Programm 2 (`phantom_words_sat.py`, Wörter, Glucose 4) |
|---|---|---|
| Positivkontrolle: Phantom t = 2, k = 3, q = 3 | SAT | SAT |
| Positivkontrolle: Doppelphantom t = 2, k = 3, q = 4 bzw. 5 | SAT | SAT (q = 5) |
| Positivkontrolle: Phantom t = 2, k = 4, q = 7 | SAT (alle 4 Muster) | – |
| Phantom t = 2, k = 5, q = 5 (7 Muster) | UNSAT | UNSAT |
| Doppelphantom t = 2, k = 5, q = 5 (7 Muster) | UNSAT | UNSAT |
| Phantom t = 3, k = 5, q = 5, direkt | UNSAT | – |
| Phantom t = 3, k = 4, q = 3, direkt | UNSAT | – |
| Phantom t = 2, k = 5, q = 7 | **offen** (4 Muster je > 10 min) | – |
| Phantom t = 3, k = 5, q = 7 | **offen** (4 Muster, Zeitlimit 20 min) | – |

Explorativ: Sechs zufällige 4-Spalten-Phantome für q = 7 ließen sich nie auf 5 Spalten erweitern (je UNSAT, etwa 30 s). Das spricht für `c₀(7) ≥ 2`, ist aber kein Beleg. DRAT-Beweise wurden für q = 5 erzeugt, die Prüfung mit `drat-trim` ist **nicht erfolgt**. Als Ersatz dient das zweite Programm.

**Konstruktion (c₀ ≤ 3, bewiesen und gerechnet).** `L = (O ∖ {0}) + {y_0, …, y_3}` mit `y_j = 0` bis auf `1` an Stelle `j`. Die Agreement-Mengen `[q+1] ∖ {j}` überdecken jedes Tripel. `L` ist ein `CA(q³+3; 3, q+1, q)`. Jede Zeile von `O ∖ {0}` hat ein privates Tripel, denn ein `y_j` stimmt mit ihr an höchstens drei Stellen überein. Sie liegt also in jedem eingebetteten OA, und `(O ∖ {0}) + y_j` ist kein OA. Für q = 5, 7, 9 ist `L` mit `ca_verify` und `verify_independent.py` geprüft:

| q | N | SHA-256 der Datei (`construct_e3.py`) |
|---|---|---|
| 5 | 128 | `678dacf1666000dead210cd39f4017ad84499cd2e32f43f3a9de9e863af3b373` |
| 7 | 346 | `3caf0a185d6fdee283135e193e61d88e2b0cff6335492393857f15a341f3dc6f` |
| 9 | 732 | `2fe9a37c62cc903efa24fdfcb7dde38eb9b24fa6666cdf3649161dc4413535a1` |

Diese Arrays sind keine Kandidaten für Tabellen, denn `CAN(3, q+1, q) = q³`. Sie liegen deshalb nicht in `results/`.

**Bemerkung 5 (bewiesen).** Für dieses `L` gibt es kein nichtnegatives Korrekturmuster aus drei Wörtern. Auf jedem Paar `{i, j} ⊆ {0, 1, 2, 3}` müssten die Musterwörter `(1,0), (0,1), (0,0)` tragen. Dann hätten vier Spalten paarweise verschiedene Träger unter drei Wörtern. Das vorzeichenbehaftete Muster ist `y_0 + y_1 + y_2 + y_3 − 0`.

**c₀(3).** Phantom `e = 1` direkt ausgeschlossen (t = 3, k = 4, UNSAT). Die Konstruktion gibt `≤ 3` (geprüft). Der Fall `e = 2` ist nicht gerechnet, denn die Reduktion versagt, weil für q = 3 Phantome der Stärke 2 auf 3 Spalten existieren. Also `c₀(3) ∈ {2, 3}`.

**Einordnung.** Auch mit `c₀(q) = 3` ergäbe der c₀-Weg nur `d ≥ 3q = 15, 21, 27`. Satz B ist für q = 5, 7 stärker. Für q = 9 wäre ein Ausschluss von `e = 1` (`c₀(9) ≥ 2`) der billigste unbedingte Fortschritt: `d ≥ 18`.

## 4. (c) Zwei Spalten mit eingebettetem OA

**Satz C (bewiesen).** Enthalte die Schicht `G` von `a` in Spalte 1 eine Laguerre-Ebene `G₀` und die Schicht `G'` von `b` in Spalte 2 eine Laguerre-Ebene `G₀'`. Sei `min(e_a, e'_b) ≤ q − 1`. Dann gilt `N ≥ q⁴ + (q−1)q²`.

*Beweis.* Sei `N₀ = G₀ ∩ {Spalte 2 = b}` und `N₀' = G₀' ∩ {Spalte 1 = a}`, je `q²` Zeilen aus `W_ab`. Zeilen von `W_ab` außerhalb von `G₀'` liegen in `G' ∖ G₀'`, also gilt `|N₀ ∖ N₀'| ≤ e'_b`, ebenso `≤ e_a`. Beide sind auf `P'` ein `OA(q²; 2, q, q)`. Angenommen, sie sind verschieden, und `r' ∈ N₀' ∖ N₀`. Jedes Paar-Tupel von `r'` liegt in genau einer Zeile von `N₀`, und diese liegt nicht in `N₀'`. Die Übereinstimmungsmengen von `r'` mit diesen Zeilen bilden einen linearen Raum auf `q` Punkten, der nicht aus einer Geraden besteht. Nach de Bruijn–Erdős hat er mindestens `q` Geraden, also gilt `|N₀ ∖ N₀'| ≥ q`. Widerspruch, also `N₀ = N₀' =: N`. Ab hier verläuft der Beweis wie in Satz A⁺. `N` ist die Ableitung einer miquelschen Ebene, also desarguessch. `G₀ ∖ N` und `G₀' ∖ N` sind Parabeln, weil zwei Kreise derselben Ebene höchstens zwei Stellen teilen. Auf 4 Spalten tragen `G₀ ∪ G₀'` (mindestens `2q³ − q²` Zeilen) nur quadratische Tupel. `□`

Sind beide Überschüsse `≥ q`, kann `N₀ ≠ N₀'` sein. Dann gilt nur Lemma 1 (`d ≥ 77, 159, 262`). Für `q = 5` ist das kleiner als `(q−1)q² = 100`.

## 5. Rechnungen, Reproduktion, Gates

- `mu.c` (Dualvektoren der Gewicht-4-Wörter, Nebenklassenvertreter null auf den Positionen 0, 1, 2) und `mu_check.py` (Lagrange-Interpolation, Vertreter null auf den drei letzten Positionen, numpy). Die Histogramme sind für q = 3, 5, 7, 9 identisch.
- `phantom_grid_sat.py`, `phantom_words_sat.py`, `patterns.py`: §3.
- `construct_e3.py`: Konstruktion und Rechenbeweis „kein eingebettetes OA“.
- `satz_b_bound.py`: Gegenspieler aus §2.2, vollständige Aufzählung.
- `check_satz_b.py`: Kontrolle K1/K3.
- `run_all.sh` erzeugt `output.txt`, ohne Zeitangaben. `SHA256SUMS` deckt alle Dateien.
- Hardware: Cloud-Container, 4 Kerne. Rechenzeit insgesamt etwa 3 Kernstunden, rund 1,7 Stunden Wanduhr. Davon entfallen etwa 2 Kernstunden auf die erfolglosen q = 7-SAT-Läufe (§3). `run_all.sh` braucht etwa 10 Minuten.
- Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. `verifiers/ca_verify` nur lokal kompiliert, nicht eingecheckt.
- Nicht geändert: `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`. Ein Eintrag in RUN_LOG fehlt deshalb noch; er ist bei der Abnahme nachzutragen.

## 6. Offen und nächste Schritte

1. Gegenlese von Lemma 1, Satz B (insbesondere Schritt 4 und die Gegenspieler-Reduktion §2.2), Satz C und Lemmas 2–5.
2. `drat-trim` auf die q = 5-Instanzen. Die Beweisdateien erzeugt `phantom_grid_sat.py --drat`.
3. q = 9 unbedingt machen. Dafür braucht Satz B Ovalzählungen in den Ebenen der Ordnung 9 (Hall, dual Hall, Hughes): Wie viele Ovale durch `V` mit Tangente `ℓ_∞` gibt es, und wie viele 4-Tupel erzeugen sie zusammen mit den Geraden? Alternativ `c₀(9) ≥ 2` durch Ausschluss der Phantome der Stärke 2 auf 5 Spalten.
4. Satz B schärfen. Die Abschätzung `|Bad₁| ≤ C(q,3)e_a` ist grob, denn jede schlechte Zeile verbraucht Überschuss auf allen Tripeln ihrer Übereinstimmungsmenge. Eine Verbindung mit Lemma 1 (Zeilen außerhalb der Familien haben `m ≥ μ`) liegt nahe.
