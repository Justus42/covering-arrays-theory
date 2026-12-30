Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z · Das Fenster (E) bei Korang fünf

Astra · Basis main `f1f3732` · [H] Handbeweis C ohne Fremdgegenlese · [Ü] Eingang aus dem Repo · [R] exakte Rechnung · [O] offen

## Ergebnis zuerst

**[H] Ausschluss zu (b).** Für jede Primzahlpotenz q betrachte eine
geradeneinfache blockierende Schicht der Form

$$
 T=\{x\in\mathbb F_q^q:\ \Lambda x\in W\},\qquad
 \Lambda=(v_1,\ldots,v_q),\quad
 \operatorname{rk}\Lambda=5,\qquad W\subseteq\mathbb F_q^5.
$$

Unabhängige Umbenennungen pro Achse sind erlaubt. Sei $H_s$ die größte
Zahl der Spalten in einem **linearen** Unterraum der Dimension s.
Mit $Q=q^{q-2}$ und festem C gelte $0\le c_T=|T|-Q\le CQ/q^2$.

* **Satz 1.** Für die Zahl ungeordneter Abstand-2-Paare gilt
  $P_2(T)\ll_C qQ(H_4/q)^{1/4}$. Insbesondere scheitert (E) für
  $H_4=o(q)$. Für die Normkurve $(1,t,t^2,t^3,t^4)$ folgt
  $P_2(T)=O_C(q^{3/4}Q)$.
* **Satz 2.** Schon $H_3=o(q)$ erzwingt bei $P_2(T)\ge\epsilon qQ$
  für festes $\epsilon>0$ die Konzentration $q-H_4=O_{C,\epsilon}(\sqrt{qH_3})=o(q)$.
  Es reicht also zum Ausschluss, dass zusätzlich ein fester positiver
  Anteil der Spalten außerhalb jeder Hyperebene bleibt.

Beide Sätze lassen W frei und benötigen die Matchingannahme nicht.
Sie gelten für Folgen $q\to\infty$. Die Konstante C kann einen
$1+o(1)$-Faktor in der Fenstergrenze aufnehmen.

**[H] Ohne Lift** gilt die lokale Ungleichung (L) in §2. Sie koppelt
die meistbesetzte Fläche mit wechselnden Restwörtern über Würfel und
Viererschnitte. Sie liefert einen separaten Ausschluss nach Fasertypen.

**[O]** Die allgemeine Kernfrage bleibt offen. Bei Korang fünf bleiben
insbesondere Familien mit vielen Spalten in Dimension drei oder fast
allen in Dimension vier. Auch für die Normkurve ist dies eine Aussage
über $P_2$ im Fenster (E), keine allgemeine Lösung der Matchingfrage.

## 1. Zielgröße und Idee

[Ü] Die Kernfrage aus [Satz E und §5](LEMMA_Z_ENTROPIE_ASTRA.md) verlangt
neben dem kleinen Überschuss auch $M(T)\ge(1-o(1))Q/q$ und
$P_2(T)\ge(1/2-o(1))qQ$. Hier werden diese Bedingungen als Aufgabe
genommen. Zum Lift siehe [Opus §7](LEMMA_Z_ST4_OPUS.md). Wir benutzen
keine Klassifikation von W.

[H] Eine Fläche lässt zwei Achsen frei. Ihr Überschuss ist
$e_F=|T\cap F|-1\ge0$. Alle Wörter von T haben paarweise Abstand
mindestens zwei. Sei $m_{ij}=\max_{F\parallel ij}e_F$. Der Mittelwert
über gleichverteilte verschiedene Achsen ist $\bar m$. Pro Orientierung
summieren sich die Überschüsse zu $c_T$. Jedes Konfliktpaar wird einmal
gezählt. Deshalb

$$
 2P_2(T)=\sum_F e_F(e_F+1)
 \le \binom q2 c_T(1+\bar m). \tag{1}
$$

Für (E) müsste $\bar m\ge(2/C-o(1))q$ gelten. Eine einzelne volle
Fläche ist damit durchaus verträglich, beweist aber noch keine Häufung.

Wir fixieren eine große ij-Fläche und variieren zusätzlich k. Der
resultierende Würfel besitzt in jeder Orientierung denselben
Gesamtüberschuss. Liegt der größte Teil in der ik-Orientierung auf einem
j-Wert, ergibt sich für jedes k ein bevorzugter Wert. Stimmen viele
solche Werte überein, zählen wir die dabei benutzten i-Symbole gemeinsam.
Wechseln die Werte oft, muss in den zugehörigen Viererschnitten mehr
Überschuss liegen als auf der Ausgangsfläche. Die beiden Kosten werden
getrennt abgeschätzt.

## 2. Lokales Lemma mit wechselnden Restwörtern [H]

Alle Aussagen dieses Abschnitts gelten für beliebiges Alphabet, $q\ge5$.
Mittelwerte über Achsentupel beziehen sich stets auf geordnete, paarweise
verschiedene Achsen. Ein Würfel lässt drei Achsen frei, ein Viererschnitt
vier. Ihr Überschuss ist ihre T-Besetzung minus q bzw. $q^2$. Er ist
die Summe der Flächenüberschüsse jeder enthaltenen Parallelklasse.

Wir verwenden drei Größen.

* $s_{i;kl}$ ist das Maximum über alle ikl-Würfel der Zahl von i-Werten,
  bei denen die kl-Fläche positiven Überschuss hat.
* $t_{j;ik}$ ist das Maximum über alle ijk-Würfel der Summe der
  ik-Überschüsse **nach Weglassen eines größten Werts** in diesem Würfel.
  Das Maximum wird bei q gekappt.
* Fixiere für jedes geordnete i,j eine maximierende Fläche F mit
  Restwort x. Für weitere k,l sei $K_{ijkl}$ der Überschuss des
  Viererschnitts durch F. Setze
  $r_{ij;kl}=\min(q,K_{ijkl}-m_{ij})$.

Balken bezeichnen jeweils das Mittel über die angezeigten Indizes. Dann

$$
 \boxed{\bar m\le \bar t+\bar r+
       \sqrt{q^2/(q-3)+q\bar s}.} \tag{L}
$$

Insbesondere schließen $\bar s,\bar t,\bar r=o(q)$ gemeinsam (E) aus.
Die Bedingungen verlangen weder überall kleine Würfel noch eine
Benennung der Symbole in einem Körper.

**Beweis.** Halte i,j,F fest, $m=m_{ij}$. Sei $a_k(b)$ der Überschuss
der ik-Fläche im Würfel durch F bei $x_j=b$. Dann $\sum_b a_k(b)\ge m$.
Für jeden b wähle $a_k(b)$ verschiedene i-Symbole von Punkten dieser
Fläche, deren k-Wert vom ursprünglichen $x_k$ abweicht. Das geht, weil
höchstens ein Punkt $x_k$ hat und alle i-Werte verschieden sind.
Bezeichne die Symbolmenge mit $U_k(b)$.

Für dasselbe b gilt bei verschiedenen k,h

$$
 |U_k(b)\cap U_h(b)|\le s_{i;kh}. \tag{2}
$$

Denn jedes gemeinsame i-Symbol liefert zwei **verschiedene** T-Punkte,
die sich nur in k,h unterscheiden. Beide liegen in der zugehörigen
kh-Fläche des ikh-Würfels mit j-Wert b und sonst dem festen Restwort.
Unterschiedliche Symbole liefern unterschiedliche überbesetzte Flächen
desselben Würfels. Hier ist die Entfernung der Punkte mit altem
Achsenwert wesentlich.

Für $l\notin\{i,j\}$ wähle $b_l$ maximierend für $a_l$. Für
$k\notin\{i,j,l\}$ gilt

$$
 a_k(b_l)\ge m-t_{j;il}-r_{ij;kl}. \tag{3}
$$

Im Viererschnitt sei $D_b$ der Überschuss des ikl-Würfels bei j-Wert b.
Er dominiert $a_k(b)$ und $a_l(b)$ einzeln. Also
$\sum_b(D_b-a_k(b))\le K_{ijkl}-m$ und
$D_{b_l}\ge a_l(b_l)\ge m-t_{j;il}$. Die Kappungen bei q sind erlaubt,
da $m<q$. Allgemeiner gilt
$K_{ijkl}\ge\sum_b\max(a_k(b),a_l(b))$.

Fixiere l und summiere über die $n=q-3$ verbleibenden k. Für
$A=\sum_k |U_k(b_l)|$ liefert Cauchy auf den q Symbolen mit (2)

$$
 A^2/q\le A+\sum_{k\ne h}s_{i;kh}\le nq+\sum_{k\ne h}s_{i;kh}.
$$

Teile durch $n^2$, ziehe die Wurzel und mittle über i,j,l.
Die k,h im letzten Mittel sind unter den Ausschlüssen gleichverteilt,
also ergibt Jensen zusammen mit (3) genau (L).

## 3. Zählen im dreidimensionalen Quotienten [H]

Im Lift sind für genügend große q je zwei Spalten unabhängig. Eine
Nullspalte widerspricht der Geradeneinfachheit. Sind $v_i,v_j$ parallel, dann trifft W jede Nebenklasse der
gemeinsamen Geraden, denn die übrigen Spalten erzeugen den Quotienten.
Somit $|W|\ge q^4$ im Widerspruch zu
$|W|=q^3+\delta$, $\delta=c_T/q^{q-5}\le Cq$ für große q.

Schreibe $V_{ij}=\mathbb F_q^5/\langle v_i,v_j\rangle$ und $\pi_{ij}$
für die Projektion. In diesem Raum der Dimension drei ist

$$
 e_{ij}(z)=|W\cap\pi_{ij}^{-1}(z)|-1\ge0,\qquad
 \sum_z e_{ij}(z)=\delta. \tag{4}
$$

Jede Nebenklasse kommt vor, weil die übrigen Spalten den Quotienten
erzeugen. Die Flächenparameter laufen bijektiv durch die Nebenklasse.
Daher ist $m_{ij}=\max_z e_{ij}(z)$. Der Lift kommt genau hier ins Spiel.
Bei Korang vier wäre die entsprechende Gesamtmasse nur $O_C(1)$.

### 3.1 Zwei Würfelgrößen

Behaupte für $H=H_3$:

$$
 \bar s+\bar t\ll_C 1+\sqrt{qH}. \tag{5}
$$

Fixiere ein Paar, etwa k,l. Variiert i, so werden die Überschüsse der
kl-Flächen längs einer affinen Geraden der Richtung $\pi_{kl}(v_i)$
abgelesen. Höchstens H Indizes haben Nullbild, und jede nichtverschwindende
projektive Richtung kommt höchstens H-mal vor. Das folgt durch
Zurückheben eines eindimensionalen Unterraums. Die Nullbilder kosten
wegen der Kappung für beide Größen höchstens q je Index.

Pro nichtverschwindender Richtung wähle eine maximierende Gerade,
getrennt für s und t. Auf einer Geraden mit u positiven Einträgen gilt
$u(u-1)\le\sum_{x\ne y}e(x)e(y)$, und für die Restsumme w nach dem
größten Eintrag gilt

$$
 w^2\le (\sum e)^2-\sum e^2=\sum_{x\ne y}e(x)e(y).
$$

Hier folgt die Ungleichung aus $\sum e^2\le(\max e)\sum e$.
Ein Punktepaar bestimmt genau eine Richtung. Deshalb sind sowohl die
Summe der $u(u-1)$ als auch die der $w^2$ über die nichtverschwindenden
Indizes höchstens $H\delta^2$. Cauchy und die Nullbildkosten liefern
(5), auch für jedes feste Basispaar nach Mittelung über die dritte Achse.

### 3.2 Viererschnitte

Fixiere i,j und den Quotientenpunkt z von F. Bei unabhängigen Bildern
von k,l im Quotienten ist

$$
 K_{ijkl}-m_{ij}=
 \sum_{y\ne z:\ y-z\in\langle\pi_{ij}v_k,\pi_{ij}v_l\rangle}
 e_{ij}(y). \tag{6}
$$

Denn jede der $q^2$ Verschiebungen kommt genau einmal vor.
Bei einer Nullrichtung oder proportionalen Bildern benutzen wir nur
$r\le q$. Diese Fälle haben Anteil $O(H_3/q)$.
Für festes $y\ne z$ ist der Anteil der Paare auf der rechten Seite
von (6) höchstens $O(H_4/q)$. Liegt das k-Bild auf der Richtung von
$y-z$, so gibt es höchstens $H_3$ solche k. Sonst muss l in der
zurückgehobenen Viererdimension liegen, mit höchstens $H_4$ Möglichkeiten.
Mit (4) folgt $\bar r\ll_C H_4$.

Damit liefern (L) und (5)
$\bar m\ll_C q(H_4/q)^{1/4}$, denn $1\le H_3\le H_4\le q$.
Einsetzen in (1) beweist Satz 1. Auf der Normkurve sind je fünf
verschiedene Spalten nach Vandermonde unabhängig, also $H_4=4$.

## 4. Fast alle Spalten in einer Hyperebene (Satz 2) [H]

Es gelte $H_3=o(q)$ und $P_2(T)\ge\epsilon qQ$. Nach (1) haben für
eine Konstante $\alpha>0$ ein positiver Anteil der geordneten Paare
$m_{ij}\ge\alpha q$. Wähle unter ihnen i,j mit

$$
 \mathbb E_{k}t_{j;ik}=o(q),\qquad
 \mathbb E_{k\ne l}s_{i;kl}=o(q)
$$

(jeweils außerhalb von i,j). Dies ist nach (5) und Markov möglich.
Fixiere wieder F und z. Für alle bis auf $o(q)$ Indizes k ist
$t_{j;ik}\le\alpha q/4$. Nenne diese k gut. Dann ist
$a_k(b_k)\ge m_{ij}-\alpha q/4$.

**Wenige Paare gleicher Werte.** Setze $u=\sqrt{H_3/q}=o(1)$.
Die beiden gerade benutzten Mittel können beim selben i,j sogar
$O_{C,\epsilon}(qu)$ klein gewählt werden: Nach (5) hat ihre Summe
diese Schranke im Mittel, auch bedingt auf $m_{ij}\ge\alpha q$.
Es gibt dann $O_{C,\epsilon}(qu)$ schlechte k.

Gruppiere die guten k nach $b_k=b$ und bezeichne die Gruppengrößen
mit $n_b$. In jeder Gruppe haben die Mengen $U_k(b)$ mindestens
$3\alpha q/4$ Elemente. Cauchy wie in §2 und Summation über b geben

$$
 (3\alpha/4)^2q\sum_b n_b^2
 \le q\sum_b n_b+\sum_{k\ne l}s_{i;kl}
 =O_{C,\epsilon}(q^3u).
$$

Damit gibt es nur $O_{C,\epsilon}(q^2u)$ Paare gleicher Werte.
Für fast alle
k,l sind beide gut, die Werte verschieden und die Bilder im Quotienten
unabhängig. Nach der Maximalsummenform von (3) gilt dann

$$
 K_{ijkl}\ge a_k(b_k)+a_l(b_l)\ge 2m_{ij}-\alpha q/2.
$$

**Zwei Geradenbüschel.** Gib jeder projektiven Richtung R in
$\mathrm{PG}(V_{ij})$ die Masse
$\mu(R)=\sum_{y\ne z,\ [y-z]=R} e_{ij}(y)$. Ihre Summe ist höchstens
$Cq$. Nach (6) trägt die Verbindungsgerade von
$P_k=[\pi_{ij}v_k]$ und $P_l$ für fast alle Paare Masse mindestens
$\alpha q/2$. Es gibt nur $O_C(1/\alpha)$ Punkte mit Masse mindestens
$\alpha q/4$, also nur $o(q)$ zugehörige Indizes wegen $H_3=o(q)$.

Wähle zwei verschiedene Punkte $P_k,P_{k'}$ mit kleineren Massen, für
die jeweils alle bis auf $o(q)$ anderen Indizes die eben bewiesene
Geradenbedingung erfüllen. Dies geht durch Mitteln und die Schranke
für Wiederholungen eines Punkts. Durch jeden der beiden Punkte gehen
höchstens $4C/\alpha$ Geraden der verlangten Masse, da außerhalb des
Punkts ihre Beiträge disjunkt sind. Also liegen fast alle $P_l$ in
beiden Vereinigungen von Geraden. Außerhalb der gemeinsamen Verbindungsgeraden
sind das nur $O_{C,\alpha}(1)$ Schnittpunkte zweier verschiedener Geraden,
somit $o(q)$ Indizes. Das Urbild der Verbindungsgeraden ist projektiv
gelesen eine Hyperebene, also ein linearer Viererraum mit $q-o(q)$
Spalten.

Quantitativ sind $O_{C,\epsilon}(q^2u)$ Paare ausgenommen, einschließlich
der abhängigen Bilder, da $H_3/q=u^2$. Bei der Wahl der beiden Punkte
genügt es, Indizes mit höchstens dem Vierfachen der mittleren Anzahl
ausgenommener Partner zu behalten. Mindestens drei Viertel bleiben vor
dem Ausschluss der Nullbilder und der schweren Punkte. Somit fehlen
in beiden Vereinigungen zusammen höchstens $O_{C,\epsilon}(qu)$ Indizes,
und die einzelnen Schnittpunkte kosten zusätzlich $O_{C,\epsilon}(H_3)$.
Dies ergibt $q-H_4=O_{C,\epsilon}(\sqrt{qH_3})$ und beweist Satz 2.

## 5. Hürde und Reichweite [O]

Auf einer Hyperebene mit fast allen Spalten kann die ganze Restmasse aus
(6) für fast jedes Paar sichtbar bleiben. Dann geben die zwei Büschel
keinen weiteren Widerspruch. Bei vielen Spalten in einem Dreierraum
verliert bereits (5) seinen Gewinn, weil dieselbe Richtung oft vorkommt.
Bei größerem Korang r hat die Masse in (4) die obere Schranke
$Cq^{r-4}$, sodass die Paarzählung ab r = 6 für sich nicht reicht.

Für beliebige T bleibt (L) anwendbar. Der präzise offene Schritt ist,
die Restsummen nach Entfernen eines Maximums, die Zahl überbesetzter
Parallelflächen und den zusätzlichen Überschuss im Viererschnitt
gleichzeitig zu kontrollieren oder aus einer großen dieser Größen
eine andere Obstruktion herzuleiten. Das große Matching wurde noch
nicht eingesetzt. Eine Klassifikation der Restfälle oder ein
Gegenbeispiel wird nicht behauptet.

## 6. Reproduktion [R]

Aus dem Repo mit Python 3.10+ und Bash:

    bash scripts/fernziel/lemma_z_fenster_e_astra/run_all.sh

Das Skript vergleicht mit `reference.txt`. Bei q = 5 prüft es (2), (3)
und den Cauchy-Schritt durch direkte Punktmengen am 196-Zeilen-Beispiel
aus [Nachtrag 357](LEMMA_Z_KOPPLUNG_ASTRA.md), mit 120 geordneten
Vierertupeln. Der Bau dient nur als lokale Probe.

Für q = 5, 7 steht die Normkurve über dem Primkörper im Test. Wir wählen

$$
 W=\{(0,0,a,b,c):a,b,c\in\mathbb F_q\}
 \cup\{(0,t,t,t,t):t\ne0\}.
$$

Der erste Teil ist eine Transversale jeder Zweispaltenrichtung, da die
ersten beiden Komponenten dort invertierbar sind. Wegen der verschwindenden
ersten Komponente von W ist die Schicht geradeneinfach. Die Zusatzpunkte
liegen mit null in der Ebene der Spalten 0 und 1. Somit gibt es sogar
eine volle Fläche. Das Programm zählt in allen Quotienten die
Fasergrößen, Geradenträger, Restsummen und die Inzidenzen eines festen
Differenzvektors mit den von zwei projizierten Spalten aufgespannten
Ebenen. Für letztere gilt bei je drei unabhängigen Bildern die Grenze
$2(q-3)$ für geordnete Paare. Liegt der Vektor auf einer Spaltenrichtung,
muss diese beteiligt sein. Andernfalls gibt es pro erstem Index höchstens
einen Partner. Die Paarsummen in den Quotienten werden mit $q^{q-5}$
multipliziert, der Zahl der Restwörter pro Nebenklasse. Das ergibt
46 bzw. 6909 Konfliktpaare. Die Kontrollen ersetzen keine Fremdgegenlese.
