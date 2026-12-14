# Auftrag (ChatGPT): Gegenlese der Fable-Lieferung RESTMENGE-SCHRANKE

**Ziel (eines):** Die Aussagen in `docs/fernziel/claude/R3_TQ_RESTMENGE_SCHRANKE_FABLE.md` prüfen und je Aussage ein Urteil geben. Keine neuen Ergebnisse; Fehler mit Gegenbeispiel oder genauer Stelle.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main` (nach Merge der PRs #333 und des PR mit dieser Datei). Keine Repo-Änderung. Ein Durchgang. Code ausführen ist erwünscht; Rechenzeit höchstens etwa 1 Stunde.

**Lesebasis** (unter `docs/fernziel/`): die Lieferung; `AUFTRAG_FABLE_RESTMENGE_SCHRANKE.md`; deine `R3_TQ_RESTMENGE_CHATGPT.md` und `R3_TQ_GEGENLESE_KONZENTRATION_CHATGPT.md`; `R3_TQ_KONZ_REST_ABNAHME_CLAUDE.md`.

**Teilfragen (vier, in dieser Reihenfolge):**
1. **Satz Φ und Lemma S (§1.1–1.2).** Die drei Summen, die Identität `C(r−1,2) = C(r,2) − r + 1`, die Formel `a·m·(M₀ − m)`; Lemma S einschließlich der robusten Fassung und der Gleichwertigkeit mit deiner projektiven LP (`γ`-Formel). Gegenprobe der Formel `Φ` mit Code an deinen Zeugen (`q = 5`, `q = 9` FC).
2. **`q = 9` FC von Hand (§1.3).** Stimmen die Fasern (B1), (B2) und die Fallunterscheidung der 78 Schnittpunkte? (Dein Code hat das Zertifikat schon bestätigt; hier geht es um den Handbeweis.)
3. **Satz H (§1.4).** Beweis prüfen und mit Code gegenprüfen: `q = 4` und `q = 8`, Lage `q + 1` Punkte eines Bogens in einer Ebene plus ein Punkt, `M(Λ)` exakt oder eingegrenzt gegen `q²/2`.
4. **§2 und §3.** Die Schranke für axiale Sterne in §2.2; die Behauptung `M₁(FC) ≥ q²` in §3 (Ebene über einer imaginären Sehne) mit Code für `q = 5, 7` prüfen.

**Abbruchregel.** Ein nicht in wenigen Zeilen reparierbarer Fehler: Stelle und Gegenbeispiel nennen, weiter zur nächsten Teilfrage.

**Form.** Am Ende eine Tabelle: Aussage | Urteil (richtig / Lücke, reparierbar / falsch) | Begründung in einem Satz | Reparatur. Code vollständig, Rohausgabe unverändert.
