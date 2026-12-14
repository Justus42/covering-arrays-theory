# Auftrag ChatGPT: Gegenlese „Z-T robust“ (Claude Code)

**Lesebasis (Branch `claude/zt-robust`):**
- `docs/fernziel/claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md` – Prüfgegenstand, vollständig
- `scripts/fernziel/zt_robust/` – Prüfcode und Rohausgabe
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md` §4.2 – KV-L (Bedingungen 1–4)
- `docs/fernziel/R3_TQ_GEGENLESE_FTR_CHATGPT.md` – deine Gegenlese zu FT-R (Vergleich)

**Rolle:** Prüfer ≠ Autor (Autor ist Claude Code). Jeden Schritt selbst nachrechnen.

**Ziel (eins):** Satz P, Satz R und ihre Korollare als richtig, reparierbar oder falsch einstufen.

## Teilfragen

1. **Lemma T (§2.2) und Satz P (§2.3):** jeder Schritt, besonders die Abrechnung über die Nebenklassen aller Paarebenen und der Faktor `binom(q+1, 2)·A·u`.
2. **Satz R (§2.4) und Korollar R5 (§2.5):** die Lokalisierung, alle Konstanten aus §2.4, und der Schluss `u ≥ (2 − o(1))·A/q` in Rang 4–6 für jedes `C₀`.
3. **Korollare (§2.6–2.8):** KV-L periodisch-linear für `C₁ < 2` (Rang ≤ 6); Ausschluss von Fables Prüffamilie; Rang 7 für kleine Konstanten (Schwelle `C₀ ≤ 0,131525` bei `C = 7C₀`); Schichtform von H-R in Rang 6.
4. **Satz FL (§2.9) und Lemma U (§2.10):** Satz FL einschließlich der zitierten Bogenaussage (Qvist: Quelle und genaue Aussage prüfen); Lemma U und die Aussage, dass die Unabhängigkeit von `P` in der periodisch-linearen Klasse kein Hebel ist.

§3 (Skizzen) nur einordnen, nicht beweisen.

## Regeln

- **Abbruch:** Beim ersten nicht in wenigen Zeilen reparierbaren Fehler: Stelle, Begründung, wenn möglich Gegenbeispiel; danach nur prüfen, welche übrigen Teile davon unabhängig stehen, und aufhören.
- Keine neuen Sätze. Untergrenzen nie aufrunden.
- Kopf mit Ergebnistabelle (Aussage | Urteil | vorgeschlagene Belegart | Stelle).
- Code nur, wo er etwas prüft; dann mit unveränderter Rohausgabe. Datei: `docs/fernziel/R3_TQ_GEGENLESE_ROBUST_CHATGPT.md`.
