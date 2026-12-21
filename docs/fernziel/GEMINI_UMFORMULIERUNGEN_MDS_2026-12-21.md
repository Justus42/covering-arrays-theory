Die klassische Frage *„Existiert ein $(q+2, q^t, q+3-t)_q$-MDS-Code?“* ist ein denkbar ungünstiger Einstieg: Sie fragt nach einem spröden Ja/Nein an einem riesigen Objekt ($q^t$ Wörter), lässt sich nicht einfach nach $t$ induzieren (weil Verkürzen bei $q+1$ Spalten landet, wo Codes existieren) und verrät nicht, *wie knapp* ein Kandidat scheitert.

Um einen wirklich unkonventionellen Ansatz zu finden, hilft es, nicht nur ein neues Fachgebiet zu importieren, sondern **die Fragestellung selbst umzudrehen** — also Objekt, Quantor oder Beweisrichtung zu tauschen. Vier solcher Umformulierungen ändern die Angriffsfläche fundamental; die zweite liefert für Astras $q = 11$-Test sogar sofort eine scharfe, exakte Einschränkung.

---

### 1. Chromatische Zahl statt Code-Existenz

Statt zu fragen, ob ein neuer $(q+2)$-Code existiert, dreht man die Frage um und startet bei einem **beliebigen, bereits existierenden** Code $C' = (q+1, q^t, d')_q$ mit $d' = q + 2 - t$. Bilde den Graphen $\Gamma(C')$ auf den $q^t$ Codewörtern von $C'$ und setze eine Kante $\{x, y\}$ genau dann, wenn $d_H(x, y) = d'$ (exakter Mindestabstand).

Die gesamte MDS-Vermutung lautet dann **exakt äquivalent**:

> *Gilt für jedes solche $C'$ stets $\chi(\Gamma(C')) \ge q + 1$?*

**Warum das anders ist:** Jede $(t-1)$-Faser von $C'$ bildet bereits eine $q$-Clique ($\omega(\Gamma(C')) \ge q$), und jede gültige $q$-Färbung von $\Gamma(C')$ wäre exakt die $(q+2)$-te Spalte (womit jede Farbklasse Abstand $\ge d' + 1$ hätte). Man muss $C'$ nicht mehr global klassifizieren — es genügt ein **einziger kleiner, lokaler $(q+1)$-kritischer Teilgraph** in $\Gamma(C')$ (oder ein Beweis, dass $\alpha(\Gamma(C')) < q^{t-1}$ gilt, also gar keine einzige Farbklasse der vollen Größe $q^{t-1}$ in $C'$ passt). Im Miniaturfall $q = 3, t = 3$ ($C' = [4, 3, 2]_3$, Paritätscode $\sum x_i = 0$) sieht man das sofort: Die vier Wörter $\{0000, 0012, 0102, 1002\}$ bilden eine **$4$-Clique** (ohne feste $2$-Faser!) und erzwingen sofort $\chi \ge 4 > 3$.

* **Ehrlicher Haken:** Für große $q$ und $t \ge 4$ müssen $(q+1)$-kritische Teilgraphen keine einfachen Cliquen sein; man muss dann mit Färbungswerkzeugen wie Kempe-Ketten, *List Coloring* oder der Lücke zwischen $\chi$ und $\chi_f$ arbeiten.

---

### 2. Das Außenwort-Skelett statt des Vollcodes (mit exaktem 5-Zeilen-Satz für $t = 4$)

Für $t = 4$ und ungerades $q$ fragt man üblicherweise nach einer ganzen Laguerre-Ebene $C_0 = (q+1, q^3, q-1)_q$ ($q^3$ Wörter) und einem Außenwort $w = (0,\dots,0)$ mit höchstens $3$ Nullen je Codewort. **Umdrehung:** Wirf alle $\Theta(q^3)$ Wörter von Gewicht $q$ und $q+1$ weg und betrachte nur das winzige Skelett aus den $\binom{q+1}{3}$ Dreier-Null-Wörtern $x_T$ und den $\binom{q+1}{2}$ Zweier-Null-Wörtern $x_e$.

Weil $C_0$ Stärke $3$ hat, existiert zu jedem Paar $e \in \binom{[q+1]}{2}$ ein **eindeutiges** Codewort $x_e \in C_0$ mit exakter Nullmenge $e$: Seine $j$-te Koordinate $(x_e)_j \in \{1, \dots, q-1\}$ ($j \notin e$) ist automatisch die **eine fehlende Farbe**, die bei keinem der $q - 2$ Wörter $x_{e \cup \{k\}}$ ($k \notin e \cup \{j\}$) an Position $j$ auftritt. Definiere für jedes $j \in [q+1]$ und jede Farbe $a \in \{1, \dots, q-1\}$ den Restgraphen $L_{j, a}$ auf $[q+1] \setminus \{j\}$ mit Kantenmenge $\{e : (x_e)_j = a\}$.

Daraus fällt für **alle** ungeraden $q$ (ohne Desargues!) sofort eine scharfe Gleichheit heraus:

1. Alle Kanten von $K_{[q+1]\setminus\{j\}}$, die *nicht* in $L_{j, a}$ liegen, zerfallen in die kantendisjunkten Dreiecke des zugehörigen $\mathrm{PSTS}(q)$ (über $(x_{\{v,k,\ell\}})_j = a$). Da $q - 1$ gerade ist, hat jeder Knoten $v$ in $L_{j, a}$ **geraden Grad** ($0, 2, 4, \dots$).
2. Für jede gerade Zahl $d \ge 0$ gilt $\binom{d}{2} \ge \frac{d}{2}$ mit Gleichheit genau für $d \in \{0, 2\}$. Summiert über alle $v \ne j$ zählt das mindestens $\vert{}E(L_{j, a})\vert{}$ benachbarte Kantenpaare in $L_{j, a}$. Summiert über alle $j$ und $a$ ergibt das mindestens $(q+1)\binom{q}{2}$.
3. Umgekehrt gibt es in $K_{q+1}$ insgesamt **genau** $(q+1)\binom{q}{2}$ benachbarte Kantenpaare $\{e, e'\}$ ($\vert{}e \cap e'\vert{} = 1$), und jedes darf in **höchstens einem** $L_{j, a}$ liegen — sonst stimmten $x_e$ und $x_{e'}$ in $e \cap e'$ und in zwei weiteren Koordinaten $j, j'$ überein, also $x_e = x_{e'}$.

Damit gilt **überall Gleichheit**: *Jeder* einzelne Restgraph $L_{j, a}$ ist eine **knotendisjunkte Vereinigung von Kreisen** ($\deg(v) \in \{0, 2\}$), und je zwei benachbarte $x_e, x_{e'}$ haben exakten Abstand $d_H(x_e, x_{e'}) = q - 1$ (sie stimmen in genau einer weiteren Koordinate $j$ überein).

**Was das sofort bringt:**

* Für $q = 5$ erzwingt $\vert{}E(L_{j, a})\vert{} \equiv 1 \pmod 3$ und $\deg \in \{0, 2\}$ auf $5$ Knoten sofort $\vert{}E(L_{j, a})\vert{} = 4$ für alle $4$ Farben — also $16 > 10 = \binom{5}{2}$, sofortiger Widerspruch.
* Für **$q = 11$** schrumpft das Objekt von $1\,331$ Wörtern auf **nur $66$ Wörter** $x_e$! Wegen $\vert{}E(L_{j, a})\vert{} \equiv 1 \pmod 3$ und Maximalgrad $2$ auf $11$ Knoten gilt zwingend $\vert{}E(L_{j, a})\vert{} \in \{4, 7, 10\}$. Alle $\mathrm{PSTS}(11)$ mit $\le 14$ Tripeln und **jeder** Restgraph mit Knotengrad $\ge 4$ sind durch die globale Kopplung sofort verboten (eine Einschränkung, die am einzelnen Erzeuger unsichtbar bleibt).
* **Ehrlicher Haken:** Das $x_e$-Skelett ist eine *Relaxation* (für $q \ge 7$ garantiert ein `SAT`-Zeuge keinen Code; ein `UNSAT` schließt ihn aber vollständig aus). Außerdem ist die exakte Eindeutigkeit von $x_e$ ein Spezifikum von $t = 4$, weil allgemein $t - 3$ Wörter eine feste $(t-2)$-Nullmenge tragen.

---

### 3. Struktur-vs.-Zufall-Dichotomie statt Einheitsbeweis

Ein tiefes Loch $w$ in $C_0 = (q+1, q^3, q-1)_q$ ist ein paradoxes Objekt:

* In der **völlig starren** Welt (miquelsche Laguerre-Ebene) existiert es nachweislich nicht.
* In einer **zufälligen** Menge von $q^3$ Wörtern existiert es ebenfalls praktisch nicht: Ein zufälliges Wort trifft $w$ im Mittel in etwa $1$ Koordinate ($\mathrm{Pois}(1)$), sodass rund $1 - \frac{8}{3e} \approx 1{,}9\,\%$ aller Wörter (etwa $0{,}019\,q^3$) mindestens $4$ Treffer mit $w$ landen.

**Umdrehung:** Statt *einen* Beweis für alle Codes gleichzeitig zu suchen, fragt man nach einer **messbaren Strukturgröße** (z. B. Anteil zyklischer Tripel in den Zweierschnitten, additive Energie oder Größe der größten affinen Teilstruktur) und spaltet die Vermutung in zwei getrennte Sätze:

1. *Starrer Zweig:* Erzwingt schon ein fester kleiner Anteil linearer/zyklischer Struktur (viel schwächer als eine volle affine $(t-1)$-Schicht oder die scharfe Schwellenzahl aus Astra 337/343) einen Überdeckungsradius $\le q - 3$?


2. *Chaotischer Zweig:* Erzwingt starkes Fehlen solcher Struktur über ein zweites Moment oder eine Inzidenzzählung, dass jedes $w$ mindestens einmal in $\ge 4$ Koordinaten getroffen wird?

* **Ehrlicher Haken:** Im chaotischen Zweig muss man genau jene lokalen Pseudozufalls-Fallen vermeiden, die ihr aus den SDP-Relaxationen und dem CA-Projekt kennt — ein tiefes Loch kann sich hinter perfekter paarweiser Gleichverteilung verstecken.

---

### 4. Quantitative Löschfrage (Erfinder-Paradoxon & CA-Brücke)

Manchmal ist eine *stärkere*, quantitative Frage leichter als eine harte Ja/Nein-Frage. Übertragt eure erfolgreiche **Lemma-Z-Umformulierung** (weglöschen statt klassifizieren) direkt auf die MDS-Vermutung:

> *Wie viele Wörter $\tau_{\mathrm{MDS}}(C')$ muss man aus einem $(q+1, q^t, d')_q$-Code $C'$ mindestens löschen, damit der Rest $q$-färbbar in $\Gamma(C')$ (also auf Länge $q+2$ erweiterbar) wird?*

Die MDS-Vermutung ist dann nur der Spezialfall $\tau_{\mathrm{MDS}}(C') \ge 1$ — und die globale Variante lautet $A_q(q+2, d'+1) \le q^t - \Delta$.

* **Warum das anders ist:** Sobald man nicht mehr nur $\Delta \ge 1$, sondern die *richtige Größenordnung* von $\Delta$ sucht (z. B. $\Delta \ge q$), funktionieren Mittelungs-, Rand- und Induktionsargumente oft besser, und jeder Fortschritt stärkt über den CA-Löschansatz unmittelbar eure Untergrenzen für $\mathrm{CAN}(t, q+2, q)$.
* **Ehrlicher Haken:** Der erste Schritt von $0$ auf $1$ bleibt oft der schwerste; man gewinnt aber sofort einen Test, weil man an $q = 5, 7, 9$ messen kann, *wie schnell* $\tau_{\mathrm{MDS}}$ tatsächlich wächst.

---

### Übersicht: Wie schnell ist jede Umformulierung testbar?

| Umformulierung | Status | Neues Objekt | Sofortiger, kleiner Pilot |
| --- | --- | --- | --- |
| **1. $\chi(\Gamma(C')) \ge q+1$** | Exakt äquivalent | Mindestabstandsgraph auf $q^t$ Knoten | Kleinste $(q+1)$-kritische Teilgraphen für $q = 5, 7$ und ausgewählte $q = 9$-Klassen suchen

 |
| **2. Restgraphen $L_{j, a}$** | Exakte Relaxation ($t=4$, $q$ ungerade) | $\binom{q+1}{2}$ Wörter $x_e$ + $2$-reguläre $L_{j,a}$ | $28$-Wort-Skelett bei **$q = 7$** testen; $\deg \in \{0,2\}$ & Größe $\in \{4,7,10\}$ in Astras **$q = 11$**-Test einbauen |
| **3. Struktur vs. Zufall** | Beweisstrategie (Dichotomie) | Strukturmaß (zyklische Tripel / affine Teile) | Überdeckungsradius gegen Anteil zyklischer Tripel auf den $215$ Klassen bei $q = 9$ plotten

 |
| **4. Löschzahl $\tau_{\mathrm{MDS}}$** | Quantitative Verstärkung | Minimale Löschmenge in $C'$ | Exaktes $\tau_{\mathrm{MDS}}$ für $q = 5$ ($t = 3, 4$) und $q = 7$ ($t = 3$) berechnen |

**Ein letzter Pflichtfilter für jede neue Idee — die Hyperoval-Probe:** Bei *geradem* $q$ existieren die beiden Ausnahmen $(q+2, q^3, q)_q$ und $(q+2, q^{q-1}, 4)_q$ tatsächlich; bei $t = 4$ scheitert $n = q+2$ hingegen für *beide* Paritäten (ab $q \ge 4$). Bevor ihr viel Arbeit in eine neue Umformulierung steckt, prüft sie immer sofort an $(6, 4^3, 4)_4$ und $(10, 8^3, 8)_8$ — genau die Stelle, an der ein Argument dort bricht, verrät, ob es scharf genug ist (beim $L_{j, a}$-Satz ist es z. B. genau die Parität von $q - 1$).

Soll ich den $L_{j, a}$-Satz (inklusive der $28$-Wort-Kalibrierung bei $q = 7$ und der neuen $\deg \in \{0, 2\}$-Einschränkung für $q = 11$) direkt als kompakten, prüffertigen Zusatzauftrag für Astras Zwei-Erzeuger-Test formulieren, oder willst du lieber zuerst die $\chi(\Gamma(C'))$-Färbungsfrage an kleinen Codes ausloten?