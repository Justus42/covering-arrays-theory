# Auftrag ChatGPT: Gegenlese „Rang 7 Dichotomie“ (Fable)

**Lesebasis (Branch `claude/zt-rang7b`):**
- `docs/fernziel/claude/R3_TQ_RANG7_DICHOTOMIE_FABLE.md` – Prüfgegenstand, vollständig
- `docs/fernziel/R3_TQ_RANG7_MOMENT_CHATGPT.md` – §2 (Momentformel), §1.2 und `raw.log` (22 Histogramme mit Rangzählungen)
- `docs/fernziel/claude/R3_TQ_RANG7_GEWICHTET_FABLE.md` §1 – Lemma S, Satz G
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nachtrag 7 (Nr. 80–85)

**Rolle:** Du liest die Lieferung eines anderen Modells (Fable) gegen. Prüfer ≠ Autor. Jeden Schritt selbst nachrechnen.

**Ziel (eins):** Nr. 80–84 als richtig, reparierbar oder falsch einstufen und die offene Stelle Nr. 85 an kleinen Fällen vermessen.

## Teilfragen

1. **Bereinigte Momentformel (§3):** `M4 = B + 36p²(1−p)(1−2p)·t₂ + 24p²(1−p)(1−3p)·u₂ + 24p³(1−p)·u₃′`. Herleitung prüfen, Definition von `u₃′` klären und an **allen 22** Histogrammen exakt nachrechnen.
2. **Satz M (§3):** Schluss von `t₂ + u₂ = o(q⁵)`, `u₃′ = o(q⁶)` auf „kein `W` im Fenster“; die notwendigen Größen `K₃, K₄, K₅`; die Schranken für `t₂, u₂, u₃′`; die Aussage zum sechsten Moment (Nullform).
3. **Satz R (§1) und die schärfere notwendige Bedingung Nr. 83:** jeden Schritt, besonders die Reduktion auf `J_N` und die Konstanten `q²/(4C₀)`, `q³/(2C₀²)`, `16C₀²`.
4. **Billige Klassen (§4) und Nr. 84 (§5.1):** die drei Klassen, für die Z-T in Rang 7 folgt; die Primkörper-Gegenfamilie (verdrehte Kubik, `q ≡ 2 mod 3`, `q·P(m<4) ≥ (q−1)²(q−2)/q³`), auch gegen das `q = 11`-Histogramm von `space3`, und ihr Ausschluss `δ > q⁴/4`.
5. **Messung zu Nr. 85 (wandernde Kollisionen):** Für die 22 Lagen (und, wenn schnell genug, zusätzlich `q = 13` mit zwei bis drei Lagen) die Formen in `J_N` für kleine `N` (z. B. `N = 2, 4, 8`) bestimmen und angeben, wie viele **verschiedene** Richtungen ihre Kollisionen zusammen treffen und wie die Energie- bzw. Anzahlverteilung über diese Richtungen aussieht. Nur Befund, keine Asymptotik.

## Regeln

- **Abbruch:** Ist ein Schritt falsch und nicht in wenigen Zeilen reparierbar, Stelle und Gegenbeispiel angeben, Teilfrage 5 trotzdem ausführen, aufhören.
- Keine neuen Sätze, keine Potenzsummen-Argumente (das ist ein späterer eigener Auftrag). Untergrenzen nie aufrunden.
- Kopf mit Ergebnistabelle (Teilfrage | Urteil | vorgeschlagene Belegart | Stelle).
- Code und unveränderte Rohausgabe mitliefern. Datei: `docs/fernziel/R3_TQ_GEGENLESE_DICHOTOMIE_CHATGPT.md`.
