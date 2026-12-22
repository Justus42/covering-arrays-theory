Durchsatzmessungen netz13 (Zaehlweg liste), p = 13, K = 6. Intel Xeon @ 2,30 GHz, 4 Threads, gcc 13.3 -O2 -march=native.
Journalformat: "U o g2 Knoten Loesungen Sekunden" (Einheit fertig) bzw. "A ..." (Einheit nach --knotenlimit abgebrochen).

o470_stichprobe40.journal
  work/netz13 run 13 6 4 out 470 470 --stichprobe=0/40 --journal=...
  46 Einheiten vollstaendig, 57 167 924 Knoten, 0 Loesungen; 105 s Wanduhr (allein auf der Maschine);
  Summe Einheitenzeiten / Knoten = 7,25 us je Knoten und Thread. Wiederholung mit Arbeitszaehler: 113 s,
  Arbeit 1,472e11 Listeneintraege, 3,07 ns je Eintrag und Thread; Journal (sortiert) gleich.
  Schaetzer (netz13 einh 13 6 300 1 40 470 470) fuer dieselben 46 Einheiten: exakt/Schaetzung 1,028 in der Summe.

o0_g58391.journal
  work/netz13 run 13 6 1 out 0 0 --stichprobe=20000/28094 --journal=...   (genau die Einheit (0, 58391), 1 Thread, allein)
  302 295 Knoten in 425,9 s = 1,41 ms je Knoten; Arbeit 9,404e10 Eintraege = 4,53 ns je Eintrag.
  Bueschellastige Einheit: fast alle Knoten liegen in der Bueschelphase mit Listen von 10^4 bis 4*10^5 Eintraegen.
  Schaetzer (einh, Saat 7, 300 Pfade): 285 044 Knoten (SE 17 500), Arbeit 8,87e10.

o0_stichprobe2000_limit2e7.journal
  work/netz13 run 13 6 4 out 0 0 --stichprobe=0/2000 --knotenlimit=20000000 --journal=...
  Vom Bearbeiter abgebrochen (eine Einheit lief nach 36 min noch); im Journal 14 von 15 Einheiten.
  9 Einheiten am Knotenlimit 2e7 ("A"), je 79-91 s mit 4 parallelen Threads: etwa 4,3 us je Knoten (tiefe Ergaenzungsphase).
  5 Einheiten vollstaendig: 3, 3, 953 Knoten (< 4 s) und 302 295 / 302 721 Knoten in 441 / 448 s (bueschellastig, ca. 1,5 ms je Knoten).
  Zeitangaben der letzten Einheiten teils mit einem zweiten Messlauf auf derselben Maschine ueberlappt (zu langsam gemessen).
