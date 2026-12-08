# Auftrag H-Nein (ChatGPT): G3 zu einem allgemeinen M3P-Hindernis ausbauen (`t = q`)

**Ziel (eines):** Ein Lemma beweisen, das ohne das konkrete C-Konto auskommt. Es soll aus M3P und einer schwachen Strukturannahme an billige Konten eine Untergrenze `Δ ≥ c·q^{q−2}` mit `c > 4` gewinnen, oder sogar die Ordnung `ω(q^{q−2})`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in der Lesebasis. Keine Literaturrecherche, keine Repo-Änderung. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_PROJEKTION_CHATGPT.md` (G): §1 Vorlemma, §3 G3 mit den Schritten I–III
- `R3_TQ_PROJEKTION_ABNAHME_CLAUDE.md`: Urteil
- `R3_TQ_STABILITAET_CHATGPT.md` (B3): Stabilitätslemma, Struktur billiger Konten bei `ρ ≤ 1+ε`
- `claude/R3_TQ_ITERATION_FABLE.md`: N5

**Definition M3P** wie in Auftrag G: M3+ und zusätzlich für jede 2-Fläche feste Projektionsmengen in allen `q` Schnitten.

**Lage.** G3 benutzt nur dies: Eine aktive Fläche hat `m = 2`. Ihre Nachbarflächen bei anderem Sonderwert sind Singletons. Ein Singleton ist unter M3P global ein fester Punkt (Vorlemma). Daraus pflanzt sich „Punkt am Anker“ entlang einer Geraden fort, bis eine vorgeschriebene Projektionsgröße 2 verletzt ist.

**Teilfragen (zwei):**
1. **Lemma.** Formuliere und beweise eine allgemeine Fortpflanzung: Fläche mit `m = 2` neben Singletons ⇒ Lage erzwungen ⇒ Widerspruch zu Projektionsgröße 2. Die Annahmen sollen nur Flächengrößen und Projektionsgrößen betreffen, nicht ein bestimmtes Konto.
2. **Folgerung.** Zeige, dass jedes M3P-Konto mit `d ≤ λ q^{q−2}` für ein festes `λ` diese Annahmen auf einem positiven Anteil der Überschussstellen erfüllen muss, etwa mit B3. Leite daraus eine Konstante über 4 oder die Ordnung ab. Gelingt das nicht, liefere nur Teil 1 und benenne die Lücke.

**Prüfpflicht.** Das Lemma an K2 und einer zufälligen dichten echten Menge in `[q]^4` für `q = 9` prüfen. Echte Mengen erfüllen M3P, das Lemma darf sie also nicht ausschließen. Mit dem Dreibein (N5) und dem C-Konto (G3) muss es vereinbar sein. Eigener Code, Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Ist Teil 1 nicht bewiesen, nicht zu Teil 2 übergehen. Liefere dann die beste Teilaussage und die Lücke in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_M3P_NEIN_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: neue Konstante (Wert), Ordnung oder offen (Lücke).
