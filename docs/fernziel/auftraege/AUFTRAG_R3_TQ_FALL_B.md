# Auftrag M (ChatGPT): Satz Q, Fall b mit Faktor 4 statt 6

**Ziel (eines):** In Fables Lemma Q2 Fall b (`nzh(C) ≤ 6·k_C` für jeden Schnitt) den Faktor 6 senken, möglichst auf 4, und die Kette Q3/Q4 mit dem neuen Faktor sauber neu schließen. Ergebnis wäre eine höhere Konstante in Satz Q für echte Arrays auf der Diagonale `t = q`, `k = q + 2`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Literaturrecherche, keine Repo-Änderung. Ein paralleler Auftrag N (anderer Chat) arbeitet an D3/D4. Diese bleiben hier unverändert und werden nicht angefasst.

**Lesebasis** (vollständig, alles unter `docs/fernziel/`):
- `claude/R3_TQ_DICHOTOMIE_FABLE.md`: Satz Q (Q1–Q4), §7 nennt die Skizze „leichte Ebenen über `Z_C` bezahlen“.
- `R3_TQ_KONSTANTE_OPT_CHATGPT.md` (D): §D3, §D4 (Absatz „Rollen“, Menge `I`).
- `R3_TQ_STABILITAET_CHATGPT.md` (B3): Definition von `ρ_C`, `Z_C`, `T_C`, Lochfreiheit.
- `R3_TQ_DICHOTOMIE_ABNAHME_CLAUDE.md` und `R3_TQ_GEGENLESE_Q_ABNAHME_CLAUDE.md`: Prüfstand von Q.
- `ideen/TQ_Q_KONSTANTE_SZENARIEN_AUSGABE.txt` (Skript `scripts/fernziel/ideen/tq_q_konstante_szenarien.py`): meine Nachrechnung.

**Vorgerechnet (Claude, 09.12.).** Gilt Fall b mit reinem Faktor 4 und bleibt sonst alles wie in Q, dann wird `κ = (1−42u)/(3−38u)` statt `(1−42u)/(4−36u)`. Damit `c = 3,0017` ab `10⁸`, `3,0034` ab `10⁹`, `3,0039` ab `10¹⁰`, Grenze `3,0042` (abgerundet). Die Schwelle `c > 3` fällt nur von etwa `5·10⁷` auf `3·10⁷`. Das Ziel ist also die Konstante, nicht die Schwelle.

**Teilfragen (drei, in dieser Reihenfolge):**
1. **Ungleichung.** Beweise `nzh(C) ≤ 4·k_C + R_C` für jeden 3-Schnitt einer echten Menge, mit einem expliziten Rest `R_C`. Ideal ist `R_C = 0`. Wo verliert der Beweis von Fall b die Faktoren (`C(j,2) ≤ j` für `j ≤ 3`, `m_F ≤ 2(m_F − 1)`)? Gib die Extremfälle an, an denen 6 bzw. 4 scharf ist.
2. **Doppelzählung.** Wenn `R_C` über `Z_C` oder `T_C` bezahlt wird: Diese Größen stecken schon in `ρ_C` und in der Bilanz von Q4 (`Z + G ≥ ρ̄·qJd/3`). Zeige ausdrücklich, dass nichts zweimal verbraucht wird. Schließe dazu Q3 und Q4 mit dem Rest neu. Falls die Kette dabei gekoppelt wird (`K_b` und `ρ̄` in einer Ungleichung), löse sie explizit auf.
3. **Konstante.** Rechne `c` für `q₀ = 10⁸, 10⁹, 10¹⁰` und die Grenze `q → ∞` mit eigenem Code, exakt oder auf 6 Stellen. Untergrenzen nur abrunden.

**Prüfpflicht.** Teilfrage 1 an `S₂`, `S₃(q)` und K2 (`Σ x_i ≡ 0`, `q = 3, 4`) nachprüfen, außerdem an mindestens einer zufälligen echten lochfreien Menge pro Schnittgröße. Den Rest `R_C` an diesen Beispielen ausrechnen. Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Gelingt Faktor 4 nicht, den besten bewiesenen Faktor `c_b ∈ (4, 6)` liefern, die Konstante dazu nennen und ein Gegenbeispiel oder den Engpass angeben, der 4 verhindert. Dann aufhören. Keine Arbeit an D3/D4.

**Lieferung.** Eine Markdown-Datei `R3_TQ_FALL_B_CHATGPT.md`. Status je Aussage (Beweis, Skizze, Vermutung). Am Ende ein Satz: neuer Faktor, Konstante und Schwelle, oder Faktor 6 bleibt (mit Grund).
