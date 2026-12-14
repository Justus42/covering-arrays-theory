# Auftrag RS-RATIONAL: Rang-Array aus Paaren von Reed–Solomon-Wörtern (`docs/fernziel/AUFTRAG_R3_RS_RATIONAL.md`)

- **Datum:** 08.12.2026. Auftraggeber: Claude (Orchestrator R3/R4), auf Wunsch von Justus 08.12. Entwickler: **ChatGPT** (Urheber des Ansatzes). Abnahme: Claude.
- **Tafelzeile:** neu, „Obergrenze, Rang explizit (RS)“; berührt „Konstruktionsgrenze, Rang-Klasse“ ([`FERNZIEL.md`](../FERNZIEL.md) §2).
- **Vorher lesen (nur das):** [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](../IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §2.1, §2.3, §2.6; Ausgabe [`ideen/r3r4_rs_rational.txt`](../ideen/r3r4_rs_rational.txt).
- **Ein Ziel:** ein vollständiger Beweis des Satzes unten. Erweiterungen nur als Einschätzung.

## Bau und Kandidat

`q = s + 1`, `k ≥ 2`, `t = 2k − 1`, `n = 2k + 1 ≤ s + 1`, Auswertungspunkte `a_1, …, a_n` auf der projektiven Geraden über `K = F_s`. Kerncode `C = {(f(a_i), g(a_i))_i : deg f, deg g < k}`; `A` = Wörter `b` mit einem `(f, g) ≠ 0`, `(f(a_i), g(a_i)) ∈ K u_{b_i}` für alle `i`. Gleichwertig (Rangdefinition): `T_i(x, y) = (x h_i, y h_i)` mit den Spalten `h_i` der RS-Prüfmatrix.

**Kandidat.** `|A| = Σ_{e=0}^{k−1} C(n, e) s^e (s^{t−2e} + 1)`, und `A` ist die disjunkte Vereinigung der Hamming-Kugeln vom Radius `k − 1 − deg φ` um die Wertewörter der rationalen Abbildungen `φ : P¹ → P¹` vom Grad `≤ k − 1`.

**Zeugenfilter (Claude, Rechnung exakt):** Formel, Stärke `t`, Übereinstimmung mit der Rangdefinition und `S(C) = S_min` bestätigt für `(s, k) = (5,2), (7,2), (11,2), (7,3), (11,3), (13,3)` (Stärke bei `(13,3)` nicht gerechnet). Aus der Formel allein: `max_k (|A| − q^t)/q^{t−1}` = 2,098 (`s = 31`), 2,024 (`s = 127`), 2,003 (`s = 1021`).

## Teilfragen

1. **Satz mit Beweis.** (a) Zählung der reduzierten rationalen Abbildungen je Grad; (b) Disjunktheit der Kugeln; (c) `A` ist genau ihre Vereinigung; (d) die Größenformel; (e) Stärke `t` (direkt oder über RA1); (f) `|A| − q^t ≤ (2 + c/q) q^{t−1}` mit ausdrücklicher Konstante `c`, gleichmäßig für alle zulässigen `k`. Den Fall `n = s + 1` (Punkt im Unendlichen) und kleine `s` ausdrücklich behandeln.
2. **Einordnung (kurz).** Der Bereich ist `t ≤ q − 2`, `t + 2 ≤ q` Spalten. Ist `q` eine Primzahlpotenz, gibt es dort ein OA (`Δ = 0`). Sage genau, wofür der Satz eine Aussage über `CAN` ist (nur `q = s + 1` ohne Primzahlpotenz: `q = 6, 10, 12, 14, …`) und wofür eine Aussage über die Rang-Klasse (Konstante 2 statt 3). Vorhersagen zum Abgleich mit der Tabelle durch die Abnahme: `(t, k, q) = (3,5,6)`: 276; `(3,5,10)`: 1180; `(5,7,10)`: 122050; `(3,5,12)`: 1992. Kein Rekordanspruch.
3. **Erweiterbarkeit, nur wenn 1 geschlossen ist, höchstens eine Seite, Status D.** (i) gerades `t` (ungleiche Gradschranken); (ii) `n > s + 1` über Kurven mit mehr rationalen Punkten (elliptisch: `n ≤ s + 1 + 2√s`, das erreichte `t ≥ q`): welche Konstante wäre zu erwarten, was bricht; (iii) festes `q`, `t → ∞`: Hindernis benennen.

## Abbruch und Grenzen

- **Ein Durchgang.** Schließt ein Teil von 1 nicht, die Lücke benennen und liefern.
- Keine Suchläufe, keine Literaturrecherche, kein Manuskripttext, kein Neuheitsanspruch. Den gemeinsamen Grenzübergang (`t` wächst mit `q`) nicht mit `γ(q)` (festes `q`, `t → ∞`) vermengen: der Satz sagt über `γ(q)` nichts.

## Lieferung

Eine Markdown-Datei (Inhalt für `docs/fernziel/R3_RS_RATIONAL.md`, Status C): Aussagen nummeriert mit Belegart, Lücken ausdrücklich, Prüfliste für die Abnahme.
