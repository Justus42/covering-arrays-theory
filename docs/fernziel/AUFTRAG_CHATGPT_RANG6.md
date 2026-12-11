# Auftrag ChatGPT: Rang 6 – erst widerlegen

**Lesebasis (Branch `claude/zt-moonshot`):**
- `docs/fernziel/R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md` – Satz H, §3.1–3.2
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nr. 60–66
- `docs/fernziel/R3_TQ_NR58_CHATGPT.md` – §2 (Sekantenrichtungen der normierten Spalten)

**Fernziel (Kontext):** Z-T, `|T| − b = ω(b/q²)`. Satz H beweist das für periodische `T` vom Quotientenrang 4 und 5. Ab Rang 6 liefert H nur noch eine Konstante (`δ ≳ √A`, `A = q^{r−2}`, Zielskala `A/q² = q^{r−4}`).

**Ziel (eins):** Gibt es im Rang 6 Mengen mit kleinem Überschuss, also `δ = O(q²)`, oder spricht die Rechnung dagegen?

**Reduziertes Problem.** `d = r − 1 = 5`, `H = AG(5, q)`. Gegeben `q + 1` verschiedene Punkte `c_1, …, c_{q+1} ∈ H`, die `H` affin aufspannen; `D` = Menge ihrer Sekantenrichtungen. Gesucht ist `W ⊆ H`, das jede affine Gerade mit Richtung in `D` trifft, mit möglichst kleinem `δ = |W| − q^4`. (Herleitung: Hyperebenen §1.1 und Nr.-58-Gegenlese §2(a); bitte kurz bestätigen, dass dies genau der Rang-6-Fall von Z-T in additiver Hülle ist.)

## Teilfragen

1. **Kalibrierung Rang 5** (`d = 4`, `A = q³`): für `q = 5` und zwei bis drei Lagen von `C` das kleinste gefundene `δ` neben der H-Schranke. Liegt die H-Schranke nahe am gefundenen Wert oder weit darunter?
2. **Rang 6, `q = 5`** (das ist der volle Rang, also das ganze Z-T bei `q = 5`) **und `q = 7`:** kleinste gefundene `δ` für mehrere Lagen von `C` (z. B. Bogen bzw. Normkurve, viele Punkte auf wenigen Geraden, zufällig), angegeben als `δ`, `δ/q²` und H-Schranke. Zeugen verlustfrei kodiert und mit getrenntem Prüfcode kontrolliert.
3. **Bauversuch:** Gibt es eine strukturierte Familie (z. B. Produkt aus einer Rang-3/4-Lösung mit einem Faktorraum, Rédei-artig, Zylinder über Blockiermengen) mit `δ = O(q²)` oder `δ = o(q²)` für alle `q`? Wenn ja: Konstruktion und Beweisskizze. Wenn nein: woran es scheitert, in höchstens zehn Zeilen.
4. **Nur Einschätzung, höchstens zehn Zeilen:** Gibt es Lagen von `C`, in denen jede Kodimension-2-Richtung von `H` eine Sekantenrichtung enthält, sodass die Varianzmethode aus Satz H eine Stufe höher greift?

## Regeln

- **Abbruch:** Zeitlimit je Lauf selbst wählen und angeben; danach beste Lösung und, wenn vorhanden, Solver-Schranke nennen und aufhören. Kein Beweisversuch für allgemeines `d`.
- Findet sich in Teilfrage 2 oder 3 ein `δ` deutlich unter `q²` (etwa `δ/q² < 1/2` bei `q = 7`), ist das der Hauptbefund: Zeugen doppelt prüfen, Teilfrage 4 dann weglassen.
- Untergrenzen nie aufrunden.
- Code und unveränderte Rohausgabe mitliefern. Datei: `docs/fernziel/R3_TQ_RANG6_CHATGPT.md`.
