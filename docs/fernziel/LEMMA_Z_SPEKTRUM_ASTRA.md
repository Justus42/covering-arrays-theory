# Lemma Z · Lageanalyse und Ausschluss einer Klasse von Produktkonstruktionen

## Ergebnis zuerst

**[O] Lemma Z ist offen.** Für geradeneinfache blockierende Mengen
$S\subseteq[q]^{q+2}$ ist weder $d/Q\to\infty$ allgemein bewiesen
noch eine Folge mit $d=O(Q)$ gefunden. Es gibt keinen neuen Schluss
für R3 bei $t=q$.

**[H] Fortsetzung zu Priorität 1.** Der [ausgeführte Angriff auf Satz A](LEMMA_Z_PROJEKTION_ASTRA.md)
trennt die Wahl je Wort von der gemeinsamen Wahl. Bei $d/Q\to4$
tragen $t$ disjunkte Klassen je Projektion optimal
$(1+o(1))\min(2t/q,1)$ der Kugelzählung. Selbst bei beliebig vielen
Achsengruppen der Größe mindestens zwei und $o(q)$ Symbolteilen
bleibt das Gewicht aus Satz A dann $o(D)$. Für jedes feste $C$ gibt
es einen Ausschluss über lokale Verschiebungen in §6 der Fortsetzung.

**[H] Teilsatz.** Schreibe $q=rs$ mit einer Primzahlpotenz $r$ und
einer ganzen Zahl $s\ge1$. Erlaube in jeder Spalte eine eigene Umbenennung
der Symbole als $(u_i,v_i)\in\mathbb F_r\times[s]$. Es gelte

$$
 (u,v)\in S\quad\Longleftrightarrow\quad
 \sum_{i=1}^{q+2}u_i a_i\in W_v,\qquad
 a_i\in\mathbb F_r^3,\quad W_v\subseteq\mathbb F_r^3.                 \tag{P}
$$

Die Mengen $W_v$ dürfen für **jedes vollständige Wort** $v$ beliebig
gewählt werden. Dann gilt mit absoluter Konstante

$$
 \boxed{d/Q=\Omega(q^{1/3}).}
$$

Für $r=s=\sqrt q$ gilt sogar $d/Q=\Omega(\sqrt q)$.
Nur die erste Komponente hat eine Rangbeschränkung. Insbesondere erfasst
(P) auch Konstruktionen, die für die zweite Komponente einen eigenen
linearen Raum beliebiger Dimension vorsehen. Der Fall $s=1$ gehört schon
zu den bekannten Ausschlüssen für kleinen Korang.

**[H] Zwei allgemeinere Aussagen.** Satz A gilt ohne (P), sogar bei
primem $q$. Er begrenzt, wie viel der Kugelzählung auf dicht besetzten
Klassen in Teilwürfeln liegen kann. Nach (6a) und Satz B hat ein mögliches
Fensterarray zu jeder Menge (P) mindestens $(1-o(1))B/q$ symmetrische
Differenz. Für $s=o(q^{1/3})$ sind sogar mindestens $(1-o(1))B$
Änderungen nötig.

Astra · Basis [main cff8604](https://github.com/Justus42/covering-arrays-theory/commit/cff8604a790955fe63927f03c5ea67f721ca5c47) ·
[H] Handbeweis C, Fremdgegenlese offen · [R] endliche Rechnung ·
[Ü] übernommener Eingang · [O] offen. Außerhalb der Stufen.

## 1. Lage und Wahl der Angriffe

Es seien $n=q+2$, $B=q^q$, $Q=B/q^2$, $N=|S|=B+d$, $c=d/Q$,
$J=\binom n2$. Jede Koordinatengerade trifft $S$ höchstens einmal,
jede Koordinatenfläche mit zwei freien Achsen mindestens einmal.
Es gibt $B$ Flächen pro Orientierung, also für $m_F=|F\cap S|$,
$e_F=m_F-1$ stets $\sum_{F\parallel ij}e_F=d$. Schreibe
$h(y)=|S\cap B_1(y)|$ und $D=\sum_y(h(y)-1)_+$. Die Zählung
[Nr. 449, (0)](LEMMA_Z_ANKERKOPPLUNG_OPUS.md) ergibt

$$
 D=(q-1)B+(q^2+q-1)d+|\{y:h(y)=0\}|.                              \tag{1}
$$

| Weg | Befund | Konsequenz für die Priorität |
|---|---|---|
| Feste Würfel [Ü] | [Nr. 315](R3_TQ_ECKE_ASTRA.md) gibt $4-o(1)$. [Nr. 451](LEMMA_Z_KAPPA_R_ASTRA.md) begrenzt den Vorfaktor aus der Hierarchie bei festem Rang auf 4. | Keine weitere einzelne Würfelkonstante berechnen. |
| Spektrum [Ü, R] | Die nachgerechnete Projektion in §6 liefert denselben Mechanismus wie [Glied, §§1–5](LEMMA_Z_GLIED_ASTRA.md), einschließlich der Hürde durch seltene Häufungen. | $4+\Omega(q^{-1/2})$ ist bereits bekannt. Selbst ein fester Abstand zu 4 ließe größere feste $C$ offen. |
| Rand $c\to4$ [Ü] | [#909, §§3–5](https://github.com/Justus42/covering-arrays-theory/blob/f82729a/docs/fernziel/LEMMA_Z_GLOBAL_ASTRA.md) führt unter einer zusätzlichen Konzentrationsbedingung auf Oktaeder in den Achsentripeln. | Die Bedingung ist offen. Keiner der folgenden Beweise benutzt #909. |
| Konstruktion [Ü, H] | Der [Fermat-Bau](LEMMA_Z_KOPPLUNG_ASTRA.md) betrifft einzelne Schichten bei anderer Überschussgröße. Der Versuch hier trennt Koordinatensymbole in zwei Komponenten und lässt eine Komponente die Schnitte koppeln. | (P) scheitert für jedes feste $C$. Die Rechnungen benutzen alle Achsen der Projektion zugleich. |
| Beweis für alle $C$ [Ü, H] | [Nr. 448](LEMMA_Z_ZE_OHNE_LIFT_ASTRA.md) verlangt fast überall großes $D(T)$ und begrenzt den Beitrag einzelner Geraden. | Vorrang hat die Frage, **an welchen Wörtern** diese Beiträge sitzen. Satz A gewichtet genau diese Wörter. |

## 2. Satz A · Ein gewichteter Test in jeder gelöschten Spalte [H]

Lösche Spalte $j$ und nenne das Bild $A_j$. Die Projektion ist injektiv.
Jede $i$-Gerade im Bildraum trifft $A_j$, ihre Belegung ist $m_F$ der
entsprechenden $ij$-Fläche. Für $x\in S$, $i\ne j$ setze

$$
 \gamma_{ji}(x)=
 \sum_{x'\in (S\cap F_{ij}(x))\setminus\{x\}}
 \frac1{h(x_{j\leftarrow x'_j})}.
$$

Zwei verschiedene Wörter der Fläche unterscheiden sich in beiden
freien Stellen. Der Zwischenpunkt im Nenner hat daher mindestens zwei
Treffer. Bei $h\ge2$ entstehen an ihm $h(h-1)$ geordnete Paare.
Für festes $x,j$ sind höchstens $q-1$ Zwischenpunkte möglich, an jedem
zählen wir $(h-1)/h$. Somit

$$
 \sum_{x,j,i\ne j}\gamma_{ji}(x)=D,\qquad
 \sum_{i\ne j}\gamma_{ji}(x)\le q-1,\qquad
 \gamma_{ji}(x)\le e_{F_{ij}(x)}/2.                               \tag{2}
$$

Zerlege für jedes $j$ die anderen Achsen in $g_j$ Gruppen $G$. In
jeder Gruppe wähle eine Referenzachse $k\in G$. Für jede Achse von $G$
zerlege ihre Symbole in höchstens $s_*$ Teile. Fixiere alle Stellen
außerhalb $G$ im Bildraum und je einen Teil innerhalb. Dies definiert
einen Kasten $U$. Die Zerlegungen sind pro $j,G$ fest.

Sei $K_U$ die Zahl der $k$-Geradenstücke im Kasten, also das Produkt
der Seitenlängen außer der $k$-ten. Zerlege $U$ beliebig in Klassen $Z$,
die jede achsenparallele Gerade höchstens einmal treffen. Zum Beispiel
kann man lokale Symbolnummern modulo der längsten Seitenlänge addieren
und nach dem Wert färben. Dann $|Z|\le K_U$. Für $x$ mit Bild in $Z$ setze

$$
 w_{jG}(x)=|A_j\cap Z|/K_U\in[0,1].
$$

**Satz A.** Für jede solche Wahl, auch nach Kenntnis von $S$, gilt

$$
 \boxed{\displaystyle
 \sum_{j,G}\sum_{x\in S}w_{jG}(x)\sum_{i\in G}\gamma_{ji}(x)
 \ \le\ d\left((q-1)\sum_j g_j+s_* J\right).}                     \tag{3}
$$

**Beweis.** Schreibe $a_U=|A_j\cap U|$. Ersetze in $w$ den Nenner
durch $\max(K_U,a_U)$ und nenne das Ergebnis $b$. Die Summe der
$b$-Werte der **Klassen** eines Kastens ist höchstens eins. Ferner

$$
 \sum_{x:\,x_{\hat j}\in U}(w-b)\le(a_U-K_U)_+,\qquad
 \sum_U(a_U-K_U)_+\le d.                                         \tag{4}
$$

Die erste Schranke folgt aus $w\le1$ und dem gemeinsamen Skalierungsfaktor.
Für die zweite summiere den positiven Überschuss jedes einzelnen
$k$-Geradenstücks über eins. Die Stücke einer ganzen Geraden mit
$m$ Treffern kosten zusammen $m$ minus die Zahl nichtleerer Stücke,
also höchstens $m-1$. Hier ist wesentlich, dass $k$ für die ganze
Gruppe fest bleibt. Mit (2) kostet das Ersetzen höchstens $(q-1)d$
je Gruppe.

Auf einer $i$-Geraden für $i\in G$ liegen je Stück alle Treffer in
verschiedenen Klassen. Daher ist die Summe von $b$ über die Treffer
der ganzen Geraden höchstens $s_*$. Nach (2) kostet sie höchstens
$s_* e_F/2$. Summiere über alle Geraden und alle $n(n-1)$ geordneten
Achsenpaare. Das gibt (3). $\square$

**Folge ohne Strukturannahme.** Ziehe $(x,j,i)$ mit Wahrscheinlichkeit
$\gamma_{ji}(x)/D$. Bei $d\le CQ$ gilt für jede Wahl

$$
 \mathbb E_\gamma w_{jG(i)}(x)
 \le \frac C{q^2}\left(\sum_j g_j+\frac{s_*J}{q-1}\right).
                                                                    \tag{5}
$$

Sind im Mittel $o(q)$ Gruppen pro Spalte nötig und $s_*=o(q)$, dann
liegt für jede feste positive Dichteschwelle nur $o(1)$ der Masse
darüber. Das gilt auch für das Maximum des Erwartungswerts über die
zulässigen Wahlen bei vorgegebenen Budgets. Ein punktweises Maximum
innerhalb des Erwartungswerts ist damit nicht abgeschätzt.

## 3. Anwendung auf den Konstruktionsversuch [H]

Bei (P) sind die $a_i$ ungleich null, sonst verletzt jede besetzte
Faser die Geradeneinfachheit. Sind zwei proportional, so hat jede
getroffene Fläche dieser Orientierung mindestens $r$ Wörter, da schon
bei festen beiden zweiten Komponenten jedes erreichte Syndrom $r$
Urbilder besitzt. Dann $c\ge(r-1)q^2$. Sonst sind die Spalten
projektiv verschieden und wegen $q+2>r+1$ ist der Rang drei.
Insbesondere $q+2\le r^2+r+1$.

Bilde für festes $j$ Gruppen nach der Ebene
$\langle a_j,a_i\rangle$. Das sind höchstens $r+1$ Gruppen. Zerlege
jede Achse der Gruppe nach $v_i$, also $s_*=s$. Im zweidimensionalen
Quotienten modulo $\langle a_j\rangle$ liegen die Bilder aller
$a_i$ der Gruppe in derselben eindimensionalen Richtung, keines ist
null. Färbe den Kasten nach dem Bild von $\sum_{i\ne j}u_i a_i$ in
diesem Quotienten. Die $r$ Klassen haben jeweils Größe $K_U$, da
jede Stelle der Gruppe die Farbe bijektiv durchläuft.

Eine Farbe liegt ganz in $A_j$ oder ganz außerhalb. Denn die Wahl
von $u_j$ durchläuft genau die fehlende Nebenklasse, und die zulässigen
$v_j$ kann man für die ganze Farbe zugleich testen. Also $w=1$ auf
allen Treffern. Aus (1) und (3) folgt

$$
 \boxed{\displaystyle c\ge
 \frac{q^2(q-1)}{(q-1)n(r+1)+sJ}.}                                \tag{6}
$$

Das gibt $\Omega(q/(r+s))$ und beseitigt bereits jeden Fall, in dem
beide Faktoren wachsen. Die gleiche Rechnung greift, wenn nur die
einzelnen Bilder $A_j$ solche Klassenzerlegungen mit $w=1$ besitzen,
selbst bei unterschiedlichen Konstruktionen je $j$.

### Wie weit reicht eine Reparatur? [H]

Sei $S'$ eine beliebige Menge der Form (P), die selbst keine
Blockierungs- oder Abstandsbedingung erfüllen muss. Sei
$E=|S\triangle S'|$. Bei zwei abhängigen Spalten ist in dieser
Orientierung die Besetzung jeder Fläche in $S'$ durch $r$ teilbar.
Mindestens $B-d$ Flächen enthalten genau ein Wort von $S$, also
$E\ge B-d$. Dies umfasst Nullspalten. Bei projektiv verschiedenen
Spalten gilt

$$
 D\le d\big((q-1)n(r+1)+sJ\big)+n(q-1)E.                           \tag{6a}
$$

Zum Beweis fasse im Bild nach Löschen von $j$ alle Wörter mit gleichem
$v_{\hat j}$ und gleicher Prüfsumme modulo $\langle a_j\rangle$
zusammen. Jede solche Klasse hat $K=r^{n-3}$ Wörter. Sei $w_j$ der
besetzte Anteil einer Klasse in $A_j$. Dieses Gewicht ist jetzt für
**alle Gruppen gleichzeitig** dasselbe. Das Bild $A'_j$ von $S'$
ist eine Vereinigung ganzer Klassen. Eine Klasse mit $m$ Treffern
verliert bei Gewichtung mit $w_j$ höchstens
$m(1-m/K)\le\min(m,K-m)$ an Masse. Daher

$$
 \sum_{x\in S}(1-w_j(x))\le |A_j\triangle A'_j|\le E.
$$

Mit (2) kostet das höchstens $(q-1)E$ je $j$.

Für jede Gruppe $G$ bündle die Klassen entlang der gemeinsamen
Bildrichtung ihrer Spalten, bei unverändertem $v_{\hat j}$. Jedes
Bündel besteht aus $r$ Klassen und ist zugleich die disjunkte
Vereinigung von $K$ Stücken von $k$-Geraden mit festem $v_k$.
Jedes solche Stück trifft jede Klasse des Bündels genau einmal.
Dasselbe gilt für alle $i\in G$. Damit greift der Beweis von
(3)–(4) mit Bündeln anstelle der Kästen. Dies ergibt (6a).

Im Fenster folgt $E\ge(1-o(1))B/q$, sobald $r,s\to\infty$.
Für kleine $s$ folgt in §4 sogar ein Abstand der Größenordnung $B$.
Somit gilt die schwächere Schranke $(1-o(1))B/q$ für **alle**
Faktorisierungen, durch Trennung bei $s=q^{1/4}$ und die projektive
Punktzahl.

## 4. Satz B · Kollisionen bei kleiner zweiter Komponente [H]

Beginne mit **beliebigem** $S$ und einer Umbenennung wie in (P).
Die $a_i$ seien projektiv verschieden. Für festes $v$ und $z\in\mathbb F_r^3$
bezeichne $p_v(z)$ den von $S$ besetzten Anteil der $r^{n-3}$ Wörter
mit erster Prüfsumme $z$. Setze

$$
 \mu_0=r/s^2,\quad \mu=\mathbb E_v\sum_z p_v(z)=\mu_0(1+c/q^2),
 \qquad t_v(z)=(2p_v(z)-1)_+,\quad \nu=\mathbb E_v\sum_z t_v(z).
$$

**Satz B.** Für gleichverteiltes $v$ gilt

$$
 (n-r-1)\nu(\nu-1)\ \le\
 2(r-1)J\mu_0 c/q^2.                                              \tag{7}
$$

Bei (P) gilt dies mit Faktor eins anstelle von zwei und $\nu=\mu$.
Der kleinste symmetrische Unterschied mit einem Modell (P) bei
festen Spalten und Umbenennungen beträgt $B(\mu-\nu)/\mu_0$.

**Beweis.** Fixiere ein Paar $i,j$, die übrigen $v$-Symbole und eine
affine Nebenklasse $L$ von $\langle a_i,a_j\rangle$. Dann ist

$$
 M_L=\sum_{v_i,v_j}\sum_{z\in L}p_v(z)\ge1.
$$

Das ist die mittlere Belegung der entsprechenden $ij$-Flächen. Unter
den übrigen $u$-Symbolen liefern genau $r^{n-3}$ Belegungen die
gewählte Klasse modulo der Ebene. Jede ergänzt sich bei festen
$v_i,v_j$ zu jedem $z\in L$ eindeutig. Die Summe aller $M_L-1$
bei festem Paar beträgt daher $d/r^{n-3}=s^n\mu_0c/q^2$.

Für festes vollständiges $v$ summiere in $L$ über geordnete verschiedene
$z,z'$ die Produkte $t_v(z)t_v(z')$. Höchstens $r$ Gewichte sind
positiv. Tatsächlich hat jede Gerade parallel zu $a_i$ Gesamtgewicht
in $p_v$ höchstens eins, durch Mittelung der Geradeneinfachheit.
In der Ebene gibt es $r$ solche Geraden. Ist die Zahl positiver
Gewichte $b\ge2$, gilt

$$
 \sum_{z\ne z'\in L} t_v(z)t_v(z')
 \le (r-1)\sum_{z\in L}t_v(z)
 \le 2(r-1)\left(\sum_{z\in L}p_v(z)-1\right).
$$

Im zweiten Schritt werden $b$ Einheiten abgezogen. Bei $b<2$
ist die linke Seite null, man verwendet rechts den positiven Teil.
Die Summe dieser positiven Teile über $v_i,v_j$ ist höchstens $M_L-1$.
Bei binären $p_v$ genügt direkt $b(b-1)\le(r-1)(b-1)$ für $b\ge1$.

Andererseits liegt jede von null verschiedene Differenz $z-z'$ in
mindestens $n-r-1$ der Spaltenebenen, mit Vielfachheit der Paare.
Ist die Richtung eine Spalte, reichen schon ihre $n-1$ Partner.
Sonst verteile die $n$ Spalten auf die $r+1$ projektiven Geraden
durch diese Richtung. Jede Gruppe der Größe $b>0$ liefert
$\binom b2\ge b-1$ Paare. Somit zählen wir jedes Produkt entsprechend
oft. Mit $T_v=\sum_z t_v(z)$ ist die Summe über verschiedene Punkte
mindestens $T_v^2-T_v$. Mittelung und Jensen liefern (7).
Für die Distanz wählt man in jeder Faser die Mehrheit und benutzt
$\min(p,1-p)=p-(2p-1)_+$. $\square$

**Zusammenbau.** In (P) gibt (7) bei $\mu_0>1$ die endliche Schranke

$$
 c\ge \frac{q^2(n-r-1)}{(r-1)J}\left(\frac r{s^2}-1\right).          \tag{8}
$$

Für $r\ge2s^2$ und $s\ge2$ folgt $c=\Omega(q/s^2)$, insbesondere
$\Omega(q^{1/3})$. Für $s=1$ liefert die Ganzzahligkeit eine bessere Schranke. Tatsächlich ist $d>0$ nach (1)
und (2), und $d$ ist ein Vielfaches von $r^{n-3}=B/q$, also $c\ge q$.
Für $r<2s^2$ ist $s>(q/2)^{1/3}$ und $r=\Omega(\sqrt q)$ nach
der projektiven Punktzahl. Damit genügt (6). Das beweist den Teilsatz.

**Stabilität.** Für $s=o(q^{1/3})$ gilt $\mu_0=q/s^3\to\infty$.
Bei $s\ge2$ und $c=O(1)$ hat (7) nach Division durch $n-r-1$
die rechte Seite $O(r\mu_0/q)=o(\mu_0^2)$. Somit $\nu=o(\mu_0)$,
wie für die Distanzbehauptung nötig. Für $s=1$ ist $n-r-1=1$.
Bei $s=1$ gilt
für jede Ebene und jede ihrer Nebenklassen
$M_L\le1+c/q$, da der gesamte Überschuss des Paars $c/q$ ist.
Zwei positive Gewichte in derselben Klasse haben daher Summe
höchstens $2c/q$. Jedes Punktpaar liegt in mindestens einer solchen
Klasse. Also ist bis auf höchstens ein Gewicht jedes $t_v(z)\le c/q$.
Es gibt höchstens $2\mu=O(q)$ positive Gewichte, somit $\nu=O(1)$.
Dies schließt auch diesen Randfall ein.

## 5. Genaue Hürde und nächster Test [O]

Der Beweis benötigt keine Dichtheit von $S$ in ganzen Klassen, wenn
man (5) direkt benutzt. Für festes $C$ würde folgender Zwischenschritt
genügen. Finde für jedes hypothetische Fensterarray eine Wahl mit
$\sum_jg_j=o(q^2)$ und $s_*=o(q)$, für die ein fester Anteil der
$\gamma$-Masse auf Klassen mit $w\ge\eta(C)>0$ liegt.
Schon eine solche Wahl widerspräche (5). Die Wahl darf vom Array
abhängen. Die Normierung an der gesamten Kugelzählung ist entscheidend.

Eine Schwierigkeit sieht man bereits im Bild $A_j$. Auf einer
$i$-Geraden mit $\Theta(q)$ Wörtern müssen alle diese Wörter
verschiedene Farben haben, soweit sie zum gleichen Stück gehören.
Um große Gewichte zu bekommen, müssen viele der Farben auch auf
anderen parallelen Geraden desselben Kastens oft vorkommen.
Eine Belegung mit einer einzelnen vollen Zeile und sonst leeren
Zeilen im Kasten demonstriert das Problem. Bei Seitenlänge $r$ in
$b$ Richtungen hat dort jedes getroffene Wort höchstens Gewicht
$r^{1-b}$. Dies ist eine lokale Warnung, kein zulässiges Gesamtarray.

**Prioritäten.**

1. Der [erste Test](LEMMA_Z_PROJEKTION_ASTRA.md) ist durchgeführt.
   Die Einzelauswahl erreicht fast volle Größe. Die gemeinsame Wahl
   trägt bei einer Klasse je Projektion nur $\Theta_C(1/q)$ der Masse.
   Offen bleibt die Kopplung am selben Wort, wenn die dritte Achse
   innerhalb einer schweren Fläche wechselt.
2. Für den Gegenversuch die erste Prüfsumme in Dimension vier zulassen.
   Im Quotienten nach $a_j$ gibt es jetzt bis zu $r^2+r+1$ Richtungen.
   Bei $r\asymp s$ können die Gruppen in (3) klein bleiben. Auch
   eine Differenz muss in keiner Spaltenebene liegen. Das benennt
   genau die beiden ausfallenden Schritte. Für einen konkreten Bau
   sind weiterhin **alle** Flächen zu blockieren und alle Geraden
   einfach zu halten.
3. Am Rand 4 erst weiterarbeiten, wenn eine Abschätzung der seltenen
   hohen Überlappungen vorliegt. Eine bloße obere Schranke für das
   zweite Moment der Kugeltreffer ist dafür bereits ausgeschöpft.

## 6. Kontrollen und Spektralabgleich [R, Ü]

[Prüfer](../../scripts/fernziel/lemma_z_spektrum_astra/check.py) ·
[Kästen und Kollisionen](../../scripts/fernziel/lemma_z_spektrum_astra/boxes.py) ·
[Referenz](../../scripts/fernziel/lemma_z_spektrum_astra/reference.txt).
Aus dem Repo mit Bash und Python 3 ohne Zusatzpakete starten.

~~~sh
bash scripts/fernziel/lemma_z_spektrum_astra/run_all.sh
~~~

Die Eingaben stehen im Prüfer. Die ersten drei sind vorhandene Arrays,
das vierte ist der vollständige Rückzug einer Neunermenge in
$\mathbb F_2^3\times\mathbb F_2^3$ aus der Funktion **split**.
Die Tabelle verwendet für die ersten drei Läufe zwei Gruppen pro
gelöschter Spalte, für das vierte die projektiven Gruppen aus §3.

| $q$ | $N$ | $d/Q$ | $D$ | linke Seite (3) | rechte Seite (3) |
|---:|---:|---:|---:|---:|---:|
| 3 | 33 | 2 | 120 | $685/8$ | 240 |
| 4 | 344 | $11/2$ | 2464 | $23492/15$ | 5808 |
| 5 | 4250 | 9 | 45125 | $41165939/2160$ | 110250 |
| 4 | 576 | 20 | 6848 | 6848 | 26880 |

Für das letzte Array wurden zusätzlich beide Repo-Verifier an der
Zeilenausgabe in Produktreihenfolge erfolgreich ausgeführt.
SHA-256 der Zeilen mit Leerzeichen und LF
**46a93555fae20d65ed7c45dde91b683414aa230db483e5046ccb38d968fbbae7**.
Es dient nur der Positivkontrolle. Nach dem Tausch der Symbole 0 und 2
in Spalte eins bleibt $D=6848$ erhalten. In den unveränderten
projektiven Klassen fällt die linke Seite von (3) auf $31616/5$.
Der Gewichtungsverlust $\sum_{j,x}(1-w_j(x))$ aus (6a) steigt
von 0 auf 800. Das testet die Abhängigkeit von der **gewählten**
Darstellung. Durch Rückbenennung ist das Array weiter in (P).
Die Projektionsprüfung zählt
3 456 Fälle mit Wiederholungen. Die Sekantenzählung läuft für alle
7, 1 287 bzw. 78 Spaltenmengen der Parameter $(r,n)=(2,6),(3,8),(3,11)$.
Ihre Minima sind 3, 4 und 10.

**Spektralabgleich.** Setze $V=q^2 B$, $P=\sum_F m_Fe_F$,
$L=\sum_y(h(y)-1)$. Sei $A_z$ das Normquadrat im Zählmaß der
Komponenten von $1_S$ mit genau $z$ konstanten Faktoren in der
orthogonalen Produktzerlegung. Für $M=\sum_{z<n}(z-1)A_z$ und
$T=\sum_{z<n}(z-1)(z-2)A_z$ prüft das Skript

$$
 M=2N/q-(n-1)A_n,\qquad
 q^2T=2P-L-L^2/V+(2q-q^2)M-N+A_n.
$$

Dies folgt aus $\sum zA_z=nN/q$ und dem Kugeleigenwert
$q(z-1)-1$. Der nichtkonstante Rest der Flächenüberschüsse nach
Entfernen des Anteils mit Mittel null in jeder Restkoordinate hat
summiertes mittleres Quadrat
$R=(q^2/B)\sum_{3\le z<n}\binom z2 A_z\le3q^2T/(2B)$.
Die Kontrolle vergleicht direkte Projektion und Momenteninversion
sowie die Cauchy-Ungleichung für die Markierung aller Dreierschnitte
mit genau einer mehrfach belegten Fläche pro Orientierung.
Der ausgegebene Wert **residual** enthält zusätzlich $J(d/B)^2$.
Das ist die Projektionsmethode aus [Glied, (1)–(2)](LEMMA_Z_GLIED_ASTRA.md)
in anderer Normierung. Der Test belegt keine stärkere asymptotische
Schranke. Die Sätze A und B verwenden ihn nicht.
