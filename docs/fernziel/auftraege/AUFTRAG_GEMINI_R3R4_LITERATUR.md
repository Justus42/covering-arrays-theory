# Auftrag GEMINI-R3R4-LITERATUR: Primzahlen in kurzen Intervallen, polychromatische Färbungen, Produktmengen in Gruppen (`docs/fernziel/AUFTRAG_GEMINI_R3R4_LITERATUR.md`)

Datum 08.12.2026. Auftraggeber Justus, Abnahme Claude (Orchestrator R3/R4). Ausführung: **Gemini Deep Research** (App), **ein** Prompt, in sich geschlossen (die App liest keine Repo-Links). Plan: [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](../IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §4, P4.

---

**Prompt (zum Kopieren):**

Du machst einen Literaturabgleich für ein Mathematikprojekt (extremale Kombinatorik, Covering Arrays). Vier getrennte Fragen. Erfinde keine Quelle, keine Satznummer und keinen Exponenten; gib zu jeder Quelle vollständige Angabe, Link und **Lesestand** (Volltext gelesen / nur Abstract / nicht erreichbar). Schreibe nie „neu“ oder „unbekannt“, sondern „nicht gefunden in …“.

**Hintergrund.** `[q]^n` ist der `q`-äre Würfel. Eine *Koordinaten-2-Fläche* entsteht, wenn man `n − 2` Koordinaten festlegt und zwei frei lässt (`q²` Punkte). `h(n, q)` ist die kleinste Dichte einer Menge, die jede solche Fläche trifft (gleichwertig: Covering Arrays der Stärke `t = n − 2` mit `t + 2` Spalten; Knoten-Turán-Dichte der vollen `q`-ären 2-Fläche). Mit `h = (1 + δ)/q²` und `γ(q) = lim_{n→∞} δ` wissen wir: `γ(q) ≥ (1 − o(1))/q` für alle `q`; `γ(q) ≤ (2g + 3 + o(1))/q`, wenn `s ≤ q − 1` die größte Primzahlpotenz und `g = q − 1 − s` ist (für `g = o(q)`).

**Frage 1 (Zahlentheorie).** Welche Sätze der Form „für fast alle `x` (Dichte 1) enthält das Intervall `[x − x^θ, x]` eine Primzahl“ sind bewiesen? Nenne den kleinsten unbedingt bewiesenen Exponenten `θ` mit Primärquelle (wir vermuten Jia 1996, `θ = 1/20 + ε`; bitte prüfen und neuere Ergebnisse nennen), die bedingten Ergebnisse unter der Riemannschen Vermutung (Selberg 1943: Intervalllänge `f(x) log² x`), und die genaue Formulierung (welche Ausnahmemenge, welche Intervallform). Zusätzlich: der beste unbedingte Exponent für **alle** `x` (Baker–Harman–Pintz, 0,525) zur Kontrolle.

**Frage 2 (Kombinatorik).** Polychromatische Färbungen: Färbungen der Ecken oder Kanten eines Würfels, bei denen jeder Unterwürfel einer festen Dimension alle Farben enthält. (a) Liste der Arbeiten für den binären Würfel (sicher: Alon–Krech–Szabó 2007, Offner; aus dem Gedächtnis und zu prüfen: Goldwasser–Lidický–Martin–Offner–Talbot–Young, Han–Kiselev, Chen; dazu weitere), mit den Hauptergebnissen zur größten Farbenzahl und dem Zusammenhang zur Turán-Dichte. (b) Gibt es Arbeiten für `q`-äre Würfel, Hamming-Graphen `K_q^n` oder Produkte vollständiger Graphen, insbesondere Eckenfärbungen, bei denen jede Koordinaten-2-Fläche (`K_q × K_q`) alle Farben trägt? (c) Wird irgendwo benutzt, dass sich das Problem für `n → ∞` per Ramsey auf Färbungen endlicher Wörter zurückführen lässt, bei denen jede Familie `{α x β y γ}` (zwei Einfügestellen, je ein Buchstabe oder leer) alle Farben trägt? (d) Sind Fälle bekannt, in denen die größte polychromatische Farbenzahl echt kleiner ist als der Kehrwert der kleinsten Trefferdichte?

**Frage 3 (Gruppentheorie).** Sei `G` eine endliche Gruppe und `S ⊆ G` mit `1 ∈ S`. Gesucht sind Mengen mit **`S·b·S = G` für jedes `b ∈ G`** und `|G|` möglichst groß bei gegebenem `|S| = q` (abelsch: additive Basen der Ordnung 2, `|G| ≤ q(q+1)/2`; nicht abelsch wäre bis `q² − q + 1` möglich). Unter welchen Namen läuft das (Basen der Ordnung 2 in nichtabelschen Gruppen, Faktorisierungen, „product-free“-Gegenstücke, universelle Produktmengen, Sequenzierbarkeit)? Gibt es Konstruktionen mit `|G| ≥ c·q²` für `c > 1/2`, oder obere Schranken?

**Frage 4 (Polynommethode).** Rédei-Polynome und ihre Erweiterungen (Rédei; Blokhuis–Ball–Brouwer–Storme–Szőnyi; Szőnyi mit Stepanov-artigen Hilfspolynomen; Szőnyi–Weiner, Resultantenmethode und Stabilität): (a) die Hauptarbeiten mit je einem Satz, was dort als Nullstellenvielfachheit gezählt wird; (b) gibt es Anwendungen auf orthogonale Arrays, MDS-Codes (auch nichtlineare), Covering Arrays oder allgemein auf Mengen in `F_q^n`, deren Projektionen **nicht** durch eine gemeinsame Geometrie verbunden sind? (c) Gibt es Arbeiten, die für nichtlineare MDS-Codes oder Arrays der Stärke `t` mit `t + 2` Spalten nahe `t = q` eine Polynommethode benutzen (Ball 2012 für lineare Codes zur Abgrenzung)?

**Ausgabe.** Je Frage: (i) Quellenliste mit Lesestand; (ii) die relevanten Sätze wörtlich oder genau paraphrasiert mit Fundstelle (Satznummer, Seite); (iii) Fazit in höchstens sechs Sätzen: was ist bekannt, was nicht gefunden, was sollten wir im Volltext lesen.

---

Abnahme: Ergebnis (PDF oder Text) an Claude; Ablage `docs/fernziel/GEMINI_R3R4_LITERATUR_<Datum>.pdf`; Abgleich in einer Abnahmenotiz. K2 (fast alle `q`) wird erst nach Primärprüfung von Frage 1 zur Aussage.
