#!/bin/bash
# Local replica of Palomar's kernel phases on the preflight entries of mds-q9/palomar-t6.
# Usage: measure.sh ENTRY... (t6 s1 k4 k5 k6). Writes $OUT/<entry>.* ; times via timed.py.
set -u
export PATH=$HOME/.elan/bin:$PATH
S=/tmp/claude-0/s/860457038260/scratchpad
OUT=$S/measure; mkdir -p $OUT
CONRON=$S/tc437/lean-4.37.0-rc2-linux/bin/con-ron
TC=$S/tc/lean-4.35.0-linux/bin
cd /home/user/combinatorics-lean/mds-q9
PRIM="Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat List eagerReduce Nat String String.mk Char optParam autoParam semiOutParam outParam"
for e in "$@"; do
  case $e in t6) cfg=palomar-t6/comparator.json;; *) cfg=palomar-t6/comparator-$e.json;; esac
  sol=$(python3 -c "import json;print(json.load(open('$cfg'))['solution_module'])")
  th=$(python3 -c "import json;print(' '.join(json.load(open('$cfg'))['theorem_names']))")
  targets="Quot Quot.mk Quot.lift Quot.ind $th propext Quot.sound Classical.choice $PRIM"
  echo "== $e ($sol) $(date -u +%T)"
  python3 $S/timed.py lake build $sol PalomarT6.Challenge 2>&1 | tail -1
  [ -s $OUT/challenge-$e.export ] || lake env $TC/leanexport PalomarT6.Challenge -- $targets > $OUT/challenge-$e.export
  echo -n "export: "; python3 $S/timed.py bash -c "lake env $TC/leanexport $sol -- $targets > $OUT/$e.export" 2>&1 | tail -1
  ls -l $OUT/$e.export | awk '{print "export bytes", $5}'; wc -l < $OUT/$e.export | awk '{print "export lines", $1}'
  [ "${COMP:-0}" = 1 ] && { echo -n "comparator (compare + leanchecker): "; python3 $S/timed.py lake comparator --config $cfg --challenge-from-export $OUT/challenge-$e.export --solution-from-export $OUT/$e.export > $OUT/$e.comparator.log 2>&1; tail -1 $OUT/$e.comparator.log; tail -4 $OUT/$e.comparator.log | head -3; }
  echo -n "con-ron --jobs=2: "; python3 $S/timed.py $CONRON --jobs=2 --verified $OUT/$e.export > $OUT/$e.conron.log 2>&1; tail -1 $OUT/$e.conron.log; tail -3 $OUT/$e.conron.log | head -2
done
