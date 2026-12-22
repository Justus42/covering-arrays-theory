#!/usr/bin/env bash
# collect.sh SRC DEST : copy run artefacts (status, CNF hash, LRAT hash, checker
# output, gzipped solver log) to DEST and write DEST/certificates.txt.
# Cube-and-conquer directories SRC/*_cnc (cnc.sh) go to DEST/<name>/ with
# their cubes (cubes.icnf); one line per cube and per completeness run (taut).
set -euo pipefail
src=$1; dst=$2; mkdir -p "$dst"
copy() { # status-file target-dir
  local s=$1 d=$2 p=${1%.status} n
  n=$(basename "$p")
  cp "$s" "$d/"
  for ext in cnfsha lrat.sha256 check lrat.note drattrim; do [[ -e $p.$ext ]] && cp "$p.$ext" "$d/"; done
  [[ -e $p.log ]] && gzip -9 -n -c "$p.log" > "$d/$n.log.gz"
  return 0
}
shopt -s nullglob
for s in "$src"/*.status; do copy "$s" "$dst"; done
for c in "$src"/*_cnc; do
  [[ -d $c ]] || continue
  d="$dst/$(basename "$c")"; mkdir -p "$d"
  for s in "$c"/*.status; do copy "$s" "$d"; done
  for f in base.cnfsha cubes.icnf cubes.sha256 ncubes.txt march.log; do [[ -e $c/$f ]] && cp "$c/$f" "$d/"; done
done
line() { # status-file name
  local l; l=$(cat "$1")
  printf "%s | %s | %s | %s | %s | %s | %s\n" "$2" \
    "$(sed 's/.*result=\([A-Z]*\).*/\1/' <<< "$l")" \
    "$(sed 's/.*check=\(.*\) conflicts=.*/\1/' <<< "$l")" \
    "$(sed 's/.*conflicts=\([0-9?]*\).*/\1/' <<< "$l")" \
    "$(sed 's/.*cpu=\([0-9.?]*\).*/\1/' <<< "$l")" \
    "$(sed 's/.*sha256=//' "${1%.status}.cnfsha")" \
    "$(sed 's/.*lrat_sha256=\([0-9a-f/n]*\).*/\1/' <<< "$l")"
}
{
  echo "# case | result | cake_lsr | conflicts | cpu_s | cnf_sha256 | lrat_sha256 (uncompressed binary LRAT stream)"
  for s in "$dst"/*.status; do line "$s" "$(basename "${s%.status}")"; done
  for d in "$dst"/*_cnc; do
    [[ -d $d ]] || continue
    n=$(basename "$d"); k=$(cat "$d/ncubes.txt")
    v=$(grep -l "check=VERIFIED UNSAT" "$d"/cube*.status | wc -l)
    t=$(grep -c "check=VERIFIED UNSAT" "$d/taut.status" || true)
    echo "# $n: $k cubes (cubes.icnf, $(cut -c1-16 "$d/cubes.sha256")…), $v verified UNSAT; completeness run taut: $([[ $t == 1 ]] && echo VERIFIED UNSAT || echo open)"
    for s in "$d"/taut.status "$d"/cube*.status; do line "$s" "$n/$(basename "${s%.status}")"; done
  done
} > "$dst/certificates.txt"
grep -c "UNSATISFIABLE | VERIFIED UNSAT" "$dst/certificates.txt" || true
