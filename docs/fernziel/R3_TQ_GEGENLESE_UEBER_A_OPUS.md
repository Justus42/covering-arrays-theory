# Gegenlese „Über Klasse (a)“: Satz I–III und Fensterfolgerung

**Ergebnis.** Satz I–III halten. Die Fensterfolgerung hält mit Präzisierung im Text. Ich habe keinen Fehler und keine Doppelzählung gefunden.

- Die Einfachzählung in §2 stimmt, auch wenn die Schnittgerade von `F` und `F′` leer ist. Je empfangender Restfläche passen die Beiträge in `m_G − 1`.
- Im entscheidenden Fall „Projektion auf genau eine belegte Gerade“ ist die Verrechnung richtig. Gruppen mit `n ≤ b` werden gegen `Σb = 2N₂` gebucht. Bei `n > b` ist die empfangende Fläche klein, `m_G ≤ (2h+1)M`.
- Die Summation von `N₁` stimmt in beiden Teilen (`e_g ≤ Z` und `e_g > Z`).
- `v ≤ ab − m ≤ min(a,b)(m−1)` und K3′ gelten ohne Klassenannahme.
- Die Fensterfolgerung folgt aus Satz I per Widerspruch: `T = Ω_{C,c}(q)`, daraus `α, β > 0`. Die Konstanten sind dabei nicht explizit.
- Die Lemma-Z-Folgerung folgt sogar direkt aus Satz I, ohne Fenster. Dort gilt `T ≤ L + o(q)`.
- Die Rolle von `c√q` ist die Kapazität `h²M` des Rechtecks der beidseitig fehlenden Werte. Das Rechteckmodell zeigt, dass `c < 1` für dieses lokale Argument scharf ist.
- §4 (Punkt 4) hält als lokale, bedingte Aussage.

Nötig sind nur Präzisierungen (K1–K8). **Empfehlung: Nr. 215 → B, Nr. 216 → B (in der Fassung unten), Nr. 217 → B als lokale Aussage (global offen), Nr. 218 Messung reproduziert.**

15.12.2026 · Lauf-ID `GEGENLESE-UEBER-A` · Claude Opus (Claude Code) · Gegenstand: [`R3_TQ_UEBER_KLASSE_A_ASTRA.md`](R3_TQ_UEBER_KLASSE_A_ASTRA.md) §1–4 (Codex/Astra, #448), Einordnung [Nachtrag 55](R3_TQ_ABNAHME_2_CLAUDE.md). Zielzelle R3/R4, `CA(q^q+d; q, q+2, q)`. Art der Arbeit: Beweisprüfung von Hand. Dazu kommt eine eigene Rechenkontrolle mit neuem Code im vollen Raum `[q]^{q+2}`, `q = 4, 5`, für 12 Mengen (13 Läufe), davon 8 nicht linear. Seed 20261215. Hardware: Intel Xeon 2,3 GHz, 4 Threads, davon 1 genutzt. Python 3.13.18, nur Standardbibliothek. Laufzeit: Kontrolle 24,5 s, Wiederholung bytegleich 24,4 s, Negativkontrolle 25 s, Reproduktion `check.py` 4,1 s. Durchsatz und Bestwert entfallen. Die Lieferung und THEOREMS habe ich nicht geändert.

## 1. Rahmen: Definitionen, `v`, K3′ (Auftrag Punkt 2): hält

- **`R = Jd`.** Jeder Punkt liegt in genau `J` Flächen, es gibt `J q^q` Flächen, und jede ist getroffen. Also `Σ_G (m_G − 1) = J(B+d) − JB = Jd`. Das gilt ohne Klassenannahme.
- **`v ≤ ab − m`.** Das Gitter von `G` sind die `ab` Schnittpunkte belegter Geraden der beiden Richtungen. Jeder Punkt von `S ∩ G` liegt auf einer belegten Geraden jeder Richtung, also im Gitter. Verschiedene Punkte haben verschiedene Positionen. Es bleiben `ab − m` leere Gitterpositionen. Dort ist `t(x) ≥ 2`, also `2/t ≤ 1`.
- **`ab − m ≤ min(a,b)(m−1)`.** Wegen `a, b ≤ m` gilt `ab − m − a(m−1) = a(b−m) − (m−a) ≤ 0`, symmetrisch für `b`.
- **K3′.** Die Zeile Satz T′ (B) gilt für alle echten Mengen. Aus `d(q+1+Jv̄) = (q−1)B + n₀ + qP₁` mit `n₀, P₁ ≥ 0` folgt `Σv ≥ (q−1)B − (q+1)d`. Das `v` dort ist dasselbe wie hier. Zusammen mit `Σv ≤ Σ min(a,b)(m−1) ≤ qR` folgt `R > 0`.
- **`T`.** Für eine Restfläche ist `(a+b)/2 ≥ min(a,b)`. Damit `Σ_Rest v ≤ Σ(a+b)(m−1)/2 ≤ TR`. Richtig.
- **`P`-Konto.** `Σ_{F∈H} P(F) = Σ_{g: D_g>0} Σ_{G Rest ∋ g}(m_G − 1)`, denn `Σ_{F∈H, F⊃g} 1/D_g = 1`. Eine Restfläche hat genau `a_G + b_G` belegte Geraden. Also `Σ_H P ≤ Σ_Rest (a+b)(m−1) ≤ 2TR`. Richtig, numerisch als Gleichung der beiden ersten Ausdrücke geprüft.
- **`U`.** Belegte Geraden je Restfläche: `a + b ≤ 2m ≤ 4(m−1)` für `m ≥ 2`, und `r ≤ M`. Also `1 ≤ U ≤ M`. `U` hängt von `S` und `H` ab.
- **`H`.** „Maximale Geradenbesetzung innerhalb H von `o(q)`“ wird nur in §2 gebraucht, bei der dritten Streichung `|S ∩ F ∩ F′| = o(q)`. In Satz I folgt es aus `M ≤ TM = o(q)` (K1).

## 2. §2 Kosten der Querschnitte, Einfachzählung (Punkt 1): hält

- **Reduktion.** `Σv = Σ_Rest v + Σ_H v ≤ TR + εqR + #(wertvoll)·q²`. Wertvolle `F ∈ H` haben `m_F − 1 ≥ q − h − 1 ≥ q/2` und `m_F − 1 ≤ q/ε`, wegen `v ≤ q²`. Also genügt `#(wertvoll) = o(R/q)`. In allen drei Fällen ist `T = o(q)`, auch in III wegen `T² ≤ T²L = o(q²)`.
- **Dichte Richtungen.** `(1−ρ)q` Flächen in `H` einer Querorientierung haben je `≥ q − h` belegte `c`-Geraden, verschieden über die Flächen. Unbelegt sind also höchstens `q² − (1−ρ)q(q−h) ≤ (ρ + h/q)q²` Positionen. Der Schluss aus Lemma K′ stimmt: `2/(2+τ) ≤ 1 − τ/(k+2)` auf `[0,k]`, summiert `v ≤ 2Z/(k+2) + k(ρ+h/q)q²/(k+2)`. Für wertvolles `F` folgt `2/(k+2) ≥ (15/16)ε − o(1) ≥ ε/2`, also **`k ≤ 4/ε`** für große `q` (K3).
- **`D_g ≤ 1 + k + e_g`.** Durch `g` geht je Außenrichtung genau eine Fläche. Hier steht eine Ungleichung, keine Identität wie MF (3), denn ein dichter Würfel kann Restflächen durch `g` enthalten. `e_g` ist für alle `2q` Geraden erklärt. `E` ist die Zahl der `H`-Querflächen in nicht dichten Richtungen, denn jede schneidet `F` in genau einer Geraden (K2). `E = #F′` habe ich numerisch geprüft.
- **Streichungen.** `F ∥ {i,j}`, `F′ = g + L_c ∥ {i,c}`, `g` die `i`-Gerade bei `x_j = β₀`. Für `α` sei `G_α ∥ {j,c}` bei `x_i = α`.
  - Gestrichen wird `α`, wenn `F` dort keinen Punkt hat (`≤ h`), wenn `F′` dort keinen Punkt hat (`≤ h`), wenn ein Punkt auf `g` liegt (`≤ |S∩g| = o(q)`) oder wenn `G_α ∈ H` (`< (1−ρ)q`, da `c` nicht dicht).
  - Es bleiben `> ρq − 2h − o(q) ≥ ρq/2`.
  - Für jedes verbleibende `α` liegt ein Punkt von `F′` bei `x_i = α` nicht auf `g = F ∩ F′`, also außerhalb `F`. Er liegt in `G_α`, einer Restfläche durch die belegte `j`-Gerade `g_α = G_α ∩ F`.
- **Einfachzählung bei festem `F`, hält.** Eine Einheit ist ein Paar `(F′, α)` mit genau einem gewählten Punkt.
  - `G_α` bestimmt `c`, die Orientierung und `g_α`.
  - Verschiedene `F′` derselben Orientierung im selben Würfel haben verschiedene `β₀`. Ihre Punkte in `G_α` liegen auf verschiedenen `c`-Geraden und sind daher verschieden.
  - `G_α ∩ F = g_α` trägt mindestens einen Punkt. Also passen alle Einheiten in `G_α` in `m_{G_α} − 1`, auch bei leerem `g`.
  - Bei vertauschten `i, j` empfangen Flächen `∥ {i,c}`, also andere Flächen.
  - Damit ist die gewichtete Summe aller Einheiten höchstens `P(F)`.
- **Cauchy.** Je `F′` liegen die Einheiten auf `≥ ρq/2` verschiedenen belegten `j`-Geraden. `Σ 1/D ≥ (ρq/2)²/Σ D` und `Σ_{belegt} D ≤ q(1+k) + E`. Über alle `E` Flächen `F′` folgt `P(F) ≥ E(ρq/2)²/(q(1+k)+E)`. Der Ausdruck wächst in `E`. Für `E ≥ A`, `A ≤ q` gilt `P(F) ≥ Aρ²q/(4(k+2)) = Ω_ε(Aq)`. Also `#{wertvoll, E ≥ A} ≤ 2TR/Ω_ε(Aq) = o(R/q)` für `T ≪ A`. Richtig.
- **`V`.** `F ∈ V` hat mindestens `q − k − E > q − O(1) − A = q − o(q)` freie Richtungen. In jeder liegen `≥ q − 1` Punkte außerhalb `F`, einer je Parallelschicht. `|V| ≤ 2R/q`.

## 3. §3 Freie Richtungen und Summation von `N₁` (Punkt 1): hält

- **Zwei Geraden.** Wie in MF2, gegengelesen.
  - `G = g + L_c` ist eine Restfläche, weil `c` frei ist. `G ∩ F = g` ist belegt. Daraus `n ≤ m_G − 1`.
  - Die Querlinien `g′ ∋ p` unterscheiden die Positionen und haben `e_{g′} ≥ e_g`. Daraus `n e_g ≤ r(E − e_g) < rA`, also `n D_g ≤ (1+k)(m_G−1) + rA`.
  - Bei festem `(G, g)` liegt `c` fest, und es gibt höchstens `D_g` Flächen `F`.
  - Summiert über die in `U` gezählten Paare: `N₂ ≤ (1+K_ε)·2TR + 4AUR`.
  - Bei `T ≪ A ≪ q/U` ist das `o(qR)`. Das setzt `TU = o(q)` voraus, in I folgt es aus `U ≤ M`.
- **II.** Jede unbelegte Gerade von `F` spannt mit freiem `c` eine Restfläche mit `m ≤ L` auf. Punkte mit mindestens einer unbelegten Geraden sind also höchstens `2hL ≤ (1−γ)q` je `(F, c)`. Daraus `N₂ ≥ |V|(q−o(q))(γq−1)`, also `|V| = o(R/q)`. Richtig. Bei `h = 0` ist `2hL = 0`.
- **Eine Gerade (Fall I), Verrechnung.** Für belegtes `g` und freies `c` zählen `n` (nur `g` belegt) und `b` (beide belegt, vor der Zuordnung).
  - Jeder Zwei-Geraden-Punkt zählt in `b` bei beiden Geraden, unabhängig von der Zuordnung. Also `Σb = 2N₂`, und Gruppen mit `n ≤ b` kosten höchstens `2N₂`.
  - Die Projektion eines `n`-Punktes liegt auf einer der `≤ h` unbelegten Querlinien. Je `c`-Geraden gibt es höchstens `M` Punkte, also `n ≤ hM`. Das gilt für alle Gruppen.
  - `m_G = |S∩g| + n + b` exakt, denn jeder Punkt von `G ∖ F` projiziert auf `g`.
  - Bei `n > b` folgt `m_G ≤ M + 2hM`. **Hier hält die Dichotomie „verrechnen oder empfangende Fläche klein“.**
- **Summation `N₁`, hält.**
  - (i) Gruppen mit `n ≤ b`: `≤ 2N₂`.
  - (ii) `n > b`, `e_g ≤ Z`: Für festes `(G, g)` liegen `c` und `g` fest. Die beteiligten `F` enthalten `g`, sind also höchstens `D_g ≤ 1 + k_{F*} + e_g^{(F*)} ≤ 1 + K_ε + Z` viele, mit einem beteiligten `F*`. Je `F` ist `n ≤ m_G − 1`. Je `G` gibt es `≤ a_G + b_G ≤ 2m_G ≤ 6hM` belegte Geraden (`h ≥ 1`). Zusammen `≤ 6(1+K_ε+Z)hM·R`.
  - (iii) `e_g > Z`: je `F` weniger als `A/Z` Geraden, je Gerade und freiem `c` gilt `n ≤ hM`. Zusammen `≤ |V|·q(A/Z)hM ≤ 2√A·hM·R` mit `Z = √A`.
  - Also `N₁ ≤ 2N₂ + O_ε((1+√A)hMR)`. Es gilt `√A·hM = √(AM)·√(h²M) = o(√q)·O(√q) = o(q)`. Der Term `1·hM` braucht zusätzlich `hM = o(q)`. Das folgt aus `h²M = O(q)` und `M = o(q)` (K4).
  - Der Ersatz von `6hM` durch `a_G + b_G` und das `P`-Konto wäre schlechter, `(1+Z)TR`. Bei großem `T` ist `T√A` nicht `o(q)`. Die Wahl in der Lieferung ist also die richtige.
- **Schluss I.** Über den `≤ h_i h_j ≤ h²` Positionen mit zwei unbelegten Geraden liegen höchstens `h²M ≤ (1−γ)q` Punkte je `(F, c)`. Daraus `N₁ + N₂ ≥ |V|(q−o(q))(γq−1)`, also `|V| = o(R/q)`. Richtig.
- **III.** Die Parameter sind verträglich: `T ≪ q²/(TL)` gilt genau bei `T²L = o(q²)`, und `AL/q ≪ q/T` genau bei `A ≪ q²/(TL)`.
  - Leere `i`-Geraden und solche mit `e_g > Z` fassen `≤ (h + A/Z)L ≤ (1−γ)q + o(q)` Punkte.
  - Der Rest, `≥ γq/2` je `(F, c)`, liegt in Restflächen `g + L_c` mit belegtem `g` und `D_g ≤ 1 + K_ε + Z`. Daraus `P(F) ≥ Ω_γ(q²)/(1+K_ε+Z)` und `|V| = O((1+Z)TR/q²) = o(R/q)`. Richtig. III braucht weder `N₂` noch `U` noch `M`.
- **Abgleich.** In Klasse (a) mit `h = 0` gilt `T ≤ L`. Dann gibt II MF2 (`LU = o(q)`) und III die Schwelle aus MF (`L³ = o(q²)`). Das stimmt mit Nr. 208/212 überein.
- **Am Rand.** Z(a′) mit festem `δ > 0` ist nicht enthalten, weil `h = o(q)` verlangt wird. Das behauptet die Lieferung auch nicht.

## 4. Fensterfolgerung, Wahl von `h`, `α` und Rolle von `c√q` (Punkt 3): hält mit Präzisierung

- **Fensterbilanz.** Aus K3′ und `d ≤ Cq^{q−2}` folgt `Σv/(qR) ≥ ((q−1)q² − (q+1)C)/(qJC) → 2/C`, also `Σv ≥ (2/C − o(1))qR`. Die Lieferung nennt das nicht ausdrücklich (K6).
- **`T = Ω(q)`.** Sei `M = 1` und `h = ⌊c√q⌋`. Dann gilt `h²M ≤ c²q`, also `γ = 1 − c²`, und die Geradenschranke in `H` ist 1.
  - Gäbe es `q_n → ∞` und Arrays im Fenster mit `T/q → 0`, so ergäbe Satz I `Σv = o(qR)`. Das widerspricht der Fensterbilanz.
  - Also gibt es `β₀ = β₀(C,c) > 0` und `q₀` mit `T ≥ β₀q` für alle solchen Arrays mit `q ≥ q₀`.
  - Das Argument ist nicht effektiv. `α, β` existieren, sind aber nicht ausgerechnet (K6).
- **`α, β`.** Mit `p` = Überschussanteil der Restflächen mit `m ≥ αq` gilt `T ≤ max(1, αq + pq)`, wegen `(a+b)/2 ≤ min(q, m)`. Bei `β₀q > 1` folgt `p ≥ β₀ − α`. Mit `α = β = β₀/2` ist das die Behauptung.
- **Restflächen.** Restfläche heißt `min(a,b) < q − h`. Bei `M = 1` ist `a = b = m`, also liegt eine Teilpermutation vor mit `m ≤ q − h − 1 < q − c√q`, wegen `⌊x⌋ + 1 > x`. Die Rundung schadet in dieser Richtung nicht.
- **Lemma-Z-Folgerung.** Sie gilt direkt aus Satz I, ohne Fenster.
  - Wähle `c < c′ < 1`, `h = ⌊c′√q⌋ ≥ c√q` für große `q`. Dann liegt jede Fläche mit `m ≥ q − c√q` in `H`.
  - Restflächen haben `m ≤ L` oder sind Ausnahmen. Daraus `T ≤ L + q·o(1) = o(q)` und `TM = o(q)`, `h²M ≤ c′²q`.
  - Satz I gibt `Σv = o(qR)`, also `η_ε → 0` und `d = ω(q^{q−2})` auf jeder solchen Folge.
  - Die Folgerung braucht nur `M = 1` (oder `M = O(1)` mit `min(a,b) ≥ q − c√(q/M)` statt `m ≥ q − c√q`). Gleichwertig genügt: Für jedes feste `α > 0` geht der Überschussanteil auf `αq ≤ m < q − c√q` gegen 0 (K7).
- **Rolle von `c√q`.**
  - Die Schlusszählung in I braucht, dass das Rechteck der beidseitig fehlenden Werte, `h_i × h_j ≤ h²` Positionen mit je `≤ M` Punkten, nicht alle `q − 1` Schichtpunkte fassen kann. Also `h²M ≤ (1−γ)q`, d. h. `h ≤ c√(q/M)` mit `c < 1`.
  - Dieselbe Größe `h²M = O(q)` braucht die Summation von `N₁`.
  - Das Rechteckmodell (§4 der Lieferung) zeigt die Schärfe für das lokale Argument. Bei `h²M = q − 1` liegen alle Schichtpunkte über dem Rechteck. Dann gilt `N₁ = N₂ = 0`, `P(F) = 0` und `v(F) = (q−s)(q−s−1) ~ q²`.
  - Für `c ≥ 1` liefert §3 also nichts. Das ist eine Grenze der Methode, kein Gegenbeispiel zu Z.

## 5. §4 Rechteck der beidseitig fehlenden Werte (Punkt 4): hält als lokale, bedingte Aussage

- **Konzentration.** Die Aussage ist bedingt: `TM = o(q)` für ein `h` mit `h²M = O(q)`, im Fenster. Nach §4 der Gegenlese ist das bei `M = 1` nur für `h ≥ √q (1 − o(1))` möglich.
  - `N₁ + N₂ = o(qR)` bleibt richtig, denn der Schluss nutzt nur `h²M = O(q)`.
  - Im Fenster folgt `Σ_V v ≥ (2/C − ε − o(1))qR`, also `|V| = Ω_C(R/q)` für `ε < 2/C`.
  - Jede Schicht mit einem Punkt außerhalb des Rechtecks kostet ein Tripel. Dazu Markov, und die nicht freien Paare sind `≤ (k + A)|V| = o(|V|q)`.
  - Das Produkt der Fehlzahlen ist `h_i h_j ≥ (q − o(q))/M`. Richtig.
- **Lokale Grenze.** Die Konstruktion stimmt und ist bei `s = 3, 4, 5` nachgebaut.
  - Die Würfel schneiden sich nur in `F`.
  - Querflächen haben 1 oder `s` Punkte.
  - Alle Geraden sind einfach.
  - Über dem belegten Gitter liegen keine Punkte, also `v(F) = (q−s)(q−s−1)` mit `t = 2`.
  - `P(F) = 0` für `H = {F}`.
  - Das ist kein Gegenbeispiel zu Z, wie die Lieferung sagt.
- **Lochschnitt-Absatz.** Die Implikation stimmt: `N₁ + N₂ ≥ Σ_{(F,c)}(#Außenpunkte − h²M)`. Ein Mittel `≥ h²M + Ω(q)` genügt. Der Absatz enthält keine weitere Behauptung.
- **Präzisierung (K8).** „nur das Rechteck … als möglicher Speicher fast aller Zusatzpunkte“ gilt nur unter `TM = o(q)` und nur für alle bis auf `o(|V|q)` Paare `(F, c)` und alle bis auf `o(q)` Schichten je Paar. Es gilt nicht global.

## 6. Rechenkontrolle

[`check_ueber_a_opus.py`](../../scripts/fernziel/ueber_a_gegenlese/check_ueber_a_opus.py) ist eigener Code ohne `check.py` und `check_mf2_opus.py`. Er arbeitet im vollen Raum `[q]^{q+2}` ohne Quotienten. Gerechnet wird exakt (`Fraction`, `v` ganzzahlig mit `lcm(2..q+2)` skaliert). Geprüft wird **jede** Fläche in `H`, nicht nur wertvolle. Dicht heißt `≥ θ` `H`-Flächen in einer Querorientierung (`θ = 2` bei `q = 4`, `3` bei `q = 5`), `Z = 1`.

**Mengen.** Es sind 12 Mengen in 13 Läufen, davon 8 nicht linear:
- `CA_328_4_6_4` mit `h = 1, 2`,
- 3 zufällige minimale Überdeckungen bei `q = 4`,
- 2 Störungen von `CA_328` (20 Punkte entfernt, gierig neu überdeckt),
- 4 lineare Mengen `Λ⁻¹(W)` über `F_5`, eine mit `M = 5`,
- 2 nichtlineare Störungen einer davon (40 Punkte entfernt, `M = 2`).

**Global geprüft:**
- `R = Jd`,
- `v ≤ ab − m ≤ min(a,b)(m−1)` für alle Flächen,
- K3′,
- `Σ_Rest v ≤ TR`,
- die Umordnung `Σ_H P = Σ_{g:D>0} Σ_{G Rest}(m−1)` und `≤ 2TR`,
- `U ≤ M`.

**Je `F ∈ H` geprüft:**
- `D_g ≤ 1+k+e_g`, `E = #F′`, unbelegte `c`-Geraden je dichter Richtung `≤ q² − θ(q−h)`, Lemma K′ in beiden Formen.
- §2: jede Streichung, Einheiten außerhalb `F` und paarweise verschieden, Kapazität `m_G − 1`, gewichtete Summe `≤ P(F)`, Cauchy-Schranke.
- `#frei ≥ q−k−E`, `≥ q−1` Außenpunkte.
- §3: `N₀ ≤ h_i h_j M ≤ h²M`, `Σb = 2N₂`, II-Kapazität `≤ 2hL`.
- Zwei Geraden: `n ≤ m_G − 1`, `n e_g ≤ r(E−e_g)`, `n D_g ≤ (1+k)(m_G−1) + rE`.
- Eine Gerade: `n ≤ hM`, `m_G = |S∩g| + n + b` exakt, `n > b ⇒ m_G ≤ (2h+1)M`.
- III: Kapazität und `P(F) ≥ Σ/(1+k+Z)`.

**Global über `(G, g)` geprüft:** `#F ≤ D_g`, `N₂` je Paar `≤ (1+K)(m_G−1) + rA`, `N₁(n≤b) ≤ 2N₂`, `N₁(n>b, e≤Z)` je Paar `≤ (1+K+Z)(m_G−1)` mit `#F ≤ 1+K+Z`, Geradenzahl `≤ 6hM`, `N₁(e>Z)`.

**Ergebnis.** Keine Verletzung ([`raw.txt`](../../scripts/fernziel/ueber_a_gegenlese/raw.txt), Exit 0, zweimal bytegleich).
- Die Störungen erzeugen den entscheidenden Fall echt: 5420–5465 Gruppen mit `n > b` je Menge bei `q = 5`, 57–86 bei `q = 4`. Dazu 21–111 zugewiesene Punkte mit `e > 0`, bei `q5-lin-M` 5000.
- Astras Mengen hatten keine Gruppe mit `n > b`.

**Negativkontrolle `NEG=1`** (Zuordnung zur Geraden mit größerem `e`). `n e_g ≤ r(E−e_g)` scheitert 15041-mal, `n D_g ≤ …` 2017-mal ([`neg.txt`](../../scripts/fernziel/ueber_a_gegenlese/neg.txt), Exit 1). Die Prüfung greift.

**Rechteckmodell** `s = 3, 4, 5`: Prüfungen wie in §5, `h²M = q − 1`.

**Reproduktion Astra.** `python3 -I scripts/fernziel/ueber_klasse_a/check.py` ergibt hier dieselbe SHA-256 `4f9dd863…09302d` (4,1 s).

**Grenzen.** `q ≤ 5` im vollen Raum. Geprüft werden die exakten Zwischenungleichungen, nicht die `o(·)`-Schritte. Die Asymptotik beruht allein auf dem Handbeweis. Ein Fall `n ≤ b` mit `m_G > (2h+1)M` kam nicht vor, weil die Restflächen bei `q ≤ 5` zu klein sind. Die Notwendigkeit der Verrechnung ist also nicht numerisch belegt, nur ihre Richtigkeit.

## 7. Korrekturen (nur Text)

- **K1 (§1, Definition `H`):** „maximale Geradenbesetzung innerhalb H“ als `max_{F∈H} max_{ℓ⊂F} |S∩ℓ| = o(q)` schreiben. Benutzt wird es nur bei der dritten Streichung in §2. In I folgt es aus `TM = o(q)`.
- **K2 (§2):** `D_g ≤ 1+k+e_g` ist eine Ungleichung (dichte Würfel können Restflächen durch `g` haben). `e_g` ist für alle `2q` Geraden erklärt. `E` ist die Zahl der `H`-Querflächen in nicht dichten Richtungen, jede schneidet `F` in genau einer Geraden.
- **K3 (§2):** Explizit: Für wertvolles `F` und große `q` gilt `k ≤ 4/ε` (aus `v(F) ≥ εq(q−h−1)`).
- **K4 (§3, Fall I):** „Sonst gilt `n ≤ hM`“ ersetzen durch „Stets gilt `n ≤ hM`; bei `n > b` zusätzlich `m_G ≤ (2h+1)M`“. Das wird so auch bei `e_g > Z` benutzt. Ergänzen: `hM = o(q)` folgt aus `h²M = O(q)` und `M = o(q)`. Das braucht der Term `1·hM`.
- **K5 (§3, zwei Geraden):** Die Abschätzung `n D_g ≤ (1+k)(m_G−1) + rA` braucht `E < A`, also `F ∈ V`. Das kurz nennen.
- **K6 (§4, Verteilung):** Die Fensterbilanz `Σv ≥ (2/C − o(1))qR` ausschreiben. Das Widerspruchsargument liefert `β₀(C,c)` nicht explizit. Mit `α = β = β₀/2`.
- **K7 (Ergebnis, §4):** Die Lemma-Z-Folgerung folgt direkt aus Satz I (`T ≤ L + o(q)`), ohne Fenster.
  - Sie gilt für `M = 1`. Für `M = O(1)` heißt die Bedingung `min(a,b) ≥ q − c√(q/M)`, nicht `m ≥ q − c√q`.
  - Gleichwertig: Für jedes feste `α > 0` trägt `αq ≤ m < q − c√q` einen Überschussanteil `o(1)`.
  - Die Rundung erledigt `h = ⌊c′√q⌋` mit `c < c′ < 1`.
- **K8 (Ergebnis, §4 Konzentration):** „nur das Rechteck … fast aller Zusatzpunkte“ ist bedingt durch `TM = o(q)` bei `h²M = O(q)`, im Fenster. Es gilt für alle bis auf `o(|V|q)` Paare `(F,c)` und alle bis auf `o(q)` Schichten je Paar. Die Aussage ist lokal.

## 8. Belegart-Empfehlung und Fassung für das Register

| Nr. | Aussage | Empfehlung |
|---|---|---|
| 215 | Satz I–III (siehe Fassung) | **B** (Handbeweis Codex/Astra, gegengelesen von Claude Opus als zweiter Modellfamilie; exakte Zwischenschritte bei `q = 4, 5` an 12 Mengen, davon 8 nicht linear, mit eigenem Code; Negativkontrolle greift) |
| 216 | Fensterfolgerung und Lemma-Z-Folgerung (siehe Fassung) | **B** (folgt aus 215 und K3′; `α, β` nicht explizit) |
| 217 | Konzentration auf das Rechteck, lokale Grenze `h²M = q − 1` | **B lokal**, bedingt durch `TM = o(q)` bei `h²M = O(q)`; global offen; Modell bei `s = 3, 4, 5` nachgebaut |
| 218 | Messung (Astra) | Messung, reproduziert (SHA-256 identisch) |

**Fassung Nr. 215.** Echte Arrays `t = q`, `k = q+2`, `R = Jd`.
- `H` ist eine beliebige Familie von Flächen mit `min(a,b) ≥ q − h`, `h = o(q)`, und Geradenbesetzung in `H`-Flächen `o(q)`. Restflächen sind alle übrigen.
- `T = max(1, Σ_Rest (a+b)(m−1)/(2R))`, `U` wie in MF2 über Restflächen.
- Mit festem `γ ∈ (0,1)` impliziert jede der Bedingungen `Σv = o(qR)`, also `η_ε → 0` für jedes feste `ε` und `d = ω(q^{q−2})`:
  - I: `TM = o(q)`, `h²M ≤ (1−γ)q`;
  - II: `TU = o(q)`, Restflächen `≤ L`, `2hL ≤ (1−γ)q`;
  - III: Restflächen `≤ L = o(q)`, `T²L = o(q²)`, `hL ≤ (1−γ)q`.
- In Klasse (a) mit `h = 0` gibt das Nr. 212 (II) und Nr. 208 (III).

**Fassung Nr. 216.** Für feste `C > 0`, `0 < c < 1` gibt es `α, β > 0` und `q₀`: Jedes geradeneinfache Array (`M = 1`) mit `q ≥ q₀` und `d ≤ Cq^{q−2}` trägt mindestens `βJd` Überschuss auf Teilpermutationsflächen mit `αq ≤ m ≤ q − c√q`. Die Konstanten sind nicht explizit (Widerspruchsargument über Satz I).

**Folgerung (direkt aus I, ohne Fenster).** Auf jeder Folge geradeneinfacher Arrays, bei der Flächen mit `L < m < q − c√q` (`L = o(q)`, `c < 1` fest) zusammen `o(Jd)` Überschuss tragen, gilt `η_ε → 0` und `d = ω(q^{q−2})`. Das ist Lemma Z auf dieser Klasse. Für `M = O(1)` gilt dasselbe mit `min(a,b) ≥ q − c√(q/M)`.

Ob eine zweite Gegenlese durch ChatGPT nötig ist, entscheidet die Abnahme. Für das Fenster bleibt nach 216 offen: lineare Teilpermutationen mit `αq ≤ m ≤ q − c√q` (Lieferung §6, Zeile 2).

Reproduktion: `python3 -I scripts/fernziel/ueber_a_gegenlese/check_ueber_a_opus.py` (Exit 0, `ALL CHECKS PASSED`, etwa 25 s). SHA-256 der Ausgabe `5bc717ff…0abbf90` (`raw.txt`). Negativkontrolle `NEG=1 …` (Exit 1, `neg.txt`, `1aadc289…f019b`). Alle SHA-256 stehen in `SHA256SUMS` im Skriptordner.
