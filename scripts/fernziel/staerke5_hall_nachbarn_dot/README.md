# Prüfer für STAERKE5_HALL_NACHBARSPREIZUNGEN_DOT.md

Lesestand 8e2682b5dff547aeeb189934890818c40b581db5. Kein Netzwerk erforderlich, keine Repo-Änderung. POSIX: `PYTHONSAFEPATH=1 sh run.sh`. GNU-kompatibler C++17-Compiler (64-/128-bit Ganzzahlen), Python ≥3.8. Höchstens zwei rechnende Prozesse. Erwartet ca. 7–10 Minuten auf vergleichbarer Hardware.

- allmarks / exceptional / normalize: tatsächliche markierte Graphsätze und Normierungszertifikate.
- single / single_norm: Einzelnachbartest mit gemeinsamem DD-A-Filter. Kein vorgegebener zweiter Spread.
- familygen / familysearch: gemeinsamer Normmaskenfilter. Geprüft sind Familien 0–98; die übrigen 1.215 nicht.
- normalizers / andre / canonical_full: zusätzliche Paarträgertests, logisch schwächer als der Einzelnachbartest.
- independent / markcheck / familycontrol / regulus_probe: direkte Kontrollen inklusive positiven Teilmodellen, negativen DD-Dreiern und fehlender Reguluslinie.
- finish / summarize: exakte Abdeckung und keine CAP. Referenzen stammen aus den tatsächlich vollständig durchlaufenen Einzelkomponenten, nicht aus angenommener Endausgabe. Der 27-Familien-Nachlauf stimmt bytegleich mit den ursprünglichen Entscheidungen.

Die Quelldateien mat.h/base.h übernehmen elementare Matrixarithmetik und Matching-Deckungszertifikate aus dem vorherigen eigenen Prüfer. Die Eingangsberichte werden nicht mitgeliefert; Prüfsummen in ref/source-sha256.txt. Die anderen Dateien werden beim Lauf vollständig aus F₇ bzw. bei den zwei Trägerproben F₅ erzeugt. Eine positive notwendige Konfiguration wäre kein MDS-Code.
