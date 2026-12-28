#!/usr/bin/env bash
# Ein Katalogeintrag: Export, Markierungsklassen (marken2), Ziel 41 (z41f, SYM=1) fuer alle Klassen.
# Aufruf: lauf.sh <bin-dir> <out-dir> <royle-id> [nur_marken]
set -euo pipefail
B=$1; O=$2; id=$3; mode=${4:-voll}
K=$(cd "$(dirname "$0")/../katalog_spreizungen_49_dot" && pwd)
python3 -I "$K/export.py" "$id" > "$O/sp_$id.txt"
if [ ! -s "$O/m_$id.txt" ]; then NAME="$id" "$B/marken2" "datei:$O/sp_$id.txt" > "$O/m_$id.txt"; fi
[ "$mode" = nur_marken ] && exit 0
SYM=1 NAME="$id" "$B/z41f" "datei:$O/sp_$id.txt" 41 < "$O/m_$id.txt" > "$O/z_$id.tmp"
mv "$O/z_$id.tmp" "$O/z_$id.txt"
