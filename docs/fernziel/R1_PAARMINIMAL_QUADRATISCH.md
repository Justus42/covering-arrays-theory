# R1-PAARMINIMAL-QUADRATISCH – konzentrierter paarminimaler Zeuge bei quadratischem Überschuss

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Auftraggeber / Abnahme:** Claude · **Status C**, Herleitung zur unabhängigen Gegenlese, ein Durchgang.

## 0. Ergebnis und Quellenstand

**Abbruch A (Herleitung C).** Für alle hinreichend großen ungeraden ganzen h, mit Q=2^h und q=Q−1, gibt es echte paarminimale CA(N;3,q+2,q) mit

$$N=q^3+d,\qquad d=5q^2+5q-1,$$

$$\boxed{\frac{\sum_{J,u}m_J(u)^2}{T d^2}\ge \frac1{200}-o(1),\qquad T=\binom{q+2}{3}.}$$

Insbesondere gilt d≤6q² für alle hinreichend großen q auf dieser Folge. Für **jedes feste C₁>5** gilt schließlich d≤C₁q². Für jedes feste θ>0 wächst der Quotient `Σm²/(Td²/q^θ)` gegen unendlich; insbesondere für θ=1 und θ=4/5. Das ist eine unbedingte Gegenzeugenfamilie im quadratischen Überschussbereich, nicht ein Rückgriff auf hypothetisch kleine Arrays. Die globale P-Form folgt über die exakte F1a ebenfalls als widerlegt in diesem Bereich (jeweils C bis Gegenlese).

**Idee:** Fusion eines Index-1-Polynom-OA, aber mit spaltenabhängigen Fusionspaaren. Verlege die alten Zeilen genau eines Leitkoeffizientenschnitts in den fusionierten Nullschnitt und ersetze die Überdeckung des frei gewordenen Schnitts durch zwei Gruppen affiner Wörter. Die erste Gruppe ist auf einem großen Block konstant, die zweite auf dem komplementären Block. Ihre privaten Tripel sind unterschiedlich organisiert, erzwingen aber einen Konflikt für jedes Zeilenpaar. Alle nichtkonstanten alten Polynome behalten private Koordinaten auf beiden Blöcken. Die Konzentrationsgruppe hat Q(Q−1) Zeilen, die auf einem Block der Größe Q/2 sämtlich übereinstimmen. Es wird keine Greedy-Minimalisierung benötigt.

**Reichweite:** Der Momentenweg über eine für alle quadratisch überschüssigen paarminimalen Arrays gültige (G)- bzw. Z'_θ-Abschätzung ist mit diesen Gegenzeugen nicht tragfähig. Nicht gezeigt ist eine Widerlegung für einen enger vorgegebenen Bereich C₁≤5, insbesondere nicht für d=o(q²), für CAN-optimale Arrays oder für G6. Kein neuer Untergrenzenexponent für CAN; kein Ausschluss anderer Momentenmethoden. Die Bezeichnung „endgültig zu“ betrifft nur die angegriffene universelle Abschätzung in der Klasse d=O(q²), nicht diese engeren Fragen.

### Quellenstand

`Justus42/covering-arrays-theory`, nur lesend, fest auf [`31eedd7e282c33ab3189c06118826be1373cf59a`](https://github.com/Justus42/covering-arrays-theory/commit/31eedd7e282c33ab3189c06118826be1373cf59a) (Merge PR #172). Der erste Abruf von `main` lieferte noch PR #171 (`a98a72f12aa5e77be5362b607124750008a82ad9`); die PR-Abfrage bestätigte #172 als gemergt und der anschließende Commitabruf bestätigte den obigen SHA ausdrücklich als Merge-Commit. Deshalb wurde durchgehend der vom Auftrag geforderte Stand nach PR #172 gelesen, nicht die ältere `main`-Antwort und nicht ein beweglicher Ref.

| Datei unter `docs/fernziel/` / Abschnitt | Blob-SHA |
|---|---|
| [R1_PAARMINIMAL.md, PM1–PM4](https://github.com/Justus42/covering-arrays-theory/blob/31eedd7e282c33ab3189c06118826be1373cf59a/docs/fernziel/R1_PAARMINIMAL.md) | `a6b9480f0dada83fcda0cb8785fd902f28339105` |
| [R1_PAARMINIMAL_ZEUGE.md, PZ1–PZ5](https://github.com/Justus42/covering-arrays-theory/blob/31eedd7e282c33ab3189c06118826be1373cf59a/docs/fernziel/R1_PAARMINIMAL_ZEUGE.md) | `faf475e507f8eba675e310175ebff3ff1407601a` |
| [R1_PAARMINIMAL_ZEUGE_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/31eedd7e282c33ab3189c06118826be1373cf59a/docs/fernziel/R1_PAARMINIMAL_ZEUGE_GEGENLESE_CLAUDE.md) | vollständig gelesen |
| [R1_OBEN.md, U2a/U2b](https://github.com/Justus42/covering-arrays-theory/blob/31eedd7e282c33ab3189c06118826be1373cf59a/docs/fernziel/R1_OBEN.md#L104-L134) | `e021a207078a3942f4f9a0fd2e0ba2eb4396470b` |
| [R1_F_STABILITAET.md, F1a](https://github.com/Justus42/covering-arrays-theory/blob/31eedd7e282c33ab3189c06118826be1373cf59a/docs/fernziel/R1_F_STABILITAET.md) | `0a16e681a70fe4c3db12312a69dc2c64216a826f` |
| [FERNZIEL.md, Tafel R1](https://github.com/Justus42/covering-arrays-theory/blob/31eedd7e282c33ab3189c06118826be1373cf59a/docs/fernziel/FERNZIEL.md#L22-L40) | `678832ef3c9df337b073a544fd2043a75dcd1610` |

**Belegarten:** B = bereits abgenommene Eingänge PM1–PM4, PZ1–PZ5, U2a/U2b, F1a. Herleitung C = die folgende neue Konstruktion PQ1–PQ5 und ihre Nachweise. Rechnung = ausgeführter numerischer Test; hier keine, da nicht verlangt und für die vollständig ausgeschriebene asymptotische Herleitung nicht nötig. D = engere offene Bereiche. Die endliche Wahrscheinlichkeitsrechnung in PQ1 ist ein mathematisches Existenzargument (C), keine Simulation oder Messung. Keine Suche nach Tabellenwerten, kein Neuheitsanspruch.

## 1. Vorüberlegung (Herleitung C)

PZ2–PZ5 reparieren q Schnitte mit jeweils Θ(q²) Zeilen. Die so entstehende kubische Überschussordnung liegt außerhalb des neuen Bereichs. Eine direkte Beschränkung auf nur einen der PZ-Schnitte deckt die anderen Schnitte nicht. PM2/PZ1 schließen außerdem die Einzelzeilenersetzung als unmittelbaren paarminimalen Bau aus. Ein Fusions-CA ist dagegen bereits auf allen Spalten deckend, bei nur quadratischem Überschuss. Es genügt, genau einen Symbolschnitttyp neu zu gestalten und alle übrigen Überdeckungen zu bewahren. Das ist ein gemeinsamer Umbau, nicht das bloße Anhängen von Zeilen an ein fertiges CA.

Im folgenden Bau dient eine Gruppe mit vielen privaten Y-Paaren als Konzentrationsgruppe; sie benötigt keine privaten X-Koordinaten. Die andere neue Gruppe erzwingt private X- **und** Y-Koordinaten. Beide kollidieren daher im Y-Block. Das vermeidet die Schwierigkeit, jeder Konzentrationszeile einen eigenen privaten Wert auf einem ansonsten konstanten X-Block zu geben. Gegenüber den alten Polynomzeilen wird der Grad der parametrisierten Wörter im jeweils maßgeblichen Block auf drei statt höchstens zwei gebracht.

## 2. (PQ1) Feld, Spalten und kontrollierte Symbolfusion (Herleitung C)

Sei h eine ungerade positive ganze Zahl, Q=2^h, K=GF(Q), q=Q−1. Wir betrachten h→∞ entlang der ungeraden ganzen Zahlen; q ist ungerade, muss aber keine Primzahlpotenz sein. Weil Q−1≡1 (mod 3), ist die Abbildung x↦x³ auf K bijektiv: auf K* ist sie eine Potenzabbildung einer zyklischen Gruppe der Ordnung Q−1, teilerfremd zu 3, und 0 hat Urbild 0. Insbesondere sind die Werte x³ auf verschiedenen Feldstellen verschieden.

Die k=Q+1=q+2 Spalten bestehen aus einer Leitkoeffizientenspalte D und Q Auswertungsspalten, indiziert durch K. Teile K in zwei disjunkte Blöcke X und Y der Größe Q/2, mit 0∈Y. Eine solche feste Wahl ist möglich (z. B. lexikographisch nach einem Feldlabel, wobei 0 zuerst zu Y gelegt wird). Für jede Spalte ist das Zielalphabet das gleiche Q−1-elementige Set `{0,…,q−1}`. Um die Verwechslung von Feldwerten und Zielsymbolen zu vermeiden, werden die Symbolabbildungen ausdrücklich notiert.

Auf D und allen X-Spalten verwende eine feste Surjektion π:K→`{0,…,q−1}` mit π(0)=π(1)=0 und bijektiver Zuordnung der restlichen Q−2 Feldwerte zu den restlichen Zielsymbolen. Auf jeder Y-Spalte y verwende eine Surjektion π_y derselben Art, jedoch mit einem möglicherweise anderen zweielementigen Urbild F_y⊂K von 0. Die restlichen Werte sind wiederum Singleton-Urbildwerte (die konkrete Zuordnung zu den Nichtnullsymbolen ist beliebig fest). Nenne einen Feldwert in einer Spalte *unfusioniert*, falls er zu einer Singleton-Faser gehört; sein Zielsymbol ist dann nicht null. Gleichheit zweier Zielsymbole, von denen eines unfusioniert ist, erzwingt Gleichheit der entsprechenden Feldwerte in genau dieser Spalte.

Wir wählen die Paare F_y so, dass folgende Eigenschaft gilt:

> **(PQ1)** Für jedes Polynom g∈K[Z] vom Grad höchstens drei (einschließlich der konstanten und des Nullpolynoms) gibt es weniger als |Y|/4 Stellen y∈Y mit g(y)∈F_y.

**Unbedingte Existenz:** Setze L=|Y|=Q/2 und r=ceil(L/4). Wähle die F_y unabhängig und gleichverteilt unter den zweielementigen Teilmengen von K. Für ein festes Polynom g und eine feste Stelle ist die Wahrscheinlichkeit des Ereignisses g(y)∈F_y exakt 2/Q. Die Ereignisse für verschiedene Stellen sind unabhängig. Sind mindestens r Stellen fusioniert, so existiert eine r-elementige Teilmenge dieser Stellen. Daher

$$\Pr(\#\{y:g(y)\in F_y\}\ge r)\le\binom Lr(2/Q)^r.$$

Es gibt Q⁴ Koeffiziententupel für Polynome vom Grad höchstens drei. Durch Vereinigungsabschätzung ist die Wahrscheinlichkeit, dass irgendeines davon die gewünschte Eigenschaft verletzt, höchstens

$$Q^4\binom Lr(2/Q)^r\le Q^4 2^L(2/Q)^{L/4}=o(1).$$

Für alle hinreichend großen Q ist diese Zahl kleiner als 1; es gibt also eine Wahl, bei der für jedes g die Zahl fusionierter Stellen kleiner als r ist. Für das hier verwendete Q (h≥3) ist L/4 ganzzahlig, also r=L/4; PQ1 folgt wie angegeben. Es wird keine Unabhängigkeit zwischen verschiedenen Polynomen behauptet oder gebraucht. Das Argument umfasst insbesondere die Funktionen g(y)=t und g(y)=s y³+t.

**Konstruierbarkeit:** Enumeriere alle Systeme von zweielementigen Paaren auf Y in fester Reihenfolge und teste PQ1 durch Enumeration der Q⁴ Koeffiziententupel. Das erste passende System existiert für alle hinreichend großen Q. Dies ist eine endliche, möglicherweise sehr aufwendige deterministische Konstruktionsvorschrift; keine Effizienzbehauptung. Fixiere ab jetzt eine solche Wahl. Auf X sind die Fusionspaare unverändert {0,1}.

## 3. (PQ2) Drei Wortgruppen und exakte Zeilenzahl (Herleitung C)

Wähle α∈K\{0,1}, δ=π(α)≠0. D=δ ist ein Singleton-Schnitt der ursprünglichen Fusion. Für jedes Polynom f(Z)=a Z²+b Z+c bilden die Q Auswertungen und der Leitkoeffizient a einen Index-1-OA auf Q+1 Spalten über K: drei verschiedene Auswertungen bestimmen f; zwei verschiedene Auswertungen plus a bestimmen b,c. Dies ist die in U2a verwendete OA-Konstruktion nach Streichung der b-Spalte. Alle folgenden Wörter sind bereits im **Zielalphabet**, also fusioniert. Das Array besteht aus drei zunächst indizierten Gruppen O, R, H.

### O – alte, teilweise umetikettierte Polynomzeilen

Für jedes nichtkonstante Polynom f(Z)=a Z²+b Z+c (d. h. (a,b)≠(0,0)) nimm das Wort

$$D=\begin{cases}0,&a=\alpha,\\ \pi(a),&a\ne\alpha,\end{cases}\qquad X_x=\pi(f(x)),\quad Y_y=\pi_y(f(y)).$$

Das sind Q³−Q Zeilen: alle Q konstanten Polynome werden aus dem Altbestand weggelassen; alle Q² Polynome mit a=α werden in den bereits vorhandenen D=0-Schnitt verschoben, **ohne irgendeine Änderung ihrer Auswertungen**. Es bleibt keine alte Zeile mit D=δ. Anders als bei U2a werden die konstanten Polynome nicht nur entdoppelt, sondern bewusst sämtlich entfernt; ihre fehlenden Zellen werden unten eigens überprüft.

### R – Reparaturgruppe

Für jedes (s,t)∈K² außer (0,0) und (0,1) nimm

$$D=\delta,\qquad X_x=\pi(s x^3+t),\qquad Y_y=\pi_y(t).$$

Der zugrunde liegende Feldwert auf Y ist also konstant t, auch wenn die Zielsymbole aufgrund der unterschiedlichen π_y nicht konstant sein müssen. Es gibt Q²−2 indizierte R-Zeilen. Die beiden ausgelassenen konstanten Parameterpaare hätten auf allen X-Spalten den Fusionswert 0 und sind für die spätere Privatheit unerwünscht. Die Deckung nach ihrem Weglassen wird unten nachgewiesen.

### H – Konzentrationsgruppe

Für jedes (s,t)∈K*×K nimm

$$D=\delta,\qquad X_x=0,\qquad Y_y=\pi_y(s y^3+t).$$

Es gibt Q(Q−1) indizierte H-Zeilen. Alle stimmen auf **allen** X-Spalten überein. Das zugrunde liegende Polynom sZ³+t auf Y hat Grad genau drei; wegen der Bijektivität der Kubikabbildung sind seine Werte auf Y paarweise verschieden. Konstante Y-Polynome werden nicht benötigt, weil R die entsprechenden diagonalen Paarzellen abdeckt.

### Anzahl

Die spätere PM1-Prüfung zeigt, dass alle indizierten Zeilen verschieden sind und keine entfernt werden können. Daher zählt die Summe der Gruppen tatsächlich die Größe eines Arrays als Menge:

$$\begin{aligned}
N&=(Q^3-Q)+(Q^2-2)+Q(Q-1)\\
 &=Q^3+2Q^2-2Q-2,\\
d&=N-(Q-1)^3=5Q^2-5Q-1=5q^2+5q-1.\tag{PQ2}
\end{aligned}$$

Insbesondere d/q²→5. Für jede feste Konstante C₁>5 ist d≤C₁q² für alle hinreichend großen q auf der Folge. Für C₁=6 beispielsweise schon algebraisch bei q≥5, unabhängig von der erst asymptotisch gesicherten PQ1-Wahl. Gegenüber dem vollständigen ursprünglichen OA wurden lediglich Q konstante Zeilen entfernt, Q² alte Zeilen umetikettiert und 2Q²−Q−2 neue Zeilen hinzugefügt. U2b ist keine Obstruktion: Der Bau ändert D-Einträge und fügt neue Wörter hinzu; er ist nicht reine Fusion mit anschließendem Streichen.

## 4. (PQ3) Vollständige Stärke-3-Überdeckung (Herleitung C)

Die Überdeckung wird getrennt nach Tripeln mit oder ohne D nachgewiesen. Überall dürfen beliebige Zielwerte gewählt werden, weil alle Fusionsabbildungen surjektiv sind.

### 4.1 Tripel mit D außerhalb des neuen Schnitts

- D=0: Alle Q² Polynome f(Z)=Z²+bZ+c mit a=1 befinden sich unverändert in O. Für zwei verschiedene Auswertungsstellen sind ihre Werte durch geeignete Wahl von b,c unabhängig und beliebig vorgebbar. Nach Fusion deckt dieser eine Quellschnitt sämtliche Zielpaare der restlichen Spalten. Insbesondere sind die entfernten konstanten Polynome mit a=0 und die Verlegung des α-Schnitts hier unschädlich.
- D=σ mit σ≠0,δ: Das einzige Urbild a von σ liegt außerhalb {0,1,α}. Alle Q² Polynome mit diesem festen a sind unverändert in O, da keines konstant ist. Dasselbe lineare Gleichungssystem für b,c deckt alle Paare der Auswertungsstellen.

### 4.2 Tripel mit D=δ (der neue Schnitt)

Jetzt müssen R und H zusammen auf den Q Auswertungsspalten ein Stärke-2-CA bilden. Es gibt drei Paararten:

**X–X:** Seien x≠x' in X und beliebige Zielwerte gegeben. Wähle beliebige Feldurbilder u,u' unter π. Da x³≠x'³, existiert genau ein (s,t) mit s x³+t=u und s x'³+t=u'. R enthält diese Zeile außer bei (s,t)=(0,0) oder (0,1). In diesen beiden Ausnahmefällen sind beide Zielwerte 0; jedes H-Wort trifft sie.

**X–Y:** Seien x∈X, y∈Y. Wähle Urbilder u unter π und t unter π_y. Weil x≠0 (0∈Y), gibt es genau ein s=(u−t)/x³. Das R-Wort deckt das Paar außer bei den zwei ausgeschlossenen Parameterpaaren. In diesen Fällen ist der X-Zielwert 0. H hat X=0 und kann jeden einzelnen Y-Wert realisieren: wähle etwa s=1 und t_H entsprechend dem gewünschten Feldurbild. Also auch die Ausnahme gedeckt.

**Y–Y:** Seien y≠y' in Y. Wähle Urbilder u,u' der verlangten Zielwerte unter π_y bzw. π_{y'}. Wenn u≠u', bestimmt die Bijektivität von y↦y³ ein eindeutiges (s,t) mit s≠0 für H. Wenn u=u', nimm ein R-Wort mit t=u und beliebigem s≠0. Es ist nicht ausgeschlossen. Damit sind sämtliche Zielpaare getroffen, auch bei verschiedenen Fusionspaaren auf den zwei Spalten.

Das deckt alle Tripel mit D=δ. Keine alte Zeile in diesem Schnitt wird benötigt.

### 4.3 Tripel ohne D

Für jede Dreiermenge von Auswertungsstellen war der ursprüngliche Polynom-OA Index 1; die spaltenweise Fusion erhält die Überdeckung. Alle nichtkonstanten Polynome sind mit ihren Auswertungen weiterhin vorhanden. Nur Tripelzuordnungen, die von entfernten konstanten Polynomen f(Z)=c herrührten, können fehlen. Wir treffen **jede** solche Zuordnung (auch wenn sie vorher mehrfach belegt war):

- c∉{0,1}: Das R-Wort mit s=0,t=c ist vorhanden und stimmt auf **allen** Auswertungsspalten mit dem entfernten konstanten Polynom überein, einschließlich der unterschiedlich fusionierten Y-Spalten.
- c∈{0,1}, J⊂Y: Nimm ein R-Wort mit t=c und beliebigem s≠0; auf ganz Y stimmt es mit dem entfernten Polynom überein.
- c∈{0,1}, genau eine Stelle x∈X in J: Nimm t=c, s=1/x³≠0. Der X-Feldwert ist c+1, und in Charakteristik 2 fusionieren c und c+1 beide zu 0. Auf den beiden Y-Stellen ist der Feldwert c. Dieses R-Wort trifft die gesamte Zielzuordnung.
- c∈{0,1}, mindestens zwei Stellen in X: H hat dort immer Zielwert 0, und auf der gegebenenfalls einzigen Y-Stelle kann ein H-Wort den Feldwert c annehmen (s=1, passende Wahl von t). Gibt es keine Y-Stelle, genügt irgendein H-Wort.

Damit bleiben auch nach Entfernung aller Konstanten sämtliche Tripel ohne D überdeckt. Insbesondere braucht die D-Umetikettierung der α-Zeilen nicht auf diesen Projektionen rückgängig gemacht zu werden.

**Folgerung (PQ3):** A=O∪R∪H hat Stärke 3. Diese Feststellung verwendet nicht PQ1, sondern nur die Surjektivität der Fusionsabbildungen und die genannten Feldrechnungen. PQ1 ist für die Paarminimalität bestimmt.

## 5. (PQ4) Private Tripel und vollständiger PM1-Nachweis (Herleitung C)

Für eine Zeile z sei S_A(z) die Vereinigung der Spalten ihrer privaten Dreierprojektionen. PM1 (B) besagt: Zwei Zeilen a,b sind genau dann zusammenlegbar, wenn ihre Werte auf S_A(a)∩S_A(b) sämtlich übereinstimmen. Eine private Zelle hat genau einen Zeilenindex als Zeugen; wir zählen im folgenden Beweis zunächst mit Indizes, so dass wir Verschiedenheit nicht voraussetzen. Es genügt, genügend private Koordinaten zu zeigen und für jeden Paartyp eine gemeinsam privat erzwungene Koordinate mit verschiedenen Symbolen zu finden.

### 5.1 Alte Zeilen O

Sei f ein nichtkonstantes Polynom vom Grad ≤2. Auf X können höchstens vier Stellen fusioniert sein: f(x)=0 oder f(x)=1 hat je höchstens zwei Lösungen. Auf Y sind nach PQ1 weniger als L/4 Stellen fusioniert. Somit hat f mindestens |X|−4 unfusionierte X-Stellen und mehr als 3L/4 unfusionierte Y-Stellen. Für große Q gibt es insbesondere mindestens drei unfusionierte Y-Stellen und eine unfusionierte X-Stelle. Da f nicht konstant ist und jedes Feldniveau höchstens zwei Urbilder hat, können zwei unfusionierte Y-Stellen mit verschiedenen **Feldwerten** gewählt werden.

Jedes Tripel aus einer unfusionierten X-Stelle und zwei unfusionierten Y-Stellen mit verschiedenen Feldwerten ist privat für die O-Zeile:

1. Andere O-Zeilen können es nicht treffen. Die drei Zielwerte haben jeweils ein eindeutiges Feldurbild, und drei verschiedene Auswertungen bestimmen das Polynom f eindeutig. Die D-Umetikettierung ändert daran nichts.
2. Keine H-Zeile kann es treffen, weil H auf X das fusionierte Symbol 0 und f an der gewählten X-Stelle ein Nichtnull-Zielsymbol hat.
3. Keine R-Zeile kann es treffen: Die zwei Y-Werte des O-Tripels sind Singleton-Urbildwerte verschiedener Feldwerte, während eine R-Zeile auf Y überall denselben zugrunde liegenden Feldwert t hat. Selbst unterschiedliche π_y können diese beiden Vorgaben nicht vereinbar machen.

Damit ist **jede** unfusionierte X-Stelle von f privat erzwungen (ergänze sie durch die genannten zwei Y-Stellen). Ebenso ist **jede** unfusionierte Y-Stelle von f privat erzwungen: ergänze sie durch eine andere unfusionierte Y-Stelle mit einem anderen Feldwert und eine unfusionierte X-Stelle. Das ist möglich, weil höchstens zwei Y-Stellen denselben Feldwert tragen und es mehr als zwei unfusionierte Y-Stellen gibt. Ob D für diese alte Zeile privat erzwungen ist, spielt keine Rolle. Dieser Nachweis gilt insbesondere für die nach D=0 verlegten Zeilen und die alten Zeilen im bereits vorher fusionierten Nullschnitt.

### 5.2 Reparaturzeilen R

Sei (s,t) ein zulässiges R-Parameterpaar. Für s≠0 ist x↦s x³+t injektiv, also haben auf X höchstens zwei Stellen Feldwert 0 oder 1. Für s=0 ist t∉{0,1} (die beiden Ausnahmen wurden ausgeschlossen), also ist jede X-Stelle unfusioniert. Auf Y ist das zugrunde liegende Polynom konstant t; nach PQ1 sind mehr als 3L/4 Stellen unfusioniert. Insbesondere gibt es genügend unfusionierte Stellen auf beiden Blöcken.

Für jede unfusionierte X-Stelle x und jede unfusionierte Y-Stelle y ist `(D=δ,X_x,Y_y)` privat für dieses R-Wort:

1. Kein O-Wort hat D=δ.
2. Kein H-Wort hat am betrachteten x das Nichtnull-Zielsymbol von R.
3. Unter R erzwingt der Singleton-Wert auf y den Feldparameter t. Der Singleton-Wert auf x erzwingt dann s, weil x³≠0. Also genau ein R-Zeilenindex.

Jede unfusionierte X- und Y-Stelle von R sowie D ist folglich privat erzwungen. Diese Argumentation betrifft auch s=0,t∉{0,1}, nicht nur nichtkonstante R-Parametrisierungen.

### 5.3 Konzentrationszeilen H

Sei (s,t) mit s≠0. Das Polynom g(y)=s y³+t hat auf Y nach PQ1 mehr als 3L/4 unfusionierte Stellen. Seine Feldwerte auf verschiedenen Y-Stellen sind verschieden. Für je zwei verschiedene unfusionierte Y-Stellen y,y' ist `(D=δ,Y_y,Y_{y'})` privat:

1. O hat nicht D=δ.
2. R kann die beiden verschiedenen Singleton-Feldwerte nicht gleichzeitig realisieren (Feldwert konstant t_R).
3. Bei H bestimmen die zwei vorgegebenen Feldwerte das eindeutige (s,t), weil y³≠y'³.

Somit ist jede unfusionierte Y-Stelle von H sowie D privat erzwungen. **Es wird nicht behauptet, dass irgendeine X-Stelle von H privat erzwungen ist.** Der Konflikt mit den anderen Wortgruppen wird vollständig im Y-Block erzielt. Dies ist ein wesentlicher Unterschied zu PZ, wo H mehrere private X-Stellen brauchte.

### 5.4 Alle sechs Paartypen

Jede Zeile hat nach §§5.1–5.3 mindestens ein privates Tripel; damit ist sie nicht löschbar. In den folgenden Vergleichen sind die betrachteten Stellen stets für beide Zeilen unfusioniert und nach den obigen Nachweisen privat erzwungen. Für jede O-Zeile sind auf X höchstens vier Stellen fusioniert; für R höchstens zwei. Daher hat jedes der auf X geprüften Paare mindestens |X|−8 gemeinsam unfusionierte Stellen. Auf Y hat jede der drei Gruppen weniger als L/4 fusionierte Stellen; jedes dort geprüfte Paar hat daher mehr als L/2 gemeinsam unfusionierte Stellen. Beide Zahlen sind für alle hinreichend großen Q größer als drei. Bei einem Vergleich zweier unterschiedlicher Polynome vom Grad höchstens drei kann die Differenz an höchstens drei Feldstellen null sein. Auf Singleton-Stellen überträgt sich ein Unterschied der Feldwerte in einen Unterschied der Zielsymbole.

| Paartyp | Gemeinsam privat erzwungener Konflikt |
|---|---|
| O / O | X: verschiedene alte Polynome f,f' vom Grad ≤2; ihre Differenz hat höchstens zwei Nullstellen. Auch wenn sie nach der D-Umetikettierung im selben Schnitt liegen, bleiben die Polynomparameter verschieden. |
| O / R | X: altes nichtkonstantes Polynom f vom Grad ≤2 gegen g(Z)=sZ³+t. Für s≠0 unterscheiden sich die Grade; für s=0 ist g konstant und f nichtkonstant. In beiden Fällen f−g≠0, Grad ≤3. |
| O / H | Y: f vom Grad ≤2 gegen g(Z)=sZ³+t vom Grad genau drei; f−g≠0, Grad 3. |
| R / R | X: verschiedene Parameterpaare (s,t) ergeben verschiedene Polynome sZ³+t vom Grad ≤3, also nichtverschwindende Differenz. |
| R / H | Y: R hat konstanten Feldwert t_R, H hat g(Z)=s_H Z³+t_H mit s_H≠0. Die Differenz ist nicht null und vom Grad 3. |
| H / H | Y: verschiedene H-Parameterpaare, also verschiedene Polynome sZ³+t; Differenz nicht null, Grad ≤3. |

Jede Zeile in jedem Paar ist auf den ausgewählten Konfliktstellen privat erzwungen, nicht bloß verschieden. PM1 schließt daher **jedes** Zusammenlegen aus, unabhängig davon, ob die Zeilen im gleichen oder in verschiedenen D-Schnitten liegen. Zugleich zeigen die Konflikte, dass keine zwei Zeilenindizes dasselbe Wort darstellen. Damit ist die Anzahl in PQ2 als Anzahl verschiedener Wörter gerechtfertigt.

**Folgerung (PQ4):** Der nach PQ1 gewählte Bestand ist bereits paarminimal. Es gibt keine nachträgliche Lösch- oder Paarreduktionsphase, in der private Tripel verlorengehen könnten. Insbesondere handelt es sich nicht um ein nur gegen bestimmte Merge-Reihenfolgen geschütztes G4-Zwischenarray.

## 6. (PQ5) Schweres Moment und die beiden Zielwerte θ (Herleitung C)

Schreibe n_J(u) für die Anzahl der Zeilen in Dreierzelle (J,u), m_J(u)=n_J(u)−1≥0, T=binom(k,3). Wegen PQ3 gilt je Orientierung Σ_u m_J(u)=d. Alle H=Q(Q−1) Konzentrationszeilen treffen die Nullzelle auf jedem Tripel J⊂X. Setze L_X=|X|=Q/2. Dann

$$\boxed{M:=\sum_{J,u}m_J(u)^2\ge\binom{L_X}{3}(Q(Q-1)-1)^2.}\tag{PQ5}$$

Hier werden nur die Nullzellen dieses Blocks gezählt; alle anderen Beiträge sind nichtnegativ. Mit k=Q+1 und d=5Q²−5Q−1 ergibt sich exakt die untere Abschätzung

$$\frac{M}{T d^2}\ge \frac{\binom{Q/2}{3}}{\binom{Q+1}{3}}\left(\frac{Q(Q-1)-1}{5Q^2-5Q-1}\right)^2.$$

Der rechte Ausdruck konvergiert gegen `(1/8)·(1/5)² = 1/200`. Die Zahl 1/200 ist eine untere Garantie im Grenzwert, nicht der behauptete tatsächliche Grenzwert des Momentenquotienten. Insbesondere

$$\mu=\frac{M}{Td}\ge(1/200-o(1))d,$$

also μ=Ω(q²), was im geforderten Bereich deutlich größer als q oder q^{6/5} ist. Für jedes feste θ>0 folgt

$$\frac{M}{Td^2/q^\theta}\ge (1/200-o(1))q^\theta\longrightarrow\infty.$$

Insbesondere gelten beide im Auftrag genannten Fälle θ=1 und θ=4/5; es ist keine Exponentensuche nötig. Die Exaktheit der endlichen F1a `M≤TdP` (B) ergibt ebenso `P≥μ≥(1/200-o(1))d`, daher wird auch `P≤C d/q^θ`, die gewichtete Z'_θ-Form, für jedes feste C>0 verletzt. Es wird **nicht** F1c außerhalb seines Regimes verwendet. Dass die Zeugen d=Θ(q²) statt d=o(q²) haben, ist hier ausdrücklich erlaubt.

**Wörtlicher quantifizierter Satz (C zur Abnahme):**

> Für jedes feste C₁>5, jedes feste θ>0 und C>0 gibt es ein h₀, so dass für jede ungerade ganze Zahl h≥h₀ mit q=2^h−1 ein echtes paarminimales CA(q³+d;3,q+2,q) mit d=5q²+5q−1≤C₁q² existiert, für das Σ_{J,u}m_J(u)²>C·T d²/q^θ und P>C·d/q^θ gelten. Insbesondere sind die auf d=O(q²) eingeschränkten universellen Momentenabschätzungen (G) und Z'_θ für paarminimale Arrays falsch. Keine Behauptung für einen vorab festgelegten C₁≤5.

Die Existenz folgt aus der endlichen PQ1-Auswahl, der expliziten Wortbildung, PQ3 und PQ4; es wird kein unbekanntes CAN-Array vorausgesetzt. Weil die Folge ungerader h unbeschränkt ist, liefert sie eine unendliche Folge ungerader q. Ein Effizienzanspruch für die Wahl der Symbolfusionen ist nicht Teil des Satzes.

## 7. Abbruch, Tafelvorschlag und Reichweite

**Abbruch A:** Ein Durchgang, Teil A abgeschlossen. Teil B (Hindernis bei Scheitern von A) entfällt. Keine Exponentenjagd, keine weiteren Konstruktionsvarianten und keine Optimierung der Konstante C₁. Die Konstruktion ist als Herleitung C zur Gegenlese durch Claude gegeben. Kein numerischer Lauf; insbesondere keine Simulation als Beleg der asymptotischen PQ1-Aussage. Keine Tabellenwertsuche.

**Tafelvorschlag R1 „Methodengrenze, Streuung“ nach Gegenlese (jetzt C, nicht eingetragen):**

> Auch im quadratischen Überschussbereich ist (G) bzw. Z'_θ für paarminimale Arrays unbedingt falsch (PQ1–PQ5): q=2^h−1, h ungerade, d=5q²+5q−1, Σm²≥(1/200−o(1))Td². Für jedes feste C₁>5 liegen die Zeugen schließlich in d≤C₁q²; die universelle Abschätzung für d=O(q²) scheitert für jedes feste θ>0, auch θ=4/5 und θ=1. Offen bleiben engere Überschussbereiche (insbesondere C₁≤5 und d=o(q²)), die kardinalitätsoptimale Klasse und das getrimmte G6.

Der bisherige globale kubische PZ-Gegenbefund sowie PM1–PM4 bleiben richtig. Die Tafelzeile „Obergrenze, Fusion“ U2a/U2b bleibt unverändert: Der neue Bau dient als Gegenzeuge zu einer Streuungsaussage, nicht als Verbesserung der CAN-Obergrenze. Ein CAN-optimaler Gegenzeuge wird nicht konstruiert (auf derselben Folge gibt U2a bereits kleinere Arrays). Die bisherige CAN-Untergrenze bleibt unverändert. Die Einschränkung auf subquadratische Überschüsse könnte noch ein sinnvoller mathematischer Ansatz sein, sofern eine zusätzliche, nicht bereits tautologische Strukturidee vorliegt. Die angegriffene universelle Abschätzung im **gesamten** quadratischen Bereich ist dagegen erledigt, falls die Gegenlese trägt.

## 8. Prüfliste für Claude

| Prüfpunkt | Konkret nachzurechnen |
|---|---|
| PQ1, Parameter | h ungerade ⇒ 3 teilerfremd zu Q−1, x³ bijektiv; q=Q−1, k=Q+1; 0∈Y, L=Q/2. |
| PQ1, Existenz | Unabhängige Wahl je Y-Stelle, 2/Q für jedes feste g(y); r=L/4 ganzzahlig; Vereinigungsabschätzung über Q⁴ Polynome; Q⁴2^L(2/Q)^{L/4}→0. Kein Schluss aus einer Messung. |
| PQ2, Anzahl | Genau Q konstante Polynome entfernt, alle Q² α-Polynome nur auf D verschoben; R lässt exakt zwei Parameterpaare aus; H hat Q(Q−1) Parameter; N und d exakt. Verschiedenheit folgt erst aus PQ4. |
| PQ3, D≠δ | a=1 reicht für den gesamten D=0-Schnitt; andere Singleton-Schnitte unverändert. |
| PQ3, D=δ | Alle drei Paararten X–X, X–Y, Y–Y; Ausnahmen der ausgelassenen R-Parameter (0,0),(0,1); unterschiedliche Fusionsabbildungen auf Y ausdrücklich zulässig. |
| PQ3, ohne D | Fehlende konstante Polynomzeilen separat für c∉{0,1}, c∈{0,1}; bei genau einer X-Stelle s=1/x³, in Char. 2 verschiebt sich c zu c+1; bei ≥2 X-Stellen H, ggf. ein Y-Wert. |
| PQ4, O-Privatheit | Singleton-Tripel X,Y,Y mit verschiedenen Y-Feldwerten; andere O durch Interpolation ausgeschlossen, H durch X≠0, R durch verschiedene zugrunde liegende Y-Feldwerte. Jede unfusionierte X- bzw. Y-Stelle privat erzwingbar; auch nach D-Umetikettierung. |
| PQ4, R/H-Privatheit | R: D,X,Y mit Singleton-Werten; x³≠0, eindeutig s,t. H: D,Y,Y mit zwei verschiedenen Singleton-Feldwerten, eindeutig s,t. Kein D=δ in O. H braucht keine private X-Stelle. |
| PQ4, Paarminimalität | Alle sechs ungeordneten Paartypen; mindestens |X|−8 bzw. >|Y|/2 gemeinsam unfusionierte, privat erzwungene Koordinaten; nichtverschwindende Differenzpolynome vom Grad ≤3 (O/R und O/H insbesondere Gradunterschied bzw. nichtkonstant gegen konstant). Konflikt in Zielsymbolen durch Singleton-Faser. |
| PQ5, Moment | H-Masse Q(Q−1) auf ganz X; m≥H−1; Quotient der Binomialkoeffizienten →1/8, (H−1)/d→1/5; Faktor 1/200; F1a exakt, keine Verwendung von F1c. |
| Quantoren / Tafel | C₁>5 beliebig fest; θ>0, C>0 fest; h→∞ ungerade. Kein Satz für C₁≤5, kein CAN-optimaler Zeuge, kein G6-Satz, kein Neuheitsanspruch. |

**Ende.** Status C bis unabhängiger Gegenlese. Keine Repo-Änderung, keine Selbstabnahme, kein Neuheitsanspruch.
