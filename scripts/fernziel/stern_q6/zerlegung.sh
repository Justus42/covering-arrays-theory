#!/bin/bash
# zerlegung.sh <q> <parallel> [zeit_je_klasse]: eine Kissat-Instanz je Lam-Klasse (lam_klassen.py),
# Modell kern mit festem Lam. Rohausgabe je Klasse: roh/zerlegung_q<q>/k<idx>.txt; Übersicht: roh/zerlegung_q<q>.txt
# Umgebung: KISSAT, DRATTRIM, PROOF (siehe klasse.sh).
set -u
q=$1; par=$2; zeit=${3:-3600}
mkdir -p roh/zerlegung_q$q cnf/zq$q
[ -f roh/lam_klassen_q$q.txt ] || python3 lam_klassen.py $q > roh/lam_klassen_q$q.txt
grep -v '^#' roh/lam_klassen_q$q.txt | awk '{printf "%03d %s\n", NR, $1}' > cnf/zq$q/liste.txt
xargs -P $par -L 1 ./klasse.sh $q < <(awk -v z=$zeit '{print $1, $2, z}' cnf/zq$q/liste.txt) | sort > roh/zerlegung_q$q.txt
echo "# exit=20 UNSAT, 10 SAT, 0 unbekannt"; awk '{print $3}' roh/zerlegung_q$q.txt | sort | uniq -c
