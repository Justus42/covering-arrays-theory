Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Korang 4, Normkurve: Satz H bei Überschuss δ = 2 (Teilsatz und genaue Hürde)

29.12.2026 · Claude Code (Opus) · Lesestand `d997fff` (nach #866) · Auftrag: Satz H ([THEOREMS](../THEOREMS.md) Nr. 435; [Astra, Nachtrag 345](LEMMA_Z_HUERDE1_ASTRA.md); [alle p ≥ 13, Nachtrag 351](LEMMA_Z_HUERDE1_ALLE_P_OPUS.md)) auf Überschuss δ = 2 und dann δ ≪ √p ausdehnen. Bezug: [Gegenlese 347](GEGENLESE_LEMMA_Z_HUERDE1_OPUS.md), Teil 2, Punkt 3; [Nachtrag 338](LEMMA_Z_KORANG4_OPUS.md) §1.1, §2.3, §2.7; [Nachtrag 343](LEMMA_Z_KORANG4_NORMKURVE_OPUS.md) §4.1 (Korollar R₄\*); [Gegenlese Helium](GEGENLESE_NORMKURVE_SICHER_HELIUM.md) (Hürde 2a/2b). Rechnungen: [`scripts/fernziel/lemma_z_korang4_delta2/`](../../scripts/fernziel/lemma_z_korang4_delta2/). `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

---

## 0. Ergebnis zuerst

**Die Abbruchregel greift: δ = 2 ist nicht vollständig gelungen.** Bewiesen ist der folgende Teilsatz. Die Hürde ist genau benannt (Zeilen 6 und 7).

**Satz H₂ (Teil).** Sei `p ≥ 13` prim, `k_a = (1, a, a², a³)`, `W` eine W-Schicht mit Überschuss 2.

1. *(Zerfall)* Es gibt `z₁, z₂ ∈ F_p⁴`, bis auf die Reihenfolge eindeutig, mit `G(T,u) = (T − u(z₁))(T − u(z₂))`. In jedem `E/U_ab` sind die überzähligen Zellen (mit Vielfachheit) genau die Bilder von `z₁` und `z₂`.
2. *(Nicht rein)* Liegt `z₁` oder `z₂` in `W`, so ist `z₁ ≠ z₂`, beide liegen in `W`, und `W ∖ {z₁, z₂}` ist eine sichere affine 2-Fläche. Insbesondere ist `τ_W = 2`.
3. *(Rein)* Umgekehrt folgt aus `τ_W = 2`, dass `z₁, z₂ ∈ W`. Satz H bei δ = 2 ist also gleichwertig damit, dass es kein **reines 2-Phantom** gibt, d. h. keine Schicht mit `z₁, z₂ ∉ W`.

Für reine 2-Phantome sind Lemma T und große Teile von §§5–7 übertragen (Zeilen 4–5). Offen bleiben eine Spalte mit „Defekt“ `ℓ_c ≠ 0` sowie der Fall eines doppelten Korrekturpunkts.

| # | Aussage | Belegart | Geltung |
|---|---|---|---|
| 1 | **Satz Z₂ (Zerfall bei δ = 2)** wie oben, mit rationalen `z_i`. Kern ist Lemma Q: Eine quadratische Form auf `E*`, die auf jeder Ebene `U_ab^⊥` Rang ≤ 1 hat, hat Rang ≤ 1. | Handbeweis C (§2). Lemma Q erschöpfend geprüft bei `p = 7`, Spaltenschritt bei `p = 7, 11, 13`. Bei `p = 5` ist Lemma Q **falsch** (120 Formen vom Rang 3). | `p ≥ 7` prim |
| 2 | **Satz H₂ (Teil)**, Punkte 2 und 3 oben | Handbeweis C (§3) aus Satz Z₂ und Satz H für δ ∈ {0, 1}, also unter Literaturinput Z | `p ≥ 13` prim |
| 3 | **Lemma T₂/T_δ.** Für `μ = 1_W − Σ 1_{z_i}` ist die μ-Masse jeder affinen Hyperebene durch `p` teilbar. Das gilt bei δ = 2 für `p ≥ 17`. Bei `p = 13` gilt es außerhalb zweier Gleichstandslagen. Für allgemeines δ gilt es **unter Zerfall** für `δ ≤ d_max(p)`, also insbesondere für `δ ≤ √p` und jedes `p ≥ 17`. | Handbeweis C (§4). Bilanz exakt für `5 ≤ p ≤ 61`, grobe Schranke für `37 ≤ p < 5000` | wie genannt |
| 4 | **Übertragung von §§5–7 auf reine 2-Phantome** (§5): (6) und Stammform `F` gelten. Auf jedem `H_c` ist `F = L^p + ℓ_c·N_c` mit einem Defekt `ℓ_c` (Lemma K). Die p-adische Lesart lautet `Σ_t t·n_t(u)/p = F(u) + λ(u)`, also `= ℓ_c(u) N_c(u)` auf `H_c` (Lemma Φ). | Handbeweis C. Identität `F = Φ − λ` an signierten Zylindersummen bei `p = 5, 7` an allen Formen geprüft | `p ≥ 17` (für `p = 13` außerhalb der Gleichstandslagen) |
| 5 | **Satz C₂ (bedingter Ausschluss).** Ein reines 2-Phantom mit `z₁ ≠ z₂` hat eine Spalte `c` mit `ℓ_c ≠ 0`. Für jede solche Spalte gilt: Die Spaltenachsen durch `z₁` und `z₂` enthalten zusammen höchstens einen W-Punkt (`τ_c ≤ 1`), und die Schicht ist auf `H_c` varianzextremal. Höchstens `φ_c − 1 − τ_c` Formen weichen vom Profil `1 + e_{t₁} − e_{t₂}` ab. | Handbeweis C (§5.4–§5.8); Zählungen geprüft | `p ≥ 17` |
| 6 | **Hürde A (Vorzeichen, Fall C).** Auszuschließen ist eine Spalte mit `ℓ_c ≠ 0`. Lemma P aus 345 bricht, weil die Projektion längs eines Punkts von `E_ab` nur **einen** der beiden negativen Punkte aufhebt. Das Varianzbudget von §4 verfehlt den Widerspruch um den additiven Rest `2φ_c − 2 − 2τ_c`. Dabei ist `φ_c ≥ 2` und typisch etwa `p/2`. | Handbeweis C | — |
| 7 | **Hürde B (Fall D′, `z₁ = z₂ ∉ W`).** Hier fehlt schon der Zählschluss. Aus `ℓ_c = 0` für alle `c` folgt nur `V ≡ 0`. Danach sind Ebenen mit genau zwei Punkten `±w` erlaubt. | Handbeweis C | — |
| 8 | **Zylindersatz (Aufgabe 3).** Für Satz H₂ (Teil) ist Z nur über Satz H (δ ≤ 1) nötig. Im reinen Fall trägt Z genau bei auslöschender Projektion (`τ_c = 2`, §5.6). Die naheliegende Gewichtsversion mit einem negativen Punkt ist **falsch**, auch mit Graphstruktur in einer Richtung. Gegenbeispiele gibt es bei `p = 3, 5`. Nötig wäre eine Fassung, die die `p − 1` Kegelschnittrichtungen benutzt. | Rechnung exakt (Zeugen geprüft); Analyse §7 | — |
| 9 | **Reine 2-Phantome bei kleinem p (Aufgabe 4).** `p = 7`: Fall D′ im vollen Modell (`F_7⁴`) laut CP-SAT unlösbar. Projiziertes Modell längs einer Spalte (Lemma-T-Ebenenbedingung, `p − 1` Kegelschnittrichtungen) mit `τ_c ≤ 1`: alle 28 Fälle laut CP-SAT unlösbar. `p = 11`: nach 300 s unentschieden, `p = 13` nicht gelaufen. Schichten mit δ = 2 aus sicherer Fläche plus zwei Punkten bei `p = 13, 17, 19` gebaut und geprüft. | laut CP-SAT; Rechnung exakt | wie genannt |
| 10 | **Folgerung aus R₄\*.** Ein reines 2-Phantom ist nicht konzentriert. Für jede affine Hyperebene `Π` gilt `\|W ∖ Π\| ≥ p − 3`, bei `p ≡ 1 mod 3`, `p ≥ 19`. Bei `p ≡ 2 mod 3`, `p ≥ 17` gilt das für alle `Π` mit Fernebene `≠ {x₀ = 0}`. Hürde 2 (`x₀ = 0`) ist bei δ = 2 also genau der Ausschluss reiner 2-Phantome, die bei `x₀ = 0` konzentriert sind. | Handbeweis C aus Nachtrag 343/351 (Gegenlese Helium: „hält“) | wie genannt |
| 11 | **δ ≥ 3.** Lemma T trägt unter Zerfall weit über `√p` hinaus (Zeile 3). Der Zerfall selbst ist für δ ≥ 3 **offen**. Der Rangtrick von §2 benutzt, dass `σ₂` nach Zentrierung auf jeder Ebene `U_ab^⊥` ein negatives Quadrat ist. Dafür gibt es ab δ = 3 kein Gegenstück. | Analyse §8 | — |

**Zentrale neue Schritte.**
- Lemma Q macht aus der lokalen Zerlegung der Überschüsse eine globale. Die einzige lokale Ausnahme ist die duale Kegelschnittform auf einem `H_a`. Sie berührt `U_ab^⊥` in Richtung `k_b′`, auf `H_b` aber in Richtung `k_a′`. Wegen `⟨k_a, k_b, k_a′, k_b′⟩ = E` (Hermite-Interpolation) widerspricht sich das.
- Die Fälle mit einem Korrekturpunkt in `W` reduzieren sich auf Satz H bei δ = 1. Entfernt man diesen Punkt, entsteht eine Schicht mit δ = 1, deren Doppelpunkt außerhalb liegt.
- Im reinen Fall ist die Stammform `F` auf jedem `H_c` bis auf genau einen linearen Defekt `ℓ_c` eine p-te Potenz. Ihre Werte sind die „zweite p-adische Ziffer“ der Hyperebenenprofile. Wenn alle Defekte verschwinden, ist jede Hyperebenen-Vektorsumme null, und eine Doppelzählung in `F_p⁴` schließt Fall C aus.

---

## 1. Modell und Bezeichnungen

Wie in 338 §1.1 und 345 §1. `E = F_p⁴`, `K = {k_a : a ∈ F_p}`, `U_ab = ⟨k_a, k_b⟩`, `H_a = k_a^⊥ ⊂ E*`, `L_a(u) = u(k_a) = f_u(a)`. `W` hat `p² + 2` Punkte, trifft jede Nebenklasse jedes `U_ab` (B) und ist auf Spaltengeraden einfach (G). Für `u ∈ E*` ist `G(T,u) = T² − σ₁(u)T + σ₂(u)`, wobei `σ_j(u)` die elementarsymmetrischen Funktionen der `p² + 2` Werte `u(w)` sind.

- Eine Form `u ∈ H_c` heißt **frei**, wenn `f_u` außer `c` keine Nullstelle in `F_p` hat. Projektiv sind das `3 + p(p−1)/2` Stück (345 (5)). `N_c(u) = ∏_{i≠c} f_u(i)` ist auf `H_c` genau bei freien Formen ungleich null. `𝒩 = ∏_{i∈F_p} L_i` und `𝒩_c = 𝒩/L_c`, beide als Formen auf `E*`.
- Eine Form heißt **wurzelfrei**, wenn `f_u` keine Nullstelle in `F_p` hat. Projektiv gibt es `(p³−p)/3 + (p²−p)/2 + 1` davon (§9, (b)).
- `n_t(u)` ist die μ-Masse von `{u = t}`. `ν_t = n_t/p`, sobald Lemma T gilt. Die **Kosten** von `[u]` sind `Σ_t (ν_t − 1)²`.
- Projektion längs `k_c`: `π_c: E → E/k_c ≅ F_p³`, `Y = π_c(W)` (injektiv nach (G)), `y_i = π_c(z_i)`, `m_c = 1_Y − 1_{y₁} − 1_{y₂}`. Ferner `τ_c = #{i : W ∩ (z_i + ⟨k_c⟩) ≠ ∅} = #{i : y_i ∈ Y}`, bei `y₁ = y₂` gezählt als 0 oder 1.

## 2. Satz Z₂: der Zerfall bei δ = 2

**Lokal.** Für `u ∈ U_ab^⊥ ∖ 0` gilt `R(T,u) = ∏_W (T − u(w)) = (T^{p²} − T^p)·G(T,u)` (338 §2.3, Beweis von (M₄); hier mit δ = 2 < p² − p). Andererseits ist `R = ∏_{x∈E/U_ab} (T − ū(x))^{1+e_x}`, wobei `e` den Überschuss mit `Σe = 2` bezeichnet, und `∏_x (T − ū(x)) = T^{p²} − T^p`. Also

```
G(T,u) = (T − ū(x₁))(T − ū(x₂))   für u ∈ U_ab^⊥,   {x₁, x₂} = Überschuss in E/U_ab.     (2.1)
```

**Zentrierung.** Verschiebung um `c` ändert `Σ_W w` um `(p²+2)c = 2c`. Nach Verschiebung ist `Σ_W w = 0`, also `σ₁ ≡ 0`. Mit (2.1) folgt `x₁ + x₂ = 0` in jedem `E/U_ab`. Für `Q := −σ₂` (quadratische Form auf `E*`) gilt daher

```
Q|_{U_ab^⊥} = (ū(x_ab))²,   x_ab := x₁ ∈ E/U_ab.                                       (2.2)
```

**Lemma Q.** Sei `p ≥ 7`. Hat eine quadratische Form `Q` auf `E*` auf jeder Ebene `U_ab^⊥` Rang ≤ 1, so hat sie Rang ≤ 1.

*Beweis.* *Schritt 1 (je Spalte).* `q_a := Q|_{H_a}` ist eine ternäre Form auf `H_a = (E/k_a)*`. Die Geraden `ℓ_b = U_ab^⊥` (`b ≠ a`) von `P(H_a)` entsprechen den Punkten `c_b = [k_b mod k_a]`. Diese liegen auf dem Kegelschnitt `C_a`, der Projektion der Normkurve aus `k_a` (`(k_t − k_a)/(t − a) = (0, 1, t + a, t² + at + a²)`). Keine drei der `c_b` sind kollinear.
- Rang `q_a = 2`: Über `F̄_p` ist `q_a = l₁l₂` mit unabhängigen `l_i`. Die Einschränkung auf `c_b^⊥` hat genau dann Rang ≤ 1, wenn `c_b ∈ ⟨l₁, l₂⟩`. Dann lägen `p − 1 ≥ 3` Punkte `c_b` auf einer Geraden. Widerspruch.
- Rang `q_a = 3`: `ℓ_b` berührt den Kegelschnitt `{q_a = 0}`, also liegt `c_b` auf dessen dualem Kegelschnitt. Bei `p − 1 ≥ 5` Punkten ist dieser `C_a`. Der Berührpunkt von `ℓ_b` entspricht der Tangente von `C_a` in `c_b`. Gehoben ist das `⟨k_a, k_b, k_b′⟩` mit `k_b′ = (0, 1, 2b, 3b²)`. Also ist `q_a|_{ℓ_b} = λ (u(k_b′))²` mit `λ ≠ 0`, und modulo `U_ab` gilt `x_ab ∝ k_b′ ≠ 0`.
- Hätten `q_a` und `q_b` beide Rang 3, so wäre `Q|_{U_ab^⊥} ≠ 0` zugleich proportional zu `(u(k_b′))²` und zu `(u(k_a′))²`. Aber `k_a′, k_b′` sind modulo `U_ab` unabhängig, denn `f ↦ (f(a), f′(a), f(b), f′(b))` ist auf Kubiken bijektiv. Höchstens eine Spalte hat also Rang 3.

*Schritt 2 (global).* Mindestens `p − 1 ≥ 4` Spalten haben `rank q_b ≤ 1`. Einschränkung auf eine Hyperebene senkt den Rang höchstens um 2, also ist `rank Q ≤ 3`.
- Bei Rang 3 mit Radikal `r₀`: Aus `r₀ ∉ H_b` folgt `rank q_b = 3`. Also liegt `r₀` in vier `H_b`, deren Schnitt 0 ist.
- Bei Rang 2 ist `Q = l₁l₂`, und `rank q_b ≤ 1` heißt `k_b ∈ ⟨l₁, l₂⟩`. Drei Spalten in einem Zweiraum sind unmöglich. ∎

**Satz Z₂.** Für `p ≥ 7` gibt es `z₁, z₂ ∈ E` mit `G(T,u) = (T − u(z₁))(T − u(z₂))`. In jedem `E/U_ab` ist der Überschuss `{z̄₁, z̄₂}` (als Multimenge).

*Beweis.* Nach (2.2) und Lemma Q ist `Q = λy²` mit rationalem `y` (eine rationale Form vom Rang 1). Ist `Q ≠ 0`, so wähle `ab` mit `y ∉ U_ab`. Dann ist `λ(ū(y))² = (ū(x_ab))²` mit `ū(y) ≠ 0`, also `λ = κ²` ein Quadrat. Damit ist `G = T² − u(κy)² = (T − u(κy))(T + u(κy))`. Ist `Q = 0`, so ist `G = T²`. Zurückverschoben ergibt das `z_{1,2}`. Auf `U_ab^⊥` sind beide Zerlegungen von `G` in in `T` normierte Linearfaktoren gleich. Weil der Polynomring faktoriell ist, folgt `{x₁, x₂} = {z̄₁, z̄₂}`. ∎

**Folge.** Für `μ := 1_W − 1_{z₁} − 1_{z₂}` ist das Bild in **jedem** `E/U_ab` konstant 1. Das ist die Voraussetzung, die 347 Teil 2 Punkt 3 für Lemma T benennt.

**Rechnung** (`zerfall.py`).
- (a) Bei `p = 7, 11, 13` wurden alle `p⁶` ternären Formen auf `H_0` geprüft. Rang ≤ 1 auf allen `p − 1` Geraden haben genau `p³ + p − 1` Formen. Rang 2 kommt nicht vor. Die `p − 1` Formen vom Rang 3 sind Vielfache einer Form. Ihre Berührrichtung auf `H_0 ∩ H_b` ist `k_b′`, und `k_0′, k_b′` sind dort unabhängig.
- (b) Lemma Q vollständig: Bei `p = 7` haben genau `2401 = p⁴` Formen die Eigenschaft, alle vom Rang ≤ 1. Bei `p = 5` sind es 745, darunter 120 vom Rang 3. Dort ist Lemma Q falsch, denn durch `p − 1 = 4` Punkte gehen viele Kegelschnitte.

## 3. Satz H₂ (Teil): Reduktion auf reine Phantome

Sei `p ≥ 13`, und seien `z₁, z₂` wie in Satz Z₂.

- **(A) `z₁ ≠ z₂`, beide in `W`.** Das Bild von `W′ = W ∖ {z₁, z₂}` in jedem `E/U_ab` ist `1 + 1_{z̄₁} + 1_{z̄₂} − 1_{z̄₁} − 1_{z̄₂} = 1`. Also ist `W′` exakt ((G) erbt sich), und nach Satz H (δ = 0) ist `W′ = x + V` eine sichere 2-Fläche. Es folgt `τ_W ≤ 2 = δ ≤ τ_W`.
- **(B) Genau ein `z_i ∈ W`, etwa `z₁ ∈ W ∌ z₂`, `z₁ ≠ z₂`.** `W″ = W ∖ {z₁}` hat `p² + 1` Punkte, erfüllt (G), und sein Bild ist `1 + 1_{z̄₂} ≥ 1`. Also ist `W″` eine Schicht mit δ = 1, deren Doppelzelle in jedem `E/U_ab` das Bild von `z₂` ist. Nach 345 §1 ist diese Zelle das Bild von `P = Σ_{W″} w`. Wegen `⋂ U_ab = 0` folgt `P = z₂`. Satz H (δ = 1) verlangt `P ∈ W″`. Widerspruch.
- **(D) `z₁ = z₂ = z ∈ W`.** `W″ = W ∖ {z}` hat das Bild `1 + 2·1_{z̄} − 1_{z̄} = 1 + 1_{z̄}`. Wie in (B) folgt `P = z ∉ W″`. Widerspruch.
- **(C) `z₁ ≠ z₂`, beide `∉ W`** und **(D′) `z₁ = z₂ ∉ W`:** die *reinen 2-Phantome*.

*Umkehrung (Punkt 3).* Sei `τ_W = 2` und `W ∖ {a, b}` konfliktfrei. Dann trifft `W ∖ {a, b}` jede der `p²` Nebenklassen höchstens einmal, also genau einmal. Der Überschuss ist dann `{ā, b̄}`. Also gilt `G = (T − u(a))(T − u(b))` auf allen `U_ab^⊥`. Die Differenz der Koeffizienten ist eine lineare bzw. quadratische Form, die auf allen `H_a ∩ H_b` verschwindet, und damit null (Grad < p). Also ist `{z₁, z₂} = {a, b} ⊂ W`. ∎

Satz H₂ (Teil) braucht Lemma T bei δ = 2 nicht. Er gilt daher für jedes `p ≥ 13`, auch in den Gleichstandslagen von §4.

**Folgerung (Zeile 10).** Ist `W` bis auf höchstens `p − 4` Punkte in einer affinen Hyperebene, so ist nach Korollar R₄\* (343 §4.1 für `p ≡ 1 mod 3`, `δ ≤ √p/2`, also `p ≥ 19`; 351 §6.2 für `p ≡ 2 mod 3`, `p ≥ 17`, Fernebene `≠ {x₀ = 0}`) `τ_W = 2`. Dann ist `W` nicht rein. Für δ = 2 ist Hürde 2a/2b aus der Gegenlese Helium also genau die Frage nach reinen 2-Phantomen, die bei `x₀ = 0` konzentriert sind.

## 4. Lemma T bei δ = 2 und bei δ ≪ √p

**Lemma T_δ.** Gelte für `W` (Überschuss δ < p − 2) der Zerfall `G = ∏_{i≤δ}(T − u(z_i))` mit rationalen `z_i`, und sei `μ = 1_W − Σ_i 1_{z_i}`. Wenn

```
min_{C≠0} (5)  >  p (p² − p + s),     s := max_a (Σ m_a² − p²),                         (4.1)
```

dann ist die μ-Masse jeder affinen Hyperebene durch `p` teilbar. Dabei ist `m_a` das Bild von μ in `E/k_a`, und (5) ist die Formensumme aus 345 §2.3.

*Beweis.* Astras §2 wörtlich. §2.1 braucht nur „Bild in jedem `E/U_ab` konstant 1“. Das folgt aus dem Zerfall wie in §2, denn die Faktoren auf `U_ab^⊥` sind rational und eindeutig. Ferner braucht §2.1 `M₀ = Σμ = p² ≡ 0`. §2.2 ist die exakte Varianzidentität für signierte Gewichte (347 (a), (b)) mit dem Budget `p(Σm_a² − p)`. §2.3 hängt nur an `p`. ∎

**Budget.** `m_a = 1_{π(W)} − Σ_i 1_{π(z_i)}` mit injektivem `π` auf `W`. Also ist `Σ m_a² ≤ p² + δ + δ²`. Für δ = 2 genauer:

| Lage in Spalte `a` | `Σ m_a² − p²` |
|---|---|
| `y₁ ≠ y₂`, `τ_a` Punkte davon in `Y` | `4 − 2τ_a` |
| `y₁ = y₂ ∉ Y` | 6 |
| `y₁ = y₂ ∈ Y` | 2 |

**Rechnung** (`lemma_t2.py`, Auszug; volle Tabelle `5 ≤ p ≤ 61` in der Referenzausgabe):

| p | min (5) | Budget `s = 2` (δ = 1) | `s = 4` | `s = 6` | `d_max` |
|---:|---:|---:|---:|---:|---:|
| 11 | 1122 | 1232 | 1254 | 1276 | — |
| 13 | 2106 | 2054 | 2080 | **2106** | 1 |
| 17 | 6256 | 4658 | 4692 | 4726 | 9 |
| 19 | 8892 | 6536 | 6574 | 6612 | 10 |
| 31 | 68820 | 28892 | 28954 | 29016 | 35 |
| 61 | 1004304 | 223382 | 223504 | 223626 | 112 |

`d_max(p)` ist das größte δ mit (4.1) bei `s = δ + δ²`.

- **δ = 2, `p ≥ 17`:** Lemma T₂ gilt.
- **δ = 2, `p = 13`:** Bei `s ≤ 4` gilt es. Gleichstand `2106 = 2106` gibt es nur in Spalten mit `Σ m_a² = p² + 6`, also wenn `y₁ = y₂ ∉ Y`. Das sind (i) `z₂ − z₁ ∈ ⟨k_a⟩ ∖ 0` ohne W-Punkt auf der Achse (höchstens eine Spalte) und (ii) Fall D′ mit `τ_a = 0`. In (i) ist `M_{p−1} = C_a 𝒩_a`. Die Varianz über ganz `P(E*)` schließt auch dann nicht: `min_C = 26104` gegen das Budget `29068`. Bei `p = 13` bleibt Lemma T₂ in (i) und (ii) offen.
- **Allgemeines δ unter Zerfall:** (4.1) gilt für `δ ≤ d_max(p)`. Für `37 ≤ p < 5000` gibt die grobe Schranke `(p−1)p(p²−1)/32 > p³ − p² + (δ² + δ)p` mit `δ = ⌊√p⌋` keine Ausnahme. Sie trägt bis etwa `δ ≈ p^{3/2}/√32`, z. B. bei `p = 1009` bis `δ = 5571`. **Lemma T ist also nicht der Engpass für δ ≪ √p. Engpässe sind Zerfall und Vorzeichen.**

## 5. Reine 2-Phantome: was von §§5–7 überträgt

Ab hier sei `p ≥ 17` (bei `p = 13` außerhalb der Gleichstandslagen von §4), `W` ein reines 2-Phantom, Lemma T₂ in Kraft, und `μ = 1_W − 1_{z₁} − 1_{z₂}`. Fall C heißt `z₁ ≠ z₂`, Fall D′ heißt `z₁ = z₂`. `c₀` bezeichnet die (höchstens eine) Spalte mit `z₂ − z₁ ∈ ⟨k_{c₀}⟩ ∖ 0`.

### 5.1 Was wörtlich überträgt

- `V(u) := Σ_w μ(w) w u(w)^{p−1}`. Weil die Momente `M_j` für `j ≤ p − 1` verschwinden, haben alle parallelen Hyperebenen `{u = t}` dieselbe μ-Vektorsumme `−V(u)`. (Polarisation von `M_{j+1} = 0` gibt `Σ μ w u(w)^j = 0` für `j ≤ p − 2`.)
- Für `u ∈ U_ab^⊥` ist `V(u) ∈ U_ab`, da das Bild konstant 1 ist. Bei drei Nullstellen gilt `V(u) = 0`. Das ist (6) aus 345.
- Stammform (345 §7.1): Es gilt `Σ μ(w) w = Σ_W w − z₁ − z₂ = 0` (lineare Koeffizienten von `G`). Damit existiert `F` vom Grad `p` mit `dF(u)[h] = h(V(u))`, und `F|_{U_ab^⊥}` ist eine p-te Potenz.

### 5.2 Lemma K (Klebung mit Defekt)

Für jedes `c` gibt es eine Linearform `L` und einen **Defekt** `ℓ_c ∈ E/k_c` (Linearform auf `H_c`) mit

```
F|_{H_c} = L^p + ℓ_c · N_c|_{H_c}.                                                    (5.1)
```

*Beweis.* Die p-ten Wurzeln auf den `p − 1` Geraden `H_c ∩ H_i` verkleben wie in 345 §7.2 zu `L`, da keine drei dieser Geraden konkurrent sind. `F|_{H_c} − L^p` verschwindet dann auf `p − 1` verschiedenen Geraden und hat Grad `p`. Es bleibt ein Faktor vom Grad 1. ∎

Für `u ∈ H_c` ist daher `V(u) ≡ ∇(ℓ_c N_c)(u) mod k_c`. Die Bedingung (8) aus 345 („`V(u) ∈ ⟨k_c⟩` auf `H_c`“) ist gleichwertig mit `ℓ_c = 0`. Ein Gradient einer Form vom Grad `p − 1`, der an allen Punkten von `P(H_c)` verschwindet, ist null, und `ℓ_c N_c` ist keine p-te Potenz. In 345 kam `ℓ_c = 0` aus zwei Zusatzgeraden nach Lemma P. Genau diese fehlen hier (§6).

### 5.3 Lemma Φ (p-adische Lesart der Stammform)

Setze `Φ(u) := Σ_t t·n_t(u)/p mod p`. Das ist wohldefiniert, weil alle `n_t ≡ 0`. Dann gibt es ein lineares `λ` mit

```
F(u) = Φ(u) − λ(u)   an allen u ∈ E*,      Φ|_{H_c} = ℓ_c · N_c.                         (5.2)
```

*Beweis.* `(ũ·w̃)^p mod p²` hängt nur von `u(w) mod p` ab. Mit `n_t = pν_t` ist `(1/p) Σ_w μ(w)(ũ·w̃)^p ≡ Σ_t ν_t t`. Der Abzug der reinen Potenzen gibt `λ(u) = Σ_i u_i Λ_i` mit `Λ_i = Σ_s s ν_s(e_i*)`. Auf `H_c ∩ H_i` ist das Profil konstant (Bild konstant 1), also `Φ = 0`. Damit verschwindet `L + λ` auf `p − 1` Geraden von `P(H_c)` und ist null. ∎

Setze `F̃ := F + λ^p`. Dann ist `F̃|_{H_c} = ℓ_c N_c` als Polynom, und global gilt `F̃ = Σ_c 𝒩_c M_c` mit `M_c|_{H_c} = ℓ_c`: Die Differenz verschwindet auf allen `H_c` und ist ein Vielfaches von `𝒩`. Geprüft wurde (5.2) an signierten Summen von je vier Zylindern bei `p = 5, 7`, an allen Formen (§9 (d)).

### 5.4 Satz W: verschwindende Vektorsummen schließen Fall C aus

**Satz W.** Im Fall C ist `V ≡ 0` unmöglich.

*Beweis.* Verschiebe `z₁ = 0 ∉ W`. Für eine lineare Hyperebene `H` gilt `|W ∩ H| ≡ 1 + [z₂ ∈ H]` (Lemma T₂) und `Σ_{W∩H} w = [z₂ ∈ H]·z₂` (μ-Summe null). Die `p³` Hyperebenen ohne `z₂` haben daher mindestens `p + 1` Punkte, denn ein einzelner Punkt wäre `0 ∉ W`. Die `p² + p + 1` Hyperebenen durch `z₂` überdecken jeden Punkt außerhalb `⟨z₂⟩` `(p + 1)`-mal. Also

```
(p²+2)(p²+p+1) = Σ_H |W∩H| ≥ p³(p+1) + (p+1)(p²+2),
```

was für `p ≥ 3` falsch ist (Differenz `p³ − 2p²`). ∎

### 5.5 Projizierter Zählschluss

**Lemma Z′.** Im Fall C sei `c ≠ c₀` eine Spalte mit `ℓ_c = 0` und `τ_c ≤ 1`. Dann gibt es einen Widerspruch.

*Beweis.* Verschiebe so, dass ein `y_i ∉ Y` bei 0 liegt, etwa `y₁ = 0`. Für Ebenen `Π` durch 0 in `E/k_c` ist `|Y ∩ Π| ≡ 1 + [y₂ ∈ Π]`. Die Vektorsumme ist `−π_c V(u) + [y₂ ∈ Π] y₂ = [y₂ ∈ Π] y₂` wegen (8). Die `p²` Ebenen ohne `y₂` haben `≥ p + 1` Punkte. Die `p + 1` Ebenen durch `⟨y₂⟩` überdecken `Y`. Das ergibt `(p+1)(p²+2) ≥ p²(p+1) + p² + 2`, falsch für `p ≥ 3`. ∎

### 5.6 Auslöschung: τ_c = 2 ⇒ ℓ_c = 0

Ist `c ≠ c₀` und `τ_c = 2`, so ist `m_c = 1_{Y ∖ {y₁, y₂}}` eine **echte** Menge von `p²` Punkten mit allen Ebenenmassen `≡ 0` (Lemma T₂). Nach Literaturinput Z ist sie ein Zylinder. Für `u` mit drei Nullstellen `c, a, b` gilt `V(u) = 0`, also hat die Ebene `⟨d_a, d_b⟩` die Zylinder-Vektorsumme 0. Man wählt `a, b` so, dass diese Ebene die Achse nicht enthält. Dann ist wie in Lemma P (345 §5) die Summe der Geradenvertreter `≡ 0 mod Achse`, und alle Ebenen haben Vektorsumme 0. Also gilt (8), d. h. `ℓ_c = 0`. ∎

Hier hilft das nicht weiter, denn mit `y₁, y₂ ∈ Y` ist der Zählschluss von §5.5 nicht anwendbar.

### 5.7 Wurzelfreies Budget

Zieht man die Spaltenidentitäten (345 (3)) von der Varianzidentität über ganz `P(E*)` (`Σ_u Σ_t (n_t − p)² = p³(Σμ² − 1)`) ab, so bleibt für die wurzelfreien Formen

```
Σ_{u wurzelfrei} Kosten(u) = p(Σμ² − 1) − Σ_c (Σ m_c² − p)  ≤  p² + 3p.                   (5.3)
```

Formen mit zwei oder mehr Nullstellen haben Kosten 0. Formen mit genau einer Nullstelle `c` liegen in genau einem `P(H_c)`. Im Fall C ist `Σμ² = p² + 4`, im Fall D′ `p² + 6`. In beiden Fällen gibt die Tabelle von §4 die Schranke. Jede Form mit `Φ(u) ≠ 0` kostet mindestens 2, denn `ν_t ≥ 0` sind ganz, nicht konstant, und die Kosten sind gerade.

**Lemma R.** Ist `ℓ_c = 0` für alle `c ≠ c₀`, so ist `V ≡ 0`.

*Beweis.* Dann ist `F̃ = 𝒩_{c₀} M` mit linearem `M`. Auf wurzelfreien `u` ist `𝒩_{c₀}(u) ≠ 0`, also `Φ(u) ≠ 0`, sobald `M(u) ≠ 0`. Bei `M ≠ 0` sind das mindestens `#wurzelfrei − (p² + p + 1) > (p² + 3p)/2` Formen (für `p ≥ 7`; §9 (b), (c)), gegen (5.3). Also ist `F̃ = 0` und `V = ∇F̃ = 0`. ∎

### 5.8 Satz C₂ und Varianzextremalität

**Satz C₂.** Sei `p ≥ 17` und `W` ein reines 2-Phantom mit `z₁ ≠ z₂`. Dann gibt es eine Spalte `c ≠ c₀` mit `ℓ_c ≠ 0`. Für jede solche Spalte gilt:
1. `τ_c ≤ 1` (§5.6).
2. Sei `λ_c = {ℓ_c = 0} ⊂ P(H_c)` und `φ_c` die Zahl der freien Punkte darauf. Dann ist `φ_c = 2 + κ_c`, wobei `κ_c` die Zahl der Formen mit drei Nullstellen auf `λ_c` ist (§9 (a)). Ferner gilt `φ_c ≥ 1 + τ_c`.
3. Alle freien `u ∈ H_c` mit `ℓ_c(u) ≠ 0`, bis auf höchstens `φ_c − 1 − τ_c` Formen, haben das Minimalprofil. Unter den `p` Hyperebenen `{u = t}` hat genau eine die μ-Masse `2p`, eine die Masse 0 (also `|W ∩ {u = t}| ≤ 2`), alle übrigen `p`. Alle übrigen Formen in `P(H_c)`, bis auf dieselben Ausnahmen, haben konstantes Profil.

Insbesondere ist jede Spalte `c ≠ c₀` von genau einer der beiden Arten (`ℓ_c = 0`, `τ_c = 2`) oder (`ℓ_c ≠ 0`, `τ_c ≤ 1`), denn `ℓ_c = 0` mit `τ_c ≤ 1` schließt Lemma Z′ aus. `λ_c` ist keine Spaltengerade, sonst wäre `φ_c = 0`.

*Beweis.* Sonst wäre `ℓ_c = 0` für alle `c ≠ c₀`, nach Lemma R also `V ≡ 0`, gegen Satz W. Punkt 1 ist §5.6 in Kontraposition. Für Punkt 3 kosten die freien Formen mit `ℓ_c(u) ≠ 0` je mindestens 2, das sind `3 + p(p−1)/2 − φ_c` Stück. Die Spaltenidentität gibt `Σ_{P(H_c)} Kosten = Σ m_c² − p = p² − p + 4 − 2τ_c`. Der Rest `2φ_c − 2 − 2τ_c` erlaubt nur so viele Abweichungen um mindestens 2. ∎

**Fall D′.** Lemma K, Lemma Φ und Lemma R gelten wörtlich (Budget aus §4: `Σ m_c² − p² = 6 − 4τ_c`). Es folgt: Ist `ℓ_c = 0` für alle `c`, so ist `V ≡ 0`. Weiter kommt man nicht. Nach Verschiebung `z = 0` haben lineare Hyperebenen `|W ∩ H| ≡ 2` und die Vektorsumme 0. Zwei Punkte `±w` erfüllen das, und die Doppelzählung von §5.4 schließt nicht. Auch `τ_c = 1` löscht nicht aus, da `m_c(y) = 1 − 2 = −1` bleibt.

## 6. Die genaue Hürde

**Wo das Vorzeichen bricht.** In 345 lieferte Lemma P zu jedem Punkt `e` eines Doppelpaars `E_ab` die Aussage „`V(u) ∈ ⟨e⟩` für `u(e) = 0`“. Das ergibt zwei Zusatzgeraden auf `P(H_c)` und damit `ℓ_c = 0`. Lemma P braucht eine Projektion, deren Bild eine **echte** Menge ist. Bei δ = 2 sind zwei negative Gewichte aufzuheben. Längs `e ∈ E_ab` wird eines aufgehoben. Das zweite nur dann, wenn ein W-Punkt auf `z₂ + ⟨e⟩` liegt, d. h. `[e − z₁] ∈ {[f − z₂], [f′ − z₂]}` für das Doppelpaar `{f, f′}` über `z̄₂`. Nichts erzwingt diese Richtungsgleichheit. Bei D′ müssten zwei der drei Punkte von `W ∩ (z + U_ab)` mit `z` kollinear sein. Längs Spalten tritt Auslöschung genau bei `τ_c = 2` ein (§5.6), und dort liefert sie `ℓ_c = 0` ohne Widerspruch.

**Hürde A (Fall C), genau:** Zu zeigen ist `ℓ_c = 0` für eine Spalte `c ≠ c₀` mit `τ_c ≤ 1`. Mit Lemma Z′ wäre der Fall dann erledigt. Gleichwertig ist, Satz C₂ (3) zu widerlegen. Nach Satz C₂ müsste ein Phantom auf `H_c` varianzextremal sein: Fast jede der etwa `p²/2` freien Richtungen hätte eine Hyperebene `{u = t₂}` mit höchstens zwei W-Punkten. In der Projektion längs `k_c` ist das eine Ebene `Π`, die den Graphen `Y` (eine Stelle je `d_b`-Gerade, für alle `p − 1` Kegelschnittrichtungen gleichzeitig) in höchstens zwei Punkten trifft. Die reine Varianzzählung verfehlt den Widerspruch nur um den additiven Rest `2φ_c − 2 − 2τ_c`. Auf den beiden Geraden mit `φ_c = 2` ist er höchstens 2, typisch `≈ p`.

**Hürde B (Fall D′):** Zu zeigen ist die Unmöglichkeit von `V ≡ 0` bei `z₁ = z₂ ∉ W`, oder direkt `ℓ_c = 0` für alle `c`. Das ist der einzige Fall, in dem die Rechnung schneller ist als der Beweis: Im vollen Modell bei `p = 7` ist D′ in 1,6 s unlösbar (§9).

## 7. Reicht der Zylindersatz? (Aufgabe 3)

1. **Teil 2 von Satz H₂ braucht Z nur indirekt**, über Satz H bei δ ∈ {0, 1}.
2. **Im reinen Fall trägt Z genau dort, wo eine Projektion alle negativen Gewichte aufhebt**: Spalten mit `τ_c = 2` (§5.6) oder Richtungsgleichheit in einem `E_ab` (§6). Ohne Auslöschung bräuchte man eine Gewichtsversion.
3. **Die naheliegende Gewichtsversion ist falsch.** „`m = 1_S − 1_{x₀}` (oder `− 1_{x₀} − 1_{x₁}`) auf `F_p³`, Masse `p²`, alle affinen Ebenen `≡ 0 mod p` ⇒ Widerspruch bzw. Zylinder“: Gegenbeispiele bei `p = 3, 5`, sowohl mit einem als auch mit zwei negativen Punkten. Auch die verschärfte Fassung mit Graphstruktur gilt nicht: Jede Gerade in einer festen Richtung hat Masse 1, genau das Bild aus Lemma P mit einem verbliebenen negativen Punkt. Gegenbeispiele bei `p = 3, 5`. Bei `p = 7` blieb die Suche nach 1200 s ohne Ergebnis (UNKNOWN). Die Zeugen liegen in `gewichts_z_zeugen.json` und werden von `gewichts_z.py` geprüft. Aussagen über `p ≥ 7` liefern die Zeugen nicht. Sie zeigen aber, dass eine Gewichtsversion ohne weitere Struktur aus dem Primkörperargument allein nicht folgen kann.
4. **Was die Rechnung nahelegt:** Mit **allen** `p − 1` Kegelschnittrichtungen (Bild konstant 1 längs jeder `d_b`-Geraden, außer `1 + [y_i auf der Geraden]`) und der Ebenenbedingung gibt es bei `p = 7` keine Konfiguration mit `τ_c ≤ 1` (28 Fälle, laut CP-SAT unlösbar; `p = 11, 13` §9). Eine brauchbare „Gewichtsversion“ wäre also ein Satz über projizierte Schichten mit `p − 1` Graphrichtungen auf einem Kegelschnitt. Das ist kein Satz der Zylinderliteratur, sondern im Wesentlichen das Problem selbst, eine Dimension tiefer.

## 8. δ ≪ √p

- **Lemma T_δ** gilt unter Zerfall weit über `√p` hinaus (§4).
- **Zerfall für δ ≥ 3: offen.** Lokal gilt (2.1) für jedes δ: Auf `U_ab^⊥` zerfällt `G` in die Überschusspunkte. Der Beweis von Satz Z₂ benutzt, dass nach Zentrierung `−σ₂` auf jeder Ebene ein **Quadrat** ist, und klassifiziert quadratische Formen mit dieser Eigenschaft (Lemma Q). Ab δ = 3 ist `−σ₂|_{U_ab^⊥} = (x₁² + x₁x₂ + x₂²)` keine Rangbedingung mehr. Der Weg über Flächen `{G = 0} ⊂ P(⟨T⟩ ⊕ H_a)`, deren Schnitte mit den `p − 1` Ebenen `⟨O, ℓ_b⟩` in Geraden zerfallen (338 §2.7, Skizze), muss quadratische Komponenten zulassen. Das zeigt Schritt 1 von Lemma Q: Der Tangentenkegel an den dualen Kegelschnitt erfüllt die lokale Bedingung. Sie fallen erst im globalen Vergleich zweier Spalten weg. Für Komponenten vom Grad `e ≥ 3` bräuchte man eine Schranke für Geraden auf Flächen in Charakteristik `p` (Segre-Typ, mit den bekannten Ausnahmen vom Hermite-Typ). Das ist nicht ausgeführt.
- **Reduktion (§3) für allgemeines δ:** Liegen alle `z_i` in `W` und sind sie verschieden, so ist `W ∖ {z_i}` exakt (Satz H, δ = 0). Liegt ein Teil in `W`, so entsteht durch Entfernen eine Schicht mit kleinerem Überschuss und nur negativen Korrekturpunkten. Die übrigen Korrekturpunkte liegen nicht in der neuen Schicht, und ihr Überschuss ist in jedem `E/U_ab` das Bild der übrigen `z_i`. Der Zerfall vererbt sich also. Satz H bei δ ist damit gleichwertig damit, dass es keine **reinen δ′-Phantome** für `2 ≤ δ′ ≤ δ` gibt (δ′ = 1 schließt Satz H aus). Dieser Schritt braucht den Zerfall nur für `W` selbst.
- **Vorzeichen:** Lemma K, Lemma Φ und Lemma R übertragen sich, Lemma R mit Budget `O(δ²p)` statt `p² + 3p` in (5.3). Das reicht, solange `δ² p ≪ p³`. Die Doppelzählung von Satz W schließt in der Form von §5.4 nur bei δ = 2. Ab δ = 3 fehlen in der führenden Ordnung `(δ − 2)p³` Inzidenzen, und man bräuchte eine feinere Zählung (nicht ausgeführt). Der Engpass bleibt derselbe wie bei δ = 2: Defekte `ℓ_c ≠ 0`.

## 9. Rechnungen (Aufgabe 4)

Alle Rechnungen in [`scripts/fernziel/lemma_z_korang4_delta2/`](../../scripts/fernziel/lemma_z_korang4_delta2/). Die Standardbibliothek-Skripte laufen über `run_all.sh` (Referenzausgabe ohne Zeiten). Die CP-SAT-Suchen (`cpsat/`, braucht `ortools`) laufen nicht in `run_all.sh`. Ihre Logs liegen bei.

| Skript | Inhalt | Ergebnis |
|---|---|---|
| `zerfall.py` | Lemma Q: Spaltenschritt `p = 7, 11, 13`; vollständig `p = 5, 7` | wie §2; bei `p = 5` falsch (120 Formen vom Rang 3) |
| `lemma_t2.py` | Bilanz (5) gegen Budget `5 ≤ p ≤ 61`; grobe Schranke bis 5000; `p = 13` Gleichstand, volle Varianz | §4 |
| `schichten.py` | δ = 2-Schichten „sichere Fläche + 2 Punkte“, `p = 13, 17, 19`, je Flächentyp (`T∞`, imaginäre Sehne, imaginäre bzw. reelle Achse) | (B), (G), Überschuss = Bilder von `q₁, q₂` in allen `C(p,2)` `U_ab`, Momente bis `p − 2`, je `p³ − p²` zulässige Zusatzpunkte |
| `zaehlungen.py` | (a) `φ = 2 + κ` auf allen Nicht-Spaltengeraden von `P(H_0)`, `p = 13, 17, 19`; (b) Zahl wurzelfreier Formen; (c) Ungleichungen §5.4, §5.5, §5.7; (d) Lemma Φ an Zylindersummen `p = 5, 7` | alle bestätigt; `φ`-Verteilung bei `p = 13`: `{2: 2, 6: 60, 7: 102, 8: 7}` |
| `gewichts_z.py` | Gegenbeispiele zur Gewichtsversion von Z, `p = 3, 5` | 6 Zeugen bestätigt |
| `cpsat/phantom2.py` | volles Modell `F_p⁴`, Fälle C und D′ mit vorgegebenen `z₁ = 0, z₂` (Bahnen unter `AGL(1,p)` und Skalaren) | `p = 7`: D′ unlösbar (1,6 s); C: `z₂ = (0,0,1,0)`, `(0,1,0,0)` unlösbar, `(0,0,0,1)` UNKNOWN nach 400 s, übrige 13 Bahnen nicht gelaufen (`cpsat/phantom2_p7.log`) |
| `cpsat/projph.py` | projiziertes Modell längs `k_0` (§7 Punkt 4), `τ ∈ {0, 1}`, alle Bahnen von `y₂` | `p = 7`: 14 + 14 Fälle unlösbar (`cpsat/proj_7.log`); `p = 11`, `τ = 0`: erste Bahn UNKNOWN nach 300 s, Lauf abgebrochen (`cpsat/proj_11.log`); `p = 13` nicht gelaufen |
| `cpsat/wz.py`, `cpsat/wzg.py` | Gewichtsversion von Z | Zeugen `p = 3, 5`; `wzg` bei `p = 7` UNKNOWN nach 1200 s |

Belegart der Standardbibliothek-Rechnungen: C (exakte Rechnung an endlichen Fällen). CP-SAT-Aussagen: „laut CP-SAT“ (kein Zertifikat).

## 10. Reproduktion

```
bash scripts/fernziel/lemma_z_korang4_delta2/run_all.sh
```

Das prüft `SHA256SUMS`, führt `zerfall.py`, `lemma_t2.py`, `schichten.py`, `zaehlungen.py`, `gewichts_z.py` aus und vergleicht mit `reference.txt`. Nur Standardbibliothek, etwa 1 min. CP-SAT-Läufe: `python3 cpsat/projph.py <p> <sek> <tau>`, `python3 cpsat/phantom2.py <p> <sek>`.

## HANDOVER

```
branch: claude/youthful-brown-ccym10
commit: siehe PR (Dokument + scripts/fernziel/lemma_z_korang4_delta2/)
target: Lemma Z, Korang 4, Normkurve, Satz H bei delta = 2
live_record: unveraendert (keine Arrays)
run_log_last3: nicht angefasst (Auftrag)
gate_status: verifiers/ ohne Diff; keine Arrays, Dual-Verifikation nicht einschlaegig
files: 1 Dokument + 1 Skriptordner neu / 0 geaendert / geschuetzte Pfade: leer
result: Satz Z2 (Zerfall, p>=7), Satz H2 Teil (tau_W=2 ausser reinen 2-Phantomen, p>=13),
        Lemma T2 (p>=17), Satz W, Lemma Z', Lemma R, Satz C2 (Defektspalte noetig)
deviations: delta=2 nicht vollstaendig (Abbruchregel); delta<<sqrt p nur Lemma T und
        Reduktion, Zerfall fuer delta>=3 offen; p=13 Lemma T2 in 2 Gleichstandslagen offen;
        CP-SAT Fall C (4D) p=7: 3 von 17 Bahnen, 2 unloesbar, 1 UNKNOWN;
        projiziert p=11 UNKNOWN (300 s), abgebrochen; Budget ca. 4 h Wandzeit
unverified: alle Saetze Handbeweis C ohne Gegenlese; Satz H2 Teil erbt Literaturinput Z
        (zwei unbegutachtete Preprints); CP-SAT-Aussagen ohne Zertifikat;
        Lemma Q Rechnung nur p=5,7 voll, p=11,13 Spaltenschritt
repro: bash scripts/fernziel/lemma_z_korang4_delta2/run_all.sh (SHA256SUMS im Ordner)
decision_question: (1) Hürde A angehen: Ebenen mit <=2 Punkten gegen p-1 Graphrichtungen
        (Satz C2 (3)), Vorhersage offen; (2) Hürde B (D') zuerst, da CP-SAT bei p=7 sofort
        unlösbar; (3) Gegenlese von §§2-3 (Satz Z2, Satz H2 Teil) aus anderer Modellfamilie.
        Tabellenwerte: nicht einschlaegig (keine Arraykonstruktion)
```
