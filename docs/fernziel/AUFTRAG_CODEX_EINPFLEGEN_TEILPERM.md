# Auftrag (Codex): Abnahme der Kette TEILPERM → GERADENEINFACH einpflegen

Arbeite in `Justus42/covering-arrays-theory` auf einem neuen Branch `codex/einpflegen-teilperm` von `main` (nachdem PR #360 gemergt ist). Lies zuerst `AGENTS.md`, `RULES.md`, `STATUS.md`, `docs/ANSAETZE.md`, `docs/INDEX.md` und halte ihre Regeln ein.

**Vorlage (verbindlich):** `docs/fernziel/R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md` — Urteile des Prüfers. Übernimm Belegarten und Präzisierungen **wörtlich**; triff keine eigenen mathematischen Urteile, formuliere keine Sätze stärker oder schwächer. Bei Unklarheit: nicht raten, sondern im PR-Text als Frage auflisten.

## Aufgaben

1. **`docs/THEOREMS.md` §4:** Für die Urteile mit B, B-r und S der Vorlage je einen knappen Eintrag (Aussage, Belegart, Reichweite/Präzisierung, Fundstellen: Lieferung + Gegenlese). Bestehende Einträge zu Lemma Z/(ii) anpassen, nicht duplizieren.
2. **`STATUS.md`** (höchstens 4.000 Zeichen, nur aktueller Stand): (ii) auf den neuen Stand bringen (Satz L, Satz F, Fenster offen), Erledigtes streichen.
3. **`docs/ANSAETZE.md`:** Ast „Teilpermutationen“ als Abschnitt: was erledigt ist (mit Grund), was offen ist, welche Entwürfe verworfen wurden (`AUFTRAG_FABLE_UNTER_R.md`, nicht abgeschickt, wegen der Messung).
4. **`docs/RUN_LOG.md`:** Nach der dort üblichen Praxis für Theorie-Lieferungen Kurzzeilen (höchstens 300 Zeichen) für die Fable-Läufe vom 10.12. (Batch-IDs, Kosten stehen in den Abhol-Köpfen bzw. PR-Texten #352–#360) und die ChatGPT-Rechnungen (F1, F3, F4-A, Messung); Detaildokument = jeweilige Lieferung.
5. **`docs/INDEX.md`:** neue Dateien unter `docs/fernziel/` eintragen.
6. **`docs/UEBERGABE_R3R4_2026-12-11.md`:** nur die Abschnitte zu Stand und nächsten Schritten aktualisieren (Stand Abend 10.12.); §0 nicht ändern.

## Grenzen

Nur Dokumente; nichts unter `verifiers/`, `solvers/`, `results/` ändern; keine Mathematik neu herleiten; keine Dateien löschen. Vor dem Commit: `sha256sum -c verifiers/SHA256SUMS` und `git diff main -- verifiers/` (muss leer sein). Ein PR mit kurzer Liste der geänderten Abschnitte und offenen Fragen; Justus merged.
