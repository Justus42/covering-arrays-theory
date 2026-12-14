# Auftrag: Stern zu Kosten `q−1` in einem lateinischen Würfel der Ordnung 6

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`. Für ChatGPT oder Claude Code.

**Frage:** Gibt es einen lateinischen Würfel der Ordnung `q = 6`, in dem ein 4-Flach ein Kreuz enthält und dennoch nur den Überschuss `e_K = q−1 = 5` hat? Nach Lemma K muss das dann ein „Stern“ mit einem lateinischen Quadrat `Λ` der Ordnung 5 und den drei Regenbogenbedingungen sein. Gruppenhüllen scheiden aus (Lemma K, Teil 3), also kommen nur nicht-gruppenbasierte Würfel in Frage.

## Hintergrund

- [Schubfach 2](../claude/R3_TQ_SCHUBFACH2_FABLE.md) §5 (W-Bild, Lemma K, Rechnungen).
- Skripte `scripts/fernziel/schubfach2/stern_nichtlinear.py` und `stern_kern.py`.
- Stand:
  - Die Bedingung ohne lateinische Fortsetzung ist für `q = 5…8` lösbar.
  - Mit Fortsetzung ist sie für `q = 4, 5` unlösbar.
  - Für `q = 6` gab es nach 300 s CP-SAT kein Ergebnis (`roh/stern_q6.txt`).

## Teilfragen

1. Entscheide die Existenz für `q = 6`. Zulässig sind ein exakter Löser (SAT/CP-SAT/ILP mit Symmetriebrechung) oder eine Konstruktion.
   - Bei „existiert“: Gib den Würfel aus und prüfe ihn unabhängig.
   - Bei „existiert nicht“: Gib die Löseraussage an. Wenn möglich mit einem prüfbaren Zertifikat (z. B. DRAT); sonst als Messung kennzeichnen.
2. Nur wenn einfach: Gibt es eine strukturelle Begründung, warum ein solcher Stern in keinem lateinischen Würfel existiert, also Lemma K für alle lateinischen Hüllen?

**Abbruch:** Nach etwa 2 h Rechenzeit ohne Ergebnis aufhören und den Stand berichten. Hat deine Umgebung keinen geeigneten Löser, berichte das, statt auszuweichen.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_STERN_Q6.md` mit Ergebnis, Methode, Laufzeit und vorgeschlagener Belegart.
- Code und unveränderte Rohausgabe.
