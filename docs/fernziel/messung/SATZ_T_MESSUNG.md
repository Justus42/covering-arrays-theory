# SATZ-T-MESSUNG: Satz T und M3-Konto an den besten Arrays der Diagonale (`docs/fernziel/messung/SATZ_T_MESSUNG.md`)

- **Datum / Phase:** 08.12.2026, R3/R4 (`t = q`, `k = q + 2`). Auftrag: [`AUFTRAG_SATZ_T_MESSUNG.md`](../auftraege/AUFTRAG_SATZ_T_MESSUNG.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `ccr-bd88978a-pymo4c`, Basis `main @ 97e1266`.
- **Lauf-ID:** `SATZ-T-MESSUNG`. **Zielzellen:** `CA(340; 4, 6, 4)`, `CA(4250; 5, 7, 5)`, Kontrollfall `CA(33; 3, 5, 3)`.
- **Modus:** Messung an vorhandenen Arrays. Keine Suche, keine neuen Beweise. Werkzeug: [`satz_t_messung.py`](../../../scripts/fernziel/messung/satz_t_messung.py) (eigener Code, nur `std`), Lauf über [`run_messung.sh`](../../../scripts/fernziel/messung/run_messung.sh). Keine Parameter außer `q`. Seed `20261208` nur für die Zufallsmengen in Gate 0.
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne (genutzt 1), 15 GiB; Python 3.13.18.
- **Zeit:** Sitzung rund 70 min. Rechenzeit rund 20 s je Gesamtlauf (Gate 0 1,4 s, `q = 5` 16,5 s, Rest unter 1 s). Zwei Gesamtläufe und eine Wiederholung der beiden Hauptmessungen; die CSV-Dateien sind dabei byte-gleich. Durchsatz: rund 1.300 3-Schnitte/s bei `q = 5`, einschließlich Kreuzprüfung; `moves/sec` entfällt.
- **Belegart:** Rechnung exakt. Alle Größen sind vollständig über alle Punkte, 2-Flächen und 3-Schnitte gezählt, ohne Stichprobe. Die Abbruchregel greift nicht.

## Arrays

Quelle: `chrispbsmolen/ca-tools`, `main @ 0030f9bd97c2692e8de8254beb92e18f6b20a644` (Commit-Zeit 08.12.2026 21:00 UTC). Die Arrays wurden als Sparse-Clone von `table/` nur gelesen. Code aus ca-tools lief nicht.

| Zelle | Datei | SHA-256 (= `MANIFEST.csv`) | Herkunft laut Tabelle | Bemerkung |
|---|---|---|---|---|
| `(4, 6, 4)` | `CA_340_4_6_4.txt` | `dd10b6b7…de20b` | CKRS (Colbourn, Keri, Rivas Soriano, Schlage-Puchta 2010) | 328 ist eine abgeleitete Zeile ohne Datei (`get = none`), also wurde die kleinste Datei genommen: 340 |
| `(5, 7, 5)` | `CA_4250_5_7_5.txt` | `0fb696c8…505ec` | Coset-Lift (eigene Bauart, `jeserigk-ckrs-coset-2026-11`) | `N = 4250` ist die Frame-Zeile selbst |
| `(3, 5, 3)` | `CA_33_3_6_3.txt` ohne eine Spalte | `cd9d6a68…5f297` | Chateauneuf–Kreher NRB | **Abweichung:** Für `k = 5` gibt es keine Zeile und keine Datei. Kontrolle über `CA(33; 3, 6, 3)` mit gestrichener Spalte; alle 6 Varianten gerechnet, alle Messgrößen gleich |

Jedes Array wurde vor der Messung mit eigenem Code als `CA(N; q, q+2, q)` geprüft: 0 fehlende Tupel über alle `C(n, q)` Spaltenmengen. Zusätzlich liefen beide Verifier, aus dem Repo nur gelesen und nach `/tmp` kompiliert: `ca_verify` Exit 0, `verify_independent.py` Exit 0, Negativkontrolle mit gestrichener letzter Zeile Exit 1. Alle Arrays haben keine doppelten Zeilen: `|S| = N`.

## Gate 0

Ausgabe: [`out/gate0.txt`](../../../scripts/fernziel/messung/out/gate0.txt). **Ergebnis: GATE0 PASSED.**

- **K2** (`Σ x_i ≡ 0 mod q` in `[q]^n`, `q = 3, 4`). Gemessen: `W = ∅`, `A` ist der ganze Würfel, alle `n q^{n−1}` Geraden sind belegt. Die Bilanz aus Fable §6 ergibt genau `(q−1)B + qn(q−1)B − (q+1)(q²−1)B = 0`, also Gleichheit.
  - Die Gleichheit gilt in der exakten Bilanz der Schritte 1–4 (siehe unten). In der Endform von Satz T ist K2 nicht scharf. Bei `q = 3` stehen `54` links gegen `2430` rechts (`𝒩^d = ∅`), bei `q = 4` `768` gegen `61440`.
  - Fable §6 rechnet ebenfalls die Schritt-3-Bilanz. L0.1 und L0.4 gelten.
- **Zufällige lochfreie Mengen** wie im Plausibilitätstest (`q = 3`: 30 Mengen, `q = 4`: 6 Mengen). Keine Verletzung von Satz T, geprüft bei allen Zerlegungen mit Schwellenregel. Keine Abweichung in der Bilanz, in L0.1 oder in L0.4. Das kleinste Verhältnis rechts/links ist 15,4 bzw. 23,8.
- **Array-Prüfung mit Negativkontrolle.** Bei allen drei Arrays ist jede Zeile wesentlich, deckt also ein Tupel als einzige ab: 33/33, 340/340, 4250/4250.
  - Wird die letzte Zeile gestrichen, findet die eigene Prüfung 10, 10 bzw. 7 fehlende Tupel.
  - Wird die erste Zeile gestrichen, sind es 6, 10 bzw. 15.
- **Negativkontrolle Lochfreiheit:** Eine Menge mit leerer 2-Fläche (K2 ohne eine Fläche) wird abgewiesen.
- **Kreuzprüfung der 3-Schnitt-Merkmale** gegen fremden Code im Repo: `count_ref.py` (A3) für `Z` und `T`, `feat_ref.py` (Katalog) für `ρ`, Geraden, Profil, Typen, Pins mit Wand und Muster. Geprüft wurden alle Schnitte mit `k ≥ 1` (60 / 1 214 / 15 875) mit 0 Abweichungen.
- **Katalogabgleich:** Jeder Schnitt mit `ρ` unter der Katalogschwelle liegt mit `(k, ρ, Z, T, Profil, Geraden, Typzahlen, Muster)` im Katalog. Bei `q = 4` (`< 3/2`) sind es 51 von 51, bei `q = 5` (`< 13/10`) 250 von 250.

**Exakte Bilanz (Schritte 1–4, aus `Σ_p (t(p) − 1) = qL − q^n`).** Mit `L` = Zahl belegter Geraden und `n_0 = #{p : t(p) = 0}` gilt

`Σ_{p∈W} (t(p)−1) + (q+1)(|A| − B) = (q−1)B + q(L − nB) + n_0`.

Satz T entsteht daraus, indem `q(L − nB) + n_0 ≥ 0` weggelassen und Schritt 5 angewandt wird. Die Bilanz gilt in allen gemessenen Mengen mit Gleichheit.

## 1. Grundgrößen

`n = q + 2`, `B = q^q`, `d = |S| − B`. Die Typverteilung `t(p)` läuft über alle `q^n` Punkte.

| | `CA(33; 3, 5, 3)` | `CA(340; 4, 6, 4)` | `CA(4250; 5, 7, 5)` |
|---|---:|---:|---:|
| `N = |S|` (Vielfachheiten) | 33 (keine) | 340 (keine) | 4250 (keine) |
| `B = q^q` | 27 | 256 | 3125 |
| `d` | 6 | 84 | 1125 |
| `d / q^{q−2}` | 2 | 5,25 | 9 |
| `|A|` | 33 | 340 | 4250 |
| `|A| − B` | 6 | 84 | 1125 |
| `L` (belegte Geraden) / `nB` | 165 / 135 | 2025 / 1536 | 29750 / 21875 |
| belegte Geraden je Richtung | 33 je Richtung | 338, 338, 338, 337, 336, 338 | 4250 je Richtung |
| `t(p)`: Verteilung | `1`: 90, `2`: 120, `5`: 33 | `0`: 6, `1`: 1634, `2`: 1941, `3`: 156, `4`: 19, `6`: 340 | `1`: 40625, `2`: 23500, `3`: 7750, `4`: 1875, `5`: 125, `7`: 4250 |
| `Σ_W (t − 1)` | 120 | 2310 | 45125 |

In allen drei Arrays ist `A = S`: Außer den Punkten von `S` hat kein Punkt alle `n` Geraden belegt. Also gilt `|A| − B = d`. Bei `q = 3` und `q = 5` liegt auf jeder belegten Geraden genau ein Punkt.

## 2. Satz T

Links steht `(q−1) q^q`. Rechts steht `(q+1)|U| + Σ_{𝒩^l} a_F b_F`, mit `U` der Vereinigung der Gitter in `𝒩^d`. Einfache Regeln: `𝒩^d = {F : m_F ≥ s}` bzw. `{F : a_F b_F ≥ s}` für alle vorkommenden Schwellen `s`. Alle Zeilen stehen in den CSV-Dateien.

| | `q = 3` | `q = 4` | `q = 5` |
|---|---:|---:|---:|
| links `(q−1)q^q` | 54 | 768 | 12 500 |
| rechts, `𝒩^d = ∅` (`Σ_𝒩 a_F b_F`) | 240 | 4 942 | 100 750 |
| **Verhältnis rechts/links, `𝒩^d = ∅`** | **4,44** | **6,43** | **8,06** |
| `𝒩^d` = schwere Flächen: `|U|`, rechts, Verhältnis | – (keine) | 510, 6 738, 8,77 | 19 375, 165 750, 13,26 |
| `𝒩^d` = alle Nichtsingletons: `|U|`, rechts, Verhältnis | 150, 600, 11,1 | 2 456, 12 280, 15,99 | 37 500, 225 000, 18,0 |
| beste einfache Regel | `𝒩^d = ∅` | `𝒩^d = ∅` | `𝒩^d = ∅` |

Keine Schwellenregel mit nichtleerem `𝒩^d` senkt die rechte Seite. Die Spanne bei `𝒩^d = ∅` (rechts − links) zerlegt sich exakt so:

| Anteil | `q = 3` | `q = 4` | `q = 5` |
|---|---:|---:|---:|
| Geradenüberschuss `q(L − nB)` (Schritt 1) | 90 | 1 956 | 39 375 |
| `n_0` (Punkte ohne belegte Gerade, Schritt 3) | 0 | 6 | 0 |
| Schritt 5: `Σ_𝒩 a_F b_F − Σ_W(t−1) − (q+1)(|A|−B)` | 96 | 2 212 | 48 875 |
| Summe = rechts − links | 186 | 4 174 | 88 250 |

## 3. Flächentypen

Gezählt wurden alle `J·q^q` 2-Flächen (270 / 3 840 / 65 625), Typen wie im Katalog.

| | `q = 3` | `q = 4` | `q = 5` |
|---|---:|---:|---:|
| Singleton | 210 | 2 681 | 47 750 |
| Zweier (`2/2/2`) | 60 | 1 035 | 12 375 |
| Pin (`2/2/1`) | 0 | 24 | 0 |
| schwer (`m ≥ 3`) | 0 | 100 | 5 500 |
| `m_F`: Verteilung | `1`: 210, `2`: 60 | `1`: 2681, `2`: 1059, `3`: 99, `4`: 1 | `1`: 47750, `2`: 12375, `3`: 5250, `4`: 250 |
| `a_F b_F` (Nichtsingletons): Verteilung | `4`: 60 | `2`: 24, `4`: 1035, `6`: 51, `9`: 48, `16`: 1 | `4`: 12375, `9`: 5250, `16`: 250 |

Kontrolle: `Σ_F (m_F − 1) = J·d` (60 / 1 260 / 23 625).

## 4. 3-Schnitte

Gezählt wurden alle `C(n,3)·q^{n−3}` Schnitte (90 / 1 280 / 21 875). Jeder ist lochfrei, und `Σ k = C(n,3)·d` (60 / 1 680 / 39 375). Kosten eines Schnitts: `Z + (3q/n) T`. `ρ` ist nur für `k ≥ 1` definiert. Anteile beziehen sich auf `Σ k` (Überschuss) bzw. auf `Σ` Kosten.

| | `q = 3` | `q = 4` | `q = 5` |
|---|---|---|---|
| `k`: Verteilung | `0`: 30, `1`: 60 | `0`: 66, `1`: 842, `2`: 302, `3`: 46, `4`: 24 | `0`: 6000, `1`: 3625, `2`: 7750, `3`: 3000, `5`: 750, `10`: 750 |
| `T` in Schnitten mit `k = 0` | 0 | 0 | 0 |
| kleinstes `ρ` / `ρ_q` (A3) | `1` / `14/15` | `1` / `1` | `121/105` / `1` |
| **M3-Konto:** `ρ̄ = Σ Kosten / (q Σ k)` | `1` | `2633/1680 ≈ 1,567` | `1231/735 ≈ 1,675` |
| **M3 global:** `d` gegen M6-Schranke mit `ρ_q` | 6 gegen 5 | 84 gegen 29 | 1 125 gegen 247 |
| Überschuss `Σ(m−1)` in Schnittebenen: Zweier / Pin / schwer | 1 / 0 / 0 | 0,821 / 0,019 / 0,160 | 0,524 / 0 / 0,476 |

**Verteilung von `ρ`** (Schnitte / `Σ k` / Anteil `k` / Anteil Kosten). Volle Listen stehen in den CSV-Dateien (`schnitte_rho`).

- `q = 4`: `1`: 2 / 4 / 0,2 % / 0,2 %; `5/4`: 45 / 90 / 5,4 % / 4,3 %; **`3/2`: 966 / 1 139 / 67,8 % / 64,9 %**; `7/4`: 78 / 167 / 9,9 % / 11,1 %; `15/8`: 45 / 92 / 5,5 % / 6,6 %; die übrigen 11 Werte von `7/6` bis `19/8` tragen zusammen 11,2 % von `k`.
- `q = 5`: `121/105`: 125 / 375 / 1,0 %; `6/5`: 125 / 250 / 0,6 %; `8/5`: 2 750 / 5 500 / 14,0 %; **`57/35`: 750 / 7 500 / 19,0 %**; **`9/5`: 4 750 / 8 375 / 21,3 %**; `127/70`: 1 750 / 3 500 / 8,9 %; die übrigen 18 Werte von `7/5` bis `78/35` tragen zusammen 35,2 %. Unter `13/10` liegen nur 250 Schnitte mit 1,6 % von `k`.
- `q = 3`: alle 60 Schnitte mit `k ≥ 1` haben `ρ = 1` und Profil `[2/2/2][2/2/2][2/2/2]`.

**Typ-Familien** (Flächentypen außer Singletons; Schnitte / Anteil `k` / Anteil Kosten):

| Familie | `q = 4` | `q = 5` |
|---|---|---|
| Z | 954 / 65,8 % / 63,9 % | 5 375 / 23,8 % / 26,0 % |
| Z+S | 170 / 22,7 % / 22,4 % | 9 625 / 56,5 % / 55,0 % |
| Z+P+S | 77 / 9,9 % / 12,0 % | – |
| **S (ohne Zweier/Pin)** | **7 / 0,8 % / 0,8 %** | **875 / 19,7 % / 19,0 %** |
| Z+P | 6 / 0,7 % / 0,9 % | – |
| nur Singletons (`k = 0`) | 66 / 0 / 0 | 6 000 / 0 / 0 |

**Katalogtyp „ohne Zweier/Pin, isolierte schwere Fläche“** (Familie S), aufgeteilt nach Klassen:

| `q` | `k` | `ρ` | Profil | Schnitte | Anteil `k` | im Katalog (`ρ` unter Schwelle) |
|---:|---:|---|---|---:|---:|---|
| 4 | 2 | `1` | `[3/3/3][3/3/3][3/3/3]` (`S_2'`) | 2 | 0,24 % | ja |
| 4 | 2 | `3/2` | `[3/3/2][3/3/2][3/3/3]` | 1 | 0,12 % | nein (`= 3/2`) |
| 4 | 2 | `7/4` | `[3/3/2][3/3/2][3/3/3]` | 4 | 0,48 % | nein |
| 5 | 2 | `6/5` | `[3/3/3][3/3/3][3/3/3]` | 125 | 0,63 % | ja |
| 5 | 10 | `57/35` | je Klasse fünf Ebenen `3/3/3` (alle 15 Ebenen schwer) | 750 | 19,05 % | nein |

Bei `q = 5` stammen 19,05 der 19,7 Prozentpunkte der Familie S aus Schnitten, in denen alle 15 Ebenen schwer sind. Mit einer einzelnen schweren Fläche je Klasse (Katalogform) sind es 0,6 % (`q = 5`) bzw. 0,8 % (`q = 4`, alle drei Klassen).

**H2-Muster** (Zweierfläche und Pin mit Singleton-Wand in einer Ebenenklasse, Definition wie im Katalog):

| | `q = 3` | `q = 4` | `q = 5` |
|---|---|---|---|
| Muster: Schnitte / Anteil `k` / Anteil Kosten | 0 | 62 / 7,4 % / 8,7 % | 0 |
| Muster_reg | 0 | 40 / 4,8 % / 5,5 % | 0 |

**Häufigste Profil-Familien** (Anteil `k`; insgesamt 29 Profile bei `q = 4`, 14 bei `q = 5`):

- `q = 4`:
  - `[2/2/2][2/2/2][2/2/2]` 50,1 %
  - `[2/2/2,2/2/2]³` 10,6 %
  - `[2/2/2,2/2/2][2/2/2,2/2/2][3/3/3]` 10,5 %
  - `[2/2/2,2/2/1][2/2/2,2/2/2][3/3/2]` 5,8 %
  - `[2/2/2 ×4]³` 3,8 %
- `q = 5`:
  - `[2/2/2,2/2/2][2/2/2,2/2/2][3/3/3]` 23,5 %
  - `[3/3/3 ×5]³` 19,0 %
  - `[2/2/2,2/2/2][3/3/3][3/3/3]` 10,2 %
  - `[2/2/2 ×5]³` 9,5 %
  - `[2/2/2][2/2/2][2/2/2]` 9,2 %
  - `[2/2/2,2/2/2,2/2/2][3/3/3,2/2/2][3/3/3,2/2/2]` 8,6 %

## 5. Bauform der schweren Flächen

Eine schwere Fläche `F` hat freie Achsen `i, j`. Durch sie gehen `q` 3-Schnitte, einer für jede dritte Achse `l`. `F` heißt **im Schnitt `l` vereinzelt (L1)**, wenn durch jeden Zeugenpunkt `p ∈ S ∩ F` beide anderen Ebenen des Schnitts Singletons sind, also die Flächen mit freien Achsen `{i, l}` und `{j, l}`.

| | `q = 4` | `q = 5` |
|---|---|---|
| schwere Flächen | 100 (in allen 15 Orientierungen, je 3–13) | 5 500 (in 19 von 21 Orientierungen, je 125–375) |
| Paare (Fläche, Schnitt) vereinzelt | **0 von 400** | **0 von 27 500** |
| Flächen in allen `q` Schnitten vereinzelt | 0 | 0 |
| Ebenen durch Zeugenpunkte: Singleton / Zweier / Pin / schwer | 947 / 806 / 163 / 492 (Singleton-Anteil 39,3 %) | 55 250 / 30 250 / 0 / 82 000 (33,0 %) |
| Nichtsingleton-Ebenen je Paar (von `2m`): Verteilung | `1`: 1, `2`: 47, `3`: 127, `4`: 148, `5`: 71, `6`: 5, `8`: 1 | `1`: 875, `2`: 5875, `3`: 6375, `4`: 2625, `5`: 500, `6`: 11250 |
| Gitterpunkte außerhalb `S`, nach `t(p)` | `2`: 239, `3`: 145, `4`: 69 | `2`: 6875, `3`: 19000, `4`: 7750, `5`: 875 |
| `|U_schwer|` (Vereinigung der schweren Gitter) / `B` | 510 / 256 = 1,99 | 19 375 / 3 125 = 6,2 |
| parallele schwere Nachbarn (gleiche Orientierung, ein Festwert anders) | keine (100 von 100 ohne Nachbarn) | 3 750 Flächen mit 12 Nachbarn, das heißt in genau 3 Festkoordinaten alle 4 anderen Werte; 1 750 ohne Nachbarn |
| Orientierungen, deren schwere Flächen alle einen Festwert teilen | 0 von 15 | 5 von 19 |

`q = 3` hat keine schweren Flächen.

## Einordnung (nur Messung)

**Spielraum von Satz T.**
- An den echten Arrays übersteigt die rechte Seite die linke um den Faktor 4,4 (`q = 3`), 6,4 (`q = 4`) und 8,1 (`q = 5`). Das gilt bei `𝒩^d = ∅`; keine einfache Schwellenregel ist besser.
- Von dieser Spanne entfallen 48 %, 47 % bzw. 45 % auf den Geradenüberschuss `q(L − nB)` aus Schritt 1, der Rest auf Schritt 5.
- Das M3-Konto liegt im Mittel bei `ρ̄ = 1`, `1,567` bzw. `1,675`. Die Schranke ist `ρ_q = 14/15`, `1` bzw. `1`.
- Global ist `d` gleich 6, 84 bzw. 1 125, die M6-Schranke 5, 29 bzw. 247.

**Bauform der schweren Flächen.**
- Keine schwere Fläche ist in irgendeinem ihrer Schnitte im Sinn von L1 vereinzelt.
- Durch die Zeugenpunkte gehen überwiegend Nichtsingleton-Ebenen (61 % bzw. 67 %).
- Bei `q = 5` liegen 68 % der schweren Flächen in Blöcken, die in drei Festkoordinaten alle Werte durchlaufen, und `|U_schwer| = 6,2·B`.
- Bei `q = 4` haben die 100 schweren Flächen keine parallelen schweren Nachbarn, und `|U_schwer| ≈ 2·B`.

**Katalogtyp und Muster.**
- Schnitte vom Katalogtyp „ohne Zweier/Pin“ mit einer schweren Fläche je Klasse tragen 0,8 % (`q = 4`) bzw. 0,6 % (`q = 5`) des Überschusses.
- Das H2-Muster trägt 7,4 % (`q = 4`) bzw. 0 (`q = 5`).
- Den Hauptteil tragen Schnitte der Familien Z und Z+S.
- Die drei Arrays stammen aus verschiedenen Bauarten (NRB, CKRS, Coset-Lift). Was davon an der Bauart und was an `q` liegt, sagt die Messung nicht.

## Reproduktion

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/chrispbsmolen/ca-tools && git -C ca-tools sparse-checkout set table
git -C ca-tools fetch --depth 1 origin 0030f9bd97c2692e8de8254beb92e18f6b20a644 && git -C ca-tools checkout 0030f9bd97c2692e8de8254beb92e18f6b20a644
CA_TOOLS=$PWD/ca-tools scripts/fernziel/messung/run_messung.sh
```

Prüfsummen: [`out/SHA256SUMS`](../../../scripts/fernziel/messung/out/SHA256SUMS). Die JSON-Dateien enthalten eine Laufzeitzeile und sind deshalb nicht byte-stabil; die CSV-Dateien sind es. CSV-Dateien in diesem Ordner:
- [`satz_t_340_4_6_4.csv`](satz_t_340_4_6_4.csv) `20fe6fb8…`;
- [`satz_t_4250_5_7_5.csv`](satz_t_4250_5_7_5.csv) `08f300dc…`;
- [`satz_t_33_3_5_3.csv`](satz_t_33_3_5_3.csv) `d36fbbda…` (Variante ohne Spalte 0).

Skript: `satz_t_messung.py` `acce9e4a…`.

## Abweichungen

- `(4, 6, 4)`: 340 statt 328, weil 328 keine Datei hat (Auftrag: kleinste vorhandene).
- `(3, 5, 3)`: Es gibt keine Datei für `k = 5`. Gemessen wurde `CA_33_3_6_3.txt` mit gestrichener Spalte, alle 6 Varianten. Der Auftrag sagt „Gibt es eine Datei nicht, den Fall auslassen“; der Kontrollfall wurde trotzdem gerechnet und ist hier als Abweichung genannt.
- K2 erfüllt Satz T nur in der Bilanz der Schritte 1–4 mit Gleichheit (wie Fable §6), nicht in der Endform (Gate 0).
- Zusätzlich zum Auftrag: Zerlegung der Spanne nach Schritten, Kreuzprüfung gegen A3/Katalog-Code, Katalogabgleich, Lauf beider Verifier außerhalb von `verifiers/`.
- `verifiers/`: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. `test_verifiers.py` lief nicht, weil es das Binary in `verifiers/` braucht; `ca_verify` wurde nach `/tmp` kompiliert.
- Es wird kein Array erzeugt oder gemeldet.

## HANDOVER

```
HANDOVER
run: SATZ-T-MESSUNG (08.12.2026)
branch: ccr-bd88978a-pymo4c (Basis main @ 97e1266)
commit: siehe PR (letzter Commit des Branches)
target: Satz T und M3-Konto an CA(340;4,6,4), CA(4250;5,7,5), Kontrolle CA(33;3,5,3) (ca-tools @ 0030f9b)
live_record: ca-tools: (4,6,4) 328 abgeleitet ohne Datei, 340 Datei; (5,7,5) 4250; (3,5,3) 33 ueber k = 6
result: Satz T rechts/links (N^d leer, beste einfache Regel) 4,44 / 6,43 / 8,06; rho_mittel 1 / 1,567 / 1,675; d 6/84/1125 gegen M6 5/29/247
facts: A = S in allen Arrays; 0 schwere Flaechen L1-vereinzelt; q = 5: 68 % schwere Flaechen in Bloecken, |U_schwer| = 6,2 B; Familie S 0,8 % / 19,7 % von k (Katalogform 0,8 % / 0,6 %); H2-Muster 7,4 % / 0
gate_status: GATE0 PASSED (K2 Bilanz gleich; Zufall q = 3/4 ohne Verletzung; Zeile gestrichen erkannt; Kreuzpruefung A3/Katalog 0 Abweichungen; Katalogabgleich 51/51, 250/250)
verified: verifiers/ sha256sum -c 3/3, git diff main -- verifiers/ leer; ca_verify/verify_independent auf den 3 Arrays Exit 0, NEG Exit 1; test_verifiers.py nicht gelaufen
run_log (letzte 3): KATALOG-BILLIG | ABNAHME-KATALOG | SATZ-T-MESSUNG
files: 24 neu (Bericht, 3 CSV, 2 Skripte, 18 Ausgaben) / 4 geaendert (STATUS.md, docs/RUN_LOG.md, docs/ANSAETZE.md, docs/THEOREMS.md) / geschuetzte Pfade: leer
deviations: (4,6,4) mit 340 statt 328 (keine Datei); (3,5,3) ohne eigene Datei, aus CA_33_3_6_3 je Spalte gestrichen (6 Varianten gleich); K2-Gleichheit nur in der Bilanz, nicht in der Endform; Budget: Sitzung ~70 min, Rechnung ~20 s je Lauf, Repro ~20 s
unverified: keine Aussage ueber die gemessenen Arrays hinaus; Zuordnung Bauart vs. q offen (Messung)
repro: CA_TOOLS=<ca-tools @ 0030f9b> scripts/fernziel/messung/run_messung.sh (satz_t_4250_5_7_5.csv 08f300dc..., satz_t_340_4_6_4.csv 20fe6fb8...)
decision_question: (a) J1 (Satz T + K4a): Spanne an echten Arrays Faktor 6,4 / 8,1, davon ~45 % Geradenueberschuss (Schritt 1), Rest Schritt 5; keine Vorhersage, keine Tabellenzelle; (b) J2: keine L1-vereinzelte schwere Flaeche in den gemessenen Arrays; ob J2 trotzdem laufen soll, entscheidet Justus
```
