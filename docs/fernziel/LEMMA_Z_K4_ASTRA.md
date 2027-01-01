# Lemma Z am Rand 4 – vier parallele Zählungen für (K4)

**Ergebnis [H, V].** (K4) und der feste Abstand bleiben offen.
Ich erhalte eine notwendige Bedingung für jedes Gegenmodell mit dem
Flächenbudget von Nr. 455. Fast jedes Paar einer divergierenden markierten
Masse braucht **gleichzeitig in vier Vierwürfeln** viele parallele
Ersatzflächen. Dabei müssen für jede Ersatzfläche **beide** vertauschten
Zwischenflächen hohe Last tragen. Dabei ziehen wir für jede durch
einen festen Blocker erklärte Richtung einen Nachbarn ab (§§1–2). Das ist ein Test an
den festen Symbolen der schweren Flächen. Er kommt ohne die Defektlisten
und ohne die Wahl der Fremdwortzeugen aus.

In der Gegenrichtung konstruiere ich in Länge $q+2$ eine gemeinsame
geradeneinfache Wortmenge mit regulären Pfadwürfeln, wachsenden Defekten,
echten Abstand-4-Paaren und vernachlässigbarem hohem Kugelmoment relativ
zur eigenen Paarbilanz. Jede positive Teilwahl ihrer vorgesehenen
Geraden hat zu viele markierte Paare. In allen vier Vierwürfeln gibt
es **keine einzige** parallele Ersatzfläche. Ein nachweisbarer Bruch
ist ein Faktor $q$ im Verhältnis von Pfadgeraden zu schweren Flächen.
Auch globale Blockierung und die sauberen Fortsetzungen fehlen.
Das Modell ist daher kein Gegenbeispiel unter den B-Eingängen.

Basis `main` nach #944, `1f4d682`. H = Handbeweis zur Gegenlese (C),
Ü = übernommen, V = offen, N = Nachrechnung (hier keine numerische
Evidenz). Keine Verwendung von M3 oder unabhängiger Polarisation.

## 1. Das Register der Zwischenflächen [H]

[Ü] Rahmen und Streichungen wie in [Nr. 465](LEMMA_Z_ABGLEICH_ASTRA.md#1-obere-zählung-im-array-hü)
und [Nr. 469](LEMMA_Z_DOPPELLOCH_WAECHTER_OPUS.md). Es gelten
$n=q+2$, $B=q^q$, $Q=B/q^2$, $|S|=B+(4+o(1))Q$,
Geradeneinfachheit und Flächenblockierung. Schreibe $\mathcal H$ für
die behaltenen schweren Flächen aus [Nr. 457 §1](LEMMA_Z_HAEUFUNG_ASTRA.md),
$a_L$ für ihre Grade. Wir benutzen
$|\mathcal H|=O(B/q)$, $\sum a_L^2=O(B)$ und
$\sum_F m_F(m_F-1)=O(qB)$ aus [Nr. 455](LEMMA_Z_GLOBAL_ASTRA.md).
Jede behaltene Fläche hat je Richtung mindestens $q/3$ besetzte
Geraden von ursprünglichem Grad höchstens zwei.

**Parallelfasern.** Für ein freies Paar $I$ und eine weitere Achse $j$
zähle in jedem $Ij$-Dreierschnitt $D$ die schweren behaltenen
$I$-Flächen, Anzahl $r=r(I,j,D)$. Dann gilt
$$
 \sum_{I,j,D} r^2=O(B).                                      \tag{1}
$$
In der Tat ist $\sum r=q|\mathcal H|$. Schreibe $I=\{i,a\}$ mit
$i<a$. Schneide $D$ bei jedem $a$-Wert in eine $ij$-Fläche $F$.
Zähle dort die besetzten brauchbaren $i$-Geraden der $r$ Flächen,
Anzahl $b_F$. Es gilt $\sum_{F\subset D}b_F\ge qr/3$ in dieser
Orientierung, also $qr^2/9\le\sum b_F^2$. Global kostet die Diagonale
höchstens $q\sum r$. Jedes geordnete Paar verschiedener solcher Geraden
in $F$ bestimmt zwei Wörter. Schon die erste Gerade lässt höchstens
zwei Möglichkeiten für $a$ zu, weil sie brauchbar ist. Für gegebenes
$a$ ist $D$ fest. Die Nebendiagonale kostet höchstens
$2\sum_F m_F(m_F-1)$. Das beweist (1), auch für unsaubere Schnitte.

**Last.** Jede $I$-Fläche $X$ ist durch ihr Außenwort bestimmt.
Ein Nachbar ist ein $E\in\mathcal H$ gleicher Orientierung in
Außenwortabstand eins. Sei $r_j(X)$ ihre Zahl bei Änderung von $j$,
$D_X=\sum_j r_j(X)$. Wähle je $X$ ein einziges Wort $w_X\in S\cap X$.
Eine Richtung $j$ mit $r_j(X)>0$ heißt erklärt, wenn eine der beiden
Geraden von $X$ durch $w_X$ in einer behaltenen schweren Fläche mit
zweiter Richtung $j$ liegt. Sei $b_X$ die Anzahl der **unerklärten
Richtungen**, ohne Vielfachheit. Insbesondere zählt ein sauberer
Nachbar in unerklärter Richtung ein Fremdwort $w_X$ in seinem
Dreierschnitt, da $X\ne E$ und beide Querflächen ausscheiden.
Unsaubere Nachbarn bleiben im Test.

Es gilt
$$
 \sum_X D_X=O(qB),\qquad
 \sum_X\#\{j\text{ erklärt an }X\}^2=O(qB),\qquad
 \sum_{X,j}r_j(X)^2=O(qB).                                  \tag{2}
$$
Die erste Summe ist $q(q-1)|\mathcal H|$. Für die zweite reichen
die beiden Geradengrade und höchstens $n-1$ Flächen pro Gerade.
Die dritte folgt aus (1) durch die $q$ möglichen Stellen einer Faser.

Für festes $K$ gilt damit
$$
 \sum_{X:b_X\le K}D_X^2
 \le O_K(qB)+
 2\sum_{X:b_X\le K}\Big(\sum_{j\text{ erklärt}}r_j(X)\Big)^2 .
$$
Hier ist Vorsicht nötig. (2) alleine kontrolliert das Produkt von
Erklärungszahl und Faserdicke nicht. Wir verwenden deshalb im Folgenden
die präzise Last
$$
 H_X=b_X+\sum_j(r_j(X)-1)_+ .
$$
Für sie gilt **ohne Zusatzannahme**
$$
 \sum_{H_X\le K}D_X^2=O_K(qB),                              \tag{3}
$$
denn $D_X=H_X+\#\{j\text{ erklärt}\}$ und $\sum H_X\le\sum D_X$.
Der Abzug betrifft genau einen Nachbarn je erklärter Richtung.
Mehrfachheit in unsauberen Fasern bleibt ausdrücklich ein möglicher Preis.

## 2. Simultane Bedingung an vier Vierwürfeln [H]

Nimm ein geordnetes markiertes Paar nach
[Nachtrag 432 §2](LEMMA_Z_STREUUNG_OPUS.md), Mitten $i,j$,
Enden $a,b$ und $c,d$, Schnittpunkt $y$. Wähle
$u\in\{a,b\}$, $v\in\{c,d\}$. Im Vierwürfel $W$ durch $y$ mit
freien Paaren $I=\{i,u\}$ und $J=\{j,v\}$ liegen die beiden
Pfadflächen $E,G$ dieser Orientierungen. Zähle alle behaltenen
Flächen beider Orientierungen in $W$, Anzahlen $r,s$. Wähle die
zahlreichere Seite (Gleichstand lexikographisch), etwa $I$.

Für jede $I$-Fläche $E'$ in $W$, deren feste $J$-Werte in **beiden**
Stellen von denen von $E$ abweichen, gibt es genau zwei Zwischenflächen
$X,X'$ der Orientierung $I$. Ihre festen Paare sind die beiden
Mischungen der Werte von $E,E'$. Nenne $E'$ zulässig, wenn
$H_X,H_{X'}>K$. Bei Wahl von $J$ vertausche die Rollen.

**Satz.** Für feste $K,l$ kosten markierte Paare, bei denen auch nur
eine der vier Wahlen weniger als $l$ zulässige Ersatzflächen hat,
$O_{K,l}(qB)$. Das gilt auf jeder Punktmenge und für jede Auswahl $M$.

*Beweis.* Summiere über $W$ und geordnete Zerlegungen in zwei Paare.
Es gilt $\sum(r+s)=O(q^2|\mathcal H|)=O(qB)$. Jede Kreuzung
$(E,G)$ bestimmt $y$ und bis auf konstant viele Möglichkeiten beide
Geraden, denn die Mitten sind aus je zwei Achsen zu wählen.
Auf der größeren Seite kostet eine erfolglose Fläche $E$ daher
höchstens konstant mal $s\le r$. Schreibe $r$ als Summe über
alle möglichen $E'$. Pro erfolglosem $E$ kosten Gleichheit und
zulässige Partner höchstens $1+l$. Partner mit genau einer Abweichung
kosten insgesamt $O(q\sum r(I,j,D)^2)=O(qB)$, da die zweite
Achse des festen Paares frei gewählt werden darf. Bei zwei Abweichungen
und einer zu kleinen Last buche auf eine solche Zwischenfläche.
Dort bestimmt das geordnete Nachbarpaar bereits beide Änderungsachsen,
also auch $W$ und die Zerlegung. (3) bezahlt alle Buchungen.
Die Vereinigung über die vier Wahlen ändert nur die Konstante. $\square$

Damit genügt für (K4) eine Schranke $O(qB)$ auf die Zahl der
verbleibenden Kreuzungen für **ein** festes $K,l$. Insbesondere kann
man vor dem Test auf Markierungen die Geraden durch beliebige
Schnittpunkte komplementärer schwerer Flächen ersetzen und die
Bedingung in einem Vierwürfel testen, sofern man diese stärkere
Schranke beweisen kann. Die simultane Version behält mehr Information.
Bei divergierender Masse kann man $K,l$ gemeinsam langsam wachsen
lassen. Ecken kosten schon $O(q|M|)$, daher gilt die Notwendigkeit
auch für die echten Fremdwortpaare aus MP. Der Vierwürfel hier hat
zwei Mitten als Achsen und ist **verschieden** vom Vierwürfel der
vier Differenzachsen der Zeugen.

## 3. Gegenversuch mit gemeinsamer Wortmenge [H]

**Parameter.** Sei $p$ eine ungerade Primzahl, $m=\lfloor p^{1/5}\rfloor$,
$g=\lceil m^{9/10}\rceil$, $q=p+4pg$, $h_0=2pg$.
Es gibt $m$ Mitten und zwei disjunkte Achsenlisten $A,B'$ mit je
$pg$ Achsen, indiziert durch $(s,u)\in\mathbb F_p\times[g]$.
Restachsen bis $q+2$ bleiben null. Das Alphabet besteht aus
$P=\mathbb F_p$ und zwei gewöhnlichen Hälften $O_0,O_1$ zu $h_0$
Symbolen, jeweils zyklisch nummeriert.

Eine Gerade $L$ hat Mitte $i\in[m]$, außen an den übrigen Mitten
eine injektive Liste $z$ aus $P^*=P\setminus\{0\}$ und sonst Nullen.
Sei $N=m(p-1)_{m-1}$ ihre Anzahl (fallende Fakultät).
Setze $s=\sum z_k$, $t=\sum k z_k$ in $\mathbb F_p$.
Wähle die beiden Enden $a=A(s,u)$ und $b=B'(s,v)$ wie folgt.

Verbinde zwei Geraden verschiedener Mitten, wenn sie sich schneiden
und dasselbe $s$ haben. Am Schnitt müssen die beiden Mittensymbole
gleich sein. Jede Gerade hat höchstens $m-1$ Nachbarn, einen je
andere Mitte. Vergib in fester Reihenfolge ein gleichverteilt zufälliges
Paar $(u,v)\in[g]^2$ unter Ausschluss der bereits an Nachbarn
verwendeten Paare. Für zwei verschiedene Geraden ist die Wahrscheinlichkeit
gleicher Paare höchstens $1/(g^2-m)$, durch Konditionieren beim
späteren Schritt. Sei $e$ die Parität der Liste, die an Stelle $i$
ein neues kleinstes Zeichen und sonst $z$ enthält, relativ zur
sortierten Liste. Benachbarte Geraden haben entgegengesetzte Parität,
da nur das neue Zeichen mit einem anderen vertauscht wird.

**Wörter.** Im Tripel $(i,a,b)$ setze bei festem Außenwort von $L$
die folgenden vier Gruppen ein. In den ersten drei Zeilen verknüpfe
die beiden gewöhnlichen Hälften in der angezeigten Reihenfolge durch
die zyklische Verschiebung um den ganzzahligen Vertreter von $t$.
$$
\begin{array}{c|ccc}
 &i&a&b\\\hline
 1&O_0&O_e&0\\
 2&O_1&0&O_e\\
 3&0&O_{1-e}&O_{1-e}\\
 4&x&x&\pi_L(x)\quad(x\in P^*)
\end{array}
$$
Die $\pi_L$ sind unabhängige uniforme Permutationen von $P^*$.
Die Wortmenge ist die Vereinigung aller Gruppen aller Geraden.

**Abstände.** Zwischen verschiedenen gewöhnlichen Gruppen (Zeilen
1–3, auch über Geraden hinweg) ist der Abstand mindestens drei.
Hier sind die Details.

* Bei gleicher Mitte und verschiedenen Kontexten unterscheidet
  sich mindestens eine weitere Mitte. Verschiedene Zeilentypen
  unterscheiden sich zusätzlich an der Mitte und mindestens einem
  Ende. Bei gleichem Typ kosten verschiedene benutzte Achsen einer
  Liste zwei Stellen. Bleiben die benutzten Achsen gleich, so ist
  $s$ gleich. Zwei verschiedene Kontexte unterscheiden sich dann
  mindestens zweimal, bei genau zwei Stellen ist $t$ verschieden
  (die beiden Indizes sind verschieden modulo $p$). Die verschobenen
  Matchings haben kein gemeinsames Wertepaar.
* Bei verschiedenen Mitten unterscheiden sich beide Mittensymbole
  von den dort jeweils speziellen Nichtnullwerten der anderen
  Liste. Für Abstand zwei müssten alle übrigen Werte übereinstimmen.
  Das erzwingt denselben Typ und mindestens eine gemeinsame Endachse,
  somit dasselbe $s$. Die Geraden sind benachbart und die verwendeten
  Hälften an der gemeinsamen Achse disjunkt.
* Innerhalb eines Kontexts sind die drei Zeilen paarweise in allen
  drei Stellen verschieden. Zeile 4 hat gegenüber jeder gewöhnlichen
  Zeile mindestens drei Unterschiede, an einer Mitte und in beiden
  Endlisten.

Für zwei Wörter aus Zeile 4 schreibe $y,y'$ für ihre Mittentupel.
Bei $y=y'$ gibt es höchstens zwei Darstellungen, da nach Weglassen
der jeweiligen Mitte der Rest injektiv ist. Bei zwei Darstellungen
ist der wiederholte Wert gleich, also auch $s$. Die Endpaare sind
durch die Färbung verschieden und kosten mindestens zwei Stellen.
Bei Abstand eins der Tupel wäre für Wortabstand eins Übereinstimmung
beider Endlisten nötig. Dann stimmen $s,x$ überein, im Widerspruch
zu $\sum y_k=s+x$. Damit ist die Menge geradeneinfach.

**Kugelpreis.** Sei $R$ die Zahl geordneter Abstand-2-Paare aus
Zeile 4. Für Abstand eins der Tupel und Wortabstand zwei müssen
die Endachsen gleich sein, $x\ne x'$ und die beiden Permutationswerte
gleich. Für Abstand zwei der Tupel müssen sogar beide Endeinträge
übereinstimmen. In beiden Fällen ist $s=s'$. Pro Ausgangswort
gibt es höchstens $O(m^3p)$ Kandidaten. Bei Tupelabstand eins
wähle Änderungsstelle, Wert und zweite Mitte. Bei Abstand zwei
wähle beide Stellen und zweite Mitte, dann einen Wert, der andere
folgt aus der gleichen Summe. Innerhalb derselben Gerade ist
Wortabstand zwei ausgeschlossen. Daher
$$
 \mathbb E R\le N(p-1)\left(1+O\left(\frac{m^3p}{(g^2-m)(p-1)}\right)\right).
$$
Diese grobe Zählung lässt sich um den nötigen Faktor $m$ verbessern.
Bei zwei Änderungen ist $x'=x$ fest. Liegt die neue Mitte außerhalb
der Änderungen, gibt es höchstens zwei Positionen für sie. Liegt
sie darin, ist einer der neuen Werte bereits fest. Die Zahl ist
also $O(m^2p)$, wie schon bei einer Änderung. Somit
$$
 \mathbb E R=O(Np(1+m^2/g^2))=o(qN)
$$
wegen $m^2/g^3\to0$. Fixiere eine Realisierung mit dieser Schranke.
In jeder Einheitskugel sitzen höchstens zwei gewöhnliche Wörter,
da alle aus demselben Matching stammen müssten. Bei wenigstens
drei Treffern sind alle aus Zeile 4. Jedes Abstand-2-Paar besitzt
genau zwei gemeinsame Kugelzentren. Folglich
$$
 \sum_{h(y)\ge3} h(y)^2=O(R)=o(qN),\qquad
 \sum_y\binom{h(y)}2=3Nh_0(h_0-1)+R.
$$
Dies ist die echte Kugelidentität, aber die Hauptmasse ist
$\Theta(q^2N)$, während bei $N\asymp B$ am Rand nur $O(qN)$
verfügbar wäre.

**Pfadprüfung.** Jede Fläche mit mindestens zwei gewöhnlichen
Wörtern ist eine der drei angegebenen Matchingflächen, da die
beiden Differenzachsen die Fläche bestimmen. Eine Fläche allein
mit Wörtern der Zeile 4 hat höchstens $p$ Wörter durch
Geradeneinfachheit. Im Pfadwürfel kann eine fremde gewöhnliche
Gruppe nur bei gleicher Mitte liegen (sonst steht außen ein
gewöhnlicher Wert oder eine Null an einer weiteren Mitte), dann
ist der Kontext derselbe. Ein fremdes Wort der Zeile 4 bräuchte
beide gleichen Endachsen und dasselbe Mittentupel wie eine
Darstellung im Würfel, ausgeschlossen durch die Färbung.
Somit sind die drei Flächen genau die schweren, mit je $h_0$
Wörtern. Jede der drei Koordinaten nimmt alle Werte an, also sind
alle Flächen im Würfel blockiert. Es gilt $k_U=h_0-1$ und die
Regularität exakt bis auf $|h_0/q-1/2|=o(1)$ beim Flächenmaß
(bzw. zusätzlich $1/q$ bei $k_U/q$). Die Gerade ist leer vom
Grad zwei, $\Delta_i=P$, Ecke null. Die $p-1$ echten Zeugen haben
alle drei Lochachsen.

Bei injektivem Mittentupel in $P^*$ und sonst Nullen treffen
genau $m$ vorgesehene Geraden zusammen, mit paarweise verschiedenen
$s$ und damit disjunkten Tripeln. Es gibt keinen Kugeltreffer,
also $T=J=0$ und $U=Z$ für diese Auswahl. Jede Gerade hat
$p-m+1$ solche Punkte. Für jede Teilwahl von $\Omega(N)$ Geraden
liefert Cauchy auf den $(p-1)_m=N(p-m+1)/m$ Punkten nach
Diagonalabzug $\Omega(Npm)=\omega(qN)$ geordnete Paare.
Auch nach einer Schwelle $\kappa\sum Z=O(qN)$ gehen dort nur
$O(qN)$ Paare bei $Z\le2\kappa+4$ verloren. Dies ist ein Test
der Paarzahl, keine Behauptung über die Wächterverteilung.

Im Vierwürfel aus §2 muss jede parallele $iu$-Fläche den festen
Wert an $v$ null lassen. Das Ende $u$ legt $s$ fest, damit auch
den einzigen variablen Kontextwert an $j$. Dasselbe gilt umgekehrt.
Somit $r=s=1$ (hier Anzahlen). Jede der $3N$ schweren Flächen ist
privat für ihren Pfad, schon die Null an der dritten Achse bzw.
die beiden Endindizes und das äußere Mittentupel bestimmen ihn
(bei Typ 3 ist die Null die einzige Null unter den Mitten).
Erweiterungen einer Typ-1-Fläche um unbenutzte Restachsen haben
keine schweren Querpartner. Deren Zahl ist $q+2-m-2pg=\Theta(q)$.
Auch Flächen mit einer festen Restachse ungleich null bleiben leer.
Damit scheitern die globale Blockierung, die Fortsetzungsforderung
aus Nr. 460 §5.3 und das Flächenbudget unabhängig voneinander als
Prüfungen. Keine dieser Forderungen wird für den Schluss gelockert.

## 4. Gegenproben und Abbruch

[Ü/H] Vergleich nach [Nr. 466](../THEOREMS.md) und
[Nachtrag 432 §6](LEMMA_Z_STREUUNG_OPUS.md).

| Modell | Prüfung der Zählung und des Gegenversuchs |
|---|---|
| [GK und GP](LEMMA_Z_RC_DOPPELLOCH_DOT.md) | In vier Dimensionen existiert kein Paar disjunkter Tripel. Selbst bei vielen parallelen Flächen hat eine Zwischenfläche nur zwei Änderungsrichtungen. In GK bilden die Parallelstellen ein Matching, also $H_X\le2$. Der Beweis zahlt solche Paare über (3). GP braucht keine zusätzliche Regularitätsannahme. §3 benutzt dagegen wachsende Mittenzahl. |
| [TW und R](LEMMA_Z_AGREEMENT_DOT.md) | Symbolports allein liefern weder den gemeinsamen Blocker in (2) noch die brauchbaren besetzten Geraden für (1). R testet einen Anker. Die vier gleichzeitig benötigten Orientierungen und ihre Kugelbilanz folgen daraus nicht. |
| [KM](LEMMA_Z_KONTEXT_SCHATTEN_DOT.md) | Kompatible Marginalen liefern keine Wahl tatsächlicher Wörter auf allen Zwischenflächen mit denselben Geradengraden. Schon der Test $R_*=o(B)$ aus Nr. 466 scheitert. In §3 existieren wirkliche Wörter, jedoch keine blockierenden Marginalen. |
| EW | Das numerische Modell aus [RCH §5](LEMMA_Z_RC_DOPPELLOCH_DOT.md) hat keine globale Blockierung. Es gibt keinen Schluss von einem gekappten Moment auf (3) ohne die realisierten Geraden. |
| [Schichten 416](LEMMA_Z_PORTKOPPLUNG_ASTRA.md) und [425](LEMMA_Z_ABGLEICH_ASTRA.md) | In 416 fehlen bereits die gemeinsamen festen Werte für $W$. In 425 ist die geometrische Zählung möglich. Die schichtweisen Belegungen liefern keine gemeinsame Kugelbilanz für (1) und (2). Die besetzten Geraden häufen sich auf derselben Skala ($T\asymp U$ im Häufungsmechanismus). §3 trennt diese Kosten und scheitert stattdessen an der Zahl privater Flächen. |

**Resthürde [V].** Beschränke auf die gestreuten Punkte nach ST und
TA-Z, mit der Korrektur aus [Nachtrag 431](GEGENLESE_KERN_DOPPELLOCH_HELIUM.md).
Es reicht, für feste $K,l$ die markierten Kreuzungen mit den vier
gleichzeitigen Ersatzbedingungen aus §2 durch $O(qB)$ zu beschränken.
Die neue notwendige Bedingung lässt sich vor der Zeugenwahl prüfen.
Sie verlangt an beiden Mischungen hohe Last, aber die Ersatzflächen
verschiedener Achsenwahlen müssen bislang weder übereinstimmen noch
selbst markierte Paare erzeugen. Insbesondere fehlt ein Preis für die
Wiederverwendung zweier hoch belasteter Zwischenflächen, einschließlich
der Mehrfachheiten in unsauberen Fasern. (2) kontrolliert nur einzelne
Fasern. Das Modell aus §3 erreicht diese Wiederverwendung überhaupt
nicht. Hier endet der Versuch in beiden Richtungen.

Auch ein solcher Preis würde zunächst nur den Z-Teil liefern. Für
den bedingten Abstandsschluss nach Nr. 469 ist (DS) mit „für
mindestens eine Richtung $i$“ im Erfassungstest bzw. auf der
bereinigten Auswahl zu verwenden, zusätzlich
$\sum_{\mathrm{Acc}(M)}J_M^2=O(qB)$. Weder diese Zusatzschranke
noch $d\ge(4+c)Q$ wird hier behauptet.
