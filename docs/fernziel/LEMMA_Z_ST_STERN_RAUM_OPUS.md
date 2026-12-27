# Lemma Z: (St\*)_p im Raummodell (Korang 3) über Primkörpern

27.12.2026 · Opus (Anthropic) · Branch `claude/dazzling-pasteur-9w766h` (Basis `main @ f349059`)

Auftrag: nach dem Scheitern von Astras Klebeschritt (Nachtrag 311, `TQ-STSTERN-KLEBEN`) die
Vermutungen aus [Gegenlese Teil 2](GEGENLESE_ST_STERN_KORANG_OPUS.md) bearbeiten: zuerst Punkt 3
(Satz 6 plus Paarbudget), dann Punkt 1 (globaler Zerfall dreidimensional), dazu eine kleine
Gegenrechnung bei `p = 11, 13`. Gesichert sind THEOREMS Nr. 417, 418, 419.
Skripte: [`scripts/fernziel/lemma_z_st_stern_raum/`](../../scripts/fernziel/lemma_z_st_stern_raum/).
`RUN_LOG`, `THEOREMS`, `STATUS` und `ANSAETZE` sind unverändert.

Belegarten: **H** = Handbeweis (hier, ohne Fremdgegenlese), **R** = mit eigenem Programm
nachgerechnet, **Z** = Literatur zitiert, nicht im Original geprüft, **B** = abgenommene
Aussage des Registers. „Skizze“ heißt: Beweisgang angegeben, Konstanten nicht ausgeführt.

---

## 0. Ergebnis

| Nr. | Aussage | Belegart |
|---|---|---|
| Satz 2 | `p` prim, `K` mit zwei reichen Spalten. Gilt (i) `\|Sec(K)\| > (d+1)(p−1)` **oder** (ii) mindestens `d + 2` Spalten haben `m_k > 2d` **oder** (iii) keine `2d` Punkte treffen jede Sekante, so ist `τ_W = d`. (i) ist die Vermutung aus Gegenlese Teil 2 Punkt 3, mit `(d+1)` statt `2d`. | H; R (Stichproben) |
| Lemma 3 | `p > 4d² − 2d + 1`, zwei reiche Spalten, (ii) verletzt ⇒ `K` ist **fast kollinear**: eine Gerade `A` trägt `≥ p − d − 1` Spalten, die übrigen `b` Spalten (`2 ≤ b ≤ d + 1`) liegen außerhalb, und genau diese sind reich. Dort gilt `d ≤ τ_W ≤ d + ⌊d/(b−1)⌋`. | H; R |
| **Satz 3** | **Gegenbeispiel zur starken Form.** Für jedes `d ≥ 2`, jede Primzahl `p ≥ 3d + 1` und `K` = (`p − 2` Punkte auf einer Geraden) + 2 Punkte gibt es W-Schichten mit **`τ_W = M_W = 2d`**, ebenso mit `τ_W = 3` bei `d = 2`. Kein Teilkörper, beide Zusatzspalten reich. Satz 6 (`τ_W ≤ 2d`) ist scharf. | H (`(d, j) = (2,1)`, `(d,d)`); R (`p ≤ 31`, `d ≤ 4`, alle `j`) |
| Lemma 4 | Haben mindestens `t + 1` Spalten `m_k > t` (`t ≤ p − 2`), so verschwinden die Koeffizienten `e_j(u(W))`, `d < j ≤ t`, als **ternäre** Formen, und (1) gilt identisch auf dem ganzen Formenraum bis Grad `t`. | H; R |
| Lemma 6 | Quadrikfaktor mit Diskriminante vom Rang 3: das Momentfunktional hat den Annullator `Q²` (nicht `Q`), und jeder Annullator kleinen Grades ist Vielfaches von `Q²`. | H; R (`p = 11…31`) |
| Lemma 7 | Rang 2: Annullatoren kleinen Grades sind genau die Vielfachen einer Ebenengleichung (über Astras ebenes Annullatorlemma). | H + B (Nr. 419); R |
| **Satz 5** | **Raummodell, `d ≤ 2`, ohne Kleben.** Ist `p ≥ 47` prim und gibt es `t` mit `t₀(p) ≤ t ≤ p − 2` und `n(t) ≥ t + 1`, so gilt `τ_W = d`. Dabei `t₀(p) = ⌈(p+4)/3⌉` für `p > 257`. Insbesondere gilt das für `K = {(1,t,t³)}` ab `p ≥ 127`. | H (neu: Lemma 4, 6, 7, Zusammenbau) + Astra §4–5 (in der Gegenlese als „hält, falls G global zerfällt“ geprüft) |
| Satz 5′ | Dasselbe für jedes `D`, **sofern G keinen über `F̄_p` irreduziblen Faktor vom T-Grad `e ≥ 3` hat**. | Skizze (H) |
| Hürde | Faktoren vom Grad `e ≥ 3`. Für `(1,t,t³)` gibt es einen expliziten Faktor `F₆` vom Grad 6, der an allen Sekantennormalen zerfällt. Sein Momentfunktional hat bei `p = 101` keinen Annullator vom Grad `s ≤ 9` gegen Tests vom Grad `≤ 2s + 3`. Daraus ergibt sich die Vermutung N in §3.6. | R (Indiz), Vermutung |

**In einem Satz.** Die Reduktion „Raumfall ⇒ Spaltenmengen ohne zwei reiche Spalten“ gilt für
`(St*)_p` (dafür genügt `τ_W ≤ 2d`, Satz 6), aber **nicht** für die starke Form `τ_W = d`. Diese
scheitert genau an fast kollinearen Spaltenmengen (Lemma 3, Satz 3). Der dreidimensionale Ersatz
für den Klebeschritt gelingt für `d ≤ 2` vollständig (Satz 5, auch ohne reiche Spalten,
z. B. `(1,t,t³)` ab `p ≥ 127`). Für `d ≥ 3` bleiben genau die irreduziblen Faktoren vom Grad
`≥ 3` offen.

**Was das für `(St*)_p` heißt** (`M(T)/c_T ≤ τ_W/d`, Satz A, Nr. 418):

| Lage von `K` | `τ_W` | Belegart |
|---|---|---|
| zwei reiche Spalten | `≤ 2d` (Satz 6); `= d` außer bei fast kollinearem `K` (Satz 2, Lemma 3); dort bis `2d` (Satz 3) | B; H |
| `n(t) ≥ t + 1` für ein `t ≥ t₀(p)`, `d ≤ 2` | `= d` (Satz 5) | H |
| dasselbe, `d ≥ 3` | `= d`, falls kein Faktor vom Grad `≥ 3` (Satz 5′) | Skizze |
| sonst (z. B. `p − 1` Spalten auf einer Geraden plus eine; weniger als `p/3` Spalten mit mehr als `p/3` Sekanten) | offen | — |

---

## 1. Modell und Bezeichnungen

Wie in [286](LEMMA_Z_GROSS_PHANTOME.md) und bei Astra. `p` prim, `K ⊆ PG(2,p)` mit `p` Punkten,
spannend. `Sec` die Sekanten (Geraden mit `≥ 2` Punkten von `K`), `L̃ ⊆ F_p³` der 2-Raum zu `L`,
`f_L` eine Linearform mit Kern `L̃`, `L*` der duale Punkt. `m_k` die Zahl der Sekanten durch
`k ∈ K`, `s(P)` die Zahl der Sekanten durch einen Punkt `P`, `Z(K)` die Punkte außerhalb von `K`
auf keiner Sekante. `n(t) = #{k ∈ K : m_k > t}`. `β(K)` die kleinste Zahl von Punkten, die jede
Sekante treffen.

`W ⊆ F_p³`, `|W| = p + d`, mit (B) `W` trifft jede Nebenklasse jedes `L̃` und (G) keine Differenz
zweier Punkte von `W` liegt in einer Spaltenrichtung. Konflikt: Differenzrichtung auf einer
Sekante. `τ_W` kleinste Knotenüberdeckung, `M_W` größtes Matching des Konfliktgraphen. Stets
`τ_W ≥ d`, und `τ_W = d` genau dann, wenn `W` eine konfliktfreie `p`-Menge enthält. Reich:
`2m_k ≥ p + 2d`.

Zwei einfache Tatsachen (H): `s(k) = m_k ≤ p − 1` für `k ∈ K`, und `s(P) ≤ (p−1)/2` für
`P ∉ K` (die Sekanten durch `P` zerlegen einen Teil von `K` in Klassen mit `≥ 2` Punkten). Jede
Gerade durch einen Punkt von `Z(K)` enthält höchstens einen Punkt von `K`.

---

## 2. Teil 1: zwei reiche Spalten

### 2.1 Lemma 1 (Deckung)

Sei `g` eine affine Gerade mit Richtung `z₀ ∈ Z(K)`, `Y = g ∖ W` mit `j = |Y| ≥ 1`,
`|W ∩ g| = p − j` und `R = W ∖ g`, also `|R| = d + j`.

(a) Zu jeder Sekante `L` und jedem `y ∈ Y` gibt es `w ∈ R` mit `w − y ∈ L̃`.
(b) Für `w ∈ R` sind die Richtungen `[w − y]`, `y ∈ g`, die `p` Punkte `≠ z₀` der Geraden
`ℓ_w = z₀[w − y₀]`. Darauf liegt höchstens ein Punkt von `K`.
(c) Ist `m_k > d + j`, so gibt es zu jedem `y ∈ Y` ein `w ∈ R` mit `w − y ∈ ⟨k⟩`.
(d) Jedes `w ∈ R` gehört in (c) zu höchstens einem Paar `(k, y)`. Also `j · n(d + j) ≤ d + j`.
(e) `j·|Sec| ≤ Σ_{w∈R} Σ_{y∈Y} s([w − y]) ≤ (d + j)(j + 1)(p − 1)/2`.

*Beweis (H).* (a) Wegen `z₀ ∉ L` trifft `g` jede Nebenklasse von `L̃` genau einmal. Die Klasse
`y + L̃` muss nach (B) einen Punkt von `W` enthalten, und kein Punkt von `g ∩ W` liegt darin.
(b) Aus `w − y = λ(w − y′)` mit `λ ≠ 1` folgte `w ∈ g`. Zwei `K`-Punkte auf `ℓ_w` machten
`ℓ_w ∋ z₀` zur Sekante. (c) Für festes `y` und `w` mit `[w − y] ≠ k` liegt `w` in der Klasse
`y + L̃` für höchstens eine Sekante `L ∋ k` (die Gerade `k[w − y]`). Ohne ein `w` mit
`[w − y] = k` bräuchten die `m_k` Sekanten durch `k` also `m_k ≤ |R| = d + j` Punkte. (d) folgt
aus (b): Auf `ℓ_w` liegt höchstens ein `K`-Punkt, und er gehört zu genau einem `y`. (e) Zähle die
Paare `(L, y)` mit (a). Für festes `w` sind die `j` Punkte `[w − y]` verschieden, höchstens einer
liegt in `K`. Das gibt `≤ (p − 1) + (j − 1)(p − 1)/2`. ∎

### 2.2 Satz 2

*Sei `p` prim und `K` mit zwei reichen Spalten. Jede der folgenden Bedingungen erzwingt
`τ_W = d`:*
(i) `|Sec(K)| > (d + 1)(p − 1)`;
(ii) `n(d + j) > 1 + d/j` für `1 ≤ j ≤ d`, insbesondere `n(2d) ≥ d + 2`;
(iii) `β(K) > 2d`.

*Beweis (H).* Satz 6 (Nr. 418, B) liefert eine Gerade `g` mit Richtung in `Z(K)` und
`|W ∩ g| = p − j`, `0 ≤ j ≤ d`. Sei `j ≥ 1`. (i): Nach Lemma 1(e) ist
`|Sec| ≤ (d + j)(j + 1)(p − 1)/(2j) = (j + d + 1 + d/j)(p − 1)/2`. Der Ausdruck ist konvex in `j`
und hat an beiden Enden `j = 1` und `j = d` den Wert `(d + 1)(p − 1)`. (ii): Widerspruch zu
Lemma 1(d). (iii): Nach Lemma 1(a) treffen die `≤ 2d` Punkte `[w − y]`, `w ∈ R`, für festes
`y ∈ Y` jede Sekante. Also `j = 0`. Dann ist `g ⊆ W` konfliktfrei (`z₀` liegt auf keiner
Sekante), und `τ_W ≤ d`. ∎

Für Kegelschnittspalten ist `|Sec| = C(p,2)`, und (i) gilt für `p > 2d + 2`. Das verbessert die
Schranke `p > 4d` aus der Gegenlese (§2.2 dort), die keinen Restfall `p = 11, d = 3` braucht.

### 2.3 Lemma 3 (Struktur, wenn (ii) scheitert)

*Sei `p > 4d² − 2d + 1` prim, `K` mit zwei reichen Spalten und `n(2d) ≤ d + 1`. Dann gibt es eine
Gerade `A` mit `|A ∩ K| ≥ p − d − 1`. Die `b = |K ∖ A|` Spalten außerhalb erfüllen
`2 ≤ b ≤ d + 1` und umfassen alle reichen Spalten. Für jede W-Schicht ist
`d ≤ τ_W ≤ d + ⌊d/(b − 1)⌋`.*

*Beweis (H).* Mindestens `p − d − 1 ≥ 1` Spalten sind klein (`m_k ≤ 2d`). Die höchstens `2d`
Sekanten durch eine kleine Spalte `x` überdecken die übrigen `p − 1` Spalten, also trägt eine
davon, `A`, mindestens `1 + (p − 1)/(2d)` Spalten. Eine kleine Spalte `y ∉ A` sähe diese auf
verschiedenen Sekanten, also `m_y ≥ 1 + (p − 1)/(2d) > 2d`, Widerspruch. Also liegen alle kleinen
Spalten auf `A`. Eine Spalte auf `A` hat höchstens `1 + b ≤ d + 2` Sekanten und ist nicht reich
(`2(d + 2) < p + 2d`). Die beiden reichen Spalten liegen also außerhalb, `b ≥ 2`. Zur Schranke:
Satz 6 gibt `g` und `j`. Die `b` Spalten außerhalb haben
`m ≥ |A ∩ K| ≥ p − d − 1 > d + j`, also nach Lemma 1(d) `jb ≤ d + j`. Löschen von `R` gibt
`τ_W ≤ d + j`. ∎

Die Stichproben (R, `paarbudget.py`) passen dazu. Zufällige `K` mit zwei reichen Spalten erfüllen
(ii) und (iii) immer, bei `p = 11, 13, 17, 19, 23` und `d = 2, 3`. Für `d = 3` scheitert (i)
teilweise, bei `p = 11` sogar immer. Fast kollineare `K` mit `b ≤ d + 1` verletzen alle drei
Bedingungen. Mit `b = d + 2` gilt (ii) wieder.

### 2.4 Satz 3 (Gegenbeispiel zur starken Form)

Sei `A = {X₃ = 0}`, `K ∩ A = {(1, t, 0) : 0 ≤ t ≤ p − 3}`, `x₁ = (0,0,1)`, `x₂ = (1,−1,1)`.
Die Gerade `x₁x₂` trifft `A` im Nicht-`K`-Punkt `n₁ = (1,−1,0)`. Die übrigen Nicht-`K`-Punkte von
`A` heißen `n₂, n₃`.

*Für jedes `d ≥ 2` und jede Primzahl `p ≥ 3d + 1` gibt es W-Schichten mit `τ_W = M_W = 2d`.
Für `d = 2`, `p ≥ 7`, auch mit `τ_W = M_W = 3`. Beide Zusatzspalten sind reich (`m = p − 1`).*

*Beweis (H).*
1. **Sekanten und `Z`.** Jede Sekante außer `A` enthält `x₁` oder `x₂`. `m_{x_i} = p − 1`, reich
   für `p ≥ 2d + 2`. `Z(K) = {P₁, P₂}` mit `P₁ = x₁n₂ ∩ x₂n₃`, `P₂ = x₁n₃ ∩ x₂n₂`. Ein Punkt
   außerhalb von `A` auf keiner Sekante muss nämlich von `x₁` und `x₂` aus auf `{n₂, n₃}` zeigen
   (`n₁` liegt auf der Sekante `x₁x₂`), und `x₁n_i ∩ x₂n_i = n_i ∈ A`. Umgekehrt enthält jede
   Gerade durch `P₁` höchstens einen `K`-Punkt.
2. **Bau.** `z₀ = P₁`, `g = F_p z₀`, `y_c = c z₀`. Fehlwerte `C ⊆ F_p`, `|C| = j`.
   `W = {y_c : c ∉ C} ∪ R`.
   - Fall `j = d ≥ 2`: `R = {w_{c,1}, w_{c,2} : c ∈ C}` mit `w_{c,i} = y_c + λ_{c,i} x_i`.
     Dabei `λ_{c,1} = (σ(c) − c) f_A(z₀)/f_A(x₁)` für eine fixpunktfreie Permutation `σ` von `C`,
     also `f_A(w_{c,1}) = f_A(y_{σ(c)})`. `λ_{c,2} ≠ 0` ist frei.
   - Fall `d = 2, j = 1`: `R = {y + λ₁x₁, y + λ₂x₂, y + μa₀}` mit `a₀ ∈ K ∩ A`.
3. **(B).** Für `L ∋ x_i` ist `f_L(w_{c,i}) = f_L(y_c)`, und `g ∩ W` liefert alle übrigen Werte
   (`f_L(z₀) ≠ 0`). Für `A` liefern `w_{σ⁻¹(c),1}` bzw. `y + μa₀` den Wert `f_A(y_c)`.
4. **(G).** Innerhalb von `g`: `z₀ ∉ K`. Zwischen `w ∈ R` und `y′ ∈ g ∩ W`: Der einzige
   `K`-Punkt auf `ℓ_w` wird bei `y_c ∉ W` angenommen (Lemma 1(b)). Innerhalb von `R`:
   `w_{c,1} − w_{c′,1}` hat Richtung auf `z₀x₁`, deren einziger `K`-Punkt `x₁` nur bei `c = c′`
   erreicht würde. Ebenso für Index 2. `w_{c,1} − w_{c,2}` liegt auf `x₁x₂` (`K`-Punkte nur
   `x₁, x₂`). Für `c ≠ c′` durchläuft `[v − λ x₂]` mit `v = (c − c′)z₀ + λ_{c,1}x₁ ∉ ⟨x₁, x₂⟩`
   die Gerade `[v]x₂` ohne `x₂`, auf der höchstens ein weiterer `K`-Punkt liegt. Das verbietet je
   Paar höchstens einen Wert von `λ_{c′,2}`, zusammen `≤ j − 1 < p − 1`. Im Fall `j = 1` liegen
   die drei Differenzen auf `x₁x₂`, `x₁a₀`, `x₂a₀`, die jeweils genau die beiden Endpunkte als
   `K`-Punkte haben.
5. **`τ_W`.** `w ∈ R` ist mit `y′ ∈ g` konfliktfrei nur bei `[w − y′] ∈ Z(K) ∖ {z₀} = {P₂}`,
   also mit höchstens einem Punkt von `g`. Eine konfliktfreie Menge mit einem Punkt aus `R` hat
   damit `≤ d + j + 1 ≤ p − j` Punkte. `g ∩ W` ist konfliktfrei mit `p − j` Punkten. Also ist die
   größte konfliktfreie Menge `p − j` groß und `τ_W = d + j`. Jedes `w ∈ R` hat
   `≥ p − j − 1` Konfliktpartner auf `g`, daraus ein Matching der Größe `d + j`. ∎

R (`gegenbeispiel.py`): `p = 7, …, 31`, `d = 2, 3, 4`, alle `1 ≤ j ≤ d` mit
`p ≥ max(2d + 2, d + 2j + 1)`, zwei Lagen von `x₂`. (B), (G) geprüft, `τ_W` und `M_W` exakt:
immer `τ_W = M_W = d + j` (128 Fälle). In der Lage „`x₁x₂ ∩ A ∈ K`“ ist `m_{x_i} = p − 2`, und an
der Randzeile `p = 2d + 3` gibt es dann keine reiche Spalte. Das sind W-Schichten mit `τ_W > d`
außerhalb von Satz 6 (`p = 7, d = 2` und `p = 11, d = 4`).

**Folgerung 3a.** Für `d ≥ 2` ist „`τ_W = d` für jedes spannende `K` mit zwei reichen Spalten“
für **jede** Primzahl `p ≥ 3d + 1` falsch, ohne Teilkörper. Satz 6 ist scharf. Für `(St*)_p`
schadet das nicht: `M(T)/c_T ≤ τ_W/d ≤ 2`. `d = 1` bleibt unberührt, denn bei `b = 2`, `j = 1`
fehlt der dritte Punkt für die Sekante `A`.

---

## 3. Teil 2: globaler Zerfall dreidimensional

### 3.1 Lemma 4 (ternäres Verschwinden)

*Sei `t ≤ p − 2` mit `n(t) ≥ t + 1`. Dann ist `e_j(u(W)) = 0` als ternäre Form für `d < j ≤ t`.
Mit `G(T,u) = Σ_{j≤d} (−1)^j e_j(u(W)) T^{d−j}` gilt identisch in `u` (über `F̄_p`)*
```
Σ_{w∈W} u(w)^n = Σ_{G(α,u)=0} α^n      (0 ≤ n ≤ t).     (1)
```
*Beweis (H).* An jeder Sekantennormalen ist `∏_W (T − u(w)) = (T^p − T)G`, also verschwindet
`e_j` für `d < j ≤ p − 2` auf `Sec*` (Astra §2, Gegenlese 1.2). Auf der dualen Geraden `k*` liegen
`m_k > t ≥ j` Punkte von `Sec*`, also verschwindet `e_j` auf `k*`. Eine Form vom Grad `j`, die auf
`t + 1 > j` verschiedenen Geraden verschwindet, ist null. Newton verwendet für `n ≤ t` nur
`e_1, …, e_n`. ∎

R (`ternaer.py`): Kegelschnitt und `(1,t,t³)` bei `p = 11, 13` mit `t* = 9, 5` bzw. `11, 6`.
Verschwinden und (1) wurden an allen `u ∈ F_p³` geprüft. Für die Gegenbeispiele aus Satz 3 ist
`n(t) ≥ t + 1` nur für `t ≤ 2`, und `e₃` verschwindet nicht (an 1000 von 1331 Formen bei
`p = 11`). Die Voraussetzung ist dort also wirklich verletzt.

Folge: Das Gegenbeispiel aus der Gegenlese ist `G* = T² − Δ` mit `Δ = u₂² − 4u₁u₃`. Für
Kegelschnittspalten (`t = p − 2`) ist (1) mit `G*` statt `G` eine sinnvolle, global
formulierbare Frage. Der Schritt „Zerfall auf Büscheln ⇒ globaler Zerfall“ entfällt.

### 3.2 Funktional eines Quadrikfaktors

Sei `F = T² − s(u)T + q(u)` ein über `F̄_p` irreduzibler Faktor von `G`, `s(u) = 2u·x₀`,
`Δ = s² − 4q`. Weil `F` irreduzibel ist, hat `Δ` den Rang 2 oder 3: bei Rang `≤ 1` wäre `Δ = c·l²`,
und `F` zerfiele über `F̄_p`. Für `n < p` erzeugen die `(u·x)^n` den Raum `P_n` der Formen vom
Grad `n`. Damit ist `L_F` auf Polynomen vom Grad `≤ t` wohldefiniert durch
`L_F((u·x)^n) = α^n + β^n` (Potenzsummen der Wurzeln), also `L_F(x^a) = (a!/n!)·[u^a]π_n(u)`.
Quadratische Ergänzung gibt `L_F(f) = L⁰(f(· + x₀))` mit `L⁰((u·x)^k) = 2(Δ(u)/4)^{k/2}` für
gerades `k` und `0` sonst.

Hat `G` die Linearfaktoren `T − u(z_i)` und die Quadrikfaktoren `F_i` (Vielfachheit `μ_i ≤ d/2`,
also `≢ 0 mod p`), so sagt (1) für `deg f ≤ t`:
```
Σ_{w∈W} f(w) = Σ_i f(z_i) + Σ_i μ_i L_{F_i}(f).     (1′)
```

### 3.3 Lemma 6 (Rang 3)

Nach linearem Koordinatenwechsel über `F̄_p` ist `Δ/4 = v·v`, und es gilt `L⁰ = 2Λ` mit
`Λ((v·y)^{2i}) = (v·v)^i` und `Λ(ungerade) = 0`. Sei `r² = y·y` und `Q = r² − 1`.

*(a) `Λ(Q² f) = 0` für alle `f` mit `deg(Q²f) ≤ t`.*
*(b) Sei `2σ + 2 ≤ t` (also `2σ + 3 < p`) und `h` vom Grad `≤ σ` mit `Λ(hf) = 0` für alle `f` vom Grad
`≤ σ + 2`. Dann gilt `Q² | h`.*

*Beweis (H).*
- Auf `P_L` (`L` gerade, `L < p`) ist `Λ(F) = Δ^{L/2}F/L!`, denn beide Seiten sind linear und
  stimmen auf `(v·y)^L` überein (`Δ(v·y)^m = m(m−1)(v·v)(v·y)^{m−2}`).
- **Identität (\*):** `Λ(r^{2a}F) = ((L + 1 + 2a)/(L + 1))·Λ(F)` für `F ∈ P_L`. Über `ℚ` folgt sie
  aus der erzeugenden Funktion `Λ(e^{v·y}) = cosh|v|`, weil `Λ(r² e^{v·y}) = Δ_v Λ(e^{v·y})` und
  `Δ_v^a cosh|v| = cosh|v| + 2a·sinh|v|/|v|`. Dafür sind
  `Δ(|v|^{2i}/(2i)!) = (2i+1)|v|^{2i−2}/(2i−1)!` und
  `Δ(|v|^{2i}/(2i+1)!) = |v|^{2i−2}/(2i−1)!` in drei Variablen zu prüfen. Beide Seiten sind
  `ℤ_(p)`-linear, solange `L + 2a + 1 < p`, also gilt (\*) auch modulo `p`.
- Aus (\*): `Λ(QF) = 2Λ(F)/(L + 1)` und `Λ(Q^c F) = 0` für `c ≥ 2`. Das ist (a).
- **Fischer-Zerlegung.** Für `n ≤ σ` ist `P_n = ⊕_a r^{2a} ℋ_{n−2a}` (`ℋ_l` harmonische Formen
  vom Grad `l`). Grund: `Δ(r^{2b}H_l) = 2b(2b + 2l + 1)r^{2b−2}H_l` mit Faktoren `≠ 0 mod p` für
  `2σ + 1 < p`. Einsetzen von `r² = Q + 1` gibt `h = H₀ + QH₁ + Q²h₂` mit `H₀, H₁` in
  `⊕_{l≤σ} ℋ_l`.
- **Paarung.** Für harmonische `H ∈ ℋ_l`, `G ∈ ℋ_{l′}` gilt
  `Δ^m(HG) = 2^m Σ_τ ∂_τH ∂_τG` (Summe über geordnete `m`-Tupel, Induktion mit Leibniz und
  `Δ∂_τH = 0`). Für `2m = l + l′` und `l ≠ l′` verschwindet das (`m` übersteigt den kleineren
  Grad). Für `l = l′` ist es `2^l l! [H,G]` mit dem Fischer-Produkt `[H,G] = Σ_α α! H_α G_α`. Also
  ist `Λ(QHG) = Σ_l c_l [H_l, G_l]` mit `c_l = 2^{l+1} l!/(2l+1)! ≠ 0`. `[·,·]` ist auf `P_l`
  nicht ausgeartet, und `ℋ_l ⊥ r²P_{l−2}` (`[r²f, H] = [f, ΔH]`). Also ist es auf `ℋ_l`
  nicht ausgeartet.
- Tests `f = QG` mit `G ∈ ⊕ℋ_l`: Nach (a) bleibt `Λ(QH₀G) = 0` für alle `G`, also `H₀ = 0`.
  Tests `f = G`: `Λ(QH₁G) = 0`, also `H₁ = 0`. ∎

Bemerkung: In Charakteristik 0 ist `Λ` die Doppelschicht auf der Kugel
(`cosh|v| = (1 + v·∇_v)(sinh|v|/|v|)`). Deshalb annulliert `Q²` und nicht `Q`. Astras ebene
Aussage „kein Annullator kleinen Grades“ überträgt sich also **nicht** wörtlich. Sie gilt modulo
`(Q²)`, und das genügt für die Dimensionszählung.

R (`annullator.py` (a)) für `G* = T² − (u₂² − 4u₁u₃)` bei `p = 11, 13, 17, 23, 31`: `Q²` mit
`Q = x₂² − x₁x₃ − 1` annulliert, `Q` nicht. Die Annullatoren vom Grad `≤ s` gegen Tests
`≤ s + 2` haben die Dimension `C(s−1, 3)` (= Vielfache von `Q²`), für alle gerechneten `s ≤ 8`.

### 3.4 Lemma 7 (Rang 2)

Bei Rang 2 ist in geeigneten Koordinaten `Δ/4 = v₁v₂` und `L⁰((v·y)^{2i}) = 2(v₁v₂)^i`. Also
`L⁰(y^a) = 0` außer für `a = (i,i,0)`, und `L⁰(y₁^iy₂^i) = 2/C(2i,i)`. Das ist zweimal Astras
ebenes Funktional `L` in der Ebene `P = {y₃ = 0}`. `L⁰` hängt nur von `f|_P` ab.

*Sei `4σ + 2 < p`, `4σ ≤ t`, `h` vom Grad `≤ σ` mit `L⁰(hf) = 0` für alle `f` vom Grad `≤ 3σ`.
Dann gilt `y₃ | h`.*

*Beweis (H + B).* `h₀ = h|_P` annulliert Astras `L` gegen alle `f(y₁,y₂)` vom Grad `≤ 3σ`. Nach
Gewichten zerlegt: Eine Komponente `x^w P(xy)` liefert mit den Tests `y^w Q^c`, `c ≤ s`, das
Polynom `H(z) = z^w P(z)` vom Grad `s ≤ σ` mit `ℓ(H Q^c) = 0`. Astras Cauchy-Matrix
`(A_{i+j})_{i,j≤s}`, `A_k = (−1)^{k+1}/(2k−1)` (Nr. 419 B, Gegenlese 1.4 R), ist für
`4s + 2 < p` invertierbar. Testgrad `w + 2s ≤ 3σ`, Gesamtgrad `≤ 4σ`. Also `h₀ = 0`. ∎

R (`annullator.py` (b)): Für `G = T² − u₁u₂` haben die Annullatoren vom Grad `≤ s` die Dimension
`C(s+2, 3)` (= Vielfache von `x₃`), bei `p = 11, …, 31`, `s ≤ 8`.

### 3.5 Satz 5 (`d ≤ 2`)

Setze `σ₃ = min{σ : C(σ+3,3) − C(σ−1,3) > p + 2}`, `σ₂ = min{σ : C(σ+2,2) > p + 2}` und
`t₀(p) = max(⌈(p+4)/3⌉, 2σ₃ + 2, 4σ₂)`.

*Sei `p ≥ 47` prim, `d ∈ {1, 2}`, `K` spannend, und es gebe `t` mit `t₀(p) ≤ t ≤ p − 2` und
`n(t) ≥ t + 1`. Dann ist `τ_W = d` für jede W-Schicht.*

*Beweis.*
1. (H) Lemma 4 gibt (1) bis Grad `t`.
2. (H) `G` zerfällt über `F̄_p` in Linearfaktoren. Für `d = 1` ist `G = T − u(ΣW)`. Sei `d = 2`
   und `G` irreduzibel. Nach (1′) ist `Σ_W f = L_G(f)` für `deg f ≤ t`.
   - Rang 3: Vielfache von `Q_G²` haben in `P_{≤σ₃}` die Kodimension
     `C(σ₃+3,3) − C(σ₃−1,3) > p + 2 ≥ codim I(W)`. Also gibt es `h ∈ I(W)` vom Grad `≤ σ₃` mit
     `Q_G² ∤ h`. Dann ist `L_G(hf) = Σ_W hf = 0` für `deg f ≤ t − σ₃`, und `t − σ₃ ≥ σ₃ + 2`.
     Das widerspricht Lemma 6(b).
   - Rang 2: Ebenso mit `h ∈ I(W)` vom Grad `≤ σ₂`, das die Ebene `P_G` nicht enthält
     (Kodimension `C(σ₂+2,2) > p + 2`), gegen Lemma 7 (`t − σ₂ ≥ 3σ₂`).
3. (H) Die Wurzeln `z_i` liegen in `F_p³`. An jeder Sekantennormalen sind die Wurzeln von `G` in
   `F_p`, die Normalen spannen den Dualraum, und Frobenius vertauscht die `z_i`. (Für Astra §4
   ist das nicht nötig.)
4. (Astra §4, Gegenlese 2.1 H) `μ = 1_W − Σ δ_{z_i}` erfüllt (3) bis Grad `t` und hat Gewicht 1
   auf jeder Sekantennebenklasse. Es gilt `|S| ≤ p + 2d ≤ 3t` und `t + 1 > 2d`. Die
   Matroid-Partition legt `S` in eine Ebene.
5. (Astra §5 Fall 2, Gegenlese 2.1 H) In der Ebene: `≥ (p+3)/2` bestimmte Richtungen
   (Blokhuis, Z), (3) bis `(p+1)/2`, Träger auf einer Kurve vom Grad `≤ 2`, keine negativen
   Gewichte. `μ` ist die Indikatorfunktion von `p` konfliktfreien Punkten von `W`. Die
   Schwellen dort (`p ≥ 4d + 33` für `s = 3`, Konkavität in `s` bis `s_max`) prüft
   `schranken.py`. ∎

R (`schranken.py`): Alle Bedingungen gelten für jede Primzahl `47 ≤ p < 5000` mit `t = t₀(p)`. Für
`p > 257` ist `t₀(p) = ⌈(p+4)/3⌉` (bis 20 000 gerechnet). Darüber folgt das aus
`σ₂ ≤ √(2p + 4)` und `σ₃ < σ₂`. Für `(1,t,t³)` ist `m_k ≥ (p−1)/2` (Gegenlese 4.3), also
`n((p−3)/2) = p`. Mit `t = (p−3)/2` gelten alle Bedingungen ab `p = 127`. Engpass ist
Bedingung (c) `t ≥ 4σ₂` aus Lemma 7.

**Einordnung.** Satz 5 repariert Astras Fall 2 für `D ≤ 2`. Die Voraussetzung ist dieselbe wie
Astras Sekantenbedingung mit `b = ⌈p/3 + 2D + 3⌉`: etwa `p/3` Spalten mit je mehr als `p/3`
Sekanten. Kleben ist nicht nötig, Büschel und reiche Spalten auch nicht.

### 3.6 Prüfung am Kegelschnitt-Gegenbeispiel

Die Vorgabe war, zuerst zu prüfen, dass das Argument bei `G* = T² − Δ` richtig „irreduzibel“ sagt,
ohne `τ_W = d` zu verletzen.
- `Δ = u₂² − 4u₁u₃` hat Rang 3. Das Argument erkennt `G*` als irreduzibel, obwohl `G*` auf allen
  `p` Büscheln und an allen Sekantennormalen zerfällt (R, Gegenlese 2.2). Es benutzt keine Büschel.
- Für Kegelschnittspalten gilt Lemma 4 mit `t = p − 2`. Schritt 2 von Satz 5 (Rang 3) schließt
  dann aus, dass eine W-Schicht `W` mit `|W| = p + 2` die Momente von `G*` hat, schon für jede
  Primzahl `p ≥ 11` (`2σ₃ + 2 ≤ p − 2`, R: `schranken.py` Bedingung (b)). Das widerspricht
  nichts: Nach Satz 2(i) ist `τ_W = d` für `p > 2d + 2`. Jede W-Schicht ist dann Gerade plus `d`
  Punkte, und ihr `G` zerfällt global (R: `ternaer.py` (a)).
- `G*` ist also ein abstraktes Überschusspolynom, das jede Büschelprüfung besteht. Erst die
  Momente bis Grad `≈ p` schließen es aus, mit dem Annullator `Q²` statt Astras „kein
  Annullator“.

### 3.7 Satz 5′ und die genaue Hürde (`d ≥ 3`)

**Satz 5′ (Skizze, H).** Hat `G` über `F̄_p` nur Faktoren vom T-Grad `≤ 2`, so gilt die Aussage von
Satz 5 für jedes `D`, sobald `p ≥ p₁(D)` und `t ≥ ⌈(p + 2D)/3⌉ + O_D(√p)`. Trennung: Sei
`h ∈ I(W ∪ {z_i})` vom Grad `σ = O(√p)` (Kodimension `≤ p + 2D`). Man multipliziert die Tests mit
den Annullatoren `A_i` (`Q_i²` bzw. Ebene `P_i`) aller anderen Faktoren. Lemma 6(b) bzw. Lemma 7
gibt dann `Q₁² | h·∏A_i` bzw. `P₁ | h·∏A_i`. Verschiedene Faktoren geben teilerfremde `Q_i`. Nur
Rang-2-Faktoren **derselben** Ebene lassen sich so nicht trennen. Für sie gilt Astras ebene
Trennung (Nr. 419 B, `p₀ = 2^{O(D)}`), angewandt auf `(h∏A_i)|_P`. Konstanten sind nicht
ausgeführt.

**Hürde.** Es bleiben die irreduziblen Faktoren `F` vom T-Grad `e ≥ 3`. Für sie fehlt:

- **Weg A (Momente, Vermutung N):** *Für irreduzibles `F` vom Grad `e ≥ 3`, das nicht nur von
  zwei Linearformen in `u` abhängt, hat `L_F` keinen Annullator vom Grad `σ` gegen Tests vom Grad
  `≤ 2σ + c_e` (für `p ≥ p₀(e)`). Dasselbe gilt für Summen verschiedener solcher Funktionale
  zusammen mit Quadrikfunktionalen modulo deren Annullatoren.* Mit N ginge die Dimensionszählung
  aus Satz 5 durch, schon mit `σ ≈ (6p)^{1/3}`. Indizien (R, `annullator.py` (c), `p = 101`):
  Für den Faktor `F₆` zu `(1,t,t³)` verschwinden alle Annullatoren vom Grad `s ≤ 9` bei Tests vom
  Grad `≤ 2s + 3` (bei `s + 4` gibt es scheinbare Randannullatoren). Zufällige `F` vom Grad 3 und 4
  haben gar keine Annullatoren (`s ≤ 7`). Faktoren, die nur von zwei Linearformen abhängen, leben
  auf einer Ebene. Für sie braucht man Astras ebenen Punktzählschritt.
- **Weg B (Büschel und Geraden, wie im Auftrag vorgeschlagen):** `F|_{k*}` zerfällt auf jedem
  guten Büschel (Astra §2–3, braucht `m_k ≥ p/3 + 10(D+1)²√p`, für `(1,t,t³)` bei `D = 3` erst
  ab `p ≈ 9·10⁵`). Dann enthält die Fläche `F = 0` mindestens `e·p` Geraden. Nötig wären eine
  Geradenschranke für nicht geregelte Flächen in Charakteristik `p > e` (Salmon–Cayley–Segre
  `11e² − 32e + 24` in Charakteristik 0; positive Charakteristik Z, nicht geprüft) und eine
  Klassifikation geregelter Flächen mit `p` vollständig zerfallenden ebenen Schnitten durch
  `O = (1:0:0:0)`. Kegel mit Spitze `V` geben solche Schnitte genau für die Ebenen durch `OV`,
  also für Spalten auf einer Geraden. Den allgemeinen Fall habe ich nicht bewiesen.

**Der Faktor `F₆` zu `(1,t,t³)`.** Eine Gerade `u` schneidet `y = x³` in `t₁, t₂, t₃` mit
`Σt_i = 0`. Die sechs Werte `±u₃(t_i − t_j)` sind Wurzeln von
`F₆ = T⁶ + 6u₂u₃T⁴ + 9u₂²u₃²T² + 4u₂³u₃³ + 27u₁²u₃⁴`. Das ist homogen vom Grad 6 mit
Koeffizienten in `ℤ[u]` (Resolvente der Diskriminante). R (`ternaer.py` (c)): `F₆` zerfällt an
**allen** Sekantennormalen über `F_p` (`p = 11, 13, 17`), auf **keinem** der `p` Büschel
vollständig. `F₆` ist für `(1,t,t³)` das Gegenstück zu `G*` beim Kegelschnitt, ab `d ≥ 6`. Weg B
schlösse ihn über die Büschel aus, Weg A bräuchte N. Ob `F₆` über `F̄_p` irreduzibel ist, habe ich
nicht geprüft.

---

## 4. Gegenrechnung `p = 11, 13`, Raummodell, `d = 2`

| Rechnung | Ergebnis | Belegart |
|---|---|---|
| Satz 3, fast kollinear, `p = 11` | `\|Sec\| = 20` (Lage 1) bzw. 18, `\|Z\| = 2` bzw. 6, zwei reiche Spalten, `τ_W = M_W = 3` (`j = 1`) und `4` (`j = 2`) | R |
| Satz 3, `p = 13` | `\|Sec\| = 24` bzw. 22, `τ_W = M_W = 3, 4` | R |
| Satz 2 an 35 bzw. 40 zufälligen `K` mit zwei reichen Spalten | (i), (ii), (iii) stets erfüllt, also `τ_W = 2` | R + H |
| Lemma 4, Kegelschnitt / `(1,t,t³)` | `t* = 9 / 5` (`p = 11`), `11 / 6` (`p = 13`). `e_j = 0` und (1) an allen `u ∈ F_p³` | R |
| `(1,t,t³)`, `τ_W` bei `p = 11, 13` | **nicht entschieden**. Satz 5 greift erst ab `p = 127` (allgemein `t₀(p) > p − 2` für `p ≤ 43`). Keine neue Suche; die CP-SAT-Suche der Gegenlese (`p = 11`, 15 min) endete `UNKNOWN` | — |
| `F₆`, `p = 11, 13` | zerfällt an allen 25 bzw. 34 Sekantennormalen, auf keinem Büschel vollständig | R |

Die Rechnungen lassen sich in Sekunden wiederholen. Sie entscheiden die Lage bei kleinem `p` nur für
reiche und fast kollineare Spaltenmengen.

---

## 5. Reproduktion

```
cd scripts/fernziel/lemma_z_st_stern_raum && sh run_all.sh > /tmp/a.txt && diff /tmp/a.txt ausgabe.txt && sha256sum -c SHA256SUMS
```

Python 3, nur Standardbibliothek, deterministisch (feste Seeds), Laufzeit etwa 8 s auf einem Kern.
Dateien: `gemein.py` (Modell, (B), (G), Knotenüberdeckung, Matching), `momente.py`
(Momentfunktionale, Rang modulo `p`), `gegenbeispiel.py` (Satz 3), `paarbudget.py` (Satz 2,
Lemma 3), `ternaer.py` (Lemma 4, `F₆`), `annullator.py` (Lemma 6, 7, Hürde), `schranken.py`
(Satz 5), `run_all.sh`, `ausgabe.txt`, `SHA256SUMS`.

## HANDOVER

```text
branch: claude/dazzling-pasteur-9w766h (Basis main @ f349059), eigener PR
commit: der Commit dieses PR (Hash im PR)
target: Lemma Z, (St*)_p im Raummodell (Korang 3), p prim; Nachtrag 311, TQ-STSTERN-KLEBEN
live_record: unveraendert (kein Suchlauf nach CA-Rekorden)
run_log_last3: STAERKE5-DD-MAX-P7 (#815) | GEGENLESE-ST-STERN-KORANG (#816) |
  GEGENLESE-RANG5-DDMAX (Upload); kein neuer Eintrag (Auftrag)
gate_status: verifiers/SHA256SUMS 3/3 OK; test_verifiers 23/23; git diff main -- verifiers/ leer
files: 11 neu (dieses Dokument; scripts/fernziel/lemma_z_st_stern_raum/: 7 .py, run_all.sh,
  ausgabe.txt, SHA256SUMS) / 0 geaendert / geschuetzte Pfade: leer
ergebnis: Punkt 3 bewiesen und verschaerft (Satz 2: (d+1)(p-1) statt 2d(p-1), dazu (ii), (iii));
  Gegenbeispiel zur starken Form tau_W = d bei zwei reichen Spalten (Satz 3, tau_W = 2d,
  alle p >= 3d+1); Punkt 1 fuer d <= 2 vollstaendig (Satz 5, ohne Kleben, (1,t,t^3) ab p = 127)
deviations: Punkt 2 nur fuer d <= 2; fuer d >= 3 Huerde (Faktoren e >= 3) benannt, nicht geloest;
  (1,t,t^3) bei p = 11, 13 nicht entschieden (keine neue Suche); ANSAETZE nicht angefasst.
  Budget: Rechnungen < 1 min gesamt, Repro 8 s
unverified: Satz 2, Lemma 3, Satz 3, Lemma 4, 6, 7, Satz 5 (H, ohne Fremdgegenlese);
  Satz 5' (Skizze, Konstanten offen); Vermutung N (nur R-Indiz p = 101); Astra §4-5 (H Astra,
  Gegenlese Opus 2.1); Blokhuis 1994, Salmon-Cayley-Segre, Fischer-Zerlegung klassisch (Z)
repro: cd scripts/fernziel/lemma_z_st_stern_raum && sh run_all.sh | diff - ausgabe.txt && sha256sum -c SHA256SUMS
  ausgabe.txt sha256 9594ba0116ac8704ae3173bc32a30f7b1393124cbc7c074156e908a5987a9a9e
decision_question:
  (a) Fremdgegenlese (andere Modellfamilie) von Satz 3 und Satz 5: Formel tau_W = 2d bei
      fast kollinearem K bzw. tau_W = d fuer d <= 2 unter n(t) >= t+1, t >= t0(p);
      Vorhersage beide halten; Tabellenwert danach Nr. neu (B), ANSAETZE: KLEBEN ersetzt
  (b) Vermutung N (keine Annullatoren fuer e >= 3) angreifen: Formel dim Ann_s = 0 bei
      Tests 2s + c; Vorhersage haelt fuer nicht-zylindrische F; Tabellenwert Satz 5 fuer alle D
  (c) Strang ruhen lassen: (St*)_p im Raummodell offen nur noch fuer d >= 3 und fuer K ohne
      n(t0) >= t0+1; Tabellenwert unveraendert
```
