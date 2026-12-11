> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 15:57
> - Batch: Auftrag claude:msgbatch_01QxrLMx1NdXT3dMvkEkwNXK, abgegeben 11.12.2026, 15:40, fertig 11.12.2026, 15:49
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 96.930 · Ausgabe 89.865 (davon Denken 82.933)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,19 US-$ (Eingabe 96.930 × 4 $/M, Ausgabe inkl. Denken 89.865 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Rang 7 gewichtet: Lage Nr. 73 ist kein Gegenmodell (δ > q⁴/4), allgemeiner Fall offen

**Status:** Beweisvorschläge, alles von Hand gerechnet, kein Code ausgeführt, nicht gegengelesen. Kein FT-R, kein KV-L.

**Kernbefund:** An der Lage Nr. 73 ist die Energie auf den seltenen Frequenzen klein, und daraus folgt dort `δ > q⁴/4`. Das Fenster `δ ≤ C₀q³` ist für `q ≥ 4C₀` leer, die Lage ist also kein Gegenmodell zu Z-T. Allgemein ist `E[X·1_{m<h}] = o(A)` nicht entschieden; die offene Stelle ist unten benannt.

| Teilfrage | Ergebnis | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| 1a: Wo liegen die seltenen Frequenzen von Nr. 73, wie viel Energie tragen sie? | Sie annullieren nur die `3q−3` Richtungen durch `e₄,e₅,e₆`. Daher `E[X·1_G] ≤ 3(q−1)²δ/q`, und für den Rest `E[X·1_{G^c}] ≤ qδ`. | Beweisvorschlag (C, nach Gegenlese B) | §2 |
| 1b: Gegenmodell an Nr. 73? | **Nein.** `δ ≥ (q−1)q⁵/(4q²−7q+5) > q⁴/4`, also `s > b/(4q)`. | C → B | §2 |
| 2a: Schranke über die `E_v` auf Unterräumen | **Scheibenlemma:** Richtungen in einem `u`-dimensionalen Unterraum kosten zusammen höchstens `q^{(u−1)/2}+1` „effektive Richtungen“, egal wie viele es sind. | C → B; zusätzlich als exaktes Assert im vorhandenen `check()` prüfbar | §1 |
| 2b: Gewichtete Aufspaltung | **Satz G:** `S ≤ δ·[Σκ_i + k(q−1)/(qh)]`, sobald die Frequenzen mit `m<h` überdeckt sind; `h` darf mit `q` wachsen. | C → B | §1 |
| 2c: Weitere Prüflagen | F₂-verdrehte Lage: Zählweg scheitert ebenfalls, trotzdem `δ ≥ (q−1)q⁴/(2q+2√q+8)`. Momentkurve: `δ ≳ q⁴/4`. | C; Momentkurve nur **Skizze** | §3 |
| 2d: Gilt `E[X·1_{m<h}] = o(A)` allgemein? | **Nicht entschieden.** Notwendig für ein `W` im Fenster: Frequenzen mit `m < 2C₀` annullieren zusammen mehr als `(3/4−1/q)q²/C₀` verschiedene Richtungen. | offen, Stelle benannt | §4 |
| 3: Einordnung | Das Kriterium ist rangunabhängig. Im vollen Rang trägt es nicht über die Konstante hinaus. | Skizze | §5 |
| Nebenbefund | (7) mit `k ≤ q(q+1)/2` gibt in **jedem** Rang `δ ≥ 2A/(q(q+1))`, also `s ≥ 2b/(q²+q)`. Für die `F₅`-Hülle `δ ≥ 44` statt 40. | einzeilig; mit `allowed(5,625,15,δ)` prüfbar | §5 |

## 0. Bezeichnungen

Wie in FT: `F = 1_W − 1/q`, `X(f) = |F̂(f)|²`, `E` ist das Mittel über alle `q^d` Formen. Für `D′ ⊆ D` sei `Φ(D′) = {f : f(v)=0 für ein v ∈ D′}`. Aus FT (2) folgt für eine einzelne Richtung `E[X·1_{Φ(v)}] ≤ (1−1/q)δ`.

## 1. Zwei allgemeine Werkzeuge

**Lemma S (Scheibenlemma).** Sei `U ≤ H` mit `dim U = u`, `D_U ⊆ D` eine Menge von `k_U` Richtungen in `U`. Dann

`E[X·1_{Φ(D_U)}] ≤ κ_U·δ`, `κ_U = min{ k_U(1−1/q), q^{(u−1)/2} + 1 }`.

Für `u ≥ 3` darf das „+1“ entfallen.

*Beweis.*
1. Wähle `H = U ⊕ Y` und schreibe `f = (g,η)`. Für `y ∈ Y` sei `W_y = W ∩ (y+U)` und `δ_y = |W_y| − q^{u−1}`. `W_y` trifft alle `D_U`-Geraden der Scheibe, also `δ_y ≥ 0` und `Σ_y δ_y = δ`.
2. Mit `F̂_y(g) = Σ_{x∈U} F(x+y)χ(g(x))` gilt `F̂(g,η) = Σ_y χ(η(y))F̂_y(g)`. Parseval über `η` gibt `Σ_η X(g,η) = q^{d−u} Σ_y |F̂_y(g)|²`.
3. Sei `Γ = {g ∈ U* : g(v)=0 für ein v ∈ D_U}`, also `Φ(D_U) = Γ × Y*`. Für `g ∈ Γ` ist `F̂_y(g)` die Transformierte der nichtnegativen Scheibendefekte, daher `|F̂_y(g)| ≤ δ_y`.
4. Drei Schranken für `Σ_{g∈Γ}|F̂_y(g)|²`:
   - (a) `≤ q^u δ_y²` (punktweise, `|Γ| ≤ q^u`).
   - (b) `≤ q^u·[q^{u−1} − q^{u−2} + (1−2/q)δ_y]` (Parseval in der Scheibe; hier geht ein, dass `W` eine 0/1-Menge ist).
   - (c) `≤ k_U q^{u−1}(q−1)δ_y` (FT (2) in der Scheibe; hier geht `E_v ≤ q−1` ein).
5. Mit `M = q^{u−1}` gilt `min(t², M+t) ≤ (√M+1)t` für alle `t ≥ 0` (Fallunterscheidung bei `t = √M+1`). Aus (a), (b) folgt `≤ q^u(√M+1)δ_y`. Summieren über `y`, mal `q^{d−u}`, durch `q^d` teilen; (c) gibt den anderen Term.
6. Für `u ≥ 3` gilt schärfer `min(t², M(1−1/q) + (1−2/q)t) ≤ √M·t`, weil dann `√M ≥ q−2`. □

Für `u = 1` ist das FT (2), für `U = H` ist es `S ≤ δ²` bis auf die Konstante (Satz-H-Skala).

**Satz G (gewichtete Aufspaltung).** Seien `h > 0` und Paare `(U_i, D_i)` so, dass jede Frequenz mit `m(f) < h` in einem `Φ(D_i)` liegt. Dann

`S ≤ δ·[ Σ_i κ_{U_i} + k(q−1)/(qh) ]`.

*Beweis.* `E[X·1_{m<h}] ≤ Σ_i E[X·1_{Φ(D_i)}]` nach Lemma S, und `E[X·1_{m≥h}] ≤ E(mX)/h` nach FT (6). □

Sonderfälle:
- Überdecken die `D_i` ganz `D`, entfällt der zweite Term, weil `m ≥ 1`.
- Einzelrichtungen allein ergeben FT (7).
- Der Unterschied zu Nr. 72: `h` darf wie `εq` wachsen. Bezahlt wird mit der Zahl der Richtungen, die seltene Frequenzen annullieren, nicht mit der Zahl der seltenen Frequenzen.

## 2. Teilfrage 1: Lage Nr. 73

Setze `U = ⟨e₁,e₂,e₃⟩`. `D_U` seien die `q²/4 − q + 2` Richtungen in `U`, `D″ = D ∖ D_U` die `3q−3` Richtungen durch `e₄,e₅,e₆`. Sei `G = H* ∖ Φ(D_U)`.

**Wo die seltenen Frequenzen liegen.**
- Für `q ≥ 16` ist `G` genau `{(a,a,c,u,v,w) : a ≠ 0, c ∉ aS}`. Begründung: bei `a ≠ b`, beide `≠ 0`, hat jedes `z` genau `q/4 > 2` Darstellungen `z = as+bt`, also liegt `c` in `aS′+bS`. Für `q = 8` enthält `G` diese Menge mindestens.
- Das Ereignis aus Nr. 73 ist die Teilmenge mit `u,v,w` paarweise verschieden. Auf ganz `G` gilt `m ≤ 6`.
- Jedes `f ∈ G` annulliert keine Richtung in `U`. Wegen `m(f) ≥ 1` annulliert es eine Richtung aus `D″`. Die Energie von `G` liegt also vollständig auf den `v^⊥` mit `v ∈ D″`.

**Energiebilanz.**
- Auf `G`: `E[X·1_G] ≤ |D″|·(1−1/q)δ = 3(q−1)²δ/q`.
- Außerhalb `G`: nach Lemma S mit `u = 3` gilt `E[X·1_{G^c}] ≤ qδ`. Die `q²/4` Quersekanten zählen zusammen wie `q` Richtungen.

**Folgerung.** `S ≤ δ(4q²−6q+3)/q`. Mit `S = (1−1/q)q⁵ + (1−2/q)δ` folgt

**`δ ≥ (q−1)q⁵/(4q²−7q+5) > q⁴/4`** (die zweite Ungleichung ist `3q > 5`).

- Also `s/(b/q²) = δ/q³ > q/4`. Für `q ≥ 4C₀` gibt es kein `W` mit `δ ≤ C₀q³`.
- Zahlen: `q = 8` gibt `δ ≥ 1119` (reell 1118,9…; (7) allein gibt 1088). `q = 16` gibt `δ ≥ 17153` bei `q³ = 4096`.
- Die Rechnung benutzt weder Charakteristik 2 noch die Form von `S`. Sie gilt für jede Lage „`q−2` Punkte mit Sekanten in einem Dreiraum, plus drei Punkte“, also auch für `space3`.

**Antwort auf die gestellte Frage.** An Nr. 73 ist `E[X·1_{m<h}] ≤ E X < 4qδ`. Im Fenster ist das `O(q⁴) = o(A)`. Die seltenen Frequenzen sind zahlreich (Dichte etwa `1/(2q)`), aber sie hängen an nur `3q−3` Richtungen, und jede Richtung hat das Budget `(q−1)δ`.

**Zweiter Weg (Skizze, `q ≥ 16`).** Ohne Lemma S: Frequenzen außerhalb `G` annullieren in `U` entweder nur `e₁`/`e₂` oder mindestens `q/4−2` Quersekanten. Satz G mit `h = q/4−2` und Einzelrichtungen gibt ebenfalls `δ ≳ q⁴/4`.

## 3. Teilfrage 2: weitere Prüflagen

**F₂-verdrehte Lage.** `q = 2^e`, `S = {s : Tr(σs)=0}`:

`C = {s e₁ + s² e₂ : s∈S} ∪ {e₅ + t e₃ + t² e₄ : t∈S} ∪ {e₆}`.

- `k = q²/4 + 2q − 2`. Die `q²/4` Querrichtungen `(s,s²,t,t²,1,0)` sind paarweise verschieden.
- Der Zählweg scheitert auch hier. Für `β ≠ 0`, `a₂ = βa₁²`, `b₂ = βb₁²`, `Tr(σ/(βa₁)) = Tr(σ/(βb₁)) = Tr(βc) = 1` und `w` beliebig ist `f` auf den `q` Kernpunkten bijektiv, also `m(f) = 1`. Das sind `(q−1)q⁴/8` Formen, somit `q·P(m<2) ≥ (q−1)/(8q) → 1/8`.
- Die Querrichtungen liegen nicht in wenigen niedrigdimensionalen Unterräumen (Skizze: jeder Unterraum der Dimension ≤ 4 enthält höchstens `2q` davon). Lemma S auf ganz `D` hilft also nicht.
- Satz G greift trotzdem. `f` annulliert die Querrichtung `(s,t)` genau wenn `L_a(s)+L_b(t) = c`. Das ist F₂-linear auf `S×S`, die Lösungszahl ist 0 oder mindestens `q/4`. Frequenzen ohne Querrichtung annullieren eine Richtung in `⟨e₁,e₂⟩`, in `⟨e₃,e₄⟩` oder eine der `q` Richtungen durch `e₆`.
- Mit `h = q/4`: `S ≤ δ[2(√q+1) + (q−1) + (q+7)]`, also **`δ ≥ (q−1)q⁴/(2q+2√q+8)`**. Das ist asymptotisch etwa `q⁴/2`; bei `q = 8` ist (7) noch besser.

**Momentkurve plus `e₆` (Skizze).** Sie hängt an Wans Satz (ein Nicht-Permutationspolynom vom Grad `n` hat höchstens `q − ⌈(q−1)/n⌉` Werte), aus dem Gedächtnis zitiert und zu prüfen. Permutationspolynome annullieren genau eine Richtung durch `e₆`, alle anderen Formen haben `m ≥ (q−1)/6`. Satz G gibt `S ≤ (4q+2)δ`, also `δ ≳ q⁴/4`.

In allen drei Lagen annullieren die seltenen Frequenzen zusammen nur `O(q)` Richtungen, und es folgt `δ = Ω(q⁴)`.

## 4. Offene Stelle

**Notwendige Bedingung für ein `W` im Fenster** (Rang 7, `δ ≤ C₀q³`, `h = 2C₀`). Sei `D_h` die Menge der Richtungen, die mindestens eine Frequenz mit `m < h` annulliert. Aus der Aufspaltung und `k ≤ q(q+1)/2` folgt `E[X·1_{m<h}] > (3/4−1/q)q⁵`. Andererseits ist `E[X·1_{m<h}] ≤ |D_h|(1−1/q)δ`. Also

- `|D_h| > (3/4 − 1/q)·q²/C₀`, und
- `P(m<h) > (3/4−1/q)/(C₀²q)` (wegen `X ≤ δ²`).

Ein Gegenmodell braucht demnach `Θ(q⁵)` Frequenzen mit beschränktem `m`, deren Kollisionen über `Θ(q²)` Sekantenrichtungen wandern, und diese dürfen nicht billig durch Unterräume überdeckbar sein.

**Nicht bewiesen:** dass für jede Lage ein `h → ∞` existiert, für das die Frequenzen mit `m < h` durch `o(q²)` effektive Richtungen überdeckbar sind. Dort endet der Weg. Ich habe weder einen Beweis noch eine Lage, die das verletzt.

**Hindernis für eine Abkürzung.** Pro Richtung lässt sich die Schranke nicht verbessern. Ist `E_v` Indikator einer Vereinigung von Nebenklassen eines Unterraums `M ≤ H/v`, so liegt die gesamte Energie `A·ΣE_v²` auf `M^⊥`. Aus `0 ≤ E_v ≤ q−1` allein folgt also keine kleinere Energie auf Teilen von `v^⊥`; der Gewinn muss aus der Überdeckungsstruktur kommen.

## 5. Einordnung und Nebenbefund

- **Nebenbefund.** (7) mit `k ≤ q(q+1)/2` gibt `S ≤ (q²−1)δ/2`, also `δ ≥ 2(q−1)A/(q³−3q+4) ≥ 2A/(q(q+1))` in jedem Rang. Übersetzt: `s ≥ 2b/(q²+q)` für jede `F_q`-lineare Hülle.
  - In Rang 7 verdoppelt das die FT-Konstante.
  - Ab Rang 8 schlägt es FT um eine `q`-Potenz (Rang 8: `2q⁵/(q+1)` gegen `q^{11/3}`).
  - `F₅`-Hülle (`k = 15`): `δ ≥ 5000/114 = 43,85…`, ganzzahlig `δ ≥ 44`.
  - Das steht in FT als zweite Bedingung, wurde aber nicht mit der Schranke für `k` ausgewertet. Bitte gegenlesen.
- **Rang 8 und höher.** Satz G ist rangunabhängig: `S ≈ A`, und Z-T folgt, sobald die Klammer `o(q²)` ist. Die Frage ist in jedem festen Rang dieselbe wie in Rang 7. Lagen vom Typ Nr. 73 geben überall `δ ≳ A/(cq)`.
- **Voller Rang (Skizze).** Es gibt nur die Simplexlage. Seltene Frequenzen sind Fast-Permutationen (Dichte etwa `e^{−q}`, zu groß für den Zählweg). Aus Symmetrie annullieren sie alle `k` Richtungen gleich oft. Die Überdeckung kostet also `Θ(q²)`, und Satz G liefert nur wieder die Konstante 2. Dort braucht es eine neue Zutat.

## Zur Gegenlese

1. Lemma S: Schritt 3 (Scheibendefekte nichtnegativ), Schranke (b), die elementare Ungleichung in Schritt 5 und 6.
2. Nr. 73: `|D″| = 3q−3` und die Arithmetik zu `4q²−7q+5`.
3. F₂-verdrehte Lage: Zählung `(q−1)q⁴/8` und die Alternative „0 oder ≥ q/4“.
4. Nebenbefund `δ ≥ 44` für `F₅`.

Für Lemma S bietet sich ein exaktes Assert im vorhandenen `check()` an (beliebiges `U`, von Richtungen aufgespannt).
