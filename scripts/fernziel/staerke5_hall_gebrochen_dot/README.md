# Hall-Quotienten: gebrochen-lineare Träger

    PYTHONSAFEPATH=1 sh run.sh

POSIX-sh, Python 3 (Standardbibliotheken), C++17 mit GNU-kompatiblem Compiler (unsigned __int128, bitset-Suchmethoden der libstdc++). Kein Netz; höchstens zwei rechnende Prozesse parallel. Quelle/Lesestand: 9934f3fb5cfac96dd137159b81894c3878c2898f, Prüfsummen in ref/source-sha256.txt.

mixed.cpp: vollständige C1-Parameterliste; Matching plus passende Kantenüberdeckung.
opposite.cpp / opposite3.cpp: Paar- bzw. Drei-Paar-Matchingpreis für entgegengesetzt markierte affine Träger.
oppositeDD.cpp / sameDD.cpp: echte DD-Auswahl bei Ordnung 49, Ziel 27.
doubleDD-clique.cpp: vollständiger DD-Test der beiden doppelt abgeleiteten Träger, Ziel 29; projektive Konjugation, erste Kantenbahnen, Cliquenfärbung und echte Dreierprüfung.
clique_control.cpp: unabhängige direkte Blockrang- und Teilmengenkontrollen.
check_fraction.py: Normalformen, Determinantenstufen, Gegenbeispiele und unabhängige projektive Konjugationsrechnung.
local.py: früheres tatsächliches kurzes Rang-2-Gegenbeispiel, hier erneut geprüft für p=5,7.

Kein Ausschluss aus CAP. Keine Rechnung zum Rang-1-hh-Fall. Die Rechneraussagen sind bedingt auf die Hall-/regulären Nachbarträger, keine vollständige Klassifikation sämtlicher Translationsebenen. Der getrennte Bericht enthält alle Herleitungen.
