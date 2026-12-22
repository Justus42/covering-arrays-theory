# p = 11: Lässt sich im hypothetischen MDS-Code ein zyklisches Tripel erzwingen?

21.12.2026 · Fable (Claude Code), Stufe high · Branch `claude/p11-tripelzwang` · Basis `64608f2` · Code: [`scripts/fernziel/p11_tripelzwang/`](../../scripts/fernziel/p11_tripelzwang/) (`run_all.sh`, `output.txt`, `SHA256SUMS`). **Nicht gegengelesen.** Neuheit nicht geprüft. THEOREMS, RUN_LOG, STATUS und FERNZIEL sind wie beauftragt unverändert.

**Ausgangspunkt.** Nach Nr. 349 enthält kein Zweierschnitt eines hypothetischen `(13, 11^t, 14−t)`-Codes, `4 ≤ t ≤ 7`, ein zyklisches Tripel. Ein einziges zyklisches Tripel gäbe den Widerspruch. Gesucht war ein Mechanismus, der eines erzwingt, oder ein Gegenmodell bis zu einer benannten Stufe.

Belegarten: **B** = Beweis im Text (hier: Handbeweis, nicht gegengelesen); **B-r** = Rechnung; **C** = Einschätzung.

Begriffe:
- Ein Tripel dreier freier Spalten eines Zweierschnitts heißt **zyklisch**, wenn sein lateinisches Quadrat zu `ℤ_p` isotop ist.
- Ein Code heißt **zyklenfrei**, wenn kein Tripel in keinem seiner Zweierschnitte zyklisch ist.
- **`Z_s(p, n)`** ist die Aussage: Jeder `(n, p^s, n−s+1)`-Code hat ein zyklisches Tripel. Das ist der gesuchte Tripelzwang auf der Stufe „`n` Spalten, Dimension `s`“.

---

# Teil 1: Ergebnis und Urteil

**Urteil.** Ein Mechanismus wurde nicht gefunden. Gefunden wurde ein Gegenmodell eine Stufe über Satz K1 (Opus): ein zyklenfreier `(5, 11³, 3)`-Code. Die Kopplung von fünf Spalten eines Dreierschnitts erzwingt also bei `p = 11` kein zyklisches Tripel. Bei sechs Spalten endet die Bauart des Gegenmodells. Dort liegt die erste offene Stufe.

| Nr. | Aussage | Belegart |
|---|---|---|
| 1 | **Satz T.** Für Codes `C = {c : Hc ∈ S}` (Vereinigung von `p` Nebenklassen eines linearen MDS-Codes `U`) gibt es ein genaues Kriterium für „MDS“ und für „Tripel zyklisch“, beide als lineare Bedingungen an die `p`-Menge `S`. | B (§2) |
| 2 | **Fünfeck-Code.** Für jede Primzahl `p ≡ 1 (mod 5)` gibt es einen zyklenfreien `(5, p³, 3)`-Code. Bei `p = 11`: 1331 Wörter, 0 von 220 Tripeln zyklisch. Also ist `Z_3(11, 5)` falsch. | B (§3); `p = 11, 31` B-r, zwei Tests; Stärke 3 zusätzlich mit beiden Repo-Verifiern |
| 3 | **Die Familie endet bei fünf Spalten.** Bei `p = 11` hat ein zyklenfreier Code mit einer Translationsgruppe der Ordnung `p^{t−1}` genau die Parameter `(5, 11³, 3)` und ist der Fünfeck-Code. Für `(6, 11³, 4)` und `(6, 11⁴, 3)` ist jeder Code `C(H, S)` aus Satz T linear. | B-r (§4), zwei Programme, vollständig |
| 4 | **Kalibrierung.** Bei `p = 5, 7` enthält die Familie nur lineare Codes (verträglich mit KKÖ). Bei `p = 13` gibt es zyklenfreie `(5, 13³, 3)`-Codes. | B-r (§4); `p = 13` ein Programm, drei Codes roh nachgeprüft |
| 5 | **Aufstieg.** Der Fünfeck-Code hat bei `p = 11` genau eine sechste Spalte. Der so entstehende `(6, 11³, 4)`-Code ist nichtlinear, hat 440 von 660 Tripeln zyklisch und hat keine siebte Spalte. | B (Existenz, §5); Eindeutigkeit und Ende B-r, ein Suchprogramm mit Stichprobe eines zweiten |
| 6 | **Satz R (Rangzwang).** Jedes `k`-Netz der Ordnung `p` hat `p`-Rang `≤ (p² + k)/2`. Bei `p = 11` erzwingt das ab `k = 7` additive Relationen: mindestens 7, 17, 26, 36, 45 für `k = 7, …, 11`. In den Zweierschnitten des hypothetischen Codes betrifft keine davon nur drei Klassen. | B (§6), vermutlich bekannt; Proben B-r |
| 7 | **Lücke bei Moorhouse.** Moorhouses Rangvermutung gäbe mit Satz R ein zyklisches Tripel nur für `k ≥ 10` Klassen, also für `t = 4, 5`. Für `t = 6, 7` reicht sie nicht. Hinreichend für alle vier Zellen wäre: Ein zyklenfreies 8-Netz der Ordnung 11 hat Rang `≥ 65`. | B (§6) |
| 8 | **Reduktion.** Gilt `Z_3(11, n)` für ein `n ≤ 16 − t` oder `Z_4(11, n)` für ein `n ≤ 17 − t`, so gibt es keinen `(13, 11^t, 14−t)`-Code. Offen sind `Z_3(11, 6)` und `Z_4(11, 6)`. | B mit Nr. 349 (§1) |

## 1. Stufen und Reduktion

Sei `C` ein `(n, p^s, n−s+1)`-Code.
- **Punktieren.** Streicht man eine Spalte, so sind die Zweierschnitte des kürzeren Codes Teilnetze der Zweierschnitte von `C`. Also `Z_s(p, n) ⇒ Z_s(p, n+1)`.
- **Schichten.** Jede Schicht ist ein `(n−1, p^{s−1}, n−s+1)`-Code, und ihre Zweierschnitte sind Zweierschnitte von `C`. Also `Z_s(p, n) ⇒ Z_{s+1}(p, n+1)`.

**Lemma 0 (Reduktion, B mit Nr. 349).** Sei `4 ≤ t ≤ 7`, `3 ≤ s ≤ t` und `n ≤ 13 − t + s`. Gilt `Z_s(11, n)`, so gibt es keinen `(13, 11^t, 14−t)`-Code.

*Beweis.* Halte `t − s` Spalten fest. Der Schnitt hat `13 − t + s` Spalten und Dimension `s`. Punktiere ihn auf `n` Spalten. Nach `Z_s(11, n)` hat er ein zyklisches Tripel in einem Zweierschnitt. Dieser ist ein Teilnetz eines Zweierschnitts des Ausgangscodes. Das widerspricht Nr. 349. □

Stand der Stufen bei `p = 11`:

| Spalten `n` | `s = 3` | `s = 4` | `s = 5` |
|---|---|---|---|
| 4 | falsch (K1) | – | – |
| 5 | **falsch** (Fünfeck-Code, §3) | falsch (K1) | – |
| 6 | **offen**; wahr für Codes mit `p²` Translationen (§4) | **offen**; wahr für Codes mit `p³` Translationen (§4) | falsch (K1) |
| benötigt | `n ≤ 16 − t` | `n ≤ 17 − t` | `n ≤ 18 − t` |

- Bei `p = 5, 7` gilt `Z_3(p, 5)`, weil dort jeder `(5, p³, 3)`-Code linear ist (KKÖ, zweite Hand).
- `Z_3(11, 12)` ist gleichwertig dazu, dass jede Laguerre-Ebene der Ordnung 11 miquelsch ist (Nr. 350 und Chen–Kaerlein). Die Stufen `n = 6, …, 12` interpolieren also zwischen dem Gegenmodell und einem klassischen offenen Problem.
- `Z` ist schwächer als Linearität: `K3(11, 5)` und `K3(11, 6)` aus [Fable §2.1](R4_MDS_PRIM_FABLE.md) sind falsch (§3, §5), `Z_3(11, 6)` kann trotzdem gelten.

## 2. Satz T: Nebenklassencodes

**Aufbau.** Sei `p` prim, `t ≥ 3`, `n ≥ t + 2`, `r = n − t + 1`. Sei `H` eine `r × n`-Matrix über `F_p`, deren Spalten `g_1, …, g_n` einen Bogen bilden (je `r` sind linear unabhängig). Dann ist `U = ker H` ein linearer MDS-Code `[n, t−1, r+1]`. Für eine `p`-Menge `S ⊆ F_p^r` sei

`C(H, S) = {c ∈ F_p^n : Hc ∈ S}`.

`C(H, S)` ist die Vereinigung von `p` Nebenklassen von `U`. Für eine Menge `T` von Spalten sei `⟨g_T⟩` der Aufspann der `g_j`, `j ∈ T`.

**Satz T (B).**
1. `C(H, S)` ist genau dann ein `(n, p^t, r)`-MDS-Code, wenn für jede `(r−1)`-Menge `T` das Funktional `λ_T` mit Kern `⟨g_T⟩` auf `S` injektiv ist.
2. Sei das erfüllt. Seien `j, k, l` drei freie Spalten eines Zweierschnitts und `T′` die Menge der übrigen `r − 2` freien Spalten. Das Tripel `(j, k, l)` ist genau dann zyklisch, wenn `⟨S − S⟩ + ⟨g_{T′}⟩ ≠ F_p^r`.
3. `C(H, S)` ist genau dann zyklenfrei, wenn `⟨S − S⟩ + ⟨g_{T′}⟩ = F_p^r` für jede `(r−2)`-Menge `T′` von Spalten gilt. Für `n = t + 2` (also `r = 3`) heißt das: `S` liegt in keiner Ebene, die zu einem `g_m` parallel ist.

*Beweis von 1.* Es ist `|C| = p · p^{t−1}`. Zwei Wörter derselben Nebenklasse unterscheiden sich um ein Wort von `U`, also an mindestens `r + 1` Stellen. Für `Hc = s ≠ s′ = Hc′` hat `c − c′` genau dann Gewicht `≤ r − 1`, wenn `s − s′` in einem `⟨g_T⟩` mit `|T| = r − 1` liegt. Umgekehrt gibt jede solche Differenz zwei Wörter von `C` mit Abstand `≤ r − 1`. □

*Beweis von 2.* Sei `I` die Menge der `t − 2` festen Spalten mit Werten `a` und `J` die der `r + 1` freien.
- Die Wörter von `U`, die auf `I` verschwinden, bilden eine Gerade `⟨u⟩`, und `u_j ≠ 0` für alle `j ∈ J` (MDS).
- Die Wörter des Zweierschnitts sind `c(s, τ) = c_0(s) + τu` mit `s ∈ S`, `τ ∈ F_p`, wobei `c_0(s)` ein festes Wort mit `Hc_0(s) = s` und Werten `a` auf `I` ist.
- Benenne die Symbole der Spalte `j ∈ J` durch `Z_j = c_j / u_j` um. Dann ist `Z_j = τ + f_j(s)`.
- Für `j, k ∈ J` hängt `Z_j − Z_k` nur von `s` ab. Das Funktional `c ↦ c_j/u_j − c_k/u_k` verschwindet auf `u`. Ergänzt um geeignete Vielfache der Koordinaten aus `I` verschwindet es auf ganz `U`, hat also die Form `μ_{jk}(Hc)`. Sein Koeffizient an der Stelle `x` ist `μ_{jk}(g_x)`. Also verschwindet `μ_{jk}` auf den `r − 1` Punkten `g_x`, `x ∈ J ∖ {j, k}`, und `μ_{jk}(g_j) ≠ 0`. Auf dem Zweierschnitt ist `Z_j − Z_k = μ_{jk}(s) + const`.
- Mit `x = μ_{jk}(s)` (bijektiv auf `S` nach Teil 1) und `y = Z_j` hat das Tripel die Klassen `y`, `y − x`, `y − ψ(x)` bis auf Konstanten, mit `ψ = μ_{jl} ∘ (μ_{jk}|_S)^{-1}`.
- Lemma Q unten: Dieses 3-Netz ist genau dann zyklisch, wenn `ψ` affin ist. Das heißt: Ein Funktional `μ_{jl} − αμ_{jk}` ist auf `S` konstant.
- `μ_{jk}` und `μ_{jl}` spannen die Funktionale auf, die auf `⟨g_{T′}⟩` verschwinden (Kodimension 2; sie sind unabhängig, weil `μ_{jk}(g_l) = 0 ≠ μ_{jl}(g_l)`). `μ_{jk}` selbst ist auf `S` nicht konstant. Also ist das Tripel genau dann zyklisch, wenn ein Funktional `≠ 0` auf `⟨g_{T′}⟩` und auf `⟨S − S⟩` verschwindet. □

*Teil 3* folgt, weil jede `(r−2)`-Menge `T′` zusammen mit drei beliebigen weiteren Spalten die freien Spalten eines Zweierschnitts bildet. Zu festem `T′` sind alle `C(t+1, 3) · p^{t−2}` zugehörigen Tripel zugleich zyklisch oder zugleich nicht.

**Lemma Q (B).** Sei `ψ: F_p → F_p` injektiv. Gibt es nichtkonstante `α, β, γ: F_p → F_p` mit `α(y) + β(y − x) + γ(y − ψ(x)) = 0` für alle `x, y`, so ist `ψ` affin.

*Beweis.* Schreibe `β, γ` als Polynome vom Grad `e, e′` mit `1 ≤ e, e′ ≤ p − 1` und Leitkoeffizienten `b_e, c_{e′}`. Ziehe die Gleichung an einer festen Stelle `x_0` ab. Übrig bleibt `[β(y−x) − β(y−x_0)] + [γ(y−ψ(x)) − γ(y−ψ(x_0))] = 0` für alle `y`. Für `x ≠ x_0` hat der erste Summand in `y` genau den Grad `e − 1` mit Leitkoeffizient `e·b_e·(x_0 − x)`, der zweite genau den Grad `e′ − 1` mit Leitkoeffizient `e′·c_{e′}·(ψ(x_0) − ψ(x))`. Beide Grade sind `≤ p − 2`, also verschwindet die Summe als Polynom. Es folgt `e = e′` und `ψ(x) = ψ(x_0) + (b_e/c_e)(x_0 − x)`. □

Ein zyklisches Tripel liefert Bijektionen `α, β, γ` mit dieser Gleichung; ist umgekehrt `ψ` affin, so gibt es eine lineare Relation. Lemma Q braucht Moorhouses Rangsatz nicht.

**Zwei Bemerkungen (B).**
- Ist `U` nicht MDS, sondern hat ein Wort mit `t − 1` Nullstellen, so hält dieses Wort in einem Zweierschnitt eine freie Spalte symbolweise fest, und es entstehen zyklische Tripel (Lemma 3 in [Astra](R4_MDS_PRIM_UNBEDINGT_ASTRA.md)). Zyklenfreie Codes mit einer Translationsgruppe der Ordnung `p^{t−1}` sind also genau die `C(H, S)` mit der Bedingung aus Teil 3. Spaltentreue `p`-Gruppen von Automorphismen sind nach Umbenennung Translationsgruppen (Astra, Korollar 1); für `n < p` ist jede `p`-Gruppe von Automorphismen spaltentreu.
- Die Familie kann die Länge `p + 2` nie erreichen: Jede Nebenklasse von `U` ist ein affiner `(t−1)`-Raum, und Nr. 337 verbietet ihn dort. Sie dient nur als Gegenmodell für kurze Projektionen.

## 3. Der Fünfeck-Code

Sei `p ≡ 1 (mod 5)` prim, `ζ` von der Ordnung 5 in `F_p`, `□` die Menge der Quadrate `≠ 0`, `⊠` die der Nichtquadrate. Für `c ∈ F_p^5` (Stellen `0, …, 4`) sei

`A(c) = Σ ζ^i c_i`, `B(c) = Σ ζ^{−i} c_i`.

**Satz 5E (B; `p = 11, 31` B-r).** Die Menge

`C_p = {c ∈ F_p^5 : Σ c_i = 0, A·B = 0, A ∈ {0} ∪ □, B ∈ {0} ∪ ⊠}`

ist ein zyklenfreier `(5, p³, 3)`-MDS-Code: Keines der `20p` Tripel seiner `5p` Zweierschnitte ist zyklisch.

*Beweis.* `C_p = C(H, S)` mit `g_i = (ζ^i, ζ^{−i}, 1)` und `S = {0} ∪ {(s, 0, 0) : s ∈ □} ∪ {(0, n, 0) : n ∈ ⊠}`.
- Die `g_i` liegen auf dem Kegelschnitt `xy = z²`, bilden also einen Bogen.
- Die Ebene `⟨g_i, g_j⟩` trifft `z = 0` in der Richtung `g_i − g_j` mit Steigung `−ζ^{−i−j}`. Die zehn Sekanten des Fünfecks treffen die Gerade `z = 0` also in nur fünf Punkten, den Steigungen `−ζ^k`. Das ist das regelmäßige Fünfeck: Jede Seite ist zu einer Diagonale parallel.
- `S` liegt in `z = 0` und bestimmt die Steigungen `0`, `∞` und `−n/s ∈ −⊠`. Wegen `p ≡ 1 (mod 10)` ist `ζ` ein Quadrat, also `−ζ^k ∈ −□`. Keine Differenz von `S` liegt in einer Sekantenebene. Nach Satz T.1 ist `C_p` MDS.
- `⟨S − S⟩` ist die Ebene `z = 0` und enthält kein `g_m`. Nach Satz T.3 ist `C_p` zyklenfrei. □

`S` ist das klassische Beispiel zu Lovász–Schrijver: zwei halbe Geraden durch einen Punkt, `(p+3)/2` Richtungen.

**Bei `p = 11`** ist `ζ = 3`, `□ = {1, 3, 4, 5, 9}`, `⊠ = {2, 6, 7, 8, 10}`, `A = c_0 + 3c_1 + 9c_2 + 5c_3 + 4c_4`, `B = c_0 + 4c_1 + 5c_2 + 9c_3 + 3c_4`. Der Code steht in [`fuenfeck_11.txt`](../../scripts/fernziel/p11_tripelzwang/fuenfeck_11.txt) (SHA-256 `250615f2…14b1f7`).

Prüfung ohne Rückgriff auf die Herleitung (`fuenfeck.py`):

| Code | Wörter | Stärke 3 | zyklische Tripel | Rang der 4-Netze (frei 41) |
|---|---|---|---|---|
| Fünfeck, `p = 11` | 1331 | ja | **0 von 220** | 40 (55 mal) |
| Fünfeck, `p = 31` | 29 791 | ja | **0 von 620** | nicht gerechnet |
| Kontrolle: linear `[5, 3]` | 1331 | ja | 220 von 220 | 38 |
| Kontrolle: `C_θ` (unten) | 1331 | ja | 176 von 220 | 38 und 39 |

- Zwei Tests je Tripel bei `p = 11`: Die Zeilenabbildungen des Quadrats bilden eine Gruppe; der `F_p`-Rang der 3-Netz-Matrix ist `3p − 3` (zyklisch) oder `3p − 2`. Kein Widerspruch zwischen beiden in 660 Fällen.
- Stärke 3 zusätzlich mit `./verifiers/ca_verify` und `verify_independent.py`, beide Exit 0. Das ist kein neuer CA-Wert: `N = 11³` bei `k = 5` ist trivial.
- Jeder Zweierschnitt hat genau eine additive Relation, und sie betrifft alle vier Klassen: `a_1Z_1 + a_2Z_2 + a_3Z_3 + a_4Z_4 = const`. Grund: Drei Funktionale auf der Ebene von `S` sind linear abhängig.

**Zum Vergleich: nichtlinear mit zyklischen Tripeln.** `C_θ = {(x_1, x_2, x_3, x_1+x_2+x_3, x_1+θ(x_2)+βx_3)}` ist genau dann ein `(5, p³, 3)`-Code, wenn `θ`, `θ − id` und `θ − β·id` Bijektionen sind und `β ∉ {0, 1}` (B, zehn Informationsmengen von Hand, fünf davon mit Bedingung). Mit dem quadratischen Orthomorphismus `θ = [2, 6]` und `β = 7` aus Fables Satz 5 ist er bei `p = 11` nichtlinear. Bei `p = 7` gibt es kein nichtlineares `θ` (Astra §3: 0 Familien für `K = 5`). Das ist die einfachste Erklärung, warum `p = 7` und `p = 11` sich auf dieser Stufe unterscheiden.

## 4. Die Familie vollständig aufgezählt

`nebenklassen.c` zählt zu gegebenem `H` alle `p`-Mengen `S ∋ 0`, auf denen alle `λ_T` injektiv sind. `familie.py` läuft über alle Klassen von `U`. Geraden `S` geben lineare Codes.

**`t = 3`, `n = 5`** (`U ↔` 5-Mengen in `PG(1, p)` bis auf `PGL(2, p)`):

| `p` | Klasse (Bahnlänge) | Geraden | `S` nichtlinear | davon zyklenfrei |
|---|---|---|---|---|
| 5 | eine (6) | 1 | 0 | 0 |
| 7 | eine (56) | 7 | 0 | 0 |
| 11 | Fünfeck (132) | 43 | 22 | **22** |
| 11 | übrige (660) | 43 | 0 | 0 |
| 13 | (364) | 73 | 156 | 0 |
| 13 | (1092) | 73 | 52 | **26** |
| 13 | (546) | 73 | 0 | 0 |

- Alle nichtlinearen `S` sind eben.
- Die 22 Mengen bei `p = 11` sind zwei Translationsklassen, die ein Nichtquadrat-Skalar vertauscht. Bis auf Äquivalenz ist der Fünfeck-Code der einzige.
- Bei `p = 13` hat eine Klasse nichtlineare `S` nur mit zyklischen Tripeln (52 von 260), eine andere auch zyklenfreie.

**`p = 11`, sechs und sieben Spalten:**

| `(n, t)` | Klassen von `U` | nichtlineare `S` |
|---|---|---|
| `(6, 3)`, `S ⊆ F_11^4` | 4 (alle 6-Mengen in `PG(1, 11)`) | **0** |
| `(7, 3)`, `S ⊆ F_11^5` | 2 | 0 (verträglich mit Nr. 339) |
| `(6, 4)`, `S ⊆ F_11^3` | alle 1548 normierten 6-Bögen in `PG(2, 11)` | **0** |

**Folgerung F (B mit B-r).** Sei `p = 11`, `t ≥ 3`, `n ≥ t + 2`. Ein zyklenfreier `(n, 11^t, n−t+1)`-Code mit einer Translationsgruppe der Ordnung `11^{t−1}` existiert nur für `(n, t) = (5, 3)` und ist dann zum Fünfeck-Code äquivalent. Anders gesagt: In jedem anderen zyklenfreien Code teilt `11^{t−1}` die Ordnung der spaltentreuen Automorphismengruppe nicht (für `n ≤ 10` auch die der vollen).

*Beweis.* Schicht und Punktierung eines Codes der Familie liegen wieder in der Familie (`U` wird verkürzt bzw. punktiert und bleibt MDS) und bleiben zyklenfrei (§1). Für `t ≥ 4` führen `t − 4` Schichten und danach Punktierungen auf `(6, 4)`. Für `t = 3`, `n ≥ 6` führen Punktierungen auf `(6, 3)`. Dort gibt es nur lineare Codes, und lineare Codes sind nicht zyklenfrei. □

**Belegstand.** `gegenprobe.py` zählt dieselben Mengen mit anderer Formulierung (verbotene Differenzmenge `{He : Gewicht ≤ n − t}` statt Funktionale) und anderem Suchverfahren (Nachbarschafts-Bitmengen). Übereinstimmung in allen Fällen: `p = 5, 7, 11` für `(5, 3)`, alle vier Klassen `(6, 3)`, alle 1548 Bögen `(6, 4)` (30 696 Mengen, alle Geraden). `p = 13` und `(7, 3)` liefen nur mit `nebenklassen.c`. Das Kriterium aus Satz T.3 wurde an vier Codes roh nachgeprüft (`familie.py`, Teil D): einem bei `p = 11` (0 von 220) und dreien bei `p = 13` (einer zyklenfrei, 0 von 260; zwei mit 52 von 260).

Nicht gelaufen: `p = 17`, `(5, 3)` (Zeitlimit 25 min, erste Klasse unfertig).

## 5. Aufstieg des Fünfeck-Codes

**Lemma N (B).** Sei `C = C(H, S)` MDS wie in Satz T. Hängt man als weitere Spalte die Nummer der Nebenklasse von `U` an, so entsteht ein `(n+1, p^t, r+1)`-MDS-Code.

*Beweis.* Wörter derselben Nebenklasse haben Abstand `≥ r + 1`. Wörter verschiedener Nebenklassen haben Abstand `≥ r` und unterscheiden sich zusätzlich in der neuen Spalte. □

Beim Fünfeck-Code ist die Nummer `A + B`. Der Code `C_p⁺ = {(c, A(c) + B(c)) : c ∈ C_p}` ist ein nichtlinearer `(6, p³, 4)`-MDS-Code für jede Primzahl `p ≡ 1 (mod 5)`. Datei für `p = 11`: [`fuenfeck_plus_11.txt`](../../scripts/fernziel/p11_tripelzwang/fuenfeck_plus_11.txt) (SHA-256 `d89d720f…996c080`).

**Rechnung (B-r), `p = 11`.** Eine weitere Spalte zerlegt einen `(n, p³, n−2)`-Code in `p` Netze. `aufstieg.c` zählt als exakte Überdeckung alle Netze durch ein Wort, `zerlegung.py` alle Zerlegungen.

| Code | Netze im Code | weitere Spalten | Ergebnis |
|---|---|---|---|
| Fünfeck `(5, 11³, 3)` | 33 (13 durch 121 Wörter, darunter das Nullwort; 2 durch jedes andere) | **genau eine** | `C_11⁺`: 440 von 660 Tripeln zyklisch |
| `C_11⁺` `(6, 11³, 4)` | **0** | keine | Ende |

- Die 440 zyklischen Tripel von `C_11⁺` sind genau die erwarteten: 110 in den elf Ableitungen an der neuen Spalte (das sind die Nebenklassen von `U`, also lineare Netze) und 330 Tripel, die die neue Spalte enthalten. Die 220 alten Tripel bleiben nichtzyklisch.
- Für „keine siebte Spalte“ genügt ein Wort, durch das kein Netz geht. Ein eigener Algorithmus X in Python bestätigt die Zahlen 13, 2 und 0 an drei Wörtern je Code. Die Eindeutigkeit der sechsten Spalte beruht auf `aufstieg.c` allein.

**Lesart.**
- `K3(11, 5)` und `K3(11, 6)` sind falsch: Es gibt nichtlineare `(5, 11³, 3)`- und `(6, 11³, 4)`-Codes. In [Opus §3.3](P11_FOLGEN_OPUS.md) stand diese Stufe als offen. Fables Aufstiegsfrage `K3(11, 7)` bleibt offen.
- Der Übergang von fünf auf sechs Spalten erzwingt hier zyklische Tripel. Das ist ein Beispiel, kein Satz.
- `C_11⁺` widerspricht Nr. 343 und 348 nicht: Seine Ableitungen haben fünf Klassen, die Schwelle liegt bei sieben.

## 6. Rangzwang

Für ein `k`-Netz `N` der Ordnung `p` sei `rang(N)` der `F_p`-Rang der Wort-Symbol-Inzidenzmatrix (`p²` Zeilen, `kp` Spalten) und `V_0` der Raum der additiven Relationen `Σ_j f_j(c_j) = 0` modulo Konstanten. Es ist `rang(N) = k(p−1) + 1 − dim V_0` ([Astra §1](R4_MOORHOUSE_ASTRA.md)).

**Satz R (B, vermutlich bekannt).** `rang(N) ≤ (p² + k)/2`, und `≤ (p² + k − 1)/2` für `k ≡ 1 (mod p)`.

*Beweis.* Sei `W ⊆ F_p^{p²}` der Spaltenraum und `M` die Matrix. Über `F_p` ist `MᵀM = (J_k − I_k) ⊗ J_p`: Zwei Indikatoren verschiedener Klassen treffen sich in einem Punkt, zwei derselben Klasse in `p ≡ 0` oder keinem. Diese Matrix hat Rang `k`, für `k ≡ 1 (mod p)` Rang `k − 1`. Das Radikal `W ∩ W^⊥` hat also Kodimension `≤ k` in `W` und liegt in `W^⊥`. Es folgt `dim W − k ≤ p² − dim W`. □

Für `k = p + 1` ist das der bekannte Rang `(p² + p)/2` affiner Ebenen von Primzahlordnung. `rang.py` bestätigt die Schranke an `AG(2, 7)`, `AG(2, 11)` (alle `k`), dem 6-Netz aus Fables Satz 5 (Rang 54) und den Schnitten aus §3 und §5.

**Tabelle für `p = 11`:**

| `k` | frei `k(p−1)+1` | Schranke | erzwungene Relationen | desarguessch: Rang (Relationen) | Moorhouse ohne zyklisches Tripel | Luft |
|---|---|---|---|---|---|---|
| 6 | 61 | 63 | 0 | 51 (10) | ≥ 52 | 11 |
| 7 | 71 | 64 | **7** | 56 (15) | ≥ 57 | 7 |
| 8 | 81 | 64 | **17** | 60 (21) | ≥ 61 | 3 |
| 9 | 91 | 65 | **26** | 63 (28) | ≥ 64 | 1 |
| 10 | 101 | 65 | **36** | 65 (36) | ≥ 66 | −1 |
| 11 | 111 | 66 | **45** | 66 (45) | ≥ 67 | −1 |
| 12 | 121 | 66 | **55** | 66 (55) | ≥ 67 | −1 |

Die Spalte „Moorhouse“ ist die Folge seiner Vermutung `rang(N_k) − rang(N_{k−1}) ≥ p − k + 1`, begonnen bei einem nichtzyklischen 3-Netz vom Rang `3p − 2`: `rang(N_k) ≥ kp − C(k, 2) + 1`. „Luft“ ist Schranke minus diese Untergrenze.

**Folgerungen (B).**
1. Jeder Zweierschnitt des hypothetischen Codes (`k = 15 − t = 11, 10, 9, 8` Klassen) hat mindestens 45, 36, 26, 17 unabhängige additive Relationen. Jedes 7-Teilnetz hat mindestens 7. Nach Nr. 349 betrifft keine Relation nur drei Klassen.
2. Relationen auf genau vier Klassen ohne zyklisches Tripel gibt es: jeder Zweierschnitt des Fünfeck-Codes (§3). Satz R allein erzwingt also kein zyklisches Tripel.
3. Moorhouses Vermutung widerspricht Satz R für zyklenfreie Netze genau bei `(p − k)² < 2`, also `k ∈ {10, 11, 12}`. Das schließt `t = 4, 5` und ist der bekannte Schluss „Moorhouse ⇒ Ebene desarguessch“, hier ohne Bruck-Vervollständigung. Für `t = 6, 7` (`k = 9, 8`) bleibt Luft 1 und 3.
4. **Hinreichend für alle vier Zellen:** Jedes zyklenfreie 8-Netz der Ordnung 11 hat Rang `≥ 65`, gleichwertig höchstens 16 unabhängige Relationen. Satz R erzwingt 17. Jeder Zweierschnitt für `4 ≤ t ≤ 7` enthält ein solches 8-Netz.
5. Kalibrierung: Die Schwelle „erzwungene Relationen ab `k`“ liegt bei `k = 5, 7, 8` für `p = 7, 11, 13`. Bei 7 und 11 ist das die Schwelle aus Nr. 343 und 348. Bei 13 nicht: Dort liegt Nr. 343 bei 9, und es gibt ein nichtdesarguessches 8-Netz (Nr. 339). Die Übereinstimmung ist kein Gesetz.

**Zusatz für `t = 4` (B, Probe B-r).** Auf einem `OA(p⁴; 4, n, p)` sind die Funktionen von je zwei Koordinaten über `ℚ` unabhängig bis auf die offensichtlichen Relationen: Rang `1 + n(p−1) + C(n, 2)(p−1)²`. Über `F_p` ist die Gram-Matrix der Paar-Indikatoren die Disjunktheitsmatrix der 2-Mengen, tensoriert mit `J`. Derselbe Schluss wie in Satz R gibt den Rang `≤ (p⁴ + C(n, 2))/2`.

| `p` | `n = p + 1`: erzwungene Relationen | `n = p + 2`: erzwungene Relationen |
|---|---|---|
| 3 | 0 | 6 |
| 5 | 0 | 42 |
| 7 | 0 | 133 |
| 11 | 0 | **572** |

Bei Länge `p + 1` erzwingt die Schranke nichts, bei Länge `p + 2` rund `p³/2` Relationen. Probe am `OA(81; 4, 5, 3)` (Prüfsumme null): `F_3`-Rang 40 bei Schranke 45 und `ℚ`-Rang 51. Ein Widerspruch folgt daraus nicht; bei `p = 3` existiert das Array. Es ist die einzige hier gefundene Größe, die die Länge `p + 2` von `p + 1` unterscheidet.

## 7. Was das für die Frage heißt

**Kopplung benachbarter Zweierschnitte.** Der Fünfeck-Code koppelt alle 55 Zweierschnitte über fünf Spalten und hat kein zyklisches Tripel. Argumente, die nur Paare von 4-Netzen mit gemeinsamen Spalten oder nur fünf Spalten eines Dreierschnitts benutzen, können bei `p = 11` kein Tripel erzwingen. Das verschärft Satz K1 von `t + 1` auf `t + 2` Spalten, allerdings nur für `t = 3`.

**Dreierschnitt (Dots Hebel).** Ein Tripelzwang im Dreierschnitt muss mindestens sechs seiner Spalten gleichzeitig benutzen. Ob sechs genügen, ist `Z_3(11, 6)` und offen. Dafür spricht nur: Alle bekannten `(6, 11³, 4)`-Codes haben zyklische Tripel (linear; `C_11⁺`; die eine Erweiterung von `C_θ`, ebenfalls 440 von 660), und für Codes mit `p²` Translationen ist es bewiesen (Folgerung F). Das ist eine schmale Stütze (C).

**Schichtstruktur.** Für `t ≥ 4` wurde auf der Stufe `t + 2` kein Gegenmodell gefunden. In der Familie gibt es dort keines (Folgerung F). `Z_4(11, 6)` ist offen und gäbe mit Lemma 0 ebenfalls alle vier Zellen.

**Rang.** Die vielen Klassen erzwingen Struktur (Satz R), aber auf vier oder mehr Klassen. Für `t = 4, 5` ist die fehlende Aussage Moorhouses Vermutung, für `t = 6, 7` etwas Stärkeres (Folgerung 4).

**Kalibrierung `p = 5, 7`.** Dort ist die Familie leer, `C_θ` hat kein nichtlineares `θ`, und nach KKÖ ist alles linear. Der Tripelzwang setzt bei `p ≤ 7` schon bei fünf Spalten ein, bei `p = 11, 13` frühestens bei sechs.

**Was nicht gezeigt ist.**
- Kein Gegenmodell für `t ≥ 4` und keines mit sechs Spalten. Die Stufe des Gegenmodells ist genau: Dimension 3, fünf Spalten, Abstand 3.
- Folgerung F betrifft nur Codes mit `p^{t−1}` Translationen. Zyklenfreie `(5, 11³, 3)`-Codes ohne diese Symmetrie sind nicht klassifiziert.
- Die Suche nach `(5, p³, 3)`-Codes mit nur einer Translation der Ordnung `p` (exakte Überdeckung, `p²`-Mengen in `F_p⁴`) ist nicht gelaufen: Schon die Kalibrierung `p = 7` war nach 100 s unfertig, `p = 11` wurde nach 5 min abgebrochen. Das Programm liegt nicht bei.
- Literatur wurde nicht gesucht. Ob der Fünfeck-Code oder nichtlineare `(6, p³, 4)`-Codes über Primkörpern bekannt sind, ist offen.

---

# Teil 2: Drei weiterführende Punkte

| Nr. | Punkt | Art | Abbruchkriterium |
|---|---|---|---|
| 1 | **Stufe sechs: `Z_3(11, 6)`.** Ein zyklenfreier `(6, 11³, 4)`-Code hätte sechs zyklenfreie Punktierungen, keine davon äquivalent zum Fünfeck-Code (dessen einzige sechste Spalte gibt 440 zyklische Tripel). Zu klären ist also, ob es zyklenfreie `(5, 11³, 3)`-Codes außer dem Fünfeck-Code gibt und ob einer aufsteigt. Erster Schritt: Codes mit einer Translation der Ordnung 11 (zwei Fälle: Gewicht 5 und 4), als exakte Überdeckung mit Symmetriebrechung unter dem Normalisator, Kalibrierung `p = 7` (nur lineare erwartet). Jeder Fund wird mit `zerlegung.py` auf eine sechste Spalte geprüft. | Rechnung | Kalibrierung `p = 7` über 10 min: als Plan melden |
| 2 | **Rang zyklenfreier 8-Netze.** Zeige oder widerlege: Ein 8-Netz der Ordnung 11 ohne zyklisches Tripel hat höchstens 16 unabhängige additive Relationen (§6, Folgerung 4). Vorarbeit ohne neue Theorie: `V_0` mit Trägern für alle bekannten nichtdesarguesschen Netze der Ordnungen 7, 11, 13 ausrechnen (Evans/Pott Nr. 347, Zeugen aus Nr. 339 und 343) und prüfen, ob Relationen auf vier Klassen ohne zyklisches Tripel außerhalb der Fünfeck-Schnitte vorkommen. Für `t = 4` zusätzlich: den `F_11`-Rang der Paarfunktionen am linearen Code der Länge 12 ausrechnen und mit der Schranke 7359 bei Länge 13 vergleichen. | Theorie mit kleiner Rechnung | Rechnung zeigt zyklenfreies Netz mit Luft: Aussage in dieser Form aufgeben |
| 3 | **Gegenlese und Literatur.** Satz T, Lemma Q, Satz 5E und Satz R prüfen; `p = 13` und `(7, 3)` mit `gegenprobe.py` nachziehen; die Eindeutigkeit der sechsten Spalte mit einem zweiten Programm. Literatur: KKÖ (Klassen bei `q = 8`), Alderson–Bruen–Silverman, Ji–Yin (`OA(3, 5, v)`, `OA(3, 6, v)`) auf den Fünfeck-Code und auf nichtlineare `(6, p³, 4)`-Codes über Primkörpern; Moorhouse auf Satz R. | Gegenlese, ein anderes Modell | Fehler in §2 oder Fundstelle |

# Reproduktion

```
cd scripts/fernziel/p11_tripelzwang && sha256sum -c SHA256SUMS
./run_all.sh | diff - output.txt        # rund 150 s, ein Kern
```

Lauf-ID `P11-TRIPELZWANG`. Zielzelle: keine; gerechnet wurde an den Hilfscodes `(5, p³, 3)`, `(6, 11³, 4)`, `(6, 11⁴, 3)`. Hardware: Container, ein Kern (gcc 13.3 `-O2`, Python 3), kein Seed, keine Zufallswahl. Zwei bytegleiche Läufe. Durchsatz (`moves/sec`) entfällt: vollständige Aufzählungen, größte `nebenklassen.c` mit `3,4·10⁷` Knoten in 3,6 s (`p = 13`).

# HANDOVER

```
branch: claude/p11-tripelzwang
commit: siehe PR
target: Tripelzwang im hypothetischen (13, 11^t, 14-t)-Code, 4 <= t <= 7
ergebnis: kein Mechanismus. Gegenmodell: zyklenfreier (5, 11^3, 3)-Code (Fuenfeck-Code, 0/220 Tripel
  zyklisch; Familie fuer p = 1 mod 5). Familie mit p^(t-1) Translationen bei p = 11 vollstaendig:
  zyklenfrei nur (5,3); (6,3), (6,4) nur linear. Fuenfeck-Code hat genau eine 6. Spalte
  (nichtlinearer (6,11^3,4), 440/660 zyklisch), keine 7. Satz R: rang_p(k-Netz) <= (p^2+k)/2,
  ab k = 7 erzwungene Relationen; Moorhouse reicht nur fuer t = 4, 5. Offen: Z_3(11,6), Z_4(11,6)
live_record: keiner
run_log (letzte 3, unveraendert): P11-FOLGEN | LEMMA-Z-GLIED | GEGENLESE-F1-F2-348
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers.py 23/23;
  git diff main -- verifiers/ leer; kein Array unter results/
files: 13 neu (dieses Dokument; scripts/fernziel/p11_tripelzwang/: nebenklassen.c, aufstieg.c,
  familie.py, fuenfeck.py, gegenprobe.py, zerlegung.py, rang.py, run_all.sh, output.txt,
  fuenfeck_11.txt, fuenfeck_plus_11.txt, SHA256SUMS) / 0 geaendert / geschuetzte Pfade: leer
deviations: THEOREMS/RUN_LOG/STATUS/FERNZIEL/ANSAETZE nicht geaendert (Auftrag, entgegen AGENTS.md 2);
  keine Literatursuche; nicht gelaufen: p = 17 (25 min), Ein-Translations-Suche (p = 7 nach 100 s
  unfertig, p = 11 nach 5 min abgebrochen, Programm nicht beigelegt);
  Budget: Erstlaeufe ca. 40 min (davon ca. 32 min abgebrochene Laeufe), Repro 2 x 150 s
unverified: Satz T, Lemma Q, Satz 5E, Lemma N, Satz R, Lemma 0, Folgerung F (Reduktion): Handbeweise,
  nicht gegengelesen; p = 13 und (7,3): ein Programm; Eindeutigkeit der 6. Spalte: aufstieg.c allein;
  Z_3(11,6) gestuetzt nur durch bekannte Beispiele (C); KKÖ fuer p = 5, 7 zweite Hand; Neuheit offen
repro: cd scripts/fernziel/p11_tripelzwang && sha256sum -c SHA256SUMS && ./run_all.sh | diff - output.txt
  (output.txt SHA-256 86f6d2395cd2647d0496833a112e18e45e96cdc324daf9013edd847e3060ec96)
decision_question: Punkt 1 (Stufe sechs, Rechnung) vor Punkt 2 (Rang zyklenfreier 8-Netze, Theorie)?
  Vorhersage Punkt 1: kein zyklenfreier (6,11^3,4) mit 11-Symmetrie; Formel/Tabellenwert: entfaellt
  (keine CA-Zelle)
```
