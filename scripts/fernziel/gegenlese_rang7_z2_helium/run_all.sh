#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "=== Helium Gegenlese Rang 7 / Z2 ==="

echo "[1/4] Part B: Satz 1 controls + edge cases, Satz 2 cross-check, Andre {1,2} 6 dirs"
python3 "$DIR/verify_part_b.py"

echo "[2/4] Part A §2: 39 three-pos + 24 Opus normals, U_odd overlap, exact deduplication"
python3 "$DIR/verify_part_a2.py"

echo "[3/4] Part A §2: independent stratified sample (500 per normal = 31,500 spaces)"
g++ -O3 -std=c++17 -Wall -Wextra -o "$TMP/verify_part_a2_sample" "$DIR/verify_part_a2_sample.cpp"
"$TMP/verify_part_a2_sample" 500

echo "[4/4] Part A §1 & §3: orbits, max perms/line, and all 50 x 16,226 incidences over O(c)"
g++ -O3 -std=c++17 -Wall -Wextra -o "$TMP/verify_part_a1" "$DIR/verify_part_a1.cpp"
"$TMP/verify_part_a1" --orbits-only
NPROC="${NPROC:-4}"
python3 - <<'PYEOF' > "$TMP/orbit_ids.txt"
# Emit the 50 nonorthogonal orbit IDs with a reflection center (sorted by orbit id)
# Computed independently by verify_part_a1 via --orbits-only; here we list them explicitly.
ids = [
    1, 3, 5, 7, 9, 10, 21, 31, 35, 38, 48, 50, 63, 70, 100, 120, 133, 140,
    148, 154, 168, 170, 197, 222, 285, 323, 364, 530, 656, 698, 711, 756,
    789, 792, 882, 885, 903, 905, 918, 924, 927, 935, 945, 1000, 1122, 1123,
    1440, 1696, 1728, 1810,
]
for i in ids:
    print(i)
PYEOF
echo "orbit b center direct swap conditional open"
xargs -a "$TMP/orbit_ids.txt" -P"$NPROC" -I{} "$TMP/verify_part_a1" --orbit {} > "$TMP/a1_rows.txt"
sort -n -k1 "$TMP/a1_rows.txt"
