# Unabhängiger Hall-Baer-Prüfer

`PYTHONSAFEPATH=1 NPROC=4 sh run.sh` vergleicht alle 19 Referenzdateien exakt.
Benötigt: Python 3, NumPy, C++17-Compiler (GCC/Clang mit OpenMP). Auf AVX2-Rechnern nutzt die F49-Rangrechnung SIMD, ansonsten den skalaren Zweig. Kein externer Solver, keine Katalogdatei. Die Laufzeit hängt von der CPU ab. Der verifizierte vollständige Wiederholungslauf auf vier Threads dauerte 317 s (exit 0); siehe ref/vollauf.txt. Kleinste Einträge (Planarblock und zwei Kontrollfamilien) werden explizit geprüft. Die letzten geometrischen Ausschlüsse und die Vollständigkeitsbegründung stehen im begleitenden Markdown-Bericht; die Rechnungen behaupten keine eigenständige Vollbegründung der Handbeweise. Quellstand: ref/sources.txt.
