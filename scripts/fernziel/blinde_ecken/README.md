# Blinde Ecken – Reproduktion (Kurzabnahme Claude, 19.12.2026)

- `ca464.js` (aus Dots Bericht, unverändert): `node ca464.js` → `out464.json` (2 s). Minima 3, 0, 9, 22, 19; Fallzahlen 540, 15849, 249172, 3220509, 12808552.
- `ca-dedup.patch`, `ca-dedup-nine.patch` (Dot) auf `enum686.c` = Git-Blob `0ef6f6b5…` (`scripts/fernziel/kopplung686/enum686.c`):
  `git show 0ef6f6b5dd032bf1ed3ada817a96cf3943a0d926 > enum686.c; patch -o ca-dedup.c enum686.c < ca-dedup.patch; patch -o ca-dedup-nine.c enum686.c < ca-dedup-nine.patch; cc -O3 -march=native …`
- Aufrufe und Ergebnis siehe Dots Bericht `docs/fernziel/blinde_ecken/R3_TQ_BLINDE_ECKEN_DEDUP_DOT.md`, Anhang. Nachgefahren: q = 5, k = 1–8 (Log `run_q5_k2_8.log`, k = 1 separat: under = 104, min = 136) und q = 6, k = 2–8, 10, 11: alle `under`-Zahlen und Minima wie in Dots Tabellen, überall `bad = 0`. Gesamtlaufzeit unter 2 Minuten.
- Das ist eine Reproduktion von Dots Code, keine unabhängige Neuimplementierung.
