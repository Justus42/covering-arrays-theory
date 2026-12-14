#!/bin/bash
# loese.sh <name> <q> <r> [defekt_cnf-Optionen...]: CNF bauen, Kissat loesen, Rohausgabe nach roh/<name>.txt
# Umgebung: KISSAT, DRATTRIM (Pfade), ZEIT (Sekunden, Standard 1800).
# Bei UNSAT wird immer ein binaerer DRAT-Beweis geschrieben und mit drat-trim geprueft (danach geloescht).
# Bei SAT wird der Zeuge nach zeugen/<name>.txt geschrieben (ein Punkt je Zeile).
set -u
name=$1; q=$2; r=$3; shift 3
: "${KISSAT:?}"; : "${DRATTRIM:?}"; ZEIT=${ZEIT:-1800}
mkdir -p cnf roh zeugen
c=cnf/$name.cnf; d=cnf/$name.drat; o=roh/$name.txt
python3 defekt_cnf.py $q $r "$@" > $c
{
  echo "# $(date -u +%FT%TZ) defekt_cnf.py $q $r $* ; kissat --time=$ZEIT $c <drat binaer>"
  echo "# sha256 cnf: $(sha256sum $c | cut -d' ' -f1)  $(sed -n 2p $c)"
  s=$(date +%s.%N); "$KISSAT" --time=$ZEIT $c $d > $o.kissat 2>&1; rc=$?; e=$(date +%s.%N)
  grep -v '^v ' $o.kissat | grep -E '^s |process-time|^c solving|conflicts:|decisions:'
  echo "# kissat exit=$rc wall=$(echo "$e - $s" | bc) s"
  if [ $rc = 20 ]; then
    echo "# drat bytes: $(stat -c %s $d) sha256: $(sha256sum $d | cut -d' ' -f1)"
    s=$(date +%s.%N); "$DRATTRIM" $c $d -t 100000 > $d.log 2>&1; e=$(date +%s.%N)
    grep -ao 's VERIFIED\|s NOT VERIFIED\|verification time: [0-9.]* seconds' $d.log | sed 's/^/# drat-trim: /'
    echo "# drat-trim wall=$(echo "$e - $s" | bc) s"
  fi
  if [ $rc = 10 ]; then
    python3 zeuge.py $c $o.kissat $q $r > zeugen/$name.txt
    echo "# zeuge: zeugen/$name.txt sha256 $(sha256sum zeugen/$name.txt | cut -d' ' -f1) punkte $(wc -l < zeugen/$name.txt)"
  fi
} > $o 2>&1
rm -f $o.kissat
v=$(grep -o 's VERIFIED\|s NOT VERIFIED' $o | head -1)
[ $rc = 20 ] && [ "$v" = "s VERIFIED" ] && rm -f $d $d.log
[ $rc != 20 ] && rm -f $d
echo "$name: $(grep '^s ' $o) ${v:-} $(grep -o 'kissat exit=[0-9]* wall=[^ ]*' $o)"
