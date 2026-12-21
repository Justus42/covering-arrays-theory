# Hilfsrechnungen zum Lean-Bauplan MDS q = 9

Zu [`docs/fernziel/LEAN_MDS_Q9_BAUPLAN_OPUS.md`](../../../docs/fernziel/LEAN_MDS_Q9_BAUPLAN_OPUS.md) §2.4. Beide Skripte
laufen in einer Kopie von `../mds_q9_t7/` (sie importieren `step.py`, brauchen `cand2` und `species4.json`):

```
cp -r ../mds_q9_t7 /tmp/t7 && cp pat_test.py lp2.py /tmp/t7/ && cd /tmp/t7
gcc -O2 -o cand2 cand2.c && python3 species4.py   # erzeugt species4.json (nauty/dreadnaut nötig)
python3 pat_test.py > pat_test_output.txt          # ca. 3 min
python3 lp2.py 'EWmax5:16/-3'                      # LP-Relaxation, HiGHS-IPM, Zeitgrenze 900 s
```

- `pat_test.py`: je Spezies der Stufe 2 → 3 (t = 7) Kandidatenzahl, Zahl der offenen 3-Muster ohne Kandidat
  (trivialer Unmöglichkeitsbeleg) und Zahl der Muster mit genau einem Kandidaten (erzwungene Zeile).
  Ergebnis: 0 von 96 Spezies haben einen solchen Beleg; kein Muster ist erzwungen.
- `lp2.py`: LP-Relaxation der exakten Überdeckung (Farkas-Zertifikat wäre ein kompakter Nichtexistenzbeleg).
  Ergebnis für `EWmax5:16/-3`: nach 900 s nicht entschieden (Zeitgrenze). Keine Aussage.
