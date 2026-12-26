# Hall-Drittquotient: Prüfer

Lesestand: 20a1353469c890247f6d5b4f4b58f87a47ff64e4. Nur gelesen.
`PYTHONSAFEPATH=1 sh run.sh` reproduziert alle angegebenen numerischen Resultate ohne Internet; C++17, Python 3, POSIX utilities. Höchstens zwei rechnende Prozesse. Laufzeit des frischen Referenzlaufs: 2:18,759; Code 0.

- `src/coupled.cpp`: Hall-Matrizen, Ein-/Zwei-Baer-Ansatz, unabhängiger DD-Bitmengentest, vollständiger K25-Präfixregistertest und Paar-/Dreierkopplung H/G. p=7 ausdrücklich nur begrenzte Suche und verteilte Stichprobe.
- `src/carrier.cpp`: exakte Spur-/Determinantenprüfung über eingebetteten Körpern.
- `src/check.py`: K25minus-Punktprobe, reguläres Q/H/G-Gegenbeispiel zur automatischen Ergänzung und Dickson-Polynomkontrolle.
- `src/local_construct.py`: explizite additive MDS-Codes der Länge p+6 mit p+1 geerbten und zwei Baer-Klassen in einer Hall-kompatiblen Teilspreizung; direkte Rangprüfung und vollständige Rank-1-Prüfung aller Schnitttranslationen.
- `ref/`: Ergebnisse und Prüfsummen gelesener Quellen. Keine Kopie von Repo-Berichten.

Kein vollständiger Hall-Ausschluss bei beliebigem p und keine Behauptung, die kurzen Codes hätten eine eindeutig vollendete Hall-Ableitung.
