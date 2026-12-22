#!/usr/bin/env bash
# Reproduktion zu docs/fernziel/T4_STRUKTUR_FABLE.md.
#   ./run_all.sh          check.py (nur Standardbibliothek)
#   ./run_all.sh sat      kurze Piloten (python-sat), ca. 2 min
#   ./run_all.sh cert     DRUP-Beweise fuer die UNSAT-Befunde, drat-trim
#   ./run_all.sh lang     Laeufe mit Budget, die ohne Ergebnis endeten
set -euo pipefail
cd "$(dirname "$0")"
mode=${1:-check}
case "$mode" in
check)
  python3 check.py
  ;;
sat)
  python3 pilot_mp.py 3
  python3 pilot_mp.py 5 --no-p2
  python3 pilot_mp.py 5
  python3 pilot_mp.py 5 --no-p2 --solver glucose4
  python3 pilot_mp.py 5 --solver glucose4
  python3 pilot_plus.py 3
  python3 pilot_plus.py 5
  python3 pilot_plus.py 7
  python3 pilot_plus.py 7 --d
  python3 pilot_plus.py 7 --d --dmax 4
  python3 pilot_grp.py 5 2
  python3 pilot_grp.py 7 3
  python3 pilot_grp.py 9 2x2 --cyc
  python3 pilot_grp.py 9 4 --cyc
  python3 pilot_bin.py 5
  python3 pilot_bin.py 9
  for c in 0 1; do
    for add in "" def pol pol,trans; do
      python3 pilot_pol.py 7 --sym 4 --case $c --add "$add"
    done
  done
  python3 pilot_pol.py 5 --sym 1 --add pol,trans
  python3 pilot_pol.py 3 --sym 1 --add pol,trans
  ;;
cert)
  OUT=${OUT:-$(pwd)/out}
  mkdir -p "$OUT"
  if [[ ! -x $OUT/drat-trim/drat-trim ]]; then
    git clone -q https://github.com/marijnheule/drat-trim.git "$OUT/drat-trim"
    (cd "$OUT/drat-trim" &&
      git checkout -q 2e3b2dc0ecf938addbd779d42877b6ed69d9a985 &&
      make >/dev/null 2>&1)
  fi
  run() { # name script args...
    local name=$1; shift
    python3 "$@" --solver glucose4 --cnf "$OUT/$name.cnf" \
      --proof "$OUT/$name.drup"
    "$OUT/drat-trim/drat-trim" "$OUT/$name.cnf" "$OUT/$name.drup" \
      -t 3000 | tr -d '\r' | grep -E '^s '
    echo "cnf_sha256 $name $(sha256sum < "$OUT/$name.cnf" | cut -d' ' -f1)"
  }
  run mp5_bh      pilot_mp.py 5 --no-p2
  run mp5_bhp2    pilot_mp.py 5
  run plus5       pilot_plus.py 5
  run plus7_d     pilot_plus.py 7 --d
  if [[ "${NOSYM:-0}" == 1 ]]; then   # 302 MB Beweis, ca. 2 min
    run mp5_bh_nosym pilot_mp.py 5 --no-p2 --no-sym
  fi
  ;;
lang)
  # Ergebnisse in T4_STRUKTUR_FABLE.md, Abschnitt 7: alle ohne Befund.
  timeout 3000 python3 pilot_mp.py 7 --conf 40000000 || echo "Zeitlimit"
  timeout 3000 python3 pilot_mp.py 7 --no-p2 --conf 40000000 || echo "Zeitlimit"
  python3 pilot_plus.py 9 --conf 3000000
  timeout 300 python3 pilot_plus.py 11 --conf 3000000 || echo "Zeitlimit"
  timeout 900 python3 pilot_plus.py 9 --d --conf 8000000 || echo "Zeitlimit"
  timeout 900 python3 pilot_plus.py 11 --d --conf 8000000 || echo "Zeitlimit"
  python3 pilot_grp.py 9 4 --conf 3000000
  python3 pilot_grp.py 9 2x2 --conf 3000000
  python3 pilot_grp.py 11 5 --conf 3000000
  python3 pilot_bin.py 13 --conf 8000000
  ;;
*)
  echo "unbekannter Modus: $mode" >&2; exit 2
  ;;
esac
