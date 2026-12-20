# R1-OBEN-MOONSHOT (Opus): Skripte

Bericht: [`docs/fernziel/R1_OBEN_MOONSHOT_OPUS.md`](../../../docs/fernziel/R1_OBEN_MOONSHOT_OPUS.md).

| Datei | Zweck |
|---|---|
| `gsa.c` | SA-Löser (`std`-C, `gcc -O2 -march=native -o gsa gsa.c -lm`): Array = `m` Bahnen unter einer Gruppe `G` + `f` freie Zeilen (+ optional `q` konstante Zeilen). Zug: ungedecktes Tupel, Zeile mit 2 (sonst 1) von 3 passenden Einträgen, beste Kandidatenzeile, SA-Annahme. Bei Erfolg: freie Zeile mit wenigsten Alleintupeln streichen, sonst Bahn mit kleinstem Verlust auflösen. Kühlplan zeitbasiert (`GSA_CYC`). |
| `groups.py` | Erzeuger der Gruppen (`grp/*.txt`): Symboltranslation, `AGL(1,q)` auf Symbolen, `AGL(1,8)`/`AGL(1,9)` auf Spalten, Frobeniusgruppen, Zyklen. |
| `feasibility.py` | Machbarkeitsrechnung je Gruppe: Ordnung, Bahnen auf Spaltentripeln, Tupelklassen (Burnside), Variablen, Deckungsquote. |
| `coset_seed.py` | Phase-6A-Coset-Lift (R1_OBEN §2.3) für `q` prim als Bahnenstart unter `G_q` (z-Translation auf den `q` Auswertungsspalten). |
| `mkstart.py`, `mkstart_orb.py` | Startdateien: Tabellen-Array minus eine Zeile bzw. minus eine `G9`-Bahn. |
| `uniq.py` | Alleintupel je Zeile. |
| `lns.py` | LNS mit CP-SAT (OR-Tools 9.15): `r` Zeilen frei, Zahl ungedeckter Tupel minimieren. |
| `screen_q7.sh`, `screen_q7b.sh`, `post.sh`, `orb9.sh`, `desc7.sh`, `chain2.sh` | Laufskripte (Parameter und Seeds wie im Bericht; `screen_q7.sh` wurde nach dem ersten Viererblock abgebrochen, der Rest lief mit `screen_q7b.sh`). |
| `start/` | Tabellen-Arrays aus ca-tools `f6173ec` (Eingabe) und Startdateien. |
| `out/` | Logs, Gate-0-Arrays, Endzustände. |

`SHA256SUMS` deckt Code, Startdateien und Logs ab (`sha256sum -c SHA256SUMS`).
