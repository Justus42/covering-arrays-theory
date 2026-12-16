# Gegenlese – Leichte Ecken und gemeinsame Mittelpunkte (Nr. 252–254)

R3/R4 · Gegenlese `TQ-LEICHTE-ECKEN` · Claude Opus (Claude Code) · 16.12.2026 · Basis `a032597` ·
`CA(q^q+d; q,q+2,q)` · Handprüfung, Begleitrechnung nur für Zählkerne und Konstanten, keine Suche.

**Gegenstand:** [`R3_TQ_LEICHTE_ECKEN_ASTRA.md`](R3_TQ_LEICHTE_ECKEN_ASTRA.md) (Codex/Astra),
SHA-256 `e4747c30697d2e58a04620cb3c0f50b93ffbc36e8714e0ccb1a6c56d59faff95`, stimmt mit
[Nachtrag 74](R3_TQ_ABNAHME_2_CLAUDE.md) überein. Geprüft: §1 (Aussage und (V)), §2 (Schritte 1–4,
(1)–(6)), §3 (Stern, (7), (8), (9)). §4 und §5 habe ich auf Verträglichkeit gelesen.

**Benutzt:** [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), Nachtrag 72–74; [`THEOREMS.md`](../THEOREMS.md)
Nr. 242, 248, 249, 251; [Fable](claude/R3_TQ_EINKARTE_FABLE.md) §§2–5 (G1, G3, E1, E2, §4.4);
[Gemini](R3_TQ_GEGENLESE_EINKARTE_GEMINI.md) K4–K6; [Orientierungen](R3_TQ_ORIENTIERUNGEN_ASTRA.md) §2
mit [Gegenlese](R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md) §1.2. Modellwechsel: Astra (GPT-Familie) →
Opus (Claude). Die Lieferung, `THEOREMS.md`, `RUN_LOG.md` und `STATUS.md` habe ich nicht verändert.

**Begleitrechnung (keine Suche):**
[`scripts/fernziel/leichte_ecken_gegenlese/check.py`](../../scripts/fernziel/leichte_ecken_gegenlese/check.py),
Einzelheiten in §8.

## 0. Ergebnis

| Nr. | Aussage | Ergebnis | Fundstellen |
|---|---|---|---|
| 252 | Mittelpunktschranke (1): `\|𝒜\|/(qR) ≤ 14(ah/q)^{1/4}` für `r_𝒜 ≤ a`, `1 ≤ a ≤ q/h` | **trägt mit Korrektur (Text)** | §2 Schritte 1–4; K1–K4 |
| 253 | Stern `≤ 8√(h/q)·qR`; (7); `A_α = Ω((q/h)qR)`, `A_α ≤ \|𝒟₂\|`; `𝔼b₂ = Ω(q/h)`; Ausschluss der Sternwelt | **trägt mit Korrektur (Text)** | §3 „Spezialfall Stern“, (7), „Einbettung in E2“; K5, K6, K8 |
| 254 | Kriterium (9) über `g(P)` | **trägt mit Korrektur (Text)** | §3 „Eine Bedingung ohne Wahl der Punkte“; K7 |

Einen Beweisfehler habe ich nicht gefunden. Alle Korrekturen K1–K8 sind Präzisierungen des
Textes. Keine ändert eine Aussage oder eine Konstante. K4 betrifft nur die Lesart „endlich“ der
Rechnung (§4 unten).

**Zur Folgerung „Sternwelt ausgeschlossen“ (Punkt 6).** Sie trägt im behaupteten Umfang. Sie
betrifft die Tripel eines echten Arrays unter (V), keine Relaxation. Der Ausschluss braucht keine
der Idealannahmen von Fable §4 (`C = 6`, `U = 0`, Einzelpunktschichten). Er gilt für jedes feste
`C ≥ 6` und auch nach Streichung von `o(N)` Ausnahmen. Für den Stern im engen Sinn (ein
Mittelpunkt je Punkt) ist die Rate sogar `O(√(h/q))` statt `O((h/q)^{1/4})`. Nicht widerlegt ist
Fables Verträglichkeitsprüfung von (S1)–(S5) als isolierte Bilanzrechnung. Einzelheiten in §6.

## 1. Voraussetzungen und Eingaben (§1 der Lieferung): tragen

- **(V) 1–6.** Die Liste stimmt mit Nr. 242/244 (Opus K10, Gemini K6) überein. Benutzt werden aus
  dem Auswahllemma ([Orientierungen §2](R3_TQ_ORIENTIERUNGEN_ASTRA.md), GL §1.2): (A1) In jedem
  benutzten Würfel `F + L_k` ist `F` die einzige H-Fläche. (A2) Die Querflächen durch `y` haben
  `L < m ≤ s`, die Schicht `m ≤ s`. (A3) Die Projektion von `y` auf `F` liegt im Rechteck der
  beidseitig fehlenden Werte. Das sichert Schritt (c) des Lemmas, nachdem `N₁` und `N₂` gestrichen
  sind. (A4) Es gibt höchstens eine Wahl je `(F,k,Schicht)`. (A5) `N = (w+o(1))qR`, `w = |V|q/R`.
- **„Höchstens ein Tripel zu `(P,y,k)`“.** `P + L_k` enthält nach (A1) genau eine H-Fläche `F`.
  Wegen (A4) gibt es dann zu `(F,k,P)` höchstens einen Punkt. **Hält.**
- **`h ≥ 1`, `h → ∞`.** `h ≥ 1` folgt aus (A3), weil das Rechteck nicht leer ist. `h → ∞` ist
  Opus B1 (Nachtrag 73). Für (1) wird nur `h ≥ 1` benutzt, für (7)–(9) nur `h = o(q)`.
- **`T_Q ≤ T`.** Für große `q` gilt `s = 4(h + ⌈√q⌉ + 1) < q − h`. Flächen mit `m ≤ s` liegen
  also außerhalb von `H`. **Hält.**
- **`w ≤ 1`.** Folgt erst für große `q` aus `w ≤ 1/3 + o(1)` (G1, Nr. 248). Endlich gilt nur
  `|V|(q−h−1) ≤ R`, also `w ≤ q/(q−h−1)` (K4).

## 2. Schritt 1 (Punkt 1): trägt

- **Grad und Tripel an `(y,k)`.** Zwei Tripel an `(y,k)` mit demselben Paar `{i,j}` liegen im
  selben Würfel `y + L_i + L_j + L_k`. Nach (A1) haben sie dieselbe H-Fläche, sind also gleich.
  Also gibt es höchstens `C(d_{yk},2)` Tripel. **Hält.**
- **(2).** `(y,k,i) ↦ (G,y,k)` mit `G` der `ik`-Fläche durch `y` ist injektiv. `k` ist eine der
  zwei Richtungen von `G`, und `m_G > L ≥ 1`. Mit `m ≤ 2(m−1)` für `m ≥ 2` folgt
  `Σ d_{yk} ≤ 2Σ_{m_G≥2} m_G ≤ 4R`. Wegen `s_y = Σ_k d_{yk}` gilt also auch **`Σ_y s_y ≤ 4R`**.
  **Hält.** (Schärfer: `≤ 2(1+1/L)R_{L<m≤s} ≤ (2+o(1))(1−w)R`, wird nicht gebraucht.)
- **Gestrichene Tripel.** Ein gestrichener Mittelpunkt hat `b` behaltene mit mindestens gleichem
  Grad, also `(b+1)d_{yk} ≤ s_y`. Daraus folgt
  `Σ_{gestr.} C(d,2) ≤ ½·max d·Σ d ≤ s_y²/(2b)`. Zugleich sitzen an `y` höchstens `aJ` Tripel,
  denn jedes gehört zu einer der `J` Flächen `P ∋ y` und je `(P,y)` gibt es höchstens `a`
  Mittelpunkte. Es gilt `min(X,Y) ≤ √(XY) = s_y√(aJ/(2b))`. **Hält.**
- **Verlust `4qR√(a/b)`.** Es gilt `J ≤ q²` genau ab `q ≥ 4`, denn `q² − 3q − 2 ≥ 0` (bei `q = 3`
  ist `J = 10 > 9`). Dann ist `Σ_y s_y√(aJ/(2b)) ≤ 4R·q√(a/(2b)) = 2√2·qR√(a/b) ≤ 4qR√(a/b)`.
  **Hält**, mit Reserve `√2` (K1).

## 3. Schritt 2 (Punkt 2): trägt

- **Höchstens `h` Querflächen je Orientierung und `(F,k)`.** Die `ik`-Querfläche durch `y` ist
  durch `y_j` bestimmt und liegt in `F + L_k`. Nach (A3) ist `y_j` ein fehlender `j`-Wert von `F`.
  `F` ist eine Teilpermutation mit `m_F ≥ q−h`, also gibt es höchstens `h` solche Werte. Ebenso
  für `jk`. **Hält.**
- **Verlust `≤ 2whDR`.** Ein Tripel `(F,k,y)` ist durch `(F,k,y)` bestimmt. Zu festem `(F,k)` und
  einer gestrichenen Gruppe `(G,k)` mit `G ⊂ F + L_k` liegt jedes betroffene `y` in `Y(G,k)`, denn
  das Tripel hat Schritt 1 überstanden. Also gibt es höchstens `D` betroffene Tripel. Mit `2h`
  Gruppen je `(F,k)` und `|V|q = wR` Paaren `(F,k)` folgt `2hD|V|q = 2whDR`. **Hält.** Die Gruppen
  enthalten Tripel verschiedener `F` (verschiedene dritte Richtung `j`). Das schadet nicht, weil
  die Zählung je `(F,k)` erfolgt.
- **Zyklische Pfeile.** Bei `|Y| ≥ D+1` sind die `D` Nachfolger verschieden und von `y`
  verschieden. Jeder Punkt hat genau `D` ausgehende und `D` eingehende Pfeile. **Hält**
  (Begleitrechnung T2).
- **(3) bei eingefrorenem `Y(G,k)`.** Die Frage ist, ob (3) gilt, wenn `Y(G,k)` auf dem Stand
  vor dem Verwerfen bleibt. Ja, aus drei Gründen.
  1. `d′_{yk}` ist mindestens die Zahl der Richtungen, die in Paaren übriger Tripel an `(y,k)`
     vorkommen. Beide Querflächen eines übrigen Tripels liegen in behaltenen Gruppen, und `y`
     liegt in beiden `Y`. Verschiedene übrige Tripel an `(y,k)` haben verschiedene Paare. Also
     gilt `M ≤ Σ C(d′,2)` als obere Schranke.
  2. `Σ d′ ≤ 4R` gilt wie in (2). Die Injektion `(y,k,i) ↦ (G,y,k)` braucht nur `y ∈ S ∩ G` und
     `m_G ≥ |Y(G,k)| ≥ 2`, keine Tripel.
  3. Pfeile zu Punkten, deren Tripel in Schritt 2 verschwunden sind, sind zulässig. Die
     Rückzählung braucht nur `x ∈ Y(G,k)`, siehe §4.

  Das Einfrieren ist nötig. Ohne es könnte das Verwerfen Gruppen unter `D+1` drücken und eine
  Kaskade auslösen. **Hält** (K2).

## 4. Schritt 3 und Rückzählung (Punkt 3): trägt

- **Endniveaus.** Seien `x ≠ y` Punkte von `S` in der `ik`-Fläche `G` durch `y`. Aus `x_k = y_k`
  folgte, dass `x` und `y` auf einer `i`-Geraden liegen. Aus `x_i = y_i` folgte eine gemeinsame
  `k`-Gerade. Also unterscheidet sich `x` von `y` in beiden freien Koordinaten. Zwei Punkte von
  `G` auf demselben Niveau lägen auf einer `i`-Geraden, also sind die Endniveaus in einer Fläche
  verschieden. **Hält.**
- **(4).** Je `(y,k)` gibt es `Σ_t n_t = D·d′_{yk}` Pfeile. Cauchy auf `q−1` Niveaus liefert
  `Σ n_t(n_t−1) ≥ D²d′²/(q−1) − Dd′`. Mit `Σ d′² ≥ 2M` aus (3) und `Σ d′ ≤ 4R` folgt (4).
  **Hält** (T2 prüft (4) an jeder Spielzeugmenge).
- **Geometrie.** Gleiches Niveau ist in derselben Gruppe unmöglich, also `i ≠ j`. Es folgen
  `x_i ≠ y_i = z_i`, `z_j ≠ y_j = x_j` und `x_k = z_k`. Außerhalb `{i,j,k}` stimmen alle drei
  überein. Also liegen `x ≠ z` in derselben `ij`-Fläche `B`, und `m_B ≥ 2`. **Hält.**
- **Rückzählung: die Schranke `b` für `x`.** Gilt die Schranke von höchstens `b` Mittelpunkten
  für den Endpunkt `x` auch dann, wenn `x` über Pfeile aus Gruppen erreicht wird? Ja. Ein Pfeil
  `y → x` gehört zu der Gruppe `(G,k)` mit `G = x + L_i + L_k`. Aus `x ∈ Y(G,k)` folgt, dass ein
  **nach Schritt 1** verbliebenes Tripel an `x` den Mittelpunkt `k` hat. Schritt 1 kürzt je Punkt
  auf höchstens `b` Mittelpunkte, nicht je `(P,y)`. Deshalb liegt `k` für jede Gruppe, über die
  `x` erreicht wird, in derselben Menge von höchstens `b` Mittelpunkten. Das gilt auch, wenn die
  Tripel von `x` in Schritt 2 verworfen wurden, denn `Y` ist eingefroren. **Hält** (K3).
- **Faser `bD·1`.** Bei festem `(B,x,i)` steht `j` fest. Für `k` gibt es höchstens `b`
  Möglichkeiten. Bei festem `k` ist die Gruppe festgelegt, und `x` hat dort genau `D` Vorgänger.
  Bei festem `y` liegt `z` auf der `j`-Geraden `{y + L_j + L_k, Niveau x_k}`. Dort gibt es
  höchstens einen Punkt von `S`, und der zweite Pfeil ist damit bestimmt. Also gilt
  `K ≤ bD·#{(B,x,i)} = bD·2Σ_{m_B≥2} m_B ≤ 4bDR`, das ist (5). **Hält** (T2: Faser stets `≤ bD`,
  mehrfach gleich `bD`).
- **Kombination.** Aus `2D²M/(q−1) − 4DR ≤ K ≤ 4bDR` folgt `M ≤ 2(q−1)(1+b)R/D`. **Hält.**

## 5. (6), Parameterwahl und die Konstante 14 (Punkt 4): trägt

- **(6).** `|𝒜| ≤ 4qR√(a/b) + 2whDR + 2(q−1)(1+b)R/D`. Beim Teilen durch `qR` fällt der Faktor
  `(q−1)/q ≤ 1` weg. **Hält.**
- **Parameter.** `t = (ah/q)^{1/4} ≤ 1`, `b = ⌈a/t²⌉ ≥ a/t²`, also `4√(a/b) ≤ 4t`.
  `D = ⌈(1+b)/t⌉`, also `2(1+b)/D ≤ 2t`. Ferner gilt
  `D ≤ (1+b)/t + 1 ≤ (2 + a/t²)/t + 1 = 2/t + a/t³ + 1 ≤ 4a/t³`, denn `a ≥ 1` und `t ≤ 1`. Damit
  ist `2whD/q ≤ 8w·(ah/q)/t³ = 8wt`. Die Summe ist höchstens `(6 + 8w)t ≤ 14t` bei `w ≤ 1`.
  **Hält.**
- **Numerisch (T3).** Mit exakten Aufrundungen, `w = 1`, `a ∈ {1,…,59, 10², 10³, 10⁴, 10⁶}` und
  `t` in Schritten von `1/400` ist das Maximum von (6)/`t` gleich `12,28` (bei `a = 1`,
  `t ≈ 1`). Bei `w = 1/3` ist es `7,33`. Die Angabe „unter 8,1“ in Nachtrag 74 passt nur zu
  `w ≈ 1/3`. Unter (V) gilt `w ≤ 1/3 + o(1)`. Damit verbessert sich die Konstante asymptotisch
  auf `26/3 + o(1)` (K4).

## 6. §3: Stern, (7), (8), 𝔼b₂, (9) und die Sternwelt (Punkte 5, 6)

### 6.1 Spezialfall Stern: trägt

Hat jeder Punkt nur einen Mittelpunkt, so streicht Schritt 1 bei `b = 1` nichts. Die Schranke
`aJ` wird nicht gebraucht. Mit `D = ⌈√(q/h)⌉` gilt
`2whD/q + 4/D ≤ 2w√(h/q) + 2wh/q + 4√(h/q) ≤ (4 + 4w)√(h/q) ≤ 8√(h/q)`. Dabei werden `w ≤ 1` und
`h ≤ q` benutzt. Vollständigkeit des Sterns wird nicht benutzt. **Hält.** T3 gibt bei `w = 1`
ein numerisches Maximum von `6,00` (K5).

### 6.2 (7) und die Anteilsaussage: tragen

- Wählt man je `(P,y)` genau `min{a, r(P,y)}` Tripel, so entsteht eine Teilfamilie mit
  `r_𝒜 ≤ a`. (1) gibt (7). **Hält.**
- Mit `c = (δw_*/28)⁴` und `a = ⌊cq/h⌋` gilt `1 ≤ a ≤ q/h` für große `q`, denn `q/h → ∞`. Ferner
  `14(ah/q)^{1/4} ≤ 14c^{1/4} = δw_*/2`. Die Tripel bei `r ≤ a` sind
  `Σ_{r≤a} r ≤ Σ min{a,r} ≤ (δw_*/2)qR ≤ δN`, denn `N ≥ (w_*/2)qR` für große `q`. **Hält.**

### 6.3 (8): Untergrenze und Injektion: tragen

- **Untergrenze.** Mit `δ = 1/2` liegen mindestens `N/2` Tripel bei `r ≥ a+1`. Jedes hat dort
  `r − 1 ≥ a` Partner. Also gilt `A_α = Σ_{Tripel}(r−1) ≥ aN/2`. Explizit ist
  `A_α ≥ (c_{1/2}w_*/2 − o(1))(q/h)·qR` mit `c_{1/2} = (w_*/56)⁴`. **Hält.**
- **Injektion `A_α ≤ |𝒟₂|`.** Seien `k ≠ l` zwei Mittelpunkte an `(P,y)`, mit Tripeln
  `(F,k,y)` und `(F′,l,y)`. Dann sind `F, F′ ∈ V` parallel zu `P`. `z_F` weicht von `z_P` genau in
  `k` ab, `z_{F′}` genau in `l`. Also gilt `z_{F′} − z_F = δe_l + γe_k` mit `δ, γ ≠ 0`, und damit
  `(F,F′,k,l) ∈ 𝒟₂`. Rückweg: `P` entsteht aus `F`, indem man den `k`-Wert durch den von `F′`
  ersetzt. `y` ist wegen (A4) die einzige Wahl zu `(F,k,P)`. **Hält.**
  Zur Lesart: Fables Bedingung für `𝒟₂` ist symmetrisch in `k, l`. Mit jedem `(F,F′,k,l)` liegt
  also auch `(F,F′,l,k)` in `𝒟₂`. Die beiden Tupel gehören zu den zwei Eckschichten des Paares.
  Die Konvention ist: Die dritte Komponente ist die Koordinate, in der `P` von `F` abweicht
  (K6). Paare derselben Außenrichtung werden nicht benutzt (Gemini K5). T4 prüft an 200
  Zufallslagen, dass die Zuordnung `(P,F,F′) ↦ (F,F′,k,l)` mit `k ≠ l` den Abstand-2-Teil genau
  auf `𝒟₂` abbildet. Mit `|𝒟₂| ≤ Σ_P u(P)(u(P)−1)` (E2, Gemini K5) folgt (8).
- **`𝔼b₂ = Ω(q/h)`.** Es gilt `Σ_{F,(k,l)} b₂ = |𝒟₂|` über geordnete `(k,l)` (Gemini K4 iii).
  Die Zahl der Indizes ist `|V|q(q−1) = wR(q−1)`. Also gilt
  `𝔼b₂ ≥ A_α/(wR(q−1)) ≥ aN/(2wR(q−1)) = (½ − o(1))a`. Das ergibt
  `𝔼b₂ ≥ (c_{1/2}/2 − o(1))·q/h`. **Hält.** Da `L ≤ √(q/h)` und `q/h → ∞`, ist das eine stärkere
  Skala als `p₀³L` aus E1. Gegen die Kappe aus Nr. 232 steht kein Widerspruch: `q/h = o(q)` und
  dort wird anders gewichtet. Die Lieferung behauptet auch keinen.

### 6.4 (9) mit der Gewichtung über `(F,P)`: trägt

- **`r ≤ g ≤ u`.** Jedes Tripel an `(P,y)` mit Mittelpunkt `k` erfüllt alle Bedingungen von
  `g(P,y)`. Das folgt aus (A1)–(A3) und `F ∈ V`. Verschiedene `k` geben verschiedene V-Nachbarn
  von `P`. Also `r(P,y) ≤ g(P,y) ≤ g(P) ≤ u(P)`. `g` hängt von `V` ab, nicht von der Wahl der
  Tripel. **Hält.** „`P + L_k` enthält genau eine H-Fläche“ ist über alle drei Orientierungen
  des Würfels zu lesen. Dann deckt die Bedingung Freiheit und Schritt (a) ab (K7).
- **Gewichtung.** Jede gewählte Inzidenz `(F,P)` ist genau ein Tripel. Es gibt
  `|V|q(q−1) = wR(q−1)` Inzidenzen, davon `wR(q−1) − N = o(qR)` nicht gewählt.
  - Fall 1: Aus `g(P) ≤ a_q` folgt `r ≤ ⌊a_q⌋ ≤ a′ := max(1, ⌈a_q⌉)`. Wegen `a_q = o(q/h)` und
    `h = o(q)` gilt `a′ ≤ q/h` und `a′h/q → 0`. (7) gibt dann `o(qR)` Tripel. `m_P = 1` wird
    dabei nicht benutzt.
  - Fall 2: An `P` sitzen `Σ_y r(P,y) ≤ m_P·g(P)` Tripel. Das ergibt zusammen
    `≤ b_q·2R = o(qR)`.

  Teilt man durch `wR(q−1)` mit `w ≥ w_* − o(1)`, so folgt (9). **Hält.**
- **Lesart.** Das Ereignis `g(P) = 0` (Fall γ) hat schon trivial Wahrscheinlichkeit `o(1)`,
  denn jede gewählte Inzidenz hat `g ≥ 1`. Der Inhalt von (9) liegt in den Schwellen `a_q`,
  `b_q`. Die Gewichtung mit `u(P) − 1` kontrolliert (9) nicht. Das sagt die Lieferung in §4
  selbst (K7).

### 6.5 Folgerung „Sternwelt aus Fable §4.4 ausgeschlossen“ (Punkt 6): trägt im behaupteten Umfang

- **Bezug.** Fables Sternwelt verlangt: Jeder Nabenpunkt hat genau einen Mittelpunkt. (S1)–(S5)
  beschreiben dann die Tripel. Unter (V) gilt nach 6.1 für jede Teilfamilie mit einem
  Mittelpunkt je Punkt `|𝒜| ≤ 8√(h/q)·qR = o(N)`. Nach (7) mit `a = 1` gilt dasselbe sogar für
  einen Mittelpunkt je `(P,y)`, dann mit `14(h/q)^{1/4}qR`. Also kann kein Fensterarray unter (V)
  eine Sternstruktur tragen, auch nicht nach Streichung von `o(N)` Ausnahmen. Benutzt wird nur
  (V). Fables Idealannahmen (`C = 6`, `U = 0`, Einzelpunktschichten) und (S4), (S5) werden nicht
  benutzt. Der Ausschluss gilt für jedes feste `C ≥ 6`.
- **Keine Relaxation.** Der Beweis braucht die gemeinsame Kostenrechnung des Arrays: In (5)
  stehen die Flächen `B ∥ ij` durch zwei Endpunkte. Das sind in der Regel weder Querflächen
  noch Schichten eines Tripels. Ihr Überschuss gehört zu `R`. Die Prüfungen in Fable §4.4
  (Bilanz G1, Lemma S, Nr. 232) zählen diese Flächen nicht einzeln. Eine Relaxation, die nur
  (S1)–(S5) je Richtung `k` fordert, wird durch Nr. 253 nicht entschieden. Die Lieferung sagt
  das selbst (§3, nach (7)).
- **Folgerung für das Register.** Nr. 251 bleibt als Skizze wörtlich richtig: Die Sternwelt ist
  mit den dort genannten Prüfungen verträglich. Als Hindernis für Lemma Z ist sie überholt.
  Nachtrag 74 hat das richtig eingeordnet.
- **Zusatz (C, unmittelbar aus (7)).** Dasselbe gilt für jede Welt, in der ein fester Anteil der
  Tripel an `(P,y)` mit `o(q/h)` Mittelpunkten sitzt. Das betrifft auch Fables „Zwischenwelten“
  `K_{A,B}` mit `|A| = o(q/h)`: Paare in `B` haben dort höchstens `|A|` Mittelpunkte, und sie
  tragen fast alle Tripel. Offen bleiben Welten mit `≳ q/h` Mittelpunkten je `(P,y)`. Das ist
  genau die Grenze aus Astra §4 und Nr. 255.

## 7. Korrekturen

Alle betreffen den Text. Keine ändert eine Aussage.

- **K1 (§2 Schritt 1).** Schreibe „gestrichener Grad `≤ s_y/(b+1)`“ und
  `Σ_{gestr.} C(d,2) ≤ ½·max d·Σd ≤ s_y²/(2b)` aus. Ergänze, dass `J ≤ q²` genau ab `q ≥ 4`
  gilt. Der Verlust ist sogar `≤ 2√2·qR√(a/b)`.
- **K2 (§2 Schritt 2).** Ergänze: (i) `G ⊂ F + L_k`, und die `h` Querflächen je Orientierung
  folgen aus (A3) und `m_F ≥ q−h`. (ii) Die Gruppen mischen Tripel verschiedener `F`, die
  Zählung erfolgt je `(F,k)`. (iii) Nach dem Einfrieren ist `d′` eine obere Schranke für die
  tatsächlichen Richtungen, (3) gilt daher als Ungleichung. `Σd′ ≤ 4R` braucht nur
  `m_G ≥ |Y| ≥ 2`. (iv) Das Einfrieren verhindert eine Kaskade beim Verwerfen.
- **K3 (§2 Schritt 3, Rückzählung).** Ersetze die Begründung des ersten Punkts durch: „`x ∈ Y(G,k)`
  verlangt ein nach Schritt 1 verbliebenes Tripel an `x` mit Mittelpunkt `k`. Schritt 1 lässt je
  Punkt höchstens `b` Mittelpunkte, unabhängig vom Paar und von Schritt 2.“ Ergänze, dass `(x,i,k)`
  die Gruppe festlegt und `i ≠ j` aus den verschiedenen Endniveaus in einer Fläche folgt.
- **K4 (§2 Schritt 4 und Vorspann).** (i) Schreibe `D ≤ 2/t + a/t³ + 1 ≤ 4a/t³` aus. (ii) „Die
  Rechnung ist endlich“ gilt mit `w` als Parameter: `|𝒜|/(qR) ≤ (6 + 8w)t`. `w ≤ 1` folgt erst
  für große `q` (aus `w ≤ 1/3 + o(1)`, G1). Unter (V) ist die Konstante asymptotisch
  `26/3 + o(1)`. Fürs Register bleibt 14. (iii) Die Angabe „unter 8,1“ in Nachtrag 74 gilt für
  `w ≈ 1/3`. Bei `w = 1` ist das numerische Maximum `12,3` (T3).
- **K5 (§3 Stern).** Schreibe `2whD/q + 4/D ≤ (4 + 4w)√(h/q) ≤ 8√(h/q)` aus. Stelle klar, dass
  „ein Mittelpunkt je Punkt“ stärker ist als „je `(P,y)`“ und dass deshalb die bessere Rate gilt.
- **K6 (§3 Einbettung in E2).** Lege die Konvention fest: In `(F,F′,k,l)` ist `k` die Koordinate,
  in der `P` von `F` abweicht. Da `𝒟₂` symmetrisch in `k, l` definiert ist, gehören
  `(F,F′,k,l)` und `(F,F′,l,k)` zu den beiden Eckschichten. Ergänze die expliziten Konstanten
  `A_α ≥ (c_{1/2}w_*/2 − o(1))(q/h)qR` und `𝔼b₂ ≥ (c_{1/2}/2 − o(1))q/h` mit
  `c_{1/2} = (w_*/56)⁴`. Ergänze die Gleichheit `Σ_{F,(k,l)} b₂ = |𝒟₂|` (Gemini K4 iii).
- **K7 (§3 Bedingung (9)).** (i) „Genau eine H-Fläche“ über alle drei Orientierungen lesen.
  (ii) Fall 1 braucht `m_P = 1` nicht. (iii) Zum Fall γ: `Pr[g(P) = 0] = o(1)` gilt trivial.
  Der Satz „Solche Schichten tragen nichts zu `A_α` bei“ ist richtig. Er sagt aber nichts über
  ihr Gewicht `u(P) − 1` in Z-Eck (Astra §4).
- **K8 (§1, §3 Sternwelt).** Formuliere den Ausschluss als „Unter (V) hat jede Teilfamilie von
  `𝒯` mit einem Mittelpunkt je Punkt höchstens `8√(h/q)·qR` Tripel, mit einem Mittelpunkt je
  `(P,y)` höchstens `14(h/q)^{1/4}qR`.“ Nenne die Flächen `B` als den Bestandteil der
  Kostenrechnung, den die Prüfungen in Fable §4.4 nicht einzeln zählen.

## 8. Begleitrechnung (Zählkerne und Konstanten)

[`check.py`](../../scripts/fernziel/leichte_ecken_gegenlese/check.py), eigener Code, nur
Standardbibliothek, Seed `20261216`. Geprüft werden Zählkerne, keine Asymptotik und keine
Fensteraussage.

- **T1 (Schritt 1).** 20000 Zufallsfälle mit Graden `d ≤ 10`, `b ≤ 6`, `a ≤ 5`, `J ≤ 40`:
  gestrichener Grad `≤ s/(b+1)`, gestrichene Tripel `≤ s²/(2b)`, Minimum
  `≤ s√(aJ/(2b))`, alles exakt in Brüchen. Dazu `J ≤ q²` für `4 ≤ q ≤ 11`, verletzt bei
  `q = 2, 3`.
- **T2 (Schritte 2–3).** 24 Spielzeugmengen: geradeneinfache `S ⊆ [q]^n` mit
  `(q,n) ∈ {(5,4), (5,5), (7,4), (6,5), (4,5)}`, jeder Punkt mit höchstens `b` zufälligen
  Mittelpunkten, Gruppen `Y(G,k)` zufällig, zyklische Pfeile vom Grad `D`, `b, D ≤ 3`. Geprüft:
  Ein- und Ausgrad `= D`; verschiedene Endniveaus je Fläche; `x_i ≠ y_i`, `x_k ≠ y_k`; `i ≠ j`;
  `z_j ≠ y_j`; `x ≠ z` in derselben `ij`-Fläche; Faser `≤ bD`; `K ≤ bD·2Σ_{m_B≥2}m_B`; die
  Untergrenze (4); `Σd′ ≤ 2Σ_{m≥2}m`. Keine Verletzung. Die Faser erreicht `bD` in mehreren
  Fällen, die Schranke ist also scharf.
- **T3 (Schritt 4, Stern).** (6) mit exakten Aufrundungen gegen `14t` (Maximum `12,28` bei
  `w = 1`). Dazu `D ≤ 4a/t³` an jedem Gitterpunkt. Sternfall gegen `8√(h/q)` (Maximum `6,00`).
- **T4 (Injektion).** 200 Zufallsmengen `V ⊆ [q]^m` mit `(q,m) ∈ {(3,3), (4,3), (3,4), (5,3)}`.
  Die Zuordnung `(P,(F,k),(F′,l)) ↦ (F,F′,k,l)` mit `k ≠ l` landet in `𝒟₂`, ist injektiv, ihr
  Rückweg liefert `P`, und ihre Bildzahl ist genau `|𝒟₂|`.
- **Negativkontrolle `NEG=1`.** In T1 werden die `b` kleinsten statt der größten Grade behalten.
  T2 läuft einmal mit verletzter `b`-Kappe und einmal ohne Geradeneinfachheit. In T3 steht die
  Konstante `8` statt `14`. In T4 sind Paare gleicher Außenrichtung zugelassen. Ergebnis:
  Fehler in allen Teilen (T1: 6801, T2: 9, T2 ohne Geradeneinfachheit: 1859, T3: 1,
  T4: 52563), Exit 1.

Reproduktion: `python3 -I scripts/fernziel/leichte_ecken_gegenlese/check.py` (Exit 0,
`ALL CHECKS PASSED`). Ausgabe [`raw.txt`](../../scripts/fernziel/leichte_ecken_gegenlese/raw.txt),
Negativkontrolle [`neg.txt`](../../scripts/fernziel/leichte_ecken_gegenlese/neg.txt)
(`NEG=1 python3 -I …/check.py`, Exit 1), SHA-256 in `SHA256SUMS` im Skriptordner. SHA-256 der
Standardausgabe (LF) `e8ee3f033cf6c5a751ee0b12afee99cb950d01f4a4551f7fd612e5d3981bc355`, von
`check.py` `f776185caf228776c306f53326b6880994725ec06b21de756de39e97c3df840e`. Python 3.13.18,
Intel Xeon 2,30 GHz, 4 Threads, davon 1 genutzt. Erstlauf 0,48 s, Wiederholung bytegleich,
Negativkontrolle 1,3 s. Durchsatz (`moves/sec`) und Bestwert (`unc`) entfallen, weil keine Suche
lief. Belegart der Rechnung: Messung (Rechenkontrolle der Zählkerne). Kein Eintrag in `RUN_LOG.md`,
weil kein Suchlauf vorliegt und der Auftrag Änderungen dort ausschließt.

## 9. Empfehlung zur Belegart

Modellwechsel erfüllt (Astra, GPT-Familie → Opus). Empfehlung je Nummer: **C → B (bedingt)**, mit
K1–K8 in der Lieferung als Korrekturhinweis.

**Vollständige Voraussetzungsliste (V)**, für alle drei Nummern gleich:

1. `q → ∞`. `S ⊆ [q]^{q+2}` trifft jede Koordinaten-2-Fläche und ist geradeneinfach (jede
   Koordinatengerade höchstens ein Punkt). `m_G = |S ∩ G|`, `d = |S| − q^q`,
   `J = C(q+2,2)`, `R = Jd = Σ_G(m_G − 1) > 0`.
2. Fenster `d ≤ Cq^{q−2}` mit festem `C ≥ 6` (für `C < 6` leer nach Nr. 237 bzw. G1).
3. `0 ≤ h = o(q)` ganzzahlig, `H = {G : m_G ≥ q − h}`.
4. `T = max(1, R^{−1}Σ_{G∉H} m_G(m_G − 1)) = o(q)`.
5. `N₁ = o(qR)` (automatisch bei `h = O(√q)`, nach B1 bei `T·h² = o(q²)`).
6. Festes `0 < ε < 2/C`, Auswahl `V` nach Orientierungen §2 / Nr. 215 §2 (wertvolle H-Flächen,
   `E_F < √(Tq)`), Tripel `𝒯` aus dem Auswahllemma mit höchstens einer Wahl je
   `(F,k,Außenschicht)`, `s = 4(h + ⌈√q⌉ + 1)`, `L = ⌊√(q/(h+1))⌋`.

**Registerfassungen (Vorschlag).**

- **Nr. 252: Mittelpunktschranke (Astra).** „Unter (V): Für `𝒜 ⊆ 𝒯` sei `r_𝒜(P,y)` die Zahl
  der Mittelpunkte `k`, mit denen ein Tripel aus `𝒜` den Punkt `y ∈ S ∩ P` für das Paar
  `dir P` benutzt. Gilt `r_𝒜 ≤ a` überall mit `1 ≤ a ≤ q/h`, so ist
  `|𝒜|/(qR) ≤ 14(ah/q)^{1/4}` für große `q` (asymptotisch `(26/3 + o(1))(ah/q)^{1/4}`). Kern:
  Kürzung auf `b` Mittelpunkte je Punkt; zyklische Pfeile vom Grad `D` in jeder Querflächengruppe;
  zwei Pfeile auf gleichem `k`-Niveau ergeben zwei Punkte einer `ij`-Fläche `B`; die Rückzählung
  bezahlt nur Inzidenzen `(B,x,i)`, Faser `≤ bD`.“ Gilt für echte Arrays. **B** (bedingt;
  Gegenlese Claude Opus, K1–K4).
- **Nr. 253: α-Paare, Ausschluss der Sternwelt (Astra).** „Unter (V): Eine Teilfamilie von `𝒯`
  mit einem Mittelpunkt je Punkt hat höchstens `8√(h/q)·qR` Tripel, mit einem Mittelpunkt je
  `(P,y)` höchstens `14(h/q)^{1/4}qR`. Für festes `δ ∈ (0,1)` liegen höchstens `δN` Tripel bei
  `r(P,y) ≤ ⌊(δw_*/28)⁴q/h⌋`, `w_* = 2/C − ε`. Daraus folgt
  `A_α = Σ_{P,y} r(r−1) ≥ (c w_*/2 − o(1))(q/h)qR` mit `c = (w_*/56)⁴`. Ferner
  `A_α ≤ |𝒟₂| ≤ Σ_P u(P)(u(P)−1)` und `𝔼b₂ ≥ (c/2 − o(1))q/h`. Die Sternwelt aus Nr. 251 ist als
  Tripelstruktur eines Fensterarrays unter (V) ausgeschlossen, auch nach Streichung von `o(N)`
  Ausnahmen. Eine isolierte Relaxation von (S1)–(S5) ist nicht entschieden.“ Gilt für echte
  Arrays. **B** (bedingt; Gegenlese Claude Opus, K5, K6, K8). Bemerkung: Nr. 251 bleibt Skizze
  und ist als Hindernis überholt. Offen ist Nr. 255.
- **Nr. 254: Kriterium ohne Punktwahl (Astra).** „Unter (V): `g(P,y)` zählt die Außenrichtungen
  `k`, für die `P + L_k` genau eine H-Fläche `F` enthält (alle Orientierungen), `F ∈ V`,
  `F ∥ P`, `F ≠ P`, `m_P ≤ s`, die Projektion von `y` auf `F` im Rechteck liegt und beide
  Querflächen durch `y` Größen in `(L,s]` haben. `g(P) = max_y g(P,y)`. Dann gilt
  `r ≤ g ≤ u`, und für Schwellen `a_q = o(q/h)`, `b_q = o(q)` hat
  `(m_P = 1 ∧ g(P) ≤ a_q) ∨ (m_P ≥ 2 ∧ g(P) ≤ b_q)` unter gleichverteiltem `(F,P)`
  (`F ∈ V`, `P` parallel im Abstand 1) Wahrscheinlichkeit `o(1)`. Ein positiver Limes superior
  für eine zulässige Auswahl schließt das Fenster aus.“ Gilt für echte Arrays. **B** (bedingt;
  Gegenlese Claude Opus, K7).

## 10. Offene Punkte

| Aussage | Belegart nach dieser Gegenlese | fehlender Schritt |
|---|---|---|
| Nr. 252 (1)–(6) | B (bedingt) empfohlen | keiner |
| Nr. 253 Stern, (7), (8), `𝔼b₂ = Ω(q/h)`, Ausschluss der Sternwelt unter (V) | B (bedingt) empfohlen | keiner |
| Zusatz: Welten mit `o(q/h)` Mittelpunkten je `(P,y)` auf festem Anteil (u. a. Zwischenwelten mit `\|A\| = o(q/h)`) unter (V) ausgeschlossen | C | Gegenlese; folgt unmittelbar aus (7) |
| Nr. 254 (9) | B (bedingt) empfohlen | keiner |
| Nr. 255: `A_α = o((q/h)qR)` bzw. geometrische Beschränkung vieler Mittelpunkte am selben `(P,y)` | offen | Faktor `b` in (5); Welten mit `≳ q/h` Mittelpunkten je `(P,y)` |
| Z-Eck, punktweise γ-Schranke, Lemma Z | offen | unverändert (Astra §4) |
