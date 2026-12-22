#!/usr/bin/env bash
# Lemma Z, Stapelhoehe der Streuner: vollstaendige Reproduktion.
# Werkzeuge: CaDiCaL, drat-trim (lrat-check), lrat-trim zu festen Commits, nach $TOOLS.
# Laufzeit etwa 1 h mit JOBS=2 (4 Kerne, 16 GB); Spitze etwa 2 GB je Lauf bei q = 7.
set -euo pipefail
cd "$(dirname "$0")"
export TOOLS=${TOOLS:-$PWD/tools}
export OUT=${OUT:-$PWD/laeufe}
JOBS=${JOBS:-2}
mkdir -p "$TOOLS"
holen() {  # name url commit
  if [ ! -d "$TOOLS/$1" ]; then git clone -q "$2" "$TOOLS/$1"; fi
  git -C "$TOOLS/$1" checkout -q "$3"
}
holen cadical   https://github.com/arminbiere/cadical.git   601d873c26b9061c6f35a5a39d59a18ed175010e
holen drat-trim https://github.com/marijnheule/drat-trim.git 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
holen lrat-trim https://github.com/arminbiere/lrat-trim.git 423194927df747528d5b7364806b5b77b2660c12
[ -x "$TOOLS/cadical/build/cadical" ] || (cd "$TOOLS/cadical" && ./configure >/dev/null && make -j4 >/dev/null)
[ -x "$TOOLS/drat-trim/lrat-check" ] || (cd "$TOOLS/drat-trim" && make >/dev/null)
[ -x "$TOOLS/lrat-trim/lrat-trim" ] || (cd "$TOOLS/lrat-trim" && ./configure >/dev/null && make >/dev/null)

sha256sum -c --quiet SHA256SUMS
{
  echo "== Kalibrierung"
  python3 kalibrierung.py
  echo "== Zentrumslemma"
  python3 zentrum.py
  echo "== Laeufe (laeufe.txt, sortiert nach Lauf-ID)"
  xargs -P "$JOBS" -L 1 python3 solve.py < laeufe.txt 2> zeiten.txt | LC_ALL=C sort -t '|' -k1,1
} > output.neu.txt
diff -u output.txt output.neu.txt && echo "output.txt bytegleich"
