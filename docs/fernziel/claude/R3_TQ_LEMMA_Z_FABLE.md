> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 07:05
> - Batch: Auftrag claude:msgbatch_01XPf5RxyxxmHquDH9fgmzkc, abgegeben 10.12.2026, 06:18, fertig 10.12.2026, 06:29
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 85.762 · Ausgabe 99.018 (davon Denken 87.733)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,32 US-$ (Eingabe 85.762 × 4 $/M, Ausgabe inkl. Denken 99.018 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Lemma Z: nicht bewiesen, nicht widerlegt; bewiesen ist eine Würfelkopplung für volle Permutationsflächen

**Ergebnis.**
- Lemma Z bleibt offen. Ich habe weder einen Beweis noch ein Gegenbeispiel.
- **Bewiesen:** Für volle Permutationsflächen gibt es eine exakte Kopplungsidentität (★). Jede volle Fläche erzwingt in jedem ihrer `q` Würfel leichten Überschuss an Flächen durch ihre eigenen Punkte, außer der Würfel ist K2-artig dicht.
- **Bewiesen (Teilziel 3a, mit Zusatzannahme):** Ist jede Fläche voll oder hat höchstens `L` Punkte, und liegt jeder Punkt in höchstens `D ≤ q/2` vollen Flächen, so gilt `d ≥ (q−1)q^q/(LJ(1+4D) − q² − q + 1)`, also `Ω(q^{q−1}/(LD))`. Dasselbe gilt ohne Nabenschranke, wenn kein 3-Würfel `q(q+1)/2` oder mehr Punkte hat (`Ω(q^{q−1}/L²)`).
- **Bewiesen (negativ):** Für jedes `2 ≤ m ≤ q/2` gibt es einen lochfreien 3-Würfel mit drei schweren Flächen der Größe `m`, einer je Orientierung, alle Zellen vom Typ 2 („Dreibein“). Würfellokale Argumente können Lemma Z für Teilpermutationen mit `m ≤ q/2` also nicht liefern.
- **Wo es hängt:** (i) bei vollen Flächen an K2-artig dichten Würfeln, dort habe ich nur einen konstanten Wertverlust; (ii) bei Teilpermutationen `m ≤ q/2` an der Verträglichkeit der Dreibeine über 4-Würfel.

Alles ist Handrechnung in einem Durchgang, nicht gegengelesen, kein Code.

## 0. Bezeichnungen

- Ein **Würfel** `Q` ist eine 3-Fläche (`q−1` Koordinaten fest). `ε_Q = |S∩Q| − q`.
- Für eine Fläche `F ∥ {i,j}` und `c ∉ {i,j}` ist `Q_c(F) = F + L_c`. In `Q_c(F)` schreibe ich Punkte als `(α,β,γ) = (x_i,x_j,x_c)`; `F` ist die Schicht `γ = c₀`.
- `F` heißt **voll**, wenn `m_F = a_F = b_F = q` (Permutation `π`). `𝒱` ist die Menge der vollen Flächen, `N_v = |𝒱|`, `R_v = (q−1)N_v`.
- **Klasse (a) mit Schwelle `L < q`:** Jede Fläche ist voll oder hat `m_F ≤ L`. `R_l = Σ_{F nicht voll}(m_F−1)`, also `R_l + R_v = Jd`.
- Für `p ∈ S` und eine Richtung `i`: `D_{p,i}` ist die Zahl der vollen Flächen durch die Gerade `ℓ_i(p)`. `λ_{p,i} = Σ (m_G−1)` über die nicht vollen Flächen `G ⊃ ℓ_i(p)`. `j^v(p)` ist die Zahl der vollen Flächen durch `p`.
- In `Q_c(F)`: `F′_β = {x_j = β}` (Orientierung `{i,c}`), `F″_α = {x_i = α}` (Orientierung `{j,c}`). `h₂`, `h₃` sind die Zahlen der vollen unter den `F′_β` bzw. `F″_α`, und `s_c(F) = h₂ + h₃`.
- `light(F,c) = Σ_{F′_β nicht voll}(m−1) + Σ_{F″_α nicht voll}(m−1)`.
- `(F,c)` heißt **dicht**, wenn `s_c(F) ≥ q`.

## 1. Teilfrage 1: gewichtete Bilanz

### 1.1 Würfelprofil und Schattenungleichung

**Lemma W0. Status: Beweis.** Für jede echte Menge gilt:

1. In jedem Würfel `Q` ist die Überschusssumme `Σ_{F⊂Q, F∥o}(m_F−1)` für jede der drei Orientierungen `o` gleich `ε_Q`. Insbesondere `ε_{Q_c(F)} ≥ m_F − 1`.
2. Sei `y_c` die Zahl der Gitterzellen von `F` mit belegter `c`-Geraden, `z_c` die Zahl der Positionen mit genau einer belegten `F`-Geraden und belegter `c`-Geraden, und `e_c(Q)` der Geradenüberschuss der `c`-Geraden in `Q`. Dann

 `y_c + z_c ≥ ε_Q + q − m_F − (q−a_F)(q−b_F) − e_c(Q) ≥ q − 1 − (q−a_F)(q−b_F) − e_c(Q)`.

**Beweis.**
1. Jede Orientierung zerlegt `Q` in `q` nichtleere Flächen.
2. `Q` hat `|S∩Q| − e_c(Q)` belegte `c`-Geraden. Sie stehen über Punkten von `F` (höchstens `m_F`), über Zellen (`y_c`), über halbbelegten Positionen (`z_c`) oder über dem freien Block `A^c × B^c` (höchstens `(q−a)(q−b)`). ∎

**Lesart.** Dies ist die allgemeine Fassung von Profil- und Kreuzungslemma. Teil 2 zeigt, wann eine schwere Fläche „bezahlt“: Nur wenn der freie Block weniger als `q−1` Positionen hat, also `a, b ≥ q − O(√q)`, werden ihre Zellen oder Randpositionen verunreinigt. Bei `a = b = λq` mit `λ < 1` erzwingt W0 nichts. §2.2 zeigt, dass das kein Mangel der Abschätzung ist.

### 1.2 Volle Fläche im Würfel

**Lemma W1. Status: Beweis.** Sei `F` voll und `s = s_c(F)`. Dann:

- `s = 0`: `light(F,c) ≥ 2(q−1)`.
- `1 ≤ s ≤ q−1`: `light(F,c) ≥ s(q−1−s/2) ≥ s(q−1)/2`.
- In beiden Fällen `light(F,c) ≥ (q−1)(1+s)/4`.

**Beweis.**
1. Nach W0.1 ist `light(F,c) = 2ε_Q − (q−1)s`.
2. `s = 0`: Die `q−1` anderen Schichten sind nichtleer, also `ε_Q ≥ q−1`.
3. `s ≥ 1`: Volle Flächen gleicher Orientierung sind disjunkt. Zwei volle Flächen verschiedener Orientierung schneiden sich in einer Geraden mit genau einem Punkt von `S`. Bonferroni für `F`, die `h₂` vollen `F′_β` und die `h₃` vollen `F″_α` gibt `|S∩Q| ≥ q(1+s) − s − h₂h₃`, also `ε_Q ≥ (q−1)s − h₂h₃`.
4. Mit `h₂h₃ ≤ s²/4` folgt `light ≥ (q−1)s − s²/2`. ∎

**Kontrolle.**
- K2-Würfel: `s = 2q`, `ε = q² − q`, `light = 0`. Dichte Paare sind also wirklich auszunehmen.
- Kreuz (`F` und ein volles `F′`): `s = 1`, `light = q−1`.

### 1.3 Kopplungsidentität

**Lemma (★). Status: Beweis.** Für jede Teilmenge `𝒱′ ⊆ 𝒱` gilt, mit `D′_{p,i}` als Zahl der Flächen aus `𝒱′` durch `ℓ_i(p)`:

`Σ_{F∈𝒱′} Σ_{c} light(F,c) = Σ_{(p,i)} D′_{p,i}·λ_{p,i}`.

**Beweis.** Links stehen Tripel `(F, c, G)` mit Gewicht `m_G − 1`, wobei `G` eine nicht volle Fläche in `Q_c(F)` ist, die mit `F` genau eine Richtung teilt.
- `G ∩ F` ist eine Gerade in `F`. Sie trägt genau einen Punkt `p ∈ S`, weil `F` voll ist. Sie ist also `ℓ_i(p)`.
- Umgekehrt bestimmt jedes Quadrupel (`p`, `i`, volles `F ⊃ ℓ_i(p)`, nicht volles `G ⊃ ℓ_i(p)`) genau ein Tripel; `c` ist die zweite Richtung von `G`. ∎

Das ist die gesuchte gewichtete Fassung: Der leichte Überschuss, den eine volle Fläche erzwingt, liegt an Flächen durch ihre eigenen Punkte, und jede leichte Fläche wird nur von vollen Flächen durch ihre eigenen Punkte belastet.

### 1.4 Satz A: Klasse (a) mit Nabenschranke

**Satz A. Status: Beweis.** Die Menge liege in Klasse (a) mit Schwelle `L`, und es gelte `j^v(p) ≤ D` für alle `p ∈ S`, mit `D ≤ q`. Dann

`R_v ≤ 2LD/(q−D+1) · R_l`.

Für `D ≤ q/2` folgt `d ≥ (q−1)q^q / (LJ(1+4D) − q² − q + 1)`.

**Beweis.**
1. Für volles `F ∥ {i,j}` ist `Σ_c s_c(F)` die Zahl der Paare (`p ∈ F∩S`, volle Fläche `≠ F` durch `p` mit Richtung `i` oder `j`). Das ist höchstens `q(D−1)`. Also sind höchstens `D−1` Richtungen `c` dicht.
2. Für die übrigen mindestens `q−D+1` Richtungen gibt W1 `light(F,c) ≥ (q−1)/2`. Summiert: linke Seite von (★) `≥ N_v(q−D+1)(q−1)/2`.
3. Rechte Seite von (★): Zu `(G, p)` gibt es höchstens `j^v(p) ≤ D` Flächen `F`. Also `≤ Σ_G (m_G−1)·m_G·D ≤ LD·R_l`.
4. Bilanz (flache Schranke, §4 der Gegenlese MU-OQ): `(q−1)B + (q²+q−1)d ≤ Σ_F min(q,m_F)(m_F−1) ≤ L·R_l + q·R_v`. Mit `R_l ≤ Jd` und `q·R_v ≤ 4LD·Jd` (für `D ≤ q/2`) folgt die Schranke. ∎

**Folge.** In dieser Klasse ist `d = Ω(q^{q−1}/(LD))`. Lemma Z gilt dort: Für `ε > L/q` sind wertvolle Flächen voll, und `η_ε ≤ R_v/(Jd) ≤ 4LD/q → 0`, solange `LD = o(q)`.

### 1.5 Satz A′: ohne Nabenschranke, ohne dichte Richtung

**Satz A′. Status: Beweis.** In Klasse (a) sei `𝒱₀` die Menge der vollen Flächen ohne dichte Richtung. Dann

`R(𝒱₀) = (q−1)|𝒱₀| ≤ 64·L(L−1)(q+1)/(q(q−1)) · R_l`.

**Beweis.** Wende (★) auf `𝒱₀` an, mit `D⁰_{p,i}`.
1. Links: Nach W1 ist `light(F,c) ≥ (q−1)(1+s_c)/4`, und `s_c(F)` ist mindestens die Zahl `s⁰_c(F)` der orthogonalen Flächen aus `𝒱₀`. Es gilt `Σ_{F∈𝒱₀}Σ_c (1+s⁰_c) = q|𝒱₀| + Σ D⁰(D⁰−1) = Σ(D⁰)² − ½ΣD⁰ ≥ ½Σ(D⁰)²`, denn `ΣD⁰ = 2q|𝒱₀|`.
2. Rechts: Cauchy–Schwarz, `ΣD⁰λ ≤ √(Σ(D⁰)²)·√(Σλ²)`.
3. `λ_{p,i} ≤ (q+1)(L−1)` und `Σ_{(p,i)} λ_{p,i} = Σ_G 2m_G(m_G−1) ≤ 2L·R_l`. Also `Σλ² ≤ 2L(L−1)(q+1)R_l`.
4. Zusammen: `Σ(D⁰)² ≤ 128L(L−1)(q+1)R_l/(q−1)²`. Mit `2q|𝒱₀| = ΣD⁰ ≤ Σ(D⁰)²` folgt die Behauptung. ∎

**Korollar A′. Status: Beweis.** Klasse (a), und kein 3-Würfel hat `q(q+1)/2` oder mehr Punkte. Dann ist kein Paar dicht: Dichte erzwingt `max(h₂,h₃) ≥ q/2`, also `ε_Q ≥ (q−1)q/2`. Es folgt

`d ≥ (q−1)q^q / (J·L·(1 + 64(L−1)(q+1)/(q−1)))`, also `Ω(q^{q−1}/L²)`.

**Kontrolle am Bündel** (alle `q+1` Flächen durch eine Gerade `ℓ ∋ p₀` voll, Querflächen mit zwei Punkten): Beide Seiten von (★) sind `(q+1)q(q−1)`. Auf eine Einheit vollen Überschusses kommen dort `q/2` Einheiten leichten Überschusses.

### 1.6 Dichte Richtungen: nur konstanter Verlust

**Lemma D. Status: Beweis.** Ist `F` voll und `(F,c)` dicht, so haben mindestens `3q²/4 − q` Zellen von `F` Typ `≥ 3`, und `v(F) ≤ (3/4)q² − (2/3)q`.

**Beweis.** Ist `F′_β` voll, so hat jede Zelle der Spalte `β` von `F` eine belegte `c`-Gerade; ebenso für Zeilen mit vollem `F″_α`. Außerhalb liegen höchstens `(q−h₂)(q−h₃) ≤ q²/4` Positionen. Jede verunreinigte Zelle verliert mindestens `1/3` an Wert. ∎

**Folge. Status: Beweis.** Ohne Zusatzannahme gibt das in Klasse (a) nur `v̄ ≤ (3/4 + o(1))q`, also `c ≥ 8/3 − o(1)`. Das liegt unter Satz O und ist kein `ω`.

**Die genaue Stelle.** Offen sind volle Flächen mit vielen dichten Richtungen (K2-Inseln). Dort kann die Verunreinigung auf einem festen Anteil der Zellen liegen und der Rest Typ 2 behalten. Ich vermute, dass solche Inseln sich ausbreiten müssen und dann fast nur Zellen hohen Typs haben (**Vermutung**), kann es aber nicht zeigen. Die Schwierigkeit: `Σ_Q ε_Q = d` je Tripelorientierung begrenzt die Zahl dichter Würfel nur auf `O(q·d)` insgesamt, das ist um den Faktor `q` zu schwach.

**Nicht erreicht:** aus `d ≤ Cq^{q−2}` und (6) ein Widerspruch für beliebige schwere Flächen.

## 2. Teilfrage 2: Starrheit ohne Periodizität

### 2.1 Der wörtliche Stern ist trivial und teuer

**Lemma S. Status: Beweis.** Hat jede Orientierung genau eine Nichtsingleton-Fläche `F_{ij}`, so gibt es `z ∈ [q]^n` mit `F_{ij} = z + L_i + L_j` für alle Paare, und `d ≥ (q−1)B/(q+1) − Jq²`.

**Beweis.**
1. Der Würfel `F_{ij} + L_c` hat `ε = d > 0`. Nach W0.1 enthält er Nichtsingleton-Flächen aller drei Orientierungen, also `F_{ic}` und `F_{jc}`.
2. Die Lagen von `F_{ij}` und `F_{ic}` stimmen damit außerhalb `{i,j,c}` überein. Über eine Zwischenfläche stimmen die Lagen von `F_{ij}` und `F_{kl}` außerhalb `{i,j,k,l}` überein. Für jede Koordinate `c` ist der Wert also für alle Paare ohne `c` derselbe; das definiert `z`.
3. Punkte `x ∉ S` mit `t ≥ 2` liegen in Gittern von Nichtsingleton-Flächen, also in höchstens `Jq²` Positionen. Mit `t−1 ≤ q+1` und (I): `(q−1)B − (q+1)d ≤ (q+1)Jq²`. ∎

Schritt 3 braucht den Stern gar nicht. Bei höchstens `h` Nichtsingleton-Flächen je Orientierung gilt `d ≥ (q−1)B/(q+1) − hJq²` (Satz T). Der richtige Maßstab für „Haufen“ in allgemeinen Arrays ist `Θ(q^{q−3})` schwere Flächen je Orientierung; dort ist der Träger `Θ(qB)`, genau die Grenze von T′.

### 2.2 Im richtigen Maßstab gibt es keine würfellokale Starrheit

**Satz (Dreibein). Status: Beweis (Konstruktion).** Für jedes `2 ≤ m ≤ q/2` gibt es ein lochfreies `T ⊂ [q]³` mit `q + m − 1` Punkten und folgenden Eigenschaften:
- In jeder der drei Orientierungen hat genau eine Fläche `m` Punkte in Permutationslage; alle anderen sind Singletons.
- Keine Gerade trägt zwei Punkte.
- Jede Gitterzelle hat innerhalb des Würfels Typ 2.

**Konstruktion.** Koordinaten `(x,y,z)`. Seien `A = B = {1,…,m}`. Wähle `a_1,…,a_m` verschieden in `A^c` und `b_1,…,b_{m−1}` verschieden in `B^c ∖ {0}`.
- `F = {(k,k,0) : 1 ≤ k ≤ m}`.
- `F′ = {(a_s, 0, s) : 1 ≤ s ≤ m}` (Spalte `y = 0`).
- `F″ = {(a_1,0,1)} ∪ {(a_1, b_r, m+r) : 1 ≤ r ≤ m−1}` (Zeile `x = a_1`).
- Dazu `q − 2m` Punkte in Permutationslage auf den übrigen Zeilen von `A^c`, Spalten von `B^c` und Schichten `2m,…,q−1`.

**Prüfung.**
- Jede Schicht, Zeile und Spalte ist getroffen; die Größen sind `m` für `F`, `F′`, `F″` und sonst 1.
- Zellen von `F`: Über `A × B` liegt außer `F` nichts.
- Zellen von `F′`: Die `y`-Gerade durch `(a_s, 0, s′)` mit `s ≠ s′` ist leer, weil `F″` nur die Schichten `1, m+1, …, 2m−1` belegt und in Schicht 1 nur den gemeinsamen Punkt.
- Zellen von `F″`: Spalte 0 ist nur in den Schichten `1..m` belegt, Schicht `m+r` nur in Spalte `b_r`. ∎

**Folge.** Eine schwere Fläche mit `m ≤ q/2` zwingt ihre Nachbarn nicht durch einen gemeinsamen Punkt. `F ∩ F′` und `F ∩ F″` sind leere Geraden; nur `F′` und `F″` teilen einen Punkt. Die erzwungene Struktur ist eine Kette, kein Stern. Das passt zur Methodendecke der 3-Schnitt-Rechnung (Satz O).

### 2.3 Große Flächen erzwingen kleine

**Status: Skizze.**
- Sind die Flächen `F″_α` durch die Punkte von `F` für `c` Singletons („gute“ Richtung), so liegen alle anderen Punkte von `Q_c` in `A^c × B^c`. Der Überschuss `≥ m−1` in den Orientierungen `{i,c}`, `{j,c}` liegt dann auf Flächen mit höchstens `q − m` Punkten.
- Flächen mit `m > q/2` erzwingen also in jedem guten Würfel doppelt so viel Überschuss auf kleineren Flächen.
- Würfelweise summiert gibt das nur `R_groß ≤ R_klein/2 + Nabenterme`, also wieder `c ≥ 3`. Der Grund: Jede kleine Fläche liegt ebenfalls in `q` Würfeln; die Verstärkung um `q` aus (★) fehlt, weil die Schnittgerade keinen Punkt tragen muss.

## 3. Teilfrage 3

### 3.1 (a) volle Permutationsflächen

Bewiesen sind Satz A (mit Nabenschranke) und Satz A′ mit Korollar (ohne dichte Würfel), siehe §1.4–1.5. Offen bleibt Klasse (a) mit dichten Würfeln; dort habe ich nur Lemma D.

### 3.2 (b) höchstens `h` Haufen je Orientierung

Wörtlich (höchstens `h` schwere Flächen je Orientierung) folgt mit Schwelle `L` aus T′, mit `t−1 ≤ q+1` auf dem Träger der schweren Gitter (`|U| ≤ hJq²`):

`d ≥ ((q−1)B − (q+1)hJq²)/(LJ + q + 1)`. **Status: Beweis.**

Das ist `Ω(q^{q−1}/L)` für `h = o(q^{q−4})`. Im Maßstab `h·q^{q−3}` habe ich kein Ergebnis.

### 3.3 Kandidatenstruktur `𝔓_k`

**Definition.** Keine Gerade trägt zwei Punkte. Jede Nichtsingleton-Fläche ist eine Teilpermutation mit genau `m` Punkten. Jeder Punkt liegt in genau `k` solchen Flächen. Jede Zelle hat Typ 2.

**Notwendige Bedingungen. Status: Beweis (unter den Reinheitsannahmen).**
1. Aus (I) mit `E₁ = 0`, `P₁ = nd`: `k(m−1)(B+d) = (q−1)B + (q²+q−1)d + n₀`. Gleichwertig: `d·(Jm − q² − q + 1) = (q−1)B + n₀`. Das ist die flache Schranke mit `C = m`, mit Gleichheit bei `n₀ = 0`.
2. `m ≤ q/2`. Jeder Punkt von `F` hat `k−1` weitere schwere Flächen; für `m(k−1) < q` gibt es eine Richtung `c`, in der keine davon liegt. Dann sind alle anderen Punkte von `Q_c` in `A^c × B^c`. Die `q−m` Flächen `F′_β` (`β ∉ B`) tragen mindestens `q−1` Punkte, also ist eine schwer, und ihre `m` Zeilen liegen in `A^c`.
3. Aus 1 und 2: `k(m−1) > q − 2`, also `k ≥ 3`, und `c ≥ 4 − o(1)`. Bei einheitlicher Größe ist `m ≈ (q + 2k + 2)/k` und `c ≈ 2k ≥ 6`.

**Was die Struktur erfüllt. Status: Skizze.**
- K1 trivial.
- (6): schwere Flächen in allen Orientierungen, nach Bauart.
- T′: Träger `≈ k·m·B ≈ qB`, scharf.
- K3′ mit `v(F)/(m−1) = m ≈ q/k`.
- Jeder einzelne Würfel ist als Dreibein realisierbar (§2.2).

**Wo sie brechen könnte: nicht gefunden.** Offen ist die Verträglichkeit über 4-Würfel `F + L_c + L_{c′}`:
- Die Singletons der Nachbarlagen müssen in `A^c × B^c` liegen.
- Für jedes Paar `{c,c′}` muss über jeder der `m² − m` Zellen von `F` genau eine Diagonallage stehen.
- Die Dreibeine `(F, F′_c, F″_c)` für verschiedene `c` teilen die Zeilen `A^c` und Spalten `B^c`.

Eine Abzählung auf dieser Ebene habe ich versucht; sie geht in erster Ordnung auf (ein Viertel der Positionen bei `λ = ½`, ein Neuntel bei `λ = ⅓`). Ich habe weder einen Bau noch einen Widerspruch.

## 4. Prüfwerte

**Status: Beweis (Handrechnung), soweit anwendbar.**
- **K2:** Jeder Würfel ist dicht, `j^v(p) = J`. Satz A ist leer (`q − D + 1 < 0`), Satz A′ ist leer (`𝒱₀ = ∅`). Kein Widerspruch zu `R_l = 0`.
- **`(5,7,5)`, 4250:** `max m_F = 4 < q`, keine volle Fläche. Satz A fällt mit `L = 4` auf die flache Schranke zurück (228 ≤ 1125).
- **`(4,6,4)`:** Die Aggregate zum 340er-Array zeigen eine Fläche mit `m = 4`. Ob sie voll ist und ob das 328er-Array volle Flächen hat, weiß ich aus den Aggregaten nicht; nicht geprüft.
- **Dreibein bei `q = 4`, `m = 2`:** `F = {(1,1,0),(2,2,0)}`, `F′ = {(0,0,1),(3,0,2)}`, `F″ = {(0,0,1),(0,3,3)}`; 5 Punkte, `ε = 1` in jeder Orientierung. Von Hand geprüft.
- **Bündel:** (★) mit Gleichheit, siehe §1.5.

An den beiden Tabellen-Arrays ist nichts Neues messbar, weil sie (fast) keine vollen Flächen haben. Nützlich wäre dort eine Messung, wie viele Würfel Dreibeine sind und wie die Dreibeine verschiedener `c` an einer Fläche zusammenhängen.

## 5. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, Würfelprofil | `ε_Q` gleich in allen drei Orientierungen; `y_c + z_c ≥ q − 1 − (q−a)(q−b) − e_c(Q)` | Beweis | – |
| 1, volle Fläche im Würfel | `light(F,c) ≥ (q−1)(1+s)/4` für `s ≤ q−1` | Beweis | – |
| 1, Kopplung | (★): `Σ light(F,c) = Σ D_{p,i}λ_{p,i}` | Beweis | – |
| 1, Satz A | Klasse (a), `j^v ≤ D ≤ q/2`: `d ≥ (q−1)q^q/(LJ(1+4D) − q² − q + 1)` | Beweis | Gegenlese |
| 1, Satz A′ | volle Flächen ohne dichte Richtung: `R(𝒱₀) ≤ 64L(L−1)(q+1)/(q(q−1))·R_l`; ohne dichte Würfel `d = Ω(q^{q−1}/L²)` | Beweis | Gegenlese |
| 1, dichte Richtungen | `v(F) ≤ (3/4)q² − (2/3)q`; gibt nur `c ≥ 8/3` | Beweis | Ausbreitung der K2-Inseln (Vermutung) |
| 1, allgemeine schwere Flächen | kein Widerspruch aus `d ≤ Cq^{q−2}` und (6) | offen | Kopplung für `(q−a)(q−b) ≥ q` |
| 2, wörtlicher Stern | ein Nichtsingleton je Orientierung ⇒ gemeinsamer Punkt; `d ≥ (q−1)B/(q+1) − Jq²` | Beweis | – |
| 2, richtiger Maßstab | Dreibein-Würfel für jedes `2 ≤ m ≤ q/2`: keine würfellokale Starrheit | Beweis (Konstruktion) | Starrheit über 4-Würfel |
| 2, groß erzwingt klein | `m > q/2` erzwingt Überschuss auf Flächen `≤ q−m`; nur `c ≥ 3` | Skizze | Faktor `q` |
| 3a | Lemma Z in Klasse (a) mit Nabenschranke oder ohne dichte Würfel | Beweis | Klasse (a) allgemein |
| 3b | wörtlich: `d ≥ ((q−1)B − (q+1)hJq²)/(LJ+q+1)` | Beweis | Maßstab `h·q^{q−3}` |
| 3, Kandidat `𝔓_k` | notwendig: `m ≤ q/2`, `k ≥ 3`, `c ≥ 4` (einheitlich `≈ 2k ≥ 6`); besteht K1, (6), T′, 3-Würfel | Bedingungen Beweis, Existenz offen | 4-Würfel-Verträglichkeit: Bau oder Widerspruch |
| Lemma Z | weder bewiesen noch widerlegt | offen | siehe Zeilen 6, 7, 13 |

**Vorschlag für den nächsten Schritt.** Die 4-Würfel-Frage für `𝔓_3` ist endlich und eng: Gibt es für kleine `q` (etwa `q = 6`, `m = 2`, ohne die Größenbedingung 1) eine Menge in `[q]⁴`, in der jeder 3-Würfel Dreibein oder singletonfrei-plus-Rest ist? Ein SAT-Lauf darauf würde zeigen, ob der Kandidat schon an vier Koordinaten scheitert.
