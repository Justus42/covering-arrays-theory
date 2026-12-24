Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Fast-Code-Fall (FC₀): Packungsdefekt, MDS-Spuren, Entleerung um schwere Flächen

24.12.2026 · Claude Code (Anthropic) · Lesestand `main @ 195ecc5` (nach #722) · Theorieauftrag, keine Gegenlese, kein Lean. Ausgangspunkt: Reduktion R″, N17–N19 ([Nabenreich](LEMMA_Z_NABENREICH_FABLE.md), Nr. 371), Heliums Teil 2 ([Gegenlese K1/K2](GEGENLESE_K1_K2_HELIUM.md)), Nr. 139, 141, 302–307, 366, 370. Prüfer: [`scripts/fernziel/lemma_z_fc0/`](../../scripts/fernziel/lemma_z_fc0/).

## Teil 1. Ergebnis und Urteil

**(FC₀) ist nicht bewiesen. Bewiesen ist die Aussage für jeden Code, dessen Defekt gleichmäßig über die Dreierschnitte verteilt ist; dazu gehören alle bekannten Fast-Codes. Der Rest ist auf eine Kopplung zwischen Würfeldefekt und Würfelüberschuss zurückgeführt.**

1. **Gleichmäßiger Fall (F4a).** Enthält ein geradeneinfaches blockierendes `S` einen Code `K` mit Mindestabstand 3, bei dem jeder Dreierschnitt mindestens `q − u` Wörter von `K` trägt, so ist `(q−1)B ≤ (2u+5)·J·d`, also `d ≥ (2(q−4)/(2u+5))·Q`. Im Fenster `d ≤ CQ` hat jeder Teilcode einen Dreierschnitt mit Defekt mindestens `(q−4)/C − 5/2`. Die Voraussetzung ist die gleichmäßige Fassung von `|K| ≥ (1−ε)q^q` mit `ε = u/q`; dort folgt `d ≥ (1−o(1))·Q/ε`. In (FC₀) ist der Defekt nur im Mittel `εq`.
2. **Kopplungsgröße (F4, E2).** Für jeden Teilcode gilt `(q−1)B ≤ 5·P_KR + (6/q)·Σ_c u(c)·k(c)`. Im Fenster ist der mit dem Würfelüberschuss gewichtete mittlere Würfeldefekt mindestens `(q−4)/C − 5/2`. (FC₀) ist gleichwertig zu (KD): Bei `U ≤ εB` liegt der Überschuss nicht zu einem festen Anteil in `K`-armen Würfeln. Das ist das gemischte Moment, das Helium vermutet hat, hier `Σ_c u(c)·k(c)`: Zahl der `K`-freien Flächen im Würfel mal Überschuss des Würfels.
3. **Packungsdefekt (F2).** Mit `(q+2)·U = (1+γ)B` ist `d ≥ (1 − O(1/q))·((1+γ)/γ)·Q`. Im Fenster ist `U ≥ (C/(C−1) − o(1))·B/(q+2)`. Fast perfekte Codes (`γ → 0`) scheiden aus. Für `γ ≥ 1` gibt das nur die bekannte Konstante 2; die Hamming-Fasern haben `γ ≈ 1`.
4. **MDS-Spuren (F1).** N19 gilt für jede Spur eines MDS-Codes mit Mindestabstand 3 über einem Alphabet der Größe `Q′`, `q < Q′ < 3q/2`, auch nichtlinear, für jedes `q` und jede Alphabetauswahl: `f(p) ≤ (q+1)(Q′−q+1)` und `d ≥ U₀·(3q−2Q′)/(2(Q′−q+1)) − |K₀ ∖ S|`. Solche Spuren gibt es für jedes große `q` mit `(1−o(1))q^q` Wörtern. Für `Q′ ≥ 3q/2` gibt es tiefe Löcher (`f = J`); diese Codes haben aber höchstens etwa `(4/9)q^q` Wörter.
5. **Negativbefund.** Mit Zählungen an Flächen und Dreierschnitten ist (KD) nicht zu schließen: Das Budget an `K`-armen Würfeln ist bei festem `ε` um den Faktor `≈ 4Cεq³` größer als der Bedarf, und ein `K`-leerer Teilwürfel bis zur Dimension `q+1` lässt sich durch einen MDS-Code aus `R` ohne inneren Überschuss füllen. Übrig bleibt die Lage „schwere Flächen in `K`-Mulden“. Einen Fast-Code, dessen Ergänzung billiger ist als die Schranken aus F1, habe ich nicht gefunden: Alle bekannten Codes mit `(1−ε)q^q` Wörtern sind MDS-Spuren mit `Q′ = (1+o(1))q` und fallen unter F1 und F4a.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **Kostenzerlegung:** `J·d = P_KR + O`; (FC₀) ⟺ „jede Knotenüberdeckung des Konfliktgraphen eines Fensterarrays hat mehr als `εB + d` Zeilen“ | hergeleitet (elementar); Zerlegung exakt nachgerechnet (15 Mengen) | geradeneinfach blockierend, `K ⊆ S` Code |
| **F1 (MDS-Spur):** `K₀ = K̃ ∩ ∏𝔸_i`, `K̃` MDS mit Mindestabstand 3 über `F`, `\|F\| = Q′`, `\|𝔸_i\| = q`. Jedes `p ∉ K₀` hat `f(p) ≤ f* = max{n(Q′−q), (n−1)(Q′−q+1)}`; jede blockierende Menge `S` hat `d ≥ U₀(J/f* − 1) − \|K₀ ∖ S\|` | C, Handbeweis; `f ≤ f*` vollständig nachgerechnet für 18 Familien (`q = 3 … 6`, `Q′ ≤ 11`, je zwei Fasern, alle Wörter) | jedes `q ≥ 2`, `Q′ > q`, `K̃` nicht notwendig linear; gerechnet nur lineare `K̃` |
| **F2 (Packungsdefekt):** `2qJ·d·(q−1)(nU−B) ≥ [(q−1)nU − 2nd]·[(q−1)B − 2nd]`, falls `(q−1)B ≥ 2nd`; also `d/Q ≥ (1−O(1/q))(1+γ)/γ` | C, Handbeweis; Rohform `2qJdN ≥ X(X−N)` und alle Zwischenschritte exakt nachgerechnet (15 Mengen); die geschlossene Form greift an keiner Testmenge (`d` zu groß) | geradeneinfach blockierend, `K ⊆ S` Code |
| **Lemma E (Entleerung):** In einer Fläche `F` der Richtung `{i,j}` haben höchstens `u(c)` Zeilen von `R` die Richtung `{j,l}` `K`-frei, `c` der Würfel `{i,j,l}` um `F` | C, Handbeweis (drei Zeilen); exakt nachgerechnet an jeder Fläche mit mindestens zwei Zeilen (15 Mengen) | `R` geradeneinfach, `K` Code; Deckung wird nicht gebraucht |
| **F4 (E1):** `(q−1)B + (q²+q−1)d + H₀ ≤ (5 − 4/q)·P_KR + (2/q)·Σ_F (m_F − 1)·Y(F)` | C, Handbeweis auf N14 (Nr. 371, B); alle fünf Teilschritte und (E1) exakt nachgerechnet (15 Mengen, Brüche) | geradeneinfach blockierend, `K ⊆ S` Code |
| **F4 (E2):** `(q−1)B ≤ 5·P_KR + (6/q)·Σ_c u(c)·k(c)` | C, Folgerung aus (E1); exakt nachgerechnet | wie (E1) |
| **F4a (gleichmäßiger Defekt):** `u(c) ≤ u` für alle Würfel ⟹ `(q−1)B ≤ (2u+5)·J·d`, also `d/Q ≥ 2(q−4)/(2u+5)` | C, Folgerung aus (E1); mit `u = max u(c)` exakt nachgerechnet | wie (E1) |
| **F4b (gewichteter Defekt):** `Σ_c u(c)k(c)/Σ_c k(c) ≥ (q−1)B/((q+2)(q+1)d) − 5/2`; für `d = cQ` mindestens `(q−4)/c − 5/2` | C, Folgerung aus (E2) | wie (E1) |
| Würfeldefekt der MDS-Spuren: `u(c) ≤ 2(Q′−q)`; Hamming-Fasern `u ≤ 2` | C, Handbeweis (Schubfach); nachgerechnet (18 Familien) | wie F1 |
| (FC₀) für jeden Code mit `u(c) < (q−4)/C − 5/2` in allen Würfeln (F4a), insbesondere für MDS-Spuren mit `Q′ − q < (q−4)/(2C) − 5/4`; für MDS-Spuren mit `Q′ − q = O(q^{0,525})` sogar `d = Ω(B/q^{0,53})` (F1) | Folgerungen | — |
| Ergänzungen bei `q = 3`: Faser `Q′ = 4` (18 Wörter) und Faser `Q′ = 5` (13 Wörter) lassen sich beide zu `CA(33; 3, 5, 3)` ergänzen; Faser `Q′ = 7` (8 Wörter) zu `N ≤ 34` | Zeugen in `witness/`, ohne Löser geprüft; Optimalität folgt aus N18 (d) bzw. `CAN(3,5,3) = 33` | einzelne Codes |
| Ergänzung der Hamming-Faser bei `q = 4` (164 Wörter): `302 ≤ N ≤ 362`; Spur `Q′ = 7` (89 Wörter): `N ≤ 400` | Zeugen geprüft; untere Schranke N19; `N ≥ 306` nur laut CP-SAT | einzelne Codes |
| (KD); (FC₀) | offen | — |

Notation wie in Nr. 302, 371: `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(n,2)`. `S ⊆ [q]^n` trifft jede Koordinaten-2-Fläche, ist geradeneinfach, `|S| = B + d`. `m_F = |S ∩ F|`. `K ⊆ S` ist ein Code mit Mindestabstand 3, `R = S ∖ K`, `U = B − |K|`, also `|R| = U + d`. Neu:

- `δ(p)` für `p ∈ R` zählt die Richtungen, deren Fläche durch `p` ein Wort von `K` enthält; `f(p) = J − δ(p)`. `δ_j(p)` zählt davon die Richtungen `{j, l}`. `Σ_j δ_j = 2δ`.
- `P_KR = Σ_{p∈R} δ(p)` ist die Zahl der Paare aus `K × R` im Abstand 2. `O = Σ_{F K-frei}(|R ∩ F| − 1)`. `P₂ = Σ_F C(|R ∩ F|, 2)`.
- Ein **Würfel** `c` ist ein Dreierschnitt: drei freie Spalten `{i,j,l}`, die übrigen fest. `u(c) = q − |K ∩ c|` ist sein **Defekt**, `k(c) = |S ∩ c| − q` sein Überschuss. Die Wörter von `K ∩ c` unterscheiden sich paarweise in allen drei Koordinaten; also `0 ≤ u(c) ≤ q`, und `c` hat in jeder seiner drei Richtungen genau `u(c)` `K`-freie Flächen. Je Tripel ist `Σ_c u(c) = U` und `Σ_c k(c) = d`.
- Für eine Fläche `F` der Richtung `{i,j}` und `l ∉ {i,j}` ist `c_l(F)` der Würfel `{i,j,l}` um `F`, und `Y(F) = Σ_l min(|R ∩ F|, u(c_l(F)))`.
- „Schwer“ steht ohne feste Schwelle für Flächen mit mindestens etwa `q/C` Zeilen (in Nr. 302: `m_F > (q−4)Q/d`). Die Sätze unten benutzen keine Schwelle.
- `g(p) = Σ_{x∼p}(1 − 1/cov(x))` ist das Guthaben aus N14, `H₀` die Zahl der Kugellöcher von `S`. `g_j(p)` ist der Anteil der `q − 1` Nachbarn von `p` auf der Achse `j`; `w_j(p) = Σ_{F∋p, j∈F}(m_F − 1)` summiert über die `n − 1` Flächen durch `p`, deren Richtung `j` enthält.

### 1. Zwei Umformulierungen

**Kostenzerlegung.** `K` belegt je Richtung genau `|K|` Flächen mit je einem Wort. Eine Zeile von `R` in einer solchen Fläche kostet eine Einheit, und eine `K`-freie Fläche mit `r` Zeilen kostet `r − 1`:

`J·d = P_KR + O`.

Das ist die naheliegende Form eines gemischten Moments zwischen `K`-Deckung und `R`-Masse. Sie ist eine Identität und gibt allein keine Schranke. Die Größe, die eine Ungleichung trägt, steht in §4.

**Knotenüberdeckung.** Sei `G(S)` der Graph der Zeilenpaare im Abstand 2. `S ∖ R` ist genau dann ein Code mit Mindestabstand 3, wenn `R` jede Kante trifft. Mit `τ(S)` für die kleinste Knotenüberdeckung hat der größte Teilcode `|S| − τ(S)` Wörter, und

> (FC₀) ⟺ Zu jedem `C` gibt es `ε > 0` und `q₀` mit `τ(S) > εB + d` für jedes geradeneinfache blockierende `S` mit `d ≤ CQ`, `q ≥ q₀`.

- Bekannt ist `τ(S) ≥ (1−o(1))·B/(q+2)` (N18 b) und ein Matching der Größe `≈ B/(2q)` (Nr. 303, P0). (FC₀) verlangt den Faktor `q` mehr.
- Jede Zeile kann Guthaben `g(p) ≤ (q+2)(q−1)` halten, gebraucht wird im Mittel `q − 1` (N14). (FC₀) sagt: Die Zeilen einer Überdeckung halten im Mittel nur `O(q)`. Das ist Nabenarmut in der Fassung „für eine Überdeckung, im Mittel“.
- Man darf `K` als größten Teilcode wählen. Dann liegt jede Zeile von `R` in einem Konflikt.

### 2. Packungsdefekt

**Satz F2.** Sei `(q−1)B ≥ 2nd`. Dann ist `nU > B`, und

`2qJ·d·(q−1)(nU − B) ≥ [(q−1)·nU − 2nd]·[(q−1)B − 2nd]`.

Mit `nU = (1+γ)B` und `d ≤ CQ` heißt das `d/Q ≥ (1 − O(1/q))·(1+γ)/γ`.

*Beweis.* (a) Die Kugeln vom Radius 1 um `K` sind disjunkt. Die Menge `Hol` der Wörter im Abstand `≥ 2` von `K` hat `q²B − |K|(q²+q−1) = U(q²+q−1) − (q−1)B` Elemente, und `R ⊆ Hol`.

(b) Für `p ∈ R` hat jeder Nachbar, der kein Loch ist, genau einen Nachbarn in `K`, und der hat Abstand 2 von `p`. Jedes Wort von `K` im Abstand 2 von `p` entsteht so aus genau zwei Nachbarn. Also hat `p` genau `h(p) = n(q−1) − 2δ(p)` Löcher als Nachbarn (N19 a), und keiner davon liegt in `R`.

(c) Für `x ∈ Hol ∖ R` sei `c(x)` die Zahl der Nachbarn in `R`. Dann `X := Σ_x c(x) = n(q−1)|R| − 2P_KR`. Zwei Nachbarn von `x` in `R` liegen auf verschiedenen Geraden durch `x`, haben Abstand 2, und jedes Paar im Abstand 2 hat genau zwei gemeinsame Nachbarn. Also `Σ_x C(c(x), 2) ≤ 2P₂`.

(d) Jede Fläche enthält höchstens ein Wort von `K`, also `P₂ + P_KR = Σ_F C(m_F, 2) ≤ (q/2)·Jd`.

(e) Mit `N = |Hol ∖ R| = (q−1)(nU − B) − d` und Jensen: `4P₂·N ≥ X(X − N)`. Aus `P_KR ≤ Jd` folgt `X ≥ n(q−1)U − 2nd`. Ist `N = 0`, so ist `X = 0`, also `(q−1)U ≤ 2d ≤ (q−1)B/n`, gegen Lemma 5a. Also `N > 0` und `nU > B`. `X(X−N)/N` wächst in `X` und fällt in `N`; einsetzen von `X ≥ (q−1)nU − 2nd` und `N ≤ (q−1)(nU − B)`. ∎

- Im Fenster ist `γ ≥ (1 − O(1/q))/(C − 1)`, also `U ≥ (C/(C−1) − o(1))·B/(q+2)`. Lemma 5a gibt nur `γ ≥ 1/(q+1)`.
- Mechanismus: `R` muss `(1+γ)(q−1)B` Nachbarinzidenzen in nur `γ(q−1)B` Löchern unterbringen. Bei `γ < 1` wird jedes Loch im Mittel mehr als zweimal getroffen, und Mehrfachtreffer kosten quadratisch.
- Für `γ ≥ 1` ist die lineare Zählung (`d ≥ (2−o(1))Q`) stärker. Die Hamming-Fasern haben `γ = 1 + q/(q+1)²`. F2 sagt über sie nichts Neues.
- F2 ist N15c in der Lesart des Fast-Code-Falls: Bei kleinem `U` muss jede Zeile von `R` fast alle Achsen sättigen.

### 3. Spuren von MDS-Codes

**Satz F1.** Sei `F` eine Menge mit `Q′ > q` Elementen und `K̃ ⊆ F^n` ein Code, der jede 2-Fläche von `F^n` genau einmal trifft (MDS, Mindestabstand 3). Seien `𝔸_1, …, 𝔸_n ⊆ F` mit `|𝔸_i| = q`, `X = ∏𝔸_i`, `K₀ = K̃ ∩ X`, `U₀ = B − |K₀|`.

(a) Jedes `p ∈ X ∖ K₀` liegt in höchstens `f* = max{n(Q′−q), (n−1)(Q′−q+1)}` Flächen von `X`, die `K₀` nicht treffen.

(b) Jede Menge `S ⊆ X`, die alle 2-Flächen von `X` trifft, hat `|S| − B ≥ U₀·(J/f* − 1) − |K₀ ∖ S|`.

(c) Jeder Würfel von `X` hat Defekt `u(c) ≤ 2(Q′ − q)` bezüglich `K₀`.

*Beweis.* (a) `p ∉ K̃`. Für `{i,j}` sei `w^{ij}` das Wort von `K̃` in der `F`-Fläche durch `p`. Die `X`-Fläche durch `p` ist genau dann `K₀`-frei, wenn `w^{ij}_i ∉ 𝔸_i` oder `w^{ij}_j ∉ 𝔸_j`.

Fall 1: `p` hat Abstand `≥ 2` von `K̃`. Dann weicht `w^{ij}` in `i` und in `j` von `p` ab. Für festes `i` und `j ≠ j′` ist `w^{ij}_i ≠ w^{ij′}_i`; sonst unterschieden sich zwei verschiedene Wörter von `K̃` nur in `j` und `j′`. Die Werte `w^{ij}_i` sind also für festes `i` verschieden, und höchstens `Q′ − q` von ihnen liegen außerhalb von `𝔸_i`. Jede freie Richtung wird einer ihrer beiden Spalten zugerechnet: höchstens `n(Q′−q)`.

Fall 2: `p` hat einen Nachbarn `w = p + (c − p_k)e_k` in `K̃`; er ist eindeutig. Dann ist `w^{kj} = w` für alle `j`, und die `n − 1` Richtungen `{k,j}` sind entweder alle frei (`c ∉ 𝔸_k`) oder alle belegt. Für `{i,j} ∌ k` gilt das Argument aus Fall 1 mit den `n − 1` Spalten `i ≠ k`: höchstens `(n−1)(Q′−q)`.

(b) Die `J·U₀` `K₀`-freien Flächen werden nur von Zeilen in `S ∖ K₀` getroffen, von jeder höchstens `f*`. Also `|S ∖ K₀| ≥ JU₀/f*`, und `|S| = |S ∩ K₀| + |S ∖ K₀|`.

(c) Der `F`-Würfel um `c` enthält genau `Q′` Wörter von `K̃`, paarweise in allen drei Koordinaten verschieden. Je Koordinate liegen höchstens `Q′ − q` davon außerhalb des Alphabets. ∎

- Für `Q′ = q + 1` ist `f* = 2q + 2`: Das ist N19 (b), jetzt ohne Körper, ohne Linearität und für jede Alphabetauswahl. Für `Q′ ≤ 2q` ist `f* = (q+1)(Q′−q+1)` und `J/f* = (q+2)/(2(Q′−q+1))`.
- **Robust.** (b) verlangt nicht `S ⊇ K₀`. Ein Fensterarray teilt mit keiner Hamming-Faser mehr als `|K₀| − U₀·(q−2)/4 + CQ` Zeilen. Wegen `U₀ ≈ 2B/q` sind das etwa `B/2`.
- **Fast-Codes für jedes `q`.** Sei `Q′` die kleinste Primzahlpotenz `≥ q + 1`. Ein Hamming-Code `[Q′+1, Q′−1, 3]`, gekürzt auf `n = q + 2` Spalten, zerlegt `[q]^n` in `Q′²` Spuren; die größte hat mindestens `B·(q/Q′)² = (1 − o(1))B` Wörter. Fast-Codes gibt es also für jedes große `q`, nicht nur auf der Folge `q = Q − 1` (Nr. 141); die Aussage von Vermutung K (`U = ω(q^{q−1})`) entscheidet das nur dort, wo `Q′ − q` beschränkt bleibt. Mit `Q′ − q = O(q^{0,525})` (Primzahllücken) gibt (b) für jede dieser Spuren `d ≥ (1−o(1))·U₀·q/(2(Q′−q+1)) = Ω(B/q^{0,53})`.
- **Grenze.** Für `Q′ ≥ 3q/2` ist `J/f* ≤ 1`, und (b) sagt nichts. Die Rechnung zeigt dort tiefe Löcher: `max f = J` bei `(q, Q′) = (4, 7), (4, 9), (5, 9), (5, 11), (6, 11)`. Diese Spuren haben nur etwa `B(q/Q′)² ≤ (4/9)B` Wörter. Der Mechanismus von N19 (flache Löcher) ist an `Q′ < 3q/2` gebunden und nicht an den Mindestabstand.
- Jeder Abstand-3-Code liegt in einem MDS-Code über einem größeren Alphabet, wenn man `Q′` groß genug wählt. Die Frage „welche Fast-Codes sind Spuren mit `Q′ < 3q/2`“ ist eine Einbettungsfrage vom Typ Evans. Ich habe sie nicht verfolgt.

### 4. Entleerung um schwere Flächen

**Lemma E.** Sei `F` eine Fläche der Richtung `{i,j}`, `l ∉ {i,j}` und `c` der Würfel `{i,j,l}` um `F`. Dann haben höchstens `u(c)` Zeilen von `R ∩ F` die Richtung `{j,l}` `K`-frei, und höchstens `u(c)` die Richtung `{i,l}`.

*Beweis.* Die Wörter von `K ∩ c` haben verschiedene `i`-Koordinaten; genau `u(c)` Werte fehlen. Die Fläche durch `r` in Richtung `{j,l}` ist `{x ∈ c : x_i = r_i}`. Sie ist genau dann `K`-frei, wenn `r_i` fehlt. Die Zeilen von `F` haben verschiedene `i`-Koordinaten. ∎

- Lesart: Eine Fläche mit `m` Zeilen aus `R` teilt sich mit ihren `q` Würfeln je nur `u(c)` freie Plätze. Liegen in jedem Würfel fast `q` Wörter von `K`, so stehen fast alle Zeilen von `F` in fast allen Richtungen `{j,l}` und `{i,l}` mit `K` im Konflikt, und jeder Konflikt kostet eine Einheit von `P_KR ≤ Jd`.
- Für eine einzelne Zeile (`m = 1`) sagt das Lemma nichts. Tiefe Löcher sind lokal erlaubt; teuer wird erst ihre Häufung in einer Fläche.

**Satz F4.** Für jeden Code `K ⊆ S` mit Mindestabstand 3 gilt

(E1) `(q−1)B + (q²+q−1)d + H₀ ≤ (5 − 4/q)·P_KR + (2/q)·Σ_F (m_F − 1)·Y(F)`,

(E2) `(q−1)B ≤ 5·P_KR + (6/q)·Σ_c u(c)·k(c)`.

Vorausgesetzt ist nur, dass `S` geradeneinfach ist und alle Flächen trifft; `|K|` und `d` sind beliebig.

*Beweis.* Nach N14 ist die linke Seite von (E1) gleich `Σ_{p∈S} g(p)`, und `g(p) = Σ_j g_j(p)`. Der Nachbar von `p` mit `j`-Koordinate `a` hat `cov − 1 = ρ` weitere Nachbarn in `S`; das sind die Zeilen im Abstand 2 von `p`, die in `j` den Wert `a` haben. Er trägt `ρ/(ρ+1) ≤ min(1, ρ/2)` bei, und `Σ_a ρ = w_j(p)`. Also `g_j(p) ≤ min(q − 1, w_j(p)/2)`.

(i) Zeilen von `K`. `g(k) ≤ ½Σ_j w_j(k) = Σ_{F∋k}(m_F − 1)`. Jede Fläche enthält höchstens ein Wort von `K`, also `Σ_{k∈K} g(k) ≤ Σ_{F∩K≠∅}(m_F − 1) = P_KR`.

(ii) Ein Paar `(r, j)` mit `r ∈ R` heiße **gut**, wenn `δ_j(r) ≥ q/2`, sonst **arm**. Wegen `Σ_{r,j} δ_j(r) = 2P_KR` gibt es höchstens `4P_KR/q` gute Paare, und jedes hält `g_j(r) ≤ q − 1`.

(iii) Sei `(r, j)` arm und `F ∋ r` eine Fläche der Richtung `{i,j}`. Von den `n − 1` Richtungen `{j,l}` sind an `r` mehr als `q/2 + 1` frei, also mehr als `q/2` mit `l ∉ {i,j}`. Nach Lemma E ist die Zahl der Paare (Zeile von `R ∩ F`, `l`) mit freier Richtung `{j,l}` höchstens `Y(F)`. Also hat `F` höchstens `2Y(F)/q` Zeilen, die an der Achse `j` arm sind, und ebenso an der Achse `i`. Damit

`Σ_{(r,j) arm} g_j(r) ≤ ½·Σ_{(r,j) arm} w_j(r) ≤ ½·Σ_F (m_F − 1)·4Y(F)/q`.

(i) bis (iii) zusammen geben (E1). Zu (E2): `Y(F) ≤ Σ_l u(c_l(F))`, die Paare `(F, l)` entsprechen den Paaren (Würfel, Fläche darin), und die Flächen einer Richtung in `c` haben zusammen Überschuss `k(c)`. Also `Σ_F (m_F − 1)·Y(F) ≤ 3·Σ_c u(c)·k(c)`. ∎

- Der Beweis braucht keine Schwelle zwischen leichten und schweren Flächen. Guthaben an armen Paaren wird über den Überschuss der Flächen abgerechnet, in denen sie liegen, und dort erlaubt Lemma E nur `2Y(F)/q` arme Zeilen je Achse.
- Für `u(c) = q` überall (kein Code) wird (E1) zu `(q−1)B ≤ 2·Σ_F m_F(m_F − 1)`. Das ist die Zählung erster Ordnung bis auf den Faktor 2. Der Gewinn liegt allein in `Y(F) < q·m_F`.

**Folgerung F4a (gleichmäßiger Defekt).** Ist `u(c) ≤ u` für alle Würfel, so ist

`(q−1)B ≤ (2u+5)·J·d`, also `d/Q ≥ 2q²(q−1)/((q+2)(q+1)(2u+5)) ≥ 2(q−4)/(2u+5)`.

*Beweis.* `Y(F) ≤ qu`, `Σ_F (m_F − 1) = Jd`, `P_KR ≤ Jd` in (E1). ∎

- **Lemma Z gilt im gleichmäßigen Fast-Code-Fall.** Im Fenster `d ≤ CQ` hat jeder Teilcode `K ⊆ S` einen Würfel mit `u(c) ≥ (q−4)/C − 5/2`. Aus `u(c) ≤ u` für alle Würfel folgt `U ≤ (u/q)B`; die Voraussetzung ist also „`|K| ≥ (1−ε)B` mit `ε = u/q`, gleichmäßig in jedem Dreierschnitt“, und die Folgerung ist `d ≥ (1−o(1))·Q/ε`. (FC₀) ist dieselbe Aussage mit dem Mittel statt des Maximums.
- Die Voraussetzung ist lokal und prüfbar. Sie braucht keine Einbettung in einen MDS-Code. Mit F1 (c) erfasst sie jede MDS-Spur mit `Q′ − q < (q−4)/(2C) − 5/4`; für die Hamming-Fasern (`u ≤ 2`) gibt sie `d ≥ (2(q−4)/9)·Q`, also Ordnung `B/q`. F1 ist dort um den Faktor `q` stärker, aber an die Einbettung gebunden.

**Folgerung F4b (gewichteter Defekt).** `Σ_c u(c)·k(c) ≥ (q/6)·[(q−1)B − 5Jd]`. Wegen `Σ_c k(c) = C(n,3)·d` ist

`Σ_c u(c)k(c) / Σ_c k(c) ≥ (q−1)B/((q+2)(q+1)·d) − 5/2`, für `d = cQ` also mindestens `(q−4)/c − 5/2`.

- Das ungewichtete Mittel des Defekts ist `qU/B = εq`. Im Fast-Code-Fall mit `ε < 1/C` sind Überschuss und Defekt positiv korreliert, mindestens mit dem Faktor `(1−o(1))/(Cε)`. Wären sie unkorreliert, so wäre (FC₀) mit jedem `ε < 1/C` bewiesen.
- Schärfer aus (E1): Das mit `m_F − 1` gewichtete Mittel von `Y(F)/q` über alle Flächen ist mindestens `(q−4)/c − 5/2`. `Y(F)/q` ist das Mittel von `min(|R ∩ F|, u(c))` über die `q` Würfel um `F`. Überschuss liegt also in Flächen mit mindestens etwa `q/c` Zeilen (das ist Nr. 302), **und** in den Würfeln um diese Flächen fehlen im Mittel mindestens etwa `q/c` Wörter von `K`. Ich nenne das eine **`K`-Mulde**.

### 5. Was (FC₀) noch verlangt, und warum Zählen nicht reicht

Nach F4b folgt (FC₀) aus:

> **(KD)** Zu jedem `C` gibt es `ε > 0` und `q₀`, sodass für `q ≥ q₀`, jedes geradeneinfache blockierende `S` mit `d ≤ CQ` und jeden Code `K ⊆ S` mit Mindestabstand 3 und `|K| ≥ (1−ε)q^q` gilt: `Σ_c u(c)·k(c) < (q/(2C))·C(n,3)·d`.

(KD) ist zu (FC₀) gleichwertig (unter (FC₀) gibt es solche `K` nicht). Der Gewinn ist die Form: nicht mehr „es gibt keinen großen Code“, sondern „Überschuss liegt nicht in `K`-armen Würfeln“. Das ist Fables (SK) aus §7 dort („Schnitt gegen Packung“), auf Dreierschnitten und mit bewiesener Schwelle.

**Budget.** Ein Würfel heiße `K`-arm, wenn `u(c) ≥ u₀ = q/(2C)`. Je Tripel gibt es höchstens `U/u₀ = 2Cε·q^{q−1}` arme Würfel. Nach F4b liegt mindestens der Anteil `1/(2C) − o(1)` des Überschusses in armen Würfeln; da `k(c) ≤ q² − q`, braucht das je Tripel nur etwa `d/(2Cq²) = q^{q−4}/2` Würfel. Vorrat und Bedarf unterscheiden sich um den Faktor `4Cεq³`. Bei festem `ε` ist das Budget nicht bindend.

**`K`-leere Teilwürfel kosten innen nichts.** Sei `Z` ein Teilwürfel mit `τ ≤ q + 1` freien Spalten ohne Wort von `K`. Für Primzahlpotenzen `q` gibt es einen MDS-Code `[τ, τ−2, 3]_q`; mit ihm trifft `R` jede Fläche von `Z` genau einmal. Alle Dreierschnitte in `Z` haben dann `u = q` und `k = 0`. Großer Defekt allein erzwingt also keinen Überschuss. Der Überschuss kommt aus der Kugelbilanz in voller Dimension `q + 2` (N14) und kann sich erst an den Rändern solcher Bereiche zeigen. Das ist die Scheibe aus Nr. 371 §5.

**Extremfall.** Ein `K`-leerer Würfel, den `R` mit einem lateinischen Quadrat füllt (Typ H aus Nr. 314), hat `u = q`, `k = q² − q` und `3q` volle Flächen. Er erreicht `u·k` maximal und ist mit Lemma E verträglich, sobald auch die `q − 1` weiteren Würfel um jede seiner Flächen `K`-arm sind. Die Entleerung pflanzt sich von der Fläche auf ihre Würfel fort, aber nicht weiter: Eine einzelne Zeile von `R` in einem armen Würfel muss in keiner schweren Fläche liegen, und Lemma E sagt für `m = 1` nichts. Flächen mit `m ≈ q/C` Zeilen lassen außerdem `(q − m)²` Positionen frei, auf denen die Zeilen über den Nachbarflächen ohne Konflikt mit `F` stehen können.

**Was ein Beweis brauchen würde.** Eine Aussage, die Mulden wachsen lässt: „In einem `K`-armen Würfel um eine schwere Fläche liegt ein fester Anteil der Zeilen von `R` wieder in schweren Flächen anderer Richtungen.“ Dann wäre die Menge der Zeilen in schweren Flächen unter Nachbarschaft fast abgeschlossen und hätte `Ω(B)` Elemente, gegen `|R| ≤ εB + d`. Die bekannten Bilanzen erzwingen das nicht: Die `u(c)` Zeilen, die `R` in einem überschussfreien armen Würfel stellt, bilden mit `K ∩ c` eine Transversale und haben dort keinen Konflikt. Die Kopplung müsste über mindestens fünf Spalten laufen, wie in Folgerung 3 zu Nr. 371 §3.

**Zum gemischten Moment (Helium, Teil 2 Punkt 2).** Die Vermutung trifft in dieser Form zu: Die Kopplungsgröße ist `Σ_c u(c)k(c)`, also Deckung durch `K` (Zahl der `K`-freien Flächen je Richtung im Würfel) mal Überschussmasse. Auf Flächen statt Würfeln ist das Moment die Identität aus §1 und trägt nichts. Bewiesen ist die untere Schranke (E2). Die obere fehlt; sie ist (KD).

**Billigere Codes als Hamming-Fasern.** Gesucht war ein Code mit `(1−ε)q^q` Wörtern, dessen Ergänzung weniger kostet als `B(q−2)/(4(q+1))`. Befund:

- Jede MDS-Spur mit `Q′ < 3q/2` kostet `Ω(U₀·q/(Q′−q))` (F1), jeder ihrer großen Teilcodes ebenso (F1 b).
- Streicht man aus einem Fast-Code `K₀` Wörter, so werden die gestrichenen Wörter tiefe Löcher. Die `K₀`-freien Flächen bleiben aber zu decken, und F1 (b) rechnet die Streichung eins zu eins an.
- Die vorhandenen Arrays sind weit vom Fast-Code-Fall. In `CA(4250; 5, 7, 5)` hat jeder Teilcode höchstens `0,70·B` Wörter (Matchingschranke, §6). In Netzrückzügen sind die Konflikte zwischen zwei Fasern reguläre bipartite Graphen; ein Teilcode enthält aus zwei benachbarten Fasern zusammen höchstens `Q` Wörter (Überschlag, nicht ausgeführt).
- Tiefe Löcher in großer Zahl gibt es bei den Spuren mit `Q′ ≥ 3q/2`. Bei `q = 3` lässt sich die Spur mit 13 Wörtern (`Q′ = 5`) zu einem optimalen `CA(33)` ergänzen, mit `d = 6` wie die Hamming-Faser mit 18 Wörtern. Bei `q = 4` siehe §6.

Ein Fast-Code mit billiger Ergänzung ist das nicht: Diese Spuren haben weniger als die Hälfte von `B`. Im Bereich `|K| ≥ (1−ε)B` kenne ich keinen Code, der F1 und F4a entgeht.

### 6. Rechnungen

[`check.py`](../../scripts/fernziel/lemma_z_fc0/check.py), Ausgabe [`output.txt`](../../scripts/fernziel/lemma_z_fc0/output.txt). Ganze Zahlen und Brüche; Gleitkomma nur bei den angezeigten Quotienten. Keine Suche.

- **Teil A.** Acht geradeneinfache blockierende Mengen: `CA(33)`, `CA(35)`, `CA(45)` plus und minus (`q = 3`), `CA(4250; 5, 7, 5)`, drei ausgedünnte Paritätsmengen (`q = 3, 4, 5`, Seed `20261224 + q`). Sechs weitere vorhandene Arrays sind nicht geradeneinfach und werden übersprungen. `K` ist ein gierig gebildeter Teilcode. Geprüft: Kostenzerlegung, alle Schritte (a) bis (e) von F2 und die Rohform, Lemma E an jeder Fläche mit mindestens zwei Zeilen, N14 als Summe der `g_j(p)` in Brüchen, `g_j ≤ min(q−1, w_j/2)` je Zeile und Achse, die Teilschritte (i) bis (iii), (E1), (E2) und F4a mit `u = max u(c)`. Dazu ein gieriges Konfliktmatching als obere Schranke für jeden Teilcode.
- **Teil B.** 18 Spurfamilien (`q = 3 … 6`, `Q′ ∈ {4, 5, 7, 8, 9, 11}`, verschiedene Alphabete und Spaltenwahlen), je die größte und die kleinste Faser, alle `q^{q+2}` Wörter: Zerlegung, Mindestabstand, `max f ≤ min(f*, J)`, `max u(c) ≤ 2(Q′−q)`, Untergrenze `⌈JU₀/max f⌉` für jede Ergänzung.
- **Teil C.** Die zehn Ergänzungen aus `witness/`: Deckung für alle; die sieben geradeneinfachen als `S = K ∪ R` mit `K` = Faser durch dieselben Kontrollen wie Teil A.

Zusammen 677 604 Einzelkontrollen in `check.py` an 15 Mengen (8 aus Teil A, 7 aus Teil C) und 18 Spurfamilien, dazu 207 in [`check2.py`](../../scripts/fernziel/lemma_z_fc0/check2.py). `check2.py` rechnet N14, (E1), (E2) und die Rohform von F2 ein zweites Mal direkt aus den Definitionen (Hamming-Abstände, eigene Gruppierung, anders gewähltes `K`). Keine Kontrolle schlägt fehl.

| Menge | `d/Q` | `\|K\|` (gierig) | jeder Teilcode `≤` | `P_KR/Jd` | Mittel `u` | Mittel `u`, nach `k` gewichtet |
|---|---:|---:|---:|---:|---:|---:|
| `CA(33; 3, 5, 3)` | 2 | 15 | 18 | 0,800 | 1,333 | 1,400 |
| `CA(35; 3, 5, 3)` | 2,67 | 13 | 19 | 0,550 | 1,556 | 1,712 |
| `CA(4250; 5, 7, 5)` | 9 | 859 | 2172 `= 0,695 B` | 0,316 | 3,626 | 3,915 |
| ausgedünnt, `q = 5`, `N = 7151` | 32,21 | 669 | 3585 | 0,259 | 3,930 | 3,941 |

Kein Array liegt im Fenster; die Tabelle prüft die Sätze, nicht die Asymptotik. An den vorhandenen Arrays ist der Defekt fast unkorreliert mit dem Überschuss.

| `q` | `Q′` | Alphabet | `\|K₀\|` | `\|K₀\|/B` | max `f` | `f*` | `J` | max `u` | `2(Q′−q)` | jede Ergänzung: `d/B ≥` |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 4 | `F*` | 18 | 0,667 | 6 | 8 | 10 | 1 | 2 | 0,222 |
| 4 | 5 | `F*` | 164 | 0,641 | 10 | 10 | 15 | 2 | 2 | 0,180 |
| 4 | 7 | `{0,1,2,3}` | 89 | 0,348 | 15 | 20 | 15 | 4 | 6 | 0 |
| 4 | 8 | `F_2`-Unterraum | 128 | 0,500 | 10 | 25 | 15 | 2 | 8 | 0,250 |
| 5 | 7 | `{0,…,4}` | 1601 | 0,512 | 18 | 18 | 21 | 4 | 4 | 0,081 |
| 5 | 8 | `{0,…,4}` | 1255 | 0,402 | 19 | 24 | 21 | 5 | 6 | 0,063 |
| 5 | 9 | `{0,…,4}` | 981 | 0,314 | 21 | 30 | 21 | 5 | 8 | 0 |
| 6 | 7 | `F*` | 34 278 | 0,735 | 14 | 14 | 28 | 2 | 2 | 0,265 |
| 6 | 8 | `{0,…,5}` | 26 256 | 0,563 | 19 | 21 | 28 | 4 | 4 | 0,207 |
| 6 | 9 | `{0,…,5}` | 20 898 | 0,448 | 22 | 28 | 28 | 6 | 6 | 0,151 |
| 6 | 11 | `{0,…,5}` | 14 266 | 0,306 | 28 | 42 | 28 | 6 | 10 | 0 |

- `f*` wird angenommen (`Q′ = q+1` bei `q = 4, 6`; `(5, 7)`), ebenso `2(Q′−q)`. F1 (a) und (c) sind scharf.
- Die Zeile `(4, 8)` ist ein linearer Fall: Das Alphabet ist ein `F_2`-Unterraum von `F_8`, die Faser ein affiner Raum mit 128 Wörtern, und `max f = 10` liegt weit unter `f*`.

**Ergänzungen** ([`solve.py`](../../scripts/fernziel/lemma_z_fc0/solve.py), CP-SAT, Mengenüberdeckung; nicht Teil von `run_all.sh`). „einfach“ verlangt `R` in den Löchern von `K` und ohne Abstand 1; „beliebig“ lässt jedes Wort außerhalb von `K` zu.

| Code | `\|K\|` | Fassung | `\|R\|` gefunden | `N` | `\|R\| ≥` laut CP-SAT | `N ≥` bewiesen | `P_KR` | `O` |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| `q = 3`, `Q′ = 4`, `F*` | 18 | einfach | 15 | 33 | 15 (optimal) | 33 (N18 d) | 60 | 0 |
| `q = 3`, `Q′ = 5`, `{0,1,2}` | 13 | einfach | 20 | 33 | 20 (optimal) | 33 (`CAN(3,5,3) = 33`, CKRS) | 40 | 20 |
| `q = 3`, `Q′ = 7`, Quadrate | 8 | einfach | 27 | 35 | 26 | 33 | 36 | 44 |
| `q = 3`, `Q′ = 7`, Quadrate | 8 | beliebig | 26 | 34 | 24 | 33 | — | — |
| `q = 4`, `Q′ = 5`, `F*` | 164 | einfach | 198 | 362 | 142 | 302 (N19) | 1164 | 426 |
| `q = 4`, `Q′ = 5`, `F*` | 164 | beliebig | 199 | 363 | 118 | 302 (N19) | — | — |
| `q = 4`, `Q′ = 7`, `{0,1,2,3}` | 89 | einfach | 315 | 404 | 181 | 293 (Nr. 219) | 1018 | 1202 |
| `q = 4`, `Q′ = 7`, `{0,1,2,3}` | 89 | beliebig | 311 | 400 | 177 | 293 (Nr. 219) | — | — |

- Bei `q = 3` ist die Hamming-Faser mit 18 Wörtern Teil eines optimalen `CA(33)`, und der ganze Überschuss ist Konflikt zwischen `K` und `R` (`O = 0`). Das beantwortet die offene Randfrage aus Nr. 371 §5: N18 (d) ist für diese Faser scharf. Die Spur mit 13 Wörtern liegt ebenfalls in einem optimalen Array.
- Bei `q = 4` liegt die kleinste Ergänzung der Hamming-Faser zwischen 302 und 362 Zeilen (untere Schranke 306 nur laut CP-SAT). Die bekannte Obergrenze für `CAN(4, 6, 4)` ist 328. Ob „Hamming-Faser plus Ergänzung“ sie erreicht, entscheidet die Rechnung nicht; die gefundenen Ergänzungen tun es nicht.
- Die Spur mit `Q′ = 7` (89 Wörter, tiefe Löcher mit `f = J`) ist in dieser Rechnung nicht billiger als die Hamming-Faser: 400 gegen 362 Zeilen. Der Löser ist bei beiden weit von einem Optimalitätsbeweis; die Zahlen sind obere Schranken.
- `Q′ = 8` und `Q′ = 9` bei `q = 4` sind nicht gelaufen (nach `Q′ = 7` abgebrochen, kein Befund).

Python 3.13.18, NumPy 2.5.3, OR-Tools 9.15 (nur `solve.py`), Intel Xeon 2,10 GHz, vier Kerne. `check.py`: ein Prozess, 14 s; `check2.py`: unter 1 s; beide Ausgaben bytegleich wiederholt. `solve.py`: vier Threads, je Fall höchstens 400 s Wanduhr (bei `q = 3` 20 s), Protokoll in `solve_log.txt`. Kein Suchlauf nach einem Tabellenarray; kein Kandidat unterbietet eine bekannte Obergrenze.

```bash
cd scripts/fernziel/lemma_z_fc0
./run_all.sh
```

### 7. Urteil

**Zur Frage.** Bewiesen ist (FC₀) damit nicht. N19 überträgt sich auf zwei Wegen: über die Einbettung in einen MDS-Code mit `Q′ < 3q/2` (F1, Kosten `Ω(B)` bis `Ω(B/q^{0,53})`) und, ohne Einbettung, über den gleichmäßigen Würfeldefekt (F4a, Kosten `Ω(B/(uq))`). Auf beliebige Codes mit `(1−ε)q^q` Wörtern überträgt es sich so nicht: Der Mittelwert des Defekts sagt nichts über die Würfel um die schweren Flächen, und genau dort muss der Defekt groß sein (F4b).

**Die Struktur fast maximaler Codes.** Nahe der Kugelpackungsschranke ist der Fall geschlossen (F2): Im Fenster ist `U ≥ (C/(C−1) − o(1))·B/(q+2)`. Darüber hinaus trägt die Packungsschranke mit Defekt nicht, weil die Löcher von `K` dann zahlreicher sind als die Nachbarn von `R`.

**Die Lückenstruktur.** Die `K`-freien Flächen können im Fast-Code-Fall nicht gleichmäßig verteilt sein; sie müssen sich um die Flächen mit Überschuss häufen (Mulden). Das ist die neue Strukturaussage. Sie macht (FC₀) zu (KD) und zeigt zugleich, dass Zählungen bis zu Dreierschnitten (KD) nicht entscheiden.

**Was das für Lemma Z heißt.** Die offene Kette bleibt (St) und (FC₀). (FC₀) hat jetzt drei gleichwertige Formen: kein großer Code; keine kleine Knotenüberdeckung; Überschuss nicht in `K`-armen Würfeln. Für jede bekannte Familie von Fast-Codes ist (FC₀) bewiesen. Offen ist der Fall eines Codes, der im Mittel fast MDS ist und dessen Defekt sich in Mulden um die `Θ(B/q)` schweren Flächen sammelt. Ein solcher Code ist nicht bekannt. Ausschließen kann ich ihn nicht.

## Teil 2. Drei weiterführende Punkte

1. **Muldenwachstum (offen).** Zu zeigen oder zu widerlegen: In einem `K`-armen Würfel um eine schwere Fläche liegt ein fester Anteil der Zeilen von `R` in schweren Flächen anderer Richtungen. Ein Ja gäbe (KD). Erster Test: der Würfel vom Typ H mit seinen `3q(q−1)` Nachbarwürfeln; dort sagt Lemma E, dass alle Nachbarwürfel arm sein müssen, und die Frage ist, was `R` in ihnen tut.
2. **Lemma E im Schnitt-LP (mittel).** Lemma E und (E1) sind Aussagen über Dreierschnitte, in denen jede Zeile die Marke „in `K`“ oder „in `R`“ trägt. Zu prüfen ist, ob Astras LP (Nr. 314 §6) mit dieser Marke, mit (N-W) und mit der Nebenbedingung `|R| ≤ εB` noch eine Lösung der Ordnung `Q` hat. Ich habe das nicht angesetzt; ob die Marke in `L_4` linear führbar ist, ist offen.
3. **`q = 4` messen (klein).** Die Hamming-Faser mit 164 Wörtern hat `u ≤ 2`. Ihre kleinste Ergänzung liegt zwischen 302 und 362 Zeilen (§6). Ein exakter Wert und der größte Teilcode eines geradeneinfachen Arrays nahe 328 würden zeigen, ob die Gestalt „Code plus Naben“ von `CA(33)` bei `q = 4` weiterlebt.

## Credit

Reduktion R″, N14–N19, (SK), Zählprofil: Fable (Nr. 371). Naben-Dichotomie und R′: Fable (Nr. 302). (P0): Dot (Nr. 303). Lemma 5a: Fable und ChatGPT (Nr. 139). Hamming-Fasern: ChatGPT (Nr. 141). Typen O, P, D, H und `L_4`: Astra (Nr. 314). Gemischtes Moment `Σ_F k_F w_F`: Sol (Nr. 370). Vermutung, dass ein gemischtes Moment zwischen `K`-Deckung und `R`-Überschuss die Kopplungsgröße ist: Helium (Gegenlese K1/K2, Teil 2). Kostenzerlegung, Überdeckungsform, F1, F2, Lemma E, F4 mit (E1) und (E2), F4a, F4b, (KD), Budgetrechnung, Rechnungen: Claude Code, dieser Auftrag.
