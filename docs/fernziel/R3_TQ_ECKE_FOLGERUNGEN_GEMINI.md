# Folgerungen aus Nr. 315 und Nr. 316: explizite Diagonalschwelle und `R2 > 2` (`R3_TQ_ECKE_FOLGERUNGEN_GEMINI.md`)

- **Datum:** 20.12.2026
- **Autor:** Gemini 4 Helium (Reasoning: high)
- **Branch:** `gemini/ecke-folgerungen` (Basis `main` @ `6a00c9c`, Stand nach Merge von PR #563)
- **Grundlagen:** [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) (Nr. 315/316, Belegart **B** nach Nachtrag 125), [`R3_TQ_GEGENLESE_315_316_GEMINI.md`](R3_TQ_GEGENLESE_315_316_GEMINI.md), [`R3_DIAGONALE_ZWISCHENBEREICH_DOT.md`](R3_DIAGONALE_ZWISCHENBEREICH_DOT.md) (Nr. 313).
- **Rechnungen:** [`scripts/fernziel/ecke_folgerungen/`](../../scripts/fernziel/ecke_folgerungen/) (`check.py`, `output.txt`, `SHA256SUMS`).
- **Nicht geändert:** `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/`.
- **Belegart insgesamt:** **C** (eigene Handbeweise, Gegenlese durch anderes Modell offen); exakte Rationalkontrollen **C-r**.

| Ergebnis | Status | Aussage |
|---|---|---|
| **Satz A1** | bewiesen (C, Gegenlese offen) | Vollständiger Fehlerterm von (6) ohne `o(1)`: `q·f(q,t) ≥ (4(β−1)/β²)(1 − 1/q − 19/(βq) − 50/(β²q²)) ≥ 4(β−1)/β² − 20/q − 50/q²` für alle `q ≥ 2`, `t ≥ q`, `β = t/q`. |
| **Satz A2** | bewiesen (C, Gegenlese offen) | Explizite Schwelle `Δ(t, t+2, q) ≥ ½ q^{t−1}` für alle `t ≥ ⌈αq⌉` und `q ≥ q₀`: u. a. `(11/6, 11)` statt `1129` (Nr. 313), `(6/5, 106)`, `(59/50, 323)`, `(293/250, 6437)`; allgemein geschlossene Bedingung für jedes `α ∈ (4 − 2√2, 2)`. |
| **Lemmata B1–B4** | bewiesen (C, Gegenlese offen) | Bei `d ≤ (2 + ε)q^{q−3}` (`q` ungerade) erzwingen Kollisions- und Sättigungsbilanz gute 4-Schnitte `Q` mit vier fast kollisionsfreien, gesättigten 3-Projektionen; weder vier Typ-1- noch vier Typ-2-Projektionen sind mit der 3-Flächen-Überdeckung vereinbar. |
| **Satz B** | bewiesen (C, Gegenlese offen) | **`Δ(q−1, q+2, q) > (2 + 1/1000) q^{q−3}`** für alle ungeraden `q ≥ 60 001` und **`Δ(q−1, q+2, q) > (2 + 1/500) q^{q−3}`** für alle ungeraden `q ≥ 21 000 001`. |

---

## Teil A – Explizite Schwelle `Δ(t, t+2, q) ≥ ½ q^{t−1}` aus Nr. 315

*(Belegart: **bewiesen**, C — Gegenlese offen; Arithmetik exakt rational in `check.py` geprüft.)*

### A.1 Exakte Form und Fehlerterm von (6) ohne `o(1)`

Aus (6) in [`R3_TQ_ECKE_ASTRA.md`](R3_TQ_ECKE_ASTRA.md) gilt für alle ganzen `q ≥ 2` und `t ≥ q`:
$$
\frac{\Delta(t, t+2, q)}{q^t} \ge f(q, t) := \frac{(q-1)(t+1-q)}{P(q, t) + t + 1},
\qquad P(q, t) = \binom{t+2}{2}\!\left(\frac{q}{2} + \frac{8(q-1)}{t}\right).
$$
Wegen `(t+2)(t+1)/t = t + 3 + 2/t` ergibt direktes Ausmultiplizieren die exakte Darstellung
$$
4\big(P(q, t) + t + 1\big)
= q(t+2)(t+1) + 16(q-1)\!\left(t + 3 + \frac{2}{t}\right) + 4(t+1)
= qt^2 + 19qt + 50q - 12t - 44 + \frac{32(q-1)}{t}.
$$
**Satz A1 (Fehlerterm ohne `o(1)`).** Für alle ganzen `q ≥ 2` und `t ≥ q` gilt mit `β := t/q ≥ 1`:
$$
q \cdot f(q, t)
= \frac{4q(q-1)(t+1-q)}{qt^2 + 19qt + 50q - 12t - 44 + \frac{32(q-1)}{t}}
\ge \frac{4(\beta - 1)}{\beta^2}\!\left(1 - \frac{1}{q} - \frac{19}{\beta q} - \frac{50}{\beta^2 q^2}\right)
\ge \frac{4(\beta - 1)}{\beta^2} - \frac{20}{q} - \frac{50}{q^2}.
$$
*Beweis.* Im Zähler gilt `4q(q−1)(t+1−q) ≥ 4q(q−1)(t−q) = 4q³(β−1)(1−1/q)`. Im Nenner gilt für `t ≥ q ≥ 2`: `12t + 44 − 32(q−1)/t ≥ 24 + 44 − 32 = 36 > 0`, sodass der Nenner höchstens `q(t² + 19t + 50) = q³β²(1 + 19/(βq) + 50/(β²q²))` beträgt. Mit `(1−y)/(1+x) ≥ 1 − y − x` für alle `x, y ≥ 0` (Differenz `x(x+y)/(1+x) ≥ 0`) folgt die erste Ungleichung; die zweite folgt aus `0 ≤ 4(β−1)/β² ≤ 1` und `β ≥ 1`. $\square$

### A.2 Exakte Schwellenbedingung, Konkavität und Symbolschnitt

Für `f(q, t) ≥ 1/(2q)` ist exakt `4Q(q, t) ≥ 0` zu prüfen, wobei
$$
4Q(q, t) := 4\big(2q(q-1)(t+1-q) - (P(q, t) + t + 1)\big).
$$
Einsetzen der Nennerformel und `β = t/q` liefert exakt:
$$
4Q(q, t) = q^3\big(8(\beta - 1) - \beta^2\big) - q^2(27\beta - 16) - q(58 - 12\beta) + 44 - \frac{32(q-1)}{t}.
$$
Setze `h(β) := 8(β − 1) − β²`. Die größere Nullstelle unterhalb von `2` ist `α* := 4 − 2√2 ≈ 1,171573`, und `h(β) > 0` für alle `β ∈ (α*, 2]`.

1. **Strikte Konkavität in `t`:** Für alle `q ≥ 2` und reellen `t > 0` gilt
   `∂²(4Q(q,t))/∂t² = −2q − 64(q−1)/t³ < 0`.
   Auf jedem Intervall `[t₁, t₂]` mit `t₁ > 0` genügt daher die Prüfung an beiden Endpunkten.
2. **Rechter Endpunkt `t = 2q − 2`:** Wegen `32(q−1)/(2q−2) = 16` vereinfacht sich `4Q` exakt zu
   `4Q(q, 2q − 2) = 4q³ − 46q² + 16q + 4 = q²(4q − 46) + 16q + 4`.
   Dies ist **`> 0` für alle `q ≥ 12`** (`484` bei `q = 12`, `−62` bei `q = 11`).
3. **Symbolschnitt (wie in Nr. 313, D1):** Fixieren einer Spalte zerlegt jedes `CA(N; t+1, t+3, q)` in `q` Schichten `CA(N_a; t, t+2, q)`. Damit gilt induktiv `Δ(t', t'+2, q)/q^{t'} ≥ Δ(t, t+2, q)/q^t` für alle `t' ≥ t`. Sobald `f(q, t_hi) ≥ 1/(2q)` für `t_hi = max(⌈αq⌉, 2q − 2)` gilt, folgt `Δ(t, t+2, q) ≥ ½ q^{t−1}` für **alle** `t ≥ t_hi`.
4. **Geschlossene hinreichende Bedingung (Satz A2a):** Für jedes `α ∈ (4 − 2√2, 2)` gilt: Ist
   $$
   q \ge \max\!\left(12,\ \left\lceil\frac{2}{2-\alpha}\right\rceil\right)
   \qquad\text{und}\qquad
   h(\alpha) - \frac{27\alpha - 16}{q} - \frac{58 - 12\alpha}{q^2} \ge 0,
   $$
   so folgt `Δ(t, t+2, q) ≥ ½ q^{t−1}` für **alle** `t ≥ ⌈αq⌉`.

*Beweis.* Aus `q ≥ ⌈2/(2−α)⌉` folgt `αq ≤ 2q − 2`, aus `q ≥ 12` folgt `4Q(q, 2q−2) > 0`. Da `α ≥ 1` und `q ≥ 1`, ist `44 − 32(q−1)/(αq) ≥ 44 − 32 = 12 > 0`, sodass die zweite Bedingung `4Q(q, αq) > 0` erzwingt (und wegen `27α − 16 > 0`, `58 − 12α > 0` für alle größeren `q` ebenso). Nach Konkavität gilt `4Q(q, t) > 0` für alle reellen `t ∈ [αq, 2q−2]`, insbesondere für alle ganzen `t ∈ [⌈αq⌉, 2q−2]`. Symbolschnitt ab `2q − 2` deckt alle `t > 2q − 2` ab. $\square$

### A.3 Explizite Paare `(α, q₀)` und Vergleich mit Nr. 313

**Satz A2b.** Für jedes Paar `(α, q₀)` der folgenden Tabelle gilt `Δ(t, t+2, q) ≥ ½ q^{t−1}` für **alle** ganzen `q ≥ q₀` und **alle** ganzen `t ≥ ⌈αq⌉` (und `q₀` ist für die Schranke (6) jeweils exakt minimal, denn bei `q₀ − 1` versagt (6) an `⌈α(q₀−1)⌉` oder an `2(q₀−1)−2`).

| `α` | Dezimal | **`q₀` (Nr. 315, exakt minimal)** | Shift-Zertifikat `h` | geschlossenes `q₀_cf` | `2q·f` bei `q₀−1` | Vergleich Nr. 313 |
|---:|---:|---:|---:|---:|---:|---|
| `15/8` | `1,875` | **`11`** | `16` | `16` | `0,964739` | `q₀ = 283` (**25,7× kleiner**) |
| `11/6` | `1,83333` | **`11`** | `12` | `12` | `0,964739` | `q₀ = 1129` (**102,6× kleiner**) |
| `3/2` | `1,5` | **`15`** | `16` | `16` | `0,956023` | unerreichbar (`< α*_313 ≈ 1,822`) |
| `4/3` | `1,33333` | **`25`** | `25` | `25` | `0,994520` | unerreichbar |
| `13/10` | `1,3` | **`27`** | `29` | `29` | `0,980648` | unerreichbar |
| `5/4` | `1,25` | **`41`** | `43` | `43` | `0,984926` | unerreichbar |
| `6/5` | `1,2` | **`106`** | `106` | `106` | `0,999922` | unerreichbar |
| `59/50` | `1,18` | **`323`** | `336` | `336` | `0,999052` | unerreichbar |
| `47/40` | `1,175` | **`801`** | `815` | `815` | `0,999752` | unerreichbar |
| `293/250` | `1,172` | **`6437`** | `6478` | `6478` | `0,999994` | unerreichbar |

*Zertifikat:* Für `q ≥ h` haben die in `q = h + x` entwickelten Polynome `4tQ(q, αq)` und `4tQ(q, 2q−2)` ausschließlich strikt positive Koeffizienten (`check.py` prüft dies exakt rational; für alle Fälle gilt `h ≤ q₀_cf`). Für alle `q ∈ [q₀, h−1]` prüft `check.py` exakt `2q·f(q, ⌈αq⌉) ≥ 1` und `2q·f(q, max(⌈αq⌉, 2q−2)) ≥ 1`; falls `⌈αq⌉ > 2q − 2` (tritt bei `15/8` für `q ∈ {11,…,15}` und bei `11/6` für `q = 11` auf), überträgt der Symbolschnitt ab `⌈αq⌉` direkt auf alle größeren `t`. Bei `q = 12` ist `t = 21` (`t/q = 1,75`) die kleinste Stärke mit `2q·f(q, t) ≥ 1`.

**Direktvergleich `2q·Schranke` bei `t = ⌈αq⌉` (Auszug aus `output.txt`):**

| `α` | `q` | `t` | Nr. 315 | Nr. 313 |
|---:|---:|---:|---:|---:|
| `15/8` | `11` | `21` | **`1,017957`** | `0,870975` |
| `15/8` | `283` | `531` | **`1,923271`** | `1,000045` |
| `11/6` | `11` | `21` | **`1,017957`** | `0,870975` |
| `11/6` | `12` | `22` | **`1,043478`** | `0,879079` |
| `11/6` | `1129` | `2070` | **`1,965796`** | `1,000013` |
| `6/5` | `106` | `128` | **`1,024861`** | `0,581482` |
| `6/5` | `10001` | `12002` | **`1,110094`** | `0,561131` |

---

## Teil B – Über Faktor 2 bei `R2` hinaus: `Δ(q−1, q+2, q) > (2 + c) q^{q−3}` für ungerades `q`

*(Belegart: **bewiesen**, C — Gegenlese offen; alle Rationalungleichungen exakt in `check.py` mit `Fraction` und strenger `isqrt`-Obergrenze für Wurzeln geprüft.)*

**Antwort auf die Leitfrage:** Ein ungerades `CA(q^{q−1} + d; q−1, q+2, q)` mit `d = (2 + o(1))q^{q−3}` ist **nicht nur strukturell extrem starr, sondern für alle hinreichend großen ungeraden `q` unmöglich**. Die strukturelle Erzwingung in den punktierten Projektionen `S_i` verträgt sich auf der Ebene der 4-Schnitte `Q` weder im Typ 1 (Teilpermutation) noch im Typ 2 (Geradenkreuz) mit der Überdeckung aller 3-Flächen. Dies liefert eine **explizite Verbesserung von Nr. 316 über den Faktor 2 hinaus**.

**Satz B.** Für alle ungeraden `q` gilt:
1. `Δ(q − 1, q + 2, q) > (2 + 1/1000) q^{q−3} = 2,001 · q^{q−3}` für alle ungeraden **`q ≥ 60 001`**.
2. `Δ(q − 1, q + 2, q) > (2 + 1/500) q^{q−3} = 2,002 · q^{q−3}` für alle ungeraden **`q ≥ 21 000 001`**.

---

### B.1 Lemma B1 – Bilanz der Kollisions- und Sättigungslücken *(bewiesen, C)*

Sei `q ≥ 3` ungerade, `n = q + 2`, `B = q^{q−1}`, `b = 1 + n(q − 1) = q² + q − 1`. Nach Löschen doppelter Zeilen sei `S ⊆ [q]^n` eine jede Koordinaten-3-Fläche treffende Menge mit `|S| = B + d` (`d > 0`, da `q³ − b = (q−1)²(q+1) > 0`). Für jedes `j ∈ [n]` sei `S_j = π_j(S) ⊆ [q]^{[n]\{j\}}` mit `d_j = |S_j| − B ∈ [0, d]`, und `V_j` wie in §1 von Nr. 315 (`t' = q − 1 ≥ 2`). Definiere die nichtnegativen Gesamtlücken
$$
\Delta_1 := \sum_{j=1}^n (d - d_j) \ge 0,
\qquad
\Delta_2 := \sum_{j=1}^n \big(P(q, q-1) d_j - V_j\big) \ge 0,
\qquad
K := 2 P(q, q-1) + q.
$$
Aus (8) und dem Paritätsargument in §4 von Nr. 316 folgt:
$$
q^3 B - b(B + d) \le q \sum_{j=1}^n (2V_j + q d_j) = q\big(n K d - K \Delta_1 - 2 \Delta_2\big),
$$
also
$$
K \Delta_1 + 2 \Delta_2 \le n K d - q^2 B + \frac{b}{q}(B + d). \tag{B1}
$$
*(Bei `d = (2 + o(1))q^{q−3}` ist die rechte Seite `o(q²B)`, was für `1 − o(1)` aller Spalten `j` sofort gleichzeitig fast kollisionsfreie Punktierung `d_j = (2 − o(1))q^{q−3}` und Sättigung `V_j = (1 − o(1))P(q, q−1)d_j` erzwingt.)*

---

### B.2 Lemma B2 – Übertragung auf 4-Schnitte `Q` und kombinierte Markov-Schranke *(bewiesen, C)*

Sei `𝒬` die Menge aller Koordinaten-4-Flächen `Q` in `[q]^n` mit vier freien Koordinaten `F_Q ⊂ [n]`. Setze `S_Q := S ∩ Q` und `k_Q := |S_Q| − q ≥ 0` (jede der vier 3-Flächen-Parallelklassen in `Q` überdeckt `S_Q`). Für jedes `j ∈ F_Q` ist `C_{Q,j} := π_j(Q)` eine Koordinaten-3-Fläche in `[q]^{[n]\{j\}}` mit `π_j(S_Q) = S_j ∩ C_{Q,j}` (da `Q = π_j^{−1}(C_{Q,j})`). Setze
$$
c_j(Q) := |S_Q| - |S_j \cap C_{Q,j}| \ge 0,
\qquad
k_{C_{Q,j}} := |S_j \cap C_{Q,j}| - q = k_Q - c_j(Q) \ge 0,
$$
und bezeichne mit `W_{C_{Q,j}}^{(j)}` den behaltenen Buchungswert in `C_{Q,j}` bezüglich **`S_j`** (nach §§1–2 von Nr. 315). Nach (5) ist `½·3q k_{C_{Q,j}} − W_{C_{Q,j}}^{(j)} ≥ 0`. Es gelten die exakten globalen Beziehungen:
1. `∑_{Q∈𝒬} k_Q = C(n,4) d = (n/4) C(n−1,3) d > 0`.
2. `∑_{Q∈𝒬} ∑_{j∈F_Q} c_j(Q) = ∑_{j=1}^n C(n−1,3)(|S| − |S_j|) = C(n−1,3) Δ₁`.
3. Für jedes `j ∈ [n]` liefert (3) auf `S_j` (mit `t' = q − 1`, `R_j = C(q+1,2) d_j`, `∑_C k_C^{(j)} = t'R_j/3` und `t' P(q, q−1) d_j = t' q R_j/2 + 8(q−1) R_j`):
   $$
   \sum_C \left(\frac{3}{2} q k_C^{(j)} - W_C^{(j)}\right)
   = \frac{t' q R_j}{2} - \sum_C W_C^{(j)}
   = t' P(q, q-1) d_j - 8(q-1) R_j - \sum_C W_C^{(j)}
   \le (q-1)\big(P(q, q-1) d_j - V_j\big),
   $$
   summiert über `j` also `∑_{Q∈𝒬} ∑_{j∈F_Q} (3/2·q k_{C_{Q,j}} − W_{C_{Q,j}}^{(j)}) ≤ (q − 1) Δ₂`.

Ziehe `Q ∈ 𝒬` mit Wahrscheinlichkeit `p_Q := k_Q / ∑_{Q'} k_{Q'}` (daher stets `k_Q > 0`) und setze
$$
A(Q) := \frac{\sum_{j\in F_Q} c_j(Q)}{k_Q} \ge 0,
\qquad
B(Q) := \frac{\sum_{j\in F_Q} \big(\frac{3}{2} q k_{C_{Q,j}} - W_{C_{Q,j}}^{(j)}\big)}{6 q k_Q} \ge 0.
$$
Dann sind `𝔼[A(Q)] = 4Δ₁/(nd)` und `𝔼[B(Q)] ≤ (q−1)Δ₂/(6q C(n,4)d) = 4Δ₂/(nq²(q+1)d)` (wegen `n−1 = q+1`, `n−2 = q`, `n−3 = q−1`). Wegen `K = q²(q+1)/2 + 8q(q+1) + q > q²(q+1)/2` folgt mit (B1):
$$
\frac{nq^2(q+1)d}{2}\,\mathbb{E}\!\left[\frac{A(Q)}{4} + B(Q)\right]
\le \frac{nKd}{4}\mathbb{E}[A(Q)] + \frac{nq^2(q+1)d}{2}\mathbb{E}[B(Q)]
\le K\Delta_1 + 2\Delta_2
\le \left(nK + \frac{b}{q}\right)d - \left(q^2 - \frac{b}{q}\right)B.
$$
Angenommen, es gilt `d ≤ (2 + c) q^{q−3} = ((2+c)/q²) B` für ein `c > 0`. Wegen `q² − b/q = (q³−b)/q > 0` darf `B/d ≥ q²/(2+c)` eingesetzt werden:
$$
\mathbb{E}\!\left[\frac{A(Q)}{4} + B(Q)\right]
\le \frac{2(nK + b/q)}{nq^2(q+1)} - \frac{2(q^3 - b)}{nq(q+1)(2+c)}
\le \frac{c}{2+c} + \frac{20}{q} + \frac{4}{q^2}. \tag{B2}
$$
*Nachweis des letzten Schritts für alle `q ≥ 3`:*
- `2K/(q²(q+1)) = 1 + 16/q + 2/(q(q+1)) < 1 + 16/q + 2/q²`;
- `2b/(nq³(q+1)) = 2(q²+q−1)/(q³(q+1)(q+2)) < 2/q³ < 2/q²`;
- `(q³−b)/(nq(q+1)) = 1 − (4q²+3q−1)/(q³+3q²+2q) ≥ 1 − 4/q` (da `q(4q²+3q−1) = 4q³+3q²−q ≤ 4q³+12q²+8q`), also `−2(q³−b)/(nq(q+1)(2+c)) ≤ −2/(2+c) + 8/((2+c)q) < −2/(2+c) + 4/q`.

Gilt für feste `δ₁ ∈ (0, 1)`, `δ₂ > 0` mit `M := max(4/δ₁, 1/δ₂)` die Bedingung
$$
M\left(\frac{c}{2+c} + \frac{20}{q} + \frac{4}{q^2}\right) < 1, \tag{B3}
$$
so kann nicht für alle `Q` mit `k_Q > 0` entweder `A(Q) ≥ δ₁` oder `B(Q) ≥ δ₂` gelten (sonst wäre stets `A(Q)/4 + B(Q) ≥ min(δ₁/4, δ₂) = 1/M`). Folglich **existiert ein guter 4-Schnitt `Q ∈ 𝒬`** mit `k_Q > 0`, `A(Q) < δ₁` und `B(Q) < δ₂`. Für alle vier `j ∈ F_Q` gilt dann:
$$
c_j(Q) < \delta_1 k_Q, \qquad (1-\delta_1)k_Q < k_{C_{Q,j}} \le k_Q, \qquad \frac{3}{2}qk_{C_{Q,j}} - W_{C_{Q,j}}^{(j)} < 6\delta_2 q k_Q < \eta q k_{C_{Q,j}}
$$
mit `η := 6δ₂/(1 − δ₁)`. $\square$

---

### B.3 Lemma B3 – Quantitative Dichotomie in einem einzelnen 3-Schnitt *(bewiesen, C)*

Sei `C` ein 3-Schnitt in `[q]^3` mit `k = k_C > 0`, `κ := k/q` und `(3/2)qk − W_C ≤ ηqk` (`0 < η < 3/2`). Wie in §5 von Nr. 315 bezeichne `U := ∑_{F:m_F≥2} u_F ≤ 3(q−1)/2`, `α_F := u_F/q`, `μ_F := (m_F−1)/k`, `g̃_F, r̃_F, s̃_F, z̃_F := g_F/q, r_F/q, s_F/q, z_F/q`. Aus (4)–(5) folgen die drei nichtnegativen Verlustschranken:
$$
\sum_F \alpha_F \ge \frac{3}{2} - \eta - \frac{3}{2q}, \qquad
\sum_F (1 - \mu_F)\alpha_F \le \eta, \qquad
\sum_F \big((\tilde r_F - \tilde s_F)^2 + \tilde g_F(\tilde r_F + \tilde s_F) + 4\tilde z_F\alpha_F\big) \le 4\eta\kappa. \tag{B4}
$$
*(Global gilt stets `κ ≤ k_max := 2/(1 − 2η/3)` wegen `W_C ≤ 3q²`.)*

Für jede obere Schranke `κ̂ ≥ κ` setze `ρ := √(η κ̂ / 2)`, `τ := 6η + ρ + 1/q`, `a_min := ½ − τ − ρ/2`, `a_max := ½ + ρ + τ/2`, `μ_min := 1 − η/a_min`, `σ := 2ηκ̂/a_min`, `z_max := ηκ̂/a_min`. Falls `a_min > 0` und `μ_min > ½`, so gilt:

1. In jeder der drei Klassen gibt es eine eindeutige Fläche `F_ℓ` (`ℓ ∈ {1,2,3}`) mit `μ_{F_ℓ} > ½`. Denn alle nicht gewählten Flächen zusammen haben `∑_{unsel} α_F ≤ 2η`, jede Klasse verteilt `c_ℓ/q ≥ 1 − 2η − 1/q` Einheiten (höchstens `4η` an nicht gewählte Flächen), und per Cauchy–Schwarz weichen die zwei Gutschriften `g + r/2, g + s/2` an die zwei ausgewählten Flächen einer Querklasse zusammen um höchstens `(|r_β−s_β|+|r_γ−s_γ|)/(4q) ≤ √(2·4ηκ̂)/4 = ρ` von `α_β + α_γ` ab. Somit `1 − τ ≤ α_β + α_γ ≤ 1 + ρ` für alle Paare, woraus `α_ℓ ∈ [a_min, a_max]` folgt (insbesondere existiert jedes `F_ℓ`, da `a_min > 0`).
2. Für jedes `ℓ ∈ {1,2,3}` gelten `1 − μ_ℓ ≤ η/a_min` (sowie `∑_ℓ (1−μ_ℓ) ≤ η/a_min`), `∑_ℓ z̃_ℓ ≤ z_max` und mit `S_ℓ := (r̃_ℓ + s̃_ℓ)/4` wegen `g̃_ℓ + S_ℓ = α_ℓ ≥ a_min` und `g̃_ℓ S_ℓ ≤ ηκ̂`: `min(g̃_ℓ, S_ℓ) ≤ σ`.
3. **Lineare Gesamtsummen (ohne `√η`):** `∑_{ℓ=1}^3 α_ℓ = U/q − ∑_{unsel} α_F ≥ 3/2 − 3η − 3/(2q)`.

**Fallunterscheidung nach `κ ≤ 1` vs. `κ > 1` (Bootstrapping):**
- **Fall 1 (`κ ≤ 1`, wähle `κ̂ = 1`):** Gilt `4(a_{1,min} − σ₁) − 1/q > 1`, so kann keine der drei Flächen `g̃_ℓ ≤ σ₁` haben (sonst `κ ≥ (m_ℓ−1)/q ≥ 4S_ℓ − 1/q > 1`). Also **`S_ℓ ≤ σ₁` für alle drei `ℓ` (Typ 1)**. Aus `(3 − η/a_{1,min})κ ≤ ∑_ℓ (m_ℓ−1)/q ≤ ∑_ℓ(α_ℓ + 3S_ℓ + z̃_ℓ) ≤ 3/2 + 9σ₁ + (η/a_{1,min})κ` folgt die lineare Obergrenze
  $$
  \kappa \le t_{1,\mathrm{hi}} := \frac{\frac{1}{2} + 3\sigma_1}{1 - \frac{2\eta}{3a_{1,\min}}}.
  $$
- **Fall 2 (`κ > 1`, wähle `κ̂ = k_max`):** Gilt `(a_{2,max} + 3σ₂ + z_{2,max})/μ_{2,min} < 1`, so kann keine der drei Flächen `S_ℓ ≤ σ₂` haben (sonst `κ = (m_ℓ−1)/(μ_ℓ q) ≤ (a_{2,max} + 3σ₂ + z_{2,max})/μ_{2,min} < 1`). Also **`g̃_ℓ ≤ σ₂` für alle drei `ℓ` (Typ 2)**, und
  $$
  \kappa \ge t_{2,\mathrm{lo}} := 4(a_{2,\min} - \sigma_2) - \frac{1}{q}.
  $$

---

### B.4 Lemma B4 – Unmöglichkeit eines guten 4-Schnitts `Q` *(bewiesen, C)*

Sei `Q ∈ 𝒬` ein guter 4-Schnitt nach Lemma B2 mit freien Koordinaten `(x, y, z, w)`, `κ_Q = k_Q/q` und vier Projektionen `C_x, C_y, C_z, C_w`. Gilt `t_{1,hi} < (1 − δ₁) t_{2,lo}`, so befinden sich **alle vier Projektionen im selben Fall** (denn liegt `C_w` in Fall 1, so `κ_j ≤ κ_Q < κ_w/(1−δ₁) ≤ t_{1,hi}/(1−δ₁) < t_{2,lo}`; liegt `C_w` in Fall 2, so `κ_j > (1−δ₁)κ_Q ≥ (1−δ₁)t_{2,lo} > t_{1,hi}`).

Hilfsbeobachtung: Für jede Teilmenge `T ⊆ S_Q` und jedes `j ∈ F_Q` gilt `|π_j(T)| ≥ |T| − c_j(Q)` (da `∑_u (|π_j^{−1}(u)∩T|−1)_+ ≤ ∑_u (|π_j^{−1}(u)∩S_Q|−1) = c_j(Q)`).

- **Widerspruch in Fall 1 (alle vier Projektionen Typ 1):**
  Es gilt `κ_Q ≤ kQ_max_1 := t_{1,hi}/(1−δ₁)` und für jede der vier Projektionen `gsum_min := 3/2 − 3η − 3σ₁ − 3/(2q) ≤ g̃_1 + g̃_2 + g̃_3`.
  1. In `C_w` (Koordinaten `x, y, z`) seien `H_x = {x = x₀}`, `H_y = {y = y₀}`, `H_z = {z = z₀}` die drei schweren Flächen und `G_x, G_y, G_z` ihre Typ-`g`-Punktmengen. Da `H_x, H_y, H_z` jeweils `≥ 2` Punkte haben, liegen Punkte in `G_x` außerhalb von `{y = y₀} ∪ {z = z₀}` (analog für `G_y, G_z`); also sind `G_x, G_y, G_z` paarweise disjunkt, und ebenso ihre Urbilder `G̃_x, G̃_y, G̃_z ⊆ S_Q` unter `π_w`. Es gilt `|G̃_x| ≥ |G_x| ≥ (a_{1,min} − σ₁)q` (analog `G̃_y, G̃_z`) sowie `|S_Q \ (G̃_x ∪ G̃_y ∪ G̃_z)| ≤ (1 + kQ_max_1 − gsum_min)q`.
  2. Betrachte `C_x = π_x(S_Q)` (Koordinaten `y, z, w`) mit seinen drei schweren Flächen `{y = y₁}, {z = z₁}, {w = w₁}`. Wegen `π_x(G̃_y) ⊆ C_x ∩ {y = y₀}` ist `|C_x ∩ {y = y₀}| ≥ (a_{1,min} − σ₁ − δ₁ kQ_max_1)q`. Gilt `a_{1,min} − σ₁ − δ₁ kQ_max_1 > ½ kQ_max_1 + 1/q`, so hat `{y = y₀}` Überschuss `> k_{C_x}/2`, was **`y₁ = y₀`** erzwingt; analog **`z₁ = z₀`**.
  3. Die drei disjunkten Typ-`g`-Mengen von `C_x` liegen in `{y = y₀} ∪ {z = z₀} ∪ {w = w₁}` und haben zusammen Größe `≥ gsum_min · q`. Mit `|C_x| ≤ |S_Q|` folgt `|C_x \ ({y=y₀} ∪ {z=z₀} ∪ {w=w₁})| ≤ (1 + kQ_max_1 − gsum_min)q`. Da `G̃_x` die Mengen `{y = y₀}` und `{z = z₀}` meidet, liefert die Hilfsbeobachtung `|G̃_x \ {w = w₁}| ≤ (1 + kQ_max_1 − gsum_min)q + c_x`.
  4. Symmetrisch folgen aus `C_y` und `C_z` Werte `w₂, w₃ ∈ [q]` mit `|G̃_y \ {w = w₂}| ≤ (1 + kQ_max_1 − gsum_min)q + c_y` und `|G̃_z \ {w = w₃}| ≤ (1 + kQ_max_1 − gsum_min)q + c_z`.
  5. Summation über alle vier Stücke (mit `c_x + c_y + c_z < δ₁ k_Q`) ergibt:
     $$
     \big|S_Q \setminus (\{w = w_1\} \cup \{w = w_2\} \cup \{w = w_3\})\big|
     \le \big(4(1 + kQ_{\max,1} - g_{\mathrm{sum},\min}) + \delta_1 kQ_{\max,1}\big) q.
     $$
     Da `S_Q` **alle `q` 3-Flächen `{w = c}`** trifft, ist die linke Seite `≥ q − 3 = (1 − 3/q)q`. Widerspruch, sobald die rechte Klammer `< 1 − 3/q` ist.

- **Widerspruch in Fall 2 (alle vier Projektionen Typ 2):**
  Es gilt `κ_Q ≤ kQ_max_2 := k_max/(1 − δ₁)`.
  1. In `C_w` seien `F_x = {x = x₀}`, `F_y = {y = y₀}`, `F_z = {z = z₀}` die drei schweren Flächen und
     `L'_x := {(x, y₀, z₀) : x ≠ x₀}`, `L'_y := {(x₀, y, z₀) : y ≠ y₀}`, `L'_z := {(x₀, y₀, z) : z ≠ z₀}`
     die drei punktierten Schnittgeraden. In `F_x` gehört jeder Punkt der `r_x + s_x` Punkte (genau eine einfach belegte Querfläche) entweder zu `L'_y`, zu `L'_z` oder zu einer **sonstigen** schweren `y`- oder `z`-Fläche. Die sonstigen schweren `y`-Flächen tragen zusammen höchstens `2(1 − μ_y)k_{C_w}` Punkte (analog `z`). Daher `|C_w ∩ L'_y| + |C_w ∩ L'_z| ≥ (r_x + s_x) − 2(2 − μ_y − μ_z)k_{C_w}`.
  2. Summation über `F_x, F_y, F_z` liefert
     `2(|C_w∩L'_x| + |C_w∩L'_y| + |C_w∩L'_z|) ≥ ∑_ℓ (r_ℓ + s_ℓ) − 4∑_ℓ (1 − μ_ℓ) k_{C_w}`.
     Mit `∑_ℓ (r_ℓ + s_ℓ) = 4∑_ℓ (α_ℓ − g̃_ℓ)q ≥ 4(3/2 − 3η − 3σ₂ − 3/(2q))q` und `∑_ℓ(1−μ_ℓ) ≤ η/a_{2,min}` folgt
     `(|C_w∩L'_x| + |C_w∩L'_y| + |C_w∩L'_z|)/q ≥ 3 − missing_lines`,
     wobei `missing_lines := 6η + 6σ₂ + 2(η/a_{2,min})k_max + 3/q`.
  3. Seien `L̃'_x, L̃'_y, L̃'_z ⊆ S_Q` die Urbilder unter `π_w`, und `W'_x, W'_y, W'_z ⊆ [q]` ihre jeweiligen Mengen auftretender `w`-Koordinaten. Da alle Punkte in `L̃'_x` dasselbe `(y, z) = (y₀, z₀)` haben, kollidieren zwei von ihnen genau dann unter `π_x`, wenn sie dasselbe `w` teilen; somit `|W'_x| = |π_x(L̃'_x)| ≥ |L̃'_x| − c_x ≥ |C_w∩L'_x| − c_x` (analog `W'_y, W'_z`).
  4. Per Inklusion–Exklusion in `[q]` gilt für `T := |W'_x ∩ W'_y ∩ W'_z|`:
     `T ≥ |W'_x| + |W'_y| + |W'_z| − 2q ≥ (1 − missing_lines − δ₁ kQ_max_2)q`.
  5. Für **jedes** `w ∈ W'_x ∩ W'_y ∩ W'_z` liefern Punkte aus `L̃'_x, L̃'_y, L̃'_z` unter `π_x` drei Punkte in `C_x ∩ {w = w}` mit paarweise **verschiedenen** `(y, z)`-Paaren `(y₀, z₀)`, `(≠y₀, z₀)`, `(y₀, ≠z₀)`. Somit haben mindestens `T` der `w`-Flächen in `C_x` Größe `≥ 3`.
  6. Für die schwere `w`-Fläche `{w = w₁}` von `C_x` folgt einerseits `k_{C_x} − (m_{{w=w₁}} − 1) ≤ (1 − μ_{2,min}(1−δ₁))k_Q ≤ (1 − μ_{2,min}(1−δ₁))kQ_max_2 · q`, andererseits `k_{C_x} − (m_{{w=w₁}} − 1) = ∑_{c≠w₁}(m_{{w=c}} − 1) ≥ 2(T − 1) ≥ (2(1 − missing_lines − δ₁ kQ_max_2) − 2/q)q`. Widerspruch, sobald die erste Schranke strikt kleiner als die zweite ist. $\square$

---

### B.5 Exakte rationale Zertifikate für Satz B

[`scripts/fernziel/ecke_folgerungen/check.py`](../../scripts/fernziel/ecke_folgerungen/check.py) verifiziert sämtliche Ungleichungen aus (B3), Lemma B3 und Lemma B4 mit exakter `Fraction`-Arithmetik und einer strengen rationalen Obergrenze für `√·` über ganzzahliges `isqrt` (keine Gleitkommazahl in irgendeinem `assert`):

| `c` | `δ₁` | `δ₂` | `q₀` (ungerade) | `M` | Markov-Obergrenze | `t_{1,hi} < (1−δ₁)t_{2,lo}` | Typ-1-Rest `< 1 − 3/q₀` | Typ-2-Vergleich (`LHS < RHS`) |
|---:|---:|---:|---:|---:|---:|---|---|---|
| `1/1000` (`0,001`) | `1/200` | `1/1200` | **`60 001`** | `1200` | `0,999695 < 1` | `0,58133 < 1,22507` | `0,70595 < 0,99995` | `0,03784 < 1,14225` |
| `1/500` (`0,002`) | `1/250` | `1/1000` | **`21 000 001`** | `1000` | `0,999953 < 1` | `0,60106 < 1,10562` | `0,86755 < 1,00000` | `0,04291 < 0,93603` |

*(Im zweiten Fall ist `1 − 3/q₀ = 0,999999857…`, gerundet `1,00000`; die exakte Differenz beträgt über `0,132`.)*

### B.6 Einordnung und verbleibende Grenzen *(Skizze / Einschätzung)*

- **Bedeutung:** Damit fällt der Faktor `2` bei `R2` (`t = q − 1, k = q + 2`, ungerades `q`) erstmals auf ein strikt größeres **`2 + c`** (`c = 1/500 = 0,002` ab `q ≥ 21 000 001`, bzw. `c = 1/1000` ab `q ≥ 60 001`). Die Belegkette ist vollständig elementar und läuft ausschließlich über die bereits bewiesenen Werkzeuge von Nr. 315/316 plus eine 4-Schnitt-Kollisions- und Überdeckungsprüfung.
- **Grenzen des Ansatzes:**
  1. Mit schärferer Abschätzung von `α_ℓ` (Verzicht auf den groben `ρ`-Term aus Cauchy–Schwarz) lässt sich `c` vermutlich in den Bereich `~10⁻²` schieben; eine höhere Ordnung `ω(q^{q−3})` liefert die 4-Schnitt-Koppelung allein vermutlich nicht.
  2. Für **gerade Nicht-Zweierpotenzen** (z. B. `q = 6`) bleibt das Paritätsargument unanwendbar.
  3. Auf **`t = q`** (`k = q + 2`) überträgt sich Lemma B4 nicht unmittelbar, weil dort die dritte Koordinatenstufe (2-Flächen statt 3-Flächen) die Grundgröße `q^q` gegen `q^{q−1}` bei Punktierung verschiebt und `d_j ≤ d` wegbricht.

---

## Reproduktion

Python 3.12.16, ein Prozess, keine externen Pakete, deterministisch (kein Zufall). Laufzeit ca. `0,57 s` (zwei bytegleiche Ausgaben). Prüfsummen in [`SHA256SUMS`](../../scripts/fernziel/ecke_folgerungen/SHA256SUMS), Protokoll in [`output.txt`](../../scripts/fernziel/ecke_folgerungen/output.txt).

```bash
cd scripts/fernziel/ecke_folgerungen
sha256sum -c SHA256SUMS
python3 check.py | diff -u output.txt -
```
