# Auftrag (ChatGPT): Konstante über 2 auf der Diagonale `t = q`

**Ziel (eines):** Für alle Arrays gilt `Δ(q, q+2, q) = CAN(q, q+2, q) − q^q ≥ (2 + c − o(1)) q^{q−2}` mit einer festen Konstante `c > 0`. Das wäre die erste Verbesserung von B2 (Lean, `(2 − o(1)) q^{q−2}`) auf der Diagonale.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in `docs/fernziel/R3_TQ_KOPPLUNG_CHATGPT.md`.

Lesebasis:
- `R3_TQ_UNTEN_CHATGPT.md`, vollständig: Schwanzungleichung (S), Lemma 1 und 2, Gleichheitsfälle
- `R3_TQ_KOPPLUNG_CHATGPT.md`, vollständig: K1, K2, K3, (5), (6)
- `R3_TQ_KOPPLUNG_ABNAHME_CLAUDE.md`

Keine Literaturrecherche, keine Repo-Änderung. Ein paralleler Auftrag behandelt das Ordnungsziel; nicht darauf warten, nicht darauf verweisen.

**Warum das greifbar ist.** Bei `d = (2 + o(1)) q^{q−2}` liegen fast alle Ungleichungen in (S), K1 und Lemma 2 an ihrer Gleichheitsgrenze:
- `s ≈ J`: schwere Flächen in fast allen Orientierungen
- `r_p ≈ d` je Orientierung: kaum leichte Mehrfachflächen
- schwere Flächen in Permutationslage mit `m_F ≈ q`
- `|π_i(A)| ≈ B` und `D(w) ≤ 2` fast überall, `H_0 ≈ 0`

Gesucht ist ein Stabilitätsargument: Diese Fast-Gleichheitsstruktur ist in einem echten Array (`E = 0`) mit kleinem `d` nicht realisierbar, oder sie kostet einen festen Anteil `c q^{q−2}` mehr. Der Paritätszeuge K2 erfüllt alle Gleichheitsbedingungen bis auf die Größe von `d`. Ein Beweis muss also die Kleinheit von `d` direkt verwenden, etwa so: Jede Orientierung hat nur `d ≈ 2q^{q−2}` Überschuss, also nur etwa `2q^{q−3}` volle Permutationsflächen.

**Teilfragen.**
1. **Hauptziel:** Beweise die Aussage für ein explizites `c > 0`.
2. **Falls 1 nicht gelingt:** Beweise sie unter genau einer Zusatzannahme deiner Wahl aus der Gleichheitsliste oben, etwa „alle Mehrfachflächen sind volle Permutationsmuster“. Benenne, welche Annahme im allgemeinen Fall fehlt.

**Lieferung.** Eine Markdown-Datei `R3_TQ_KONSTANTE_CHATGPT.md`. Jede Aussage bekommt einen Status: Beweis, Skizze oder Vermutung. Prüfe jede Ungleichung an `C_lin`, am Paritätszeugen und an den Messwerten aus der Abnahme. Am Ende ein Satz: Welcher Wert von `c` ist bewiesen, und unter welchen Annahmen?

**Abbruchregel.** Ein Durchgang. Steht nach Teilfrage 2 kein Beweis, nenne die Stelle, an der das Argument bricht, und höre auf.
