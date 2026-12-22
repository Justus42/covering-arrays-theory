#!/usr/bin/env bash
# Korrektheit von netz13.c gegen p11_zyklisch/netz.c (Zaehlweg liste) und bekannte Ergebnisse.
# Aufruf: ./gleichheit13.sh > gleichheit13.txt 2>&1      Dauer etwa 4 min auf 4 Threads. Endet mit rc 0, sonst Zeile UNGLEICH.
# Verglichen: Ausgabe von info und est (Zeichen fuer Zeichen bis auf die Zeitangabe), Knoten und Loesungen je Einheit
# (Journal), Loesungsmengen; netz.c fuer K = 5, 6 als Kopie mit MAXK 6 (sonst unveraendert).
set -euo pipefail
cd "$(dirname "$0")"
T=${THREADS:-4}
echo "# gleichheit13.sh $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD 2>/dev/null || echo ?), netz13.c $(sha256sum netz13.c | cut -c1-16), netz.c $(sha256sum ../p11_zyklisch/netz.c | cut -c1-16)"
echo "# Hardware: $(lscpu | sed -n 's/^Model name: *//p'), $(nproc) Threads; $(gcc --version | head -1)"
mkdir -p work/gl && rm -f work/gl/*
gcc -O2 -march=native -o work/netz13 netz13.c -lm -lpthread
gcc -O2 -march=native -Wno-alloc-size-larger-than -o work/gl/netz ../p11_zyklisch/netz.c -lm -lpthread
sed 's/#define MAXK 5/#define MAXK 6/' ../p11_zyklisch/netz.c > work/gl/netz_k6.c
gcc -O2 -march=native -Wno-alloc-size-larger-than -o work/gl/netz_k6 work/gl/netz_k6.c -lm -lpthread
A=work/gl/netz; A6=work/gl/netz_k6; B=work/netz13
summ() { grep -h '^p=' "$1" | sed 's/  Wanduhr.*//'; }
jn() { grep '^U ' "$1" | cut -d' ' -f1-5 | sort; }
fail() { echo "UNGLEICH: $*"; exit 1; }

echo; echo "===== 1. info p = 7, 11 (erste Zeile) ====="
for p in 7 11; do a=$($A info $p 2>/dev/null | head -1); b=$($B info $p 2>/dev/null | head -1); [ "$a" = "$b" ] || fail "info $p"; echo "p=$p: $b"; done

echo; echo "===== 2. Schaetzer est p = 11, K = 4 (Saat 1, S = 100), K = 5, 6 (Saat 3, S = 200) ====="
$A est 11 4 100 1 2>/dev/null | sed 's/Zeit je.*//' > work/gl/ea4; $B est 11 4 100 1 2>/dev/null | sed 's/Zeit je.*//' > work/gl/eb4
cmp -s work/gl/ea4 work/gl/eb4 || fail "est K=4"; echo "K=4 gleich: $(tail -1 work/gl/eb4)"
for K in 5 6; do $A6 est 11 $K 200 3 2>/dev/null | sed 's/Zeit je.*//' > work/gl/ea$K; $B est 11 $K 200 3 2>/dev/null | sed 's/Zeit je.*//' > work/gl/eb$K
  cmp -s work/gl/ea$K work/gl/eb$K || fail "est K=$K"; echo "K=$K gleich: $(tail -1 work/gl/eb$K)"; done

echo; echo "===== 3. p = 7, K = 1..5, alle o: Summen und Loesungsmengen ====="
for K in 1 2 3 4 5; do
  $A run 7 $K 1 work/gl/a7_$K.txt > work/gl/a7_$K.out 2>/dev/null; $B run 7 $K 1 work/gl/b7_$K.txt > work/gl/b7_$K.out 2>/dev/null
  [ "$(summ work/gl/a7_$K.out)" = "$(summ work/gl/b7_$K.out)" ] && cmp -s <(sort work/gl/a7_$K.txt) <(sort work/gl/b7_$K.txt) || fail "p=7 K=$K"
  echo "K=$K: $(summ work/gl/b7_$K.out)"; done

echo; echo "===== 4. p = 11, o = 14..62, K = 4, 5, 6: je Einheit; K = 4 gegen teillauf/loes_o3.txt ====="
for K in 4 5 6; do X=$A; [ $K -gt 4 ] && X=$A6
  $X run 11 $K $T work/gl/a11_$K.txt 14 62 --journal=work/gl/ja11_$K > work/gl/a11_$K.out 2>/dev/null
  $B run 11 $K $T work/gl/b11_$K.txt 14 62 --journal=work/gl/jb11_$K > work/gl/b11_$K.out 2>/dev/null
  cmp -s <(jn work/gl/ja11_$K) <(jn work/gl/jb11_$K) && cmp -s <(sort work/gl/a11_$K.txt) <(sort work/gl/b11_$K.txt) || fail "p=11 K=$K o>=14"
  echo "K=$K: $(summ work/gl/b11_$K.out); $(grep -c '^U ' work/gl/jb11_$K) Einheiten je Einheit gleich"; done
cmp -s <(sort work/gl/b11_4.txt) <(sort ../p11_zyklisch/teillauf/loes_o3.txt) || fail "K=4 o>=14 gegen teillauf/loes_o3.txt"
echo "K=4: die 56 Loesungen gleich teillauf/loes_o3.txt (Teilergebnis O, P11_ZYKLISCH_7NETZ_OPUS.md §5.2)"

echo; echo "===== 5. p = 11, o in {0, 2}, K = 4, Stichprobe jede 145. Einheit (wie p11 gleichheit.sh) ====="
$A run 11 4 $T work/gl/a02.txt 0 2 --stichprobe=0/145 --journal=work/gl/ja02 > work/gl/a02.out 2>work/gl/a02.err
$B run 11 4 $T work/gl/b02.txt 0 2 --stichprobe=0/145 --journal=work/gl/jb02 > work/gl/b02.out 2>work/gl/b02.err
cmp -s <(jn work/gl/ja02) <(jn work/gl/jb02) || fail "p=11 o=0,2 Stichprobe"
echo "$(summ work/gl/b02.out); je Einheit gleich"
for f in ja02 jb02; do awk -v n=$f '/^U/{k+=$4;t+=$6}END{printf "%s: %.3f us je Knoten und Thread\n", n, 1e6*t/k}' work/gl/$f; done
echo "Abgleich mit volllauf/shard_*/einheiten.txt (Volllauf Nr. 348):"
cat ../p11_zyklisch/volllauf/shard_*/einheiten.txt | grep -v '^#' | awk '{print "U", $1, $2, $3, $4}' | sort > work/gl/voll02
join -j1 <(jn work/gl/jb02 | awk '{print $2"_"$3, $4, $5}' | sort) <(awk '{print $2"_"$3, $4, $5}' work/gl/voll02 | sort) | awk '$2!=$4||$3!=$5{bad++} {n++} END{print n" Einheiten verglichen, abweichend: "bad+0; exit bad>0}' || fail "gegen Volllauf"

echo; echo "===== 6. p = 13, K = 6, o >= 1092 vollstaendig (Positivkontrolle: desarguessche 9-Netze, erwartet C(10,5) = 252) ====="
$B run 13 6 $T work/gl/b13.txt 1092 1162 > work/gl/b13.out 2>work/gl/b13.err
echo "$(summ work/gl/b13.out)"; grep "vollstaendig" work/gl/b13.err | sed 's/^\[[0-9]* s\] //'
python3 -I - work/gl/b13.txt <<'PY' || fail "p=13: Loesungen keine desarguesschen Netze"
import sys
p = 13; bad = 0; n = 0; slopes = set()
for line in open(sys.argv[1]):
    W = line.split(); n += 1
    cls = [[(q // p, q % p) for q in range(p * p) if w[q] == chr(97 + j)] for w in W for j in range(p)]
    anchors = [[(c, y) for y in range(p)] for c in range(p)] + [[(x, c) for x in range(p)] for c in range(p)] + [[(x, (c - x) % p) for x in range(p)] for c in range(p)]
    lines = [set(L) for L in anchors + cls]
    ok = len(W) == 6 and all(len(L) == p for L in cls)
    # jede Klasse: p disjunkte Linien; Linien verschiedener Klassen schneiden sich genau einmal
    for a in range(len(lines)):
        for b in range(a + 1, len(lines)):
            same = a // p == b // p; k = len(lines[a] & lines[b])
            ok &= (k == 0) if same else (k == 1)
    ms = []
    for i in range(6):
        L0 = sorted(cls[i * p]); m = (L0[1][1] - L0[0][1]) * pow(L0[1][0] - L0[0][0], -1, p) % p
        ok &= all((y - m * x) % p == (L0[0][1] - m * L0[0][0]) % p for (x, y) in L0) and m not in (0, p - 1)
        ok &= all(len({(y - m * x) % p for (x, y) in cls[i * p + j]}) == 1 for j in range(p))
        ms.append(m)
    slopes.add(tuple(sorted(ms))); bad += not ok
print(f"Python-Pruefung: {n} Netze, gueltig und alle Linien affine Geraden: {n - bad}; verschiedene Steigungsmengen: {len(slopes)}")
sys.exit(1 if bad or len(slopes) != 252 else 0)
PY
n=$(sort -u work/gl/b13.txt | wc -l); [ "$n" -eq 252 ] || fail "p=13 Positivkontrolle: $n statt 252"
echo "252 verschiedene Loesungen; sha256 sortiert $(sort work/gl/b13.txt | sha256sum | cut -c1-16)"
echo; echo "ALLES GLEICH"
