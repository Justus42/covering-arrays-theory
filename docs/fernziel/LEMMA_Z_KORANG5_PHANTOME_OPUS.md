Außerhalb der Stufen, ungeprüft, kein Status. `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

# Lemma Z, Korang 5: keine massiven Phantome? (Weg über (iv))

30.12.2026 · Opus (Claude Code, Anthropic) · Basis `main @ 1eba26f` (nach #888) · Auftrag: Korang 5 über (iv) schließen, d. h. τ_W = O_C(q) in jedem Korang-5-Lift mit (i)–(iii) beweisen oder widerlegen; Phantom-Test bei q = 5 (q = 7); Einschätzung der Rangabhängigkeit.

Bezug: [Gegenlese Brücke (Z_E)](GEGENLESE_BRUECKE_ZE_OPUS.md) Teil 1 §1.7 und Teil 2, Punkte 1 und 3; [Astra, Brücke](LEMMA_Z_BRUECKE_ZE_ASTRA.md) §6; THEOREMS Nr. 442, 446; [ST4](LEMMA_Z_ST4_OPUS.md) §§3–4, §7; [Phantome großer Überschuss](LEMMA_Z_GROSS_PHANTOME.md) Satz 1. Astras parallele Arbeit an (Z_E) ohne Lift-Annahme über (v) ist nicht berührt.

Skripte: [`scripts/fernziel/lemma_z_korang5_phantome/`](../../scripts/fernziel/lemma_z_korang5_phantome/).

Belegarten:
- **[H]** eigener Handbeweis, ungeprüft (keine Fremdgegenlese);
- **[R]** exakte Rechnung, Standardbibliothek;
- **[S]** Löserergebnis (CaDiCaL 1.9.5 über `python-sat`, CP-SAT 9.15), „laut Löser“;
- **[E]** Einschätzung ohne Beweis.

---

## 0. Ergebnis zuerst

**Kurz.** Die Vermutung

> **(K5)** In jedem Korang-5-Lift mit (i)–(iii) gilt τ_W ≤ K(C)·q

ist **weder bewiesen noch widerlegt**. Gezeigt ist, dass sie in dieser Form **nicht ohne ein offenes Korang-4-Problem** zu haben ist, und für welchen Teil sie gilt.

1. **Satz 1 (Reduktion auf Korang 4) [H, R].** Jeder Korang-4-Lift ist ein Korang-5-Lift desselben T mit W₅ = W₄ × 𝔽_q und δ₅ = qδ₄, und τ_{W₅} ≥ q·M_{W₄}. Also folgt aus (K5)
   > **(K4′)** jede Korang-4-Schicht mit (i)–(iii), d. h. δ₄ ≤ D = 2C, hat τ_{W₄} ≤ 2K(C).

   (K4′) ist offen. Es enthält den früheren Auftrag „τ_W < p/2 für Korang 4, 2 ≤ δ ≤ 2C“ ([Fermat-Gegenlese](GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md) §2.4, Auftrag 1) und ist unter (V_ε) aus ST4 gleichwertig mit (F₄) („jede Schicht mit festem δ ist nah“). Die Einbettung erhält die Normkurve und H₂ = 2; (K5) ist also schon im Bereich H₂ ≤ ηq, in dem (Z_E) über (v) bewiesen ist (Nr. 446), so schwer wie (F₄).
   **Folge:** Ein Abschluss von Korang 5 muss (v) mitbenutzen. Korang-4-Lifts verletzen (v) (B2 der Gegenlese), die Fassung **(K5^v)** „(i)–(iii) und (v) ⇒ τ_W = O_C(q)“ wird von Satz 1 nicht berührt.

2. **Satz 2 (Nabensatz, δ = 1) [H].** Jeder Korang r ≥ 3, H₂ = 2, q > 2. Eine Schicht mit Überschuss 1 ist nah (τ_W ≤ 1) oder ein reines Phantom mit mindestens **q − 1 Naben**; in beiden Fällen ist **τ_W ≤ q − 1**. Das ist der stärkste bewiesene Teilschritt zu (K5): τ_W = O(q) bei δ = 1, für jede Spaltenmenge ohne drei Spalten in einer Ebene. Bei H₃ = 3 ist der Konfliktgraph eines reinen Phantoms genau K_q (q Naben) oder K_{q−1} mit je einer Pendelkante (q − 1 Naben).

3. **Satz 3 (getrennte Korrekturmenge) [H].** Hat W eine Korrekturmenge P (|P| = δ, verschiedene Punkte) mit p′ − p ∉ U_ijk für alle p ≠ p′ in P und alle Tripel, so gilt τ_W ≤ |P ∩ W| + (q − 1)|P ∖ W| ≤ (q − 1)δ. Das ist O(q) nur für δ = O(1); im Fenster δ ≍ q fehlt ein Faktor q.

4. **Phantom-Test.** Der Nabensatz ist zugleich das reduzierende Lemma: Er schränkt reine Phantome bei δ = 1 auf a ∈ {q − 1, q} Naben ein.
   - **q = 5, δ = 1:** kein reines Phantom, für jede Nabenzahl a = 0, …, 5 [S, UNSAT, zusammen 157 s]. Jede Korang-5-Schicht (bei q = 5: jede Schicht überhaupt) mit Überschuss 1 ist nah.
   - **q = 7, δ = 1, Normkurve:** a = 6 und a = 7 offen (je nach 21 min abgebrochen) [S, UNKNOWN]. Zur Kontrolle von Satz 2: a = 0 (Naben fest vorgegeben) UNSAT in 68 s; a = 5 nach 300 s offen, obwohl Satz 2 es ausschließt. Das Argument von Satz 2 ist ein Schubfachschluss, und Schubfachschlüsse sind für CDCL-Löser bekanntlich schwer; der Satz ist hier also eine echte Reduktion, nicht nur eine Beschleunigung.
   - **q = 5, δ = 2, Korrekturmenge P = {0, u}, rein:** u = 0 (Doppelpunkt) und u auf einer Spaltengeraden: UNSAT (1,0 s bzw. 4,6 s). u vom Gewicht 2, 3, 4: offen nach je 240 s; Gewicht 5: offen nach 13 min. Mit Satz 3 als Zusatzbedingung (nur Gewicht 4, 5, dort ist P getrennt): Gewicht 5 und 4 offen nach je 600 s [S].
   - **q = 5, Fernschichten mit vorgegebener Symmetrie, δ ≤ 2q, CEGAR auf τ_W ≥ 13 = ⌈q²/2⌉:** mit der Gruppe der Ordnung 20 (affine Gruppe der Normkurve) fand CP-SAT in je 60 s **nicht einmal eine symmetrische Schicht** (δ = 2, 5, 10; Status ZEIT). Kein Befund.
   - Ein massives Phantom (τ_W ≥ q²/2) ist bei q = 5 in keinem gerechneten Fall aufgetreten; die Rechnungen sagen über große q nichts.

5. **Hürde (§5).** (a) Satz 1: (K5) enthält (K4′). (b) Für δ ≥ 2 gibt es im Allgemeinen keine Korrekturmenge (ST4 §8.3, q = 4). (c) Selbst mit getrennter Korrekturmenge fehlen die **Phantomkosten**: τ_W = O(q) folgte, wenn jedes reine Zentrum Überschuss Ω(q) kostet (dann gibt es O_C(1) reine Zentren). Bei δ = 1 und q = 5 kostet ein reines Zentrum mehr als 1 (Test), allgemein ist nichts bekannt.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| Satz 1: Korang-4-Lift = Korang-5-Lift mit W₄ × 𝔽_q, τ_{W₅} ≥ q·M_{W₄}; (K5) ⇒ (K4′) | [H]; [R] q = 5, 7 (Achsenstern, M_{W₅} = q·M_{W₄}, T gleich) | jede Spaltenmenge, jedes q |
| Folgerung: (K5) ⇒ (F₄) unter (V_ε) | [H] + ST4 Satz N (3) | Normkurve |
| Satz 2: δ = 1 ⇒ nah oder ≥ q − 1 Naben; τ_W ≤ q − 1 | [H]; verträglich mit [S]: q = 5, a ≤ 3 in ≤ 1,4 s UNSAT; q = 7, a = 0 UNSAT | r ≥ 3, H₂ = 2, q > 2 |
| Satz 2, Zusatz: Konfliktgraph K_q bzw. K_{q−1} + Pendel | [H] | zusätzlich H₃ = 3 |
| Satz 3: getrennte Korrekturmenge ⇒ τ_W ≤ (q − 1)δ | [H] | r ≥ 3, H₂ = 2 |
| q = 5, δ = 1: keine reinen Phantome | [S] UNSAT, alle a | q = 5 |
| q = 7, δ = 1: a = 6, 7 offen; a = 0 UNSAT | [S] | Normkurve |
| q = 5, δ = 2, P = {0, u}: rein unmöglich für u = 0 und u ∈ ⟨v_i⟩; sonst offen | [S] | q = 5 |
| (K5) für allgemeines δ ≤ Dq | **offen** | — |

---

## 1. Bezeichnungen

Wie in der [Gegenlese](GEGENLESE_BRUECKE_ZE_OPUS.md): Q = q^{q−2}, D = 2C. Ein **Korang-r-Lift** ist T = {x : Λx ∈ W}, Λ = (v₁, …, v_q), rk Λ = r, W ⊆ V = 𝔽_q^r. B_ij = ⟨v_i, v_j⟩, U_ijk = ⟨v_i, v_j, v_k⟩. H_s ist die größte Zahl von Spalten in einem linearen s-Raum.

- (i)–(iii) für T heißen für W: (G) keine Differenz zweier W-Punkte ist ein Vielfaches eines v_i (Geradeneinfachheit); (B) W trifft jede Nebenklasse jedes B_ij; |W| = q^{r−2} + δ mit 0 ≤ δ ≤ Dq^{r−4}. Für r = 5: δ ≤ Dq.
- **Konfliktgraph G_W:** w ~ w′, wenn w − w′ ∈ B_ij für ein Paar. M_W, τ_W, ν*_W sind Matching-, Überdeckungs- und gebrochene Matchingzahl.
- **Lift-Ungleichungen** (Satz A/L, jeder Korang): q^{q−r}M_W ≤ M(T) ≤ τ(T) ≤ q^{q−r}τ_W. Zusätzlich M(T) ≤ q^{q−r}ν*_W [H]: Die Translationen um ker Λ erhalten T und den Abstand und wirken transitiv auf jeder Faser; Mitteln eines gebrochenen Matchings von G_T über diese Gruppe gibt ein invariantes, also ein gehobenes gebrochenes Matching von G_W.
- (iv) M(T) ≥ Q/(2q) verlangt daher τ_W ≥ ν*_W ≥ q²/2 bei r = 5. Ein **massives Phantom** ist eine Korang-5-Schicht mit (i)–(iii) und τ_W ≥ q²/2.
- **Transversale:** unabhängige Menge der Größe q^{r−2}; W ist **nah**, wenn es eine enthält (dann τ_W = δ), sonst **fern**.
- **Korrekturmenge** P (Multimenge, |P| = δ): |W ∩ (z + B_ij)| = 1 + #(P ∩ (z + B_ij)) für alle Paare und Klassen. Bei δ = 1 existiert sie immer: P = {p₀}, p₀ = Σ_{w∈W} w (Summenpunkt, [GROSS_PHANTOME](LEMMA_Z_GROSS_PHANTOME.md) Satz 1, jeder Korang). **Rein:** P ∩ W = ∅.
- **Naben** eines Zentrums p: W-Punkte auf p + ⟨v_i⟩ ∖ {p}; wegen (G) höchstens eine je Spalte. A_p ist die Menge der Spalten mit Nabe, a = |A_p|.

---

## 2. Satz 1: Reduktion auf Korang 4

**Satz 1.** Sei u₁, …, u_q ∈ 𝔽_q⁴ eine Korang-4-Spaltenmenge und W₄ eine Korang-4-Schicht mit Überschuss δ₄. Sei φ ∈ 𝔽_q^q nicht im Zeilenraum von Λ₄ (möglich, da dieser Dimension 4 < q hat). Mit v_i = (u_i, φ_i) ∈ 𝔽_q⁵ ist Λ₅ vom Rang 5, und

  W₅ = W₄ × 𝔽_q

ist eine Korang-5-Schicht zu **demselben** T, mit δ₅ = qδ₄ und

  τ_{W₅} ≥ q·M_{W₄} ≥ (q/2)·τ_{W₄}.

*Beweis.* Λ₅x = (Λ₄x, φ·x) liegt genau dann in W₄ × 𝔽_q, wenn Λ₄x ∈ W₄. Also Λ₅⁻¹(W₅) = Λ₄⁻¹(W₄) = T. Die Eigenschaften (i)–(iii) gehören zu T, gelten also in beiden Darstellungen; |W₅| = q(q² + δ₄) = q³ + qδ₄.
Untere Schranke für M(T): Sei {w, w′} eine Kante von G_{W₄}, w − w′ = αu_i + βu_j. Wegen (G) ist αβ ≠ 0, und x ↦ x − αe_i − βe_j bildet die Faser Λ₄⁻¹(w) bijektiv auf Λ₄⁻¹(w′) ab, mit Abstand genau 2. Disjunkte Kanten geben disjunkte Fasern, also M(T) ≥ q^{q−4}M_{W₄}.
Obere Schranke: Jedes Abstand-2-Paar x, x′ von T (Achsen i, j) hat Λ₅x − Λ₅x′ ∈ B_ij ∖ 0, ist also eine Kante von G_{W₅}. Das Urbild einer Überdeckung von G_{W₅} überdeckt G_T: τ(T) ≤ q^{q−5}τ_{W₅}.
Zusammen q^{q−4}M_{W₄} ≤ M(T) ≤ τ(T) ≤ q^{q−5}τ_{W₅}. ∎

**Korollar 1.** (K5) ⇒ (K4′): Ist τ_{W₅} ≤ Kq für alle Korang-5-Lifts mit (i)–(iii), so ist τ_{W₄} ≤ 2M_{W₄} ≤ 2τ_{W₅}/q ≤ 2K für alle Korang-4-Schichten mit δ₄ ≤ D. [H]

**Bemerkungen.**
1. *Normkurve.* Für u_t = (1, t, t², t³) und φ_t = t⁴ ist (u_t, φ_t) die Normkurve in 𝔽_q⁵. Die Einbettung bleibt also innerhalb der Normkurve, mit H₂ = 2. (K5) ist schon dort, wo (Z_E) über (v) bewiesen ist, mindestens so stark wie (K4′) für die Normkurve. [H]
2. *Verhältnis zu (F₄).* (F₄) (ST4: jede Schicht mit festem δ ist nah) gibt τ_{W₄} ≤ δ₄, also (K4′). Umgekehrt hat nach ST4 Satz N (3) unter (V_ε) jede ferne Schicht M_{W₄} ≥ min(εq², ρ*)/2 → ∞; (K4′) schließt dann ferne Schichten mit δ₄ ≤ D für große q aus, das ist (F₄) für δ ≤ D. (K4′) ist auch stärker als der frühere Auftrag 1 der Fermat-Gegenlese (τ_W < p/2), der als „gegenstandslos über (v)“ zurückgestellt wurde. [H, mit ST4]
3. *Kein Widerspruch zu Nr. 446.* Korang-4-Lifts verletzen (v) für q ≥ D(D+1) (B2). Satz 1 sagt nur: **Der Weg über (iv) allein** ist mindestens so schwer wie (K4′).
4. *Monotonie.* τ_W wächst beim Hinzufügen von Punkten (induzierter Teilgraph), (B) bleibt erhalten, δ wächst um die Zahl der Punkte. Ein Gegenbeispiel zu (K4′) mit H₂(u) ≥ ηq ließe sich daher zu einem Gegenbeispiel zu (K5^v) erweitern, **falls** man Astras volle Klassen (§6 der Brücke) geradeneinfach dazulegen kann. Das ist nicht gezeigt; (G) schränkt die zulässigen Zusatzpunkte stark ein (in W₄ × 𝔽_q ist ein Punkt p nur zulässig, wenn keine Spaltengerade durch π(p) einen W₄-Punkt trägt). [E]
5. [R, `k1_reduktion.py`] Achsenstern bei q = 5, 7 (δ₄ = q − 1, M_{W₄} = q): W₅ = W₄ × 𝔽_q ist blockierend und geradeneinfach, δ₅ = qδ₄, M_{W₅} = q·M_{W₄} = q² (Blütenalgorithmus). Bei q = 5 ist T direkt auf allen 3125 Wörtern verglichen: Λ₄⁻¹(W₄) = Λ₅⁻¹(W₅), 145 Wörter.

---

## 3. Satz 2 und 3: Naben

**Satz 2 (Nabensatz).** Sei r ≥ 3, q > 2, H₂ = 2 (keine drei Spalten in einer Ebene), W eine Schicht mit Überschuss 1 und p₀ = Σ_{w∈W} w. Dann gilt:
1. Ist p₀ ∈ W, so ist W ∖ {p₀} eine Transversale und τ_W ≤ 1.
2. Ist p₀ ∉ W, so hat p₀ mindestens q − 1 Naben, und τ_W ≤ q − 1.
3. Ist zusätzlich H₃ = 3 (r ≥ 4), so ist G_W im Fall 2 der vollständige Graph auf den q Naben (τ_W = q − 1, M_W = ⌊q/2⌋) oder, bei q − 1 Naben, der vollständige Graph auf ihnen mit genau einer Pendelkante je Nabe (τ_W = M_W = q − 1).

*Beweis.* Nach Translation ist p₀ = 0. Nach dem Summenpunkt-Satz ist B_ij die einzige B_ij-Klasse mit zwei W-Punkten; alle anderen haben genau einen. (1) ist dort Teil 2. Sei 0 ∉ W und P_ij = W ∩ B_ij, |P_ij| = 2.

*Schritt 1 (Koordinaten).* Für ein Tripel i, j, k ist U_ijk dreidimensional (H₂ = 2). Schreibe x ∈ U_ijk als αv_i + βv_j + γv_k. Die Nebenklassen von B_jk in U_ijk sind die Ebenen α = c. Für c ≠ 0 ist cv_i + B_jk ≠ B_jk, enthält also **genau einen** W-Punkt. Folglich haben verschiedene W-Punkte in U_ijk verschiedene i-Koordinaten α, solange α ≠ 0.

*Schritt 2 (Werte der Ebenenpunkte).* Für j ≠ i hat ein Punkt αv_i + βv_j ∈ P_ij in jedem U_ijk dieselbe i-Koordinate α. Sei S_ij ⊆ 𝔽_q^* die Menge dieser α ≠ 0. Ein Punkt von P_ij mit α = 0 liegt auf ⟨v_j⟩ ∖ 0, ist also die Nabe von j. Umgekehrt liegt jede Nabe h_j in B_ij, also in P_ij. Zwei Punkte von P_ij mit gleichem α unterscheiden sich um ein Vielfaches von v_j, was (G) verbietet. Also |S_ij| = 2 − [j ∈ A].

*Schritt 3 (Disjunktheit).* Sei i ∉ A. Für j ≠ k (beide ≠ i) liegen P_ij und P_ik in U_ijk, und P_ij ∩ P_ik ⊆ B_ij ∩ B_ik = ⟨v_i⟩ (H₂ = 2) ist leer, da i keine Nabe hat. Nach Schritt 1 sind die i-Koordinaten aller dieser Punkte mit α ≠ 0 paarweise verschieden, also S_ij ∩ S_ik = ∅.

*Schritt 4 (Zählung).* Für i ∉ A sind die q − 1 Mengen S_ij paarweise disjunkt in 𝔽_q^*:

  Σ_{j≠i} (2 − [j ∈ A]) = 2(q − 1) − a ≤ q − 1, also a ≥ q − 1.

Gibt es also eine Spalte ohne Nabe, so haben alle anderen eine.

*Schritt 5 (Überdeckung).* Jede Konfliktkante liegt in einer doppelt getroffenen Klasse, also in einem P_ij. Bei a = q − 1 (einzige Spalte m ohne Nabe) enthält jedes P_ij eine Nabe (die von i oder j, je nachdem, welche ≠ m ist). Die q − 1 Naben überdecken also alles. Bei a = q ist P_ij = {h_i, h_j}, also G_W = K_q, und τ_W = q − 1.

*(3).* Bei H₃ = 3 ist B_ij ∩ B_kl = 0 für disjunkte Paare, und ein Punkt von P_ij, der keine Nabe ist, liegt in keinem anderen B_kl. Bei a = q − 1 ist P_im = {h_i, x_im} mit einem solchen „privaten“ Punkt x_im; die x_im sind verschieden. Das gibt K_{q−1} plus je eine Pendelkante, M_W = τ_W = q − 1. ∎

**Bemerkungen zu Satz 2.**
- H₂ = 2 ist wesentlich: Bei drei Spalten in einer Ebene B ist P_ij = W ∩ B für alle Paare in B, und Schritt 3 bricht. Im ebenen Modell des Korang 3 (H₂ groß) gibt es reine Phantome mit M_W = |D_K| bei 𝔽_s-linearem K ([GROSS_PHANTOME](LEMMA_Z_GROSS_PHANTOME.md) Satz 2, Korollar 4).
- Für r = q (Λ = id, allgemeine Schichten) ist H₂ = 2 automatisch. Satz 2 sagt dann: Jedes T mit (i), (ii) und c_T = 1 hat τ(T) ≤ q − 1.
- Satz 2 ist mit Lemma 8 aus GROSS_PHANTOME verträglich (Korang 4, Normkurve: rein ⇒ M_W ≥ ⌊q/2⌋) und verschärft es: Ein reines Phantom ist dort K_q oder K_{q−1} mit Pendeln.
- δ = 1 liegt weit unter dem Fenster (δ ≳ q). Satz 2 ist der Basisfall, nicht der Fall, auf den es ankommt.

**Satz 3 (getrennte Korrekturmenge).** Sei r ≥ 3, H₂ = 2, und W habe eine Korrekturmenge P aus δ verschiedenen Punkten mit p′ − p ∉ U_ijk für alle p ≠ p′ in P und alle Tripel. Dann gilt

  τ_W ≤ |P ∩ W| + (q − 1)·|P ∖ W| ≤ (q − 1)δ.

*Beweis.* Die Klassen mit mehr als einem W-Punkt sind die p + B_ij, p ∈ P. Wegen der Trennung (B_ij ⊆ U_ijk) enthält p + B_ij keinen weiteren P-Punkt, also genau zwei W-Punkte. Für p ∈ W überdeckt p alle Kanten dieser Klassen. Für p ∉ W wiederholt man Schritt 1–5 von Satz 2 in p + U_ijk: Die Klassen p + cv_i + B_jk, c ≠ 0, liegen in p + U_ijk und enthalten wegen der Trennung keinen P-Punkt, also genau einen W-Punkt. Daher hat p mindestens q − 1 Naben, und höchstens q − 1 Punkte überdecken die Kanten bei p. ∎

Satz 3 gibt O(q) nur für δ = O(1). Im Fenster δ ∈ [≈ q, Dq] ist (q − 1)δ von der Ordnung q², genau die Größe, die (iv) braucht. Außerdem ist die Trennung im Korang 5 selten: Die C(q, 3) Dreiräume U_ijk enthalten zusammen etwa q⁶/6 > q⁵ Vektoren, ein typischer Vektor liegt in etwa q/6 von ihnen. [E]

[R, `k2_naben.py`] Normkurve in 𝔽_q⁵ bei q = 5, 7: H₂ = 2 und H₃ = 3; an einer linearen Transversale |T ∩ (z + U_ijk)| = q für alle Tripel und Klassen; Achsenstern im Korang 5 (Nabenstern um einen Punkt r ∉ W mit q Naben, Überschuss δ = q − 1): blockierend, geradeneinfach, M_W = q, die Naben überdecken alle Kanten.

---

## 4. Phantom-Test

### 4.1 Aufwand und Reduktionen

- Volles Modell q = 5, r = 5: 3125 Variablen, 1250 Klassenbedingungen der Länge 25, 3125 Höchstens-eins-Bedingungen. ST4 §7.3: Phantom-SAT δ = 2 mit zufälligem P nach 10 min CPU offen. Ohne reduzierendes Lemma also mehr als die angesetzten 2 CPU-Stunden.
- q = 7, r = 5: 16 807 Variablen, 7203 Klassenbedingungen der Länge 49; ohne Reduktion aussichtslos.
- Schätzung vor den Läufen: Das volle Modell kostet mehr als 2 CPU-Stunden, also erst reduzieren.
- Reduktion 1 (δ = 1): Summenpunkt ⇒ P = {0} fest, nur exakte Zählbedingungen. Reduktion 2: Nabensatz ⇒ a ∈ {q − 1, q}. Satz 2 entstand erst nach den ersten Läufen bei q = 5: Die Fälle a ≤ 3 fielen in Sekunden, das legte den Schubfachschluss nahe. Zur Symmetriebrechung: bei q = 5 bilden die Spalten eine Basis, S₅ permutiert sie, also Naben o. B. d. A. auf den ersten a Spalten; bei q = 7 wirkt AGL(1, 7) linear und scharf 2-fach transitiv auf den Spalten, also o. B. d. A. die nabenlose Spalte t = 6.
- Reduktion 3 (δ = 2 mit Korrekturmenge): Lemma P (ST4 §4, jeder Korang) schält P ∩ W ab, also genügen reine Fälle; P = {0, u}, u bis auf monomiale Abbildungen bestimmt durch sein Gewicht in der Spaltenbasis (q = 5): sechs Fälle (Gewicht 0 = Doppelpunkt, 1, …, 5).
- Budget: δ = 1 bei q = 5 einige Minuten, q = 7 je 20 min, δ = 2 bei q = 5 je 4–15 min; Symmetriesuche je 60 s. Insgesamt etwa 2 CPU-Stunden.
- Tatsächlich etwa 3 CPU-Stunden auf 4 Kernen. Davon gingen etwa 0,6 h ohne gesicherte Ausgabe verloren: Die Zeitgrenze über einen Timer-Thread griff während CaDiCaL nicht, zwei Läufe endeten erst am äußeren `timeout` (Einzelheiten in `suchlog.txt`, Punkt 8).

### 4.2 Ergebnisse

| q | δ | Modell | Ergebnis | Zeit |
|---:|---:|---|---|---|
| 5 | 1 | rein, CP-SAT ohne Zusatz | offen | 300 s × 4 Threads |
| 5 | 1 | rein, a = 5 / 4 / 3 / 2 / 1 / 0 Naben (CaDiCaL) | **UNSAT** in jedem Fall | 91 / 64 / 1,4 / 0,2 / 0,4 / 0,3 s |
| 5 | 1 | rein, CP-SAT mit Symmetrie (9 Gruppen der Ordnung 2–20 aus AGL(1,5) und Skalaren) | UNSAT | < 1 s je Gruppe |
| 5 | 1 | nah (0 ∈ W zugelassen), Kontrolle des Modells | sofort lösbar | < 1 s |
| 7 | 1 | rein, Normkurve, a = 6 (o. B. d. A. Spalte t = 6 ohne Nabe) | offen | abgebrochen nach 21 min |
| 7 | 1 | rein, Normkurve, a = 7 | offen | abgebrochen nach 21 min |
| 7 | 1 | rein, Naben fest auf den Spalten 0..a−1, a = 0 / 5 (Kontrolle zu Satz 2) | UNSAT / offen | 68 s / 300 s |
| 5 | 2 | P = {0, u}, rein, Gewicht von u = 5 / 4 / 3 / 2 / 1 / 0 | offen / offen / offen / offen / **UNSAT** / **UNSAT** | ≥ 13 min / 240 / 240 / 240 / 4,6 / 1,0 s |
| 5 | 2 | wie oben mit Satz 3 (≥ 4 Naben je Zentrum), Gewicht 5 / 4 | offen / offen | 600 s / 600 s |
| 5 | 2, 5, 10 | fern mit Symmetrie (AGL(1,5), Ordnung 20), CEGAR auf τ_W ≥ 13 | ZEIT, keine symmetrische Schicht gefunden | je 60 s × 3 Threads |
| 5 | 5 | fern mit Symmetrie t ↦ t + 1 (Ordnung 5), CEGAR auf τ_W ≥ 6 | ZEIT nach 2 Runden; die zwei gefundenen Schichten hatten τ_W = 5 = δ | 60 s × 4 Threads |

Lesart:
- **q = 5, δ = 1:** Jede Schicht mit Überschuss 1 ist nah. Da bei q = 5 die Spalten eine Basis bilden, ist das eine Aussage über **alle** T ⊆ [5]⁵ mit (i), (ii) und c_T = 1. Die Fälle a ≤ 3 sind nach Satz 2 ohnehin ausgeschlossen; der Löser braucht dafür unter 2 s, für a = 4, 5 rund eine Minute.
- Die schnelle Unlösbarkeit der symmetrischen Modelle bei δ = 1 ist Teil desselben Befunds, keine eigene Aussage.
- Die Symmetriesuche bei δ ≥ 2 ist gescheitert: Mit linearer Symmetrie, die 0 fixiert, fand CP-SAT keine einzige Schicht. Translationssymmetrie ist keine Alternative: Eine Translation um u mit u ∉ ∪ B_ij macht W zu einem Korang-4-Lift (Satz 1), eine mit u ∈ B_ij erzeugt in jeder Klasse Überschuss.

---

## 5. Die genaue Hürde

1. **(K5) enthält (K4′)** (Satz 1). Wer τ_W = O(q) ohne (v) beweist, beweist (K4′) und damit (unter (V_ε)) (F₄). Die Korang-4-Frage „gibt es ferne Schichten mit festem δ?“ ist seit ST4 offen; SAT entscheidet sie bei q = 5 nur für δ ≤ 1 vollständig. Ein Abschluss von Korang 5 über (iv) muss deshalb (v) benutzen, d. h. die Fassung (K5^v) beweisen, oder Korang-5-Struktur, die Korang-4-Lifts nicht haben.
2. **Was (v) liefert und was nicht.** Unter (v) stammt ein fester Anteil von P₂ aus O_C(1) reichen Ebenen (B8), und dort gibt es Klassen mit Überschuss ≥ εq. Diese Klassen sind Cliquen in G_W und kosten in τ_W zusammen höchstens δ = O(q). (v) sagt aber nichts über die Konflikte in den übrigen Richtungen, und gerade die müssten (iv) tragen. Nach Bemerkung 4 zu Satz 1 ist (v) mit großem τ_W verträglich, sobald man volle Klassen geradeneinfach dazulegen kann. Ein Beweis von (K5^v) muss also klären, warum volle Klassen in einer reichen Ebene die übrigen Richtungen ordnen. Dafür habe ich keinen Ansatz.
3. **Phantomkosten.** Satz 2/3 zeigen, wie ein reines Zentrum aussieht: ein Nabenstern mit ≥ q − 1 Naben, lokal τ ≤ q − 1. Mit getrennter Korrekturmenge gilt τ_W ≤ (q − 1)·#{reine Zentren} + δ. τ_W = O(q) folgte, wenn jedes reine Zentrum Überschuss Ω(q) kostet, also wenn es O_C(1) reine Zentren gibt. Der Achsenstern kostet genau q − 1; ob ein reines Zentrum billiger sein kann, ist die Frage „gibt es reine Phantome mit kleinem δ?“. Bei q = 5 kostet ein reines Zentrum mehr als 1 (δ = 1 unmöglich, Test); bei δ = 2 ist das nur für zusammenfallende oder auf einer Spaltengeraden liegende Korrekturpunkte entschieden.
4. **Ohne Korrekturmenge.** Für δ ≥ 2 existiert P nicht immer (ST4 §8.3: ferne Schicht ohne Korrekturmenge bei q = 4, δ = 2). Satz 3 braucht außerdem die Trennung, die im Korang 5 untypisch ist (§3). Eine brauchbare Fassung bräuchte eine Zerlegung des Überschusses in lokale Zentren ohne Trennung; Schritt 3 von Satz 2 verträgt m „gestörte“ Paare (j, k) mit dem Verlust a ≥ q − 1 − 2m, aber die Kosten τ ≤ C(q − a, 2) + a wachsen dann quadratisch in m. [E]

---

## 6. Einschätzung: Was hängt am Rang 5? [E]

Ohne ausgeführte Beweise.

| Schritt | Rang | Bemerkung |
|---|---|---|
| Satz 1 (Reduktion) | **rangfrei** | Ein Korang-(r−1)-Lift ist ein Korang-r-Lift mit δ_r = qδ_{r−1}. Die Fassung (K_r): τ_W = O_C(q^{r−4}) impliziert (K_{r−1}). Die Kette endet unten bei (K4′). |
| Satz 2 (Nabensatz, δ = 1) | **rangfrei** (r ≥ 3) | braucht nur H₂ = 2 und den Summenpunkt; bei r = q ist H₂ = 2 automatisch |
| Satz 3 (getrennte Korrekturmenge) | rangfrei | Gilt die Trennung, so ist τ_W ≤ (q − 1)δ ≤ D·q^{r−3}, in jedem Rang bis auf den Faktor 2D die Schwelle q^{r−3}/2 von (iv). Die Trennung selbst ist im Fenster in keinem Rang typisch: Im Korang 5 decken die U_ijk den Raum etwa q/6-fach; ab r ≥ 7 ist ein einzelnes Paar generisch getrennt, aber P hat ≍ δ² ≍ q^{2r−8} Paare, von denen dann ≍ q^{r−2} ungetrennt sind. |
| Astras Paarmethode (1), Nr. 446 | **Rang 5** | lokale Schranke O(a⁻³) braucht δ ≤ Dq; ab r = 6 trivial (Gegenlese Teil 2, Punkt 2) |
| B2 (Korang ≤ 4 über (v)) | Rang ≤ 4 | m_ij ≤ δ ≤ D |
| B8 (reiche Ebenen tragen O_C(Q/q²) Matchingkanten) | rangfrei | Zahl der reichen Ebenen O(η⁻²) hängt nicht von r ab |

**Gibt es eine Fassung ohne Ranggrenze?** Die natürliche rangfreie Fassung lautet: Jede Schicht T mit (i)–(iii) hat τ(T) = O_C(Q/q²), d. h. τ(T) = O(c_T) im Fenster. (Für r = q ist τ_W = τ(T).) Sie bricht **nicht erst bei hohem Rang, sondern schon bei Korang 4**: Nach Satz 1 enthält sie (K4′), also (unter (V_ε)) die Frage nach fernen Korang-4-Schichten mit festem δ. Ein Gegenbeispiel kennt niemand. Die Baer-Familie (M = (√q + 1)c_T) liegt bei c_T = Q/q, also außerhalb von (iii).

Was eine rangfreie Fassung leisten müsste, steht in §5, Punkt 3: eine Kostenaussage für reine Zentren. Die Struktur eines reinen Zentrums (Nabenstern) ist rangfrei (Satz 2/3). Die Kostenfrage ist im Korang 4 bei festem δ die Frage (F₄), im Korang 5 bei δ ≍ q die Frage, ob Ω(q) Zentren in einem Überschuss O(q) Platz haben. Dass Satz 3 in jedem Rang bis auf den Faktor 2D an die Schwelle von (iv) heranreicht, spricht dafür, dass eine Kostenaussage der Form „ein reines Zentrum kostet Überschuss ≥ c·q^{r−4}·(Anteil)“ der richtige rangfreie Hebel wäre. Das ist eine Vermutung, kein Ergebnis.

---

## 7. Reproduktion

```
bash scripts/fernziel/lemma_z_korang5_phantome/run_all.sh          # schnell, nur Standardbibliothek
bash scripts/fernziel/lemma_z_korang5_phantome/run_all.sh --sat    # zusaetzlich SAT q = 5, delta = 1 (etwa 3 min)
```

`run_all.sh` prüft zuerst `SHA256SUMS`, führt die Kontrollen aus und vergleicht mit `referenz.txt` bzw. mit `--sat` mit `referenz_sat.txt` (beide ohne Zeiten). Die SAT-Teile brauchen `python-sat` (getestet 1.9.dev28 mit CaDiCaL 1.9.5); die CP-SAT-Skripte `ortools` (getestet 9.15). Die langen Läufe (q = 7, δ = 2, Symmetriesuche) gehören nicht zu `run_all.sh`; Aufrufe und Ausgaben in `suchlog.txt`. Gemessen: ohne `--sat` etwa 5 s, mit `--sat` 140 s. SHA-256 von `referenz_sat.txt` (Hauptergebnis q = 5, δ = 1): `47c8d9f107f6b2fd8f7d7362eb17ccfe56e7bd71e6d75d53d5f03b2b25569011`.

| Datei | Inhalt |
|---|---|
| `geo.py` | 𝔽_p^r, Normkurve, Klassenschlüssel, Spaltengeraden, Prüfung (B), (G), Konfliktgraph |
| `matching.py` | Blütenalgorithmus (aus der Gegenlese zu Nachtrag 368) |
| `k1_reduktion.py` | Satz 1: Achsenstern q = 5, 7, Hebung W₄ × 𝔽_q, M_{W₅} = q·M_{W₄}, T direkt bei q = 5 |
| `k2_naben.py` | §3: H₂, H₃ der Normkurve, Dreiraumzählung, Achsenstern im Korang 5 |
| `k3_sat_q5.py` | Phantom-Test q = 5, δ = 1, alle a, und Modellkontrolle ohne Reinheit (nur mit `--sat`) |
| `sat_d1.py` | δ = 1, rein, Nabenzahl a (CaDiCaL); Aufzählung |
| `sat_korr.py` | δ = 2, Korrekturmenge {0, u}, rein (CaDiCaL); optional Satz 3 als Zusatzbedingung, mit Prüfung der Trennung |
| `phantom_d1.py` | δ = 1, rein, CP-SAT mit Symmetriegruppe |
| `fern.py` | Fernschichten mit Symmetrie, CEGAR auf τ_W ≥ τ₀ (CP-SAT) |
| `suchlog.txt` | Aufrufe und Ausgaben aller Läufe aus §4.2 |
