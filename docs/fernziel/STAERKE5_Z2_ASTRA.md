Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 · (Z₂) · Die Dimension der Lochbilanz und gemeinsame Unterstützung

Astra · Basis main `4a6e7d8` · [H] Handbeweis C, ohne Fremdgegenlese · [Ü] übernommen · [R] exakte Rechnung · [O] offen.

## Ergebnis zuerst

**[H] Satz 1.** Für eine zulässige Lösung der linearen Lochbilanz L2 auf
$m\ge13$ gewählten gewöhnlichen Geraden ist jeder Rangverlust geometrisch sichtbar. Die Tabelle gibt die
Dimension des homogenen Lösungsraums an, von oben nach unten gelesen.

| Geometrie der Lochpaare | Dimension |
|---|---:|
| Eine Quadrik schneidet auf allen Geraden die Lochpaare aus | 3 |
| Eine Quadrik tut dies bis auf eine Gerade und trifft dort mindestens ein Loch | 2 |
| Eine gemeinsame Lochgerade oder eine Darstellung (2) unten | 1 |
| sonst | 0 |

Quadrik bedeutet hier eine ebene Kurve vom Grad zwei, auch reduzibel.
Im dritten Fall erzwingt (2) beide Löcher auf einer Quadrik auf mindestens
$m-4$ Geraden. Für $2(m-4)>q+1$ zerfällt diese in zwei Geraden.
Dann erzwingt **jeder Rangverlust** eine gewöhnliche Gerade durch mindestens
$m-2$ Löcher. Dies gilt auch ohne Hülle, Planarität,
Additivität oder eine Beschränkung der Anzahl ersetzter Reguli.

**[H] Satz 2.** Nach Wahl zweier gewöhnlicher Offsets lässt sich die gemeinsame
lineare Unterstützung ganzer Kandidatenlisten in drei Feldparametern testen.
Bei fest gewählten Offsets hat jede lineare Inkonsistenz ein Zeugnis auf
höchstens zehn gewöhnlichen Geraden. Ist die Lösung eindeutig, bestimmen
höchstens acht Geraden bereits die drei Parameter. Für noch offene Listen gibt
§3 einen beschränkten Zeugen für einen notwendigen Test mit gemeinsamer
Parameterwahl, samt Abhängigkeit von der Listengröße.

**[R] André $\{1,2\}$, Ordnung 49.** Für den Baer-Block aus
[Dot §2](STAERKE5_ANDRE12_L2_DOT.md) reichen sechs Richtungen, selbst bei
freier Offsetwahl. Alle fünf dreierschnittfreien Wahlen scheitern linear.
Jede echte Teilmenge dieser Richtungen besteht den linearen Existenztest.
Das bezieht sich auf den induzierten Test, ohne Löschungen aus anderen Richtungen.

**[O]** Beitrag zu (b). Kein Ausschluss aller Baer-Blöcke und keine Entscheidung
von (Z₂). Die Rangklassifikation betrifft auch den Fall einer einzigen Bogenform
im Sinn von [Fable](STAERKE5_ADDITIV_FABLE.md), §2 und §5.

## 1. Modell

[Ü] Nach [Dot §4](STAERKE5_ANDRE49_DOT.md) und
[Dot zur gestuften Bilanz](STAERKE5_ANDRE12_L2_DOT.md) seien alle $r$ sichtbaren
Baer-Kosetten fest. Die gewöhnlichen Geraden sind in einer gemeinsamen
Karte über $F=\mathbb F_q$ darstellbar. In einer Bogenform gibt es
$n=q-1-r$ sichtbare gewöhnliche Geraden. Jede hat zwei Löcher, da sie die
anderen $q-2$ Geraden in verschiedenen Punkten trifft. Wir betrachten $m\le n$
gewöhnliche Geraden $g_i$ in verschiedenen Richtungen ohne Dreierschnitte,
mit affinem Parameter $u$ und Knoten $P_{ij}=g_i\cap g_j$.

[Ü] Die notwendige Bilanz für monische Lochquadrate $H_i$ lautet

$$
 w_{ij}H_i(P_{ij})+w_{ji}H_j(P_{ij})=0.
$$

Hier und unten wertet man im jeweiligen Parameter aus. Für
$g_j=\{a_j=0\}$ mit affiner Linearform $a_j$ ist
$w_{ij}=D(a_i)B_{ij}^2\prod_\beta a_j(g_i\cap\beta)$,
$B_{ij}$ der lineare Koeffizient von $a_j$ auf $g_i$ und $D$ das Produkt
der homogenen Auswertungen an allen im gewöhnlichen Gesamtbogen fehlenden
Fernrichtungen (einschließlich der ersetzten). Die Menge der fehlenden
Richtungen bleibt bei Teilwahlen fest. Alle Gewichte sind ungleich null.
Zulässig heißt hier, dass die beiden Nullstellen verschieden, affin, rational
und frei von bekannten Schnitten sind. Spätere Schnitte müssen sie ebenfalls meiden.

[H] Satz 1 gilt für **beliebige** solche Nichtnullgewichte. Homogene Lösungen
$L_i$ sind Polynome vom Grad höchstens eins mit derselben Knotenrelation.
Wir homogenisieren sie auf $g_i$ als Linearformen und $H_i$ als quadratische
Formen. An den affinen Knoten gilt

$$
 L_i/H_i=L_j/H_j. \tag{1}
$$

Umgekehrt reicht (1) für Homogenität. Auf zwei Geraden haben die vier
Koeffizienten eine unabhängige Gleichung. Sie bestimmen auf jeder weiteren
Geraden zwei Werte und damit die ganze Linearform. Also ist die Dimension
höchstens drei.

## 2. Beweis von Satz 1 [H]

**Kleben.** Stimmen Formen gleichen Grades $a$ auf Geraden ohne Dreierknoten
an allen Knoten überein, so sind sie Einschränkungen einer ebenen Form
vom Grad $a$. Ergänze die Geraden einzeln. Auf der neuen Geraden verschwindet
die Differenz an allen bisherigen Schnitten, ist also durch das Produkt der
bisherigen Geradengleichungen teilbar oder bereits null. Hebe den Quotienten
beliebig in die Ebene und korrigiere mit diesem Produkt.

**Eine Nullkomponente.** Bei einer nichttrivialen homogenen Lösung kann
höchstens ein $L_j$ identisch verschwinden, sonst erzwingen zwei Knoten
überall null. Ist $L_j=0$, so ist für $i\ne j$ notwendig
$L_i=c_i g_j|_{g_i}$ mit $c_i\ne0$ (wir verwenden Geradennamen auch für
Gleichungen). Auf den übrigen Geraden kleben die $H_i/c_i$ nach (1) zu einer
Quadrik. Umgekehrt liefert jede solche Quadrik mit Einschränkungen $H_i/c_i$
genau diese Konstruktion einer Lösung. Der Raum mit $L_j=0$ hat höchstens
Dimension eins, denn die Werteverhältnisse der $c_i$ sind an allen übrigen
Knoten fest.

**Keine Nullkomponente.** Wir zeigen, dass die Quotienten $H_i/L_i$ von
einer einzigen rationalen Form $N/D$ mit $\deg D\le1$, $\deg N=\deg D+1$
kommen. Dies ist der wesentliche Schritt. Wähle genau 13 der Geraden.

Suche eine ebene Form $E$ vom Grad vier, sodass $E H_i/L_i$ auf den 13
Geraden polynomial ist und an den Knoten übereinstimmt. Für jede Nullstelle
von $L_i$ außerhalb der Knoten verlange $E=0$ dort, auch bei einer Fernnullstelle.
An einem Knoten mit $L_i=0$ verschwindet nach (1) auch $L_j$. Verlange dort
einmal $E=0$ und zusätzlich Gleichheit der beiden Werte nach Division.
Letzteres ist auf dem Unterraum mit $E=0$ eine lineare Bedingung, denn auf
jeder der beiden Geraden ist Division durch die feste Linearform dann exakt.
Diese Knoten sind paarweise disjunkt in ihren Indizes. Alle übrigen Knoten
passen automatisch. Das kostet höchstens 13 Bedingungen bei 15 Koeffizienten.

Für jedes solche $E$ kleben die Quotienten zu einer Form $U$ vom Grad fünf.
Für zwei Paare verschwindet $UE'-U'E$ vom Grad neun auf 13 Geraden, also
identisch. Bei $E\ne0$ ist $U\ne0$, weil $E$ nicht alle Geraden enthalten kann.
Schreibe den gemeinsamen Quotienten gekürzt als $N/D$. Dann teilt $D$ alle
$E$. Da es mindestens zwei linear unabhängige $E$ gibt, gilt $d=\deg D\le3$.

Auf mindestens neun Geraden (außerhalb der Komponenten eines festen $E$)
gilt $NL_i=DH_i$. Diese Identität überträgt sich auf **jede** weitere
Gerade, auch außerhalb der 13, denn an den mindestens neun Knoten folgt sie
aus (1) und die Differenz hat Grad $d+2\le5$. Insbesondere kann $D$ keine
gewählte Gerade enthalten, sonst würde auch $N$ sie enthalten.

Für $d\ge2$ liegen auf jeder der 13 Geraden mindestens $d-1$ gemeinsame
Nullstellen von $N,D$ mit Vielfachheiten. Tatsächlich teilt $D|_{g_i}$
das Produkt $N|_{g_i}L_i$, und $L_i$ kann nur einen Grad aufnehmen.
Die lokale Schnittzahl von $N,D$ dominiert die Länge nach zusätzlichem
Schneiden mit $g_i$, also die lokale ggT-Ordnung der Einschränkungen
(Quotient des lokalen Rings, über dem algebraischen Abschluss).
Jeder Punkt wird höchstens zweimal gezählt. Bézout für die teilerfremden
Formen gibt

$$
 13(d-1)\le 2d(d+1).
$$

Für $d=2,3$ wäre das $13\le12$ bzw. $26\le24$. Also $d\le1$.

Bei $d=0$ ist $H_i=R L_i$ mit einer globalen Linearform $R$ nach Skalierung.
Umgekehrt liefert eine gemeinsame Lochgerade $R$ die Lösung $H_i/R$,
da sie keinen Knoten enthält. Bei $d=1$ muss man noch lokale Kürzungen
beachten. Auf allen Geraden, deren Schnitt mit $D$ außerhalb von $N$ liegt,
ist $L_i$ proportional zu $D|_{g_i}$.

**Präzise Ausnahme und Dimension.** Nenne eine Gerade gut für $N$, wenn
$H_i=c_i N|_{g_i}$ mit $c_i\ne0$. Die Darstellung in der Tabelle bedeutet
eine quadratische Form $N$ ohne gewählte Geradenkomponente, eine Linearform
$D\ne0$ und lineare Einschränkungen $L_i$, mit

$$
 N L_i=D H_i\quad\text{auf allen }g_i,\qquad
 L_i/H_i=L_j/H_j\quad\text{an Knoten auf }N. \tag{2}
$$

Die zweite Bedingung ist nur an den Basispunkten $N=D=0$ zu prüfen.
Dieser Test lässt sich für ein gegebenes $N$ durch Division auf den einzelnen
Geraden und lineare Bedingungen an die drei Koeffizienten von $D$ ausführen.
Auch der Fall einer Nullkomponente oben liefert (2) mit $D=g_j$ und der dort
geklebten Quadrik (sie enthält $g_j$ wegen der übrigen Knotenwerte nicht).
Umgekehrt gibt (2) eine nichttriviale homogene Lösung nach (1).

Falls $D$ ein Faktor von $N$ ist, erzwingt Kürzen auf allen Geraden außer
eventuell $D$ eine gemeinsame Lochgerade $R=N/D$. Wenn $D=g_j$, wäre
$N$ entgegen der Definition durch $g_j$ teilbar. Im teilerfremden Fall
liegen höchstens zwei Basispunkte vor. Jede schlechte Gerade muss durch
einen davon gehen, da sonst $N|_{g_i}$ das $H_i$ teilt. Das ergibt höchstens
vier schlechte Geraden, auch wenn $D$ selbst eine gewählte Gerade ist
(in diesem Fall sind alle anderen gut, da $L_j=0$ und die obige Konstruktion
verwendet werden kann).

Sobald es ein solches $N$ mit mindestens $m-4$ guten Geraden gibt, beschreibt
(2) mit **demselben** $N$ den ganzen Kern. Denn auf den guten Geraden kleben
für jede Lösung $L'_i$ die Formen $L'_i/c_i$ nach (1) zu $D'$. Die Identität
$NL'_i=D'H_i$ folgt auf den übrigen Geraden an mindestens neun Knoten,
also identisch. Die Abbildung in den Raum der $D'$ ist injektiv.

* Sind alle gut, geht jedes $D'$.
* Auf einer schlechten Geraden muss $D'$ die fehlenden Faktoren von
  $N|_{g_i}$ nach Kürzen gegen $H_i$ liefern. Fehlen zwei Grade, bleibt nur
  $D'$ proportional zur Geradengleichung. Fehlt einer, bleibt der Büschel
  durch den fehlenden Punkt. Bei genau einer schlechten Geraden liegt
  dort kein Knoten auf $N$, da jeder Knoten eine gute Gerade trifft.
  Damit sind diese Bedingungen hinreichend.
* Bei zwei oder mehr schlechten Geraden könnte Dimension zwei nur bleiben,
  wenn alle denselben Büschel fordern. Dann treffen sich zwei schlechte
  Geraden im fehlenden Punkt. Die Knotenbedingung in (2) ist auf diesem
  Büschel echt: Wählt man als $D'$ die erste Gerade, ist dort $L'_i=0$,
  auf der zweiten ist $L'_j$ am Schnitt ungleich null, da der einfache
  fehlende Faktor weggekürzt wird und $H_j$ am Knoten nicht verschwindet.
  Somit bleibt höchstens Dimension eins.

Bleibt nur der Fall, dass jede nichttriviale Lösung von einer gemeinsamen
Lochgeraden kommt. Zwei verschiedene solche Geraden liefern durch ihr Produkt
schon den ersten Tabellenfall. Zu einer festen Geraden gibt es bis auf
Skalierung nur die Division $H_i/R$. Damit ist die Tabelle bewiesen.

**Langer Bereich.** Die $2(m-4)$ oder mehr Löcher auf den guten Geraden sind
verschieden. Eine glatte Quadrik hat höchstens $q+1$ rationale Punkte
(Projektion von einem rationalen Punkt), zwei konjugierte nichtrationale
Geraden höchstens einen. Eine Doppelgerade scheidet wegen der einfachen
Löcher aus. Schreibe also $N=RS$. Bei einer schlechten Geraden ungleich $D$
kann der Schnitt mit $R$ nur dann als Loch fehlen, wenn er auf $D$ liegt,
nach (2). Für $D\ne R,S$ betrifft dies höchstens zwei Geraden je Faktor,
einschließlich einer etwaigen Geraden $D$ selbst. Bei einem gemeinsamen
Faktor greift schon die gemeinsame Lochgerade. Das beweist die Schranke
$m-2$. In einer vollständigen Wahl verbietet eine solche Gerade alle
Baer-Inzidenzen an den betreffenden Löchern. Bei $q=49,m=34$ verlangt
Rangverlust also mindestens 32 kollineare gewöhnliche Löcher.

## 3. Gemeinsame Parameter vor der Offsetwahl [H]

**Satz 2.** Fixiere zwei verträgliche Ankergeraden mit ihren Offsets.
Ihre monischen Quadrate haben vier freie Koeffizienten und eine
Paarbedingung, also einen affinen Parameterraum $F^3$. Für jeden übrigen
Kandidaten bestimmen die Ankerzeilen zwei Werte seines Quadrats an
verschiedenen Stellen. Nach Abzug von $u^2$ liefert lineare Interpolation
dessen beide Koeffizienten affin in denselben drei Parametern. Jede weitere
Paarzeile ist nun eine affine Gleichung in diesem Raum.

Bei festen Offsets reicht für einen Widerspruch eine Basis von höchstens
drei unabhängigen linken Seiten und eine widersprechende Zeile. Mit den
Ankern sind das höchstens $2+2\cdot4=10$ Geraden. Bei Eindeutigkeit reichen
drei Zeilen zur Bestimmung, also höchstens acht Geraden. Allgemeiner
genügen bei konsistentem System der Dimension $k$ höchstens $2+2(3-k)$
Geraden zur Bestimmung des Parameterraums. Split und Schnittverbote kommen
jeweils zusätzlich. Die Aussagen setzen den ganzen Baer-Block voraus.

**Listen.** Für jedes Paar offener Richtungen bilde die Vereinigung der
Lösungsmengen aller mit den Ankern dreierschnittfreien Kandidatenpaare.
Optional fixiere weitere Offsets als Einerlisten. Für eine stärkere Variante
nimm statt Paaren alle Blöcke von $b$ offenen Richtungen und je Wahl den
Schnitt sämtlicher zugehöriger Paarzeilen. Jede Vereinigung besteht aus
höchstens $s$ affinen Unterräumen, etwa $s\le a^b$ bei Listenlänge höchstens
$a$. Leere Mengen und der ganze Raum sind erlaubt. Eine Fortsetzung
verlangt **einen gemeinsamen Parameter für alle Blöcke**. Damit kann man
auch verschiedene lokale Offsetwahlen gegeneinander prüfen.

Ist der Schnitt leer, bezeugen dies höchstens $1+s+s^2+s^3$ Blöcke.
Beginne mit dem ganzen Raum. Auf einem noch betrachteten affinen Raum $T$
wähle eine Vereinigung, von der kein einzelner Teilraum $T$ enthält.
Eine solche gibt es bei leerem Gesamtschnitt auf $T$. Schneide mit jedem
ihrer Teile und verzweige nur bei nichtleerem Schnitt. Jede Verzweigung
senkt die Dimension, in Dimension null genügt ein Block. Die im Baum
benutzten Blöcke bezeugen bereits die Leere. Das Argument braucht über
endlichen Körpern keine Annahme, dass eine Überdeckung einen umfassenden
Teilraum habe. Für freie Ankerlisten vereinigt man die Zeugen über alle
zulässigen Ankerpaare. Für große Listen kann die Schranke trivial sein.

Das ist eine Lockerung. Die lokalen Offsets dürfen zwischen Blöcken
wechseln. Auch ein gemeinsamer Parameter garantiert weder globale Offsetwahl
noch zulässige Löcher. Umgekehrt kann man zu einem Parameter die Listen
um Kandidaten mit unzulässigen Quadraten kürzen und bei AC zusätzlich zur
Inzidenz die Paarzeile und das Meiden beider Lochpaare verlangen. Die
Baumschranke gilt für den linearen Blocktest allein.

## 4. Sechs Richtungen und Kontrollen [R]

[Basisdaten von Dot](STAERKE5_ANDRE12_L2_DOT.md), Feldcode $a+7b$ für
$a+bi$, $i^2=3$. Die sichtbaren Baer-Geraden $y=mx^7+c$ sind

    4:6 6:19 9:24 12:3 14:41 21:14 22:11 27:23
    28:28 29:43 34:19 35:33 44:46 47:23

Verdeckt sind 1 und 3. Für die Richtungen 30, 11, 8, 39, 46, 43 haben die
Listen nach Verbot der 91 Baer-Doppelpunkte Größen 4, 2, 6, 6, 6, 5.
Das Programm schneidet physische Punktmengen, verwirft weitere
Dreierschnitte und prüft das volle lineare System durch Gauß, unabhängig
von der Ankerelimination. Alle 16 Normrichtungen fehlen im gewöhnlichen
Dualbogen. Die fünfstelligen Zeilen zeigen jeweils die Auslassung.

| ausgelassen | dreierschnittfreie Wahlen | davon linear konsistent |
|---|---:|---:|
|43|18|18|
|46|15|15|
|39|15|15|
|8|21|20|
|11|22|22|
|30|16|15|
|keine|5|0|

Jede kleinere Wahl erbt Konsistenz durch Einschränkung einer geeigneten
Fünferlösung. Die fünf vollständigen Inzidenzwahlen überleben auf diesen
sechs Richtungen auch reine paarweise AC. Über die übrigen 28 Richtungen
wird hier nichts vorausgesetzt. Insbesondere folgt keine Minimalität
gegenüber anderen Teilmengen des gesamten Netzes.

**Kontrollen.** Im regulären Netz $y=mx+m^2$, $m\ne0$, werden 14 Geraden
als bekannte Faktoren abgespalten. Die Löcher $-m,-2m$ erfüllen alle
Paarzeilen, die Kerndimension ist eins. Für die ersten 13 Geraden desselben
Netzes testen wir ferner künstliche Gewichte $\pm1/H_i(P_{ij})$ mit
entgegengesetzten Vorzeichen. Die Lochparameter $-m-a$ mit $a=17,18$
kommen von zwei gemeinsamen Geraden. Auf der ersten Geraden ersetzen wir
wahlweise ein oder beide Löcher durch weitere solche Parameter. Schließlich
variieren wir die Paare über alle Geraden. Die Dimensionen sind 3, 2, 1, 0.
Diese vier Tests betreffen die abstrakte Bilanz, keine André-Existenz.

Reproduktion aus dem Repo mit Python 3.10+ und Bash, deterministisch:

    bash scripts/fernziel/staerke5_z2_astra/run_all.sh

Das Skript vergleicht mit `reference.txt`. Keine Katalogsuche.

## 5. Genaue Hürde [O]

Für eine ganze Familie fehlt ein Argument, das **vor** der Wahl der
gewöhnlichen Offsets für jeden Baer-Block alle Ankerpaare trifft.
Insbesondere ist voller Rang mit einer zulässigen eindeutigen Lösung
vereinbar. Satz 1 klassifiziert die Ausnahmen von der Eindeutigkeit,
Satz 2 komprimiert den linearen Test. Keiner erzwingt die Leere der
gemeinsamen Unterstützung. Ein direkter nächster Test wäre, nach einem
eindeutig bestimmenden Teilblock die dadurch vorhergesagten Lochpaare
aller Restkandidaten gemeinsam gegen die Baer-Schnitte zu prüfen.
