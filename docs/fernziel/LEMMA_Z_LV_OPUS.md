Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Vermutung (LV) (Opus)

25.12.2026 · Claude Code (Anthropic, Opus) · Lesestand `main @ efa60ea` (nach #751) · Gegenstand: Vermutung (LV) aus [`GEGENLESE_KD_SPEKTRAL_OPUS.md`](GEGENLESE_KD_SPEKTRAL_OPUS.md), Teil 2, Punkt 1, als Eingang für Korollar S2a (THEOREMS Nr. 386). Skripte: [`scripts/fernziel/lemma_z_lv/`](../../scripts/fernziel/lemma_z_lv/) (`run_all.sh`, `SHA256SUMS`, 3 min 41 s auf 4 Kernen, Xeon 2,3 GHz; Python 3, numpy, ortools). THEOREMS, RUN_LOG, STATUS und FERNZIEL sind nicht geändert.

Notation wie in der Gegenlese: `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(n,2)`, `|S| = B + d`, `c = d/Q`, `h(k) = (k−1)(k−2)/2`, `L(S) = Σ_{x∉S} h(cov(x))` (Löcher zählen mit `h(0) = 1`), `κ(S) = L/(q²d)`. Ein **lateinischer Hyperwürfel** ist ein `P ⊆ [q]^n` mit genau einem Punkt auf jeder Koordinatengeraden, also ein Code mit Mindestabstand 2 und `q^{q+1}` Wörtern (Beispiel: `{Σ x_i = 0}` über `F_q` oder `Z_q`). `𝒫` ist die Klasse der blockierenden `S`, die in einem lateinischen Hyperwürfel liegen. Jede Teilmenge von `P` ist geradeneinfach.

---

## 0. Ergebnis

| Nr. | Aussage | Belegart |
|---|---|---|
| A | `L/(q²d) ≤ (q+1)/2` für jedes geradeneinfache blockierende `S`. Gleichheit gilt genau für lateinische Hyperwürfel. **(LV) ist in der gestellten Form falsch**, das beste `κ` ist `(q+1)/2`. | Handbeweis (C); exakt an `q = 4, 5, 7` |
| B | **Hüllenlöcher:** Liegt `S` in einem lateinischen Hyperwürfel `P`, so gilt `H₀ ≥ (q−1)B − d`. Allgemein gilt `H₀ ≥ (q−1)B − d − (q²+q−3)·|S∖P|`. | Handbeweis (C); Stichprobe |
| B1 | Jedes `S ∈ 𝒫` mit `d = cQ` hat `κ(S) ≥ (q−1)/c − 1/q²`. **Im Fenster verletzt jedes `S ∈ 𝒫` die Vermutung (LV) für große `q`.** | aus B |
| B2 | (LV) im Fenster `d ≤ CQ` mit Konstante `κ` ⇒ jedes Fensterarray hat für jedes `P` mindestens `(q−1−κC−C/q²)·B/(q²+q−3)` Zeilen außerhalb von `P`. Insbesondere folgt **Lemma Z auf `𝒫`**. Auf `𝒫` ist (LV) im Fenster gleichwertig zu Lemma Z auf `𝒫`. Lemma Z auf `𝒫` folgt aus Z-T (Nr. 57). | aus B (C) |
| C | **Auffüllen:** `S₀ ∈ 𝒫`, dazu `P ∩ Y` für disjunkte Teilwürfel `Y` mit `m` freien Spalten: Das gibt `L ≥ (q−1)B − d + Σ_Y (q−1)q^{m−1}h(m)`. | Handbeweis (C); exakt an allen Rechnungen |
| E | **Bau E** (Ebene plus Geraden): Für jede Primzahlpotenz `q` gibt es `S₀ ∈ 𝒫` mit `c₀ = q(q−1)`. Mit C folgt: Für jede Primzahlpotenz `q` gibt es ein `S` mit `d ≤ 2B` und `κ ≥ (q−1)²(q−2)/(2q(2q−1)) ∼ q/4`. **`κ` wächst mit `q` und mit dem Überschuss.** | Handbeweis (C); Bau geprüft an `q = 4, 5, 7` |
| R | **Rechnung:** Mengen in der Hülle mit `c = 6, 12, 24` für `q = 4, 5, 7` haben `κ = 1,125 / 1,200 / 0,924`. Bisher gemessen waren höchstens `κ = 0,65` (`q = 4`) und `0,50` (`q = 5`). Durch Auffüllen steigt `κ` bis `(q+1)/2 = 2,5 / 3 / 4`. | Rechnung, exakt (Zertifikate) |

**Kurz:** (LV) ist kein lokaler Hilfssatz. Die Verluste in der Hülle entstehen aus Löchern, nicht aus Dreifachüberdeckungen. Ein Beweis von (LV) im Fenster müsste Lemma Z auf der Hüllenklasse mitbeweisen, und das ist eine summierte Fassung von Z-T. Flächenform, lokale Flächenidentität und die Bilanzen N14, (V), (L), (FE), (E″) sind Identitäten oder gültige Ungleichungen für echte Mengen. Die Hüllenmengen aus R erfüllen sie also alle. Damit sind sie als Beweisweg für (LV) tot (Zeile `TQ-LV` in [`ANSAETZE.md`](../ANSAETZE.md)). Eine Reduktion zwischen (LV) und (St) habe ich in keiner Richtung gefunden (§5).

---

## 1. Zwei Formen von `L`

Für geradeneinfaches `S` sei `g(x)` die Zahl der Koordinatengeraden durch `x`, die einen Punkt von `S` enthalten. Für `x ∉ S` ist `g(x) = cov(x)`, für `s ∈ S` ist `g(s) = n`. Damit gelten:

- **Zeilenform:** `L = Σ_{x ∈ [q]^n} h(g(x)) − |S|·h(n)`. Jede Gerade mit einem Punkt von `S` erhöht `g` auf allen `q` Punkten um 1. Deshalb ist `Σ_x g(x) = qn|S|` fest.
- **Flächenform** (Gegenlese §2): `L = Σ_F (m_F−1)² − (q−1)B − (q²−q−4)d/2`, mit `Σ_F (m_F−1) = Jd` und `1 ≤ m_F ≤ q`.

`lv_core.py` prüft an jeder gerechneten Menge die Verlustidentität `Σ_F m_F(m_F−1) = (q−1)B + (q²+q−1)d + L` und die Flächenform exakt (ganzzahlig). Zur Kontrolle sind die Werte der Gegenlese reproduziert: `CA(4250;5,7,5)` hat `L = 14 125`, `κ = 0,502`; der `CA(362)`-Zeuge hat `L = 556`, `κ = 0,328`.

## 2. Satz A: scharfe globale Schranke

**Satz A.** Für jedes geradeneinfache blockierende `S ⊆ [q]^{q+2}` gilt

`L(S) ≤ ((q³+q²+2)/2)·d − (q−1)B`, also `L/(q²d) ≤ (q+1)/2 + 1/q² − (q−1)/c ≤ (q+1)/2`.

Gleichheit in der letzten Ungleichung gilt genau dann, wenn `S` ein lateinischer Hyperwürfel ist.

*Beweis.* Wegen `1 ≤ m_F ≤ q` ist `(m_F−1)² ≤ (q−1)(m_F−1)`, mit Gleichheit genau bei `m_F ∈ {1, q}`. In die Flächenform eingesetzt, mit `Σ(m_F−1) = Jd` und `(q−1)J − (q²−q−4)/2 = (q³+q²+2)/2`, folgt die erste Ungleichung. Die Geraden einer Richtung zerlegen `[q]^n` in `q^{q+1}` Geraden mit je höchstens einem Punkt. Also ist `|S| ≤ q^{q+1}`, `d ≤ (q−1)B` und `(q−1)/c ≥ 1/q²`. Gleichheit verlangt `d = (q−1)B`, also einen Punkt auf jeder Geraden. Dann ist jede Fläche voll (`m_F = q`), und beide Ungleichungen werden zu Gleichungen. ∎

*Rechnung* (`saetze.py`, Brüche): Der Paritätscode `{Σ x_i = 0}` hat `κ = 5/2, 3, 4` für `q = 4, 5, 7`, mit Gleichheit in Satz A. Dort gibt es keine Löcher; jeder Punkt außerhalb hat `cov = q+2`, also `L = (q−1)q^{q+1}·h(q+2)`.

*Folge.* (LV) mit absolutem `κ` ist für alle `S` falsch. Die Frage ist nur sinnvoll mit Schranke an den Überschuss. Satz A gibt dort `κ ≤ q(1/2 − 1/c) + O(1)`, das ist trivial von der Ordnung `q`.

## 3. Satz B: Löcher der Hülle

**Satz B.** Sei `P` ein lateinischer Hyperwürfel und `U = S ∖ P`, `S` geradeneinfach (blockierend wird nicht gebraucht). Dann gilt

`H₀(S) ≥ |P ∖ S| − (q+2)(q−1)|U| = (q−1)B − d − (q²+q−3)|U|`.

*Beweis.* Ein Punkt `x ∈ P ∖ S` hat keinen Nachbarn in `P`, denn `P` hat Mindestabstand 2. Ein Nachbar in `S` liegt also in `U`. Jedes `u ∈ U` hat `(q+2)(q−1)` Nachbarn. Höchstens so viele Punkte von `P ∖ S` verlieren deshalb ihre Locheigenschaft. Dazu kommt `|P ∖ S| = q^{q+1} − (|S| − |U|) = (q−1)B − d + |U|`. ∎

**Korollar B1.** Für `S ∈ 𝒫` gilt `L ≥ H₀ ≥ (q−1)B − d`, also `κ(S) ≥ (q−1)/c − 1/q²`. Für ein `S ∈ 𝒫` im Fenster `c ≤ C` heißt das `κ ≥ (q−1)/C − o(1)`, unbeschränkt in `q`.

**Korollar B2 ((LV) ⇒ Hüllenferne).** Gilt `L(S) ≤ κq²d` für ein geradeneinfaches blockierendes `S` mit `d ≤ CQ`, so hat `S` für jeden lateinischen Hyperwürfel `P`

`|S ∖ P| ≥ ((q−1)B − (1+κq²)d)/(q²+q−3) ≥ (q − 1 − κC − C/q²)·B/(q²+q−3) = (1 − O((κC+1)/q))·B/q`.

Insbesondere gilt dann für `q > 1 + κC + C/q²` kein Fensterarray in `𝒫` (**Lemma Z auf `𝒫`**). Umgekehrt ist (LV) auf `𝒫` leer erfüllt, wenn das Fenster in `𝒫` leer ist. Auf `𝒫` ist also „(LV) im Fenster für jedes `C`“ gleichwertig zu „Lemma Z auf `𝒫`“.

**Lemma Z auf `𝒫` folgt aus Z-T.** Sei `S ⊆ P`. Für jedes Symbol `a` ist `P_a = {y ∈ [q]^{q+1} : (y, a) ∈ P}` ein lateinischer Hyperwürfel in `[q]^{q+1}`, denn eine Gerade von `[q]^{q+1}` mit angehängtem `a` ist eine Gerade von `[q]^n`. `S_a = {y : (y, a) ∈ S} ⊆ P_a` trifft jede 2-Fläche von `[q]^{q+1}`, nämlich die Flächen von `[q]^n` mit `x_{q+2} = a`. Mit `b = q^{q−1}` ist `Σ_a (|S_a| − b) = |S| − qb = d`. Z-T (Nr. 57: `|S_a| − b = ω(b/q²)`) gibt also `d = ω(q·q^{q−3}) = ω(Q)`. ∎

*Einordnung.* Die Lifts aus §6 (`W` in einer Hyperebene von `F_q⁴`) liegen in der Teilklasse von Nr. 62 (Satz H, Nr. 61, mit `A = q²`). Für diese Teilklasse ist Lemma Z auf `𝒫` damit bewiesen: `qδ² ≥ (q−1)q² + (q−2)δ`, also `c₀ ≥ 4, 5, 7` für `q = 4, 5, 7` und `c₀ = Ω(q)` allgemein. Für jede `F_q`-lineare Hülle gibt Nr. 78 nur `s_a ≥ 2b/(q²+q)`, also `c ≥ 2q/(q+1)`. Die Rechnung liegt mit `c₀ = 6, 12, 24` darüber. Offen ist Lemma Z auf `𝒫` für nichtlineare `P` und für Mengen in `P`, die kein Lift sind. Das ist die summierte Fassung von Z-T.

*Zur Einordnung.* (LV) im Fenster gibt `H₀ ≤ L = O_C(B)`. Nr. 306 hat unbedingt nur `H₀ = O_C(qB)` (Lochbilanz), und die Hüllenmengen erreichen diese Ordnung (B1). Die Lücke zwischen `O_C(B)` und `O_C(qB)` ist genau die Hüllenklasse; sie entspricht der Rolle der Löcher in KV-H (Nr. 32, 57).

## 4. Satz C: Auffüllen und Wachstum mit dem Überschuss

**Satz C.** Sei `S₀ ⊆ P` blockierend. Seien `Y_1, …, Y_r` paarweise disjunkte Teilwürfel, `Y_j` mit `k_j` festen und `m_j = n − k_j ≥ 2` freien Spalten. Dann ist `S = S₀ ∪ ⋃_j (P ∩ Y_j)` geradeneinfach und blockierend, mit `d ≤ d₀ + Σ_j q^{m_j−1}` und

`L(S) ≥ (q−1)B − d + Σ_j (q−1)q^{m_j−1}·h(m_j)`.

*Beweis.* `S ⊆ P` ist geradeneinfach, und es blockiert, weil `S ⊇ S₀`. Die Löcher `P ∖ S` geben `(q−1)B − d` (Satz B). Ein Punkt `x ∈ Y_j ∖ P` liegt nicht in `P`, ist also kein Loch aus `P ∖ S`. Jede der `m_j` Geraden durch `x` in `Y_j` hat ihren `P`-Punkt in `P ∩ Y_j ⊆ S`. Also ist `g(x) ≥ m_j`, und `h` wächst ab 2. Es gibt `(q−1)q^{m_j−1}` solche `x`. ∎

Der Grenzertrag eines aufgefüllten Teilwürfels mit `m = q − O(1)` ist `ΔL/Δd ≈ (q−1)h(m) ≈ q³/2`, also `ΔL/(q²Δd) ≈ q/2`, und zwar bei jeder Größe des Teilwürfels.

**Bau E (Ebene plus Geraden).** Seien `u_1, …, u_{q+2} ∈ F_q³` paarweise verschieden, `D` die Menge der Richtungen `u_i − u_j` in `PG(2,q)`, und `S₀ = {x : Σx_i = 0, Σ x_i u_i ∈ W}`. Dann blockiert `S₀`, sobald `W ⊆ AG(3,q)` jede Gerade mit Richtung in `D` trifft. Die Bilder einer Fläche `{i, j}` in `P` sind die Geraden mit Richtung `u_i − u_j`. Es ist `|S₀| = |W|·q^{q−2}`, also `c₀ = |W| − q²`. Wegen `|D| ≤ C(q+2, 2) < q²+q+1` gibt es eine Richtung `e ∉ D`. Sei `π` eine Ebene durch 0, deren Ferngerade `e` enthält, und sei

`W = π ∪ ⋃_{t ≠ 0} (Gerade in Richtung e in der Parallelebene π + t)`.

Eine Gerade mit Richtung außerhalb der Ferngeraden von `π` trifft `π`. Eine Gerade mit Richtung `v ∈ D` auf der Ferngeraden liegt in einer Parallelebene. Dort trifft sie `π` selbst oder die Gerade in Richtung `e ≠ v`. Also ist `|W| = q² + q(q−1)` und `c₀ = q(q−1)`. Der Bau ist in `saetze.py` für `q = 4, 5, 7` direkt geprüft: Das Blockieren in `AG(3, q)` und das Blockieren von `S₀` in `[q]^n` sind exakt nachgerechnet. `q = 4` läuft über `F₄`.

**Korollar E.** Für jede Primzahlpotenz `q` und `1 ≤ r ≤ q²` gibt es ein geradeneinfaches blockierendes `S` mit `d ≤ (q(q−1) + rq)Q` und

`κ(S) ≥ r(q−1)²(q−2) / (2q²(q−1+r))`.

Dazu nimmt man Bau E und füllt `r` Teilwürfel mit `k = 2` festen Spalten auf. Mit `r = q` ist `d ≤ (2q²−q)Q < 2B` und `κ ≥ (q−1)²(q−2)/(2q(2q−1)) = q/4 − O(1)`. Bei `r = q²` (also `S = P`) sind es `(q+1)/2`. **`κ` ist also schon bei `d = Θ(B)` von der Ordnung `q`**, unbedingt.

## 5. Was das für die Kette heißt

1. **(LV) im Fenster ist so stark wie Lemma Z auf der Hüllenklasse.** S2a braucht `L ≤ λB`. Nach B2 enthält das Lemma Z auf `𝒫`, und zwar robust: Jedes Fensterarray liegt mindestens `≈ B/q` Zeilen von jedem lateinischen Hyperwürfel entfernt. Lemma Z auf `𝒫` folgt aus Z-T. Z-T ist offen und nur für periodische `F_q`-lineare Hüllen bis Rang 7 bewiesen (Nr. 61, 71, 96). Der Weg (LV) → S2a → (FC₀) umgeht Z-T also nicht, er enthält es.
2. **Kein Beweis über lokale Identitäten.** Flächenform, lokale Flächenidentität `Σ_{x∈F∖S} cov(x) = 2m_F(q−1) + Σ_{F′} m_{F′}`, N14, (V), (L), (FE), (E″) und die Lochbilanz gelten für jede echte Menge. Also gelten sie auch für die Hüllenmengen aus §6. Im Fenster geben Satz A und B zusammen für `𝒫` nur `c ≥ 4(q−1)q²/(q³+q²+4) = 4 − O(1/q)`, also nicht mehr als Nr. 315 (`c ≥ 4 − o(1)`) für alle Arrays. Aus `(q−1)B − d ≤ H₀ ≤ L` und Satz A folgt `4(q−1)B ≤ (q³+q²+4)d`.
3. **Die lokale Flächenidentität wird in der Hülle von Löchern gesättigt.** In einer Fläche `F` liegen `q` Punkte von `P`, davon `m_F` in `S`. Die übrigen `q − m_F` Punkte von `P ∩ F` sind Löcher mit `cov − 2 = −2`. Die Ungleichung `Σ_{F∖S}(cov−2) ≥ q(2m_F−q−1)` wird dort durch die Löcher ausgeglichen, nicht durch Punkte mit `cov ≥ 3`. Vermutung 2 aus Teil 2 der Gegenlese („Verlust sitzt nur an Flächen mit `m_F > (q+1)/2`, plus `O(cB)`“) ist damit für die Hülle falsch, sobald es dort Fensterarrays gibt: `H₀ ≥ (q−1)B − d ≫ cB`. Gerechnet: Die `q = 7`-Menge mit `c = 24` hat keine einzige schwere Fläche (`max m_F = 4 = (q+1)/2`), aber `L/B = 22,2` und `H₀ = 6 151 362 > (q−1)B − d = 4 537 890`.
4. **Zusatzinformation, die das Hüllenprofil töten müsste.** Das Profil „`S ⊆ P`, `d = CQ`“ erfüllt alle genannten Bilanzen. Für `q = 4` gibt es solche Mengen schon bei `c = 6`, und sie sind echt. Töten müsste es Lemma Z auf `𝒫`, zum Beispiel über Z-T für die Farbklassen `S_a ⊆ P_a` (§3). Für Mengen nahe einer Hülle (`|S ∖ P| ≤ (1−η)B/q`) braucht man die robuste Fassung, eine Aussage vom Typ KV-L für lange Arrays.
5. **(LV) und (St).** Eine Reduktion in einer der beiden Richtungen habe ich nicht gefunden. Der Grund: (St) misst die Matchingzahl der Abstand-2-Paare in einer Schicht. Der Verlust der Hüllenmengen kommt aus Löchern, also aus Punkten außerhalb von `S`, und erzeugt keine zusätzlichen Paare: In `S ∈ 𝒫` ist `Σ_F (m_F − 1) = Jd` wie in jedem Array, und Satz A bindet `L` an `Σ(m_F−1)²`, nicht an die Paarstruktur einer Schicht. Mein Versuch, für Hüllenmengen große Schicht-Matchingzahlen nachzuweisen, scheiterte: Die meisten Flächen haben dort `m_F = 1`. Nachgewiesen ist nur die Implikation (LV) ⇒ Lemma Z auf `𝒫` (B2). Sie kommt ohne (St) aus, während die bekannte Kette R″ (Nr. 371) (St) und (FC₀) braucht.
6. **Was als Vermutung noch trägt.** Sinnvoll ist (LV) nur außerhalb der Hülle: „(LV) für Fensterarrays mit `|S ∖ P| ≥ ηB/q` für jedes `P`“, zusammen mit Lemma Z auf `𝒫` als eigener Aussage (Z-T-Strang). Die Zerlegung `L = H₀ + Σ_{g≥3} h(g)` trennt die beiden Teile: Die Hülle trägt `H₀`, die bisherigen Messungen (Gegenlese §6) tragen fast nur `Λ₃`. Eine S2-Fassung, die Löcher nicht als Verlust zählt, sehe ich nicht. In der Hülle ist `P₂` wirklich etwa doppelt so groß wie in einem Array mit wenig Löchern, weil die Löcher die Überdeckungen auf die Punkte außerhalb von `P` drängen. Das gibt `2P₂ ≈ 2(q−1)B`. Die Schwäche von S2 dort ist also echt und kein Rechenartefakt.

## 6. Rechnung

**Aufbau.** Alle Mengen sind dichte 0/1-Felder auf `[q]^{q+2}` (`q = 7`: `7⁹ ≈ 4·10⁷` Punkte). Die Kennzahlen werden exakt gezählt (`lv_core.py`). Die Hüllenmengen sind Lifts `S₀ = {x ∈ P : Σ x_i u_i ∈ W}` mit `P = {Σ x_i = 0}` über `F_q` (`q = 4`: `F₄`). CP-SAT minimiert `|W|` in `AG(3,q)` (`hull_min.py`). Zertifikate (`u_i`, `W`) liegen in `zertifikate/`. `fill.py` rechnet jedes Zertifikat nach und füllt auf. Jede Zeile der Tabellen ist mit Satz A, Satz B (`H₀ ≥ |P∖S|`) und Satz C geprüft.

**Kleinste gefundene Hüllenmengen** (Lifts vom Rang 3, entspricht Korang 4 mit `W` in einer Hyperebene):

| `q` | `|S₀|` | `c₀` | untere Schranke Nr. 62 | `L/B` | `H₀` | `Λ₃` | `max m_F` | `κ` | Schranke B1 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 352 | 6 | 4 | 6,750 | 672 | 1 056 | 3 | **1,125** | 0,438 |
| 5 | 4 625 | 12 | 5 | 14,400 | 14 000 | 21 000 | 4 | **1,200** | 0,293 |
| 7 | 1 226 911 | 24 | 7 | 22,163 | 6 151 362 | 8 773 254 | 4 | **0,924** | 0,230 |

Bau E (`c₀ = q(q−1)`) gibt `κ = 0,938 / 1,280 / 0,918`. Zum Vergleich die größten bisher gemessenen Werte (Gegenlese §6): `q = 4`: `κ = 0,653` bei `c = 9,25`; `q = 5`: `κ = 0,502` bei `c = 9`. In einem Vorlauf ohne abgelegtes Log fanden Lifts vom Rang 4 (`W ⊆ F_q⁴`, `c₀ = (|W| − q³)/q`) nichts Besseres: `c₀ = 6; 17; 39,1`.

**Auffüllen** (Auszug aus `out/fill_q*.csv`; `Y(k)` hat `k` feste Spalten):

| `q` | Menge | `c` | `L/B` | `κ` |
|---:|---|---:|---:|---:|
| 4 | `S₀` | 6,00 | 6,75 | 1,125 |
| 4 | `S₀ ∪ (P∩Y(3))` | 6,63 | 7,56 | 1,141 |
| 4 | `S₀ ∪ (P∩Y(2))` | 8,63 | 11,09 | 1,285 |
| 4 | vier `Y(2)` | 16,50 | 28,97 | 1,756 |
| 4 | `P` | 48 | 120 | 2,500 |
| 5 | `S₀` | 12,00 | 14,40 | 1,200 |
| 5 | `S₀ ∪ (P∩Y(2))` | 15,52 | 21,57 | 1,390 |
| 5 | fünf `Y(2)` | 29,60 | 59,87 | 2,023 |
| 5 | `P` | 100 | 300 | 3,000 |
| 7 | `S₀` | 24,00 | 22,16 | 0,924 |
| 7 | `S₀ ∪ (P∩Y(2))` | 29,51 | 37,88 | 1,284 |
| 7 | sieben `Y(2)` | 62,57 | 157,78 | 2,522 |
| 7 | `P` | 294 | 1 176 | 4,000 |

**Ohne Hüllenbedingung, `q = 4`** (`tausch_q4.py`, simulierte Abkühlung bei festem `|S|`, 300 000 Züge): Ein Zug entfernt `p` und fügt ein Loch ein, das alle nur von `p` blockierten Flächen trifft.

- `S₀` (352) ist starr: kein zulässiger Zug.
- Der `CA(362)`-Zeuge kommt nur von `L = 556` auf `558`.
- Bei gleicher Größe 362 hat `S₀ ∪ (P∩Y(3))` den Wert `L = 1936`, nach der Suche `1958` (`κ = 1,155`).
- Bei 394 und 436 Zeilen findet die Suche nichts über den Auffüllmengen.

Die Mengen mit großem `κ` bei kleinem `c` sind in diesen Läufen alle Hüllenmengen. Ein Versuch, `L` mit CP-SAT direkt zu maximieren (Zeilenform, `AddElement`), lieferte in 60–90 s auch mit vollständigem Hinweis keine Lösung (`UNKNOWN`). Er ist nicht abgelegt.

**Antwort auf die Frage aus Ziel 1.** `κ` bleibt nicht beschränkt.
- Über alle `S` ist das Maximum genau `(q+1)/2` (Satz A).
- Mit dem Überschuss wächst `κ` unbedingt auf Ordnung `q`, schon bei `d = Θ(B)` (Korollar E).
- Im Fenster (`c = O(1)`) ist die Frage auf der Hüllenklasse dieselbe wie Lemma Z auf der Hüllenklasse (B2). Bei `q ≤ 7` liegen die kleinsten Hüllenmengen bei `c = 6, 12, 24`, also nicht im asymptotischen Fenster. Für große `q` belegen die Zahlen nichts.

**Reproduktion.** `scripts/fernziel/lemma_z_lv/run_all.sh`. Die Suche für `q = 4, 5` ist deterministisch (CP-SAT mit verschränkten Workern und deterministischer Zeit) und reproduziert die Zertifikate bytegleich (`cmp`). Das `q = 7`-Zertifikat (`c₀ = 24`) stammt aus einem Lauf mit Wanduhr und vier freien Workern (`python3 hull_min.py 7 3 20 3 --wand`, Log `out/hull_q7_wand.log`). Dieser Lauf ist nicht bytegleich wiederholbar. Der deterministische Lauf findet bei `q = 7` nur `c₀ = 42` (Bau-E-Niveau). Das Zertifikat selbst wird in jedem Lauf exakt nachgerechnet.

## 7. Offene Punkte

- **Lemma Z auf `𝒫`** (summiertes Z-T) für nichtlineare Hüllen und Nicht-Lifts. Das ist die Bedingung, unter der (LV) im Fenster überhaupt wahr sein kann.
- **Robuste Fassung von B2:** (LV) für Fensterarrays fern jeder Hülle. Gegenstück zu KV-L.
- **Kleinstes `c₀` in `𝒫`:** gerechnet `6, 12, 24`, Bau E `q(q−1)`, Nr. 62 `Ω(q)`. Gäbe es eine Familie mit `c₀ = o(q)`, so wäre (LV) schon bei `c = o(q)` mit `κ → ∞` falsch (B1).
- Alle Aussagen in §§2–5 sind Handbeweise des Autors ohne Gegenlese (C).
