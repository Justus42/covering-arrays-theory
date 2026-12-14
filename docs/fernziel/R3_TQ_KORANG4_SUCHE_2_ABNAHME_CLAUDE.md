# Abnahme: KORANG4-SUCHE, zweiter Durchgang (Claude Code, PR #323) — 09.12.2026

- **Prüfer:** Claude (Opus, Orchestrator R3/R4), nicht Autor.
- **Lieferung:** [`messung/KORANG4_SUCHE.md`](messung/KORANG4_SUCHE.md), Abschnitt „Zweiter Durchgang“; CSV [`messung/korang4_ilp_2.csv`](messung/korang4_ilp_2.csv). Auftrag: [`AUFTRAG_KORANG4_SUCHE_NACHTRAG.md`](auftraege/AUFTRAG_KORANG4_SUCHE_NACHTRAG.md).
- **Eigener Code:** [`abnahme_korang4_2_check.py`](../../scripts/fernziel/ideen/abnahme_korang4_2_check.py) (eigene Körper und Nebenklassen aus [`abnahme_k4l_bau_check.py`](../../scripts/fernziel/ideen/abnahme_k4l_bau_check.py)), Ausgabe [`ideen/ABNAHME_KORANG4_2_AUSGABE.txt`](ideen/ABNAHME_KORANG4_2_AUSGABE.txt).
- **Zusammenführung:** PR #323 hatte Konflikte mit `main` (STATUS, RUN_LOG). Dieser Zweig enthält #323 vollständig plus Auflösung und Abnahme.

## Prüfung

| Punkt | Lieferung | Eigene Prüfung | Status |
|---|---|---|---|
| 58 Lösungen der CSV (`q = 3, 4, 5, 7, 8, 9`) | Kriterium in beiden Programmen erfüllt | alle 58 zulässig, `L` und `#W` gleich, keine abhängigen Paare | **B** |
| Bestwerte `#W` | 11 / 22 / 35 (34 mit Warmstart) / 74 / 94 / 588 | gleich | **B** (Zulässigkeit) |
| Untere Schranken des Lösers | 11 / 20 / 28 / 51 / 66 / 82 | Löserwerte, nur je `Λ`; für `q ≥ 7` schwächer als K4′ (53 / 68 / 85) | Lieferung |
| F0 Warmstart (Teil B) | 60 min, bleibt bei 34, Schranke 28 | verträglich mit Satz FA (`≥ 30`) | Lieferung |
| `verifiers/` | Gates bestanden | unverändert (Merge berührt `verifiers/` nicht) | **B** |

## Einordnung

- **Kein Rekord**, keine Verletzung von K4 oder K4′.
- Nur `q = 3` ist optimal gelöst (`μ(3) = 2`, FB1). Für `q ≥ 4` sind die Werte nur Obergrenzen je `Λ`.
- **Bei `q ≥ 7` ist die ILP-Suche schwächer als die Bauart:** ChatGPTs Bau liefert `#W = 73` (`q = 7`) und `105` (`q = 9`) gegen 74 und 588. Die Suchwerte für `q = 8, 9` sagen nichts über das Wachstum von `δ₄`.
- `q = 8`: 94 (`δ₄ = 30 < 4q`) ist der einzige Wert, der unter dem Bau (106) liegt.
- **Rekordchance:** `q = 4` braucht `#W ≤ 20` (Tabelle 328 = `16·20.5`); FA ist nach Satz FA `≥ 20`, für andere `Λ` gilt nur K4′ (`≥ 18`). `q = 5`: F0 `30 ≤ min #W ≤ 34`, Rekord bei 30–33.
- Abweichungen (Reihenfolge, 26 FD nicht gerechnet, kurze Überbuchung, Wandzeit statt CPU-Zeit) sind offen benannt und ändern die Aussagen nicht.

## HANDOVER

```
HANDOVER
run: ABNAHME-KORANG4-SUCHE-2 (09.12.2026)
branch: claude/abnahme-korang4-2 (enthaelt #323 + Konfliktaufloesung)
result: 58/58 Loesungen zulaessig (eigener Code); kein Rekord; nur q=3 optimal; ILP fuer q >= 7 schwaecher als Bau (73, 105)
evidence: abnahme_korang4_2_check.py, ABNAHME_KORANG4_2_AUSGABE.txt
verified: verifiers/ unveraendert
unverified: Loeserschranken (20/28/51/66/82) nur Loeser
deviations: #323 per Merge in diesen Zweig uebernommen
next: Entscheidung Justus (q = 4 exakt mit CP-SAT; F0 exakt; Korang-Leiter ruhen)
```
