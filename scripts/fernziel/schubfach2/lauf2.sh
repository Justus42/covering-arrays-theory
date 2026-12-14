#!/bin/sh
# Zweiter Block: Stufe 4, Kontrolle an echten T bei q = 4, Stern bei q = 6.
set -x
python3 stufe_r.py phi Z 3 4 4 10 30 > roh/phi_Z3_r4.txt
python3 stufe_r.py phi E 4 4 1 8 45 > roh/phi_E4_r4.txt
python3 stufe_r.py phi Z 5 4 1 8 45 > roh/phi_Z5_r4.txt
python3 global_check.py E 4 3 opt 60 > roh/global_E4.txt
python3 global_check.py Z 4 3 opt 60 > roh/global_Z4.txt
python3 stern_nichtlinear.py 6 300 > roh/stern_q6.txt
