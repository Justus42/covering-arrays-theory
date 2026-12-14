# Packungs-Stabilität: widerlegt – Gegenmodelle mit `vc/e ≈ r` bis `r = √q + 2`; `vc` ist die falsche Größe

**Auftrag:** [`AUFTRAG_FABLE_CC_PACKUNGSSTABILITAET.md`](../auftraege/AUFTRAG_FABLE_CC_PACKUNGSSTABILITAET.md), bearbeitet in Claude Code am 14.12.2026, Branch `claude/packung`. Code und unveränderte Rohausgaben: [`scripts/fernziel/packung/`](../../../scripts/fernziel/packung/). Keine Bridge-Anfragen.

**Status:** Handbeweise in einem Durchgang plus Rechnungen (Suche in C und Python, CP-SAT, unabhängige Zähler in der vollen Hülle). Nicht gegengelesen. Z-T (`s = ω(b/q²)`) ist **nicht** bewiesen und **nicht** widerlegt. Widerlegt ist die Aussage, über die der Weg laufen sollte, in ihrer punktweisen Form: `vc(S) ≤ C·e(S)` mit `C = o(r)` für Überdeckungen eines `r`-Flachs. Die Gegenmodelle reichen bis `r = √q + 2`.

**Kernbefunde:**
- **Gegenmodell mit wachsendem `r` (Satz H).** Für `q = q₀²` mit `q₀ = 2^h ≥ 4` und `r = q₀ + 2` gibt es eine Überdeckung `S` der linearen `r`-Hülle über `F_q` mit `vc(S) = (r − 1 − 2/(r−3))·e(S)` exakt. Das ist `r = √q + 2 ≤ q` und `vc/e ≈ r`. Der Beweis ist eine Rechnung von fünf Zeilen; dahinter steht das reguläre Hyperoval. Nachgerechnet für `q₀ = 4, 8, 16` (`r = 6, 10, 18`).
- **Der Quotient wächst mit `r`.** Die vc-Suche ([`R3_TQ_VC_SUCHE_CLAUDECODE.md`](../R3_TQ_VC_SUCHE_CLAUDECODE.md), Nr. 156 korrigiert) hatte `vc/e = 29/11` bei `q = 7`, `r = 4` gefunden und kein Wachstum mit `r`. Die Modelle hier sind strukturiert und wachsen: für `r = 4` bis `31/7 ≈ 4,43` (`q = 29`; Lemma 5 erlaubt `6`), für `r = 5, …, 10` bis 4,56; 5,69; 6,45; 7,61; 8,11; 8,71. Das kleinste ist `q = 7`, `r = 4` mit `vc = 2,5·e`.
- **Zwei Bauarten.** Beide entstehen aus einer Menge `C` in der Ebene `F_q²`, die man in die Hülle hebt (Lemma Q).
  - *Stern:* `C` besteht aus dem Nullpunkt und `t` Segmenten auf Konfliktgeraden durch `0`. Schwere Flächen, `vc/e → t`. Instanzen für `r = 4, …, 10` bei kleinem `q`.
  - *Perfekte Cliquen-Pflasterung:* Der Konfliktgraph ist die disjunkte Vereinigung von `e` Cliquen `K_r` (volle Kugeln `B(a)`), also `vc = (r−1)·e`, und jede 2-Fläche trägt höchstens zwei Punkte. Instanzen für `r = 3, …, 7`.
- **Die Modelle sind kein Gegenmodell zu `ρ_r = o(r³q)`.** In allen ist `N_{≥2}/e ≤ r(q+r−2)/2`, also `σ_r/e ≤ g_r`, genau wie auf der Transversalklasse. Satz 5 verliert dort den Faktor `vc/e ≈ r`. `vc` zählt Cliquen voll, die für `σ_r` fast nichts kosten.
- **Bruchstelle neu.** Statt `vc` gegen `e` ist `N_{≥2}` gegen `e` zu beschränken (Folgerung K): Z-T folgt aus `Σ_G N_{≥2}(G) = o(r²q)·Σ_G e_G`. Trivial ist `q·C(r,2)`; es fehlt wieder der Faktor `r`, aber für diese Größe gibt es kein Gegenmodell. Satz 6 ist ein Zwischenschritt, der beide Bauarten einzeln erledigt.

| Aussage | Ergebnis | Belegart (Vorschlag) | Stelle |
|---|---|---|---|
| Z-T (`s = ω(b/q²)`) | nicht erreicht, nicht widerlegt | offen | §7 |
| Packungs-Stabilität „`vc(S) ≤ C·e(S)` mit `C = o(r)`“, punktweise, lineare Hülle, `r ≤ q` | **widerlegt** für `r = √q + 2` (`q = 4^h`), und für festes gerades `r` | C + Messung | §3, §4 |
| `vc/e > 2` für `r = 4` (Nr. 156 ist schon korrigiert: 29/11 bei `q = 7`) | bestätigt mit strukturierten Zeugen: `q = 7`: `vc = 35`, `e = 14`; `q = 29`: `vc = 899`, `e = 203` (`31/7`) | Messung (CP-SAT optimal, volle Hülle) | §4 |
| Lemma Q (Quotientenmodell): `S(C) = L ∩ ψ⁻¹(C)`; Überdeckung ⇔ `C` trifft jede Gerade mit Richtung `u_i − u_j`; `e = q^{r−3}(\|C\| − q)`; Cliquen und `N_k` heben sich mit Faktor `q^{r−3}` | bewiesen, an 120 Zufallsmengen zugesichert | C + Messung | §1 |
| Satz S (Sternmodell): `e = q^{r−3}·m`, `vc ≥ q^{r−3}(t(m−1)+1)`, also `vc/e ≥ t − (t−1)/m`; in Kegelstellung mit `t = r` Gleichheit und `N_{≥2} ≤ e·r(q+r−2)/2` | bewiesen | C + Messung | §2 |
| Satz H (Hyperoval-Stern): `q = q₀²`, `q₀` gerade, `r = q₀+2`: `vc = (q₀²−3)·q^{r−3}`, `e = (q₀−1)·q^{r−3}` | bewiesen; Ebene nachgerechnet für `q₀ = 2, 4, 8, 16`, volle Hülle mit exaktem `α` für `q₀ = 4` | C + Messung | §3 |
| Sterninstanzen `r = 4, …, 10` (Tabelle §4), größtes `vc/e` je `r`: 4,43; 4,56; 5,69; 6,45; 7,61; 8,11; 8,71 | gerechnet; `vc` der Ebene exakt, volle Hülle exakt für `r = 4` und `(q, r) = (16, 6)` | Messung | §4 |
| Satz S′: Für jedes gerade `r ≥ 4` gibt es Primzahlen `q` positiver Dichte mit Kegelstern, `vc/e = r − (r−1)²/(q−1)` | bewiesen mit Kummer-Theorie und Chebotarev; nicht eigens nachgerechnet | C | §4 |
| Satz G (perfekte Pflasterung): Bedingung (M) ⇒ Konfliktgraph = `e` disjunkte `K_r` + isolierte Punkte, `vc = (r−1)e`, `N_{≥2} = (1 + C(r,2))·e`, `σ_r ≤ r(r−1)(r−2)·e/2` | bewiesen; volle Hülle direkt gezählt für `r = 4` (`q = 31, 37, 43`) und `r = 5` (`q = 157`) | C + Messung | §5 |
| Perfekte Muster: `r = 3` ab `q = 5`; `r = 4` ab `q = 31`; `r = 5`: `q = 157`; `r = 6`: `q = 2281`; `r = 7`: `q = 3 980 551` (die letzten beiden in symmetrischen Teilfamilien, nicht minimal) | gerechnet; Suchen für `r = 4` (`q ≤ 25`) und `r = 5` (Primzahlen `q < 157`) vollständig ohne Treffer | Messung | §5 |
| Satz G′: Für jedes `r ≥ 3` gibt es Primzahlen positiver Dichte mit perfektem Muster | Beweisskizze (private Primteiler, Kummer, Chebotarev) | C (Skizze) | §5 |
| In allen Modellen: `N_{≥2}/e ≤ r(q+r−2)/2` und `σ_r/e ≤ g_r` | bewiesen für Satz H, Kegelsterne und Satz G; sonst gerechnet | C + Messung | §6 |
| Satz 6: `N_{≥2} ≤ Σ_{F∈𝓕} u_F(u_F−1) + r(q−1)·vc(G ∖ E(𝓕))` für jede Flächenfamilie `𝓕` | bewiesen, an 10 Zufallsüberdeckungen zugesichert | C + Messung | §6 |
| Folgerung K: `Σ_G N_{≥2}(G) ≤ ν·Σ_G e_G` ⇒ `s ≥ (q−1)b/(1 + ν·q(q−1)/(r(r−1)))`; Z-T ⇐ `ν = o(r²q)`; trivial `ν ≤ q·C(r,2)` | bewiesen (Umformulierung von Folgerung 5.2) | C | §6 |
| Kugel-Stabilität „`N_{≥2}(S) ≤ C·r·q·e(S)`“, `r ≥ 4` | offen; kein Gegenmodell; Gleichheit `r(q+r−2)/2` in Satz H | Frage | §7 |
| Kegelsterne mit `t = r`: in den vollständigen Suchen keiner mit `q < (r−2)²` | Beobachtung | Messung | §4 |

## 0. Bezeichnungen

Wie im Stufe-4-Bericht (§0–§2). `q` Primzahlpotenz, `r ≥ 3`, `L = {y ∈ F_q^r : Σ y_i = 0}` die lineare Hülle. Die 2-Fläche vom Typ `{i, j}` durch `x` ist `F_{ij}(x) = {x + t(e_i − e_j) : t ∈ F_q}`. `S ⊆ L` heißt Überdeckung, wenn `u_F = |S ∩ F| ≥ 1` für jede 2-Fläche gilt. `e = |S| − q^{r−2}`.

- **Konfliktgraph `G(S)`:** Ecken `S`, Kanten die Paare im Hamming-Abstand 2 (gleiche 2-Fläche). `vc(S) = |S| − α(S)`.
- **Kugeln:** Für `a ∉ L` ist `B(a)` die Menge der `r` Punkte von `L` im Abstand 1 von `a`. `B(a)` ist eine Clique. `k(a) = |B(a) ∩ S|`, `N_k = #{a : k(a) = k}`, `N_{≥2} = Σ_{k≥2} N_k`.
- Aus Stufe 4: `σ_r ≤ Σ_{k≥2}(r−k)·N_k ≤ (r−2)·N_{≥2}`; Satz 5: `N_{≥2} ≤ vc·r(q+r−2)/2`, `σ_r ≤ vc·g_r` mit `g_r = r(r−2)(q+r−2)/2`; Lemma 5: `e ≤ vc ≤ C(r,2)·e`.

Zwei Tatsachen werden mehrfach gebraucht:

- **(P1)** Zwei Punkte `x ≠ y` einer 2-Fläche haben genau zwei gemeinsame Nachbarn außerhalb von `L` (die beiden „gemischten“ Punkte). Also `Σ_a C(k(a), 2) = 2·|E(G)| = Σ_F u_F(u_F − 1)` und `N_{≥2} ≤ Σ_F u_F(u_F−1)` (**Paarschranke**).
- **(P2)** Für `a ≠ a′` außerhalb von `L` ist `|B(a) ∩ B(a′)| ≤ 2`. (Sind `x ≠ y` gemeinsam, so sind `a, a′` die beiden gemischten Punkte zu `x, y`; ein dritter gemeinsamer Punkt läge auf einer Achsengeraden durch `a`, und die trifft `L` nur einmal.)

## 1. Lemma Q: das Quotientenmodell

Seien `u_1, …, u_r ∈ F_q²` paarweise verschieden und nicht alle auf einer Geraden, `P = {u_1, …, u_r}`. Setze `ψ: F_q^r → F_q²`, `ψ(y) = Σ y_i u_i`. `D(P)` sei die Menge der Richtungen `F_q^*·(u_i − u_j)`. Für `C ⊆ F_q²` sei

`S(C) = {y ∈ L : ψ(y) ∈ C}`,

und `Γ_C` der Graph auf `C`, in dem `c ≠ c′` benachbart sind, wenn `c − c′` eine Richtung aus `D(P)` hat.

**Lemma Q.**
- (a) `|S(C)| = q^{r−3}·|C|`, also `e(S(C)) = q^{r−3}·(|C| − q)`.
- (b) `ψ` bildet jede Fläche `F_{ij}(x)` bijektiv auf die Gerade `ψ(x) + F_q(u_i − u_j)` ab, und über jeder Geraden dieser Richtung liegen genau `q^{r−3}` Flächen vom Typ `{i, j}`. Also ist `u_F = |C ∩ ψ(F)|`, und `S(C)` ist genau dann eine Überdeckung, wenn `C` jede Gerade mit Richtung in `D(P)` trifft.
- (c) `vc(S(C)) ≤ q^{r−3}·vc(Γ_C)`.
- (d) Seien `Q_1, …, Q_p ⊆ C` paarweise disjunkt, und jedes `Q_s` liege auf einer Geraden mit Richtung in `D(P)` oder habe die Form `z − δP` mit `δ ≠ 0`. Dann ist `vc(S(C)) ≥ q^{r−3}·Σ_s (|Q_s| − 1)`.
- (e) `N_k(S(C)) = q^{r−3}·#{(z, δ) ∈ F_q² × F_q^* : |(z − δP) ∩ C| = k}`.

*Beweis.* (a) `ψ(L)` wird von den `u_i − u_j` erzeugt, ist also `F_q²`; der Kern von `ψ|_L` hat Dimension `r−3`. (b) `ψ(x + t(e_i − e_j)) = ψ(x) + t(u_i − u_j)`, injektiv in `t`. Das Urbild einer Geraden in `L` hat `q·q^{r−3}` Punkte und ist eine Vereinigung von Flächen des Typs. (c) Konfliktpartner haben nach (b) benachbarte Bilder; das Urbild einer Knotenüberdeckung von `Γ_C` ist also eine von `G(S(C))`. (d) Liegt `Q` auf der Geraden `g`, so enthält jede der `q^{r−3}` Flächen über `g` genau `|Q|` Punkte über `Q`; das sind disjunkte Cliquen. Für `Q = z − δP`: Die Abbildung `a ↦ (ψ(a), Σ a_i)` ist linear und surjektiv auf `F_q³`, weil die `(u_i, 1)` den `F_q³` erzeugen. Es gibt also `q^{r−3}` Punkte `a` mit `ψ(a) = z`, `Σ a_i = δ`. Für sie ist `B(a) = {a − δe_i}` und `ψ(a − δe_i) = z − δu_i`, also `B(a) ⊆ S(C)`. Für `a ≠ a′` in derselben Faser ist `B(a) ∩ B(a′) = ∅`, denn `a − δe_i = a′ − δe_j` gäbe `ψ(a) − ψ(a′) = δ(u_i − u_j) ≠ 0`. Cliquen über verschiedenen `Q_s` sind disjunkt, und eine Knotenüberdeckung lässt je Clique höchstens eine Ecke aus. (e) Dieselbe Faserzählung; `i ↦ z − δu_i` ist injektiv. □

**Prüfung.** `lemma_q_test.py` vergleicht (a)–(e) an 120 Zufallspaaren `(P, C)` für `(q, r) = (5,4), (7,4), (4,4), (5,5)` in der vollen Hülle; alle Zusicherungen bestanden.

## 2. Das Sternmodell

Sei `n` ein Teiler von `q − 1`, `m = (q−1)/n ≥ 2`, `Δ ≤ F_q^*` die Untergruppe vom Index `n`, und `t = n + 1`. Seien `w_1, …, w_t ∈ F_q² ∖ {0}` paarweise nicht parallel, jedes `w_s` parallel zu einer Richtung aus `D(P)`. Setze

`C = {0} ∪ Δw_1 ∪ … ∪ Δw_t`.

Dann ist `|C| = 1 + tm = q + m`. Jedes „Segment“ `{0} ∪ Δw_s` liegt auf einer Geraden mit Richtung in `D(P)`, ist also eine Clique in `Γ_C`.

**Satz S.**
- (i) `C` trifft genau dann jede Gerade mit Richtung in `D(P)`, wenn für jedes `d ∈ D(P)` die Nebenklassen `det(w_s, d)·Δ`, über die `s` mit `w_s ∦ d`, ganz `F_q^*/Δ` ausschöpfen.
- (ii) Dann ist `S = S(C)` eine Überdeckung mit `e = q^{r−3}·m` und `q^{r−3}·(t(m−1) + 1) ≤ vc(S) ≤ q^{r−3}·tm`. Insbesondere `vc/e ≥ t − (t−1)/m`.
- (iii) Trifft zusätzlich jede Gerade mit Richtung in `D(P)`, die keine der `t` Segmentgeraden `F_q·w_s` ist, `C` in genau einem Punkt, so ist `vc(S) = q^{r−3}·(t(m−1)+1)` und `N_{≥2}(S) ≤ μ·(m+1)·e`. Dabei ist `μ` die Zahl der Paare `{i, j}`, deren Richtung eine Segmentrichtung ist.

*Beweis.* (i) Die Geraden mit Richtung `d` sind die Fasern von `λ_d(x) = det(x, d)`. Die Faser über `0` enthält den Nullpunkt. Auf `Δw_s` nimmt `λ_d` genau die Werte `det(w_s, d)·Δ` an. (ii) `tm = (n+1)m = q − 1 + m`. Untere Schranke: Lemma Q (d) mit `Q_1 = {0} ∪ Δw_1` und `Q_s = Δw_s` für `s ≥ 2`; `Σ(|Q_s| − 1) = m + (t−1)(m−1)`. Obere Schranke: `vc(Γ_C) ≤ |C| − 1`. (iii) `Γ_C` hat dann nur Kanten innerhalb der Segmente, und `0` zusammen mit allen bis auf einen Punkt je `Δw_s` ist eine Knotenüberdeckung der Größe `1 + t(m−1)`; dazu Lemma Q (c). Für `N_{≥2}` die Paarschranke (P1): Nur die Flächen über Segmentgeraden haben `u_F > 1`, nämlich `u_F = m + 1`, und davon gibt es `μ·q^{r−3}`. □

**Kegelstellung.** `P = {(1,0)} ∪ {(0, y_k) : k = 1, …, r−1}` mit paarweise verschiedenen `y_k`. Dann hat `D(P)` nur `r` Richtungen: `(0,1)` (von allen `C(r−1, 2)` Paaren auf der Achse) und `(1, −y_k)`. Umgekehrt lässt sich jede Menge von `r` Richtungen so schreiben. Mit `t = r`, `n = r − 1`, `w_0 = c_0·(0,1)`, `w_k = c_k·(1, −y_k)` wird (i) zu:

- **(K0)** `c_1, …, c_{r−1}` liegen in paarweise verschiedenen Klassen modulo `Δ`.
- **(K_l)** für jedes `l`: `−c_0` und die `c_k(y_k − y_l)`, `k ≠ l`, liegen in paarweise verschiedenen Klassen.

Es sind jeweils `n` Werte in `n` Klassen. Also gilt (iii) automatisch, mit `μ = C(r, 2)`:

`vc/e = r − (r−1)/m = r − (r−1)²/(q−1)` und `N_{≥2} ≤ C(r,2)·(m+1)·e = e·r(q+r−2)/2`.

Die rechte Seite ist genau der Wert, den Satz 5 auf der Transversalklasse gibt.

## 3. Satz H: der Hyperoval-Stern

**Satz H.** Sei `q₀ = 2^h ≥ 4`, `q = q₀²`, `r = q₀ + 2`. Sei `E = F_{q₀} ⊂ F_q` und `U = {x ∈ F_q : x^{q₀+1} = 1}`. Setze

`P = {(1, 0)} ∪ {(0, y) : y ∈ U}` und `C = {(ax, a) : a ∈ E, x ∈ U ∪ {0}}`.

Dann ist `S = S(C)` eine Überdeckung der linearen `r`-Hülle über `F_q` mit

`e = (q₀ − 1)·q^{r−3}`, `vc(S) = (q₀² − 3)·q^{r−3}`, also `vc/e = q₀ + 1 − 2/(q₀−1) = r − 1 − 2/(r−3)`,

und `N_{≥2}(S) ≤ e·r(q+r−2)/2`.

*Beweis.* Das ist ein Kegelstern mit `Δ = E^*`, `n = q₀ + 1`, `m = q₀ − 1`, `t = q₀ + 2 = r`. Segmente: `w_0 = (0, 1)` und `w_x = (x, 1)` für `x ∈ U`. Wegen Charakteristik 2 sind die Richtungen von `P` gerade `(0,1)` und `(1, y)`, `y ∈ U`, und `w_x` ist parallel zu `(1, x^{−1})` mit `x^{−1} ∈ U`. Weil `q₀ − 1` und `q₀ + 1` teilerfremd sind, ist `F_q^* = E^* × U`: Die Klasse von `x` in `F_q^*/E^*` ist durch `x^{q₀−1} ∈ U` bestimmt, und `U` ist ein Vertretersystem.

- Richtung `(0, 1)`: `det(w_x, (0,1)) = x`. Die `x ∈ U` treffen jede Klasse genau einmal.
- Richtung `(1, y)`, `y ∈ U`: `det((v_1, v_2), (1, y)) = v_1 y + v_2`. Für `w_0` ist das `1`, für `w_x` mit `x ≠ y^{−1}` ist es `1 + z` mit `z = xy ∈ U ∖ {1}`. Nun ist `(1+z)^{q₀} = 1 + z^{−1} = (1+z)/z`, also `(1+z)^{q₀−1} = z^{−1}`. Die Klassen sind `1` und die `z^{−1}` mit `z ∈ U ∖ {1}`: paarweise verschieden, alle `q₀ + 1` Klassen.

Also gilt Satz S (i) und (iii). `t(m−1) + 1 = (q₀+2)(q₀−2) + 1 = q₀² − 3`. □

**Geometrisch.** Als `E`-Vektorraum ist `F_q²` vierdimensional. `C ∖ {0}` ist der Kegel über `q₀ + 2` Punkten von `PG(3, q₀)`, die in der Ebene `{(x, a) : x ∈ F_q, a ∈ E}` liegen und dort das reguläre Hyperoval bilden (Kegelschnitt `x^{q₀+1} = 1` plus Kern `x = 0`). Die Bedingung „(K_l)“ sagt: Jede Gerade der Ebene durch einen Punkt des Hyperovals trifft es in genau einem weiteren Punkt. Für ungerades `q₀` gibt es keine Hyperovale, und die Rechnung bricht an `−1 ∈ U`.

**Prüfung.** `hyperoval.py` baut `P` und `C` aus der Definition und prüft ohne die Rechnung des Beweises:

| `q₀` | `q` | `r` | `\|C\|` | Geradenbelegungen | `vc(Γ_C)` (CP-SAT, optimal) | `vc/e` | `N_{≥2}/e` | `r(q+r−2)/2` |
|---|---|---|---|---|---|---|---|---|
| 2 | 4 | 4 | 5 | `{1: 12, 2: 4}` | 1 | 1 | 12 | 12 |
| 4 | 16 | 6 | 19 | `{1: 90, 4: 6}` | 13 | 4,3333 | 60 | 60 |
| 8 | 64 | 10 | 71 | `{1: 630, 8: 10}` | 61 | 8,7143 | 360 | 360 |
| 16 | 256 | 18 | 271 | `{1: 4590, 16: 18}` | 253 | 16,8667 | nicht gerechnet | 2448 |

Für `q₀ = 4` ist zusätzlich die volle Hülle gerechnet (`huelle.bericht`, ohne Lemma Q): `|L| = 16⁵`, `|S| = 77 824`, Überdeckung, `e = 12 288`, `α = 24 576` (CP-SAT optimal), `vc = 53 248 = (13/3)·e`, `N_{≥2} = 737 280 = 60·e`, `σ_r = 1 474 560 = 120·e` (direkt und über das Kugelbild), `g_r = 240`.

## 4. Sterninstanzen und Satz S′

**Kleinstes Sternmodell über 2.** `q = 7`, `r = 4`, `P = {(0,0), (1,0), (0,1), (0,3)}`, `Δ = {±1}` (`n = 3`), Segmente `±(0,1)`, `±(3,0)`, `±(1,4)`, `±(2,5)`. Also

`C = {(0,0), (0,1), (0,6), (3,0), (4,0), (1,4), (6,3), (2,5), (5,2)}`, `S = {y ∈ F_7⁴ : Σ y_i = 0, (y_2, y_3 + 3y_4) ∈ C}`.

`|S| = 63`, `e = 14`, `u_F ∈ {1, 3}` (42 Flächen mit drei Punkten), `α(S) = 28` (CP-SAT optimal in der vollen Hülle), `vc = 35 = 2,5·e`, `N_{≥2} = 252 = 18·e`, `σ_r = 378 = 27·e` (`g_r = 36`). Der Suchzeuge der vc-Suche bei `q = 7` liegt mit `29/11 ≈ 2,64` (`e = 11`) darüber; er ist kein Sternmodell.

**Gegenprüfung ohne Löser.** Die Sterne mit `q = 7` (`t = 4`: `vc = 35`, `e = 14`; `t = 3`: `vc = 49`, `e = 21`) liegen als Punktlisten in [`zeugen/`](../../../scripts/fernziel/packung/zeugen/) und sind mit dem unabhängigen Prüfer der vc-Suche (`scripts/fernziel/vc_suche/pruefe_vc.py`, Verzweigung, kein CP-SAT) bestätigt. Für `q = 11, 13, 29` liegen die Zeugen ebenfalls dort; der Prüfer wurde bei `q = 11` nach 60 s und bei `q = 13` nach 300 s abgebrochen.

**Tabelle.** `t` Segmente der Länge `m`; „K“ = Kegelstellung mit `t = r` (Tiefensuche `stern.py kegel`), „A“ = allgemeines `P` (`stern.py`, nur `r = 4`). `vc(Γ_C)` ist jeweils mit CP-SAT optimal gerechnet und gleich `t(m−1)+1`.

| `r` | `q` | Art | `t` | `m` | `vc/e` | `N_{≥2}/e` | `r(q+r−2)/2` | volle Hülle |
|---|---|---|---|---|---|---|---|---|
| 4 | 7 | A | 3 | 3 | 2,3333 | 18 | 18 | `α` exakt, `vc = 49`, `e = 21` |
| 4 | 7 | A, K | 4 | 2 | 2,5 | 18 | 18 | `α` exakt, `vc = 35`, `e = 14` |
| 4 | 11 | A | 3 | 5 | 2,6 | 24 | 26 | `α` exakt, `vc = 143`, `e = 55` |
| 4 | 13 | A, K | 4 | 4 | 3,25 | 30 | 30 | `α` exakt, `vc = 169`, `e = 52` |
| 4 | 19 | A | 4 | 6 | 3,5 | 38 | 42 | `α` exakt, `vc = 399`, `e = 114` |
| 4 | 25 | A | 4 | 8 | 3,625 | 48 | 54 | – |
| 4 | 29 | A | 5 | 7 | 4,4286 | 48 | 62 | `α` exakt, `vc = 899`, `e = 203` |
| 5 | 29 | K | 5 | 7 | 4,4286 | 67 | 80 | Überdeckung, `e`, `N_k` direkt gezählt (`voll.c`) |
| 5 | 37 | K | 5 | 9 | 4,5556 | 82 | 100 | – |
| 6 | 16 | K | 6 | 3 | 4,3333 | 60 | 60 | `α` exakt (Satz H, §3) |
| 6 | 81 | K | 6 | 16 | 5,6875 | 182 | 255 | – |
| 7 | 31 | K | 7 | 5 | 5,8 | 95 | 126 | Überdeckung, `e = 4 617 605`, `N_{≥2} = 95·e` direkt gezählt (`voll.c`) |
| 7 | 67 | K | 7 | 11 | 6,4545 | 177 | 252 | – |
| 8 | 64 | K | 8 | 9 | 7,2222 | 185 | 280 | – |
| 8 | 127 | K | 8 | 18 | 7,6111 | 376 | 532 | – |
| 9 | 73 | K | 9 | 9 | 8,1111 | 264 | 360 | – |
| 10 | 64 | K | 10 | 7 | 8,7143 | 240 | 360 | – (das von der Suche gefundene Modell; das aus Satz H hat `N_{≥2}/e = 360`) |
| 18 | 256 | K | 18 | 15 | 16,8667 | – | 2448 | – (Satz H) |

Wo die volle Hülle nicht mit exaktem `α` gerechnet ist, folgt `vc(S) = q^{r−3}·vc(Γ_C)` aus Satz S (iii), also aus Lemma Q.

**Vollständige Suchen ohne Treffer.**
- Kegelstellung, `t = r`: `r = 5`: `q = 9, 13, 17, 25, 41`. `r = 6`: `q = 11, 31, 41, 61, 71, 101`. `r = 7`: `q = 13, 19, 25, 37, 43, 49, 61, 73, 79, 97, 103, 109, 127`. `r = 8`: `q = 29, 43, 71, 113`. `r = 9`: `q = 17, 25, 41, 49, 81, 89, 97`. `r = 10`: `q = 19, 37, 73`.
- Allgemeines `P`, `r = 4`: `t = 3`: `q = 5`. `t = 5`: `q = 13, 17, 25`. `t = 6` (alle sechs Richtungen sind Segmente; das gäbe `vc/e → 6`): `q = 11, 16, 31, 41`.

**Beobachtung.** Alle gefundenen Kegelsterne mit `t = r` und `m ≥ 2` haben `q ≥ (r−2)²`, also `r ≤ √q + 2`, mit Gleichheit genau in Satz H. Die vollständigen Suchen enthalten für `r = 6, …, 10` alle zulässigen `q < (r−2)²` und fanden dort nichts. Ob das für Kegelsterne allgemein gilt, ist offen.

**Satz S′.** Für jedes gerade `r ≥ 4` gibt es eine Menge von Primzahlen `q` positiver Dichte, zu denen ein Kegelstern mit `t = r` existiert. Für diese `q` gibt es also Überdeckungen der linearen `r`-Hülle mit `vc/e = r − (r−1)²/(q−1)`.

*Beweis.* Sei `n = r − 1` (ungerade). Indizes `k, l ∈ Z_n`, und `χ = log_g mod n` zu einer Primitivwurzel `g`.

*Kombinatorik.* Angenommen `χ(y_k − y_l) = c − (k+l)/2` für alle `k ≠ l` (Division durch 2 in `Z_n`). Das ist symmetrisch in `k, l`, und das passt, weil `−1 ∈ Δ` ist (`m = (q−1)/n` ist gerade). Setze `c_k = g^k` und `c_0 = −g^c`. Dann gilt (K0), und in (K_l) hat `−c_0` die Klasse `c` und `c_k(y_k − y_l)` die Klasse `c + (k − l)/2`. Für `k ≠ l` sind das genau die Klassen `≠ c`, jede einmal.

*Zahlentheorie.* Wähle ganze Zahlen `y_1, …, y_n` und Primzahlen `π_{kl} > n` (`l < k`) so, dass `π_{kl}` die Differenz `d_{kl} = y_k − y_l` genau einmal teilt und keine andere Differenz. Induktiv: Sind `y_1, …, y_{k−1}` gewählt, so nimm neue Primzahlen `π_{k1}, …, π_{k,k−1}`, größer als alle bisherigen Primzahlen und Differenzen, und bestimme `y_k` mit dem chinesischen Restsatz aus `y_k ≡ y_l + π_{kl} (mod π_{kl}²)` und `y_k ≢ y_j (mod π)` für alle alten `π` und alle `j < k`. Sei `K = Q(ζ_n)` und `M = K(d_{kl}^{1/n} : l < k)`. Jedes `π_{kl}` ist in `K` unverzweigt und hat Bewertung 1 in `d_{kl}` und 0 in den anderen Differenzen. Ein Produkt `Π d_{kl}^{a_{kl}}`, das in `K` eine `n`-te Potenz ist, hat also `n | a_{kl}`. Nach Kummer ist `Gal(M/K) ≅ (Z/n)^{C(n,2)}`. Nach Chebotarev gibt es zu jedem Tupel `(x_{kl})` Primzahlen `q ≡ 1 (mod n)` positiver Dichte und ein Primideal `𝔮 | q` von `K` mit `d_{kl}^{(q−1)/n} ≡ ζ_n^{x_{kl}} (mod 𝔮)`. Wähle `g` mit `g^{(q−1)/n} ≡ ζ_n (mod 𝔮)`; dann ist `χ(d_{kl}) = x_{kl}`. Mit `x_{kl} = c − (k+l)/2` und `q` größer als alle `|d_{kl}|` folgt die Behauptung. □

Für ungerades `r` gibt es Instanzen (`r = 5, 7, 9`), aber keinen Existenzsatz: `Z_n` hat für gerades `n` kein Orthomorphismus-Muster wie oben, und in allen gefundenen Instanzen ist `χ(−1) = n/2`.

## 5. Perfekte Cliquen-Pflasterungen

Die Sterne haben schwere Flächen. Die zweite Bauart hat `u_F ≤ 2` und kommt trotzdem auf `vc = (r−1)·e`.

**Bedingung (M).** `(r−1) | (q−1)`, `Δ` die Untergruppe vom Index `r − 1`, und für alle `i < j` sind die `r − 1` Werte `det(u_k, u_i − u_j)`, `k ≠ j`, ungleich `0` und liegen in paarweise verschiedenen Klassen modulo `Δ`.

**Satz G.** Erfüllt `P` die Bedingung (M), so gilt für `C = {0} ∪ Δ·P` und `S = S(C)`:
- (i) `|C| = q + (q−1)/(r−1)`, und `S` ist eine Überdeckung mit `e = q^{r−3}·(q−1)/(r−1)`.
- (ii) Jede 2-Fläche trägt einen oder zwei Punkte von `S`.
- (iii) `G(S)` ist die disjunkte Vereinigung von `e` Cliquen `B(a)` und `q^{r−3}` isolierten Punkten. Also `vc(S) = (r−1)·e` exakt.
- (iv) `N_r = e`, `N_2 = C(r,2)·e`, sonst `N_k = 0` für `k ≥ 2`. Also `N_{≥2} = (1 + C(r,2))·e` und `σ_r ≤ (r−2)·N_2 = r(r−1)(r−2)·e/2`.

*Beweis.* Sei `d = u_i − u_j` und `λ(x) = det(x, d)`. Auf `Δu_k` nimmt `λ` die Werte `λ(u_k)·Δ` an. Für `k ≠ j` sind das nach (M) alle `r − 1` Klassen, jede einmal: Jeder Wert `≠ 0` wird auf `∪_{k≠j} Δu_k` genau einmal angenommen. Weiter ist `λ(u_j) = λ(u_i)`, also `λ(δu_j) = λ(δu_i)`. Die Geraden mit Richtung `d` tragen demnach: die durch `0` nur den Nullpunkt, die durch `δu_i` genau `{δu_i, δu_j}` (`δ ∈ Δ`), alle anderen genau einen Punkt. Das gibt (i) (die `Δu_k` sind disjunkt, weil `det(u_i, u_j) ≠ 0`), (ii), und: `Γ_C` besteht aus den `(q−1)/(r−1)` disjunkten Cliquen `δP` und dem isolierten Punkt `0`. `δP = 0 − (−δ)P` ist eine Homothetie; Lemma Q (c), (d) geben `vc(S) = (r−1)·e`. Jeder Punkt von `S` über `δu_i` hat nach Lemma Q (b) genau `r − 1` Konfliktpartner und liegt in einer Kugel `B(a) ⊆ S` über `δP`; also sind die Komponenten von `G(S)` genau diese `e` Kugeln und die `q^{r−3}` Punkte über `0`. Das ist (iii). (iv): Hat `a` mindestens zwei Nachbarn in `S`, so liegen sie in einer Clique `B(a_0)`. Ist `a ≠ a_0`, so ist `k(a) = 2` nach (P2), und `a` ist der zweite gemeinsame Nachbar eines Paars aus `B(a_0)`; verschiedene Paare geben verschiedene `a`. □

Aus (ii) folgt, dass keine zwei Sekanten von `P` parallel sind, also `C(r, 2) ≤ q + 1`.

**Instanzen.**

| `r` | `q` | `P` | Prüfung | `vc/e` | `N_{≥2}/e` | `σ_r/e` | `g_r` |
|---|---|---|---|---|---|---|---|
| 3 | 5 | `(1,0), (0,1), (4,4)` | volle Hülle, `α` exakt | 2 | 4 | 3 | 9 |
| 3 | 7 | `(1,0), (0,1), (6,6)` | volle Hülle, `α` exakt | 2 | 4 | 3 | 12 |
| 3 | 13 | `(1,0), (0,1), (2,5)` | volle Hülle, `α` exakt | 2 | 4 | 3 | 21 |
| 4 | 31 | `(1,0), (0,1), (2,19), (11,3)` | volle Hülle: `α = 341` exakt und `voll.c`; `e = 310`, `vc = 930` | 3 | 7 | 12 | 132 |
| 4 | 37 | `(1,0), (0,1), (2,28), (7,18)` | `voll.c`: 444 disjunkte `K_4` | 3 | 7 | ≤ 12 | 156 |
| 4 | 43 | `(1,0), (0,1), (2,7), (7,39)` | `voll.c`: 602 disjunkte `K_4` | 3 | 7 | ≤ 12 | 180 |
| 5 | 157 | `(1,0), (0,1), (2,135), (40,72), (61,121)` | `voll.c`: `\|L\| = 157⁴`, `e = 961 311` disjunkte `K_5`, `vc = 3 845 244` | 4 | 11 | ≤ 30 | 1200 |
| 5 | 9901 | Bahn von `diag(λ, λ²)`, `λ = 7611` | Ebene (`ebene_gross.py`) | 4 | 11 | ≤ 30 | – |
| 6 | 2281 | zwei Bahnen von `diag(λ, λ²)`, `λ³ = 1` | Ebene | 5 | 16 | ≤ 60 | – |
| 7 | 3 980 551 | Bahn von `diag(λ, λ³)`, `λ⁷ = 1` | Ebene | 6 | 22 | ≤ 105 | – |

`voll.c` benutzt Lemma Q nicht: Es zählt `u_F`, Konfliktgrade und `k(a)` direkt in `L` und stellt fest, dass der Konfliktgraph aus `N_r` disjunkten `K_r` besteht. „Ebene“ heißt: `|C|`, Geradenbelegungen `∈ {1, 2}` und Kantenzahl `C(r,2)(q−1)/(r−1)` in `F_q²` gezählt; die Werte in der Hülle folgen aus Satz G.

**Vollständige Suchen** (`perfekt.c`, `u_1 = (1,0)`, `u_2 = (0,1)`; `potenz.py` für Primzahlpotenzen):
- `r = 3`: keine Lösung für `q = 3`; Lösungen für `q = 5, 7, 9, 11, 13`.
- `r = 4`: keine Lösung für `q = 4, 7, 13, 16, 19, 25`. Anzahl normierter Lösungen: 12 (`q = 31`), 48 (37), 108 (43), 396 (61), 636 (67), 840 (73), 1452 (79), 3180 (97), 4356 (103). Lösungen auch für `q = 49, 64`.
- `r = 5`: keine Lösung für `q = 9, 25` und für alle Primzahlen `q ≡ 1 (mod 4)` unter 157 (`q = 149`: 4 195 685 073 Knoten). Erste Lösung `q = 157` nach 105 790 619 Knoten.
- `r = 6, 7`: nur in den symmetrischen Teilfamilien gesucht. `r = 6` (zwei Bahnen der Länge 3): kein Treffer für die 39 Primzahlen `q ≡ 1 (mod 15)` unter 2281. `r = 7` (eine Bahn): 117 199 Tests bis zum ersten Treffer. Die kleinsten `q` für `r = 6, 7` sind unbekannt.

**Satz G′.** Für jedes `r ≥ 3` gibt es eine Menge von Primzahlen `q ≡ 1 (mod r−1)` positiver Dichte, zu denen ein `P` mit (M) existiert.

*Beweisskizze.* Wähle `P ⊂ Z²` induktiv so, dass jeder der `C(r,2)(r−1)` Werte `det(u_k, u_i − u_j)` einen privaten Primteiler hat (genau einmal, in keinem anderen Wert). Beim Hinzufügen eines Punkts `u = (X, Y)` sind die neuen Werte affin-lineare Formen in `(X, Y)`. Hält man `P` in allgemeiner Lage (keine zwei Punkte kollinear mit `0`, keine parallelen Sekanten), so sind je zwei dieser Formen nicht proportional, und der chinesische Restsatz liefert `(X, Y)`. Dann sind die Werte modulo `n`-ter Potenzen in `Q(ζ_n)` unabhängig (`n = r−1`), und Kummer mit Chebotarev schreibt jedem Wert seine Klasse frei vor, wie im Beweis von Satz S′. Die Fallunterscheidung „nicht proportional“ ist nicht ausgeschrieben. □

**Plausibilitätsprobe** (`zyklisch.py fest`): Feste ganzzahlige Punkte erfüllen (M) für weitere Primzahlen. `P = (1,0), (0,1), (2,3)`: 2237 der 17 982 ungeraden Primzahlen bis 200 000. `P` des Modells `q = 31`: 34 der 108 339 Primzahlen `q ≡ 1 (mod 3)` bis 3·10⁶ (nach 31 zuerst 111 121). `P` des Modells `q = 157`: bis 3·10⁶ nur 157 selbst.

## 6. Was das für den Weg heißt

### 6.1 Was widerlegt ist

- **Punktweise Packungs-Stabilität.** Es gibt kein `C = o(r)` mit `vc(S) ≤ C·e(S)` für alle Überdeckungen linearer `r`-Hüllen mit `r ≤ q`. Satz H gibt `vc/e = r − 1 − 2/(r−3)` bei `r = √q + 2`.
- **Festes `r`.** Für gerades `r` ist `sup_q vc/e ≥ r` (Satz S′), für jedes `r` ist `sup_q vc/e ≥ r − 1` (Satz G′, Skizze). Für `r = 4` liegt der wahre Wert zwischen `31/7` (gefunden) und `6` (Lemma 5).
- **„Kein Wachstum mit `r`“** (Stand der vc-Suche und von Nachtrag 35: höchstens 29/11). Der Quotient wächst wie `r`. Die lokalen Suchen haben solche Mengen bei `r ≥ 5` nicht getroffen; sie sind dünn gesät (für `r = 5` erst ab `q = 29`).
- **Zu Nr. 157 (`e = 1`).** Die Modelle hier haben `e ≥ 2·q^{r−3}`. Über die Existenzfrage bei `e = 1` sagen sie nichts.
- **Schritt 2 und 3 aus Stufe 4 §7** (`vc ≤ 2e` für `r = 4`, dann Induktion über `r`) entfallen.

### 6.2 Was nicht widerlegt ist

- **Das Kriterium selbst.** Es verlangt die Schranke nur für *ein* `r = r(q)` und nur im Mittel über die Schnitte eines `T`. Kegelsterne mit `t = r` brauchen `m ≥ 2`, also `r ≤ (q+1)/2`, und in den Suchen sogar `q ≥ (r−2)²`; perfekte Pflasterungen brauchen `C(r,2) ≤ q + 1`. Sterne mit weniger Segmenten als Punkten (`t < r`) sind für großes `r` nicht durchsucht. Für `r` zwischen `√q + 2` und `q`, insbesondere für `r = q` (dort gäbe absolutes `C` sogar `s ≥ cb/q`), habe ich kein Gegenmodell und keinen Beweis.
- **Die gemittelte Fassung.** Ob Schnitte eines echten `T` Stern- oder Pflasterungsstruktur in Masse tragen können, ist nicht untersucht. Gemessen war `Σvc/Σe` = 2,00; 1,52; 1,76 (Stufe 4 §6.2).
- **`ρ_r = o(r³q)`.** Siehe 6.3.

### 6.3 Die Modelle kosten für `σ_r` nichts

| Modell | `vc/e` | `N_{≥2}/e` | `σ_r/e` | zum Vergleich `g_r` |
|---|---|---|---|---|
| Transversale + Zusatz (Stufe 4, Folgerung 5.1) | 1 | `≤ r(q+r−2)/2` | `≤ g_r` | `r(r−2)(q+r−2)/2` |
| Kegelstern, Satz H | `≈ r` | `≤ r(q+r−2)/2`, Gleichheit bei `q₀ = 2, 4, 8` | `≤ g_r`; gemessen `120` bei `g_r = 240` (`q = 16`) | |
| Stern allgemein (`r = 4`) | bis 4,43 | 18 bis 48, alle `≤ r(q+r−2)/2` | 25 bis 96, alle `< g_r` | 36 bis 124 |
| perfekte Pflasterung | `r − 1` | `1 + C(r,2)` | `≤ r(r−1)(r−2)/2` | |

Satz 5 schätzt `N_{≥2} ≤ vc·r(q+r−2)/2`. In den Modellen ist die rechte Seite zu groß: bei Kegelsternen um den Faktor `vc/e ≈ r`, bei Pflasterungen um etwa `q + r − 2`. Der Grund ist in beiden Fällen derselbe: `vc` zählt jede Clique mit ihrer vollen Größe minus eins, aber eine Clique erzeugt nur wenige Punkte `a` mit `k(a) ≥ 2`. Eine Kugel `B(a)` erzeugt `1 + C(r,2)`, eine Fläche mit `u` Punkten erzeugt `u(u−1)`.

### 6.4 Satz 6: beides in einer Schranke

**Satz 6.** Sei `S ⊆ L` beliebig und `𝓕` eine Familie von 2-Flächen. Sei `G ∖ E(𝓕)` der Konfliktgraph ohne die Kanten, die in Flächen aus `𝓕` liegen. Dann ist

`N_{≥2}(S) ≤ Σ_{F∈𝓕} u_F(u_F − 1) + r(q−1)·vc(G ∖ E(𝓕))`.

*Beweis.* Sei `k(a) ≥ 2`. Liegen zwei Nachbarn von `a` in einer Fläche `F ∈ 𝓕`, so ist `a` einer der zwei gemischten Punkte dieses Paars (P1); das sind höchstens `u_F(u_F−1)` Punkte je Fläche. Sonst ist `B(a) ∩ S` eine Clique in `G ∖ E(𝓕)` mit mindestens zwei Ecken, enthält also eine Ecke jeder Knotenüberdeckung `Z′` dieses Graphen; jede Ecke hat `r(q−1)` äußere Nachbarn. □

- `𝓕 = ∅`: Satz 5 mit `r(q−1)` statt `r(q+r−2)/2`.
- `𝓕 =` alle Flächen: die Paarschranke.
- `𝓕 = {u_F ≤ U}`: `N_{≥2} ≤ U·C(r,2)·e + r(q−1)·vc(G_{>U})`, weil `Σ_{u_F ≤ U} u_F(u_F−1) ≤ U·Σ_F(u_F − 1) = U·C(r,2)·e`. Mit `U = ⌈q/r⌉` ist der erste Summand `≤ (q+r)(r−1)·e/2`. Stabilität wird dann nur noch für den Graphen der Flächen mit mehr als `q/r` Punkten gebraucht. Das erledigt die perfekten Pflasterungen (`U = 2`).
- `𝓕 = {u_F > U}`: erledigt die Sterne (dort bleibt kein Konflikt übrig, und die Schranke ist die aus Satz S (iii)).

Was Satz 6 nicht kann: Mischungen, in denen schwere Flächen *und* ein leichter Rest mit großem `vc` nebeneinander stehen, und Mengen, in denen die schweren Flächen selbst teuer sind (`Σ_{F} u_F(u_F−1)` nahe `q·C(r,2)·e`).

**Prüfung.** `kugelstab.py` sichert Satz 6 für beide Schwellenfamilien und alle `U = 0, …, q` an 10 Zufallsüberdeckungen zu (`q = 4, 5`, `r = 4`, `vc` jeweils exakt).

### 6.5 Folgerung K: das Kriterium ohne `vc`

**Folgerung K.** Sei `T ⊆ L ⊆ [q]^{q+1}` eine Überdeckung mit `|T| = b + s`, `3 ≤ r ≤ q+1`, und gelte `Σ_G N_{≥2}(T ∩ G) ≤ ν·Σ_G e_G` über alle `r`-Flachs. Dann ist

`s ≥ (q−1)b / (1 + ν·q(q−1)/(r(r−1)))`.

*Beweis.* Wie Folgerung 5.2: `(q+1)·h_L·C(q−2, r−3) ≤ Σ_G σ_r(G) ≤ (r−2)·Σ_G N_{≥2}(G) ≤ (r−2)·ν·C(q+1, r)·s`, und `C(q+1, r)/C(q−2, r−3) = (q+1)q(q−1)/(r(r−1)(r−2))`. □

- `ν = c·r·q` gibt `s ≳ (r−1)b/(c·q²)`: Z-T, sobald `r → ∞`; bei `r = q` sogar `s ≳ b/(cq)`.
- Z-T folgt schon aus `ν = o(r²q)`.
- Die Paarschranke gibt `ν ≤ q·C(r,2)`, also nur `s ≳ 2b/q²`.

## 7. Bruchstelle, und was ich als Nächstes versuchen würde

**Stand.** Der Weg über `vc` ist in der punktweisen Form zu, bis `r = √q + 2`. Die Modelle zeigen zugleich, dass er nicht an Z-T scheitert, sondern an der Wahl der Größe: `N_{≥2}/e` bleibt in allen Modellen bei `r(q+r−2)/2`.

**Genaue Bruchstelle.** Es fehlt

> **Kugel-Stabilität.** Für Überdeckungen `S` im `r`-Flach (`r ≥ 4`) gilt `N_{≥2}(S) ≤ C·r·q·e(S)`, oder wenigstens `Σ_G N_{≥2}(G) = o(r²q)·Σ_G e_G` über die Schnitte eines `T`, für ein `r = r(q) → ∞`.

Bewiesen ist `N_{≥2} ≤ q·C(r,2)·e` (Paarschranke) und `N_{≥2} ≤ e·r(q+r−2)/2` auf der Transversalklasse, für Kegelsterne und für perfekte Pflasterungen. Die Paarschranke verliert an zwei Stellen: `u_F(u_F−1) ≤ q(u_F−1)` ist nur für volle Flächen scharf, und ein `a` mit `k(a) ≥ 3` wird mehrfach gezählt. Ein Gegenmodell müsste also fast alle Überschusspunkte in Flächen legen, die in vielen Typen zugleich fast voll sind, ohne dass sich die gemischten Punkte häufen. `S = L` zeigt, dass sich beides beißt: dort ist `N_{≥2} = q·e`.

**Was nicht geht.**
- `vc ≤ C·e` mit `C = o(r)`, punktweise (§3–§5).
- Stabilität nur auf dem „schweren“ Teil: Bei Sternen sind alle Konfliktpunkte schwer und `vc/e ≈ r`.
- Satz H auf `q = q₀^k`, `k ≥ 3`, übertragen (Segmente `E^*w`, das gäbe `r ≈ q/q₀`): Das verlangt eine Punktmenge in `AG(k, q₀)`, die jede Gerade in 0 oder 2 Punkten trifft und `1 + (q₀^k − 1)/(q₀ − 1)` Punkte hat. Das liegt über der Kappenschranke `q₀^{k−1} + 1`. Die Herleitung ist nicht ausgeschrieben.

**Nächste Schritte, in dieser Reihenfolge.**
1. `max N_{≥2}/e` im 4-Flach für `q = 4, 5, 7` als exaktes Programm (Variablen für `S` und für die `a`); die Frage ist, ob `r(q+r−2)/2 = 2(q+2)` das Maximum ist. Ein erster Versuch (CP-SAT, `q = 4`, `e = 1, 2`) fand genau `12e`, bewies aber kein Optimum und ist nicht protokolliert.
2. Kugel-Stabilität für `e` klein gegen `q`: Dann sind schwere Flächen selten, und Satz 6 mit `𝓕 = {u_F > U}` reduziert auf `vc` eines Graphen mit `u_F ≤ U`.
3. Prüfen, ob `r ≤ √q + 2` für Kegelsterne ein Satz ist, ob es Sterne mit `t ≈ r/2` Segmenten bei `r` nahe `q` gibt (Kegelstellung mit `r − 1` Achsenpunkten), und ob Quotienten nach `F_q³` Modelle mit `r` nahe `q` geben. Das entscheidet, ob punktweise Stabilität bei `r = q` noch eine Option ist.
4. Stern- und Pflasterungsanteile in Schnitten echter `T` messen (`q = 4, 5` aus Stufe 4): Verteilung von `u_F` und von `k(a)` statt `vc`.

## 8. Rechnungen

| Feld | Wert |
|---|---|
| Datum / Phase | 14.12.2026, Fernziel Z-T, Packungs-Stabilität |
| Lauf-ID | `PACKUNG` |
| Zielzelle | keine `CA(N; t, k, v)`; Strukturrechnung zu Überdeckungen linearer `r`-Hüllen, `3 ≤ r ≤ 18`, `q ≤ 3 980 551` |
| Modus / Algorithmus | Tiefensuche nach (M)-Mustern (`perfekt.c`, `cc -O2`, gcc 13.3; `potenz.py` für Primzahlpotenzen); symmetrische Teilfamilien (`zyklisch.py`); Tiefensuche und vollständige Aufzählung für Sterne (`stern.py`); direkte Zähler in der Hülle (`voll.c`, `huelle.py`); CP-SAT (OR-Tools 9.15.6755, Python 3.13) für `α` und `vc` |
| Parameter & Seed | CP-SAT: 4 Arbeiter, `random_seed = 1`, Zeitlimit 60–600 s je Aufruf (alle protokollierten Werte mit Status optimal). `lemma_q_test.py`: Seeds 1, 2, 4, 3. `kugelstab.py`: Seeds 1, 2. Suchen deterministisch; alle Befehle in `laeufe.txt`, `laeufe2.txt`, `laeufe3.txt` und in den Protokollen |
| Hardware | Cloud-Container, Intel Xeon 2,3 GHz, 4 Kerne, 15 GB |
| Laufzeit | `lauf.sh laeufe.txt`: 6 min 50 s Wandzeit (4 Läufe nebeneinander); `lauf.sh laeufe2.txt roh/lauf2_protokoll.txt`: 2 min 5 s; `laeufe3.txt`: 1 s. Längste Einzelläufe: `voll` für `q = 31, r = 7` 6 min 50 s; `voll` für `q = 157, r = 5` 2 min 52 s; `perfekt 149 5` 1 min 42 s |
| Durchsatz | `perfekt.c`: etwa 4·10⁷ Knoten/s (`q = 149`: 4,2·10⁹ Knoten in 102 s); `stern.py kegel`: etwa 2·10⁶ Knoten/s; keine `moves/sec` |
| Bestwert | kein `unc`; größtes `vc/e`: 16,87 (`q = 256`, `r = 18`); für `r = 4`: 4,43 (`q = 29`) |
| Belegart | Handbeweise (Vorschlag C; Satz G′ nur Skizze); Rechnungen: Messung. Alle Zusicherungen in `lemma_q_test.py`, `stern.py`, `hyperoval.py`, `huelle.py`, `kugelstab.py`, `zyklisch.py` bestanden |

**Dateien** (alle unter [`scripts/fernziel/packung/`](../../../scripts/fernziel/packung/)):

| Skript | Zweck | Rohausgabe in `roh/` |
|---|---|---|
| `koerper.py` | Tafelkörper `F_q` für Primzahlpotenzen | `koerper_selbsttest.txt` |
| `huelle.py` | Zähler in der vollen Hülle: Überdeckung, Konflikte, `N_k`, `σ_r` (zweifach), `α` exakt; Zusicherung von Lemma 5 und Satz 5 | – |
| `ebene.py` | Quotientenmodell: Richtungen, Blockade, Homothetien, Heben; Bedingung (M) | – |
| `lemma_q_test.py` | Lemma Q (a)–(e) an Zufallsmengen | `lemma_q.txt` |
| `stern.py` | Sternmodell: Suche (allgemein und Kegelstellung), `vc(Γ_C)`, `N_{≥2}` in der Ebene, volle Hülle | `stern_r4_huelle.txt`, `stern_r4_suche.txt`, `kegel_r4_r5.txt`, `kegel_r6.txt` bis `kegel_r10.txt`, `kegel_r9_mehr.txt` |
| `hyperoval.py` | Satz H aus der Definition, ohne die Beweisrechnung | `hyperoval_q0_2_4_8.txt`, `hyperoval_q0_16.txt`, `hyperoval_q0_4_huelle.txt` |
| `perfekt.c`, `potenz.py` | vollständige Suche nach (M)-Mustern | `perfekt_r3.txt`, `perfekt_r4.txt`, `perfekt_r5_klein.txt`, `perfekt_r5_q137.txt`, `perfekt_r5_q149.txt`, `perfekt_r5_q157.txt`, `potenz.txt` |
| `zyklisch.py` | (M) für große Primzahlen; Bahn- und Doppelbahnmuster; feste ganzzahlige Punkte | `zyklisch_bahn_r5.txt`, `zyklisch_bahn_r7.txt`, `zyklisch_doppel_r6_a.txt` bis `_d.txt`, `zyklisch_fest.txt` |
| `voll.c` | Ursprungsmodell in der vollen Hülle ohne Lemma Q (Primzahlen `q`) | `voll_r4.txt`, `voll_q157_r5.txt`, `stern_voll_q29_r5.txt`, `stern_voll_q31_r7.txt` |
| `modell.py` | perfekte Pflasterung in der vollen Hülle mit exaktem `α` | `modell_q31_r4.txt`, `modell_r3.txt` |
| `ebene_gross.py` | Ebenenprüfung perfekter Muster für große `q` | `ebene_gross.txt` |
| `kugelstab.py` | Satz 6 und Paarschranke an Zufallsüberdeckungen | `kugelstab_satz6.txt` |
| `zeuge.py` | Sternmodelle als Punktlisten im Zeugenformat der vc-Suche (`zeugen/`) | `zeugen_pruefung.txt` |
| `lauf.sh`, `laeufe.txt`, `laeufe2.txt`, `laeufe3.txt` | Treiber und Listen der protokollierten Läufe | `lauf_protokoll.txt`, `lauf2_protokoll.txt`, `lauf3_protokoll.txt` |

**Abweichungen und Grenzen.**
- Kein Beweis ist gegengelesen. Satz S′ stützt sich auf Kummer-Theorie und Chebotarev und ist über die Instanzen hinaus nicht nachgerechnet. Satz G′ ist eine Skizze.
- Unabhängig vom eigenen Code gegengeprüft (Prüfer der vc-Suche) sind nur die beiden Sterne mit `q = 7`. Alles andere ruht auf `huelle.py` (CP-SAT) und `voll.c`.
- `vc` in der vollen Hülle ist exakt gerechnet für die Sterne mit `r = 4`, für `(q, r) = (16, 6)` und für die perfekten Pflasterungen mit `r = 3, 4, 5`. Für alle anderen Instanzen ist `vc(Γ_C)` in der Ebene exakt und der Schluss auf die Hülle läuft über Lemma Q.
- Für `q = 256` (`r = 18`) ist nur die Ebene geprüft; `N_{≥2}` ist dort nicht gezählt.
- Die Kegelsuche ist nur für `t = r` vollständig. Allgemeines `P` ist nur für `r = 4` durchsucht. Ob es für `r = 4` Sterne mit `t = 6` gibt, ist offen. Sterne mit `t < r` sind für `r ≥ 5` nicht gesucht.
- Die erste Liste `laeufe.txt` lief vor der zweiten; `lauf.sh` bekam danach die beiden Aufrufparameter. `kugelstab.py` wurde während des ersten Laufs noch umgeschrieben, bevor sein Eintrag startete; die Rohausgabe stimmt mit der Endfassung überein (nachgeprüft).
- Die kleinsten `q` für perfekte Muster mit `r = 6, 7` sind unbekannt. Primzahlpotenzen sind für `r = 5` nur bis 25 durchsucht.
- Die Läufe liefen zu viert nebeneinander; die Zeiten sind Wandzeiten unter Last.
- Die Lieferung der vc-Suche (PR #409) und Nachtrag 35 kamen während der Bearbeitung auf `main`. Der Branch wurde vor dem Commit auf diesen Stand vorgezogen (fast-forward, keine eigenen Commits davor). Die Rechnungen hier sind unabhängig davon entstanden; der Bericht nimmt in den Kernbefunden, §4 und §6.1 darauf Bezug. Die Zeugen der vc-Suche wurden nicht nachgerechnet.
- `verifiers/` unverändert; kein Kandidat mit `unc = 0`, daher keine Dual-Verifikation.
