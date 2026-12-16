# Einkarte – Nr. 247: Parallelvervielfachung, Schnittstruktur, Sternwelt

**Außerhalb der Stufen, ungeprüft, kein Status.**

16.12.2026 · R3/R4 · Lauf-ID `TQ-EINKARTE` · Claude (Claude Code) · Zielzelle `CA(q^q + d; q, q+2, q)` · Basis `901df38` (Merge #482). Handbeweise und eine Rechenkontrolle der Zählkerne. Keine CA-Suche, kein Suchbudget.

Belegart: **C** = vollständiger Beweisvorschlag zur Gegenlese, **Skizze** = offener Schritt, **Messung** = Rechenkontrolle.

## 0. Ergebnis

**Nr. 247 ist nicht entschieden.** Keine der drei Bedingungen (`μ₄(V) = 1 + o(1)`, Q, Q-gap) ist bewiesen, und es gibt keine Einkarten-Konstruktion. Geliefert werden eine neue erzwungene Struktur, eine neue hinreichende Bedingung und eine genauere Lage der offenen Stelle.

1. **Satz E1, Parallelvervielfachung (C).** Unter den Voraussetzungen von Nr. 242 hat eine V-Fläche `F ∥ ij` in einem zufälligen Viererwürfel `F + L_k + L_l` im Mittel mindestens `(p₀³ − o(1))·L` weitere V-Flächen **derselben** Orientierung `ij`, in anderer Zeile und anderer Spalte der `(k,l)`-Ebene. Dabei ist `p₀ = w/(1−w)` und `L = ⌊√(q/(h+1))⌋ → ∞`. Nr. 242 und Nr. 245 erzwingen Partner anderer Orientierung (`il`). E1 erzwingt Partner gleicher Orientierung. Das ist die Blockstatistik von Nr. 232, dort mit Kappe `O_ε(q)`.
2. **Bedingung Q∥ (C, bedingt).** Ist die mittlere Zahl paralleler V-Partner je Viererwürfel `o(L)`, oder liegt sie unter `(p₀³ − δ)L` mit `p₀` zu `w₀ = 2/C`, so gibt es das Fenster nicht. Q∥ ist eine vierte hinreichende Bedingung. Sie betrifft nur eine Orientierung und braucht `T_Q` nicht.
3. **Lokale Fassung (C).** An jedem Punkt `y` bilden die kleinen Flächen durch `y` einen Graphen `Λ_y` auf den `q+2` Richtungen. Die gewählten Tripel sind Kirschen mit Mittelpunkt (Außenrichtung), höchstens eine je Dreierwürfel. Es gilt `2|𝒯_y| ≤ q·|E(Λ_y)|` mit Gleichheit genau für vollständig bipartite `Λ_y` auf allen Richtungen (Lemma G2). Die Konstante 6 aus Nr. 237 ist diese Ungleichung. Mindestens ein Anteil `p₀/2` aller Tripel sitzt an Mittelpunkten vom Grad `≥ p₀q/2` (Korollar G3).
4. **Idealwelten (Skizze).** Im Grenzfall `C = 6` ist jeder Nabenpunkt ein Schnitt `(A_y, B_y)` der Richtungen. Zwei Enden sind geprüft:
   - Schnitt `{i,j} | Rest` (alle Zeilen in allen Richtungen schwer): scheitert am Abschluss. Die Lagen der V-Flächen `∥ ij` bilden dann einen vollen MDS-Code, `d ≈ q^q` (Lemma E3, C für das Lemma).
   - Stern `{k} | Rest` (Sternwelt, schwere Zeilen dünn): übersteht alle Prüfungen, die ich gefunden habe. Sie verletzt alle vier hinreichenden Bedingungen zugleich.
5. **Genaue Scheiterstelle.** Jedes Paar paralleler V-Flächen aus E1 hat zwei gemeinsame Nachbarschichten (Eckschichten). Meine Widerlegung der Sternwelt braucht dort einen Nabenpunkt mit zwei Mittelpunkten. Die Eckschicht kann aber von einem **leichten** Punkt bedient werden, dessen Querflächen Einzelpunkte sind. Das kostet nichts. Es fehlt eine Schranke für die Zahl der V-Nachbarn einer Schicht ohne Nabenpunkt.
6. **Folge für den Weg.** Jeder Beweis einer der Bedingungen muss die Sternwelt ausschließen. Die schärfere Zielaussage steht in §5.

**Einordnung.** Kein Beweis von Lemma Z, kein Gegenmodell. E1 und G3 sind neue notwendige Eigenschaften von Fensterarrays. Sie reichen nicht für einen Widerspruch: Zwischen dem erzwungenen `L ≤ √q` und der Kappe `O_ε(q)` aus Nr. 232 liegt ein Faktor von mindestens `√q`.

## 1. Abgleich und Richtungswechsel

Gelesen am Stand `901df38`: [Windschief](../R3_TQ_WINDSCHIEF_CHATGPT.md) (Nr. 244–247), [Orientierungen](../R3_TQ_ORIENTIERUNGEN_ASTRA.md) und [Gegenlese](../R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md) (Nr. 241–243, B1, K10–K13), [Dünn geteilt](R3_TQ_DUENN_GETEILT_FABLE.md) §§2–6, [Über (a)](../R3_TQ_UEBER_KLASSE_A_ASTRA.md) §§2–3 (Nr. 215), [Abnahme 2](../R3_TQ_ABNAHME_2_CLAUDE.md) Nachtrag 67–71, Register Nr. 215, 229, 232, 233, 236–242, Lemma R, K3′.

**Voraussetzungen (durchweg).** Wie Nr. 242: geradeneinfach, Fenster `d ≤ Cq^{q−2}`, `h = o(q)`, `T = o(q)`, `N₁ = o(qR)`. `V`, `w = |V|q/R ≥ 2/C − ε − o(1)`, `s`, `L` und die `N = (w + o(1))qR` gewählten Tripel `(F,k,y)` wie im Auswahllemma (Astra §2, Gegenlese §1.2). Benutzt werden daraus:
- (A1) In jedem benutzten Würfel `F + L_k` ist `F` die einzige H-Fläche. Je Schicht gibt es höchstens ein Tripel.
- (A2) Die Querflächen `ik`, `jk` durch `y` haben `L < m ≤ s`.
- (A3) `R_V = (w + o(1))R`, also `Σ_{L<m≤s} (m−1) ≤ (1 − w + o(1))R`.
- (A4) Jede V-Fläche hat höchstens `4/ε + A = o(q)` nicht freie Richtungen. Höchstens `N₂/(q−3h) = o(R)` Paare `(F,l)` mit freiem `l` haben eine zweite parallele H-Fläche im Würfel (Schritt (a) der Gegenlese).

**Was schon im Register steht.** Die Zählung `2N ≤ Q·Σ m_G` ist Astras (2) ohne Gewicht. Die Cauchy-Zählung über Gruppen `(G,y,i)` ist Astras (5). ChatGPT bilanziert in (W2) Zeugen gegen das Moment der kleinen Flächen. Typ I und Typ II stehen als Skizze in meinem §4 von Dünn geteilt. Ich beanspruche diese Teile nicht als neu.

**Richtungswechsel.** Der Auftrag nennt drei Bedingungen an Flächen **verschiedener** Orientierung im Viererwürfel. Ich habe stattdessen die Lagen der V-Flächen **einer** Orientierung untersucht.
- Grund 1: Für festes `ij` liegen die V-Flächen `∥ ij` als Punktmenge `𝒱_ij` im Hamming-Raum `[q]^q` der übrigen Koordinaten. Ein Würfel `F + L_k` ist eine Gerade, ein Viererwürfel `F + L_k + L_l` eine Ebene dieses Raums. „Eine Karte“ heißt dort: Dieselbe Schicht ist Nachbar von V-Flächen in mehreren Richtungen.
- Grund 2: In dieser Sprache ist sichtbar, was die Relaxationen Nr. 233 und Nr. 239 nicht leisten müssen. Zwei Punkte derselben kleinen `kl`-Fläche bedienen V-Flächen, deren Lagen sich in genau zwei Koordinaten unterscheiden. Das koppelt verschiedene Außenrichtungen in einer Karte.

## 2. Lokale Fassung: Graph, Mittelpunkte, Rollen (C)

**Definition.** Für `y ∈ S` sei `Λ_y` der Graph auf den `q+2` Richtungen mit Kante `{a,b}`, wenn die `ab`-Fläche durch `y` eine Größe in `(L, s]` hat. Ein gewähltes Tripel `(F,k,y)` mit `F ∥ ij` heißt Tripel mit **Mittelpunkt** `k` und Paar `{i,j}`. Nach (A2) sind `{i,k}`, `{j,k}` Kanten. `𝒯_y` ist die Menge der Tripel an `y`. `D_k(y)` ist die Nachbarschaft von `k` in `Λ_y`.

**Lemma G1 (C).** Je Dreierwürfel durch `y` gibt es höchstens ein Tripel in `𝒯_y`. Jedes Tripel benutzt zwei Inzidenzen (Kante, dritte Richtung). Verschiedene Tripel benutzen verschiedene Inzidenzen. Also

`2N = q·Σ_y |E(Λ_y)| − U`,  `Σ_y |E(Λ_y)| = Σ_{L<m≤s} m_G`,  `U ≤ (1 − 3w + o(1))·qR`.

`U` zählt die unbenutzten Inzidenzen.

*Beweis.* Der Würfel `y + L_i + L_j + L_k` legt nach (A1) seine einzige H-Fläche und damit Mittelpunkt und Paar fest. Eine Inzidenz (Kante, dritte Richtung) legt den Würfel fest. Jede Kante hat `q` dritte Richtungen. Mit (A3) ist `Σ m_G ≤ (1 + 1/L)(1 − w + o(1))R`, und `2N = (2w + o(1))qR`. ∎

Aus `U ≥ 0` folgt `w ≤ 1/3 + o(1)`, also die 6 aus Nr. 237. Im Fenster ist der benutzte Anteil mindestens `θ = 2w/(1−w)`. Bei `w = 2/C` ist `θ = 4/(C−2)`.

**Lemma G2 (Schnittstruktur bei Gleichheit, C).** Sei `Λ` ein Graph auf `n` Ecken und `𝒯` eine Menge von Kirschen mit Mittelpunkt, höchstens eine je 3-Menge. Dann gilt `2|𝒯| ≤ (n−2)|E(Λ)|`. Bei `E ≠ ∅` gilt Gleichheit genau dann, wenn `Λ` vollständig bipartit auf **allen** `n` Ecken ist und `𝒯` alle Kirschen enthält.

*Beweis.* Die Ungleichung wie in G1. Bei Gleichheit liegt jede Inzidenz (Kante `e`, Ecke `v`) in einer Kirsche auf `e ∪ {v}`, die `e` enthält. Enthielte eine 3-Menge drei Kanten, so wäre die Kante gegenüber dem Mittelpunkt unbenutzt. Jede 3-Menge mit einer Kante enthält also genau zwei. Für eine Kante `{a,c}` ist damit jede weitere Ecke zu genau einer von `a`, `c` benachbart. `N(c)` und `N(a)` zerlegen die Eckenmenge. Innerhalb von `N(c)` gibt es keine Kante (sonst Dreieck mit `c`), ebenso in `N(a)`. Für `v ∈ N(c)`, `u ∈ N(a)` enthält `{v,u,c}` die Kante `cv` und nicht `cu`, also `vu`. Die Umkehrung ist eine Zählung. ∎

Ein Stern `K_{1,q+1}` und `K_{2,q}` sind die Enden. Eine Stabilitätsfassung („fast Gleichheit ⇒ fast Schnitt“) habe ich nicht bewiesen.

**Korollar G3 (Mittelpunkte mit linearem Grad, C).** Mit `p₀ = w/(1−w)` gilt

`M₁ := Σ_{Tripel (F,k,y)} (|D_k(y)| − 2) ≥ (w²/(1−w) − o(1))·q²R = (p₀ − o(1))·q·N.`

Mindestens ein Anteil `p₀/2 − o(1)` aller Tripel hat `|D_k(y)| ≥ p₀q/2`.

*Beweis.* Sei `e(y,k)` die Zahl der Tripel an `y` mit Mittelpunkt `k`. Verschiedene Tripel haben verschiedene Paare in `D_k(y)`, also `e ≤ C(|D_k(y)|, 2)` und `|D_k(y)| ≥ √(2e)`. Ferner `Σ_{y,k} |D_k(y)| = 2Σ_y|E(Λ_y)| ≤ (2(1−w) + o(1))R`. Hölder gibt `(Σe)² ≤ (Σ e^{3/2})(Σ e^{1/2})` und `Σ e^{1/2} ≤ Σ|D_k|/√2`. Also `Σ e·|D_k| ≥ √2·Σ e^{3/2} ≥ 2N²/Σ|D_k| ≥ (w²/(1−w) − o(1))q²R`. Der Abzug `2N` ist `O(qR)`. Der zweite Satz folgt aus `|D_k(y)| ≤ q+1`. ∎

**Rollen (C).** Sei `G ∥ ik` eine Fläche außerhalb `H` und `j` eine dritte Richtung, so dass `G + L_j` genau eine H-Fläche `F` enthält. Dann ist `G` Schicht (`F ∥ G`) oder Querfläche mit Mittelpunkt `k` (`F ∥ ij`) oder mit Mittelpunkt `i` (`F ∥ kj`). Alle Punkte von `G` haben in diesem Würfel dieselbe Rolle. Eine kleine Fläche in Schichtrolle verliert diese dritte Richtung.

## 3. Parallelvervielfachung (C)

**Lage.** Für `F ∥ ij` sei `z_F ∈ [q]^q` der Vektor der festen Koordinaten. `l` heißt **gut** für `F`, wenn `l` frei ist und `F` die einzige H-Fläche in `F + L_l` ist.

**Satz E1 (C).** Unter den Voraussetzungen von §1 sei `𝒟₂` die Menge der `(F, F′, k, l)` mit `F ≠ F′ ∈ V` parallel und `z_{F′} − z_F = δe_l + γe_k`, `δ ≠ 0`, `γ ≠ 0`. Dann

`|𝒟₂| ≥ (w⁴/(1−w)³ − o(1))·L·qR.`

Für `F ∈ V` und ein geordnetes Paar `(k,l)` von Außenrichtungen sei `b₂(F;k,l)` die Zahl der V-Flächen `F′ ∥ F` in `F + L_k + L_l` mit anderem `k`-Wert und anderem `l`-Wert. Im gleichverteilten Mittel über `(F,k,l)` gilt

`𝔼 b₂ ≥ (p₀³ − o(1))·L,  p₀ = w/(1−w),  L = ⌊√(q/(h+1))⌋.`

*Beweis.*
1. *Indexmenge.* Ein Index ist `(G, k, {i,j})` mit einer kleinen Fläche `G ∥ kl` (`L < m_G ≤ s`), einer ihrer Richtungen `k` und einem Paar `{i,j}` disjunkt zu `{k,l}`. Es gibt höchstens `q(q−1)·#G` Indizes, und `#G ≤ Σ_{L<m≤s}(m−1)/L ≤ (1 − w + o(1))R/L`.
2. *Besetzung.* `n(G,k,ij)` zählt die `y ∈ G` mit einem Tripel `(F_y, k, y)`, `F_y ∥ ij`, für das `l` gut ist. Ein Tripel `(F,k,y)` und ein gutes `l ∈ D_k(y)∖{i,j}` liegen in genau einem Index. Nach (A4) sind je `F` nur `o(q)` Richtungen nicht frei, und die Paare `(F,l)` mit zweiter paralleler H-Fläche sind `o(R)` Stück mit je höchstens `q(q−1)` Tripeln. Mit G3 also `Σ n ≥ M₁ − o(q²R) ≥ (w²/(1−w) − o(1))q²R`.
3. *Cauchy.* `𝒵 := Σ n(n−1) ≥ (Σn)²/#Indizes − Σn ≥ (w⁴/(1−w)³ − o(1))·L·q²R`. Der Abzug `Σ n ≤ wq²R` verschwindet gegen den Hauptterm, weil `L → ∞`.
4. *Geometrie.* Seien `y ≠ y′` in `G`, beide in `n(G,k,ij)` gezählt, mit `F = y + (κ − y_k)e_k + L_i + L_j` und `F′ = y′ + (κ′ − y′_k)e_k + L_i + L_j`. Wegen `y′ − y ∈ L_k + L_l` ist `z_{F′} − z_F = (y′_l − y_l)e_l + (κ′ − κ)e_k`. Es ist `y′_l ≠ y_l`, sonst lägen `y`, `y′` auf einer `k`-Geraden. Es ist `κ′ ≠ κ`, sonst wäre `F′ = F + δe_l` eine zweite H-Fläche in `F + L_l`, und `l` ist gut für `F`. Also `(F,F′,k,l) ∈ 𝒟₂`.
5. *Faser.* Zu `(F,F′,k,l)` ist `y` der gewählte Punkt einer der `q−1` Schichten von `(F,k)`. Dann liegt `G = y + L_k + L_l` fest, und `y′` ist der Punkt von `G` mit dem `l`-Wert von `F′`, höchstens einer. Also `|𝒟₂| ≥ 𝒵/(q−1)`.
6. *Mittel.* `Σ_{F,(k,l)} b₂ ≥ |𝒟₂|` und `|V|q(q−1) = wR(q−1)`. ∎

**Lesart in `[q]^q`.** `𝒱_ij` hat Dichte `(wC + o(1))/q³`. E1 sagt: Um einen Punkt von `𝒱_ij` liegen in einer zufälligen Koordinatenebene im Mittel `≥ p₀³L` weitere Punkte. Bei gleichmäßiger Verteilung wären es `O(1/q)`. Die V-Flächen einer Orientierung bilden Haufen.

**Korollar E2 (Eckschichten, C).** Für eine `ij`-Lage `P` sei `u(P)` die Zahl der V-Flächen `∥ ij` im Hamming-Abstand 1. Dann `Σ_P u(P) = |V|q(q−1)` und `Σ_P u(P)(u(P)−1) ≥ |𝒟₂|`. Eine zufällige Nachbarschicht einer V-Fläche (gleichverteilt über `(F,k,Schicht)`) hat im Mittel mindestens `(p₀³ − o(1))L` **weitere** V-Nachbarn.

*Beweis.* Zwei V-Flächen im Abstand genau 2 haben genau zwei gemeinsame Nachbarlagen, `z_F + δe_l` und `z_F + γe_k`. Jede zählt das geordnete Paar einmal in `u(u−1)`. ∎

Jede solche Schicht ist getroffen. Ihre Punkte sind Außenpunkte aller benachbarten V-Flächen zugleich, in verschiedenen Außenrichtungen.

**Bedingung Q∥ (C, bedingt).** Gilt auf einer Fensterfolge mit den Voraussetzungen von §1 für eine zulässige Auswahl `𝔼 b₂ = o(L)`, so folgt `w → 0`, im Widerspruch zu `w ≥ 2/C − ε − o(1)`. Es genügt `𝔼 b₂ ≤ (p₀(w₀)³ − δ)L` mit `w₀ = 2/C`, festem `δ > 0` und hinreichend kleinem festen `ε` (Quantoren wie K13).

**Vergleich.**

| | erzwungen im Fenster | Orientierung der Partner | bekannte Kappe |
|---|---|---|---|
| Nr. 242 / 245 | `b_γ > α*q/T_Q` auf Anteil `≥ p*/2` | `il` (eine Richtung gewechselt) | keine auf dieser Skala |
| E1 | `𝔼 b₂ ≥ p₀³L` | `ij` (parallel) | Nr. 232: `O_ε(q)` je typischem Block |
| Nr. 246 | `μ₄(V) ≥ 2(1−w)/(2−3w)` | gemischt | `μ₄ ≤ 6` |

- E1 trägt nichts zu `μ₄` bei, weil parallele Flächen die Orientierungszahl nicht erhöhen. `μ₄` sieht die Haufenbildung nicht.
- Die Schranke `L` stammt aus `#G ≤ R/L`. Ist die Nutzung einer kleinen Fläche nicht mit ihrer Größe korreliert, so steht dort die mittlere Größe, von der Ordnung `T_Q`. Dann gilt zusammen mit Nr. 245 `b₂·b_γ ≳ q` im selben Viererwürfel. Das ist eine Skizze. Bewiesen ist nur `L`.
- Nr. 232 ist mit E1 verträglich, solange `L ≪ q`. Ein Widerspruch bräuchte `𝔼 b₂ ≫ q/ε`.

## 4. Idealwelten (Skizze, mit einem exakten Lemma)

Dieser Abschnitt ist eine Skizze unter Idealannahmen: `C = 6`, `U = 0` (jede Inzidenz benutzt), Schichten durch Nabenpunkte sind Einzelpunkte. Er zeigt, welche Strukturen die Bilanz zulässt und wo die Karte eingreift.

**4.1 Schnitte.** Bei `U = 0` ist nach G2 jedes `Λ_y` ein Schnitt `K_{A_y,B_y}` aller Richtungen. `y` bedient jedes Paar auf einer Seite aus jeder Richtung der anderen Seite. Nach der Rollenbemerkung haben alle Punkte einer kleinen Fläche denselben Schnitt.

**4.2 Zeilenverträglichkeit.** Sei `ℓ` eine leere `i`-Gerade von `F ∥ ij` (fehlende Zeile) und seien `ℓ + L_k`, `ℓ + L_l` beide schwer (Größe `> L`). Im Würfel `ℓ + L_k + L_l` liegt höchstens eine H-Fläche:
- Typ I (`∥ il` oder `∥ ik`): Eine der beiden Querflächen ist Schicht und verliert die Richtung. Die Paare aus Nr. 242 sind genau die Fälle vom Typ I.
- Typ II (`∥ kl`, durch eine Stelle von `ℓ`): Beide Querflächen werden mit Mittelpunkt `i` benutzt.

Bei `U = 0` bleibt nur Typ II. Dann liegt jede Richtung, in der die Zeile schwer ist, auf der Seite von `k`. Sind alle Zeilen in allen Richtungen schwer (Zeilengröße `≈ q/h`, kleinstes `T_Q`), so ist der Schnitt `{i,j} | Rest`. Sind schwere Zeilen selten, so ist der Stern `{k} | Rest` möglich. Der Verlust des Sterns ist der Anteil `ρ` der Richtungen, in denen eine schwere Zeile nochmals schwer ist. Bei Zeilengröße `n` ist `ρ ≈ q/(nh)`. Das ist die Rechnung aus Dünn geteilt §4, jetzt mit `n` statt `h`.

**4.3 Das Ende `{i,j} | Rest` scheitert am Abschluss.**

**Lemma E3 (C).** Sei `𝒱 ⊆ [q]^m` nicht leer mit Mindestabstand `≥ 2`. Hat jede Lage im Abstand 1 von `𝒱` auf **jeder** ihrer `m` Geraden einen Punkt von `𝒱`, so trifft `𝒱` jede Gerade genau einmal, und `|𝒱| = q^{m−1}`.

*Beweis.* `X = 𝒱 ∪ N(𝒱)` ist unter Nachbarschaft abgeschlossen: Ein Nachbar `z″` von `z′ ∈ N(𝒱)` liegt auf einer Geraden durch `z′`, die einen Punkt `v ∈ 𝒱` enthält. Also ist `z″ = v` oder Nachbar von `v`. Der Hamming-Graph ist zusammenhängend, also `X = [q]^m`. Eine Gerade ohne Punkt von `𝒱` läge in `N(𝒱)` und widerspräche der Voraussetzung. ∎

Im Ende `{i,j} | Rest` hat jede Nabenschicht V-Nachbarn in allen `q` Richtungen. Mit `m = q` folgt `|𝒱_ij| = q^{q−1}`, also `d ≥ (q−h−1)q^{q−1}` statt `O(q^{q−2})`. Das ist die Bauart des linearen Codes mit einem parallelen Spaltenpaar.

**Grenze von E3 (Skizze).** Mit der Kanten-Isoperimetrie im Hamming-Graphen (`e(X, X^c) ≥ (q−1)|X|(m − log_q|X|)`, Lindsey 1964) folgt für die mittlere Zahl `ā` der V-Richtungen einer Nachbarschicht nur `ā ≤ log_q|X| ≤ q − 1 + o(1)`. Eine Dichte `q^{−3}` kostet drei Richtungen. Haufen in Teilwürfeln der Kodimension 3 sind abgeschlossen. E3 schließt nur das exakte Ende aus. Vermerk zur Isoperimetrie-Schranke: aus dem Gedächtnis zitiert, nicht nachgeschlagen.

**4.4 Die Sternwelt.** Jeder Nabenpunkt hat einen Mittelpunkt `k`. Sei `Y_k` die Menge dieser Punkte und `Z_k ⊆ [q]^{q+1}` ihre Projektion längs `k`, mit Niveaufunktion `λ_k` (der `k`-Wert). Die Bilanz verlangt:

- (S1) Jede Koordinatengerade von `[q]^{q+1}` trifft `Z_k` in keinem oder in `n ∈ (L, s]` Punkten.
- (S2) Jede Koordinatenebene `∥ ij`, die `Z_k` trifft, enthält `q − 1 − o(q)` Punkte von `Z_k` mit verschiedenen Niveaus. Auf dem fehlenden Niveau liegt eine V-Fläche, in deren Rechteck diese Punkte liegen.
- (S3) Das gilt für alle `q+2` Richtungen `k` zugleich. Jede V-Fläche wird aus allen `q` Außenrichtungen bedient.
- (S4) Eine Zeile einer V-Fläche ist nur in einem Anteil `ρ = o(1)` der Außenrichtungen schwer.
- (S5) Kosten: `R ≈ 3R_V`.

Was ich geprüft habe:
- **Zählung.** (S1)–(S5) sind mit `N`, `P`, (W1)–(W9), Lemma S in Dreier- und Viererwürfeln und Nr. 232 verträglich. In einem aktiven Viererwürfel bedient jeder `k`-Punkt die drei Paare ohne `k`. Daraus folgen gleich viele V-Flächen `b` in allen sechs Orientierungen und je `(q−1)b` Nabenpunkte je Richtung. Die Überschüsse stimmen in jeder Orientierung überein (`≈ 3bq`).
- **Die Sternwelt verletzt alle hinreichenden Bedingungen.** `μ₄ ≈ 6`. `b_γ ≥ (q−1)/n` (schwere Zeilen). `b₂ ≥ n − 1` (E1 direkt: Die `n` Punkte einer Nabenfläche `∥ kl` bedienen `n` parallele V-Flächen). Zusammen `b ≥ max(n, q/n) ≥ √q` je Orientierung.
- **Einzige gefundene Reibung.** Ein voller Stern färbt die `C(q+1,2)` Paare mit nur `q−1` Niveaus. Mindestens `(q+1)/2` Paare von V-Flächen `ij`, `il` an einem Nabenpunkt liegen auf demselben Niveau und kreuzen sich in einer `i`-Geraden. Das kostet nicht freie Richtungen von der Ordnung `q/n` je V-Fläche. Bei `n → ∞` ist das erlaubt.

**Wo die Widerlegung scheitert.** Nach E1 hat `F` in jeder Ebene `(k,l)` Partner `F′`. Die Eckschicht `P₂ = z_F + γe_k` ist Schicht von `(F,k)` und von `(F′,l)`. Drei Arten, sie zu bedienen:
- (α) ein Punkt mit Mittelpunkten `k` und `l` für dasselbe Paar `ij`. Das ist kein Stern. In der Schnittsprache liegen `k`, `l` auf einer Seite.
- (β) zwei Punkte in `P₂`. Das kostet Überschuss in einer Fläche, die für keinen ihrer Punkte Querfläche ist.
- (γ) ein **leichter** Punkt: über den Rechtecken von `F` und `F′`, aber in Zeilen und Spalten mit höchstens `L` Punkten. Er trägt kein gewähltes Tripel und kostet nichts.

Wären nur (α) und (β) möglich, so trüge in der Sternwelt jede Schicht mindestens `u(P)` Punkte. Mit E2 folgte `Σ_{P ∉ H} m_P(m_P − 1) ≥ c·LqR`, also `T ≥ cLq`, im Widerspruch zu `T = o(q)`. Der Fall (γ) verhindert das. Je Paar `(F,k)` dürfen bis zu `2h` Schichten leicht sein. Sie können alle Ecken aufnehmen, wenn eine leichte Schicht etwa `qn/h ≤ q` V-Nachbarn hat. Ich habe keine Schranke für die Zahl der V-Nachbarn einer leichten Schicht gefunden.

**Zwischenwelten.** Für Schnitte mit `1 ≪ |A| ≪ q` ist die mittlere Partnerzahl `𝔼 b₂ ≈ 2|A|`. Dichte, Nr. 232 und E3 schließen sie nicht aus. Ein algebraischer Versuch (Syndromabbildungen mit `F_n`-Unterräumen, `q = n²`) gibt Schnitte nur auf `2(√q + 1)` Richtungen (Regulus und Gegenregulus), also Nutzungsanteil `θ ≈ 1/√q`. Das ist kein Modell.

## 5. Antwort auf Nr. 247 und Zielaussage

**Beweis einer der drei Bedingungen: nein.** Die Bilanz, Lemma S und Nr. 232 lassen die Sternwelt (S1)–(S5) zu, und sie verletzt `μ₄ = 1 + o(1)`, Q, Q-gap und Q∥. Ein Beweis muss also (S1)–(S5) in einer Karte widerlegen. Der Ausschluss beider Enden würde bei `C` nahe 6 beginnen. Für beliebiges `C` ist der benutzte Anteil nur `θ = 4/(C−2)`. Dann genügt kein Argument, das „fast alle“ Inzidenzen braucht.

**Einkarten-Konstruktion: nein.** Ein vollständiges Modell wäre ein Array mit `d = O(q^{q−2})`, also ein Gegenbeispiel zu Lemma Z. Ich habe auch kein Teilmodell, das (S3) erfüllt.

**Schärfere Zielaussage (Vorschlag).** Statt Blockprofilen verschiedener Orientierung:

> **Z-Eck.** Auf Fensterfolgen mit den Voraussetzungen von Nr. 242 gilt für die Nachbarschichten `P` von V-Flächen: `Σ_P u(P)·(u(P) − 1) = o(L·qR)`.

Nach E2 ist Z-Eck gleichwertig zum Ausschluss des Fensters unter diesen Voraussetzungen. Die Summe zerfällt nach der Bedienung der Eckschichten:
- Ecken an Schichten mit mindestens zwei Punkten (β): gegen `T` zu bilanzieren, Ordnung `T·R` je Einheit von `u/m_P`.
- Ecken an Punkten mit zwei Mittelpunkten (α): Dort verlangt die Nutzung eine komplementäre V-Fläche `∥ kl` im selben Viererwürfel (Typ II), sonst geht eine Inzidenz verloren. Das führt auf Schnitte mit `|A| ≥ 2` und auf den Abschluss aus 4.3.
- Ecken an leichten Punkten (γ): **der offene Fall.** Gesucht ist eine Schranke für `u(P)`, wenn `P` nur leichte Punkte enthält.

Der Fall (γ) ist eine Aussage über einen einzelnen Punkt `p`: Er liegt über den Rechtecken von `u` parallelen V-Flächen in `u` verschiedenen Richtungen, und alle `2u` Querflächen durch `p` sind fast leer. Die Relaxationen Nr. 233 und Nr. 239 kennen diese Lage nicht, weil dort jede Karte nur ihre eigenen Außenrichtungen bedient.

## 6. Rechenkontrolle (Messung)

[`check.py`](../../../scripts/fernziel/einkarte/check.py), eigener Code, nur Standardbibliothek, Seed 20261216. Geprüft werden Zählkerne, keine Asymptotik und keine Fensteraussage.

- **T1 (G2, erschöpfend).** Alle Graphen auf `n = 4, 5, 6` Ecken (64, 1024, 32768). `2|𝒯| ≤ (n−2)|E|` ohne Verletzung. Gleichheit bei `E ≠ ∅` in 7, 15, 31 Fällen. Das sind genau die `2^{n−1} − 1` Schnitte.
- **T2 (G3).** `Σ e·d ≥ 2(Σe)²/Σd` bei `e ≤ C(d,2)` an 20000 Zufallsvektoren, exakt in Ganzzahlen, 0 Verletzungen.
- **T3 (E1, Schritte 4–5).** 40 gepflanzte Mengen (`q ∈ {5,7,8}`, 2 bis `q` parallele Lagen in einer `(k,l)`-Ebene, je Lage und Schicht ein Punkt, geradeneinfach längs `k` und `l`). 502 Zeugenpaare. Jede Lagedifferenz hat `δ ≠ 0` und `γ ≠ 0`. Größte Faser 4, stets `≤ q − 1`.
- **T4 (E3, erschöpfend).** Alle Codes mit Mindestabstand `≥ 2` in `[q]^m` für `(q,m) = (2,3), (2,4), (3,2), (3,3), (4,2)` (34, 742, 33, 11775, 208). Abgeschlossen sind 2, 2, 6, 12, 24, alle mit `q^{m−1}` Punkten. Die 12 bei `(3,3)` sind die lateinischen Quadrate der Ordnung 3.
- **Negativkontrolle** `NEG=1`: Schranke in T1 um 1 gesenkt, in T2 Faktor 3, in T3 Geradeneinfachheit längs `l` aus, in T4 Größenprüfung aus. 101 Fehlermeldungen, Exit 1.

Reproduktion: `python3 -I scripts/fernziel/einkarte/check.py` (Exit 0, `ALL CHECKS PASSED`). Ausgabe [`raw.txt`](../../../scripts/fernziel/einkarte/raw.txt), Negativkontrolle [`neg.txt`](../../../scripts/fernziel/einkarte/neg.txt) (`NEG=1 python3 -I scripts/fernziel/einkarte/check.py`, Exit 1), SHA-256 in `SHA256SUMS` im Skriptordner. SHA-256 der Standardausgabe (LF) `39b9437c0fdd045332a90ea335d32d7c44072b09d66a06ca579a78e3d846938e`, von `check.py` `9e46a1275f9097bf6c1a45eac372b2b3ca3129b9ae2842186e22a3a182196348`. Python 3.13.18, Intel Xeon 2,10 GHz, 4 Threads, davon 1 genutzt. Erstlauf 0,43 s, Wiederholung bytegleich, Negativkontrolle etwa 0,4 s. Durchsatz und Bestwert entfallen.

## 7. Offene Punkte

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| G1 (Inzidenzbilanz `2N = qΣ\|E\| − U`), Rollen | C | Gegenlese; Abgleich mit Astra (2) |
| G2 (Gleichheit genau für Schnitte) | C; Messung `n ≤ 6` | Gegenlese; Stabilitätsfassung für Nutzungsanteil `θ < 1` fehlt |
| G3 (`M₁ ≥ (p₀ − o(1))qN`, Mittelpunkte vom Grad `≥ p₀q/2`) | C; Messung des Hölder-Schritts | Gegenlese |
| E1 (`𝔼 b₂ ≥ (p₀³ − o(1))L`, `\|𝒟₂\| ≥ cLqR`) | C; Messung der Schritte 4–5 | Gegenlese, besonders Schritt 2 (Abzug nicht guter `l` über (A4)) und Schritt 5 (Faser `≤ q−1`) |
| E2 (Eckschichten, `Σ u(u−1) ≥ \|𝒟₂\|`) | C | Gegenlese |
| Q∥ ⇒ kein Fenster | C (bedingt) | Q∥ beweisen; in der Sternwelt verletzt |
| E1 mit `T_Q` statt `L`; `b₂·b_γ ≳ q` | Skizze | Korrelation zwischen Nutzung und Größe der kleinen Flächen kontrollieren |
| E3 (Abschluss ⇒ voller MDS-Code) | C für das Lemma; Messung erschöpfend klein | Anwendung auf Arrays nur im exakten Ende `{i,j} \| Rest`; robuste Fassung gibt nur `ā ≤ q − 1 + o(1)` (Isoperimetrie, Zitat nicht nachgeschlagen) |
| Schnittstruktur bei `C = 6`, gleicher Schnitt längs kleiner Flächen, Typ I/II | Skizze | Idealannahmen (`U = 0`, einfache Schichten) durch `o(·)`-Terme ersetzen |
| Sternwelt (S1)–(S5) verträglich mit Bilanz, Lemma S, Nr. 232 | Skizze | weder widerlegt noch gebaut; Kopplung zweier Sternrichtungen an den Eckschichten |
| Schranke für `u(P)` an Schichten mit nur leichten Punkten (Fall γ) | offen | der Schritt, an dem die Widerlegung der Sternwelt scheitert |
| Z-Eck (`Σ u(u−1) = o(LqR)`) | Zielaussage | Fälle (α), (β), (γ) einzeln; (γ) offen |
| `μ₄(V) = 1 + o(1)`, Q, Q-gap | offen | folgt aus keinem der obigen Punkte; jede verlangt den Ausschluss der Sternwelt |
| Einkarten-Modell mit `P = Θ(q²R)`, `d = O(q^{q−2})` | offen | (S3): alle Richtungen zugleich; algebraischer Versuch erreicht nur `2(√q+1)` Richtungen |
| `N₁` außerhalb `T·h² = o(q²)` | offen | unverändert, hier als Voraussetzung benutzt |

---

**Hinweis der Abnahme (Nachtrag 73):** Gegengelesen von Gemini 4 Neon in [`../R3_TQ_GEGENLESE_EINKARTE_GEMINI.md`](../R3_TQ_GEGENLESE_EINKARTE_GEMINI.md). Nr. 248–250 tragen, Textkorrekturen K1–K7 dort. Wichtig: Nr. 249 gilt unter allen Voraussetzungen von Nr. 242 einschließlich `N₁ = o(qR)` (K6). Die Bemerkung „in verschiedenen Außenrichtungen“ zu E2 gilt nur für Paare im Abstand 2 (K5). E3 gilt unbedingt, seine Anwendung auf `{i,j} | Rest` bleibt Skizze (K7).
