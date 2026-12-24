Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Bedingung (KD): Lochform, Flächenschranke, Markierungsfreiheit

24.12.2026 · Claude Code (Anthropic) · Lesestand `main @ 026776d` (nach #726) · Theorieauftrag, keine Gegenlese, kein Lean. Ausgangspunkt: [(FC₀)](LEMMA_Z_FC0.md) (Nachtrag 235: F4, F4a, F4b, (KD), Budget), [Nabenreich](LEMMA_Z_NABENREICH_FABLE.md) (Nr. 371: N14, N18, N19), Nr. 139, 141, 302–307, 366, 370; Dots Hinweis aus dem [Gunuganti-Piloten](R3_TQ_GUNUGANTI_PILOT_DOT.md) §5 (Nachtrag 237). Prüfer: [`scripts/fernziel/lemma_z_kd/`](../../scripts/fernziel/lemma_z_kd/).

## Teil 1. Ergebnis und Urteil

**(KD) ist nicht bewiesen und lässt sich nicht auf eine Aussage über die Lage von `K` zurückführen: Für jedes einzelne Fensterarray ist (KD) gleichwertig zu „`S` enthält keinen Code mit `(1−ε)q^q` Wörtern“ (Satz M). Neu sind eine exakte Lochform des Würfeldefekts, eine Verschärfung von Lemma E, mit der die Schwelle in (KD) verdoppelt werden darf, und ein Muldenprofil, das alle bekannten Zählungen einschließlich der neuen Identitäten erfüllt. Bei `q = 3, 4, 5` sitzt der Überschuss in keiner gefundenen Konstruktion nennenswert in `K`-armen Würfeln.**

1. **Lochform (H).** Für jede Fläche `F` ist die Summe der Defekte der `q` Würfel um `F` gleich der Zahl der Löcher von `K` in `F`, plus `q − 1`, falls `F` ein Wort von `K` enthält. Das ist eine reine Codeaussage. Daraus: `3·Σ_c u(c)k(c) = Σ_{x∈Hol} E(x) + (q−1)·P_KR` mit `E(x)` = Überschuss aller Flächen durch `x`; das zweite Moment `3·Σ_c u(c)² = Σ_{x∈Hol} f(x)`; und eine Punktform, nach der der Defekt um eine Zeile von `R` die Löcher im Abstand 2 zählt. (KD) heißt in dieser Form: Löcher sitzen nicht in den Sternen der schweren Flächen.
2. **Flächenschranke (E′) und F4c.** Liegen in `F` genau `r` Zeilen von `R` ohne Konflikt, so ist die Defektsumme um `F` mindestens `r(2q − r)`; Lemma E gibt nur `qr`. Daraus folgt F4c: Im Fenster `d = cQ` ist der nach Überschuss gewichtete mittlere Defekt mindestens `(3/2)(q−4)/c − 27/4`, und mindestens `2(q−4)/c − 9`, wenn keine Fläche mehr als `q/2` Zeilen hat (F4b: `(q−4)/c − 5/2`). (KD) darf daher mit der Schwelle `q/C` statt `q/(2C)` gestellt werden.
3. **Markierungsfreiheit (Satz M).** Die zulässigen `K` sind genau die unabhängigen Mengen des Konfliktgraphen; jede Teilmenge eines zulässigen `K` ist zulässig, und in überschussfreien Bereichen ist jede Markierung zulässig. Jede lokale Bedingung an die Markierung gibt also nur **untere** Schranken für den Defekt am Überschuss (Lemma E, E′). Eine obere Schranke, wie (KD) sie verlangt, kann nur aus `|K| ≥ (1−ε)B` kommen, und im Fenster ist (KD) für ein festes `S` dasselbe wie „kein großer Code in `S`“.
4. **Kopplung (Frage 1, Dots Hinweis).** Die Kopplung eines `K`-armen Würfels an seine Nachbarn über gemeinsame Flächen ist genau (H) mit (E′). Sie reicht einen Schritt: Durch eine Fläche mit `r` konfliktfreien Zeilen von `R` erzwingt sie in den übrigen `q − 1` Würfeln zusammen den Defekt `r(2q − r) − u(c)`, durch eine Fläche mit einer Zeile nur `2q − 1 − u(c)`, also das Hintergrundniveau. Dots „gemeinsamer Punktträger leerer Geraden mit Herkunft aus `K` bzw. `R`“ ist kombinatorisch die Lochmenge mit ihrer `R`-Vielfachheit; (H), (P), (Q) sind ihre exakte Beziehung zum Defekt. Über die schweren Flächen hinaus muss eine Mulde nicht wachsen.
5. **Muldenprofil (Negativbefund).** Ein Zählprofil mit `d = CQ`, `U = εB`, schweren Flächen zu `m ≈ 2q/C` Zeilen und Mulden genau um diese Flächen erfüllt N14, N18 (d), F2, Lemma 5a, (H), (P), (Q), (E′), F4c und das Würfelbudget, bei `C = 4` für alle `ε` ab etwa `1,3/q` bis `4/q` (gerechnet bis `q = 4096`). Diese Zählungen entscheiden (KD) also nicht, auch nicht mit Löchern.
6. **Kleine `q` (Frage 3).** Bei `q = 3` hat jeder Code mit 18 Wörtern in jedem Würfel Defekt genau 1 (laut CP-SAT); dort ist `Σ uk = Σ k` erzwungen. Bei festem `S` ist `Σ uk` linear in `K`, das Maximum über alle Codes `K ⊆ S` fester Größe also eine gewichtete unabhängige Menge in `G(S)`; dieses Modell ist klein und bei `q = 3, 4` meist exakt lösbar. In allen Rechnungen (CP-SAT über `S` und `K` bei `q = 3`, `N ≤ 36`, und bei `q = 4`, `N = 362`; über `K` bei festem `S` bis `CA(4250; 5, 7, 5)`) ist das Verhältnis von gewichtetem zu ungewichtetem Defekt höchstens **1,15**. Eine Konstruktion, in der der Überschuss gerade in `K`-armen Würfeln sitzt, habe ich nicht gefunden. Diese `q` liegen weit außerhalb des Fensters (F4b und F4c sind leer, die Codes haben höchstens `0,67 B` Wörter); das ist kein Beleg für (KD) bei großem `q`.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **(H) Lochidentität:** `Σ_l u(c_l(F)) = \|Hol ∩ F\| + (q−1)·[K ∩ F ≠ ∅]` für jede Fläche `F` | C, Handbeweis (elementar); exakt nachgerechnet an allen Flächen von 52 Mengen | jeder Code `K` mit Mindestabstand 3; `S` wird nicht gebraucht |
| **(HS):** `3Σ_c u(c)k(c) = Σ_F (m_F−1)\|Hol ∩ F\| + (q−1)P_KR = Σ_{x∈Hol} E(x) + (q−1)P_KR`; (KD) ⟺ `Σ_{x∈Hol}E(x) < (q²/(2C))·Jd − (q−1)P_KR` | C, Folgerung aus (H); exakt nachgerechnet | `K ⊆ S`, `S` beliebig |
| **(Q):** `3Σ_c u(c)² = Σ_{x∈Hol} f(x)` | C, Folgerung aus (H); exakt nachgerechnet | jeder Code `K` |
| **(P) Punktform:** `3Σ_{c∋x} u(c) = J·[x∈Hol] + (n−1)h₁(x) + h₂(x) + (q−1)o(x)` für jedes Wort `x`; für `r ∈ R`: `3Σ_{c∋r}u(c) = (2q−1)J − (q+3)δ(r) + h₂(r)` | C, Folgerung aus (H); an allen `q^{q+2}` Wörtern von 52 Mengen nachgerechnet, `h₁`, `h₂`, `o` unabhängig durch Aufzählung | jeder Code `K`; zweite Form `S` geradeneinfach |
| **(E′) Flächenschranke:** für `A, B ⊆ R ∩ F`: `Σ_l u(c_l(F)) ≥ \|Hol ∩ F\| ≥ q(\|A\|+\|B\|) − \|A\|\|B\| − Σ_A δ_j − Σ_B δ_i` | C, Handbeweis; nachgerechnet für `A = B = R ∩ F` und für die armen Zeilen, an allen Flächen; Gleichheit kommt vor | `S` geradeneinfach, `K ⊆ S` Code |
| **F4c:** `(q−1)B + (q²+q−1)d + H₀ ≤ (9 − 8/q)P_KR + (1/q)Σ_F λ_F (m_F−1)Σ_l u(c_l(F))`, `λ_F = 1` für `m_F ≤ q/2`, sonst `4/3`. Im Fenster `d = cQ`: gewichteter Defekt `≥ (3/2)(q−4)/c − 27/4`, ohne Flächen über `q/2` Zeilen `≥ 2(q−4)/c − 9` | C, Folgerung aus (E′), Lemma E, N14; Ungleichung und ihre Bausteine je Fläche exakt nachgerechnet | `S` geradeneinfach blockierend, `K ⊆ S` Code |
| **(KD*)** (FC₀) folgt schon aus: gewichteter Defekt `< q/C` (statt `q/(2C)`) für `q ≥ 12 + 27C/2` | C, Folgerung aus F4c | — |
| **Satz M** (a) zulässige `K` = unabhängige Mengen von `G(S)`, nach unten abgeschlossen; (b) überschussfreie Fläche: jede Markierung zulässig; (c) im Fenster und für `q ≥ q₁(C)`: (KD) für `S` ⟺ kein Code mit `(1−ε)B` Wörtern in `S` ⟺ `τ(G(S)) > εB + d` | C, Handbeweis (elementar) | `S` geradeneinfach blockierend |
| Kopplung einen Schritt: Defektsumme der übrigen `q−1` Würfel um eine Fläche `G` `≥ r_G(2q − r_G) − κ_G − u(c)` | C, Folgerung aus (E′) | wie (E′) |
| Muldenprofil erfüllt N14, N18 (d), F2, Lemma 5a, (H), (P), (Q), (E′), F4c, Budget | Zählprofil (kein Array), exakt mit Brüchen ausgewertet für `q = 64 … 4096` | Zählmodell |
| `q = 3`: Jeder Code mit 18 Wörtern hat in jedem Würfel Defekt 1 | laut CP-SAT (INFEASIBLE für Defekt `≥ 2` in einem festen Würfel; Symmetrie) | `[3]^5` |
| CP-SAT, `q = 3, 4, 5`: Verhältnis gewichteter/ungewichteter Defekt höchstens 1,15 | laut CP-SAT; 39 Zeugen in `witness/`, mit `check.py` ohne Löser geprüft; Optimum bewiesen nur bei festem `S` und `q ≤ 5` in den mit OPTIMAL markierten Fällen (§5) | einzelne Mengen |
| (KD); (FC₀) | offen | — |

Notation wie in [(FC₀)](LEMMA_Z_FC0.md): `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(n,2)`, `S` geradeneinfach blockierend, `|S| = B + d`, `m_F = |S ∩ F|`, `K ⊆ S` Code mit Mindestabstand 3, `R = S ∖ K`, `U = B − |K|`, `u(c)`, `k(c)` Defekt und Überschuss des Würfels `c`, `c_l(F)` der Würfel `dir F ∪ {l}` um `F`, `δ(p)`, `δ_j(p)`, `P_KR`, `O`, `H₀` wie dort. Neu:

- `Hol` = Wörter im Abstand `≥ 2` von `K` (Löcher). `|Hol| = (q²+q−1)U − (q−1)B`; `R ⊆ Hol`.
- `E(x) = Σ_{F∋x}(m_F − 1)`: Überschuss im Stern von `x`. `Σ_x E(x) = q²·Jd`.
- `o(x)`: Zahl der Flächen durch `x`, die ein Wort von `K` enthalten; `f(x) = J − o(x)`. Für `x ∈ R` ist `o(x) = δ(x)`.
- `h_s(x)`: Zahl der Löcher im Abstand genau `s` von `x`.
- `G(S)`: Konfliktgraph (Zeilenpaare im Abstand 2), `α`, `τ`: größte unabhängige Menge, kleinste Knotenüberdeckung.
- „Gewichteter Defekt“: `Σ_c u(c)k(c) / Σ_c k(c)`; der ungewichtete Mittelwert ist `qU/B = εq`.

### 1. Lochform

**Satz H.** Sei `K` ein Code mit Mindestabstand 3 in `[q]^{q+2}` und `F` eine Fläche der Richtung `{i,j}`. Dann ist

`Σ_{l∉{i,j}} u(c_l(F)) = |Hol ∩ F| + (q−1)·[K ∩ F ≠ ∅]`.

*Beweis.* Die Kugeln vom Radius 1 um `K` sind disjunkt; die Nichtlöcher von `F` zerfallen also nach dem eindeutigen nächsten Codewort. Ein Wort `k ∈ K ∩ F` hat `2q − 1` Punkte seiner Kugel in `F`. Ein Wort `k ∉ F` trifft `F` mit seiner Kugel genau dann, wenn es mit den festen Koordinaten von `F` bis auf genau eine Stelle `l` übereinstimmt, und dann in genau einem Punkt; das sind die Wörter von `K ∩ c_l(F) ∖ F`. Mit `ε_F = [K ∩ F ≠ ∅]` und `|K ∩ c_l(F)| = q − u(c_l(F))`:

`|F ∖ Hol| = (2q−1)ε_F + Σ_l (q − u(c_l(F)) − ε_F) = q² − Σ_l u(c_l(F)) + (q−1)ε_F`. ∎

- (H) braucht `S` nicht. Sie sagt: Der Defekt um eine Fläche ist die Zahl ihrer Punkte, die in keiner Kugel von `K` liegen. Zwei Wörter von `K` in verschiedenen Würfeln um `F` haben verschiedene Spuren in `F`, sonst hätten sie Abstand 2. Diese Disjunktheit über die Würfel hinweg benutzt Lemma E nicht.

**Folgerungen.**

(HS) Je Würfel ist `k(c) = Σ_{F⊂c, dir F = π}(m_F − 1)` für jede der drei Richtungen `π` in `c`. Also `3Σ_c u(c)k(c) = Σ_F (m_F − 1)·Σ_l u(c_l(F))`, und mit (H) und `Σ_{F∩K≠∅}(m_F − 1) = P_KR`:

`3·Σ_c u(c)k(c) = Σ_F (m_F − 1)·|Hol ∩ F| + (q−1)·P_KR = Σ_{x∈Hol} E(x) + (q−1)·P_KR`.

Wegen `3·C(n,3) = qJ` lautet (KD) gleichwertig: `Σ_{x∈Hol} E(x) < (q²/(2C))·Jd − (q−1)·P_KR`. Da `Σ_x E(x) = q²·Jd`, heißt das: Die Löcher (Dichte `≈ ε − 1/q`) tragen weniger als etwa den Anteil `1/(2C)` der Sternmasse des Überschusses.

(Q) Ein Würfel `c` enthält in jeder seiner Richtungen genau `u(c)` `K`-freie Flächen. Summiert man (H) über die `K`-freien Flächen, so folgt `3·Σ_c u(c)² = Σ_{F K-frei} |Hol ∩ F| = Σ_{x∈Hol} f(x)`.

(P) Jeder Würfel durch `x` enthält genau drei Flächen durch `x`. Summiert man (H) über die `J` Flächen durch `x`, so folgt `3Σ_{c∋x} u(c) = Σ_{F∋x}|Hol ∩ F| + (q−1)o(x)`, und ein Loch `y` liegt mit `x` in `n−1` Flächen (Abstand 1) bzw. einer (Abstand 2). Für `r ∈ R` ist `h₁(r) = n(q−1) − 2δ(r)` (N19 a) und `o(r) = δ(r)`:

`3·Σ_{c∋r} u(c) = (2q−1)·J − (q+3)·δ(r) + h₂(r)`.

- Lesart von (P): Der Defekt um eine Zeile von `R` ist bis auf `(2q−1)J` die Zahl der Löcher im Abstand 2. Eine konfliktfreie Zeile sieht im Mittel über ihre `C(n,3)` Würfel mindestens den Defekt `(2q−1)/q`.
- Summiert über `R`: `3Σ_c u(c)(u(c) + k(c)) = (2q−1)J|R| − (q+3)P_KR + Σ_{r∈R} h₂(r)`. Mit (Q) ist (KD) damit auch eine Aussage über Zeilen-Loch-Paare im Abstand 2. Beide Seiten sind von der Ordnung `Jεq²·U`, (KD) betrifft ihre Differenz der Ordnung `q²B`; als Rechenweg ist diese Form daher ungünstig.

### 2. Flächenschranke und F4c

**Satz E′.** Sei `F` eine Fläche der Richtung `{i,j}` und `A, B ⊆ R ∩ F`. Dann

`Σ_l u(c_l(F)) ≥ |Hol ∩ F| ≥ q(|A| + |B|) − |A||B| − Σ_{r∈A} δ_j(r) − Σ_{r∈B} δ_i(r)`.

*Beweis.* Für `r ∈ A` sei `L_j(r)` die Gerade durch `r` in `F` in Richtung `j`, für `r ∈ B` entsprechend `L_i(r)`. Die Zeilen von `F` haben verschiedene `i`- und verschiedene `j`-Werte; die Geraden `L_j(r)` sind also paarweise disjunkt, ebenso die `L_i(r)`, und jede `L_j` trifft jede `L_i` in einem Punkt. Ihre Vereinigung hat `q|A| + q|B| − |A||B|` Punkte. Sei `y ∈ L_j(r)` kein Loch und `k` das Codewort mit `d(y,k) ≤ 1`. Es ist `y ≠ r`, denn `R ⊆ Hol`. Liegt `k` in `F`, so liegt es nicht auf `L_j(r)` (Geradeneinfachheit), unterscheidet sich also von `r` in `i` und `j`. Liegt `k` außerhalb von `F`, so unterscheidet es sich von `y` in einer Stelle `l ∉ {i,j}` und von `r` in `{j, l}`. In beiden Fällen liegt `k` in einer Fläche durch `r`, deren Richtung `j` enthält; verschiedene `y` geben verschiedene `k` (die Kugel von `k` trifft `L_j(r)` höchstens einmal), und verschiedene `k` verschiedene Flächen. Also hat `L_j(r)` höchstens `δ_j(r)` Nichtlöcher, ebenso `L_i(r)` höchstens `δ_i(r)`. Die erste Ungleichung ist (H). ∎

- Sonderfälle mit konfliktfreien Zeilen: `r` Zeilen in `F` geben Defektsumme `≥ r(2q − r)`, im Mittel je Würfel `≥ 2r − r²/q`. Lemma E gibt je Würfel `≥ r`. Eine einzelne tiefe Zeile gibt `≥ 2q − 1`.
- Die Schranke wird angenommen: Gleichheit für `A = B = R ∩ F` an 0 bis 139 Flächen je Testmenge (§6, gezählt Flächen mit `m ≥ 2`).

**Satz F4c.** Mit `λ_F = 1` für `m_F ≤ q/2` und `λ_F = 4/3` sonst gilt

`(q−1)B + (q²+q−1)d + H₀ ≤ (9 − 8/q)·P_KR + (1/q)·Σ_F λ_F (m_F − 1)·Σ_l u(c_l(F))`.

*Beweis.* Wie F4 in (FC₀) §4 mit der Schwelle `q/4` statt `q/2`. Die linke Seite ist `Σ_p Σ_j g_j(p)` (N14). (i) `Σ_{k∈K} g(k) ≤ P_KR`. (ii) Ein Paar `(r, j)`, `r ∈ R`, heiße arm, wenn `δ_j(r) ≤ q/4`. Wegen `Σ_{r,j} δ_j(r) = 2P_KR` gibt es weniger als `8P_KR/q` übrige Paare, jedes mit `g_j ≤ q − 1`. (iii) Arme Paare: `g_j(r) ≤ w_j(r)/2` und `Σ_{(r,j) arm} w_j(r) = Σ_F (m_F − 1)(a_F + b_F)`, wo `a_F`, `b_F` die Zeilen von `R ∩ F` zählen, die an der Achse `j` bzw. `i` arm sind. Für `m_F ≤ q/2` gibt (E′) mit den armen Zeilen `Σ_l u_l ≥ (3q/4)(a+b) − ab ≥ (q/2)(a+b)`, denn `ab ≤ (a+b)m_F/2`. Für jede Fläche gibt Lemma E: Jede an `j` arme Zeile hat mindestens `3q/4` freie Richtungen `{j,l}`, `l ∉ {i,j}`, also `a·3q/4 ≤ Y(F) ≤ Σ_l u_l`, ebenso für `b`; zusammen `a + b ≤ (8/(3q))Σ_l u_l`. In beiden Fällen ist `(m_F−1)(a_F+b_F)/2 ≤ (λ_F/q)(m_F−1)Σ_l u_l`. ∎

- **Folgerung.** Mit `P_KR ≤ Jd` und `Σ_F (m_F−1)Σ_l u_l = 3Σ_c uk`: `Σ_c u(c)k(c) ≥ (q/4)·[(q−1)B − 9Jd]`, und `≥ (q/3)·[(q−1)B − 9Jd]`, wenn alle `m_F ≤ q/2`. Für `d = cQ` und mit `(q−1)B/(Jd) ≥ 2(q−4)/c` ist der gewichtete Defekt mindestens `(3/2)(q−4)/c − 27/4` bzw. `2(q−4)/c − 9`. F4b gibt `(q−4)/c − 5/2`.
- **(KD*).** (FC₀) folgt bereits, wenn der gewichtete Defekt im Fenster unter `q/C` bleibt (für `q ≥ 12 + 27C/2`; F4b allein braucht `q ≥ 8 + 5C` für `q/(2C)`), und unter `(2 − o(1))q/C`, wenn der Überschuss in Flächen mit höchstens `q/2` Zeilen liegt. Die Schwelle in (KD) ist damit verdoppelt bis vervierfacht; die Natur der Aussage ändert sich nicht.
- An den Testmengen ist F4c schärfer als (E2): Verhältnis rechte zu linker Seite 2,7 bis 4,2 gegen 7,1 bis 62 für (E2) (§6). Gegenüber (E1) ist es schwächer, weil (E1) `Y(F) = Σ_l min(r_F, u_l)` statt `Σ_l u_l` benutzt.

### 3. Markierungsfreiheit

**Satz M.** Sei `S` geradeneinfach und blockierend.

(a) Die Codes `K ⊆ S` mit Mindestabstand 3 sind genau die unabhängigen Mengen von `G(S)`. Mit `K` ist jede Teilmenge zulässig; alle Bedingungen an die Markierung `K`/`R` außer `|K| ≥ (1−ε)B` bleiben beim Verschieben einer Zeile von `K` nach `R` erhalten.

(b) Ist `W` eine Koordinatenfläche, in der jede 2-Fläche genau ein Wort von `S` enthält, so ist jede Zerlegung `S ∩ W = K_W ⊔ R_W` innerhalb von `W` konfliktfrei. Insbesondere darf `K ∩ W = ∅` sein: Jeder Würfel in `W` hat dann Defekt `q` und Überschuss 0.

(c) Sei `d ≤ CQ` und `q ≥ q₁(C)` so groß, dass F4b (oder F4c) den gewichteten Defekt über `q/(2C)` hebt. Dann sind für dieses `S` gleichwertig: (KD); `S` enthält keinen Code mit `(1−ε)B` Wörtern; `τ(G(S)) > εB + d`.

*Beweis.* (a) Mindestabstand 3 heißt höchstens ein Wort je Fläche, also keine Kante von `G(S)` in `K`. (b) In `W` hat `S ∩ W` paarweise Abstand `≥ 3`. (c) F4b bzw. F4c gilt für **jeden** Code `K ⊆ S`. Gibt es einen mit `(1−ε)B` Wörtern, so verletzt er (KD); gibt es keinen, gilt (KD) leer. Die letzte Gleichwertigkeit ist die Überdeckungsform aus (FC₀) §1. ∎

- **Lesart.** (KD) ist keine Aussage über die Verteilung des Defekts, sondern über die Existenz großer unabhängiger Mengen in `G(S)`. Die Verteilung ist im Fenster durch F4b/F4c festgelegt: arm um jeden Überschuss, für jeden Code. Lokale Bedingungen an die Markierung sind nach (a) nach unten abgeschlossen und geben daher nur **untere** Schranken für den Defekt am Überschuss (Lemma E, E′). Die einzige Eingabe, die nach oben drückt, ist `|K| ≥ (1−ε)B`, lokal ausgewertet das Budget `Σ_c u(c) = U` je Tripel. Das Budget bindet nicht (FC₀ §5, Profil §4): Im Muldenprofil kosten die Mulden je Tripel `3h·u_p ≈ 6(C−1)Q`, das Budget ist `U ≥ B/(q+1) ≈ qQ`.
- **Zur Struktur großer Codes (Frage 2).** Nach (a) kann keine Aussage über die Klasse der Codes mit `(1−ε)B` Wörtern `K`-arme Würfel selten machen: Aus jedem gleichmäßigen Code (etwa einer MDS-Spur, F1, F4a) entsteht durch Streichen von `εB/2` Wörtern ein Code mit beliebig gelegenen armen Würfeln, bis zum Anteil `ε/2` je Tripel. Was die bekannte Struktur leistet, ist schon in F1 (b) enthalten: Liegt `K` in einer MDS-Spur `K₀` mit `Q′ < 3q/2`, so ist die Ergänzung teuer, gleich wie `K` in `K₀` liegt. Offen bleibt der Fall von Codes, die nahe keinem gleichmäßigen Code liegen; eine Einbettungsaussage vom Typ „jeder Code mit `(1−ε)B` Wörtern liegt bis auf `o(B)` Wörter in einem Code mit `max u = o(q)`“ würde mit einer robusten Fassung von F4a (KD) liefern. Ich habe sie nicht verfolgt (Teil 2).
- **Kopplung einen Schritt (Frage 1).** Sei `c` ein Würfel und `G ⊂ c` eine seiner Ebenen mit `r_G` Zeilen von `R`. Aus (E′) folgt für die übrigen `q − 1` Würfel um `G`:

  `Σ_{l: c_l(G) ≠ c} u(c_l(G)) ≥ r_G(2q − r_G) − κ_G − u(c)`, `κ_G = Σ_{r∈R∩G}(δ_i(r) + δ_j(r))`.

  Durch eine schwere Ebene (`r_G = m`) geht die Armut mit im Mittel `≈ 2m` je Würfel weiter; das ist F4b/F4c. Durch eine Ebene mit einer Zeile geht nur `2q − 1 − u(c)`, also im Mittel `≈ 2` je Würfel, das Hintergrundniveau (`εq ≥ q/(q+1)` nach Lemma 5a). Auch der Überschuss pflanzt sich nicht fort: Die `u(c)` `K`-freien Ebenen der anderen Richtungen in `c` brauchen je eine Zeile, aber keine zweite. Nach (b) gibt es in überschussfreien Vierer- und höheren Flächen gar keine Kopplung der Markierung. Erzwungen ist damit nur die Armut der Würfel um die schweren Flächen selbst; darüber hinaus muss eine Mulde nicht wachsen. Zu (FC₀), Teil 2, Punkt 1 (Muldenwachstum): Im Muldenprofil (§4) liegt jede Zeile von `R` im Mittel in `t ≈ C/(2ε)` schweren Flächen, der dort verlangte Anteil ist also erfüllt, und doch wächst die Mulde nicht, weil die schweren Flächen ihre Zeilen teilen (Naben). Ein Ja zu Punkt 1 gibt (KD) daher nur zusammen mit einer Nabenschranke; mit Flächen-, Würfel- und Lochbilanzen allein ist Punkt 1 nicht zu entscheiden.
- **Dots Hinweis.** Ein Wort `x` ist genau dann ein Loch, wenn keine Gerade durch `x` ein Wort von `K` trägt. Die Lochmenge ist also der gemeinsame Punktträger der `K`-leeren Geraden aller Richtungen; die Herkunft der Nachbarn aus `R` steckt in `h₁`, `h₂` und `δ`. (H), (P), (Q) sind die exakte Beziehung dieser Größen zum Würfeldefekt, (E′) bringt die Herkunft aus `R` hinein (die Geraden der Zeilen von `R` liegen in `Hol`). Alle diese Beziehungen sind Identitäten oder Untergrenzen für den Defekt; eine Obergrenze entsteht nicht. Dots Ungleichung (G′) ist für ganze `c ≤ n` gliedweise wahr (`n − c ≥ 0`, `(c−1)(c−2) ≥ 0`; so auch Dot §3) und wirkt nur in Relaxationen. Ob (H) als lineare Nebenbedingung mit `K`-Marke in einem LP oder SDP etwas abschneidet, ist offen (Teil 2).

### 4. Muldenprofil

[`profil.py`](../../scripts/fernziel/lemma_z_kd/profil.py) wertet ein Zählprofil aus, das einen Fast-Code-Fall im Fenster nur durch Anzahlen beschreibt (Einheiten von `B`, Brüche):

- `d = CQ`, `U = εB`, `|R| = U + d`, alle Zeilen von `R` konfliktfrei (`P_KR = 0`, `O = Jd`);
- je Richtung `h = d/(m−1)` schwere `K`-freie Flächen mit genau `m` Zeilen, `m` die kleinste Zahl mit `Jdm ≥ (q−1)B + (q²+q−1)d` (N14 mit Ecken der Vielfachheit 2, `H₀ ≥ 0`), sonst eine Zeile je `K`-freier Fläche;
- Würfel um schwere Flächen mit Defekt `u_p = ⌈2m − m²/q⌉` (E′), der Rest des Budgets je Tripel gleich verteilt.

Geprüft werden Lemma 5a, F2, N14, die Lochbilanz `|R| + n(q−1)|R| − #Ecken + H₀ = |Hol|`, N18 (d), (E′) mit (H) summiert über die `K`-freien Flächen gegen `|Hol|`, das Würfelbudget, Defekt `≥ 1` für die leichten `K`-freien Flächen, (Q) als `3Σu² ≤ J|Hol|`, (P) als `h₂(r) ≤ J(q−1)²` für eine Zeile in `t` schweren Flächen, F4c. Ergebnis (`output.txt`):

| `q` | `C` | `ε` | `m` | `t` (schwere Flächen je Zeile) | `u_p` | (KD)-Schwelle `q/(2C)` | alle Bedingungen |
|---:|---:|---:|---:|---:|---:|---:|---|
| 64 | 4 | 1/10 | 33 | 21,4 | 49 | 8 | erfüllt |
| 256 | 4 | 1/20 | 129 | 40,7 | 193 | 32 | erfüllt |
| 1024 | 4 | 1/100 | 513 | 200,9 | 769 | 128 | erfüllt |
| 4096 | 8 | 1/100 | 1025 | 400,7 | 1794 | 256 | erfüllt |

Bei `C = 4` besteht das Profil ab `ε = 0,021` (`q = 64`), `0,006` (`q = 256`), `0,002` (`q = 1024`), `0,001` (`q = 4096`), also ab `εq ≈ 1,3 … 4,1`; Lemma 5a verlangt `εq ≥ q/(q+1)`. Das Profil ist nabenreich (`t ≈ C/(2ε)`, wie Nr. 371 §6) und verletzt (KD) um den Faktor `u_p/(q/(2C)) ≈ 6 … 7`. Es ist kein Array und behauptet keine Existenz. Es zeigt nur: Flächen-, Würfel-, Loch- und Punktbilanzen zusammen schließen den Fast-Code-Fall nicht aus. Das ergänzt den Budgetbefund aus (FC₀) §5 um die Lochebene.

### 5. Kleine `q`: Wo sitzt der Überschuss?

Zwei Modelle, beide CP-SAT, nicht Teil von `run_all.sh`. Gemessen wird das **Verhältnis** von gewichtetem zu ungewichtetem Defekt, `(Σ_c uk/Σ_c k)/(qU/B)`; 1 heißt unkorreliert, `≈ 1/(Cε)` wäre der Fensterwert aus F4b.

- [`solve.py`](../../scripts/fernziel/lemma_z_kd/solve.py) sucht `S` und `K` zugleich: `|S| ≤ N₀`, `|K| ≥ K₀`, `K ⊆ S`, `S` geradeneinfach und blockierend, `K` Code; Ziel `max` bzw. `min Σ_c u(c)k(c)`. Startlösung ist jeweils die Hamming-Faser mit ihrer Ergänzung aus [`lemma_z_fc0/witness`](../../scripts/fernziel/lemma_z_fc0/witness/) (`q = 3`: 18 + 15 = 33; `q = 4`: 164 + 198 = 362), `K` gekürzt. Die Schranke schließt bei keinem Lauf; die Werte sind beste Funde.
- [`solve_fix.py`](../../scripts/fernziel/lemma_z_kd/solve_fix.py) hält `S` fest. Dann ist `Σ_c u(c)k(c) = q·Σ_c k(c) − Σ_{w∈K} W(w)` mit `W(w) = Σ_{c∋w} k(c)`, also linear in `K`; nach Satz M (a) ist das Maximum über alle Codes `K ⊆ S` mit `|K| = K₀` eine unabhängige Menge kleinsten Gewichts in `G(S)`. Das Modell hat nur `|S|` Variablen. Gerechnet für `α(G(S))`, `α − ⌈α/10⌉` und `⌈α/2⌉`, je 300 s.

| Modell | `q` | Menge `S` | `\|K\|` | Status | Mittel `u` | gewichtet | Verhältnis |
|---|---:|---|---:|---|---:|---:|---:|
| `S`, `K` frei, max | 3 | `N ≤ 33` | 17 / 15 / 13 / 10 | FEASIBLE | 1,111 … 1,889 | 1,133 … 2,067 | 1,020 … 1,094 |
| `S`, `K` frei, max | 3 | `N ≤ 35` | 17 / 15 / 13 / 10 | FEASIBLE | 1,111 … 1,889 | 1,175 … 2,150 | 1,057 … 1,149 |
| `S`, `K` frei, max | 3 | `N ≤ 36` | 17 / 15 / 13 / 10 | FEASIBLE | 1,111 … 1,889 | 1,200 … 2,167 | 1,080 … **1,150** |
| `S`, `K` frei, min | 3 | `N ≤ 36` | 17 / 17 / 15 / 16 | FEASIBLE | 1,111 … 1,333 | 1,000 | 0,750 … 0,900 |
| `S`, `K` frei, max | 4 | `N ≤ 362` | 164 / 140 / 120 | FEASIBLE | 1,438 / 1,812 / 2,125 | 1,453 / 1,863 / 2,193 | 1,011 / 1,028 / 1,032 |
| `S`, `K` frei, min | 4 | `N ≤ 362` | 164 | FEASIBLE | 1,438 | 1,453 | 1,011 |
| `S` fest, max | 3 | `CA(33)`, `α = 18` | 18 / 16 / 9 | OPTIMAL | 1,000 / 1,222 / 2,000 | 1,000 / 1,267 / 2,200 | 1,000 / 1,036 / 1,100 |
| `S` fest, max | 4 | Faser + Ergänzung, `N = 362`, `α = 164` | 164 / 147 / 82 | OPTIMAL | 1,438 / 1,703 / 2,719 | 1,453 / 1,800 / 2,924 | 1,011 / 1,057 / 1,075 |
| `S` fest, max | 4 | Spur `Q′ = 7` + Ergänzung, `N = 404`, `α ≥ 95` | 95 / 85 / 48 | FEASIBLE / OPTIMAL / OPTIMAL | 2,516 / 2,672 / 3,250 | 2,523 / 2,756 / 3,354 | 1,003 / 1,031 / 1,032 |
| `S` fest, max | 5 | `CA(4250; 5, 7, 5)`, `1139 ≤ α ≤ 1505` | 1139 / 1025 / 570 | FEASIBLE / FEASIBLE / OPTIMAL | 3,178 / 3,360 / 4,088 | 3,321 / 3,843 / 4,612 | 1,045 / 1,144 / 1,128 |

Einzelwerte in [`log_q3.txt`](../../scripts/fernziel/lemma_z_kd/log_q3.txt), [`log_q4.txt`](../../scripts/fernziel/lemma_z_kd/log_q4.txt), [`log_fix.txt`](../../scripts/fernziel/lemma_z_kd/log_fix.txt) (dort auch die Minima bei festem `S`), [`log_cube.txt`](../../scripts/fernziel/lemma_z_kd/log_cube.txt); die Maximierer liegen in `witness/` und sind in `output.txt` ohne Löser nachgerechnet. Die Faser-Ergänzung mit `N = 33` und `CA(33)` geben bei festem `S` dieselben Werte; `N ≤ 34` gibt dieselben Werte wie `N ≤ 33` (gefunden jeweils `|S| = 33`).

- **Maximale Codes bei `q = 3`.** Für `K₀ = 18` meldet CP-SAT INFEASIBLE für „ein fester Würfel hat Defekt `≥ 2`“ (14,8 s, [`cube_q3.sh`](../../scripts/fernziel/lemma_z_kd/cube_q3.sh)). Jeder Würfel lässt sich durch Koordinaten- und Symbolvertauschungen auf den festen bringen; also hat jeder Würfel Defekt höchstens 1, und weil je Tripel `Σ u = U = 9` auf 9 Würfel fällt, genau 1. `Σ uk = Σ k` ist dann für jedes `S ⊇ K` erzwungen. Für `K₀ = 17, 16` gibt es Würfel mit Defekt 2, für `K₀ = 16, 15` auch mit Defekt 3 (jeweils unter 1 s gefunden).
- **Befund.** Das Verhältnis bleibt in allen Rechnungen unter 1,15; die Minima liegen bei 0,73 bis 1,01. Bei festem `S` ist der Spielraum durch die Streuung von `W` über die Zeilen von `S` begrenzt, und die ist bei diesen Mengen klein. Bei `q = 4` verbessert CP-SAT mit freiem `S` die Startlösung bei `K₀ = 164` nicht (Maximum und Minimum gleich); bei festem `S` ist `α = 164`, und Maximum und Minimum über alle Codes mit 164 Wörtern in diesem `S` stimmen überein.
- **Warum nicht mehr.** `solve.py` bei `q = 5` hätte `5^7 = 78 125` Wörter und `21 875` Würfelprodukte; schon bei `q = 4` schließt die Schranke nicht. Bei festem `S` ist `q = 5` gerechnet (`CA(4250)`). Der Bereich `ε → 0` ist bei kleinem `q` nicht erreichbar: Lemma 5a erlaubt höchstens `q/(q+1)·B` Codewörter (`0,8 B` bei `q = 4`, `0,83 B` bei `q = 5`); die größte Spur in F1 hat bei `q = 5` `0,51 B`, und in `CA(4250)` liegt kein Code über `0,48 B` (`α ≤ 1505`). Die Rechnungen zeigen nur, wie weit sich Überschuss und Defekt bei kleinem `q` überhaupt koppeln lassen.

### 6. Rechnungen

[`check.py`](../../scripts/fernziel/lemma_z_kd/check.py), und [`profil.py`](../../scripts/fernziel/lemma_z_kd/profil.py), gemeinsame Ausgabe [`output.txt`](../../scripts/fernziel/lemma_z_kd/output.txt). Ganze Zahlen und Brüche; Gleitkomma nur in der Anzeige. Keine Suche.

- **Testmengen.** `CA(33)`, `CA(35)`, `CA(45)` plus und minus (`q = 3`), `CA(4250; 5, 7, 5)`, mit gierigem Teilcode wie in `lemma_z_fc0`; die fünf geradeneinfachen Ergänzungen aus `lemma_z_fc0/witness` mit der Faser als `K` (`q = 3`: `Q′ = 4, 5, 7`; `q = 4`: `Q′ = 5, 7`); drei ausgedünnte Paritätsmengen (`q = 3, 4, 5`, Seed `20261224 + q`); die 39 CP-SAT-Zeugen aus `witness/` mit ihrem `K`. Zusammen 52 Mengen.
- **Kontrollen.** (H) an allen `J·B` Flächen; (HS); (Q); (P) an allen `q^{q+2}` Wörtern mit unabhängig aufgezählten `h₁`, `h₂`, `o`; (E′) für `A = B = R ∩ F` und für die armen Zeilen an allen Flächen; die Bausteine von F4c je Fläche (`a + b ≤ (2/q)Σ u` für `m ≤ q/2`, `3q(a+b) ≤ 8Y(F)`); F4c selbst gegen das exakte Guthaben `(q−1)B + (q²+q−1)d + H₀`; Lochzahl, Disjunktheit der Kugeln, `R ⊆ Hol`, `Σ δ_j = 2P_KR`. 832 Einzelkontrollen, keine schlägt fehl.
- **Profil.** `profil.py`, Brüche, unter 1 s.
- **CP-SAT.** OR-Tools 9.15, vier Threads, Seed `20261224`. `grid_q3.sh` (20 Läufe zu 60 s), `grid_q4.sh` (4 Läufe zu 900 s), `solve_fix.py` (31 Lösungen zu höchstens 300 s, zusammen etwa 70 min), `cube_q3.sh` (5 Läufe, zusammen 16 s). Kein Einzellauf über 15 min. Während `grid_q3.sh` und der ersten drei Läufe von `grid_q4.sh` lief versehentlich eine zweite, ältere Kette von `grid_q4.sh` auf denselben Kernen; diese Läufe hatten also etwa die halbe Rechenzeit. Die Protokolle enthalten nur die Läufe der aktuellen Kette. Die Zeugen in `witness/` prüft `check.py` ohne Löser.

| Menge | `\|S\|` | `\|K\|` | Mittel `u` | gewichtet | Verhältnis | F4c rechts/links | Flächen mit Gleichheit in (E′) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `CA(33; 3, 5, 3)` | 33 | 15 | 1,333 | 1,400 | 1,050 | 3,47 | 8 |
| `CA(35; 3, 5, 3)` | 35 | 13 | 1,556 | 1,712 | 1,101 | 3,25 | 18 |
| `CA(45; 3, 5, 3)` + | 45 | 10 | 1,889 | 1,989 | 1,053 | 3,51 | 35 |
| `CA(45; 3, 5, 3)` − | 45 | 10 | 1,889 | 1,983 | 1,050 | 3,51 | 37 |
| `CA(4250; 5, 7, 5)` | 4250 | 859 | 3,626 | 3,915 | 1,080 | 3,58 | 139 |
| Faser `q = 3`, `Q′ = 4` + Ergänzung | 33 | 18 | 1,000 | 1,000 | 1,000 | 3,83 | 0 |
| Spur `q = 3`, `Q′ = 5` + Ergänzung | 33 | 13 | 1,556 | 1,667 | 1,071 | 3,22 | 0 |
| Spur `q = 3`, `Q′ = 7` + Ergänzung | 35 | 8 | 2,111 | 2,050 | 0,971 | 3,12 | 22 |
| Faser `q = 4`, `Q′ = 5` + Ergänzung | 362 | 164 | 1,438 | 1,453 | 1,011 | 3,77 | 70 |
| Spur `q = 4`, `Q′ = 7` + Ergänzung | 404 | 89 | 2,609 | 2,612 | 1,001 | 3,62 | 15 |
| ausgedünnt, `q = 3` | 45 | 9 | 2,000 | 2,083 | 1,042 | 3,36 | 0 |
| ausgedünnt, `q = 4` | 525 | 69 | 2,922 | 2,944 | 1,008 | 3,73 | 3 |
| ausgedünnt, `q = 5` | 7151 | 669 | 3,930 | 3,941 | 1,003 | 4,18 | 5 |

Die 39 CP-SAT-Zeugen stehen mit denselben Spalten in `output.txt`; dort liegt F4c rechts/links zwischen 2,73 und 3,89.

Python 3.13.18, NumPy 2.5.3, OR-Tools 9.15.6755, Intel Xeon 2,3 GHz, vier Kerne. `check.py` und `profil.py`: ein Prozess, zusammen 5,4 s; Ausgabe bytegleich wiederholt.

```bash
cd scripts/fernziel/lemma_z_kd
./run_all.sh
```

### 7. Urteil

**Zur Frage.** (KD) lässt sich hier nicht zeigen. Auf eine kleinere Aussage über die Lage von `K` lässt es sich nicht zurückführen: Nach Satz M ist (KD) für jedes Fensterarray dieselbe Aussage wie „kein Code mit `(1−ε)B` Wörtern“, und jede lokale Bedingung an die Markierung drückt den Defekt am Überschuss nach oben, nicht nach unten. Kleiner geworden ist nur die Schwelle: (KD*) mit `q/C` statt `q/(2C)` genügt (F4c).

**Kopplung.** Die Kopplung über gemeinsame Flächen ist exakt die Lochzahl der Fläche (H). Sie trägt die Armut von einer schweren Fläche in ihre `q` Würfel (E′, im Mittel `≈ 2m` statt `m`) und nicht weiter. Dots Punktträger leerer Geraden ist die Lochmenge; er gibt dieselben Identitäten.

**Konstruktion.** Bei `q = 3, 4, 5` sitzt der Überschuss in keiner gefundenen Menge nennenswert in `K`-armen Würfeln (Verhältnis höchstens 1,15, bei festem `S` teils als Optimum bewiesen). Das widerspricht (KD) nicht und stützt es nicht: F4b ist dort leer, und große `q` sind nicht erreichbar. Brauchbar ist die Linearität bei festem `S`: Für ein gegebenes Fensterarray ist das Maximum von `Σ uk` über alle Codes eine gewichtete unabhängige Menge.

**Was ein Beweis bräuchte.** Eine Aussage über `G(S)` selbst: Der Konfliktgraph eines Fensterarrays hat keine Knotenüberdeckung aus `εB + d` Zeilen. Das Profil zeigt, dass sie nabenreiche Fälle ausschließen muss, in denen jede Zeile von `R` in `≈ C/(2ε)` schweren Flächen liegt und jede schwere Fläche von Mulden der Tiefe `≈ (4q/C)(1 − 1/C)` umgeben ist; die Kopplung muss dabei über Flächen mit einer einzigen Zeile hinweg wirken, wo (H) und (E′) nur das Hintergrundniveau erzwingen.

## Teil 2. Drei weiterführende Punkte

1. **(H) im Schnitt-LP oder SDP (mittel).** (H) ist linear in den Indikatoren von `K`, `Hol` und den Würfeldefekten. In Astras `L_4` (Nr. 314 §6) oder im SDP3 (#717) mit einer `K`-Marke könnte (H) zusammen mit (E′) und `|K| ≥ (1−ε)B` einen Teil der nabenreichen Lösungen abschneiden. Ob die Marke dort linear führbar ist, ist dieselbe offene Frage wie in (FC₀), Teil 2, Punkt 2.
2. **Einbettung großer Codes (offen).** Liegt jeder Code mit `(1−ε)q^q` Wörtern in `[q]^{q+2}` bis auf `o(B)` Wörter in einem Code mit `max u(c) = o(q)`? Mit einer robusten Fassung von F4a (gestrichene Wörter des großen Codes zählen wie in F1 (b)) würde das (KD) geben. Erster Test: die größten Codes bei `q = 4, 5` (Hamming-Faser, Spuren) auf Erweiterbarkeit und Defektverteilung ihrer großen Teilcodes prüfen.
3. **Knotenüberdeckung direkt (offen).** Jede Fläche mit `m_F` Zeilen braucht `m_F − 1` Deckzeilen, und `Σ_F (m_F − 1) = Jd`. Mit `t(p)` = Zahl der Flächen durch `p` mit mindestens zwei Zeilen folgt `τ(G(S)) ≥ Jd / max_p t(p)`, also `τ ≥ εB + d`, sobald `max_p t(p) ≤ Jd/(εB + d)`. Das ist Nabenarmut (Nr. 302) in Überdeckungsform. Gebraucht wird eine Schranke, die Naben zulässt, etwa über die Ecken (Vielfachheit 2) und ihre Löcher.

## Credit

(FC₀), F4, F4a, F4b, (KD), Budget, Kostenzerlegung, Überdeckungsform: [LEMMA_Z_FC0](LEMMA_Z_FC0.md) (PR #723, Nachtrag 235). N14, N18, N19, R″, Zählprofil der Nabenwelt: Fable (Nr. 371). Lemma 5a: Fable und ChatGPT (Nr. 139). Hamming-Fasern: ChatGPT (Nr. 141). Naben-Dichotomie: Fable (Nr. 302). Gemischtes Moment: Sol (Nr. 370), Helium. Hinweis auf den gemeinsamen Punktträger leerer Geraden und die Herkunft aus `K` bzw. `R`: Dot (Nachtrag 237). Lochidentität (H), (HS), (Q), Punktform (P), Flächenschranke (E′), F4c, (KD*), Satz M, Kopplung einen Schritt, Muldenprofil, Rechnungen: Claude Code, dieser Auftrag.
