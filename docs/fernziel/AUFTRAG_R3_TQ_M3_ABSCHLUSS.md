# Auftrag A2 (ChatGPT): Die 3-Schnitt-Methode M3 auf der Diagonale `t = q` abschließen

**Ziel (eines):** Die Konstante der additiven 3-Schnitt-Methode exakt bestimmen. Bekannt ist `2/5 ≤ c*_M3 ≤ 1`, gleichwertig `1/6 ≤ γ*_M3 ≤ 1/3`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_3D_REICHWEITE_CHATGPT.md`: §4.1 (Definition M3) und §4.3 (Scheinkonto R9)
- `R3_TQ_M3_KONSTANTE_CHATGPT.md`, vollständig: M1, M2, `S_2`, M25–M29
- `R3_TQ_GERADEN_CHATGPT.md`: §3, also Dreifachanschlüsse auf Außenpunkten mit `D = n`
- `R3_TQ_M3_GERADEN_ABNAHME_CLAUDE.md`, vollständig

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft ein unabhängiger Auftrag B2 (flächentreue Kopplung); nicht darauf eingehen.

**Ausgangslage.**
- Lokaler Quotient: `ρ(S) = (Z_S + (3q/n) T_S)/(qk)` für `S ⊆ [q]^3` mit allen `3q` Ebenen getroffen (`e = 0`) und `k ≥ 1`. Dazu `ρ_q = min_S ρ(S)`.
- Bewiesen ist `ρ_q ≥ (1 − q^{−2})/2` (M2). Der Zeuge `S_2` hat `ρ = 1`.
- Rechnung Claude:
  - `q = 3`, vollständig für `k ≤ 4`: Minimum **14/15** bei `k = 2`, Zeuge `{(0,0,0),(0,1,1),(0,2,2),(1,0,1),(2,0,2)}` mit `T = 2`, `Z = 2`.
  - `q = 4`, Zufallsabstieg: Minimum 1.
- **Skizze Claude (C):** `γ*_M3 = ρ_∞/3` asymptotisch.
  - Die untere Seite folgt aus der Definition, weil `Σ_S k` linear ist.
  - Die obere Seite verlangt, dass **jeder** lokale Zeuge ein Scheinkonto trägt. Bewiesen ist das nur für `S_1`, `S_2` und Muster (6).

**Teilfragen (zwei):**
1. **Allgemeines Scheinkonto-Lemma.** Beweise: Zu jedem `S` mit `e = 0` und `k ≥ 1` gibt es ein ganzzahliges M3-Konto mit Quote `(Z + G + qP_1)/(qJd) = ρ(S)/3 + O(1/q)`. Zu behandeln sind:
   - unsymmetrische `S`: Symmetrisierung über alle sechs Achsenvertauschungen, also `a_*` durch 6 teilbar;
   - `T_S > 0`: Dreifachanschlüsse auf Außenpunkte mit `D = n` legen, wie in B;
   - wiederholte Geraden `r_S > 0`: dann ist `P_1 = nd − R`;
   - die gerichtete Konsistenz aller acht lokalen Achsmengen;
   - `a_* ≤ M` und `V_j ≥ 0`.

   Schreibe die Folgerung `γ*_M3 = liminf ρ_q / 3` mit den Fehlertermen genau auf. Gibt es Zeugen, für die das Lemma scheitert, dann nenne die Zusatzbedingung.
2. **Wert von `ρ_∞`.** Genau eine der beiden Antworten ist zu liefern:
   - **(a)** ein Beweis von `ρ_q ≥ 1 − o(1)`. Dann folgen `c*_M3 = 1` und `Δ(q, q+2, q) ≥ (3 − o(1)) q^{q−2}` für echte Arrays. Gib dazu eine endliche Formel analog zu M6 mit Werten für `q = 4…7`.
   - **(b)** eine Familie mit `limsup ρ_q < 1`, mit ihrem Grenzwert. Prüfe, ob sich der `q = 3`-Zeuge mit `T > 0` verallgemeinert.

   Ansatzpunkte für (a) sind die Verluste in M1: Graphkanten werden über die Zeilen mehrfach gezählt, und die Konstante `C_q` stammt aus (7).

**Prüfpflicht.** Prüfe jede neue lokale Ungleichung an `S_0`, `S_1`, `S_2`, Muster (6), am `q = 3`-Zeugen (eine Ungleichung, die ihn verbietet, ist falsch) und an K2.

**Abbruchregel.** Ein Durchgang. Ist Teilfrage 2 dann weder mit (a) noch mit (b) entschieden, liefere:
- die besten bewiesenen Schranken für `ρ_∞`;
- eine Zeugentabelle für `q = 3…6`;
- das zentrale Hindernis, in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_M3_ABSCHLUSS_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: Ist das Lemma aus Teilfrage 1 bewiesen, und welcher Wert oder welches Intervall gilt für `ρ_∞` und `c*_M3`?
