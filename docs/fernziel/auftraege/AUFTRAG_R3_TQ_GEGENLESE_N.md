# Auftrag P (ChatGPT): Gegenlese N — D3′/D4′ und `Δ ≥ 3,0075·q^{q−2}` ab `q ≥ 10⁵`

**Ziel (eines):** Unabhängig prüfen, ob der Beweis in `R3_TQ_STABILITAET_D4_CHATGPT.md` (Auftrag N) korrekt ist. Fehler finden, nicht verbessern. Das Ergebnis wäre die neue stärkste Untergrenze für echte Covering Arrays auf der Diagonale `t = q`, `k = q + 2`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Literaturrecherche, keine Repo-Änderung. Ein paralleler Auftrag O (anderer Chat) kombiniert N mit M. Hier nur N prüfen.

**Lesebasis** (vollständig, alles unter `docs/fernziel/`):
- `R3_TQ_STABILITAET_D4_CHATGPT.md`: der zu prüfende Beweis (N1–N6).
- `R3_TQ_KONSTANTE_OPT_CHATGPT.md` (D): §1 (D1–D4) und §5, als Vorlage, die N ersetzt.
- `R3_TQ_STABILITAET_CHATGPT.md` (B3): S1–S4, insbesondere S2a, S4 (Multiplizität auf der Schnittgeraden) und S4a.
- `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` (A2): §2, L1–L10, insbesondere L1, L2, L6.
- `claude/R3_TQ_DICHOTOMIE_FABLE.md`: Satz Q (Q1–Q4), in den N eingesetzt wird.
- `R3_TQ_M_N_ABNAHME_CLAUDE.md`: meine Prüfung, als Vergleich. Erst lesen, wenn die eigene Prüfung fertig ist.

**Prüfpunkte (sechs, in dieser Reihenfolge):**
1. **N1c:** die Schranke `a_v + b_v ≤ 2d + 2m₀ + R_v` für schwache Knoten, die Funktion `g` (Monotonie, `h/8`-Lipschitz, `g(2d) ≤ d²`) und `Σ_B m₀ = 3s₀`. Stimmt `Σ_B R_v = R`?
2. **N1d–N1h:** die Finanzierung durch `F_M` (`F_M ≥ (h/14)D_M`), die Bedingungen `h ≥ 14C_A/(1−σ)` und `h ≥ 56C_A`. Wird in N1h etwas doppelt ausgegeben?
3. **D3′ (N2):** die Tabelle für `r_A`, `r_H` in den drei `k`-Bereichen, die Abschätzungen von N2a und der Übergang über L6 zu `ρ ≥ 1 − 12/q`.
4. **N3a–N3d:** das neue Fenster `q/2 ≤ k ≤ 13q/4` über L1/L2 bei `U = 1/27`, die Ungleichung N3c (`P_H/q² > 1`), „genau zwei H-Knoten“ und das Rücksetzen `D_* ≤ (9/4)fq − 2`. Ist das Rücksetzen zirkelfrei?
5. **N3e/N3f und N4:** Restüberschuss, strukturierte Zweier (Punkte auf `X* ∩ Y*`, Werte mit mehr als zwei Punkten), `t₃ ≤ 4bq`, `ν ≤ q + 2 + 2bq` und die Normierung zu `θ_N(u)`.
6. **N5/N6:** Auflösen nach `K_b/K` in beiden Vorzeichenfällen, die Mittelung mit D3′ und das Riemann-Zertifikat für `I₋`. Dazu die Tabellenwerte für `q = 10⁵` und die beiden Schwellen 4598 und 6893 exakt nachrechnen.

**Prüfpflicht.** Eigener Code, nicht der Liefercode:
- Punkt 6 exakt (rational).
- Die Ungleichungen N1c, N1f, N1g/N1h und D3′ an zufälligen lochfreien Mengen.
- D4′ an mindestens drei eigenen, fast minimalen Mengen mit `q ≥ 4592`, die keine bloßen Abwandlungen von `S₂`/`S₃` sind, sofern sich solche bauen lassen.

Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Findet sich ein Fehler, genau benennen, ob er die Konstante zerstört, verkleinert oder nur die Schwelle verschiebt, und dann aufhören.

**Lieferung.** Eine Markdown-Datei `R3_TQ_GEGENLESE_N_CHATGPT.md`. Je Prüfpunkt: korrekt, korrigierbar (mit Korrektur) oder falsch. Am Ende ein Satz: N bestätigt (Konstante, Schwelle), korrigiert oder widerlegt.
