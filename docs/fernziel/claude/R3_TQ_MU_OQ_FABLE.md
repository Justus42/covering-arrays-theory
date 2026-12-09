> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 22:10
> - Batch: Auftrag claude:msgbatch_011TqMcgEHRYwYwJ3ptJ1fBw, abgegeben 09.12.2026, 21:40, fertig 09.12.2026, 21:53
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 84.781 · Ausgabe 100.999 (davon Denken 91.006)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,36 US-$ (Eingabe 84.781 × 4 $/M, Ausgabe inkl. Denken 100.999 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# `μ(q) = o(q)`? Teilfrage 1 bewiesen; Teilfrage 2: Abbruch mit Starrheitssatz für alle `Λ`

**Kurzfassung.**
- **Teilfrage 1 (Beweis).** Eine Schwellen-Bilanz liefert: `m_F ≤ C` überall ⇒ `δ₄ ≥ (2/(C−2) − o(1))·q` für `C ≥ 3` und `δ₄ ≥ q²(q−1)/(2q+3)` für `C = 2`. Das ist stärker als das erwartete `2/C` und bei `q = 3` scharf (FB1).
- **Korrektur der Erwartung.** `δ₄ = o(q)` erzwingt Haufen in mindestens `(1−o(1))·q³/δ²` Orientierungen. Das sind `Ω(q²)` nur für `δ = O(√q)`, sonst lediglich `ω(q)`.
- **Teilfrage 2: weder `μ(q) ≥ c·q` noch eine Realisierung.** Bewiesen ist: Hat jede Orientierung genau einen Haufen, so gehen alle Haufen durch einen Punkt, und zwar für jedes `Λ` vom Rang 4, ohne allgemeine Lage. Die Existenz ist dann äquivalent zu einem Paar `(S, R)` mit genau benannten Bedingungen.
- **Wo es hängt.** Für zwei oder mehr Haufen je Orientierung fehlt ein Konzentrationsschritt. Für einen Haufen fehlt Ausschluss oder Bau der Restmenge `R`.
- Alles ist von Hand hergeleitet, nichts gerechnet.

## 0. Rahmen

Bezeichnungen wie in K4L: `|W| = q² + δ`, `J = C(q+2, 2)`, `E₁ = Σ e_i`, `B′ = Σ_{x∉W} C(h(x)−1, 2) ≥ 0`, `A = q²(q−1) + (q²+q−1)δ`. Alle Spaltenpaare sind unabhängig. Zusätzlich `m* = min(q, max_F m_F)`; es gilt stets `m* ≤ δ + 1`.

**Allgemeine Lage (Literatur, aus dem Gedächtnis zitiert).** Der größte Bogen in `PG(3,q)` hat `q+1` Punkte für `q ≥ 4`:
- `q` ungerade: B. Segre, *Curve razionali normali e k-archi negli spazi finiti*, 1955.
- `q` gerade: L. R. A. Casse, *A solution to Beniamino Segre's "Problem I_{r,q}" for q even*, 1969.

Für `q ≥ 4` enthält jedes `Λ` also eine komplanare Vierergruppe. Der Starrheitssatz in 2.2 braucht die allgemeine Lage nicht.

## 1. Teilfrage 1: Übersetzung

### 1.1 Satz Ü (Schwellen-Bilanz) — Status: Beweis

Für jede ganze Zahl `1 ≤ L ≤ q` sei `R_L = Σ_{i<j} Σ_{F: m_F > L} (m_F − 1)`. Dann gilt

> **`q²(q−1) + (q²+q−1)δ + E₁ + B′ ≤ L·J·δ + (m* − L)·R_L`.**

**Beweis.**
1. Aus K4′, Schritte 1–2 (abgenommen): `Σ_{i<j} Σ_F (a_F b_F − m_F) = Σ_{x∉W} C(h,2) = A − qE₁ + B′`.
2. Lokale Ungleichung. Mit `u = m − a`, `v = m − b` und `κ(m) = L` für `m ≤ L`, `κ(m) = min(m, q)` für `m > L` gilt `ab − m ≤ κ(m)(m−1) − (u+v)`.
   - `m ≤ q`: K4′, Schritt 3 gibt `ab ≤ m² − (u+v)`, also `ab − m ≤ m(m−1) − (u+v)`, und `m ≤ κ(m)`.
   - `m > q`: Dann `a, b ≤ q`. Die Differenz der beiden Seiten ist `q(m−1) − m + 1 − (a−1)(b−1) ≥ (q−1)(m−1) − (q−1)² = (q−1)(m−q) ≥ 0`.
3. Summiert: `Σ_F u = e_i` für jedes `j`, und jedes `e_i` tritt `q+1`-mal auf. Also `Σ (ab − m) ≤ Σ κ(m_F)(m_F−1) − (q+1)E₁`.
4. Für `m ≤ L` ist `κ = L`. Für `m > L` ist `κ ≤ m*`, also `κ(m)(m−1) ≤ L(m−1) + (m*−L)(m−1)`. Mit `Σ_F (m_F−1) = δ` je Paar folgt `Σ κ(m_F)(m_F−1) ≤ LJδ + (m*−L)R_L`.
5. Schritte 1, 3, 4 zusammen ergeben die Behauptung. ∎

### 1.2 Folgerungen — Status: Beweis

**Ü2 (flach).** Gilt `m_F ≤ C` für alle Nebenklassen aller Orientierungen (`2 ≤ C ≤ q`), so setze `L = C`, also `R_L = 0`:

> `δ ≥ 2q²(q−1) / [(C−2)q² + (3C−2)q + 2C + 2]`.

- `C = 2`: `δ ≥ q²(q−1)/(2q+3)`, also Ordnung `q²/2`.
- `C ≥ 3` fest: `δ ≥ (2/(C−2) − o(1))·q`.
- `C = C(q)` beliebig: `δ·(C−2) ≥ (2−o(1))·q`.
- `C = 1` ist unmöglich.

Der Nenner ist `2(CJ − q² − q + 1)`. Der Gewinn gegenüber `2/C` kommt aus dem Term `(q²+q−1)δ + E₁` links, den K4′ gegenüber H1 behält.

**Ü3 (wenige Orientierungen).** Sei `s_L` die Zahl der Paare `i<j`, deren Orientierung eine Nebenklasse mit `m_F > L` hat. Dann `R_L ≤ s_L·δ`, also für `L < m*`:

> `s_L ≥ [q²(q−1) + (q²+q−1−LJ)δ] / [δ·(m* − L)]`.

- Mit `L = 2` und `m* ≤ δ+1` (für `2 ≤ δ < q`): `s₂ ≥ [q²(q−1) − (2q+3)δ] / [δ(δ−1)]`.
- Für `δ = o(q)` heißt das `s₂ ≥ (1−o(1))·q³/δ²`.
- Dasselbe gilt mit Faktor `½` für jede Schwelle `L ≤ q/δ`.
- Schwere Nebenklassen in nur `s` Orientierungen erzwingen umgekehrt `δ(δ−1) ≥ (1−o(1))·q³/s`, sofern `δ = o(q)`.

**Ü4 (mittlerer größter Haufen).** Je Orientierung ist `Σ_F κ(m_F)(m_F−1) ≤ min(q, m^max_{ij})·δ`. Also

> `Σ_{i<j} (min(q, m^max_{ij}) − 1) ≥ q²(q−1)/δ + (q²−q−4)/2`.

Der Mittelwert über die `J` Orientierungen ist damit mindestens `[2q²(q−1)/δ + q² − q − 4]/(q²+3q+2) = (2−o(1))q/δ + 1 − o(1)`. Das ist die richtige Fassung des widerlegten Mittelwertsatzes aus K4L §2.1: Es mittelt den größten Haufen, nicht `‖μ_{ij}‖²`.

### 1.3 Einordnung und Prüfwerte

- **Erwartung „`2/C`“:** richtig, aber nicht scharf; es gilt `2/(C−2)`.
- **Erwartung „`δ₄ = o(q)` braucht Haufen in `Ω(q²)` Orientierungen“:** In dieser Form nicht ableitbar. Die wörtliche Übersetzung von (6) lautet `δ ≤ K ⇒ s ≥ q²/K` und ist leer, weil `δ ≥ √(2q)`. Richtig ist `s₂ ≥ (1−o(1))q³/δ²`: für `δ ≤ K√q` sind es `q²/K²` Orientierungen, für `δ = q^α` nur `q^{3−2α}`.
- **Prüfwerte (von Hand):**
  - `q = 3`, FB1 (`δ = 2`, alle `m_F ≤ 2`): Ü2 gibt `18/9 = 2`, scharf. Ü4 gibt Summe `≥ 10 = J`, scharf.
  - `q = 3`, FA mit `m_F ≤ 2` (`δ = 3`): Schranke 2, verträglich.
  - `q = 4`, Bau (`m_F ≤ 3`, `δ = 6`): `96/52`, also `δ ≥ 2`, verträglich.
  - `q = 5`, W34 (`m_F ≤ 4`, `δ = 9`): `200/110`, also `δ ≥ 2`, verträglich.
  - `q = 9`, Bau (`m_F ≤ 4`, `δ = 24`): `1296/262`, also `δ ≥ 5`, verträglich.
  - FD-Werte in `korang4_ilp_2.csv`: Ü2 bis Ü4 sind bedingt und liegen unbedingt nie über K4′; kein Konflikt.
- **Beliebige Arrays (Skizze, nicht Auftrag):** Schritte 1–3 sind lokal und gelten für echte Arrays wörtlich mit `B = q^q`. Das gäbe für flache Arrays `d ≥ (q−1)B/(CJ − q² − q + 1)`, also `2/(C−2)` statt `2/C`. Gegen die Tabellen-Arrays `q = 4, 5` (`C = 4`) habe ich es nachgerechnet: 19 ≤ 84 und 228 ≤ 1125. Nicht gegengelesen.

## 2. Teilfrage 2: Haufen gegeneinander ausspielen

### 2.1 Profil- und Kreuzungslemma (ohne Ein-Haufen-Annahme) — Status: Beweis

**Profil.** Sei `H` ein 3-dimensionaler Unterraum und `ε_H(x) = |W ∩ (H+x)| − q`. Für jede Sekantenebene `U ⊂ H` gilt `Σ_{F ⊂ H+x, F ∥ U} (m_F − 1) = ε_H(x)`. Alle Orientierungen in `H` haben also dasselbe Überschussprofil auf `V/H`. (Jede `H`-Nebenklasse besteht aus `q` Nebenklassen von `U`.)

**Kreuzung.** Sei `F` eine schwere Nebenklasse von `U_{ij}` und `λ_k ∉ U_{ij}`. Dann enthält `F + L_k` schwere Nebenklassen `F′ ∥ U_{ik}` und `F″ ∥ U_{jk}`. `F ∩ F′` ist eine `L_i`-Gerade, `F ∩ F″` eine `L_j`-Gerade. Gewichtet: Der Überschuss von `U_{ik}` in `F + L_k` ist mindestens `m_F − 1`.

Mehr gibt die lineare Struktur auf dieser Ebene nicht her: Innerhalb einer `H`-Nebenklasse sind die drei Koordinatenfasern sonst frei kombinierbar.

### 2.2 Starrheitssatz (ein Haufen je Orientierung, alle `Λ`) — Status: Beweis

**Voraussetzung (E).** `δ ≥ 1`, und jede Orientierung hat genau eine Nebenklasse `F_{ij}` mit `m_F > 1` (also `m_{F_{ij}} = δ+1`). `Λ` hat Rang 4 mit paarweise unabhängigen Spalten. Kollineare Tripel und komplanare Vierergruppen sind erlaubt.

**Satz.** Es gibt `z ∈ V` mit `F_{ij} = z + U_{ij}` für alle `i ≠ j`. Zwei Punkte von `W` auf einer gemeinsamen `L_i`-Geraden liegen beide auf `z + L_i`.

**Beweis.**
1. Für unabhängige `i, j, k` liegen `F_{ij}` und `F_{ik}` nach dem Profil-Lemma in derselben Nebenklasse von `⟨λ_i, λ_j, λ_k⟩`. Sie schneiden sich in einer `L_i`-Geraden. Sind `i, j, k` kollinear, so ist `F_{ij} = F_{ik}`.
2. Fixiere `i`. In `V/L_i` (Dimension 3) sind die Bilder `f_j` von `F_{ij}` Geraden mit Richtung `λ̄_j`. Je zwei sind gleich oder schneiden sich in einem Punkt.
3. Wähle `j, k, l` mit `i, j, k, l` unabhängig (geht, weil `Λ` den Raum aufspannt). `f_j, f_k, f_l` schneiden sich paarweise und haben unabhängige Richtungen. Wären die Schnittpunkte nicht alle gleich, bildeten sie ein Dreieck in einer Ebene; Widerspruch. Also gehen sie durch einen Punkt `z̄_i`.
4. Jedes weitere `f_m` geht durch `z̄_i`: Sonst trifft es `f_j` und `f_k` in verschiedenen Punkten und liegt in deren Ebene, ebenso in der Ebene von `f_j, f_l`. Dann wäre `f_m = f_j`, obwohl `z̄_i ∈ f_j`.
5. Sei `ℓ_i` das Urbild von `z̄_i`, eine `L_i`-Gerade in jedem `F_{im}`. `ℓ_i, ℓ_j ⊂ F_{ij}` haben verschiedene Richtungen und schneiden sich. Für unabhängige `i, j, k` gehen `ℓ_i, ℓ_j, ℓ_k` wie in Schritt 3 durch einen Punkt `z`.
6. Jedes `ℓ_m` geht durch `z`: Sonst läge es in `z + U_{ij}` und in `z + U_{ik}`, also in `z + L_i`; dann wäre `λ_m = λ_i`.
7. Zusatz: Zwei Punkte auf einer `L_i`-Geraden teilen für jedes `j` eine `U_{ij}`-Nebenklasse; das ist `z + U_{ij}`. Der Schnitt über alle `j` ist `z + L_i`. ∎

Im Folgenden ist `z = 0` (Translation).

### 2.3 Zerlegung `(S, R)` — Status: Beweis

Sei `K = ∪ U_{ij}`, `S = W ∩ K`, `R = W ∖ K`.

**Satz.** (E) mit `z = 0` gilt genau dann, wenn:
- **(S1)** `|S ∩ U_{ij}| = δ + 1` für alle Paare;
- **(S2)** für `s ≠ s′` in `S`: `s − s′ ∈ U_{ij}` nur, wenn `s, s′ ∈ U_{ij}`;
- **(R1)** `(R − R) ∩ K = {0}`;
- **(R2)** `(R − S) ∩ K = ∅`, das heißt `R` meidet alle `s + K`;
- **(R3)** `|R| = q² + δ − |S|`.

**Beweis.** „⇒“: Zwei Punkte mit Differenz in `U_{ij}` teilen eine Nebenklasse mit `m ≥ 2`; das ist `U_{ij}`. „⇐“: (S2), (R1), (R2) geben höchstens einen Punkt in jeder Nebenklasse außer `U_{ij}`. Es bleiben `q² − 1` Punkte für `q² − 1` Nebenklassen; alle werden genau einmal getroffen. ∎

**Gleichwertige Fourier-Form.** (E) mit `z = 0` gilt genau dann, wenn `ν = 1_W − δ·1_{{0}}` auf jeder Nebenklasse jedes `U_{ij}` die Masse 1 hat. Gesucht ist also eine Funktion mit Werten in `{0, 1}` außerhalb von 0, einem Wert `ι − δ` in 0 (`ι = [0 ∈ W]`) und gleichverteilten `J` Randverteilungen.

**Reiner Achsenstern** (`S ⊂ ∪ L_i`, `L = J`). Mit `A_i = {a ≠ 0 : aλ_i ∈ W}` gilt:
- alle `|A_i| = t`, `δ = 2t − 1 + ι`, `|R| = q² − ι − qt`;
- (S2) heißt: Für jede komplanare Vierergruppe ohne kollineares Tripel mit Diagonalpunkt `λ_k − ρλ_l` ist `A_k ∩ ρA_l = ∅`;
- exakte Bilanz für beide `ι`: `J·t² − (q²−2)·t − q²(q−1) = B″ ≥ 0`. Für `ι = 1` ist `B″ = B′`; für `ι = 0` ist `B″ = B′ − C(q+1, 2)`, weil dort `h(0) = q+2` gilt.

Das ist die „genau benannte Bedingung an `R`“: `R` hat `q² − ι − qt` Punkte, seine Differenzen meiden `K`, und `R` meidet die verschobenen Kegel `aλ_i + K` (`a ∈ A_i`). Für `t ≈ √(2q)` ist `|R| ≈ q² − √2·q^{3/2}`.

### 2.4 Notwendige Bedingungen an den Stern — Status siehe einzeln

**(a) Komplanar-Lemma (Beweis).** Unter (E), `z = 0`: Sind `i, j, k, l` komplanar ohne kollineares Tripel und `c_m = |W ∩ L_m ∖ {0}|`, so gilt `c_k + c_l ≤ q − 1`. Denn `L_k` und `L_l` fallen in `V/U_{ij}` auf dieselbe Gerade, und deren `q − 1` Nebenklassen außer `U_{ij}` tragen je genau einen Punkt. Bei `r` Spaltenpunkten in einer Ebene ohne kollineares Tripel summieren sich die `c_m` der übrigen `r − 2` Achsen zu höchstens `q − 1`.

**(b) Kein reiner Achsenstern für `4 ≤ q ≤ 9` bei `L = J` (Beweis, mit Segre/Casse).** Die Bilanz verlangt `t ≥ 3, 3, 4, 4, 5` für `q = 4, 5, 7, 8, 9`. Eine komplanare Vierergruppe ohne kollineares Tripel existiert, also `2t ≤ q − 1`; das scheitert in allen fünf Fällen. Ab `q = 11` (`t ≥ 5`, `2t ≤ 10`) greift dieses Hindernis nicht mehr.

**(c) Achsenlast (Ungleichungen Beweis, Auswertung Skizze).** Unter (E), `z = 0`, `L = J`. Sei `e_i = (|W ∩ L_i| − 1)₊` und `τ` die größte Zahl von Sekantenebenen durch einen Punkt außerhalb der Achsen (`τ ≤ (q+2)/2`).
- Aus 2.2 (Zusatz) folgt `a_{ij} ≤ δ + 1 − e_i`, also `Σ_{i<j} (δ+1−e_i)(δ+1−e_j) ≥ A + J(δ+1) − qE₁`.
- Die achsenfremden Haufenpunkte verschiedener Orientierungen überlappen höchstens `τ`-fach: `(q+1−τ)·Σ_i |W ∩ L_i| ≥ J(δ+1) − τ(q²+δ)`.
- Zusammen (Skizze): `E₁/(q+2) ≥ (δ−1)/2 − τ(1+o(1))`, und daraus `δ ≥ 2√(2q) − 2τ − O(1)` für `τ = o(√q)`.

Die Haufen müssen also fast ganz auf den Achsen liegen. Das kostet den Faktor 2 gegenüber K4′, ändert aber die Ordnung `√q` nicht.

**(d) Was den Stern nicht ausschließt.**
- Hyperebenen-Zählung: alle Nebenklassen-Bilanzen gehen auf (nachgerechnet für Tripel-Hyperebenen und komplanare Vierergruppen).
- Parseval für `ν`: kein Widerspruch.
- Hoffman-Schranke für (R1) im Cayley-Graphen zu `K` (Skizze, ohne Korrektur für Diagonalpunkte): `|R| ≤ q⁵(q−1)/(q⁴+q³−2) ≈ q² − 2q`. Das verlangt nur `t ≥ 2`.

### 2.5 Abbruchregel: die genaue Stelle

**Lücke A (mehrere Haufen je Orientierung).** Das Kreuzungslemma sagt nur: Jede schwere Gerade in `V/L_i` trifft je Richtung mindestens eine schwere Gerade.
- Bei einem Haufen erzwingt das einen gemeinsamen Punkt (2.2).
- Schon bei zwei Haufen bricht der Schluss. Zwei schwere Geraden `f_k, f_l`, die `f_j` in verschiedenen Punkten treffen, müssen sich nicht schneiden. Sie können über eine dritte schwere Gerade ein windschiefes Viereck bilden; vier Richtungen im Dreiraum sind immer abhängig.
- Es fehlt ein **Konzentrationslemma**: Bei höchstens `s` schweren Nebenklassen je Orientierung und `q ≫ s` gehen alle schweren Nebenklassen durch höchstens `s′(s)` Punkte. Ich vermute es (**Vermutung**). Es wäre der Übergang von einem Stern zu wenigen Sternen.
- Für unbeschränkt viele kleine Haufen (Größe um `q/δ`, in `q³/δ²` Orientierungen nach Ü3) habe ich keinen Ansatz.

**Lücke B (ein Stern).** Weder Ausschluss noch Bau von `R`. Offen ist sogar die schwächere Frage: Gibt es Mengen `R ⊂ F_q^4` mit `(R − R) ∩ K = {0}` und `|R| ≥ q² − O(q^{3/2})`? Bekannt ist nur `|R| ≤ q² − 2q + O(1)` (Skizze oben). Ebenen liefern nur `q` Punkte.

**Was der Auftrag wollte und nicht erreicht ist:** eine starre Struktur aus `δ₄ = o(q)` allein. Erreicht ist sie nur unter (E).

## 3. Teilfrage 3: Teilergebnisse

- **Beweis.** `δ·(m* − 2) ≥ (2−o(1))·q` für jedes zulässige `W` (Ü2 mit `C = m*`). Daraus:
  - `m_F ≤ C` ⇒ `μ ≥ (2/(C−2) − o(1))·q`;
  - `m_F ≤ q^β` mit `β < ½` ⇒ `δ ≥ (2−o(1))·q^{1−β}`, also Exponent über `½`.
  - Die Zusatzannahme `m_F ≤ q^{1−ε}` allein bringt für `ε ≤ ½` nichts über K4′ hinaus.
- **Beweis.** `δ = o(q)` ⇒ mindestens `(1−o(1))q³/δ²` Orientierungen mit Nebenklassen von mehr als zwei Punkten, und der mittlere größte Haufen ist mindestens `(2−o(1))q/δ`.
- **Beweis bzw. Skizze.** Unter (E): Stern für jedes `Λ`; `δ ≥ 2√(2q) − 2τ − O(1)` (Auswertung Skizze); kein reiner Achsenstern für `4 ≤ q ≤ 9` bei `L = J`.
- **Nicht erreicht.** Ein unbedingtes `μ(q) ≥ c·q^α` mit `α > ½`, auch nicht für `L = J`.

## Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, Schwellen-Bilanz | `A + E₁ + B′ ≤ LJδ + (m*−L)R_L` | Beweis | – |
| 1, flach | `m_F ≤ C` ⇒ `δ ≥ 2q²(q−1)/[(C−2)q² + (3C−2)q + 2C+2]`; scharf bei `q = 3` | Beweis | – |
| 1, Orientierungen | `s₂ ≥ [q²(q−1) − (2q+3)δ]/[δ(δ−1)]`; für `δ = o(q)`: `q³/δ²` | Beweis | – |
| 1, Erwartung „`Ω(q²)` Orientierungen“ | nur für `δ = O(√q)` | korrigiert | – |
| 1, mittlerer Haufen | Mittel von `m^max − 1` mindestens `(2−o(1))q/δ + 1` | Beweis | – |
| 1, Übertrag auf Arrays | flach: `2/(C−2)` statt `2/C` | Skizze | Gegenlese |
| 2, Profil und Kreuzung | gemeinsames Überschussprofil; schwere Nebenklassen kreuzen sich in Achsengeraden | Beweis | – |
| 2, Starrheit | (E) ⇒ alle Haufen durch einen Punkt, für jedes `Λ` | Beweis | – |
| 2, Zerlegung | (E) ⟺ `(S, R)` mit (S1), (S2), (R1)–(R3) ⟺ `1_W − δ·1_{{0}}` hat gleichverteilte Randverteilungen | Beweis | – |
| 2, Stern-Bedingungen | `c_k + c_l ≤ q−1`; kein reiner Achsenstern für `4 ≤ q ≤ 9` bei `L = J` | Beweis (mit Segre/Casse) | Zitate prüfen |
| 2, Achsenlast | `δ ≥ 2√(2q) − 2τ − O(1)` unter (E), `L = J` | Ungleichungen Beweis, Auswertung Skizze | Konstanten |
| 2, Stern ausschließen oder bauen | offen | – | Lücke B: `R` mit `q² − ι − qt` Punkten |
| 2, ohne Ein-Haufen-Annahme | offen | Vermutung (Konzentrationslemma) | Lücke A |
| 3 | `δ(m*−2) ≥ (2−o(1))q`; Exponent über `½` nur bei `m_F ≤ q^β`, `β < ½` | Beweis | unbedingtes `α > ½` |
