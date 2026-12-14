# LEAN-K3-MACHBARKEIT: Was kostet K3 in Lean? (`docs/fernziel/K3_LEAN_MACHBARKEIT.md`)

- **Datum:** 06.12.2026, Claude Code. Auftrag [`AUFTRAG_LEAN_K3_MACHBARKEIT.md`](auftraege/AUFTRAG_LEAN_K3_MACHBARKEIT.md), Stufe 0: nur Lesen. Kein Lean-Code, kein Beweisversuch, kein Prüfurteil über den Beweis hinaus der Befundliste (§5).
- **Gelesen:** [`R1_KOPPLUNG_SUPERLINEAR.md`](R1_KOPPLUNG_SUPERLINEAR.md) (ganz), [`R1_GEGENLESE_K_CLAUDE.md`](R1_GEGENLESE_K_CLAUDE.md), [`FERNZIEL.md`](FERNZIEL.md) Abschnitt R1; `open-conjecture-targets @ 0dbfcff`: `ziele/can-464/STATUS.md`, `lean/Can464/*.lean` (Umfang, Aufbau), Berichte `versuche/r5-02`, `r8-02` bis `r12-02`, `r16-02`, `lean-r3-ordnung.md`, `PROTOKOLL.md` §10. Mathlib-Namen nachgesehen in `mathlib4 @ 56a0058` (Tag `v4.35.0`, gleiche Version wie `lake-manifest.json` des Ziels).

## Ergebnis

1. **K3 ist in Lean machbar, ohne gebrochene Exponenten.** Die Aussage lässt sich ganzzahlig schreiben: Für jedes rationale `c < 9/4` gibt es `q₀`, so dass jedes `CA(N; 3, q+2, q)` mit ungeradem `q ≥ q₀` die Ungleichung `c·q⁷ ≤ (N − q³)⁵` erfüllt. Das ist K3 genau, nicht abgeschwächt (§1).
2. **Kein Spektralsatz, kein `rpow`, kein Jensen nötig.** (W) geht mit zweimal Cauchy–Schwarz statt Eigenwerten, die Asymptotik von §7.4 mit festen rationalen Parametern `ε`, `b = βq` statt `q^{21/20}`, `q^{−1/100}`. Reelle Analysis bleibt nur in (W) (Quadratwurzel) und in Markov-Abschätzungen. Das sind zwei Abweichungen im Beweisweg, nicht in der Aussage (§2, Glieder 7 und 11).
3. **Aufwand: 5 bis 9 Runden, etwa 3 000 bis 4 700 Lean-Zeilen** (Einschätzung, Belegart D). Das ist etwa B2 (6 Runden mit Gerüst, rund 2 000 Zeilen) mal 1 bis 1,5, oder B3 (1 Runde, rund 1 600 Zeilen) mal 5 bis 9. Größte Risiken: das Paritätslemma §3 als indizierte Blockfamilie, die erste reelle Analysis im Projekt, und die Zeilengrenze von Protokoll §10 (§4).
4. **Zwischenstufe: nicht K1 oder K2, sondern die Kopplungsungleichung (4.1)** in ganzzahliger Form. Sie enthält den ganzen neuen Kern (§§2–4) und ist reine Zählung wie B2/B3. K1 und K2 in der Prosafassung brauchen Jensen und `rpow`, die K3 nicht braucht (§3).
5. **Befunde: keine Lücke gefunden**, vierzehn Stellen sind für Lean zu ungenau oder nur skizziert, darunter §6.3 (K2 hängt doch von K1 ab) und §7.4 (`o(1)`-Rechnung informell). Zahlenkontrolle: K3-fin liegt erst ab etwa `q ≈ 10⁴` über K1-fin und erreicht `1,0·q^{7/5}` erst bei etwa `q ≈ 10³⁰` (Gleitkomma, grobes Gitter, nur Orientierung). Eine endliche Lean-Fassung hat also für Tabellengrößen keinen Zahlenwert (§5).

## 1. Endliche Fassung (Frage 1)

Durchweg: `A : Fin N → Fin (q+2) → Fin q`, wiederholte Zeilen erlaubt, `IsCoveringArray` wörtlich wie `Can464.IsCoveringArray`, `d = N − q³` (in `ℤ`; `N ≥ q³` ist ein eigenes Glied).

| Fassung | Aussage (Lean-Form) | Trägt dasselbe wie K3? | Kosten |
|---|---|---|---|
| **(a) Kopplung** | jedes ungerade `q ≥ 3`, jede Zeile `r`: `4q·H(r) + 2q·S(r) ≥ (q−1)(q²−1)` (= (4.1) mal `4q`) | nein: keine Wachstumsaussage. Enthält aber den ganzen neuen geometrischen Kern (§§2–4) | am billigsten; nur `ℕ`/`ℤ` |
| **(b) K3-fin, polynomial** | für alle `ε ∈ (0, 1/3)`, `b > 0` rational und `Y ≥ 0` mit `9ε⁴Y³ ≥ 2B_b³B_R`: setze `L = A_q − B_S/(2ε) − Y`; ist `L > 0`, dann `2d²C_b³ ≥ 9(1−3ε)³L²` | alles Array-Spezifische ja; es fehlt nur die reine Ungleichungsrechnung von §7.4 | mittel; `ℚ`, eine Wurzel in (W) |
| **(c) K3, polynomial** | `∀ c : ℚ, c < 9/4 → ∃ q₀, ∀ q ≥ q₀, Odd q → ∀ N A, IsCoveringArray N 3 (q+2) q A → c·q⁷ ≤ (N − q³)⁵` | **ja, gleichwertig** zu `liminf Δ_q/q^{7/5} ≥ (9/4)^{1/5}` (fünfte Potenz, `Δ_q ≥ 0`, `ℚ` dicht) | (b) plus etwa 1 bis 2 Runden |
| (d) explizit | z. B. `Δ_q⁵ ≥ q⁷` für alle ungeraden `q ≥ Q` mit festem `Q` | Exponent gleich, Konstante 1 statt `1,176`; `Q` liegt nach der Zahlenkontrolle in der Gegend `10³⁰` | nicht billiger als (c), Zahlen ohne Nutzen |

`(9/4)^{1/5} − o(1)` als Formel braucht `rpow`; (c) vermeidet das. Die Umformungen, die (b) und (c) polynomial machen: (W) gewürfelt `36(Σu_J)³ ≤ 8P_w³R`; (6.1) quadriert `36t² ≤ 8h³`; (7.2) `36H_groß² ≤ 8d²h_b³`; der Term `c₀B_bB_R^{1/3}ε^{−4/3}` wird durch eine Schranke `Y` ersetzt (`c₀³ = 2/9`); K3-fin dann gewürfelt. Herleitung aus der Prosa nachvollzogen, nicht gegengelesen (C).

**Vorschlag:** Aussage-Datei mit (a) und (c), (b) als Glied in der Kette. (c) ist die einzige Fassung, die mathematisch dasselbe trägt; (a) ist die billigste mit eigenem Wert.

**Weg zu (c) ohne `q^{21/20}`** (Skizze, C): Annahme `d⁵ < c·q⁷`. Wähle `ε = 1/M` und `b = βq` mit festen ganzen `M, β`, so dass `(9/4)(1−3ε)³/(1+1/β)³ > c`. Dann `B_S = O(q^{7/5})`, `Y ≍ d^{4/3} = O(q^{28/15}) = o(q²)`, also `L ≥ (1/4 − o(1))q²`, und `C_b ≤ (1+1/β)(1+o(1))d/(2q)`. K3-fin gibt `d⁵ ≥ (9/4)(1−3ε)³(1+1/β)^{−3}(1−o(1))q⁷`, Widerspruch für große `q`. Alle `o(1)` sind Quotienten von Polynomen in `q`; in Lean über `Filter.atTop` oder ein ausgerechnetes `q₀`.

## 2. Kette (Frage 2)

Art: **K** rein kombinatorisch (Mengen, Parität), **Z** Zählung (Doppelzählung, Summen über Zeilen), **R** reelle Analysis.

| Glied | Inhalt (Prosa) | hängt ab von | Art | Mathlib-Bausteine (Namen in `56a0058` per Textsuche nachgesehen, nicht kompiliert; Ausnahmen markiert) |
|---|---|---|---|---|
| 0 | Begriffe `n_J`, `e_i`, `δ_ij`, `m_J`, `a(r,s)`, `S`, `R`, `H`, `P_b`, `h_b` (§2) | – | – | `Finset.filter`, `Finset.card`, `Nat.choose`; `IsCoveringArray` aus `Challenge.lean` |
| 1 | Nichtnegativität, Budgets (2.1), Marginalien (2.2), Schranken (2.3) | 0 | Z | `Finset.card_eq_sum_card_fiberwise`, `Finset.sum_comm`; Vorbild `B3.q_le_mult`, `B2.cutRows`/`B2.cut`, `R3OrderChain.card_eq_sum_card_slices` |
| 2 | `H(r) = Σ_{s≠r} C(a(r,s),3)` (2.4) | 0 | Z | Doppelzählung Zeilenpaar × Tripel; `Finset.card_powersetCard`, `Finset.sum_comm` |
| 3 | Zeilenmittel (2.5): `N·S̄ ≤ kd(q²+d)`, `N·R̄ ≤ 2C(k,3)d` | 1 | Z | `Finset.sum_comm`, `Finset.sum_le_sum`; `Σe² ≤ d²` elementar (Name nicht nachgesehen) |
| 4 | **abstraktes Paritätslemma** §3.1–3.4: indizierte Familie von `(q+1)`-Mengen auf `q²+q+1` Punkten, jedes Paar überdeckt, `X` mit `q+2` Punkten: (3.1), (3.3), (3.4), `h(h−2) + 1_ungerade ≤ 4C(h,3)`, also `4qT + 2qD ≥ q² − 1` | – | K, Z | `Finset.sum_comm`, Parität über `Nat.odd_iff`/`ZMod 2` (Name für „ungerade Summe ⇒ ungerader Summand“ nicht nachgesehen) |
| 5 | Anwendung auf Schnitt `j = σ`: Punkte `Option (Fin (q+1) × Fin q)`, Blöcke `L_s`, `G_i`; `ρ(i,a) = q+1+δ_ji(σ,a)`; `T` nach (3.5) | 1, 4 | Z | `Fin.succAbove` für `I = [k]∖{j}`, `Option`, `Sum` als Blockindex |
| 6 | **Kopplung (4.1)**: Summe über `σ ≠ r_j`, `Σ_σ D ≤ S(r)` | 1, 2, 5 | Z | `Finset.sum_le_sum`, `Finset.sum_erase` |
| 7 | **(W)** und (6.1): `36(Σ_{J∈𝒯}u_J)³ ≤ 8P_w³R` | – | R | `pow_sum_div_card_le_sum_pow` und `Real.inner_le_Lp_mul_Lq_of_nonneg` (Hölder), `Finset.sum_mul_sq_le_sq_mul_sq` (Cauchy–Schwarz), `Real.sqrt`. Statt `tr W³ ≤ (tr W²)^{3/2}` über Eigenwerte: `tr W³ = Σ W_ij (W²)_ij ≤ ‖W‖_F‖W²‖_F ≤ ‖W‖_F³` |
| 8 | Zerlegung `H = H_klein + H_groß`, (7.1), (7.2) | 1, 7 | K, R | `min`, `max`, `Finset.sum_add_distrib`; Graph der Paare `δ_ij(r) > b` als `Finset` von Paaren (kein `SimpleGraph` nötig) |
| 9 | Budgets (7.3): `N·P̄_b ≤ (q+b)C(k,2)d`, `N·h̄_b ≤ (1+q/b)C(k,2)d` | 1 | Z | punktweise Ungleichungen §7.2, dann wie Glied 3 |
| 10 | Markov für drei Mengen, Menge `G`, **K3-fin** in Form (b) | 3, 6, 8, 9 | Z, R | eigenes kurzes Markov-Lemma über `Finset.card_filter` (in Mathlib nur maßtheoretisch gefunden, nicht weiter gesucht) |
| 11 | Asymptotik §7.4 → Fassung (c) | 10 | R | `nlinarith`/`positivity`; `Filter.Eventually`, `Filter.atTop` oder explizites `q₀` |
| K1 | §5: `6H³ ≤ R²S³` je Zeile, Mittel mit `mean(1/S) ≥ 1/mean S` und Konkavität von `x^{2/3}` | 1, 3, 6 | R | `pow_sum_div_card_le_sum_pow`, `ConcaveOn.le_map_sum`, `Real.strictConcaveOn_rpow`/`NNReal.strictConcaveOn_rpow` |
| K2 | §6.2–6.3: Budget (6.3), Markov, Jensen für `x^{−1/3}`, `d/q → ∞` aus K1 | 7, K1 | R | zusätzlich `ConvexOn.map_sum_le`, `convexOn_zpow` |

Abhängigkeiten für K3: 0 → 1, 2 → 3, 5 → 6; 4 → 5; 7 → 8; 3, 6, 8, 9 → 10 → 11. Glieder K1 und K2 liegen nicht auf diesem Weg.

## 3. Stufenplan (Frage 3)

- **K1 in der Prosafassung: nein.** Er teilt mit K3 die Glieder 0 bis 6, sein Abschluss (AM-HM, konkaver Jensen mit `x^{2/3}`) wird von K3 nicht gebraucht. Gegenüber Stufe A kostet er rund eine Runde zusätzlich, nur für sich.
- **K2: nein.** Er braucht K1 (§6.3: `d/q → ∞`) und den konvexen Jensen. (W) wird zwar wiederverwendet, aber auch K3 braucht (W).
- **Sinnvolle Stufen:**
  - **A**: Glieder 0 bis 6 mit Aussage (a). Reine Zählung, Stil von B2/B3. Bricht hier etwas, scheitert jede Variante.
  - **B**: Glieder 7 bis 10, K3-fin (b). Erste reelle Analysis.
  - **C**: Glied 11, Aussage (c).
- **Notbremse nach A (Vorschlag, C):** eine Markov-Fassung von K1 statt Jensen. Es gibt eine Zeile mit `S(r) ≤ 2B_S` und `R(r) ≤ 2B_R`, weil beide Ausnahmemengen jeweils weniger als `N/2` Zeilen haben. Für diese Zeile geben (4.1) und `6H³ ≤ R²S³` eine Schranke `d ≥ ((1/2)(27/32)^{1/5} − o(1)) q^{6/5}`. Das ist schlechter als K1 und ganz polynomial. Lohnt nur, wenn Stufe B stockt und überhaupt eine überlineare Lean-Aussage gebraucht wird. Weder gegengelesen noch nachgerechnet.

## 4. Aufwand und Risiken (Frage 4)

**Maßstab** (aus `can-464/STATUS.md` und den Berichten): B2 hat 19,6 KB Prosa und 11 Glieder plus Schluss. In Lean wurden daraus `Lemmas.lean`, `B2Chain.lean` und `Solution.lean` mit rund 2 060 Zeilen. Dafür brauchte es die Runden 8 (Gerüst), 9 bis 12 (Beweise, je 10 bis 60 Minuten) und 13 (Aussage-Datei und Workflow), dazu die Prüfer C, E und F. B3 hat 14 KB Prosa und 11 Glieder. In Lean wurden daraus `B3Chain.lean`, `B3Count.lean` und `B3Challenge.lean` mit rund 1 690 Zeilen in einer Runde (35 Minuten), dazu Prüfer I. Infrastruktur (Workflow, Axiom-Prüfung, `def … : Prop`-Muster) besteht jetzt. Bisher steht **keine Zeile reeller Analysis** im Lean-Teil des Projekts (`ℝ`, `Real`, `rpow`: 0 Treffer in `lean/Can464/`).

| Stufe | Glieder | Zeilen (D) | Runden (D) |
|---|---|---:|---:|
| A | 0–6, Aussage-Datei | 1 500–2 300 | 2–3 |
| B | 7–10 | 1 200–1 600 | 2–3 |
| C | 11, Bindung | 300–800 | 1–2 |
| Prüfer | Aussage gegen Prosa (wie Prüfer I), Prosa-Nachtrag zu den Wegabweichungen | – | 1 Prüferlauf |
| **zusammen** | | **3 000–4 700** | **5–9** |

**Größte Risiken:**

1. **Paritätslemma (Glied 4/5).** Die Prosa rechnet mit einer indizierten Blockfamilie mit Zusatzpunkt `∞` und Zusatzblöcken `G_i`. In Lean ist die Modellwahl teuer: abstrakt (Glied 4 allgemein, dann einsetzen) oder direkt in Zeilensprache. Ich empfehle die abstrakte Form, weil (3.1) bis (3.4) dann nur von Blockgröße und Paarüberdeckung abhängen. Das ist das wahrscheinlichste Glied für eine Abbruchregel „andere Aussage nötig“; einen konkreten Grund dafür habe ich nicht gefunden.
2. **Erste reelle Analysis.** Hölder, Markov, Quadratwurzel, `ℚ`/`ℝ`-Umwandlungen und Ungleichungen mit vielen Parametern (`ε`, `b`, `Y`, `d`, `q`) sind im Projekt noch nie gelaufen. `nlinarith` kann bei Polynomen vom Grad 5 bis 7 in mehreren Variablen hängenbleiben. Gegenmittel: Fassung (b) mit getrennten Hilfsungleichungen, Glied 11 erst nach B.
3. **Zeilengrenze Protokoll §10.** Dort steht „Jede `.lean`-Datei im ganzen Repo zählt mit: Modulsystem, höchstens 10.000 Zeilen.“ Ob die Grenze je Datei oder für das ganze Repo gilt, ist **unklar**. Heute stehen 4 912 Zeilen unter `lean/Can464/`. Mit K3 wären es 7 900 bis 9 600. Gilt die Grenze fürs ganze Repo, ist das knapp; bei der oberen Schätzung plus RL/RG bricht es. Vor Start klären.
4. **Wegabweichungen von der Prosa.** (W) ohne Eigenwerte und §7.4 mit festen `ε`, `β` sind andere Beweiswege. Nach der Abbruchregel von Runde 16 ist das zulässig (Aussage gleich). Der Prüfer braucht dazu aber einen kurzen Prosa-Nachtrag, sonst prüft er Lean gegen einen Text, den Lean nicht nachbildet.
5. **Ablageort.** Laut `FERNZIEL.md` liegt Lean in `open-conjecture-targets/ziele/can-464/lean/`; laut `CLAUDE.md` dort gehört jede Sitzung zu genau einem Ziel. R1 ist nicht `CAN(4,6,4)`, und `can-464` ruht. Vorbild LEAN-R3-ORDNUNG lief dort „außerhalb der Runden“. Das ist Justus' Entscheidung.
6. **Kein Gewinn an Zahlen.** Selbst bewiesen gibt K3 in Lean keine Tabellenverbesserung (Befund 14). Der Wert ist rein, dass die Asymptotik maschinell belegt ist.

## 5. Befunde zur Prosa (Frage 5)

Alle Schritte von §§2–4, 6.1 und 7 einzeln nachgerechnet, wie in der Gegenlese. **Keine Lücke gefunden**, die eine Aussage ändert. Die Liste nennt Stellen, die für Lean zu ungenau oder nur skizziert sind. Unwichtig sind sie auch ohne Lean nicht.

| Nr. | Stelle | Befund | Folge |
|---|---|---|---|
| 1 | §6.1 | (W) über Spektralsatz und `ℓ^p`-Monotonie. Richtig, aber ein Umweg. Zweimal Cauchy–Schwarz (`tr W³ ≤ ‖W‖_F‖W²‖_F ≤ ‖W‖_F³`) gibt dieselbe Schranke | Lean-Weg ohne Eigenwerte; Prosa-Nachtrag |
| 2 | §7.4 | `b = q^{21/20}`, `ε = q^{−1/100}` sind irrational. „Fasse die positiven Faktoren `1+o(1)` zusammen“ ist informell | für Lean feste `ε = 1/M`, `b = βq` (§1); dieselbe Konstante im Grenzwert |
| 3 | §7.3 | K3-fin steht mit `ε^{−4/3}`, `B_R^{1/3}`, `(·)^{2/3}`. Eine polynomiale Form gibt es (§1, Fassung b), sie wird nicht genannt | Lean-Aussage polynomial |
| 4 | §6 Einleitung / §6.3 | „algebraisch unabhängig von §5“, aber die Konstante braucht `d/q → ∞` aus K1. Die Alternative „unter `d = O(q)` Widerspruch“ ist nur ein Satz, nicht ausgeführt | K2 hängt in der Prosa an K1; für K3 ohne Folgen |
| 5 | §3.3 | „Jeder ungerade Block enthält höchstens `q` äußere Punkte“ ohne Grund. Der Grund (`h` ungerade ⇒ `h ≥ 1` ⇒ höchstens `q+1−1`) ist leicht | in Lean ein eigener Schritt |
| 6 | §3.3 | Ein Schritt ist stillschweigend: Ist `Σ_{B∋p}|B∩X|` ungerade, dann gibt es einen ungeraden Summanden | Paritätslemma als eigenes Glied |
| 7 | §4 | `Σ_{σ≠r_j}D ≤ S(r)` gilt sogar mit `S(r) − e_j(r_j)`. Die Prosa verschenkt den Term; das ist harmlos | keine |
| 8 | §4 | `d > 0` folgt aus (4.1) nur mit `A_q > 0`, also `q ≥ 3`. Das ist in der Prosa implizit, die Teilungen in §§5–7 brauchen es | eigener Schritt `0 < d` |
| 9 | §5.1, §6.3, §7.4 | Die Grenzwertaussage wird über „eine Folge mit beschränktem Verhältnis“ geführt. Das ist richtig, für Lean aber unhandlich | Lean-Form `∀ c < 9/4, ∃ q₀` (§1 c) |
| 10 | §2 | Zeilen sind ausdrücklich indiziert, Wiederholung erlaubt, passend zum Lean-Modell `Fin N → …` (wie B3). `N ≥ q³` folgt aus (2.1) und ist nicht eigens genannt | eigener Schritt |
| 11 | §7.1 | Den Graphen `{δ_ij(r) > b}` gibt es für jede Zeile; ein Tripel mit `m_J > b` ist ein Dreieck darin, weil `m_J ≤ δ` für alle drei Paare gilt (2.3). Das ist richtig und knapp | keine |
| 12 | §8.2 | Die Regressionstests wurden nie fremd ausgeführt; so vermerkt in `R1_GEGENLESE_K_CLAUDE.md` §3 und auch hier nicht nachgeholt (Stufe 0) | offen |
| 13 | Kopf | „Status C“ im Kopf, die Tafel sagt B (Gegenlese 03.12.). Der Kopf wurde nicht nachgezogen | Kopf veraltet; nur Form |
| 14 | §8.1 / §7.3 | **Zahlenkontrolle (gerechnet):** K3-fin, optimiert über ein grobes Gitter aus `ε` und `b`, gibt `d ≥ 0,235 q^{7/5}` bei `q ≈ 10³` (unter K1-fin), `0,27 q^{7/5}` bei `10⁴` (über K1-fin), `0,80` bei `10²⁰`, `1,0` erst bei `10³⁰`; Grenzwert `1,176`. Die Prosa sagt das nur qualitativ („keine behauptete Verbesserung bei kleinen Ordnungen“) | eine endliche oder explizite Fassung hat keinen Zahlenwert; Lean nur für die Asymptotik |

**Befund 14, Rechnung:** Gleitkomma, Gitter `ε = 10^{−4…−0,1}` in Schritten von `0,05` Dekaden, `b/q = 10^{−2…6}` in Schritten von `0,1` Dekaden. Für jede Spalte wird das kleinste `d` gesucht, das keine Wahl verletzt, und zwar per Bisektion unter der Annahme, dass die Bedingung in `d` monoton ist (nicht geprüft). Nur Orientierung, kein Beleg für einen Tabellenwert. Skript `k3fin.py` (SHA-256 `7af0bc9446771277dbcd103059064b650fa028e6945ce0b2068157dddd9c6210`), Laufzeit unter 10 Minuten auf einem Kern:

```python
# Numerical evaluation of K3-fin / K1-fin from R1_KOPPLUNG_SUPERLINEAR.md (floats, orientation only)
import math
def k1_ok(q,d):
    n=q**3+d;k=q+2
    S=k*d*(q*q+d)/n; R=2*math.comb(k,3)*d/n; A=(q-1)*(q*q-1)/(4*q)
    return A<=S*(0.5+(R*R/6)**(1/3))
def k3_violated(q,d):
    # d excluded if some (b,eps) violates K3-fin
    n=q**3+d;k=q+2;c0=2/6**(2/3)
    A=(q-1)*(q*q-1)/(4*q); BS=k*d*(q*q+d)/n; BR=2*math.comb(k,3)*d/n
    for le in [x/20 for x in range(-80,-1)]:
        eps=10**le
        if eps>=1/3: continue
        for lb in [x/10 for x in range(-20,60)]:
            b=q*10**lb
            Bb=(q+b)*math.comb(k,2)*d/n; Cb=(1+q/b)*math.comb(k,2)*d/n
            L=A-BS/(2*eps)-c0*Bb*BR**(1/3)*eps**(-4/3)
            if L<=0: continue
            if Cb < (1-3*eps)/2*(6*L/d)**(2/3): return True
    return False
def minimal(q,ok):
    lo,hi=1,q**3
    # ok(d) True means d allowed; assume monotone
    while hi-lo>1:
        m=(lo+hi)//2
        if ok(m): hi=m
        else: lo=m
    return hi
for e in [3,4,5,6,8,10,12,15,20,25,30]:
    q=10**e+1
    k1=minimal(q,lambda d:k1_ok(q,d))
    k3=minimal(q,lambda d:not k3_violated(q,d))
    print(f"q=1e{e}: K1-fin {k1/q**1.2:.3f} q^1.2 | K3-fin {k3/q**1.4:.4f} q^1.4 | K3/K1 {k3/k1:.3f}")
```

Ausgabe (Auszug): `q=1e3: K1-fin 0.957 | K3-fin 0.2350`, `q=1e4: 0.965 | 0.2686`, `q=1e10: 0.967 | 0.4747`, `q=1e20: 0.967 | 0.8033`, `q=1e30: 0.967 | 1.0075` (K1-fin in Einheiten `q^{6/5}`, K3-fin in `q^{7/5}`).

## 6. Entscheidungsfragen an Justus

1. **Lean für K3 überhaupt?** Kosten: 5 bis 9 Runden. Gewinn: Die Tafelzeile „Untergrenze, superlinear“ ginge von B nach A, ohne neue Zahl.
2. **Falls ja: zuerst nur Stufe A** (Aussage (a), 2 bis 3 Runden)? Danach neu entscheiden.
3. **Ablageort und Zeilengrenze:** Soll K3 in `ziele/can-464/lean/` (ruht) oder unter einem eigenen Ziel liegen, und gilt die Grenze von Protokoll §10 je Datei oder für das ganze Repo?
