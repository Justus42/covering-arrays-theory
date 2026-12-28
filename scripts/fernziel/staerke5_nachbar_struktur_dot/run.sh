#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=$(pwd)
if command -v sha256sum >/dev/null 2>&1; then sha256sum -c INPUTS.sha256 >/dev/null; fi
sh run_struct.sh
w=$(mktemp -d)
trap 'rm -rf "$w"' 0 1 2 3 15
c++ -O3 -std=c++17 dd_independent.cpp -o "$w/audit"
for i in 885 896 920 925; do
 echo "$i"
 "$w/audit" "targeted/$i.graph" 41
done > "$w/independent.txt"
diff -u ref/independent.txt "$w/independent.txt"
cat "$w/independent.txt"
"$w/audit" targeted/885.graph 10 > "$w/positive10.txt"
diff -u ref/positive10.txt "$w/positive10.txt"
cat "$w/positive10.txt"
if [ "${FAST:-0}" = 1 ]; then
 echo 'FAST=1: targeted inherited 1366-class replay skipped; structural and independent probes compared OK'
 exit 0
fi
cc -O3 opus/marken2.c -o "$w/marken2"
cc -O3 opus/z41f.c -o "$w/z41f"
for i in 885 896 920 925; do
 NAME="$i" "$w/marken2" "datei:targeted/$i.txt" > "$w/$i.classes"
 diff -u "ref/$i.classes" "$w/$i.classes"
done
one(){
 i=$1
 NAME="$i" SYM=1 "$w/z41f" "datei:targeted/$i.txt" 41 < "$w/$i.classes" > "$w/$i.dd"
 diff -u "ref/$i.dd" "$w/$i.dd"
 tail -1 "$w/$i.dd"
}
# two workers, explicit error propagation for each (POSIX shell)
for pair in '885 896' '920 925'; do
 set -- $pair
 one "$1" & a=$!
 one "$2" & b=$!
 ra=0; rb=0; wait "$a" || ra=$?; wait "$b" || rb=$?
 [ "$ra" = 0 ] && [ "$rb" = 0 ] || exit 1
done
printf 'All references compared OK\n'
