#!/usr/bin/env bash
# Optional full expansion. Run separately because of time and memory at q=7.
set -euo pipefail
cd "$(dirname "$0")"
root=$(git rev-parse --show-toplevel)
dest=$(mktemp -d)
trap 'rm -rf -- "$dest"' EXIT
(cd "$root" && sha256sum -c verifiers/SHA256SUMS)
cc -O3 -pthread -o "$dest/ca_verify" "$root/verifiers/ca_verify.c"
python3 -B - "$dest" <<'PY'
from pathlib import Path
import sys
from check import geometry, lift, read, sources

for q in (4, 5, 7):
    _, balls = geometry(q)
    for path in sources(q):
        rows = read(path)
        holes = set(balls)-set.union(*(balls[x] for x in rows))
        for group in [rows, rows+sorted(holes)] if holes else [rows]:
            n = len(group)*q**(q+2)//len(balls)
            with (Path(sys.argv[1])/f"{q}_{len(rows)}_{n}.txt").open("w") as out:
                for word in group if q == 4 else lift(q, group):
                    print(*word, file=out)
PY
cd "$dest"
sha256sum -c "$root/scripts/fernziel/lemma_z_global_astra/arrays.sha256"
for file in *.txt; do
    name=${file%.txt}
    q=${name%%_*}
    n=${name##*_}
    ./ca_verify "$file" "$q" "$q" 1
    python3 "$root/verifiers/verify_independent.py" "$file" "$q" "$q" -n "$n" -k "$((q+2))"
    echo "$name OK"
done
