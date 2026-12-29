# Lemma Z — drei beliebige Syndrome und Struktur in Koordinatenschnitten

## 0. Ergebnis

**Satz S (Handbeweis C, Gegenlese offen).** T sei eine beliebige
blockierende Menge in `F_p^p`, p prim und hinreichend groß,
`c=|T|−p^{p−2}`. Gezählt werden Konflikte im Abstand 1 oder 2.
Für eine Menge J von r Koordinaten, `0 ≤ r ≤ √p/10`, schreibe
`T_w={v : (w,v) ∈ T}`, wobei w die Werte auf J festlegt.
Wähle auf den übrigen n=p−r Achsen **eine gemeinsame** zweizeilige
Prüfmatrix H mit paarweise unabhängigen Spalten. Vorher darf man in
jeder Koordinate die Symbole umbenennen, einheitlich für alle Schnitte.

Wähle je w bis zu drei Syndrome S_w in der affinen Ebene über F_p.
Keine Differenz zweier verschiedener Elemente von S_w darf parallel
zu einer der n Spalten von H sein. Zwischen verschiedenen S_w besteht
keine Bedingung. Setze

```
e = Σ_w #{v ∈ T_w : Hv ∉ S_w}.
```

Dann gilt für jedes ganzzahlige `√p ≤ m ≤ p^{2/3}`

```
M(T) ≤ τ(T) ≤ (r+1) (log p)^O(1) [ m c + (m + p/√m) e ].     (S)
```

M ist die maximale Matchinggröße, τ die minimale Knotenüberdeckung.
Man darf über alle obigen Darstellungen minimieren. Die folgenden
Folgerungen und Lemmata sind ebenfalls Handbeweise C. Die Rechnungen
in §6 sind getrennte Kontrollen. Verwendet werden die bewiesenen
Hilfsrechnungen in [Reparatur](LEMMA_Z_REPARATUR_ASTRA.md), kurz R.

**1. Drei beliebige parallele Blätter.** Für eine Prüfmatrix auf allen
p Achsen und drei beliebige Syndrome gilt (S) mit dem Vorfaktor r+1
durch 4 ersetzt und e der Zahl der Punkte außerhalb dieser Blätter.
Denn man fixiert gerade die Spalten parallel zu den höchstens drei
Differenzrichtungen. In jedem Schnitt verschiebt sich die Syndromliste
um den Beitrag der fixierten Achsen. Es ist gleichgültig, ob die drei
Syndrome kollinear sind und welches Teilverhältnis sie haben.
Insbesondere gilt `M ≤ p^{1/2+o(1)} c` bei e=0. Bei
`e ≤ p^{1/3−γ} c` für festes γ > 0 folgt (St*) im ganzen Fenster.
Hier wird nur eine Knotenüberdeckung bewiesen. Die OA-Reparatur in
R, Satz A, bleibt für arithmetische Folgen stärker.

**2. Keine globale Beschränkung auf drei Syndrome.** Auch für
`r ≤ p^{1/2−γ}` und e=0 folgt (St*), indem man m aufgerundet √p
wählt. Für `r ≤ p^{1/3−γ}` genügen sogar
`e ≤ p^{1/3−γ} c` nach (S+) in §5. Die Listen dürfen sich mit w
ändern. Ein Beispiel für die zugelassene Geometrie steht in §5.

**3. Notwendige Struktur jedes Gegenbeispiels.** Unterstelle
`M ≥ θpc` mit festem θ > 0 und c > 0. Für jedes feste γ > 0, jedes
`r ≤ p^{1/3−γ}` und jede obige Wahl von J und H gilt nach §5

```
Σ_w (|T_w| − max_{S_w zulässig} Σ_{a∈S_w} |{v∈T_w : Hv=a}|)
    ≥ p^{1/3−o(1)} c.                                       (N)
```

Der linke Ausdruck ist die Zahl der nicht erfassten Punkte bei
optimalen zulässigen Dreierlisten. Für nur **ein** frei gewähltes
Syndrom je Schnitt wächst die Untergrenze auf `Ω_θ(pc)`.
Diese zweite Schranke folgt schon aus dem elementaren Satz (G)
in §4 ohne Fourierargument. Sie gilt für jede versuchte Beschreibung
durch eine beliebige Funktion von w nach F_p², auch wenn sie alle
p² Werte annimmt. Anders als beim zufälligen Schneiden in R §7
gelten beide Aussagen auch für fest vorgegebene Achsen, auf denen
sämtliche Matchingkanten ihren Träger treffen.

**Grenze.** Es fehlt eine obere Schranke für diese Streuung bei
Schichten mit großem Matching oder ein anderer Schluss aus (N).
Die Richtung der Implikation ist wesentlich. Ein großes e belegt
kein großes Matching.

## 1. Aufteilung des Beweises

Zunächst betrachten wir einen einzelnen Schnitt S mit n freien
Koordinaten und höchstens drei zulässigen Syndromen. Sei
`B=p^{n−2}`, `b=|S|−B`, `a` die Zahl seiner Ausnahmen.
Wir zeigen, dass **ein einziges** volles Blatt P der Matrix H genügt,

```
|S ∖ P| ≤ (log p)^O(1) [ m b + (m+p/√m) a ].                (L)
```

Für eine leere Liste wähle irgendein Blatt, für einelementige Listen
das vorgegebene. Im Übrigen zerlegen wir die Varianzen der Indikatoren
auf den Blättern nach Charakteren des Kerns C von H. Alle Mittel und
Fourierkoeffizienten sind normiert. Identifiziere jedes Blatt mit C
durch Translation um einen festen Vertreter. Für die Indikatoren F_g
der besetzten Punkte mit Syndrom g ist `α_g=E F_g`.

Ein Kerncharakter χ wird durch einen Vektor u modulo Zeilenraum
dargestellt. Schreibe

```
d(χ) = min_{z im Zeilenraum} |supp(u−z)|.
```

Diese Zahl bleibt bei Zeilenoperationen und entsprechender Skalierung
der Spalten und Variablen unverändert. Wir trennen bei `n/(4m)`.
Das vermeidet ein gemeinsames Gitter für alle Differenzrichtungen.

## 2. Kleine Träger durch Mittelung über die Reserve

Wähle eine gleichverteilte m-Teilmenge U der n Spalten und verwende
**nur U** als Reserve. Die bedingte Dichte f_g auf den äußeren
Koordinaten ist die Mittelung von F_g über den Unterraum von C
mit Träger in U. Diese Projektion behält genau die Charaktere, die
auf diesem Unterraum trivial sind. Für jedes χ mit
`0 < d(χ) ≤ n/(4m)` verfehlt U einen minimalen Träger mit
Wahrscheinlichkeit mindestens 3/4 (Vereinigungsschranke).
Dann bleibt der Charakter erhalten.

Zur Anwendung von R §5 wähle eine fehlende projektive Richtung als
∞, also alle Spalten endlich und normiert zu (1,i). Ziehe U wie oben.
Für jedes äußere i und jede Nichtnullfrequenz h gilt mit
Wahrscheinlichkeit 1−o(1) simultan

```
|Mittel_{j∈U} χ_h(1/(i−j))| ≤ ε = O(√(log p/m)).
```

Wie in R §2 gilt Hoeffding ohne Zurücklegen. Wegen der höchstens r
fehlenden endlichen Indizes ist der Betrag des Erwartungswerts
höchstens `(r+1)/(n−1)`, was in ε aufgeht.

Für jede erfolgreiche Wahl von U gelten (4)–(7) aus R §5 mit den
vorgegebenen Blättern. Zur Überprüfung der einzigen Änderung sei
`(u,v)=g'−g` eine Differenz zweier Hauptsyndrome. Der gemischte
Schritt für i,j ist `u+(v−iu)/(i−j)`. Hier ist `v−iu ≠ 0`
durch die Zulässigkeit. Also gelten die Schranken für alle
Nebendiagonalen der Gram-Matrix und die Operatornormen K−P_i
unverändert. Für Fremdsyndrome bleibt je Differenz höchstens ein
Ausnahmeindex wie in R §5. Die Produktrechnung (1), (2) in R §1
und der Abschluss von R §5 **vor** Hinzunahme von (3) geben somit

```
Σ_g Var f_g ≤ O(√p b/B + p a/(√m B) + p ε² (b+a)/B).        (1)
```

Die Summe läuft hier und im Folgenden über die Hauptsyndrome.
Jeder kleine nichttriviale Charakter bleibt mit Wahrscheinlichkeit
mindestens 1/2 bei zugleich erfolgreicher Wahl erhalten. Parseval
und Mittelung von (1) mit dem Erfolgsindikator begrenzen also seine
gesamte Gewichtsklasse `Σ_χ Σ_g |F̂_g(χ)|²` durch das Doppelte
der rechten Seite. Da `p/m ≤ m`, reicht dies für (L).

## 3. Große Träger durch wechselnde Richtungen

### 3.1 Flächenfehler

Für jedes Paar I bezeichne y_I(g) den Vektor mit Träger in I und
Syndrom g, z_g den festen Blattvertreter. Die Funktion auf C

```
Z_I(x) = Σ_g F_g(x+y_I(g)−z_g) − 1
```

hat Mittel `(b−a)/B`. Ihr negativer Teil hat Mittel höchstens a/B,
weil die Flächen disjunkt sind und S blockiert. Der positive Teil hat
also Mittel höchstens b/B. Wegen `−1 ≤ Z_I ≤ 2` folgt

```
Σ_χ |Ẑ_I(χ)|² ≤ (2b+a)/B.                                (2)
```

Für χ nichttrivial ist Ẑ_I die Summe von höchstens drei komplexen
Zahlen mit Beträgen `|F̂_g(χ)|`. Wähle die beiden größten Beträge
und ordne die zugehörigen Syndrome als g₁,g₂. Bei Gleichstand
entscheidet eine feste Reihenfolge. Nach Division durch einen Faktor
vom Betrag 1 hat die Summe die Form

```
A + B' ζ_I + C' ξ_I,      A ≥ B' ≥ C' ≥ 0,
```

wobei ζ_I bis auf eine gemeinsame Drehung die Phase von
`y_I(g₂−g₁)−(z_{g₂}−z_{g₁})` unter χ ist. Bei zwei Blättern
ist C'=0. Entscheidend ist, dass ξ_I völlig frei bleiben darf.

**Dreiecksargument.** Haben drei ζ-Werte paarweise Abstand mindestens
Δ ≤ 1, ist mindestens einer der drei Summenbeträge
`≥ c₀ Δ² A` mit absolutem c₀ > 0. Für `B' < A/4` ist dies direkt
klar. Sonst erzwingen Beträge ≤ ηA mit η ≤ 1 durch zweimalige
Dreiecksungleichung

```
|A²+B'²+2AB' Re ζ_I − C'²| ≤ 3η A².
```

Somit liegen alle Realteile in einem Intervall der Länge ≤ 12η.
Zwei der drei Punkte liegen auf derselben abgeschlossenen Halbkreisbahn
oberhalb oder unterhalb der reellen Achse. Dort ist das Quadrat
ihres Abstands höchstens `(12η)²+24η`, da für gleichnamige
Imaginärteile die quadrierte Differenz höchstens der Betrag der
Differenz ihrer Quadrate ist. Das liefert die Behauptung, etwa
mit `c₀=1/200`. Bei A=0 ist nichts zu zeigen.

### 3.2 Zufällige Gitter mit festem Paarbudget

Fixiere vorerst nur eine geordnete Syndromdifferenz g₂−g₁. Bringe
sie auf (0,1) und normiere die Spalten zu (1,i). Alle sind endlich
durch die Zulässigkeit. Für den transformierten Charaktervektor u
sind die relevanten Phasen bis auf Drehung die Steigungen
`(u_i−u_j)/(i−j)` als Charakterwerte. Der minimale Träger d(χ)
ist die kleinste Zahl abzuändernder Werte, um u affin zu machen.

Wir brauchen eine Verteilung von Listen von `(log p)^{O(1)}`
Paaren, die **nicht** vom Charakter abhängt. Ziehe einen zufälligen
affinen Koordinatenwechsel `t ↦ x+ht`, x gleichverteilt in F_p,
h unabhängig gleichverteilt außerhalb 0. Wähle zusätzlich
`v ∉ {0,1}` gleichverteilt. Nimm das Startgitter von 0 nach 1 und
die rekursive Gitterkonstruktion von R §2 nur für dieses v.
Transformiere alle Punkte mit demselben Koordinatenwechsel.
Sind Spalten nicht vorhanden, verwerfe die ganze Liste (leere Liste).
Sonst verwende alle Paare innerhalb jeder Stufe wie in R §2. Die Listenlänge ist höchstens
`O((log p)^4)`, da es O(log p) Gitter mit je O(log p) Stufen gibt.

Mit Wahrscheinlichkeit mindestens `c₁ d(χ)/p` für ein absolutes
c₁ > 0 ist die Liste vorhanden und u auf mindestens einem Gitter
nicht affin. Hier sind die Details, damit das Verwerfen bei kleinen
Trägern nicht den Gewinn aufhebt.

- Ist `d(χ) ≥ p/8`, so sind die Bilder von 0,1,v ein gleichverteiltes
  geordnetes Tripel verschiedener Punkte. Die ersten beiden sind mit
  Wahrscheinlichkeit 1−o(1) vorhanden. Die durch ihre Werte bestimmte
  affine Funktion wird am dritten Punkt mit Wahrscheinlichkeit
  mindestens `d(χ)/(p−2)` auf einer vorhandenen Spalte verletzt.
  Der Verlust durch irgendeine fehlende Gitterspalte ist
  `O(r (log p)^{O(1)}/p)=o(1)`. Affinität auf allen Gittern würde
  durch ihre Überlappungen Affinität auf dem Tripel erzwingen.
- Ist `0<d(χ)<p/8`, fixiere eine beste affine Funktion. Mit
  Wahrscheinlichkeit d(χ)/p liegt x unter ihren Abweichungen.
  Bedingt auf dieses x sind x+h und x+2h jeweils gleichverteilt
  außerhalb x. Mit Wahrscheinlichkeit mindestens
  `1−2(d(χ)+r)/(p−1)` liegen beide auf der Funktion und sind
  vorhanden. Die übrigen Gitterpunkte mit Urbild ungleich 0 sind
  bedingt auf x und v jeweils gleichverteilt außerhalb x, also
  kostet das Verwerfen auch bedingt nur o(1). Schon die erste Stufe
  ist dann nicht affin.

Auf einem solchen Gitter liefert R §3 für k=3 drei um
`Δ=(log p)^{-O(1)}` getrennte Phasen, da der Gitterbeweis nur
die Stufenpaare dieses Gitters benutzt. Das Dreiecksargument ergibt
für jeden χ mit diesem führenden Syndrompaar

```
E_Liste Σ_{I in Liste} |Ẑ_I(χ)|²
    ≥ (log p)^{-O(1)} (d(χ)/p) Σ_g |F̂_g(χ)|².
```

Summiere über alle χ mit `d(χ)>n/(4m)` und diesem führenden Paar.
Die linke Seite ist nach (2) höchstens
`(log p)^{O(1)}(2b+a)/B`. Es gibt nur sechs mögliche geordnete
Paare. Damit ist das gesamte Gewicht der großen Träger höchstens
`(log p)^{O(1)} m (b+a)/B`. Die Richtung durfte vom führenden
Paar abhängen, die Zufallsliste innerhalb jeder Gruppe hingegen
hatte ein gemeinsames Budget.

### 3.3 Rückkehr zu Punkten

Mit §2 und Parseval für Indikatoren folgt

```
Σ_g α_g(1−α_g) ≤ (log p)^O(1) [m b + (m+p/√m) a]/B.
```

Außerhalb des Blatts mit größtem α_g liegen höchstens a Ausnahmen
zuzüglich der übrigen Blattanteile mal B. Ist b/B ≤ 1/2, sind diese
übrigen Anteile jeweils höchstens 3/4 und kosten höchstens viermal
die linke Seite. Sonst genügt `|S| ≤ 3b`. Damit gilt (L). ∎

## 4. Konflikte zwischen Schnitten für beliebige Schichten

Hier ist **keine Syndromliste** vorausgesetzt. Wähle je w einen
beliebigen Wert X_w in F_p² und das Blatt
`P_w={v : Hv=X_w}`. Setze

```
L = Σ_w |T_w ∖ P_w|,      B=p^{n−2},      c_w=|T_w|−B.
```

Wegen der Blockierung gilt `c_w ≥ 0` und `Σ c_w=c`. Insgesamt
fehlen in den P_w genau L−c Punkte. Für
`2(r+1) ≤ t ≤ √p/4` zeigen wir

```
τ(T) ≤ O( (1+r t²/p)L + (r²+rp/t)c ).                       (G)
```

Für r=0 genügt L. Die Definitionen von M und τ schließen hier Abstand 1 ein. Der Beweis von (G) ist elementar und gilt auch
über endlichen Erweiterungskörpern mit der Körpergröße statt p.

Entferne zuerst alle L Punkte außerhalb der Blätter. Entferne außerdem
die Reste aller Schnitte mit weniger als 3B/4 besetzten Blattpunkten.
Dies kostet höchstens `3(L−c)` weitere Punkte. Innerhalb jedes
verbleibenden Schnitts ist der Abstand mindestens 3. Konflikte, deren
Träger ganz in J liegt, kosten höchstens `binom(r,2)c` Löschungen
für r ≥ 2. Zu jedem Paar in J genügen die Löschungen bis auf einen
Punkt in jeder zugehörigen Fläche, insgesamt c. Bei r=1 werden
Abstand-1-Konflikte auf der fixierten Achse unten mitbehandelt.

Fixiere i in J, halte die anderen r−1 Werte fest und variiere den
i-ten Wert. Diese Familie von p Schnitten heiße Zeile Z.
Schreibe `c_Z=Σ_{w∈Z} c_w` und entsprechend L_Z. Für jede freie
Achse j ist die Projektion eines P_w unter Weglassen von j eine
Menge der Größe B. Zwei solche Bilder sind identisch, wenn die
X-Werte modulo der Spaltenrichtung H_j gleich sind, sonst disjunkt.
Denn die letzte freie Variable löst die beiden Prüfgleichungen genau
bei Übereinstimmung im eindimensionalen Quotienten.

Für die verbliebenen dichten Schnitte in Z sei D_j die Zahl ihrer
X-Werte mit Vielfachheiten minus die Zahl der verschiedenen Bilder
modulo H_j. Es gilt

```
D_j ≤ 2 c_Z / B.                                             (3)
```

In einer Klasse von u ≥ 2 Schnitten sind mindestens `3uB/4`
Projektionen mit Vielfachheiten auf höchstens B Stellen belegt,
also mindestens `(u−1)B/2` überzählig. Die Projektion der gesamten
Zeile durch Weglassen von i,j hat genau c_Z überzählige Einträge
durch Blockierung. Das beweist (3). Insbesondere darf man wiederholte
X-Werte bis auf einen Vertreter zu Kosten ≤ 2c_Z entfernen.
Dies beseitigt auch alle verbliebenen Konflikte allein auf i.

Sei P nun die ebene Menge der s verschiedenen übrigen Werte X_w.
Es reicht, bis auf eine Teilmenge ohne Sekanten in den n freien
Spaltenrichtungen zu löschen. Jede Löschung in der Ebene kostet
höchstens B Punkte von T. Es fehlen genau r+1 projektive Richtungen.
Die Schranke (3) gilt weiterhin für die Projektionsverluste von P.

**Wenige Werte.** Bei `s < 8t² ≤ p/2` wurden mindestens p/2
Schnitte als dünn oder wiederholt verworfen. Ein dünner Schnitt
verbraucht mindestens B/4 von L_Z, und die Anzahl wiederholter
Schnitte ist höchstens `2c_Z/B ≤ 2L_Z/B`. Somit
`pB ≤ 12L_Z`. Lösche alle s Schnitte dieser Zeile für die Achse
i zu Kosten `O(t² L_Z/p)`.

**Viele Werte, eine lange Gerade.** Sei `s ≥ 8t²` und eine Gerade
mit u ≥ t Punkten von P vorhanden. Jeder Außenpunkt sieht die
u Punkte in verschiedenen Richtungen, davon mindestens t/2 in
freien Richtungen. In einer festen solchen Richtung kostet jeder
Außenpunkt mit einem Treffer auf der Geraden eine Einheit
Projektionsverlust. Die Parallele durch ihn enthält den getroffenen
Geradenpunkt, der als Vertreter bleiben kann. Die Richtung der
Geraden selbst tritt hierbei nicht auf. Nach Summation von (3)
gibt es höchstens `4p c_Z/(tB)` Außenpunkte. Lösche sie. Ist die
Geradenrichtung frei, lösche zusätzlich alle Geradenpunkte bis auf
einen, nach (3) zu Kosten ≤ 2c_Z in T. Sonst kann die ganze Gerade
bleiben.

**Viele Werte, nur kurze Geraden.** Jede fehlende Richtung trägt
höchstens `st/2` ungeordnete Paare. Wegen `r+1 ≤ t/2` und
`s ≥ 8t²` bleiben mindestens `s²/4` Paare in freien Richtungen.
Eine freie Richtung trägt höchstens `t D_j/2` Paare, durch Zählen
in ihren Parallelen. Also

```
s²/4 ≤ p t c_Z/B,       sB ≤ 4pt c_Z/s ≤ p c_Z/(2t).
```

Damit kann man alle s Schnitte löschen.

Die Löschmengen dürfen für jede i-Achse unabhängig auf den ursprünglichen
dichten Schnitten bestimmt und anschließend vereinigt werden.
Für festes i summieren sich L_Z zu L und c_Z zu c. Die Summe über
die r Achsen liefert (G). ∎

## 5. Kombination und Reichweite

Mit `t=√p/4` liefert (G)

```
τ ≤ O((1+r)L + r√p c).
```

Wähle die X_w per (L) und summiere über w. Dies beweist (S).
Bei einer Farbe ist L=e. Für eine Schranke ohne
Faktor r vor L kann man im Bereich `1 ≤ r ≤ p^{1/3}/10` stattdessen
`t=√(p/r)/4` wählen. Dann erhält man die stärkere Form

```
τ ≤ O(L + r^{3/2}√p c),
τ ≤ (log p)^O(1) [ (m+r^{3/2}√p)c + (m+p/√m)e ].            (S+)
```

Insbesondere muss bei c > 0 und `M ≥ θpc` und `r ≤ p^{1/3−γ}` für jede
zulässige Wahl von J,H sogar

```
e ≥ p^{1/3−o(1)} c
```

gelten. Setze dazu `m=⌊p^{2/3}⌋` in (S+) ein. Der Term mit c allein
ist o(pc). Für eine Farbe liefert (G) hier `L ≥ Ω_θ(pc)`.
Bei `1 ≤ r ≤ p^{1/2−γ}` folgt mit `t=√p/4` immer noch
`L ≥ Ω_θ(pc/r)`.

### Zwei Arten der Anwendung

- **Globale Liste.** Für einen vorgegebenen linearen Code und drei
  Syndrome ist die in §0 beschriebene Wahl von J immer möglich.
  Es gibt keine Bedingung an das Dreieck der drei Punkte.
- **Lokale Listen.** Bei einem vorgegebenen J darf sich die Liste
  in jeder Zelle des J-Würfels ändern. Ihre internen Differenzen
  müssen auf den r+1 fehlenden Richtungen liegen. Zum Beispiel
  kann man bei r ≥ 2 ein Dreieck mit Seiten in drei fehlenden
  Richtungen wählen (zwei Richtungen durch den Ursprung, die dritte
  auf einer Parallelgeraden abseits des Ursprungs). Jede Zelle darf
  dieses Dreieck unabhängig verschieben und skalieren. Die Liste
  ist ein erlaubter Träger, keine Konstruktion einer blockierenden
  Schicht.

### Nächste Hürde

Die Beweisstellen für die Zahl drei und die gemeinsame Matrix sind
verschieden. In §3 erlaubt ein vierter Summand, dass die beiden
letzten Vektoren ihre Resultierende in einem ganzen Intervall von
Längen wählen. Dann erzwingt ein kleiner Fourierfehler keine zwei
kurzen Bögen für die führende Phase. In §4 benötigt man dagegen
identische oder disjunkte Projektionsbilder. Bei verschiedenen
Prüfmatrizen pro Schnitt können sich Bilder nur teilweise treffen.
Eine mögliche Fortsetzung wäre, ihre Schnittgrößen mit der Last
der tatsächlich besetzten Bilder zu vergleichen. Dafür liegt hier
kein Beweis vor. Insbesondere wird keine Klassifikation allgemeiner
fast exakter OAs behauptet.


## 6. Kontrollen (Rechnung C)

[Das Skript](../../scripts/fernziel/lemma_z_struktur_astra/) verwendet
nur Ganzzahlarithmetik. Aufruf im Repository mit
`bash scripts/fernziel/lemma_z_struktur_astra/run_all.sh`.

- Für je fünf freie Achsen bei p=7 und p=11 werden alle nichttrivialen
  Kerncharaktere und alle drei Paardifferenzen getestet. Die erste
  Liste ist ein Dreieck, die zweite enthält drei kollineare Werte
  ohne arithmetische Dreierfolge. Die kleinste Zahl verschiedener
  Phasen ist in beiden Fällen 4. Die Kontrolle betrifft die vollen
  Paarlisten, nicht das asymptotische Zufallsgitter.
- Für p=5 und vier freie Richtungen prüft das Skript die Paarzählung
  für alle 118755 Multimengen von fünf Punkten in der Ebene.
  Genau zehn haben keinen Projektionsverlust. Sie liegen auf den
  parallelen Geraden der beiden fehlenden Richtungen.
- Für eine blockierende Schicht mit einem zu 19/25 besetzten
  Blatt und einer wiederholten Syndromwahl prüft es (3) direkt
  über die belegten Projektionen. Der Verlust ist für jede der
  vier Richtungen 19 bei Gesamtüberschuss 19.

Die Kontrollen sind keine Gegenlese der Handbeweise.
