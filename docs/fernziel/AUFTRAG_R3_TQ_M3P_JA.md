# Auftrag H-Ja (ChatGPT): Ein M3P-Gegenkonto mit neuer Sonderachsen-Architektur (`t = q`)

**Ziel (eines):** ein vollständiges M3P-Konto mit `d = O(q^{q−2})` bauen, das die Fortpflanzung aus G3 umgeht. Alternativ nachweisen, dass der gewählte Bauplan scheitert, und genau benennen, woran.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in der Lesebasis. Keine Literaturrecherche, keine Repo-Änderung. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_PROJEKTION_CHATGPT.md` (G): §1 Vorlemma, §2.2 Summenregel `Q(s)` und dichter Zeuge `T`, §3 G3
- `R3_TQ_PROJEKTION_ABNAHME_CLAUDE.md`: Urteil
- `R3_TQ_ITERATION_CHATGPT.md` (C): §2–§4, Flächentabelle, F1/F2, Richtungsmengenkonto
- `claude/R3_TQ_ITERATION_FABLE.md`: N5 (warum das Dreibein fällt)

**Definition M3P** wie in Auftrag G: M3+ und zusätzlich für jede 2-Fläche feste Projektionsmengen in allen `q` Schnitten.

**Lage.** Unter M3P fallen das Dreibein (N5) und das C-Konto (G3). G3 trifft die Architektur „aktive OA-Zweierfläche, deren Nachbarflächen bei anderem Sonderwert Singletons sind“. Die dichte OOO-Bauart aus G §2.2 passt zu M3P. Es fehlen OA-, AA- und Inaktiv-Projektionsregeln, die zusammen ein Konto ergeben.

**Ansatz (Vorschlag, frei abänderbar).** Ändere die Sonderachsen so, dass Schritt I oder II von G3 nicht mehr greift. Zum Beispiel: Die Nachbarflächen einer aktiven OA-Fläche sind keine Singletons. Oder die Sonderprojektion hängt nicht nur von `f(s)` ab. Oder das Konto kommt ganz ohne Sonderachsen aus, etwa mit einer Summenregel auf allen `n` Achsen. Der Mehrpreis an `d` muss `O(q^{q−2})` bleiben.

**Teilfragen (zwei):**
1. **Bauplan.** Lege eine Flächentabelle mit Projektionsregeln für alle Flächentypen fest. Gib für jeden Schnitttyp lokale lochfreie Zeugen an. Zeige, dass G3 und N5 sie nicht treffen.
2. **Konto.** Ergänze F1/F2 und die Positivität wie in C §4 und gib die Konstante `d/q^{q−2}` an. Ist Teil 1 nicht vollständig, lass Teil 2 weg.

**Prüfpflicht.** Eigener Code für `q = 9` und `q = 15`: für jeden Schnitttyp und alle Parameterwerte die lokalen Mengen bauen und alle Projektionsmengen mit der Regel vergleichen. Zusätzlich für jede Fläche die Gleichheit über alle Schnitte durch sie prüfen, mindestens in einem vollen `[q]^5`-Ausschnitt.

**Abbruchregel.** Ein Durchgang, höchstens zwei Baupläne. Scheitern beide, liefere das Hindernis in einem Satz und welche Schnitttypen gepasst haben.

**Lieferung.** Eine Markdown-Datei `R3_TQ_M3P_JA_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: Ja (mit Konstante), Nein für diese Baupläne (mit Hindernis) oder offen.
