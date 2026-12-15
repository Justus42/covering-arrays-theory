# R3/R4 `t = q` – Z-T global: Einordnung, Kegelklasse, offene Stelle (Fable)

**Datum:** 15.12.2026. **Lesebasis:** `main @ 8a30b7c` (nach #427); vor der Lieferung mit `a5fb3a0` (nach #428, Gegenlese Konzentration, Nachtrag 44) zusammengeführt. **Status:** eigene Herleitung und Rechnung, nicht gegengelesen. Belegklassen: **C** = von Hand hergeleitet, nicht unabhängig gelesen; **Skizze** = Argument ohne ausgeschriebene Konstanten; **Messung** = Rechnung mit abgelegter Rohausgabe; **B/Lit.** = steht mit Belegart B im Register bzw. in der dort zitierten Literatur.

Bezeichnungen wie in [Konzentration](../R3_TQ_KONZENTRATION_OPUS.md) §0: `n = q+1`, `b = q^{q−1}`, `L = {Σ y_i = 0} ⊂ F_q^{q+1}`, `T ⊆ L` trifft jede 2-Fläche, `|T| = b + s`, `σ = s·q²/b`, Fenster `σ ≤ C`. Quotientenmodell: `P = (v_1,…,v_{q+1})` in `F_q^c`, `ψ(y) = Σ y_i v_i`, `T = ψ^{-1}(C)`, `D(P)` = Richtungen `v_i − v_j`, `|C| = q^{c−1} + m`, `σ = m·q^{3−c}`.

> **Korrekturen nach Gegenlese (ChatGPT, [Nachtrag 46](../R3_TQ_ABNAHME_2_CLAUDE.md)):**
> - E1: „nie im Fenster“ heißt: für jede feste Fensterkonstante `C₀` und alle hinreichend großen `q` ausgeschlossen. Untergrenzen je Dimension: `c = 2`: `σ ≥ q(q−1)` (Nr. 60); `c = 3`: `σ ≥ q` (Nr. 61a, stärker als Satz S); `c = 4`: `σ ≥ (1−o(1))q^{2/3}`, `c = 5`: `σ ≥ (1−o(1))q^{1/3}` (Nr. 71a); `c = 6`: `σ > C₀` für `q ≥ q₀(C₀)` (Nr. 96); `c = 1` unmöglich. `T = ψ⁻¹(C)` meint stets das Urbild in `L`; „Rang `c+1`“ ist der Rang der Darstellung, nicht notwendig der minimale Periodizitätsrang.
> - F1, ungerades `q`: Zwei Paare mit vorgeschriebenen Differenzen lassen sich disjunkt platzieren (höchstens vier Translationen des zweiten Paares verboten). Für `q = 3` explizit `P = {(0,0,0), (1,1,1), (2,2,0), (1,2,2)}`; damit ist F1 für alle ungeraden `q ≥ 3` analytisch belegt.
> - G3, Schritt 2: Transport einer Clique `B` entlang einer Kantenrichtung `ab` erhält die vollen Dreiecke `abc`; durch sukzessive Verschiebung folgt `x + W_B ⊆ T`, und Maximalität überträgt sich (Schritt 3).

## 0. Ergebnis

1. **Z-T ist weder bewiesen noch widerlegt.** Eine Ungleichung, die `ū` gegen `σ` drückt, habe ich nicht. (P1)/(P2) sind offen. Ein Gegenmodell im Fenster habe ich nicht.
2. **Einordnung (C, Abgleich von Hand, §1).** Die Quotientenmodelle der Schubfach-Linie sind genau die periodischen Mengen der Z-T-Linie: Quotientendimension `c` ist Rang `r = c + 1`. Daraus folgt aus dem Register:
   - Quotienten mit `c ≤ 6` liegen nie im Fenster (Nr. 61, 71, 96). Die „kleinste offene Klasse `c = 4`“ aus Konzentration §3 und Nachtrag 43 ist nicht offen; dasselbe gilt für die Bemerkung „`c = 4` offen“ in der Registerzeile Nr. 187 (seit #428). Die kleinste nicht erfasste Quotientenklasse ist `c = 7` (Rang 8).
   - Für `c = 3` ist Satz S (`σ(σ+1) ≥ 2q`, Fassung nach Nachtrag 44) schwächer als Nr. 61 (`σ ≥ √(q(q−1))`).
   - Die Messwerte der Tabelle in Konzentration §4 (`m = 4, 6, 12, 24, 28` für `q = 3, 4, 5, 7, 8`) sind genau die Werte der Kegel über kleinsten nichttrivialen Blockiermengen aus „Bau Korang 4“ (Register §4, B): `m = (q−1)(β(q) − q − 1)`. Der Eintrag `q = 9`, `m = 70` war nicht auskonvergiert; der Baer-Kegel gibt `m = 24`.
3. **Kurze Hülle, Rang 4 (C + Messung, §2).** Die Kegelkonstruktion überträgt sich auf `q+1` Spalten. Damit gilt in der linearen Hülle
   - `s ≤ (q−1)√q · b/q²` für Quadrate `q` (Baer-Unterebene), also `s = o(b)`;
   - `s ≤ (q²−1)/(2q²) · b` für ungerade `q` (projektives Dreieck).
   Bisher stand für die kurze Hülle nur `s ≤ (1 − 1/q)·b` im Register (Nr. 69). Geprüft für `q ≤ 27` (Kegel gegen alle `D(P)`-Geraden), für `q = 3, 4, 5` zusätzlich direkt in `L`: `s = 4, 24, 300`.
4. **Kegelkriterium in jedem Rang (C, §2.1).** Ein Kegel über `B ⊆ PG(c−1, q)` ist genau dann Überdeckung, wenn jede projektive Gerade durch einen Punkt `d ∈ D(P)` einen Punkt von `B ∖ {d}` enthält. Das Flächenprofil des Kegels ist das Schnittprofil von `B` (Lemma G2). Baer-Kegel sind zweiwertig: `u_F ∈ {1, √q + 1}`.
5. **Kegelklasse im vollen Rang (Messung, §2.6).**
   - `q = 5`: **`s = 292`**, bisher 300 (Konzentration §4). Kegel über 229 Punkten von `PG(4, 5)`, kein Zylinder über einem Rang-4-Kegel (der gäbe 231). Derselbe Wert mit `Z_6`-Symmetrie. Geprüft mit eigenem Skript und beiden Repo-Verifiern (`T ⊂ L`, `CA(917; 4, 6, 5)`). Stand damit `99 ≤ s_min(5) ≤ 292`. Ob 292 in der Kegelklasse optimal ist, ist offen.
   - `q = 4`: kleinste Kegelbasis `|B| = 29` (CP-SAT `OPTIMAL`), also `s = 24`. Kegel schlagen den bekannten Wert nicht (Stand `19 ≤ s_min ≤ 24`, Nr. 118).
   - Folge: Höherer Rang hilft wirklich. Die Rang-4-Werte aus Punkt 2 und 3 sind keine Kandidaten für `s_min`.
6. **Was fehlt (§3).** Lemma U ist im Kegelfall die Standardgleichung der Blockiermengen. Bruens Beweis braucht zusätzlich `u_max ≤ e + 1`. Ein Gegenstück dazu für beliebige `T` ist die offene Stelle. Lokale Argumente können sie nicht liefern, weil das Fenster nur einen festen Anteil `≥ 2/σ` des Überschusses auf schweren Flächen verlangt (§3.2).
7. **Zwei kleine Sätze (C).** Keine Überdeckung `T ≠ L` hat nur Flächen mit `u_F ∈ {1, q}` (Lemma G3). Der Taubenschlag ist eine Operatoridentität `Σ_π μ(0̂, π) P_π = 0` auf Funktionen auf `L` (Satz G4); `T` ist durch seine Flächenzahlen bestimmt. Beides gibt bisher keine Schranke.
8. **Richtungswechsel (§6).** Ich habe die Schubfach-Linie verlassen und die Fourier-Stufe „Supremumsnorm + Parseval“ versucht. Das ist Satz H (Nr. 61) und endet im vollen Rang bei `s ≥ √b`. Der zweite Wechsel zur Kegel-/Blockiermengen-Sicht zeigt: die wahren Werte in Rang 4 hängen von den Teilkörpern von `F_q` ab (`q^{3/2}` für Quadrate, `q²/2` für Primzahlen), die `L²`-Schranke (`q`) sieht das nicht. Vorschlag: offene Punkte O1, O2 in §5.

### Aussagen und Belegklassen

| Kürzel | Aussage | Geltung | Belegklasse | Stelle |
|---|---|---|---|---|
| E1 | Quotient `c` = periodisch Rang `c+1`; `c ≤ 6` nie im Fenster | lineare Hülle | C (Abgleich); Inhalt B (Nr. 61, 71, 96) | §1 |
| E2 | Satz S bei `c = 3` durch Nr. 61 überholt; „`c = 4` offen“ trifft nicht zu | Quotienten | C (Abgleich) | §1 |
| E3 | Messwerte Konzentration §4 = Kegelwerte `(q−1)(β(q)−q−1)` | `q = 3…8` | Messung + B (Bau Korang 4) | §2.3 |
| G1 | Kegelkriterium (K), jede Dimension `c` | lineare Hülle | C | §2.1 |
| G2 | `u`-Profil des Kegels = Schnittprofil von `B`; Baer zweiwertig | Kegel | C + Messung | §2.2 |
| G5 | Punktwahl `P` mit `D(P) ∩ B = ∅`: Baer (alle Quadrate), Dreieck (ungerade `q ≥ 5`) | `c = 3`, kurze Hülle | C + Messung | §2.4 |
| F1 | `s ≤ (q−1)√q·b/q²` (`q` Quadrat); `s ≤ (q²−1)b/(2q²)` (`q` ungerade) | lineare Hülle | C + Messung; Bauidee B (Bau Korang 4) | §2.4 |
| M1 | Kegelklasse voller Rang `q = 4`: Optimum `s = 24` | `q = 4` | Messung (CP-SAT `OPTIMAL`) | §2.6 |
| M2 | `s_min(5) ≤ 292` (Kegel im vollen Rang, auch `Z_6`-symmetrisch) | `q = 5` | Messung, dreifach geprüft | §2.6 |
| G3 | keine Überdeckung `T ≠ L` mit `u_F ∈ {1, q}` für alle `F` | lineare Hülle | C | §3.3 |
| G4 | `Σ_π μ(0̂,π) P_π = 0`; `T` durch Flächenzahlen bestimmt | lineare Hülle | C | §4 |

## 1. Einordnung: Quotientenmodelle sind periodische Mengen

### 1.1 Wörterbuch

Im [Hyperebenen-Dokument](../R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md) §1.1 ist `T = Λ^{-1}(W)` mit `Λ: F_q^{q+1} → V = F_q^r` surjektiv, `L = ker(αΛ)`, `H = ker α`, `W ⊆ H`, `A = q^{r−2}`, `δ = |W| − A`.

Das Quotientenmodell aus Konzentration §3 ist derselbe Gegenstand:

- `λ_i = (1, v_i) ∈ F_q^{c+1}`, `α` = erste Koordinate, `H = {0} × F_q^c`, `W = {0} × C`.
- `Λ` surjektiv ⇔ `P` spannt `F_q^c` affin auf. Die normierten Spalten sind die `v_i`. Alle `q+1` Spalten liegen außerhalb `H`.
- `r = c + 1`, `A = q^{c−1}`, `δ = m`, `s = q^{q−c}·m`, `σ = m·q^{3−c}`.

### 1.2 Folgen aus dem Register

| Klasse | Registerzeile | Schranke für `m = δ` | `σ` |
|---|---|---|---|
| `c = 3` (Rang 4) | Nr. 61: `qδ² ≥ (q−1)A + (q−2)δ` | `m ≥ √(q(q−1))` | `≥ √(q(q−1))` |
| `c = 4` (Rang 5) | Nr. 61 | `m ≥ (1−o(1))·q^{3/2}` | `≥ (1−o(1))·√q` |
| `c = 4` (Rang 5) | Nr. 71: `A ≤ qδ + √q·δ^{3/2}` | `m ≥ (1−o(1))·q^{5/3}` | `≥ (1−o(1))·q^{2/3}` |
| `c = 5` (Rang 6) | Nr. 71 | `m ≥ (1−o(1))·q^{7/3}` | `≥ (1−o(1))·q^{1/3}` |
| `c = 6` (Rang 7) | Nr. 96 (qualitativ, `q ≥ q₀(C₀)`) | — | nicht im Fenster |
| `c ≥ 7` | keine | — | offen |

Zum Vergleich Satz S (Konzentration §2, Nr. 187): `c = 3`: `σ(σ+1) ≥ 2q` (Fassung nach Nachtrag 44); `c = 4`: `σ ≥ √2 − o(1)`. Beide Zeilen sind durch Nr. 61 überholt. Satz S bleibt eigenständig für Symmetriegruppen, die keine Translationsgruppen eines `F_q`-Unterraums sind.

Die offene Frage 1 in Konzentration §6 („gibt es `C ⊆ AG(4, q)` mit `|C| = q³ + O(q)`?“) ist damit verneint: Nr. 61 gibt `|C| − q³ ≥ (1−o(1))·q^{3/2}`.

### 1.3 Die Fourier-Stufe „Supremumsnorm“ ist Satz H

Damit niemand den Weg noch einmal geht: Für `λ ≠ 0` in `(F_q^c)^*` gibt der Taubenschlag `i ≠ j` mit `λ(v_i − v_j) = 0`. `λ` ist auf den Geraden der Richtung `d = v_i − v_j` konstant, jede trägt `u_ℓ ≥ 1` Punkte von `C`, und `Σ_ℓ χ(λ(ℓ)) = 0`. Also `|Ĉ(λ)| = |Σ_ℓ (u_ℓ − 1)χ(λ(ℓ))| ≤ m`. Parseval: `(q^c − 1)·m² ≥ |C|(q^c − |C|)`. Ausgerechnet ist das `q·m² ≥ (q−1)·A + (q−2)·m`, also Nr. 61 Wort für Wort. Im vollen Rang (`c = q`) bleibt `s ≥ √b`.

## 2. Kegelklasse

### 2.1 Satz G1 (Kegelkriterium) — C

Sei `c ≥ 2`, `P` wie oben, `D = D(P) ⊆ PG(c−1, q)`, `o ∈ F_q^c`, `B ⊆ PG(c−1, q)` und

`C(o, B) = {o} ∪ {o + λ·b̂ : λ ∈ F_q^*, [b̂] ∈ B}`.

**Behauptung.** `C(o, B)` trifft genau dann jede affine Gerade mit Richtung in `D`, wenn gilt:

**(K)** Für jedes `d ∈ D` enthält jede projektive Gerade durch `d` einen Punkt von `B ∖ {d}`.

Dann ist `|C| = 1 + (q−1)|B|`. Mit `θ = (q^{c−1} − 1)/(q − 1)` und `e = |B| − θ` gilt `m = (q−1)·e` und `σ = (q−1)·e·q^{3−c}`.

**Beweis.**
- „⇐“: Sei `ℓ = p + F_q·d̂` mit `[d̂] = d ∈ D`. Liegt `o` auf `ℓ`, ist `o ∈ C`. Sonst ist `W = ⟨p − o, d̂⟩` zweidimensional. Nach (K) gibt es `b̂ ∈ W ∖ F_q d̂` mit `[b̂] ∈ B`. Dann ist `{b̂, d̂}` Basis von `W`, also `p − o = αb̂ + βd̂`, und `p − βd̂ = o + αb̂ ∈ ℓ ∩ C`.
- „⇒“: Sei `d ∈ D`, `W ∋ d̂` zweidimensional, `w ∈ W ∖ F_q d̂`. Die Gerade `o + w + F_q d̂` geht nicht durch `o`. Sie trifft `C` in einem Punkt `o + λb̂`, `λ ≠ 0`. Dann ist `λb̂ ∈ W ∖ F_q d̂`, also `[b̂] ∈ B ∖ {d}` auf der projektiven Geraden zu `W`. ∎

**Rang 4 (`c = 3`).** Jede Gerade von `PG(2, q)` enthält einen Punkt von `D` (Taubenschlag für die zugehörige Form). Also folgt aus (K), dass `B` Blockiermenge ist. Ist umgekehrt `B` Blockiermenge mit `B ∩ D = ∅`, so gilt (K). Enthält `B` eine Gerade `Λ₀`, so liegt ein `d ∈ D` auf ihr, die `q` anderen Geraden durch `d` brauchen je einen weiteren Punkt, also `e ≥ q` und `m ≥ q(q−1)` (Wert der zwei Hyperebenen, Nr. 69). Für `e < q` ist `B` nichttrivial. Das ist für `q+2` Spalten Bau Korang 4 §1.1 und §1.6 (7); neu ist hier nur die Form für beliebiges `c` und die Richtung „⇒“.

**Voller Rang (`c = q`, `P` = Einheitspunkte und 0).** `L ≅ F_q^q`, `D` sind die `C(q+1, 2)` Wurzelpunkte `[e_i − e_j]`, `[e_i]` in `PG(q−1, q)`, `θ = (b−1)/(q−1)`, `e = s/(q−1)`. Die Kegelklasse des vollen Problems ist das projektive Abbild desselben Problems: gesucht ist `B ⊆ PG(q−1, q)`, das von jedem Wurzelpunkt aus surjektiv auf `PG(q−2, q)` projiziert. Z-T in der Kegelklasse heißt `e = ω(θ/q²)`.

### 2.2 Lemma G2 (Profil) — C

Sei `C = C(o, B)` mit (K), `ℓ` eine affine Gerade mit Richtung `d ∈ D`, `u_ℓ = |ℓ ∩ C|`.

- Liegt `o` auf `ℓ`: `u_ℓ = 1`, falls `d ∉ B`, sonst `u_ℓ = q`.
- Sonst sei `Λ_ℓ` die projektive Gerade zu `⟨ℓ − o⟩`. Dann `u_ℓ = |Λ_ℓ ∩ B ∖ {d}|`.

**Beweis.** Für `o ∉ ℓ`: Jeder Punkt `o + λb̂ ∈ ℓ` hat `[b̂] ∈ Λ_ℓ ∖ {d}`. Umgekehrt trifft `o + F_q b̂` für `[b̂] ∈ Λ_ℓ ∖ {d}` die Gerade `ℓ` in genau einem Punkt (komplanar, nicht parallel), und der ist nicht `o`. Verschiedene `b` geben verschiedene Punkte. ∎

**Folgerung.** Für eine Baer-Unterebene `B` (`q = r²`, `B ∩ D = ∅`) ist `u_F ∈ {1, r + 1}` für alle 2-Flächen von `T = ψ^{-1}(C)`. Der ganze Überschuss liegt auf Flächen der Größe `√q + 1`. Gemessen: `q = 4`: `{1: 91, 3: 21}`, `q = 9`: `{1: 949, 4: 104}`, `q = 16`: `{1: 5061, 5: 315}`, `q = 25`: `{1: 18631, 6: 744}` (Zahl der `D`-Geraden in `AG(3, q)` je `u`).

### 2.3 Rang 4: Werte und Abgleich mit Konzentration §4

`β(q)` = Größe der kleinsten Blockiermenge von `PG(2, q)`, die keine Gerade enthält. Literatur (wie in K4L §1.5 und Bau Korang 4 zitiert): `β(q) ≥ q + √q + 1` (Bruen 1971), Gleichheit für Quadrate (Baer); `β(p) = 3(p+1)/2` für Primzahlen `p` (Blokhuis 1994; projektives Dreieck). Für `q = 8` benutze ich die Rédei-Menge zur Spur mit 13 Punkten (als Blockiermenge geprüft; dass 13 minimal ist, habe ich nicht geprüft).

| `q` | `β(q)` | `m = (q−1)(β−q−1)` | Konzentration §4, bestes `m` | Status dort |
|---|---|---|---|---|
| 3 | 6 | 4 | 4 | `OPTIMAL` |
| 4 | 7 | 6 | 6 | `OPTIMAL` |
| 5 | 9 | 12 | 12 (`c = 3, 4, 5`) | `FEASIBLE` |
| 7 | 12 | 24 | 24 (`zufall:1`), 37 (`kubik`) | `FEASIBLE` |
| 8 | 13 | 28 | 28 | `FEASIBLE` |
| 9 | 13 | 24 | 70 | `FEASIBLE`, nicht auskonvergiert |

In der Kegelklasse ist der Wert in Rang 4 damit bekannt: `m ≥ (q−1)⌈√q⌉` für jedes `q` (Bau Korang 4 (7), B), `m ≥ (q²−1)/2` für Primzahlen (Blokhuis). Für beliebige `C ⊆ AG(3, q)` steht nur Nr. 61: `m ≥ √(q(q−1))`. Zwischen `q` und `(q−1)(β(q) − q − 1)` ist Rang 4 offen (O1).

### 2.4 Punktwahl für die kurze Hülle (G5) — C

Gebraucht werden `q+1` Punkte in `F_q^3` mit `D(P) ∩ B = ∅`. Solche `P` spannen von selbst affin auf: `q+1` Punkte einer Ebene bestimmen alle Richtungen dieser Ebene, also eine ganze Gerade von `PG(2, q)`, und die trifft `B`.

**(a) Baer, `q = r²`.** `B` = Punkte mit Koordinaten in `F_r`. Sei `θ ∈ F_q ∖ F_r`. Jeder Vektor ist `v = a + θa′` mit `a, a′ ∈ F_r^3`, und `[v] ∈ B` genau dann, wenn `a, a′` über `F_r` abhängig sind. Sei `M` die Begleitmatrix einer über `F_r` irreduziblen Kubik und `S = {a + θ·Ma : a ∈ F_r^3}`. `M` hat keinen Eigenvektor in `F_r^3`, also sind `a, Ma` für `a ≠ 0` unabhängig. `S` ist ein `F_r`-Unterraum mit `r³ ≥ q + 2` Punkten, alle Differenzen liegen in `S ∖ {0}` und damit außerhalb des Kegels über `B`. Jede Wahl von `q+1` Punkten aus `S` ist zulässig. Mit Satz G1: `m = (q−1)·r`.

**(b) Projektives Dreieck, `q` ungerade.** `B = {(0,1,−s), (−s,0,1), (1,−s,0) : s ∈ □ ∪ {0}}`, `|B| = 3(q+1)/2`. `B` blockiert: Eine Gerade `aX + bY + cZ = 0` mit `abc = 0` enthält eine Ecke. Für `abc ≠ 0` trifft sie die Seiten in `(0,1,−b/c)`, `(−c/a,0,1)`, `(1,−a/b,0)`, und `(b/c)(c/a)(a/b) = 1` ist ein Quadrat, also ist einer der drei Quotienten ein Quadrat. Ein Differenzvektor liegt nur dann in `B`, wenn eine Koordinate kollidiert. Bedingung an `P = (X_i, Y_i, Z_i)`:
- `X_i = X_j` ⇒ `−(Z_i − Z_j)/(Y_i − Y_j)` ist Nichtquadrat (insbesondere `Y_i ≠ Y_j`, `Z_i ≠ Z_j`); zyklisch für `Y` und `Z`.

Für `q ≥ 5` wähle `X, Y, Z: {0,…,q} → F_q` mit je genau einer Kollision (`X` auf `{0,1}`, `Y` auf `{2,3}`, `Z` auf `{4,5}`) und, mit einem Nichtquadrat `ν`: `Y_0 − Y_1 = 1`, `Z_0 − Z_1 = −ν`; `Z_2 − Z_3 = 1`, `X_2 − X_3 = −ν`; `X_4 − X_5 = 1`, `Y_4 − Y_5 = −ν`. Jede Funktion braucht fünf verschiedene Werte auf sechs Plätzen, das geht für `q ≥ 5`; die übrigen `q − 5` Plätze erhalten die übrigen Werte. Dann sind die drei Quotienten gleich `ν`. Mit Satz G1: `m = (q²−1)/2`. Für `q = 3` findet `kegel.py` ein `P` durch Durchsuchen (`m = 4`).

**(c) Rédei-Typ zur Spur, `q = s₀^h`.** `B = {[λ : t : Tr(t)] : λ ∈ F_{s₀}, t ∈ F_q}`, `|B| = q + q/s₀ + 1`. Ein `P` findet die Zufallssuche in `kegel.py` für `q = 8, 16, 27` sofort (Saat 1). **Kein Existenzbeweis** für allgemeines `q` (O5).

**Folgerung F1.** In der linearen Hülle gilt `s_min ≤ (q−1)√q·b/q²` für Quadrate und `s_min ≤ (q²−1)·b/(2q²)` für ungerade `q`. Zur Frage aus [Z-T rangunabhängig](R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md) §6, ob `δ = o(A)` möglich ist: Für Quadrate `q` ja, durch periodische Mengen vom Rang 4. Für aperiodische Mengen und für Primzahlen bleibt sie offen.

### 2.5 Messung: Ansatz ohne Kegelannahme

[`kreuz.py`](../../../scripts/fernziel/global/kreuz.py) setzt nur voraus: `C` = Hauptebene ohne `k` punktierte Geraden durch einen Punkt, dazu `q` Punkte je Parallelebene (frei). CP-SAT maximiert `k`. Ergebnis (`P = kubik`, alle `OPTIMAL` im Ansatz): `k = q + 1 − N`, wobei `N` die kleinste Zahl von Richtungen ist, die eine nichtlineare Funktion `F_q → F_q` bestimmt (`q` prim: `(q+3)/2`; `q = 4, 9`: `√q + 1`; `q = 8`: 5 mit additivem `P`).

| `q` | `P` | `k` | `m = (q−1)(q−k)` | Kegelwert | Status |
|---|---|---|---|---|---|
| 3 | kubik | 1 | 4 | 4 | `OPTIMAL` |
| 4 | kubik | 2 | 6 | 6 | `OPTIMAL` |
| 5 | kubik | 2 | 12 | 12 | `OPTIMAL` |
| 7 | kubik | 3 | 24 | 24 | `OPTIMAL` |
| 8 | kubik | 2 | 42 | 28 | `OPTIMAL` (dieses `P` trägt den Kegel nicht) |
| 8 | `frob` `(t, t², t⁴)` | 4 | 28 | 28 | `OPTIMAL` |
| 9 | kubik | 6 | 24 | 24 | `OPTIMAL` |

Der Ansatz ist allgemeiner als der Kegel und liefert nie weniger. Das ist ein Indiz, kein Beweis, dass in Rang 4 Kegel optimal sind.

### 2.6 Messung: Kegelklasse in höherem Rang

[`kegel_opt.py`](../../../scripts/fernziel/global/kegel_opt.py) minimiert `|B|` unter (K) mit CP-SAT.

| `q` | `c` | `P` | Zusatz | Status | `\|B\|` | `θ` | `e` | Zylinderwert `e` | `σ` |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 3 | kubik | — | `OPTIMAL` | 6 | 4 | 2 | — | 4 |
| 4 | 3 | kubik | — | `OPTIMAL` | 7 | 5 | 2 | — | 6 |
| 5 | 3 | kubik | — | `OPTIMAL` | 9 | 6 | 3 | — | 12 |
| 7 | 3 | kubik | — | `FEASIBLE` (60 s) | 12 | 8 | 4 | — | 24 |
| 4 | 4 | einheit | volles Problem | `OPTIMAL` (96 s) | 29 | 21 | 8 | 8 | 6 |
| 5 | 4 | kubik | — | `FEASIBLE` (600 s) | 46 | 31 | 15 | 15 | 12 |
| 5 | 5 | einheit | volles Problem | `FEASIBLE` (900 s) | **229** | 156 | **73** | 75 | **11,68** |
| 5 | 5 | einheit | `--sym=voll` (`Z_6`) | `FEASIBLE` (600 s) | 229 | 156 | 73 | 75 | 11,68 |
| 5 | 5 | einheit | `--sym=kurz` (`Z_5`) | `FEASIBLE` (600 s) | 240 | 156 | 84 | 75 | 13,44 |
| 7 | 4 | kubik | — | `FEASIBLE` (900 s) | 85 | 57 | 28 | 28 | 24 |
| 7 | 5 | kubik | — | `FEASIBLE` (600 s), nicht auskonvergiert | 702 | 400 | 302 | 196 | 36,98 |

Dazu das volle Problem `q = 5` ohne Kegelannahme ([`voll.py`](../../../scripts/fernziel/konzentration/voll.py) der Konzentrations-Lieferung, 600 s, Start bei der `Z_6`-Lösung): keine Verbesserung unter 292.

Lesart:
- `q = 4`: `c = 4` ist das volle Problem. `|B| = 29` ist bewiesen minimal, also ist `s = (q−1)·e = 24` das Optimum der Kegelklasse. Der Wert ist der Zylinder über dem Baer-Kegel.
- `q = 5`, `c = 5` (volles Problem): `|B| = 229`, `e = 73`, `s = 292`. Der Zylinder über dem Dreieckskegel hätte `e = 75`, `s = 300`. Der Lauf mit `Z_6`-Symmetrie (zyklische Vertauschung aller sechs Koordinaten von `L`) endet beim selben Wert, der mit `Z_5`-Symmetrie bei 336. Untere Schranken wertlos.
- `q = 5`, `c = 4` und `q = 7`, `c = 4` (`P = kubik`): nur der Zylinderwert.
- `q = 7`, `c = 5`: 600 s reichen nicht; der Lauf endet bei `e = 302`, über dem Zylinderwert 196. Keine Aussage.

**Prüfung der beiden Lösungen `q = 5`** ([`pruefe_voll.py`](../../../scripts/fernziel/global/pruefe_voll.py), Ausgabe [`roh/pruefung_q5.txt`](../../../scripts/fernziel/global/roh/pruefung_q5.txt)): `T` als 917 Zeilen über 6 Spalten, alle Zeilensummen 0, und für jedes der 15 Spaltenpaare sieht die Projektion auf die übrigen vier Spalten alle 625 Tupel. Das ist gleichwertig dazu, dass `T` jede 2-Fläche von `L` trifft. Beide Repo-Verifier bestätigen `CA(917; 4, 6, 5)`. Als Covering Array ist das kein Rekord (`CA(625; 4, 6, 5)` existiert als MDS-Code); der Inhalt ist `T ⊂ L`.

| Datei | SHA-256 | `u`-Histogramm der 9375 Flächen | `ū` |
|---|---|---|---|
| [`T_q5_s292.txt`](../../../scripts/fernziel/global/roh/T_q5_s292.txt) | `4ff3ccb0…2a9be4` | `{1: 6119, 2: 2432, 3: 668, 4: 12, 5: 144}` | 2,716 |
| [`T_q5_s292_z6.txt`](../../../scripts/fernziel/global/roh/T_q5_s292_z6.txt) | `21af216f…16498d` | `{1: 6291, 2: 2076, 3: 864, 5: 144}` | 2,789 |

Die symmetrische Lösung hat je Bahn der Flächentypen ein Profil: Abstand 1 in `Z_6`: `{1: 477, 2: 52, 3: 72, 5: 24}`, Abstand 2: `{1: 357, 2: 244, 3: 24}`, Abstand 3: `{1: 429, 2: 100, 3: 96}`. Eine geschlossene Beschreibung habe ich nicht.

## 3. Was Lemma U fehlt

### 3.1 Vergleich mit Bruens Beweis

Für eine Blockiermenge `B` von `PG(2, q)` mit `|B| = q + 1 + e`, Geradenzahlen `u_Λ`:

- Standardgleichungen: `Σ_Λ (u_Λ − 1) = q + e(q+1)`, `Σ_Λ (u_Λ − 1)² = q² + qe + e²`.
- Zusatz: Enthält `B` keine Gerade, so `u_Λ ≤ e + 1` (ein Punkt `x ∈ Λ ∖ B`, die `q` übrigen Geraden durch `x` brauchen je einen Punkt).
- Zusammen: `q² + qe + e² ≤ e·(q + e(q+1))`, also `e² ≥ q`.

Lemma U (Nr. 185) ist die Rolle der Standardgleichungen für beliebige `T`: `Π ≥ (q−1)b + …` und `Π = ū·E` geben `ū ≥ 2q/σ − …`. Was fehlt, ist das Gegenstück zum Zusatz: eine obere Schranke für die Flächenbelegung in Abhängigkeit von `s`. In `PG(2, q)` zerlegen die Geraden durch `x` die Ebene; in `L` decken die Flächen durch einen Punkt nur einen verschwindenden Teil ab, und der Schluss gibt nur `|T| ≥ u + C(q+1, 2) − 1`.

### 3.2 Warum lokale Argumente Konstanten geben (Skizze)

Das Fenster verlangt nach Lemma U nur `φ_{εq} ≳ 2/σ`, einen festen positiven Anteil. Ein lokales Argument der Form „jede schwere Fläche erzwingt in ihrer Umgebung leichten Überschuss vom `κ`-fachen“ gibt `φ ≤ 1/(1+κ)` und damit `σ ≥ 2(1+κ)`. Für Z-T müsste `κ → ∞` gehen. Die bekannten Fälle:

- Volle Fläche in einer `A_2`-Ebene: Überschuss der Ebene `≥ 3(q−1)`, davon höchstens `2(q−1)` schwer (Kreuz). `κ = 1/2`, `σ ≥ 3`: das ist Satz 2 (Nr. 144).
- Voller `A_r`-Flach `Φ` und `j` außerhalb: in `Φ⁺` liegt quer zu `Φ` das `2(q−r)/r`-fache des inneren Überschusses, es kann aber wieder schwer sein (zweiter `A_r`-Flach durch einen `A_{r−1}`-Flach). Der leichte Rest hat Anteil `≈ 2/r²`. Für wachsendes `r` geht `κ → 0`.
- Parallele schwere Flächen: Sind die schweren Flächen einer Richtung zufallsartig verteilt, entsteht leichter Überschuss vom `σ/2`-fachen, also `φ ≤ 2/(σ+2) < 2/σ`. Eine Menge schwerer Flächen ohne Wurzelnachbarn (Dichte `≈ 2/q³` reicht greedy) entgeht dem. Wieder nur eine Konstante.

### 3.3 Lemma G3 (keine exakte Dichotomie) — C

**Behauptung.** Sei `q ≥ 3`, `T ⊆ L` Überdeckung mit `u_F ∈ {1, q}` für alle 2-Flächen. Dann `T = L`.

**Beweis.** Wegen `s > 0` (Nr. 78) gibt es volle Flächen. Für `x ∈ T` sei `G_x` der Graph auf `[q+1]` mit Kante `ij`, wenn die Fläche vom Typ `{i,j}` durch `x` voll ist.
1. `G_x` ist transitiv. Sind `ij` und `jk` Kanten, so liegen `x + a(e_i − e_j)` und `x + a(e_k − e_j)` für `a ≠ 0` auf einer gemeinsamen Fläche vom Typ `{i,k}`; die ist voll. Damit liegen alle Punkte der Ebene `x + W_{ijk}` mit `j`-Koordinate ungleich der von `x` in `T`. Jede Fläche vom Typ `{i,j}` durch einen übrigen Punkt der Ebene trägt dann `q − 1 ≥ 2` Punkte von `T`, ist also voll. Die Ebene liegt in `T`, und `ik` ist Kante.
2. Für eine Clique `B` von `G_x` liegt `x + W_B` in `T` (Induktion über `|B|` mit Schritt 1), und `B` ist an jedem Punkt des Flachs Clique.
3. Sei `B` maximale Clique an `x`, `|B| ≥ 2`. Ist `B = [q+1]`, so `T = L`. Sonst sei `j ∉ B`, `i, i′ ∈ B`, `Φ = x + W_B`, `Φ⁺ = x + W_{B ∪ j}`. `B` ist an jedem `z ∈ Φ` maximal (sonst wäre es an `x` nicht maximal). Die Flächen vom Typ `{i,j}` durch die Punkte von `Φ` sind also nicht voll, tragen genau einen Punkt, sind paarweise verschieden und zerlegen `Φ⁺`. Also `T ∩ Φ⁺ = Φ`. Eine Fläche vom Typ `{i,i′}` in einer anderen Nebenklasse von `W_B` in `Φ⁺` trifft `T` nicht. Widerspruch. ∎

Der Fall `{1, √q + 1}` kommt dagegen vor (Baer-Kegel, §2.2). Welche zweiwertigen Profile `{1, w}` es gibt, ist offen (O6).

### 3.4 Arithmetik

In der einzigen Klasse mit bekanntem Optimum (Kegel, Rang 4) hängt der Wert von den Teilkörpern ab: `(q−1)√q` für Quadrate, `(q²−1)/2` für Primzahlen. Die `L²`-Schranke Nr. 61 gibt für alle `q` denselben Wert `≈ q`. Ein Beweis von Z-T im vollen Rang, der bei Einschränkung auf Rang 4 den wahren Wert träfe, müsste Primzahlen und Quadrate unterscheiden. Z-T selbst verlangt nur `ω(b/q²)`, das ist in Rang 4 weit unter beiden Werten. Ob im vollen Rang Teilkörper mehr helfen als in Rang 4, ist offen. Dass der volle Rang überhaupt mehr erlaubt als Rang 4, zeigt `q = 5` (§2.6).

## 4. Satz G4 (Taubenschlag als Operatoridentität) — C

Für eine Partition `π` von `[q+1]` sei `W_π = ⟨e_i − e_j : i ∼_π j⟩` und `P_π f(x) = |W_π|^{-1} Σ_{w ∈ W_π} f(x + w)` für `f: L → ℂ`. `P_{0̂}` ist die Identität.

**Behauptung.** `Σ_π μ(0̂, π)·P_π = 0`, Summe über alle Partitionen, `μ` die Möbiusfunktion des Partitionsverbands.

**Beweis.** Die Charaktere von `L` sind `χ_a(y) = χ(a·y)` mit `a ∈ F_q^{q+1}/⟨1⟩`. `P_π χ_a = χ_a`, wenn `a` auf den Blöcken von `π` konstant ist, sonst 0. Mit `π_a` = Partition nach den Werten von `a`: `Σ_π μ(0̂,π) P_π χ_a = [π_a = 0̂]·χ_a`. `π_a = 0̂` hieße `a` injektiv auf `q+1` Stellen mit `q` Werten. ∎

**Folgerung.** `f = −Σ_{π ≠ 0̂} μ(0̂,π) P_π f`. Jedes `P_π` mit `π ≠ 0̂` faktorisiert über ein `P_{ij}`. Also ist `f` durch seine Flächensummen bestimmt, `T` durch die Funktionen `u_{ij}`. Die Zählung daraus (`T` ist durch seine höchstens `C(q+1,2)·s` Nicht-Einser-Flächen bestimmt) gibt im Fenster `log #T ≲ (σ/2)·b·q·log q`, schlechter als die triviale Zahl. Kein Nutzen bisher.

## 5. Offene Punkte

| Nr. | Frage | Stand | nächster Schritt |
|---|---|---|---|
| O1 | Rang 4, kurze Hülle: `min m` über alle `C ⊆ AG(3, q)` (nicht nur Kegel). Zwischen `√(q(q−1))` (Nr. 61) und `(q−1)(β(q)−q−1)` | `q = 3, 4`: Kegelwert optimal (Konzentration §4, `OPTIMAL`). `q = 5`: `28 ≤ … ≤ 37` in `\|C\|` | exakter Lauf `q = 5` mit Symmetriebrechung; Beweisversuch „optimales `C` ist Kegel“ (verwandt: `μ(q) = O(q)?` in `TQ-KORANG`) |
| O2 | Kegelklasse `c ≥ 4`: wie weit liegt das kleinste `e` unter dem Zylinderwert `q^{c−3}(β−q−1)`? | `q = 4`, `c = 4`: gar nicht (`OPTIMAL`). `q = 5`, `c = 5`: 73 statt 75. `c = 4` (`q = 5, 7`): nichts gefunden | Struktur der `Z_6`-Lösung bei `q = 5` verstehen; daraus eine Familie für alle `q`? Optimalität von 292 |
| O3 | Quotienten `c = 7` (Rang 8) | kleinste nicht erfasste Quotientenklasse | gehört zu `TQ-ZT` (Rang ≥ 8) |
| O4 | Gegenstück zu `u_max ≤ e + 1`: obere Schranke für den Anteil des Überschusses auf Flächen mit `u_F ≥ εq` | gleichwertig zu Z-T (Nr. 178, 185); kein Ansatz | — |
| O5 | Existenz von `P` mit `D(P) ∩ B = ∅` für jede kleine Blockiermenge `B` (insb. `q = s₀^h`, `h ≥ 3`) | gemessen `q = 8, 16, 27`; Zählargument scheitert knapp (`\|B\| > q + 1`) | disjunkte lineare Mengen |
| O6 | Welche zweiwertigen Profile `u_F ∈ {1, w}` kommen bei Überdeckungen vor? | `w = q` nein (G3), `w = √q + 1` ja (Baer) | — |
| O7 | (P1), (P2) aus Konzentration §5 | unverändert offen | — |

## 6. Richtungswechsel und Sackgassen

**Begründung.** Die Schubfach-Linie endet bei Lemma U; jede weitere lokale Stufe gibt eine Konstante (§3.2). Ich habe zuerst die Fourier-Seite auf der Stufe einzelner Koeffizienten versucht (§1.3) und bin bei Satz H gelandet. Der Abgleich mit dem Register hat dann gezeigt, dass die Quotientenfragen der Schubfach-Linie in der Z-T- und Korang-Linie schon beantwortet sind. Der zweite Wechsel zur Blockiermengen-Sicht kam aus der Regelmäßigkeit der Messwerte in Konzentration §4.

| Versuch | Ergebnis | Belegklasse |
|---|---|---|
| Supremumsnorm der Fourierkoeffizienten + Parseval | ist Nr. 61; voller Rang nur `s ≥ √b` | C |
| Faktorielle Momente der Kollisionszahl im Spektrum | dieselbe Hierarchie wie Satz T (Nr. 101), keine neue Bedingung | Skizze |
| Zweites Moment paralleler schwerer Flächen | nur Konstante (§3.2) | Skizze |
| Exakte Dichotomie `{1, q}` | unmöglich (G3); robuste Form ist Satz 2 mit Konstante 3 | C |
| Entropie über Flächenzahlen (G4), Loomis–Whitney | schlechter als trivial | Skizze |
| Zwei Hyperebenen ausdünnen | starr: jeder Punkt von `ker f ∖ ker g` ist einziger Treffer seiner `g`-Kollisionsfläche | C |
| Kegel im vollen Rang | `q = 4`: Optimum 24, kein Gewinn. `q = 5`: 292 statt 300, kein Weg ins Fenster (`σ = 11,68`) | Messung |
| Geraden-Ansatz `G_c` durch eine Achse | unmöglich, sobald etwas entfernt wird (`ψ(c)` müsste alle Richtungen meiden) | Skizze |

## 7. Läufe und Reproduktion

| Feld | `GLOBAL-LAUF1` | `GLOBAL-LAUF2` | `GLOBAL-LAUF3` |
|---|---|---|---|
| Datum / Phase | 15.12.2026, Fernziel R3/R4 `t = q` | 15.12.2026 | 15.12.2026 |
| Zielzelle | keine CA-Zelle; Überdeckungen `T` der linearen Hülle `L ⊂ F_q^{q+1}`, Quotientenrang 4 | wie links; dazu Kegelklasse `c = 4, 5` | volles Problem `q = 5` (`c = 5`); `q = 7`, `c = 5` |
| Modus / Algorithmus | explizite Konstruktion ([`kegel.py`](../../../scripts/fernziel/global/kegel.py)) mit drei Prüfungen: `B` blockiert, `D(P) ∩ B = ∅`, Kegel trifft alle `D`-Geraden; `--hebe`: alle 2-Flächen in `L` | CP-SAT (OR-Tools 9.15.6755, Python 3.13): [`kreuz.py`](../../../scripts/fernziel/global/kreuz.py) (max `k`), [`kegel_opt.py`](../../../scripts/fernziel/global/kegel_opt.py) (min `\|B\|`); jedes Ergebnis brute-force geprüft | `kegel_opt.py` mit `--sym`; Prüfung [`pruefe_voll.py`](../../../scripts/fernziel/global/pruefe_voll.py), [`profil.py`](../../../scripts/fernziel/global/profil.py), `verifiers/ca_verify`, `verifiers/verify_independent.py`; `voll.py` mit Startlösung |
| Parameter / Seed | `q = 3…27`, Arten `dreieck`, `baer`, `spur:s₀`; Zufallssuche für `spur` Saat 1 | `random_seed = 1`; Zeitlimits 60–900 s; 2 Threads (`q = 4`, `c = 4`: 4) | `random_seed = 1`; 600 s; 2 bzw. 4 Threads |
| Hardware | Intel Xeon 2,30 GHz, 4 Kerne, 1 Thread | dieselbe; je zwei Läufe nebeneinander | dieselbe |
| Zeitbudget / Laufzeit | 7 s | Summe der Zeitlimits rund 50 min, Wanduhr rund 35 min | rund 30 min |
| Durchsatz | entfällt (keine lokale Suche) | entfällt (CP-SAT) | entfällt (CP-SAT) |
| Bestwert | `m = 4, 6, 12, 24, 28, 24, 60, 84, 60, 120, 234` für `q = 3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27`; in `L`: `s = 4, 24, 300` (`q = 3, 4, 5`) | Ansatz: `k = q+1−N` (`OPTIMAL`, `q ≤ 9`); `q = 4` voll: `\|B\| = 29` `OPTIMAL`; `q = 5` voll: `\|B\| = 229`, `s = 292` | `s = 292` mit `Z_6`-Symmetrie; `voll.py`: 292, keine Verbesserung |
| Belegart | Konstruktion, unabhängig geprüft | Messung; `OPTIMAL` nur wo angegeben | Messung; `T` (`q = 5`) mit eigenem Skript und beiden Repo-Verifiern geprüft (`T ⊂ L`, `CA(917; 4, 6, 5)`); kein CA-Rekord, daher keine Ablage in `results/` |

```
cd scripts/fernziel/global
./lauf1.sh        # 7 s, deterministisch
./lauf2.sh        # CP-SAT, Zeitlimits im Skript
./lauf3.sh        # CP-SAT und Prüfung der q = 5-Lösungen
sha256sum -c roh/SHA256SUMS
python3 pruefe_voll.py 5 roh/kegelopt_q5_c5_einheit.txt roh/T_q5_s292.txt   # s = 292, SHA-256 4ff3ccb0…
```

`lauf1.sh` ist deterministisch (gleiche Ausgabe bei Wiederholung). CP-SAT mit Zeitlimit ist es nicht: `sha256sum -c` gilt für die abgelegten Dateien, ein neuer Lauf überschreibt sie. Die Prüfung der Lösung `q = 5` aus der abgelegten Rohdatei ist deterministisch. Die Rohausgaben in [`roh/`](../../../scripts/fernziel/global/roh/) sind die Belege. Vorversuche mit `kreuz.py` für `q = 11, 13` (240 s, nicht auskonvergiert, nicht abgelegt) sind nicht Teil der Messung.

## 8. Nicht geprüft

- Alle Aussagen der Klasse C sind nicht gegengelesen.
- Für `s = 292` (`q = 5`) gibt es keinen Optimalitätsbeweis, weder in der Kegelklasse noch allgemein. Der Lauf ohne Kegelannahme (600 s) hat nur keine Verbesserung gefunden.
- Die Literaturwerte `β(q)` (Bruen, Blokhuis) habe ich wie im Register zitiert übernommen, nicht neu nachgelesen. `kegel_opt.py` bestätigt `β = 6, 7, 9` für `q = 3, 4, 5` (`OPTIMAL`) nur relativ zu `P = kubik`; für `q = 7` endet der abgelegte Lauf (60 s) bei 12 ohne Optimalitätsbeweis.
- Ob die Übertragung von Bau Korang 4 auf `q+1` Spalten schon irgendwo im Repo steht, habe ich nur per Suche nach „Baer“, „Bruen“, „Blokhuis“, „Kegel“ in `docs/fernziel` und im Register geprüft.
- Die Zeile `c = 6` in §1.2 stützt sich auf Nr. 96 laut Register; das Dokument dazu habe ich nicht gelesen.
