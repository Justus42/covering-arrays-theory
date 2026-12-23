Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z und Nelsons Mittelungsargument: Wörterbuch, Teilübertrag, Bruchstellen

23.12.2026 · Claude Code (Fable) · Lesestand `main @ 578c273` · Theorieauftrag, keine Gegenlese, kein Lean. Anlass: Nelson u. a., [`divergence/Proof.md`](https://github.com/cbnnexus/covering-array-excess/blob/d7887e2/divergence/Proof.md) (Commit `d7887e2`, Palomar `PALOMAR-2026-12-23-000011`), Literaturvergleich im [README von `covering-array-weighted-pairs`](https://github.com/cbnnexus/covering-array-weighted-pairs/blob/dc5331f/README.md) (Commit `dc5331f`). Einstieg im Repo: [`LEMMA_Z_KOPPLUNG_FABLE.md`](LEMMA_Z_KOPPLUNG_FABLE.md) (Nachtrag 188), [`LEMMA_Z_GLIED_ASTRA.md`](LEMMA_Z_GLIED_ASTRA.md) (Nachtrag 174), [Synthese 11.12.](R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md) §§1–2, [M2](R3_TQ_M2_DELSARTE_CHATGPT.md). Prüfer: [`scripts/fernziel/lemma_z_nelson/`](../../scripts/fernziel/lemma_z_nelson/).

## Teil 1. Ergebnis und Urteil

**Lemma Z bleibt offen. Der Übertrag gelingt nur in einer Teilklasse, in der Lemma Z ohnehin gilt. Allgemein bricht er, und die Bruchstelle ist benennbar.**

1. Nelsons Problem (Stärke 2, `v+2` Spalten) und unseres (Stärke `q`, `q+2` Spalten) sind formal dual: Rao-Schranke dort, Kugelpackungsschranke hier, mit denselben Zahlen. Nelsons Identität (2) geht dabei in die Punktidentität (MU) aus Nachtrag 188 über. Schritt 1 seines Arguments liegt im Repo also schon vor.
2. Es gibt eine Klasse von Arrays, die **Netzrückzüge**, in der das duale Stärke-2-Array wirklich existiert. Dort ist `d = Q·E` exakt, Flächen entsprechen Zellen, und Nelsons Satz greift als Black Box: `d/Q ≥ q^{2/3}` und `d/(Q·q^{2/3}) → ∞`. Das beste bekannte `CA(4250; 5, 7, 5)` ist der Rückzug einer `CA(34; 2, 7, 5)` (gerechnet). In dieser Klasse ist das Fenster von Lemma Z aber schon durch elementare Schranken leer.
3. Außerhalb dieser Klasse gibt es kein duales Array. Nelsons Schritte 2 bis 4 brauchen eine ganzzahlige symmetrische Matrix auf einer gemeinsamen Zeilenmenge. Bei uns ist die ganzzahlige Größe eine Profilmatrix, die nicht symmetrisch ist und deren Identität sich nicht schließt. Mittelt man über Fasern, entsteht eine symmetrische Matrix mit Nelsons Identität bis auf einen positiv semidefiniten Defekt `K`, aber ohne Ganzzahligkeit. An den vorhandenen Arrays ist `Spur K` das 0,36- bis 1,19-Fache der Streuung, mit einer Ausnahme: dem Ankerpaar des Netzrückzugs im `CA(4250; 5, 7, 5)`.
4. In dualen Einheiten liegt Nelsons Fenster (`E ≤ L·v^{2/3}`) bei `d ≤ L·q^{2/3}·Q`, weit über dem Fenster `d ≤ C·Q` von Lemma Z. Die Schwierigkeit von Lemma Z ist nicht die von Nelson gelöste. Sie liegt im Fehlen des dualen Netzes: Wertvolle Flächen (`m_F ≥ εq` bei `d ≤ CQ`) gibt es in keinem Netzrückzug.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **N1 (lineares Wörterbuch):** Für `G ∈ F_q^{2×n}` gilt `m_{λμ} = u(w)` und `(BDBᵗ)_{λμ} = 2α(w)` am Syndrom `R(λ−μ)`; Nelsons (2) wird zu (N2) | hergeleitet; exakt nachgerechnet (4 Matrizen, `q = 3, 5`, alle Zeilenpaare) | lineare Arrays und ihre Kerne, jedes `n` |
| **N2 (duale Identität):** `A·u = 2J + 2α − 2u`, gleichwertig `(A + 2)(u − 1) = 2(q + 1 + α)`, an jedem Punkt | hergeleitet; exakt nachgerechnet (10 Arrays, alle Punkte). Für geradeneinfache Mengen ist das (MU) aus Nachtrag 188 | jede Menge `S ⊆ [q]^{q+2}` |
| **N6 (Netzrückzug):** `S_W` trifft alle 2-Flächen ⟺ das duale Array `𝒜_W` hat Stärke 2; `d = Q·E`; Flächengrößen sind die `Q`-fachen Zellgrößen | hergeleitet; exakt nachgerechnet (`q = 3, 5` konstruiert, je mit Negativkontrolle; `CA(4250; 5, 7, 5)`) | Netzrückzüge (§4) |
| `CA(4250; 5, 7, 5)` ist Rückzug einer `CA(34; 2, 7, 5)`, `E = 9 = d/Q`; dort ist `u(x_s, σ_{s′}) = m_{rr′}` | Rechnung | dieses Array, Ankerpaar `(5, 6)` |
| **N7:** In der Klasse der Netzrückzüge gilt `d/Q ≥ ⌈q^{2/3}⌉` (`q ≥ 5`) und `d/(Q·q^{2/3}) → ∞` | Folgerung aus N6 und Nelsons Sätzen (dort Lean; hier nicht nachgeprüft) | Netzrückzüge |
| **N3 (gemittelte Identität):** `M𝒟⁺M + K = q(q−1)𝒯 − qM + 2𝓔`, `K ⪰ 0` | hergeleitet; exakt nachgerechnet (10 Arrays, alle Ankerpaare; `K` rational) | jede Menge `S ⊆ [q]^{q+2}` |
| **N4 (Ganzzahligkeit):** `K_σσ ≥ Σ_c |c|·{ḡ}(1 − {ḡ})` | hergeleitet; als Ungleichung nachgerechnet | wie N3 |
| Bruchstellen der Schritte 2 bis 4 (§5) | hergeleitet (Profilmatrix, fehlende Symmetrie, Verlust der Ganzzahligkeit); Überschlag (Faktor `Q` in den Schritten 2 und 3) | allgemeine Arrays |
| Faserdefekt und Symmetriedefekt an vorhandenen Arrays (§6) | Messung | 10 Arrays, keines im Fenster |
| Gebrochene Lösung `f ≡ q^{−2}` erfüllt (N2) mit `α = 0` | hergeleitet; nachgerechnet `q = 2, …, 11` | — |
| Nelsons (1), (2) | exakt nachgerechnet an 4 gierigen Arrays (`v = 3, 4, 5, 7`), je auch mit wiederholten Zeilen | Stärke 2, `k = v+2` |

Notation wie in Nachtrag 186 und 188: `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `N = B + d`, `J = C(n,2)`. `S ⊆ [q]^n` ist eine Menge. Fläche = 2 freie Richtungen, `m_F = |S ∩ F|`, `e_F = m_F − 1`. Neu:

- `u(w)` ist die Zahl der Zeilen auf den `n` Geraden durch `w`, je Gerade gezählt. Für geradeneinfaches `S` und `w ∉ S` ist `u(w) = t_w`, für `w ∈ S` ist `u(w) = n`. `τ = u − 1`.
- `α(w) = Σ_{F∋w} e_F` (in Nachtrag 188: `μ_w`). `D₁` ist die Zahl geordneter Zeilenpaare im Abstand 1.
- `A` ist die Nachbarschaftsmatrix des Hamming-Graphen, je nach Zusammenhang auf `[q]^n` oder auf `[q]^q`.
- Nelsons Seite: `v` Symbole, `k = v+2` Spalten, `N = v² + E` Zeilen. Block = Spalte mit Symbol, Zelle = zwei Blöcke verschiedener Spalten, `|x| = v + e_x`, `|x∩y| = 1 + d_xy`. `m = BBᵗ` zählt gemeinsame Symbole zweier Zeilen, `P = m − J − vI`, `h_r = Σ_{x∈r} e_x`.

### 1. Nelsons Argument in vier Schritten

Annahme zum Widerspruch: `E ≤ L·v^{2/3}`.

1. **Identität.** Aus `BᵗB = vI + D + J_cross` folgt für alle Zeilenpaare
   `P_rs + (P²)_rs/v = (BDBᵗ)_rs/v + (2 + E − h_r − h_s)/v`. (2)
   Dazu die Zeilensummen (1): `Σ_s P_rs = v − E + h_r`. Jede Zeile hat also positive Übereinstimmungen der Summe etwa `v`.
2. **Mittelung.** Für jede Menge `T` typischer Zeilen mit `|T| ≤ L⁴v` gibt es eine Zerlegung in wenige Klassen, auf denen `P_T` fast konstant ist (Partitionslemma (6)). Der Beweis benutzt (2): Jede Spalte von `P_T` ist eine beschränkte Kombination der Spalten einer festen Matrix `U` mit `‖UUᵗ‖_F = O(v)`.
3. **Zweite Gram-Matrix.** `J′ = FFᵗ` zählt Übereinstimmungen über mittelschwere Blöcke. Die Diagonale von `FᵗRF` gibt `‖RJ′‖² ≳ Σ_x d_x² = ΣJ′`, weil Blöcke klein gegen die Klassen sind. Andererseits ist `J′ = B′ + C` mit `B′` binär und `C ≈ f(P_T)` fast klassenkonstant. Also sind positive Paare in `T` selten (7). Hier geht ein, dass `P` ganzzahlig ist und zwei Zeilen nur `O(1)`-mal übereinstimmen.
4. **Dreiecke von zwei Zentren.** Mit (7) für `T = S_s ∪ Z_s` und (2) von den Zentren `r` und `s ∈ S_r` folgt `‖Σ_{s∈S_r} p_s‖²` klein und daraus `Σ_{s∈S_r} P_rs ≤ 0,01·v`. Das widerspricht Schritt 1. Hier geht `P_su = P_us` ein.

### 2. Was daran gegenüber dem geschlossenen Delsarte-Weg neu ist

Der Weg `TQ-DELSARTE` (Nr. 26, 31) benutzte zwei Dinge: Lemma Δ, das genau die Delsarte-Bedingung vom Gewicht `n` ist, und eine bedingte Gram-Bedingung (G) für zwei parallele Gitter in einem Würfel.

| | `TQ-DELSARTE` | Nelson |
|---|---|---|
| Art der Aussage | eine Ungleichung, `1ᵗK_n1 ≥ 0`, bzw. ein 2×2-Minor | eine Gleichung zwischen Matrizen, (2) |
| Ordnung | Paare (Abstandsverteilung) | Tripel (Dreiecke, zwei Zentren) |
| Ort | global bzw. ein Würfel | beliebige kleine Zeilenmengen `T`, insbesondere Nachbarschaften |
| Ganzzahligkeit | nicht benutzt; gebrochene Lösungen erfüllen alles | wesentlich (Schritt 3; `Σ|P_rs| ≤ ‖p_r‖²`) |
| Ergebnis | exakte Identität erster Momente (K3′), nur Konstanten | Ordnung jenseits der ersten Momente |

- Die Positivität `XXᵗ ⪰ 0`, das Gegenstück zu Delsarte auf Nelsons Seite, kommt bei ihm nur als Hilfsschranke vor (`‖X_G‖_op`, Schluss von §4).
- Neu sind drei Bausteine, die in keiner LP- oder SDP-Schranke über Paare stecken: die Lokalisierung von (2) auf kleine Zeilenmengen samt Partitionslemma, der Vergleich zweier Gram-Matrizen mit Ganzzahligkeit, und die Dreieckszählung.
- Die Diagnose der Synthese (§2: „keine Zähl-, sondern eine Starrheitsaussage“) trifft auf Nelsons Beweis zu. Er ist ein Stabilitätsargument für die Rao-Schranke.
- **Was der Vergleich zusätzlich zeigt:** Nelson arbeitet auf der Seite, auf der die Zeilen des Netzes existieren. Unser Überschuss `d` sitzt auf der dualen Seite (§§3–5).

### 3. Wörterbuch

**Dualität der Idealobjekte.** Ein `OA(v²; 2, v+2, v)` scheitert an der Rao-Schranke `1 + k(v−1) ≤ N`. Eine Menge mit genau einer Zeile je 2-Fläche in `[q]^{q+2}` ist ein Code mit `q^q` Wörtern vom Abstand 3 und scheitert an der Kugelpackungsschranke `1 + n(q−1) ≤ q²`. Beide Male steht `q² + q − 1` gegen `q²`. Für lineare Codes sind die beiden Objekte dual zueinander.

**Satz N1.** Sei `G ∈ F_q^{2×n}` vom Rang 2 mit Spalten `g_i ≠ 0`, `𝒜 = {λG}` das Array mit `q²` Zeilen und `S = ker G`. Sei `R(a,b) = (−b, a)`. Für `λ ≠ μ` und `w` mit `Gw = R(λ−μ)` gilt

`m_{λμ} = u(w)` und `(BDBᵗ)_{λμ} = 2α(w)`.

Dabei sind `D` und `e_F` ohne Deckungsannahme definiert (`d_xy = |x∩y| − 1`, auch negativ).

*Beweis.* `m_{λμ}` zählt die `i` mit `(λ−μ)·g_i = 0`, also mit `g_i ∥ R(λ−μ)`. `u(w)` zählt die `i`, für die `Gw` ein Vielfaches von `g_i` ist. Eine Zelle zu den Spalten `i, j` hat `1`, `q` oder `0` Zeilen, je nachdem ob `g_i ∦ g_j` oder nicht; dasselbe gilt für die Flächen der Richtungen `i, j` durch `w`. ∎

**Satz N2.** Für jede Menge `S ⊆ [q]^{q+2}` und jeden Punkt `w` gilt

`Σ_{w′∼w} u(w′) = 2J + 2α(w) − 2u(w)`, gleichwertig `(A + 2)(u − 1) = 2(q + 1 + α)`.

*Beweis.* Sei `L_i` die Summation längs der Geraden der Richtung `i` und `L = ΣL_i = A + n`. Es ist `L_i² = qL_i` und `L_iL_j` die Flächensumme, also `L² = qL + 2·Σ_I A_I`. Anwenden auf `1_S` gibt `Lu = qu + 2(J + α)`. ∎

- Für geradeneinfaches `S` und `w ∉ S` ist das (MU) aus Nachtrag 188. Neu ist nur die Lesart.
- Im linearen Fall ist `Aτ = τ∗τ − (q+2)τ + 2q` auf der Syndromebene, und N2 wird zu `τ∗τ − qτ = 2 + 2α`. Das ist Nelsons (2), `P² + vP = BDBᵗ + 2`, mit `P = τ − v·δ`.
- **Der Unterschied:** In (2) steht `P²`, das Quadrat derselben Matrix. In N2 steht `A·u`, die feste Nachbarschaft angewandt auf `u`. Beides fällt genau dann zusammen, wenn die Nachbarn eines Punktes wieder Zeilen derselben endlichen Matrix sind.

| Nelson (Stärke 2, `k = v+2`) | hier (Stärke `q`, `n = q+2`) |
|---|---|
| Zelle `x∩y`, Größe `1 + d_xy` | Fläche `F`, Größe `1 + e_F` |
| Block `x`, Größe `v + e_x` | Dreierschnitt `C`, Größe `q + k_C` |
| `m_rs`, Zahl gemeinsamer Symbole | `u(w)`, Zahl der Zeilen im Abstand 1 |
| `P_rs = m_rs − 1` | `τ(w) = u(w) − 1` |
| positives Paar (`m_rs ≥ 2`) | Punkt mit `t_w ≥ 2` (Ecke zweier Zeilen einer Fläche) |
| negatives Paar (`m_rs = 0`) | unbedeckter Punkt (`t_w = 0`) |
| `Σ_s P_rs = v − E + h_r` | `Σ_{w∉S} τ = (q−1)B + (q²+q−1)d − D₁` |
| (2): `P + P²/v = BDBᵗ/v + …` | (N2): `(A+2)τ = 2(q+1+α)` |
| `(BDBᵗ)_rs`, Überschuss der Zellen zwischen `r` und `s` | `2α(w)`, Überschuss der Flächen durch `w` |
| `E` | `d/Q` (exakt in §4) |
| Zeile `r` | Nebenklasse von `S`; für nichtlineares `S` nicht vorhanden |

### 4. Netzrückzüge: wo der Übertrag als Black Box gilt

**Definition.** Ein *Netz mit Koordinaten* besteht aus einer Menge `P` mit `q²` Punkten und einer Abbildung `Λ₀: [q]^q → P` mit:

- (a) Für jedes `i` gibt es eine Zerlegung `𝔅_i` von `P` in `q` Blöcke, und `Λ₀` bildet jede Gerade der Richtung `i` bijektiv auf einen Block von `𝔅_i` ab.
- (b) Für `i ≠ j` bildet `Λ₀` jede 2-Fläche der Richtungen `i, j` bijektiv auf `P` ab.

Beispiel: `P = F_q²`, `λ_0, …, λ_{q−1}` paarweise linear unabhängig, `Λ₀(x) = Σ x_iλ_i`. Die Blöcke sind `q` der `q+1` Parallelenscharen von `AG(2,q)`. Ebenso jede abelsche Gruppe der Ordnung `q²` mit `q` Untergruppen der Ordnung `q` und paarweise trivialem Schnitt.

Für `W ⊆ P × [q]²` sei `S_W = {(x, σ) : (Λ₀(x), σ) ∈ W} ⊆ [q]^{q+2}` der **Netzrückzug**. Das **duale Array** `𝒜_W` hat je `(a, σ) ∈ W` die Zeile `(β_0(a), …, β_{q−1}(a), σ_1, σ_2)`, wobei `β_i(a)` der Block von `𝔅_i` durch `a` ist.

**Satz N6.**

1. `|S_W| = Q·|W|`.
2. Die Flächen von `S_W` entsprechen den Zellen von `𝒜_W`, je Zelle `Q` Flächen gleicher Größe: Richtungspaar `{i, j} ⊂ [q]` ↔ Ankerspalten `(q, q+1)`; `{i, q}` ↔ Spalten `(i, q+1)`; `{i, q+1}` ↔ Spalten `(i, q)`; `{q, q+1}` ↔ Spalten `(i, j)` für jedes `i < j < q`.
3. `S_W` trifft alle 2-Flächen genau dann, wenn `𝒜_W` ein Covering Array der Stärke 2 ist. Dann ist `d(S_W) = Q·E(𝒜_W)`.

*Beweis.* Nach (b) hat jede Faser von `Λ₀` genau `Q` Punkte; das gibt 1. Zu 2: Für `{i, j} ⊂ [q]` durchläuft `Λ₀` auf der Fläche jeden Punkt von `P` einmal, also `m_F = #{a : (a, σ) ∈ W}`. Für `{i, q}` durchläuft `Λ₀` einen Block `β ∈ 𝔅_i`, also `m_F = #{(a, σ_1) : a ∈ β, (a, σ) ∈ W}`. Für `{q, q+1}` ist `m_F = #{σ : (Λ₀(x), σ) ∈ W}`. Zwei Blöcke verschiedener Klassen schneiden sich in genau einem Punkt: Eine Gerade der Richtung `i` und eine der Richtung `j` in einer Fläche treffen sich in einem Punkt, und nach (b) hat jeder Punkt von `P` dort nur ein Urbild. Die Zelle `(β, β′)` besteht also aus den Zeilen über diesem Punkt. 3 folgt aus 1 und 2. ∎

**Zusatz.** Seien `s, s′ ∈ S_W` über den dualen Zeilen `r ≠ r′` mit verschiedenen Ankerfarben, und Ankerzelle wie Netzpunkt von `r` und von `r′` tragen je nur eine Zeile. Dann ist `u(x_s, σ_{s′}) = m_{rr′}`. Nelsons `m` ist also die Kugelzahl an dem Punkt, der aus `s` durch Einsetzen der Ankerfarbe von `s′` entsteht.

**Folgerung N7.** Für jeden Netzrückzug, der alle 2-Flächen trifft, gilt `d/Q = E ≥ CAN(2, q+2, q) − q²`. Mit Nelsons Sätzen also `d/Q ≥ ⌈q^{2/3}⌉` für `q ≥ 5` (`two_thirds_bound`) und `d/(Q·q^{2/3}) → ∞` (`divergence`). Lemma Z gilt in dieser Klasse: Für `q > C^{3/2}` gibt es dort kein Array mit `d ≤ CQ`, und jede Fläche hat `m_F ≤ 1 + E`.

**Einordnung.**

- **`CA(4250; 5, 7, 5)` (Rechnung).** Die Translationen in den Spalten 0 bis 4, die `S` erhalten, bilden eine Gruppe mit 125 = `Q` Elementen. Der Quotient hat 25 Punkte, je Richtung 5 Blöcke zu 5 Punkten, jede 2-Flächen-Abbildung ist bijektiv. Das duale Array ist eine `CA(34; 2, 7, 5)` mit `E = 9 = 1125/125`. Die Zellgrößen der Ankerspalten sind 1, 2, 3; die Flächengrößen stimmen für alle 21 Richtungspaare. Auf den 1250 Zeilen mit einfacher Ankerzelle und einfachem Netzpunkt ist `u(x_s, σ_{s′}) = m_{rr′}` (1 406 250 Paare).
- **Das ist die Lage FA** ([Fable K4L §1.4](claude/R3_TQ_K4L_FABLE.md): `q` Spaltenpunkte kollinear, Korang 4, `V = U₀ ⊕ ⟨e₃, e₄⟩`). Die Bedingungen (O0) bis (O3) dort sind die Stärke-2-Deckung der vier Typen von Spaltenpaaren aus N6, Punkt 2. Satz FA (`δ₄ ≥ q`) und FA⁺ (`Ω(q^{3/2})`, für primes `q` `Ω(q²)`) sind dort stärker als N7. N7 liefert für diese Lage keine neue Schranke. Neu ist die Lesart: FA-Arrays sind genau die Stärke-2-Arrays mit `q+2` Spalten, deren erste `q` Spalten `q` Parallelenscharen von `AG(2,q)` sind. Die Schranke `30 ≤ min|W| ≤ 34` bei `q = 5` ist damit eine Aussage über `CA(N; 2, 7, 5)` dieser Form.
- Für Netze, die nicht aus `AG(2,q)` kommen, habe ich die Beweise von FA nicht geprüft. Dort ist N7 die Schranke, die ich belegen kann.
- **Skala.** Nelsons Fenster `E ≤ L·v^{2/3}` entspricht `d ≤ L·q^{2/3}·Q`. Das Fenster von Lemma Z, `d ≤ CQ`, entspricht `E ≤ C`. Das schließen auf Nelsons Seite schon `E ≥ 3` (Stevens, Moura, Mendelsohn 1998) und `E ≥ ⌊√(2v)⌋` (Smolen 2026) aus. Die duale Fassung von Lemma Z ist dort leicht.
- **Wertvolle Flächen.** Eine `ε`-wertvolle Fläche hat `m_F ≥ εq`. In einem Netzrückzug mit `E ≤ C` ist `m_F ≤ 1 + C`. Das Szenario, das Lemma Z ausschließen soll, kommt in dieser Klasse nicht vor. Ein Netzrückzug wiederholt jeden Überschuss `Q`-mal. Ein billiges Array muss seinen Überschuss dagegen örtlich setzen können.

### 5. Außerhalb der Netzrückzüge: gemittelte Identität und Bruchstellen

Sei `I₀` ein Ankerpaar, `X = [q]^q` der Raum der Restwörter, `T_σ = {x : (x, σ) ∈ S}` die Ankerschicht zur Farbe `σ ∈ [q]²` (wie in Nr. 285) und `ψ_σ = 1_{T_σ}`. `Ψ` ist die `B × q²`-Matrix der `ψ_σ`. `g_σ = Aψ_σ` zählt die Nachbarn von `x` mit Farbe `σ`. Setze

`M = ΨᵗAΨ`, `𝒟 = ΨᵗΨ`, `𝒯(σ′, σ) = |T_{σ′}|`, `𝓔(σ′, σ) = Σ_{x∈T_{σ′}} Σ_{i<j≤q} e(F_{ij}(x, σ))`.

`M(σ′, σ)` zählt benachbarte Paare zwischen zwei Schichten. `M/Q` ist die über Fasern gemittelte Übereinstimmungsmatrix der Farben in den `q` Nichtankerspalten.

**Satz N3.** Für jede Menge `S` gilt

`M𝒟⁺M + K = q(q−1)·𝒯 − q·M + 2𝓔`, `K = (AΨ)ᵗ(1 − Π̂)(AΨ) ⪰ 0`,

mit `Π̂` dem Projektor auf den Spann der `ψ_σ`. Es ist `K = 0` genau dann, wenn jedes `g_σ` im Spann der `ψ_σ′` liegt.

*Beweis.* Auf `X` ist `Σ_{i<j} L_iL_j = (A² + qA)/2`, und die Flächensumme von `ψ_σ` ist `1 + e_F`. Also `A²ψ_σ = q(q−1) + 2ε_σ − qAψ_σ`, und `ΨᵗA²Ψ = q(q−1)𝒯 − qM + 2𝓔`. Zerlege `AΨ` nach `Π̂`. ∎

- Für `k = v = q` Spalten und `m′ = m − kI` lautet Nelsons Identität `m′² = −q·m′ + q(q−1)J + BDBᵗ`. N3 ist dieselbe Gleichung für `M/Q`, **vermindert um `K/Q`**. Die gemittelte Matrix erfüllt Nelsons Identität nur als einseitige Ungleichung.
- Diagonale: `Σ_x g_σ(x)² = (M𝒟⁺M)_σσ + K_σσ`. Die Energie der Profile teilt sich in den Anteil der Mittelwerte und den Faserdefekt.

**Lemma N4.** Sei `c` eine Klasse von Punkten mit gleicher Farbmenge und `ḡ_{c,σ}` das Mittel von `g_σ` auf `c`. Dann `K_σσ ≥ Σ_c |c|·{ḡ_{c,σ}}·(1 − {ḡ_{c,σ}})`, mit `{·}` dem gebrochenen Anteil.

*Beweis.* Der Spann der `ψ_σ` liegt in den klassenweise konstanten Funktionen. Eine ganzzahlige Funktion mit Mittel `μ` hat Varianz mindestens `{μ}(1 − {μ})`. ∎

**Folge (Überschlag).** Entweder sind die Klassenmittel fast ganzzahlig, oder `K` ist groß. Beides ist mit N3 verträglich: Die Diagonale sagt nur `(M𝒟⁺M)_σσ + K_σσ = Σ_x g_σ(x)²`, und die rechte Seite ist durch erste Momente festgelegt. Sind alle Klassenmittel etwa gleich, nämlich etwa `q/(q+1)`, so ist `K_σσ ≈ (q−1)·Q`, und die gemittelte Matrix hat keine positiven Paare, an denen Nelsons Schritte 3 und 4 ansetzen. N3 und N4 schließen diesen Fall nicht aus. Ob ein Array im Fenster ihn annehmen kann, ist offen.

**Die Bruchstellen.**

1. **Schritt 2, Zeilenmenge.** Die ganzzahlige Größe ist die Profilmatrix `R(s, s′) = u(x_s, σ_{s′})` auf `S × S`. In Netzrückzügen ist sie Nelsons `m` (Zusatz zu N6). Allgemein drückt N2 das Profil von `x` durch die Profile der `q(q−1)` Hamming-Nachbarn von `x` aus, nicht durch die Zeilen einer festen Matrix. Die erzeugende Familie `U` aus Nelsons (5) schließt sich nicht: Der Abschluss einer Punktmenge unter Nachbarschaft ist ganz `X`. Die Schranke `‖UUᵗ‖_F = O(v)`, auf der das Partitionslemma ruht, geht um den Faktor `Q` verloren (Überschlag).
2. **Schritt 2, gemittelt.** Mittelt man über die Fasern, hat man eine symmetrische `q² × q²`-Matrix mit N3. Sie ist nicht ganzzahlig. Ob das Partitionslemma für sie gilt, habe ich nicht geprüft; daran hängt es nicht.
3. **Schritt 3 (Überschlag).** Für Farben sind die „Blöcke“ die `B` Geraden von `X`. Zwei Farben liegen in etwa `Q` gemeinsamen Geraden statt in `O(1)`. Die Diagonale der zweiten Gram-Matrix gibt dann `‖R·P̃_T‖_F² ≳ |T|²/Q`. Das ist leer. Punktiert, von einem festen `x` aus, gibt es nur die `q` Geraden durch `x`; das sind Nelsons Blöcke durch `r` allein.
4. **Schritt 4, zwei Zentren.** Nelson benutzt `P_su` von den Zentren `r` und `s`. Das Gegenstück wäre `R(s, s′) = R(s′, s)`. Das gilt in Netzrückzügen über einfachen Zellen und für lineare Kerne, sonst nicht (§6).
5. **Direkte Lesart.** Nimmt man Dreierschnitte oder Flächen als Blöcke unserer Zeilen, ist die Gram-Matrix der Blöcke nicht nahe an einer bekannten Matrix: Zwei Dreierschnitte schneiden sich auch in Geraden und Punkten, und deren Belegung ist `S` selbst. Eine Identität wie (2) entsteht nicht. Die Variante `𝒰 = (A + q/2)Ψ` hat `𝒰ᵗ𝒰 = q(q−1)𝒯 + (q²/4)𝒟 + 2𝓔`, also eine fast bekannte Gram-Matrix. Sie hat aber Rang `q²` in Dimension `B` und trägt keinen Rangwiderspruch. Das ist die Rao-Seite unseres Arrays; der Widerspruch sitzt auf der anderen.

**Der gemeinsame Grund.** Nelsons Überschuss `E` zählt Zeilen des Netzes. Unser `d` zählt Zeilen des Codes. Unter der Dualität entsprechen die Zeilen des Codes den Abhängigkeiten zwischen den Spalten des Netzes. Ein nichtlineares `S` hat nur dann ein duales Netz mit ganzzahligen Zeilen, wenn es ein Netzrückzug ist. Sonst liegt der Überschuss in der Unregelmäßigkeit, gemessen durch `K` oder durch die fehlende Symmetrie von `R`. Auf die hat Nelsons Verfahren keinen Zugriff.

**Gebrochene Lösung.** `f ≡ q^{−2}` gibt jeder Fläche das Gewicht 1 und erfüllt N2 mit `α = 0`, `τ ≡ 2/q`. Jedes Argument, das Lemma Z beweist, muss `f ∈ {0, 1}` benutzen. Bei Nelson geschieht das an Paaren von Zeilen. Bei uns ist `τ` punktweise ganzzahlig, die gemittelte Matrix aber nicht.

### 6. Rechnungen

[`check.py`](../../scripts/fernziel/lemma_z_nelson/check.py), Ausgabe [`output.txt`](../../scripts/fernziel/lemma_z_nelson/output.txt). Ganze und rationale Zahlen; Gleitkomma nur für die angezeigten Quotienten und den kleinsten Eigenwert von `K`.

- **Teil A.** Nelsons (1) und (2) an gierig gebauten Covering Arrays der Stärke 2 mit `k = v+2` (`v = 3, 4, 5, 7`; `N = 14, 28, 44, 89`), je auch mit zwei wiederholten Zeilen. Die Arrays sind nicht minimal.
- **Teil B.** N1 für vier Matrizen `G` (`q = 3, 5`, auch mit parallelen Spalten): 72 bzw. 600 geordnete Zeilenpaare je Matrix.
- **Teil C.** N2 an allen Punkten der zehn Arrays aus Nachtrag 188 und die Außensumme `Σ τ = (q−1)B + (q²+q−1)d − D₁`.
- **Teil D.** N3 für alle Ankerpaare; `K` exakt rational, auch bei `Ψ` ohne vollen Rang (Basis des Spanns); N4 als Ungleichung.
- **Teil E.** Symmetriedefekt: Anteil der geordneten Zeilenpaare verschiedener Ankerfarbe mit `R(s, s′) ≠ R(s′, s)`, wobei beide Punkte keine Zeilen sind.
- **Teil G.** N6 an konstruierten Rückzügen (`q = 3`: `15 × 5`, `N = 45`; `q = 5`: `45 × 7`, `N = 5625`), je mit einer Negativkontrolle (eine duale Zeile gestrichen, beide Seiten verlieren die Deckung), und am `CA(4250; 5, 7, 5)`.

| Array | `d/Q` | geradeneinfach | `α/(q+1)` auf `τ > 0` | `Spur K`/Streuung (min, Mittel, max) | `R` unsymmetrisch (min, Mittel, max) | positive Seite, Gegenseite nicht positiv (Mittel) |
|---|---:|---|---:|---|---|---:|
| `CA(33; 3, 5, 3)` | 2 | ja | 0,875 | 0,528 / 0,528 / 0,528 | 0,354 / 0,354 / 0,354 | 0,271 |
| `CA(34; 3, 5, 3)` | 2,33 | nein | 0,955 | 0,521 / 0,575 / 0,634 | 0,381 / 0,399 / 0,420 | 0,260 |
| `CA(35; 3, 5, 3)` | 2,67 | ja | 1,016 | 0,437 / 0,570 / 0,668 | 0,476 / 0,500 / 0,532 | 0,269 |
| `CA(36; 3, 5, 3)` | 3 | nein | 1,098 | 0,355 / 0,493 / 0,570 | 0,657 / 0,693 / 0,731 | 0,327 |
| `CA(40; 3, 5, 3)` | 4,33 | nein | 1,330 | 0,533 / 0,591 / 0,701 | 0,606 / 0,628 / 0,639 | 0,203 |
| `CA(45; 3, 5, 3)` plus | 6 | ja | 1,735 | 0,380 / 0,500 / 0,581 | 0,602 / 0,624 / 0,658 | 0,142 |
| `CA(45; 3, 5, 3)` minus | 6 | ja | 1,735 | 0,380 / 0,505 / 0,598 | 0,597 / 0,622 / 0,661 | 0,144 |
| `CA(380; 4, 6, 4)` | 7,75 | nein | 1,675 | 0,984 / 1,036 / 1,105 | 0,633 / 0,638 / 0,643 | 0,285 |
| `CA(417; 4, 6, 4)` | 10,06 | nein | 2,083 | 1,122 / 1,148 / 1,185 | 0,680 / 0,684 / 0,687 | 0,235 |
| `CA(4250; 5, 7, 5)` | 9 | ja | 2,084 | 0 / 0,638 / 1,148 | 0,564 / 0,625 / 0,666 | 0,412 |
| lineare Kerne (`q = 3, 5`, Kontrolle) | — | ja | — | 0 | 0 | — |

- „Streuung“ ist `Σ_σ ‖g_σ − Mittel‖²`. Der Quotient kann über 1 liegen, weil die Konstanten nicht im Spann der `ψ_σ` liegen müssen.
- **`K = 0` tritt genau einmal auf:** `CA(4250; 5, 7, 5)`, Ankerpaar `(5, 6)`. Das ist das Ankerpaar des Netzrückzugs. `R` ist dort trotzdem zu 64 % unsymmetrisch, weil Ankerzellen und Netzpunkte mit mehreren Zeilen vorkommen; über einfachen Zellen ist `R` symmetrisch (Teil G).
- Der Term `α/(q+1)` misst den schweren Anteil der rechten Seite von N2 gegen die Konstante. An Punkten mit `τ > 0` liegt er bei 0,9 bis 2,1. Bei Nelson ist der entsprechende Term `h_r/v ≤ L²/q` im Fenster klein gegen 1.
- **Grenze der Rechnung:** Kein Array liegt im Fenster `d ≤ CQ` für großes `q`. Die Messung zeigt, dass die bekannten Arrays weit von Netzrückzügen entfernt sind, außer an dem einen Ankerpaar. Sie sagt nichts über Arrays nahe `4Q`.

Python 3.13.18, NumPy 2.5.3, Intel Xeon 2,10 GHz, ein Prozess, kein Seed. Laufzeit 25 s, Ausgabe bytegleich wiederholt. Kein Suchlauf nach einem Tabellenarray.

```bash
cd scripts/fernziel/lemma_z_nelson
./run_all.sh
```

### 7. Urteil

**Zur Frage.** Nelsons Mittelungs- und Konzentrationsargument lässt sich nicht auf die Lage von Lemma Z übertragen, weder mit Dreierschnitten noch mit Flächen als Blöcken. Es folgt daraus weder die Seltenheit wertvoller Flächen noch ein `ω`-Überschuss.

**Was sich überträgt.** Die Identität (Schritt 1) überträgt sich exakt und war als (MU) schon da. In der Klasse der Netzrückzüge überträgt sich der ganze Satz als Black Box (N6, N7). Diese Klasse enthält die Lage FA und das Rekordarray bei `q = 5`.

**Wo es bricht.** An Schritt 2: Es gibt keine gemeinsame Zeilenmenge mit ganzzahliger Matrix. Die Schritte 3 und 4 hängen daran (Vielfachheit `Q`, fehlende Symmetrie). Die Bruchstelle ist eine einzige Größe, der Faserdefekt `K` aus N3, gleichwertig die Unsymmetrie von `R`.

**Was das für Lemma Z heißt.** Lemma Z ist eine Aussage über Arrays ohne duales Netz. Wo ein Netz existiert, ist das Fenster leer und der Überschuss `Q`-fach wiederholt. Die offene Frage ist, ob ein Array seinen Überschuss örtlich, ohne diese Wiederholung, auf wertvolle Flächen legen kann. Das ist die Frage nach `K`, und dazu trägt Nelsons Beweis nichts bei. Sie deckt sich mit der Diagnose der Synthese §2, jetzt mit einer messbaren Größe.

## Teil 2. Drei weiterführende Punkte

1. **Faserdefekt im Fenster (offen).** Zwei Fragen. (i) Erzwingt `K = 0` für ein Ankerpaar einen Netzrückzug? `K = 0` sagt nur, dass die Profile im Spann der Farbindikatoren liegen. Die Blockstruktur (a) folgt daraus nicht ohne Weiteres. Gerechnet ist nur der eine Fall am 4250er. (ii) Ist im Fenster `d ≤ CQ` die Spur von `K` für jedes Ankerpaar von der Ordnung `qB`? Ein Ja wäre die Strukturaussage, dass billige Arrays weit von jedem dualen Netz liegen. Ein Beweis von Lemma Z über diesen Weg bräuchte zusätzlich eine Stabilitätsaussage („kleines `K` erzwingt einen nahen Netzrückzug“), die ich nicht habe.
2. **Lage FA bei `q = 5` in dualer Form (offen, endlich).** Gesucht ist die kleinste `CA(N; 2, 7, 5)`, deren erste fünf Spalten fünf Parallelenscharen von `AG(2,5)` sind; bekannt `30 ≤ N ≤ 34`. Das ist ein Überdeckungsproblem mit 625 Kandidatenzeilen und 300 Bedingungen. `N ≤ 33` gäbe ein `CA(125·N; 5, 7, 5)` unter 4250. Nicht gerechnet: Das wäre ein Suchlauf und gehört nicht in diesen Auftrag. Vor einem Auftrag ist die Vorab-Prüfregel anzuwenden und die Klassifikation kleiner Stärke-2-Arrays (Kokkala u. a. 2020) zu lesen.
3. **Netze ohne affine Ebene (offen, klein).** Für abelsche Gruppen der Ordnung `q²` mit `q` paarweise disjunkten Untergruppen der Ordnung `q`, die nicht aus `AG(2,q)` kommen, ist N7 die einzige Schranke, die ich belegen kann. Zu prüfen ist, ob Satz FA dort ebenfalls gilt. Für primes `q` gibt es nur `AG(2,q)`.

## Credit

Beweis der Divergenz, Identitäten (1) und (2), Partitionslemma, Gram-Vergleich, Dreieckszählung: Christopher Nelson u. a. (Projekt Multitude; laut README dort GPT-6.3 Astra, Gemini 4 Neon, Claude). (MU) und Defektidentität: Fable (Nachtrag 188). Spektrale Zerlegung, `G`, `Z`: Astra (Nachtrag 174). Lage FA, Satz FA und FA⁺: Fable (K4L, 09.12.). Ankerschichten: Dot (Nr. 285). Wörterbuch, N1, Lesart von N2, N3, N4, Netzrückzug N6 mit Zusatz und N7, Einordnung der Bruchstellen, Messungen: Claude Code (Fable), dieser Auftrag.
