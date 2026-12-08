# Abgleich: Deep Research „Stand der Forschung zu `CAN(t, t+2, v)` bei `t = v`“ (ChatGPT, 08.12.2026)

- **Lieferung** (unverändert): [`DEEP_RESEARCH_CAN_DIAGONALE_CHATGPT_2026-12-08.md`](DEEP_RESEARCH_CAN_DIAGONALE_CHATGPT_2026-12-08.md). Den Gemini-Prompt zur Literatur bei `t = q` hat Justus nach einem Abbruch bei Gemini 1:1 an ChatGPT Deep Research gegeben.
- **Prüfer:** Claude (Orchestrator). Es wurde keine neue Volltextrecherche gemacht. Geprüft habe ich eine Stelle direkt, die Zenodo-Seite von Bai2026c. Alles andere habe ich mit dem Repo abgeglichen (`docs/LITERATURE.md`, Manuskript R3/R4, FERNZIEL).

## Befunde

| Punkt | Bericht | Abgleich | Folge |
|---|---|---|---|
| Untergrenze Diagonale | publiziert nur `Δ ≥ 1` (Bush, via CKRS); kein Satz `Δ = Ω(q^{q−2})` gefunden | deckt sich mit Gemini 05.12. und NEUHEIT-Abnahmen | stützt die Neuheit von L4 (`3 − o(1)`) und B3/D (`3 + 10⁻⁷`); bleibt ein Suchbefund, kein Nachweis |
| Obergrenze Diagonale | publiziert nur `Θ(q^q)`: CKRS Lemma 3.3 `(q² − q − 1) q^{q−2}`; Bai2026c `(q − c) q^{q−1}` | Zenodo-Seite gelesen: Bai selbst nennt `c ≤ ⌊q/2⌋` (Jamison–Brouwer–Schrijver), also mindestens `(q/2) q^{q−1}` | **Unsere Rang-Konstruktionen** (FERNZIEL: `γ(q) ≤ (3+o(1))/q` für `q = s+1`, Labels `(3g+4+o(1)) q^{t−1}`) liegen um den Faktor `Θ(q)` darunter. Das ist ein Neuheitssignal auch nach oben; im Manuskript so herausstellen |
| `q = 2` | `CAN(t,t+2,2) = ⌊2^{t+2}/3⌋` (Johnson–Entringer, Kostochka) | im Repo und Manuskript bekannt | — |
| CKRS Thm. 8.1 (`t = 3`) | `b(q)` bis 12 | durch R1 Theorem D überholt (`Δ ≥ (3q−1)/2`, K4 `q^{3/2}`) | — |
| Vertex-Turán | Alon–Krech–Szabó, Ellis–Ivan–Leader, Li–Hao (3-är), Johnson–Talbot | alle im Repo bzw. Manuskript zitiert | — |
| **Johnson–Talbot, lokale Stabilität** | Fast-extremale Mengen sind außerhalb einer kleinen Ausnahmemenge lokal starr; global gilt das ausdrücklich nicht | Die Methode (lokale Größen `h_ℓ(x)`, Mehrfachzählung, Cauchy–Schwarz) passt zu unserem Engpass „Stabilität bis `ρ ≈ 3/2`“ (H-Nein Teil 2) | **in den nächsten Beweisauftrag als Vorlage aufnehmen** |
| IM-TJ Juxtaposition, CKRS Partition-Matrix | Kopplungstechniken | bekannt (LUECKEN, R1) | — |
| Vorbehalte des Exports | Spalten-Sektionsungleichung überträgt `t = 2`/`t = 3`-Schranken nicht auf `t = q`; Krech-Vorname korrigiert | zutreffend | — |

## Urteil

Der Bericht ist brauchbar und vorsichtig formuliert. Es gibt keine Widersprüche zum Repo. Neue Quellen kommen nicht vor, alle sind schon erfasst. Der Mehrwert liegt in drei Punkten:
1. Er bestätigt, dass auf der Diagonale nach unten nichts über `Δ ≥ 1` publiziert ist.
2. Er stellt klar, dass auch nach oben nur `Θ(q^q)` publiziert ist. Unsere `O(q^{q−1})`-Bauarten sind also ebenfalls ein Kandidat für Neuheit.
3. Er nennt Johnson–Talbot als methodische Vorlage für den Stabilitätsschritt.

Die alphaXiv-Adresse im Bericht (`2610.covering-arrays-affine-plane-colourings`) ist keine gültige Kennung. Maßgeblich ist der Zenodo-DOI.
