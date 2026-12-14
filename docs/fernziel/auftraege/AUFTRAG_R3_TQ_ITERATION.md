# Auftrag C (ChatGPT): Iteriert die Fünf-Schnitt-Obstruktion bis zur Ordnung? (`t = q`)

**Ziel (eines):** Entscheiden, ob die Flächen-Kopplung M3+ die Ordnung `Δ(q, q+2, q) = ω(q^{q−2})` trägt. Gleichwertig: Strebt der überschussgewichtete Mittelwert `ρ̄` der lokalen Quoten in M3+ gegen 3?

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_STABILITAET_CHATGPT.md`, vollständig: S1–S4, G1–G5
- `R3_TQ_STABILITAET_ABNAHME_CLAUDE.md`, Abschnitt „Einordnung“
- `R3_TQ_FLAECHENTREU_CHATGPT.md`: §1–§3, Definition M3+, F1–F5
- `R3_TQ_M3_ABSCHLUSS_CHATGPT.md`: §2.1 (L1–L4) und §3 (Zeugentabelle)

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft ein unabhängiger Auftrag D (Konstante optimieren); nicht darauf eingehen.

**Ausgangslage.**
- B3 zeigt: Schnitte mit `ρ ≤ 1 + ε` tragen höchstens einen Anteil `1 − κ` des Überschusses. Also gilt `ρ̄ ≥ 1 + κε − o(1)`, für echte Arrays `Δ ≥ (3 + η) q^{q−2}`.
- Für die Ordnung müsste für **jedes** `λ < 3` der Überschussanteil der Schnitte mit `ρ ≤ λ` gegen 0 gehen.
- Lokale Profile mit `ρ` zwischen 1 und 3:
  - `S_3(q)` mit `ρ → 1`;
  - `S_1` (R8) mit `ρ = 2`;
  - Muster (6) mit `ρ → 2`;
  - K2 mit `ρ → 3`.
  K2 ist eine echte Menge, hat aber `d = (q−1)q^q`.
- **Messdaten (Claude, grob):** Die Tabellen-Arrays `(4,6,4)` und `(5,7,5)` haben `(Z+G)/(qJd) ≈ 0,54 / 0,62`, also `ρ̄` grob 1,6 bzw. 1,9. Bei kleinem `q` zwingt die Kopplung also nicht nahe an 3. Die Frage ist rein asymptotisch.

**Teilfragen (zwei):**
1. **Stufenstruktur.** Klassifiziere grob die lokalen Profile mit `ρ ≤ λ` für ein `λ` deutlich über 1, etwa `λ = 2 − ε` oder `λ = 2 + ε`. Gemeint ist eine Stabilität wie S1, aber eine Stufe höher. Für jeden Typ ist zu klären, ob er sich in M3+ fortpflanzen muss (wie `S_2` in G1/G2) oder ob er sich widerspruchsfrei in 4- und 5-Schnitten anordnen lässt.
2. **Entscheidung.** Genau eine der drei Antworten ist zu liefern:
   - **(Ja)** eine Iteration: Für jedes `λ < 3` tragen die Schnitte mit `ρ ≤ λ` in M3+ einen verschwindenden Anteil. Daraus folgt die Ordnung `ω(q^{q−2})` für echte Arrays, mit expliziter Wachstumsrate, falls möglich.
   - **(Nein)** ein M3+-konsistentes Konto mit `ρ̄ ≤ λ* < 3` und `d = O(q^{q−2})`. Die Kennzahlen `(m_F, a_F, b_F)` müssen in allen Schnitten jeder 2-Fläche übereinstimmen, und F1/F2 müssen gelten. Dann hat M3+ seine eigene Grenze `λ*`. Echte Mengen sind ausdrücklich erlaubt: Eine echte Menge wäre eine Konstruktion mit `Δ = O(q^{q−2})`.
   - **(Teilweise)** die größte Stufe `λ_1 > 1 + κε`, bis zu der die Obstruktion bewiesen iteriert. Dazu der Profiltyp, an dem sie stoppt.

**Prüfpflicht.**
- Jedes lokale Lemma darf die Zeugen `S_0`, `S_1`, `S_2`, `S_3(q)`, Muster (6) und K2 nicht verbieten.
- Jede M3+-Aussage muss für echte Mengen gelten; prüfe sie an K2 und `C_lin`.
- Ein Konto unter (Nein) muss die Budgetidentitäten F2 in jedem 4- und 5-Schnitt erfüllen.

**Abbruchregel.** Ein Durchgang. Ist keine der drei Antworten erreicht, liefere die Stufenstruktur aus Teilfrage 1, so weit gekommen, und den entscheidenden fehlenden Schritt in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_ITERATION_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: Ja, Nein oder Teilweise, mit `λ*` bzw. `λ_1`.
