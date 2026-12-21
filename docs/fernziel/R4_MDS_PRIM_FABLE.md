# R4: Die nichtlineare MDS-Vermutung für Primzahlen über `q = 9` hinaus

21.12.2026 · MDS-PRIM · Fable, Stufe high · Basis `60316c3` · Branch `claude/mds-prim-fable` · Handbeweise und kleine Rechnungen, **nicht gegengelesen (C)**. Kontrollcode: [`scripts/fernziel/mds_prim_fable/`](../../scripts/fernziel/mds_prim_fable/) mit `SHA256SUMS` und `output.txt`. Literaturangaben sind in §2.9 nach Lesestand markiert. Neuheit ist nicht geprüft.

| Ergebnis | Belegart | Bereich |
|---|---|---|
| **Satz 1 (Hebung).** Sind alle Schichten eines MDS-Codes der Dimension `t ≥ 4` linear, so ist der Code linear. | bewiesen (§2.2) | Alphabet `p` prim, Abstand `≥ 2` |
| **Satz 2 (Reduktion auf Dimension 3).** Die nichtlineare MDS-Vermutung für `p` folgt aus einer Aussage über Codes `(m, p³, m−2)_p` und aus Ball 2012. | bewiesen (§2.3), benutzt Ball 2012 | `p` prim |
| **Satz 3 (ein desarguesscher Schnitt genügt).** Gilt `R(p, d+2)`, so ist jeder Code `(n, p^t, d)_p` mit einem desarguesschen Zweierschnitt linear, also `n ≤ p+1`. | bewiesen (§2.4), benutzt Lovász–Schrijver und Ball | `p` prim, `d ≥ 4` |
| **Satz 4 (Büschelreinheit).** `R(p, m)` gilt, sobald alle `m`-Bögen auf Kegelschnitten liegen und `(p+2−m)² + 1 < p`. | bewiesen (§2.5), benutzt Segre | `p` prim |
| `R(11, m)` für `m ≥ 9`, `R(13, m)` für `m ≥ 11`: jeder solche Code mit desarguesscher Ableitung ist linear. | gerechnet (§2.6); `m = p−1` mit zwei Programmen, `m = p−2` mit einem | außerhalb von Segres Bereich |
| **Satz 5 (Sperre).** Es gibt nichtdesarguessche Netze der Ordnung `p` mit `(p+1)/2` Klassen. Ab `(p+1)/2` desarguesschen Klassen ist ein Netz starr. | bewiesen (§2.7), benutzt Lovász–Schrijver | `p ≥ 7` prim |

## 1. Einschätzung

- **Die gesuchte Reduktion gibt es, aber sie führt eine Dimension höher als gedacht.** Für Primzahlen folgt die Vermutung aus einer Aussage über die dreidimensionalen Codes `(m, p³, m−2)_p`, also über Laguerre-artige Kreisgeometrien mit `m` Erzeugenden. Netze allein reichen nicht.
- **Der Weg ist: ein desarguessches Netz ⇒ dreidimensionale Schnitte linear ⇒ Code linear ⇒ Ball.** Der mittlere Schritt (Satz 1) ist neu im Projekt und braucht nur, dass `p` prim ist. Er ersetzt Segres Abzählung aus Satz A′ dort, wo Bögen nicht mehr auf Kegelschnitten liegen.
- **In der unteren Hälfte des Streifens trägt das.** Dort ist die Netzannahme sinnvoll, und der erste Schritt lässt sich für festes `p` ausrechnen. Für `q = 11` und `q = 13` kommen so `t = 6, 7` dazu, bedingt auf eine Netzaussage (§3).
- **In der oberen Hälfte muss die Reduktion auf Netze scheitern.** Für `t ≥ (p+7)/2` haben die Zweierschnitte höchstens `(p+1)/2` Klassen, und solche Netze gibt es nichtdesarguessch (Satz 5). Dort bleibt nur die Frage, ob diese Netze zu dreidimensionalen Codes aufsteigen.
- **Unbedingt neu ist für die Vermutung selbst nichts.** Unbedingt sind Satz 1, die Klassifikationen `R(11, ·)`, `R(13, ·)` und die Sperre. Jede Aussage zu `q = 11, 13` hängt an einer offenen Netzfrage, schon die Eindeutigkeit der Ebene ist dort offen.

## 2. Ergebnisse

### 2.1 Begriffe

Durchweg ist `C ⊆ Σ^n` ein MDS-Code `(n, q^t, d)_q` mit `d = n−t+1`, gleichwertig ein `OA(q^t; t, n, q)` mit Index 1.

- **Schicht:** `{c ∈ C : c_j = s}` ohne die Spalte `j`, ein Code `(n−1, q^{t−1}, d)_q`.
- **`j`-Schnitt:** `t−j` Spalten festgehalten, ein Code `(d+j−1, q^j, d)_q`. Der Zweierschnitt ist ein Netz der Ordnung `q` mit `d+1` Klassen. Der Dreierschnitt hat Länge `d+2`.
- **Linear** heißt: Es gibt Bijektionen `σ_j: Σ → F_q`, unter denen `C` ein affiner Unterraum von `F_q^n` wird.
- **Desarguessch** heißt ein Zweierschnitt `N` auf der Spaltenmenge `P`, wenn es eine Injektion `P → F_q` und Bijektionen der Alphabete gibt, unter denen `N` aus allen Funktionen `x ↦ mx + k` besteht (Annahme (D′) aus [`R4_MDS_MOONSHOT_FABLE.md`](R4_MDS_MOONSHOT_FABLE.md) §3.4). Die **Ableitung** eines dreidimensionalen Codes im Punkt `(i, a)` ist sein Zweierschnitt `{c : c_i = a}`.
- **`N(p, k)`:** Jedes Netz der Ordnung `p` mit `k` Klassen ist Teilnetz von `AG(2, p)`.
- **`R(p, m)`:** Jeder Code `(m, p³, m−2)_p` mit mindestens einer desarguesschen Ableitung ist linear.
- **`K3(p, m)`:** Jeder Code `(m, p³, m−2)_p` ist linear.

`K3(p, p+1)` sagt: Jede Laguerre-Ebene der Ordnung `p` ist miquelsch. `R(p, p+1)` ist für ungerades `p` der Satz von Chen–Kaerlein.

### 2.2 Satz 1: Linearität steigt auf (bewiesen)

**Lemma S (Starrheit).** Seien `A, B ⊆ F_p^m` affine MDS-Codes der Dimension `k ≥ 2` mit `m > k`, `p` prim. Bilden Bijektionen `ρ_j: F_p → F_p` (eine je Spalte) `A` auf `B` ab, so ist jedes `ρ_j` affin.

*Beweis.* Nach Verschieben ist `0 ∈ A`, `0 ∈ B` und `ρ_j(0) = 0`. Sei `I` eine Informationsmenge und `j ∉ I`. In `A` gilt `x_j = Σ_{i∈I} a_i x_i`, in `B` gilt `y_j = Σ b_i y_i`, alle `a_i, b_i ≠ 0` (MDS). Also `ρ_j(Σ a_i x_i) = Σ b_i ρ_i(x_i)` für alle `x ∈ F_p^I`. Mit nur einem `x_i ≠ 0` folgt `ρ_j(a_i x_i) = b_i ρ_i(x_i)`. Mit zwei freien Einträgen folgt `ρ_j(u+v) = ρ_j(u) + ρ_j(v)`. Über dem Primkörper ist `ρ_j` damit linear, und `ρ_i(x) = b_i^{-1} ρ_j(a_i x)` ebenfalls. Jede Spalte liegt in einer Informationsmenge und außerhalb einer anderen. `□`

Das Argument steht für additive Codes schon in der [Literaturwache zu Nr. 324/325](LITERATURWACHE_324_325_CHATGPT.md) §4.1.

**Satz 1 (Hebung).** Sei `p` prim, `t ≥ 4`, `d ≥ 2`, und `C` ein Code `(n, p^t, d)_p`. Ist jede Schicht von `C` in den Spalten 1, 2, 3 linear, so ist `C` linear.

*Beweis.* Seien `X_s`, `Y_u`, `Y′_v` die Schichten zu den Spalten 1, 2, 3, je mit eigenen Koordinaten `σ^{(s)}`, `τ^{(u)}`, `τ′^{(v)}`.

1. *Gemeinsame Koordinaten.* `X_s ∩ Y_u` ist auf den Spalten `3, …, n` in beiden Koordinatensystemen ein affiner MDS-Code der Dimension `t−2 ≥ 2` und der Länge `n−2 > t−2`. Nach Lemma S unterscheiden sich `σ^{(s)}_j` und `τ^{(u)}_j` für `j ≥ 3` um eine affine Abbildung, und zwar für alle `s, u`. Also sind alle `σ^{(s)}_j` untereinander affin verwandt. Dasselbe mit den Paaren (1, 3) und (2, 3) erfasst die Spalten 2 und 1. Es gibt somit Bijektionen `σ_1, …, σ_n`, unter denen jede Schicht der Spalten 1, 2, 3 ein affiner Unterraum von `F_p^n` ist.
2. *Gemeinsame Richtung.* Seien `D_s`, `E_u` die Richtungsräume von `X_s`, `Y_u`. `X_s ∩ Y_u` hat `p^{t−2}` Wörter und die Richtung `D_s ∩ E_u`. Diese hat Dimension `t−2` und liegt in `D_s ∩ {x_2 = 0}`, das dieselbe Dimension hat. Also `D_s ∩ {x_2 = 0} = E_u ∩ {x_1 = 0}` für alle `s, u`, und die linke Seite hängt nicht von `s` ab. Ebenso hängt `D_s ∩ {x_3 = 0}` nicht von `s` ab. Die beiden Räume sind verschieden (ihr Schnitt hat Dimension `t−3`) und spannen `D_s` auf. Also `D_s = D` für alle `s`, ebenso `E_u = E`.
3. *Abschluss.* `dim(D + E) = 2(t−1) − (t−2) = t`. Für `c ∈ C` liegen `c + D` und `c + E` in `C`, also auch `c + D + E`. Das sind `p^t` Wörter, also `C = c + D + E`. `□`

**Folgerung 1.** Sei `p` prim, `t ≥ 3`, `d ≥ 2`. Sind alle Dreierschnitte eines Codes `(n, p^t, d)_p` linear, so ist er linear. (Induktion nach `t`: Die Schichten haben dieselben Dreierschnitte.)

Für Primzahlpotenzen `q = p^h` gibt derselbe Beweis nur additive Koordinaten: Der Code ist dann zu einem `F_p`-linearen Code äquivalent (Skizze, nicht ausgeschrieben). Für `t = 3` ist Satz 1 falsch, etwa bei lateinischen Würfeln.

**Abgleich mit den Rechnungen.** In den Ketten zu `q = 7` sind alle Klassen linear. Bei `q = 9` hat jede nichtlineare Klasse der Stufen 4 und 5 einen nichtlinearen Vorgänger ([`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md) §3, [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md) §3). Das passt zur additiven Fassung, prüft sie aber nicht, weil dort nur eine Schicht je Klasse genannt ist.

### 2.3 Satz 2: Reduktion auf Dimension 3 (bewiesen, benutzt Ball 2012)

**Satz 2.** Sei `p` prim und `4 ≤ t ≤ p−2`. Gilt `K3(p, p+5−t)`, so gibt es kein `OA(p^t; t, p+2, p)` mit Index 1. Allgemeiner: Gilt `K3(p, d+2)`, so ist jeder Code `(n, p^t, d)_p` mit `t ≥ 3` linear und hat Länge `n ≤ p+1`, falls `t ≤ p`.

*Beweis.* Die Dreierschnitte haben die Parameter `(d+2, p³, d)` und sind nach `K3` linear. Folgerung 1 macht den Code linear. Ein linearer MDS-Code der Dimension `t ≤ p` über `F_p` hat Länge höchstens `p+1` (Ball 2012). `□`

Die nichtlineare MDS-Vermutung für eine Primzahl `p` folgt also aus `K3(p, m)` für `7 ≤ m ≤ p+1`. Das ist die Aussage von Kokkala–Krotov–Östergård für `q = 5, 7` (alle Codes mit `t ≥ 3`, `d ≥ 3` linear), eingeschränkt auf Dimension 3 und `d ≥ 5`. Die Ränder `t = 3`, `t = p−1` und `t ≥ p` sind durch Bush und Bespalov erledigt.

`K3(p, m)` zerfällt in zwei Teile:
- **Netzteil:** Jeder Code `(m, p³, m−2)_p` hat eine desarguessche Ableitung. Das folgt aus `N(p, m−1)`.
- **Geometrieteil:** `R(p, m)`.

### 2.4 Satz 3: Ein desarguesscher Schnitt genügt (bewiesen)

Sei `C′` ein Code `(m, q³, m−2)_q` mit desarguesscher Ableitung `N` im Punkt `(i, a)`, und `P` die Menge der übrigen `m−1` Spalten, eingebettet in `F_q`. `V` sei der Fernpunkt der Senkrechten. `Γ_V` sei die Gruppe der Abbildungen `(x, y) ↦ (x, λy + mx + k)` mit `λ ≠ 0`, Ordnung `(q−1)q²`. Das sind die Zentralkollineationen mit Zentrum `V`.

**Lemma B (Bogenmodell).** Für `c ∈ C′ ∖ N` ist der Graph von `c` über `P` zusammen mit `V` ein `m`-Bogen. `Γ_V` wirkt frei auf solchen Graphbögen. `C′` ist auf `P` genau dann linear, wenn `C′ ∖ N` eine Bahn von `Γ_V` ist.

*Beweis.* Drei Graphpunkte auf einer nicht senkrechten Geraden gäben drei Übereinstimmungen von `c` mit einem Wort aus `N`. Eine Zentralkollineation, die einen Bogen mit `V` und drei weiteren Punkten festhält, fixiert jede Gerade durch `V` und damit drei nicht kollineare Punkte außerhalb von `V`, ist also die Identität. Ist `C′|_P` linear, so ist es `N ⊕ F_q·k` für einen Bogen `k`, und `C′ ∖ N = Γ_V·k`. Die Umkehrung ist klar. `□`

**Büschel.** Für zwei Punkte `(x_1, y_1)`, `(x_2, y_2)` in verschiedenen Spalten von `P` besteht das Büschel aus den `q` Wörtern von `C′` durch beide Punkte: der Geraden `ℓ` aus `N` und `q−1` Bögen. Über jeder weiteren Spalte nehmen sie jeden Wert genau einmal an. Das Büschel heißt **rein**, wenn es die Form `{ℓ + λ(k − ℓ) : λ ∈ F_q}` hat, also eine Bahn der Homologien mit Zentrum `V` und Achse `ℓ` ist. **Reinheit für `(q, P)`** heißt: Jede Auswahl von `q−1` Graphbögen durch zwei Punkte, die die übrigen Punkte disjunkt überdeckt, ist rein. Das ist eine endliche Bedingung, die nicht vom Code abhängt.

**Lemma C (Reinheit ⇒ eine Bahn).** Gilt Reinheit für `(q, P)` und `|P| ≥ 5`, so ist `C′ ∖ N` eine Bahn von `Γ_V`.

*Beweis.* Zwei Wörter aus `C′ ∖ N` mit zwei gemeinsamen Punkten liegen in einem Büschel, also in einer Bahn. Seien `c, c″` beliebig. Wähle `p_1, p_2` auf `c` und `p_3` auf `c″` in einer dritten Spalte, nicht auf der Geraden `p_1p_2`. Das Wort `c′` durch `p_1, p_2, p_3` liegt nicht in `N` und teilt zwei Punkte mit `c`. Wähle `p_4` auf `c″` in einer vierten Spalte, nicht auf der Geraden `p_1p_3`. Das Wort durch `p_1, p_3, p_4` teilt zwei Punkte mit `c′` und zwei mit `c″`. Die Wahlen gehen für `|P| ≥ 5`, weil eine Gerade `c″` höchstens zweimal trifft. Alle Wörter liegen also in einer Bahn, und diese hat genau `|C′ ∖ N|` Elemente. `□`

**Lemma D (Fasern).** Sei `q = p` prim, `C′|_P = N ⊕ F_p·k` und `p + 2 − |P| < (p+3)/2`. Dann sind die Schichten `{c : c_i = b}` genau die Nebenklassen `N + λk`. Also ist `C′` linear.

*Beweis.* Sei `F` eine Schicht, `p²` Wörter mit paarweise höchstens einer Übereinstimmung auf `P`. Halte einen Punkt `(x_1, y_1)` fest. Die Wörter von `N ⊕ F_p·k` durch ihn bilden eine affine Ebene mit Koordinaten `(λ, m)`. Zwei von ihnen stimmen an einer Stelle `x ≠ x_1` genau dann überein, wenn ihre Differenz die Steigung `−κ(x)` hat, mit `κ(x) = (k(x) − k(x_1))/(x − x_1)`. `κ` ist auf `P ∖ {x_1}` injektiv, weil `k` ein Bogen ist. Die `p` Wörter von `F` durch den Punkt bestimmen also keine der `|P|−1` Richtungen `−κ(x)` und damit höchstens `p + 2 − |P|` Richtungen. Nach Lovász–Schrijver bilden sie eine Gerade. `F` trifft somit jede Ebene `{w : w(x_1) = y_1}` in einer Geraden, für jede Spalte `x_1`. Geraden zu verschiedenen Spalten treffen sich in genau einem Punkt. Nimm je eine Gerade zu zwei Spalten durch ein Wort `w`; sie spannen eine Ebene `Π` auf. Von den `p` Geraden einer dritten Spalte treffen `p−1` die beiden in verschiedenen Punkten und liegen in `Π`. Jede Gerade der ersten Spalte trifft `Π` dann in zwei Punkten. Also `F = Π`. `F` ist disjunkt zu `N` und damit parallel. `□`

**Satz 3.** Sei `p ≥ 7` prim, `t ≥ 3`, `4 ≤ d` mit `p + 1 − d < (p+3)/2`, und es gelte `R(p, d+2)`. Hat ein Code `(n, p^t, d)_p` einen desarguesschen Zweierschnitt, so ist er linear, alle seine Zweierschnitte sind desarguessch, und `n ≤ p+1` für `t ≤ p`.

*Beweis.* Zwei Zweierschnitte heißen benachbart, wenn sie in einem gemeinsamen Dreierschnitt liegen. Ein Dreierschnitt mit einer desarguesschen Ableitung ist nach `R` linear, also sind alle seine Ableitungen desarguessch. Von einem Zweierschnitt zu jedem anderen kommt man durch Schritte, die den Wert in einer festen Spalte ändern oder eine feste Spalte gegen eine freie tauschen. Beide bleiben in einem Dreierschnitt. Also sind alle Dreierschnitte linear, und Folgerung 1 mit Ball schließt. `□`

**Kontraposition.** Ist `R(p, p+5−t)` bekannt, so enthält ein Gegenbeispiel zur Vermutung bei `(t, p+2, p)` kein einziges desarguessches Netz als Zweierschnitt. Das verallgemeinert Korollar A3 des Moonshots von `t = 4` auf alle `t`, für die `R` gilt.

### 2.5 Satz 4: Reinheit im Bereich von Segre (bewiesen)

Sei `r = q + 1 − |P|` die Zahl der Geraden durch `V` ohne Graphpunkt: die Ferngerade und die Senkrechten über `Z = F_q ∖ P`.

**Satz 4.** Sei `q` ungerade, `|P| ≥ 5`, jeder `(|P|+1)`-Bogen von `PG(2, q)` liege auf einem Kegelschnitt, und `r² + 1 < q`. Dann gilt Reinheit für `(q, P)`.

*Beweis.* Ein Kegelschnitt durch `V` hat die Gleichung `y·L(x) = Q(x)` mit `deg Q ≤ 2`. `L` beschreibt die Tangente in `V`: `L = 1` (Ferngerade) oder `L = x − z` mit `z ∈ Z`. Das sind `r` Möglichkeiten. Im Büschel durch `(x_1, 0)`, `(x_2, 0)` hat jeder Bogen die Form `λ(x−x_1)(x−x_2)/L(x)`. Sei `Λ_L` die Menge der `λ` zu `L`. Für jedes `x ∈ P′ = P ∖ {x_1, x_2}` bilden die Werte `λ/L(x)` eine Zerlegung von `F_q^×`. Für jeden nichttrivialen Charakter `χ` von `F_q^×` folgt

`Σ_L a_L · χ̄(L(x)) = 0` für alle `x ∈ P′`, mit `a_L = Σ_{λ∈Λ_L} χ(λ)`.

Die `r` Funktionen `x ↦ χ̄(L(x))` sind auf `P′` linear unabhängig: Ihre Gram-Matrix hat die Diagonale `|P′| = q − 1 − r`. Über ganz `F_q` ist `Σ_x χ̄(x−z) χ(x−z′) = −1` für `z ≠ z′` und `Σ_x χ(x−z) = 0`. Beim Einschränken auf `P′` fallen höchstens `r` Terme vom Betrag 1 weg, jeder Eintrag außerhalb der Diagonale hat also Betrag höchstens `r`. Für `q − 1 − r > (r−1)r` ist die Matrix diagonaldominant. Also `a_L(χ) = 0` für alle `L` und alle `χ ≠ 1`. Dann ist jedes `Λ_L` leer oder ganz `F_q^×`, und wegen `Σ|Λ_L| = q−1` ist genau eines nicht leer. `□`

**Folgerung 4.** Für Primzahlen `p` gilt `R(p, m)`, sobald `m > m′(2, p)` (zweitgrößter vollständiger Bogen) und `(p+2−m)² + 1 < p`. Insbesondere:
- `R(p, p+1)` für `p ≥ 5` (Chen–Kaerlein, hier über Segre);
- `R(p, p)` für `p ≥ 7` (jeder `p`-Bogen liegt auf einem Kegelschnitt; vermutlich Steinke 2000, nicht geprüft);
- `R(p, p−1)` für `p ≥ 17`, falls dort jeder `(p−1)`-Bogen auf einem Kegelschnitt liegt (aus dem Gedächtnis: vollständige `(q−1)`-Bögen gibt es bei ungeradem `q` nur für `q ≤ 13`).

Für großes `p` begrenzt die Bedingung `r < √(p−1)` den Bereich, nicht Segre. Sie ist nicht scharf: In §2.6 gilt Reinheit bei `p = 13`, `r = 4` in 18 von 29 Klassen.

### 2.6 `R(p, m)` außerhalb von Segres Bereich (gerechnet)

Bei `q = 11, 13` gibt es vollständige `(q−1)`-Bögen. Die Abzählung aus Satz A′ versagt dort knapp: Über `|P| = q−2` Spalten gibt es genau vier Bahnen von Graphbögen (drei aus Kegelschnitten, eine aus dem vollständigen Bogen), und ein Code mit `t = 6` braucht `t − 2 = 4` verschiedene.

Zwei Programme, beide nur Standardbibliothek:
- [`pencil.c`](../../scripts/fernziel/mds_prim_fable/pencil.c) prüft Reinheit: je Klasse von `(P, {x_1, x_2})` unter `PGL(2, q)` alle Graphbögen durch `(x_1, 0)`, `(x_2, 0)` und alle exakten Überdeckungen (DLX). Rein genau dann, wenn Überdeckungen = Bögen/(q−1).
- [`global.c`](../../scripts/fernziel/mds_prim_fable/global.c) klassifiziert direkt: Zeilen sind alle Graphbögen über `P`, Spalten alle nichtkollinearen Punkttripel. Die linearen Lösungen sind genau die Bahnen von `Γ_V`. `R` gilt auf `P` genau dann, wenn Lösungen = Bahnen.

| `q` | `|P|` | `r` | Bahnen | Reinheit (`pencil.c`) | alle Codes linear (`global.c`) | ergibt |
|---|---|---|---|---|---|---|
| 7 | 7, 6 | 1, 2 | 1, 2 | rein | ja | Kontrolle |
| 7 | 5 | 3 | 7 | **unrein** (3 von 3 Klassen) | ja (7 Lösungen) | Kontrolle: KKÖ, `(6, 7³, 4)` linear |
| 11 | 11, 10 | 1, 2 | 1, 2 | rein | ja | `R(11, 12)`, `R(11, 11)` (Segre) |
| 11 | 9 | 3 | 4 | rein (8 Klassen) | ja | **`R(11, 10)`** |
| 11 | 8 | 4 | 32 | unrein (16 von 16) | ja (2 Klassen von `P`, je 32 Lösungen) | **`R(11, 9)`** |
| 11 | 7 | 5 | – | – | nicht gelaufen (Zeitlimit 40 min, erste Klasse unfertig) | `R(11, 8)` offen |
| 13 | 13, 12 | 1, 2 | 1, 2 | rein | ja | `R(13, 14)`, `R(13, 13)` (Segre) |
| 13 | 11 | 3 | 4 | rein (12 Klassen) | ja | **`R(13, 12)`** |
| 13 | 10 | 4 | 8 | 18 rein, 11 unrein | ja (3 Klassen von `P`, je 8 Lösungen) | **`R(13, 11)`** |
| 13 | 9 | 5 | – | – | nicht gelaufen (Zeitlimit 40 min, erste Klasse unfertig) | `R(13, 10)` offen |

Lesart:
- Für `r = 3` stimmen beide Programme überein, dazu das Zweitprogramm `check.py` Teil 1 bei `q = 11`. Mit Lemma C und D ist das ein Beweis von `R(11, 10)` und `R(13, 12)`.
- Für `r = 4` trägt allein `global.c`. Es klassifiziert `C′|_P`; die Spalte `i` liefert Lemma D (`r + 1 < (p+3)/2`, erfüllt). **Ein Programm, keine Gegenlese.**
- Reinheit ist hinreichend, nicht notwendig: Bei `q = 7`, `|P| = 5` und `q = 11`, `|P| = 8` gibt es unreine Büschel, aber keinen nichtlinearen Code.

Kontrollen ([`check.py`](../../scripts/fernziel/mds_prim_fable/check.py), [`output.txt`](../../scripts/fernziel/mds_prim_fable/output.txt)):

| Teil | Was geprüft wird | Ergebnis |
|---|---|---|
| 1 | Reinheit mit eigenem Aufzähler und eigener Überdeckungssuche, `q = 7` (`r = 2, 3`), `q = 11` (`r = 2, 3`) | gleiche Zahlen wie `pencil.c` |
| 2 | Bahnen der Graphbögen, Anteil auf Kegelschnitten | `q = 11`, `|P| = 9`: 4840 Bögen = 4 Bahnen, 3 davon Kegelschnitte |
| 3 | Gram-Matrix aus Satz 4 für `q = 11, …, 29`, je 20 zufällige `P` | Diagonaldominanz hält, kleinster Überschuss ≥ `q − 1 − r²` |
| 4 | Netze aus Satz 5 für `p = 7, …, 23` | Netzaxiom, Grad `(p+1)/2`, Richtungszahl `(p+3)/2` |
| 5 | Lemma S an Stichproben | kein Gegenbeispiel (schwache Probe: zufällige Permutationen) |

Laufzeit: `run_all.sh` 173 s auf einem Kern (Intel Xeon 2,1 GHz, gcc -O2, Python 3), zwei bytegleiche Läufe. Die beiden abgebrochenen Läufe (`r = 5`) stehen nicht in `output.txt`.

Nicht gerechnet: Satz 1 an einem nichttrivialen Beispiel, die Kette oberhalb von Dimension 3, und `R` für Netze mit weniger Klassen.

### 2.7 Satz 5: Wo die Reduktion auf Netze scheitern muss (bewiesen)

**Lemma LS (Starrheit von Netzen).** Sei `p` prim und `𝒩` ein Netz der Ordnung `p`, das ein Teilnetz von `AG(2, p)` mit mindestens `(p+1)/2` Klassen enthält. Dann ist `𝒩` ein Teilnetz desselben `AG(2, p)`.

*Beweis.* Eine Gerade einer weiteren Klasse ist eine Menge von `p` Punkten, die keine der Richtungen des Teilnetzes bestimmt, also höchstens `(p+1)/2` Richtungen. Nach Lovász–Schrijver ist sie eine Gerade. `□`

Insbesondere folgt `N(p, k+1)` aus `N(p, k)` für `k ≥ (p+1)/2`.

**Satz 5.** Für jede Primzahl `p ≥ 7` gibt es ein Netz der Ordnung `p` mit `(p+1)/2` Klassen, das kein Teilnetz von `AG(2, p)` ist. Also ist `N(p, k)` für `k ≤ (p+1)/2` falsch.

*Beweis.* Wähle `A ≠ B` in `F_p ∖ {0, 1}` so, dass `AB` und `(A−1)(B−1)` Quadrate sind, und setze `θ(x) = Ax` für Quadrate `x`, `θ(x) = Bx` sonst. Dann sind `θ` und `θ − id` Bijektionen. Sei `𝒞` die Menge der `c ∉ {0, 1, A, B}`, für die `(A−c)(B−c)` ein Quadrat ist. Aus `Σ_c χ((c−A)(c−B)) = −1` für den quadratischen Charakter folgt `|𝒞| = (p−7)/2`. Die Klassen `x = const`, `y = const`, `y = x + const`, `y = θ(x) + const` und `y = cx + const` für `c ∈ 𝒞` bilden ein Netz mit `(p+1)/2` Klassen. Die ersten drei Klassen bilden das Dreinetz der zyklischen Gruppe. Jede Einbettung in `AG(2, p)` lässt sich auf ihm zur Identität normieren, weil die Autotopismen von `Z_p` affin sind und `PGL(2, p)` dreifach transitiv ist. Dann müsste der Graph von `θ` eine Gerade sein. Für `p = 7` ist `[A, B] = [3, 5]`. Für `p ≥ 11` gibt es zu festem `A` mindestens `(p−5)/4 > 1` Werte `B ∉ {0, 1}` mit beiden Quadratbedingungen (dieselbe Art Charaktersumme), also einen mit `B ≠ A`. `□`

Der Graph von `θ` bestimmt genau `(p+3)/2` Richtungen, die Schranke in Lemma LS ist also scharf.

**Folge für den Streifen.** Der Zweierschnitt eines Codes `(p+2, p^t, p+3−t)` hat `p+4−t` Klassen.
- `t ≤ (p+5)/2`: `N(p, p+4−t)` ist eine sinnvolle, offene Aussage. Sie ist stärker als die Eindeutigkeit der Ebene, außer bei kleiner Defizienz (Bruck: Defizienz `δ` mit `p > ½(δ−1)⁴ + (δ−1)³ + (δ−1)² + 3(δ−1)/2`).
- `t ≥ (p+7)/2`: `N` ist falsch. Eine Reduktion „alle Netze dieser Größe sind desarguessch“ gibt es nicht. Es bleibt die **Aufstiegsfrage**: Ist jedes Netz der Ordnung `p`, das Zweierschnitt eines Codes `(m, p³, m−2)_p` mit `m ≥ 7` ist, desarguessch? Für `p = 7` ja (KKÖ), obwohl es nichtdesarguessche Paare von MOLS(7) gibt. Für `q = 9` nein (Hall, dual Hall, ein maximales Netz steigen auf, Nr. 325, 330).

### 2.8 Vermutungen und Skizzen

- **V1 (Vermutung).** `R(p, m)` gilt für alle Primzahlen `p ≥ 7` und alle `m ≥ (p+5)/2`. Stütze: alle gerechneten Fälle; die Schwelle ist die von Lovász–Schrijver. Ein Beweis über Rédei-Polynome statt Segre wäre der natürliche Weg; ich habe keinen.
- **V2 (Frage, keine Vermutung).** Gilt `K3(p, m)` für alle Primzahlen `p` und `m ≥ 7`? Das wäre mit Satz 2 die ganze Vermutung für Primzahlen. Gegenbeispiele kämen aus nichtdesarguesschen Netzen kleiner Klassenzahl, etwa denen aus Satz 5.
- **Skizze: Primzahlpotenzen.** Satz 1 gibt additive Codes; für `q = 9` schlösse Ball–Gamboa–Lavrauw an. Lemma D und Lemma LS brauchen Primkörper. Für `q = p^h` sind beide falsch (Unterkörper, Baer-Teilebenen), und die Rechnungen zu `q = 9` zeigen nichtlineare Codes der Länge `q+1`. Eine Fassung für `q = p²` bräuchte die Klassifikation der Netze mit wenigen Richtungen (Blokhuis–Ball–Brouwer–Storme–Szőnyi).
- **Skizze: Satz A′ ohne Segre.** Für `t = 6`, `q = 11, 13` trifft die Abzählung genau (4 Bahnen, 4 gebraucht). Ein Code müsste alle vier Bahnen als Typen benutzen. Ob schon zwei Typen unverträglich sind, habe ich nicht gerechnet; Satz 3 macht es entbehrlich.

### 2.9 Quellenlage

| Quelle | benutzt für | Lesestand |
|---|---|---|
| Ball 2012 (MDS-Vermutung für Primkörper, `k ≤ p`) | Satz 2, 3 | Auftragstext, nicht gelesen |
| Lovász–Schrijver 1981 (eine `p`-Menge in `AG(2, p)`, keine Gerade, bestimmt mindestens `(p+3)/2` Richtungen; Rédei) | Lemma D, Lemma LS | Gedächtnis, Standardsatz |
| Segre 1955 | Satz 4 | Gedächtnis |
| zweitgrößte vollständige Bögen `m′(2, q)` für kleine `q` | Folgerung 4, dritter Punkt | Gedächtnis; für `q = 11, 13` durch Teil 2 und `pencil.c` bestätigt |
| Bruck 1963 | §2.7, §3 | geprüft in der Literaturwache 324/325 §6 |
| Kokkala–Krotov–Östergård 2015 | Kontrolle `q = 7` | zweite Hand (Auftrag, Opus-Berichte) |
| Chen–Kaerlein 1973, Steinke 2000 | Einordnung von `R(p, p+1)`, `R(p, p)` | zweite Hand; Steinke 2000 nicht gelesen |
| quadratische Orthomorphismen (Evans) | Satz 5 | Gedächtnis; Beweis hier vollständig |
| Alderson–Bruen–Silverman 2007 | mögliche Vorwegnahme von Satz 1 oder 3 (Rédei, „long non-linear MDS codes“) | **nicht gelesen** |

## 3. Was für `q = 11, 13` folgt

Unbedingt folgt für die Vermutung nichts Neues. Bedingt:

| `q` | `t` | Klassen des Zweierschnitts | Aussage | Voraussetzung |
|---|---|---|---|---|
| 11 | 4, 5 | 11, 10 | kein Code (Moonshot, Korollar A′) | Ebene der Ordnung 11 eindeutig |
| 11 | 6 | 9 | kein Code | **`N(11, 9)`**, oder: der Code hat einen desarguesschen Zweierschnitt |
| 11 | 7 | 8 | kein Code | **`N(11, 8)`** (ein Programm) |
| 11 | 8 | 7 | offen | `N(11, 7)` und `R(11, 8)` (nicht gelaufen) |
| 11 | 9 | 6 | offen | `N(11, 6)` ist falsch (Satz 5); nötig wäre `K3(11, 7)` |
| 11 | 10 | – | kein Code (Bespalov 2022) | – |
| 13 | 4, 5 | 13, 12 | kein Code (Moonshot) | Ebene der Ordnung 13 eindeutig |
| 13 | 6 | 11 | kein Code | **`N(13, 11)`** |
| 13 | 7 | 10 | kein Code | **`N(13, 10)`** (ein Programm) |
| 13 | 8 | 9 | offen | `N(13, 9)` und `R(13, 10)` (nicht gelaufen) |
| 13 | 9 | 8 | offen | `N(13, 8)` und `R(13, 9)` |
| 13 | 10, 11 | 7, 6 | offen | `N` ist falsch; nötig wäre `K3(13, 7)`, `K3(13, 8)` |
| 13 | 12 | – | kein Code (Bespalov 2022) | – |

- Die Netzaussagen `N(11, 9)`, `N(13, 11)` (Defizienz 3) folgen **nicht** aus der Eindeutigkeit der Ebene, weil Brucks Schranke `p > 23` verlangt. Nach Lemma LS genügt aber: Jedes solche Netz enthält 6 bzw. 7 Klassen, die desarguessch liegen.
- In jeder Zeile mit `R` gilt die stärkere Form aus Satz 3: Ein Gegenbeispiel hätte **keinen** desarguesschen Zweierschnitt, und jeder Code dieser Parameter mit einem solchen Schnitt ist linear. Das gilt auch für kürzere Codes: Bei `q = 11` ist jeder Code `(n, 11^t, d)` mit `d ≥ 7` und einem desarguesschen Zweierschnitt linear.
- Als CA-Schranken, bedingt wie in der Tabelle: `CAN(6, 13, 11) ≥ 11⁶ + 1`, `CAN(7, 13, 11) ≥ 11⁷ + 1`, `CAN(6, 15, 13) ≥ 13⁶ + 1`, `CAN(7, 15, 13) ≥ 13⁷ + 1`.
- Für Primzahlen `p ≥ 29` gibt die Eindeutigkeit der Ebene mit Bruck weiterhin nur `t ≲ (2p)^{1/4} + 4`. Dort gewinnt der neue Weg nichts gegenüber Satz A′, weil in diesem Bereich Segre gilt. Der Gewinn liegt im Bereich `(2p)^{1/4} ≲ t ≤ (p+5)/2`, und dort ist er bedingt auf `N` und `R`.

## 4. Nächste Aufträge

| Nr. | Auftrag | Art | Abbruchkriterium |
|---|---|---|---|
| 1 | **Gegenlese und Literatur.** Satz 1, Lemma C, Lemma D prüfen. `global.c` für `r ≥ 4` mit eigenem Programm nachrechnen (Vorhersage: `q = 11`, `|P| = 8`: 2 Klassen mit je 32 Lösungen; `q = 13`, `|P| = 10`: 3 Klassen mit je 8). Alderson–Bruen–Silverman 2007 und Steinke 2000 im Volltext auf Satz 1, Satz 3 und `R(p, p)` durchsehen. | Theorie und Rechnung, ein anderes Modell | Fehler in §2.2 oder Fundstelle für Satz 1 |
| 2 | **`R(p, m)` bis zur Schwelle.** `global.c` (oder die Kette aus `mds_q9_t7` ab der desarguesschen Spezies) für `q = 11`, `|P| = 7, 6` und `q = 13`, `|P| = 9, 8, 7`; danach `q = 17, 19`. Hier liefen `|P| = 7` bzw. `9` 40 min ohne Ergebnis; nötig ist Symmetrie unter `Γ_V` und dem Stabilisator von `P`. Klärt V1 und zeigt, ob unterhalb von `(p+3)/2` nichtlineare Codes mit desarguesscher Ableitung auftreten. | Rechnung, Stunden | Nichtlineare Lösung gefunden: melden, V1 ist dann dort falsch |
| 3 | **Aufstiegsfrage an den Netzen aus Satz 5.** Für `p = 11` das Netz mit 6 Klassen (`[A, B] = [2, 6]`, `𝒞 = {7, 8}`) und seine Teilnetze: Gibt es einen Code `(7, 11³, 5)_11` mit dieser Ableitung? Das ist die Stufe 2 → 3 der Opus-Kette für eine einzige Spezies. Ein Treffer wäre ein nichtlinearer MDS-Code über einem Primkörper mit `t = 3`, `d = 5` und widerlegte `K3(11, 7)`. Kein Treffer stützt V2. | Rechnung | Zeitlimit: „nicht gelaufen“ |

## HANDOVER

```
branch: claude/mds-prim-fable
commit: siehe PR
target: OA(p^t; t, p+2, p), p prim, Reduktion auf Netze und Dimension 3
ergebnis: Satz 1-5 (C, Handbeweise); R(11,m) fuer m >= 9, R(13,m) fuer m >= 11 gerechnet;
  q = 11, 13: t = 6, 7 bedingt auf N(p, p+4-t); kein unbedingtes neues MDS-Ergebnis
live_record: keiner
run_log (letzte 3, unveraendert): LIT-320-321 | MDS-GEGENLESE-320-322 | MDS-Q9-REST
gate_status: verifiers SHA 3/3 OK, git diff main -- verifiers/ leer; kein Array
files: neu docs/fernziel/R4_MDS_PRIM_FABLE.md, scripts/fernziel/mds_prim_fable/ / geaendert keine / geschuetzte Pfade: leer
deviations: THEOREMS/RUN_LOG/STATUS/FERNZIEL/ANSAETZE/INDEX nicht geaendert (Auftrag);
  global.c fuer r >= 4 ohne Zweitprogramm
unverified: Neuheit (Alderson-Bruen-Silverman 2007 ungelesen); Lesestand der Quellen in 2.9;
  m'(2,p) fuer p >= 17 aus dem Gedaechtnis
repro: cd scripts/fernziel/mds_prim_fable && ./run_all.sh | diff -u output.txt - ; sha256sum -c SHA256SUMS
decision_question: Auftrag 1 (Gegenlese, Literatur) vor Auftrag 2/3?
```
