#!/bin/sh
# Unabhaengige Fremdgegenlese (Helium / Google) zu STAERKE5_ANDRE_LUECKE_OPUS.md (Nachtrag 424).
# Ohne Codeuebernahme von Opus oder Dot. Keine Zeiten in der Referenzausgabe ref.txt.
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
OPUS="$ROOT/../staerke5_andre_luecke_opus"
export PYTHONSAFEPATH=1
[ "${REFGEN:-0}" = 1 ] || sha256sum -c SHA256SUMS >/dev/null
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
CXX=${CXX:-c++}
CXXFLAGS=${CXXFLAGS:--O3 -std=c++17}
"$CXX" $CXXFLAGS "$ROOT/helium_dlm_sample.cpp" -o "$TMP/helium_dlm_sample"
OUT="$TMP/out.txt"
: > "$OUT"
# 1. Python-Kombinatorik, Zustaende, Tabellenabgleich, CAP-Uebersicht, suchraum-Rundung
python3 "$ROOT/helium_al_checks.py" >> "$OUT"
# 2. Unabhaengige Listen- und Paarorbitrechnung (alle 3 halbierten + alle 6 niedrigen A/B-Familien)
"$TMP/helium_dlm_sample" lists >> "$OUT"
# 3. Unabhaengige CAP-Flagpruefung (alle 32 niedrigen CAPs + 1 Dickson-CAP)
"$TMP/helium_dlm_sample" caps 2 2 "$OPUS/ref/dickson.txt" >> "$OUT"
"$TMP/helium_dlm_sample" caps 12S 12S "$OPUS/ref/low_u12SS.txt" >> "$OUT"
"$TMP/helium_dlm_sample" caps 12S 12D "$OPUS/ref/low_u12SD.txt" >> "$OUT"
"$TMP/helium_dlm_sample" caps 13S 13S "$OPUS/ref/low_u13SS.txt" >> "$OUT"
"$TMP/helium_dlm_sample" caps 13S 13D "$OPUS/ref/low_u13SD.txt" >> "$OUT"
"$TMP/helium_dlm_sample" caps 34S 34S "$OPUS/ref/low_u34SS.txt" >> "$OUT"
"$TMP/helium_dlm_sample" caps 34S 34D "$OPUS/ref/low_u34SD.txt" >> "$OUT"
# 4. Unabhaengige 1/50-Stichproben gemischter halbierter Kombinationen (inkl. filterfreier 1/1000-Kreuzprobe)
#    m01q2: {1,2,3} x {1,2,5}/{1,2,6} x Q={1,2,4} (3.379.707 Paarorbits)
#    m00q1: {1,2,3} x {1,2,3} x Q={1,2,5} (850.254 Paarorbits)
#    m20q0: {1,2,4} x {1,2,3} x Q={1,2,3} (575.994 Paarorbits)
"$TMP/helium_dlm_sample" sample 0 1 2 50 0 1000 >> "$OUT"
"$TMP/helium_dlm_sample" sample 0 0 1 50 0 1000 >> "$OUT"
"$TMP/helium_dlm_sample" sample 2 0 0 50 0 1000 >> "$OUT"
#    Zusaetzlich 1/500-Stichprobe der groessten Kombination m01q1 ({1,2,3} x {1,2,5}/{1,2,6} x Q={1,2,5})
"$TMP/helium_dlm_sample" sample 0 1 1 500 0 0 >> "$OUT"
if [ "${REFGEN:-0}" = 1 ]; then
    cp "$OUT" "$ROOT/ref.txt"
    cat "$OUT"
    echo "ref.txt geschrieben."
else
    diff -u "$ROOT/ref.txt" "$OUT"
    echo "ALL HELIUM CHECKS IDENTICAL TO ref.txt"
fi
