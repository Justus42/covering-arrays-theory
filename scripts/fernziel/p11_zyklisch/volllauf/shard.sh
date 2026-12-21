#!/usr/bin/env bash
# Eine Shard des Volllaufs p = 11, K = 4, o in {0, 2} (Plan: volllauf/plan.txt).
# Aufruf (aus beliebigem Verzeichnis):  volllauf/shard.sh <k> [threads]      threads: Vorgabe nproc
# Schreibt nur nach volllauf/shard_<k>/:
#   journal.txt     je Einheit: Lösungszeilen "S o g2 <Wörter>", dann "U o g2 Knoten Lösungen Sekunden" (Wiederaufnahme)
#   einheiten.txt   je Einheit: o g2 Knoten Lösungen CPU-Sekunden (sortiert)
#   loesungen.txt   Lösungen (4 Wörter je Zeile, sortiert; Format wie teillauf/loes_o3.txt)
#   lauf.out, lauf.err   Ausgabe von netz (Summen, Fortschritt, Durchsatz)
#   meta.txt        Shard, Plan- und netz.c-SHA-256, Commit, Hardware, Wanduhr, Summen
#   SHA256SUMS      über die Dateien oben
# Abgebrochen? Einfach denselben Befehl erneut starten: erledigte Einheiten werden übersprungen.
set -euo pipefail
cd "$(dirname "$0")/.."
k=${1:?Shard-Nummer fehlt}; threads=${2:-$(nproc)}
N=$(sed -n 's/^# netz plan .* N=\([0-9]*\) .*/\1/p' volllauf/plan.txt)
[ "$k" -ge 0 ] && [ "$k" -lt "$N" ] || { echo "Shard $k ausserhalb 0..$((N-1))"; exit 1; }
sha256sum -c SHA256SUMS > /dev/null || { echo "SHA256SUMS im Programmverzeichnis stimmt nicht"; exit 1; }
d=volllauf/shard_$k; mkdir -p "$d" work
gcc -O2 -march=native -Wno-alloc-size-larger-than -o work/netz netz.c -lm -lpthread
start=$(date -u +%Y-%m-%dT%H:%M:%SZ); t0=$(date +%s)
echo "# $start Start/Wiederaufnahme Shard $k, $threads Threads" >> "$d/lauf.err"
work/netz run 11 4 "$threads" "work/shard_${k}_roh.txt" 0 2 --plan=volllauf/plan.txt --shard="$k" \
    --journal="$d/journal.txt" --zaehl=liste >> "$d/lauf.out" 2>> "$d/lauf.err"
t1=$(date +%s)
{ echo "# o g2 Knoten Loesungen CPU_Sekunden"; grep '^U ' "$d/journal.txt" | cut -d' ' -f2- | sort -n -k1,1 -k2,2; } > "$d/einheiten.txt"
grep '^S ' "$d/journal.txt" | cut -d' ' -f4- | sort > "$d/loesungen.txt" || true
want=$(awk -v k="$k" '!/^#/ && $4 == k' volllauf/plan.txt | wc -l)
have=$(grep -c '^U ' "$d/journal.txt")
[ "$want" -eq "$have" ] || { echo "Shard $k unvollständig: $have von $want Einheiten"; exit 1; }
cat > "$d/meta.txt" <<EOF
shard=$k
N=$N
einheiten=$have
knoten=$(awk '!/^#/ {s += $3} END {print s}' "$d/einheiten.txt")
loesungen=$(awk '!/^#/ {s += $4} END {print s}' "$d/einheiten.txt")
cpu_s=$(awk '!/^#/ {s += $5} END {printf "%.0f", s}' "$d/einheiten.txt")
wanduhr_letzter_aufruf_s=$(( t1 - t0 ))
threads=$threads
ende=$(date -u +%Y-%m-%dT%H:%M:%SZ)
plan_sha256=$(sha256sum volllauf/plan.txt | cut -d' ' -f1)
netz_c_sha256=$(sha256sum netz.c | cut -d' ' -f1)
commit=$(git rev-parse HEAD 2>/dev/null || echo ?)
cpu=$(lscpu | sed -n 's/^Model name: *//p')
gcc=$(gcc --version | head -1)
befehl=volllauf/shard.sh $k $threads
EOF
(cd "$d" && sha256sum journal.txt einheiten.txt loesungen.txt lauf.out lauf.err meta.txt > SHA256SUMS)
rm -f "work/shard_${k}_roh.txt"
echo "Shard $k fertig: $have Einheiten, $(sed -n 's/^knoten=//p' "$d/meta.txt") Knoten, $(sed -n 's/^loesungen=//p' "$d/meta.txt") Lösungen, Wanduhr $(( t1 - t0 )) s"
