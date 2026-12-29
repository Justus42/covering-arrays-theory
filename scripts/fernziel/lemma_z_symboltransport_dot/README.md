# Reproduktion – Lemma Z Symboltransport

Python 3, Standardbibliothek; POSIX `sh`, `sha256sum`, `diff`, `mktemp`.
`PYTHONSAFEPATH=1 sh run.sh` prüft alle acht Ausgaben gegen die Referenz. Die Programme verwenden feste Zufallsstartwerte (wo Zufall vorkommt), keine Zeitwerte und keine Datenverbindung. `blocks.py` nutzt nur die lokale Datei `gauge.py`. Die nötigen Herleitungen stehen im begleitenden Markdown-Bericht, nicht im Programmcode. Die Prüfer testen kleine exakte Identitäten und Kontrollmodelle; die asymptotischen Sätze folgen aus den Handherleitungen im Bericht. Die Referenzen sind keine Aussage einer Gegenlesung durch eine andere Modellfamilie. Die künstlichen Vier-Spalten-Beispiele sind bewusst keine Gegenbeispiele im Fenster Länge p.
