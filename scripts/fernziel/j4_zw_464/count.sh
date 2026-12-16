#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B check.py > "$tmp/control"
cmp raw.txt "$tmp/control"
echo "#461 bytegleich"
sed '/int sc=5\*Z/a\  if(sc==20*k) printf("eq %d %llu\\n",k,(unsigned long long)s);
s/int i=0;i<17;i++/int i=1;i<6;i++/
s/int k=1;k<=5;k++/int k=2;k<=3;k++/' ../kopplung464_abnahme/j4_unabhaengig.c > "$tmp/j4.c"
cc -O3 "$tmp/j4.c" -o "$tmp/j4"
"$tmp/j4" > "$tmp/out"
python3 -B count.py "$tmp/out"
