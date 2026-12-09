# Sichtung: Ideenrunde Korrelationen (Lemma Z, zweite Ordnung) — 09.12.2026

- **Lieferungen:**
  - Fable: [`claude/R3_TQ_IDEEN_KORRELATION_FABLE.md`](claude/R3_TQ_IDEEN_KORRELATION_FABLE.md). Zwei Batches: Der erste brach mit reinem Denken an der Tokengrenze ab, die Fortsetzung mit „Liefere die Antwort.“ lieferte; zusammen etwa 3,89 $.
  - ChatGPT: [`R3_TQ_IDEEN_KORRELATION_CHATGPT.md`](R3_TQ_IDEEN_KORRELATION_CHATGPT.md).
  - Gemini 4 Neon: App, zwei Schritte nach [`NEON_KORRELATION_PROMPT.md`](NEON_KORRELATION_PROMPT.md), unten zusammengefasst.
  - Prompt: [`claude/IDEEN_KORRELATION_PROMPT.md`](claude/IDEEN_KORRELATION_PROMPT.md).
- **Sichter:** Claude (Orchestrator). Das ist eine Sichtung, keine Abnahme. Einzelne Schritte habe ich von Hand nachgerechnet; nichts davon ist B.

## Ergebnis in drei Sätzen

Niemand hat einen Beweis von Lemma Z oder eine Bauweise. Zwei Modelle sind unabhängig voneinander beim **periodischen Quotientenmodell** gelandet (`S = Λ^{-1}(W)` mit `Λ: F_q^{q+2} → F_q^s`): Fable mit Ansatz 2, ChatGPT mit Ansatz 3. Dort gibt die Polynommethode auf der untersten Sprosse einen Faktor `q` gegenüber der Zählung. **Korrektur (Claude, nach Sichtung):** Auf der Sprosse `s = 3` reicht schon die Bush-Schranke, denn `d = q^{q−1}·δ₃` mit `δ₃ ≥ 1`. Die erste aussagekräftige Sprosse ist `s = 4` (`d = O(q^{q−2})` heißt `δ₄ = O(1)`; Fables Skizze B2), die erste offene `s = 5`. Die Paarebene (Delsarte-LP, Hoffman-Bilanz) ist dagegen laut Fable für `ω` geschlossen.

## Bausteine

| Baustein | Quelle | Prüfung | Stand |
|---|---|---|---|
| **Paaridentität (II):** `B(D₁+D₂) = N[(q−1)B + C(q+1,2)d] + Q̂`, `Q̂ = Σ_{u≠0} |f̂(u)|²·C(τ(u)−1, 2) ≥ 0`; mit (III) und Typform als Fourier-Gegenstück zu K3′ | Fable | nicht nachgerechnet; Fable hat sie an K2, am Würfel und am `q = 5`-Array geprüft | Skizze, erst prüfen |
| **Delsarte-LP entscheidet `ω` nicht:** `Q̂` hat die natürliche Größe `Θ(qB²)`, so groß wie die Schwelle | Fable | plausibel | Skizze |
| **Jamison-Sprosse:** Für `s = 3` und `Λ` als Bogen muss die Projektion von `W` längs `λ_i` alle Geraden von `AG(2,q)` treffen. Also ist `|W| ≥ 2q − 1`, `δ₃ ≥ q − 1` und `d ≥ (q−1)q^{q−1}` | Fable | von Hand: Projektion ist eine affine Blockiermenge, Jamison bzw. Brouwer–Schrijver gibt `2q − 1` | klassisch, korrekt |
| **Quadratische Graphen im Korang-5-Modell scheitern:** `h = Ω(q^{3/2})` statt `O(q)` | ChatGPT | Gradschranke für die Minore plausibel; nicht nachgerechnet | Skizze |
| **Zweiformen-Färbung auf dem Paritätsanker** braucht `d = Ω(B/q)` | ChatGPT | nicht nachgerechnet; starke Modellannahme | Modelllemma |
| **Achsen-Disjunktheit:** Typ-2-Flächen mit vollen Projektionen haben durch einen Punkt paarweise disjunkte Achsenpaare. Bei höchstens zwei Punkten je Gerade kippt die Wiederholungsbilanz um den Faktor `q` (`N ≲ c·q^{q−2}`) | Neon | von Hand: Eine gemeinsame Achse erzwingt eine leere Zelle vom Typ ≥ 3 | korrekt, aber nur für `ε > 2/3`, wo Lemma R höchstens die Konstante 3 gibt; Fluchtwege `r_L ≥ 3` und Typ 3 |
| Momenten-LP mit Flaggen (`q = 4`) | ChatGPT | spezifiziert, nicht gerechnet | Erfolgsaussicht laut ChatGPT gering |
| Robuster Bush (Stabilität im Eigenraum `V₁`), Parallelkorrelation in `r`-Schnitten | Fable | — | Erfolgsaussicht laut Fable gering |

## Einordnung

- **Die Korang-Leiter ist ein endlich gestelltes Modellproblem mit klarer Bedingung je Sprosse** (`δ_s = O(q^{s−4})` für `d = O(q^{q−2})`). Für `s ≤ 4` folgt `ω` mit Bush bzw. B2, für `s = 5` ist es offen. Er deckt nur periodische Mengen ab. Gelänge er für alle `s`, wäre bewiesen, dass **jede lineare oder periodische Bauweise `ω(q^{q−2})` kostet**. Das ist ein eigenständiges, verständliches Ergebnis. Ob unsere eigenen Rang-Konstruktionen in diese Klasse fallen, prüft der Rechenauftrag mit. Für allgemeine `S` bleibt Lemma Z offen, weil `s = q+2` nicht uniform erreichbar ist.
- Die Spektralsicht (II) vereinheitlicht die Restterme `n₀`, `qP₁`, `G` und lässt sich billig prüfen. Sie verlangt dieselbe Faktor-`q`-Rigidität wie alle Vorgänger, nur jetzt auf der Fourier-Seite.
- Neons Kniff und ChatGPTs Graphlemma sind Bausteine für die Leiter: Der Achsen-Disjunktheit-Kniff zählt Sekanten und Wiederholungen ohne Mehrfachnutzung, das Graphlemma schließt die naheliegende Klasse aus.

## Empfehlung

1. **Rechenauftrag (Claude Code, Minuten):**
   - Identitäten (II), (III) und die Typform an beiden Arrays, K2 und Zufallsmengen prüfen.
   - Ausgeben: `Q̂/(qB²)`, `a_{q+2}/M`, Massenanteil bei `τ = 1`, `Rep`.
   - Prüfen, ob `CA(4250;5,7,5)` periodisch vom Korang 4 ist (`4250 = 34·5³`). Falls ja: `(W, Λ)` herausziehen und `Ŵ` nach `τ(v)` tabellieren. Dasselbe für `CA(340;4,6,4)`.
2. **Theorieauftrag Korang-Leiter, danach:**
   - Jamison-Sprosse `s = 3` sauber für allgemeine `Λ` (nicht nur Bögen) ausschreiben.
   - `s = 4` (Fable B2) einordnen.
   - Auf `s = 5` mit Polynommethode (Rédei-Polynome, Richtungen) zeigen, dass `δ₅(q)/q → ∞`, oder den Engpass benennen.
   - Modellwahl: Fable (Autor des Ansatzes, andere Familie als ChatGPTs Lemma). Gegenlese dann durch ChatGPT.
