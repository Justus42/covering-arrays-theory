# Auftrag R1-GESAMTLESUNG: unabhängige Lesung des Manuskripts (`docs/fernziel/AUFTRAG_R1_GESAMTLESUNG.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: Gemini (normaler Chat, Pro, Teilschritte mit OK). Gemini ist gewählt, weil ChatGPT die Abschnitte §1–§3 und §7–§9 geschrieben hat; ein frischer ChatGPT-Chat wäre weniger unabhängig.
- Gegenstand: PDF aus `docs/manuskript/r1_manuskript.tex` am Commit des Merges von R1-SATZ-C (Satz C ab `q ≥ 3`), 11 Seiten. Justus hängt das PDF an.
- Lieferung: Geminis Antworten (Schritte 1–5) als `docs/manuskript/GESAMTLESUNG_GEMINI.md` (Text, keine Bearbeitung), danach Gegenlese durch Claude: jeder Einwand angenommen, verworfen (mit Grund) oder offen.

## Prompt (kopierbar, je Schritt ein OK)

```
Du bist Gutachter für eine Fachzeitschrift der Design- und Codierungstheorie (etwa Designs, Codes and Cryptography oder J. Combin. Des.). Im Anhang ist ein Manuskript über Covering Arrays der Stärke 3 mit q+2 Spalten. Es wurde mit KI-Hilfe erstellt; du sollst es so streng prüfen wie ein menschlicher Gutachter. Antworte auf Deutsch, mathematische Formeln wie im Text.

Regeln für alle Schritte:
- Jeder Einwand mit Ort (Abschnitt, Gleichung oder Seite) und Schwere: FATAL (Aussage falsch oder Beweis trägt nicht), BEHEBBAR (Lücke, die mit Arbeit zu schließen ist), REDAKTIONELL (Darstellung, Notation).
- Unterscheide "falsch", "unklar" und "Geschmack". Keine Höflichkeitsfloskeln, kein Lob ohne Grund.
- Rechne Ungleichungen und Konstanten selbst nach, wo es geht, und sag, was du nachgerechnet hast und was nicht.
- Erfinde keine Literatur. Wenn du eine frühere Arbeit vermutest, schreib sie als Frage mit "nicht geprüft".

Wir gehen in fünf Schritten vor. Nach jedem Schritt hörst du auf und wartest auf mein OK.

Schritt 1: Lies das ganze Manuskript. Gib nur (a) eine Zusammenfassung in höchstens fünf Sätzen und (b) die Liste der Hauptaussagen (Lemma, Satz A, Korollar B, Satz C, Lemma triples, Satz D, Obergrenzen) mit Seitenzahl und je einem Satz, was sie behauptet. Dann warte.
```

Nach OK, je einzeln:

```
Schritt 2: Prüfe Abschnitte 2–4 (Excess calculus, Lemma "Parity and coupling", Beweis von Satz A einschließlich der Konstanten bei q ≥ 81 und der Grenzwertform). Jede Ungleichung, jede Summation, jede Konstante. Dann warte.
```

```
Schritt 3: Prüfe Abschnitte 5–6 (Korollar B; Satz C mit dem Modell M(q,d), dem Einblock-Zeugen, den Gewichten, Zellmassen und Budgets; Absatz "Scope"). Ist das Modell sauber definiert, und folgt aus dem Beweis wirklich nur eine Aussage über das Modell? Dann warte.
```

```
Schritt 4: Prüfe Abschnitte 7–8 (Lemma "Collinear triples", Satz D mit Füredis Satz, Bemerkung zu q = 7, Tabelle, Fusionskonstruktion, Bemerkung zu Reed–Solomon-Kernen U5/U5'). Achte besonders darauf, ob Satz D eine beliebige (nicht desarguessche) projektive Ebene zulässt und ob die Bemerkung q = 7 korrekt begründet ist. Dann warte.
```

```
Schritt 5: Gesamturteil. (a) Empfehlung: annehmen / kleine Revision / große Revision / ablehnen, mit Begründung. (b) Neuheit und Relevanz aus Sicht des Fachs, getrennt. (c) Die zehn wichtigsten Änderungen, nach Gewicht. (d) Was ein menschlicher Gutachter wahrscheinlich zuerst angreifen würde. (e) Passt der Abschnitt "Limitations, formalization and use of AI"?
```

## Abbruch

- Schneidet Gemini einen Schritt ab: denselben Schritt erneut schicken, mit „nur Abschnitt X“. Kein Wechsel zu Deep Research.
- Ein FATAL-Einwand stoppt die Einreichung bis zur Gegenlese.
