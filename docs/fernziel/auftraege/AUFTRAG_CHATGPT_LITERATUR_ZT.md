# Auftrag ChatGPT: Literatur- und Prioritätsprüfung für die Z-T-Sätze

**Lesebasis (Branch `claude/zt-rang7b`):**
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nr. 60–79 (was wir haben)
- `docs/fernziel/R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md` §1 (Satz H), `docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` §0–2 (Satz FT), `docs/fernziel/claude/R3_TQ_RANG7_GEWICHTET_FABLE.md` §1 (Lemma S, Satz G)
- `docs/THEOREMS.md` §4, Zeile „Bau Korang 4“ (bekannte Vorarbeit zum Schubfachschritt)

**Zweck:** Bevor diese Sätze in ein Manuskript gehen, wissen wir, was davon bekannt ist. Das Projekt behauptet keine Neuheit, ohne geprüft zu haben.

**Ziel (eins):** Für jede der folgenden Aussagen feststellen, ob sie (oder ein Spezialfall, oder eine Verallgemeinerung) in der Literatur steht.

| Kürzel | Aussage in eigenen Worten |
|---|---|
| R3 | Nr. 60: Menge in `AG(2,q)`, die alle Geraden trifft, ≥ `2q−1` (Jamison / Brouwer–Schrijver), übertragen auf Rang-3-Urbilder in einer additiven lateinischen Hülle |
| H | Satz H: Menge `W ⊆ AG(d,q)`, die alle Geraden mit Richtung in der Sekantenmenge `D` von `q+1` Punkten trifft: Hyperebenen-Belegungsvarianz liefert `qδ² ≥ (q−1)A + (q−2)δ` |
| FT | Satz FT: dieselbe Situation, Fourier über Geradenüberschüsse und Varianz der Sekantenmultiplizität: `A ≤ qδ + √q·δ^{3/2}` |
| S | Lemma S: Energie der Frequenzen, die Richtungen in einem `u`-dimensionalen Unterraum annullieren, ist ≤ `(q^{(u−1)/2} + 1)·δ` |
| Z | Die Gesamtfrage: kleinste Teilmenge eines lateinischen Hyperwürfels (bzw. eines MDS-Codes / einer Hülle) in `[q]^{q+1}`, die jede 2-Fläche trifft; „Stabilität perfekter Codes“ in diesem Sinn |

**Suchfelder (Vorschlag):** Blockiermengen bezüglich Geraden vorgegebener Richtungen in `AG(n,q)`; Richtungsproblem (Rédei, Ball, Blokhuis, Szőnyi); Kakeya- und Nikodym-Mengen über endlichen Körpern, auch mit Multiplizitäten; Fourier- bzw. Polynommethode für affine Blockiermengen; „subspace coverings with multiplicities“; Stabilität / Defekt perfekter Codes, fast-perfekte Codes; Covering Arrays bzw. orthogonale Arrays vom Index 1 nahe MDS-Länge; teilweise lateinische Hyperwürfel und Transversalen.

## Regeln

- Nur Quellen, die du selbst geöffnet hast. Je Treffer: vollständige Angabe (Autoren, Titel, Ort, Jahr, DOI oder arXiv-ID), genaue Fundstelle (Satz/Lemma, Seite), Aussage in eigenen Worten und Verhältnis zu unserer Aussage (identisch / Spezialfall / Verallgemeinerung / verwandt).
- Keine Zitate aus zweiter Hand ohne Kennzeichnung. Was du nicht öffnen konntest, als „nicht geprüft“ markieren.
- Kein Urteil „neu“; höchstens „in den geprüften Quellen nicht gefunden“ mit Liste der Suchbegriffe.
- **Abbruch:** nach etwa 25 geöffneten Quellen oder wenn alle fünf Kürzel eingeordnet sind.
- Datei: `docs/fernziel/R3_TQ_LITERATUR_ZT_CHATGPT.md`, oben eine Tabelle (Kürzel | Befund | beste Quelle | Verhältnis).
