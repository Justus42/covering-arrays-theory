#!/usr/bin/env bash
# collect.sh SRC_OUT_DIR DEST   copy run artefacts (status, hashes, checker
# output, gzipped solver log, small proofs) into DEST and print a summary.
set -euo pipefail
src=$1; dst=$2
mkdir -p "$dst"
for s in "$src"/*.status; do
  [[ -e $s ]] || continue
  p=${s%.status}; n=$(basename "$p")
  cp "$s" "$dst/"
  for ext in cnfsha lrat.sha256 check lrat.note; do
    [[ -e $p.$ext ]] && cp "$p.$ext" "$dst/"
  done
  [[ -e $p.log ]] && gzip -9 -c "$p.log" > "$dst/$n.log.gz"
  if [[ -e $p.lrat.xz ]] && (( $(stat -c %s "$p.lrat.xz") <= 52428800 )); then
    cp "$p.lrat.xz" "$dst/"
  fi
done
cat "$dst"/*.status | sed 's/ lrat_sha256=[0-9a-f]*//' | sort
