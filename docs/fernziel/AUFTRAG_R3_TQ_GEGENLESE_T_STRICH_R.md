# Auftrag (ChatGPT): Gegenlese Satz T′ und Lemma R (Fable, Zielsatz E)

**Ziel (eines):** Unabhängig prüfen, ob die bewiesenen Teile von Fables Antwort `claude/R3_TQ_SATZ_E_FABLE.md` korrekt sind. Fehler finden, nicht verbessern. Bisher hat nur ein Claude-Modell geprüft, also dieselbe Modellfamilie wie der Autor.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Literaturrecherche, keine Repo-Änderung. Ein Durchgang.

**Lesebasis** (vollständig, alles unter `docs/fernziel/`):
- `claude/R3_TQ_SATZ_E_FABLE.md`: der zu prüfende Text, §1–§5 und §7.
- `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`: Satz T, den T′ verallgemeinert.
- `R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md`: K3, K4.
- `claude/R3_TQ_DICHOTOMIE_FABLE.md`: Q4, Größen `t(x)`, `G`, `P₁`, `n₀`.
- `R3_TQ_SATZ_E_ABNAHME_CLAUDE.md`: meine Prüfung, als Vergleich. Erst lesen, wenn die eigene Prüfung fertig ist.

**Prüfpunkte (sechs, in dieser Reihenfolge):**
1. **(I) und K3′:** `Σ_{x∉S}(t−1)_+ = (q−1)B − (q+1)d + n₀ + qP₁` aus `Σ_{x∉S} t = qL − n|S|`. Daraus die exakte Form `d = ((q−1)B + n₀ + qP₁)/(q+1+Jv̄)` und `v̄ ≤ ē`.
2. **Wert `v(F)`:** `v(F) = Σ_{x∈G_F∖S} 2/t(x)` und `Σ_F v(F) = Σ_{x∉S}(t−1)_+`. Liegt jeder Punkt mit `t ≥ 2` in genau `C(t,2)` Gittern?
3. **Satz T′:** die drei Beweisschritte, insbesondere Schritt 2 (`W∖U` nur in Gittern aus `𝒩∖𝒟`) und Schritt 3 (Cauchy-Schwarz mit `(t−1)² ≤ 2C(t,2)`).
4. **Korollar E′:** `√(θc) + εc/2 ≥ 1 − O((1+c)/q)` bei `d = cq^{q−2}`, `|U∖S| = θqB`, mit `X_l ≤ εqJd` (K4) und `X ≤ qJd`. Daraus `c ≥ (1−o(1))·min{1/ε, 1/(4θ)}`. Stimmen die Konstanten?
5. **Lemma R:** Schritte 1–4 und die Folgerung „`ω` genau dann, wenn Lemma Z“. Ist die Äquivalenz logisch sauber, oder nur eine Richtung?
6. **§5 Naben und §7 Handwerte:** die Alternative (W)/(N) und die K2-Werte (`v̄ = 2q/(q+2)`, harmonischer Gittertyp `q+2`, T′ fast scharf).

**Prüfpflicht.** Eigener Code, nicht der Code im Repo:
- (I), K3′ und T′ an K2 (`Σ x_i ≡ 0` in `[q]^n`, `q = 3, 4`) und an mindestens drei zufälligen echten Mengen (K2 plus Zufallspunkte, `q = 3, 4`).
- Für Lemma R einmal die Werte `v(F)/(m_F−1)` an einer dieser Mengen.

Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Findet sich ein Fehler: genau benennen, ob er T′, Korollar E′ oder Lemma R betrifft und ob er die Aussage zerstört oder nur eine Konstante ändert. Dann aufhören. Keine Arbeit an Lemma Z.

**Lieferung.** Eine Markdown-Datei `R3_TQ_GEGENLESE_T_STRICH_R_CHATGPT.md`. Je Prüfpunkt: korrekt, korrigierbar (mit Korrektur) oder falsch. Am Ende ein Satz: T′ und Lemma R bestätigt, korrigiert oder widerlegt.
