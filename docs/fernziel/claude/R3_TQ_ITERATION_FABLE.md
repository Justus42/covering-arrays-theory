> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 08.12.2026, 18:29
> - Batch: Auftrag claude:msgbatch_01NTMKv9f42JKoWU9Ru7KxqR, abgegeben 08.12.2026, 18:04, fertig 08.12.2026, 18:08
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 118.183 · Ausgabe 16.472 (davon Denken 8.033)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,80 US-$ (Eingabe 118.183 × 4 $/M, Ausgabe inkl. Denken 16.472 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 118.165 Tokens (Ursprung: Eingabe 54.165, Ausgabe 64.000), gemeldet 118.183
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: medium (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# R3_TQ_ITERATION_FABLE.md — Iteriert die Fünf-Schnitt-Obstruktion bis zur Ordnung? (`t = q`)

**Arbeitsstand:** ein Durchgang, zur unabhängigen Gegenlese. Keine Repo-Änderung, keine Literaturrecherche, kein Bezug auf Auftrag D. Es wurde kein Code ausgeführt; alle Rechnungen sind Handrechnungen und als solche gekennzeichnet.

## 0. Ergebnis

- **Antwort: Nein, mit einem benannten Vorbehalt.** M3+ mit Kopplung der Kennzahlen `(m_F, a_F, b_F)` trägt die Ordnung nicht.
- **Zeuge:** ein explizites Konto aus einem einzigen aktiven Profil, dem „Dreibein“ `D_q`, mit `ρ(D_q) = 3(q+1)/(2q) → 3/2` und `d = (4 + o(1)) q^{q−2}`.
- **Reichweite:** `q` ungerade Primzahlpotenz, `q ≥ 13`.
- **Bewiesen:** Flächentreue des Kontos sowie F1/F2 in allen 4- und 5-Schnitten.
- **Vorbehalt:** Die M3-Zählbedingungen (K4a, Anschlusskonto, Positivität) stützen sich auf A2 §1.1–§1.3. Die M3-Definition selbst (§4.1/R9) liegt nicht in meiner Lesebasis.
- **Keine Konstruktion:** Das Konto ist keine echte Menge. Es ist schon in einem einzigen 4-Schnitt nicht punktrealisierbar (Lemma N5).
- **Folge für die Methode:** Mit M3+ in der Fassung von B2 §1 ist kein Leitkoeffizient über 4 beweisbar. Eine Verschärfung, die die Projektionsmengen statt ihrer Größen koppelt, schließt den Zeugen aus.
- **Nebenergebnisse:** eine Stufenstruktur der lokalen Profile (§1) und eine echte lochfreie Menge mit `ρ̄ → 3 − 4/9` bei großem `d` (§2).

Bezeichnungen wie in der Lesebasis: `n = q+2`, `B = q^q`, `J = C(n,2)`, `M = B/q`.

## 1. Teilfrage 1: Stufenstruktur

### St1. Zerlegung nach Klasseneffizienzen

**Status: Beweis.** Für einen lochfreien Schnitt `S` mit `k ≥ 1` und Ebenenklasse `i` setze

`e_i(S) = Σ_{F in Klasse i} (a_F b_F − m_F) / (qk)`.

- Es gilt `0 ≤ e_i ≤ 1`, weil `a_F b_F − m_F ≤ q(m_F − 1)` (A2 §1.1, `Z_F ≥ 0`) und `Σ_F (m_F − 1) = k`.
- Gleichheit `Z_F = 0` gilt genau für Singletons und volle Permutationsflächen (`m = a = b = q`).
- Aus `X_S = qk(e_1 + e_2 + e_3)` folgt

`ρ(S) = 3 − (e_1 + e_2 + e_3) + (3q/n) · T_S/(qk)`.

- Eine partielle Permutation der Größe `m` hat Einzeleffizienz `m/q`. Effizient ist eine Klasse also nur, wenn ihr Überschuss in fast vollen Permutationsflächen liegt.

### St2. Hüllkurve

**Status: Beweis (aus L1 und L4 von A2; Fehlerterme grob).** Wegen `T ≥ 0` ist `ρ(S) ≥ 3 − X_S/(qk)`. Daraus:

- **Kleines `k`:** L1 gibt `ρ ≥ 3 − 3(k+1)/q`.
- **`k < q`:** L4 mit `L = ⌈q^{2/3}⌉` und `h ≤ k+1` gibt `ρ ≥ 2 − k/q − 1/k − O(q^{−1/3})`.
- **`q ≤ k ≤ q²`:** L4 mit `L = ⌈(qk)^{1/3}⌉` und `h = q` gibt `ρ ≥ 2 − q/k − 8(k/q²)^{1/3} − 3/q`.
- **Alle `k`:** L2 gibt nur `ρ ≥ 3/2 − 3q/(2k) − 6/n`.

Mit `κ = k/q` ist die Hüllkurve also `max(3 − 3κ, 2 − κ)` für `κ ≤ 1` und `2 − 1/κ` für `1 ≤ κ`, solange `k = o(q²)`.

Prüfung an den Zeugen (Handabgleich mit A2 §3):

| Profil | `k` | Hüllkurve | `ρ` | verboten? |
|---|---|---|---|---|
| `S_2`, `S_3(q)` | `≈ q` | `≈ 1` | `≈ 1` | nein, scharf |
| `S_1`, Muster (6) | `q − 1` | `≈ 1` | `≈ 2` | nein |
| K2 | `q² − q` | außerhalb `k = o(q²)`; L2 gibt `3/2` | `→ 3` | nein |
| `S_0` | `0` | nicht normiert | – | nein |

### St3. Stufenlemma bei `λ = 2 − ε`

**Status: Beweis für `k ≤ δ(ε) q²`, Fehlerkonstanten nicht optimiert.** Sei `ρ(S) ≤ 2 − ε` und `k ≤ δq²` mit `8δ^{1/3} ≤ ε/4`, `q` groß. Dann gilt:

1. `(1+ε)q/3 − O(q^{2/3}) ≤ k ≤ 2q/ε`.
2. `e_1 + e_2 + e_3 ≥ 1 + ε`. Wegen `e_i ≤ 1` haben mindestens zwei Klassen `e_i ≥ ε/2`.
3. In jeder solchen Klasse tragen „fette“ Ebenen mit `min(a_F, b_F) ≥ εq/8` mindestens `εqk/4` zu `X_S` bei.
   - Begründung: Ebenen mit `min(a,b) < εq/8` liefern höchstens `(εq/8) Σ m_F ≤ (εq/8)(k+q)`.
   - Pro Klasse gibt es höchstens `8(k+q)/(εq) = O(ε^{−2})` fette Ebenen.

Unterschied zu S1: Die Projektionen der fetten Ebenen zweier Klassen auf die dritte Achse müssen sich bei kleinem `ε` nicht überlappen. Eine erzwungene L-Rolle (viele Zweierflächen) gibt es auf dieser Stufe deshalb nicht.

### St4. Der neue Typ: das Dreibein

**Status: Beweis (vollständige Handzählung).** Sei `q = 2h+1 ≥ 5` und

`D_q = {(0,b,b) : 1 ≤ b ≤ h} ∪ {(a,0,a+h) : 1 ≤ a ≤ h} ∪ {(a,a,0) : h < a ≤ 2h}`.

- **Größe:** `|D_q| = 3h`, also `k = h − 1 = (q−3)/2`.
- **Lochfreiheit:** Jede Ebene `x = c`, `y = c`, `z = c` mit `c ≠ 0` enthält genau einen Punkt.
- **Schwere Ebenen:** Die drei Ebenen `x = 0`, `y = 0`, `z = 0` enthalten je `h` Punkte in Permutationslage, also `(m,a,b) = (h,h,h)`.
- **Größenprofil:** in jeder Klasse `(h, 1^{q−1})`, also `h_j = 1` in allen drei Richtungen.
- **Kreuzungen:** `X = 3h(h−1) = 3k(k+1)` (Gleichheit in L1), `Z = 3k(h+1)`.
- **Dreifachanschlüsse:** `T = 0`. Fallunterscheidung nach `x = 0`, `1 ≤ x ≤ h`, `x > h`: Die drei Projektionsbedingungen erzwingen jeweils `w ∈ D_q`.
- **Geraden:** keine wiederholten, also `ℓ = 3k`, `r = 0`.
- **Quote:** `ρ(D_q) = 3(h+1)/q = 3(q+1)/(2q)`.

Das Dreibein liegt auf der Hüllkurve bei `κ = 1/2`. St3.2 erfüllt es mit drei Klassen der Effizienz etwa `1/2`.

### St5. Typenliste und Fortpflanzung

**Status: Skizze; die Liste ist nicht als vollständig bewiesen.**

| Typ | Beispiele | `ρ` | `h_j` je Klasse | Fortpflanzung in M3+ |
|---|---|---|---|---|
| II: zwei effiziente Klassen, `k ≈ q` | `S_2`, `S_3(q)` | `≈ 1` | `(1, 1, ≈q)` | erzwungen (F3/F4, G1/G2); Fünf-Schnitt-Widerspruch |
| I: eine effiziente Klasse | `S_1`, (6), „Permutation × `[q]`“, „Permutationsebene + Querlinie“ | `2` | gemischt | in echten Mengen mit großem `d` anordenbar (§2) |
| III: drei halbe Klassen | `D_q` | `3/2` | `(1, 1, 1)` | **keine**; anordenbar mit einem aktiven Knoten je Klasse (§3) |
| 0 | K2, Vollprofil | `→ 3` | voll | – |

Der entscheidende Punkt: Die Produktuntergrenze F4 lebt von `h_j ≈ q` in der L-Richtung. Bei `h = (1,1,1)` liefert F1 nur „ein aktiver Nachbar je Klasse“, und das Produktlemma wird leer.

**Offen:** ob im dichten Bereich `δq² ≤ k ≤ 3q²` stets `ρ ≥ 2 − o(1)` gilt. L2 gibt dort nur `3/2`. Vermutung: `W_S ≤ (1 + o(1)) q|S|`.

## 2. Echte Menge mit `ρ̄ < 3` bei großem `d`

**Status: Beweis (Handrechnung), für Primzahlpotenzen `q`.** Diese Menge ist kein Konto unter (Nein), denn `d` ist von der Ordnung `B`.

**Konstruktion.** Sei `n = m + r` mit `m ≥ 3` und `2 ≤ r ≤ q+1`. Sei `f = x_1 + … + x_m` über `F_q` und `C' ⊂ [q]^r` ein MDS-Code der Größe `q^{r−2}` mit Abstand 3. Setze

`A = {f = 0} ∪ ([q]^m × C')`.

**Lochfreiheit.** Jede 2-Fläche mit einer freien Achse in `{1,…,m}` trifft `{f = 0}`. Jede mit beiden freien Achsen im Rest trifft `[q]^m × C'`.

**Größe.** `d = q^{n−1} − q^{n−3}`, also mittlerer Überschuss `q² − 1` je 3-Schnitt.

**Schnitte nach der Zahl `a` freier Achsen im ersten Block:**

- **`a = 3`:** Lateinisches Quadrat (`ρ = 3q/n`) oder mit Anteil `q^{−2}` das Vollprofil (`ρ = 3`).
- **`a = 2`:** Mit Anteil `1 − 1/q` ist `S = {x+y = c} × [q]`. Dann `k = q² − q`, `X = qk`, `T = 0`, `ρ = 2`. Sonst kommt eine volle Ebene hinzu, und `ρ → 3`.
- **`a = 1`:** volle Ebene und Querlinie; `ρ = 3 − 2(q−1)/(q(q+1))`.
- **`a = 0`:** neutral oder mit Anteil `1/q` voll.

**Mittelwert.** Mit `m ≈ 2n/3` tragen die Schnitte mit `ρ = 2` asymptotisch den Anteil `3α²(1−α) = 4/9`. Also `ρ̄ → 3 − 4/9`.

**Folgerung (Beweis).** Die `d`-freie Fassung von (Ja) ist bereits für echte Mengen falsch. Jede Iteration müsste kleines `d` oder dünne Aktivität benutzen; B3 tut das nicht.

**Kein Widerspruch zu K4a.** Hier ist `γ → 1`. Die Lücke `γ > ρ̄/3` entsteht aus Außenpunkten mit `3 ≤ j < n` belegten Richtungen: `G` zählt `C(j−1,2)`, die Schnittsumme nur `(j/n) C(j−1,2)`.

## 3. Teilfrage 2: das Dreibein-Konto

### N1. Definition

**Status: Definition.** Sei `q ≥ 13` eine ungerade Primzahlpotenz.

- **Zentren:** `𝒞 ⊂ [q]^n` mit paarweisem Hamming-Abstand mindestens 4 und `|𝒞| = a_*` (siehe N3).
  - Existenz: Der erweiterte Reed–Solomon-Code `[q+1, q−2, 4]`, um eine Nullkoordinate verlängert, hat `q^{q−2}` Wörter. Jede Teilmenge ist zulässig.
- **Aktive Schnitte:** genau die 3-Schnitte, die ein Zentrum `c` enthalten. Wegen Abstand 4 ist es eindeutig.
- **Profil eines aktiven Schnitts:** eine Kopie von `D_q`, deren drei schwere Ebenen `x_i = c_i` sind, bei beliebiger Achsenpermutation. Die übrigen Werte sind beliebig umbenannt.
- **Alle anderen Schnitte:** `S_0`.

### N2. Flächentreue

**Status: Beweis.** Sei `F` eine 2-Fläche.

- **`F` enthält ein Zentrum `c`.** Dann enthalten alle `q` Schnitte durch `F` dieses `c` und sind aktiv. `F` ist in jedem die schwere Ebene `x_l = c_l`. Kennzahl überall `(h,h,h)`.
- **`F` enthält kein Zentrum.** In einem aktiven Schnitt mit Zentrum `c' ∉ F` ist `F` eine Ebene `x_l = w_l ≠ c'_l`, also ein Singleton. In neutralen Schnitten ebenso. Kennzahl überall `(1,1,1)`.

Weil die Kennzahl `(h,h)` symmetrisch ist, spielt die Achsenreihenfolge keine Rolle.

### N3. Konten

**Status: Beweis relativ zu A2 §1.1–§1.3 (reine Konstruktion für `ρ(S) ≤ 3 − ε`); Zahlenwerte Handrechnung, nicht maschinell ausgeführt.**

- **Rollen:** Je Dreierorientierung werden die sechs Achsenpermutationen gleich oft verwendet (`b = 6`, `D_0 = 6k`).
- **Lokale Summen nach A1** mit `x = 18hk`, `z = 18k(h+1)`, `t = 0`, `l = 18k`:
  - `E = 0`, `U_3 = G = 0`, `R = 0`, `P_1 = nd`
  - `X = 3hJd/q·(q/ (3h))`-frei geschrieben: `X = J·m·x/3`, `Z = J·m·z/3`
- **Nenner nach A3:**

`F = qJ(1 − (q+1)/(2q)) + q + 1 − qn = (q³ − 2q² − 5q + 2)/4`.

- **Rundung:** `m = ⌈(q−1)B/(6kF)⌉`, `d = 6km`, `a_* = 6m`, `V_0 = Fd − (q−1)B ∈ [0, 6kF)`.
- **Größe:** `d = (4 + o(1)) q^{q−2}`.
- **Platz für die Zentren:** `a_* ≈ 8(q−1)q^q / ((q³ − 2q² − 5q + 2)(q−3)) ≤ q^{q−2}` für `q ≥ 13`.
  - Von Hand geprüft bei `q = 13` und `q = 16`. Bei `q = 11` ist die Bedingung verletzt.
- **Positivität von `V_1`:** nach A2 §1.3 für große `q`. Für konkrete `q` nicht ausgerechnet.
- **Defizitquote nach A4:** `γ = ρ̄/3 + 2/(q+1) → 1/2`.

### N4. F1/F2 in 4- und 5-Schnitten

**Status: Beweis.**

- **4-Schnitt `W` mit `z` Zentren.** Je zwei Zentren unterscheiden sich in allen vier freien Koordinaten.
  - Jede Klasse hat genau `z` aktive Knoten: die Werte `c_i` der Zentren.
  - Jeder aktive Knoten hat `k = h − 1`. Also ist `K(W) = z(h−1)` in allen vier Klassen.
  - Für jedes Klassenpaar ist `Σ_{u,v} (m_{F_ij(u,v)} − 1) = z(h−1)`: genau `z` schwere Flächen. Das ist F2.
  - Die Kanten bilden `z` disjunkte `K_4`.
  - F1: `h_j = 1 ≤ A_j(W) = z`.
  - Für `z = 0` ist alles neutral.
- **5-Schnitt mit `z_5` Zentren.** In jeder der zehn Dreierorientierungen liegt jedes Zentrum in genau einem Schnitt. Also `K_5 = z_5(h−1)` in allen zehn.
- **Global:** `Σ_S k = a_*(h−1) = d` je Orientierung.

### N5. Das Konto ist keine echte Menge

**Status: Beweis.** Gäbe es `A` mit diesen lokalen Punktmengen, so betrachte einen 4-Schnitt durch ein Zentrum, o.B.d.A. `0`, mit Achsen 1 bis 4.

- Sei `D_{1j} ⊂ [q]∖{0}` die Projektion der schweren Fläche `{1,j}` auf Achse 1.
- Im 3-Schnitt mit freien Achsen `{1,j,l}` muss jede Ebene `x_1 = a ≠ 0` genau einen Punkt tragen. Also `D_{1j} ⊔ D_{1l} = [q]∖{0}`.
- Für `{j,l} = {2,3}, {2,4}, {3,4}` wären drei Mengen paarweise komplementär. Das ist unmöglich.

**Folgerung (Beweis):** Koppelt man statt `(a_F, b_F)` die Projektionsmengen jeder gemeinsamen Fläche, ist das Dreibein-Konto schon im 4-Schnitt ausgeschlossen. Echte Mengen erfüllen diese Kopplung tautologisch, auch K2 und `C_lin`.

### N6. Verträglichkeit mit B3 und B2

**Status: Beweis (Abgleich).**

- Alle aktiven Schnitte sind „schlecht“ im Sinn von G0. G3 gilt mit `b_5 = 10 K_5`, G5 mit Quote 1.
- C2 verlangt `d ≥ (3 + 10^{−18}) q^{q−2}`; das Konto hat `≈ 4 q^{q−2}`.
- F3–F5 setzen reine `S_0`/`S_2`-Familien voraus und sind nicht berührt.
- Die allgemeine Schranke `γ ≥ ρ_q/3` ist erfüllt.

### N7. Folgerung für die Methode

**Status: Beweis relativ zu N3.** M3+ mit Größenkopplung kann höchstens `Δ ≥ (2/(1 − 1/2) + o(1)) q^{q−2} = (4 + o(1)) q^{q−2}` liefern, längs ungerader Primzahlpotenzen. Also `λ* ≤ 3/2`.

**Vermutung:** Dasselbe gilt für alle `q`. Für ungerade Nicht-Primzahlpotenzen fehlt nur ein Code mit Abstand 4 und etwa `8q^{q−3}` Wörtern. Für gerade `q` fehlt eine Dreibein-Variante.

## 4. Prüfpflicht und Ansatzstellen für den Prüfer

- **Lokale Lemmata (St1–St3):** verbieten `S_0`, `S_1`, `S_2`, `S_3(q)`, Muster (6) und K2 nicht (Tabelle in St2).
- **M3+-Aussagen an echten Mengen:** §2 ist selbst eine echte Menge. N5 verwendet nur eine Kopplung, die für K2 und `C_lin` trivial gilt.
- **F2 für das Konto:** N4.

Ansatzstellen, nach Gewicht geordnet:

1. **N3, der eigentliche Vorbehalt.** Enthält M3 (§4.1/R9, nicht in meiner Lesebasis) Bedingungen über die Zählidentitäten A1–A3 hinaus? Etwa eine Positions- oder Wertsymmetrisierung, die mit festen Zentren kollidiert? Wenn ja, ist „Nein“ auf „Teilweise“ zurückzustufen.
2. **St4 maschinell nachzählen:** `T(D_q) = 0`, `X`, `Z`, Lochfreiheit.
3. **N3 für konkrete `q` exakt ausrechnen:** `a_* ≤ q^{q−2}` und `V_1 ≥ 0`.
4. **N2:** der Fall eines aktiven Schnitts, dessen Zentrum nicht in `F` liegt.
5. **§2:** die vier Schnitttypen und der Anteil `4/9`.

## 5. Fehlender Schritt

**Status: Vermutung.** Mit Kopplung der Projektionsmengen (oder exakter Punktkopplung) fällt Typ III weg. Offen ist dann, ob Typ I bei `d = O(q^{q−2})` eine Fortpflanzung wie in G1/G2 erzwingt; §2 zeigt, dass das ohne Dichteannahme nicht geht.

**Nein:** M3+ mit Kennzahlenkopplung hat die eigene Grenze `λ* ≤ 3/2` (Dreibein-Konto mit `ρ̄ = 3(q+1)/(2q)` und `d ≈ 4 q^{q−2}`, `q` ungerade Primzahlpotenz `≥ 13`, Leitkoeffizient der Methode höchstens 4); der Vorbehalt ist die Gegenprüfung der M3-Zählbedingungen in N3, und das Konto ist keine echte Menge.
