# Auftrag LEAN-AXIOM-GATE: Axiome als Fehler, volles Build-Log (`docs/fernziel/AUFTRAG_LEAN_AXIOM_GATE.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code im Repo `Justus42/open-conjecture-targets`. Branch + PR, Justus merged. Höchstens 1 Runde.
- **Freigabe Justus (Chat 06.12.2026):** Für diesen Auftrag darf der Workflow `.github/workflows/can-464-lean.yml` geändert werden, obwohl er außerhalb von `ziele/can-464/` liegt. Sonst nichts außerhalb des Zielordners.
- Anlass: Abnahmen K3-C und K4. Die Axiomlisten der neuen Sätze erscheinen nur als `#print axioms` im Build-Log und machen den Lauf nicht rot; der Prüfer sieht das Log nur als vom Entwickler ausgewählten Auszug.

## Zu tun

1. **Gate:** neuer Schritt direkt nach „Build“. Er liest jede Zeile `… depends on axioms: [...]` aus `build.txt` und lässt den Lauf scheitern, wenn eine Liste etwas anderes enthält als `propext`, `Classical.choice`, `Quot.sound` (also auch `sorryAx`). Zeilen „does not depend on any axioms“ sind zulässig. Der Schritt gibt am Ende die Zahl der geprüften Zeilen aus und scheitert auch, wenn sie 0 ist.
2. **Bestand:** Prüfen, dass alle vorhandenen `*Checks.lean` ihre Hauptsätze per `#print axioms` ausgeben und das Gate auf dem heutigen `main` grün ist. Was bewusst `sorry` trägt (`Challenge.lean`), darf nicht über `#print axioms` in einer Checks-Datei auftauchen; falls doch: melden, nicht umbauen.
3. **Negativkontrolle:** auf einem Wegwerf-Branch eine Checks-Datei mit `#print axioms` eines Satzes, der ein eigenes `axiom` benutzt; Lauf muss rot werden. Lauf-ID im Bericht, Branch danach löschen.
4. **Volles Log:** Der Workflow lädt `build.txt` als Artefakt hoch. Zusätzlich gilt ab jetzt für jeden Lean-Auftrag: das vollständige `build.txt` des maßgeblichen Laufs als `versuche/<auftrag>-lauf<N>-build.txt.gz` committen, mit SHA-256 im Bericht. Auszüge nur zusätzlich.
5. Zeile in `ziele/can-464/STATUS.md`, Bericht in `versuche/lean-axiom-gate.md`.

## Abbruch und Lieferung

Kein Beweis wird geändert. Scheitert das Gate auf `main`: Ursache melden, anhalten. Lieferung: PR, Lauf-IDs (grün auf `main`-Stand, rot bei der Negativkontrolle), die neuen Workflow-Zeilen wörtlich im Bericht.

## Startzeile für Claude Code

> Lies im Repo `Justus42/covering-arrays-theory` (main) die Datei `docs/fernziel/AUFTRAG_LEAN_AXIOM_GATE.md` und führe sie im Repo `Justus42/open-conjecture-targets` aus. Die Workflow-Änderung ist von mir freigegeben.
