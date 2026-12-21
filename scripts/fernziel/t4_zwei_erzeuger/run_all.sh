#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONOPTIMIZE=0
case "${1:-all}" in
  all|exact|sat) ;;
  *) echo "usage: $0 [all|exact|sat]" >&2; exit 2 ;;
esac
if [[ ${1:-all} != sat ]]; then
  cd "$work"
  for name in even nine five partner; do
    g++ -std=c++17 -O3 -march=native "$src/$name.cpp" -o "$name"
  done
  ./even 4
  python3 "$src/small.py"
  ./even 8
  sha256sum q8.txt
  for config in "9 2 83 332" "9 3 576 240" "9 free 933 0" "11 5 550 1100"; do
    read -r q r count moved <<< "$config"
    if [[ $q == 9 ]]; then ./nine "$r"; else ./five; fi
    sha256sum "q$q.txt"
    python3 "$src/orbits.py" "$q" "$r" < "q$q.txt" > "reps$q"
    ./partner "$q" "$count" < "reps$q"
    if (( moved )); then
      python3 "$src/move.py" "$r" < "q$q.txt" > "moving$q"
      ./partner "$q" "$moved" < "moving$q"
    fi
  done
fi
if [[ ${1:-all} != exact ]]; then
  cd "$src"
  # python-sat==1.9.dev27 (CaDiCaL 1.9.5). Limits are conflicts, not seconds.
  timeout 7200 python3 general.py 11 3000000
  timeout 1800 python3 general.py 9 1000000
  for q in 4 5 7 9 11; do timeout 600 python3 skeleton.py "$q" 20000; done
fi
