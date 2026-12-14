# Abnahme: STERN-BAU (ChatGPT, 09.12.2026)

- **Prüfer:** Claude (Opus, Orchestrator R3/R4), nicht Autor.
- **Lieferung:** [`R3_TQ_STERN_BAU_CHATGPT.md`](R3_TQ_STERN_BAU_CHATGPT.md); Code und Rohausgaben unverändert in [`scripts/fernziel/ideen/stern_bau_chatgpt/`](../../scripts/fernziel/ideen/stern_bau_chatgpt/) (SHA-256 wie in der Lieferung). Auftrag: [`AUFTRAG_CHATGPT_STERN_BAU.md`](auftraege/AUFTRAG_CHATGPT_STERN_BAU.md).
- **Eigener Code:** [`abnahme_stern_bau_check.py`](../../scripts/fernziel/ideen/abnahme_stern_bau_check.py), Ausgabe [`ideen/ABNAHME_STERN_BAU_AUSGABE.txt`](ideen/ABNAHME_STERN_BAU_AUSGABE.txt). Beweise von Hand gelesen.

## Prüfung

| Aussage | Lieferung | Eigene Prüfung | Status |
|---|---|---|---|
| Stern als Teilproblem (S1–S4) | exakte Bedingungen und Budgets für Achsenstern und Zentralstern | gelesen | **B** |
| **Satz Z1** (Hyperebene mit `r ≥ 4` Spalten) | Zentralstern: `(r−2)(k+s) ≤ q−1` | von Hand: `(r−2)(k+s)` verschiedene W-Punkte in den `q−1` nichtzentralen Klassen von `U_ij` in `H` | **B** |
| **Satz Z2** (Schnittzählung) | `Jt² + (J−q−1)s ≥ q²(q−1) + (q²−2)t` | gelesen (Zählung wie K4′, `D_i` verliert nur auf der eigenen Achse) | **B** |
| Bogengröße (Voraussetzung von Z1) | aus dem Auftrag übernommen (Bose/Segre) | **erschöpfend gerechnet**: kein `(q+2)`-Bogen in `PG(3,q)` für `q = 4, 5, 7, 8` (Rahmen fest, Rest gesucht) | **B** für diese `q` |
| **Zentralstern ausgeschlossen** | `q = 4, 5, 7, 8`; reiner Stern auch `q = 9`; erste zulässige Zahlenmuster bei `q = 9` (mit `s > 0`) und `q = 11` | Ganzzahlrechnung gleich | **B** |
| **Satz A** (additiver Rest) | `R ⊆ b + B`, `B` additiv, `#B = q²` ⇒ `δ₄ ≥ 2((1−1/p)q² − 1)/(q+2)`, also `Ω(q)` | von Hand: K4′ bei `δ = 0` erzwingt einen Kern, Bild höchstens `q²/p` | **B** |
| **Satz Q** (Quadratgraph, `q` ungerade) | `R ⊆ {(x,x²)}` ⇒ `δ₄ ≥ (¼ − o(1))q` | von Hand: Kollisionspaare `c_d ± ad` auf `q + 1` Geraden, Cauchy–Schwarz | **B** |
| Zeuge `q = 7`, 71 Punkte | Korang 4, `δ₄ = 22` | zulässig, Stabilisator 1 | **B**; bester bekannter Wert bei `q = 7` (vorher 24) |
| Zeuge `q = 7`, 70 Punkte | Periode der Ordnung 7, also Korang 3 | Stabilisator 7 bestätigt | **B** |
| Zeugen `q = 5` (FD02, FD04) | je 37 Punkte, `δ₄ = 12` | zulässig, Stabilisator 1 | **B** (schwächer als FA mit 34) |
| Rechnungen Achsenstern | kein Zeuge `δ₄ < 3q` bei `q = 7`; nur Zeitlimits | – | Heuristik, keine Optima |

## Einordnung

- **Fables Stern ist in seiner reinen Form tot**, jedenfalls für `q ≤ 8`. Asymptotisch schließen Z1 und Z2 ihn nicht aus (bei `q = 11` erste zulässige Zahlenmuster).
- **Zwei natürliche algebraische Restmengen geben nur `Ω(q)`:** additive Flächen (Satz A) und der Quadratgraph (Satz Q). Für `δ₄ = o(q)` müsste `R` weder fast additiv noch ein Quadratgraph sein.
- **Neuer Bestwert `q = 7`:** `δ₄ = 22`, also `d = 22·7⁵ = 369 754`. Für `(7, 9, 7)` hat ca-tools keinen Eintrag; ein Tabellenvergleich ist nicht möglich.
- Bestwerte `δ₄`: 2, 6, 9, 22, 30, 24 (`q = 3, 4, 5, 7, 8, 9`). Das Verhältnis `δ₄/q` liegt zwischen 0,67 und 3,75 und zeigt keinen Trend.
- **Hinweis Lieferung:** ChatGPT fand `messung/korang4_kandidaten.json` nicht (404); die Datei liegt unter `scripts/fernziel/messung/out/korang4/`. Der Pfad im Auftrag war ungenau (Claude).

## HANDOVER

```
HANDOVER
run: ABNAHME-STERN-BAU (09.12.2026)
branch: claude/abnahme-stern-bau
result: Z1, Z2 B; Zentralstern q = 4,5,7,8 ausgeschlossen (B, Bogenfakt per Rechnung); Satz A, Satz Q B (algebraische Reste nur Omega(q)); q=7 Korang-4-Zeuge 71 (delta4 22) B
evidence: eigener Code (Zeugen, Boegen in PG(3,q), Ganzzahl Z1+Z2); Hand (Z1, A, Q)
verified: verifiers/ unveraendert
unverified: Optima der Achsenstern-Suche; Asymptotik des Sterns
deviations: Kandidatenpfad im Auftrag ungenau
next: Fable MU-OQ abholen und gegen Z1/Z2/A/Q abgleichen
```
