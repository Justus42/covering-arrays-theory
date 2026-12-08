# Auftrag B (ChatGPT): Geradenwiederholung als Hebel auf der Diagonale `t = q`

**Ziel (eines):** Entscheiden, ob seltene wiederholte Koordinatengeraden die 3-Schnitt-Methode bis zur Ordnung `Δ(q, q+2, q) = ω(q^{q−2})` tragen. Gemeint ist: `Z + G + qP_1 ≥ (1 − o(1)) qJd` für echte Arrays.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_3D_REICHWEITE_CHATGPT.md`, vollständig: M3 in §4.1, `S_1` in R8, Scheinkonto in R9
- `R3_TQ_SCHEINKONTO_PRUEFUNG_CLAUDE.md`, vollständig: R9 ist B; Notiz zu `R`; Zwang bei flächentreuer Kopplung

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft ein unabhängiger Auftrag A (Konstante innerhalb M3); nicht darauf eingehen.

**Ausgangslage.**
- **Wiederholungsmaß:** `R = nd − P_1 = Σ_i (N − |π_i(A)|) ≥ 0`. Es ist additiv über 3-Schnitte: `Σ_S (|S| − |π_i(S)|) = N − |π_i(A)|` je Dreierorientierung, die `i` enthält.
- Das Scheinkonto hat `R = nd/3`: Zweierflächen in Geradenlage, `T = 0`. Die echten Arrays `(4,6,4)` und `(5,7,5)` haben `R/(nd) ≈ 0,03` bzw. `≈ 0`.
- K4a und (18) allein geben nur `R/(nd) ≤ (c − 2)/c` (Notiz Claude, nicht gegengelesen; prüfe sie).
- Bei `e = 0` ist `Z_S = 3qk − X_S`, und `X_S = W_S + 3T_S`. Das Ziel heißt lokal also ungefähr `W_S + 3T_S − T̃_S = o(qk)`.

**Teilfragen (zwei):**
1. **Bedingte Reichweite.** Sei M3(ε) die Methode M3 mit der Zusatzbedingung `R ≤ ε nd`, lokal als additive Bedingung auf die Doppelgeraden der Schnitte. Strebt `γ*_{M3(ε)}` für `ε → 0` gegen 1? Genau eine der beiden Antworten ist zu liefern:
   - **(Ja)** Gib ein lokales Lemma für Schnitte ohne wiederholte Geraden an (`|π_i(S)| = |S|` für alle drei `i`), das zusammen mit dem Anteil wiederholter Geraden `Z + G + qP_1 ≥ (1 − O(ε) − o(1)) qJd` gibt.
   - **(Nein)** Gib ein Scheinkonto in M3(0) an, also ohne jede Geradenwiederholung, mit Quotient `(Z + G + qP_1)/(qJd) ≤ γ < 1`, und `γ` explizit. Dann reicht Seltenheit allein nicht. Prüfe dabei besonders Außenpunkte mit großem `D(w)` (vgl. Satz H): Dort ist `T̃_S ≈ 3T_S` billig.
2. **Nur bei (Ja): erste Kopplung.** Schließt flächentreue Kopplung (M3+: jede 2-Fläche hat in allen `q` Schnitten durch sie dasselbe Profil) das Scheinkonto aus R9 aus? Ansatz aus der Prüfung: Jede Zweierfläche in Geradenlage zwingt alle `q` Schnitte durch sie in aktive Profile mit Permutation auf der Geradenachse. Zeige, dass das bei `d = O(q^{q−2})` zu `R = o(nd)` führt, oder baue ein flächentreues Gegenkonto.

**Prüfpflicht.** Prüfe jede neue Ungleichung an `S_0`, `S_1`, Muster (6) aus `R3_TQ_ORDNUNG_CHATGPT.md`, `C_lin` und am Paritätszeugen K2. Ein lokales Lemma darf `S_1` nicht verbieten; es gilt nur für Schnitte ohne Wiederholung.

**Abbruchregel.** Ein Durchgang. Ist Teilfrage 1 nach diesem Durchgang weder mit Ja noch mit Nein beantwortet, dann brich ab und gehe nicht zu Teilfrage 2. Liefere stattdessen die besten Zeugen für Schnitte ohne Wiederholung (`q = 3, 4`, mit Quotient) und benenne das Hindernis.

**Lieferung.** Eine Markdown-Datei `R3_TQ_GERADEN_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: Ja, Nein oder offen zu Teilfrage 1, und gegebenenfalls zu Teilfrage 2.
