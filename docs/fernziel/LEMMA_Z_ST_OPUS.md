Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Schichtaussage (St): Lifts aus Korang 4, Hängestelle, Kompression

24.12.2026 · Claude Code (Anthropic) · Lesestand `main @ a66329b` (nach #736) · Theorie- und Rechenauftrag, keine Gegenlese, kein Lean. Ausgangspunkt: (St) aus Nr. 302; Nr. 287, 299, 305, 307 ([(St)-Packung](R3_TQ_ST_PACKUNG_GEMINI.md) §§2–6, [Kleine Defekte](R3_TQ_KLEINE_DEFEKTE_GEMINI.md)), Nr. 371 (R″), [Übergabe 20.12.](../UEBERGABE_R3R4_2026-12-20.md) §2. (KD) wird nicht behandelt. Prüfer: [`scripts/fernziel/lemma_z_st/`](../../scripts/fernziel/lemma_z_st/).

## Teil 1. Ergebnis und Urteil

**(St) im Fenster ist nicht bewiesen, und ein Gegenbeispiel habe ich nicht gefunden. Die Frage lässt sich aber auf eine kleinere Aussage in festem Rang zurückführen. Es gibt eine Familie von Schichten, die das Fenster `c = δQ/q²` genau trifft: Lifts `S = Λ⁻¹(W)` einer Menge `W ⊆ F_q⁴`. Für sie ist (St) gleichwertig zu einer Aussage (St₄) über `W` mit `|W| = q² + δ` bei festem ganzem `δ` (Satz L). Lifts mit Korrekturmultiset liegen genau auf der Hängestelle aus Nr. 307 §6.2 (2), und die Clusterung aus Satz 4c ist in ihnen von selbst erfüllt (Satz H). Ein Widerspruch zur Stärke kann deshalb nur aus der Reinheit der Phantome kommen. Reine Phantome in `F_q⁴` gibt es in den geprüften Fällen nicht (SAT: `q = 5`, `δ = 2, 3`, je drei `P`; `q = 7`, `δ = 2, 3, 4`, je ein `P`). Die naheliegende Kompression einer beliebigen Schicht auf `F_q⁴` ist als Beweisweg geschlossen: Ihre gebrochene Fassung ist falsch (Satz F).**

1. **Lift-Reduktion (Satz L).** Seien `v_1, …, v_q ∈ F_q⁴` paarweise unabhängig und erzeugend, `Λ(y) = Σ y_i v_i`, `U_ij = ⟨v_i, v_j⟩`. Dann ist `S = Λ⁻¹(W)` genau dann eine Schicht, wenn `W` jede Nebenklasse jeder Ebene `U_ij` trifft. Es gilt `c = δQ/q²` mit `δ = |W| − q²` und `q^{q−4}M_W ≤ M(S) ≤ q^{q−4}τ_W ≤ 2q^{q−4}M_W`. Damit ist (St) für Lifts gleichwertig zu **(St₄): Für jedes feste `δ ≥ 1` ist `M_W = o(q²)`**, gleichmäßig in der Spaltenwahl. (St₄) ist notwendig für (St) und lebt in einem Raum fester Dimension.
2. **Hängestelle (Satz H).** Hat `W` ein Korrekturmultiset `P` aus `δ` Punkten, so ist `Λ⁻¹(P)` das Korrekturmultiset von `S`. Liegen die Spalten auf der Normkurve und die Punkte von `P` paarweise allgemein, so gilt auf Schichtebene `d₁ = d₂ = 0` und `d₃(x) = Σ_{p′≠p} T(p′ − p)`. Dabei ist `T(u)` die Zahl der Spaltentripel, deren Ebene `u` enthält, im Mittel `(q−1)(q−2)/6`. Die Schwelle `κ²q²c/192` aus Satz 4c ist damit für jedes `δ ≥ 2` von selbst erreicht, und die Master-Ungleichung (Satz 3b) liefert nur `M = O(δq²c)`. Lifts sind also das kleinste Modell der offenen Stelle. Die Clusterung allein ergibt keinen Widerspruch: Lifts mit echten Zentren (`W = T ⊔ P`) sind Schichten mit genau dieser Abstand-3-Dichte, haben aber `M ≤ c`.
3. **Achsenzählung reiner Zentren.** Bei reinen Zentren in `F_q⁴` gilt für jedes Zentrum `|S′₁(p)| ≥ q/2 − 3T_p/(2(q−1))` mit `T_p = Σ_{p′≠p} T(p′−p)`. Eine Struktur ohne Achsenpunkte („alles in `B`“, sie gäbe `M_W ≈ q²/2`) verlangt `3T_p ≥ q(q−1)`. Lemma T: `T(u) ≤ q(q−1)/6`. Bei `δ = 2` ist diese Struktur damit ausgeschlossen. Bei `δ = 3` braucht sie zwei Differenzen mit maximalem `T`; das kommt bei `q = 9` vor. Ab `δ = 4` schließt die Zählung sie nicht aus.
4. **Kompression (Satz K) und ihr Gegenbeispiel (Satz F).** Für **jede** Schicht `S` gilt `M(S) ≤ q^{q−4}ν*(f_S)`. Dabei ist `f_S = q^{−(q−4)}Λ_*(1_S)` und `ν*` ein gebrochenes Matching mit Knoten- und Nebenklassenkapazitäten. Eine gebrochene Fassung von (St₄) würde (St) allgemein beweisen. Sie ist aber falsch: `f = ½(1_L + 1_{L+s}) + δq^{−4}` mit `L = {m₀ = m₁ = 0}` hat `ν* = C(q,2)·δ` für `δ ≤ 1`, also das Maximum. Ein Beweis von (St) muss daher die Ganzzahligkeit innerhalb der Fasern benutzen. Der Weg ist geschlossen (neue Zeile `TQ-ST-KOMPRESSION` in `ANSAETZE.md`).
5. **Komponenten großen Radius (Frage 1).** Satz 2b lässt sich nicht auf große Radien ausdehnen: Translate eines linearen OA ergeben Komponenten mit `c_ℓ = 0` und `|A_ℓ| + |R_ℓ| = 2Q`. Das Maß für eine Verletzung ist daher `M` und nicht `|A| + |R|`. In Lifts ist der Konfliktgraph von `S △ C₀` eine Überlagerung des Graphen auf `W △ T` mit Spannungen in `ker Λ`. Bei kleinen Spannungsgruppen überträgt sich Satz 2b auf `W`. Eine Verletzung von (St) in Lifts braucht Komponenten mit großer Spannungsgruppe (Bemerkung R).
6. **Rechnungen (Frage 3).** Volle Schichten bei `q = 4`: `c = 1` ⇒ `M = 1` (SAT: kein `M ≥ 2`), `c = 2`: Zeuge mit `M = τ = 6`, `M/(q²c) = 0,1875`; ob `M ≥ 7` möglich ist, blieb nach 1500 s SAT offen. In `F_5⁴`, also bei Lifts mit `q = 5`, ist der beste Fund `M_W = 2, 5, 5` bei `δ = 2, 3, 4`, bezogen `M_W/(q²δ) ≤ 0,067`. Die Funde mit `δ = 3, 4` sind nicht löschbar und haben kein Korrekturmultiset. Ihr Lift ist von unabhängiger Seite als Schicht geprüft und hat `M(S) = 5·M_W`. Eine CP-SAT-Suche in `[5]⁵` mit `c = 15`, die vom Lift ausging, fand in 600 s nichts Besseres. Bei kleinem `q` ist das Fenster entartet: Die triviale Schranke `(Q+c)/2` ist von derselben Größe wie `q²c`. Diese Zahlen sind deshalb kein Beleg für großes `q`.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **Satz L** (Lift-Reduktion): Schicht ⟺ `W` trifft alle `U_ij`-Nebenklassen; `c = δQ/q²`; `q^{q−4}M_W ≤ M(S) ≤ q^{q−4}τ_W ≤ 2q^{q−4}M_W`; (St) für Lifts ⟺ (St₄) | C, Handbeweis (elementar); Lift von 3 Zeugen bei `q = 5` unabhängig auf Schichtebene geprüft (`M(S) = q^{q−4}M_W` dort mit Gleichheit) | `v_i` paarweise unabhängig, erzeugend; jede Primzahlpotenz `q` |
| **Satz H** (Hängestelle): Korrekturmultiset hebt sich; `d₁ = d₂ = 0`, `d₃ = Σ T(p′−p)`; Satz-4c-Schwelle von selbst erreicht | C, Handbeweis; `T(u)` gerechnet (alle `u` für `q ≤ 9`, Stichprobe 3000 für `q = 11, 13`); Abstand-3-Zählung an 5 Stichproben bei `q = 5` explizit nachgezählt | Normkurve; `P` paarweise allgemein |
| Achsenzählung: `|S′₁(p)| ≥ q/2 − 3T_p/(2(q−1))`; „alles in `B`“ braucht `3T_p ≥ q(q−1)` | C, Übertragung von Nr. 307 (2), (4) auf gehobene Zentren | reine, einfache Zentren in allgemeiner Lage |
| Lemma T: `T(u) ≤ q(q−1)/6`; bei `δ = 2` keine reine Struktur ohne Achsenpunkte | C, Handbeweis; Gleichheit bei `q = 9` gerechnet | Normkurve |
| **Satz K** (Kompression): `M(S) ≤ q^{q−4}ν*(f_S)` für jede Schicht | C, Handbeweis | jede Schicht, jedes `Λ` wie oben |
| **Satz F**: gebrochene (St₄) falsch, `ν* = C(q,2)δ` für `δ ≤ 1` | C, Handbeweis; Beispiel exakt (Brüche) nachgerechnet bei `q = 5, 7` | Normkurve, jedes `q` |
| Bemerkung R (Spannungsgraph; Satz 2b gilt für `W`-Komponenten mit kleiner Spannungsgruppe) | C, Skizze | Lifts |
| `q = 4`, `c = 1`: keine Schicht mit `M ≥ 2` | laut SAT (CaDiCaL, UNSAT, 276 s) | `[4]⁴` |
| `q = 4`, `c = 2`: Schicht mit `M = τ = 6` | Zeuge, ohne Löser geprüft | `[4]⁴` |
| `q = 5`, reine `W`-Phantome mit `δ = 2, 3` (je 3 zufällige allgemeine `P`): keine | laut SAT (UNSAT) | `F_5⁴`, Normkurve |
| `q = 5`: beste Funde `M_W = 1, 2, 5, 5` (`δ = 1 … 4`); `δ = 3, 4` ohne Korrekturmultiset | Zeugen ohne Löser geprüft; Optimalität nicht gezeigt (CP-SAT-Schranke 13–14) | `F_5⁴`, Normkurve |
| `q = 7`, reine `W`-Phantome mit `δ = 2, 3, 4` (je ein `P` in allgemeiner Lage): keine | laut SAT (UNSAT, 2045 s, 2162 s, 1146 s) | `F_7⁴`, Normkurve |
| `q = 4`, `c = 2`: Schicht mit `M ≥ 7`? | offen (SAT nach 1500 s abgebrochen) | `[4]⁴` |
| (St), (St₄) | offen | — |

## 1. Notation

`q` Primzahlpotenz, `Q = q^{q−2}`. Eine **Schicht** ist ein `S ⊆ [q]^q` ohne Duplikate mit `|S| = Q + c`, bei dem jede Projektion `π_I` (Weglassen des Spaltenpaares `I`) surjektiv ist. `G(S)` verbindet zwei Zeilen im Abstand `≤ 2`. `M`, `τ` sind Matching- und Knotenüberdeckungszahl. (St) wird wie in Nr. 307 §1 gelesen: Für feste `μ, K, κ > 0` und große `q` gilt `M(S) < κq²c` für jede Schicht mit `μQ/q² ≤ c ≤ KQ/q²`.

**Lift-Daten.** `v_1, …, v_q ∈ F_q⁴` paarweise linear unabhängig und erzeugend; `Λ: F_q^q → F_q⁴`, `Λ(y) = Σ_i y_i v_i`; `C₄ = ker Λ` hat `q^{q−4}` Wörter; `U_ij = ⟨v_i, v_j⟩` (Dimension 2). Standardwahl ist die **Normkurve** `v_t = (1, t, t², t³)`, `t ∈ F_q`. Dann sind je vier `v` unabhängig, und `C₄` ist ein `[q, q−4, 5]`-MDS-Code.

Eine **`W`-Schicht** ist ein `W ⊆ F_q⁴`, das jede Nebenklasse jeder Ebene `U_ij` trifft; `δ = |W| − q²`. `G_W` verbindet `w ≠ w′` mit `w′ − w ∈ ⋃ U_ij`. Eine **Transversale** ist eine `W`-Schicht mit `δ = 0`. Ein **Korrekturmultiset** von `W` ist ein Multiset `P ⊆ F_q⁴` mit `|W ∩ K| = 1 + |P ∩ K|` für jede Nebenklasse `K` jeder Ebene `U_ij`. `P` heißt **rein**, wenn `P ∩ W = ∅`.

## 2. Satz L: Lifts aus Korang 4

**Satz L.** Sei `W ⊆ F_q⁴` und `S = Λ⁻¹(W)`.
- (a) `S` ist genau dann eine Schicht, wenn `W` eine `W`-Schicht ist. Dann ist `|S| = q^{q−4}|W|`, jede Ebene hat denselben Überschuss `δ = |W| − q²`, und `c = δ·Q/q²`.
- (b) `q^{q−4}·M_W ≤ M(S) ≤ τ(S) ≤ q^{q−4}·τ_W ≤ 2q^{q−4}·M_W`.
- (c) Gilt (St) mit `(μ, K, κ)`, so gilt `M_W < κq²δ` für jede `W`-Schicht mit `μ ≤ δ ≤ K`. Umgekehrt: Gilt `M_W < κq²δ` für alle solchen `W`, so gilt (St) für alle Lifts mit `2κ`. Da `δ` ganz ist, heißt (St) für Lifts: **(St₄) Für jedes feste `δ ≥ 1` ist `max M_W = o(q²)`, das Maximum über alle Spaltenwahlen und alle `W`-Schichten mit Überschuss `δ`.**

*Beweis.* (a) Die `π_I`-Faser von `y` mit `I = {i, j}` ist `y + ⟨e_i, e_j⟩`. `Λ` bildet sie bijektiv auf `Λ(y) + U_ij` ab, weil `v_i, v_j` unabhängig sind. Also ist `|S ∩ Faser| = |W ∩ (Λ(y) + U_ij)|`. Da `Λ` surjektiv ist, durchläuft `Λ(y) + U_ij` alle Nebenklassen. Daraus folgen die Surjektivität und die Größe, denn jede Faser von `Λ` hat `q^{q−4}` Wörter. Für jede Richtung ist die Summe von `|W ∩ K| − 1` über die `q²` Nebenklassen gleich `|W| − q²`.
(b) Untere Schranke: Ist `w′ − w = a v_i + b v_j`, so ist `x ↦ x + a e_i + b e_j` eine Bijektion `Λ⁻¹(w) → Λ⁻¹(w′)` mit Abstand `≤ 2`. Disjunkte Kanten von `G_W` heben sich zu disjunkten perfekten Matchings. Obere Schranke: Für `x ≠ y` in `S` mit Abstand `≤ 2` ist `x − y = a e_i + b e_j ≠ 0`, also `Λ(x) − Λ(y) = a v_i + b v_j ≠ 0` und in `U_ij`. Jede Konfliktkante von `S` liegt damit über einer Kante von `G_W`, und das Urbild einer Knotenüberdeckung von `G_W` überdeckt `G(S)`. Schließlich gilt `τ ≤ 2M` in jedem Graphen.
(c) Folgt aus (a), (b) und `κq²c = κq²δ·q^{q−4}`. ∎

*Einordnung.* Lifts erreichen die feinste Körnung des Fensters: `c ≍ Q/q²` heißt `δ ≍ 1`. Die Lifts mit Korang 4 aus Nr. 307 §6.1 (4) sind genau diese Familie. Dort wurde nur `δ = 1` entschieden (`M(S) ≤ (q−1)c`, über die Korrekturpunkte und Satz 4 (2)) und ein Einzelfall `δ = 2` bei `q = 5` gerechnet. (St₄) ist eine Aussage über `q` Punkte in `PG(3, q)` und Mengen von `q² + δ` Punkten in `F_q⁴`.

**Hankel-Form.** Bei der Normkurve sind die Koordinaten von `m = Λ(y)` die Momente `m_k = Σ_t t^k y_t`, `k = 0, …, 3`. `m − m′ ∈ U_st` heißt: `m − m′` ist der Momentvektor eines Maßes auf `{s, t}`. `W` ist genau dann eine `W`-Schicht, wenn für jedes zerfallende quadratische Polynom `X² − eX + p` mit verschiedenen Nullstellen in `F_q` die Abbildung `m ↦ (m₂ − e m₁ + p m₀, m₃ − e m₂ + p m₁)` von `W` auf `F_q²` surjektiv ist. Die lineare Transversale `L = {m₀ = m₁ = 0}` ist das Bild des Reed–Solomon-Codes `{Σ y_t = Σ t y_t = 0} ⊇ C₄`.

## 3. Satz H: Lifts sitzen auf der Hängestelle von Nr. 307

Sei `T(u) = #{{i, j, k} : u ∈ ⟨v_i, v_j, v_k⟩}`. Bei der Normkurve liegt `u` genau dann in der Ebene durch `v_s, v_t, v_r`, wenn `u₃ − e₁u₂ + e₂u₁ − e₃u₀ = 0` gilt (`e_i` elementarsymmetrisch in `s, t, r`). Gemittelt über alle `u ≠ 0` ist `T = C(q,3)(q³−1)/(q⁴−1) = (q−1)(q−2)/6 + O(1/q)`.

**Satz H.** Sei `W` eine `W`-Schicht mit Korrekturmultiset `P`.
- (a) `P_S := Λ⁻¹(P)` (mit Vielfachheiten) ist das Korrekturmultiset von `S` im Sinn von Nr. 307 §4, also `π_I(S) = 1 + π_I(P_S)` für alle `I`. Es ist genau dann rein, wenn `P` rein ist.
- (b) Je drei `v` seien unabhängig (bei der Normkurve sogar je vier). Sind `p ≠ p′` Punkte von `P` mit `p′ − p ∉ ⋃U_ij`, so hat jedes `x ∈ Λ⁻¹(p)` in `Λ⁻¹(p′)` keinen Punkt im Abstand `≤ 2` und genau `T(p′ − p)` Punkte im Abstand 3. Zwei Punkte derselben Faser `Λ⁻¹(p)` haben Abstand `≥ 4` (bei der Normkurve `≥ 5`).
- (c) Sind die Punkte von `P` einfach und paarweise in allgemeiner Lage, so gilt für das gehobene Zentrenmultiset `d₁ = d₂ = 0` und `d₃(x) = Σ_{p′∈P∖{p}} T(p′ − p)` für `x ∈ Λ⁻¹(p)`. Also ist `Ê₃ = q^{q−4} Σ_{p≠p′} T(p′ − p)`, für typische Lagen `≈ (δ−1)·q²c/6`.

*Beweis.* (a) wie Satz L (a): `|S ∩ Faser| = |W ∩ Λ(Faser)| = 1 + |P ∩ Λ(Faser)| = 1 + |P_S ∩ Faser|`. (b) `x′ − x` hat Gewicht `≤ 3`, und `Λ(x′ − x) = p′ − p`. Gewicht `≤ 2` hieße `p′ − p ∈ U_ij`. Bei Gewicht 3 mit Träger `{i, j, k}` liegt `p′ − p` in `⟨v_i, v_j, v_k⟩`. Die Koeffizienten sind dann eindeutig und alle `≠ 0`, sonst läge `p′ − p` in einem `U`. Umgekehrt liefert jedes solche Tripel genau ein `x′`. Zwei Punkte derselben Faser unterscheiden sich um ein Wort von `C₄ ∖ {0}`, und dessen Gewicht ist mindestens 4 (bzw. 5). (c) ist (b) in der Notation von Nr. 307 §4. ∎

**Folgerungen.**
1. Satz 4c verlangt für `M ≥ κq²c` unter anderem `Ê₃ ≥ κ²q²c/192`. In einem Lift mit `δ ≥ 2` reinen Zentren ist das von selbst erfüllt, sobald ein `T(p′ − p) ≥ q²/768` ist. Bei `q = 11, 13` ist das für alle Stichproben der Fall (`min T = 10, 16`), bei `q ≤ 9` liegt das Minimum bei 0. Mit `D_II = 4Ê₃` gibt die Master-Ungleichung (Satz 3b) nur `M ≤ O(δ)·q²c`. **Lifts mit reinen Zentren sind genau die Lage aus Nr. 307 §6.2 (2)**, und zwar in fester Dimension.
2. *Zur Frage, ob sich die Clusterung in einen Widerspruch zur Stärke treiben lässt:* nicht ohne die Reinheit. Für jede Transversale `T` und jedes `P` mit `P ∩ T = ∅` ist `W = T ⊔ P` eine `W`-Schicht mit Korrekturmultiset `P`. Ihr Lift hat genau die Abstandsstatistik aus (c), ist eine Schicht und erfüllt `M ≤ τ ≤ c`. Die Dichte `Ê₃ ≍ q²c` ist also mit der Stärke verträglich. Ein Widerspruch kann nur daraus kommen, dass die Zentren rein sind. In `F_q⁴` heißt das: **(PH₄) Hat eine `W`-Schicht mit festem `δ` und großem `q` ein Korrekturmultiset, so liegt es in `W`.** Aus (PH₄) folgt für Lifts mit Korrekturmultiset `M_W ≤ τ_W ≤ δ`.
3. *Datenlage zu (PH₄):* Bei `q = 5` gibt es für `δ = 2, 3` und je drei zufällige `P` in allgemeiner Lage keine reine `W`-Schicht (SAT). Bei `q = 7` gibt es für `δ = 2, 3, 4` mit je einem `P` ebenfalls keine (SAT, 2045 s, 2162 s, 1146 s). Nicht jede `W`-Schicht hat ein Korrekturmultiset: Die Funde bei `q = 5`, `δ = 3, 4` haben keins (CP-SAT, INFEASIBLE). (PH₄) deckt also nicht alle Lifts ab.

**Achsenzählung.** Sei `p` ein reines einfaches Zentrum, und die übrigen Zentren liegen allgemein. In der Notation von Nr. 307 §4 sei `n_s = |W ∩ (p + ⟨v_s⟩ ∖ {p})|` und `B_st` die Menge der übrigen Punkte von `W ∩ (p + U_st)`. Nr. 307 (2) und (4), angewandt auf ein gehobenes Zentrum, geben `(q−1)|S′₁| + |S′₂| = q(q−1)` und `(q−2)n_s ≥ (q−1) − |S′₁| − T_{p,s}`. Dabei ist `T_{p,s}` die Zahl der Tripel durch `s`, deren Ebene ein anderes Zentrum enthält; die Summe über `s` ist `3T_p`. Summiert man über `s`, folgt `|S′₁| ≥ q/2 − 3T_p/(2(q−1))`. Ohne Achsenpunkte (`S′₁ = ∅`) ist `|B_st| = 2` für alle Paare, und die Scheibenungleichung (3) verlangt `Σ_t |B_st| = 2(q−1) ≤ (q−1) + T_{p,s}` für jedes `s`, zusammen also `3T_p ≥ q(q−1)`. Die zugehörige Struktur hätte um ein einziges Zentrum `C(q,2)` disjunkte Konfliktkanten, also `M_W ≈ q²/2`.

**Lemma T.** Bei der Normkurve ist `T(u) ≤ q(q−1)/6` für jedes `u ∉ ⋃U_ij`. *Beweis.* Zu jedem Paar `{s, t}` gibt es höchstens ein `r` mit `u ∈ ⟨v_s, v_t, v_r⟩`. Die Ebene `⟨u, v_s, v_t⟩` ist 3-dimensional, weil `u ∉ U_st`, und enthält höchstens drei Kurvenpunkte, weil je vier `v` unabhängig sind. Jedes Tripel wird von seinen drei Paaren gezählt. ∎

**Folgerung.** Bei `δ = 2` ist `T_p = T(p′−p) ≤ q(q−1)/6 < q(q−1)/3`. Die Struktur ohne Achsenpunkte ist dann für jedes `q` ausgeschlossen (C), und jedes reine Zentrum hat mindestens `q/4` Achsenpunkte. Bei `δ = 3` braucht sie zwei Zentrumsdifferenzen mit `T = q(q−1)/6`. Dann liegt jedes Spaltenpaar mit `u` in einer Tripel-Ebene, und die Projektion der Kurve aus `u` hat auf jeder Sekante einen dritten Punkt. Das kommt vor: Bei `q = 9` ist `max T = 12 = q(q−1)/6` (Charakteristik 3). Bei `q = 5, 7, 8` und in den Stichproben `q = 11, 13` liegt das Maximum darunter (`2, 5, 7, 15, 22` gegen `3,3; 7; 9,3; 18,3; 26`). Ab `δ = 4` lässt die Zählung die Struktur in allgemeiner Lage zu. Sie entscheidet (St₄) also nicht, sie benennt nur, wo eine Gegenstruktur sitzen müsste.

## 4. Satz K und Satz F: Kompression auf `F_q⁴` (geschlossener Weg)

Für eine beliebige Schicht `S` (nicht notwendig ein Lift) und `Λ` wie in §1 setze `f_S = q^{−(q−4)}·Λ_*(1_S)`, also `f_S(w) = |S ∩ Λ⁻¹(w)|/q^{q−4}`. Für jede Nebenklasse `K` von `U_ij` ist `Λ⁻¹(K)` eine Vereinigung von `q^{q−4}` Fasern von `π_ij`. Daher gilt `f_S(K) = 1 + e_ij(K)` mit `e_ij ≥ 0` und `Σ_K e_ij(K) = δ_S := cq²/Q`. Ein **gebrochenes Matching** von `f` ist ein `m ≥ 0` auf den Tripeln `(w, w′, ij)` mit `w′ − w ∈ U_ij ∖ 0` und zwei Kapazitäten: Die Knotenlast ist höchstens `f(w)`, und das Gewicht der Kanten der Richtung `ij` in `K` ist höchstens `e_ij(K)`. `ν*(f)` ist das größte Gesamtgewicht.

**Satz K.** `M(S) ≤ q^{q−4}·ν*(f_S)` für jede Schicht `S`.

*Beweis.* Ordne jeder Kante `{x, y}` eines größten Matchings von `G(S)` eine Richtung `ij ⊇ Δ(x, y)` zu. Dann liegen `x, y` in derselben `π_ij`-Faser `F`, und `Λ(x) ≠ Λ(y)` liegen in derselben Nebenklasse `Λ(F) + U_ij`. Setze `m(Λx, Λy, ij) += q^{−(q−4)}`. Die Knotenlast ist richtig, weil jede Zeile höchstens einmal vorkommt. Eine Faser mit `n_F ≥ 2` Zeilen trägt höchstens `⌊n_F/2⌋ ≤ n_F − 1` Matchingkanten. Summiert über die `q^{q−4}` Fasern in `Λ⁻¹(K)` ergibt das höchstens `q^{q−4}·e_ij(K)`. ∎

Gälte also „`ν*(f) ≤ κq²δ` für alle gebrochenen `W`-Schichten `f`“, so folgte (St) für **alle** Schichten, nicht nur für Lifts. Das ist falsch:

**Satz F.** Normkurve, `L = {m ∈ F_q⁴ : m₀ = m₁ = 0}`, `s ∉ L`, `0 < δ ≤ 1`, `f = ½(1_L + 1_{L+s}) + δq^{−4}·1`. Dann hat `f` den Überschuss `δ` je Richtung, und `ν*(f) = C(q,2)·δ`, also das Maximum.

*Beweis.* `L ∩ U_st = 0`: Aus `(0, 0, a, b) = αv_s + βv_t` folgt `α + β = 0` und `αs + βt = 0`, also `α = β = 0`. Damit sind `L` und `L + s` Transversalen, und jede Nebenklasse `K` enthält genau einen Punkt `t₁(K) ∈ L` und einen `t₂(K) ∈ L + s`, verschieden voneinander. Es gilt `f(K) = 1 + q²·δq^{−4}`, also `e(K) = δ/q²`. Gib in jeder Nebenklasse jeder Richtung der Kante `(t₁(K), t₂(K))` das Gewicht `δ/q²`. Jeder Punkt von `L` oder `L + s` liegt in genau einer Nebenklasse je Richtung, seine Last ist also `C(q,2)δ/q² = (q−1)δ/(2q) ≤ ½ ≤ f`. Das Gesamtgewicht ist `C(q,2)·q²·δ/q² = C(q,2)δ`, die triviale obere Schranke. Für `δ > 1` gibt dieselbe Wahl mit dem Gewicht `min(δ, 1)/q²` immer noch `ν* ≥ C(q,2)·min(1, δ)`. ∎

Nachgerechnet mit exakten Brüchen bei `q = 5, 7` (`fraktional.py`). Die Kompression verliert genau die Information, dass ein exaktes OA in jeder Faser höchstens ein Wort hat: Die Mischung zweier Transversalen hat keinen Überschuss und darf trotzdem gebrochen paaren, sobald irgendwo Überschuss liegt. **Folgerung:** Ein Beweis von (St), der nur Nebenklassenüberschüsse und Knotenkapazitäten in einem Quotienten fester Dimension benutzt, ist unmöglich. Die Ganzzahligkeit innerhalb der Fasern muss eingehen.

## 5. Bemerkung R: Komponenten großen Radius (Frage 1)

1. *Satz 2b gilt nicht für alle Radien.* Sei `C₀` ein lineares OA (etwa `Λ⁻¹(L)`) und `S = C₀ + y` mit `y ∉ C₀`. Dann ist `S` eine Schicht mit `c = 0`, und `S △ C₀` hat `2Q` Wörter. Wegen `Σ c_ℓ = c = 0` und `c_ℓ ≥ 0` ist jedes `c_ℓ = 0`. Komponenten großen Radius mit `c_ℓ = 0` und `|A_ℓ| + |R_ℓ| > 0` kommen also vor (vgl. Nr. 307 Satz 2 (3)), und `|A| + |R| ≤ C·c_ℓ` scheitert für sie. Diese Komponenten tragen aber kein Matching. Für große Radien ist deshalb `M` das richtige Maß, nicht `|A| + |R|`, und `C₀` sollte das nächstgelegene OA sein, kein fest gewähltes.
2. *Lifts.* Sei `T` eine Transversale und `C₀ = Λ⁻¹(T)`. Dann ist `S △ C₀ = Λ⁻¹(W △ T)`. Der Graph `G_{≤2}` darauf ist eine `q^{q−4}`-fache Überlagerung des Graphen auf `W △ T`: Die Kante `w → w′ = w + a v_i + b v_j` hebt sich zu den Verschiebungen `x ↦ x + a e_i + b e_j`. Geschlossene Wege in einer Komponente `Z_W` haben Spannungen in `C₄`; sie erzeugen eine Gruppe `Γ(Z_W)`. Die Komponenten über `Z_W` haben je `|Γ|·|Z_W|` Wörter. Ist `Γ = 0`, so sind es Kopien von `Z_W`, mit Radius höchstens `2|Z_W|`. Die Verhältnisse `|A_ℓ|/|R_ℓ|` und `c_ℓ/|Z_ℓ|` sind über `Z_W` dieselben wie über `W`. Satz 2b überträgt sich deshalb auf `W`-Komponenten, deren Hebungen Radius `≤ αq` haben, und gibt dort `|Z_W| ≤ C(α)·δ_ℓ`. **Eine Verletzung von (St) in Lifts braucht `W`-Komponenten, deren Spannungsgruppe Wörter hohen Gewichts enthält.** Satz 2b hilft dort nicht. (Skizze, C.)

## 6. Rechnungen

Alle Programme unter [`scripts/fernziel/lemma_z_st/`](../../scripts/fernziel/lemma_z_st/), Python 3 mit OR-Tools 9.15 (CP-SAT), python-sat 1.9 (CaDiCaL 1.5.3) und networkx. Hardware: 4 Kerne, keine Einzelrechnung über 1 h.

**Modelle.** Für die Matchingzahl gibt es eine exakte Kodierung ohne Kantenvariablen. `m_{I,w} = 1` heißt: `w` wird über die Richtung `I` gematcht. Je Faser ist `Σ m` gerade, und je Zeile ist `Σ_I m_{I,w} ≤ x_w`. Das ist richtig, weil je zwei Zeilen einer Faser in Konflikt stehen und jede gerade Teilmenge einer Faser sich perfekt paaren lässt. Dazu kommt `Σ_{Faser} m ≤ 2·(Belegung − 1)`. Für `W ⊆ F_q⁴` gilt dasselbe mit den Nebenklassen der `U_ij`. Jeder Zeuge wird ohne Löser geprüft: Schichteigenschaft durch Zählung, `M` mit networkx (Edmonds), `τ` mit CP-SAT. Bei Lifts wird zusätzlich `S = Λ⁻¹(W)` in `[q]^q` aufgebaut und unabhängig geprüft.

| Lauf | Ziel | Ergebnis | Belegart |
|---|---|---|---|
| `schicht_sat.py 4 1 2` | Schicht `[4]⁴`, `c = 1`, `M ≥ 2`? | UNSAT (276 s): `M = 1` | laut SAT |
| `schicht_sat.py 4 2 6` | `c = 2`, `M ≥ 6`? | SAT, Zeuge `witness/S_q4_c2_M6.txt`: `M = τ = 6`, `M/(q²c) = 0,1875` | Zeuge geprüft |
| `schicht_sat.py 4 2 7` | `c = 2`, `M ≥ 7`? | nach 1500 s ohne Antwort abgebrochen | offen |
| `w_cpsat.py 5 δ` (δ = 1, 2, 3, 4; 40–60 s) | max `M_W` in `F_5⁴` | `M_W = 1, 2, 5, 5`; Schranken 13, 13, 14, 14 (nicht geschlossen) | Zeugen geprüft; Optimum offen |
| `w_analyse.py` an den Zeugen | `τ_W`, Korrekturmultiset | `δ = 2`: `τ = 2`, `P` eindeutig, beide Punkte in `W`; `δ = 3`: `τ = 5`, kein `P`; `δ = 4`: `τ = 5`, kein `P` | CP-SAT (exakt, kleine Modelle) |
| `lift_check.py 5` | Lift als Schicht in `[5]⁵` | `δ = 2`: `c = 10`, `M(S) = 10`; `δ = 3`: `c = 15`, `M(S) = 25`; `δ = 4`: `c = 20`, `M(S) = 25` | unabhängig gerechnet |
| `phantom_sat.py 5 δ s` (δ = 2, 3; s = 1, 2, 3) | reine `W`-Phantome, `P` zufällig allgemein | alle 6 UNSAT (3–8 s) | laut SAT |
| `phantom_sat.py 7 δ 1` (δ = 2, 3, 4) | dasselbe bei `q = 7`, je ein `P` | `δ = 2`: UNSAT (2045 s); `δ = 3`: UNSAT (2162 s); `δ = 4`: UNSAT (1146 s) | laut SAT |
| `schicht_cpsat.py 5 15` mit Lift `δ = 3` als Startwert (600 s) | bessere Schicht in `[5]⁵`, `c = 15`? | keine: gefunden wird der Startwert (`M = 25`), Schranke 150 | Suche erfolglos |
| `trisekanten.py` | `T(u)` | Tabelle unten | gerechnet |
| `fraktional.py 5 7` | Satz F | `ν* = 10` bzw. `21 = C(q,2)`, Last `≤ 3/7` | exakt (Brüche) |

`T(u)` für `u ∉ ⋃U_ij` (Normkurve):

| `q` | min | Mittel | max | `q(q−1)/3` |
|---|---|---|---|---|
| 5 | 0 | 1,4 | 2 | 6,7 |
| 7 | 0 | 3,9 | 5 | 14,0 |
| 8 | 0 | 5,7 | 7 | 18,7 |
| 9 | 0 | 7,9 | 12 | 24,0 |
| 11 | 10 | 13,2 | 15 | 36,7 (Stichprobe) |
| 13 | 16 | 19,8 | 22 | 52,0 (Stichprobe) |

Der Zeuge `δ = 3` bei `q = 5` ist eine Transversale `T` mit 2 entfernten und 5 hinzugefügten Punkten (`max |W ∩ T| = 23`). Er ist ein kleiner nicht löschbarer Defekt wie in Nr. 305 und keine großräumige Struktur.

**Was die Zahlen sagen und was nicht.** Bei `q = 4, 5` ist `q²c` von derselben Größe wie `|S|`, und die triviale Schranke `M ≤ (Q+c)/2` greift. Die gefundenen Verhältnisse `M/(q²c) = 0,1875` (q = 4, c = 2) und `0,067` (Lifts, q = 5) sind darum keine Aussage über das Fenster bei großem `q`. Belastbar sind nur die Ausschlüsse: `c = 1` bei `q = 4` und reine Phantome bei `q = 5` und `q = 7` in den geprüften Fällen.

## 7. Was offen bleibt, und die kleinere Aussage

1. **(St₄)** (Satz L): Für festes `δ` und `q → ∞` ist `M_W = o(q²)` für jede `W`-Schicht in `F_q⁴`, gleichmäßig in der Spaltenwahl. Die Aussage ist notwendig für (St), gleichwertig zu (St) für Lifts, und sie spielt in fester Dimension. Sie ist die kleinste Fassung der offenen Stelle, die ich gefunden habe. Ein Gegenbeispiel zu (St₄) wäre ein Gegenbeispiel zu (St) mit `c = δQ/q²`.
2. **(PH₄)** (Satz H, Folgerung 2): Korrekturmultisets von `W`-Schichten mit festem `δ` sind für große `q` echt. Daraus folgt (St₄) für alle `W` mit Korrekturmultiset. Beleg bisher: SAT bei `q = 5` und `q = 7` (Stichproben von `P`). Offen sind die `W` ohne Korrekturmultiset; bei `q = 5`, `δ ≥ 3` kommen sie vor.
3. **Keine Struktur mit `M_W ≫ δ`.** In allen Funden ist `M_W ≤ δ + 2`. Eine Familie mit `M_W ≥ κq²δ` habe ich weder gefunden noch ausgeschlossen. Wie man eine bauen müsste, sagen Satz H und die Achsenzählung: Mindestens drei reine Zentren in allgemeiner Lage, `W` fast ganz in ihren Kegeln, jeder Punkt in etwa `δ` Kegeln, und die Spannungsgruppen der Komponenten enthalten Wörter hohen Gewichts.

Nicht gemacht: (KD) (laut Auftrag); Lean; Gegenlese. Die Optimalität der CP-SAT-Funde bei `q = 5` ist nicht gezeigt.

## 8. Reproduktion

```bash
cd scripts/fernziel/lemma_z_st
sha256sum -c SHA256SUMS
./run_all.sh   # alle Kontrollen, vergleicht mit output.txt (etwa 6 min, davon q = 4, c = 1 rund 5 min)
```

Die Suchläufe (`w_cpsat.py`, `w_sat.py`, `schicht_cpsat.py`, `schicht_sat.py` mit SAT-Ergebnis oder Abbruch, `phantom_sat.py 7 …`) gehören nicht zur Reproduktion. Ihre Protokolle stehen in `suchlog.txt`, die Zeugen in `witness/`.
