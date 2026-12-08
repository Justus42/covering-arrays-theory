# Auftrag A (ChatGPT): Konstante der 3-Schnitt-Methode auf der Diagonale `t = q`

**Ziel (eines):** Das Intervall `γ_∞ = (4 − √10)/6 ≈ 0,1396 ≤ γ*_M3 ≤ 2/3` verengen, vorrangig **von unten**. Jede Verbesserung von unten ist eine neue Untergrenze für `Δ(q, q+2, q)`. Mit `c = 2/(1 − γ) − 2` entspricht das Intervall `0,32 ≤ c ≤ 4`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_3D_REICHWEITE_CHATGPT.md`, vollständig: R1–R9, M3 in §4.1
- `R3_TQ_3D_REICHWEITE_ABNAHME_CLAUDE.md`
- `R3_TQ_SCHEINKONTO_PRUEFUNG_CLAUDE.md`: R9 ist seit heute B, also gilt `γ*_M3 ≤ 2/3`

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft ein unabhängiger Auftrag B (Geradenwiederholung); nicht darauf eingehen.

**Ausgangslage.**
- Für echte Arrays ist `E = 0`, also `e = 0` in **jedem** 3-Schnitt. Du darfst `e = 0` durchgehend annehmen. Der Lochterm `Qe` in (9) und das Lipschitz-Argument hinter (10) entfallen dann.
- Mit `e = 0` gilt `Z_S = 3qk − X_S`. Gesucht ist also eine Schranke `X_S − T̃_S ≤ (3 − β) qk`, mit `T̃_S ≥ (3q/n) T_S` intrinsisch.
- R3 nimmt das Maximum zweier normierter Schranken (12) und erhält `β_q = 3(s − r_q) → 0,419`. Das Muster `S_1` hat den lokalen Quotienten `(Z_S + T̃_S)/(qk) = 2` bei `r = k/q = s`. Wahrscheinliche Verluste: die grobe Schranke `m_F ≤ k + 1` in (10), die Konstante `C_q` aus der binären Markierung in R2, die Ersetzung von `T̃_S` durch `(3q/n) T_S`, und die Rechnung über reelles statt ganzzahliges `k`.

**Teilfragen (höchstens drei):**
1. **Lokales Minimum.** Definiere `ρ_q := min (Z_S + (3q/n) T_S)/(qk)` über alle `S ⊆ [q]^3` mit allen `3q` Ebenen nichtleer und `k ≥ 1`. Beweise eine bessere Untergrenze als `β_q` für `ρ_q`, mindestens asymptotisch. Gib lokale Zeugen an, die `ρ_q` nach oben begrenzen, mit ihrem Quotienten. Liegt ein Zeuge unter 2, ist das ein wichtiger Befund für sich.
2. **Folgerung.** Gib das neue `γ_∞` und `c` an, und eine endliche Formel analog zu R7 (20), mit (18) für `P_1`. Werte für `q = 4…7`, mit `H_0 = 0`.
3. **Nur falls ein Zeuge unter 2 mit `T_S = 0` und `D_S ≤ 2` gefunden wird:** Lässt sich das Scheinkonto aus §4.3 damit statt mit `S_1` bauen? Dann sinkt die Obergrenze unter `c = 4`. Wenn ja, rechne (25)–(28) für ihn durch.

**Prüfpflicht.** Prüfe jede neue lokale Ungleichung an `S_0`, an `S_1` (Quotient 2: kein lokales `β > 2` ist möglich), an Muster (6) aus `R3_TQ_ORDNUNG_CHATGPT.md`, an `C_lin` und am Paritätszeugen K2.

**Abbruchregel.** Ein Durchgang. Bringt der Kernschritt (Teilfrage 1) asymptotisch weniger als 10 % über `β_∞ = 3γ_∞`, dann brich ab. Liefere in diesem Fall die beste Zeugentabelle und benenne den Verlust, der nicht zu schließen war.

**Lieferung.** Eine Markdown-Datei `R3_TQ_M3_KONSTANTE_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: neues `γ_∞`, neues `c`, Schwelle in `q`, und ob die Obergrenze 4 steht.
