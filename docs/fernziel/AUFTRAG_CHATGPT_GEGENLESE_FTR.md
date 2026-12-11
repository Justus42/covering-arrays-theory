# Auftrag ChatGPT: Gegenlese FT-R (Fable)

**Lesebasis (Branch `claude/zt-rang7`):**
- `docs/fernziel/claude/R3_TQ_FT_STOERUNG_FABLE.md` – Prüfgegenstand, vollständig
- `docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` – Satz FT (§1)
- `docs/fernziel/R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md` – H-R (§2, Schichtzerlegung)
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md` – §4.2 (KV-L)
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nachtrag 3 (Nr. 75)

**Rolle:** Du liest die Lieferung eines anderen Modells (Fable) gegen. Prüfer ≠ Autor. Jeden Schritt selbst nachrechnen, nichts übernehmen.

**Ziel (eins):** FT-R als richtig, reparierbar oder falsch einstufen.

## Teilfragen

1. **§1, Ansatz:** die Energieschranke `Σ_ℓ G_ν(ℓ)² ≤ (q−1)δ + u` für die gestörten Geradendefekte, und die Aussage, dass nur die punktweise Schranke `|F̂(f)| ≤ δ` bricht.
2. **§2, Satz FT-R:** jeden Schritt bis `(S₀² + q·S₀(S₀−τ)²/((q−1)τ))^{1/4} ≤ (δ²S₀)^{1/4} + (q·Λ(O))^{1/4}`. Stimmt der Grenzfall `u = 0` (= FT+)?
3. **Folgerungen im Fenster:** `Λ(O) ≥ (1−o(1))A²/(C₀+C)` für Rang 5/6 bei `u ≤ CA/q`, und Rang 6: `u ≥ (1−o(1))C₀^{−1/3}q^{8/3}`.
4. **Eigener Code:** kleine exakte Kontrollen (z. B. `q = 3, 4`, Rang 4/5: bekannte Zeugen plus künstliche Ausreißer, strukturiert und unstrukturiert), alle Identitäten und die Ungleichung exakt rational prüfen.

## Regeln

- **Abbruch:** Ist ein Schritt falsch und nicht in wenigen Zeilen reparierbar, Stelle und Gegenbeispiel angeben, Teilfrage 4 trotzdem kurz ausführen, aufhören.
- Keine neuen Sätze, kein Rang 7. Untergrenzen nie aufrunden.
- Kopf mit Ergebnistabelle (Teilfrage | Urteil | vorgeschlagene Belegart | Stelle).
- Code und unveränderte Rohausgabe mitliefern. Datei: `docs/fernziel/R3_TQ_GEGENLESE_FTR_CHATGPT.md`.
