# Auftrag R3-UNENTBEHRLICH: Beweistext zur Ausdünnung zufälliger Rang-Arrays (`docs/fernziel/AUFTRAG_R3_UNENTBEHRLICH.md`)

- **Datum:** 08.12.2026. Auftraggeber: Claude (Orchestrator R3/R4), Freigabe Justus 08.12. Entwickler: **ChatGPT**. Abnahme: Claude.
- **Tafelzeile:** neu, „Rang-Klasse, Ausdünnung“ ([`FERNZIEL.md`](../FERNZIEL.md) §2, R3/R4). Plan: [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](../IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §4, P1.
- **Vorher lesen (nur das):** [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](../IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §2.2; [`IDEEN_R3R4_CHATGPT.md`](../IDEEN_R3R4_CHATGPT.md) Zeile C4.
- **Ein Ziel:** Deine Aussagen vom 07.12. über unentbehrliche Zeilen liegen nur als Behauptung vor. Liefere den Beweistext.

## Begriffe

`q = s + 1`, `r ≥ 2` fest, `n = t + r`, `D = n + r − 1`, `T = (T_1, …, T_n)` mit unabhängig gleichverteilten `T_i ∈ K^{D×2}`, `A_T` das Rang-Array. Eine Zeile `b ∈ A_T` heißt **entbehrlich**, wenn es zu jeder `t`-Menge `I` ein weiteres `b' ∈ A_T` mit `b'_I = b_I` gibt. `E(T)` = Zahl der entbehrlichen Zeilen.

## Teilfragen

1. **Kriterium gegenlesen.** §2.2 der Bewertung beweist dein Kriterium (Schritte 1–4). Urteil je Schritt, höchstens eine halbe Seite. Stimmt es mit deiner Herleitung überein?
2. **Satz (b).** Aussage mit allen Quantoren und Beweis: `E[E(T)] = O_r(q^{t−r−2})`. Verlangt: (i) der genaue Bereich von `t` und wo `t ≥ q` eingeht; (ii) eine **endliche** Schranke `E[E(T)] ≤ F(s, n, r)` ohne O-Symbol, getrennt nach Zeilen mit Kerndimension `≥ 2` und Zeilen mit Kerndimension 1, deren zweite Richtungen den Quotienten nicht aufspannen; (iii) Gleichmäßigkeit in `t`.
3. **Satz (c), nur wenn 2 geschlossen ist.** Im Mittel lassen sich `(1 + o(1))·q^{t−r−2}` Zeilen gleichzeitig streichen, für `q ≤ t = o(q³)`. Aussage, Beweis (Streichen aller Zeilen mit Kerndimension `≥ 2`, Reparatur), und die Stelle, an der `o(q³)` eingeht.

## Kontrolle und Abbruch

- `F(s, n, r)` so angeben, dass sie für `(s, n, r) ∈ {(2,5,2), (2,6,2), (3,5,2), (3,6,2), (2,6,3)}` auswertbar ist. Die Abnahme vergleicht mit Mittelwerten aus vollständiger Aufzählung ([`r3r4_zeugen.py`](../../../scripts/fernziel/ideen/r3r4_zeugen.py), Kennzahl `disp`). Eine Schranke, die dort verletzt ist, ist falsch.
- **Abbruch:** Schließt (c) nicht in einem Durchgang, nur 1 und 2 liefern und die Lücke benennen. Kein zweiter Durchgang ohne Rückmeldung.
- Nicht Teil des Auftrags: Suchläufe, Literatur, Manuskripttext, gezielt gewählte `T`, Tauschen von Zeilen. Die Grenzen (Zufallsmodell, nur Streichen) gehören in die Aussage.

## Lieferung

Eine Markdown-Datei (Inhalt für `docs/fernziel/R3_UNENTBEHRLICH.md`, Status C): Aussagen nummeriert, je Aussage Belegart (bewiesen / gerechnet / Einschätzung), offene Lücken ausdrücklich, Prüfliste für die Abnahme. Kein Neuheitsanspruch. Kein Schreibzugriff auf das Repo nötig.
