# Auftrag Claude Code (Opus): Grad-4-Relaxation in `A_q`

**Repo:** github.com/Justus42/covering-arrays-theory, Basis aktuelles `main`.
- Neuer Branch `claude/grad4`, PR öffnen, nicht mergen.
- Nach dem Öffnen des PR nichts mehr auf diesen Branch pushen.
- Keine kostenpflichtigen Bridge-Anfragen.

## Hintergrund

Lies:
- [Pseudolösungen](../claude/R3_TQ_PSEUDOLOESUNGEN_CLAUDECODE.md),
- die [Gegenlese](../R3_TQ_GEGENLESE_PSEUDO_CHATGPT.md), besonders §§1–2: Gemischte Paarzeilen sind redundant, und die Identität `1ᵀY1 = δ²` ist nötig,
- die [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachträge 19–20.

Das symmetrisierte Grad-2-Programm liegt bei `q = 3, 4, 5, 7` nur etwa Faktor 2 über Nr. 78. Z7 benutzt schon vierte Momente (Satz F, `Σ E(M_f)⁴`). Die Kreuzung (Nr. 102a) benutzt die Zweiwertigkeit.

## Frage

Hebt eine **Grad-4-Relaxation** in der vollen Lage `A_q` die untere Schranke für echte `W` (Fassung P+ oder R) deutlich über das Grad-2-LP? Wächst der Abstand mit `q`?

Die Formulierung wählst du selbst. Mögliche Wege:
- Lasserre-Stufe 2 auf den Geradensummen,
- Produkte zweier Geradenpaar-Ungleichungen,
- Momente auf Paaren von Formenbahnen.

Nutze die `S_{q+1}`-Symmetrie und die Translationen, damit das Programm klein bleibt. Rechne so viele `q` wie machbar, mindestens `q = 3, 4, 5`. Falls eine reine Grad-4-Fassung ohne Zweiwertigkeit nichts bringt, prüfe auch, was die Punktschranken `0 ≤ 1_W ≤ 1` auf Stufe 4 dazugeben.

## Lieferung

- `docs/fernziel/claude/R3_TQ_GRAD4_CLAUDECODE.md` mit einer Ergebnistabelle. Spalten: `q`, Nr. 78, Grad 2, Grad 4, beste bekannte obere Schranke für echte `W`.
- Untere Schranken nur mit exakt rational geprüftem Dualzertifikat. Dezimalwerte abrunden, nicht runden.
- Ein Satz als Antwort auf die Frage.
- Skripte unter `scripts/fernziel/grad4/`, Rohausgaben unverändert, RUN_LOG-Zeile.

**Abbruch:** Wenn das Programm für `q = 5` nach etwa einer Stunde nicht lösbar ist, liefere `q = 3, 4` und eine Größenabschätzung für `q = 5`.
