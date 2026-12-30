Außerhalb der Stufen. Fremdgegenlese, kein Status. `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

# Gegenlese Lemma Z: Brücke (Z_E) bei Korang fünf (Nachtrag 368)

30.12.2026 · Opus (Claude Code, Anthropic) · Autor der Vorlage: Astra (OpenAI), also eine andere Modellfamilie · Lesestand `main @ 8a556f5`

Gelesen:
- [`LEMMA_Z_BRUECKE_ZE_ASTRA.md`](LEMMA_Z_BRUECKE_ZE_ASTRA.md), vollständig, und Astras `check.py`;
- [THEOREMS](../THEOREMS.md) Nr. 417–444 (Zeilen);
- [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), Nachträge 360–371;
- die eigenen Gegenlesen [`GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md`](GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md) (§2.1 (Z_E), §2.3 Korang-Tabelle, §2.4 Aufträge) und [`GEGENLESE_FENSTER_E_OPUS.md`](GEGENLESE_FENSTER_E_OPUS.md) (§1.7, Teil 2);
- [`LEMMA_Z_ST4_OPUS.md`](LEMMA_Z_ST4_OPUS.md) §7 (Korang-r-Lifts).

Prüfskripte: [`scripts/fernziel/gegenlese_bruecke_ze_opus/`](../../scripts/fernziel/gegenlese_bruecke_ze_opus/). Es ist eigener Code. Astras Skript habe ich nur laufen lassen (Ausgabe gleich ihrer `reference.txt`) und ihre Zahlen zum Vergleich benutzt. `matching.py` stammt aus meiner Gegenlese zu Nachtrag 357.

Belegarten:
- **[H✓]**: Handbeweis Zeile für Zeile nachvollzogen.
- **[R]**: eigene exakte Rechnung.
- **[E]**: eigenes Argument dieser Gegenlese, ungeprüft (C).

Bezeichnungen wie bei Astra: Q = q^{q−2}, D = 2C, (Z_E) mit (i) Mindestabstand ≥ 2, (ii) Blockierung, (iii) c_T ≤ 2CQ/q², (iv) M ≥ Q/(2q), (v) P₂ ≥ qQ/4. Ein Korang-r-Lift ist T = {x : Λx ∈ W}, rk Λ = r, W ⊆ V = 𝔽_q^r, nach beliebiger Umbenennung je Achse. H_s ist die größte Zahl von Spalten in einem linearen s-Raum.

---

## Teil 1. Urteil

### 1.0 Übersicht

| Nr. | Stelle | Aussage | Urteil |
|---|---|---|---|
| B1 | §1 | Paare unabhängig; 0 ≤ e_ij ≤ q − 1, Σ_z e_ij = δ; Identität und Schranke (2) | **hält** [H✓, R] |
| B2 | §1 | Korang r ≤ 4: m_ij ≤ δ ≤ D, also (Z_E) ohne Spaltenbedingung | **hält** [H✓, R]. Die Schwelle ist explizit q ≥ D(D+1); es scheitert schon (v) allein. |
| B3 | §2 | lokale Schranke: O(a⁻³) schwere Ebenen je Dreiraum durch v_i | **hält** [H✓, R in Zählform] |
| B4 | §3 | Hilfsrichtung: ≤ 2D/a Geraden, O(a⁻⁵) Ausnahmen | **hält** [H✓, R] |
| B5 | §3 | gemeinsamer Punkt für ≫ a³d Geraden (zwei Spalten, windschiefer Fall mit Außenrichtung) | **hält** [H✓]; im schneidenden Fall sogar ≫ a²d |
| B6 | §4 | Symbolüberschneidung, Umkehrzählung O(a⁻¹⁰) Zentren je Paar, (3) | **hält** [H✓, R] |
| B7 | §5 | Anteil schwerer Paare O(a⁻⁹√(H₂/q)); (1) P₂ ≪_C qQ(H₂/q)^{1/20}; H₂ ≤ η(C)q reicht | **hält** [H✓] |
| B8 | §5 | reiche Ebenen: O_C(1) Stück, zusammen O_C(Q/q²) Matchingkanten | **hält** [H✓] |
| B9 | §6 | Grenzbeispiel erfüllt (i)–(iii), (v), nicht (iv) | **hält** [H✓, R: q = 5, 7, 11, 13]; (v) gilt ab q = 11, bei q = 5, 7 noch nicht |
| B10 | §7 | Kontrollzahlen 98, 452, 3692 und 48, 180, 900 | **hält** [R, eigener Code] |
| B11 | Kopf | „Korang fünf mit vielen Spalten in Dimension zwei bleibt offen“ | **hält**. Dazu eine Ergänzung: Ab Korang 6 reicht H₂ = o(q) nicht mehr (Teil 2, Punkt 2). |

Kein Fehler gefunden, der eine Aussage kippt. B2 ist stärker, als der Kopf der Vorlage es betont. Daraus folgt eine **Korrektur an meiner eigenen früheren Gegenlese** (§1.1 unten).

### 1.1 §1 Überschüsse und Korang ≤ 4 (B1, B2) — hält

**Eingang (B1).** Die einzelnen Schritte:
- Nullspalten geben Abstand-1-Paare.
- Bei v_j ∥ v_i ist die ij-Fläche eine Nebenklasse von ⟨v_i⟩. Die übrigen Spalten erzeugen zusammen mit v_i ganz V, also kommt jede der q^{r−1} Nebenklassen vor. Blockierung gibt |W| ≥ q^{r−1} > q^{r−2} + δ.
- Bei unabhängigen v_i, v_j erzeugen die übrigen Spalten V/B_ij. Jede Klasse z + B_ij kommt also bei genau q^{q−r} Restwörtern vor.
- Eine Fläche ist eine partielle Permutation: Zwei W-Punkte derselben Klasse mit gleicher i-Koordinate unterscheiden sich um ein Vielfaches von v_j, also Abstand 1. Daher 1 + e ≤ q.
- Jedes Abstand-2-Paar liegt in genau einer Fläche. Damit ist 2P₂ = q^{q−r} Σ_{i<j} Σ_z e(1+e), und mit e ≤ m_ij und Σ_z e = δ folgt (2).

[H✓; R: (2) als Identität gegen volle Aufzählung von T bei q = 5 in k1, Blockierung und Σe = δ für alle Paare in k1–k4]

**Korang ≤ 4 (B2).** Aus c_T = δq^{q−r} ≤ DQ/q² folgt δ ≤ Dq^{r−4}.
- r ≤ 3: δ < 1, also c_T = 0 und P₂ = 0.
- r = 4: δ ≤ D, also m_ij ≤ δ ≤ D. Aus (2) folgt

  2P₂ ≤ c_T·C(q,2)·(1 + D) < D(D+1)Q/2, also P₂ < D(D+1)Q/4.

(v) verlangt P₂ ≥ qQ/4. Für **q ≥ D(D+1) = 2C(2C+1)** (bei C = 4: q ≥ 72) gibt es also keinen Korang-≤4-Lift mit (i)–(iii) und (v). Gebraucht werden weder (iv) noch eine Bedingung an die Spalten noch die Primzahleigenschaft. Die Antwort auf Schwerpunkt 1 ist also **ja**: (Z_E) gilt für alle Lifts von Korang ≤ 4. [H✓]

[R, k1] Normkurve und entartete Spaltenmenge (q − 2 Spalten in einer Ebene), q = 5, 7, 11, δ = 1, 2, 4, Zusatzpunkte zufällig oder in einer Klasse konzentriert:
- Überall gilt m_max ≤ δ, (2) und die Schranke mit C(q,2)(1+δ).
- Bei q = 5 stimmt P₂ mit der direkten Zählung auf T überein.
- P₂/(qQ) liegt zwischen 0,04 und 0,46. Das ist mit der Schwelle verträglich, weil dort q < D(D+1) ist.

**Korrektur an meiner früheren Gegenlese.** In [`GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md`](GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md) §2.3 steht für Korang 4: „δ ∈ [2, 2C] … offen ist (St\*) für Korang 4 bei 2 ≤ δ ≤ 2C mit τ_W < q/2“. Daraus folgte dort Auftrag 1 (§2.4). Das war falsch eingeordnet: Ich habe nur (iv) geprüft und übersehen, dass (v) Korang 4 schon allein ausschließt. Auftrag 1 ist für Lemma Z über (Z_E) **gegenstandslos**. Ebenso ist Teil 2, Punkt 2 meiner Gegenlese [`GEGENLESE_FENSTER_E_OPUS.md`](GEGENLESE_FENSTER_E_OPUS.md) erledigt („(O2) ist vermutlich Korang 4“): (O2) hat H₂ ≤ H₃ = o(q) und fällt direkt unter (1).

**Was dadurch für Lemma Z über (Z_E) entbehrlich wird.**

| Nr. | Inhalt | für (Z_E) |
|---|---|---|
| 418 | Korang-3-Teil (Satz A, C, D, E/E1, G, Satz 1, 2, Kor. 2a, Satz 3/Kor. 4 Baer, Lemma 6/Satz 6, Satz 7) | entbehrlich (schon seit Nachtrag 367: Korang 3 liegt außerhalb des Fensters) |
| 418 | Lemma 8 (Korang 4, Normkurve, δ = 1) | **jetzt** entbehrlich |
| 419 | ebenes Modell (Korang 3); Normkurventeil (Korang 4) | entbehrlich |
| 422, 423, 426, 431, 443 | (St\*) im Raummodell, Korang 3, bis zum Endkern | entbehrlich |
| 435, 444 | Korang 4, Satz H (δ ≤ 1, jeder p-Bogen), δ = 2 | **jetzt** entbehrlich |
| 433, 434 | Teilmengen paralleler Blätter (keine vollen Lifts) | **nicht** berührt, §1 greift nicht |
| 436, 437 | Blattmodell, Benennung (keine Lifts) | **nicht** berührt |
| 420, 421, 424, 425, 427–430, 432 | MDS p = 11, Stärke 5 | anderes Programm |

**Wofür die Korang-3/4-Sätze nötig bleiben.**
1. **Route A ohne Geradeneinfachheit.** (Z_E) ⇒ Lemma Z gilt nur für geradeneinfache Arrays (Nr. 441; meine Präzisierung (i) in §1.6 der Fermat-Gegenlese). Route A (Nr. 417) braucht nur Duplikatfreiheit. Dort liegen die Korang-3/4-Lifts im alten Fenster ηQ/q³ ≤ c ≤ KQ/q, und alle genannten Sätze sind Teil der gemittelten Fassung von (St\*).
2. **Eigenständige Sätze.** Nr. 435 als Codeaussage (translationsinvariante MDS-Codes sind affin), Satz N (jeder p-Bogen in PG(3,p) ist die Normkurve) und die Baer-Familie als Beispiel mit M/c_T ~ √q behalten ihren Wert.
3. **Mögliche Rückkehr als lokale Modelle.** Im offenen Fall H₂ ≥ ηq (Korang 5) sind die Teilschichten auf den Spalten einer reichen Ebene Korang-2-Lifts. Nr. 422 Satz 3 („p − 2 kollinear plus 2“) ist genau die Korang-3-Fassung von Astras §6. Das ist vermutet, siehe Teil 2, Punkt 3.

### 1.2 §2 Schwere Richtungen, lokale Schranke (B3) — hält

**Vorbemerkung.** e_ij hängt nur von der Ebene B_ij ab, nicht von den Spalten darin. „Schwer“ ist also eine Eigenschaft der **Ebene**. Das ist für die Zählung „verschiedener schwerer Ebenen“ wesentlich und stimmt.

**Lokale Schranke.** Die Schritte:
- Sei U ein Dreiraum durch v_i und B ⊂ U eine schwere Ebene durch v_i. Jede U-Klasse zerfällt in q B-Klassen, jede ist blockiert. Also hat die U-Klasse q + b W-Punkte mit b ≥ 0, und Σb = δ.
- Eine Zeugenfläche mit e ≥ aq liegt in einer Klasse mit b ≥ aq.
- Zwei Zeugenflächen verschiedener Ebenen B, B′ ⊂ U durch v_i schneiden sich in einer affinen Geraden der Richtung v_i oder gar nicht. Eine solche Gerade trägt höchstens einen W-Punkt, sonst entstünde Abstand 1.
- Also sind die ungeordneten W-Paare der Zeugenflächen disjunkt. Je Klasse gibt es höchstens C(q+b,2)/C(1+aq,2) ≤ (q+b)²/(aq)² Zeugenflächen.
- Summiert: Σ_{b≥aq}(q+b)² ≤ (q+δ)(1+1/a)δ ≤ 2D(1+D)q²/a. Das ergibt höchstens 2D(1+D)a⁻³ Ebenen.

[H✓; R, k2 (L2): die Zählform #{Ebenen in U durch v_i mit m ≥ s} ≤ Σ_{b≥s} C(q+b,2)/C(1+s,2) für **jede** Schwelle s, alle i und alle Dreiräume. Vier Familien bei q = 5, 7: Normkurve und §6-Spalten, jeweils mit zufälligem E; Astras Sternfamilie; §6 selbst. Insgesamt 2 388 Prüfungen, alle bestanden.]

### 1.3 §3 Gemeinsame Gerade (B4, B5) — hält

**Hilfsrichtung (B4).** Die Schritte:
- W projiziert injektiv nach A = V/⟨v_i⟩, weil jede i-Gerade höchstens einen W-Punkt trägt.
- Geraden der Richtung u_k in A sind B_ik-Klassen. Wegen Σe_ik = δ ≤ Dq gibt es höchstens 2D/a mit e ≥ aq/2.
- Höchstens ein Vertreter j hat u_j ∥ u_k, denn die Ebenen B_ij sind verschieden.
- Für die übrigen ist E_j = L_j + ⟨u_k⟩ das Bild einer U-Klasse mit U = ⟨v_i, v_j, v_k⟩. Ihre q Parallelen zu L_j sind blockiert, also |X ∩ E_j| ≥ q + aq und S = Σ e_ik ≥ aq über die q k-Parallelen.
- Jede k-Parallele in E_j trifft L_j. Ohne Treffer ist also jeder Eintrag < aq/2 ≤ S/2, und S² − Σe² ≥ S²/2.
- Verschiedene Bildgeraden in A/⟨u_k⟩ verbrauchen disjunkte geordnete Punktepaare. Daher gibt es höchstens 2δ²/(aq)² = 2D²/a² schlechte Bildrichtungen.
- Jede schlechte Bildrichtung entspricht einem Dreiraum ⟨v_i, v_k, v_j⟩. Nach §2 gehören zu ihr O(a⁻³) Vertreter. Insgesamt O(a⁻⁵) + 1 Ausnahmen.

[H✓; R, k2 (L3): für alle i, j, alle Flächen mit e ≥ 1 und alle k mit v_k ∉ B_ij gilt: q getroffene k-Parallelen, S = |W ∩ U-Klasse| − q ≥ e, und bei max e < S/2 die Paarsumme ≥ S²/2. 33 834 Prüfungen.]

**Gemeinsamer Punkt (B5).** Die Schritte:
- Bei d ≥ Ka⁻⁷ treffen mindestens d/2 Geraden L_j beide Familien (k, h mit unabhängigen Bildern). Ein Paar von Hilfsgeraden trifft ≥ a²d/(8D²) davon.
- **Schneidend:** Eine gemeinsame Treffgerade geht durch den Schnittpunkt oder liegt in der Verbindungsebene. Letztere hat Richtungsraum ⟨u_k, u_h⟩, also kommen nach §2 nur O(a⁻³) Ebenen B_ij in Frage, je eine pro Vertreter. Es bleiben ≫ a²d durch einen Punkt, mehr als behauptet.
- **Windschief:** Jede gemeinsame Treffgerade liegt in der affinen Hülle Σ (Dimension 3, eine Hyperebene in A). Weil das Bild aller Spalten A erzeugt (Rang 5), gibt es eine Spalte g mit u_g außerhalb des Richtungsraums von Σ. Jede g-Gerade schneidet Σ in genau einem Punkt. Nach Abzug von O(a⁻⁵) und Schubfach über 2D/a Hilfsgeraden laufen ≫ a³d der L_j durch diesen Punkt.
- Das Urbild des Punkts ist eine i-Gerade z + ⟨v_i⟩. Jede Zeugenfläche ist das volle Urbild ihrer Geraden L_j, enthält also z + ⟨v_i⟩.

Das ist der neue Schritt, und er ist richtig. Er ersetzt die verschiedenen Restwörter der Flächen durch eine gemeinsame affine Gerade. [H✓]

### 1.4 §4 Symbolüberschneidung und Umkehrzählung (B6) — hält

Die Schritte:
- |U_j| ≥ aq: Die Fläche hat ≥ 1 + aq W-Punkte, höchstens einer auf der gemeinsamen Geraden (t = 0), und verschiedene Punkte haben verschiedene b (Geradeneinfachheit).
- Gemeinsames b ⇒ w = z + bv_i + tv_j und w′ = z + bv_i + t′v_l, w ≠ w′, w − w′ ∈ B_jl. Die Klasse hat also e_jl ≥ 1. Weil v_i ∉ B_jl, ist b ↦ Klasse injektiv, und die Klassen liegen auf der Geraden durch π_jl(z) mit Richtung π_jl(v_i).
- Cauchy: Σ_{j≠l}|U_j ∩ U_l| ≥ a²m²q − mq. Wegen m ≫ a³d ≥ Ka⁻⁴ ≥ 4/a² haben mindestens a²m²/2 geordnete Paare einen Schnitt ≥ a²q/4.
- **Umkehrzählung:** Der Träger von e_jl hat ≤ δ ≤ Dq Punkte. Geraden mit ≥ s = a²q/4 ≥ 2 Trägerpunkten gibt es höchstens (Dq)²/(s(s−1)) = O(a⁻⁴). Die Richtung π_jl(v_i) bestimmt den Dreiraum ⟨v_j, v_l, v_i⟩. In ihm liegen nach §2 je O(a⁻³) schwere Ebenen durch v_j bzw. v_l. B_ji ∩ B_li = ⟨v_i⟩ bestimmt i, weil keine Spalten parallel sind. Das gibt O(a⁻¹⁰) Zentren je (j, l).
- Die Annahme a²q/4 ≥ 2 ist zulässig: Sonst ist Ka⁻⁷ > q ≥ d für K > 8.
- Zusammen: a⁸Σ_{groß}d_i² ≪ a⁻¹⁰n², die kleinen Grade tragen ≤ K²a⁻¹⁴n bei, also gilt (3).

[H✓; R, k2: (L4) für alle i, alle i-Geraden und alle Paare j, l mit gemeinsamen Symbolen: verschiedene B_jl-Klassen, e_jl ≥ 1, kollinear in Richtung π_jl(v_i); 20 600 Prüfungen. (L5) die Umkehrzählung für alle s und alle Richtungen π_jl(v_i); 664 Prüfungen.]

### 1.5 §5 Von Richtungen zu Paaren, Schranke (1) (B7, B8) — hält

**Zufallsauswahl.** Die Schritte:
- Bedingt auf ein gewähltes schweres Paar ist die Wahrscheinlichkeit einer dritten gewählten Spalte in seiner Ebene ≤ (n−2)(H₂−2)/(q−2) ≤ 1/4. Astra schreibt ≤ 1/2, beides genügt.
- Ohne dritte Spalte zählt das Paar an beiden Enden als eigene Ebene. Also gilt #{solche Paare} ≤ Σd_i/2 ≪ a⁻⁹n^{3/2} nach (3) und Cauchy.
- Erwartungswert: Anteil schwerer Paare ≪ a⁻⁹n^{−1/2} ≍ a⁻⁹√(H₂/q). Bei n = 2 ist die Aussage trivial.

**(1).** Mit a = (H₂/q)^{1/20} gilt a⁻⁹√(H₂/q) = a. Außerdem ist aq = q^{19/20}H₂^{1/20} ≥ 4 schon für q ≥ 5. Also E m_ij/q ≪ a, und (2) gibt 2P₂ ≪ c_T q²(1 + aq) ≪_C qQ·a. Gebraucht werden nur (i)–(iii); q darf jede Primzahlpotenz sein. Damit ist (Z_E) für Korang-5-Lifts mit H₂ ≤ η(C)q bewiesen, über (v) allein. [H✓]

**Einordnung gegen Nr. 442.** (1) ersetzt H₄ durch H₂ ≤ H₃ ≤ H₄. Damit sind die offenen Familien aus meiner Gegenlese zu Nachtrag 364 (§1.7) bis auf einen Rest erledigt:
- (O2) (H₃ = o(q)) vollständig;
- (O1) (H₃ ≥ βq) bis auf H₂ ≥ ηq.

Nr. 442 Satz 1 bleibt nur wegen des besseren Exponenten nützlich: Für die Normkurve gibt (1) P₂ ≪ q^{19/20}Q, Nr. 442 gibt q^{3/4}Q.

**h-Fassung und reiche Ebenen (B8).** Die Schritte:
- Mit h statt H₂ ist der Anteil schwerer Paare in Ebenen mit ≤ h Spalten ≪ a⁻⁹√(h/q). Bei a = a(C) und h = ηq mit kleinem η trägt dieser Teil o(qQ) bei. Also kommt bei (v) ein fester Anteil von P₂ aus Ebenen mit ≥ ηq Spalten.
- Solche Ebenen gibt es höchstens etwa η⁻², weil jedes Spaltenpaar nur eine bestimmt.
- Konfliktenden einer Ebene haben Syndrome in Klassen mit e ≥ 1, also in ≤ Σ_{e≥1}(1+e) ≤ 2δ W-Punkten. Das sind ≤ 2c_T Wörter je Ebene.
- Zusammen kommen aus den reichen Ebenen O_C(Q/q²) Matchingkanten, weit unter Q/(2q).

[H✓]

### 1.6 §6 Grenzbeispiel (B9, B10) — hält

Handprüfung:
- **Rang 5:** Die q − 3 Spalten (1, t, 0) spannen ⟨e₀, e₁⟩, die drei Sonderspalten ergänzen e₂, e₃, e₄.
- **Transversale:** U = {(0,0,y)} trifft jede B_ij-Klasse genau einmal, weil [[1,1],[t_i,t_j]] invertierbar ist.
- **Abstand ≥ 2:** W ⊆ {x₀ = 0}, alle Spalten haben x₀ = 1.
- **Überschuss:** δ = 2(q−1), also c_T q²/Q = 2(q−1)/q < 2 ≤ 2C.
- **(v):** Die q − 3 Spalten mit f = 0 haben alle die Ebene ⟨e₀, e₁⟩. Deren Klassen y = 0 und y = e₁ sind voll (q Punkte). Das ergibt die untere Schranke q^{q−5}C(q−3,2)·2C(q,2) = (1/2 + o(1))qQ.
- **(iv) scheitert:** Jedes Konfliktpaar hat ein Ende über E = W ∖ U, weil U Transversale ist. Also ist M ≤ τ ≤ |E|q^{q−5} = c_T ≈ 2Q/q² ≪ Q/(2q).
- **H₂ = q − 3.**

[R, k3; eigene Nachrechnung, q = 5, 7 durch volle Aufzählung von T ⊆ [q]^q, q = 11, 13 im Syndromraum]

| q | δ | H₂ | P₂/q^{q−5} | P₂/(qQ) | (v) | M | c_T | Q/(2q) |
|---:|---:|---:|---:|---:|:---:|---:|---:|---:|
| 5 | 8 | 2 | 98 | 0,157 | nein | 8 (exakt, Blütenalgorithmus) | 8 | 12,5 |
| 7 | 12 | 4 | 452 | 0,188 | nein | 588 (gierig = obere Schranke) | 588 | 1 200,5 |
| 11 | 20 | 8 | 3 692 | 0,252 | ja | — | — | — |
| 13 | 24 | 10 | 7 922 | 0,277 | ja | — | — | — |

- Bei q = 5, 7: direkte Zählung auf T gleich der Syndromzählung. Blockierung jeder 2-Fläche und Abstand ≥ 2 sind direkt auf T geprüft. Jede Konfliktkante hat ein Ende über E.
- Die Werte 98, 452, 3692 stimmen mit Astra überein.
- Die geschlossene Form P₂/q^{q−5} = C(q−3,2)q(q−1) + (7q−9)(q−2) habe ich aus q = 5, 7, 11 interpoliert und bei q = 13 bestätigt. Sie ist nicht bewiesen und für das Urteil nicht nötig.
- Das Matching ist genau c_T. Die Schranke M ≤ c_T ist also scharf.

**Präzisierung.** „Für große q“ heißt hier ab q = 11 unter den gerechneten Primzahlen. Bei q = 5, 7 ist P₂ < qQ/4.

**§7, zweite Familie.** Die Zahl gemeinsamer Symbole ist genau (p−1)²(p−2) = 48, 180, 900 [R, eigene Zählung]. Die §§3–4-Schritte sind in k2 an dieser Familie mitgeprüft.

### 1.7 Was für (Z_E) offen bleibt (Schwerpunkt 4)

Stand nach dieser Gegenlese, für Schichten mit (i)–(iii):

| Klasse | Stand |
|---|---|
| Korang ≤ 4 | ausgeschlossen über (v), ohne Spaltenbedingung (B2) |
| Korang 5, H₂ ≤ η(C)q | ausgeschlossen über (v) (Nachtrag 368, (1)) |
| Korang 5, H₂ ≥ η(C)q | **offen.** (v) ist möglich (§6). Nötig ist (iv), also τ_W ≥ q²/2 (denn M ≤ q^{q−5}τ_W) bei δ ≤ Dq. Die O_C(1) reichen Ebenen liefern nur O_C(Q/q²) Matchingkanten (B8). Die Kanten müssten also aus den übrigen Richtungen kommen. |
| Korang r ≥ 6 | **offen.** δ ≤ Dq^{r−4}; die lokale Schranke aus §2 wird trivial ((q+δ)δ/(aq)² ≍ q^{2r−10}/a³). H₂ = o(q) reicht nicht mehr (Teil 2, Punkt 2). |
| ohne Lift-Struktur | **offen.** Jede Schicht ist ein Korang-q-Lift (Λ = id). „Großer Korang“ und „ohne Lift“ sind also dieselbe Spitze der Kette. Vorhanden sind nur das bedingte Kriterium (L) aus Nr. 442 und Satz G, U (Nr. 441) für additive Modelle und ihre Vereinigungen. |

§6 ist selbst eine Schicht mit (i)–(iii) und (v) (für q ≥ 11). Ein Beweis von (Z_E) für allgemeine Schichten muss daher (iv) benutzen, nicht nur (v). Außerdem ist für r = q stets H_s = s. Eine Spaltenbedingung H_s = o(q) mit s ≍ q, wie sie die Paarmethode bei hohem Korang bräuchte (Teil 2, Punkt 2), ist dort nie erfüllt.

---

## Teil 2. Was sich ergibt (vermutet, keine Beweise)

1. **Korang 5 ganz über (iv): keine massiven Phantome.**
   - Vermutung: In jedem Korang-5-Lift mit (i)–(iii) gilt τ_W = O_C(q). W enthält also bis auf O_C(q) Punkte eine konfliktfreie Teilmenge.
   - Daraus folgte M ≤ q^{q−5}τ_W = O_C(Q/q²), also ein Widerspruch zu (iv), unabhängig von H₂. Mit (1) wäre Korang 5 dann zweifach geschlossen.
   - Stützen: In §6 und in allen Familien von k1–k4 enthält W eine exakte Transversale, also τ_W ≤ δ. Außerdem B8: Die reichen Ebenen tragen kein Matching.
   - Gegenstück: Nr. 435 und Nr. 444 (Korang 4, keine reinen Phantome bei δ ≤ 2).
   - Erster Test: Phantom-Suche bei q = 5, Korang 5, W ohne Transversale mit δ ≤ 2q. Nach `LEMMA_Z_ST4_OPUS.md` §7.3 ist das mit SAT schon bei δ = 2 schwer. Besser wäre eine Suche mit vorgegebener Symmetrie.

2. **Der richtige Spaltenparameter bei Korang r ist H_{r−3}.**
   - Vermutung: P₂ ≪_C qQ(H_{r−3}/q)^{c_r} für Korang-r-Lifts mit (i)–(iii). Für r = 4 ist das B2 (H₁ = 1), für r = 5 ist es (1).
   - [R, k4] Die Notwendigkeit ist belegt: Das Gegenstück zu §6 eine Stufe höher hat Korang 6, q − 3 Spalten (1, t, t², 0, 0, 0) in einem Dreiraum (H₂ = 2, H₃ = q − 3) und W = {(0,0,y)} ∪ zwei volle Scheiben {x₀ = 0} ∩ (S + y). Es erfüllt (i)–(iii) mit c_T q²/Q < 2 und P₂/(qQ) = 0,188 bzw. 0,252 bei q = 7, 11; nach Abzählung ist der Grenzwert 1/2 [E]. Wegen der Transversale scheitert (iv).
   - Folge: Astras Paarmethode trägt nicht über Korang 5 hinaus, ohne eine Stufe zu verlieren. Bei r = q ist die Bedingung leer (Teil 1, §1.7).

3. **Rückkehr der Korang-3- und Blatt-Ergebnisse im Restfall H₂ ≥ ηq.**
   - Fixiert man alle Achsen außerhalb der h ≥ ηq Spalten einer reichen Ebene B, so ist jede Teilschicht ein voller Korang-2-Lift [E]: die Vereinigung von 1 + e_B(s) parallelen Blättern des verkürzten [h, h−2, 3]-Codes.
   - Vermutung: Der Restfall lässt sich über die Verteilung von e_B auf Aussagen vom Typ Nr. 433/434 (zwei, drei Blätter) und Nr. 422 Satz 3 („p − 2 kollinear plus 2“, M_W = 2d, die Korang-3-Fassung von §6) zurückführen.
   - Dort würden die Korang-3-Sätze wieder gebraucht, nicht als Basisfall, sondern als lokales Modell. Für M zählen dabei die Richtungen außerhalb von B (B8). Der Hebel wäre also die Kopplung zwischen den Blättern verschiedener Teilschichten.

---

## Reproduktion

```
bash scripts/fernziel/gegenlese_bruecke_ze_opus/run_all.sh
```

Python 3.10+, nur Standardbibliothek, feste Seeds, etwa 20 s. Das Skript prüft zuerst `SHA256SUMS` (Skripte und Referenz) und vergleicht dann mit `referenz.txt` (ohne Zeiten). SHA-256 von `referenz.txt`: `98eeb22c18b1f5ef16f747de52ccfafaab962cab35086493859ac190a0d2b93c`.

| Datei | Inhalt |
|---|---|
| `feld.py` | lineare Algebra mod p, Annullator, Klassenschlüssel, Prüfung (Rang, Blockierung, Geradeneinfachheit, Σe = δ), P₂ im Syndromraum, volle Aufzählung von T, direkte P₂-Zählung, H₂ |
| `matching.py` | Blütenalgorithmus mit Selbsttest (aus der Gegenlese zu Nachtrag 357) |
| `k1_korang_le4.py` | §1: Korang 4 (Normkurve, entartet), q = 5, 7, 11, δ = 1, 2, 4; (2), m ≤ δ, direkte Zählung bei q = 5; Korang 3 |
| `k2_lokal.py` | §§2–4: L2 (lokale Schranke, jede Schwelle), L3 (Hilfsrichtung), L4 (gemeinsame Symbole), L5 (Umkehrzählung); vier Familien, q = 5, 7; §7-Zahlen |
| `k3_grenze.py` | §6: q = 5, 7 voll aufgezählt, q = 11, 13 im Syndromraum; Transversale, Knotenüberdeckung, Matching |
| `k4_korang6.py` | Teil 2, Punkt 2: Korang 6 mit H₂ = 2, H₃ = q − 3, q = 7, 11 |

Nicht gerechnet:
- die asymptotischen Schritte (Konstanten in a, K) nur als Handbeweis; die Rechnungen prüfen die exakten kombinatorischen Einzelschritte;
- das exakte Matching bei q = 7 nur über „gierig = obere Schranke c_T“;
- die Phantom-Frage aus Teil 2, Punkt 1.
