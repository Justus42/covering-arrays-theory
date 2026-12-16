# Gegenlese – Orientierungen an einer gemeinsamen Querfläche (Nr. 241–243)

R3/R4 · Gegenlese `TQ-ORIENTIERUNGEN` · Claude Opus (Claude Code) · Basis `196f0f1` ·
`CA(q^q+d; q,q+2,q)` · Handprüfung, kein Suchlauf.

**Gegenstand:** [`R3_TQ_ORIENTIERUNGEN_ASTRA.md`](R3_TQ_ORIENTIERUNGEN_ASTRA.md) (Codex/Astra),
SHA-256 `85a724744e21383a0d78a3a36de5ec39c210070b3d31d146f046354b5ab8f61c`, stimmt mit
[Nachtrag 69](R3_TQ_ABNAHME_2_CLAUDE.md) überein. Geprüft: §1 (Aussage, Tabelle), §2
(Voraussetzungen, Auswahllemma), §3 ((2), (3), (4)), §4 (Rechteck, harmonisches Mittel,
Überschussfolgerung), §5 ((5) und Folge für einzelne Würfel), §6 nur die Zielaussage.

**Benutzt:** [Nr. 215 §§2–3](R3_TQ_UEBER_KLASSE_A_ASTRA.md) mit
[Gegenlese](R3_TQ_GEGENLESE_UEBER_A_OPUS.md) (insbesondere K3, K4 und die Summation von `N₁`),
[Nr. 229 §§2–3](R3_TQ_LINEARE_TEILPERM_ASTRA.md), [Opus K6](R3_TQ_GEGENLESE_ASTRA_LINIE_OPUS.md),
[Fable §§2–4](claude/R3_TQ_DUENN_GETEILT_FABLE.md) (Lemma S, O, Satz D1),
[Gemini K1–K5](R3_TQ_GEGENLESE_DUENN_GETEILT_GEMINI.md), K3′ und Lemma R aus
[`THEOREMS.md`](../THEOREMS.md). Die Lieferung, `THEOREMS.md`, `RUN_LOG.md` und `STATUS.md`
wurden nicht verändert.

**Begleitrechnung (keine Suche):**
[`scripts/fernziel/orientierungen_gegenlese/check.py`](../../scripts/fernziel/orientierungen_gegenlese/check.py)
prüft exakt mit Brüchen die Konstanten und Ungleichungen aus (2)–(5) und an gepflanzten
Mengen die kombinatorischen Kerne von (2), (3), §4 und (5). Einzelheiten in §6.

## 0. Ergebnis

| Nr. | Aussage | Ergebnis | Fundstellen |
|---|---|---|---|
| 241 | Geradeneinfach, `h = ⌊c√q⌋`, `c > 1`, `T = o(q)` ⇒ `liminf d/q^{q−2} ≥ K(c) = 2(1+u⁻¹+u⁻²)`, `u = 1−c⁻²`; Überschussfolgerung für `C < K(c)` | **trägt mit Korrektur (Text)** | §2 Auswahllemma, (2), (3), (4), §4; K1–K9 |
| 242 | Unter §2 einschließlich `N₁ = o(qR)`: `P ≥ (2w²/(1−w) − o(1))q²R` geordnete windschiefe Paare mit Zeugen; `e₄(W) = Ω(q²/s)` auf einem festen Anteil der Viererwürfel | **trägt mit Korrektur (Text)**, Voraussetzung `N₁ = o(qR)` gehört in die Registerfassung | §5; K10–K12 |
| 243 | Skizze: `P = o(q²R)` (mit `N₁ = o(qR)`) schließt das Fenster aus | **Implikation trägt** mit Präzisierung K13; Zielaussage selbst offen | §6 |

Einen Beweisfehler habe ich nicht gefunden. Alle tragenden Schritte habe ich einzeln
nachgerechnet. Die Korrekturen K1–K13 machen knappe Stellen explizit. Inhaltlich wichtig
sind K10 (Voraussetzung `N₁` in der Registerfassung von Nr. 242) und K13 (Lesart von „jedes
Fenster“ in Nr. 243). Zusätzlich habe ich beobachtet: `N₁ = o(qR)` folgt aus Nr. 215 schon
unter `T·h² = o(q²)`, nicht nur bei `h = O(√q)` (Bemerkung B1, §5).

## 1. §2: Voraussetzungen aus Nr. 215 und Auswahllemma (Punkt 1): trägt

### 1.1 Voraussetzungen

- **Auswahl `V`, Anteil `w`.** Mit `A = √(Tq)` gilt `T ≪ A ≪ q` genau bei `T = o(q)`.
  Die wertvollen H-Flächen mit `E_F ≥ A` sind nach Nr. 215 §2 höchstens
  `O_ε(TR/(Aq)) = O_ε(√(T/q))·R/q = o(R/q)` Stück. Jede trägt `v ≤ q²`, zusammen `o(qR)`.
  Restflächen tragen `Σv ≤ Σ min(a,b)(m−1) ≤ TR` (bei `M = 1` ist `(a+b)(m−1)/2 = m(m−1)`,
  also stimmt `T` aus §1 mit Nr. 215 überein). Nicht wertvolle Flächen tragen `≤ εqR`.
  Mit K3′ im Fenster, `Σv ≥ (2/C − o(1))qR`, und `v(F) ≤ q(m_F−1) ≤ q²` folgt
  `|V|q² ≥ (2/C − ε − o(1))qR`, also `w ≥ 2/C − ε − o(1)`. Wegen `q−h ≤ m_F ≤ q`
  ist `R_V = (w+o(1))R`. **Hält.**
- **D-Schranke.** Für jede der `2q` Geraden `l` von `F` ist
  `D(l) = 1 + #{c außen : l + L_c ∈ H}`. Eine solche Richtung `c` ist dicht
  (höchstens `k_F ≤ 4/ε` Stück, [GL Nr. 215 K3](R3_TQ_GEGENLESE_UEBER_A_OPUS.md))
  oder wird in `e_F(l)` gezählt. `e` ist in Nr. 215 §2 für **alle** Geraden definiert.
  Also `D(l) ≤ 1 + 4/ε + e_F(l)` auch für leere `l`, `Σ_l e_F(l) = E_F < A`. **Hält.**
- **Freie Richtungen.** Jede `ik`- bzw. `jk`-Fläche des Würfels `F + L_k` schneidet `F`
  in einer Geraden. „Frei“ (keine H-Querfläche durch eine Gerade von `F`) heißt also: keine
  H-Fläche parallel zu `ik` oder `jk` im Würfel. Nicht frei sind höchstens
  `k_F + E_F < 4/ε + A = o(q)` Richtungen. **Hält.**
- **`N₂`.** Nach Nr. 215 §3 (und GL §3) gilt `N₂ ≤ (1+K_ε)·2TR + 4AUR` mit `U ≤ M = 1`,
  also `N₂ = O_ε((T+A)R) = o(qR)`. **Hält.**
- **`N₁`.** Nr. 215 §3, „Eine Gerade, Fall I“, mit `Z = √A` gibt
  `N₁ ≤ 2N₂ + O_ε((1+√A)·h·R)`. Die drei Teile (Gruppen `n ≤ b`; `n > b`, `e_g ≤ Z`;
  `e_g > Z`) benutzen nur `m_G ≤ (2h+1)M`, die D-Schranke und `|V| ≤ 2R/q`.
  Der Kapazitätsschluss `h²M ≤ (1−γ)q` wird **nicht** benutzt. Für `h = ⌊c√q⌋` ist
  `√A·h = O(√(Aq)) = o(q)` und `h = o(q)`, also `N₁ = o(qR)`. **Hält, wie behauptet.**
  Die Begründung „da `(1+√A)h = o(q)`“ ist genau die nötige Bedingung (siehe B1).

### 1.2 Auswahllemma

Ausgangszahl: `|V|·(q − k_F − E_F)·(q−1) = (w + o(1))qR` Paare `(F,k)` mit Schicht. Jede
der `q−1` Schichten außerhalb `F` ist getroffen. Verluste:

| Schritt | Begründung | Verlust |
|---|---|---|
| (a) weitere parallele H-Fläche `F′` | `F′` ist Teilpermutation mit `m′ ≥ q−h`. Höchstens `h` Punkte haben einen fehlenden `i`-Wert von `F`, höchstens `h` einen fehlenden `j`-Wert. Also `≥ q−3h` Punkte in `N₂`. | `≤ N₂/(q−3h)` Paare, je `≤ q−1` Wahlen: `o(qR)` |
| (b) Schicht mit `m > s` | `≥ m − 2h > s − 2h` Punkte in `N₂` | `≤ N₂/(s−2h) ≤ N₂` |
| (c) gewählter Punkt in `N₁ ∪ N₂` | verschiedene Wahlen sind verschiedene Tripel | `≤ N₁ + N₂` |
| (d) Querfläche mit `m > s` | siehe unten | `≤ 2N₁` |
| (e) Querfläche mit `m ≤ L` | `≤ h` Kandidaten je Orientierung, je `≤ L` Wahlen | `≤ 2hL ≤ 2√(hq) = o(q)` je Paar, zusammen `o(qR)` |

Zu (d): Nach (c) liegt jede Projektion `x` im Rechteck. Die `ik`-Querfläche `G_β` durch `y`
hat `β = y_j` unter den fehlenden `j`-Werten von `F`. Ihre Schnittgerade mit `F` ist leer,
also liegen alle `m` Punkte außerhalb von `F`. Höchstens `h` davon projizieren ins
Rechteck (je fehlendem `i`-Wert eine `k`-Gerade von `G_β`, `M = 1`). Die übrigen
`> s − h ≥ 3h` Punkte projizieren auf eine Position mit genau einer belegten Geraden, liegen
also in `N₁`. Jeder `N₁`-Punkt liegt in genau einer `ik`- und einer `jk`-Querfläche des
Würfels. Damit ist die Zuordnung injektiv, und der Verlust ist höchstens `2N₁`. Die Lieferung
schreibt `2(N₁+N₂)`. Das ist richtig, aber `N₂`-Punkte kommen in diesen Flächen nicht vor (K2).

Ergebnis: `N ≥ (w − o(1))qR`. Oben gilt `N ≤ |V|q(q−1) ≤ wqR`. Hier wird „eine Wahl je
Schicht“ gebraucht. In jedem benutzten Würfel ist `F` die einzige H-Fläche: Freiheit für die
Querorientierungen, (a) für die Parallelschichten. Die Querflächen durch `y` haben
`L < m ≤ s`, die Schicht durch `y` hat `m ≤ s`. **Das Lemma trägt.**

Zu Punkt 1 des Auftrags: Die Verwerfungen über `N₂` und `N₁` kosten zusammen höchstens
`(q−1)N₂/(q−3h) + 2N₂ + 3N₁ = o(qR)` Wahlen. Dazu kommen (e) und die nicht freien Richtungen.

## 2. (2): Sperre beider Orientierungen (Punkt 2): trägt

Fixiere `y ∈ S` und eine kleine Querfläche `G ∥ ik` durch `y`. Für eine dritte Richtung
`j ∉ {i,k}` (es gibt `q` solche) ist der Würfel `G + L_j = y + L_i + L_j + L_k` festgelegt.
Er enthält höchstens eine H-Fläche. Ein Tripel mit diesem `y` und diesem Würfel hat diese
Fläche als `F`. Damit liegt auch die Außenrichtung fest, also gibt es **höchstens ein Tripel
je `j`**.

- **Fall `F ∥ ij`, Außenrichtung `k`:** Die Querflächen sind `ik` (= `G`) und `jk`, die
  Schicht ist `ij`. Nach dem Lemma gilt `m ≤ s` für die `jk`- und die `ij`-Fläche durch `y`.
- **Fall `F ∥ kj`, Außenrichtung `i`:** Die Querflächen sind `ik` (= `G`) und `ij`, die
  Schicht ist `kj`. Wieder gilt `m ≤ s` für die `ij`- und die `kj`-Fläche durch `y`.

In beiden Fällen müssen die `ij`- und die `kj`-Fläche durch `y` klein sein. `r_i(y)` zählt
die `j′ ≠ i` mit großer `ij′`-Fläche. Darunter ist `k` nicht, da `m_G ≤ s`. Ebenso ist `i`
nicht unter den von `r_k(y)` gezählten. Beide Mengen liegen also unter den `q` Kandidaten
für `j`, und es fallen mindestens `b = max(r_i(y), r_k(y))` aus. **Hält.**

**Gewichtung.** Die Außenrichtung jedes Tripels, das `G` benutzt, ist eine der beiden
Richtungen von `G`, also `i` oder `k`. Daher ist `z ∈ {r_i(y)/Q, r_k(y)/Q}` und `z ≤ b/Q`.
Das `z` gehört zur tatsächlichen Außenrichtung, wie in der Lieferung. Zudem ist
`z ≤ (Q−2)/Q < 1`, weil beide Querrichtungen klein sind. Die Last je `(G,y)` ist höchstens
`(q−b)·Q/(Q−b) ≤ Q`. Summiert über die `Σ_{L<m≤s} m_G` Paare `(G,y)` ergibt das
`2Σ 1/(1−z) ≤ Q(1+1/L)R_{L<m≤s}`, denn `m/(m−1) ≤ 1 + 1/L` für `m ≥ L+1`.

**Jensen.** `t ↦ 1/(1−t)` ist konvex auf `[0,1)`, also `Σ 1/(1−z) ≥ N/(1−a)`. **Hält.**

**Trennung von 1.** Die V-Flächen haben `m ≥ q−h > s`, also
`R_{L<m≤s} ≤ R − R_V = (1−w+o(1))R`. Aus (2) folgt
`1 − a ≥ 2w/(1−w) − o(1) ≥ 2w − o(1)`. Die Lieferung sagt das nur qualitativ (K5).

## 3. (3): große Flächen (Punkt 3): trägt

- **Schranke je Gerade.** Ein Tripel mit Punkt `y` auf `g` und Außenrichtung `k` (= Richtung
  von `g`) verlangt kleine `ik`- und `jk`-Flächen durch `y`. Also liegen `i, j` unter den
  `Q − r(g)` Richtungen `≠ k` mit kleiner Fläche. Das Paar `{i,j}` legt den Würfel
  `g + L_i + L_j` fest, darin `F` als einzige H-Fläche, und `y` ist der einzige Punkt von `g`.
  Also `N_g ≤ C(Q−r(g), 2)`. **Hält.**
- **Konvexschritt.** `z′ ≥ z − λ`, `f` wachsend und konvex, also
  `N f((a−λ)₊) ≤ N f(E z′) ≤ Σ f(z′)`. Alle Tripel auf `g` haben dasselbe `z`, also
  `Σ f(z′) = Σ_{r(g)≥λQ} N_g f(r/Q)`. Weiter gilt
  `C(Q−r,2)·rQ/(Q−r)² ≤ Qr/2`. Exakt geprüft für `Q ≤ 600`. **Hält.**
- **Abzug der V-Flächen.** Es gilt `Σ_g r(g) = Σ_{m>s}(a+b) = Σ_{m>s} 2m ≤ 2(1+1/s)R`.
  Zerlege
  `Σ_{r(g)≥λQ} r(g) ≤ Σ_{G∉V, m>s} 2m_G + Σ_{r(g)≥λQ} #V(g)`.
  Der erste Teil ist höchstens `2(1+1/s)(R_{m>s} − R_V)`. Für den zweiten: Es gibt
  höchstens `2(1+1/s)R/(λQ)` Geraden mit `r ≥ λQ`. Durch jede gehen höchstens
  `D(g) ≤ 1 + 4/ε + A = o(q)` V-Flächen, gemessen an einer V-Fläche durch `g`. Also ist der
  zweite Teil `o(R)`. Mit dem Faktor `Q/2` folgt (3). Das ist dieselbe Zweischritt-Fassung
  wie [Opus K6](R3_TQ_GEGENLESE_ASTRA_LINIE_OPUS.md). Die Lieferung fasst beide Schritte in
  einen Satz, „davon“ ist dort mehrdeutig (K6). **Hält.**

## 4. (4) und §4 (Punkt 4): trägt

**Zusammenführung.** Die Größenbereiche `m ≤ L`, `L < m ≤ s`, `m > s` sind disjunkt, und `V`
liegt in `m > s`. Also gilt
`R ≥ R_V + R_{L<m≤s} + (R_{m>s} − R_V)`.
Mit `N/Q = (w+o(1))R` liefert (2) für den zweiten Summanden `≥ (2w/(1−a) − o(1))R`.
Hier wird die Trennung von 1 benutzt. (3) liefert für den dritten
`≥ (w f((a−λ)₊) − o(1))R`. Zusammen
`1 ≥ w(1 + 2/(1−a) + f((a−λ)₊)) − o(1)`. Auf einer Teilfolge mit `a → a* < 1` folgt (4)
für jedes feste `λ`. Danach `λ ↓ 0` (Stetigkeit von `f`). Die Identität
`1 + 2/(1−a) + a/(1−a)² = 1 + 1/(1−a) + 1/(1−a)²` ist exakt geprüft. Der Klammerausdruck
wächst in `a`. Aus `a* ≥ θ` und `w ≥ 2/C − ε − o(1)` folgt
`(2/C − ε)(1 + (1−θ)⁻¹ + (1−θ)⁻²) ≤ 1`, dann `ε ↓ 0`. **Hält.** Die Reihenfolge der
Grenzübergänge (Teilfolge, `λ`, `ε`) und die gemeinsame Tripelmenge sollten im Text stehen
(K7).

**Streichung in §4.** Die leeren Geraden von `F` sind höchstens `2h`. Ihre D-Summe ist
höchstens `2h(1+4/ε) + A = O_ε(h+A)`. Also tragen höchstens `O_ε(Z)` von ihnen mehr als
`Z = √(h+A)` H-Flächen. Je `(F,k)` liegen auf einer solchen Geraden höchstens `h`
Rechtecktripel (eine `k`-Gerade je Position, `M = 1`). Verlust `O_ε(Zh) = o(q)` je Paar, da
`Z = o(√q)`. **Hält.**

**Grad `Z` je `(g,x)`.** Alle `F ∥ ij` eines Tripels mit diesem `(g,x)` enthalten die Gerade
`x + L_i`. Nach der Streichung trägt sie höchstens `Z` H-Flächen. Daraus folgt der Grad
`≤ Z`, also höchstens `QZ/2` Kanten, je Kante ein Tripel. **Hält.**

**`E t(x) ≤ 1 + Qa + o(q)`.** Es ist `t − 1 − r ≤ #{belegte i ≠ k mit kleiner
`ik`-Fläche}`. `r(g)` kann nämlich auch Richtungen zählen, deren Gerade durch `x` leer ist.
Daher reicht die einseitige Ungleichung. Jede solche Richtung gibt eine leere Position mit
zwei belegten Geraden in einer Fläche mit `m ≤ s`, mit einer der zwei Geraden als `g`. Also
`Σ_{g,x}(t−1−r)₊ ≤ 2Σ_{m≤s} m(m−1) ≤ 2sR`. Mal `QZ/2` ergibt `QZsR`. Geteilt durch
`N = Θ(qR)` bleibt `O(Zs) = o(q)`, da `Z = o(√q)` und `s = O(√q)`. Mit `E r = Qa` folgt die
Behauptung. **Hält** (K8 für die einseitige Ungleichung).

**Harmonisches Mittel.** Je `(F,x)` mit `x` im Rechteck gibt es höchstens `t(x)`
Außenrichtungen, denn die beiden Geraden in `F` sind leer und die `k`-Gerade durch `x`
ist belegt. Je Richtung gibt es höchstens eine Wahl. Also
`Σ 1/t ≤ #(F,x) ≤ |V|h²` und `E t ≥ N/(|V|h²)`. Wegen `N = |V|q² + o(qR)` und `w` von 0
getrennt ist das `(1 − o(1))q²/h² ≥ (1/c² − o(1))q`. Mit dem vorigen Absatz folgt
`a ≥ 1/c² − o(1)`, also `a* ≥ 1/c²` und `C ≥ K(c)`. **Hält.**

**Tabelle und Gewinn.** `K(√2) = 14`, `K(2) = 74/9`. Nr. 229 gibt 6 bzw. `26/9`, die Skizze
Nr. 240 10 bzw. `62/9`. `K(c) − (6 + 2c²/(c²−1)²) = 4/(c²−1)`. Alles exakt geprüft.
`K(c) → ∞` für `c ↓ 1` und `K(c) → 6` für `c → ∞`, verträglich mit D1.

**(1) aus der Fensteraussage.** Gälte `d/q^{q−2} ≤ K(c) − δ` auf einer Teilfolge mit
`T = o(q)`, so wäre das eine Fensterfolge mit `C = K(c) − δ/2 < K(c)`. Widerspruch. **Hält.**

**Diagonalargument.** Negation: Es gibt ein `C < K(c)`, so dass für alle `α, β > 0`
beliebig große Gegenbeispiele existieren. Wähle für `α = β = 1/j` ein Gegenbeispiel mit
`q_j > q_{j−1}`. Außerhalb `H` gilt `m ≤ q − ⌊c√q⌋ − 1 < q − c√q`. Flächen mit `m < q_j/j`
tragen `m(m−1) ≤ (q_j/j)(m−1)` zum Zähler von `T` bei. Die übrigen außerhalb `H` tragen
`≤ q_j·(β R)`. Also `T ≤ max(1, 2q_j/j) = o(q_j)`, und (1) widerspricht `d ≤ Cq^{q−2}`.
**Hält.** `α, β` sind nicht explizit, wie bei Nr. 229 (K9).

## 5. (5) (Punkt 5): trägt

- **Gruppen.** Eine Benutzung von `(G,y)` mit `G ∥ ik` und gemeinsamer Richtung `i` ist ein
  Tripel `(F,k,y)` mit `F ∥ ij`, denn die Außenrichtung ist die andere Richtung von `G`. Nach
  §2 der Gegenlese gibt es je `j` höchstens eines. Jedes Tripel liegt in genau zwei Gruppen,
  also `Σn = 2N`. Die Zahl der Gruppen ist
  `2Σ_{L<m≤s} m_G ≤ 2(1+1/L)R_{L<m≤s} ≤ 2(1+1/L)(R − R_V)`. **Hält.**
- **Cauchy.** `Σn(n−1) ≥ (2N)²/#Gruppen − 2N`. Mit `N = (w+o(1))qR` und
  `R − R_V = (1−w+o(1))R` ist das `(2w²/(1−w) − o(1))q²R`. Der Nenner ist von 0 getrennt,
  da `1 − w ≥ 2w − o(1)` (§2 der Gegenlese). **Hält.**
- **Ausschluss gleicher `k`-Werte.** Zwei Benutzungen `(F,k,y)` mit `F ∥ ij` und
  `(F′,k,y)` mit `F′ ∥ il` in derselben Gruppe. Bei gleichem `k`-Wert gehen beide durch
  dieselbe Projektion `x` und enthalten `x + L_i`. Dann ist `F′ = x + L_i + L_l ⊆ F + L_l`
  eine H-Fläche der Orientierung `il`, also eine Querfläche dieses Würfels. Damit ist `l`
  nicht frei für `F`. Das betrifft höchstens `k_F + E_F < 4/ε + A = o(q)` Richtungen `l`.
  Je `l` gibt es höchstens einen Partner, denn die `j` sind in der Gruppe verschieden.
  Verlust `≤ 2N·o(q) = o(q²R)`. Bei verschiedenem `k`-Wert sind `F` und `F′` disjunkt und
  haben verschiedene Orientierungen. **Hält.**
- **Folge für einzelne Würfel.** Ein Erfolg ist ein Paar (Benutzung, `l`) mit Partner. Da
  `l` den Partner festlegt, ist die Zahl der Erfolge genau `P`. Daraus die Quote
  `P/(2N(q−1)) ≥ w/(1−w) − o(1) =: p₀ − o(1)`. Sie ist `≤ 1`, verträglich mit `w ≤ 1/3`
  aus (4). Gruppen `(F,k,i,l)`, gewichtet mit ihrer Punktzahl `n ≤ q−1`: Gruppen mit Quote
  `< p₀/2` haben zusammen weniger als `(p₀/2)Σn` Erfolge. Die übrigen haben also
  mindestens `(p₀/2 − o(1))Σn` Erfolge und, da die Quote `≤ 1` ist, mindestens diesen
  Gewichtsanteil. Paare `(F,k)` mit weniger als `q/2` Wahlen
  sind `o(R)` Stück, da insgesamt nur `o(qR)` Wahlen fehlen. In den übrigen guten Gruppen
  gibt es `≥ p₀q/4` erfolgreiche Punkte. Ein Partner `F′ ∥ il` hat `j`-Wert `y_j`. Damit
  legt er `G` fest, und `G` enthält höchstens `s` Punkte. Also gibt es `≥ p₀q/(4s)`
  verschiedene parallele V-Flächen der Orientierung `il` im Viererwürfel `W = F + L_k + L_l`.
  Nach Lemma S folgt `e₄(W) ≥ (p₀q/(4s))(q−h−1) = Ω(q²/s)`. Der Schritt von „gewichtet“
  auf „gleichverteilt über `(F,k,i,l)`“ trägt, weil fast alle Gruppen zwischen `q/2` und
  `q−1` Punkte haben. **Hält** (K12: Konstanten angeben).

**B1 (Bemerkung, Handargument, C).** In Nr. 215 ist `A` frei mit `T ≪ A ≪ q`, und `N₁`
braucht nur `(1+√A)h = o(q)`. Für `h = o(q)` mit `T·h² = o(q²)` wähle
`T ≪ A ≪ min(q, q²/h²)`, zum Beispiel `A = √T·q/h` bei `√T ≪ h` (im Bereich `h ≫ √q` stets erfüllt). Dann gilt
`N₁ = O((T+A)R) + O((1+√A)hR) = o(qR)`. Die Auswahl in §2 bleibt mit diesem `A` gültig,
denn die D-Schranke braucht nur `A = o(q)`. Für `√q ≪ h = o(q)` ist `N₁ = o(qR)` also schon
unter `T = o(q²/h²)` gesichert, nicht erst nach einer neuen Kontrolle. Bei `T = o(q)` allein
bleibt die Lücke, wie in §6 und §7 der Lieferung angegeben. Diese Beobachtung ändert keine
der geprüften Aussagen. Sie verkleinert die offene Stelle in Nr. 243.

## 6. Nr. 243: Zielaussage (nur Implikation geprüft)

Sei `√q ≪ h = o(q)` und eine Fensterfolge `d ≤ Cq^{q−2}` mit `T = o(q)` (zu `H_h`) und
`N₁ = o(qR)`. (5) gilt für **jede** zulässige Auswahl nach §2. Für ein festes
`ε < 2/C` ist `w ≥ w₀ − ε − o(1)` mit `w₀ = 2/C`, und `2w²/(1−w)` wächst in `w`. Gilt für
eine zulässige Auswahl `P = o(q²R)`, so folgt `w → 0`. Das ist ein Widerspruch. Es genügt
sogar `P ≤ (2w₀²/(1−w₀) − δ)q²R` mit festem `δ > 0`, wenn `ε` klein genug ist.
**Die Implikation trägt.** Sie ist ein direktes Korollar von Nr. 242.

Präzisierung (K13): „jedes Fenster ausschließen“ heißt hier, jede Fensterfolge mit
`T = o(q)` auszuschließen. Eine Überschussfolgerung wie in §1 folgt daraus mit demselben
Diagonalargument, wenn die Schranken für `N₁` und `P` auf **allen** Folgen mit
`T = o(q)` bewiesen sind. Mit B1 statt einer `N₁`-Kontrolle erhält man nur Folgen mit
`T = o(q²/h²)`, also eine Folgerung mit `α + β → 0` der Ordnung `q/h²`. Die Zielaussage
`P = o(q²R)` selbst ist unbewiesen. Nr. 243 bleibt eine Skizze.

## 7. Textkorrekturen

- **K1 (§2, Voraussetzungen):** Die Quellen in Nr. 215 einzeln nennen. `A = √(Tq)` mit
  `T ≪ A ≪ q`. `k_F ≤ 4/ε` nach GL Nr. 215 K3. D-Schranke für alle `2q` Geraden,
  `D(l) = 1 + #{c : l + L_c ∈ H}`. `N₂ ≤ (1+K_ε)2TR + 4AR`.
  `N₁ ≤ 2N₂ + O_ε((1+√A)hR)` braucht nur `(1+√A)h = o(q)`, nicht `h²M ≤ (1−γ)q`.
- **K2 (§2, Lemma):** Die Ausgangszahl `|V|(q−k_F−E_F)(q−1)` und die Verlustbilanz (a)–(e)
  ausschreiben, wie in der Tabelle in §1.2. Bei (d) die injektive Zuordnung nennen: Jede
  große Querfläche hat höchstens `h` Wahlen und mehr als `s − h ≥ 3h` `N₁`-Punkte. Jeder
  `N₁`-Punkt liegt in genau einer Querfläche je Orientierung. Die Schranke ist `2N₁`, denn
  `N₂`-Punkte liegen nicht in diesen Flächen.
- **K3 (§2, Lemma):** Sagen, wofür „eine Wahl je Schicht“ gebraucht wird: für
  `N ≤ |V|q(q−1)`, also `N = (w+o(1))qR`, und für die Gruppengrößen `≤ q−1` in (5).
- **K4 ((2)):** Zwei Sätze ergänzen. (i) `r_i(y)` zählt `k` nicht und `r_k(y)` zählt `i`
  nicht, da `m_G ≤ s`. Die `b` gesperrten Richtungen liegen also unter den `q` Kandidaten.
  (ii) Die Außenrichtung jedes Tripels an `G` ist `i` oder `k`. Daher `z ≤ b/Q`, und
  `z ≤ (Q−2)/Q < 1`.
- **K5 ((2)):** „`1−a` bleibt von null getrennt“ quantitativ schreiben:
  `1 − a ≥ 2w/(1−w) − o(1)`, aus `R_{L<m≤s} ≤ R − R_V`. Dieselbe Schranke gibt
  `1 − w ≥ 2w − o(1)` für (5).
- **K6 ((3)):** Den V-Abzug in zwei Schritten schreiben, wie in §3 der Gegenlese, analog zu
  Opus K6. „Jede mit V-Beitrag trägt höchstens `1+4/ε+A` davon“ ersetzen durch „Durch jede
  solche Gerade gehen höchstens `D(g) ≤ 1+4/ε+A` V-Flächen“.
- **K7 ((4)):** Die Zerlegung `R ≥ R_V + R_{L<m≤s} + (R_{m>s} − R_V)` und die beiden
  unteren Schranken ausschreiben. Festhalten: `N`, `a`, (2), (3) und §4 beziehen sich auf
  dieselbe Tripelmenge **nach** der Streichung in §4. Reihenfolge der Grenzübergänge:
  Teilfolge mit `q → ∞`, dann `λ ↓ 0`, dann `ε ↓ 0`.
- **K8 (§4):** Die Ungleichung `(t−1−r)₊ ≤ #{belegte Richtungen mit kleiner Fläche}` als
  einseitig kennzeichnen, weil `r` auch Richtungen mit leerer Geraden durch `x` zählt.
  „Geordnetes Paar“ erklärt den Faktor 2. Für `Zs = o(q)` die Größen nennen:
  `Z = o(√q)`, `s = O(√q)`.
- **K9 (§4, Überschussfolgerung):** Die Negation ausschreiben (festes `C < K(c)`, für alle
  `α, β` beliebig große Gegenbeispiele). `T ≤ max(1, 2q_j/j)`. Ergänzen: `α, β` sind nicht
  explizit.
- **K10 (Nr. 242, Register):** Die Registerfassung muss „unter den Voraussetzungen von §2
  einschließlich `N₁ = o(qR)`“ enthalten, analog zu Gemini K4 bei Nr. 237. Bei
  `h = O(√q)` ist das automatisch erfüllt, nach B1 auch bei `T·h² = o(q²)`.
- **K11 ((5), Cauchy):** Den Nenner `#Gruppen ≤ 2(1+1/L)(R − R_V) = (2(1−w)+o(1))R` und
  `−Σn = O(qR)` ausschreiben. Beim Ausschluss gleicher `k`-Werte sagen, dass `F′` eine
  **Querfläche** von `F + L_l` ist. Daraus folgt, dass `l` nicht frei ist.
- **K12 ((5), Folge):** Die Konstanten angeben: Quote `p₀ = w₀/(1−w₀)` mit
  `w₀ = 2/C − ε`. Gewichtsanteil `≥ p₀/2 − o(1)` der Gruppen mit `≥ p₀q/4` Erfolgen.
  `e₄(W) ≥ (p₀/(4s))q(q−h−1)`. Die Partner sind V-Flächen.
- **K13 (§6, Nr. 243):** Wie in §6 der Gegenlese. Die Zielaussage betrifft Fensterfolgen
  mit `T = o(q)`. Die Schranke mit festem Abstand mit `w₀ = 2/C` statt `w` formulieren.
  Eine zulässige Auswahl genügt. B1 als bekannten Teilbereich für `N₁` vermerken.

## 8. Begleitrechnung

`python3 -I scripts/fernziel/orientierungen_gegenlese/check.py`, 29 Zeilen Ausgabe.

- **Teil 1 (exakt, Brüche):** Identität in (4) auf 100 Werten. `K(c)`, Nr. 229, Skizze 240
  und Gewinn `4/(c²−1)` für `c² ∈ {2, 4, 3/2, 9/4, 10}`. Lastschranke aus (2) für alle
  `0 ≤ b ≤ q ≤ 300`. Konvexschranke aus (3) für alle `Q ≤ 600`, `r ≤ Q−2`. Cauchy-Konstante
  und Quote aus (5).
- **Teil 2 (endliche Zählungen):** Tripel wie in §2 der Lieferung: eindeutige H-Fläche im
  Würfel, Rechteckpunkt, Querflächen `L < m ≤ s`, Schicht `m ≤ s`. Ohne Wertfilter, ohne
  Freiheitsausschluss, mit und ohne „eine Wahl je Schicht“. Geprüft wird: je `(G,y)`
  höchstens `q − b` Tripel, verschiedene dritte Richtungen, `z ≤ b/Q`, Last `≤ Q`. Ferner
  `Σ 2/(1−z) ≤ Q Σ m_G`, je `g` höchstens `u(g)·C(Q−r,2)` Tripel und je `(F,x)` höchstens
  `u·t(x)` Tripel. In (5) wird geprüft: Bei gleichem `k`-Wert liegt der Partner als
  H-Querfläche in `F + L_l`.
  - Gepflanzte Mengen (Teilpermutationen plus Rauschen, Seeds 1–4, `q ∈ {7,9,11}`,
    `n ∈ {5,6}`): 5–41 Tripel je Lauf, alle Zusicherungen halten.
  - Zeugenkonfiguration (`q = 7`, `n = 6`): zwei Ausgangsflächen `ij`, `il` an derselben
    `ik`-Querfläche und demselben Punkt. Eine große `k4`-Fläche sperrt `j = 4`. Bei
    verschiedenen `k`-Werten gibt es 2 geordnete Paare, beide gezählt. Bei gleichem
    `k`-Wert gibt es 4, alle als „`l` nicht frei“ erkannt.
  - `CA(328;4,6,4)`: keine Tripel, denn bei `q = 4` hat kein Würfel eine einzige H-Fläche.
    Das ist ein Kleinfall, kein Befund.
- Das Skript prüft Zählungen und Konstanten, keine Grenzwerte und keine Fensteraussage.

SHA-256 der Standardausgabe (LF):
`1fc323668bd810dbbd83632228f6aa12731dbfcf759b2cdc3bd3692280d0d5f9`. Python 3.13.18,
Standardbibliothek, Intel Xeon 2,10 GHz, 1 Thread. Erstlauf 2,10 s, Reproduktion 2,49 s
(bytegleich), zusammen 4,59 s. Kein Suchbudget, keine Kandidatensuche. Durchsatz und
Bestwert entfallen.

## 9. Empfehlung zur Belegart

| Nr. | Empfehlung | Begründung |
|---|---|---|
| 241 | **B** (mit K1–K9) | Handbeweis Codex/Astra (GPT-Familie), unabhängig gegengelesen von Claude Opus. Alle Schritte von §2–§4 nachgerechnet. Konstanten und Ungleichungen exakt geprüft, Zählkerne an gepflanzten Mengen. Registerfassung: geradeneinfach, `h = ⌊c√q⌋`, `c > 1`, `T = o(q)` ⇒ `liminf d/q^{q−2} ≥ K(c)`. Für `C < K(c)` gibt es `α, β > 0` (nicht explizit) mit `Σ_{αq ≤ m < q−c√q}(m−1) ≥ βR` im Fenster. |
| 242 | **B** als bedingte Aussage (mit K10–K12) | Wie oben. Registerfassung: „Unter §2 (`h = o(q)`, `T = o(q)`, Fenster) **und `N₁ = o(qR)`** gilt `P ≥ (2w²/(1−w) − o(1))q²R` mit Zeugen `(G,y,i)`. Auf einem festen Anteil der `(F,k,i,l)` ist `e₄(W) = Ω(q²/s)`.“ `N₁ = o(qR)` ist automatisch bei `h = O(√q)`, nach B1 (C) auch bei `T·h² = o(q²)`. |
| 243 | **Skizze** (offen) | Die Implikation „`P = o(q²R)` ⇒ kein Fenster mit `T = o(q)`, `N₁ = o(qR)`“ trägt. Sie ist ein Korollar von Nr. 242 und könnte als solches B tragen. Der Beweis von `P = o(q²R)` (oder einer Schranke mit festem Abstand, K13) fehlt. B1 sichert `N₁` auf `T = o(q²/h²)`. |
