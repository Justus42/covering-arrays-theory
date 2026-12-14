# Auftrag (ChatGPT): Obere Schranke für die polychromatische Zahl

**Ziel (eines):** Entscheiden, ob polychromatische Färbungen die R3-Konstante überhaupt verbessern können.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Lesebasis: `docs/fernziel/R3_K3_GEGENLESE_CHATGPT.md` (Wortmodell, Definitionen), `docs/fernziel/FERNZIEL.md` Zeile „Polychromatische Zahl“, `docs/fernziel/R3R4_RECHNUNG.md` §A1, `docs/fernziel/R3_GRUPPEN_AUSSCHLUSS.md`. Keine Literaturrecherche, keine Repo-Änderung.

**Warum.** `γ(q) ≤ q²/p(q) − 1`. Mit `p(q) = q² − cq + O(1)` gibt das `γ(q) ≤ (c + o(1))/q`. Färbungen schlagen die bekannte Konstante 3 also nur, wenn `p(q) ≥ q² − 3q + O(1)`. Die Rang-Klasse kommt nicht unter 2; Färbungen bräuchten dafür `p(q) ≥ q² − 2q + O(1)`.

**Bekannt.**
- `p(q) ≤ q² − q + 1`: Die Familie `α = β = γ = leer` hat so viele Wörter.
- `p(2) = 3`, `p(3) = 5` (bewiesen).
- Beste bekannte Färbungen liegen bei etwa `q²/2`: abelsche Summenfaser, `SL(2,3)` mit 24 Farben bei `q = 7`.
- Gruppenfärbungen ungerader Ordnung haben höchstens `q(q+1)/2` Farben.
- **Wichtig:** Das endliche Modell mit Wortlänge `≤ 3` erreicht die triviale Schranke, `M_3(4) = 13` und `M_3(5) = 21` (SAT). Ein Hindernis muss Familien mit `|αβγ| ≥ 2` benutzen. Bei `q = 3` fällt `M_k(3)` erst bei `k = 5` von 6 auf 5.

**Teilfragen.**
1. Beweise im Wortmodell `p(q) ≤ q² − 3q` für alle hinreichend großen `q`, oder stärker `p(q) ≤ (1 − c) q²`. Jede Ungleichung soll mit der Liste der benutzten Familien `(α, β, γ)` prüfbar sein.
2. Falls 1 nicht gelingt: Welche Struktur müsste eine Färbung mit `p(q) ≥ q² − 3q` haben? Zum Beispiel: Wie viele Wörter der Länge `≤ 2` dürfen dieselbe Farbe tragen? Gesucht ist ein präzises Hindernis oder ein Kandidatenbau.
3. Nur falls 1 gelingt: kurze Bemerkung, was daraus für Gruppenfärbungen folgt.

**Lieferung.** Eine Markdown-Datei `R3_POLYCHROM_OBEN_CHATGPT.md`. Jede Aussage bekommt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz zur Frage: Ist der Färbungsweg für die asymptotische Konstante tot, offen oder lebendig?

**Abbruchregel.** Ein Durchgang. Steht nach dem Versuch an Teilfrage 1 kein Beweis, dann liefere die beste erreichte Schranke und die Stelle, an der das Argument bricht, und höre auf.
