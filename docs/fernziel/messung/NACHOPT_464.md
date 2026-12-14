# NACHOPT-464: Wie weit lässt sich `CA(328; 4, 6, 4)` verkleinern? (`docs/fernziel/messung/NACHOPT_464.md`)

> **Befund.**
> - **Lücke unverändert: `285 ≤ CAN(4,6,4) ≤ 328`, Abstand 43.** Kleinstes verifiziertes `N` ist das Ausgangsarray 328. Kein Lauf hat ein Array mit 327 Zeilen erreicht.
> - **Belegart:** Heuristische Suche erfolglos, dazu exakte Teilaussagen über kleine Reparaturfenster (CP-SAT, INFEASIBLE). Über die Existenz eines `CA(327; 4, 6, 4)` sagt das nichts.
> - **Ursache:** Das 328er-Array ist lokal starr. Jede Zeile deckt mindestens 6 Tupel allein, kein Eintrag ist frei (NCK-Markierung leer). Tabu-Reparatur kommt bei 327 nie unter `unc = 6`, also nicht unter den Wert direkt nach der Streichung. Ein CP-SAT-Fenster mit 12 freien Zeilen ist meist beweisbar unlösbar (69 von 74 Fenstern, ab 16 freien Zeilen entscheidet CP-SAT nichts mehr).
> - **Eichung:** Dasselbe Verfahren kommt in diesem Bereich auch beim Colbourn-Array `CA(340; 4, 6, 4)` (CKRS) nicht auf 339 (bester Rest `unc = 1`). Ab Zufallsstart erreicht es 350 in 3 s, 340 aber nicht in 60 s. Die Wand der lokalen Suche liegt bei etwa 340, die 328 stammen aus Struktur.
> - Nichts eingereicht, keine Meldung nach außen.

- **Datum / Phase:** 10.12.2026, Fernziel (Messung Obergrenze `(4,6,4)`), Auftrag [`AUFTRAG_NACHOPT_464.md`](../auftraege/AUFTRAG_NACHOPT_464.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/nachopt-464`, Basis `main @ 0ae3126`.
- **Lauf-ID:** `NACHOPT-464`. **Zielzelle:** `CA(N; 4, 6, 4)`, `N = 327, 326, …` (erreicht wurde keine Stufe).
- **Modus / Algorithmus:** Nachoptimierung nach Nayeri–Colbourn–Konjevod: Zeile streichen (die mit den wenigsten allein gedeckten Tupeln, nach einer gescheiterten Stufe eine zufällige), dann Reparatur bei festem `N`. Vier Varianten der Reparatur, alle eigener Code:
  1. Tabu nach Nurmela ([`nopt.c`](../../../scripts/fernziel/nachopt464/nopt.c)): zufälliges ungedecktes Tupel, Kandidaten sind alle Zeilen, die in genau einer der `t` Spalten abweichen, bester nicht-tabu Zug (Tenure `L` je Eintrag, Aspiration), Gleichstand zufällig.
  2. Dasselbe mit Rauschen (`--noise 0.1`: mit Wahrscheinlichkeit 0,1 ein zufälliger Kandidat).
  3. Dasselbe mit Breakout-Gewichten (`--weight`: Zugbewertung nach Tupelgewichten; nach einem Schritt ohne gewichteten Gewinn steigt das Gewicht jedes ungedeckten Tupels um 1).
  4. CP-SAT auf Fenstern ([`cpsat_lns.py`](../../../scripts/fernziel/nachopt464/cpsat_lns.py), OR-Tools 9.15.6755): `w` Zeilen frei, alle übrigen fest, gesucht ist eine Belegung der freien Zeilen, die jedes von den festen Zeilen verfehlte Tupel deckt. Fensterwahl: die Hälfte aus den Zeilen mit den wenigsten allein gedeckten Tupeln, bis drei Viertel aus Zeilen nahe an ungedeckten Tupeln, Rest zufällig.
- **Zentrale Parameter & Seeds:** siehe Tabelle unten und [`nachopt_464.csv`](nachopt_464.csv). Seeds 11–14, 21, 22, 31, 41, 51, 52 (Tabu), 3, 5, 7, 11, 13 (CP-SAT, je 1 Worker). Stufenbudget 20 M bis 100 M Iterationen, danach neue Streichung.
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne, 15 GiB, höchstens 4 Rechenprozesse gleichzeitig.
- **Zeit:** Beginn 10:20 UTC. Gate 0 10:20–10:34 (14 min). Suche 10:33–11:49 UTC. Bericht bis 11:53 UTC. Gesamt 1 h 33 min Wandzeit (Grenze 3 h). CPU-Summe Suche etwa 4,7 (Tabu 2,6 h, CP-SAT 1,8 h, Kontrolle und Eichung 0,2 h, Proben 0,1 h) h. Reproduktion: entfällt (kein Array).
- **Durchsatz:** Tabu ungewichtet 2,5–4,4·10⁵ Züge/s je Kern, gewichtet 1,8–2,2·10⁵ Züge/s (Iterationen geteilt durch Laufzeit, CSV).
- **Bestwert:** bei `N = 327` `unc = 6` in jedem Lauf (Ausgang 328); bei `N = 339` `unc = 1` (Ausgang 340, gewichtet).
- **Belegart:** Heuristische Suche erfolglos. Ursache: lokale Starrheit des Ausgangsarrays (unten) und Wand der lokalen Suche bei etwa 340 (Eichung). CP-SAT-Fenster: INFEASIBLE ist je Fenster exakt (Solver-Aussage, kein Zertifikat geprüft), sagt aber nur, dass *dieses* Fenster bei *diesen* festen Zeilen nicht reicht.

## Gate 0

### 1. Das 328er-Array

- In ca-tools liegt es nicht als Datei. `table/ca_frame.csv` (`9a4b533`) führt `(4,4,6) = 328` als `derived`, `table/derived.csv` Zeile 325: `floor(CAN(5,7,4)=1312 / 4)`. Ich habe es nachgebaut: aus `table/arrays/CA_1312_5_7_4.txt` (SHA-256 `ce8e0161…2b31cce92`) die Zeilen mit Symbol 0 in Spalte 0, diese Spalte gestrichen ([`derive328.py`](../../../scripts/fernziel/nachopt464/derive328.py)). Jedes Symbol kommt in jeder Spalte genau 328-mal vor.
- Ergebnis [`CA_328_4_6_4_start_c0.txt`](../../../scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt), SHA-256 `2a16c13d2d32b08af0ed0071c335db1607d84f08557d1a3378e52df33d25d079`.
- `./verifiers/ca_verify … 4 4` Exit 0, `verify_independent.py … 4 4 -n 328 -k 6` Exit 0 (Log [`gate0_328.log`](../../../scripts/fernziel/nachopt464/out/gate0_328.log)). Dieselbe Ableitung über Spalte 1, 2, 3 gibt drei weitere 328er-Arrays (SHA-256 im Log), ebenfalls Exit 0. Spalte 0 und Spalten 1–3 sind strukturell verschieden (Flächenprofil unten).
- Verifier-Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.

### 2. Positivkontrolle an PR #214 (Bai XunDi, `bai-xundi-2026-12-postopt`)

- Fall: `CA(200; 4, 14, 3)` → 198 (claims.csv; Ausgang `table/arrays/CA_200_4_14_3.txt`, SHA-256 `e1a522b6…e98ae51`, gleich dem Wert in claims.csv). Gewählt, weil `t = 4` wie die Zielzelle.
- Eigenes Verfahren (Variante 1, Seed 1, Tenure 4, Stufenbudget 2 M, 600 s, `--target-n 198`): **199** in der ersten Stufe, 198 in 600 s nicht (bester Rest `unc = 1`, drei Stufen zu je höchstens 2 M Zügen). Kriterium „höchstens 1 Zeile entfernt“ erfüllt.
- `CA(199; 4, 14, 3)` [`PK_CA_199_4_14_3.txt`](../../../scripts/fernziel/nachopt464/out/pk/PK_CA_199_4_14_3.txt), SHA-256 `0d2a8c6b9ff996691fdde7d3f73c44dde3fc5245fb0d6f74f63937d29cfab3b0`: beide Verifier Exit 0, Negativkontrolle (letzte Zeile gestrichen) Exit 1 ([`pk_verify.log`](../../../scripts/fernziel/nachopt464/out/pk/pk_verify.log)). Das Array ist nur Kontrolle (die Tabelle hat 198) und liegt deshalb nicht unter `results/`.
- Gate 0 bestanden um 10:34 UTC.

## Lauf

Rohzahlen je Lauf und Stufe: [`nachopt_464.csv`](nachopt_464.csv) (Spalten `lauf, ausgang, verfahren, parameter, N, status, stufen, sekunden, iterationen, bestes_unc`). Logs: [`out/logs/`](../../../scripts/fernziel/nachopt464/out/logs/).

### Tabu bei `N = 327` (Ausgang 328) und `N = 339` (Ausgang 340)

| Lauf | Ausgang | Variante | Tenure | Laufzeit (s) | Stufen | bestes `unc` |
|---|---|---|---:|---:|---:|---:|
| b1c0 | 328 (Spalte 0) | 1 | 2 | 545 | 12 | 6 |
| b1c1 | 328 (Spalte 1) | 1 | 4 | 293 | 4 | 6 |
| b1c2 | 328 (Spalte 2) | 1 | 4 | 157 | 2 | 6 |
| b1c3 | 328 (Spalte 3) | 1 | 8 | 157 | 2 | 6 |
| b2n10 | 328 (Spalte 2) | 2, Rauschen 0,1 | 4 | 1440 | 20 | 6 |
| b3w327 | 328 (Spalte 0) | 3, Gewichte | 10 | 1200 | 5 | 6 |
| b4w327 | 328 (Spalte 3) | 3, Gewichte | 2 | 1500 | 4 | 6 |
| b2k340 | 340 (CKRS) | 1 | 4 | 1440 | 22 | 2 |
| b3w340 | 340 (CKRS) | 3, Gewichte | 4 | 1200 | 12 | 1 |
| b4w340 | 340 (CKRS) | 3, Gewichte | 10 | 1500 | 3 | 2 |

- Bei 327 bleibt jeder Lauf bei `unc = 6`, dem Wert direkt nach der Streichung. In zusammen 1,36·10⁹ Zügen (sieben Läufe) hat die Suche ihn nie unterboten.
- b1c1–b1c3 habe ich vor ihrer Zeitgrenze beendet, um Kerne für andere Varianten frei zu machen (gleiches Verhalten wie b1c0, siehe Abweichungen).
- Ausgang 340: `CA(340; 4, 6, 4)` aus `submissions/smolen-2026-11-cas-published-data/CA_340_4_6_4.txt` (CKRS 2010, Tabelle CITED/VERIFIED 340).

### Eichung ab Zufallsstart (Variante 1, Tenure 4, Seed 1, ein Lauf je `N`, 60 s)

Startdateien und Logs: [`out/logs/eichung/`](../../../scripts/fernziel/nachopt464/out/logs/eichung/). Der Lauf wurde nach der Suche mit Log wiederholt; die Zugzahlen sind gleich wie im ersten Lauf (491, 24 586, 488 996), das Verfahren ist also bei festem Seed deterministisch.

| `N` | Ergebnis |
|---:|---|
| 400 | CA nach 491 Zügen |
| 370 | CA nach 24 586 Zügen (0,15 s) |
| 350 | CA nach 488 996 Zügen (2,7 s) |
| 340 | kein CA in 60 s, bester Rest `unc = 2` |

### CP-SAT-Fenster bei `N = 327` bzw. 339

Rohzeilen: [`out/logs/cp_*.log`](../../../scripts/fernziel/nachopt464/out/logs/). Je Fenster 1 Worker, Seed fest; „INFEASIBLE“ heißt: Keine Belegung der `w` freien Zeilen deckt bei den übrigen festen Zeilen alles.

| Lauf | Ausgang, Ziel-`N` | `w` | Zeitgrenze je Fenster (s) | Fenster | INFEASIBLE | UNKNOWN | lösbar |
|---|---|---:|---:|---:|---:|---:|---:|
| cp_w12 | 328 Spalte 0, 327 | 12 | 60 | 27 | 25 | 2 | 0 |
| cp_w12c1 | 328 Spalte 1, 327 | 12 | 60 | 47 | 44 | 3 | 0 |
| cp_w16 | 328 Spalte 0, 327 | 16 | 120 | 13 | 0 | 13 | 0 |
| cp_w20 | 328 Spalte 0, 327 | 20 | 150 | 10 | 0 | 10 | 0 |
| cp_w12k340 | 340 CKRS, 339 | 12 | 60 | 32 | 24 | 8 | 0 |

- Bei 12 freien Zeilen sind 69 von 74 Fenstern der beiden 328er-Arrays beweisbar unlösbar. Ab 16 freien Zeilen entscheidet CP-SAT in der Zeitgrenze nichts mehr.
- Das 340er-Array ist bei 339 ebenso starr (24 von 32). Die Starrheit unterscheidet die beiden Ausgänge also nicht; sie ist eine Eigenschaft fast-minimaler Arrays dieser Zelle, gemessen an diesen zwei.

## Strukturnotiz zum besten Array (`CA(328; 4, 6, 4)`, Spalte 0)

Begriffe wie in [Lemma Z (Fable)](../claude/R3_TQ_LEMMA_Z_FABLE.md): `q = 4`, `n = 6`, Fläche `F` der Orientierung `{i,j}` = die übrigen 4 Koordinaten fest; `m_F = |S ∩ F|`; voll heißt `m_F = a_F = b_F = q`; schwer heißt `m_F ≥ 3`. Programm: [`struktur.py`](../../../scripts/fernziel/nachopt464/struktur.py), Ausgabe [`struktur_328.txt`](../../../scripts/fernziel/nachopt464/out/struktur/struktur_328.txt).

| Größe | Spalte 0 | Spalten 1–3 | CKRS 340 |
|---|---|---|---|
| `d = N − q^q`, `J = 15` | 72; `Σ(m_F − 1) = 1080 = Jd` | 72 | 84 |
| leere Flächen | 0 | 0 | 0 |
| Verteilung `m_F` | 1: 3402, 2: 198, 4: 93, 5: 132, 6: 15 | 1: 3420, 2: 180, 4: 90, 5: 120, 6: 30 | siehe [`struktur_340.txt`](../../../scripts/fernziel/nachopt464/out/struktur/struktur_340.txt) |
| volle Flächen `N_v` | **0** | 0 | 0 |
| schwere Flächen je Orientierung | **16 in jeder der 15** (240) | 16 in jeder (240) | 3–13, zusammen 100 |
| Profile `(m, a, b)` der schweren | (4,3,3): 93, (5,4,4): 132, (6,4,4): 15 | – | – |
| Zeilen nach allein gedeckten Tupeln | 6: 48, 7: 12, 10: 198, 15: 70 | 6: 32, 7: 24, 10: 204, 15: 68 | 4: 28 … 11: 2 |
| freie Einträge (NCK) | 0 von 1968 | – | 0 von 2040 |

- Keine Fläche hat `m_F = 3`. Der Überschuss sitzt in 240 schweren Flächen mit 4–6 Punkten, gleichmäßig über alle Orientierungen, keine davon ist eine volle (Permutations-)Fläche. Schwere Flächen gibt es in allen 15 Orientierungen, nicht in wenigen. Als Messobjekt für Lemma Z ist das Array also ein Fall ohne volle Flächen (Satz A/A′ greift dort nicht über `N_v`), mit 16 schweren Flächen je Orientierung. Diese Einordnung ist Lesart, nicht gerechnet.
- Mehrfach-Ableitung (Zusatz, [`mehrfachableitung.txt`](../../../scripts/fernziel/nachopt464/out/struktur/mehrfachableitung.txt)): Aus `CA(1312; 5, 7, 4)` gibt keine (Spalte, Symbol)-Wahl weniger als 328 Zeilen, aus `CA(5332; 6, 8, 4)` keine Wahl von 2 Spalten und 2 Symbolen weniger als 332. Tabellenarrays mit `v = 4`, `t ≥ 7` gibt es in `table/arrays` nicht.

## Ergebnis als Lücke

| | Wert | Belegart |
|---|---|---|
| Untergrenze | 285 | A3/M6 (Repo) |
| kleinstes verifiziertes `N` | **328** (Ausgang, nachgebaut, beide Verifier Exit 0) | dual verifiziert |
| Abstand | **43** | |
| `N ≤ 327` | kein Array gefunden | heuristische Suche erfolglos; sagt nichts über Existenz |

## Abweichungen

- Das 328er-Array liegt in ca-tools nicht als Datei vor. Ich habe es nach der Formel in `derived.csv` nachgebaut, ohne Abgleich mit einer fremden Datei.
- Die Kontrolle erreichte 199, nicht 198 (zulässig nach Gate 0, Punkt 2).
- b1c1–b1c3 vorzeitig beendet (nach 157–293 s statt 1500 s), b1c0 nach 545 s. Grund: alle vier zeigten dasselbe Bild (`unc = 6`), die Kerne gingen an Rauschen, Gewichte und den 340er-Ausgang.
- Das Log der Positivkontrolle (`pk200.log`) enthält nur die letzten 5 Zeilen der Standardausgabe (per `tail` gekürzt); die Stufe 199 ist dort nur über `pk200.err` (Streichfolge) und die Array-Datei belegt, ihre Dauer ist nicht protokolliert.
- Die CP-SAT-Fensterläufe der ersten Probe (60 s, `w = 24`, 3 Fenster UNKNOWN) und der erste `w = 12`-Lauf (10 Fenster) sind nicht als Log abgelegt, nur ihr Ergebnis im Sitzungsverlauf; gewertet ist der geloggte Wiederholungslauf `cp_w12`.
- Seeds und Iterationszahlen sind vollständig; mit Zeitgrenze ist ein abgebrochener Lauf nicht byte-genau wiederholbar (Stufen bis zur Grenze schon).

## Offene Punkte

- Die Nachoptimierung erreicht weder 327 noch 339. Ein Weg unter 328 braucht nach diesem Befund Struktur (Orbit- oder Gruppenansatz bei `t = 4, 5, 6` mit Vorhersage), nicht mehr lokale Suche.
- [`FERNZIEL.md`](../FERNZIEL.md) Zeile „Obergrenze, Tabelle“ nennt für `(4,6,4)` noch `d = 84` (340); mit 328 wäre es 72. Nicht geändert (nicht Teil des Auftrags).

## HANDOVER

```
branch: claude/nachopt-464 (Basis main @ 0ae3126)
commit: e65ed0d (Inhalt), danach nur dieser Block
target: CAN(4,6,4) < 328 (Lücke zu 285 messen)
live_record: 328 (ca-tools 9a4b533, ca_frame derived; Colbourn-Regel 340)
run_log_last3:
  ABNAHME-EXAKT-SDP2 | SDP-Zertifikate q=5/7/8 nachgerechnet | B
  LIT-RESTMENGE | Literatursuche M(Λ) | Literatur, ungeprüft
  NACHOPT-464 | 327 nicht erreicht (unc 6), 340→339 auch nicht | Heuristische Suche erfolglos
gate_status: verifiers 3/3 SHA OK, test_verifiers 23/23, diff verifiers/ leer; Gate 0 bestanden 10:34 (PK 200→199, #214: 198)
files: 18 neu + 39 Logs / 3 geaendert (STATUS.md, docs/ANSAETZE.md, docs/RUN_LOG.md) / geschuetzte Pfade: leer
deviations: b1c0-c3 vor Zeitgrenze beendet; PK-Log gekuerzt (tail); 2 CP-SAT-Proben ohne Log;
  328 nachgebaut (keine Datei in ca-tools); Budget Gate 0 14 min, Suche 76 min, gesamt 1 h 33 min von 3 h; Repro entfaellt
unverified: Einordnung "ohne volle Flaechen, Satz A greift nicht" (Lesart);
  "Wand der lokalen Suche bei ~340" (vier Eichlaeufe, ein Seed je N);
  CP-SAT INFEASIBLE je Fenster (Solver-Aussage, kein Zertifikat geprueft)
repro: python3 scripts/fernziel/nachopt464/derive328.py <ca-tools@9a4b533>/table/arrays/CA_1312_5_7_4.txt out.txt 0
  -> sha256 2a16c13d2d32b08af0ed0071c335db1607d84f08557d1a3378e52df33d25d079 (CA(328;4,6,4), beide Verifier Exit 0)
decision_question:
  A Parken: Formel -, Vorhersage -, Tabelle 328
  B Orbit-/Gruppensuche t=4: Formel N = |Orbits|-Summe, Vorhersage fehlt (Vorab-Pruefregel), Tabelle 328
  C Nachopt. t=5: CA(1311;5,7,4) gaebe floor(1311/4) = 327, Vorhersage fehlt, Tabelle 1312
```
