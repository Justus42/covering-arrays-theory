#!/usr/bin/env bash
# Datensatz MDS q = 9 (d >= 5): Prüfung. Aufruf: ./run_all.sh > output.txt 2>&1
# Braucht nur Python 3 (Standardbibliothek); für die optionale Gegenprobe P9 zusätzlich gcc (verifiers/ca_verify.c, nur gelesen).
set -euo pipefail
cd "$(dirname "$0")"
t0=$(date +%s)
echo "# data/mds_q9 $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD 2>/dev/null || echo -)"
echo "# Hardware: $(lscpu 2>/dev/null | grep 'Model name' | sed 's/ \+/ /g'), $(nproc) Threads; $(python3 --version)"
step() { echo; echo "===== $* ====="; local s=$(date +%s); "$@"; echo "[Dauer $(( $(date +%s) - s )) s]"; }
step sha256sum -c --quiet SHA256SUMS
echo "SHA256SUMS: alle Dateien ok"
step python3 check_mds_q9.py
step python3 kontrollen.py
step python3 abgleich_literatur.py
# P9 (optional): jede Wortliste ist ein CA(9^k; k, n, 9) = OA vom Index 1; Gegenprobe mit dem Repo-Verifier.
if command -v gcc >/dev/null && [ -f ../../verifiers/ca_verify.c ]; then
  tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
  gcc -O2 -pthread -o "$tmp/ca_verify" ../../verifiers/ca_verify.c
  echo; echo "===== P9 ca_verify (Stärke k, v = 9) auf allen Wortlisten ====="
  s=$(date +%s); nok=0; nbad=0
  for f in codes/*.txt.gz; do
    id=$(basename "$f" .txt.gz); k=${id:4:1}
    zcat "$f" > "$tmp/a.txt"
    if "$tmp/ca_verify" "$tmp/a.txt" "$k" 9 >/dev/null 2>&1; then nok=$((nok+1)); else nbad=$((nbad+1)); echo "  FEHLER $id"; fi
  done
  echo "ca_verify: $nok bestanden, $nbad nicht bestanden  [Dauer $(( $(date +%s) - s )) s]"
  [ "$nbad" -eq 0 ]
fi
echo; echo "# Gesamtdauer $(( $(date +%s) - t0 )) s"
