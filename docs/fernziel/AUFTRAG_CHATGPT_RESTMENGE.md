# Auftrag (ChatGPT): RESTMENGE — wie groß kann eine Menge sein, deren Differenzen alle Sekantenebenen meiden?

**Ziel (eines):** Für Spaltenlagen `Λ` (`q + 2` Spalten in `F_q^4`, keine drei kollinear, `L = J`) die größte Menge `R ⊆ F_q^4` mit `(R − R) ∩ K ⊆ {0}` bestimmen bzw. eingrenzen, `K = ∪_{i<j} U_{ij}`. Gleichwertig: `R` trifft jede Nebenklasse jeder Sekantenebene höchstens einmal. Das ist Lücke B aus der MU-OQ-Abnahme. Parallel arbeitet Fable an Lücke A; nicht darauf warten.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Repo-Änderung. Ein Durchgang. Code ausführen ist erwünscht (eigene Körperarithmetik wie bisher). Rechenzeit insgesamt höchstens etwa 2 Stunden.

**Lesebasis** (unter `docs/fernziel/`): `claude/R3_TQ_MU_OQ_FABLE.md` §2.3–2.5, deine `R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md` §2.3–2.4, `R3_TQ_MU_OQ_ABNAHME_CLAUDE.md`, deine `R3_TQ_STERN_BAU_CHATGPT.md` §1 und §3 (Sätze A, Q).

**Warum es zählt.** Ein Stern mit `t` Achsenpunkten je Achse braucht ein `R` mit genau `q² − 1 − qt` Punkten, das zusätzlich die verschobenen Kegel `aλ_i + K` (`a ∈ A_i`) meidet; die Bilanz verlangt `t ≳ √(2q)`, also `#R ≈ q² − √2·q^{3/2}`. Bekannt: `#R < q²` (sonst wäre `δ₄ = 0`), Hoffman-Skizze `#R ≲ q² − 2q`. Ist `max #R ≤ q² − c·q^{3/2+ε}`, ist der Stern asymptotisch tot; liegt `max #R` bei `q² − O(q)`, lebt er.

**Teilfragen (drei, in dieser Reihenfolge):**
1. **Exakte Werte.** `max #R` als Packungsproblem (ILP: maximiere `Σ x_v`, je Nebenklasse jeder Sekantenebene `≤ 1`) für `q = 5, 7` exakt, für `q = 8, 9, 11` so gut es geht (Schranke und bester Wert), je für zwei bis drei Lagen mit `L = J` (z. B. aus `scripts/fernziel/messung/out/korang4/korang4_kandidaten.json` die FD-Lagen mit `L = J`, sowie eine zufällige Kappe). Tabelle: `q`, Lage, `max #R` (bzw. Intervall), `q² − max #R`, Löserstatus.
2. **Obere Schranke.** Eine bewiesene obere Schranke für `#R` jenseits der Hoffman-Skizze (z. B. Delsarte-LP für den Cayley-Graphen mit Verbindungsmenge `K ∖ {0}`, mit korrekter Behandlung der Diagonalpunkte, oder eine Zählung über Hyperebenen mit `r ≥ 4` Spalten). Prüfe sie gegen die exakten Werte aus 1.
3. **Stern-Test.** Für das größte gefundene `R` bei `q = 11` (erster Wert, bei dem der reine Stern nicht ausgeschlossen ist): Lässt es sich zu einem reinen Achsenstern ergänzen (Achsen `A_i` mit `#A_i = t`, Diagonalbedingung `A_l ∩ ρA_k = ∅`, `R` meidet `aλ_i + K`)? Wenn nicht: welche Bedingung scheitert.

**Abbruchregel.** Gelingt in Teilfrage 1 kein exakter Wert für `q = 7`, gib Schranke und Bestwert an und gehe zu Teilfrage 2; Teilfrage 3 dann kurz. Kein Zeitlimit-Ergebnis als Optimum ausgeben.

**Form.** Jede Aussage mit Status: Beweis, Skizze, Vermutung, widerlegt. Code vollständig und ausführbar, Rohausgabe unverändert, alle `R` mit Bestwert vollständig. Am Ende eine Tabelle: Teilfrage | Ergebnis | Status.
