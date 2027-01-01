# Einreichungs-Bauplan: Überschussschranken für Covering Arrays (Stärke 4 unter der Bush-Schwelle, Diagonale `k = t + 2`)

01.01.2027 · Opus (Claude Code, Cloud-Sitzung) · Basis `main` @ `fcf00da` (nach Merge von #958) · nur Planung: keine Einreichung, kein Lean-Bau, keine Rechnung außer Vergleichswerten (§2.3).
Anlass: [GDR-Literaturzwischenwache 01.01.2027](LITERATURZWISCHENWACHE_2027-01-01_GDR.pdf), Aussagen 3 und 4 (Nachtrag 446).
Gelesen: THEOREMS Nr. 313, 315, 321, 326, 327, 336, 357 sowie die Zeilen „Ordnung“ und „Untergrenze B2“ in FERNZIEL; die Quelldokumente [R4_APLUS_HEBEN_OPUS](R4_APLUS_HEBEN_OPUS.md), [R4_MDS_MOONSHOT_FABLE](R4_MDS_MOONSHOT_FABLE.md) §3.2–3.5, [MDS_Q9_TABELLE_CA_OPUS](MDS_Q9_TABELLE_CA_OPUS.md) §3, [R3_DIAGONALE](R3_DIAGONALE.md) D1–D3, [R3_DIAGONALE_ZWISCHENBEREICH_DOT](R3_DIAGONALE_ZWISCHENBEREICH_DOT.md), [R3_TQ_ECKE_ASTRA](R3_TQ_ECKE_ASTRA.md) §§1–3; die Lean-Abnahmen zu open-conjecture-targets #62–#65; [PALOMAR_PREFLIGHT_MDS_Q9_OPUS](PALOMAR_PREFLIGHT_MDS_Q9_OPUS.md); `combinatorics-lean` @ `41d8fac` (README, `laguerre-arcs`, `bush-excess`); `open-conjecture-targets`, `ziele/can-464/lean/Can464` (Dateiköpfe und Zeilenzahlen).

## Empfehlung in drei Sätzen

1. **Zuerst „Diagonale `k = t + 2`“ einreichen.** Der Eintrag ist feldfrei und braucht keine Hypothese. Sein Kern ist in `open-conjecture-targets` schon als Lean bewiesen (B2, L1, L2/L3). Neu zu bauen sind nur die geschlossene Form von B2 mit Nr. 313 (klein) und, als zweite Stufe, die endliche Eckenschranke (6) aus Nr. 315.
2. **Danach „Stärke 4 unter der Bush-Schwelle“ als Fortsetzung von `laguerre-arcs`/Satz K.**
   - Kern ist Satz B (Nr. 327/336) allgemein, mit einer lokalen, in Lean definierbaren Kandidatenbedingung `K(q)`.
   - Für `q = 5` soll das Ergebnis unbedingt sein: `K(5)` kommt aus einem Rechenzertifikat, das noch zu messen ist.
   - Für `q = 9` gilt es unter der Klassifikationshypothese B7 aus `mds-q9`, für `q = 7` unter einer benannten Literaturhypothese.
   - Die Werte sind `646 / 2429 / 6597`, mit Symbolschnitt `CAN(t, q+t−2, q) ≥ q^t + c_q q^{t−4}`.
3. **Nicht aufnehmen:**
   - Nr. 326 und 328: Hilfsaussage bzw. Belegart C.
   - Nr. 321 als eigene Aussage: sie ist der Spezialfall `e = 0` von Satz B.
   - `t ≥ 5` bei `q = 9` (Nr. 336): hängt an den Ketten Nr. 324/325/330 und kollidiert bei `t = 5` mit Yu–Qian–Kuang.
   - Die endlichen Diagonalzellen 293 / 3430 / 49942: ihre Aufzählungszertifikate passen nicht in Palomars Kappen.

## 1. Inventar

Kürzel: `Δ(t, k, q) = CAN(t, k, q) − q^t`. Belegart nach THEOREMS. „Lean A“ bedeutet: bewiesen in Lean, abgenommen, Axiome nur `propext`, `Classical.choice`, `Quot.sound`.

### 1.1 Stärke 4 bzw. `k = q + t − 2` (GDR-Aussage 3)

| Nr. | Genaue Aussage | Voraussetzungen | Belegart | Lean vorhanden | Lean fehlt |
|---|---|---|---|---|---|
| 357 (Satz K, Grundlage) | Kein `(q+1)`-Bogen in einer Laguerre-Ebene ungerader Ordnung `q ≥ 7`. Also kein `OA(q⁴; 4, q+2, q)` mit Index 1 und `n ≤ q+t−3` für `t ≥ 4`, d. h. `CAN(t, q+t−2, q) ≥ q^t + 1` | `q` ungerade ≥ 7, feldfrei | B, **Lean A**, Palomar PALOMAR-2026-12-23-000114 | alles (`laguerre-arcs`, 5 Sätze) | – |
| 321 (Satz A⁺, Fable) | `CAN(4, q+2, q) ≥ q⁴ + q` (630, 2408, 6570). Mit exakten Symbolen in zwei Spalten gilt `N ≥ q⁴ + (q−1)q²` (725, 2695, 7209). Symbolschnitt: `CAN(t, q+t−2, q) ≥ q^t + q^{t−3}` | `q ≥ 5` ungerade, **jede Laguerre-Ebene der Ordnung `q` hat desarguessche Ableitungen**. Wahr für `q = 5, 7` (Ebenen eindeutig, Chen–Kaerlein) und `q = 9` (Steinke 1992, im Projekt nicht im Original gelesen). Der Beweis nutzt Segre 1955 | B (Gegenlese Gemini K2, K3, K8) | nein | alles; Segre fehlt in Mathlib |
| 326 (Lemma 1, Opus) | Enthält eine Symbolschicht eines `CA(q⁴ + d; 4, q+2, q)` eine miquelsche Laguerre-Ebene bis auf `r` Kreise, so gilt `(C(q+1,4) − μ)(d + r) ≥ μ(q⁴ − q³)` mit `μ = 2, 5, 9`. Bei `r = 0` folgt `d ≥ 77, 159, 262` | `q = 5, 7, 9`; **Strukturannahme** an eine Schicht, also keine globale Schranke; `μ` gerechnet über alle `q^{q−2}` Nebenklassen | B / `μ` B-r | nein | alles; `μ(9)` braucht 4,8 Mio. Nebenklassen als Zertifikat |
| 327 (Satz B, Opus) | Ist die Faser `W_ab` exakt (`q²` Zeilen) und ihre affine Ebene desarguessch, so gilt `d ≥ (q−1)q² − (C(q,3) − 1)(e_a + e′_b)`. Mit „keine exakte Faser ⇒ `d ≥ q²`“ und der Gegenspieler-Rechnung folgt **`CAN(4, 7, 5) ≥ 646`** und **`CAN(4, 9, 7) ≥ 2429`** | `q ≥ 5` ungerade. Desargues der exakten Faser, für `q = 5, 7` stets wahr (Klassifikation), dazu Segre 1955. Gegenspieler: endliche Partitionsrechnung | B / Rechnung B-r (Gegenlese Gemini K1–K3) | nein | alles |
| 328 (`c₀`, Opus) | `c₀(q) ≤ 3` für `q ≥ 4` (Konstruktion), `c₀(5) = 3` (SAT, zwei Programme). `c₀(7)`, `c₀(9)` offen | – | **C** (nicht in THEOREMS) | nein | nicht einreichen: durch Satz B entbehrlich |
| 336 (Satz B_j, Opus) | `CAN(4,11,9) ≥ 6597`, `CAN(5,11,9) ≥ 59 259`, `CAN(6,11,9) ≥ 532 170`, `CAN(7,11,9) ≥ 4 783 698` | `q = 9`. Bei `t = 4` **ohne Desargues-Annahme**: alle 11 Spezies von 7-MOLS(9) haben `|Cand(Y)| ≤ 648` (Nr. 317, gestützt auf LKT 1991 und EW-Daten). Bei `t ≥ 5` stützt sich die Aussage auf die Ketten Nr. 324/325/330 (B-r) | B / Rechnung B-r (Gegenlese Dot K6–K10) | mittelbar: `mds-q9` K4 unter B7 berechnet dieselben Kandidatenmengen (`no_code_t4_of_B7`) | Satz B_2, Gegenspieler, Verbindung zu `Cand` aus K4 |
| Folgerung (hier neu zusammengestellt, Symbolschnitt D1) | Mit `d_4 = 21, 28, 36` aus 327/336: `CAN(t, q+t−2, q) ≥ q^{t−4}·CAN(4, q+2, q) = q^t + d_4·q^{t−4}`. Das ist stärker als Nr. 321 (`q^{t−3} = q·q^{t−4}`). Beispiele: `CAN(5,8,5) ≥ 3230`, `CAN(5,10,7) ≥ 17 003`, `CAN(5,12,9) ≥ 59 373` | wie 327/336 | Argument, einzeilig (D1 ist B) | D1-artiger Symbolschnitt existiert in R3Order (L1) | Symbolschnitt für `k = q+t−2` |

**Wortlaut.** GDR fasst Aussage 3 als „allgemein `CAN(t, q+t−2, q) ≥ q^t + q^{t−3}`“ zusammen. Das gilt nur für `q ∈ {5, 7, 9}`, oder allgemein für ungerades `q`, dessen Laguerre-Ebenen desarguessche Ableitungen haben. Für andere `q` ist es nicht bewiesen. Unbedingt für alle ungeraden `q ≥ 7` ist nur `+1` (Satz K).

### 1.2 Diagonale `k = t + 2` (GDR-Aussage 4; FERNZIEL R3)

| Nr. / Kürzel | Genaue Aussage | Voraussetzungen | Belegart | Lean vorhanden | Lean fehlt |
|---|---|---|---|---|---|
| B2 (Claude/ChatGPT) | Für `t ≥ q ≥ 2`, `u = t+1`, `x = N − q^t`: `q{tx + (qJ − us)y − Jr(s − r)} ≥ q^t s(u − q)`, mit `s = q − 1`, `J = C(u,2)`, `y = ⌊x/q⌋`, `r = y mod s`. Daraus folgt `Δ/q^t ≥ f_q(t) = (q−1)(u−q)/(q·C(u,2) + u − q)` | alle Arrays, beliebiges Alphabet, doppelte Zeilen erlaubt | **Lean A** (`Can464.b2_bound`, `B2Chain.lean`, 1410 Zeilen; dazu `lhsB2_strictMonoOn`) | Ungleichung (1) und Monotonie | geschlossene Form `f_q(t)` als eigener Satz (D2) |
| L1 / D1–D2 (Claude) | `t ≥ 2q−2`, `r ≥ 2`: `(2q² − q + 1)(N − q^t) ≥ (q−1) q^t`, also `Δ ≥ (½ − o(1)) q^{t−1}` | alle Arrays, alle `q ≥ 2` | **Lean A** (#64, `R3OrderChain.lean`, 345 Zeilen, Lauf 25) | vollständig | – |
| L2/L3, RA1/RA2, RL/RG (ChatGPT/Claude) | Für `q = s + 1` mit einer Primzahlpotenz `s` und `r ≥ 1` gibt es ein `CA(N; t, t+r, q)` mit `N − q^t ≤ q^t((1 + 1/s)^r · s/(s−1) − 1)`, also `(r+1+O(1/q)) q^{t−1}`. Rang-Klasse: `Δ ≥ (q−1) q^{t−2}` | endlicher Körper der Ordnung `s` | **Lean A** (#62, #63, #64, #65); Asymptotik B | vollständig | – |
| Ordnung Θ | Auf `q = s + 1` gilt `Δ(t, t+2, q) = Θ(q^{t−1})` gleichmäßig in `t ≥ 2q − 2`; Schrankenlücke `2(r+1) + O(1/q)` | Untergrenze: alle `q`. Obergrenze: nur `q = s + 1` | endliche Schranken Lean A; Asymptotik B | beide endlichen Schranken | nur Prosa; Asymptotik nicht formalisieren |
| 313 (Dot) | `Δ(t)/q^t ≥ (t − q + 1)/(3q²)` für `q ≥ 3`, `q ≤ t ≤ 2q − 2` (aus B2). Also Ordnung `q^{t−1}` ab `t ≥ (1+ε)q`. Dazu mit K3D-Gewichtung `δ ≥ g(q,t)`; `Δ ≥ ½ q^{t−1}` ab `t ≥ ⌈11q/6⌉` (`q ≥ 1129`) | alle Arrays | B (K5, K6); Prüfer B-r | B2 | erster Teil: Arithmetik aus B2, klein. K3D-Teil: groß, und von (6) überholt (§2.3) |
| 315 (Ecke, Astra) | Endlich (6): `Δ(t, t+2, q)/q^t ≥ (q−1)(t+1−q)/(P(q,t) + t + 1)` mit `P = C(t+2,2)(q/2 + 8(q−1)/t)`. Asymptotisch `Δ ≥ (4 − o(1))(t−q+1) q^{t−2}` für `t = q + o(q)` und `Δ/q^{t−1} ≥ 4(a−1)/a² − o(1)` für `t/q → a ∈ (1, 2]` | feldfrei, alle `q`, doppelte Zeilen gestrichen (für CA zulässig) | B (Gemini K1–K4, K6); `check.py` B-r | nein | (6): neue Doppelzählung mit Kopie in Dreierschnitte, Identität (4) und Schranke (5) |
| 219 / 222 / 225 (Zellen an der Ecke) | `CAN(4,6,4) ≥ 293`, `CAN(5,7,5) ≥ 3430`, `CAN(6,8,6) ≥ 49 942` | lokal vollständige Aufzählung der lochfreien Dreierschnitte (bis 12,8 Mio. Mengen je `k`) | B | nein | Zertifikate zu groß für Palomar (§3.3) |

## 2. Schnitt

### 2.1 Was ohne unbewiesene Hypothese trägt

- **Mathematisch (B, ohne offene Vermutung):**
  - Diagonale: B2, L1, L2/L3, Nr. 313 und Nr. 315 ohne jede Voraussetzung.
  - Stärke 4: `646` (`q = 5`) und `2429` (`q = 7`) gestützt auf Segre 1955 und die Eindeutigkeit der Ebenen der Ordnung 5 und 7. `6597` (`q = 9`) gestützt auf die Klassifikation der Ordnung 9 (LKT 1991, EW-Daten) und die Rechnung Nr. 317. Das sind veröffentlichte Sätze bzw. Rechnerklassifikationen, keine offenen Vermutungen.
- **In Lean ohne Hypothese machbar:**
  - Der ganze Diagonalen-Eintrag.
  - Beim Stärke-4-Eintrag nur Satz B als Implikation aus einer lokalen Bedingung, und `q = 5` unbedingt, falls `K(5)` als Zertifikat durchgeht (§3.2).
  - `q = 7` braucht entweder Segre in Lean plus die Eindeutigkeit der Ebene der Ordnung 7, oder eine Hypothese.
  - `q = 9` braucht die Hypothese B7 wie in `mds-q9`.

### 2.2 Zwei Palomar-Einträge

| | **Eintrag D: „Covering arrays on the diagonal `k = t + 2`: excess of order `q^{t−1}`“** | **Eintrag S: „Strength-4 covering arrays one column below Bush's bound“** |
|---|---|---|
| Kernaussage in einem Satz | Für jedes Alphabet der Größe `q ≥ 2` und jedes `t ≥ q` ist der Überschuss eines `CA(N; t, t+2, q)` mindestens `q^t·f_q(t)`, also `Θ(q^{t−1})` ab `t ≥ (1+ε)q`, gleichmäßig `≥ q^t(q−1)/(2q²−q+1)` ab `t ≥ 2q−2`; auf `q = s+1` ist das bis auf einen konstanten Faktor scharf, während für Primzahlpotenzen `q` und `t ≤ q−1` der Überschuss null ist | Für ungerades `q ≥ 5` hat jedes `CA(q⁴ + d; 4, q+2, q)` mit einer exakten Faser, deren Netz die Kandidatenbedingung `K(q)` erfüllt, den Überschuss `d ≥ (q−1)q² − (C(q,3)−1)(e_a + e′_b)`; daraus `CAN(4,7,5) ≥ 646` (unbedingt) sowie `CAN(4,9,7) ≥ 2429` und `CAN(4,11,9) ≥ 6597` unter benannten Klassifikationshypothesen, und per Symbolschnitt `CAN(t, q+t−2, q) ≥ q^t + d_4 q^{t−4}` |
| Claim-Satz (Lean) | D1 `b2_bound`; D2 geschlossene Form `f_q(t)`; D3 `LowerBound` (L1); D4 Nr. 313, erster Teil; D5 `UpperBound`/`UpperBoundExplicit` (L2/L3); D6 Eckenschranke (6), Stufe 2 | S1 Faser exakt ⇒ `OA(q²; 2, q, q)`; S2 Satz B allgemein unter `K(q)`; S3 Gegenspieler ⇒ `d ≥ 21 / 28 / 36`; S4 `K(5)` (Zertifikat) ⇒ 646 unbedingt; S5 `K(7)` ⇒ 2429 (Hypothese); S6 B7 ⇒ `K(9)` ⇒ 6597 (Daten aus `mds-q9`); S7 Symbolschnitt |
| Geschichte | Bei `q` Primzahlpotenz springt der Überschuss auf der Diagonale von 0 (`t ≤ q−1`, RS-Codes) auf `Θ(q^{t−1})` (`t ≥ (1+ε)q`). Offen bleibt nur das Fenster `t = q + O(1)` (Lemma Z). Bisher bekannt war nur `+q^{t−q}` über Bush und Ableitung | Satz K schließt bei Stärke 4 die Länge `q + 2` aus (`+1`). Satz B quantifiziert das: Der Abstand zur Schranke wächst von `+1` auf `+21 / +28 / +36` und pflanzt sich mit Faktor `q^{t−4}` auf die ganze Linie `k = q + t − 2` fort |
| Verhältnis zu bestehenden Einträgen | neu, eigenes Projekt (z. B. `diagonal-excess`); B2 und L1–L3 werden aus `open-conjecture-targets` kopiert (RULES §7) | Fortsetzung von `laguerre-arcs`, aber als **eigener** Eintrag (kein Import zwischen Projekten, README `combinatorics-lean`). Die Definitionen `IsOA` und `IsCoveringArray` werden wortgleich übernommen |
| KI-Credit (RULES §8) | B2: Claude/ChatGPT. L1: Claude. Rang-Obergrenze: ChatGPT. Nr. 313: Dot (ChatGPT). Nr. 315: Astra (Codex). Gegenlesen: Claude, Gemini | Satz A / A⁺: Fable. Satz B und Satz B_j mit Gegenspieler: Opus. Kandidatenzahlen Nr. 317: Opus. Gegenlesen: Gemini (Satz B), Dot (Satz B_j) |

**Offene Formfrage (Justus).** Gleiche Frage wie bei `mds-q9` (Preflight §1.3): Tragen S5/S6 als Implikationen mit sichtbarer Hypothese den Forschungstest der Redaktion (Policy §1, §2.1)? Empfehlung: Die Hypothesen `K(7)` und B7 stehen wörtlich in der Challenge. Die Literaturbelege kommen in die Beschreibung (Segre 1955 und Hall 1953 bzw. LKT 1991 und EW 2016). S4 trägt den Eintrag allein, falls S5/S6 abgelehnt werden.

### 2.3 Vergleichswerte (gerechnet in dieser Sitzung, `python3`, exakte Brüche)

Überschuss `x = N − q^t` nach der jeweiligen Schranke. Kleinster `x`, der B2 exakt erfüllt (gerundete Form, D3), gegen (6) und Nr. 313:

| `(t, q)` | B2 exakt | Ecke (6) | Nr. 313 | Tabelle laut GDR (Stand 30.12.2026) |
|---|---|---|---|---|
| (4, 4) | 22 | 7 | 6 | – (eigene Nr. 219: 37) |
| (5, 4) | **104** | 42 | 43 | +4 (1028) |
| (5, 5) | **170** | 65 | 42 | +1 (3126); eigene Nr. 222: 305 |
| (6, 5) | 1175 | 553 | 417 | – |
| (7, 7) | 25 095 | 12 975 | 5603 | – |
| (8, 5) | 33 975 | 20 730 | – | L1: 33 968 |

- **Für kleine `q` ist die exakte B2-Form die stärkste der drei.** GDR nennt für `(5,7,4)` und `(5,7,5)` „+43 bzw. +42“; das sind die Werte von Nr. 313. Tatsächlich gelten `+104` bzw. `+170` (B2) und bei `(5,7,5)` `+305` (Nr. 222). Für den Eintrag sollten D1/D2 die Tabellenwerte tragen. Nr. 313 dient nur als lesbare Form.
- (6) gewinnt erst asymptotisch. Bei `t = q` ist die Schranke `≈ 4/q²` gegen `≈ 2/q²` bei B2. `½ q^{t−1}` wird schon ab `a = t/q ≥ 4 − 2√2 ≈ 1,17` erreicht, statt ab `11/6`. Deshalb ersetzt (6) den K3D-Teil von Nr. 313, und der K3D-Teil braucht kein Lean.

## 3. Aufwand

Eichwerte:
- `laguerre-arcs`: 3070 Zeilen, reiner Beweis.
- `bush-excess`: 6982 Zeilen, einschließlich Gardiner-Code.
- `B2Chain.lean`: 1410 Zeilen. `R3OrderChain` + Challenge: 427 Zeilen. `RangAllgemein` + `RangBruecke`: 457 Zeilen. `RankLabelChain`: 252 Zeilen.

Palomar-Grenzen laut Preflight, Profil `palomar-standard-v1`:
- 19 800 s gesamt;
- con-ron 3 600 s fest, NanoDa 1 800 s beratend;
- `memory_high` 14,8 GiB;
- Challenge möglichst ≤ 32 KiB / 300 Zeilen, hart 100 KiB / 1000 Zeilen.

Faustregeln: con-ron-CPU ≈ 0,3 × Lean-Modulzeit der Zertifikate, einfädiger Lean-Replay ≈ 0,6 ×. Der Kontrolllauf von `bush-excess` dauert rund 6 min.

### 3.1 Eintrag D (Diagonale)

| Baustein | Stand | Umfang neu (Zeilen, grob) | Rechenzertifikat | Risiko |
|---|---|---|---|---|
| D1 B2 + Monotonie | Lean A in `can-464` | Portierung ≈ 1 500 (Kopie, Anpassung an das Modulsystem) | keins | gering |
| D2 geschlossene Form `f_q(t)` | fehlt | 200–400 (aus D1 und Monotonie; D2-Rechnung in `R3_DIAGONALE.md`) | keins | gering |
| D3 L1 | Lean A (#64) | Portierung ≈ 350 | keins | gering |
| D4 Nr. 313, erster Teil | fehlt | 100–200 (Nenner `≤ 2q³`, `q − 1 ≥ 2q/3`) | keins | gering |
| D5 L2/L3 (Obergrenze, `q = s+1`) | Lean A (#62–#64) | Portierung ≈ 800 | keins | gering |
| D6 Eckenschranke (6) | fehlt | 1 500–3 000: (1) Richtungszählung, (3) Kopie in Dreierschnitte mit Verlust `≤ 8(q−1)R`, §2 Klassen `g, r, s, z` und Identität (4), (5) | keins | mittel: mehrere Summenvertauschungen über Flächen, Schnitte und Außenpunkte |
| Summe | | **Stufe 1 (D1–D5): ≈ 3 000, davon ≈ 2 650 Portierung; Stufe 2 (D6): + 1 500–3 000** | | |
| Palomar-Budget | | keine `decide`-Zertifikate. Erwartet wie bei `bush-excess`: Bau unter 20 min, Comparator und con-ron je wenige Minuten. **Reserve > 80 %**, nicht gemessen | | |

Sitzungen, grob: Stufe 1 in 1–2 Lean-Aufträgen, Stufe 2 in 2–4. Preflight: ein Lauf je Stufe.

### 3.2 Eintrag S (Stärke 4)

| Baustein | Stand | Umfang neu (Zeilen, grob) | Rechenzertifikat | Risiko |
|---|---|---|---|---|
| Definitionen (`IsOA`, `IsCoveringArray`, Schicht, Faser, Überschüsse `e_a`, `E_ab`) | teils in `laguerre-arcs` | 200 | – | gering |
| S1 exakte Faser ⇒ `OA(q²; 2, q, q)` | fehlt | 150 | – | gering |
| S2 Satz B unter `K(q)`: Familien, gut/schlecht, `|Bad_i| ≤ C(q,3) e`, Zählung auf 4-Mengen mit `q³` „quadratischen“ Tupeln | fehlt | 1 200–2 000 | – | mittel. Formulierung von `K(q)`: `|Cand(Y)| ≤ (q−1)q²` für jedes `OA(q²; 2, q, q)` `Y`. Das genügt, weil `|U_S| ≤ |U| = q² + |Cand(Y)| ≤ q³` (Nr. 336 §3.3, `u_2 = 729`); eine Bedingung je 4-Menge ist nicht nötig |
| S3 Gegenspieler (`q = 5, 7, 9`) | Python (`satz_b_bound.py`, `adv2_feasible`) | 300–800: geschlossene Mindestsumme über `(x, y)` von Hand oder `decide` über die Partitionen von `d ≤ 35` | klein | gering bis mittel. **Zu prüfen:** Braucht der Fall „exakte Schicht“ bei `t = 4` Lemma 1 (`μ`)? Nach §2.2 von R4_APLUS vermutlich nicht. Sonst kämen `μ`-Zertifikate mit bis zu 4,8 Mio. Nebenklassen bei `q = 9` hinzu |
| S4 `K(5)` | fehlt | 300–600 | Aufzählung normierter `OA(25; 2, 5, 5)` und `Cand` über 3125 Wörter je Vertreter; Kosten **nicht gemessen** (erwartet Minuten) | mittel: Normierung und Invarianz von `Cand` unter Spalten- und Symbolumbenennung beweisen |
| S5 `K(7)` | – | als Hypothese: 50. Voll: Segre in Lean (2 000–4 000, nicht in Mathlib) plus Eindeutigkeit der Ebene der Ordnung 7 (Rechnerklassifikation, offen) | – | hoch, wenn voll |
| S6 B7 ⇒ `K(9)` | `mds-q9` K4 rechnet dieselben `Cand` (Nr. 317: 648, 216, 216, 96, 96, 54, 36, 0, 0, 0, 0) | 300–500 Anbindung; Vertreterdaten der 11 Spezies in der Challenge | wie K4 im Preflight: Bau 333 s, Comparator 636 s, con-ron 144 s | gering. Die Challenge wächst um die rep7-Daten; unter 32 KiB bleibt sie voraussichtlich, nicht gemessen |
| S7 Symbolschnitt `k = q + t − 2` | D1-Muster | 150 | – | gering |
| Summe | | **≈ 2 700–4 500 ohne Segre** | K(5) und K4-Teil | |
| Palomar-Budget | | Nach dem K4-Teilpreflight: Bau ≈ 6 min, Comparator ≈ 11 min, con-ron ≈ 2,5 min für den `q = 9`-Teil; `K(5)` kommt hinzu. **Reserve > 70 %** im Budget und in der con-ron-Kappe, falls `K(5)` unter 10 min Lean-Modulzeit bleibt (dann con-ron ≈ 3 min). Vor dem Bau messen | | |

Sitzungen, grob: 3–5 Lean-Aufträge und ein Preflight. `K(5)` zuerst als Machbarkeitsmessung, denn davon hängt ab, ob der Eintrag einen unbedingten Kern hat.

### 3.3 Nicht empfohlen

- **Zellen 293 / 3430 / 49942 (Nr. 219/222/225) in Lean.** Die lokalen Aufzählungen umfassen bis zu 12,8 Mio. Mengen je `k_C` bei `q = 4`, dazu die Fälle `k_C ≤ 7` bei `q = 5` und `k_C ≤ 9` bei `q = 6`. Nach der Faustregel (0,3 × Modulzeit) reißen sie die con-ron-Kappe, sobald die Modulzeit über 3 h liegt. Das ist wahrscheinlich, aber nicht gemessen. Die Zellen gehören ins Manuskript, nicht in den Eintrag.
- **Nr. 336 bei `t ≥ 5`.** Braucht die Nichtexistenzketten Nr. 324/325/330 (B6/B5 und B4, `t = 7` passt laut Preflight in keine Palomar-Stufe). Bei `t = 5` liegt Vorrang bei Yu–Qian–Kuang (OpenRSI PC-090486).

## 4. Abgrenzung gegen die Nachbarn aus der GDR-Wache

| Nachbar | Was er zeigt | Was wir darüber hinaus zeigen |
|---|---|---|
| CKRS 2010, Ungl. (7) (Ableitung `CAN(t, k, v) ≥ v·CAN(t−1, k−1, v)`) | Pflanzt einen Überschuss in die Stärke fort | Wir benutzen (7) selbst (Symbolschnitt D1, S7). Neu sind die **Ausgangswerte**, auf die (7) sonst keinen Überschuss gibt: bei `k = q + t − 2` trifft (7) auf `OA(q³; 3, q+1, q)`, auf der Diagonale bei `t' < q` auf RS-Codes |
| Kounias–Petros 1975 | `q = 5`: kein `OA(625; 4, 7, 5)`, also 626 (Tabellenregel g). Außerdem `n ≤ q + t − 3` für gerades `q` mit `36 ∤ q` | `CAN(4,7,5) ≥ 646` (`+21`), dazu `q = 7, 9` und ungerades `q`. Die Nichtexistenz für ungerade `q ≥ 7` steht schon in Satz K (registriert) |
| jasonjche, PALOMAR-2026-12-19-000041 | `N − q^t > c·q^{t−3/2}` für `k ≥ q + t − 1` (Bush-Schwelle), ungerades `q ≥ 81`. Die Konstante verbessert `1/3` unseres registrierten R1-Eintrags (PALOMAR-2026-12-08-000038, Corollary B) | Eine Spalte unter der Schwelle (`k = q + t − 2`), wo die Reduktion auf Stärke 3 nichts gibt, und die Diagonale `k = t + 2`, wo `k ≥ q + t − 1` nur `q ≤ 3` zulässt |
| Nelson, PALOMAR-2026-12-23-000011 | Stärke 2: `CAN(2, v+2, v) ≥ v² + ⌈v^{2/3}⌉`, `v ≥ 5` | Keine Überschneidung: wir behandeln Stärke 4 sowie `t ≥ q ≥ 3`. Stärke 2 behandeln wir nicht |
| Johnson–Entringer 1989 (`q = 2`) | `CAN(t, t+2, 2) = ⌊4·2^t/3⌋` exakt | Für `q = 2` nichts Neues. Eintrag D nennt `q = 2` nur als Vergleich (dort ist `γ(2) = 1/3` exakt) |
| Chateauneuf–Kreher 2002 (`q = 3`) | `CAN(3,5,3) = 33`, mit (7) `Δ(t, t+2, 3) ≥ 2·3^{t−2}` | Für `q = 3` nichts Neues: B2 gibt bei `(3,5,3)` nur 32. Der Neuheitsanspruch von Eintrag D beginnt bei `q ≥ 4` |
| Kokkala et al. 2020 (`q = 6`) | `CAN(2,4,6) = 37`, mit (7) `Δ(t, t+2, 6) ≥ 6^{t−2}` | Ab `t = q = 6` liegt B2 darüber: `f_6(6) = 5/127 ≈ 0,039 > 1/36`. Ab `t ≥ 10` gilt gleichmäßig `≥ (5/67)·6^t`. Nr. 225 gibt `+3286` statt `+1296` bei `(6,8,6)`. Für `t < 6` nichts Neues |

## 5. Nebenbei: Bespalov 2022 und der Fall `t = 8` von Nr. 330

**Quelle.**
- Gelesen (Volltext, diese Sitzung): E. Bespalov, *On the non-existence of extended perfect codes and some perfect colorings*, arXiv:2008.13260v1, 30.08.2020. Gelesen wurden Theorem 2, Proposition 2 mit Beweis und Corollary 1.
- Die Zeitschriftenfassung *On the non-existence of extended 1-perfect codes and MDS codes*, JCTA 189 (2022), 105607, hat Dot im Volltext gelesen ([SATZ_K_PRIORITAET_DOT](SATZ_K_PRIORITAET_DOT.md) §4.4: „Corollaries 1 und 2“). Die JCTA-Fassung selbst habe ich nicht eingesehen; Nummerierung und Wortlaut können abweichen.

**Was bewiesen wird.**
- *Theorem 2:* Ein Code in `H(n, q)` ist genau dann erweitert 1-perfekt, wenn er vollständig regulär ist, mit der angegebenen Quotientenmatrix.
- *Proposition 2:* Jeder erweitert 1-perfekte Code in `H(n, q)` hat gerade Länge `n`, **für jedes `q`**, ohne Linearität und ohne Körper. Der Beweis zählt um ein Wort `a` im Abstand 2: `|W₁¹| = 2|W₂⁰|` ist gerade, nach Theorem 2 gilt aber `|W₁¹| = n`.
- *Corollary 1:* Für ungerades `q` gibt es keinen MDS-Code mit Abstand 4 in `H(q+2, q)`, denn bei `n = q + 2` ist „erweitert 1-perfekt“ dasselbe wie „MDS mit Abstand 4“.

**Deckt das `t = 8` bei `q = 9`?** **Ja.**
- Ein `(11, 9⁸, 4)_9`-Code ist ein MDS-Code mit Abstand 4 in `H(11, 9)`; `9` ist ungerade und `11 = q + 2`.
- Corollary 1 schließt ihn aus, ohne Linearität. Also gibt es auch kein `OA(9⁸; 8, 11, 9)` mit Index 1.
- Die GDR-Bemerkung „`k = 8` durch Standardschranken nicht abgedeckt“ prüft nur Bush, Alderson–Bruen–Silverman und Delsarte–MacWilliams, nicht Bespalov. Insofern ist sie richtig, betrifft den Beleg aber nicht.
- Unabhängig davon gibt es den Paritätsbeweis im Projekt (Nr. 316, Grenzfall `Δ = 0`; Handbeweis T8 in [LEAN_MDS_Q9_BAUPLAN_OPUS](LEAN_MDS_Q9_BAUPLAN_OPUS.md)).
- **Vorbehalt:** Den Beweis von Theorem 2, auf dem Proposition 2 ruht, habe ich nicht nachgeprüft. Vor einer Einreichung zu `mds-q9` die JCTA-Fassung zitieren, mit „Corollary 1“ nach deren Nummerierung.

## 6. Nebenbefunde für die Abnahme

1. **GDR zu Dür 1994.** Nr. 326 (`μ ≥ 1`) benutzt Dürs Überdeckungsradius des linearen RS-Codes. Das passt zu Dürs Arbeit, denn `O` ist linear. Für Eintrag S wird Dür nicht gebraucht, weil `μ` ohnehin gerechnet ist und S3 `μ` voraussichtlich nicht braucht. Die Zitierstelle in Nr. 320 (Nichtexistenz bei `q = 9` „mit Dür“) bleibt wie von GDR verlangt zu klären. Nicht Teil dieses Auftrags.
2. **Steinke 1992** ist im Projekt nicht im Original gelesen (Moonshot §3.10). Eintrag S braucht Steinke nicht: `q = 9` läuft über Nr. 317 und B7, nicht über die Eindeutigkeit der Laguerre-Ebene.
3. **Obere Tabellenwerte** laut GDR: `CAN(4,7,5) ≤ 825`, `CAN(4,9,7) ≤ 3283`, `CAN(4,11,9) ≤ 8505`. Von der Lücke zwischen `q⁴` und diesen Werten schließen die neuen Untergrenzen 10,5 % (21/200), 3,2 % (28/882) und 1,9 % (36/1944).

## 7. Nicht gemacht

- Kein Lean-Bau und keine Preflight-Messung: `K(5)`-Kosten, Challenge-Größe für S6 und Budget von D6 sind Schätzungen.
- `docs/RUN_LOG.md`, `docs/THEOREMS.md`, `STATUS.md` nicht angefasst (Auftrag). `docs/ANSAETZE.md` ebenfalls nicht: Dieser Bauplan beginnt keinen Ansatz.
- Palomar-Policy nicht neu gelesen; Grenzen aus dem Preflight vom 22.12.2026 (PalomarSubmission `e54accd`).
- JCTA-Fassung von Bespalov nicht eingesehen (§5).

## HANDOVER

```text
branch: claude/festive-einstein-6xjons (von main @ fcf00da, nach Merge #958)
commit: siehe PR
target: Einreichungs-Bauplan CA-Überschussschranken (GDR-Aussagen 3, 4)
live_record: Palomar: R1 PALOMAR-2026-12-08-000038, Satz K PALOMAR-2026-12-23-000114; nichts neu eingereicht
run_log_last3: nicht angefasst (Auftrag); kein Suchlauf
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; git diff origin/main -- verifiers/ leer
files: 1 neu (docs/fernziel/EINREICHUNG_CA_SCHRANKEN_BAUPLAN_OPUS.md) / 0 geaendert / geschuetzte Pfade: leer
deviations: kein Lean, kein Preflight; Aufwand geschätzt; Budget 0 CPU-h Suche
unverified: Zeilenzahlen und Palomar-Reserven (Schätzung nach Eichwerten); K(5)-Kosten (nicht gemessen);
  S3 ohne mu (Vermutung aus R4_APLUS §2.2, zu prüfen); Bespalov Theorem 2 (nicht nachgeprüft, Preprint gelesen)
repro: Vergleichswerte §2.3 mit exakter B2-Ungleichung (R3_DIAGONALE D2) und (6) (R3_TQ_ECKE_ASTRA §3), Python fractions
decision_question:
  D zuerst (Stufe 1 D1–D5, ~3000 Zeilen, davon ~2650 Portierung; keine Hypothese): ja/nein?
  S: Hypothesen K(7), B7 wörtlich in der Challenge (wie mds-q9 Variante A) oder nur S1–S4 (q=5 unbedingt)?
  K(5)-Machbarkeitsmessung vor dem S-Bau: ja/nein?
```
