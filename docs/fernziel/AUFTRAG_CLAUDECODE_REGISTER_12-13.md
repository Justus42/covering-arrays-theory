# Auftrag Claude Code: Register Nr. 71–98 und Übergabe (Stand 13.12.)

**Repo:** github.com/Justus42/covering-arrays-theory. **Modell:** Sonnet, Denkstufe medium. Übertragungsarbeit, keine neue Mathematik.

**Vorher:** `AGENTS.md`, `RULES.md`, `STATUS.md` lesen. Neuer Branch `claude/register-12-13` von `main`. Am Ende PR per `gh api repos/Justus42/covering-arrays-theory/pulls …`; Justus mergt.

**Quellen (nur diese):**
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`, Nachtrag 2 bis 12 (Nr. 71–98, Urteile und Belegarten)
- `docs/UEBERGABE_R3R4_2026-12-11b.md` (Form und §0-Regeln der letzten Übergabe)
- arXiv:2612.15106 (Shokri, Moura, Stevens, „Covering Perfect Hash Families from a Generalization of Bush's Orthogonal Array Construction“, 9.12.2026) nur für die Literaturzeile

## Aufgaben

1. **`docs/THEOREMS.md` §4:** Für jede Nummer 71–98 mit Belegart **B** (auch „B nach Korrektur“, „B (Modell)“, „B (eingeschränkt)“) eine Zeile im vorhandenen Format, Belegart und Präzisierung wörtlich aus der Abnahme. Skizzen, C und offen nicht eintragen. Die Zeile zu Z-T („offen“) auf den Stand bringen: periodisch, `F_q`-linear, Rang 4–7 bewiesen (H, FT, Z7). Satz Z7 mit der korrigierten Konstante `c_K = β⁴/(16C₀⁴)`.
2. **`docs/ANSAETZE.md`:** Eintrag `TQ-ZT` aktualisieren (Rang 4–7 bewiesen, Front: rangunabhängige Fassung und KV-L; laufende Aufträge `AUFTRAG_FABLE_ZT_RANGUNABHAENGIG.md`, `AUFTRAG_CLAUDECODE_ZT_ROBUST.md`). Zählweg, viertes Moment, Dichotomie als Schema und Hankel-Ansatz als verworfen mit Grund (je eine Zeile).
3. **`docs/fernziel/FERNZIEL.md`:** Zeile „Stabilitätssatz“ auf den Stand bringen.
4. **`docs/LITERATURE.md`:** eine Zeile für arXiv:2612.15106 im vorhandenen Format. Einordnung: Bush-Verallgemeinerung für CPHF mit `k = q^n + 1` (`n ≥ 2`), obere Schranken; keine Überschneidung mit R3/R4 (`k = q+2`) und mit Phase 9B (`k = 20, 27`); verwandte Vorarbeit für die Lift-Linie. Hinweis: Tabellen werden laut Paper auch unter covering-arrays.org (Wagner, Simos) gepflegt.
5. **`docs/RUN_LOG.md`:** fehlende Kurzzeilen für Lieferungen aus Nachtrag 2–12 nachtragen (≤ 300 Zeichen, vorhandenes Format), vorhandene nicht ändern.
6. **`STATUS.md`:** ≤ 4.000 Zeichen (`wc -m`), R3/R4-Punkt auf den Stand bringen, Erledigtes streichen.
7. **Neue Übergabe `docs/UEBERGABE_R3R4_2026-12-13.md`** in der Form von 11b: §0 Arbeitsregeln (aus 11b übernehmen, dazu: Fable-Aufträge offen stellen; ChatGPT liest Fable gegen und umgekehrt; Fable-Fortsetzung bei Tokengrenze nur nach Freigabe; Aufträge als kopierbare Blöcke), §1 Kurzstand Z-T als Tabelle, §2 laufende Aufträge (die beiden oben), §3 offene Punkte. Keine eigenen mathematischen Urteile.

## Regeln

- Keine mathematischen Aussagen ergänzen, prüfen oder verbessern. Widersprüche zwischen Quellen im PR-Text auflisten, nicht entscheiden.
- `verifiers/` nicht anfassen; vor dem PR `sha256sum -c verifiers/SHA256SUMS` und `git diff main -- verifiers/` (leer).
- PR-Text: eingetragene Nummern je Datei, ausgelassene Nummern mit Grund, Widersprüche.
