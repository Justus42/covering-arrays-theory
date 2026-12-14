# Auftrag (Claude Code): LUECKEN – Zellen mit kleinem Abstand zwischen Boden und bester Obergrenze

**Modell:** Claude Code, Opus. **Budget:** höchstens 2 h, ein Durchgang. **Art:** Rechnung, Abgleich und Einordnung. **Keine Suchläufe, keine SAT-Läufe**, keine neuen Beweise.

## Ziel (eines)

Die Zellen finden, in denen eine exakte Bestimmung von `CAN(t, k, v)` am ehesten erreichbar ist. Daraus 1–3 Kandidaten für einen späteren Exaktlauf empfehlen. Jeder Kandidat bekommt eine Begründung, was sein exakter Wert über unsere Theorie aussagen würde.

## Regeln

- Pflicht vor jeder Aktion: `AGENTS.md`, `STATUS.md` und `RULES.md` lesen.
- `verifiers/` strikt nur lesen. Vor dem Commit `sha256sum -c verifiers/SHA256SUMS` ausführen und `git diff main -- verifiers/` prüfen (muss leer sein).
- Eigener Branch, PR gegen `main`; Justus mergt. Kein Commit auf `main`.
- `STATUS.md` höchstens 4.000 Zeichen, RUN_LOG-Kurzzeile höchstens 300 Zeichen. Schlussbericht mit HANDOVER-Block nach `RULES.md` §5.
- Keine Meldung nach außen.

## Vorgehen

1. ca-tools (`chrispbsmolen/ca-tools`) frisch klonen und den Commit notieren. Gelesen werden die Untergrenzen (`table/lower_bounds.csv`) und die besten bekannten Obergrenzen (Tabelle bzw. `ca_frame.csv`; welche Datei maßgeblich ist, steht in der ca-tools-Doku).
2. Für jede Zelle den Boden bilden: das Maximum aus dem ca-tools-Boden und unserem eigenen Wert. Unsere Werte stehen in `docs/fernziel/boden/BODEN_ABGLEICH.csv` und im Nachtrag A3 in `BODEN_ABGLEICH.md`: `(4,6,4)` 285, `(5,7,5)` 3372, `(6,8,6)` 49410. Zellen, deren Boden gleich der Obergrenze ist, gelten als gelöst. Sie werden gezählt und nach Art getrennt (OA mit Index 1, `t = 2`, `v = 2`, sonstige).
3. Für die ungelösten Zellen den Abstand `ob − boden` absolut und relativ zu `boden − v^t` berechnen. Dann je Familie die 10 kleinsten Abstände listen:
   - `t = 2`
   - `t = 3`
   - Diagonale `k = t + 2`
   - `t = q − 1`
   - übrige
4. Für die besten Kandidaten grob schätzen, ob ein Exaktlauf erreichbar ist, ohne ihn zu starten. Maßstab sind Größe und Symmetrie, verglichen mit `CAN(3,5,3) = 33` (gelöst) und `M3-Q3-M42-REST` (`docs/phase9/M3_EXAKT_KLEIN.md`, Größenordnung der dort offenen Fälle).
5. Je Kandidat in zwei Sätzen sagen, was ein exakter Wert über unsere Methoden zeigt:
   - Ist R1, B2 oder A3/M6 dort scharf?
   - Liefert ein optimales Array Strukturdaten für M3P/M4, zum Beispiel leere Geraden und Profile seiner 3-Schnitte?

## Lieferung

- `docs/fernziel/luecken/LUECKEN.csv` mit den Spalten `t, k, v, boden, quelle_boden, obergrenze, quelle_ob, abstand, rel_abstand, familie, ca_tools_commit`. Enthalten sind nur die ungelösten Zellen mit `abstand` unter den 50 kleinsten je Familie.
- `docs/fernziel/luecken/LUECKEN.md`: Ergebnis, Tabellen je Familie, Kandidaten und Einordnung, Gegenkontrolle, Pflichtfelder nach `AGENTS.md` §2.
- Gegenkontrolle: `CAN(3,5,3)` muss als gelöst erscheinen. `(4,6,4)` muss mit Boden 285 und Obergrenze 340 erscheinen, `(5,7,5)` mit 3372 und 4250. Weicht etwas ab, wird es genannt und nicht angepasst.

**Abbruchregel.** Ist keine Obergrenzentabelle eindeutig zu finden, nur die Untergrenzen-Seite liefern und die Lücke benennen.
