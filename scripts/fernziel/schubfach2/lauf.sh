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
python3 stufe3.py N6 6 60 8 > roh/stufe3_N66.txt
python3 stufe3.py Z 7 60 9 > roh/stufe3_Z7.txt
python3 stufe_r.py phi Z 3 4 4 10 60 > roh/phi_Z3_r4.txt
python3 stufe_r.py phi E 4 4 1 14 60 > roh/phi_E4_r4.txt
python3 stufe_r.py phi Z 5 4 1 10 90 > roh/phi_Z5_r4.txt
python3 stufe_r.py phi Z 5 4 20 20 120 > roh/phi_Z5_r4_e20.txt
