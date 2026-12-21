# Unabhängige Gegenlese: Nr. 320–322 (`R4_GEGENLESE_320_322_GEMINI.md`)

- **Datum:** 21.12.2026
- **Prüfer:** Gemini 4 Helium (Reasoning: high)
- **Modellwechsel gegeben:** Ja. Nr. 320–322 stammen von Fable ([`R4_MDS_MOONSHOT_FABLE.md`](R4_MDS_MOONSHOT_FABLE.md), PR #573); Kurzabnahme von Claude ([`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md), Nachtrag 131, PR #574).
- **Branch:** `gemini/gegenlese-320-322` (Basis `main` @ `9e374bb`, Stand nach Merge von PR #574)
- **Geprüfte Dokumente und Skripte:**
  - [`docs/fernziel/R4_MDS_MOONSHOT_FABLE.md`](R4_MDS_MOONSHOT_FABLE.md): Nr. 320 (Satz A, §3.2, mit Korollaren §3.3), Nr. 321 (Satz A⁺, §3.5), Nr. 322 (Lemma T, §3.6, inkl. Folgerungen T1, T2)
  - [`docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) (Nachtrag 131)
  - [`scripts/fernziel/mds_moonshot/check.py`](../../scripts/fernziel/mds_moonshot/check.py), [`output.txt`](../../scripts/fernziel/mds_moonshot/output.txt), [`SHA256SUMS`](../../scripts/fernziel/mds_moonshot/SHA256SUMS)
  - Bestehender Repo-Abgleich: [`docs/fernziel/LITERATURWACHE_317_DOT.md`](LITERATURWACHE_317_DOT.md), [`docs/fernziel/MDS_GEGENLESE_317_GEMINI.md`](MDS_GEGENLESE_317_GEMINI.md)
- **Eigener Prüfcode:** [`scripts/fernziel/gegenlese_320_322/`](../../scripts/fernziel/gegenlese_320_322/) (`verify.py`, `output.txt`, `SHA256SUMS`)
- **Nicht geändert:** `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/`.

---

## Teil 1 – Urteil

### Gesamturteil je Nummer

| Nr. | Aussage (Fable) | Urteil | Begründung |
|---|---|---|---|
| **Nr. 320** | Satz A (§3.2) samt Korollaren A1–A3 (§3.3) | **trägt mit Korrektur** | Satz A (§3.2) und Korollar A1 tragen vollständig; die Übersetzung `OA(q³; 3, q+1, q) ⇔ Laguerre-Ebene` und Steinke 1992 (alle Ableitungen abgedeckt) sind korrekt. **Korrekturbedarf:** Korollar A2 lässt `q ≥ 5` aus und ist für `q = 3` falsch (**K1**); Präzisierungen an §3.3/§3.10 (**K4**). |
| **Nr. 321** | Satz A⁺ (§3.5) samt Folgerung `CAN(t, q+t−2, q) ≥ q^t + q^{t−3}` | **trägt mit Korrektur** | Fallunterscheidung, Exaktheit, Segre-Bild von `G` und `G' \ M`, Bilanz `N ≥ q^4 + (q−1)q²` und die Verkürzungs-/Partitionsfolgerung tragen vollständig. Die Bilanzprobe am Existenzfall `RS[q+1, 4]_q` (`k = q+1`) ergibt exakt `q^4 = q^4`. **Korrekturbedarf:** Notationskollision `N` (**K2**), Begründungsschärfung für `G' \ M` (**K3**), Einordnungshinweis für `q = 5, t = 5` (**K8**). |
| **Nr. 322** | Lemma T (§3.6) samt Folgerungen T1, T2 | **trägt mit Korrektur** | Alle algebraischen Schritte (Momente, Parität, `u ∈ {0, 2}` bzw. `{1, q+1}`, `#{u = q+1} = (q−1)|E|`), T1 (lateinische Hülle) und T2 (Überdeckungsradius 2) tragen vollständig und sind zusätzlich direkt, über Syndrome (bis `q = 13`) und an einem Nicht-Kegelschnitt-9-Bogen in `PG(2, 8)` bestätigt. **Korrekturbedarf:** Existenzhinweis gilt nur für Primzahlpotenzen (**K5**), ausgelassener Einzeiler `d(y, E) ≤ 3` (**K6**), Docstring-Reste in `check.py` (**K7**). |

---

### (a) Detailprüfung Nr. 320 – Satz A (§3.2) und Korollare (§3.3)

1. **Ist der Zweierschnitt `𝔄_{ab}` wirklich eine affine Ebene der Ordnung `q`?** — **Ja.**
   - Punkte: `P × [q]` mit `|P| = q`, also `q²` Punkte.
   - Geraden: `|N| = q²` Graphen `{(p, w_p) : p ∈ P}` (`w ∈ N`, da Index 1 bei Stärke 4 nach Fixieren zweier Spalten genau `q²` Zeilen lässt) sowie `q` Senkrechten `{p} × [q]`, zusammen `q² + q`.
   - Jede Gerade trägt genau `q` Punkte; die `q²` Graphen sind paarweise verschieden, da zwei verschiedene `w, w' ∈ N` in `{1, 2}` übereinstimmen, also auf `P` höchstens in `3 − 2 = 1 < q` Stelle übereinstimmen.
   - **Verbindungsgerade:** Zwei verschiedene Punkte `(p₁, y₁), (p₂, y₂)` liegen für `p₁ = p₂` auf genau der Senkrechten `{p₁} × [q]` (auf keinem Graphen) und für `p₁ ≠ p₂` auf keiner Senkrechten und genau einem Graphen (OA-Eigenschaft auf `{1, 2, p₁, p₂}`).
   - **Parallelenaxiom (Playfair):** Zu `x = (p₀, y₀)` und einer Senkrechten `L = {p₁} × [q]` (`p₁ ≠ p₀`) ist `{p₀} × [q]` die einzige zu `L` disjunkte Gerade durch `x`. Zu `x` und einem Graphen `w ∈ N` (`y₀ ≠ w_{p₀}`) gehen `q` Graphen durch `x`; für jedes `p ∈ P \ {p₀}` bestimmt `(p, w_p)` einen eindeutigen Graphen durch `x` und `(p, w_p)`. Diese `q − 1` Graphen sind paarweise verschieden (sonst `≥ 2` Übereinstimmungen auf `P`), also bleibt exakt `1` zu `w` disjunkter Graph durch `x`.
   - Reichhaltigkeit gilt wegen `q ≥ 5 ≥ 2`.

2. **Gilt die Normierung über die Kollineationsgruppe?** — **Ja.**
   - Ist `𝔄_{ab} ≅ AG(2, q)` via einer Kollineation `φ`, so bildet `φ` die Parallelklasse der Senkrechten auf eine der `q + 1` Parallelklassen von `AG(2, q)` ab.
   - `GL(2, q) ≤ AGL(2, q)` wirkt transitiv auf den Parallelklassen von `AG(2, q)`. Nach Nachschalten einer geeigneten Kollineation sind die Bilder der Senkrechten genau `{x} × 𝔽_q` (`x ∈ 𝔽_q`).
   - Damit induziert `φ` eine Bijektion `π : P → 𝔽_q` und **je Spalte `p ∈ P`** eine Bijektion `σ_p : [q] → 𝔽_q`. Solche spaltenweisen Umbenennungen sind erlaubte Code-/OA-Äquivalenzen (`S_q ≀ S_n`), lassen Spalten `1, 2` unverändert und erhalten alle Übereinstimmungszahlen auf `P`.
   - Die übrigen `q` Parallelklassen von `𝔄_{ab}` (also die Graphen von `N`) werden bijektiv auf die `q` nichtsenkrechten Parallelklassen `{(x, mx + k) : x ∈ 𝔽_q}` (`(m, k) ∈ 𝔽_q²`) abgebildet.

3. **Ist die Anwendung von Segre korrekt (Bogen mit Fernpunkt `V`, Tangente in `V` = Ferngerade)?** — **Ja.**
   - Einbettung `AG(2, q) ↪ PG(2, q)` mit `[x : y : 1]`, Ferngerade `ℓ_∞ : Z = 0`, Fernpunkt der Senkrechten `V = [0 : 1 : 0]`.
   - Für `c ∈ C` mit `c₁ = a, c₂ ≠ b` sei `S_c = {[x : f_c(x) : 1] : x ∈ 𝔽_q} ∪ {V}`, also `|S_c| = q + 1`.
   - Schnitt mit jeder Geraden `L` von `PG(2, q)`:
     - `L = ℓ_∞`: `L ∩ S_c = {V}` (Größe `1`).
     - `L` senkrecht (`X = x₀ Z`): `L ∩ S_c = {V, [x₀ : f_c(x₀) : 1]}` (Größe `2`).
     - `L` nichtsenkrecht affin (`Y = mX + kZ`): enthält `V` nicht; ihre affinen Punkte sind der Graph eines `w ∈ N`. Da `c` und `w` in Spalte `1` übereinstimmen und in Spalte `2` nicht, haben sie auf `P` höchstens `3 − 1 = 2` Übereinstimmungen, also `|L ∩ S_c| ≤ 2`.
   - Somit ist `S_c` ein `(q+1)`-Bogen (Oval) in `PG(2, q)`. Da `q` **ungerade** ist, ist `S_c` nach Segre (1955) ein irreduzibler Kegelschnitt `aX² + bY² + cZ² + dXY + eXZ + fYZ = 0`.
   - `V ∈ S_c` erzwingt `b = 0`. Die Polare (Tangente) in `V` ist `dX + fZ = 0`. Da `ℓ_∞` (`Z = 0`) das Oval nur in `V` trifft, ist `ℓ_∞` die eindeutige Tangente in `V`, also `d = 0, f ≠ 0`.
   - Normierung `f = −1` gibt `YZ = uX² + vXZ + wZ²`. Für `u = 0` zerfällt die Form in `Z(Y − vX − wZ)` (entartet), also `u ≠ 0` und affin `f_c(x) = ux² + vx + w` mit `(u, v, w) ∈ 𝔽_q^× × 𝔽_q²`.
   - Es gibt exakt `(q−1)q²` solche Parabeln; wegen `q ≥ 3` liefern verschiedene Tripel `(u, v, w)` verschiedene Funktionen auf `𝔽_q` (bestätigt in `verify.py` §3 für `q = 3, 5, 7`).

4. **Stimmt die Zählung `2(q−1)q²` gegen `(q−1)q²`?** — **Ja (und `q ≥ 5` ist scharf).**
   - Sorte 1 (`c₁ = a, c₂ ≠ b`) hat `(q−1)q²` Zeilen (für jedes `β ≠ b` genau `q²` Zeilen wegen Stärke 4).
   - Sorte 2 (`c₁ ≠ a, c₂ = b`) hat `(q−1)q²` Zeilen; die beiden Sorten sind disjunkt (`c₁ = a` vs. `c₁ ≠ a`), zusammen `2(q−1)q²` Zeilen.
   - Analog zu Sorte 1 trifft jedes `c` aus Sorte 2 jedes `w ∈ N` in Spalte `2` und nicht in Spalte `1`, also auf `P` an höchstens `2` Stellen, und schränkt sich daher ebenfalls auf eine Parabel ein.
   - Schubfachprinzip: Zwei verschiedene Zeilen aus Sorte 1 ∪ Sorte 2 haben dieselbe Einschränkung auf `P`, stimmen also an mindestens `|P| = q` Stellen überein. Für `q ≥ 5` (tatsächlich schon `q ≥ 4`) verletzt das die Grenze `t − 1 = 3`.
   - **Schärfe von `q ≥ 5`:** Für `q = 3` existiert `OA(3⁴; 4, 5, 3)` (`[5, 4, 2]_3`), `verify.py` §2 bestätigt `|Sort1| = |Sort2| = 18` mit vollständigem Überlapp auf `|P| = 3 = t − 1` Stellen. Deshalb ist `q ≥ 5` in Korollar A2 zwingend (**K1**).
   - **Schärfe bei Länge `q + 1` (§3.2 Z. 112):** Beim `RS[q+1, 4]_q` fehlt eine Spalte (`x_∞`), sodass eine zweite Tangente `X = x_∞ Z` an `V` entsteht. Beide Tangenten liefern je `(q−1)q²` Kegelschnitte (`verify.py` §3: `100 + 100` bei `q = 5`, `294 + 294` bei `q = 7`), passend zu den `2(q−1)q²` Zeilen.

5. **Übersetzung `OA(q³; 3, q+1, q) ⇔ Laguerre-Ebene` und Abdeckung durch Steinke 1992 (Korollar A1, `q = 9`)?** — **Ja (mit Präzisierung K4).**
   - `⇒`: Punkte `[q+1] × [q]`, Erzeugende `{j} × [q]`, Kreise = Zeilen (`q³`, paarweise verschieden ab `q ≥ 2`). (G) und (C) folgen direkt, (J) aus Stärke 3, Index 1. Berühraxiom (B2): Durch `p = (j₀, K_{j₀}) ∈ K` und `x = (j₁, a₁) ∉ K` (`j₁ ≠ j₀`) gehen `q` Kreise; die `q − 1` übrigen Erzeugenden liefern über `K` genau `q − 1` paarweise verschiedene Sekantenkreise (sonst 3 gemeinsame Punkte mit `K`, also `= K`, Widerspruch zu `x ∉ K`); der verbleibende Kreis ist der eindeutige Berührkreis. Nicht-Entartung gilt ab `q ≥ 2`.
   - `⇐`: Nummeriere die `q + 1` Erzeugenden mit `[q+1]` und die `q` Punkte je Erzeugender mit `[q]`. Jeder Kreis liefert nach (C) ein Wort in `[q]^{q+1}`; nach (J) erscheint jedes Tripel aus drei verschiedenen Spalten genau einmal, also `OA(q³; 3, q+1, q)` vom Index 1.
   - `𝔄_{ab}` ist tatsächlich die abgeleitete affine Ebene von `C_1^a` im Punkt `(2, b)` (Punkte nicht parallel zu `(2, b)` = `P × [q]`, Kreise durch `(2, b)` = `N`, übrige Erzeugende = Senkrechten).
   - **Steinke 1992 deckt alle Laguerre-Ebenen der Ordnung 9 ab:** Laut der Primärstellenprüfung in [`LITERATURWACHE_317_DOT.md`](LITERATURWACHE_317_DOT.md) §1 (Originalscan *Ars Combinatoria* 34 (1992), 257–267, Theorem C, S. 259) heißt es einschränkungsfrei: *„A Möbius plane or a Laguerre plane of order 9 is miquelian.“* Theorem A schließt Hall-, duale Hall- und Hughes-Ebene explizit als abgeleitete Ebenen aus (keine Einschränkung auf Elations- oder ovoidale Ebenen). Zudem ist das durch die dreifache Rechnung (Opus, Claude, Gemini; LKT 1991; max. `216 < 648` Ovale je Fahne in allen drei nicht-desarguesschen Ebenen) unabhängig von Steinke bestätigt.
   - **Korollar A1 (`q = 5, 7`):** Jede affine Ebene der Ordnung 5 oder 7 ist desarguessch (klassisch). Trägt.
   - **Korollar A3:** Ein Gegenbeispiel zu `t = 4`, `k = q+2` (`q ≥ 5` ungerade; Vermutung ab `q ≥ 7`) enthält `q(q+2)` verkürzte Laguerre-Ebenen `C_i^a`. Jede davon hat `q(q+1)` Punkte `(j, b)` (`j ≠ i`), deren abgeleitete Ebene `𝔄_{(i,a),(j,b)}` nach Satz A nicht desarguessch ist. Damit schließt schon Satz A allein jede desarguessche Ableitung aus (**K4**). Die zitierte Aussage von Chen–Kaerlein (1973) ist korrekt (Prop. 2.3 in der Sekundärquelle `ajc.maths.uq.edu.au/download/8/ocr-ajc-v8-p77.pdf`, Ref. [4]); Satz A selbst nutzt im Wesentlichen genau deren Segre-Abzählargument.

---

### (b) Detailprüfung Nr. 321 – Satz A⁺ (§3.5)

1. **Fallunterscheidung (exakte Symbole in zwei Spalten / höchstens einer):** — **Vollständig.**
   - In jedem `CA(N; 4, q+2, q)` muss jedes Symbol `s` in jeder Spalte `i` zusammen mit allen `q³` Tripeln auf drei weiteren Spalten erscheinen, also `m_i(s) ≥ q³`.
   - Ein Symbol heißt exakt, falls `m_i(s) = q³`; nicht exakt bedeutet also `m_i(s) ≥ q³ + 1`.
   - Fall 1: Mindestens zwei verschiedene Spalten enthalten je ein exaktes Symbol (o. B. d. A. `a` in Spalte 1, `b` in Spalte 2).
   - Fall 2: Höchstens eine Spalte enthält ein exaktes Symbol. Wegen `k = q + 2 ≥ 7 ≥ 2` gibt es mindestens eine Spalte `j` ohne exaktes Symbol, also `N = Σ_s m_j(s) ≥ q(q³ + 1) = q^4 + q`.

2. **Exaktheit ⇒ `OA(q³; 3, q+1, q)` mit Index 1:** — **Ja (auch mit möglichen Zeilen-Duplikaten im CA).**
   - Die `q³` Zeilen mit `c₁ = a` (Multimenge `G`, projiziert auf `{2, …, q+2}`) müssen auf jedem Spaltentripel alle `q³` Wertetripel mindestens einmal überdecken. Wegen `|G| = q³` tritt jedes Wertetripel **genau einmal** auf (daher auch keine Duplikate in `G`, da `q + 1 ≥ 6 ≥ 3`).
   - Analog ist `G'` (Zeilen mit `c₂ = b`, projiziert auf `{1, 3, …, q+2}`) ein `OA(q³; 3, q+1, q)` vom Index 1.
   - Da `G` ein OA der Stärke 3 ist, kommt `b` in Spalte 2 von `G` genau `q²`-mal vor, also `|G ∩ G'| = q²` und `|G' \ (G ∩ G')| = q³ − q² = (q−1)q²`.

3. **Bild von `G` und `G' \ (G ∩ G')` auf `P` nur quadratische Viertupel:** — **Ja (mit Begründungsschärfung K3).**
   - Sei `M := G ∩ G'` (zur Vermeidung der Kollision mit `N`, **K2**).
   - `𝔄_{ab}` (gebildet aus `M|_P` und den Senkrechten) ist die abgeleitete affine Ebene von `G` in `(2, b)`, nach Voraussetzung also desarguessch.
   - Nach Koordinatisierung wie in §3.2 gilt `M|_P = {x ↦ mx + k : m, k ∈ 𝔽_q}`, und für jedes `c ∈ G \ M` (`c₁ = a, c₂ ≠ b`) liefert die OA-Eigenschaft von `G` höchstens `2` Übereinstimmungen mit jedem `w ∈ M` auf `P`. Nach Segre liegt `c|_P` in den `(q−1)q²` Parabeln `ux² + vx + w` (`u ≠ 0`). Damit ist `G|_P = 𝒫_2` (alle `q³` Polynome vom Grad `≤ 2`).
   - Für jedes `c' ∈ G' \ M` (`c'₁ ≠ a, c'₂ = b`) gilt analog wegen der OA-Eigenschaft von `G'` auf `{1} ∪ P` und `M ⊆ G'`, dass `c'` jedes `w ∈ M` auf `P` in höchstens `2` Stellen trifft. **In derselben Koordinatisierung von `𝔄_{ab}`** ist also `c'|_P ∪ {V}` ein `(q+1)`-Bogen mit Tangente `ℓ_∞`, nach Segre daher ebenfalls eine Parabel in `𝒫_2` (**K3**).

4. **Bilanz `N ≥ q^4 + (q−1)q²`:** — **Ja.**
   - Wähle 4 Spalten `x₁, x₂, x₃, x₄ ∈ P` (möglich wegen `|P| = q ≥ 5 ≥ 4`).
   - Zwei verschiedene Polynome in `𝒫_2` stimmen in höchstens `2 < 4` Stellen überein; daher gibt es exakt `|𝒫_2| = q³` quadratische Viertupel und exakt `q^4 − q³` nichtquadratische Viertupel.
   - Die disjunkten Zeilenmengen `G` (`|G| = q³`) und `G' \ M` (`|G' \ M| = (q−1)q²`) tragen auf `P` ausschließlich Elemente von `𝒫_2`, überdecken also **keines** der `q^4 − q³` nichtquadratischen Viertupel.
   - Die verbleibenden Zeilen müssen alle `q^4 − q³` nichtquadratischen Viertupel überdecken, benötigen also mindestens `q^4 − q³` Zeilen:
     $$N = |G| + |G' \setminus M| + |CA \setminus (G \cup G')| \ge q^3 + (q-1)q^2 + (q^4 - q^3) = q^4 + (q-1)q^2.$$

5. **Folgerung `CAN(t, q+t−2, q) ≥ q^t + q^{t−3}`:** — **Ja (Einordnungshinweis K8).**
   - In einem `CA(N; t, q+t−2, q)` (`t ≥ 4`) partitioniert das Festhalten von `t − 4` Spalten die Zeilen in `q^{t−4}` disjunkte Blöcke. Jeder Block ist auf den übrigen `q + 2` Spalten ein `CA(·; 4, q+2, q)`, hat nach Satz A⁺ (für `q ∈ {5, 7, 9}`) also mindestens `q^4 + q` Zeilen.
   - Aufsummieren ergibt `N ≥ q^{t−4}(q^4 + q) = q^t + q^{t−3}`. (Zahlen in `verify.py` §4: `t = 4`: `630, 2408, 6570`; `t = 5`: `3150, 16856, 59130`; `t = 6`: `15750, 117992, 532170`. Zu `q = 5, t = 5` siehe **K8**.)

6. **Rechnerische Probe der Bilanz am Existenzfall `k = q + 1` (`RS[q+1, 4]_q`):** — **Exakte Gleichheit `q^4 = q^4` bestätigt.**
   - In `PRS(q+1, 4)_q` (Spalten `𝔽_q ∪ {∞}`) wurden `c₀ = 0` (`G`) und `c_∞ = 0` (`G'`) fixiert; dann hat `P = 𝔽_q \ {0}` Größe `q − 1 ≥ 4`.
   - Nach spaltenweiser Division durch `x ∈ P` wird `M = G ∩ G'` zu allen `q²` Geraden `a₁ + a₂ x`, `G \ M` zu allen `(q−1)q²` Parabeln `a₁ + a₂ x + a₃ x²` (`a₃ ≠ 0`, Tangente `Z = 0`) und `G' \ M` zu allen `(q−1)q²` Hyperbeln `a₀/x + a₁ + a₂ x` (`a₀ ≠ 0`, Tangente `X = 0`).
   - Im Unterschied zu `k = q + 2` (wo Segre `G' \ M ⊆ 𝒫_2` erzwingt) sind Parabeln und Hyperbeln hier **disjunkt** (`|𝒫_2 ∩ Hyp| = 0`), auch nach Projektion auf 4 Spalten in `P`!
   - Ergebnisse aus `verify.py` §4:

     | `q` | `|G|` | `|G' \ M|` | `|𝒫_2|_4|` | `|Hyp|_4|` | `|𝒫_2 ∩ Hyp|` | fehlend | Bilanz = `|G| + |G' \ M| + fehlend` | `q^4` |
     |---:|---:|---:|---:|---:|---:|---:|---:|---:|
     | 5 | 125 | 100 | 125 | 100 | 0 | 400 | **625** | 625 |
     | 7 | 343 | 294 | 343 | 294 | 0 | 1764 | **2401** | 2401 |
     | 9 | 729 | 648 | 729 | 648 | 0 | 5184 | **6561** | 6561 |

   - Dieselbe Bilanzmethode lässt bei `k = q + 1` exakt die bekannte Gleichheit `N = q^4` zu; der Überschuss `(q−1)q²` bei `k = q + 2` entsteht exakt durch das Wegfallen der zweiten Tangente.

---

### (c) Detailprüfung Nr. 322 – Lemma T (§3.6) gegen die Kontrollen

1. **Beweisprüfung (jeder Schritt nachgerechnet):**
   - `|E| = q^{q−2}`, `d_min(E) = 4` ⇒ 1-Kugeln disjunkt, je Größe `1 + (q+1)(q−1) = q²` ⇒ `|Y| = |E|(q³ − q²) = |E|q²(q−1)`. Exakt.
   - Disjunktheit der Paare in `M(y)`: Teilten `e ≠ e'` im Abstand 2 zu `y` eine Koordinate `i ∈ D_y(e) ∩ D_y(e')`, wäre `d(e, e') ≤ |D_y(e) ∪ D_y(e')| ≤ 3 < 4`. Exakt.
   - `∑_Y |M| = |E| C(q+1, 2) (q−1)²` (jedes `y` mit `d(y, e) = 2` liegt in `Y` wegen `d_min = 4`) ⇒ `𝔼_Y[|M|] = (q+1)(q−1)/(2q)`. Exakt.
   - `A₄ = C(q+1, q−3)(q−1) = C(q+1, 4)(q−1)` für **jeden** (auch nichtlinearen) `(q+1, q^{q−2}, 4)_q`-MDS-Code (je `q − 3` Stellen fixieren ergibt exakt `q − 1` verschiedene `e' ≠ e`, alle im Abstand 4).
   - Jedes geordnete Paar `(e, e')` im Abstand 4 erzeugt genau `C(4, 2) = 6` Wörter `y ∈ Y` mit `d(y, e) = d(y, e') = 2` ⇒ `∑_Y |M|(|M| − 1) = 6|E| C(q+1, 4)(q−1)` ⇒ `𝔼_Y[|M|(|M| − 1)] = (q+1)(q−1)(q−2)/(4q)` ⇒ `𝔼_Y[|M|²] = (q+1)(q−1)/4`. Exakt.
   - Mit `u = q + 1 − 2|M|`: `𝔼_Y[u] = (q+1)/q` und `𝔼_Y[u(u−2)] = (q²−1) − 4q · (q+1)(q−1)/(2q) + 4 · (q+1)(q−1)/4 = 0`. Exakt.
   - **(2) `q` ungerade:** `u` gerade ⇒ `u(u−2) ≥ 0`, Gleichheit nur für `u ∈ {0, 2}`. Exakt (und erzwingt die Anteile `p₀ = (q−1)/(2q)`, `p₂ = (q+1)/(2q)`).
   - **(3) `q` gerade:** `u` ungerade, `1 ≤ u ≤ q+1` ⇒ `0 ≤ u−1 ≤ q`. `𝔼[(u−1)²] = 1 = q 𝔼[u−1]` ⇒ `𝔼[(u−1)(q − (u−1))] = 0` ⇒ `u ∈ {1, q+1}`. Anzahl `u = q+1`: `|Y| · (1/q) / q = (q−1)|E|`. Dass diese genau den Abstand 3 haben, nutzt zusätzlich `d(y, E) ≤ 3` (**K6**).
   - **Folgerung T1 (lateinische Hülle, `q` ungerade):** `|H| = (q−1)q^{q−2}`, `|F ∪ H| = q^{q−1}`. Für `w ∈ H` liegt jede der `q` Fortsetzungen `y_s = (w, s)` in `Y` mit ungepaarter Spalte `b`, also `u(y_s) = 2` und `|M(y_s)| = (q−1)/2`. Die so gewonnenen `q(q−1)/2` Codewörter in `F` (paarweise verschieden wegen verschiedener Einträge `s` in Spalte `b`) decken paarweise disjunkte Paare von Abstand-1-Nachbarn von `w` (wegen `d_min(F) = 3`), also alle `q(q−1)` Nachbarn von `w`. Damit `d_min(F ∪ H) = 2`. Vollständig schlüssig.
   - **Folgerung T2:** Für ungerades `q ≥ 3` gilt `u(y) ≤ 2 < q + 1` für alle `y ∈ Y`, also `|M(y)| ≥ 1`, d. h. Überdeckungsradius exakt `2`. Vollständig schlüssig.

2. **Abgleich gegen [`scripts/fernziel/mds_moonshot/check.py`](../../scripts/fernziel/mds_moonshot/check.py) und eigene Prüfungen:**
   - `mds_moonshot/check.py` läuft reproduzierbar und stimmt bytegleich mit `mds_moonshot/output.txt` überein (`SHA256SUMS` 2/2 OK). Die Prüfmatrix `cols = [(1, x, x²)] + [(0, 0, 1)]` und die irreduziblen Polynome für `GF(4), GF(8), GF(9)` sind korrekt. Kleine Docstring-/Code-Reste siehe **K7**.
   - **Exakte Übereinstimmung mit den theoretischen Anteilen:**
     - `q = 5`: `{0: 40, 2: 60}` (`40/100 = 2/5 = (q−1)/(2q)`), direkt über alle `5^6 = 15625` Wörter `{0: 5000, 2: 7500}` (`= 125 · {40, 60}`).
     - `q = 4`: `{1: 45, 5: 3}` (`3 = q − 1`); `q = 8`: `{1: 441, 9: 7}` (`7 = q − 1`).
     - `q = 7`: `{0: 126, 2: 168}` (`3/7, 4/7`); `q = 9`: `{0: 288, 2: 360}` (`4/9, 5/9`).
   - **Eigene Erweiterungen (`verify.py` §5, andere Körperpolynome `GF(8): x³+x²+1`, `GF(9): x²+x+2`):**
     - Direktprüfung ohne Syndrome auf dem vollen Raum für `q = 3` (`81` Wörter), `q = 4` (`1024` Wörter, exakt `48 = 3·16` Wörter mit Abstand `3`, keines mit Abstand `≥ 4`), `q = 5` (`15625` Wörter, max. Abstand `2`).
     - Folgerung T1 direkt geprüft für `q = 3` (`|F|, |H|, |F ∪ H| = 3, 6, 9`) und `q = 5` (`125, 500, 625`): jede `(q−1)`-Projektion von `F ∪ H` ist eine Bijektion (echter lateinischer Hyperwürfel).
     - Syndromprüfung erweitert auf `q = 3, 4, 5, 7, 8, 9, 11, 13`: alle Verteilungen und Momente exakt.
     - **Nicht-Kegelschnitt-Test (`q = 8`):** Reguläres Hyperoval minus einen Kegelschnittpunkt `(1, 0, 0)` (Nukleus `(0, 1, 0)` bleibt!) gibt einen `9`-Bogen mit vollem Rang `6` der Monommatrix (liegt auf keinem Kegelschnitt). Lemma T gilt exakt (`u = {1: 441, 9: 7}`, `𝔼[u] = 9/8`, `𝔼[u(u−2)] = 0`).
     - **Negativkontrolle:** Duplizierte Spalte in `H` (`q = 5`) wird korrekt als nicht-MDS abgewiesen.

---

### (d) Befunde (`K1`–`K8`)

| ID | Ort | Art | Befund und Reparatur |
|---|---|---|---|
| **K1** | `R4_MDS_MOONSHOT_FABLE.md`, §3.3, Korollar A2 (Z. 124–128) | fehlende Voraussetzung | Text sagt „Sei `q` ungerade.“ Für `q = 3` gelten beide Annahmen (1) und (2), dennoch existiert `OA(3⁴; 4, 5, 3)` (`[5, 4, 2]_3`, `verify.py` §2); `k ≤ q + t − 3` ist für `q = 3, t = 4` falsch (`5 > 4`). **Reparatur:** „Sei `q ≥ 5` ungerade.“ (In Korollar A3 ebenso explizit `q ≥ 5` bzw. `q ≥ 7` ergänzen.) |
| **K2** | `R4_MDS_MOONSHOT_FABLE.md`, §3.5, Satz A⁺ (Z. 155–165) | Notationskollision | `N` steht zugleich für die Zeilenanzahl des CA und für die Schnittmenge `G ∩ G'`. **Reparatur:** Schnittmenge umbenennen (z. B. `M := G ∩ G'`). |
| **K3** | `R4_MDS_MOONSHOT_FABLE.md`, §3.5, Beweis Satz A⁺ (Z. 161) | Begründungsschärfung | Die Segre-Argumentation für `G' \ M` läuft in den Koordinaten von `𝔄_{ab}` (aus `G` allein) und nutzt nur, dass `G'` ein OA mit `M ⊆ G'` ist (nicht, dass `G'` eine desarguessche Ableitung hat); außerdem wird Paarverschiedenheit der Parabeln aus `G' \ M` für die Untergrenze nicht gebraucht, nur `G'|_P ⊆ 𝒫_2`. **Reparatur:** Halbsatz in Z. 161 präzisieren. |
| **K4** | `R4_MDS_MOONSHOT_FABLE.md`, §3.3 (Z. 116, 120, 130) & §3.10 (Z. 252–253) | Präzisierung / Literaturstand | (i) Z. 116: „Polynome vom Grad `≤ 2` auf `𝔽_q ∪ {∞}`“ meint `∞ ↦ c` (Kegelschnitt `Y² = XZ`, vgl. `LITERATURWACHE_317_DOT.md` §1); Rückrichtung und `q ≥ 2` kurz erwähnen. (ii) Z. 120/252: Steinke 1992 ist im Repo inzwischen am Originalscan geprüft (`LITERATURWACHE_317_DOT.md` §1, Theorem C, S. 259, ohne Zusatzannahme). (iii) Z. 130: „in den beteiligten Punkten“ ersetzen durch „in irgendeinem ihrer `q(q+1)` Punkte“ (Satz A allein schließt bereits alle Ableitungen aus; Nähe von Satz A zu Chen–Kaerlein 1973 vermerken). **Reparatur:** Textstellen entsprechend nachziehen. |
| **K5** | `R4_MDS_MOONSHOT_FABLE.md`, §3.6 (Z. 175) | Existenzformulierung | „über einem beliebigen Alphabet der Größe `q ≥ 3`. Solche Codes existieren (Dual des doppelt erweiterten RS-Codes).“ Die Existenz gilt nur für **Primzahlpotenzen** `q ≥ 3` (z. B. kein `(7, 6⁴, 4)_6`, da zweifaches Verkürzen `3-MOLS(6)` gäbe). Das Lemma selbst gilt für jedes `q ≥ 3`, für das ein solcher Code existiert. **Reparatur:** „Für Primzahlpotenzen `q ≥ 3` existieren solche Codes …“ |
| **K6** | `R4_MDS_MOONSHOT_FABLE.md`, §3.6 (Z. 180) | ausgelassener Einzeiler | „Das sind die Wörter im Abstand 3 von `E`“ folgt erst mit `d(y, E) ≤ 3` (weil `u = q+1` zunächst nur `d(y, E) ≥ 3` liefert). **Reparatur:** Ergänzen: „(da je `q − 2` Koordinaten eine Informationsmenge bilden, ist `d(y, E) ≤ 3` für jedes Wort `y`).“ |
| **K7** | `scripts/fernziel/mds_moonshot/check.py` (Z. 8, 13, 50) | Docstring / toter Code | Z. 13 verweist auf „Abschnitt 3.4“ statt „Abschnitt 3.7“; Z. 8 nennt „Satz A′“, während §3.2 Z. 112 Teil 2 für Satz A (Länge `q+1`) zitiert; Z. 50 definiert unbenutztes `neg`. Kein Rechenfehler. **Reparatur:** Verweise anpassen, `neg` entfernen. |
| **K8** | `R4_MDS_MOONSHOT_FABLE.md`, §3.5 (Z. 169) | Einordnungshinweis | Die Folgerung `CAN(t, q+t−2, q) ≥ q^t + q^{t−3}` ist korrekt, aber für `q = 5, t = 5` liegt `3150` unter dem im Repo bereits bekannten `Kq`-Wert `CAN(5, 7, 5) ≥ 3430` (`STATUS.md`, `ANSAETZE.md`), der auch `CAN(5, 8, 5) ≥ 3430` gibt. **Reparatur:** In Z. 169 vermerken; für `t = 4` (`630, 2408, 6570`) vor Außenmeldung Live-Tabelle prüfen. |

---

## Teil 2 – Was sich ergibt (vermutet, ohne Beweise)

1. **Hebung von Satz A⁺ über `q` hinaus via Löschbarkeit bei `t = 3` (Fable §2 A2 / V3):**
   Die Lücke zwischen `q^4 + q` und `q^4 + (q−1)q²` hängt allein am Fall „höchstens eine Spalte mit exaktem Symbol“. Vermutlich lässt sich die Schranke über `q` hinaus heben, falls ein kleines `c₀(q)` existiert, sodass jedes `CA(q³ + c; 3, q+1, q)` mit `c < c₀(q)` ein `OA(q³; 3, q+1, q)` enthält (das `t = 3`-Analogon zur Phantomfrage aus Nr. 286–307) — Zielgröße `q^4 + min(c₀(q)·q, (q−1)q²)`. Engpass bleibt, dass bereits *eine* Zusatzzeile in der Schicht `G` die Exaktheit der Zweierschnitt-Ebene `𝔄_{ab}` stören kann.

2. **Vermutung zur Zwischenstufe „genau eine exakte Spalte“:**
   Schon eine einzige exakte Schicht `G` legt auf `P` die gesamte Menge `𝒫_2` aller `q³` quadratischen Funktionen fest (die `q^4 − q³` nichtquadratischen Viertupel müssen also ausschließlich von Zeilen außerhalb von `G` kommen). Ähnlich wie `TK5` bei `t = 3` schon durch das bloße Enthalten eines `OA(3, q+1, q)` einen Überschuss `Ω(q²)` erzwingt ([`TB_GEGENLESE_CLAUDE.md`](TB_GEGENLESE_CLAUDE.md) Z. 8), erscheint es plausibel, dass bereits *eine* exakte Schicht bei `t = 4, k = q+2` einen Überschuss deutlich über `q` erzwingt — dann bliebe für `CAN(4, q+2, q) ≥ q^4 + Ω(q²)` nur noch der Fall ganz ohne exakte Schicht offen.

3. **Übertrag der `k = q+1`-Bilanz auf `(5, 11, 9)`:**
   Der Kontrast `|𝒫_2 ∩ Hyp| = 0` bei `k = q+1` (`N = q^4`) gegenüber `G' \ M ⊆ 𝒫_2` bei `k = q+2` (`N ≥ q^4 + (q−1)q²`) zeigt, dass der Überschuss exakt beim Schließen der letzten freien Tangente an `V` entsteht. Falls Fables Auftrag 2(b) für alle vier projektiven Ebenen der Ordnung 9 weniger als `1944` `9`-Bögen mit zwei Tangenten durch `V` liefert, dürfte dieselbe zweistufige Fallunterscheidung nicht nur `CAN(5, 11, 9) ≥ 9^5 + 1`, sondern analog zu Satz A⁺ eine Schranke `CAN(5, 11, 9) ≥ 9^5 + 9` erwarten lassen.

---

## Reproduktion, Prüfsummen und Gates

```bash
sha256sum -c verifiers/SHA256SUMS
git diff main -- verifiers/
python3 verifiers/test_verifiers.py
(cd scripts/fernziel/mds_moonshot && sha256sum -c SHA256SUMS)
python3 scripts/fernziel/mds_moonshot/check.py | diff -u scripts/fernziel/mds_moonshot/output.txt -
(cd scripts/fernziel/gegenlese_320_322 && sha256sum -c SHA256SUMS)
python3 scripts/fernziel/gegenlese_320_322/verify.py | diff -u scripts/fernziel/gegenlese_320_322/output.txt -
```

- `scripts/fernziel/gegenlese_320_322/verify.py` SHA-256: `c82639e79e5e8f81c0d6148f2302ccdcc79e0340084a616ef227e1336bdb98b2`
- `scripts/fernziel/gegenlese_320_322/output.txt` SHA-256: `747230b5cb69baf6df8d71e0ab579c02df63adae5996d0edd43d585c7bfa2021`
- Determinismus: 2× byte-identisch, Python 3.12, 1 Thread, nur Standardbibliothek.
- `verifiers/SHA256SUMS`: 3/3 OK; `verifiers/test_verifiers.py`: 23/23 PASS (`verifiers/ca_verify` lokal kompiliert, git-ignoriert); `git diff main -- verifiers/`: leer.
- `mds_moonshot/SHA256SUMS`: 2/2 OK; `check.py` reproduziert `output.txt` bytegleich.
