#!/bin/bash
# Alle Laeufe dieses Auftrags (20.12.2026), in der gerechneten Reihenfolge. Bau:
#   gcc -O2 -o bahnsa bahnsa.c -lm
# Hinweis: Die Aufwaermlaeufe (Abschnitt 1) liefen mit einer Vorversion ohne --cand
# (entspricht --cand 1); ihre Logs sind nicht abgelegt, Werte stehen im Bericht.
B=./bahnsa
# 1. Kontrolle (4,6,4), Z4 bzw. Z4 x Translation
$B --v 4 --t 4 --k 6 --m 4 --B 92 --seed 1 --time 240 --stage 5000000 --out w464_z4_s1
$B --v 4 --t 4 --k 6 --m 4 --B 92 --seed 2 --time 240 --stage 5000000 --out w464_z4_s2
$B --v 4 --t 4 --k 6 --m 4 --trans --B 23 --seed 1 --time 240 --stage 5000000 --out w464_z4t_s1
$B --v 4 --t 4 --k 6 --m 4 --trans --B 23 --seed 2 --time 240 --stage 5000000 --out w464_z4t_s2
$B --v 4 --t 4 --k 6 --m 4 --B 92 --seed 1 --time 90 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out t1
$B --v 4 --t 4 --k 6 --m 4 --B 92 --seed 1 --time 90 --cand 32 --T0 0.3 --T1 0.03 --stage 1000000 --out t2
$B --v 4 --t 4 --k 6 --m 4 --B 92 --seed 1 --time 90 --cand 1 --T0 0.15 --T1 0.03 --stage 20000000 --out t3
$B --v 4 --t 4 --k 6 --m 4 --trans --B 23 --seed 1 --time 90 --cand 16 --T0 0.4 --T1 0.03 --stage 1000000 --out t4
$B --v 4 --t 4 --k 6 --m 4 --B 110 --minB 100 --seed 3 --time 60 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out chk   # -> CA_380 (B=101)
# 2. Hauptlauf (5,7,5), Runde A: Translation auf allen Spalten bzw. nur Z5
$B --v 5 --t 5 --k 7 --m 5 --trans --B 174 --seed 11 --time 1500 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out h575_t_s11
$B --v 5 --t 5 --k 7 --m 5 --trans --B 174 --seed 12 --time 1500 --cand 1 --T0 0.3 --T1 0.03 --stage 20000000 --out h575_t_s12
$B --v 5 --t 5 --k 7 --m 5 --B 870 --seed 13 --time 1500 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out h575_z_s13
$B --v 5 --t 5 --k 7 --m 5 --B 870 --seed 14 --time 1500 --cand 1 --T0 0.3 --T1 0.03 --stage 20000000 --out h575_z_s14
# Runde B: Translation nur auf Spalten 0..4, Start aus Bush-OA
$B --v 5 --t 5 --k 7 --m 5 --transcyc --bush --B 173 --seed 31 --time 1200 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out c575_bush_B173_s31
$B --v 5 --t 5 --k 7 --m 5 --transcyc --bush --B 173 --seed 32 --time 1200 --cand 1 --T0 0.3 --T1 0.03 --stage 20000000 --out c575_bush_B173_s32
$B --v 5 --t 5 --k 7 --m 5 --transcyc --bush --B 176 --seed 33 --time 1200 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out c575_bush_B176_s33
$B --v 5 --t 5 --k 7 --m 5 --transcyc --B 173 --seed 34 --time 1200 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out c575_rand_B173_s34
# Runde C: absteigend ab B = 190
$B --v 5 --t 5 --k 7 --m 5 --transcyc --B 190 --seed 41 --time 1200 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out d575_tc_rand_s41   # -> CA_4550 (B=186)
$B --v 5 --t 5 --k 7 --m 5 --transcyc --bush --B 190 --seed 42 --time 1200 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out d575_tc_bush_s42
$B --v 5 --t 5 --k 7 --m 5 --trans --B 190 --seed 43 --time 1200 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out d575_t_s43
$B --v 5 --t 5 --k 7 --m 5 --B 950 --seed 44 --time 1200 --cand 8 --T0 0.4 --T1 0.05 --stage 3000000 --out d575_z_s44
