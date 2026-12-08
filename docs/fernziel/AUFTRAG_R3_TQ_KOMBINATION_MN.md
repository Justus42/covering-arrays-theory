# Auftrag O (ChatGPT): Satz Q mit Fall b aus M und D3′/D4′ aus N — Konstante über 3,01

**Ziel (eines):** Die Restabsorption aus M (Fall b `nzh ≤ 4k + R_C`, Kopplung M4/M5) mit D3′/D4′ und dem Fall-a-Koeffizienten `θ_N` aus N zu einem vollständigen Beweis verbinden. Dann die Konstante zertifizieren. Ziel ist `Δ ≥ 3,01·q^{q−2}` für echte Arrays auf der Diagonale `t = q`, `k = q + 2`, bei einer Schwelle im Bereich `10⁴` bis `10⁶`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Literaturrecherche, keine Repo-Änderung. M und N sind abgenommen (B) und werden hier nicht neu bewiesen, nur zusammengesetzt. Ein paralleler Auftrag P (anderer Chat) liest N gegen; davon unabhängig arbeiten.

**Lesebasis** (vollständig, alles unter `docs/fernziel/`):
- `R3_TQ_FALL_B_CHATGPT.md` (M): M1–M6, insbesondere M4a, M4, M5.
- `R3_TQ_STABILITAET_D4_CHATGPT.md` (N): D3′ (N2), D4′ (N3, §2), N4c (`θ_N`), N5, N6.
- `claude/R3_TQ_DICHOTOMIE_FABLE.md`: Satz Q (Q1–Q4), Grundgerüst der Kette.
- `R3_TQ_STABILITAET_CHATGPT.md` (B3): Definition von `ρ_C`, `Z_C`, `T_C`.
- `R3_TQ_M_N_ABNAHME_CLAUDE.md`: Prüfstand von M und N, mit meiner Vorschau.
- `ideen/ABNAHME_M_N_AUSGABE.txt` (Skript `scripts/fernziel/ideen/abnahme_m_n_check.py`): Rechnung der Vorschau.

**Vorgerechnet (Claude, 09.12., nicht bewiesen).** Ich setze in M4/M5 ein:
- `θ_N(u) = 27/2 − 81u/2 − 23/(2(1−u))` als Koeffizient von `k` (gilt für gute Schnitte: `zh − nzh ≥ θ_N k − 2`),
- `δ = 16/q`, `e = 12/q`, `U = 1/27`, `α = Q/(Q−1)`, `H = 4/(Q−1) + (6 + 2/(1−U))/Q`,
- `I = ∫_δ^U θ_N/(4+θ_N)`, `A = ∫_δ^U 1/(4+θ_N)`, `a = (I − HA)/(1 + αA) − e`.

Mit dem exakten Q4-Nenner ergibt das `3,0069` ab `10⁴`, `3,0104` ab `10⁵`, `3,0107` ab `10⁶`, Grenze `3,0107` (abgerundet, Simpson, nicht zertifiziert).

**Teilfragen (drei, in dieser Reihenfolge):**
1. **Zusammensetzen.** Schreibe die Kette Q1 → M2 (Fall b mit Rest) → N4c (Fall a) → M4 → M5 → Q4 als einen Beweis mit den Parametern aus D3′/D4′. Prüfe dabei ausdrücklich:
   - ob die Restkontrolle M4a mit `e = 12/q` unverändert gilt (sie braucht `y_C ≥ 0` für jeden aktiven Schnitt, also D3′ ab `q ≥ 4592`);
   - ob jeder Term in `H` für `u` bis `1/27` richtig ist (M rechnete mit `U = 1/100` und mit `(2−84u)q` statt `θk`);
   - ob die Integrationsgrenzen zu `u = s + 16/q ≤ 1/27` passen;
   - dass `Z_C` nur einmal verbraucht wird.
2. **Zertifizieren.** `c` für `Q = 10⁴, 10⁵, 10⁶` und die Grenze `Q → ∞` exakt oder rational eingeschlossen, mit dem groben und dem exakten Q4-Nenner. Dazu die kleinste Schwelle mit `c > 3` und die kleinste mit `c ≥ 3,01`, falls es sie gibt. Untergrenzen nur abrunden.
3. **Nebenfrage, nur wenn billig.** Bringt `nzh ≤ min(6k, 4k + R_C)` statt `4k + R_C` allein messbar mehr (mindestens `10⁻⁴`)? Ja oder nein mit Zahl, keine neue Beweisarbeit.

**Prüfpflicht.** Eigener Code für Teilfrage 2, nicht mein Skript. Die zusammengesetzten Ungleichungen an `S₂`, `S₃(q)`, dem Zeugen `C_*` aus M und an zufälligen lochfreien Mengen prüfen, für `q ≥ 4592` mindestens an einigen guten Schnitten. Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Hält ein Schritt der Kombination nicht, den Engpass genau benennen, die beste bewiesene Konstante angeben und aufhören. Keine neue Arbeit an D4′ oder an Fall b.

**Lieferung.** Eine Markdown-Datei `R3_TQ_KOMBINATION_MN_CHATGPT.md`. Status je Aussage (Beweis, Skizze, Vermutung). Am Ende ein Satz: bewiesene Konstante und Schwelle, mit oder ohne 3,01.
