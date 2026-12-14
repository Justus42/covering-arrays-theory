#!/bin/bash
# Treiber aller protokollierten Laeufe, 4 nebeneinander.
# Aufruf: ./lauf.sh [Liste] [Protokoll]   (Vorgabe: laeufe.txt, roh/lauf_protokoll.txt;
#         zweiter Durchgang: ./lauf.sh laeufe2.txt roh/lauf2_protokoll.txt)
# Die Standardausgabe jedes Laufs steht unveraendert in roh/<Name>.txt,
# Befehle und Zeiten im Protokoll.
cd "$(dirname "$0")" || exit 1
export B=$(mktemp -d)
cc -O2 -o "$B/perfekt" perfekt.c && cc -O2 -o "$B/voll" voll.c || exit 1
LISTE=${1:-laeufe.txt}
export PROT=${2:-roh/lauf_protokoll.txt}
echo "START $(date '+%F %T'), $(nproc) Kerne, $(cc --version | head -1), $(python3 --version)" > $PROT
grep -v '^#' "$LISTE" | grep . | xargs -P 4 -d '\n' -I{} bash -c '
  zeile="$1"; name=${zeile%%|*}; befehl=${zeile#*|}
  echo "$(date +%T) START $name: $befehl" >> $PROT
  bash -c "$befehl" > roh/$name.txt 2>&1
  echo "$(date +%T) ENDE  $name: Status $?" >> $PROT' _ {}
echo "ENDE $(date '+%F %T')" >> $PROT
