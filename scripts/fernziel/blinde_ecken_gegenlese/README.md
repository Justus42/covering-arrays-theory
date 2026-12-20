# Gegenlese blinde Ecken (Nr. 277–280) – Code und Logs

Bericht: [`docs/fernziel/blinde_ecken/R3_TQ_GEGENLESE_BLINDE_ECKEN_OPUS.md`](../../../docs/fernziel/blinde_ecken/R3_TQ_GEGENLESE_BLINDE_ECKEN_OPUS.md).

| Datei | Inhalt |
|---|---|
| `ge_enum.c` | eigene Aufzählung lochfreier Dreischnitte (q = 4, 5, 6) und punktzentrierte Blindzählung (B, A, I, S); C, nur Standardbibliothek. Modi: `GE_BRUTE=1` (q = 4 ohne Reduktion), `GE_SIG=1` (Invariantenmenge), `GE_AX=1` (Achsenreduktion über kleinstes `W`), `GE_CK=c` (Negativkontrolle) |
| `blindzaehlung.py` | zweite, ebenenzentrierte Blindzählung; Zeugen, S₂-Familie, Sternmodell, globale Identitäten an `CA(328;4,6,4)` und `CA(4250;5,7,5)` |
| `schwellen.py` | Partitionsschranke `M(k)`, offene S-Bereiche je k, Endrechnungen (exakte Brüche) |
| `mk_audit.py`, `audit-nine.c` | Audit der Beschneidung `blind_proves` aus Dots `ca-dedup-nine.patch` (Schranke an jedem Knoten gegen den echten Zielwert am Blatt); `--kaputt` = Negativkontrolle |
| `run.sh` | eigene Rechnungen q = 4, 5 und q = 6, k ≤ 4 (ca. 25 min auf 4 Kernen) |
| `run_q6.sh` | eigene Aufzählung q = 6, k = 4–11 (lang: k = 5 rund 20 min je Teil, k = 9 rund 25 min; k = 6, 7, 8 im Rahmen der Gegenlese nicht zu Ende gerechnet) |
| `dot_runs.sh` | Dots Patches mit/ohne `blind_proves`, Audit, q = 5 (ca. 6 min) |
| `logs/` | alle Ausgaben; Prüfsummen in `SHA256SUMS` |

```sh
./run.sh && ./run_q6.sh && ./dot_runs.sh && sha256sum -c SHA256SUMS
```

Negativkontrollen: `logs/negativ.log` (Konstante vor `k` um 1 erhöht: Verletzungen genau an den Gleichheitsfällen q = 4, k = 2; q = 5, k = 3; q = 6, k = 4), `logs/audit_kaputt.log` (Schranke ohne den Abzug `A ≤ V₁`: ≈ 10⁶ unsound-Blätter).

`SHA256SUMS` gilt für die übernommenen Dateien; bei einer Wiederholung weichen die `sec=`-Zeilen (Laufzeit) ab, alle übrigen Zahlen sind deterministisch. Logs sind wegen der Regel `*.log` in `.gitignore` mit `git add -f` übernommen.
