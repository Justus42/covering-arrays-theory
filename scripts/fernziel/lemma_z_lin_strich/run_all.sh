#!/usr/bin/env bash
# Lemma Z: Satz F ohne (Lin_q)? Reproduktion (Bericht docs/fernziel/LEMMA_Z_LIN_STRICH_OPUS.md).
# Abhaengigkeiten: Python 3 (getestet 3.13), python-sat (getestet 1.9.dev27, CaDiCaL 1.9.5 "cadical195").
#   Installation: pip install python-sat
#   Wiederverwendet (unveraendert, mit eigenen SHA256SUMS): ../lemma_z_st1q_klein/geo.py, phantom_sat.py,
#   ../lemma_z_st4/gf.py.
# Laufzeit: etwa 5 min auf einem Kern (gemessen 276 s am 26.12.2026, 4 vCPU, unter Nebenlast), davon ca. 4 min SAT.
# Weitere Suchlaeufe (q = 13, Dreierplatte, freie Suche) gehoeren nicht zur Reproduktion; Aufrufe und
# Ergebnisse in suchlog.txt, Rohausgaben in logs/ (nicht im Repo).
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
(cd ../lemma_z_st1q_klein && sha256sum -c --quiet SHA256SUMS)
(cd ../lemma_z_st4 && sha256sum -c --quiet SHA256SUMS)
strip() { sed -E 's/ \[[0-9]+s\]//'; }
{
  echo "== 1. Kontrollen (lineare und additive Codes GA, Invarianz unter Umbenennung)"
  python3 struktur.py kontrollen
  echo "== 2. C(a, theta) mit quadratischem Orthomorphismus und linearem Mate, q = 11, 13"
  python3 struktur.py cat 11
  python3 struktur.py cat 13
  echo "== 3. GDR-Code der Laenge 6 (q = 11) und seine Fasern"
  python3 struktur.py gdr6
  echo "== 4. C* (q = 9), n = 5, 6, und die Fasern von C*(6)"
  python3 struktur.py cstern
  echo "== 5. Lemma R: quadratische theta, laengste Codes der Form C_lang"
  python3 struktur.py lemmaR
  echo "== 6. Lemma N: alle PF-Codes der Laenge 5 und 6 ueber F_11 (Normalform)"
  python3 struktur.py pfklasse
  echo "== 7. Redei-Schranke erschoepfend, p = 11, 13"
  python3 redei.py 11 13
  echo "== 8. Fensterproben q = 11 um C(3, theta): quer (cat_x) und laengs (cat_z) zur Sonderachse (SAT)"
  python3 probe_sat.py fenster 11 cat_x 0 1 | strip
  python3 probe_sat.py fenster 11 cat_z 0 1 | strip
} > output.neu.txt
diff -u output.txt output.neu.txt && rm output.neu.txt && echo "OK: output.txt reproduziert"
