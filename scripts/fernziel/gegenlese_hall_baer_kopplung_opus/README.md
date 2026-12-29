# Gegenlese Opus zu Dot, Nachtrag 335 (Hall-Baer-Kopplung)

Unabhängige Nachrechnung von §8 und §9 (s = 7) sowie des Außenseiter-Kriteriums aus §5.
Bericht: `docs/fernziel/GEGENLESE_HALL_BAER_KOPPLUNG_OPUS.md`.

`sh run_all.sh` (Standard 4 Threads, `NPROC=` setzbar) vergleicht 10 Ausgaben mit `ref/` (ohne Zeiten).
Benötigt: C-Compiler mit OpenMP, Python 3 mit NumPy. Liest Dots Restlisten
`../staerke5_hall_baer_kopplung_dot/ref/h1.txt`, `h2.txt` nur zum Abgleich.
Laufzeit hier: 439 s (4 Threads), fast ganz der h = 2-Rangtest.

Eigene F49: F7[i]/(i^2+1), theta = 2i (Dot: theta^2 = 3; isomorph). Kappentest über Punktvielfachheiten,
Normalform Spaltenstufenform unter GL2(F7), Bahnen unter allen 96 Abbildungen z -> g z, g z^7.
