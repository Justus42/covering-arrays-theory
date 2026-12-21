#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -f "$work/extend" "$work/cells" "$work/a" "$work/b" "$work/summary"; rmdir "$work"' EXIT
for name in extend cells; do
    g++ -std=c++17 -Wall -Wextra -O3 -march=native "$name.cpp" -o "$work/$name"
done
"$work/extend" > "$work/a"
"$work/cells" > "$work/b"
grep '^check ' "$work/a" > "$work/summary"
diff -u "$work/summary" "$work/b"
cat "$work/a"
echo "Both enumerations agree."
python3 controls.py "$work/b"
