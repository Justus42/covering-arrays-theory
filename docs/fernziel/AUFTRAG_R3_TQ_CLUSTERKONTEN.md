# Auftrag I (ChatGPT): Fallen alle Cluster-Konten unter M3P? (`t = q`)

**Ziel (eines):** Ein Klassenausschluss: Jedes M3+-Konto aus Anker-Clustern hat unter M3P kein Gegenkonto. Dazu zählen C, F und jede Variante mit Clustern anderer Kodimension. Wird das Lemma nicht allgemein, soll wenigstens das F-Konto entschieden werden.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in der Lesebasis. Keine Literaturrecherche, keine Repo-Änderung. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_M3PLUS_KONSTANTE_CHATGPT.md` (F), §2: volle und kleine Cluster, Flächentabelle
- `R3_TQ_ITERATION_CHATGPT.md` (C), §3: Flächentabelle
- `R3_TQ_PROJEKTION_CHATGPT.md` (G), §1 und §3: Vorlemma, G3
- `R3_TQ_M3P_NEIN_CHATGPT.md` (H-Nein), §1: Lemma H2, rein über Größen formuliert

**Definition M3P** wie in Auftrag G: M3+ und zusätzlich für jede 2-Fläche feste Projektionsmengen in allen `q` Schnitten.

**Lage.** G §3.3 lässt F ausdrücklich offen. F besteht aus 9 vollen C-Clustern und 60 kleinen Clustern, bei denen zusätzlich `x_e = 0` gilt; `e` wirkt dort wie eine vierte Sonderachse. Die Flächentabelle relativ zum getroffenen Cluster hat dieselbe Form wie in C. Vermutung des Prüfers: G3 bzw. H2 greift unverändert, an jedem vollen Anker und, mit `h = q − 2` gewöhnlichen Achsen, auch an jedem kleinen. Das ist zu prüfen, nicht zu übernehmen.

**Teilfragen (zwei):**
1. **F.** Zeige an einem vollen und an einem kleinen Anker von F, dass die Voraussetzungen von H2 (oder G3) erfüllt sind, oder benenne die Stelle, an der sie scheitern. Besonders zu prüfen:
   - Gibt es den Zeugenpunkt `p` mit paarweise verschiedenen gewöhnlichen Werten und Summe `b`?
   - Reicht die Abdeckung durch `D₂` (`|D₂| = r+1`), wenn statt einem zwei bis drei Werte fehlen?
2. **Klasse.** Definiere „Cluster-Konto“ allgemein: Cluster mit fixierten Sonderwerten, einer Summengleichung, beliebiger Kodimension, Flächentabelle wie in C. Beweise H2 für die ganze Klasse, oder gib die kleinste Kodimension bzw. Clustergröße an, ab der das Argument versagt.

**Prüfpflicht.** Eigener Code für `q = 9` (und `q = 15`, falls schnell): Größen-Zertifikate wie in H-Nein §4 für volle und kleine Anker von F, alle Anker, alle `D₂` der richtigen Größe. Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Ist Teil 1 nicht entschieden, nicht zu Teil 2 übergehen.

**Lieferung.** Eine Markdown-Datei `R3_TQ_CLUSTERKONTEN_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: F fällt (ja/nein), Klasse fällt (ja/nein/bis wohin).
