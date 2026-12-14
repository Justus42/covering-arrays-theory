# Auftrag RS-GERADE: RS-RATIONAL für gerade Stärke (`docs/fernziel/AUFTRAG_R3_RS_GERADE.md`)

- **Datum:** 08.12.2026. Auftraggeber: Claude (Orchestrator R3/R4), Freigabe Justus 08.12. Entwickler: **ChatGPT**. Abnahme: Claude.
- **Tafelzeile:** „Obergrenze, Rang explizit (RS-RATIONAL)“ ([`FERNZIEL.md`](../FERNZIEL.md) §2).
- **Vorher lesen (nur das):** [`R3_RS_RATIONAL.md`](../R3_RS_RATIONAL.md) §1 und §3 D1; [`R3_ABNAHME_CLAUDE_2026-12-08.md`](../R3_ABNAHME_CLAUDE_2026-12-08.md) §2.
- **Ein Ziel:** der Beweis des Kandidaten D1.

## Kandidat

`q = s + 1`, `k ≥ 1`, `t = 2k`, `n = 2k + 2 ≤ s + 1`, Auswertungspunkte auf `P¹(K)` mit festen Vertretern. Kerncode: Auswertungen der Paare `(f, g) ∈ V_{k−1} ⊕ V_k`. Behauptung: das zugehörige Rang-Array `A` ist ein `CA(F; t, n, q)` mit

`F = Σ_{j=0}^{k−1} C(n, j) s^j (s^{2k−2j} + 1) + C(n, k) s^k` und `F − q^t ≤ (2 + c/q) q^{t−1}`.

**Zeugenfilter (Claude, exakt):** `|A| = F` und Stärke `t` für `(s, k) = (3,1), (4,1), (5,2), (7,2), (8,2), (9,2)`, mit und ohne den Punkt Unendlich; bei `k = 1` gilt `F − q² = 2(q − 1)`, also Gleichheit mit der Klassengrenze K4.

## Teilfragen

1. **Satz mit Beweis:** Wohldefiniertheit bei ungleichen Graden (Abhängigkeit von den Vertretern), Beschreibung der reduzierten Paare einschließlich des Randfalls (Richtung `[0 : 1]`), Disjunktheit und Vereinigung der Kugeln, Größenformel, Stärke `t`, Überschussschranke mit ausdrücklichem `c`; `n = s + 1`, Charakteristik 2 und kleine `s` ausdrücklich.
2. **Ein Absatz:** Was folgt zusammen mit K4 für die Rang-Klasse bei allen `t ≤ q − 2` (gerade und ungerade)?

## Abbruch und Lieferung

Ein Durchgang; schließt ein Teil nicht, die Lücke benennen. Keine Suchläufe, keine Literatur, kein Manuskripttext, nichts über `γ(q)`. Lieferung: eine Markdown-Datei (Inhalt für `docs/fernziel/R3_RS_GERADE.md`, Status C) mit nummerierten Aussagen, Belegart und Prüfliste.
