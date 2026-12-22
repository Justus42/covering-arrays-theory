#!/usr/bin/env bash
# Build the pinned solver and proof checkers into ${TOOLS:-./tools}.
set -euo pipefail
TOOLS=${TOOLS:-$(pwd)/tools}
mkdir -p "$TOOLS"; cd "$TOOLS"
get() { # dir url commit
  [[ -d $1 ]] || git clone -q "$2" "$1"
  (cd "$1" && git fetch -q --depth 1 origin "$3" 2>/dev/null || true; git checkout -q "$3")
}
get cadical  https://github.com/arminbiere/cadical.git    f13d74439a5b5c963ac5b02d05ce93a8098018b8 # rel-2.1.3
get kissat   https://github.com/arminbiere/kissat.git     33c079a734580d31b0b11ed1552e7579b00ffe95 # 4.0.5
get drat-trim https://github.com/marijnheule/drat-trim.git 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
get cake_lpr https://github.com/tanyongkiam/cake_lpr.git   2f20b1486c7c22d9e78417c6e956004b3f0bf1f2
(cd cadical && ./configure >/dev/null && make -j4 >/dev/null)
(cd kissat && ./configure >/dev/null && make -j4 >/dev/null)
(cd drat-trim && make >/dev/null)
(cd cake_lpr && make cake_lpr cake_lsr >/dev/null)
ls -la cadical/build/cadical kissat/build/kissat drat-trim/drat-trim cake_lpr/cake_lpr cake_lpr/cake_lsr
