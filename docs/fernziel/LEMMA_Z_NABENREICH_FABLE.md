Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, nabenreicher Fall: Sättigung, Kappung, Reduktion auf den Fast-Code-Fall

23.12.2026 · Claude Code (Fable) · Lesestand `main @ 12cb4c0` (nach #713) · Theorieauftrag, keine Gegenlese, kein Lean. Ausgangspunkt: Naben-Dichotomie (Nr. 302), Nabenarmut (Nr. 303, 304, 306), N9/N10 (Nachtrag 218), Z2/N10′ (Nachtrag 223), Daszko-Transfer (Nachtrag 228). Prüfer: [`scripts/fernziel/lemma_z_nabenreich/`](../../scripts/fernziel/lemma_z_nabenreich/).

## Teil 1. Ergebnis und Urteil

**Lemma Z bleibt offen. Der nabenreiche Fall ist nicht ausgeschlossen. Er lässt sich aber auf eine kleinere Aussage zurückführen, und oberhalb der linearen Skala kosten Naben nachweislich Überschuss.**

1. Die Reduktion R′ braucht keine Nabenarmut. Sie braucht nur `Ω(B)` zeilendisjunkte Konfliktpaare an einem Ankerpaar. Fehlen die an drei disjunkten Ankerpaaren, so enthält das Array einen Code mit Mindestabstand 3 und `(1 − o(1))·q^q` Wörtern (N17). Übrig bleibt der **Fast-Code-Fall** (FC₀). Nabenarmut impliziert `¬`FC, umgekehrt nicht.
2. Naben oberhalb der linearen Skala sind gedeckelt (N15, N15b): Das Guthaben einer Zeile aus der Kugelbilanz sättigt je Achse. Mindestens `B/4` schwere Inzidenzen liegen an Zeilen mit `t(p) ≤ (2C + o(1))(q+2)`, und mindestens `B/4` Paare (Zeile, Achse) haben Achsengrad zwischen 1 und `4C + o(1)`. Unterhalb davon kosten Naben in dieser Zählung nichts.
3. Verlustfreie Naben sind Paarungen (N16): höchstens `(q+2)/2` schwere Flächen in paarweise disjunkten Richtungen. Dreierschnitte sehen sie nicht.
4. Negativbefund mit Relaxationslösung: Der `L_4`-Zeuge aus Nr. 314 liegt im Fenster (`d = (4+o(1))Q`) und ist in seiner Schnittstatistik maximal nabenreich. Nabenarmut folgt also aus keiner Zählung mit höchstens vier freien Spalten. Die neue Ungleichung (N-W) ist in Viererschnitt-Größen linear, gilt für jedes geradeneinfache Array und ist am Zeugen verletzt.
5. Der Fast-Code-Fall ist keine reine Codefrage. Fast perfekte Codes gibt es (Nr. 141). Für die einzige bekannte Familie, die Hamming-Fasern, ist die Ergänzung zu einem Fensterarray ausgeschlossen: Sie kostet mindestens `B(q−2)/(4(q+1))` Zusatzzeilen (N19). Bei `q = 3` ist dieselbe Schranke scharf: `CA(33; 3, 5, 3)` ist ein optimaler Code mit 18 Wörtern plus 15 Nabenzeilen in exakter Deckung.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **N14 (Guthaben):** `Σ_p g(p) = (q−1)B + (q²+q−1)d + H₀` mit `g(p) = Σ_{x∼p}(1 − 1/cov(x))`; `g(p) ≤ min(deg₂(p), (q+2)(q−1))` | hergeleitet; exakt nachgerechnet (8 Mengen, Brüche) | geradeneinfach, jedes `d` |
| **N15 (Sättigung):** `(q−1)·Σ_p e(p) + L₂ ≥ (q−1)B + (q²+q−1)d + H₀`, `e(p) = Σ_i D_i(p)/(D_i(p)+1)`. Mit `m₀ = 2θ(q−4)/C_S`: `Σ_p e(p) ≥ (1−θ)B` | hergeleitet; exakt nachgerechnet (je Zeile und in Summe, 19 Paare aus Menge und Schwelle) | geradeneinfach; zweite Zeile `q ≥ 5` |
| **N15a (Ankerfassung):** Es gibt ein Ankerpaar mit `Σ_p e^{alt}(p) ≥ (1−4/q)(1−θ)B` | hergeleitet (Mittelung) | wie N15 |
| **N15b (Kappung):** `Σ_{t(p) ≤ λ(q+2)} t(p) ≥ Σ_p e(p) − I_h/λ` für jedes `λ > 0`; im Fenster `≥ B/4` Inzidenzen an Zeilen mit `t(p) ≤ (4I_h/B)(q+2)` | hergeleitet; exakt nachgerechnet (76 Fälle) | geradeneinfach; Fensterfassung `θ = ½` |
| **N15c (Überschusspreis):** `J·d·m_*/(m_*−1) ≥ I_h = Σ_p e(p) + Λ`, `Λ = Σ_{p,i} D_i(D_i−1)/(2(D_i+1))` | hergeleitet | geradeneinfach |
| **N16 (Nabengraph):** `C(t,2) ≤ ((q+2)/4)·(A + t)` je Zeile, also `W ≤ ((q+2)/4)(W_adj + I_h)`; `A = 0` ⟹ Paarung, `t ≤ (q+2)/2`, `e = t` | hergeleitet; exakt nachgerechnet (36 125 Zeilenfälle) | jeder Graph auf `q+2` Ecken |
| **(N-W):** `Σ_p t(p)² ≤ 2(q+2)·I_h + 2J·(I_h − Ẽ)`, `Ẽ = [(q−1)B + (q²+q−1)d − L₂]/(q−1)` | hergeleitet; exakt nachgerechnet (19 Fälle) | geradeneinfach |
| Kreuzungen im Viererschnitt: `X ≤ min(k·m_*/(m_*−1), (k/(m_*−1))²)` je Schnitt und Paarung | hergeleitet, nicht gerechnet | geradeneinfach |
| Der `L_4`-Zeuge hat `I_h ≈ B`, `W ≈ q²B/4`; jede Realisierung dieser Schnittstatistik trüge fast alle schweren Inzidenzen an Zeilen mit `t(p) > q`; (N-W) ist für große `q` verletzt | Typen P und H aufgezählt (`q ≤ 11`); Gewichte aus Nr. 314 §3 gelesen; Auswertung in führender Ordnung, konservativ gerundet, rational für `q = 400, 10⁴, 10⁶` | Relaxation `L_4`; Nr. 314 ist selbst C |
| **N17 (Fast-Code-Dichotomie):** Für `c > 0`, `q² ≥ 2C/c`, drei disjunkte Ankerpaare: (i) ein Ankerpaar mit `Σ_λ M_λ ≥ cB`, dann `≥ cq²/4` Schichten mit `c_λ ≤ (4C/c)Q/q²`, `M_λ ≥ (c²/(8C))q²c_λ`; oder (ii) `S ⊇ K` mit Mindestabstand 3 und `\|K\| > \|S\| − 6cB` | hergeleitet (Nr. 302 Korollar 4 mit `μ = c`); Codeschritt exakt nachgerechnet (8 Mengen) | geradeneinfach, `q ≥ 4`, `d ≤ CQ` |
| **Folgerung R″:** (St) für alle `(K, κ)` und (FC₀) ⟹ Lemma Z für geradeneinfache Arrays. `t`-Nabenarmut ⟹ `¬`FC mit `ε < (1−4/q)/(16t)` | Folgerung aus N17 und Nr. 302 Satz 3 | geradeneinfach |
| **N18 (Gestalt im Fast-Code-Fall):** `S = K ⊔ R`, `\|R\| = U + d`; je Richtung höchstens `2d` Zeilen von `R` nicht allein in ihrer Fläche; jedes mehrfach gedeckte Wort hat höchstens einen `K`-Nachbarn; `Σ_{p∈R} f(p) ≥ J·U`; mindestens `U − (1−δ)d/δ` Zeilen von `R` haben `f(p) ≥ (1−δ)J` | hergeleitet; exakt nachgerechnet (8 Mengen, 139 967 Wörter) | (a), (d) für jedes blockierende `S ⊇ K`; (b), (c) geradeneinfach |
| **N19 (Löcher):** Für jedes Loch `p` eines Abstand-3-Codes `K ⊆ [q]^{q+2}` ist `f(p) = (q+2) + h(p)/2`. Hamming-Fasern: `f(p) ≤ 2q+2` für jedes Wort; jede blockierende Obermenge hat `d ≥ B(q−2)/(4(q+1))` | hergeleitet; vollständig nachgerechnet für `Q = 4, 5, 7` (alle Wörter, je zwei Fasern) | `q = Q − 1`, `Q` Primzahlpotenz; Identität feldfrei |
| `CA(33; 3, 5, 3)` enthält einen Code mit 18 Wörtern (`= A_3(5,3)`); die 15 übrigen Zeilen decken die 90 `K`-freien Flächen je genau einmal | exakt gerechnet (größte unabhängige Menge, Verzweigen und Beschränken) | ein Array, `q = 3` |
| Zählprofil „Code plus Paarungsnaben“ erfüllt alle Bilanzen erster Ordnung mit `C = 2/α` | Überschlag; kein Array, keine `L_4`-Lösung | — |
| (FC₀); `L_4` mit (N-W) noch von Ordnung `Q`? | offen | — |

Notation wie in Nr. 302 und Nachtrag 218: `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(n,2)`. `S ⊆ [q]^n` trifft jede Koordinaten-2-Fläche, ist geradeneinfach, `|S| = B + d`, `C_S = d/Q`, im Fenster `d ≤ CQ`. `m_F = |S ∩ F|`. Neu:

- `cov(x)` zählt die Zeilen im Abstand `≤ 1` von `x`. `H₀` ist die Zahl der Kugellöcher (`cov = 0`). `deg₂(p)` zählt die Zeilen im Abstand 2 von `p`. `x ∼ p` heißt Abstand 1.
- Schwelle `m₀ ≥ 1`: Eine Fläche heißt schwer, wenn `m_F > m₀`, leicht, wenn `2 ≤ m_F ≤ m₀`. `m_* = ⌊m₀⌋ + 1`. `L₂ = Σ_{F leicht} m_F(m_F − 1)`. Anders als in Nr. 302 laufen die Richtungen hier über alle `J` Spaltenpaare; die Ankerfassung steht in N15a.
- **Nabengraph** `Γ(p)` einer Zeile: Ecken sind die `n` Spalten, `ij` ist Kante, wenn die Fläche durch `p` in Richtung `{i,j}` schwer ist. `t(p)` ist die Kantenzahl, `D_i(p)` der Grad der Spalte `i` (Achsengrad), `A(p) = Σ_i C(D_i, 2)` die Zahl angrenzender Kantenpaare. `I_h = Σ_p t(p)`, `W = Σ_p C(t(p), 2) = W_adj + W_dis` (angrenzende und getrennte Paare schwerer Flächen an einer Zeile; `W` wie in Nr. 303, 304).
- `e(p) = Σ_i D_i(p)/(D_i(p)+1)` ist die **gesättigte Inzidenz**. Es ist `e ≤ t`, mit Gleichheit genau für Paarungen.
- `G_{uv}` ist der Konfliktgraph zum Ankerpaar `{u,v}` (gleiches Ankerlabel, alter Abstand 2), `Σ_λ M_λ` seine Matchingzahl wie in Nr. 285.
- Für einen Code `K` mit Mindestabstand 3: `U = B − |K|`. Eine Richtung `{i,j}` heißt **`K`-frei an `p`**, wenn die Fläche durch `p` kein Wort von `K` enthält. `f(p)` zählt die `K`-freien Richtungen. Ein **Loch von `K`** ist ein Wort im Abstand `≥ 2` von `K`, `h(p)` die Zahl der Löcher unter den Nachbarn von `p`.

### 1. Guthaben und Sättigung

**Satz N14.** Für `p ∈ S` sei `g(p) = Σ_{x∼p} (1 − 1/cov(x))`. Dann

`Σ_{p∈S} g(p) = (q−1)B + (q²+q−1)d + H₀`, `g(p) ≤ min(deg₂(p), (q+2)(q−1))`.

*Beweis.* `Σ_x cov(x) = |S|(q²+q−1)`, also `Σ_{cov≥1}(cov − 1) = (q−1)B + (q²+q−1)d + H₀`. Geradeneinfach ist `cov = 1` auf `S`, und ein Wort außerhalb von `S` mit `cov ≥ 1` hat genau `cov` Nachbarn in `S`; es verteilt `cov − 1` gleichmäßig auf sie. Für `x = p + (a − p_i)e_i` ist `cov(x) − 1 = r(p,i,a)` die Zahl der Zeilen im Abstand 2 von `p` mit `i`-Koordinate `a`. `r/(r+1) ≤ r/2`, und `Σ_{i,a} r = 2·deg₂(p)`. ∎

- Das ist die Kugelbilanz (Nr. 302 Satz 1, Lochbilanz Nr. 306), je Zeile gebucht. Jede Zeile braucht im Mittel Guthaben `q − 1` und kann höchstens `(q+2)(q−1)` halten. Daraus folgt wieder die Kugelpackungsschranke (Nr. 283, Lemma 5a).
- Exakt ist auch `d·(q³+q²+2)/2 = (q−1)B + H₀ + W_c + G` mit `W_c = Σ_x C(cov(x)−1, 2)` und `G = Σ_F (q − m_F)(m_F − 1)`. Das ist Nr. 306 mit `2n₂ = qJd − G`. Das Fenster heißt: Löcher, Mehrfachdeckung und Lücken in den Flächen sind zusammen `O(qB)`.

**Satz N15 (Sättigung).** Für jede Schwelle `m₀ ≥ 1` gilt je Zeile `g(p) ≤ ℓ(p) + (q−1)·e(p)`, mit `ℓ(p) = Σ_{F∋p leicht}(m_F − 1)`. Also

`(q−1)·Σ_p e(p) + L₂ ≥ (q−1)B + (q²+q−1)d + H₀`.

Für `q ≥ 5`, `0 < θ < 1` und `m₀ = 2θ(q−4)/C_S` ist `Σ_p e(p) ≥ (1−θ)B`.

*Beweis.* Zerlege `r(p,i,a) = r^l + r^h` nach leichten und schweren Flächen. Jede Fläche durch `p` in einer Richtung `{i,j}` ist eine Teilpermutation und hat höchstens eine Zeile mit `i`-Koordinate `a`; also `r^h(p,i,a) ≤ D_i(p)`. `ψ(r) = r/(r+1)` ist konkav mit `ψ(0) = 0`, also subadditiv: `ψ(r) ≤ r^l/2 + D_i/(D_i+1)`. Summe über die `q − 1` Werte `a` und die Achsen `i`; `Σ_{i,a} r^l = 2ℓ(p)`, `Σ_p ℓ(p) = L₂`. Zur Schwelle: `L₂ ≤ m₀·J·d`, und `(q−4)(q+1)(q+2) ≤ (q−1)q²` gibt `m₀Jd ≤ θ(q−1)B`. ∎

- Mit `θ = ½` ist `m₀ = (q−4)/C_S` die Schwelle aus Nr. 302. Wegen `e ≤ t` verschärft N15 den Satz 2 dort: Nicht nur `I_h ≥ B/2`, sondern die je Achse gesättigten Inzidenzen summieren sich zu `B/2`.
- Mechanismus: An einer Achse `i` durch `p` liegen nur `q − 1` Nachbarwörter. Die erste schwere Fläche an dieser Achse bringt je Nachbar höchstens `½`, alle weiteren zusammen höchstens noch einmal `½`.

**N15a (Ankerfassung).** Für ein Ankerpaar `{u,v}` sei `e^{alt}(p)` wie `e(p)`, gebildet im Graphen `Γ(p) − {u,v}`. Im Mittel über die Ankerpaare ist `e^{alt}(p) ≥ (C(q,2)/J)·e(p)`. Es gibt also ein Ankerpaar mit `Σ_p e^{alt}(p) ≥ (1−4/q)(1−θ)B`.

*Beweis.* Eine Spalte `i` mit Grad `D ≥ 1` bleibt mit Wahrscheinlichkeit `1 − 2/n` alt und verliert dann im Mittel den Anteil `2/(n−1)` ihrer Nachbarn. `D′/(D′+1) ≥ D′/(D+1)`. ∎

**N15b (Kappung).** Für jedes `λ > 0` ist `Σ_{t(p) ≤ λn} t(p) ≥ Σ_p e(p) − I_h/λ`. Im Fenster mit `θ = ½`: Mindestens `B/4` schwere Inzidenzen liegen an Zeilen mit `t(p) ≤ (4I_h/B)(q+2)`, und `4I_h/B ≤ 2C·m_*/(m_*−1)·(1+4/q)`. Ebenso haben mindestens `B/4` Paare `(p, i)` einen Achsengrad `1 ≤ D_i(p) ≤ 8I_h/B`.

*Beweis.* `e(p) ≤ n`. Für `t(p) > λn` ist `e(p) < t(p)/λ`. Also `Σ_{t ≤ λn} t ≥ Σ_{t ≤ λn} e ≥ Σe − I_h/λ`. `I_h ≤ J·d·m_*/(m_*−1)` ist die Zählung aus Nr. 303 §2. Für die Achsengrade: Paare mit `D_i > Δ` gibt es höchstens `2I_h/Δ`, jedes trägt weniger als 1 zu `Σe` bei. ∎

- Lesart: Für `t = λ(q+2)` mit `λ ≥ 2C + o(1)` ist jedes geradeneinfache Fensterarray nabenarm in der abgeschwächten Fassung „mindestens `B/4` Inzidenzen außerhalb der Naben“. Nr. 304 hatte das nur bedingt (`η = o(1/q)`). Für die Matchingschranke aus Nr. 302 Satz 3 reicht das nicht: Bei `t ~ q` ist `|W′|` kleiner als die Zahl schwerer Flächen.
- Naben leben damit zwischen `ω(1)` und `O(Cq)`, und ihre Graphen haben in einem festen Anteil beschränkte Achsengrade. Sternnaben (eine Achse mit vielen schweren Flächen) tragen höchstens die Hälfte ihres Nennwerts, Cliquen der Größe `D+1` nur den Anteil `2/(D+1)`.

**N15c (Überschusspreis).** `I_h = Σ_p e(p) + Λ` mit `Λ = Σ_{p,i} D_i(D_i−1)/(2(D_i+1)) ≥ 0`, also

`d ≥ (1 − 1/m_*)·((1−θ)B + Λ)/J`.

- `Λ` ist die Inzidenz über der Sättigung. Sie kostet Überschuss eins zu eins in Einheiten `B/J ≈ 2Q`. Haben alle Nabengraphen nur Achsengrade 0 und `D`, so folgt `C ≥ (1−θ)(D+1)·(1−o(1))`.
- Für Paarungen ist `Λ = 0`. Das ist die Antwort auf „kosten Naben Überschuss“: ja, sobald sich schwere Flächen an einer Achse häufen; nein, solange die Richtungen disjunkt bleiben.

### 2. Der Nabengraph und was Schnitte sehen

**Satz N16.** Für jeden Graphen auf `n` Ecken mit `t` Kanten und `A` angrenzenden Kantenpaaren ist `C(t,2) ≤ (n/4)(A + t)`. Also `W ≤ ((q+2)/4)·(W_adj + I_h)`. Ist `A = 0`, so ist der Graph eine Paarung, `t ≤ n/2` und `e = t`.

*Beweis.* Jensen: `A ≥ n·C(2t/n, 2) = 2t²/n − t`. Also `(n/4)(A + t) ≥ t²/2 ≥ C(t,2)`. ∎

- `W_adj` ist eine Größe der Dreierschnitte, `W_dis` eine der Viererschnitte. Jedes Paar von Richtungen liegt in vier Spalten: `Σ_p t(p)² = I_h + 2W` ist durch die Viererschnitt-Statistik bestimmt.
- Gleichheit bei regulären Graphen. Für Paarungsnaben mit `t = n/2` ist `W_adj = 0` und `W = (n/4)I_h`. Sie sind für jede Zählung auf Dreierschnitten unsichtbar, auch für die Schnittkappen aus Nr. 304 §3.

**(N-W).** Aus N15 und `e(p) ≤ min(t(p), n)`:

`Σ_p t(p)² ≤ 2n·I_h + 2J·Σ_p (t(p) − n)₊ ≤ 2n·I_h + 2J·(I_h − Ẽ)`, `Ẽ = [(q−1)B + (q²+q−1)d − L₂]/(q−1)`.

*Beweis.* Für `t ≤ 2n` ist `t² ≤ 2nt`. Für `t > 2n` ist `t² ≤ Jt ≤ 2J(t − n)`. `Σ(t − n)₊ = I_h − Σ min(t,n) ≤ I_h − Σe ≤ I_h − Ẽ`. ∎

Alle Größen in (N-W) sind Viererschnitt-Statistiken (Flächengrößen und Paare schwerer Flächen an einem Punkt). Die Ungleichung selbst folgt nicht aus ihnen: N15 koppelt alle `n` Achsen an einer Zeile.

**Kreuzungen im Viererschnitt.** Ein Viererschnitt `σ` habe Überschuss `k`. Für eine Paarung `e | f` seiner vier Spalten sei `X` die Zahl der Zeilen in `σ`, deren `e`-Fläche und `f`-Fläche beide schwer sind. Dann `X ≤ min(k·m_*/(m_*−1), (k/(m_*−1))²)`.

*Beweis.* `σ` enthält höchstens `k/(m_*−1)` schwere Flächen je Richtung, zusammen mit höchstens `k·m_*/(m_*−1)` Zeilen. Eine `e`-Fläche und eine `f`-Fläche in `σ` treffen sich in einem Wort. ∎

- Jede Kreuzung kostet mindestens eine Einheit Viererschnitt-Überschuss, und Schnitte mit `k < m_*²` sind ineffizient. Paarungsnaben brauchen Viererschnitte mit `k = Ω(q²/C²)`: die schweren Viererschnitte aus Zweig (b) von N10.
- Das Budget schließt sie nicht aus. Paarungsnaben mit `t = n/2` an `2B/q` Zeilen brauchen `≈ qB/4` Kreuzungen; verfügbar ist `Σ_σ k_σ = C(n,4)·d ≈ Cq²B/24`. Es genügt der Anteil `O(1/q)`.
- Der Typ P aus Nr. 314 ist genau ein solcher Schnitt: `2q²` Kreuzungen bei Überschuss `q² − q`.

### 3. Der `L_4`-Zeuge ist nabenreich

Der Zeuge aus Nr. 314 mischt die Schnitttypen O, P, D, H mit Gewichten `x = a/q²` (P), `y ≈ x/3` (D), `z = xr/((n − r − 3)q²)` (H), `a = 3 + 12/r`, `r = ⌊√q⌋`. Seine Flächen haben 1, 2 oder `q` Zeilen. Schwer sind für jede Schwelle `2 ≤ m₀ < q` genau die vollen Flächen.

- Typ P (`(a,a,b,b)` und `(a,b,a,b)`): `2q² − q` Punkte, `4q` volle Flächen, `2(q²−q)` Zweierflächen, `2q²` getrennte und `4q` angrenzende Paare voller Flächen an einem Punkt. Typ H: `q³` Punkte, alle `6q²` Flächen voll, `3q³` getrennte und `12q³` angrenzende Paare. Aufgezählt für `q ≤ 11` bzw. `q ≤ 7`.
- Daraus in Einheiten von `B`: `I_h = Jq·(2x/(3q) + z) = a/3 + O(1/q)`, `W_dis = C(n,4)·(2x + 3zq)`, also `Σ_p t² = I_h + 2W ≈ q²/2`.
- Für jedes Array ist `Σ_{t(p) > T} t(p) ≥ (Σt² − T·I_h)/J`. Mit den Zahlen des Zeugen und `T = q` ist das mehr als `0,98·I_h` ab `q = 400`. Jede Realisierung dieser Schnittstatistik wäre für jedes `t ≤ q` nicht `t`-nabenarm. Die Ankerfassung ist dieselbe Rechnung mit `q` statt `n` Spalten.
- (N-W) ist am Zeugen verletzt: links `≈ 0,5·q²B`, rechts `≈ 4q^{3/2}B`. Der Prüfer rechnet konservativ (`y = x/2`, alle Flächen von D als Zweierflächen, Term mit `d` weggelassen): verletzt für `q = 400, 10⁴, 10⁶`.

**Folgerungen.**

1. Nabenarmut, auch in der Form `W = O_C(B)` aus Nr. 303 oder `W = o(qB)` aus Nr. 304, folgt aus keiner Menge von Bedingungen, die `L_4` enthält. Das gilt insbesondere für jede Zählung mit höchstens vier freien Spalten.
2. (N-W) ist ein gültiger Schnitt, den `L_4` nicht enthält. Ob `L_4` mit (N-W) weiter eine Lösung der Ordnung `Q` hat, ist offen. Das Zählprofil in §6 spricht dafür: Es erfüllt (N-W) mit `W = (n/4)I_h`.
3. Der Zeuge ist auch aus einem zweiten Grund keine Statistik eines Arrays: An einer Zeile, an der jeder Viererschnitt vom Typ O, D, P oder H ist, induziert `Γ(p)` auf vier Spalten nur den leeren Graphen, zwei disjunkte Kanten, einen Viererkreis (Diagonalpunkte von P) oder `K₄`. Ein Graph auf mindestens fünf Ecken mit dieser Eigenschaft ist leer oder vollständig (für fünf Ecken aufgezählt). Das ist eine Kopplung über fünf Spalten.

### 4. Reduktion auf den Fast-Code-Fall

**Satz N17.** Sei `q ≥ 4`, `S` geradeneinfach mit `d ≤ CQ`, `c > 0` mit `q² ≥ 2C/c`, und `P₁, P₂, P₃` drei paarweise disjunkte Ankerpaare. Dann gilt eine der beiden Aussagen.

(i) Für ein `P_k` ist `Σ_λ M_λ ≥ cB`. Dann haben mindestens `cq²/4` Schichten dieses Ankerpaars `cQ/q² ≤ c_λ ≤ (4C/c)·Q/q²` und `M_λ ≥ cQ/2 ≥ (c²/(8C))·q²c_λ`.

(ii) `S` enthält einen Code `K` mit Mindestabstand 3 und `|K| > |S| − 6cB ≥ (1 − 6c)·q^q`.

*Beweis.* Jede Richtung `{i,j}` ist zu einem der drei Ankerpaare disjunkt. Der Graph aller Zeilenpaare im Abstand 2 ist also die Vereinigung der drei `G_{P_k}`. Gilt (i) für kein `k`, so haben die Endpunkte je eines größten Matchings zusammen weniger als `6cB` Zeilen und treffen jede Kante. Der Rest hat keine zwei Zeilen im Abstand 2, und Abstand 1 kommt nicht vor. Zu (i): Beweis von Nr. 302 Korollar 4 mit `μ = c`; er benutzt nur `Σ_λ M_λ ≥ μq²Q`, `M_λ ≤ (Q + c_λ)/2` und `μq² ≥ 2C`. ∎

> **(FC₀)** Zu jedem `C` gibt es `ε > 0` und `q₀`, sodass für `q ≥ q₀` kein geradeneinfaches blockierendes `S ⊆ [q]^{q+2}` mit `d ≤ CQ` einen Code mit Mindestabstand 3 und mindestens `(1−ε)q^q` Wörtern enthält.

**Folgerung R″.** Gilt (St) aus Nr. 302 für jedes Paar `(K, κ)` und gilt (FC₀), so gibt es für große `q` kein geradeneinfaches Array mit `d ≤ CQ`.

*Beweis.* N17 mit `c = ε/6`. Fall (ii) widerspricht (FC₀), Fall (i) widerspricht (St) mit `K = 4C/c`, `κ = c²/(8C)`. ∎

- **Nabenarmut wird nicht gebraucht.** Sie ist hinreichend für `¬`FC: Ein `t`-nabenarmes Array hat nach Nr. 302 Satz 3 an einem Ankerpaar `(1−4/q)B/(16t)` disjunkte Konfliktpaare, und ein Code enthält aus jedem Paar höchstens eine Zeile. Also `|K| ≤ |S| − (1−4/q)B/(16t)`.
- Die Umkehrung gilt nicht. Ein nabenreiches Array mit `Ω(B)` disjunkten Konfliktpaaren fällt unter (i). Der nabenreiche Fall zerfällt: harmlos für R″, oder Fast-Code-Fall.
- (FC₀) ist keine Codeaussage. `A_q(q+2,3) ≥ q^{q+2}/(q+1)²` auf der Folge `q = Q − 1` (Nr. 141), also gibt es Codes mit `(1 − 2/q)q^q` Wörtern. Gebraucht wird die Ergänzbarkeit zu einer blockierenden Menge mit `CQ` Zeilen Überschuss.
- Verwandt: Nr. 138 (alle Kerne als ein Code) und (P0) aus Nr. 303. N17 dreht die Richtung um: nicht „Kerne bilden einen Code“, sondern „ohne großen Code greift R′“.

**Satz N18 (Gestalt).** Sei `K ⊆ S` ein Code mit Mindestabstand 3, `R = S ∖ K`, `U = B − |K|`. Dann:

(a) `K` belegt je Richtung genau `|K|` Flächen. `|R| = U + d`, und je Richtung sind höchstens `2d` Zeilen von `R` nicht die einzige Zeile ihrer Fläche.

(b) Jedes Wort mit `cov ≥ 2` hat höchstens einen Nachbarn in `K`. Also `|R|·(q+2)(q−1) ≥ (q−1)B + (q²+q−1)d + H₀`.

(c) Jede Fläche mit `m_F ≥ 2` enthält höchstens eine Zeile aus `K`. Die schweren Inzidenzen an `R` sind mindestens `I_h(1 − 1/m_*)`.

(d) `Σ_{p∈R} f(p) ≥ J·U`. Für `0 < δ ≤ 1` haben mindestens `U − (1−δ)d/δ` Zeilen von `R` mindestens `(1−δ)J` `K`-freie Richtungen.

*Beweis.* (a) Zwei Wörter von `K` liegen in keiner gemeinsamen Fläche. Die Überschussbilanz `d = Σ_F(m_F − 1)` je Richtung zählt jede Zeile von `R` in einer von `K` belegten Fläche einmal und jede Fläche ohne `K` mit `r` Zeilen `(r−1)`-mal. (b) Zwei `K`-Nachbarn eines Worts hätten Abstand `≤ 2`. Dann N14. (c) wie (a). (d) Jede der `J·U` `K`-freien Flächen enthält eine Zeile von `R`. Mit `|R_δ|` der Zahl der Zeilen mit `f ≥ (1−δ)J`: `J|R_δ| + (1−δ)J(|R| − |R_δ|) ≥ JU`. ∎

- Im Fast-Code-Fall mit `U = εB` trägt `R` fast alle schweren Inzidenzen, im Mittel `(1−θ)/ε` je Zeile: Das ist Nabenreichtum mit Naben der Größe `≥ 1/ε`, nach N15b höchstens `O(Cq)`.
- (d) sagt, was `K` leisten muss: Es gibt `U − O(d)` Wörter außerhalb von `K`, an denen fast alle Richtungen `K`-frei sind, und diese Wörter decken die `K`-freien Flächen fast genau einmal. `K` ist dann weit von maximal, und seine Ergänzungswörter stehen miteinander in Konflikt, mit `K` fast nicht.

### 5. Löcher, Hamming-Fasern und `q = 3`

**Satz N19.** (a) Sei `K ⊆ [q]^{q+2}` ein Code mit Mindestabstand 3 und `p` ein Loch von `K`. Dann `f(p) = (q+2) + h(p)/2`.

(b) Sei `Q` eine Primzahlpotenz, `q = Q − 1`, `n = Q + 1`, `H` die Prüfabbildung des Hamming-Codes `[Q+1, Q−1, 3]_Q` und `K_s = {x ∈ (F_Q^*)^n : Hx = s}`. Dann ist `f(p) ≤ 2q + 2` für jedes Wort `p ∉ K_s`. Jede blockierende Menge `S ⊇ K_s` in `(F_Q^*)^n` hat `|S| − B ≥ U·((q+2)/4 − 1) ≥ B(q−2)/(4(q+1))`.

*Beweis.* (a) Ein Nachbar `x` von `p` ist ein Loch oder hat genau ein Wort von `K` im Abstand 1; dieses hat Abstand 2 von `p`. Ein Wort von `K` im Abstand 2 von `p` ist Nachbar von genau zwei Nachbarn von `p`. Also liegen `(n(q−1) − h(p))/2` Wörter von `K` im Abstand 2 von `p`, je eines in einer eigenen Richtung, und genau diese Richtungen sind nicht `K`-frei. `J − n(q−1)/2 = n`.

(b) Sei `Hp = σ ≠ s`. Die Spalten von `H` vertreten alle `Q + 1` Punkte der projektiven Geraden, also `s − σ = c·h_k` mit eindeutigem `k` und `c ≠ 0`. Für `{i,j} ∌ k` ist `c·h_k = A·h_i + B·h_j` mit `A, B ≠ 0`, und die Fläche durch `p` ist genau dann `K_s`-frei, wenn `p_i = −A` oder `p_j = −B`. `p_i = −A` heißt: `c·h_k + p_i·h_i` ist parallel zu `h_j`. Der Vektor `c·h_k + p_i·h_i` hat nur eine Richtung `g(i)`. Also sind höchstens die `n − 1` Paare `{i, g(i)}` frei. Für `{k, j}` ist die Fläche genau dann frei, wenn `p_k = −c`; das sind höchstens `n − 1` weitere. Mit N18 (d): `|R| ≥ J·U/(2q+2)`, und `U ≥ B/(q+1)` nach Lemma 5a (Nr. 139). ∎

- Die Hamming-Fasern sind die einzige im Register bekannte Familie von Fast-Codes (Nr. 141). Für sie ist (FC₀) wahr, mit Abstand: Eine Ergänzung kostet `(¼ − o(1))B` Zeilen statt `O(Q)`. Ihre Löcher haben Lochgrad höchstens `2q` von `(q+2)(q−1)` möglichen.
- N18 (d) allein entscheidet (FC₀) nicht. Entfernt man aus einem Code alle Wörter einer Scheibe `x_1 = 0`, so sind dort fast alle Wörter Löcher mit Lochgrad `≈ q²`. Die Scheibe lässt sich für Primzahlpotenzen `q` durch einen MDS-Code der Länge `q+1` exakt decken. Das Hindernis sitzt dann in den Richtungen `{1, j}` und ist das der Netzrückzüge (N6, N7).
- **`q = 3`.** `CA(33; 3, 5, 3)` enthält einen Code mit 18 Wörtern, und `A_3(5,3) = 18`. Hier ist `U = 9`, `d = 6 = 2Q`, `|R| = 15`. Jede der 15 Zeilen von `R` hat `f = 6`, und `Σf = 90 = J·U`: `R` deckt die `K`-freien Flächen je genau einmal. Die Faser `K_0` für `Q = 4` hat ebenfalls 18 Wörter und `max f = 6`; N18 (d) gibt für sie `|R| ≥ 15`, also genau 33. Das Optimum bei `q = 3` hat die Gestalt des Fast-Code-Falls. Ob der Code in `CA(33)` zu `K_0` äquivalent ist, ist nicht geprüft.
- Bei `q = 3` gibt die Deckungsschranke mit dem tatsächlichen `max f = 6` genau `d ≥ 6 = 2Q`. Der Faktor `J/max f` wächst linear in `q`. Der Fall `q = 3` ist ein Datenpunkt, kein Hinweis auf große `q`.

### 6. Zählprofil der nabenreichen Welt

Überschlag in erster Ordnung, kein Array und keine `L_4`-Lösung. `S = K ⊔ H`:

- `K` ist ein Code mit Mindestabstand 3 und `≈ B(1 − 2/q)` Wörtern ohne Konflikte.
- `H` hat `≈ 2B/q` Zeilen. Jede hat einen Nabengraphen vom Grad `D ≈ 1/α` mit Flächen der Größe `αq`, und die Flächen an einer Achse benutzen disjunkte Koordinatenwerte. Dann ist `cov = 2` an jedem Nachbarn einer Nabe, `W_c = 0`.
- Mit `H₀ = 0` gibt die Fensterbilanz `d = (q−1)B/(J·αq − q² − q + 1)`, also `C = 2/α + o(1)`. Für `α = 1` sind die Naben Paarungen mit `t = (q+2)/2`, und `C = 2`: Das Profil erreicht die Schranke erster Ordnung `d ≥ (2 − o(1))Q` genau.
- Das Profil erfüllt N14, N15, N16, (N-W), die Überschussbilanz, Nr. 283 und die Kreuzungsschranke. Je Schicht ist `M_λ ≈ qc_λ/C`: Das ist die Grenze von Nr. 285, an der die Kette seit Nr. 292 steht, und (St) ist dort trivial erfüllt.
- Für `q = 3` ist `CA(33)` eine Fassung dieses Profils (`H₀ = 0`, `W_c = 0`, `C = 2`; `n = 5` ist ungerade, die Flächen sind nicht voll).

Der Extremfall der Schranke erster Ordnung ist also selbst nabenreich. Wer die Konstante 2 verbessern will, muss dieses Profil ausschließen.

### 7. Kopplung zwischen Schnitten

Die bewiesenen Sätze brauchen keine Kopplung zwischen verschiedenen Schnitten. Sie benutzen eine Kopplung am Stern einer Zeile: alle `n` Achsen (N15) bzw. alle `J` Richtungen (N18 d) an einem Wort.

Für den Rest würde eine Aussage der folgenden Form genügen. Ich habe sie nicht entwickelt und kenne keinen Beweisansatz.

> **(SK)** Sei `K ⊆ [q]^{q+2}` ein Code mit Mindestabstand 3 und `|K| ≥ (1−ε)q^q`, und sei `R` eine Menge von Wörtern, die jede `K`-freie Fläche trifft. Dann ist die Summe der Viererschnitt-Überschüsse von `K ∪ R` mindestens `ω(q⁴Q)`.

Wegen `Σ_σ k_σ = C(n,4)·d` ist das `d = ω(Q)`. Hinreichend wäre eine untere Schranke für den Überschuss eines Viererschnitts, der eine schwere Fläche aus `R` enthält, in Abhängigkeit davon, wie viele seiner Flächen `K`-frei sind. Die Form ist also „Schnitt gegen Packung“, nicht „Schnitt gegen Schnitt“. Eine reine Kopplung zweier Viererschnitte über eine gemeinsame Fläche sieht Paarungsnaben, schließt sie aber nach §2 aus Budgetgründen nicht aus.

### 8. Rechnungen

[`check.py`](../../scripts/fernziel/lemma_z_nabenreich/check.py), Ausgabe [`output.txt`](../../scripts/fernziel/lemma_z_nabenreich/output.txt). Ganze Zahlen und Brüche; Gleitkomma nur bei den angezeigten Quotienten.

- **Teil A.** Acht geradeneinfache blockierende Mengen: `CA(33)`, `CA(35)`, `CA(45)` plus und minus (`q = 3`), `CA(4250; 5, 7, 5)`, drei ausgedünnte Paritätsmengen (`q = 3, 4, 5`, fester Seed). Sechs weitere vorhandene Arrays sind nicht geradeneinfach und werden übersprungen. Geprüft: N14, die Fensterbilanz, N15 je Zeile und in Summe für alle Schwellen aus `{1, 2, q−1, ⌊(q−4)/C_S⌋}`, N15b für vier `λ`, N16 je Zeile, (N-W), der Codeschritt von N17 mit gierig gebildeten maximalen Matchings, N18 (a) bis (d). Für die Mengen mit `q = 3` zusätzlich der größte Teilcode exakt.
- **Teil B.** Hamming-Fasern für `Q = 4, 5, 7` (`q = 3, 4, 6`), je alle `q^{q+2}` Wörter und zwei Fasern: Zerlegung, Mindestabstand, `U` freie Flächen je Richtung, `f(p) ≤ 2q+2`, Lochidentität N19 (a), Lochgrad `≤ 2q`, Untergrenze für die Ergänzung.
- **Teil C.** Typen P und H aufgezählt; Graphen auf fünf Ecken aufgezählt; (N-W) am Zeugen rational ausgewertet.

Zusammen 189 399 Einzelkontrollen, keine schlägt fehl.

| Menge | `d/Q` | `m₀` | `I_h/B` | `Σe/B` | `Λ/B` | max `t` |
|---|---:|---:|---:|---:|---:|---:|
| `CA(33; 3, 5, 3)` | 2 | 1 | 4,444 | 2,963 | 1,481 | 4 |
| `CA(35; 3, 5, 3)` | 2,67 | 1 | 5,889 | 3,595 | 2,294 | 8 |
| `CA(4250; 5, 7, 5)` | 9 | 1 | 13,280 | 6,216 | 7,064 | 16 |
| `CA(4250; 5, 7, 5)` | 9 | 2 | 5,360 | 2,806 | 2,554 | 12 |
| ausgedünnt, `q = 5`, `N = 7128` | 32,02 | 2 | 28,223 | 12,155 | 16,068 | 19 |

| Faser | `q` | `\|K\|` | `\|K\|/B` | max `f` | `J` | Zeilen jeder Ergänzung `≥` | `d/B ≥` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Q = 4`, `s = 0` | 3 | 18 | 0,667 | 6 | 10 | 15 | 0,222 |
| `Q = 5`, `s ≠ 0` | 4 | 164 | 0,641 | 10 | 15 | 138 | 0,180 |
| `Q = 7`, `s ≠ 0` | 6 | 34 278 | 0,735 | 14 | 28 | 24 756 | 0,265 |

- Kein Array liegt im Fenster. Teil A prüft die Sätze, nicht die Asymptotik. In allen Mengen außer `CA(33)` sind die gierig gefundenen Codes klein; die vorhandenen Arrays für `q ≥ 4` sind weit vom Fast-Code-Fall.
- Die Zeile `Q = 4`, `s = 0` ist der Fall aus §5: `18 + 15 = 33`.

Python 3.13.18, NumPy 2.5.3, Intel Xeon 2,10 GHz, ein Prozess, Seed `20261223 + q` für die ausgedünnten Mengen. Laufzeit 5 s, Ausgabe bytegleich wiederholt. Kein Suchlauf nach einem Tabellenarray.

```bash
cd scripts/fernziel/lemma_z_nabenreich
./run_all.sh
```

### 9. Urteil

**Zur Frage.** Ausschließen: nein. Der nabenreiche Fall ist mit allen Bilanzen erster Ordnung verträglich, er ist der Extremfall der Schranke `C ≥ 2`, und eine Relaxationslösung im Fenster (der `L_4`-Zeuge) ist nabenreich. Auf anderem Weg erfüllt: teilweise. Naben mit `t(p)` über `(2C+o(1))q` tragen höchstens einen festen Anteil, und Inzidenz über der Achsensättigung kostet Überschuss eins zu eins (N15b, N15c). Für Paarungsnaben linearer Größe gibt es keinen Preis.

**Die Reduktion.** Nabenarmut ist als Voraussetzung von R′ durch `¬`FC ersetzbar. Zu zeigen bleibt neben (St): Ein geradeneinfaches Fensterarray enthält keinen Code mit Mindestabstand 3 und `(1−ε)q^q` Wörtern. Für die bekannte Familie fast perfekter Codes ist das bewiesen (N19).

**Die Familie.** Negativ: `L_4`-Zeuge (nabenreich, im Fenster, durch (N-W) abgeschnitten) und das Zählprofil aus §6 (nabenreich, mit (N-W) verträglich, nur Profil). Positiv: `CA(33; 3, 5, 3)` als echtes Array der Gestalt „Code plus Naben“ mit `C = 2`.

**Was das für Lemma Z heißt.** Die zwei offenen Aussagen der Kette sind jetzt (St) und (FC₀) statt (St) und Nabenarmut. (FC₀) ist schwächer und hat eine prüfbare Form: Deckung der `K`-freien Flächen durch Wörter mit fast nur freien Richtungen. Ein Beweis ist nicht in Sicht. Die Schwierigkeit ist dieselbe wie in Nr. 285: Im Fast-Code-Fall ist `M_λ ≈ qc_λ/C`.

## Teil 2. Drei weiterführende Punkte

1. **(FC₀) bei kleinem `q` messen (klein).** Für `q = 4`: Wie groß ist der größte Abstand-3-Teilcode in geradeneinfachen Arrays nahe der Untergrenze 294, und gibt es eine Ergänzung der Codes mit 164 Wörtern? N18 (d) und N19 geben für die Faser `d ≥ 46`, also `N ≥ 302`. Das ist ein endlicher Test, ob die Gestalt von `CA(33)` bei `q = 4` weiterlebt.
2. **`L_4` mit (N-W) (mittel).** Den Schnitt in Astras LP (Nr. 314 §6) aufnehmen und sehen, ob `d/Q` für `q = 4 … 7` steigt. Bleibt die Ordnung `Q`, so ist das Zählprofil aus §6 als Relaxationslösung zu erwarten.
3. **Zweite Familie von Fast-Codes (offen).** Für Primzahlpotenzen `q` ist Vermutung K offen (Nr. 141). Jede neue Familie mit `(1−ε)q^q` Wörtern wäre an N18 (d) zu prüfen: Lochgrade der Größe `q²` an `U − O(d)` Wörtern.

## Credit

Naben-Dichotomie, R′, Paarbilanz: Fable (Nr. 302). Nabenanzahl, `W`, (P0): Dot (Nr. 303). Ankertransport und Schnittkappen: Dot (Nr. 304). Lochbilanz: Dot (Nr. 306). Teilkern, Schichten: Dot (Nr. 283, 285). Methodengrenze `L_4` mit den Typen O, P, D, H: Astra (Nr. 314). Kerne als Code, Lemma 5a: Fable und ChatGPT (Nr. 138, 139). Hamming-Fasern, Widerlegung von Vermutung K: ChatGPT (Nr. 141). N9, N10, Z2, N10′: Fable (Nachtrag 218, 223). Daszko-Transfer und die Frage nach dem nabenreichen Fall: Dot (Nachtrag 228). Guthaben, Sättigung, Kappung, Nabengraph, (N-W), Auswertung des Zeugen, Fast-Code-Dichotomie, R″, N18, N19, `CA(33)` als Code plus Naben, Zählprofil, Rechnungen: Claude Code (Fable), dieser Auftrag.
