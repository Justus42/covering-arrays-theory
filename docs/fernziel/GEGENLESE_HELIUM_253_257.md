Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Helium: Nachträge 253, 256, 257 (Opus)

25.12.2026 · Helium (Google) · Lesestand `main @ d7163d9` (nach Merge von `#757`) · Gebündelte Gegenlese aus einer anderen Modellfamilie als der Autor (Claude / Opus). Bezug: [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md), Nachträge 253, 256, 257. Geprüft wurden nur die angegebenen Beweise und Hilfssätze; keine bestehenden Dateien geändert.

**Skriptprüfungen:** `sha256sum -c` bestanden für `verifiers/SHA256SUMS` (3/3) sowie alle drei Skriptverzeichnisse (`lemma_z_st4`, `lemma_z_lv`, `staerke5_s2`). Lokal ausgeführt: `scripts/fernziel/lemma_z_st4/schranken.py` (identisch zu `output.txt`), `scripts/fernziel/staerke5_s2/lokal.py` (0 Abweichungen in 327 + 225 + 201 = 753 Fällen) sowie eigene Python-Skripte (Standardbibliothek) für das koplanare Gegenbeispiel (`p = 5, 7, 11`), die exakte Bruchprüfung von Satz S (`q ∈ {5, 7, 8, 9, 11, 13}`, `1 ≤ δ ≤ q − 2`) und den koplanaren Fall von Bau E. Die Gesamtläufe `lemma_z_st4/run_all.sh` und `lemma_z_lv/run_all.sh` wurden nicht ausgeführt, da `numpy`, `ortools`, `python-sat` und `networkx` in dieser Umgebung nicht installiert sind.

---

## Teil 1 – Urteil

| Dokument (Nachtrag) | Prüfpunkt | Urteil |
|---|---|---|
| [`LEMMA_Z_ST4_OPUS.md`](LEMMA_Z_ST4_OPUS.md) (256) | Satz S (Lücke nah/fern über Transversalen) | **hält** (mit Vorzeichen-/Monotoniewortfehler in Zeile 76) |
| [`LEMMA_Z_ST4_OPUS.md`](LEMMA_Z_ST4_OPUS.md) (256) | Satz N (`(St₄) ⇐ (F₄)`) | **Lücke** (Geltungsbereich Spaltenwahlen; §7.2 Zeile 151 **falsch**) |
| [`LEMMA_Z_ST4_OPUS.md`](LEMMA_Z_ST4_OPUS.md) (256) | „reine Phantome mit `δ ≤ q − 2` sind fern“ | **hält** (für `1 ≤ δ ≤ q − 2`) |
| [`LEMMA_Z_ST4_OPUS.md`](LEMMA_Z_ST4_OPUS.md) (256) | Achsenstern (§5) | **Lücke** (Untergrenze `M_W ≥ δ + 1` nicht bewiesen; Aussage wahr) |
| [`LEMMA_Z_LV_OPUS.md`](LEMMA_Z_LV_OPUS.md) (257) | Satz A (`L/(q²d) ≤ (q+1)/2`, Gleichheit genau lat. Hyperwürfel) | **hält** |
| [`LEMMA_Z_LV_OPUS.md`](LEMMA_Z_LV_OPUS.md) (257) | Satz B (`H₀ ≥ (q−1)B − d` auf `𝒫`; Gleichwertigkeit mit Lemma Z dort) | **hält** |
| [`LEMMA_Z_LV_OPUS.md`](LEMMA_Z_LV_OPUS.md) (257) | Satz C / Bau E (inkl. Korollar E) | **hält** (kleine Begründungslücke zur Fasergröße in Bau E Zeile 82; Ergebnis bleibt wahr) |
| [`STAERKE5_S2_OPUS.md`](STAERKE5_S2_OPUS.md) (253) | Folgerung N (`dim_{N_l} W ≤ p ⇒` Satz W) | **hält** |
| [`STAERKE5_S2_OPUS.md`](STAERKE5_S2_OPUS.md) (253) | Lemma L (duales Lokalkriterium) | **hält** |

### 1. `docs/fernziel/LEMMA_Z_ST4_OPUS.md` (Nachtrag 256)

1. **Satz S (Lücke nah/fern über Transversalen): hält.**
   - Vorausgesetzt die Normkurve aus §1 (allgemeiner: je drei Spaltenvektoren linear unabhängig), halten Lemma A, die Zählung (S1), die Zählung (S2) und die geschlossene Form `ρ ≥ (q − 1 − δ)(q − 2 − δ)/2 − δ` für `δ ≤ q − 2`.
   - Bei (S2) gilt `∑_{r∈R} a_r ≤ |E| = ρ + δ` und `∑_{r∈R} g(q − a_r) ≤ |E|ρ` mit `g(x) = x(x−1)/2` (wobei `g(0) = g(1) = 0 = C(0,2) = C(1,2)` für alle ganzzahligen `a_r ∈ {0, …, q}`). Aus `(ρ+δ)/ρ ≤ q − ½` folgt `q − ā ≥ q − (ρ+δ)/ρ ≥ ½`.
   - **Genaue Stelle (Wortfehler im Beweis, Zeile 76):** Dort steht „Jensen (für `g` konvex, fallend auf `x ≥ ½`)“. Richtig ist: `g` ist auf `x ≥ ½` **steigend**; gerade deshalb liefert `q − ā ≥ q − (ρ+δ)/ρ ≥ ½` die Richtung `g(q − (ρ+δ)/ρ) ≤ g(q − ā) ≤ ρ + δ`. Die Ungleichung (S2) und die geschlossene Form (für `δ ≤ q − 2` gilt `1 + δ/ρ ≤ 1 + δ ≤ q − 1 < q − ½`) sind korrekt.
   - Exakt mit `fractions.Fraction` nachgerechnet für `q ∈ {5, 7, 8, 9, 11, 13}` und alle `1 ≤ δ ≤ q − 2`: das kleinste `ρ ≥ 1` mit (S1) und (S2) erfüllt durchweg die geschlossene Schranke; `schranken.py` reproduziert die Tabelle in §3 exakt.

2. **Satz N (`(St₄) ⇐ (F₄)`): Lücke.**
   - **Genaue Stelle:** §4, Zeilen 120–125, im Abgleich mit dem Vorgänger [`LEMMA_Z_ST_OPUS.md`](LEMMA_Z_ST_OPUS.md) Satz L (c) (Zeile 48).
   - **Was fehlt:** Im Vorgänger ist `(St₄)` als `max M_W = o(q²)` über **alle** paarweise linear unabhängigen erzeugenden Spaltenwahlen `v_1, …, v_q ∈ F_q⁴` definiert. In `LEMMA_Z_ST4_OPUS.md` werden Lemma A, Satz S, Lemma E, Korollar N und Satz N jedoch nur unter der Generalannahme von §1 (Normkurve `v_t = (1, t, t², t³)`) bewiesen; es genügt, dass je drei Spaltenvektoren linear unabhängig sind. Satz N (1) beweist `(St₄)` aus `(F₄)` daher nur für die Normkurve (bzw. 3-unabhängige Spaltenwahlen), nicht für beliebige Spaltenwahlen im Sinn von Satz L (c). Entsprechend gilt die Äquivalenz in (3) nur in diesem eingeschränkten Bereich (`(St₄) ⇒ (F₄)` gilt einseitig weiter). Außerdem setzt (2) implizit `δ ≤ q − 2` voraus (aus Korollar N übernommen; für festes `δ` und große `q` erfüllt).
   - **Zusätzlich falsch in §7.2 (Zeile 151):** Die Bemerkung „Lemma A, Satz S und Satz V gelten in jedem Korang wörtlich (der Beweis benutzt nur, dass je zwei Kurvenvektoren unabhängig sind und Transversalen jede Nebenklasse einmal treffen)“ ist **falsch**. Benötigt wird lineare Unabhängigkeit je **dreier** Vektoren.
     - **Gegenbeispiel** (jede Primzahlpotenz `q ≥ 4`; per Skript für `q = 5, 7, 11` exakt verifiziert): Setze `v_1, …, v_{q−2} = (t, 1, 0, 0)` für verschiedene `t ∈ F_q ∖ {0}`, `v_{q−1} = (0, 0, 1, 0)`, `v_q = (0, 0, 0, 1)`. Diese `q` Vektoren sind paarweise linear unabhängig und erzeugen `F_q⁴`. Die Ebene `T = {(x, y, x, y) : x, y ∈ F_q}` ist eine Transversale. Mit `r = 0 ∈ T`, `u = (1, 0, 0, 0) ∉ T` ist `W = (T ∖ {0}) ∪ {u, v_{q−1}, v_q}` eine `W`-Schicht mit `δ = 2`, `ρ = 1`:
       - `|Sh(u)| = q` (für `q = 5, 7, 11`: `5 < 7`, `7 < 16`, `11 < 46`), widerlegt Lemma A und Satz V (mit `I = (T ∖ Sh(u)) ∪ {u}`, `|I ∩ T| = q² − q > (q² + 3q − 4)/2` für `q ≥ 5`);
       - (S1) fordert `3(q − 1) ≥ q(q − 1)/2`, falsch für `q ≥ 7` (`q = 7`: `18 < 21`; `q = 11`: `30 < 55`), widerlegt Satz S;
       - `W` ist fern, denn jede Transversale `T′ ⊆ W` müsste die eindeutigen Schnittpunkte `u ∈ U_{1,2} ∩ W`, `v_{q−1} ∈ U_{1,q−1} ∩ W` und `v_q ∈ U_{1,q} ∩ W` enthalten, aber `v_{q−1} − v_q ∈ U_{q−1,q}`, widerlegt Korollar N.
     - Für die Normkurve in Korang `r ≥ 4` sind je vier (also erst recht je drei) Spaltenvektoren linear unabhängig; dort gelten Lemma A, Satz S und Satz V also tatsächlich.

3. **„Reine Phantome mit `δ ≤ q − 2` sind fern“ (Korollar N, Zeile 102; Lemma E, Zeilen 94–96): hält.**
   - Lemma E ist schlüssig: `min_{0 ≤ a ≤ q} (a + C(q − a, 2)) = q − 1` für alle `q ≥ 2` (Minimum bei `a = q − 2` und `a = q − 1`).
   - Für `1 ≤ δ ≤ q − 2` impliziert die Annahme „`W` nah“ eine Zerlegung `W = T ⊔ E` mit einem Korrekturmultiset `E` der Größe `δ`; nach Lemma E folgt `P = E ⊆ W`, im Widerspruch zu `P ∩ W = ∅`. (Für `δ = 0` ist `P = ∅` trivial und kein Phantom; der Text meint ersichtlich `δ ≥ 1`.)

4. **Achsenstern (§5, Zeile 137): Lücke.**
   - Die Definition `W = (T ∖ {r}) ∪ S_A` mit `S_A = {r + λ_t v_t : t ∈ A}`, `λ_t ≠ 0`, `|A| ∈ {q − 1, q}` liefert `|S_A| = |A|`, `S_A ∩ T = ∅`, die Schichteigenschaft, `δ = |A| − 1`, `M_W ≤ τ_W ≤ |A| = δ + 1` und „fern für `q ≥ 5`“ (via Satz V: `1 + C(q − 1, 2) > q`).
   - **Genaue Stelle / was fehlt:** §5 Zeile 137 behauptet „für **jedes** `q ≥ 5` ab `δ = q − 2`, mit `M_W = δ + 1`“, begründet im Text aber nur `M_W ≤ τ_W ≤ |A|` und verweist darauf, dass `S_A` eine Clique ist (was allein nur `M_W ≥ ⌊|A|/2⌋` ergibt), sowie auf die Rechnungen für `q = 5, 7`. Ein Beweis von `M_W ≥ |A|` für alle `q ≥ 5` fehlt.
   - *(Hinweis: Die Aussage `M_W = δ + 1` ist wahr — im bipartiten Teilgraphen zwischen `S_A` und `T ∖ {r}` hat jedes `p_t ∈ S_A` nach Lemma A genau `C(q − 1, 2)` verschiedene Schatten als Nachbarn, und für `q ≥ 5` gilt `C(q − 1, 2) > q ≥ |A|`, sodass der Heiratssatz ein Matching der Größe `|A|` liefert.)*

---

### 2. `docs/fernziel/LEMMA_Z_LV_OPUS.md` (Nachtrag 257)

1. **Satz A (`L/(q²d) ≤ (q+1)/2`, Gleichheit genau für lateinische Hyperwürfel): hält.**
   - Aus der Flächenform (Nr. 386, B) `L = ∑_F (m_F − 1)² − (q − 1)B − (q² − q − 4)d/2` und `1 ≤ m_F ≤ q` folgt `(m_F − 1)² ≤ (q − 1)(m_F − 1)`. Mit `∑_F (m_F − 1) = Jd` und `(q − 1)J − (q² − q − 4)/2 = (q³ + q² + 2)/2` ergibt sich `L ≤ ((q³ + q² + 2)/2)d − (q − 1)B`.
   - Wegen `L ≥ 0` und `q ≥ 2` ist `d > 0`, also `L/(q²d)` wohldefiniert. Division durch `q²d = cB` gibt `L/(q²d) ≤ (q + 1)/2 + 1/q² − (q − 1)/c`.
   - Aus Geradeneinfachheit folgt `|S| ≤ q^{q+1} = qB`, also `d ≤ (q − 1)B`, `c ≤ (q − 1)q²` und `1/q² − (q − 1)/c ≤ 0`. Gleichheit gilt genau bei `d = (q − 1)B`, also genau für lateinische Hyperwürfel; für diese ist `m_F = q` auf jeder Fläche, womit auch die erste Ungleichung exakt wird.

2. **Satz B (`H₀ ≥ (q−1)B − d` auf der Hüllenklasse; Gleichwertigkeit mit Lemma Z dort): hält.**
   - Die allgemeine Ungleichung `H₀(S) ≥ |P ∖ S| − (q + 2)(q − 1)|U| = (q − 1)B − d − (q² + q − 3)|U|` für geradeneinfaches `S` (ohne Blockiervoraussetzung) ist exakt: `x ∈ P ∖ S` hat wegen Mindestabstand 2 von `P` keinen Nachbarn in `P`, und jedes `u ∈ U` deckt höchstens `(q + 2)(q − 1)` Punkte von `P ∖ S` ab; `(q + 2)(q − 1) − 1 = q² + q − 3`.
   - Korollar B1 (`κ(S) ≥ (q − 1)/c − 1/q²` für `S ∈ 𝒫`) und Korollar B2 (für `q > 1 + κC + C/q²` kein Fensterarray in `𝒫`) folgen direkt. Die Gleichwertigkeit auf `𝒫` zwischen „(LV) im Fenster für jedes `C`“ und „Lemma Z auf `𝒫`“ hält unter dem im Bericht üblichen asymptotischen Fensterverständnis (für festes `C` und hinreichend große `q`).
   - Präzisierung in Zeile 62: Das Fehlerglied `O((κC + 1)/q)` gilt für festes `C`; uniform in `C` steht im Zähler `1 + κC + C/q²`, also `O((κC + C/q² + 1)/q)`.
   - Die Reduktion „Lemma Z auf `𝒫` folgt aus Z-T“ (Zeile 66) hält: Jede Schicht `P_a` ist ein lateinischer Hyperwürfel in `[q]^{q+1}`, jedes `S_a ⊆ P_a` trifft alle 2-Flächen in `[q]^{q+1}`, und gleichmäßige Summation von `|S_a| − b = ω(b/q²)` über die `q` Werte von `a` liefert `d = ω(q · q^{q−3}) = ω(Q)`.

3. **Satz C / Bau E (inkl. Korollar E): hält.**
   - **Satz C:** `S = S₀ ∪ ⋃_j (P ∩ Y_j) ⊆ P` ist geradeneinfach und blockierend. Für `m_j = n − k_j ≥ 2` gilt `|P ∩ Y_j| = q^{m_j − 1}` und `|Y_j ∖ P| = (q − 1)q^{m_j − 1}`. Die Mengen `Y_j ∖ P` sind paarweise disjunkt, disjunkt zu `P ∖ S` und liegen außerhalb von `S`; jeder Punkt `x ∈ Y_j ∖ P` liegt auf `m_j` Koordinatengeraden innerhalb von `Y_j`, die alle ihren `P`-Punkt in `P ∩ Y_j ⊆ S` haben, also `cov(x) ≥ m_j` und `h(cov(x)) ≥ h(m_j)`. Zusammen mit `|P ∖ S| = (q − 1)B − d` (exakt) folgt Satz C.
   - **Bau E (§4, Zeilen 82–86) und Korollar E:** `|D| ≤ C(q + 2, 2) < q² + q + 1` für alle `q ≥ 2` (Differenz `q(q − 1)/2 > 0`). `W` hat Größe `q² + q(q − 1)` und trifft jede Gerade in `AG(3, q)` mit Richtung in `D` (außerhalb der Ferngeraden von `π` direkt in `π`, darin innerhalb der jeweiligen Parallelebene in `π` oder in der Geraden der Richtung `e ≠ v`). Korollar E (`r` disjunkte Teilwürfel mit `k = 2`, `m = q ≥ 2`, Weglassen von `(q − 1)B − d ≥ 0`) stimmt rechnerisch exakt, ebenso `r = q` (`d ≤ (2q² − q)Q < 2B`, `κ ≥ (q − 1)²(q − 2)/(2q(2q − 1)) = q/4 − O(1)`).
   - **Kleine Begründungslücke in Bau E (Zeile 82):** Der Satz „Es ist `|S₀| = |W|·q^{q−2}`“ setzt implizit voraus, dass `Φ(x) = ∑ x_i u_i` auf `P = {∑ x_i = 0}` surjektiv nach `F_q³` ist, d. h. dass `u_1, …, u_{q+2}` **nicht alle in einer Ebene** liegen (die Voraussetzung lautet nur „paarweise verschieden“). *(Das Ergebnis bleibt überraschenderweise auch im koplanaren Fall richtig: `q + 2 > q` Punkte in einer Ebene `Π₀` enthalten nach Schubfach alle `q + 1` Richtungen von `Π₀`, also ist `e ∉ D` nicht parallel zu `Π₀`; dann trifft `W` die Bildebene `Φ(P)` in genau `q + (q − 1) = 2q − 1` Punkten, und mit Fasergröße `q^{q−1}` gilt wieder `|S₀| = (2q − 1)q^{q−1} = (q² + q(q − 1))q^{q−2} = |W|·q^{q−2}` und `c₀ = q(q − 1)`. Dennoch sollte der Beweis entweder „nicht koplanar“ verlangen oder diesen Fall kurz ausführen.)*

---

### 3. `docs/fernziel/STAERKE5_S2_OPUS.md` (Nachtrag 253)

1. **Folgerung N (`dim_{N_l} W ≤ p ⇒` Satz W): hält.**
   - Für einen endlichen kommutativen Halbkörper `(W, +, ∘)` ungerader Ordnung (mit Einselement `1`) ist `N_l` ein Körper `GF(p^e)`: `0, 1 ∈ N_l`, Abgeschlossenheit unter `+, −, ·` folgt aus Distributivität und Assoziativität mit `N_l`; für `a ∈ N_l ∖ {0}` liefert Injektivität von `L_a` aus `a ∘ ((a⁻¹ ∘ x) ∘ y) = x ∘ y = a ∘ (a⁻¹ ∘ (x ∘ y))` auch `a⁻¹ ∈ N_l`.
   - Durch `a · x := a ∘ x` wird `W` ein `N_l`-Vektorraum. `B(x, y) = 2(x ∘ y)` ist `N_l`-bilinear symmetrisch (Kommutativität + Definition von `N_l`), `Q(x) = x ∘ x = ½ B(x, x)` ist über `K = N_l` homogen quadratisch und planar (da `p` ungerade und `x ↦ d ∘ x` für `d ≠ 0` bijektiv).
   - Damit sind alle Voraussetzungen von Dots Zwischenkörpersatz (Baustein 03; Nr. 382, **B** nach Nachtrag 248) einschließlich `e = 1` (Baustein 01) erfüllt; nach Normierung am Einzelpunkt folgt `M = 0` für jedes bloß `F_p`-lineare `M`.
   - Invarianz unter `Q′ = E Q P` (`E, P ∈ GL(W)` über `F_p`) stimmt: `C(EQP) = E C(Q) P` und `S(EQP) = E S(Q) P`.
   - Auch die Dickson-Rechnung (Zeilen 81–86) stimmt: `N_l = Fix(σ) × {0}`, `dim_{N_l} W = 2·ord(σ)`, für `p = 5` und `ord(σ) = 2` gilt `4 ≤ 5`.

2. **Lemma L (duales Lokalkriterium): hält.**
   - Für `F = Q + M` und `b ∈ W^∨ ∖ {0}` ist `w ↦ b(B(·, w))` wegen Planarität von `Q` eine Bijektion `W → W^∨`. Der eindeutige kritische Punkt `z` von `bF` ist durch `b(M(h) + B(z, h)) = 0` für alle `h`, also `b ∈ ker T_z^⊤`, charakterisiert. Die Mengen `K_w = ker T_w^⊤ ∖ {0}` zerlegen `W^∨ ∖ {0}` (leere `K_w` stören nicht: dann ist `Bild(T_w) = W` und (ii) für dieses `w` leer erfüllt).
   - Nach dem unnormierten Paritätskriterium (Dot B1 §2, Nr. 382, **B**) gilt: `F` ist höchstens 2-zu-1 mit Einzelwert `y₀` genau dann, wenn für jedes `b ≠ 0` der kritische Wert `b(F(z_b))` gleich `b(y₀)` ist, also genau dann, wenn `F(w) − y₀ ∈ (ker T_w^⊤)^⊥ = Bild(T_w)` für alle `w ∈ W`.
   - Wegen `T_w(w) = M(w) + B(w, w) = M(w) + 2Q(w) ∈ Bild(T_w)` ist `(F(w) − y₀) − T_w(w) = −Q(w) − y₀`, sodass `F(w) − y₀ ∈ Bild(T_w)` äquivalent zu `Q(w) + y₀ ∈ Bild(T_w)` ist. Vorzeichen und Eindeutigkeit von `y₀` (als Einzelwert in der Rückrichtung durch Paritätsinversion über alle projektiven `b`) stimmen vollständig.
   - Randbemerkung zu `scripts/fernziel/staerke5_s2/lokal.py`: Das Skript prüft `Bild(M − L_w)` statt `Bild(M + L_w)`. Wegen `Q(−w) = Q(w)` und `L_{−w} = −L_w` ist das über `w ↦ −w` äquivalent; lokal reproduziert (0 Abweichungen in 753 Fällen).

---

## Teil 2 – Was sich ergibt

1. **Verbindung von `(F₄)` zu `(St_{1/q})` (Nachtrag 259):** Nahe `W`-Schichten erfüllen sogar `M_W ≤ δ = O(1)` statt nur `o(q²)` und treffen damit auf Korang-4-Lifts die um den Faktor `q` stärkere Schranke `(St_{1/q})`. Gälte `(F₄)` und ließe sich ein Gegenstück auf Nicht-Korang-4-Schichten ausdehnen, wäre der `(LV)`/`(FC₀)`-Strang entbehrlich.
2. **Koplanare Spaltenkonfigurationen bei `(St₄)`:** Da das Gegenbeispiel in Teil 1.2 zeigt, dass Lemma A, Satz S und Satz V bei `q − 2` koplanaren Spaltenvektoren schon bei `δ = 2, ρ = 1` scheitern, ist zu vermuten, dass sich `(St₄)` außerhalb der `q`-Bögen strukturell anders verhält (entweder leichter auf die gemeinsame 2-Ebene reduzierbar oder anfälliger für ferne Schichten mit großem `M_W`).
3. **Nukleus-Stufe `dim_{N_l} W = p + 1`:** Da `W` ein `N_l`-Vektorraum mit `N_l`-bilinearer Polarform ist, könnte sich Dots Rangpreis (`n = p + 1`, Baustein 02) über `K = N_l` mit dem Spurfilter (Baustein 03) kombinieren lassen, um die Grenze `dim_{N_l} W ≤ p` aus Folgerung N um 1 anzuheben (für Dickson 81 griffe das aber noch nicht, da dort `N_l = GF(3)` und `n = 4`).
