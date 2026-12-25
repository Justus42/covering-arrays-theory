#!/usr/bin/env bash
# Reproduktionsskript für Helium: großes M(T) bei großem L1-Abstand (q = 4, 5).
#
# Abhängigkeiten:
#   - gcc (C99/C11, getestet mit gcc 13.3.0, -O3 -lm)
#   - python3 (>= 3.10, NUR Standardbibliothek! Keine externen Python-Pakete nötig.)
#
# Modi:
#   ./run_all.sh               # Vollständige Verifikation: OA-Klassifikation, unabhängiger
#                              # Python-Gegenlauf, geschlossene Konstruktionen, alle abgelegten
#                              # Zeugen in witnesses/, Kurvenzusammenfassung (~10 s).
#   RUN_SEARCH=1 ./run_all.sh  # Führt zusätzlich die C-SA-Suchläufe für q=4 und q=5 aus (~5 min).
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"
WORK="${WORKDIR:-/tmp/helium_m_l1_work}"
mkdir -p "$WORK/oas" "$WORK/constructions"

T0=$(date +%s)
echo "=== Helium M(T) vs. L1-Abstand (q=4, 5) ==="
echo "SCRIPT_DIR=$SCRIPT_DIR"
echo "WORK=$WORK"

echo ""
echo "[1/5] Kompiliere C-Werkzeuge..."
gcc -O3 -Wall -Wextra "$SCRIPT_DIR/enum_oas.c"        -o "$WORK/enum_oas"
gcc -O3 -Wall -Wextra "$SCRIPT_DIR/check_layer.c"     -o "$WORK/check_layer"
gcc -O3 -Wall -Wextra "$SCRIPT_DIR/search_q4.c"   -lm -o "$WORK/search_q4"
gcc -O3 -Wall -Wextra "$SCRIPT_DIR/search_q5.c"   -lm -o "$WORK/search_q5"
gcc -O3 -Wall -Wextra "$SCRIPT_DIR/search_q5_far.c" -lm -o "$WORK/search_q5_far"
gcc -O3 -Wall -Wextra "$SCRIPT_DIR/search_q5_mid.c" -lm -o "$WORK/search_q5_mid"
gcc -O3 -Wall -Wextra "$SCRIPT_DIR/search_q5_2slice.c" -lm -o "$WORK/search_q5_2slice"
echo "OK (7 Binaries kompiliert)"

echo ""
echo "[2/5] Erschöpfende OA-Aufzählung und Isotopieklassifikation (q=4, 5)..."
"$WORK/enum_oas" "$WORK/oas"

echo ""
echo "[3/5] Unabhängiger Python-Gegenlauf (OA-Orbit, Blossom, exakter L1-Abstand, GEGENLESE_REF_DOT-Zeugen)..."
(cd "$REPO_ROOT" && python3 "$SCRIPT_DIR/verify_oas_and_l1.py" \
    "$WORK/check_layer" "$WORK/oas/oa4_class0.txt" "$WORK/oas/oa5_class0.txt")

echo ""
echo "[4/5] Deterministische geschlossene Konstruktionen (q=5: sder_2..5, cascade_c20)..."
python3 "$SCRIPT_DIR/build_constructions.py" "$WORK/constructions"
for f in "$WORK"/constructions/*.txt; do
    "$WORK/check_layer" 5 "$f"
done

echo ""
echo "[5/5] Unabhängige Verifikation aller abgelegten Zeugen + Kurvenzusammenfassung..."
python3 "$SCRIPT_DIR/verify_all_witnesses.py" "$SCRIPT_DIR/witnesses" "$WORK/check_layer"
echo ""
python3 "$SCRIPT_DIR/summarize_curve.py" "$SCRIPT_DIR/witnesses" "$WORK/check_layer"

if [ "${RUN_SEARCH:-0}" = "1" ]; then
    echo ""
    echo "[OPTIONAL] Starte reproduzierbare SA-Suchläufe (q=4, q=5)..."
    mkdir -p "$WORK/search_q4" "$WORK/search_q5" "$WORK/search_q5_mid"
    "$WORK/search_q4" 2 9  6.0 20261225 "$WORK/search_q4" > "$WORK/search_q4_1.log" 2>&1 &
    "$WORK/search_q4" 10 16 6.0 20261226 "$WORK/search_q4" > "$WORK/search_q4_2.log" 2>&1 &
    wait
    grep "===" "$WORK/search_q4_1.log" "$WORK/search_q4_2.log"
    for c in 5 10 15 20; do
        "$WORK/search_q5_far" "$c" 15 "$((100+c))" "$WORK/search_q5" 1 > "$WORK/search_q5_c${c}.log" 2>&1 &
    done
    wait
    grep "===" "$WORK"/search_q5_c*.log
    "$WORK/search_q5_mid" 14 25 604 "$WORK/search_q5_mid" 2 > "$WORK/search_q5_mid_c14.log" 2>&1 &
    "$WORK/search_q5_mid" 15 25 502 "$WORK/search_q5_mid" 2 > "$WORK/search_q5_mid_c15.log" 2>&1 &
    "$WORK/search_q5_mid" 20 25 503 "$WORK/search_q5_mid" 2 > "$WORK/search_q5_mid_c20.log" 2>&1 &
    wait
    grep "===" "$WORK"/search_q5_mid_c*.log
fi

T1=$(date +%s)
echo ""
echo "=== FERTIG (Laufzeit: $((T1 - T0)) s) ==="
