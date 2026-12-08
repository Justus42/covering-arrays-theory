# Ideen aus R1 für die R3/R4-Forschung (`docs/fernziel/IDEEN_R1_EXPONENT_UND_BODEN_2026-12-08.md`)

Stand 08.12.2026, Claude (Opus, R1-Chat). R1 ist abgeschlossen (Zenodo 10.5281/zenodo.24971487,
Palomar PALOMAR-2026-12-08-000038). Diese Datei übergibt zwei offene Stränge an den R3/R4-Chat.
Belegstufen wie in FERNZIEL. Nichts davon ist beauftragt; Justus entscheidet.

## 1. Mehr untere Schranken: Abgleich mit ca-tools

ca-tools (`chrispbsmolen/ca-tools`, `table/lower_bounds.csv`) führt bewiesene Böden je (t, v, k).
Für t = 3, k = v + 2 stehen dort nur CKRS Thm. 8.1 (Regel R15); R1 Satz D hebt v = 9…25
(z. B. CAN(3,11,9) ≥ 746 statt 740; CAN(3,27,25) ≥ 15666 statt 15637), bei v = 21 fehlt sogar CKRS' eigene
Schranke 2q (keine Ebene der Ordnung 21): 9303 statt 9273. ca-tools propagiert über die Regel R2
(CAN(t,k,v) ≥ v·CAN(t−1,k−1,v)) selbst nach t = 4…6.

Vorab-Abgleich (Claude, 08.12., Formeln aus FERNZIEL eingesetzt, nicht neu bewiesen) gegen
`lower_bounds.csv` (main am 08.12.):

| Fall | ca-tools-Boden | unser Wert | Quelle | Stufe |
|---|---|---|---|---|
| CAN(4, 7, 5) | 626 | 640 | R2-K, Δ ≥ 15 | B |
| CAN(6, 9, 7) | 117649 (nur v^t) | 119214 | R2-K, Δ ≥ 1565 | B |
| CAN(6, 8, 4) | 4112 | 4520 | R3-Diagonale, t ≥ 2q−2 | A laut FERNZIEL (oct #64) |

Alle übrigen R3-Diagonal-Fälle im Tabellenbereich (v = 2, 3) liegen unter den vorhandenen Böden.
Justus will **ein gebündeltes ca-tools-Issue** (R1-Werte + R2/R3-Werte), wenn das R3/R4-Manuskript
veröffentlicht ist. Ein Issue ist der von ca-tools vorgesehene Weg (Vorlage „Published bound or credit“,
Preprints zugelassen).

**Auftrag BODEN-ABGLEICH (klein, Vorschlag):** Für alle bewiesenen unteren Schranken (R1 Satz D und
Korollar B, R2-K, R3-Diagonale D1/D2, ggf. weitere) im Bereich von ca-tools (t 2–6, v ≤ 25; binär
t ≤ 10) den Wert gegen `table/lower_bounds.csv` (Commit notieren) exakt vergleichen. Ausgabe: CSV mit
t, k, v, unser Wert, Boden, Differenz, Satz, Belegstufe; nur echte Verbesserungen markieren. Ziel:
Tabelle im R3/R4-Manuskript und das gebündelte Issue. Abbruch: ein Durchgang, keine neuen Beweise.
Lehre: Böden in ca-tools sind meist trivial (v^t) oder propagiert. Hebel haben **allgemeine Sätze mit
expliziten Konstanten, die schon bei kleinem v greifen**.

## 2. Exponent von R1 über 3/2 (Gemini, 08.12.) und gemeinsamer Engpass mit R3

Geminis Vorschläge (Kurzfassung) mit Claudes Einschätzung:

1. **Zeugen-Autopsie** (`data/r1_satz_c_zeugen.csv`): Welche Realisierbarkeitsbedingung echter Arrays
   verletzt der q^{3/2}-Relaxierungszeuge zuerst? — *Bester Vorschlag.* Begonnen: Manuskript §6 zeigt,
   dass der Zeuge eine Reinheitsbedingung verletzt; offen, ob sie oder die schnittweise Kopplung
   (Summe über s mit s_j ≠ r_j, jede Spalte j) den Exponenten hebt.
2. **Stabilität fast-affiner Symbolschnitte** (δ = Δ/q = O(q^{1/2}) ≪ q): CA(q²+δ; 2, q+1, q) bindet bei
   kleinem δ alle Parallelenscharen gleichzeitig; Stabilitätssatz im Geist von Bruck/Metsch (für
   Überschuss statt Defizit). — Das ist im Kern die geparkte **Kopplung schwerer Zellen** (FERNZIEL §3),
   dieselbe Art Lemma, die R3 über 1/q fehlt (K3D, η = o(q)). **Gemeinsamer Engpass beider Reihen.**
3. **Gekoppelte Multi-Cut- und Paarkorrelationen** (4. Moment/Spektral über Paare externer Zeilen;
   Schnitte S_{c,s}, S_{c',s'} teilen q + ε Zeilen). — Teil desselben Engpasses; Vorsicht, dass es nicht
   wieder nur über aggregierte Profile faktorisiert (dann Barriere q^{3/2}, Satz C).
4. **F₂-Rang / affine Blocking-Sets** (Jamison, Brouwer–Schrijver: ≥ 2q − 1). — Haken: gilt für AG(2,q)
   über einem Körper; die Ebene aus dem Symbolschnitt muss nicht desarguessch sein (dasselbe Hindernis
   wie BBFT, siehe Literaturabgrenzung `combinatorics-lean/bush-excess/README.md`). Laut Gemini selbst
   höchstens Konstantengewinn.
5. **Obere Seite:** gezielte Zeilentausche statt globaler Fusion bei q = 2^h − 1; nichtlineare
   (q+2)-te Spalte auf dem Kegelschnitt-OA. — Deckt sich mit R1-OBEN (geparkt); **Test „Kegelschnitt-OA
   festhalten“ ist durch Prop. RS-Kerne (U5) bereits beantwortet:** voller RS-Kern erzwingt
   Δ ≥ q(q−1)²/(q+1) ~ q²; unter q² nur bei Verformung des Kerns.
6. **Empirie kleiner q:** obere Überschüsse aus ca-tools bei q = 7, 9, 15, 25: 127, 216, 712, 3000
   (Manuskript §8) — liegen schon vor.

Empfehlung (Claude): Punkt 1 und 2 zusammen als Forschungsfrage „Kopplungslemma für schwere Zellen
bzw. fast-affine Schnitte“ prüfen, weil ein Erfolg R1 (Exponent > 3/2) und R3 (γ über 1/q) zugleich
trägt. Erst den kleinsten exakten Prüffall festlegen (Zeugenfilter wie IDEEN_FABLE).
