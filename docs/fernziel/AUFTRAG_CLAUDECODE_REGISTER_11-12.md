# Auftrag Claude Code: Register nachziehen (Nr. 23–70, Stand 11.12.)

**Modell:** Sonnet, Denkstufe medium. Reine Übertragungsarbeit, keine neue Mathematik.

**Vorher:** `AGENTS.md`, `RULES.md`, `STATUS.md` lesen. Branch `claude/register-11-12` von `main` (PR #369 muss gemergt sein; sonst von `claude/zt-rang6`). Am Ende PR per `gh api repos/Justus42/covering-arrays-theory/pulls …` (GraphQL gesperrt); Justus mergt.

**Quellen (nur diese):**
- `docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md`, §1 und §5–12 (Urteile Nr. 23–59)
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` inklusive Nachtrag (Nr. 58, 60–70)
- `docs/UEBERGABE_R3R4_2026-12-11b.md` §1 (Kurzstand Ordnungsfrage)

## Aufgaben

1. **`docs/THEOREMS.md` §4** (`t = q`, `k = q + 2`): Für jede Nummer mit Belegart **B** (auch „B-r“, „B nach Reparatur“) eine Zeile im vorhandenen Tabellenformat von §4: Aussage knapp, Geltungsbereich, Belegart wörtlich aus der Quelle, Link auf Lieferung bzw. Abnahme. Nummern mit „Skizze“, C oder „offen“ **nicht** eintragen.
   - Nr. 58 nicht eintragen (leer). Steht Nr. 58 schon irgendwo im Register, dort als „leer, siehe Nr. 60 (Rang 3)“ vermerken.
   - Satz H (Nr. 61) mit den Präzisierungen aus dem Nachtrag: `F_q`-lineare Hülle, mindestens `q+1` Spalten außerhalb `H`, Prioritätshinweis Bau Korang 4 §1.6 (7).
   - Die Vermutungen KV-H, KV-U, KV-L, Z-T, Z-D (Nr. 57) in den bestehenden Abschnitt für offene Aussagen von §4 oder als eigene Zeile „offen“ eintragen, je wie §4 es heute handhabt; Implikationskette als B.
   - Keine Untergrenze aufrunden, keine Konstante umformulieren. Im Zweifel wörtlich übernehmen.
2. **`docs/ANSAETZE.md`:** Einträge für die Wege 1–4, KV, Tiling-Brücke, Split-LP, MDS-Nähe, KV-Q als beendet bzw. geparkt mit Grund (je eine Zeile, Grund aus der Synthese). Neuer laufender Ansatz **„Z-T / lateinische Hülle“**: Stand Satz H (Rang 4/5), Front Rang 6/7, `F₄`-Hülle `8 ≤ s_min ≤ 24`, nächster Schritt „Rang-6-Suche `q = 5` lokal“.
3. **`docs/fernziel/FERNZIEL.md`:** Zeile für das Fernziel „Stabilitätssatz für lateinische Hyperwürfel (Z-T ⇒ mit Störung KV-L ⇒ Lemma Z)“ im vorhandenen Tafelformat, Stand wie in Aufgabe 2.
4. **`docs/RUN_LOG.md`:** Für jede Lieferung, die in Synthese oder Abnahme verlinkt ist und noch keine Kurzzeile hat, eine Zeile nachtragen (≤ 300 Zeichen, Format `Datum | Lauf-ID | Ziel | Ergebnis | Belegart | Detaildokument`). Vorhandene Zeilen nicht ändern.
5. **`STATUS.md`:** höchstens 4.000 Zeichen. Nur den R3/R4-Punkt unter „Offene Entscheidungen“ auf den Stand bringen (Satz O, Kette, Satz H, Front Rang 6/7); Erledigtes streichen, Zeichenzahl prüfen (`wc -m`).

## Regeln

- Keine mathematischen Aussagen ergänzen, prüfen oder „verbessern“. Bei Widersprüchen zwischen Quellen nicht entscheiden, sondern im PR-Text auflisten.
- `verifiers/` nicht anfassen; vor dem PR `sha256sum -c verifiers/SHA256SUMS` und `git diff main -- verifiers/` (leer).
- Geschützte Pfade laut `STATUS.md` ohne Diff.
- PR-Text: Liste der eingetragenen Nummern je Datei, Liste der ausgelassenen Nummern mit Grund, offene Widersprüche.
