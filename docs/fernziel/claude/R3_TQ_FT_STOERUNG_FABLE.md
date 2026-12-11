> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 15:31
> - Batch: Auftrag claude:msgbatch_01CeVkCiF3J8aVUioagQ4YTn, abgegeben 11.12.2026, 15:05, fertig 11.12.2026, 15:13
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 42.033 · Ausgabe 73.131 (davon Denken 65.781)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,63 US-$ (Eingabe 42.033 × 4 $/M, Ausgabe inkl. Denken 73.131 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# FT unter Störung (FT-R): Satz, Reichweite, Grenze

| Teilfrage | Ergebnis | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| 1 Ansatz | Die Warnung aus FT §4 stimmt für die Masse der negativen Defekte (bis `u` Geraden je Richtung mit Defekt `−1`), nicht für ihre Energie: `Σ_ℓ G_ν(ℓ)² ≤ (q−1)δ + u`. Es bricht nur die punktweise Schranke `\|F̂(f)\| ≤ δ` (FT (2), erste Zeile) und damit (5). | C (kurze Handrechnung, Gegenlese offen) | §1 |
| 2 Satz | **FT-R:** `(S₀² + q·S₀(S₀−τ)²/((q−1)τ))^{1/4} ≤ (δ²S₀)^{1/4} + (q·Λ(O))^{1/4}`. Im Fenster, Rang 5/6, `u ≤ CA/q`: `Λ(O) ≥ (1−o(1))·A²/(C₀+C)`. Rang 6: `u ≥ (1−o(1))·C₀^{−1/3}·q^{8/3}`. Für `u = 0` ist es exakt FT+. | C (eigener Beweisvorschlag, Gegenlese offen) | §2 |
| 2 Grenze | Kein Gegenmodell. Ausreißer mit fast maximaler additiver Energie (transversaler affiner Unterraum der Dimension `r−3`) schließt FT-R nicht aus. | Skizze | §3 |
| 3 KV-L | Erfasst: periodisch, Rang 5/6, `P` in linearer Hülle, Ausreißer ohne häufige Differenz. Nicht erfasst: strukturierte Ausreißer, nichtlineares `P`. Bedingung 2 hilft dort nicht, Bedingung 4 gibt nur Konstanten. | Einordnung | §4 |

Die Abbruchregel greift nicht. Alles ist Handrechnung in einem Durchgang, ohne Code, nicht gegengelesen.

## 0. Notation

Wie in H-R:
- `V = F_q v ⊕ H`, `d = r−1`, `A = q^{d−1}`.
- Die `q+1` Spalten außerhalb `H` sind paarweise unabhängig und zu `v + c_i` normiert.
- `W = ⋃_z (zv + U_z)`, `N₀ = |U₀|`, `O = W ∖ H`, `u = |O|`, `δ = |W| − A`.

Dazu:
- `D` ist die Menge der verschiedenen Richtungen `ν = F_q(c_i − c_j)`, `k = |D|`. Zu jedem `ν` ist ein Paar `(i_ν, j_ν)` gewählt, `P_ν` ist seine Paarebene.
- `S₀ = (1−1/q)A + (1−2/q)(δ−u)` und `τ = (q−1)δ + u`.
- `Λ(O) = #{(a,b,c,d) ∈ O⁴ : a+b = c+d}` ist die additive Energie der Ausreißer in `V`.
- `F₀ = 1_{U₀} − 1/q` auf `H`, `X₀(f) = |F̂₀(f)|²` für `f ∈ H*`. Erwartungswerte laufen gleichverteilt über `f ∈ H*`.

## 1. Teilfrage 1: Rolle der Geradenüberschüsse

**Zerlegung.** Die Abbildung `π_ν(zv + x) = (x − z·c_{i_ν}) + ν` von `V` nach `H/ν` ist linear mit Kern `P_ν`. Die Nebenklassen von `P_ν` entsprechen also den `ν`-Geraden `ℓ` in `H`. Der Überschuss einer Nebenklasse zerfällt in

`E_ν(ℓ) = G_ν(ℓ) + O_ν(ℓ)`, mit `G_ν(ℓ) = |U₀ ∩ ℓ| − 1` und `O_ν(ℓ) = #{w ∈ O : π_ν(w) = ℓ}`.

- Es bleibt: `E_ν ≥ 0` und `Σ_ℓ E_ν = δ`.
- Es fällt weg: `E_ν ≤ q−1`. Diese Schranke gilt nur noch für `G_ν ∈ {−1, …, q−1}`.
- Neu: `E_ν` gehört zur Paarebene, nicht zur Richtung. Parallele, nicht kollineare Paare geben verschiedene Ebenen mit demselben `G_ν`, aber verschiedenem `O_ν`. FT-R benutzt je Richtung nur eine Ebene.

**Lemma A (die Energie überlebt).** Sei `μ_ν` die Zahl der `ν`-Geraden, die `U₀` verfehlt. Dann gilt `u − δ ≤ μ_ν ≤ u` und

`Σ_ℓ G_ν(ℓ)² ≤ (q−1)(δ − u + μ_ν) + μ_ν ≤ (q−1)δ + u = τ`.

*Beweis.*
- Jede verfehlte Gerade braucht einen Ausreißer, also `μ_ν ≤ u`.
- `Σ_ℓ G_ν = δ − u` und `G_ν ≥ −1` geben `μ_ν ≥ u − δ`.
- Der positive Teil von `G_ν` hat Summe `δ − u + μ_ν` und Werte `≤ q−1`. Der negative Teil trägt `μ_ν` zur Quadratsumme bei.
- Der Ausdruck wächst in `μ_ν`, also ist er bei `μ_ν = u` am größten. ∎

**Lemma B (fast injektiv).** Für jedes Paar, nicht nur die gewählten, gilt `Σ_ℓ (O(ℓ) − 1)_+ ≤ δ`. Außerdem liegen höchstens `δ` Punkte von `U₀` in Nebenklassen, die einen Ausreißer enthalten. Beides folgt aus `E ≥ O − 1 + |U₀ ∩ ℓ|` auf Geraden mit `O ≥ 1`.

**Stimmt die Warnung?** Ja, für die Masse. `G_ν` hat je Richtung zwischen `u − δ` und `u` Geraden mit Wert `−1`. Bei `u = Θ(A/q)` ist das weit mehr als `δ = O(A/q²)`. Jeder einzelne Defekt ist aber genau `−1`. Seine Energie `μ_ν ≤ u` hat deshalb dieselbe Ordnung wie `(q−1)δ`.

**Wo bricht es?**
- **Es überleben:** FT (2) zweite Zeile mit `τ` statt `(q−1)δ`, dazu (3), (4), (6), (7). Das sind alles Aussagen in `H*`.
- **Es bricht:** FT (2) erste Zeile, `|F̂(f)| ≤ δ`. Für `f ⊥ ν` ist `F̂₀(f) = Ê_ν(f) − Ô_ν(f)`. Die Dreiecksungleichung gibt nur `|F̂₀(f)| ≤ δ + u`.
- **Folge:** In (5) wird `δ²` zu `(δ+u)²`. Das verlangt `τ(δ+u)² ≳ A²`, also `A ≲ q³/(C²(C₀+C))`. In Rang 5 ist das schwächer als H-R, in Rang 6 leer.
- **In `V*` geht es nicht:** Höchstens `binom(q+1,2)·q^{r−2}` Frequenzen annullieren eine Paarebene. Mindestens der Anteil `(q−1)/(2q)` bleibt unkontrolliert. Man muss wie H-R in `H*` bleiben und zu jedem `f` eine Fortsetzung `g_f` wählen.

## 2. Teilfrage 2: Satz FT-R

Für jedes `f ∈ H*` wähle wie in H-R ein Paar mit `f(c_i) = f(c_j) = β_f` und setze `g_f(zv + x) = f(x) − β_f·z`. Sei `y(f) = |Σ_{w∈O} χ(g_f(w))|` und `M₄ = E y⁴`.

**Satz FT-R.** Unter den Voraussetzungen von H-R gilt:

- (a) `S₀ ≤ kτ/q`.
- (b) Ist `S₀ ≥ τ`, so ist `Q := E X₀² ≥ S₀² + q·S₀(S₀−τ)²/((q−1)τ)`.
- (c) `Q^{1/4} ≤ (δ²S₀)^{1/4} + M₄^{1/4}` und `M₄ ≤ q·Λ(O)`.

Zusammen, für `S₀ ≥ τ`:

**`(S₀² + q·S₀(S₀−τ)²/((q−1)τ))^{1/4} ≤ (δ²S₀)^{1/4} + (q·Λ(O))^{1/4}`.**

*Beweis.*

1. **Parseval in `H`:** `E X₀ = N₀(1−1/q)² + (qA−N₀)/q² = S₀`.
2. **Richtungsenergie:** Für `f ⊥ ν` ist `F̂₀(f)` die Transformierte von `G_ν` auf `H/ν`. Mit Lemma A folgt `Σ_{f⊥ν} X₀(f) = A·Σ_ℓ G_ν² ≤ Aτ`, also `E(mX₀) ≤ kτ/q`. Hier ist `m(f)` wie in FT §1.2, mit `m ≥ 1`, `E m = k/q`, `Var m = k(q−1)/q²`.
3. **(a):** `S₀ ≤ E(mX₀)` wegen `m ≥ 1`.
4. **(b):** Cauchy–Schwarz auf die Kovarianz gibt `(k/q)(S₀−τ) ≤ √(Var m · Var X₀)`, also `Var X₀ ≥ k(S₀−τ)²/(q−1)`. Mit (a) ist `k ≥ qS₀/τ`.
5. **Punktweise:** `g_f` verschwindet auf der gewählten Paarebene. Also ist `F̂₀(f) = Ê(f) − 1̂_O(g_f)` mit `|Ê(f)| ≤ Σ E = δ`, und `X₀ ≤ (δ+y)²`. Das gilt auch für `f = 0`.
6. **(c), erster Teil:** `Q ≤ E[X₀(δ+y)²]`. Minkowski und Cauchy–Schwarz geben `√Q ≤ δ√S₀ + (Q·M₄)^{1/4}`. Als quadratische Ungleichung in `Q^{1/4}` gelöst folgt die Behauptung.
7. **(c), zweiter Teil:** `f ↦ g_f` ist injektiv, weil `g_f|_H = f`. Also `Σ_f y(f)⁴ ≤ Σ_{g∈V*} |1̂_O(g)|⁴ = q^r·Λ(O)`, und `q^r/q^d = q`. ∎

**Kontrolle `u = 0`.** Dann ist `M₄ = 0`, (c) lautet `Q ≤ δ²S`, und (b)+(c) ist genau FT+.

**Nebenbefund.** (b) ist eine Aussage über `U₀` allein. Das vierte Moment von `U₀` liegt um den Faktor `≈ S₀/τ` (im Fenster `≈ q/(C₀+C)`) über `S₀²`.

**Asymptotik (Rang 5 und 6).** Sei `δ ≤ C₀A/q²` und `u ≤ CA/q`.
- Dann ist `S₀ ≥ A(1−(1+C)/q)` und `τ ≤ (C₀+C)A/q`, also die linke Seite hoch 4 mindestens `(1−O(1/q))·qA²/(C₀+C)`.
- `ρ := δ²S₀/L ≤ (1+o(1))·C₀²(C₀+C)·A/q⁵`, wobei `L` die linke Seite hoch 4 ist. Das ist `O(q^{−2})` in Rang 5 und `O(q^{−1})` in Rang 6.
- Daraus:

**`Λ(O) ≥ (1 − O(ρ^{1/4}))·A²/(C₀+C)`.**

Bei Rang 7 ist `ρ` konstant; dort endet die Rechnung, wie bei FT.

**Folgerungen.**

- **K1 (Rang 6, Anzahl).** Aus `Λ(O) ≤ u³` folgt: Ist `δ ≤ C₀q²`, so ist `u ≥ (1−o(1))·C₀^{−1/3}·q^{8/3}`.
  - Satz FT in Rang 6 verträgt also beliebig platzierte Ausreißer bis zu dieser Zahl.
  - Die KV-L-Skala ist `q³`. Es fehlt der Faktor `q^{1/3}`.
- **K2 (häufige Differenz).** Aus `Λ(O) ≤ u² + u²·max_{t≠0} |O ∩ (O+t)|` folgt: Es gibt `t ≠ 0` mit `|O ∩ (O+t)| ≥ (1−o(1))·q²/(C²(C₀+C)) − 1`.
  - In Rang 5 ist das ein fester Anteil von `u`.
  - In Rang 6 ist es der Anteil `1/q`.
- **K3 (Rang 5, Energie).** `Λ(O) ≥ (1−o(1))·u³/(C³(C₀+C))`, also fast maximale Energie.

**Vergleich mit H-R.**

- **Rang 6:** H-R schließt nur `C₀ < 1` aus (dort `ℓu ≥ (1−C₀)²A`). FT-R gilt für jedes `C₀`.
- **Rang 5:** H-R verlangt `ℓu ≥ (1−o(1))A`. FT-R verlangt zusätzlich hohe Energie.
  - Beispiel: `2q²` Ausreißer, zufällig über alle Schichten verteilt, passieren H-R. Ihre Energie ist `≈ 2u²`, also schließt FT-R sie aus.
- **Anzahl in Rang 5:** FT-R gibt nur `C³(C₀+C) ≥ 1−o(1)`. H-R (`C ≥ 1`) bleibt dort besser.
- **Einordnung:** H-R ist die `L²`-Fassung derselben punktweisen Ungleichung (`√S₀ ≤ δ + √(E y²)`), FT-R die `L⁴`-Fassung mit der Richtungsenergie als zweitem Eingang.

## 3. Was FT-R nicht ausschließt

**Prüffamilie.** `O = (x₀ + Π) ∖ H` mit einem Unterraum `Π ⊄ H` der Dimension `r−3`. Dann ist `u = (1−1/q)·A/q` und `Λ(O) = (1−O(1/q))·u³`.

- **FT-R:** nicht verletzt, in Rang 5 knapp, in Rang 6 um den Faktor `q`.
- **H-R in Rang 5:** Jede Schicht trägt `u_z = q`. Bis zur zweiten Ordnung ausgerechnet bleibt nur `δ ≥ 1` übrig. Die Schwelle `ℓu ≈ A` von H-R ist genau diese Familie.
- **Das ist kein Gegenmodell zu Z-T oder KV-L.** Ich habe kein passendes `U₀` konstruiert.

**Skizze, nicht voll nachgerechnet.**
- Lemma B erzwingt `Π ∩ P_ij = 0` für alle Paare. Sonst wäre `δ ≥ u(1 − 1/(q−1))`.
- Die Spalten geben dann `q+1` verschiedene Punkte in `P(V/Π) = PG(2,q)` mit höchstens `binom(q+1,2)` Sekanten.
- Mit den ausgewählten Frequenzen statt der Schichten-Dreiecksungleichung ist `E y² ≤ (1/2 + o(1))·A`, also `δ ≥ (1 − 2^{−1/2} − o(1))·√A`.
- Das schließt die Familie in Rang 5 aus. In Rang 6 schließt es sie nur für `C₀ < 0,29` aus.

**Nächster konkreter Test:** Rang 6, transversaler affiner Dreiraum, `C₀ ≥ 0,3`.

**Ungenutzter Hebel (Beweis zwei Zeilen, Folgerungen nicht ausgeführt).** Sei `κ(y)` die Zahl der Paarebenen `P`, für die `y + P` einen Ausreißer enthält, und `K` die Zahl der Paarebenen.
- Nach Lemma B ist `Σ_{y∈U₀} κ(y) ≤ Kδ`. Der Mittelwert von `κ` über `U₀` ist also höchstens `(C₀/2)(1+o(1))`.
- Über ganz `H` ist der Mittelwert mindestens `K(u−δ)/A`, in allgemeiner Lage `≈ Cq/2`.
- `U₀` muss also dort sitzen, wo fast keine Paarebene einen Ausreißer sieht.

## 4. Teilfrage 3: Einordnung KV-L

- **Erfasst:** `T = Λ^{-1}(W)` periodisch vom Rang 5 oder 6, `P ⊆ L = Λ^{-1}(H)` mit `F_q`-linearer lateinischer Hülle `L`. Dann ist `u ≤ 7C₀·A/q`, also `C = 7C₀`.
- **Aussage dort:** KV-L-Konfigurationen brauchen `Λ(O) ≥ (1−o(1))·A²/(8C₀)`. Es gibt also eine Differenz `t ≠ 0` mit `|O ∩ (O+t)| ≥ (1−o(1))·q²/(392·C₀³) − 1`.
- **Rang 6:** erste robuste Aussage für beliebiges `C₀`. Unter `C₀^{−1/3}·q^{8/3}` Ausreißern geht nichts.
- **Nicht erfasst:** strukturierte Ausreißer (§3), nichtlineares `P`, Rang ≥ 7, nichtperiodische `T`.
- **Bedingung 2:** Liegt `P` in einer linearen lateinischen Hülle, ist die Unabhängigkeit automatisch erfüllt. Sie liefert dort nichts.
- **Bedingung 4** enthält Information, die weder H-R noch FT-R benutzt. Die `L`-Nachbarn eines Ausreißers `zv + x` liegen genau über den `q+1` Scherpunkten `x − z·c_i`.
  - Diese Fasern sind frei von `P`. Also ist die Zahl der Scherpunkte höchstens `C₁A`, und `|U₀ ∩ Scherpunkte| + u ≤ C₁A/q`.
  - Beides hat die Ordnung der Erwartung (`(q+1)u ≈ CA` Scherpunkte). Es gibt Konstanten, keinen divergierenden Faktor.

## 5. Tragende Stellen für die Gegenlese

1. Lemma A: `Σ G_ν² ≤ (q−1)(δ−u+μ_ν) + μ_ν` und `μ_ν ≤ u`.
2. Schritt 5: `F̂₀(f) = Ê(f) − 1̂_O(g_f)` mit Vorzeichen von `β_f·z`, auch bei `f = 0`.
3. Schritt 6: die Auflösung von `√Q ≤ δ√S₀ + (Q·M₄)^{1/4}`.
4. Schritt 7: Injektivität von `f ↦ g_f` und der Faktor `q`.
5. Asymptotik: `ρ → 0` genau für `A = o(q⁵)`.
6. §3: die Rechnung zweiter Ordnung für H-R an der Prüffamilie und die Skizze `E y² ≤ A/2`.
