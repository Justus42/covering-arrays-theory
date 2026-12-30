Außerhalb der Stufen. Fremdgegenlese, kein Status. `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

# Gegenlese Lemma Z: Das Fenster (E) bei Korang fünf (Nachtrag 364)

30.12.2026 · Opus (Claude Code, Anthropic) · Autor der Vorlage: Astra (OpenAI), also eine andere Modellfamilie · Lesestand `main @ 1d001dc`

Gelesen:
- [`LEMMA_Z_FENSTER_E_ASTRA.md`](LEMMA_Z_FENSTER_E_ASTRA.md), vollständig;
- [THEOREMS](../THEOREMS.md) Nr. 441 (Satz E), Nr. 418, 419, 422, 435 (Zeilen);
- die eigene Gegenlese [`GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md`](GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md), §2.1 (Zielsatz (Z_E)) und §2.3 (Korang-Tabelle);
- [`LEMMA_Z_ST4_OPUS.md`](LEMMA_Z_ST4_OPUS.md) §7 (Korang-r-Lifts).

Prüfskripte: [`scripts/fernziel/gegenlese_fenster_e_opus/`](../../scripts/fernziel/gegenlese_fenster_e_opus/). Es ist eigener Code. Astras `check.py` wurde nicht benutzt, nur ihre Ausgabezahlen zum Vergleich.

Belegarten:
- **[H✓]**: Handbeweis Zeile für Zeile nachvollzogen.
- **[R]**: eigene exakte Rechnung.
- **[E]**: eigenes Argument dieser Gegenlese, ungeprüft (C).

Bezeichnungen wie bei Astra: Q = q^{q−2}, δ = |W| − q³ = c_T/q^{q−5} ≤ Cq. H_s ist die größte Zahl von Spalten**indizes** in einem linearen Unterraum der Dimension s. Für Korang fünf gilt stets H_3 ≥ 3 und H_4 ≥ 4.

---

## Teil 1. Urteil

### 1.0 Übersicht

| Nr. | Stelle | Aussage | Urteil |
|---|---|---|---|
| A1 | §1 (1) | 2P₂ = Σ_F e_F(e_F+1) ≤ C(q,2)·c_T·(1+m̄); (E) erzwingt m̄ ≥ (2/C − o(1))q | **hält** [H✓, R] |
| A2 | §2 (2) | \|U_k(b) ∩ U_h(b)\| ≤ s_{i;kh} | **hält** [H✓, R] |
| A3 | §2 (3) | a_k(b_l) ≥ m − t_{j;il} − r_{ij;kl}; K ≥ Σ_b max(a_k(b), a_l(b)) | **hält** [H✓, R] |
| A4 | §2 (L) | m̄ ≤ t̄ + r̄ + √(q²/(q−3) + q s̄), ohne Lift | **hält** [H✓, R] |
| A5 | Kopf, §2 | „separater Ausschluss nach Fasertypen“ | **hält mit Korrektur**: Es ist nur ein bedingtes Kriterium (s̄, t̄, r̄ = o(q) ⇒ kein (E)). Ohne Lift ist keine der drei Größen kontrolliert. |
| A6 | §3 Eingang, (4) | Spalten paarweise unabhängig; e_ij ≥ 0, Σ_z e_ij = δ; m_ij = max_z e_ij | **hält** [H✓, R] (für q⁴ > q³ + Cq) |
| A7 | §3.1 (5) | s̄ + t̄ ≪_C 1 + √(qH_3) | **hält** [H✓, R], mit kleiner Präzisierung |
| A8 | §3.2 (6) | Viererschnittformel; r̄ ≪_C H_4 | **hält** [H✓, R], mit expliziter Inzidenzschranke |
| A9 | Satz 1 | P₂ ≪_C qQ(H_4/q)^{1/4}; (E) scheitert für H_4 = o(q); Normkurve O_C(q^{3/4}Q) | **hält** [H✓, R]; es geht etwas schärfer (Präzisierung) |
| A10 | Satz 2 (§4) | H_3 = o(q), P₂ ≥ εqQ ⇒ q − H_4 = O_{C,ε}(√(qH_3)) | **hält** [H✓] |
| A11 | §5 | Hürde: offen sind viele Spalten in Dimension 3 oder fast alle in einer Hyperebene; ab Korang 6 reicht die Paarzählung nicht | **hält** [H✓ bzw. E] |
| A12 | §6 | W-Bau für q = 5, 7; P₂ = 46 bzw. 6909; Inzidenzgrenze 2(q−3) | **hält** [R, eigene Rechnung] |

Kein Fehler gefunden, der eine Aussage kippt. Die einzige echte Korrektur betrifft die Einordnung von (L) im Kopf (A5).

### 1.1 (1) und die Zielgröße m̄ (A1) — hält

Jedes Abstand-2-Paar liegt in genau einer Fläche. Wegen Mindestabstand 2 sind zwei verschiedene Punkte einer Fläche in beiden freien Achsen verschieden. Also 2P₂ = Σ_F m_F(m_F−1) mit m_F = e_F + 1. Je Orientierung gilt Σ_F e_F = c_T, und e_F ≤ m_ij. Daraus folgt (1).

Mit c_T ≤ CQ/q² ist P₂ ≤ (C/4)Q(1 + m̄). P₂ ≥ εqQ erzwingt also m̄ ≥ (4ε/C)q − 1, bei ε = 1/2 − o(1) genau (2/C − o(1))q. Die Kappung m_ij ≤ q − 1 folgt, weil eine Fläche eine partielle Permutation ist. [H✓; R: (1) an allen sieben Beispielen in P1]

### 1.2 Die lokale Ungleichung (L) ohne Lift (A2–A5)

**(2) — hält.** Sei α ∈ U_k(b) ∩ U_h(b). Dann gibt es zwei T-Punkte, beide mit i = α, j = b und sonst dem Restwort x:
- P mit k = p ≠ x_k und h = x_h,
- P′ mit k = x_k und h = p′ ≠ x_h.

Sie unterscheiden sich genau in k und h. Damit hat die kh-Fläche des ikh-Würfels bei j = b positiven Überschuss. Verschiedene α geben verschiedene Flächen desselben Würfels. Wesentlich ist, dass Punkte mit altem Achsenwert ausgeschlossen sind; das sagt Astra selbst. Das Argument gilt sogar für die **vollen** Mengen {α : Punkt mit k ≠ x_k}, nicht nur für die gewählten Teilmengen der Größe a_k(b). [H✓; R: in dieser stärkeren Form geprüft]

**(3) — hält.** Die Schritte im Einzelnen:
- D_b ist der Überschuss des ikl-Würfels bei j = b. Er dominiert a_k(b) und a_l(b) einzeln, weil diese die Flächen bei l = x_l bzw. k = x_k sind.
- Σ_b D_b = K_{ijkl}. Wegen Σ_b a_k(b) ≥ m folgt D_{b_l} − a_k(b_l) ≤ Σ_b (D_b − a_k(b)) ≤ K − m.
- a_l(b_l) ≥ Σ_b a_l(b) − t_{j;il} ≥ m − t_{j;il}, denn der Würfel durch F ist einer der Würfel im Maximum von t.

Die Kappungen bei q sind unschädlich, weil dann die rechte Seite negativ ist (m ≤ q − 1). Die Maximalsummenform K ≥ Σ_b max(a_k(b), a_l(b)) folgt direkt aus D_b ≥ max. [H✓; R]

**(L) — hält.** Für feste i, j, l ist n = q − 3. Mit N(α) = #{k : α ∈ U_k(b_l)} gilt:
- Σ N = A ≤ nq,
- Σ N² = A + Σ_{k≠h} |U_k ∩ U_h| ≤ A + Σ_{k≠h} s_{i;kh},
- Cauchy ergibt A²/q ≤ Σ N².

Teilen durch n² ergibt A/n ≤ √(q²/n + q·(n−1)/n·s̄_{lokal}). Zusammen mit (3), gemittelt über k, folgt die Ungleichung (L′) je Tripel (i,j,l):

  m_ij ≤ t_{j;il} + mittel_k r_{ij;kl} + √(q²/n + q s̄_{lokal}).

Bei Gleichverteilung über paarweise verschiedene Indizes sind die Tripel (i,k,h), (j,i,l) und die Quadrupel (i,j,k,l) jeweils gleichverteilt. Jensen auf die konkave Wurzel gibt (L). [H✓]

[R] Geprüft (P1): Blockierung, Mindestabstand, (2), (3), K ≥ Σ max, der Cauchy-Schritt und (L′) für **alle** geordneten Achsentupel an sieben Mengen:
- Fermat-Schichten p = 5 (196 Wörter, P₂ = 793 wie bei Astra) und p = 8 (342 393 Wörter), keine Lifts;
- Korang-5-Lifts q = 5, 7 (Normkurve), q = 7 mit H_4 = q − 1 und mit H_3 = q − 2.

Bei p = 8 sind das 13 440 Prüfungen von (2) und 1 680 von (3), alle bestanden.

**Einordnung (A5) — hält mit Korrektur.** Der Kopf sagt, (L) „liefert einen separaten Ausschluss nach Fasertypen“. §2 beweist aber nur die Implikation „s̄, t̄, r̄ = o(q) gemeinsam ⇒ kein (E)“. Ohne Lift ist keine der drei Größen kontrolliert:
- Der **mittlere** Würfelüberschuss ist c_T/q^{q−3} ≤ C/q.
- s, t und r sind aber Maxima über Würfel bzw. Viererschnitte durch die **schwersten** Flächen. Über sie sagt das Mittel nichts.

Bei kleinen q ist (L) weit von scharf: In allen gerechneten Fällen (q = 5 bis 13) ist m̄ ≤ 2, die rechte Seite aber 4,8 bis 17,4 [R]. Der Term √(q²/(q−3)) allein ist schon ≈ √q. Richtige Lesart: (L) ist ein Reduktionskriterium. Es benennt drei Größen, von denen in jeder (E)-Schicht mindestens eine Θ(q) sein muss. Ein Ausschluss ist es erst zusammen mit Schranken wie (5) und (6), die bisher nur im Lift vorliegen.

### 1.3 Der Lift (A6–A8)

**Eingang (A6) — hält.** Die Fälle im Einzelnen:
- Eine Nullspalte macht die Achse frei. Das gibt Abstand-1-Paare, ein Widerspruch zum Mindestabstand 2.
- Bei v_j = λv_i ist die ij-Fläche eine Nebenklasse der Geraden ⟨v_i⟩. Weil die übrigen Spalten zusammen mit v_i ganz 𝔽_q⁵ erzeugen, kommen alle q⁴ Nebenklassen als Flächen vor. Blockierung gibt |W| ≥ q⁴, ein Widerspruch, sobald q⁴ > q³ + Cq.
- Für kleine q fängt die Konstante in ≪_C das ab, weil trivial P₂ ≤ CqQ/4 gilt.

Bei unabhängigen v_i, v_j laufen die Flächenparameter bijektiv durch die Nebenklasse. Jede Nebenklasse kommt vor. Also ist e_F = e_ij(π_ij(Λ_rest x)), mit genau q^{q−5} Restwörtern je Nebenklasse, und es gilt (4). [H✓; R: Blockierung, Geradeneinfachheit und Σe = δ für alle Paare in P2; P₂ aus dem Quotienten gleich der direkten Zählung bei q = 5, 7]

**(5) (A7) — hält.** Für ein festes Paar k, l werden s_{i;kl} und t_{i;kl} längs affiner Geraden der Richtung π_kl(v_i) im dreidimensionalen V_kl abgelesen. Die Schritte:
- **Nullbilder:** v_i ∈ ⟨v_k, v_l⟩. Höchstens H_2 − 2 ≤ H_3 Indizes, Kosten ≤ q je Index. Präzisierung: Astra schreibt H; gemeint ist H_2 − 2, was ≤ H_3 ist.
- **Vielfachheit:** Eine projektive Richtung R hebt sich zu einem Dreierraum ⟨v_k, v_l, R̃⟩ mit höchstens H_3 Spalten.
- **u(u−1):** Es gilt u(u−1) ≤ Σ_{x≠y auf L} e(x)e(y), weil positive Punkte e ≥ 1 haben.
- **w²:** Es gilt w² ≤ (Σe)² − Σe². Das folgt aus Σe² ≤ (max e)·Σe ≤ Σe·Σe und (Σe − max)² ≤ Σe·(Σe − max).
- **Summation:** Ein Punktepaar bestimmt genau eine Gerade, also Σ_R ≤ Σ_{x≠y} e(x)e(y) ≤ δ². Mit Vielfachheit ≤ H_3 folgt Σ_i ≤ H_3δ².
- **Cauchy:** Σ_i s_i ≤ qN_0 + N_1 + δ√(N_1H_3) und Σ_i t_i ≤ qN_0 + δ√(N_1H_3). Mit δ ≤ Cq folgt (5).

[H✓; R (P2): alle vier Ungleichungen je Basispaar an elf Konfigurationen, q = 5, 7, 11, 13. Gemessen (s̄+t̄)/(1+√(qH_3)) ≤ 0,46. Die Maxima über alle Geraden im Quotienten stimmen bei q = 5, 7 exakt mit den direkten Würfelmaxima überein.]

**(6) und r̄ (A8) — hält.** Die q² Verschiebungen (c, d) treffen die affine Ebene z + ⟨π v_k, π v_l⟩ je einmal, wenn die Bilder unabhängig sind. Daraus folgt (6). Entartete Paare haben Anteil O(H_3/q), denn π v_k = 0 hat ≤ H_2 Indizes, und π v_l ∥ π v_k hat ≤ H_3 je k. Sie kosten O(H_3).

Für festes y ≠ z mit d = y − z ist die Zahl der geordneten unabhängigen Paare (k, l) mit d ∈ ⟨π v_k, π v_l⟩ explizit

  ≤ (q−3)(H_3−2) + (q−2)(H_4−3).

Begründung:
- Der erste Term zählt die k mit π v_k ∥ d (k im gehobenen Dreierraum, ohne i, j).
- Der zweite zählt die l im gehobenen Viererraum ⟨v_i, v_j, v_k, d̃⟩, ohne i, j, k.

Auf der Normkurve ist das ≤ 2q − 5. Astras schärfere Grenze 2(q−3) gilt dort ebenfalls [R: Maximum genau 2(q−3) bei q = 5, 7, 11, 13]. Mit Σ_{y≠z} e(y) ≤ δ ≤ Cq folgt r̄ ≪_C H_3 + H_4 ≪ H_4. [H✓; R: (6) als Identität für alle Paare; r aus dem Quotienten gleich dem direkten r bei q = 5, 7; gemessen r̄/H_4 ≤ 0,52]

### 1.4 Satz 1 (A9) — hält

Einsetzen von (5) und (6) in (L) ergibt

  m̄ ≪_C √(qH_3) + H_4 + √(q + q√(qH_3)) ≪ q^{3/4}H_3^{1/4} + H_4.

Wegen H_3 ≤ H_4 ≤ q ist beides ≤ q(H_4/q)^{1/4}. Mit (1) folgt P₂ ≤ (C/4)Q(1 + m̄) ≪_C qQ(H_4/q)^{1/4}. Der Summand Q wird von q^{3/4}H_4^{1/4} ≥ 1 aufgenommen. [H✓]

**Präzisierung.** Die Zwischenform P₂ ≪_C Q(q^{3/4}H_3^{1/4} + H_4) ist schärfer: H_4 geht nur linear ein, der Exponent 1/4 betrifft nur H_3. Bei H_3 = O(1) und H_4 = βq gibt sie P₂ ≪_C βqQ + q^{3/4}Q statt β^{1/4}qQ. Am Ausschluss „(E) scheitert für H_4 = o(q)“ ändert das nichts, und Satz 2 reicht ohnehin weiter.

**Normkurve.** Je fünf Spalten (1, t, t², t³, t⁴) sind nach Vandermonde unabhängig. Also H_3 = 3, H_4 = 4 und P₂ = O_C(q^{3/4}Q). [H✓; R: H_1..H_4 = 1, 2, 3, 4 durch Aufzählung aller Unterräume bei q = 5, 7, 11, 13]

### 1.5 Satz 2 (A10) — hält

Die Kette, Schritt für Schritt:

1. **Schwere Paare.** Nach (1) gilt m̄ ≥ (4ε/C)q − 1 und m_ij ≤ q. Ein Anteil ≥ 2ε/C − o(1) der Paare hat m_ij ≥ αq mit α = 2ε/C. ✓
2. **Wahl von i, j.** (5) gilt im Mittel über alle Tripel. Bedingt auf eine Paarmenge positiver Dichte bleibt das Mittel O(qu) mit u = √(H_3/q). Es gibt also i, j mit E_k t_{j;ik} + E_{k,l} s_{i;kl} = O_{C,ε}(qu). ✓
3. **Gute k.** Höchstens O(qu/α) Indizes haben t_{j;ik} > αq/4. Für die übrigen ist a_k(b_k) ≥ m − αq/4 ≥ 3αq/4. Das ist dasselbe Argument wie D_{b_l} ≥ m − t in (3). ✓
4. **Gleiche Werte.** Cauchy je Gruppe b, dann Summe über b: (3α/4)²qΣn_b² ≤ qΣn_b + Σs ≤ q² + O(q³u). Weil H_3 ≥ 3, ist u ≥ √(3/q), also q² = O(q³u). Damit gibt es O(q²u) Paare mit b_k = b_l. ✓
5. **Unabhängigkeit.** Abhängige Bilder: O(qH_3) = O(q²u²) ⊆ O(q²u). ✓
6. **Geradenbedingung.** Für die übrigen Paare gilt nach der Maximalsummenform von (3) K ≥ a_k(b_k) + a_l(b_l), also K − m ≥ αq/2. Nach (6) ist das die Masse μ auf der Verbindungsgeraden P_kP_l in PG(V_ij) ohne z. ✓
7. **Zwei Büschel.** Es gilt Σ_R μ(R) ≤ δ ≤ Cq. Schwere Punkte (μ ≥ αq/4) gibt es höchstens 4C/α, mit zusammen O(H_3/α) Indizes. Durch einen leichten Punkt P gehen höchstens 4C/α Geraden mit Masse ≥ αq/2: Außerhalb von P trägt jede ≥ αq/4, und diese Beiträge sind disjunkt. ✓
8. **Schluss.** Gewählt werden zwei leichte, verschiedene Punkte P_k, P_{k′} mit je O(qu) Ausnahmen. Das geht durch Mitteln, denn jeder Punkt trägt ≤ H_3 = o(q) Indizes. Fast alle P_l liegen dann in beiden Büscheln. Außerhalb der Verbindungsgeraden P_kP_{k′} bleiben ≤ (4C/α)² Schnittpunkte mit je ≤ H_3 Indizes. Das Urbild der Verbindungsgeraden ist ⟨v_i, v_j, v_k, v_{k′}⟩, eine Hyperebene. ✓
   - Ist die Verbindungsgerade selbst nicht in beiden Büscheln, fallen alle bis auf o(q) Indizes auf O(1) Punkte. Das widerspricht H_3 = o(q) direkt. Dieser Fall fehlt bei Astra, ist aber harmlos.
9. **Bilanz.** q − H_4 = O(qu + H_3) = O_{C,ε}(√(qH_3)), da H_3 ≤ √(qH_3). ✓

Die Konstanten hängen von C und ε ab, wie angegeben. Gebraucht werden nur (i), (ii), c_T ≤ CQ/q² und P₂ ≥ εqQ, aber weder das Matching noch eine Klassifikation von W. [H✓; nicht rechnerisch geprüft, weil asymptotisch]

### 1.6 §5 und §6 (A11, A12) — hält

**§5.** Die Hürden sind richtig benannt:
- Bei H_3 ≥ βq kommen in (5) Richtungen βq-fach vor, der Gewinn √(H_3/q) entfällt.
- Bei H_4 = q − o(q) kann die Restmasse aus (6) für fast jedes Paar auf der Verbindungsgeraden sichtbar bleiben.

Die Aussage zu Korang r ≥ 6 gilt nach Größenordnung. Bei δ ≍ q^{r−4} wird die Schranke aus (5) δ√(H/q) ≥ q^{r−9/2}√H; ab r = 6 ist das ≥ q^{3/2}, also trivial. [E]

**§6.** W = {x₀ = x₁ = 0} ∪ {(0, t, t, t, t)} ist richtig begründet:
- Transversale, weil die Minoren [[1,1],[t_i,t_j]] invertierbar sind.
- Geradeneinfach, weil x₀ = 0 jede Gerade ⟨v_i⟩ einmal trifft.
- Volle Fläche, weil (0,1,1,1,1) = v_1 − v_0.

Eigene Zählung: P₂ = 46 bzw. 6909, |W| = 129 bzw. 349, δ = 4 bzw. 6 [R]. **Ergänzung:** Der Bau funktioniert für **jede** Menge E ⊆ {x₀ = 0} ∖ U und jede Spaltenmenge mit x₀ = 1 und paarweise verschiedenem x₁. P2 und P3 benutzen diese Familie für H_4 = q − 1, H_3 = q − 2 und zufällige oder strukturierte E.

### 1.7 Offene Korang-5-Familien und (Z_E) (Schwerpunkt 4)

**Offen bleiben genau** (für Folgen q → ∞, fester Anteil β > 0):
- **(O1)** H_3 ≥ βq: viele Spalten in einem Dreierraum;
- **(O2)** H_3 = o(q) und q − H_4 = O(√(qH_3)): fast alle Spalten in einer Hyperebene, bei H_3 = O(1) bis auf O(√q).

Alles dazwischen ist geschlossen: Satz 1 für H_4 = o(q), Satz 2 für H_3 = o(q) mit H_4 ≤ (1−β)q. Die Normkurve vom Grad 4 liegt in keiner offenen Familie, sie ist ausgeschlossen. Das stimmt mit Astras Kopf überein. [H✓]

**Passt das zu (Z_E)? Ja.** (Z_E) verlangt (i) Mindestabstand ≥ 2, (ii) Blockierung, (iii) c_T ≤ 2CQ/q², (iv) M ≥ Q/(2q) und (v) P₂ ≥ qQ/4. Satz 1 und Satz 2 brauchen nur (i), (ii), (iii) (mit 2C statt C) und (v) (ε = 1/4). Sie beweisen also (Z_E) für Korang-5-Lifts außerhalb von (O1) ∪ (O2), sogar ohne (iv) und ohne die Erblichkeit aus §2.1 meiner früheren Gegenlese.

Einordnung in meine Tabelle §2.3 dort:
- Die Zeile „Korang 5: δ = Θ(q), bisher nichts“ ist jetzt bis auf (O1) und (O2) geschlossen.
- Korang-5-Lifts sind nur die Stufe (St₅) der Kette (St₄) ⇐ (St₅) ⇐ … ⇐ (St_q) = (St). Für allgemeine Schichten bleibt nur das bedingte Kriterium (L).
- (Z_E) selbst ist dadurch nicht bewiesen, aber in einer zweiten Lift-Klasse bestätigt (nach Korang 3, das außerhalb des Fensters liegt).

---

## Teil 2. Was sich ergibt (vermutet, keine Beweise)

1. **Normkurve: vermutlich P₂ = O_C(Q), also m̄ = O_C(1); der Exponent 1/4 ist ein Artefakt.** Belegt ist das, wenn W eine exakte Transversale U′ enthält (jede Nebenklasse jedes ⟨v_i,v_j⟩ genau einmal). Grund: Jeder Punkt von PG(4,q) außerhalb der Kurve liegt auf höchstens einer Sekante. Also zählt Σ_{i<j}Σ_z e(e−1) jedes geordnete Paar aus E = W ∖ U′ höchstens einmal. Daraus folgt P₂/Q ≤ (δ² + δq(q−1))/(2q³) ≤ C/2 + C²/(2q).
   - [R, P3: Sekanten-Eindeutigkeit vollständig bei q = 5, 7, 11; Schranke an 18 Konfigurationen q = 7, 11, 13 mit zufälligen E und E aus Sekantengeraden. Astras E erreicht Σe(e−1) = δ(δ−1) genau.]
   - Offen ist der Fall ohne exakte Transversale, die „reinen Phantome“. Das ist das Korang-5-Gegenstück zu Nr. 418 Lemma 8 und Nr. 435 (Korang 4, δ ≤ 1: keine reinen Phantome). Erster Test: Phantom-Suche bei q = 5, δ ≤ 4. Laut `LEMMA_Z_ST4_OPUS.md` §7.3 ist das schon bei δ = 2 nicht in Minuten entscheidbar.

2. **(O2) ist vermutlich genau Korang 4 im neuen Fenster.** Sei Y die Hyperebene und O die o(q) Achsen außerhalb. Fixiert man x_O, so ist jede Teilschicht auf den Y-Achsen ein Korang-4-Lift mit Überschuss δ_Y(z) = |W ∩ (z+Y)| − q². Es gilt Σ_z δ_Y(z) = δ ≤ Cq über q Nebenklassen, im Mittel also ≤ C. Weil H_3 = o(q), spannen die Y-Spalten Y auf, und die Blockierung vererbt sich. Paare mit einer Achse in O tragen nur o(qQ) zu P₂ bei.
   - Damit fiele (O2) unter Auftrag 1 meiner früheren Gegenlese: Korang 4, 2 ≤ δ ≤ 2C, τ_W < p/2.
   - Vorbehalt: Die δ_Y können ungleich verteilt sein, bis Cq auf wenigen Nebenklassen. Dieser Teil braucht eine eigene Gewichtung.

3. **(O1) ist vermutlich der gefährlichere Rest und der richtige Ort für eine Gegenprobe zu (Z_E).** Die Spalten in einem Dreierraum S geben Korang-3-Teilschichten mit δ_S(z) = |W ∩ (z+S)| − q, Σ_z δ_S = δ ≤ Cq über q² Nebenklassen. Fast alle Teilschichten sind also exakt, aber einzelne tragen δ_S bis Θ(q). Genau dort zeigt Nr. 422 Satz 3 (p − 2 kollineare Spalten plus 2), dass Korang 3 echte Matchings M_W = 2d trägt.
   - Vorschlag: exakte Suche nach dem größten P₂ für die Familie „q − 2 Spalten im Dreierraum plus zwei“ bei q = 7 mit c_T ≤ 2CQ/q².
   - Zufällige E geben dort nur m̄ ≈ 1,0 bis 1,3 [R, P1/P2]. Das ist kein Beleg, nur der Ausgangspunkt.

---

## Reproduktion

```
bash scripts/fernziel/gegenlese_fenster_e_opus/run_all.sh
```

Python 3.10+ mit numpy, feste Seeds, etwa 35 s. Das Skript prüft zuerst `SHA256SUMS` (Skripte und Referenz) und vergleicht dann mit `referenz.txt` (ohne Zeiten). SHA-256 von `referenz.txt`: `eb81410c7e2cba8d2f9085d6ae0eaee1a85cbc43473c3904c7aa446eedf366f3`.

| Datei | Inhalt |
|---|---|
| `schicht.py` | lineare Algebra mod q, H_s durch Aufzählung, Spaltenfamilien, W = U ∪ E, Lift als boolesches Feld, Fermat-Schichten p = 5, 8 |
| `p1_lokal.py` | §2 direkt an Punktmengen: (2), (3), K ≥ Σmax, Cauchy, (L′) je Tripel, (L); Fermat p = 5, 8 und fünf Lifts |
| `p2_quotient.py` | §3 im Quotienten: (4), (5) je Basispaar, (6) als Identität, Inzidenzschranke, (L); Abgleich mit P1 bei q = 5, 7; q = 11, 13 |
| `p3_normkurve.py` | Teil 2, Punkt 1: Sekanten-Eindeutigkeit, Schranke für Σe(e−1) und P₂/Q |

Nicht gerechnet:
- Satz 2 (asymptotisch, nur Handbeweis);
- die Phantom-Frage aus Teil 2, Punkt 1;
- eine Optimierung von P₂ in (O1) oder (O2). Die Beispiele sind Proben der Ungleichungen, keine Extremfälle.
