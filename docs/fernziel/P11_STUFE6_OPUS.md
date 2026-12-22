# p = 11, Stufe sechs: `Z_3(11, 6)` – erster Rechenschritt

22.12.2026 · Opus (Claude Code) · Branch `claude/p11-stufe6` · Basis `ce3474b` · Code: [`scripts/fernziel/p11_stufe6/`](../../scripts/fernziel/p11_stufe6/) (`run_all.sh`, `output.txt`, `SHA256SUMS`). **Nicht gegengelesen.** Neuheit nicht geprüft. THEOREMS, RUN_LOG, STATUS und FERNZIEL sind wie beauftragt unverändert.

Auftrag: [Fable, Teil 2, Punkt 1](P11_TRIPELZWANG_FABLE.md) (Nachtrag 178). Begriffe wie dort: Ein Tripel freier Spalten eines Zweierschnitts heißt **zyklisch**, wenn sein lateinisches Quadrat zu `ℤ_p` isotop ist; ein Code heißt **zyklenfrei**, wenn kein solches Tripel zyklisch ist; `Z_s(p, n)`: jeder `(n, p^s, n−s+1)`-Code hat ein zyklisches Tripel.

Belegarten: **B** = Beweis im Text (Handbeweis, nicht gegengelesen); **B-r** = Rechnung (Zahl der Programme genannt); **S** = Schätzung (Knuth); **C** = Einschätzung.

---

## Ergebnis

**`Z_3(11, 6)` ist falsch.** Es gibt einen zyklenfreien `(6, 11³, 4)`-MDS-Code `A⁺`: 0 von 660 Tripeln zyklisch. Die Stufe sechs fällt damit als Hebel für Lemma 0 aus. Die nächste Stufe ist `Z_3(11, 7)`; sie würde nach Lemma 0 weiterhin alle vier Zellen `t = 4 … 7` schließen (`7 ≤ 16 − t`).

| Nr. | Aussage | Belegart |
|---|---|---|
| 1 | **Gewicht 3 scheidet aus.** Ein `(5, p³, 3)`-Code mit einer Translation vom Gewicht 3 hat ein zyklisches Tripel. | B (§1) |
| 2 | **Kalibrierung `p = 5, 7`.** Jeder `(5, p³, 3)`-Code mit einer Translation der Ordnung `p` (Gewicht 5 oder 4) ist linear (Translationsgruppe `p³`). `p = 7`: 26 bzw. 432 Lösungen nach Symmetriebrechung, 12 Klassen, alle linear; Laufzeit unter 4 s. | B-r, ein Suchprogramm; Linearität zweifach (Translationsgruppe, Relationentest) |
| 3 | **Gewicht 4, `p = 11`, vollständig.** Jeder zyklenfreie `(5, 11³, 3)`-Code mit einer Translation vom Gewicht 4 ist zum Fünfeck-Code äquivalent. | B-r, ein Suchprogramm (`9,4·10⁷` Knoten); Äquivalenz über gleiche Normalform; Beschnitt-Schnelltest gegen Gruppentest kontrolliert |
| 4 | **Gewicht 5, `p = 11`, volle Suche nicht machbar:** Schätzung `≈ 2·10²⁸` Knoten (an `p = 7` geeicht: Schätzung `5–7·10⁵`, exakt `6,1·10⁵`). | S |
| 5 | **Kegelcodes.** Ein Code `C(S) = ⋃_{v∈S} ⟨1, v⟩` aus `p + 1` Ebenen durch die Gerade `⟨1⟩` ist genau dann ein `(n, p³, n−2)`-MDS-Code, wenn kein Punkt und keine Sekante von `S ⊆ PG(n−2, p)` einen der Unterräume `⟨E_i : i ∉ T⟩` (`|T| = 3`) trifft. Gewicht-5-Codes, die unter `c ↦ 2c` invariant sind, sind genau die Kegelcodes. | B (§3) |
| 6 | **Zyklenfreie Kegel, `n = 5`, `p = 11`:** genau zwei Klassen, `A` und `B`. Beide sind nicht zum Fünfeck-Code äquivalent und nicht zueinander. | B-r, zwei Suchprogramme (Bahnensuche, Cliquensuche); Trennung über Netze je Wort (Invariante) |
| 7 | **Sechste Spalte:** `A` hat genau eine; der Code `A⁺` ist **zyklenfrei** (0/660). `B` hat keine. `A⁺` hat keine siebte Spalte. | B-r, zwei Programme (`aufstieg.c` + `zerlegung.py`; `gegenprobe_zerlegung.py`); `A⁺` zusätzlich Gruppen- und Rangtest je Tripel, beide Repo-Verifier Stärke 3 |
| 8 | **Kein zyklenfreier Kegelcode mit sieben Spalten** bei `p = 11`. Jeder zyklenfreie Kegel mit sechs Spalten ist zu `A⁺` äquivalent. | B aus Nr. 6, 7 |
| 9 | **Weitere Teilklasse Gewicht 5:** unter der zyklischen Spaltenvertauschung invariante Codes: zyklenfrei nur Fünfeck-Code und `B`. | B-r, ein Programm, Lauf `1779 s` |
| 10 | **Translation in Stufe sechs.** Hat ein zyklenfreier `(6, 11³, 4)`-Code eine Translation der Ordnung 11, so verschiebt sie alle sechs Spalten. | B mit Nr. 1, 3 und Fables Nr. 5 (§5) |
| 11 | **Suche ohne Symmetrieannahme:** `≈ 10⁵⁰` Knoten bei `p = 11` (`p = 7`: `10¹⁴`). | S, an `p = 5` exakt geeicht |

## 1. Aufbau der Suche

**Translation.** Sei `σ` ein Automorphismus der Ordnung `p` eines `(5, p³, 3)`-Codes. Wegen `5 < p` vertauscht `σ` keine Spalten. Er wirkt in jeder Spalte als Identität oder als `p`-Zyklus. Nach Umbenennung ist `σ: c ↦ c + w` mit `w ∈ {0,1}⁵` (Astra, Korollar 1). Das Gewicht von `w` ist mindestens 3, weil `c` und `c + w` Codewörter sind.

**Lemma 1 (B).** Hat `w` Gewicht 3, so hat der Code ein zyklisches Tripel.
*Beweis.* Seien `a, b` die Spalten mit `w_a = w_b = 0`, `j, k, l` die übrigen. Der Zweierschnitt `c_a = x` ist unter `σ` invariant. Im Tripel `(b, j, k)` mit Zeilen `c_b`, Spalten `c_j`, Einträgen `c_k` gilt `L(y, z + 1) = L(y, z) + 1`. Also `L(y, z) = z + f(y)` mit bijektivem `f`. Das Quadrat ist zu `ℤ_p` isotop. □

Es bleiben die Gewichte 5 (`w = (1,1,1,1,1)`) und 4 (`w = (0,1,1,1,1)`).

**Exakte Überdeckung** (`translation.c`). Der Code ist Vereinigung von `p²` Bahnen von `σ`.
- Zeilen: die `p⁴` Bahnen (Vertreter `c_0 = 0` bzw. `c_1 = 0`).
- Items: für jede der zehn 3-Mengen `T` die Klassen von `c_T` modulo `w_T`, zusammen `10p²`. Jede Bahn deckt je `T` genau ein Item.

**Symmetriebrechung unter dem Normalisator von `⟨σ⟩`.**
- Translationen: Die Nullbahn wird erzwungen.
- Restgruppe `G`: gemeinsamer Skalar auf den verschobenen Spalten, Spaltenvertauschungen, die `w` festhalten, bei Gewicht 4 jede Umbenennung der Symbole von Spalte 0.
- Bahnen `O_1, O_2, …` der übrigen Zeilen unter `G`: Teilproblem `k` erzwingt den Vertreter von `O_k` und verbietet `O_1 … O_{k−1}`. Jede Lösung ist zu einer Lösung eines Teilproblems äquivalent.
- Gewicht 4 zusätzlich: An jedem Knoten ist von den unbenutzten Symbolen in Spalte 0 nur das kleinste zugelassen.

**Beschnitt bei Gewicht 4** (nur Modus `zyklenfrei`). Ist die Klasse `E_x` (alle Bahnen mit `c_0 = x`) voll, so ist der Zweierschnitt `c_0 = x` bekannt.
- Nach Fables Lemma Q ist ein Tripel dort genau dann zyklisch, wenn `E_x ⊆ F_p³` längs einer der Richtungen `(1,0,0), (0,1,0), (0,0,1), (1,1,1)` auf eine Gerade projiziert (B, §2 Teil 2 bei Fable, hier auf `σ`-invariante Zweierschnitte angewandt).
- Dieser Schnelltest wurde mit `KONTROLLE=1` bei jedem Aufruf gegen den Gruppentest geprüft: in einem 90-s-Teillauf bei `p = 11` (darunter 3 292 Beschnitte) und im ganzen Lauf `p = 7`; keine Abweichung.

**Blatt.** Alle `20p` Tripel werden mit dem Gruppentest geprüft. Jeder Fund wird in `auswertung.py` unabhängig vom Suchprogramm neu aufgebaut und geprüft (MDS, zyklische Tripel mit `familie.brute` von Fable).

**Klassen.** `kanon.c` bildet die kanonische Form unter dem Normalisator (gleiche Form ⇒ äquivalent). Für die Trennung von Klassen dient die Verteilung „Netze je Wort“. Sie ist unter voller Äquivalenz invariant: Spaltenvertauschung und Umbenennung bilden Netze auf Netze ab.

## 2. Kalibrierung und Gewicht 4

**`p = 5, 7` (B-r).**

| `p` | Gewicht | Knoten | Lösungen | Klassen (Normalisator) | zyklisch | Translationsgruppe | Relationentest |
|---|---|---|---|---|---|---|---|
| 5 | 5 | 230 | 8 | 2 | 100/100 | 125 | linear |
| 5 | 4 | 648 | 48 | 2 | 100/100 | 125 | linear |
| 7 | 5 | 613 052 | 26 | 7 | 140/140 | 343 | linear |
| 7 | 4 | 9 550 | 432 | 5 | 140/140 | 343 | linear |

- Translationsgruppe `p³` mit Nullwort heißt: Der Code ist ein Unterraum, also linear.
- Relationentest (`auswertung.py`, B): Der Raum der additiven Relationen `Σ R_i(c_i) = 0` hat Dimension 2, und je Spalte spannen die Komponenten eine Gerade auf, erzeugt von einer Bijektion `σ_i`. Dann ist `σ(C) = A^⊥` mit `dim A = 2`.
- Verträglich mit KKÖ (zweite Hand) und mit Fables Erwartung. Die Abbruchregel (10 min) wurde nicht berührt: beide Läufe unter 4 s.
- Weitere Kontrollen `p = 7`: Modus `zyklenfrei` 22 Knoten, 0 Funde; Teilklassen `c ↦ 2c`, `c ↦ 6c`, Spaltenzykel, Kegel: 540, 540, 0, 26 Lösungen, alle mit 140/140 zyklischen Tripeln.

**Gewicht 4, `p = 11` (B-r, vollständig).**
- Vier Teile parallel (Aufteilung in Tiefe 14), je rund 8 Minuten, zusammen `94 367 214` Knoten, 97 376 Beschnitte am Zweierschnitt `c_0 = x`.
- 966 zyklenfreie Lösungen, **eine** Klasse unter dem Normalisator.
- Diese Klasse ist der Fünfeck-Code: Der Fünfeck-Code, mit einer seiner 50 Translationen vom Gewicht 4 in Normalform gebracht (`fuenfeck_bezug.py`), hat dieselbe kanonische Form `344492c0c92a170c`.
- Probe: Netze je Wort `{2: 1210, 13: 121}`, genau eine sechste Spalte mit 440/660 zyklischen Tripeln, wie bei Fable.

**Folgerung (Nr. 3).** Ein zyklenfreier `(5, 11³, 3)`-Code, der nicht zum Fünfeck-Code äquivalent ist, hat keine Translation vom Gewicht 3 oder 4.

## 3. Gewicht 5: Kegelcodes

Die volle Suche ist zu groß (§6). Gerechnet wurden Teilklassen: Codes, die zusätzlich unter einer Untergruppe `H` des Normalisators invariant sind (`untergruppe.c`). Der Nullpunkt ist dort der einzige Fixpunkt von `H` und liegt in jeder Lösung (`p² ≡ 1 mod |H|`).

**Satz K (B).** Sei `n ≥ 5`, `S` eine Menge von `p + 1` Punkten in `PG(n−2, p) = P(F_p^n / ⟨1⟩)` und `C(S) = ⋃_{v∈S} ⟨1, v⟩ ⊆ F_p^n`. Sei `E_i` das Bild des Einheitsvektors `e_i`. Dann gilt:
1. `|C(S)| = p³`, die Ebenen schneiden sich paarweise in `⟨1⟩`.
2. `C(S)` ist genau dann ein `(n, p³, n−2)`-MDS-Code, wenn kein Punkt von `S` und keine Sekante von `S` einen der `C(n, 3)` Unterräume `F_T = ⟨E_i : i ∉ T⟩` trifft.
3. Ein Code mit der Translation `+1`, der unter `c ↦ 2c` invariant ist, ist bei `p = 11` ein Kegelcode (2 erzeugt `F_11^*`).

*Beweis.*
- Teil 1: `(p + 1)(p² − p) + p = p³`.
- Teil 2: Ein Wort vom Gewicht `≤ n − 3` hat mindestens drei Nullen, liegt also in `{c : c_T = 0}` für ein `|T| = 3`. Dessen Bild modulo `⟨1⟩` ist `F_T`.
  - Zwei Wörter derselben Ebene `⟨1, v⟩` unterscheiden sich um `λv + μ1`. Das hat genau dann Gewicht `≤ n − 3` (und ist `≠ 0`), wenn `λ ≠ 0` und `v ∈ F_T`, oder `λ = 0`, dann Gewicht `n` oder 0.
  - Zwei Wörter verschiedener Ebenen unterscheiden sich um einen Vektor aus `⟨1, v, v′⟩`, dessen Bild auf der Sekante `vv′` liegt. Jeder Punkt der Sekante kommt vor.
- Teil 3: Die Bahnen von `c ↦ 2c` auf `F_11^4 ∖ {0}` sind die punktierten Geraden durch 0. Also ist `D = C/⟨1⟩` eine Vereinigung von Geraden durch 0, und `|D| = 121` gibt `p + 1 = 12` Geraden. □

Bei `n = 5` ist `{E_0, …, E_4}` ein Rahmen in `PG(3, p)` und die `F_T` sind seine zehn Kanten. Lineare Codes sind die Kegel über einer Geraden `S`.

**Rechnung `p = 11`, `n = 5` (B-r, zwei Programme).**

| Programm | Verfahren | Ergebnis | zyklenfrei |
|---|---|---|---|
| `untergruppe 11 mul:2` | exakte Überdeckung über `H`-Bahnen, keine weitere Symmetriebrechung | 6 048 Lösungen, `2,7·10⁶` Knoten | 72: Klassen `A` (60), `B` (12) |
| `kegel_suche 11 5` | Cliquen der Größe 12 im Verträglichkeitsgraphen auf 1 359 Punkten, Bahnzerlegung unter `S_5` | 232 Cliquen, `8,9·10⁸` Knoten | 6: vier vom Typ `A`, zwei vom Typ `B` |

- Alle übrigen Lösungen haben 220/220 zyklische Tripel.
- Die Verträglichkeit in `kegel_suche.c` (bilineare Form) wurde stichprobenweise gegen den Rangtest geprüft: 10 275 Paare, keine Abweichung.

**Die Codes** (Richtungen `v = (c_1 − c_0, …, c_4 − c_0)`, Spitze 0; Dateien in `codes/`, erzeugt von `kegelcode.py`):

- `S_A = {(0,1,1,2), (1,0,2,1), (1,1,3,3), (1,2,10,7), (1,3,6,4), (1,4,5,2), (1,5,7,0), (1,6,9,5), (1,7,8,6), (1,8,4,9), (1,9,0,8), (1,10,1,10)}`.
  - Sechs Punkte liegen auf einer Geraden `ℓ` (`(1, s, 2+s, 1+2s)` für `s ∈ {0, 1, 5, 9, 10, ∞}`).
  - Die anderen sechs liegen je in einer eigenen Ebene durch `ℓ`, sonst ohne Kollinearität.
- `S_B = {(0,1,7,7), (1,0,1,4), (1,1,8,0), (1,2,4,7), (1,3,0,3), (1,4,3,2), (1,5,6,10), (1,6,7,5), (1,7,2,6), (1,8,10,9), (1,9,9,1), (1,10,5,8)}`.
  - Sieben Punkte auf einer Geraden, die anderen fünf je in einer eigenen Ebene durch sie.

| Code | Wörter | Stärke 3 | zyklische Tripel | Translationen | Netze je Wort | Netze | weitere Spalten |
|---|---|---|---|---|---|---|---|
| Fünfeck (Fable) | 1331 | ja | 0/220 | 121 | `{2: 1210, 13: 121}` | 33 | 1 (440/660 zyklisch) |
| `A` | 1331 | ja | **0/220** | 11 | `{1: 660, 2: 660, 7: 11}` | 17 | **1 (0/660 zyklisch)** |
| `B` | 1331 | ja | **0/220** | 11 | `{2: 550, 3: 550, 14: 220, 31: 11}` | 51 | 0 |
| `A⁺` | 1331 | ja (6 Spalten) | **0/660** | 11 | – | 6 | 0 (Wort mit Index 1 in keinem Netz; Korrektur Nachtrag 187) |

- Die drei Verteilungen „Netze je Wort“ sind verschieden. Also sind Fünfeck, `A` und `B` paarweise nicht äquivalent (B-r).
- `A` und `B` sind nichtlinear: Der Raum der additiven Relationen hat Dimension 0.
- Die Zweierschnitte von `A⁺` (5-Netze) haben `F_11`-Rang 51 = `5·10 + 1`, also keine additive Relation.

## 4. Der zyklenfreie Code `A⁺`

`A⁺ = C(S_{A⁺})` ist wieder ein Kegel mit den Richtungen `(v, x_v)`:

`S_{A⁺} = {(0,1,1,2,2), (1,0,2,1,2), (1,1,3,3,4), (1,2,10,7,5), (1,3,6,4,7), (1,4,5,2,6), (1,5,7,0,1), (1,6,9,5,8), (1,7,8,6,10), (1,8,4,9,3), (1,9,0,8,9), (1,10,1,10,0)}`.

Dateien (SHA-256): `codes/kegel_A_plus_11.txt` `a3701586…61bbecc8a`, `codes/kegel_A_11.txt` `edccc351…e32f06f128`, `codes/kegel_B_11.txt` `7183dc18…dcdd588400` (vollständig in `output.txt` und `SHA256SUMS`).

**Prüfung (B-r).**
- Stärke 3, Index 1: `./verifiers/ca_verify codes/kegel_A_plus_11.txt 3 11` und `verify_independent.py … -n 1331 -k 6`, beide Exit 0. Das ist kein neuer CA-Wert (`N = 11³` bei `k = 6` ist trivial).
- Zyklische Tripel: 660 Tripel in 66 Zweierschnitten, zwei Tests je Tripel (Gruppentest; `F_11`-Rang der 3-Netz-Matrix `3p−3` oder `3p−2`), `fuenfeck.analyse` von Fable. 0 zyklisch, kein Widerspruch zwischen den Tests.
- `A⁺` ohne letzte Spalte ist `A` (`kegelcode.py`). Alle sechs Punktierungen haben die Netze-je-Wort-Verteilung von `A`.
- Die sechste Spalte ist eindeutig: `zerlegung.py` (Netze mit `aufstieg.c`) und `gegenprobe_zerlegung.py` (Netze mit eigenem Algorithmus X in Python) finden je 17 Netze und genau eine Zerlegung.
- Keine siebte Spalte: In beiden Programmen liegt das Wort mit Index 1, `(0,0,1,1,2,2)`, in keinem Netz (das Nullwort liegt in allen sechs; Korrektur Nachtrag 187, K2 Dot); `gegenprobe_zerlegung.py` findet 6 Netze insgesamt und keine Zerlegung.

**Satz 8 (B mit Nr. 6, 7).** Bei `p = 11` ist jeder zyklenfreie Kegelcode mit sechs Spalten zu `A⁺` äquivalent, und es gibt keinen mit sieben Spalten.
*Beweis.* Punktieren eines Kegels gibt einen Kegel (Bild der Ebenen), und Zyklenfreiheit vererbt sich (Fable §1). Ein zyklenfreier Kegel mit sechs Spalten hat also eine Punktierung, die zu `A` oder `B` äquivalent ist. `B` hat keine sechste Spalte, `A` genau eine; die Äquivalenz trägt die Zerlegung mit. Ein zyklenfreier Kegel mit sieben Spalten hätte eine Punktierung äquivalent zu `A⁺`, und `A⁺` hat keine siebte Spalte. □

Eine dritte, unvollständige Probe: `kegel_suche 11 6` (Cliquen in `PG(4, 11)`, 13 959 zulässige Punkte) lief 30 min und schaffte 9 von 50 Bahnen. Gefunden wurden 4 zyklenfreie Kegel; alle Punktierungen haben die Verteilung von `A`.

## 5. Was das für die Stufen heißt

Stand bei `p = 11` (Fables Tabelle §1, fortgeschrieben):

| Spalten `n` | `s = 3` | `s = 4` |
|---|---|---|
| 5 | falsch (Fünfeck, `A`, `B`) | falsch (K1) |
| 6 | **falsch** (`A⁺`) | offen |
| 7 | **offen**; wahr für Kegel (Satz 8) | – |
| benötigt | `n ≤ 16 − t` | `n ≤ 17 − t` |

**Nr. 10 (B).** Hat ein zyklenfreier `(6, 11³, 4)`-Code eine Translation der Ordnung 11, so hat sie Gewicht 6.
*Beweis.* Gewicht `≥ 4` wegen Abstand 4. Bei Gewicht 4 gibt Punktieren einer verschobenen Spalte einen zyklenfreien `(5, 11³, 3)`-Code mit Translation vom Gewicht 3, gegen Lemma 1. Bei Gewicht 5 gibt es einen mit Gewicht 4. Der ist nach Nr. 3 zum Fünfeck-Code äquivalent, und dessen einzige sechste Spalte gibt 440 zyklische Tripel (Fable Nr. 5). □

**Lesart.**
- Fables Stütze für `Z_3(11, 6)` („alle bekannten `(6, 11³, 4)`-Codes haben zyklische Tripel“, C) ist widerlegt. Die Kopplung von sechs Spalten eines Dreierschnitts erzwingt bei `p = 11` kein zyklisches Tripel.
- Das Gegenmodell sitzt in einer Familie, die Fables Satz T nicht erfasst: nur 11 Translationen, dafür die volle Skalargruppe.
- Für `Z_3(11, 7)` gilt jetzt: Ein Gegenbeispiel hat keine Kegel-Punktierung, und keine seiner Punktierungen auf sechs Spalten ist zu `A⁺` äquivalent. Das ist eine schmale Stütze (C), die gleiche Art wie Fables Stütze für die Stufe sechs.
- Die Kegelfamilie hat eine einfache Geometrie (`p + 1` Punkte, Sekanten meiden Rahmenunterräume). Ob sie bei `p = 13` oder für größere `p` weiter reicht, ist nicht gerechnet.

## 6. Kosten

| Suche | Knoten | Belegart | Stand |
|---|---|---|---|
| Gewicht 5, `p = 7` | `6,1·10⁵` (Schätzung `5,2–6,6·10⁵`) | B-r, S | gelaufen, 3 s |
| Gewicht 4, `p = 7` | `9 550` (Schätzung `9,7·10³–1,0·10⁴`) | B-r, S | gelaufen |
| Gewicht 4, `p = 11`, ohne Beschnitt | `≈ 10⁹` | S | – |
| Gewicht 4, `p = 11`, mit Beschnitt | `9,4·10⁷` | B-r | gelaufen, 4 × 8 min |
| Gewicht 5, `p = 11` | `≈ 2·10²⁸` (zwei Saaten: `1,8·10²⁸`, `2,6·10²⁸`) | S | **nicht machbar** |
| Gewicht 5, `H` = Spaltenzykel | `6,2·10⁷` (Schätzung `6,2·10⁷`) | B-r | gelaufen, 30 min |
| Gewicht 5, `H = ⟨c ↦ 3c⟩` (Ordnung 5, Quadrate) | `≈ 2,1·10⁹` | S | nicht gelaufen (rund 12 CPU-h) |
| Gewicht 5, `H = ⟨c ↦ −c⟩` | `≈ 1,7·10¹⁷` | S | nicht machbar |
| ohne Symmetrieannahme, `p = 5` | `100 834` (Schätzung `1,01·10⁵`) | B-r, S | gelaufen |
| ohne Symmetrieannahme, `p = 7` | `≈ 6·10¹³ – 3·10¹⁴` | S | – |
| ohne Symmetrieannahme, `p = 11` | `≈ 2–5·10⁵⁰` | S | – |

- Durchsatz: rund `5·10⁴` Knoten/s und Kern (`translation.c`, `p = 11`). Gewicht 5 voll wären rund `10¹⁶` Kernjahre.
- Knuth-Schätzer: zufällige Pfade mit derselben Verzweigung (MRV, Symmetrieregeln) wie die Suche, Gewicht = Produkt der Verzweigungsgrade. Bei den beschnittenen Gewicht-4-Läufen war der Schätzer stark schwanzlastig (`10⁴` bis `8·10⁶` bei 20 000 Pfaden gegen tatsächlich `6,3·10⁷` in Bahn 0); dort gilt nur die Messung.
- Die Suche ohne Symmetrieannahme nutzt nur das Nullwort und je Spalte „kleinstes unbenutztes Symbol“; die Spaltenvertauschungen brächten höchstens den Faktor 120.

## 7. Was nicht gezeigt ist

- Gewicht 5 bei `p = 11` ist nicht vollständig. Gerechnet sind die Teilklassen Kegel (`c ↦ 2c`) und Spaltenzykel. Weitere zyklenfreie Codes mit Translation vom Gewicht 5 sind möglich.
- `Z_3(11, 7)` ist offen, ebenso `Z_4(11, 6)`.
- Satz K, Lemma 1, Satz 8, Nr. 10 sind Handbeweise, nicht gegengelesen.
- Die Äquivalenz der 966 Gewicht-4-Lösungen zum Fünfeck-Code beruht auf `kanon.c` allein; die Probe (Netze je Wort, sechste Spalte) stimmt.
- Literatur wurde nicht gesucht. Ob Kegelcodes dieser Art (Vereinigung von `p + 1` Ebenen durch eine Gerade) oder zyklenfreie `(6, p³, 4)`-Codes bekannt sind, ist offen.

---

# Teil 2: Drei weiterführende Punkte

| Nr. | Punkt | Art | Abbruchkriterium |
|---|---|---|---|
| 1 | **Stufe sieben: `Z_3(11, 7)`.** (a) Teilklasse `H = ⟨c ↦ 3c⟩` (Quadrate, Ordnung 5) bei Gewicht 5 rechnen; sie enthält Fünfeck, `A`, `B` und alle „Halbkegel“. Geschätzt `2,1·10⁹` Knoten, also rund 3 h auf vier Kernen mit der Aufteilung aus §2. Jeden zyklenfreien Fund mit `zerlegung.py` auf eine sechste und siebte Spalte prüfen. (b) Kegel mit sechs Spalten vollständig mit der Cliquensuche (`kegel_suche 11 6`, rund 3 h) als dritte Prüfung von Satz 8. | Rechnung | Lauf über 6 h: aufteilen und melden |
| 2 | **Struktur von `A`, `A⁺`.** Automorphismengruppe bestimmen; die Punktmenge `S_A` (6 auf einer Geraden, `{0, 1, 5, 9, 10, ∞}`, plus 6) algebraisch beschreiben; prüfen, ob die Konstruktion zu einer Familie für weitere `p` gehört (Kegel bei `p = 13, 17, 19` mit `kegel_suche`). | Theorie mit kleiner Rechnung | keine Familie bei `p = 13` |
| 3 | **Gegenlese und Literatur.** Lemma 1, Satz K, Satz 8, Nr. 10; die Äquivalenz der Gewicht-4-Klasse zum Fünfeck-Code mit einem zweiten Programm (explizite Abbildung). Literatur: Kegel- bzw. „Ebenen durch eine Gerade“-Konstruktionen für MDS-Codes über Primkörpern, nichtlineare `(6, p³, 4)`-Codes. | Gegenlese, ein anderes Modell | Fehler in Satz K oder Fundstelle |

# Reproduktion

```
cd scripts/fernziel/p11_stufe6 && sha256sum -c SHA256SUMS
./run_all.sh | diff - output.txt        # rund 22 min Wandzeit, vier Kerne
VOLL=1 ./run_all.sh                      # zusaetzlich Spaltenzykel (rund 30 min)
```

Lauf-ID `P11-STUFE6`. Zielzelle: keine CA-Zelle; gerechnet wurde an den Hilfscodes `(5, p³, 3)` und `(6, 11³, 4)`. Hardware: Container, 4 Kerne, gcc `-O2`, Python 3. Seeds nur für Schätzer (1, 2, im Skript). Durchsatz `≈ 5·10⁴` Knoten/s und Kern; `moves/sec` entfällt (vollständige Aufzählungen). Bestwert: zyklenfreier `(6, 11³, 4)`-Code `A⁺`.

# HANDOVER

```
branch: claude/p11-stufe6
commit: siehe PR
target: Z_3(11,6), erster Rechenschritt (Fable Teil 2 Punkt 1)
ergebnis: Z_3(11,6) FALSCH: zyklenfreier (6,11^3,4)-Code A+ (Kegel, 0/660 zyklisch, keine 7. Spalte).
  Kalibrierung p=7: nur lineare (3 s). Gewicht 4, p=11 vollstaendig: zyklenfrei nur Fuenfeck.
  Gewicht 5 voll nicht machbar (~2e28 Knoten); Teilklassen: Kegel -> A, B (neu, nichtlinear);
  Spaltenzykel -> Fuenfeck, B. A hat genau eine 6. Spalte (A+), B keine. Kein zyklenfreier
  Kegel mit 7 Spalten. Naechste Stufe: Z_3(11,7)
live_record: keiner
run_log (letzte 3, unveraendert): P11-FOLGEN | LEMMA-Z-GLIED | GEGENLESE-F1-F2-348
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers.py 23/23;
  git diff main -- verifiers/ leer; kein Array unter results/
files: 20 neu (dieses Dokument; scripts/fernziel/p11_stufe6/: translation.c, untergruppe.c, kanon.c,
  kegel_suche.c, ohne_symmetrie.c, auswertung.py, fuenfeck_bezug.py, kegel.py, kegelcode.py,
  kegel_klassen.py, sechste.py, gegenprobe_zerlegung.py, codes/ (3 Dateien), run_all.sh, output.txt,
  SHA256SUMS, .gitignore) / 0 geaendert / geschuetzte Pfade: leer
deviations: THEOREMS/RUN_LOG/STATUS/FERNZIEL nicht geaendert (Auftrag, entgegen AGENTS.md 2);
  Gewicht 5 nur Teilklassen; kegel_suche 11 6 nach 30 min abgebrochen (9/50 Bahnen); keine Literatur.
  Budget: Erstlaeufe ca. 95 CPU-min (davon 30 min Spaltenzykel, 30 min kegel 6), Repro 1 x run_all (22 min Wand, 40 CPU-min)
unverified: Lemma 1, Satz K, Satz 8, Nr. 10: Handbeweise (B), nicht gegengelesen; Gewicht-4-Vollstaendigkeit
  und Kegelklassifikation n=5: B-r (Kegel zwei Programme, Gewicht 4 eines); Aequivalenz Gewicht-4-Klasse =
  Fuenfeck: kanon.c allein; Kosten: Knuth-Schaetzung (S); Neuheit offen
repro: cd scripts/fernziel/p11_stufe6 && sha256sum -c SHA256SUMS && ./run_all.sh | diff - output.txt
  (A+: codes/kegel_A_plus_11.txt, SHA-256 siehe output.txt)
decision_question: Teil 2 Punkt 1 (Z_3(11,7), Teilklasse Quadrate, ~3 h auf 4 Kernen) vor Punkt 2
  (Struktur von A+)? Vorhersage Punkt 1: keine zyklenfreie 7-Spalten-Erweiterung; Tabellenwert: entfaellt
```
