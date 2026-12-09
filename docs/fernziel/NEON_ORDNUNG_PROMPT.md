# Prompt für Gemini 4 Neon (Gemini-App), Ideenrunde Ordnung — drei Schritte mit OK

Zum Einfügen in die Gemini-App, ein Schritt nach dem anderen. Jeden Schritt erst nach der Antwort auf den vorigen schicken. Neon hat früher sein ganzes Budget mit Denken verbraucht. Deshalb ist jede Frage klein, die Antwortlänge begrenzt, und die Antwort soll mit dem Ergebnis beginnen.

---

## Schritt 1

> Kurze Kombinatorik-Frage. Antworte **sofort und knapp, höchstens 12 Zeilen**. Kein langes Nachdenken: Wenn du merkst, dass es lang wird, hör auf und liefere, was du hast.
>
> **Begriffe.**
> - `S ⊆ [q]^n` mit `n = q+2` heißt *echt*, wenn jede achsenparallele 2-Fläche einen Punkt von `S` enthält. Eine 2-Fläche entsteht, wenn man `n − 2` Koordinaten festhält.
> - Ein *3-Schnitt* `C` hält `n − 3` Koordinaten fest. Er ist eine Teilmenge von `[q]^3`. Seine Ebenen sind 2-Flächen des großen Würfels. Jede 2-Fläche liegt in genau `q` verschiedenen 3-Schnitten.
> - *Überschuss* des Schnitts: `k_C = |C| − q`.
> - Eine Ebene `F` mit `m_F` Punkten heißt *stark*, wenn ihre beiden Projektionen mindestens `3q/4` Werte haben.
> - Ein Schnitt hat *S₂-Struktur*, wenn gilt:
>   - `k_C ≈ q`,
>   - er hat genau zwei starke Ebenen `X*`, `Y*` in verschiedenen Richtungen,
>   - in der dritten Richtung haben fast alle `q` Ebenen genau zwei Punkte, einen in `X* ∖ Y*` und einen in `Y* ∖ X*`.
>
> Bekannt ist: Jeder „billige“ Schnitt hat S₂-Struktur. Liegt fast alle Überschussmasse in solchen Schnitten, gibt die bekannte Zählung nur `|S| − q^q ≳ 3·q^{q−2}`. Wir vermuten, dass `|S| − q^q` in Wahrheit viel schneller wächst.
>
> **Frage:** Formuliere in höchstens 6 Zeilen die genaue Bedingung, unter der *alle* aktiven 3-Schnitte einer echten Menge zugleich S₂-Struktur haben könnten. Nenne in höchstens 6 Zeilen den einen Grund, der dir am ehesten **dagegen** spricht.

## Schritt 2 (nach OK)

> Danke. Jetzt nur diesen einen Grund, **höchstens 30 Zeilen**. Beginne mit der Aussage in einem Satz, dann die Begründung. Markiere jede Aussage als Beweis, Skizze oder Vermutung.
>
> Hilfreich kann sein: Eine starke Ebene `F` ist in allen `q` Schnitten durch `F` stark, denn Größe und Projektionen hängen nur von `F` ab. Jeder dieser Schnitte braucht also einen eigenen Partner `Y*` und eigene Zweier. Zähle, wie viele starke Flächen und Zweier-Flächen insgesamt nötig wären, und vergleiche mit dem Gesamtüberschuss. Der Gesamtüberschuss der 2-Flächen einer Richtung ist `|S| − q^q`, und es gibt `C(n,2)` Richtungen.

## Schritt 3 (nach OK, nur wenn Schritt 2 etwas Greifbares geliefert hat)

> Prüfe deine Aussage aus Schritt 2 in **höchstens 15 Zeilen** an einem kleinen Fall: `q = 4`, `n = 6`. Ein bestes bekanntes Array hat `|S| = 340` Punkte, also Überschuss `340 − 256 = 84`. Passt deine Zählung zu diesen Zahlen? Wenn nicht, wo bricht sie?
