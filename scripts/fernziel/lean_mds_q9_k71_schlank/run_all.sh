#!/usr/bin/env bash
# K7.1 schlank: Verklebung n06k2-01, typfreier Streifentest, LP-Proben, Knotenbilanz.
# Aufruf: ./run_all.sh > output.txt 2>&1      (rund 20 min auf 4 Kernen; JOBS setzt die Parallelitaet)
# Optional: VOLL=1 auch die Suche nach dem besten Streifen je Spezies (rund 1,5 h auf 3 Kernen);
#           LEAN=<Pfad zu lean-4.35.0/bin> auch die Kernelmessung eines Streifen-Segments.
set -euo pipefail
cd "$(dirname "$0")"
HERE=$(pwd); REPO=$(cd ../../.. && pwd); DOT="$REPO/scripts/fernziel/streifen_q9_dot"
JOBS=${JOBS:-4}
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
echo "== Umgebung"; date -u; uname -m; nproc; python3 --version; gcc --version | head -1
echo "Commit: $(git -C "$REPO" rev-parse HEAD 2>/dev/null || echo unbekannt)"
echo "Dots Programme (unveraendert benutzt):"; (cd "$DOT" && sha256sum stripe.cpp data.py glue.py)
echo "Verifier-Gate:"; (cd "$REPO" && sha256sum -c verifiers/SHA256SUMS)

echo; echo "== 0. Uebersetzen"
g++ -O3 -std=c++17 "$DOT/stripe.cpp" -o "$W/stripe"
gcc -O2 -o "$W/strip_dlx" strip_dlx.c
gcc -O2 -o "$W/strip_tmpl" strip_tmpl.c
python3 "$DOT/data.py" "$REPO" > "$W/input.txt"
mkdir -p "$W/xs"; for f in "$REPO"/data/mds_q9/codes/n06k2-*.txt.gz; do zcat "$f" > "$W/xs/$(basename "$f" .txt.gz).txt"; done

echo; echo "== 1. Verklebung n06k2-01 (Schritt 2): Basis X = n06k2-01 an (6,0), alle 9 Streifen an Koordinate i vom Typ n06k2-01"
for i in 0 1 2 3 4 5; do
  mkdir -p "$W/g$i"
  for a in 0 1 2 3 4 5 6 7 8; do "$W/stripe" n06k2-01 $i $a n06k2-01 --all < "$W/input.txt" > "$W/g$i/$a.txt" 2>> "$W/g$i/log"; done
  echo "-- i = $i: $(awk '{print $5}' "$W/g$i/log" | tr '\n' ' ')Streifen je a (stripe.cpp)"
  python3 glue_check.py "$REPO" n06k2-01 $i dot "$W/g$i" --expect n07k3-01
done

echo; echo "== 2. Zweitprogramm: eigene Vorlagensuche strip_tmpl.c fuer i = 0, alle a, Vergleich mit stripe.cpp"
mkdir -p "$W/t0"
seq 0 8 | xargs -P "$JOBS" -I{} sh -c "'$W/strip_tmpl' '$W/xs/n06k2-01.txt' 0 {} '$W/xs/n06k2-01.txt' > '$W/t0/{}.txt' 2> '$W/t0/{}.log'"
cat "$W"/t0/*.log
python3 compare_strips.py "$REPO" n06k2-01 0 "$W/g0" "$W/t0"
python3 glue_check.py "$REPO" n06k2-01 0 tmpl "$W/t0" --expect n07k3-01

echo; echo "== 3. Mischfall: Streifen vom Typ n06k2-01 zu X = n06k2-02 und umgekehrt (Anzahl je a, i = 0..5)"
for i in 0 1 2 3 4 5; do
  r1=""; r2=""
  for a in 0 1 2 3 4 5 6 7 8; do
    r1="$r1 $("$W/stripe" n06k2-02 $i $a n06k2-01 --all < "$W/input.txt" 2>&1 >/dev/null | awk '{print $5}')"
    r2="$r2 $("$W/stripe" n06k2-01 $i $a n06k2-02 --all < "$W/input.txt" 2>&1 >/dev/null | awk '{print $5}')"
  done
  echo "i=$i  X=-02,Y=-01:$r1   X=-01,Y=-02:$r2"
done

echo; echo "== 4. Typfreier Streifentest S(0,0) aller 96 Spezies (nur Paar-Ueberdeckung, Grenze 3e7 Knoten)"
mkdir -p "$W/tf"
ls "$W/xs" | sed 's/.txt$//' | xargs -P "$JOBS" -I{} sh -c "'$W/strip_dlx' 0 0 --nolabel --limit 30000000 < '$W/xs/{}.txt' | sed 's/^/{} /' > '$W/tf/{}.txt'"
cat "$W"/tf/n06k2-*.txt | awk '{for(i=1;i<=NF;i++){split($i,a,"="); v[a[1]]=a[2]} print $1, v["ueberdeckungen"], v["knoten"], ($NF=="ABGEBROCHEN")?"ABG":""}' > "$W/tf_summary.txt"
cat "$W/tf_summary.txt"
awk '$2==0' "$W/tf_summary.txt" | awk '{print $1}' > "$W/ex88.txt"
echo "ohne Paar-Ueberdeckung: $(wc -l < "$W/ex88.txt") Spezies"
if [ "${VOLL:-0}" = 1 ]; then
  echo; echo "== 4b. Bester Streifen je Spezies (i = 0..5, a = 0)"
  python3 best_strip.py "$W/strip_dlx" "$W/xs" "$W/ex88.txt" a0 3 | tee "$W/best.tsv"
else
  cp results/best_a0.tsv "$W/best.tsv"; echo "(4b aus results/best_a0.tsv uebernommen; VOLL=1 rechnet neu)"
fi
echo; echo "== 5. Knotenbilanz"
python3 bilanz.py "$REPO" "$W/tf_summary.txt" "$W/best.tsv"

echo; echo "== 6. LP-Relaxation des Streifens (Wurzel), Paare bzw. Paare + Labels"
printf "n06k2-21\nn06k2-10\nn06k2-01\nn06k2-02\n" > "$W/t4.txt"
python3 strip_lp.py "$REPO" "$W/t4.txt" 0 0 "$W/lp"
python3 strip_lp.py "$REPO" "$W/t4.txt" 0 0 "$W/lpl" --labels
echo "-- LP ab Tiefe d (n06k2-21, Stichprobe 150 LPs je Tiefe)"
python3 strip_lp_depth.py "$REPO" n06k2-21 0 0 5 150

if [ -n "${LEAN:-}" ]; then
  echo; echo "== 7. Kernelmessung Streifen-Segment (Lean ohne Mathlib, Checker ecTo aus Stufe 5a)"
  K="$W/km"; mkdir -p "$K"; cp "$REPO"/scripts/fernziel/lean_mds_q9_stufe5a/kmeas/{KDefs.lean,lakefile.toml,lean-toolchain} "$K/"
  (cd "$K" && export PATH="$LEAN:$PATH" && python3 "$HERE/kmeas/mk_strip_seg.py" n06k2-21 S21 1000 4 4 0 \
     && lake build Meas.S21D > /dev/null && lake env lean Meas/S21S0.lean 2>&1 | grep "type checking")
fi
echo; echo "FERTIG $(date -u)"
