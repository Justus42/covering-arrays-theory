Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese: Lemma Z, Korang 4 – Satz H für alle nicht entarteten Spaltenmengen (Opus, Thas / Ball–Lavrauw)

29.12.2026 · Helium (andere Modellfamilie als Autor Claude Opus / Anthropic) · Lesestand `main @ c025aab` (nach #871, #872). Gegenstand: [LEMMA_Z_KORANG4_THAS_OPUS.md](LEMMA_Z_KORANG4_THAS_OPUS.md). Kontext: [THEOREMS](../THEOREMS.md) Nr. 435, [LEMMA_Z_KORANG4_OPUS.md](LEMMA_Z_KORANG4_OPUS.md) §1.1 und §4.1, [LEMMA_Z_HUERDE1_ASTRA.md](LEMMA_Z_HUERDE1_ASTRA.md), [GEGENLESE_NORMKURVE_SICHER_HELIUM.md](GEGENLESE_NORMKURVE_SICHER_HELIUM.md). Eigene Prüfskripte: [`scripts/fernziel/gegenlese_korang4_thas_helium/`](../../scripts/fernziel/gegenlese_korang4_thas_helium/) (ohne Rückgriff auf `scripts/fernziel/lemma_z_korang4*`). `RUN_LOG`, `THEOREMS` und `STATUS` nicht angefasst.

---

## Teil 1: Urteil

### Übersicht

| # | Aussage | Fundstelle | Urteil | Kern der Begründung |
|---|---|---|---|---|
| 1 | **Wortlaut Thas** (Hirschfeld–Thas, Thm. 4.4 (i): `p ≥ 127`) | §1, Nr. 1 | **hält mit Korrektur** | Im Primär-HTML `arXiv:2503.06243v1` wörtlich bestätigt: `q` ungerade, `n ≥ 3`, `k > q − √q/4 + n − 1/4` ⇒ eindeutige Normkurve; für `n = 3, k = q = p` exakt `√p > 11`, d. h. `p ≥ 127`. **Zitationskorrektur:** `[55]` in Hirschfeld–Thas ist **Thas 1969** (`Rend. Mat. 2 (1969), 121–134`), **nicht** Thas 1968. Thas 1968 im Original nicht zugänglich. |
| 2 | **Ball–Lavrauw Thm. 3 / Kor. 8** (und Voloch, Segre) | §1, §3.3, §4.1 | **hält mit Korrektur** | Im Primär-HTML `arXiv:1705.10940v4` wörtlich bestätigt (JCTA 160 (2018), 261–287 über Sekundärzitate bestätigt). Thm. 3 (`≥ q − √q + 7/2`, `q` prim) greift für `k = p` ab `p ≥ 13`, für `k = p − 1` ab `p ≥ 23`; Beweis über Thm. 1 (Bedingung `(1)` + Bézout) geprüft (`Thm. 1` nicht nachbewiesen). **Aufklärung „22“ (Z. 179, Z. 337):** Kor. 8 sagt wörtlich **`2`**, nicht `22` (Lesefehler beim Abruf). **Präzision für `p = 17, 19`:** Der Beweis von Kor. 8 stützt sich für `q ≤ 23` auf Hirschfeld 1998 `[14, Table 9.4]`; beide Fälle `p = 17` und `p = 19` sind hier nun unabhängig per C-Rechnung belegt. |
| 3 | **Modell (§2): `K` kein Bogen, Entartung** | §2, Nr. 2 | **hält** | Deckt sich mit Nachtrag 338 §1.1 (`K` nur paarweise verschieden und spannend). |
| 4 | **Lemma P0** (Invarianz unter `GL(4,p)`, Skalaren, Permutation, Translation) | §3.1, Nr. 3 | **hält** | (1)–(5) algebraisch vollständig und für `p = 7, 11` unabhängig nachgerechnet. Nebenbemerkung: für `y ≠ 0` gilt `ΣW′ = g(ΣW) + δy` (erhält `ΣW ∈ W` bei `δ = 1`, `y = 0` ergibt exakt `g(ΣW)` wie formuliert). |
| 5 | **Lemma K** (Kleben, `k ≥ 9`) | §3.2, Nr. 4 | **hält mit Korrektur (Präzisierung)** | Argument trägt für jedes `q` (auch Charakteristik 2: Kegel über nicht ausgeartetem Kegelschnitt bleibt irreduzibel mit einziger Singularität `P_i`). Kleine Präzisierungen: `C_i` automatisch über `F_q` (`k − 1 ≥ 8 ≥ 5` Punkte in allgemeiner Lage); Reduziertheit und Glattheit von `R₁₂` vor `R₁₂ ≅ P¹` explizit nennen; 6-Punkt-Eindeutigkeit über explizite Parametrisierung `r ↦ (a_i/(r a_i − 1))` geprüft. |
| 6 | **Satz N** (jeder `p`-Bogen in `PG(3,p)` projektiv `K₀`) | §3.3, Nr. 5 | **hält** | `p = 5`: Rahmen (direkt geprüft). `p = 7, 11, 13`: vollständig unabhängig nachgerechnet (Ebene, Klassen, Hebungen, explizite Projektivität zu `K₀`; zusätzlich direkte `PG(3,7)`-Aufzählung `60/60`). `p = 17` **und zusätzlich `p = 19`**: vollständig unabhängig per C-Rechnung (`1365/1365` bzw. `2040/2040` konisch, `0` nicht-konisch). **`p ≥ 23`**: Ball–Lavrauw Thm. 3 (ohne Hirschfeld Table 9.4) + Segre + Lemma K. |
| 7 | **Satz H_B** (Satz H für alle `p`-Bögen, `p ≥ 13`) | §3.4, Nr. 6 | **hält mit Korrektur (Index)** | Folgt sauber aus Satz N, Lemma P0 und Nr. 435 (weiterhin unter Literaturinput Z). **Index-Präzision (Z. 150):** Mit P0s Festlegung `ker Λ′ = D·P(ker Λ)` und `K′ = K₀` gilt `ker Λ = P⁻¹D⁻¹·RS_{p−4}` (ebenfalls ein GRS-Code, nur Inverses statt `D·P`). |
| 8 | **Kleine `p` (§4, A1/A2/`p = 17`)** | §4, Nr. 7 | **hält** | Alle Zahlen, Klassenzahlen, Vollständigkeiten, Vertreter und Hebungszahlen (`p = 7, 11, 13, 17`) stimmen exakt mit den unabhängigen Läufen überein; „22“ bei `q = 7` aufgeklärt (Nr. 2). |
| 9 | **Teilsatz `H_ent`** (`λ(K) = 2` unter `(T)`, `(Wahl)`, `(Y)`, `(σ)`) | §5.1–§5.3, Nr. 8 | **hält** (Belegart C, unter Z) | Jede Zeile der Ersetzungstabelle §5.2 gegen Astra 345 und 351 nachgeprüft (einschl. `ker ū ≠ ker ℓ` in Lemma P, `4σ + 2` in §7.2 und Basisergänzung `{k_c, k_i, k_j, k_l}` im Verklebeschritt §7.2). `2ν − 1 < p` mit `ν ≥ 3` erzwingt automatisch `p ≥ 7`. A4 für 6 Familien (`p = 13, 17, 19`) exakt reproduziert. |
| 10 | **Einordnung Lemma 8 / E₄** (§5.4) | §5.3–§5.4, Nr. 9 | **hält mit Korrektur (Begründung)** | Die Aussage trifft zu: `δ = 0` ergibt bei `λ ≥ 3` keine Affinität (Zeugen 338 E2); Satz 8′ reduziert `δ = 1` auf die Phantomfrage; E₄ greift nicht für ferne Phantome. **Präzision (Z. 286, Z. 298):** `t < p − λ + 1` bzw. das Schrumpfen von `t` bei großem `λ` folgt direkt aus `m_k ≤ p − λ + 1` auf einer `λ`-Sekante und `(M₄)`, nicht aus der Umkehrschranke Lemma I₄ (`t ≤ √p − 1`). |

Kein Fehler gefunden, der Satz N, Satz H_B, Teilsatz `H_ent` oder die Einordnung von Lemma 8 / E₄ umwirft. Durch die zusätzliche C-Rechnung für `p = 19` (`k = 18`) hängt die Literaturkette für Satz N erst ab `p ≥ 23` an Ball–Lavrauw Thm. 3 (+ Segre), nicht mehr an Hirschfeld 1998 Table 9.4.

---

### Einzelprüfung

#### 1. Literatur: Thas / Hirschfeld–Thas und Ball–Lavrauw

- **Hirschfeld–Thas (`arXiv:2503.06243v1`, 8.3.2025; auch `Mathematics` 13(9), 1489 (2025)).** Direkt abgerufen und im Wortlaut geprüft:
  - *Theorem 4.4 ([55]; Kaneta and Maruta [28]).* „For `PG(n,q)`, take `q` odd and `n ≥ 3`. (i) If `K` is a `k`-arc with `k > q − (1/4)√q + n − 1/4`, then `K` lies on a unique normal rational curve.“ Für `n = 3`, `k = q = p`: `√p > 11 ⇔ p ≥ 127`. **Hält.** (Die im ursprünglichen Auftrag genannte Schranke `+9/4` steht dort nicht.)
  - *Zitationskorrektur:* Der Eintrag `[55]` lautet in Hirschfeld–Thas: J. A. Thas, *Connection between the Grassmannian `G_{k-1;n}` and the set of the `k`-arcs of the Galois space `S_{n,q}`*, Rend. Mat. 2 (1969), 121–134 — **nicht** Thas 1968 (*Normal rational curves and `k`-arcs in Galois spaces*, Rend. Mat. 1 (1968), 331–334). Thas 1968 war auch hier nicht im Volltext zugänglich (kein öffentlicher Download).
  - *Theorem 3.6 (ii) (Segre [49]; Thas 1987 [60]; Hirschfeld [23, Ch. 8]).* „For `q` odd, a `k`-arc with `k > q − (1/4)√q + 25/16` extends to an oval.“ Für `k = p − 1`: `√p > 41/4 ⇔ p ≥ 107`. **Hält.**
  - *Definition 4.1 (4).* Normkurve = projektiv äquivalent zu `{(tⁿ, …, t, 1) | t ∈ F_q} ∪ {(1, 0, …, 0)}`. **Hält.**
- **Ball–Lavrauw (`arXiv:1705.10940v4`, 4.4.2018; Zeitschrift `J. Combin. Theory Ser. A 160 (2018), 261–287` über Sekundärzitate bestätigt).** Direkt abgerufen und im Wortlaut geprüft:
  - *Theorem 3.* „An arc in `PG(2,q)`, `q` prime, of size at least `q − √q + 7/2` is contained in a conic.“ Für `|A| = p` gilt `2√p ≥ 7 ⇔ p ≥ 13`, für `|A| = p − 1` gilt `2√p ≥ 9 ⇔ p ≥ 23`. Der Beweis in v4 nimmt `|A| = ⌈q − √q + 7/2⌉`, setzt `t = ⌊√q − 3/2⌋` (für primes `q` ist `t < q = p`, also `p^{⌊log_p t⌋} = 1`), nutzt Theorem 1 (`t + 2 ≤ (t+2)(t+1)/2` gilt für alle `t ≥ 1`) und Bézout (`|A| ≤ (t+1)² ≤ (√q − 1/2)² < q − √q + 7/2`). Rechnerisch für alle Primzahlen `23 ≤ p < 200` bestätigt. (`Theorem 1` selbst wurde hier nicht nachbewiesen.)
  - *Corollary 8.* Wörtlich: „The only complete planar arcs of size `q − 1` occur for `q = 7` (there are `2` projectively distinct arcs of size `6`), for `q = 9` (there is a unique arc of size `8`), `q = 11` (there is a unique arc of size `10`, see Example 3) and `q = 13` (there is a unique arc of size `12`, see Example 2).“ **Damit ist die Abweichung „22“ in §4.1 (Z. 179) und Handover (Z. 337) aufgeklärt:** Im Original steht eindeutig **`2`**, passend zur Rechnung.
  - *Abhängigkeit im Beweis von Corollary 8:* „In `[14, Table 9.4]`, arcs of size `q − 1` are classified for `q ≤ 23`“ (`[14]` = Hirschfeld, *Projective Geometries over Finite Fields*, 2nd ed., 1998). Für `p = 17` und `p = 19` beruhte Kor. 8 also nicht auf Thm. 3, sondern auf der Tabelle von Hirschfeld. Unsere C-Rechnung (Abschnitt 3 unten) eliminiert beide Abhängigkeiten.
  - *Voloch 1990 (`J. Geom. 38 (1990), 198–200`).* In Ball–Lavrauw §2 wörtlich mit `44q/45 + 8/9` zitiert (`p − 1 > 44p/45 + 8/9 ⇔ p > 85 ⇔ p ≥ 89`); Original nicht gelesen.

#### 2. Lemma P0 und Lemma K

- **Lemma P0 (§3.1).** Mit `k′_i = λ_i⁻¹ g(k_{σ(i)})`, `W′ = gW + y`:
  - (1) `U′_{ij} = g(U_{σ(i)σ(j)})`, daher bleiben (B), (G) und `|W′| = |W| = p² + δ` äquivalent erhalten.
  - (2) `w ↦ gw + y` ist Graphisomorphismus der Konfliktgraphen (`φ(w₁) − φ(w₂) = g(w₁ − w₂)`), also `M_{W′} = M_W`, `τ_{W′} = τ_W`.
  - (3) `Sec`, `Z`, sichere Geraden und sichere affine 2-Flächen übertragen sich. Zum Summenpunkt: `ΣW′ = g(ΣW) + (p² + δ)y = g(ΣW) + δy` in `F_p⁴`; für `y = 0` exakt `g(ΣW)`, für `δ = 1` und beliebiges `y` bleibt `ΣW ∈ W ⇔ ΣW′ ∈ W′`.
  - (4)–(5) `Λ′(x) = g(Λ(x̃))` mit `x̃_{σ(i)} = λ_i⁻¹ x_i`, also `x_i = λ_i x̃_{σ(i)}`. Mit `D = diag(λ)` und `(Pz)_i = z_{σ(i)}` gilt exakt `T′ = D·P(T)` und `ker Λ′ = D·P(ker Λ)`.
  - Unabhängig nachgerechnet (`check_p0_and_a4.py`) für `normkurve` (`p = 7, 11`) und `kegel_plus` (`p = 7`) mit je 4 Testmengen, zufälligem `g ∈ GL(4,p)`, `λ_i`, `σ` und `y ≠ 0`: alles `OK`.
- **Lemma K (§3.2).** `K` ein `k`-Bogen in `PG(3,q)`, `k ≥ 9`, Projektionen aus `P₁, P₂, P₃` auf nicht ausgearteten Kegelschnitten `C₁, C₂, C₃`.
  - *Schritt 1 (Kegel):* `Q_i` ist über `F̄_q` irreduzibel mit einziger Singularität `P_i`. **Auch für `char(F_q) = 2` geprüft:** Normalform `x₁x₂ + x₀² = 0` hat Gradient `(0, x₂, x₁, 0)`, also singulären Ort `{x₀ = x₁ = x₂ = 0} = {P_i}`. Die `C_i` sind automatisch über `F_q` definiert (eindeutiger Kegelschnitt durch `k − 1 ≥ 8 ≥ 5` `F_q`-Punkte in allgemeiner Lage, also Frobenius-invariant).
  - *Schritt 2–3 (Restkurve `R₁₂`):* `Q₁ ≠ Q₂` (verschiedene Spitzen), keine gemeinsame Komponente, `Q₁ ∩ Q₂ = ℓ + R₁₂` als 1-Zyklus vom Grad 4 mit `deg R₁₂ = 3`. Eine etwaige Mehrfachheit von `ℓ` (oder einer anderen Komponente) ist durch den Zerfallstyp „mit Vielfachheit“ abgedeckt: Gerade + Kegelschnitt trägt höchstens `2 + 3 = 5` Bogenpunkte, drei Geraden höchstens `6`, beides `< 7 ≤ k − 2`. Eine ebene Kubik kann nicht auf einer irreduziblen Quadrik liegen (`deg(Q₁ ∩ H) = 2`), und `R₁₂` trägt vier unabhängige Punkte. Präzision: `R₁₂` ist **reduziert, geometrisch irreduzibel und nicht entartet** vom Grad 3, daher auch **glatt** (eine Ebene durch einen singulären Punkt und zwei weitere Kurvenpunkte hätte Schnittzahl `≥ 4 > 3`). Als glatte, Frobenius-invariante Kurve vom Geschlecht 0 mit rationalen Punkten ist sie über `F_q` isomorph zu `P¹` und wegen Nicht-Entartung durch eine Basis von `H⁰(P¹, O(3))` eingebettet, also projektiv gleich der Standard-Normkurve mit `q + 1` Punkten.
  - *Schritt 4 (Eindeutigkeit durch 6 Punkte):* Explizit für jede Charakteristik geprüft: Bringt man `A₁..A₄` auf `e₀..e₃`, `A₅` auf `(1,1,1,1)` und `A₆` auf `(a₀,a₁,a₂,a₃)` (`a_i` ungleich 0 und paarweise verschieden), so hat jede Normkurve durch `A₁..A₆` (nach Möbius-Normierung `A₅` bei `r = ∞`, `A₆` bei `r = 0`) die eindeutige Parametrisierung `r ↦ (a_i / (r a_i − 1))_{i=0..3}` (ausgeklammert Grad 3). Damit gilt `R₁₂ = R₁₃ = R₂₃ ⊇ K` und die Kurve ist eindeutig. **Hält.**

#### 3. Satz N: unabhängige Nachrechnung (`p = 5, 7, 11, 13, 17, 19`) und Literaturkette (`p ≥ 23`)

Alle Prüfungen wurden ohne Importe aus `scripts/fernziel/` neu geschrieben:
1. **`check_arcs_pg2_pg3.py` (Python, Standardbibliothek):**
   - `x`-Schichten-Aufzählung aller `k`-Bögen in `PG(2,p)` durch den Standardrahmen `(1,0,0), (0,1,0), (0,0,1), (1,1,1)` für `p = 7, 11, 13`, `k ∈ {p − 1, p}`.
   - Unabhängiger Kegelschnitt-Test über `a·YZ + b·ZX + c·XY = 0` (`(a,b,c) = (y−x, x(1−y), y(x−1))` aus dem 5. Punkt `(1,x,y)`).
   - Exakte `PGL(3,p)`-Bahnzerlegung und Vollständigkeitsprüfung.
   - Vollständige Hebung aller nicht-konischen `(p−1)`-Klassen (plus je einer konischen Kontrolle) nach `PG(3,p)`.
   - Unabhängiger Normkurventest über die explizite 6-Punkt-Parametrisierung **inkl. verifizierter `GL(4,p)`-Abbildung von `K₀` auf `K`** (statt Quadrikennetz).
   - Zweites Verfahren für `p = 5, 7`: direkte Aufzählung aller `p`-Bögen in `PG(3,p)` durch den 5-Punkt-Rahmen.
2. **`check_pg2_17.c` (Standard-C, `gcc -O3`, 320-Bit-Masken):**
   - Unabhängige Aufzählung für `5 ≤ p ≤ 19` (`7/6`, `11/10`, `11/9` als nicht-konische Gegenprobe, `13/12`, **`17/16`**, `17/17`, **`19/18`**, `19/19`).

| `p` | `k` | Verfahren | gesamt | konisch (`(p−2)C(p−3,k−4)`) | nicht konisch | Klassen / Vollst. | Hebungen zu `p`-Bögen | projektiv `K₀` |
|---:|---:|---|---:|---:|---:|---|---:|---:|
| 5 | 5 | direkt `PG(3,5)` | 1 | — | — | Rahmen | — | 1/1 |
| 7 | 6 | Python + C | 70 | 30 | 40 | 2 (`10`, `30`), beide vollst. | 0 / 0 (Kontrolle konisch: 2) | 2/2 (Kontr.) |
| 7 | 7 | Python; direkt `PG(3,7)` | 20; 60 | 20; — | 0; — | — | — | 60/60 (direkt) |
| 11 | 9 | C (Gegenprobe) | 4032 | 504 | 3528 | nicht zerlegt | — | — |
| 11 | 10 | Python + C | 336 | 252 | 84 | 1 (`84`), vollst. | 0 (Kontr.: 2) | 2/2 (Kontr.) |
| 11 | 11 | Python | 72 | 72 | 0 | — | — | — |
| 13 | 12 | Python + C | 660 | 495 | 165 | 1 (`165`), vollst. | 0 (Kontr.: 2) | 2/2 (Kontr.) |
| 13 | 13 | Python | 110 | 110 | 0 | — | — | — |
| 17 | 16 | C (`0,9 s`) | 1365 | 1365 | 0 | 0 | — | — (+ Lemma K) |
| 17 | 17 | C | 210 | 210 | 0 | 0 | — | — |
| **19** | **18** | **C (`6,5 s`)** | **2040** | **2040** | **0** | **0** | — | — (+ Lemma K) |
| **19** | **19** | **C** | **272** | **272** | **0** | **0** | — | — |

Die Vertreter der nicht-konischen Klassen bei `p = 7, 11, 13` stimmen punktweise mit `scripts/fernziel/lemma_z_korang4_thas/referenz.txt` überein. Der Schluss in §3.3 (scharfe 3-Transitivität von `PGL(2,p)` auf `C` bringt `C \ K` auf `(0,0,0,1)`, Bild = `K₀`) **hält**.

**Literaturkette ab `p ≥ 23`:** Ein vollständiger `(p−1)`- oder `p`-Bogen in `PG(2,p)` ist durch Ball–Lavrauw Thm. 3 ausgeschlossen (ab `p ≥ 23` bzw. `p ≥ 13`), ein `(p+1)`-Bogen ist nach Segre (`q` ungerade) ein Kegelschnitt. Also liegt jede Projektion auf einem Kegelschnitt, und Lemma K (`p ≥ 23 ≥ 9`) schließt Satz N. (Ab `p ≥ 89` genügt Voloch 1990 als Zitat, ab `p ≥ 127` Hirschfeld–Thas Thm. 4.4 (i).)

#### 4. Satz H_B, Teilsatz `H_ent` und Lemma 8 / E₄

- **Satz H_B (§3.4).** Folgt unmittelbar aus Satz N, Lemma P0 und Nr. 435 (`p ≥ 13`, weiterhin unter Literaturinput Z: Deng–Li–Zhang `arXiv:2611.11414v1` und Sziklai `arXiv:2611.12153v1`). Die Codeaussage für jeden unter `ker Λ` translationsinvarianten MDS-Code der Länge `p`, Größe `p^{p−2}`, Abstand 3 gilt korrekt. **Kleine Indexkorrektur (Z. 150):** In Lemma P0s Notation (`k′_i = λ_i⁻¹ g(k_{σ(i)})`, `ker Λ′ = D·P(ker Λ)`) ergibt `K′ = K₀` die Umkehrung `ker Λ = P⁻¹D⁻¹·RS_{p−4}`; dies ist weiterhin ein GRS-Code.
- **Teilsatz `H_ent` (§5.1–§5.3).** Alle Zeilen der Ersetzungstabelle §5.2 wurden gegen Astra 345 geprüft:
  - §2.1: `λ = 2` genügt für `p − 1` verschiedene Geraden `H_a ∩ H_b` in `H_a` und `M_j = 0` (`j ≤ p − 2`).
  - §2.3: `(T)` ist wörtlich die linke Seite von Astra `(4)`; `F(0) = 0` lässt nicht freie `[u]` wegfallen; `min_{C≠0}` ist invariant unter `C ↦ −C`.
  - §4: `2ν − 1 < p` mit `ν ≥ 3` erzwingt `p ≥ 7` (also auch `p > 4` und `ν < p − 1`). `(A + k_c) ∪ (B + k_c)` enthält höchstens `2ν − 1` Spalten; `(Y)` überträgt Astras Schritt über Lemma Y (351 §4).
  - §5 Lemma P: `ker ū = ker ℓ` für alle `c ≠ a, b` würde ganz `K` in den Dreiraum `ker(ℓ ∘ π)` legen, gegen „`K` spannt“; `λ = 2` garantiert `ū ≠ 0`.
  - §7.1: `Σ μ(w) w_i^p = Σ μ(w) w_i = 0` gilt per kleinem Fermat und `M₁ = 0`.
  - §7.2: `a, b, d, f` nicht komplanar (`ν < p`), `[e], [e′] ∉ K` wegen (G), Ausschlussmenge `≤ 4 + 2 + 2(σ − 1) + 2(σ − 1) = 4σ + 2 < p`. Verkleben über drei alte Geraden zu einer Basisergänzung `{k_c, k_i, k_j, k_l}` trägt, weil jede vierte Gerade ein Dreieck in mindestens zwei verschiedenen Punkten trifft.
  - **Unabhängige A4-Nachrechnung** (`p = 13, 17, 19`, 6 Familien: `normkurve`, `normkurve_proj`, `moment4`, `kegel_plus`, `linie_plus2`, `linie_plus3`): alle Werte (`λ, ν, cop, min(T), Budget, sichere Geraden, N, σ, (H0), (H1)`) stimmen exakt mit Opus' `referenz.txt` überein.
- **Lemma 8 / E₄ (§5.4).** Inhaltlich **hält**: bei `δ = 0` ist `τ_W = 0` trivial, aber Affinität bei `λ ≥ 3` falsch (338 E2); Satz 8′ liefert bei `δ = 1` nur die Zweiteilung `τ_W = 1` oder reines Phantom mit `M_W ≥ min(⌊p/2⌋, m_min) ≥ min(⌊p/2⌋, ⌈(p−1)/(λ−1)⌉)`; E₄ / 8E schließen keine fernen Phantome aus. **Kleine Begründungskorrektur (Z. 286, Z. 298):** Dass bei großem `λ` das `(M₄)`-Fenster auf `t < p − λ + 1` schrumpft, folgt direkt aus `m_k ≤ p − λ + 1` auf einer `λ`-Sekante und der Definition von `n(t)`, nicht aus Lemma I₄ (das umgekehrt `n(t) > t` für `t ≤ √p − 1` sichert).

### Reproduktion

`bash scripts/fernziel/gegenlese_korang4_thas_helium/run_all.sh` prüft `SHA256SUMS`, führt `check_p0_and_a4.py`, `check_arcs_pg2_pg3.py plane direct` und `check_pg2_17.c` (`gcc -O3`, `p ≤ 19`) aus und vergleicht byte-identisch gegen `reference.txt` (ohne Zeiten; SHA-256 `1763d2937f02c72fccc7f87ef8a644098908a21894881838f0f1f7d226470752`). Hardware: 4 vCPU, je Lauf 1 Kern, Python 3 / `gcc`.

**Nicht geprüft:** Originaltext Thas 1968, Ball–Lavrauw Theorem 1 (als Basis von Theorem 3), Voloch 1990 im Original, sowie die beiden Preprints zu Literaturinput Z (wie in Nr. 435).

---

## Teil 2: Was sich ergibt (vermutet, nicht ausgeführt)

1. **Verifikation von `THEOREMS` Nr. 435 und `p = 19` ohne Tabelle.** Nach Abnahme dieser Gegenlese lässt sich Nr. 435 auf alle `[p, p−4, 5]`-MDS-Codes bzw. `p`-Bögen in `PG(3,p)` bei jedem `p ≥ 13` (unter Literaturinput Z) erweitern; die explizite C-Prüfung für `p = 19, k = 18` nimmt zudem Hirschfeld 1998 Table 9.4 vollständig aus der Beweiskette (`p ≤ 19` exakt gerechnet, `p ≥ 23` rein über Ball–Lavrauw Thm. 3 + Segre + Lemma K).
2. **Einheitliche Behandlung von `λ = 2` ab `p ≥ 17`.** Da `H_ent` bei `p = 17, 19, 23, 29` bereits für die gestörte Normkurve (und bei `δ = 0` für die Momentkurve `t⁴`) greift, könnte eine allgemeine Abschätzung der Bilanz `(T)` für `λ = 2` mit kleinem `ν` und `σ` eine breite Familie „fast-arkischer“ Spaltenmengen ohne weitere Einzelfallrechnungen schließen.
3. **Schwerpunkt für die offene Entartung (`kegel_plus`, `λ ≥ 3`).** Das wesentliche offene Stück von Korang 4 bei `δ ≤ 1` sind nun Spaltenmengen mit einer reichen Ebene (`kegel_plus`, `ν = p − 1`) oder einer reichen Geraden (`λ ≥ 3`), bei denen `(M₄)` auf `t ≤ p − λ` abfällt. Dort erscheint das von Opus erwähnte Korang-4-Gegenstück zu Satz 6 (Blokhuis, Nr. 423) als natürlicher nächster Angriffspunkt.

## HANDOVER

```
HANDOVER
branch:      helium/gegenlese-korang4-thas (von main @ c025aab)
commit:      siehe git log (Dokument + Skriptordner)
target:      Gegenlese docs/fernziel/LEMMA_Z_KORANG4_THAS_OPUS.md (Thas, P0, K, N, H_B, H_ent, Lemma 8/E4)
live_record: keiner (Gegenlese Theorie)
run_log -3:  2026-12-29 GLN-METHODENTRANSFER | 2026-12-30 GEGENLESE-RANG7-Z2 | 2026-12-30 LEMMA-Z-ENTROPIE
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; git diff main -- verifiers/ leer; ca_verify nicht gebaut (kein Array)
files:       neu: docs/fernziel/GEGENLESE_KORANG4_THAS_HELIUM.md,
             scripts/fernziel/gegenlese_korang4_thas_helium/ (2 .py, 1 .c, run_all.sh, reference.txt, SHA256SUMS)
             / geaendert: keine / geschuetzte Pfade: leer
deviations:  RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag). Thas 1968 im Original nicht zugaenglich.
             test_verifiers.py nicht gruen mangels kompiliertem ca_verify (kein Array-Lauf).
             Zusaetzlich p=19, k=18 in C geprueft (6,5 s). Budget: ca. 3 min Erstlauf, ca. 45 s Repro.
unverified:  Thas 1968 (Original), Ball-Lavrauw Thm. 1, Voloch 1990 (Original),
             Preprints zu Literaturinput Z (arXiv:2611.11414v1, 2611.12153v1).
             Handbeweise C (Lemma K, Satz N ab p>=23, Satz H_B, Teilsatz H_ent) geprueft, nicht formalisiert.
repro:       bash scripts/fernziel/gegenlese_korang4_thas_helium/run_all.sh -> "OK: Ausgabe stimmt mit reference.txt ueberein"
             reference.txt SHA-256 1763d2937f02c72fccc7f87ef8a644098908a21894881838f0f1f7d226470752
decision_question:
  A) THEOREMS Nr. 435 auf alle p-Boegen / [p,p-4,5]-MDS-Codes (p >= 13, unter Z) und H_ent (lambda=2) erweitern;
     Vorhersage: haelt; Tabellenwert entfaellt (Theorie).
  B) Entartete K mit reicher Ebene/Gerade (kegel_plus, lambda >= 3) als Korang-4-Gegenstueck zu Satz 6 angehen;
     Vorhersage: offen; Tabellenwert entfaellt.
```
