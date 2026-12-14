# Auftrag ChatGPT: Nähe kurzer minimaler Arrays zu MDS-Codes (Weg 3)

**Lesebasis:** Branch `claude/kv-wege`: `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §§6–8, `R3_TQ_KVH_GEGENMODELL_CHATGPT.md` (Notation, `q = 3`-Zeugen in der Rohausgabe, Schranke §2.4).

**Ziel (eins):** Für Primzahlpotenzen `q` prüfen, ob jedes inklusionsminimale 2-flächenlochfreie `T ⊆ [q]^{q+1}` mit `|T| = b + s`, `s ≤ C₀ b/q²`, einen perfekten Code `C` (= MDS-Code `[q+1, q−1, 3]`, auch nichtlinear) mit `|C \ T| = o(b/q)` besitzt. Wegen `h ≤ q²·|C \ T|` (Begründung prüfen: `C ∩ T` überdeckt alles außerhalb der Bälle der fehlenden Codepunkte) folgt daraus KV-H.

**Achtung:** Maß ist `|C \ T|` (fehlende Codepunkte), nicht `|T Δ C|`. Zusatzpunkte kosten nichts.

## Teilfragen

1. **Literatur.** Gibt es Stabilitätssätze für „fast orthogonale Arrays vom Index 1“ bzw. fast-MDS-Mengen ohne Linearität (Überdeckung aller `(n−2)`-Projektionen, Größe `b + s`) im Sinne von „nahe an einem echten OA“? Nur verifizierte Treffer, Satznummern angeben. Bekannt und schon ausgewertet: arXiv:2608.25716 (nur `N = b`).
2. **Daten `q = 3`.** Bestimme für jeden minimalen Zeugen aus der Rohausgabe des Gegenmodell-Berichts (`s = 2, …, 12`) das Minimum von `|C \ T|` über **alle** perfekten Codes `C ⊆ [3]^4` (alle 2-flächenlochfreien Mengen der Größe 9 aufzählen). Vergleiche mit `h/q²`. Ebenso für die Schnitt-Reparatur-Familie bei `q = 5` (dort analytisch `|C \ T| = b/q²`).

## Regeln

- **Abbruch:** Wenn die Literatur nichts Passendes enthält und schon die `q = 3`-Daten `|C \ T|` von der Ordnung `b` zeigen: melden und aufhören. Kein eigener Beweisversuch über Teilfrage 2 hinaus.
- Code und unveränderte Rohausgabe mitliefern. Datei: `R3_TQ_MDS_NAEHE_CHATGPT.md`.
