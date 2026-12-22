# Lean MDS `q = 9`, Stufe 5a: `t = 7`, Messpunkt K7.1 und Plan K7.2–K7.5 (Voraussetzung HP)

**Stand:** 22.12.2026, Claude (Opus). Auftrag „Claude Code (Opus 5.5, high) – Lean MDS q = 9, Stufe 5a (t = 7: Messpunkt K7.1 und Plan K7.2–K7.5, Voraussetzung HP)“.

**Grundlage:**
- [`LEAN_MDS_Q9_STUFE4B_OPUS.md`](LEAN_MDS_Q9_STUFE4B_OPUS.md) (§§3, 5, HANDOVER)
- [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md) (§§1.3, 2.4, 4, 5)
- die Kette [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md)
- der Datensatz `data/mds_q9`

**Lean-Teil:** keiner gebaut, kein PR in `combinatorics-lean` (§8.1). Stattdessen ein Messgerüst mit den Checkern von mds-q9 (Definitionen Wort für Wort übernommen) in [`scripts/fernziel/lean_mds_q9_stufe5a/`](../../scripts/fernziel/lean_mds_q9_stufe5a/), Branch `claude/dreamy-turing-maw5rd`.

## Ergebnis in Kürze

- **Zählschritt für `t = 7` trägt.** `radius_of_count` mit `n = 9`, `t = 5` verlangt höchstens `9⁶ − 9⁵ = 472 392` Kandidaten je `(9, 9⁵, 5)`-Klasse. Gezählt:
  - `n09k5-01`: 472 392, also genau die Grenze
  - `n09k5-02` und `n09k5-03`: je 0

  **K7.4 und K7.5 entfallen** (§2).
- **Kandidatensuche des Zählschritts** (`Cand16`, `s = 5`):
  - 7 389 873 Knoten (3 373 083 / 1 955 907 / 2 060 883).
  - Im Kernel **0,95–1,06 ms je Knoten**, aber nur mit Teilung nach **vier** Ziffern. Nach drei Ziffern braucht schon ein einzelner Ast-Satz 2,6 GiB, mit Mathlib-Import über 6 GiB.
  - Hochgerechnet 2,3–2,9 h lokale Modulzeit, rund 75–90 min CI, in 81 Modulen.
  - Mit Nebenklassenzählung für die beiden linearen Klassen bleibt nur `n09k5-03`: 39–49 min lokal (§2.3).
- **Messpunkt K7.1** (echte Suchbäume, `ecTo`-Segmente wie in K6.2, Kernelzeit per Profiler):

  | Checker | `EWmax5:6/-2` (17 010 Kand.) | `desarg/-6` (23 328 Kand.) | mit Mathlib-Faktor 1,2–1,35 |
  |---|---|---|---|
  | wie mds-q9 (`confMask`) | 5,2 ms je Knoten | 6,6 ms je Knoten | 6,2–8,9 ms |
  | **gepackte 4-Bit-Konfliktzähler** | **2,0 ms** | **2,3 ms** | **2,4–3,1 ms** |

  Speicher je Knoten unter 0,2 MB (gepackt unter 0,1 MB).
  - Das Abbruchkriterium des Bauplans (§5: über 5 ms je Knoten oder über 1 MB je Knoten) **reißt der heutige Checker, der gepackte nicht**.
  - Hochrechnung auf 1,32·10⁸ Knoten (mit Wurzel-Symmetrie): **gepackt 3,9–4,4 CPU-Tage**, heutiger Checker 10,8–12,1 CPU-Tage.
  - Ohne Symmetrie (5–8·10⁸ Knoten) gepackt 15–28 CPU-Tage (§3).
- **K7.2/K7.3 bilden Ketten** wie K6.2, sind aber größer (§4):
  - K7.2: Vereinigungen mit 122 567 Records (fast nur Ketten, 35 Verzweigungen), 21 Lösungen, Schichtbäume mit 123 488 Records.
  - K7.3: `n08k4-03` und `-06` erzwungen (52 488 Kandidaten = benötigt, reine Ketten); `n08k4-02` mit 104 976 Kandidaten ist unter der Wurzel eine reine Kette (2 Lösungen); 4 Schichtbäume mit zusammen 210 095 Records.
  - Kernel: K7.2 13,5 ms, K7.3 21,8 ms je Knoten. K7.3 braucht 2,05 GiB für ein Segment mit 300 Knoten, die Segmente müssen dort auf 150–200 Knoten schrumpfen.
- **Nebenbefund mit Folgen für das CI-Budget:**
  - Lean 4.35 elaboriert die `decide +kernel`-Sätze eines Moduls asynchron und hält ihren Speicher bis zum Modulende. Mit `set_option Elab.async false` sinkt der Spitzen-RSS eines Moduls mit 27 Ast-Sätzen von **4,06 auf 0,74 GiB**, bei gleicher CPU-Zeit (§1.3).
  - Die erzeugten Module von mds-q9 setzen die Option nicht. Mit ihr passen viel mehr Sätze in ein Modul. Das spart Importe (je rund 11 s und 3,2 GiB) und lohnt sich schon für K6.
- **Gesamtrechnung `t = 7`** (§5):
  - ohne K7.1: rund 5–9,5 h lokale Modulzeit, 2,5–4,3 h CI
  - K7.1: gepackt mit Symmetrie rund 43–48 Läuferstunden
  - Beides passt nicht in einen 90-min-Job.
- **Workflow-Vorschlag** (§6, nur Vorschlag, nichts geändert):
  - W1 sofort: `Elab.async false` im Erzeuger und `timeout-minutes` für mds-q9 anheben.
  - W2: Sharding mit Cache für `.lake/build`, Pilot an K6, dann `t = 7` ohne K7.1 in 4 Shards, K7.1 in rund 30 Shards (rund 4 h Wanduhr).
  - W3: Selbst-Runner nur als Rückfall.
- **Entscheidungsvorlage** in §7. Kurz: Zählschritt ja; K7.1 im Kernel **Go nur mit gepacktem Checker und Wurzel-Symmetrie**, sonst No-go.
- **Regeln:** THEOREMS, RUN_LOG, STATUS, FERNZIEL unverändert; Workflow unverändert; kein Lean-Paket, also keine CI nötig; nichts eingereicht. Messungen ohne `native_decide`, nur `decide +kernel`.

## 1. Messaufbau

### 1.1 Lean ohne Mathlib

- In dieser Umgebung war der Host des Mathlib-Caches (`cache.mathlib.org`) gesperrt. Mathlib aus dem Quelltext zu bauen hätte Stunden gekostet und die Messungen verfälscht.
- Ich habe deshalb ein eigenes Lean-Projekt angelegt: Lean 4.35.0 wie mds-q9, ohne Mathlib.
- `KDefs.lean` enthält die Checker-Definitionen von mds-q9 Wort für Wort: `dgt9`, `slotW`, `rbBits`, `ecChild`, `ecNode`, `ecTo`, `colMask`, `patMask`, `patOf`, `confMask`, `patOk`, `noHitM`, `dfsS`, `doneS`, `branch3`.
- Geprüft wird jeweils `… = true := by decide +kernel` über echten Daten:
  - Klassen aus `data/mds_q9`;
  - Kandidaten in der Suchreihenfolge von `dfsS`;
  - Suchbäume nach der Regel von `export.ec_np_rec`: erstes zulässiges, nicht getroffenes Muster mit den wenigsten verfügbaren Treffern, alle Treffer als Kinder.

### 1.2 Zeitmessung und Eichung

- **Kernelzeit:** Profiler (`set_option profiler true`, Zeile `type checking`) mit `Elab.async false`. Mit async zählt der Profiler überlappend doppelt: 37,5 s „type checking“ bei 9,4 s CPU-Zeit. Wo der Profiler fehlt, Wanduhr minus Basislauf (gleiche Datei ohne Sätze). Diese Differenz schwankt bei großen Literalen um mehrere Sekunden, daher habe ich alle tragenden Werte mit dem Profiler wiederholt.
- **Speicher:** Spitzen-RSS (`VmHWM`) des Lean-Prozesses. Der Mathlib-Import kostet in mds-q9 rund 3,2 GiB zusätzlich (STUFE4B §5); die 6-GiB-Grenze lässt also rund 2,8 GiB für die Rechnung.
- **Eichung gegen Stufe 4b (Mathlib):**
  - Ein K6.2-Segment, wörtlich aus `U1.lean`/`U1s0.lean` übernommen (300 Knoten): 6,03 s Kernel, also 20,1 ms je Knoten. Stufe 4b: rund 27 ms.
  - Neun `Cand16`-Ast-Sätze über `n09k4-01` (7 218 Knoten): 7,69 s, also 1,07 ms je Knoten. Stufe 4b: rund 1,3 ms.
  - **Faktor Mathlib/ohne: 1,2–1,35.** Alle Hochrechnungen auf „lokale Modulzeit“ unten enthalten ihn. Woher er kommt (Instanzen, Import, Messweise in 4b), ist nicht geklärt.
- **CI-Umrechnung** wie STUFE4B §5: rund 2,2 min lokale Modulzeit (einzeln) je CI-Minute auf dem 4-Kern-Läufer.

### 1.3 Asynchrone Elaboration

- Lean 4.35 elaboriert Sätze eines Moduls asynchron. Messbar wird das am Speicher: Die Kernelprüfungen liefen hier praktisch nacheinander (CPU-Zeit ≈ Wanduhr), aber ihr Speicher blieb bis zum Modulende stehen.

| Zählschritt `t = 7`, 27 Ast-Sätze mit 4 Ziffern (13 878 Knoten) | Wanduhr | CPU | Spitzen-RSS |
|---|---|---|---|
| Standard (async) | 18,4 s | 16,8 s | 4,06 GiB |
| `set_option Elab.async false` | 17,7 s | 17,1 s | **0,74 GiB** |

- Ohne async gibt jeder Satz seinen Speicher am Ende frei. 243 Ast-Sätze (124 902 Knoten) in einem Modul brauchten 1,15 GiB.
- `tools/gen_chain.py` setzt die Option bisher nicht. Möglicherweise war ein Teil der Teilungen „aus Speichergründen“ in Stufe 4b (3 Ziffern statt 2, `C<q>b0 … b2`) nur wegen dieses Haltens nötig. Teilungen gegen den Speicher *einer* Deklaration bleiben nötig. Geprüft habe ich das an K6 nicht.

## 2. Schritt 1: Zählschritt für `t = 7`

### 2.1 Bedingung

- `radius_of_count` (`Chain/Count.lean`) mit `n = 9`, `t = 5`: Ist `Y` ein `(10, 9⁶, 5)`-Code und hat jede Schicht `Y_a` höchstens `9⁶ − 9⁵` Kandidaten (Wörter mit höchstens 5 Übereinstimmungen mit allen Wörtern von `Y_a`), so hat jedes Wort einen Abstand `≤ 3` zu `Y`.
- Dann folgt kein `(11, 9⁷, 5)`-Code mit `no_code_of_radius` (`n = 10`, `t = 6`), wie in K4–K6.
- `Y_a` ist ein `(9, 9⁵, 5)`-Code, nach K7.3 äquivalent zu einem der drei Vertreter. Die Kandidatenzahl ist invariant (`card_candSet_equiv`).

### 2.2 Zählung (`count_nodes.py`, `export.cand_levels_np`)

| Klasse | Bezeichnung | `|Aut|` | Kandidaten | `≤ 472 392`? | Knoten der Suche (Ebenen ≥ 3) |
|---|---|---|---|---|---|
| `n09k5-01` | `t5cce80e9a6f3`, linear | 68 024 448 | **472 392** | ja, Gleichheit | 3 373 083 |
| `n09k5-02` | `t5c78bca9ec02`, linear | 34 012 224 | 0 | ja | 1 955 907 |
| `n09k5-03` | `t5c94850ae1a9`, nicht additiv | 7 558 272 | 0 | ja | 2 060 883 |

- Gleich mit MDS_Q9_T7 §3: 472 392, 0, 0; `indep_final.py` bestätigt die 472 392.
- Gegenprobe der Zählweise: Für `n09k4-01 … 03` ergibt dasselbe Skript 584 658 / 427 194 / 485 514 Knoten, genau die Werte von STUFE4B §4.
- **Folge:** K7.4 (`(9, 9⁵, 5) → (10, 9⁶, 5)`, 3,97·10⁷ Muster) und K7.5 (Radius `PRS(10,6)_9`) werden nicht gebraucht. Der Pilot-Satz `prs_10_6_radius_le_three` bleibt als Kontrolle.

### 2.3 Kernel

Die Zählerzahl ist jetzt `|R| = 59 049` statt 6 561. Jedes gepackte Zählerwort hat 236 196 Bit, neunmal so viel wie bei `t = 6`.

| Messung (`n09k5-01`) | Knoten | Kernel | je Knoten | Spitzen-RSS (ohne Mathlib) |
|---|---|---|---|---|
| 1 Ast-Satz `branch3` (3 Ziffern), async | 4 627 | rund 5,6 s | 1,2 ms | **2,64 GiB** |
| 81 Ast-Sätze `branch3` (`v = 0`), ohne async | 374 787 | 462,9 s (Wanduhr) | 1,23 ms | 3,72 GiB |
| 27 Ast-Sätze mit 4 Ziffern, ohne async | 13 878 | 13,2 s | **0,95 ms** | 0,75 GiB |
| 243 Ast-Sätze mit 4 Ziffern, ohne async (unter Last) | 124 902 | 133 s | 1,06 ms | 1,15 GiB |
| Tabellenmodul (81 Zeilen, `TOP`, `S0`; 4,6 MB hex) | – | 217 s Build | – | – |

- **Drei Ziffern reichen nicht:** Ein einzelner Satz (4 627 Knoten, 648 Blätter) braucht ohne Mathlib schon 2,6 GiB, mit Import rund 5,8 GiB. Mit **vier Ziffern** (6 561 Sätze je Klasse, rund 514 Knoten je Satz) bleibt es unter 0,3 GiB je Satz. Die Aussage `cand16_3` braucht dafür eine Variante `cand16_4`, die genauso bewiesen wird.
- **Hochrechnung (alle drei Klassen per Suche):** 7 389 873 Knoten × 0,95–1,06 ms = 1,95–2,18 h ohne Mathlib, also **2,3–2,9 h lokale Modulzeit** und rund 65–80 min CI. Dazu kommen die Tabellen.
- **Module:** 243 Sätze je Modul (rund 125 000 Knoten bei `n09k5-01`, 2,6–3 min lokal, RSS rund 1,2 + 3,2 GiB). Das ergibt 27 Module je Klasse, **81 Module**, dazu 3 Tabellenmodule.
- **Tabellen** (nicht gemessen, zu bauen in 5b):
  - Die Prüfung `tab16` gegen die Wortliste kostet in der heutigen Form (rekursiv, Wort für Wort) quadratisch in `|R|`.
  - Für 59 049 Wörter sollte sie über `tab16_append` als balancierter Baum laufen, also `O(|R| log |R|)`.
  - Geschätzt einige Minuten je Klasse. Die Elaboration der 4,6-MB-Literale allein kostete 217 s.
- **Variante mit Nebenklassen** (nicht gebaut):
  - `n09k5-01` und `-02` sind `GF(9)`-linear. Für einen linearen `[9, 5, 5]_9`-Code `C` ist die Kandidatenmenge die Vereinigung der Nebenklassen mit Mindestgewicht `≥ 4`. Also gilt `|Kand.| = 9⁵ · #{Syndrome, die kein Fehler vom Gewicht ≤ 3 erreicht}`.
  - Für `n09k5-01` sind das 8 von 6 561 Syndromen, für `n09k5-02` keins. Rund 46 000 Fehlervektoren reichen; der Radius-Checker (`Radius/Checker.lean`) macht schon fast dasselbe.
  - Nötig wären ein Linearitätsbeleg der Vertreter (Erzeugermatrix, 59 049 Wörter) und ein Zähllemma.
  - Dann bleibt die Suche nur für `n09k5-03`: 2 060 883 Knoten, 39–49 min lokal, 27 Module.

## 3. Schritt 2: Messpunkt K7.1

### 3.1 Gemessene Bäume

`mk_seg.py` / `mk_segp.py`:
- Kandidaten der Spezies (`s = 2`), Spaltenmasken, Masken von `X` (81 Wörter), alle 20 Dreiermengen als `Ts`;
- der Suchbaum ab der Wurzel bzw. ab Record 3 000;
- je Segment ein Satz `ecTo H cf ok fin st cs = true` (300 Records, Anfangs- und Endstapel als Literal).

Die Spezies:
- `EWmax5:6/-2` (`n06k2-02`): 17 010 Kandidaten, 6 Lösungen, mit Symmetrie 96 643 DLX-Knoten.
- `desarg:0:81-82-83/-6` (`n06k2-01`): 23 328 Kandidaten, die teuerste Spezies, 3,98·10⁷ Knoten mit Symmetrie.

Ein DLX-Knoten von `dlx3.c` (Aufruf von `search`) entspricht hier einem Record bzw. einem Kind (1 200 Records, 1 212–1 243 Kinder).

| Spezies, Teilbaum | Checker | Kinder | Kernel | je Knoten | Spitzen-RSS (Basis) |
|---|---|---|---|---|---|
| `EWmax5:6/-2`, ab Wurzel | wie mds-q9 | 1 243 | 6,51 s | **5,2 ms** | 0,84 (0,60) GiB |
| dto. | gepackt | 1 243 | 2,54 s | **2,0 ms** | 0,69 (0,62) GiB |
| `desarg/-6`, Records 3 000–4 199 | wie mds-q9 | 1 212 | 7,94 s | **6,6 ms** | 0,92 (0,61) GiB |
| dto. | gepackt | 1 212 | 2,82 s | **2,3 ms** | 0,73 GiB |

**„Gepackt“** heißt:
- Ecke `v` ↔ Bit `4v + 3`.
- Die Konfliktmaske ist `(OFF + Σ_j T4[j][u_j]) &&& EIGHTS` (6 Additionen gepackter Übereinstimmungszähler, `OFF = 5` je Feld), statt `confMask` mit 20 Mustern zu je 3 UND und 20 ODER.
- Spalten- und Zustandsmasken liegen in derselben 4-Bit-Darstellung, `ecTo` selbst ist unverändert.

Allein gemessen kostet die Konfliktmaske 6,1 ms (`confMask`) bzw. 0,67 ms (gepackt) je Ecke. Im ganzen Segment ist der Gewinn kleiner (Faktor 2,6–2,9), weil die übrigen Operationen auf viermal so langen Zahlen laufen.

### 3.2 Hochrechnung

Die Knotenzahlen je Spezies stammen aus dem symmetrischen Lauf (`mds_q9_t7/output.txt`): zusammen 131 641 465, davon `desarg/-6` 39 802 102 (30 %, 8 Wurzelvertreter, der größte 6,2·10⁶). Der nach Knoten gewichtete Mittelwert der Kandidatenzahl ist 20 129. Ich interpoliere die Kosten je Knoten linear in der Kandidatenzahl: gepackt 2,15 ms, heutiger Checker 5,9 ms (ohne Mathlib).

| Variante | Knoten | ohne Mathlib | lokale Modulzeit (× 1,2–1,35) | CI-Läuferstunden (÷ 2,2) |
|---|---|---|---|---|
| heutiger Checker, mit Symmetrie | 1,32·10⁸ | 215 h | 258–291 h = **10,8–12,1 CPU-Tage** | 117–132 h |
| **gepackt, mit Symmetrie** | 1,32·10⁸ | 79 h | 94–106 h = **3,9–4,4 CPU-Tage** | **43–48 h** |
| gepackt, ohne Symmetrie | 5,0–8,3·10⁸ | 300–495 h | 15–28 CPU-Tage | 160–300 h |

- „Ohne Symmetrie“: Knuth-Schätzung 3,6·10⁸, gemessen lagen volle Suchen 1,4–2,3-mal darüber (MDS_Q9_T7 §6). Beispiel `hall:90:81-82-84/-1`: 14 122 633 Knoten ohne, 1 980 361 mit Symmetrie.
- **Abbruchkriterium** (Bauplan §5):
  - Zeit: heutiger Checker 6,2–8,9 ms über 5 ms, **reißt**; gepackt 2,4–3,1 ms, **hält**.
  - Speicher: 0,24 GiB für 1 243 Knoten, also rund 0,2 MB je Knoten (gepackt unter 0,1 MB), **hält** die 1-MB-Grenze.
- Die Bauplan-Schätzung von 11–37 CPU-Stunden (0,3–1 ms je Knoten) war zu niedrig. Der gemessene Wert ist gepackt rund 2,5–9-mal so hoch.

### 3.3 Was K7.1 im Kernel zusätzlich braucht

1. **Gepackter Cover-Checker in Lean:**
   - `ecTo` bleibt; neu sind die Abbildung Ecke ↔ Bit `4v + 3` in `union_solsC` und ein `hconf`-Beweis für die gepackte Konfliktmaske (wie `pack16_land` in `Cand16.lean`: Feld = Übereinstimmungen + `8 − k`, Bit 3 genau bei `≥ k`).
   - Geschätzt eine Sitzung.
2. **Wurzel-Symmetrie:**
   - Erzeuger von `Aut(X)` als im Kernel geprüfte Automorphismen; Bahnen von `Stab(c₀)` auf den Zeilen durch die Wurzelspalte.
   - Ein Lemma: Jede Lösung ist Bild einer Lösung mit Wurzelzeile aus der Vertreterliste. Die Aussage von K7.1 wird damit „äquivalent zu einem der 6 Vertreter“ statt „gleich einer gelisteten Lösung“; das reicht für die Kette.
   - Geschätzt 1–2 Sitzungen.
3. **Erzeugung beim Build:**
   - 1,32·10⁸ Records und rund 6·10⁴ Segmentanfänge. Als Literal wären das Gigabyte, und schon die Elaboration großer Literale ist teuer: 10–170 s je Segmentdatei, 217 s für 4,6 MB Tabellen, über 20 min für 15 MB.
   - Vorschlag: Zustände als Pfad (Liste der gewählten Ecken; der Kernel rechnet `(S, A)` nach, rund 50 Konfliktmasken je Segment). Records nur als Musternummer; die Treffer liest der Checker aus einer Tabelle Muster → Ecken, die beim Build erzeugt und im Kernel geprüft wird.
   - Ein C-Erzeuger (Grundlage `dlx3.c`) schreibt die Module je Shard. Geschätzt rund 2 Byte je Knoten, 3–4 CPU-Stunden.
4. **Segmentgröße:** gepackt unter 0,1 MB je Knoten, also Segmente zu rund 2 000 Knoten (unter 0,2 GiB je Satz) und Module mit rund 60 Segmenten (5 min lokal). Das ergibt rund 1 100 Module.

Pilot für 5b-2: `EWmax5:6/-2`, 96 643 Knoten mit Symmetrie, gepackt rund 3–4 min Kernel.

LP/Farkas (Bauplan §2.4, „ohne Zeitgrenze“) war nicht Teil dieses Auftrags und ist nicht gerechnet.

## 4. Schritt 3: K7.2 und K7.3

`k7chain.py` zählt Kandidaten, Vereinigungsbaum und je Lösung den Schichtbaum (`ec_np_rec`, Regel wie der Exporter von K6.2). Segmente nach der Regel von STUFE4B §3.2: ein Segment folgt einzigen Kindern und endet nach 300 Records, an einer Verzweigung oder an einem toten Ast. Klassen der Fortsetzungen habe ich nicht bestimmt (pynauty fehlte); für die Kosten zählen sie nicht. Rohdaten: `results/k72.jsonl`, `results/k73.jsonl`.

### 4.1 K7.2: `(7, 9³, 5) → (8, 9⁴, 5)` (benötigt: 5 832 Wörter, 204 120 offene Muster)

| Klasse | Kandidaten | Records Vereinigung | Verzweigungen | tot | Segmente | Lösungen | Records Schichtbäume |
|---|---|---|---|---|---|---|---|
| `n07k3-01` | 46 656 | 46 758 | 30 (Wurzel: 8) | 29 | 211 | 8 | 8 × 5 866–5 903 |
| `n07k3-02` | 29 160 | 29 158 | 3 (Wurzel: 5) | 2 | 101 | 5 | 5 × 5 879–5 894 |
| `n07k3-03` | 0 | – | – | – | – | – | – |
| `n07k3-04` | 34 992 | 34 987 | 1 (Wurzel: 6) | 0 | 118 | 6 | 6 × 5 866–5 890 |
| `n07k3-05` | 13 608 | 11 663 | 1 (Wurzel: 2) | 0 | 40 | 2 | 2 × 5 879–5 884 |
| `n07k3-06` | 6 480 | 1 (Muster ohne Kandidat) | 0 | 1 | 1 | 0 | – |
| **Summe** | | **122 567** | | | **471** | **21** | **123 488** (1 084 Segmente) |

- **Ketten:** Unter der Wurzel bis auf 35 Verzweigungen. Erzwungen ist K7.2 im Sinne „Kandidaten = benötigt“ nur bei keiner Klasse; der Kettenschnitt von K6.2 trägt aber ohne Änderung.
- Kandidatensuche (`CandS`, `s = 3`, 729 Wörter): zusammen 553 554 Knoten.
- **Kernel** (Vereinigung `n07k3-01`, 46 656 Bit, 35 Konfliktmuster): 8,07 s für 600 Knoten, also **13,5 ms**, Spitze 1,30 GiB für 2 Segmente.
- **Hochrechnung** (lokal, mit Faktor):
  - Vereinigungen 0,4–0,6 h (Kosten nach Kandidatenzahl skaliert)
  - Schichtbäume 0,2–0,5 h (5 832 Bit, nicht gemessen)
  - Kandidaten rund 0,2 h, Iso rund 0,35 h
  - **zusammen 1,2–1,7 h**

### 4.2 K7.3: `(8, 9⁴, 5) → (9, 9⁵, 5)` (benötigt: 52 488 Wörter, 2 939 328 offene Muster)

| Klasse | Kandidaten | Vereinigung | Segmente | Lösungen | Records Schichtbäume |
|---|---|---|---|---|---|
| `n08k4-01`, `-04`, `-05` | 0 | – | – | – | – |
| `n08k4-02` | **104 976** | 104 975 Records, Wurzel 2 Kinder, darunter **reine Kette** | 351 | 2 | 2 × 52 522 |
| `n08k4-03` | 52 488 = benötigt | **erzwungen**, Kette ohne Verzweigung (52 488) | 175 | 1 | 52 522 |
| `n08k4-06` | 52 488 = benötigt | **erzwungen**, Kette ohne Verzweigung (52 488) | 175 | 1 | 52 529 |
| **Summe** | | 209 951 | 701 | 4 | **210 095** (807 Segmente) |

- **Erzwungene Fälle ohne Suche:** Ist `|L| = benötigt` und `U ⊆ L` mit `|U| = benötigt`, so ist `U = L`. Das ist ein kurzes `Finset`-Lemma; es spart 2 × 52 488 Knoten.
- Kandidatensuche (`Cand16`, `s = 4`, 6 561 Wörter, Zählerbreite wie bei K6): 2 254 068 Knoten, also 0,8–0,9 h lokal.
- **Kernel** (Vereinigung `n08k4-02`, 104 976 Bit, 56 Konfliktmuster):
  - 6,53 s für 300 Knoten, also **21,8 ms**.
  - Spitze **2,05 GiB für ein Segment** (rund 5 MB je Knoten). Mit Mathlib: Segmente zu 150–200 Knoten, sonst über 6 GiB.
  - Die gepackte Variante war nicht messbar: Ihr Datenmodul (15 MB Literale) war nach über 20 min Elaboration nicht fertig.
- **Hochrechnung** (lokal, mit Faktor):
  - Kandidaten: 0,8–0,9 h
  - Vereinigung `n08k4-02`: 0,8–0,9 h
  - Schichtbäume (52 488 Bit, 70 Konfliktmuster, nicht gemessen; geschätzt 15–30 ms je Knoten): 1,0–2,4 h
  - Iso (4 × 59 049 Wörter): rund 0,7 h
  - **zusammen 3,3–4,9 h**. Gepackt vermutlich die Hälfte (nicht gemessen).

## 5. Gesamtrechnung `t = 7` (lokale Modulzeit mit Mathlib-Faktor)

| Teil | Variante | lokal | CI (÷ 2,2) | Module (Richtwert) |
|---|---|---|---|---|
| Zählschritt | Suche, 3 Klassen, 4 Ziffern | 2,3–2,9 h | 65–80 min | 81 + 3 Tabellen |
| Zählschritt | Nebenklassen + Suche `n09k5-03` | 0,7–0,9 h | 20–25 min | 27 + 3 |
| K7.2 | ungepackt | 1,2–1,7 h | 35–45 min | rund 60 |
| K7.3 | ungepackt, erzwungene per Lemma | 3,3–4,9 h | 90–135 min | rund 80 |
| **ohne K7.1** | | **rund 5–9,5 h** | **rund 2,5–4,3 h** | |
| K7.1 | gepackt, Symmetrie | 94–106 h | 43–48 Läuferstunden | rund 1 100 |
| K7.1 | heutiger Checker, Symmetrie | 258–291 h | 117–132 Läuferstunden | – |

Dazu kommt der bestehende Build: 87 min im Lauf `51052746247`. Er sinkt vermutlich mit `Elab.async false` und größeren Modulen (nicht gemessen).

## 6. Schritt 4: Workflow-Vorschlag (nur Vorschlag; der Workflow ist unverändert)

Rahmen: `Justus42/combinatorics-lean` ist **öffentlich**. GitHub-Läufer (4 vCPU, 16 GB) kosten dort keine Minuten. Grenzen:
- 6 h je Job, 20 gleichzeitige Jobs (Free-Plan), 256 Jobs je Matrix;
- Cache 10 GB je Repo, Einträge verfallen nach 7 Tagen ohne Zugriff.

Die 90 min sind die eigene Einstellung `timeout-minutes: 90` in `.github/workflows/lean.yml`. Diese Werte stammen aus der GitHub-Dokumentation und sind hier nicht nachgeprüft.

### W1: sofort, klein

1. `tools/gen_chain.py` schreibt `set_option Elab.async false` in jedes Zertifikatsmodul (Code in `combinatorics-lean`, kein Workflow). Gemessen: RSS 4,06 → 0,74 GiB bei gleicher CPU-Zeit. Danach dürfen die Module größer werden (weniger Importe).
2. `timeout-minutes` für mds-q9 von 90 auf 240 (Höchstwert für GitHub-Läufer: 360). Das deckt K6 (87 min) und einen Teil von `t = 7` ohne K7.1.
- **Risiko:** Ein Lauf dauert bis 4 h, jeder Wiederholungslauf ebenso.

### W2: Sharding mit Cache für `.lake/build` (für 5b-1 und 5b-2)

Eigener Workflow `lean-mds-q9.yml`, auch manuell:

| Job | Inhalt | Zeit |
|---|---|---|
| `prep` | Gates (Quellregeln, Aussagen, Zertifikate byte-genau, `native_decide`); `lake exe cache get`; `lake build` ohne `MdsQ9.Cert.*`; `tools/shards.py` schreibt die Shard-Liste (Module nach geschätzten Kosten); `actions/cache` save von `.lake/build`, Schlüssel = Hash der Nicht-Zertifikat-Quellen | 10–15 min |
| `shard` (Matrix) | Cache von `prep` laden; Zertifikate des Shards erzeugen (`gen_chain.py --shard i`, bei K7.1 der C-Erzeuger); `lake build <Module des Shards>`; `.olean/.ilean/.trace/.hash` der Shard-Module als Artefakt hochladen; eigener `actions/cache` je Shard (Schlüssel: Hash der Shard-Quellen + `prep`-Schlüssel), damit unveränderte Shards nichts rechnen | je ≤ 150 min |
| `final` | alle Artefakte nach `.lake/build`; `lake build --no-build` muss ohne Neubau durchgehen (Beleg, dass alle Shards zu den Quellen passen); dann `lake build` für `Chain/T7`, `Solution`, `Additional`, `Checks`; Axiom- und Sorry-Gate, `build.txt` | 15–25 min |

**Aufteilung:**
- **K6 als Pilot:** `prep` + 2 Shards (`Cert/K4`–`K6` mit K6.1; `Cert/K62`) + `final`. Er zeigt, ob Lake die Artefakte anderer Jobs ohne Neubau annimmt, bevor `t = 7` daran hängt.
- **5b-1** (Zählschritt, K7.2, K7.3): 4 Shards zu je 40–70 min (Zählschritt 2 Shards, K7.2 1 Shard, K7.3 1–2 Shards). Wanduhr mit `prep` und `final` rund 1,5–2 h.
- **5b-2** (K7.1, gepackt, Symmetrie): rund 30 Shards zu je rund 1,5 h (Spezies und bei `desarg/-6` Teilbäume ab Wurzelvertreter; jedes Segment ist eine unabhängige Einheit). Wegen 20 gleichzeitiger Jobs 2 Wellen, **Wanduhr rund 3,5–4 h** je voller Lauf.

**Risiken:**
1. **Lake-Spuren:** Nimmt Lake die Artefakte nicht an (andere Pfade, andere Hashes), baut `final` alles neu und läuft in die Zeitgrenze. Deshalb erst der Pilot an K6 und `--no-build` als harte Prüfung.
2. **Speicherplatz:** Die Oleans von K7.1 enthalten die Records. Bei rund 2 Byte je Knoten Quelle schätze ich mehrere GB Oleans (nicht gemessen). Der Cache mit 10 GB reicht dann nicht sicher; nach 7 Tagen ohne Zugriff verfällt er. Folge: Ein voller Neulauf von K7.1 kostet wieder rund 4 h Wanduhr.
3. **Kaskade:** Jede Änderung an `Chain/Cover.lean`, `Closed.lean` oder an einem Import von K7.1 ändert die Hashes aller K7.1-Module, dann folgt ein voller Neulauf. Die Checker müssen vor 5b-2 stabil sein.
4. **Streuung der Läufer:** Die Hochrechnungen haben Faktor 1,5–2 Unsicherheit, daher Shards mit 50 % Reserve zur Zeitgrenze.
5. **Erzeuger beim Build:** Laufzeit (K7.1 rund 3–4 CPU-Stunden verteilt) und Determinismus (SHA-256 der erzeugten Module im Manifest).
6. **Palomar:** Eine spätere Prüfung muss dieselbe Rechnung wiederholen (rund 4 CPU-Tage). Ob Palomar das annimmt, ist offen (Bauplan §6.4).

### W3: Selbst-Runner (Rückfall)

- Eine Maschine mit 32 Kernen und mindestens 192 GB RAM: 32 parallele Module zu ≤ 6 GiB. Darauf rechnet K7.1 (gepackt) in rund 4–5 h Wanduhr; der Rest von `t = 7` passt in einen Lauf.
- **Risiken:**
  - Selbst-Runner an einem öffentlichen Repo führen Code fremder Forks aus, wenn ein Workflow auf Pull-Requests reagiert. Hier ist der Workflow nur manuell; trotzdem den Runner nur für `workflow_dispatch` und eigene Branches zulassen.
  - Wartung, Kosten.
  - Die Läufe sind nicht auf der öffentlichen GitHub-Infrastruktur nachvollziehbar.

**Empfehlung:** W1 jetzt; W2 mit dem K6-Piloten vor 5b-1; W3 nur, wenn W2 für K7.1 über rund 8 h Wanduhr braucht oder der Cache nicht hält.

## 7. Entscheidungsvorlage

| # | Frage | Empfehlung | Grundlage |
|---|---|---|---|
| E1 | Zählschritt statt K7.4/K7.5? | **Ja.** Bedingung gemessen erfüllt (472 392 / 0 / 0). | §2.2 |
| E2 | Zählschritt per Suche oder mit Nebenklassen? | Zuerst **Suche** für alle drei Klassen (keine neue Mathematik, 81 Module, 65–80 min CI). Nebenklassen nur, wenn das CI-Budget drückt. | §2.3 |
| E3 | K7.1 im Kernel? | **Go nur mit gepacktem Checker und Wurzel-Symmetrie** (2,4–3,1 ms je Knoten, 3,9–4,4 CPU-Tage). Mit dem heutigen Checker reißt K7.1 das Abbruchkriterium (6,2–8,9 ms); ohne Symmetrie 15–28 CPU-Tage: No-go. | §3 |
| E4 | `Elab.async false` in den Zertifikatsmodulen? | **Ja**, auch rückwirkend für K4–K6 (Erzeuger), mit grüner CI. | §1.3 |
| E5 | Workflow? | W1 jetzt; W2 mit Pilot an K6; W3 als Rückfall. | §6 |
| E6 | Reihenfolge? | **5b-1:** gepackter Checker mit Beweis, `cand16_4`, Zählschritt `t = 7`, K7.2, K7.3 (mit W1/W2). **5b-2:** Wurzel-Symmetrie, C-Erzeuger, Pilot `EWmax5:6/-2`, dann K7.1 in Shards. Die Basen B5–B8 aus H4 und HP ⇒ H4 laufen unabhängig davon. | §§3–6 |

## 8. Abweichungen und offene Punkte

1. **Kein Lean-Paket gebaut.** Mathlib war hier nicht ladbar (Cache-Host gesperrt). Die Messungen laufen in einem Projekt ohne Mathlib mit denselben Checker-Definitionen; den Faktor zu Mathlib habe ich an zwei Stufe-4b-Messungen geeicht (1,2–1,35). Neue Sätze (`cand16_4`, gepackter Checker) gibt es daher nur als Plan. Weil kein Paket entstand, gab es auch keine CI.
2. **„Knoten“ bei K7.1:** Die Hochrechnung nimmt die Knotenzahl von `dlx3` (Spaltenwahl: kleinste Größe, erste Spalte dieser Größe). Der Lean-Checker wählt das erste Muster mit den wenigsten Treffern in Musterreihenfolge. Die Bäume sind gleich groß zu erwarten, aber nicht identisch; nicht nachgezählt (die volle Suche mit Symmetrie dauerte 4083 s Wanduhr).
3. **Nicht gemessen:** gepackter K7.3-Checker (Datenmodul zu groß); Schichtbäume K7.2/K7.3 im Kernel (geschätzt aus K6.2 und K7.3); Tabellenprüfung für 59 049 Wörter; Iso-Prüfungen von `t = 7`; Wirkung von `Elab.async false` auf die CI-Zeit von K6.
4. **Bauplan-Stufe 5a** nannte zusätzlich LP/Farkas ohne Zeitgrenze; das war nicht Teil dieses Auftrags und ist offen.
5. Die Messungen K7.1 ab Record 3 000 bzw. ab der Wurzel sind Stichproben (je rund 1 200 Knoten). Ab der Wurzel sind die Knoten teurer (erstes Segment 6,4 ms, viertes 3,4 ms ungepackt), weil `A` dort voller ist.

## 9. KI-Transparenz (RULES §8)

Messungen, Erzeuger, Messgerüst und Bericht stammen von Claude (Opus-Sitzung, Claude Code). Die gepackte Konfliktdarstellung für `ecTo`, die Teilung nach vier Ziffern, die Nebenklassen-Variante des Zählschritts und der Befund zu `Elab.async` sind Vorschläge dieser Sitzung. Am Lean-Projekt `mds-q9` und an `formalization.yaml` ist nichts geändert.

## 10. Reproduktion

```text
scripts/fernziel/lean_mds_q9_stufe5a/README.md
python3 count_nodes.py                 # Schritt 1 (rund 1,5 min)
python3 k7chain.py 2 / 3               # K7.2 (rund 1 min), K7.3 (rund 35 min); results/k72.jsonl, k73.jsonl
kmeas/: mk_tables.py, mk_branch.py, mk_seg.py, mk_segp.py, mk_calib.py; meas.sh; Lean 4.35.0 ohne Mathlib
results/messungen.txt                  # alle Rohwerte
```

Hardware: Cloud-Container, 4 Threads Intel Xeon 2,1 GHz, 15 GiB; Lean 4.35.0; numpy. Rechenzeit des Auftrags rund 2,5 h Wanduhr, davon rund 1,5 h Kernelmessungen und Analyse im Hintergrund.

## Folgeauftrag (Stufe 5b-1)

> **Claude Code (Opus, high) – Lean MDS q = 9, Stufe 5b-1 (`t = 7` ohne K7.1: Zählschritt, K7.2, K7.3, gepackter Checker; Voraussetzung HP)**
>
> **Grundlage:**
> - `docs/fernziel/LEAN_MDS_Q9_STUFE5A_OPUS.md` (§§2–7, HANDOVER)
> - `LEAN_MDS_Q9_STUFE4B_OPUS.md` §3
> - `scripts/fernziel/lean_mds_q9_stufe5a/`
>
> **Vorher:** Justus entscheidet E3–E5 (mindestens W1).
>
> **Schritte:**
> 1. `gen_chain.py`: `set_option Elab.async false` in allen Zertifikatsmodulen; CI-Zeit und RSS von K6 vorher/nachher.
> 2. Gepackter Cover-Checker (Ecke ↔ Bit `4v + 3`, Konfliktmaske über 4-Bit-Zähler) mit Beweis (`union_solsC`-Variante); an K6.2 gegen den heutigen Checker messen.
> 3. `cand16_4` (Teilung nach vier Ziffern) und Zählschritt `t = 7`: Radius `≤ 3` jedes `(10, 9⁶, 5)`-Codes unter K7.3, mit den Kandidatenzahlen 472 392 / 0 / 0; Tabellenprüfung als balancierter Baum.
> 4. K7.2 und K7.3 als Kette wie K6.2; erzwungene Fälle (`n08k4-03`, `-06`) über `|L| = benötigt`; Segmente ≤ 200 Knoten bei K7.3.
> 5. Satz „kein `(11, 9⁷, 5)`-Code“, solange K7.1 fehlt mit der Klassifikation der `(7, 9³, 5)`-Codes (6 Vertreter) als ausgeschriebener Hypothese im Aussagetext, wie B5 bei K6.
>
> **Regeln:** wie Stufe 4 (kein `sorry` außer pending, kein `native_decide`, nur `propext`/`Classical.choice`/`Quot.sound`, ≤ 6 GiB RSS je Modul, KI-Transparenz in `formalization.yaml`, nichts einreichen). Jedes Paket endet mit grüner CI.
>
> **Lieferung:** PR in combinatorics-lean, Bericht `docs/fernziel/LEAN_MDS_Q9_STUFE5B1_OPUS.md`.

## HANDOVER

```text
branch: claude/dreamy-turing-maw5rd (covering-arrays-theory); combinatorics-lean unverändert (kein Lean-Paket)
commit: siehe PR (Bericht + scripts/fernziel/lean_mds_q9_stufe5a/)
target: mds-q9 Stufe 5a: t = 7, Zählschritt prüfen, Messpunkt K7.1, K7.2/K7.3, Workflow-Vorschlag
ergebnis: Zählschritt trägt (472 392 / 0 / 0 <= 472 392), K7.4/K7.5 entfallen; Suche 7 389 873 Knoten, 0,95-1,06 ms (4 Ziffern)
ergebnis: K7.1 Kernel 5,2-6,6 ms/Knoten (heute), 2,0-2,3 ms gepackt (ohne Mathlib; Faktor 1,2-1,35); 1,32e8 Knoten -> 3,9-4,4 CPU-Tage gepackt
ergebnis: K7.2 122 567 + 123 488 Records, K7.3 209 951 + 210 095 Records, beide Ketten; 13,5 / 21,8 ms je Knoten
ergebnis: Elab.async false: RSS 4,06 -> 0,74 GiB bei gleicher CPU-Zeit
live_record: kein Palomar-Eintrag (nichts eingereicht)
run_log_last3: (unverändert, Auftrag) 2026-12-22 P11-RANGROUTE | 2026-12-22 LEAN-MDS-Q9-K6.1 | 2026-12-22 P11-NEUER-HEBEL
gate_status: kein Lean-Paket, keine CI; verifiers/ unverändert
files: neu docs/fernziel/LEAN_MDS_Q9_STUFE5A_OPUS.md, scripts/fernziel/lean_mds_q9_stufe5a/ (README, count_nodes.py, k7chain.py, kmeas/, results/)
files: geändert keine; geschützte Pfade: leer; Workflow unverändert
deviations: Messung ohne Mathlib (Cache-Host gesperrt), geeicht an Stufe 4b; kein Lean-Paket; gepackter K7.3 nicht gemessen; LP/Farkas nicht gerechnet
unverified: Mathlib-Faktor 1,2-1,35 (zwei Eichpunkte); Gleichheit der Knotenzahlen dlx3 vs. Lean-Regel; Schichtbäume und Iso von t = 7 im Kernel; Lake-Artefakte über Jobs
repro: cd scripts/fernziel/lean_mds_q9_stufe5a && python3 count_nodes.py && python3 k7chain.py 2 && python3 k7chain.py 3; kmeas/ siehe README
decision_question: E3 K7.1 im Kernel nur mit gepacktem Checker + Wurzel-Symmetrie (sonst No-go)?
decision_question: E5 Workflow: W1 (Elab.async false, timeout 240) jetzt, W2 Sharding mit Pilot an K6, W3 Selbst-Runner als Rückfall?
```
