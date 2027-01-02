# Gemeinsame Pfade. TC = Lean 4.35.0 (lean, lake, leanexport, leanchecker, nanoda_bin),
# TC437 = Lean 4.37.0-rc2 (con-ron). SHA-256 werden in run_all.sh gegen Palomars Werte geprüft.
: "${WORK:=/tmp/claude-0/s/012706158454/scratchpad/k71vd}"
: "${TC:=/tmp/claude-0/s/012706158454/scratchpad/dl/lean-4.35.0-linux/bin}"
: "${TC437:=/tmp/claude-0/s/012706158454/scratchpad/dl/lean-4.37.0-rc2-linux/bin}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PATH=$TC:$PATH
PRIM="Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat List eagerReduce Nat String String.mk Char optParam autoParam semiOutParam outParam"
BASE_TARGETS="Quot Quot.mk Quot.lift Quot.ind propext Quot.sound Classical.choice $PRIM"
mkdir -p "$WORK"
# replay EXPORT TAG : con-ron (--jobs=1), NanoDa (nat_extension), leanchecker --from-export
replay() {
  local ex=$1 tag=$2
  echo -n "$tag con-ron: "; python3 $HERE/timed.py $TC437/con-ron --jobs=1 --verified $ex > $ex.conron.log 2>&1; tail -1 $ex.conron.log
  cat > $ex.nanoda.json <<JSON
{"export_file_path": "$ex", "use_stdin": false, "permitted_axioms": ["propext","Classical.choice","Quot.sound","Lean.trustCompiler"], "unpermitted_axiom_hard_error": false, "nat_extension": true, "string_extension": true, "print_success_message": true}
JSON
  echo -n "$tag nanoda: "; timeout ${NANODA_CAP:-1800} python3 $HERE/timed.py $TC/nanoda_bin $ex.nanoda.json > $ex.nanoda.log 2>&1; tail -1 $ex.nanoda.log
  echo -n "$tag leanchecker: "; python3 $HERE/timed.py $TC/leanchecker --from-export $ex > $ex.lc.log 2>&1; tail -1 $ex.lc.log
}
