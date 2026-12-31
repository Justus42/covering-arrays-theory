#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
CXX=${CXX:-c++}
"$CXX" -O3 -std=c++17 marks.cpp -o "$tmp/marks"
"$CXX" -O3 -std=c++17 dd.cpp -o "$tmp/dd"
"$CXX" -O3 -std=c++17 audit.cpp -o "$tmp/audit"
mark() {
    label=$1; p=$2; target=$3; shift 3
    echo "MARK $label"
    "$tmp/marks" "$p" "$tmp/$label.rows" "$target" "$@" > "$tmp/$label.mark"
    grep -E '^p |^type |^new_orbits ' "$tmp/$label.mark"
    sha256sum "$tmp/$label.rows" | awk '{print "rows_sha256 "$1}'
}
dd() {
    label=$1; p=$2; target=$3
    "$tmp/dd" "$p" "$tmp/$label.rows" "$target" > "$tmp/$label.dd" 2> "$tmp/$label.progress"
    cat "$tmp/$label.dd"
}
mark p7simple 7 14 simple
dd p7simple 7 14
grep -q '^DD p 7 target 14 cases 6756 survivors 0 ' "$tmp/p7simple.dd"
mark p7flow 7 14
dd p7flow 7 14
grep -q '^DD p 7 target 14 cases 6437 survivors 0 ' "$tmp/p7flow.dd"
mark p7raw 7 14 all
"$tmp/audit" 7 "$tmp/p7flow.rows" "$tmp/p7raw.rows"
"$tmp/audit" 7 "$tmp/p7flow.rows" "$tmp/p7simple.rows" subset
mark p7strong 7 13
dd p7strong 7 13
grep -q '^DD p 7 target 13 cases 13178 survivors 0 ' "$tmp/p7strong.dd"
mark p5positive 5 8
dd p5positive 5 8
grep -q '^DD p 5 target 8 cases 1249 survivors 3 ' "$tmp/p5positive.dd"
mark p5strong 5 9
dd p5strong 5 9
grep -q '^DD p 5 target 9 cases 514 survivors 0 ' "$tmp/p5strong.dd"
python3 audit.py 5 "$tmp/p5positive.rows" "$tmp/p5positive.dd" "$tmp/p5positive.mark"
python3 audit.py 7 "$tmp/p7flow.rows" "$tmp/p7flow.dd" "$tmp/p7flow.mark"
python3 second.py "$tmp/p7flow.mark" 7
echo "all checks OK"
