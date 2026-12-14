#!/bin/sh
# Alle Laeufe des Berichts; Rohausgaben nach roh/.
set -x
python3 stern_nichtlinear.py 4 120 --linear > roh/stern_q4_linear.txt
python3 stern_nichtlinear.py 4 300 > roh/stern_q4.txt
python3 stern_nichtlinear.py 5 120 --linear > roh/stern_q5_linear.txt
python3 stern_nichtlinear.py 5 600 > roh/stern_q5.txt
python3 stufe3.py Z 5 60 10 > roh/stufe3_Z5.txt
python3 stufe3.py N5 5 60 10 > roh/stufe3_N55.txt
python3 stufe3.py Z 6 60 8 > roh/stufe3_Z6.txt
# Hier von Hand abgebrochen (Zeit): stufe3.py N6 6 60 8 war gestartet und wurde beendet, seine Teilausgabe verworfen.
# Nicht gelaufen: stufe3.py Z 7 und die phi-Laeufe in der urspruenglichen Laenge; weiter in lauf2.sh.
