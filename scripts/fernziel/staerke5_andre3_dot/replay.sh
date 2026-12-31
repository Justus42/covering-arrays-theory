#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
CXX=${CXX:-c++}
for prog in marks dd audit_diff intersections; do
 "$CXX" -O3 -std=c++17 "$prog.cpp" -o "$tmp/$prog"
done
mark() {
 name=$1; p=$2; target=$3; shift 3
 echo "MARK $name"
 "$tmp/marks" "$p" "$tmp/$name.rows" "$target" "$@" > "$tmp/$name.mark"
 grep -E '^p |^type |^new_orbits ' "$tmp/$name.mark"
 sha256sum "$tmp/$name.rows" | awk '{print "rows_sha256 "$1}'
}
dd() {
 name=$1; p=$2; target=$3; shift 3
 "$tmp/dd" "$p" "$tmp/$name.rows" "$target" "$@" > "$tmp/$name.dd" 2> "$tmp/$name.progress"
 cat "$tmp/$name.dd"
}
mark all12 7 12 alltypes
dd all12 7 12
grep -q '^DD p 7 target 12 cases 40772 survivors 0 ' "$tmp/all12.dd"
mark raw12 7 12 alltypes all
"$tmp/audit_diff" 7 "$tmp/all12.rows" "$tmp/raw12.rows" "$tmp/missing12.rows"
dd missing12 7 12
grep -q '^DD p 7 target 12 cases 2 survivors 0 ' "$tmp/missing12.dd"
python3 audit.py 7 "$tmp/all12.rows" "$tmp/all12.dd" "$tmp/all12.mark"
mark triple13 7 13
dd triple13 7 11 1000
grep -q '^DD p 7 target 11 cases 1000 survivors 1 ' "$tmp/triple13.dd"
python3 audit.py 7 "$tmp/triple13.rows" "$tmp/triple13.dd" "$tmp/triple13.mark"
mark small9 5 9
dd small9 5 9
grep -q '^DD p 5 target 9 cases 514 survivors 0 ' "$tmp/small9.dd"
mark small8 5 8
dd small8 5 8
grep -q '^DD p 5 target 8 cases 1249 survivors 3 ' "$tmp/small8.dd"
python3 audit.py 5 "$tmp/small8.rows" "$tmp/small8.dd" "$tmp/small8.mark"
"$tmp/intersections" 5
"$tmp/intersections" 7
python3 geometry.py
echo "all checks OK"
