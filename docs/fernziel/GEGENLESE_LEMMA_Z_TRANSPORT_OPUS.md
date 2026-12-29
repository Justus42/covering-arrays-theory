Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese: Lemma Z – affine Approximation (Astra) und Symboltransport (Dot)

29.12.2026 · Claude Code (Anthropic, andere Modellfamilie als die Autoren Astra und Dot, beide OpenAI) · Lesestand `main @ 4a6e7d8` (nach #862). Gegenstand: [ALLGEMEIN2](LEMMA_Z_ALLGEMEIN2_ASTRA.md) (Nachtrag 352), Schwerpunkt §§1–5 (Satz V) und §§8–13 (Sätze A, R, Schnittfassung), sowie [SYMBOLTRANSPORT](LEMMA_Z_SYMBOLTRANSPORT_DOT.md) (Nachtrag 353), §§1–9. Bezug: [THEOREMS](../THEOREMS.md) Nr. 417, 433, 434; [Gegenlese Blätter](GEGENLESE_LEMMA_Z_BLAETTER_OPUS.md). Prüfskripte: [`scripts/fernziel/gegenlese_lemma_z_transport_opus/`](../../scripts/fernziel/gegenlese_lemma_z_transport_opus/).

Vorgehen: Jeder Beweisschritt der Schwerpunkte 1–3 ist von Hand nachvollzogen. Was sich klein rechnen lässt, steht in sieben eigenen Prüfungen P1–P7 (§5). Die Skripte von Astra und Dot habe ich nicht benutzt. Schwerpunkt 4 nur kürzer. Die Abbruchregel kam nicht zur Anwendung: 1–3 sind vollständig gelesen. Dots §10 (Lemma M, (24)) habe ich nur überflogen.

## Teil 1: Urteil

### Übersicht

| Aussage | Urteil | Kern der Begründung |
|---|---|---|
| Astra §1, reiche Geraden | hält (Eingang Z) | Stevens–de Zeeuw Thm. 3: Bedingungen erfüllt. Exponentenabstand nur 0,00267, daher effektiv erst für astronomisch große p (P7a) |
| **Astra Satz V** (§§2–5) | **hält** | Verlust = unbedeckte Stellen ≤ L_Z; Parallel-/Büschel-Alternative; Ausschluss des Graphfalls über Projektivitäten; `r ≤ √p/10` nur in der Paargrenze §5 |
| **Astra Satz A**, Bereich `a·h/p` | **hält**, `a < 1/800` genügt | §§8–10 ohne Inzidenzsatz; Geradenlemma geprüft (P7b) |
| **Astra Satz A**, Bereich `a·p^{−0,48}` | **hält** | §11 erbt §1 (Z); `a′` ist nicht explizit |
| Astra Satz R (§12) | hält | beide Schranken nachgerechnet, Restriktionsungleichung exakt geprüft (P3) |
| Astra Schnittfassung (§13) | hält | Schwelle konstant wegen Blöcken ≥ p/4 |
| Dot Lemma A, §1.1 Heap-Test | hält | `4ε/(1−8ε) ≤ 5ε` für ε ≤ 1/40 |
| **Dot Satz G** | **hält** | Konzentrationsbehauptung `Σα ≤ 4ζ/3` korrekt (P1); `ζ = 6ε ≤ 6/100 < 1/16` |
| Dot Umbenennungslemma (5) | hält | Randverteilungen auf P gleichverteilt, Vereinigungsschranke |
| **Dot Satz S** | **hält** | vier Kanten, Additivität von D_S über Achsen, Konstante genau `200(2L_I+L_J+L_K)` |
| Dot Anschluss §2 an Satz V | hält (unter V) | V mit r = 1 gibt die min-Form |
| Dot Satz B | hält (tragende Schritte) | Transport über Blockpaare, dann Teleskop wie Astra §12 |
| Dot Satz K | hält | Identität `2E = Σ n_i n_j`, (14) über disjunkte Darstellungspaare, Exponenten 4/5, 6/5 |
| Dot Satz R, beide Preisstufen | hält | (18) mit `0,75s − 1 ≥ s/2`; Fakultätsmomente; zweiter Durchgang, D ≤ 96εp (P7c) |
| Dot Satz H | hält | Überlappung `2m_j − p`, Verlust gegen Vertreter |
| Dot Löschlemma §9.1, Lemma W | hält | wie Astra §5 bzw. Projektionsklassen + lange Gerade |
| **Dot Satz T** | **hält als Implikation; Korrektur der Reichweite** | Die Klasse ist bis auf Konstanten **genau** die triviale Klasse „O(c)-nah an einem affinen MDS-Blatt“. Kein neuer Bereich von (St\*) |
| Dot Korollar (polynomiale Graphträger) | **Korrektur** | im Fenster für großes p leer, außer alle Träger sind Geraden (P4) |
| Dot §4.1, §4.2 (Gegenproben) | hält / plausibel | §4.1 nachgerechnet (P7d); §4.2 nur Plausibilität |

Ich habe keinen Rechenfehler gefunden, der eine Aussage umwirft. Die eine sachliche Korrektur betrifft die Einordnung von Satz T (§4 unten): Er beweist (St\*) nicht auf einer neuen Klasse. Er ist ein Starrheitssatz.

### 1. Astra, Satz V (§§1–5)

**§1 (reiche Geraden).** Projektion in die Ebene: Paarkollaps O(p⁻²), Geradenkollaps O(p⁻²), Geradenkollision O(1/p). Bei N ≍ p^{0,96} Geraden sind das im Mittel `p^{0,92} = o(N)` Kollisionen und O(1) Punkte. Jede Gerade verliert dabei nur O(1) Punkte, an der Ferngeraden höchstens einen. Stevens–de Zeeuw Thm. 3 verlangt `m^{7/8} < n < m^{8/7}` und `m^{−2}n^{13} ≪ p^{15}`. Mit m = p, n ≍ p^{0,96} gilt beides. Die Inzidenzzahl ist dann `≍ p^{1,44}` gegen `O(p^{1,4373})`. Hält. **Präzisierung:** Der Abstand der Exponenten ist 0,00267. Schon bei Konstante 2 greift der Widerspruch erst ab `log₁₀ p > 113`, bei 10 erst ab 375 (P7a). „p hinreichend groß“ heißt hier: weit jenseits jeder Rechnung. Das betrifft V und den Bereich `p^{−0,48}` von A, nicht den Bereich `h/p` von A.

**§2.** Die Verlustbilanz zählt nur T-Punkte außerhalb der Blätter. Sie gilt deshalb auch bei `P_w ⊄ T`: Was die Blattbilder nicht decken, decken Punkte von `T_Z ∖ ∪P_w`, also höchstens `L_Z = DB`. Die Parallelklassen-Ungleichung `(p−D−s)s/p ≤ D` zählt korrekt nur Verluste in der Vereinigung der Klasse. Der Büschelfall:
- Stellen mit `m < p^{0,48}` tragen höchstens `p^{0,99}B`.
- Arme Geraden tragen nach Markov höchstens `p^{0,52}B`.
- Also liegen ≫ p² Paare auf Geraden mit ≥ p^{0,48}/2 Punkten. §1 liefert eine Gerade mit ≫ p^{1,04} Paaren, also `s ≫ p^{0,52} > 4p^{0,51} ≥ 4D`.

Die Exponentenbuchhaltung `0,48 + 0,51 < 1`, `0,52 > 0,51` stimmt. Hält.

**§3.** Die Projektionsgleichungen `u_j` sind wegen der Spaltenbedingung paarweise verschieden, auch linear. Der Parallelfall gibt dieselbe Matrix für p − O(D) Blätter. Im Büschelfall gilt:
- `U∩V` eindimensional: gemeinsame Matrix oder gemeinsamer dreidimensionaler Quotient.
- `U∩V = 0`: W ist Graph eines Isomorphismus. Bei Rang 1 einer Projektion wäre `w_j = v_j` bis auf ein j, also W = V. Drei gemeinsame j legen die Projektivität fest.

Aus `φ(u_j) ∝ v_j` folgt, dass derselbe Koeffizientenvektor die j-Spalten von A und F annulliert, also `F_j = λ_j A_j`. Hält.

**§4.** Die Stellen (1) sind unabhängig von `x_j`, weil `F_j − λ_jA_j = 0`, und kein Familienblatt erreicht sie (Reduktion mod `A_j`). Der Rang-1-Fall von `F − λ_jA` ist unlösbar, weil die vier affinen Formen unabhängig sind (U∩V = 0). Bei der Projektivitätszählung habe ich eine kleine Lücke geschlossen: Paare `(λ_k,[A_k])` mit `λ_k = λ_j`, `k ≠ j`, bekommen nach der Normierung einen unendlichen Eintrag. Eine Projektivität durch `(λ_j,[A_j])` trifft sie aber nie, da sie `λ_j` schon auf `[A_j] ≠ [A_k]` schickt. „Höchstens ein Treffer pro Abbildung verloren“ ist also richtig. Weiter:
- Vertreter: höchstens p bei d = 4, höchstens einer bei d = 3 (affine Hyperebene abseits von 0).
- Jeder Vertreter hat `p^{n−d}` Urbilder, also höchstens B/p Stellen je Projektivität.
- Reiche Punkte decken je j nur `p^{−0,04}B`, die übrigen zusammen `O(p^{0,99}B)`.

Hält.

**§5.**
- Mit dichten Schnitten (≥ 3B/4) gilt `Σ(u−1) ≤ 2c_Z/B = d_0 ≤ 2D`, denn `c_Z ≤ L_Z`.
- Paargrenze ohne lange Gerade: `s(r+1)t/2 ≤ p²/20` braucht `r ≤ √p/10`. Das ist die einzige Stelle mit dieser Bedingung. Sie gibt `d_0 ≳ √p`.
- Lange Gerade: höchstens `n d_0/(t−r−1)` Außenpunkte.
- Quotientenfall: `a_w ∉ ⟨h_j,h_k⟩`. Bilder schneiden sich genau im Bild des Kerns. Die Kosten `sB/p` liegen in O(DB), weil der Verlust der vollen Bilder schon `(s−1)B/p` enthält.
- Zeilen mit `D > p^{0,51}`: `pB < p^{0,49}L_Z`.
- Summe über Zeilen je i, dann über i ∈ J, dazu `binom(r,2)c ≤ (r√p/20)c`. Das gibt (V).

Die Zeilenfassung (`L_Z ≤ p^{0,51}B` überall ⇒ ohne `p^{0,49}`) und der Fall r = 1 folgen direkt. **Satz V hält**, mit der Präzisierung zu §1.

### 2. Astra, Satz A (§§8–11), Konstanten und Bereiche

**§8.**
- BLR: Der Basispunkt mit Quote ≤ ρ gibt Additivitätsfehler ≤ ρ.
- Die Paare `(x+u,v)`, `(x+v,u)` sind gleichverteilt, also Kollisionswahrscheinlichkeit ≥ 1 − 2ρ und Modalmasse ≥ 1 − 2ρ.
- Linearität mit `6ρ < 1`, dazu `δ ≤ ρ/(1−2ρ) ≤ 1,2ρ` für `ρ ≤ 1/12`.
- Zusammenfügen: Testfehler im Raum der affinen Abbildungen `≤ 4(d_X+d_Y)/(1−1/p)`. Damit `Pr[F ≠ f] ≤ 12·4(1+o(1))(d_X+d_Y) + d_X ≤ 100(d_X+d_Y)`.
- `ε = |E|/Q ≤ c/Q + 100(d_X+d_Y) ≤ 100u`.

Hält.

**§9.** Die Niveaulinien-Abschätzung gibt höchstens `(p+1)/2` Werte. Die beiden Determinanten `det(D_i(y), b_ij)` hängen nicht von `y_j` ab (Zusatz ∥ b_ij). Sie verschwinden genau dann identisch, wenn der Index richtungsfest mit Richtung `[b_ij]` ist. Lückenanteil `≥ (1−2/p)(1−1/p)/2 > 1/10 > ε`. Hält.

**§10, Geradenlemma.** Nachvollzogen: Der Rest `Z^p − Z − P` hat Gesamtgrad ≤ p. Er verschwindet an p − b guten t, also hat er Z-Grad ≤ b. An einem schlechten t gilt:
- höchstens b verschiedene Werte;
- `P′ = g′ ≢ 0`, sonst `P = (Z+g_0)^p` und alle Werte wären gleich;
- `l − r ≤ b − 1`, also `l ≤ 2b − 1`.

Daher b = 0, und eine nichtkonstante Funktion trifft eine der Konstanten. Hält. **Anwendung:** Spalten des Gegenblocks ändern sich in t nur um Vielfache von a, weil `b_ij ∥ a` für alle j, wenn i richtungsfest ist. Die Ausgaben sind zwei verschiedene endliche Konstanten. Die gewählte Restbelegung hat (Markov) höchstens 4εp schlechte t und `det(D_j,a) ≠ 0`. Höchstens eine Spalte ist immer ∥ a. Das ergibt `8εp ≥ |W| + 1`. Hält.

**Bereich `a·h/p`.** Nötig sind `ε < h/(8p)` und `ε < 1/10`, bei `ε ≤ 100u ≤ 100a·h/p`. Beides gilt für `a < 1/800` (P7b). Kein Inzidenzsatz. Astras „kleine Konstante bei zwei Blöcken linearer Größe“ ist richtig.

**Bereich `a·p^{−0,48}` (§11).** Ein richtungsfester X-Index ist nach (2) ausgeschlossen, da `|Y| ≥ N/2`. Die Zeilenwahl erfolgt durch Mittelung. Konstante Spalten: Ein E-Punkt zahlt für höchstens einen solchen Index, weil die Richtungen `A_i` paarweise verschieden sind. Es gibt höchstens `1 + O(εp) = o(p)` davon. Variable Spalten: `(F_1)_i = λ_i A_i` folgt aus der Richtungsfestigkeit von i ∈ Y. Die Stellen (1) mit `F_1` sind invariant unter `y_i`, und kein t erreicht sie. Die Projektivitätszählung aus §4 überträgt sich auf `|Y| + 2` Variable, mit höchstens B′/p Stellen je Projektivität. Der Widerspruch braucht `ε p^{1,48} ≪ p`, also `ε ≤ a′p^{−0,48}` mit einem `a′`, das von der Konstante in §1 abhängt und nicht explizit ist. Hält.

**Bezug zu Dot §2.** Dots Anschluss benutzt nur Satz V, nicht Satz A. A geht über Astras §13 ein, das die Blätter in V liefert. Beide verlangen die gemeinsame Benennung, und genau die nimmt Satz S ab (Teil 2, Punkt 1).

### 3. Astra, Satz R und §13

**Erste Schranke.** Der doppelte Teleskopschritt gibt k² gemischte Differenzen. Jeder der vier Punkte ist bei gegebener m-Menge gleichverteilt auf einer gleichverteilten m-Fläche, also gilt `ρ_N ≤ 4k²d_m`. **Zweite Schranke.** Mit Efron–Stein ist `E[U(1−U)] = Σ_{S≠∅}‖h_S‖² Pr[S∩M ≠ ∅] ≥ (m/N)α(1−α)`. Ein lokales Modell ≠ g kostet ≥ 1 − 1/p − U. Das gibt `cost ≥ U(1−U) − 1/p` auf `{U ≥ (1−1/p)/2}`, und dessen Maß ist ≤ `2α/(1−1/p)`. Damit gilt die Ungleichung genau so, wie sie dasteht. P3 prüft beide Ungleichungen exakt (p = 3, N = 3, 4, alle m). Der Schluss `g` zulässig ⇒ `M ≤ c + αQ` braucht nur `α + c/Q < 1 − 1/p`. Hält.

**§13.** Mit Blöcken ≥ p/4 ist die Schwelle von A konstant. Schnitte oberhalb der Schwelle kosten `B + c_w ≪ c_w + B(d_X+d_Y)`. Die Folgerungen aus V:
- r = 1: `D ≫ min(pc, p^{0,51}B)`, mit `c ≤ KB` absorbiert.
- r = o(√p): braucht `r p^{0,49} = o(p)`.

Hält.

### 4. Dot, Sätze G, (5), S

**§1.1.** Die drei Ecken u, v, w sind unabhängig gleichverteilt: Zeilen- und Spaltenabbildungen sind Permutationen, `s′,t′` sind unabhängig. Mit `z = λ(u)`, `z+s = λ(v)`, `z+t = λ(w)` ist der Heap-Test genau der Test aus Lemma A, also `ρ ≤ 4ε` und Abstand `≤ 4ε/(1−8ε) ≤ 5ε` für ε ≤ 1/40. Die Approximation ist invertierbar. Hält.

**Satz G.** Das Ausgabesymbol ist für gleichverteiltes x gleichverteilt, also ist `ζ = 6ε` richtig. Für ε ≤ 1/100 ist `ζ ≤ 0,06 < 1/16`, knapp. Die Konzentrationsbehauptung habe ich Schritt für Schritt geprüft:
1. Jede Teilsumme hat eine Modalmasse ≥ 1 − ζ (Konditionierung).
2. Teilmenge mit Σα ∈ [1/4, 5/16], da jedes α_i ≤ 1/16.
3. „Kein Fehler“ hat Wahrscheinlichkeit ≥ 11/16, „genau ein Fehler“ ≥ 11/64 > ζ. Widerspruch, also Σα < 1/4.
4. Die Modi summieren sich zum Zielwert (Masse > 3/4 gegen ≥ 15/16).
5. `(3/4)Σα ≤ ζ`.

Ein Modalwert von `W_i = γ_iμ_i − aβ_iλ_i` macht `μ_i` zu einer invertierbaren affinen Funktion von `λ_i`, da a, β_i, γ_i ≠ 0. Also `Σ_Eingaben Δ ≤ 8ε`, mit den Ausgaben ≤ 18ε. P1 findet über 1202 Fälle (auch sich aufhebende Abweichungen) höchstens `Σα/ζ = 1,044 < 4/3`. P2 ist eine Positivkontrolle für G (max `ΣΔ/ε = 1,0` bei ε ≤ 1/100, p = 257). **Satz G hält.**

**(5).** Die Ersetzung `μ_k = a_kλ_k + b_k` skaliert nur Spalten und verschiebt Konstanten. Die Prüfspalten bleiben paarweise unabhängig. Die Randverteilung jeder Achse auf P ist gleichverteilt. Hält. Der Satz „(G) ist der Grund, dass kein Faktor p entsteht“ trifft zu.

**Satz S.**
- **(6):** `|T_{A=w}| ≥ |P_{A,w}|` (Blockierung im Schnitt) gibt `|T△P| ≤ 2|T∖P|`. Die Summe über v zerlegt die Differenz exakt, die Mittelung über `p^{|A|+|B|}` Paare gibt `(L_A+L_B)/Q`. Richtig.
- **Kette:** Kanten (I,w)–(J,v₀)–(I,w₀) koppeln die Achsen außerhalb von I∪J, Kanten (I,w)–(K,u₀)–(I,w₀) die Achsen in J. Da `D_S` über Achsen additiv und auf Teilmengen monoton ist (Kappung subadditiv), ist der Abstand auf `comp(I)` höchstens die Summe der vier Kanten, ohne Achsenfaktor. Mittel `100(4L_I+2L_J+2L_K)/Q = 200(2L_I+L_J+L_K)/Q`, eine Referenzwahl erreicht es.
- **Zusammenbau:** Mit (5) und `|P_{I,w}| = Q/p^{|I|}` entsteht genau (S).
- **Voraussetzung:** „vier freie Achsen je Paar“ ist nötig und reicht, denn G braucht zwei Eingaben und zwei Ausgaben auf dem Rest. Die Benennung auf I ist beliebig, weil I in den Schnitten fixiert ist.

**Satz S hält**, Konstante wie angegeben.

**Anschluss §2.** Mit |I| = 1 und J, K Einzelachsen ist `L′ := L_I^gem ≤ 401(L_I+L_J+L_K)`. V (r = 1) gibt `τ ≪ L′ + √p c`, falls `L′ ≤ p^{0,51}Q/p`, sonst `τ ≪ p^{0,49}L′ + √p c`. Also verlangt `M ≥ θpc` genau `L_I+L_J+L_K ≫_θ min(pc, p^{0,51}Q/p)`. Hält, unter V (das nach §1 hier hält).

### 5. Dot, Satz B (kürzer)

Monotonie `e_s ≤ e_m`: Die Einschränkung bleibt nichtentartet. Blöcke haben Größe 2 bis b, Blockpaare ≤ m. G ist auf Restriktionen mit ≥ 2 Eingaben anwendbar. Ein Transportschritt hat vier Fehlerterme, also ≤ 400e. Die Zwischenkontexte sind gleichverteilt. Danach folgt Astras Teleskop mit `ρ_N ≤ 4k²(1+800k)e`. Die tragenden Schritte halten. Die Konstanten sind nicht scharf, aber konsistent. Die quantitative Folge `e_m = o((m/p)³pc/Q)` folgt.

### 6. Dot, Satz T und seine Teile

**Satz K.**
- `2E_ij = Σ_{a≠0} n_i(a)n_j(a)` (Viererzählung), `Σ(r−1)_+ = |A_i||A_j| − |A_i+A_j| ≤ d_ij` wegen `|A| ≤ p`.
- (12) mit Cauchy–Schwarz über p² − 1 Vektoren.
- (13): Zwei reiche Teilmengen zum selben j schneiden sich in ≤ `n_j(z′−z) ≤ κ`.
- (14): Jedes ungeordnete Paar im Schnitt liefert zwei Darstellungen derselben Summe. Diese Darstellungspaare sind disjunkt, und `⌊r/2⌋ ≤ r − 1`.
- (15), (16): Doppelzählung der reichen Fasern, Faktor (p−1)/4.
- Asymptotik mit `t = ⌈p^{4/5}⌉`: alle drei Fehlerterme o(m), `κp/t² → 0`.

Hält.

**Satz R.**
- Die Richtungen sind verschieden und keine Ausgabeachse.
- `j ↦ α_i(j)` ist injektiv (Rest in zwei Richtungen).
- (18): Klammer `p(s−1) − p²/20 − 2D ≥ ps/2` für `D ≤ ps/20`, `s ≥ p/3`, p ≥ 13 (P7c).
- Zweite Stufe: (19) mit höchstens einem i, für das `R_e ∥ u_i`. Die Fakultätsmomente `Pr[b ≥ t] ≤ λ^t/t!` gelten nur für gleichverteilte Wörter. Dot zählt deshalb korrekt **Wörter** (≤ p² − 1 E-Punkte je Wort) und nicht E-Punkte.
- Erster Durchgang: `D = O(εp log p)`. Zweiter mit t = 6: Rest `O(p³ε⁵log⁶p) = o(1)` relativ zu Lp, gleichmäßig in ε. Endkonstante `8/(1/6 − 1/12) = 96`.

Hält.

**Satz H.** Zwei m_j-Teilmengen einer p-Geraden schneiden sich in ≥ `2m_j − p`. Der Verlust wird über `Σ(r−1)_+ ≤ d_ij` gegen den Vertreter gezählt, und verschiedene Klassen liegen auf disjunkten Geraden. Das gibt (21). Ein reicher Träger sieht von einem Außenpunkt ≥ `m_i + s − p − 1 ≥ ηp/3` reiche Fremdrichtungen. Hält.

**Löschlemma §9.1.** Wie Astra §5 mit gemeinsamer Matrix. Statt `pB ≤ 12L_Z` folgt sogar `≤ 8L_Z`. Hält.

**Lemma W.** `A_i + A_j` ist eine Vereinigung voller Geraden, also `D_{i,j} ≤ εp`. Ohne lange Gerade wäre die Paarzahl `O(p^{3/2}) + o(p²)`. Mit langer Gerade gilt `|A_i∖ℓ_i| ≤ 2(s₀+2)εp/t = O(√p)`. Danach Satz R auf alle N Träger und Rundung mit `|G∖P| ≤ QD/p`. Hält.

**Zusammenbau T.** K beschränkt die dünnen Träger auf o(√p). H und R lassen unter den mehrheitsreichen höchstens O(1) unvollständige Geraden. Dann greift W. Die Implikation hält.

**Was „separables Modell mit L = O(c)“ voraussetzt.**
- Ein Ausgabepaar und eine Identifikation **beider Ausgabesymbolmengen** mit F_p. Nur dort geht additive Struktur ein; die Eingabenamen sind gleichgültig, da die v_i beliebig sind.
- Einen Graphen G = Graph(F) mit `|T∖G| ≤ Cc`, gleichbedeutend `|G∖T| ≤ (C−1)c`. G muss nicht in T liegen.
- Im Fenster folgt `ε ≤ CK/p`.

**Korrektur der Reichweite (Klasse nichtleer, aber trivial).**
1. Unter den Voraussetzungen von T liefert der Beweis `p − o(√p)` volle Geraden. Danach zeigt W für **jeden** Träger eine Gerade mit `≥ (1−ε)p − 2K′√p` Punkten.
2. Ein dünner Träger (Parameter κ) hat auf jeder Geraden höchstens `1 + √(κ(p−1))` Punkte. Denn k Punkte auf einer Geraden mit Richtung u geben `Σ_{λ≠0} n(λu) ≥ k(k−1)` bei p − 1 Summanden. Für κ = o(√p) ist das o(p^{3/4}). Also gibt es für p ≥ p₀ **keinen** dünnen Träger. Die Alternative „dünn“ wird nie verwirklicht.
3. Folglich hat jedes T der Klasse ein affines MDS-Blatt P mit `|T∖P| ≤ L + QD/p = O_{K,C,η}(c)`. Umgekehrt liegt jedes T mit `|T∖P| ≤ C₂c` mit G = P in der Klasse: alle Träger sind Geraden, also mehrheitsreich, und `r_bad = 0`.
4. Die Vereinigung der Klassen über die Konstanten ist also genau `{T : min_P |T∖P| = O(c)}`. Dort ist `τ ≤ |T∖P| = O(c)` trivial.

Die Formulierungen „neuer unendlicher Bereich von (St\*)“ (Dot §0 Punkt 2, Tabelle, §9.3) und entsprechend in Nachtrag 353 sind daher zu ersetzen durch: **Starrheitssatz.** Ein separables Modell mit L = O(c) und o(√p) dicken Trägern erzwingt ein affines Blatt im Abstand O(c). Die brauchbare Form ist die Kontraposition, die Dot in §11 selbst angibt: Ein Gegenbeispiel im Fenster hat in **jedem** separablen Modell mit L = O(c) nicht o(√p) dicke Träger.

**Korollar (polynomiale Graphträger).** Nach Punkt 2 hat im Fenster für großes p kein Träger die Form einer nichtaffinen polynomialen Graph-Teilmenge vom Grad o(√p). Das Korollar ist richtig, aber leer bis auf den Fall „alle Träger Geraden“. P4 zeigt es konkret für p = 31, 61, 101 und Grad 2–6: höchstens Grad-viele Punkte auf einer Geraden, und nur 1–2 der p + 1 Geradenrichtungen erlauben mit dem Graphen `d_ij ≤ 2p`. W braucht `p − o(√p)` solche Richtungen.

### 7. Dot §4, Gegenproben (Plausibilität)

**§4.1:**
- Das Paar a, b existiert nach dem Schubfachprinzip (p − 2 ≥ 5 Werte, vier Klassen).
- h und h − id sind Permutationen, alle sechs Projektionen bijektiv.
- Das Pexider-Argument gegen Affin-Isotopie ist richtig.
- P7d rechnet die Heap-Abweichungen nach: 228/343 (p = 7), 3712/4913 (p = 17), wie bei Dot.

**§4.2:**
- α (Dreierzyklus auf F₂², Verdopplung auf Z_m) hat `α − id` invertierbar.
- Die Transversalen sind richtig gewählt.
- Die Prolongation ist die Standardkonstruktion.
- Die Schranke (8) habe ich nur auf Plausibilität gelesen.

Beide Proben betreffen Länge 4 und nicht Länge p, wie Dot selbst sagt. Die Proben in §7.2 (`repair.py`, `nearlines.py`) habe ich nicht nachgerechnet.

## Teil 2: Was sich ergibt (vermutet, ohne Beweis)

1. **A und S zusammen geben eine namenfreie Zweiblock-Bedingung.** Wendet man Astras §13 in jedem Schnitt mit dessen **eigener** Benennung an, so entstehen genau die lokal affin-isotopen Blätter, die Satz S als Eingang nimmt. Für drei disjunkte Einzelachsen I, J, K sei `D_A^eigen = Σ_w B(d_{X,w}+d_{Y,w})`, mit Ausgabepaar, Blockteilung (≥ p/4) und Benennung je Schnitt frei optimiert. Vermutet (nahezu direkt): Ein Gegenbeispiel im Fenster verlangt `D_I^eigen + D_J^eigen + D_K^eigen ≫_{θ,K} min(pc, p^{0,51}Q/p)`. Damit hängen Astras notwendige Bedingungen nicht mehr an einer vorgegebenen gemeinsamen Benennung.

2. **Der separable Rest ist eine Frage über paarweise fast pflasternde dicke Familien, und eine naive Rédei-Stabilität ist falsch.** Nach §6 bleibt für separable Modelle nur der Fall von nicht o(√p) dicken Trägern mit paarweise `d_ij ≤ εp² = O(p)`. Zwei dicke Treppen (zwei parallele Halbgeraden, höchstens `(p+3)/2` Punkte auf einer Geraden) pflastern einander bis auf `d = 2` (P5, p = 11 bis 19). Paarweise Stabilität („einer der beiden ist fast eine Gerade“) gilt also nicht. Eine gierige Suche über alle Treppen findet aber nur Familien mit höchstens 4 Gliedern bei `d_ij ≤ 2p` (P6, p = 11, 13; Untergrenze, keine Vollsuche). Vermutung: Eine Familie dicker Träger mit paarweise `d_ij ≤ Kp` hat Größe `O_{K,η}(1)`. Mit Satz T als `r_bad` folgte dann `τ = O(c)` für **jedes** T mit separablem Modell, L = O(c).

3. **Mit Punkt 2 reduziert sich (St\*) auf den Mischfehler.** Lemma M (nur überflogen, der Teleskopschritt ist plausibel) gibt einen Anker a mit `d(f, G_a) ≤ E_×` und damit ein separables Modell mit `L ≤ c + Q E_×`. Gilt Punkt 2, so folgt (St\*) aus einer Benennung mit `E_× = O(c/Q)`. Diese Bedingung ist sehr stark: Gemittelt über ≈ p²/2 Paare ist sie `ρ_ij ≍ c/(Qp²)`. Dots §4.2 zeigt, dass kleine lokale Defekte sie nicht erzwingen. Die offene Kernfrage ist damit klar umrissen: Erzwingt `M ≥ θpc` für jede Benennung `E_× ≫ c/Q`? Das wäre ein konkretes Rechenziel für kleine p.

## 5. Prüfskripte

`bash scripts/fernziel/gegenlese_lemma_z_transport_opus/run_all.sh` prüft `SHA256SUMS`, rechnet P1–P7 und vergleicht mit `referenz.txt`. Python 3.13.18, nur Standardbibliothek, feste Seeds, einfädig, 47 s auf Intel Xeon 2,10 GHz. Durchsatz `moves/sec` entfällt (keine Suche, kein CA-Lauf).

| Prüfung | Gegenstand | Ergebnis |
|---|---|---|
| P1 | Konzentrationsbehauptung Satz G, 1202 Fälle mit `0 < ζ ≤ 1/16`, auch sich aufhebende Abweichungen | max `Σα/ζ = 1,044` (≤ 4/3) |
| P2 | Satz G an affinen Blättern mit gestörter Benennung, p = 7, 11, 13, 257 | `D_all/ε ≤ 1,5` (≤ 100); bei ε ≤ 1/100 `ΣΔ/ε ≤ 1,0` (≤ 18) |
| P3 | Astra §12: `E[U(1−U)] ≥ (m/N)α(1−α)` und `d_m`-Schranke, exakt p = 3, N = 3, 4, alle m | alle 24 Fälle erfüllt |
| P4 | dünne Träger gegen W: κ, max. kollinear, Richtungen mit `d ≤ 2p`, p = 31, 61, 101, Grad 2–6 | κ = Grad − 1, kollinear ≤ Grad, 1–2 von p + 1 Richtungen |
| P5 | Treppenpaare, beide dick (≤ (p+3)/2 kollinear) | min `d = 2` für p = 11, 13, 17, 19 |
| P6 | gierige Familien dicker Treppen mit `d_ij ≤ Kp` | Größe 3 (K = 1), 4 (K = 2) bei p = 11, 13 |
| P7 | Exponenten §1, Schwelle `a < 1/800`, Klammer (18), Konstante 96, Dot §4.1 | Abstand 0,00267; alles erfüllt; 228/343, 3712/4913 |

Grenzen der Prüfungen: §1 (Stevens–de Zeeuw) und alle asymptotischen Schritte sind nur von Hand geprüft. P2 ist eine Positivkontrolle, kein Extremfall. P5 und P6 sind Sondierungen für Teil 2, keine Schranken.

## HANDOVER

```
branch: claude/affectionate-wozniak-mie9nc
commit: siehe PR (ein Commit auf main @ 4a6e7d8)
target: Gegenlese Lemma Z: Astra ALLGEMEIN2 (V, A, R, §13), Dot SYMBOLTRANSPORT (G, (5), S, B, T mit K, R, H, W)
live_record: unveraendert (kein Suchlauf auf CA-Zellen)
RUN_LOG (letzte 3, unveraendert): LEMMA-Z-HUERDE1-ALLE-P | LEMMA-Z-ALLGEMEIN2 | LEMMA-Z-SYMBOLTRANSPORT
gate_status: verifiers SHA256 3/3 ok, test_verifiers 23/23, git diff main -- verifiers/ leer
files: 1 Dokument + 10 Dateien unter scripts/fernziel/gegenlese_lemma_z_transport_opus/ neu
  / 0 geaendert / geschuetzte Pfade: leer
deviations: RUN_LOG, THEOREMS, STATUS, ANSAETZE nicht angefasst (Auftrag); Dot §10 und
  §7.2-Proben nur ueberflogen; §4.2 nur Plausibilitaet; Budget Rechnung 47 s, keine Repro-Laeufe
unverified: Stevens-de Zeeuw (Z) und alle asymptotischen Schritte nur Handpruefung;
  Teil 2 Punkte 1-3 Vermutungen; P5/P6 Sondierung, keine Schranke
result: alle geprueften Saetze halten; Korrektur: Satz T ist ein Starrheitssatz, seine
  Klasse ist bis auf Konstanten {T : |T \ P| = O(c) fuer ein affines MDS-Blatt P},
  kein neuer Bereich von (St*); Korollar polynomiale Graphtraeger im Fenster leer;
  V und A-Bereich p^-0,48 nur fuer astronomisch grosse p (Exponentenabstand 0,00267)
repro: bash scripts/fernziel/gegenlese_lemma_z_transport_opus/run_all.sh
  (referenz.txt sha256 492554307c62fd80c615a191a3a8634c5caa5f833c27727b6d6ec8d33ddfc5d7)
decision_question:
  A) V, A, R (Astra) und G, S, K, R, H, W, T (Dot) als B aufnehmen, T mit Geltungsbereich
     "Starrheit, Klasse = O(c)-nah an affinem Blatt"; Vorhersage: kein Einfluss auf Lemma Z
     ohne Approximationsschritt
  B) Teil 2 Punkt 2 (Groesse dicker Familien mit d_ij <= Kp) als naechster Auftrag;
     Vorhersage: bei O(1) ist der separable Fall von (St*) geschlossen
  C) Teil 2 Punkt 3 (E_x gegen M >= theta p c an kleinen p rechnen) als naechster Auftrag
```
