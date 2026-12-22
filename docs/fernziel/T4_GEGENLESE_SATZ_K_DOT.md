# Teil 1 · Urteil zu Satz K

**Satz K trägt.** Ich finde in §§1–3 keine mathematische Lücke. Insbesondere die Antiregularitätszählung in V(c), die Paritätskopplung in P und das gemischte Moment in Schritt 4 halten. Der Beweis über beliebigen endlichen Laguerre-Ebenen ungerader Ordnung ist rein inzidenzkombinatorisch. Er benötigt weder Miquel noch Desargues noch eine Körperstruktur. Die Folgerungen in §4 gelten; für die Ordnung 5 wird zusätzlich das bekannte Nichtexistenzresultat für MDS-Codes benötigt, nicht Satz K allein. Die Gegenlese ist kein Lean-Beweis und keine erneute Prioritätsprüfung.

| Gegenstand | Urteil | Stelle und Belegart |
|---|---|---|
| Rahmen, Ableitung, Außenwort | trägt | §1, Z. 28–34; hergeleitet |
| F1: Berührbüschel | trägt | §1, Z. 36; aus affiner Ableitung hergeleitet |
| F2: genau ein Berührer | trägt mit Präzisierung K1 | §1, Z. 37; beide Seiten der Inzidenzzählung geprüft |
| F3: Regeln (3), (4) | trägt | §1, Z. 38–48; Parität, erste und zweite Momente hergeleitet und gerechnet |
| Qvist | trägt | §1, Z. 50; kurzer feldfreier Nachweis unten |
| V(a), V(b), V(d) | trägt | §2, Z. 56–75; Bijektionen hergeleitet und gerechnet |
| V(c), kritisch | trägt | §2, Z. 67–73; Injektion und Ausschluss des fehlenden Büschelkreises geprüft |
| T(a), T(b) | trägt mit Präzisierung K2 | §2, Z. 77–83; Oval und dessen Ferntangente geprüft |
| P, kritisch | trägt | §2, Z. 90–92; gemischte Inzidenzsumme geprüft und gerechnet |
| Schritt 1 | trägt | §3, Z. 100–106; alle Momente und Häufigkeiten nachgerechnet |
| Schritt 2 | trägt | §3, Z. 108–114; exaktes drittes Moment aus V(c) |
| Schritt 3 | trägt | §3, Z. 116–122; Vorzeichen und Nullstellen genau geprüft |
| Schritt 4, kritisch | trägt | §3, Z. 124–128; direkte Tripelzählung, unabhängig nachgerechnet |
| Schritt 5 | trägt | §3, Z. 130–142; exakter Widerspruch ab q=7 |
| Kreuzregel und Grenzfälle | trägt | §3, Z. 144–153; Korrelation exakt null, Randmodell q=3 gerechnet |
| §4, einschließlich t≥4 | trägt mit Präzisierung K3 | §4, Z. 155–162; gilt für ungerades q≥5 unter bekanntem q=5-Fall |

**Quelle:** [T4_X_EBENE_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/T4_X_EBENE_FABLE.md), main, gelesener Git-Blob `c8b147b1c9521862d0a0059b15c5b9542faf4111`. Zeilenangaben sind die Markdown-Quellzeilen. Gegenstand sind die beauftragten §§1–4, nicht der eigenständige Satz V zur Vierecks-/Schwesterebenen-Einordnung in §5. Ich habe bei der numerischen Prüfung nicht die fremden Prüfer benutzt. Keine Repository-Änderung.

## 1. Rahmen und Eingänge (§1)

### 1.1 Ableitung ist eine affine Ebene ohne Körper

Die Punkte sind $(j,a)$ einer Laguerre-Ebene, ein Erzeuger ist eine feste Spalte. Die Index-1-Eigenschaft der Stärke 3 besagt, dass je drei Punkte aus verschiedenen Erzeugern auf genau einem Kreis liegen. Insbesondere schneiden sich zwei verschiedene Kreise höchstens zweimal.

Für einen Punkt $P$ auf dem Erzeuger $g$ gibt es $q^2$ Kreise durch $P$. Entferne alle Punkte von $g$. Die $q^2$ Punkte außerhalb von $g$ und als Geraden die $q^2$ Kreise durch $P$ (ohne $P$) sowie die $q$ übrigen Erzeuger bilden eine affine Ebene: jede Gerade hat $q$ Punkte, zwei Punkte desselben Erzeugers bestimmen diesen, zwei Punkte verschiedener Erzeuger bestimmen genau einen Kreis durch $P$. Durch jeden Punkt gehen $q+1$ Geraden, denn die $q^2-1$ anderen Punkte werden in Gruppen von $q-1$ aufgeteilt. Für einen Punkt außerhalb einer Geraden gibt es genau $q$ Geraden, die sie treffen (je eine durch jeden ihrer Punkte), und folglich genau eine Parallele. Somit ist die Parallelstruktur und die projektive Vervollständigung rein inzidenztheoretisch verfügbar.

In der Ableitung bei $Y$ sind Berühren in $Y$ und Gleichheit genau die Parallelrelation der von Kreisen gebildeten Geraden. Jede Klasse hat $q$ Geraden und partitioniert die $q^2$ Punkte der Ableitung. Das beweist F1 unabhängig von einer koordinatisierten affinen Ebene.

Im hypothetischen MDS-Code der Länge $q+2$ und Dimension 4 fixiert man eine Spalte auf $b$. Die entstehende Laguerre-Ebene ist ein OA der Stärke 3 und Länge $q+1$. Ein Wort mit anderem Symbol in der fixierten Spalte stimmt mit jedem Schichtwort auf höchstens drei der übrigen Koordinaten überein (Mindestabstand $q-1$). Seine Punkte sind somit eine vollständige Transversale, kein Kreis trifft sie viermal. Das liefert exakt den behaupteten Bogen. Der Satz über Bögen ist stärker als der Satz über Codes.

### 1.2 F2: globaler Ausgleich der ungeraden Bündel

**K1 (Präzisierung, Z. 37):** Aus der ungeraden Summe folgt zunächst *mindestens* ein Berührer pro Büschel, nicht sofort genau einer. Der danach gegebene globale Zählschritt beweist die Exaktheit vollständig.

Ein Kreis $E$ enthält $q+1$ Punkte. Für $Y\notin E$ ist genau ein Punkt von $E$ parallel zu $Y$, die anderen $q$ Punkte verteilen sich durch F1 disjunkt auf die $q$ Kreise eines Büschels in $Y$. Da $Y\notin E$, stamme eine Berührung aus einer Klasse mit genau einem dieser $q$ Punkte; kein Kreis bekommt mehr als zwei. Die ungerade Summe erzwingt wenigstens eine Eins.

Insgesamt gibt es $q(q+1)-(q+1)=q^2-1$ Punkte außerhalb von $E$, und für jeden genau $q$ Kreis-Büschel (die Erzeugerrichtung ist keine Kreisrichtung). Bedarf: $q(q^2-1)$ Inzidenzen. Andererseits besitzt $E$ genau $(q+1)(q-1)=q^2-1$ Berührer, weil der Büschel an jedem Punkt von $E$ genau $q-1$ andere Kreise enthält und kein Berührer zweimal zählt. Jeder dieser Kreise enthält genau $q$ Punkte außerhalb von $E$ und liegt dort je in einem Büschel. Angebot: $q(q^2-1)$. Jeder Bedarf ist erfüllt, Angebot gleich Bedarf; jede Zelle hat genau einen Berührer. Insbesondere hat ein fremder Kreis genau $q$ Berührer in $\mathcal Z_p$, wenn er $p$ nicht enthält.

### 1.3 F3: zweites Moment der gemeinsamen Berührer

Sei $g$ der Erzeuger von $p$, beide Kreise $A,B$ enthalten $p$ nicht. Für jedes geordnete Paar $(u,v)$ von Punkten aus $A\setminus g,B\setminus g$ gibt es

- $q$ Kreise durch $p,u,v$, wenn $u=v$;
- keinen, wenn $u\ne v$ parallel sind;
- genau einen, wenn sie nicht parallel sind.

Es gibt $q(q-1)$ Paare aus verschiedenen Erzeugern außerhalb von $g$. Für gleiche Punkte kommt der Zusatz $q|A\cap B\setminus g|$ hinzu. Damit ist die Ausgangssumme in Z. 42 exakt. Jeder Faktor $|C\cap A|$ bzw. $|C\cap B|$ liegt in $\{0,1,2\}$, weil $C$ den Punkt $p$ enthält und deshalb von $A,B$ verschieden ist. Also reduziert sich das Produkt modulo 2 tatsächlich auf die gemeinsame Berührung. Wegen ungeradem $q$ folgt

$$z_p(A,B)\equiv|A\cap B\setminus g|\pmod2.$$

**Regel (3), Z. 44.** Für $A,B$ durch denselben fremden Punkt $p'$ auf $g$ haben sie entweder dort allein Kontakt, dann $z_p=0$ durch F2, oder genau einen weiteren Berührungs-/Schnittpunkt außerhalb $g$, dann ist $z_p$ ungerade und mindestens eins. Zu festem $A$ gibt es $q$ Berührer $C$ durch $p$. Jedes solche $C$ berührt genau $q$ Kreise durch $p'$, darunter $A$. Somit $$\sum_{B\ne A} z_p(A,B)=q(q-1).$$ Außerhalb des Büschels von $A$ liegen genau $q^2-q$ Kreise durch $p'$. Die Summe ist genau die Anzahl der dort positiven Einträge, also ist jeder genau eins. Dies ist ein Gleichheitsargument, keine bloße Paritätsschätzung.

**Regel (4), Z. 46.** Bei drei verschiedenen Punkten $p,p',p''$ auf $g$, für festes $A\in\mathcal Z_{p'}$ und alle $B\in\mathcal Z_{p''}$, gilt:

| Summe | Wert | Grund |
|---|---:|---|
| $\sum_B z$ | $q^2$ | $q$ Berührer von A durch p, je $q$ Berührer durch p'' |
| $\sum_B[z\text{ ungerade}]$ | $q$ | keine gemeinsamen Punkte auf g, also ungerade genau bei Berührung von A und B, F2 |
| $\sum_B z^2$ | $2q^2-q$ | diagonale C-Paare $q^2$; geordnete verschiedene C-Paare $q(q-1)$, je genau ein B |

Die letzte Zeile ist tragend: Die $q$ Berührer von $A$ durch $p$ sind wegen F2 in paarweise verschiedenen Büscheln; für jedes ihrer geordneten verschiedenen Paare ist Regel (3) mit Quelle $p$, Ziel $p''$ schon bewiesen. Sie ergibt genau einen gemeinsamen Berührer B. Kein weiterer Faktor und keine Halbierung sind vorhanden. Damit ist die Summe von $z^2-2z+[z\text{ ungerade}]$ gleich null. Dieser Ausdruck ist bei $z=0,1,2$ null, bei allen ganzzahligen $z\ge3$ positiv. Also gilt die gewünschte Schranke $z\le2$ für jeden B.

Ein beliebiges Paar verschiedener Kreise ohne P liegt entweder am selben fremden Punkt des Erzeugers g (Regel 3) oder an zwei verschiedenen (Regel 4). Damit ist F3 für jede Laguerre-Ebene ungerader Ordnung bewiesen. Insbesondere muss Astras zuvor im Codekontext hergeleitete Regel nicht als zusätzliche globale Schichtannahme übernommen werden. Hier wird sie vollständig aus F1/F2 und Index 1 zurückgewonnen.

### 1.4 Die Qvist-Eigenschaft ist ebenfalls feldfrei

Der verwendete Inhalt ist elementar nachprüfbar: In einer projektiven Ebene ungerader Ordnung enthält ein Oval $q+1$ Punkte, keine drei kollinear. Durch jeden Ovalpunkt gehen q Sekanten zu den anderen q Punkten und genau eine Tangente. Also gibt es q+1 Tangenten. Für einen Punkt X außerhalb des Ovals sei d(X) ihre Anzahl durch X. Die Ovalpunkte verteilen sich auf die Geraden durch X zu null, einem oder zwei; folglich ist d(X) gerade. Jede Tangente enthält q Außenpunkte. Je zwei verschiedene Tangenten schneiden sich an genau einem Außenpunkt. Daher

$$\sum_X d(X)=q(q+1),\qquad \sum_X d(X)(d(X)-1)=q(q+1).$$

Subtraktion gibt $\sum_X d(X)(d(X)-2)=0$. Da d gerade und nichtnegativ ist, sind alle Summanden nichtnegativ und nur für d=0 bzw. 2 null. Dies begründet exakt die beiden Verwendungen von Qvist ohne Segre oder eine koordinatisierte Ebene.

## 2. Die drei Lemmata (§2)

### 2.1 Lemma V (a), (b), (d)

V(a): Für C durch P an jedem seiner q anderen Punkte ein Büschel mit q-1 entsprechenden Berührern; keiner geht durch P, weil er sonst C zweimal schneidet. Die Berührpunkte sind verschieden und jeder Berührer ist dadurch eindeutig zuordenbar. Ergebnis exakt $q(q-1)$.

V(b): C und C' treffen sich in P,w. Jeder der q-1 Punkte Y von C außerhalb dieser beiden besitzt mit F2 genau einen Kreis D im Berührbüschel von C, der C' berührt. D ist nicht C, weil C und C' sich zweimal treffen; D geht nicht durch P. Kein gemeinsamer Berührer aus E kann bei w berühren: enthielte er w, müsste er beide dort berühren, und die Äquivalenzrelation F1 am Punkt w würde C,C' in dasselbe Büschel legen. Das widerspricht ihrem zweiten Schnittpunkt P. Jeder gemeinsame Berührer stammt damit aus genau einem der q-1 Y. Ergebnis exakt q-1.

V(d), besonders für den Mischterm: Für u außerhalb von g unterscheide strikt die beiden Fälle:

- u liegt auf C: Das Büschel in u enthält außer C genau q-1 Kreise. Alle sind tangential und gehen nicht durch P.
- u liegt nicht auf C: Genau q Punkte v von C sind nicht parallel zu u, darunter P. In jedem Büschel von C am jeweiligen v gibt es genau einen Kreis durch u. Dieser ist nicht C und berührt C in v. Verschiedene v geben verschiedene Kreise, sonst wäre es ein Kreis, der C zweimal trifft. Der Kreis für v=P gehört zu Z; kein anderer kann durch P gehen. Es bleiben genau q-1 Kreise aus E.

Der Betrag ist also unabhängig davon, ob u auf C liegt, und insbesondere unabhängig davon, ob C einer Tangente des Bogens oder einem anderen Kreis entspricht. Diese Gleichheit in beiden Fällen ist der Kern von Schritt 4.

### 2.2 Lemma V(c): vollständige Kontrolle der riskantesten Stelle

Drei verschiedene Kreise C1,C2,C3 durch P mit je zweitem Schnitt, aber ohne gemeinsamen zweiten Punkt: Sei w der zweite Schnittpunkt von C1,C2. V(b) gibt eine Menge S von exakt q-1 gemeinsamen Berührern außerhalb Z. Im Büschel b von C3 am Punkt P liegen C1,C2 nicht (beide schneiden C3 auch noch außerhalb P). Für jedes E in S gibt F2 einen eindeutigen D in b, der E berührt. Wenn zwei verschiedene E,E' dasselbe D hätten, wären C1,C2,D drei verschiedene gemeinsame Berührer durch P. Das ist durch den **rein feldfrei hergeleiteten** Satz F3 verboten. Also Injektion.

Der einzige ausgeschlossene Kandidat ist der Büschelkreis D_w durch w; F1 garantiert seine Existenz und Eindeutigkeit. Zunächst enthält kein E aus S den Punkt w, weil ansonsten C1 und C2 nach der Berührrelation an w im selben Büschel lägen. In der projektiven Vervollständigung der Ableitung bei P bilden die q affinen Punkte von E außerhalb g zusammen mit dem Fernpunkt der Erzeugerrichtung ein Oval: jede affine Kreisgerade durch P trifft E höchstens zweimal; jede Erzeugergerade trifft E einmal und enthält den hinzugefügten Fernpunkt; die Ferngerade enthält nur diesen Ovalpunkt. Folglich sind C1,C2 als Geraden zwei Oval-Tangenten durch den Außenpunkt w. Wäre D_w ebenfalls Berührer von E, wäre es eine dritte Tangente durch w, ausgeschlossen durch den Qvist-Nachweis. D_w ist anders als C1 und C2, weil jene nicht in b liegen.

Nun injektiv von q-1 Objekten in q-1 Objekte, also bijektiv. C3 ist nicht D_w (das wäre der verbotene gemeinsame zweite Punkt der drei Kreise). Also genau ein E in S berührt C3. Das dritte Moment ist damit abgesichert. **Keine der hier benutzten Inzidenzen ist eine vorausgesetzte Beziehung zweier Code-Schichten.** Der einzige globale Input ist die abstrakte Laguerre-Ebene; das Oval entsteht aus jedem fremden Kreis.

### 2.3 Lemma T

Durch P und jeden Punkt u aus K_O gibt es q Kreise. Die q-1 anderen Punkte u' bestimmen verschiedene davon (jeweils ein Tripel aus verschiedenen Erzeugern), weil anderenfalls vier Bogenpunkte auf einem Kreis lägen. Daher genau ein Kreis durch P,u ohne weiteren Punkt von K_O. T besteht also aus q verschiedenen Kreisen.

Aus der Transversalität und der Bogenvoraussetzung bildet K_O gemeinsam mit dem Fernpunkt V in der Ableitung ein Oval. Die q Kreise aus T sind genau die Tangenten an dessen affine Punkte; die Ferngerade ist die Tangente an V. **K2 (Präzisierung, §2 Z. 82):** Zwei parallele affine Tangenten würden sich in einem Fernpunkt W≠V treffen. Dort liegt außerdem die Ferngerade, eine dritte Tangente. (T kann nicht parallel zur Erzeugerrichtung sein, weil seine Elemente Kreisgeraden sind.) Qvist verbietet das. Drei affine Tangenten im selben affinen Punkt wären ebenfalls drei Tangenten an einen Außenpunkt; an einem Ovalpunkt gibt es nur die eindeutige eigene Tangente. Somit hat jedes Paar T-Kreise einen zweiten Schnitt und kein Tripel einen zweiten gemeinsamen Schnitt. Das rechtfertigt V(b)/(c) für sämtliche Paare/Tripel, nicht nur für eine Auswahl von T.

### 2.4 Lemma P: beide Sonderfälle der Paritätskopplung

Für C durch P sind $a_C=|C\cap K_O|$ und $b_C=|C\cap E|$ in {0,1,2}, der erste wegen Bogenvoraussetzung, der zweite weil E nicht durch P geht und zwei verschiedene Kreise höchstens zwei Schnittpunkte haben. C in T und C Berührer von E ist genau der Fall a=b=1. Daher zählt das Produkt a*b modulo 2 genau das gemeinsame Ereignis. Die Summe über C lässt sich unabhängig durch die markierten Punkte zählen.

Sei u beliebig in K_O. Der E-Punkt auf g ist nicht P und kann *nicht* in einem Kreis durch P auftreten; er trägt null bei. Unter den übrigen q Punkten v von E liegt genau einer auf dem Erzeuger von u. Ist er gleich u, sind die q Kreise durch P,u zulässig; ist er verschieden und parallel zu u, sind es null. Alle q-1 Punkte auf anderen Erzeugern ergeben genau einen Kreis durch P,u,v, da P,u,v in drei verschiedenen Erzeugern liegen. Daher ist der Beitrag für u exakt $q[u\in E]+(q-1)$, unabhängig von seiner Farbe oder einem algebraischen Label. Mit q Punkten von K_O insgesamt:

$$\sum_{C\in Z}a_Cb_C=qk(E)+q(q-1),\qquad t(E)\equiv k(E)\pmod2.$$

Diese Summe ist durch meinen Prüfer für alle betrachteten E und Ovale tatsächlich direkt ausgezählt worden; er prüft nicht bloß die Parität. Insbesondere gibt es keinen versteckten Summanden mit v auf g oder v verschieden-parallel zu u. 

## 3. Satz K: fünf Schritte

Sei $N=|\mathcal E|=q^2(q-1)$. Ich rechne die Momente mit Binomialkoeffizienten neu; alle Kreise aus E gehen definitionsgemäß nicht durch P.

### Schritt 1: Schnittmoment k

Ein Punkt u aus K_O liegt auf q² Kreisen, davon q durch P. Doppeltreffer zweier Punkte u,v liegen auf q Kreisen, davon genau einer durch P. Jeder Dreifachtreffer von drei Punkten in K_O bestimmt genau einen Kreis; dieser enthält P nicht, denn dann wären es vier Bogenpunkte auf demselben Kreis. Daher:

$$\sum k=N,\quad \sum\binom k2=\binom q2(q-1),\quad \sum\binom k3=\binom q3.$$

Weil k≤3 gilt, bekommt man aus den drei Summen in absteigender Reihenfolge

$$n_3=\binom q3,\quad n_2=\binom q2(q-1)-3\binom q3=\binom q2,$$
$$n_1=N-2n_2-3n_3=N/2,\quad n_0=q(q-1)(2q-1)/6.$$

Also ist die Zahl der ungeraden Einträge $n_1+n_3=q(q-1)(2q-1)/3$. Alle Divisionen ergeben ganze Zahlen bei ungeradem q. Die Voraussetzung k≤3 ist **wesentlich für diese Verteilung**, nicht für die ersten drei Momente an sich. Das erklärt den späteren Kontrolltest mit Parabeln, bei denen ein E den ganzen affinen Teil des Ovals trägt.

### Schritt 2: Schnittmoment t

Die q Elemente von T, ihre $\binom q2$ Paare und $\binom q3$ Tripel werden genau jeweils q(q-1), q-1 bzw. einmal von einem Kreis aus E gemeinsam berührt. Das sind V(a), V(b), V(c), wobei T(b) die notwendigen Voraussetzungen für alle Paare/Tripel sichert. Damit genau dieselben drei Momentwerte wie in Schritt 1, **zunächst ohne t≤3 anzunehmen**. Kein Zirkelschluss.

### Schritt 3: obere Schranke t≤3

Das verwendete Testpolynom (mit Paritätskorrektur) ist bei 0,1,2,3 genau null. Expansion ergibt

$$f(t)=[t\text{ ungerade}]-t(t-2)(2t-5)/3.$$

Für t≥4 ist der subtrahierte Betrag mindestens 8, während der erste Term höchstens eins ist. Somit ist f(t) strikt negativ. Lemma P liefert genau gleiche Anzahlen ungerader k- und t-Werte, die drei Momentwerte sind nach den Schritten 1 und 2 ebenfalls gleich. Daraus folgt unmittelbar $\sum f(t)=\sum f(k)=0$; explizit ist der Ausdruck aus Z. 120 null. Alle Summanden sind nichtpositiv, also sind sie einzeln null. Damit t≤3, und aus den gleichen Momenten folgt gleiche vollständige Verteilung. Der Schritt nutzt V(c) unverzichtbar; er nutzt weder ein polynomial-representiertes Oval noch die Existenz einer Desargues-Ebene.

### Schritt 4: exakt gemischtes Moment (wichtigster Zahlencheck)

$$\sum_{E\in\mathcal E}t(E)k(E)=\sum_{C\in T}\sum_{u\in K_O}|\{E\in\mathcal E:u\in E, E\text{ berührt }C\}|.$$

Diese Gleichheit ist schlicht die Aufteilung nach dem Tripel (E,C,u); Mehrfachtreffer werden auf beiden Seiten mit genau der gleichen Vielfachheit gezählt. V(d) gibt für **jedes** der q² Paare (C,u) exakt q-1. Daher

$$\sum tk=q^2(q-1)=N.$$

Insbesondere sind auch die q Paare (C,u) mit u dem jeweiligen Tangentialpunkt von C korrekt eingeschlossen; jedes ihrer Büschel enthält genau q-1 fremde Berührer. Für die q(q-1) übrigen Paare gilt der zweite Fall von V(d), ebenfalls q-1. Das getrennte Summenergebnis lautet $q(q-1)+q(q-1)^2=q^2(q-1)$, gerade kein Fehler um q oder q². Mit $\sum t=\sum k=N$ gilt $\mathbb E(tk)=1=\mathbb E(t)\mathbb E(k)$ bei Gleichverteilung auf E. Die Kovarianz ist tatsächlich null. Es wird keine statistische Unabhängigkeit behauptet oder verwendet.

### Schritt 5: Widerspruch

Aus $\sum s^2=\sum s+2\sum\binom s2$ für s=k,t folgt $\sum k^2=\sum t^2=N+q(q-1)^2$. Subtraktion von zweimal dem Kreuzmoment gibt

$$\sum(t-k)^2=2q(q-1)^2.$$

Aus gleicher Parität und k,t≤3 folgt punktweise $(t-k)^2\in\{0,4\}$. Jede Ungleichheit der Werte erzwingt mindestens einen Wert ≥2. Diese Ereignisse müssen nicht disjunkt sein; verwendet wird nur die obere Schranke durch ihre Summe. Jede der beiden Häufigkeiten ist $n_2+n_3=\binom{q+1}3$. Somit

$$2q(q-1)^2\le8\binom{q+1}3=\tfrac43 q(q-1)(q+1).$$

Für q≥3 ergibt Division durch $2q(q-1)>0$ die notwendige Bedingung $q\le5$. Für q=1 ist sie ohnehin erfüllt. Für q=7 ergibt die tatsächliche Quadratsumme 504, aber die Kapazität nur 448, also eine Differenz 56. Anders formuliert muss der gemischte Term um 28 größer sein als sein exakter Wert 294.

**Unabhängige Kontrolle der Mindest-Kreuzsumme:** Bei gleichen Rändern $n_j$ und gleicher Parität können gerade Werte 0/2 so gepaart werden, dass nie 2 und 2 aufeinander treffen, da $n_0\ge n_2$. Ungerade Werte sind 1+2x bzw. 1+2y mit x,y∈{0,1}. Der Gesamtbeitrag ist $n_1+n_3+4n_3+4\#(x=y=1)$, also mindestens $n_1+5n_3$; dieser Wert kann als reine Kopplung der Ränder erreicht werden, denn $n_1\ge n_3$. Die kleinste mögliche Kreuzsumme ist deshalb genau

$$n_1+5n_3=\tfrac{q(q-1)(4q-5)}3,$$
$$\text{Differenz zu N}=\tfrac{q(q-1)(q-5)}3.$$

Das ist dieselbe Schlussbilanz, unmittelbar am Mischmoment nachgerechnet. q=5 ist exakt der Gleichheitsrand, q=3 ist kompatibel. Die Zahlen 294/322 bei q=7 und 1210/1430 bei q=11 sind richtig. Beim Gleichheitsrand q=5 sind die hohen Trefferintervalle disjunkt, daher gilt auch die im Manuskript angegebene Paarung 3↔1, 2↔0 für die hohen Werte.

### Kreuzregel

Der Übergang von der abstrakten Laguerre-Ebene zur Darstellung im Zweierschnitt ist korrekt. Die Menge T wird durch Übereinstimmung an genau einem weiteren Punkt mit K_O definiert; die Menge der Berührer von E ist über den zweiten Fixpunkt genau dieselbe entsprechende Ein-Treffer-Inzidenz auf dem gemeinsamen Zweierschnitt. Da K,E in der fixierten Spalte s verschieden sind und in g ebenfalls verschieden sind, sind die übrigen gemeinsamen Koordinaten genau die k-Treffer. Das Lemma liefert somit die behaupteten Schranken, Parität, Randmomente und Kovarianz für dieselben Punkte des gemeinsamen Schnitts. Keine Desargues-Aussage der Zweiertreffer-Ebene ist für diesen Schluss nötig.

## 4. Folgerungen und Geltungsbereich (§4)

1. Satz K schließt den vollständigen Bogen unbedingterweise für jede ungerade Ordnung q≥7 aus. Insbesondere gilt dies für q=11 und für ungerade Nichtprimzahlordnungen, soweit Laguerre-Ebenen dieser Ordnung existieren. Nicht bewiesen ist eine Klassifikation aller Laguerre-Ebenen; die Existenz einer Ebene ohne diesen Bogen bleibt möglich.
2. Der oben geprüfte Außenwort-Übergang schließt für ungerades q≥7 das OA der Stärke 4 und Länge q+2 aus; äquivalent den allgemeinen MDS-Code der Parameter $(q+2,q^4,q-1)_q$. Für q=5 ist die Nichtexistenz eines solchen **Codes** ein eigenständiges bekanntes Resultat. Als unabhängige Literaturstütze habe ich Kokkala–Krotov–Östergård, [On the Classification of MDS Codes, arXiv:1411.5822, Corollary III.8](https://arxiv.org/pdf/1411.5822), S. 6, im Original gelesen: Für q=5,7 und k≥2, Mindestdistanz d≥3, können MDS-Codes nur bis Länge q+1 existieren. Die Parameter (7,5^4,4)_5 sind abgedeckt. Hierdurch braucht man sich für den q=5-**Code** nicht auf das im aktuellen Bericht nur indirekt zitierte ältere Resultat zu verlassen. Satz K selbst sagt weiterhin nur q≤5 für einen Bogen.
3. **K3 (Präzisierung zur Reichweite, Z. 159):** Die Längenschranke für höhere Stärke übernimmt die Bedingung ungerades q≥5 und t≥4; sie gilt nicht für q=3. In einem Index-1-OA der Stärke t mit k≥q+t-2 Spalten fixiere t-4 beliebige Spalten auf beliebige Werte. Jede Kombination der vier Werte in einer beliebigen verbleibenden Viererspaltenmenge hat exakt einen Zeugen. Es verbleibt ein Index-1-OA der Stärke 4 und Länge k−(t−4)≥q+2. Löscht man überschüssige Spalten, bleibt ein verbotenes OA bei q+2. Daher k≤q+t−3. Für t=4 gibt das exakt k≤q+1. Für t>4 ist das eine Verbesserung der Bush-Schranke, **noch nicht** im Allgemeinen die volle MDS-Vermutung k≤q+1.
4. Jede CA der Stärke t benötigt mindestens q^t Zeilen; Gleichheit würde jede t-Projektion zu einer Bijektion machen, also ein Index-1-OA ergeben. Bei k≥q+t−2 ist das nach Punkt 3 ausgeschlossen. Somit $CAN(t,k,q)\ge q^t+1$ für die genannten ungeraden Ordnungen. Der Schluss gilt für beliebige Arrays, nicht nur lineare. Die Zahl CAN(4,13,11)≥14642 ist rechnerisch korrekt (11^4+1). Das ist kein Vergleich mit stärkeren bereits bestehenden CA-Untergrenzen.

### Gesamturteil zur Strukturabhängigkeit

Im Kern von Satz K genügen die OA-Inzidenzaxiome, Endlichkeit, ungerades q, F1–F3 (im Bericht bzw. hier daraus rückgewonnen) und die elementare Tangentenzählung eines Ovals. Weder die Miquel-Eigenschaft noch das Desargues-Axiom, noch eine projektive Einbettung in einen Vektorraum über einem Körper werden benutzt. Die Körpermodelle unten dienen ausschließlich als Kontrolle. Der externe q=5-Fall für §4 ist explizit separat. Ich finde keinen echten Fehler, der die Abbruchregel auslöst.

## 5. Eigene Rechenkontrolle

Der folgende unabhängig geschriebene Prüfer benutzt nur die Python-Standardbibliothek und Wort-Inzidenzen, keine Programme des Pakets. Erzeugung für q=5,7: alle affinen Auswertungen von ax²+bx+c, plus Symbol a im Unendlichen. Der Prüfer testet zuerst die Index-1-Eigenschaft (sämtliche Dreierprojektionen) und alle Paar-Schnittschranken. Kreis- und Punktmengen werden anschließend als Bitmengen gespeichert. Für alle Punkte werden die Büschel rekonstruiert, alle F2-Zellen, alle F3-Paare inkl. der direkten ersten/zweiten Momente geprüft, und V(a–d) vollständig nachgerechnet. Bei q=5 und 7 dient bei festem P im Unendlichen (a=0) der affine Teil **jeder** Parabel mit nichtverschwindendem quadratischem Koeffizienten als Oval-Kontrolle. Das ist kein Bogen der Laguerre-Ebene, weil die Parabel selbst ein Kreis ist. Daher darf dort der Schritt t,k≤3 nicht gelten. Der Prüfer ermittelt wirklich das gemeinsame Produktmoment, alle Binomialmomente, jede Parität und die gesamte Summe $\sum a_C b_C$ pro E.

Für q=3 prüft er sämtliche 15 Schichten des vollständigen Codes $\sum_i x_i=0$ der Länge 5, je 54 Außenwörter und vier mögliche Fixpunkte; insgesamt 3240 Fälle mit der Bogenvoraussetzung. Dort prüft er zusätzlich den vollständigen Schritt 3 und das Quadratmoment aus Schritt 5. Für die allgemeine arithmetische Schlussbilanz sind die expliziten q-Werte unten separat gerechnet. 

### 5.1 Resultate (nachgerechnet)

| q | Punkte geprüft | F2-Büschelzellen | F3-Kreispaarfälle | V(b)-Paare | V(c)-Tripel | V(d)-Kreis/Punkt-Paare |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 30 | 15.000 | 148.500 | 7.500 | 30.000 | 18.750 |
| 7 | 56 | 115.248 | 2.411.976 | 57.624 | 576.240 | 134.456 |

Zusätzlich exakt die R3-Summe in 3.000 bzw. 16.464 Fällen und die R4-Momente in 9.000 bzw. 82.320 Fällen geprüft. Alle Assertions halten. Der q=3-Code liefert in sämtlichen 3240 Fällen dieselbe gemeinsame Verteilung des Berichts: (0,0):2, (0,2):3, (2,0):3, (1,1):9, (3,3):1. Kreuzmoment 18, Quadratsumme 24, drei Binomialmomente 18,6,1.

| q | N = exakte Kreuzsumme | Minimum aus den Randverteilungen | Differenz | 
|---:|---:|---:|---:|
| 3 | 18 | 14 | −4 |
| 5 | 100 | 100 | 0 |
| 7 | 294 | 322 | 28 |
| 9 | 648 | 744 | 96 |
| 11 | 1210 | 1430 | 220 |
| 13 | 2028 | 2444 | 416 |

In den **Kontrollmodellen**, in denen kein echter Laguerre-Bogen vorliegt, erreicht bei q=5/7 genau ein E das Paar (q,q). Dennoch stimmen die ersten drei Momente von k und t sowie Kovarianz und Parität exakt. Das bestätigt die korrekte Trennung zwischen allgemeiner lokaler Struktur und der zusätzlichen globalen Bogenbedingung. Es ist kein Gegenbeispiel zur Schlussschranke für Bögen. Laufzeit des unabhängigen vollständigen Programms: 3,622 s; Fehlercode 0.

## Teil 2 · Was sich ergibt (vermutet, keine neuen Beweise)

1. Die Gleichheitsverteilung bei q=5 ist so starr, dass ein zusätzliches gemischtes Moment möglicherweise eine rein kombinatorische Erledigung auch der Bogenfrage bei q=5 ermöglicht. Der vorhandene Satz schließt schon ohne diesen Schritt alle größeren ungeraden Ordnungen aus.
2. Für den eigentlichen MDS-Forschungsstrang scheint die beste nächste Frage, ob man die Längenschranke bei Stärke fünf ohne den Verlust einer Spalte durch Verkürzen erhält; die bloße Anwendung von Satz K liefert dafür derzeit q+2 statt q+1. Das wäre ein anderer Ausgangspunkt als die inzwischen unnötige Suche nach desarguesschen Schnitten in Dimension vier.
3. Die beiden Eins-Zählungen (ungerades Büschel, Zwei-Tangenten-Eigenschaft) sind genau die Stellen, an denen gerades q strukturell anders ist. Es erscheint sinnvoller, dort die veränderten Inzidenzverteilungen gezielt zu untersuchen, statt nur das ungerade Kreuzmoment formal umzuschreiben.

## Anhang · Ausführbarer Prüfer

Als `check.py` speichern und mit `python3 check.py` ausführen. Nur Standardbibliothek.

```python
from itertools import product, combinations
from collections import Counter
from math import comb
from functools import reduce
from operator import or_

def bits(mask):
    while mask:
        l=mask&-mask
        yield l.bit_length()-1
        mask-=l

def mask(indices):
    return reduce(or_, (1<<i for i in indices), 0)

class Plane:
    def __init__(self,q,rows):
        self.q=q; self.rows=rows
        self.points=[mask(j*q+r[j] for j in range(q+1)) for r in rows]
        self.all=(1<<len(rows))-1
        self.touch=[mask(j for j,B in enumerate(self.points) if i!=j and (A&B).bit_count()==1) for i,A in enumerate(self.points)]
        self.inc=[mask(i for i,A in enumerate(self.points) if A>>u&1) for u in range(q*(q+1))]
        assert len(rows)==len(set(rows))==q**3
        assert all((A&B).bit_count()<=2 for A,B in combinations(self.points,2))
        for cols in combinations(range(q+1),3):
            assert len({tuple(r[j] for j in cols) for r in rows})==q**3

    def local(self,P):
        q=self.q; g=P//q; Z=self.inc[P]; ES=self.all^Z
        z=list(bits(Z)); e=list(bits(ES)); assert len(z)==q*q and len(e)==q*q*(q-1)
        pencils={(self.touch[c]|(1<<c))&Z for c in z}
        assert len(pencils)==q and sum(p.bit_count() for p in pencils)==q*q and reduce(or_,pencils)==Z
        for pencil in pencils:
            assert pencil.bit_count()==q
            assert all((pencil&self.inc[u]).bit_count()==1 for u in range(q*(q+1)) if u//q!=g)
            for c in bits(pencil): assert (self.touch[c]|(1<<c))&Z==pencil
            for E in e: assert (self.touch[E]&pencil).bit_count()==1
        counts=Counter(F1=len(pencils),F2=len(pencils)*len(e))
        for E,F in combinations(e,2):
            m=(self.touch[E]&self.touch[F]&Z).bit_count()
            same=self.rows[E][g]==self.rows[F][g]
            meet=(self.points[E]&self.points[F]).bit_count()
            if same: assert m==meet-1
            else: assert m<=2 and m%2==meet%2
            counts['F3']+=1
        # Independently add the rule-(3)/(4) moments within each parallel slice.
        groups={a:[E for E in e if self.rows[E][g]==a] for a in range(q) if a!=P%q}
        for a,L in groups.items():
            for E in L:
                h=[(self.touch[E]&self.touch[F]&Z).bit_count() for F in L if E!=F]
                assert sum(h)==q*(q-1)
                counts['R3sum']+=1
                for b,M in groups.items():
                    if a==b: continue
                    h=[(self.touch[E]&self.touch[F]&Z).bit_count() for F in M]
                    assert (sum(h),sum(v*v for v in h),sum(v%2 for v in h))==(q*q,2*q*q-q,q)
                    counts['R4moments']+=1
        for c in z:
            B=self.touch[c]&ES
            assert B.bit_count()==q*(q-1)
            counts['Va']+=1
            for u in range(q*(q+1)):
                if u//q!=g:
                    assert (B&self.inc[u]).bit_count()==q-1
                    counts['Vd']+=1
        for c,d in combinations(z,2):
            if (self.points[c]&self.points[d]).bit_count()==2:
                assert (self.touch[c]&self.touch[d]&ES).bit_count()==q-1
                counts['Vb']+=1
        for c,d,f in combinations(z,3):
            A,B,C=[self.points[i] for i in (c,d,f)]
            if all((U&V).bit_count()==2 for U,V in ((A,B),(A,C),(B,C))) and (A&B&C).bit_count()==1:
                assert (self.touch[c]&self.touch[d]&self.touch[f]&ES).bit_count()==1
                counts['Vc']+=1
        return counts

    def oval(self,P,K,require_arc):
        q=self.q; Z=self.inc[P]; ES=self.all^Z; KO=K^(1<<P)
        assert K>>P&1 and K.bit_count()==q+1
        assert all((self.points[c]&KO).bit_count()<=2 for c in bits(Z))
        T=mask(c for c in bits(Z) if (self.points[c]&KO).bit_count()==1)
        assert T.bit_count()==q
        assert all((T&self.inc[u]).bit_count()==1 for u in bits(KO))
        assert all((self.points[c]&self.points[d]).bit_count()==2 for c,d in combinations(bits(T),2))
        assert all((self.points[c]&self.points[d]&self.points[f]).bit_count()==1 for c,d,f in combinations(bits(T),3))
        kt=[((self.points[E]&KO).bit_count(),(self.touch[E]&T).bit_count()) for E in bits(ES)]
        assert all(k%2==t%2 for k,t in kt)
        a=[(self.points[c]&KO).bit_count() for c in bits(Z)]
        for E,(k,t) in zip(bits(ES),kt):
            mixed=sum(v*(self.points[c]&self.points[E]).bit_count() for c,v in zip(bits(Z),a))
            assert mixed==q*k+q*(q-1) and mixed%2==t%2
        assert all(sum(comb(p[i],j) for p in kt)==v for i in (0,1) for j,v in enumerate((0,q*q*(q-1),comb(q,2)*(q-1),comb(q,3))) if j)
        assert sum(k*t for k,t in kt)==q*q*(q-1)
        assert sum((k-t)**2 for k,t in kt)==2*q*(q-1)**2
        if require_arc:
            assert max(max(k,t) for k,t in kt)<=3
            assert sum(k!=t for k,t in kt)<=2*comb(q+1,3)
            assert sum((t%2)-t+2*comb(t,2)-4*comb(t,3) for k,t in kt)==0
        return Counter(kt)

def mk(q):
    return Plane(q,[tuple((a*x*x+b*x+c)%q for x in range(q))+(a,) for a,b,c in product(range(q),repeat=3)])

for q in (5,7):
    pl=mk(q); counts=Counter()
    for P in range(q*(q+1)): counts.update(pl.local(P))
    print('q=',q,'all points',q*(q+1),dict(sorted(counts.items())))
    P=q*q # infinity, leading coefficient 0
    dist=Counter(); n=0
    for a,b,c in product(range(q),repeat=3):
        if a==0: continue
        K=(1<<P)|mask(x*q+(a*x*x+b*x+c)%q for x in range(q))
        d=pl.oval(P,K,False)
        assert d[(q,q)]==1
        if not n: dist=d
        else: assert d==dist
        n+=1
    print('  parabolic controls',n,'distribution',sorted(dist.items()))
    print('  moment triples',tuple(sum(v*comb(k,j) for (k,t),v in dist.items()) for j in (1,2,3)),tuple(sum(v*comb(t,j) for (k,t),v in dist.items()) for j in (1,2,3)))
    print('  cross',sum(k*t*v for (k,t),v in dist.items()),'var',sum((k-t)**2*v for (k,t),v in dist.items()))

q=3; code=[r for r in product(range(q),repeat=5) if sum(r)%q==0]; tests=0; d0=None
for s in range(5):
    cols=[j for j in range(5) if j!=s]
    for b in range(q):
        pl=Plane(q,[tuple(r[j] for j in cols) for r in code if r[s]==b])
        for r in code:
            if r[s]==b: continue
            K=mask(i*q+r[j] for i,j in enumerate(cols))
            for P in bits(K):
                d=pl.oval(P,K,True)
                if d0 is None: d0=d
                else: assert d==d0
                tests+=1
print('q=3 full code',tests,'distribution',sorted(d0.items()))
print('  moments',tuple(sum(v*comb(k,j) for (k,t),v in d0.items()) for j in (1,2,3)))
print('  cross',sum(k*t*v for (k,t),v in d0.items()),'var',sum((k-t)**2*v for (k,t),v in d0.items()))
for q in (3,5,7,9,11,13,99):
    N=q*q*(q-1); n3=comb(q,3); n2=comb(q,2); n1=N//2; n0=N-n1-n2-n3
    assert sum(j*v for j,v in enumerate((n0,n1,n2,n3)))==N
    assert n0>=n2 and n1>=n3
    lower=n1+5*n3 # optimal antidiagonal matching separately within each parity
    assert lower-N==q*(q-1)*(q-5)//3
    print('q=',q,'n=',(n0,n1,n2,n3),'cross required',N,'minimum',lower,'gap',lower-N)

```

### Referenzausgabe des eigenen Laufs

```text
q= 5 all points 30 {'F1': 150, 'F2': 15000, 'F3': 148500, 'R3sum': 3000, 'R4moments': 9000, 'Va': 750, 'Vb': 7500, 'Vc': 30000, 'Vd': 18750}
  parabolic controls 100 distribution [((0, 0), 14), ((0, 2), 20), ((1, 1), 35), ((2, 0), 20), ((2, 2), 10), ((5, 5), 1)]
  moment triples (100, 40, 10) (100, 40, 10)
  cross 100 var 160
q= 7 all points 56 {'F1': 392, 'F2': 115248, 'F3': 2411976, 'R3sum': 16464, 'R4moments': 82320, 'Va': 2744, 'Vb': 57624, 'Vc': 576240, 'Vd': 134456}
  parabolic controls 294 distribution [((0, 0), 48), ((0, 2), 63), ((1, 1), 77), ((2, 0), 63), ((2, 2), 42), ((7, 7), 1)]
  moment triples (294, 126, 35) (294, 126, 35)
  cross 294 var 504
q=3 full code 3240 distribution [((0, 0), 2), ((0, 2), 3), ((1, 1), 9), ((2, 0), 3), ((3, 3), 1)]
  moments (18, 6, 1)
  cross 18 var 24
q= 3 n= (5, 9, 3, 1) cross required 18 minimum 14 gap -4
q= 5 n= (30, 50, 10, 10) cross required 100 minimum 100 gap 0
q= 7 n= (91, 147, 21, 35) cross required 294 minimum 322 gap 28
q= 9 n= (204, 324, 36, 84) cross required 648 minimum 744 gap 96
q= 11 n= (385, 605, 55, 165) cross required 1210 minimum 1430 gap 220
q= 13 n= (650, 1014, 78, 286) cross required 2028 minimum 2444 gap 416
q= 99 n= (318549, 480249, 4851, 156849) cross required 960498 minimum 1264494 gap 303996

```
