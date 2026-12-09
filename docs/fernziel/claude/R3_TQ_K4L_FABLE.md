> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 16:22
> - Batch: Auftrag claude:msgbatch_016FC4RmGUCWau76FVHSAfYT, abgegeben 09.12.2026, 16:08, fertig 09.12.2026, 16:11
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 173.379 · Ausgabe 9.995 (davon Denken 1.574)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,89 US-$ (Eingabe 173.379 × 4 $/M, Ausgabe inkl. Denken 9.995 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 173.363 Tokens (Ursprung: Eingabe 45.363, Ausgabe 128.000), gemeldet 173.379
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Wachstum von `μ(q)`: Teilfrage 1 gelöst für FA, Teilfrage 2 offen

**Kurzfassung.** Für FA gilt `δ₄ ≥ q` (scharf bei `q = 3`) und asymptotisch sogar `δ₄ = Ω(q^{3/2})`, für primes `q` `Ω(q²)`. FA ist damit trotz des Rekords bei `q = 5` asymptotisch die falsche Lage. Für allgemeines `Λ` habe ich nur eine leichte Verschärfung von K4 (`δ₄ ≥ √(2q) + ½ − o(1)`). Die Ordnung von `μ(q)` bleibt offen; in dieser Klasse ist nicht einmal `μ(q) = O(q)` bewiesen. Die Abbruchregel greift bei Teilfrage 2.

Alles ist von Hand hergeleitet, nichts gerechnet. Bezeichnungen wie im Auftrag; `M = |W| = q² + δ`.

## 1. Teilfrage 1

### 1.1 Satz K4′ (exakte Bilanz) — Status: Beweis

Alle Spaltenpaare seien unabhängig (sonst `δ ≥ q²(q−1)`). Setze:
- `e_i = M − #{von W belegte L_i-Geraden}` und `E₁ = Σ_i e_i`;
- `X_σ = Σ_F m_F(m_F−1)` für jede Sekantenebene `σ`, Summe über ihre Nebenklassen;
- `r_σ` = Zahl der Spaltenpunkte auf `σ`, also `Σ_σ C(r_σ,2) = J`.

Dann gilt

> `Σ_σ C(r_σ,2)·X_σ ≥ q²(q−1) + (q²+q−1)·δ + E₁ + Σ_{x∉W} C(h(x)−1, 2)`,
> insbesondere **`q²(q−1) + (q²+q−1)δ ≤ J·δ(δ+1)`**.

**Beweis.**
1. `|D_i| = q(M − e_i)` exakt. Also `Σ_x h(x) = qnM − qE₁`, und auf `W` ist `h = n`. Daraus `Σ_{x∉W}(h−1) = M(q²+q−1) − q⁴ − qE₁ = q²(q−1) + δ(q²+q−1) − qE₁`.
2. `C(h,2) − (h−1) = C(h−1,2) ≥ 0` (mit `C(−1,2) = 1`). Wie in K4 ist `Σ_{x∉W} C(h,2) = Σ_{i<j} Σ_F (a_F b_F − m_F)`.
3. In `F` sei `a = m − e_{i,F}`, `b = m − e_{j,F}` mit `0 ≤ e ≤ m−1`. Dann `ab = m² − m(e_i+e_j) + e_i e_j ≤ m² − (e_i+e_j)`, weil `e_i e_j ≤ (m−1)(e_i+e_j)`. Summiert über `F` und alle Paare: `Σ(a_F b_F − m_F) ≤ X₂ − (q+1)E₁` mit `X₂ = Σ_{i<j} X_{ij}`.
4. Einsetzen: `X₂ ≥ q²(q−1) + δ(q²+q−1) + E₁ + Σ C(h−1,2)`. Mit `X_{ij} ≤ δ(δ+1)` folgt die Schranke. ∎

**Kontrolle an `W34` (`q = 5`, aus `SPEKTRAL_MESSUNG.md`).** `D₁ = 0`, also `E₁ = 0`. `X₂ = D₂/125 = 474`. Rechte Seite: `100 + 29·9 + (n₀+G)/125 = 100 + 261 + 113 = 474`. Die Identität stimmt exakt.

**Werte** (kleinstes `δ`, das die Ungleichung erfüllt):

| `q` | 3 | 4 | 5 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|
| K4 | 1 | 2 | 2 | 3 | 3 | 3 |
| K4′ | **2** | 2 | **3** | **4** | **4** | **4** |

- Bei `q = 3` ist K4′ scharf (FB1, FD11, FD12 haben `δ₄ = 2`).
- Bei `q = 5` gilt für jedes `Λ` `|W| ≥ 28`; das ist der Wert der HiGHS-Schranke für F0, hier mit Beweis.
- Asymptotisch `δ ≥ √(2q) + ½ − o(1)`, also dieselbe Ordnung wie K4.

### 1.2 Die `L`-Vermutung — Status: aus dem Beweis nicht zu gewinnen; für FA wahr; allgemein offen

- Die richtige Aussage ist K4′ mit den Gewichten `C(r_σ,2)`; ihre Summe ist immer `J`, nicht `L`.
- Ersetzen durch Gewicht 1 geht über die Paarzählung nicht: Schon `m = 2` Punkte in einer Nebenklasse und `r` Richtungen ergeben genau `r(r−1) = C(r,2)·m(m−1)` Schnittpunkte mit `h = 2`.
- Für FA gilt die `L`-Ungleichung, weil sie bei `δ = q` erfüllt ist und Satz FA `δ ≥ q` liefert. Sie ist dort aber viel schwächer als Satz FA⁺.
- Für andere Lagen habe ich weder Beweis noch Gegenbeispiel.

### 1.3 Hyperebenen-Lemma — Status: Beweis

Sei `H` ein 3-dimensionaler Unterraum mit mindestens zwei Spaltenpunkten.
- Jede Nebenklasse `H + x` enthält mindestens `q` Punkte von `W`.
- Decken die Sekanten von `𝒫 ∩ H` die ganze projektive Ebene `P(H)` ab, so ist **`δ₄ ≥ q`**.

**Beweis.** `H + x` besteht aus `q` Nebenklassen eines `U_{ij} ⊂ H`, jede wird getroffen. Hat `W ∩ (H+x)` genau `q` Punkte, so liegt in jeder Nebenklasse jedes `U_{ij} ⊂ H` genau einer. Keine Differenz zweier dieser Punkte liegt dann in einem `U_{ij} ⊂ H`. Bei voller Überdeckung liegt aber jede Differenz in einem solchen `U_{ij}`. Also hat jede der `q` Nebenklassen mindestens `q+1` Punkte. ∎

Für Lagen in allgemeiner Position (höchstens 3 Punkte je Ebene) liefert das Lemma nichts.

### 1.4 Satz FA — Status: Beweis

**Für `q` Punkte auf einer Geraden plus zwei Punkte gilt `δ₄ ≥ q` (`q ≥ 3`).**

**Aufbau.** `V = U₀ ⊕ ⟨e₃, e₄⟩`, die `q` Geradenpunkte in `U₀`, Richtungsmenge `D`, fehlende Richtung `d₀`. Schreibe `w = u + a·e₃ + b·e₄` und `C_{ab} = {u : w ∈ W}`. Bedingung (1) heißt:
- **(O0)** jede Zelle `C_{ab}` ist nicht leer (Ebene `U₀`);
- **(O1)** `A_b = ∪_a C_{ab}` trifft jede affine Gerade in `U₀` mit Richtung in `D` (Ebenen `⟨λ_i, e₃⟩`);
- **(O2)** dasselbe für `B_a = ∪_b C_{ab}` (Ebenen `⟨λ_i, e₄⟩`);
- **(O3)** jedes `u ∈ U₀` liegt in einer Zelle (Ebene `⟨e₃, e₄⟩`).

Es gilt `Σ(|C_{ab}| − 1) = δ`.

**Lemma 1.** Trifft `T ⊂ AG(2,q)` mit `|T| ≤ q` alle Geraden der `q` Richtungen aus `D`, so ist `T` eine `d₀`-Gerade. (Jede `D`-Gerade enthält genau einen Punkt. Also sind je zwei Punkte durch eine `d₀`-Gerade verbunden.)

**Beweis des Satzes.** Angenommen `δ ≤ q−1`.
1. Es gibt höchstens `q−1` Zellen mit mehr als einem Punkt. Also gibt es eine gute Zeile und eine gute Spalte (alle Zellen einelementig).
2. Nach Lemma 1 ist eine gute Zeile `b` eine `d₀`-Gerade `ℓ_b`, und `a ↦ w(a,b)` ist eine Bijektion auf `ℓ_b`. Ebenso `m_a` für gute Spalten. Für gute `a, b` liegt `w(a,b)` in `ℓ_b ∩ m_a`; beide sind parallel, also gleich. Alle guten Zeilen und Spalten haben damit dieselbe Gerade `ℓ*`.
3. Nach (O3) liegen die `q² − q` Punkte außerhalb `ℓ*` in Zellen mit schlechter Zeile und schlechter Spalte. Seien `r, c ≤ q−1` die Anzahlen schlechter Zeilen und Spalten, `ε_b` der Überschuss der Zeile `b` und `o_b = |A_b ∖ ℓ*|`.
4. Für eine schlechte Zeile `b` gibt es zwei Typen:
   - **Typ (i), `ℓ* ⊄ A_b`:** Durch einen fehlenden Punkt `z ∈ ℓ*` gehen `q` `D`-Geraden; jede braucht einen eigenen Punkt außerhalb `ℓ*`. Also `o_b ≥ q` und `ε_b ≥ q − c`. Außerdem `o_b ≤ c + ε_b`.
   - **Typ (ii), `ℓ* ⊂ A_b`:** Gute Spalten liefern nur `q − c` Punkte von `ℓ*`. Also `ε_b ≥ o_b`.
5. Mit `r₁` = Zahl der Zeilen vom Typ (i): `q² − q ≤ Σ o_b ≤ δ + r₁c` und `δ ≥ r₁(q − c)`. Aus `r₁c ≤ (q−1)²` folgt `δ ≥ q−1`.
6. **Gleichheitsfall `δ = q−1`.** Dann `r₁ = r = c = q−1`, `ε_b = 1` und `o_b = q`. Die Mengen `O_b = A_b ∖ ℓ*` zerlegen `U₀ ∖ ℓ*`, und `A_b = O_b ∪ {z_b}` mit `z_b ∈ ℓ*`.
   - Jede `D`-Gerade durch einen Punkt `z ≠ z_b` von `ℓ*` enthält genau einen Punkt von `O_b`. Zwei Punkte von `O_b` liegen also auf einer `d₀`-Geraden oder auf einer Geraden durch `z_b`.
   - Lägen `o, o′` auf einer Geraden `g` durch `z_b`, so müsste jeder dritte Punkt auf `g` liegen (sonst wären `o″o` und `o″o′` dieselbe `d₀`-Gerade). `g ∖ {z_b}` hat aber nur `q−1` Punkte.
   - Also ist `O_b` eine volle `d₀`-Gerade `m_b`, und nach Symmetrie ist `B_a ∖ ℓ*` eine `d₀`-Gerade `m′_a`.
   - Für schlechte `a, b` ist `∅ ≠ C_{ab} ⊂ m_b ∩ m′_a`, also `m_b = m′_a` für alle solchen `a, b`. Das widerspricht der Disjunktheit der `O_b`, da `r ≥ 2`. ∎

**Kontrolle.**
- `q = 3`: Schranke 3, exakter Wert 3. Scharf.
- `q = 4`: `|W| ≥ 20` (bester Wert 22, Dualschranke 19).
- `q = 5`, F0: **`30 ≤ min|W| ≤ 34`** (bisher 26 bewiesen, 28 vom Löser). Ein Rekord unter 4250 mit F0 bräuchte also `|W| ∈ {30, …, 33}`.

### 1.5 Satz FA⁺ — Status: Beweis (stützt sich auf Bruen bzw. Blokhuis)

Sei `κ = β(q) − q`, wobei `β(q)` die kleinste Größe einer Menge ist, die alle Geraden der `q` Richtungen trifft und keine volle `d₀`-Gerade enthält. Dann

> **`δ₄(FA) ≥ q(q−1)·κ / (3κ + 2q)`**, mit `κ ≥ ⌈√q⌉` für alle `q` und `κ ≥ (q+1)/2` für primes `q`.

Also `δ₄(FA) ≳ q^{3/2}/2` allgemein und `≳ q²/7` für primes `q`.

**Schranke für `κ`.** Ist `T` so eine Menge, dann ist `T ∪ {d₀}` (Punkt im Unendlichen) eine Blockiermenge von `PG(2,q)` ohne Gerade. Also:
- `|T| + 1 ≥ q + √q + 1` nach A. Bruen, *Blocking sets in finite projective planes*, SIAM J. Appl. Math. 21 (1971);
- `|T| + 1 ≥ 3(q+1)/2` für primes `q` nach A. Blokhuis, *On the size of a blocking set in PG(2,p)*, Combinatorica 14 (1994).

**Beweis des Satzes.**
1. Zeilen ohne volle `d₀`-Gerade haben Überschuss mindestens `κ`. Es gibt also `ρ ≥ q − δ/κ` „Geradenzeilen“ (mit Gerade `x = ξ_b`) und ebenso `γ ≥ q − δ/κ` Geradenspalten (`x = ξ′_a`).
2. Wähle in jeder Geradenzeile `q` Punkte von `W` auf ihrer Geraden (Menge `S_R`, `|S_R| = ρq`), ebenso `S_C` mit `|S_C| = γq`. Dann `|S_R ∩ S_C| ≥ (ρ+γ)q − M`.
3. Ein Punkt aus `S_R ∩ S_C` in Zelle `(a,b)` erzwingt `ξ_b = ξ′_a`. Eine Menge von Zellen enthält höchstens (Zellenzahl `+ δ`) Punkte. Mit `R(ξ) = #{b : ξ_b = ξ}`, `N(ξ)` analog: `Σ_ξ R(ξ)N(ξ) ≥ (ρ+γ)q − q² − 2δ`.
4. Wegen `Σ_ξ R N ≤ R_max·q` folgt `R_max ≥ q − 2δ/κ − 2δ/q`.
5. Mindestens `q·R_max` Punkte von `W` haben dasselbe `x = ξ*`. Nach (O3) braucht man `q² − q` Punkte mit `x ≠ ξ*`. Also `δ(3 + 2q/κ) ≥ q(q−1)`. ∎

**Kontrolle.** `q = 5`: 3,2. `q = 7`: 6,5. Beide liegen unter Satz FA und sind mit den Prüfwerten verträglich. Ab `q = 11` (Schranke 17) ist FA⁺ stärker.

**Folge.** FA liefert asymptotisch `d ≥ c·q^{q−1/2}`, für primes `q` sogar `d ≥ c·q^q`. Das ist schlechter als die bekannte Ordnung `q^{q−1}`. Der Rekord bei `q = 5` ist ein Effekt kleiner `q`.

**Lagen mit `r = q−1` Punkten auf einer Geraden (FB1) — Status: Skizze.** Gute Zeilen sind noch Geraden, aber in zwei möglichen Richtungen. Dann ist `W` im guten Teil eine Produktmenge `(x(a), y(b); a, b)`. Der dritte freie Punkt zerstört sie exakt. Eine robuste Fassung mit `δ ≥ q − O(√q)` habe ich nicht ausgeschrieben.

## 2. Teilfrage 2 (allgemeines `Λ`) — Abbruchregel

**Bestes Teilergebnis:** `√(2q) + ½ − o(1) ≤ μ(q)` (Beweis, 1.1). Nach oben gibt es nur die Einzelwerte 2, ≤ 6, ≤ 9 für `q = 3, 4, 5`. Kein `α > 1/2` und keine Konstruktion mit `o(q)`.

### 2.1 Wo die untere Schranke hängt

- **Reformulierung (Beweis, aus 1.1).** Mit `μ_{ij}(F) = m_F − 1` (Masse `δ` je Orientierung) gilt `Σ_{i<j} ‖μ_{ij}‖₂² ≥ q²(q−1) + δ(q²−q−4)/2`. Im Mittel also `‖μ_{ij}‖₂² ≥ 2q + δ`.
- **Folge.** Bei verteiltem Überschuss (`m_F ≤ 2`) ist `‖μ‖² = δ`, das ist unmöglich. Für `δ = o(q)` braucht man in der mittleren Orientierung Nebenklassen mit mindestens `2q/δ → ∞` Punkten („Haufen“).
- **Starrheit im Extremfall (Skizze).** Trägt jede Orientierung ihren ganzen Überschuss in einer Nebenklasse `F_{ij}`, so liegen `F_{ij}, F_{ik}, F_{jk}` in einer gemeinsamen Nebenklasse von `⟨λ_i, λ_j, λ_k⟩`. In allgemeiner Lage folgt, dass alle `F_{ij}` durch einen gemeinsamen Punkt gehen.
- **Die Stelle, an der es hängt.** Diese „Stern“-Struktur ist mit allen Zählungen verträglich: `m ≈ √(2q)` Punkte auf jeder Achse `z + L_i`, der Rest von `W` exakt transversal. Das ergäbe `δ ≈ 2√(2q)`. Weder K4′ noch die Fourier-Form (II) schließen sie aus.
- **Was fehlt.** Ein Argument, das Haufen in verschiedenen Orientierungen gegeneinander ausspielt, auch wenn der Überschuss auf mehrere Haufen verteilt ist. Die Methoden aus Abschnitt 1 (Hyperebenen, Blockiermengen) greifen nur bei kollinearen oder komplanaren Punkten.

### 2.2 Wo die Konstruktion hängt

- **Additive `W` (Beweis).** Ist `W` eine Untergruppe und trifft eine Sekantenebene nichttrivial, so fehlen in dieser Orientierung mindestens `q² − q^{3/2}` Nebenklassen. Ebenen und Baer-Kegel `F_{√q}^4` scheiden damit aus.
- **Zylinder (Beweis).** `W = W₃ × F_q` aus einer Lösung vom Korang 3 gibt `δ₄ = q·δ₃ ≥ q`. Unter `q` kommt man so nie. Ob `min δ₃ = O(1)` gilt, ist offen (Werte: 1 bei `q = 3`, 2 bei `q = 4`).
- **Was man bräuchte.** Für den Stern eine Menge `R` mit etwa `q² − √2·q^{3/2}` Punkten, deren Differenzen alle Sekantenebenen meiden. Die Kugelpackungsschranke erlaubt bis `q⁴/(q²+q−1) ≈ q² − q`. Ich kenne kein solches `R` und kein Verbot.
- **Offen ist sogar `μ(q) = O(q)`.** Eine explizite Familie mit `δ₄ ≤ Cq` für alle `q` habe ich nicht. Die bekannte Ordnung `q^{q−1}` ist in dieser Klasse also nicht belegt.

### 2.3 Einschätzung — Status: Vermutung

Ich kann nicht entscheiden, ob `μ(q)` die Ordnung `√q` oder `q` hat. Für eine Suche folgt aus Abschnitt 1: Lagen mit langen Sekanten (FA, vermutlich FB1) meiden; die Kandidaten sind Lagen nahe der allgemeinen Position (FC, FD mit `L = J`).

## 3. Teilfrage 3

Entfällt, weil Teilfrage 2 offen ist.

## Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, allgemeine Bilanz | K4′: `q²(q−1) + (q²+q−1)δ ≤ Jδ(δ+1)`; `δ₄ ≥ 2, 2, 3, 4, 4, 4` für `q = 3, 4, 5, 7, 8, 9` | Beweis; an `W34` exakt kontrolliert | – |
| 1, `L`-Vermutung | richtige Gewichte sind `C(r_σ,2)`; für FA wahr, aber schwach | allgemein offen | Beweis oder Gegenbeispiel |
| 1, Hyperebenen-Lemma | Ebene von ihren Sekanten überdeckt ⇒ `δ₄ ≥ q` | Beweis | – |
| 1, FA | `δ₄ ≥ q` (`q ≥ 3`); F0: `30 ≤ min|W| ≤ 34` | Beweis; scharf bei `q = 3` | exakter Wert bei `q = 4, 5` |
| 1, FA asymptotisch | `δ₄ ≥ q(q−1)κ/(3κ+2q)`: `Ω(q^{3/2})`, prim `Ω(q²)` | Beweis (mit Bruen, Blokhuis) | obere Schranke für FA |
| 1, FB1 | `δ₄ ≥ q − O(√q)` | Skizze | robuste Ausarbeitung |
| 2, untere Schranke | `μ(q) ≥ √(2q) + ½ − o(1)`; Haufen ≥ `2q/δ` erzwungen | Beweis | Ausschluss der Stern-Struktur |
| 2, Konstruktion | additive `W` und Zylinder scheiden aus; nicht einmal `O(q)` belegt | Beweis (Ausschlüsse); Rest offen | Menge `R` mit `q² − O(q^{3/2})` Punkten oder Familie mit `δ₄ ≤ Cq` |
| 3 | nicht bearbeitet | – | setzt 2 voraus |
