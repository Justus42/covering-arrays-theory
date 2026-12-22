#!/usr/bin/env bash
# t = 4 SAT runs (Opus).  Usage, from this directory:
#   ./tools.sh                      build pinned CaDiCaL/Kissat/drat-trim/cake_lpr
#   ./run_all.sh controls           positive controls, case check (minutes)
#   ./run_all.sh neg                negative controls q = 4,5,7,8 with LRAT + DRAT
#   ./run_all.sh job MODEL Q SYM CASE SECONDS   one certified run
#   ./run_all.sh jobs "MODEL Q SYM CASE SECONDS" ...   several, PAR at once
#   ./run_all.sh q9 [SECONDS]       all cases of both models at q = 9
#   ./run_all.sh q11 [SECONDS]      all cases of both models at q = 11
# Results go to ${OUT:-./out}.  Proofs are streamed into cake_lsr.
set -euo pipefail
cd "$(dirname "$0")"
export TOOLS=${TOOLS:-$PWD/tools}
export CADICAL=$TOOLS/cadical/build/cadical
OUT=${OUT:-$PWD/out}
mkdir -p "$OUT"
PAR=${PAR:-4}

job() { # model q sym case seconds
  local m=$1 q=$2 s=$3 c=$4 t=$5 n="$1$2_s$3_c$4"
  python3 encode.py "$m" "$q" --sym "$s" --case "$c" --out "$OUT/$n.cnf" 2>/dev/null
  echo "cnf $n sha256=$(sha256sum < "$OUT/$n.cnf" | cut -c1-64)" > "$OUT/$n.cnfsha"
  ./solve_cert.sh "$OUT/$n.cnf" "$OUT/$n" "$t"
  rm -f "$OUT/$n.cnf"
}
export -f job

ncases() { python3 encode.py --list-cases "$2" | grep -c "^$1 "; }

case "${1:-}" in
  controls)
    python3 cases_check.py 5 7 9 11
    python3 controls.py genuine
    for m in one two skel pairs; do for s in 0 1 2 3 4; do
      python3 controls.py free "$m" 3 "$s"; done; done
    python3 controls.py harmonic 5 7 9 11
    # Astra's C5 colourings (q = 11), regenerated from t4_zwei_erzeuger
    g++ -std=c++17 -O3 -march=native ../t4_zwei_erzeuger/five.cpp -o "$OUT/five"
    (cd "$OUT" && ./five > /dev/null && sha256sum q11.txt)
    python3 controls.py c5 "$OUT/q11.txt" 20
    python3 controls.py symtest 5 7 9 11
    ;;
  neg)
    for q in ${NEGQ:-4 5 7 8}; do
      for m in two skel; do
        s=1; [[ $((q % 2)) == 1 ]] && s=4
        for ((c = 0; c < $( [[ $s == 4 ]] && ncases $m $q || echo 1); c++)); do
          n="neg_$m${q}_s${s}_c$c"
          python3 encode.py $m $q --sym $s --case $c --out "$OUT/$n.cnf" 2>/dev/null
          echo "cnf $n sha256=$(sha256sum < "$OUT/$n.cnf" | cut -c1-64)" > "$OUT/$n.cnfsha"
          ./solve_cert.sh "$OUT/$n.cnf" "$OUT/$n" 3600
          # second, independent check: DRAT + drat-trim (backward)
          "$CADICAL" -q "$OUT/$n.cnf" "$OUT/$n.drat" > /dev/null || true
          echo "drat-trim $n: $("$TOOLS/drat-trim/drat-trim" "$OUT/$n.cnf" "$OUT/$n.drat" -t 20000 | tr '\r' '\n' | grep -a '^s ')" | tee -a "$OUT/$n.status"
          rm -f "$OUT/$n.drat"
        done
      done
      # one-generator model: UNSAT exactly at 4 and 5 (Astra: hand proofs)
      if (( q <= 5 )); then
        n="neg_one${q}_s1_c0"
        python3 encode.py one $q --sym 1 --out "$OUT/$n.cnf" 2>/dev/null
        echo "cnf $n sha256=$(sha256sum < "$OUT/$n.cnf" | cut -c1-64)" > "$OUT/$n.cnfsha"
        ./solve_cert.sh "$OUT/$n.cnf" "$OUT/$n" 600
      fi
    done
    ;;
  job)
    job "$2" "$3" "$4" "$5" "$6"
    ;;
  jobs)  # jobs "MODEL Q SYM CASE SECONDS" ...  (PAR in parallel)
    shift; printf '%s\n' "$@" | xargs -P "$PAR" -L 1 bash -c 'job "$@"' _
    ;;
  q9|q11)
    q=${1#q}; t=${2:-14400}
    for m in two skel; do for ((c = 0; c < $(ncases $m $q); c++)); do
      echo "$m $q 4 $c $t"; done; done |
      xargs -P "$PAR" -L 1 bash -c 'job "$@"' _
    ;;
  *)
    sed -n '2,10p' "$0"; exit 2 ;;
esac
