Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Helium: Nachträge 267, 272 (Opus, Fable)

25.12.2026 · Helium (Google) · Lesestand `main @ 5d7fdc3` (nach Merge von `#772`) · Gebündelte Gegenlese aus einer anderen Modellfamilie als die Autoren (Claude / Opus, Fable). Bezug: [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md), Nachträge 267 und 272. Geprüft wurden die Schlüsse der angegebenen Aussagen; keine bestehenden Dateien geändert.

**Skript- und Gate-Prüfungen:** `sha256sum -c verifiers/SHA256SUMS` (3/3 OK), `git diff origin/main -- verifiers/` leer, `sha256sum -c` bestanden in `scripts/fernziel/staerke5_additiv/` und `scripts/fernziel/lemma_z_st1q_klein/`. Lokal ausgeführt: `staerke5_additiv/check_moments.py` (Lemma 1, Lemma D, Momente an `GF(9)` OK), `staerke5_additiv/detprod.py 3 c9.txt` und `5 c25.txt` (alle `{1}`), `lemma_z_st1q_klein/schranken.py` (1 997 000 Paare `4 ≤ n ≤ 2000`, `0 ≤ c ≤ n − 3`, 0 Verletzungen), sowie eigene Python-Gegenproben für Lemma WS (`F_27*` auf `F_3^3`, `h = 3`), die Bahnformel-Arithmetik in `STAERKE5_ADDITIV_FABLE.md` Zeile 70 und die Ungleichung in `LEMMA_Z_ST1Q_KLEIN_OPUS.md` Zeile 111. `satz_s_check.py achsenstern` scheiterte in dieser Umgebung am fehlenden Modul `ortools`; `run_all.sh` wurde nicht wiederholt (B-r bereits abgenommen).

---

## Teil 1 – Urteil

| Dokument (Nachtrag) | Prüfpunkt | Urteil |
|---|---|---|
| [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) (272) | Lemma 1 (verborgene Klassen sind `h`-dim. Teilräume, inkl. Bruck) | **hält** |
| [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) (272) | Lemma 2 (`(N3)` im additiven Fall) | **hält** |
| [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) (272) | Satz A25 (Befund Z25 + Lemma 2; Zusatz über Lemma Λ) | **hält** |
| [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) (272) | Lemma D (dünne Teilräume ⇔ Ergänzbarkeit) | **hält** |
| [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) (272) | Satz RA (Reduktion auf `(PE_q)`) | **hält** |
| [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) (272) | Lemma WS (optional, Wilson für Spreizmengen) | **hält** |
| [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) (272) | Lemma DT (optional, determinantales Tangentenlemma) | **hält** |
| [`LEMMA_Z_ST1Q_KLEIN_OPUS.md`](LEMMA_Z_ST1Q_KLEIN_OPUS.md) (267) | Lemma A′ (Nachbar / Schattenanzahl) | **hält** |
| [`LEMMA_Z_ST1Q_KLEIN_OPUS.md`](LEMMA_Z_ST1Q_KLEIN_OPUS.md) (267) | Lemma W (Zeugenzählung und `(S2*)`) | **hält** |
| [`LEMMA_Z_ST1Q_KLEIN_OPUS.md`](LEMMA_Z_ST1Q_KLEIN_OPUS.md) (267) | Satz S′ (volldimensional) | **hält** |
| [`LEMMA_Z_ST1Q_KLEIN_OPUS.md`](LEMMA_Z_ST1Q_KLEIN_OPUS.md) (267) | Satz N′ (nah/fern, `(V_σ)`, Einordnung zu `(St_{1/q})`) | **hält** (Präzisierung `σ ∈ ℤ` in Punkt 3) |

### 1. `docs/fernziel/STAERKE5_ADDITIV_FABLE.md` (Nachtrag 272)

1. **Lemma 1 (Zeilen 54–56): hält.**
   - MDS-Dimensionen: Aus `|C| = q^5` und Mindestabstand `d = q − 2 = (q+2) − 4` folgt, dass jedes Wort `≠ 0` höchstens vier Nullstellen hat; jede Projektion auf 5 Koordinaten ist bijektiv, daher `dim_{𝔽_p} C_S = (5 − |S|)h` für `|S| ≤ 5`. Insbesondere `dim Z_T = 2h` und `dim S_j = h` für `j ∈ J` (`|J| = q − 1`).
   - Zählung: `S_j ∩ S_{j'} = 0` für `j ≠ j'` (sonst 5 Nullstellen), also `|W_T| = (q² − 1) − (q − 1)² = 2(q − 1)`.
   - Netz und Bruck (S0): Die Nebenklassen der `S_j` bilden ein affines Netz der Ordnung `q`, Grad `q − 1`, Defizienz `2` (für `j ≠ j'` ist `Z_T = S_j ⊕ S_{j'}`). Für `q > 4` (hier ungerades `q ≥ 5`) liefert Bruck 1963, Theorem 4.3 samt Korollar (`p(1) = 4 < q`, im Repo in [`STAERKE5_DREIECK_GEGENLESE_DOT.md`](STAERKE5_DREIECK_GEGENLESE_DOT.md) §5 am Original geprüft) eine **eindeutige** Vervollständigung zu einer affinen Ebene `A(Z_T)` mit genau zwei Zusatzklassen.
   - Translationen und Unterraum: `z ↦ z + u` (`u ∈ Z_T`) erhält jede Netzklasse und wegen der Eindeutigkeit der Ergänzung die Vereinigung der beiden Zusatzklassen. Für `u ≠ 0` ist die Ordnung `p` ungerade (für `u = 0` die Identität), also bleibt jede der beiden Zusatzklassen fest (wie in Lemma Λ). Für die Gerade `ℓ` einer Zusatzklasse durch `0` und `u ∈ ℓ` enthält `ℓ + u` den Punkt `u` und liegt in derselben Parallelklasse wie `ℓ`, also `ℓ + u = ℓ`. Als nichtleere endliche Teilmenge einer abelschen Gruppe mit dieser Eigenschaft ist `ℓ` eine additive Untergruppe (Inverses wegen `0 ∈ ℓ + u`), im `𝔽_p`-Vektorraum also ein `𝔽_p`-Teilraum; `|ℓ| = q = p^h` gibt `dim ℓ = h`.
   - Ausschöpfung und Spreizung: `a_T ∩ b_T = {0}` und beide treffen kein `S_j` außerhalb `0`, also `(a_T ∪ b_T) ∖ {0} ⊆ W_T`; Gleichheit folgt aus `|·| = 2(q − 1) = |W_T|`. Jede Gerade einer Klasse `c ∈ {S_j} ∪ {a_T, b_T}` durch `u ∈ Z_T` ist `u + c`, also ist `{S_j} ∪ {a_T, b_T}` die Spreizung der Translationsebene `A(Z_T)`.
   - Redaktionell (keine Lücke): Die Voraussetzung `q ≥ 5` ungerade steht in der Übersichtstabelle (Zeile 24) und über „Bruck (S0, `q > 4`)“ im Beweis, nicht wiederholt im Lemmasatz (Zeile 54).

2. **Lemma 2 (Zeilen 58–62): hält.**
   - `L_j(c) = {z ∈ Z_T : z_j = c_j}` ist nichtleer (die Projektion `Z_T → 𝔽_q` auf `j ∈ J` hat Kern `S_j` der Dimension `h`, ist also surjektiv) und eine Gerade der sichtbaren Klasse `j`.
   - (a): Ein gemeinsamer Punkt `z ∈ Z_T` dreier Geraden `L_{j_1}(c), L_{j_2}(c), L_{j_3}(c)` ergibt für `c − z ∈ C` Nullstellen in `{X, Y, j_1, j_2, j_3}` (5 Stellen), also `c = z ∈ Z_T`, Widerspruch.
   - (b): Vorgabe von `L_1, L_2, L_3` in drei verschiedenen sichtbaren Klassen `j_1, j_2, j_3 ∈ J` plus Nullen auf `{X, Y}` legt 5 Koordinaten fest und bestimmt genau ein `c^W ∈ N_{XY}` (analog `c^X ∈ N_{YW}`, `c^Y ∈ N_{XW}`). Aus `c^W_W = 0` folgte `c^W ∈ Z_T` als gemeinsamer Punkt von `L_1, L_2, L_3`; also `c^W ∈ N_{XY} ∖ Z_T` und (a) greift. Gleichheit der Bögen von `c^W` und `c^X` bedeutete Übereinstimmung auf `J ∪ {Y}` (`|J ∪ {Y}| = q ≥ 5`), also `c^W = c^X ∈ N_{XY} ∩ N_{YW} = Z_T`, Widerspruch.
   - Entspricht dual exakt `(N3)` bzw. Satz L (c). (Für `q = 3` gibt es nur zwei sichtbare Klassen; `q ≥ 5` ist aus Lemma 1 / Tabelle Zeile 25 geerbt.)

3. **Satz A25 inkl. Zusatz (Zeilen 99–103): hält.**
   - Additiver Fall: Nach Lemma 1 (im Beweis Zeile 101 implizit mitbenutzt) liefert jeder Dreierschnitt `Z_T` eines additiven `(27, 25^5, 23)_{25}`-Codes eine Translationsebene `A(Z_T)` der Ordnung 25 (ihre Spreizung liegt über `𝔽_5`, also in `PG(3, 5)`), und `{a_T, b_T}` ist ein Paar von Parallelklassen. Nach Lemma 2 erfüllt `(A(Z_T), {a_T, b_T})` die Bedingung `(N3)`. Laut Befund Z25 (B-r) haben alle 20 nicht desarguesschen Translationsebenen der Ordnung 25 in sämtlichen 236 Paarbahnen `0` Bögen der Form mod Translationen; in `PG(2, 25)` sind alle 325 Klassenpaare eine Bahn, und jedes der 24 geprüften nicht kopunktalen Tripel liegt in genau `2 < 3` Bögen der Form (zur Widerlegung von `(N3)` würde sogar ein einziges solches Tripel genügen). Widerspruch.
   - Bahnformel-Stichprobe (Zeile 70): `|GL(4,5)| · 15600 / (806 · 625 · 480) = 7 488 000` und `451 480 · 15 500 = 6 997 940 000` rechnerisch exakt.
   - Zusatz (nichtlineare Codes, Zeile 103): Ein beliebiger `(27, 25^5, 23)_{25}`-Code hat Mindestabstand `23 = 27 − 4` und Größe `25^5`, ist also ein Index-1-`OA(25^5; 5, 27, 25)`. Ist ein Dreierschnitt `Z` nach spaltenweiser Symbolumbenennung additiv (Nebenklasse eines `𝔽_5`-Teilraums der Größe `25^2`; nach Verschiebung um eine Zeile ein Teilraum), so wirkt die additive Gruppe der Ordnung `25^2` durch spaltenweise Symbolpermutationen regulär auf den Zeilen von `Z`. Nach Lemma Λ (b, `⇐`) in [`STAERKE5_HALBKOERPER_D_OPUS.md`](STAERKE5_HALBKOERPER_D_OPUS.md) Zeile 45 (selbst nachgeprüft: elementar aus Bruck S0 für `q = 25 > 4` und ungerader Ordnung `q²`) ist `A(Z)` eine Translationsebene der Ordnung 25 (deren Translationsgruppe elementar-abelsch vom Exponenten 5 ist, also liegt `𝔽_5` im Kern und die Spreizung in `PG(3, 5)`), und `V(Z)` ist Translationspunkt von `Π(Z) = A(Z)*`. Satz L (c) (Nr. 364, B) liefert für jedes nicht kollineare sichtbare Tripel `τ` drei verschiedene Bögen der Form; dualisiert ist das genau `(N3)` für `(A(Z), {a, b})`. Widerspruch zu Befund Z25.
   - Abhängigkeit: Der Zusatz stützt sich auf Lemma Λ (C) und Satz L (c) (Nr. 364, B); der benötigte Teil (b, `⇐`) von Lemma Λ trägt.

4. **Lemma D (Zeilen 153–160): hält.**
   - `(ii) ⇒ (i)`: `dim(N/D) = h`, wähle `𝔽_p`-lineare Projektion `π: N → N/D ≅ 𝔽_q`. Codewörter `(c, π(c)) ≠ 0` haben für `c ∈ D` höchstens `1 + 1 = 2` Nullstellen (weil `D` dünn), für `c ∉ D` höchstens `2 + 0 = 2` Nullstellen (da `c ∈ N ∖ {0}` höchstens 2 Nullstellen in `I`). Also additiver `(q+1, q^3, q−1)_q`-Code; dual ergänzt `A_ω = D^⊥` den Pseudo-Bogen `𝒦_{XY}` zum Pseudo-Oval.
   - `(i) ⇒ (ii)`: Bei einer additiven Verlängerung `Ñ` von `N` ist die Projektion auf `I` ein `𝔽_p`-linearer Isomorphismus `Ñ → N` (Abstand `q − 1 > 1`) und die neue Koordinate `π` wegen MDS surjektiv (`dim ker π = 2h`). Wörter `≠ 0` in `D = ker π` haben höchstens 2 Nullstellen insgesamt, also höchstens eine in `I`.
   - `(i) ⇒ (i′)`: trivial.
   - `(iii) ⇒ (ii)`: Für `i ≠ j` ist `τ_i ∩ τ_j = {0}` (Wörter `≠ 0` in `τ_i ⊆ a_i ∪ b_i` haben Nullstellenmenge exakt `{X, Y, i}`, können also bei `j` nicht verschwinden), daher `dim(τ_i ⊕ τ_j) = 2h`.
   - `(ii) ⇒ (iii)` und Zusatz: Für jedes `l ∈ I` gilt `dim(D ∩ H_l) ≥ 2h + 2h − 3h = h`. Wörter `≠ 0` in `D ∩ H_l` haben mindestens die Nullstelle `l` und (da `D` dünn) höchstens eine Nullstelle in `I`, liegen also in `a_l ∪ b_l`. Ein Teilraum in der Vereinigung zweier Teilräume liegt in einem von beiden (Standard; gilt sogar ohne trivialen Schnitt), also `D ∩ H_l ∈ {a_l, b_l}` (und nicht beide, da `a_l ∩ b_l = 0` zeigt, dass `a_l ∪ b_l` kein Teilraum ist). Für beliebige `i ≠ j` liegt `τ_i ⊕ τ_j` (`dim 2h`) in `D` (`dim 2h`), also `D = τ_i ⊕ τ_j`.
   - `(i′) ⇒ (i)`: Für ungerades `q ≥ 5` (Tabelle Zeile 32) sichert Lemma U (Nr. 359, B) die Eindeutigkeit der **Faserzerlegung** jeder Ergänzung von `N(X, Y)` (in [`STAERKE5_DREIECK_GEGENLESE_DOT.md`](STAERKE5_DREIECK_GEGENLESE_DOT.md) Zeile 54 bestätigt). Translationen `c ↦ c + u` (`u ∈ N`) erhalten `N`, wirken spaltenweise als Permutationen und führen eine Ergänzung `ω` auf die Ergänzung `c ↦ ω(c − u)` mit Fasern `u + F` über, erhalten also die Faserzerlegung. Für die Faser `D` durch `0` gilt `D + u = D` für alle `u ∈ D`; als endliche additive Untergruppe von `N` ist `D` ein `𝔽_p`-Teilraum der Dimension `2h` (`|D| = q²`), und die Fasern sind seine Nebenklassen. Implizit (unproblematisch, aber im Beweis ein Satz ausgelassen): `D` ist dünn, weil zwei verschiedene Wörter derselben Faser einer Ergänzung auf höchstens einer Stelle von `I` übereinstimmen; Umbenennen der neuen Spalte über `N/D ≅ 𝔽_q` liefert nach `(ii) ⇒ (i)` die additive Verlängerung.

5. **Satz RA (Zeilen 166–176): hält.**
   - Ein additiver `(q+2, q^5, q−2)_q`-Code (`q = p^h ≥ 15` ungerade) ist ein Index-1-`OA(q^5; 5, q+2, q)` mit `0 ∈ C`. Für drei Spalten `X, Y, W` liefern die Symbole `(0, 0, 0)` die drei Fastebenen `N_{XY}, N_{XW}, N_{YW}`. Nach Satz S5 (Nr. 358, B) sind nicht alle drei als `OA(q^3; 3, q+1, q)` ergänzbar. Nach Lemma D `(i) ⇔ (i′)` ist also mindestens einer der drei Pseudo-Bögen `𝒦_{XY}, 𝒦_{XW}, 𝒦_{YW}` in `PG(3h−1, p)` in keinem Pseudo-Oval enthalten (Dualitätsrichtung geprüft: ergänzt ein `h`-dim. `B ⊆ N_{XY}^*` den Pseudo-Bogen zu einem Pseudo-Oval, so ist `D = B^⊥ ⊆ N_{XY}` von Dimension `2h` und wegen `(D ∩ H_i ∩ H_j)^⊥ = B + Ā_i + Ā_j = N_{XY}^*` dünn). Unter `(PE_q)` folgt der Widerspruch.
   - Redaktionell (keine Lücke in Satz RA selbst): In Zeile 176 steht „alle ungeraden `q`“; gemeint ist „alle ungeraden `q ≥ 5`“ (für `q = 3` existiert `𝔽_3^5` als `(5, 3^5, 1)_3`-Code).

6. **Lemma WS (optional, Zeilen 190–196): hält.**
   - `T(g) = ∏_{r ∈ R} λ(rg)` ist wegen `r(gg') = (rg)g' = λ(rg) λ(r(rg)g') r(r(rg)g')` und der Bijektivität von `r ↦ r(rg)` auf `R` ein Homomorphismus `GL_h(𝔽_s) → 𝔽_s^*`.
   - Die Kommutatorgruppe `[GL_h(𝔽_s), GL_h(𝔽_s)]` ist für alle ungeraden `s` (allgemein `s ≥ 3`) und alle `h ≥ 1` tatsächlich `SL_h(𝔽_s)` (auch für `(h, s) = (2, 3)`: die bekannte Ausnahme betrifft `[SL_2(3), SL_2(3)] = Q_8`, nicht `GL_2(3)`, da `[D_i(a), E_{ij}(c)] = E_{ij}((a−1)c)` für `a ∈ 𝔽_s^* ∖ {1}` alle Transvektionen als Kommutatoren erzeugt).
   - Auf `diag(a, 1, …, 1)` tragen genau die `s^{h−1}` Vektoren `r ∈ R` mit `r_1 = 1` den Faktor `a`, die übrigen `1`; wegen `a^s = a` in `𝔽_s^*` ist `T(diag(a, 1, …, 1)) = a^{s^{h−1}} = a`, also `T = det`.
   - Wegen invertierbarer Differenzen und `|Σ| = s^h − 1` ist `σ ↦ xσ` für jedes `x ≠ 0` bijektiv `Σ → 𝔽_s^h ∖ {0}`. Mit `∏_{λ ∈ 𝔽_s^*} λ = −1` (`s` ungerade) ergibt sich `∏_{v ≠ 0} λ(v) = (−1)^{|R|}` und `∏_σ det σ = (−1)^{|R|^2} = (−1)^{|R|} = (−1)^h`, da `|R| = 1 + s + … + s^{h−1} ≡ h (mod 2)`.
   - Unabhängig per Python geprüft an `𝔽_{27}^* ⊂ GL_3(𝔽_3)` (`h = 3, s = 3`): Determinantenprodukt `= 2 ≡ −1 = (−1)^3 (mod 3)`, sowie `detprod.py` auf `c9.txt` und `c25.txt` (überall `{1}`).

7. **Lemma DT (optional, Zeilen 198–204): hält.**
   - Zeilenvektor-Konvention geprüft: `B_l = {(x, xα_l, xβ_l)}` (`α_l: B_1 → B_2`, `β_l: B_1 → B_3` Isomorphismen) wird modulo `B_1` (in `B_2 ⊕ B_3`) zum Graphen von `α_l^{−1}β_l`, zyklisch modulo `B_2` (in `B_3 ⊕ B_1`) zu `β_l^{−1}` und modulo `B_3` (in `B_1 ⊕ B_2`) zu `α_l`. Das Produkt der drei Determinanten ist `1`.
   - In `M/B_1` bilden `B_3` (`∞`), `B_2` (`0`) und die `q − 3` Matrizen `α_l^{−1}β_l` eine partielle Spreizung der Defizienz `2`; nach Bruck (S0, `q > 4`) und dem Translationsargument aus Lemma 1 (ungerade Charakteristik `p`) wird sie eindeutig durch zwei `h`-dimensionale Teilräume (die beiden Tangentialräume modulo `B_1`, Graphen von Isomorphismen `τ_1, τ_1': B_2 → B_3`) vervollständigt. Dreimalige Anwendung von Lemma WS und Multiplikation ergibt `∏_{i=1}^3 det(τ_i) det(τ_i') = (−1)^{3h} = (−1)^h`. Basiswechsel `P_1, P_2, P_3` heben sich zyklisch weg.
   - Pseudo-Oval (`q + 1` Elemente, `q − 2` übrige `B_l` plus je ein Tangentialraum): analog `det τ_1 det τ_2 det τ_3 = (−1)^{3h} = (−1)^h`.
   - Redaktionell (keine Lücke): Zeile 198 wiederholt „ungerade“ nicht explizit (steht in Zeile 10 und Tabelle Zeile 36); `det(τ_1 τ_1')` meint bezüglich der festen Basen das Produkt `det(τ_1) det(τ_1')` (als abstrakte Abbildungen `B_2 → B_3` sind `τ_1, τ_1'` nicht verknüpfbar).

---

### 2. `docs/fernziel/LEMMA_Z_ST1Q_KLEIN_OPUS.md` (Nachtrag 267)

1. **Lemma A′ (Zeilen 36–38): hält.**
   - (a) Zwei Codewörter im Abstand `1` zu `e` hätten Abstand `≤ 2 < 3`, gegen den Mindestabstand von `C_0`.
   - (b) Aus `r = sh_I(e) = sh_{I'}(e)` folgt `r ∈ F_I(e) ∩ F_{I'}(e) = F_{I ∩ I'}(e)`. Für `I ≠ I'` ist `|I ∩ I'| ∈ {0, 1}`; wegen `r ≠ e` ist `I ∩ I' = ∅` unmöglich, also `I ∩ I' = {i}` und `r` unterscheidet sich von `e` genau in `i`. Umgekehrt liefert ein `r` im Abstand `1` mit Abweichung `i` den gemeinsamen Schatten für alle `n − 1` Paare `I ∋ i`.
   - (c) Ohne Abstand-1-Nachbar sind alle `C(n, 2)` Schatten verschieden. Mit eindeutigem Nachbar `r` (Abweichung `i`) geben die `n − 1` Paare `I ∋ i` den Schatten `r`, kein Paar `J ∌ i` kann Schatten `r` haben (wegen `r_i ≠ e_i`), und je zwei verschiedene Paare `J, J' ∌ i` haben nach (b) und (a) verschiedene Schatten. Insgesamt `1 + C(n−1, 2)`.

2. **Lemma W (Zeilen 48–56): hält.**
   - (a) Da `C_0` exakt ist und `r ∈ R = C_0 ∖ T`, trifft jede Fläche `F_I(r)` die Schicht `T` ausschließlich in `E`. Die Menge `W_1(r) = {e ∈ E : d(e, r) = 1}` hat nach Definition von `A_r` Größe `≥ a_r`. Keine der `C(n − a_r, 2)` Flächen `F_I(r)` mit `I ∩ A_r = ∅` wird von `W_1(r)` getroffen; jede braucht ein Wort aus `W_2(r) = {e ∈ E : d(e, r) = 2}`, und jedes Wort aus `W_2(r)` trifft genau eine Fläche `F_I(r)`. Also `|W(r)| = |W_1(r)| + |W_2(r)| ≥ a_r + C(n − a_r, 2)` (stimmt auch in den Randfällen `a_r ∈ {n − 1, n}`, wo `C(n − a_r, 2) = 0 = (n − a_r)(n − a_r − 1)/2`).
   - (b) Nach Lemma A′ (a) sind die Mengen `W_1(r)` paarweise disjunkt in `E`, also `∑_r a_r ≤ ∑_r |W_1(r)| ≤ |E|`.
   - (c) Doppeltes Zählen: Jedes `r ∈ R` mit `d(e, r) ≤ 2` ist ein Schatten von `e`; davon gibt es nach Lemma A′ (c) höchstens `C(n, 2)` und trivialerweise höchstens `|R| = ρ`.
   - Übergang zu `(S2*)`: Für `f(a) = a + (n − a)(n − a − 1)/2` gilt `f'(a) = a − (n − 3/2)` und `f''(a) = 1 > 0`. Daher ist `g(a) := f(min(a, n − 3/2))` auf ganz `ℝ` konvex, monoton fallend und erfüllt `g(a) ≤ f(a)` für alle `a ∈ ℝ` (deckt damit auch `a_r ∈ {n − 1, n}` sauber ab). Jensen und `ā ≤ (ρ + c)/ρ` liefern `(S2*)`.

3. **Satz S′ (Zeilen 58–69): hält.**
   - `(S1)` (Zeile 46) hält: Hat `e ∈ E` einen Nachbarn `r_0 ∈ R` im Abstand `1`, liegen höchstens `(n − 1) + (ρ − 1) = ρ + n − 2` Paare `(r, I)` mit `r ∈ R, e ∈ F_I(r)` vor; sonst höchstens `ρ < ρ + n − 2` (`n ≥ 4`). Damit `(ρ + c)(ρ + n − 2) ≥ ρ C(n, 2)`, äquivalent `ρ² − Bρ + D ≥ 0` mit `B = (n² − 3n + 4)/2 − c`, `D = c(n − 2)`.
   - Diskriminante: Da `B ≥ (n² − 5n + 10)/2 > 0`, fällt `B² − 4D` in `c`; am Rand `c = n − 3` ergibt die exakte Umformung `4(B² − 4D) = (n² − 5n + 10)² − 16(n² − 5n + 6) = (n² − 5n + 2)² ≥ 1` für alle `n ≥ 4`.
   - Untere Wurzel: `ρ_− = 2D / (B + √(B² − 4D)) ≤ 2D/B ≤ 4(n² − 5n + 6)/(n² − 5n + 10) < 4` für alle `n ≥ 4` und `0 ≤ c ≤ n − 3` (auch für `c = 0`, wo `ρ_− = 0`).
   - Ausschluss von `ρ ∈ {1, 2, 3}` über `(S2*)`:
     - `ρ = 1`: `a = 1 + c ≤ n − 2 < n − 3/2`, `f(a) − a = C(n − 1 − c, 2) ≥ C(2, 2) = 1 > 0`.
     - `ρ = 2`: `a = (2 + c)/2 ≤ (n − 1)/2 < n − 3/2`, `f(a) − 2a` ist fallend auf `a ≤ n − 1/2` und am Rand gleich `(n+1)(n−1)/8 − (n−1)/2 = (n−1)(n−3)/8 > 0` für alle `n ≥ 4`.
     - `ρ = 3`: `a = (3 + c)/3 ≤ n/3 < n − 3/2`, `f(a) − 3a = (n−a)(n−a−1)/2 − 2a` ist fallend auf `a ≤ n − 1/2` und am Rand gleich `n(2n−3)/9 − 2n/3 = n(2n−9)/9 > 0` für alle `n ≥ 5`. Für `n = 4` (`c ≤ 1`) ergibt `(S1)` direkt `ρ_− = 0` (`c = 0`) bzw. `ρ_− = 1` (`c = 1`), also `ρ_− ≤ 1`.
   - Schranke: `ρ_+ = B − ρ_− > B − 4 = (n − 4)(n + 1)/2 − c = n²/2 − 3n/2 − 2 − c`, und für festes `c` ist `0 ≤ ρ_− ≤ 2D/B = O(c/n)`. Exakt per `schranken.py` nachgeprüft (`4 ≤ n ≤ 2000`, `0 ≤ c ≤ n − 3`, 0 Verletzungen).
   - Nebenprüfung Schärfe (Zeile 71, Achsenstern): `M = n − 1` gilt für `n ≥ 4` allgemein nach Hall (jeder der `n − 1` Arme `x_i` hat `C(n−1, 2) ≥ 3` Abstand-2-Nachbarn in `C_0 ∖ {r}`, jedes `r' ∈ C_0 ∖ {r}` im Abstand `3` zu `r` trifft höchstens `3` Arme; `τ ≤ n − 1` ist trivial).

4. **Satz N′ (Zeilen 101–111): hält (mit Präzisierung zu `σ ∈ ℤ` in Punkt 3).**
   - Punkt 1: Ist `C_0 ⊆ T`, so ist `C_0` konfliktfrei, also `E = T ∖ C_0` eine Knotenüberdeckung, daher `M ≤ τ ≤ |E| = c`.
   - Punkt 2: Für eine kleinste Knotenüberdeckung `K` gilt `|K| = τ ≤ 2M`, `I = T ∖ K` ist konfliktfrei (partielles OA) und hat Defekt `q^{n−2} − |I| = τ − c ≤ 2M − c`. Läge `I` in einem exakten OA `C_1`, so wäre `|C_1 ∖ T| ≤ |C_1 ∖ I| ≤ 2M − c < ρ_+`, nach Satz S′ (mit den geerbten Voraussetzungen `n ≥ 4`, `0 ≤ c ≤ n − 3`) also `C_1 ⊆ T`, Widerspruch zu fern.
   - Punkt 3 (**kleine Präzisierung, Zeile 104**): Wäre `M < min(σ + 1 + c, ρ_+ + c)/2`, so folgt `2M − c < σ + 1`. Der Schluss auf `2M − c ≤ σ` (Anwendung von `(V_σ)` auf `I` aus Punkt 2) verlangt **`σ ∈ ℤ`**. Für allgemeines reelles `σ` wäre `min(σ + 1 + c, ρ_+ + c)/2` falsch (z. B. `σ = 2{,}5`, `c = 1`, `M = 2` gibt `2M − c = 3 > σ` bei `M < (σ + 1 + c)/2 = 2{,}25`) und müsste `min(⌊σ⌋ + 1 + c, ρ_+ + c)/2` oder `min(σ + c, ρ_+ + c)/2` lauten. In der Einordnung zu `(St_{1/q})` (Zeile 111) wird genau `min(σ + c, ρ_+ + c)/2` verwendet, sodass dort auch für reelles `σ` alles stimmt; die dortige Ungleichung `(q² − 3q − 4)/4 ≥ q(q − 3)/7` (`⟺ 3q² − 9q − 28 ≥ 0`) gilt für alle `q ≥ 5` (bei `q = 5`: `2 > 0`).
   - Ebenfalls mitgeprüft (Hilfsaussagen in §3): Lemma N0 hält; in Folgerung (i) (Zeile 95) bedeutet „unterscheiden sich in mindestens `2^{n−2}` Wörtern“ präzise `|C_0 ∖ C_1| = |C_1 ∖ C_0| ≥ 2^{n−2}` (da Lemma N0 für `k = 2` `|C_0 △ C_1| ≥ 2^{n−1}` gibt), was zu Lemma E′ und Zeile 112 passt.

---

## Teil 2 – Was sich ergibt

1. **Vermutet (`STAERKE5-ADDITIV`, `(Z_2)` und Lemma DT):** Da Lemma 1, Lemma 2 und Lemma D ohne jede Ausnahmebehandlung tragen, dürfte der nächste substanzielle Angriff auf den additiven Fall `h = 2` (`q = p²`, `p` ungerade) die duale Umformulierung von `(Z_2)` als Aussage über `p² − 1` Geraden in `PG(4, p)` sein; die Holonomie-Sicht hinter Lemma DT deutet darauf hin, dass dafür eine Bedingung an eine konsistente Tangentenwahl statt nur an Determinantenprodukte nötig ist.
2. **Vermutet (`STAERKE5-ADDITIV`, Reichweite des Zusatzes zu Satz A25):** Weil der Zusatz zu Satz A25 vom gesamten Code nur voraussetzt, dass *ein* Dreierschnitt `Z` nach Umbenennung additiv ist, könnte eine Übertragung von Befund Z25/Z27 auf „fast additive“ oder stark symmetrische Dreierschnitte (bzw. auf Nicht-Translationslagen wie `(L_T)` in `tw27`) weitere nichtlineare Codes ohne Lokalform-Vollprüfung treffen.
3. **Vermutet (`LEMMA-Z-ST1Q`, Bemerkung 2.5 und Faserlinearität nach Nachtrag 273):** Da Lemma W und Satz S′ außer `(S1)` nur die Schnittregel der Koordinatenflächen und die Eindeutigkeit der getroffenen Fläche im Abstand `2` benötigen, dürfte Bemerkung 2.5 die Lücke in Nr. 392 im W-Rahmen tatsächlich bis `δ ≤ q − 3` schließen; nach der Widerlegung von `(Lin_q)` ab `q = 11` (Nachtrag 273, faserlineare Gegenbeispiele) bleibt für `(F_q)` die Kombination von Satz N′ mit einer faserlinearen Fassung von Satz F (`(Fib_q)`/`(Koh_q)`) der naheliegende offene Hebel.
