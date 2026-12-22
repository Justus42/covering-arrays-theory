# Messgerüst: Palomar-Preflight mds-q9 (`t ≤ 6`)

Gehört zu [`docs/fernziel/PALOMAR_PREFLIGHT_MDS_Q9_OPUS.md`](../../../docs/fernziel/PALOMAR_PREFLIGHT_MDS_Q9_OPUS.md).

## Inhalt

| Datei | Inhalt |
|---|---|
| `reports/{t6,s1,k4,k5,k6}.json` | Mechanik-Berichte (`mechanical-report.json`) der Preflight-Läufe 51141232477, 51141247200, 51141172975, 51141264471, 51141282092 in `Justus42/combinatorics-lean` (Commit `091dcd2`, Profil `palomar-standard-v1`, Pipeline `e54accd`). Gelesen aus dem Log des Jobs `report` |
| `getrep.sh RUN NAME` | holt das Log des Jobs `report` und schneidet das JSON zwischen den Markern heraus |
| `summ.py BERICHT` | fasst `resource_usage` je Phase, `kernel_attempts`, `warnings` und `errors` zusammen |
| `measure.sh ENTRY…` | lokaler Nachbau der Kernel-Phasen: Bau, `leanexport` mit Palomars Zielliste, optional `COMP=1` Comparator, con-ron `--jobs=2` |
| `timed.py CMD…` | Wandzeit, user/sys und maxrss der Kindprozesse (ersetzt `/usr/bin/time`) |
| `part_times.py LOG` | summiert die Lean-Modulzeiten (`Built … (Ns)`) eines Lake-Logs je Kettenschritt |
| `local/measure.log` | lokale con-ron-Läufe (s1, k4, k5, k6, t6) |
| `local/k{4,5}.conleche.log`, `local/k{4,6}.leanchecker.log` | con-leche (v4.37.0-rc2) und `leanchecker --from-export` (v4.35.0), lokal |
| `local/localbuild.log` | lokaler Vollbau `lake build Solution Additional` (Grundlage von `part_times.py`) |

## Nachlauf

Preflight (braucht Schreibrecht auf `Justus42/combinatorics-lean`, reicht bei Palomar nichts ein):

```bash
gh api -X POST repos/Justus42/combinatorics-lean/actions/workflows/palomar-preflight.yml/dispatches \
  -f ref=claude/confident-carson-bco9v1 -f 'inputs[entry]=mds-q9-t6'
./getrep.sh <RUN-ID> t6 && python3 summ.py reports/t6.json
```

Lokal: Toolchain v4.35.0 (`leanexport`, `leanchecker`) und con-ron/con-leche aus `lean-4.37.0-rc2-linux.tar.zst`. Die SHA-256 der Binärdateien müssen mit Palomars `checker-revisions.json` übereinstimmen: con-ron `ef724495…87d5de`, con-leche `4f427da7…324f06`. Die Pfade in `measure.sh` und `getrep.sh` zeigen auf das Scratchpad der messenden Session und sind anzupassen.
