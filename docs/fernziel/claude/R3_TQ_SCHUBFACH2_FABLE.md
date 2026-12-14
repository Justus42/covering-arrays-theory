# Schubfach zweiter Ordnung: Z-T nicht erreicht – Kopplung im 3-Flach, Konstante 3, Grenze jeder festen Stufe

**Auftrag:** [`AUFTRAG_FABLE_CC_SCHUBFACH2.md`](../AUFTRAG_FABLE_CC_SCHUBFACH2.md), bearbeitet in Claude Code am 14.12.2026, Branch `claude/schubfach2`. Code und unveränderte Rohausgaben: [`scripts/fernziel/schubfach2/`](../../../scripts/fernziel/schubfach2/).

**Status:** Handbeweise in einem Durchgang plus kleine exakte Rechnungen (CP-SAT). Nicht gegengelesen. Z-T (`s = ω(b/q²)`) ist **nicht** bewiesen, auch nicht für `A_q`. Es gibt auch kein Gegenmodell zu Z-T selbst.

**Kernbefunde:**
- **Die gesuchte Kopplung sitzt im 3-Flach.** Eine Kollision mit Spitze `m` und Basis `{j, j′}` liegt ganz im 3-Flach `G` vom Typ `{m, j, j′}`. `L ∩ G` ist ein lateinisches Quadrat, `T ∩ G` überdeckt Zeilen, Spalten und Symbole. Die drei Dreiecke auf demselben Tripel (jede der drei Koordinaten als Spitze) zehren von **einer** Zahl `e_G = |T ∩ G| − q`. Die Bilanz Nr. 120 gibt jedem der drei das volle Budget.
- **Das schließt den Schlupf nur um den Faktor 3/2.** Im 3-Flach können zwei der drei Richtungen gleichzeitig satt sein (Kreuz), nie alle drei. Daraus folgt für **jede** lateinische Hülle `s ≥ (3 − o(1))·b/q²` statt `(2 − o(1))·b/q²`. Mehr gibt die Zählung auf drei Koordinaten nicht her.
- **Dieselbe Zählung auf `r` Koordinaten ist eine Hierarchie.** Stufe 3 ist der Satz oben, Stufe `q+1` ist Z-T selbst. Jede feste Stufe `r` beweist in linearen Hüllen höchstens `s ≥ 2(r−1)·b/(q(q−1))`. Das Hindernis ist explizit: ein MDS-Code plus ein volles Matching-Flach. Kollisionszählungen auf beschränkt vielen Koordinaten reichen also nicht; `r` muss mit `q` wachsen.
- **Ab Stufe 4 wird das Kreuz teuer.** In einem 4-Flach einer Gruppenhülle kostet ein Kreuz mehr als `q−1` (Beweis). Gerechnet sind es `2q−3` (`q = 4, 5`), also fast so viel wie zwei getrennte Flächen. Die Kostenteilung, von der Stufe 3 lebt, verschwindet eine Dimension höher. Eine robuste Fassung davon fehlt; dort ist die Bruchstelle.

| Aussage | Ergebnis | Belegart (Vorschlag) | Stelle |
|---|---|---|---|
| Z-T (`s = ω(b/q²)`), jede lateinische Hülle oder `A_q` | nicht erreicht, kein Gegenmodell | offen | §6 |
| Lokalisierung: Kollision ⊂ 3-Flach; transversale 3-Flachs (`e_G = 0`) sind kollisionsfrei; `Σ_G e_G = s` je 3-Typ | bewiesen | C | §1 |
| Satz 1: `2q−1 ≤ ρ₃(q) ≤ min{(q+√(13q²+36))/2, 2q+2+√(54q)}` für jedes lateinische Quadrat der Ordnung `q ≥ 3` | bewiesen | C | §2 |
| Satz 2: `s ≥ 6(q−1)b/(ρ₃·q(q−1)+6)` für jede lateinische Hülle; mit Satz 1 `s ≥ (3 − O(q^{−1/2}))·b/q²` und `s ≥ 2,3·b/q²` schon ab `q = 4` | bewiesen | C | §2 |
| Exakte Werte `ρ₃(3) = 6`, `ρ₃(4) = 15/2`, `ρ₃(5) = 9` (alle Isotopieklassen); daraus jede lateinische Hülle: `s ≥ 3` (`q = 3`), `s ≥ 12` (`q = 4`), `s ≥ 81` (`q = 5`) | gerechnet (CP-SAT, optimal) + Satz 2 | C + Messung | §2.4 |
| Satz 3 (Hierarchie): `s ≥ (q−1)b/(1 + ρ_r·q(q−1)/(r(r−1)(r−2)))`; monoton in `r`; triviales `ρ_r` gibt auf jeder Stufe genau Nr. 121; Stufe `q+1` ist exakt | bewiesen | C | §3 |
| Satz 4 (Grenze fester Stufe): lineare Hülle, `r ≤ q`: `ρ_r ≥ ⌊r/2⌋(r−2)(q−1)`, also beweist Stufe `r` höchstens `s ≥ 2(r−1)b/(q(q−1))` (`r` gerade) | bewiesen (Konstruktion), nachgerechnet | C + Messung | §4 |
| Lemma K: 4-Flach mit Kreuz und `e_K = q−1` ⇒ Stern und lateinisches Quadrat der Ordnung `q−1` mit drei Regenbogenbedingungen; in Gruppenhüllen unmöglich | bewiesen | C | §5 |
| Kreuz im 4-Flach kostet `2q−3` (Hüllen `F₄`, `Z₅`); Stern zu Kosten `q−1` existiert in **keinem** lateinischen Würfel der Ordnung 4 oder 5 | gerechnet (CP-SAT, optimal bzw. unlösbar) | Messung | §5 |
| Kriterium: Z-T ⇐ `ρ_r(q) = o(r³q)` für ein `r = r(q) → ∞`; Z-T ⇔ `ρ_{q+1}(q) = o(q⁴)` | bewiesen (Umformulierung) | C | §3, §6 |
| „In linearen Hüllen ist `ρ_r = O(r²q)`“ (Matching-Vermutung; gäbe `s ≥ c·b/q`) | nicht bewiesen; `r = 3` bewiesen, `r = 4` nur kleine `q` gerechnet | Vermutung | §6 |

## 0. Bezeichnungen

- `q ≥ 3` ganz, `n = q+1`, `b = q^{q−1}`, `k = q(q+1)/2`.
- `L ⊆ [q]^{q+1}` trifft jede Achsengerade genau einmal (lateinische Hülle). `T ⊆ L` trifft jede 2-Fläche, `|T| = b + s`. Löcher: `L∖T`, Anzahl `h_L = (q−1)b − s`.
- Für eine 2-Fläche `F`: `u_F = |T ∩ F|`, `E_F = u_F − 1`. `F_{mj}(p)` ist die 2-Fläche durch `p` mit freien Koordinaten `m, j`.
- **Kollision** (wie in Nr. 120): ein Tripel aus Loch `p`, Koordinate `m` (Spitze) und ungeordnetem Paar `{x, y} ⊆ T` mit `x ∈ F_{mj}(p)`, `y ∈ F_{mj′}(p)`, `j ≠ j′`, `x_m = y_m`. Das Paar `{j, j′}` heißt Basis. Nach Nr. 120 hat jedes `(p, m)` mindestens eine Kollision.
- **`r`-Flach vom Typ `R`** (`R ⊆ [q+1]`, `|R| = r`): alle Koordinaten außerhalb `R` sind fest. `L_G = L ∩ G` ist eine lateinische Hülle in `[q]^r` mit `q^{r−1}` Punkten. `S_G = T ∩ G` trifft jede 2-Fläche von `G`, also `|S_G| ≥ q^{r−2}`. **Überschuss** `e_G = |S_G| − q^{r−2}`.
- `(p, m)` mit `p ∈ L_G∖T`, `m ∈ R` heißt **in `G` bedient**, wenn es eine Kollision an `(p, m)` mit Basis in `R∖{m}` gibt. `σ_r(G)` ist die Zahl der in `G` bedienten Paare.
- `ρ_r(q) = sup σ_r(G)/e_G` über alle lateinischen Hüllen in `[q]^r` und alle `S` mit `e ≥ 1`, die jede 2-Fläche treffen. Mit dem Zusatz „linear“ oder „Gruppe“ läuft das Supremum nur über diese Hüllen. Die Definition ist lokal: Sie braucht kein umgebendes `T`.

## 1. Das Dreieck ist ein 3-Flach

**Lemma 1 (Lokalisierung).** Eine Kollision `(p, m, {x, y})` mit Basis `{j, j′}` liegt ganz im 3-Flach `G` vom Typ `{m, j, j′}` durch `p`. Liest man `L_G` als lateinisches Quadrat mit Zeile `= j`-Wert, Spalte `= j′`-Wert, Symbol `= m`-Wert, so sagt die Kollision: Die Zeile von `p` und die Spalte von `p` enthalten je eine Zelle von `S_G` mit demselben Symbol `c ≠` Symbol von `p`.

*Beweis.* `x` weicht von `p` nur in `m, j` ab, `y` nur in `m, j′`. Also liegen beide in `G`. `x` hat den `j′`-Wert von `p` (Spalte von `p`), `y` den `j`-Wert von `p` (Zeile von `p`), und `x_m = y_m`. □

**Lemma 2 (Transversale sind kollisionsfrei).** Ist `e_G = 0`, so gibt es in `G` keine Kollision, mit keiner der drei Koordinaten als Spitze.

*Beweis.* `S_G` hat `q` Zellen und trifft jede der `q` Zeilen, Spalten und Symbolklassen, also jede genau einmal. `x` und `y` aus Lemma 1 sind verschieden (sonst wäre die Zelle `p` selbst in `T`) und haben dasselbe Symbol. Widerspruch. Die drei Rollen sind symmetrisch. □

**Lemma 3 (ein Budget für drei Dreiecke).** Für jeden 3-Typ `τ` ist `Σ_{G vom Typ τ} e_G = s`. Für jede der drei Orientierungen `o ⊂ τ` ist `e_G = Σ_{F ⊂ G, F ∥ o} E_F`.

*Beweis.* Die `q^{q−2}` Flachs vom Typ `τ` zerlegen `T`, und `q·q^{q−2} = b`. Die `q` Flächen einer Orientierung in `G` zerlegen `S_G`. □

**Lesart.** Das ist die Kopplung, die in Starrheit §6 Schritt 2 fehlte. Die Bilanz Nr. 120 rechnet je Orientierung mit dem Budget `s` und lässt jedes Paar in einer Fläche `2(q−1)` Löcher bedienen. Im 3-Flach `G` vom Typ `{m, j, j′}` sind die Budgets der drei Orientierungen aber dieselbe Zahl `e_G`, und die Paare der Orientierung `{j, j′}` bedienen in `G` nur die Spitze `m`. Die Frage ist also: Wie viele Paare `(p, m)` kann ein lateinisches Quadrat mit Überschuss `e` höchstens bedienen?

## 2. Stufe 3: lateinische Quadrate

### 2.1 Satz 1

Sei `Λ` ein lateinisches Quadrat der Ordnung `q` und `S` eine Zellenmenge, die jede Zeile, Spalte und Symbolklasse trifft, `|S| = q + e`. „Linie“ heißt Zeile, Spalte oder Symbolklasse. Für eine Linie `ℓ` sei `E_ℓ = |S ∩ ℓ| − 1`. Je Linienart ist `Σ E_ℓ = e`.

**Satz 1.** Für jedes lateinische Quadrat der Ordnung `q ≥ 3` und jedes `S` mit `e ≥ 1` gilt

`σ₃(S) ≤ min{ (q+e+3)·e, 3q·e, 3(q²−q−e), (q−1)(q+e) + 3e + 6e^{3/2} }`.

Daraus `ρ₃(q) ≤ min{ (q+√(13q²+36))/2, 2q + 2 + √(54q) }`. Umgekehrt ist `ρ₃(q) ≥ 2q − 1` (Kreuz).

*Beweis.*
1. **Paarschranke.** Ist `(p, Symbol)` bedient, so enthalten Zeile und Spalte von `p` zwei verschiedene `S`-Zellen mit gleichem Symbol, und `p` ist deren Kreuzungszelle. Geordnete Paare gleichen Symbols gibt es `Σ_Symbole u(u−1)`. Mit den anderen beiden Rollen: `σ₃ ≤ Σ_ℓ u_ℓ(u_ℓ−1) = Q + 3e`, `Q = Σ_ℓ E_ℓ²` über alle `3q` Linien.
2. **Trivial.** `E_ℓ ≤ q−1` gibt `Q ≤ 3(q−1)e`, also `σ₃ ≤ 3qe`. Das ist die Zählung von Nr. 120.
3. **Drei schwerste Linien.** Seien `α, β, γ` die größten `E_ℓ` der drei Arten. Linien verschiedener Art teilen genau eine Zelle. Also `(α+1)+(β+1)+(γ+1) ≤ |S| + 3`, das heißt `α+β+γ ≤ q+e`. Mit `Q ≤ (α+β+γ)·e` folgt `σ₃ ≤ (q+e+3)e`.
4. **Löcher.** Es gibt `q²−q−e` Löcher und drei Spitzen: `σ₃ ≤ 3(q²−q−e)`.
5. **Schichtung.** Sei `M(t) = Σ_{E_ℓ ≥ t} E_ℓ`. Dann ist `Q = ∫₀^{q−1} M(t) dt`. Je Art gibt es höchstens `e/t` Linien mit `E_ℓ ≥ t`. Nach Bonferroni überdecken sie zusammen mindestens `Σ u_ℓ − 3(e/t)²` Zellen, also `M(t) ≤ q + e + 3e²/t²`. Außerdem `M(t) ≤ 3e`. Mit Schnitt bei `t₀ = √e`: `Q ≤ 3e·√e + (q−1)(q+e) + 3e²/√e`.
6. **`ρ₃` oben.** Aus 3 und 4: `σ₃/e ≤ min(q+e+3, 3(q²−q)/e − 3)`. Die erste Funktion wächst, die zweite fällt; sie schneiden sich bei `e² + (q+6)e − 3q(q−1) = 0`, mit Wert `(q+√(13q²+36))/2`. Für die zweite Schranke drei Bereiche: `e ≤ q−1` gibt `σ₃ ≤ (2q+2)e` nach 3. Für `q−1 ≤ e ≤ 3q/2` ist `(q−1)q ≤ qe`, also nach 5 `σ₃ ≤ (2q+2+6√e)e ≤ (2q+2+√(54q))e`. Für `e ≥ 3q/2` ist `3(q²−q−e) ≤ 2qe`.
7. **Kreuz.** `S` = eine volle Zeile `a₀` plus eine volle Symbolklasse `c₀`. Dann `|S| = 2q−1`, `e = q−1`, und es gibt `(q−1)²` Löcher. Jedes Loch ist für die Spitze „Symbol“ bedient (über `c₀`) und für die Spitze „Zeile“ (über `a₀`). Für die Spitze „Spalte“ ist in jeder Zeile `a ≠ a₀` genau ein Loch bedient. Also `σ₃ = (q−1)(2q−1)`. □

**Bemerkung.** Die dritte Richtung ist im Kreuz nicht leer, sondern verschwendet: Jede Spalte enthält zwei `S`-Zellen, das Budget `q−1` liegt dort auf `q−1` Flächen mit `E = 1`. Drei volle Linien (Zeile, Spalte, Klasse) kosten `e ≥ 2q−3` und bedienen höchstens alle `3(q²−q−e)` Paare. Das Verhältnis ist dann nur `≈ 3q/2`.

### 2.2 Satz 2

**Satz 2.** Für jede lateinische Hülle `L ⊆ [q]^{q+1}` und jedes `T ⊆ L`, das alle 2-Flächen trifft, gilt

`s ≥ 6(q−1)b / (ρ₃(q)·q(q−1) + 6)`.

*Beweis.* Jedes der `(q+1)·h_L` Paare `(p, m)` hat nach Nr. 120 eine Kollision, also ist es nach Lemma 1 in mindestens einem 3-Flach bedient. Es gibt `C(q+1, 3)` Typen, und je Typ summieren sich die `e_G` zu `s` (Lemma 3). Also

`(q+1)((q−1)b − s) ≤ Σ_G σ₃(G) ≤ ρ₃·C(q+1,3)·s`.

Division durch `q+1` und Auflösen nach `s`. □

**Folgen.**
- Mit `ρ₃ ≤ 3q` (Schritt 2) kommt exakt Nr. 121 heraus: `2(q−1)b/(q³−q²+2)`. Satz 2 ist also Nr. 120/121 mit dem Budget an der richtigen Stelle.
- Mit Satz 1: `s ≥ (3 − O(q^{−1/2}))·b/q²`, und `s ≥ 2,3·b/q²` für jedes `q ≥ 4`, für **jede** lateinische Hülle.
- Wegen `ρ₃ ≥ 2q−1` kann Stufe 3 nie mehr als `6(q−1)b/((2q−1)q(q−1)+6) ≈ 3b/q²` beweisen.

### 2.3 Was am Schlupf `C/2` damit geklärt ist

- Gleichheit in Nr. 121 verlangte `u_F ∈ {1, q}`. Schon in einem einzelnen 3-Flach ist das unmöglich, außer es ist transversal oder ganz voll: `t` volle Linien jeder Art überdecken mindestens `2tq − t²` Zellen, erlaubt wären `q + t(q−1)`; das geht nur für `t = q` (und `t = 1` scheitert für `q ≥ 3` daran, dass eine Symbolklasse höchstens zwei Zellen mit einer Zeile und einer Spalte teilt).
- Robust bleibt davon der Faktor `3/2`: Höchstens zwei Drittel des Budgets können auf vollen Flächen liegen (Kreuz), nicht alles.
- Der verbleibende Schlupf ist `C/3`. Er lässt sich mit drei Koordinaten nicht schließen.

### 2.4 Exakte Werte für kleine `q`

`Φ_q(e) = max σ₃` bei Überschuss `e`, gerechnet mit CP-SAT je Isotopieklasse (`q = 3`: 1 Klasse, `q = 4`: 2, `q = 5`: 2). Rohausgaben `roh/stufe3_*.txt`.

STUFE3_TABELLE

- `ρ₃(4) = 15/2` wird bei `e = 2` angenommen, nicht am Kreuz (`e = 3`, Verhältnis 7). Die Konfiguration ist der Dreierstern: je drei Zellen in einer Zeile, einer Spalte und einer Symbolklasse. Für `e ≤ (q−1)/2` gibt er `3e(e+1)`. Ab `q = 5` gewinnt das Kreuz oder liegt gleichauf.
- Eingesetzt in Satz 2 (Rohausgabe `roh/schranken.txt`):

| `q` | `b` | Nr. 121 | Satz 2 mit Satz 1 | Satz 2 mit exaktem `ρ₃` | Obergrenze der Stufe 3 (`ρ₃ ≥ 2q−1`) |
|---|---|---|---|---|---|
| 3 | 9 | 2 (1,80) | 3 (2,07) | 3 (2,57) | 3 (3,00) |
| 4 | 64 | 8 (1,92) | 10 (2,33) | 12 (3,00) | 13 (3,20) |
| 5 | 625 | 50 (1,96) | 61 (2,44) | 81 (3,23) | 81 (3,23) |
| 6 | 7 776 | 428 (1,98) | 540 (2,50) | – | 695 (3,21) |
| 7 | 117 649 | 4 770 (1,99) | 6 070 (2,53) | – | 7 673 (3,20) |
| 8 | 2 097 152 | 65 245 (1,99) | 83 494 (2,55) | – | 104 114 (3,18) |
| 9 | 43 046 721 | 1 059 612 (1,99) | 1 361 129 (2,56) | – | 1 679 873 (3,16) |
| 64 | | (2,00) | (2,61) | – | (3,02) |
| 1 024 | | (2,00) | (2,69) | – | (3,00) |
| 10⁶ | | (2,00) | (2,99) | – | (3,00) |

Eintrag: kleinstes ganzes `s`, das die Schranke erlaubt; in Klammern `s·q²/b` vor dem Aufrunden. Bis etwa `q = 600` trägt die erste Schranke `(q+√(13q²+36))/2 ≈ 2,30·q` (Konstante `→ 2,61`), danach die zweite; `√(54q)` fällt gegen `2q` nur langsam ab.

- Für lineare Hüllen sind die Werte bei kleinem `q` schwächer als das Grad-2-LP (Nr. 114: `15`, `99` für `q = 4, 5`). Neu sind sie für nichtlineare Hüllen und asymptotisch (Nr. 78 und Nr. 121 haben die Konstante 2).

## 3. Stufe `r`: dieselbe Zählung auf `r` Koordinaten

**Satz 3 (Hierarchie).** Für `3 ≤ r ≤ q+1`, jede lateinische Hülle und jedes zulässige `T` gilt

`s ≥ (q−1)b / (1 + ρ_r(q)·q(q−1)/(r(r−1)(r−2)))`.

*Beweis.* Eine Kollision an `(p, m)` mit Basis `{j, j′}` macht `(p, m)` bedient in jedem `r`-Flach durch `p`, dessen Typ `{m, j, j′}` enthält. Das sind `C(q−2, r−3)` Typen. Je Typ ist `Σ_G e_G = s`, und es gibt `C(q+1, r)` Typen. Also

`(q+1)·h_L·C(q−2, r−3) ≤ Σ_G σ_r(G) ≤ ρ_r·C(q+1, r)·s`,

und `C(q+1, r)/C(q−2, r−3) = (q+1)q(q−1)/(r(r−1)(r−2))`. □

**Eigenschaften (alle bewiesen).**
- **Stufe 3** ist Satz 2.
- **Triviale Schranke auf jeder Stufe.** Ein Paar in einer Fläche bedient je Spitze höchstens zwei Löcher: `σ_r ≤ 2(r−2)·Σ_{F⊂G} C(u_F, 2) ≤ q(r−2)C(r,2)·e_G`. Eingesetzt ergibt das für jedes `r` wieder genau Nr. 121. Gewinn gibt es nur, wenn man `ρ_r` unter `q·r(r−1)(r−2)/2` drückt.
- **Monotonie.** Jede Bedienung in `G` ist eine Bedienung in einem `r′`-Teilflach. Daraus `ρ_r ≤ ρ_{r′}·C(r, r′)/C(r−3, r′−3)`, und die Schranke der Stufe `r` ist mindestens so gut wie die der Stufe `r′ ≤ r`.
- **Stufe `q+1` ist exakt.** Dort gibt es ein einziges Flach, `e = s`, und jedes `(p, m)` ist bedient: `σ = (q+1)((q−1)b − s)`. Satz 3 ist dann eine Gleichung für das optimale `T`.
- **Kriterium.** Z-T gilt genau dann, wenn `ρ_{q+1}(q) = o(q⁴)`. Hinreichend ist `ρ_r(q) = o(r³·q)` für irgendein `r = r(q)`.

**Lesart.** Die Stufen sind die lokalen Relaxierungen der Schubfachbilanz, geordnet nach der Zahl der Koordinaten, die man gleichzeitig ansieht. Die Frage „Schubfach zweiter Ordnung“ ist damit eine Folge von Extremalproblemen über lateinische Hyperwürfel kleiner Dimension: Wie viele Paare `(Loch, Spitze)` bedient eine fast minimale Überdeckung je Überschusspunkt?

## 4. Grenze jeder festen Stufe: Matching-Flachs

Hier ist `L_G = {x ∈ F_q^r : Σ x_i = 0}` (lineare Hülle), `v_{ij} = e_i − e_j`. Die `L`-Punkte einer 2-Fläche der Orientierung `{i, j}` bilden eine Gerade `x + F_q·v_{ij}`.

**Satz 4.** Sei `q` eine Primzahlpotenz, `4 ≤ r ≤ q` und `1 ≤ t ≤ r/2`. Dann gibt es `S ⊆ L_G` mit `e = q^{t−1}(q−1)` und `σ_r(S) ≥ t(r−2)·q^{t−1}(q−1)²`. Also `ρ_r^{lin}(q) ≥ ⌊r/2⌋(r−2)(q−1)`.

*Konstruktion.* Wähle `g ∈ F_q^r` mit paarweise verschiedenen Koordinaten und setze `S₀ = {x ∈ L_G : g(x) = 0}`. Wegen `g(v_{ij}) ≠ 0` trifft `S₀` jede Gerade jeder Richtung genau einmal (MDS-Code, Überschuss 0). Sei `P = ⟨v_{12}, v_{34}, …, v_{2t−1,2t}⟩` und `S = S₀ ∪ P`.
- `g` ist auf `P` linear und nicht null, also `|P ∩ S₀| = q^{t−1}` und `e = q^t − q^{t−1}`.
- Sei `{a, a′}` eines der `t` Paare und `m ∉ {a, a′}`. Für `y ∈ P`, `β ≠ 0` sei `p = y + β·v_{am}`. Dann liegen `p − β·v_{am} = y` und `p − β·v_{a′m} = y + β·v_{aa′}` in `P`, haben denselben `m`-Wert und liegen in `F_{ma}(p)` bzw. `F_{ma′}(p)`. Ist `p ∉ S`, so ist `(p, m)` bedient.
- `p ∉ P`, weil `v_{am}` nicht in `⟨P⟩` liegt. In `(P + F_q·v_{am})∖P` liegen `q^t − q^{t−1}` Punkte von `S₀`. Es bleiben `q^{t−1}(q−1)²` Löcher.
- Für festes `m` schneiden sich die Räume `P + F_q·v_{am}` zu verschiedenen Paaren nur in `P`. Die bedienten `(p, m)` sind also verschieden: `t(r−2)·q^{t−1}(q−1)²` Stück. □

**Folge (Grenze der Stufe `r`).** In Satz 3 eingesetzt: Für lineare Hüllen und gerades `r ≤ q` kann Stufe `r` höchstens

`s ≥ (q−1)b/(1 + q(q−1)²/(2(r−1))) < 2(r−1)·b/(q(q−1))`

beweisen. Für `r = 4` ist das `≈ 6b/q²`, für `r = 6` `≈ 10b/q²`.

**Was das zeigt.**
- Eine Kollisionszählung, die nur beschränkt viele Koordinaten gleichzeitig ansieht, liefert eine Konstante und kein `ω`. Das Gegenmodell ist kein exotisches Objekt, sondern ein MDS-Code mit einem eingesetzten Produkt voller Geraden.
- Der Mechanismus: Im Flach `P` teilen sich `t·q^{t−1}` volle Geraden in `t` disjunkten Richtungen die Kosten `q^{t−1}(q−1)`. Jede Gerade kostet nur `(q−1)/t` statt `q−1`. Richtungen mit gemeinsamer Koordinate teilen dagegen nicht (§5), und volle Teilflachs sind redundant (Nr. 125).
- Auf Stufe `q+1` gibt es `S₀` nicht (kein `g` mit `q+1` verschiedenen Werten). Dort ist das Modell also kein Gegenbeispiel zu Z-T.
- Für `q ≫ r²` ist die Schranke `t(r−2)(q−1)` die ganze Bedienung des Clusters. Bei kleinem `q` kommen Bedienungen durch die Flächen mit `E = 1` hinzu (Paare aus einem Punkt von `P` und einem von `S₀`); sie zählen je Paar so viel wie ein Paar in einer vollen Fläche, sind je Budgeteinheit aber um den Faktor `q/2` schlechter.

Nachgerechnet ohne Solver (`cluster_auswertung.py`, Rohausgabe `roh/cluster_auswertung.txt`):

| `q` | `r` | `t` | `e` | bedient | `t(r−2)q^{t−1}(q−1)²` | bedient/`e` | trivial `q·r(r−1)(r−2)/2` | Stufe `r` beweist höchstens `s·q²/b ≤` |
|---|---|---|---|---|---|---|---|---|
| 5 | 4 | 1 | 4 | 80 | 32 | 20 | 60 | 5,66 |
| 5 | 4 | 2 | 20 | 320 | 320 | 16 | 60 | 6,98 |
| 7 | 4 | 1 | 6 | 144 | 72 | 24 | 84 | 6,84 |
| 7 | 4 | 2 | 42 | 1 008 | 1 008 | 24 | 84 | 6,84 |
| 11 | 4 | 2 | 110 | 4 400 | 4 400 | 40 | 132 | 6,56 |
| 13 | 4 | 2 | 156 | 7 488 | 7 488 | 48 | 156 | 6,48 |
| 7 | 6 | 3 | 294 | 21 168 | 21 168 | 72 | 420 | 11,22 |
| 11 | 6 | 2 | 110 | 13 200 | 8 800 | 120 | 660 | 10,90 |

Für `t = 1` und für `(11, 6, 2)` liegt die Bedienung über der Formel aus Satz 4; das sind die Flächen mit `E = 1`. Die letzte Spalte setzt die gezählte Bedienung in Satz 3 ein.

## 5. Stufe 4: Das Kreuz verliert seine Kostenteilung

Stufe 3 lebt vom Kreuz: zwei volle Flächen `F_{12}, F_{13}` durch einen Punkt kosten im 3-Flach zusammen nur `q−1`. Schon im 4-Flach ist das anders.

### 5.1 Das W-Bild

Sei `K` ein 4-Flach mit Koordinaten `1, 2, 3, 4` und `S = T ∩ K`. Projiziere Koordinate 1 weg: `W = π₁(S) ⊆ [q]³`, und `λ: [q]³ → [q]` sei der Wert der Koordinate 1 auf `L_K` (auf jeder Achsengerade bijektiv). Dann gilt:
- (a) Flächen `{1, j}` ↔ Geraden von `[q]³` in Richtung `j`: `W` trifft jede Gerade, je Richtung mit Gesamtüberschuss `e_K`.
- (b) Flächen `{i, j} ⊂ {2,3,4}` ↔ Ebenen `{x_l = c}` mit Farbe `a`: Jede Farbklasse `W_a = W ∩ λ^{−1}(a)` trifft jede der `3q` Koordinatenebenen.
- Eine volle Fläche `F_{1j}` ist eine volle Gerade in Richtung `j` (regenbogenfarbig).

Dasselbe Bild gilt global mit `[q]^q` statt `[q]³`. Das Schubfach aus Nr. 120 für die Spitze 1 liest sich dort so: Ein Punkt `z ∉ W` hat in jeder der `q` Richtungen einen `W`-Nachbarn, diese dürfen die Farbe `λ(z)` nicht tragen, also haben zwei dieselbe Farbe.

### 5.2 Lemma K

**Lemma K.** Sei `K` ein 4-Flach, `e_K = q−1`, und `S` enthalte zwei volle Flächen `F_{12}, F_{13}` mit gemeinsamem Punkt `x`. Dann gilt:
1. Auch `F_{14}(x)` ist voll (Stern). `W` besteht aus den drei Achsengeraden durch `x′ = π₁(x)` und aus `(q−1)²` weiteren Punkten `(β, c, Λ(β, c))`, `β, c ≠ 0` (Koordinaten so benannt, dass `x′ = (0,0,0)`), wobei `Λ` ein lateinisches Quadrat der Ordnung `q−1` auf den Symbolen `≠ 0` ist.
2. In jeder Ebene `{x₄ = d}`, `d ≠ 0`, bilden die `q` Punkte von `W` eine Permutationsmatrix, auf der `λ` alle `q` Farben annimmt. Dasselbe gilt für die Ebenen `{x₂ = d}` und `{x₃ = d}`.
3. Ist `L_K` eine Gruppenhülle (`x₁x₂x₃x₄ = c` in einer Gruppe, nicht notwendig abelsch), so ist das unmöglich. In Gruppenhüllen hat also jedes 4-Flach, das ein Kreuz enthält, `e_K ≥ q`.

*Beweis.*
- Richtung 2: Die Gerade durch `x′` ist voll und verbraucht den ganzen Überschuss `q−1`. Jede andere Gerade der Richtung 2 trägt genau einen Punkt. Ebenso Richtung 3.
- Ebene `{x₄ = 0}`: Die Geraden der Richtung 2 mit `x₃ = c ≠ 0` tragen genau einen Punkt, und das ist der Punkt der vollen Gerade der Richtung 3. Also ist `W ∩ {x₄ = 0}` genau das Achsenkreuz.
- Ebene `{x₄ = d}`, `d ≠ 0`: genau ein Punkt je Wert von `x₃` und je Wert von `x₂`, also eine Permutationsmatrix `P_d`. Nach (b) kommt jede der `q` Farben vor, also jede genau einmal.
- Richtung 4: Sei `m` die Zahl der `d ≠ 0` mit `(0,0,d) ∉ W`. Für solche `d` hat `P_d` einen Punkt `(0, c, d)` und einen Punkt `(β, 0, d)`. Beide liegen auf Geraden der Richtung 4, die schon einen Kreuzpunkt tragen. Der Überschuss in Richtung 4 ist also mindestens `2m + (q−1−m)`. Aus `e_K = q−1` folgt `m = 0`: Die Achse der Richtung 4 ist voll, und jede Gerade `(β, c)` mit `β, c ≠ 0` trägt genau einen Punkt. Das ist `Λ`.
- Gruppe: Die Farbe ist `x₁ = c·(x₂x₃x₄)^{−1}`. Sei `x′ = (a₂, a₃, a₄)`. Setze `z₂ = a₂^{−1}x₂`, `z₃ = x₃a₃^{−1}`, `z₄ = a₃x₄a₄^{−1}a₃^{−1}`. Das sind Umbenennungen der einzelnen Koordinaten mit `z_i = 1 ⇔ x_i = a_i`, und `x₂x₃x₄ = a₂·z₂z₃z₄·a₃a₄`. Die Farbe hängt also nur vom Produkt `z₂z₃z₄` ab, und `x′` wird `(1,1,1)`. Dann haben `(1,1,d)` und `(β, β^{−1}, d)` dieselbe Farbe. Die Zelle `(β, β^{−1})`, `β ≠ 1`, trägt den Punkt mit `d = Λ(β, β^{−1}) ≠ 1`, und in `P_d` liegt auch `(1,1,d)`. Zwei Punkte gleicher Farbe in `P_d`, Widerspruch zu 2. Liegt die gemeinsame Koordinate des Kreuzes an anderer Stelle des Gruppenprodukts, so ist die Farbe nach Umbenennung wieder ein Produkt der drei übrigen Koordinaten in irgendeiner Reihenfolge; man nimmt dann die Ebenenschar zu einer Koordinate, die in diesem Produkt am Rand steht. □

### 5.3 Rechnungen

Mindestüberschuss eines 4-Flachs, das den Cluster enthält (`stufe_r.py kosten`, CP-SAT; Rohausgaben `roh/kosten_*.txt`):

| Cluster durch einen Punkt | `F₄`-Hülle, `q = 4` | `Z₅`-Hülle, `q = 5` | `Z₇`-Hülle, `q = 7` |
|---|---|---|---|
| eine volle Fläche `F_{12}` | 3 | 4 | 6 |
| Kreuz `F_{12} ∪ F_{13}` | 5 | 7 | ≤ 11 (untere Löserschranke 5) |
| Stern `F_{12} ∪ F_{13} ∪ F_{14}` | 7 | 10 | ≤ 15 (untere Löserschranke 8) |
| disjunkt `F_{12} ∪ F_{34}` | 5 | 7 | nicht gerechnet |
| Dreieck `F_{12} ∪ F_{13} ∪ F_{23}` | 7 | 10 | nicht gerechnet |
| Ebene `x + ⟨v_{12}, v_{34}⟩` | 12 | 20 | nicht gerechnet |

Alle Werte für `q = 4, 5` sind `OPTIMAL`. Der Lauf für `q = 7` wurde nach drei Clustern abgebrochen.

- Für `q = 4, 5` kostet das Kreuz `2q−3`, genauso viel wie zwei disjunkte Flächen `F_{12}, F_{34}` und eine Einheit weniger als zweimal `q−1`. Der Stern aus drei Flächen kostet `3q−5`, ebenso das Dreieck. Für `q = 7` passen die Obergrenzen `11 = 2q−3` und `15 < 3q−5 = 16` nur beim Kreuz ins Muster; als Formel ist `2q−3` also nicht belegt.
- Starrheit §4 nannte für das Kreuz „mindestens `(3/2)(q−1)`“. Die Rechnung gibt mehr.
- Die Ebene `⟨v_{12}, v_{34}⟩` kostet `q(q−1)` für `2q` volle Geraden (Satz 4 mit `t = 2`).

**Nichtlineare Würfel** (`stern_nichtlinear.py`, `stern_kern.py`). Lemma K lässt außerhalb der Gruppenhüllen offen, ob ein Stern zu Kosten `q−1` existiert. Gerechnet:
- Die kombinatorische Bedingung aus Lemma K ohne die lateinische Fortsetzung (ein `Λ` mit den drei Regenbogenbedingungen) ist für `q = 3, 4` unlösbar und für `q = 5, 6, 7, 8` lösbar.
- Mit der Fortsetzung zu einem lateinischen Würfel (`λ` als Unbekannte) ist das Problem für `q = 4` und `q = 5` unlösbar. Es gibt also keinen lateinischen Würfel der Ordnung 4 oder 5, in dem ein Kreuz im 4-Flach nur `q−1` kostet.
- STERN6_ZEILE

**Maximale Bedienung im 4-Flach** (`stufe_r.py phi`, Rohausgaben `roh/phi_*.txt`):

PHI4_TABELLE

## 6. Bruchstelle, und was ich als Nächstes versuchen würde

**Genaue Bruchstelle.** Für ein Schubfach zweiter Ordnung mit divergierendem Faktor fehlt eine obere Schranke `ρ_r(q) = o(r³q)` für wachsendes `r`. Bewiesen ist nur `r = 3` (`ρ₃ = (2+o(1))q` gegen trivial `3q`). Für `r ≥ 4` fehlt schon der erste Schritt:

> **Robuste Kostenadditivität.** Enthält ein 4-Flach zwei schwere Flächen `F_{12}, F_{13}` (je `≥ q/C` Punkte) mit gemeinsamer Koordinate, so ist `e_K ≥ (1+c)·` (Kosten der schwereren), mit `c > 0` unabhängig von `q`.

Lemma K ist die exakte Fassung (`e_K ≠ q−1`), die Rechnung legt `c ≈ 1` nahe. Mein Beweis von Lemma K benutzt Exaktheit in jeder Zeile (genau ein Punkt je Gerade) und überträgt sich nicht.

**Warum ich die Hierarchie trotzdem für den richtigen Rahmen halte.**
- Sie trennt, was die Kollisionszählung prinzipiell kann, von dem, was noch fehlt. Stufe 3 ist erledigt (Faktor `3/2`), jede feste Stufe ist begrenzt (Satz 4), Stufe `q+1` ist Z-T.
- Die bekannten Bausteine sortieren sich ein: Volle Teilflachs (Nr. 125) sind redundant, weil ihre Bedienungen zusammenfallen. Das Kreuz (Nr. 102a, Starrheit §4) ist das Extremal der Stufe 3 und ab Stufe 4 teuer. Matching-Flachs sind das beste, was ich für `r ≥ 4` in linearen Hüllen kenne.
- **Matching-Vermutung:** In linearen Hüllen ist `ρ_r(q) ≤ c·r²·q` für `r ≤ q`. Das gäbe mit Satz 3 `s ≥ c′·r·b/q²` für jedes `r ≤ q`, also `s ≥ c′·b/q`, weit mehr als Z-T. Zum Vergleich: `q = 3`: `s_min = 4`, `b/q = 3`; `q = 4`: `19 ≤ s_min ≤ 24`, `b/q = 16`. Das passt, ist aber kein Beleg.

**Nächste Schritte, nach erwartetem Ertrag:**
1. **Stufe 4 in linearen Hüllen entscheiden:** `ρ₄^{lin}(q) = (4+o(1))q`? Das wäre `s ≥ 6b/q²` für `A_q` und der erste Schritt, in dem die Konstante mit `r` wächst. Der Weg führt über die robuste Kostenadditivität oben. Im W-Bild ist das eine Aussage über Mengen in `[q]³`, die jede Gerade treffen und zwei fast volle Geraden durch einen Punkt enthalten.
2. **Induktion `r → r+1`** über das W-Bild: Eine Koordinate wird zur Farbe, das `r`-Flach zu einem gefärbten `(r−1)`-Würfel. Die Aussage von Stufe `r−1` gilt in jeder Farbklasse. Gesucht ist der Zusatzgewinn aus der Bedingung, dass `W` alle Geraden trifft.
3. **Stern in nichtlinearen Würfeln ab `q = 6`** entscheiden. Existiert er zu Kosten `q−1`, so ist `ρ₄ ≥ 6(q−1)` für allgemeine Hüllen, und nichtlineare Hüllen verhalten sich ab Stufe 4 anders als lineare.
4. **Gegenlese** von Satz 1 (Schritte 3 und 5), Satz 4 (Verschiedenheit der bedienten Paare) und Lemma K.

## 7. Rechnungen

- **Datum/Phase:** 14.12.2026, R3/R4, Lauf-ID `SCHUBFACH2`. Kein Array, keine Zielzelle `CA(N; t, k, v)`; Gegenstand sind `T` in lateinischen Hüllen und lokale Flachs.
- **Hardware:** Cloud-Container, 4 Threads. **Löser:** OR-Tools CP-SAT 9.15, `random_seed = 1`, 4 Worker (Ergebnisse mit Status `FEASIBLE` können bei Wiederholung abweichen; `OPTIMAL` und `INFEASIBLE` nicht).
- **Zeitbudget:** je Aufruf 30–600 s Limit, alle Läufe zusammen etwa ZEIT_GESAMT. Durchsatz (`moves/sec`) entfällt.
- **Belegart:** Sätze 1–4 und Lemma K sind Handbeweise (Vorschlag C). Die Rechnungen sind Messungen; wo der Löser `OPTIMAL` oder `INFEASIBLE` meldet, ist das eine Löseraussage ohne Zertifikat. Jede vom Löser gefundene Menge wird mit einem getrennten Zähler (`Flach.auswertung`) nachgezählt.

| Skript | Zweck | Rohausgabe |
|---|---|---|
| `flach.py` | Hülle, 2-Flächen, CP-SAT-Modell, Zähler ohne Löser | – |
| `stufe3.py` | `Φ_q(e)` und `ρ₃` je lateinischem Quadrat; prüft Satz 1 | `roh/stufe3_*.txt` |
| `schranken.py` | Satz 2 in Zahlen | `roh/schranken.txt` |
| `global_check.py` | Lemma 1–3, Satz 1 und Satz 2 an echten `T` in der vollen Hülle | `roh/global_*.txt` |
| `cluster_auswertung.py` | Satz 4 nachgezählt | `roh/cluster_auswertung.txt` |
| `stufe_r.py` | Clusterkosten und `Φ_r(e)` im 4-Flach | `roh/kosten_*.txt`, `roh/phi_*.txt` |
| `stern_nichtlinear.py`, `stern_kern.py` | Stern zu Kosten `q−1` in beliebigen lateinischen Würfeln | `roh/stern_*.txt` |
| `lauf.sh` | Reihenfolge der längeren Läufe | `roh/lauf.log` |

**Kontrolle an echten `T`** (`global_check.py`; Zusicherungen (1)–(6) im Kopf des Skripts):

GLOBAL_TABELLE
