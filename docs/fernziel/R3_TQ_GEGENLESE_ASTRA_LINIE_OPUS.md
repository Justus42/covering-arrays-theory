# Gegenlese Astra-Linie: Nr. 232, 229, 233

**Ergebnis.** Alle drei Nummern halten. Ich habe keinen Fehler in einem tragenden Schritt gefunden.

- **Nr. 232 (Viererblock-Schranke): hält.** Die Zeilengewichte, die Singleton-Schranke je Block und die Summation über `(y, kl)` stimmen. Die Konstante lässt sich auf `2q(q−1)Jd` verbessern (K1). Die Folgerungen im Fenster stimmen mit expliziten Konstanten (K2, K3).
- **Nr. 229 (Faktor `c > 1` in Nr. 216): hält.** Die drei Streichungen, (1), die Gradschranke, (2), (3), der Abzug (4) und der Jensen-Schritt stimmen. Die Bedingung `C < 2 + 2c²/(c²−1)²` folgt exakt. Nötig sind nur Präzisierungen (K4–K7).
- **Nr. 233 (Modell geteilter Außengeraden): hält, mit Korrektur im Text.**
  - Die Relaxation ist richtig gerechnet. Die Lasttabelle habe ich exakt reproduziert, die Würfel- und Geradenaussagen bei `p = 3, 7` nachgezählt.
  - Der Satz „eine dichte Realisierung schließt Nr. 232 aus“ trägt. Logisch richtig herum heißt er: **Nr. 232 schließt eine dichte Realisierung aus.**
  - Er lässt sich quantitativ fassen: Eine dichte Realisierung erzwingt `d ≥ (φη/8 − o(1))q^{q−1}`, liegt also in keinem Fenster (K8).
  - Ein Nebensatz enthält einen Rechenfehler: `q²/h² = p²`, nicht `p` (K9). Er trägt nichts.

**Empfehlung:** Nr. 232 → **B**, Nr. 229 → **B**, Nr. 233 → **B** als Modellaussage in der Fassung unten (Relaxation, ohne Realisierung). Die Folgerung „keine dichte Realisierung“ ist B als Korollar von Nr. 232.

16.12.2026 · Lauf-ID `GEGENLESE-ASTRA-LINIE` · Claude Opus (Claude Code) · Gegenstand: [`R3_TQ_GROSSE_LUECKEN_ASTRA.md`](R3_TQ_GROSSE_LUECKEN_ASTRA.md) §1–§5 und [`R3_TQ_LINEARE_TEILPERM_ASTRA.md`](R3_TQ_LINEARE_TEILPERM_ASTRA.md) §2–§3 (Codex/Astra, #464, #468). Einordnung: [Nachtrag 62 und 64](R3_TQ_ABNAHME_2_CLAUDE.md). Zielzelle R3/R4, `CA(q^q+d; q, q+2, q)`.

Art der Arbeit: Beweisprüfung von Hand. Dazu kommt eine eigene Rechenkontrolle mit neuem Code.
- Teil A (Nr. 232, 229) im vollen Raum `[q]^{q+2}`, `q = 3, 4, 5`, an 11 Mengen, davon 6 nicht linear.
- Teil B (Nr. 233): Vorratsmodell bei `p = 3, 7`, Lasttabelle bei `p = 3, 7, 11, 19`.
- Seed 20261216. Hardware: Intel Xeon 2,1 GHz, 4 Threads, davon 1 genutzt. Python 3.13.18, nur Standardbibliothek.
- Laufzeit: Teil A 37,6 s, Wiederholung bytegleich 42,5 s, Negativkontrolle 0,5 s. Teil B 39,4 s. Reproduktion der Astra-Skripte 0,4 s + 5,5 s.
- Durchsatz und Bestwert entfallen. Die Lieferungen und THEOREMS habe ich nicht geändert.

## 1. Nr. 232: Viererblock-Schranke (Große Lücken §1): hält

**Rahmen.** `v(F)` ist dasselbe wie in K3′: Jede leere Position `x` mit `t(x)` belegten Geraden gibt jedem der `C(t,2)` aufgespannten Flächen `2/t`. Das ist genau `Σ_{x ∈ G_F∖S} 2/t(x)`, denn `x` liegt im Gitter von `F` genau dann, wenn beide Geraden von `F` durch `x` belegt sind.

**Zeilengewichte.** Je belegter Geraden gibt es einen Vertreter `rep(ℓ) ∈ S ∩ ℓ`, sonst ist die Wahl beliebig. Je gezähltem Paar `(x; ℓ₁, ℓ₂)` erhalten `rep(ℓ₁)` und `rep(ℓ₂)` je `1/t(x)`, gebucht auf die Fläche `F = ℓ₁ + ℓ₂`.
- `Σ_y w(F,y) = v(F)`: Das ist die Definition.
- `w(F,y) ≤ q−1`, hält. `y` erhält bei `F` nur über Geraden in `F` mit Vertreter `y`. Diese enthalten `y`, also kommen nur die beiden Geraden von `F` durch `y` in Frage, und `w(F,y) > 0` verlangt `y ∈ F`. Je Gerade gibt es höchstens `q−1` leere Positionen mit je `1/t ≤ 1/2`.
- `Σ_F w(F,y) ≤ (q+2)(q−1)`, hält. An einer leeren Position `x` auf einer Geraden `ℓ ∋ y` mit `rep(ℓ) = y` gibt es `t−1` Partner, zusammen `(t−1)/t < 1`. Es gibt höchstens `q+2` Geraden durch `y`. Zwei Geraden durch `y` treffen sich nur in `y`, also nie in einem leeren `x`.

**Block.** Ein Block ist ein Viererwürfel (freie `i,j,k,l`, Rest fest) zusammen mit dem inneren Paar `ij`. Er besteht aus `q²` parallelen `ij`-Flächen, `V₄ = Σ v`.
- Ein `y` im Würfel trägt nur zu seiner eigenen `ij`-Fläche bei. Also gilt `V₄ = Σ_{y im Würfel} w(F_ij(y), y)`. Das habe ich numerisch als Gleichung geprüft.
- Ist die `kl`-Fläche durch `y` ein Singleton, so ist `y` die einzige Zeile des Würfels mit `(x_i, x_j) = (y_i, y_j)`. Solche `y` haben paarweise verschiedene Paare `(y_i, y_j)`. Es sind also höchstens `q²`, mit je `≤ q−1`. Daraus folgt **`(V₄ − q²(q−1))₊ ≤ Σ_{y im Block, kl-Fläche durch y kein Singleton} w(F_ij(y), y)`**. Hält.
- Die `kl`-Fläche durch `y` im Würfel ist die globale `kl`-Fläche durch `y`.

**Summation.** Bei festem `(y, kl)` entsprechen die Blöcke mit äußerem Paar `kl`, die `y` enthalten, genau den zu `kl` disjunkten Paaren `ij`. Jedes Tripel `(y, kl, ij)` kommt einmal vor.
- `Σ_{ij ∩ kl = ∅} w(F_ij(y), y) ≤ (q+2)(q−1)` hält. Schärfer gilt `≤ q(q−1)`: Es zählen nur Geraden durch `y` in den `q` Richtungen außerhalb `{k,l}`, und die Partnerrechnung bleibt dieselbe (K1).
- Die Zahl der Inzidenzen `(y, kl)` mit Nichtsingleton ist `Σ_{m≥2} m ≤ 2Σ_{m≥2}(m−1) = 2R`.
- Hier und nur hier wird „jede Fläche getroffen“ gebraucht. Erst damit gilt `Σ_{m≥2}(m−1) = R = Jd`.
- Also gilt **(1): `Σ(V₄ − q²(q−1))₊ ≤ 2(q−1)(q+2)Jd`**, sogar `≤ 2q(q−1)Jd`. Weder `M`, eine Lückenschranke noch `T` gehen ein. Hält.

**Folgerungen im Fenster (§1 „Folgen“), hält.**
- `(F, kl) ↦` Block ist eine Bijektion zwischen Paaren (Fläche, äußeres Paar) und (Block, Fläche im Block). Bei `F ~ v` und `kl` gleichverteilt ist die Gesamtmasse also `C(q,2)Σv`, die Masse eines Blocks ist `V₄`.
- K3′ im Fenster gibt `Σv ≥ (2/C − o(1))qR`.
- `V₄ > (1+δ)X` mit `X = q²(q−1)` impliziert `V₄ < (1+1/δ)(V₄ − X)`.
- Die Wahrscheinlichkeit eines Blocks über der Schwelle ist damit höchstens `(1+1/δ)·2C(q+2)/q²·(1+o(1))`, mit K1 sogar `(1+1/δ)·2C/q·(1+o(1))`. Die Lieferung sagt `O_C((1+1/δ)/q)`. Richtig (K2).
- In den übrigen Blöcken liegen höchstens `(1+δ)(q−1)/η` Flächen mit `v ≥ ηq²`. Richtig.
- **Fester Anteil großer Werte.** `v ≤ min(a,b)(m−1) ≤ min(q,m)(m−1)` gilt allgemein, bei `M = 1` ist das `m(m−1)`.
  - Für `m ≤ √η q` folgt `v ≤ √η q(m−1)`.
  - Für `m > √η q` und `v < ηq²` folgt `v/(m−1) ≤ 2√η q`, sobald `√η q ≥ 2`.
  - Zusammen tragen kleine Werte höchstens `2√η qR`, die Konstante 2 stimmt.
  - Werte `≥ ηq²` tragen also mindestens `(2/C − 2√η − o(1))qR`. Das ist ein fester Anteil für `η < 1/C²` (K3).
  - Bei `M = 1` folgt aus `v ≥ ηq²` die Größe `m ≥ √η q`.
- **Abgrenzung zu Nr. 226.** Der Satz „gehört nicht zur Klasse addierter lokaler Ungleichungen aus 226“ ist plausibel, denn (1) verwendet den globalen Typ `t(x)`. Nachgeprüft habe ich ihn nicht. Er trägt nichts.

## 2. Nr. 229: Faktor `c > 1` (Lineare Teilpermutationen §2–§3): hält

**Reduktion (§2 Anfang).** Unter `C < 2 + 2c²/(c²−1)²` kann es keine Fensterfolge mit `T = o(q)` geben. Durch Teilfolgenwahl folgt `T ≥ δq` für ein festes `δ > 0` und alle großen `q`.
- Mit `(a+b)/2 ≤ min(q,m)` gilt `T ≤ 1 + (α+p)q`. Mit `α = δ/3` folgt `p ≥ δ/3` für große `q`.
- Rundung: Außerhalb von `H` gilt `min(a,b) ≤ q−h−1 < q − c√(q/M)`.
- Wie in Nr. 216 sind `α, β` nicht explizit (Widerspruchsargument, K7).

**Bausteine aus 215–217.** Benutzt werden nur Schritte, die unter `h²M = O(q)`, `TM = o(q)`, `T ≪ A ≪ q/M` gelten, also der Teil von Satz I vor der Kapazitätszählung. Das deckt sich mit K8 der Gegenlese „Über (a)“.
- `w = |V|q/R` mit `2/C − ε − o(1) ≤ w ≤ 1 + o(1)`, hält. Unten: Restflächen `≤ TR`, nicht wertvolle `≤ εqR`, die gestrichenen wertvollen mit `E ≥ A` sind `o(R/q)` Stück zu je `≤ q²`. Oben: `m_F − 1 ≥ q−h−1`.
- `D(l) ≤ 1 + k + e_F(l)` mit `k ≤ 4/ε` gilt für alle `2q` Geraden, auch leere (dort K2 der Gegenlese „Über (a)“).
- `N₁ + N₂ = o(qR)` gilt, also liegen bis auf `o(qR)` Tripel alle Projektionen im Rechteck. Es gilt `|V|(q−o(q))(q−1) = |V|q² − o(qR)`, weil `|V| = O(R/q)`.

**Streichungen.**
- **Streichung 1, hält.** Eine weitere parallele `H`-Fläche `F′` im `k`-Würfel hat `≥ q−h` verschiedene `x_i`-Werte. Davon fehlen in `F` höchstens `h`. Also projizieren `≥ q−2h` ihrer Punkte auf eine belegte Gerade von `F` und liegen in `N₁ ∪ N₂`. Das sind `o(R)` Paare `(F,k)` zu je `≤ Mh²` Rechtecktripeln, zusammen `o(qR)`.
- **Streichung 2, hält.** Über die `≤ 2h` leeren Geraden gilt `ΣD ≤ 2h(1 + 4/ε) + A = o(q)`. Mit `Z = √(h+A) = o(√q)` haben höchstens `√(h+A)·O_ε(1)` leere Geraden `D > Z`. Jede trägt `≤ h` Rechteckpositionen mit je `≤ qM` Tripeln. Je `F` sind das `o(√q)·qhM = o(q²)` Tripel, zusammen `o(qR)`.
- **Streichung 3, hält.** Die `ik`-Fläche `G` durch `x` liegt über der leeren `i`-Geraden `{x_j = β}`. Über dem Rechteck liegen in `G` höchstens `hM` Punkte, auf der leeren Geraden keiner. Bei `m_G > 2hM` liegen also mehr als `hM` Punkte über Positionen `(α′, β)` mit belegtem `α′`. Das sind `N₁`-Tripel. Je Außenpunkt gibt es genau eine `ik`- und eine `jk`-Fläche, also höchstens zwei Gegenposten. Gestrichen werden `≤ 2N₁ = o(qR)`.
- **Ergebnis.** `N ≥ (w − o(1))qR`, `N = O(qR)`.

**(1) `N_g ≤ u(g)·C(q+1−r(g), 2)`, hält.**
- `g` und das Paar `ij` bestimmen den Würfel. Nach Streichung 1 ist die `ij`-Fläche aus `H` darin eindeutig, damit auch `x = g ∩ F`.
- Je Paar gibt es höchstens `u(g)` Punkte `y ∈ g`.
- Streichung 3 schließt jedes Paar mit `i` oder `j` unter den `r(g)` Richtungen großer Flächen `g + L_i` aus.
- Numerisch: Ohne Streichung 1 wird `F` nicht eindeutig, ohne Streichung 3 scheitert (1). Beide Streichungen sind also wesentlich (§4).

**Grad `≤ Z`, hält.** Zu festem `(g, x)` gehören alle Paare `{i,j}` mit Knoten `i` zu verschiedenen `H`-Flächen durch dieselbe `i`-Gerade durch `x`. Ihr Grad ist also `≤ D ≤ Z`. Daraus folgen `≤ (q+1)Z/2` Paare und `≤ M(q+1)Z/2 = o(q^{3/2})` Tripel je `(g, x)`.

**(2) `Σ_{g,x}(t(x)−1−r(g))₊ ≤ 2Σ_{m≤s}(ab−m) ≤ 2sR`, hält.**
- Jede neben `g` belegte Richtung `i`, die `r(g)` nicht zählt, gibt eine kleine Fläche `g + L_i`, in der `x` eine leere Gitterposition ist.
- Jedes Paar (kleine Fläche, leere Gitterposition) kommt für höchstens zwei `g` vor.
- `ab − m ≤ m(m−1) ≤ s(m−1)`.
- Mal `o(q^{3/2})` Tripel je `(g,x)` und mit `s = 2Mh = O(√q)` ist das `o(q²R)`, im Tripelmittel `o(q)`. Also `E[r] ≥ E[t] − 1 − o(q)`.
- Bemerkung: Bei `CA(328;4,6,4)` gilt die erste Ungleichung mit Gleichheit (792 = 792 bei `s = 3`).

**(3), hält.**
- Es gilt `Σ_{Tripel} 1/t(x) ≤ |V|h²M`: Je `(F, x)` gibt es höchstens `t(x)` Richtungen mit belegter Geraden durch `x`, je höchstens `M` Punkte.
- Harmonisches Mittel: `E[t] ≥ N/(|V|h²M)`.
- Mit `N/(q|V|) ≥ q(1 − o(1))`, wofür `w ≥ 2/C − ε > 0` gebraucht wird, also `ε < 2/C` (K5), und `h²M ≤ c²q` folgt `E[r]/q ≥ 1/c² − o(1)`.

**Gewichtete Summe und (4), hält.**
- `Σ_g u(g)r(g) = Σ_{G: m>s} 2m_G` ist eine exakte Identität (numerisch geprüft). Sie ist `≤ (2 + 1/s)R`.
- Alle `V`-Flächen haben `m ≥ q−h > s`. Also gilt `Σ_{G ∉ V, m>s} 2m ≤ (2 − 2w + o(1))R`.
- Der `V`-Anteil auf Geraden mit `r ≥ λq` ist `Σ_{g: r ≥ λq} u(g)·#{V-Flächen ∋ g}`.
  - Die Anzahl ist `≤ D(g) ≤ 1 + 4/ε + A = o(q)`, gleichmäßig, denn `e_F(g) ≤ E_F < A` für jedes `F ∈ V ∋ g`.
  - `Σ_{r≥λq} u ≤ (2+o(1))R/(λq)`.
  - Das Produkt ist `o(R)`. Die Begründung im Text ist knapp, aber richtig (K6).

**Jensen, hält.**
- `f(z) = z/(1−z)²` ist wachsend und konvex auf `[0,1)`.
- Mit `N_g > 0` folgt `r ≤ q−1 = Q−2`.
- Aus `C(Q−r, 2) ≤ (Q−r)²/2` folgt `N_g f(r/Q) ≤ (Q/2)u(g)r(g)`. Das ist exakt und numerisch je Gerade geprüft.
- `E[z] ≥ E[r]/Q − λ`.
- Daraus `w f(1/c² − λ − o(1)) ≤ 1 − w + o(1)`, also `w(1 + f) ≤ 1`.
- Mit `w ≥ 2/C − ε` und den Grenzwerten `q → ∞`, dann `λ, ε → 0` folgt **`C ≥ 2(1 + f(1/c²)) = 2 + 2c²/(c²−1)²`**. Hält.
- Beispiel `C = 4`: `c² > (c²−1)²` ⇔ `c < φ`. Richtig. Zu jedem `C` gibt es `c > 1`, weil die Schranke bei `c ↓ 1` gegen `∞` geht. Für `C ≤ 2` ist das Fenster für große `q` leer (`Σv ≤ qR`), die Aussage dann leer.

**Bereich.** Die Aussage gilt für jede feste Geradenschranke `M`, mit `h = ⌊c√(q/M)⌋`, `s = 2Mh`. §4 der Lieferung („weitere globale Aussage“) ist eine Skizze, die ich nicht geprüft habe.

## 3. Nr. 233: Modell (Große Lücken §2–§5): Relaxation richtig gerechnet, Satz trägt

**Vorrat (§2), hält.** `|Y| = h^n·q^p/p = qP`, denn bei gegebenen `D`-Werten liegt die zweite Komponente mit Wahrscheinlichkeit `1/p` in `F_p`.
- Alle Geraden sind einfach.
- Bei verschiedenen Steigungen ist das `2×2`-System eindeutig lösbar. Je Platz gibt es genau einen `Y`-Punkt, `P` Plätze je Paar.
- Die Farbe `b_ij = num(i) + num(j) mod q` ist eine echte Kantenfärbung, denn `n = q+2−p ≤ q`.
- **Diagonalen.** Die Verschiebung um die Nummernsumme ändert sich bei einer `D`-Änderung um `0 < |Δ| ≤ h−1 < q−h`. `K`-Änderungen verlassen die Platzbedingung. Verschiedene Paare haben verschiedene zweielementige Träger außerhalb `L`, also Abstand `≥ 2`. Zu `Y` ist der Abstand ebenfalls `≥ 2`. Hält.
- **Würfel (bei `p = 3, 7` nachgezählt):**
  - `q` Punkte, einer je `k`-Schicht.
  - `p` je `i`- bzw. `j`-Schicht in `L`.
  - Geraden einfach.
  - Genau `2(p−1)` Außenpunkte außerhalb des Rechtecks `(L∖{u₀})×(L∖{w₀})`.
  - Die einzige Diagonale im Würfel ist die des Platzes, weil der Träger `{i,j}` und die `K`-Summe die Schicht festlegen. So sind alle 2-Flächen des Würfels getroffen.
- **Gemeinsame Geraden, hält.**
  - Platzpunkt: höchstens `n/2` Paare, eine Farbklasse ist ein Matching.
  - Außerhalb des Rechtecks: `s − b_ij ∈ {(z, a_i z)} ∪ {(z, a_j z)}`. Je `i` gibt es höchstens `p` passende `j`, also höchstens `np` Paare.
  - Gemessen bei `p = 3`: höchstens 11 bzw. 50 Paare, mindestens 79,8 % aller Paare sind Rechteckpaare. Bei `p = 7`: 163 bzw. 1976, mindestens 96,2 %. Also `Θ(q²)` je `K`-Gerade.
- **Typ im Vorrat, hält.**
  - `r = p−1` bei Schwelle `2h`: `K`-Flächen haben `q` Punkte, `D`-Flächen `p`. Direkt gezählt.
  - An Projektionen von Außenpunkten sind alle `p` `K`-Geraden belegt, weil die zweite Komponente der linken Seite in `F_p` liegt.
  - `D`-Geraden sind nur bei passender Steigung belegt. Gemessen: `t ≤ 7` (`p = 3`), `t ≤ 15` (`p = 7`).
- **Rechenfehler im Nebensatz.** „Das ist die Skala `q²/h² = p` aus Nr. 229“ ist falsch gerechnet. Es gilt `q²/h² = p²`, und das ist die Skala von (3) in Nr. 229 (`E[r] ≳ q²/(h²M)`). Der Vorrat hat `r = p−1`, also weniger. Das passt, weil ein Vorrat nur `p` der `q` Außenrichtungen einer Fläche liefert: `E[r] ≳ pq/h² = 1`. Der Satz trägt nichts (K9).

**Lasten (§3), hält.** Die vier Zeilen folgen aus (2) durch Fixieren, `qP·(m−1)/m` je Orientierung.
- `D,K`: `n·p·q(p−1) = nph(p−1)·P`.
- `K,K`: `C(p,2)(q−1)`.
- Gleiche Steigung: `m = h`, `Aq(h−1)/h`.
- Verschiedene Steigung: `m = 1`.
- `A = O(qp)`, `E ~ q²/2`, zusammen `O(pE)·P`, also `O(p)` je Platz.
- **Tabelle §7 exakt reproduziert** (`p = 3, 7, 11, 19`, alle sieben Spalten).

**Relaxation (§4), hält.**
- `μ = L₀(q/p)/C(q,p)`, Varianz `≤ μ` (Summe unabhängiger Indikatoren).
- Tschebyscheff mit Vereinigungsschranke: `J·C(q+2,p)/μ → 0`.
  - Gemessen `log_q(μ/Tests) = 17,9` bei `p = 3` und wachsend.
  - `log_q P/q → 2/3`, `log_q μ/q → 1`, `μ/P → ∞`. Die Rundung `⌈2μ/P⌉` ist also vernachlässigbar.
- Bereitgestellte Plätze: `Σ_{K ∩ ij = ∅} ⌈2μ/P⌉P = (2+o(1))L₀q/p` je Paar, zusammen `(2+o(1))Nq/p`.
- Kosten: `O(p)·2Nq/p + (q−h)N = O(qN) = O(B)`. Explizit etwa `(2·2,9 + 1)qN ≈ 3,4B`.
- Wert: `N(q−h)(q−h−1) ~ qB/2` mit `t = 2` neben der Diagonale. Alle `q` Außenrichtungen werden durch die Zerlegung in `p`-Mengen bedient, und `Y`-Punkte liegen über `L²`.
- „Trifft die Größenordnungen von `R` und K3′“ stimmt, die Konstanten nicht. K3′ verlangt im Fenster `Σv ≈ qB`, die Relaxation liefert `≈ qB/2` aus den Ausgangsflächen. Die Lieferung behauptet nicht mehr, ich vermerke es (K10).
- Was die Relaxation nicht verlangt, sagt §4 selbst richtig: Flächen zwischen Diagonalen verschiedener Plätze eines Vorrats und alle Flächen über Vorräte hinweg.

**„Dichte Realisierung“ (§5): trägt.**
- **Annahmen:**
  - Jeder Vorrat liegt mit seinen benutzten Plätzen in einem Koordinatensystem des echten Arrays, mit Koordinaten- und Symbolpermutationen je Vorrat.
  - Die `N` Ausgangsflächen sind verschieden, jede liegt in `q/p` Vorräten.
  - Ein fester Anteil `φ` hat `v ≥ ηq²`.
- **Blöcke.** Bei festem Vorrat, Paar `ij` und `kl ⊂ D` bilden je `h²` Plätze die parallelen `ij`-Flächen eines echten Viererblocks, denn die Platzbedingung hängt nicht von `x_k, x_l` ab.
- **Niedrige Blöcke** (`V₄ ≤ 2q²(q−1)`): höchstens `2q/η` große Plätze. Über alle bereitgestellten Plätze ist das ein Anteil `4q/(φηh²) = 4/(φηp) → 0` der verlangten Vorkommen `φN(q/p)C(n−2,2)`.
- **Hohe Blöcke.** Ein echtes Paar `(F, kl)` entsteht aus höchstens `q/p` Vorkommen: je Vorrat ist `(Platz, kl) ↦ (F, kl)` injektiv. Die Masse aus §1 begrenzt sie. Hält.
- **Quantitativ (K8).** Mit `δ = 1` gibt es mindestens `(1−o(1))φN·C(n−2,2)` verschiedene Paare `(F, kl)` mit `v ≥ ηq²` in hohen Blöcken. Also `Σ(V₄ − X)₊ ≥ ½·ηq²·φN·C(n−2,2)(1−o(1))`. Mit (1) in der Form `2q(q−1)Jd` und `N ~ B/(2q)` folgt **`d ≥ (φη/8 − o(1))·q^{q−1}`**. Die Fensterannahme wird also gar nicht gebraucht: Eine dichte Realisierung kostet einen Faktor `q` über jedem Fenster.
- **Was wesentlich ist.** Das Argument braucht nur die Lage der Plätze (`h²` parallele je Block, `h² ≫ q`), die Wertannahme, die Verschiedenheit und die Vielfachheit `q/p`. `Y`, Diagonalen und Farben gehen nicht ein, wie die Lieferung sagt. „Gerade diese Auslassung ist nachweislich wesentlich“ stimmt in dem Sinn, dass (1) den Blocküberschuss auf Nichtsingleton-`kl`-Flächen mit `k, l ∈ D` bucht. Diese verbinden Plätze desselben Blocks, und die Relaxation bezahlt sie nicht.
- **Wortlaut.** „Eine dichte Realisierung schließt (1) aus“ heißt logisch „Realisierung ⇒ ¬(1)“. Da (1) gilt, ist das richtig. Klarer ist: **„Nach (1) gibt es keine dichte Realisierung“** (K8).

## 4. Rechenkontrolle

[`check_astra_linie_opus.py`](../../scripts/fernziel/astra_linie_gegenlese/check_astra_linie_opus.py) ist eigener Code ohne `check.py` und `weights.py`. Er arbeitet im vollen Raum. Die Gewichte sind ganzzahlig mit `lcm(1..q+2)` skaliert.

**Mengen** (11, davon 6 nicht linear):
- `CA(328;4,6,4)`, zwei Störungen davon (20 Zeilen entfernt, gierig neu überdeckt), eine gierige Überdeckung, eine „dichte Block“-Menge bei `q = 4`;
- bei `q = 3` die Achsenmenge (45 Zeilen) und ihre Vereinigung mit der Verschiebung um den Einsvektor (90 Zeilen, `M = 2`);
- bei `q = 5` zwei lineare Mengen (`M = 1`, `M = 5`), eine Störung davon (40 Zeilen) und eine „dichte Block“-Menge.
- „Dichter Block“: Im Viererwürfel liegt in jeder der `q²` parallelen Flächen eine Teilpermutation mit `q−1` Punkten, dann gierig ergänzt. Diese Mengen sollen (1) überhaupt fordern.

**Nr. 232, geprüft:**
- alle drei Gewichtseigenschaften bei zufälligem Vertreter, die schärfere Form `≤ q(q−1)` je `kl`;
- `V₄ = Singleton-Teil + Rest` exakt je Block, Singleton-Teil `≤ q²(q−1)`, die Blockungleichung, `Σ_{m≥2} m ≤ 2R`;
- die linke Seite von (1) **direkt aus den Blockwerten** (nicht aus der Restlast wie bei Astra), (1) und die scharfe Form;
- die Folgerung mit `δ = 1`, K3′.

| Menge | `q` | `M` | `R = Jd` | max Zeilenlast / Schranke | max je `kl` / `q(q−1)` | LHS (1) | RHS (1) / scharf |
|---|---:|---:|---:|---|---|---:|---|
| CA328 | 4 | 3 | 1080 | 10,5 / 18 | 6,13 / 12 | 0 | 38880 / 25920 |
| CA328 gestört (2) | 4 | 3 | 1770, 1875 | 11,8 / 18 | 6,9 / 12 | 0 | 63720, 67500 |
| gierig | 4 | 3 | 4125 | 12,5 / 18 | 7,1 / 12 | 0 | 148500 |
| dichter Block | 4 | 4 | 4005 | 12,5 / 18 | 7,25 / 12 | 0 | 144180 |
| Achsen | 3 | 1 | 180 | 6,7 / 10 | 3,3 / 6 | 0 | 3600 / 2160 |
| Achsen + Verschiebung | 3 | 2 | 630 | 5,6 / 10 | 2,6 / 6 | 28,8 (27 Blöcke) | 12600 / 7560 |
| linear | 5 | 1, 5 | 91875 | 20,4 / 28 | 13,6 / 20 | 0 | 5145000 |
| linear gestört | 5 | 2 | 64533 | 20,2 / 28 | 13,6 / 20 | 0 | 3613848 |
| dichter Block | 5 | 4 | 85974 | 20,0 / 28 | 12,8 / 20 | 49,8 (6 Blöcke) | 4814544 / 3438960 |

**Nr. 229, geprüft** für 40 Parameterkombinationen `(h, s, Z)`, zusammen 97 958 Tripel:
- Streichungen 1–3 wörtlich, ohne Wertfilter (wie bei Astra);
- (1) je Gerade, Eindeutigkeit von `F` je `(g, ij)`, Grad `≤ D ≤ Z`, Tripel je `(g,x)`;
- (2) global über alle `(g,x)` mit beiden Ungleichungen, harmonische Schranke global und je `F` (`≤ h_i h_j M`);
- die Identität `Σur = 2Σ_{m>s} m`, `r ≤ Q−2` und den Jensen-Schritt `N_g f(r/Q) ≤ (Q/2)ur` je Gerade.

Bis zu `r = 4`, `N_g = 10`, 32 020 Tripel in einem Lauf. Keine Verletzung ([`raw.txt`](../../scripts/fernziel/astra_linie_gegenlese/raw.txt), Exit 0, zweimal bytegleich).

**Negativkontrolle `NEG=1`** ([`neg.txt`](../../scripts/fernziel/astra_linie_gegenlese/neg.txt), Exit 1):
- Blockungleichung ohne Singleton-Term: 1296 Verletzungen bei CA328. Der Term `q²(q−1)` ist nötig.
- 90 gestrichene Zeilen (keine Überdeckung): (1) und `Σm ≤ 2R` scheitern. Das ist trivial, zeigt aber, wo die Überdeckung eingeht.
- 229 ohne Streichung 1: 12 684-mal ist `F` nicht eindeutig, (1) scheitert 1770-mal.
- 229 ohne Streichung 3 (dichter Block, `q = 5`): (1) scheitert 4127-mal, `r ≤ Q−2` 2651-mal.

**Nr. 233.** [`check_modell_233_opus.py`](../../scripts/fernziel/astra_linie_gegenlese/check_modell_233_opus.py) prüft:
- T1: Lasttabelle aus eigenen Formeln, alle Zeilen gleich der Lieferung;
- T2: 60 Würfel bei `p = 3`, 12 bei `p = 7`;
- T3: gemeinsame Geraden;
- T4: `r = p−1` direkt gezählt;
- T5: Typ;
- T6: Größenordnungen bis `p = 31`.

Ausgabe: [`modell.txt`](../../scripts/fernziel/astra_linie_gegenlese/modell.txt), Exit 0. Negativkontrolle `NEG=1` (Farbe ohne Kantenfärbung): T3 scheitert ([`modell_neg.txt`](../../scripts/fernziel/astra_linie_gegenlese/modell_neg.txt), Exit 1).

**Reproduktion Astra.** `check.py + weights.py` ergeben hier `dcf1b276…a7fb38`, `lineare_teilperm/check.py` ergibt `bea9816e…af537831`. Beide sind identisch mit den Lieferungen.

**Grenzen.**
- `q ≤ 5` im vollen Raum. Die linke Seite von (1) ist bei so kleinem `q` fast immer 0, (1) selbst wird also kaum gefordert. Gefordert werden die exakten Zwischenschritte.
- Bei Nr. 229 werden die exakten Ungleichungen geprüft, nicht die `o(·)`-Schritte.
- Das Modell ist zu groß für den vollen Raum (`|Y| = qP`). Geprüft sind Würfel, Geraden und Formeln.
- Die Asymptotik beruht allein auf dem Handbeweis.

## 5. Korrekturen (nur Text)

- **K1 (232, §1):** Ergänzen, dass `Σ_{ij ∩ kl = ∅} w(F_ij(y), y) ≤ q(q−1)` gilt (nur Richtungen außerhalb `{k,l}`). Damit gilt (1) mit `2q(q−1)Jd`. Ebenfalls nennen: „jede Fläche getroffen“ wird nur für `Σ_{m≥2}(m−1) = Jd` gebraucht.
- **K2 (232, Folgen):** Die Wahrscheinlichkeit explizit nennen: `≤ (1+1/δ)·2C/q·(1+o(1))`. Präzise heißt „fast alle“: Die Menge der Paare `(F, kl)` in Blöcken über `(1+δ)q²(q−1)` hat `v × gleichverteilt`-Masse `O_{C,δ}(1/q)`.
- **K3 (232, Folgen):** Den festen Anteil ausschreiben: Werte `≥ ηq²` tragen `≥ (2/C − 2√η − o(1))qR`, positiv für `η < 1/C²`. Für `m > √η q` wird `√η q ≥ 2` benutzt.
- **K4 (229, Ergebnis):** Fassung mit `M` und Rundung wie unten. Kern ausweisen: Auf jeder Fensterfolge mit `T = o(q)` und `h = ⌊c√(q/M)⌋` gilt `(2/C)(1 + c²/(c²−1)²) ≤ 1`.
- **K5 (229, §3 nach (3)):** `ε < 2/C` nennen, damit `w` von 0 weg beschränkt ist und `N/(q|V|) ≥ q(1−o(1))` gilt.
- **K6 (229, (4)):** Die Begründung in zwei Schritten schreiben. (i) Alle `V`-Flächen haben `m > s`, also gilt `Σ_{G∉V, m>s} 2m ≤ (2−2w+o(1))R`. (ii) Der `V`-Anteil auf Geraden mit `r ≥ λq` ist `≤ Σ_{r≥λq} u·(1 + 4/ε + A) ≤ O(R/(λq))·o(q) = o(R)`.
- **K7 (229):** Wie Nr. 216: `α, β` sind nicht explizit (Widerspruchsargument über die Folge).
- **K8 (233, Ergebnis und §5):** Statt „Eine dichte Realisierung … schließt (1) aus“: „Nach (1) gibt es keine dichte Realisierung …“. „Dicht“ definieren: festes `η > 0`, fester Anteil `φ` der `N` Ausgangsflächen mit `v ≥ ηq²`, Flächen verschieden, je Vorrat ein Koordinatensystem, Vielfachheit `q/p`. Quantitativ ergänzen: Jede solche Realisierung hat `d ≥ (φη/8 − o(1))q^{q−1}`. Die Fensterannahme ist dafür entbehrlich. Dieselbe Korrektur gilt für die Zeile Nr. 233 in Nachtrag 64.
- **K9 (233, §2 letzter Absatz):** „Das ist die Skala `q²/h² = p` aus Nr. 229“ ersetzen durch „Die Skala von Nr. 229 (3) ist `q²/h² = p²`. Ein Vorrat liefert nur `p` der `q` Außenrichtungen und bleibt mit `r = p−1` darunter.“
- **K10 (233, §4 „Bedeutung“):** Ergänzen: Die Konstanten treffen K3′ nicht. Der Wert der Ausgangsflächen ist `~ qB/2` gegen `≈ qB` im Fenster, die Last `≈ 3,4B`.

## 6. Belegart-Empfehlung und Fassung für das Register

| Nr. | Aussage | Empfehlung |
|---|---|---|
| 232 | Viererblock-Schranke und Folgerungen im Fenster (Fassung unten) | **B** (Handbeweis Codex/Astra, gegengelesen von Claude Opus als zweiter Modellfamilie; exakte Zwischenschritte bei `q = 3, 4, 5` an 11 Mengen mit eigenem Code; Negativkontrolle greift) |
| 229 | Faktor `c > 1` in Nr. 216 (Fassung unten) | **B** (Handbeweis, gegengelesen; (1), (2), Gradschranke, harmonische Schranke, Identität und Jensen-Schritt an 40 Parameterläufen exakt; beide Streichungen per Negativkontrolle als wesentlich gezeigt) |
| 233 | Vorratsmodell und Relaxation; keine dichte Realisierung (Fassung unten) | **B** als Modellaussage (Relaxation, Tabelle und Würfel nachgerechnet); der Ausschluss dichter Realisierungen ist **B** als Korollar von Nr. 232 |
| 234 | offen | offen (unverändert) |

**Fassung Nr. 232.** Echte Arrays `t = q`, `k = q+2`, Geradenwiederholungen erlaubt.
- Ein Block sind die `q²` parallelen `ij`-Flächen eines Viererwürfels mit freien `i,j,k,l`, `V₄` die Summe ihrer `v`.
- Dann gilt `Σ_{Blöcke}(V₄ − q²(q−1))₊ ≤ 2q(q−1)Jd ≤ 2(q−1)(q+2)Jd`.
- Im Fenster `d ≤ Cq^{q−2}`, mit `F ~ v` und `kl` gleichverteilt:
  - Der Block liegt mit Wahrscheinlichkeit `≤ (1+1/δ)·2C/q·(1+o(1))` über `(1+δ)q²(q−1)`.
  - In den übrigen Blöcken liegen höchstens `(1+δ)(q−1)/η` Flächen mit `v ≥ ηq²`.
  - Flächen mit `v ≥ ηq²` tragen `≥ (2/C − 2√η − o(1))qR` Wert.
- Ohne Lückenschranke und ohne `T = o(q)`.

**Fassung Nr. 229.**
- Für feste `C > 0`, `M ≥ 1` und `c > 1` mit `C < 2 + 2c²/(c²−1)²` gibt es `α, β > 0` und `q₀` mit folgender Eigenschaft: Jedes Array mit Geradenbesetzung `≤ M`, `q ≥ q₀` und `d ≤ Cq^{q−2}` trägt mindestens `βJd` Überschuss auf Flächen mit `m ≥ αq` und `min(a,b) < q − c√(q/M)`.
- Bei `M = 1` sind das Teilpermutationen mit `αq ≤ m < q − c√q`.
- Zu jedem `C` gibt es solche `c > 1`, etwa bei `C = 4` jedes `c < (1+√5)/2`.
- Die Konstanten sind nicht explizit.
- Kern: Auf Fensterfolgen mit `T = o(q)` gilt `(2/C)(1 + c²/(c²−1)²) ≤ 1`.

**Fassung Nr. 233.** Modell bei `q = p³`, `h = p²`, `p ≥ 3` prim.
- Vorräte `Y` aus (2), Plätze mit Diagonale (`m = q−h+1`, `h−1` Lücken je Richtung, Geraden einfach).
- In der Relaxation werden je Vorrat alle `Y`-Flächen bezahlt. Zwischen Vorräten werden nur die Ausgangsflächen identifiziert. Flächen zwischen Diagonalen verschiedener Plätze und über Vorräte hinweg sind weder gefordert noch bezahlt.
- Dann kosten `N ~ B/(2q)` Ausgangsflächen mit Wert `~ q²` zusammen `O(qN) = O(B)`. Je belegter `K`-Gerade sind `Θ(q²)` Richtungspaare Rechteckpaare.
- Nach Nr. 232 gibt es keine dichte Realisierung: Vorrat in einem Koordinatensystem, Flächen verschieden, Vielfachheit `q/p`, ein fester Anteil `φ` mit `v ≥ ηq²`. Jede solche Realisierung hat `d ≥ (φη/8 − o(1))q^{q−1}`.

Ob eine zweite Gegenlese durch ChatGPT nötig ist, entscheidet die Abnahme. Für die Restfrage 234 (dünn verteilte Ausgangsflächen) sagt K8 genau, was ein Gegenmodell vermeiden muss. Es darf im Mittel nur `O(q/η)` große Ausgangsflächen je echtem Viererblock haben.

Reproduktion: `python3 -I scripts/fernziel/astra_linie_gegenlese/check_astra_linie_opus.py` (Exit 0, `ALL CHECKS PASSED`, etwa 40 s). Negativkontrolle `NEG=1 …` (Exit 1). `python3 -I scripts/fernziel/astra_linie_gegenlese/check_modell_233_opus.py` (Exit 0, etwa 40 s), mit `NEG=1` Exit 1. SHA-256: `raw.txt` `e3ec83ba…be0dab`, `modell.txt` `7bf1434b…cdb5af10`. Alle Werte stehen in `SHA256SUMS` im Skriptordner.
