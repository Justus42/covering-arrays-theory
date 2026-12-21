#!/usr/bin/env bash
# p = 11: zyklisches Tripel im 7-Netz (Auftrag Nr. 343, Nachtrag 150/151).
# Aufruf: ./run_all.sh > output.txt 2>&1      Dauer etwa 10 min auf 4 Kernen (Xeon 2,1 GHz).
# Voraussetzungen: gcc (std-only C, __int128, pthreads), Python 3 (nur Standardbibliothek).
# Der lange Teillauf (o = 3..62, etwa 1,5 h) steht in teillauf.sh; hier wird nur sein Ergebnis ausgewertet.
set -euo pipefail
cd "$(dirname "$0")"
t0=$(date +%s)
echo "# p11_zyklisch $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD 2>/dev/null || echo ?)"
echo "# Hardware: $(lscpu | grep 'Model name' | sed 's/ \+/ /g'), $(nproc) Threads; $(gcc --version | head -1); $(python3 --version)"
rm -rf work && mkdir -p work
gcc -O2 -march=native -Wno-alloc-size-larger-than -o work/netz netz.c -lm -lpthread
gcc -O2 -march=native -o work/canon canon.c
gcc -O2 -march=native -o work/partner_schaetzer partner_schaetzer.c -lm
step() { echo; echo "===== $* ====="; local s; s=$(date +%s.%N); "$@"; echo "[Dauer $(echo "$(date +%s.%N) - $s" | bc) s]"; }

# Stufe 1: Transversalen, Ursprungsgraphen, Symmetrie
step work/netz info 7
step work/netz info 11

# Pilot p = 7: Partner exakt, Suche K = 1..5 (C), unabhängige Aufzählung und Abgleich (Python)
step work/partner_schaetzer 7 exakt
step work/netz pairs 7
for K in 1 2 3 4 5; do step work/netz run 7 $K 1 work/p7k$K.txt; done
step python3 analyse.py pilot7 1=work/p7k1.txt 2=work/p7k2.txt 3=work/p7k3.txt 4=work/p7k4.txt 5=work/p7k5.txt

# Kontrollen: AG(2, p), PGL-Bahnen, Evans/Pott (Negativkontrolle), Suche ab Evans-Büschel (Positivkontrolle)
step python3 analyse.py ag 7
step python3 analyse.py ag 11
step python3 analyse.py pgl 7 5
step python3 analyse.py pgl 11 7
step python3 analyse.py evans 7 work/ev7.txt
step python3 analyse.py evans 11 work/ev11.txt
i=0; outs=""
while read -r g1 g2 g3 rest; do step work/netz fix 11 3 work/fix$i.txt "$g1" "$g2" "$g3"; outs="$outs work/fix$i.txt"; i=$((i+1)); done < work/ev11.txt
cat $outs > work/fix_alle.txt
step python3 analyse.py fixcheck 11 work/ev11.txt $outs
step python3 analyse.py netze 11 work/fix_alle.txt "p=11: Lösungen der Suche ab den vier Evans-Büscheln (K=3)"

# p = 11, Stufen 2 und 3: Zählungen und Hochrechnung
step work/netz pairs 11
step work/partner_schaetzer 11 schaetz 2000 1
step work/netz est 11 4 1000 1
step work/netz est 11 4 1000 2

# Teilergebnis T: nur Partner mit nichttrivialer Translationssymmetrie (vollständig)
for K in 2 3 4; do step work/netz trans 11 $K work/t11k$K.txt; done
step python3 analyse.py nichtdesarg 11 work/t11k2.txt "Teilergebnis T, K=2 (5-Netze)"
step python3 analyse.py nichtdesarg 11 work/t11k3.txt "Teilergebnis T, K=3 (6-Netze)"
step python3 analyse.py netze 11 work/t11k4.txt "Teilergebnis T, K=4 (7-Netze)" rang

# Teilergebnis O: vollständige Suche für minimale Linientypen o >= 14 (hier nachgerechnet) und o >= 3 (teillauf.sh)
step work/netz run 11 4 4 work/o14.txt 14 62
sort -o work/o14.txt work/o14.txt   # Reihenfolge der Threads ist nicht deterministisch, die Menge schon
step python3 analyse.py netze 11 work/o14.txt "Teilergebnis O, o >= 14 (nachgerechnet)"
if [ -s teillauf/loes_o3.txt ]; then
  echo; echo "===== Teillauf o = 3..62 (teillauf.sh, Protokoll) ====="; cat teillauf/README.txt teillauf/run.err teillauf/run.out; echo "Lösungen (sortiert) sha256: $(sort teillauf/loes_o3.txt | sha256sum | cut -d" " -f1)"
  step python3 analyse.py netze 11 teillauf/loes_o3.txt "Teilergebnis O, o >= 3 (Teillauf)" rang
  echo "Lösungen o >= 14 hier gleich Teillauf (als Menge)?"; diff <(sort work/o14.txt) <(sort teillauf/loes_o3.txt) > /dev/null && echo "ja" || echo "nein (Teillauf enthält mehr: erwartet nur bei o = 3..6)"
fi

echo
sha256sum work/p7k*.txt work/t11k*.txt work/o14.txt work/fix_alle.txt
echo; echo "# Gesamtdauer $(( $(date +%s) - t0 )) s"
