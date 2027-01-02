#!/bin/bash
# Diagnose-Sprint „K7.1 verdichten“: alle Messungen und die Hochrechnung.
#   WORK=/pfad TC=/pfad/lean-4.35.0-linux/bin TC437=/pfad/lean-4.37.0-rc2-linux/bin ./run_all.sh > output.txt 2>&1
#   python3 ref_filter.py output.txt > referenz.txt      # Referenz ohne Zeiten
# Dauer (4 Threads): m1 ≈ 3 min, m2 ≈ 20 min, m3 ≈ 40 min, m3_sweep ≈ 60 min (Ergebnisse in $WORK werden wiederverwendet).
set -u
cd "$(dirname "$0")"
source ./env.sh
echo "== Umgebung"
echo "CPU: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | xargs), Threads $(nproc), RAM $(free -g | awk '/Mem/{print $2}') GiB"
echo "lean: $($TC/lean --version)"
for b in $TC437/con-ron:ef7244959fe53aa85dfab5ce08ae0d53c3830f24258871620c8c10957287d5de \
         $TC/nanoda_bin:cbf13950fc4a48f635a0beceeb5ed32dd82568b870cfd081b6391c1f2cf02ba5 \
         $TC/lean:bf8d54e4714cc4b03d3f6bb34c83b7202b87e49c8bfcbff6895c085bb90ceb38 \
         $TC/leanchecker:12c38901cdbfab178f1bf6145dd30012e9a3b2c11ca695292a5884fa3cbaddb6 \
         $TC/leanexport:f6a6483d518a11b323c28b9bac176d2220df0e9fc3230833815db9586669c074; do
  f=${b%%:*}; want=${b##*:}; got=$(sha256sum $f | cut -d' ' -f1)
  echo "$(basename $f): sha256 $([ $got = $want ] && echo '= Palomar tool_digests' || echo "ABWEICHUNG $got")"
done
echo; echo "== Messung 1: Nat-Bitoperationen (m1_natbench.sh)"; ./m1_natbench.sh | tee $WORK/m1.txt
echo; echo "== Messung 2: Checker-Kodierungen (m2_checker.sh)"; ./m2_checker.sh 2>&1 | tee $WORK/m2.txt
echo; echo "== Messung 3: Orbital-Fixing, 6 Spezies, D = 0..5 (m3_orbital.sh)"; ./m3_orbital.sh 2>&1 | tee $WORK/m3.txt
echo; echo "== Messung 3b: Orbital-Fixing an der Wurzel, 95 Spezies (m3_sweep.sh)"; ./m3_sweep.sh 2>&1 | tee $WORK/m3s.txt
echo; echo "== Messung 4: Hochrechnung (hochrechnung.py)"; python3 hochrechnung.py $WORK/m1.txt $WORK/m2.txt $WORK/m3s/sweep.tsv $WORK/m3.txt
