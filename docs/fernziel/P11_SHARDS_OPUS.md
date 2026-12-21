# p = 11: Suche beschleunigt und für parallele Läufe aufgeteilt

21.12.2026 · Opus (Claude Code) · Branch `claude/p11-shards` (von `main` `bc925e2`) · Code: [`scripts/fernziel/p11_zyklisch/`](../../scripts/fernziel/p11_zyklisch/) (`netz.c`, `volllauf/`, `SHA256SUMS`).

Grundlage: [`P11_ZYKLISCH_7NETZ_OPUS.md`](P11_ZYKLISCH_7NETZ_OPUS.md) §4.2–4.4. Offen sind dort nur die Einheiten `o = 0` und `o = 2`.

## Ergebnis in Kürze

- **Gleicher Suchbaum, 3,4-mal schneller.** `netz.c` hat jetzt drei Zählwege (`--zaehl=alt|bit|liste`).
  - Alle drei liefern denselben Suchbaum: gleiche Lösungen, gleiche Knoten- und Lösungszahl je Einheit, gleiche Büschelzahlen. Belegt an allen bisher gerechneten Teilen und einer Stichprobe aus `o = 3` (§1).
  - Gemessen auf `o ∈ {0, 2}`, 16 Einheiten, 1,17·10⁸ Knoten: alt 9,33 µs, bit 6,50 µs, liste 2,72 µs je Knoten und Thread.
- **`bit` (§4.4 Punkt 3, wie beauftragt)** bringt allein nur Faktor 1,43, nicht 2–3.
  - Der Grund: Je Knoten kosten die vollen Bitmengen über alle 37 851 Transversalen mehr als die Zählung. Das sind 4 × 592 Wörter in `child`, in der MRV-Wahl und in der Kandidatenschleife.
  - Deshalb gibt es zusätzlich **`liste`**. Dort sind die Pools der Ergänzungsphase aufsteigende Indexlisten, gezählt wird mit denselben Bitebenen. Das ergibt Faktor 3,43. Es ist jetzt die Vorgabe.
- **Restaufwand `o = 0, 2`:**
  - Plan-Schätzung `1,717·10¹⁰` Knoten, davon `1,18·10¹⁰` für `o = 0` und `5,41·10⁹` für `o = 2`.
  - Mit `liste` sind das etwa 13 CPU-h statt etwa 44 CPU-h mit `alt` (vorher geschätzt: 51).
- **Aufteilung:** 4 Shards zu je `4,29·10⁹` geschätzten Knoten.
  - Erwartet etwa 1,0 h Wanduhr je Shard auf 4 Threads (Xeon 2,3 GHz wie hier).
  - Die Grenze von 4 h hat damit Faktor 4 Reserve.
- Die Schätzung je Einheit trifft gut. An 24 exakt gerechneten Einheiten liegt das Verhältnis exakt/Schätzung je Einheit bei 0,96–1,06 (zwei Kleinsteinheiten mit 3 Knoten ausgenommen), in der Summe bei 0,99.
- Kein Suchlauf `o = 0, 2` in diesem PR. THEOREMS, RUN_LOG, STATUS und FERNZIEL sind unverändert, wie beauftragt.

## 1. Bitweise Zählung und Gleichheitsnachweis

### 1.1 Was sich ändert

Die MRV-Wahl in der Ergänzungsphase braucht je Klasse `c` und offenem Punkt `q` die Zahl der Kandidaten von `c` durch `q`. Gewählt wird die erste Klasse mit der kleinsten Zahl, darin der kleinste Punkt mit dieser Zahl. Ist die Zahl 0, wird sofort abgebrochen.

- **alt** (unverändert): Je Kandidat werden die Bits von `Tm[t] & offen` einzeln in ein Feld `cnt[121]` gezählt.
- **bit:** Zähler in Bitebenen. `pl[i]` ist Bit `i` des Zählers aller 121 Punkte, als ein `u128`. Zwei Linien werden mit einem Volladdierer auf Ebene 0 zugleich addiert, der Übertrag läuft durch die höheren Ebenen.
  - Das Minimum über die offenen Punkte wird von der höchsten Ebene abwärts gebildet: `S ← S & ~pl[i]`, falls nicht leer.
  - Danach ist `S` die Menge der Punkte mit kleinster Zahl, und `ctz(S)` ist der kleinste davon.
  - Die Wahl `(c, q)` und der Rückgabewert sind damit dieselben wie bei `alt`.
- **liste:** wie `bit`, aber die Pools der Ergänzungsphase sind aufsteigende Indexlisten statt Bitmengen über alle `nT = 37 851` Transversalen.
  - Das Filtern beim Kind (`D[u]` bzw. `E[u]`) geht über die Liste, nicht über 592 Wörter.
  - Die Kandidaten werden in derselben aufsteigenden Reihenfolge durchlaufen. Also entsteht derselbe Suchbaum, und im Schätzmodus wird dieselbe Zufallsfolge verbraucht.
  - Die Büschelphase arbeitet weiter mit Bitmengen. Ihre Vorwärtsprüfung nutzt die Zählung `bit`.

### 1.2 Nachweis (`volllauf/gleichheit.sh` → `volllauf/gleichheit.txt`)

Jede Zeile wurde mit allen drei Wegen gerechnet. Verglichen wurden die Lösungsmenge (sortiert, SHA-256), Knoten und Lösungen je Einheit (aus dem Journal), die Büschelzahlen und, wo vorhanden, die alten Protokolle.

| Teil | Umfang | alt = bit = liste | gegen alte Protokolle |
|---|---|---|---|
| `p = 7`, `K = 1..5`, alle `o` | wie `run_all.sh` | ja (Knoten 222/100/147/137/69, Lösungen 41/5/6/4/1) | gleich `output.txt` |
| `p = 11`, `K = 4`, `o = 14..62` | 809 Einheiten, 1 654 161 Knoten | ja, je Einheit | Knoten und Lösungen je `o` gleich `teillauf/run.err`; die 56 Lösungen gleich `teillauf/loes_o3.txt` |
| `p = 11`, `o = 3`, Stichprobe | jede 40. Einheit: 25 Einheiten, 58 974 407 Knoten | ja, je Einheit | — (der Teillauf hat nur Summen je `o`) |
| Knuth-Schätzer `netz est 11 4 100 1` | alle `o` | gleiche Ausgabe bis auf die Zeitangabe | — |
| `p = 11`, `o ∈ {0, 2}`, Stichprobe | jede 145. Einheit: 16 Einheiten, 116 814 824 Knoten | ja, je Einheit | — |

Zusätzlich verglichen, nicht im Skript:
- Die 8 Einheiten einer Testaufteilung (79 724 435 Knoten), alt gegen liste, je Einheit gleich.
- Laufzeit dieser Testaufteilung: alt 233 s, bit 166 s, liste 78 s Wanduhr.

### 1.3 Durchsatz

Hardware: Intel Xeon @ 2,30 GHz, 4 Threads, gcc 13.3 `-O2 -march=native`.

| Messung | alt | bit | liste |
|---|---|---|---|
| `o ∈ {0, 2}`, 16 Einheiten: µs je Knoten und Thread (Summe der Einheitenzeiten / Knoten) | 9,33 | 6,50 | **2,72** |
| dasselbe: Knoten/s auf 4 Threads (Wanduhr, mit Leerlauf am Ende) | 3,53·10⁵ | 5,01·10⁵ | 1,19·10⁶ |
| `o = 3`, 25 Einheiten: Knoten/s auf 4 Threads | 4,07·10⁵ | 5,94·10⁵ | 1,29·10⁶ |
| `o ≥ 14` (kleine Pools): Knoten/s auf 4 Threads | 3,70·10⁵ | 5,21·10⁵ | 8,23·10⁵ |

Faktor gegen `alt` auf `o ∈ {0, 2}`: bit 1,43, liste 3,43.

## 2. Aufteilung

### 2.1 Einheiten und Plan

- **Einheiten.** Eine Einheit ist `(o, g_2)` mit `o ∈ {0, 2}`. `g_2` läuft über die Ursprungsgraphen mit `minTyp ≥ o`, die `rep(o)` nur im Ursprung treffen. Es sind 1 215 Einheiten für `o = 0` und 1 097 für `o = 2`, zusammen 2 312.
- **Plan** (`netz plan 11 4 2000 1 4 volllauf/plan.txt 0 2 4`, 204 s):
  - Knuth-Schätzer mit 2 000 Pfaden je Einheit. Die Saat je Einheit hängt nur von `(seed, o, g_2)` ab, also ist der Plan unabhängig von der Thread-Reihenfolge.
  - Verteilung LPT: absteigend nach Schätzung, jeweils auf die leichteste Shard. Gleichstände werden nach `(o, g_2)` und der kleinsten Shard-Nummer entschieden.
  - `plan.txt` ist committet. Die Shards lesen nur diese Datei.
- **`netz run … 0 2 --plan=volllauf/plan.txt --shard=k --journal=…`**
  - prüft den Plan gegen die Einheitenmenge (jede genau einmal, keine fremde);
  - rechnet nur die Einheiten von Shard `k`, größte zuerst;
  - schreibt je fertiger Einheit erst die Lösungen (`S o g2 …`), dann `U o g2 Knoten Lösungen Sekunden` ins Journal.
- **Wiederaufnahme.** Derselbe Befehl überspringt erledigte Einheiten und schneidet einen unvollständigen Schwanz ab.
  - Getestet: Abbruch nach 2 von 3 Einheiten und eine angehängte kaputte Zeile, danach Neustart. Ergebnis: 3 Einheiten, jede einmal.

| Shard | Einheiten (`o=0` / `o=2`) | geschätzte Knoten | größte Einheit | erwartete Wanduhr (4 Threads, 1,19·10⁶ Knoten/s) |
|---|---|---|---|---|
| 0 | 536 (275 / 261) | 4,29·10⁹ | 3,3·10⁷ | ≈ 1,0 h |
| 1 | 590 (308 / 282) | 4,29·10⁹ | 3,3·10⁷ | ≈ 1,0 h |
| 2 | 632 (361 / 271) | 4,29·10⁹ | 3,2·10⁷ | ≈ 1,0 h |
| 3 | 554 (271 / 283) | 4,29·10⁹ | 3,2·10⁷ | ≈ 1,0 h |

### 2.2 Warum 4 Shards

- Erwartet sind 1,0 h je Shard. Die Grenze ist 4 h.
- Die Reserve deckt Folgendes ab:
  - eine langsamere Cloud-Maschine, etwa wenn die 4 Threads nur 2 echte Kerne sind;
  - den Schätzfehler: je Einheit ±5 %, in der Summe über die 24 Prüfeinheiten 0,99;
  - die 8 s Vorberechnung.
- 2 Shards hätten nur Faktor 2 Reserve, deshalb 4.
- Reicht die Zeit trotzdem nicht: einfach eine neue Sitzung mit demselben Befehl starten (Journal). Dazu muss das Journal vorher committet und gepusht sein.

### 2.3 Dateien je Shard (`volllauf/shard.sh <k> [threads]`)

Jede Shard schreibt nur nach `scripts/fernziel/p11_zyklisch/volllauf/shard_<k>/`:

| Datei | Inhalt |
|---|---|
| `journal.txt` | Rohjournal (Wiederaufnahme) |
| `einheiten.txt` | je Einheit: `o g2 Knoten Lösungen Sekunden`, sortiert |
| `loesungen.txt` | Lösungen, 4 Wörter je Zeile, sortiert, Format wie `teillauf/loes_o3.txt` |
| `lauf.out`, `lauf.err` | Summen, Fortschritt je `o`, Zählweg, Durchsatz |
| `meta.txt` | Shard, `N`, Einheiten, Knoten, Lösungen, CPU-s, Wanduhr, Threads, Plan- und `netz.c`-SHA-256, Commit, CPU, gcc |
| `SHA256SUMS` | über die sechs Dateien oben |

`shard.sh` prüft vorher `SHA256SUMS` des Programmverzeichnisses. Es bricht mit Fehler ab, wenn nicht alle Einheiten der Shard im Journal stehen. Die Shard-PRs ändern nichts außerhalb von `shard_<k>/` und kollidieren daher nicht.

### 2.4 Zusammenführung (`volllauf/zusammen.sh > volllauf/zusammen.txt 2>&1`)

`zusammen.py` (nur Standardbibliothek, nutzt `analyse.py` und `canon.c`) prüft:

1. `SHA256SUMS` jeder Shard. In `meta.txt` müssen die SHA-256 von `netz.c` und `plan.txt` gleich den Dateien im Repo sein.
2. **Abdeckung.**
   - Die Einheitenmenge wird in Python unabhängig neu aufgezählt: Transversalen, `H_0`-Bahnen mit gleicher Nummerierung, `minTyp`, Büschelbedingung. Ergebnis: 37 851 / 3 441 / Bahnlängen `3¹ 6³ 30⁴ 60⁵⁵` / 1 215 + 1 097 Einheiten.
   - Sie muss gleich der Menge im Plan sein, und jede Einheit steht genau einmal in genau der Shard, der der Plan sie zuweist.
3. **Summen** je `o` und gesamt (Knoten, Lösungen, Sekunden) und das Verhältnis zur Plan-Schätzung.
4. **Lösungen.**
   - Die Vereinigung wird nach `volllauf/loesungen_o0_2.txt` geschrieben, mit SHA-256.
   - Die Zahl muss je Shard zur Einheitenliste passen.
   - Auswertung mit `analyse.report`: Gültigkeit, kanonische Form und `|Aut|` (`canon.c`), zyklische Tripel W/A/R, Paarzwang, desarguessch D1/D2.
5. **Gesamtbild** zusammen mit `teillauf/loes_o3.txt` (`o ≥ 3`), also alle 7-Netze mit Ankern bis auf `H`. Danach die Aussage, ob es nicht desarguessche Klassen oder Klassen ohne Paarzwang gibt.

Getestet an einer Testaufteilung (600 Shards, eine gerechnet, `--teilweise`):
- Positiv: Python-Einheiten gleich Plan; Gesamtbild aus dem Teillauf mit 56 Netzen, 2 Klassen, beide desarguessch, wie im Bericht §5.2.
- Negativkontrollen, alle mit Abbruch und Meldung:
  - eine Datei nach der Prüfsumme verändert → „SHA-256 falsch“;
  - eine Shard-Kopie unter fremder Nummer → „Einheit gehört laut Plan zu Shard 597“;
  - fehlende Shard ohne `--teilweise` → „Shard 0 fehlt“.

## 3. Belegart

| Aussage | Belegart |
|---|---|
| `alt`, `bit` und `liste` liefern denselben Suchbaum | Rechnung auf allen gerechneten Teilen, je Einheit verglichen (§1.2); dazu Argument §1.1 (gleiche Wahl `(c, q)`, gleiche Reihenfolge). Für `o = 0, 2` ist das nur an der Stichprobe gerechnet |
| Durchsatz, Faktor 3,43 | Messung, eine Maschine (§1.3) |
| Restaufwand `1,72·10¹⁰` Knoten, etwa 13 CPU-h | Schätzung (Knuth, 2 000 Pfade je Einheit), an 24 exakten Einheiten kontrolliert |
| ≈ 1 h je Shard | Hochrechnung aus Messung und Schätzung |

## 4. Gates

- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK.
- `python3 verifiers/test_verifiers.py`: 23/23.
- `git diff main -- verifiers/`: leer.
- `sha256sum -c scripts/fernziel/p11_zyklisch/SHA256SUMS`: alle OK.
- Geänderte Dateien:
  - `netz.c` (neu: Zählwege, `plan`, Shard, Journal, Stichprobe; der alte Weg ist als `--zaehl=alt` unverändert);
  - `SHA256SUMS`;
  - neu `volllauf/`: `plan.txt`, `plan.out`, `shard.sh`, `zusammen.py`, `zusammen.sh`, `gleichheit.sh`, `gleichheit.txt`.
- `run_all.sh`, `output.txt` und `teillauf/` sind unverändert. `run_all.sh` läuft jetzt mit der Vorgabe `liste`. Die verglichenen Zeilen von `output.txt` bleiben gleich (§1.2).

## Reproduktion

```sh
cd scripts/fernziel/p11_zyklisch
sha256sum -c SHA256SUMS
volllauf/gleichheit.sh > /tmp/gl.txt 2>&1      # etwa 18 min auf 4 Threads; endet mit rc 0, sonst Zeile UNGLEICH
work/netz plan 11 4 2000 1 4 /tmp/plan.txt 0 2 4  # etwa 3,5 min; work/netz übersetzt gleichheit.sh
cmp /tmp/plan.txt volllauf/plan.txt                # Plan ist deterministisch (nachgerechnet: gleich)
```

## HANDOVER

```
branch: claude/p11-shards (von main bc925e2)
commit: siehe PR (Kopf des Branches)
target: p=11, K=4, o in {0,2}: Suche beschleunigen, in Shards aufteilen (kein Suchlauf hier)
ergebnis: netz.c --zaehl=alt|bit|liste, gleicher Suchbaum (p=7 alle K, o>=14, Stichproben o=3 und o=0,2, est);
  o=0,2: alt 9,33 / bit 6,50 / liste 2,72 us je Knoten und Thread; Plan 4 Shards x 4,29e9 Knoten, je ca. 1,0 h auf 4 Threads
live_record: keiner
run_log (letzte 3): unverändert (Auftrag: RUN_LOG nicht ändern)
gate_status: verifiers SHA 3/3 OK, test_verifiers 23/23, diff leer; SHA256SUMS p11_zyklisch OK; kein Array
files: neu docs/fernziel/P11_SHARDS_OPUS.md, p11_zyklisch/volllauf/ (7 Dateien) / geaendert p11_zyklisch/netz.c,
  p11_zyklisch/SHA256SUMS / geschuetzte Pfade: leer
deviations: bit allein Faktor 1,43 statt 2-3; daher zusaetzlich Weg liste (Faktor 3,43), Vorgabe;
  Budget: gleichheit.sh 18 min, Messungen/Tests ca. 25 min, Plan 3,5 min (4 Threads); kein Shard voll gerechnet
unverified: Gleichheit fuer o=0,2 nur an Stichprobe (16+8 Einheiten) gerechnet, sonst Argument §1.1;
  Laufzeit je Shard ist Hochrechnung (Messung + Knuth-Schaetzung), keine volle Shard gemessen
repro: cd scripts/fernziel/p11_zyklisch && volllauf/gleichheit.sh  (rc 0); plan.txt sha256 cab9c51adc5fa239...
decision_question: (A) 4 Shards parallel (je ca. 1 h, Grenze 4 h), dann Zusammenfuehrung; Vorhersage nach p=7, T, O:
  nur desarguessche Netze, Loesungen o=0,2: 0; (B) 2 Shards (je ca. 2 h, Reserve Faktor 2); (C) eine Maschine, alle
  4 Shards nacheinander (ca. 4 h)
```
