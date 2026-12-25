Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: (St_{1/q}) bei kleinem Überschuss

25.12.2026 · Claude Code (Anthropic) · Lesestand `main @ cb6b561` (nach #761), vor der Abgabe auf `f89c475` (nach #763) nachgezogen · Anlass: [GEGENLESE_259_260_OPUS.md](GEGENLESE_259_260_OPUS.md), Präzisierungen zu A3 und Teil 2, Punkt 2. Bezug: [THEOREMS](../THEOREMS.md) Nr. 287, 302, 305 (Satz 1, Satz 2a, Satz 4, §7.2), 307, 379, 392 (Satz S, Satz N), 393; [LEMMA_Z_ST4_OPUS.md](LEMMA_Z_ST4_OPUS.md). Theorie- und Rechenauftrag, keine Gegenlese, kein Lean. Prüfer: [`scripts/fernziel/lemma_z_st1q_klein/`](../../scripts/fernziel/lemma_z_st1q_klein/).

## 0. Ergebnis und Urteil

**Kurz.** Satz S gilt volldimensional, und zwar schärfer als vermutet: Für jede blockierende Schicht `T ⊆ [q]^q` mit `c_T ≤ q − 3` und jedes exakte `OA(Q; q−2, q, q)` `C₀` gilt `C₀ ⊆ T` oder `|C₀ ∖ T| ≥ ρ₊(q, c_T) > (q−4)(q+1)/2 − c_T` (Satz S′). Das Fehlerglied ist `O(q) + c_T`, nicht `O(c_T q)`. Die Schwelle `c_T ≤ q − 3` ist scharf (Achsenstern). „Geradeneinfach“ wird nicht gebraucht. Damit ist `(St_{1/q})` für `c_T ≤ q − 3` und `q > 7(C−2)` eine Folge von (F_q) „keine fernen geradeneinfachen Schichten mit `c_T ≤ q − 3`“; unter einer Vervollständigungsannahme (V_σ) mit `σ ≥ 2q(q−3)/(7(C−2))` sind beide gleichwertig (Satz N′). (F_q) selbst ist **nicht bewiesen**, ein Kandidat für eine ferne Schicht ist **nicht gefunden**. Neu ist eine Faserreduktion (Satz F): (F_q) für festes `c` folgt aus der MDS-Aussage (Lin_q) „jedes exakte `OA(q³; 3, 5, q)` ist gruppenaffin“. Für Primzahlen ist (Lin_p) die klar benannte offene Aussage; für `q = p²` ist (Lin_q) falsch (`C*`, Nr. 305 §7.2), und es bleibt eine Kohärenzfrage über die Sonderachsen.

| Aussage | Inhalt | Belegart |
|---|---|---|
| Lemma A′ (§2) | `e ∉ C₀` hat höchstens einen Nachbarn in `C₀`; seine Schatten sind `C(n,2)` oder `1 + C(n−1,2)` verschiedene Codewörter | Handbeweis, ungeprüft; an gierigen Schichten nachgezählt |
| Lemma W (§2) | Zeugenzählung je entferntem Codewort: `\|W(r)\| ≥ a_r + C(n−a_r, 2)`, `Σ a_r ≤ \|E\|` | Handbeweis, ungeprüft; nachgezählt |
| Satz S′ (§2) | `c ≤ n − 3` ⇒ `C₀ ⊆ T` oder `ρ ≥ ρ₊(n, c)`; scharf an der Schwelle | Handbeweis, ungeprüft; exakte Bruchprüfung `4 ≤ n ≤ 2000` |
| Bemerkung 2.5 | dieselbe Zeugenzählung schließt die Lücke von Nr. 392 bis `δ ≤ q − 3`, falls Lemma W dort gilt | Übertragung ungeprüft |
| Lemma N0, Satz V′, Lemma E′ (§3) | verschiedene exakte OAs unterscheiden sich in `≥ 2^{n−2}` Wörtern; Korrekturmultiset eindeutig für `c < 2^{n−2}`; partielles OA `I ⊄ C₀` ⇒ `\|C₀ ∖ I\| ≥ 1 + C(n−1, 2)` | Handbeweis, ungeprüft |
| Satz N′ (§3) | nah ⇒ `M ≤ c_T`; fern und `M < (ρ₊ + c)/2` ⇒ `T` enthält ein partielles OA mit Defekt `≤ 2M − c` in keinem exakten OA; Einordnung zu `(St_{1/q})` | Handbeweis, ungeprüft |
| Gegenbeispiel (V) (§3) | (V_σ) ist für `σ ≥ C(n,2) − 1`, `n ≥ 6`, falsch | Handbeweis, ungeprüft |
| Satz F (§4) | Faserreduktion reiner Phantome; (Lin_q) ⇒ (F_q) für festes `c` | Handbeweis, ungeprüft (stützt sich auf Nr. 305 Satz 2a, Satz 4 in der `(G+)`-Fassung K4/K5) |
| §4.2 | `q = p²`: `C*` ist faseraffin; Satz F erfasst Phantome mit `C*`-artigen guten Scheiben bei kohärenten Sonderachsen | Handbeweis, ungeprüft |
| Rechnung (§5) | reine 1-Phantome in 4 Spalten: keine bei `q = 4, 5`, es gibt welche bei `q = 7, 8` (hier gerechnet) und `q = 9` (Nr. 288); in 5 Spalten bei `q = 7, 8` und die Fortsetzung des Phantoms aus Nr. 288 auf 5 Spalten offen (30–62 min); Fensterstörungen linearer und nicht gruppenaffiner OAs bei `q = 7, 8, 9`: UNSAT; Achsensterne; kleinstes `ρ` | SAT/CP-SAT, Zeugen ohne Löser geprüft, ohne DRAT |

**Urteil.** Ziel 1 ist erreicht (Beweis, nicht Widerlegung), mit besserem Fehlerglied als verlangt. Die Rolle der „drei unabhängigen Vektoren“ aus Nr. 392 übernimmt hier die Schnittregel `F_I(e) ∩ F_{I′}(e) = F_{I∩I′}(e)` der Koordinatenflächen; sie gilt in `[q]^q` ohne Voraussetzung, und mehr wird nicht gebraucht. Ziel 2 ist nur bis zu einer Reduktion gekommen: (F_q) für festes `c` folgt aus (Lin_q), für Primzahlen eine reine MDS-Aussage über Länge 5; für `q = p²` fehlt zusätzlich die Kohärenz der Sonderachsen. Die Rechnungen (Ziel 3) finden keine ferne Schicht mit kleinem `c_T` in `[q]^q`. In wenigen Spalten gibt es sie: reine 1-Phantome in `[q]⁴` (ferne Schichten mit `c = 1`) bei `q = 7, 8, 9`, nicht bei `q = 4, 5`; die Frage ist, ab welcher Spaltenzahl sie verschwinden. Die Fenstersuchen um gruppenaffine und um nicht gruppenaffine Bezugs-OAs verhalten sich gleich (alle UNSAT).

## 1. Notation

`n ≥ 4` Spalten, Alphabet `[q]`, Hauptfall `n = q`. Fläche `F_I(x) = {y : y_j = x_j für j ∉ I}` für ein Paar `I ⊆ [n]`. Eine **Schicht** (blockierende Schicht) `T ⊆ [q]^n` trifft jede Fläche; `c = c_T = |T| − q^{n−2}`. Ein **exaktes OA** `C₀` trifft jede Fläche genau einmal; gleichwertig: `|C₀| = q^{n−2}` und Mindestabstand 3 (MDS-Code `(n, q^{n−2}, 3)_q`). Konfliktgraph von `T`: Kanten zwischen Wörtern im Abstand `≤ 2` (genau die Paare, die eine Fläche teilen); `M` Matchingzahl, `τ` Knotenüberdeckungszahl, `M ≤ τ ≤ 2M`.

Zu `T` und einem exakten OA `C₀`: `R = C₀ ∖ T`, `ρ = |R|`, `E = T ∖ C₀`, also `|E| = ρ + c`. **Nah** heißt: `T` enthält ein exaktes OA. **Fern** heißt: nicht nah. Ist `T` nah mit `C₀ ⊆ T`, so ist `C₀` konfliktfrei und jede Konfliktkante hat ein Ende in `E`, also `M ≤ τ ≤ c`.

Für `e ∉ C₀` und ein Paar `I` sei `sh_I(e)` das eine Codewort in `F_I(e)` (**Schatten**). Es gilt `e ∈ F_I(r) ⟺ r = sh_I(e)`.

## 2. Satz S volldimensional

**Lemma A′.** Sei `e ∉ C₀`. (a) Höchstens ein Codewort hat Abstand 1 zu `e`. (b) Für `I ≠ I′` gilt `sh_I(e) = sh_{I′}(e)` genau dann, wenn dieses Codewort Abstand 1 zu `e` hat und sich in der Koordinate `I ∩ I′` unterscheidet. (c) `e` hat `C(n,2)` verschiedene Schatten, falls kein Codewort Abstand 1 hat, sonst `1 + C(n−1, 2)`.

*Beweis.* (a) Zwei solche Codewörter hätten Abstand `≤ 2 < 3`. (b) Ist `r = sh_I(e) = sh_{I′}(e)`, so stimmt `r` außerhalb von `I` und außerhalb von `I′` mit `e` überein, also außerhalb von `I ∩ I′` (`F_I(e) ∩ F_{I′}(e) = F_{I∩I′}(e)`); wegen `r ≠ e` ist `|I ∩ I′| = 1` und `r` unterscheidet sich von `e` genau dort. Umgekehrt ist ein Codewort `r` im Abstand 1 mit Abweichung in `i` der Schatten für alle `n − 1` Paare `I ∋ i`. (c) folgt aus (a), (b). ∎

**Rolle der Unabhängigkeit.** In Nr. 392 (W-Schichten in `F_q⁴`) brauchte Lemma A, dass sich die Richtungsräume `U_st`, `U_{st′}` nur in `⟨v_s⟩` schneiden; dafür standen „je drei unabhängige Spaltenvektoren“. Hier übernimmt die Schnittregel `F_I(e) ∩ F_{I′}(e) = F_{I∩I′}(e)` diese Rolle. Sie gilt für Koordinatenflächen immer, auch für disjunkte Paare (`F_I(e) ∩ F_{I′}(e) = {e}`), weil die Einheitsvektoren vollständig unabhängig sind. Daneben wird nur benutzt, dass `C₀` exakt ist (Mindestabstand 3). Es gibt also keine versteckte Voraussetzung an `C₀`; Satz S′ gilt für jedes exakte OA, gruppenaffin oder nicht.

*Nebenbemerkung (ungeprüft).* Im W-Rahmen schneiden sich `U_st` und `U_{s′t′}` für disjunkte Paare nur dann trivial, wenn `v_s, v_t, v_{s′}, v_{t′}` unabhängig sind. „Je drei unabhängig“ reicht dafür nicht: In `F_5⁴` sind `v₁, …, v₅ = e₁, e₂, e₃, e₁+e₂+e₃, e₄` je drei unabhängig, aber `U₁₂ ∩ U₃₄ ∋ e₁ + e₂`. Ob Lemma A in Nr. 392 die disjunkten Paare braucht, habe ich nicht nachgelesen; für die Normkurve (je vier unabhängig) ist es ohnehin erfüllt.

**Zählung (S1).** Jedes `r ∈ R` hat `C(n,2)` Flächen, jede braucht ein Wort aus `E`. Ein `e ∈ E` liegt in `F_I(r)` genau für `r = sh_I(e)`. Nach Lemma A′ liegt `e` in höchstens `(n − 1) + (ρ − 1)` Flächen von Codewörtern aus `R` (Nachbar in `R`) bzw. in höchstens `ρ` (sonst). Also

  (S1) `(ρ + c)(ρ + n − 2) ≥ ρ · C(n,2)`.

**Lemma W (Zeugenzählung).** Für `r ∈ R` sei `W(r) = {e ∈ E : d(e, r) ≤ 2}` und `A_r` die Menge der Achsen `i`, für die ein `e ∈ E` mit `d(e, r) = 1` in `i` abweicht; `a_r = |A_r|`. Dann gilt

  (a) `|W(r)| ≥ a_r + C(n − a_r, 2)`, (b) `Σ_r a_r ≤ |E|`, (c) `Σ_r |W(r)| ≤ |E| · min(ρ, C(n,2))`.

*Beweis.* (a) Ein Wort im Abstand 1 mit Abweichung `i` deckt alle Flächen `F_I(r)`, `I ∋ i`; ein Wort im Abstand 2 mit Abweichung `I` deckt genau `F_I(r)`. Die `C(n − a_r, 2)` Flächen `F_I(r)` mit `I ∩ A_r = ∅` deckt kein Wort im Abstand 1, jede braucht ein eigenes Wort im Abstand 2; dazu kommen `a_r` verschiedene Wörter im Abstand 1. (b) Nach Lemma A′ (a) hat jedes `e` höchstens ein `r` im Abstand 1. (c) Jedes Codewort im Abstand `≤ 2` von `e` ist ein Schatten von `e`; davon gibt es höchstens `C(n,2)`, und höchstens `ρ` liegen in `R`. ∎

Mit `f(a) = a + (n−a)(n−a−1)/2` (konvex, fallend für `a ≤ n − 3/2`) und Jensen über `ā = Σ a_r / ρ ≤ (ρ + c)/ρ` folgt

  (S2*) `ρ · f(min((ρ + c)/ρ, n − 3/2)) ≤ (ρ + c) · min(ρ, C(n,2))`.

**Satz S′.** Sei `n ≥ 4`, `0 ≤ c ≤ n − 3`, `T ⊆ [q]^n` eine Schicht mit Überschuss `c` und `C₀` ein exaktes OA. Dann gilt `C₀ ⊆ T` oder

  `ρ = |C₀ ∖ T| ≥ ρ₊(n, c) := (B + √(B² − 4D))/2`, `B = (n² − 3n + 4)/2 − c`, `D = c(n − 2)`.

Es gilt `ρ₊ > (n − 4)(n + 1)/2 − c`, für festes `c` ist `ρ₊ = n²/2 − 3n/2 + 2 − c − O(c/n)`. Für `n = q`: `|C₀ ∖ T| ≥ q²/2 − 3q/2 − 2 − c_T`.

*Beweis.* Sei `ρ ≥ 1`. (S1) ist `ρ² − Bρ + D ≥ 0`. Die Diskriminante ist für `c ≤ n − 3` positiv (`B² − 4D ≥ ((n² − 5n + 2)/2)²`), also `ρ ≤ ρ₋` oder `ρ ≥ ρ₊`. Wegen `B ≥ (n² − 5n + 10)/2` und `D ≤ (n−3)(n−2)` ist `ρ₋ ≤ 2D/B ≤ 4(n−3)(n−2)/(n² − 5n + 10) < 4`; es bleiben `ρ ∈ {1, 2, 3}` auszuschließen, und zwar mit (S2*):
- `ρ = 1`: `a = 1 + c ≤ n − 2`, und `f(1 + c) = 1 + c + C(n − 1 − c, 2) > 1 + c`, da `n − 1 − c ≥ 2`.
- `ρ = 2`: `a = (2 + c)/2 ≤ (n − 1)/2`; nötig wäre `f(a) ≤ 2a`, aber `f(a) − 2a ≥ (n+1)(n−1)/8 − (n−1)/2 = (n−1)(n−3)/8 > 0`.
- `ρ = 3`: `a = (3 + c)/3 ≤ n/3`; nötig wäre `f(a) ≤ 3a`, aber `(n−a)(n−a−1)/2 − 2a ≥ n(2n−3)/9 − 2n/3 > 0` für `n ≥ 5`. Bei `n = 4` ist `c ≤ 1` und `ρ₋ ≤ 1`.

Schließlich `ρ₊ = B − ρ₋ > B − 4 = (n−4)(n+1)/2 − c`. ∎

**Schärfe.** Bei `c = n − 2` ist `ρ = 1` möglich: Achsenstern `T = (C₀ ∖ {r}) ∪ {r + λ_i e_i : i ≠ i₀}` (`n − 1` Arme). Er ist eine Schicht, geradeneinfach, fern (`τ = n − 1 > c`), mit `M = n − 1` (nachgerechnet `q = 5, 7` linear, `q = 9` mit `C*`, je `n = 5`; ebenso mit `n` Armen, `c = n − 1`, `M = τ = n`). Die Schwelle `c ≤ n − 3` ist also scharf, und für `c ≥ n − 2` ist Satz S′ leer, wie in Nr. 392.

**Tabelle (kleinstes ganzzahliges `ρ ≥ 1` mit (S1) und (S2*), `schranken.py`).** „alt“ ist (S1) mit der Abstand-2-Zählung (S2) von Nr. 392, übertragen; sie trägt nur bis etwa `c ≤ n − √(2n)`. Werte `1` jenseits von `c = n − 3` sind erwartet (Achsenstern).

| `n` | alt, `c = 1..6` | neu, `c = 1..6` | Rand `(c, ρ*)` bei `c = n − 3` |
|---|---|---|---|
| 5 | 6, 1, 1, 1, 1, 1 | 6, 4, 1, 1, 1, 1 | (2, 4) |
| 7 | 15, 14, 1, 1, 1, 1 | 15, 14, 12, 11, 1, 1 | (4, 11) |
| 8 | 21, 20, 18, 1, 1, 1 | 21, 20, 19, 17, 16, 1 | (5, 16) |
| 9 | 28, 27, 26, 24, 1, 1 | 28, 27, 26, 24, 23, 22 | (6, 22) |
| 13 | 66, …, 60 | 66, …, 60 | (10, 56) |
| 31 | 435, …, 430 | 435, …, 430 | (28, 407) |
| 101 | 4950, …, 4945 | 4950, …, 4945 | (98, 4852) |

Exakte Kontrolle (K1): für alle `4 ≤ n ≤ 2000`, `0 ≤ c ≤ n − 3` (1 997 000 Paare) Diskriminante `≥ 0`, untere Wurzel `< 4`, (S2*) verletzt für `ρ ∈ {1, 2, 3}` unterhalb der oberen Wurzel, `ρ₊ > (n−4)(n+1)/2 − c`; keine Verletzung. (K2): `c = n − 2` lässt `ρ = 1` zu, `c = n − 3` nicht (`n ≤ 60`).

**Bemerkung 2.5 (W-Fassung, ungeprüft).** Satz S von Nr. 392 gibt `ρ ≥ (q−1−δ)(q−2−δ)/2 − δ`, leer ab etwa `δ ≈ q − √(2q)`. Lemma W braucht nur Lemma A (höchstens ein Nachbar, Schattengleichheit genau über eine gemeinsame Richtung) und „ein Punkt im Abstand 2 deckt genau eine Fläche“. Gilt beides für W-Schichten, so gilt Satz S′ dort wörtlich mit `n = q`, `c = δ`, also für alle `δ ≤ q − 3`, und die Lücke zum Achsenstern (`δ = q − 2`) ist geschlossen. Die Übertragung habe ich nicht nachgerechnet.

## 3. Nah oder fern volldimensional

**Lemma N0 (Nullplan).** Ist `f : [q]^n → ℤ` nicht null und verschwindet die Summe von `f` über jede `k`-dimensionale Koordinatenfläche (`1 ≤ k ≤ n`), so ist `|supp f| ≥ 2^{n−k+1}`.

*Beweis.* Induktion über `n`; `n = k` ist klar (Gesamtsumme 0). Für `n > k` zerlege nach der ersten Koordinate in Scheiben `f_a`. Jede `f_a` hat verschwindende `k`-Flächensummen in `[q]^{n−1}`, und `Σ_a f_a` hat verschwindende `(k−1)`-Flächensummen. Sind zwei Scheiben nicht null, so gibt die Induktion `2 · 2^{n−k}`. Ist genau eine Scheibe `f_a` nicht null, so ist `f_a = Σ_b f_b` und hat verschwindende `(k−1)`-Flächensummen; für `k = 1` ist das unmöglich, sonst gibt die Induktion `2^{(n−1)−(k−1)+1}`. ∎

**Folgerungen** (`k = 2`). (i) Zwei verschiedene exakte OAs unterscheiden sich in mindestens `2^{n−2}` Wörtern (`f = 1_{C₀} − 1_{C₁}`). (ii) **Lemma E′:** Das Korrekturmultiset `P` (Multiset aus `c` Wörtern mit `|P ∩ F| = |T ∩ F| − 1` für jede Fläche) ist eindeutig, sobald `c < 2^{n−2}` (`f = 1_P − 1_{P′}`, `|supp f| ≤ 2c`). Die Existenz bleibt Nr. 287 (`c + ⌊log₂ c⌋ ≤ q − 2`). (iii) Eine Schicht mit `c < 2^{n−2}` enthält höchstens ein exaktes OA. Mit `P` gilt: `T` nah ⟺ `P ⊆ T` (dann ist `T ∖ P` das OA).

**Satz V′.** Ist `I` ein partielles OA (jede Fläche höchstens einmal getroffen) und `I ⊄ C₀`, so gilt `|C₀ ∖ I| ≥ 1 + C(n−1, 2)`.

*Beweis.* Für `e ∈ I ∖ C₀` liegt jeder Schatten `sh_J(e)` mit `e` in der Fläche `F_J(e)`, also nicht in `I`. Nach Lemma A′ (c) sind das mindestens `1 + C(n−1, 2)` Codewörter. ∎

**Satz N′.** Sei `T ⊆ [q]^n` eine Schicht, `c ≤ n − 3`.
1. Ist `T` nah, so ist `M ≤ τ ≤ c`.
2. Ist `T` fern und `M < (ρ₊ + c)/2`, so ist `I = T ∖ K` (`K` kleinste Knotenüberdeckung) ein partielles OA mit Defekt `q^{n−2} − |I| ≤ 2M − c`, das in keinem exakten OA liegt.
3. Gilt (V_σ) „jedes partielle OA mit Defekt `≤ σ` liegt in einem exakten OA“, so hat jede ferne Schicht `M ≥ min(σ + 1 + c, ρ₊ + c)/2`.

*Beweis.* 2: `T ∖ K` ist konfliktfrei, also ein partielles OA, `|K| = τ ≤ 2M`. Liegt es in einem exakten OA `C₁`, so ist `|C₁ ∖ T| ≤ 2M − c < ρ₊`, nach Satz S′ also `C₁ ⊆ T`, Widerspruch zu fern. 3 folgt aus 2. ∎

**Einordnung zu `(St_{1/q})`** (Nr. 393: `M(T) < q c_T/(7(C−2))` für jede geradeneinfache blockierende Schicht mit `1 ≤ c_T ≤ 3(C−2)Q/q`, `q ≥ q₀(C)`). Sei `n = q` und (F_q) die Aussage „keine ferne geradeneinfache Schicht mit `1 ≤ c_T ≤ q − 3`“ (für die Hinrichtung genügt diese Einschränkung, für die Rückrichtungen ist sie nötig, weil `(St_{1/q})` nur über geradeneinfache Schichten spricht).
- (F_q) ⇒ `(St_{1/q})` für `c_T ≤ q − 3`, sobald `q > 7(C−2)` (Satz N′ 1: `M ≤ c_T < q c_T/(7(C−2))`).
- `(St_{1/q})` ⇒ keine fernen geradeneinfachen Schichten mit `c + ⌊log₂ c⌋ ≤ q − 2` und `c ≤ 7(C−2)⌊q/2⌋/q` (Nr. 305 Satz 1: fern ⇒ `M ≥ ⌊q/2⌋`). Das ist die Aussage aus Präzisierung A3: ferne Schichten mit `c_T < 3,5(C−2)` widerlegen `(St_{1/q})`.
- Unter (V_σ) mit `σ ≥ 2q(q−3)/(7(C−2))` ist `(St_{1/q})` für `c_T ≤ q − 3` gleichwertig zu (F_q): Eine ferne Schicht hätte `M ≥ min(σ + c, ρ₊ + c)/2 ≥ q c/(7(C−2))` (für `C ≥ 3`, `q ≥ 5`; `(ρ₊ + c)/2 > (q² − 3q − 4)/4 ≥ q(q−3)/7`). Das ist das Gegenstück zu Satz N (3) aus LEMMA_Z_ST4.
- **Grenze von (V).** (V_σ) ist für `σ ≥ C(n,2) − 1` falsch, sobald `n ≥ 6`: Für `e ∉ C₀` ohne Nachbarn in `C₀` ist `I = (C₀ ∖ Sh(e)) ∪ {e}` ein partielles OA mit Defekt `C(n,2) − 1`; ein exaktes OA `C₁ ⊇ I` wäre von `C₀` verschieden und unterschiede sich von `C₀` in höchstens `C(n,2) < 2^{n−2}` Wörtern, gegen Lemma N0 (i). Das benötigte `σ ≈ 2q²/(7(C−2))` liegt für `C ≥ 3` unter `q²/2`; (V_σ) ist dort offen.

## 4. (F) volldimensional: Reduktion

**4.1 Die Kette.** Sei `T ⊆ [q]^q` fern, `c ≤ c₀`, `q ≥ c₀ + ⌊log₂ c₀⌋ + 2`. Nach Nr. 287, Lemma E′ und Nr. 305 Satz 2a gibt es ein reines `m`-Phantom `S′ ⊆ [q]^n ∖ {0}` (`|S′ ∩ F| = 1 + m[0 ∈ F]` für jede Fläche), `1 ≤ m ≤ c`, `n ≥ q − c + m`. Seine **guten Scheiben** `S′_j(b)` (`b ≠ 0`) sind exakte `OA(q^{n−3}; n−3, n−1, q)`, die schlechten `S′_j(0)` reine `m`-Phantome in `n − 1` Spalten. Nach Nr. 305 Satz 4 in der `(G+)`-Fassung (Gegenlese K4/K5 zu Nr. 306) gibt es kein reines Phantom mit `n ≥ 6`, dessen gute Scheiben alle gruppenaffin sind.

**Satz F (Faserreduktion).** Sei `S′ ⊆ [q]^n ∖ {0}` ein reines `m`-Phantom und `R ⊆ [n]` mit `n − |R| ≥ 6`. Dann ist `B_R = {x_{[n]∖R} : x ∈ S′, x_R = 0}` ein reines `m`-Phantom in `n − |R|` Spalten, seine guten Scheiben sind die Verkürzungen `S′_j(b) ∩ {x_R = 0}` (`j ∉ R`, `b ≠ 0`), und nicht alle davon sind gruppenaffin.

*Beweis.* Jede Fläche von `[q]^{[n]∖R}` ist eine Fläche von `[q]^n` mit `x_R = 0`, die Zählungen bleiben, und `0 ∉ B_R`. Die guten Scheiben von `B_R` sind exakte OAs (Scheiben eines reinen Phantoms). Wären alle gruppenaffin, widerspräche das der `(G+)`-Fassung von Satz 4 (`n − |R| ≥ 6`). ∎

**Korollar F1.** Es bezeichne (Lin_q) die Aussage: *Jedes exakte `OA(q³; 3, 5, q)` (MDS-Code `(5, q³, 3)_q`) ist nach spaltenweiser Umbenennung eine Nebenklasse einer Untergruppe von `G⁵`, `|G| = q`.* Gilt (Lin_q), so ist jede Schicht `T ⊆ [q]^q` mit `c + ⌊log₂ c⌋ ≤ q − 2` und `c ≤ q − 5` nah; insbesondere `M ≤ c`.

*Beweis.* Satz F mit `|R| = n − 6` (`n ≥ q − c + 1 ≥ 6`): Die guten Scheiben von `B_R` sind `(5, q³, 3)_q`-Codes. ∎

Für Primzahlen ist (Lin_p) die gesuchte klar benannte MDS-Aussage. Für `q = 5, 7` gilt sie nach Kokkala–Krotov–Östergård (wie in Nr. 305 zitiert, nicht nachgelesen). Für `p ≥ 11` ist die Klassifikation nach Nr. 305 §7.2 offen; (Lin_p) ist schwächer als die Klassifikation aller `(n, p^{n−2}, 3)_p`-Codes, weil nur Länge 5 gebraucht wird, und für `(St_{1/q})` sogar nur für Codes, die als gute Scheiben eines reinen Phantoms in 6 Spalten auftreten.

**4.2 `q = p²`: der Code `C*` ist faseraffin.** In `C*` (Nr. 305 §7.2) ist jede Faser über der Sonderkoordinate `0` (`a = (a₁, a₂)` fest) eine Nebenklasse eines `F_p`-linearen Codes, also gruppenaffin. Ist eine gute Scheibe `S′_j(b)` zu `C*` äquivalent mit Sonderachse `s(j, b)`, so ist ihre Verkürzung auf `x_R = 0` gruppenaffin, sobald `s(j, b) ∈ R`. Satz F schließt damit jedes reine Phantom aus, dessen gute Scheiben `C*`-artig oder gruppenaffin sind und dessen Sonderachsen in einer gemeinsamen Menge `R` mit `n − |R| ≥ 6` liegen (zum Beispiel alle Sonderachsen gleich). Offen bleibt:

- **(Fib_q)** Jedes exakte `OA(q^{N−2}; N−2, N, q)` mit `N ≥ 6` ist faseraffin über einer Achse (jede Faser über dieser Achse ist gruppenaffin).
- **(Koh_q)** Ist `S′` ein reines Phantom in `n ≥ 7` Spalten über `q = p²` mit faseraffinen guten Scheiben, so gibt es `R ⊆ [n]` mit `n − |R| ≥ 6`, das für jede gute Scheibe `S′_j(b)` mit `j ∉ R` eine ihrer Faserachsen enthält.

(Fib_q) und (Koh_q) zusammen ergeben (F_q) für festes `c` bei `q = p²`. Beide sind keine bekannten Aussagen; (Fib_q) ist eine reine MDS-Aussage, (Koh_q) nicht.

*Skizze, wie (Koh_q) auf MDS-Aussagen zurückgehen könnte (nicht ausgeführt).* Zwei gute Scheiben `S′_1(a)`, `S′_2(b)` schneiden sich in `J = S′_1(a) ∩ {x_2 = b} = S′_2(b) ∩ {x_1 = a}`, einem exakten OA in `n − 2` Spalten. Ist `J` nicht gruppenaffin, so ist `J` über jeder Faserachse von `S′_1(a)` und von `S′_2(b)` faseraffin (Verkürzen erhält Faseraffinität). Gälte (U_q) „ein nicht gruppenaffines exaktes OA mit mindestens 5 Spalten ist über höchstens einer Achse faseraffin“, so hätten sich schneidende Scheiben mit nicht gruppenaffinem Schnitt dieselbe Sonderachse, und `R = {s}` reichte. Offen sind dabei (U_q) und der Fall, dass die Schnitte gruppenaffin werden, obwohl die Scheiben es nicht sind. Für `C*` selbst ist die Achse `0` die einzige Faserachse, soweit ich sehe (auf den Fasern über einer anderen Achse wechselt `M(a₁)` weiter zwischen `M₀` und `M₁`); nachgerechnet habe ich das nicht.

**4.3 Was gegen eine ferne Schicht spricht und was nicht.** Ein reines `m`-Phantom in `n` Spalten ist selbst eine ferne Schicht in `[q]^n` mit `c = m` (`|S′| = q^{n−2} + m`, das Korrekturmultiset `m·{0}` liegt nicht in `S′`). Ferne Schichten mit `c = 1` in **4** Spalten gibt es also bei `q = 9` (Nr. 288 (d), `q = 3r`) und, nach §5, bei `q = 7` und `q = 8`, aber nicht bei `q = 4, 5` und (Nr. 288 (c)) nicht bei `q = 6`. Für `(St_{1/q})` zählt nur `n = q`; jede Verkürzung eines reinen Phantoms auf weniger Spalten ist wieder eines, also schließt Nichtexistenz in `n₀` Spalten ferne Schichten mit `c = 1` in allen `[q]^n`, `n ≥ n₀`, aus. Bei `q = 7` schließt Nr. 305 Satz 4 (Fassung K5, mit der dort zitierten Klassifikation von Kokkala–Krotov–Östergård) ferne Schichten mit `c ≤ 2` in `[7]^7` aus; ob schon 5 Spalten reichen, blieb in §5 offen (30 min). Ebenso offen blieb, ob sich das Phantom aus Nr. 288 auf 5 Spalten fortsetzen lässt (62 min). Ein direkter Umbau von `C*` scheitert nach Nr. 305 §7.2 (3); die Fenstersuchen in §5 bestätigen das für Störungen auf zwei Scheiben auch bei linearen Bezugs-OAs.

## 5. Rechnungen

Hardware: 4 vCPU, 15 GB, Python 3.13, ortools 9.15, python-sat 1.9 (CaDiCaL 1.9.5, Glucose 4), networkx 3.7. Bezugs-OAs: `lin(q, n) = {x : Σx_i = 0, Σα_i x_i = 0}` über `F_q` (gruppenaffin); `C*` bei `q = 9` (Nr. 305 §7.2, nicht gruppenaffin), `n = 5, 6`. Alle SAT-Antworten ohne DRAT; erfüllende Belegungen werden ohne Löser geprüft (`geo.is_pure_phantom`, `geo.is_layer`).

### 5.1 Ergebnisse

**Satz S′, Zählungen und Schärfe.**

| Rechnung | Ergebnis | Zeit |
|---|---|---|
| `schranken.py`, K1–K3 | keine Verletzung (§2) | 20 s |
| `pruefe` an gierigen Schichten: `q = n = 4` (lin, 30), `q = n = 5` (lin, 30), `q = 9, n = 5` (`C*`, 10) | Lemma A′, Lemma W, `Σ a_r ≤ \|E\|`, (S1)- und (S2*)-Zählung stimmen; kleinstes gefundenes `c` = 2, 3, 7 | 6 s |
| Achsenstern, `n = 5`: `q = 5, 7` (lin), `q = 9` (`C*`) | `\|A\| = 4`: Schicht, geradeneinfach, `ρ = 1`, `c = 3 = n − 2`, `M = τ = 4`, fern; `\|A\| = 5`: `c = 4`, `M = τ = 5`, fern | 2 s |
| kleinstes `ρ` (SAT), `q = n = 4`, `c = 1`, lin (Schranke `⌈ρ₊⌉ = 2`) | `ρ = 1..5` UNSAT, `6, 7` offen (60 s je Stufe), `8` SAT (Zeuge geprüft): `ρ_min ∈ {6, 7, 8}` | je Stufe ≤ 60 s |
| dto. `q = 5`, `n = 4`, `c = 1` (Schranke 2) | `1..4` UNSAT, `5..12` offen | 60 s je Stufe |
| dto. `n = 5`, `c = 1`: `q = 5`, `q = 7` (Schranke 6) | `q = 5`: `1..4` UNSAT; `q = 7`: `1..3` UNSAT; darüber offen | 60 s je Stufe |
| dto. `n = 5`, `c = 2`: `q = 5`, `q = 7` (Schranke 3, mit (S2*) 4) | `q = 5`: `1..3` UNSAT; `q = 7`: `1, 2` UNSAT; darüber offen | 60 s je Stufe |
| dto. `q = 9`, `n = 5`, `c = 1`, lin (Schranke 6) | `1..3` UNSAT, `4..8` offen; mit `C*` abgebrochen (Rechenzeit) | 60 s je Stufe |

**Reine Phantome und ferne Schichten** (`frei`: reines `m`-Phantom in `[q]^n`; für `m = 1` vier Typen der beiden Wörter in `F_{01}(0)`, die zusammen alle Fälle abdecken; ein reines Phantom in `n` Spalten ist eine ferne Schicht in `[q]^n` mit `c = m`).

| `q` | `n = 4`, `m = 1` | `n = 4`, `m = 2` | `n = 5`, `m = 1` | Bezug |
|---|---|---|---|---|
| 4 | UNSAT, alle 4 Typen (0 s) | – | – | ferne Schichten mit `c = 1` in `[4]^n` gibt es für kein `n ≥ 4` |
| 5 | UNSAT, alle 4 Typen (3–35 s) | offen nach 1200 s | – | `c = 1`: keine fernen Schichten in `[5]^n`, `n ≥ 4` |
| 6 | keine (Nr. 288 (c), Euler–Tarry) | – | – | `c = 1`: keine fernen Schichten in `[6]^n`, `n ≥ 4` |
| 7 | **SAT**, alle 4 Typen (8–28 s, `\|S\| = 50`) | **SAT** (40 s) | Typ 1 offen nach 1800 s; Typen 2–4 nicht gerechnet | Nr. 305 Satz 4 (K5) mit KKÖ: keine in `[7]^7` für `c ≤ 2` |
| 8 | **SAT**, Typ 1 (238 s, `\|S\| = 65`) | **SAT** (304 s) | Typ 1 offen nach 1800 s; Typen 2–4 nicht gerechnet | (G) bei `q = 8` nicht bekannt |
| 9 | SAT nach Nr. 288 (d) | – | Fortsetzung des Phantoms aus Nr. 288 (d) auf 5 Spalten: offen, abgebrochen nach 62 min | `C*`, nicht gruppenaffin |

**Fenster** (reines 1-Phantom in `[q]^5`, das außerhalb der Platte `x_0 ∈ {s, t}` mit dem Bezugs-OA übereinstimmt, Phantomzentrum in der Scheibe `x_0 = s`):

| `q` | Bezug | `{s, t}` | Ergebnis | Zeit |
|---|---|---|---|---|
| 7 | lin | `{0, 1}` | UNSAT | 12 s |
| 8 | lin (`GF(8)`) | `{0, 1}` | UNSAT | 48 s |
| 9 | lin (`GF(9)`) | `{0, 1}` | UNSAT | 76 s |
| 9 | `C*` | `{0, 1}`, `{1, 0}`, `{0, 3}` | UNSAT, UNSAT, UNSAT | 76 s, 75 s, 90 s |

Die Scheiben `x_0 = 0` und `x_0 = 1` von `C*` gehören zu verschiedenen Matrizen (`M₀` bei `a₁ = 0`, `M₁` bei `a₁ ≠ 0`, Kodierung `a = a₁ + 3a₂`); `{0, 3}` liegt ganz bei `a₁ = 0`.

### 5.2 Lesart

- **Satz S′ ist klein nicht scharf, aber richtig.** Wo das kleinste `ρ` entscheidbar war, liegt es über der Schranke (`q = n = 4`, `c = 1`: `ρ_min ≥ 6` gegen `⌈ρ₊⌉ = 2`); alle Zwischenzählungen stimmen an jeder gierigen Schicht. Die Schwelle `c ≤ n − 3` ist am Achsenstern scharf, auch über dem nicht gruppenaffinen `C*`.
- **Vier Spalten entscheiden nichts ab `q = 7`.** Reine 1- und 2-Phantome in 4 Spalten gibt es bei `q = 7, 8, 9`, nicht bei `q = 4, 5`. Ferne Schichten mit `c_T = 1` existieren also in `[q]⁴` für `q ≥ 7`; für `(St_{1/q})` zählt `n = q`, und dazwischen liegt die Frage, ab welcher Spaltenzahl reine Phantome verschwinden. Bei `q = 7` sagt Nr. 305 Satz 4: spätestens ab 6 Spalten (für Phantome aus Schichten mit `c ≤ 2`).
- **Gruppenaffin gegen nicht gruppenaffin.** In keiner Rechnung unterscheidet sich `C*` von `lin`: Achsenstern gleich, Fenster gleich (UNSAT), Zählungen gleich. Das passt zu Satz S′ (keine Voraussetzung an `C₀`) und sagt über (F_q) nur, dass `C*` sich auf zwei Scheiben nicht zu einem Phantom stören lässt.
- **Kein Kandidat.** Keine Rechnung liefert eine ferne Schicht mit `c_T ≤ q − 3` in `[q]^q`; die einzigen fernen Schichten mit kleinem `c` liegen in weniger als `q` Spalten.

## 6. Tote Wege

Je eine Zeile in [ANSAETZE](../ANSAETZE.md) (dort ausführlicher):
- `TQ-ST1Q-FENSTER` (verworfen): ferne Schicht mit `c_T = 1` als Störung eines exakten OA auf zwei Scheiben, `q = 7, 8, 9`, linear und `C*`: UNSAT.
- `TQ-ST1Q-MINRHO` (geparkt): exaktes kleinstes `ρ` per SAT, nur winzige Fälle entscheidbar.
- `TQ-ST1Q-V-GROSS` (verworfen): (V_σ) mit `σ ≥ C(q,2) − 1` ist falsch (§3).
- `TQ-ST1Q-VIERSPALTEN` (verworfen): (F_q) bei `c = 1` über die Nichtexistenz reiner 1-Phantome in 4 Spalten (so bei `q = 5`, Nr. 305 §6) geht ab `q = 7` nicht, sie existieren bei `q = 7, 8, 9`.
- `TQ-ST1Q-FUENFSPALTEN` (geparkt): reine 1-Phantome in 5 Spalten per SAT, `q = 7, 8` je Typ 1 offen nach 30 min, Fortsetzung von Nr. 288 (d) bei `q = 9` offen nach 62 min.
Nicht als tot gemeldet: (Lin_q) als Weg für `q = p²` ist seit Nr. 305 §7.2 bekannt verschlossen; neu ist nur, dass Satz F die faseraffinen Codes wieder hereinholt (§4.2).

## 7. Offen

- (F_q) für `c_T ≤ q − 3`, schon bei `c = 1`: Gibt es für große `q` ein reines 1-Phantom in `q` Spalten? Für Primzahlen genügt (Lin_p) (Korollar F1), bei `q = 9` würde schon die Nichtexistenz in 5 Spalten genügen.
- (Fib_q), (Koh_q) bei `q = p²` (§4.2).
- (V_σ) für `2q²/(7(C−2)) ≤ σ < C(q,2) − 1`.
- Bemerkung 2.5 (Satz S′ im W-Rahmen bis `δ ≤ q − 3`) nachrechnen.
- Der große Überschuss `q − 2 ≤ c_T ≤ 3(C−2)Q/q` bleibt unberührt (GEGENLESE_259_260 Teil 2, Punkt 3; zu `(Ref_α)` dort siehe [LEMMA_Z_REF_NEON.md](LEMMA_Z_REF_NEON.md), parallel entstanden und nicht gegengelesen).

## 8. Reproduktion

```bash
bash scripts/fernziel/lemma_z_st1q_klein/run_all.sh
```

`run_all.sh` prüft `SHA256SUMS`, rechnet §2–§5 bis auf die langen Suchläufe nach (etwa 4 min, einfädig) und vergleicht mit `output.txt`. Die Suchläufe stehen mit Aufruf, Zeitgrenze und Ergebnis in `suchlog.txt`; `suche.sh` führt eine Liste solcher Aufrufe aus. Rohausgaben (`logs/`, `*.log`) liegen nicht im Repo.

| Datei | Inhalt |
|---|---|
| `schranken.py` | (S1), (S2), (S2*), `ρ₊`, Kontrollen K1–K3, exakt in Brüchen |
| `geo.py` | Flächen, Schichten, exakte OAs, `lin`, `C*`, Phantom Nr. 288 (d), Prüfung reiner Phantome |
| `satz_s_check.py` | `pruefe` (Zählungen von Lemma A′, Lemma W an gierigen Schichten), `achsenstern`, `min_rho` (SAT) |
| `phantom_sat.py` | reine Phantome (`frei`), Fortsetzung von Nr. 288 (`fortsetzung`), Fensterstörung eines Bezugs-OA (`fenster`) |
| `suche.sh` | Suchliste mit Zeitgrenze |
| `run_all.sh`, `output.txt`, `suchlog.txt`, `SHA256SUMS` | Reproduktion, Sollausgabe, Suchprotokoll, Prüfsummen |
