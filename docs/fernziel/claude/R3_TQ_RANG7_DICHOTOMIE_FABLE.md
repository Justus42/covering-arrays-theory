> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 21:14
> - Batch: Auftrag claude:msgbatch_013J8MPLyR4QZchHcCj7Kpny, abgegeben 11.12.2026, 19:34, fertig 11.12.2026, 19:37
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 194.378 · Ausgabe 9.756 (davon Denken 1.664)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,97 US-$ (Eingabe 194.378 × 4 $/M, Ausgabe inkl. Denken 9.756 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 194.361 Tokens (Ursprung: Eingabe 66.361, Ausgabe 128.000), gemeldet 194.378
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Rang 7 über eine Strukturdichotomie: nicht geschlossen, kein Hindernis gefunden

**Status:** Beweisvorschläge, von Hand gerechnet, kein Code ausgeführt, nicht gegengelesen. Nur Rang 7, nur `F_q`-lineare Hülle.

**Kernbefund:** Z-T in Rang 7 ist nicht bewiesen, und ich habe keine Lage gefunden, die (I) und (II) zugleich verletzt. Es greift der zweite Abbruchfall, die Stelle steht in §5.3. Als Beweisschema bricht die Dichotomie an zwei Punkten:
- **Unterraummaße trennen die Fälle nicht.** Das vierte Moment scheitert bei `Θ(q²)` Richtungen in einer Hyperebene, und genau dort gewinnt Lemma S nichts mehr (`κ = q²`). Koplanare Quadrupel lassen sich zudem nicht durch Richtungszahlen in Unterräumen beschränken (`F₂`-verdrehte Lage).
- **Es fehlt ein Umkehrsatz.** Die seltenen Frequenzen lassen sich immer auf „fast injektive" Formen reduzieren (Satz R). Offen ist, ob deren Kollisionen über `Θ(q²)` Richtungen wandern können.

| Teilfrage | Ergebnis | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| 1: Konzentrationsmaß | `K_u` (max. Richtungszahl in `u`-dim. Unterräumen) trennt nicht: `F₂`-verdreht hat `K_u < 4q` für `u ≤ 4` und trotzdem `q·P(m<2) ≥ (q−1)/(8q)`. Exakt für den Momentweg: `t₂, u₂, u₃′`. Exakt für den Tail: Zahl der fast injektiven Formen `\|J_N\|`. | C | §2 |
| 2a: viertes Moment, bereinigte Formel | `M4 = B + 36p²(1−p)(1−2p)·t₂ + 24p²(1−p)(1−3p)·u₂ + 24p³(1−p)·u₃′`, alle Koeffizienten positiv ab `q ≥ 4` | C; exakt prüfbar an den 22 Histogrammen (zwei Zeilen von Hand geprüft) | §3 |
| 2b: Fall (II) | **Satz M:** `t₂+u₂ = o(q⁵)` und `u₃′ = o(q⁶)` ⇒ kein `W` im Fenster. Notwendig dafür: `K₃ = o(q^{3/2})`, `K₄ = o(q^{7/4})`, `K₅ = o(q²)`. | C (hängt an Nr. 74) | §3 |
| 2c: Schranken für abhängige Tripel/Quadrupel | `t₂ ≤ K₂k²/6`, `u₂ ≤ K₂²k²/24`, `u₃′ ≤ K₃k³/24`. Die letzte ist schon bei `K₃ = 4` von der Ordnung `q⁶` und damit wertlos; `F₂`-verdreht hat `u₃′ ≥ C(q²/4,3)/4`. | C | §3 |
| 2d: höhere Momente | Ab dem sechsten Moment nie brauchbar: Die Nullform allein trägt `q^{−6}(k−μ)^{2r}` bei. | C | §3 |
| 3a: Fall (I), allgemeine Reduktion | **Satz R:** Schwere Richtungen sind immer billig. Es bleibt die Energie auf `J_N = {f : weniger als N kollidierende Punktpaare}`. | C | §1 |
| 3b: billige Klassen | Z-T gilt, wenn alle bis auf `o(q)` Punkte in einem affinen Vierraum liegen, oder auf `o(√q)` Geraden plus `o(q)` Punkten, oder wenn ein „fester Kern" existiert. | C | §4 |
| 3c: notwendige Bedingung, schärfer als Nr. 79 | Im Fenster: mindestens `q²/(4C₀)` Richtungen `v`, jede mit mindestens `q³/(2C₀²)` Formen in `v^⊥`, die weniger als `16C₀²` Punktpaare kollidieren lassen. | C | §1 |
| 4a: Hindernissuche | Keine Lage gefunden, die (I) und (II) verletzt. | Skizze | §5.2 |
| 4b: Nebenbefund | Neue Gegenfamilie zum Zählweg über **Primkörpern**: `space3` (verdrehte Kubik) für `q ≡ 2 mod 3` hat `k = q(q+1)/2` und `q·P(m<4) ≥ (q−1)²(q−2)/q³ → 1`. Kein Gegenmodell zu Z-T (`δ > q⁴/4`). | C; am `q=11`-Histogramm prüfbar | §5.1 |
| 4c: offene Stelle | Wandernde Kollisionen fast injektiver Formen. Ansatzpunkt: Potenzsummen-Relation. | offen; Relation C, Hyperflächenaussage Skizze | §5.3 |

## 0. Bezeichnungen

Wie in FT und Satz G, mit `|C| = q+1`. Zusätzlich:
- `μ(v)` ist die Zahl der Punktpaare von `C` mit Richtung `v`. Es gilt `Σ_v μ(v) = q(q+1)/2`.
- `N(f)` ist die Zahl der Punktpaare mit `f(c) = f(c′)`, also `N(f) = Σ_{v∈D, f(v)=0} μ(v) ≥ m(f)`.
- `J_N = {f : N(f) < N}`.
- `K_u = max_{dim U=u} |D ∩ U|`.
- `t₂`, `u₂` wie in Rang 7 Moment §2.
- `u₃′` ist die Zahl der Vierermengen in `D` vom Rang 3 ohne kollineares Tripel.

## 1. Satz R: Reduktion auf fast injektive Formen

**Satz R.** Für alle `h, M > 0` gilt

`S ≤ E[X·1_{J_{hM}}] + (q²−1)δ/2 · (1/h + 1/M)`.

*Beweis.*
1. Sei `D_M = {v : μ(v) ≥ M}`. Dann ist `|D_M| ≤ q(q+1)/(2M)`.
2. FT (2) je Richtung gibt `E[X·1_{Φ(D_M)}] ≤ (q²−1)δ/(2M)`.
3. FT (6) mit `k ≤ q(q+1)/2` gibt `E[X·1_{m≥h}] ≤ (q²−1)δ/(2h)`.
4. Eine Form mit `m < h` außerhalb `Φ(D_M)` annulliert weniger als `h` Richtungen, jede mit `μ < M`. Also ist `N(f) < hM`. □

**Folgerungen im Fenster** (`δ ≤ C₀q³`, `h = M = 4C₀`, `N = 16C₀²`):
- `E[X·1_{J_N}] ≥ (q−1)q³(3q−1)/4`.
- Wegen `X ≤ δ²` folgt `|J_N| ≥ (q−1)q³(3q−1)/(4C₀²)`.
- **(N1)** Für `q ≥ 5` gibt es mindestens `q²/(4C₀)` Richtungen `v` mit `μ(v) < N` und `|J_N ∩ v^⊥| ≥ q³/(2C₀²)`.

*Beweis von (N1).* Setze `e_v = E[X·1_{J_N ∩ v^⊥}]`. Dann ist `Σ_v e_v ≥ E[X·1_{J_N}]`, weil jede Form eine Richtung annulliert. Richtungen mit `e_v < q³/2` tragen zusammen höchstens `q⁴(q+1)/4` bei. Der Rest ist mindestens `q³(2q²−5q+1)/4`, und jede Richtung trägt weniger als `C₀q³`. Aus `e_v ≤ δ²|J_N ∩ v^⊥|/q⁶` folgt die zweite Schranke. □

Die seltenen Frequenzen sind also ohne Verlust Formen, die auf `C` bis auf `O(C₀²)` Paare injektiv sind. Ein Gegenmodell braucht `Θ(q²)` Richtungen, die jeweils von `Θ(q³)` solcher Formen annulliert werden.

## 2. Teilfrage 1: Konzentrationsmaß

**`K_u` trennt nicht.**
- Nr. 73: `K₃ ≥ q²/4 − q + 2`. Das ist konzentriert, und Lemma S greift.
- `F₂`-verdreht: Jeder Unterraum der Dimension ≤ 4 enthält höchstens `2q` Querrichtungen (Gegenlese §4.1), dazu höchstens `q−2` Graphrichtungen und `q` Richtungen durch `e₆`. Also `K_u < 4q` für `u ≤ 4`. Das liegt unter den Schwellen `q` bzw. `q^{3/2}` für `u = 3, 4` um höchstens den Faktor 4 bzw. weit darunter. Trotzdem ist `q·P(m<2) ≥ (q−1)/(8q)`.
- `K₅` hilft nicht: Jede Lage mit `q` Punkten in einer Hyperebene hat `K₅ = Θ(q²)`, auch harmlose.

**Was stattdessen misst:**
- Für den Momentweg genau `t₂`, `u₂`, `u₃′` (§3). `u₃′` ist eine Art projektive additive Energie von `D`. In der `F₂`-verdrehten Lage ist sie groß, obwohl kein Unterraum voll ist.
- Für den Tail genau `|J_N|/q⁵` (Satz R). Nr. 73 hat mindestens `(q−1)/(2q)`, `F₂`-verdreht mindestens `(q−1)/(8q)`, `space3` (§5.1) mindestens `(q−1)/q`.

## 3. Teilfrage 2: Fall (II) über das vierte Moment

**Bereinigte Formel.** Eine Vierermenge vom Rang 3 mit kollinearem Tripel enthält genau eines. Daher ist `u₃ = u₃′ + k·t₂ − 4u₂ − 3t₂`. Eingesetzt in (M′) hebt sich der negative Term `−24μ·t₂` exakt weg, mit `p = 1/q`:

`M4 = 3[kp(1−p)]² + kp(1−p)[1−6p(1−p)] + 36p²(1−p)(1−2p)·t₂ + 24p²(1−p)(1−3p)·u₂ + 24p³(1−p)·u₃′`. (M″)

Von Hand geprüft an zwei Zeilen des Logs:
- `q=7` generic: `u₃′ = 212`, `M4 = 177864/2401`.
- `q=7` plane: `u₃′ = 351`, `M4 = 201222/2401 = 28746/343`.

**Satz M.** Gilt entlang einer Folge von Lagen `t₂ + u₂ = o(q⁵)` und `u₃′ = o(q⁶)`, so gibt es für große `q` kein `W` mit `δ ≤ C₀q³`.

*Beweis.* Aus FT (7) folgt `k ≥ A/δ ≥ q²/C₀`, also `μ ≥ q/C₀`. Nach (M″) ist `M4 = o(q³)`, also `P(m<h) ≤ M4/(μ−h)⁴ = o(1/q)` für festes `h`. Die Aufspaltung aus Nr. 72 mit `h = C₀` gibt `S ≤ o(q⁵) + (q²−1)q³/2`. Das widerspricht `S ≥ (q−1)q⁴`. □

**Notwendige Bedingungen.** Formen, die auf `U` verschwinden, haben `m ≥ k_U`. Also ist `M4 ≥ q^{−u}(K_u − μ)⁴`. `M4 = o(q³)` verlangt daher `K₃ = o(q^{3/2})`, `K₄ = o(q^{7/4})`, `K₅ = o(q²)`.

**Vergleich mit Lemma S.** Lemma S gewinnt erst bei `K₃ ≫ q` bzw. `K₄ ≫ q^{3/2}`. Für `u = 3, 4` überlappen die Bereiche. Für `u = 5` nicht: Bei `K₅ = Θ(q²)` ist `M4 = Ω(q³)` allein wegen der `q` Formen, die auf der Hyperebene verschwinden. Das ist oberer Tail und hat mit kleinen `m` nichts zu tun.

**Schranken aus `K`.**
- `t₂ ≤ K₂k²/6` und `u₂ ≤ K₂²k²/24`, weil jedes Paar auf genau einer Geraden liegt.
- `u₃′ ≤ K₃k³/24`, weil jedes nichtkollineare Tripel seine Ebene festlegt.
- Die dritte Schranke ist für jedes `K₃ ≥ 4` von der Ordnung `q⁶`. Das ist kein Artefakt: In der `F₂`-verdrehten Lage sind je drei Querrichtungen unabhängig, und ihre Summe ist wieder eine Querrichtung. Also `u₃′ ≥ C(q²/4, 3)/4 ≈ q⁶/1536` und `M4 = Ω(q³)`.

**Höhere Momente.** Die Nullform gibt `E(m−μ)^{2r} ≥ q^{−6}(k−μ)^{2r}`, im Fenster von der Ordnung `q^{4r−6}`. Gebraucht wird `o(q^{2r−1})`. Ab `r = 3` ist das nie erfüllt.

**Reparatur (Skizze).** Man nimmt die Formen heraus, die auf stark belegten Unterräumen verschwinden, und rechnet mit dem bedingten Moment `M4 − q^{−6}Σ_{f∈Exc}(m(f)−μ)⁴`. Das ist exakt auswertbar, aber nicht durchgeführt.

## 4. Teilfrage 3: Fall (I), billige Klassen

Alle drei Aussagen folgen aus Satz G mit einer Überdeckung von ganz `D`, im dritten Fall aus Satz R.

- **Fast im Vierraum.** Liegen alle Punkte bis auf `r` in einem affinen Vierraum, so ist `Σκ ≤ q^{3/2} + rq`, also `δ ≥ (q−1)q⁴/(q^{3/2} + rq)`. Das enthält Nr. 73 und `space3`.
- **Geraden.** Liegt `C` auf `j ≥ 2` Geraden plus `r` Punkten, so liegen die Differenzen je zweier Geraden in einem Dreiraum. Also `Σκ ≤ C(j,2)·q + rq`. Das ist billig für `j = o(√q)` und `r = o(q)`.
- **Fester Kern.** Gibt es `R ⊆ C`, sodass jede Form in `J_{hM}` auf `C∖R` injektiv ist, so ist `S ≤ δ·[|R|·q + (q²−1)/2·(1/h + 1/M)]`. Für `|R| = o(q)` und langsam wachsende `h, M` folgt Z-T. In Nr. 73 und `space3` ist `|R| = 3`, in der `F₂`-verdrehten Lage `|R| = 1`.

**Erste nicht erfasste Klasse:** `C` in zwei affinen Ebenen in allgemeiner Lage plus ein Punkt. Die Querrichtungen füllen einen Fünfraum, Lemma S kostet dort `q²`. Die `F₂`-verdrehte Lage ist von diesem Typ und nur über ihre besondere Struktur erledigt.

## 5. Teilfrage 4: Hindernissuche und offene Stelle

### 5.1 Nebenbefund: Gegenfamilie zum Zählweg über Primkörpern

Sei `q ≡ 2 mod 3` und `C = {(t,t²,t³,0,0,0) : t ∈ T} ∪ {e₄,e₅,e₆}` mit `|T| = q−2`.

- Alle Richtungen sind verschieden, also `k = q(q+1)/2` und `μ ≡ 1`.
- Für `α ≠ 0` und beliebiges `t₀` setze `f = (3αt₀², −3αt₀, α, u, v, w)`. Auf dem Kern ist `f = α[(t−t₀)³ + t₀³]`. Das ist injektiv, weil `x ↦ x³` bijektiv ist.
- Das sind `(q−1)q⁴` Formen mit `N(f) ≤ 6`. Sind `u, v, w` paarweise verschieden, so ist `m ≤ 3`.
- Also **`q·P(m<4) ≥ (q−1)²(q−2)/q³ → 1`**. Das ist doppelt so viel wie in Nr. 73, ohne Charakteristik 2 und ohne parallele Sekanten.
- Kontrolle am `q=11`-Histogramm: Die Familie liefert 6600 Formen mit `m = 1` (von Hand gezählt); das Log hat 7200, gegen 1450 bei „generic".
- Kein Gegenmodell: Der Kern liegt im Dreiraum, wie in Nr. 76 folgt `δ > q⁴/4`.

### 5.2 Durchsuchte Mechanismen (Skizze)

Viele fast injektive Formen (Dichte `≳ 1/q`) habe ich nur über drei Mechanismen erzeugen können. Keiner liefert wandernde Kollisionen bei teurer Überdeckung.

1. **Geradenstücke mit Untergruppen-Parametern** (Typ Nr. 73, auch mit `F_s`-Teilgeraden von Richtungen). Braucht eine Koinzidenz der Kodimension 1 je unabhängigem Richtungspaar. Bei beschränkt vielen Geraden ist alles billig (§4). Bei `≳ √q` Geraden fällt die Dichte der Formen wie `j!/j^j`, oder `k` fällt auf `o(q²)`.
2. **`F_p`-lineare Stücke** (Typ `F₂`-verdreht). Zwei Nebenklassen von `F_p`-Unterräumen der Größe `≥ q/j` schneiden sich leer oder in mindestens `q/j²` Punkten. Fast injektive Formen kollidieren daher nur an den `O(N)` freien Zusatzpunkten.
3. **Permutationspolynome** (Typ `space3`). Die Kubenfamilie hat Kodimension 1 nur im Dreiraum. Für Grad 5 (Dickson) ist die Dichte `q^{−2}`.

Für Primkörper und zwei Ebenen: Sind für festes `(α, β)` zwei Verschiebungen `c ≠ c′` beide fast injektiv, so ist `β(C₂)` Vereinigung von weniger als `2h` Progressionen gleicher Differenz. Das erzwingt in den Beispielen weitere Kodimensionen.

### 5.3 Die offene Stelle

**Kernfrage.** Gibt es Lagen mit `k ≥ q²/C₀` und `|J_N| ≥ εq⁵`, in denen die Kollisionspaare der Formen aus `J_N` über `≥ εq²` Richtungen laufen, ohne festen Kern und ohne billige Scheibenüberdeckung?
- Bei „nein" folgt Z-T in Rang 7 aus Satz R und §4.
- Bei „ja" ist das die Lage, die das Schema bricht. Sie wäre noch kein Gegenmodell zu Z-T.

**Ansatzpunkt (Relation C, Rest Skizze).** Für `1 ≤ j ≤ q−2` gilt

`Σ_{c∈C} f(c)^j = Σ_{a∈F_q} (n_a(f) − 1)·a^j`,

weil `Σ_a a^j = 0`. Dabei ist `n_a(f)` die Zahl der Punkte mit Wert `a`.

- Für `j = 1` und `σ = Σ_{c∈C} c`: Eine Form mit genau einem Kollisionspaar `{c, c′}` erfüllt `f(σ − c) = 0`. Diese Formen liegen also in höchstens `q+1` festen Hyperebenen von `H*`. An Nr. 73 nachgerechnet.
- Allgemein hat `f ∈ J_N` höchstens `2N−1` Defektwerte. Dann verschwindet die Hankel-Determinante `det[P_{i+j−1}(f)]` der Größe `2N` in den Potenzsummen `P_j`, ein Polynom vom Grad höchstens `4N²` in `f`.
- Verschwindet es nicht identisch, so liegt `J_N` auf einer Hyperfläche beschränkten Grades. In den drei Beispielen ist das `a = b`, `a₂b₁² = b₂a₁²` und `a₂² = 3a₁a₃`.
- **Nicht gezeigt:** das Nichtverschwinden, und wie man aus der Hyperfläche einen festen Kern oder eine billige Überdeckung gewinnt.

Hier höre ich auf.

## Zur Gegenlese

1. Satz R und (N1): Konstanten, insbesondere `|D_M| ≤ q(q+1)/(2M)` und der Schritt `N(f) < hM`.
2. (M″): die Identität `u₃ = u₃′ + k·t₂ − 4u₂ − 3t₂`. Im vorhandenen `check.py` als Assert über alle 22 Lagen prüfbar.
3. `F₂`-verdreht: je drei Querrichtungen unabhängig, `u₃′ ≥ C(q²/4,3)/4`.
4. `space3`: `k = q(q+1)/2`, Zählung `(q−1)q⁴`, die 6600 Formen bei `q = 11`.
5. Die Potenzsummen-Relation für gerades `q ≥ 4`.
