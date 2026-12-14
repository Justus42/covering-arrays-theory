# IDEEN-FERN: Ideen, Zeugenfilter und Ausarbeitung zu R3/R4 (P5)

**Datum:** 08.12.2026 · **Agent:** Claude Code · **Auftrag:** [`AUFTRAG_IDEEN_R3R4_FERN.md`](auftraege/AUFTRAG_IDEEN_R3R4_FERN.md) · **Branch:** `claude/great-davinci-5qno3t`

**Status:** alles **C** (eigene Rechnung oder eigener Beweis, von keinem fremden Modell gelesen) oder **D** (Heuristik); je Aussage vermerkt. Keine Neuheitsbehauptung, keine Literaturrecherche. Die Tafel [`FERNZIEL.md`](FERNZIEL.md) ist unverändert. Negativbefunde an kleinen Fällen gelten für diese Fälle.

Skripte: [`scripts/fernziel/fern/`](../../scripts/fernziel/fern/), Ausgaben: [`fern/`](fern/). Läufe und Reproduktion: §7.

## 0. Ergebnis

Zehn Ideen, davon sechs verworfen, zwei offen, zwei überlebt. Aus den Überlebenden sind zwei Sätze mit Beweis entstanden (§4): **Satz G** (Struktur von Gruppenfärbungen, Z3) und **Satz H** (kalibriertes Hindernis für Z1). Keine der drei Zielfragen ist beantwortet; es gibt keine neue Schranke für eine Tabellenzelle.

| Nr. | Kürzel | Ziel | Art | Urteil | Zeuge oder Grenze |
|---|---|---|---|---|---|
| 1 | GERADEN | Z1 | unten | **verworfen** | Tabellen-Arrays `(4,6,4)` und `(5,7,5)` haben keine einzige volle Gerade; die Ungleichung gibt dort `d ≥ 0` |
| 2 | LOCH | Z1 | unten | **verworfen** | dieselben Arrays haben `H_0 = 6` und `H_0 = 0` Löcher; der Zusatzterm ist leer |
| 3 | ORIENTIERUNG | Z1 | Hindernis | **überlebt** → Satz H | `C_lin` für `q = 3, 4, 5`: `d = 0`, `H_0 = 0`, Gleichheit in der robusten Kette |
| 4 | C7-RÉDEI | Z1 | unten | **verworfen** (Stufe 1) | gemeinsame Geometrie nur in der Lift-Klasse (`(5,7,5)`: Stabilisator 125), dort schon behandelt; `(4,6,4)` und Rang-Arrays: Stabilisator 1 |
| 5 | FASER-KOORD | Z1, Z2 | oben | **verworfen** für `q ≤ 5` | vollständige Suche, 47 abelsche Gruppen: bestes `M` bei `n = q+2` ist 5, 9, 13; nötig wären 7, 13, 19. Grenze der Methode: Satz F |
| 6 | TENSOR-AG | Z2 | oben | **verworfen** | elliptische Tensor-Codes: 3,47 bis 4,44 Einheiten in allen Zellen mit `n ≥ 7`; Diagonale `q = 5`: 5725 gegen 5285 |
| 7 | K4-SCHÄRFE | Z2 | Struktur | **offen** | nur Messung (Geradenanteil am Exzess); Kernlemma nicht ausgearbeitet |
| 8 | GRUPPEN-STRUKTUR | Z3 (Z2) | Schranke | **überlebt** → Satz G | 0 Verstöße an 64.500 Zufallsmengen und an allen 33.396 Lösungen in 15 kleinen Gruppen; Gleichheit kommt vor |
| 9 | GRUPPEN-SONDE | Z3 | oben | **offen** | 62 Paare `(G, q)`, `q = 7…14`, `\|G\| ≤ 112`: keine Lösung über `q(q+1)/2`; Suche heuristisch |
| 10 | UNTERRAUM-LABELS | Z3 | oben | **verworfen** | gemischte Vektorraumpartition, `q = 5`, `t = 5`: 29,7 Einheiten gegen 1,8 (Tabelle); Dimensionszählung |

Einheit ist überall `u = q^{t−1}`.

**Nachtrag 08.12. (§9):** Abgleich mit [`R3_GRUPPEN_AUSSCHLUSS.md`](R3_GRUPPEN_AUSSCHLUSS.md) (PR 250): Satz G2 ist dieselbe Aussage wie dort §1 samt Zusatz, hier mit Beweistext; G1 und G3 kommen hinzu. Exakter Test der vollen affinen Gruppe: `q_min(AGL(1, s)) = 4, 5, 7, 11` für `s = 3, 4, 5, 7`, in jedem Fall `|G| < q_min²/2`.

Befund am Rand, der die Richtung für Z1 ändert (C): Die besten bekannten Arrays auf der Diagonale `t = q` sind **geradenfreie, (fast) perfekte 1-Überdeckungen** (`(5,7,5)`: kein Wort hat Hamming-Abstand ≥ 2 zum Array). Die besten Rang-Arrays liegen im anderen Regime: 7–14 % Löcher, 67–96 % des Exzesses auf vollen Geraden.

## 1. Bezeichnungen

`A ⊂ [q]^n`, `n = t + 2`, trifft jede 2-Fläche (Fläche = alle Wörter, die auf `n − 2` Koordinaten festgelegt sind; Orientierung = das freie Koordinatenpaar). `B = q^t`, `d = |A| − B`, `J = C(n, 2)`, `V = q^n − |A|`. Für `w ∉ A` ist `D(w)` die Zahl der Koordinaten `i`, für die die Gerade durch `w` in Richtung `i` einen Punkt von `A` trägt; `H_0 = #{w ∉ A : D(w) = 0}` (Wörter mit Hamming-Abstand ≥ 2 zu `A`). `π_i` vergisst die Koordinate `i`. Für eine Fläche `F` ist `m_F = |A ∩ F|`, und `a_F`, `b_F` zählen die belegten Zeilen und Spalten. `E` ist die Zahl der leeren Flächen (bei Arrays `E = 0`).

Zielfragen wie im Auftrag: **Z1** (`t = q`, alle Arrays, unten), **Z2** (Lücke 1 gegen 2 bis 3), **Z3** (alle Alphabete).

## 2. Phase 1: Ideen

Jeweils: Zielfrage · Mechanismus · neuer Input gegenüber „Geschlossen“ · Bestfall · kleinster Testfall mit Vorhersage (vor der Rechnung notiert).

### 1. GERADEN (Vorüberlegung 1)

- **Ziel:** Z1.
- **Mechanismus:** Für jedes Array und jede Orientierung `F = {j, k}` gilt `d ≥ (q−1)(|π_F(L_j)| + |π_F(L_k)|)`, `L_j` = volle Geraden in Richtung `j` (eine Fläche mit voller Gerade hat `≥ q` Punkte, mit zweien `≥ 2q − 1`). Dichotomie: viele volle Geraden geben `d` groß; für wenige braucht man ein zweites Argument.
- **Neuer Input:** K4 außerhalb der Rangklasse.
- **Bestfall:** `d ≥ c q^{t−1}` im gemeinsamen Grenzwert `t = q → ∞`.
- **Testfall:** Tabellen-Arrays `(4,6,4)`, `(5,7,5)`. Vorhersage: wenige oder keine vollen Geraden, weil im B2-Extremalprofil die reichen Flächen Permutationsmuster tragen (`q` Punkte paarweise im Abstand 2), keine Geraden (D); dann ist der zweite Ast genau die offene Frage.

### 2. LOCH

- **Ziel:** Z1.
- **Mechanismus:** `Σ_{w∉A} (D(w) − 1)_+ = T − V + H_0` mit `T = Σ D`. Mit `T ≥ n((q−1)B − d)` und D9 (`C ≤ qJd`) folgt `d (qJ + n − 1) ≥ B (n(q−1) + 1 − q²) + H_0`; bei `n = q + 2` ist der Vorfaktor von `B` gleich `q − 1`. Ohne `H_0` ist das die B2-Ordnung `(2 − o(1)) q^{t−2}`.
- **Neuer Input:** Die Löcher `H_0` stehen als eigener Term auf der rechten Seite (in B2 werden sie nach oben abgeschätzt und verworfen). Eine untere Schranke `H_0 ≥ c q^n` für Arrays mit kleinem `d` gäbe `d ≥ (c − o(1)) q^{t−1}`.
- **Bestfall:** Z1 mit Exponent `t − 1`.
- **Testfall:** `H_0` auf allen Zeugen-Arrays messen. Vorhersage: Rang-Arrays `H_0/q^n ≈ 10–15 %`; Tabellen-Arrays unbekannt, davon hängt die Idee ab.

### 3. ORIENTIERUNG

- **Ziel:** Z1, Variante „präzises Hindernis“.
- **Mechanismus:** Der lineare `[q+2, q]`-Code `C_lin` über `F_q`, dessen Prüfspalten alle `q + 1` Punkte von `PG(1, q)` durchlaufen (einer doppelt), hat genau `q^q` Wörter, ist eine perfekte 1-Überdeckung und trifft alle Flächen in `J − 1` von `J` Orientierungen. Frage: Welche Argumente überstehen diesen Zeugen, und zu welchem Preis je leerer Fläche?
- **Neuer Input:** ein ganzzahliger Beinahe-Zeuge statt des fraktionalen Gegenprofils D12; eine Preisrechnung für leere Flächen.
- **Bestfall:** eine scharfe Aussage, was ein Beweis von `d ≥ c q^{t−1}` benutzen muss.
- **Testfall:** `q = 3, 4, 5`. Vorhersage: `d = 0`, `H_0 = 0`, `E = (q−1) q^{q−1}`, alle leeren Flächen in einer Orientierung, Gleichheit in der um `E` erweiterten Kette.

### 4. C7-RÉDEI (Vorüberlegung 5)

- **Ziel:** Z1.
- **Mechanismus:** Polynommethode (Rédei, Stepanov, Jamison) auf die Treffermenge. Zweistufiger Filter: Stufe 1: Tragen die besten realen Arrays die gemeinsame Geometrie (Vereinigung von Nebenklassen), die die Methode braucht? Stufe 2: Gibt die Polynomschranke im Quotienten mehr als B2?
- **Neuer Input:** keiner, solange Stufe 1 scheitert („Polynommethode braucht gemeinsame Geometrie“ steht in der Liste).
- **Bestfall:** `d ≥ c q^{t−1}` in der Nebenklassen-Klasse.
- **Testfall:** Translationsstabilisator der Tabellen-Arrays und der besten Rang-Arrays. Vorhersage: `(5,7,5)` (Größe `34 · 125`) ist eine Nebenklassen-Vereinigung, die anderen nicht.

### 5. FASER-KOORD

- **Ziel:** Z1 und Z2 von oben, bei `n = q + 2`.
- **Mechanismus:** `q`-Mengen `Γ_1, …, Γ_n` in einer abelschen Gruppe `G`, `|G| = M`, mit `Γ_i + Γ_j = G` für alle `i ≠ j`. Mit Bijektionen `γ_i: [q] → Γ_i` ist jede Faser `{x : Σ γ_i(x_i) = h}` eine Treffermenge, also `CAN(n−2, n, q) ≤ ⌊q^n / M⌋`. Für `n ≤ q + 1` und Primzahlpotenz `q` leisten die Geraden von `F_q²` `M = q²` (das ist der Bush-OA).
- **Neuer Input:** Die Mengen hängen von der Koordinate ab; die Faser ist nicht permutationsinvariant, D8 greift nicht. Die Summenfaser ist der Sonderfall `Γ_i = S`.
- **Bestfall:** `M = q² − e` mit `e < 2q` gäbe Konstante `q e / M < 2` außerhalb der Rangklasse (Z2 (a)); `e = o(q)` widerspräche B2 nicht, wäre aber unter 1.
- **Testfall:** `(q, n) = (3,5), (4,6), (5,7)`, alle abelschen Gruppen. Schwellen: `M ≥ 7` (34 gegen `CAN = 33`), `M ≥ 13` (315 gegen Tabelle 340), `M ≥ 19` (4111 gegen Tabelle 4250). Vorhersage: verfehlt, weil nahezu volle Summenmengen für viele Paare Fast-Untergruppen der Ordnung `≈ q` verlangen (D).
- **Allgemeine Fassung:** `M` paarweise disjunkte Treffermengen in `[q]^n` (Färbung, jede Fläche trägt alle Farben), per SAT für `(3, 5)`.

### 6. TENSOR-AG (Vorüberlegung 4)

- **Ziel:** Z2 (c), Rangklasse bei `t ≥ q`.
- **Mechanismus:** RS-RATIONAL ist der Tensor-Code `C_0 ⊗ K²` mit `C_0` Reed–Solomon; er endet bei `n ≤ s + 1`. Ersetze `C_0` durch einen elliptischen Code (`n ≤ s + 1 + 2√s`): `T_i(x, y) = (x h_i, y h_i)`, `h_i = (1, x, y, x², xy, …)(P_i)`.
- **Neuer Input:** Geschlecht 1 statt 0; in der Liste steht nur „innerhalb der Rangklasse unter 2“.
- **Bestfall:** Konstante unter 3 für `t ≥ q`. Erwartung des Auftraggebers und meine Rechnung (D): `3 + O(1/s)`, weil die Zahl der skalaren Paare um den Faktor `s` fällt.
- **Testfall:** `s = 4, n = 7` (`q = t = 5`), Vergleich mit dem besten Rang-Array 5285; `s = 7, n = 7`, Vergleich mit RS-RATIONAL in derselben Zelle. Vorhersage: etwa eine Einheit über RS.

### 7. K4-SCHÄRFE

- **Ziel:** Z2.
- **Mechanismus:** K4 ist genau dann scharf, wenn für eine Orientierung alle Flächen ohne volle Gerade genau einen Punkt tragen. Messgröße: Anteil `(q−1)(|π_F L_j| + |π_F L_k|)/d`. Ein Kernlemma (D, nicht ausgearbeitet): Die exakte skalare Äquivalenz der Projektionen `π_F(U_j)`, `π_F(U_k)`, die RS-RATIONAL scharf macht, existiert in block-MDS-Codes nur für `n ≤ s + 1`.
- **Neuer Input:** Schärfemaß für K4 an realen Arrays.
- **Bestfall:** Erklärung, warum Konstante 2 an `n ≤ s + 1` hängt; Hinweis, wo bei `t ≥ q` zu suchen ist.
- **Testfall:** Anteil auf RS-RATIONAL, auf den besten Rang-Arrays und auf den elliptischen. Vorhersage: 1 für `t < q`, darunter auf der Diagonale.

### 8. GRUPPEN-STRUKTUR (Vorüberlegung 3)

- **Ziel:** Z3 (und Z2 für festes `q`).
- **Mechanismus:** Für `S ∋ 1`, `|S| = q`, `S·b·S = G` für alle `b`: drei Zählargumente. (a) Die Abbildung `(x, y) ↦ (y, y⁻¹xy)` erhält das Produkt; wo sie in `S × S` bleibt, hat das Produkt mindestens zwei Darstellungen. (b) `a g b = g⁻¹ ⇔ b g a = g⁻¹`; die Zahl der Lösungen ist eine Summe von Quadratwurzel-Anzahlen. (c) Hat `G` eine abelsche Untergruppe `N` vom Index 2, so überdecken für jedes `β ∈ N` zwei Mengen die Nebenklasse `G ∖ N`, die sich mit `β` gegenläufig verschieben; eine der beiden muss jede Nebenklasse eines Bildes ganz enthalten.
- **Neuer Input:** die Bedingung „für alle `b`“ wird benutzt (b, c); in der Liste steht nur der Rechenbefund bis Ordnung 60.
- **Bestfall:** `|G| ≤ (1/2 + o(1)) q²` für alle Gruppen. Realistisch: für Klassen von Gruppen, und eine Liste dessen, was ein Gegenbeispiel haben muss.
- **Testfall:** `SL(2,3)`, `q = 7` (alle Lösungen), alle Lösungen in Gruppen bis Ordnung 20, Zufallsmengen. Vorhersage: kein Verstoß; Gleichheit in kleinen Gruppen.

### 9. GRUPPEN-SONDE

- **Ziel:** Z3.
- **Mechanismus:** Für `G = N ⋊ H` mit abelschem `N` zerfällt `S β S ∩ (Nebenklasse)` in `|H|` Stücke `X_h · φ_h(β)`; für `N = F_Q`, `H ≤ F_Q^*` sind das Geraden mit `|H|` Steigungen, die `AG(2, Q)` überdecken müssen (Blockademengen). Für `|H| = 2` erzwingt das Verschwendung um den Faktor 2 (Satz G3); für `|H| ≥ 3` nicht offensichtlich. Der Verlust der „Diagonalstücke“ ist nur `≈ q²/(2|H|)` (D).
- **Neuer Input:** `q ≥ 8` und Gruppen bis Ordnung 112 (bisher: `q ≤ 7`, Ordnung ≤ 60).
- **Bestfall:** eine Gruppe mit `|G| > q(q+1)/2`; das wäre ein Gegenbeispiel zur abelschen Marke und ein Fingerzeig für `γ(q)`.
- **Testfall:** `q = 8`, Ordnungen 39 bis 57. Vorhersage: offen; für Dieder- und dizyklische Gruppen sicher keine Lösung (G3).

### 10. UNTERRAUM-LABELS (Vorüberlegung 2)

- **Ziel:** Z3.
- **Mechanismus:** Die Rang-Konstruktion benutzt als Symbole die Punkte von `PG(1, s)`, also eine Partition von `K²` in Geraden. Ersetze sie durch eine Vektorraumpartition von `K^m` mit `q` Teilen: `A = {b : ∃ c ∈ C ∖ 0, c_i ∈ V_{b_i}}`. Gemischte Dimensionen geben Teilezahlen `q`, bei denen `q − 1` keine Primzahlpotenz ist (z. B. `F_2^4`: 4 Ebenen und 3 Punkte, `q = 7`).
- **Neuer Input:** gemischte Partitionen; in der Liste stehen nur Produktalphabete und `PG(d−1, s)`.
- **Bestfall:** `γ(q) = O(1/q)` für `q` aus Teilezahlen gemischter Partitionen.
- **Testfall:** `F_2^3` = eine Ebene + 4 Punkte, `q = 5`, `n = 7`; `F_2^4`, `q = 7`, `n = 5`. Vorhersage: gescheitert, weil Wörter mit vielen großen Teilen schon aus Dimensionsgründen in `A` liegen.

## 3. Phase 2: Zeugenfilter

Gates vor den Läufen: `sha256sum -c verifiers/SHA256SUMS` 3/3, `git diff origin/main -- verifiers/` leer, `test_verifiers.py` 23/23.

### 3.1 Messwerte an realen Arrays (Ideen 1, 2, 3, 7)

Ausgabe: [`fern/array_statistik.txt`](fern/array_statistik.txt). Auf jedem Array wurden zusätzlich geprüft: `C = Σ_F (a_F b_F − m_F)` auf zwei Wegen gezählt (16/16 gleich), D9 (`C ≤ qJd`), die Lochidentität, `T ≥ n((q−1)B − d)`.

| Array | `q, t` | `N` | `d/u` | `H_0/q^n` | volle Geraden je Richtung | Geradenanteil an `d` | `d_min` aus LOCH (ohne `H_0`) |
|---|---|---|---|---|---|---|---|
| Tabelle `(4,6,4)` | 4, 4 | 340 | 1,312 | 0,0015 (`H_0 = 6`) | 0 | 0 | 11,9 (11,8) |
| Tabelle `(5,7,5)` | 5, 5 | 4250 | 1,800 | 0 | 0 | 0 | 112,6 (112,6) |
| b2 `s=2, n=5` | 3, 3 | 45 | 2,000 | 0,074 | 3 | 0,667 | 2,1 (1,6) |
| b2 `s=3, n=6` | 4, 4 | 466 | 3,281 | 0,098 | 28–45 | 0,957 | 18,0 (11,8) |
| b2 `s=4, n=7` | 5, 5 | 5285 | 3,456 | 0,137 | 220–252 | 0,859 | 208,9 (112,6) |
| b2 `s=2, n=6` | 3, 4 | 169 | 3,259 | 0,022 | 19–23 | 0,909 | 6,8 (6,5) |
| b2 `s=3, n=7` | 4, 5 | 1900 | 3,422 | 0,062 | 124–133 | 0,829 | 79,5 (68,3) |
| b2 `s=3, n=5` | 4, 3 | 100 | 2,250 | 0,141 | 4–8 | 1,000 | – |
| b2 `s=4, n=5` | 5, 3 | 165 | 1,600 | 0,307 | 5 | 1,000 | – |
| RS-RATIONAL `s=5, n=5` | 6, 3 | 276 | 1,667 | 0,386 | 6 | 1,000 | – |
| RS-RATIONAL `s=7, n=5` | 8, 3 | 624 | 1,750 | 0,502 | 8 | 1,000 | – |
| elliptisch `s=4, n=7` | 5, 5 | 5725 | 4,160 | 0,135 | 265–425 | 0,754 | 207,7 (112,6) |
| elliptisch `s=5, n=7` | 6, 5 | 13536 | 4,444 | 0,214 | 456–726 | 0,974 | – |
| `C_lin`, `q = 3 / 4 / 5` (kein Array) | `t = q` | `q^q` | 0 | 0 | 0 | – | `E = 18 / 192 / 2500` leere Flächen |

„Geradenanteil“ ist `max_F (q−1)(|π_F L_j| + |π_F L_k|)/d`. Die RS-RATIONAL-Arrays für `n = 5` sind die fünf Punkte auf einem Kegelschnitt aus dem Lauf zu Idee 6 (Größe gleich der Formel aus `r3r4_rs_rational.py`). Flächengrößen der Tabellen-Arrays: `(4,6,4)`: `m_F = 1, 2, 3, 4` in 2681, 1059, 99, 1 Flächen; `(5,7,5)`: 47750, 12375, 5250, 250.

### 3.2 Urteile zu Z1

**1. GERADEN: verworfen.** Die Ungleichung ist auf allen 13 Arrays erfüllt. Auf beiden Tabellen-Arrays ist ihre rechte Seite 0: Es gibt in keiner Richtung eine volle Gerade. Das fraktionale Gegenprofil `δ = 2/q` erfüllt sie ebenfalls mit `L = ∅`. Der Ast „wenige volle Geraden“ der Dichotomie ist damit die ganze Frage; die Idee liefert nichts über B2 hinaus. Reichweite: Befund für `q = 4, 5`.

**2. LOCH: verworfen als Schrankenweg.** Die Ungleichung gilt (Satz H1) und ist auf allen Arrays erfüllt. Der Zusatzterm trägt auf den Rang-Arrays (25–46 % der rechten Seite auf der Diagonale), aber nicht dort, wo es darauf ankommt: `H_0 = 6` bei `(4,6,4)` und `H_0 = 0` bei `(5,7,5)`. Es gibt also reale Arrays mit `d = 1,3 u` und `1,8 u` ohne Löcher; eine untere Schranke für `H_0` bei kleinem `d` kann es für `q = 4, 5` nicht geben. Bleibender Wert: die Umformulierung (ein Array mit `d = O(q^{t−2})` hat `H_0 = O(q^{n−1})`) und die Messung.

**3. ORIENTIERUNG: überlebt.** Vorhersage exakt bestätigt für `q = 3, 4, 5` (`C_lin` über `F_3`, `F_4`, `F_5`): `|C_lin| = q^q`, `H_0 = 0`, `D ∈ {1, 2}`, alle leeren Flächen in einer Orientierung (`E = 18, 192, 2500`), `m_F ∈ {0, 1, q}`, Gleichheit `q E = (q−1) q^q` in der robusten Kette. Ausarbeitung: Satz H (§4.2).

**4. C7-RÉDEI: verworfen in Stufe 1.** Ausgabe: [`fern/stabilisator.txt`](fern/stabilisator.txt). Translationsstabilisator in der gegebenen Symbolbenennung: `(5,7,5)`: 125 in `Z_5^7`; `(4,6,4)`: 1 in `Z_4^6` und 1 in `(Z_2²)^6`; beste Rang-Arrays `s = 3, n = 6` und `s = 4, n = 7`: 1. Das Array `(5,7,5)` ist die Lift-Bauart dieses Repos (34 Nebenklassen eines dreidimensionalen Unterraums, Quotient: 34 Punkte in `AG(4, 5)`); für diese Klasse steht die Blockademengen-Rechnung schon in `THEOREMS.md` §1 und auf der Tafel (R4, „Lift“), und ihre Größenordnung ist `Θ(q^t)`. Für allgemeine Arrays fehlt die Geometrie. Stufe 2 wurde nicht gerechnet. Einschränkung: Die Symbolbenennung je Spalte ist frei; geprüft ist nur die gegebene.

### 3.3 Urteil zu 5. FASER-KOORD: verworfen für `q ≤ 5`, Grenze Satz F

Ausgabe: [`fern/faser_koord.txt`](fern/faser_koord.txt). Vollständige Suche: Ecken = `q`-Mengen mit 0, Kante = volle Summenmenge, größte Familie `n_max(G)` (Clique, Wiederholung erlaubt, wenn `S + S = G`).

| `q` | Ziel `n` | Schwelle `M` | größtes `M` mit `n_max ≥ q + 2` | Schranke daraus | `n_max` an und über der Schwelle | Satz F erlaubt |
|---|---|---|---|---|---|---|
| 3 | 5 | 7 | 5 (`Z_5`, Summenfaser) | 48 (`CAN = 33`) | `Z_7`: 3; Ordnung 8: 1–2; `Z_3²`: 4 | `M ≤ 7` |
| 4 | 6 | 13 | 9 (`Z_9`, `Z_3²`) | 455 (Tabelle 340) | `Z_10`: 5; `Z_13`: 3; `Z_14`…`Z_16`: 2; `Z_2^4`: 5 | `M ≤ 13` |
| 5 | 7 | 19 | 13 (`Z_13`) | 6009 (Tabelle 4250) | `Z_14`: 6; `Z_2^4`: 6; `Z_19`…`Z_21`: 3; `Z_5²`: 6 | `M ≤ 21` |

Die Vorhersage trifft zu. Die Familien enden bei `n = q + 1`, sobald `M` über der Summenfaser liegt. Positivkontrollen des Mechanismus (gebaut, beide Verifizierer, §3.7): `Z_10`, `q = 4`, `n = 5`: 101 Zeilen; `Z_2^4`, `q = 5`, `n = 6`: 976 Zeilen; `Z_5²`, `q = 5`, `n = 6`: 625 Zeilen (OA).

**Satz F (Grenze der Methode, C).** Sei `G` abelsch, `|G| = M`, `Γ_1, …, Γ_n ⊂ G` mit `|Γ_i| = q` und `Γ_i + Γ_j = G` für `i ≠ j`; `e = q² − M`. Dann gilt:

1. Für jeden nichttrivialen Charakter `χ` und `i ≠ j`: `|Γ̂_i(χ)| · |Γ̂_j(χ)| ≤ e`, wobei `Γ̂_i(χ) = Σ_{a ∈ Γ_i} χ(a)`.
2. `n q (M − q) ≤ (M − 1) · max(n e, q² + (n − 1) e²/q²)`.
3. Für `e = 0` folgt `n ≤ q + 1`. Für `n ≥ q + 2` folgt `e ≥ q − 1`, also `M ≤ q² − q + 1` und Konstante `q e / M ≥ 1 − O(1/q)`.

*Beweis.* (1) Mit `r(g) = #{(a, b) ∈ Γ_i × Γ_j : a + b = g} ≥ 1` ist `Γ̂_i(χ) Γ̂_j(χ) = Σ_g r(g) χ(g) = Σ_g (r(g) − 1) χ(g)`, weil `Σ_g χ(g) = 0`; der Betrag ist höchstens `Σ_g (r(g) − 1) = q² − M`. (2) Parseval gibt `Σ_{χ ≠ 1} |Γ̂_i(χ)|² = q(M − q)`. Für festes `χ ≠ 1` sei `a_1` der größte der Beträge `|Γ̂_i(χ)|`. Ist `a_1² ≤ e`, so ist `Σ_i |Γ̂_i(χ)|² ≤ n e`. Sonst sind nach (1) alle anderen höchstens `e/a_1`, also `Σ_i ≤ a_1² + (n−1) e²/a_1²`; das ist konvex in `a_1² ∈ [e, q²]`, also höchstens `max(n e, q² + (n−1) e²/q²)`. Summe über `i` und `χ ≠ 1`. (3) `e = 0`: `n q (q² − q) ≤ (q² − 1) q²`, also `n ≤ q + 1`. Für `n = q + 2` und `e ≤ q − 2` ist `n e < q²`, die rechte Seite also `(q² − e − 1)(q² + (q+1) e²/q²)`; die Differenz linke minus rechte Seite ist bei `e = q − 2` gleich `q² − 1 + 4/q − 4/q² > 0` und wächst, wenn `e` fällt (Zuwachs je Schritt mindestens `2q − (q+1)(q−2)²/q² > 0`). Für größeres `n` enthält die Familie eine mit `n = q + 2`. ∎

Nachgerechnet für `q ∈ {3, 4, 5, 7, 8, 9, 11, 16, 25, 49, 101}`: größtes zulässiges `M` bei `n = q + 2` ist genau `q² − q + 1`. Satz F schließt also die Schwellen 13 (`q = 4`) und 19 (`q = 5`) nicht aus; das tut erst die Suche. **Was offen bleibt:** abelsche Familien mit `q − 1 ≤ e < 2q` für großes `q` (Konstante zwischen 1 und 2) sind weder gebaut noch widerlegt; nicht abelsche Gruppen und Färbungen ohne Gruppe sind nicht erfasst.

**Allgemeine Fassung (Färbung des Würfels, `q = 3`, `n = 5`).** Skript [`polychrom_n.py`](../../scripts/fernziel/fern/polychrom_n.py), Ausgabe [`fern/polychrom_n.txt`](fern/polychrom_n.txt). `M = 5`: lösbar, Klassengrößen 45, 45, 47, 47, 47 (die Summenfaser hat 48 bis 49). `M = 6`: nach 613 s (Glucose) und nach 1500 s (CaDiCaL) ohne Antwort. `M = 7`: nach 600 s ohne Antwort. Offen heißt hier: kein Befund. Wegen `CAN(3, 5, 3) = 33` wäre auch `M = 7` keine neue Schranke.

### 3.4 Urteil zu 6. TENSOR-AG: verworfen

Ausgaben: [`fern/ell_tensor.txt`](fern/ell_tensor.txt), [`fern/ell_tensor_gross.txt`](fern/ell_tensor_gross.txt). Exakte Aufzählung aller `q^n` Wörter; je Zelle bis zu 60 Paare (Kurve, Punktauswahl), Minimum angegeben. Kontrolle: die RS-Zellen treffen die Formel aus `r3r4_rs_rational.py` (4/4).

| `s, n` | `q, t` | `q^t` | K4 | RS-RATIONAL | elliptisch (bestes) | bestes Rang-Array b2 |
|---|---|---|---|---|---|---|
| 4, 7 | 5, 5 | 3125 | 4125 (1,600) | – (`n > s + 1`) | **5725 (4,160)** | 5285 (3,456) |
| 5, 7 | 6, 5 | 7776 | 9936 (1,667) | – | 13536 (4,444) | – |
| 7, 7 | 8, 5 | 32768 | 39936 (1,750) | 41896 (2,229) | **46992 (3,473)** | – |
| 8, 7 | 9, 5 | 59049 | 70713 (1,778) | 73593 (2,217) | 82233 (3,534) | – |
| 5, 9 | 6, 7 | 279936 | 357696 (1,667) | – | 479796 (4,284) | – |
| 7, 9 | 8, 7 | 2097152 | 2555904 (1,750) | – | 3144296 (3,995) | – |

In Klammern der Exzess in Einheiten `u`. Für `n = 5` liegen fünf Punkte in allgemeiner Lage auf einem Kegelschnitt; dort ist „elliptisch“ gleich RS und trifft K4 (`s = 4, 5, 7`), das ist kein Test. Ab `n = 7` liegt der elliptische Bau in derselben Zelle 1,24 bis 1,32 Einheiten über RS-RATIONAL (`s = 7, 8`) und auf der Diagonale `q = 5` über dem besten bekannten Rang-Array. In keiner Zelle unter 3,47. Die Erwartung „eher 3 als 2“ ist bestätigt; für Z2 (c) (Konstante unter 3 bei `t ≥ q`) gibt Geschlecht 1 nichts. Vier der Arrays sind gebaut und dual verifiziert (§3.7). Reichweite: `s ≤ 8`; über Geschlecht ≥ 2 und über nicht-Tensor-Codes ist nichts gesagt.

### 3.5 Urteil zu 7. K4-SCHÄRFE: offen

Die Messung (Tabelle §3.1, Spalte „Geradenanteil“) bestätigt die Vorhersage: Für `t < q` ist K4 auf allen vier Rang-Arrays exakt scharf (Anteil 1,000). Auf der Diagonale und darüber tragen volle Geraden 67–96 % des Exzesses der besten Rang-Arrays, bei den elliptischen 75–97 %. Das Kernlemma ist nicht ausgearbeitet und nicht geprüft. Grund: Phase 3 ist auf zwei Überlebende begrenzt, und eine Sonde dafür (Überlappung der Projektionen `π_F(U_j)`) hätte neuen Code gebraucht. Kein Urteil über die Idee.

### 3.6 Urteile zu Z3

**8. GRUPPEN-STRUKTUR: überlebt.** Ausgabe: [`fern/gruppen_satz_check.txt`](fern/gruppen_satz_check.txt). G1 auf 64.500 Zufallsmengen in 21 Gruppen (Ordnung 6 bis 56): 0 Verstöße, 7713-mal Gleichheit. G2 und G3 auf allen Lösungen `S` in 15 Gruppen bis Ordnung 20 (vollständige Aufzählung, 38 Paare `(G, q)`, davon 23 mit Lösungen, zusammen 33.396 Lösungen): 0 Verstöße; Gleichheit in G2 bei `Q_8`, `q = 4`, in G3 bei `S_3`, `D_4`, `Q_8`, `D_5`, `Z_8 ⋊ Z_2`. `SL(2,3)`, `q = 7`: 28 Lösungen mit `1 ∈ S`, kleinster Schlupf 5,5 (G1) und 32 (G2). Ausarbeitung: Satz G (§4.1).

**9. GRUPPEN-SONDE: offen.** Ausgabe: [`fern/gruppen_sonde.txt`](fern/gruppen_sonde.txt). Simuliertes Abkühlen, Zielfunktion `f = Σ_b |G ∖ S b S|`, 30 Neustarts × 40.000 Züge je Paar. Positivkontrollen: `Z_21` und `SL(2,3)` bei `q = 7` werden gelöst (`f = 0`, in Python nachgeprüft; `SL(2,3)` hat nur 28 Lösungen unter 100.947 Mengen). In allen 62 Paaren mit `q(q+1)/2 < |G| ≤ q² − q + 1` (28 Gruppen, Ordnung 39 bis 112, darunter `AGL(1,7)`, `GL(2,3)`, `F_16 ⋊ C_3`, `F_8 ⋊ C_7`, `F_16 ⋊ C_5`, `Z_13 ⋊ Z_6`) bleibt `f ≥ 152`; die Bestwerte ändern sich zwischen 12.000 und 1,2 Millionen Zügen kaum. Belegart: heuristische Suche erfolglos. Für die 10 Gruppen der Liste mit abelscher Untergruppe vom Index 2 (sieben Diedergruppen, `Z_11 ⋊ Z_4`, `Z_3 ⋊ Z_16`, `Z_7 ⋊ Z_8`) ist Unlösbarkeit durch G3 bewiesen, für die 3 Gruppen ungerader Ordnung durch G2. Für die übrigen 15 ist nichts bewiesen.

**10. UNTERRAUM-LABELS: verworfen.** Ausgabe: [`fern/unterraum_labels.txt`](fern/unterraum_labels.txt). Je Fall 200 zufällige Codes `C` mit `dim C = (n−2)(m − d_min) + 1`.

| Fall | `q, t` | bestes `\|A\|` | Exzess | Vergleich |
|---|---|---|---|---|
| Kontrolle: `F_2²`, 3 Punkte | 3, 3 | 51 | 2,67 `u` | bestes Rang-Array 45 (nicht optimiert, nur Zufall) |
| Kontrolle: Spread von `F_2^4` | 5, 3 | 263 | 5,52 `u` | bestes Rang-Array 165 |
| `F_2³`: Ebene + 4 Punkte | 5, 5 | 21691 | **29,7 `u`** | Tabelle 4250 (1,8 `u`), Rang 5285 |
| `F_2^4`: 4 Ebenen + 3 Punkte | 7, 3 | 3515 | **64,7 `u`** | OA 343 |

Grenze (C): Für jedes Wort `b` ist `dim (C ∩ ∏ V_{b_i}) ≥ Σ_i (d_{b_i} − d_min) + 1 − 2(m − d_min)`. Jedes Wort mit `Σ_i (d_{b_i} − d_min) ≥ 2(m − d_min)` liegt also in `A`, gleich welches `C`. Bei gemischten Dimensionen ist das für `n → ∞` fast jedes Wort; für `F_2³`, `n = 7` sind es 2605 Wörter (`0,83 q^t`). Gleiche Dimensionen erzwingen einen Spread, also `q − 1` Primzahlpotenz. Die Zufallscodes sind nicht optimiert; der Abstand zu den Kontrollen (Exzess 29,7 und 64,7 gegen 2,7 und 5,5 Einheiten bei gleicher Zufallswahl) und die Dimensionszählung tragen das Urteil.

### 3.7 Gebaute Arrays (Positivkontrollen, keine Rekorde)

Ausgabe: [`fern/verify.txt`](fern/verify.txt). Acht Arrays, je `ca_verify` und `verify_independent.py` mit Rückgabewert 0, Negativkontrolle (Zeilen mit Präfix `0 0` entfernt) von beiden abgelehnt. Nichts liegt in `results/`; die Arrays entstehen aus den Skripten neu (§7).

## 4. Phase 3: Ausarbeitung

### 4.1 Satz G: Struktur von Gruppenfärbungen (C)

`G` endliche Gruppe, `S ⊂ G`, `|S| = q`. `sq(u) = #{h ∈ G : h² = u}`, `inv(G)` = Zahl der Involutionen.

**Satz G1 (Konjugationsdefekt; für jede Teilmenge).** Sei `δ_2(S)` die Zahl der Paare `(x, y) ∈ S²` mit `y⁻¹ x y ∉ S` und `x y x⁻¹ ∉ S`. Dann `|S · S| ≤ (q² + q + δ_2(S))/2`.

*Beweis.* Sei `P = S × S`, `π(x, y) = xy`, `P' = {(x, y) ∈ P : y⁻¹xy ∈ S}` und `σ: P' → P`, `σ(x, y) = (y, y⁻¹xy)`. Dann `π ∘ σ = π`, und `σ` ist injektiv (`x = y z y⁻¹`). Entsprechend `P'' = {(x, y) : xyx⁻¹ ∈ S}`, `τ(x, y) = (xyx⁻¹, x)`, `π ∘ τ = π`, `τ` injektiv. Sei `U` die Menge der `g ∈ S·S` mit genau einer Darstellung `g = xy`. Liegt diese in `P'`, so ist `σ(x, y)` eine Darstellung von `g`, also `σ(x, y) = (x, y)` und `x = y`; ebenso für `P''`. Jedes `g ∈ U` gehört also zu einem Diagonalpaar oder zu einem Paar außerhalb `P' ∪ P''`: `|U| ≤ q + δ_2`. Alle anderen `g` haben mindestens zwei Darstellungen: `|S·S| ≤ |U| + (q² − |U|)/2 = (q² + |U|)/2`. ∎

*Folgerungen.* (a) Ist `S` unter Konjugation mit seinen eigenen Elementen abgeschlossen (`y⁻¹ x y ∈ S` für `x, y ∈ S`; etwa `S` kommutativ oder `S` Vereinigung von Konjugationsklassen), so `|S·S| ≤ q(q+1)/2`. (b) Aus `S · S = G` folgt `|G| ≤ (q² + q + δ_2(S))/2`. Für `|G| ≥ c q²` mit `c > 1/2` müssen mindestens `(2c − 1) q² − q` Paare `(x, y) ∈ S²` beide Konjugierte außerhalb von `S` haben.

**Satz G2 (Quadratwurzeln).** Gilt `g⁻¹ ∈ S g S` für jedes `g ∈ G` (insbesondere, wenn `S b S = G` für alle `b`), so

`2 |G| ≤ Σ_{a, b ∈ S} sq(a⁻¹ b) + #{g : (a g)² = 1 für ein a ∈ S} ≤ Σ_{a, b ∈ S} sq(a⁻¹ b) + q (1 + inv(G))`.

*Beweis.* Für `g ∈ G` sei `R_g = {(a, b) ∈ S² : a g b = g⁻¹}`, nach Voraussetzung nicht leer. Invertieren von `a g b = g⁻¹` gibt `b⁻¹ g⁻¹ a⁻¹ = g`, also `b g a = g⁻¹`: Mit `(a, b)` liegt `(b, a)` in `R_g`. Also `|R_g| ≥ 2`, außer `R_g` enthält ein Paar `(a, a)`; das heißt `a g a = g⁻¹`, gleichwertig `(a g)² = 1`. Daher `Σ_g |R_g| ≥ 2|G| − #{g : (ag)² = 1 für ein a ∈ S}`. Andererseits ist `Σ_g |R_g|` die Zahl der Tripel mit `a g b g = 1`; mit `h = g b` ist `a g b g = a h² b⁻¹`, also `h² = a⁻¹ b`: je Paar `(a, b)` genau `sq(a⁻¹ b)` Lösungen. Die Elemente `g` mit `(ag)² = 1` sind `g = a⁻¹ i`, `i² = 1`: höchstens `q(1 + inv(G))`. ∎

*Folgerungen.* (a) `|G|` ungerade: `sq ≡ 1`, `inv = 0`, also `|G| ≤ q(q+1)/2`. (b) Allgemein `|G| ≤ q(1 + inv(G)) + ½ Σ_{a ≠ b} sq(a⁻¹b)`. Für `|G| ≥ c q²`, `c > 1/2`, braucht man `Σ_{a ≠ b ∈ S} (sq(a⁻¹b) − 1) + 2q · inv(G) ≥ (2c − 1) q² − q`: viele Involutionen (`inv(G) ≳ (c − ½) q`) oder viele Quotienten `a⁻¹ b` mit mindestens zwei Quadratwurzeln.

**Satz G3 (abelsche Untergruppe vom Index 2).** Sei `N ≤ G` abelsch vom Index 2 und `S β S ⊇ G ∖ N` für jedes `β ∈ N`. Mit `α = |S ∩ N|` gilt `|G| ≤ 2 α (q − α) ≤ q²/2`.

*Beweis.* Wähle `τ ∈ G ∖ N`; `φ(x) = τ x τ⁻¹` ist ein Automorphismus von `N`. Schreibe `S = A ∪ B τ` mit `A, B ⊂ N`, `|A| = α`, `|B| = q − α`. Für `β ∈ N` liegen in `N τ` genau die Produkte `a β (bτ) = (a b β) τ` und `(bτ) β a = (b φ(a) φ(β)) τ` (benutzt: `N` abelsch). Mit `X = A B` und `Y = B φ(A)` lautet die Voraussetzung `X β ∪ Y φ(β) = N` für alle `β ∈ N`, gleichwertig `X ∪ Y ψ(β) = N` mit `ψ(β) = φ(β) β⁻¹`. Weil `N` abelsch ist, ist `ψ` ein Homomorphismus; sei `I` sein Bild. Für `z ∈ N ∖ X` folgt `z ∈ Y i` für alle `i ∈ I`, also `z I ⊂ Y`. Jede Nebenklasse `P` von `I` in `N` liegt daher ganz in `X` oder ganz in `Y`. Nun ist `|X ∩ P| ≤ N_P := #{(a, b) ∈ A × B : ab ∈ P}`, und wegen `b φ(a) = a b ψ(a) ∈ a b I` auch `|Y ∩ P| ≤ N_P`. Also `|P| ≤ N_P` für jede Nebenklasse, und `|N| = Σ_P |P| ≤ Σ_P N_P = α (q − α)`. ∎

*Folgerung.* Dieder-, verallgemeinerte Dieder-, dizyklische Gruppen, `Z_m ⋊ Z_2`, `N × Z_2` mit `N` abelsch: nie über `q²/2`, also unter der abelschen Marke `q(q+1)/2`.

**Was ein Gegenbeispiel zu `|G| ≤ (1/2 + o(1)) q²` haben müsste** (Antwort auf Vorüberlegung 3): gerade Ordnung; keine abelsche Untergruppe vom Index 2; `δ_2(S) ≥ (2c−1)q² − q`; viele Involutionen oder viele Quotienten mit mehreren Quadratwurzeln (G2 (b)). Dazu die Kollisionsungleichung des Auftrags: `(1/|G|) Σ_b Σ_g r_b(g)(r_b(g) − 1) ≥ (q² − q)²/(|G| − 1)`. Ich habe sie nachgerechnet; sie gilt für **jede** `q`-Menge in jeder Gruppe (Cauchy–Schwarz über die Konjugationsklassen, Links- und Rechtsquotienten gleich verteilt) und begrenzt `|G|` allein nicht. Ein Beweis der Schranke `1/2` für alle Gruppen ist hier nicht entstanden.

*Prüfung:* §3.6, Idee 8. *Status:* C; die Beweise sind kurz und elementar, aber von niemandem gegengelesen.

### 4.2 Satz H: kalibriertes Hindernis für Z1 (C)

**Satz H1 (robuste Kette).** Sei `A ⊂ [q]^n` mit `|π_i(A)| ≥ q^{n−2}` für alle `i` (das gilt, sobald `A` alle Flächen einer Orientierung durch `i` trifft), `E` die Zahl der leeren Flächen. Dann

`d (qJ + n − 1) + q E ≥ q^{n−2} (n(q−1) + 1 − q²) + H_0`.

Für `n = q + 2`: `d (qJ + q + 1) + q E ≥ (q − 1) q^q + H_0`.

*Beweis.* `T = Σ_{w ∉ A} D(w) = Σ_i (q |π_i(A)| − |A|) ≥ n((q−1)B − d)` (jede belegte Gerade mit `m` Punkten trägt `q − m` bei). `Σ_{w ∉ A} (D(w) − 1)_+ = T − (V − H_0)`. Wegen `(D − 1)_+ ≤ C(D, 2)` ist die linke Seite höchstens `C = Σ_F (a_F b_F − m_F)` (in jeder Fläche die Nichtpunkte mit belegter Zeile und Spalte). Für `m_F ≥ 1` ist `a_F, b_F ≤ min(m_F, q)` und damit `a_F b_F − m_F ≤ q (m_F − 1)`; für `m_F = 0` ist der Beitrag 0. Also `C ≤ q (J |A| − (J B − E)) = q (J d + E)`. Einsetzen von `V = (q² − 1) B − d`. ∎

**Satz H2 (Orientierungssatz).** Sei `q` Primzahlpotenz und `Θ` ein Graph auf `[n]` mit mindestens einer Kante und chromatischer Zahl `≤ q + 1`. Dann gibt es `A_Θ ⊂ [q]^n` mit `|A_Θ| = q^{n−2}`, das jede Fläche, deren Orientierung eine Kante von `Θ` ist, in genau einem Punkt trifft.

*Beweis.* Färbe `Θ` mit Punkten von `PG(1, q)`, wähle Vertreter `h_i ∈ F_q²` und setze `A_Θ = {x ∈ F_q^n : Σ x_i h_i = 0}`. Mindestens zwei Farben kommen vor, also `|A_Θ| = q^{n−2}`. Für eine Kante `{j, k}` sind `h_j, h_k` unabhängig; nach Wahl der übrigen Koordinaten hat `x_j h_j + x_k h_k = −Σ_{i ≠ j,k} x_i h_i` genau eine Lösung. ∎

**Satz H3 (`C_lin`).** Für `n = q + 2` und `Θ = K_n` ohne eine Kante `{j_0, k_0}` sei `C_lin = A_Θ` (alle `q + 1` Punkte kommen vor, einer doppelt). Dann: `d = 0`; `H_0 = 0` und `D(w) ∈ {1, 2}`, wobei `D = 2` genau für `(q − 1) q^q` Wörter; `E = (q − 1) q^{q−1}`, alle leeren Flächen haben die Orientierung `{j_0, k_0}`, die übrigen Flächen dieser Orientierung tragen `q` Punkte in Permutationslage; in H1 gilt Gleichheit.

*Beweis.* Das Syndrom `σ(w) = Σ w_i h_i` ist für `w ∉ C_lin` ungleich 0 und zu genau einem Punkt von `PG(1, q)` proportional; Ändern einer Koordinate dieser Farbe führt in den Code. Das ist eine Koordinate, oder zwei, wenn der Punkt der doppelte ist; letzteres für `(q − 1) q^{n−2}` Wörter. In der Orientierung `{j_0, k_0}` ist die Gleichung `x_{j_0} h + x_{k_0} h' = ρ` (`h' ∥ h`) genau dann lösbar, wenn `ρ ∥ h` oder `ρ = 0`, das sind `q^{q−1}` der `q^q` Flächen, dann mit `q` Lösungen. Gleichheit: `q E = (q − 1) q^q`. ∎

**Folgerung H4 (Kalibrierung).** Betrachte Ungleichungen der Form `d + λ E ≥ c · q^{t−1}`, gültig für alle `A` mit `|π_i(A)| ≥ B`, bei `n = q + 2`.

1. Jede solche Ungleichung hat `λ ≥ c/(q − 1)` (einsetzen von `C_lin`: `d = 0`, `E = (q−1) q^{t−1}`).
2. Die B2-artige Kette H1 hat `λ = q/(qJ + q + 1) = (2 + o(1))/q²` und `c = (2 + o(1))/q`: Sie ist auf `C_lin` scharf, die Kalibrierung also bestmöglich.
3. Ein Beweis von Z1 mit Exponent `t − 1` (konstantes `c`) muss jede leere Fläche mit mindestens `c/(q − 1)` Punkten bewerten, etwa das `(c q/2)`-fache dessen, was Kreuzungszählung und D9 leisten. In `C_lin` kostet eine leere Fläche in Wahrheit einen ganzen Punkt (die leeren Flächen sind disjunkt), aber kein Argument der bisherigen Kette sieht das.
4. Mit H2: Lässt ein Argument auch nur eine Orientierung aus, so beweist es bei `n = q + 2` nichts (`d = 0` ist dann erreichbar). Allgemein muss es eine Menge von Orientierungen benutzen, deren Graph chromatische Zahl `≥ q + 2` hat.

**Einordnung.** Das fraktionale Gegenprofil D12 zeigt, dass die Kreuzungsrechnung allein bei `δ = 2/q` endet. `C_lin` ist ein ganzzahliger Zeuge für dieselbe Grenze im relaxierten Problem und legt den Preis fest. Zusammen mit §3.1: Die besten realen Diagonal-Arrays (`H_0 ≈ 0`, keine vollen Geraden, `m_F ≤ 4`) liegen im selben Regime wie `C_lin`, nicht im Regime der Rang-Arrays. Ein neues Argument für Z1 muss perfekte Überdeckungen behandeln; Geraden- und Lochargumente (Ideen 1, 2) greifen dort nicht.

*Prüfung:* §3.2, Idee 3 (`q = 3, 4, 5`, exakt). *Status:* C.

## 5. Zu den Vorüberlegungen des Auftraggebers

1. **K4 für alle Arrays:** gilt, die Dichotomie ist aber leer: Tabellen-Arrays haben keine vollen Geraden (Idee 1). Die Aussage „das Extremalprofil besteht aus vollen Geraden“ trifft auf die realen Diagonal-Arrays nicht zu; in `C_lin` sind die reichen Flächen Permutationsmuster.
2. **Z3, Kosten je Buchstabe:** Gemischte Vektorraumpartitionen vermeiden die Kosten nicht, sie vervielfachen sie (Idee 10). Gruppenfasern umgehen den Label-Mechanismus ganz, sind aber in den Klassen von Satz G bei `q²/2` gedeckelt.
3. **Gruppenfärbungen:** Satz G; kein Beweis von `1/2` für alle Gruppen, Strukturliste in §4.1. Die Kollisionsungleichung gilt für jede Menge und bindet allein nicht. Abgleich mit PR 250 und exakter Test `AGL(1, s)`: §9.
4. **Elliptische Kurven:** gemessen 3,47 bis 4,44 Einheiten, in keiner Zelle unter RS-RATIONAL oder unter dem besten Rang-Array (Idee 6).
5. **C7:** scheitert in Stufe 1 außerhalb der Lift-Klasse (Idee 4).

## 6. Empfehlung

1. **Z1:** Untere Schranken über Geraden oder Löcher nicht weiter verfolgen. Der nächste sinnvolle Schritt ist eine Messreihe: `H_0`, Geraden und Flächengrößen für weitere Tabellen-Arrays nahe der Diagonale (soweit vorhanden), um zu sehen, ob „geradenfreie perfekte Überdeckung“ die Regel ist. Wenn ja, ist die Frage „wie teuer ist es, aus einer perfekten 1-Überdeckung der Größe `≈ q^q` alle leeren Flächen zu entfernen“ die richtige Fassung von Z1 (Satz H4).
2. **Z2:** FASER-KOORD in abelschen Gruppen für `q ≤ 5` beendet; elliptische Tensor-Codes beendet. Offen und billig: das Würfelmodell `(3, 5)` mit 6 Farben (SAT mit Symmetriebrechung und DRAT), als Test, ob Färbungen bei endlichem `n` über die Gruppenfasern hinauskommen.
3. **Z3:** Satz G von einem fremden Modell lesen lassen. Nach dem Nachtrag (§9) bleiben als Kandidaten: Gruppen gerader Ordnung mit vielen Quadratwurzeln **und ohne** abelsche Untergruppe vom Index 2 (`SL(2, p)`, `PSL(2, p)`), affine Untergruppen `F_Q ⋊ C_k` mit `Q` gerade oder `k` gerade, und Nebenklassenfärbungen. Die volle Gruppe `AGL(1, s)` ist nach §9.3 in den kleinen Fällen der schlechteste dieser Kandidaten.
4. **Tafel:** keine Änderung durch diesen Auftrag. Ob Satz G und Satz H als Zeilen (Status C) aufgenommen werden, entscheidet der Auftraggeber.

## 7. Läufe (Pflichtfelder nach `AGENTS.md` §2) und Reproduktion

Gemeinsam: Datum 08.12.2026, Phase Fernziel R3/R4 (P5, Zeugenfilter). Hardware: Intel Xeon 2,10 GHz, 4 Kerne, 15 GB, je Lauf ein Thread. Kein Lauf ist eine Tabellensuche; kein Array ist ein Kandidat für `results/`.

| Lauf-ID | Zielzelle | Modus / Algorithmus | Parameter, Seed | Laufzeit | Durchsatz | Bestwert | Belegart |
|---|---|---|---|---|---|---|---|
| `FERN-FASER` | `CA(N; q, q+2, q)`, `q = 3, 4, 5` | vollständige Cliquensuche über `q`-Mengen mit paarweise voller Summenmenge, 47 abelsche Gruppen | deterministisch, kein Seed; Deckel `n ≤ 8 / 10 / 7` | 6,4 s | bis 16 Mio. Knoten/s | `M = 5, 9, 13` → 48, 455, 6009 Zeilen; Schwellen 7, 13, 19 verfehlt | Rechnung exakt (vollständig); Bauart erfolglos, Ursache: Familien enden bei `n = q+1` |
| `FERN-POLY` | `CA(N; 3, 5, 3)` als Färbung mit `M` Klassen | SAT (Glucose 4, CaDiCaL 1.5.3 über python-sat) | `M = 5, 6, 7`; Limits 120 / 600 + 1500 / 600 s | 0 s / 613 s + 1500 s / 600 s | – | `M = 5` lösbar (kleinste Klasse 45); `M = 6, 7` ohne Antwort | SAT-Lösung; offen = kein Befund |
| `FERN-STAT` | 13 Arrays `(q, t) = (3,3)…(8,3)`, 3 Codes `C_lin` | exakte Zählung (numpy), Translationsstabilisator | – | 1,4 s + 1,5 s | – | `H_0 = 6` und `0`, keine volle Gerade in den Tabellen-Arrays; `C_lin`: Gleichheit | Rechnung exakt |
| `FERN-ELL` | `CA(N; n−2, n, s+1)`, `s = 3…8`, `n = 5, 7, 9` | Rang-Array aus Tensor-Code, exakte Aufzählung aller `q^n` Wörter (`rangbau.c`) | bis 60 Proben je Zelle, Seed `1000 s + n`; große Zellen 6 Proben | 93 s + 318 s | etwa 2 Mio. Wörter/s | Diagonale `q = 5`: 5725 (4,16 `u`); überall ≥ 3,47 `u` | Konstruktion, 4 Arrays dual verifiziert, nicht eingereicht; kein Rekord |
| `FERN-GRUPPE` | `CA(⌊q^n/|G|⌋; t, t+2, q)`, `q = 7…14` | simuliertes Abkühlen auf `Σ_b |G ∖ S b S|` (`gruppen_sonde.c`); Satzprüfung vollständig | 30 Neustarts × 40.000 Züge, Seed `100 |G| + q`; Prüfung: Seed 20261208 | 495 s + 4,4 s | 155.000 Züge/s | 62 Paare: bestes `f ≥ 152`; Kontrollen `f = 0` | heuristische Suche erfolglos (Ursache unbekannt außer G2, G3); Satzprüfung: Rechnung exakt |
| `FERN-LABEL` | `CA(N; 5, 7, 5)`, `CA(N; 3, 5, 7)` | Vereinigung von Zylindern, 200 Zufallscodes je Fall | Seed `20261208 +` Fallnummer | 2,2 s | – | 21691 und 3515 (29,7 `u`, 64,7 `u`) | Konstruktion erfolglos, Ursache: Dimensionszählung |
| `FERN-AGL` (Nachtrag) | `CA(⌊q^n/|G|⌋; t, t+2, q)`, `G = AGL(1, s)`, `s = 3…11`, und `A_5` | vollständige Tiefensuche über `S ∋ 1` mit Schnitt `|P b P| + q² − |P|² ≥ |G|` (`gruppen_exakt.c`); bei Zeitlimit Bergsteigen | Zeitlimit 900 s je Paar; Bergsteigen 40 Starts × 400 Züge, Seed `1000 s + q` | exakt 75 CPU-Minuten (vier Prozesse nebeneinander, 22 min Wanduhr, dazu `A_5` 10 min), Bergsteigen 8 min | 580.000 Knoten/s | `q_min = 4, 5, 7, 11` für `s = 3, 4, 5, 7`; `s = 8, 9`: keine Lösung bei `q = s`; `s = 11` und `A_5` (`q = 9`): Zeitlimit | Rechnung exakt (vollständig) für `s ≤ 7` und für `q = s` bei `s = 8, 9`; sonst offen (Zeitlimit) oder Heuristik |

Reproduktion (Repo-Wurzel; `S` ein Arbeitsverzeichnis):

```
sh scripts/fernziel/fern/faser_koord_lauf.sh > docs/fernziel/fern/faser_koord.txt
python3 scripts/fernziel/fern/ell_tensor.py --out $S/ell --samples 60 --cells 3:5,4:5,4:7,5:5,5:7,7:5,7:7,8:7 > docs/fernziel/fern/ell_tensor.txt
python3 scripts/fernziel/fern/ell_tensor.py --samples 6 --cells 5:9,7:9 > docs/fernziel/fern/ell_tensor_gross.txt
sh scripts/fernziel/fern/array_statistik_lauf.sh $S/CA_340_4_6_4.txt $S/ell > docs/fernziel/fern/array_statistik.txt
B=docs/fernziel/r3r4/b2; python3 scripts/fernziel/fern/stabilisator.py "Tabelle(4,6,4)":4:$S/CA_340_4_6_4.txt "Tabelle(5,7,5)":5:results/phase7/CA_4250_5_7_5.txt b2_s3_n6:4:$B/rang2_s3_n6.txt.gz b2_s4_n7:5:$B/rang2_s4_n7.txt.gz > docs/fernziel/fern/stabilisator.txt
python3 scripts/fernziel/fern/gruppen_satz_check.py > docs/fernziel/fern/gruppen_satz_check.txt
python3 scripts/fernziel/fern/gruppen_sonde.py 30 40000 > docs/fernziel/fern/gruppen_sonde.txt
python3 scripts/fernziel/fern/unterraum_labels.py > docs/fernziel/fern/unterraum_labels.txt
python3 scripts/fernziel/fern/gruppen_exakt.py 900 3,4,5              # ebenso 900 7, 900 8, 900 9, 900 11, 600 A5; Zeilen in fern/gruppen_exakt.txt
python3 scripts/fernziel/fern/polychrom_n.py 3 5 5 120            # ebenso 3 5 6 600, 3 5 7 600; Zeilen in fern/polychrom_n.txt
timeout 1500 python3 scripts/fernziel/fern/polychrom_n.py 3 5 6 1500 cadical153
sh scripts/fernziel/fern/verify_lauf.sh $S/arr $S/ell > docs/fernziel/fern/verify.txt   # nach faser_array.py, siehe verify.txt
```

`CA_340_4_6_4.txt` stammt aus ca-tools (Commit `35de174`, Pfad `table/arrays/`), SHA-256 `dd10b6b78b2e7c07ef31ddf92e71d2cf67ff590bc330a95e62dc7f27976de20b`; es liegt nicht im Repo. SHA-256 der Ausgaben: [`fern/SHA256SUMS`](fern/SHA256SUMS). Benötigt: `gcc`, Python 3 mit `numpy` und `python-sat`.

## 8. Grenzen dieses Berichts

- Satz F, G, H sind eigene Beweise ohne Gegenlesung (C). Die Zählprüfungen decken kleine Fälle.
- Die Gruppen-Sonde ist heuristisch; „keine Lösung gefunden“ ist kein Nichtexistenzbeweis.
- FASER-KOORD ist nur für abelsche Gruppen und `q ≤ 5` entschieden.
- Die Stabilisatorprüfung hängt an der Symbolbenennung.
- Idee 7 ist nicht gefiltert, nur gemessen.
- Aussagen über das „Regime“ der Tabellen-Arrays stützen sich auf zwei Arrays (`q = 4, 5`).
- §9.3 entscheidet `AGL(1, s)` nur für `s ≤ 7`; über das Wachstum von `q_min − s` sagen vier Werte nichts.

## 9. Nachtrag 08.12.: Abgleich mit `R3_GRUPPEN_AUSSCHLUSS.md` und exakter Test `AGL(1, s)`

Anlass: Hinweis des Auftraggebers nach der Abgabe. Gelesen ist [`R3_GRUPPEN_AUSSCHLUSS.md`](R3_GRUPPEN_AUSSCHLUSS.md) am Branch `claude/gruppen-ausschluss-1208` (PR 250, zum Zeitpunkt des Nachtrags nicht gemergt; der Link trägt erst danach). Rahmen wie dort: reguläre Gruppenfärbung, `S b S = G` für jedes `b`. Schreibweise: `ρ = sq`, `ρ(1) = 1 + inv(G)`.

### 9.1 Abgleich mit Satz G

| Aussage in PR 250 | Status dort | hier | Verhältnis |
|---|---|---|---|
| §1: `|G|` ungerade ⇒ `|G| ≤ q(q+1)/2` | B | G2, Folgerung (a) | dieselbe Aussage, dieselbe Paarung `(s, t) ↔ (t, s)`. Zwei Beweistexte, aber kein unabhängiger Beleg: beide stammen aus derselben Modellfamilie. |
| Zusatz: `|G| ≤ q ρ(1) + ½ Σ_{s≠t} ρ(s⁻¹t)` | C, ungelesen | G2, Folgerung (b) | identisch. Beweistext in §4.1; geprüft an allen 33.396 Lösungen in 15 Gruppen (0 Verstöße, Gleichheit bei `Q_8`, `q = 4`). Die erste Form von G2 ist schärfer: statt `q ρ(1)` steht `½ (q ρ(1) + #{g : (ag)² = 1 für ein a ∈ S})`. |
| §2: `AGL(1, s)` braucht `q − s = Ω(s^{1/3})` | C, kein Beweistext | nicht behandelt | §9.3 gibt exakte Werte für `s ≤ 7`; die beiden fehlenden Bausteine sind hier nicht geprüft. |
| – | – | G1 (Konjugationsdefekt), G3 (Index 2) | zusätzlich; in PR 250 nicht enthalten |

### 9.2 Was der Filter „gerade Ordnung, viele Quadratwurzeln“ noch durchlässt (C)

1. **Viele Quadratwurzeln reichen nicht.** Die Diedergruppe der Ordnung `2m` hat `ρ(1) = m + 1` oder `m + 2` (mehr als die Hälfte der Elemente sind Quadratwurzeln der Eins) und ist nach G3 trotzdem bei `q²/2` gedeckelt. Der Filter braucht die Zusatzbedingung „keine abelsche Untergruppe vom Index 2“. `SL(2, p)` und `PSL(2, p)` für `p ≥ 5` erfüllen sie.
2. **Bedingung an `S` (G1).** Aus `S·S = G` folgt `δ_2(S) ≥ 2|G| − q² − q`. Mengen, die unter Konjugation mit eigenen Elementen abgeschlossen sind (Vereinigungen von Konjugationsklassen, kommutative Mengen), scheiden in jeder Gruppe aus.
3. **Affine Untergruppen `F_Q ⋊ C_k`, `k | Q − 1`.** Sind `Q` und `k` ungerade, so ist die Ordnung ungerade: ausgeschlossen (PR 250 §1, G2 (a)). Es bleiben `Q` gerade (dann `k` ungerade; `ρ(1) = Q`, `ρ = 1` außerhalb der Translationen, `ρ = 0` auf den Translationen `≠ 1`; nachgerechnet für `F_8 ⋊ C_7`, `F_16 ⋊ C_3`, `F_16 ⋊ C_5`) und `Q` ungerade mit `k` gerade (`ρ(1) = Q + 1`). In beiden Fällen ist G2 leer: wegen `q² ≥ Qk` und `Q > k` ist `q > k`, also schon `q ρ(1) > Qk = |G|`. Für affine Gruppen muss ein Ausschluss aus der Geometrie kommen (Geradenbild in PR 250 §2), nicht aus Quadratwurzeln.
4. **Die Sonde (Idee 9) unter diesem Filter.** Von den 28 Gruppen sind 13 durch Beweis erledigt (3 ungerade, 10 mit abelscher Untergruppe vom Index 2). Die übrigen 15: volle affine Gruppen `AGL(1, 7)`, `AGL(1, 8) = F_8 ⋊ C_7`; affine Untergruppen `F_16 ⋊ C_3`, `F_16 ⋊ C_5`, `Z_13 ⋊ Z_4`, `Z_13 ⋊ Z_6`, `Z_17 ⋊ Z_4`; dazu `GL(2,3)`, `Z_5 ⋊ Z_8`, `Z_9 ⋊ Z_6`, `A_4 × Z_2²` und vier Produkte mit `Z_2`. In keiner fand die Sonde eine Lösung über `q(q+1)/2`. `SL(2, p)` und `PSL(2, p)` mit `p ≥ 5` (Ordnung 120 und 60 bei `p = 5`) waren nicht in der Liste.

### 9.3 Exakter Test: volle affine Gruppe `AGL(1, s)`

Skripte [`gruppen_exakt.c`](../../scripts/fernziel/fern/gruppen_exakt.c), [`gruppen_exakt.py`](../../scripts/fernziel/fern/gruppen_exakt.py); Ausgabe [`fern/gruppen_exakt.txt`](fern/gruppen_exakt.txt). Vollständige Tiefensuche über alle `S ∋ 1` (ohne Einschränkung, weil `g S h` die Eigenschaft erbt), Schnitt `|P b P| + q² − |P|² ≥ |G|` für jede Teilmenge `P` und jedes `b`. Kontrollen: Die Lösungszahlen stimmen mit der unabhängigen Aufzählung aus `gruppen_satz_check.py` überein (`SL(2,3)`, `q = 7`: 28; `A_4`: 20 und 372; `Z_5 ⋊ Z_4`, `q = 7`: 175; `D_8`, `q = 7`: 2408).

| `s` | `|G|` | keine Lösung (exakt) für `q =` | Lösung bei | `q_min` | `q_min − s` | `q(q+1)/2` bei `q_min` | `|G| / q_min²` |
|---|---|---|---|---|---|---|---|
| 3 | 6 | 3 | 4 | **4** | 1 | 10 | 0,375 |
| 4 | 12 | 4 | 5 | **5** | 1 | 15 | 0,480 |
| 5 | 20 | 5, 6 | 7 | **7** | 2 | 28 | 0,408 |
| 7 | 42 | 7, 8, 9, 10 | 11 | **11** | 4 | 66 | 0,347 |
| 8 | 56 | 8 | 14 (Bergsteigen) | 9 bis 14 | 1 bis 6 | – | – |
| 9 | 72 | 9 | – (bis 15 keine gefunden) | ≥ 10 | ≥ 1 | – | – |
| 11 | 110 | – (`q = 11` Zeitlimit) | – (bis 16 keine gefunden) | offen | – | – | – |

Befunde, je für die genannten Fälle:

- `q = s` reicht nie (`s = 3, 4, 5, 7, 8, 9`, exakt). Das ist die kleinste Form der Aussage aus PR 250 §2.
- In allen vier entschiedenen Fällen ist `|G| < q_min²/2`, also unter der abelschen Marke `q(q+1)/2`. Die volle affine Gruppe ist dort kein Gewinn gegenüber abelschen Gruppen und schlechter als `SL(2,3)` (`24/49 = 0,490`).
- `q_min − s = 1, 1, 2, 4`. Das widerspricht `Ω(s^{1/3})` nicht und belegt es nicht; vier Werte sagen nichts über das Wachstum.
- Die heuristischen Negativbefunde der Sonde für `AGL(1, 7)` (`q = 7, 8`) und `F_8 ⋊ C_7` (`q = 8`) sind damit exakt. Für `F_8 ⋊ C_7` bei `q = 9, 10` bleibt es bei Heuristik.

Für `s = 8, 9, 11` lief die exakte Suche bei `q = 9`, `10`, `11` in das Zeitlimit von 900 s: offen, kein Befund. Das Bergsteigen ist heuristisch; „keine gefunden“ ist dort kein Nichtexistenzbeweis.

### 9.4 Folge für Vorüberlegung 3

Unverändert kein Gegenbeispiel zu `|G| ≤ (1/2 + o(1)) q²` und kein Beweis. Die Kandidatenliste des Auftraggebers wird um eine Bedingung enger (keine abelsche Untergruppe vom Index 2, G3) und um eine Beobachtung ergänzt (volle affine Gruppe in kleinen Fällen unter `q²/2`). Erster Blick auf den Kandidaten `A_5 = PSL(2, 5)` (Ordnung 60, `ρ(1) = 16`, über der abelschen Marke bei `q ≤ 10`): `q = 8` exakt keine Lösung; `q = 9` Zeitlimit 600 s, offen; Bergsteigen findet bei `q = 9…13` keine Lösung und bei `q = 14` eine (`60/196 = 0,31`). Das ist Heuristik (D) und kein Urteil über `PSL(2, p)`; ein exakter Test für `q = 9, 10` braucht eine Suche mit Symmetriereduktion.

*Status:* §9.2 C (eigene Herleitung, ungelesen); §9.3 Rechnung exakt, wo so bezeichnet, sonst offen oder D.
