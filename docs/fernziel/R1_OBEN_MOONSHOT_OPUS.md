# R1-OBEN-MOONSHOT (Opus): Suche nach `CA(N; 3, q+2, q)` unter der Tabelle, `q = 7, 9`

> **Ergebnis.**
> - **Kein Treffer.** Für `q = 7` (Ziel `N ≤ 468`) blieben im besten Lauf **8 ungedeckte Tupel** bei `N = 468`, für `q = 9` (Ziel `N ≤ 944`) **48 ungedeckte Tupel** bei `N = 944` (das ist genau der Verlust durch Streichen einer Zeile aus dem Tabellen-Array; keine Reparatur gelang).
> - **Vergleichswert** (ca-tools `main @ f6173ec`, 20.12.2026 12:35 UTC, `table/ca_frame.csv`): `CAN(3,9,7) ≤ 469`, `CAN(3,11,9) ≤ 945`. Die im Auftrag genannten Werte 472 bzw. 1175 sind überholt; Ziel war daher 468 bzw. 944.
> - **Belegart:** heuristische Suche erfolglos (SA unter vorgeschriebener Gruppe, SA- und CP-SAT-LNS-Nachoptimierung). Kein UNSAT, also keine Nichtexistenzaussage, auch nicht innerhalb der geprüften Gruppenklassen.
> - Gate 0 (Positivkontrolle `CA(33; 3, 6, 3)` = Tabellenwert) bestanden, beide Verifier. Nichts nach `results/`, nichts nach außen.

- **Datum / Phase:** 20.12.2026, Fernziel R1 (Obergrenze, `t = 3`, `k = q + 2`, `q` ungerade). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/sleepy-franklin-qhz5d6`, Basis `main @ 555be64`.
- **Lauf-ID:** `R1-OBEN-MOONSHOT-OPUS`. **Zielzellen:** `CA(N; 3, 9, 7)` mit `N ≤ 468`, `CA(N; 3, 11, 9)` mit `N ≤ 944`.
- **Hardware:** 4 Kerne (Cloud-Container), gcc 13.3 `-O2 -march=native`, Python 3, OR-Tools 9.15.6755 (CP-SAT, 1 Worker je Lauf).
- **Zeit:** erste Rechnung 20:33 UTC, letzte Rechnung 22:09 UTC; Rechenzeit siehe §6 (Grenze 3 h).
- **Skripte:** [`scripts/fernziel/r1_oben_moonshot/`](../../scripts/fernziel/r1_oben_moonshot/) mit `SHA256SUMS`; Logs in `out/`.

## 1. Vergleichswert (Vorab-Prüfregel, `RULES.md` §4)

ca-tools geklont am 20.12.2026, `main @ f6173eca88cbb00b184f1649d021c6743001387a`. Zeilen aus `table/ca_frame.csv` (`t = 3`):

| `v` | `k` | `N` | Bauart laut Tabelle | Δ = N − q³ |
|---:|---:|---:|---|---:|
| 7 | 9 | **469** | Iterative minimum-unique-loss row deletion and missing-tuple repair | 126 |
| 7 | 10 | 477 | Row-deletion post-optimization by tabu search | – |
| 9 | 11 | **945** | Coset-Lift über Bush-OA in GF(9), 105 Nebenklassen von `K_3` (= LIN-2D, `q^{5/2} − q^{3/2} = 216`) | 216 |
| 9 | 12 | 1183 | Tabu row deletion and repair | – |

Ein Wert kleiner als die Tabelle braucht also `N ≤ 468` bzw. `N ≤ 944`. Größere `k` derselben Reihe sind schwächer und ändern nichts. Eine Vorhersage unter der Tabelle gab es für keinen Bau (Moonshot-Auftrag, ausdrücklich ohne Vorhersage).

Gegenüber den Klassensätzen aus [`R1_OBEN.md`](R1_OBEN.md) ist bei diesen kleinen `q` noch Platz: U5 verlangt bei vollem RS-Kern nur `Δ ≥ ⌈q(q−1)²/(q+1)⌉ = 32` (`q = 7`) bzw. `58` (`q = 9`), U6 für den linearen 2D-Quotienten `Δ ≥ 91` (`q = 7`) bzw. `189` (`q = 9`). Die Klassensätze schließen die Ziele `Δ ≤ 125` bzw. `Δ ≤ 215` also nicht aus; die Lehre „ohne fast vollständigen RS-Kern“ betrifft erst die Asymptotik.

## 2. Machbarkeitsrechnung: welche Gruppe macht den Suchraum klein?

Modell: Das Array besteht aus `m` vollen Bahnen `G·x` einer Gruppe `G`, die auf Paaren (Spalte, Symbol) wirkt, plus `f` freien Zeilen (Hybrid), optional plus den `q` konstanten Zeilen. `N = m|G| + f (+ q)`. Gerechnet mit [`feasibility.py`](../../scripts/fernziel/r1_oben_moonshot/feasibility.py) (Tupelklassen nach Burnside, exakt): [`feasibility_q7.txt`](../../scripts/fernziel/r1_oben_moonshot/out/feasibility_q7.txt), [`feasibility_q9.txt`](../../scripts/fernziel/r1_oben_moonshot/out/feasibility_q9.txt).

Notwendige Deckungsquote `N·C(k,3) / (C(k,3) q³)`: `468/343 = 1,364` (`q = 7`), `944/729 = 1,295` (`q = 9`). Das Tabellen-Array 469 erreicht 1,367, das 945er 1,296. Jede Gruppe ändert diese Quote nicht, sie bündelt nur Variablen.

**`q = 7`, `k = 9`, Ziel `N = 468`:**

| Gruppe `G` | Wirkung | `|G|` | Bahnen auf Spaltentripeln | Tupelklassen | Aufteilung `N = 468` | Variablen |
|---|---|---:|---:|---:|---|---:|
| trivial | – | 1 | 84 | 28 812 | `f = 468` | 4 212 |
| `Z_7` Symbol | `s ↦ s + 1` in allen Spalten | 7 | 84 | 4 116 | `m = 66, f = 6` | 648 |
| `Z_7` Spalten × Symbol | Spalten 0–6 zyklisch, zugleich `s ↦ s + 1` | 7 | 12 | 4 116 | `m = 66, f = 6` | 648 |
| `G_7` (Coset) | `s ↦ s + 1` nur in Spalten 0–6 | 7 | 84 | 4 116 | `m = 66, f = 6` | 648 |
| Frobenius 7:3 | `x ↦ ax + b` auf Spalten 0–6, `a` Quadrat | 21 | 6 | 1 610 | `m = 22, f = 6` | 252 |
| `AGL(1,7)` Symbol | `s ↦ as + b` überall | 42 | 84 | 756 | `m = 10, f = 41`, Konst. | 459 |
| `AGL(1,7)` Spalten | `x ↦ ax + b` auf Spalten 0–6 | 42 | 5 | 1 050 | `m = 10, f = 41`, Konst. | 459 |
| `AGL(1,8)` Spalten | Spalten = `F_8 ∪ {∞}` | 56 | 2 | 539 | `m = 8, f = 13`, Konst. | 189 |
| `AGL(1,9)` Spalten | Spalten = `F_9` | 72 | 2 | 427 | `m = 6, f = 29`, Konst. | 315 |

**`q = 9`, `k = 11`, Ziel `N = 944`:**

| Gruppe `G` | `|G|` | Bahnen auf Spaltentripeln | Tupelklassen | Aufteilung | Variablen |
|---|---:|---:|---:|---|---:|
| trivial | 1 | 165 | 120 285 | `f = 944` | 10 384 |
| `G_9`: `F_9`-Translation auf Spalten 0–8 (Automorphismus des 945er-Arrays, §4.2) | 9 | – | – | `m = 104, f = 8` | 1 232 |
| `AGL(1,9)` auf Spalten 0–8 | 72 | 5 | 2 433 | `m = 12, f = 71`, Konst. | 913 |
| Frobenius 11:5 auf allen Spalten | 55 | 3 | 2 187 | `m = 17`, Konst. (936 + 8 frei) | 187 |
| `AGL(1,11)` auf allen Spalten | 110 | 2 | 1 134 | `m = 8, f = 55`, Konst. | 693 |

**Einschätzung vor der Suche.** Große Spaltengruppen (`|G| ≥ 42`) machen das Problem winzig (unter 1 100 Tupelklassen, unter 500 Variablen), zwingen aber jede Bahn, auf allen Tripeln einer Spaltenbahn gleich verteilte Lücken zu lassen. Kleine Symbolgruppen (`|G| = 7, 9`) lassen die bekannten Bauarten zu: `G_7` bzw. `G_9` sind genau die Automorphismen des Coset-Lifts (z-Translation). Gerechnet wurden beide Enden.

## 3. Methode

**Löser [`gsa.c`](../../scripts/fernziel/r1_oben_moonshot/gsa.c)** (`std`-C). Zustand: Vertreter der `m` Bahnen, `f` freie Zeilen; Zähler je (Spaltentripel, Symboltripel) über alle Bildzeilen. Zug: ein ungedecktes Tupel ziehen; alle Zeilen, die es schon in 2 von 3 Positionen tragen (sonst eine Stichprobe mit 1 von 3), als Kandidaten bewerten; die beste Zeile auf das Tupel setzen. Bei einer Bahnzeile ändert der Zug den Vertreter und damit alle `|G|` Bilder. Annahme nach Metropolis, Temperatur zeitbasiert geometrisch in Zyklen (`GSA_CYC`). Bei 0 Lücken: Array schreiben, die freie Zeile mit den wenigsten Alleintupeln streichen; ist keine freie Zeile mehr da, die Bahn mit dem kleinsten Verlust in freie Zeilen auflösen. So steigt das Verfahren Zeile für Zeile ab.

Zwei frühere Fassungen wurden verworfen und sind hier nur der Vollständigkeit halber genannt: (i) Kühlplan mit Wiederaufheizen nach Iterationszahl (heizte bei `|G| = 1` alle 4 s auf), (ii) Zug auf eine zufällige Zeile mit drei Eintragswechseln. Mit (ii) blieb selbst die freie Suche bei `N = 500` über 1 700 Lücken; Läufe dieser Fassungen zählen nicht als Befund.

**LNS [`lns.py`](../../scripts/fernziel/r1_oben_moonshot/lns.py)** (OR-Tools CP-SAT). Je Schritt `r` Zeilen freigeben (die Hälfte nahe an fehlenden Tupeln, Rest zufällig), alle übrigen fest. CP-SAT minimiert die Zahl der Tupel, die weder feste noch freie Zeilen decken, mit der aktuellen Belegung als Hinweis. Annahme, wenn die echte Lückenzahl nicht steigt (Plateauzüge erlaubt).

**Gate 0:** `gsa 3 6 0 36 0 grp/triv_3_6.txt 1 60 1.0 out/gate0_q3` erreichte `N = 33` (= Tabelle `CAN(3,6,3) ≤ 33`) in 60 s.

| Datei | N | SHA-256 | `ca_verify` | `verify_independent.py` |
|---|---:|---|---|---|
| `out/gate0_q3_N33.txt` | 33 | `e36a019a89d44c60…` | Exit 0 | Exit 0 |
| `out/gate0_neg_q3_N32.txt` (letzte Zeile gestrichen) | 32 | `544cd6e5a6f6bdf7…` | Exit 1 | Exit 1 |
| `out/d7_a_N490.txt` (Kontrolle des Bahnenmodells: Phase-6A-Coset-Lift unter `G_7`, aus `gsa` geschrieben) | 490 | `76a796c2616ee3af…` | Exit 0 | Exit 0 |

## 4. Läufe und Ergebnisse

### 4.1 `q = 7`

| Lauf | Modell / Start | Parameter | Zeit | Durchsatz | Bestwert |
|---|---|---|---|---|---|
| `s7_symshift` | `Z_7` Symbol, Zufall, `m = 70, f = 30` (N = 520) | Seed 1, T0 = 3, Zyklus 50 s | 150 s | 9 500 Züge/s | 1 389 Lücken |
| `s7_symaff` | `AGL(1,7)` Symbol, `m = 11, f = 30` + Konst. (499) | dto. | 150 s | 1 800/s | 1 303 |
| `s7_agl_2_3` | `AGL(1,8)` Spalten, `m = 9` + Konst. (511) | dto. | 150 s | 900/s | 3 780 |
| `s7_agl_3_2` | `AGL(1,9)` Spalten, `m = 7, f = 9` + Konst. (520) | dto. | 150 s | 600/s | 2 593 |
| `s7_frob_7_3` | Frobenius 7:3 Spalten, `m = 23, f = 30` (513) | dto. (nachgeholt, `screen_q7b.sh`) | 150 s | 2 800/s | 3 224 |
| `s7_frob_7_6` | `AGL(1,7)` Spalten, `m = 11, f = 30` + Konst. (499) | dto. | 150 s | 1 900/s | 4 208 |
| `s7_cycsh` | Spalten 0–6 zyklisch × Symbol, `m = 70, f = 30` (520) | dto. | 150 s | 6 300/s | 1 444 |
| `s7_zt` | `G_7` (Coset-Gruppe), Zufall, `m = 70, f = 30` (520) | dto. | 150 s | 9 400/s | 1 279 |
| Kontrolle frei | trivial, Zufall, `N = 800 → 773` | T0 = 0,5 | 20 s | – | gültig erst bei `N = 773` |
| `d7_a`, `d7_b` | `G_7`, Phase-6A-Coset-Lift 490 (70 Bahnen) | Seeds 31/32, T0 = 0,7 / 2,5, Zyklus 120 s | je ca. 300 s | 15 000/s | 490 gültig; nach Auflösen einer Bahn (Verlust 91) bei `N = 489` stets 13 Lücken |
| `p7_r0`, `p7_r1` | trivial, Tabellen-Array 469 minus Zeile mit 17 bzw. 18 Alleintupeln | Seeds 11/12, T0 = 1, Zyklus 300 s | je 2 400 s | 43 000/s | **9 bzw. 8** Lücken bei 468 |
| `l7_a` | LNS, 469 minus Zeile (17) | Seed 42, `r = 16`, 8 s CP-SAT | 1 800 s | 0,12 Schritte/s | 15 |
| `c7_r2`, `c7_r3` | SA, 469 minus Zeile mit 19 bzw. 21 Alleintupeln, danach LNS ab Endzustand | Seeds 51/52, SA 1 200 s, LNS 900 s (`r = 14`, 8 s) | je 2 100 s | SA 45 000/s; LNS 0,12 Schritte/s | 10 bzw. 12 (SA-Endzustand), LNS ohne Verbesserung |

### 4.2 `q = 9`

Das 945er-Array ist invariant unter `G_9`: `s ↦ s + λ` (`F_9`-Addition, Kodierung `a + 3b`) auf den Spalten 0–8, Spalten 9 und 10 fest (geprüft für alle Masken und `λ`; die volle Translationsgruppe in `F_9^{11}` ist genau `G_9`, Ordnung 9). Es zerfällt in 105 Bahnen à 9. Alleintupel je Zeile: 72 Zeilen mit 48, 72 mit 57, 144 mit 69, 216 mit 132, 432 mit 141, 9 mit 165 (die konstanten Zeilen). Jede Bahn kostet beim Streichen mindestens 432 Tupel.

| Lauf | Modell / Start | Parameter | Zeit | Bestwert |
|---|---|---|---|---|
| `p9_r0`, `p9_r71` | trivial, 945 minus Zeile (48) | Seeds 13/14, T0 = 1 | je ca. 120 s, dann abgebrochen | 48 (kein Zug angenommen) |
| `o9_r0`, `o9_r1` (abgebrochen) | `G_9`, 104 Bahnen + 8 freie Zeilen (Bahn mit Verlust 432 aufgelöst, eine Zeile gestrichen) | Seeds 21/22, T0 = 3/8, dann 20/60 | je ca. 270 s | 48 (kein Zug angenommen); Kontrolle mit T0 = 400: Zustand schmilzt (137 Lücken) und fällt beim Abkühlen auf 48 zurück |
| `l9_a` | LNS, 945 minus Zeile | Seed 41, `r = 10`, 10 s CP-SAT | 1 800 s | 48 |
| `c9_r0` | SA trivial, T0 = 30, danach LNS (`r = 16`, 20 s) | Seed 53 | 2 100 s | SA: 48 (Startwert), Endzustand heiß mit 111; LNS ab dort ohne Verbesserung (111) |
| `l9_b` | LNS, `r = 20`, 30 s CP-SAT | Seed 54 | 2 100 s | 48 |

## 5. Gründe für den Misserfolg

1. **Zufallsstart trägt bei `v = 7` nicht.** Ohne Struktur wird SA erst bei `N ≈ 770` gültig. Mit Gruppen ändert sich das nicht grundsätzlich: alle acht Gruppenmodelle blieben bei `N ≈ 500–520` über 1 300 Lücken. Die Tabellenwerte der Reihe stammen sämtlich aus algebraischen Starts (OA, Fusion, Coset-Lift) mit Nachoptimierung; das passt dazu.
2. **Starre Umgebung der algebraischen Starts.** Im 945er-Array trägt jede Zeile mindestens 48 Alleintupel, jede Bahn mindestens 432. Ein Ein-Eintrags-Zug zerstört dort so viele Alleintupel, dass SA bei T ≤ 60 keinen Zug annimmt und bei T = 400 nur schmilzt. LNS mit bis zu 20 freien Zeilen fand ebenfalls keine Umordnung. Dasselbe beim Coset-Lift 490 (`q = 7`): nach Auflösen einer Bahn bleiben 13 Lücken, auch nach 600 s.
3. **Die Nachoptimierung von 469 endet bei 8 Lücken.** Die Tabelle selbst entstand durch genau diese Art Löschen und Reparieren (GPU); unsere CPU-Läufe (SA 2 × 40 min und 2 × 20 min, LNS 30 min und 2 × 15 min) kommen nicht weiter. Die verbleibenden Lücken liegen auf Tupeln, die nur Zeilen mit vielen Alleintupeln billig decken könnten.
4. **Kein strukturierter Kandidat mit Vorhersage.** Für `q = 9` ist `m = 104` Nebenklassen im LIN-2D-Modell genau die offene Frage aus [`LIN2D_Q9_EXAKT`](../p8rest/LIN2D_Q9_EXAKT.md) (`q = 9`–104 dort UNKNOWN). Die Bahnensuche unter `G_9` (104 Bahnen + 8 freie Zeilen) ist eine echte Verallgemeinerung davon, kam aber nicht unter 48 Lücken.

Was ein neuer Versuch bräuchte: eine Bauidee mit Vorhersage unter der Tabelle (z. B. ein `G_7`-Vertretersystem mit 66 Nebenklassen und Lücken nur auf gleichen Symbolen, nach dem Muster des fraktionalen Zeugen), oder eine Nachoptimierung mit deutlich mehr Rechenleistung (GPU) ab den Tabellen-Arrays. Ohne eines davon ist ein weiterer Lauf dieser Art nicht zu empfehlen.

## 6. Rechenzeit

Wandzeit 20:33–22:09 UTC (1 h 36 min) auf 4 Kernen, also etwa 6 Kernstunden; Grenze 3 h Wandzeit eingehalten. Kein Reproduktionslauf (kein Treffer).

| Abschnitt | Wandzeit (UTC) | Kerne | Anmerkung |
|---|---|---:|---|
| Screening Fassung 1 (verworfen), Temperatur- und Zugtests | 20:33–20:45 | 4 | kein Befund, §3 |
| Screening `q = 7` (4 Gruppen), Gate 0 | 20:45–20:48 | 4 | |
| `p7_r0/r1` (SA-Nachoptimierung 469) | 20:47–21:29 | 2 | |
| `p9_r0/r71`, `o9_r0/r1` | 20:47–20:56 | 2 | abgebrochen, kein Zug angenommen |
| `d7_a/b` (Coset-Abstieg) | 20:56–21:02 | 2 | abgebrochen bei 13 Lücken |
| `l7_a`, `l9_a` (LNS) | 21:02–21:32 | 2 | |
| Runde 2 (`chain2.sh`: `c7_r2`, `c7_r3`, `c9_r0`, `l9_b`) | 21:29–22:07 | 4 | |
| Screening `q = 7`, restliche 4 Gruppen | 22:07–22:09 | 4 | |

## 7. Gates

- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK; `git diff main -- verifiers/`: leer; `python3 verifiers/test_verifiers.py`: 23/23.
- Gate 0 bestanden (§3). Kein Kandidat mit 0 Lücken unter der Tabelle, daher nichts unter `results/`.
- Nicht geändert: `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md`, `verifiers/`. Kein Eintrag in `docs/ANSAETZE.md` (Auftrag nennt die Lieferung abschließend); Vorschlag für die Zeile R1-OBEN: „Moonshot-Suche 20.12. (Opus): Gruppen-SA, SA/LNS-Nachoptimierung `q = 7, 9`, kein Treffer“.
