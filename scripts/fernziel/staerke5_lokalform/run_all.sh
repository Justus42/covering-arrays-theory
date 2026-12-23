#!/bin/bash
# STAERKE5-LOKALFORM: volle Lokalform L3 (Nr. 364) an den bekannten Schicht-Kandidaten.
# Stufen je Lage: S0 Bogenzahl, S1 Schichten, S2 Familien (q-1 vertraegliche Schichten), S3 vertraegliche
# Familienpaare, S4 Lokalformen.  Eigene Programme (lagenboegen.c, stufen.c, klasse.c, elationen.py,
# huelle.py, ebenen_lf.py); die Ebene tw27 kommt unveraendert aus ../staerke5_ohne_e/ebenen.py.
# Laufzeit mit 4 Kernen 2024 s (Messung 23.12.2026): PG-Kontrollen unter 1 min; Boegen durch ein
# Paar in PG(2,27), tw27, tw27d je etwa 10 min (parallel); Ordnung 81: Klasse 10 s, Symmetriesuchen
# Ordnung >= 5 etwa 2 min, Ordnung 4 in drei Teilen je etwa 17 min (parallel), Frobenius etwa 14 min.
# Keine Einzelrechnung (ein Programmaufruf) laeuft laenger als 30 min.  Die Ausgabe enthaelt keine Zeiten
# und haengt nicht von der Reihenfolge der parallelen Teile ab.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/lagenboegen" lagenboegen.c -lm
gcc -O2 -Wall -o "$W/stufen" stufen.c
gcc -O2 -Wall -o "$W/klasse" klasse.c
LB="$W/lagenboegen"
ST="$W/stufen"

echo "== Positivkontrolle: PG(2,q), q = 5, 7, 8, 9, alle Boegen der Form einer Lage, Stufen =="
for e in pg5 pg7 pg8 pg9; do
    L=$(python3 -B ebenen_lf.py $e "$W/$e.txt")
    "$LB" "$W/$e.txt" $L alle > "$W/$e.w"
    echo "-- $e, Lage (V A B) = $L: $(tail -1 "$W/$e.w")"
    "$ST" "$W/$e.txt" $L "$W/$e.w"
done

echo "== Ansatzklasse K (k f(x-a) + l x^e + b) in PG(2,q): Klasse = alle Boegen der Form =="
for e in pg5 pg7 pg9; do
    python3 -B ebenen_lf.py tabellen $e "$W/$e.tab"
    "$W/klasse" "$W/$e.tab" > "$W/$e.k"
    if diff -q <(grep '^W' "$W/$e.k" | sort) <(grep '^W' "$W/$e.w" | sort) > /dev/null; then gleich=ja; else gleich=NEIN; fi
    echo "-- $e: $(tail -1 "$W/$e.k"); Klasse gleich der vollen Liste: $gleich"
done

echo "== PG(2,27), tw27, tw27d: Boegen durch ein Paar, Ergaenzung unter E_V, Stufen =="
for e in pg27 tw27 tw27d; do
    L=$(python3 -B ebenen_lf.py $e "$W/$e.txt")
    echo "$L" > "$W/$e.lage"
    "$LB" "$W/$e.txt" $L paar 0 0 1 0 > "$W/$e.p" &
done
wait
for e in pg27 tw27 tw27d; do
    L=$(cat "$W/$e.lage")
    echo "-- $e, Lage (V A B) = $L; Boegen durch das Paar (Gerade 0, Pos. 0), (Gerade 1, Pos. 0): $(tail -1 "$W/$e.p")"
    python3 -B elationen.py bahn "$W/$e.txt" $L "$W/$e.p" "$W/$e.w"
    "$ST" "$W/$e.txt" $L "$W/$e.w"
done
echo "-- Lagenbahnen (Elationen mit Achse = Translationsgerade, Zentren darauf):"
python3 -B elationen.py lagen "$W/tw27.txt" 756 756 1
python3 -B elationen.py lagen "$W/tw27d.txt" 756 756 729
echo "-- Kontrolle des Knuth-Schaetzers an tw27 (Suchknoten durch ein Paar; tatsaechlich siehe oben):"
"$LB" "$W/tw27.txt" $(cat "$W/tw27.lage") schaetz 0 0 1 0 2000 1

echo "== Coulter-Matthews-Ebene der Ordnung 81 (f = x^14), Lage ((unendlich), {Ferngerade, [x = 0]}) =="
L=$(python3 -B ebenen_lf.py cm81 "$W/cm81.txt")
echo "-- Lage (V A B) = $L; Lagenbahn unter (x, y) -> (x + s, y), s = 1, 3, 9, 27 (Basis von GF(81)):"
for s in 1 3 9 27; do python3 -B ebenen_lf.py verschiebung cm81 $s "$W/v$s.perm"; done
python3 -B elationen.py perm_bahn "$W/cm81.txt" $L "$W/v1.perm" "$W/v3.perm" "$W/v9.perm" "$W/v27.perm"
echo "-- Volle Aufzaehlung: Knuth-Schaetzer fuer die Suchknoten durch ein Punktpaar (cm81 und PG(2,81)):"
python3 -B ebenen_lf.py pg81 "$W/pg81.txt" > /dev/null
"$LB" "$W/cm81.txt" $L schaetz 0 0 1 0 3000 1
"$LB" "$W/pg81.txt" $L schaetz 0 0 1 0 3000 1
echo "-- Ansatzklasse K:"
python3 -B ebenen_lf.py tabellen cm81 "$W/cm81.tab"
python3 -B ebenen_lf.py tabellen pg81 "$W/pg81.tab"
"$W/klasse" "$W/pg81.tab" > "$W/pg81.k"
echo "   pg81 (Kontrolle, soll 2 q^2 (q-1) = 1049760): $(tail -1 "$W/pg81.k")"
"$W/klasse" "$W/cm81.tab" > "$W/cm81.k"
echo "   cm81: $(tail -1 "$W/cm81.k"); Herkunft der Normalformen (k l e a):"
grep '^PARAM' "$W/cm81.k" | awk '{t = ($2 == 0 ? "k=0" : "k=" $2) " " ($3 == 0 ? "l=0" : "l!=0,e=" $4); c[t]++} END {for (x in c) print "     " c[x] " x " x}' | sort
echo "-- Symmetriesuche: alle Boegen der Form, die unter der Skalierung u (Ordnung d) fest bleiben:"
for d in 80 40 20 16 10 8 5; do
    python3 -B ebenen_lf.py skalierung cm81 $d "$W/s$d.perm" > /dev/null
    "$LB" "$W/cm81.txt" $L invariant "$W/s$d.perm" > "$W/inv$d.w"
    echo "   d = $d: $(tail -1 "$W/inv$d.w")"
done
python3 -B ebenen_lf.py skalierung cm81 4 "$W/s4.perm" > /dev/null
python3 -B ebenen_lf.py frobenius cm81 1 "$W/fr1.perm"
for t in 0 1 2; do "$LB" "$W/cm81.txt" $L invariant "$W/s4.perm" $t 3 > "$W/inv4_$t.w" & done
"$LB" "$W/cm81.txt" $L invariant "$W/fr1.perm" > "$W/fr1.w" &
wait
echo "   d = 4 (drei Teile): $(cat "$W"/inv4_*.w | grep -c '^W') Boegen; Suchknoten $(cat "$W"/inv4_*.w | grep '^SUMME' | awk '{s += $3} END {print s}')"
echo "   Frobenius x -> x^3 (Ordnung 4): $(tail -1 "$W/fr1.w")"
echo "   Schaetzer fuer die nicht gerechneten Faelle (Skalierung der Ordnung 2, Frobenius x -> x^9):"
python3 -B ebenen_lf.py skalierung cm81 2 "$W/s2.perm" > /dev/null
python3 -B ebenen_lf.py frobenius cm81 2 "$W/fr2.perm"
"$LB" "$W/cm81.txt" $L schaetzinv "$W/s2.perm" 300 1
"$LB" "$W/cm81.txt" $L schaetzinv "$W/fr2.perm" 200 3
echo "-- Kontrolle der Symmetriesuche in PG(2,81) (d = 5; erwartet: die 80 Boegen k x^2, k != 1):"
python3 -B ebenen_lf.py skalierung pg81 5 "$W/p5.perm" > /dev/null
"$LB" "$W/pg81.txt" $L invariant "$W/p5.perm" > "$W/pinv5.w"
echo "   $(tail -1 "$W/pinv5.w"); davon in der Klasse K: $(grep '^W' "$W/pinv5.w" | sort | comm -12 - <(grep '^W' "$W/pg81.k" | sort) | wc -l)"
echo "-- Ausschnitt A = Huelle von K und allen gefundenen symmetrischen Boegen, Stufen:"
python3 -B huelle.py cm81 "$W/cm81_A.w" "$W/cm81.k" "$W"/inv*.w "$W/fr1.w"
"$ST" "$W/cm81.txt" $L "$W/cm81_A.w"
echo "fertig"
