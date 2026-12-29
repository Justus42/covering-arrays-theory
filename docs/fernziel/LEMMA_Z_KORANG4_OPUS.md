Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, (St\*) bei Korang 4: Übertragung der Korang-3-Werkzeuge

29.12.2026 · Opus (Claude Code) · Lesestand `main @ aa15da4` (nach Nachtrag 335, Nr. 431) · Auftrag: Korang-4-Modell präzise, Werkzeuge einzeln übertragen, Reduktionssatz „Korang 4 ⇒ fast alle W in einer Hyperebene ⇒ kleinerer Fall“, Restfälle, δ = 1, Gegenrechnungen bei p = 7, 11. Rechnungen: [`scripts/fernziel/lemma_z_korang4/`](../../scripts/fernziel/lemma_z_korang4/). `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

Gelesen: [THEOREMS](../THEOREMS.md) Nr. 392, 417–419, 422, 423, 426, 431; [Bestandsaufnahme](LEMMA_Z_BESTANDSAUFNAHME_OPUS.md) §1–§6; [282](LEMMA_Z_GROSS_OPUS.md) §1–§2; [286](LEMMA_Z_GROSS_PHANTOME.md) §1–§4, §8; [Astra](LEMMA_Z_ST_STERN_KORANG_ASTRA.md) vollständig; [Dot, Restfall](LEMMA_Z_ST_STERN_RESTFALL_DOT.md) §1–§4.

---

## 0. Ergebnis zuerst

**Kurz.** Die Reduktion „Korang 4 ⇒ Hyperebene ⇒ kleinerer Fall“ gelingt **unter einer Konzentrationsannahme**, nicht allgemein.

- **Übertragbar mit Beweis:** das Paarbudget (P1), das Momentenfenster (M₄), Satz I (elementar bis `t ≈ √p`) und die Abschälung (Satz E₄, jetzt auf eine Hyperebene).
- **Neu:** Rédei-Lemma RB, Scheibensatz S (A3-Modell ⇒ ebenes Modell) und Satz 8′ (δ = 1 für jedes `K` und jeden Korang).
- **Nicht übertragbar:** der Varianzschritt von Satz P und alle Konzentrationssätze über sichere Richtungen (Satz B, KH, AΔ, Drei-Strahl, ZL). Im Korang 4 ist `Z(K)` mindestens die halbe `PG(3,p)` und trägt keine Information.

Das Ziel des Auftrags wird damit zu zwei klar umrissenen Lücken:

- **Hürde 1 (Konzentration):** Liegt eine W-Schicht mit kleinem δ bis auf wenige Punkte in einer affinen Hyperebene? Exakt (δ = 0) ist das bei `p = 5, 7` für jede getestete Spaltenmenge ohne `p − 2` kollineare Spalten **wahr** (CP-SAT, UNSAT). Für entartete Spaltenmengen ist es **falsch**.
- **Hürde 2 (ebene Eingabe für schmale Richtungsmengen):** Nr. 419 gilt für Richtungsmengen `D_{K′}` mit mindestens `(p+3)/2` Richtungen. Die Scheiben der Normkurve haben bei `p ≡ 2 mod 3` aber höchstens `(p+1)/2` Richtungen, genau eine Richtung zu wenig. Diese Richtungsmengen sind halbe Tori.

**Nächster Teilfall (§6):** die Normkurve bei `p ≡ 1 mod 3`. Dort decken Fernlinien mit `p − 1` Richtungen die ganze Richtungsmenge ab. Die Kette E₄ ⇒ S ⇒ Nr. 419 schließt also, sobald Hürde 1 für diese eine Spaltenmenge gezeigt ist.

| # | Aussage | Belegart | Geltungsbereich |
|---|---|---|---|
| 1 | Modell (§1.1); Satz A₄: Lift ⇔ W-Schicht, `c_T = δp^{p−4}`, `p^{p−4}M_W ≤ M(T) ≤ τ(T) ≤ p^{p−4}τ_W` | übernommen (Nr. 379 Satz L, Nr. 418, Astra §1), nicht neu bewiesen | alle `q`, `K` spannend |
| 2 | Lemma L1: Korang-3-Lifts sind genau die Korang-4-Lifts mit `W + z = W` für ein sicheres `z ∈ Z(K)`; dabei `δ = pδ′`, und das Fenster `δ′ ≤ K` wird zu `δ ≤ Kp` | Handbeweis (§1.3) | alle `q` |
| 3 | (P1) Paarbudget: `δ\|Sec\| ≤ Σ_L P_L = Σ_P s(P)e(P) ≤ B_δ\|Sec\|` | Handbeweis, wörtlich wie Nr. 423; nachgerechnet E3 | alle `K` |
| 4 | Der Varianzschritt von Satz P trägt nicht: `μ = (p+1)\|Sec\|/N < 1/2`; `\|Z(K)\| ≥ N/2 − O(p²)`; Korollar Z0 ist leer | Handbeweis; Rechnung E1 (8 Familien, `p = 7, 11`) | alle `K ⊂ PG(3,p)` |
| 5 | Lemma RB: Für `δ < p` gilt (B) für `L` genau dann, wenn `(T^p − T)^p` jedes `R(T,u)`, `u ∈ U_L^⊥ ∖ 0`, teilt | Handbeweis (§2.2) | alle `p` |
| 6 | (M₄): Ist `n(t) > t`, `t ≤ p − 2`, so gilt `Σ_W u(w)^n = Σ_{G(α,u)=0} α^n` für `0 ≤ n ≤ t` und alle `u` | Handbeweis (§2.3); E3: `σ_j(u(W)) = 0` für alle `p⁴` Formen geprüft | `K` spannend, `p` prim |
| 7 | Lemma I₄: `(t−1)² + t < p` und `n(t) ≤ t` ⇒ `≥ p − t` Spalten kollinear | Handbeweis (§2.3), elementar (ohne Stevens–de Zeeuw); E1 | alle `K` |
| 8 | **Satz E₄ (Hyperebenenabschälung):** (M₄) bis `t`, `r = \|W ∖ Π\|`, `r + δ ≤ t` ⇒ `r ≤ δ`, `\|K ∩ π_∞\| ≤ 1`, `W ∩ Π` ist A3-Schicht mit Überschuss `δ − r`, `τ_W ≤ r + τ(W ∩ Π)`; liegt eine Spalte auf `π_∞`, so ist `τ_W = δ` | Handbeweis (§2.4), Dots Satz E auf vier Koordinaten gehoben | `p` prim, `δ < p` |
| 9 | **Satz S (Scheiben):** A3-Schicht; decken die „guten“ Fernlinien die Richtungsmenge `D`, so ist `τ = δ`, und die Löschmenge ist eindeutig (die Linearfaktoren von `G`) | Handbeweis (§2.5) | jedes `p`, `δ < p` |
| 10 | **Reduktionssatz R₄** = 6 + 8 + 9 + Nr. 419: Konzentration bis auf `t − δ` Punkte und gute Fernlinien ⇒ `τ_W = δ` | Handbeweis; Eingabe Nr. 419 in der Lesart (Eb_β) (§3) | `p ≥ p₀(δ)` prim |
| 11 | Satz 8′: reines 1-Phantom ⇒ `M_W ≥ min(⌊q/2⌋, m_min(K)) ≥ min(⌊q/2⌋, ⌈(q−1)/(λ(K)−1)⌉)`; kein reines Phantom ⇒ `τ_W = 1` | Handbeweis (§4.1); an allen Zeugen geprüft | **jeder Korang `r ≥ 3`**, jedes spannende `K`, `q ≥ 3` |
| 12 | Korollar 8E: Ein reines 1-Phantom liegt entweder in einer linearen Hyperebene (als A3-Phantom), oder jede affine Hyperebene verfehlt mindestens `t` Punkte | Handbeweis aus 8 und 11 | wie 8 |
| 13 | Normkurve, Fernebene `x₀ = 0`: `\|D ∩ m\| ∈ {0, (p−3)/2, (p−1)/2, p−1}` (`p ≡ 1 mod 3`) bzw. `{0, (p−1)/2, (p+1)/2}` (`p ≡ 2 mod 3`); die `D ∩ m` sind halbe Tori; bei `p ≡ 1 mod 3` decken `p` Linien mit `p − 1` Richtungen `D` | Handrechnung (§4.3); Rechnung E5 für alle Primzahlen `7 ≤ p ≤ 31` | Normkurve |
| 14 | Exakte Schichten (`δ = 0`) liegen in einer affinen Hyperebene: Normkurve `p = 5, 7`; Kegel+Punkt, Momentkurve `t⁴`, zwei Kegel `p = 5`; Kegel+Punkt, zwei Zufallsmengen, `p − 3` kollinear + 3 bei `p = 7` | laut CP-SAT (UNSAT) | wie genannt |
| 15 | Gegenbeispiel zu „exakt ⇒ Hyperebene“: `p − 2` kollineare Spalten plus 2 (`p = 5, 7`) und eine Zufallsmenge mit `λ = 3 = p − 2` (`p = 5`): exakte Schichten mit höchstens `3p` bzw. `4p` Punkten in jeder Hyperebene | Rechnung (Zeugen geprüft) | entartete `K` |
| 16 | Reine 1-Phantome: keines für 6 Familien bei `p = 5` und 8 Familien bei `p = 7` (darunter die Normkurve); keines der Normkurve in einer linearen Hyperebene bei `p = 7, 11` | laut CP-SAT (UNSAT) | wie genannt |
| 17 | A3-Modell der Normkurve (`x₀ = 0`): kein reines 1-Phantom bei `p = 7, 11, 13`; jede exakte A3-Schicht ist eine Ebene bei `p = 7, 11` | laut CP-SAT (UNSAT) | eine Fernebene |
| 18 | Konzentration allgemein (Hürde 1), (Eb_β) für `β < 1/2 + 3/(2p)` (Hürde 2), entartete `K`, `δ ≥ p − 2` | **offen** | — |

---

## 1. Das Korang-4-Modell

### 1.1 Definitionen

`p` prim (wo nicht anders gesagt; Satz A₄, L1, RB, S und 8′ gelten für jede Primzahlpotenz `q`). `Q = p^{p−2}`, `N = p³ + p² + p + 1 = |PG(3,p)|`.

- **Spalten:** `K = {k_1, …, k_p} ⊂ PG(3,p)`, paarweise verschieden, spannend; Vertreter `k_i ∈ F_p⁴`. `Λ: F_p^p → F_p⁴`, `x ↦ Σ x_i k_i`.
- **Sekanten:** `Sec(K)` = Geraden von `PG(3,p)` mit `≥ 2` Punkten aus `K`; zu `L ∈ Sec` der Zweiraum `U_L ⊂ F_p⁴` und der Annullator `U_L^⊥` (zwei Formen, projektiv die duale Gerade `L*`).
- `m_k` = Zahl der Sekanten durch `k`, `n(t) = #{k : m_k > t}`, `λ(K)` = größte Zahl kollinearer Spalten.
- `s(P)` = Zahl der Sekanten durch `P ∈ PG(3,p)`; `Z(K) = {P ∉ K : s(P) = 0}` (**sichere Richtungen**).
- **W-Schicht mit Überschuss δ:** `W ⊆ F_p⁴`, `|W| = p² + δ`, mit
  - **(B)** `W + U_L = F_p⁴` für jedes `L ∈ Sec` (jede der `p²` Nebenklassen getroffen);
  - **(G)** `(W − W) ∩ ⟨k⟩ = {0}` für jedes `k ∈ K`.
- **Belegung:** `a_{L,c} = |W ∩ c|` für Nebenklassen `c` von `U_L`; `Σ_c (a_{L,c} − 1) = δ`. `P_L = Σ_c C(a_{L,c}, 2)`, `B_δ = C(δ+1, 2)`.
- **Konflikt:** `w ≠ w′` mit `[w − w′] ∈ ⋃Sec ∖ K`. Nach (G) liegt jede Differenz in einem `U_L` außerhalb der Spaltenachsen, also ist jedes Paar in einer Nebenklasse eines `U_L` ein Konflikt, und umgekehrt. `M_W`, `τ_W` wie üblich; `τ_W ≥ δ`, denn eine Überdeckung lässt höchstens eine Zeile je Nebenklasse eines festen `U_L`, also `≤ p²` Punkte.
- **Exakt:** `δ = 0`. Dann trifft `W` jede Nebenklasse genau einmal und ist konfliktfrei. Gleichwertig: `|W| = p²` und alle Differenzrichtungen liegen in `Z(K)`.

### 1.2 Lift (Satz A₄) und Fenster

**Satz A₄** (Nr. 379 Satz L, Nr. 418, Astra §1; hier nicht neu bewiesen). `T = Λ⁻¹(W)` ist geradeneinfach blockierend ⇔ `W` ist W-Schicht; `c_T = δ·p^{p−4}`; `p^{p−4}M_W ≤ M(T) ≤ τ(T) ≤ p^{p−4}τ_W`.

**Fenster.** `ηQ/p³ ≤ c_T ≤ KQ/p` heißt `η/p ≤ δ ≤ Kp`: jedes `δ ≥ 1` liegt im Fenster, oben bis `δ = Kp` (Bestandsaufnahme §6.2 (c)). (St\*) auf Korang-4-Lifts folgt aus

`(St*₄)  τ_W < θ·p·δ  für alle W-Schichten mit 1 ≤ δ ≤ Kp, p ≥ p₀,`

und jede Familie mit `M_W ≥ θpδ` widerlegt (St\*) auf diesen Lifts. Für Route A ist etwa `K = 4C`, `θ < 5/(16C)`.

**Triviale Ränder.** `τ_W ≤ |W| = p² + δ < θpδ` gilt für `δ > p²/(θp − 1) ≈ p/θ`, bei Route A also für `δ > 3,2·C·p(1 + o(1))`. Das obere Fünftel des Fensters ist trivial. Die Schranke `τ_W ≤ δ·|Sec|` (je Sekante `δ` Punkte löschen) ist um den Faktor `p` zu schwach. Der ganze Inhalt von (St\*₄) ist, die Löschmengen der einzelnen Sekanten bis auf `o(p)` Punkte zusammenzulegen.

**Nah/fern (Nr. 392, B).** Für `δ ≤ q − 2` ist jede Schicht nah (`M_W ≤ δ`) oder fern. Die folgenden Sätze zeigen für gewisse ferne Kandidaten, dass sie nah sind.

### 1.3 Bezug zu Korang 3 (Lemma L1)

**Lemma L1.** Sei `z ∈ Z(K)` und `π_z: F_q⁴ → F_q⁴/⟨z⟩ ≅ F_q³`.
1. Ist `W + z = W`, so ist `T = Λ⁻¹(W)` der Korang-3-Lift von `W₃ = π_z(W)` mit den Spalten `π_z(K)`, und `δ = qδ′`.
2. Umgekehrt ist jeder Korang-3-Lift `T = Λ₃⁻¹(W₃)` ein Korang-4-Lift mit `W = W₃ × F_q` und sicherem `z = e₄`.
3. In beiden Fällen ist der Konfliktgraph von `W` die Aufblähung des Konfliktgraphen von `W₃`: jede Kante wird ein perfektes Matching zweier Fasern. Also `q·M_{W₃} ≤ M_W ≤ τ_W ≤ q·τ_{W₃}`.

*Beweis.* (1) `π_z(k_i) ∥ π_z(k_j)` hieße `z ∈ U_{ij}`, und `π_z(k_i) = 0` hieße `z = k_i`. Beides schließt `z ∈ Z` aus, also sind die `π_z(k_i)` paarweise unabhängig und spannend. `Λ⁻¹(W) = (π_z ∘ Λ)⁻¹(π_z(W))`, weil `W` eine Vereinigung von `⟨z⟩`-Nebenklassen ist. `|W| = q·|W₃|` gibt `δ = qδ′`.
(2) Wähle eine Linearform `ℓ` auf `F_q^q`, die nicht im Zeilenraum von `Λ₃` liegt, und setze `Λ = (Λ₃, ℓ)`, also Spalten `k_i = (k′_i, ℓ_i)`. Dann ist `Λ⁻¹(W₃ × F_q) = Λ₃⁻¹(W₃)`, und `e₄ ∈ Z`, weil `π_{e₄}(k_i) = k′_i` paarweise unabhängig sind.
(3) `w − w′ ∈ U_L ∖ 0` mit `z ∉ U_L` projiziert auf `π_z(U_L) ∖ 0`. Ist umgekehrt `w₃ − w₃′ ∈ π_z(U_L) ∖ 0`, so gibt es zu jedem Urbild `w` genau ein `w′` über `w₃′` mit `w − w′ ∈ U_L`, nämlich `U_L ∩ (w − w₃′ + ⟨z⟩)`. ∎

**Folge.** Das Korang-4-Fenster `δ ≤ Kp` enthält bei den Vielfachen von `p` den ganzen Korang-3-Fall `δ′ ≤ K`. Jeder Beweis von (St\*₄) für `δ` bis `Kp` beweist (St\*) auf Korang 3 mit. Er ist also mindestens so schwer wie der offene Korang-3-Rest (Nr. 431: nichtkollinearer, dreier-gekoppelter Endkern). Ehrlich lösbar ohne Korang 3 ist nur `δ < p` bzw. der Teil, in dem `W` keine sichere Periode hat.

---

## 2. Die Werkzeuge einzeln

| Werkzeug (Korang 3) | Korang 4 | Grund |
|---|---|---|
| Satz P, (P1) Paarbudget | **überträgt** (§2.1) | reine Zählung je Sekante |
| Satz P, Varianz der Sekanteninzidenz, Korollar Z0 | **überträgt nicht** | Mittelwert `μ < 1/2`; `Z` nie leer |
| Momentenfenster (M), Lemma 4 aus Nr. 422 | **überträgt** als (M₄) (§2.3) | Büschel werden duale Ebenen `k*`; `n(t) > t` genügt |
| Satz I (Stevens–de Zeeuw) | **überträgt elementar** bis `(t−1)² + t < p` (Lemma I₄); darüber nicht ausgeführt | im Raum treffen sich zwei Spaltenbüschel nur in Ebenen |
| Satz E (Ebenenabschälung) | **überträgt** als Hyperebenenabschälung E₄ (§2.4); dazu nötig: Lemma RB | E1–E3 hängen nur an (M) und an der Zahl der Koordinaten |
| ebener Satz Nr. 419 | **wird Eingabe** über die Scheiben (Satz S, §2.5); nötig in der Lesart (Eb_β) | A3-Schicht zerfällt in `p` ebene Schichten |
| Satz B, B1, B2, ZL, KH, AΔ, Drei-Strahl (Konzentration über `Z`) | **überträgt nicht** (§2.6) | `Z` ist im Raum generisch die halbe `PG(3,p)` |
| Satz 6 (Blokhuis, reiche Spalten) | nicht verfolgt | Projektion längs einer Spalte gibt ein Blockierproblem für Geraden in `AG(3,p)` (Größe `p² + δ`); kein Blokhuis-Gegenstück bekannt |
| Zerfall von `G` (Astra §2–§4) | plausibel übertragbar (Skizze §2.7); der Vorzeichenschritt (Astra §5) überträgt **nicht** | Träger `\|S\| ≈ p²` gegen Interpolationsgrad `t ≤ p − 2` |

### 2.1 Paarbudget

**(P1), Handbeweis wie Nr. 423.** Für jede Sekante ist `δ ≤ P_L ≤ B_δ`. Die untere Schranke folgt aus `C(a,2) ≥ a − 1`, die obere durch Zusammenlegen der Überschüsse. Jedes Konfliktpaar mit Richtung `P` liegt in einer Nebenklasse jedes `U_L` mit `L ∋ P`. Also gilt

`δ·|Sec| ≤ Σ_L P_L = Σ_P s(P)·e(P) ≤ B_δ·|Sec|,  e(P) = #Konfliktpaare mit Richtung P.`

**Varianzschritt.** Sekanten haben `p + 1` Punkte, `|Sec| ≤ C(p,2)`. Also ist der Mittelwert `μ = (p+1)|Sec|/N ≤ (p+1)p(p−1)/(2N) < 1/2`, und die Konfliktrichtungen haben fast alle `s(P) = 1`. Die Abschätzung (P2) von Nr. 423 („wenige Punkte mit `s < μ/2`“) ist leer. Ebenso Korollar Z0: `|Z| ≥ N − p − |Sec|(p−1) ≥ N − p − p(p−1)²/2`, also mehr als die Hälfte aller Punkte. E1 bestätigt das: `μ = 0,42` (`p = 7`) bzw. `0,45` (`p = 11`) für jede Familie mit `C(p,2)` Sekanten, `|Z| ≥ 267` von 400 bzw. `903` von 1464.

**Was bleibt.** `E ≤ B_δ|Sec| ≤ B_δp²/2` Konfliktkanten bei `C(p²+δ, 2)` Paaren. Bei festem δ ist ein Anteil `1 − O(δ²/p²)` aller Paare konfliktfrei. Für `τ_W` (Ziel `θpδ`) ist das um den Faktor `p` zu schwach.

### 2.2 Rédei-Lemma (neu im Korang 4)

Im Korang 3 ist `U_L^⊥` eindimensional, und „(T^p − T) teilt R(T,u)“ ist wörtlich (B). Im Korang 4 ist `U_L^⊥` zweidimensional. Das Rédei-Polynom sieht dann nur die Geradensummen der Belegung auf `F_p⁴/U_L ≅ F_p²`.

Für eine Linearform `u` sei `R(T,u) = Π_{w∈W}(T − u(w))`.

**Lemma RB.** Sei `δ < p` und `L ∈ Sec`. Dann gilt: `W` trifft jede Nebenklasse von `U_L` ⇔ `(T^p − T)^p` teilt `R(T,u)` für jedes `u ∈ U_L^⊥ ∖ 0`.

*Beweis.* „⇒“: Jede Niveaumenge von `u` ist Vereinigung von `p` Nebenklassen, trägt also `≥ p` Punkte. „⇐“: Die Belegung `a: F_p² → ℤ_{≥0}` habe Summe `p² + δ`. Jede Gerade von `F_p²` trage `≥ p`. Ist `a(c₀) = 0`, so trägt jede der `p + 1` Geraden durch `c₀` auf ihren übrigen `p − 1` Zellen mindestens `p`. Also ist `Σ_{c∈ℓ∖c₀}(a_c − 1) ≥ 1` für jede dieser Geraden. Sie zerlegen `F_p² ∖ {c₀}`, also `δ = −1 + Σ_{c≠c₀}(a_c − 1) ≥ p`, ein Widerspruch. ∎

Die Schranke ist scharf. Eine leere Zelle und je ein Doppelpunkt auf den `p + 1` Geraden durch sie geben `δ = p` ohne (B).

### 2.3 Momentenfenster (M₄) und Lemma I₄

Setze `G(T,u) = Σ_{j=0}^{δ} (−1)^j σ_j(u) T^{δ−j}`, wobei `σ_j(u)` die elementarsymmetrischen Funktionen der Werte `u(w)`, `w ∈ W`, sind. `G` ist homogen vom Grad `δ` in `(T, u)`.

**Satz (M₄).** Sei `δ < t ≤ p − 2` und `n(t) > t`. Dann gilt `σ_j ≡ 0` für `δ < j ≤ t` als Form in vier Veränderlichen. Mit Newton folgt für **alle** `u` (auch über dem algebraischen Abschluss)

`Σ_{w∈W} u(w)^n = Σ_{G(α,u)=0} α^n   (0 ≤ n ≤ t),`

wobei die Wurzeln mit Vielfachheit zählen und bei `n = 0` modulo `p` gerechnet wird.

*Beweis.* Für `u ∈ U_L^⊥ ∖ 0` ist nach (B) jede Niveaumenge mindestens `p`-fach belegt, also `R = (T^{p²} − T^p)·G̃` mit `deg G̃ = δ`. Koeffizientenvergleich: `T^{p²}G̃` belegt die Grade `p²` bis `p² + δ`, `T^pG̃` die Grade `≤ p + δ`. Also ist `G̃ = G(·,u)`, und `σ_j(u) = 0` für `δ < j < p² − p`.

Für eine Spalte `k` liegen die `m_k` dualen Geraden `L* = k* ∩ k_j*` (`L ∋ k`) in der dualen Ebene `k*`. Auf jeder `L*` ist `σ_j` eine binäre Form vom Grad `j ≤ p` mit `p + 1` Nullstellen, also null. In `k*` ist `σ_j` eine ternäre Form, die auf `m_k > j` verschiedenen Geraden verschwindet, also null. Bei `n(j) ≥ n(t) > t ≥ j` verschwindet `σ_j` auf mehr als `j` verschiedenen Ebenen, also identisch. Newtons Identitäten gelten über jedem kommutativen Ring. ∎

**Lemma I₄ (Ersatz für Satz I, elementar).** Sei `(t − 1)² + t < p` und `n(t) ≤ t`. Dann liegen mindestens `p − t` Spalten auf einer Geraden.

*Beweis.* Mindestens `p − t ≥ 2` Spalten sind klein (`m_k ≤ t`). Seien `k ≠ k′` klein und `ℓ = kk′`. Ein Punkt `x ∈ K ∖ ℓ` liegt auf einer Geraden durch `k` und einer durch `k′`. Beide sind `≠ ℓ`, verschieden und schneiden sich höchstens in `x`. Also `|K ∖ ℓ| ≤ (t−1)²`. Eine kleine Spalte `y ∉ ℓ` sähe die `≥ p − (t−1)²` Spalten auf `ℓ` auf verschiedenen Sekanten, also `m_y > t`, ein Widerspruch. Also liegen alle `≥ p − t` kleinen Spalten auf `ℓ`. ∎

Satz I aus Nr. 423 braucht Stevens–de Zeeuw, weil er `t = p^{0,51} > √p` will. Für Satz E₄ mit `r = O(1)` genügt I₄. Für die Normkurve ist `m_k = p − 1`, also (M₄) bis `t = p − 2` (E1).

### 2.4 Hyperebenenabschälung (Satz E₄)

**Satz E₄.** Sei `p` prim, `W` eine W-Schicht mit Überschuss `δ`, (M₄) gelte bis `t ≤ p − 2`. Sei `Π = {u₀ = c}` eine affine Hyperebene mit Richtungsraum `H₀ = ker u₀` und Fernebene `π_∞ = P(H₀)`, `R = W ∖ Π`, `r = |R|`, `r + δ ≤ t`. Dann gilt:
1. `r ≤ δ`.
2. `|K ∩ π_∞| ≤ 1`.
3. Für jede Sekante ist `d_L = L ∩ π_∞` ein Punkt, und `W₀ = W ∩ Π` trifft jede Gerade von `Π` mit Richtung in `D_Π = {d_L}`. `W₀` ist eine **A3-Schicht** mit Überschuss `δ − r`, und Konflikte in `W₀` sind genau Paare auf einer `D_Π`-Geraden.
4. `τ_W ≤ r + τ_{A3}(W₀)`.
5. Liegt eine Spalte auf `π_∞`, so ist `W₀` exakt, `r = δ` und `τ_W = δ`.

*Beweis.* Verschiebe so, dass `c = 0`, und wähle Koordinaten `u = (v, z)`, `v ∈ F_p³`, mit `u₀ = (0, 1)`.

(1) Wie Dot E1. An `u₀` tragen nur die Außenpunkte bei. Ihre höchstens `r` verschiedenen Werte und die höchstens `δ` Wurzeln `≠ 0` von `G(·, u₀)` sind zusammen `≤ r + δ ≤ t` verschiedene Werte. (M₄) für `n = 1…t` und Vandermonde geben gleiche Vielfachheiten modulo `p`, wegen `r, δ < p` ganzzahlig. Also `r ≤ δ`.

(2), (3) Wie Dot E2–E3 mit drei statt zwei `v`-Koordinaten. Setze `F(X,v,z) = X^δ G(X⁻¹, u)` und `Q(X,v,z) = Π_{w∈R}(1 − Xu(w))`. Nach (M₄) hängen die Potenzsummen von `F/Q` bis Grad `t` nur von `v` ab (sie sind die Potenzsummen auf `W₀`). Die Kreuzdifferenz `F(z)Q(z′) − F(z′)Q(z)` hat Grad `≤ δ + r ≤ t` und verschwindet bis Grad `t`, also identisch. Jeder Faktor von `Q(z)` hängt von `z` ab, denn Außenpunkte haben `z`-Koordinate `≠ 0`. Daher sind `Q(z)` und `Q(z′)` teilerfremd. Es folgt `Q | F`, und der Quotient `G₀(T, v)` ist von `z` unabhängig, monisch vom Grad `δ − r`.

Einsetzen einer Sekantennormalen und Kürzen der monischen Faktoren der Außenpunkte gibt für **alle** `u ∈ U_L^⊥`:

`Π_{w∈W₀}(T − u(w)) = (T^p − T)^p · G₀(T, v).`

Liegt `L` in `π_∞`, so ist `u₀ ∈ U_L^⊥`. Die linke Seite wird `T^{|W₀|}`, die rechte hat alle Elemente von `F_p` als Wurzeln, ein Widerspruch. Das zeigt (2).

Sonst ist `U_L ∩ H₀ = ⟨d_L⟩`, und die Einschränkung `U_L^⊥ → H₀*` ist injektiv mit Bild `d_L^⊥`. Lemma RB in `H₀/⟨d_L⟩ ≅ F_p²`, mit Überschuss `δ − r < p`, zeigt: `W₀` trifft jede `d_L`-Gerade in `Π`.

Ein Konflikt in `W₀` hat eine Differenz in `H₀ ∩ U_L = ⟨d_L⟩`, liegt also auf einer `d_L`-Geraden mit zwei Punkten. Umgekehrt ist jedes solche Paar ein Konflikt.

(4) Lösche `R` und eine Überdeckung in `W₀`.

(5) Ist `k ∈ π_∞`, so ist `d_L = k` für jede Sekante durch `k`. Nach (G) trägt jede `k`-Gerade von `Π` höchstens einen Punkt, nach (3) mindestens einen. Also `|W₀| = p²`, und `W₀` ist exakt und konfliktfrei. Damit `τ_W ≤ r ≤ δ ≤ τ_W`. ∎

**A3-Modell.** Liegt `K` affin zu `π_∞`, so ist `D_Π` die Richtungsmenge, die `K ⊂ AG(3,p)` bestimmt. Die A3-Schicht `W₀ ⊂ AG(3,p)`, `|W₀| = p² + δ₀`, trifft jede Gerade mit Richtung in `D_Π`. Das ist das dreidimensionale Gegenstück zum ebenen Modell (Korang 3), **kein** Korang-3-Fall. Das ebene Modell kommt erst über die Scheiben (§2.5).

### 2.5 Scheiben: vom A3-Modell zum ebenen Modell (Satz S)

Sei `W ⊂ AG(3,p)` eine A3-Schicht zu `D ⊂ π_∞ ≅ PG(2,p)` mit Überschuss `δ < p`. Für eine Fernlinie `m` sei `D_m = D ∩ m`. Die `p` parallelen Ebenen `σ` mit Fernlinie `m` heißen **Scheiben**.

Jede Scheibe trägt `p + δ_σ ≥ p` Punkte und trifft jede ihrer Geraden mit Richtung in `D_m`, und `Σ_σ δ_σ = δ`. Jede Scheibe ist also eine Schicht des **ebenen Modells** zur Richtungsmenge `D_m` mit Überschuss `δ_σ ≤ δ`.

**Definition.** `m` heißt **gut**, wenn `|D_m| > δ` und jede Scheibe `σ` eine Teilmenge `X_σ`, `|X_σ| = δ_σ`, hat, nach deren Löschung jede `D_m`-Gerade in `σ` genau einen Punkt trägt.

**Satz S.** Decken die guten Fernlinien `D`, so ist `X = ⋃_σ X_σ` von der guten Linie unabhängig, `|X| = δ`, und `W ∖ X` trifft jede `D`-Gerade genau einmal. Insbesondere ist `τ = δ`, und die Löschmenge ist eindeutig: Sie besteht aus den Linearfaktoren `T − u(x)` von `G`.

*Beweis.* Für `u ⊥ d`, `d ∈ D`, ist jede Niveaumenge von `u` eine Ebene aus `p` Geraden der Richtung `d`. Also teilt `(T^p − T)^p` das Polynom `R(T,u)`, und der Quotient ist `G(T,u)`, gebildet aus den obersten `δ + 1` Koeffizienten.

Sei `m` gut und `u ⊥ d` für ein `d ∈ D_m`. Ist `u` kein Vielfaches der Form `u_m` der Scheibenklasse, so sind die Niveaulinien von `u` in jeder Scheibe die `d`-Geraden. Nach Löschen von `X_σ` liefert jede Scheibe genau den Faktor `T^p − T`. Für `u = u_m` ist `u` auf jeder Scheibe konstant, und dasselbe gilt direkt. In beiden Fällen

`R(T,u) = (T^p − T)^p · Π_{x∈X}(T − u(x)),  also  G(T,u) = Π_{x∈X}(T − u(x)).`

Diese Gleichung gilt auf allen `F_p`-Punkten der dualen Geraden `d^⊥`, `d ∈ D_m`. Koeffizientenweise ist die Differenz eine Form vom Grad `j ≤ δ < p + 1`. Sie verschwindet auf jeder dieser Geraden und dann, wegen `|D_m| > δ`, auf mehr als `j` Geraden einer Ebene, also identisch.

`G = Π(T − u(x))` legt die Multimenge `X` fest (eindeutige Zerlegung, verschiedene `x` geben verschiedene Faktoren). Also ist `X` für alle guten `m` dasselbe. Zu `d ∈ D` wähle eine gute Linie `m ∋ d`. Jede `d`-Gerade liegt in einer Scheibe von `m` und trägt dort nach Löschen von `X` genau einen Punkt. ∎

**Wann ist `m` gut?** Gebraucht wird der ebene Satz für eine **beliebige** Richtungsmenge:

> **(Eb_β)** Zu `β > 0` und `D₀` gibt es `p₀`, so dass für Primzahlen `p ≥ p₀`, jede Menge `D′ ⊂ ℓ_∞` mit `|D′| ≥ βp` und jedes `W′ ⊂ AG(2,p)`, `|W′| = p + d`, `d ≤ D₀`, das jede `D′`-Gerade trifft, gilt: Es gibt `X′ ⊂ W′`, `|X′| = d`, mit `W′ ∖ X′` genau einmal auf jeder `D′`-Geraden.

Nr. 419 ist für `D′ = D_{K′}` registriert (`K′` spannende `p`-Menge, also `|D′| ≥ (p+3)/2`). Astras Beweis benutzt von `K′` nach meiner Lesart nur die Anzahl `m = |D′|`:
- §2–§3 (Zerfall) brauchen `m ≥ b = p/3 + 10(D+1)²√p`;
- §5 braucht `t = min(m−1, p−2)` mit `3(t − 6) > p + 2d`, also ebenfalls nur `m > p/3 + O(1)`; „`t ≥ (p+1)/2`“ wird dort nur bequemlichkeitshalber benutzt.

**Lesart, nicht gegengelesen:** Nr. 419 beweist (Eb_β) für jedes `β > 1/3`. Für `β ≥ (p+3)/(2p)` ist das unkritisch, weil dort nur die Größe von `D_{K′}` in den Beweis eingeht. Für `1/3 < β < 1/2` ist es Hürde 2 (§3.2).

Gegenprobe zu kleinen `D′`: GROSS_PHANTOME Satz 3 baut reine ebene Phantome (`d = 1`) für Untergruppen `H`, also `|D′| = |H|`, sobald `R(H) ≠ F_p^*`. Das gelingt nur bei `(|H| − 1)² ≳ p`. Laut E3 dort ist die größte Richtungszahl eines reinen Phantoms `4` bei `p = 11` und `4` bei `p = 13`, also unter `(p−1)/2`. Für `d = 1` gilt (Eb) bei `p = 11, 13` also schon ab `|D′| ≥ 5` (B).

### 2.6 Warum die Konzentrationssätze nicht übertragen

Satz B, B1, B2, ZL (Nr. 423, 426), KH, AΔ und der Drei-Strahl-Satz (Nr. 431) arbeiten alle nach demselben Schema:
1. Konflikte sind wenige (Satz P).
2. Also liegen fast alle Differenzen von `W` in der kleinen Menge `Z ⊂ PG(2,p)`.
3. Struktur von `Z` (kollinear, schwerer Kern, Strahlen) erzwingt eine Ebene.

Im Korang 4 trägt Schritt 2 nichts:
- `|Z| ≥ N/2 − O(p²)` (§2.1), mehr als die Hälfte der Richtungen ist sicher.
- Eine Menge von `p²` Punkten mit allen Differenzen in `Z` ist genau eine exakte Schicht (§1.1). Ob sie in einer Hyperebene liegt, ist Hürde 1 selbst.
- Die Gegenbeispiele aus §3.3 (exakt, in keiner Hyperebene, mit `≤ 4p` Punkten je Hyperebene) zeigen, dass ein Argument „wenige Konflikte ⇒ Hyperebene“ ohne Zusatzannahme an `K` falsch ist.

Das Gegenstück zur Struktur von `Z` müsste eine Aussage über **exakte Schichten** sein, nicht über Richtungen (Vermutung H₄, §3.1).

### 2.7 Zerfall von `G` und Vorzeichenschritt (Skizze, nicht ausgeführt)

Astras Route (§2–§5) hat zwei Hälften.

**Zerfall.** Auf einem Formenbüschel mit `m ≥ b` Sekantennormalen zerfällt `G` in Linearfaktoren. Im Korang 4 liefert eine generische Gerade `ℓ*` in einer dualen Spaltenebene `k*` genau `m_k` Sekantennormalen. Bei `m_k ≥ b` zerfällt also `G|_{ℓ*}`. Mit einem Bertini-Argument (generische Geraden erhalten irreduzible Faktoren) zerfällt `G|_{k*}`, und mit Astras Klebeschritt (§4) bei genügend vielen guten Spalten auch `G` global. Ich habe das nicht ausgeführt; Belegart „Skizze“.

**Vorzeichen.** Aus dem Zerfall folgt wie bei Astra: `μ = 1_W − Σ_i 1_{z_i}` annulliert alle Polynome vom Grad `≤ t`, und jede Sekantennebenklasse hat `μ`-Gewicht genau 1. Im Korang 4 braucht man dazu RB in Fourierform: Geradensummen `p` in allen Richtungen ⇒ konstant 1.

Ist `μ ≥ 0` (alle `z_i ∈ W`), so ist `W ∖ {z_i}` exakt und `τ_W = δ`. Astra zeigt `μ ≥ 0` über „Träger auf einer Kurve vom Grad ≤ 2“: `|S| ≈ p` gegen Interpolationsgrad `t ≈ p/2`. Im Korang 4 ist `|S| ≈ p²` bei `t ≤ p − 2`. Polynome vom Grad `≤ t` in vier Variablen trennen dann keinen Punkt mehr zwingend ab, und die Dimensionszählung kehrt sich um.

**Der Vorzeichenschritt ist die Stelle, an der der Korang-3-Beweis bricht.** Bei `δ = 1` ist `μ ≥ 0` genau „kein reines Phantom“ (§4). Satz E₄ umgeht den Vorzeichenschritt: Er braucht keinen Zerfall, nur (M₄) und Konzentration.

---

## 3. Reduktionssatz und wo er nicht greift

**Satz R₄.** Sei `δ ≤ D₀` fest, `p ≥ p₀(D₀)` prim, und (Eb_β) gelte für ein `β`. Sei `K ⊂ PG(3,p)` spannend, `W` eine W-Schicht mit Überschuss `δ`, `t ≤ p − 2` mit `n(t) > t`. Es gebe eine affine Hyperebene `Π` mit `|W ∖ Π| ≤ t − δ`.

Dann gilt `τ_W = δ` (also `M(T) ≤ τ(T) ≤ c_T`), sobald einer der folgenden Fälle vorliegt:
- (a) eine Spalte liegt auf `π_∞(Π)`;
- (b) `K` ist affin zu `π_∞`, und die Fernlinien `m ⊂ π_∞` mit `|D_Π ∩ m| ≥ βp` überdecken `D_Π`.

*Beweis.* E₄ gibt `r ≤ δ`, (a) direkt und in (b) eine A3-Schicht mit Überschuss `δ − r`. Jede Fernlinie mit `|D_Π ∩ m| ≥ βp > δ` ist nach (Eb_β) gut. Satz S gibt `τ(W₀) = δ − r`, und E₄ (4) gibt `τ_W ≤ δ`. ∎

**Voraussetzungen im Einzelnen.**
- `n(t) > t`: nach Lemma I₄ automatisch für `t ≤ √p − 1`, außer wenn `≥ p − t` Spalten kollinear sind.
- Konzentration bis auf `t − δ` Punkte: Hürde 1.
- Bedingung (b) prüft man allein an `K`. Für die Normkurve ist sie bei `π_∞ = {x₀ = 0}` und `p ≡ 1 mod 3` mit `β = (p−1)/p` erfüllt (§4.3), also mit der registrierten Fassung von Nr. 419.

### 3.1 Hürde 1: Konzentration

**Vermutung H₄.** Hat `K` höchstens `p − 3` kollineare Spalten, so liegt jede exakte Schicht in einer affinen Hyperebene.

Stabile Fassung: Jede W-Schicht mit festem `δ` liegt für `p ≥ p₀(δ)` bis auf `O_δ(1)` Punkte in einer affinen Hyperebene.

Mit H₄ in stabiler Form, (M₄) und Satz R₄ folgt (St\*₄) mit `τ_W = δ` für jedes nicht entartete `K`, bei dem (b) gilt.

**Belege für H₄** (E2, laut CP-SAT UNSAT gegen „exakt und in keiner Hyperebene“):

| `p` | Spaltenmengen | `λ(K)` |
|---|---|---|
| 5 | Normkurve, Kegel+Punkt, zwei Kegel, Momentkurve `t⁴` | 2 |
| 7 | Normkurve, Kegel+Punkt, zufall1, zufall2, `p−3` kollinear + 3 | 2–4 |

Dazu die Stabilitätsläufe in §5 (E3, Modus `weit`).

**Gegenbeispiele bei Entartung** (E2, Zeugen in `zeugen/`):
- `p − 2` kollineare Spalten plus zwei: bei `p = 5` höchstens 15 von 25, bei `p = 7` höchstens 28 von 49 Punkten in einer Hyperebene;
- eine Zufallsmenge mit `λ = 3 = p − 2` bei `p = 5`: höchstens 15 von 25.

Diese Schichten sind exakt, haben keine Periode und enthalten keine volle Gerade. H₄ ist also ohne die Voraussetzung an `λ` falsch, und die Grenze `p − 3` ist bei `p = 5, 7` scharf.

### 3.2 Hürde 2: schmale Fernlinien

Ist `K` affin zu `π_∞` und hat keine Fernlinie mindestens `(p+3)/2` Richtungen von `D_Π`, so braucht Satz R₄ die Lesart (Eb_β) mit `β < 1/2`. Das tritt bei der Normkurve für `p ≡ 2 mod 3` auf: Dort ist `max_m |D ∩ m| = (p+1)/2` (§4.3, E5). Bei `d = 1` ist es für `p = 11, 13` durch die Phantomtabelle von Nr. 418 gedeckt (§2.5).

### 3.3 Die übrigen Fälle

| Fall | Warum R₄ nicht greift | Stand |
|---|---|---|
| (i) keine Konzentration | Hürde 1 | H₄ belegt bei `p = 5, 7`; offen |
| (ii) entartete `K` (`≥ p − t` kollinear) | (M₄) nur bis `t < p − λ`; H₄ falsch (§3.1) | Gegenstück zu „`p − 1` kollinear plus eine“ (Nr. 423 §3), dort mit Blokhuis gelöst; hier offen |
| (iii) `δ ≥ t`, insbesondere `p − 2 ≤ δ ≤ Kp` | kein Momentenfenster (`δ < j ≤ t` leer) | enthält nach L1 den ganzen Korang-3-Fall bei `δ = pδ′`; trivial nur `δ > p/θ` |
| (iv) schmale Fernlinien | Hürde 2 | Normkurve `p ≡ 2 mod 3` |
| (v) `K` affin, Fernebene ohne gute Linien | Bedingung (b) | nicht untersucht |

---

## 4. Der wichtigste Restfall: δ = 1

Für `δ = 1` liegt der ganze Fall (iii) außerhalb. (M₄) gilt bis `t = max{t : n(t) > t}`, und der Vorzeichenschritt ist genau die Phantomfrage.

### 4.1 Satz 8′ (Lemma 8 für jedes `K` und jeden Korang)

Sei `W` eine W-Schicht vom Korang `r ≥ 3` mit Überschuss 1, `q ≥ 3`, `p₀ = ΣW` (Satz 1, Nr. 418). Ist `p₀ ∈ W`, so ist `τ_W = 1`.

**Satz 8′.** Ist `p₀ ∉ W` (reines Phantom), so gilt

`M_W ≥ min(⌊q/2⌋, m_min(K)) ≥ min(⌊q/2⌋, ⌈(q−1)/(λ(K)−1)⌉),  m_min = min_k m_k.`

*Beweis.* Verschiebe `p₀` nach 0. Nach Satz 1 ist `E_L = W ∩ U_L` für jede Sekante ein Paar, und die Konfliktkanten sind genau diese Paare.

- **Typ (i)** heißt `W ∩ ⟨k⟩ = {w_k}`, **Typ (ii)** heißt `W ∩ ⟨k⟩ = ∅`; nach (G) gibt es nichts anderes.
- Für zwei Spalten `i, j` vom Typ (i) ist `E_{ij} = {w_i, w_j}`. Die `w_k` vom Typ (i) bilden also eine Clique.
- Für `k` vom Typ (ii) schneiden sich die `U_L` der `m_k` Sekanten durch `k` paarweise genau in `⟨k⟩`. Ihre Paare `E_L` meiden `⟨k⟩`, sind also paarweise disjunkt.

Gibt es eine Spalte vom Typ (ii), so ist `M_W ≥ m_k ≥ m_min`, sonst `M_W ≥ ⌊q/2⌋` aus der Clique. Zuletzt hat jede Gerade durch `k` höchstens `λ − 1` weitere Spalten, also `m_k ≥ (q−1)/(λ−1)`. ∎

Für die Normkurve ist `m_min = q − 1`, und es folgt Lemma 8. Neu ist, dass nichts an „je vier Spalten unabhängig“ hängt.

**Korollar.** Für Spaltenmengen mit `λ(K) ≤ 1 + 1/(2θ)` gilt bei `δ = 1`: (St\*) auf dem Lift ⇔ es gibt kein reines Phantom. Ein reines Phantom gibt `M(T) ≥ θ′qc_T` mit `θ′ = M_W/q ≥ min(1/2 − 1/(2q), 2θ(1 − 1/q)) ≥ θ` für `q ≥ 3`.

### 4.2 Korollar 8E: Phantome meiden Hyperebenen

Sei `W` ein reines Phantom, (M₄) bis `t ≥ 2`, `p ≥ 5`, `m_min ≥ 2` (immer, da `K` spannt). Dann gilt für jede affine Hyperebene `Π` eine der beiden Aussagen:
- `|W ∖ Π| ≥ t`;
- `Π` ist linear (`0 ∈ Π`), `W ⊂ Π`, und `W` ist ein reines Phantom des A3-Modells zu `D_Π`.

*Beweis.* Ist `r = |W ∖ Π| ≤ t − 1`, so ist nach E₄ `r ≤ 1`.
- `r = 1`: `W₀` ist exakt, also `τ_W ≤ 1`, gegen `M_W ≥ min(⌊p/2⌋, m_min) ≥ 2`.
- `r = 0`: `u₀(ΣW) = (p² + 1)c = c` und `ΣW = 0`, also `c = 0`. `W₀ = W` ist eine A3-Schicht mit Überschuss 1 und Summenpunkt `0 ∉ W`. ∎

Für die Normkurve (`t = p − 2`) heißt das: Ein reines Phantom hat in jeder affinen Hyperebene höchstens `p² − p + 3` Punkte, außer es ist ein A3-Phantom in einer linearen Hyperebene. Rechnung E7 schließt den zweiten Fall bei `p = 7, 11` aus. Astras Ebenenschranke (Nr. 419: mindestens `C(p,2) − 2(p−1) + 1` Punkte außerhalb jeder affinen **2-Fläche**) ist eine andere, stärkere Aussage über kleinere Unterräume.

### 4.3 Normkurve: Scheiben sind halbe Tori

`K = {(1, t, t², t³) : t ∈ F_p}`, Fernebene `π_∞ = {x₀ = 0}` (die Schmiegebene im fehlenden Kurvenpunkt `(0,0,0,1)`). `K` ist affin dazu, und `D = {(1, σ₁, σ₁² − σ₂)}` mit `σ₁ = s + t`, `σ₂ = st`, `s ≠ t`. Die Abbildung `{s,t} ↦ Richtung` ist injektiv, also `|D| = C(p,2)`.

**Handrechnung.** Eine Fernlinie `a + bσ₁ + c(σ₁² − σ₂) = 0` mit `c ≠ 0` legt `σ₂` als Funktion von `σ₁` fest. Ein Paar `s ≠ t` über `F_p` existiert genau dann, wenn die Diskriminante

`f_m(σ₁) = −3σ₁² − 4(a + bσ₁)/c`

ein Quadrat `≠ 0` ist. Mit `χ` dem quadratischen Charakter und `Σ_x χ(f(x)) = −χ(−3)` bei `f` ohne Doppelwurzel folgt `|D_m| = (p − #Nullstellen − χ(−3))/2`. Bei Doppelwurzel ist `|D_m| = p − 1` oder `0` je nach `χ(−3)`. Linien mit `c = 0` liefern `(p−1)/2`.

Wegen `χ(−3) = 1 ⇔ p ≡ 1 mod 3`:

| `p mod 3` | Werte von `\|D ∩ m\|` | Linien mit `p − 1` Richtungen |
|---|---|---|
| 1 | `0` (eine Linie), `(p−3)/2`, `(p−1)/2`, `p−1` (`p` Linien) | `p` Linien, sie decken `D` doppelt |
| 2 | `0` (`p + 1` Linien), `(p−1)/2`, `(p+1)/2` | keine; Maximum `(p+1)/2 = (p+3)/2 − 1` |

Bestätigt für alle Primzahlen `7 ≤ p ≤ 31` (E5).

**Halbe Tori.** Hat `f_m` zwei Nullstellen `ρ₁, ρ₂ ∈ F_p`, so ist `D_m` unter der Projektivität `σ₁ ↦ (σ₁ − ρ₁)/(σ₁ − ρ₂)` eine Nebenklasse der Quadrate in `F_p^*`, bis auf einen Punkt. Das ist ein halber zerfallender Torus von `PGL(2,p)`. Ist `f_m` irreduzibel, entsteht analog ein halber nicht zerfallender Torus (nicht ausgeschrieben). Die Scheibenrichtungen der Normkurve sind also genau die Mengen vom Typ „Untergruppe vom Index 2“, für die GROSS_PHANTOME Satz 3 reine ebene Phantome bauen würde, wenn `R(H) ≠ F_p^*` wäre. Für Index 2 ist `R(H) = F_p^*` zu erwarten, und Nr. 418 E3 findet bei `p = 11, 13` kein ebenes reines Phantom mit `≥ 5` Richtungen.

**Folge für Satz R₄.**
- Bei `p ≡ 1 mod 3` greift (b) mit den `p` vollen Linien, und es genügt die registrierte Fassung von Nr. 419: `|D′| = p − 1 ≥ (p+3)/2`. Nach meiner Lesart beweist Astra genau diese Größenbedingung; eine Gegenlese muss das bestätigen.
- Bei `p ≡ 2 mod 3` braucht man (Eb_{1/2}) für halbe Tori.

Das gilt für diese eine Fernebene. Andere Fernebenen mit höchstens einer Spalte geben andere `D_Π`. Das ist nicht durchgerechnet.

### 4.4 Stand bei δ = 1

| Teilaussage | Stand |
|---|---|
| (St\*) bei `δ = 1` ⇔ kein reines Phantom (bei beschränktem `λ`) | Satz 8′, Handbeweis |
| reines Phantom in einer Hyperebene ⇒ A3-Phantom | Korollar 8E, Handbeweis |
| A3-Phantome der Normkurve (`x₀ = 0`) | keine bei `p = 7, 11, 13` (E6) |
| Phantome der Normkurve in linearen Hyperebenen | keine bei `p = 7, 11` (E7) |
| Phantome fern von allen Hyperebenen | offen für `p ≥ 11`; bei `p = 5, 7` gibt es gar keine (E4) |

---

## 5. Gegenrechnungen bei p = 5, 7, 11

Hardware: 4 vCPU, Python 3, OR-Tools 9.15 (CP-SAT). „Laut CP-SAT (UNSAT)“ heißt Status `INFEASIBLE`. Kein `ca3_search`-Lauf, `moves/sec` entfällt. Wo 4 Worker liefen, ist der gefundene Zeuge nicht deterministisch. Die Zeugen liegen deshalb als Dateien vor und werden in `run_all.sh` nur mit der Standardbibliothek geprüft.

| Lauf | Inhalt | Ergebnis | Belegart |
|---|---|---|---|
| E1 | `e1_geometrie.py 7`, `11`: 8 Familien (Normkurve, Kegel+Punkt, zwei Kegel, `p−2`/`p−3` kollinear plus 2/3, Momentkurve `t⁴`, zwei Zufallsmengen) | `μ ∈ [0,16; 0,45]`, stets `< 1/2`; `\|Z\| ≥ 267/400` bzw. `903/1464`; Lemma I₄ in allen Fällen erfüllt; (M₄)-Fenster `t = p − 2` für alle Familien mit `m_min = p − 1`; sichere Geraden: Normkurve 71 (`p = 7`), 122 (`p = 11`) | Rechnung, exakt |
| E2 | `e2_exakt.py`: exakte Schicht, in keiner affinen Hyperebene | UNSAT: `p = 5` Normkurve, Kegel+Punkt, zwei Kegel, `t⁴`; `p = 7` Normkurve, Kegel+Punkt, zufall1, zufall2, `p−3` kollinear + 3. Gefunden: `p = 5` `p−2` kollinear + 2 und zufall1 (`λ = 3`), je max. 15/25 in einer Hyperebene; `p = 7` `p−2` kollinear + 2, max. 28/49 | laut CP-SAT (UNSAT); Zeugen geprüft |
| E3 | `e3_schichten.py 7 …`: W-Schichten `δ = 1, 2, 3` (Zufallsziel, Seed 1) | 9 Schichten (Normkurve, Kegel+Punkt, zufall2 je `δ = 1, 2, 3`): alle nah, `τ_W = M_W = δ`; kleinstes `r = \|W ∖ Π\|`: Normkurve und zufall2 `0`, Kegel+Punkt `r = δ`; (M₄) für alle `p⁴` Formen erfüllt; `Σ_L P_L` im Intervall von (P1), gleich der Kantenzahl bei der Normkurve (`s ≤ 1`), größer bei den anderen (Richtungen mit `s ≥ 2`) | Heuristische Suche (keine Vollständigkeit); Auswertung exakt |
| E3w | dto. mit „jede Hyperebene verfehlt `≥ 2δ + 1` Punkte“, Normkurve `δ = 2` | UNKNOWN nach 400 s (4 Worker); keine Aussage | nicht entschieden |
| E4 | `e4_phantom.py`: reines 1-Phantom | UNSAT: `p = 5` sechs Familien; `p = 7` Kegel+Punkt, zwei Kegel, `p−2` kollinear + 2, `p−3` kollinear + 3, `t⁴`, zufall1, zufall2. Normkurve `p = 7`: UNSAT nach 900 s Grenze (4 Worker; bestätigt Nr. 418 E6) | laut CP-SAT (UNSAT) |
| E5 | `e5_scheiben.py 7 … 31` | Verteilung von `\|D ∩ m\|` wie in §4.3 vorhergesagt, alle 8 Primzahlen; bei `p ≡ 1 mod 3` decken `p` Linien mit `p − 1` Richtungen `D` | Rechnung, exakt |
| E6 | `e6_a3.py`: A3-Modell der Normkurve (`x₀ = 0`) | kein reines Phantom `p = 7, 11, 13`; jede exakte Schicht ist eine Ebene `p = 7, 11`; zwei Zufallsschichten `δ = 2` bei `p = 11`: `τ = M = 2` (110 bzw. 111 Konfliktkanten, zwei Sterne) | laut CP-SAT (UNSAT); Schichten heuristisch, Auswertung exakt |
| E7 | `e7_phantom_hyperebene.py 7`, `11`: reines Phantom der Normkurve in einer linearen Hyperebene, alle Bahnen unter `t ↦ at + b` | `p = 7`: 13 Bahnen mit `\|K ∩ P(H)\| ≤ 1`, alle UNSAT; `p = 11`: 15 Bahnen, alle UNSAT | laut CP-SAT (UNSAT) |

**Lesart von E3.** Jede gefundene Schicht ist nah (`τ_W = M_W = δ`). Jede liegt bis auf `r ≤ δ` Punkte in einer affinen Hyperebene, bei der Normkurve sogar ganz (`r = 0`). Die Momentidentität (M₄) gilt jeweils für alle `p⁴` Formen, und `Σ_L P_L` liegt im Intervall von (P1). Das ist eine Plausibilitätskontrolle der Sätze, kein Beleg für H₄: Das Zufallsziel bevorzugt keine fernen Schichten, und die Suche nach fernen Schichten (E3w) blieb unentschieden.

**Folge aus E7 und Korollar 8E.** Ein reines 1-Phantom der Normkurve bei `p = 7` oder `11` hat in jeder affinen Hyperebene höchstens `p² − p + 3` Punkte.

---

## 6. Hürde und nächster Teilfall

**Genaue Hürde.** Ein allgemeiner Reduktionssatz „Korang 4 ⇒ Hyperebene“ scheitert an zwei Stellen.
1. **Konzentration** (Hürde 1). Die Korang-3-Konzentration lief über die kleine Menge `Z` sicherer Richtungen. Im Korang 4 ist `Z` die halbe `PG(3,p)`. Die richtige Aussage betrifft exakte Schichten (H₄). Für entartete `K` ist sie falsch.
2. **Vorzeichenschritt** (§2.7): `μ ≥ 0` aus Grad gegen Trägergröße geht bei `|S| ≈ p²` verloren. E₄ umgeht ihn nur unter Konzentration.

Daneben liegt Fall (iii) (`δ ≥ p − 2`) ganz außerhalb aller Polynommethoden. Er enthält nach L1 den Korang-3-Fall.

**Nächster Teilfall (empfohlen).** Die Normkurve, `p ≡ 1 mod 3`, festes `δ`.
- Dort gilt (M₄) bis `p − 2`, und R₄ (b) greift mit `p` vollen Fernlinien, also mit der registrierten Fassung von Nr. 419. Es fehlt allein die stabile Fassung von H₄ für **diese eine** Spaltenmenge.
- Erster Schritt: „exakt ⇒ Hyperebene“ für die Normkurve beweisen. Werkzeug: die Fourier-Nullstellen `Ŵ(u) = 0` auf `⋃ U_L^⊥ ∖ 0`, das ist die duale Sekantenvarietät mit gut der Hälfte der Formen.
  - Für `p = 5, 7` liegt der Befund vor (UNSAT).
  - Im A3-Modell (`x₀ = 0`) ist jede exakte Schicht sogar eine Ebene (E6, `p = 7, 11`).
- Zweiter Schritt: die stabile Fassung bei `δ = 1`. Sie ist nach Korollar 8E gleichwertig zu „kein reines Phantom fern von allen Hyperebenen“.
- Parallel als Versicherung: Gegenlese der Lesart (Eb_β) von Nr. 419 für `β > 1/3`. Sie würde auch `p ≡ 2 mod 3` öffnen.

**Nicht empfohlen.** Satz P, B, KH, AΔ im Korang 4 weiter zu verfeinern; der Mechanismus fehlt (§2.6).

---

## 7. Reproduktion

`scripts/fernziel/lemma_z_korang4/run_all.sh` prüft `SHA256SUMS`, rechnet E1 (Geometrie), E5 (Normkurve) und prüft alle 14 Zeugen mit der Standardbibliothek (`τ` durch Verzweigen, ohne Löser). Laufzeit etwa 2 min auf einem Kern. Die Ausgabe wird mit `referenz.txt` verglichen (ohne Zeiten; SHA-256 `fafb8d08…5c1a`). Mit `--sat` laufen zusätzlich alle CP-SAT-Läufe aus §5 (OR-Tools 9.15, 4 Worker, etwa 1–2 h); neue Zeugen landen dann in einem Temp-Ordner.

## HANDOVER

```
HANDOVER
branch:      claude/upbeat-lovelace-fadxgv (von main @ aa15da4)
commit:      siehe git log (ein Commit: Dokument + Skripte)
target:      Lemma Z, (St*) auf Korang-4-Lifts; Reduktion auf Hyperebene/ebenes Modell
live_record: keiner (Theorie; kein Array, keine Tabellenzelle)
run_log -3:  2026-12-29 STAERKE5-VERMUTUNG-B-P7 | 2026-12-29 GEGENLESE-SCHWERE-KERNE | 2026-12-29 STAERKE5-HALL-BAER-KOPPLUNG
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers 23/23; git diff main -- verifiers/ leer
files:       2 neu (docs/fernziel/LEMMA_Z_KORANG4_OPUS.md, scripts/fernziel/lemma_z_korang4/ mit 9 .py,
             run_all.sh, referenz.txt, SHA256SUMS, 14 Zeugen) / 0 geaendert / geschuetzte Pfade: leer
deviations:  Reduktion nicht allgemein (Abbruchregel): Konzentration (H4) offen, (Eb_beta) fuer beta<1/2 offen;
             E3w (ferne Schichten delta=2) UNKNOWN nach 400 s, abgebrochen; Rechenbudget ca. 2 h Wall
             (4 vCPU), davon E2 ca. 30 min, E3 ca. 45 min, E4 ca. 25 min, E6/E7 ca. 5 min; Repro 2 min.
             OR-Tools per pip installiert (9.15). RUN_LOG/THEOREMS/STATUS/ANSAETZE nicht angefasst (Auftrag).
unverified:  Saetze A4-Uebernahme, L1, RB, (M4), I4, E4, S, R4, 8', 8E, Scheibenformel §4.3: Handbeweis C.
             Lesart von Nr. 419 als (Eb_beta), beta > 1/3: Lesart, nicht gegengelesen.
             Zerfall von G im Korang 4 (§2.7): Skizze. Halbe nicht zerfallende Tori: nicht ausgeschrieben.
             H4 (exakt => Hyperebene, lambda <= p-3): Vermutung, belegt p = 5, 7 (laut CP-SAT UNSAT).
             Alle UNSAT-Aussagen: laut CP-SAT, ohne DRAT-Zertifikat.
repro:       bash scripts/fernziel/lemma_z_korang4/run_all.sh  -> "OK: Ausgabe gleich referenz.txt"
             referenz.txt SHA-256 fafb8d081606a12582f48bb4f6ede031f30c4ccba366c248eae3114e3dec5c1a
decision_question:
  A) Naechster Teilfall Normkurve, p = 1 mod 3: H4 stabil fuer diese Spaltenmenge (Formel: E4 + S + Nr. 419
     mit |D'| = p-1); Vorhersage: tau_W = delta fuer festes delta; Tabellenwert entfaellt (Theorie).
  B) Gegenlese (andere Modellfamilie) von E4, S, 8' und der Lesart (Eb_beta) von Astras Beweis; Vorhersage:
     haelt die Lesart, faellt Huerde 2 fuer die Normkurve bei p = 2 mod 3; Tabellenwert entfaellt.
  C) Korang 4 parken, bis Korang-3-Rest (Nr. 431) steht: nach L1 enthaelt delta = p*delta' den Korang-3-Fall.
```
