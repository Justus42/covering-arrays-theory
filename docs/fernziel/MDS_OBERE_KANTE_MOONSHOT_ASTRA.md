# Obere MDS-Kante – eine Ranglücke bei Abstand vier

26.12.2026 · ASTRA (OpenAI) · Basis `a8b3718` · Theorie außerhalb der Stufen, Gegenlese ausstehend.
[Kontrollen](../../scripts/fernziel/mds_moonshot_astra/)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Zwei unabhängige separable Relationen erzwingen Linearität bis auf Symbolkarten. Der Relationsrang springt von höchstens 1 direkt auf 3. | Handbeweis §§1–5, mit Rédei und Segre | Jeder $(p+1,p^{p-2},4)_p$-Code, Primzahl $p\ge7$, auch ohne Erweiterung |
| Jede einfache Punktierung hat Rang höchstens 1, der ganze Code höchstens 2. Die gruppenaffinen Hüllen bilden ein Matching, also höchstens $(p+1)/2$ Kanten. | Folgerung §6 mit Satz K | Hypothetischer $(p+2,p^{p-2},5)_p$-Code, gleiche Primzahlen |
| Ein Ausschluss von $3p-4$ unabhängigen Rechteckzeilen auf drei Ausgabespalten in Länge $p+1$ genügt. | Reduktion §7, Kontrollen §8 | Bei 11 müsste jede Punktierung 29 unabhängige Zeilen besitzen |
| Rechteckschranke R(p), Nichtexistenz bei 11 und allgemein ab 11 | offen | Kein Gegenbeispiel, keine Vollsuche |

Der neue Schritt ist ein Vergleich zweier kurzer Fourierentwicklungen **derselben** Funktion nach einem Phasenwechsel. Er wird nötig, weil zwei Relationen verschiedene Symbolkarten benutzen dürfen. Der Beweis setzt keine gruppenaffine Hülle voraus. Er liefert auch keine untere Schranke für den Rang.

## 1. Rahmen und Richtungszählung

Sei $E$ wie in Zeile 1. Jede Projektion auf $t=p-2$ Stellen ist bijektiv (Abstand und Größe). Fixiere ein Wort als Nullwort. Eine Relation ist eine Familie von Funktionen in den Primkörper mit $f_i(0)=0$ und $\sum_i f_i(x_i)=0$ für alle Codewörter. Ihr Raum heißt $V(E)$, analog für andere Längen.

Wir benutzen [Dot Nr. 405, §3](MDS_OBERE_KANTE_RELATIONEN_DOT.md). Für Länge $N<2t$ hat jede Nichtnullrelation mindestens $t+1$ bijektive Komponenten. Kurzbeweis mit $\zeta=\exp(2\pi i/p)$ und $b_i=|\mathbb E_a\zeta^{f_i(a)}|$ auf den $s$ nichtkonstanten Stellen. Es gilt $s>t$ wegen freier Projektion. Das Produkt der $b_i$ auf beliebigen $t$ dieser Stellen ist gleich dem Produkt auf dem Rest, weil die Teilsummen negativ zueinander und beide Gruppen intern unabhängig sind. Ohne Nullfaktor erzwingt Austausch gleiche Faktoren in $(0,1)$, unmöglich bei verschiedenen Gruppengrößen. Bis zu $t$ Nullfaktoren könnten alle in einer Gruppe liegen. Somit gibt es mindestens $t+1$, und das Kreisteilungspolynom identifiziert sie genau mit Bijektionen. Auswertung an je einem Symbolpaar verschiedener Werte pro Stelle auf beliebigen $N-t$ Stellen ist daher injektiv auf dem Relationsraum (Differenzen nehmen). Insbesondere ist $\dim V(E)\le3$.

Wähle nun **zwei** unabhängige Relationen. Ihre Komponenten zusammen sind Karten $v_i:A\to\mathbb F_p^2$, mit $\sum v_i(x_i)=0$. Eine Stelle heißt regulär, falls $v_i=h_i x_i$ mit $h_i\ne0$ nach Umbenennung. Für jede projektive Linearform $a$ sind höchstens zwei Stellen schlecht, d.h. $av_i$ ist keine Bijektion. Eine reguläre Stelle ist genau für die Form mit Kern $\langle h_i\rangle$ schlecht. Eine nichtinjektive Karte kostet alle $p+1$ Formen. Eine injektive irreguläre Karte hat nichtkollineares Bild und kostet mindestens $(p+3)/2$ Formen nach dem [Richtungssatz von Rédei](https://doi.org/10.1007/s00013-024-01979-x) (die Kerne sind genau die Sekantenrichtungen).

Schreibe $d=(p-1)/2$. Nach Abzug von eins je Stelle verbleiben $p+1=2(d+1)$ schlechte Inzidenzen als Budget. Es gibt also $r\le2$ irreguläre Stellen. Bei $r=2$ sind beide injektiv und haben je genau $d$ gute Formen. Die $m=p+1-r$ regulären Spalten bilden eine Matrix $H$ vom Rang zwei, da jede Richtung höchstens zweimal vorkommt.

Für eine Belegung $z$ der irregulären Stellen und $w(z)=\sum_j v_j(z_j)$ gilt

$$
 E_z\subseteq\{x\in\mathbb F_p^m:Hx=-w(z)\},\qquad |E_z|=p^{m-3}.
$$

## 2. Jeder aktive Koeffizient hebt die regulären Spalten zu einem Bogen

Mit $g_\lambda(z)=\sum_{x\in E_z}\zeta^{\lambda x}$ heißen Frequenzen modulo Zeilenraum von $H$ aktiv, wenn der Koeffizient für mindestens ein $z$ nicht verschwindet. Vertreterwechsel $\lambda\mapsto\lambda-aH$ multipliziert ihn mit $\zeta^{aw(z)}$. Für **jedes** vorgegebene $z$ gibt es eine dort aktive nichttriviale Klasse, weil die Faser in ihrem affinen Raum Dichte $1/p$ hat und Fourierinversion auf $\ker H$ gilt.

Für jede solche Klasse bilden $(h_i,\lambda_i)$ einen projektiven Bogen in $PG(2,p)$, also sind je drei Spalten unabhängig. Denn jeder Nichtnullvektor $u\in\ker H$ auf höchstens drei Stellen erzeugt Geraden, die $E_z$ höchstens einmal und wegen der Dichte genau einmal treffen. Bei $\lambda u=0$ summiert sich der nichttriviale Charakter über den Quotienten nach diesen Geraden zu null. Eine abhängige Dreiermenge gäbe ein solches verbotenes $u$. Insbesondere kann $\lambda-aH$ an höchstens zwei Stellen verschwinden.

## 3. Eine wiederholte Richtung und eine irreguläre Stelle

Angenommen $r>0$ und zwei reguläre Spalten haben dieselbe Richtung. Nach Skalierung der Symbole und Basiswechsel seien beide $(1,0)^T$. Fixiere eine irreguläre Stelle. Ihre zweite Komponente ist bijektiv, weil die beiden regulären Stellen bereits das Budget dieser Form ausschöpfen. Parametrisiere die Karte durch $(f(t),t)$ und halte alle übrigen irregulären Symbole fest. Dann ist $f$ nichtaffin. Für eine nichttriviale aktive Frequenz seien $b,b'$ ihre zwei Einträge auf den wiederholten Spalten. Sie sind verschieden nach §2.

Für jede andere reguläre Spalte $k$ gibt es genau ein $s$ mit $\lambda_k=(b,s)h_k$. Alle $m-2$ Werte sind verschieden nach §2. Für jeden solchen Wert gilt

$$
 \sum_t g_\lambda(z)\,\zeta^{b f(t)+s t}=0.
$$

Denn $\lambda-(b,s)H$ verschwindet auf zwei regulären Stellen und ist nicht null. Zusammen mit den $r-1$ fixierten Stellen sind höchstens $m-2+r-1=p-2$ Stellen beteiligt. Freie Projektion gibt null, der konstante Phasenfaktor der fixierten Stellen ist unerheblich. Dasselbe gilt für $b'$.

Folglich haben $U(t)=g_\lambda(z)\zeta^{bf(t)}$ und $\zeta^{F(t)}U(t)$ mit $F=(b'-b)f$ jeweils höchstens $p-(m-2)=r+1$ Fourierterme. Die beiden Frequenzmengen dürfen verschieden sein.

### 3.1 Vergleichslemma

Seien $U\ne0$ und $\zeta^F U$ Funktionen auf $\mathbb F_p$ mit Werten in $\mathbb Q(\zeta)$ und jeweils höchstens $k$ Fouriertermen, $k=2$ oder $3$. Dann existieren Polynome über $\mathbb F_p$ mit

$$
 B\ne0,\qquad \deg B\le k-1,\qquad \deg D\le k,\qquad BF=D
 \quad\text{als Funktionen}.
$$

Zum Beweis arbeite im lokalen Ring von $\mathbb Z[\zeta]$ bei $\pi=\zeta-1$. Der Restkörper ist $\mathbb F_p$ durch $\Phi_p(1)=p$, und $p$ ist Einheit mal $\pi^{p-1}$ durch $\prod_{i=1}^{p-1}(1-\zeta^i)=p$. Nach Nennerbeseitigung und gemeinsamer Division durch $\pi$ bis zum ersten nichtverschwindenden Rest ist $U$ ganz mit nichttrivialer Reduktion. Die Division endet etwa wegen der Norm eines Nichtnullwerts (nach Nennerbeseitigung in $\mathbb Z[\zeta]$ jeweils durch $p$ geteilt).

Ergänze die Frequenzen auf $k$ verschiedene $a$. Die Vandermondematrix liefert für $0\le j<k$ ganze lokale Koeffizienten $c_a$ mit $\sum c_a a^l=[l=j]$ für $0\le l<k$ (ganzzahlige Repräsentanten). Bilde

$$
 W_j(t)=\pi^{-j}\sum_a c_a(1+\pi)^{at}.
$$

In der Binomialentwicklung verschwinden alle Terme unter Ordnung $j$ exakt. Der konstante Term nach Division ist $t^j/j!$, der nächste ein Polynom vom Grad höchstens $j+1$ mit lokal ganzen Koeffizienten. Die $W_j$ reduzieren also auf unabhängige Polynome. Jede ganze Funktion in ihrem Körper-Spann hat ganze Entwicklungskoeffizienten, wie Auswertung auf $0,\ldots,k-1$ mit Einheitendeterminante zeigt. Modulo $\pi^2$ hat sie somit die Form $B+\pi D_1$ mit Graden höchstens $k-1,k$ (Koeffizienten in $\mathbb F_p$, da $p=0$ modulo $\pi^2$). Wende das auf beide Funktionen an. Sie haben denselben konstanten Term $B\ne0$. Der Vergleich der nächsten Terme ergibt die Behauptung wegen $\zeta^F=1+\pi F\bmod\pi^2$.

### 3.2 Eine irreguläre Stelle

Hier ist $k=2$. Bei konstantem $B$ wäre $F$ quadratisch, da nichtaffin. Für eine echte Quadratik $F(t)=at^2+bt+c$ ist die Fouriertransformierte von $\zeta^F$ bis auf einen konstanten Nichtnullfaktor $\zeta^{-(s-b)^2/(4a)}$ durch quadratische Ergänzung (Nichtverschwinden durch Inversion). Zwei verschiedene Verschiebungen haben als Quotienten eine konstante Phase mal einen nichttrivialen Charakter. Eine nichttriviale Kombination hat daher höchstens eine Nullstelle, unvereinbar mit Trägergröße höchstens zwei.

Bei linearem $B$ verschwindet $D$ an seiner Nullstelle $t_0$. Division zeigt, dass $F$ bis auf **genau einen** Wert affin ist. Die Ausnahmestelle ist eindeutig, weil zwei affine Funktionen mit mindestens zwei gemeinsamen Werten übereinstimmen. Sie hängt nur von $f$ ab. Bei jedem anderen aktiven Koeffizienten gilt daher ebenfalls, dass der Phasenwechsel bis auf $t_0$ eine Frequenzverschiebung und konstante Skalierung ist. Subtraktion der so verschobenen Funktion von der wirklich gedrehten liefert eine auf $t_0$ gestützte Funktion mit höchstens vier Frequenzen. Ein Nichtnull-Punktmaß hätte $p$ Frequenzen. Damit ist $U(t_0)=0$ für alle nichttrivialen Klassen, entgegen §2 für diese Faser.

### 3.3 Zwei irreguläre Stellen

Jetzt ist $k=3$. Jede irreguläre Karte besitzt genau $d$ gute Formen. Für $(F(t),t)$ sind also neben $t$ genau $d-1$ Formen $F(t)+ct$ bijektiv. Für $1\le l<d$ verschwindet $\sum_t(F(t)+ct)^l$ an diesen $d-1$ Werten und hat Grad höchstens $l-1$ wegen $\sum t^l=0$. Das Polynom ist null. Der Koeffizient von $c^{l-1}$ ergibt $\sum_t t^{l-1}F(t)=0$. Beim eindeutigen Interpolationspolynom vom Grad höchstens $p-1$ verschwinden deshalb die Koeffizienten der Grade $p-1$ bis $p-d+1$ (Potenzsummen). Also $\deg F\le p-d=d+1$.

Mit §3.1 gilt $\deg(BF)\le d+3<p$ für $p\ge7$. Somit ist $BF=D$ eine Polynomidentität und $\deg F\le3$. Quadratische Polynome liefern keine bijektive Form $F+ct$. Ein kubisches liefert höchstens eine. Nach Translation und Skalierung genügt $t^3+ut$ bis auf Konstanten, mit $u$ affin und nichtkonstant in $c$. Für $p\equiv1\bmod3$ hat die Potenz $(p-1)/3$ nichtverschwindende Summe wegen des Leitterms. Für $p\equiv2\bmod3$ liefert die Potenz $l=(p+1)/3$ die Summe $-lu$ durch den Term vom Grad $p-1$. Das widerspricht $d-1\ge2$ guten Steigungen. Damit ist §3 abgeschlossen.

## 4. Irreguläre Stellen ohne Wiederholung

Die Zählung in §1 erzwingt bei zwei irregulären Stellen allein noch keine Wiederholung. Es gibt $p-1$ reguläre Stellen und nur $p+1$ Richtungen. **Auch wenn eine Richtung nur einmal vorkommt, darf sie für eine der beiden irregulären Karten schlecht sein.** Deshalb folgt eine Wiederholung nicht allein aus §1.

Betrachte den Fall lauter verschiedener Richtungen und $r=2$. Jede der beiden irregulären Karten hat $d+2$ schlechte Richtungen. Nur die beiden in $H$ fehlenden Richtungen dürfen in beiden schlechten Mengen liegen. Die Schnittgröße ist mindestens $2(d+2)-(p+1)=2$, also genau zwei. Wir brauchen hier einen weiteren Schritt.

### 4.1 Zwei irreguläre Stellen, verschiedene Richtungen

Fixiere wieder eine irreguläre Karte $v(t)$ und das Symbol der anderen. Wähle eine nichttriviale Klasse, für die $g(t)=g_\lambda(z)$ nicht identisch null ist. Zu jeder der $d$ guten Formen $a_i$ von $v$ gibt es nach der Schnittzählung eine reguläre Spalte $h_i$ in ihrem Kern. Wähle $b_i$ mit $b_i h_i=\lambda_i$. Wie in §3 betrachtet man nun $b_i+s a_i$. Jede der $m-1$ anderen Spalten liefert einen verschiedenen Nullkoeffizienten (diesmal gibt es keine Wiederholung). Daher hat

$$
 g(t)\zeta^{b_i v(t)}
 \quad\text{in der bijektiven Variablen } y_i=a_i v(t)
$$

höchstens $p-(m-1)=2$ Fourierterme.

Normiere $g$ wie in §3.1 und schreibe $g=B+\pi D\bmod\pi^2$. Für alle $i$ ist $B$ affin in $y_i$. Schon zwei verschiedene $a_i$ erzwingen konstantes $B\ne0$, weil sonst das Bild von $v$ auf einer Geraden läge. Nun ist sogar $D+B b_i v$ **affin** in $y_i$. In der Basis $W_0,W_1$ aus §3.1 ist der Koeffizient von $W_1$ durch $\pi$ teilbar, weshalb dessen quadratischer Korrekturterm wegfällt. Also $D+B b_i v=c_i+e_i a_i v$. Da $1,v_1,v_2$ linear unabhängig sind (hier die beiden Komponenten von $v$), ist die Linearform $b_i-(e_i/B)a_i$ für alle $i$ dieselbe. Diese Form reproduziert $\lambda_i$ auf allen $d\ge3$ zugehörigen Spalten, entgegen §2.

### 4.2 Eine irreguläre Stelle, verschiedene Richtungen

Hier ist $m=p$. Für jeden aktiven Lift ergänzt $O=(0,0,1)$ den Bogen zum Oval, denn alle $h_i$ haben verschiedene Richtungen. Nach [Segre, Theorem I](https://doi.org/10.4153/CJM-1955-045-x) ist das Oval ein nichtausgearteter Kegelschnitt. Normiere $h_i=(1,i)$ für $i\in\mathbb F_p$ durch Basiswechsel und Skalierungen. Die Gleichung hat die Form
$A+Bi+Ci^2+(D+Ei)\lambda_i=0$, da $O$ auf dem Kegelschnitt liegt. Bei $E\ne0$ verschwinden beide Teile am selben Parameter, also enthielte der Kegelschnitt eine Gerade. Daher $E=0$, $D\ne0$ und $\lambda$ ist quadratisch mit nichtverschwindendem Leitkoeffizienten.

Alle aktiven Klassen liegen somit auf einer Frequenzgeraden modulo Zeilenraum. Fourierinversion auf jeder Faser macht $E_z$ zu einer einzigen Nebenklasse des Kerns der Matrix $M$ mit Spalten $(1,i,i^2)^T$ (konstant auf den Niveaus, Dichte $1/p$). Schreibe $Mx=s_z$. Für verschiedene $z,z'$ ist $s_z-s_{z'}$ weder null noch im Spann zweier Spalten, denn sonst gäbe es Wörter mit regulärem Abstand höchstens zwei. Die einzige verbleibende projektive Richtung ist $O$. In der Tat liegt jeder Punkt außerhalb des Ovals auf mindestens $(p-1)/2$ Sekanten, da durch ihn höchstens zwei Tangenten laufen (die Berührpunkte liegen auf seiner Polaren). Höchstens eine Sekante geht über $O$. Auf dem Oval selbst bleiben außer $O$ nur die Spalten. Also sind die ersten zwei Komponenten von $s_z$ konstant und die dritten paarweise verschieden. Nach Umbenennung von $z$ ist $E$ linear bis auf Translation, die sich ebenfalls durch Symbolkarten entfernen lässt.

## 5. Alle Stellen regulär

Jetzt ist $E\subset\ker H$ von Dichte $1/p$ und jeder aktive nichttriviale Lift ein Oval. Der Punkt $O$ ist kein Ovalpunkt, denn die $p+1$ Liftspalten bilden bereits das ganze Oval und alle $h_i$ sind von null verschieden.

Nach Segre und quadratischer Ergänzung lautet die homogene Gleichung eines Lifts

$$
 (Z-L(X,Y))^2=Q(X,Y)
$$

mit binärer quadratischer Form $Q$. Das Subtrahieren von $L$ ändert die Frequenzklasse nicht. Die Anzahl $0,1,2$ der Spalten einer Richtung $(X,Y)$ bestimmt den quadratischen Charakter von $Q(X,Y)$ vollständig, einschließlich null. Deshalb haben alle Lifts dasselbe $Q^d$ als Polynom. Die Differenz ist homogen vom Grad $p-1$ und verschwindet auf allen $(1,t)$. Da $T^d-1$ über dem Primkörper in Linearfaktoren zerfällt und der Polynomring nullteilerfrei ist, unterscheiden sich die $Q$ um einen quadratischen Skalar. Skaliere die Frequenzen entsprechend.

Bei jeder doppelten Richtung wähle für beide Spalten denselben Vertreter $h_i$. Die beiden Höhen sind dann entgegengesetzt und von null verschieden. Bei einfachen Richtungen ist die Höhe null. Bezogen auf einen festen Lift bleibt je Paar genau ein Vorzeichen frei. Dieser Raum antisymmetrischer Höhen mit null auf den Einzelstellen injiziert in den Quotienten nach dem Zeilenraum von $H$, denn eine Zeilenkombination ist auf jedem Paar symmetrisch. Somit liegen die aktiven projektiven Klassen nach linearer Einbettung unter den Vorzeichenvektoren modulo Gesamtvorzeichen.

Hier greift das Argument aus [Dots Phasenkopplung, §2.1](MDS_V1_PHASENKOPPLUNG_P11_DOT.md). Jede aktive Richtung ist vollständig aktiv durch die Galoisautomorphismen $\zeta\mapsto\zeta^a$. Für zwei verschiedene aktive Vorzeichenrichtungen $u,v$ wähle $\eta\ne0,\pm1$. Der Vektor $u+\eta v$ hat genau zwei verschiedene Quadrate der Einträge, $(1\pm\eta)^2$, ist also inaktiv. Jede Darstellung durch zwei skalierte Vorzeichenvektoren mit Skalaren $s,t$ liefert dasselbe Paar $(s\pm t)^2$. Summe und quadrierte Differenz bestimmen $s^2+t^2$ und $s^2t^2$, also $\{s^2,t^2\}=\{1,\eta^2\}$. Nach Tausch und Vorzeichenaufnahme sind die einzelnen Vorzeichen eindeutig, weil die vier Werte $\pm1\pm\eta$ verschieden sind. In der Fourierfaltung von $1_E^2=1_E$ auf $\ker H$ bliebe an dieser Stelle genau das Doppelte eines Nichtnullprodukts, ein Widerspruch.

Es bleibt genau eine aktive projektive Richtung. Wie in §4.2 ergibt Fourierinversion eine einzige Nebenklasse, also Linearität. Umgekehrt liefern bei einem linearen Code die drei Prüfgleichungen drei unabhängige Relationen, auch nach Umbenennung. Damit ist die Ranglücke bewiesen.

## 6. Folgen für Länge $p+2$

Sei $C$ ein Code der Zielparameter. Seine Punktierung $E_i$ kann nicht linear bis auf Symbolkarten sein. Zur Erinnerung an [Nr. 408, §1](MDS_OBERE_KANTE_PACKUNGEN_DOT.md) sei sie andernfalls ein Unterraum. Eine Farbklasse der gelöschten Stelle hat Dichte $1/p$ darin und trifft jede Gerade in Richtung eines Gewichts-vier-Worts genau einmal, wegen Abstand fünf. Wie in §2 liefert eine nichttriviale aktive Frequenz eine Linearform, die auf keinem solchen Wort verschwindet. Als Zusatzspalte ergäbe sie einen linearen MDS-Code der Zielparameter. Eine Prüfmatrix hätte je vier Spalten unabhängig, ihr Zeilenraum wäre also ein OA der Stärke vier mit $p+2$ Spalten, im Widerspruch zu [Satz K, Nr. 357](T4_X_EBENE_FABLE.md#3-satz-k).

Damit gilt $\dim V(E_i)\le1$. Jede gruppenaffine Hülle $L_{ij}$ der doppelten Punktierung liefert auf $E_i$ eine Relation mit genau einer Nullkomponente an $j$ (die Symbolkarten am Nullwort zentrieren). Zwei Nachbarn würden unabhängige Relationen liefern. Also ist der Hüllengraph ein Matching. Bei 11 sind höchstens **6 von 78** Hüllen gruppenaffin, zuvor höchstens 12 nach Satz G.

**Globaler Rang.** Angenommen, drei unabhängige Relationen auf $C$ spannen $W$ auf. Für jede Stelle hat die Komponentenabbildung auf $W$ Kern der Dimension höchstens eins, weil dieser in $V(E_i)$ liegt. Ihr Bild hat also Rang mindestens zwei. Zähle schlechte Komponenten auf den $p^2+p+1$ projektiven Punkten von $W$. Jeder hat höchstens drei nach §1. An jeder Stelle gibt es hingegen mindestens $p(d+2)$ schlechte Punkte. Wenn es einen guten Punkt gibt, betrachte die $p+1$ projektiven Geraden durch ihn. Höchstens eine trifft den projektiven Kern. Auf jeder der mindestens $p$ übrigen liefern zwei Erzeuger unabhängige Komponentenfunktionen. Ihre gemeinsame Karte ist injektiv wegen des guten Punkts, nichtkollinear wegen der Normierung und Unabhängigkeit. Rédei liefert $d+2$ schlechte Punkte pro Gerade, alle verschieden über die Geraden hinweg. Ohne guten Punkt gilt die Schranke direkt. Das ergäbe

$$
 (p+2)p(d+2)\le3(p^2+p+1),
$$

falsch für $p\ge7$. Also $\dim V(C)\le2$. Bei Rang zwei sind sogar mindestens $p-1$ der $p+2$ Stellen regulär für eine gemeinsame Basis. Denn die Mehrkosten über eins je Stelle sind höchstens $3(p+1)-(p+2)=2p+1$, vier irreguläre Stellen kosteten zusätzlich mindestens $4(d+1)=2p+2$.

## 7. Offene Reduktion auf drei Ausgabespalten

Fixiere in **einem** $E$ der Länge $p+1$ beliebige $p-2$ Eingabestellen und schreibe die übrigen als $Y_1,Y_2,Y_3$ auf dem vollständigen Eingabegitter. Das Nullwort liegt im Ursprung. Definiere $e(0)=0$ und $e(a)$ für $a\ne0$ als die Einheitsvektoren in $\mathbb F_p^{p-1}$. Setze $Y=(e(Y_1),e(Y_2),e(Y_3))$. Für jedes achsenparallele Rechteck (zwei Eingabestellen mit je zwei Werten, Rest fest) bilde die Zeile

$$
 Y(x_{00})-Y(x_{01})-Y(x_{10})+Y(x_{11}).
$$

Die Matrix $R_E$ hat nur $3(p-1)$ Spalten. Ihr Rechtskern ist kanonisch isomorph zu $V(E)$. Ein Vektor im Kern codiert drei am Nullsymbol normierte Funktionen. Ihre Summe auf den Ausgaben hat verschwindende gemischte Differenzen. Jede Änderung in einer Eingabestelle wirkt daher unabhängig vom Rest, durch schrittweises Ändern der übrigen Stellen. Teleskopieren vom Ursprung schreibt die Summe eindeutig als Summe der Einschränkungen auf die Eingabeachsen. Ihre Negative ergänzen die Relation. Umgekehrt verschwindet jede solche Rechteckdifferenz einer Summe von Eingabefunktionen.

**Offene Aussage R(p).** Sind drei Funktionen auf $\mathbb F_p^{p-2}$ gegeben, so dass nach Fixieren aller bis auf $j$ Eingaben jede Wahl von $j$ Ausgaben bijektiv in diesen Eingaben ist ($j=1,2,3$), dann gibt es keine $3p-4$ linear unabhängigen Rechteckzeilen über $\mathbb F_p$.

Die Voraussetzung ist genau die Projektionseigenschaft von $E$. R(p) gibt Rang höchstens $3p-5$, die Ranglücke verbessert auf $3p-6$ und §6 schließt die Erweiterung aus. Ein Gegenbeispiel zur oberen Kante müsste also **in jeder Punktierung und jeder Eingabewahl** mindestens $3p-4$ unabhängige Rechtecke besitzen. Bei 11 ist der Sprung von 27 direkt auf mindestens 29 in 30 Spalten. Ein einzelner Minor der Ordnung 29, mit höchstens 116 ausgewerteten Gitterpunkten, würde die Linearität dieser Punktierung widerlegen.

**Stärke und Hindernis.** Die Reduktion spart die gesamte vierte Ausgabefunktion und verlangt keine Hülle. R(p) ist nach dem Beweis äquivalent zur Linearität aller solchen $E$ bis auf Symbolkarten, also möglicherweise stärker als für die obere Kante nötig. Ein isolierter Minor ohne Nachweis der globalen Bijektionsbedingungen reicht zur Widerlegung von R(p) nicht aus. Bei nur einer Relation hätte §2 im regulären Fall Dichte $1/p^2$ in der Summenebene. Auf einer zulässigen Richtung wäre nur jede $p$-te Gerade besetzt, die für den Bogen benötigte konstante Geradensumme entfällt. Bei Rang null fehlt bereits diese Ebene. Auch der lokale Test um ein Wort kontrolliert nicht alle Rechtecke an anderen Basispunkten. Hier endet die Reduktion.

## 8. Kontrollen und Abgrenzung

Aus der Repo-Wurzel mit POSIX-Shell, Python 3 und GNU coreutils ausführen.

```sh
scripts/fernziel/mds_moonshot_astra/run_all.sh
```

Deterministisch, ein Prozess, kein Solver, kein Suchlimit. Der Lauf prüft SHA-256 und vergleicht mit der Referenzausgabe. Die Rechnungen sind Kontrollen einzelner Beweisschritte.

* Für $p=7,11,13$ zählt das Programm $49,121,169$ normierte nichtsinguläre binäre quadratische Formen und ebensoviele Charaktermuster modulo Vorzeichen. In den beiden Paarzahlen $(p\pm1)/2$ werden alle Vorzeichenpaare mit allen $\eta\ne0,\pm1$ verglichen. Bei 11 entstehen 960 und 3968 verschiedene innere Punkte.
* Beim linearen Kontrollcode mit Prüfspalten $(1,t,t^2)$ und $(0,0,1)$ werden die Ausgaben bei $0,1,\infty$ durch Auflösen der drei Gleichungen ermittelt. Schon Rechtecke mit einer Ecke im Ursprung und allen übrigen Eingaben null haben Rang 15, 27, 33. Mehr ist wegen der drei Relationen unmöglich.
* Bei 11 prüft das Programm den Schnitt zweier Charakterräume aus §3 nach Reduktion $\zeta\mapsto2$ in $\mathbb F_{23}$ (Ordnung 11). Eine gemeinsame Verschiebung beider Träger bringt 0 in den ersten. Für $F=t^2$ haben alle 550 Matrizen mit zweimal zwei Zeilen vollen Rang, für $F=t^6$ alle 7425 mit zweimal drei Zeilen. Für $F=[t=0]$ haben zehn der 550 Matrizen Defekt eins. Anhängen der Spalte mit Einsen im ersten Block und Nullen im zweiten erhöht ihren Rang nie, also verschwindet jede gemeinsame Funktion an 0. Die Defekte hier beziehen sich auf den endlichen Körper. Vollrang dort impliziert Vollrang in Charakteristik null durch einen nichtverschwindenden Minor. Ein Rangabfall allein würde diese Übertragung nicht erlauben.

Zum Ausgangsstand gehören neben Nr. 405, 408 und Satz K die [Gegenlese der Packungen](GEGENLESE_PACKUNGEN_OPUS.md), [Halbkreuz](MDS_V1_HALBKREUZ_P11_DOT.md), [Phasenkopplung](MDS_V1_PHASENKOPPLUNG_P11_DOT.md) und die lokalen Tests von [Astra](MDS_LOKALTEST_P11_ASTRA.md) und [Opus](MDS_LOKALTEST_P11_OPUS.md). Die Zwei-Punkt-Relaxation verliert die Phasen, die lokalen Symmetrietests lassen asymmetrische Zeilen offen. Hier werden die Phasen vor jeder Mittelung verglichen. Weder die Corrádi-Vermutung noch eine Klassifikation der Zeilen wird verwendet. Keine Lean-Formalisierung oder Prioritätsprüfung.

## Was sich ergibt

1. Zwei unabhängige Relationen in Länge $p+1$ genügen für Linearität. Der Beweis erlaubt unterschiedliche Symbolkarten.
2. In einem Gegenbeispiel hätten die Punktierungen Rang 0 oder 1, der ganze Code höchstens Rang 2 und die gruppenaffinen Hüllen keine gemeinsamen Endpunkte.
3. R(p) wäre hinreichend. Offen bleibt, ob die Bijektionen unabhängige Rechtecke in dieser Zahl verhindern oder ob erst die vierte Ausgabe den Widerspruch liefert.
