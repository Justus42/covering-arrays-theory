# Stufe 4 und höher: Z-T nicht erreicht – Kugelbild, Matching-Schranke über den Packungsabstand, Bruchstelle Stabilität

**Auftrag:** [`AUFTRAG_FABLE_CC_STUFE4.md`](../auftraege/AUFTRAG_FABLE_CC_STUFE4.md), bearbeitet in Claude Code am 14.12.2026, Branch `claude/stufe4`. Code und unveränderte Rohausgaben: [`scripts/fernziel/stufe4/`](../../../scripts/fernziel/stufe4/). Keine Bridge-Anfragen.

**Status:** Handbeweise in einem Durchgang plus Rechnungen (CP-SAT, lokale Suche, unabhängiger Zähler). Nicht gegengelesen. Z-T (`s = ω(b/q²)`) ist **nicht** bewiesen, auch nicht für `A_q`. Eine Schranke `ρ_r = o(r³q)` ist nicht bewiesen. Ein Gegenmodell (`ρ_r` von der Ordnung `r³q` in linearen Hüllen) gibt es ebenfalls nicht.

**Kernbefunde:**
- **Kugelbild.** „`(p, m)` ist bedient“ heißt: Auf der Achsengeraden durch `p` in Richtung `m` liegt ein Punkt `a ∉ L`, der mindestens zwei Nachbarn in `S` hat. Damit wird `σ_r` eine Aussage über Mehrfachüberdeckung durch Kugeln vom Radius 1, und Transversale sind genau die Abstand-3-Codes in `L`.
- **Satz 5.** Für **jede** lateinische Hülle und jedes `S` gilt `σ_r(S) ≤ vc(S)·r(r−2)(q+r−2)/2`. Dabei ist `vc(S) = |S| − α(S)` der Abstand von `S` zur größten Packung in `S` (höchstens ein Punkt je 2-Fläche). Es gilt `e ≤ vc(S) ≤ C(r,2)·e`.
- **Die Matching-Vermutung stimmt auf der Transversalklasse.** Enthält `S` eine Transversale, so ist `vc(S) = e`, also `σ_r/e ≤ r(r−2)(q+r−2)/2 = O(r²q)`. Für `r = q` ist das genau `q(q−1)(q−2)` und scharf. Für gerades `r = o(q)` trifft es die untere Schranke aus Satz 4 bis auf `1 + o(1)`.
- **Bruchstelle ist jetzt eine Stabilitätsfrage.** Z-T folgt, sobald `vc ≤ o(r)·e` im Mittel über die `r`-Flach-Schnitte eines `T` gilt, für ein `r = r(q) → ∞`. Trivial ist der Faktor `C(r,2)`. Ein Gegenmodell mit `ρ_r ≳ r³q` braucht umgekehrt `vc/e ≳ r`. In allen `r`-Flachs mit `4 ≤ r ≤ q`, für die `vc` gerechnet wurde, war `vc/e ≤ 2`.
- **Lemma K′.** Das volle Kreuz im 4-Flach einer abelschen Gruppenhülle kostet mindestens `(3/2)(q−1)`. Der Beweis ist kurz, aber nicht robust; §5 zeigt, woran er bei Teilkreuzen bricht.

| Aussage | Ergebnis | Belegart (Vorschlag) | Stelle |
|---|---|---|---|
| Z-T (`s = ω(b/q²)`), jede lateinische Hülle oder `A_q` | nicht erreicht, kein Gegenmodell | offen | §7 |
| `ρ_r(q) = o(r³q)` für ein `r(q) → ∞`, lineare Hüllen | nicht bewiesen; bewiesen nur auf der Transversalklasse (Zeile 5) | offen | §3, §7 |
| Kugelbild: `(p, m)` bedient ⇔ ein `a ≠ p` auf der Achsengeraden hat `k(a) ≥ 2`; Identitäten (I1)–(I4); `σ_r ≤ (r−2)·N_{≥2}` | bewiesen, nachgezählt | C + Messung | §1 |
| Satz 5: `N_{≥2}(S) ≤ vc(S)·r(q+r−2)/2` und `σ_r(S) ≤ vc(S)·r(r−2)(q+r−2)/2`, jede lateinische Hülle, `r ≥ 3`; `e ≤ vc(S) ≤ min{e + τ(S), C(r,2)·e}` | bewiesen, an allen gerechneten Mengen zugesichert | C + Messung | §2 |
| Folgerung 5.1: `S ⊇` Transversale ⇒ `σ_r(S) ≤ e·r(r−2)(q+r−2)/2`. Also `max{r(r−1)(r−2), ⌊r/2⌋(r−2)(q−1)} ≤ ρ_r^{trans} ≤ r(r−2)(q+r−2)/2` (lineare Hülle, `r ≤ q`); `ρ_q^{trans} = q(q−1)(q−2)`; `4(q−1) ≤ ρ₄^{trans} ≤ 4(q+2)` | bewiesen | C | §3 |
| Folgerung 5.2 (bedingt): gilt `Σ_G vc_G ≤ C·Σ_G e_G` über die `r`-Flachs, so ist `s ≥ (q−1)b/(1 + C·q(q−1)(q+r−2)/(2(r−1)))`; für `r = q`: `s ≥ (q−1)b/(1 + C·q(q−1))` | bewiesen | C | §3 |
| Kriterium: Z-T ⇐ `Σ_G vc_G = o(r)·Σ_G e_G` für ein `r(q) → ∞`, `r ≤ q`; oberste Stufe: Z-T ⇐ `vc(T) = o(q)·s` (Kugelpackung) | bewiesen (Umformulierung) | C | §3 |
| Fenster: `σ_r/e ≥ c·r³q` verlangt `2cq − 1 ≤ e ≤ q^{r−2}/(c·r²)` und `vc/e ≥ c·r` | bewiesen | C | §3 |
| Lemma 6 (schwere Flächen): `N_{≥2} ≤ (K−1)·C(r,2)·e + ((q−1)/2)·Σ_x ν_K(x)` | bewiesen, zugesichert | C + Messung | §4 |
| „`\|H_K\| ≤ e + M_K`“ (Punkte auf `K`-schweren Flächen gegen Überschuss) | **widerlegt** an Schnitten eines `T` für `q = 5` | Messung | §4 |
| Lemma K′: volles Kreuz im 4-Flach, abelsche Gruppenhülle: `e ≥ max{2(q−1) − z, (q−1) + z} ≥ (3/2)(q−1)`; Teil `e ≥ 2(q−1) − z` in jeder lateinischen Hülle | bewiesen | C | §5 |
| Kreuzkosten `q = 5`: Teilkreuz `(u, u)` kostet genau `2u−3`, Stern `3u−5`, eine Fläche `u−1`. `q = 7`: volles Kreuz mit `e = 9` unlösbar, mit `e = 10` in 300 s unentschieden, gefunden `e = 11 = 2q−3` | gerechnet (CP-SAT; `q = 5` optimal, `q = 7` nur Zulässigkeit bzw. Unlösbarkeit) | Messung | §5 |
| Stabilitätsprofil 4-Flach: alle Transversalen sind affin (8 bei `q = 4`, 30 bei `q = 5`); `τ ≥ 1 ⇒ e ≥ 4` (`q = 4`), `e ≥ 3` (`q = 5`); `τ/e` bis `4/3` (`q = 4`) | gerechnet (CP-SAT) | Messung | §6 |
| Lokale Suche `r = 4`, `q = 5, 7, 11`: bestes `σ/e` = 24,9; 30,7; 43,1. Alle unter `4(q+2)`, alle mit `vc/e ≤ 2` | heuristische Suche, kein Maximum | Messung | §6 |
| Schnitte echter `T` (`q = 4`: `s = 24`; `q = 5`: `s = 366`, heuristisch): `Σvc/Σe` = 2,00 (`q = 4`, `r = 4`); 1,52 und 1,76 (`q = 5`, `r = 4, 5`); `vc(T)/s` = 2,33 (`q = 4`) | gerechnet | Messung | §6 |
| „`vc(S) ≤ C·e(S)` mit absoluter Konstante für `r ≥ 4`“ (Packungs-Stabilität) | nicht bewiesen; für `r = 3` ist `C = 3` nötig | Vermutung | §7 |

## 0. Bezeichnungen

Wie in [`R3_TQ_SCHUBFACH2_FABLE.md`](R3_TQ_SCHUBFACH2_FABLE.md) §0. Zusätzlich:

- `L ⊆ [q]^r` ist eine lateinische Hülle (jede Achsengerade trifft `L` genau einmal), `|L| = q^{r−1}`, `r ≥ 3`. Eine 2-Fläche `F_{ij}(x)` besteht aus den `q` Punkten von `L`, die außerhalb von `i, j` mit `x` übereinstimmen. Jeder Punkt liegt auf `C(r,2)` 2-Flächen. Zwei verschiedene Punkte einer 2-Fläche vom Typ `{i, j}` unterscheiden sich in beiden Koordinaten `i` und `j`.
- `S ⊆ L` heißt **Überdeckung**, wenn `S` jede 2-Fläche trifft. `u_F = |S ∩ F|`. `e = |S| − q^{r−2}`. Für jeden Typ `{i, j}` gilt `Σ_{F vom Typ ij} (u_F − 1) = e`, also `Σ_F (u_F − 1) = C(r,2)·e`.
- **Packung:** `P ⊆ L` mit höchstens einem Punkt je 2-Fläche (Hamming-Abstand ≥ 3). **Transversale:** Überdeckung mit `e = 0`, gleichbedeutend eine Packung der Größe `q^{r−2}`.
- `α(S)` ist die Größe der größten Packung in `S`. **Packungsabstand** `vc(S) = |S| − α(S)`. Das ist die kleinste Knotenüberdeckung des Konfliktgraphen auf `S` (`x ∼ y`, wenn beide in einer gemeinsamen 2-Fläche liegen).
- `τ(S) = min |S₀∖S|` über alle Transversalen `S₀` von `L`. Hat `L` keine Transversale, so ist `τ = ∞`.
- `ρ_r^{trans}` ist das Supremum von `σ_r(S)/e` über alle Überdeckungen `S` mit `e ≥ 1`, die eine Transversale enthalten.
- Lineare Hülle: `L = {x ∈ F_q^r : Σ x_i = 0}`. Für `r ≤ q` hat sie Transversale (MDS-Codes `{Σ x_i = 0, Σ g_i x_i = 0}` mit paarweise verschiedenen `g_i`).

## 1. Das Kugelbild

Für `a ∈ [q]^r∖L` und eine Koordinate `i` sei `y_i(a)` der Punkt von `L` auf der Achsengeraden durch `a` in Richtung `i`. Setze `B(a) = {y_1(a), …, y_r(a)}`. Das sind `r` verschiedene Punkte, denn `y_i(a)` weicht genau in der Koordinate `i` von `a` ab. `B(a)` ist die Menge der Punkte von `L` im Hamming-Abstand 1 von `a`. Für `S ⊆ L` sei `k(a) = |B(a) ∩ S|`, `N_k` die Zahl der `a` mit `k(a) = k`, `N_{≥2} = Σ_{k≥2} N_k`.

**Lemma 3 (Nachbarschaft).**
(a) `y_i(a)` und `y_j(a)` liegen in einer gemeinsamen 2-Fläche vom Typ `{i, j}`.
(b) Zwei verschiedene Punkte `x, y` einer 2-Fläche haben genau zwei gemeinsame Nachbarn `a ∉ L`. Punkte ohne gemeinsame 2-Fläche haben keinen.
(c) Jeder Punkt von `L` hat `r(q−1)` Nachbarn, alle außerhalb von `L`.

*Beweis.* (a) Beide stimmen außerhalb von `i, j` mit `a` überein. (b) Liegen `x, y` in einer Fläche vom Typ `{i, j}`, so sind die gemeinsamen Nachbarn die beiden gemischten Punkte `(x_i, y_j, Rest)` und `(y_i, x_j, Rest)`. Sie liegen nicht in `L`, weil sie sich von `x` in genau einer Koordinate unterscheiden. Ein gemeinsamer Nachbar erzwingt Abstand ≤ 2, und Abstand 2 in `L` heißt gemeinsame 2-Fläche. (c) Die `q−1` weiteren Punkte jeder der `r` Achsengeraden durch `x`. □

**Lemma 4 (Kugelbild).** Sei `p ∈ L∖S` und `m ∈ [r]`. Dann ist `(p, m)` genau dann bedient, wenn es auf der Achsengeraden durch `p` in Richtung `m` einen Punkt `a ≠ p` mit `k(a) ≥ 2` gibt.

*Beweis.* Eine Kollision an `(p, m)` besteht aus `x ∈ S ∩ F_{mj}(p)`, `y ∈ S ∩ F_{mj′}(p)`, `j ≠ j′`, `x_m = y_m =: c`. Wegen `x ≠ p` ist `c ≠ p_m`. Sei `a` der Punkt, der aus `p` durch Ersetzen der `m`-ten Koordinate durch `c` entsteht. Dann ist `a ∉ L`, `y_m(a) = p`, `y_j(a) = x`, `y_{j′}(a) = y`. Also `k(a) ≥ 2`. Umgekehrt liefern zwei Nachbarn `y_j(a), y_{j′}(a) ∈ S` eines solchen `a` (beide `≠ p`, da `p ∉ S`) eine Kollision. □

**Identitäten.** Für jedes `S ⊆ L`:

- (I1) `Σ_a k(a) = r(q−1)·|S|` (Lemma 3c).
- (I2) `Σ_a C(k(a), 2) = 2·Σ_F C(u_F, 2)` (Lemma 3b).
- (I3) `σ_r(S) ≤ Σ_{a: k(a) ≥ 2} (r − k(a)) ≤ (r−2)·N_{≥2}`. Denn die Abbildung `(a, m) ↦ (y_m(a), m)` von den Paaren mit `k(a) ≥ 2`, `y_m(a) ∉ S` auf die bedienten Paare ist nach Lemma 4 surjektiv.
- (I4) Eine Überdeckung ist genau dann eine Transversale, wenn `k(a) ≤ 1` für alle `a` gilt (aus I2). Für eine Packung gilt immer `k(a) ≤ 1`.

Das gilt in jeder lateinischen Hülle. Auf der obersten Stufe `r = q+1` ist der Mittelwert von `k` gleich `(1 + 1/q)(1 + s/b)`; dort ist jedes `(p, m)` bedient (Nr. 120).

**Zwei einfache Folgen.** Für eine Überdeckung ist `u_F ≤ e + 1`. Aus (I2) und (I3) folgt `σ_r ≤ (r−2)(e+1)·C(r,2)·e`. Außerdem ist `σ_r ≤ r·|L∖S| ≤ r·q^{r−1}`. Ein `S` mit `σ_r/e ≥ c·r³q` braucht deshalb `2cq − 1 ≤ e ≤ q^{r−2}/(c·r²)`.

## 2. Satz 5: Schranke über den Packungsabstand

**Satz 5.** Sei `L ⊆ [q]^r` eine lateinische Hülle, `r ≥ 3`, `S ⊆ L` und `P ⊆ S` eine Packung. Setze `Z = S∖P`. Dann gilt

`N_{≥2}(S) ≤ |Z|·r(q+r−2)/2` und `σ_r(S) ≤ |Z|·r(r−2)(q+r−2)/2`.

Mit der größten Packung: `σ_r(S) ≤ vc(S)·g_r`, `g_r := r(r−2)(q+r−2)/2`.

*Beweis.* Sei `a` mit `k_S(a) ≥ 2`. Zwei Nachbarn von `a` liegen in einer gemeinsamen 2-Fläche (Lemma 3a), also hat `a` höchstens einen Nachbarn in `P`. Damit hat `a` mindestens einen Nachbarn in `Z`. Teile ein:

- `A₁`: genau ein Nachbar `z ∈ Z`. Dann hat `a` genau einen weiteren Nachbarn `w ∈ P`. `z` und `w` liegen in einer gemeinsamen 2-Fläche durch `z`. Durch `z` gehen `C(r,2)` 2-Flächen, jede enthält höchstens einen Punkt von `P`, und jedes Paar `{z, w}` hat genau zwei gemeinsame Nachbarn (Lemma 3b). Also `|A₁| ≤ |Z|·2·C(r,2) = |Z|·r(r−1)`.
- `A₂`: mindestens zwei Nachbarn in `Z`.

Zählt man die Paare (`z ∈ Z`, Nachbar `a`), so folgt mit Lemma 3c `|A₁| + 2|A₂| ≤ |Z|·r(q−1)`. Also

`N_{≥2} = |A₁| + |A₂| ≤ |A₁|/2 + |Z|·r(q−1)/2 ≤ |Z|·r(r−1)/2 + |Z|·r(q−1)/2 = |Z|·r(q+r−2)/2`.

Die zweite Ungleichung ist (I3). □

**Lemma 5 (Größe von `vc`).** Für jede Überdeckung `S` gilt `e ≤ vc(S) ≤ min{e + τ(S), C(r,2)·e}`.

*Beweis.* Eine Packung hat höchstens einen Punkt je Fläche eines festen Typs, also `α(S) ≤ q^{r−2}` und `vc ≥ e`. Für eine Transversale `S₀` ist `S ∩ S₀` eine Packung der Größe `q^{r−2} − |S₀∖S|`, also `vc ≤ e + τ`. Entfernt man aus jeder 2-Fläche alle Punkte von `S` bis auf einen, so bleibt eine Packung; das sind höchstens `Σ_F (u_F − 1) = C(r,2)·e` Punkte. □

**Bemerkungen.**
1. Mit `vc ≤ C(r,2)·e` gibt Satz 5 nur `σ_r/e ≤ r²(r−1)(r−2)(q+r−2)/4`. Das ist schlechter als die triviale Schranke `q·r(r−1)(r−2)/2`. Der Satz trägt genau dort, wo `vc/e` klein gegen `r` ist.
2. Für `r = 3` ist `vc = 3e` möglich: In den Schnitten des `T` für `q = 5` kommen 3-Flachs mit `(e, vc) = (1, 3)` vor (§6). Für `r ≥ 4` habe ich kein `S` mit `vc > 2e` gefunden.
3. Der Satz braucht keine Transversale in `L`. Auf der obersten Stufe `r = q+1` ist `α(T) ≤ q^q/(q+1)` (Kugelpackung: `k ≤ 1` und I1), also `vc(T) ≥ s + b/(q+1)`.
4. Geprüft: [`satz5_check.py`](../../../scripts/fernziel/stufe4/satz5_check.py) (Fassung mit Transversale, Modelle mit `R ≠ ∅` eingeschlossen; `σ` zusätzlich gegen den Zähler aus `schubfach2/flach.py` verglichen) und [`packung.py`](../../../scripts/fernziel/stufe4/packung.py) (Fassung mit `vc`, an allen Suchergebnissen und allen Schnitten). Das Verhältnis `σ/(vc·g_r)` erreicht 1 bei `(q, r) = (4, 4)` und `(5, 5)` (Transversale plus ein Punkt).

## 3. Folgerungen

### 3.1 Die Matching-Vermutung auf der Transversalklasse

**Folgerung 5.1.** Enthält die Überdeckung `S` eine Transversale `S₀`, so ist `vc(S) = e` und

`σ_r(S) ≤ e·r(r−2)(q+r−2)/2`.

Für lineare Hüllen und `r ≤ q` folgt mit Lemma P und Satz 4 (beide Konstruktionen sind MDS-Code plus Zusatz, liegen also in der Klasse):

`max{r(r−1)(r−2), ⌊r/2⌋(r−2)(q−1)} ≤ ρ_r^{trans} ≤ r(r−2)(q+r−2)/2`.

- `r = q`: beide Seiten sind `q(q−1)(q−2)`. Die Schranke ist dort scharf.
- `r` gerade, `r = o(q)`: untere Schranke `(r/2)(r−2)(q−1)`, obere `(r/2)(r−2)(q+r−2)`. Quotient `1 + o(1)`.
- `r = 4`: `4(q−1) ≤ ρ₄^{trans} ≤ 4(q+2)`.

Die Vermutung „`ρ_r = O(r²q)` in linearen Hüllen“ aus dem Schubfach-2-Bericht §6 ist damit auf der Klasse `S ⊇` Transversale bewiesen, in jeder lateinischen Hülle, mit `g_r ≤ r²q` für `r ≤ q` und `g_r = (1/2 + o(1))·r²q` für `r = o(q)`.

**Was das für `T` heißt.** Hätte jedes `q`-Flach-Schnittbild `T ∩ G` eine Transversale von `G` als Teilmenge, so gäbe Satz 3 mit `ρ = q(q−1)(q−2)` die Schranke `s ≥ (q−1)b/(1 + q(q−1)) ≈ b/q`. Das ist die Decke aus Lemma P, also das Beste, was Stufe `q` überhaupt liefern kann.

### 3.2 Bedingte Schranke

**Folgerung 5.2.** Sei `T ⊆ L ⊆ [q]^{q+1}` eine Überdeckung mit `|T| = b + s`, `3 ≤ r ≤ q+1`, und gelte über alle `r`-Flachs `G`

`Σ_G vc(T ∩ G) ≤ C·Σ_G e_G`.

Dann ist

`s ≥ (q−1)b / (1 + C·q(q−1)(q+r−2)/(2(r−1)))`.

*Beweis.* Wie Satz 3: Jedes `(p, m)` hat eine Kollision, deren Basis in `C(q−2, r−3)` der `r`-Typen liegt, also `(q+1)·h_L·C(q−2, r−3) ≤ Σ_G σ_r(G)`. Mit Satz 5 und `Σ_G e_G = C(q+1, r)·s` ist die rechte Seite `≤ g_r·C·C(q+1, r)·s`. Es ist `C(q+1, r)/C(q−2, r−3) = (q+1)q(q−1)/(r(r−1)(r−2))` und `g_r/(r(r−1)(r−2)) = (q+r−2)/(2(r−1))`. Mit `h_L = (q−1)b − s` folgt die Behauptung. □

Für `r = q` ist `(q+r−2)/(2(r−1)) = 1`, also `s ≥ (q−1)b/(1 + C·q(q−1)) ≈ b/(Cq)`.

**Kriterium.** Z-T folgt, sobald für ein `r = r(q) ≤ q` mit `r → ∞` gilt: `Σ_G vc_G = o(r)·Σ_G e_G`. Trivial ist `Σ vc_G ≤ C(r,2)·Σ e_G` (Lemma 5); es fehlt also der Faktor `r` und ein beliebig kleines bisschen mehr.

**Oberste Stufe, ohne Satz 5.** Aus `vc(T) ≥ s + b/(q+1)` (Bemerkung 3) folgt: Gilt `vc(T) ≤ C·s`, so ist `s ≥ b/((C−1)(q+1))`. Z-T folgt also schon aus `vc(T) = o(q)·s`, das heißt: `T` enthält eine Packung der Größe `b − o(q)·s`. Trivial ist `vc(T) ≤ C(q+1, 2)·s`; das gibt nur `s ≳ 2b/q³` und ist schwächer als Nr. 121.

### 3.3 Was ein Gegenmodell leisten müsste

Ein `S` mit `σ_r(S)/e ≥ c·r³q` in irgendeiner lateinischen Hülle (`r ≤ q`) erfüllt

- `vc(S)/e ≥ c·r³q/g_r ≥ c·r` (wegen `g_r ≤ r²q`),
- `2cq − 1 ≤ e ≤ q^{r−2}/(c·r²)` (§1).

Es muss also von jeder Packung weit entfernt sein, gemessen am eigenen Überschuss. Alle bekannten Extremalbeispiele (Lemma P, Satz 4) haben `vc = e`.

## 4. Schwere Flächen

Sei `K ≥ 2`. Eine 2-Fläche heißt `K`-schwer, wenn `u_F ≥ K`. Für `x ∈ S` sei `ν_K(x)` die Zahl der Koordinaten `i`, für die es ein `j` mit `K`-schwerem `F_{ij}(x)` gibt. `H_K` ist die Menge der Punkte von `S` auf `K`-schweren Flächen, `M_K` die Zahl der `K`-schweren Flächen.

**Lemma 6.** Für jede Überdeckung `S`:

`N_{≥2}(S) ≤ (K−1)·C(r,2)·e + ((q−1)/2)·Σ_{x ∈ S} ν_K(x)`, also `σ_r ≤ (r−2)·[…]`.

*Beweis.* Sei `k(a) ≥ 2`. Erster Fall: Zwei Nachbarn von `a` in `S` liegen auf einer nicht `K`-schweren Fläche `F`. Solche `a` gibt es höchstens `Σ_{u_F < K} 2·C(u_F, 2) ≤ (K−1)·Σ_F (u_F − 1) = (K−1)·C(r,2)·e`. Zweiter Fall: Je zwei Nachbarn von `a` in `S` liegen auf einer `K`-schweren Fläche. Dann zählt für jeden Nachbarn `x = y_i(a) ∈ S` die Koordinate `i` in `ν_K(x)`. Zu jedem Paar `(x, i)` gehören `q−1` Punkte `a`, und jedes `a` dieses Falls wird von mindestens zwei Paaren getroffen. □

Mit `K = 2` und `ν ≤ r` ist das wieder die triviale Größenordnung. Nützlich wäre das Lemma mit einer Schranke `Σ_x ν_K(x) ≲ r·e`. Der naheliegende Kandidat dafür ist falsch:

**Befund (widerlegt).** „`|H_K| ≤ e + M_K`“ gilt für jedes `S`, das eine Transversale enthält (jede Fläche trägt einen Punkt der Transversale, alle übrigen Punkte von `H_K` zählen zu `e`). Es gilt auch in allen 4-Flach-Schnitten des `T` für `q = 4`. In den Schnitten des `T` für `q = 5` ist es verletzt: 223 Paare (4-Flach, `K`), größter Abstand `|H_4| − M_4 − e = 10` bei `e = 15`, `|H_4| = 37`, `M_4 = 12`; 21 Paare bei `r = 5`, größter Abstand 26 bei `e = 74`, `|H_4| = 163`, `M_4 = 63`. Rohdaten: [`roh/schwer_schnitte_q5.txt`](../../../scripts/fernziel/stufe4/roh/schwer_schnitte_q5.txt). Allgemein gilt nur `|H_𝓕| − |𝓕| ≤ vc(S)` für jede Familie `𝓕` von 2-Flächen; die Verletzung ist also dasselbe wie `vc > e`.

Gemessen `max Σ_x ν_K(x)/e` in diesen Schnitten (`q = 5`): `r = 4`: 16,0 (`K = 2`), 9,1 (`K = 3`), 6,3 (`K = 4`); `r = 5`: 20,8; 11,2; 6,7.

## 5. Lemma K′: das volle Kreuz

**Lemma K′.** Sei `L` die Summenhülle einer abelschen Gruppe der Ordnung `q` in `r ≥ 4` Koordinaten und `S` eine Überdeckung mit `S ⊇ F_{12}(0) ∪ F_{13}(0)`. Sei `z = |S ∩ F_{14}(0)| − 1`. Dann gilt

`e ≥ max{2(q−1) − z, (q−1) + z} ≥ (3/2)(q−1)`.

Die Schranke `e ≥ 2(q−1) − z` gilt in jeder lateinischen Hülle.

*Beweis.* Schreibe `ℓ₂ = F_{12}(0)`, `ℓ₃ = F_{13}(0)`.

(a) Richtung `{1, 4}`. Sei `G′` das 3-Flach vom Typ `{1, 2, 4}` durch `0`. Es enthält `ℓ₂`. Die `q` Flächen vom Typ `{1, 2}` in `G′` sind disjunkt, eine davon ist `ℓ₂`, die anderen `q−1` brauchen je einen Punkt. Also `|S ∩ G′| ≥ 2q − 1`. `G′` zerfällt in die `q` Flächen vom Typ `{1, 4}` durch die Punkte von `ℓ₂`; ihre Überschüsse summieren sich zu `|S ∩ G′| − q ≥ q − 1`. Dasselbe gilt für das 3-Flach `G″` vom Typ `{1, 3, 4}` und `ℓ₃`. Die beiden Familien von `{1, 4}`-Flächen haben nur `F_{14}(0)` gemeinsam, und diese trägt den Überschuss `z`. Summe über den Typ `{1, 4}`: `e ≥ (q−1−z) + (q−1−z) + z = 2(q−1) − z`.

(b) Richtung `{2, 3}`. Für jedes `t ≠ 0` liegen der Punkt von `ℓ₂` mit erster Koordinate `t` und der Punkt von `ℓ₃` mit erster Koordinate `t` in derselben `{2, 3}`-Fläche. Das sind `q−1` Flächen mit Überschuss ≥ 1. In einer abelschen Gruppenhülle ist `P = {(a, b, −b, −a, 0, …)}` zugleich Vereinigung von `q` Flächen vom Typ `{1, 4}` und von `q` Flächen vom Typ `{2, 3}`. Die `{1, 4}`-Fläche mit `b = 0` ist `F_{14}(0)` und trägt `z + 1` Punkte, die anderen `q−1` tragen je mindestens einen. Also `|S ∩ P| ≥ q + z`, und die `{2, 3}`-Flächen in `P` haben zusammen Überschuss ≥ `z`. Sie erfüllen `x_4 = −x_1`, die `q−1` Flächen von vorher `x_4 = 0`, `x_1 = t ≠ 0`; die Familien sind disjunkt. Summe über den Typ `{2, 3}`: `e ≥ (q−1) + z`.

Das Maximum der beiden Schranken ist mindestens ihr Mittel `(3/2)(q−1)`. □

**Einordnung.** Lemma K (Schubfach 2) schloss nur `e = q−1` aus. Die Starrheits-Skizze hatte `(3/2)(q−1)` ohne Beweis. Gerechnet ist `2q−3` (`q = 4, 5` optimal). Für `q = 7` gibt Lemma K′ `e ≥ 9`. CP-SAT meldet `e = 9` als unlösbar; weil man zu einer Überdeckung Punkte hinzufügen darf, ist dann auch jedes kleinere `e` unlösbar, also `e ≥ 10`. `e = 10` blieb in 300 s unentschieden; gefunden ist `e = 11 = 2q−3`.

**Warum der Beweis nicht robust ist.** Teil (a) verwendet, dass *jeder* zusätzliche Punkt von `G′` auf einer `{1, 4}`-Fläche durch einen Kreuzpunkt liegt. Fehlt in `ℓ₂` ein Punkt `p`, so hat die `{1, 4}`-Fläche durch `p` in `G′` keinen Sockel mehr, und ein Zusatzpunkt dort kostet in Richtung `{1, 4}` nichts. Der erzwungene Überschuss kann dann in die Richtung `{2, 4}` ausweichen, in der die Zusatzpunkte von `G′` keine gemeinsame Fläche mit dem Kreuz haben müssen. Teil (b) verliert für jedes fehlende `t` eine Doppelfläche. Für ein Teilkreuz mit je `u` Punkten bleibt aus diesem Beweis deshalb nichts von der Ordnung `u`.

**Was die Transversalklasse dazu sagt.** Enthält `S` eine Transversale, so gilt für jede Familie `𝓕` von 2-Flächen `e ≥ |H_𝓕| − |𝓕|` (§4). Für ein Teilkreuz `(u, u′)` ist das `u + u′ − 3`, für einen Stern aus drei Flächen `3u − 5`. Das sind genau die gerechneten Minima:

| `q = 5`, 4-Flach, Vorgabe | `u = 2` | `u = 3` | `u = 4` | `u = 5` |
|---|---|---|---|---|
| eine Fläche `F_{12}(0) ≥ u` | 1 | 2 | 3 | 4 |
| Kreuz `F_{12}(0), F_{13}(0) ≥ u` | 1 | 3 | 5 | 7 |
| Paar `F_{12}(0), F_{34}(0) ≥ u` | 1 | 3 | 5 | 7 |
| Stern `F_{12}(0), F_{13}(0), F_{14}(0) ≥ u` | 1 | 4 | 7 | 10 |

Alle 16 Werte sind von CP-SAT als optimal gemeldet ([`roh/kosten_q5.txt`](../../../scripts/fernziel/stufe4/roh/kosten_q5.txt)). Für `q = 7` sind die gefundenen Werte dieselben Formeln (Kreuz `u = 3, …, 7`: 3, 5, 7, 9, 11; Paar `u = 4, 7`: 5, 11), dort aber nur als zulässige Lösungen mit schwächeren unteren Löserschranken (0, 0, 2, 6, 7 bzw. 4, 7). Bei `q = 5` kostet ein Cluster also nicht weniger als in der Transversalklasse. Ein robustes Lemma K wäre eine Folge von `vc ≤ C·e`: dann `e ≥ (|H_𝓕| − |𝓕|)/C`.

## 6. Messungen

Alle Zahlen stammen aus den Rohdateien in [`scripts/fernziel/stufe4/roh/`](../../../scripts/fernziel/stufe4/roh/). `σ` und `e` sind mit dem unabhängigen Zähler [`kugel.py`](../../../scripts/fernziel/stufe4/kugel.py) nachgezählt.

### 6.1 Lokale Suche nach großem `σ_r/e`

Simuliertes Abkühlen über Überdeckungen fester Größe im `r`-Flach der linearen Hülle ([`suche.c`](../../../scripts/fernziel/stufe4/suche.c)), je 30 Mio. Schritte, Start „mds“ (Transversale plus zufällige Punkte) oder „voll“ (ausgedünntes `L`). Das sind gefundene Werte, keine Maxima.

| `q` | `r` | `e` | Start | `σ` | `σ/e` | `τ` | `vc` | `vc/e` |
|---|---|---|---|---|---|---|---|---|
| 5 | 4 | 6 | mds | 148 | 24,67 | 1 | 7 | 1,17 |
| 5 | 4 | 9 | mds | 224 | 24,89 | 6 | 15 | 1,67 |
| 5 | 4 | 9 | voll | 220 | 24,44 | 1 | 10 | 1,11 |
| 5 | 4 | 12 | mds | 290 | 24,17 | 12 | 22 | 1,83 |
| 7 | 4 | 12 | mds | 340 | 28,33 | 4 | 16 | 1,33 |
| 7 | 4 | 24 | mds | 710 | 29,58 | 27 | 48 | 2,00 |
| 7 | 4 | 24 | voll | 702 | 29,25 | 30 | 47 | 1,96 |
| 7 | 4 | 30 | mds | 881 | 29,37 | 30 | 57 | 1,90 |
| 7 | 4 | 30 | voll | 920 | 30,67 | 30 | 56 | 1,87 |
| 7 | 4 | 36 | mds | 1032 | 28,67 | 31 | 61 | 1,69 |
| 7 | 4 | 42 | mds | 1008 | 24,00 | 29 | 67 | 1,60 |
| 11 | 4 | 60 | mds | 2146 | 35,77 | ≤ 91 (≥ 46) | 116 | 1,93 |
| 11 | 4 | 90 | mds | 3722 | 41,36 | ≤ 94 (≥ 72) | 164 | 1,82 |
| 11 | 4 | 90 | voll | 3879 | 43,10 | ≤ 94 (≥ 63) | 158 | 1,76 |
| 11 | 4 | 110 | mds | 4400 | 40,00 | ≤ 92 (≥ 52) | 171 | 1,56 |
| 7 | 5 | 21 | mds | 1292 | 61,52 | 0 | 21 | 1,00 |
| 7 | 5 | 42 | mds | 2595 | 61,79 | 0 | 42 | 1,00 |
| 7 | 5 | 84 | mds | 4979 | 59,27 | 0 | 84 | 1,00 |

Vergleichswerte für `r = 4`: `4(q−1)` = 16, 24, 40; `4(q+2)` = 28, 36, 52; trivial `12q` = 60, 84, 132. Für `r = 5`, `q = 7`: Lemma P 60, Satz 4 36, `g_5 = 75`, trivial 210.

Lesart:
- Kein gefundenes `S` übertrifft `g_4 = 4(q+2)`, auch die nicht, die weit von jeder Transversale liegen (`τ ≈ e`). Die Suche findet für `r = 4` Mengen mit `σ/e` zwischen `4(q−1)` und `4(q+2)`, für `q = 11` knapp unter `4q`.
- `vc/e ≤ 2` in allen 18 Läufen, mit Gleichheit bei `q = 7`, `e = 24`. `α` ist überall als optimal gemeldet.
- Die Suche hat nichts gefunden, was auf `ρ₄` von der Ordnung `12q` oder auf wachsendes `vc/e` deutet. Das ist ein Suchbefund, kein Beweis.

### 6.2 Schnitte echter `T`

`T` in der vollen linearen Hülle, alle `r`-Flach-Schnitte ([`t_schnitte.py`](../../../scripts/fernziel/stufe4/t_schnitte.py), [`packung.py`](../../../scripts/fernziel/stufe4/packung.py)). `q = 4`: `s = 24` (lokale Suche und CP-SAT finden beide 24; CP-SAT meldet nur „zulässig“). `q = 5`: `s = 366` aus lokaler Suche, also nur eine obere Schranke für das Minimum (`s·q/b = 2,93`).

| `T` | `r` | Flachs | `Σe` | `Σσ` | `Στ` | `Σvc` | `Σvc/Σe` | `max vc_G/e_G` | `Σσ/Σe` | `g_r` |
|---|---|---|---|---|---|---|---|---|---|---|
| `q = 4`, `s = 24` (Suche) | 3 | 160 | 240 | – | – | 348 | 1,45 | 1,50 | – | – |
| | 4 | 20 | 120 | 2304 | 120 | 240 | 2,00 | 2,00 | 19,2 | 24 |
| | 5 (oben) | 1 | 24 | 840 | ∞ | 56 | 2,33 | – | 35,0 | 52,5 |
| `q = 4`, `s = 24` (CP-SAT) | 4 | 20 | 120 | 2376 | 144 | – | – | – | 19,8 | 24 |
| `q = 5`, `s = 366` (Suche) | 3 | 2500 | 7320 | – | – | 9262 | 1,27 | 3,00 | – | – |
| | 4 | 375 | 5490 | 83414 | 2883 | 8342 | 1,52 | 2,00 | 15,2 | 28 |
| | 5 | 30 | 2196 | 55244 | 1677 | 3863 | 1,76 | 2,00 | 25,2 | 60 |
| | 6 (oben) | 1 | 366 | 12804 | ∞ | 705 … 757 | 1,93 … 2,07 | – | 35,0 | 108 |

- In den 4-Flachs des `T` für `q = 4` ist `(e_G, vc_G)` nur `(0, 0)` (2-mal), `(6, 12)` (12-mal), `(8, 16)` (6-mal). Das zweite `T` (CP-SAT) hat 12 Flachs mit `(e_G, τ_G) = (6, 8)`: `τ > e` kommt in echten `T` vor.
- Für `q = 5` haben 92 der 371 4-Flachs mit `e ≥ 1` und 4 der 30 5-Flachs `τ = 0`, enthalten also eine Transversale (bei `e` bis 15 bzw. 26). In den übrigen 4-Flachs ist `vc/e` zwischen 1,1 und 2.
- Für `4 ≤ r ≤ q` ist `vc_G ≤ 2·e_G` in allen 425 Schnitten, mit Gleichheit in mehreren. Für `r = 3` kommt `(e, vc) = (1, 3)` vor.
- Setzt man die gemessenen Quotienten als `C` in Folgerung 5.2 bei `r = q` ein, so käme `s ≥ 7,7` (`q = 4`, `C = 2`) und `s ≥ 69` (`q = 5`, `C = 1,76`) heraus. Satz 2 gibt 12 und 81. Die Schranke über Satz 5 ist an diesen `T` um den Faktor `Σσ/(g_r·Σvc) ≈ 0,4` bzw. `0,24` lose; der Gewinn wäre asymptotisch, nicht bei `q ≤ 5`.
- Gierig ausgedünnte `T` (`s = 55, 52` bei `q = 4`; `s = 694` bei `q = 5`) haben `τ/e ≈ 0,3` bis `0,4`.

### 6.3 Stabilitätsprofil im 4-Flach

[`stabil.py`](../../../scripts/fernziel/stufe4/stabil.py) zählt alle Transversalen des 4-Flachs auf und minimiert `e` unter `τ(S) ≥ t`.

- `q = 4`: 8 Transversale, `q = 5`: 30. Alle sind Nebenklassen von Untergruppen, also affine MDS-Codes.
- `q = 4`: `τ ≥ 1 ⇒ e ≥ 4` (optimal). Für `t = 3, …, 8` ist `e = 6` gefunden (untere Schranke 5), für `t = 9, 10` `e = 8`. `τ ≥ 11` ist unlösbar. Größtes gefundenes `τ/e` ist `8/6`.
- `q = 5`: `τ ≥ 1 ⇒ e ≥ 3` (Löserschranke), gefunden `e = 5`. Die weiteren Zeilen sind nur zulässige Lösungen (45 s je Zeile, untere Schranken 1 bis 3). Gefunden: `(τ, e)` = `(5, 6)`, `(10, 8)`, `(12, 8)`, `(13, 9)`, `(15, 12)`, `(16, 15)`. Für `t = 17, …, 20` fand der Löser in 45 s weder eine Lösung noch einen Unlösbarkeitsbeweis; `τ ≥ 21` ist unlösbar.
- Im 4-Flach erzwingt kleiner Überschuss also eine Transversale als Teilmenge (`e ≤ 3` bei `q = 4`, `e ≤ 2` bei `q = 5`). Danach wächst `τ` schnell bis etwa `1,5·e`.

## 7. Bruchstelle, und was ich als Nächstes versuchen würde

**Stand.** Die Schubfach-Hierarchie verlangt `ρ_r = o(r³q)`. Satz 5 zerlegt das in zwei Faktoren: `σ_r ≤ vc·g_r` mit `g_r ≈ r²q/2` ist bewiesen und auf der Transversalklasse scharf. Offen ist allein `vc` gegen `e`.

**Genaue Bruchstelle.** Es fehlt eine Aussage der Form

> **Packungs-Stabilität.** Für Überdeckungen `S` im `r`-Flach (`r ≥ 4`) gilt `vc(S) ≤ C·e(S)`, oder wenigstens `Σ_G vc_G ≤ o(r)·Σ_G e_G` über die Schnitte eines `T`.

Bewiesen ist nur `C = C(r,2)`: Der Überschuss `e` wird je Flächentyp gezählt, und die `C(r,2)` Typen können ihre Doppelpunkte an verschiedenen Stellen haben. Für `r = 3` ist das scharf (`vc = 3e` kommt vor). Für `r ≥ 4` zeigen alle Rechnungen `vc ≤ 2e`. Ich habe dafür keinen Beweis und auch keinen Ansatz, der über zwei Typen hinauskommt. Schon der Fall `e = 1`, `r = 4` ist nicht geklärt: Die sechs Doppelflächen sind dann die Flächen `F_{ij}(c)` zu einem gemeinsamen Zentrum `c ∈ [q]^4` (Abzählen der Schichten `x_k = w` auf drei Arten), aber ob `S` eine Transversale enthalten muss, entscheidet das nicht. Für `q = 4, 5` muss es (§6.3); für `q = 5, 7` blieb die direkte CP-SAT-Frage nach einem `S` mit `e = 1` und `B(c) ⊆ S` in 120 s unentschieden (nicht protokolliert).

**Was nicht geht.**
- Lemma 6 mit „`|H_K| ≤ e + M_K`“: an echten Schnitten widerlegt (§4).
- Lemma K′ auf Teilkreuze übertragen: Der Beweis lebt vom vollen Sockel (§5).
- Satz 5 auf der obersten Stufe direkt: Dort ist `vc(T) ≥ s + b/(q+1)` erzwungen, und `σ ≤ vc·g_{q+1}` ist dann ohne Inhalt.

**Nächste Schritte, in dieser Reihenfolge.**
1. `e = 1` und `e = 2` im 4-Flach der linearen Hülle für allgemeines `q`: Enthält `S` eine Transversale? Das ist eine Frage über fast-orthogonale Paare lateinischer Quadrate mit Summenbedingung und sollte entscheidbar sein. Ein Gegenbeispiel mit `vc = 3` bei `e = 1` wäre der erste Baustein eines Gegenmodells.
2. `vc ≤ 2e` für `r = 4`: Die drei Paarungen `{12|34}`, `{13|24}`, `{14|23}` machen `S` dreimal zu einer Kantenüberdeckung eines bipartiten Graphen auf `q² + q²` Ecken. Jede einzelne gibt ein Matching der Größe `q² − e` in `S`. Gesucht ist ein Argument, das die drei Matchings zusammenführt.
3. Wenn 2. gelingt: Induktion über `r` für `vc ≤ C·e` mit `C` unabhängig von `r`. Mit Folgerung 5.2 bei `r = q` gäbe das `s ≥ b/(Cq)`, also Z-T und mehr.
4. Wenn 1. ein Gegenbeispiel gibt: prüfen, ob sich solche Stellen so häufen lassen, dass `vc/e ≳ r` wird, und ob dabei `σ/vc` bei `g_r` bleibt. Die Messungen zeigen eher das Gegenteil: Mengen mit `vc ≈ 2e` haben `σ/vc ≈ g_r/2` oder weniger.

## 8. Rechnungen

| Feld | Wert |
|---|---|
| Datum / Phase | 14.12.2026, Fernziel Z-T, Stufe 4 |
| Lauf-ID | `STUFE4` |
| Zielzelle | keine `CA(N; t, k, v)`; Strukturrechnung zu `T`-Überdeckungen lateinischer Hüllen, `q ≤ 11` |
| Modus / Algorithmus | CP-SAT (OR-Tools 9.15.6755, Python 3.13) für `τ`, `α`, Kostenminima, Stabilitätsprofil; simuliertes Abkühlen in C (`suche.c`, `cc -O2`, gcc 13.3) für `σ/e` und für `T`; unabhängiger Zähler `kugel.py` |
| Parameter & Seed | CP-SAT: 4 Arbeiter, `random_seed = 1`, Zeitlimits je Aufruf in den Kopfzeilen der Rohdateien (30–300 s). Suche: je 30 Mio. Schritte, Seed 1, Temperatur 3 → 0,3, feste Größe. `T` für `q = 4`: `suche 4 5 1000 30000000 1 1500 60 voll`; `q = 5`: `suche 5 6 1000 150000000 13 250 15 voll`. `satz5_check.py` Seed 1 |
| Hardware | Cloud-Container, Intel Xeon 2,1 GHz, 4 Kerne, 15 GB |
| Laufzeit | `lauf.sh` etwa 12 Minuten bis zum Abbruch, `lauf_rest.sh` etwa 35 Minuten Wandzeit; die übrigen Einzelläufe sind nicht einzeln gestoppt (Zeitlimits je Aufruf in den Kopfzeilen) |
| Durchsatz | Suche: etwa 4 Mio. Schritte/s je Prozess (`q = 5` und `q = 11`, `r = 4`, einzeln gemessen: 30 Mio. Schritte in 7,2 s bzw. 7,6 s); CP-SAT: keine `moves/sec` |
| Bestwert | kein `unc`; siehe Tabellen in §5 und §6 |
| Belegart | Handbeweise (Vorschlag C); Rechnungen: Messung. Zusicherungen in `satz5_check.py`, `tau.py`, `t_schnitte.py`, `schwer.py`, `packung.py`, `stabil.py` alle bestanden |

**Dateien** (alle unter [`scripts/fernziel/stufe4/`](../../../scripts/fernziel/stufe4/)):

| Skript | Zweck | Rohausgabe in `roh/` |
|---|---|---|
| `kugel.py` | Hülle, Kugelbild, Zähler für `e`, `σ`, `N_k` | – |
| `satz5_check.py` | (I1)–(I4), Satz 5 mit Transversale, Vergleich mit `schubfach2/flach.py` | `satz5_check.txt` |
| `suche.c` | lokale Suche nach großem `σ/e`; mit `r = q+1` auch nach kleinem `T` | `suche_q*_r*_e*_*.txt`, `suche_T_q4.txt`, `suche_T_q5.txt` |
| `tau.py` | `τ(S)` exakt, Nachzählung der Suchergebnisse | `tau_suche.txt` |
| `packung.py` | `α`, `vc`, Satz 5 an Suchergebnissen und Schnitten | `packung_suche.txt`, `packung_schnitte_q4.txt`, `packung_schnitte_q5.txt` |
| `t_schnitte.py` | Schnitte echter `T`: `e_G`, `σ_G`, `τ_G` | `t_schnitte_q4.txt`, `t_schnitte_q5.txt` |
| `schwer.py` | Lemma 6, Test von „`\|H_K\| ≤ e + M_K`“ | `schwer_schnitte_q4.txt`, `schwer_schnitte_q5.txt` |
| `kreuz_kosten.py` | Kosten von Fläche, Kreuz, Paar, Stern; volles Kreuz mit festem `e` | `kosten_q5.txt`, `kosten_q7_kreuz.txt`, `kosten_q7_paar.txt`, `kreuz_fest_q7_e9.txt`, `kreuz_fest_q7_e10.txt` |
| `stabil.py` | alle Transversalen, `min e` unter `τ ≥ t` | `stabil_q4_r4.txt`, `stabil_q5_r4.txt` |
| `lauf.sh`, `lauf_rest.sh` | Treiber der protokollierten Läufe | `lauf_protokoll.txt`, `lauf_rest_protokoll.txt` |

**Abweichungen und Grenzen.**
- `lauf.sh` wurde nach den Kosten für `q = 5` durch einen Neustart des Containers abgebrochen. `roh/lauf_protokoll.txt` endet deshalb ohne die Zeile `ENDE`. Die fehlenden Schritte (`q = 7`) stehen in `lauf_rest.sh` und wurden damit neu gerechnet; dabei liefen zwei Ketten nebeneinander auf 4 Kernen, was die Zeitlimit-Ergebnisse schwächt.
- `stabil.py 5 4 45` liefert für `t = 17, …, 20` nur „UNKNOWN“; das Profil für `q = 5` ist dort offen.
- Alle Werte mit Status „zulässig“ (FEASIBLE) sind nur obere Schranken für das jeweilige Minimum. Das betrifft die Kosten für `q = 7`, das Stabilitätsprofil außer den genannten Zeilen, `τ` für `q = 11` und `α(T)` für `q = 5`.
- Das `T` für `q = 5` ist heuristisch (`s = 366`); das Minimum ist unbekannt.
- Die lokale Suche gibt keine oberen Schranken für `ρ_r`.
- `verifiers/` unverändert; kein Kandidat mit `unc = 0`, daher keine Dual-Verifikation.
