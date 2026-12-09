# Auftrag (ChatGPT): Restgegenlese Lemma R und Naben-Alternative (Fable, Zielsatz E §4–§5)

**Ziel (eines):** Unabhängig prüfen, ob Lemma R (Rückführung der Ordnungsfrage auf Lemma Z) und die Naben-Alternative in `claude/R3_TQ_SATZ_E_FABLE.md` korrekt sind. Fehler finden, nicht verbessern. Die erste Gegenlese hat diese Teile wegen einer zu strengen Abbruchregel nicht mehr geprüft.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Literaturrecherche, keine Repo-Änderung. Ein Durchgang. **Jeder Prüfpunkt wird einzeln beurteilt, auch nach einem Fund.**

**Lesebasis** (vollständig, alles unter `docs/fernziel/`):
- `claude/R3_TQ_SATZ_E_FABLE.md`: §1–§2 als Grundlage, §4 und §5 als Prüfgegenstand.
- `R3_TQ_GEGENLESE_T_STRICH_R_CHATGPT.md`: die erste Gegenlese. (I), K3′, `v(F)` und Satz T′ sind dort bestätigt und dürfen benutzt werden.
- `R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md`: K4 (`ab − m ≤ min(a,b)·(m−1)`).
- `R3_TQ_SATZ_E_ABNAHME_CLAUDE.md`: meine Prüfung, als Vergleich. Erst lesen, wenn die eigene Prüfung fertig ist.

**Prüfpunkte (fünf, jeder einzeln):**
1. **Lemma R, Schritt 1:** `ε`-wertvoll (`v(F) ≥ εq(m_F−1)`) ⇒ `min(a_F, b_F) ≥ εq` und harmonischer Gittertyp `≤ 2/ε`. Gilt `v(F) ≥ ε·|G_F∖S|` wirklich?
2. **Lemma R, Schritte 2–4:** `v̄ ≤ q(η_ε + ε)`; daraus `d/q^{q−2} ≥ q²(q−1)/(q+1+Jq(η_ε+ε)) = (2−o(1))/(η_ε+ε)`; und umgekehrt erzwingt `d ≤ Cq^{q−2}`, dass `η_ε ≥ 2/C − ε − o(1)`. Konstanten und `o(1)`-Terme prüfen.
3. **Äquivalenz „`ω` genau dann, wenn Lemma Z“:** Trägt sie logisch in beide Richtungen? Ist sie nur deshalb wahr, weil Lemma Z bei Gültigkeit von `ω` leer wird? Klar sagen, was die Äquivalenz inhaltlich leistet und was nicht.
4. **§5 Naben:** `Σ_p j(p) = Σ_𝒩 m_F ≤ 2Jd`; die Zahl der W-Achsen ist `≥ q + 2 − deg(i) − deg(j)`; Markov für `N_σ`; Aussage 4 (`> (1−2σ)q` Tripel vom Typ W); die Alternative (W)/(N) mit den Konstanten `1/2` und `ησq/4`.
5. **Abgrenzung:** Ist die behauptete Verschärfung von „Lemma L der Ideenrunde“ (Maximumform → Ausnahmemenge) richtig eingeordnet? Nur ein Absatz.

**Prüfpflicht.** Eigener Code:
- Prüfpunkte 1, 2 und 4 an K2 (`Σ x_i ≡ 0` in `[q]^n`, `q = 3, 4`) und an mindestens drei zufälligen echten Mengen (K2 plus Zufallspunkte, `q = 3, 4`).
- Dazu ein konstruiertes Beispiel mit mindestens einer `ε`-wertvollen Fläche, falls K2 keine hat (Hinweis: K2 hat `v/(m−1) = 2q/(q+2)`).

Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang, keine weitere Forschung, keine Arbeit an Lemma Z. Funde werden je Punkt festgehalten, die übrigen Punkte trotzdem geprüft.

**Lieferung.** Eine Markdown-Datei `R3_TQ_GEGENLESE_LEMMA_R_CHATGPT.md`. Je Prüfpunkt: korrekt, korrigierbar (mit Korrektur) oder falsch. Am Ende ein Satz: Lemma R und die Naben-Alternative bestätigt, korrigiert oder widerlegt.
