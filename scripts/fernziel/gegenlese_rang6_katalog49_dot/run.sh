#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh A/run.sh
sh B/run.sh
echo "Gesamt: Referenzvergleich OK"
