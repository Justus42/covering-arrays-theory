# R1-TABELLE: beste bewiesene Untergrenze für kleine `q` (`docs/fernziel/R1_TABELLE.md`)

**Stand:** 06.12.2026, Claude Code (Cloud), ein Durchgang. Auftrag [`AUFTRAG_R1_TABELLE.md`](auftraege/AUFTRAG_R1_TABELLE.md); Abnahme: Claude (Opus), Prüfer R1. Keine Meldung nach außen. Keine neue Mathematik: ausgewertet werden nur die abgenommenen Ungleichungen S1–S5.

## Ergebnis

- Für jedes ungerade `q` mit `9 ≤ q ≤ 101` liegt die beste bewiesene Schranke `d(q)` über dem Tabellenwert von ca-tools (12 bzw. 11 bei `q = 9`). Bei `q = 7` bleibt es bei 11 (S1 = CKRS).
- Maßgeblich: S1 bis `q = 25` (bei `q = 21` S2 = 42), ab `q = 27` S5 (bei `q = 29` S1 = S5 = 47; bei `q = 33` S2 = 66). S3 und S4 sind nirgends maßgeblich.
- `q = 101`: S5 = 351 (Pflichtwert ≥ 339 aus K4-fin), also `CAN(3, 103, 101) ≥ 1 030 652`.
- ca-tools `table/` deckt bei `t = 3` nur `v ≤ 25`. Vergleichbar sind die Zeilen `q = 7 … 25`; dort gewinnt die Tabelle +6 (`q = 9`) bis +30 (`q = 21`).
- Alle Pflichtkontrollen bestanden. Die Zweitimplementierung gibt für S1 und S5 dieselben Werte aus (Abschnitt Kontrollen).

## Vergleichsstand ca-tools

`chrispbsmolen/ca-tools`, `main` am Commit `f3628a35caed3dc9f08c67cc4781d3efbe0417e1` (Commit-Zeit 06.12.2026 20:54 UTC), geholt am 06.12.2026.

| Datei | SHA-256 |
|---|---|
| `table/lower_bounds.csv` | `412b4c29c8ed58531242693e6724a898abd963b67828a5d2c75d5bd665d236ca` |
| `table/ca_frame.csv` | `a9f47a48d98d4bc6666c278bc2e8cc15286aef31b837a32f22e6e2a45735bed5` |

- S0: Zeile mit `t = 3`, `v = q`, `k_min ≤ q+2 ≤ k_max` in `lower_bounds.csv`. Für `q = 7 … 25` ist das genau eine Zeile, Regel R15 (CKRS 2010, Thm. 8.1). Für `q ≥ 27` gibt es keine Zeile (die Tabelle endet bei `v = 25`). CKRS selbst gibt dort 12.
- Obergrenze: kleinstes `N` in `ca_frame.csv` oder `derived.csv` mit `t = 3`, `v = q`, `k ≥ q + 2` (CAN ist monoton in `k`), als `Δ = N − q³`. Bei `q = 15` und `q = 23` stammt sie aus `k = 18` bzw. `k = 26`, weil für `k = q + 2` keine Zeile vorliegt. `derived.csv` hat für diese Zellen keinen kleineren Wert.

## Tabelle

`d(q) = max(S1–S5)`: kleinstes `d`, das keine der Schranken ausschließt; also `CAN(3, q+2, q) ≥ q³ + d(q)`. „—“: Schranke nicht anwendbar bzw. kein Tabellenwert. S6 nur zur Information (C), zählt nicht.

| q | S0 | S1 | S2 | S3 | S4 | S5 | max | maßgeblich | CAN-Untergrenze `q³ + max` | Obergrenze Tabelle (Δ) | S6 |
|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| 7 | 11 | 11 | — | 5 | 2 | 4 | **11** | S1 | 354 | 127 | 4 |
| 9 | 11 | 17 | — | 8 | 3 | 6 | **17** | S1 | 746 | 216 | 7 |
| 11 | 12 | 17 | — | 11 | 4 | 9 | **17** | S1 | 1348 | 539 | — |
| 13 | 12 | 23 | — | 14 | 5 | 12 | **23** | S1 | 2220 | 897 | 12 |
| 15 | 12 | 23 | — | 18 | 6 | 15 | **23** | S1 | 3398 | 712 | — |
| 17 | 12 | 29 | — | 21 | 8 | 19 | **29** | S1 | 4942 | 1865 | — |
| 19 | 12 | 29 | — | 25 | 9 | 23 | **29** | S1 | 6888 | 2888 | — |
| 21 | 12 | 35 | 42 | 29 | 11 | 27 | **42** | S2 | 9303 | 2856 | 27 |
| 23 | 12 | 35 | — | 33 | 12 | 32 | **35** | S1 | 12202 | 3417 | — |
| 25 | 12 | 41 | — | 37 | 14 | 37 | **41** | S1 | 15666 | 3000 | — |
| 27 | — | 41 | — | 41 | 16 | 42 | **42** | S5 | 19725 | — | — |
| 29 | — | 47 | — | 45 | 18 | 47 | **47** | S1/S5 | 24436 | — | — |
| 31 | — | 47 | — | 49 | 20 | 53 | **53** | S5 | 29844 | — | 53 |
| 33 | — | 53 | 66 | 54 | 22 | 58 | **66** | S2 | 36003 | — | — |
| 35 | — | 53 | — | 58 | 24 | 64 | **64** | S5 | 42939 | — | — |
| 37 | — | 59 | — | 63 | 26 | 70 | **70** | S5 | 50723 | — | — |
| 39 | — | 59 | — | 67 | 29 | 77 | **77** | S5 | 59396 | — | — |
| 41 | — | 65 | — | 72 | 31 | 83 | **83** | S5 | 69004 | — | — |
| 43 | — | 65 | — | 76 | 33 | 90 | **90** | S5 | 79597 | — | — |
| 45 | — | 71 | — | 81 | 36 | 97 | **97** | S5 | 91222 | — | — |
| 47 | — | 71 | — | 86 | 38 | 104 | **104** | S5 | 103927 | — | — |
| 49 | — | 77 | — | 91 | 41 | 111 | **111** | S5 | 117760 | — | — |
| 51 | — | 77 | — | 96 | 43 | 119 | **119** | S5 | 132770 | — | 119 |
| 53 | — | 83 | — | 101 | 46 | 126 | **126** | S5 | 149003 | — | — |
| 55 | — | 83 | — | 105 | 49 | 134 | **134** | S5 | 166509 | — | — |
| 57 | — | 89 | 114 | 110 | 52 | 142 | **142** | S5 | 185335 | — | — |
| 59 | — | 89 | — | 116 | 54 | 150 | **150** | S5 | 205529 | — | — |
| 61 | — | 95 | — | 121 | 57 | 158 | **158** | S5 | 227139 | — | — |
| 63 | — | 95 | — | 126 | 60 | 166 | **166** | S5 | 250213 | — | — |
| 65 | — | 101 | — | 131 | 63 | 175 | **175** | S5 | 274800 | — | — |
| 67 | — | 101 | — | 136 | 66 | 183 | **183** | S5 | 300946 | — | — |
| 69 | — | 107 | 138 | 141 | 69 | 192 | **192** | S5 | 328701 | — | — |
| 71 | — | 107 | — | 147 | 72 | 201 | **201** | S5 | 358112 | — | 201 |
| 73 | — | 113 | — | 152 | 76 | 210 | **210** | S5 | 389227 | — | — |
| 75 | — | 113 | — | 157 | 79 | 220 | **220** | S5 | 422095 | — | — |
| 77 | — | 119 | 154 | 163 | 82 | 229 | **229** | S5 | 456762 | — | — |
| 79 | — | 119 | — | 168 | 85 | 238 | **238** | S5 | 493277 | — | — |
| 81 | — | 125 | — | 173 | 89 | 248 | **248** | S5 | 531689 | — | — |
| 83 | — | 125 | — | 179 | 92 | 258 | **258** | S5 | 572045 | — | — |
| 85 | — | 131 | — | 184 | 95 | 268 | **268** | S5 | 614393 | — | — |
| 87 | — | 131 | — | 190 | 99 | 278 | **278** | S5 | 658781 | — | — |
| 89 | — | 137 | — | 195 | 102 | 288 | **288** | S5 | 705257 | — | — |
| 91 | — | 137 | — | 201 | 106 | 298 | **298** | S5 | 753869 | — | — |
| 93 | — | 143 | 186 | 207 | 109 | 308 | **308** | S5 | 804665 | — | — |
| 95 | — | 143 | — | 212 | 113 | 319 | **319** | S5 | 857694 | — | — |
| 97 | — | 149 | — | 218 | 116 | 329 | **329** | S5 | 913002 | — | — |
| 99 | — | 149 | — | 224 | 120 | 340 | **340** | S5 | 970639 | — | — |
| 101 | — | 155 | — | 229 | 124 | 351 | **351** | S5 | 1030652 | — | 351 |

Maschinenlesbar mit Zeugen: [`data/r1_untergrenzen.csv`](../../data/r1_untergrenzen.csv). Zuwachs gegen S0 (nur `q ≤ 25`): `q = 9`: +6, 11: +5, 13: +11, 15: +11, 17: +17, 19: +17, 21: +30, 23: +23, 25: +29; `q = 7`: 0.

## Spalten und Belegart

- **S0** (Literatur): Tabellenwert R15 = CKRS 2010, Thm. 8.1, am oben genannten Commit.
- **S1** (B): `D(q) = min{2q, ⌈q²(q−1)L/(C(q+1,3) − L)⌉}`, `L = ⌈q/4⌉`, R1b aus [`R1_CKRS_UNGERADE_SEKANTEN.md`](R1_CKRS_UNGERADE_SEKANTEN.md) §4–§5; Füredi Thm. 2.1 als Literatur. Ganzzahlig ausgewertet.
- **S2** (B): `2q`, wo Bruck–Ryser keine projektive Ebene der Ordnung `q` zulässt (`q ≡ 1 mod 4`, keine Summe zweier Quadrate): `q = 21, 33, 57, 69, 77, 93`. BR-CA aus [`R1_KOPPLUNG_SUPERLINEAR.md`](R1_KOPPLUNG_SUPERLINEAR.md) §1.
- **S3** (B): K1-fin, ebd. §5, exakt rational; jedes `d` unter dem Ergebnis einzeln als verletzt geprüft.
- **S4** (A, Lean oct #67): K3-fin in Fassung (b) wie `K3FinBound`: `d` ist ausgeschlossen, wenn rationale `0 < ε < 1/3`, `b > 0`, `Y ≥ 0` existieren mit `2B_b³B_R ≤ 9ε⁴Y³`, `L = A_q − B_S/(2ε) − Y > 0` und `9(1−3ε)³L² > 2d²C_b³`. `b` und `ε` frei; `Y` ist eine rationale obere Schranke der Kubikwurzel. Die Gleichwertigkeit (b) ⇔ Prosa-K3-fin ist B.
- **S5** (Eingänge A/B, Auswertung Rechnung): K-Kette aus [`R1_EXPONENT_32_CHATGPT.md`](R1_EXPONENT_32_CHATGPT.md) §5.1–§5.2 mit (M11) `a + g ≥ 1`. Es gilt `a⁴ = 2P₀³R₀/(9A³)` und `g² = S₀(1/2 + h₀/3)/A`, mit den **exakten** Budgets bei diesem `q`: `A = A_q`, `S₀ = B_S`, `R₀ = B_R`, `P₀ = B_b`, `h₀ = C_b` (`N = q³ + d`, `k = q + 2`). Die Vereinfachungen aus §5.3 (`A₀, s₀, r₀, p₀, t₀`, `b = 2q/3`) sind nicht verwendet. `d` gilt als ausgeschlossen, wenn rationale `b, α, γ` mit `a⁴ < α⁴`, `g² < γ²` und `α + γ < 1` gefunden und exakt geprüft sind; das ist die wurzelfreie Form aus `K4Chain.lean`. Eingänge: (4.1) A (#66), (7.1)/(W) und Budgets (2.5), (7.3) A (#67), (M7) A (#69), (M8), (M9), (M11) B ([Gegenlese](R1_EXPONENT_32_GEGENLESE_CLAUDE.md)).
- **S6** (C, zählt nicht): Unterzertifikat `L` von `d_M` aus R1_EXPONENT_32 §4.3.

## Verfahren

- Alle Entscheidungen über „`d` ausgeschlossen“ sind exakt (`fractions.Fraction`, ganze Zahlen). Gleitkomma dient nur dazu, Kandidaten für `b` (S4, S5) und `ε` (S4) vorzuschlagen. Ein Kandidat zählt erst nach exakter Prüfung.
- **Monotonie in `d`.** Bei festem `b` (und `ε`) wachsen `B_S`, `B_R`, `B_b`, `C_b` streng mit `d`: Alle enthalten `d/(q³+d)`, `B_S` zusätzlich `q² + d`. `A_q` hängt nicht von `d` ab. Bei S5 wachsen damit `a` und `g`, bei S4 fällt `L` und `2d²C_b³` wächst. Ein Zeuge `(b, ε)` für `d` schließt daher jedes kleinere `d ≥ 1` aus. `d = 0` ist überall direkt ausgeschlossen, weil `A_q > 0`. Zusätzlich ist jedes `d` unter dem Ergebnis **einzeln** mit eigenem Zeugen geprüft. Bei S5 ist außerdem der Zeuge des größten ausgeschlossenen `d` an allen kleineren `d` exakt nachgeprüft.
- **S5 ist das Optimum über `b`.** Für das Ergebnis `d = S5(q)` zeigt ein Zertifikat, dass **kein** reelles `b > 0` den Wert `a + g < 1` liefert. Grundlage: `a(b)` wächst und `g(b)` fällt in `b`, also gilt auf `[b₁, b₂]` die Abschätzung `a + g ≥ a(b₁) + g(b₂)`. Die Ränder `b ≤ q·2⁻⁴⁰` und `b ≥ q·2⁴⁰` sind über `g` bzw. `a` erledigt. Verwendet werden untere rationale Wurzelschranken und eine adaptive Zerlegung (80–297 Intervalle). Das Zertifikat liegt für alle 48 `q` vor (Spalte `S5_zertifikat_kein_b`). Die S5-Spalte ist also der genaue Wert der K-Kette, nicht nur eine Suchgrenze.
- **S4** ist das Beste aus einer Gittersuche (`ε = i/300`) mit Goldener-Schnitt-Suche in `log b` und Verfeinerung. Ein Optimalitätszertifikat über `(b, ε)` gibt es nicht. Die Werte sind gültige Untergrenzen, aber möglicherweise nicht das Maximum von K3-fin. Das ändert nichts an der Spalte max: S4 liegt überall weit unter S5.
- Zweitimplementierung [`zweit_s1_s5.py`](../../scripts/r1_tabelle/zweit_s1_s5.py), getrennt geschrieben, ohne Import aus dem Hauptprogramm. S1 läuft dort per direkter Suche über die Ungleichung (4.2). S5 wird **ohne Wurzel** entschieden: `a + g < 1 ⇔ Y < 1`, `W := 1 + 6Y + Y² − X > 0` und `16Y(1+Y)² < W²` (`X = a⁴`, `Y = g²`). Die Werte für `b` kommen aus einem eigenen Gitter `b/q = 2^{j/16}` mit rationaler Dreiteilung (Dezimal, 60 Stellen, nur zur Auswahl). Zu jedem Ausschluss werden rationale `α, γ` ausgegeben und geprüft.

## Kontrollen

| Kontrolle | Soll | Ist | Befund |
|---|---|---|---|
| S1 bei `q = 9, 13, 25` | 17, 23, 41 | 17, 23, 41 | bestanden |
| S3 = Spalte K1-fin, R1_KOPPLUNG §8.1 (`q = 7 … 25, 31, 33, 49, 101`) | 5, 8, 11, 14, 18, 21, 25, 29, 33, 37, 49, 54, 91, 229 | gleich | bestanden (14/14) |
| S5 bei `q = 101` | ≥ 339 | 351 | bestanden |
| S4, S5 ≤ `U` (R1_EXPONENT_32 §4.3, `q = 7, 9, 13, 21, 31, 51, 71, 101`) | `U` = 8, 13, 25, 57, 106, 231, 387, 659 | S4 ≤ 124, S5 ≤ 351 | bestanden (16/16) |
| jede Schranke < Δ der Tabelle (`q ≤ 25`) | 127, 216, 539, 897, 712, 1865, 2888, 2856, 3417, 3000 | max ≤ 42 | bestanden (10/10); für `q ≥ 27` kein Tabellenwert |
| Zweitimplementierung S1, S5 (alle 48 `q`) | identisch | Zeile `S1S5` beider Läufe byte-gleich (`diff` leer) | bestanden |
| Wiederholung Hauptlauf | byte-gleich | CSV und Protokoll byte-gleich | bestanden |

Nebenbefund (Information, C-Bezug; Korrektur 07.12. durch Claude): S5 stimmt an sieben der acht `q` aus §4.3 mit dem dortigen `L` überein (4, 12, 27, 53, 119, 201, 351). Bei `q = 9` ist S5 = 6, das `L` dort 7; die Ursache ist nicht geklärt. Das `L` dort ist das Minimum über drei Alternativen auf einem `b`-Gitter. An den sieben übereinstimmenden `q` bringen die Alternativen 2 und 3 mit freiem `b` nichts über Alternative 1 hinaus.

Nachtrag 07.12.: Für `q = 7` gilt nach der Bemerkung „Order seven“ im Manuskript (PR #221; Hall, BBFT Satz 6) `Δ₇ ≥ 14`. Die Spalten S1–S5 und `data/r1_untergrenzen.csv` bleiben bei 11, weil sie nur S1–S5 auswerten.

## Lauf (Pflichtfelder `AGENTS.md` §2)

- Datum/Phase: 06.12.2026, Fernziel R1, Runde R1 Punkt 1. Lauf-ID `R1-TABELLE`.
- Ziel: `Δ(3, q+2, q)` von unten, ungerades `q = 7 … 101` (48 Zellen `CA(N; 3, q+2, q)`).
- Modus: exakte rationale Auswertung, keine Suche nach Arrays; Parameter: S4 `ε`-Gitter `i/300` (`i = 1 … 99`) und Goldener Schnitt in `log b`; S5 Goldener Schnitt in `log b` (120 Schritte), Wurzelschranken mit bis zu 40 Dezimalstellen; kein Zufall, kein Seed.
- Hardware: Cloud-Container, Intel Xeon 2,30 GHz, 4 Threads (genutzt 1), Python 3.13.
- Laufzeit: Hauptlauf 33 s (zweimal), Zweitimplementierung 6 min 13 s; gesamt rund 7,5 min. Durchsatz: entfällt (keine Züge).
- Bestwert: `q = 101`, `d ≥ 351`; Tabelle oben.
- Belegart: Rechnung exakt, dual implementiert (S1, S5); die Schranken selbst tragen die Belegart ihrer Spalte (S1–S3 B, S4 A, S5 Eingänge A/B).

## Reproduktion

```bash
git clone https://github.com/chrispbsmolen/ca-tools && git -C ca-tools checkout f3628a35caed3dc9f08c67cc4781d3efbe0417e1
CT=ca-tools/table
python3 scripts/r1_tabelle/r1_tabelle.py --lower-bounds $CT/lower_bounds.csv --frame $CT/ca_frame.csv --derived $CT/derived.csv --write
python3 scripts/r1_tabelle/zweit_s1_s5.py
```

| Datei | SHA-256 |
|---|---|
| `scripts/r1_tabelle/r1_tabelle.py` | `73fdc75ff09991776886c2f8737dac41c35f57e6fae37ccb484f239bc5038bab` |
| `scripts/r1_tabelle/zweit_s1_s5.py` | `14504fd0e9fa588d21135ba82b956b8368c4da7b3ca225b7334e9f0244b4bba3` |
| `data/r1_untergrenzen.csv` | `dd6f708d900da4e7bf6119604e0aa2a5d1ac0458322b26353e92d3644edb31f8` |
| [`r1_tabelle/lauf_haupt.txt`](r1_tabelle/lauf_haupt.txt) | `42257343ca5e0124762e3b8ef00e231c3d4fc00f24cb8551ecd0a0d7e785f3b8` |
| [`r1_tabelle/lauf_zweit.txt`](r1_tabelle/lauf_zweit.txt) | `7087459dcaf6079bcb4cc219423eb5385ceee22fffcae9f148b2879af85b8122` |

## Hinweise (C, nicht ausgewertet)

- S2 nutzt nur, dass für `d < 2q` ein OA-Schnitt existiert. Bei den sechs Bruck–Ryser-Ordnungen (`q = 21, 33, 57, 69, 77, 93`) liegt S5 ab `q = 57` ohnehin darüber. Eine Kopplung der Fälle `d ≥ 2q` mit S5 ist hier nicht untersucht.
- S4 (K3-fin) verliert gegenüber S5 durch die Markov-Ausnahmemengen etwa den Faktor 3. Für kleine `q` hat es keine Rolle.

## Frage an Justus (Vorschlag, keine Meldung)

Welche Zeilen sollen als Untergrenzen bei ca-tools gemeldet werden? ca-tools führt Untergrenzen nur für `v ≤ 25`. Möglich wären:
- (a) `q = 9 … 25` mit S1 bzw. S2: 9 Zellen, Belegart B;
- (b) nur `q = 21` (S2 = 42, Bruck–Ryser + Füredi), die kürzeste Herleitung;
- (c) keine, bis das R1-Manuskript eingereicht ist.

Die Werte ab `q = 27` (S5) hätten in der Tabelle keine Zeile.
