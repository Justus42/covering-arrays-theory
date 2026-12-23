#!/bin/sh
# Eigenfamiliaere Gegenlese zu STAERKE5-OHNE-E (frischer Agent, eigene Programme, ohne boegen.c).
# Schnell (etwa 1 min): Stichprobe hall9 (Zeugen, Bogenzahl einer Lage), Satz L (d) im RS-Modell.
# Mit ALLE=1 zusaetzlich alle 4095 Lagen von hall9, hall9d, hughes9 (etwa 10 min je Ebene, reines Python);
# die damalige Ausgabe steht in alle_lagen_output.txt.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
python3 -B stichprobe_hall9.py
python3 -B satzL_d.py
if [ "${ALLE:-0}" = 1 ]; then
    for e in hall9 hall9d hughes9; do python3 -B alle_lagen.py $e; done
fi
