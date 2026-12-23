#!/usr/bin/env bash
# t = 4: rim cases (Opus, T4_CUBES_OPUS.md).  From this directory:
#   ./run_all.sh tools                 build pinned solver/checkers (../t4_sat/tools.sh)
#   ./run_all.sh rims                  classify rims for q = 5, 7, 9 (rim.c) + independent check
#   ./run_all.sh controls              controls of the new clauses (q = 3 SAT, lemmas)
#   ./run_all.sh neg                   new encodings at q = 5, 7 (must stay UNSAT), certified
#   ./run_all.sh skel Q FIRST LAST [SECONDS]   certified rim cases FIRST..LAST of skel at q
#        (KISSAT=1: a case CaDiCaL leaves open after SECONDS goes to ./solve_kissat.sh;
#         CNC_DEPTH=d instead: split by ./cnc.sh, cubes 4 h each)
#   ./run_all.sh kis Q SECONDS IDX...  cases CaDiCaL left open: kissat + drat-trim + cake_lsr
#   ./run_all.sh job MODEL Q IDX SECONDS [extra encode options]
# Results: ${OUT:-./out}; proofs are streamed into cake_lsr (../t4_sat/solve_cert.sh).
set -euo pipefail
cd "$(dirname "$0")"
export TOOLS=${TOOLS:-$PWD/../t4_sat/tools}
OUT=${OUT:-$PWD/out}; mkdir -p "$OUT"
PAR=${PAR:-3}
RIMS=${RIMS:-$OUT}

job() { # model q idx seconds extra...   (name tag: options other than --n4 min)
  local m=$1 q=$2 i=$3 t=$4; shift 4
  local tag=$(echo " $* " | sed 's/ --n4 min / /; s/--//g; s/ //g')
  local n=$(printf "%s%d_rim%03d%s" "$m" "$q" "$i" "${tag:+_$tag}")
  if grep -qs "check=VERIFIED UNSAT" "$OUT/$n.status" "$OUT/${n}_kissat.status"; then
    echo "done $n"; return; fi
  python3 rimcases.py "$m" "$q" "$RIMS/rims$((q - 1)).txt" "$i" "$OUT/$n.cnf" "$@"
  echo "cnf $n sha256=$(sha256sum < "$OUT/$n.cnf" | cut -c1-64)" > "$OUT/$n.cnfsha"
  # CaDiCaL (LRAT streamed into cake_lsr); skipped if it already ran out of time
  [[ -e $OUT/$n.status ]] || ../t4_sat/solve_cert.sh "$OUT/$n.cnf" "$OUT/$n" "$t"
  if ! grep -q "check=VERIFIED UNSAT" "$OUT/$n.status"; then
    if [[ ${KISSAT:-0} == 1 ]]; then   # fallback: kissat + drat-trim + cake_lsr
      cp "$OUT/$n.cnfsha" "$OUT/${n}_kissat.cnfsha"; sed -i "s/^cnf $n /cnf ${n}_kissat /" "$OUT/${n}_kissat.cnfsha"
      ./solve_kissat.sh "$OUT/$n.cnf" "$OUT/${n}_kissat" "${KISSAT_SECONDS:-14400}"
    elif [[ -n ${CNC_DEPTH:-} && "$*" == "--n4 min" ]]; then   # cube-and-conquer
      PAR=${CNC_PAR:-1} ./cnc.sh "$m" "$q" "$i" "$CNC_DEPTH" "${CNC_SECONDS:-14400}"
    fi
  fi
  rm -f "$OUT/$n.cnf"
}
export -f job; export OUT RIMS

case "${1:-}" in
  tools) (cd ../t4_sat && ./tools.sh)
    # march_cu (cube generator for cnc.sh), pinned commit
    (cd "$TOOLS" && { [[ -d cnc ]] || git clone -q https://github.com/marijnheule/CnC.git cnc; } &&
     cd cnc && git checkout -q 705b60c6491ef2b61988b3ce6ac674be1b90571d &&
     make -C march_cu CFLAGS="-O3 -fno-strict-aliasing -DNDEBUG -fcommon -w" >/dev/null &&
     ls -la march_cu/march_cu) ;;
  rims)
    gcc -O2 -o "$OUT/rim" rim.c
    for N in 2 4 6 8; do
      "$OUT/rim" $N > "$RIMS/rims$N.txt"
      tail -1 "$RIMS/rims$N.txt"; (cd "$RIMS" && sha256sum "rims$N.txt")
      python3 check_rims.py $N "$RIMS/rims$N.txt"
    done
    gcc -O2 -o "$OUT/knuth" knuth.c -lm      # estimate for q = 11 (N = 10)
    "$OUT/knuth" 8 2000000; "$OUT/knuth" 10 5000000 ;;
  controls)
    export CADICAL=$TOOLS/cadical/build/cadical
    python3 controls2.py lemma 3 5 7 9 11
    python3 controls2.py genuine
    for m in skel two; do for s in 0 1 2 3 4; do python3 controls2.py free $m 3 $s; done; done
    python3 rimctl.py "$RIMS"
    python3 subset.py 9 "$RIMS/rims8.txt"
    python3 n4ctl.py "$RIMS/rims8.txt" 0 8 47 85 162 231 ;;
  neg)
    for q in 5 7; do for m in skel two; do
      nc=$(python3 ../t4_sat/encode.py --list-cases $q | grep -c "^$m ")
      for ((c = 0; c < nc; c++)); do for o in "--dp 1" "--leave 1"; do
        n="neg_${m}${q}_c${c}_${o// /}"; n=${n//--/}
        python3 encode2.py $m $q --sym 4 --case $c $o --out "$OUT/$n.cnf" 2>/dev/null
        echo "cnf $n sha256=$(sha256sum < "$OUT/$n.cnf" | cut -c1-64)" > "$OUT/$n.cnfsha"
        ../t4_sat/solve_cert.sh "$OUT/$n.cnf" "$OUT/$n" 3600; rm -f "$OUT/$n.cnf"
      done; done
    done; done
    # rim cases at q = 5 (1 orbit), q = 7 (4 orbits): skel with --n4 min, two
    for q in 5 7; do n=$(grep -c '^rep' "$RIMS/rims$((q - 1)).txt")
      for ((i = 0; i < n; i++)); do job skel $q $i 3600 --n4 min; job two $q $i 3600; done
    done
    # fallback chain (kissat + drat-trim + cake_lsr) on the q = 7 rim cases
    for ((i = 0; i < 4; i++)); do
      python3 rimcases.py skel 7 "$RIMS/rims6.txt" $i "$OUT/kis7_$i.cnf" --n4 min
      ./solve_kissat.sh "$OUT/kis7_$i.cnf" "$OUT/kis7_$i" 3600; rm -f "$OUT/kis7_$i.cnf"
    done ;;
  skel)
    q=$2; a=$3; b=$4; t=${5:-14400}
    for ((i = a; i <= b; i++)); do echo "skel $q $i $t --n4 min"; done |
      xargs -P "$PAR" -L 1 bash -c 'job "$@"' _ ;;
  kis)   # fallback (solve_kissat.sh); same case CNF, name suffix _kissat
    q=$2; t=$3; shift 3
    for i in "$@"; do echo "$q $i $t"; done | xargs -P "$PAR" -L 1 bash -c '
      n=$(printf "skel%d_rim%03d_kissat" "$1" "$2")
      grep -qs "check=VERIFIED UNSAT" "$OUT/$n.status" && { echo "done $n"; exit 0; }
      python3 rimcases.py skel "$1" "$RIMS/rims$(($1 - 1)).txt" "$2" "$OUT/$n.cnf" --n4 min
      echo "cnf $n sha256=$(sha256sum < "$OUT/$n.cnf" | cut -c1-64)" > "$OUT/$n.cnfsha"
      ./solve_kissat.sh "$OUT/$n.cnf" "$OUT/$n" "$3"; rm -f "$OUT/$n.cnf"' _ ;;
  job) shift; job "$@" ;;
  *) sed -n '2,10p' "$0"; exit 2 ;;
esac
