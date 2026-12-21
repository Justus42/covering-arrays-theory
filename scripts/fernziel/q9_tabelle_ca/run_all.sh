#!/usr/bin/env bash
# Teil A (Tabelle q = 9) und Teil B (CAN(t, 11, 9), t = 4..7). Aufruf: ./run_all.sh > output.txt 2>&1
# Voraussetzungen: gcc, nauty/Traces (dreadnaut), Python 3 mit numpy, sympy, scipy. Dauer etwa 15 min auf 4 Kernen.
# Nutzt die Programme aus ../mds_q9_t7 unverändert (Verweise in work/, siehe setup_work.sh).
set -euo pipefail
cd "$(dirname "$0")"
t0=$(date +%s)
echo "# q9_tabelle_ca $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD)"
echo "# Hardware: $(lscpu | grep 'Model name' | sed 's/ \+/ /g'), $(nproc) Threads; $(dreadnaut --version 2>&1 | head -1 || true)"
echo "# EW-Daten: $(cd ../mds_q9_t7/data && sha256sum maxMOLS9.4.txt maxMOLS9.5.txt | tr '\n' ' ')"
rm -rf work && ./setup_work.sh
cd work
export PYTHONPATH=$PWD
step() { echo; echo "===== $* ====="; local s=$(date +%s.%N); "$@"; echo "[Dauer $(echo "$(date +%s.%N) - $s" | bc) s]"; }
# Teil A
step python3 gen_classes.py
step python3 table.py
step python3 -c "
from gf9lin import rs
from additive import additive
print('Positivkontrolle Additivität (lineare Codes):')
for k in (2, 3): print('  RS [10,%d]:' % k, additive(rs(k), 10, k))
print('  RS [10,2] auf 6 Spalten:', additive([w[:6] for w in rs(2)], 6, 2))"
# Teil B
step python3 mu_run.py
step python3 mu2.py
step python3 satzb.py
# Grenze der Methode Satz B_3: explizite Gegenspieler-Konfigurationen
step python3 adv3_upper.py
echo; echo "# Gesamtdauer $(( $(date +%s) - t0 )) s"
