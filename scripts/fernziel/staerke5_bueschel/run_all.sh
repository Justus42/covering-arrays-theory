#!/bin/sh
# STAERKE5-BUESCHEL: Bueschel T(u,z) von Ovalen mit zwei festen Fahnen; Translationspunkte der Ordnung 9, 25, 27, 49, 81.
# Laufzeit etwa 20 min mit 4 Kernen (Ordnung 25: 104 Punkte je etwa 25 s; Ordnung 9: alle Fahnen dreier Ebenen
# je etwa 5 min; Ordnung 81: C(Q) je etwa 1 min).  Keine Einzelrechnung ueber 6 min.  Ordnung 27: lauf27.sh (Langlauf, eigenes Protokoll).
# Erwartet ist ueberall "Fehler 0".  Ausgabe bytegleich zu output.txt; Laufzeiten gehen auf stderr.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
for c in buendel ptsuche do_suche cmenge; do gcc -O2 -Wall -o "$W/$c" $c.c; done
for e in pg9 hall9 hall9d hughes9; do python3 -B ebenen.py "$e" "$W/$e.txt"; done

# parallele Teile (Ausgabe in Dateien, danach in fester Reihenfolge)
(
  for e in hall9 hall9d hughes9; do echo "$W/buendel $W/$e.txt allefahnen > $W/af_$e.txt"; done
  for e in hall25 nf25 andre25 anf25; do echo "python3 -B treiber.py $W/ptsuche $e > $W/t_$e.txt"; done
) | xargs -P 4 -I{} sh -c '{}'

echo "== A. Ordnung 9: Kontrollen und Buendel an allen Fahnen (buendel.c, Geradenliste) =="
echo "-- pg9 Fahne ((unendlich), Ferngerade), u = (0,0), z = [y=0]"; "$W/buendel" "$W/pg9.txt" T 90 90 0 0
echo "-- pg9 alle (u,z) dieser Fahne"; "$W/buendel" "$W/pg9.txt" alleuz 90 90
for e in hall9 hall9d hughes9; do echo "-- $e alle 910 Fahnen"; cat "$W/af_$e.txt"; done
echo "-- hall9 Fahne 0 (96 Parabeln): alle (u,z)"; "$W/buendel" "$W/hall9.txt" alleuz 0 0
echo "-- hall9 (Translationsebene) an (P, Ferngerade), P = (unendlich), (0), (1), (4)"
"$W/buendel" "$W/hall9.txt" T 90 90 0 0
for P in 81 82 85; do "$W/buendel" "$W/hall9.txt" T $P 90 0 81; done

echo "== B. Koordinatensuche (ptsuche.c): mit und ohne Planaritaet (Satz PL) gleich =="
for e in pg9 hall9 pg13; do
  for P in inf 0 1; do
    j=0; [ "$P" = 0 ] && j=inf
    python3 -B koord.py $e $P $j "$W/k.txt"
    for pl in 0 1; do echo "-- $e P=$P planar=$pl"; "$W/ptsuche" "$W/k.txt" $pl | grep -v '^  N(w)'; done
  done
done

echo "== C. Ordnung 25: alle 26 Punkte P der Ferngeraden, Gruppe der Ordnung 24 (treiber.py) =="
python3 -B treiber.py "$W/ptsuche" pg25 inf
echo "-- pg27 (Ordnung 27, Kontrolle fuer lauf27.sh)"; python3 -B treiber.py "$W/ptsuche" pg27 inf
for e in hall25 nf25 andre25 anf25; do echo "-- $e"; cat "$W/t_$e.txt"; done

echo "== D. DO-Teil (do_suche.c): Ordnung 25 und 49, alle Punkte P, Satz W =="
mkdir -p "$W/d25" "$W/d49"
for e in pg25 hall25 nf25 andre25 anf25; do for P in inf $(seq 0 24); do
  j=0; [ "$P" = 0 ] && j=inf; python3 -B koord.py $e $P $j "$W/d25/${e}_$P.txt"; done; done
"$W/do_suche" "$W"/d25/*.txt > "$W/do25.txt"
head -1 "$W/do25.txt"; tail -n +2 "$W/do25.txt" | grep -v Fehler | awk '{split($1,a,"_"); print a[1], "|T_DO| =", $3}' | sort | uniq -c; grep Fehler "$W/do25.txt"
for e in pg49 hall49 nf49 andre49a andre49b andre49c anf49; do for P in inf $(seq 0 48); do
  j=0; [ "$P" = 0 ] && j=inf; python3 -B koord.py $e $P $j "$W/d49/${e}_$P.txt"; done; done
"$W/do_suche" "$W"/d49/*.txt > "$W/do49.txt"
head -1 "$W/do49.txt"; tail -n +2 "$W/do49.txt" | grep -v Fehler | awk '{split($1,a,"_"); print a[1], "|T_DO| =", $3}' | sort | uniq -c; grep Fehler "$W/do49.txt"

echo "== E. C(f) fuer x^2 ueber GF(27), x^14 (Coulter-Matthews) und x^2 ueber GF(81) (cmenge.c) =="
python3 -B - "$W" <<'PY'
import sys
import ebenen
W = sys.argv[1]
for q, ds in ((27, (2,)), (81, (14, 2))):
    F = ebenen.GF(q)
    with open('%s/cm%d.txt' % (W, q), 'w') as fh:
        fh.write('%d\n' % q)
        for r in F.add:
            fh.write(' '.join(map(str, r)) + '\n')
        for d in ds:
            fh.write(' '.join(str(F.pw(x, d)) for x in range(q)) + '\n')
PY
echo "-- GF(27): x^2"; "$W/cmenge" "$W/cm27.txt"
echo "-- GF(81): x^14, x^2"; "$W/cmenge" "$W/cm81.txt"

echo "== F. Autotopismen von tw27, tw27op (fuer lauf27.sh) =="
python3 -B bahnen.py

echo "== G. Satz A: symmetrische beta (do_beta.py) und Nuklei (nuklei.py), Ordnung 27 und 81 =="
for e in pg27 tw27 tw27op gandre27a gandre27b dickson81 dickson81op; do python3 -B do_beta.py $e inf 0 1; done
python3 -B do_beta.py pg81 inf
python3 -B nuklei.py pg27 tw27 tw27op dickson81 dickson81op
echo "-- Satz W an der DO-Parabel von tw27 und dickson81 (P = inf): C(Q) mit cmenge.c"
CMDATEI="$W/cmtw.txt" python3 -B do_beta.py tw27 inf > /dev/null; "$W/cmenge" "$W/cmtw.txt"
CMDATEI="$W/cmd81.txt" python3 -B do_beta.py dickson81 inf > /dev/null; "$W/cmenge" "$W/cmd81.txt"
