# Zweitprüfung F1, F3, F4-A

Bericht: [`docs/fernziel/R3_TQ_ZWEITPRUEFUNG_F_SONNET.md`](../../../docs/fernziel/R3_TQ_ZWEITPRUEFUNG_F_SONNET.md).

- `f1_scan.c`, `f1_crosscheck.py`: F1 (direkte `m`-Schleife; Python-Großzahlen bis `q = 400`).
- `cnf.py`, `f3_gen.py`, `f3_check.py`: F3-Kodierung und Zeugenprüfer.
- `f4a_gen.py`, `f4a_check.py`: F4-A-Kodierung und Zeugenprüfer (Profil W2, Kerne).
- `controls.py`: Positiv- und Negativkontrollen.
- `run_all.sh`: alles neu rechnen (`KISSAT`, `DRATTRIM`, `WORK` setzen).
- `logs/`: Rohausgaben; `data/`: Zeugen der Quelle, kleiner DRAT-Beweis; `SHA256SUMS_cnf_drat.txt`: Hashes aller CNFs und DRAT-Beweise.
- `CA_33_3_6_3_catools_0030f9b.txt`: ca-tools-Array am Commit `0030f9bd` (Git-Blob `5f5e497a`).
