> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 14:43
> - Batch: Auftrag claude:msgbatch_01XAiCfERhiUZkkvQdy2zB1p, abgegeben 10.12.2026, 14:23, fertig 10.12.2026, 14:38
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 143.779 · Ausgabe 117.697 (davon Denken 105.573)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,93 US-$ (Eingabe 143.779 × 4 $/M, Ausgabe inkl. Denken 117.697 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# 𝔓_k global: kein Ausschluss für alle großen q; ausgeschlossen für Primzahlen q ≥ 2k², dazu neue notwendige Bedingungen und ein Struktursatz für k = 3

**Ergebnis.**
- **Ziel nicht erreicht.** Für festes `k ≥ 3` und alle großen `q` habe ich weder einen Widerspruch noch eine Schranke `k(m−1) ≥ f(q)` mit `f(q)/q → ∞`.
- **Beweis (Teilbarkeit):** Die Zahl schwerer Flächen je Orientierung ist `k·q^q/D₀` mit `D₀ = Jm − k(m−1)`. Für Primzahlen `q ≥ 2k²` ist das nie ganz, also gibt es dort kein `𝔓_k`. Das hängt an der exakten Einheitlichkeit und ist nicht robust.
- **Beweis (Kapazitätslemma):** Das Gradlemma gilt auch für leere Geraden: durch jede Gerade gehen höchstens `K = ⌊(q−1)/(m−1)⌋ ≤ k−1` schwere Flächen. Die Flächenfassung gibt `m ≤ (q+1)/2` ohne Zusatzannahme. Das schließt die Lücke aus §4.2 der Gegenlese LEMMA-Z.
- **Beweis (Zentrumslemma):** Ein `r`-Würfel mit genau einer schweren Fläche je Orientierung erzwingt `r ≤ K+1 ≤ k`. Schwere Flächen gleicher Orientierung müssen sich deshalb häufen.
- **Beweis (Struktursatz `k = 3`):** In `𝔓₃` hat jeder 3-Würfel höchstens eine schwere Fläche je Orientierung, jeder Punkt trägt ein Dreieck, jede schwere Fläche hat eine volle „Zentrumspermutation“, und `m ≤ (q−1)/2`. Mit der Bilanz und der Teilbarkeit ist `𝔓₃` für `q ≤ 25` unmöglich.
- **Genaue Stelle:** §1.6. Teilfrage 2 habe ich nur als Bruchstelle behandelt (§2), für Teilfrage 3 gebe ich zwei endliche Fragen an (§3).

Alles ist Handrechnung in einem Durchgang, kein Code, nicht gegengelesen.

**Lesebasis.** Übergabe 11.12., THEOREMS §4, LEMMA_Z (§0, §2.2, §3.3), K2_INSELN, FAST_VOLL, Gegenlese LEMMA-Z §3–§4, beide Abnahmen, VIERWÜRFEL §2.1, §2.5, §3. Die Anhänge von VIERWÜRFEL habe ich nicht geprüft.

## 0. Bezeichnungen

Wie in den Lieferungen. `𝔓_k`: keine Gerade trägt zwei Punkte; jede Nichtsingleton-Fläche („schwer“) hat genau `m` Punkte in Permutationslage; jeder Punkt liegt in genau `k` schweren Flächen; jede Zelle hat Typ 2. Zusätzlich:

- Unter diesen Annahmen hat jeder leere Punkt Typ `≤ 2` (VIERWÜRFEL, Vorprüfung). Das benutze ich durchgehend.
- `N = B + d`, `H₁ = d/(m−1)` ist die Zahl schwerer Flächen je Orientierung.
- Für einen Unterwürfel `U` ist `h_U` die Zahl schwerer Flächen je Orientierung in `U`. Sie ist für alle Orientierungen in `U` gleich (W0.1). `h_Q` steht für 3-Würfel, `h_W` für 4-Würfel.
- Für eine Gerade `ℓ` der Richtung `a` ist `D(ℓ)` die Menge der `b ≠ a` mit schwerem `ℓ + L_b`.
- Für einen beliebigen Punkt `u ∈ [q]^n` (nicht nötig in `S`) ist `G_u` der Graph auf den Richtungen mit Kanten `{a,b}`, falls `u + L_a + L_b` schwer ist. Es gilt `deg_a(G_u) = |D(u + L_a)|`.
- `K = ⌊(q−1)/(m−1)⌋`.
- Aus der Bilanz: `k(m−1) = q − 1 + (q²d + n₀)/N > q − 1`, also `(q−1)/(m−1) < k` und `K ≤ k − 1`.

## 1. Teilfrage 1

### 1.1 Teilbarkeit

**Satz P. Status: Beweis.** In `𝔓_k` gilt `H₁·D₀ = k·q^q` mit `D₀ = Jm − k(m−1)`. Ist `q` prim und `q ≥ 2k²`, so gibt es kein `𝔓_k`.

**Beweis.**
1. `k(m−1)(B+d) = Jmd` gibt `d·D₀ = k(m−1)B`, also `H₁·D₀ = kB`. `H₁` ist ganz, also `D₀ | k·q^q`.
2. Sei `q` prim. Dann ist `D₀ = q^e·r` mit `r | k`.
3. Obere Schranke: `D₀ < Jm ≤ Jq = q(q+1)(q+2)/2 < q³` für `q ≥ 4`. Also `e ≤ 2` und `D₀ ≤ kq²`.
4. Untere Schranke: `D₀ = m(J−k) + k > (q−1)(J−k)/k`, wegen `m − 1 > (q−1)/k`.
5. Für `q ≥ 2k²` ist `(q−1)(J−k) > k²q²`: Die linke Seite ist `q³/2 + q² − q/2 − 1 − kq + k`, und `q³/2 ≥ k²q²`, `q² > kq + q/2 + 1`. Widerspruch zu 3. ∎

**Einordnung.**
- Das ist eine globale Zählung, aber eine billige. Sie nutzt nur, dass `m` und `k` exakt konstant sind.
- Für zusammengesetzte `q` bleibt die Bedingung „`D₀` ist ein Teiler von `k` mal ein Produkt von Primteilern von `q`“. Ob sie mit dem Fenster für `m` unendlich oft erfüllbar ist, habe ich nicht entschieden.
- Zwei Flächengrößen `m`, `m+1` heben den Satz auf. Für Lemma Z trägt er nichts.

### 1.2 Kapazitätslemma

**Lemma C. Status: Beweis.** In `𝔓_k` gilt:

- **(C1) Gerade.** Für jede Gerade `ℓ`, belegt oder leer: `(m−1)·|D(ℓ)| ≤ q − 1`, also `|D(ℓ)| ≤ K ≤ k − 1`.
- **(C2) Fläche.** Für jede schwere Fläche `F ∥ {i,j}` mit `h_c = h_{Q_c(F)}`: `(m−1)·Σ_c (h_c − 1) ≤ q(q − 2m + 1)`. Insbesondere `m ≤ (q+1)/2`.
- **(C3) `r`-Würfel.** Für jeden `r`-dimensionalen Unterwürfel `U`, `r ≥ 2`: `(m−1)·[Σ_{e∉U} h_{U+L_e} + (r−1)q·h_U] ≤ q^{r−1}(q−1)`.

**Beweis (C1).**
1. *`ℓ` leer, Richtung `a`.* Jede der `q+1` Flächen `ℓ + L_b` ist nichtleer und hat 1 oder `m` Punkte, keinen auf `ℓ`. Jeder solche Punkt liegt auf der `b`-Geraden durch genau ein `x ∈ ℓ`. Verschiedene Punkte geben verschiedene belegte Geraden.
2. Jedes `x ∈ ℓ` ist leer und hat höchstens 2 belegte Geraden. Also `(q+1) + (m−1)|D(ℓ)| ≤ 2q`.
3. *`ℓ` belegt mit `p`.* Jedes `x ∈ ℓ∖{p}` hat schon die Richtung `a`, also höchstens eine weitere belegte Gerade. Schwere Flächen durch `ℓ` tragen je `m−1` Punkte außer `p`. Also `(m−1)|D(ℓ)| ≤ q − 1`. Das ist das Gradlemma. ∎

**Beweis (C2).** Seien `A`, `B` die belegten Zeilen und Spalten von `F`.
1. Jeder Punkt `y ∈ Q_c(F)∖F` liegt auf der `c`-Geraden über einer Position `x` der Ebene von `F`. Verschiedene `y` geben verschiedene Paare `(x,c)`.
2. `x ∈ A×B` kommt nicht vor: Über Punkten von `F` steht nur der Punkt selbst, Zellen haben Typ 2 durch `i` und `j`.
3. `x ∈ A×B^c` oder `A^c×B`: Eine Gerade in der Ebene ist belegt, die andere leer, weil `S ∩ Ebene = F` ist. Also höchstens eine Richtung `c`. Das sind `2m(q−m)` Positionen.
4. `x ∈ A^c×B^c`: höchstens zwei Richtungen `c`. Das sind `(q−m)²` Positionen.
5. Kapazität: `2m(q−m) + 2(q−m)² = 2q(q−m)`.
6. Bedarf: `Σ_c (q + h_c(m−1) − m) = q(q−1) + (m−1)Σ_c(h_c−1)`. ∎

**Beweis (C3).** Dieselbe Rechnung für `U`. In `U` liegen `N_U = q^{r−2} + h_U(m−1)` Punkte. Die freie Kapazität ist `2(q^r − N_U) − r(q−1)N_U`. Der Bedarf ist `Σ_{e∉U}(N_{U+L_e} − N_U)` mit `N_{U+L_e} = q^{r−1} + h_{U+L_e}(m−1)`. Ausrechnen gibt (C3). Für `r = 2`, `h_U = 1` ist das (C2). ∎

**Folgen. Status: Beweis.**
- `k ≥ 3` in einer Zeile: `m ≤ (q+1)/2` gibt `2(m−1) ≤ q − 1 < k(m−1)`.
- Die unbedingte Schranke `m ≤ q/2` aus LEMMA_Z §3.3 ist damit bis auf `m = (q+1)/2` bewiesen.
- Kein „voller Stern“: Durch einen leeren Punkt `u` hat `G_u` Maximalgrad `≤ K`.
- Gemittelt gibt (C3) nur `d ≤ (q−1)B/(q+1)`. Die Kapazität begrenzt Häufung von oben, nicht `d` von unten.

**Würfelmoment. Status: Beweis.** `Σ_Q h_Q² ≤ (K−1)·Σ_Q h_Q`, summiert über alle 3-Würfel.

*Beweis.* Zwei schwere Flächen mit gemeinsamer Geraden spannen einen 3-Würfel auf, und in `Q` teilen je zwei schwere Flächen verschiedener Orientierung genau eine Gerade. Also `Σ_ℓ |D|(|D|−1) = 6Σ_Q h_Q²` und `Σ_ℓ |D| = 2q·(Zahl schwerer Flächen) = 6Σ_Q h_Q`. Mit `|D| ≤ K` folgt die Behauptung. ∎

### 1.3 Zentrumslemma und Häufung

**Lemma M. Status: Beweis.** Hat ein `r`-Würfel `U` (`r ≥ 3`) `h_U = 1`, so gehen alle `binom(r,2)` schweren Flächen von `U` durch einen Punkt `z`, und `r ≤ K + 1 ≤ k`.

**Beweis.** Lemma S gilt wörtlich in `U`, sein Schritt 1–2 benutzt nur W0.1 in 3-Würfeln. Die Gerade `z + L_a` liegt dann in `r−1` schweren Flächen. (C1) gibt `r − 1 ≤ K`. ∎

**Korollar M4. Status: Beweis.** Für jede schwere Fläche `F ∥ {i,j}` haben höchstens `q(K−2)/2` der `binom(q,2)` Würfel `F + L_c + L_{c′}` den Wert `h_W = 1`.

**Beweis.**
1. Sei `h_W = 1`. Dann ist `h_{Q_c(F)} = h_{Q_{c′}(F)} = 1`, und nach Lemma M gehen die schweren `{i,c}`- und `{i,c′}`-Flächen durch dieselbe `i`-Gerade `ℓ` der Ebene von `F`. Also `c, c′ ∈ D(ℓ)∖{j}`.
2. Jedes `c` mit `h_{Q_c(F)} = 1` gehört zu genau einer solchen Geraden. Die Mengen `D(ℓ)∖{j}` haben je höchstens `K−1` Elemente und zusammen höchstens `q`.
3. Die Zahl der Paare ist also höchstens `(q/(K−1))·binom(K−1,2) = q(K−2)/2`. ∎

**Lesart.** Fast jeder 4-Würfel durch `F` enthält eine zweite schwere Fläche parallel zu `F`. In der Lagemenge `Z_{ij} ⊂ [q]^q` (Dichte `≈ 2k²/q³`) hat jeder Punkt in fast jeder seiner `binom(q,2)` Koordinatenebenen einen zweiten Punkt. Ein Widerspruch ist das nicht: Solche Mengen gibt es bei jeder Dichte, etwa Vereinigungen von Nebenklassen einer Gruppe, die zu jedem Koordinatenpaar einen Vektor mit genau diesem Träger enthält. (C3) erlaubt `h_W` bis zur Ordnung `kq`.

### 1.4 Struktursatz für `k = 3`

**Satz D. Status: Beweis.** In `𝔓₃` gilt:

1. Jede Gerade liegt in höchstens 2 schweren Flächen, und jeder 3-Würfel hat `h_Q ≤ 1`.
2. Zu jeder schweren Fläche `F ∥ {i,j}` und jedem `c` gibt es genau ein „Zentrum“ `u_c` in der Ebene von `F`, durch das die drei schweren Flächen von `Q_c(F)` gehen. Die `q` Zentren stehen in Permutationslage: je eines pro Zeile und Spalte.
3. Für jedes `p ∈ S` ist `G_p` ein Dreieck `{a,b,c}`. Genau `m` der Zentren von `F` sind die Punkte von `F`.
4. Die übrigen `q − m` Zentren sind leer und liegen in `A^c × B^c`. Dort sind die drei schweren Flächen des Würfels paarweise punktfremd, und `m ≤ (q−1)/2`.
5. Kein 4-Würfel hat `h_W = 1`.

**Beweis.**
1. `3(m−1) > q−1` gibt `K ≤ 2`. Das Würfelmoment gibt `Σ h_Q(h_Q−1) ≤ 0`.
2. `Q_c(F)` hat `h = 1`. Die schwere `{i,c}`-Fläche trifft die Ebene von `F` in einer `i`-Geraden mit `j`-Wert `β_c`. Diese Gerade liegt in `F` und in der `{i,c}`-Fläche. Wegen `|D| ≤ 2` gehört zu jedem `β` höchstens ein `c`. Es gibt `q` Richtungen `c` und `q` Werte `β`, also ist `c ↦ β_c` bijektiv. Ebenso `c ↦ α_c`.
3. Für `p_s ∈ F` liegt `p_s` auf der `i`-Geraden mit `β = β_s`, also in der zugehörigen schweren `{i,c}`-Fläche. Also `deg_i(G_{p_s}) = 2`, ebenso `deg_j = 2`, mit dritten Richtungen `c` und `c̃`. Wäre `c ≠ c̃`, so wäre `G_{p_s}` ein Weg, und `c` hätte Grad 1. Dieselbe Aussage für die schwere `{i,c}`-Fläche durch `p_s` verlangt aber `deg_c = 2`. Also `c = c̃`, und `p_s` ist das Zentrum `u_c`.
4. Die Zentren bilden eine Permutation und belegen an den Punkten von `F` die Zeilen `A` und Spalten `B`. Der Rest liegt in `A^c × B^c`. Sei `u_c` leer, `F′`, `F″` die beiden anderen schweren Flächen. `F ∩ F′` und `F ∩ F″` liegen auf leeren Geraden der Ebene von `F`. Ein Punkt `p′ ∈ F′ ∩ F″` hätte die Kanten `{i,c}`, `{j,c}`, nach 3 also auch `{i,j}`; das wäre eine zweite schwere Schicht in `Q_c(F)`, gegen 1. Also `3m ≤ |S ∩ Q| = q + m − 1`.
5. Lemma M mit `K ≤ 2`. ∎

**Zusatz. Status: Beweis.** Teile 1 und 2 und „jeder Punkt einer schweren Fläche hat `deg_i = deg_j = 2`“ gelten für jedes `k`, sobald `3(m−1) > q − 1`. Dann ist `G_p` eine Vereinigung von Kreisen.

**Lokale Realisierbarkeit. Status: Beweis (Konstruktion, Handprüfung).** Beide Würfeltypen aus Satz D existieren.
- *Leeres Zentrum, `2m ≤ q−1`:* `F = {(s,s,0)}`, `F′ = {(m+s, 0, s)}`, `F″ = {(0, m+s, m+s)}` für `1 ≤ s ≤ m`, dazu die Diagonale auf `2m+1, …, q−1`.
- *Belegtes Zentrum `p = (0,0,0)`, `2m ≤ q+1`:* `F = {(s,s,0) : 0 ≤ s ≤ m−1}`, `F′ = {p} ∪ {(m−1+s, 0, s)}`, `F″ = {p} ∪ {(0, m−1+s, m−1+s)}` für `1 ≤ s ≤ m−1`, dazu die Diagonale auf `2m−1, …, q−1`.
- Das Dreibein aus LEMMA_Z §2.2 ist in `𝔓₃` nicht zulässig: Sein gemeinsamer Punkt von `F′` und `F″` hat einen Weg, kein Dreieck.

**Zahlenfenster für `𝔓₃`. Status: Beweis (Handrechnung, bitte nachrechnen).**
- `n₀ ≥ 0` heißt `k(m−1)(1 − q²/(Jm)) ≥ q − 1`. Mit `m ≤ (q−1)/2` ist das erst für `q = 17` (`m = 8`) und dann ab `q = 19` erfüllbar.
- Teilbarkeit: `q = 17`: `D₀ = 1347 = 3·449`. `q = 19, 23`: Satz P. `q = 20`: `2055 = 3·5·137`. `q = 21`: `2503`, weder durch 3 noch durch 7 teilbar. `q = 22`: `2733 = 3·911`. `q = 24`: `3545 = 5·709`. `q = 25`: `4179 = 3·7·199` und `3831 = 3·1277`.
- Also gibt es kein `𝔓₃` für `q ≤ 25`.

### 1.5 Was die Zählungen für `k = 3` ergeben

**Status: Beweis (Identitäten), kein Widerspruch.**
- Würfel mit belegtem Zentrum: genau `N` (einer je Punkt). Würfel mit leerem Zentrum: `(q−m)N/m`. Summe `qN/m = Σ_Q h_Q`. Geht auf.
- In einem 4-Würfel mit `h_W = h` gibt es zu jeder Koordinate `e` eine Menge `V_e` von `h` aktiven Werten und zu jedem Koordinatenpaar eine Bijektion `f_{ce}: V_c → V_e`. Sie ist durch die schweren Flächen der komplementären Orientierung gegeben. Satz D.2 verlangt, dass die Komposition um jedes Koordinatendreieck fixpunktfrei ist. Für `h = 2` ist das erfüllbar (alle Dreiecksprodukte sind die Transposition), auch auf mehr als vier Koordinaten.
- Zählung über Punkte `u`: `Σ_u binom(|E(G_u)|,2) = 3qΣ_Q h_Q² + 3Σ_W h_W²`. Mit `h_W ≥ 2` folgt nur, dass durch einen typischen Punkt einer schweren Ebene im Mittel mindestens eine weitere, quer liegende schwere Fläche geht. `G_u` darf das (Grad `≤ 2`, beliebig viele Komponenten).
- Distanzverteilung: `A₁ = 0`, `A₂ = k(m−1)`. Die Bedingung `B_{q+2} ≥ 0` der MacWilliams-Transformierten gibt nur `k(m−1) ≥ q − 1 + (J−q−1)d/B`, schwächer als die Bilanz. Die Identitäten zweiter und dritter Ordnung sind zu K1 und zu `Σh_Q² ≥ Σh_Q` gleichwertig.

### 1.6 Die genaue Stelle

**Status: offen.**

1. **`k = 3`.** Die 3-Würfel sind vollständig starr (Satz D). Offen ist, ob die Zentrumspermutationen verschiedener Flächen über 4- und 5-Würfel verträglich sind. Konkret braucht man Lagemengen `Z_{ab} ⊂ [q]^q` mit Minimalabstand 2, bei denen jede Koordinatenebene durch einen Punkt einen zweiten enthält, samt fixpunktfreien Bijektionssystemen. Alle Zählungen bis zur Ebene der 4-Würfel, die ich versucht habe, gehen auf. Was bleibt, ist das Fenster `(q+8)/3 ≲ m ≤ (q−1)/2` und die Teilbarkeit.
2. **`k ≥ 4`.** Es fehlt eine Klassifikation der 3-Würfel mit `2 ≤ h_Q ≤ K−1`. Lemma M greift nur bei `h = 1`. Nötig wäre ein Analogon zu Satz Z (Zweisterne) ohne Periodizität. Das Würfelmoment begrenzt `h_Q` nur im Mittel.
3. **Warum Zählen allein bisher nicht reicht.** Überdeckung (jede Fläche nichtleer) und Packung (Typ `≤ 2`) sind in erster Ordnung durch K1 und (I) erfasst, in zweiter durch (C1)–(C3). Die Häufung aus M4 ist mild (im Mittel `h_W ≥ 2`), die Kapazität großzügig (`h_W ≲ kq`). Dazwischen liegt ein Faktor `q`.

**Vermutung.** `𝔓₃` existiert für kein `q`. Begründen kann ich das nur mit der Starrheit aus Satz D, nicht mit einem Beweis.

## 2. Teilfrage 2: nur die Bruchstelle

Teilfrage 1 ist nicht gelungen. Deshalb halte ich nur fest, was von §1 außerhalb der exakten Struktur bleibt.

- **Satz P: nicht robust.** Siehe §1.1.
- **Lemma C: robust mit Fehlerterm. Status: Skizze.** Für beliebige echte Mengen ohne Doppelgeraden auf `ℓ` gilt `Σ_{F⊃ℓ}(m_F − |S∩ℓ|) = Σ_{x∈ℓ∖S}(t(x) − [ℓ belegt])`. Haben die Punkte von `ℓ` mittleren Typ `T`, so gehen durch `ℓ` höchstens `(T−1)q/(εq−1)` Flächen mit `m_F ≥ εq`. Bei `ε`-wertvollen Flächen ist der harmonische Typ der Zellen `≤ 2/ε`, aber nur auf den Zellen, nicht auf ganz `ℓ`.
- **Lemma M und Satz D: brechen sofort bei `L ≥ 2`. Status: Skizze.** Lemma S braucht, dass alle anderen Flächen des Würfels Singletons sind. Sind leichte Flächen bis `L` erlaubt, kann der Überschuss `m−1` der Orientierungen `{i,c}`, `{j,c}` in `Q_c(F)` ganz auf leichten Flächen über `A^c × B^c` liegen. Das ist der freie Block aus FAST-VOLL §1.5 mit `δ = 1 − m/q`. Die schwere Fläche erzwingt dann keine schweren Nachbarn und keine Zentren. Übrig bleibt „groß erzwingt klein“ ohne den Faktor `q` (LEMMA_Z §2.3).
- **Folgerung.** Für die Klasse „schwer mit `εq ≤ m_F ≤ q/2`, leicht `≤ L`“ habe ich kein Lemma Z, auch nicht für `L = 2`. Der Fall `L = 1` mit schwankendem `m_F` und `k(p)` ist der richtige nächste Prüfstein: Dort gelten (C1)–(C3) und Lemma M unverändert, Satz P nicht.

## 3. Teilfrage 3: zwei endliche Fragen

**F1 (arithmetisch, Sekunden).** Für `3 ≤ k ≤ 8` und `q ≤ 10⁵` alle `m` listen mit
- `(q−1)/k < m − 1` und `m ≤ (q+1)/2` (für `k = 3`: `m ≤ (q−1)/2`),
- `k(m−1)(1 − q²/(Jm)) ≥ q − 1`,
- `Jm − k(m−1)` teilt `k·q^q`.

Bleibt die Liste für `k = 3` leer oder endlich, so ist das exakte `𝔓₃` erledigt. Wächst sie, so weiß man, für welche `q` ein Bau überhaupt in Frage kommt.

**F2 (SAT, wie VIERWÜRFEL).** `q = 7`, `m = 3`, in `[7]⁴` und `[7]⁵`. Bedingungen (L1)–(L4), dazu die lokalen Folgen von Satz D:
- jeder 3-Würfel hat `h_Q ≤ 1`;
- jede Gerade liegt in höchstens 2 schweren Flächen;
- jeder Punkt hat lokalen Grad 0, 1 oder 3, und Grad 3 heißt Dreieck in einem 3-Würfel;
- mindestens eine schwere Fläche.

Frage: Gibt es eine solche Menge, und welches kleinste `h_W` tritt auf? In `[7]⁵` muss jeder 4-Würfel mit schwerer Fläche `h_W ≥ 2` haben. Ein UNSAT wäre der erste echte Hinweis gegen `𝔓₃`. Ein SAT-Zeuge zeigt, wie die Bijektionssysteme aus §1.5 aussehen.

## 4. Prüfwerte

**Status: Beweis (Handrechnung).**
- **VIERWÜRFEL `(6,3)`, Grad `≤ 4`:** (C1) für belegte Geraden gibt `2·deg_i ≤ 5`, also `deg_i ≤ 2`. Stimmt mit §2.5 dort überein.
- **`m = 2`, maximal dicht, `q = 4, 5, 6`:** In `[q]⁴` gehen durch eine Gerade nur 3 Flächen. Die lokale Fassung von (C1) lautet `3 + (m−1)|D| ≤ 2q` und erlaubt `|D| = 3`. Kein Widerspruch zu den Zeugen. Die Schranke `|D| ≤ K` braucht alle `q+1` Flächen durch die Gerade; sie ist global.
- **`q = 4`, `N = 32`, lokale Fassung von (C2):** Kapazität `2q(q−m) = 16`, Bedarf `2·(8−2) = 12`.
- **Dreibein `q = 4`, `m = 2`:** `h_Q = 1`, Zentrum `(0,0,0)` leer, `F′ ∩ F″ = {(0,0,1)}`. Dieser Punkt hat in `Q` die Kanten `{i,c}`, `{j,c}`, aber nicht `{i,j}`. Lokal zulässig, in `𝔓₃` nicht (Satz D.3).
- **`k = 2`:** durch (C2) ausgeschlossen, in Übereinstimmung mit Gegenlese §4.3.

## 5. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, Ausschluss `𝔓_k` für alle großen `q` | nicht erreicht; keine Schranke `k(m−1) ≥ f(q)` mit `f/q → ∞` | offen | §1.6 |
| 1, Teilbarkeit | `H₁·(Jm − k(m−1)) = k·q^q`; kein `𝔓_k` für Primzahlen `q ≥ 2k²` | Beweis | zusammengesetzte `q`; nicht robust |
| 1, Kapazität Gerade | `(m−1)·\|D(ℓ)\| ≤ q−1` auch für leere Geraden; `K ≤ k−1` | Beweis | Gegenlese |
| 1, Kapazität Fläche | `(m−1)Σ_c(h_c−1) ≤ q(q−2m+1)`; `m ≤ (q+1)/2` unbedingt; `k ≥ 3` | Beweis | Gegenlese; schließt Lücke §4.2 |
| 1, Kapazität `r`-Würfel | (C3) | Beweis | gibt gemittelt nur `d ≤ (q−1)B/(q+1)` |
| 1, Würfelmoment | `Σ h_Q² ≤ (K−1)Σ h_Q` | Beweis | punktweise Schranke für `h_Q` |
| 1, Zentrumslemma | `h_U = 1` im `r`-Würfel ⇒ `r ≤ K+1`; höchstens `q(K−2)/2` Paare mit `h_W = 1` je Fläche | Beweis | Fälle `h ≥ 2` |
| 1, Struktursatz `k = 3` | `h_Q ≤ 1`, Dreieck an jedem Punkt, Zentrumspermutation, `m ≤ (q−1)/2`, `h_W ≠ 1` | Beweis | Gegenlese, besonders Schritt 3 |
| 1, `𝔓₃` für kleine `q` | unmöglich für `q ≤ 25` | Beweis (Handrechnung) | nachrechnen (F1) |
| 1, lokale Würfel zu Satz D | beide Typen existieren (`2m ≤ q−1` bzw. `2m ≤ q+1`) | Beweis (Konstruktion) | Code |
| 1, `𝔓₃` existiert nie | – | Vermutung | 4-/5-Würfel-Verträglichkeit |
| 2, robuste Fassung | (C1)–(C3) robust mit Typ-Fehlerterm; Lemma M und Satz D brechen bei `L ≥ 2` | Skizze | Fall `L = 1` mit schwankendem `m_F`, `k(p)` |
| 3, endliche Fragen | F1 (Fenster und Teilbarkeit), F2 (SAT `q = 7`, `m = 3` in `[7]⁴`, `[7]⁵`) | Auftrag | ChatGPT oder Claude Code |

**Für die Gegenlese.** Tragend sind vier Stellen:
1. (C1) für leere Geraden: Jede der `q+1` Flächen durch `ℓ` verbraucht mindestens eine belegte Gerade.
2. (C2), Schritt 3: Die zweite Gerade in der Ebene ist leer, weil `S ∩ Ebene = F`.
3. Satz D.2: Abzählung `q` Richtungen gegen `q` Geraden mit `|D| ≤ 2`.
4. Satz D.3: Der Schluss vom Weg auf das Dreieck über die Fläche `{i,c}`.

**Rechentest.** (C1), (C2) und das Würfelmoment lassen sich an den VIERWÜRFEL-Zeugen in der lokalen Fassung zählen (`r − 1` statt `q + 1` Flächen je Gerade).
