# Auftrag Claude Code (Sonnet): Aufräumrunde und Register Nr. 134–170

**Repo:** github.com/Justus42/covering-arrays-theory. **Modell:** Sonnet, Denkstufe medium. Ordnungsarbeit, **keine neue Mathematik, keine inhaltlichen Änderungen**.

**Vorher:** `AGENTS.md`, `RULES.md`, `STATUS.md` und `docs/UEBERGABE_R3R4_2026-12-14.md` lesen. Neuer Branch `claude/aufraeumen-12-14` von `main`. Am Ende einen PR öffnen, danach nichts mehr auf den Branch pushen. Justus mergt.

## Aufgaben

1. **Aufträge archivieren.**
   - Verschiebe alle Dateien `docs/fernziel/AUFTRAG_*.md` mit `git mv` nach `docs/fernziel/auftraege/`. Ausnahme ist diese Datei: Sie wird erst am Ende mitverschoben.
   - Lege dort eine kurze `README.md` an (eine Zeile pro Datei: Datum, Empfänger, Ziel), erzeugt aus den Dateiköpfen.
2. **Abnahme-Datei aufteilen.**
   - `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` bleibt unverändert. Ergänze am Dateiende nur einen Schlussvermerk: „Fortsetzung ab Nachtrag 39: `R3_TQ_ABNAHME_2_CLAUDE.md`“.
   - Lege `docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md` an: Kopf, Verweis auf die erste Datei, und eine Tabelle „Nr. → Nachtrag → Datei“ für Nr. 1–170. Die Zuordnung liest du aus den Nachträgen.
3. **RUN_LOG archivieren.**
   - Verschiebe alle Zeilen vor dem 13.12.2026 unverändert nach `docs/RUN_LOG_ARCHIV_BIS_2026-12-12.md`.
   - In `docs/RUN_LOG.md` bleibt am Anfang ein Verweis darauf.
4. **Links nachziehen.**
   - Alle relativen und absoluten Links auf verschobene Dateien im ganzen Repo anpassen.
   - Die vier Links der Form `.../blob/claude/zt-moonshot/...` auf den Commit-SHA umstellen, auf dem die Datei damals lag (`git log` auf dem Merge des Branches).
   - **Pflicht-Gate:** Ein Linkprüfer läuft über alle `.md`-Dateien und meldet null tote relative Links. Skript und Ausgabe kommen in den PR.
5. **Register.** `docs/THEOREMS.md` §4: Jede Nr. 134–170 mit Belegart **B** bekommt eine Zeile im vorhandenen Format. Quelle sind die Nachträge 26–38, bei Widerspruch gilt der spätere. Das sind voraussichtlich: 137, 138, 139, 141, 142–146, 148, 149, 150–154, 157, 161, 163, 167. Für 145 und 149 gehört der Zusatz („+ Code“ bzw. „DRAT“) dazu. C, Messung und Vermutung nicht eintragen.
6. **`docs/ANSAETZE.md`:**
   - `TQ-LOCHSCHNITT`: Kriterium B in der Form über `Λ` trägt nicht (Nabenlage); Vermutung K widerlegt (Nr. 141).
   - Neuer Eintrag `TQ-SCHUBFACH` (Hierarchie, Nr. 142–146): Stufe 3 gibt die Konstante 3; Bruchstelle ist jetzt die Kugel-Stabilität `N_{≥2} ≤ C·r·q·e` (Nr. 167).
   - „Verworfen mit Grund“: punktweise Packungs-Stabilität `vc ≤ C·e` (Nr. 163).
7. **`docs/LITERATURE.md`:**
   - Best–Marbach–Stones–Wanless (DCC 2019), Potapov (Bitrades 2013) und weitere Quellen aus `R3_TQ_LITERATUR_PACKUNG_CHATGPT.md` §2, soweit dort als Werkzeug oder Antwort eingestuft.
   - Eine Beobachtungszeile: ca-tools PR #271 (Noulas, `CA(303;4,28,3)`, `CA(312;4,29,3)`, offen, 14.12.; Färbung des Konfliktgraphen für Reparaturzeilen).
8. **`STATUS.md`** (≤ 4.000 Zeichen, `wc -m`): R3/R4-Punkt auf Stand bringen. **`docs/INDEX.md`:** neue Ordner und Dateien.
9. **Neue Übergabe `docs/UEBERGABE_R3R4_2026-12-14b.md`** in der Form vom 14.12.:
   - §0 Regeln übernehmen.
   - §1 Kurzstand als Tabelle: Z-T-Linien, Lochschnitt, Schubfach-Hierarchie, Packung/Kugel.
   - §2 laufende Aufträge: keine.
   - §3 offene Punkte: Kugel-Stabilität, Kriterium B in neuer Form, Lemma K robust.

## Regeln

- `verifiers/` und geschützte Pfade nicht anfassen. Vor dem PR `sha256sum -c verifiers/SHA256SUMS` ausführen und prüfen, dass `git diff main -- verifiers/` leer ist.
- Dateiinhalte außer Links, Schlussvermerk und den genannten Registerdateien nicht ändern.
- Im PR-Text angeben:
  - Anzahl verschobener Dateien,
  - Anzahl geänderter Links,
  - Ausgabe des Linkprüfers,
  - eingetragene und ausgelassene Nummern mit Grund,
  - Widersprüche zwischen Quellen.
