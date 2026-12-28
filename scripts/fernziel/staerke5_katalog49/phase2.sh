#!/usr/bin/env bash
# Hauptlauf Ziel 41 ueber den Katalog in aufsteigender Klassenzahl, bis zur Frist.
# Aufruf: phase2.sh <bin-dir> <arbeitsverz.> <budget_sekunden_wand> [jobs]
# Voraussetzung: m_<id>.txt fuer alle IDs (lauf.sh ... nur_marken). Ein Eintrag gilt nur als
# erledigt, wenn z_<id>.txt vollstaendig geschrieben ist (lauf.sh schreibt erst .tmp).
set -euo pipefail
B=$1; O=$2; BUD=$3; J=${4:-2}
cd "$(dirname "$0")"
DL=$(( $(date +%s) + BUD )); echo "$DL" > "$O/frist"
for f in "$O"/m_*.txt; do id=${f##*/m_}; id=${id%.txt}; echo "$(awk 'NR==1{print $4}' "$f") $id"; done |
  sort -k1,1n -k2,2V | awk '{print $2}' > "$O/reihenfolge.txt"
xargs -P "$J" -I{} sh -c '[ "$(date +%s)" -lt "$(cat '"$O"'/frist)" ] || exit 0; [ -s '"$O"'/z_{}.txt ] && exit 0; t0=$(date +%s.%N); ./lauf.sh '"$B $O"' {}; echo "{} $(echo "$(date +%s.%N) - $t0" | bc)" >> '"$O"'/zeit_z41.txt' < "$O/reihenfolge.txt"
