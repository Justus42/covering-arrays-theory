# R2-LOCH – Lochschranke für die Punktierungen: Gegenzeuge (Abbruch A)

**Datum:** 06.12.2026 · **Ausführung:** Claude Fable (Beweise, Prüfung), Rechnungen und Skripte durch Subagenten (Opus, Sonnet) nach Vorgabe · **Auftraggeber:** Justus · **Abnahme:** Claude (Opus), Gegenlese ChatGPT · **Status C**, keine Selbstabnahme, kein Neuheitsanspruch, keine Tafeländerung.

**Tafelbezug:** [`FERNZIEL.md`](FERNZIEL.md), R2, Zeilen „Untergrenze R2-K“ und „Methodengrenze, Parität“.

## 0. Ergebnis

**Abbruch A in Stufe 1.** Die Zielform ist für jedes `δ > 0` falsch, und zwar auf der Folge `q = 2^h + 1` selbst:

1. **Zeuge (Satz L1, Folgerung L2).** Für die Rang-Arrays aus RA1/RA2 (`q = s + 1`, `s` Primzahlpotenz, `r = 3`; abgenommen B, Kern Lean) mit gleichverteilten Abbildungen `T_i` gilt für jede Punktierung `c` exakt
   `E[H_c] = q^{q+1} · (1 − 1/s)^{s+2} · ∏_{i=2}^{q+4} (1 − s^{−i}) = (1/e − o(1)) · q^{t+2}`,
   während `E[x] ≤ (4 + O(1/q)) q^{t−1}` (RA4). Also gibt es für jedes `C` und jedes `δ ∈ (0, 1]` für alle großen `q = 2^h + 1` ein echtes `CA(q^t + x; q−1, q+2, q)` mit `H̄ > C q^{3−δ} x + q^{t+2}/(2e)`. Auch die Form mit Zusatzterm `o(q^{t+1})` ist damit falsch. `H̄/(q² x)` wächst wie `q/(4e)`.
2. **(3.2) ist scharf (Folgerung L3).** Die B2-Lochschranke `H_c ≤ (q³/2)(1 + O(1/q)) x` wird von echten R2-Punktierungen bis auf den Faktor `2e + o(1)` erreicht, in allen `k` Punktierungen zugleich. Die Antwort auf Stufe 1 ist damit schärfer als die dort gestellte Alternative: Nicht nur eine einzelne Punktierung, auch die Kopplung über alle `k` Punktierungen erlaubt keine Lochschranke, die in `x` linear ist.
3. **Methodengrenze (Satz M1).** Jede für alle R2-Arrays gültige Schranke `H̄ ≤ Φ_q(x)` mit `Φ_q(x)/x` nicht wachsend (linear, konkav) liefert in der Kette (3.6)/(3.7) höchstens `Δ ≥ (2e + o(1)) q^{t−2}`. R2-K (Konstante 1) liegt also bis auf den Faktor `2e ≈ 5,44` an der Grenze der Methode. Über den Exponenten `t − 2` kommt man nur mit einer Aussage, die in `x` überlinear ist oder `x` gar nicht als einzige Größe benutzt.
4. **Warum die Daten täuschten.** `max H_i/(q² x) ≤ 8/25` bei `q = 3, 5, 7` ist ein Effekt kleiner `q`: Bei den Rang-Arrays ist der Erwartungswert des Quotienten `0,10` (`q = 5`), `0,41` (`q = 9`), `1,12` (`q = 17`), `2,57` (`q = 33`), `5,50` (`q = 65`) und wächst wie `q/(4e)`. Die Schwelle 1 wird erst bei `q = 17` erreicht.
5. **Zweite Probe (Lifts, §5).** Für Coset-Lifts `L_t(R)` (Repo-Listen `q = 5, 7`, darunter das Tabellen-Array `q = 7`; LIN-2D auf Quadraten) ist die Lochzahl im Quotientenraum exakt berechenbar (Lemma Q1). Sie stimmt bei `q = 5, 7` (alle Punktierungen) und bei LIN-2D `q = 9` (zwei Punktierungen, 55,8 Mio. Zeilen) mit der direkten Zählung überein. Auf LIN-2D (`q = 9, 25, 49, 81, 121`) fällt der Mittelwert `H̄/(q² x)` von `0,40` auf `0,21`; die gemittelte Form ist dort erfüllt. Die Punktierungen an den zwei Zusatzspalten haben aber Lochanteil gegen `1/3` und `H_c/(q² x) = 16/27, 32/25, 96/49, 640/243, 400/121`. Die Form mit `max_c` statt Mittel (so in R2-LOCH-DATEN beobachtet, `≤ 8/25`) ist also schon an expliziten Arrays falsch, ab `q = 9`.
6. **Was bleibt (D, §7).** Nicht widerlegt ist nur, was auf allen bekannten Arrays leer ist (etwa `H̄ ≤ C q² x + C′ x²/q^{t−4}`, das `Δ = Ω(q^{t−3/2})` gäbe). Ein Beweis muss Arrays mit `x = ε q^{t−1}` von den Rang-Arrays mit `x ≈ 4 q^{t−1}` trennen, die schon volle 3D-Permutationszellen in jedem Spaltentripel tragen (§4).

Kein neuer Exponent, keine neue Untergrenze. R2-K und RA4 bleiben unverändert B.

## 1. Quellenstand und Belegarten

Arbeitsstand: `Justus42/covering-arrays-theory`, `main @ 140097c`. Gelesen: `AGENTS.md`, `RULES.md`, `STATUS.md`, `docs/ANSAETZE.md` (R2-Zeilen), [`FERNZIEL.md`](FERNZIEL.md) (Tafel R2), [`R2_R3_KOPPLUNG.md`](R2_R3_KOPPLUNG.md) §3 und §7, [`R2_GEGENLESE_CLAUDE.md`](R2_GEGENLESE_CLAUDE.md), [`R2_UNTEN.md`](R2_UNTEN.md), [`R2_UNTEN_GEGENLESE_CLAUDE.md`](R2_UNTEN_GEGENLESE_CLAUDE.md), [`R2_LOCH_DATEN.md`](R2_LOCH_DATEN.md), [`R2_LOCH_GEGENLESE_CLAUDE.md`](R2_LOCH_GEGENLESE_CLAUDE.md), [`TB_SPEKTRAL_GEMINI.md`](TB_SPEKTRAL_GEMINI.md) §3, [`R3_RANG_ALLGEMEIN.md`](R3_RANG_ALLGEMEIN.md) (RA1, RA2, RA4), [`../extern/LIN2D_BEWEIS_codex.md`](../extern/LIN2D_BEWEIS_codex.md), `scripts/phase7_lift.py`.

Arrays: Rang-Arrays nach der Konvention von `R2_LOCH_DATEN.md` §7 (Funktion `rank_array`, dieselben Seeds, Hashes reproduziert, §8). Tabellen-Arrays wie dort: `chrispbsmolen/ca-tools @ 648d1b549f406eba7fdf156a134da61ff0313f7a`, Blob-SHAs `269953ca…` (`q = 3`), `34cf9080…` (`q = 5`), `a2a31e83…` (`q = 7`, gzip); diese Dateien wurden hier nicht neu geholt, ihre Lochzahlen sind aus `R2_LOCH_DATEN.md` übernommen (Rechnung, doppelt).

**Belegarten:** **B** = abgenommene Eingänge (R2-K (3.1)–(3.7), B2-H, RA1/RA2/RA4, Aussage A zum Lift, LIN-2D). **Herleitung C** = hier ausgeschrieben, zur Gegenlese. **Rechnung** = ausgeführte exakte Ganzzahlrechnung (Skripte in `scripts/fernziel/r2_loch/`, Ausgaben in `docs/fernziel/r2_loch/`, SHA-256 in §8); **Stichprobe** = Monte-Carlo mit festem Seed. **D** = Einschätzung.

## 2. Stufe 0: Stand und Quantoren

`q ≥ 3` ungerade, `k = q + 2`, `t = q − 1 = k − 3`, `n = k − 1 = q + 1`, `Q = {0, …, q−1}`. Ein R2-Array ist ein beliebiges `CA(N; t, k, q)`, `N = q^t + x`, Zeilen mit Vielfachheit erlaubt. Für die Spalte `c` ist `p_c` die Punktierung, `f_c(v) = #{Zeilen u : d_H(p_c(u), v) ≤ 1}` für `v ∈ Q^n` (Zeilenindizes gezählt), `H_c = #{v : f_c(v) = 0}`, `H̄ = (1/k) Σ_c H_c`.

Abgenommen (B): Die Kugel vom Radius 1 in `Q^n` hat `q²` Wörter, also `Σ_v (f_c(v) − 1) = q² x` und `D_c = Σ_v |f_c(v) − 1| = q² x + 2 H_c` (3.1). Jede Punktierung ist ein `CA(N; n−2, n, q)`, dafür gilt B2-H: `H_c ≤ −q² x + C(q+1, 2)[q x − π_q(x)]` (3.2). Für `w ∈ Q^k` ohne Zeile im Abstand `≤ 1` (Menge `W`, `|W| ≥ q^k − V N`, `V = q² + q − 1`) ist `Σ_c (f_c(p_c w) − 1)` ungerade (3.5). Summation gibt `|W| ≤ q Σ_c D_c` und mit (3.2) R2-K: `Δ ≥ (1 − o(1)) q^{t−2}`. Oben: `Δ ≤ (4 + O(1/q)) q^{t−1}` auf `q = 2^h + 1` (RA4).

Ohne (3.2) lautet die Kette (R2-UNTEN (P), B):

`q^t (q³ − V) − V x ≤ |W| ≤ k q³ x + 2 q k H̄.`  (P)

**Zielform des Auftrags (L-δ):** Es gibt `δ > 0`, `C`, `q₀`, sodass für alle ungeraden `q ≥ q₀` (mindestens einer unendlichen Folge `S`), **jedes** R2-Array und ohne Bedingung an `x` gilt `H̄ ≤ C q^{3−δ} x` (oder `+ o(q^{t+1})`). Mit (P) folgte `Δ = Ω(q^{t−2+δ})`.

**Pflichtprobe.** (L-δ) ist global formuliert. Im Kleinregime ist sie tautologisch (R2-UNTEN). Zu prüfen ist sie also an echten Arrays mit möglichst kleinem `x/q^t`. Die Tabellen-Arrays haben `x/q^t = 0,22; 0,32; 0,39` (`q = 3, 5, 7`), die Rang-Instanzen aus R2-LOCH-DATEN `x/q^t ≥ 1,2`. Kleines `x/q^t` gibt es nur auf zwei bekannten Familien: Rang-Arrays (`x/q^t ≈ 4/q`, `q = s + 1`) und LIN-2D-Lifts (`x/q^t ≈ q^{−1/2}`, `q` Quadrat). Beide werden hier geprüft; die erste trägt den Gegenzeugen.

## 3. Stufe 1: Der Zeuge

### 3.1 Rang-Arrays (B, übernommen)

`s` Primzahlpotenz, `K = F_s`, `q = s + 1`, `k = q + 2`, `t = q − 1`, `D = t + 5 = q + 4`. Die `q` Symbole stehen für die `q` Punkte von `PG(1, s)`, als Vektoren `(1, a)` (`a ∈ K`) und `(0, 1)` in `K²`. Für jede Spalte `i` sei `T_i : K² → K^D` linear, gegeben durch `(p_i, r_i) = (T_i(1,0), T_i(0,1)) ∈ (K^D)²`. Das Symbol `a < s` hat den Vektor `p_i + a r_i`, das letzte Symbol den Vektor `r_i`. Für `w ∈ Q^k` sei `M(w)` die `k × D`-Matrix mit den Zeilen `T_i(w_i)`.

`A_T = {w ∈ Q^k : Rang M(w) < k}`.

RA1 (B, Lean): `A_T` ist für jede Wahl der `T_i` ein `CA(|A_T|; t, k, q)`. RA2: Sind die `(p_i, r_i)` unabhängig gleichverteilt, so sind für festes `w` die `k` Zeilen von `M(w)` unabhängig gleichverteilt in `K^D`, also

`E|A_T| = q^{q+2} (1 − ∏_{h=3}^{q+4} (1 − s^{−h})) ≤ q^{q+2}/(s²(s−1))`,  (3.a)

`E[x] ≤ q^{t−1} · c_q`, `c_q = (4q³ − 5q² + 2q)/((q−1)²(q−2)) = 4 + O(1/q)`.  (3.b)

(Die Schranke in (3.a) ist `1 − ∏(1 − a_h) ≤ Σ a_h`; (3.b) ist `q³/((q−1)²(q−2)) − 1`, ausmultipliziert.) `q` ist genau dann ungerade, wenn `s = 2^h`.

Zwei Tatsachen über die Symbolvektoren werden unten gebraucht:

- (S1) Jeder Vektor aus `K² ∖ {0}` ist ein skalares Vielfaches genau eines Symbolvektors.
- (S2) Für festes Symbol `σ` sei `(x, y) = (T_i(σ), T_i(σ′))` mit `σ′` dem Vektor `(0,1)` falls `σ < s`, und `(1,0)` falls `σ = s`. Dann ist `(p_i, r_i) ↦ (x, y)` eine Bijektion von `(K^D)²`; mit `(p_i, r_i)` ist also auch `(x, y)` gleichverteilt. `T_i(K²) = Kx + Ky`.

### 3.2 Lemma L0: Wann ist ein punktiertes Wort ein Loch? (Herleitung C)

Fixiere `T`, eine Spalte `c`, `I = [k] ∖ {c}` und `v ∈ Q^I`. Setze `x_i = T_i(v_i)` und `y_i` wie in (S2) für `i ∈ I`. Sei

`E(v)`: die `k + 1 = D − 1` Vektoren `x_i` (`i ∈ I`), `p_c`, `r_c` sind linear unabhängig; `Π = Π(v)` ihr Erzeugnis.

**Lemma L0.** `f_c(v) = 0` genau dann, wenn `E(v)` gilt und `y_b ∉ Π(v)` für alle `b ∈ I`. Gilt `E(v)`, so ist genauer `f_c(v) = Σ_{b ∈ I : y_b ∈ Π} m_b` mit `m_b = q`, falls `y_b ∈ X := span(x_i : i ∈ I)`, und `m_b = 1` sonst.

*Beweis.* Eine Zeile `u ∈ A_T` zählt in `f_c(v)` genau dann, wenn `p_c(u)` von `v` an höchstens einer Stelle `b ∈ I` abweicht. Also ist `f_c(v)` die Zahl der Tripel-Ergänzungen: `f_c(v) = #{γ : (v, γ) ∈ A_T} + Σ_{b ∈ I} #{(β, γ) : β ≠ v_b, w(b, β, γ) ∈ A_T}`, wobei `(v, γ)` das Wort mit `γ` in Spalte `c` ist und `w(b, β, γ)` daraus durch `β` an der Stelle `b` entsteht.

(i) Gilt `E(v)` nicht, so gibt es eine nichttriviale Relation `Σ_i α_i x_i + c₁ p_c + c₂ r_c = 0`. Ist `(c₁, c₂) = 0`, sind die `x_i` abhängig und jedes `(v, γ)` liegt in `A_T`. Sonst ist `c₁ p_c + c₂ r_c = T_c(c₁, c₂)` nach (S1) ein Vielfaches von `T_c(γ)` für ein Symbol `γ`, und `(v, γ) ∈ A_T`. In beiden Fällen `f_c(v) ≥ 1`.

(ii) Es gelte `E(v)`. Dann ist `X ∩ L_c = 0` für `L_c = K p_c + K r_c`, `Π = X ⊕ L_c`, und kein `(v, γ)` liegt in `A_T`. Sei `b ∈ I`, `β ≠ v_b`, `γ` beliebig. Nach (S1), (S2) ist `T_b(β) = λ x_b + μ y_b` mit `μ ≠ 0`, und `ℓ = T_c(γ) ≠ 0`. Das Wort `w(b, β, γ)` liegt genau dann in `A_T`, wenn `{x_i : i ≠ b} ∪ {λ x_b + μ y_b, ℓ}` abhängig ist. In einer nichttrivialen Relation muss der Koeffizient `ρ` von `λ x_b + μ y_b` ungleich null sein (sonst Widerspruch zu `E(v)`), also `y_b ∈ Π`. Ist umgekehrt `y_b ∈ Π`, so ist `y_b = Σ_i α_i x_i + ℓ₀` mit eindeutigen `α_i` und `ℓ₀ ∈ L_c`. Die abhängigen Wahlen sind genau die mit `T_b(β) ∈ K^× (y_b − α_b x_b)` und (`ℓ₀ ≠ 0`:) `T_c(γ) ∈ K^× ℓ₀`, bzw. (`ℓ₀ = 0`:) `γ` beliebig. Nach (S1) ist `β` eindeutig, und `γ` eindeutig bzw. frei. Das sind `m_b = 1` bzw. `m_b = q` Zeilen; `ℓ₀ = 0` heißt `y_b ∈ X`. ∎

### 3.3 Satz L1: exakte Lochzahl im Mittel (Herleitung C)

**Satz L1.** Seien die `(p_i, r_i)` unabhängig gleichverteilt in `(K^D)²`. Dann gilt für jede Spalte `c` und jedes `v ∈ Q^{q+1}`

`P(f_c(v) = 0) = π_q · (1 − 1/s)^{s+2}`, `π_q = ∏_{i=2}^{q+4} (1 − s^{−i})`,

also `E[H_c] = q^{q+1} π_q (1 − 1/s)^{s+2}` für jedes `c`, und ebenso `E[H̄]`. Bedingt auf `E(v)` ist die Zahl der `b` mit `y_b ∈ Π` binomialverteilt mit Parametern `(s + 2, 1/s)`.

*Beweis.* Nach (S2) sind `x_i, y_i` (`i ∈ I`), `p_c`, `r_c` unabhängig gleichverteilt. `E(v)` und `Π` hängen nur von den `x_i`, `p_c`, `r_c` ab; `P(E(v)) = ∏_{j=0}^{k} (1 − s^{j−D}) = π_q`. Gegeben diese Vektoren mit `E(v)` ist `Π` eine Hyperebene, und die `y_b` (`b ∈ I`, `|I| = s + 2`) sind unabhängig gleichverteilt, also `P(y_b ∈ Π) = 1/s` unabhängig. Lemma L0. ∎

**Asymptotik.** `π_q ≥ 1 − 1/(s(s−1))` und `(1 − 1/s)^{s+2} = e^{−1}(1 − 5/(2s) + O(s^{−2}))`. Also `E[H_c] = (1/e − O(1/q)) q^{q+1} = (1/e − O(1/q)) q^{t+2}`. Die Belegung `f_c(v)` ist im Grenzwert Poisson-verteilt mit Parameter 1; die Punktierungen der Rang-Arrays sehen aus wie zufällige Kugelfamilien, nicht wie gestörte perfekte Codes. Kontrolle des Mittelwerts: `E[f_c | E] = (s+2)(1/s)(1 − s^{−2} + q s^{−2}) = 1 + 3/s + 2/s²`, der Rest zu `1 + E[x]/q^t ≈ 1 + 4/q` kommt aus dem Fall ohne `E(v)`.

### 3.4 Folgerung L2: Abbruch A (Herleitung C)

Setze `ρ*(q) = E[H̄]/(q² E[x])`. Aus L1 und (3.b):

`ρ*(q) ≥ q · π_q (1 − 1/s)^{s+2}/c_q = (1/(4e) − o(1)) · q`.

**Folgerung L2.** Sei `q = s + 1`, `s` Primzahlpotenz.

(a) Für jedes `ρ < ρ*(q)` gibt es ein `T` mit `H̄(A_T) > ρ q² x(A_T)`. Insbesondere gibt es R2-Arrays (auf `q = 2^h + 1`) mit `H̄/(q² x) ≥ (1/(4e) − o(1)) q`.

(b) Für jedes feste `C` und `δ ∈ (0, 1]` gilt `E[H̄ − C q^{3−δ} x] ≥ q^{t+2}(1/e − 4C q^{−δ} − o(1))`. Für alle großen `q = 2^h + 1` gibt es also ein R2-Array mit `H̄ ≥ C q^{3−δ} x + q^{t+2}/(2e)`.

(c) Sei `μ_q = π_q (1 − 1/s)^{s+2}` (`→ 1/e`). Mit Wahrscheinlichkeit mindestens `μ_q/(2 − μ_q) − 1/8` gilt zugleich `x ≤ 8 c_q q^{t−1}` und `H̄ ≥ μ_q q^{t+2}/2`. Diese Zahl ist für `q ≥ 9` positiv und strebt gegen `1/(2e − 1) − 1/8 > 1/10`. Es gibt also R2-Arrays mit `x ≤ (32 + o(1)) q^{t−1}` und `H̄ ≥ (1/(2e) − o(1)) q^{t+2}`.

*Beweis.* `H̄` und `x` sind Funktionen von `T`; der Erwartungswert von `H̄ − ρ q² x` ist `E[H̄] − ρ q² E[x] > 0`, also ist die Größe für ein `T` positiv. (b) ebenso mit L1 und (3.b). `x ≥ 1` für ungerades `q` (Bespalov). (c) `x ≥ 0`, also `P(x > 8 E[x]) ≤ 1/8` (Markov). `0 ≤ H̄ ≤ M := q^{t+2}` und `E[H̄] = μ_q M`, also `P(H̄ ≥ μ_q M/2) ≥ (μ_q − μ_q/2)/(1 − μ_q/2) = μ_q/(2 − μ_q)`. Für `q = 9` ist `μ_q = 0,2584` und `μ_q/(2 − μ_q) = 0,148 > 1/8`; `μ_q` wächst mit `q` (§3.7). ∎

Damit ist (L-δ) für jedes `δ > 0` widerlegt, auch mit Zusatzterm `o(q^{t+1})`, auch als Mittelwert über die Punktierungen, und zwar auf der Folge `q = 2^h + 1`. Streicht man aus einem Zeugen entbehrliche Zeilen, so fällt `x` und `H̄` fällt nicht (Löcher entstehen nur, wenn Kugeln wegfallen). Die Zeugen dürfen also zeilenminimal gewählt werden. Über kardinalitätsoptimale Arrays sagt L2 nichts.

### 3.5 Folgerung L3: (3.2) ist scharf, einzeln und gekoppelt (Herleitung C)

Die rechte Seite von (3.2) ist höchstens `(q³/2)(1 + 1/q) x`. Wegen `E[H_c] = (1/e − o(1)) q^{t+2}` und `E[x] ≤ (4 + o(1)) q^{t−1}` ist

`E[H_c] ≥ (1/(2e) − o(1)) · (q³/2) E[x]`  für jedes `c`.

Die B2-Lochschranke für `CA(M; n−2, n, q)`, `n = q + 1`, ist also bis auf den Faktor `2e + o(1)` scharf, und zwar schon auf Arrays, die Punktierungen eines Arrays auf `n + 1` Spalten sind, und für alle `k` Punktierungen desselben Arrays zugleich. Die in Stufe 1 gestellte Alternative („ist (3.2) scharf, muss der Beweis die Herkunft aus `n + 1` Spalten benutzen“) entfällt: Auch mit dieser Herkunft gibt es keine bessere in `x` lineare Schranke.

Die Probe `q = 2^m` passt dazu: Dort ist `x = 0` möglich, dann ist die Punktierung ein perfekter Code und `H = 0`. Die Rang-Arrays haben `x > 0` und sind keine gestörten perfekten Codes.

### 3.6 Satz M1: Grenze der Kette (3.6)/(3.7) (Herleitung C)

**Satz M1.** Sei `q = s + 1` und `Φ_q : [0, ∞) → [0, ∞)` mit `Φ_q(x)/x` nicht wachsend, sodass `H̄ ≤ Φ_q(x)` für alle R2-Arrays zum Alphabet `q` gilt. Dann erfüllt die kleinste Zahl `x₀`, die die Kette (P) mit `H̄ ≤ Φ_q(x)` zulässt, also die kleinste Lösung von `k q³ x₀ + 2 q k Φ_q(x₀) ≥ q^t(q³ − V) − V x₀`,

`x₀ ≤ q^t (q³ − V)/(2 q³ k ρ*(q)) = (2e + o(1)) q^{t−2}`.

*Beweis.* Nach L2(a) gibt es zu jedem `ρ < ρ*` ein Array mit Überschuss `x_T` und `Φ_q(x_T) ≥ H̄ > ρ q² x_T`. Für `x ≤ x_T` ist `Φ_q(x) ≥ (x/x_T) Φ_q(x_T) > ρ q² x`. Sei `x₁ = q^t(q³ − V)/(2 q³ k ρ)`. Ist `x₁ ≤ x_T`, so ist `2 q k Φ_q(x₁) > 2 q³ k ρ x₁ = q^t(q³ − V)`, die Ungleichung gilt bei `x₁`, also `x₀ ≤ x₁`. Ist `x₁ > x_T`, so gilt sie schon bei `x_T`: `x_T` ist der Überschuss eines echten Arrays, für das (P) und `H̄ ≤ Φ_q(x_T)` gelten; in diesem Fall ist `x₀ ≤ x_T < x₁`. Grenzübergang `ρ → ρ*`. Mit `k = q + 2`, `ρ* = (1/(4e) − o(1)) q` folgt die Asymptotik. ∎

Lineare und konkave Lochbudgets heben also nur die Konstante, höchstens von 1 auf `2e`. Für den Exponenten braucht es eine Schranke mit wachsendem `Φ(x)/x`, die bei `x ≈ 4 q^{t−1}` den Wert `q^{t+2}/e` zulässt und bei `x = ε q^{t−1}` unter `q^{t+1}/2` liegt: einen Faktor `q` auf einem Intervall der Länge `O(1)` in `x/q^{t−1}`.

### 3.7 Rechnung zu §3

Skripte `rang_*.py`, `rang_core.c` (Subagent Opus nach Vorgabe; exakte Ganzzahlen, Seeds fest). Ausgaben in [`r2_loch/`](r2_loch/).

**Exakt, `q = 3, 5`** ([`rang_exakt.txt`](r2_loch/rang_exakt.txt)). Die sechs Rang-Arrays aus R2-LOCH-DATEN (Seeds `2026120501`–`03`) wurden neu erzeugt: `array_sha256`, `matrix_sha256`, `N` und alle `H_c` stimmen mit §8 dort überein. Dazu Seeds `1..200` (`q = 3`) und `1..40` (`q = 5`). Für jedes `(c, v)` wurde das Loch einmal aus der Definition (Kugeln markieren) und einmal nach Lemma L0 bestimmt, dazu `f_c(v)` nach der Formel in L0:

| | `q = 3` | `q = 5` |
|---|---:|---:|
| geprüfte `(Seed, c, v)` | 82 215 | 4 703 125 |
| Löcher, Definition = Kriterium | 2 942 | 766 736 |
| Abweichungen Loch | 0 | 0 |
| Abweichungen `f_c(v)` unter `E(v)` | 0 | 0 |
| Fälle ohne `E(v)`, davon mit `f = 0` | 33 937, 0 | 387 669, 0 |
| Mittel `H_c` (Zusatz-Seeds) gegen `E[H_c]` | 2,888 gegen 2,947 (`z = −0,39`) | 2547,9 gegen 2553,02 (`z = −0,25`) |
| Mittel `N` gegen `E|A_T|` | 53,25 gegen 54,40 (`z = −0,56`) | 1626,5 gegen 1620,73 (`z = 0,12`) |

**Stichprobe, `q = 9, 17`** ([`rang_mc.txt`](r2_loch/rang_mc.txt); je ein festes `T`, Seed `2026120601`; Stichproben-Seed `2026120602`). Loch nach Definition (Rangtests aller `q²(q+1)` Nachbarwörter) gegen Kriterium: 0 Abweichungen bei 20 000 bzw. 4 000 Punkten.

| `q` | Lochanteil (Stichprobe) | L1 | `x/q^t` (Zellstichprobe) | `E[x]/q^t` | `H/(q²x)` geschätzt | `ρ*(q)` |
|---:|---:|---:|---:|---:|---:|---:|
| 9 | 0,2623 ± 0,0031 | 0,2584 | 0,680 ± 0,025 | 0,627 | 0,386 ± 0,015 | 0,412 |
| 17 | 0,3103 ± 0,0073 | 0,3117 | 0,280 ± 0,035 | 0,279 | 1,11 ± 0,14 | 1,115 |

**Erwartungswerte, exakt** ([`rang_erwartung.txt`](r2_loch/rang_erwartung.txt)):

| `q` | `E[H_c]/q^{t+2}` | `E[x]/q^{t−1}` | `ρ*(q) = E[H̄]/(q² E[x])` | `E[H̄]/((q³/2) E[x])` |
|---:|---:|---:|---:|---:|
| 3 | 0,0364 | 15,13 | 0,0072 | 0,0048 |
| 5 | 0,1634 | 7,966 | 0,1026 | 0,0410 |
| 9 | 0,2584 | 5,641 | 0,4122 | 0,0916 |
| 17 | 0,3117 | 4,750 | 1,115 | 0,1312 |
| 33 | 0,3394 | 4,359 | 2,570 | 0,1557 |
| 65 | 0,3536 | 4,176 | 5,504 | 0,1694 |
| 129 | 0,3607 | 4,087 | 11,39 | 0,1765 |
| 257 | 0,3643 | 4,043 | 23,16 | 0,1802 |

Die letzte Spalte strebt gegen `1/(2e) = 0,1839`. Bei `q ≤ 9` liegt `ρ*` unter `8/25`: Die Beobachtung in R2-LOCH-DATEN war richtig gerechnet, aber ein Effekt kleiner `q`. Ein einzelnes Array mit `H̄/(q²x) > 1` liegt als Datei nicht vor (bei `q = 17` hat es etwa `6 · 10^{19}` Zeilen); der Beleg für `q ≥ 17` ist L1/L2 (Herleitung) plus die Stichprobe.

## 4. Stufe 2: Lokale Struktur – wo der Faktor `q` sitzt

### 4.1 Bilanz einer Punktierung (Herleitung C, Umformung von §7 in R2-K)

Sei `U` die Menge der verschiedenen Wörter einer Punktierung, `M′ = |U| = q^{n−2} + e′`. Für `v ∉ U` sei `a(v)` die Zahl der besetzten Achsengeraden durch `v`, `L = Σ_g (|U ∩ g| − 1)` über die besetzten Geraden. Aus `Σ_{v ∉ U} a(v) = q(nM′ − L) − nM′` und `H = q^n − M′ − #{v ∉ U : a(v) > 0}` folgt die Identität

`H = −q² e′ + q L + Σ_{v ∉ U} (a(v) − 1)^+`.  (4.1)

B2-H entsteht daraus durch `(a − 1)^+ ≤ C(a, 2)`, die Flächenzählung `Σ_{v ∉ U} C(a(v), 2) = Σ_F (a_F b_F − m_F)` und `(a_F − 1)(b_F − 1) ≤ min(z_F, q−1)²`. Je Orientierung ist `Σ_F z_F = e′`.

- Flächen mit zwei Zeilen im Abstand 2 (`z_F = 1`) geben je Überschusseinheit zwei Kreuzungspunkte. Bestünde aller Überschuss aus solchen Paaren und wäre `L = 0`, so wäre `H ≤ −q² e′ + 2 C(n,2) e′ = q e′`.
- Der Term `q³ x/2` in (3.2) braucht Flächen, in denen `q` Zeilen eine Permutation bilden (`a_F = b_F = q`, `z_F = q − 1`): `(q − 1)²` Kreuzungen für `q − 1` Überschuss, also `q − 1` je Einheit, in allen `C(n, 2)` Orientierungen.

Eine Schranke `H ≤ C q² x` hieße: Im Mittel tragen die Überschussflächen nur `O(1)` Zeilen. (3.2) verliert den Faktor `q` also nicht durch grobes Abschätzen, sondern erlaubt volle Permutationsflächen. §4.2 zeigt, dass echte R2-Arrays sie haben.

### 4.2 Zellen der Rang-Arrays (Herleitung C; Rechnung)

Im vollen Array entspricht einer Fläche der Punktierung `c` in Orientierung `{a, b}` eine **Zelle**: `t` Spalten `T` fest (`τ ∈ Q^T`), das Tripel `S = {a, b, c}` frei. Jede Zelle enthält `1 + z` Zeilen, je Tripel ist `Σ_τ z = x`.

**Lemma L4.** Im Rang-Array seien die `t` Vektoren `T_i(τ_i)` (`i ∈ T`) unabhängig, `X` ihr Erzeugnis, `Λ : (K²)³ → K^D/X ≅ K⁵`, `Λ(λ_a, λ_b, λ_c) = Σ_{i ∈ S} T_i(λ_i) mod X`. Die Zeilen der Zelle sind genau die Symboltripel `([λ_a], [λ_b], [λ_c])`, zu denen es ein `κ ∈ ker Λ ∖ {0}` mit `κ_i ∈ K λ_i` für alle `i ∈ S` gibt. Insbesondere:

1. `Rang Λ = 5`, `ker Λ = Kκ`, alle `κ_i ≠ 0`: genau eine Zeile.
2. `Rang Λ = 5`, genau ein `κ_i = 0`: `q` Zeilen auf einer Achsengeraden (Richtung `i`).
3. `Rang Λ = 4` und alle drei Projektionen `ker Λ → K²` injektiv: genau `q` Zeilen, die sich paarweise in allen drei freien Stellen unterscheiden (volle 3D-Permutation).

*Beweis.* `T_a(α), T_b(β), T_c(γ)` sind modulo `X` genau dann abhängig, wenn es Skalare `(c_a, c_b, c_c) ≠ 0` mit `Λ(c_a λ_a, c_b λ_b, c_c λ_c) = 0` gibt. Mit (S1) folgen 1 und 2. In 3 ist jedes `κ ≠ 0` aus dem zweidimensionalen Kern in allen Komponenten ungleich null, und `[κ] ↦ [κ_i]` ist für jedes `i` eine Bijektion von `P(ker Λ)` auf die `q` Symbole. ∎

Für gleichverteilte `T_i` ist die Matrix von `Λ` eine gleichverteilte `5 × 6`-Matrix. `P(Rang 4) = s^{−2}(1 + O(1/s))`, und Fall 3 hat dieselbe Ordnung. Je Tripel liegen also etwa `q^t/s²` volle Permutationszellen vor, mit zusammen etwa `q^{t−1}` Überschuss: rund ein Viertel von `x ≈ 4 q^{t−1}`. Die übrigen drei Viertel sind Geradenzellen (Fall 2, je Richtung `≈ q^t/s²` Zellen).

In der Punktierung `c` gibt jede volle Permutationszelle eine Fläche mit `(q − 1)²` Kreuzungspunkten. Das sind `C(n, 2) · q^t s^{−2} (q−1)² ≈ q^{t+2}/2` Kreuzungen auf `q^{t+2}` Wörtern, passend zu `E[C(f, 2)] = 1/2` für Poisson(1). Die Rang-Arrays tragen also genau die Struktur, die (3.2) scharf macht, in jedem der `C(k, 3)` Tripel.

**Rechnung** ([`rang_zellen.txt`](r2_loch/rang_zellen.txt), [`rang_mc.txt`](r2_loch/rang_mc.txt)). Zellen nach Zeilenmuster: „perm3“ = paarweise in allen drei freien Stellen verschieden, „Gerade“ = alle Zeilen auf einer Achsengeraden, „sonst“ = alles andere (entartete `Λ`).

| `q` | Zellen | perm3 (alle mit `m = q`) | Gerade (alle `m = q`) | sonst | Überschussanteil perm3 / Gerade / sonst |
|---:|---|---:|---:|---:|---|
| 5 (Seed `…501`, alle 21 875 Zellen) | exakt | 674 | 3 436 | 1 339 | 8 % / 41 % / 51 % |
| 9 (20 000 Zellen, Stichprobe) | Stichprobe | 205 | 938 | 175 | 12 % / 55 % / 33 % |
| 17 (4 000 Zellen, Stichprobe) | Stichprobe | 18 | 44 | 4 | 26 % / 63 % / 11 % |

Alle perm3- und Geradenzellen haben genau `q` Zeilen, wie in L4. Der Anteil „sonst“ fällt mit `q`; die Aufteilung nähert sich `1/4 : 3/4`. Bei `q = 5` ist für jedes der 35 Tripel die Summe der Zellüberschüsse gleich `x = 960`.

### 4.3 Dreieckswörter (Herleitung C, Randbemerkung)

Für `w ∈ W` sei `G_w` der Multigraph auf `[k]` aus den Trägern der Zeilen im Abstand 2, `d_c = f_c(p_c w)` der Grad von `c`, `o_w = Σ_c (d_c − 1)^+`, `h_w = #{c : d_c = 0}`. Dann ist `o_w − h_w = 2a₂(w) − k` ungerade, also `h_w ≥ 1`, falls `o_w` gerade ist. Summiert:

`Σ_{w ∈ W} (o_w + [o_w ungerade]) ≥ |W| − S_W`, `S_W = Σ_{w ∈ W} (2a₂(w) − k) ≤ k q³ x`.  (4.2)

R2-K benutzt nur `[o_w ungerade] ≤ o_w`. In einer vollen Permutationszelle mit Zeilen `(α_i, β_i, γ_i)` sind die Urbilder der Kreuzungspunkte in `W` genau die Wörter `(α_i, β_j, γ_l)` mit `i, j, l` verschieden; dort bilden drei Zeilen ein Dreieck auf `{a, b, c}`, also `o_w ≥ 3`. Überdeckungsüberschuss aus schweren Zellen fällt in Dreierpaketen an und ist für die Parität um den Faktor `3/2` weniger wert. Das könnte die Konstante in R2-K von 1 auf `3/2` heben (D, nicht ausgeführt: Zellen mit wiederholten Koordinaten und Überlagerung mehrerer Zellen wären einzeln zu behandeln). Am Exponenten ändert es nach M1 nichts.

## 5. Zweite Probe: Coset-Lifts `L_t(R)` und LIN-2D

### 5.1 Lemma Q1: Löcher im Quotientenraum (Herleitung C)

`q` Primzahlpotenz, `F = F_q`, `R ⊂ F⁴` eine Vertreterliste, für die `M(R)` ein `CA(m; 2, q+2, q)` ist; `L_t(R)` der Lift (Aussage A, B), hier `t = q − 1`. Für `w ∈ F^{q+2}` sei `P_w` das Polynom vom Grad `≤ q − 1` mit `P_w(ξ) = w_ξ` und

`σ(w) = (co_{q−3}, co_{q−2}, co_{q−1}, w_q, w_{q+1}) ∈ F⁵`

(Koeffizienten von `P_w`). `σ` ist linear und surjektiv, und `w` ist genau dann Zeile von `L_t(R)`, wenn `σ(w) ∈ Σ := {(c, d, 0, a, b) : (c, d, a, b) ∈ R}`. Sei `g_i = σ(e_i)`; für `q ≥ 5` ist `g_ξ = −(ξ², ξ, 1, 0, 0)` für die Auswertungsspalten, `g_q = (0,0,0,1,0)`, `g_{q+1} = (0,0,0,0,1)`.

**Lemma Q1.** Für die Punktierung `c` ist `H_c = q^{t−2} h_c`, wobei `h_c` die Zahl der Nebenklassen `ζ + F g_c` in `F⁵` ist (es gibt `q⁴`), die keinen Punkt von `Σ + ⋃_{b ≠ c} F g_b` enthalten.

*Beweis.* Sei `v` ein punktiertes Wort und `w` ein Urbild. `v` ist überdeckt, wenn es `b ≠ c`, `λ, μ ∈ F` mit `w + λ e_c + μ e_b ∈ L_t(R)` gibt, also `σ(w) + λ g_c + μ g_b ∈ Σ`. Das hängt nur von der Klasse `σ(w) + F g_c` ab. Die Abbildung `v ↦ σ(w) + F g_c` ist linear und surjektiv von `F^{q+1}` auf `F⁵/F g_c`, ihr Kern hat `q^{q+1−4} = q^{t−2}` Elemente. ∎

Für die Auswertungsspalte `ξ₀` ist die Klasse von `(c, d, e, a, b)` durch `(P₀, a, b)` mit `P₀ = (c − e ξ₀², d − e ξ₀)` gegeben. Über eine zweite Auswertungsspalte `ξ₁` erreicht man von ihr aus genau die Punkte `(c′, d′, 0, a, b)` mit `(c′, d′)` auf der Geraden durch `P₀` in Richtung `(ξ₀ + ξ₁, 1)`. Das sind `q − 1` der `q + 1` Richtungen. Hat `(a, b)` nur einen Vertreter, so ist die Klasse höchstens dann ein Loch, wenn `P₀` auf einer der beiden fehlenden Geraden durch ihn liegt. Für Listen mit `m = (1 + o(1)) q²` erwartet man daher in den Auswertungsspalten einen Lochanteil der Ordnung `1/q`, nicht `1/e` (D; Zahlen in §5.2).

Für die Zusatzspalte `a` (ebenso `b`) ist die Lage anders: Die Klasse von `(c, d, e, a, b)` mit `e ≠ 0` wird nur über eine Auswertungsspalte `ξ` erreicht, und zwar genau dann, wenn einer der `q` Punkte `(c − e ξ², d − e ξ)` einer Parabel zu einem Vertreter `(·, ·, a′, b)` gehört. Bei festem `b` gibt es etwa `q` solche Punkte unter `q²`. Dort ist ein Lochanteil konstanter Ordnung möglich (D; Zahlen in §5.2).

### 5.2 Rechnung ([`lift_loecher.txt`](r2_loch/lift_loecher.txt))

Skript `lift_loecher.py` mit `quot_mark.c`, `v2_brute.c` (Subagent Opus nach Vorgabe); es benutzt `read_reps`, `m_rows`, `lift` aus `scripts/phase7_lift.py`, `GeneralGF` und `build` aus `scripts/pruefer/lineare_listen_2d.py` unverändert.

**Prüfung von Q1.** `g_ξ = −(ξ², ξ, 1, 0, 0)` durch Interpolation bestätigt für `q = 5, 7, 8, 9, 11, 25, 49, 81, 121`. Direkte Zählung (Lift ausgeschrieben, Kugeln markiert) gegen `q^{t−2} h_c`:

| Array | `N` | Punktierungen | direkt = Quotient |
|---|---:|---|---|
| `L_4(R)`, `data/phase7/R_q5_m34.txt` | 850 | alle 7 | ja: `H = (1275, 1200, 1325, 1250, 1200, 0, 350)` |
| `L_6(R)`, `data/phase7/R_q7_m68.txt` | 163 268 | alle 9 | ja: `H = (405769, 400967, 396165, 408170, 412972, 398566, 403368, 67228, 86436)` |
| `L_8(R)`, LIN-2D `q = 9`, `m = 105` | 55 801 305 | Spalte 0 und Spalte `a` | ja: `357 128 352 = 9⁶ · 672` und `612 220 032 = 9⁶ · 1152` |

Bei `q = 5, 7` wurde zusätzlich die Stärke `t` vollständig nachgezählt (0 fehlende Tupel). Der Lift für `q = 7` hat als kanonischer Text den SHA-256 `3b6030f0…f1c12e`, laut Ausgabe gleich dem des Tabellen-Arrays `CA(163268; 6, 9, 7)`; seine `H_c` sind die aus R2-LOCH-DATEN. Das Tabellen-Array für `q = 7` ist also dieser Lift. Das Tabellen-Array für `q = 5` (`N = 825`, R2-LOCH-DATEN) ist ein anderes Array als `L_4(R)` mit `m = 34`.

**LIN-2D, `q = s²` ungerade.** `m = q² + qs − s`, `y = m − q² = s(q − 1)`, `x = y q^{t−2}`; `h_c = H_c/q^{t−2}`, `ρ_c = H_c/(q² x) = h_c/(q² y)`. Listen `q = 9, 25` aus dem Repo (SHA-256 gegen `SHA256SUMS`), `q = 49, 81, 121` mit `build` erzeugt; für alle ist `M(R)` ein `CA(m; 2, q+2, q)` (0 fehlende Paare).

| `q` | `m` | `h` Auswertungsspalte (typisch) | `h` Spalten `a`, `b` | Mittel `h/q⁴` | Mittel `ρ` | `max_c ρ_c` | `H_c/B` (min–max) |
|---:|---:|---:|---:|---:|---:|---:|---|
| 9 | 105 | 672 | 1 152 | 0,1181 | 0,398 | 16/27 = 0,593 | 0,085–0,148 |
| 25 | 745 | 22 080 | 96 000 | 0,0707 | 0,368 | 32/25 = 1,28 | 0,025–0,107 |
| 49 | 2 737 | 189 504 | 1 580 544 | 0,0424 | 0,303 | 96/49 = 1,96 | 0,0098–0,082 |
| 81 | 7 281 | 910 080 | 12 441 600 | 0,0276 | 0,252 | 640/243 = 2,63 | 0,0048–0,066 |
| 121 | 15 961 | 3 141 600 | 63 888 000 | 0,0193 | 0,214 | 400/121 = 3,31 | 0,0027–0,055 |

`B` ist die rechte Seite von (3.2). Je `q` nehmen die Auswertungsspalten drei Werte an: den typischen, bei `s − 2` Spalten einen um `q − 1` kleineren, bei einer Spalte einen größeren (`848, 23712, 196128, 928640, 3183600`). An allen fünf `q` gilt exakt (angepasst, nicht bewiesen):

`h_typ = 2 s (s − 1)(q − 1)(q − 2)`,  `h_a = h_b = s³ (s − 1)(q − 1)²/3`,  `ρ_a = (s − 1)²(s + 1)/(3 s²)`.

Befund:

- Auswertungsspalten: Lochanteil `≈ 2/q`, wie in §5.1 erwartet; `H_c/B` fällt mit `q`.
- Zusatzspalten: Lochanteil `(s−1)(q−1)²/(3s⁵) → 1/3` und `ρ_a ≈ √q/3`. Die Schranke `max_c H_c ≤ C q² x` ist damit an expliziten Arrays falsch; `ρ_a > 8/25` ab `q = 9`, `ρ_a > 1` ab `q = 25`. Als Zeuge gegen `max_c H_c ≤ C q^{3−δ} x` reicht LIN-2D für `δ > 1/2` (soweit die Formel für `ρ_a` über `q = 121` hinaus gilt).
- Mittel über die `k` Punktierungen: `ρ̄` fällt (mit den Formeln wie `(8/3)/√q`). Gegen die gemittelte Form (L-δ) ist LIN-2D kein Zeuge; dafür stehen die Rang-Arrays.
- Auch hier bleibt `H_c/B ≤ 0,15`: (3.2) wird von Lifts nicht annähernd erreicht, von Rang-Arrays bis auf `2e`.

**Weitere Lifts (gleiche Methode).**

| Liste | `q` | `m` | `h` Auswertungsspalten | `h_a` / `h_b` | Mittel `ρ` | `max ρ` |
|---|---:|---:|---|---|---:|---:|
| `phase7/R_q5_m34` | 5 | 34 | 48–53 | 0 / 14 | 0,168 | 0,236 |
| `phase7/R_q7_m68` | 7 | 68 | 165–172 | 28 / 36 | 0,148 | 0,185 |
| `phase7/R_q8_m91` | 8 | 91 | 255 | 24 / 16 | 0,120 | 0,148 |
| `phase7/R_q9_m116` | 9 | 116 | 389–415 | 91 / 27 | 0,119 | 0,146 |
| `phase7/R_q11_m175` | 11 | 175 | 798–822 | 225 / 0 | 0,107 | 0,126 |
| `phase8_baer_v2/R_q9_v9_r1_m111` | 9 | 111 | 532–584 | 864 / 864 | 0,249 | 0,356 |
| `phase8_baer_v2/R_q25_v25_r2_m795` | 25 | 795 | 19 333–19 649 | 80 000 / 80 000 | 0,225 | 0,753 |
| `phase8_baer_v2/R_q49_v49_r3_m2905` | 49 | 2 905 | 172 861–173 871 | 1 382 976 / 1 382 976 | 0,182 | 1,143 |

`q = 8` ist gerade und steht nur als Vergleich. Bei den Suchlisten (`phase7`) sind die Zusatzspalten fast lochfrei, bei den Kegel-Bauarten (Baer, LIN-2D) tragen sie die meisten Löcher. Der Lochanteil einer Punktierung hängt also stark von der Bauart und von der Spalte ab; eine Zahl `H_c/(q² x)`, die für alle Arrays beschränkt wäre, gibt es weder im Maximum (LIN-2D) noch im Mittel (Rang-Arrays).

## 6. Einzel-Arrays bei kleinem `q` (Rechnung)

Stufe 1 fragt auch bei kleinem `q`, wie groß `H` für ein einzelnes `CA(q^{n−2} + x; n−2, n, q)`, `n = q + 1`, werden kann, ohne Herkunft aus `n + 1` Spalten. Skript `suche_einzel.py` (Subagent Sonnet nach Vorgabe; CP-SAT aus `ortools 9.15`, 3 Threads, Seed 1), Ausgabe [`suche_einzel.txt`](r2_loch/suche_einzel.txt). Der Lauf ist ein **Teilergebnis**: Zeitlimits, nicht alle Fälle entschieden.

**`q = 3`, `n = 4`:** Mengen aus genau `9 + x` verschiedenen Wörtern, die ein `CA(9 + x; 2, 4, 3)` sind; maximiert wird `H`. `B(x)` ist die rechte Seite von B2-H.

| `x` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| größtes gefundenes `H` | 0 | 0 | 6 | 9 | 14 | 15 | 18 | 16 | 16 | 15 |
| Status CP-SAT | opt. | opt. | `≤ 15` | `≤ 15` | `≤ 15` | opt. | opt. | opt. | opt. | opt. |
| `B(x)` | 0 | 3 | 18 | 21 | 36 | 39 | 54 | 57 | 72 | 75 |
| `H/(q² x)` | – | 0 | 1/3 | 1/3 | 7/18 | 1/3 | 1/3 | 16/63 | 2/9 | 5/27 |

„opt.“ heißt: vom Solver als Optimum gemeldet, mit Symmetriebrechung (ein Loch in `0000`, Ordnung von Spalten und Symbolen) und Zusatzschnitten; ein Programm, nicht unabhängig bestätigt. Bei `x = 2, 3, 4` ist nur die untere Schranke belegt. Die zehn Zeugen-Arrays stehen in der Ausgabe. Ich habe sie mit einem eigenen kurzen Programm nachgezählt (Stärke 2, Lochzahl aus der Definition): alle zehn stimmen. Hinzufügen oder Streichen eines Wortes führt bei keinem Zeugen über einen als optimal gemeldeten Nachbarwert. Mit Zeilenvielfachheit ist das Maximum monoton in `x` (also `18` für `x ≥ 6`, soweit gerechnet).

Befund: Schon bei `q = 3` erreichen einzelne `CA(M; 2, 4, 3)` `H/(q² x) = 1/3 > 8/25` (bei `x = 4` mindestens `7/18`). B2-H wird nicht erreicht (`H/B ≤ 14/36`). Ob diese Arrays Punktierungen eines `CA(·; 2, 5, 3)` sind, wurde nicht geprüft.

**`q = 5`, `n = 6`, Quotientenmodell:** `U(Σ)` = Urbild einer Menge `Σ ⊂ F_5³`, `|Σ| = 5 + y`, unter der Syndromabbildung mit den `n` Spalten auf einem Kegelschnitt; `M = (5 + y) · 125`, `x = 125 y`, `H = 125 h`. Je Instanz 60 s. Kein Optimum bewiesen (obere Solver-Schranken 52–55), `y = 1, 2` unentschieden. Gefunden: `h = 18, 32, 28, 26, 25, 24, 23, 22` für `y = 3, …, 10`, größtes `h/(q² y) = 8/25` bei `y = 4`. Für `y = 3, 6, 10` wurde `U(Σ)` ausgeschrieben und direkt geprüft (`CA(M; 4, 6, 5)`, Lochzahl `= 125 h`). Belegart: zeitbegrenzte Suche, nur untere Schranken für das Maximum; kein Befund über das Maximum selbst. `q = 7, 9` nicht gelaufen.

Für die Frage des Auftrags tragen diese Läufe wenig: Die Antwort auf Stufe 1 steht in L3 (Rang-Arrays, alle `q = s + 1`).

## 7. Stufe 3: Was nach dem Gegenzeugen bleibt (D)

Kein Beweisversuch einer Lochschranke: Die Zielform ist falsch. Zur Einordnung für einen Folgeauftrag:

**Tot (durch L2, auf `q = 2^h + 1`):** `H̄ ≤ C q^{3−δ} x` für jedes `δ > 0`; dasselbe mit `+ o(q^{t+1})`; jede Schranke `H̄ ≤ q^{t+1} ψ(x/q^{t−1})` mit von `q` unabhängigem, auf `[0, 33]` beschränktem `ψ` (L2(c)); nach M1 jeder Exponentengewinn über lineare oder konkave Budgets. Nach Rechnung tot ist auch die `x`-freie Umkehrform „`H̄ + C q² x ≥ c q^{t+2}`“ (mit (3.2) gäbe sie sofort `x ≥ (2c − o(1)) q^{t−1}`): Auf LIN-2D ist `(H̄ + C q² x)/q^{t+2} = h̄/q⁴ + C y/q²` gleich `0,118 + 0,30 C`, `0,071 + 0,19 C`, `0,042 + 0,14 C`, `0,028 + 0,11 C`, `0,019 + 0,09 C` für `q = 9, …, 121` und fällt mit den Formeln aus §5.2 wie `8/(3q) + C/√q`.

**Nicht widerlegt, aber an bekannten Arrays leer:** `H̄ ≤ C q² x + C′ x²/q^{t−4}`, allgemeiner `H̄ ≤ C q² x + C′ q^{t+2} (x/q^{t−1})^j`. Mit (P) folgte `Δ = Ω(q^{t−1−1/j})`, für `j = 2` also `δ = 1/2`. Auf Rang-Arrays (`x ≈ 4q^{t−1}`), LIN-2D (`x ≈ q^{t−1/2}`) und den Tabellen-Arrays ist der zweite Term mindestens von der Ordnung der trivialen Schranke `q^{t+2}`. Die Aussage ist global formuliert, hat aber Gehalt nur für `x < q^{t−1}`, wo kein Array bekannt ist. Nach der korrigierten Pflichtprobe ist sie damit weder bestätigt noch ein geprüftes Zwischenziel.

**Kernfrage.** Mit `D̄ = q^{−k} Σ_w Σ_c |f_c(p_c w) − 1| = (k q³ x + 2 q k H̄)/q^k` sagt die Parität `D̄ ≥ 1 − o(1)` und (3.2) `D̄ ≤ (1 + o(1)) x/q^{t−2}`. Das Ziel `Δ ≥ c q^{t−1}` ist gleichwertig dazu, dass kein Array `D̄ ≤ ε q` bei `x ≤ ε q^{t−1}` hat. Die Rang-Arrays haben `D̄ ≈ 2k/e`: Jedes `G_w` hat dort `Θ(q)` isolierte Ecken. Ein hypothetisches kleines Array hätte dieselbe Art schwerer Zellen (§4.2), nur um den Faktor `q` dünner und so gelegt, dass ihre Kreuzungspunkte fast disjunkt sind und fast jedes `G_w` ein fast perfektes Matching ist. Auszuschließen ist diese Packung; die Zählgrößen der Kette (Überschuss je Zelle, Löcher je Punktierung) unterscheiden sie nicht von den Rang-Arrays. Kandidaten für eine neue Größe: die Verteilung der Dreieckswörter (§4.3), also `Σ_W [o_w ≥ 3]` gegen `Σ_W [o_w = 1]`, und die Konsistenz von `G_w` entlang einer Achsengeraden (die `q − 1` Wörter einer Geraden über einem einfach überdeckten punktierten Wort teilen sich dieselbe Kante). Beides ist nicht ausgearbeitet.

## 8. Rechnungen und Reproduktion

Hardware: Cloud-Container, Intel Xeon 2,10 GHz, 4 Kerne (1 Thread je Kern), 15 GB RAM. Python 3.13.18, numpy 2.5.3, gcc 13.3.0. Alle Skripte in [`scripts/fernziel/r2_loch/`](../../scripts/fernziel/r2_loch/), Ausgaben in [`r2_loch/`](r2_loch/). Exakte Ganzzahlen; Seeds fest und in den Ausgaben genannt; keine Zeitangaben in den Ausgabedateien. Die C-Helfer werden von den Python-Skripten selbst übersetzt.

| Lauf-ID | Befehl (aus dem Repo-Wurzelverzeichnis) | Laufzeit | Ausgabe | SHA-256 der Ausgabe |
|---|---|---:|---|---|
| `R2-LOCH-RANG` | `python3 scripts/fernziel/r2_loch/rang_exakt.py` | 4,1 s | `rang_exakt.txt` | `cb859693a79474f3a6418e27518c79133cf85aa57a3cc0c574406fc72f370bfb` |
| | `python3 scripts/fernziel/r2_loch/rang_zellen.py` | 0,3 s | `rang_zellen.txt` | `ebf2c9de2bd4ef58068bab0ae6cceadf45392b30f9a47709b358339dcc8e3188` |
| | `python3 scripts/fernziel/r2_loch/rang_mc.py` | 4,6 s | `rang_mc.txt` | `ee2723a135de397f695d02da1f1c2069ca9aff7c741b831752c56614e9ec0b9d` |
| | `python3 scripts/fernziel/r2_loch/rang_erwartung.py` | 1,0 s | `rang_erwartung.txt` | `e16ab48ad89fb31336039d71e2cc56910d843af410719dc076250eea6cf2dbae` |
| `R2-LOCH-LIFT` | `python3 scripts/fernziel/r2_loch/lift_loecher.py --out docs/fernziel/r2_loch/lift_loecher.txt --lin2d-dir <tmp>/lin2d --build-dir <tmp>/build --v2` | 6 min 26 s | `lift_loecher.txt` | `de174c2f1a299cb395765cdca1074ebbc0326f23eac94aa73cca9927a5b7b41d` |
| `R2-LOCH-SUCHE` | `python3 scripts/fernziel/r2_loch/suche_einzel.py --part c1 --out <tmp>/c1.txt`; `… --part c2:5 --out <tmp>/c2_5.txt`; `… --assemble docs/fernziel/r2_loch/suche_einzel.txt <tmp>/c1.txt <tmp>/c2_5.txt` (braucht `pip install ortools`) | ≈ 10 min + 8 min (parallel) | `suche_einzel.txt` | `665200f1b461349490589b634d60c4684ce834dd1ef8611aa3fb702f2f9b44d2` |

Die `rang_*`-Ausgaben sind in zwei Läufen bytegleich. `suche_einzel.txt` ist nicht bitgenau reproduzierbar (CP-SAT mit mehreren Threads und Zeitlimit; die beiden Teile liefen gleichzeitig auf 4 Kernen). In dieser Datei wurde eine Zeile von Hand berichtigt: Die Zusammenfassung meldete für `y = 1, 2` fälschlich „unlösbar bewiesen“, richtig ist „unentschieden“; das Skript wurde an dieser Stelle geändert und danach nicht neu gestartet. Zielzellen: `CA(q^t + x; q−1, q+2, q)`, bei den Rang-Arrays `q = 3, 5` (vollständig aufgezählt, `N` zwischen 47 und 2 030) und `q = 9, 17` (nur Stichprobe über Rangtests, kein Array ausgeschrieben); bei den Lifts `q = 5, 7, 9` ausgeschrieben, sonst Quotientenrechnung in `F_q⁵`. Durchsatz: `rang_exakt` rund `1,2 · 10⁶` geprüfte `(c, v)` je Sekunde; `v2_brute` `5,6 · 10⁷` Zeilen mit je `q²`-Kugel in 37 s bzw. 55 s je Punktierung. Kein Suchlauf mit Zügen, kein Tabellenanspruch, nichts unter `results/`.

Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer, `python3 verifiers/test_verifiers.py` 23/23 (Verifier nach `README.md` übersetzt, Binärdatei per `.gitignore` nicht im Repo). Geschützte Pfade ohne Diff.

Nicht nachgerechnet: die `H_c` der Tabellen-Arrays `q = 3, 5` (aus R2-LOCH-DATEN übernommen). Die Stichproben bei `q = 9, 17` beziehen sich auf je ein `T`; die Aussage für `q ≥ 17` ruht auf L1/L2.

## 9. Prüfliste für Claude

1. **Konvention (§3.1):** Stimmt die Beschreibung von `A_T` mit RA1 und mit `rank_array` in R2-LOCH-DATEN §7 überein (Symbolvektoren `(1, a)`, `(0, 1)`; `D = q + 4`)? (S1), (S2).
2. **L0:** Zerlegung von `f_c(v)` nach der Abweichstelle `b`; Fall ohne `E(v)` (beide Unterfälle geben eine Zeile im Abstand 0); unter `E(v)`: Koeffizient `ρ ≠ 0`, Eindeutigkeit von `β` und `γ`, `m_b ∈ {1, q}`. Zeilen mit `β = v_b` kommen unter `E(v)` nicht vor.
3. **L1:** Unabhängigkeit der `y_b` von `(x_i, p_c, r_c)`; `P(E) = ∏_{i=2}^{q+4}(1 − s^{−i})` (es sind `k + 1 = D − 1` Vektoren); Exponent `s + 2 = |I|`.
4. **L2:** Schluss vom Erwartungswert auf ein `T`; (3.b) aus RA2; `ρ*(q) → ∞`; in (c) die beiden Markov-Schritte. Kein Schluss auf kardinalitätsoptimale Arrays.
5. **L3/M1:** Faktor `2e`; in M1 die Fallunterscheidung `x₁ ≤ x_T` / `x₁ > x_T` und die Voraussetzung „`Φ(x)/x` nicht wachsend“.
6. **L4:** Beschreibung der Zellzeilen über `ker Λ`; Fall 3 gibt volle 3D-Permutation. Die Wahrscheinlichkeiten sind nur der Ordnung nach angegeben.
7. **Q1:** Kern der Abbildung `v ↦ σ(w) + F g_c`; Formel für `g_ξ` (gilt für `q ≥ 5`).
8. **Rechnungen (§8):** Hashes der Rang-Arrays gegen R2-LOCH-DATEN; null Abweichungen Kriterium gegen Definition; Mittelwerte gegen L1; Q1 gegen direkte Zählung bei `q = 5, 7` und LIN-2D `q = 9`; LIN-2D-Tabelle und die angepassten Formeln (nicht bewiesen); §6 ist nur ein Teilergebnis (Optimalität von einem Solver gemeldet).
9. **Einordnung:** Abbruch A betrifft die Zielform, nicht die Zielschranke `Δ = Ω(q^{t−1})`. §7 ist D.

**Tafelvorschlag (nicht eingetragen):** R2, Zeile „Methodengrenze, Parität“: Satz „an den echten Arrays `q = 3, 5, 7` gilt `max H_i/(q²x) ≤ 8/25`“ ergänzen um: „Globale Lochschranke `H̄ ≤ C q^{3−δ} x` für jedes `δ > 0` falsch: Rang-Arrays auf `q = 2^h + 1` haben `E[H_c] = (1/e − o(1)) q^{t+2}` bei `E[x] ≤ (4 + o(1)) q^{t−1}`; (3.2) scharf bis auf `2e`; lineare und konkave Lochbudgets geben höchstens `(2e + o(1)) q^{t−2}` (R2-LOCH, C).“
