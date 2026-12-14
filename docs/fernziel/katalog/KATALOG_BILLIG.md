# KATALOG-BILLIG: billige lochfreie 3-Schnitte (`docs/fernziel/katalog/KATALOG_BILLIG.md`)

- **Datum / Phase:** 08.12.2026, R3/R4 (`t = q`, `k = q + 2`), Datengrundlage für „Stabilität bis `ρ ≈ 3/2`“ (TQ-PROJ, Teil 2 von H-Nein). Auftrag: [`AUFTRAG_KATALOG_BILLIG.md`](../auftraege/AUFTRAG_KATALOG_BILLIG.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `ccr-16ce0666-4zrzem`, Basis `main @ 6b45060`.
- **Lauf-ID:** `KATALOG-BILLIG`. **Zielzellen:** keine Array-Zelle. Gegenstand sind lokale 3-Schnitte `S ⊆ [q]^3` für `CAN(q, q+2, q)`, `q = 4, 5`.
- **Modus:** vollständige Aufzählung mit Klassifikation, ohne neue Beweise. Werkzeuge: [`scripts/fernziel/katalog/`](../../../scripts/fernziel/katalog/). Keine Zufallsanteile im Hauptlauf; der Seed `20261208` gilt nur für die Gate-0-Stichproben.
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne, 15 GiB; `gcc 13.3.0 -O2`, Python 3.13.18.
- **Zeit:** Sitzung rund 75 min. Rechenzeit (Wand) rund 50 min, davon:
  - Hauptläufe: `q = 4` 3 s; `q = 5` bei `5/4` 5,3 min (14,4 min CPU); bei `13/10` 25,5 min (66,3 min CPU).
  - Gate 0: rund 15 min, Rohzählung `k = 6` auf 4 Kernen.
  - Vorversuche rund 6 min.

  CPU-Summe rund 2 h. Keine Wiederholungsläufe (deterministisch; Prüfsummen in `out/SHA256SUMS`).
- **Belegart:** Rechnung exakt (vollständige Aufzählung). Bei `q = 4` ist der Katalog bis `k = 6` gegen eine Rohzählung ohne jede Reduktion geprüft, bei `k = 7…11` stützt er sich auf die Reduktionen. Bei `q = 5` stützt er sich auf die Reduktionen R1–R3b (A3) und R4/R5 (hier, §1).

## Ergebnis

| `q` | Schwelle | `k ≤` (R1) | Klassen | markierte Mengen | kleinstes `ρ` | Klassen ohne Zweier/Pin (kleinstes `ρ`) | Klassen mit Pin | mit Muster |
|---:|---|---:|---:|---:|---|---|---:|---:|
| 4 | `ρ < 3/2` | 11 | **110** | 5 857 344 | `1` | **2** (`1`) | 12 | 1 |
| 5 | `ρ < 5/4` | 10 | **10** | 29 808 000 | `1` | **3** (`6/5`) | 0 | 0 |
| 5 | `ρ < 13/10` | 11 | **28** | 101 736 000 | `1` | **4** (`6/5`) | 3 | 1 |

`q = 5` ab `4/3` lief nicht (Budget, §6). Klassen gibt es bei `q = 4` nur für `k = 2…6` und bei `q = 5` (`< 13/10`) für `k = 2…5, 7`; für die übrigen `k ≤ R1` findet die Aufzählung keine Menge.

**Kernfrage: Gibt es billige Klassen ganz ohne Zweierflächen und Pins?** Ja, in beiden `q`. Sie haben nur Singletons und schwere Flächen.

| `q` | `k` | `ρ` | `Z` | `T` | schwere Flächen | Profil | Geraden | Vertreter |
|---:|---:|---|---:|---:|---:|---|---|---|
| 4 | 2 | **`1`** | 6 | 1 | 3 | `[3/3/3][3/3/3][3/3/3]` | `1:18` | `023.302.321.110.220.330` (= `S_2'` aus A3, Bahn 13 824) |
| 4 | 3 | `17/12` | 15 | 1 | 3 | `[4/3/3][4/4/3][4/4/3]` | `1:17;2:2` | `013.302.311.110.210.320.330` |
| 5 | 2 | **`6/5`** | 12 | 0 | 3 | `[3/3/3][3/3/3][3/3/3]` | `1:21` | `034.133.402.411.220.330.440` |
| 5 | 2 | `6/5` | 12 | 0 | 3 | `[3/3/3][3/3/3][3/3/3]` | `1:21` | `044.143.402.411.220.330.440` |
| 5 | 4 | `43/35` | 16 | 4 | 5 | `[3/3/3,3/3/3][3/3/3,3/3/3][5/5/5]` | `1:27` | `124.133.422.431.000.110.220.330.440` |
| 5 | 3 | `134/105` | 17 | 1 | 3 | `[4/4/3][4/4/3][4/4/4]` | `1:22;2:1` | `024.123.402.421.210.320.430.440` |

Vertreter: Punkte `xyz`, durch `.` getrennt. Kleinstes `ρ` ohne Zweier und Pin: `1` bei `q = 4`, `6/5` bei `q = 5` (innerhalb `ρ < 13/10`).

**Weitere Befunde, nur aus den Daten:**

- **Pins** sind selten. Bei `q = 4` haben 12 von 110 Klassen einen Pin, die billigste davon `ρ = 4/3`. Bei `q = 5` haben 3 von 28 einen, die billigste `ρ = 5/4`; unter `5/4` gibt es keinen. Der Pin-Anteil am Überschuss ist höchstens `1/9` (`q = 4`) bzw. `1/12` (`q = 5`).
- **Muster** („Zweierfläche plus Pin mit Singleton-Wand in einer Ebenenklasse“) hat je `q` genau eine Klasse. Bei `q = 4` ist es `ρ = 4/3`, `k = 3`, Profil `[2/2/2,2/2/2,2/2/1][4/4/3][4/4/4]`. Bei `q = 5` ist es `ρ = 89/70`, `k = 4`, Profil `[2/2/2,2/2/2,2/2/2,2/2/1][5/5/4][5/5/5]`. Beide erfüllen auch Muster_reg. Pins mit vollständiger Wand gibt es in 3 Klassen (`q = 4`) bzw. 3 Klassen (`q = 5`, alle Pin-Klassen).
- **Schwere Flächen** hat jede Klasse: bei `q = 4` mindestens 1, bei `q = 5` mindestens 2. Ihr Überschussanteil ist mindestens `2/9` bzw. `3/7`. Die meisten Klassen bestehen nur aus Singletons, Zweierflächen und schweren Flächen: Typ `Z+S`, 96 von 110 bzw. 21 von 28.
- **Geraden:** Alle Klassen haben Geradenlängen höchstens 2. Länge 2 kommt in 32 von 110 (`q = 4`) bzw. 5 von 28 Klassen (`q = 5`) vor.
- **Minimierer `ρ = 1`:** Bei `q = 4` sind es die drei A3-Bahnen. Bei `q = 5` ist es genau eine Klasse (`S_2(5)`, Bahn 864 000), also ist `S_2(5)` der einzige Minimierer bis auf Symmetrie. A3 ließ das offen. Das Gegenstück zu `S_2'` (nur schwere Flächen `[3/3/3]^3`) kostet bei `q = 5` schon `6/5`.

**Einordnung (Pflicht nach Auftrag):** `q = 4, 5` liegen weit vom asymptotischen Bereich der Stabilitätsaussagen entfernt: B3 gilt für `q ≥ 2,5·10¹⁹`, die lokale Schranke `ρ ≥ 1 − 10/√q − 250/q` ist hier leer. Ob die Befunde (Pins teuer, Muster selten, schwere Flächen in jeder billigen Klasse) für große `q` bleiben, sagen die Daten nicht. Zwei Datenpunkte erlauben keinen Trend. Der 3-Schnitt sieht außerdem nur eine Spur von H2 (§1, Merkmale).

## 1. Was gerechnet wurde

Definitionen wie in A3: `S ⊆ [q]^3`, alle `3q` Ebenen getroffen (lochfrei), `k = |S| − q ≥ 1`, `n = q + 2`, `ρ(S) = (Z_S + (3q/n) T_S)/(qk)`.

1. **Aufzählung** mit [`enum_kat.c`](../../../scripts/fernziel/katalog/enum_kat.c), einer Erweiterung von `enum_skel.c` (A3, SHA-256 `78a80882…`, unverändert im Repo). Neu sind drei Dinge:
   - **(D)** Ausgabe jeder gefundenen Menge.
   - **(R4)** eine zusätzliche notwendige Bedingung aus Identität (I) (A3 §2, abgenommen B). Für die `x`-Ebenen gilt `L_y + L_z = Σ_v (a_v + b_v)` und `L_x = |U|` mit `U = ∪ P_v`. Daraus folgt `r_S = 3|S| − L ≥ Σ_v (2m_v − a_v − b_v) + (|S| − |U|) =: r_lb`. Beide Summanden sind nichtnegativ und wachsen beim Hinzufügen von Ebenen. In (I) sind alle Terme ab `q r_S` nichtnegativ, also braucht `ρ < a/b` die Ungleichung `b(3(q+1)k − 3q(q−1) + q r_lb) < 2qka`. Je Ebene der Größe `m` gilt `2m − a − b ≥ max(0, 2(m − q))`.
   - **(R5)** Die Singleton-Ebenen kommen zuletzt. Ein Zweig bricht ab, wenn die restlichen Singletons die noch leeren `y`- oder `z`-Ebenen nicht mehr treffen können, oder wenn (R4) schon verletzt ist.

   R1–R3b sind unverändert. Weil R3/R3b Bahnen nur ausdünnen, besucht die Aufzählung mindestens einen Vertreter je Bahn, oft mehrere.
2. **Kanonisierung** mit [`kanon_kat.c`](../../../scripts/fernziel/katalog/kanon_kat.c) unter der vollen Gruppe `G = S_3 × S_q^3`, `|G| = 6(q!)^3` (82 944 bzw. 10 368 000). Für jede Achsenpermutation und jede Wertpermutation der ersten beiden Achsen werden die `q` Ebenenmasken der dritten Achse absteigend sortiert; das ist das Beste über alle Wertpermutationen der dritten Achse. Die kanonische Form ist das Maximum dieser gepackten Werte über `(σ, π_x, π_y)`. Sie ist auf jeder Bahn konstant und liegt in der Bahn. Daneben wird `|Stab(S)|` gezählt, Bahnlänge `|G|/|Stab|`. Gezählt wird erst nach der Kanonisierung.
3. **Merkmale** je Klasse am kanonischen Vertreter (C, `kanon_kat`), unabhängig nachgerechnet in Python ([`feat_ref.py`](../../../scripts/fernziel/katalog/feat_ref.py), `Z`/`T` über `count_ref.py` aus A3).

### Merkmale (Definitionen)

- **Flächentypen** über alle `3q` Ebenen: Singleton `(1,1,1)`; Zweierfläche `(2,2,2)`; Pin: `m = 2`, eine Projektion der Größe 1 (`(2,2,1)`; `(2,1,1)` ist unmöglich); schwer: `m ≥ 3`. Es gilt `Σ(m−1) = 3k`. Anteil eines Typs am Überschuss: `Σ_Typ (m−1)/(3k)`.
- **Profil** einer Ebenenklasse: die Nicht-Singleton-Ebenen als `m/a/b` mit `a ≥ b` (welche freie Achse welche Projektion hat, wird nicht unterschieden), absteigend. **Profil-Familie:** die drei Klassenprofile, sortiert; das ist eine Invariante unter `G`.
- **Geradenlängen:** Histogramm `Länge:Anzahl` über alle belegten Achsgeraden (alle drei Richtungen).
- **Pin mit Wand:** ein Pin der Klasse `c` mit einwertiger Projektion `{α}` auf der freien Achse `v`, bei dem alle Ebenen `v = β`, `β ≠ α`, Singletons sind. Das ist die 3-Schnitt-Spur von H1.2 und H2c (`m(F_jw(p_x[z:=b])) = 1` für alle `b ≠ a`).
- **Muster** (Spur von H2a–c in einem Schnitt): Eine Ebenenklasse `c` enthält eine Zweierfläche **und** einen Pin mit Wand.
- **Muster_reg:** wie Muster; zusätzlich liegt auf der Zweierfläche ein Punkt, dessen Ebene in der anderen freien Richtung `u` (nicht der gepinnten) ein Singleton ist („reguläre Zeile“ `m(F_zw(p_x)) = 1` aus H2c).

Diese Spur ist eine eigene, operative Lesart. In H2 liegen Zielfläche und Pin in verschiedenen 3-Schnitten mit verschiedenen Richtungen `i`, `j`. In einem einzelnen Schnitt fallen `i` und `j` zusammen, und die Transferwand H2b (Richtung `j*`) ist gar nicht sichtbar.

## 2. Gate 0

Alle Teile liefen vor den Hauptläufen ([`out/gate0/gate0.txt`](../../../scripts/fernziel/katalog/out/gate0/gate0.txt)). **Ergebnis: bestanden.**

- **(a) Reproduktion** der A3-Minima je `k` mit `enum_kat`:
  - `q = 4` bei `3/2`: `48/48`, `72/72`, `120/96`, `144/120`, `204/144` (`k = 2…6`), Fundzahlen 75/370/135/70/21 wie bei `enum_skel` in der Abnahme A3;
  - `q = 5` bei `21/20`: `105/105`, `144/140`.

  Dieselben Läufe mit abgeschaltetem R4/R5 geben dieselben Zeilen. Die Ausgabe aller Mengen bei `q = 4`, `3/2` ist mit und ohne R4/R5 byte-gleich (671 Mengen). R4/R5 senken die besuchten Mengen von 7,3·10⁸ auf 1,2·10⁷ (`q = 4`) bzw. von 2,7·10⁷ auf 7,3·10⁶ (`q = 5`, `21/20`).
- **(b) Kanonisierung** (`kanon_kat selftest`, Seed 20261208):
  - **Invarianz:** Je 1.000 zufällige lochfreie Mengen für `q = 3, 4, 5`, je Menge 3 zufällige Gruppenelemente: Die kanonische Form und `|Stab|` blieben in allen Fällen gleich (0 Fehler).
  - **Negativkontrolle 1:** Paare mit verschiedener Invariante (Größe, Profil, Geraden, `T`; 995/999/999 Paare) haben stets verschiedene Formen.
  - **Negativkontrolle 2:** Ohne die `z`-Sortierung (`-DBREAK_SORT`) meldet derselbe Test 2.907 Invarianzfehler.
  - **Bahnlänge** `|G|/|Stab|` gegen direkte Bahnaufzählung: 200 Mengen bei `q = 3`, 3 bei `q = 4`, 0 Fehler.
  - **Unabhängig in Python** ([`feat_ref.py`](../../../scripts/fernziel/katalog/feat_ref.py)): Alle 110 Klassenvertreter `q = 4` haben paarweise disjunkte Bahnen mit den gemeldeten Längen, Summe 5 857 344.
- **(b') Vollständigkeit `q = 4`, ohne jede Reduktion:** [`raw_q4.c`](../../../scripts/fernziel/katalog/raw_q4.c) zählt alle Teilmengen mit `|S| = 4 + k`, `k = 2…6` (bis `C(64, 10) = 1,5·10¹¹`), lochfrei, `ρ < 3/2`, getrennt nach `ρ`. Die Summen der Bahnlängen aus dem Katalog stimmen je `(k, ρ)` genau überein ([`gate0_raw_cmp.py`](../../../scripts/fernziel/katalog/gate0_raw_cmp.py)): 345 600 / 1 911 168 / 2 310 336 / 1 069 056 / 221 184. Damit sind Aufzählung, R1–R5 und Kanonisierung bei `q = 4`, `k ≤ 6` gemeinsam geprüft. `k = 7…11` nicht roh gezählt (`C(64, 11) = 7,4·10¹¹` und mehr). Dort finden `enum_skel` (A3, ohne R4/R5) und `enum_kat` keine Menge, `rho_unabh` (Abnahme A3) bis `k = 10` ebenfalls nicht.
- **(c) Merkmale:** Python rechnet alle Merkmale unabhängig nach, `Z` und `T` über `count_ref.py` aus A3: `q = 4` 110, `q = 5` 28 Klassen, 0 Abweichungen ([`out/feat_ref_*.txt`](../../../scripts/fernziel/katalog/out/)). Von Hand:

**(c) Merkmale, von Hand nachgerechnet:** `S_2(4) = (0,1,1) (0,2,2) (0,3,3) (1,0,2) (2,0,3) (3,0,0)`, `k = 2`.

- `x`-Ebenen: `x = 0` hat `(y,z) = (1,1), (2,2), (3,3)`, also `(3,3,3)` mit `δ = 4·2 − (9−3) = 2`; `x = 1, 2, 3` sind Singletons.
- `y`-Ebenen: `y = 0` hat `(x,z) = (1,2), (2,3), (3,0)`, also `(3,3,3)` mit `δ = 2`; `y = 1, 2, 3` sind Singletons.
- `z`-Ebenen: `z = 2` hat `(x,y) = (0,2), (1,0)` und `z = 3` hat `(0,3), (2,0)`, beide `(2,2,2)` mit `δ = 4 − 2 = 2`; `z = 0, 1` sind Singletons.
- Summe: `Z = 8`. Typen: 8 Singletons, 2 Zweierflächen, 0 Pins, 2 schwere Flächen. Überschuss `Σ(m−1) = 6 = 3k`; Anteile Zweier `2/6 = 1/3`, schwer `4/6 = 2/3`.
- `T = 0`: Ein Außenpunkt `(x,y,z)` braucht eine belegte `z`-Gerade `(x,y)` aus `{(0,1), (0,2), (0,3), (1,0), (2,0), (3,0)}`. Mit der `x`-Geraden `(y,z)` und der `y`-Geraden `(x,z)` bleibt je Fall nur ein Punkt von `S`.
- `ρ = 8/(4·2) = 1`. Jede belegte Gerade hat Länge 1 (18 Geraden). Profil `[2/2/2,2/2/2][3/3/3][3/3/3]`, kein Pin, kein Muster.

Das deckt sich mit der Katalogzeile (`Z=8 T=0 sing=8 zw=2 pin=0 heavy=2 exs=2/0/4 lines=1:18`) und mit der Bahnlänge 20 736 aus A3 (`orbit_q4.txt`).

  Muster-Klasse `q = 4` (`033.132.231.100.210.320.330`), `x`-Klasse: `x = 1` `{(3,2), (0,0)}` und `x = 2` `{(3,1), (1,0)}` sind Zweierflächen; `x = 3` `{(2,0), (3,0)}` ist ein Pin mit `π_z = {0}`. Die `z`-Ebenen `z = 1, 2, 3` sind Singletons (Wand). Die `y`-Ebene `y = 0` durch den Punkt `(1,0,0)` der Zweierfläche `x = 1` ist ein Singleton (reguläre Zeile). Muster und Muster_reg gelten.

## 3. Hauptläufe

| `q` | Schwelle | Befehl | Mengen ausgewertet | Funde (Vertreter) | Klassen | Wand | CPU | Durchsatz |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 4 | `3/2` | `run_katalog.sh main 4 3 2 1` | 1,2·10⁷ | 671 | 110 | 3 s | 3 s | ≈ 4·10⁶ /s |
| 5 | `5/4` | `run_katalog.sh main 5 5 4 4` | 3,2·10⁹ | 599 | 10 | 5,3 min | 14,4 min | ≈ 3,7·10⁶ /s je Kern |
| 5 | `13/10` | `run_katalog.sh main 5 13 10 4 1800` | 1,46·10¹⁰ | 971 | 28 | 25,5 min | 66,3 min | ≈ 3,7·10⁶ /s je Kern |

`13/10` lief unter einer Zeitgrenze von 1.800 s je Teil; alle vier Teile endeten regulär (Schlusszeile `part i/4` vorhanden). Die 10 Klassen von `5/4` sind genau die Klassen mit `ρ < 5/4` unter den 28 von `13/10`. Vollständige Klassenlisten mit allen Merkmalen: [`katalog_q4.csv`](katalog_q4.csv), [`katalog_q5.csv`](katalog_q5.csv) (`q = 5` bis `13/10`). Spalten: `k`, `rho`, `Z`, `T`, Bahnlänge, Funde in der Aufzählung, Zahl je Flächentyp, Anteile am Überschuss, `pins_mit_wand`, `muster`, `muster_reg`, Geradenlängen, Profil, kanonischer Vertreter.

## 4. Zusammenfassung

### `q = 4`, `ρ < 3/2`: Histogramm von `ρ`

| `ρ` | dezimal | Klassen | `k` | markierte Mengen | ohne Zweier/Pin |
|---|---:|---:|---|---:|---:|
| `1` | 1,0000 | 3 | 2, 3 | 41 472 | 1 |
| `7/6` | 1,1667 | 4 | 3 | 152 064 | 0 |
| `6/5` | 1,2000 | 1 | 5 | 4 608 | 0 |
| `5/4` | 1,2500 | 11 | 2, 3, 4 | 470 016 | 0 |
| `13/10` | 1,3000 | 2 | 5 | 13 824 | 0 |
| `4/3` | 1,3333 | 24 | 3 | 1 492 992 | 0 |
| `11/8` | 1,3750 | 25 | 4 | 1 430 784 | 0 |
| `7/5` | 1,4000 | 12 | 5 | 718 848 | 0 |
| `17/12` | 1,4167 | 9 | 3, 6 | 376 704 | 1 |
| `23/16` | 1,4375 | 13 | 4 | 762 048 | 0 |
| `29/20` | 1,4500 | 4 | 5 | 331 776 | 0 |
| `35/24` | 1,4583 | 2 | 6 | 62 208 | 0 |
| Summe | | 110 | | 5 857 344 | 2 |

### `q = 5`, `ρ < 13/10`: Histogramm von `ρ`

| `ρ` | dezimal | Klassen | `k` | markierte Mengen | ohne Zweier/Pin |
|---|---:|---:|---|---:|---:|
| `1` | 1,0000 | 1 | 3 | 864 000 | 0 |
| `36/35` | 1,0286 | 1 | 4 | 216 000 | 0 |
| `121/105` | 1,1524 | 1 | 3 | 5 184 000 | 0 |
| `6/5` | 1,2000 | 3 | 2, 4 | 4 104 000 | 2 |
| `171/140` | 1,2214 | 1 | 4 | 2 592 000 | 0 |
| `43/35` | 1,2286 | 3 | 4 | 16 848 000 | 1 |
| `5/4` | 1,2500 | 2 | 4 | 4 320 000 | 0 |
| `19/15` | 1,2667 | 4 | 3 | 17 280 000 | 0 |
| `89/70` | 1,2714 | 1 | 4 | 1 728 000 | 0 |
| `223/175` | 1,2743 | 1 | 5 | 5 184 000 | 0 |
| `134/105` | 1,2762 | 6 | 3 | 34 992 000 | 1 |
| `9/7` | 1,2857 | 4 | 3, 7 | 8 424 000 | 0 |
| Summe | | 28 | | 101 736 000 | 4 |

### Typ-Familien (Flächentypen außer Singletons: Z = Zweier, P = Pin, S = schwer)

| `q` | Typen | Klassen | `k` | kleinstes `ρ` | größtes `ρ` | mit Pin-Wand | Muster | Muster_reg |
|---:|---|---:|---|---|---|---:|---:|---:|
| 4 | Z+S | 96 | 2–6 | `1` | `35/24` | 0 | 0 | 0 |
| 4 | Z+P+S | 11 | 3, 4, 5 | `4/3` | `29/20` | 3 | 1 | 1 |
| 4 | S | 2 | 2, 3 | `1` | `17/12` | 0 | 0 | 0 |
| 4 | P+S | 1 | 4 | `23/16` | `23/16` | 0 | 0 | 0 |
| 5 | Z+S | 21 | 3, 4, 5, 7 | `1` | `9/7` | 0 | 0 | 0 |
| 5 | S | 4 | 2, 3, 4 | `6/5` | `134/105` | 0 | 0 | 0 |
| 5 | Z+P+S | 3 | 4 | `5/4` | `89/70` | 3 | 1 | 1 |

Anteile am Überschuss `3k = Σ(m−1)`:

| `q` | Zweierflächen | Pins | schwere Flächen |
|---:|---|---|---|
| 4 | `0` bis `7/9` | höchstens `1/9` | `2/9` bis `1` |
| 5 | `0` bis `4/7` | höchstens `1/12` | `3/7` bis `1` |

### `q = 4`: Profil-Familien (`ρ < 3/2`)

Profil: je Ebenenklasse die Nicht-Singleton-Ebenen als `m/a/b` (`a ≥ b`), Klassen sortiert.

| Profil | Klassen | `k` | `ρ` (Werte) |
|---|---:|---|---|
| `[2/2/2,2/2/2,2/2/2][4/4/4][4/4/4]` | 1 | 3 | `1` |
| `[2/2/2,2/2/2][3/3/3][3/3/3]` | 3 | 2 | `1`, `5/4` |
| `[3/3/3][3/3/3][3/3/3]` | 1 | 2 | `1` |
| `[2/2/2,2/2/2,2/2/2][3/3/3,2/2/2][3/3/3,2/2/2]` | 10 | 3 | `7/6`, `4/3` |
| `[3/3/3,2/2/2][3/3/3,2/2/2][3/3/3,2/2/2]` | 6 | 3 | `7/6`, `4/3` |
| `[3/3/3,2/2/2][3/3/3,2/2/2][4/4/4]` | 2 | 3 | `7/6` |
| `[3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2,2/2/2]` | 3 | 5 | `6/5`, `13/10`, `7/5` |
| `[2/2/2,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2]` | 6 | 4 | `5/4`, `11/8` |
| `[2/2/2,2/2/2][2/2/2,2/2/2][3/3/3]` | 4 | 2 | `5/4` |
| `[3/3/2,2/2/2][4/4/3][4/4/4]` | 1 | 3 | `5/4` |
| `[3/3/3,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2]` | 8 | 4 | `5/4`, `11/8` |
| `[3/3/3,2/2/2,2/2/2][4/4/4,2/2/2][4/4/4,2/2/2]` | 2 | 4 | `5/4`, `11/8` |
| `[4/4/4,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2]` | 1 | 5 | `13/10` |
| `[2/2/2,2/2/2,2/2/1][4/4/3][4/4/4]` | 1 | 3 | `4/3` |
| `[2/2/2,2/2/2,2/2/2][2/2/2,2/2/2,2/2/2][3/3/3,2/2/2]` | 3 | 3 | `4/3` |
| `[2/2/2,2/2/2,2/2/2][3/3/3,2/2/1][4/4/3]` | 2 | 3 | `4/3` |
| `[2/2/2,2/2/2,2/2/2][3/3/3,2/2/2][4/4/4]` | 3 | 3 | `4/3` |
| `[3/3/3,2/2/2][4/4/3][4/4/3]` | 1 | 3 | `4/3` |
| `[2/2/2,2/2/2,2/2/2,2/2/2][3/3/3,3/3/3][4/4/4,2/2/2]` | 1 | 4 | `11/8` |
| `[2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/2][4/4/4,2/2/2]` | 1 | 4 | `11/8` |
| `[3/3/3,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2][3/3/3,3/3/3]` | 3 | 4 | `11/8` |
| `[3/3/3,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2][4/4/4,2/2/2]` | 4 | 4 | `11/8` |
| `[3/3/3,2/2/2,2/2/2][3/3/3,3/3/3][4/4/4,2/2/2]` | 2 | 4 | `11/8` |
| `[3/3/3,3/3/3][3/3/3,3/3/3][4/4/4,2/2/2]` | 1 | 4 | `11/8` |
| `[4/4/3,2/2/2][4/4/3,2/2/2][4/4/4,2/2/2]` | 1 | 4 | `11/8` |
| `[3/3/2,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,3/3/2,2/2/2]` | 1 | 5 | `7/5` |
| `[3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,3/3/3,2/2/2]` | 4 | 5 | `7/5` |
| `[3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,3/3/2,2/2/2][3/3/3,3/3/2,2/2/2]` | 1 | 5 | `7/5` |
| `[3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,3/3/3,2/2/2][3/3/3,3/3/3,2/2/2]` | 1 | 5 | `7/5` |
| `[3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,3/3/3,2/2/2][4/4/4,2/2/2,2/2/2]` | 1 | 5 | `7/5` |
| `[3/3/3,3/3/3,2/2/2][3/3/3,3/3/3,2/2/2][3/3/3,3/3/3,2/2/2]` | 1 | 5 | `7/5` |
| `[3/3/3,3/3/3,2/2/2][3/3/3,3/3/3,2/2/2][4/4/4,2/2/2,2/2/2]` | 1 | 5 | `7/5` |
| `[3/3/3,3/3/3,2/2/2][4/4/4,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2]` | 1 | 5 | `7/5` |
| `[3/3/2,2/2/2][3/3/3,2/2/1][4/4/4]` | 1 | 3 | `17/12` |
| `[3/3/2,2/2/2][3/3/3,2/2/2][4/4/3]` | 2 | 3 | `17/12` |
| `[3/3/3,3/3/2,2/2/2,2/2/2][3/3/3,3/3/2,2/2/2,2/2/2][3/3/3,3/3/3,2/2/2,2/2/2]` | 1 | 6 | `17/12` |
| `[3/3/3,3/3/3,2/2/2,2/2/2][3/3/3,3/3/3,2/2/2,2/2/2][3/3/3,3/3/3,2/2/2,2/2/2]` | 3 | 6 | `17/12` |
| `[3/3/3,3/3/3,2/2/2,2/2/2][3/3/3,3/3/3,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2,2/2/2]` | 1 | 6 | `17/12` |
| `[4/3/3][4/4/3][4/4/3]` | 1 | 3 | `17/12` |
| `[2/2/2,2/2/2,2/2/2,2/2/1][3/3/3,2/2/2,2/2/2][3/3/3,3/3/2]` | 1 | 4 | `23/16` |
| `[2/2/2,2/2/2,2/2/2,2/2/2][3/3/3,3/3/2][4/4/3,2/2/2]` | 1 | 4 | `23/16` |
| `[3/3/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/1][3/3/3,3/3/3]` | 1 | 4 | `23/16` |
| `[3/3/2,2/2/2,2/2/2][4/4/3,2/2/2][4/4/4,2/2/2]` | 2 | 4 | `23/16` |
| `[3/3/2,2/2/2,2/2/2][4/4/4,2/2/1][4/4/4,2/2/2]` | 1 | 4 | `23/16` |
| `[3/3/3,2/2/2,2/2/1][3/3/3,2/2/2,2/2/2][3/3/3,3/3/2]` | 1 | 4 | `23/16` |
| `[3/3/3,2/2/2,2/2/1][3/3/3,3/3/2][4/4/4,2/2/2]` | 1 | 4 | `23/16` |
| `[3/3/3,2/2/2,2/2/2][3/3/3,3/3/2][4/4/3,2/2/2]` | 1 | 4 | `23/16` |
| `[3/3/3,3/3/2][3/3/3,3/3/3][4/4/4,2/2/1]` | 1 | 4 | `23/16` |
| `[3/3/3,3/3/2][4/4/3,2/2/2][4/4/4,2/2/2]` | 1 | 4 | `23/16` |
| `[4/3/3,2/2/2][5/4/4][5/4/4]` | 1 | 4 | `23/16` |
| `[4/4/3,2/2/2][4/4/3,2/2/2][5/4/4]` | 1 | 4 | `23/16` |
| `[3/3/2,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2,2/2/1][3/3/3,3/3/3,2/2/2]` | 2 | 5 | `29/20` |
| `[3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,3/3/2,2/2/2][4/4/3,2/2/2,2/2/2]` | 1 | 5 | `29/20` |
| `[3/3/3,3/3/2,2/2/2][4/4/3,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2]` | 1 | 5 | `29/20` |
| `[3/3/3,3/3/2,2/2/2,2/2/2][3/3/3,3/3/2,2/2/2,2/2/2][4/3/3,2/2/2,2/2/2,2/2/2]` | 2 | 6 | `35/24` |

### `q = 5`: Profil-Familien (`ρ < 13/10`)

Profil: je Ebenenklasse die Nicht-Singleton-Ebenen als `m/a/b` (`a ≥ b`), Klassen sortiert.

| Profil | Klassen | `k` | `ρ` (Werte) |
|---|---:|---|---|
| `[2/2/2,2/2/2,2/2/2][4/4/4][4/4/4]` | 3 | 3 | `1`, `9/7` |
| `[2/2/2,2/2/2,2/2/2,2/2/2][5/5/5][5/5/5]` | 1 | 4 | `36/35` |
| `[3/3/3,2/2/2][4/4/4][4/4/4]` | 1 | 3 | `121/105` |
| `[2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/2][4/4/4,2/2/2]` | 1 | 4 | `6/5` |
| `[3/3/3][3/3/3][3/3/3]` | 2 | 2 | `6/5` |
| `[3/3/2,2/2/2,2/2/2][5/5/4][5/5/5]` | 1 | 4 | `171/140` |
| `[3/3/3,2/2/2,2/2/2][4/4/4,2/2/2][5/5/5]` | 2 | 4 | `43/35` |
| `[3/3/3,3/3/3][3/3/3,3/3/3][5/5/5]` | 1 | 4 | `43/35` |
| `[2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/1][5/5/4]` | 2 | 4 | `5/4` |
| `[2/2/2,2/2/2,2/2/2][3/3/3,2/2/2][4/4/4]` | 4 | 3 | `19/15` |
| `[2/2/2,2/2/2,2/2/2,2/2/1][5/5/4][5/5/5]` | 1 | 4 | `89/70` |
| `[3/3/3,2/2/2,2/2/2,2/2/2][5/5/5,2/2/2][5/5/5,2/2/2]` | 1 | 5 | `223/175` |
| `[3/3/3,2/2/2][3/3/3,2/2/2][4/4/4]` | 5 | 3 | `134/105` |
| `[4/4/3][4/4/3][4/4/4]` | 1 | 3 | `134/105` |
| `[4/4/4,2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2,2/2/2,2/2/2]` | 2 | 7 | `9/7` |

### Vergleich `q = 4` mit `q = 5` (beide bei `ρ < 13/10`)

| Typen | Klassen `q = 4` | Klassen `q = 5` |
|---|---:|---:|
| S | 1 | 4 |
| Z+P+S | 0 | 3 |
| Z+S | 18 | 21 |

Profile (ohne Singletons): `q = 4` 12, `q = 5` 15, gemeinsam 3.

| Profil | `q = 4` | `q = 5` |
|---|---:|---:|
| `[2/2/2,2/2/2,2/2/2,2/2/1][5/5/4][5/5/5]` | 0 | 1 |
| `[2/2/2,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2]` | 2 | 0 |
| `[2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/1][5/5/4]` | 0 | 2 |
| `[2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/2][4/4/4,2/2/2]` | 0 | 1 |
| `[2/2/2,2/2/2,2/2/2,2/2/2][5/5/5][5/5/5]` | 0 | 1 |
| `[2/2/2,2/2/2,2/2/2][3/3/3,2/2/2][3/3/3,2/2/2]` | 1 | 0 |
| `[2/2/2,2/2/2,2/2/2][3/3/3,2/2/2][4/4/4]` | 0 | 4 |
| `[2/2/2,2/2/2,2/2/2][4/4/4][4/4/4]` | 1 | 3 |
| `[2/2/2,2/2/2][2/2/2,2/2/2][3/3/3]` | 4 | 0 |
| `[2/2/2,2/2/2][3/3/3][3/3/3]` | 3 | 0 |
| `[3/3/2,2/2/2,2/2/2][5/5/4][5/5/5]` | 0 | 1 |
| `[3/3/2,2/2/2][4/4/3][4/4/4]` | 1 | 0 |
| `[3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2,2/2/2]` | 1 | 0 |
| `[3/3/3,2/2/2,2/2/2,2/2/2][5/5/5,2/2/2][5/5/5,2/2/2]` | 0 | 1 |
| `[3/3/3,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2][3/3/3,2/2/2,2/2/2]` | 1 | 0 |
| `[3/3/3,2/2/2,2/2/2][4/4/4,2/2/2][4/4/4,2/2/2]` | 1 | 0 |
| `[3/3/3,2/2/2,2/2/2][4/4/4,2/2/2][5/5/5]` | 0 | 2 |
| `[3/3/3,2/2/2][3/3/3,2/2/2][3/3/3,2/2/2]` | 1 | 0 |
| `[3/3/3,2/2/2][3/3/3,2/2/2][4/4/4]` | 2 | 5 |
| `[3/3/3,2/2/2][4/4/4][4/4/4]` | 0 | 1 |
| `[3/3/3,3/3/3][3/3/3,3/3/3][5/5/5]` | 0 | 1 |
| `[3/3/3][3/3/3][3/3/3]` | 1 | 2 |
| `[4/4/3][4/4/3][4/4/4]` | 0 | 1 |
| `[4/4/4,2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2,2/2/2,2/2/2][4/4/4,2/2/2,2/2/2,2/2/2,2/2/2]` | 0 | 2 |

Lesart des Vergleichs bei gleicher Schwelle `13/10`:

- **Bleibt:** Typ `Z+S` ist in beiden `q` die Masse (18 bzw. 21 Klassen). Die Familien `[2/2/2,2/2/2,2/2/2][4/4/4][4/4/4]`, `[3/3/3,2/2/2][3/3/3,2/2/2][4/4/4]` und `[3/3/3][3/3/3][3/3/3]` kommen in beiden vor.
- **Verschwindet** bei `q = 5`: die `S_2(4)`-Familie `[2/2/2,2/2/2][3/3/3][3/3/3]` und die Familie `[2/2/2,2/2/2][2/2/2,2/2/2][3/3/3]`. Der Grund: Die Diagonalflächen wachsen mit `q`. `S_2(5)` hat `[2/2/2,2/2/2,2/2/2][4/4/4][4/4/4]`.
- **Neu** bei `q = 5`: Pin-Klassen schon unter `13/10` (`5/4`, `89/70`). Bei `q = 4` liegt die billigste Pin-Klasse bei `4/3`.

Ob das eine Tendenz ist, lässt sich aus zwei Werten von `q` nicht sagen.

## 5. Reproduktion

```bash
cd scripts/fernziel/katalog && ./run_katalog.sh build && ./run_katalog.sh gate0 && ./run_katalog.sh gate0raw
./run_katalog.sh main 4 3 2 1 && python3 gate0_raw_cmp.py out/klassen_q4_3_2.txt out/gate0/raw_q4_*.txt
./run_katalog.sh main 5 5 4 4 && ./run_katalog.sh main 5 13 10 4 1800
python3 feat_ref.py 4 out/klassen_q4_3_2.txt bahn; python3 feat_ref.py 5 out/klassen_q5_13_10.txt
python3 summarize.py csv 4 out/klassen_q4_3_2.txt > ../../../docs/fernziel/katalog/katalog_q4.csv
python3 summarize.py csv 5 out/klassen_q5_13_10.txt > ../../../docs/fernziel/katalog/katalog_q5.csv
python3 summarize.py md out/klassen_q4_3_2.txt out/klassen_q5_13_10.txt 13/10
```

SHA-256 aller Ausgaben: [`out/SHA256SUMS`](../../../scripts/fernziel/katalog/out/SHA256SUMS). Hauptergebnisse:
- `katalog_q4.csv` `cef79c37…`, `katalog_q5.csv` `f190c9d9…`;
- `klassen_q4_3_2.txt` `0c739017…`, `klassen_q5_13_10.txt` `bb2c857c…`;
- `enum_kat.c` `4277ffca…`, `kanon_kat.c` `57f5179d…`.

## 6. Abweichungen und offene Punkte

- **`q = 5` nur bis `13/10`**, nicht bis `3/2`. Der Aufwand stieg von `5/4` auf `13/10` um den Faktor 4,6 (CPU 14 → 66 min). Für `4/3` (R1: `k ≤ 13`) schätze ich mindestens 5 h CPU, für `3/2` (R1: `k ≤ 19`) weit mehr. Das liegt über dem Rechenbudget von 2 h, von dem rund 2 h CPU verbraucht sind.
- **Erweiterung über den Auftrag hinaus:** neue Kuerzungen R4 (aus Identität (I), A3 §2, abgenommen B) und R5 (lochfrei, Singleton-Abdeckung). Beide sind notwendige Bedingungen, keine Symmetrien. Geprüft wurden sie auf drei Wegen: byte-gleiche Ausgabe bei `q = 4`, gleiche Minima und Fundzahlen bei `q = 5`, `21/20`, und die Rohzählung `q = 4`, `k ≤ 6`. Ohne R4/R5 wäre `q = 5` bei `5/4` rund 3,4·10¹⁰ Mengen groß gewesen.
- **Vollständigkeit `q = 5`** beruht auf R1–R3b (R3b in der Abnahme A3 nur empirisch gestützt, C+) und R4/R5. Eine unabhängige Zweitaufzählung bei `q = 5` lief nicht. `rho_unabh` hat keinen Ausgabemodus, und eine Fassung ohne R4/R5 hätte bei `5/4` rund 30 min Wand gekostet.
- **Spur von H2** ist eine eigene operative Lesart (§1). Die Transferwand H2b liegt außerhalb jedes einzelnen 3-Schnitts und wird nicht erfasst. Das Profil unterscheidet `(m,a,b)` nicht von `(m,b,a)`.
- **`enum_kat` nach Gate 0 geändert:** Nur die Fortschrittszeile erscheint jetzt auch im Ausgabemodus. Die Ausgabe `q = 4` ist danach byte-gleich mit dem Gate-0-Dump (geprüft mit `cmp`).
- **`verifiers/`:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. `test_verifiers.py` nicht gelaufen. Es wird kein Array erzeugt.

## HANDOVER

```
HANDOVER
run: KATALOG-BILLIG (08.12.2026)
branch: ccr-16ce0666-4zrzem (Basis main @ 6b45060)
commit: siehe PR (letzter Commit des Branches)
target: Katalog lochfreier S in [q]^3 mit kleinem rho bis auf S_3 x S_q^3; q = 4 bis 3/2, q = 5 bis 13/10
live_record: A3: rho_4 = rho_5 = 1 (B); Minima je k (q = 4, 3/2) 1, 1, 5/4, 6/5, 17/12
result: q = 4: 110 Klassen (5 857 344 Mengen); q = 5: 10 (< 5/4), 28 Klassen (< 13/10, 101 736 000 Mengen)
core: billige Klassen ohne Zweier/Pin existieren: q = 4 rho = 1 (S_2'), 17/12; q = 5 rho = 6/5 (2x), 43/35, 134/105
facts: Pins ab rho 4/3 (q = 4) bzw. 5/4 (q = 5); Muster je 1 Klasse; jede Klasse hat schwere Flaechen; S_2(5) einziger Minimierer q = 5
gate_status: GATE0 PASSED (A3-Minima reproduziert; Kanonisierung 1000 Mengen je q = 3/4/5, 2 Negativkontrollen; Merkmale Python 0 Abweichungen; Rohzaehlung q = 4, k = 2..6 je (k, rho) gleich)
verified: verifiers/ sha256sum -c 3/3, git diff main -- verifiers/ leer; test_verifiers.py nicht gelaufen; kein Array erzeugt
run_log (letzte 3): LUECKEN | ABNAHME-LUECKEN | KATALOG-BILLIG
files: 38 neu (Bericht, 2 CSV, 8 Skripte inkl. .gitignore, 27 Ausgaben unter scripts/fernziel/katalog/out/) / 4 geaendert (STATUS.md, docs/RUN_LOG.md, docs/ANSAETZE.md, docs/THEOREMS.md) / geschuetzte Pfade: leer
deviations: q = 5 nur bis 13/10 statt 3/2 (Budget: 4/3 geschaetzt >= 5 h CPU); neue Kuerzungen R4 (Identitaet I) und R5 (lochfrei) in enum_kat, geprueft gegen Rohzaehlung und Laeufe ohne R4/R5; Fortschrittszeile nach Gate 0 ergaenzt (Ausgabe byte-gleich); Budget: Wand ~50 min Rechnung (Erstlaeufe, keine Repro), CPU ~2 h, Sitzung ~75 min
unverified: Vollstaendigkeit q = 5 und q = 4 fuer k = 7..11 beruht auf R1-R3b (R3b C+) und R4/R5 (Argument, §1); H2-Spur ist operative Lesart (H2b nicht im 3-Schnitt sichtbar)
repro: cd scripts/fernziel/katalog && ./run_katalog.sh build && ./run_katalog.sh main 5 13 10 4 1800 (klassen_q5_13_10.txt bb2c857c..., katalog_q5.csv f190c9d9...)
decision_question: (a) Beweisauftrag "Stabilitaet bis rho ~ 3/2" muss Klassen ohne Zweier/Pin (nur schwere Flaechen) abdecken, keine Array-Vorhersage; (b) q = 5 bis 3/2 oder q = 6 nur mit neuer Aufzaehlung (Schaetzung >= 5 h CPU fuer q = 5, 4/3); (c) Abnahme durch unabhaengige Zweitaufzaehlung q = 5
```
