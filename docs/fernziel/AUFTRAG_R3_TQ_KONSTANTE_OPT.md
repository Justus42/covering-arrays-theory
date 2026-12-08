# Auftrag D (ChatGPT): Die Konstante über 3 sichtbar machen (`t = q`)

**Ziel (eines):** Die Schranke `Δ(q, q+2, q) ≥ (3 + η) q^{q−2}` mit möglichst großem `η` und möglichst kleiner Schwelle `q ≥ Q` beweisen. Bisher gilt `η = 10⁻¹⁸` bei `Q = 10⁶³` (B3). Richtwert: `η ≥ 10⁻³` bei `Q ≤ 10¹²`, oder eine begründete Aussage, warum der Ansatz das nicht hergibt.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_STABILITAET_CHATGPT.md`, vollständig
- `R3_TQ_M3_ABSCHLUSS_CHATGPT.md`: §2 (L1–L10)
- `R3_TQ_STABILITAET_ABNAHME_CLAUDE.md`

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft ein unabhängiger Auftrag C (Ordnung); nicht darauf eingehen.

**Ausgangslage. Die Verluste sitzen an drei Stellen:**
1. **Lokaler Fehler** `e_q = 16,5 q^{−1/3} + 8/q` in L5/L6. Er kommt von der Schwelle `L = q^{2/3}` und der groben Zählung der Hoch-hoch-Kanten durch `C(H,2)`; die tripartite Struktur bleibt ungenutzt. Der Fehler zwingt im Stabilitätslemma zu `u ≥ 100 q^{−1/3}`, also `q ≥ (100/ε)³`.
2. **Stabilitätsparameter:** `τ = √u` und `δ = 8τ`.
3. **Kette G1–G5:** Ränder 0,99 / 0,93, Vereinigungsschranke 0,55, `c_5 = β/100`, `κ = c_5/10`, `η = κε`. Alle sind bewusst grob gewählt.

**Teilfragen (höchstens drei):**
1. **Lokalen Fehler verkleinern.** Ersetze `C(H,2)` durch eine tripartite Schranke und optimiere die Schwelle, gegebenenfalls zweistufig. Ziel ist `e_q = O(q^{−1/2})` oder besser, mit expliziten Konstanten.
2. **Kette neu optimieren.** Wähle `ε, δ, β, c_5` gemeinsam. Prüfe dabei, ob sich G3/G4 mit weniger Verlust führen lassen, etwa durch Zählen statt Vereinigungsschranke oder durch direkte Mittelung in G5.
3. **Ergebnis als Formel.** Gib `η` als Funktion der gewählten Parameter an, die beste Wahl, und die Schwelle `Q`. Zusätzlich eine endliche Formel analog M6. Ab welchem `q` übertrifft sie die bisherige endliche Schranke (`b'_q = (1 − q^{−2})/2`)?

**Prüfpflicht.**
- Jede neue lokale Ungleichung darf `S_0`, `S_1`, `S_2`, `S_3(q)`, Muster (6) und K2 nicht verbieten und muss für `q = 3` am Zeugen mit `ρ = 14/15` gelten.
- Alle Konstantenketten exakt mit Brüchen rechnen und den Code beilegen.

**Abbruchregel.** Ein Durchgang. Bringt Teilfrage 1 keinen besseren Exponenten als `q^{−1/3}`, optimiere nur Teilfrage 2 und nenne das Hindernis in Teilfrage 1 in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_KONSTANTE_OPT_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: bestes `η`, Schwelle `Q`, und ab welchem `q` die endliche Formel M6 geschlagen wird.
