#!/bin/bash
# Messung 2: dasselbe K7.1-Segment (n06k2-21, 4 Segmente à 1 000 Records ab der Wurzel) in drei Kodierungen:
#   U = ungepackt (Stufe 5a mk_seg.py, 1 Bit je Kandidat, confMask über 20 Tripel)
#   P = gepackt (Stufe 5a mk_segp.py, 4-Bit-Zähler wie union_solsP/confP in mds-q9)
#   Z = schlank, ein Nat je Zustand (mk_segz.py, KSlim.lean)
# Gemessen: Kernel im Elaborator (Profiler „type checking“), dann Export und Replay mit con-ron, NanoDa,
# leanchecker; Basisexport (nur Daten + Checker, ohne Segmente) getrennt, damit der Segmentanteil bleibt.
set -u
source "$(dirname "$0")/env.sh"
K=$WORK/kmeas; mkdir -p $K/Meas; cd $K
S5=$HERE/../lean_mds_q9_stufe5a/kmeas
cp $S5/KDefs.lean $S5/lean-toolchain . ; cp $HERE/KSlim.lean .
printf 'name = "kmeas"\ndefaultTargets = ["KDefs", "KSlim"]\n[[lean_lib]]\nname = "KDefs"\n[[lean_lib]]\nname = "KSlim"\n[[lean_lib]]\nname = "Meas"\nglobs = ["Meas.+"]\n' > lakefile.toml
lake build 2>&1 | tail -1
python3 $S5/mk_seg.py  n06k2-21 U21 1000 4 4 0 2
python3 $S5/mk_segp.py n06k2-21 P21 1000 4 4 0 2
python3 $HERE/mk_segz.py n06k2-21 Z21 1000 4 4 0 colT
for p in U21 P21 Z21; do
  lake build Meas.${p}D > ${p}D.build.log 2>&1
  lake build Meas.${p}S0 > ${p}S0.build.log 2>&1
  echo "$p Kernel (Profiler, Summe type checking des Segmentmoduls): $(grep -E '^\s+type checking' ${p}S0.build.log | tail -1 | xargs)"
done
for m in U21:M.U21 P21:M.P21 Z21:KZ.Z21; do p=${m%%:*}; ns=${m##*:}
  lake env leanexport Meas.${p}S0 -- $ns.g0 $ns.g1 $ns.g2 $ns.g3 $BASE_TARGETS > $WORK/$p.export
  case $p in Z21) base="KZ.Z21.colT KZ.Z21.E8 KZ.Z21.OFF KZ.Z21.ADM KZ.ecZ";; *) base="$ns.H $ns.cf $ns.ok M.ecTo";; esac
  lake env leanexport Meas.${p}D -- $base $BASE_TARGETS > $WORK/${p}base.export
  replay $WORK/$p.export "$p" ; replay $WORK/${p}base.export "${p}base"
done
