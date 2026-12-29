Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Korang 4: Satz H für alle nicht entarteten Spaltenmengen (über Thas)

29.12.2026 · Claude Code (Opus) · Lesestand `main @ d997fff` (nach #866, Nachtrag 356) · Auftrag: Satz H ([THEOREMS](../THEOREMS.md) Nr. 435) von der Normkurve auf alle nicht entarteten Spaltenmengen `K` ausdehnen. Dazu Thas' Satz am Wortlaut prüfen, die Projektivitätsreduktion genau ausführen, kleine `p` behandeln und entartete `K` untersuchen. Bezug: [Gegenlese 347](GEGENLESE_LEMMA_Z_HUERDE1_OPUS.md) Teil 2 Punkt 2, Modell [Nachtrag 338 §1.1](LEMMA_Z_KORANG4_OPUS.md), Beweis [Astra 345](LEMMA_Z_HUERDE1_ASTRA.md), [alle p, 351](LEMMA_Z_HUERDE1_ALLE_P_OPUS.md). Rechnungen: [`scripts/fernziel/lemma_z_korang4_thas/`](../../scripts/fernziel/lemma_z_korang4_thas/). `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

---

## 0. Ergebnis zuerst

**Aufgabe 2 ist ohne Zusatzannahme gelungen, für jede Primzahl `p ≥ 13`.** Die Thas-Schranke wird dafür nicht gebraucht.

- Für `p ≥ 17` folgt die Normkurve aus der ebenen Schranke von Ball–Lavrauw und einem Klebeschritt nach Thas.
- Für `p = 13` (und `p = 7, 11`) liefert eine vollständige Rechnung, dass jeder `p`-Bogen in `PG(3,p)` auf einer Normkurve liegt.
- Thas' Schranke allein trägt erst ab `p ≥ 127`.

**Satz H gilt damit für jede Spaltenmenge, in der je vier Spalten unabhängig sind, bei jeder Primzahl `p ≥ 13`** (`δ ≤ 1`, unter Literaturinput Z wie Nr. 435).

| # | Aussage | Belegart | Geltung |
|---|---|---|---|
| 1 | **Wortlaut Thas** (§1). Hirschfeld–Thas 2025, Thm. 4.4 (i): `q` ungerade, `n ≥ 3`, ein `k`-Bogen in `PG(n,q)` mit `k > q − √q/4 + n − 1/4` liegt auf einer eindeutigen Normkurve. Bei `n = 3`, `k = q = p` heißt das `√p > 11`, also `p ≥ 127`. Die Schranke `+9/4` (`p > 81`) aus dem Auftrag finde ich nicht. | Literatur (Übersichtsarbeit gelesen; Thas 1968 im Original **nicht** gelesen) | `q` ungerade |
| 2 | **Modell (§2).** Im Korang-4-Modell ist `K` nur paarweise verschieden und spannend, also im Allgemeinen **kein** Bogen. Entartet heißt: vier Spalten liegen in einer Ebene. | Nachlesen (Nachtrag 286, 338) | — |
| 3 | **Lemma P0 (Invarianz, §3.1).** `g ∈ GL(4,p)`, Spaltenskalare und Spaltenpermutation erhalten W-Schichten, `δ`, Konfliktgraph, `M_W`, `τ_W`, Summenpunkt, `Z(K)`, sichere Geraden, sichere 2-Flächen und die Lift-Größen `c_T`, `M(T)`, `τ(T)`. | Handbeweis C; Rechnung A3 | jedes `K`, jedes `q` |
| 4 | **Lemma K (Kleben, §3.2).** Ein `k`-Bogen in `PG(3,q)` mit `k ≥ 9`, dessen Projektionen aus drei seiner Punkte auf Kegelschnitten liegen, liegt auf genau einer Normkurve. | Handbeweis C (klassisches Argument nach Thas/Segre, ausgeschrieben) | jedes `q` |
| 5 | **Satz N (§3.3).** Jeder `p`-Bogen in `PG(3,p)` ist projektiv gleich `K₀ = {(1,a,a²,a³)}`. | `p = 7, 11, 13`: **Rechnung exakt** (A1, A2, vollständige Aufzählung). `p = 17`: Rechnung A1 + Lemma K. `p ≥ 19`: Literatur (Ball–Lavrauw Thm. 3, Kor. 8; Segre) + Lemma K. `p ≥ 127` auch über Nr. 1 allein | `p = 5, 7, 11` und jedes `p ≥ 13` |
| 6 | **Satz H_B (§3.4).** `p ≥ 13` prim, `K` ein `p`-Bogen in `PG(3,p)`. Jede W-Schicht mit `δ ≤ 1` ist bei `δ = 0` eine sichere affine 2-Fläche, bei `δ = 1` liegt `P = ΣW` in `W` und `W ∖ {P}` ist eine. Also `τ_W = δ`. Als Code: Jeder unter dem GRS-Code `ker Λ` translationsinvariante MDS-Code der Länge `p`, Größe `p^{p−2}`, Abstand 3 ist affin. | Handbeweis C aus 3, 5 und Nr. 435; unter Literaturinput Z | `p ≥ 13` prim |
| 7 | **Kleine `p` (§4).** Nicht-konische `(p−1)`-Bögen in `PG(2,p)` gibt es bei `p = 7` (2 Klassen), `11` (1), `13` (1). Keiner hebt sich zu einem `p`-Bogen in `PG(3,p)`. Nicht-konische `p`-Bögen in `PG(2,p)` gibt es bei `p = 7, 11, 13` nicht. **Ein `p`-Bogen in `PG(3,p)` außerhalb einer Normkurve existiert für keine Primzahl.** | Rechnung exakt (`p ≤ 13`); Literatur + Lemma K (`p ≥ 17`) | alle Primzahlen |
| 8 | **Teilsatz H_ent (§5).** Für ein **entartetes** `K` mit `λ(K) = 2` gilt Satz H unter vier an `K` prüfbaren Bedingungen: Bilanz (T), `2ν − 1 < p`, `N(N−2) < p − 1`, bei `δ = 1` zusätzlich `p > 4σ + 2` (Bezeichnungen §5.1). | Handbeweis C unter Z; Bedingungen an 10 Familien gerechnet (A4) | `λ(K) = 2` |
| 9 | **Lemma 8 / E₄ bei Entartung (§5.4).** Sie reichen nicht. Satz 8′ gibt nur die Zweiteilung „`τ_W = 1` oder reines Phantom mit `M_W ≥ min(⌊p/2⌋, ⌈(p−1)/(λ−1)⌉)`“. E₄ / 8E behandelt nur Phantome nahe einer Hyperebene innerhalb des Fensters `n(t) > t`. Bei `δ = 0` ist `τ_W = 0` trivial, aber „exakt ⇒ affin“ ist bei `λ ≥ 3` falsch (Zeugen aus 338). | Handbeweis (Lesart von 338) | entartete `K` |
| 10 | Offen: entartete `K` mit `λ ≥ 3`, und solche mit `λ = 2`, an denen eine der Bedingungen aus Nr. 8 scheitert (etwa Kegel+Punkt); `δ ≥ 2` überall. | offen | — |

**Abbruchregel.** Sie greift für Aufgabe 2 nicht. Für Aufgabe 4 liefert §5 die Zusatzbedingungen genau (Nr. 8) und benennt, was ohne sie offen bleibt (Nr. 10).

---

## 1. Thas' Satz: Wortlaut, Voraussetzungen, Schranken

**Was ich gelesen habe.**
- Hirschfeld–Thas, *Arcs, caps and generalisations in a finite projective space*, arXiv:2503.06243v1 (8.3.2025), HTML-Fassung §§1–8.1 im Wortlaut.
- Ball–Lavrauw, *Planar arcs*, arXiv:1705.10940v4 (4.4.2018), Abstract, §§1–2 und der Anfang von §§3–7 im Wortlaut. Die Zeitschriftenangabe (JCTA 160 (2018) 261–287) habe ich nicht am Verlag geprüft.
- **Nicht** gelesen: Thas, *Normal rational curves and k-arcs in Galois spaces*, Rend. Mat. (6) 1 (1968) 331–334 (kein Zugang), Voloch 1990/1991 im Original, Hirschfelds Bücher.

**Wortlaut (Hirschfeld–Thas 2025, Thm. 4.4 (i)).** Für `q` ungerade und `n ≥ 3` gilt: Ein `k`-Bogen in `PG(n,q)` mit

`k > q − √q/4 + n − 1/4`

„lies on a unique normal rational curve“. Die Übersicht schreibt den Satz `[55]` und Kaneta–Maruta zu. Normkurve heißt dort jede zu `{(tⁿ, …, t, 1)} ∪ {(1,0,…,0)}` projektiv gleiche Menge (Def. 4.1 (4)).

**Voraussetzungen.**
- `q` ungerade (für gerades `q` gilt Thm. 4.5 mit anderer Schranke).
- „Bogen“ heißt: je `n + 1` Punkte unabhängig, in `PG(3,q)` also keine vier in einer Ebene.
- Schluss: Inklusion in eine Normkurve mit `q + 1` Punkten, die eindeutig ist.

**Schranke bei `n = 3`, `k = p`.** `p > p − √p/4 + 11/4` heißt `√p > 11`, also `p ≥ 127`. Der Auftrag nennt `+ 9/4` und damit `p > 81`. Diese Fassung kommt in der Übersicht nicht vor. Ich rechne mit der gelesenen Fassung.

**Herkunft der Schranke und Verschärfungen.** Thas' Satz entsteht aus einer ebenen Schranke `k > b₂(q)` (Bogen liegt auf einem Kegelschnitt) durch Projektion aus einem Bogenpunkt und Kleben (Lemma K unten). Er lautet dann `k − 1 > b₂(q)`. Jede bessere ebene Schranke verbessert ihn also sofort. Für `k = p` in `PG(3,p)` braucht man nur: **Jeder `(p−1)`-Bogen in `PG(2,p)` liegt auf einem Kegelschnitt.**

| ebene Eingabe | Quelle (Wortlaut gelesen?) | gilt für `(p−1)`-Bögen ab |
|---|---|---|
| `k > q − √q/4 + 7/4` (Segre 1955) | über die Übersicht, die Segre schärfer mit `+ 25/16` zitiert (Thm. 3.6 (ii)) | `p ≥ 127` (mit `25/16`: `p ≥ 107`) |
| `k > 44q/45 + 8/9`, `q` prim (Voloch 1990) | nur als Zitat bei Ball–Lavrauw §2, Original nicht gelesen | `p ≥ 89` |
| `k ≥ q − √q + 7/2`, `q` prim (Ball–Lavrauw, Thm. 3) | Wortlaut gelesen | `p ≥ 23` |
| vollständige `(q−1)`-Bögen nur bei `q = 7, 9, 11, 13` (Ball–Lavrauw, Kor. 8) | Wortlaut gelesen | `p ≥ 17` (zusammen mit Thm. 3 und Segre, §3.3) |
| eigene Rechnung A1 | — | `p = 7, 11, 13`: es gibt nicht-konische, siehe §4; `p = 17`: alle konisch |

Thas' Satz in der Fassung von Nr. 1 ist damit für diesen Auftrag **nicht der Engpass**. Der Weg über Ball–Lavrauw ist um eine Größenordnung schärfer.

---

## 2. Ist K im Korang-4-Modell ein Bogen?

**Nein, nicht von selbst.** Das Modell (Nachtrag 286 „Lift vom Korang r“, 338 §1.1) verlangt nur:
- `K = {k_1, …, k_p} ⊂ PG(3,p)` paarweise verschieden (paarweise unabhängige Vertreter);
- `K` spannt.

Der Lift `T = Λ⁻¹(W)` entsteht aus dem Stabilitätsfenster von Lemma Z mit beliebiger Matrix `Λ` (Bestandsaufnahme §1.2 (b), §6). Nichts erzwingt Unabhängigkeit von vier Spalten.

**Entartet** heißt: Es gibt vier Spalten in einer Ebene. Gleichwertig hat der Code `ker Λ` Mindestabstand `≤ 4`, ist also nicht MDS. Darin enthalten sind drei kollineare Spalten (`λ(K) ≥ 3`). Feinere Maße (§5.1): `λ` (größte Zahl kollinearer Spalten), `ν` (komplanar), `σ` (Sekanten durch einen Nicht-Spaltenpunkt).

**Nicht entartet** heißt: `K` ist ein `p`-Bogen, `ker Λ` ist ein `[p, p−4, 5]`-MDS-Code. Nach Satz N (§3.3) ist das für jede Primzahl genau die Normkurve bis auf Projektivität, und `ker Λ` ist ein verallgemeinerter Reed–Solomon-Code.

Alle Familien aus Nachtrag 338 außer der Normkurve sind entartet (A4, Spalte „Bogen“): Kegel+Punkt, zwei Kegel, Momentkurve `t⁴`, die Zufallsmengen, `p − 2` bzw. `p − 3` kollinear. Das ist kein Zufall: Nach Satz N kann es bei `p ≥ 5` keinen anderen Bogen geben.

---

## 3. Reduktion auf die Normkurve

### 3.1 Lemma P0: was unter Projektivitäten invariant ist

Sei `K` spannend mit Vertretern `k_i`, `Λ(x) = Σ x_i k_i`. Sei `g ∈ GL(4,p)`, `σ` eine Permutation und `λ_i ∈ F_p^*`. Setze `k′_i = λ_i^{−1} g(k_{σ(i)})` und `Λ′(x) = Σ x_i k′_i`.

**Lemma P0.** Für jede Menge `W ⊆ F_p⁴` und `W′ = gW + y` (`y` beliebig) gilt:
1. `W` ist W-Schicht zu `K` mit Überschuss `δ` ⇔ `W′` ist W-Schicht zu `K′ = [g(K)]` mit Überschuss `δ`.
2. `w ↦ gw + y` ist ein Isomorphismus der Konfliktgraphen. Also `M_{W′} = M_W` und `τ_{W′} = τ_W`.
3. `Sec`, `Z`, sichere Geraden, sichere affine 2-Flächen (`x + V`, `V ∩ U_ab = 0`) gehen über `g` ineinander über. Für `y = 0` ist `ΣW′ = g(ΣW)`.
4. `T′ = Λ′⁻¹(W′ − y)` geht aus `T = Λ⁻¹(W)` durch Spaltenpermutation und spaltenweise Skalierung `x_i ↦ λ_i x_i` hervor. Damit sind `c_T`, `M(T)`, `τ(T)` und „geradeneinfach blockierend“ gleich.
5. `ker Λ′ = D·P(ker Λ)` mit `D = diag(λ)`, `P` Permutation. Translationsinvarianz unter `ker Λ` wird Translationsinvarianz unter `ker Λ′`.

*Beweis.* (1) (B): `W + U_L = F⁴ ⇔ gW + gU_L = F⁴`, und `gU_L` ist der Zweiraum der Bildsekante. Projektiv ist `[k′_i] = [g k_{σ(i)}]`, die Skalare ändern keinen Unterraum. (G): `(W − W) ∩ ⟨k⟩ = 0 ⇔ (gW − gW) ∩ ⟨gk⟩ = 0`. Translation ändert keine Differenz. `|W′| = |W|`.
(2) Konflikt heißt Differenz in `U_L ∖ 0`, und das geht mit `g` über.
(3) Alle Begriffe sind über Unterräume von `F_p⁴` und Differenzen erklärt.
(4) `Λ′(x) = g Σ_i x_i λ_i^{−1} k_{σ(i)}`, also `Λ′(x) ∈ gW ⇔ Λ(x̃) ∈ W` mit `x̃_{σ(i)} = λ_i^{−1}x_i`. Permutation und Skalierung der Koordinaten sind Isometrien des Hamming-Raums und erhalten jede Überdeckungs- und Konfliktaussage über Zeilen.
(5) folgt aus (4). ∎

**Rechnung A3** (`a3_invarianz.py`). Zufällige `g` bei der Normkurve (`p = 7, 11`) und bei Kegel+Punkt (`p = 7`), an je einer sicheren Fläche, Fläche plus Punkt (`δ = 1`) und zwei Zufallsmengen. Verglichen werden (B), (G), `δ`, die Konfliktkanten als Indexpaare, Summenpunkt, Flächeneigenschaft, Zahl der sicheren Geraden, `N` und `σ`. Alles gleich. Das ist eine Kontrolle der Buchführung, kein Beleg für den Beweis.

### 3.2 Lemma K: Kleben (Thas' Induktionsschritt)

**Lemma K.** Sei `K` ein `k`-Bogen in `PG(3,q)`, `k ≥ 9`, und `P₁, P₂, P₃ ∈ K` drei Punkte. Für jedes `i` liege die Projektion von `K ∖ {P_i}` aus `P_i` auf einem nicht ausgearteten Kegelschnitt `C_i`. Dann liegt `K` auf genau einer Normkurve. Sie ist über `F_q` definiert und hat `q + 1` rationale Punkte.

*Beweis.*
1. **Kegel.** Sei `Q_i` der Quadrikkegel mit Spitze `P_i` über `C_i`. Er ist irreduzibel (über `F̄_q`), `P_i` ist sein einziger singulärer Punkt, und er enthält `K`. Für `j ≠ i` liegt `P_j` auf `Q_i`, also liegt die ganze Gerade `P_iP_j` auf `Q_i`.
2. **Restkurve.** `Q₁ ≠ Q₂`, denn die Spitzen sind verschieden. Zwei verschiedene irreduzible Quadriken haben keine gemeinsame Komponente, also ist `Q₁ ∩ Q₂` ein Zyklus vom Grad 4. Er enthält `ℓ = P₁P₂`. Schreibe `Q₁ ∩ Q₂ = ℓ + R₁₂` mit `deg R₁₂ = 3`. Die `k − 2 ≥ 7` Punkte von `K ∖ {P₁,P₂}` liegen auf `Q₁ ∩ Q₂`, aber nicht auf `ℓ` (keine drei kollinear). Also liegen sie auf `R₁₂`.
3. **`R₁₂` ist irreduzibel.** Eine ebene Kurve auf einer irreduziblen Quadrik hat Grad `≤ 2`. Eine zerfallende Kurve vom Grad 3 besteht also (über `F̄_q`) aus Gerade + Kegelschnitt oder aus drei Geraden, mit Vielfachheit. Eine Gerade trägt höchstens 2 Bogenpunkte, ein Kegelschnitt als ebene Kurve höchstens 3 (keine vier komplanar). Zusammen sind das höchstens `6 < 7`. Also ist `R₁₂` irreduzibel. Sie liegt in keiner Ebene, weil sie vier unabhängige Bogenpunkte trägt. Eine irreduzible, nicht ebene Raumkurve vom Grad 3 ist eine Normkurve. Sie ist Frobenius-invariant (Restschnitt rationaler Daten), also über `F_q` definiert. Mit rationalen Punkten ist sie über `F_q` zu `P¹` isomorph, kubisch eingebettet, also projektiv gleich der Standardkurve.
4. **Eindeutigkeit, alle Punkte.** Ebenso enthält `R₁₃` die Menge `K ∖ {P₁,P₃}` und `R₂₃` die Menge `K ∖ {P₂,P₃}`. Je zwei davon teilen `K ∖ {P₁,P₂,P₃}`, also `k − 3 ≥ 6` Punkte in allgemeiner Lage. Durch sechs solche Punkte geht genau eine Normkurve (klassisch: vier Punkte auf den Rahmen, dann ist die Kurve durch den fünften und sechsten bestimmt). Also `R₁₂ = R₁₃ = R₂₃ ⊇ K`. Jede Normkurve durch `K` enthält sechs Punkte davon und ist dieselbe. ∎

Belegart: Handbeweis C. Das Argument ist das klassische aus Segres und Thas' Arbeiten in meiner Ausführung. Den Wortlaut von Thas 1968 habe ich nicht gesehen.

### 3.3 Satz N: jeder p-Bogen in PG(3,p) ist die Normkurve

**Satz N.** Sei `p` prim, `p ∈ {5, 7, 11}` oder `p ≥ 13`, und `K` ein `p`-Bogen in `PG(3,p)`. Dann gibt es eine Projektivität `g` mit `g(K) = K₀ = {(1,a,a²,a³) : a ∈ F_p}`.

*Beweis.*
- **`p ≥ 17`.** Sei `P ∈ K`. Die Projektion `K_P` von `K ∖ {P}` aus `P` ist ein `(p−1)`-Bogen in `PG(2,p)`, denn drei kollineare Bildpunkte gäben vier komplanare Bogenpunkte. `K_P` liegt in einem vollständigen Bogen `A` mit `|A| ∈ {p−1, p, p+1}`.
  - `|A| = p + 1`: `A` ist ein Oval, nach Segre (q ungerade) ein Kegelschnitt.
  - `|A| = p`: Nach Ball–Lavrauw Thm. 3 liegt `A` auf einem Kegelschnitt (`p ≥ p − √p + 7/2` für `p ≥ 13`). Dann ist `A` nicht vollständig, Widerspruch.
  - `|A| = p − 1`: Für `p ≥ 23` liegt `A` nach Thm. 3 auf einem Kegelschnitt (`p − 1 ≥ p − √p + 7/2` heißt `p ≥ 20,25`) und ist nicht vollständig. Für `p = 17, 19` schließt Kor. 8 vollständige `(q−1)`-Bögen aus.

  Also liegt jedes `K_P` auf einem Kegelschnitt. Lemma K (`p ≥ 17 ≥ 9`) gibt eine Normkurve `C ⊇ K` mit `p + 1` Punkten.
- **`p = 7, 11, 13`.** Rechnung A1/A2 (§4): Jeder `p`-Bogen in `PG(3,p)` ist zu einer Hebung eines konischen `(p−1)`-Bogens projektiv gleich, und jede solche Hebung liegt auf einer Normkurve. Das ersetzt Lemma K, das bei `p = 7` (`k < 9`) nicht anwendbar wäre.
- **`p = 5`.** Ein 5-Bogen in `PG(3,5)` ist ein Rahmen. Je zwei Rahmen sind projektiv gleich, und `K₀` ist einer.
- **Schluss.** Der Stabilisator von `C` in `PGL(4,p)` wirkt auf `C` wie `PGL(2,p)` auf `P¹(F_p)`, also scharf dreifach transitiv. Bringe die Standardkurve auf `C` und den fehlenden Punkt `C ∖ K` auf `(0,0,0,1)`. Dann ist das Bild von `K` gleich `K₀`. ∎

Ohne Ball–Lavrauw: Voloch (Zitat) gibt `p ≥ 89`, Thas allein (Nr. 1) `p ≥ 127`. Für `19 ≤ p ≤ 83` hängt Satz N also an Ball–Lavrauw. Bei `p = 17` belegt der Zusatzlauf A1 (§4.3) die ebene Eingabe unabhängig.

### 3.4 Satz H für Bögen

**Satz H_B.** Sei `p ≥ 13` prim und `K` ein `p`-Bogen in `PG(3,p)` (je vier Spalten unabhängig). Für jede W-Schicht `W` zu `K` gilt:
- `δ = 0`: `W = x + V`, `dim V = 2`, `V ∩ U_ab = 0` für alle `a ≠ b`;
- `δ = 1`: `P = Σ_{w∈W} w` liegt in `W`, und `W ∖ {P}` ist eine solche 2-Fläche.

Insbesondere ist `τ_W = δ`, (H1⁰) gilt, und es gibt keine reinen 1-Phantome. Als Code: Jeder unter dem GRS-Code `ker Λ` translationsinvariante MDS-Code der Länge `p`, Größe `p^{p−2}`, Abstand 3 ist affin. `P(V)` ist das `g⁻¹`-Bild einer sicheren Geraden der Normkurve (Satz A bzw. A′, Nr. 435).

*Beweis.* Satz N liefert `g` mit `[g(K)] = K₀`. Nr. 435 (Satz H, alle `p ≥ 13`, unter Z) gilt für `K₀` und jede Wahl von Vertretern. Lemma P0 überträgt jede Teilaussage:
- (1) überträgt die Schichteigenschaft und `δ`;
- (3) überträgt „sichere 2-Fläche“ und den Summenpunkt;
- (2) überträgt `τ_W`;
- (5) überträgt die Codeform.

Dabei ist `ker Λ` für `K₀` mit Vertretern `(1,a,a²,a³)` gleich `RS_{p−4}`. Für `K` ist es `D·P·RS_{p−4}`, ein GRS-Code. ∎

**Was invariant bleibt (Antwort auf Aufgabe 2 im Einzelnen).**
- W-Schichten mit ihrem `δ`, die Belegungszahlen `a_{L,c}` (bis auf Umbenennung der Nebenklassen), die Konfliktkanten, `M_W`, `τ_W`.
- `Sec`, `Z(K)`, die sicheren Geraden mit ihrer Inzidenzstruktur (Lemma D: höchstens 2 bzw. 4 durch einen Punkt), freie Ebenen und ihre Zahlen `r`.
- Sichere affine 2-Flächen und der Summenpunkt `ΣW` (bei `y = 0`).
- Im Lift `c_T`, `M(T)`, `τ(T)`.

Nicht invariant sind nur Koordinatennamen. Die Fernebene `x₀ = 0` aus 338/343 ist keine Eigenschaft von `K`. Sie ist das Bild der Schmiegebene im fehlenden Kurvenpunkt, und zu `K` gehört sie als `g⁻¹(\{x₀ = 0\})`. Hürde 2 (Nr. 435 Folgen, R₄\*) überträgt sich genau so.

**Wo das Kurvenspezifische steckt.** Gegenlese 347 Teil 2 Punkt 2 hatte richtig gesehen, dass nur §2.3 (Bilanz) und §3 (sichere Geraden) von der Kurve abhängen. Nach Satz N werden diese beiden Schritte an `K₀` ausgeführt, nicht an `K`. Es braucht keine eigene Bilanz für `K`. §5.2 rechnet die Bilanz trotzdem für allgemeine `K` aus, weil sie bei Entartung gebraucht wird. Die Werte sind für projektiv gleiche `K` gleich (A4, Zeile `normkurve_proj`).

---

## 4. Kleine p

### 4.1 Rechnung A1: nicht-konische Bögen in PG(2,p)

`a1_ebene.py` zählt alle `k`-Bögen auf, die den Standardrahmen `e₁, e₂, e₃, (1,1,1)` enthalten. Jeder `k`-Bogen mit `k ≥ 4` ist zu einem solchen projektiv gleich. Auf einem Kegelschnitt heißt: Die Veronese-Matrix hat Rang `≤ 5`. Die nicht-konischen Bögen werden unter `PGL(3,p)` klassifiziert: Minimum über alle geordneten Rahmen im Bogen.

| `p` | `k` | Bögen durch den Rahmen | konisch | nicht konisch | Klassen | vollständig |
|---:|---:|---:|---:|---:|---:|---|
| 7 | 6 | 70 | 30 | 40 | 2 | beide |
| 7 | 7 | 20 | 20 | 0 | 0 | — |
| 11 | 10 | 336 | 252 | 84 | 1 | ja |
| 11 | 11 | 72 | 72 | 0 | 0 | — |
| 13 | 12 | 660 | 495 | 165 | 1 | ja |
| 13 | 13 | 110 | 110 | 0 | 0 | — |

Kontrolle: Die konischen Zahlen sind `(p−2)·C(p−3, k−4)` (die `p − 2` nicht ausgearteten Kegelschnitte durch den Rahmen, dann die übrigen Punkte). Die Einzigkeit des vollständigen 10-Bogens (`p = 11`) und des vollständigen 12-Bogens (`p = 13`) stimmt mit Ball–Lavrauw Kor. 8 überein. Für `q = 7` gab der Abruf von Kor. 8 „22 projektiv verschiedene 6-Bögen“. Die Rechnung findet 2 Klassen vollständiger 6-Bögen. Die Abweichung habe ich am Original nicht aufgeklärt (vermutlich ein Lesefehler beim Abruf). Für Satz H spielt `p = 7` keine Rolle.

### 4.2 Rechnung A2: Hebung nach PG(3,p)

Sei `K` ein `p`-Bogen in `PG(3,p)` und `P ∈ K`. Bringe `P` auf `e₄`. Die Projektion aus `e₄` ist ein `(p−1)`-Bogen `A` in `PG(2,p)`, nach einer Projektivität von `PG(2,p)` (die sich mit `e₄ ↦ e₄` hebt) der Klassenvertreter. Dann ist `K = {e₄} ∪ {(a, λ_a) : a ∈ A}`.

Die Abbildungen `w ↦ w + l(x,y,z)` und `w ↦ cw` fixieren `e₄` und die Projektion. Mit ihnen wird `λ = 0` auf `e₁, e₂, e₃` und `λ = 1` auf `(1,1,1)`. `λ = 0` ist dort unmöglich, sonst lägen vier Punkte in `w = 0`. Die übrigen `p − 5` Werte werden vollständig durchsucht (keine vier komplanar). Vierermengen mit `e₄` sind automatisch unabhängig, weil `A` ein Bogen ist.

| `p` | Klasse von `A` | Hebungen zu `p`-Bögen | davon auf Normkurve |
|---:|---|---:|---:|
| 7 | nicht konisch, Klasse 1 | 0 | — |
| 7 | nicht konisch, Klasse 2 | 0 | — |
| 7 | konisch (Kontrolle) | 2 | 2 |
| 11 | nicht konisch | 0 | — |
| 11 | konisch | 2 | 2 |
| 13 | nicht konisch (vollständiger 12-Bogen) | 0 | — |
| 13 | konisch | 2 | 2 |

Konische `(p−1)`-Bögen sind ein Kegelschnitt ohne zwei Punkte und bilden eine Klasse, denn `PGL(2,p)` ist auf dem Kegelschnitt 2-transitiv. Ein Vertreter genügt also. Die zwei Hebungen entsprechen den zwei Zuordnungen der fehlenden Kegelschnittpunkte: Bild der Tangente in `e₄` bzw. Bild des fehlenden Kurvenpunkts. Der Normkurventest (`normkurve.py`) prüft: Das Quadrikennetz durch `K` hat Dimension 3, seine Grundmenge hat `p + 1` Punkte, enthält `K` und ist ein Bogen.

**Folge.** Bei `p = 7, 11, 13` liegt jeder `p`-Bogen in `PG(3,p)` auf einer Normkurve. Belegart: Rechnung exakt (vollständige Aufzählung, keine Heuristik).

### 4.3 Zusatzlauf p = 17

`python3 a1_ebene.py 17` (Option `--p17` in `run_all.sh`, Referenz `referenz_p17.txt`, etwa 40 min auf einem Kern) prüft Ball–Lavrauw Kor. 8 bei `q = 17` unabhängig. Ergebnis: 1365 Bögen der Größe 16 durch den Rahmen, alle konisch (`= 15·C(14,12)`). Es gibt also keinen nicht-konischen 16-Bogen in `PG(2,17)`. Mit Lemma K ist Satz N bei `p = 17` damit ohne Literatur belegt (Rechnung exakt + Handbeweis C).

### 4.4 Antwort auf Aufgabe 3

Es gibt für **keine** Primzahl `p` einen `p`-Bogen in `PG(3,p)` außerhalb einer Normkurve:
- `p = 2, 3`: Ein `p`-Bogen kann `PG(3,p)` nicht aufspannen, er ist ohnehin nicht im Modell.
- `p = 5`: Rahmen.
- `p = 7, 11, 13`: Rechnung.
- `p = 17`: Rechnung A1 + Lemma K; `p ≥ 19`: Literatur + Lemma K.

Die Lücke der Thas-Schranke (`13 ≤ p ≤ 113` in der gelesenen Fassung) ist damit geschlossen. Auch die ebenen Ausnahmen (`p = 7, 11, 13` haben nicht-konische `(p−1)`-Bögen) heben sich nicht.

---

## 5. Entartete K

### 5.1 Maße

Für spannendes `K`:
- `λ` = größte Zahl kollinearer Spalten;
- `ν` = größte Zahl komplanarer Spalten;
- `σ` = größte Zahl von Sekanten durch einen Punkt außerhalb von `K`;
- `N` = größte Zahl sicherer Geraden durch einen Punkt;
- **Bilanz (T):** `min_a min_{C≠0} Σ_{[u]∈P(H_a), frei} F(C·∏_{b≠a} u(k_b)) > p²(p−1) + 2p` mit `F(r) = r(p−r)`. „Frei“ heißt `u(k_b) ≠ 0` für alle `b ≠ a`. Der Wert ist unabhängig von der Wahl der Vertreter: Ein Skalar an `k_b` geht in `C` auf, und `u ↦ cu` ändert das Produkt um `c^{p−1} = 1`.

Für einen Bogen ist `λ = 2`, `ν = 3`, `σ = 1`.

### 5.2 Teilsatz H_ent

**Teilsatz H_ent.** Sei `p` prim, `K` spannend mit `λ(K) = 2`, und es gelte
- **(T)** die Bilanz aus §5.1,
- **(Wahl)** `2ν − 1 < p`,
- **(Y)** `N(N − 2) < p − 1`.

Dann ist unter Literaturinput Z jede exakte Schicht (`δ = 0`) eine sichere affine 2-Fläche. Gilt zusätzlich
- **(σ)** `p > 4σ + 2`,

so gilt Satz H auch bei `δ = 1`: `ΣW ∈ W`, `W ∖ {ΣW}` ist eine sichere 2-Fläche, `τ_W = 1`.

*Beweis.* Astras Beweis (345) mit 351 §4 (Lemma Y). An jeder Stelle, an der „vier Spalten unabhängig“ oder die Kurve benutzt wird, steht hier die Bedingung, die genügt:

| Stelle in 345 | benutzt | genügt |
|---|---|---|
| §2.1 (1): `p − 1` verschiedene Geraden `H_a ∩ H_b` in `H_a`; `M_j = 0` für `j ≤ p − 2` | drei Spalten unabhängig | `λ = 2` (dann `m_k = p − 1` für alle `k`) |
| §2.2 (3), (4) | (G), Geradeneinfachheit | nichts |
| §2.3 Produktformel und Tabelle | Normkurve | **(T)** wörtlich: Die linke Seite von (4) ist bei `C_a ≠ 0` genau die Summe in (T) |
| §3 Literaturinput Z, Richtungsgrenze | `p` prim | nichts |
| §4 Graphform, Zerlegung `S_A ⊕ S_B` | (G), Lemma T, Z | nichts |
| §4 `k_c ∉ A ∪ B` | `A`, `B` mit je `≤ 2` Spalten | `λ = 2`, `p > 4` |
| §4 `k_d ∉ (A + k_c) ∪ (B + k_c)` | Ebenen mit `≤ 3` Spalten | **(Wahl)**: die beiden Ebenen haben zusammen `≤ 2ν − 1` Spalten |
| §4 „`Y` kollinear“ | Satz A, 351 Lemma D/Y | **(Y)** mit `N(K)` (Lemma Y, 351 §4) |
| §5 (6) | drei Spalten nicht kollinear | `λ = 2` |
| §5 Lemma P, „die `p − 2` Wahlen von `c` geben verschiedene Geraden“ | vier Spalten unabhängig | gebraucht wird nur **ein** `c` mit `ker ū ≠ ker ℓ`. Fehlt es, liegen alle `k_c` in einem Dreiraum, gegen „`K` spannt“ |
| §6 | (1) bis Grad 2, Lemma P | `λ = 2` |
| §7 Vorbereitung „`[e]` auf keiner weiteren Sekante“ | vier Spalten unabhängig | wird nur in §7.2 gebraucht, dort ersetzt durch **(σ)** |
| §7.2 `e ∈ E_ab`, `e′ ∈ E_df` unabhängig | `U_ab ∩ U_df = 0` | wähle `a, b, d, f` nicht komplanar (möglich wegen `ν < p − 1`) |
| §7.2 Wahl von `c`: neue Geraden `≠` alte | `[e]` nur auf Sekante `ab` | ausgeschlossen werden `a, b, d, f`, die `≤ 2` Spalten auf `⟨e,e′⟩` und die Spalten auf den `≤ σ − 1` weiteren Sekanten durch `[e]` bzw. `[e′]`; das sind `≤ 4σ + 2` < `p` nach **(σ)** |
| §7.2 Verkleben | keine drei alten Geraden konkurrent | wähle drei alte Geraden zu `i, j, l` mit `k_c, k_i, k_j, k_l` unabhängig (gibt es, da `K` spannt). Jede weitere Gerade trifft diese drei in mindestens zwei verschiedenen Punkten, sonst wären die drei konkurrent. Kein Zusatz nötig |
| §7.2 Schluss `F|_{H_c} = L^p` | `p + 1` verschiedene Geraden | `λ = 2` und Wahl von `c` |
| §7.3 | Lemma T, (8) | nichts |

Damit tragen alle Schritte. ∎

Belegart: Handbeweis C (meine Lesart von 345 mit den Ersetzungen oben). Für Bögen sind (Wahl) und (σ) ab `p ≥ 7` automatisch, (T) und (Y) sind nach Satz N die Normkurvenwerte aus 345/351. Für Bögen ist der Teilsatz also nichts Neues. Neu ist er für milde Entartung.

### 5.3 Rechnung A4: welche Familien die Bedingungen erfüllen

`a4_bausteine.py`, Familien aus Nachtrag 338 (`k4lib.py`, nur gelesen) und zwei neue. `normkurve_proj` ist die Normkurve nach zufälliger Projektivität (Kontrolle von Lemma P0). `kurve_gestoert` ist die Normkurve, bei der ein Punkt durch einen zufälligen Punkt ersetzt ist, mit `λ = 2`. Auszug (volle Tabellen für `p = 13, 17, 19, 23, 29` in `referenz.txt`):

| Familie | Bogen | `λ` | `ν` | `σ` | `N` | min (T) `p = 13 / 17 / 23 / 29` | Budget | (H0) bei | (H1) bei |
|---|---|---:|---:|---:|---:|---|---|---|---|
| Normkurve | ja | 2 | 3 | 1 | 2–4 | 2106 / 6256 / 19734 / 52200 | 2054 / 4658 / 11684 / 23606 | 13–29 | 13–29 |
| Normkurve proj. | ja | 2 | 3 | 1 | 2–4 | gleich | — | 13–29 | 13–29 |
| Kurve gestört | nein | 2 | 4 | 2 | 1–4 | 1768 / 5100 / 17296 / 40368 | — | 17–29 | 17–29 |
| Momentkurve `t⁴` | nein | 2 | 4 | 6–14 | 1 | 1794 / 4862 / 15318 / 39382 | — | 17–29 | keinem (`σ ≈ p/2`) |
| Kegel+Punkt | nein | 2 | `p−1` | `≈ p/2` | `2(p−1)` | 1092 / 2448 / 6072 / 12180 | — | nie | nie |
| zwei Kegel, Zufall 1/2 | nein | 3 | 5–15 | 3–10 | 0–1 | (1) fehlt | — | — | — |
| `p−2`/`p−3` kollinear | nein | `p−2`, `p−3` | `p−1`, `p−2` | 1 | 6–56 | (1) fehlt | — | — | — |

**Lesart.**
- Satz H gilt bei `δ ≤ 1` für die gestörte Kurve und bei `δ = 0` für die Momentkurve `t⁴`, jeweils bei `p = 17, 19, 23, 29` (gerechnet), unter Z, Belegart C. Für die Momentkurve bei `δ = 1` scheitert nur (σ).
- Die Bilanz (T) ist bei `p = 13` für jede getestete entartete Familie mit `λ = 2` verletzt. Die Normkurve schließt dort mit 52 Punkten Abstand. Ab `p = 17` hält (T) für alle `λ = 2`-Familien außer Kegel+Punkt.
- Kegel+Punkt (`p − 1` Spalten in einer Ebene) verletzt jede Bedingung. Das ist das Gegenstück der „reichen Ebene“. Laut 338 E2 liegen dort exakte Schichten bei `p = 5, 7` in einer Hyperebene. Ob sie 2-Flächen sind, ist nicht entschieden.
- Bei `λ ≥ 3` fehlt schon (1): (M) gilt nur bis `t < p − λ + 1` (338 Lemma I₄, (M₄)). Lemma T im Grad `p − 1` hat dort keinen Ansatz.

### 5.4 Reichen Lemma 8 / Satz E₄?

**Nein.** Im Einzelnen:

- **`δ = 0`.** Hier ist `τ_W = 0` trivial, denn exakte Schichten sind konfliktfrei. Für (St\*) gibt es nichts zu zeigen. Die Strukturaussage „`W` affin“ (gebraucht für R₄\* und Hürde 1) ist bei Entartung falsch: 338 E2 hat exakte Schichten in keiner Hyperebene bei `p − 2` kollinear plus 2 (`p = 5, 7`) und bei einer Zufallsmenge mit `λ = 3` (`p = 5`). Lemma 8 sagt über `δ = 0` nichts. E₄ setzt Konzentration voraus.
- **`δ = 1`.** Satz 8′ (338 §4.1, jedes `K`, jeder Korang) gibt genau die Zweiteilung:
  - `ΣW ∈ W` ⇒ `τ_W = 1`;
  - sonst reines Phantom mit `M_W ≥ min(⌊p/2⌋, m_min) ≥ min(⌊p/2⌋, ⌈(p−1)/(λ−1)⌉)`.

  Ein reines Phantom widerlegt also (St\*) bei beschränktem `λ` (338 Korollar zu 8′). **Lemma 8 schließt Phantome nicht aus, es macht `δ = 1` zur Phantomfrage.** Satz H bzw. H_ent beantworten sie mit Lemma T und Z.
- **E₄ / 8E** gelten für jedes `K` mit Fenster `t` (`n(t) > t`). Ein reines Phantom liegt entweder als A3-Phantom in einer linearen Hyperebene, oder jede affine Hyperebene verfehlt `≥ t` Punkte. Bei `λ = 2` ist `t = p − 2`, wie bei der Normkurve. Bei großem `λ` schrumpft `t` (Lemma I₄), und die Aussage wird leer. Ferne Phantome erreicht E₄ nie.
- **Befund bei kleinen `p`** (338 E4, laut CP-SAT): keine reinen 1-Phantome bei `p = 5` (6 Familien) und `p = 7` (8 Familien, darunter alle entarteten). Das ist kein Satz für größere `p`.

**Was bei Entartung bleibt:** H_ent für `λ = 2` unter (T), (Wahl), (Y), (σ). Sonst gilt bei `δ = 1` die Phantomzweiteilung aus 8′. Phantome für `λ ≥ 3` oder bei verletzten Bedingungen sind offen. Für die Kette zu Lemma Z heißt das: Lifts mit stark entartetem `K` (eine reiche Ebene, eine reiche Gerade) brauchen ein eigenes Argument. Dieses wäre das Korang-4-Gegenstück zu Satz 6 (Blokhuis, reiche Spalten) aus Nr. 423, das 338 §2 als „nicht verfolgt“ führt.

---

## 6. Reproduktion

`bash scripts/fernziel/lemma_z_korang4_thas/run_all.sh` prüft `SHA256SUMS` und rechnet A1 und A2 (`p = 7, 11, 13`), A3 und A4 (`p = 13, 17, 19, 23, 29`). Nur Python-Standardbibliothek, deterministisch, etwa 5 min auf einem Kern (A1 und A2 bei `p = 13` je gut eine Minute). Die Ausgabe wird mit `referenz.txt` verglichen (ohne Zeiten). Mit `--p17` läuft zusätzlich A1 bei `p = 17` gegen `referenz_p17.txt`.

| Lauf | Datei | Inhalt | Belegart |
|---|---|---|---|
| A1 | `a1_ebene.py` | `(p−1)`- und `p`-Bögen in `PG(2,p)` außerhalb von Kegelschnitten, Klassen, Vollständigkeit | Rechnung exakt |
| A2 | `a2_hebung.py`, `normkurve.py` | Hebungen zu `p`-Bögen in `PG(3,p)`, Normkurventest | Rechnung exakt |
| A3 | `a3_invarianz.py` | Lemma P0 an Beispielen | Rechnung (Kontrolle) |
| A4 | `a4_bausteine.py`, `lines3.py` | `λ, ν, σ, N`, Bilanz (T), Bedingungen von H_ent | Rechnung exakt |

Hardware: 4 vCPU, je Lauf ein Kern, Python 3. Kein `ca3_search`-Lauf, `moves/sec` entfällt. Kein Array, keine Tabellenzelle.

## HANDOVER

```
HANDOVER
branch:      claude/festive-goldberg-2p525k (von main @ d997fff)
commit:      siehe git log (ein Commit: Dokument + Skripte)
target:      Lemma Z, Korang 4: Satz H (Nr. 435) auf alle nicht entarteten K; entartete K
live_record: keiner (Theorie; kein Array, keine Tabellenzelle)
run_log -3:  2026-12-29 GEGENLESE-NORMKURVE-SICHER | 2026-12-29 STAERKE5-Z2 | 2026-12-29 GEGENLESE-LEMMA-Z-TRANSPORT
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers 23/23; git diff main -- verifiers/ leer
files:       neu: docs/fernziel/LEMMA_Z_KORANG4_THAS_OPUS.md, scripts/fernziel/lemma_z_korang4_thas/
             (8 .py/.sh, referenz.txt, referenz_p17.txt, SHA256SUMS) / geaendert: keine / geschuetzte Pfade: leer
deviations:  Thas 1968 im Original nicht gelesen (Wortlaut ueber Hirschfeld-Thas 2025, Thm 4.4); Schranke
             des Auftrags (+9/4, p>81) dort nicht gefunden, gerechnet mit +11/4 (p>=127). Statt Thas traegt
             Ball-Lavrauw (p>=17) + Rechnung (p=13). Voloch nur als Zitat. Budget: Rechnung ca. 20 min + A1 p=17
             ca. 40 min, Repro ca. 5 min (--p17: +40 min). RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag).
unverified:  Lemma P0, Lemma K, Satz N (p>=17), Satz H_B, Teilsatz H_ent: Handbeweis C.
             Satz N p>=17 haengt an Ball-Lavrauw Thm 3 / Kor 8 (Preprint-Fassung v4 gelesen, Journal ungeprueft)
             und Segre. Satz H_B, H_ent unter Literaturinput Z (zwei unbegutachtete Preprints, wie Nr. 435).
             Abweichung q=7 (Abruf Kor. 8: 22 Klassen; Rechnung: 2) nicht am Original geklaert.
repro:       bash scripts/fernziel/lemma_z_korang4_thas/run_all.sh -> "OK: Ausgabe gleich referenz.txt"
             referenz.txt SHA-256 8de4eb9ec2b1c29c28ad3b4781a2f5c769ee834fd7013d99e0fd6b03c9c115ac
decision_question:
  A) Satz H_B als Nr. 435-Erweiterung zur Gegenlese (andere Familie): Lemma K, Satz N, Teilsatz H_ent;
     Vorhersage: haelt; Tabellenwert entfaellt (Theorie).
  B) Entartete K mit reicher Ebene/Gerade (Kegel+Punkt, lambda>=3): Gegenstueck zu Satz 6 (Blokhuis)
     im Korang 4; Vorhersage: offen, Phantome bei p=5,7 nicht vorhanden (338 E4); Tabellenwert entfaellt.
  C) delta >= 2 fuer die Normkurve (jetzt = alle Boegen); Vorhersage: Engpass Vorzeichen (347 Teil 2.3).
```
