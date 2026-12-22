# Teil 1 · Urteil

**K′, K″, Lemma NC und Satz S5 tragen vollständig.** Der Fehlerterm $q(q-1)(q-5)/72$ ist korrekt, die Schwelle q≥15 ist korrekt, und der Schubfachschluss hat keine weitere versteckte Voraussetzung. Der Ausschluss eines OA der Stärke 5 bleibt **bedingt** auf die Ergänzbarkeit dreier Fastebenen eines Dreierschnitts. Satz S5 selbst beweist unbedingt, unter Annahme eines hypothetischen Codes, dass nicht alle drei Fastebenen ergänzbar sein können. Insbesondere ist Stärke 5 damit noch nicht allgemein gelöst.

Die Zahlen für q=11 und 13 stimmen. Mehr noch: Mein eigener exakter Prüfer liefert für beide Ordnungen **ganzzahlige gemeinsame Verteilungen**, die sämtliche in K′ verwendeten Momentbedingungen und die ganzzahlige Vierpunkt-Obergrenze erfüllen. Das sind keine Geometrien, aber sie zeigen, dass auch das Ausnutzen der Ganzzahligkeit dieser Momentbilanz die zwei Fälle nicht schließt.

| Gegenstand | Urteil | Stelle / Belegart |
|---|---|---|
| Rahmen und Charakterisierung der Ergänzung | trägt | §1, Z. 38–50; hergeleitet |
| Z2(a,b,c): genau zwei Zerlegungen bei vorhandener Ergänzung | trägt | §2, Z. 54–60; hergeleitet |
| K′: T und P unter der abgeschwächten Voraussetzung (i) | trägt mit Präzisierung K1 | §3, Z. 84–90; Eingänge von Nr. 357 geprüft |
| K′: Momente und Verteilungsbilanz | trägt | §3, Z. 92–115; hergeleitet und gerechnet |
| K′: Zertifikat (3), Fehlerterm /72 | trägt | §3, Z. 117–130; alle Paritätsfälle geprüft |
| Schärfe des Momenten-LP | trägt; explizite rationale Zeugen | §3, Z. 131; nachgerechnet, siehe unten |
| K″: Vierpunkt-Obergrenze und Schwelle q≤13 | trägt | §3, Z. 133–140; hergeleitet, nachgerechnet |
| NC: Identifikation der Zusatzklassen und Transversale | trägt | §4, Z. 144–160; hergeleitet; q=3-Kontrolle |
| S5: Schubfach | trägt | §5, Z. 166–170; hergeleitet |
| S5, Folgerungen 1–3, höhere Stärke | trägt | §5, Z. 174–176; hergeleitet |
| S5, Folgerung 4: vollständige q-Bögen | trägt mit Präzisierung K2 | §5, Z. 177; gemeinsame projektive Ebene expliziert |
| Lemma Λ als Ansatz zu (E) | trägt | §6.4; hergeleitet, knapp zusätzlich geprüft |
| (E) für q≥11 | offen | in der Quelle ausdrücklich offen; kein Eingang aus S5 |

**Quelle:** [STAERKE5_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_FABLE.md), main, gelesener Blob `2c27b493abd11d0b3dcc81288eeb3f8c329c90e0`. Grundlage [T4_X_EBENE_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/T4_X_EBENE_FABLE.md) §§1–3 (Nr. 357) und [meine frühere Gegenlese](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/T4_GEGENLESE_SATZ_K_DOT.md). Die Zeilenangaben sind die Quellzeilen des beauftragten Markdown-Dokuments. Repo nur gelesen. Keine neue Lean-Formalisierung, kein neuer Satz zur Ergänzbarkeit behauptet. Literaturklassifikationen in §6 sind nicht erneut vollständig geprüft; sie sind für K′/NC/S5 nicht tragend.

## 1. Rahmen und Z2: Die Klassenfrage ist bereits unter einer Ergänzung entschieden

Ein Index-1-OA der Stärke s entspricht einer Wortmenge, in der zwei verschiedene Wörter an höchstens s−1 Spalten übereinstimmen und jede s-Projektion bijektiv ist. Das Fixieren von r Werten und Weglassen dieser Spalten ergibt ein Index-1-OA von Stärke s−r auf den verbleibenden Spalten. Folglich sind die drei Rahmenobjekte D_X, N(X,Y), Z(X,Y,W) exakt die behaupteten OAs (Stärken 4,3,2; Spaltenzahlen q+1,q,q−1). Es ist hilfreich, in den Zwischenräumen die Wörter mit ihren fixierten Werten weiterhin als dieselben benannten Objekte zu behandeln; die Schnittnotation N_P∩N_P' ist dann unmissverständlich.

**Ergänzung:** Jede q-wertige Zusatzspalte mit Stärke 3 verbietet eine gemeinsame neue Farbe für zwei Kreise, die mindestens zwei alte Punkte gemeinsam haben. Umgekehrt gewährleistet jede Zerlegung in q Klassen von q² Kreisen mit je höchstens einem alten Schnittpunkt zwischen verschiedenen Kreisen einer Klasse, dass jede Projektion auf die neue Spalte und zwei alte Spalten injektiv ist. Weil Zahl der Zeilen und Tupel beide q³ sind, ist sie bijektiv. Damit stimmt die Äquivalenz in §1.

Für Z2, bei festem Punkt P' in einer bereits ergänzten Fastebene, fixiert man P' in der neuen OA der Stärke 3. Es bleiben q² Kreise. In jeder ω-Faser liegen genau q Kreise, jede ursprüngliche weitere Koordinate ist darin bijektiv: das sind gerade die Inzidenzzahlen von je P', einem ω-Punkt und einem ursprünglichen Punkt. Ein Berührbüschel hat ebenfalls q Kreise, die durch P' gehen, außerhalb von P' aber keinen Schnittpunkt in der ergänzten Ebene besitzen (F1). Es überdeckt die q Punkte jedes anderen Erzeugers genau einmal, also insbesondere die zusätzliche ω-Spalte. ω-Faser und Büschel treffen sich deshalb in genau einem Kreis. Beide Partitionen sind verschieden für q≥3.

Zwei Kreise aus Z sind unverbunden (auf den alten Spalten außer P' kein gemeinsamer Punkt), genau wenn entweder ihre ω-Werte gleich sind oder sie sich in der ergänzten Ebene nur in P' berühren. Die zwei Möglichkeiten schließen sich für verschiedene Kreise aus. Wähle nun in einer q-elementigen Menge paarweise unverbundener Kreise zwei verschiedene x,y. Wenn diese in derselben ω-Faser liegen, dürfen andere Kreise der Menge nicht außerhalb der Faser liegen: sie müssten sonst zum Büschel von x und zum Büschel von y zugleich gehören, die disjunkt sind. Analog für Wahl im selben Büschel. q Elemente schöpfen die jeweilige Klasse genau aus. Eine Partition in q solche Mengen kann keine ω-Faser mit einem Büschel mischen, weil sich diese in einem Kreis treffen. **Genau zwei Partitionen** sind daher möglich, keine dritte, unabhängig von eventuellen weiteren Ergänzungen von N. Weder Brucks Einbettungssatz noch die Eindeutigkeit einer globalen Ergänzung wird verwendet. Die Voraussetzung einer vorhandenen Ergänzung ist in Z2 ausdrücklich genannt und im Schubfach später gegeben.

## 2. Satz K′ im Einzelnen

Schreibweise wie in der Quelle, $N=q^2(q-1)=|\mathcal E|$, $K_O=K\setminus\{P\}$, $k(E)=|E\cap K_O|$ und $t(E)$ Anzahl der Tangenten aus T, die E berühren. Die Transversale hat q+1 Punkte; P liegt auf genau einem Erzeuger. Die Struktur der Laguerre-Ebene sowie F1–F3, V(a)–(d), Qvist usw. wurden bereits in der Gegenlese zu Nr. 357 feldfrei geprüft.

### 2.1 Die beiden schwächeren Bogenannahmen reichen wirklich

**K1 (Präzisierung):** Das alte Lemma T war im Wortlaut für einen vollständigen Bogen formuliert. Es muss hier nicht mit einer falschen Voraussetzung übernommen werden, sondern **sein Beweis** gilt unter (i), wie der Bericht zutreffend sagt. Dasselbe gilt für P. Das ist keine Lücke:

- Durch P,u gehen q Kreise, und die q−1 weiteren Elemente u' von K_O bestimmen verschiedene Kreise. Andernfalls enthielte ein Kreis durch P vier Punkte von K und verletzte (i). Es bleibt genau eine Tangente durch u.
- In der Ableitung bei P sind die q Elemente von K_O zusammen mit dem Fernpunkt V ein Oval: jede Kreisgerade hat höchstens zwei dieser affinen Punkte durch (i), jede Erzeugergerade genau einen affinen Punkt plus V, die Ferngerade nur V. Qvist liefert den Paar-/Tripelbefund für die Tangenten (bei Parallelität zweier Tangenten käme am Fernpunkt die Ferngerade als dritte hinzu).
- Für C durch P gelten $a_C=|C\cap K_O|\le2$ ausschließlich aus (i). Für E ohne P gilt $b_C=|C\cap E|\le2$ durch die axiomatische Paar-Schnittschranke verschiedener Kreise, **nicht** weil E ein Bogen wäre. Daher $a_Cb_C$ modulo 2 gleich dem Ereignis C∈T und Berührung von E. Der Beweis von P über alle $(u,v)$ lautet unverändert: die E-Punkte auf dem Erzeuger von P tragen null bei, für u∈K_O gibt der gleichgerichtete E-Punkt q Kreise bei Gleichheit bzw. null sonst, und die q−1 anderen liefern je einen. Somit $$\sum_{C\in\mathcal Z} a_Cb_C=qk(E)+q(q-1)$$ und $t(E)\equiv k(E)\pmod2$.

Damit bleiben T und P gültig, auch wenn E vier Punkte von K enthält. V(a), (b), (c), (d) hängen überhaupt nicht von K ab. Die frühere Antiregularitätsprüfung von V(c) bleibt also in derselben Form gültig. **(ii)** wird erst gebraucht, um k≤4 zu sichern und damit die Vierpunktzahl über die ersten Momente und das Zertifikat zu kontrollieren.

### 2.2 Beide Tripelmoment-Rechnungen und die Vierpunktverteilung

In der Schicht E ohne P liegen je einzelner, doppelter und dreifacher Treffer von K_O auf q²−q, q−1 bzw. einem Kreis. Der letzte enthält P nicht wegen (i); (ii) ist dafür noch nicht erforderlich. Alle Paare bzw. Tripel von T erfüllen die Voraussetzungen von V(b)/(c), folglich haben t und k dieselben ersten drei Binomialmomente:

$$ M_1=N,\quad M_2=\binom q2(q-1),\quad M_3=\binom q3.$$

Weil k≤4 und jeder Vierpunktkreis P vermeidet, ist $x=n_4$. Von oben rückwärts gerechnet:

$$n_3=M_3-4x=\binom q3-4x,$$
$$n_2=M_2-3n_3-6x=\binom q2+6x,$$
$$n_1=M_1-2n_2-3n_3-4x=N/2-4x,$$
$$n_0=N-n_1-n_2-n_3-n_4=q(q-1)(2q-1)/6+x.$$

Das bisherige (x=0) Randgesetz passt exakt. Auch hier liegen keine negativen oder überlappenden Summanden in der Ableitung, solange die tatsächlichen n_j existieren. t ist noch nicht nach oben auf 4 beschränkt; der Schluss benötigt nur t∈ℕ und dieselbe Parität wie k.

### 2.3 Bilanzgleichungen (1) und (2)

$g(t)=t-2\binom t2+4\binom t3-[t\text{ ungerade}]$ hat auf 0,1,2,3 den Wert null, bei 4 den Wert 8. Expansion ergibt $g(t)=t(t-2)(2t-5)/3-[t\text{ ungerade}]$, für t≥4 strikt positiv. Für k sind nur Werte 0..4 erlaubt, also $\sum g(k)=8n_4=8x$. Die drei Binomialmomente von t und k stimmen überein, genauso die Summe der Paritätsanzeigen punktweise durch P. Deshalb ist (1) exakt, ohne t≤4 zu unterstellen.

Das gemischte Moment hängt ebenfalls nur von T und K_O, nicht vom Vorhandensein vierfacher Treffern ab. V(d) aus Nr. 357 zählt für jedes (C,u)∈T×K_O genau q−1 Kreise aus E, die C berühren und u enthalten, auch wenn u der Tangentialpunkt von C ist. Es wird jedes Tripel (C,u,E) genau einmal gezählt. Somit $\sum tk=q^2(q-1)$. Weil $\sum k^2=\sum t^2=N+2M_2$, ergibt Subtraktion von zweimal dem Kreuzterm

$$\sum(t-k)^2=4M_2=2q(q-1)^2.$$

Dies ist genau (2), unabhängig von x. Das frühere Resultat bleibt in seiner ganzen Präzision erhalten.

### 2.4 Das Zertifikat (3): algebraisch und endlich geprüft

$a=(0,0,4,4,16)$ und $b(t)=4h(t)+3g(t)$ mit $h(t)=\binom t2-2\binom t3$. Somit

$$b(t)=3t-2\binom t2+4\binom t3-3[t\text{ ungerade}]=\frac{t(2t^2-9t+16)}3-3[t\text{ ungerade}].$$

Für t=0,1,2,3 ist b=0,0,4,4. Expliziter kleiner Check, dargestellt ist jeweils der Abstand $a(k)+b(t)-(t-k)^2$:

| t | zulässige k | Abstände in derselben Reihenfolge |
|---:|---|---|
| 0 | 0,2,4 | 0,0,0 |
| 1 | 1,3 | 0,0 |
| 2 | 0,2,4 | 0,8,16 |
| 3 | 1,3 | 0,8 |

Für gerades t≥4 sind k∈{0,2,4}; in allen drei Fällen ist $(t-k)^2-a(k)\le t^2$. Tatsächlich ergeben sich t², t²−4t, t²−8t. Ferner

$$b(t)-t^2=\frac23 t(t-2)(t-4)\ge0.$$

Für ungerades t≥5 sind k=1,3; Maximum der beiden reduzierten Quadrate $(t-1)^2$ (beim zweiten $(t-3)^2-4$). Ferner

$$b(t)-(t-1)^2=\frac23(t-1)(t-2)(t-3)\ge0.$$

Damit gilt (3) für **alle** t≥0, weit über den tatsächlichen Bereich t≤q hinaus. Die Paritätsannahme ist substanziell: k=0,t=1 wäre ein Gegenbeispiel. Mein eigener Prüfer hat sämtliche 7.503 Paritätszellen mit 0≤t≤3000 kontrolliert und bewusst diese Negativkontrolle mit ungleicher Parität eingebaut. Die Polynomausdrücke stimmen exakt.

### 2.5 Schluss: /72, nicht /48 oder /36

$$\sum h(t)=M_2-2M_3=\frac{q(q-1)(q+1)}6=\binom{q+1}3.$$

Mit (1) ergibt sich $\sum b(t)=4\binom{q+1}3+24x$. Weiter

$$\sum a(k)=4(n_2+n_3)+16n_4=4\left(\binom q2+\binom q3+2x\right)+16x=4\binom{q+1}3+24x.$$

Einsetzen in (2), (3):

$$2q(q-1)^2\le8\binom{q+1}3+48x.$$

Die Differenz der x-freien Terme ist $\frac23 q(q-1)(q-5)$. Division durch 48 ergibt genau $x\ge q(q-1)(q-5)/72$. Für q=3 ist die Schranke trivial (negativ), für q=5 Null, ab q=7 positiv. Bei x=0 folgt derselbe Ausschluss wie in Satz K (ab ungeradem q≥7). Kein Rundungsfehler.

### 2.6 Schärfe der verwendeten Momentbedingungen: exakt, nicht nur numerischer LP-Lauf

Zur Gegenprüfung der LP-Aussage habe ich eine explizite gemeinsame **rationale** Verteilung mit $t$-Rand genau gleich dem k-Rand gefunden. Sie belegt die Schärfe der relaxierten Momentbedingungen. Das ist keine Ausgabe eines numerischen Solvers. Setze $x_*=q(q-1)(q-5)/72$, n_j wie in Abschnitt 2.2, und als Matrix mit Zeilen k und Spalten t=0,1,2,3,4:

| k\\t | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| 0 | n₀−n₂−n₄ | 0 | n₂ | 0 | n₄ |
| 1 | 0 | n₁−n₃ | 0 | n₃ | 0 |
| 2 | n₂ | 0 | 0 | 0 | 0 |
| 3 | 0 | n₃ | 0 | 0 | 0 |
| 4 | n₄ | 0 | 0 | 0 | 0 |

Die Matrix ist symmetrisch, hat also auf beiden Achsen genau n_j (alle höheren t-Spalten sind null) und achtet die Parität. Für x=x_* sind alle Einträge nichtnegativ für q≥5: insbesondere $n_0-n_2-n_4=q(q-1)^2/4$, $n_1-n_3=q(q-1)(q+1)/3$ und $n_3=q(q-1)(2q-1)/18$. Das gemischte Moment ist $n_1+5n_3$ (nur die ungeraden Zellen tragen bei), also

$$q(q-1)(4q-5)/3-24x_*=q^2(q-1)=N.$$

Alle Bedingungen des Momenten-LP sind erfüllt, und die bereits bewiesene Schranke wird mit Gleichheit erreicht. So ist dessen Schärfe für jede ungerade Ordnung q≥5 nachvollziehbar, solange es um die ausdrücklich relaxierte Verteilung geht. Es ist **keine geometrische Realisierung**. Insbesondere wird kein Bogen oder eine Laguerre-Ebene mit dieser Trefferverteilung konstruiert. Die Anwesenheit t=4 ist zulässig und kann nicht per alter Aussage t≤3 ausgeschlossen werden, weil die erweiterte Hypothese k=4 erlaubt.

## 3. K″: Vierpunktkreise durch den zusätzlichen Punkt

Das Weglassen eines Erzeugers e macht aus K eine q-elementige Transversale, die jeden Kreis nach Voraussetzung höchstens dreimal trifft. Mit A auf e ergibt sich somit (ii). Die Bedingung (i) für P∈K außerhalb e kommt ausdrücklich hinzu. Jeder Vierpunktkreis muss sowohl A als auch genau drei der q−1 Punkte von $K\setminus(e\cup\{P\})$ enthalten. Für u in dieser Menge haben zwei Vierpunktkreise durch u bereits A und u gemeinsam; sie dürfen keinen weiteren Punkt gemeinsam haben. Also sind ihre Paare weiterer Punkte disjunkt unter den q−2 Kandidaten. Weil q ungerade ist, ist davon höchstens $(q-3)/2$ möglich. Summation über die q−1 Kandidaten u zählt jeden Vierpunktkreis genau dreimal:

$$3x\le(q-1)(q-3)/2,\qquad x\le(q-1)(q-3)/6.$$

Verknüpfung mit K′ und Division durch q−1 (q≥3):

$$q(q-5)\le12(q-3)\iff q^2-17q+36\le0.$$

Die obere Nullstelle ist $(17+\sqrt{145})/2\approx14{,}52$. Für ungerades q≥15 ist das unmöglich; das Polynom hat bei q=15 schon Wert 6 und wächst darüber. Daher K″ korrekt mit q≤13.

| q | exakte Untergrenze für x | ⌈Untergrenze⌉ | exakte Obergrenze | ⌊Obergrenze⌋ |
|---:|---:|---:|---:|---:|
| 7 | 7/6 | 2 | 4 | 4 |
| 9 | 4 | 4 | 8 | 8 |
| **11** | **55/6** | **10** | **40/3** | **13** |
| **13** | **52/3** | **18** | **20** | **20** |
| 15 | 175/6 | 30 | 28 | 28 |
| 17 | 136/3 | 46 | 112/3 | 37 |
| 19 | 133/2 | 67 | 48 | 48 |

Die Tabelle aus dem Bericht ist vollständig korrekt. „Möglich bis“ bedeutet hier **nur** mit der Obergrenze kompatibel, nicht geometrisch erreicht.

**Stärkerer Zahlencheck für q=11,13:** Bei x=⌈x_*⌉ lässt sich in obiger Matrix $n_{1,1}$ und $n_{3,3}$ um δ erhöhen und $n_{1,3},n_{3,1}$ um δ vermindern. Das verändert keine Ränder und erhöht das Kreuzmoment um 4δ. Wähle $\delta=(N-n_1-5n_3)/4$. Bei q=11 ist δ=5, q=13 ist δ=4. In beiden Fällen sind alle Einträge ganzzahlig und nichtnegativ. Die konkreten Matrizen:

| (k,t) | q=11, x=10 | q=13, x=18 |
|---|---:|---:|
| (0,0) | 270 | 464 |
| (0,2) | 115 | 186 |
| (0,4) | 10 | 18 |
| (2,0) | 115 | 186 |
| (4,0) | 10 | 18 |
| (1,1) | 445 | 732 |
| (1,3) | 120 | 210 |
| (3,1) | 120 | 210 |
| (3,3) | 5 | 4 |

Die Summe ist 1210 bzw. 2028, drei Binomialmomente, Parität, Kreuzmoment und Quadratmoment stimmen genau. Beide x liegen unter der geforderten Vierpunktobergrenze. Das bestätigt nicht nur die rationale LP-Rechnung, sondern zeigt an den zwei besonderen Ordnungen, dass bloßes ganzzahliges Runden der vorhandenen Momentgleichungen nicht ausreicht. Es handelt sich erneut nur um Verteilungen; die disjunkte-Paare-Geometrie der Vierpunktkreise durch A ist darin nicht realiziert. Ein zusätzlicher geometrischer Eingriff bleibt denkbar.

## 4. Lemma NC (§4)

Sei D beliebiges Index-1-OA der Stärke 4 mit q+1 Spalten. Die zwei Fixpunkte P,P' liegen in verschiedenen Spalten, die beiden Schichten N_P,N_P' (je Stärke 3, q Spalten) sind jeweils ergänzt, nicht notwendig auf dieselbe Weise oder kanonisch. Die Zeilen von Z sind durch P,P' fixiert. Ihre Indizes in den q−1 gemeinsamen Spalten J gehören zu denselben Wörtern von D. Die alte Unverbundenheit in beiden Fastebenen bedeutet genau keine Übereinstimmung in J. Z2 ist daher auf beide Partitionen in ein- und derselben Menge Z anwendbar.

Setze hypothetisch ihre ω-Partitionen gleich. Da beide Partitionen q nichtleere Fasern haben, existiert tatsächlich eine Bijektion β zwischen den q Zusatzsymbolmengen, so dass auf Z die beiden ω-Zuordnungen durch β verknüpft sind. Es ist keine zusätzliche Kompatibilität außerhalb von Z erforderlich. Wähle E durch P', aber nicht durch P; davon gibt es q³−q²>0. Die definierte Transversale K in $\mathfrak L_P$ besteht aus E_J, P' und A=β⁻¹(ω_{P'}(E)). Alle diese Punkte liegen in paarweise verschiedenen Erzeugern, und zusammen sind es q+1.

**Voraussetzung (i) von K′, der kritische Schritt.** Ein Kreis z aus $\mathfrak L_P$ durch P' kommt aus Z. Außer P' trifft er K in seinen gemeinsamen J-Koordinaten mit E und gegebenenfalls in A. Letzteres Äquivalenz genau $\omega_{P'}(z)=\omega_{P'}(E)$, weil die Abbildung β nur für z aus Z benötigt wird. In $\mathfrak L_{P'}$ sind z und E verschiedene Kreise (E hat nicht den Wert P), sie treffen sich dort insgesamt an höchstens zwei Stellen. Die oben gezählten Punkte sind gerade die gemeinsamen J- und Zusatzstellen der beiden Kreise (die P-Spalte ist sogar ein weiterer möglicher Ort, hier aber verschieden). Daher sind es höchstens zwei. Zusammen mit P' also höchstens drei. **Hier wird nicht verlangt, dass beide Ergänzungen globale Kopien desselben Codes sind.** Es genügt exakt die angenommene Koinzidenz der Partitionen.

**Voraussetzung (ii) von K′.** Ein Wort c aus der durch P fixierten Schicht, das nicht P' enthält, unterscheidet sich von E an beiden fixierten Spalten. Da Stärke 4 gilt und c≠E, stimmen die beiden auf höchstens drei J-Stellen überein. A kann höchstens einen weiteren Punkt liefern. Also maximal vier. Für z durch P' ist die stärkere Bedingung (i) schon gezeigt.

**Voraussetzung von K″.** Lässt man A bzw. den neuen Erzeuger weg, bleibt die q-Transversale E_J∪{P'} in N_P. Jedes c außerhalb P' trifft sie höchstens dreimal (nur J), jedes z durch P' ebenfalls höchstens dreimal, da in D z,E verschieden sind und die Spalte P' eine ihrer höchstens drei gemeinsamen Koordinaten ist. Das Argument ist unabhängig von der Koinzidenz. Unter dieser gilt zusätzlich (i) für K und P', also genau K″. Dieser Satz zwingt q≤13, Widerspruch zu q≥15 ungerade. NC ist damit lückenlos. Im komplementären Fall garantiert Z2, dass die zweite ω-Partition exakt die Büschelpartition der ersten ist; nicht bloß, dass sie anders ist.

### Rechenkontrolle mit tatsächlich koinzidenten Ergänzungen

Im zulässigen kleinen Kontrollfall q=3, D=[3]^4, habe ich **alle** lateinischen Würfel der Ordnung 3 durch Stapelung von lateinischen Quadraten enumeriert (12 Quadrate, 24 Würfel). Beide Fastebenen sind [3]^3. Durch vollständigen Test der zwei Zusatzpartitionen auf Z bei P=(Spalte 0,0), P'=(Spalte 1,0) erhält man unter 24² geordneten Paaren 288 mit Koinzidenz. Für jedes gibt es 18 passende E. Insgesamt 5.184 Transversalen K wurden direkt gebildet und auf (i), (ii), x und die ersten drei Momente, Parität, $\sum tk$, g-Summe und Quadratmoment geprüft. Sie sind sämtlich echte Vierbögen, x=0, und ergeben stets dieselbe gemeinsame Verteilung wie bei q=3 in Nr. 357. Das ist ein Positivtest der Konstruktion, **kein** Beleg für große q; die untere Schranke ist bei q=3 trivial. Die vollständige Ausgabe unten stimmt mit dem im Bericht beschriebenen eigenfamiliären Kontrolllauf überein, aber das Programm hier ist unabhängig geschrieben.

## 5. Satz S5 und seine logische Reichweite (§5)

Ein hypothetischer Code C der Stärke 5 hat für jedes feste X das D_X der Stärke 4 und Länge q+1, für jedes Paar X,Y die Fastebene N(X,Y) und für jedes Tripel X,Y,W den gemeinsamen Zweierschnitt Z. Fixiere drei Punkte in verschiedenen Spalten. Falls alle drei N(X,Y), N(X,W), N(Y,W) irgendeine Ergänzung besitzen, wähle je eine. Jede Zusatzspalte partitioniert Z in q Gruppen von je q paarweise unverbundenen Kreisen. Die Unverbundenheit ist immer „keine weitere Übereinstimmung in den q−1 Spalten J“, also identisch für alle drei Herkunftsflächen. Schon mithilfe **einer** Ergänzung zeigt Z2, dass es genau zwei solche Partitionen gibt.

Zugleich ergibt NC in D_X die Ungleichheit der ersten beiden Partitionen, in D_Y die Ungleichheit der ersten und dritten, in D_W die der zweiten und dritten. Alle drei NC-Anwendungen haben genau die Voraussetzungen: Index 1, Stärke 4, q+1 Spalten, zwei Fixpunkte in verschiedenen Spalten, zwei vorhandene Ergänzungen, q ungerade und ≥15. Alle Partitionen leben auf derselben Z-Menge. Drei paarweise verschiedene Partitionen bei nur zwei Möglichkeiten sind unmöglich. **Das ist die vollständige Beweislogik, ohne weitere Voraussetzungen.**

| Eingang | braucht S5? |
|---|---|
| Hypothetischer OA der Stärke 5, q+2 Spalten, Index 1 | ja, Rahmen |
| q ungerade und q≥15 | ja, K′/K″/NC |
| beliebige Ergänzungen der drei Fastebenen des gewählten Dreierschnitts | ja für den Widerspruch; durch E garantiert |
| F1–F3, V, angepasste T/P und Qvist (Nr. 357) | ja |
| Bruck-Vervollständigung ohne vorhandene Erweiterung | **nein** |
| Klassifikation der Laguerre-Ebenen, Steinke, Satz A′ oder Segre | **nein** |
| Primzahl bzw. Primzahlpotenz, Desargues, Miquel, Linearität bzw. Additivität | **nein** |
| Eindeutigkeit der Ergänzungen, gemeinsame globale Zusatzspalte | **nein** |

Folgerungen 1,2,3 tragen: S5 ist eine unbedingte strukturelle Unmöglichkeit dreier ergänzbarer Fastebenen am selben Schnitt; schon **ein** vollständiges solches Dreieck widerlegt den Code. Die allgemeine Aussage (E) für eine Ordnung ist hinreichend, aber nicht notwendig als Zwischenschritt. Gilt E, scheitert jeder OA der Stärke 5 und q+2 Spalten dieser Ordnung. Durch Fixieren von t−5 Spalten und gegebenenfalls Löschen überschüssiger Spalten folgt dann $k\le q+t-4$ für t≥5, q ungerade ≥15. Dies ist nicht automatisch $k\le q+1$ für t>5. Graphische Form: Auf Punkten (Spalte, Symbol) zeichne eine Kante genau für verschiedene Spalten und ergänzbare Fastebene; dieser Graph ist dreiecksfrei. Der Satz behauptet nicht, eine nicht ergänzbare ungerade Fastebene konstruiert zu haben.

**K2 (Präzisierung, §5 Folgerung 4):** Die gemeinsame projektive Ebene über Z muss hier eindeutig identifiziert werden. Dies geht ohne einen zusätzlichen Satz, sobald wenigstens eine der beiden Erweiterungen vorhanden ist. Im Netz mit Punkten Z und q−1 ursprünglichen Parallelklassen bilden ω-Fasern und Büschel die beiden ergänzenden Parallelklassen (Z2). Beide Erweiterungen definieren damit dieselbe vervollständigte affine Inzidenzstruktur auf Z, nur mit vertauschten Rollen der zwei Klassen (NC). Die projektive Vervollständigung, dann deren Dual, ist genau die Ableitung der jeweiligen Laguerre-Ebene bei ihrem dritten Fixpunkt: Z sind dort die nicht zur Erzeugerrichtung parallelen affinen Geraden, die ursprünglichen Punkt-Symbole correspondieren zu ihren Fasern; die zwei Zusatzklassen entsprechen dem neuen Erzeuger bzw. der Ferngeraden. Der Fernpunkt V der Erzeugerrichtung bleibt dabei derselbe duale Punkt.

Für F durch X,W, aber nicht Y sind F_J und V ein q-Bogen in dieser gemeinsamen projektiven Ebene. Nichtvertikale Geraden aus Z schneiden F_J höchstens zweimal, weil im D_X das Wort F und ein Wort z∈Z schon W gemeinsam haben und insgesamt höchstens dreimal übereinstimmen. Jede der q−1 ursprünglichen Erzeugergeraden durch V ist eine Sekante des q-Bogens. Ein möglicher Ergänzungspunkt eines Ovals muss auf einer der zwei verbleibenden Geraden durch V liegen (nicht auf einer Sekante). In der einen Laguerre-Erweiterung ist die eine der fehlende Erzeuger, in der anderen wegen NC die andere. Ein solcher Ergänzungspunkt A würde eine Transversale mit der Bedingung (i) liefern, denn das resultierende Oval in der Ableitung trifft jede Kreisgerade in höchstens zwei Punkten. Die ursprüngliche q-Transversale ist wegen der Koordinaten-Schnittschranke im jeweiligen D ein q-Bogen der Fastebene. Damit greift K″ und schließt beide Möglichkeiten aus. Die Folgerung mit vollständigen q-Bögen trägt also; sie ist für den Schubfachbeweis nicht notwendig. Keine externe Eindeutigkeitsaussage einer projektiven Einbettung wird stillschweigend gebraucht.

Die weiteren literarischen Bemerkungen über miquelsche Ergänzungen und Satz A′ in §6.2 sind getrennte Aussagen, nicht in der Beweiskette zu S5 enthalten. Ich habe sie nicht erneut als Literatursätze auditiert.

## 6. Kurzer Zusatzcheck zu Lemma Λ (§6.4), weil es der vorgeschlagene Hebel zu E ist

Im q-Bogen durch V gibt es q−1 andere Bogenpunkte, jeder mit zwei Tangenten. Außerhalb des Bogens liegen auf q−1 Sekanten durch V je q−1 Punkte Q; dort ist die Anzahl t(Q) anderer Tangenten ungerade, da die q−2 verbleibenden Bogenpunkte in Gruppen der Größe 0,1,2 auf den übrigen q Geraden durch Q liegen. Jede der 2(q−1) betrachteten Tangenten hat q−2 Schnittpunkte mit diesen Sekanten, nachdem der eigene Bogenpunkt ausgenommen ist. Somit $\sum_Q t(Q)=2(q-1)(q-2)$. Es gibt $4\binom{q-1}2=2(q-1)(q-2)$ Paare der Tangenten an verschiedene Punkte, und jedes schneidet sich genau auf einer Sekante durch V oder einer der zwei Tangenten in V. Die Subtraktion ist richtig. Die Gleichheitsbedingung in $\binom t2\ge3(t-1)/2$ für ungerades t≥1 ist exakt t∈{1,3}, die angegebene obere Schranke folgt. Bei einer Oval-Ergänzung liegen die übrigen Tangenten durch den Ergänzungspunkt paarweise angeordnet wie in der Quelle: auf den beiden Tangenten in V ist die Zahl der Tangenten von den übrigen Bogenpunkten gerade (auf der Geraden durch einen Außenpunkt ist schon die Tangente von V fest und der q-Bogen hat ungerade Größe). Der Ergänzungspunkt selbst liegt auf q−1 dieser Tangenten. Die restlichen q−1 auf derselben Tangente ergeben mindestens (q−1)/2 Paare; auf der anderen mindestens q−1 Paare. Summe $(q^2-1)/2$ (genau der obere Wert). In einer Fastebene ohne Ergänzung lässt sich die Zählung wie beschrieben allein mit den q−1 Erzeugern außerhalb W wiederholen. Die q−1 Punkte von c außerhalb W bestimmen je zwei Tangenten, weil die q−2 anderen solchen Punkte q−2 verschiedene Kreise durch W,u bestimmen; die restlichen zwei sind genau Tangenten. Bei einer Ergänzung ist der Zusatzpunkt von c eine Oval-Ergänzung des q-Bogens; die Gleichheit folgt. Keine Notwendigkeit oder Suffizienz der Umkehrung „Λ maximal ⇒ E“ ist bewiesen. Dieser Zusatzcheck stützt den vorgeschlagenen Test, nicht die offene (E)-Vermutung.

## Teil 2 · Was sich ergibt (vermutet, ohne neu ausgearbeitete Beweise)

1. **Synchronisation zweier Zusatzklassen statt vollständiger Klassifikation.** Die abgeleiteten Netze einer Fastebene haben für q≥11 nach der Defizienz-2-Einbettung die zwei Zusatzklassen. Ich würde pro Punkt W eine Binärentscheidung (welche der beiden ist die gewünschte ω-Klasse?) und anschließend Permutationen zur Benennung dieser q Fasern einführen. Überlappungen von Z_W und Z_U (verschiedene Erzeuger) besitzen q Kreise, für die beide Benennungen bijektiv sein müssen. Vermutet lohnt ein endlicher Test der Permutationstransporte entlang Dreierzyklen; ein widersprüchlicher Zyklus ließe unmittelbar erkennen, warum E scheitert. Ziel: ein lokales Synchronisationslemma, nicht die Klassifikation sämtlicher Ebenen einer Ordnung. Der Ausgangspunkt ist die vorhandene Bruck-Aussage; sie wäre für diesen *neuen* Weg getrennt abzusichern.
2. **(E) nur für ein Dreieck statt überall.** Die Hypothese eines gesamten Codes liefert gleichzeitig zwei Außenwortfamilien für jede Fastebene. Ich würde dort die Λ-Gleichheit versuchen und die Gleichheitsfälle nicht isoliert rekonstruieren, sondern über gemeinsame Dreierschnitte koppeln. Alternativ genügt schon eine hinreichend große Dichte ergänzbarer Paare: bei zu vielen Kanten zwingt ein Extremalgraphensatz ein Dreieck. Das könnte wesentlich leichter sein als der feldfreie allgemeine Vervollständigungssatz für jede Fastebene.
3. **q=11,13:** Die ganzzahligen Verteilungen oben zeigen, dass ein reiner Ausbau des vorhandenen skalaren Momenten-LP einschließlich Rundung nicht reicht. Ein gemeinsames Moment, das *die disjunkten Paare der Vierpunktkreise durch A auf denselben Punktträgern* erfasst, scheint mir zielführender. Der mathematische Gegenstand ist der zusätzliche Punkt A, dessen Kreise nicht frei positioniert werden dürfen. Vermutet ließe sich damit die Zahl x weiter reduzieren oder der gemischte Kreuzterm genauer binden. Bis zur Herleitung ist dieser Weg offen und auch bei Erfolg für die Codefrage noch an eine Ergänzung gekoppelt.

## Anhang · unabhängiger Prüfer

Nur Python-Standardbibliothek, speichern als `check.py` und ausführen mit `python3 check.py`. Es werden ausschließlich exakte Ganzzahlen und rationale Zahlen verwendet. Geprüft: Zertifikat bis t=3000 (der allgemeine Beweis steht oben), exakte Gleichheitsverteilungen für ungerade q=5..999, Grenztabelle, ganzzahlige Momentzeugen q=11,13 und der vollständige q=3-Koinzidenztest. Kein Code aus dem Repo importiert. Ausgeführter Lauf hat Exitcode 0.

```python
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, ceil, floor
from collections import Counter

def g(t): return t-2*comb(t,2)+4*comb(t,3)-t%2
def h(t): return comb(t,2)-2*comb(t,3)
def b(t): return 4*h(t)+3*g(t)
a=(0,0,4,4,16)
checks=0
for t in range(3001):
    assert 3*b(t)==t*(2*t*t-9*t+16)-9*(t%2)
    assert (g(t)==0) if t<=3 else (g(t)>0)
    for k in range(t%2,5,2):
        assert (t-k)**2 <= a[k]+b(t)
        checks+=1
assert (1-0)**2>a[0]+b(1) # negative control: parity essential
print('certificate parity cells',checks,'OK; opposite parity control fails')

def margins(q,x):
    N=q*q*(q-1)
    n4=x; n3=comb(q,3)-4*x; n2=comb(q,2)+6*x; n1=F(N,2)-4*x
    return (N-n1-n2-n3-n4,n1,n2,n3,n4)

def coupling(q,x,delta):
    n0,n1,n2,n3,n4=margins(q,x)
    return {(0,0):n0-n2-n4,(0,2):n2,(2,0):n2,(0,4):n4,(4,0):n4,
            (1,1):n1-n3+delta,(1,3):n3-delta,(3,1):n3-delta,(3,3):delta}

def verify(q,x,table):
    n=margins(q,x); N=q*q*(q-1)
    assert all(v>=0 and k%2==t%2 and 0<=k<=4 and 0<=t<=q for (k,t),v in table.items())
    for axis in (0,1):
        R=tuple(sum(v for p,v in table.items() if p[axis]==j) for j in range(5))
        assert R==n
        for m,val in enumerate((N,N,comb(q,2)*(q-1),comb(q,3))):
            assert sum(v*comb(p[axis],m) for p,v in table.items())==val
    assert sum(v*k*t for (k,t),v in table.items())==N
    assert sum(v*(k-t)**2 for (k,t),v in table.items())==2*q*(q-1)**2
    assert sum(v*g(t) for (k,t),v in table.items())==8*x
    assert sum(v*(a[k]+b(t)) for (k,t),v in table.items())==8*comb(q+1,3)+48*x

for q in range(5,1000,2):
    x=F(q*(q-1)*(q-5),72)
    verify(q,x,coupling(q,x,0))
    assert (x>F((q-1)*(q-3),6))==(q>=15)
print('exact rational tight coupling at every odd q=5..999: OK')
for q in (7,9,11,13,15,17,19):
    L=F(q*(q-1)*(q-5),72); U=F((q-1)*(q-3),6)
    print('q=',q,'exact lower',L,'ceil',ceil(L),'upper',U,'floor',floor(U))
    if q in (11,13):
        x=ceil(L); N=q*q*(q-1); n=margins(q,x)
        delta=(N-n[1]-5*n[3])/4
        assert delta.denominator==1
        tab=coupling(q,x,delta)
        verify(q,x,tab)
        assert all(v.denominator==1 for v in tab.values()) and x <= floor(U)
        print('  integer table:',[(k,t,int(v)) for (k,t),v in sorted(tab.items()) if v])

# Enumerate all Latin cubes of order 3 by concatenating Latin squares.
q=3
P=list(permutations(range(q)))
sq=[tuple(v for row in rows for v in row) for rows in product(P,repeat=q)
    if all(len({rows[i][j] for i in range(q)})==q for j in range(q))]
cubes=[sum(c,()) for c in product(sq,repeat=q) if all(len({s[i] for s in c})==q for i in range(q*q))]
assert len(sq)==12 and len(cubes)==24
idx=lambda x,y,z: 9*x+3*y+z
words=list(product(range(q),repeat=4))
Z=[w for w in words if w[0]==w[1]==0]
E=[w for w in words if w[1]==0 and w[0]!=0]
# In D = [3]^4 fix P=(0,0), P'=(1,0).
# N_P has coordinates (1,2,3), N_P' has coordinates (0,2,3).
def wp(c,w): return c[idx(w[1],w[2],w[3])]
def wpp(c,w): return c[idx(w[0],w[2],w[3])]
def partition(f,c): return frozenset(frozenset(i for i,w in enumerate(Z) if f(c,w)==a) for a in range(q))
def agree(u,v): return sum(x==y for x,y in zip(u,v))
coincident=cases=0
hist=None
for c,d in product(cubes,repeat=2):
    if partition(wp,c)!=partition(wpp,d): continue
    coincident+=1
    beta={wp(c,w):wpp(d,w) for w in Z}
    assert len(beta)==len(set(beta.values()))==q
    inv={v:u for u,v in beta.items()}
    L=[(w[1],w[2],w[3],wp(c,w)) for w in words if w[0]==0]
    Lp=[(w[0],w[2],w[3],wpp(d,w)) for w in words if w[1]==0]
    for l in (L,Lp):
        assert all(len({tuple(w[i] for i in cols) for w in l})==q**3 for cols in combinations(range(4),3))
    for w in E:
        K=(0,w[2],w[3],inv[wpp(d,w)])
        assert all(agree(v,K)<=3 for v in L if v[0]==0)
        assert all(agree(v,K)<=4 for v in L)
        x=sum(agree(v,K)==4 for v in L)
        T=[v for v in L if v[0]==0 and agree(v,K)==2]
        assert len(T)==q
        kt=Counter((agree(v,K),sum(agree(v,t)==1 for t in T)) for v in L if v[0]!=0)
        N=q*q*(q-1)
        for axis in (0,1):
            assert tuple(sum(v*comb(p[axis],m) for p,v in kt.items()) for m in range(4))==(N,N,comb(q,2)*(q-1),comb(q,3))
        assert max(k for k,t in kt)<=3 and all(k%2==t%2 for k,t in kt)
        assert sum(v*k*t for (k,t),v in kt.items())==N
        assert sum(v*g(t) for (k,t),v in kt.items())==8*x
        assert sum(v*(k-t)**2 for (k,t),v in kt.items())==2*q*(q-1)**2
        if hist is None: hist=kt
        else: assert kt==hist
        cases+=1
print('q=3 exhaustive Latin cubes:',len(cubes),'coincident pairs:',coincident,'transversals:',cases,'distribution:',sorted(hist.items()))

```

### Ausgabe

```text
certificate parity cells 7503 OK; opposite parity control fails
exact rational tight coupling at every odd q=5..999: OK
q= 7 exact lower 7/6 ceil 2 upper 4 floor 4
q= 9 exact lower 4 ceil 4 upper 8 floor 8
q= 11 exact lower 55/6 ceil 10 upper 40/3 floor 13
  integer table: [(0, 0, 270), (0, 2, 115), (0, 4, 10), (1, 1, 445), (1, 3, 120), (2, 0, 115), (3, 1, 120), (3, 3, 5), (4, 0, 10)]
q= 13 exact lower 52/3 ceil 18 upper 20 floor 20
  integer table: [(0, 0, 464), (0, 2, 186), (0, 4, 18), (1, 1, 732), (1, 3, 210), (2, 0, 186), (3, 1, 210), (3, 3, 4), (4, 0, 18)]
q= 15 exact lower 175/6 ceil 30 upper 28 floor 28
q= 17 exact lower 136/3 ceil 46 upper 112/3 floor 37
q= 19 exact lower 133/2 ceil 67 upper 48 floor 48
q=3 exhaustive Latin cubes: 24 coincident pairs: 288 transversals: 5184 distribution: [((0, 0), 2), ((0, 2), 3), ((1, 1), 9), ((2, 0), 3), ((3, 3), 1)]

```
