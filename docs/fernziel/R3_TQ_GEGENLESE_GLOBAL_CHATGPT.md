# **Gegenlese Global Fable – E1, F1 und G3**

**Lesestand:** `main` unmittelbar nach Merge von [#430](https://github.com/Justus42/covering-arrays-theory/pull/430), Commit `f1599df148a81687872ede2e1eb3e9329fd39efd`.

Gelesen: Global Fable, Nachtrag 45, Satzregister, Konzentration §2.2 sowie die Originalherleitungen H, FT und Z7 einschließlich der Z7-Gegenlese.

## **0. Gesamturteil**

| Aussage               | Urteil                                  | Belegart-Empfehlung |
| --------------------- | --------------------------------------- | ------------------- |
| E1 (Nr. 191)          | **Hält mit Korrektur (Text)**           | C → B               |
| G1 (Teil von Nr. 192) | **Hält**                                | C → B               |
| F1 (Nr. 193)          | **Hält**; zwei kleine Beweisergänzungen | C → B               |
| G3 (Teil von Nr. 196) | **Hält**; Induktionsschritt präzisieren | C → B               |

**Kein materieller mathematischer Fehler in den drei geprüften Aussagen.** Die Einordnung in Nachtrag 45 trägt. Insbesondere ist der asymptotische Ausschluss der Quotientendimensionen bis einschließlich 6 gerechtfertigt.

## **1. E1 – Quotientenmodell und periodischer Rang**

**Urteil: hält mit Korrektur (Text).**

Die Voraussetzungen stimmen überein. In Konzentration §2.2 sind die Punkte $v_i$ ausdrücklich paarweise verschieden und affin aufspannend.

Setze

$$ \Lambda(y)=\left(\sum_i y_i,\sum_i y_iv_i\right). $$

Dann ist $\Lambda$ aufgrund der affinen Aufspannung surjektiv, und es gilt

$$ T=\Lambda^{-1}(\{0\}\times C),\qquad r=c+1. $$

Alle Spalten $(1,v_i)$ liegen außerhalb der Hyperebene $H=\{0\}\times\mathbb F_q^c$. Die Voraussetzungen von H, FT und Z7 sind damit erfüllt. Insbesondere ist die erforderliche $\mathbb F_q$-Linearität gegeben.

Die Rückübersetzung stimmt exakt:

$$ A=q^{c-1},\quad \delta=m,\quad s=q^{q-c}m,\quad \sigma=mq^{3-c}. $$

Aus den Registerzeilen folgen:

| Dimension $c$ | Untergrenze für $\sigma$             | Quelle     |
| ----------------- | ---------------------------------------- | ---------- |
| 2                 | $q(q-1)$                             | Nr. 60     |
| 3                 | $q$                                  | Nr. 61/61a |
| 4                 | $(1-o(1))q^{2/3}$                    | Nr. 71/71a |
| 5                 | $(1-o(1))q^{1/3}$                    | Nr. 71/71a |
| 6                 | $\sigma>C_0$ für $q\ge q_0(C_0)$ | Nr. 96     |

Dimension 1 ist wegen der geforderten $q+1$ verschiedenen Punkte unmöglich.

Die Z7-Gegenlese bestätigt ausdrücklich den Ausschluss von $\delta\le C_0q^3$ in $\mathbb F_q^6$. Das ist genau das Fenster für $c=6$. Die korrigierte Konstante aus Nr. 95 ist berücksichtigt.

**Textkorrekturen:**

- Statt „nie im Fenster“: „Für jede feste Fensterkonstante $C_0$ und alle hinreichend großen $q$ ausgeschlossen.“
- Nr. 60 für $c=2$ ergänzen.
- In Dimension 3 kann direkt die stärkere ganzzahlige Schranke $\sigma\ge q$ aus Nr. 61a übernommen werden.
- Die Schreibweise $T=\psi^{-1}(C)$ meint stets das Urbild innerhalb von $L$. Rang $c+1$ bezeichnet den Rang der Darstellung, nicht notwendig den minimalen Periodizitätsrang.

**Belegart:** Nr. 191 auf B anheben. Die kleinste durch die genannten Sätze nicht ausgeschlossene Quotientendimension ist tatsächlich $c=7$.

## **2. F1 mit Kegelkriterium G1**

**Urteil: hält.**

**G1:** Beide Beweisrichtungen stimmen. Eine affine Gerade außerhalb der Kegelspitze bestimmt zusammen mit dieser eine zweidimensionale lineare Richtungsebene. Die zugehörige projektive Gerade muss einen Basispunkt enthalten, der von der Geradenrichtung verschieden ist. Genau dies fordert (K).

Auch die Größenrechnung stimmt:

$$ |C|=1+(q-1)|B|,\qquad m=(q-1)(|B|-\theta). $$

**F1, quadratisches**$q$**:** Die Konstruktion mit der Begleitmatrix einer irreduziblen Kubik über $\mathbb F_{\sqrt q}$ trägt. Die Eigenvektorfreiheit gewährleistet, dass jede nichttriviale Differenz außerhalb des Baer-Kegels liegt. Es stehen genügend Punkte zur Verfügung. Mit der Baer-Basis erhält man

$$ m=(q-1)\sqrt q,\qquad s=(q-1)\sqrt q\\,\frac b{q^2}. $$

**F1, ungerades**$q$**:** Das projektive Dreieck ist eine Blockiermenge: Die drei im Beweis auftretenden Quotienten haben Produkt 1 und können deshalb nicht sämtlich Nichtquadrate sein.

Die Punktwahl für $q\ge5$ ist möglich. Eine kleine Beweisergänzung empfiehlt sich: Zwei Paare mit vorgeschriebenen Differenzen lassen sich disjunkt platzieren, da höchstens vier Translationen des zweiten Paares verboten sind. Für den fünften Wert bleibt mindestens ein Element frei.

Für $q=3$ lässt sich die bisher rechnerische Existenzprüfung durch eine explizite Punktwahl ersetzen:

$$ P=\{(0,0,0),(1,1,1),(2,2,0),(1,2,2)\}. $$

Alle sechs Differenzrichtungen meiden die angegebene Dreiecksblockiermenge. Dies ist unmittelbar von Hand nachprüfbar.

Somit gilt für alle ungeraden Primzahlpotenzen $q\ge3$:

$$ m=\frac{q^2-1}{2},\qquad s=\frac{q^2-1}{2q^2}\\,b. $$

**Belegart:** G1 und F1 auf B anheben. Nach Ergänzung des expliziten $q=3$-Falls ist F1 vollständig analytisch belegt; die Messungen sind lediglich zusätzliche Kontrolle.

## **3. G3 – Ausschluss der exakten Dichotomie**

**Urteil: hält.**

Der Beweis funktioniert für alle angegebenen $q\ge3$.

Die Transitivität von $G_x$ folgt korrekt aus den beiden vollen Ausgangsflächen. Die dadurch gefüllten $q-1$ parallelen Zeilen erzwingen wegen $q-1\ge2$ die vollständige Belegung der Dreikoordinatenebene.

Der in Schritt 2 nur knapp formulierte Induktionsschluss lässt sich wie folgt absichern:

Sei $B$ eine Clique an $x$. Verschiebt man $x$ entlang einer Kantenrichtung $ab$ innerhalb von $B$, so bleibt jedes Dreieck $abc$ voll. Am neuen Punkt sind daher alle Kanten $ac$ vorhanden. Transitivität liefert wieder sämtliche Kanten innerhalb von $B$.

Durch sukzessive Verschiebungen entlang der Kantenrichtungen folgt

$$ x+W_B\subseteq T, $$

und $B$ ist an jedem Punkt dieses Flachs eine Clique.

Damit trägt auch Schritt 3: Wäre $B$ an einem anderen Punkt des Flachs erweiterbar, so würde die erweiterte Clique nach derselben Transportregel bis zum Ausgangspunkt zurückreichen. Das widerspricht der Maximalität.

Die Querflächen vom Typ $ij$ zerlegen folglich den erweiterten Flach und enthalten jeweils genau einen Treffer in $\Phi$. Eine parallele Innenfläche außerhalb von $\Phi$ bleibt ungetroffen – der gewünschte Widerspruch.

Der Existenzschritt einer vollen Fläche ist durch $s>0$ aus Nr. 78 gedeckt.

**Belegart:** G3 auf B anheben. G4 wurde nicht geprüft und sollte in Nr. 196 separat mit C geführt werden.

**Empfehlung für Nachtrag 46:** Nr. 191 und 193 auf B anheben, Nr. 192 hinsichtlich G1 und Nr. 196 hinsichtlich G3 ebenfalls. Die übrigen Teilaussagen behalten ihren bisherigen Status.

Reine Handgegenlese; keine Solverläufe wiederholt, keine Repo-Änderung. Die Abbruchregel musste nicht angewendet werden.