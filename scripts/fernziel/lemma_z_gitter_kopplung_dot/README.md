# Prüfer Lemma Z – Gitter-Kopplung

`sh run.sh` (auch mit PYTHONSAFEPATH=1) prüft SHA256SUMS, erzeugt die
Referenzausgabe neu und vergleicht byteweise. Die Hauptprüfung benutzt nur
Python 3 und sha256sum/diff.

- model.py: explizite Viererwürfel, vollständige Projektionen, Geradeneinfachheit,
  Kugeltreffer, disjunkte Einzelnachbar-Kreuze.
- structure.py: Odd-Cycle-Preis an echten Wortbeständen einschließlich positiver
  q=4,6 MILP-Zeugen, Regenbogen-Injektivität und Rückrekonstruktion.
- sparse6.py q b t: symbolischer Grundcode, lokale Bausteine und exakte
  Reparaturprüfung; q Zweierpotenz, b×b Gitter, t Zusatzpfade je Ecke.
  Option --no-tail lässt die vollständige teure Kugeltrefferauszählung aus,
  prüft weiterhin alle Flächen und Geraden symbolisch.
- optional_milp.py: explorative Entdeckersuche mit SciPy/HiGHS und
  Zeitgrenzen; nicht Teil des Replays. witnesses.json enthält nur die vier
  gefundenen positiven Zeugen. Alle anderen Solverläufe endeten im Limit,
  keine negative Entscheidung. Die Zeugen werden ohne Solver geprüft.

Der 22-Dimensionen-Lauf hat 4 Gitterecken und an jeder Ecke einen weiteren
disjunkten Pfad (insgesamt 3). Er verwendet --no-tail. Die übrigen
Sparse-Läufe rechnen das hohe Treffermoment exakt nach.
