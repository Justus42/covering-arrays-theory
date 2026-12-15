# Kugel-Stabilität: kein Gegenmodell; Matching-Paar mit `N_{≥2}/e = r(q − r/4)` schlägt `r(q+r−2)/2`; Beweise für Teilfälle

**Auftrag:** Kugel-Stabilität `N_{≥2}(S) ≤ C·r·q·e(S)` klären (Bruchstelle aus [Packung](claude/R3_TQ_PACKUNG_FABLE.md) §7, Folgerung K = Nr. 167). Bearbeitet in Claude Code am 15.12.2026, Branch `claude/exciting-newton-dqkelo`. Code und unveränderte Rohausgaben: [`scripts/fernziel/kugel/`](../../scripts/fernziel/kugel/). Nicht gegengelesen.

**Ergebnis vorab.**
- **Kein Gegenmodell.** In keiner Konstruktion und in keinem Suchlauf wächst `N_{≥2}/e` schneller als linear in `r`; alle gefundenen Werte liegen unter `r·q`. Für `r = 4`, `q ≥ 5` liegt das Beste der Suche höchstens 0,3 % über Satz M (`q = 8`: 28,07 gegen 28), für `q = 4` bei 14 gegen 12 (Messung). Ab `r = 6` findet die Zufallssuche nicht einmal Satz M; dort ist sie kein Beleg.
- **Satz M (Matching-Paar), Belegart C:** Für gerades `r` mit `r/2 ≤ q` gibt es eine Überdeckung der linearen `r`-Hülle mit `e = q^{r−3}(q−1)` und `N_{≥2}/e = rq − r²/4` exakt. Für `q > 3r/2 − 2` liegt das über `r(q+r−2)/2`, dem Wert aus Satz H und allen Modellen der Packungsarbeit, bis zum Faktor 2. Es liegt unter `r·q`, ist also mit Kugel-Stabilität verträglich und zeigt `C ≥ 1 − r/(4q)` für jedes `(q, r)`, im Grenzfall `q/r → ∞` also `C ≥ 1`.
- **Folge für feste `r`:** Satz M gibt bei festem `r` eine Überdeckung mit `N_{≥2}/e = Θ(q)`. Folgerung K verlangt `ν = o(r²q)`, bei festem `r` also `o(q)`. Punktweise bei festem `r` geht das nicht. Der Weg braucht `r = r(q) → ∞` oder die gemittelte Form mit einer Aussage über die Verteilung von `e_G` (§7).
- **Teilfälle mit Beweis (Belegart C, nicht gegengelesen):** (i) `e ≤ c·q/r` und (ii) `e ≥ q^{r−2}/c` sind trivial (§3). (iii) Ebenenmodelle `c = 2` in allgemeiner Lage: `N_{≥2}/e ≤ 2rq`. Allgemeine Ebenenmodelle: `N_{≥2}/e ≤ q·Λ₃(P) + O(r·q)` (§4). (iv) Achsenformel: Kugel-Stabilität folgt aus einer Schranke je Koordinatenrichtung (§5). (v) „Reine schwere Designs“ gibt es in keiner lateinischen Hülle (§6).
- **Offen bleibt genau:** das Fenster `q/r ≪ e ≪ q^{r−2}` für allgemeine `S`. Ein Gegenmodell müsste dort für `≫ r` Typen schwere Flächen mit `u_F ≈ θq` tragen, deren Typen an jedem Punkt ein Matching bilden und deren Partner nicht durch gemeinsame Zentren laufen (§6.3). Ob es solche Mengen für `r ≥ 6` gibt, weiß ich nicht.

| Aussage | Ergebnis | Belegart | Stelle |
|---|---|---|---|
| Kugel-Stabilität `N_{≥2} ≤ C·r·q·e`, `r ≥ 4` | offen; kein Gegenmodell; `C ≥ 1 − r/(4q)` durch Satz M | Frage | §8 |
| Lemma Q für `ψ: F_q^r → F_q^c`, `c ≥ 2`: `e = q^{r−1−c}(\|C\| − q^{c−1})`, `N_k` hebt sich mit `q^{r−1−c}` | bewiesen (für `c = 2` ist das Fable §1, B); an 6 Instanzen (`c = 2, 3, 4`) gegen den unabhängigen Zähler geprüft | C + Messung | §1 |
| Satz M: Matching-Paar, `N_{≥2}/e = rq − r²/4`, `N_1 = 0`, `N_3 = r(q−1)q^{r−3}` | bewiesen; volle Hülle unabhängig gezählt für 12 Paare `(q, r)`, `r = 4, 6, 8` | C + Messung | §2 |
| Satz M′ (beliebige Zerlegungen): `N_{≥2}/e = q² − p₁p₂ − s₁p₂ − p₁s₂ − t` | bewiesen | C | §2.3 |
| Regime (i): `N_{≥2} ≤ C(r,2)·min(q, e+1)·e` | bewiesen (Paarschranke) | C | §3 |
| Regime (ii): `N_{≥2} ≤ (r−1)(q−1)\|S\|` in jeder lateinischen Hülle | bewiesen | C | §3 |
| Satz E (Ebenenmodell): `Σ C(k,2) = Σ_d μ_d E_d`; allgemeine Lage `N_{≥2}/e ≤ max{2rq, 2(r−1)(q−1)}`; allgemein `≤ q·Λ₃ + 2√2·q·√(ρ·G₂)` für `m ≤ q` | bewiesen | C | §4 |
| Achsenformel und `N_{≥2} ≤ ½ Σ_i Σ_{x∈S} min(q−1, d_i(x))` | bewiesen, jede lateinische Hülle | C | §5 |
| Lemma R: kein reines schweres Design (`u_F ∈ {1, q}`, volle Typen je Punkt ein Matching) | bewiesen, jede lateinische Hülle, `r ≥ 3` | C | §6.1 |
| Sterne: schwere Flächen mit gemeinsamem Zentrum erzwingen leichten Überschuss, `θ ≲ 1/(r−1)` | Skizze | Skizze | §6.2 |
| Gemittelte Form ⇔ `Σ_a min(q²/r², C(K(a),2)) = o(q³s)` bis auf Konstanten; monoton in `r` | Umformung | C (Gleichung), Skizze (Konstanten) | §7 |
| Festes `r`: Folgerung K folgt, wenn der Überschuss von `T` nicht auf Schnitte mit `e_G ≥ εq` konzentriert ist | bewiesen (aus Regime (i)) | C | §7 |
| SA-Suche, volle Hüllen `r = 4, 5, 6` (linear, nichtlinear) und Quotienten `r = 6, 8`: kein Wert über `rq`; für `r = 4`, `q ≥ 5` höchstens 0,3 % über Satz M | gemessen; ab `r = 6` schwach (Satz M nicht gefunden) | Messung | §9.2, §9.5 |
| Satz M nicht exakt maximal: `q = 8`, `r = 4`, `e = 55`: `N_{≥2}/e = 1544/55 = 28,07 > 28` | gemessen, unabhängig gezählt | Messung | §9.3 |
| `q = 4`, `r = 4`: `N_{≥2}/e = 14 > 12 = rq − r²/4 = r(q+r−2)/2` (Zeuge mit `e = 6`) | gemessen, unabhängig gezählt | Messung | §9.3 |
| Satz M lokal maximal unter Tauschzügen (SA ab Satz M, `(q, r)` = (7,4), (9,4), (11,4), (7,6)) | gemessen | Messung | §9.3 |
| Achsen-Stabilität mit `C′ ≤ 1,90` an 79 Suchzeugen; Achsenschranke `≤ 1,30·N_{≥2}` | gemessen | Messung | §9.4 |

## 0. Bezeichnungen

Wie in [Packung](claude/R3_TQ_PACKUNG_FABLE.md) §0. `L = {y ∈ F_q^r : Σ y_i = 0}` ist die lineare Hülle; eine lateinische Hülle ist eine Menge `L ⊆ [q]^r`, die jede Achsengerade genau einmal trifft. `F_ij(x)` ist die 2-Fläche vom Typ `{i, j}` durch `x`, `u_F = |S ∩ F|`. `S` ist eine Überdeckung, wenn `u_F ≥ 1` für alle `F`. `b = q^{r−2}`, `e = |S| − b`. Für jeden Typ gilt `Σ_{F vom Typ ij} (u_F − 1) = e`, weil die `q^{r−2}` Flächen eines Typs `L` zerlegen. Für `a ∉ L` ist `B(a)` die Menge der `r` Nachbarn von `a` in `L`, `k(a) = |B(a) ∩ S|`, `N_k = #{a : k(a) = k}`, `N_{≥2} = Σ_{k≥2} N_k`.

- **(P1)** Jedes Paar `x ≠ y` einer Fläche hat genau zwei gemeinsame äußere Nachbarn, also `Σ_a C(k(a),2) = Σ_F u_F(u_F−1)` und `N_{≥2} ≤ Σ_F u_F(u_F − 1)` (**Paarschranke**, Fable §0).
- **Folgerung K** (Nr. 167, B): `Σ_G N_{≥2}(G) ≤ ν·Σ_G e_G` über alle `r`-Flachs eines `T` gibt `s ≥ (q−1)b_T/(1 + ν·q(q−1)/(r(r−1)))`. Z-T folgt aus `ν = o(r²q)`.

## 1. Quotientenmodell mit `c ≥ 2`

Sei `ψ: F_q^r → F_q^c`, `ψ(e_i) = u_i`, `P = {u_1, …, u_r}` paarweise verschieden und affin aufspannend. Für `C ⊆ F_q^c` sei `S(C) = L ∩ ψ^{−1}(C)`.

**Lemma Q (c beliebig).**
- (a) `|S(C)| = q^{r−1−c}·|C|`, also `e = q^{r−1−c}(|C| − q^{c−1})`.
- (b) `S(C)` ist genau dann eine Überdeckung, wenn `C` jede Gerade mit Richtung `u_i − u_j` trifft.
- (c) Die Kugeln `B(a)` entsprechen den Kopien `z − δP` (`z ∈ F_q^c`, `δ ∈ F_q^*`), jede `q^{r−1−c}`-fach, und `k(a) = |(z − δP) ∩ C|`. Also `N_k(S(C)) = q^{r−1−c}·#{(z, δ) : |(z − δP) ∩ C| = k}` für `k ≥ 1`.

*Beweis.* Die lineare Abbildung `Φ: F_q^r → F_q^c × F_q`, `Φ(y) = (ψ(y), Σ_i y_i)`, bildet `e_i` auf `(u_i, 1)` ab. Diese Vektoren spannen `F_q^{c+1}` auf, weil `P` affin aufspannt; also ist `Φ` surjektiv mit Fasern der Größe `q^{r−1−c}`.
- (a) `L = {Σ = 0}`, also ist `ψ|_L` surjektiv mit Fasern der Größe `q^{r−1−c}`.
- (b) `ψ` bildet `F_ij(x) = {x + t(e_i − e_j)}` bijektiv auf die Gerade `ψ(x) + F_q(u_i − u_j)` ab (`u_i ≠ u_j`). Über jeder Geraden dieser Richtung liegen `q^{r−c}` Punkte von `L`, also `q^{r−1−c}` Flächen vom Typ `{i, j}`. Damit ist `u_F = |C ∩ ψ(F)|`.
- (c) Für `a ∉ L` sei `δ = Σ_i a_i ≠ 0`. Der Nachbar von `a` in `L` in Richtung `j` ist `a − δe_j`, mit Bild `ψ(a) − δu_j`. Also bildet `ψ` die Kugel `B(a)` bijektiv auf die Kopie `z − δP` mit `z = ψ(a)` ab (die volle Urbildmenge der Kopie in `L` kann größer sein), und `k(a) = |(z − δP) ∩ C|`. Die Kopien werden als Paare `(z, δ)` gezählt, nicht als Punktmengen; jedes Paar hat genau `q^{r−1−c}` äußere Zentren `a`. *(Textkorrektur nach Gegenlese, Nachtrag 40.)* Die Zuordnung `a ↦ (z, δ) = Φ(a)` ist `q^{r−1−c}`-zu-eins. □

**Prüfung.** [`hebe.py`](../../scripts/fernziel/kugel/hebe.py) hebt eine Menge `C` des Quotienten nach `L` und zählt dort mit [`zaehle.py`](../../scripts/fernziel/kugel/zaehle.py) (eigener Code, nur das Körpermodul `packung/koerper.py` geteilt). Geprüft: Überdeckung, `e`, alle `N_k` (`k ≥ 1`). Übereinstimmung in 6 von 6 Zufallsinstanzen, `(q, c, r, P)` = (5,3,5,gen), (5,3,6,match), (7,3,5,gen), (5,2,4,kegel), (7,4,6,match), (8,3,6,match), Rohausgabe `roh/hebe.txt`. Die vollen Hüllen in Lauf 1 sind der Fall `c = r − 1`, `P` = Simplex (`u_i = e_i`, `u_r = 0`).

## 2. Satz M: das Matching-Paar

### 2.1 Aussage

Sei `r` gerade, `4 ≤ r ≤ 2q`. Seien `M₁, M₂` perfekte Matchings auf `[r]` ohne gemeinsame Kante. Sei `g¹: [r] → F_q` konstant auf den Kanten von `M₁` mit verschiedenen Werten auf verschiedenen Kanten, ebenso `g²` zu `M₂`. Für `c₁, c₂ ∈ F_q` sei

`S = H₁ ∪ H₂`, `H_s = {y ∈ L : Σ_i g^s_i y_i = c_s}`.

**Satz M.** `S` ist eine Überdeckung mit `e = q^{r−3}(q−1)`,

`N_{≥2} = q^{r−3}(q−1)·(rq − r²/4)`, also `N_{≥2}/e = rq − r²/4 = r(q − r/4)`.

Genauer kommen nur `k ∈ {0, 2, 3, 4}` vor, mit `N_2 = (q−1)q^{r−3}·r(q − r/2)`, `N_3 = (q−1)q^{r−3}·r`, `N_4 = (q−1)q^{r−3}·(r²/4 − r)`.

### 2.2 Beweis

Ebenenmodell `c = 2`, `u_i = (g¹_i, g²_i)`. Die `u_i` sind verschieden: `u_i = u_j` hieße, `{i, j}` ist Kante in `M₁` und in `M₂`. Sie liegen nicht auf einer Geraden: Partner in `M₁` unterscheiden sich nur in der zweiten Koordinate, Partner in `M₂` nur in der ersten, also kommen die Richtungen `(0,1)` und `(1,0)` vor. Es ist `S = S(C)` mit

`C = {x₁ = c₁} ∪ {x₂ = c₂}`, `|C| = 2q − 1`.

`C` trifft jede Gerade (senkrechte Geraden treffen `{x₂ = c₂}`, alle anderen `{x₁ = c₁}`), also ist `S` eine Überdeckung (Lemma Q (b)), und `e = q^{r−3}(2q − 1 − q) = q^{r−3}(q−1)`.

Für eine Kopie `(z, δ)` ist `z − δu_i ∈ C` genau dann, wenn `g¹_i = α` oder `g²_i = β` mit `α = (z₁ − c₁)/δ`, `β = (z₂ − c₂)/δ`. Die Abbildung `(z, δ) ↦ (α, β, δ)` ist eine Bijektion `F_q² × F_q^* → F_q² × F_q^*`. Mit `A_α = (g¹)^{−1}(α)`, `B_β = (g²)^{−1}(β)` ist also

`k(z, δ) = |A_α ∪ B_β|`.

`A_α` ist eine Kante von `M₁` oder leer, `B_β` eine Kante von `M₂` oder leer, und `|A_α ∩ B_β| ≤ 1`. Also ist `k = 0` (beide leer), `k = 2` (genau eine nicht leer), `k = 3` (beide nicht leer, ein gemeinsamer Punkt) oder `k = 4`. `k ≥ 2` gilt genau dann, wenn `α ∈ g¹([r])` oder `β ∈ g²([r])`. Beide Bilder haben `r/2` Elemente, also

`#{(α, β) : k ≥ 2} = q² − (q − r/2)² = rq − r²/4`,

und mit dem Faktor `(q−1)` für `δ` und `q^{r−3}` aus Lemma Q (c) folgt die Behauptung. `k = 2`: `2·(r/2)(q − r/2)` Paare `(α, β)`. `k = 3` gehört zu Paaren (Kante von `M₁`, Kante von `M₂`) mit gemeinsamem Punkt; jeder Punkt `i` liefert genau ein solches Paar, also `r` Paare. Der Rest der `(r/2)²` Kantenpaare gibt `k = 4`. □

**Flächenbild.** Faces vom Typ `{i,j}` mit `{i,j} ∈ M₁` gehen auf senkrechte Geraden; die Gerade `x₁ = c₁` ist ganz in `C`, die anderen treffen `C` einmal. Also hat jeder `M₁`-Typ `q^{r−3}` volle Flächen (`u = q`) und sonst `u = 1`; ebenso `M₂`. Alle anderen Typen haben `u ∈ {1, 2}`. Punkte in `H₁ ∖ H₂` haben genau die `M₁`-Typen voll, Punkte in `H₂ ∖ H₁` die `M₂`-Typen, die `q^{r−3}` Punkte in `H₁ ∩ H₂` alle `r` Typen aus `M₁ ∪ M₂`. Bis auf diese Ausnahme ist das das Muster aus §6 mit `θ = 1`, aber nur für `r` der `C(r,2)` Typen (Lemma R verbietet es nicht, weil es Flächen mit `u = 2` gibt).

### 2.3 Satz M′: beliebige Zerlegungen

Dieselbe Rechnung gilt für beliebige `g¹, g²: [r] → F_q`, sofern `i ↦ (g¹_i, g²_i)` injektiv ist und die Bilder nicht kollinear sind. Sei `p_s = q − |g^s([r])|` (Zahl der leeren Fasern), `s_s` die Zahl der einelementigen Fasern von `g^s`, `t` die Zahl der `i`, die in beiden Zerlegungen allein liegen. Dann

`N_{≥2}/e = q² − p₁p₂ − s₁p₂ − p₁s₂ − t`.

(`k ≤ 1` heißt: beide Fasern leer, oder eine leer und die andere einelementig, oder beide gleich `{i}`.) Für `q → ∞` bei festem `r` ist der Leitterm `q·(n₁ + n₂)` mit `n_s` = Zahl der mehrelementigen Fasern; das ist `≤ rq` mit Gleichheit genau für zwei perfekte Matchings. Satz M ist in dieser Familie also asymptotisch optimal.

**Ungerades `r`.** Zwei fast perfekte Matchings (je ein Einzelpunkt, verschiedene Einzelpunkte, keine gemeinsame Kante) geben `p = q − (r+1)/2`, `s = 1`, `t = 0`, also

`N_{≥2}/e = q² − (q − (r−1)/2)² + 1 = (r−1)q − (r−1)²/4 + 1`.

Für `r = 5`: `4q − 3`. Das liegt genau dann über `r(q+r−2)/2`, wenn `q > r + (r−3)(r+1)/(2(r−2))`; bei `r = 5` heißt das `q > 7` (bei `q = 7` sind beide 25, bei `q = 5` ist `17 < 20`).

**Drei Ebenen.** Drei paarweise kantenfremde perfekte Matchings, `c = 3`, `C = {x₁ = c₁} ∪ {x₂ = c₂} ∪ {x₃ = c₃}`: dieselbe Rechnung gibt `N_{≥2}/e = (q³ − (q − r/2)³)/(2q − 1) ≈ 3rq/4`, weniger als Satz M. Der Überschuss `e ≈ 2q^{r−2}` liegt schon in Regime (ii). Nachgezählt in der vollen Hülle für `r = 6`, `q = 5, 7` (13 und 21,46; `roh/hebe.txt`).

**Prüfung.** [`satz_m_strich.py`](../../scripts/fernziel/kugel/satz_m_strich.py) zählt die Ebenenkopien direkt (Primzahlen `q`) und vergleicht mit der Formel: 35 von 35 Fällen gleich (5 fast perfekte für ungerade `r = 5, 7, 9`, 30 zufällige `g¹, g²` mit `r = 3, …, 8`), Rohausgabe `roh/satz_m_strich.txt`.

### 2.4 Einordnung

| | `N_{≥2}/e` | `C = N_{≥2}/(rqe)` |
|---|---|---|
| Paarschranke | `q·C(r,2)` | `(r−1)/2` |
| Satz M | `rq − r²/4` | `1 − r/(4q)` |
| Satz H, Kegelsterne, Transversale + Zusatz (Fable §6) | `≤ r(q+r−2)/2` | `≈ 1/2` |
| perfekte Pflasterung (Satz G) | `1 + C(r,2)` | `≈ r/(2q)` |

- `rq − r²/4 > r(q+r−2)/2` ⇔ `q > 3r/2 − 2`. Für `r = 4`: ab `q = 5`. Fables nächster Schritt 1 („ist `2(q+2)` das Maximum im 4-Flach?“) ist damit verneint, für `q ≥ 5` durch Satz M und für `q = 4` durch einen Suchzeugen (§9.3).
- Satz M ist **kein** Gegenmodell zu Kugel-Stabilität: `C → 1`.
- Satz M ist ein Gegenmodell zu „punktweise `ν = o(q)` bei festem `r`“ (§7.3).

**Prüfung.** `zaehle.py matching q r` baut `S` direkt in `L` (`g¹_i = ⌊i/2⌋`, `g²_i = ⌊((i−1) mod r)/2⌋`, `c₁ = 0`, `c₂ = 1`) und zählt alle `a ∉ L`. Ergebnis `N_{≥2}/e = rq − r²/4` exakt für `(q, r)` = (4,4), (5,4), (7,4), (8,4), (9,4), (11,4), (13,4), (4,6), (5,6), (7,6), (4,8), (5,8); Rohausgabe `roh/satz_m.txt`. Die Zufallssuche (Lauf 1) kommt bei `r = 4` bis auf 1,7 % heran, immer bei `m = q(q−1)` (§9.2).

## 3. Die zwei trivialen Regime

**(i) Kleines `e`.** Mit der Paarschranke und `u_F ≤ min(q, e+1)`:

`N_{≥2} ≤ Σ_F u_F(u_F − 1) ≤ Σ_{Typen} max u_F · Σ_F (u_F − 1) ≤ C(r,2)·min(q, e+1)·e`.

Also `N_{≥2}/e ≤ C(r,2)(e + 1)`, und Kugel-Stabilität mit Konstante `C` gilt für `e + 1 ≤ 2Cq/(r−1)`.

**(ii) Großes `e`.** In jeder lateinischen Hülle hat jeder Punkt `x ∈ L` genau `r(q−1)` äußere Nachbarn, also `Σ_a k(a) = r(q−1)|S|`. Die Punkte `x + t e_1` (`x ∈ S`, `t ≠ 0`) sind äußere Punkte mit `k ≥ 1` und paarweise verschieden (jede Achsengerade trifft `L` genau einmal). Also `#{a : k(a) ≥ 1} ≥ (q−1)|S|` und

`N_{≥2} ≤ Σ_{a: k≥1} (k(a) − 1) ≤ r(q−1)|S| − (q−1)|S| = (r−1)(q−1)(q^{r−2} + e)`.

Also `N_{≥2}/e ≤ (r−1)(q−1)(1 + q^{r−2}/e)`, und Kugel-Stabilität gilt für `e ≥ q^{r−2}/C′` mit `C = (1 + C′)`.

**Fenster.** Offen ist nur `q/r ≲ e ≲ q^{r−2}`. Das Z-T-Regime liegt darin: Ist `s = Θ(b_T/q²)`, so ist der mittlere Überschuss eines Schnitts `e_G = s·q^{r−2}/b_T = Θ(q^{r−4})` (§7.1: `Σ_G e_G = C(n,r)·s` bei `C(n,r)·q^{n−r}` Schnitten), für `r ≥ 6` also mitten im Fenster.

## 4. Satz E: Ebenenmodelle

Sei `c = 2`, `C ⊆ F_q²` trifft jede Gerade mit Richtung in `D(P)`, `|C| = q + m`. Für eine Richtung `d` sei `μ_d = #{ {i,j} : u_i − u_j ∥ d }` und `E_d = Σ_{ℓ ∥ d} u_ℓ(u_ℓ − 1)` mit `u_ℓ = |C ∩ ℓ|`. Im Ebenenmaß ist `e = m` und `N_{≥2}` zählt Kopien.

**Identität.** `Σ_{(z,δ)} C(k(z,δ), 2) = Σ_d μ_d·E_d` und `Σ_{alle d} E_d = |C|(|C| − 1)`.

*Beweis.* Ein Tripel (Kopie, `{i,j}` mit beiden Bildern in `C`) bestimmt das geordnete Paar `(c, c′) = (z − δu_i, z − δu_j)` mit `c − c′ = δ(u_j − u_i)`. Umgekehrt bestimmen `(c, c′)` und `{i, j}` mit `u_i − u_j ∥ c − c′` die Kopie für jede der zwei Zuordnungen, und jede Zuordnung gehört zu genau einem geordneten Paar. Also zählt die linke Seite die geordneten Paare `(c, c′)` mit Gewicht `μ_{d(c,c′)}`. Jedes geordnete Paar hat genau eine Richtung. □

**Satz E.**
- (a) *Allgemeine Lage* (`μ_d ≤ 1` für alle `d`, möglich für `C(r,2) ≤ q + 1`): Für `m ≤ q` ist `N_{≥2}/m ≤ min{(q+m)²/m, C(r,2)(m+1)} ≤ (q + m)·r ≤ 2rq`. Für `m ≥ q` gibt Regime (ii) `N_{≥2}/m ≤ 2(r−1)(q−1)`. Also `N_{≥2}/e ≤ 2rq` immer.
- (b) *Allgemeines `P`:* Sei `Λ₃(P) = Σ` der Punktzahlen aller Geraden mit mindestens drei Punkten von `P`, `G₂` die Zahl der Geraden mit genau zwei Punkten von `P` und `ρ` die größte Zahl solcher Zweiergeraden mit derselben Richtung. Für `m ≤ q` ist `N_{≥2}/m ≤ q·Λ₃(P) + 2√2·q·√(ρ·G₂)`.

*Beweis.* (a) `N_{≥2} ≤ Σ C(k,2) = Σ_{d∈D} E_d ≤ |C|(|C| − 1)`, und für `d ∈ D` ist `E_d ≤ max u_ℓ · Σ_ℓ (u_ℓ − 1) ≤ (m+1)·m`, weil jede Gerade mit Richtung `d` getroffen wird. Das Minimum zweier Zahlen ist höchstens ihr geometrisches Mittel: `√((q+m)²/m · C(r,2)(m+1)) ≤ (q+m)·r·√((m+1)/(2m)) ≤ (q+m)r`.

(b) Hat `(z, δ)` zwei Treffer `i, j`, so liegen `u_i, u_j` auf genau einer `P`-Geraden `g`, und `g` hat dort zwei Treffer. Für eine Gerade `g` mit `n` Punkten `Y_g`, Richtung `d`: Die Kopien bilden `Y_g` in eine Gerade `ℓ ∥ d` ab; für festes `ℓ` gibt es `q(q−1)` Kopien mit Bild in `ℓ`, und höchstens `C(n,2)·u_ℓ(u_ℓ−1)` davon haben zwei Treffer. Für `u_ℓ ≥ 2` ist `min{q(q−1), n(n−1)u_ℓ(u_ℓ−1)/2} ≤ q·n·√(u_ℓ(u_ℓ−1)/2) ≤ q·n·(u_ℓ − 1)`. Summe über `ℓ ∥ d` mit `Σ_ℓ (u_ℓ − 1) = m`: höchstens `q·n·m`. Das gibt `q·Λ₃·m` für die Geraden mit `n ≥ 3`. Für die Zweiergeraden wie in (a): Ihr Beitrag ist `Σ_d μ′_d E_d` mit `μ′_d ≤ ρ`, also `≤ min{ρ(q+m)², G₂(m+1)m} ≤ (q+m)·m·√(2ρG₂) ≤ 2√2·q·m·√(ρG₂)`. □

**Folgerungen.** Allgemeine Lage: `≤ 2rq` (asymptotisch, `q ≫ r`, liegt das Optimum der Abschätzung bei `m ≈ √2q/r` mit Wert `≈ rq/√2`). Kegelstellung (ein Punkt außerhalb einer Geraden mit `r − 1` Punkten): `Λ₃ = r − 1`, `G₂ = r − 1`, `ρ = 1`, also `N_{≥2}/m ≤ (r−1)q + 2√2·q·√(r−1)`. Satz M (`r = 4`): Rechteck, `Λ₃ = 0`, `G₂ = 6`, `ρ = 2`, Schranke `≈ 9,8q` gegen den wahren Wert `4q − 4`.

**Prüfung.** [`pruefe_e.py`](../../scripts/fernziel/kugel/pruefe_e.py) prüft an 60 Zufallsinstanzen (`q ∈ {5, 7, 11, 13}`, `r = 3, …, 8`, zufälliges `P`, ausgedünnte Zufallsüberdeckung plus bis zu `q` Zusatzpunkte) die Identität und Regime (ii) in allen 60 Fällen, (a) in den 15 Fällen allgemeiner Lage, (b) in den 22 Fällen mit `m ≤ q`: alle erfüllt (`roh/pruefe_e.txt`).

**Was offen bleibt.** `Λ₃(P)` kann von der Ordnung `r²` sein (gitterartige `P`, viele reiche Geraden). Dort gibt Satz E (b) nur die Paarschranke. Ich habe für gitterartige `P` weder einen Beweis noch ein Modell über `rq`.

## 5. Achsenformel

Fixiere eine Richtung `i`. Jedes `a ∉ L` liegt auf genau einer Achsengeraden der Richtung `i`, und diese trifft `L` in genau einem Punkt `p`. Die übrigen `r − 1` Nachbarn von `a = p + t e_i` liegen in den Flächen `F_ij(p)`, `j ≠ i` (sie stimmen mit `p` außerhalb `{i, j}` überein). Also

`k(a) = [p ∈ S] + f_p(t)`, `f_p(t) = #{j ≠ i : der Nachbar von a in Richtung j liegt in S}`,

`N_{≥2} = Σ_{p∈L} #{t ≠ 0 : [p ∈ S] + f_p(t) ≥ 2}` für jedes feste `i`.

**Folgerung.** `N_{≥2} ≤ ½·Σ_i Σ_{x∈S} min(q − 1, d_i(x))` mit `d_i(x) = Σ_{j≠i} (u_{F_ij(x)} − 1)`.

*Beweis.* Sei `k(a) ≥ 2` und `x ∈ B(a) ∩ S`, `a = x + t e_i` (lateinische Hülle: `a` unterscheidet sich von `x` in genau einer Koordinate `i`). Ein zweiter Nachbar `y ∈ B(a) ∩ S` liegt in einer Fläche `F_ij(x)`, also ist `t` ein Wert mit `f_x(t) ≥ 1`. Damit wird `a` in `Σ_i Σ_{x∈S} #{t ≠ 0 : f^{(i)}_x(t) ≥ 1}` mindestens `k(a) ≥ 2`-mal gezählt. Die Zahl der `t` mit `f^{(i)}_x(t) ≥ 1` ist höchstens `q − 1` und höchstens `Σ_{j≠i} #{t ≠ 0 : Nachbar in Richtung j liegt in S} ≤ Σ_{j≠i}(u_{F_ij(x)} − 1)`. □

Ohne das Minimum ist das die Paarschranke (`Σ_x d_i(x)` summiert über `i` gibt `2Σ_F u_F(u_F−1)`). Der Gewinn ist die Kappe `q − 1` je Punkt und Richtung.

**Achsen-Stabilität** `Σ_{x∈S} min(q − 1, d_i(x)) ≤ C′·q·e` für jedes `i` impliziert Kugel-Stabilität mit `C = C′/2`. In Satz M ist `C′ = (2q − 1)/q < 2` (jeder Punkt hat in jeder Richtung `d_i = q − 1` durch seine volle Fläche, und `|S| = (2q−1)q^{r−3}`). Achsen-Stabilität sagt grob: Punkte mit Defekt `d_i(x) ≳ q` gibt es je Richtung höchstens etwa `C′·e`. Das ist eine Aussage über eine Richtung zur Zeit; ich habe keinen Beweis. Gemessen ist `C′ ≤ 1,90` an allen 79 Suchzeugen (§9.4).

## 6. Was ein Gegenmodell bräuchte

### 6.1 Struktur und Lemma R

Heuristik (nicht als Satz gemeint): Damit `N_{≥2}/e` die Ordnung `r²q` erreicht, muss die Paarschranke bis auf Konstanten scharf sein und Mehrfachzählung (`k ≥ 3`) selten. Das verlangt:
1. Für die meisten Typen liegt der Überschuss auf schweren Flächen, `u_F ≈ θq` (dann `u(u−1) ≈ θq(u−1)`).
2. An jedem Punkt bilden die schweren Typen ein Matching auf `[r]` (zwei schwere Typen `{i,j}`, `{i,l}` an einem Punkt `x` erzeugen viele `a` mit `k ≥ 3`: `a = x + te_i` hat dann zwei weitere Nachbarn in `S`).
3. Leichte Flächen haben `u = 1`.

Dann wäre `N_{≥2}/e ≈ C(r,2)·θq`.

**Lemma R.** Es gibt in keiner lateinischen Hülle (`r ≥ 3`, `q ≥ 2`) eine Überdeckung mit `u_F ∈ {1, q}` für alle Flächen, mindestens einer vollen Fläche und der Eigenschaft, dass an jedem Punkt die Typen der vollen Flächen paarweise disjunkt sind.

*Beweis.* Sei `F = F_12(x)` voll. Wähle `l ∉ {1,2}` und das 3-Flach `G` der Punkte von `L`, die mit `x` außerhalb `{1, 2, l}` übereinstimmen (ein lateinisches Quadrat mit `q²` Punkten). In `G` liegen je `q` Flächen der Typen `12`, `1l`, `2l`, jede Fläche vom Typ `1l` oder `2l` trifft `F` in genau einem Punkt. Wäre eine Fläche `F′` vom Typ `1l` durch `y ∈ F` voll, so hätte `y` die vollen Typen `12` und `1l`, Widerspruch. Also haben alle Flächen vom Typ `1l` in `G` genau einen Punkt, und der liegt in `F`. Dann ist `S ∩ G = F`. Die `q − 1 ≥ 1` anderen Flächen vom Typ `12` in `G` enthalten keinen Punkt von `F`, also keinen Punkt von `S`. Widerspruch zur Überdeckung. □

Lemma R schließt den Extremfall `θ = 1` aus. Es benutzt nur, dass in einem 3-Flach `G` alle drei Typen denselben Überschuss `e_G = |S ∩ G| − q` haben.

### 6.2 Sterne und leichter Überschuss (Skizze)

Die schweren Mengen eines Typs `ij` sind Teilmengen `A_ij ⊆ F_q^{[r]∖ij}` (Koordinaten außerhalb `{i,j}` der schweren Flächen). Die Matching-Bedingung verlangt, dass die Projektionen injektiv sind und dass schwere Flächen verschiedener Typen an keinem Punkt eine Koordinate teilen. Die naheliegende Lösung „gemeinsames virtuelles Zentrum“ (`A_ij = π_ij(A)` für eine Menge `A ⊆ L`) ist der Stern der Packungsarbeit. Dort schneiden sich die Partnerflächen `F_ij(c)`, `F_il(c)` in den 3-Flachs durch das Zentrum `c`, und jedes solche 3-Flach trägt dann nach dem Argument von Lemma R leichten Überschuss. Grob: Bei schwerer Belegung `θq` erzwingt jedes der `r − 2` 3-Flachs durch eine schwere Fläche leichten Überschuss `≈ θ²q` je Typ, und Gleichgewicht verlangt `θ ≲ 1/(r−1)`. Das passt zu `N_{≥2}/e ≈ C(r,2)·q/(r−1) ≈ rq/2` bei Kegelsternen. Nicht ausgeschrieben.

### 6.3 Die verbleibende Frage

Gibt es für `r ≥ 6` Überdeckungen mit `e ≪ q^{r−2}/r`, in denen für `≫ r` Typen der Überschuss auf schweren Flächen (`u ≈ θq`, `θ` fest) liegt, die Typen schwerer Flächen an jedem Punkt ein Matching bilden und die Partnerflächen nicht durch gemeinsame Zentren laufen („Dreiecks-Partner“)? Ein solches Design hätte `N_{≥2}/e ≈ C(r,2)θq` und widerlegte Kugel-Stabilität. Satz M hat dieses Muster, aber mit nur `r` schweren Typen und mit `e ≈ q^{r−2}`, also am Rand von Regime (ii). Nimmt man die lokale Bedingung aus 3-Flachs ernst, die `θ < 1/2` nahelegt (Skizze, nicht ausgeschrieben), so schlüge ein Design Satz M erst, wenn `C(r,2)/2 > r`, also ab `r = 6` (`C(6,2)/2 = 7,5 > 6`).

Mittelung über Unterflachs (3-Flachs, 4-Flachs) reproduziert in allen meinen Versuchen den Faktor `C(r,2)`: Die lokalen Bedingungen in einem 3-Flach erlauben `θ < 1/2` (die drei schweren Typen brauchen disjunkte Koordinatenmengen), und daraus folgt global nichts über `r`. Ein Beweis muss global sein.

## 7. Die gemittelte Form

### 7.1 Umformung

Sei `T` eine Überdeckung der obersten Hülle (`n = q + 1` Koordinaten), `I(a) = {i : der Nachbar von a in Richtung i liegt in T}`, `K(a) = |I(a)|`. Ein `r`-Flach `G` ist durch eine Koordinatenmenge `W`, `|W| = r`, und die Werte außerhalb `W` bestimmt; `a` ist genau dann äußerer Punkt von `G`, wenn es die Werte außerhalb `W` hat, und dann ist `k_G(a) = |W ∩ I(a)|`. Also

`Σ_G N_{≥2}(G) = Σ_{a∉L} #{W : |W ∩ I(a)| ≥ 2}`, `Σ_G e_G = C(n, r)·s`.

Der Anteil der `W` mit `|W ∩ I| ≥ 2` ist hypergeometrisch und liegt bis auf absolute Konstanten bei `min(1, C(K,2)·r²/n²)` (obere Schranke `C(K,2)·r(r−1)/(n(n−1))` exakt aus dem Erwartungswert von `C(|W∩I|, 2)`; untere Schranke Skizze). Folgerung K mit `ν = o(r²q)` heißt dann

`Σ_{a∉L} min(q²/r², C(K(a), 2)) = o(q³·s)`.

Die linke Seite fällt in `r`. Die Bedingung wird also mit wachsendem `r` schwächer; die schwächste Form ist `r = q + 1`.

### 7.2 Konsequenz

Punktweise Kugel-Stabilität für irgendein `r = r(q) → ∞` gibt die gemittelte Form mit `ν = C·r·q = o(r²q)`, also Z-T. Umgekehrt braucht die gemittelte Form keine Aussage über einzelne Schnitte.

### 7.3 Festes `r`

Bei festem `r` verlangt Folgerung K `ν = o(q)`. Satz M hat `N_{≥2}/e = rq − r²/4 = Θ(q)` bei `e = q^{r−3}(q−1)`. Punktweise ist `ν = o(q)` bei festem `r` also falsch. Gemittelt reicht nach Regime (i)

`Σ_G N_{≥2}(G) ≤ C(r,2)·Σ_G min(q, e_G + 1)·e_G`,

also: **Geht für eine Folge von Überdeckungen `T` der Anteil `f_ε` des Überschusses `Σ_G e_G`, der in Schnitten mit `e_G ≥ εq` liegt, für jedes `ε > 0` gegen 0, so ist `s(T) = ω(b/q²)`.** Denn dann ist `ν ≤ C(r,2)(εq + 1 + f_ε·q) = o(q)`, und Folgerung K gibt bei festem `r` `s ≥ (q−1)b/(1 + o(q)·q²/r²) = ω(b/q²)`. Im Z-T-Gegenfall `s = O(b/q²)` ist der mittlere Überschuss `e_G = O(q^{r−4})`, bei `r = 4` also `O(1)`. Für `r = 4` reduziert sich Z-T damit auf eine Konzentrationsfrage: Kann `T` mit `s = O(b/q²)` einen festen Anteil seines Überschusses in 4-Flachs mit `e_G ≥ εq` legen? (C für die Implikation; die Frage selbst ist offen.)

## 8. Bruchstelle und nächste Schritte

**Stand.** Kugel-Stabilität ist weder bewiesen noch widerlegt. Bewiesen sind die Ränder des Fensters (§3), die Ebenenmodelle in allgemeiner Lage (§4) und eine Reduktion auf eine Richtung (§5). Die stärkste bekannte Menge ist Satz M mit `C → 1`.

**Nächste Schritte.**
1. Dreiecks-Designs für `r = 6` gezielt bauen, mit `e ≪ q^{r−2}/r`. Volle Ebenen sind zu dick (drei Ebenen: `≈ 3rq/4`, §2.3); gesucht sind Teilmengen von Ebenen im Quotienten nach `F_q^3` oder `F_q^4`, deren schwere Flächen in `≫ r` Typen liegen. Kennzahl: Zahl der Typen mit Flächen `u ≥ θq`. Die Zufallssuche (Lauf 1, 2) ist dafür ab `r = 6` zu schwach.
2. Satz E (b) für gitterartige `P` verbessern (Szemerédi–Trotter über `F_q` reicht nicht direkt; Richtungen der reichen Geraden zählen).
3. Für die gemittelte Form bei `r = 4`: Verteilung von `e_G` in Schnitten echter kleiner `T` (Stufe-4-Daten `q = 4, 5`) messen.
4. Achsen-Stabilität (§5) mit `C′ = 2` beweisen oder widerlegen (gemessen `≤ 1,90`). Sie ist eine Aussage je Richtung und gäbe Kugel-Stabilität mit `C = 1`.

## 9. Rechnungen

### 9.1 Werkzeuge

Alles unter [`scripts/fernziel/kugel/`](../../scripts/fernziel/kugel/), Python 3 und C (gcc 13.3, `-O2`), keine externen Pakete.

| Datei | Zweck |
|---|---|
| `gen.py` | Instanzen: Quotientenmodell `quot q c r P [seed]` (`P` = `simplex` ist die volle lineare Hülle, `gen` zufällig mit lauter verschiedenen Richtungen, `match` Matching-Paar plus zufällige weitere Koordinaten, `kegel`) und volle nichtlineare Hülle `latin q r seed` (`x_r = f(x_1, …, x_{r−1})`, `f` Verkettung zufälliger lateinischer Quadrate nach Jacobson–Matthews) |
| `sa.c` | Simulated Annealing auf der Instanz: feste Größe `\|S\| = b₀ + m`, Tauschzüge, Ziel `N_{≥2} − W·(unbedeckte Blöcke)`, Temperatur geometrisch `T₀ → T₁`; liefert die beste gefundene Überdeckung |
| `zaehle.py` | unabhängiger Zähler in der vollen linearen Hülle (eigener Code, teilt nur `packung/koerper.py`): Überdeckung, `e`, alle `k(a)` direkt an der Definition |
| `hebe.py`, `pruefe_hebe.sh` | Gegencheck Lemma Q (§1) |
| `satz_m_strich.py` | Gegencheck Satz M′ in der Ebene (§2.3) |
| `achse.py` | Achsenschranke und `C′` an Zeugen (§5, §9.4) |
| `minus.py` | Satz M minus Punkte (gierig) |
| `pruefe_e.py` | Gegencheck Satz E (§4) |
| `tabelle.py` | Zusammenfassung der SA-Ausgaben |
| `lauf1.sh`, `lauf2.sh`, `lauf3.sh` | die drei Suchläufe |

Hardware: Cloud-Container, Intel Xeon @ 2,10 GHz, 4 Kerne, 15 GB RAM; je Lauf 4 (Lauf 3: 2) Prozesse parallel. Durchsatz `sa.c`: 0,7 bis 2,8 Mio. Tauschzüge/s je Prozess (100 Mio. Züge in 36 bis 135 s bei `r = 4` bis `6`, Quotienten `r = 6, 8` 0,35 bis 1,4 Mio. Züge/s (100 Mio. Züge in 73 bis 284 s)).

### 9.2 Lauf 1 (`KUGEL-LAUF1`): volle Hüllen, Zufallsstart

- Datum 15.12.2026, 07:41:26–08:14:06 (Wand 32:40 min, 7 761 Prozess-s). Protokoll `roh/lauf1/protokoll.txt`, Ausgaben `roh/lauf1/<Instanz>_m<m>_s<seed>.txt`.
- Instanzen: lineare Hülle (`gen.py quot q r−1 r simplex`) für `(q, r)` = (5,4), (7,4), (8,4), (9,4), (11,4), (5,5), (7,5), (7,6); nichtlineare Hülle (`gen.py latin q 4 1`) für `q = 5, 7, 8`.
- `m ∈ {q, 2q, bq/2, b(q−1), 3b(q−1)/2, 2b(q−1)}` mit `b = q^{r−3}`; Seeds 1, 2; 10⁸ Züge; `T₀ = rq/2`, `T₁ = 0,05`, `W = 3rq`. 132 Läufe.
- „ohne Überdeckung“: SA fand bei dieser Größe keine Überdeckung (kein Existenzurteil; kleine `m` liegen ohnehin in Regime (i)).

| Instanz | `q` | `r` | bestes `N_{≥2}/e` | bei `m` | je `m` (max über Seeds) | Satz M / M′ | `r(q+r−2)/2` | `q·C(r,2)` |
|---|---|---|---|---|---|---|---|---|
| lat_q5_r4 | 5 | 4 | 15.50 | 12 | 5: 12.00, 10: 15.20, 12: 15.50, 20: 14.90, 30: 12.80, 40: 11.18 | 16 | 14 | 30 |
| lat_q7_r4 | 7 | 4 | 21.29 | 42 | 14: 15.64, 24: 18.08, 42: 21.29, 63: 17.83, 84: 16.07; ohne Überdeckung: m = 7 | 24 | 18 | 42 |
| lat_q8_r4 | 8 | 4 | 24.07 | 56 | 16: 14.88, 32: 19.44, 56: 24.07, 84: 19.92, 112: 18.51; ohne Überdeckung: m = 8 | 28 | 20 | 48 |
| lin_q11_r4 | 11 | 4 | 39.69 | 110 | 60: 22.57, 110: 39.69, 165: 31.90, 220: 28.95; ohne Überdeckung: m = 11, 22 | 40 | 26 | 66 |
| lin_q5_r4 | 5 | 4 | 15.67 | 12 | 5: 13.60, 10: 15.60, 12: 15.67, 20: 15.50, 30: 13.67, 40: 12.00 | 16 | 14 | 30 |
| lin_q5_r5 | 5 | 5 | 20.16 | 100 | 5: 20.00, 10: 20.00, 62: 20.13, 100: 20.16, 150: 16.67, 200: 12.50 | 17 | 20 | 50 |
| lin_q7_r4 | 7 | 4 | 23.57 | 42 | 14: 16.86, 24: 18.58, 42: 23.57, 63: 19.62, 84: 17.48; ohne Überdeckung: m = 7 | 24 | 18 | 42 |
| lin_q7_r5 | 7 | 5 | 22.87 | 294 | 14: 22.57, 171: 22.26, 294: 22.87, 441: 20.94, 588: 19.11; ohne Überdeckung: m = 7 | 25 | 25 | 70 |
| lin_q7_r6 | 7 | 6 | 28.09 | 2058 | 2058: 28.09, 3087: 25.39, 4116: 22.25; ohne Überdeckung: m = 7, 14, 1200 | 33 | 33 | 105 |
| lin_q8_r4 | 8 | 4 | 28.00 | 56 | 16: 17.62, 32: 20.25, 56: 28.00, 84: 22.57, 112: 20.14; ohne Überdeckung: m = 8 | 28 | 20 | 48 |
| lin_q9_r4 | 9 | 4 | 31.64 | 72 | 18: 14.56, 40: 21.35, 72: 31.64, 108: 25.67, 144: 23.00; ohne Überdeckung: m = 9 | 32 | 22 | 54 |

Befund: Für `r = 4` und `q ≥ 5` erreicht die Suche den Wert aus Satz M bis auf 1,7 % (`q = 7`: 23,57; `q = 8`: 28,00; `q = 9`: 31,64; `q = 11`: 39,69), stets bei `m = q(q−1)`, und nie mehr. Die nichtlinearen Hüllen bleiben darunter (`q = 7`: 21,29; `q = 8`: 24,07). Für `r = 5` liegt das Beste bei `r(q+r−2)/2` (`q = 5`: 20,16 gegen 20) bzw. darunter (`q = 7`: 22,87 gegen 25). Für `r = 6` (`q = 7`) findet SA Satz M **nicht** (28,09 gegen 33 bei gleichem `m = 2058`). Die Zufallssuche ist also ab `r = 6` zu schwach, um als Beleg für das Fehlen von Gegenmodellen zu zählen.

### 9.3 Einzelzeugen und Lauf 3 (`KUGEL-LAUF3`)

- **`q = 4`, `r = 4`, `m = 6`:** `N_{≥2}/e = 84/6 = 14 > 12` (Satz M und `r(q+r−2)/2` fallen bei `q = 4` zusammen; Paarschranke 24). Jeder der 6 Typen hat genau 3 Flächen mit 3 Punkten und 13 mit einem. Die schweren Typen bilden an den Punkten **kein** Matching (Sterne `{01, 12, 13}` kommen vor). Aufruf `sa 6 20000000 2 8 0.05 48` auf `gen.py quot 4 3 4 simplex`; unabhängig gezählt: `roh/zeugen/lin_q4_r4_m6_s2.zaehle.txt`.
- **`q = 8`, `r = 4`, `m = 55`:** `N_{≥2}/e = 1544/55 = 28,073 > 28` in 3 von 3 Seeds (`sa 55 100000000 s 16 0.05 96`, `s = 1, 2, 3`, je etwa 60 s). Struktur: ein gestörtes Matching-Paar (die schweren Flächen der Typen `01, 23, 03, 12` tragen meist 7 statt 8 Punkte, `N_1 = 192`). Satz M ist also nicht exakt maximal; der Abstand ist 0,26 %. Unabhängig gezählt: `roh/zeugen/lin_q8_r4_m55_s1.zaehle.txt`.
- **Satz M minus Punkte** (`minus.py`, `q = 5, 7, 8`, `r = 4`): kein einzelner Punkt lässt sich entfernen, ohne die Überdeckung zu verlieren oder `N_{≥2}/e` zu senken (`roh/minus.txt`).
- **Lauf 3** (15.12.2026, 08:17:46–08:20:28, 24 Läufe, 309 Prozess-s; `lauf3.sh`): SA mit Start in Satz M, `m = q^{r−3}(q−1)` und `m ± q`, `T₀ ∈ {1, 4}`, `T₁ = 0,05`, `W = 3rq`, 3·10⁷ Züge, Seed 1, für `(q, r)` = (7,4), (9,4), (11,4), (7,6). Ergebnis: bei `m = q^{r−3}(q−1)` bleibt der Wert exakt `rq − r²/4` (24, 32, 40, 33), bei `m ± q` liegt das Beste darunter (z. B. `(7,6)`, `m = 2065`: 32,90; `(11,4)`, `m = 121`: 37,09). Ausgaben `roh/lauf3/`. Erster Versuch verworfen, siehe §9.6.

### 9.4 Achsenschranke an den Zeugen

`achse.py` an allen 79 Überdeckungen aus Lauf 1 (lineare Hülle) und den Einzelzeugen (`roh/achse.txt`): Die Achsenschranke `½ Σ_i Σ_x min(q−1, d_i(x))` liegt zwischen `1,00·N_{≥2}` und `1,30·N_{≥2}` (zugesichert `≥ N_{≥2}`), und `C′ = max_i Σ_x min(q−1, d_i(x))/(qe) ≤ 1,90`. Achsen-Stabilität mit `C′ = 2` ist also an allen Zeugen erfüllt (Messung).

### 9.5 Lauf 2 (`KUGEL-LAUF2`): Quotienten `r = 6, 8`

- Datum 15.12.2026, 08:14:57–08:49:01 (Wand 34:04 min, 8 118 Prozess-s). Protokoll `roh/lauf2/protokoll.txt`.
- Instanzen `gen.py quot q c r P 1` für `(q, c, r)` = (8,3,6), (11,3,6), (11,3,8), (13,3,8), (7,4,6), (8,4,8), je `P = gen` (zufällig, alle `C(r,2)` Richtungen verschieden) und `P = match` (erste zwei Koordinaten Matching-Paar wie Satz M, weitere zufällig). Die `match`-Instanzen enthalten Satz M (`C` = zwei Koordinatenebenen, `m = q^{c−2}(q−1)`).
- `m ∈ {bq/4, bq/2, b(q−1), 3b(q−1)/2}` mit `b = q^{c−2}`; Seed 1; 10⁸ Züge; `T₀ = rq/2`, `T₁ = 0,05`, `W = 3rq`. 48 Läufe. Die Spalte „Satz M / M′“ ist nur Bezugsgröße; nur die `match`-Instanzen enthalten diese Menge.

| Instanz | `q` | `r` | bestes `N_{≥2}/e` | bei `m` | je `m` (max über Seeds) | Satz M / M′ | `r(q+r−2)/2` | `q·C(r,2)` |
|---|---|---|---|---|---|---|---|---|
| gen_q11_c3_r6 | 11 | 6 | 36.33 | 110 | 110: 36.33, 165: 35.82; ohne Überdeckung: m = 30, 60 | 57 | 45 | 165 |
| gen_q11_c3_r8 | 11 | 8 | 59.70 | 60 | 30: 59.67, 60: 59.70, 110: 55.69, 165: 52.01 | 72 | 68 | 308 |
| gen_q13_c3_r8 | 13 | 8 | 61.80 | 84 | 42: 61.62, 84: 61.80, 234: 56.83; ohne Überdeckung: m = 156 | 88 | 76 | 364 |
| gen_q7_c4_r6 | 7 | 6 | 32.89 | 85 | 85: 32.89, 171: 31.67, 294: 30.44, 441: 26.55 | 33 | 33 | 105 |
| gen_q8_c3_r6 | 8 | 6 | 35.14 | 56 | 32: 32.00, 56: 35.14, 84: 30.48; ohne Überdeckung: m = 16 | 39 | 36 | 120 |
| gen_q8_c4_r8 | 8 | 8 | 42.67 | 672 | 672: 42.67; ohne Überdeckung: m = 128, 256, 448 | 48 | 56 | 224 |
| match_q11_c3_r6 | 11 | 6 | 39.76 | 110 | 110: 39.76, 165: 35.82; ohne Überdeckung: m = 30, 60 | 57 | 45 | 165 |
| match_q11_c3_r8 | 11 | 8 | 60.27 | 30 | 30: 60.27, 60: 58.50, 110: 51.00, 165: 51.88 | 72 | 68 | 308 |
| match_q13_c3_r8 | 13 | 8 | 62.92 | 84 | 42: 61.83, 84: 62.92, 234: 56.56; ohne Überdeckung: m = 156 | 88 | 76 | 364 |
| match_q7_c4_r6 | 7 | 6 | 32.89 | 85 | 85: 32.89, 294: 29.05, 441: 26.35; ohne Überdeckung: m = 171 | 33 | 33 | 105 |
| match_q8_c3_r6 | 8 | 6 | 32.50 | 16 | 16: 32.50, 32: 32.06, 56: 31.09, 84: 30.29 | 39 | 36 | 120 |
| match_q8_c4_r8 | 8 | 8 | 37.76 | 672 | 672: 37.76; ohne Überdeckung: m = 128, 256, 448 | 48 | 56 | 224 |

Befund: Kein Wert über `r(q+r−2)/2`, alle `≤ 0,7·rq`. In den `match`-Instanzen findet SA Satz M **nicht** (`(11,3,6)`: 39,76 gegen 57 bei `m = 110`; `(8,3,6)`: 32,50 gegen 39). Die Zufallssuche ist in Quotienten mit `r = 6, 8` damit ebenso schwach wie in der vollen Hülle mit `r = 6`. Lauf 2 ist kein Beleg gegen Dreiecks-Designs.

### 9.6 Abweichungen

- Ein erster Lauf 1 im λ-Modus (`sa.c` mit `m ≤ 0`: Kippzüge ab der vollen Menge, Ziel `N_{≥2} − λe`, `T₀ = 2`) lieferte für alle `λ` dieselben schwachen Werte (z. B. `q = 11`: 17,0 gegen 40). Abgebrochen, Ausgaben gelöscht, ersetzt durch den Modus mit fester Größe. Der λ-Modus ist im Code geblieben, wird aber in keinem Ergebnis benutzt.
- `sa.c` übernahm den Startzustand nicht als Bestwert. Bei Start in einer Überdeckung (Lauf 3) meldete es deshalb „KEINE Überdeckung“. Korrigiert (eine Zeile, keine Zufallszahl), Lauf 3 wiederholt. Für Läufe mit Zufallsstart (Lauf 1, 2) ändert sich nur etwas, wenn der Zufallsstart schon eine Überdeckung ist, und dann nur nach oben. Probe: `lin_q5_r4 m=5 s=1` und `lat_q5_r4 m=10 s=1` aus Lauf 1 mit dem korrigierten Code neu gerechnet, Ausgaben byte-gleich (`cmp`).
- Die automatische Verkettung „Lauf 2 nach Lauf 1“ (`pgrep -f lauf1.sh`) fand ihre eigene Befehlszeile und wartete endlos; Lauf 2 wurde von Hand um 08:14:57 gestartet.
- `gen.py … gen` lief bei unerfüllbarer Richtungsbedingung (`C(r,2) > (q^c−1)/(q−1)`) endlos; jetzt Abbruch mit Meldung.
- `docs/THEOREMS.md` nicht geändert: Alle neuen Aussagen sind Belegart C oder Messung; das Register führt nur B, die Nummern vergibt die Abnahme (wie bei der Packungsarbeit).
- Budget: etwa 1,5 h Wand (4,5 Prozess-h: 7 761 + 8 118 + 309 s), davon Lauf 1 0,54 h, Lauf 2 0,57 h, Lauf 3 0,05 h, Prüfungen und Einzelzeugen etwa 0,2 h; Vorversuche der ersten Sitzungshälfte (q = 4 bis 9, je unter 2 min) nicht protokolliert.

## 10. Reproduktion

Aus `scripts/fernziel/kugel/` (Laufzeiten auf der Hardware aus §9.1):

```bash
python3 zaehle.py matching 7 4          # Satz M, 0,03 s; alle Paare: roh/satz_m.txt
python3 satz_m_strich.py 30 1           # Satz M′, 35/35
./pruefe_hebe.sh                        # Lemma Q, 6/6 UEBEREINSTIMMUNG in roh/hebe.txt
python3 pruefe_e.py 60 1                # Satz E, 60/60 OK
python3 minus.py 8 4                    # Satz M minus Punkte
./lauf1.sh; ./lauf2.sh; ./lauf3.sh      # Suchläufe (33 min, 34 min, 3 min)
python3 tabelle.py roh/lauf1            # Tabelle §9.2
python3 achse.py 9 4 roh/lauf1/lin_q9_r4_*_s*.txt
gcc -O2 -o sa sa.c -lm && python3 gen.py quot 8 3 4 simplex > i.txt && ./sa 55 100000000 1 16 0.05 96 < i.txt   # q = 8-Zeuge, etwa 60 s
```

Hauptergebnis (Satz M, deterministisch): `python3 zaehle.py matching 7 4 | sha256sum` gibt `971ad5087a2aea6c655fed4de63deb4c50131e0ced98bba0906446cfeae76ec5`, `python3 zaehle.py matching 7 6 | sha256sum` gibt `9b8a7335b240f19242d737be6111df5633ca6d30547e8b3a2d225572fe8c159f` (`N_{≥2}/e = 24` bzw. `33`).

SHA-256 aller Rohausgaben: `roh/SHA256SUMS` (221 Dateien; Prüfung im Verzeichnis `roh/` mit `sha256sum -c SHA256SUMS`). `roh/satz_m.txt` enthält Laufzeiten und ist deshalb nicht bytegleich reproduzierbar; die SA-Ausgaben sind es (feste Seeds, Probe in §9.6).
