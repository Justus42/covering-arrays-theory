> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 17:10
> - Batch: Auftrag claude:msgbatch_01SfFgnvjQznvFeMiJ7YcGKK, abgegeben 10.12.2026, 16:57, fertig 10.12.2026, 17:06
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 82.438 · Ausgabe 84.323 (davon Denken 71.316)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,02 US-$ (Eingabe 82.438 × 4 $/M, Ausgabe inkl. Denken 84.323 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# F4 als Theoriefrage: Belegung exakt formuliert; kein `ω(q^{q−2})`, aber die Klasse ist für `q = 5, 7` leer, und die genaue Stelle ist `n₀`

**Ergebnis.**
- **Ziel nicht erreicht.** Unter (R) habe ich weder `d = ω(q^{q−2})` noch einen Bau mit `d = O(q^{q−2})`.
- **Beweis (Teilfrage 1):** Die Belegung ist in der Sprache von §2.1 vollständig beschrieben (Lemma Bel). Alle Bedingungen sind 3-Würfel-lokal; global ist nur die Zahl `q` der Würfel durch jede Fläche.
- **Beweis (neu, Lemma W):** In jedem Kreuzwürfel gilt `2m_Q ≤ q − 1 + ω_Q` mit `ω_Q ≤ 2`. Summiert: `(2q−3)·Σ_F m_F ≤ q(q−1)·H`, gewichtet `m̃ ≤ q(q−1)/(2q−3)`.
- **Beweis (Folgen):** Die Klasse unter (R) ist für `q = 5` und `q = 7` leer. Für `q = 3` ist sie nur mit `m = 2` und einer starren Belegung der Zentrumsgeraden möglich. Die Bilanzkonstante bleibt `4 − o(1)`.
- **Beweis (Lemma N):** Unter (R) ist `d = Θ(q^{q−2}) + Θ(n₀/q³)`. Lemma Z in (R) ist also gleichwertig zu `n₀ = ω(q^{q+1})`.
- **Beweis (Relation Δ):** Die Delsarte-Ungleichung für Charaktere vollen Gewichts gibt eine zweite globale Relation zwischen `d` und den Würfelmomenten. Sie hat dieselbe Ordnung `q^{q−2}` und entscheidet nicht.
- **Genaue Stelle:** §2.4. Es fehlt ein Mechanismus, der Typ-0-Punkte erzwingt. Lokales Zählen ist nur im 3-Würfel eng und mit Lemma W ausgeschöpft.
- **Berichtigung an ROBUST §4 und §5:** `q = 5` und `q = 7` sind keine Fälle von (R), sondern leer. `q = 3` (`m = 2`) ist ein Fall von (R). Der F4-Vorschlag „`q = 5`“ entfällt.

Alles ist Handrechnung in einem Durchgang, kein Code, nicht gegengelesen.

**Lesebasis.** Nur die mitgeschickten Dateien:
- ROBUST (ganz);
- Gegenlese ROBUST (§1–§4, §6);
- F3_KERN (Modell, Ergebnis, Zeugen);
- LEMMA_Z (§0, dazu §2.2 für das Dreibein);
- THEOREMS §4 und Übergabe 11.12.

K2_INSELN (Satz I), SPEKTRAL und VIERWÜRFEL lagen nicht bei. Ich benutze daraus nichts.

## 0. Bezeichnungen

Wie in ROBUST §0, alles unter (R). Zusätzlich:
- `H` ist die Zahl aller schweren Flächen, `H′` die Zahl je Orientierung.
- Ein **Kreuzwürfel** ist ein 3-Würfel `Q` mit `ε_Q > 0`. Nach D^rob.1 hat er genau drei schwere Flächen `X₀, Y₀, Z₀`, eine je Orientierung, alle mit `m_Q` Punkten, und `|S∩Q| = q + m_Q − 1`.
- Sein **Zentrum** ist `u_Q = X₀∩Y₀∩Z₀`. Seine drei **Zentrumsgeraden** sind die paarweisen Schnitte der schweren Flächen.
- `o_Q ∈ {0,…,3}` ist die Zahl belegter Zentrumsgeraden, `τ_Q = [u_Q ∈ S]`, `ω_Q = o_Q − τ_Q`.
- `m̄ = Σ_F m_F / H` und `m̃ = Σ m_F(m_F−1)/Σ(m_F−1)`, Summen über schwere Flächen.

**Vorbemerkung. Status: Beweis.**
- `H′` hängt nicht von der Orientierung ab. Nach G.4 ist die Zahl der schweren `{i,b}`-Flächen für festes `i` von `b` unabhängig, und die Paare sind über gemeinsame Indizes verbunden.
- Die Zuordnung (Kreuzwürfel, Zentrumsgerade) ↦ Gerade ist eine Bijektion auf die Geraden mit `D = 2`. Die zwei schweren Flächen durch eine solche Gerade spannen genau einen Würfel auf. Umgekehrt hat jede Zentrumsgerade `D ≥ 2`.
- Aus `Σ_ℓ D = 2qH` folgt: Es gibt `qH` Geraden mit `D = 2` und `qH/3` Kreuzwürfel.

## 1. Teilfrage 1: die Belegung, exakt

Fixiere `i`. Sei `Λ = [q]^{q+1}`, `π_i` die Projektion und `O = π_i(S)`. Die Projektion ist auf `S` injektiv (Geradeneinfachheit), also `|O| = N`. Sei `h: O → [q]` die `i`-Koordinate; `S` ist der Graph von `h`. `𝓛`, `T` wie in ROBUST §2.1.

**Lemma Bel. Status: Beweis.** Unter (R) gilt:

1. **Kern aus Belegung.** Jede achsenparallele Gerade von `Λ` trifft `O` in genau einem Punkt oder in `m ≥ 2` Punkten. Die Geraden mit `m ≥ 2` sind genau die aus `𝓛`. Der Kern ist durch `O` bestimmt, und `Σ_{g∈𝓛_b}(m_g − 1) = d` für jedes `b`.
2. **Belegte Punkte.** Jedes `x ∈ O` liegt auf 0 oder 2 Kerngeraden. Die Punkte von `O∖T` haben in `O` keinen Nachbarn im Hamming-Abstand 1. Es ist `|O∩T| = (q+1)H′m̄/2`.
3. **Ebenen.** Jede Koordinatenebene `P ⊂ Λ` der Richtungen `{b,c}` ist von einer der zwei Arten:
   - *lateinisch:* `O∩P` ist eine Permutationsmatrix und `h` darauf bijektiv;
   - *Kreuz:* `P` enthält genau eine Kerngerade `g ∥ b` und eine `g′ ∥ c`, beide mit `m` Punkten. Alle anderen Geraden von `P` tragen einen Punkt, `|O∩P| = q + m − 1`. `h` hat auf `O∩P` genau eine Faser `v_P` der Größe `m`, in Teilpermutationslage; alle anderen Werte kommen genau einmal vor.

   Die Kreuzebenen entsprechen bijektiv den Punkten von `T` über `P ↦ x_P = g∩g′`.
4. **Teilpermutation.** `h` ist auf `g∩O` injektiv, für jede Kerngerade `g`.
5. **Zellbedingung der Flächen durch `i`.** Für jeden Doppelpunkt `x₀ = g∩g′` ist `|h(g∩O) ∩ h(g′∩O)| ≤ 1`. Ist `x₀ ∈ O`, so ist der gemeinsame Wert `h(x₀)`. Ist `x₀ ∉ O`, so kann ein gemeinsamer Wert nur `v_P` sein. Diese Bedingung ist gleichwertig zu (iii) für alle schweren Flächen mit Richtung `i`.
6. **Zentrumsgeraden in der `i`-Sicht.** Im Kreuzwürfel `Q = P × L_i` sind die drei Belegungen `[x_P ∈ O]`, `[v_P ∈ h(g∩O)]` und `[v_P ∈ h(g′∩O)]`. Es ist `τ_Q = [x_P ∈ O und h(x_P) = v_P]`.
7. **Über verschiedene `i`.** Die schwere Faser `v_P` einer Kreuzebene von `Λ^{(i)}` ist eine Kerngerade von `Λ^{(b)}` und von `Λ^{(c)}`. Die Sichten gehen durch Tausch von `h` mit einer Koordinate ineinander über. Die Bedingungen 5 für alle `i` zusammen sind genau (iii).

**Beweis.**
1. Eine `b`-Gerade von `Λ` ist eine `{i,b}`-Fläche; (i), (ii) und W0.1.
2. D^rob.2 für die belegte `i`-Gerade. Die Anzahl: Jede Kerngerade trägt `m_g` Punkte, jeder Punkt von `O∩T` liegt auf zwei Kerngeraden.
3. `P × L_i` ist ein 3-Würfel; D^rob.1. Die Fasern von `h` auf `P` sind die `{b,c}`-Flächen des Würfels.
4. (ii).
5. Eine Zelle von `F = g × L_i` ist ein Paar (`x ∈ g∩O`, `α ∈ h(g∩O)∖{h(x)}`). Ihre `c`-Gerade ist belegt genau dann, wenn auf der `c`-Geraden durch `x` in `Λ` ein Punkt von `O` mit `h = α` liegt.
   - Ist diese Gerade keine Kerngerade, so trägt sie nur `x`, und `h(x) ≠ α`.
   - Ist sie die Kerngerade `g′`, so ist sie belegt genau für `α ∈ h(g′∩O)`.

   Also ist (iii) für `F` gleichwertig zu `h(g∩O) ∩ h(g′∩O) = {h(x)}` an belegten Doppelpunkten. Für `x₀ ∉ O`: Ein gemeinsamer Wert `α` gibt zwei verschiedene Punkte in der Schicht `i = α` von `Q`, also ist die Schicht schwer und `α = v_P`.
6. Die Zentrumsgeraden sind `F_b∩F_c` (die `i`-Gerade `x_P`) und die Schnitte der `{b,c}`-Fläche in Höhe `v_P` mit `F_b` und `F_c`.
7. Umbenennung; jede schwere Fläche enthält zwei Richtungen. ∎

**Lokal und global. Status: Beweis.**
- Jede Bedingung der Klasse ist eine Bedingung an einzelne 3-Würfel: (i) und (ii) an Flächen, (iii) an Paare (Zelle, dritte Richtung). Unter (R) ist für jede Zelle nur eine dritte Richtung gefährlich (Punkt 5).
- Global sind nur zwei Dinge: Durch jede Fläche gehen genau `q` Würfel (`n = q+2`), und daraus folgen D^rob, G.3, G.4 und die Bilanz.
- Die Klasse unter (R) ist damit beschrieben durch: Jeder 3-Würfel ist lateinisch oder ein Kreuzwürfel mit Zellregel. Die Zellregel im Würfel steht in §2.2, Schritt 2.

## 2. Teilfrage 2: was die Belegung kostet

### 2.1 Der Preis ist `n₀`

**Lemma N. Status: Beweis.** Unter (R) gilt

`4((q−1)B + n₀)/(q³+q+6) ≤ d < 6((q−1)B + n₀)/(q³ − q² + 2q + 10)`,

und `(q−1)H′/3 < d ≤ (q−1)H′/2`.

**Beweis.** Lemma B: `d(Jm̃ − q² − q + 1) = (q−1)B + n₀`. Unter (R) ist `(q+2)/3 < m_F ≤ (q+1)/2`, also auch für `m̃`. Einsetzen:
- `J(q+1)/2 − q² − q + 1 = (q³+q+6)/4`;
- `J(q+2)/3 − q² − q + 1 = (q³−q²+2q+10)/6`.

Die zweite Zeile: `d` ist die Summe von `H′` Gewichten in `((q−1)/3, (q−1)/2]`. ∎

**Folge. Status: Beweis.** Unter (R) sind gleichwertig:
- `d = ω(q^{q−2})`;
- `n₀ = ω(q^{q+1})`;
- `H′ = ω(q^{q−3})`.

`n₀` ist die Zahl der Punkte von `[q]^{q+2}` im Hamming-Abstand `≥ 2` von `S`.

**Lesart.**
- Die Geradenstruktur allein kostet nichts über die Bilanz hinaus. Die Bilanz erzwingt schon `H′ ≥ (8 − o(1))q^{q−3}`.
- Die F3-Minima (`6`, `24`) liegen weit darunter und sind für (Q) nur als Bausteine relevant.
- Bei `q = 3` fallen beide zusammen: Bilanz `d ≥ 6`, `m = 2`, also `H′ = d ≥ 6`, und F3 gibt `H′_min = 6`.

### 2.2 Lemma W: der Würfelrest

**Lemma W. Status: Beweis.** Unter (R) gilt für jeden Kreuzwürfel `Q`:

`2m_Q ≤ q − 1 + ω_Q` und `ω_Q ≤ 2`.

Summiert:

`(2q−3)·Σ_F m_F + 3Σ_Q τ_Q ≤ q(q−1)·H` und `(2q−3)·Σ_F m_F(m_F−1) ≤ q(q−1)·Σ_F(m_F−1)`.

Also `m̄ ≤ q(q−1)/(2q−3)` und `m̃ ≤ q(q−1)/(2q−3) = (q+1)/2 − (q−3)/(2(2q−3))`.

**Beweis.**
1. *Zählung im Würfel.* Die drei schweren Flächen tragen je `m_Q` Punkte. Zwei schneiden sich in einer Zentrumsgeraden mit höchstens einem Punkt, alle drei in `u_Q`. Einschluss-Ausschluss: `|S∩(X₀∪Y₀∪Z₀)| = 3m_Q − o_Q + τ_Q`. Das ist höchstens `|S∩Q| = q + m_Q − 1`.
2. *Zellregel.* Sei `τ_Q = 0` und `o_Q = 3`, mit `p_x, p_y, p_z` auf den drei Zentrumsgeraden. Dann liegen `p_x` und `p_y` in `Z₀`, und `u_Q` ist eine leere Gitterzelle von `Z₀` (Zeile von `p_y`, Spalte von `p_x`). Ihre dritte Gerade trägt `p_z`. Das ist Typ 3, gegen (iii). Also ist `o_Q ≤ 2` bei `τ_Q = 0`. Bei `τ_Q = 1` ist `o_Q = 3` und `ω_Q = 2`.
3. *Summe der `o_Q`.* Nach der Vorbemerkung ist `Σ_Q o_Q` die Zahl belegter Geraden mit `D = 2`. Das ist `Σ_p #{aktive Richtungen an p} = Σ_p k(p) = Σ_F m_F`, denn `G_p` ist auf den aktiven Richtungen 2-regulär.
4. *Summe der `m_Q`.* Jede schwere Fläche liegt in `q` Kreuzwürfeln, jeder Kreuzwürfel hat drei schwere Flächen gleicher Größe: `Σ_Q m_Q = (q/3)Σ_F m_F`. Die Zahl der Kreuzwürfel ist `qH/3`.
5. Summiere `2m_Q − q + 1 ≤ o_Q − τ_Q`: `(2q/3)Σm_F − (q−1)qH/3 ≤ Σm_F − Στ_Q`.
6. *Gewichtet.* Multipliziere mit `m_Q − 1` und lasse `τ` weg. Rechts steht `Σ_Q (m_Q−1)o_Q = Σ_p w(p) = Σ_F m_F(m_F−1)`: Jede aktive Richtung an `p` trägt das Gewicht ihrer zwei gleich großen Flächen einmal bei. Links steht `(q/3)Σ_F(m_F−1)(2m_F−q+1)`. ∎

**Korollar W1 (leere Fälle). Status: Beweis.**
- `q = 5`: (R) erzwingt `m_F = 3` für alle schweren Flächen. Dann wäre `(2q−3)m̄ = 21 > 20 = q(q−1)`. Die Klasse `𝔓^rob(ε)` ist für `ε > 2/5` leer.
- `q = 7`: (R) erzwingt `m_F = 4`. Dann `44 > 42`. Die Klasse ist für `ε > 3/7` leer.
- `q = 4`: (R) ist unerfüllbar (`m ≥ 3` gegen `m ≤ 5/2`). Der F3-Zeuge `q = 4` trägt keine Belegung im Bereich (R).
- Allgemein für ungerades `q > 3`: Nicht alle schweren Flächen haben `(q+1)/2` Punkte.

Die kleinsten nicht ausgeschlossenen Fälle von (R) sind `q = 3` (`m = 2`), `q = 6` (`m = 3`), `q = 8` (`m = 4`), `q = 9` (`m ∈ {4,5}`, `m̄ ≤ 24/5`).

**Korollar W2 (`q = 3` ist starr). Status: Beweis.** Ein Mitglied der Klasse bei `q = 3` hat `m = 2`, und in Lemma W gilt Gleichheit (`3·2 = 6`). Also:
- `τ_Q = 0` in jedem Kreuzwürfel: Kein Zentrum liegt in `S`.
- `o_Q = 2` in jedem Kreuzwürfel.
- Jeder Kreuzwürfel hat genau 4 Punkte, alle in den drei schweren Flächen.

Bei `N = 33` kommt aus der Bilanz dazu:
- `d = H′ = 6`, also `H = 60` und 60 Kreuzwürfel;
- `n₀ = 0`, `n₂ = 120`, `n₁ = 90`.

Für jedes `i` ist der Kern dann eine Familie mit `H′ = 6`, also ein Minimalzeuge im Sinn von F3.

**Korollar W3 (Bilanz). Status: Beweis.** Unter (R) gilt

`d ≥ 2(q−1)(2q−3)·q^q / (q⁴ − 2q³ + q² + 8q − 6)`.

Das verbessert nur den Term zweiter Ordnung: `(4 − 2/q − O(1/q²))q^{q−2}` statt `(4 − 4/q − …)q^{q−2}`. Die Leitkonstante bleibt 4.

**Lesart.** Lemma W koppelt die drei Sichten `i, b, c` eines Kreuzwürfels. Die Belegung der Zentrumsgeraden ist im Mittel `3m̄/q`, also etwa `3/2`; ein Würfel mit `m` nahe `q/2` braucht aber `ω = 2`. Enger wird es lokal nicht.

### 2.3 Eine zweite globale Relation

**Lemma Δ. Status: Beweis.** Für jede lochfreie Menge `S ⊂ [q]^{q+2}` mit Geradeneinfachheit sei `M_r = Σ_f ε_f²` über alle `r`-Würfel `f`, mit `ε_f = |S∩f| − q^{r−2}`. Dann

`Σ_{r=2}^{q+2} (−1)^r q^{q+2−r} M_r ≥ (q−1)q^{2q} − 2q^q·d`.

**Beweis.**
1. Die Matrix `K = ⊗_c (qI − J)` ist positiv semidefinit, denn jeder Faktor hat die Eigenwerte `q` und `0`. Ihr Eintrag ist `K(x,y) = Π_c (q[x_c = y_c] − 1)`. Also `Σ_{x,y∈S} K(x,y) ≥ 0`.
2. Ausmultiplizieren nach der Menge `A` der Koordinaten mit Faktor `q[x_c=y_c]`: `Σ_{r=0}^{n} (−1)^r q^{n−r} Σ_{f, dim f = r} |S∩f|² ≥ 0`.
3. `r = 0` gibt `Nq^n`. `r = 1` gibt `−nNq^{n−1}`, weil jede Gerade höchstens einen Punkt trägt.
4. Für `r ≥ 2` ist `Σ_f |S∩f|² = binom(n,r)(q^{n+r−4} + 2q^{r−2}d) + M_r`, weil `Σ_f ε_f = d` je Orientierung.
5. Mit `Σ_{r≥2}(−1)^r binom(n,r) = n − 1` und `n = q+2` bleibt `−(q−1)q^{2q} + 2q^q d + Σ_{r≥2}(−1)^r q^{n−r}M_r ≥ 0`. ∎

**Unter (R). Status: Beweis.** `M₂ = Σ_F(m_F−1)²` und `M₃ = (q/3)M₂` (drei gleich große Flächen je Kreuzwürfel, `q` Würfel je Fläche). Also

`(2/3)q^q·M₂ + Σ_{r=4}^{q+2}(−1)^r q^{q+2−r}M_r ≥ (q−1)q^{2q} − 2q^q d`.

**Einordnung.**
- Für `d = 0` ist die linke Seite null; das ist die Bush-Schranke.
- Für `d = Cq^{q−2}` haben `q^q M₂` und die rechte Seite dieselbe Ordnung `q^{2q+1}`. Die Relation schließt `d = O(q^{q−2})` nicht aus.
- Sie enthält, anders als die Bilanz, die Häufung der schweren Flächen in `r`-Würfeln für `r ≥ 4`. Über `M₄` weiß ich nur `a_W ≥ 2` aus D^rob.6. Das reicht nicht, weil die Reihe alterniert.
- Ob Lemma Δ mit der Fourier-Bilanz aus SPEKTRAL zusammenfällt, kann ich nicht prüfen; die Datei lag nicht bei.

### 2.4 Die genaue Stelle

**Status: offen.**

1. **Was zu zeigen wäre.** `n₀ = ω(q^{q+1})`, also Typ-0-Punkte in einer Anzahl weit über der Zahl `≈ qB` der erzwungenen Zellen (Lemma N). Keine meiner Zählungen erzeugt Typ-0-Punkte. C1^w, C2^w, Lemma W und die Bilanz sind mit `n₀ = 0` verträglich.
2. **Das Profil, das zu widerlegen wäre.** Bei `d ≈ 4q^{q−2}` wäre `m ≈ q/2` und `n₀ = o(q^{q+1})`. Fast jeder Punkt des Raums hätte Typ 1. Nach C2^w hätte jede schwere Fläche nur `O(q)` Positionen vom Typ `≤ 1`; fast jede Position wäre Zelle einer schweren Fläche. Ich finde darin keinen Widerspruch.
3. **Warum lokales Zählen endet.** Im 3-Würfel stehen `3m` Flächenpunkte gegen `q + m − 1` Plätze; das ist Lemma W. Im 4-Würfel mit `a = 2` stehen etwa `12m` gegen `q²`. Eng wird es erst wieder im ganzen Raum, und das ist die Bilanz.
4. **Kopplung über die Kreisstruktur.** Versucht, ohne Gewinn. Über die Zentrumspermutation einer Fläche gilt `Σ_c ω(F,c) = 2m_F + e(F)`, wobei `e(F)` die Würfel mit belegter dritter Zentrumsgerade und `τ = 0` zählt. Daraus folgt nur `(2q−2)m_F ≤ q² − t₁(F)` mit `t₁(F) = #{c : τ_c = 1}` (**Beweis**). Das erlaubt `m_F = (q+1)/2` bei `t₁ ≤ 1`. Erst die Summe über alle Flächen gibt Lemma W.
5. **Satz-I-Technik.** Die Datei lag nicht bei. Nach der Beschreibung in LEMMA_Z koppelt (★) Flächen über gemeinsame Punkte. Hier sind die Schnittgeraden überwiegend leer (im Mittel `o_Q ≈ 3/2` von 3). Ich sehe keine Übertragung.
6. **Richtung.** Alle periodischen Vergleichsfälle (K4, Satz Aff) liegen bei `ω(q^{q−2})`. Ich halte Lemma Z in (R) für wahr (**Vermutung**). Einen Bau habe ich nicht versucht, über `q = 3` hinaus sehe ich keinen Ansatz.

## 3. Teilfrage 3: endliche Fassungen

Kurz gehalten. Nach Korollar W1 trägt von den F3-Zeugen nur `q = 3` eine Belegung in (R).

**F4-A: `q = 3` vollständig (klein, exakt).**
- *Modell.* Variablen `s_x` für `x ∈ [3]⁵` (243). Klauseln:
  - jede Gerade höchstens ein Punkt;
  - jede 2-Fläche mindestens ein Punkt;
  - Zellregel: Für je zwei Punkte `p, p′` einer Fläche, jede ihrer zwei Zellen `x` und jede dritte Richtung `c` ist die `c`-Gerade durch `x` leer.
- `m ≤ 2`, Typ `≤ 2` und D^rob werden nicht kodiert. Der Prüfer kontrolliert sie am Zeugen.
- *Fragen.* (a) Ist die Klasse bei `N = 33` nichtleer? (b) Liegt das `CA(33; 3, 5, 3)` aus ca-tools nach Entfernen doppelter Zeilen in der Klasse? (c) Falls ja: Welche Kerne treten auf, und gibt es Mitglieder mit `n₀ > 0` für `N = 34, 35`?
- *Gate (prüft das Modell):*
  - `N ≤ 32` muss UNSAT sein (Lemma B: `d ≥ 6`).
  - Jeder Zeuge mit `N = 33` muss Korollar W2 erfüllen: `H′ = 6` je Orientierung, 60 Kreuzwürfel, alle mit `τ = 0` und `o = 2`, `n₀ = 0`, `n₁ = 90`, `n₂ = 120`. Für jedes `i` erfüllt der Kern Q1 und Q2.
  - Positivkontrolle lokal: Der Würfel `{(0,0,1), (0,1,0), (1,0,2), (2,2,0)}` in `[3]³` muss die Würfelbedingungen bestehen.
  - Negativkontrolle: Eine Fläche mit drei Punkten muss über die Zellregel oder `m ≤ 2` scheitern.
- *Wert.* Ein Ja zeigt, dass Kern und Belegung bei `q = 3` ohne Aufpreis verträglich sind. Ein Nein bei `N = 33` zeigt den ersten Aufpreis der Belegung.

**F4-B: lokale Hürde bei `q = 6` (mittel).**
- *Modell `L_r(6)`, `r = 4`, dann `5`.* `S′ ⊂ [6]^r`, Variablen `6^r` (1.296 bzw. 7.776). Bedingungen:
  - jede Gerade höchstens ein Punkt;
  - jede 2-Fläche hat 1 oder 3 Punkte;
  - jeder 3-Teilwürfel hat 6 oder 8 Punkte (lateinisch oder Kreuz);
  - Zellregel wie in F4-A;
  - mindestens eine schwere Fläche, per Symmetrie fixiert.
- Jedes Mitglied der Klasse bei `q = 6` erfüllt diese Bedingungen in jedem Teilwürfel mit schwerer Fläche. UNSAT bei `r = 4` oder `5` hieße: Die Klasse ist bei `q = 6` leer.
- *Gate:*
  - Bei `r = 3` muss das Dreibein `q = 6`, `m = 3` (LEMMA_Z §2.2) bestehen. Es hat `ω = 1`, genau die Grenze von Lemma W.
  - Jede Lösung mit `r = 3` muss `2m ≤ q − 1 + ω` erfüllen.
  - Bei `r = 4` muss jeder Zeuge `a ≥ 2` schwere Flächen je Orientierung haben (D^rob.6).
- *Erwartung.* Nach §2.4.3 erwarte ich SAT (**Vermutung**). Dann wäre belegt, dass es auch unter (R) keine lokale Hürde in `[q]⁴` gibt.

Ein Modell „F3-Zeuge plus Belegung für ein `i`“ bei `q = 6` schlage ich nicht vor. Es bräuchte erst einen Kern in `[6]⁷` und ist als Ein-Richtungs-Fassung nur eine Relaxation.

## 4. Kontrollen

**Status: Beweis (Handrechnung).**
- **Lemma W am Dreibein** (`m ≤ q/2`): Nur `F′` und `F″` teilen einen Punkt, also `o = 1`, `τ = 0`. Die Zählung gibt `3m − 1 ≤ q + m − 1`, also `m ≤ q/2`.
- **Lemma W bei `q = 3`:** Der Würfel aus F4-A hat die schweren Flächen `x = 0`, `y = 0`, `z = 0` mit je 2 Punkten. `(0,0,1)` und `(0,1,0)` liegen auf Zentrumsgeraden, die `x`-Achse ist leer. `o = 2`, `τ = 0`, `3·2 − 2 = 4 = q + m − 1`.
- **Korollar W3 bei `q = 3`:** `2·2·3·27/54 = 6`, gleich der alten Schranke `216/36 = 6`.
- **Lemma Δ an `CA(5; 2, 4, 2)`** = `{0000, 0111, 1011, 1101, 1110}` (`q = 2`, `d = 1`):
  - direkt: `Σ(−1)^{dist} = 5 + 2(−4 + 6) = 9`;
  - Formel: `−16 + 8 + (4·6 − 2·4 + 1) = 9`, mit `M₂ = 6`, `M₃ = 4`, `M₄ = 1`.
- **Lemma Δ am vorhergesagten `q = 3`-Profil:** `M₂ = M₃ = 60`, `M₅ = 36`. Die Relation verlangt `M₄ ≥ 30`. Cauchy–Schwarz gibt ohnehin `M₄ ≥ 900/15 = 60`. Kein Widerspruch.
- **Lemma N bei `q = 3`:** Untere Schranke `4(54 + n₀)/36`, also 6 bei `n₀ = 0`.

## 5. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, Belegung | Lemma Bel: `O = π_i(S)`, Ebenen lateinisch oder Kreuz, Zellbedingung als Schnitt der `h`-Wertmengen `≤ 1` | Beweis | – |
| 1, lokal/global | alle Bedingungen 3-Würfel-lokal; global nur `n = q+2` | Beweis | – |
| 2, Preis | `d = Θ(q^{q−2}) + Θ(n₀/q³)`; Lemma Z in (R) ⟺ `n₀ = ω(q^{q+1})` | Beweis | Untergrenze für `n₀` |
| 2, Lemma W | `2m_Q ≤ q − 1 + ω_Q`, `ω_Q ≤ 2`; `m̄, m̃ ≤ q(q−1)/(2q−3)` | Beweis | Gegenlese |
| 2, leere Fälle | Klasse unter (R) leer für `q = 5, 7`; (R) unerfüllbar für `q = 4` | Beweis | `q = 6, 8, 9` |
| 2, `q = 3` | `m = 2`, `τ ≡ 0`, `o ≡ 2`; bei `N = 33`: `H′ = 6`, `n₀ = 0` | Beweis (bedingt: falls nichtleer) | Existenz (F4-A) |
| 2, Bilanz | `d ≥ 2(q−1)(2q−3)q^q/(q⁴−2q³+q²+8q−6)`; Leitkonstante bleibt 4 | Beweis | – |
| 2, Relation Δ | `Σ(−1)^r q^{q+2−r}M_r ≥ (q−1)q^{2q} − 2q^q d`; unter (R) `M₃ = (q/3)M₂` | Beweis | Kontrolle von `M_r`, `r ≥ 4`; Abgleich mit SPEKTRAL |
| 2, `d = ω(q^{q−2})` in (R) | weder bewiesen noch widerlegt | offen | §2.4 |
| 2, Bau mit `d = O(q^{q−2})` | nicht versucht über `q = 3` hinaus | offen | – |
| 3 | F4-A (`q = 3`, 243 Variablen), F4-B (`L_4(6)`, `L_5(6)`), je mit Gate | Vorschlag, nicht gerechnet | Rechnung |

**Für die Gegenlese.** Tragend sind fünf Stellen:
1. Lemma W, Schritt 1: Einschluss-Ausschluss für drei Ebenen durch einen Punkt, mit höchstens einem Punkt je Schnittgerade.
2. Lemma W, Schritt 2: `u_Q` ist Gitterzelle von `Z₀`, sobald zwei Zentrumsgeraden in `Z₀` belegt sind und `u_Q ∉ S`.
3. Lemma W, Schritte 3 und 6: `Σ_Q o_Q = Σ_F m_F` und `Σ_Q (m_Q−1)o_Q = Σ_F m_F(m_F−1)`, über die Bijektion Zentrumsgeraden ↔ Geraden mit `D = 2`.
4. Korollar W1: (R) lässt bei `q = 5` nur `m = 3` und bei `q = 7` nur `m = 4` zu; dann `21 > 20` und `44 > 42`.
5. Lemma Δ, Schritte 3–5: der Term `r = 1` (braucht Geradeneinfachheit) und die Summe `Σ_{r≥2}(−1)^r binom(n,r) = n − 1`.

Ein Codecheck von Lemma W am Dreibein und am `q = 3`-Würfel sowie von Lemma Δ an zwei kleinen Arrays genügt als Rechenkontrolle.
