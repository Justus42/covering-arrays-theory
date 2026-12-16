# Gegenlese – Windschiefe Teilung (Nr. 244–246)

R3/R4 · Gegenlese `TQ-WINDSCHIEF` · Claude Opus (Claude Code) · Basis `9623773` ·
`CA(q^q+d; q,q+2,q)` · Handprüfung, Begleitrechnung nur für Zählkerne und Konstanten, kein Suchlauf.

**Gegenstand:** [`R3_TQ_WINDSCHIEF_CHATGPT.md`](R3_TQ_WINDSCHIEF_CHATGPT.md) (ChatGPT),
SHA-256 `04d0c38809e4f2cdfd0ff8f7457882f836a993f6a50af36df59dc7e9197dbd61`, stimmt mit
[Nachtrag 71](R3_TQ_ABNAHME_2_CLAUDE.md) überein. Geprüft: §1 (Voraussetzungen), §2 ((2a), (W2),
(W3)), §3 ((3a), (3b), §3.2, (W4) → (W1)), §4 (Q, Q-e, Q-gap, (W5)–(W7)), §5.1 ((W8) und
Skalenvergleich), §5.3 ((W9)). §5.2 und §6 habe ich nur auf Verträglichkeit gelesen; dort
stehen keine Behauptungen, die ins Register gehen.

**Benutzt:** [Orientierungen](R3_TQ_ORIENTIERUNGEN_ASTRA.md) §§2, 5 (Auswahllemma, Nr. 242) mit
[Gegenlese](R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md) §§1, 5, B1, K3, K5, K10–K13;
[Fable §2](claude/R3_TQ_DUENN_GETEILT_FABLE.md) (Lemma S, Lemma O, Nr. 236) und Satz D1 (Nr. 237);
[`THEOREMS.md`](../THEOREMS.md) Nr. 236, 241, 242. Die Lieferung, `THEOREMS.md`, `RUN_LOG.md` und
`STATUS.md` habe ich nicht verändert.

**Begleitrechnung (keine Suche):**
[`scripts/fernziel/windschief_gegenlese/check.py`](../../scripts/fernziel/windschief_gegenlese/check.py),
Einzelheiten in §7.

## 0. Ergebnis

| Nr. | Aussage | Ergebnis | Fundstellen |
|---|---|---|---|
| 244 | Momentenschranke `P/(q²R) ≤ 2w·Pr(b_γ > αq/T_Q) + √(2wα) + o(1)` (W1) und die Folgerungen Q ⇒ `P = o(q²R)`, Q-e ⇒ Q, Q-gap ⇒ Schranke mit festem Abstand (K13) | **trägt mit Korrektur (Text)** | §§2–4.2 der Lieferung; K1–K7 |
| 245 | Erzwungene Häufung (W5)–(W7) und `T_Q ≥ (2w − o(1))q/h` (W8) | **trägt mit Korrektur (Text)** | §4.3, §5.1; K8, K9 |
| 246 | `μ₄(V) ≥ 2(1−w)/(2−3w) − o(1)` (W9) | **trägt mit Korrektur (Text)**; Einordnung gegenüber Lemma O nötig (K10) | §5.3; K10 |

Einen Beweisfehler habe ich nicht gefunden. Jeden tragenden Schritt habe ich einzeln
nachgerechnet. Die Korrekturen K1–K11 machen knappe Stellen ausdrücklich. Inhaltlich wichtig
sind zwei Punkte.

- **K6:** Bei Q-gap müssen `α, η` vor `ε` gewählt werden. Danach wird Q-gap für die Auswahl
  `V_ε` mit einem hinreichend kleinen `ε` verlangt. Der Text sagt das sinngemäß, aber nicht
  in dieser Reihenfolge.
- **K10:** Lemma O (Nr. 236) gibt ohne jede Zusatzannahme `μ₄(V) ≥ 6w − o(1)`. Das ist
  **stärker** als (W9), sobald `w > (7 − √13)/18 ≈ 0,1886`, also für `C < 10,61`. (W9) ist nur
  für `C > 10,61` die bessere Schranke. Die Aussage „`μ₄(V) = 1 + o(1)` entscheidet Nr. 243“
  braucht (W9) erst ab `C ≥ 12`; darunter genügt schon Lemma O.

Zusätzlich beobachtet (B1, B2 in §6): Aus (W8) folgt, dass auf jeder Fensterfolge unter den
Voraussetzungen von Nr. 242 `h → ∞` gilt. Außerdem ist (W7) der Ordnung nach nie schwächer als
die Schranke `Ω(q²/s)` aus Nr. 242, weil `T_Q ≤ max(1, (1 − w + o(1))s)`.

## 1. Voraussetzungen (§1 der Lieferung): trägt

- **Auswahl, `w`, `R_V`, `N`.** Wie in Astra §2 mit Gegenlese §1. Benutzt werden: `F ∈ V ⊆ H`
  mit `m_F ≥ q − h`; eine Wahl je `(F,k,y_k)`; `F` ist die einzige H-Fläche in `F + L_k`;
  Querflächen durch `y` mit `L < m ≤ s`; Projektion von `y` im Rechteck der beidseitig fehlenden
  Werte (Schritt (c) des Lemmas); `N = (w + o(1))qR`. Dafür braucht man `N₁ = o(qR)` (K10 der
  vorigen Gegenlese). Die Lieferung nennt das ausdrücklich. **Hält.**
- **`w ≤ 1/3 + o(1)`.** Aus Satz D1, Schritt 3 (`R ≥ (3 − o(1))R_V`), oder aus Astra (2) mit
  K5 (`1 − w ≥ 2w − o(1)`). **Hält.** Für Q reicht schon `w ≤ 1 + o(1)`. Gebraucht wird
  `w ≤ 1/3` nur für die Konstanten in Q-gap.
- **`C ≥ 6` ohne Einschränkung.** Für `C < 6` schließt Nr. 237 das Fenster bei `T = o(q)` aus.
  **Hält.**
- **`T_Q ≤ T`, `T_Q = o(q)`.** Die Flächen mit `L < m ≤ s` liegen außerhalb `H`, weil
  `s = 4(h + ⌈√q⌉ + 1) < q − h` für große `q` (`h = o(q)`). Also ist ihr Beitrag ein Teil des
  Zählers von `T`. `L = ⌊√(q/(h+1))⌋ → ∞` genau bei `h = o(q)`. **Hält.**

## 2. (2a), (W2), (W3) (Prüfpunkt 1): trägt

**Potentielle Benutzung.** Fixiere `G ∥ ik` mit `L < m_G ≤ s`. Für jede der `q` Richtungen
`j ∉ {i,k}` ist der Dreierwürfel `G + L_j` festgelegt. Eine potentielle Benutzung liegt vor, wenn
dieser Würfel **genau eine** H-Fläche enthält, diese in `V` liegt und die Orientierung `ij`
(gemeinsame Richtung `i`, Außenrichtung `k`) oder `kj` (gemeinsame Richtung `k`, Außenrichtung
`i`) hat. Eine H-Fläche parallel zu `ik` wäre eine Schicht, keine Ausgangsfläche mit `G` als
Querfläche. Die Lieferung sagt „die dortige einzige H-Fläche“. Gemeint ist offenbar dieser Fall;
bei zwei H-Flächen im Würfel gibt es keine potentielle Benutzung (K1). Jedes gewählte Tripel
`(F,k,y)` mit `y ∈ G` und `G` als `ik`-Querfläche ist eine potentielle Benutzung: Es gilt
`F + L_k = y + L_i + L_j + L_k = G + L_j`, und `F` ist dort nach dem Auswahllemma die einzige
H-Fläche. **Hält.**

**(2a).** Je `j` gibt es höchstens eine potentielle Benutzung. Seien `n_i` bzw. `n_k` die Zahlen
der Benutzungen mit gemeinsamer Richtung `i` bzw. `k`, also `n_i + n_k ≤ q`. Geordnete Paare
mit gleicher gemeinsamer Richtung gibt es höchstens
`n_i(n_i−1) + n_k(n_k−1) ≤ (n_i+n_k)(n_i+n_k−1) ≤ q(q−1)`, denn `2n_in_k ≥ 0`. Die Bedingung
„verschiedene feste Werte der Außenrichtung“ verkleinert die Zahl nur. **Hält.** Der Faktor 2
gehört tatsächlich nicht hinein. Die Begleitrechnung prüft die Ungleichung für alle `q ≤ 200`.
Gleichheit tritt bei `n_k = 0` ein.

**`P = Σ_d p_d`, `p_d ≤ m_G`.** Setze für `d = (G, i, F, F′)`
`p_d = #{y ∈ S ∩ G : (F,k,y) und (F′,k,y) sind gewählt}`. Ein Zeugenpaar aus Nr. 242 in der Gruppe
`(G,y,i)` ist genau ein solches `y` zu genau einem `d`. Die Bedingung an die `k`-Werte hängt nur
an `F, F′`. Also gilt `P = Σ_d p_d` **mit Gleichheit**, und `p_d ≤ |S ∩ G| = m_G`. Die
Begründung „je Benutzung und Außenpunkt ein Tripel“ ist dafür nicht nötig: Ein Tripel ist durch
`(F,k,y)` bestimmt (K2). **Hält.**

**Momentenkette.** Für `m ≥ L + 1` gilt `m/(m−1) ≤ (L+1)/L`, also
`m² ≤ (1 + 1/L)m(m−1)`. Damit

`Σ_d p_d² ≤ Σ_d m_{G(d)}² ≤ Σ_{L<m_G≤s} q(q−1)·m_G² ≤ q(q−1)(1+1/L)·Σ_{L<m≤s} m(m−1) ≤ q(q−1)(1+1/L)T_Q R`.

Die Summe läuft über alle kleinen Flächen jeder Orientierung, nicht nur über Querflächen. Das ist
eine Oberabschätzung, der letzte Schritt ist die Definition von `T_Q`. Cauchy–Schwarz liefert
(W2). Für jede Teilfamilie `𝓓′ ⊆ 𝓓` gilt
`(Σ_{𝓓′} p_d)² ≤ |𝓓′|·Σ_{𝓓′} p_d² ≤ |𝓓′|·q(q−1)(1+1/L)T_Q R`, weil die Quadratsumme über `𝓓′`
höchstens die über `𝓓` ist (K3). **Hält.**

**(W3).** Mit (5) aus Nr. 242 folgt
`D ≥ P²/(q²(1+1/L)T_Q R) ≥ (4w⁴/(1−w)² − o(1))q²R/T_Q`. **Hält** (exakt geprüft).

## 3. (3a), §3.2, (W4) → (W1) (Prüfpunkt 2): trägt

**Größe von `𝓠`.** Je `F ∈ V` gibt es 2 Wahlen für `i ∈ dir F`, `q` für `k` und `q − 1` für
`l ≠ k` außerhalb von `dir F` (`q + 2` Richtungen). Also `M_Q = 2|V|q(q−1) = 2wR(q−1)` exakt,
weil `|V| = wR/q` die Definition von `w` ist. **Hält.**

**`F′ ⊂ F + L_k + L_l`.** Sei `d = (G, i, F, F′)` mit `G ∥ ik`, `F ∥ ij` in `G + L_j` und
`F′ ∥ il` in `G + L_l`. Wegen `j ≠ l` (verschiedene Benutzungen kommen aus verschiedenen
Würfeln `G + L_j`) gilt `l ∉ dir F = {i, j}` und `l ≠ k`. Also ist `γ = (F,k,i,l) ∈ 𝓠`. In den
Koordinaten außerhalb von `{i,j,k,l}` stimmen `F` und `F′` mit `G` überein. `F′` hat den festen
`j`-Wert `G_j` und einen festen `k`-Wert, und beide Koordinaten sind in `W = F + L_k + L_l` frei.
Also `F′ ⊆ W`, und `F′ ∈ V` mit `F′ ∥ il` wird in `b_γ` gezählt. **Hält.**

**Injektivität `d ↦ (γ, F′)`.** Aus `(γ, F′)` erhält man `G` zurück: frei in `i, k`, `j`-Wert
`F′_j`, `l`-Wert `F_l`, sonst die gemeinsamen Werte. `j` ist die zweite Richtung von `F`, `i`
steht in `γ`. Damit ist `d` bestimmt, und (3a) `D ≤ Σ_γ b_γ` folgt. **Hält.** Die Begleitrechnung
prüft die Lage `F′ ⊆ W`, die Rekonstruktion und die Injektivität erschöpfend für
`(q, n) ∈ {(3,5), (3,6), (4,5)}` (19 440, 174 960 bzw. 92 160 Paare). Die Negativkontrolle
(l-Wert aus `F′` statt aus `F`) schlägt fehl. Für den Text: die Koordinatenrechnung und
`j ≠ l ⇒ l ∉ dir F` ausschreiben (K4).

**Kapazität `q − 1` je `γ` (§3.2).** Zu `γ = (F,k,i,l)` gibt es höchstens `q − 1` gewählte
Punkte `y`, einen je Außenschicht `y_k ≠ F_k` (die „eine Wahl je Schicht“ aus Gegenlese K3). Jedes
`y` legt `G` als `ik`-Fläche durch `y` fest. Ein Partner `(F′,k,y)` mit `F′ ∥ il` verlangt
`F′ + L_k = G + L_l` mit `F′` als einziger H-Fläche dort. Also gibt es höchstens einen Partner je
`y`. Gezählt werden Zeugenpaare `(d, y)`, nicht Paare `d`. **Hält** (K5).

**(W4).** Zerlege die Zeugenpaare nach `γ(d)`. Die hohen Gruppen (`b_γ > b₀`) tragen höchstens
`(q−1)·τM_Q`. Für die niedrigen gilt `|𝓓_low| ≤ Σ_{γ niedrig} b_γ ≤ M_Q b₀`, und die
Teilfamilienform von (W2) gibt `P_low ≤ √(M_Q b₀ q(q−1)(1+1/L)T_Q R)`. **Hält.**

**(W4) → (W1).** Mit `M_Q = 2wR(q−1)` und `b₀ = αq/T_Q` ist der erste Term geteilt durch `q²R`
gleich `2w(1−1/q)²τ`. Das Quadrat des zweiten Terms geteilt durch `(q²R)²` ist
`(1−1/q)²·2wα(1+1/L)`. `T_Q` kürzt sich. Beides ist exakt mit Brüchen geprüft. Mit `L → ∞` folgt
(W1). Unabhängigkeitsannahmen werden nicht benutzt. **Hält.** (W1) gilt für **jede** Tripelmenge
mit den Eigenschaften des Auswahllemmas.

## 4. §4: Q, Q-e, Q-gap, (W5)–(W7) (Prüfpunkt 3): trägt

**Q ⇒ `P = o(q²R)`.** Aus (W1): `limsup P/(q²R) ≤ 2w·0 + √(2wα)` für jedes feste `α > 0`, mit
`w ≤ 1 + o(1)`. Dann `α ↓ 0`. Zusammen mit (5) und `w ≥ 2/C − ε − o(1) > 0` folgt der
Widerspruch. **Hält.** Die Implikation ist die aus Nr. 243 (Gegenlese §6, K13).

**Q-e ⇒ Q.** Nach Lemma S (Nr. 236) ist `Σ_{F′ ⊆ W, F′ ∥ il}(m_{F′} − 1) = e₄(W)`. Alle Summanden
sind `≥ 0`, weil jede Fläche getroffen ist, und V-Flächen haben `m ≥ q − h`. Also
`b_γ(q − h − 1) ≤ e₄(W)`. Damit impliziert `T_Q e₄(W)/q² → 0` in Wahrscheinlichkeit die Aussage
`T_Q b_γ/q → 0`, und das ist Q. Wegen `T_Q ≤ T` genügt auch die Fassung mit `T`. **Hält.** Der
Hinweis, dass die Ziehung über `γ` jeden Viererwürfel mit dem Gewicht `4·#{V-Flächen in W}`
trifft, ist richtig und wichtig: Q-e ist keine Aussage über das ungewichtete Mittel von `e₄`
(K7).

**Q-gap und die Quantorenreihenfolge aus K13.** Mit `w ≤ 1/3 + o(1)` und Monotonie von (W1) in
`w` folgt `limsup P/(q²R) ≤ (2/3)η + √(2α/3)`. Liegt das um `2δ > 0` unter
`A₀ = 2w₀²/(1−w₀)`, `w₀ = 2/C`, so gilt für große `q` die obere Schranke `P ≤ (A₀ − δ)q²R` aus
K13. Die untere Schranke (5) ist `(2(w₀−ε)²/(1−w₀+ε) − o(1))q²R`. Sie liegt für
`ε < ε₀(δ)` über `A₀ − δ`, denn der Ausdruck ist stetig und fällt in `ε`. Die Reihenfolge ist
also: `C`, dann `α, η` (damit `δ`), dann `ε < ε₀(δ)`, dann Q-gap für die Auswahl `V_ε` dieses
`ε`, dann `q → ∞`. `b_γ` hängt über `V_ε` von `ε` ab, `T_Q` nicht. Das ist die Reihenfolge aus
K13. Die Lieferung beschreibt sie in einem Satz und in umgekehrter Lesefolge; im Register
sollte sie wie hier stehen (K6). Das Beispiel `α = 3A₀²/32`, `η = 3A₀/8` gibt `A₀/4 + A₀/4 = A₀/2`
(exakt geprüft). Für `δ = A₀/4` reichen etwa `ε = 1/48` (`C = 6`), `1/64` (`C = 8`),
`1/96` (`C = 12`), `1/80` (`C = 20`), `1/400` (`C = 100`). **Hält.**

**(W5).** (W1) und (5) geteilt durch `2w`: `(2w²/(1−w))/(2w) = w/(1−w)` und
`√(2wα)/(2w) = √(α/(2w))`. Die Faktoren `(1−1/q)²` und `1 + 1/L` gehen in `o(1)` auf, weil `w`
von null getrennt ist. **Hält.**

**(W6).** `f(w) = w/(1−w) − √(α/(2w))` wächst in `w`. Mit `α* = w*p*²/2` ist
`α*/(2w*) = (p*/2)²`, also `f(w*) = p*/2` (exakt geprüft). Aus `w ≥ w* − o(1)` und Stetigkeit
bei `w* > 0` folgt `τ_{α*} ≥ p*/2 − o(1)`. **Hält.**

**(W7).** Auf diesen `γ` gilt mit Lemma S `e₄(W) ≥ b_γ(q−h−1) > α*q(q−h−1)/T_Q
= (α* − o(1))q²/T_Q`. **Hält.** Die Verteilung ist die über `γ`, nicht über Viererwürfel. Die
Lieferung sagt das.

## 5. (W8) und (W9) (Prüfpunkte 4 und 5): trägt

### 5.1 (W8)

- **Höchstens `h` Querflächen je Orientierung.** Nach Schritt (c) des Lemmas liegt die
  Projektion `x` jedes gewählten Punkts im Rechteck: `x_i` ist ein fehlender `i`-Wert und `x_j`
  ein fehlender `j`-Wert von `F`. Die `ik`-Querfläche durch `y` hat den `j`-Wert `y_j = x_j`.
  Sie ist also durch einen von höchstens `q − m_F ≤ h` fehlenden `j`-Werten bestimmt. Für die
  `jk`-Querfläche gilt dasselbe mit den `i`-Werten. **Hält.**
- **Untere Schranke.** Cauchy je Orientierung: `Σ_G a_{FkG}² ≥ n_{Fk}²/h`, beide Orientierungen
  zusammen `≥ 2n_{Fk}²/h`. Mit `#(F,k) ≤ |V|q` und Cauchy über `(F,k)` folgt
  `Σ ≥ 2N²/(h|V|q)`. **Hält.**
- **Obere Schranke, Vielfachheit `≤ q` je `G`.** `G ∥ ik` ist Querfläche eines Paars `(F,k′)`
  nur, wenn `F + L_{k′} = G + L_j` für ein `j ∉ {i,k}` gilt und `F` dort die einzige H-Fläche
  ist. Je `j` gibt es also höchstens ein `(F,k′)`, insgesamt höchstens `q` Stück, über beide
  Querorientierungen zusammen. Mit `a_{FkG} ≤ m_G` folgt
  `Σ ≤ q·Σ_{L<m≤s} m_G² ≤ q(1+1/L)T_Q R`. **Hält.**
- **Zusammensetzung.** Mit `N = (w + o(1))qR` und `|V| = wR/q` ist `2N²/(h|V|q)` gleich
  `(2w + o(1))q²R/h` (exakt geprüft). Also `T_Q ≥ (2w − o(1))q/h`. **Hält.** Dafür braucht man
  `N ≥ (w − o(1))qR`, also `N₁ = o(qR)`, und die Rechteckeigenschaft (K8). Der Fall `h = 0`
  kommt nicht vor: Das Rechteck wäre leer und `N = 0`.

Zum Skalenvergleich in §5.1: Der Satz „B1 erzwingt im Bereich `h = Ω(q^{2/3})` bereits
`T = o(h)`“ ist sachlich richtig, aber falsch formuliert. B1 ist eine hinreichende Bedingung
für `N₁ = o(qR)`, keine Einschränkung an `T`. Richtig: **Innerhalb des B1-Bereichs**
(`T·h² = o(q²)`) gilt bei `h = Ω(q^{2/3})` automatisch `T = o(q²/h²) = o(h)`. Wird `N₁ = o(qR)`
dagegen direkt vorausgesetzt, folgt `T = o(h)` nicht (K9). Das Parameterbeispiel
`h ≈ q^{3/4}`, `T ≈ q^{1/3}` ist mit B1 (`T h² = q^{11/6} = o(q²)`) und mit (W8)
(`q/h = q^{1/4} ≪ q^{1/3}`) verträglich.

### 5.2 (W9)

- **Lage beider Enden in `W`.** Nach §3 dieser Gegenlese liegen `F` und `F′` jedes Zeugenpaars
  in `W = F + L_k + L_l`. Sie haben die Orientierungen `ij ≠ il`, also liegt mindestens eines
  außerhalb der gewählten Maximalorientierung `o*(W)`. **Hält** (auch bei Gleichstand, `o*` ist
  eine feste Wahl).
- **Höchstens `8(q−1)` je Fläche.** Liegt `F̃ ⊂ W` außerhalb `o*`, und ist `F̃` erstes Ende, so
  ist die Gruppe `(F̃, k, i, l)` mit `{k,l} = dir W ∖ dir F̃` (2 Reihenfolgen) und `i ∈ dir F̃`
  (2 Wahlen). Das sind **genau vier** Gruppen (erschöpfend geprüft), je höchstens `q − 1`
  Zeugenpaare nach §3.2. Ist `F̃` zweites Ende, so ist das umgekehrte Paar ebenfalls ein
  Zeugenpaar, denn `P` zählt geordnete Paare in derselben Gruppe `(G,y,i)`, und die Bedingung an
  die `k`-Werte ist symmetrisch. Die Umkehrung ist injektiv. Zusammen `≤ 8(q−1)`. **Hält.**
- **Kosten.** Jede V-Fläche außerhalb `o*` trägt `m − 1 ≥ q − h − 1` zu `E(W)` bei. Also
  `P ≤ 8(q−1)/(q−h−1)·Σ_W E(W)`. **Hält.**
- **Summen.** Jede Fläche liegt in `C(q,2)` Viererwürfeln (zwei der `q` übrigen Richtungen).
  Also `Σ_W Σ_o B_o = C(q,2)R_V` und `Σ_W E = (1 − 1/μ₄(V))·C(q,2)R_V`. **Hält.**
- **Umformung.** `8·(1/2)·w = 4w`, also `P ≤ (4w + o(1))(1 − 1/μ₄)q²R`. Mit (5):
  `1 − 1/μ₄ ≥ w/(2(1−w)) − o(1)`, gleichwertig `μ₄ ≥ 2(1−w)/(2−3w) − o(1)` (exakt geprüft,
  einschließlich der Richtung der Äquivalenz). **Hält.**

**Einordnung gegenüber Lemma O (K10).** Lemma O mit `r = 4` und `𝓑 = V` gibt
`w + o(1) = R_V/R ≤ μ₄(V)/6`, also ohne jede Zusatzannahme `μ₄(V) ≥ 6w − o(1)`. Es ist
`6w ≥ 2(1−w)/(2−3w)` genau bei `9w² − 7w + 1 ≤ 0`, also für `w ≥ (7 − √13)/18 ≈ 0,1886`. Zusammen:

`μ₄(V) ≥ max(6w, 2(1−w)/(2−3w)) − o(1)`.

Für `w₀ = 2/C` ist (W9) die stärkere Schranke nur bei `C > 36/(7 − √13) ≈ 10,61`.
Die Folgerung „`μ₄(V) = 1 + o(1)` entscheidet Nr. 243“ trägt. Für `C < 12` folgt sie aber schon
aus Lemma O (`μ₄ = 1` gibt `w ≤ 1/6`). Neu durch (W9) ist sie für `C ≥ 12`. Der Satz der
Lieferung „keine Verbesserung des allgemeinen Lemma O“ ist richtig. Er sollte aber durch diese
Gegenüberstellung ersetzt werden, sonst wirkt (W9) für jedes `C` stärker.

## 6. Bemerkungen (Handargument, C)

**B1 (`h → ∞` ist erzwungen).** Aus (W8) und `T_Q ≤ T`: `h ≥ (2w − o(1))q/T`. Unter
`T = o(q)` und `w` von null getrennt folgt `h → ∞` auf jeder Fensterfolge, die die Voraussetzungen
von Nr. 242 erfüllt. Zusammen mit B1 der vorigen Gegenlese (`T h² = o(q²)`) ist das verträglich,
da `h = o(q)`.

**B2 (W7 ist nie schwächer als Nr. 242).** Für `m ≤ s` ist `m(m−1) ≤ s(m−1)`, also
`T_Q R ≤ s·R_{L<m≤s} ≤ s(R − R_V)`. Damit `T_Q ≤ max(1, (1 − w + o(1))s)` und
`q²/T_Q ≥ (1 + o(1))q²/((1−w)s)`. Die Skala aus (W7) ist also stets mindestens die aus Nr. 242.
Der Gewinn ist unbeschränkt genau bei `T_Q = o(s)`, im Bereich `h ≫ √q` also bei `T_Q = o(h)`,
wie die Lieferung sagt.

## 7. Textkorrekturen

- **K1 (§2.1, potentielle Benutzung):** Definieren: `G + L_j` enthält **genau eine** H-Fläche,
  diese liegt in `V` und hat die Orientierung `ij` oder `kj`. Festhalten, dass jedes gewählte
  Tripel mit Querfläche `G` eine potentielle Benutzung ist (`F + L_k = G + L_j`). Bei (2a) die
  Ungleichung `n_i(n_i−1) + n_k(n_k−1) ≤ q(q−1)` für `n_i + n_k ≤ q` hinschreiben.
- **K2 (§2.1, `p_d`):** `p_d = #{y ∈ S ∩ G : (F,k,y), (F′,k,y) gewählt}` definieren. Dann gilt
  `P = Σ_d p_d` mit Gleichheit und `p_d ≤ m_G` wegen `y ∈ G`.
- **K3 (§2.2):** Sagen, dass die Summe über alle kleinen Flächen jeder Orientierung läuft und
  `T_Q ≤ T` aus `s < q − h` folgt. Die Teilfamilienform von (W2) als Formel angeben:
  `(Σ_{𝓓′} p_d)² ≤ |𝓓′|·q(q−1)(1+1/L)T_Q R`.
- **K4 (§3.1):** Die Koordinatenrechnung für `F′ ⊆ W` und für die Rekonstruktion von `G`
  ausschreiben. `j ≠ l` begründen (verschiedene Benutzungen, verschiedene Würfel) und daraus
  `γ ∈ 𝓠` folgern.
- **K5 (§3.2):** Die Kapazität zählt Zeugenpaare `(d, y)`, nicht Paare `d`. Quelle der
  `q − 1` ist die „eine Wahl je Schicht“ (Gegenlese Nr. 241–243, K3). In (W4)
  `|𝓓_low| ≤ Σ_{γ niedrig} b_γ ≤ M_Q b₀` als Zwischenschritt nennen.
- **K6 (§4.2, Q-gap):** Quantorenreihenfolge ausdrücklich: `C ≥ 6`; feste `α > 0`, `η ≥ 0`
  unabhängig von `ε`; `δ = (A₀ − (2/3)η − √(2α/3))/2 > 0`; `ε₀(δ)` mit
  `2(w₀−ε)²/(1−w₀+ε) > A₀ − δ` für `ε < ε₀`; Q-gap für die Auswahl `V_ε` eines solchen `ε`
  (eine zulässige Auswahl genügt); dann `q → ∞`.
- **K7 (§4.1, Q-e):** Lemma S verlangt, dass jede Fläche getroffen ist; dann sind alle Summanden
  `m − 1 ≥ 0`. Bei der Gewichtung den Faktor `4·#{V-Flächen in W}` nennen.
- **K8 (§5.1, W8):** Die benutzten Eigenschaften nennen: Rechteckeigenschaft aus Schritt (c),
  `#(F,k) ≤ |V|q`, `N ≥ (w − o(1))qR` (also `N₁ = o(qR)`), `h ≥ 1`.
- **K9 (§5.1, Skalenvergleich):** „B1 erzwingt … `T = o(h)`“ ersetzen durch „Im Bereich von B1
  (`T h² = o(q²)`) gilt bei `h = Ω(q^{2/3})` automatisch `T = o(h)`“.
- **K10 (§5.3, W9):** Die Gegenüberstellung mit Lemma O ergänzen:
  `μ₄(V) ≥ max(6w, 2(1−w)/(2−3w)) − o(1)`; (W9) ist nur für `w < (7−√13)/18` (`C > 10,61`) die
  stärkere Schranke; „`μ₄ = 1 + o(1)` entscheidet Nr. 243“ ist für `C < 12` schon Lemma O. Die
  Zahl „genau vier Gruppen“ und die Injektivität der Umkehrung nennen.
- **K11 (§0, Registerfassung):** In allen drei Aussagen die vollständige Voraussetzungsliste
  aus §9 dieser Gegenlese nennen, insbesondere `N₁ = o(qR)` (wie K10 der vorigen Gegenlese) und
  „eine Wahl je Schicht“.

## 8. Begleitrechnung

`python3 -I scripts/fernziel/windschief_gegenlese/check.py`, 27 Zeilen Ausgabe, Exit 0.
`NEG=1` (Negativkontrolle) endet mit Exit 1. Prüfsummen in
[`SHA256SUMS`](../../scripts/fernziel/windschief_gegenlese/SHA256SUMS), dort auch `raw.txt`
(Ausgabe) und `neg.txt` (Negativkontrolle).

- **Teil 1 (exakt, Brüche):** (2a) für alle `q ≤ 200`; `m² ≤ (1+1/L)m(m−1)` für
  `1 ≤ L ≤ 60`; `M_Q = 2q(q−1)` je Fläche durch Abzählen für `q ≤ 12`; (W4) → (W1) an drei
  Parametersätzen; (W3), (3b), (W5), (W6), (W8), (W9) und die Richtung der Äquivalenz in (W9)
  auf 33 Werten von `w`; Vergleich (W9) mit `6w` aus Lemma O samt Kreuzungspunkt; Q-gap-Beispiel
  und eine passende Wahl von `ε` für `C ∈ {6, 8, 12, 20, 100}`.
- **Teil 2 (Geometrie, erschöpfend, ohne Array):** `F′ ⊆ F + L_k + L_l`, Rekonstruktion von `G`,
  Injektivität `d ↦ (γ, F′)` für `(q,n) ∈ {(3,5), (3,6), (4,5)}`; genau vier Gruppen je `(W,F)`.
- **Teil 3 (endliche Zählungen):** Tripel wie im Auswahllemma (eindeutige H-Fläche, Rechteck,
  `L < m ≤ s`, Schicht `m ≤ s`, eine Wahl je Schicht; ohne Wert- und Freiheitsfilter, `V = H`).
  Geprüft: jede Benutzung höchstens `n − 2` je `G`; jedes Zeugenpaar in `𝓓`; `P = Σ p_d`;
  `p_d ≤ m_G`; (2a), (W2), (3a), Injektion, `M_Q`, Kapazität `q − 1` je `γ`; (W4) für
  `b₀ ∈ {0,…,3}`; (W8)-Kette (Zahl der Querflächen ≤ fehlende Werte, Cauchy, Vielfachheit
  `≤ n − 2`, `a ≤ m_G`); (W9) (`Σ_W Σ_o B_o = C(n−2,2)R_V`, Ladung `≤ 8(q−1)` je Fläche,
  `P(m_min − 1) ≤ 8(q−1)ΣE`). Mengen: „Sterne“ (eine kleine Querfläche, mehrere fast volle
  Teilpermutationen an demselben Punkt, teils weitere Punkte auf anderen `k`-Schichten,
  `q ∈ {7, 9, 11}`, `n ∈ {6, 7}`, bis `P = 216`, bis 6 Zeugenpaare je `γ`) und die Pflanzmengen
  der vorigen Gegenlese. Die Mengen mit weiteren Punkten je `k`-Gerade sind nicht geradeneinfach.
  Sie dienen nur dazu, die Kapazität `q − 1` nicht trivial zu prüfen.
- **Negativkontrolle (`NEG=1`):** `M_Q` ohne Faktor 2, Rekonstruktion von `G` mit dem `l`-Wert
  aus `F′`, Ladungsschranke `(q−1)` statt `8(q−1)`. Alle drei schlagen an, Exit 1.
- Das Skript prüft Zählungen und Konstanten, keine Grenzwerte und keine Fensteraussage.

SHA-256: `check.py` `ee4a38ca1065b756c2708848e899f248c7c10f984ae00d79dc3629eb6ace40ce`,
Ausgabe `raw.txt` `1abca1a65cae5f567e45990adec7f76ba771ced7c11c1460084737468bf949cc`,
`neg.txt` `b9bd2007ec9a094b7cbc20ca58ca5221eaa08f7217857889bbb5a12a449ee624`. Python 3.13.18,
Standardbibliothek, Intel Xeon 2,30 GHz, 1 Thread. Erstlauf 2,57 s, Reproduktion 2,57 s
(bytegleich), zusammen 5,14 s. Kein Suchbudget, keine Kandidatensuche. Durchsatz und Bestwert
entfallen.

## 9. Empfehlung zur Belegart

Gemeinsame Voraussetzungsliste **(V)** für alle drei Nummern:

1. `S ⊆ [q]^{q+2}` echtes Array (jede Koordinaten-2-Fläche getroffen), **geradeneinfach**;
2. **Fenster** `d ≤ Cq^{q−2}` mit festem `C` (ohne Einschränkung `C ≥ 6`, sonst Nr. 237);
3. `h = o(q)`, `H = {F : m_F ≥ q − h}`;
4. `T = max(1, Σ_{F∉H} m_F(m_F−1)/R) = o(q)`;
5. `N₁ = o(qR)` (automatisch bei `h = O(√q)`, nach B1 der vorigen Gegenlese auch bei
   `T h² = o(q²)`);
6. Auswahl `V` nach [Orientierungen](R3_TQ_ORIENTIERUNGEN_ASTRA.md) §2 mit festem `0 < ε < 2/C`
   und Tripeln nach dem Auswahllemma, **eine Wahl je Schicht**; `s`, `L` wie dort,
   `T_Q = max(1, Σ_{L<m≤s} m(m−1)/R) ≤ T`.

| Nr. | Empfehlung | Registerfassung (Vorschlag) |
|---|---|---|
| 244 | **B** als bedingte Aussage (mit K1–K7, K11) | Unter (V): Für jedes feste `α > 0` gilt `P/(q²R) ≤ 2w·Pr_γ(b_γ > αq/T_Q) + √(2wα) + o(1)`, `γ = (F,k,i,l)` gleichverteilt über `F ∈ V`, `i ∈ dir F`, `k ≠ l ∉ dir F`, `b_γ` = Zahl der V-Flächen ∥ `il` in `F + L_k + L_l`. Folgerungen: (Q) `Pr(b_γ > αq/T_Q) → 0` für alle `α` ⇒ `P = o(q²R)` ⇒ kein Fenster (Nr. 243); (Q-e) `T_Q e₄(W)/q² → 0` in Wahrscheinlichkeit unter `γ` ⇒ (Q); (Q-gap) feste `α, η` mit `limsup Pr ≤ η`, `(2/3)η + √(2α/3) < 2w₀²/(1−w₀)`, `w₀ = 2/C`, für `V_ε` mit `ε < ε₀(α, η)` ⇒ Schranke mit festem Abstand (K13) ⇒ kein Fenster. Q, Q-e, Q-gap selbst sind offen (Nr. 247). |
| 245 | **B** als bedingte Aussage (mit K8, K9, K11) | Unter (V), mit `w* = 2/C − ε`, `p* = w*/(1−w*)`, `α* = w*p*²/2`: `Pr_γ(b_γ > α*q/T_Q) ≥ p*/2 − o(1)`, auf diesen `γ` gilt `e₄(F + L_k + L_l) ≥ (α* − o(1))q²/T_Q`; ferner `T_Q ≥ (2w − o(1))q/h`, also `q/T_Q = O(h)` und `h → ∞`. Die Skala `q²/T_Q` ist nie kleiner als `Ω(q²/s)` aus Nr. 242 (B2). |
| 246 | **B** als bedingte Aussage (mit K10, K11) | Unter (V): `μ₄(V) ≥ 2(1−w)/(2−3w) − o(1)`, zusammen mit Lemma O `μ₄(V) ≥ max(6w, 2(1−w)/(2−3w)) − o(1)`; (W9) ist die stärkere Schranke für `w < (7−√13)/18` (`C > 10,61`). Folgerung: `μ₄(V) = 1 + o(1)` schließt jedes Fenster aus (für `C < 12` schon nach Lemma O). |

Begründung für alle drei: Handbeweis ChatGPT (GPT-Familie), unabhängig gegengelesen von Claude
Opus (Modellwechsel erfüllt). Alle tragenden Schritte nachgerechnet, Konstanten exakt geprüft,
Zählkerne erschöpfend bzw. an gepflanzten Mengen. Kein Beweisfehler gefunden. Nr. 247 (Q, Q-gap
oder `μ₄(V) = 1 + o(1)` aus der Einkartenstruktur) bleibt offen.
