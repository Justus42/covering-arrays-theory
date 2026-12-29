# Gebündelte Gegenlese: Obere MDS-Kante `p = 11` Rang 7 und Stärke 5 `(Z₂)` (Helium)

29.12.2026 · Helium (Google) · Branch `helium/gegenlese-rang7-z2` (Basis `main @ d997fff`) · [Eigene Prüfskripte und Referenzausgabe](../../scripts/fernziel/gegenlese_rang7_z2_helium/).

Gegenstand (Autor beider Berichte: Astra, OpenAI; Nachrechnung vollständig mit eigenem Code, ohne Skripte aus `scripts/fernziel/` zu übernehmen):
- **Teil A:** [`MDS_OBERE_KANTE_P11_RANG7_ASTRA.md`](MDS_OBERE_KANTE_P11_RANG7_ASTRA.md) (Nachtrag 331); Kontext: `THEOREMS.md` Nr. 415, 420, 424, 429, 430.
- **Teil B:** [`STAERKE5_Z2_ASTRA.md`](STAERKE5_Z2_ASTRA.md) (Nachtrag 355); Basisdaten: [`STAERKE5_ANDRE12_L2_DOT.md`](STAERKE5_ANDRE12_L2_DOT.md).

`docs/RUN_LOG.md`, `docs/THEOREMS.md` und `STATUS.md` blieben gemäß Auftrag unverändert.

---

## Teil A – Obere MDS-Kante `p = 11`, Rang 7 (`MDS_OBERE_KANTE_P11_RANG7_ASTRA.md`)

### Urteil (zuerst und vollständig)

**Gesamturteil Teil A:** Alle tragenden Beweise und endlichen Rechnungen **halten**; an zwei Stellen sind Präzisierungen nötig (in der Aufgabenformulierung „ohne `O`“ für Teil (b) sowie in zwei kurzen Randbemerkungen zu Satz (H)). **Rang 7 bleibt offen.**

| Aussage | Urteil | Begründung |
|---|---|---|
| **§1 Aussage (a):** Für `O ⊆ U` ist `⟨A ∩ O⟩` total isotrop (`dim ≤ 2`); Reduktion auf `50` nichtorthogonale Ankerbahnen mit eindeutigem Zentrum | **hält** | `dim O = 5`, Form `2 Σ_{i=1}^5 (x_{c+i} − x_c)²` nichtausgeartet, Witt-Index `2`. Partnerwechsel führt `i ↦ 2c − i` auf `j ↦ 2b(c) − j` über. Zweites Zentrum liefert `b(i + d) − b(i) = const` mit `d = 2(c₁ − c₂) ≠ 0`, also affines (und damit orthogonales) `b`. Eigene Vollklassifikation über alle `9!` normierten Permutationen bestätigt exakt `1836` verschiedene Paarbahnen (`172` orthogonal, davon `5` mit Zentrum; `1664` nichtorthogonal, davon exakt `50` mit Zentrum, `0` mit mehr als einem Zentrum). |
| **§1 Induktion, Transposition und `refine` über alle `50 × 16 226` Inzidenzen** | **hält** | In `w = a + tb` (`a, b ∈ O`) haben `x, y` entgegengesetzte Bilder in `W/O`; daher ist das Bahnen-Minimalitätsfilter nur auf Schlüssel `0` (`x, y ∈ O`) zulässig, genau so umgesetzt. Für Bahn `1` (`c = 4`) gilt `s(x) − x ∈ O(4)` für alle `x ∈ W`, also `s(U) = U` für jeden Oberraum `U ⊇ O(4)`; `s(a+b) = a+b`, `{a, b}` ist Fixspalte; voller Spaltenrang der Bahnsummen mod `251` erzwingt `z_{{a,b}} = 0` ohne Symmetrieannahme an `F`. In `refine` werden nur direkte Ausschlüsse auf dem vollen `P(U)` (ohne Minimalität) benutzt. **Eigene Vollrechnung aller `811 300` Inzidenzen:** `48` Bahnen exakt `16 226 / 0 / 0 / 0`; Bahn `3`: `16 209 / 0 / 17 / 0` (Astra `16 208 / 0 / 18`); Bahn `1`: `16 091 / 2 / 133 / 0` (Astra `16 076 / 15 / 135`). Insgesamt **`0` offen**. |
| **§3 Satz (H):** Für `U = ⟨A⟩`, `r ∈ {7, 8}`, und jede Hyperebene `K` von `U` gilt `\|A \ K\| ≥ r + 2`; außerhalb `rad(U)` gilt Grad `≥ r + 2` | **hält mit Korrektur** | Jeder Beweisschritt trägt (Details unten). Zwei kleine Präzisierungen (keine Lücke im Satz): (1) Im Fall `2` (`w` inaktiv) ist die Diagonale `u = v` ausgeschlossen, weil sonst `w = 2u` per Galois-Konjugation aktiv wäre (im Text nicht explizit notiert). (2) In „Anwendung auf Paarverbote“ setzt das Löschen außerhalb `rad(U)` voraus, dass `⟨A⟩ = U` gilt (sonst wäre `dim ⟨A⟩ ≤ r − 1`; für `r = 7` durch Nr. 415/420/424 ausgeschlossen). Die Schranke „≤ 5 Permutationsrichtungen je projektive Gerade“ wurde sowohl über Rédei (`12 − (11+3)/2 = 5`) als auch erschöpfend über alle `362 879` Permutationen `b ≠ id` bestätigt (`max = 5`, Verteilung `2:359865, 3:2640, 4:330, 5:44`). |
| **§2 Teil (b):** `39` Dreier-Normalen + `24` Opus-Normalen, Zählung `11 159 091` verschiedene Siebenerräume (Stichprobe) | **hält mit Korrektur** | Geometrie, Deduplizierung (`6 908 448`, `4 251 578`, `11 159 091`) und Stichprobe (`31 500` Räume, `0` offen) halten exakt. **Präzisierung zur Formulierung „ohne `O`“ (in der Aufgabenstellung; Astra selbst vermerkt die Überlappung in §2 Z. 59):** Nur die `24` Opus-Normalen (`4 251 578` Räume) sind garantiert frei von jedem Standard-`U_odd(c)` (`0` gerade, `0` ungerade, `24` gemischt). Unter den `39` Dreier-Normalen sind **`15` gerade** um ein Standardzentrum (`c = 0,1,5,6`: je `1` mit `12` Inzidenzen; `c = 2,4`: je `3` mit `36`; `c = 3`: **`5` mit `665` Inzidenzen** durch `U_odd(3)`). |
| **§2 `binary` (voller Spaltenrang mod `2`)** | **hält** | `M` ist eine `{0, 1}`-Matrix; voller Spaltenrang über `𝔽₂` garantiert einen ungeraden `n×n`-Minor, also vollen Spaltenrang über `ℤ`, `ℚ` und `ℂ`. Ein Rangdefizit mod `2` wird nicht als Ausschluss genutzt. |

### Detailnachweise Teil A

1. **Beweis von Satz (H) (§3) Schritt für Schritt:**
   - Fall `A ∩ K ≠ ∅`, `K = ker φ`, `B = {y ∈ A \ K : φ(y) = 1}`, Annahme `m = |B| ≤ r + 1 ≤ 9`.
   - `D = e_b − e_a` verschwindet auf keinem aktiven Punkt. Wegen `x ∈ A ∩ K` mit `φ(x) = 0 ≠ D(x)` ist `φ` kein Vielfaches von `D|_U`. Aus `(B⁺)` (Nr. 420) folgt `|φ(A_D)| ≥ 7`, also `|{y(D) : y ∈ B}| ≥ 6` (da `0 ∈ φ(A_D)`). Sind `u` Werte eindeutig und `v` mehrfach, liefert `u + v ≥ 6` und `u + 2v ≤ m` sofort `u ≥ 12 − m ≥ 3`.
   - Für festes `x ∈ A ∩ K`, einzelnes `y ∈ B` und `t ∈ 𝔽₁₁^*` gilt `φ(x + ty) = t ≠ 0`, also `w = x + ty ∉ K ∪ {0}`.
     - Ist `w` aktiv: `z = w/t ∈ B \ {y}`, somit `x = t(z − y)` (`2`-Träger mit `y`).
     - Ist `w` inaktiv: `f(u)f(u+kD) = 0` (`k ≠ 0`) und `c_w = 0` (`k = 0`) geben `∑_{u+v=w, v(D)=r} c_u c_v = 0` für jedes `r` (auch bei `w² = 0`). Bei `r = t y(D)` sind `v = 0` (`t y(D) ≠ 0`), `u = 0` (`c_w = 0`) und `u = v` (`w = 2u` wäre aktiv) ausgeschlossen. Das Paar `(x, ty)` trägt `c_x c_{ty} ≠ 0` bei (bei `x(D) = t y(D)` auch `(ty, x)`, Summe `2 c_x c_{ty} ≠ 0`). Also existiert ein anderes ungeordnetes aktives Paar `{u, v}` mit `u + v = w`, `u(D) = x(D)`, `v(D) = t y(D)`.
     - Beide innen ist wegen `φ(w) = t ≠ 0` unmöglich. `u` innen erzwingt `v/t ∈ B` mit `D`-Wert `y(D)`, also (Einzelheit von `y`) `v = ty`, `u = x`. `v` innen erzwingt `u/t = z ∈ B \ {y}` mit `t z(D) = x(D)`, höchstens `m − 1` Werte von `t`. Beide außen (`u = α z₁, v = β z₂`) ergibt `x = α z₁ + β z₂ - t y`; nach Zusammenfassen bleibt `y` im Träger (sonst wäre `x = 0` oder `φ(x) ≠ 0`), und bei exakt drei Elementen ist der `y`-Koeffizient gleich `−t`.
   - Damit treten für `x` mindestens `11 − m ≥ 2` solche Darstellungen je einzelnem `y` auf. Ein einziger Koeffizientenvektor kann bei Trägergröße `≤ 2` nicht alle `≥ 3` einzelnen `y` enthalten und bei Größe `3` für festes `y` nur ein `t` zulassen. Also hat jedes `x ∈ A ∩ K` mindestens zwei verschiedene kurze Darstellungen (`|supp| ≤ 3`) in `B`.
   - Folglich `U = ⟨A⟩ = ⟨B⟩` und `B` ist linear abhängig ⇒ `m = r + 1` (eindeutige Relation `λ` bis auf Skalierung, Träger `C`, `3 ≤ s = |C| ≤ 6`). Wegen `m ≥ 8` existiert `q ∈ B \ C`. Die `q`-Koordinate definiert eine Linearform `ψ` auf `U` (`ψ(q) = 1`), `K′ = ker ψ` enthält `B \ {q}` (also `A ∩ K′ ≠ ∅`).
   - Für `x ∈ (A ∩ K) \ K′` haben seine zwei kurzen Darstellungen `c, c′` beide `c_q = c′_q = ψ(x) ≠ 0` und `c − c′ = μ λ` (`μ ≠ 0`). Ein weiterer Trägerpunkt `p ∈ B \ (C ∪ {q})` müsste in beiden Darstellungen liegen und ließe `|C| ≤ 1 + 1 = 2` (Widerspruch zu `s ≥ 3`). Also `supp(c), supp(c′) ⊆ {q} ∪ C`, `x ∈ ⟨q, C⟩` und `s ≤ 4`.
   - `s = 4`: Normiere `ψ(x) = 1`. Dann `x − q ∈ ⟨P₁⟩ ∩ ⟨P₂⟩` für eine der `3` Paarteilungen von `C`. Wegen `dim ⟨C⟩ = 3` hat der Schnitt Dimension `1`, und `φ(x − q) = −1 ≠ 0` fixiert `x − q` eindeutig ⇒ höchstens `3` innere Punkte, `|A \ K′| ≤ 4`.
   - `s = 3`: `(A ∩ K) \ K′ ⊆ K ∩ ⟨q, C⟩` (Dimension `2`, projektive Gerade). Jede projektive Gerade in `W` enthält höchstens `5` Permutationsrichtungen (Rédei: eine nichtaffine Permutation `π` hat weder `0` noch `∞` als Sekantensteigung, also `≥ (11+3)/2 = 7` Steigungen in `𝔽₁₁^*`, die `7` der `10` Kombinationen `a + tb` ausschließen; zusätzlich über alle `362 879` `b ≠ id` bestätigt, `max = 5`, Bsp. `01247A65893`). Also `|A \ K′| ≤ 1 + 5 = 6`.
   - Da `A ∩ K′ ≠ ∅` und `|A \ K′| ≤ 6 ≤ 9`, müsste `A \ K′` nach dem ersten Beweisschritt `U` aufspannen, unmöglich für `r ≥ 7`. Der Fall `A ∩ K = ∅` folgt durch Vergleich mit einer Hyperebene durch einen aktiven Punkt; die Gradbehauptung aus `φ(z) = x · z`.

2. **Eigene Nachrechnung Teil A §1 (`verify_part_a1.cpp`):**
   - Vollständig eigener C++17-Code (`-O3`), Faser-zu-Faser-Aufbau (`x` und `y` derselben Faser), zertifizierter Rangzuwachs über `𝔽₂₅₁` mit zentrierter ganzzahliger Hebung (`mult ≤ 12`, zusätzlich per Stichprobe `50/50` gegen exakte `ℚ`-Elimination mit `fractions.Fraction` geprüft).
   - Alle `50 × 16 226 = 811 300` Inzidenzen abgeschlossen, **`0` offen**:
     - Bahn `1` (`012345678A9`, Zentrum `4`): `16 091` direkt, `2` Transposition `s = (9 10)`, `133` bedingt, `0` offen (Differenz zu Astra `16 076 / 15 / 135`: unser `mult ≤ 12` ohne `kill(base)`-Vorababbruch schließt `15` Geraden bereits direkt).
     - Bahn `3` (`012345687A9`, Zentrum `3`): `16 209` direkt, `0` Transposition, `17` bedingt, `0` offen (Astra `16 208 / 0 / 18`: eine Gerade zusätzlich direkt durch `mult ≤ 12` / Spaltenreihenfolge).
     - Übrige `48` Bahnen: jeweils exakt `16 226 / 0 / 0 / 0`.

3. **Eigene Nachrechnung Teil A §2 (`verify_part_a2.py`, `verify_part_a2_sample.cpp`):**
   - `PG(6, 11)`-Geradenzahl `28 768 909 071`, `177 156` Geraden je Punkt.
   - `39` Dreier-Normalen: `6 909 084` Inzidenzen, Wiederholungen `[(2, 531), (4, 35)]`, Vereinigung **`6 908 448`**. Davon `15` gerade um ein Standardzentrum (`c = 0: 1`, `c = 1: 1`, `c = 2: 3`, `c = 3: 5`, `c = 4: 3`, `c = 5: 1`, `c = 6: 1`), mit `5 × 133 = 665` Inzidenzen durch `U_odd(3)` und `10 × 12 = 120` Inzidenzen durch `U_odd(c)` (`c ≠ 3`).
   - `24` Opus-Normalen (aus `06AAA784092 / 904893A3A37` und `028336016A5 / A1336360968`): `0` gerade, `0` ungerade, `24` gemischt; `4 251 744` Inzidenzen, Wiederholungen `[(2, 144), (12, 2)]`, Vereinigung **`4 251 578`**.
   - Vereinigung (`63` Normalen, disjunkt): `11 160 828` Inzidenzen, Wiederholungen `[(2, 1608), (3, 1), (4, 35), (12, 2)]`, Vereinigung **`11 159 091`**.
   - Eigene stratifizierte Stichprobe (Seed `20261229`, `500` Geraden je Normale = **`31 500` Räume**): `28 567` Singleton, `2 933` zertifizierter Rang, `0` bedingt, **`0` offen**. Unter den `12 000` Opus-Räumen `0` mit `U_odd(c)`, unter den Dreier-Normalen `2` mit `U_odd(c)`.
   - Ergänzende Codelesung von Astras `check.cpp`: `split()` erzwingt `x < y`, daher wählt `x <= min(flip(x), flip(y))` eindeutig einen Bahnvertreter; `norm` der RREF-Geraden in `lines()` hält, weil `a[i] = b[j] = 1` und `a[j] = 0`; `family()` lässt `t = 10` aus (konservativ zulässig).

---

## Teil B – Stärke 5, `(Z₂)` (`STAERKE5_Z2_ASTRA.md`)

### Urteil (zuerst und vollständig)

**Gesamturteil Teil B:** Satz 1, Satz 2 und die André-`{1,2}`-Rechnung **halten vollständig** (keine Beweislücke, keine Rechenabweichung).

| Aussage | Urteil | Begründung |
|---|---|---|
| **Satz 1:** Dimension des homogenen Lösungsraums von L2 auf `m ≥ 13` dreierschnittfreien gewöhnlichen Geraden (`3 / 2 / 1 / 0`) | **hält** | Jeder Beweisschritt hält charakteristikunabhängig (Details unten). Insbesondere ist die lineare Bedingung für `E` (Grad `4`) an gepaarten `L_i = L_j = 0`-Knoten projektiv wohldefiniert, der Bézout-Schritt `13(d−1) ≤ 2d(d+1)` erzwingt `d ≤ 1`, und die Dimensionen `3 / 2 / 1 / 0` folgen exakt aus der Klassifikation von `(N, D)` samt echtem Knotenzwang bei `≥ 2` schlechten Geraden. Alle `4` Referenzkontrollen (`3, 2, 1, 0`), `PG n=34` (`1`) sowie `4` eigene Zusatz-Grenzfälle (inkl. `two-bad-shared-node → 1`) bestätigt. |
| **Satz 1 (langer Bereich):** Ab `2(m − 4) > q + 1` erzwingt jeder Rangverlust eine Gerade durch `≥ m − 2` Löcher (bei `q = 49, m = 34`: `≥ 32`) | **hält** | Eine glatte Quadrik hat `≤ q + 1` rationale Punkte, zwei konjugierte nichtrationale Geraden höchstens `1`, eine Doppelgerade widerspricht einfachen Löchern (auch in Charakteristik `2`). Also `N = RS` mit zwei verschiedenen rationalen Geraden. Für `D ≠ R, S` kann jeder Faktor höchstens an `R ∩ D` bzw. `S ∩ D` fehlen, was wegen Dreierschnittfreiheit je höchstens `2` Geraden (einschließlich `D` selbst) betrifft ⇒ `≥ m − 2` verschiedene Löcher auf einer nicht gewählten affinen Geraden `R` (und `S`). |
| **Satz 2:** Nach Wahl zweier Ankergeraden mit Offsets Test in `𝔽³`; Zeugnis `≤ 10` (inkonsistent) bzw. `≤ 8` (eindeutig) bzw. `2 + 2(3−k)` Geraden; Listentest-Zeuge `≤ 1 + s + s² + s³` Blöcke | **hält** | Zwei Ankergeraden: `4` Koeffizienten, `1` Gleichung ⇒ affines `𝔽³`. Jede weitere Gerade hat zwei verschiedene Knotenparameter `r_{i1} ≠ r_{i2}`; nach Abzug von `u²` legt lineare Interpolation ihre `2` Koeffizienten affin in `𝔽³` fest. `r ≤ 3` Basiszeilen + `1` widersprechende Zeile berühren höchstens `2·4 = 8` Nichtanker + `2` Anker = `10` Geraden (eindeutig: `2 + 2·3 = 8`; Dimension `k`: `2 + 2(3−k)`). Der Baumbeweis für `1 + s + s² + s³` benötigt keine Überdeckungsannahme über endlichen Körpern. Unabhängig gegen volle Gauß-Elimination auf allen `112` dreierschnittfreien André-Wahlen bestätigt (`0` Abweichungen). |
| **§4 André `{1,2}`:** „sechs Richtungen reichen“ (Baer-Block aus `STAERKE5_ANDRE12_L2_DOT.md`) | **hält** | Alle Kennzahlen, Listengrößen (`[4, 2, 6, 6, 6, 5]`, Produkt `8640`), alle sechs Fünfer-Zeilen (`18/18, 15/15, 15/15, 21/20, 22/22, 16/15`), die volle Sechser-Zeile (`5/0`) sowie die paarweise AC-Überlebensrate (`5/5` auf AC-Restdomänen `[4, 2, 4, 5, 5, 3]`) exakt unabhängig nachgerechnet. |

### Detailnachweise Teil B

1. **Prüfpunkte Satz 1:**
   - **Homogenisierung und `(1)`:** Alle affinen Knoten `(x, y, 1)` tragen dieselbe projektive Koordinate `z = 1` in `u = x` und `u = y`; wegen `w_{ij}, w_{ji} ≠ 0` und `H_i(P_{ij}), H_j(P_{ij}) ≠ 0` ist die Bilanz für `(L_i)` äquivalent zu `L_i/H_i = L_j/H_j`. Dimension ist `≤ 3` (zwei Geraden geben `4 − 1 = 3` freie Parameter und bestimmen alle übrigen Geraden über zwei verschiedene Knoten).
   - **Kleben:** Bei Ergänzen der `k`-ten Gerade verschwindet die Differenz an `k − 1` verschiedenen Punkten; für `k − 1 ≤ a` ist sie durch das Produkt der bisherigen Geradengleichungen teilbar (Quotient in die Ebene heben), für `k − 1 > a` identisch null.
   - **Eine Nullkomponente:** Höchstens ein `L_j = 0`; dann `L_i = c_i g_j|_{g_i}` (`c_i ≠ 0`), die `H_i/c_i` kleben zu einer Quadrik `N`, die `g_j` nicht enthält (sonst `H_i(P_{ij}) = 0`). Dies liefert Darstellung `(2)` mit `D = g_j`, Dimension `≤ 1`.
   - **Keine Nullkomponente (`m ≥ 13`):** Für `E ∈ H⁰(𝒪(4))` (`dim = 15`) werden `13` Geraden betrachtet. Isolierte Nullstellen von `L_i` (auch im Unendlichen; verschiedene Steigungen schließen gemeinsame Fernpunkte aus) kosten `1` Bedingung `E(p_i) = 0`. Gemeinsame affine Nullstellen `L_i(P_{ij}) = L_j(P_{ij}) = 0` bilden paarweise disjunkte Indexpaare und kosten `2` Bedingungen: `E(P_{ij}) = 0` sowie `(E/L_i)(P_{ij}) H_i(P_{ij}) = (E/L_j)(P_{ij}) H_j(P_{ij})`. Letztere ist nach Wahl eines Repräsentanten `P̃` und Tangentenvektors `∞_i` über `d/dt|_{t=0} E(P̃ + t ∞_i) / L_i(∞_i) · H_i(P̃)` linear und skalierungskanonisch (fügt man `α P̃` zu `∞_i`, verschwindet der Zusatzterm `4α E(P̃)` wegen `E(P̃) = 0`). Insgesamt `≤ 13` Bedingungen ⇒ `dim ≥ 2`.
   - **Quotient `N/D` und Bézout:** Für `E ≠ 0` verschwindet `E` auf höchstens `4` der `13` Geraden, also `U ≠ 0` (`deg U = 5`). `deg(UE′ − U′E) = 9 < 13` erzwingt `U/E = U′/E′ = N/D` (gekürzt, `deg D = d`, `deg N = d+1`). `D | E` für zwei unabhängige `E` ⇒ `d ≤ 3`. Auf `≥ 9` Geraden gilt `N L_i = D H_i`; auf jeder weiteren Gerade (auch außerhalb der `13`) hat `N L_k − D H_k` Grad `d + 2 ≤ 5` und verschwindet an `≥ 9` Knoten ⇒ global auf allen `m` Geraden. `D` enthält keine gewählte Gerade (sonst auch `N`). Für `d ≥ 2` liefert die Surjektion `𝒪_{ℙ²,P}/(N, D) ↠ 𝒪_{g_i,P}/(N|_{g_i}, D|_{g_i})` lokale Schnittzahl `≥ min(ord_P(N|_{g_i}), ord_P(D|_{g_i}))`; da jede Gerade höchstens `1` Grad in `L_i` aufnimmt und kein Punkt auf `> 2` Geraden liegt, folgt `13(d − 1) ≤ 2d(d + 1)`, für `d = 2` (`13 ≤ 12`) und `d = 3` (`26 ≤ 24`) falsch ⇒ `d ≤ 1`.
   - **Dimensionstabelle:** Bei `d = 0` eine gemeinsame Lochgerade `R` (Dimension `1`, außer es existieren zwei verschiedene `R, S`, dann `N = RS` ⇒ Fall `dim 3`). Bei `d = 1` liegen `≤ 2` Basispunkte `N = D = 0` vor, jede schlechte Gerade `≠ D` geht durch einen davon ⇒ `≤ 4` schlechte Geraden (`≥ m − 4 ≥ 9` gute). Auf den guten Geraden klebt `L′_i/c_i` für **jede** Lösung `L′` zu `D′ ∈ H⁰(𝒪(1))`, global `N L′_i = D′ H_i` (Knotenübertragung: Grad `4 < 9`), `L′ ↦ D′` injektiv.
     - `0` schlechte Geraden: jedes `D′` zulässig ⇒ `dim = 3`.
     - `1` schlechte Gerade: `1` fehlender Faktor ⇒ Büschel (`dim = 2`, kein Knoten auf `N`); `2` fehlende Faktoren ⇒ `D′ ∝ g₁` (`dim = 1`).
     - `≥ 2` schlechte Geraden: für `dim ≥ 2` müssten alle denselben Büschel durch einen Punkt `Q` fordern, also `Q = P_{ij}` als einfache Nullstelle von `N|_{g_i}` und `N|_{g_j}`. Für `D′ = g_i` gilt `L′_i(P_{ij}) = 0`, während auf `g_j` nach Kürzen des einfachen Faktors `g_i|_{g_j}` wegen `H_j(P_{ij}) ≠ 0` notwendig `L′_j(P_{ij}) ≠ 0` folgt ⇒ echter Zwang, `dim ≤ 1`.
   - **Kleine Sprachpräzisierung zum langen Bereich:** „gewöhnliche Gerade“ durch `≥ m − 2` Löcher bezeichnet eine affine Gerade von `AG(2, q)` außerhalb der `m` gewählten Geraden (sie kann keine gewählte Gerade sein, da `N` keine gewählte Komponente enthält).

2. **Eigene Nachrechnung Teil B (`verify_part_b.py`):**
   - `PG(2, 49)`-Kontrolle (`y = m x + m²`, `m ≠ 0`, `14` fehlende, `34` gewöhnliche): `nullity = 1` (alle `561` Bilanzgleichungen exakt erfüllt).
   - Abstrakte Kontrollen `n = 13`: `pair = 3`, `one-root = 2`, `exception = 1`, `generic = 0`.
   - Eigene Zusatz-Grenzfälle `n = 13`: `common-line = 1`, `two-bad-shared-node = 1`, `exc-plus-one-bad = 0`, `two-bad-diff-missing-pts = 1`.
   - André `{1,2}` (`𝔽₄₉ = 𝔽₇[i]`, `i² = 3`, `a + 7b`, `14` Baer-Geraden aus Dot §2): `|B| = 16`, verdeckt `{1, 3}`, `91` paarweise verschiedene Baer-Doppelpunkte (dreierschnittfrei). Gewöhnliche Richtungen `[30, 11, 8, 39, 46, 43]`: Kandidatengrößen `[4, 2, 6, 6, 6, 5]`, Produkt `8640`.
   - Ergebnisse (volle Gauß-Elimination **und** Satz-2-Ankerelimination stimmen auf allen `112` dreierschnittfreien Wahlen exakt überein):
     - ohne `43`: `18 / 18`; ohne `46`: `15 / 15`; ohne `39`: `15 / 15`; ohne `8`: `21 / 20` (Ausfall: `[(30,30),(11,44),(39,22),(46,28),(43,7)]`, Rang `9/10`); ohne `11`: `22 / 22`; ohne `30`: `16 / 15` (Ausfall: `[(11,41),(8,8),(39,35),(46,26),(43,29)]`, Rang `9/10`); alle `6`: **`5 / 0`**.
     - Alle `5` vollständigen Sechsertupel überleben reine paarweise AC auf den `6` Richtungen (AC-Restdomänen `[4, 2, 4, 5, 5, 3]`).

---

## Reproduktion

```bash
cd scripts/fernziel/gegenlese_rang7_z2_helium
sha256sum -c SHA256SUMS
bash run_all.sh | diff -u output.txt -
```

Python 3, GNU C++17 (`-O3`), Bash; nur Standardbibliotheken, keine Zeiten in `output.txt`, deterministischer Seed `20261229`. `output.txt` SHA-256: `f97aa765ac06755e5d2bcae18fae227647ff37eafaaa30c18d463dc16bfade76`. Gesamtlaufzeit `run_all.sh` auf 4 × Intel Xeon 2.0 GHz: ~208 s (Teil B ~9 s, Teil A §2 ~29 s, Teil A §1 mit `4` Threads ~170 s).

---

## Was sich ergibt

1. **Rang 7 bei `p = 11` über `O` ist abgeschlossen; offen ist nur der `O`-freie Rest:** Durch Teil A §1 gilt in jedem Siebenerraum mit `O ⊆ U` sogar `dim ⟨A ∩ O⟩ ≤ 2`; für einen vollständigen Rang-7-Ausschluss bliebe nur noch zu zeigen, dass kein `O`-freier Siebenerraum (über irgendeinem nichtorthogonalen Anker, nicht nur Anker 3 außerhalb der `4 251 578` Opus-Familienräume) ein aktives Paar zulässt.
2. **Satz (H) wirkt als kombinatorischer Vorfilter für Rang 7 und Rang 8:** Die Mindestgrad-Schranke `≥ 9` (Rang 7) bzw. `≥ 10` (Rang 8) außerhalb `rad(U)` könnte nach Paar- und Dreiecksverboten (Nr. 429) in Rang-8-Hyperebenen durch iteratives Löschen zu einer echten globalen Hürde führen; gerechnet ist das noch nicht.
3. **In Stärke 5 `(Z₂)` verschiebt Satz 1 die Frage auf die Existenz leerer gemeinsamer `𝔽³`-Schnitte:** Da jeder Rangverlust auf `m = 34` Geraden `≥ 32` kollineare Löcher erzwingt und volle Rang-Konsistenz trotzdem mit zulässigen Lösungen vereinbar bleibt, scheint eine Verallgemeinerung der Sechs-Richtungen-Konfiguration auf kleine, früh widersprechende Teilblöcke vor der Offsetwahl aussichtsreicher als weitere globale Rangschranken.

---

## HANDOVER

```text
branch: helium/gegenlese-rang7-z2 (Basis main @ d997fff)
commit: Kopf des Branches (Gegenlese-Bericht + eigene Pruefskripte + Referenzausgabe)
target: Gegenlese (A) Astra Nachtrag 331 (p=11 Rang 7/8) + (B) Astra Nachtrag 355 (Staerke 5 Z2)
live_record: unveraendert (Theorie ausserhalb der CA-Stufen)
run_log_last3: unveraendert (RUN_LOG, THEOREMS, STATUS laut Auftrag nicht angefasst)
gate_status: verifiers/SHA256SUMS 3/3 OK; git diff main -- verifiers/ leer
files: 8 neu (docs/fernziel/GEGENLESE_RANG7_Z2_HELIUM.md;
       scripts/fernziel/gegenlese_rang7_z2_helium/{verify_part_a1.cpp,verify_part_a2.py,
       verify_part_a2_sample.cpp,verify_part_b.py,run_all.sh,output.txt,SHA256SUMS}) /
       0 geaendert / geschuetzte Pfade: leer
deviations: RUN_LOG, THEOREMS, STATUS nicht angefasst (Auftrag);
            Teil A §2 Stichprobe (31500/11159091) statt Vollaufzaehlung;
            50/50 Q-Fuzz fuer Hebezertifikat in /tmp (nicht im Repo);
            Budget: Erstlauf ~350 s, run_all.sh ~208 s, gesamt ~560 s
unverified: Vollaufzaehlung 11159091 Raeume Teil A §2 (Stichprobe 31500);
            Satz (H) Rang-8-Anwendung nicht gerechnet; Redei-Eingang (L);
            Abschnitt "Was sich ergibt" (3 Vermutungen)
repro: cd scripts/fernziel/gegenlese_rang7_z2_helium && sha256sum -c SHA256SUMS && bash run_all.sh | diff -u output.txt -
       sha256(output.txt): f97aa765ac06755e5d2bcae18fae227647ff37eafaaa30c18d463dc16bfade76
decision_question: (1) O-freie Rang-7-Raeume + andere Anker mit Mz=0 testen;
                   Vorhersage: offen, Tabellenwert: 4251578 Opus-Familienraeume.
                   (2) Satz (H) mit Nr.-429-Verboten an Rang-8-Typen testen;
                   Vorhersage: offen, Tabellenwert: 312/319 Typen mit Paarverbot.
                   (3) Z2: Satz-2-Listentest auf 6-8 Richtungen je Baer-Block;
                   Vorhersage: offen, Tabellenwert: 1 Baer-Block 5/0 bei 6 Richtungen.
```
