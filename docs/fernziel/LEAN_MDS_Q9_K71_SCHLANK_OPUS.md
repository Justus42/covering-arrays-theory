# Lean MDS `q = 9`, `t = 7`: K7.1 schlank (Streifenroute), Palomar-Budget als Ziel

**Stand:** 22.12.2026, Claude (Opus). Auftrag „Claude Code (Opus 5.5, high) – Lean MDS q = 9, t = 7: K7.1 schlank machen (Streifenroute), mit Palomar-Budget als Ziel“.

**Grundlage:**
- [`MDS_Q9_STREIFEN_DOT.md`](MDS_Q9_STREIFEN_DOT.md) und Nachtrag 164 in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md)
- [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md), `scripts/fernziel/mds_q9_t7/output.txt` (Knoten je Spezies)
- [`LEAN_MDS_Q9_STUFE5A_OPUS.md`](LEAN_MDS_Q9_STUFE5A_OPUS.md) (Eichung, §§3, 5), [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md)
- [`K71_FARKAS_OPUS.md`](K71_FARKAS_OPUS.md), Datensatz `data/mds_q9`

**Code:** [`scripts/fernziel/lean_mds_q9_k71_schlank/`](../../scripts/fernziel/lean_mds_q9_k71_schlank/) (`run_all.sh`, `output.txt`, `SHA256SUMS`, `README.md`). Dots Programme `stripe.cpp`, `data.py` aus `scripts/fernziel/streifen_q9_dot/` sind unverändert benutzt.

**Regeln:** THEOREMS, RUN_LOG, STATUS, FERNZIEL und `verifiers/` sind unverändert. Kein Lean-Bau in `combinatorics-lean`; die Kernelmessung lief in einem Messprojekt ohne Mathlib (Checker `ecTo` aus Stufe 5a, Wort für Wort). Nichts eingereicht.

## Ergebnis in Kürze

1. **Schritt 2 trägt (Rechnung, zwei Programme).** Hat ein `(7, 9³, 5)`-Code eine Verkürzung vom Typ `n06k2-01` und sind alle 9 Verkürzungen an einer weiteren Koordinate ebenfalls vom Typ `n06k2-01`, so ist er äquivalent zu **`n07k3-01`** (linear, `|Aut| = 244 944`).
   - Verklebung nach Dot §3 mit Basis `X = n06k2-01`: je Symbol genau **8** Streifen, **8** gemeinsame Tripeldeckungen, je Deckung genau **eine** Zerlegung in 8 Außenschichten. Also 8 Codes, alle mit expliziter, Wort für Wort geprüfter Äquivalenz zu `n07k3-01`.
   - Das gilt für jede der 6 Koordinaten `i` von `X`. Die Zahl 8 stimmt mit der Bahnformel überein: `63 · 31 104 / 244 944 = 8` (§1.4).
   - Laufzeit: unter 1 s (Dots `stripe.cpp`, 546 336 Knoten je Symbol). Das eigene Zweitprogramm `strip_tmpl.c` braucht 3,3 min je Symbol und findet dieselben Streifen.
   - **Folge:** K7.1 auf `n06k2-01` (39,8 Mio. Knoten, 30 % von K7.1) entfällt.
2. **Nebenbefund:** Streifen vom Typ `-01` und `-02` sind nie benachbart (0 Streifen in beide Richtungen, alle `i`, `a`). Ein Code mit Verkürzungen nur aus `{-01, -02}` hat also nur `-01`- oder nur `-02`-Verkürzungen. K7.1 auf `-02` könnte damit auch entfallen; mit 96 643 Knoten lohnt sich das nicht.
3. **Der Streifentest ist als Kernel-Zertifikat im Ganzen nicht billiger als K7.1 auf den 88 Spezies; je Spezies gemischt spart er rund 10 %.** Die 88 Ausschlüsse sind der Kern des Budgetproblems.
   - **Typfreie Form, neu:** nur die exakte Überdeckung der 720 Paare durch Außenwörter, ohne Labels und ohne Vorlagen aus dem Katalog. Sie schließt genau dieselben 88 Spezies aus (0 Überdeckungen); die 8 Überlebenden haben Überdeckungen. Für die Streifen braucht diese Form H4 nicht.
   - **Knoten:** am Streifen `(0,0)` 1,81·10⁸ für die 88 Spezies, K7.1 mit Wurzel-Symmetrie 8,13·10⁷. Mit dem besten Streifen je Spezies (`i = 0…5`, `a = 0`) sind es 1,39·10⁸. Bei 35 der 88 Spezies ist der beste Streifen im Kernel billiger als K7.1; je Spezies der billigere Weg ergibt 50–56 h statt 56–63 h (§2.3).
   - **Kernel:** Ein `ecTo`-Segment des Streifens kostet **1,56 ms je Knoten** (gemessen, 2 × 4 000 Knoten). K7.1 gepackt kostet 2,0–2,3 ms. Die Knoten sind kaum billiger, weil die Kosten in der Auswertung stecken, nicht in der Maskenbreite.
   - **Verworfen, gemessen:**
     - LP-Relaxation an der Wurzel (Paare, auch mit Labelgleichungen): zulässig, kein Farkas-Vektor.
     - Gemeinsame Überdeckung mit Labels: langsamer.
     - Teilstreifen mit 4 Spalten: nach 10⁷ Knoten nicht fertig, voller Streifen 6,7·10⁵.
   - **Möglicher Hebel:** LP ab Tiefe 4–5. Bei `n06k2-21` sind 49 % bzw. 86 % der Knoten LP-unzulässig. Die Prüfung eines Farkas-Blattes im Kernel kostet nach Schätzung aber mehr als der Teilbaum, den es ersetzt (§2.4).
4. **Gesamtrechnung `t = 7` (§3):**
   - Rund **72–84 CPU-Stunden** Kernel- bzw. Modulzeit, davon 56–63 h für die 88 Ausschlüsse (gemischt mit Streifen: 66–77 h).
   - Heute: rund 103–119 h.
   - Palomar `palomar-standard-v1`: 19 800 s auf 16 CPU, also 88 CPU-h roh, darin ein Replay durch con-ron in 1 h.
   - **Urteil: passt nicht.** Schon der Bau liegt an der Grenze. Der Replay müsste rund 70–80 CPU-h Kernelarbeit in 1 h wiederholen.
5. **Bauplan 5b-2 (§4):**
   - Es entfallen die K7.1-Module für `n06k2-01`, rund 30 % (der größte Symmetriefall).
   - Neu sind Streifen- und Verklebungslemmata und ein kleines Zertifikat `Glue01`.
   - 5b-1 ist **nicht** berührt.

## 1. Schritt 2: Codes mit Verkürzungen vom Typ `n06k2-01`

### 1.1 Aussage und Logik

Satz G (Rechnung): Sei `C` ein `(7, 9³, 5)`-Code und `X` seine Schicht `c₆ = 0` (eine Verkürzung). Ist `X ≅ n06k2-01` und für eine Koordinate `i ≤ 5` jeder der 9 Streifen `S(i, a)` (Wörter mit `c_i = a`, Spalte `i` gestrichen) `≅ n06k2-01`, dann gilt `C ≅ n07k3-01`.

Damit ist K7.1 wie folgt aufgeteilt:

- Jede Verkürzung von `C` ist nach H4 eine der 96 Spezies.
- **Fall 1:** Eine Verkürzung ist eine der 88 ausgeschlossenen Spezies. Widerspruch, entweder durch K7.1 auf dieser Spezies (0 Lösungen) oder durch den Streifentest.
- **Fall 2:** Eine Verkürzung ist eine der 7 Spezies `-02, -03, -04, -05, -07, -08, -09`. Dann findet K7.1 auf dieser Spezies `C`, und `C` ist äquivalent zu einem der Vertreter.
- **Fall 3:** Alle 63 Verkürzungen sind `≅ n06k2-01`. Nach Normierung ist `X` = Vertreter von `-01`, und die Streifen an `i = 0` sind vom Typ `-01`. Mit Satz G folgt `C ≅ n07k3-01`.

`n07k3-01` entsteht nur aus `-01` (alle 63 Verkürzungen `-01`, `data/mds_q9/classes.json`). `n07k3-02` und `-04` haben 9 Verkürzungen `-01` (eine Koordinate) und 54 vom Typ `-03`; sie fallen in Fall 2. Die Klassenliste der 6 `(7, 9³, 5)`-Klassen bleibt unverändert.

### 1.2 Rechnung

| Teil | Programm | Ergebnis | Belegart |
|---|---|---|---|
| Streifen vom Typ `-01` zu `X = -01`, alle `i = 0…5`, `a = 0…8` | Dot `stripe.cpp --all` (Vorlagen × 120 Spaltenfolgen × gemeinsame Basispermutation σ) | je `(i, a)` genau 8 farbpartitionierte Streifen; 546 336 Knoten je Lauf | Rechnung |
| dasselbe, Zweitprogramm, `i = 0`, alle `a` | `strip_tmpl.c` (eigene Vorlagensuche über alle 54 Markierungen, 120 Folgen, σ Wort für Wort; Duplikate per Schlüssel) | je `a` 8 verschiedene Streifen (248 832 Treffer = 8 · `|Aut(-01)|`), **mengengleich** mit `stripe.cpp` (`compare_strips.py`) | Rechnung, zweites Programm |
| Verklebung | `glue_check.py` (eigene Umsetzung, nicht Dots `glue.py`) | 8 gemeinsame Tripeldeckungen; je 8 passende Einzelschichten, genau 1 Zerlegung; 8 vollständige Codes, MDS-Test über alle 35 Tripel (Prüfer `is_mds` des Datensatzes), Schicht 0 = `X` | Rechnung |
| Klasse der 8 Codes | `glue_check.py --expect n07k3-01` | je Code: Spalte 6 so umbenannt, dass er GF(9)-linear ist (Unterraum explizit erzeugt); Projektivität (mit Frobenius) auf die 7 Punkte des Vertreters; Spaltenskalierung; Bild Wort für Wort `= n07k3-01` | Rechnung (explizite Äquivalenz) |

Die Reduktion „Streifen `≅ Y` ⇒ Streifen ist eine Vorlage von `Y` unter Markierung, Spaltenfolge und σ“ ist Dots Handargument (§1 dort; Gemini hat es gegengelesen, Nachtrag 164). Beide Programme beruhen darauf, sind aber unabhängig geschrieben. Belegart für Satz G: **Rechnung mit zwei Programmen auf einer hergeleiteten Reduktion**, wie Nachtrag 164 („B-r / C“).

### 1.3 Mischfall `-01`/`-02`

`stripe.cpp`, alle `i = 0…5`, `a = 0…8`: zu `X = -02` gibt es **0** Streifen vom Typ `-01`, zu `X = -01` **0** vom Typ `-02` (Rechnung).

Folgerung (Argument): Je zwei Verkürzungen an verschiedenen Koordinaten liegen in einer Schicht und einem Streifen zueinander. Ein Code mit Verkürzungen nur aus `{-01, -02}` hat daher nur einen Typ.
- Nur `-01`: Satz G.
- Nur `-02`: Dot §3 (3 Verklebungen, jede mit einer Verkürzung `≠ -02`).

K7.1 auf `-02` (96 643 Knoten) ist billiger als jede Lean-Form dieser Verklebung. Es bleibt drin.

### 1.4 Gegenprobe Bahnformel

Nach `MDS_Q9_T7` §4 gilt `L_X = Σ_C m_C(X) · |Aut(X)|/|Aut(C)|`. Für `X = -01` ist `L_X = 36`; davon trägt `n07k3-01` mit `m = 63` genau `63 · 31 104 / 244 944 = 8` bei. `n07k3-02` und `-04` tragen 4 und 24 bei. Die 8 verklebten Codes sind genau die markierten Lösungen von `n07k3-01`. Die anderen beiden Klassen fallen weg, weil sie nur an einer Koordinate `-01`-Streifen haben.

### 1.5 Was das in Lean kostet (Schätzung, C)

- **Vorlagensuche nur für `a = 0`:** `X = -01` ist linear, also bildet die Translation um ein Codewort `w` mit `w_i = a` den Streifen `(i, 0)` auf `(i, a)` ab. Das braucht ein Translationslemma.
- **Knoten:** 546 336 Vorlagenknoten (Dots Suchordnung). Je Knoten rund 10 Prüfungen „Tripel verboten?“ (Tabellen als Bitfelder in einem `Nat`), geschätzt 0,5–1,5 ms. Zusammen **5–14 min** (alle 9 `a`: 45–125 min).
- **Mit Symmetrie unter `Aut(-01)`** (Markierung und Spaltenfolge nur je Bahn) wären es nach den Treffern (248 832 = 8 · 31 104) nur noch einige Tausend Knoten. Dazu wären Automorphismen als Daten nötig.
- **Der Rest ist klein:**
  - Deckungen: `8⁹` Wahlen mit Abbruch.
  - Familien und Zerlegungen.
  - 8 Äquivalenzen zu je 729 Wörtern.
- Größe der Daten: unter 1 MB.

## 2. Schritt b: Der Streifentest als Lean-Zertifikat

### 2.1 Typfreie Form (neu)

- **Aufbau:** Basiswörter normiert auf `(c, c, c, c, c)`.
  - Kandidaten: 5-Tupel mit paarweise verschiedenen Einträgen und `≤ 2` Übereinstimmungen mit jedem Außenwort von `X` (Dot §1). Das sind 1 890–2 592 je Spezies.
  - Elemente: die 720 Paare `(j < k, u ≠ v)`; jedes Außenwort deckt 10.
- **Eigenschaften:**
  - Ein Streifen ist eine exakte Überdeckung mit Zusatzbedingung (Zerlegung in 8 Parallelklassen). Gibt es keine Überdeckung, gibt es keinen Streifen.
  - Das ist **dieselbe Aufgabe wie eine K-Vereinigung** mit `n = 5`, `k = 2`. Die „Schicht“ sind die 9 Basiswörter, dazu kommt ein Kandidatenfilter. Der Checker `ecTo` passt unverändert: Konflikt heißt „≥ 2 Übereinstimmungen“, Feld = Übereinstimmungen + 6.
- **Ergebnis** (`strip_dlx.c`, `S(0,0)`, Grenze 3·10⁷):
  - Die 88 Spezies haben **0 Überdeckungen**.
  - Die 8 Überlebenden haben Überdeckungen (`-02`: 6, `-03`: 28, `-04`: 3, `-05`: 9, `-07`: 8, `-08`: 2, `-09`: 15, `-01`: ≥ 7, abgebrochen).
  - Das bestätigt Dots 88/8 auf drittem Weg, und zwar **ohne H4 für die Streifen** (H4 nur für `X`). Belegart: Rechnung, ein Programm.

### 2.2 Knoten

| Weg | Knoten für die 88 Ausschlüsse | Quelle |
|---|---|---|
| Dots Vorlagenform (96 · 54 Vorlagen × 120 × σ) | 7,1·10⁹ | Nachtrag 164 |
| typfrei, Streifen `(0, 0)` | **1,81·10⁸** | §2.1 |
| typfrei, bester Streifen je Spezies (`i = 0…5`, `a = 0`) | **1,39·10⁸** | `best_strip.py`, `results/best_a0.tsv` |
| K7.1 mit Wurzel-Symmetrie | **8,13·10⁷** | `mds_q9_t7/output.txt` |
| je Spezies das Minimum aus K7.1 und bestem Streifen | **7,76·10⁷** | `bilanz.py` |

Der beste Streifen spart gegenüber `(0, 0)` rund ein Viertel (bei `n06k2-20` Faktor 4,5). In Knoten liegt er bei 75 der 88 Spezies über K7.1 mit Symmetrie (Tabelle in `output.txt`, §5). Der Streifentest verzichtet dafür auf die Wurzel-Symmetrie.

### 2.3 Kernel-Eichung

Messprojekt ohne Mathlib, Lean 4.35.0, Checker-Definitionen aus `lean_mds_q9_stufe5a/kmeas/KDefs.lean`. Das Segment `ecTo H cf ok fin cs st = true := by decide +kernel` ist gepackt wie in Stufe 5a, Erzeuger `kmeas/mk_strip_seg.py`.

| Messung (`n06k2-21`, `S(0,0)`, 1 932 Kandidaten) | Knoten | Kernel (Profiler) | je Knoten | Spitzen-RSS |
|---|---|---|---|---|
| 4 Segmente ab der Wurzel | 4 000 | 6,25 s | **1,56 ms** | 0,99 GiB |
| 4 Segmente ab Record 60 000 | 4 000 | 6,23 s | **1,56 ms** | 0,98 GiB |
| nur Elaboration der Literale (gleiche Datei ohne Sätze) | – | 19,2 s Wanduhr | 4,7 ms je Knoten | 0,86 GiB |
| Wiederholung in `run_all.sh` §7 (ab der Wurzel, Rechner sonst ruhig) | 4 000 | 5,66 s | 1,42 ms | – |

Die ersten drei Messungen liefen bei paralleler Last (3 Suchprozesse auf 4 Kernen). Gerechnet wird mit 1,56 ms, also eher zu hoch.

- **Kernelkosten:** Mit Mathlib-Faktor 1,2–1,35 sind es 1,9–2,1 ms je Knoten. Für die 88 Spezies am Streifen `(0, 0)` ergibt das **94–106 h**, mit dem besten Streifen 72–81 h, mit K7.1 und Symmetrie 56–63 h. Nimmt man je Spezies den billigeren Weg (Streifen bei 35 Spezies, wegen 1,56 statt 2,0–2,3 ms je Knoten), sind es **50–56 h**.
- **Elaboration:** Literale Records kosten bei der Elaboration dreimal so viel wie der Kernel. Die kompakte Form aus Stufe 5a §3.3 ist deshalb Pflicht: Musternummer je Knoten, Kinder rechnet der Checker selbst als `A &&& H(P)`.
- **Größe des Zertifikats:** etwa 2 Byte je Knoten, also 360 MB für `(0, 0)` und 280 MB für den besten Streifen. Literal wären es 255 Byte je Knoten.

### 2.4 Weitere Hebel (gemessen)

- **LP an der Wurzel:** `A x = 1`, `x ≥ 0`, 720 Paare × Kandidaten. Bei `-21`, `-10`, `-01`, `-02` zulässig (`max t = −1/72`), also kein Farkas-Vektor. Mit Labelgleichungen (1 080 Zeilen, 13 650–18 720 Spalten) ebenso.
- **LP ab Tiefe d** (`strip_lp_depth.py`, `n06k2-21`, je Tiefe 150 Stichproben):

  | Tiefe | Knoten | davon LP-unzulässig |
  |---|---|---|
  | 0–2 | 1 / 22 / 251 | 0 |
  | 3 | 1 754 | 8 / 150 |
  | 4 | 7 116 | 74 / 150 |
  | 5 | 16 288 | 129 / 150 |

  Der volle Baum hat 671 935 Knoten, im Mittel rund 40 je Knoten der Tiefe 5. Ein Farkas-Blatt prüft im Kernel `Σ_r y_r · H_r` über den Träger von `y`. Das sind einige hundert Zeilen mit je 4–5 großen Operationen, geschätzt 0,1–0,2 s je Blatt (C, nicht gemessen). Ein Blatt kostet damit so viel wie 60–130 Knoten. **Kein Gewinn**, solange die Farkas-Vektoren nicht dünn sind (nicht untersucht).
- **Gemeinsame Überdeckung mit Labels** (`strip_joint.c`, 1 080 Elemente, Labelsymmetrie gebrochen): Bei `n06k2-21` war sie nach 200 s nicht fertig; die reine Paarüberdeckung brauchte 4 s. Verworfen.
- **Teilstreifen** (eine freie Spalte weggelassen, `strip_dlx --drop`): nach 10⁷ Knoten nicht fertig. Verworfen.

**Fazit (b):** Der Streifentest ist mathematisch schlank. Er braucht nur einen Streifen je Spezies und kein H4 für die Streifen. Als Kernel-Zertifikat kostet er im Ganzen mehr als K7.1 mit Wurzel-Symmetrie (72–81 h gegen 56–63 h). Je Spezies gemischt (35 Streifen, 53 K7.1) sind es 50–56 h. Das spart rund 6 h und bringt einen zweiten Zertifikattyp; am Urteil in §3 ändert es nichts.

## 3. Schritt c: Gesamtrechnung `t = 7` und Palomar

### 3.1 Teile (lokale Modulzeit mit Mathlib-Faktor 1,2–1,35)

| Teil | Knoten | Zeit | Quelle |
|---|---|---|---|
| Bestand K4–K6 | – | ≈ 3,2 h (87 min CI × 2,2) | Stufe 5a §5 |
| `t = 7` ohne K7.1: Zählschritt, K7.2, K7.3 | – | 5–9,5 h (mit Nebenklassen 3,4–8 h) | Stufe 5a §5 |
| K7.1 Überlebende `-02 … -09` (gepackt, Symmetrie) | 1,06·10⁷ | **7,5–8,5 h** | `bilanz.py` |
| K7.1 88 Ausschlüsse (gepackt, Symmetrie) | 8,13·10⁷ | **56–63 h** | `bilanz.py` |
| Verklebung `-01` (Vorlagen `a = 0` + Translation) | 5,5·10⁵ | 0,1–0,3 h | §1.5 (C) |
| **Summe** | | **≈ 72–84 h** | |
| zum Vergleich: K7.1 heute (alle 96) | 1,32·10⁸ | 94–106 h | Stufe 5a, `bilanz.py` |

Der beste Streifen statt K7.1 für alle 88 Spezies ergäbe 72–81 h statt 56–63 h. Der billigere Weg je Spezies (35 × Streifen, 53 × K7.1) ergäbe 50–56 h, die Summe also **≈ 66–77 h**, gegen den Preis eines zweiten Zertifikattyps.

### 3.2 Palomar `palomar-standard-v1`

Vorgaben (Auftrag; Profil am Commit `e54accd`, hier nicht nachgelesen):
- 19 800 s Gesamtbudget auf 16 CPU und 32 GiB, frischer `.lake`-Bau;
- danach ein vollständiger Replay durch den zweiten Kernel con-ron, 1 h, Wiederholung mit halber Restzeit.

| Größe | Bedarf | Budget | passt? |
|---|---|---|---|
| CPU-Zeit Bau | 72–84 h (+ Mathlib, + Elaboration der Daten) | 88 CPU-h roh; mit 1 h Replay davor höchstens rund 72 CPU-h | **nein, bestenfalls an der Grenze**, und nur bei idealer Verteilung auf 16 Kerne |
| Wanduhr Bau bei 16 Kernen | ≥ 4,5–5,3 h | ≤ 4,5 h (19 800 s − 3 600 s Replay) | **nein** |
| Speicher | je Modul rund 0,2–1 GiB Arbeitsspeicher + Mathlib-Import (Stufe 5a: rund 3,2 GiB RSS; als mmap geteilt, wie viel davon physisch geteilt ist, ist nicht gemessen) | 32 GiB | wenn der Import nicht geteilt wird, höchstens rund 7 Module gleichzeitig, also nicht alle 16 Kerne; dann **erst recht nein** |
| Replay con-ron | rund 70–80 CPU-h Kernelarbeit, wenn con-ron so schnell ist wie der Lean-Kernel | 1 h (+ Wiederholung) | **nein** (Faktor ≥ 4–5 bei 16 Kernen, Faktor 70–80 bei einem) |

**Urteil: `t = 7` passt nicht in `palomar-standard-v1`, auch nicht in der schlanken Form.**
- Der Replay ist die harte Grenze. Selbst ohne die 88 Ausschlüsse liegen K4–K6, `t = 7` ohne K7.1 und die Überlebenden zusammen bei 16–21 CPU-h. Das passt nur, wenn con-ron auf 16 Kernen parallel und ohne Einbußen läuft.
- **Risiken, nicht geprüft:**
  1. con-ron: Geschwindigkeit, Parallelität, und ob `Nat`-Operationen wie im Lean-Kernel mit GMP beschleunigt sind. Ohne Beschleunigung sind Zertifikate mit Bitmasken von 10⁴ Bit nicht wiederholbar.
  2. Exportgröße für den Replay: rund 2 Byte je Knoten Zertifikat, also rund 180 MB für 9·10⁷ Knoten, dazu Tabellen; im Exportformat vermutlich ein Mehrfaches.
  3. Ob der frische Bau Mathlib aus dem Cache lädt oder aus dem Quelltext baut. Aus dem Quelltext kostet er zusätzlich rund 1 h Wanduhr auf 16 Kernen (Schätzung).
  4. Elaboration der Datenmodule (§2.3), mit kompakter Form unbekannt.

### 3.3 Was passen würde

- **`q = 9`, `t ≤ 6`:** K4–K6 sind rund 3,2 h lokal, im Bau also unkritisch. Der Replay passt, wenn con-ron parallel arbeitet (nicht geprüft).
- **`t = 7`:** Dafür müsste die Kernelarbeit um rund Faktor 5–10 sinken. Das geht nur, wenn sich zwei Dinge ändern:
  - die Kosten je Knoten (die Auswertung von `ecTo` dominiert, nicht die Bitbreite; ein schlankerer Checker ist unerprobt);
  - die Knotenzahl der 88 Ausschlüsse, für die es nach dieser Messung keinen kurzen Weg gibt.

## 4. Schritt d: Bauplan 5b-2

**Entfällt:**
- K7.1-Zertifikate für `n06k2-01` (`desarg:0:81-82-83/-6`): 39,8 Mio. Knoten, 8 Wurzelvertreter, der längste Einzelbaum (Vertreter 15 mit 6,2 Mio.), rund 30 % der geschätzt rund 1 100 K7.1-Module (Stufe 5a §3.3).
- Der größte Symmetriefall (`|Aut| = 31 104`) fällt weg. Die Wurzel-Symmetrie bleibt für die übrigen 95 Spezies nötig.

**Neu (Schätzungen in Sitzungen, C):**

| Modul (Vorschlag) | Inhalt | Aufwand |
|---|---|---|
| `MdsQ9/Chain/T7/Strip.lean` | Streifen `S(i, a)` eines `(7, 9³, 5)`-Codes ist ein `(6, 9², 5)`-Code mit Basisschicht `{x ∈ X : x_i = a}`; Verträglichkeit (≤ 2 Übereinstimmungen mit `X`-Außenwörtern); Normierung und Vorlagenlemma (`S ≅ Y` ⇒ `S` ist Vorlage von `Y` unter Markierung, Spaltenfolge, σ, bis auf Labelnamen) | 1–2 |
| `MdsQ9/Chain/T7/Glue.lean` | `C` = Vereinigung der 9 Streifen; Tripeldeckung auf den 5 freien Spalten; Außenschichten = Familien (je Streifen eine Gruppe, Paare disjunkt); Zerlegung | 1 |
| `MdsQ9/Cert/K71/Glue01.lean` | Daten: 8 Streifen für `a = 0` (oder alle `a`), Vorlagensuche (546 336 Knoten) mit Translationslemma; Deckungen, Familien, Zerlegungen; 8 Codes und 8 explizite Äquivalenzen zu `n07k3-01` | 1 |
| Zusammenbau `Chain/T7/K71.lean` | Fallunterscheidung aus §1.1 (eine Verkürzung aus den 88 / aus `-02 … -09` / alle `-01`) | < 1 |
| optional `MdsQ9/Cert/K71/Strip/*` | typfreier Streifentest statt K7.1 für einzelne Spezies (gleicher `ecTo`, Kandidatenfilter, Schwelle `k = 2`); für die 35 Spezies, bei denen er billiger ist (spart rund 6 h), oder wenn die Wurzel-Symmetrie scheitern sollte | 1 + Erzeuger |

**Unverändert in 5b-2:** gepackter Checker, Wurzel-Symmetrie, C-Erzeuger, Pilot `EWmax5:6/-2`, K7.1 für die übrigen 95 Spezies (88 Ausschlüsse + 7 Überlebende).

**5b-1 (läuft) ist nicht berührt.** Zählschritt, K7.2 und K7.3 hängen nur an der Liste der 6 `(7, 9³, 5)`-Klassen, und die bleibt gleich. Der gepackte Checker aus 5b-1 wird in 5b-2 weiterverwendet. Für die optionale Streifenform müsste sein Packungslemma für eine allgemeine Schwelle `k` gelten (Feld = Übereinstimmungen + 8 − k); das ist in Stufe 5a schon so formuliert.

## 5. Reproduktion

```bash
cd scripts/fernziel/lean_mds_q9_k71_schlank
./run_all.sh > output.txt 2>&1                       # rund 20 min auf 4 Kernen
VOLL=1 ./run_all.sh > output_voll.txt 2>&1           # + bester Streifen je Spezies (rund 1,5 h)
LEAN=/pfad/lean-4.35.0-linux/bin ./run_all.sh ...    # + Kernelmessung eines Streifen-Segments
sha256sum -c SHA256SUMS
```

Hardware: Intel Xeon @ 2,1 GHz, 4 Threads, 15 GB, Cloud-Container. Lean 4.35.0 (GitHub-Release, ohne Mathlib).

## 6. KI-Transparenz (RULES §8)

- **Von Dot (OpenAI ChatGPT):** die Streifenidee, die Verklebung und das Programm `stripe.cpp`.
- **Von dieser Sitzung (Claude, Opus):**
  - die Verklebung für `n06k2-01` mit Klassenbestimmung;
  - das Zweitprogramm `strip_tmpl.c`;
  - die typfreie Form des Streifentests;
  - die Kernelmessung;
  - die LP-Proben und die Gesamtrechnung.

## HANDOVER

```
branch: claude/blissful-hypatia-b0g5w9 (von main e2385a4); commit: siehe PR
target: Lean MDS q = 9, t = 7, K7.1 schlank; Palomar palomar-standard-v1
live_record: unverändert (kein Suchlauf nach CA-Zellen)
run_log (letzte 3, unverändert): T4-ZWEI-SCHICHTEN; GEGENLESE-T4-BUENDEL; LEAN-MDS-Q9-STUFE5A
gate_status: sha256sum -c verifiers/SHA256SUMS OK; git diff main -- verifiers/ leer; test_verifiers 23/23
files: docs/fernziel/LEAN_MDS_Q9_K71_SCHLANK_OPUS.md; scripts/fernziel/lean_mds_q9_k71_schlank/*
deviations: RUN_LOG, STATUS, THEOREMS, FERNZIEL nicht geändert (Auftrag); Budget ≈ 12 Thread-h von 20;
  Schritt 2 nach < 2 Thread-h getragen; Palomar-Profil nicht gelesen (Repo außerhalb des Zugriffs)
results:
  Satz G (Rechnung, 2 Programme): alle 9 Streifen an i vom Typ -01 ⇒ C ≅ n07k3-01; 8 Codes, 8 Äquivalenzen
  Mischfall -01/-02: 0 Streifen (Rechnung); typfreier Streifentest: dieselben 88 (Rechnung, 1 Programm)
  K7.1 ohne -01: 9,18·10⁷ Knoten (70 %); Kernel 1,56 ms/Streifenknoten (Messung)
  t = 7 schlank 72–84 CPU-h (C); gemischt 66–77 CPU-h (C); Palomar: passt nicht (C)
unverified: Vorlagenlemma in Lean (B, Dots Handargument); Kernelzeit Glue01 (C);
  con-ron-Geschwindigkeit, Exportgröße, Mathlib-Cache (Risiko, unbekannt)
repro: cd scripts/fernziel/lean_mds_q9_k71_schlank && ./run_all.sh > output.txt 2>&1 (≈ 20 min, 4 Kerne);
  sha256sum -c SHA256SUMS (output.txt: siehe SHA256SUMS)
decision_question: Wie weiter mit t = 7 bei Palomar?
  A) t ≤ 6 einreichen, t = 7 lokal/CI: Bau K4–K6 ≈ 3,2 h; Vorhersage passt (Replay ungeprüft)
  B) t = 7 schlank bauen (5b-2 ohne -01): 72–84 CPU-h; Vorhersage Palomar nein, CI-Kette ja
  C) erst Hebel für die 88 suchen (Faktor 5–10 nötig): Tabelle §2.2 min 7,76·10⁷ Knoten; offen
```
