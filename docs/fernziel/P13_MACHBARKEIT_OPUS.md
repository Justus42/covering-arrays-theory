# p = 13: Machbarkeit des Volllaufs für 9-Netze mit zyklischem Tripel

21.12.2026 · Opus (Claude Code) · Branch `claude/p13-machbarkeit` (von `main` `34cb4ab`) · Code: [`scripts/fernziel/p13_machbarkeit/`](../../scripts/fernziel/p13_machbarkeit/) (`netz13.c`, `gleichheit13.sh`, `mess_est.sh`, `auswertung.py`, `mess/`, `SHA256SUMS`).

Grundlage:
- [`P11_ZYKLISCH_7NETZ_OPUS.md`](P11_ZYKLISCH_7NETZ_OPUS.md): Normierung, Reduktionssatz §1, Suchschema.
- [`P11_SHARDS_OPUS.md`](P11_SHARDS_OPUS.md): Zählweg `liste`, Plan, Shards.
- [`P11_VOLLLAUF_CLAUDE.md`](P11_VOLLLAUF_CLAUDE.md): Ergebnis Nr. 348 für `p = 11`.
- Nr. 343: Schwelle bei `p = 13` sind 9 Klassen. Nr. 347: Evans/Pott-Netz mit 8 Klassen.

**Frage.** Lässt sich der Volllauf von Nr. 348 für `p = 13` und `K = 6` rechnen, also für 9-Netze aus Anker und 6 weiteren Klassen? Verlangt sind höchstens 30 Shards zu je höchstens 4 h auf 4 Threads.

## Ergebnis in Kürze

- **Nein.** Mit dem Verfahren von `p = 11` fehlen etwa **9½ Zehnerpotenzen**.
  - Der Suchbaum hat geschätzt `9,3·10²⁰` Knoten und `1,7·10²⁴` bearbeitete Listeneinträge, also `1,4–2,1·10¹²` Thread-Stunden.
  - Das Budget ist 30 × 4 h × 4 Threads = 480 Thread-Stunden. Faktor zu groß: `3,0–4,4·10⁹`.
  - Schon eine einzelne Einheit `(o, g_2)` ist bis zu `2·10¹⁶` Knoten groß, eine Shard schafft etwa `10¹⁰`.
  - Daher gibt es **keinen Shard-Plan und keine Shard-Aufträge**.
- **Engpass:** die Büschelphase (Linien durch den Ursprung) und die Ebenen direkt danach.
  - Der Baum stirbt erst in Tiefe 9–10, also nach dem vollen Büschel aus 6 Ursprungslinien und 3–4 weiteren Linien.
  - Gezählt (Schätzung, Summe über alle `o`): Büschel mit 3 / 4 / 5 / 6 Ursprungslinien `4,4·10⁹` / `2,9·10¹²` / `3,8·10¹⁴` / `8,5·10¹⁵`.
  - Ein Büschelknoten kostet wegen der großen Listen (bis `4·10⁵` Einträge) etwa 0,2–3 ms. Schon die Aufzählung der **Dreierbüschel** kostet damit etwa `3·10³` Thread-Stunden.
- **Keine der drei genannten Verschärfungen reicht**, keine bringt mehr als einen kleinen Faktor (§5):
  - Symmetrie: `H` ist voll genutzt; Rest höchstens ein kleiner Faktor.
  - Nr. 343 als Abschneideregel: Sie greift nur an vollständigen Klassen. Von `9,5·10²⁰` Knoten haben aber nur `1,6·10⁴` eine vollständige Klasse, alle bei `o = 1158`. Gewinn: Faktor 1.
  - Andere Normierung: Klasse für Klasse ist schlechter, denn der Partnerbaum je Ursprungsgraph hat schon `2,4·10²¹` Knoten. Eine Normierung am Büschelschlüssel wirkt wie Symmetrie.
- **Was tragen würde:** eine bewiesene Einschränkung der zulässigen Linien auf etwa ein Zehntel der Transversalen in `H`-invarianten Klassen.
  - Gemessen: Alle 9-Netze mit minimalem Linientyp `≥ 401` (8,6 % der Transversalen) kosten etwa 61 Thread-Stunden. Mit `≥ 363` (10,9 %) sind es etwa 470.
  - Das wäre ein Teilergebnis „O“ wie bei `p = 11` (§6, Option B). Nicht vorbereitet, weil es nicht beauftragt ist.
- **Werkzeug:** `netz13.c` verallgemeinert `netz.c` (Zählweg `liste`) auf `p ≤ 13` und `K ≤ 6`, ohne die Bitmatrizen `D`/`E`. Diese hätten bei `p = 13` je etwa 130 GB.
  - Derselbe Suchbaum wie `netz.c`: an `p = 7` und `p = 11` Knoten für Knoten und je Einheit gleich (§2).
  - Positivkontrolle `p = 13`: Bei `o = 1158` erscheinen genau die 252 = C(10,5) normierten desarguesschen 9-Netze, unabhängig in Python geprüft.
- THEOREMS, RUN_LOG, STATUS und FERNZIEL sind unverändert, wie beauftragt. Keine Meldung nach außen.

## 1. Messwerte `p = 13` (Stufen 1–2, Symmetrie)

| Größe | `p = 11` (Nr. 348) | `p = 13` | Belegart |
|---|---|---|---|
| Transversalen | 37 851 | **1 030 367** (= OEIS A006717, `n = 13`) | Rechnung (`netz13 info`) |
| durch den Ursprung / davon linear | 3 441 / 9 | **79 259 / 11** | Rechnung |
| `|H_0|` | 60 | 72 | Rechnung |
| `H_0`-Bahnen auf Ursprungsgraphen | 63 | **1 163** (Längen `72^1072 36^14 24^56 18^6 12^6 8^3 6^2 4 3 2^2`) | Rechnung |
| `H`-Bahnen auf Transversalen = Werte von `o` (minTyp) | 11 | **117** | Rechnung |
| Paare von Ursprungsgraphen mit Schnitt nur im Ursprung | 2 079 705 (35,1 %) | **1 112 086 680** von 3 140 954 911 (35,4 %) | Rechnung (`netz13 pairs`, 11 s) |
| Einheiten `(o, g_2)` über alle `o` | 3 029 + 2 312 | **1 462 313** (`o = 0`: 28 094; größtes `o = 1162`: 1) | Rechnung; Schätzer gibt `1,46·10⁶` Zweierbüschel, passt |
| Klassen `K` | 4 | 6 | — |
| Suchknoten gesamt | `1,98·10¹⁰` (gerechnet) | **`9,3·10²⁰`** (drei Saaten: 9,20 / 9,30 / 9,49·10²⁰, je SE etwa 3 %) | Schätzung (Knuth, 3 × 2 000 Pfade je `o`) |
| Büschel mit 3 / 4 / 5 / 6 Ursprungslinien | `7,3·10⁵` / `1,9·10⁷` / — / — (Schätzung, `K = 4`) | `4,4·10⁹` / `2,9·10¹²` / `3,8·10¹⁴` / `8,5·10¹⁵` | Schätzung |
| Arbeit (Listeneinträge in Filter und MRV-Zählung) | — | `1,68·10²⁴`, etwa 1 770 je Knoten | Schätzung (Saat 3) |
| Partnerbaum `K = 1` je Ursprungsgraph (`o = 0`) | `2,1·10¹¹` Knoten, `1,5·10⁹` Partner | `2,4·10²¹` Knoten; Partnerzahl nicht schätzbar (Saat 1: 0, Saat 2: `2,4·10¹⁸`) | Schätzung (`mess/partner_est.txt`) |

Hochrechnung je `o` (Auszug aus [`mess/hochrechnung.txt`](../../scripts/fernziel/p13_machbarkeit/mess/hochrechnung.txt); alle 117 Zeilen dort):

| `o` | `H`-Bahn | Einheiten | Knoten (Saat 1 / 2 / 3) | volle Büschel | Arbeit ab `o` aufwärts (Thread-h) |
|---|---|---|---|---|---|
| 0 | 6 084 | 28 094 | `1,1·10²⁰` / `8,8·10¹⁹` / `1,1·10²⁰` | `5,5·10¹⁴` | `1,4–2,1·10¹²` (alles) |
| 1, 2, 3 | 12 168, 12 168, 6 084 | je ≈ 27 500 | je `6–9·10¹⁹` | je `4·10¹⁴` | — |
| 60 | 12 168 | 21 977 | `7,8·10¹⁸` | `1,6·10¹⁴` | `0,8–1,2·10¹¹` |
| 139 | 3 042 | 12 964 | `3,4·10¹⁶` | `1,2·10¹³` | `2,8–4,2·10⁸` |
| 251 | 12 168 | 7 076 | `8·10¹³` | `4·10¹¹` | `4,6–6,7·10⁵` |
| 305 | 12 168 | 4 957 | `4·10¹²` | `8·10¹⁰` | `1,7–2,5·10⁴` |
| 362 | 12 168 | 3 773 | `3,4·10¹¹` / `3,0·10¹¹` / `4,1·10¹¹` | `2·10¹⁰` | `1 000–1 500` |
| 363 | 12 168 | 3 282 | `1,3·10¹¹` / `1,1·10¹¹` / `1,1·10¹¹` | `8·10⁹` | `320–470` |
| 390 | 12 168 | 2 739 | `3·10¹⁰` | `4·10⁹` | `117–172` |
| 401 | 12 168 | 2 355 | `1,1·10¹⁰` (alle drei) | `1,6·10⁹` | `42–61` |
| 470 | 12 168 | 1 832 | `2,4·10⁹` / `1,6·10⁹` / `2,2·10⁹` | `5·10⁸` | `7–10` |
| 535 | 2 028 | 916 | `1,6·10⁷` | `9·10⁴` | `0,13–0,19` |
| 1158 | 78 | 10 | `1,6·10⁴` (exakt 19 053, 252 Lösungen) | 211 (exakt 252) | — |
| 1162 | 26 | 1 | 2 | 0 | — |

**Knoten je Einheit an Stichproben** (`netz13 einh`, 200 Pfade, je `o` 12 gleichmäßig verteilte Einheiten, [`mess/einh13_stichprobe.txt`](../../scripts/fernziel/p13_machbarkeit/mess/einh13_stichprobe.txt)):

| `o` | Einheiten | geschätzte Knoten je Einheit, aufsteigend nach `g_2` |
|---|---|---|
| 0 | 28 094 | `1,4·10¹⁶`, `2,3·10¹⁶`, `8,9·10¹⁵`, `5,9·10¹⁵`, `2,5·10¹⁵`, `5,2·10¹⁴`, `6,9·10¹⁴`, `1,6·10¹⁴`, `2,3·10⁷`, `2,8·10⁵`, 945, 2 |
| 100 | 13 840 | `1,9·10¹³`, `2,2·10¹³`, `1,6·10¹³`, `8,4·10¹²`, `1,8·10¹²`, `2,7·10¹²`, `8,8·10¹¹`, `1,0·10¹¹`, `3,6·10⁶`, `5,8·10⁴`, 377, 2 |
| 300 | 5 408 | `4,2·10⁹` … `1,2·10⁹`, `3,1·10⁸`, `3,4·10⁸`, `3,9·10⁷`, `1,2·10⁵`, 7 870, 140, 130 |
| 470 | 1 832 | `4,4·10⁶` … `1,1·10⁶`, `5,1·10⁵`, `1,3·10⁵`, `2,8·10⁴`, 9 490, 819, 610, 50 |
| 721 | 592 | 764 … 3 430 … 10 |

- Die Größe fällt mit dem Index von `g_2` stark ab, weil `g_2 < g_3 < … < g_6` gilt.
- Die größten Einheiten bei `o = 0` liegen bei `≈ 2·10¹⁶` Knoten, 6 Zehnerpotenzen über einer ganzen Shard. Eine Aufteilung nach Einheiten wie bei `p = 11` geht deshalb schon an der Körnung nicht.

**Tiefenprofil** (`o = 0`, `--detail`; Knoten je Zahl gewählter Linien): 1, `2,8·10⁴`, `1,3·10⁸`, `1,1·10¹¹`, `1,8·10¹³`, `1,1·10¹⁵`, `8,7·10¹⁶`, `4,1·10¹⁸`, `4,6·10¹⁹`, `6,3·10¹⁹`; ab Tiefe 11 kein Knoten in 2 000 Pfaden. Die Tiefen 1–6 sind die Büschelphase.

## 2. Werkzeug `netz13.c` und Korrektheit

**Was sich gegenüber `netz.c` ändert** (Kopf von `netz13.c`):
- Punktmengen sind 256-Bit-Vektoren (GCC-Vektorerweiterung), weil `p² = 169 > 128` ist.
  - Der Punktindex `x·p + y`, die Reihenfolge der Transversalen, die Gruppe `H_0` und die Nummerierung der Bahnen bleiben gleich.
- Keine Bitmatrizen `D[u]`, `E[u]`. Bei `p = 13` wären das `nT² / 8 ≈ 133` GB je Matrix.
  - Alle Pools sind aufsteigende Indexlisten mit mitgeführter Punktmaske, auch in der Büschelphase.
  - „Disjunkt“ und „genau ein Schnittpunkt“ werden mit `popcount` geprüft.
- Die Büschelphase filtert Kandidaten und neuen Pool aus zwei mitgeführten Listen: Ursprungs- und Nicht-Ursprungslinien mit `minTyp ≥ o`, die jede gewählte Ursprungslinie genau einmal treffen.
  - Das sind dieselben Mengen in derselben Reihenfolge wie `R ∩ D[u] ∩ E[g_d]` in `netz.c`.
  - Die MRV-Wahl (Bitebenen-Zähler, erste Klasse mit kleinster Zahl, kleinster Punkt) und der Zufallsverbrauch des Schätzers bleiben gleich, also auch der Suchbaum.
- Neu:
  - `--detail`: Schätzer je `o` mit Büschelzahlen je Stufe, Arbeit, Knoten mit vollständiger Klasse und Tiefenprofil.
  - `einh`: Schätzer je Einheit für Stichproben, mit `--g2=` auch für gewählte Einheiten.
  - `--knotenlimit=N`: Einheit nach `N` Knoten abbrechen, nur für Durchsatzmessungen; im Journal steht dann `A` statt `U`.
- `run`, `plan`, `--shard`, `--journal` und `--stichprobe` funktionieren wie in `netz.c`. Die Shard-Mechanik ist also da, falls eine Teilaufgabe gerechnet wird.

**Nachweis** (`gleichheit13.sh` → [`gleichheit13.txt`](../../scripts/fernziel/p13_machbarkeit/gleichheit13.txt), rc 0, etwa 4 min):

| Teil | Vergleich | Ergebnis |
|---|---|---|
| `info p = 7, 11` | Zählzeile | gleich |
| Schätzer `p = 11`, `K = 4` (Saat 1), `K = 5, 6` (Saat 3) gegen `netz.c` (für `K = 5, 6` Kopie mit `MAXK 6`) | ganze Ausgabe bis auf die Zeitangabe | gleich |
| `p = 7`, `K = 1..5`, alle `o` | Summen, Büschel, Lösungsmengen | gleich, 41/5/6/4/1 Lösungen wie `output.txt` |
| `p = 11`, `o = 14..62`, `K = 4, 5, 6` | Knoten und Lösungen je Einheit (809 Einheiten), Lösungsmengen | gleich; `K = 4`: die 56 Lösungen = `teillauf/loes_o3.txt` (Teilergebnis O) |
| `p = 11`, `o ∈ {0, 2}`, jede 145. Einheit (16 Einheiten, `1,17·10⁸` Knoten) | je Einheit gegen `netz.c` und gegen die Shard-Einheitenlisten des Volllaufs Nr. 348 | gleich, 0 Abweichungen |
| `p = 13`, `K = 6`, `o ≥ 1092` vollständig (135 Einheiten, 19 445 Knoten) | Positivkontrolle | 252 Lösungen, alle bei `o = 1158`. Python prüft unabhängig: gültige Netze, alle Linien affine Geraden, 252 verschiedene Steigungsmengen = C(10,5) |

Zur Positivkontrolle:
- Erwartet sind 252 Netze. Jede Menge von 6 Steigungen außerhalb von `{0, −1, ∞}` enthält eine Steigung aus der `S_3`-Bahn der Länge 6, denn die beiden anderen Bahnen haben nur 3 + 2 = 5 Steigungen.
- Also ist der minimale Typ jedes desarguesschen 9-Netzes 1158. `g_1` hat die Vertretersteigung, die übrigen 5 sind frei aus 10.

Die Positivkontrolle an einem nicht desarguesschen Netz (Evans/Pott, 8 Klassen) ist für `p = 13` nicht gelaufen. Bei `p = 11` ist sie für `netz.c` belegt, und `netz13` hat dort denselben Baum.

## 3. Durchsatz mit `liste`

Hardware: Intel Xeon @ 2,30 GHz, 4 Threads, 15 GB RAM, gcc 13.3 `-O2 -march=native` (AVX-512). Protokolle: [`mess/durchsatz/`](../../scripts/fernziel/p13_machbarkeit/mess/durchsatz/).

| Messung | Knoten | Zeit | je Knoten und Thread | je Listeneintrag |
|---|---|---|---|---|
| `p = 11`, `o ∈ {0, 2}`, 16 Einheiten: `netz.c` / `netz13` | `1,17·10⁸` | 87 / 81 s (4 Thr.) | 2,76 / 2,41 µs | — |
| `p = 13`, `o = 470`, 46 Einheiten exakt (jede 40.) | `5,72·10⁷` | 105 s (4 Thr.) | 7,25 µs | 3,07 ns |
| `p = 13`, `o = 0`, 9 Einheiten bis zum Knotenlimit `2·10⁷` (Ergänzungsphase) | `1,8·10⁸` | je 79–91 s | ≈ 4,3 µs | — |
| `p = 13`, Einheit `(0, 58391)` exakt, 1 Thread (büschellastig) | 302 295 | 426 s | **1,41 ms** | 4,53 ns |

- Der Aufwand je Knoten hängt bei `p = 13` stark von der Tiefe ab. Deshalb rechnet die Hochrechnung mit der **Arbeit**, also der Zahl der bearbeiteten Listeneinträge, und 3,07–4,53 ns je Eintrag. Die Knotenzahl allein würde die Büschelphase um Faktor 100–300 unterschätzen.
- Schätzer gegen exakt:
  - `o = 470`, 46 Einheiten: Verhältnis in der Summe 1,03, je Einheit 0,66–1,88 (Median 0,99).
  - Einheit `(0, 58391)`: Schätzung 285 044 ± 17 500, exakt 302 295.
  - `o = 1158`: Schätzung 16 010 ± 2 000, exakt 19 053.
  - Die drei Saaten der Gesamtsumme liegen innerhalb von 3 %. Knuth-Schätzer unterschätzen bei schweren Schwänzen eher; an der Schlussfolgerung ändert das nichts.

## 4. Hochrechnung und Shard-Prüfung

- Arbeit `1,68·10²⁴` × 3,07–4,53 ns = `5,2–7,6·10¹⁵` Thread-s = **`1,4–2,1·10¹²` Thread-h** (etwa `2·10⁸` Thread-Jahre).
- Budget: 30 Shards × 4 h × 4 Threads = 480 Thread-h = `1,73·10⁶` Thread-s. **Faktor `3·10⁹` bis `4,4·10⁹` zu groß.**
- Untergrenze unabhängig vom Arbeitsmaß: `9,3·10²⁰` Knoten × 4,3 µs (billigster gemessener Knoten) = `1,1·10¹²` Thread-h.
- Auch mehr Hardware hilft nicht: 1 000 Maschinen mit je 64 Kernen bräuchten etwa 3 000 Jahre.
- **Shard-Zerlegung: nicht möglich.** Eine einzelne Einheit bei `o = 0` überschreitet eine Shard (etwa `10¹⁰` Knoten bei 4 h × 4 Threads) um bis zu Faktor `10⁶`.

## 5. Engpass und Verschärfungen

**Wo die Kosten liegen.**
- Bei `o = 0` stirbt kein Zweig vor Tiefe 9.
- Die Vorwärtsprüfung (jede offene Zelle braucht einen Kandidaten) erkennt die Sackgassen erst, wenn außer dem vollen Büschel 3–4 weitere Linien gewählt sind.
- Die Büschel selbst sind schon zu viele: Summe über alle `o` (Schätzung, Stufen 3/4/5/6) `4,4·10⁹`, `2,9·10¹²`, `3,8·10¹⁴`, `8,5·10¹⁵`.
- Je Dreierbüschel werden etwa `7·10⁵` Listeneinträge bearbeitet: Pools um `1,3·10⁵`, dazu die Nicht-Ursprungsliste, rund 2–3 ms. Grundlage ist die Messung 1,41 ms je Knoten in der büschellastigen Einheit; das ist Abschätzung, nicht je Stufe gemessen.
- Die **Dreierbüschel allein** kosten damit etwa `3·10³` Thread-h, mehr als das ganze Budget.
- **Folgerung:** Keine Abschneideregel innerhalb dieses Schemas macht die Rechnung tragbar, selbst wenn sie jeden Zweig sofort nach der dritten Ursprungslinie beendete. Tragbar wird es nur, wenn schon die **Kandidaten** für die Linien schrumpfen.

**Die drei genannten Verschärfungen, geprüft:**

| Verschärfung | Wirkung im gemessenen Baum | Gewinn |
|---|---|---|
| **Symmetrie** | `H` (Ordnung `6p²(p−1) = 12 168`) ist über die Normierung „`rep(o)` am Ursprung, alle Linien `minTyp ≥ o`“ schon ganz genutzt. Rest-Redundanz nur dort, wo im Teilzustand weitere Inzidenzen vom Typ `o` liegen. Im Mittel gibt es bei `o = 0` etwa eine solche Inzidenz je Netz (1 014 Inzidenzen × 72/79 259 ≈ 0,9). Kanonische Erweiterung über den Büschelschlüssel greift erst, wenn ein zweiter Punkt ein volles Büschel hat, und das kommt in Tiefe ≤ 10 praktisch nicht vor. | kleiner Faktor (Schätzung ≤ 10), gebraucht `3·10⁹` |
| **Nr. 343 als Abschneideregel** („bildet eine neue Klasse `C` mit zwei Ankerklassen ein zyklisches Tripel, ist das Netz desarguessch, also Zweig unnötig“) | Zulässig nur an **vollständigen** Klassen; eine Teilklasse legt die Zyklizität von `(A_i, A_j, C)` nicht fest. Gemessen: Knoten mit mindestens einer vollständigen Klasse `1,6·10⁴` von `9,5·10²⁰`, alle bei `o = 1158`, wo die desarguesschen Netze liegen. Bei jedem anderen `o` ist es 0. Zusätzlich würde das Ergebnis von Nr. 343 abhängen. | Faktor 1 |
| **Andere Normierung** | (a) Klasse für Klasse (Partner zuerst): Allein der Baum der Partner durch einen Ursprungsgraphen hat `2,4·10²¹` Knoten, mehr als der ganze jetzige Baum. (b) Normierung am Büschel-Typvektor statt am minimalen Linientyp: wirkt wie Symmetrie, siehe oben. (c) Normierung an einer vollständigen Klasse: setzt eine Liste der Partner-Bahnen voraus; deren Aufzählung ist nach (a) ausgeschlossen. | keiner bzw. negativ |

**Was es tragbar machen würde** (gemessen an der Teilklasse O):
- Die Kosten fallen steil, wenn alle Linien in einer kleinen `H`-invarianten Menge von Transversalen liegen müssen. Dann schrumpfen die Pools (Faktor `f`), die Büschel (etwa `f⁵`) und die Tiefe des Baums.
- Aus [`mess/hochrechnung.txt`](../../scripts/fernziel/p13_machbarkeit/mess/hochrechnung.txt):

| Teilklasse O(`o*`): alle 9-Netze mit minimalem Linientyp `≥ o*` | Anteil der Transversalen | Einheiten | Knoten | Thread-h (4,53 ns) |
|---|---|---|---|---|
| `o* = 401` (Budget mit Reserve Faktor 4) | 88 361 (8,6 %) | 15 603 | `1,8·10¹⁰` | ≈ 61 |
| `o* = 363` (volles Budget) | 112 697 (10,9 %) | 21 624 | `1,6·10¹¹` | ≈ 471 |
| `o* = 0` (Volllauf) | 100 % | 1 462 313 | `9,3·10²⁰` | `≈ 2·10¹²` |

- Gebraucht wird also ein **Satz**, der die Linien eines 9-Netzes mit zyklischem Tripel (bis auf `H`) auf etwa 10 % der Transversalen beschränkt. Eine schnellere Suche reicht nicht.
- Mögliche Quellen (nicht geprüft):
  - eine lokale Fassung von Nr. 343, die schon an Linien oder Büscheln greift statt an ganzen Klassen;
  - Rangschranken (Moorhouse) für Teilnetze durch einen Punkt;
  - eine Strukturaussage über die Linien nicht desarguesscher Netze, etwa „quadratischer Typ“ wie bei Evans/Pott.

## 6. Empfehlung

1. **Den Volllauf `p = 13`, `K = 6` mit diesem Verfahren nicht beauftragen.** Er ist um Faktor `≈ 3·10⁹` zu groß, und keine der drei Verschärfungen ändert das.
2. **Option B (tragbar, nicht vorbereitet): Teilergebnis O(401) wie bei `p = 11`.**
   - Aussage: Alle 9-Netze mit minimalem Linientyp `≥ 401` sind desarguessch.
   - Kosten: Hochrechnung etwa 61 Thread-h, also 4–5 Shards zu je etwa 3–4 h auf 4 Threads. `netz13 plan` und `run --plan --shard --journal` sind vorhanden.
   - Es fehlen `shard.sh` und `zusammen.py` für `p = 13`. `canon.c` und `analyse.py` arbeiten nur bis 121 Punkte (`cls[..][128]`) und müssten für 169 Punkte erweitert werden.
   - Erwartete Lösungen: nur die 252 desarguesschen bei `o = 1158`.
   - Der Wert einer solchen Teilaussage ist begrenzt: 8,6 % der Transversalen.
3. **Option C:** Teilergebnis T (nur Partner mit nichttrivialer Translationssymmetrie) wie bei `p = 11` §5.1. `netz trans` ist noch nicht auf `p = 13` übertragen; den Aufwand habe ich nicht gemessen.
4. **Theorie zuerst:** Nach §5 lohnt eine Rechnung für die volle Frage bei `p = 13` erst mit einer Linienbeschränkung auf etwa 10 %. Ohne sie bleibt `p = 13` offen.

## 7. Belegart

| Aussage | Belegart |
|---|---|
| Zahlen Stufe 1–2 (`1 030 367` / `79 259` / 1 163 / 117 / `1 112 086 680` / `1 462 313`) | Rechnung, ein Programm (`netz13`). Die Routinen sind bei `p = 7, 11` gegen `netz.c` gleich; die Transversalenzahl stimmt mit OEIS A006717 überein |
| `netz13` = `netz.c` (Suchbaum) | Rechnung auf allen verglichenen Teilen (§2), dazu Argument (gleiche Mengen, Reihenfolge und Wahl). Für `p = 13` über die Positivkontrolle und die exakten Läufe gegen die Schätzung |
| Positivkontrolle `p = 13` (252 desarguessche Netze bei `o = 1158`) | Rechnung, zwei Prüfwege (Suche; unabhängige Python-Prüfung der Netze). Dass es keine weiteren Lösungen bei `o ≥ 1092` gibt, beruht auf dem einen Suchprogramm |
| Gesamtgröße `9,3·10²⁰` Knoten, Arbeit `1,7·10²⁴`, Büschelzahlen | Schätzung (Knuth, 3 Saaten × 2 000 Pfade je `o`), an exakten Teilbäumen kontrolliert (§3) |
| Zeit `1,4–2,1·10¹²` Thread-h | Hochrechnung aus Schätzung und Messung (ns je Eintrag an zwei Stellen gemessen) |
| Kosten der Dreierbüschel (`≈ 3·10³` Thread-h) | Abschätzung (Listengrößen × gemessene ns je Eintrag), nicht je Stufe gemessen |
| „Nr. 343 als Abschneideregel bringt nichts“ | Schätzung (Knoten mit vollständiger Klasse im Schätzer) und Argument (Zyklizität erst an der ganzen Klasse prüfbar) |
| „Symmetrie bringt höchstens einen kleinen Faktor“ | Argument, nicht gerechnet |
| Teilklassen O(401), O(363): Kosten | Schätzung je `o` aufsummiert, nicht gelaufen |

## 8. Laufprotokoll

Hardware für alle Läufe: Intel Xeon @ 2,30 GHz, 4 Threads, 15 GB RAM; gcc 13.3, Python 3.13. Keine Zielzelle `CA(N; t, k, v)`, kein Array. „Bestwert“ entfällt.

| Datum/Phase | Lauf-ID | Ziel | Modus | Parameter, Saat | Zeit (Wanduhr) | Durchsatz | Ergebnis | Belegart |
|---|---|---|---|---|---|---|---|---|
| 21.12., Abgleich | `P13M-GLEICH` | `netz13` = `netz.c` an `p = 7, 11`; Positivkontrolle `p = 13` | `gleichheit13.sh` | Saaten 1, 3 | ≈ 4 min (zweimal) | 2,41 µs/Knoten/Thread (`p = 11`) | alles gleich; 252 desarg. Netze | Rechnung |
| 21.12., Stufen | `P13M-INFO` | Transversalen, Bahnen, Einheiten, Paare | `netz13 info 13`, `pairs 13` | — | 4 s, 11 s | — | §1 | Rechnung |
| 21.12., Schätzung | `P13M-EST` | Größe `K = 6` je `o` | `mess_est.sh 2000 s`, `s = 1, 2, 3` | 2 000 Pfade je `o` | je ≈ 7,3 min (4 Prozesse) | — | `9,3·10²⁰` Knoten, `1,7·10²⁴` Arbeit | Schätzung |
| 21.12., Stichprobe | `P13M-EINH` | Knoten je Einheit | `netz13 einh` (`o = 0, 100, 300, 470, 721`) | 200 Pfade, Saat 11 | ≈ 3 min | — | §1 | Schätzung |
| 21.12., Durchsatz | `P13M-DURCHSATZ` | µs je Knoten, ns je Eintrag | `run` mit Stichprobe/Knotenlimit | `o = 470` (jede 40.), `o = 0` (jede 2000., Limit `2·10⁷`), Einheit `(0, 58391)` | 105 s; ≈ 40 min (abgebrochen); 426 s | §3 | §3 | Messung |
| 21.12., Partner | `P13M-PARTNER` | Partnerbaum `K = 1` | `netz13 est 13 1 400 s 0` | Saaten 1, 2 | ≈ 1 min | — | `2,4·10²¹` Knoten | Schätzung |

- Rechenzeit gesamt: etwa 1,5 h Wanduhr auf 4 Threads (Schätzer 3 × 7 min, Durchsatz etwa 50 min, davon etwa 30 min in zwei abgebrochenen Läufen, Abgleich 2 × 4 min, Kleinkram).
- Zwei Durchsatzläufe bei `o = 0` liefen teilweise gleichzeitig und wurden abgebrochen; ihre späten Zeiten sind zu hoch. Verwendet sind nur Werte aus ungestörten Abschnitten (`mess/durchsatz/README.txt`).

**Vorschlag Kurzzeile für `docs/RUN_LOG.md`** (nicht eingetragen, Auftrag):
`2026-12-21 | P13-MACHBARKEIT | Opus; p=13, 9-Netz mit zykl. Tripel (K=6) | nicht tragbar: ≈9e20 Knoten, ≈2e12 Thread-h (Faktor ≈3e9 über 30×4 h×4 Thr.); O(o≥401) ≈61 Thread-h tragbar | Schätzung + Messung | [Bericht](fernziel/P13_MACHBARKEIT_OPUS.md)`

## Reproduktion

```sh
cd scripts/fernziel/p13_machbarkeit
sha256sum -c SHA256SUMS
./gleichheit13.sh > /tmp/gl13.txt 2>&1            # etwa 4 min, rc 0, letzte Zeile ALLES GLEICH
./mess_est.sh 2000 3                                 # etwa 7 min auf 4 Threads, schreibt mess/est13_s3.txt (deterministisch)
python3 auswertung.py > /tmp/hochrechnung.txt        # gleich mess/hochrechnung.txt
```

`mess/est13_s1.txt` und `s2` entstanden vor der Spalte „Arbeit“. Baum und Zufallsfolge sind dieselben; neu gerechnet enthalten sie zusätzlich die Arbeit.

## Gates

- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK.
- `python3 verifiers/test_verifiers.py`: 23/23.
- `git diff main -- verifiers/`: leer.
- `sha256sum -c scripts/fernziel/p13_machbarkeit/SHA256SUMS`: alle OK.
- Geschützte Pfade ohne Diff. Geändert ist nichts außerhalb von `docs/fernziel/P13_MACHBARKEIT_OPUS.md` und `scripts/fernziel/p13_machbarkeit/`; `p11_zyklisch/` ist unverändert.

## HANDOVER

```
branch: claude/p13-machbarkeit (von main 34cb4ab)
commit: siehe PR (Kopf des Branches)
target: p=13, K=6 (9-Netze mit zyklischem Tripel, Nr. 348 fuer p=13): Machbarkeit, Shards <= 30 x 4 h x 4 Threads
ergebnis: nicht tragbar. Schaetzung 9,3e20 Knoten, Arbeit 1,7e24 Listeneintraege = 1,4-2,1e12 Thread-h,
  Faktor 3e9-4,4e9 ueber Budget (480 Thread-h); groesste Einheit ~2e16 Knoten (Shard ~1e10). Engpass Bueschelphase:
  Dreierbueschel 4,4e9 (~3e3 Thread-h allein). Symmetrie: kleiner Faktor; Nr. 343 als Schnitt: Faktor 1 (1,6e4 von
  9,5e20 Knoten mit voller Klasse); Normierung klassenweise: schlechter (Partnerbaum 2,4e21). Tragbar: O(o>=401), ~61 Thread-h
live_record: keiner
run_log (letzte 3, unveraendert): LEAN-MDS-Q9-STUFE12, P11-VOLLLAUF, LEAN-MDS-Q9-STUFE3A (Auftrag: RUN_LOG nicht aendern)
gate_status: verifiers SHA 3/3 OK, test_verifiers 23/23, diff leer; SHA256SUMS p13_machbarkeit OK; kein Array
files: neu 20 (docs/fernziel/P13_MACHBARKEIT_OPUS.md, scripts/fernziel/p13_machbarkeit/ 19 Dateien) / geaendert keine /
  geschuetzte Pfade: leer
deviations: kein Shard-Plan (nicht tragbar); Option B O(401) nicht vorbereitet (canon.c/analyse.py nur <= 121 Punkte);
  Positivkontrolle nicht desarguessch (Evans/Pott p=13) nicht gelaufen; zwei Durchsatzlaeufe o=0 abgebrochen
  (Ueberlappung); Budget ca. 1,5 h Wanduhr auf 4 Threads; THEOREMS/RUN_LOG/STATUS/FERNZIEL/ANSAETZE unveraendert
unverified: Gesamtgroesse und Bueschelzahlen: Knuth-Schaetzung (3 Saaten, an exakten Teilen kontrolliert);
  Kosten Dreierbueschel: Abschaetzung; "Symmetrie nur kleiner Faktor": Argument; O(401)/O(363)-Kosten: Schaetzung
repro: cd scripts/fernziel/p13_machbarkeit && ./gleichheit13.sh (rc 0, ALLES GLEICH) && ./mess_est.sh 2000 3 &&
  python3 auswertung.py; Positivkontrolle sha256(sort Loesungen o>=1092) beginnt 5e9e0f6fb8f53f14
decision_question: (A) Volllauf p=13 K=6: Vorhersage 1,4-2,1e12 Thread-h, Budget 480: nicht beauftragen;
  (B) Teilergebnis O(401): 88 361 Transversalen (8,6 %), Vorhersage ~1,8e10 Knoten, ~61 Thread-h (4-5 Shards),
  erwartete Loesungen: nur 252 desarg. bei o=1158; vorher canon/analyse auf 169 Punkte erweitern;
  (C) Teilergebnis T (translationsinvariante Partner) portieren, Aufwand nicht gemessen;
  (D) Theorie: Linienbeschraenkung auf ~10 % der Transversalen (lokale Fassung von Nr. 343, Rang, Typ) vor jeder Rechnung
```
