#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
SCRATCH="${1:-/tmp/mds_q9_rest_gemini_codes}"
mkdir -p "$SCRATCH"

echo "# mds_q9_rest_gemini Gesamtlauf $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "# CPU: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2- | xargs), $(nproc) Threads"
echo "# GCC: $(gcc --version | head -n1), Python: $(python3 --version)"
sha256sum "$DIR/../mds_4_11_9_gemini/planes_q9.txt" "$DIR/data/maxMOLS9.5.txt"

gcc -O3 -o "$DIR/chain_gemini" "$DIR/chain_gemini.c"
gcc -O3 -o "$DIR/arcs_gemini" "$DIR/arcs_gemini.c"
gcc -O3 -o "$DIR/indep_final_gemini" "$DIR/indep_final_gemini.c"

echo ""
echo "===== python3 nets_gemini.py ====="
python3 "$DIR/nets_gemini.py"

echo ""
echo "===== chain_gemini test_nets nets_m2.txt 0 ====="
"$DIR/chain_gemini" test_nets "$DIR/nets_m2.txt" 0

echo ""
echo "===== chain_gemini test_nets nets_m3.txt 1 ====="
"$DIR/chain_gemini" test_nets "$DIR/nets_m3.txt" 1

echo ""
echo "===== chain_gemini chain nets_m2.txt 2 <scratch> 1 ====="
"$DIR/chain_gemini" chain "$DIR/nets_m2.txt" 2 "$SCRATCH" 1

echo ""
echo "===== chain_gemini chain nets_m3.txt 3 <scratch> 0 ====="
"$DIR/chain_gemini" chain "$DIR/nets_m3.txt" 3 "$SCRATCH" 0

echo ""
echo "===== arcs_gemini <scratch> ====="
"$DIR/arcs_gemini" "$SCRATCH"

echo ""
echo "===== indep_final_gemini (Positivkontrollen & Endschritte) ====="
"$DIR/indep_final_gemini" "$SCRATCH/m2_t3c0.txt" 5832
"$DIR/indep_final_gemini" "$SCRATCH/m2_t4c0.txt" 0
"$DIR/indep_final_gemini" "$SCRATCH/m3_t4c2.txt" 52488
"$DIR/indep_final_gemini" "$SCRATCH/m3_t5c0.txt" 0
"$DIR/indep_final_gemini" "$SCRATCH/m3_t5c1.txt" 0
"$DIR/indep_final_gemini" "$SCRATCH/m3_t5c2.txt" 0

echo ""
echo "===== python3 check_codes_gemini.py <scratch> ====="
python3 "$DIR/check_codes_gemini.py" "$SCRATCH"

echo ""
echo "===== python3 extra_struct_gemini.py ====="
python3 "$DIR/extra_struct_gemini.py"

echo ""
echo "FERTIG 0"
