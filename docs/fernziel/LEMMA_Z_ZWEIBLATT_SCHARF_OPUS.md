Außerhalb der Stufen, Forschungsbericht, kein Status.

# Lemma Z, Zwei-Blatt-Klasse: Randlöschung statt Blattlöschung (Opus)

29.12.2026 · Claude Code (Anthropic) · Lesestand `main @ 2a6bc45` (nach #853). Bezug: [Satz 1](LEMMA_Z_ALLGEMEIN_ASTRA.md) (THEOREMS Nr. 433), [Gegenlese](GEGENLESE_LEMMA_Z_BLAETTER_OPUS.md) Teil 2 Punkt 1 und P9, [Satz G](LEMMA_Z_GROSS_OPUS.md#5-zwei-blätter-satz-g). Skripte: [`scripts/fernziel/lemma_z_zweiblatt_scharf/`](../../scripts/fernziel/lemma_z_zweiblatt_scharf/). Gegenlese aus anderer Modellfamilie: ausstehend.

## Ergebnis

**Ziel 2 ist nicht erreicht.** Eine Schranke `τ(T) ≤ C·c` mit absoluter Konstante für die ganze Zwei-Blatt-Klasse habe ich nicht bewiesen. Nach der Abbruchregel liefere ich die beste bewiesene Schranke, die genaue Hürde und Beispiele für die Reichweite der Methode.

| Nr. | Aussage | Belegart |
|---|---|---|
| 0 | **Beste unbedingte Schranke bleibt Satz 1:** `τ ≤ (2 + 256√p + 2H_p)c`. Hier wird sie nicht verbessert. | B (Nr. 433) |
| 1 | **Satz M (Potentialform).** `τ = min_h Φ(h)` mit `Φ(h) = Σ_{a∈A}(1−h(a)) + Σ_{x∈C∖B} max_{y: x+y∈A} h(x+y)`, h läuft über die Funktionen `y+C → [0,1]`. Dazu zwei exakte Zählungen, die alle Paare `y_ij` einschließlich der Außen-Außen-Paare mitzählen: (M1) Zwischen A und C∖B verlaufen genau `d·c` Konfliktkanten. (M2) Es gilt `Σ_{x∉B} E_y u(x+y) = Σ_a u(1−u) ≤ c`. Das gilt für jeden linearen `[n,n−2,3]`-Code über jedem Körper. | C |
| 2 | **Folgerung K (bedingt, Konstante).** Gilt die Zusatzannahme **(Kernrand_{θ,K})** `|(U_θ − Y) ∖ B| ≤ K·c` mit `U_θ = {a : u(a) ≥ 1−θ}`, so ist `τ ≤ (1/θ + K)c`. Gilt die stärkere punktweise **Harnack-Annahme (H_K)**, so ist `τ ≤ (1+K)c`. | C |
| 3 | **Satz R (Randlöschung in Fasern).** Für p prim und groß gilt `τ ≤ (14H_p + 10)c + L·τ(Γ)`. Dabei ist Γ der Graph der Übergänge von dünnen zu dichten Fasern. Dichte Fasern sind bis auf eine Ausgangsmenge E der Größe `|E| ≤ (6H_p+4)c/L` vorwärts abgeschlossen. Je Paarrichtung hat Γ höchstens `2c/L` Kanten (R2). Je Koordinate lassen sich die gemischten Richtungen mit `4|E|` Fasern überdecken (Lemma K). Der Faktor `√p` aus Satz 1 sitzt also ganz in `τ(Γ)`. | C |
| 4 | **Zwischenschranke (bedingt, polylog).** Unter der Zusatzannahme **(Breite_κ)** gilt `τ ≤ (14H_p + 10 + 2/κ)c = (log p)^{O(1)}c`. (Breite_κ) verlangt: Jede dünne Faser mit einer Γ-Kante hat Γ-Kanten in mindestens dem Anteil κ aller Paarrichtungen. | C |
| 5 | **Hürde.** Die offene Stelle ist die Vereinigung über die Richtungen. Je Richtung sind die Ränder klein, nach (M1), (R2) und Lemma K. Es fehlt eine Schranke für die Knoten, die nur in wenigen Richtungen Rand sind. | — |
| 6 | **Grenzbeispiel Simplex.** Ein abstraktes Modell erfüllt (R1), (R2) und die Schranke je Richtung. Dort ist `τ(Γ)/|E| → m`, wobei m die Zahl der Richtungen ist. Faserinformation allein trägt daher nicht weiter als Satz R. | C + Rechnung |
| 7 | **Grenzbeispiel Nullstellen-Schwelle.** `B = {x ∈ C : #Nullen ≤ t}`. Das Beispiel liegt in der Klasse und im Fenster, und es gilt `c ≤ τ ≤ 2c`. Trotzdem scheitern dort (H_K) und jedes reine Kantenzählen um den Faktor `≳ p/(4(t+1))`. Exakt gerechnet bis p = 10007. | C + Rechnung |
| 8 | **Rechnungen p = 5, 7, 11, 13.** Die Identitäten (M1) und (M2) stimmen in allen Fällen. Das größte gefundene `τ/c` ist 1,44. Die kleinen Fälle liegen aber nie im Fenster, und das Optimum ist fast immer trivial (ganz A oder alle Konfliktpunkte). Sie sagen über `√p` nichts. | Rechnung |
| 9 | **Beobachtung U.** In allen rund 16 000 gerechneten Zuständen ist die beste Schwellenüberdeckung von u optimal. Nur 5 der gezählten Instanzen haben ein nichttriviales Optimum. | Rechnung, schwach |

Satz M zählt die Außen-Außen-Paare mit, wie die Gegenlese vorschlug. Das reicht aber nicht. Die Paare gehen exakt in (M1) und (M2) ein und als Richtungen in (R2). Gerade wegen ihrer `p²/2` Richtungen ohne eigene Expansion bleibt die Vereinigung offen.

## 1. Wo Satz 1 den Faktor √p verliert

Satz 1 (§3) besteht aus zwei Schritten.

1. **Varianzschranke.** `Lβ(1−β) ≤ (128√p + H_p)c_w`, aus dem Produktlemma (Bobkov-Typ) und der Poincaré-Ungleichung innerhalb der Fasern. Am Schwellenbeispiel P9 ist sie bis auf `√log p` scharf. Hier geht nichts verloren.
2. **Löschung.** Gelöscht wird der ganze kleinere Blattteil, Kosten `c_w + L·min(β,1−β)`. **Hier entsteht der Verlust.** Mitgelöscht wird die Masse aller Fasern, die tief im dünnen Teil liegen (`f ≈ 0`) bzw. tief im dichten Teil (`f ≈ 1`). Diese Fasern tragen keine Konflikte. Am Schwellenbeispiel ist `L·min(β,1−β) ≈ 0,07√p·c` (P9, bei p = 100003 etwa 21c), während `τ ≤ 2,05c`.

Die Randlöschung (§4) behandelt jede Faser einzeln. In dünnen Fasern löscht sie die A-Seite, in dichten die C∖B-Seite. Das kostet je Faser nur `L·min(f, 1−f) + L(g−f)`. Nach der Poincaré-Ungleichung in den Fasern ist die Summe davon `O(H_p)c`. Übrig bleiben nur die Konflikte **zwischen** Fasern, also der Graph Γ. Der `√p`-Verlust steckt vollständig in Γ.

## 2. Potentialform (Satz M, Belegart C)

**Rahmen.** Sei `C ≤ F_q^n` ein linearer `[n, n−2, 3]`-Code (q beliebig) und `y ∉ C`. Y sei die Menge der verschiedenen Vektoren vom Gewicht `≤ 2` in `y+C`, und `d = |Y|`. Für n endliche Spalten ist `d = binom(n,2)`. Gegeben sind `B ⊆ C` und `A ⊆ y+C` mit `B + Y ⊆ A` (Trefferbedingung) sowie `T = (C∖B) ∪ A` und `c = |A| − |B|`. Beide Blätter haben Mindestabstand 3. Konflikte (Abstand 1 oder 2) gibt es daher nur zwischen `a ∈ A` und `x ∈ C∖B` mit `a − x ∈ Y`. Der Konfliktgraph G ist bipartit. Setze

```
u(a) = |{y ∈ Y : a − y ∈ B}| / d     (a ∈ y+C),   u = 0 außerhalb von B+Y.
```

**(M1)** Die Zahl der Konfliktkanten ist genau `d·c`. *Beweis.* Jedes a hat d Nachbarn `a − y` in C, und die Verschiebung um y ist bijektiv. Daher gilt `Σ_{a∈A} #{y : a−y ∈ B} = d|B|`, denn jede Kante aus B landet in A. Die Konfliktkanten sind die übrigen `d|A| − d|B|`. ∎ Folglich gilt `c ≤ M ≤ τ`, nach König bei Maximalgrad d.

**(M2)** Es gilt `Σ_{a∈A}(1−u(a)) = c`, und

```
Σ_{x ∈ C∖B} E_{y∈Y} u(x+y) = Σ_a u(a)(1−u(a)) ≤ c.
```

*Beweis.* Die erste Gleichung ist (M1) geteilt durch d. Für die zweite zählt man die Paare `(x, y)` mit `x ∉ B`: Zu festem `a = x+y` gibt es `d(1−u(a))` solche Paare, jedes mit Gewicht `u(a)`. ∎

**Satz M.** Für jede Funktion `h: y+C → [0,1]` ist

```
τ(T) ≤ Φ(h) = Σ_{a∈A}(1 − h(a)) + Σ_{x∈C∖B} max_{y: x+y∈A} h(x+y),
```

und es gilt `τ = min_h Φ(h)`. Das Minimum wird an einer Indikatorfunktion angenommen. Für jedes h gilt außerdem `Φ(h) = ∫_0^1 Φ(1[h ≥ s]) ds` (Koflächenformel).

*Beweis.* Setze `α(a) = 1 − h(a)` und `β(x) = max_{y: x+y∈A} h(x+y)`. Für jede Konfliktkante `(a, x)`, `a = x+y`, gilt `α(a) + β(x) ≥ 1`. Das ist eine gebrochene Knotenüberdeckung, und im bipartiten Graphen ist die gebrochene Überdeckungszahl gleich τ. Umgekehrt sei `(X, Z)` eine optimale Überdeckung mit `X ⊆ C∖B` und `Z ⊆ A`. Mit `h = 1_{A∖Z}` hat jedes x mit `β(x) = 1` einen Nachbarn in `A∖Z`, liegt also in X. Daher ist `Φ(h) ≤ |X| + |Z|`. Die Koflächenformel gilt termweise. ∎

**Folgerungen (C).**

- `h = u`: `τ ≤ c + Ψ(u)` mit `Ψ(u) = Σ_{x∉B} max_y u(x+y)`. Nach (M2) ist das *Mittel* statt des Maximums höchstens c.
- `h = 1[u ≥ 1−θ]`: `τ ≤ |A ∖ U_θ| + |(U_θ − Y) ∖ B| ≤ c/θ + |(U_θ − Y) ∖ B|`, denn auf `A ∖ U_θ` ist `1 − u > θ`.

## 3. Bedingte Schranken mit Konstante (Folgerung K, Belegart C)

**(Kernrand_{θ,K})** `|(U_θ − Y) ∖ B| ≤ K·c`. In Worten: Nur O(c) Punkte außerhalb von B grenzen an den tiefen Kern `U_θ` von A.
⇒ `τ ≤ (1/θ + K)·c`.

**(H_K) Harnack in Vorwärtsnachbarschaften.** Für jedes `x ∈ C∖B` gilt `max_y u(x+y) ≤ K·E_y u(x+y)`.
⇒ Mit (M2) folgt `Ψ(u) ≤ Kc`, also `τ ≤ (1+K)c`.

Beide Annahmen sind benannt und nachprüfbar. (H_K) ist zu stark: Am Nullstellenbeispiel (§5.1) scheitert sie um den Faktor `≳ p/(4(t+1))`, obwohl dort τ ≤ 2c gilt. (Kernrand) gilt dort mit `θ = 1/4`, `K ≈ 1`. Nach Beobachtung U (§7) wäre (Kernrand) für ein passendes θ sogar *gleichwertig* mit `τ = O(c)`. U ist allerdings nur schwach belegt.

## 4. Randlöschung in Fasern (Satz R, Belegart C)

**Rahmen wie Satz 1.** p prim und groß, n = p. Bei einer ∞-Spalte wird nach `x_∞ = w` geschnitten. Zwischen den Schnitten liegen genau c Konfliktkanten, Kosten ≤ c. Jeder Schnitt hat den Überschuss `c_w`, und `Σ c_w = c`. Die Reserve R mit `r = O(log⁴ p)` Spalten und die Liste U stammen aus dem Reservelemma. Projiziert wird auf die n′ endlichen Außenkoordinaten. Eine Faser φ hat in beiden Blättern `L = p^{r−2}` Punkte. Bezeichne mit `f(φ) = |B_φ|/L` und `g(φ) = |A_φ|/L` die Dichten, mit `δ = g − f ≥ 0` die Differenz (interne Paare), und es gilt `Σ_φ Lδ(φ) = c_w`. Ein Paar y hat die Außenprojektion `z_y`. Interne Paare haben `z_y = 0`, gemischte `z_y = e_i/(i−j)`, Außen-Außen-Paare `z_y = (e_i − e_k)/(i−k)`. Aus Satz 1 §3, Poincaré in der Faser, wird übernommen:

```
f(1−f) ≤ H_p·δ,     H_p = 2·binom(r,2)·(10N/4)² = O(log^{10} p).       (P)
```

**Einteilung.** `Bd = {δ ≥ 1/4}`, `M = {1/4 < f < 3/4} ∖ Bd`, `S = {f ≤ 1/4} ∖ Bd` (dünn), `D = {f ≥ 3/4} ∖ Bd` (dicht), `E = M ∪ Bd`. Aus (P) und `Σ Lδ = c_w` folgen `|Bd| ≤ 4c_w/L` und `|M| ≤ (16/3)H_p c_w/L`.

**Löschung.**

- In `M ∪ Bd` beide Teile: `≤ 2L(|M|+|Bd|) ≤ (8 + 32H_p/3)c_w`.
- In S die A-Seite: `Σ_S L(f+δ) ≤ (4H_p/3 + 1)c_w`.
- In D die C∖B-Seite: `Σ_D L(1−f) ≤ (4H_p/3)c_w`.

Zusammen sind das höchstens `(14H_p + 9)c_w`. Danach liegt jede verbleibende Konfliktkante zwischen einem behaltenen `x ∈ (C∖B)_ψ` mit `ψ ∈ S` und einem behaltenen `a ∈ A_{ψ+z}` mit `ψ + z ∈ D` und `z = z_y ≠ 0`. **Γ** sei der bipartite Graph auf `S × D` mit diesen Kanten. Eine Überdeckung von Γ durch Fasern kostet je Faser höchstens L.

**Satz R.** `τ(T) ≤ (14H_p + 9)c + c + L·Σ_w τ(Γ_w)`. Dabei gelten:

- **(R1) Vorwärtsabschluss.** Es gilt `D + z_y ⊆ D ∪ E` für jedes y. *Beweis.* Für ψ ∈ D gilt `g(ψ+z) ≥ f(ψ) ≥ 3/4`. Läge `ψ+z` in S, so wäre `δ ≥ 1/2`, also `ψ+z ∈ Bd`. ∎ Daraus folgt `|E| ≤ (16H_p/3 + 4)c_w/L ≤ (6H_p + 4)c_w/L`.
- **(R2) Je Richtung.** Für jedes y mit `z_y ≠ 0` gilt `Σ_ψ L(g(ψ+z_y) − f(ψ)) = |A_w| − |B_w + y| = c_w`, und jeder Summand ist ≥ 0. Jede Γ-Kante in Richtung y trägt mindestens `3/4 − 1/4 = 1/2` bei. Also ist `|Γ_y| ≤ 2c_w/L`.
- **Lemma K (gemischte Richtungen einer Koordinate).** Für jede Außenkoordinate i lassen sich alle Γ-Kanten mit `z = e_i/(i−j)`, j ∈ R, durch höchstens `4|E|` Fasern überdecken. *Beweis.* Diese Kanten liegen auf Geraden ℓ in Richtung i. Sei `W = D ∩ ℓ`. Nach (R1) ist `{x ∈ ℓ∖W : x − σ ∈ W}` für `σ = 1/(i−j)`, j ∈ U, eine Teilmenge von `E ∩ ℓ`. Nach Teil 2 des Reservelemmas (`Re E χ ≤ 1/2`) und dem Ein-Faktor-Schritt aus Satz 1 §2 gilt `P(x ∉ W, x−σ ∈ W) ≥ α(1−α)/2`. Also ist `|E ∩ ℓ| ≥ |W|(p−|W|)/(2p) ≥ min(|W|, p−|W|)/4`. Überdecke durch W, falls `|W| ≤ p/2`, sonst durch `S ∩ ℓ ⊆ ℓ∖W`. Die Summe über die Geraden ist `4|E|`. ∎

**Zwischenschranke (C).** Unter (Breite_κ) (siehe Tabelle) überdecken die S-Endpunkte Γ, und es gilt `|V_S(Γ)| ≤ Σ_y |Γ_y| / (κ·#Richtungen) ≤ 2c_w/(κL)`. Daher ist `τ ≤ (14H_p + 10 + 2/κ)c`.

**Bemerkung (Skizze).** Ohne Annahme gilt `τ(Γ) ≤ min(|S|, |D|)`. Zusammen mit der Varianzschranke aus Satz 1 erhält man so wieder `O(√p)c` zurück. Satz R ist also nie schlechter als Satz 1, verbessert ihn aber ohne Zusatzannahme nicht.

## 5. Grenzbeispiele

### 5.1 Nullstellen-Schwelle (in der Klasse, Belegart C + Rechnung)

Seien `n = p` und alle Spalten endlich. `z(x)` sei die Zahl der Nullkoordinaten, `t ≥ 1`, und `B = {x ∈ C : z(x) ≤ t}`.

- **`A := B + Y = {a ∈ y+C : z(a) ≤ t+2}`.** Ein Schritt `y_ij` ändert nur die Koordinaten i und j, also z um höchstens 2. Zu `z(a) ≤ t` gibt es ein Paar ohne neue Null, denn höchstens n der `binom(n,2)` Paare erzeugen eine (zu jedem i höchstens ein j mit `a_i = 1/(i−j)`). Zu `z(a) ∈ {t+1, t+2}` mit mindestens zwei Nullen nimmt man ein Paar aus zwei Nullkoordinaten. Beide werden ungleich 0, also sinkt z um 2. Gerechnet für p = 5, 7, 11 (`klein.py`).
- **Zählung.** Eine Nebenklasse mit Nullen genau auf einer Menge der Größe k zählt man per Inklusion–Exklusion über `#{x : x_Z = 0} = p^{p−k−2}` (MDS). Die Abweichung zwischen C und y+C sitzt nur in den Termen mit höchstens einer freien Koordinate. Das ergibt geschlossene Formeln (`gross.py`). Bis auf `O(p·binom(p,k))` ist z binomialverteilt `Bin(p, 1/p)`.
- **Überdeckung.** Lösche die A-Punkte mit `z ∈ {t+1, t+2}` und die C-Punkte mit `z ∈ {t+1, t+2}`. Danach bleiben A-Punkte mit `z ≤ t` und C-Punkte mit `z ≥ t+3`, und dazwischen gibt es keine Kante. Also gilt `c ≤ τ ≤ N_1(t+1)+N_1(t+2)+N_0(t+1)+N_0(t+2) ≈ 2c`.
- **Harnack und Mehrfachheit scheitern.** Ein Randpunkt x mit `z(x) = t+1` erreicht `{z ≤ t}` nur über Paare, die eine seiner Nullen enthalten. Das ist der Anteil `κ ≤ 2(t+1)/p` aller Paare. Ein solcher Nachbar hat `u ≥ 1 − 2/(p−1)`, die übrigen haben `u ≤ 2(t+1)/p`. Also ist `max/mittel ≥ (1−2/(p−1))·p/(4(t+1))`. Jede Abschätzung „Randknoten ≤ Kanten/(κd)“ verliert hier den Faktor `1/κ ≈ p/(2(t+1))`, also etwa `p/log p` im Fenster.

| p | t | c/Q | c·p/Q | τ/c ≤ | Blatt/c | 1/κ | Harnack ≥ |
|---|---|---|---|---|---|---|---|
| 101 | 4 | 3,36·10⁻³ | 0,34 | 2,00 | 1,02 | 10,3 | 4,9 |
| 1009 | 5 | 5,78·10⁻⁴ | 0,58 | 2,00 | 1,02 | 84,3 | 42,0 |
| 10007 | 6 | 8,20·10⁻⁵ | 0,82 | 2,00 | 1,01 | 715,0 | 357,3 |

Alle Zeilen liegen im Fenster `[Q/p³, Q/p]`. Die Blattlöschung ist hier billig, weil B fast ganz C ist. Das Beispiel trifft also nicht Satz 1, sondern jeden Versuch, (Kernrand) durch Zählen von Kanten zu beweisen.

### 5.2 Simplexmodell (abstrakt, Belegart C + Rechnung)

Nimm `Z^m` mit den Schritten `e_1, …, e_m`, `D = {x ≥ 0 : Σx < L}` und die Ausgänge `E = {x ≥ 0 : Σx = L}`. Dann gilt `D + e_i ⊆ D ∪ E`, also (R1). Je Richtung ist `|Γ_i| = |{x ∈ D : x_i = 0}| ≤ |E|`, also (R2). Γ zerfällt in Sterne um die D-Punkte mit einer Nullkoordinate, daher ist

```
τ(Γ) = binom(L+m−1, m) − binom(L−1, m),     τ(Γ)/|E| → m   (L → ∞).
```

Für m = 2, …, 5 ist das per Matching nachgerechnet, für m bis 16 und L bis 10⁶ per Formel (`modell.py`). **Folgerung:** Vorwärtsabschluss und Schranken je Richtung allein erzwingen nicht mehr als den Faktor „Zahl der Richtungen“. Im Fasermodell sind das etwa `p²/2` Richtungen. Ein Beweis von `τ = O(c)` muss also mehr verwenden: die Expansion jeder Koordinate (Lemma K) *gemeinsam* über die Koordinaten, oder die Punktstruktur aus §2. Das Simplexmodell selbst ist nicht in der Klasse. Über `F_p` mit gestreuten Schritten kostet eine teilweise gefüllte Gerade nach Lemma K schon `Ω(min(|W|, p−|W|))` Ausgänge. Die Simplexgeometrie mit langen Geradenstücken ist dort also teuer.

## 6. Die Hürde genau

Gesucht ist für die Fasern aus §4:

> **(V)** Sei `D ⊆ F_p^{n′}` vorwärts abgeschlossen bis auf E, für alle gemischten und Außen-Außen-Richtungen. Dann lässt sich Γ durch `(log p)^{O(1)}·|E| + O(c/L)` Fasern überdecken.

(V) zusammen mit Satz R ergibt `τ = (log p)^{O(1)}c`. Bekannt sind Schranken je Richtung (R2) und je Koordinate (Lemma K). Offen ist, ob Punkte, die nur in wenigen Richtungen Rand sind, zahlreich sein können. Punktweise lautet dieselbe Hürde (Kernrand) aus §3.

**Möglicher nächster Schritt (Skizze, ungeprüft).** Ebenenargument: Eine dünne i-Gerade, deren Nachbargeraden in der (i,j)-Ebene dicht sind, erzwingt nach Lemma K in Richtung j auf jeder der p j-Geraden einen Ausgang, zusammen `Ω(p)` Punkte von E in dieser Ebene. Die Produktabschätzung aus Satz 1 §2 für zwei Faktoren gibt allgemein `|E_P| ≳ a(1−a)p²` für jede gemischte Ebene P. Zu zeigen bliebe, dass ein Γ-Knoten, der nur in wenigen Richtungen Rand ist, in vielen gemischten Ebenen liegt, deren Ausgänge sich nicht zu oft überlappen. Eine erste Zählung (Ausgänge gleichmäßig auf die Kanten umlegen) verliert wieder den Faktor `n·r`. Ob sich das schärfen lässt, ist offen.

## 7. Rechnungen (Belegart Rechnung)

`klein.py` arbeitet in den Codes `(p, n) ∈ {(5,5), (7,7), (11,6), (11,7)}` mit n Spalten. Für `n < p` ist das ein Schnitt mit n freien Achsen. Gerechnet werden Schwellen `S = Σ φ(x_i)` wie in P9 und Nullstellen-Schwellen, dazu Bergsteigesuchen auf `τ/c`, `kern/τ` und `Ψ/c` mit n = 4, 5, 6 sowie strukturierte Zufallsmengen bei `(11,6), (7,7), (13,6)`. τ ist exakt (Hopcroft–Karp). „kern“ ist die beste Überdeckung der Form `h = 1[u ≥ s]` aus Satz M.

- **(M1), (M2)** stimmen in allen Familienzeilen (exakt in ganzen Zahlen).
- **A = {z ≤ t+2}** gilt in allen Nullstellenfällen.
- Das größte gefundene `τ/c` ist 1,44 (p = 5, n = 5). In den Familien liegt `τ/c` zwischen 1 und 1,36.
- `Ψ(u)/c` erreicht bis 1,56 (p = 11, n = 4). Die naheliegende Verschärfung `Ψ(u) ≤ c`, die `τ ≤ 2c` ergäbe, ist also falsch. `Φ(u)/τ` bleibt in allen Zuständen unter 1,96.
- **Beobachtung U.** `kern = τ` gilt in allen 12 000 Zuständen der U-Suchen (keiner mit nichttrivialem Optimum), in allen 120 strukturierten Mengen (5 mit nichttrivialem Optimum) und in den 3 973 Zuständen der `τ/c`-Suche (größtes `kern/τ` = 1). Nichttrivial heißt: kleiner als ganz A bzw. alle Konfliktpunkte in C∖B. Für allgemeine bipartite Graphen ist die Gradschwelle nicht optimal (`modell.py`, Teil 2: optimal 4, beste Schwelle 5).
- **Grenze der kleinen Fälle.** Bei p ≤ 13 ist `c/Q` nie kleiner als etwa `10⁻⁵`, und das Fenster `c ≤ Q/p` mit Randstruktur ist nicht erreichbar. Fast alles ist Rand. Für den Faktor `√p` sind die kleinen Fälle keine Evidenz, weder dafür noch dagegen. Aussagekräftig sind §5.1 (exakt bis p = 10007) und P9 der Gegenlese.

## 8. Reproduktion

```
bash scripts/fernziel/lemma_z_zweiblatt_scharf/run_all.sh
```

Das prüft `SHA256SUMS`, führt `klein.py`, `gross.py` und `modell.py` aus und vergleicht mit `referenz.txt` (ohne Zeiten). Laufzeit etwa 1 Minute auf einem Kern. Benötigt werden python3 und numpy. Läufe auf Hardware: keine Suchläufe im Sinne von `RUN_LOG`. RUN_LOG, THEOREMS und STATUS sind laut Auftrag unverändert.

## HANDOVER

```
branch: claude/eloquent-dirac-xurn1y
commit: siehe PR (dieser Bericht)
target: Lemma Z, Zwei-Blatt-Klasse, tau <= C c (Faktor sqrt p aus Satz 1 Nr. 433)
live_record: unveraendert; beste unbedingte Schranke Satz 1 (Nr. 433, B)
run_log_last3: nicht angefasst (Auftrag)
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3, git diff main -- verifiers/ leer, test_verifiers 23/23; keine Arrays
files: 7 neu (dieses Dokument; scripts/.../{klein,gross,modell}.py, run_all.sh, referenz.txt, SHA256SUMS) / 0 geaendert / geschuetzte Pfade: leer
deviations: Ziel 2 (tau <= Cc unbedingt) nicht erreicht, Abbruchregel angewandt; ANSAETZE.md nicht angepasst;
  p=11 nur als Schnitt n=6,7 (|C| = 11^9 zu gross); kleine Faelle ausserhalb des Fensters;
  Budget: Rechnungen ca. 1 min, keine Suchlaeufe
unverified: Satz M, Folgerung K, Satz R, Lemma K, Zwischenschranke: Handbeweis C, Gegenlese offen;
  §6 Ebenenargument: Skizze; Beobachtung U: Rechnung, schwach (5 nichttriviale Optima);
  Breite_kappa am Schwellenbeispiel P9: nicht geprueft
repro: bash scripts/fernziel/lemma_z_zweiblatt_scharf/run_all.sh (Hashes in SHA256SUMS)
decision_question:
  A) Gegenlese von Satz M / Satz R / Lemma K (fremde Modellfamilie), dann ggf. THEOREMS-Eintrag (C -> B)
  B) Ebenenargument (§6) als naechster Auftrag: Ziel (V), Vorhersage polylog statt sqrt p
  C) Pruefung von (Breite_kappa) bzw. (Kernrand) am Schwellenbeispiel fuer grosse p (Rechnung)
  D) Strang pausieren; Stand: tau <= (2+256 sqrt p+2H_p)c (Nr. 433)
```
