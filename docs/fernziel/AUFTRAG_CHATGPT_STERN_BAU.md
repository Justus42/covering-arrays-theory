# Auftrag (ChatGPT): STERN-BAU — periodische Mengen vom Korang 4 mit `δ₄` unter `3q`

**Ziel (eines):** Eine Spaltenlage `Λ` (ohne drei kollineare Punkte, `L = J`) und ein zulässiges `W ⊆ F_q^4` finden, deren `δ₄` deutlich unter den bisherigen Werten liegt, **mit Blick auf `δ₄ < 3q` bei `q ≥ 7` und für unendliche Familien** (bei `q = 5` gilt das mit 9 schon; dort schlüge Korang 4 die Konstante 3 des Rang-Baus `d ≤ (3 + o(1))q^{q−1}` für `q = s + 1`) und auf `δ₄ = o(q)`. Leitidee ist der „Stern“ aus Fables Lieferung. Parallel sucht Fable eine untere Schranke; nicht darauf warten.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Repo-Änderung. Ein Durchgang. Code ausführen ist erwünscht (eigene Körperarithmetik wie in deinem KORANG4-BAU, gleiche Kodierung).

**Lesebasis** (unter `docs/fernziel/`):
- `claude/R3_TQ_K4L_FABLE.md` §2: Haufen, Stern, Restmenge `R`.
- `R3_TQ_GEGENLESE_K4L_CHATGPT.md` §4: deine Korrekturen dazu.
- `R3_TQ_K4L_BAU_ABNAHME_CLAUDE.md`: Stand (alles B).
- `R3_TQ_KORANG4_BAU_CHATGPT.md`: dein Bau und die Hindernisse (6), (7).
- `messung/korang4_ilp_2.csv`: bisher beste `W` je Lage (Spalten `lambdas`, `W_koord`).

**Stand.** `√(2q) ≲ μ(q) ≤ (q−1)√q` (`q = r²`). Bestwerte `δ₄`: 2 (`q = 3`, exakt), 6 (`q = 4`), 9 (`q = 5`), 24 (`q = 7`, dein Bau), 30 (`q = 8`, ILP), 24 (`q = 9`, dein Bau). Für `δ₄ = o(q)` braucht `W` Haufen (Nebenklassen mit `≫ 1` Punkten) in `Ω(q²)` Orientierungen. Achtung: `q + 2` Punkte mit je vier unabhängigen gibt es für `q ≥ 4` nicht; „allgemeine Lage“ heißt hier nur `L = J`.

**Teilfragen (drei, in dieser Reihenfolge):**
1. **Stern als exaktes Teilproblem.** Zentrum `0`, Achsen `A_i = {c·λ_i : c ∈ C_i}` mit `|C_i| = m`, Rest `R`. Leite die genauen Bedingungen an `R` her (welche Nebenklassen die Achsen schon treffen, welche `R` treffen muss, wo `R` mehrfach treffen darf). Gib `δ₄` als Funktion von `m` und `|R|` an.
2. **Rechnung.** Für `q = 5, 7` (und `8, 9`, falls es in vertretbarer Zeit geht) und zwei bis drei Lagen mit `L = J` (z. B. `q + 1` Punkte einer verdrehten Kubik plus ein Punkt auf keiner ihrer Sekanten, falls es einen gibt, sonst mit kleinstem `J − L`; eine Lage aus `korang4_kandidaten.json` mit `L = J`): das kleinste `δ₄` **in der Stern-Klasse** suchen (ILP oder SAT mit festen Achsen, `R` frei), dazu zum Vergleich ohne Stern-Vorgabe mit Warmstart aus der CSV. Jede Lösung mit eigenem Nebenklassen-Test prüfen. Je Fall eine Zeile: Lage, `L`, `m`, `#W`, `δ₄`, Löserstatus, Laufzeit.
3. **Algebraischer Bau oder Hindernis.** Lässt sich `R` algebraisch angeben (Kurve, Quadrik, Unterkörper, Spur- oder Normabbildung), sodass eine unendliche Familie mit `δ₄ < 3q` oder `δ₄ = o(q)` entsteht? Wenn nicht: welche Bedingung aus Teilfrage 1 scheitert, und woran?

**Abbruchregel.** Erreicht in Teilfrage 2 keine Stern-Lösung `δ₄ < 3q` bei `q = 7`, liefere die besten Werte und das genaue Hindernis, und beende Teilfrage 3 nach einem ernsthaften Versuch. Rechenzeit insgesamt höchstens etwa 2 Stunden.

**Form.** Jede Aussage mit Status: Beweis, Skizze, Vermutung, widerlegt. Code vollständig und ausführbar beilegen, Rohausgabe unverändert, alle `Λ` und `W` mit `δ₄ < 3q` vollständig angeben. Am Ende eine Tabelle: Teilfrage | Ergebnis | Status.
