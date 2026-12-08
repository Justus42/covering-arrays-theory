# Auftrag B3 (ChatGPT): Stabilität und Fortpflanzung, eine Konstante über 3 auf der Diagonale `t = q`

**Ziel (eines):** Für echte Arrays `Δ(q, q+2, q) ≥ (3 + η − o(1)) q^{q−2}` mit explizitem `η > 0` beweisen. Gleichwertig: In M3+ gilt `Z + G + qP_1 ≥ (1/3 + η') qJd` für ein explizites `η' > 0`. Das ist eine Konstante, nicht die Ordnung.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_M3_ABSCHLUSS_CHATGPT.md`, vollständig: L1–L7, besonders der Gleichheitsfall in L4
- `R3_TQ_FLAECHENTREU_CHATGPT.md`, vollständig: F1–F5, Produktlemma
- `R3_TQ_A2B2_ABNAHME_CLAUDE.md`

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft eine Rechnung zum exakten `ρ_q` für kleine `q`; nicht darauf eingehen.

**Ausgangslage.**
- Die 3-Schnitt-Methode M3 endet genau bei `ρ_q → 1`, also `γ = 1/3` und Konstante 3. Der einzige bekannte Typ mit `ρ ≈ 1` ist `S_2`-artig: zwei fast volle partielle Permutationen, etwa `q` Zweierflächen, `k ≈ q`, `T = 0`. Dazu kommt `S_3(q)` mit `ρ = 1 + O(1/q)` und `T = q − 1`.
- B2 zeigt: In M3+ zwingt eine feste Rolle mit Mehrfachflächen fester Größe zur Fortpflanzung auf mindestens `r^{q−1}` Schnitte. Konten aus reinen `S_2`-Schnitten sind damit ausgeschlossen. Gemischte Konten sind offen.
- **Zählhinweis (Claude):** In echten Arrays mit `d = O(q^{q−2})` ist `Σ_S k = d` je Dreierorientierung bei `M = q^{q−1}` Schnitten. Schnitte mit `k ≈ q` haben dann höchstens Dichte `O(1/q²)`, während die Fortpflanzung eine Dichte der Größenordnung `e^{−2}` verlangt.

**Teilfragen (zwei):**
1. **Stabilitätslemma.** Zeige quantitativ: Ist `S` lochfrei mit `ρ(S) ≤ 1 + ε`, dann gelten für großes `q`
   - `k ∈ [(1 − δ)q, (1 + δ)q]`,
   - mindestens zwei Ebenen mit `m_F ≥ (1 − δ)q`, in zwei verschiedenen Klassen,
   - und weitere Struktur, soweit sie für Teilfrage 2 nötig ist,

   mit `δ = δ(ε) → 0` für `ε → 0` und explizitem Zusammenhang. Prüfe, ob `T > 0` (wie bei `S_3(q)`) einen zweiten Stabilitätstyp ergibt, und behandle ihn mit.
2. **Fortpflanzung mit Stabilität (nur wenn 1 steht).** Zeige in M3+:
   - Schnitte mit `ρ ≤ 1 + ε` tragen höchstens einen Anteil `1 − κ` des Überschusses `d`, mit `κ > 0` explizit.
   - Daraus folgen `γ ≥ 1/3 + κε/3 − o(1)` und die Konstante `3 + η` für `Δ`.

   Ansatz: Die schwere Fläche eines fast-minimalen Schnitts liegt in `q` Schnitten. Jeder davon ist aktiv, aber nicht notwendig fast-minimal. Mache aus dem Produktlemma eine gewichtete Bilanz: Entweder pflanzt sich die Rolle fort (Dichte `e^{−O(1)}`, zu viel Überschuss), oder Nachbarschnitte mit `ρ > 1 + ε` tragen einen festen Anteil.

**Prüfpflicht.**
- Das Lemma aus Teilfrage 1 darf `S_2` und `S_3(q)` nicht verbieten. Prüfe es zusätzlich an `S_1`, Muster (6), K2 und `C_lin`.
- Jede M3+-Aussage muss für echte Mengen gelten: Prüfe F1/F2-artige Folgerungen an K2.
- Eine behauptete Konstante darf die Messwerte nicht übersteigen. Echte Arrays haben `d = 84` bei `q = 4` und `d = 1125` bei `q = 5`. Gib dazu an, ab welchem `q` die Schranke greift.

**Abbruchregel.** Ein Durchgang.
- Steht Teilfrage 1 und Teilfrage 2 nicht: Liefere das Stabilitätslemma und den fehlenden Schritt in einem Satz.
- Steht Teilfrage 1 nicht: Liefere den Grund, etwa einen Zeugen mit `ρ ≤ 1 + ε`, der nicht `S_2`-artig ist, und brich ab.

**Lieferung.** Eine Markdown-Datei `R3_TQ_STABILITAET_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: Ist das Stabilitätslemma bewiesen? Ist `η > 0` bewiesen, und mit welchem Wert und welcher Schwelle?
