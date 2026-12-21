#!/usr/bin/env bash
# Gleichheitsnachweis und Durchsatz der drei Zählwege von netz.c (--zaehl=alt|bit|liste).
# Aufruf: volllauf/gleichheit.sh > volllauf/gleichheit.txt 2>&1       Dauer etwa 25 min auf 4 Threads.
# Verglichen werden je Weg: Lösungsmenge (sortiert, SHA-256), Knoten und Lösungen je Einheit (Journal), Büschelzahlen,
# und für die bereits gerechneten Teile die alten Protokolle (output.txt, teillauf/run.err, teillauf/loes_o3.txt).
set -euo pipefail
cd "$(dirname "$0")/.."
T=${THREADS:-4}
echo "# gleichheit.sh $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD 2>/dev/null || echo ?), netz.c $(sha256sum netz.c | cut -c1-16)"
echo "# Hardware: $(lscpu | sed -n 's/^Model name: *//p'), $(nproc) Threads; $(gcc --version | head -1)"
mkdir -p work/gl && rm -f work/gl/*
gcc -O2 -march=native -Wno-alloc-size-larger-than -o work/netz netz.c -lm -lpthread
W="alt bit liste"
summ() { grep -h '^p=' "$1" | sed 's/  Wanduhr.*//'; }

echo; echo "===== 1. p = 7, K = 1..5, alle o (run_all.sh) ====="
for K in 1 2 3 4 5; do
  for z in $W; do work/netz run 7 $K 1 work/gl/p7_${z}_$K.txt --zaehl=$z > work/gl/p7_${z}_$K.out 2> /dev/null; sort -o work/gl/p7_${z}_$K.txt work/gl/p7_${z}_$K.txt; done
  for z in $W; do echo "K=$K $z: $(summ work/gl/p7_${z}_$K.out) Lösungen-sha $(sha256sum < work/gl/p7_${z}_$K.txt | cut -c1-16)"; done
  ref=$(grep -A8 "===== work/netz run 7 $K 1 " output.txt | grep -m1 "^p=" | sed 's/  Wanduhr.*//')
  echo "K=$K output.txt (alter Lauf): $ref"
  for z in bit liste; do cmp -s work/gl/p7_alt_$K.txt work/gl/p7_${z}_$K.txt && [ "$(summ work/gl/p7_alt_$K.out)" = "$(summ work/gl/p7_${z}_$K.out)" ] || { echo "UNGLEICH p=7 K=$K $z"; exit 1; }; done
  [ "$(summ work/gl/p7_alt_$K.out)" = "$ref" ] || { echo "UNGLEICH zu output.txt p=7 K=$K"; exit 1; }
  echo "K=$K: alt = bit = liste = output.txt"
done

run11() { # $1 Weg, $2 Name, Rest: Argumente nach out
  local z=$1 n=$2; shift 2
  local TIMEFORMAT="CPU %U s user, %R s Wanduhr"
  { time work/netz run 11 4 "$T" work/gl/${n}_$z.txt "$@" --zaehl=$z --journal=work/gl/${n}_$z.jour > work/gl/${n}_$z.out 2> work/gl/${n}_$z.err; } 2> work/gl/${n}_$z.time
  sort -o work/gl/${n}_$z.txt work/gl/${n}_$z.txt
  grep '^U ' work/gl/${n}_$z.jour | cut -d' ' -f2-5 | sort -n -k1,1 -k2,2 > work/gl/${n}_$z.units
  echo "$z: $(summ work/gl/${n}_$z.out) | $(grep -h '^Zaehlweg' work/gl/${n}_$z.err) | $(cat work/gl/${n}_$z.time) | Lösungen-sha $(sha256sum < work/gl/${n}_$z.txt | cut -c1-16) | Einheiten-sha $(sha256sum < work/gl/${n}_$z.units | cut -c1-16)"
}
same() { # $1 Name
  for z in bit liste; do
    cmp -s work/gl/$1_alt.txt work/gl/$1_$z.txt && cmp -s work/gl/$1_alt.units work/gl/$1_$z.units && [ "$(summ work/gl/$1_alt.out)" = "$(summ work/gl/$1_$z.out)" ] || { echo "UNGLEICH $1 $z"; exit 1; }
  done
  echo "$1: alt = bit = liste (Lösungsmenge, Knoten und Lösungen je Einheit, Büschelzahlen)"
}

echo; echo "===== 2. p = 11, K = 4, o = 14..62 (run_all.sh, Teil des Teillaufs) ====="
for z in $W; do run11 $z o14 14 62; done
same o14
for o in 14 17 24 25 60 62; do
  a=$(awk -v o=$o '$1 == o {n += $3; s += $4} END {print n, s}' work/gl/o14_alt.units)
  b=$(sed -n "s/.* o=$o vollstaendig: Knoten \([0-9]*\) Loesungen \([0-9]*\)/\1 \2/p" teillauf/run.err)
  echo "o=$o: Knoten Lösungen neu $a, Teillauf $b"; [ "$a" = "$b" ] || { echo "UNGLEICH zu teillauf/run.err o=$o"; exit 1; }
done
cmp -s work/gl/o14_alt.txt <(sort teillauf/loes_o3.txt) && echo "Lösungsmenge o >= 14 = teillauf/loes_o3.txt (56 Lösungen)" || { echo "UNGLEICH zu loes_o3"; exit 1; }

echo; echo "===== 3. p = 11, K = 4, o = 3: Stichprobe jede 40. Einheit (Einheit i mit i mod 40 = 0) ====="
for z in $W; do run11 $z o3s 3 3 --stichprobe=0/40; done
same o3s

echo; echo "===== 4. Knuth-Schätzer: gleiche Ausgabe je Weg (netz est 11 4 100 1) ====="
for z in $W; do work/netz est 11 4 100 1 --zaehl=$z 2> /dev/null > work/gl/est_$z.full; tail -1 work/gl/est_$z.full | sed "s/^/$z: /"; sed 's/  Zeit je Knoten.*//' work/gl/est_$z.full > work/gl/est_$z.txt; done
cmp -s work/gl/est_alt.txt work/gl/est_bit.txt && cmp -s work/gl/est_alt.txt work/gl/est_liste.txt && echo "Schätzer: alt = bit = liste (bis auf Zeitangabe)" || { echo "UNGLEICH est"; exit 1; }

echo; echo "===== 5. Durchsatz auf o in {0, 2}: Stichprobe jede 145. Einheit (16 Einheiten) ====="
for z in $W; do run11 $z o02s 0 2 --stichprobe=0/145; done
same o02s
for z in $W; do
  n=$(awk '{n += $3} END {print n}' work/gl/o02s_$z.units); c=$(grep -h '^U ' work/gl/o02s_$z.jour | awk '{s += $6} END {print s}')
  echo "$z: Knoten $n, Summe der Einheitenzeiten (Thread-Wanduhr) $c s, $(echo "scale=3; 1000000 * $c / $n" | bc) µs/Knoten je Thread"
done
echo; echo "# Ende $(date -u +%Y-%m-%dT%H:%M:%SZ)"
