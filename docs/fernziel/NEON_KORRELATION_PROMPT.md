# Prompt für Gemini 4 Neon (Gemini-App), Ideenrunde Korrelationen — zwei Schritte mit OK

Zum Einfügen in die Gemini-App, ein Schritt nach dem anderen. Jede Frage ist klein und die Länge begrenzt. Die Antwort soll mit dem Ergebnis beginnen.

---

## Schritt 1

> Kurze Kombinatorik-Frage. Antworte **sofort und knapp, höchstens 15 Zeilen**. Kein langes Nachdenken: Wird es lang, hör auf und liefere, was du hast.
>
> **Begriffe.**
> - `S ⊆ [q]^n` mit `n = q+2` heißt *echt*, wenn jede achsenparallele 2-Fläche einen Punkt von `S` enthält. Eine 2-Fläche entsteht, wenn man `n − 2` Koordinaten festhält.
> - Für `x ∉ S` ist `t(x)` die Zahl der achsenparallelen Geraden durch `x`, die einen Punkt von `S` enthalten.
> - Sei `F` eine 2-Fläche mit freien Achsen `i, j`. Ihre *Nachbarflächen* unterscheiden sich von `F` in genau einem festen Koordinatenwert. Das sind `q(q−1)` Flächen: `q` Richtungen `k ∉ {i, j}`, je `q − 1` andere Werte. Jede enthält mindestens einen Punkt von `S`.
> - Für eine Zelle `x` von `F` und eine Richtung `k ∉ {i, j}` sei `r_k(x)` die Zahl der Punkte von `S` auf der Geraden durch `x` in Richtung `k`.
>
> **Frage.**
> 1. Zeige: Die Punkte aller Nachbarflächen zusammen sind genau `Σ_{x∈F} Σ_{k∉{i,j}} (r_k(x) − [x∈S])`. Dabei ist `[x∈S]` gleich 1, wenn `x ∈ S`, sonst 0.
> 2. Nimm nun an, `F` enthält genau `q` Punkte von `S`, beide Projektionen sind voll (je `q` Werte), und jede leere Zelle von `F` hat `t(x) = 2`. Folgere: Auf den Geraden durch die `q` Punkte von `F` liegen zusammen mindestens `q(q−1)` weitere Punkte von `S`.

## Schritt 2 (nach OK)

> Danke. Jetzt global, **höchstens 30 Zeilen**. Beginne mit dem Ergebnis in einem Satz; markiere jede Aussage als Beweis, Skizze oder Vermutung.
>
> Eine *Geradenwiederholung* ist ein Punkt von `S` auf einer Geraden, über den ersten hinaus. Insgesamt gibt es höchstens `n·(|S| − q^q)` Geradenwiederholungen.
>
> Angenommen, `|S| − q^q = c·q^{q−2}` mit festem `c`. Außerdem gibt es `N` Flächen wie in Schritt 1.2: `q` Punkte, volle Projektionen, leere Zellen vom Typ 2.
>
> 1. Wie viele verschiedene solche Flächen können dieselbe Geradenwiederholung beanspruchen? Gib eine obere Schranke an. (Eine Gerade in Richtung `k` mit zwei Punkten `y`, `z`: Welche Flächen durch `y` können sie als Nachbarpunkt nutzen?)
> 2. Vergleiche Bedarf (`N · q(q−1)`) und Budget (Schranke aus 1 mal `n·c·q^{q−2}`). Wie groß darf `N` höchstens sein? Ist das weniger als die größenordnungsmäßig `c·q^{q−1}` Flächen, die nötig wären, damit solche Flächen einen festen Anteil des Überschusses tragen?
> 3. Was ändert sich, wenn die leeren Zellen statt Typ 2 den Typ 3 haben (eine zusätzliche belegte Gerade)?
