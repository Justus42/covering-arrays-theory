# Auftrag Claude Code: Register Nr. 99–126 und Übergabe (Stand 14.12.)

**Repo:** github.com/Justus42/covering-arrays-theory. **Modell:** Sonnet, Denkstufe medium. Übertragungsarbeit, keine neue Mathematik.

**Vorher:** `AGENTS.md`, `RULES.md` und `STATUS.md` lesen. Neuer Branch `claude/register-12-14` von `main`. Am Ende einen PR öffnen, danach nichts mehr auf diesen Branch pushen. Justus mergt.

**Quellen (nur diese):**
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`, Nachträge 13–24 (Nr. 99–126, Urteile und Belegarten; bei Widerspruch gilt der spätere Nachtrag)
- `docs/UEBERGABE_R3R4_2026-12-13.md` (Form und §0-Regeln)
- die dort verlinkten Lieferungen, nur zum Nachschlagen von Formulierungen

## Aufgaben

1. **`docs/THEOREMS.md` §4:**
   - Für jede Nummer 99–126 mit Belegart **B** eine Zeile im vorhandenen Format. Das gilt auch für „B (Modell)“, „B in reparierter Fassung“, „B mit Reichweite“ und „B (Implikation)“. Belegart und Präzisierung wörtlich aus der Abnahme.
   - Die vorläufigen Zeilen „Pseudo-1 … Pseudo-4“ und „Grad4-1“ durch die Nummern 113–118 ersetzen und auf B setzen. Die sicheren Werte nach Nachtrag 20 übernehmen: 2,7649 statt 2,7650.
   - Die Zeilen zu Z-T robust (#378, Nachträge 15 und 17) eintragen: P, R, R5, KV-L Rang ≤ 6 mit `C₁ < 2`, Rang 7 kleine `C₀`, Schichtform, FL in reparierter Fassung, Lemma U mit Reichweite. Falls sie noch fehlen, mit eigenen Nummern; die Nummern vergibt die Abnahme, fehlende im PR-Text melden.
   - C, Skizzen, Messungen und Einschätzungen nicht eintragen.
2. **`docs/ANSAETZE.md`:**
   - Eintrag `TQ-ZT` aktualisieren: rangunabhängig offen; Satz T (B); voller Rang = Lage `A_q`; Grad 2 und Grad 4 in `A_q` gerechnet (Nr. 113–119); die Zweiwertigkeit trägt, reine Momente kaum (Messung/Arbeitshypothese).
   - Neue Einträge `TQ-LOCHSCHNITT` (#379, #383: Kriterien (4), A, B offen) und `TQ-STARRHEIT` (Nr. 120–123, K2 offen).
   - Je eine Zeile „verworfen mit Grund“ für lokales Zählen schwerer Flächen (Nr. 125, Modell) und Unterraum-Spektren (Nr. 126, C).
3. **`docs/fernziel/FERNZIEL.md`:** die Zeile „Stabilitätssatz“ auf den Stand bringen.
4. **`docs/RUN_LOG.md`:** fehlende Kurzzeilen nachtragen, vorhandene nicht ändern.
5. **`STATUS.md`:** höchstens 4.000 Zeichen (`wc -m`). Den R3/R4-Punkt auf den Stand bringen, Erledigtes streichen.
6. **Neue Übergabe `docs/UEBERGABE_R3R4_2026-12-14.md`** in der Form vom 13.12.
   - §0 Arbeitsregeln aus der letzten Übergabe übernehmen, dazu:
     - nach dem Nennen eines PR nichts mehr auf dessen Branch pushen; jede Lieferung auf frischem Branch von `main`;
     - Fable-Aufträge künftig eher über die Claude-App, weil das Bridge-Guthaben fast aufgebraucht ist;
     - zertifizierte Rechnungen speichern ihre ganzzahligen Dualfaktoren.
   - §1 Kurzstand als Tabelle mit drei Linien: Z-T, Lochschnitt, Starrheit.
   - §2 laufende Aufträge: keine.
   - §3 offene Punkte: Kriterium B, K2, Schubfach zweiter Ordnung, Grad 4 für `q = 5`.
   - Keine eigenen mathematischen Urteile.

## Regeln

- Keine mathematischen Aussagen ergänzen, prüfen oder verbessern. Widersprüche zwischen Quellen im PR-Text auflisten, nicht entscheiden.
- `verifiers/` nicht anfassen. Vor dem PR `sha256sum -c verifiers/SHA256SUMS` ausführen und prüfen, dass `git diff main -- verifiers/` leer ist.
- PR-Text: eingetragene Nummern je Datei, ausgelassene Nummern mit Grund, Widersprüche.
