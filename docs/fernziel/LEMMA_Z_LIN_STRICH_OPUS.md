Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Satz F ohne (Lin_q)?

26.12.2026 · Claude Code (Anthropic) · Lesestand `main @ 5d7fdc3` (nach #772) · Anlass: Rückschlag zu (Lin_q) ([GDR_LINEARITAET_MDS_PRIM.pdf](GDR_LINEARITAET_MDS_PRIM.pdf), Nachtrag 273, [THEOREMS](../THEOREMS.md) Nr. 402). Bezug: [LEMMA_Z_ST1Q_KLEIN_OPUS.md](LEMMA_Z_ST1Q_KLEIN_OPUS.md) §4 (Satz F, Korollar F1, §4.2), Nr. 305 (Satz 2a, Satz 3a, Satz 4 in der Fassung K5, §7.2), Nr. 287. Theorie- und Rechenauftrag, keine Gegenlese, kein Lean. Prüfer: [`scripts/fernziel/lemma_z_lin_strich/`](../../scripts/fernziel/lemma_z_lin_strich/).

## 0. Ergebnis und Urteil

**Kurz.** Satz F braucht viel weniger als (Lin_q). Der Beweis von Nr. 305 Satz 4 benutzt nur die guten Scheiben **einer** Achse `i` (gruppenaffin) und **zwei Zeugen** auf weiteren Achsen, deren Fasern über `x_i` parallele Nebenklassen sind (Satz 4′). Der Typ der Gegenbeispiele `C(a, θ)` ist „parallel faseraffin“ (PF). Für Primzahlen `q` ist diese Klasse vollständig beschreibbar: Normalform `C(β, θ)`, genau eine Sonderachse, keine gruppenaffine Faser quer dazu (Lemma N), Länge `≤ (q+1)/2` (Lemma R, Satz von Rédei). Daraus folgt die Kohärenz der Sonderachsen von selbst (Lemma K), und damit Satz P: **Für Primzahlen `q` hat kein reines Phantom in `n ≥ 7` Spalten lauter parallel faseraffine gute Scheiben.** Die schwächste hinreichende Annahme, die ich beweisen kann, ist

> **(Lin′_q)[c]** Jedes exakte `OA(q^{q−c−2}; q−c−2, q−c, q)` ist über einer Achse parallel faseraffin (gruppenaffin eingeschlossen).

Für Primzahlen `q` mit `c ≤ q − 6` und `c + ⌊log₂ c⌋ ≤ q − 2` folgt (F_q) für `c` aus (Lin′_q)[c] (Korollar P1). `C(a, θ)` und der GDR-Code der Länge 6 sind keine Gegenbeispiele, sie sind PF. Für festes `c` und große Primzahlen ist (Lin′_q)[c] nach Lemma R dasselbe wie „jedes exakte OA der Länge `q − c` ist gruppenaffin“. Das ist eine Aussage über lange MDS-Codes; sie ist offen und (über den Hebungssatz von Kokkala–Krotov–Östergård, zitiert) mindestens so stark wie die Linearität aller perfekten `(q+1, q^{q−1}, 3)_q`-Codes. Für `q = p²` hilft (Lin′) nicht (`C*` ist faseraffin, aber nicht PF); dort bleibt eine abgeschwächte Kohärenzfrage (Koh′_q), und der in §4.2 skizzierte Weg über (U_q) ist tot: (U_q) ist falsch.

| Aussage | Inhalt | Belegart |
|---|---|---|
| Satz 4′ (§2.2) | reines Phantom, `n ≥ 6`: gute Scheiben einer Achse `i` GA und zwei Zeugen PF über `i` ⇒ Widerspruch | Handbeweis, ungeprüft (Umbau von Nr. 305 Satz 4 K5; stützt sich auf dessen Schritt 1 und Satz 3a) |
| Lemma N (§2.3) | `q` prim, PF über `s`, nicht GA, Länge `N ≥ 5`: Normalform `C(β, θ)`, `θ` nicht affin; jede Faser quer zu `s` ist nicht GA; `s` einzige Faserachse | Handbeweis, ungeprüft; nachgerechnet für alle PF-Codes der Längen 5, 6 über `F_11` (462 + 44) und alle `C(a, θ)` bei `q = 11, 13` |
| Lemma R (§2.3) | `q` prim: nicht-GA PF-Codes haben Länge `≤ (q+1)/2`, scharf | Handbeweis mit Rédei/Lovász–Schrijver (zitiert, nicht nachgelesen); Rédei-Schranke erschöpfend für `p = 11, 13` nachgerechnet |
| Lemma K, Satz P (§2.4) | `q` prim, `n ≥ 7`: Sonderachsen nicht-GA PF-Scheiben sind kohärent; nicht alle guten Scheiben PF | Handbeweis, ungeprüft |
| Korollar P1 (§2.5) | (Lin′_q)[c] ⇒ (F_q) für `c` (`q` prim, `c ≤ q − 6`, Nr. 287) | Handbeweis, ungeprüft |
| Korollar F2, (Koh′_q) (§2.6) | Faserfassung für `q = p²`: eine Achse mit gemeinsamer Faserachse und zwei Zeugen genügen | Handbeweis, ungeprüft |
| (U_q) falsch (§3) | die Fasern von `C*(6)` über Achse 2 sind nicht GA und über zwei Achsen (0, 4) faseraffin | Rechnung (`struktur.py cstern`) |
| Profile (§3) | `C(a, θ)`: nicht GA, F = PF = {z}, keine GA-Faser quer; GDR6 ebenso mit kohärenten Sonderachsen; `C*`: F = {0}, PF = ∅ | Rechnung, GA-Test vollständig nach Starrheit (Nr. 305 Satz 4 Schritt 1) |
| SAT-Proben (§4.3) | Fenster (zwei und drei Scheiben) um `C(a, θ)` bei `q = 11, 13`, quer und längs zur Sonderachse: alle UNSAT; freie Suche nach reinen 1-Phantomen in `[11]⁴`: offen (40–60 min je Typ) | SAT (CaDiCaL), ohne DRAT |

**Urteil.** Ziel 1 ist erreicht: (Lin_q) wird durch (Lin′_q) ersetzt, und die Gegenbeispiele aus Nr. 402 fallen heraus. Faseraffinität allein reicht für das Beweisverfahren nicht, wohl aber parallele Faseraffinität (die Kohärenz ist dann für Primzahlen beweisbar) oder Faseraffinität mit Kohärenz (Koh′_q). Ziel 2: Alle geprüften nichtlinearen Codes über Primkörpern sind PF mit eindeutiger Sonderachse; `C*` ist es nicht. Ziel 3: (F_q) ist für Primzahlen nicht bewiesen; es hängt an (Lin′_q)[c], und kein bekannter Code bricht diese Annahme. Bruchstelle ist eine gute Scheibe, die weder GA noch PF ist; für Primzahlen kenne ich keinen solchen Code. Mit `C(a, θ)` oder dem GDR-Code gibt es bei `q = 11` keinen Kandidaten in `≥ 7` Spalten (Satz P), und die Fensterproben in 5 Spalten (`q = 11, 13`) sind UNSAT.

## 1. Begriffe

Ein **exaktes OA** der Länge `N` ist ein `OA(q^{N−2}; N−2, N, q)`, gleichwertig ein MDS-Code `(N, q^{N−2}, 3)_q`. Umbenennung heißt spaltenweise Symbolpermutation; Spaltenvertauschungen sind erlaubt, wo es auf die Lage der Achsen nicht ankommt.

- **GA** (gruppenaffin): nach Umbenennung eine Nebenklasse einer Untergruppe von `G^N`, `|G| = q` (dann ist `G` abelsch, Nr. 305 §5).
- **F_s** (faseraffin über der Achse `s`): jede Faser `D ∩ {x_s = v}` ist GA, jede in eigener Umbenennung.
- **PF_s** (parallel faseraffin über `s`): in **einer** Umbenennung der Spalten `≠ s` sind alle Fasern über `x_s` Nebenklassen **derselben** Untergruppe. Gleichwertig: `D = ⋃_z ({z} × (v(z) + L))`.
- **Sonderachse** eines nicht-GA Codes: eine Achse `s` mit F_s.

Es gilt GA ⇒ PF_s für jedes `s` ⇒ F_s. Verkürzen (`x_t = v`, `t ≠ s`) erhält GA, F_s und PF_s (für PF_s: `v(z) + L` trifft `{x_t = v}` in einer Nebenklasse von `L ∩ {x_t = 0}`, weil `L` Stärke `≥ 1` hat); Verkürzen auf `x_s` macht einen F_s-Code GA.

Reines `m`-Phantom `S′ ⊆ [q]^n ∖ {0}`: `|S′ ∩ F| = 1 + m[0 ∈ F]` für jede Fläche. Gute Scheiben `S′_j(b)` (`b ≠ 0`) sind exakte OAs der Länge `n − 1`. **Satz F** ([ST1Q_KLEIN](LEMMA_Z_ST1Q_KLEIN_OPUS.md) §4.1): `B_R = S′ ∩ {x_R = 0}` ist ein reines `m`-Phantom in `n − |R|` Spalten mit den Verkürzungen der guten Scheiben als guten Scheiben. Nr. 305 Satz 3a: Die guten Scheiben einer Achse kleben nie zu einem exakten OA zusammen.

## 2. Was Satz F wirklich braucht (Ziel 1)

### 2.1 Beweisanalyse

Satz F schließt mit Nr. 305 Satz 4 (Fassung K5), angewandt auf `B_R`. Dessen Beweis (Schritte 1–3 in [R3_TQ_KLEINE_DEFEKTE_GEMINI.md](R3_TQ_KLEINE_DEFEKTE_GEMINI.md) §5) benutzt von den guten Scheiben nur:

1. Schritt 3, Parallelität: alle `S′_1(a)` (`a ≠ 0`) als Nebenklassen `v_a + K_a`, und je **eine** Nebenklasse `S′_j(b)` für **zwei** Achsen `j` (im Text `j = 2` und `j = 5`; das Zerlegungsargument `w_2 = 0`, `w_l = v_l` für `l ≥ 5` braucht nur diese beiden).
2. Schritt 3, Kleben: eine gute Scheibe `S′_2(b_0)`, auf der `x ↦ φ(b_0, x_3, …)` je `x_1`-Faser konstant ist.
3. Schritt 2, Synchronisation: die gemeinsame Umbenennung dieser Scheiben, über Starrheit (Schritt 1) auf Schnitten der Dimension `n − 4 ≥ 2`.

Von den Zeugen wird dabei nicht Gruppenaffinität gebraucht, sondern nur, dass ihre Fasern über `x_1` Nebenklassen einer gemeinsamen Untergruppe sind, und zwar auch die Faser über `x_1 = 0`. Das ist PF über Achse 1.

### 2.2 Satz 4′ (Ein-Achsen-Fassung)

**Satz 4′.** Sei `S′ ⊆ [q]^n ∖ {0}` ein reines `m`-Phantom, `n ≥ 6`, und seien `i, j, k` verschiedene Achsen. Es gelte

- (A) jede gute Scheibe `S′_i(a)`, `a ≠ 0`, ist GA;
- (W) für ein `b ≠ 0` und ein `b′ ≠ 0` sind `J = S′_j(b)` und `K = S′_k(b′)` PF über `i`.

Dann ist das unmöglich. Nr. 305 Satz 4 (K5, auf `B_R` angewandt) ist der Sonderfall „alle guten Scheiben GA“.

*Beweis.* **Synchronisation.** `S′_i(a)` ist GA in einer Umbenennung `τ_a` (Spalten `≠ i`), `J` ist PF über `i` in einer Umbenennung `τ^J` (Spalten `≠ j`) mit Faserrichtung `L_J`, ebenso `K` mit `τ^K`, `L_K`. Die Menge `J_a = S′ ∩ {x_i = a, x_j = b}` ist zugleich Verkürzung von `S′_i(a)` (Nebenklasse in `τ_a`) und Faser von `J` (Nebenklasse in `τ^J`), Dimension `n − 4 ≥ 2`. Nach der Starrheit (Nr. 305 Satz 4, Schritt 1) unterscheiden sich `τ_a` und `τ^J` auf den Spalten `∉ {i, j}` um gruppenaffine Abbildungen; ebenso `τ_a` und `τ^K` auf den Spalten `∉ {i, k}`. Da `j ≠ k`, unterscheiden sich `τ_a` und `τ_{a′}` auf allen Spalten `≠ i` um gruppenaffine Abbildungen. In der festen Umbenennung `τ = τ_{a₀}` sind daher alle `S′_i(a)` Nebenklassen `v_a + K_a`, und alle Fasern `J_a` (auch `a = 0`) sind Nebenklassen derselben Untergruppe `L′_J`, ebenso für `K` mit `L′_K` (gruppenaffine Abbildungen führen Nebenklassen einer Untergruppe in Nebenklassen einer Untergruppe über).

**Parallelität.** Für `a ≠ 0` ist `J_a` die Faser von `v_a + K_a` über `x_j = b`, also `K_a ∩ {x_j = 0} = L′_J`; ebenso `K_a ∩ {x_k = 0} = L′_K`. Zu `v ∈ K_a` gibt es (Stärke `n − 3`) genau ein `w ∈ K_a` mit `w_j = 0` und `w_l = v_l` für `n − 4` Spalten `l ∉ {i, j}`, darunter `k`. Dann `w ∈ L′_J ⊆ K_{a′}` und `v − w ∈ L′_K ⊆ K_{a′}`, also `K_a = K_{a′} =: K₁`.

**Kleben.** Sei `φ : G^{[n]∖{i}} → G^{[n]∖{i}}/K₁`, `s(a) = φ(S′_i(a))` für `a ≠ 0` und `s(0) = φ(J_0)` (wohldefiniert: `J_0` ist Nebenklasse von `L′_J = K₁ ∩ {x_j = 0} ⊆ K₁`). Setze `C′ = {x : φ(x_{−i}) = s(x_i)}`. Dann `|C′| = q^{n−2}` und `C′_i(a) = S′_i(a)` für `a ≠ 0`. Mindestabstand 3: Gleiches `x_i`: `K₁` hat Abstand 3. `a, a′ ≠ 0` mit `s(a′) − s(a) = φ(t e_l)`: dann `S′_i(a′) = S′_i(a) + t e_l` (bis auf die Koordinate `i`), und die `q^{n−3}` verschiedenen Flächen `F_{\{i,l′\}}(z)`, `z ∈ S′_i(a)` (`l′ = l` für `t ≠ 0`, sonst beliebig), enthielten je zwei Wörter von `S′`; nur eine Fläche dieses Typs enthält `0`. Widerspruch. `0` gegen `a ≠ 0` mit `s(0) − s(a) = φ(t e_l)`: Für jedes `u ∈ J_0` ist `w = (a, u_{−i} − t e_l) ∈ S′_i(a)` (volle `φ`-Faser), `u ≠ w` liegen in einer Fläche `F_{\{i,l′\}}` (`l′ = l` für `t ≠ 0`, sonst `l′ ∉ {i, j}`), also enthält diese `0`, also `u_r = 0` für `r ∉ {i, l′}`. Für `l′ ≠ j` widerspricht das `u_j = b ≠ 0`; für `l′ = j` ist `u = b e_j`, und `J_0` hat `q^{n−4} ≥ 2` Elemente, man wähle ein anderes `u`. Also ist `C′` ein exaktes OA, das die guten Scheiben der Achse `i` zusammenklebt, gegen Nr. 305 Satz 3a. ∎

`s̃` muss also nicht affin sein; im Original kam die Affinität nur aus der Gruppenaffinität von `S′_2(b_0)`.

### 2.3 PF-Codes über Primkörpern (der Typ von `C(a, θ)`)

Sei `q = p` prim, also `G = Z_p` und GA = linear nach Umbenennung.

**Lemma N.** Sei `D` ein exaktes OA der Länge `N ≥ 5` über `[p]`, PF über `s`, nicht GA.
(a) `D` ist äquivalent zu `C(β, θ) = {(z, x_1, …, x_{N−3}, z + Σ x_r, θ(z) + Σ β_r x_r)}` (z an der Achse `s`) mit `β_r ∈ F_p^*` paarweise verschieden, `θ` nicht affin, `θ` und alle `θ − β_r·id` bijektiv.
(b) Jede Faser von `D` über einer Achse `t ≠ s` ist nicht GA und PF über `s`.
(c) `s` ist die einzige Achse, über der `D` faseraffin ist.

*Beweis.* (a) In der PF-Umbenennung ist `D = ⋃_z ({z} × (v(z) + L))`, `L` ein linearer `[N−1, N−3, 3]_p`-Code. Systematische Form von `L` mit Prüfspalten `c_1, c_2`, Info-Spalten so skaliert, dass `c_1 = Σ x_r`; Vertreter `v(z)` mit Info-Teil `0`, also `v(z) = (0, f(z), g(z))`. Abstand 3 bei Änderung nur von `z` erzwingt `f, g` bijektiv; Umbenennen von `z` durch `f` gibt `c_1 = z + Σ x_r`, `c_2 = θ(z) + Σ β_r x_r` mit `θ = g ∘ f^{−1}`. Die Bedingungen an `β`, `θ` sind genau Abstand 3 für Änderungen in einer bzw. zwei Info-Spalten (wie in GDR §2, Punkt 1). Ist `θ` affin, ist `D` linear.
(b) PF über `s` ist klar. Nicht GA: Die Faser ist wieder von der Form (a) mit nicht affinem `θ′` und mindestens einem `x`: Über `x_r = v` ist `θ′ = θ`. Über `c_1 = v` eliminiert man `x_1`; mit Umbenennung `x_1 ↦ v − x_1` wird `x_1` zur Summenprüfspalte und `θ′ = θ − β_1·id`. Über `c_2 = v` benennt man `z` in `w = θ(z)` um und nimmt `(w, x_2, …)` als Info; `x_1` wird (nach Skalieren) Summenprüfspalte, und `c_1` erhält den Anteil `θ^{−1}(w) − w/β_1`, nicht affin. Ein Code der Form (a) mit nicht affinem `θ′` und mindestens einem `x` ist nicht GA: In einer Gruppenumbenennung `σ` sind die Prüfspalten Homomorphismen der Info-Spalten (GDR §2, Punkt 3); aus der Summenspalte folgt, dass `σ_z`, `σ_{x_r}`, `σ_{c_1}` additiv sind, aus `c_2` mit `z = 0` dann `σ_{c_2}` additiv und mit `x = 0` `θ′` additiv, also linear.
(c) Wäre `D` faseraffin über `t ≠ s`, wären alle Fasern über `t` GA, gegen (b). ∎

**Lemma R.** Ein nicht-GA PF-Code über `F_p` hat Länge `N ≤ (p+1)/2`; die Schranke wird erreicht.

*Beweis.* In (a) sind `0, β_1, …, β_{N−3}` paarweise verschiedene Steigungen, die der Graph von `θ` nicht bestimmt (`b` nicht bestimmt ⟺ `θ − b·id` injektiv). Nach Rédei (1970) bzw. Lovász–Schrijver (1981) bestimmt eine nicht affine Funktion `F_p → F_p` mindestens `(p+3)/2` Richtungen (zitiert, nicht nachgelesen; für `p = 11, 13` in `redei.py` erschöpfend nachgerechnet). Also `N − 2 ≤ (p−3)/2`. Gleichheit: quadratische Orthomorphismen `θ_{[A,B]}` lassen genau `(p−3)/2` Steigungen frei (für `p = 11, …, 23` nachgerechnet), `C_lang` mit allen freien `β` hat Länge `(p+1)/2`. ∎

Lemma R ist die strukturelle Fassung der GDR-Beobachtung, dass ihre Verallgemeinerung bei Länge `(q+1)/2` endet: Mehr geht mit einer einzigen nichtlinearen Funktion über einer Achse nicht.

### 2.4 Kohärenz von selbst: Lemma K und Satz P

**Lemma K.** Sei `q = p` prim, `S′` ein reines Phantom in `n ≥ 7` Spalten, `X = S′_j(b)`, `Y = S′_k(b′)` gute Scheiben, `j ≠ k`, beide nicht GA und PF mit Sonderachsen `s_X`, `s_Y`. Dann gilt `k = s_X ⟺ j = s_Y`, und sonst `s_X = s_Y`.

*Beweis.* `J = X ∩ {x_k = b′} = Y ∩ {x_j = b}` hat Länge `n − 2 ≥ 5`. Ist `k = s_X`, so ist `J` GA (Faser über der Sonderachse); wäre `j ≠ s_Y`, wäre `J` nach Lemma N (b) für `Y` nicht GA. Symmetrisch. Ist `k ≠ s_X` und `j ≠ s_Y`, so ist `J` nach Lemma N (b) nicht GA und PF über `s_X` und über `s_Y`, nach Lemma N (c) für `J` also `s_X = s_Y`. ∎

**Satz P.** Sei `q` prim und `S′` ein reines `m`-Phantom in `n ≥ 7` Spalten. Dann ist nicht jede gute Scheibe von `S′` PF über einer Achse (GA zählt als PF).

*Beweis.* Angenommen doch. Sind alle GA, widerspricht das Nr. 305 Satz 4 (K5). Sonst sei `X = S′_j(b)` nicht GA mit Sonderachse `s`. Für eine nicht-GA gute Scheibe `Y` auf einer Achse `k ∉ {j, s}` gilt `k ≠ s_X`, nach Lemma K also `j ≠ s_Y` und `s_Y = s`. Jede gute Scheibe auf einer Achse `∉ {j, s}` ist also GA oder faseraffin über `s`, ihre Verkürzung auf `x_s = 0` ist GA. In `B = B_{\{s\}}` (Satz F, `n − 1 ≥ 6` Spalten) sind daher alle guten Scheiben auf Achsen `≠ j` GA. Wähle `i ∉ {j, s}` und `j′, k′ ∉ {i, j, s}`: Satz 4′ mit (A) auf `i` und GA-Zeugen auf `j′, k′` gibt den Widerspruch. ∎

### 2.5 (Lin′_q) und Einordnung

**Korollar P1.** Sei `q` prim, `c ≤ q − 6`, `c + ⌊log₂ c⌋ ≤ q − 2`. Ist jedes exakte OA der Länge `q − c` PF über einer Achse (Annahme (Lin′_q)[c]), so ist jede Schicht `T ⊆ [q]^q` mit `c_T = c` nah, insbesondere `M ≤ c`.

*Beweis.* Wie Korollar F1: Eine ferne Schicht gibt ein reines Phantom in `n ≥ q − c + 1 ≥ 7` Spalten (Nr. 287, Lemma E′, Nr. 305 Satz 2a); Satz F mit `|R| = n − (q − c + 1)` gibt eines in `q − c + 1 ≥ 7` Spalten, dessen gute Scheiben exakte OAs der Länge `q − c` sind, nach Annahme PF. Satz P. ∎

Einordnung, `q` prim:

- **Schwächer als (Lin_q).** (Lin_q) ist Linearität bei Länge 5. Nach dem Hebungssatz von Kokkala–Krotov–Östergård (Theorem III.6, wie in GDR §2 zitiert, nicht nachgelesen) folgt daraus Linearität bei jeder Länge `≥ 5`, also (Lin′_q)[c]. Umgekehrt nicht: `C(a, θ)` widerlegt (Lin_q), aber nicht (Lin′_q)[c], weil es PF ist.
- **Für `c < (q−1)/2`** ist `q − c > (q+1)/2`, nach Lemma R also PF ⟺ GA: (Lin′_q)[c] ist dann „jedes exakte OA der Länge `q − c` ist linear“. Das ist der Fall „festes `c`, `q` groß“.
- **Wie stark.** Ist jedes exakte OA der Länge `q − c` linear, so ist jeder perfekte `(q+1, q^{q−1}, 3)_q`-Code linear (alle 5-spaltigen Verkürzungen sind Verkürzungen solcher Codes, dann KKÖ III.6). Diese Frage nennt GDR §2 für `p ≥ 11` offen (Heden 2008 teilweise). (Lin′_q)[c] ist also mindestens so schwer wie sie.
- **Antwort auf die Teilfragen.** Faseraffinität über einer Achse reicht dem Beweisverfahren nur zusammen mit Kohärenz der Sonderachsen. Für **parallele** Faseraffinität ist die Kohärenz bei Primzahlen beweisbar (Lemma K), deshalb reicht dort PF (Satz P). Die Kohärenz aus §4.2 (Koh_q) lässt sich auf eine Achse und zwei Zeugen abschwächen (§2.6).

### 2.6 Faserfassung und `q = p²`

**Korollar F2.** Sei `S′` ein reines Phantom in `n ≥ 7` Spalten, `i ≠ s` Achsen, alle `S′_i(a)` (`a ≠ 0`) faseraffin über `s`, und auf zwei weiteren Achsen `j, k ∉ {i, s}` je eine gute Scheibe, die GA ist, faseraffin über `s` oder PF über `i`. Dann Widerspruch.

*Beweis.* Satz F mit `R = {s}` und Satz 4′ in `B_R` (`n − 1 ≥ 6`): Die Verkürzungen der `S′_i(a)` auf `x_s = 0` sind GA; die Zeugen bleiben GA, werden GA oder bleiben PF über `i` (§1). ∎

Für `q = p²` ist `C*` über Achse 0 faseraffin, aber nicht PF (§3); Satz P greift nicht. Statt (Koh_q) aus §4.2 genügt

- **(Koh′_q)** Für jedes reine Phantom in `n ≥ 7` Spalten mit faseraffinen guten Scheiben gibt es Achsen `i ≠ s`, so dass alle `S′_i(a)` faseraffin über `s` sind, und zwei Zeugen wie in Korollar F2.

Der Beweis von Lemma K überträgt sich nicht: Er braucht Lemma N (c), die Eindeutigkeit der Faserachse. Für faseraffine, nicht PF Codes ist sie falsch, siehe (U_q) in §3. Der Ansatz „(U_q) ⇒ gemeinsame Sonderachse“ aus [ST1Q_KLEIN](LEMMA_Z_ST1Q_KLEIN_OPUS.md) §4.2 ist damit tot.

## 3. Prüfung an den bekannten Codes (Ziel 2)

GA-Test (`codes.ga_labeling`): Aus dem lateinischen Quadrat der Spalten (0, 1, `c_0`) werden die Translationen `T_u` gebildet; bilden sie eine abelsche Gruppe, liefert das eine Umbenennung, die anschließend an allen Wörtern geprüft wird (positive Antworten sind damit Zertifikate). Vollständig, weil die Umbenennung eines GA-Codes der Dimension `≥ 2` bis auf gruppenaffine Abbildungen eindeutig ist (Nr. 305 Satz 4, Schritt 1). PF-Test: Umbenennung der ersten Faser auf alle Fasern anwenden und Differenzmengen vergleichen. Kontrollen: lineare Codes `q = 7, 8, 9, 11, 13` (GA, F = PF = alle Achsen), ein additiver Code über `F_9` (GA), zufällige Umbenennungen und Spaltenvertauschungen von `C(3, θ)` (Profil wandert mit der z-Achse).

| Code | `q` | Anzahl | exakt | GA | F | PF | GA-Fasern je Achse |
|---|---|---|---|---|---|---|---|
| `C(a, θ_{[A,B]})`, alle quadratischen `θ` mit linearem Mate `a ∉ {0, 1}` | 11 | 24 (12 `θ`, je 2 `a`) | ja | nein | {z} | {z} | 11 über z, sonst 0 |
| dto. | 13 | 60 (20 `θ`, je 3 `a`) | ja | nein | {z} | {z} | 13 über z, sonst 0 |
| alle PF-Codes der Länge 5 über `F_11` in Normalform (alle bijektiven `θ` mit `θ(0) = 0, θ(1) = 1`) | 11 | 462 | ja | nein | {z} | {z} | 11 über z, sonst 0 |
| alle PF-Codes der Länge 6 über `F_11` | 11 | 44 | ja | nein | {z} | {z} | 11 über z, sonst 0 |
| GDR-Code Länge 6, `θ = 2z + 5z⁶` | 11 | 1 | ja | nein | {3} | {3} | 11 über Achse 3, sonst 0 |
| `C*(5)` | 9 | 1 | ja | nein | {0} | ∅ | 9 über Achse 0, sonst 0 |
| `C*(6)` | 9 | 1 | ja | nein | {0} | ∅ | 9 über Achse 0, sonst 0 |

**5-spaltige Fasern der Codes der Länge 6** (Sonderachsen in alter Nummerierung):

| Code | über Sonderachse | über den anderen Achsen |
|---|---|---|
| GDR6 (`z` = Achse 3) | 11 × GA | je 11 × nicht GA, F = PF = {3} |
| `C*(6)` (Achse 0) | 9 × GA | Achsen 1, 3, 5: nicht GA, F = {0}, PF = ∅; Achse 2: nicht GA, **F = {0, 4}**; Achse 4: nicht GA, **F = {0, 2}** |

**Lesart.**

- Lemma N (b), (c) ist an allen geprüften Codes über `F_11`, `F_13` bestätigt: genau eine Faserachse, keine GA-Faser quer dazu. Beim GDR-Code der Länge 6 sind die 5-spaltigen Fasern quer zur Sonderachse PF über derselben Achse 3, so wie Lemma K es für Phantomscheiben erzwingt.
- **(Lin′_q) an diesen Codes:** Alle sind PF, also verträglich mit (Lin′_q). Sie sind kurz: Länge 5 (`C(a, θ)`) bzw. 6 = `(11+1)/2`. Nach Lemma R gibt es keinen längeren nicht-GA PF-Code über `F_11` (Rédei-Rechnung: keine nicht affine Funktion mit `≤ 6` Richtungen, genau 29 normierte mit 7). Ob `C(a, θ)` Verkürzung eines langen nicht-GA Codes (dann nicht PF) ist, bleibt offen.
- **`C*`:** faseraffin nur über Achse 0, nicht PF; also kein Fall von (Lin′_q). Die Fasern von `C*(6)` über Achse 2 bzw. 4 sind nicht GA und über zwei Achsen faseraffin. Damit ist (U_q) („ein nicht-GA exaktes OA mit mindestens 5 Spalten ist über höchstens einer Achse faseraffin“) bei `q = 9` **falsch**. Die Vermutung aus §4.2 von ST1Q_KLEIN, Achse 0 sei die einzige Faserachse von `C*`, stimmt dagegen für `C*(5)` und `C*(6)` selbst.

## 4. Folgerungen für (F_q) (Ziel 3)

### 4.1 Primzahlen, festes `c`

(F_q) für `c` ist **nicht bewiesen**. Es folgt aus (Lin′_q)[c] (Korollar P1), für `c < (q−1)/2` also aus der Linearität aller exakten OAs der Länge `q − c`. Kein bekannter Code bricht das. Die Lage ist:

- Bricht (F_q) für ein `c`, so hat das reine Phantom aus Satz 2a (in `n ≥ q − c + 1` Spalten) eine gute Scheibe, die **weder GA noch PF** ist (Satz P), und zwar schon nach Verkürzen auf `q − c + 1` Spalten. Für Primzahlen kenne ich keinen exakten OA dieser Art, auch nicht bei Länge 5: `C(a, θ)` ist PF, und laut GDR §1–2 sind die nichtlinearen Codes über Primkörpern in der Literatur genau die Orthomorphismen-Konstruktionen (nicht nachgelesen).
- Die bekannten nichtlinearen Codes kommen als gute Scheiben nur für `c ≥ (q−1)/2` in Frage: Gute Scheiben haben Länge `≥ q − c`, PF-Codes nach Lemma R Länge `≤ (q+1)/2`. Und auch dann scheitert ein Phantom aus lauter GA- oder PF-Scheiben an Satz P, solange `n ≥ 7`.
- Für festes `c` und `q → ∞` ist die Bruchstelle also allein die Frage nach langen nichtlinearen MDS-Codes über `F_p` jenseits von `(p+1)/2`.

### 4.2 `q = 11` konkret

Nr. 287 erlaubt `c ≤ 7` (`c + ⌊log₂ c⌋ ≤ 9`).

| `c_T` | Phantom aus Satz 2a: `n ≥` | gute Scheiben Länge `≥` | was reicht | `C(a, θ)`/GDR als gute Scheibe? |
|---|---|---|---|---|
| 1–4 | 11–8 | 10–7 | alle exakten OAs dieser Länge GA (PF = GA, Lemma R) | nein (zu lang) |
| 5 | 7 | 6 | alle `(6, 11⁴, 3)`-Codes PF (Satz P) | GDR6-Typ möglich, aber Satz P schließt Phantome aus lauter GA/PF-Scheiben aus |
| 6, 7 | 6, 5 | 5, 4 | Satz P greift nicht (`n` kann 6 bzw. 5 sein); nur Satz 4′ bzw. nichts | ja; offen, Fensterproben §4.3 |

**Kandidat?** Mit `C(a, θ)`- oder GDR-Scheiben gibt es bei `q = 11` kein reines Phantom in `≥ 7` Spalten (Satz P), also keine ferne Schicht mit `c_T ≤ 5` in `[11]^{11}`, deren reduziertes Phantom nur solche und lineare Scheiben hat. Für `c_T ∈ {6, 7}` könnte das reduzierte Phantom 5 oder 6 Spalten haben; dort habe ich nur die Fensterproben.

### 4.3 SAT-Proben

Fenster wie in ST1Q_KLEIN §5: reines 1-Phantom in `[q]^5`, das außerhalb der Platte `{x_0 ∈ {0, 1}}` mit dem Bezugs-OA übereinstimmt, Phantomzentrum frei in `x_0 = 0`. `cat_x`: `C(3, θ)`, `θ = 6z + 7z⁶`, Platte quer zur Sonderachse (die 9 festen guten Scheiben sind nicht GA, PF über z). `cat_z`: derselbe Code, Platte längs der Sonderachse (die festen Scheiben sind die linearen z-Fasern). Bei `q = 13` `θ = θ_{[2,5]}` mit dem ersten linearen Mate.

| `q` | Bezug | Platte | Ergebnis | Löserzeit |
|---|---|---|---|---|
| 11 | `cat_x` | `{0, 1}` | UNSAT | 125 s |
| 11 | `cat_z` | `{0, 1}` | UNSAT | 152 s |
| 11 | `lin` (Kontrolle) | `{0, 1}` | UNSAT | 137 s |
| 11 | `cat_x` | `{0, 1, 2}` | UNSAT | 189 s |
| 11 | `cat_z` | `{0, 1, 2}` | UNSAT | 250 s |
| 13 | `cat_x` | `{0, 1}` | UNSAT | 414 s |
| 13 | `cat_z` | `{0, 1}` | UNSAT | 427 s |

Freie Suche nach einem reinen 1-Phantom in `[11]⁴` (`frei 11 4 1 typ`, Typen wie in ST1Q_KLEIN §5): alle vier Typen **offen** (Typ 1 nach 3600 s, Typen 2–4 nach je 2400 s, vier Läufe gleichzeitig). Ob es bei `q = 11` ferne Schichten mit `c = 1` in 4 Spalten gibt (bei `q = 7, 8, 9` ja), bleibt also offen; für `(St_{1/q})` entscheidet das ohnehin nichts (ST1Q_KLEIN §5.2).

**Lesart.** Eine Störung von `C(a, θ)` auf zwei oder drei Scheiben gibt keine ferne Schicht, weder quer zur Sonderachse (die festen Scheiben sind nichtlineare PF-Codes) noch längs (die festen Scheiben sind linear). Das Verhalten gleicht dem bei linearen Bezugs-OAs (`q = 7, 8, 9, 11`) und bei `C*` (ST1Q_KLEIN §5): Die Fensterprobe unterscheidet nicht zwischen GA und nicht GA. Sie ist eine Probe, kein Ausschluss; reine Phantome in 5 Spalten bei `q = 11` außerhalb der Fensterform habe ich nicht gesucht (bei `q = 7` blieb schon die freie Suche in 5 Spalten nach 30 min offen).

## 5. Rechnungen

Hardware: 4 vCPU, 15 GB, Python 3.13, python-sat 1.9.dev27 (CaDiCaL 1.9.5), ortools nicht benutzt. Alle Strukturrechnungen deterministisch; SAT-Antworten ohne DRAT, erfüllende Belegungen würden ohne Löser geprüft (`geo.is_pure_phantom`).

| Rechnung | Ergebnis | Zeit |
|---|---|---|
| `struktur.py kontrollen` | lineare Codes und additiver Code GA; Umbenennungen erhalten das Profil | 1 s |
| `struktur.py cat 11`, `cat 13` | Tabelle §3 | 1 s, 3 s |
| `struktur.py gdr6`, `cstern` | Tabelle §3 | 1 s, 1 s |
| `struktur.py lemmaR` | `p = 11, 13, 17, 19, 23`: quadratische `θ` haben genau `(p−3)/2` freie Steigungen, längster Code `(p+1)/2`; `C_lang` bei `p = 11` (Länge 6), `p = 13` (Länge 7) exakt, nicht GA, PF | 6 s |
| `struktur.py pfklasse` | alle 462 + 44 PF-Codes über `F_11` (normierte `θ`: 330 mit 2, 44 mit 3 freien Steigungen `≠ 0`) | 31 s |
| `redei.py 11 13` | normierte `f` mit `≤ (p+1)/2` Richtungen: nur `f = 0`; mit `(p+3)/2`: 29 bzw. 46 nicht affine | < 1 s |
| SAT-Proben | §4.3; Aufrufe und Zeiten in `suchlog.txt` | 2–7 min je Fenster, freie Suche 40–60 min (offen) |

## 6. Tote Wege

- **(U_q) für `q = p²`** (§4.2 von ST1Q_KLEIN, Skizze zu (Koh_q)): falsch, Gegenbeispiel Fasern von `C*(6)`.
- **(Lin_q) als Annahme für Satz F bei Primzahlen**: durch (Lin′_q) ersetzt; (Lin_q) selbst ist ab `q = 11` falsch (Nr. 402).
- **Fenster um `C(a, θ)`** in 5 Spalten bei `q = 11` (quer und längs der Sonderachse): UNSAT, kein Kandidat.

Ich trage keine Zeile in ANSAETZE ein (Auftrag: keine Statusdateien ändern); Vorschlag für den Abnehmer in §7.

## 7. Offen

- (Lin′_q)[c] für Primzahlen, insbesondere: Gibt es nichtlineare `(N, p^{N−2}, 3)_p`-Codes mit `N > (p+1)/2`? Gibt es überhaupt einen nicht-GA, nicht-PF Code über einem Primkörper?
- (Koh′_q) für `q = p²`.
- `q = 11`, `c_T ∈ {6, 7}`: reine Phantome in 5–6 Spalten mit `C(a, θ)`-Scheiben jenseits der Fensterform.
- Satz 4′, Lemma N, Lemma K, Satz P brauchen eine Gegenlese aus anderer Modellfamilie (insbesondere die Fallunterscheidung im Kleben und Lemma N (b) für Fasern über `c_2`).
- Vorschlag ANSAETZE: `TQ-LIN-STRICH` (aktiv): (F_q) über (Lin′_q) und Satz P; Teilzeile `TQ-UQ` (verworfen, §3).

## 8. Reproduktion

```bash
bash scripts/fernziel/lemma_z_lin_strich/run_all.sh
```

`run_all.sh` prüft `SHA256SUMS` (auch die der wiederverwendeten Ordner `lemma_z_st1q_klein/`, `lemma_z_st4/`), rechnet §3 und die beiden Fensterproben bei `q = 11` nach und vergleicht mit `output.txt` (etwa 5 min auf einem Kern, gemessen 276 s unter Nebenlast; davon etwa 4 min für die beiden SAT-Läufe). Die übrigen SAT-Läufe stehen in `suchlog.txt`. Rohausgaben (`logs/`) liegen nicht im Repo.

| Datei | Inhalt |
|---|---|
| `codes.py` | `θ_{[A,B]}`, `C(a, θ)`, `C_lang`, exakte OAs, GA-Test, F_s, PF_s (nutzt `../lemma_z_st1q_klein/geo.py` unverändert) |
| `struktur.py` | Ziel 2: Kontrollen, `C(a, θ)` bei `q = 11, 13`, GDR6, `C*`, Lemma R, PF-Klasse über `F_11` |
| `redei.py` | Rédei-Schranke erschöpfend für `p = 11, 13` |
| `probe_sat.py` | Fensterproben, freie Suche (nutzt `../lemma_z_st1q_klein/phantom_sat.py` unverändert) |
| `run_all.sh`, `output.txt`, `suchlog.txt`, `SHA256SUMS` | Reproduktion, Sollausgabe, Suchprotokoll, Prüfsummen |
