# Auftrag ChatGPT: Gate „blockverfeinerte Delsarte-Positivität gegen KV-H“

**Lesebasis:** Branch `claude/synthese-kv`: `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §§5–7, `R3_TQ_BRUECKE_TILING_CHATGPT.md` §2 (Notation `n = q+1`, `b = q^{q−1}`, `N = b+s`, `P₁`, `P₂`, `Φ = qP₁ + 2P₂ − q²s ≥ 2h + q²s`), `R3_TQ_M2_DELSARTE_CHATGPT.md` (Kurzfassung genügt). Neu: Kang & Xiong, *Linear Programming Bounds for Locally Recovery Codes II*, arXiv:2609.16044v1, Lemma II.3.

**Ziel (eins):** Entscheiden, ob eine nach Koordinatenblöcken verfeinerte Delsarte-LP zusammen mit der Lochfreiheit eine obere Schranke `qP₁ + 2P₂ = o(qb)` (also `h = o(qb)`) im Fenster `s ≤ C₀b/q²` liefert, wo die gewöhnliche Delsarte-LP versagt.

## Hintergrund (warum überhaupt)

Positivität allein liefert untere Schranken (so ist die Tiling-Brücke gescheitert). Eine obere Schranke braucht Eingaben aus der Lochfreiheit. Ein konkreter Haken, bitte prüfen: Für einen Charakter `χ ≠ 1` mit Träger in einer Koordinatenmenge `K`, `|K| = n − 2`, gilt `T̂(χ) = Σ_y (m_K(y) − 1) χ(y)`, also `|T̂(χ)| ≤ s`. Das beschränkt **jeden** Dualkoeffizienten vom Gewicht `≤ q − 1` einzeln, nicht nur den ersten Moment. Grobe Rechnung (Claude, ungeprüft): Summiert über ein Gewicht reicht das nur für Gewicht 1. Die Blockverfeinerung kann dagegen trennen, auf welchen Koordinaten ein Charakter sitzt. Genau dort könnte ein Gewinn liegen.

## Teilfragen

0. **Literatur-Gate.** Lemma II.3 im Wortlaut (≤ 2 Sätze Zitat, sonst Paraphrase) und genaue Voraussetzungen. Gilt es für beliebige (nichtlineare) Mengen und beliebiges Alphabet `q`? Wenn nein: Abbruch.
1. **LP aufstellen und rechnen.** Variablen: verfeinerte Abstandsverteilung für eine Blockzerlegung (Vorschlag: Paar `{i,j}` gegen den Rest; Alternativen erlaubt, begründen). Nebenbedingungen: Positivität aus Lemma II.3; Lochfreiheit (Flächenbilanz `Σ(m_F − 1) = s` je Orientierung, Einzelschranke `|T̂(χ)| ≤ s` für Charaktere mit Träger in einer `(n−2)`-Menge, in aggregierter Form); `|T| = b + s`. Ziel: `max qP₁ + 2P₂`. Rechne für `q = 4, 5, 7`, `s ∈ {b/q², 2b/q²}`. Zum Vergleich dieselbe LP **ohne** Blockverfeinerung und ohne die Einzelschranke. Tabelle: LP-Maximum / `(qb)`.
2. **Positivkontrollen** (müssen zulässig sein, sonst ist die LP falsch): perfekter Code (`s = 0`), Schnitt-Reparatur-Familie aus `R3_TQ_KVH_GEGENMODELL_CHATGPT.md` §2 (`q = 5, 7`), Hamming plus Zusatzpunkte.

## Regeln

- Nur LP, kein SDP. Keine lokale Mehrwürfel-Variante (die ist nur dran, wenn das globale Gate einen echten Gewinn zeigt).
- **Abbruch:** Wenn das LP-Maximum mit Verfeinerung höchstens um einen konstanten Faktor unter dem ohne Verfeinerung liegt oder weiterhin `≥ c·qb` ist: Ergebnis melden, aufhören. Keine Konstantenjagd.
- Code und unveränderte Rohausgabe mitliefern. Datei: `R3_TQ_SPLIT_LP_CHATGPT.md`.
