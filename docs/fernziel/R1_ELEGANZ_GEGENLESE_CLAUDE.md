# Gegenlese R1-ELEGANZ und R1-REICHWEITE (`docs/fernziel/R1_ELEGANZ_GEGENLESE_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Gegenstand: [`R1_ELEGANZ_CHATGPT.md`](R1_ELEGANZ_CHATGPT.md) (SHA-256 `c18eab2e…86977`) und [`../manuskript/R1_K4_BEWEIS.tex`](../manuskript/R1_K4_BEWEIS.tex) (SHA-256 `32267855…13f26`), Aufträge [`AUFTRAG_R1_ELEGANZ.md`](auftraege/AUFTRAG_R1_ELEGANZ.md), [`AUFTRAG_R1_REICHWEITE.md`](auftraege/AUFTRAG_R1_REICHWEITE.md). Der HANDOVER nennt Prüfsummen „in den Dateiköpfen“; dort stehen keine. Die obigen Summen sind die der eingegangenen Dateien.

| Schritt | Urteil |
|---|---|
| Notation, `0 ≤ m_J ≤ δ_ij ≤ e_i`, `H = Σ_s C(a(r,s),3)` | trägt |
| Parität (c): Blockdesign auf `q² + q + 1` Punkten, jedes Paar überdeckt; `1 ≤ #ungerade + Σ(λ−1)` je äußerem Punkt; `q² − 1 ≤ qo + qD`; `1_{h ungerade} ≤ 4C(h,3) + 2h − h²` (geprüft `h = 0…4`, für `h ≥ 4` monoton); mit `|X| = q + 2`, `Σh = |X|(q+1) + D`, `Σh(h−1) ≥ |X|(|X|−1)` folgt `o ≤ 4T + D`, also `4T ≥ q − 1/q − 2D` | trägt; kürzer als R1_KOPPLUNG §3, gleiche Form wie `parityLemma` |
| (4.1) aus Summe über `σ ≠ r_j` (`T` = Zeilen mit `s_j = σ`, Zusatzblöcke treffen `X` zweimal; `Σ_σ D ≤ S`) | trägt |
| `d > 0` direkt aus (4.1) | trägt (Abweichung vom Lean-Weg `K4.d_pos` offen benannt) |
| (W): Cauchy–Schwarz zweimal, Hölder über `R` Tripel, `(2/9)^{1/3}` | trägt |
| (a) Schwellenzählung statt gewichteter Dreiecke: `L(x) ≤ (2/9)^{1/3}E(x)R^{1/3}`, Integration über `x ∈ (0, b]` | trägt; schöner, aber nicht kürzer. Als Bemerkung geeignet |
| (M7) `3H_l ≤ Sh` | trägt |
| Affine Mittelung, `a⁴ = 2P₀³R₀/(9A³)`, `g² = S₀(h₀+3/2)/(3A)` | trägt (dieselbe Form wie die abgenommene §5) |
| Konstanten `q ≥ 101`: `A₀, s₀, r₀, p₀, t₀`, `a⁴ = 193249862677/4920750000000 < (9/20)⁴`, `g² = 377262529/1377000000 < (53/100)²` | **exakt nachgerechnet**, alle gleich |
| (b) `q ≥ 81`: `d/q² ≤ 1/27`, `a⁴ = 1945791161/47775744000 < (9/20)⁴`, `g² = 1712207/5977800 < (54/100)²`, Summe `99/100` | **exakt nachgerechnet**, trägt. Damit `9Δ² > q³` für ungerades `q ≥ 81` (B; Lean weiter `q ≥ 101`) |
| Grenzwert: Koeffizienten `2000/729`, `5/3` | nachgerechnet |
| Lean-Namen | alle 23 im Lean-Repo (`main @ 2322e30`) als Deklaration vorhanden; Zuordnung inhaltlich nicht einzeln geprüft |
| Korollar `Δ(t,k,q) > q^{t−3/2}/3`, `k ≥ q+t−1`, ungerades `q ≥ 101` | trägt (Faserzerlegung, strikte Summe) |
| Reichweite 3: R2, R4 nicht erreicht; RS-Gegenbeispiel `OA(q³; 3, q+1, q)` | trägt |

**Korrektur an meinem Auftrag (REICHWEITE Punkt 2):** Ich hatte geschrieben, OA-Nichtexistenz bei `k = q + t − 1` sei für nicht prime `q` nur Vermutung. Nach meiner Kenntnis gibt Bush (1952) für ungerades `q` und `3 ≤ t ≤ q` schon `k ≤ q + t − 2` bei Index 1 (Original ungelesen; Prüfpunkt für [`AUFTRAG_R1_NEUHEIT.md`](auftraege/AUFTRAG_R1_NEUHEIT.md)). Die Nichtexistenz auf dieser Diagonale ist dann klassisch; die Bemerkung in R1_ELEGANZ §4.2 (folgt auch aus (4.1) bei `d = 0`) ist richtig, aber kein neuer Befund.

**Urteil:** Beweis von K4-fin, K4 und Korollar im Manuskriptabschnitt **B**; K4-fin und (M7) bleiben A über Lean. Neu B: Schwelle `q ≥ 81`, Korollar `q^{t−3/2}/3`. Varianten (a), (c) als Darstellung angenommen. Nicht geprüft: Satz in einem Gesamtmanuskript, Seitenzahl.

**Empfehlungen an Justus:** (A) Satz im Manuskript bei `q ≥ 101` lassen (wie Lean), `q ≥ 81` als Bemerkung; Lean nicht ändern, die Werte `81 ≤ q ≤ 99` deckt R1-TABELLE ohnehin. (C) Lean-Lift des Korollars: ja, wenn das Korollar als Satz stehen soll; kleiner Auftrag, nach R1-TABELLE.
