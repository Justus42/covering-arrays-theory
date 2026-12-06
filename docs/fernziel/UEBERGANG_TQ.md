# UEBERGANG-TQ: Übergangszone `t = q`, `k = q + 2`

- Datum 06.12.2026, ein Durchgang nach [`AUFTRAG_UEBERGANG_TQ.md`](AUFTRAG_UEBERGANG_TQ.md). Ausführung Claude Code; schwere Rechnungen an zwei Subagenten (Job R: Rang-Arrays, Job K: Kern-Fourier). Skripte unter `scripts/fernziel/uebergang/`, Ausgaben unter `docs/fernziel/uebergang/`.
- **Ergebnis: kein tragfähiger Mechanismus**, weder (U) noch (O). Acht Ideen, keine besteht den Zeugenfilter. Ausgearbeitet wird keine; §3 enthält nur die Rechnungen, mit denen die Ideen ausscheiden (Status C, nicht gegengelesen).
- Belegart: Herleitungen C; Rechnungen exakt (Bruchrechnung, vollständige Aufzählung) bzw. Stichprobe mit festem Seed; Rang-Arrays mit beiden Prüfern (`ca_verify`, `verify_independent.py`) samt Negativkontrolle. Keine Tabellensuche, kein SDP.

Bezeichnungen wie in R3/K3D: `n = t + 2 = q + 2`, `B = q^t`, `J = C(n,2)`, `A ⊂ [q]^n` trifft jede Koordinaten-2-Fläche, `d = |A| − B = Δ`, `D(w)` = Zahl der Richtungen, in denen die Gerade durch `w ∉ A` die Menge `A` trifft, `C = Σ_{w∉A} C(D,2)`, `open = Σ_{w∉A} C(D,2)(n−D)` (offene Kreuzungen), `L = qJd − C` (Verlust gegen die Sättigung). B2-Kette: Symbolschnitt `M = q^{t−1} + e`, `e ≤ x/q`, Ladung `N − M − H ≤ (q+1)x`, Lochterm `H`.

## 1. Gate 1: Wo der Faktor `q` verloren geht, und was nicht schon da ist

Ziel in `Δ`: (U) `Δ(q, q+2, q) ≥ ω(q^{q−2})` für alle Arrays; (O) ein Array außerhalb der vollen Rangklasse mit `Δ = o(q^{q−1})`.

Stand: B2 gibt `(2 − o(1)) q^{t−2}`, die Rang-Konstruktion `(3 + O(1/q)) q^{t−1}` (Tabelle 1 in `formeln_tq.txt`: `E[d]/q^{q−1}` fällt von 4,15 bei `q = 8` auf 3,055 bei `q = 129`). Die Lücke ist genau ein Faktor `q`, und sie sitzt an einer Stelle: Im B2-Lochlemma `H ≤ q^u − (1+uσ)M + J[qe − P(e)]` ist bei `t = q` der Lochterm von der Ordnung `(Jq − q²)e`, also um `q` größer als bei `t ≥ 2q − 2`; die Kette gibt dann nur `x ≳ q^{t−1}/q`. Jeder Mechanismus muss also entweder **das Lochbudget der Symbolschnitte** um einen Faktor `ω(1)` verbessern oder den Symbolschnitt umgehen.

Was es schon gibt und was als neuer Input zählt:

| Werkzeug | Was es bei `t = q` leistet | Grenze |
|---|---|---|
| B2 (Manuskript, Anhang) | `(2 − o(1)) q^{t−2}`, exakt 22, 170, 25095 für `q = 4, 5, 7` | linear im Bush-Defizit `u − q`; bei `u = q + 1` Faktor `q` im Lochterm |
| D1/D2 (R3-DIAG) | `δ_t` monoton, Symbolschnitt | überträgt nur nach oben in `t` |
| K3D | `open ≤ 120(n−2)(qJd − C)`, exakte Sättigung `D ∈ {0,1,n}` | nur Konstante: `γ ≥ (121/120)/q`; bei `t = q` keine Aussage |
| TB-SDP | LP-Stufe 0,53 / 0,49 / 0,44 (`q = 3, 4, 5`, in `x/q^{t−2}`), SDP = B2 | fallend in `q` |
| R2-LOCH (M1) | lineare/konkave Lochbudgets höchstens `(2e+o(1)) q^{t−2}` in R2 | Rang-Arrays: `E[H] = q^{t+2}/e` |

Neu in diesem Durchgang sind nur vier Rechnungen: das Strukturlemma für Rang-Arrays mit `r = 2` (§3.1), die Rate offener Kreuzungen echter Rang-Arrays bei `t = q` (§3.2), die Lochbudget-Grenze **auf Symbolschnitten bei `t = q`** (M1 war nur für Punktierungen in R2 gerechnet, §3.4) und die Kern-Fourier-Schranke (§3.5). Keine davon liefert einen Mechanismus; sie begrenzen die Wege.

## 2. Ideentabelle (ein Filterdurchgang)

| # | Idee | Seite | Mechanismus | neuer Input gegen B2/D1/D2/K3D/TB-SDP/R2-LOCH | Urteil | Zeuge / Grenze | Skript |
|---:|---|---|---|---|---|---|---|
| 1 | SCHNITT-LOCH | U | Lochbudget `H ≤ Φ(e)` auf den `q` Symbolschnitten verschärfen, B2-Kette sonst gleich | Lochzahl der Schnitte echter Rang-Arrays bei `t = q` (M1 nur für R2-Punktierungen) | **verworfen** | Schnitte von Rang-Arrays sind Rang-Arrays mit `m = q+1` Spalten; `E[H] ≈ q^{t+1}/e` bei `E[e] ≈ 3q^{t−2}`; jedes Budget mit `Φ(e)/e` nicht wachsend gibt höchstens `x₁ ≈ (3e + o(1)) q^{t−2}` (§3.4) | `formeln_tq.py`, `rang_tq.py` |
| 2 | ALLE-SCHNITTE / ISOLATION | U | alle `q` Schnitte einer Spalte gemeinsam; bei `x = o(q^{t−1})` sind fast alle (Spalte, Symbol, Zeile) isoliert, also lokal MDS | Zählung `nicht isoliert ≤ (q+1)x` | **verworfen** (nur Umformulierung) | lokale MDS-Struktur widerspricht nichts; Ziel wird gleichwertig zu „Bush-Stabilität“ (§3.6) | — |
| 3 | DELSARTE-BUSH | U | LP/SDP über Gewichts-/Distanzverteilung | — | **verworfen** (Gate 3, nicht gerechnet) | TB-SDP: LP-Stufe `0,53 → 0,49 → 0,44`, fallend; SDP gleich B2 | — |
| 4 | OFFENE-KREUZUNG | U | D9 + lineares Lemma `open ≤ K·L` mit `K` unabhängig von `n`; `K ≤ 2` gäbe `Ω(q^{t−1})` | Rate `κ(q) = E[open]/E[L]` echter Rang-Arrays bei `n = q+2` | **verworfen** | `κ(q) = (n−2)/2 · (1 − O(1/q))` (0,494 q bei `q = 128`); für `q ≥ 8` gibt es Rang-Arrays mit `open > 2L`; jedes lineare Lemma, das Rang-Arrays erfüllen, gibt höchstens `d ≈ 5,9 q^{t−2}` (§3.2) | `formeln_tq.py`, `methodengrenze_tq.py`, `rang_tq.py` |
| 5 | KERN-FOURIER | U | Fourier auf dem Kern `K = {Σa = 0} ⊂ G^{q+1}`: jeder Charakter ist auf einer Richtung `D_ij` trivial | Pigeonhole in `Ĝ` (q+1 Koordinaten, q Werte) | **verworfen** | Klassenschranke `⌈(q−1)q^{q−1}/C(q+1,2)⌉ ≈ 2q^{t−2}` = B2-Niveau (20 gegen 22 bei `q = 4`, 167 gegen 170 bei `q = 5`); Gleichheit bei LIN1 exakt (§3.5) | `kern_fourier.py` |
| 6 | SÄTTIGUNG-TQ | U | exakt sättigende Arrays (`C = qJd`) | **keiner**: Spezialisierung von K3D-0c/K3D-4 auf `n = q+2` | **verworfen** | gibt `d ≥ (q−1)q^t/(q+1)²`, betrifft aber nur `L = 0`; Rang-Arrays haben `L ≈ 2Jq^t`, `κ ≈ q/2` (§3.3) | `methodengrenze_tq.py` |
| 7 | AUSDÜNNEN | O | Rang-Array (`r = 2`) ausdünnen: Zeilen streichen, solange alle 2-Flächen getroffen bleiben; Ergebnis liegt außerhalb der vollen Rangklasse | Streichbarkeit in echten Rang-Arrays | siehe §3.7 | | `rang_tq.py` |
| 8 | FUSION / LIFT / SUMMENFASER | O | bekannte Bauarten außerhalb der Rangklasse | — | **verworfen** | Fusion `Θ(q^t)`, LIN-2D-Lift `q^{t−1/2}`, permutationsinvariante Bauarten (D8) `δ ≥ 1 − O(1/√q)` bei `n = q+2` | — |

Gate 4: Keine Idee besteht den Filter, daher keine Ausarbeitung.

## 3. Die Filterrechnungen (Status C)

### 3.1 Strukturlemma für Rang-Arrays mit `r = 2`

Rang-Konstruktion (O4/RA1, `r = 2`): `q = s + 1`, Symbole = Punkte von `PG(1, s)` mit Vertretern `u_α`, zufällige lineare Abbildungen `T_i: K² → K^{n+1}`, `A_T = {w : rank(T_1u_{w_1}, …, T_nu_{w_n}) < n}`.

**Lemma.** Sei `w ∉ A`, `x_i = T_iu_{w_i}` (linear unabhängig), `X = span(x_i)` (Hyperebene in `K^{n+1}`). In Richtung `b` ist die Gerade durch `w` die Menge `{w' : w'_i = w_i (i ≠ b)}`; ihr Punkt mit Symbol `β ≠ w_b` liegt in `A` genau dann, wenn `T_bu_β ∈ span(x_i : i ≠ b)`. Da `T_bu_β` für `β ≠ w_b` die Gerade `{λx_b + μy_b}` durchläuft (`y_b = T_bu'` für einen festen zweiten Basisvektor `u'`), trifft die Gerade `A` genau dann, wenn `y_b ∈ X`, und dann in genau einem Punkt.

Folgerungen: (i) Jede Gerade außerhalb trägt höchstens einen Punkt von `A` (in den Läufen: `lines_outside_with_ge2_Apoints = 0`). (ii) Für zufälliges `T` ist `D(w) | w ∉ A ~ Bin(n, 1/s)`. (iii) Mit `π_n = ∏_{h=2}^{n+1}(1 − s^{−h})`:
`E[N] = q^n(1 − π_n)`, `E[C] = q^nπ_nJ/s²`, `E[open] = q^nπ_nJ(n−2)(1 − 1/s)/s²`, `E[L] = qJ·E[d] − E[C]`.
Geprüft in `rang_tq.txt` an allen Außenpunkten (vollständige Aufzählung `q = 3..6`, Stichprobe `q = 8, 9`).

### 3.2 Offene Kreuzungen (Idee 4)

K3D-1: `open ≤ 120(n−2)·L`. Frage: lässt sich der Faktor `n − 2` bei `t = q` durch eine Konstante ersetzen? Mit einem Lemma `open ≤ K·L` gibt die D9-Kette (Multiplikator `λ_K = max_{2≤D≤n} 2K/(D(K+n−D))`)

`d ≥ d*(K) = (q−1)B(n−q−1) / (n − 1 + λ_K qJ)`,

und diese Schranke ist scharf für die Kette (Gradprofil mit Graden 1 und `D*`, geprüft in `methodengrenze_tq.txt`, Spalte `checks`). Werte in `d*/q^{t−2}` bei `n = q + 2` (Auszug):

| `q` | `κ(q)` | `K = 0` (in `q^{t−1}`) | `K = 2` | `K = κ(q)` | `K = 120(n−2)` | `K = ∞` (D9) |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 3,04 | 0,691 | 5,53 | 4,15 | 1,224 | 1,214 |
| 9 | 3,56 | 0,720 | 6,48 | 4,31 | 1,294 | 1,283 |
| 17 | 7,65 | 0,840 | 14,27 | 5,02 | 1,594 | 1,581 |
| 65 | 31,72 | 0,955 | 62,08 | 5,73 | 1,896 | 1,881 |
| 129 | 63,74 | 0,977 | 126,04 | 5,86 | 1,955 | 1,939 |

`κ(q) = E[open]/E[L]` der Rang-Arrays: `κ/((n−2)/2)` = 0,76, 0,79, 0,90, 0,976, 0,988 für `q = 8, 9, 17, 65, 129`, unabhängig davon, ob `n = q+2`, `2q` oder `4q` (Tabelle 2). Da `E[open − K·L] > 0` für `K < κ(q)`, gibt es zu jedem solchen `K` ein Rang-Array mit `open > K·L`. Also:

- `K ≤ 2` würde `d ≥ (1 − o(1)) q^{t−1}` geben, ist aber für `q ≥ 8` an Rang-Arrays falsch.
- Jedes lineare Lemma, das alle Rang-Arrays erfüllen, hat `K ≥ κ(q) ≈ q/2` und gibt höchstens `d*(κ) → ≈ 6 q^{t−2}` (Grenzwert von `λ_κ ≈ 1/3` statt `1`).
- Der Faktor `n − 2` in K3D-1 ist der Ordnung nach scharf.

Zeugen an echten Arrays: `rang_tq.txt` (§3.7-Tabelle) zählt `open`, `L` und `open/L` je Array.

### 3.3 Exakte Sättigung (Idee 6)

Bei `C = qJd` gilt nach K3D-1 `open = 0`, also `D ∈ {0, 1, n}` (das ist K3D-0c/K3D-4). Zählung: `T₀ = n((q−1)B − d) ≤ V + (n−1)·#{D = n}`, `#{D = n}·C(n,2) ≤ qJd` ergibt bei `n = q+2` `d ≥ (q−1)q^t/(q+1)²` (`methodengrenze_tq.txt`, Spalte `K = 0`). Kein neuer Input; der Satz trifft nur Arrays mit `L = 0`. Rang-Arrays haben `L ≈ 2Jq^t`.

### 3.4 Lochbudget der Symbolschnitte (Idee 1)

Für ein Rang-Array mit `r = 2` bei `t = q` ist der Symbolschnitt „Spalte `c` hat Symbol `α`“ (bei `T_cu_α ≠ 0`) nach Quotientenbildung `K^{n+1}/⟨T_cu_α⟩ ≅ K^n` wieder ein Rang-Array mit `m = q + 1` Spalten in `K^n`. Ein Loch ist ein Wort mit unabhängigen `x'_i` und `y'_b ∉ X'` für alle `b`:

`E[H] = q^mπ_m(1 − 1/s)^m ≈ q^{t+1}/e`, `E[e] = q^m(1 − π_m) − q^{m−2} ≈ 3q^{t−2}`, `ρ* = E[H]/E[e] ≈ q³/(3e)`.

Methodengrenze: Ist `Φ` ein gültiges Lochbudget (`H ≤ Φ(e)` für alle Schnitte) mit `Φ(e)/e` nicht wachsend, so liefert die B2-Kette `q^t − q^{t−1} ≤ qx + e + Φ(e)` höchstens `x₁ = (q^t − q^{t−1})/(q + ρ*/q)`; `x₁/q^{q−2}` = 4,76, 5,06, 6,33, 7,63, 7,89 für `q = 8, 9, 17, 65, 129`, Grenzwert `3e ≈ 8,15` (Tabelle 1). Begründung: Wähle `ρ < ρ*(1 − (e/q)(1+ε))`; dann ist `E[(H − ρe)·1{H ≥ q^t}] > 0`, also gibt es einen Schnitt mit `H ≥ ρe` und `H ≥ q^t`, und beide Fälle (`e' ≥ x₁/q` bzw. `e' < x₁/q`) schließen `x₀ > x₁` aus. B2 selbst nutzt ein Budget der Steigung `≈ q³/2`, also bis auf den Faktor `3e/2` an der Grenze.

Fazit: Kein lineares oder konkaves Lochbudget überwindet bei `t = q` die Ordnung `q^{t−2}`; das ist das Gegenstück zu M1 auf der Diagonalen.

### 3.5 Kern-Fourier (Idee 5)

`G` abelsch, `|G| = q`, `K = {a ∈ G^{q+1} : Σa = 0}` (das Bush-Array, `|K| = q^q`), Geraden in Richtung `{i,j}` sind die Nebenklassen von `D_ij = {g(e_i − e_j)}`. Für eine Färbung `f: K → G` (das neue Symbol der Spalte `q + 2`) ist `E = Σ_{i<j} Σ_L C(L)` die Zahl gleichfarbiger Paare auf Geraden, `U` die Zahl der fehlenden Paare.

Jeder Charakter `ψ = (ψ_1, …, ψ_{q+1})` von `K` hat zwei gleiche Komponenten (q+1 Koordinaten, `q` Werte), ist also auf einem `D_ij` trivial. Daraus `Σ_{ij}Σ_L|Ĝ_k(L)|² ≥ q^{q+1}` und mit `Σ_{k≠0}|Ĝ_k(L)|² = 2qC(L)`:

`E ≥ (q−1)q^q/2`, `U ≥ 2E/q ≥ (q−1)q^{q−1}`, `Δ ≥ ⌈(q−1)q^{q−1}/C(q+1,2)⌉ ≈ 2(q−1)q^{q−2}/(q+1)`.

Das ist B2-Niveau (KF/`q^{q−2}` = 1,25; 1,336; 1,556 gegen B2 1,375; 1,36; 1,55 bei `q = 4, 5, 8`, Tabelle 1), kein Gewinn. Anders als in R1 (U5, RS-Kern mit Eigenwert `−q`) ist das Spektrum hier nicht schlecht genug. Rechnung (`kern_fourier.txt`): jeder Charakter auf mindestens einem `D_ij` trivial (`q = 3, 4` (beide Gruppen), `5, 7`); `E ≥ E_min`, `U ≥ 2E/q` für LIN1/LIN2/QUAD/MIX/RAND, kein Gegenbeispiel; Gleichheit `E = E_min` genau bei LIN1 über Körpern, Spektralmasse dann ganz auf Charakteren mit `m(y) = 1`; Zufallsfärbungen haben `E/E_min ≈ (q+1)/2`.

Die zugehörige Bauart (O-Seite): Korrekturzeilen, die die monochromen Geraden einer LIN1-Färbung reparieren, sind in den alten 2-Flächen exakt sättigend, fallen also unter §3.3 und kosten `Ω(q^{t−1})`. Eine nicht sättigende Reparatur ist nicht gefunden.

### 3.6 Isolation (Idee 2)

Je Spalte `c` und Symbol `α` sind höchstens `(q+1)x` Tripel (Zeile, Spalte, Symbol) nicht isoliert. Bei `x = o(q^{t−1})` ist also fast jedes Tripel isoliert, d. h. die 3-Flächen sind im Mittel Transversalen mit Überschuss `x/q^{t−1} = o(1)`. Lokal widerspricht das nichts (das Bush-Array selbst ist so), das Ziel wird gleichwertig zur Stabilität des Bush-Satzes: „Ein `CA(q^t + o(q^{t−1}); t, q+2, q)` liegt nahe an einem OA mit `q+1` Spalten, dessen Färbung die fehlende Spalte fast trifft.“ Gleichwertig: Ein lateinischer Hyperwürfel der Ordnung `q` lässt sich nicht in perfekte Codes zerlegen (Bush). Das ist eine Umformulierung, kein Mechanismus.

### 3.7 Rang-Arrays und Tabellen-Array (Zeugen, Idee 7)

_Wird aus `rang_tq.txt` ergänzt._

## 4. Verträglichkeit mit der Oberschranke

Alle hier vorkommenden Untergrenzen liegen unter der Rang-Oberschranke (Tabelle 1, Spalte `rankup/q^{q−1}` ≈ 3): B2, KF und `d*(K)` für jedes `K ≥ κ(q)` sind `O(q^{t−2})`; `d*(0)` und `d*(2)` sind `Θ(q^{t−1})` und kleiner als `E[d]` (z. B. `q = 9`: `0,72 q^{t−1}` gegen `3,99 q^{t−1}`). Die Tabellenwerte `Δ = 6, 84, 1125` (`q = 3, 4, 5`) liegen über B2 (5, 22, 170).

## 5. Prüfliste für die Gegenlese

1. §3.1: Gerade durch `w` in Richtung `b` trifft `A` genau dann, wenn `y_b ∈ X`, und dann einmal; `D | w ∉ A ~ Bin(n, 1/s)` (Unabhängigkeit der `y_b` von `X` bei zufälligem `T`).
2. §3.1 (iii): die vier Erwartungswerte, insbesondere `E[open]` mit Faktor `(n−2)(1 − 1/s)`.
3. §3.2: `λ_K` und die Schärfe von `d*(K)` (Profil mit Graden 1 und `D*`); Schluss „`E[open − KL] > 0` ⇒ Array mit `open > KL`“.
4. §3.4: Quotient eines Rang-Arrays mit `r = 2` ist ein Rang-Array mit `m = q+1` Spalten; die Fallunterscheidung für `x₁`.
5. §3.5: Pigeonhole-Schritt und `Σ_{k≠0}|Ĝ_k(L)|² = 2qC(L)`; Übergang `U ≥ 2E/q`.
6. §3.6: Zählung „nicht isoliert ≤ `(q+1)x`“.
7. Gate 1: SAT-TQ ist K3D-0c/K3D-4, kein neuer Input; M1-TQ ist M1 auf Symbolschnitten.
8. Reproduktion: drei Skripte, Ausgaben bitgleich (SHA-256 in §7).

## 6. Empfehlung

Die Linie „Übergangszone `t = q`“ schließen. Ohne eine der beiden folgenden Eingaben ist kein weiterer Durchgang sinnvoll:

- (U) eine **nichtlineare oder globale** Ungleichung für offene Kreuzungen, die Rang-Arrays (`open/L ≈ q/2`) erfüllt und trotzdem über `q^{t−2}` hinausgeht, z. B. eine, die `open` an `d` und nicht an `L` koppelt; oder ein Lochbudget mit `Φ(e)/e` wachsend, das an Schnitten echter Rang-Arrays (§3.4) gilt.
- (O) eine **nicht sättigende** Reparatur einer Kern-Färbung mit Vorhersage `Δ = o(q^{t−1})` vor jeder Suche.

Der Theorie-Platz geht nach der Strategie an Lean für R2-K.

## 7. Reproduktion

_Wird ergänzt._
