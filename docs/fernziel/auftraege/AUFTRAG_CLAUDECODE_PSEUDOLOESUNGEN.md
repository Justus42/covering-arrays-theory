# Auftrag Claude Code (Opus): Pseudolösungen in der vollen Lage `A_q`

**Repo:** github.com/Justus42/covering-arrays-theory, Basis `main`. Arbeite auf einem neuen Branch `claude/pseudoloesungen`, öffne einen PR und merge nicht. Keine kostenpflichtigen Bridge-Anfragen.

## Hintergrund

Lies [Z-T rangunabhängig](../claude/R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md) §§1–3 und [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md) Nachtrag 6 (Nr. 78) und Nachtrag 13. Definitionen von `H`, `D`, `A`, `δ`, `E_v`, `m(f)`, `X(f)` stehen in [Rang 7 Struktur](../claude/R3_TQ_RANG7_STRUKTUR_FABLE.md) und der [Gegenlese Z7](../R3_TQ_GEGENLESE_Z7_CHATGPT.md).

Fable stellt fest: Alle bisher bewiesenen Rangsätze (H, FT, Z7) benutzen von `1_W` nur drei Eigenschaften. Er nennt solche Funktionen **Pseudolösungen**:
- `0 ≤ E_v ≤ q−1`,
- `ΣF = δ`,
- `‖F‖² ≥ (1−1/q)A`.

Gibt es Pseudolösungen mit viel kleinerem `δ` als echte blockierende Mengen `W`, können diese Werkzeuge Z-T im hohen Rang prinzipiell nicht liefern.

## Ziel

Entscheide für die volle Lage `A_q` (`D = {e_i − e_j}`), soweit es rechnerisch geht, wie weit die kleinsten Überschüsse von Pseudolösungen unter denen echter `W` liegen. Mindestens für `q = 4`, wenn machbar auch für `q = 5`. Vergleiche drei Größen:
1. `δ_echt`: kleinster Überschuss einer echten blockierenden Menge `W`. Prüfe zuerst, was das Repo dazu schon hat (Nr. 78, `scripts/fernziel/`).
2. `δ_pseudo`: kleinster Überschuss einer Pseudolösung.
3. Die Schranke aus Nr. 78.

Beide Größen exakt, wenn es geht, sonst mit Schranken von beiden Seiten. Fable schlägt ein semidefinites Programm mit `S_{q+1}`-Symmetrie vor. Die Methode wählst du selbst.

## Freiheiten

- Ist der Begriff „Pseudolösung“ schlecht gestellt, sag das und arbeite mit der Fassung, die zur Frage passt. Ein Beispiel wäre die Normierung von `F` oder die nichtkonvexe Normbedingung. Begründe die Fassung.
- Wenn es billig ist, prüfe zusätzlich Fables überschlagene Kernwerte `κ` aus §6, Schritt 2, numerisch.
- Findest du unterwegs etwas Wichtigeres, verfolge es und berichte es.

## Lieferung

- `docs/fernziel/claude/R3_TQ_PSEUDOLOESUNGEN_CLAUDECODE.md`, darin:
  - Kopf mit einer Ergebnistabelle (Aussage, Wert, Belegart C oder Messung),
  - eine Antwort in einem Satz: Tragen zweite Momente bei `q = 4` (und 5) noch über Nr. 78 hinaus?
- Skripte unter `scripts/fernziel/pseudo/` und die unveränderte Rohausgabe.
- Eine RUN_LOG-Zeile mit höchstens 300 Zeichen.

**Abbruch:** Laufen exakte Rechnungen länger als etwa eine Stunde, liefere die Schranken, die du bis dahin hast.
