# Kriterium B mit Naben: Spaltenwechsel, Nabenpreis, Kompression

**Ungeprüft · Belegart C · Claude Code (Opus) · 15.12.2026.** Basis `main` bei `f0518fb`. Handbeweise, dazu exakte Kontrollrechnungen an zwei echten Arrays und sechs kleinen Modellen (§7). Nicht gegengelesen.

**Lemma Z ist nicht bewiesen.** Die Naben lassen sich durch Wechsel der fixierten Spalte erfassen (Sätze N1–N3). Bewiesen ist damit: Die Masse, die Lemma N erzwingt, liegt im Mittel über die Spalten auf Kernen. Ausgenommen ist nur eine kleine Nabenmenge von `O(Cb)` Zeilen, die dann selbst die ganze Masse tragen muss. Danach bricht die Linie an einer zweiten Stelle, die nicht an den Naben liegt. Jede Fassung von Kriterium B als Kreis- oder Färbungsbedingung misst nur, wie viele Flächen eine Marke tragen. Masse auf schweren Flächen kommt dort höchstens mit Faktor `1/(q−1)` an (Satz N5). Die nabenbewusste Fassung (Kriterium B_N, §5) ist hinreichend für Lemma Z. Ihr Kern ist aber genau der Ausschluss schwerer Kernflächen mit mindestens `c√q` Punkten im Lochschnitt (Satz N6). Das ist der bekannte offene Bereich `√q ≲ L < q/2` aus Klasse (a) (Korollar Z(a)).


> **Korrekturen nach Gegenlese (ChatGPT, [Nachtrag 51](R3_TQ_ABNAHME_2_CLAUDE.md)):**
> - N1/N2: Bewiesen ist eine obere Schranke für den Mittelwert („im Mittel höchstens `2C + o(1)` Spalten Nabe“), keine Konzentration um `2C`.
> - N3: Punktweise gilt sogar `a(x) ≤ 2e(x)`, also liegt jede Zeile von `H_θ` in mehr als `θ(q+2)/4` Überschussflächen. Die in §3 genannten `Ω(q²)` anderen Zeilen je Nabe sind nur als Paarinzidenzen mit Vielfachheit nachgewiesen.
> - N6(a): (M) muss eine zulässige Farbe unter den *verborgenen* Farben einer geeigneten beobachteten Familie liefern; die beiden numerischen Zulässigkeitsschranken allein genügen nicht.
> - N6(b): Schwere Kernflächen sind notwendig, nicht hinreichend für das Scheitern von `F_M`. Mit der dritten Klassenbedingung aus #383 verschärft die Gegenlese die Schwelle linear: Für `q ≥ 32` liegt mindestens die Hälfte der Masse auf Flächen mit mehr als `μq/(33C)` Punkten **einer Farbe** (in der Anwendung `R = X_c ∪ X_{c′}`: Kernflächen). B nach [Gegenlese Nr. 211](R3_TQ_GEGENLESE_NR211_OPUS.md), Nachtrag 55.

## Ergebnistabelle

| Nr. (Vorschlag) | Aussage | Ergebnis | Belegart (Vorschlag) | Stelle |
|---|---|---|---|---|
| N1 | Symmetrisierung: Zeile `x` liegt im Kern `P_col` genau dann, wenn `col ∉ K*(x)`. Dabei ist `K*(x)` die Vereinigung der Träger `supp(x−y)` über Nachbarn im Abstand 2, bzw. `[n]` bei einem Nachbarn im Abstand 1. Also `Σ_col |S∖P_col| = Σ_x a(x) ≤ (q+2)(2q+2)d` mit `a(x) = |K*(x)|` | bewiesen, an 8 Arrays exakt geprüft | C | §1 |
| N2 | Spaltenwechsel: Für jede Überschussfläche `F` gilt `Σ_{col∉o(F)} κ_col(F) = Σ_{x∈F}(n − a(x))` (exakt). Summe der Schichtmassen über alle Spalten ist `q·Π`, `Π = Σ_F (ρ_Fγ_F − u_F)`. Kernmasse aller Spalten `Γ_ker ≥ Σ_F (κ(F)²/q − κ(F))_+` | bewiesen, an 8 Arrays exakt geprüft | C | §2 |
| N3 | Nabenpreis: `Γ_ker ≥ (1−θ)²q[(q−1)B − (q+1)d − (4/θ²)(Π₂(H_θ) + 2C(n,2)d)] − 2nC(n,2)d`. Hier ist `H_θ = {x : a(x) > θn/2}` mit `|H_θ| < 4(q+1)d/θ`. Im Fenster liegt also ein fester Anteil der Lemma-N-Masse auf Kernen, oder die `O(Cb/θ)` Nabenzeilen tragen selbst Paarmasse `Ω(θ²qB)` | bewiesen | C | §3 |
| N4 | Kriterium F (Färbungsform): `χ(R) = min` über Zweiteilungen von `max_o m_o` ersetzt `Λ(R)`. Es gilt `Λ ≤ χ`, also B ⇒ F, und F ⇒ Lemma Z mit dem Beweis aus #383 | bewiesen | C | §4 |
| N5 | Kompression: `2m_o ≤ Γ_o(X)+Γ_o(X′) ≤ 2q(q−1)m_o`. Aus Kernmasse allein folgt höchstens `max_o m_o ≥ (s_c+s_c′)/(2(q−1))`, also nie die Schwelle von B oder F. Mit vollen Schichten (Naben dabei) ist `m_o ≤ s_c+s_c′` für jedes Element: F wird zur Leerheit der Klasse | bewiesen, an 8 Arrays exakt geprüft | C | §4 |
| N6 | Kriterium B_N = (M) Kernmasse in einer Spalte + (F_M) Färbungsform auf massigen Kernpaaren; B_N ⇒ Lemma Z. (F_M) scheitert genau dann, wenn ein Klassenelement die Hälfte seiner Masse auf Flächen mit mehr als `√(μq/(33C))` Punkten einer Farbe trägt | Implikation und Reduktion bewiesen; B_N selbst offen | C (Implikation); offen (B_N) | §5 |
| — | Messung: An allen 8 Arrays ist die Kernmasse über alle Spalten 0, außer `CA(4250)` Spalte 2 (Anteil 0,0008). Jede Zeile ist entweder Kern für jede Spalte (`a = 0`) oder Nabe für fast alle (`a ≥ n−2`). Grund: Außerhalb des Fensters ist die Schranke für `H_θ` leer | Messung, kleine `q`, kein Fenster | Messung | §7 |
| — | Lemma Z, Kriterium B, Kriterium B_N | nicht erreicht | offen | §6 |

**Kernbefund.**
- Die Nabenlage aus Satz 4 (Nr. 137) ist ein Effekt der einen fixierten Spalte. Eine Zeile ist Nabe nur für die Spalten in `K*(x)`, im Fenster typisch für `O(C)` von `q+2` Spalten. Wer die Masse für jede Spalte auf Naben halten will, braucht eine Nabenmenge von höchstens `O(Cb)` Zeilen, die selbst `Ω(qB)` Paarmasse trägt (N3).
- Damit ist das Hindernis aber nicht beseitigt, nur verschoben. Kreispackung und Färbung zählen markierte Flächen, Lemma N erzwingt Paarmasse. Eine Fläche mit `u` Punkten trägt `u(u−1)` Masse und eine Marke. Im Fenster muss die Masse auf Flächen mit `u = Θ(q)` liegen (Lemma R). Darum fehlt in jeder Form der Faktor `q − 1` aus Satz 4(d), mit oder ohne Naben (N5).
- Die nabenbewusste Fassung B_N trägt genau so weit wie ein Ausschluss schwerer Kernflächen der Größe `≳ √q` im Lochschnitt (N6). Für `L² = o(q)` ist das in Klasse (a) schon bewiesen (Korollar Z(a)). Der Rest ist das offene Intervall `√q ≲ L < q/2`, nun innerhalb des Lochschnitts.

## 0. Bezeichnungen

Wie in [#379](R3_TQ_LOCHSCHNITT_CODEX.md), [#383](R3_TQ_LOCHSCHNITT_KREISE_CODEX.md) und [Kriterium B](claude/R3_TQ_KRITERIUM_B_FABLE.md): `q ≥ 3`, `n = q+2`, `B = q^q`, `b = q^{q−1}`. Neu ist nur, dass ich das Array **symmetrisch** in `[q]^n` betrachte.

- `S ⊂ [q]^n` ist ein CA der Stärke `q` als Menge, `|S| = B + d`. Stärke `q` bei `n = q+2` heißt genau: `S` trifft jede Koordinaten-2-Fläche von `[q]^n`. Es gibt `C(n,2)` Orientierungen mit je `B` Flächen. Für jede Orientierung gilt `Σ_F (u_F − 1) = d`, `u_F = |S∩F|`.
- `ρ_F, γ_F`: Zahl der besetzten Werte in den beiden freien Koordinaten von `F`. `Π(F) = ρ_Fγ_F − u_F`, `Π = Σ_F Π(F)` über alle Flächen aller Orientierungen.
- Nachbarn: `N₁(x)`, `N₂(x)` sind die Zeilen von `S` im Abstand 1 bzw. 2 von `x`. `K*(x) = [n]`, falls `N₁(x) ≠ ∅`, sonst `K*(x) = ⋃_{y∈N₂(x)} supp(x−y)`. `a(x) = |K*(x)|`.
- `e(x)` ist die Zahl der Überschussflächen (`u_F ≥ 2`), die `x` enthalten.
- Für eine Spalte `col`: Schichten `T_c ⊂ W = [q]^{q+1}`, Kern `P_col` und Kernschichten `X_c` wie bei Fable §0. `Γ_col(X_c) = Σ u(u−1)` über die Flächen von `W`.
- `κ_col(F)`: Zahl der Punkte von `F`, die zum Kern `P_col` gehören, für `col ∉ o(F)`. `κ(F) = Σ_{col∉o(F)} κ_col(F)`.
- Kernmasse aller Spalten: `Γ_ker = Σ_col Σ_c Γ_col(X_c)`.
- Fenster: `d ≤ CB/q²`, `C` fest, `q → ∞`.

## 1. Satz N1: Symmetrisierung des Kerns

**Satz N1.** Für jede Spalte `col` und jede Zeile `x ∈ S` gilt: `x` liegt im Kern `P_col` genau dann, wenn `col ∉ K*(x)`. Insbesondere

`Σ_col |S ∖ P_col| = Σ_{x∈S} a(x) ≤ (q+2)(2q+2)d.`

*Beweis.* Nach Definition (#379 §3) fehlt `x` genau dann in `P_col`, wenn der Punkt `x̄ = x` ohne `col` mehrfarbig ist oder eine seiner Achsengeraden in `W` einen weiteren Punkt von `A` trägt. Das erste heißt: Es gibt `y ∈ S` mit `supp(x−y) = {col}`. Das zweite heißt: Es gibt `y` mit `supp(x−y) ∖ {col} = {i}`. Zusammen: Es gibt `y ≠ x` mit `supp(x−y) ∈ {{col}, {i}, {col,i}}`. Hat `x` einen Nachbarn im Abstand 1, so gilt das für jede Spalte. Andernfalls gilt es genau für `col ∈ K*(x)`. Die Schranke folgt aus `|S| − |P_col| ≤ (2q+2)d` (#379, (2)) für jede der `q+2` Spalten. □

**Lesart.** „Nabe“ ist keine Eigenschaft einer Zeile, sondern eines Paares (Zeile, Spalte). Im Fenster ist die mittlere Zahl der Spalten, für die eine Zeile Nabe ist, höchstens `(q+2)(2q+2)d/B ≤ 2C + o(1)`.

## 2. Satz N2: Spaltenwechsel

**Satz N2.** (a) Für jede Fläche `F` mit `u_F ≥ 2` gilt `κ(F) = Σ_{x∈F} (n − a(x))`.

(b) `Σ_col Σ_c Γ_col(T_c) = q·Π` und `Γ_ker = Σ_F Σ_{col∉o(F)} κ_col(F)(κ_col(F) − 1) ≤ q·Π`.

(c) `Γ_ker ≥ Σ_{F: u_F≥2} (κ(F)²/q − κ(F))_+`.

*Beweis.* (a) Für `x ∈ F` gibt es `y ∈ F∖{x}` mit `supp(x−y) ⊆ o(F)`. Bei Abstand 1 ist `K*(x) = [n]`, bei Abstand 2 ist `o(F) ⊆ K*(x)`. Also liegt `col ∉ o(F)` genau für `n − a(x)` Spalten außerhalb `K*(x)`. Nach N1 ist das die Zahl der Spalten, für die `x` Kernpunkt ist.

(b) Eine Fläche von `W` der Orientierung `{i, j}` in der Schicht `c` ist dieselbe Punktmenge wie die Fläche von `[q]^n` der Orientierung `{i, j}` mit `x_col = c`. Also ist `Γ_col(T_c)` (Fable, Lemma 0) die Summe der `Π(F)` über die Flächen mit `col ∉ o(F)` und `x_col = c`. Jede Fläche wird für genau `q` Spalten gezählt. Für den Kern gilt dasselbe mit `κ_col(F)` statt `u_F`. Kernpunkte sind in ihren Zeilen und Spalten von `F` allein, daher ist der Beitrag `κ(κ−1)`. Mit `ρ = κ+ρ′`, `γ = κ+γ′`, `u = κ+u′` und `u′ ≤ ρ′γ′` folgt `κ(κ−1) ≤ Π(F)`.

(c) Cauchy–Schwarz über die `q` Spalten `col ∉ o(F)`, und jeder Summand ist nichtnegativ. □

**Lesart.** Masse auf einer Fläche, deren Punkte für die fixierte Spalte Naben sind, ist für eine andere Spalte Kernmasse. Das gilt nur dann nicht, wenn die Punkte von `F` für fast alle Spalten Naben sind, also großes `a(x)` haben.

## 3. Satz N3: Nabenpreis

Fixiere `θ ∈ (0, 3/4]`. Eine Überschussfläche heiße **nabenlastig**, wenn `Σ_{x∈F} a(x) > θ n u_F`, sonst **kernnah**. Setze `H_θ = {x ∈ S : a(x) > θn/2}` und `Π₂(H) = Σ_F |H∩F|(|H∩F| − 1)` (Paarmasse der Teilmenge `H`, über alle Flächen).

**Lemma N3a (symmetrisches Lemma N).** `(q−1)B − (q+1)d ≤ Π ≤ q·C(n,2)·d`.

*Beweis.* Wie Fable, Satz 4(a), nun in `[q]^n` ohne Löcher. Für `y ∉ S` sei `n(y)` die Zahl der Achsengeraden durch `y`, die `S` treffen. Dann ist `Π = Σ_{y∉S} C(n(y), 2)`. In Richtung `j` sind `|S| − ε_j` Geraden besetzt, mit `ε_j = Σ_ℓ (|S∩ℓ| − 1)_+ ≤ d`. Also `Σ_{y∉S} n(y) = n(q−1)|S| − qε`. Es gibt höchstens `q^n − |S|` Punkte mit `n(y) ≥ 1`. Mit `C(m,2) ≥ m − 1`:

`Π ≥ (q²+q−1)|S| − q²B − qnd = (q−1)B − (q+1)d.`

Die obere Schranke ist `Π(F) ≤ min(u,q)² − u ≤ q(u−1)`. □

**Satz N3.** Für jedes CA wie oben gilt `|H_θ| < 4(q+1)d/θ` und

`Γ_ker ≥ (1−θ)² q [ (q−1)B − (q+1)d − (4/θ²)(Π₂(H_θ) + 2C(n,2)d) ] − 2n·C(n,2)·d.`

*Beweis.* (i) Kernnahe Flächen. Für sie ist `κ(F) ≥ (1−θ)n u_F ≥ q/2`. Außerdem ist `κ(F) ≤ q u_F`, da `a ≥ 2` auf `F`. Die Funktion `κ²/q − κ` wächst ab `q/2`. Also `κ²/q − κ ≥ (1−θ)²n²u_F²/q − n u_F ≥ (1−θ)² q Π(F) − n u_F`. Summiere mit N2(c) und `Σ_{u_F≥2} u_F ≤ 2Σ_F(u_F−1) = 2C(n,2)d`.

(ii) Nabenlastige Flächen. Mit `h_F = |F ∩ H_θ|` gilt `θ n u_F < Σ a ≤ h_F n + (u_F − h_F)θn/2`, also `h_F > θu_F/2`. Daher `Π(F) ≤ u_F² < 4h_F²/θ²` und `Σ h_F² = Π₂(H_θ) + Σ h_F ≤ Π₂(H_θ) + 2C(n,2)d`. Die Größe von `H_θ` folgt aus N1: `|H_θ|·θn/2 < Σ a(x) ≤ (q+2)(2q+2)d`.

(iii) `Σ_{kernnah} Π(F) = Π − Σ_{nabenlastig} Π(F)`, und Lemma N3a. □

**Folgerung (Fenster).** Für `d ≤ CB/q²` ist `C(n,2)d ≤ (1+o(1))CB/2` und `|H_θ| ≤ (4C/θ + o(1))b`. Also gilt:

`Γ_ker ≥ (1−θ)² q(q−1)B − 4(1−θ)²(q/θ²)·Π₂(H_θ) − O(CqB/θ²).`

Zum Vergleich: Die gesamte Schichtmasse ist `q·Π ≥ q(q−1)B − O(qd)` (N2(b)), und `Γ_ker ≤ qΠ`. Für jedes feste `θ` gilt also eine der beiden Aussagen:

1. **Kernzweig.** Ein Anteil `≥ (1−θ)²/2` der Schichtmasse aller Spalten liegt auf Kernen. Insbesondere hat eine Spalte `col*` Kernmasse `Σ_c Γ_{col*}(X_c) ≥ (1−θ)²(q−1)qb/2 − O(Cqb/θ²)`.
2. **Nabenzweig.** Die Menge `H_θ` mit höchstens `(4C/θ)b` Zeilen, also einem Anteil `O(C/q)` des Arrays, trägt `Π₂(H_θ) ≥ θ²(q−1)B/8 − O(CB)`. Im Mittel liegt dann jede Zeile von `H_θ` in mindestens `θ³q/(32C)·(1−o(1))` Überschussflächen, zusammen mit `Ω(θ³q²/C)` anderen Zeilen von `H_θ`.

**Was die Nabenlage kostet.** Die Masse kann nur dann für jede Spalte auf Naben liegen, wenn sie auf einer Nabenmenge der Dichte `O(C/q)` sitzt, in der jede Zeile in `Ω(q)` Überschussflächen liegt. Das ist der genaue Preis. Ein Widerspruch ist er nicht: Paarmasse `Ω(qB)` auf `O(Cb)` Zeilen verlangt nach Zählung nur, dass `H_θ` Flächen mit `Ω(q/C)` eigenen Punkten enthält. Wegen `max_F h_F · Σ_F h_F ≥ Π₂` und `Σ h_F ≤ (1+o(1))CB` ist das erzwungen. Solche schweren Flächen braucht jedes Fensterarray ohnehin (Lemma R). Volle Flächen liefern den Nabenzweig sogar fast von selbst. Ist `F` voll (`q` Punkte in Permutationslage) und `col ∉ o(F)`, so enthält jede Ebene `x_col = c′ ≠ x_col(F)` des 3-Flachs `F × [q]_col` einen Punkt von `S`. Dieser teilt eine Koordinate mit einem Punkt von `F`, und jener wird Nabe für `col`.

## 4. Kriterium F und Kompression

Für unabhängiges `R ⊂ W` und eine Zerlegung `R = X ⊔ X′` sei `m_o(X, X′)` die Zahl der Flächen der Orientierung `o` mit mindestens zwei Punkten von `X` oder mindestens zwei von `X′`. Setze `χ(R) = min_{X⊔X′=R} max_o m_o(X, X′)`.

**Lemma F1.** `Λ(R) ≤ χ(R)`.

*Beweis.* Wie Satz 3(b) bei Fable, für eine beliebige Zerlegung. Jeder ungerade Kreis hat eine Kante innerhalb eines Teils, und deren Fläche ist markiert. Daher `Σ_D w_D ≤ Σ_o m_o·max_{F∈o} l_F ≤ max_o m_o`. □

**Kriterium F (Färbungsform).** Für jedes feste `C` und alle hinreichend großen `q` gelte für jede zulässige beobachtete Familie (#383 §1) und jedes `R ∈ 𝓡`: `χ(R) > 16Cb/q²`.

**Satz N4.** B ⇒ F ⇒ Lemma Z.

*Beweis.* B ⇒ F nach Lemma F1. F ⇒ Lemma Z: Ein Array im Fenster liefert nach #379 und #383 Satz 2 ein `R = X_c ∪ X_{c′} ∈ 𝓡` mit `s_c, s_{c′} ≤ 8Cb/q²`. Die Zerlegung `(X_c, X_{c′})` hat `m_o ≤ m_o(T_c) + m_o(T_{c′}) ≤ s_c + s_{c′} ≤ 16Cb/q²`, denn jede für `X_c` markierte Fläche ist für `T_c` markiert. Also `χ(R) ≤ 16Cb/q²`, Widerspruch. □

F ist schwächer als B und reicht trotzdem. Ein Beweis über F muss keine Kreisgewichte bauen. Er muss nur zeigen, dass jede Zweiteilung eines Klassenelements in einer Orientierung viele Flächen doppelt belegt.

**Satz N5 (Kompression).** (a) Für jede Zerlegung eines unabhängigen `R` und jede Orientierung gilt

`2m_o(X, X′) ≤ Γ_o(X) + Γ_o(X′) ≤ 2q(q−1)·m_o(X, X′),`

mit `Γ_o(X) = Σ_{F∈o} |X∩F|(|X∩F| − 1)`. Beide Seiten werden angenommen: links mit lauter Paaren, rechts mit vollen Flächen.

(b) Für die Kernzerlegung eines echten Arrays ist `Γ_o(X_c) ≤ q·s_c`. Eine untere Schranke für `max_o m_o`, die nur aus Kernmasse folgt, ist daher höchstens `(s_c + s_{c′})/(2(q−1))`. Sie bleibt um den Faktor `2(q−1)` unter der Schwelle von B und F.

(c) Nimmt man die Naben hinzu (volle Schichten `Y = T_c`, `Y′ = T_{c′}`, beide treffen jede 2-Fläche), so gilt für jedes solche Paar `m_o(Y, Y′) ≤ s_c + s_{c′}`. Eine Klasse aus vollen Schichtpaaren mit Überschuss `≤ 16Cb/q²` erfüllt die Färbungsschranke also für jedes Element. Kriterium F über volle Schichten ist gleichwertig mit der Leerheit der Klasse.

*Beweis.* (a) Eine markierte Fläche trägt mindestens 2 und, wegen Unabhängigkeit `|X∩F| ≤ q`, höchstens `2q(q−1)` zur Summe bei. Ist sie für beide Teile markiert, zählt sie in `m_o` einmal. (b) Kernpunkte einer Fläche stehen in verschiedenen Zeilen und Spalten, also `Γ_o(X_c) ≤ Σ_{F∈o} q(u_F(T_c) − 1)_+ ≤ q s_c`. Mit (a): `m_o ≥ (Γ_o(X_c)+Γ_o(X_{c′}))/(2q(q−1))`. (c) `m_o(Y) ≤ Σ_{F∈o}(u_F − 1) = s_c`. □

**Lesart.**
- Satz 4(d) bei Fable ist kein Nabeneffekt. Er gilt auch, wenn die ganze Masse auf Kernen liegt (Kernzweig von N3). Ursache ist, dass Kreise und Färbungen markierte Flächen zählen. Lemma N verlangt aber Paarmasse.
- Mit den Naben in der Klasse sagt der Kreis- oder Färbungsteil nichts mehr (N5(c)). Übrig bleibt die Frage, ob zwei kurze Schichten mit kleinem Überschuss in den Lochschnitt passen. Das ist nach Fable, Satz 1 die KV-H-Frage.
- Zwischen Kern und voller Schicht liegt jede Menge `X_c ⊆ R_c ⊆ T_c`. Auch für sie gilt `m_o ≤ s_c + s_{c′}`, denn markierte Flächen von `R_c` sind markierte Flächen von `T_c`. Eine Zwischenfassung entkommt N5(b) nur, wenn sie die Größe der markierten Flächen kontrolliert.

## 5. Kriterium B_N: die nabenbewusste Fassung und wohin sie führt

**Kriterium B_N.** Für feste `C` und `μ > 0` und alle großen `q`:

- **(M) Kernmasse.** In jedem Array im Fenster gibt es eine Spalte `col` und eine nach #383 Satz 2 zulässige Farbe `c` (`s_c ≤ 8Cb/q²`, `r_c ≤ 24Cb/q`) mit `Γ_col(X_c) ≥ μqb`.
- **(F_M) Färbungsform auf massigen Kernpaaren.** Für jede zulässige beobachtete Familie, jedes `R ∈ 𝓡` und jede Zerlegung `R = X ⊔ X′` mit `Γ(X) + Γ(X′) ≥ μqb` gilt `max_o m_o(X, X′) > 16Cb/q²`.

**Satz N6.** (a) B_N ⇒ Lemma Z.

(b) (F_M) verletzt ⇔ es gibt ein Klassenelement mit einer Zerlegung, Masse `≥ μqb` und `max_o m_o ≤ 16Cb/q²`. In jedem solchen Fall liegt mindestens die Hälfte der Masse auf Flächen mit mehr als `L = √(μq/(33C))` Punkten eines Teils.

(c) Ohne die Teilfarbenbedingung reduziert sich (M) nach Satz N3 auf den Ausschluss des Nabenzweigs, `Π₂(H_θ) ≤ θ²(q−1)B/16`. Offen ist dabei, ob die Kernmasse auf zulässige Farben fällt.

*Beweis.* (a) Nach (M) wähle `col`, `c` und eine zweite zulässige Farbe `c′`. Für `col` gelten #379 und #383 Satz 2, also `R = X_c ∪ X_{c′} ∈ 𝓡`. Die Zerlegung hat Masse `≥ μqb` und nach Satz N4 `max_o m_o ≤ 16Cb/q²`. Das widerspricht (F_M).

(b) Aus `max_o m_o ≤ T = 16Cb/q²` folgt `Σ_o m_o ≤ C(q+1,2)T ≤ 8C(1+1/q)b`. Eine markierte Fläche mit höchstens `L` Punkten je Teil trägt höchstens `2L(L−1)`. Masse auf solchen Flächen ist also `≤ 16C(1+1/q)L²b ≤ μqb/2` für `L² ≤ μq/(33C)`.

(c) Nach N3 mit `θ` fest: Ist `Π₂(H_θ) ≤ θ²(q−1)B/16`, so ist `Γ_ker ≥ (1−θ)²q(q−1)B/2 − O(CqB)`. Eine Spalte trägt `≥ Γ_ker/(q+2)`. Die nicht zulässigen Farben tragen nach Lemma 0 zusammen höchstens `q·C(q+1,2)·Σ_{c unzul.} s_c`. Dieser Term ist von derselben Ordnung `Cq²b` wie die Kernmasse. Er ist nur für kleine `C` beherrscht, da jede Schicht `s_c ≥ (2−o(1))b/q²` hat. □

**Wohin das führt.** (F_M) scheitert nur über schwere Kernflächen der Größe `≳ √q` innerhalb des Lochschnitts. Gerade dort beginnt die offene Lücke von Klasse (a): Korollar Z(a) gibt Lemma Z für `L² = o(q)`, Satz A′ behandelt volle Flächen, offen ist `√q ≲ L < q/2` (THEOREMS, Korollar Z(a)). Die Lochschnitt-Linie mit Naben landet also auf derselben Frage wie Lemma R und Klasse (a). Neu ist, dass die Frage nun für **unabhängige** Kernmengen im Lochschnitt gestellt ist. Diese sind nach N1 in fast allen Spalten Kern, und für sie entfallen Kollisionen auf Geraden.

## 6. Bruchstelle, Einschätzung, nächste Schritte

**Wo es bricht.**
1. Die Naben sind über den Spaltenwechsel erfassbar (N1–N3). Offen bleibt der Nabenzweig: Masse `Ω(qB)` auf einer Zeilenmenge der Dichte `O(C/q)`.
2. Kreise und Färbungen verlieren an schweren Flächen den Faktor `q − 1` (N5). Das trifft Kern- und Nabenfassung gleich.
3. Mit Naben in der Klasse wird F zur Leerheitsfrage (N5(c)), also zur KV-H-Frage (Fable, Satz 1).
4. B_N trägt genau dann, wenn schwere Kernflächen (`≳ √q` Punkte) im Lochschnitt ausgeschlossen sind (N6(b)).

**Einschätzung.** Ein sauberes Argument, dass keine nabenbewusste Fassung tragen kann, habe ich nicht. N5 zeigt nur: Jede Fassung, die ihre untere Schranke allein aus erzwungener Masse zieht, scheitert, mit oder ohne Naben. Eine tragende Fassung muss die Größe der Flächen kontrollieren, auf denen die Masse liegt. Damit ist sie nicht leichter als der offene Teil von Klasse (a).

**Turán-Strategie (Nachtrag auf Hinweis von Justus).** Palomar `PALOMAR-2026-12-13-000010` arbeitet laut [LITERATURE](../LITERATURE.md) §5 zweistufig. Erst werden bestimmte lokale Muster als selten nachgewiesen, dann gibt ein exaktes Zertifikat die übrigen Fälle. Die Arbeit selbst habe ich nicht gelesen, nur den Eintrag. Kriterium B_N hat schon diese Form:

- Die seltenen Muster sind Nabenzeilen mit großem `a(x)` (N3) und Kernflächen mit mehr als `√(μq/(33C))` Punkten einer Farbe (N6(b)).
- Der Rest braucht kein Zertifikat, er folgt durch Zählung: Ohne diese Muster gilt (F_M) automatisch (N6(b)).
- Die ganze Last liegt also auf Stufe 1. Dort fehlt die Voraussetzung, die den Turán-Beweis trägt. Die Muster haben keine feste Größe: Flächen mit `≳ √q` Punkten, Zeilen in `Ω(q)` Überschussflächen. Ein endliches Zertifikat (LP oder SAT über Muster fester Größe) sieht sie nicht.
- Selten nach Anzahl sind die Nabenzeilen schon (N3: Dichte `O(C/q)`). Gebraucht wird Seltenheit nach Masse, und Lemma N verlangt gerade, dass schwere Flächen fast die ganze Masse tragen (Lemma R).
- Eine Fassung mit Mustern fester Größe, also lokale Zählungen in `r`-Flachs mit festem `r`, ist die Schubfach-Hierarchie. Jede feste Stufe gibt dort nur eine Konstante (Nr. 147).

Ich habe die Übertragung deshalb nicht weiter verfolgt. Sinnvoll wäre sie nur mit einem Muster fester Größe, dessen Seltenheit die Masse auf schweren Flächen begrenzt. Ein solches Muster kenne ich nicht.

**Nächste Schritte, nach erwartetem Ertrag.**
1. **Nabenzweig ausschließen.** Paarmasse `Ω(qB)` auf `O(Cb)` Zeilen verlangt Zeilen in `Ω(q)` Überschussflächen. Zu prüfen ist, ob Satz A′ (große 3-Würfel) oder Lemma K für solche Mengen greift.
2. **Schwere Kernflächen im Lochschnitt.** Eine Kernfläche mit `u` Punkten einer verborgenen Farbe zwingt die anderen `q−1` Farben in `F` auf ein `(q−u)×(q−u)`-Teilgitter, also auf Naben (Nachtrag 18, Einordnung). Diese Naben liegen auf Geraden mit beobachteten Farben. Zu prüfen ist, ob das die beobachteten Schichten in `Y` sichtbar belastet.
3. **Bedingung „zulässige Farbe“ in (M).** Die Verteilung der Kernmasse auf Farben mit kleinem `s_c` (N6(c)).

## 7. Kontrollrechnung

Code: [`scripts/fernziel/kriterium_b_naben/naben_check.py`](../../scripts/fernziel/kriterium_b_naben/naben_check.py) und [`sa_small.py`](../../scripts/fernziel/kriterium_b_naben/sa_small.py), Python 3, nur Standardbibliothek. `naben_check.py` ist ganzzahlig und ohne Zufall. `sa_small.py` erzeugt mit festem Seed kleine Modellarrays (simuliertes Abkühlen auf ungetroffene 2-Flächen). Rohausgaben unter [`out/`](../../scripts/fernziel/kriterium_b_naben/out/).

| Feld | Wert |
|---|---|
| Datum / Phase | 15.12.2026, Fernziel R3/R4 |
| Lauf-ID | `KRITERIUM-B-NABEN` |
| Zielzelle | `CA(N; q, q+2, q)`; Eingaben `CA(328;4,6,4)`, `CA(4250;5,7,5)` (gelesen) und Modelle `CA(33/34/36/40;3,5,3)`, `CA(380/417;4,6,4)` |
| Modus | exakte Prüfung von N1, N2(a–c), Lemma N3a, N5(a, c) per `assert`, alle Spalten; Modelle per SA (Kosten = ungetroffene Flächen) |
| Parameter, Seed | SA: Seed 1, `T₀ = 0,6` linear fallend, 4·10⁵ Züge (`q = 3`), 3·10⁶ Züge (`q = 4`) |
| Hardware | Cloud-Container, 1 Thread |
| Laufzeit | `./run_all.sh` 39 s gesamt (Prüfung `q = 5` 2 s) |
| Durchsatz | SA etwa 1,4·10⁵ Züge/s (`q = 4`) |
| Bestwert | Modelle ohne Tabellenanspruch (`CA(33;3,5,3)` erreicht den bekannten Wert, `q = 4` weit über 328; `N = 340`, `360` nicht erreicht) |
| Belegart | Kontrollrechnung zu Handbeweisen, C; Strukturmessung |

```bash
cd scripts/fernziel/kriterium_b_naben
./run_all.sh
```

Prüfung der Modelle mit `verifiers/ca_verify` (Exit 0 für alle sechs; nur Modellmaterial, nicht unter `results/`).

SHA-256:

```text
a93e71607b057dad6be13bf8b13852417d815e4bd43f329ea31d671598d9b4d5  naben_check.py
63fb934f01b4cb1a85390460f88b3fd173075005128a5745ddf7c2539988737f  sa_small.py
ab27af73a7e62476c05e4692b3067a680c8d4adade2558a122196f378e0a5c9d  run_all.sh
6b23f7e2b73f0199f515cd875d831a60de15a67e0eb92983ca61c158691cfe11  out/q4_CA_328.txt
afe7ddc408f022abfc2f14c2d3f93d44048f93b6c1c1d9f224d7f35cc05d1bb9  out/q5_CA_4250.txt
5799a63f1d40702fc875cf35f3f972cb8fd9cf524adcbb4918b854ba129c785d  out/modelle_q3.txt
34754a3deaa06d6badb64e211e01735cc96450eca7a34caf05d7ae3f113725c7  out/modelle_q4.txt
b9d18b99b54aede1278ba76089e57f977042557f5d20682810f3dcf4c287576c  out/sa_log.txt
```

**Befund.**

| Array | `d/q^{q−2}` | Verteilung `a(x)` (Wert, Zeilen) | `Γ_ker` | Kernanteil `Γ_ker/(qΠ)` | `Π` / Untergrenze N3a | volle Flächen |
|---|---|---|---|---|---|---|
| `CA(328;4,6,4)` | 4,5 | (0, 70), (6, 258) | 0 | 0 | 2463 / 1728 | 0 |
| `CA(4250;5,7,5)` | 9 | (5, 125), (6, 1000), (7, 3125) | 250 | 0,0008 | 59250 / 45125 | 0 |
| `CA(33;3,5,3)` Modell | 2 | (0, 3), (4, 30) | 0 | 0 | 120 / 120 | 0 |
| `CA(34;3,5,3)` Modell | 2,33 | (0, 2), (2, 1), (4, 26), (5, 5) | 0 | 0 | 127 / 125 | 0 |
| `CA(36;3,5,3)` Modell | 3 | (0, 2), (2, 1), (3, 2), (4, 2), (5, 29) | 0 | 0 | 192 / 150 | 8 |
| `CA(40;3,5,3)` Modell | 4,33 | (4, 4), (5, 36) | 0 | 0 | 238 / 185 | 2 |
| `CA(380;4,6,4)` Modell | 7,75 | (4, 2), (5, 19), (6, 359) | 0 | 0 | 3915 / 3020 | 4 |
| `CA(417;4,6,4)` Modell | 10,06 | (4, 1), (5, 9), (6, 407) | 0 | 0 | 4818 / 3495 | 7 |

- In allen Arrays liegt die ganze Paarmasse auf nabenlastigen Flächen (`θ = 1/2` und `3/4`). Zeilen außerhalb aller Überschussflächen haben `a = 0`.
- **Zweiteilung.** Jede Zeile ist Kern für jede Spalte oder Nabe für (fast) jede Spalte. In `CA(328)` sind die 70 Zeilen mit `a = 0` ein Abstand-3-Code der Länge 6, die übrigen 258 sind Naben für alle Spalten.
- **Warum.** Außerhalb des Fensters ist `4(q+1)d/θ` größer als `|S|` (bei `CA(328)`, `θ = 1/2`: 2880 gegen 328). Die Schranke für `H_θ` aus N3 ist dort leer, und jede Zeile darf Nabe sein. Im Fenster (`C` fest, `q → ∞`) hat eine typische Zeile `a(x) = O(C)`. Den Nabenzweig kann man daher an rechenbaren `q` nicht beobachten. Die Messung zeigt nur, dass alle bekannten kleinen Arrays in ihm liegen.
- `CA(33;3,5,3)`: Gleichheit in N3a (`Π = 120`).
- Volle Flächen (Modelle) bestehen nur aus Zeilen mit `a = n`, wie in §3 vorhergesagt.
- Färbungsform: In jeder Spalte und für jedes Farbpaar ist `max_o m_o(X_c, X_{c′}) ≤ max_o m_o(T_c, T_{c′}) ≤ s_c + s_{c′}`. Der Kernwert ist 0, außer in `CA(4250)` Spalte 2 (50). Kompression N5(a) gilt in jeder Orientierung.
- Verifier unverändert: `sha256sum -c verifiers/SHA256SUMS` 3/3, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.

## 8. Was auf Argument statt Rechnung beruht

- Sätze N1–N6: Handbeweise. Die Rechnung prüft die exakten Identitäten (N1, N2) und die Ungleichungen (N3a, N5) an kleinen Arrays, nicht die Asymptotik.
- N3 und die Folgerung im Fenster: nur von Hand. An den Arrays ist der Kernzweig leer (Kernanteil 0), geprüft ist dort nur die Identität, aus der N3 folgt.
- Die Lesart in §3, dass volle Flächen den Nabenzweig fast von selbst liefern: Skizze. Nicht gezeigt ist, dass jeder Punkt einer vollen Fläche für jede Spalte Nabe wird.
- N6(c): Die Absorption der Kernmasse durch Farben mit großem `s_c` ist nicht ausgeschlossen. (M) folgt aus dem Ausschluss des Nabenzweigs nur mit dieser Lücke.
- Die Einordnung in die offene Lücke `√q ≲ L < q/2` von Klasse (a) ist eine Einordnung. Korollar Z(a) gilt für echte Arrays der Klasse (a), nicht für Kernmengen im Lochschnitt.

## Offene Punkte

| Nr. | Punkt | Stand | Nächster Schritt |
|---|---|---|---|
| 1 | Nabenzweig: Paarmasse `Π₂(H_θ) = Ω(θ²qB)` auf `|H_θ| = O(Cb/θ)` Zeilen ausschließen | offen | Satz A′ / Lemma K auf Mengen mit `e(x) = Ω(q)` anwenden |
| 2 | (F_M): schwere Kernflächen (`≳ √(μq/C)` Punkte) im Lochschnitt ausschließen | offen | Belastung der beobachteten Schichten durch die erzwungenen Naben (§6, Schritt 2) |
| 3 | (M) ohne Lücke: Kernmasse auf zulässigen Farben | offen | Verteilung der Masse nach `s_c` |
| 4 | Gegenlese N1–N6 | offen | Kreuzmodell (ChatGPT) |
| 5 | Kriterium B, Kriterium B_N, Lemma Z | offen | — |
