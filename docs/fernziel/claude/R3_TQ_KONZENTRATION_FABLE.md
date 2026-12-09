> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 22:58
> - Batch: Auftrag claude:msgbatch_01T6AdQrvAwjEmUgUQ8ZbrXb, abgegeben 09.12.2026, 22:40, fertig 09.12.2026, 22:56
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 52.608 · Ausgabe 108.826 (davon Denken 95.705)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,39 US-$ (Eingabe 52.608 × 4 $/M, Ausgabe inkl. Denken 108.826 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Konzentrationslemma: für zwei Haufen bewiesen (`q` ungerade, Lagen nahe allgemeiner Position); als Folgerung aus Ü, Profil und Kreuzung allein widerlegt

**Kurzfassung.**
- **Teilfrage 1, negativ (Beweis).** Aus Ü, Profil- und Kreuzungslemma allein folgt das Konzentrationslemma nicht, schon für `s = 2`. Es gibt zwei Gegenmuster:
  - (K) eine hyperbolische Quadrik in einer Hyperebenen-Nebenklasse, für jedes `q`, bei `Λ` = Kegelschnitt plus Punkt;
  - (Q) eine Tangentenquadrik, bei `Λ` = `(q+2)`-Bogen. Dieses Muster ist echt: FB1 (`q = 3`) ist genau so gebaut und kein Zwei-Stern.
- **Teilfrage 1, positiv (Beweis).** Satz Z: Sei `q` ungerade, `L = J`, und es gelte die Lagebedingung (G) (wenige komplanare Spalten, ein genügend großer Bogen in `Λ`). Hat jede Orientierung höchstens zwei schwere Nebenklassen, so gehen alle durch höchstens zwei Punkte, oder `Λ` ist ein `(q+2)`-Bogen (nur `q = 3`). Also `s′(2) = 2`. Der Starrheitssatz ist der Fall `ρ = 0`.
- **`q` gerade:** Skizze. **`s ≥ 3`:** Vermutung in genauer Form (Zerfall einer Überschussform).
- **Teilfrage 2 (Beweis).** `s = O(1)` folgt nicht aus den Bilanzen. Das `T`-Sterne-Profil erfüllt K4′-Identität, Ü für alle Schwellen, Profil, Kreuzung und Komplanar-Bedingung für jedes `T` mit `s = T ≈ δ²/(8q)`. Ob es ein `W` dazu gibt, ist offen.
- **Teilfrage 3.** Kein unbedingtes `α > ½`. Die Stellen, an denen es hängt, stehen in §3.

Alles ist von Hand hergeleitet, nichts gerechnet. Die FB1-Rechnung in §1.2 sollte die Gegenlese mit Code wiederholen.

## 0. Bezeichnungen

Wie in MU-OQ, mit Korrekturen der Gegenlese. Zusätzlich:
- `N_ij = U_ij^⊥ ⊂ V*` (zweidimensional). Eine Nebenklasse `F` von `U_ij` ist die Linearform `l_F` auf `N_ij` mit `l_F(φ) = φ(F)`.
- Spaltenhyperebene: ein von Spalten aufgespannter 3-Raum `H`, mit `φ_H ∈ V*`, `ker φ_H = H`. Für `U_ij ⊂ H` ist `φ_H ∈ N_ij`.
- Bogen: Punktmenge ohne vier komplanare Punkte.
- `E = F_q·t ⊕ V*`, `E_ij = F_q·t ⊕ N_ij`.

## 1. Teilfrage 1

### 1.1 Profil-Lemma als Übereinstimmung von Formen — Status: Beweis

Für jedes Paar sei `F_ij(t, φ) = Π_{F schwer} (t − l_F(φ))^{m_F − 1}`, eine Form vom Grad `δ` auf `E_ij`.

**Lemma P.** Für jede Spaltenhyperebene `H` und alle Paare `ij`, `kl` mit `U_ij, U_kl ⊂ H` gilt `F_ij(t, φ_H) = F_kl(t, φ_H) = Π_x (t − φ_H(x))^{ε_H(x)}`. Insbesondere stimmen die Mengen `{φ_H(F) : F schwer, F ∥ U_ij}` für alle Orientierungen in `H` überein.

**Beweis.** Das ist das Profil-Lemma: `ε_H(x) = Σ_{F ⊂ H+x} (m_F − 1)` für jede Orientierung in `H`. ∎

Ein Stern um `z` ist in dieser Sprache ein gemeinsamer Linearfaktor `t − φ(z)` aller `F_ij`.

### 1.2 Zwei Gegenmuster — Status: Beweis (Musterebene); FB1 von Hand

**Muster (K): Quadrik in einer Hyperebene.**
- **Lage.** `H_0` ein 3-Raum, `𝒞 ⊂ P(H_0)` ein Kegelschnitt, `Λ = 𝒞 ∪ {λ_o}` mit `λ_o ∉ H_0`. Das sind `q + 2` Punkte, keine drei kollinear, Rang 4.
- **Quadrik.** `𝒮 ⊂ x + H_0` sei eine hyperbolische Quadrik mit Fernkegelschnitt `𝒞` (existiert: `Q_𝒞(y) = κ` mit passendem `κ`). Jeder Punkt `λ_i ∈ 𝒞` ist Fernpunkt genau einer Geraden jeder Schar: `ℓ_i^+`, `ℓ_i^−`, parallel und verschieden. Für `i ≠ j` schneiden sich `ℓ_i^+` und `ℓ_j^−` affin.
- **Schwere Nebenklassen**, je Gewicht `δ/2`:
  - für `i, j ∈ 𝒞`: die Tangentialebenen `⟨ℓ_i^+, ℓ_j^−⟩` und `⟨ℓ_i^−, ℓ_j^+⟩`;
  - für `(o, i)`: `ℓ_i^± + L_o`.
- **Profil.**
  - `H_0`: alle schweren Ebenen der Orientierungen in `H_0` liegen in der einen Nebenklasse `x + H_0`. Das Profil ist `δ` auf einer Faser.
  - `H = ⟨o, i, j⟩`: `⟨ℓ_i^+, ℓ_j^−⟩ + L_o` enthält `ℓ_i^+ + L_o` und `ℓ_j^− + L_o`. Die andere `H`-Nebenklasse enthält die drei übrigen Ebenen. Beide Fasern tragen `δ/2` in allen drei Orientierungen.
  - Weitere Spaltenhyperebenen gibt es nicht. Das Kreuzungslemma folgt aus dem Profil.
- **Ü.** Mit zwei Haufen der Größe `δ/2 + 1` lautet die notwendige Ungleichung `A ≤ J·δ(δ+2)/2`. Sie ist ab `δ ≈ 2√q` erfüllt.
- **Keine Konzentration.** Die `q(q+1)` Tangentialebenen sind verschieden. Ein Punkt `y` liegt in `T_p` nur für `p ∈ T_y ∩ 𝒮`, das sind höchstens `2q + 1` Punkte. Man braucht also mindestens `q/2` Punkte. Kein `s′(2)` reicht.
- **Einordnung.** Für `q` ungerade überdecken die Sekanten von `𝒞` die Ebene `P(H_0)`. Nach dem Hyperebenen-Lemma (K4L 1.3) gilt für dieses `Λ` ohnehin `δ₄ ≥ q`. Das Muster bedroht `δ = o(q)` nicht. Es zeigt aber: Ein Beweis muss die Spaltenlage benutzen.

**Muster (Q): Tangentenquadrik, verwirklicht durch FB1.**
- **Koordinaten.** Die Spalten von FB1 sind `1000, 1200, 0010, 0001, 1111` über `F_3`. In der Basis `b_1 = 2·1000`, `b_2 = 2·1200`, `b_3 = 0010`, `b_4 = 0001` ist die fünfte Spalte `b_1+b_2+b_3+b_4`. Ein Vektor `(x_1,…,x_4)` hat die neuen Koordinaten `(2(x_1+x_2), x_2, x_3, x_4)`.
- **`K` in diesen Koordinaten.** Ein Vektor liegt in `K` genau dann, wenn er Gewicht höchstens 2 hat (`U_ab`, `a, b ≤ 4`) oder drei gleiche Koordinaten (`U_a5`, `a` die Ausnahmestelle).
- **Punkte von `W`:** `p0 = 0000`, `p1 = 1010`, `p2 = 2110`, `p3 = 0220`, `p4 = 2201`, `p5 = 0111`, `p6 = 1021`, `p7 = 1102`, `p8 = 1212`, `p9 = 2022`, `p10 = 0122`.
- **Kollisionen** (Paare mit Differenz in `K`, Orientierung in Klammern):

| | | | | |
|---|---|---|---|---|
| p0p1 (13) | p0p3 (23) | p0p5 (15) | p0p9 (25) | p1p2 (12) |
| p1p6 (34) | p1p8 (24) | p2p3 (45) | p2p5 (14) | p2p7 (25) |
| p3p6 (35) | p3p10 (24) | p5p8 (35) | p5p10 (34) | p6p7 (15) |
| p6p9 (14) | p7p8 (23) | p7p10 (13) | p8p9 (45) | p9p10 (12) |

- **Ablesen.**
  - 20 Kanten, jede Orientierung genau zweimal. Das passt zu `{1: 70, 2: 20}`, `E₁ = 0`, `s = 2`, `δ = 2`.
  - `p4` ist isoliert, also `R = {p4}`. Jeder andere Punkt liegt in genau vier schweren Ebenen.
  - `W` ist punktsymmetrisch um `p4`: `p0↔p7`, `p1↔p10`, `p2↔p9`, `p3↔p8`, `p5↔p6`. Die beiden schweren Ebenen jeder Orientierung sind `p4 ± d_ij + U_ij`.
- **Die Form `ρ`.** Mit `d_ij` aus der Tabelle ist `ρ := d_ij²` auf `N_ij` die Einschränkung der einen quadratischen Form `ρ = Σ_c ξ_c² + Σ_{c<d} ξ_c ξ_d` auf `V*`.
  - Geprüft an den sechs Rahmenpaaren und an `N_15`.
  - Gram-Matrix `2J − I` (hier `J` die Einsmatrix), Determinante `−7 ≡ 2 (mod 3)`, also Rang 4.
- **Kein Zwei-Stern.** Bei zwei Sternen `p4 ± z` wäre `ρ = z²` vom Rang 1. Die 20 schweren Ebenen von FB1 gehen also nicht durch zwei Punkte.
- **Geometrie.** Alle zehn Sekanten des Rahmens `Λ` sind Tangenten der zu `ρ` dualen Quadrik. In jedem `V/L_i` bilden die acht schweren Geraden die beiden Scharen einer hyperbolischen Quadrik. Das ist das „windschiefe Viereck“ aus MU-OQ §2.5 in voller Form.

**Urteil.** Die Aussage „höchstens `s` schwere Nebenklassen je Orientierung ⇒ `s′(s)` Punkte“ folgt nicht aus Ü, Profil und Kreuzung: **widerlegt** als Folgerung aus diesen drei. Für echte `W` mit `q ≫ s` bleibt sie möglich. Satz Z beweist sie für `s ≤ 2` und zeigt, dass (K) und (Q) dort die einzigen Hindernisse sind.

### 1.3 Satz Z (höchstens zwei Haufen) — Status: Beweis; Bogenausschluss mit Segre bzw. gerechnet für `q ≤ 9`

**Voraussetzungen.**
- `q` ungerade, `δ ≥ 1`.
- **(G)** Keine drei Spalten kollinear (`L = J`). Jede Ebene enthält höchstens `r` Spaltenpunkte. `Λ` enthält einen Bogen `A` mit `|A| ≥ max(4, 2r − 2)`.
- **(E≤2)** Jede Orientierung hat höchstens zwei schwere Nebenklassen.

**Satz Z.** Dann gilt genau eines:
- **(a)** Es gibt `z_1, z_2 ∈ V` (eventuell gleich), sodass die schweren Nebenklassen von `U_ij` genau `z_1 + U_ij` und `z_2 + U_ij` sind. Zwei Punkte von `W` auf einer gemeinsamen `L_i`-Geraden liegen beide auf `z_1 + L_i` oder beide auf `z_2 + L_i`.
- **(b)** `q = 3`.
- **(c)** `Λ` ist ein `(q+2)`-Bogen.

Für `q ≥ 5` ungerade entfallen (b) und (c). Für (c): Segre 1955, wie in MU-OQ §0; für `q = 5, 7, 9` in der Gegenlese erschöpfend gerechnet. Dann gilt (a).

**Wann (G) gilt.**
- `Λ` = Normkurve (`q + 1` Punkte) plus ein Punkt auf keiner reellen Sehne: `r = 4`, `|A| = q + 1 ≥ 6` für `q ≥ 5`.
- Allgemein genügt `q + 5 − 2r > C(2r−3, 3)·(r−3)`. Dann lässt sich ein Bogen gierig bis zur Größe `2r − 2` verlängern, denn ein Bogen der Größe `a` sperrt höchstens `C(a,3)(r−3)` Punkte. Für `r = 4` reicht `q ≥ 16`.
- (K) verletzt (G), weil dort `r = q + 1` ist.

**Beweis.**

*Schritt 1 (lokale Daten).* Für jedes Paar seien `l¹_ij, l²_ij` die Linearformen der schweren Nebenklassen; bei nur einer schweren Nebenklasse `l¹ = l²`. Setze auf `N_ij`: `σ_ij = l¹ + l²` und `π_ij = l¹·l²`. Nach Lemma P stimmen für `U_ij, U_kl ⊂ H` die Trägermengen bei `φ_H` überein. Bei höchstens zwei Elementen stimmen dann auch die Multimengen `{l¹(φ_H), l²(φ_H)}` überein. Also

> `σ_ij(φ_H) = σ_kl(φ_H)` und `π_ij(φ_H) = π_kl(φ_H)`. (∗)

*Schritt 2 (Kleben am Rahmen).* Seien `1, 2, 3, 4 ∈ A` mit dualer Basis `x_1, …, x_4`. Für `{a,b} ∪ {c,d} = {1,2,3,4}` ist `N_ab = ⟨x_c, x_d⟩`.
- `x_c = φ_H` für die Seitenfläche `H` gegenüber `c`. Nach (∗) hängen `s_c := σ_ab(x_c)` und `p_c := π_ab(x_c)` nicht vom Paar `ab ∌ c` ab.
- `p_cd` sei der gemischte Koeffizient von `π_ab` auf `⟨x_c, x_d⟩`.
- Setze `σ = Σ s_c ξ_c` und `π = Σ p_c ξ_c² + Σ_{c<d} p_cd ξ_c ξ_d`. Dann `σ|N_ab = σ_ab` und `π|N_ab = π_ab` für die sechs Rahmenpaare.

*Schritt 3 (Ausbreitung).* Ein Paar heißt gut, wenn `σ|N_ij = σ_ij` und `π|N_ij = π_ij`. Eine Spaltenhyperebene heißt gut, wenn sie ein gutes Paar enthält.
- Nach (∗) gilt für jedes Paar `ij` in einer guten `H`: `σ_ij(φ_H) = σ(φ_H)`, `π_ij(φ_H) = π(φ_H)`.
- Liegt `U_ij` in drei verschiedenen guten Spaltenhyperebenen, so ist `ij` gut. Eine binäre quadratische Form mit drei projektiven Nullstellen ist null; für die lineare reichen zwei.
- **Im Bogen.** Sei `K ⊂ A` eine Menge paarweise guter Spalten mit `|K| ≥ 4`, `m ∈ A ∖ K`, `a ∈ K`. Die Hyperebenen `⟨a, m, b⟩` (`b ∈ K ∖ a`) sind gut und paarweise verschieden, mindestens drei. Also ist `(a, m)` gut. Induktiv sind alle Paare in `A` gut.
- **Außerhalb.** Sei `K ⊇ A` paarweise gut, `m ∉ K`, `a ∈ K`. Jede Ebene durch `λ_a λ_m` enthält höchstens `r − 2` weitere Spalten. Unter den guten Hyperebenen `⟨a, m, b⟩` sind also mindestens `(|K|−1)/(r−2) ≥ (2r−3)/(r−2) > 2` verschiedene. Also ist `(a, m)` gut. Induktiv sind alle Paare gut.

*Schritt 4 (Diskriminante).* `q` ist ungerade. Setze `ρ = σ²/4 − π`, eine quadratische Form auf `V*`, und `σ(φ) = φ(c)` mit `c ∈ V`. Für jedes Paar gilt

> `ρ|N_ij = d_ij²` mit `d_ij = (l¹ − l²)/2`. Die schweren Nebenklassen sind `c/2 ± d_ij`.

*Schritt 5 (Rang von `ρ`).* Sei `R` das Radikal von `ρ`.

- **Rang 0.** Alle `d_ij = 0`: ein Stern um `c/2`. Das ist der Starrheitssatz unter (G).
- **Rang 1.** `ρ = α·z²` mit `z ∈ V ∖ 0`. Wegen `∩ U_ij = 0` gibt es ein Paar mit `z ∉ U_ij`. Dort ist `αz² = d² ≠ 0`, also `α` ein Quadrat, ohne Einschränkung `ρ = z²`. Dann `d_ij = ±z|N_ij` für alle Paare. Das ist (a) mit `z_{1,2} = c/2 ± z`.
- **Rang 2.** `dim R = 2`. Ist `N_ij ∩ R = 0`, so ist `ρ|N_ij` nicht ausgeartet vom Rang 2, also kein `d²`. Jedes `N_ij` trifft daher `R`. Das heißt: Jede Sekante trifft die Gerade `g = P(R^⊥)`. Für `λ_i ∉ g` liegen dann alle Spalten in der Ebene `⟨λ_i, g⟩`. Widerspruch zum Rang 4.
- **Rang 3.** `R = ⟨φ_0⟩`, `H_0 = ker φ_0`, `ρ̄` die nicht ausgeartete ternäre Form auf `V*/R`.
  - Für `U_ij ⊄ H_0` bildet `N_ij` injektiv auf `N̄_ij` ab, und `ρ̄|N̄_ij = d²` hat Rang genau 1. `P(N̄_ij)` ist also Tangente des Kegelschnitts `ρ̄ = 0`.
  - `q` ungerade: Keine drei Tangenten gehen durch einen Punkt. Dual: Unter den Punkten `π_ij = P(U_ij ∩ H_0)` sind keine drei verschiedenen kollinear.
  - Drei Spalten außerhalb `H_0` sind nicht kollinear. Ihre drei Sekanten treffen `P(H_0)` in drei verschiedenen Punkten einer Geraden. Widerspruch.
  - Also liegen höchstens zwei Spalten außerhalb `H_0` und mindestens `q` in `P(H_0)`. Dann `r ≥ q` und nach (G) `|A| ≥ 2q − 2`, was für `q ≥ 5` größer als `q + 2` ist. Bleibt `q = 3`: Fall (b).
- **Rang 4.** Fixiere `i` und `α_i = λ_i^⊥ ⊂ V*`. `α_i` enthält die `q + 1` verschiedenen `N_ij`. `ρ|α_i` hat Rang 2 oder 3.
  - Rang 2 mit Radikal `⟨ψ_0⟩`: Jedes `N_ij` enthält `ψ_0`, sonst wäre `ρ|N_ij` nicht ausgeartet. Dann verschwindet `ψ_0` auf allen Spalten. Widerspruch.
  - Rang 3: Die `N_ij` sind Tangenten eines Kegelschnitts in `P(α_i)`. Keine drei gehen durch einen Punkt. Also gibt es kein `φ ≠ 0`, das auf `λ_i, λ_j, λ_k, λ_l` verschwindet: keine komplanare Vierergruppe durch `λ_i`.
  - Das gilt für jedes `i`: Fall (c).

*Zusatz in (a).* Zwei Punkte auf einer `L_i`-Geraden liegen für jedes `j` in `z_1 + U_ij` oder `z_2 + U_ij`. Unter `q + 1 ≥ 3` Werten von `j` tritt ein Zentrum zweimal auf. Der Schnitt ist `z_a + L_i`. ∎

**Kontrolle an FB1.** `q = 3`, `Λ` ein Rahmen, `r = 3`, (G) und (E≤2) gelten. Der Satz lässt (a), (b), (c) zu; FB1 hat Rang 4, also (c). Der Beweis sagt voraus, dass `σ` global linear ist. Das ist die Punktsymmetrie um `p4`, in §1.2 unabhängig abgelesen.

**Was Satz Z leistet.** `s′(2) = 2` für ungerade `q ≥ 5` unter (G). Das „windschiefe Viereck“ ist kein diffuses Hindernis. Es ist genau eine Quadrik, und die verlangt entweder `q` Spalten in einer Ebene (dort `δ₄ ≥ q`) oder einen `(q+2)`-Bogen.

### 1.4 `q` gerade — Status: Skizze (Schritte 1–3 und die erste Folge sind Beweis)

- Schritte 1–3 sind charakteristikfrei. Unter (G) gibt es `σ` linear und `π` quadratisch auf `V*` mit `Q := t² + σt + π`, und `Q|E_ij = (t + l¹)(t + l²)`.
- **Folge (Beweis).** In Charakteristik 2 ist `l¹ − l² = σ|N_ij`. Alle Orientierungen haben also denselben Differenzvektor: `F¹_ij − F²_ij = c + U_ij`.
- Die Diskriminante ist `σ²` und trägt keine weitere Information. Man klassifiziert die Quadrik `Q = 0` in `P(E) = PG(4,q)`. Der Punkt `e_0 = (1, 0)` liegt nicht auf ihr, und jede Ebene `P(E_ij)` durch `e_0` schneidet sie in zwei Geraden.
  - `Q` reduzibel über `F_q`: zwei Sterne.
  - Rang 3 (Kegel mit Scheitelgerade): Alle Sekanten träfen eine feste Gerade. Unmöglich.
  - Rang 4 (Kegel über `Q⁺(3,q)`): Die Tangentialebenen durch das Bild von `e_0` haben keine drei eine gemeinsame Gerade durch diesen Punkt. Wie im Rang-3-Fall oben folgen mindestens `q` Spalten in einer Ebene.
  - Rang 5 (`Q(4,q)` mit Nukleus `n`): Die Berührpunkte liegen auf dem Kegel `e_0^⊥ ∩ Q`. Entweder treffen alle Sekanten eine Gerade, oder `Λ` projiziert von jeder Spalte auf einen Bogen. Dann wäre `Λ` ein `(q+2)`-Bogen, den es für `q ≥ 4` nicht gibt.
- Den Rang-5-Fall habe ich durchgerechnet, aber nicht ausgeschrieben. Erwartetes Ergebnis: Satz Z gilt für gerades `q ≥ 8` unter (G) unverändert.

### 1.5 Allgemeines `s` — Status: Vermutung, mit genauer Formulierung

- **Vermutung Z_s.** Unter einer Lagebedingung (G_s) und `q ≫ s` gibt es eine Form `F` vom Grad `δ` auf `E`, normiert in `t`, mit `F|E_ij = F_ij` für alle Paare.
- **Folge, falls Z_s gilt.**
  - Linearfaktoren `t − φ(z)` von `F` über `F_q` sind Sterne. Ihre Zahl ist höchstens `s`, sobald `J > C(s,2)(q+2)/2`.
  - Ein irreduzibler Faktor vom Grad `d ≥ 2` ist eine Hyperfläche in `PG(4,q)`, die von allen `J` Ebenen `P(E_ij)` in `d` Geraden geschnitten wird. Für `d = 2` sind das genau (K) und (Q).
  - Das Konzentrationslemma ist dann gleichwertig damit, dass es solche Hyperflächen für `d ≥ 3` nur bei `Ω(q)` komplanaren Spalten oder Bögen gibt.
- **Wo es hängt.**
  - Kleben ab Grad 3: Die Rahmenpaare sehen nur Monome mit höchstens zwei der Variablen `x_c`. Die Verträglichkeit der übrigen Koeffizienten ist eine echte Bedingung, die ich nicht bewiesen habe. Abzählen spricht dafür: etwa `q³δ/2` Bedingungen bei `q³δ/6` Hyperebenendaten.
  - Klassifikation der Hyperflächen vom Grad `d ≥ 3` mit vollständig zerfallenden Ebenenschnitten.
  - Für kleine Charakteristik (`p ≤ δ`) braucht man die Formen selbst, nicht ihre Potenzsummen.

## 2. Teilfrage 2: viele kleine Haufen

### 2.1 Das `T`-Sterne-Profil genügt allen Bilanzen — Status: Beweis (als Profil; Existenz offen)

**Profil.** `T` Zentren `z_1, …, z_T ∈ W`. Auf jeder Achse `z_a + L_i` liegen neben dem Zentrum `t` weitere Punkte von `W`. Alle übrigen Punkte bilden `R`. Schwer sind genau die `z_a + U_ij`. Es gilt `L = J`.

**Kennzahlen.**
- `m_F = 2t + 1` in jeder schweren Nebenklasse, `s = T`, `δ = 2tT`.
- `e_i = tT`, also `E₁ = (q+2)tT`.
- `a_F = b_F = t + 1`, also `a_F b_F − m_F = t²`.
- `|R| = q² − T(qt + 1)`.

**K4′-Identität.** `Σ(ab − m) = JTt²` und `A − qE₁ = q²(q−1) + (q²−2)tT`. Also

> `B′ = T·[J·t² − (q²−2)·t] − q²(q−1)`.

Für `T = 1` ist das die Bilanz des reinen Achsensterns aus MU-OQ §2.3.

**Zulässigkeitsbereich.** `B′ ≥ 0` und `|R| ≥ 0` heißen

> `q²(q−1) / [t(Jt − q² + 2)] ≤ T ≤ q² / (qt + 1)`.

- Für `t ≥ 4` ist das Intervall nicht leer: `(q−1)(4q+1) ≤ 4(q² + 6q + 6)`.
- Für `t = 3` nur bis `q = 11`.
- Asymptotisch `T ≈ 2q/(t(t−2))` und `δ ≈ 4q/(t−2)`.

**Übrige Bilanzen.**
- **Ü, alle Schwellen.** Linke Seite: `A + E₁ + B′ = JTt² + (q+1)E₁ = JTt(t+2)`. Rechte Seite: mindestens `(2t+1)·J·2tT`. Erfüllt.
- **Profil und Kreuzung.** Jede `H`-Nebenklasse `z_a + H` trägt Überschuss `2t` in jeder Orientierung von `H`. Die Sterne koppeln nicht.
- **Komplanar.** `(r−2)·t ≤ q − 1 −` (Zahl weiterer Zentren auf der Bildgeraden). Erfüllbar für `t = o(q/r)`.
- **Ü3, Ü4.** Der größte Haufen ist `2t ≈ 8q/δ ≥ (2−o(1))q/δ`.

**Folgerung.** Für `δ = o(q)` ist `t → ∞` und `s = T ≈ δ²/(8q)`.
- `δ ≈ 2√(2q)`: `T = 1`, der Stern aus MU-OQ.
- `δ = q^{3/4}`: `T ≈ √q/8` Haufen der Größe um `8q^{1/4}`.
- Allgemein `δ ≈ 2√(2qT)`. Jedes `T = o(q)` ist mit `δ = o(q)` verträglich.

Also: **`s = O(1)` bei `δ = o(q)` folgt nicht** aus K4′, Ü, Profil, Kreuzung und Komplanar-Lemma. Ü begrenzt `s` nur nach unten (`s ≥ δ/(m* − 1)`). Das Profil-Lemma ist je Stern translationsinvariant und sieht die Zahl der Sterne nicht.

### 2.2 Was daraus wird

- Die offene Frage verschiebt sich auf Lücke B in der Form für `T` Sterne: Gibt es `R` mit `q² − T(qt+1)` Punkten, dessen Differenzen `K` meiden und das alle `z_a + αλ_i + K` meidet?
- Bemerkenswert ist der Rand `t = 4`: Dort ist `T ∈ [(q−7)/4, q/4)`, `|R| = O(q)` und `δ ≈ 2q`. `W` bestünde fast nur aus Sternen. Das ist eine konkrete, kleine Suchklasse für `δ₄ ≤ Cq`. (**Vermutung**, kein Bau.)
- Satz Z und das `T`-Sterne-Profil passen zusammen: Für `s ≤ 2` sind Sterne die einzige Struktur. Die Bilanzen erlauben sie für jedes `T`.

## 3. Teilfrage 3

**Erreicht.**
- **Beweis.** Klasse (G) mit `q ≥ 5` ungerade, etwa Normkurve plus Punkt: Jedes zulässige `W` mit höchstens zwei schweren Nebenklassen je Orientierung besteht aus einem oder zwei Sternen und einer Restmenge. Kollisionen auf `L_i`-Geraden liegen auf den Achsen.
- **Beweis.** Die beiden Quadrikmuster sind für `s = 2` die einzigen Abweichungen. (K) hat für ungerades `q` ohnehin `δ₄ ≥ q`. (Q) braucht einen `(q+2)`-Bogen.
- **Beweis.** Die Bilanzen allein lassen jede Haufenzahl `s ≈ δ²/(8q)` zu.

**Nicht erreicht.** Ein unbedingtes `μ(q) ≥ c·q^α` mit `α > ½`, auch nicht in der Klasse (G).

**Die genauen Stellen.**
1. **Kleben ab Grad 3** (§1.5). Ohne globale Form `F` gibt es für `s ≥ 3` keinen Zugriff.
2. **Hyperflächen vom Grad `d ≥ 3`**, deren Schnitte mit allen `P(E_ij)` in Geraden zerfallen.
3. **Lücke B für `T` Sterne.** Selbst mit vollem Konzentrationslemma bliebe `δ ≈ 2√(2qT)` mit den Bilanzen verträglich. Die Ordnung von `μ(q)` entscheidet sich an der Restmenge, nicht an der Konzentration.
4. **`q` gerade**, Rang 5 (§1.4): ausschreiben.

**Verträglichkeit mit den Prüfwerten.**
- `q = 3`, FB1: `s = 2`, Satz Z greift und liefert Fall (c). In §1.2 bestätigt.
- `q = 5`, W34: im Mittel `143/21 ≈ 6,8` schwere Nebenklassen je Orientierung.
- `q = 7`: `647/36 ≈ 18`.
- `q = 9`: 8, mit `m = 4`, also nicht vom Typ `2t + 1`.
- In den drei letzten Fällen ist (E≤2) verletzt. Satz Z sagt nichts, kein Konflikt. Das `T`-Sterne-Profil ist ein Zahlenprofil und behauptet nichts über diese Zeugen.

## Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, Auftragsform | folgt nicht aus Ü + Profil + Kreuzung; Gegenmuster (K) für alle `q`, braucht mindestens `q/2` Punkte | widerlegt (als Folgerung); Beweis auf Musterebene | – |
| 1, echter Zeuge | FB1: 20 schwere Ebenen, 4-regulärer Kollisionsgraph auf 10 Punkten, `R = {p4}`, punktsymmetrisch, `ρ` vom Rang 4, kein Zwei-Stern | Beweis von Hand | Nachrechnen mit Code |
| 1, Profil als Formen | `F_ij(t, φ_H)` hängt nur von `H` ab | Beweis | – |
| 1, Satz Z | `q` ungerade, (G), höchstens zwei Haufen ⇒ höchstens zwei Sterne, oder `q = 3`, oder `(q+2)`-Bogen; `s′(2) = 2` für `q ≥ 5` | Beweis (Bogenausschluss: Segre; `q ≤ 9` gerechnet) | Gegenlese; (G) abschwächen |
| 1, `q` gerade | gemeinsamer Differenzvektor `c` (Beweis); Klassifikation in `PG(4,q)` | Skizze | Rang-5-Fall ausschreiben |
| 1, `s ≥ 3` | gleichwertig zum Zerfall einer globalen Überschussform | Vermutung | Kleben ab Grad 3; Hyperflächen-Klassifikation |
| 2, `s = O(1)`? | nein aus den Bilanzen: `T`-Sterne-Profil mit `B′ = T[Jt² − (q²−2)t] − q²(q−1)`, `s = T ≈ δ²/(8q)` | Beweis (Profil) | Existenz: Lücke B für `T` Sterne |
| 2, Rand `t = 4` | `T ≈ q/4`, `δ ≈ 2q`, `|R| = O(q)` als Suchklasse | Vermutung | Bau oder Ausschluss |
| 3 | kein unbedingtes `α > ½`; Stellen 1–4 benannt | – | siehe §3 |
