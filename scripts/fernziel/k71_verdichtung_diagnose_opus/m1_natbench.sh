#!/bin/bash
# Messung 1: Nat.land/Nat.lor-Ketten in Lean-Kernel, con-ron, NanoDa (und leanchecker --from-export).
# Je Satz ein eigener Export (nur dieser Satz + Basisziele), damit Lese- und Startkosten getrennt messbar sind.
set -u
source "$(dirname "$0")/env.sh"
D=$WORK/natbench; mkdir -p $D; cd $D
python3 $HERE/gen_natbench.py NatBench.lean > theorems.txt
printf 'name = "natbench"\ndefaultTargets = ["NatBench"]\n[[lean_lib]]\nname = "NatBench"\n' > lakefile.toml
echo leanprover/lean4:v4.35.0 > lean-toolchain
rm -rf .lake; lake build > build.log 2>&1
[ -s .lake/build/lib/lean/NatBench.olean ] || { echo "Bau fehlgeschlagen"; tail -5 build.log; exit 1; }
while read th line; do
  echo "$th lean-kernel: $(grep -E "^info: NatBench.lean:$line:0: type checking took" build.log | sed 's/.*took //')"
done < theorems.txt
for th in $(cut -d' ' -f1 theorems.txt); do
  lake env leanexport NatBench -- $th $BASE_TARGETS > $th.export
  replay $D/$th.export "$th"
done
