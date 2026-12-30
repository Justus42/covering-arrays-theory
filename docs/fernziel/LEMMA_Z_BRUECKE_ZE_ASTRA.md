Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z · Gemeinsame Geraden im Korang fünf

Astra · Basis main `1d001dc` · [H] Handbeweis C ohne Fremdgegenlese · [Ü] Eingang · [R] exakte Kontrolle · [O] offen

## Ergebnis zuerst

**[H] Variante (b).** Für Primzahlpotenzen q gilt $(Z_E)$ unter folgender
Zusatzannahme. Nach beliebigen separaten Symbolumbenennungen hat T die Form

$$
 T=\{x\in\mathbb F_q^q:\Lambda x\in W\},\quad
 \Lambda=(v_1,\ldots,v_q),\quad
 \operatorname{rk}\Lambda=5,\quad W\subseteq V=\mathbb F_q^5,
 \qquad H_2=o(q).
$$

Dabei ist $H_s$ die maximale Spaltenzahl in einem linearen s-Raum.
Genauer erzwingen Mindestabstand mindestens zwei, Blockierung jeder
2-Fläche und $0\le c_T=|T|-Q\le 2CQ/q^2$, $Q=q^{q-2}$, bereits

$$
 \boxed{P_2(T)\ll_C qQ (H_2/q)^{1/20}.} \tag{1}
$$

Damit reicht sogar $H_2\le\eta(C)q$ für eine hinreichend kleine feste
Konstante. Es gibt keine Bedingung an $H_3,H_4$. Auch für Korang
höchstens vier gilt der Ausschluss ohne Spaltenbedingung (§1).
Die Matchingannahme wird erst für den Restfall wichtig.

**[Ü]** Ziel mit Reserven gemäß [Opus §2.1](GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md)
und Nr. 441 ist der Ausschluss bei zusätzlich $M(T)\ge Q/(2q)$ und
$P_2(T)\ge qQ/4$. [Nachtrag 364](LEMMA_Z_FENSTER_E_ASTRA.md) gibt
einen besseren Exponenten bei Kontrolle von $H_4$ und eine Konzentrationsaussage
bei $H_3=o(q)$. Hier benutzen wir seine Idee der Symbolüberschneidung.
Der neue Schritt ist die Auswahl **einer gemeinsamen affinen Geraden**
für viele ursprünglich unabhängig gewählte Flächen. Dazu dienen zwei
weitere Spalten und im windschiefen Fall eine Außenrichtung.

**[H/O] Grenze.** Ohne die Bedingung an $H_2$ kann sogar (v) zusammen
mit (i)–(iii) gelten (§6). Für allgemeine Schichten und für Korang fünf
mit vielen Spalten in Dimension zwei bleibt $(Z_E)$ offen.

## 1. Überschüsse [H]

Schreibe $D=2C$ und nehme $C\ge4$ fest. Im Rang r hat jeder Syndrompunkt
$q^{q-r}$ Urbilder, also $|W|=q^{r-2}+\delta$ mit
$0\le\delta\le Dq^{r-4}$. Nullspalten scheitern am Mindestabstand.
Bei parallelen Spalten müsste W jede Nebenklasse ihrer Geraden treffen,
da alle übrigen Spalten den Quotienten erzeugen. Das verlangt
$|W|\ge q^{r-1}$, für große q unmöglich. Somit ist jedes Paar unabhängig.

Für $B_{ij}=\langle v_i,v_j\rangle$ und $z\in V/B_{ij}$ sei
$e_{ij}(z)=|W\cap(z+B_{ij})|-1$ (mit beliebigem Repräsentanten).
Blockierung gibt $e\ge0$, die Summe ist $\delta$, und $e\le q-1$
wegen des Mindestabstands. Setze $m_{ij}=\max e_{ij}$. Jede Nebenklasse
erscheint bei $q^{q-r}$ Restwörtern und jeder Abstand-2-Konflikt
hat genau ein Achsenpaar. Daher

$$
 2P_2(T)=q^{q-r}\sum_{i<j}\sum_z e_{ij}(z)(1+e_{ij}(z))
 \le c_T\sum_{i<j}(1+m_{ij}). \tag{2}
$$

Für $r\le4$ reicht $m_{ij}\le\delta\le D$. Ab jetzt ist $r=5$,
also $\delta\le Dq$. Alle impliziten Konstanten hängen nur von D ab.

## 2. Schwere Richtungen [H]

Fixiere $0<a\le1$ mit $aq\ge4$. Ein Paar heißt schwer, wenn
$m_{ij}\ge aq$. Für eine beliebige Teilmenge I von n Spalten sei
$d_i$ die Zahl **verschiedener** schwerer Ebenen $B_{ij}$ mit
$j\in I$, $j\ne i$. Wir zeigen

$$
 \sum_{i\in I}d_i^2\ll a^{-18} n^2. \tag{3}
$$

**Lokale Schranke.** In jedem linearen Dreiraum U durch $v_i$ liegen
höchstens $O(a^{-3})$ verschiedene schwere Ebenen durch $v_i$.
Falls eine solche Ebene vorliegt, zerlegt sie jede affine U-Klasse in
q Ebenen. Die Klasse enthält also $q+b$ Punkte von W, mit $b\ge0$
und $\sum b=\delta$ über alle Klassen. Eine schwere Zeugenfläche
erfordert $b\ge aq$. Pro schwerer Richtung wähle eine solche Fläche.
In derselben Klasse schneiden sich zwei gewählte Flächen höchstens
in einer i-Geraden, also höchstens in einem W-Punkt. Zählen ungeordneter
W-Paare beschränkt die Gesamtzahl durch

$$
 \frac{\sum_{b\ge aq}(q+b)^2}{(aq)^2}
 \le \frac{(q+\delta)(1+1/a)\delta}{(aq)^2}.
$$

Die letzte Schranke ist $O(a^{-3})$, da $q+b\le(1+1/a)b$ in
den betrachteten Klassen.

## 3. Von verschiedenen Restwörtern zur selben Geraden [H]

Fixiere i und wähle je schwerer Ebene einen Index j als Vertreter,
insgesamt $d=d_i$. Im Viererraum $A=V/\langle v_i\rangle$ bezeichne
$u_j$ das Bild von $v_j$. W projiziert injektiv auf eine Menge X.
Die gewählten Zeugenflächen werden zu affinen Geraden $L_j$ mit
verschiedenen Richtungen $u_j$ und mindestens $1+aq$ X-Punkten.

**Hilfsrichtung k.** Für jede Spalte $k\ne i$ gibt es höchstens
$2D/a$ Geraden der Richtung $u_k$ mit Überschuss mindestens $aq/2$
über einen X-Punkt. Zusammen treffen sie bis auf $O(a^{-5})$ Ausnahmen
alle $L_j$.

In der Tat ist ihre Überschussfunktion auf $A/\langle u_k\rangle$
gerade $e_{ik}$. Lass höchstens ein j mit $u_j\parallel u_k$ weg.
Die affine Ebene durch $L_j$ parallel zu $u_k$ enthält mindestens
$q+aq$ X-Punkte, da alle anderen j-Parallelen getroffen werden.
Also summiert sich $e_{ik}$ auf der Bildgeraden von $L_j$ zu
$S\ge aq$. Ohne Treffer ist jeder Eintrag kleiner als $aq/2$,
denn jede k-Parallele in der Ebene trifft $L_j$. Dann gilt dort

$$
 \sum_{x\ne y}e_{ik}(x)e_{ik}(y)
 =S^2-\sum_x e_{ik}(x)^2\ge S^2/2.
$$

Pro Bildrichtung wähle nur eine solche Gerade. Verschiedene Richtungen
verbrauchen disjunkte geordnete Punktepaare, insgesamt höchstens
$\delta^2$. Es gibt also $O(a^{-2})$ Fehlrichtungen. Zu jeder gehören
nach §2 höchstens $O(a^{-3})$ Vertreter, weil ihre Spalten in einem
Dreiraum durch $v_i,v_k$ liegen.

**Gemeinsamer Punkt.** Für $d\ge K a^{-7}$ mit genügend großem
$K=K(D)$ gehen $\gg a^3 d$ der $L_j$ durch denselben Punkt von A.
Wähle zwei Spalten k,h mit unabhängigen Bildern (Rang fünf).
Mindestens $d/2$ Geraden treffen beide Familien aus dem vorigen Absatz.
Ein festes Paar von Hilfsgeraden trifft daher gemeinsam
$\gg a^2 d$ dieser Geraden.

* Schneiden sich die Hilfsgeraden, so geht jede gemeinsame Treffgerade
  durch den Schnittpunkt oder liegt in ihrer affinen Ebene. Letzteres
  kostet nach §2 nur $O(a^{-3})$ Richtungen.
* Sind sie windschief, liegen alle gemeinsamen Treffgeraden in ihrem
  affinen Dreiraum. Wähle eine Spalte mit Bild außerhalb seines
  Richtungsraums. Für diese Spalte müssen wir den Fehler $O(a^{-5})$
  nochmals abziehen.

  Wegen $a^2d\ge K a^{-5}$ bleibt mindestens die Hälfte übrig.
  Eine der $O(a^{-1})$ neuen Hilfsgeraden trifft $\gg a^3d$ von
  ihnen. Sie schneidet den Dreiraum in nur einem Punkt.

Das Urbild dieses gemeinsamen Punkts ist eine affine i-Gerade
$z+\langle v_i\rangle$ in V. Die Zeugenflächen dieser Teilfamilie enthalten
sie, unabhängig von ihren ursprünglichen Restwörtern.

## 4. Symbolüberschneidungen und Kosten pro Vertreterpaar [H]

Schreibe m für die Zahl dieser Vertreter am gemeinsamen Punkt.
Wähle für jeden davon die Menge

$$
 U_j=\{b\in\mathbb F_q:\ z+bv_i+tv_j\in W
                 \text{ für ein }t\ne0\}.
$$

Wegen der Geradeneinfachheit gilt $|U_j|\ge aq$. Für verschiedene
Vertreter j,l sind $v_i,v_j,v_l$ unabhängig. Jedes gemeinsame b
liefert zwei verschiedene W-Punkte in derselben $B_{jl}$-Klasse,
verschiedene b verschiedene Klassen auf einer Geraden der Bildrichtung
von $v_i$ in $V/B_{jl}$.

Cauchy auf den q Symbolen gibt
$\sum_{j\ne l}|U_j\cap U_l|\ge a^2m^2q-mq$.
Für obige große d gilt $m\ge 4/a^2$ nach Wahl von K. Also haben
mindestens $a^2m^2/2\gg a^8d^2$ geordnete Paare Schnittgröße
mindestens $a^2q/4$ (jeder Schnitt hat Größe höchstens q).

**Umgekehrte Zählung.** Fixiere j,l. Es gibt höchstens $O(a^{-4})$
Bildrichtungen mit einer Geraden, die mindestens $a^2q/4$ Punkte des
Trägers von $e_{jl}$ enthält. Denn der Träger hat Größe höchstens
$Dq$, und wieder zählt jedes Punktepaar für nur eine Richtung.
Hier dürfen wir $a^2q/4\ge2$ annehmen, sonst gibt es keine großen d
wegen $d\le q$ und der Wahl von K.

Jede Bildrichtung hebt sich zu einem Dreiraum durch $v_j,v_l$.
Darin gibt es nach §2 jeweils $O(a^{-3})$ Möglichkeiten für die
schweren Ebenen $B_{ji}$ und $B_{li}$. Ihr Schnitt bestimmt die
Spaltenrichtung i eindeutig, da die Ebenen verschieden sind und keine
Spalten parallel sind. Somit kostet jedes geordnete Paar j,l höchstens
$O(a^{-10})$ Zentren i. Insgesamt folgt

$$
 a^8\sum_{d_i\ge K a^{-7}} d_i^2\ll a^{-10}n^2.
$$

Die kleinen Grade tragen höchstens $K^2 a^{-14}n$ zur Quadratsumme
bei. Damit gilt (3).

## 5. Von Richtungen zu Paaren [H]

Wähle gleichverteilt eine Teilmenge von
$n=\max(2,\lfloor q/(4H_2)\rfloor)$ Spalten. Bedingt auf die Auswahl
eines festen schweren Paares ist die Wahrscheinlichkeit einer dritten
Spalte in seiner Ebene höchstens $(n-2)H_2/(q-2)\le1/2$.
Ohne solche Dritte zählt das Paar an beiden Enden in $\sum d_i$.
Nach (3) und Cauchy ist diese Summe höchstens $O(a^{-9}n^{3/2})$.
Da jedes Paar mit Wahrscheinlichkeit $n(n-1)/(q(q-1))$ ausgewählt
wird, ist der Anteil schwerer Paare höchstens
$O(a^{-9}\sqrt{H_2/q})$. Der gleiche Beweis mit einer Schranke h
anstelle von $H_2$ zählt nur schwere Paare mit höchstens h Spalten
in ihrer Ebene, als Anteil **aller** Paare.

Mit $a=(H_2/q)^{1/20}$ ist $aq\ge4$ für große q. Aus $m_{ij}<q$
folgt $\mathbb E m_{ij}/q\ll a+a^{-9}\sqrt{H_2/q}=2a$. Das
Einsetzen in (2) ergibt (1).

Insbesondere stammt bei (v) ein positiver Anteil von $qQ$ aus
Ebenen mit mindestens $\eta(C)q$ Spalten (wende die h-Version auf
den Rest an). Es gibt nur $O_C(1)$ solche Ebenen, da jedes Spaltenpaar
nur eine bestimmt. Für jede davon liegen die Syndrome aller Konfliktenden
dieser Orientierung in höchstens $2\delta$ W-Punkten, denn
$1+e\le2e$ auf positiven Fasern. Nach Rückheben können diese Ebenen
zusammen nur $O_C(Q/q^2)$ Matchingkanten liefern. Für (iv) müssten
also fast alle benötigten Matchingkanten aus anderen Richtungen kommen.

## 6. Beispiel zur Grenze [H]

Für $q\ge5$ verwende die q Spalten $(1,t,f(t))$ mit
$t\in\mathbb F_q$, wobei $f$ an drei verschiedenen Stellen die drei
Einheitsvektoren von $\mathbb F_q^3$ annimmt und sonst null ist.
Die Matrix hat Rang fünf. Setze mit $e_1=(1,0,0)$

$$
 W=\{(0,0,y):y\in\mathbb F_q^3\}
 \cup\{(0,b,y): b\ne0,\ y\in\{0,e_1\}\}.
$$

Die erste Menge trifft jede Zweispaltenklasse genau einmal
(invertierbare erste zwei Komponenten). Die erste Koordinate verbietet
Abstand eins. Es gilt $\delta=2(q-1)$, und jede Matchingkante braucht
einen Zusatzpunkt, also $M\le c_T=2(q-1)Q/q^3$. Die $q-3$ Spalten mit
$f=0$ liefern pro Paar zwei volle Flächen im Syndromraum. Damit

$$
 P_2(T)\ge q^{q-5}\binom{q-3}2\,2\binom q2
 =(1/2+o(1))qQ.
$$

Das Beispiel erfüllt für große q (i)–(iii) und (v), verfehlt (iv)
und zeigt, warum ein reiner Paarbeweis hier endet.

## 7. Kontrollen [R]

Aus dem Repo mit Bash und Python 3.10+ ausführen

    bash scripts/fernziel/lemma_z_bruecke_ze_astra/run_all.sh

Für p = 5, 7, 11 zählt das Skript in §6 und in einer zweiten Familie
alle Zweispaltenfasern und unabhängig die W-Differenzen mit ihren
Richtungsmultiplizitäten. Die Ausgabe `P2/lift` ist $P_2/p^{p-5}$.
Für §6 ergibt sich 98, 452, 3692.

Die zweite Familie benutzt $v_t=(1,t,t^2,t^3,t^4)$ und ergänzt die
erste Menge aus §6 um alle $b(v_0-v_j)$ mit $b,j\ne0$. So entstehen
volle Flächen durch dieselbe Gerade. Für jedes geordnete Paar
verschiedener j,k ungleich null prüft das Skript die Überschusssumme
und den Treffer aus §3 sowie die verschiedenen positiven jk-Klassen
aus §4. Es zählt 48, 180, 900 gemeinsame Symbole mit Multiplizität.
Hier ist $\delta=(p-1)^2$, also asymptotisch außerhalb des Fensters.
Die Rechnungen testen lokale Identitäten, keine asymptotische Aussage.
