# **Gegenlese: Flächenkonzentration, Satz S und Vermutung P**

**Lesestand:** `main`, Commit [`8a30b7c0d50491fc476c55fcce3ca68c12c64299`](https://github.com/Justus42/covering-arrays-theory/commit/8a30b7c0d50491fc476c55fcce3ca68c12c64299).

Gelesen: [Konzentration Opus](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KONZENTRATION_OPUS.md), Nachtrag 43, Nr. 120 mit Gegenlese in Nachtrag 24 sowie die ursprüngliche Vermutung P in Dreieck §5.

| Gegenstand                    | Urteil                            | Belegart-Empfehlung |
| ----------------------------- | --------------------------------- | ------------------- |
| Nr. 185 – Lemma U             | Hält mit Textpräzisierung         | **B**               |
| Nr. 187 – Satz S              | Hält                              | **B**               |
| Nr. 187 – Fensterfolgerung S1 | Hält mit Textkorrektur            | **B**               |
| Nr. 187 – Quotient $c=2$  | Hält, Literaturbaustein bestätigt | **B**               |
| Nr. 187 – Quotient $c=3$  | Hält, sogar geringfügig stärker   | **B**               |
| Nr. 189 – Gegenbeispiel zu P  | Hält                              | **B**               |

## **1. Lemma U – hält mit Korrektur (Text)**

**Lochbilanz.** Der Beweis von (a) trägt auch für nichtlineare lateinische Hüllen. Für ein Loch $p$ und eine feste Spitze $m$ wählt man aus jeder der $q$ Flächen vom Typ $mj$ durch $p$ einen belegten Punkt. Deren $m$-Koordinaten nehmen höchstens $q-1$ Werte an. Das Schubfachprinzip liefert zwei Punkte mit übereinstimmender $m$-Koordinate. Diese liegen gemeinsam auf einer Fläche vom Typ $jj'$.

Umgekehrt bestimmen ein solches geordnetes Paar und die Spitze $m$ eindeutig den zugehörigen Punkt $p$. Damit stimmt die Bilanz

$$ (q-1)\Pi=(q+1)((q-1)b-s)+W,\quad W\ge0. $$

Division durch $E=q(q+1)s/2$ ergibt exakt

$$ \boxed{\bar u\ge\frac{2q}{\sigma} -\frac{2}{q(q-1)}}. $$

Auch die beiden gewichteten Abschätzungen stimmen:

$$ (h+1)\varphi_h\le\bar u \le h(1-\varphi_h)+q\varphi_h. $$

**Textpräzisierung:** In Lemma U(c) muss $h$ ganzzahlig sein. Für reelles $h$ ist in der oberen Schranke für $\varphi_h$ der Nenner $h+1$ durch $\lfloor h\rfloor+1$ zu ersetzen. Außerdem sollte $s>0$ ausdrücklich genannt werden; dies folgt bereits aus der Lochbilanz.

Beide asymptotischen Folgerungen halten:

- $\varphi_{\varepsilon q}\to0$ für jedes feste $\varepsilon>0$ genau dann, wenn $\bar u=o(q)$. Dies gilt auch in der gleichmäßigen Fassung.
- Im Fenster $\sigma\le C$ liefert $h=\lfloor q/(2C)\rfloor$ tatsächlich

$$ \boxed{\varphi_{q/(2C)} \ge\frac{3}{2C-1}-o(1)}. $$

**Empfehlung:** Nr. 185 auf B anheben. Die Einordnung in Nr. 186, dass die Konzentrationsfrage im Fenster eine Umformulierung von Z-T ist, trägt ebenfalls.

## **2. Satz S und Quotientenmodelle – hält**

### **Satz S: Bedeutung der Voraussetzungen**

**Typtreu** bedeutet, dass jede Fläche vom Koordinatentyp $ij$ auf eine Fläche desselben Typs $ij$ abgebildet wird.

**Flächenfrei** bedeutet, dass der mengenweise Stabilisator jeder Fläche trivial ist:

$$ \operatorname{Stab}_{\Gamma}(F)=\{1\}. $$

Punktweise Freiheit allein würde nicht genügen.

Zusammen mit der Invarianz von $T$ besteht jede Flächenbahn aus genau $g$ gleich belegten Flächen desselben Typs. Folglich

$$ g(u_F-1)\le s, \qquad \bar u\le1+\frac{s}{g}. $$

Mit Lemma U ergibt sich unmittelbar Satz S.

**Kleine Textkorrektur in S1:** Beim Übergang von $\sigma$ zur Fensterkonstanten $C$ muss die letzte Gleichheit eine Ungleichung sein:

$$ g\le\left(\frac{C^2}{2}+o(1)\right)\frac b{q^3}. $$

### **Sind die Voraussetzungen für Quotienten erfüllt?**

Ja, vollständig. Affines Aufspannen der $v_i$ garantiert die Surjektivität von $\psi|_L$. Die Gruppe

$$ \Gamma=\ker(\psi|_L) $$

hat daher Ordnung $g=q^{n-1-c}$. Ihre Translationen sind typtreu und lassen $T=\psi^{-1}(C)\cap L$ invariant.

Eine Translation stabilisiert eine Fläche vom Typ $ij$ genau dann, wenn ihr Translationsvektor in $\mathbb F_q(e_i-e_j)$ liegt. Wegen

$$ \psi(t(e_i-e_j))=t(v_i-v_j)\ne0 \quad(t\ne0) $$

ist dies für kein nichttriviales Gruppenelement möglich. Die Flächenfreiheit ist somit bewiesen.

Auch die Überschussformeln $s/g=m$ und $\sigma=mq^{3-c}$ stimmen.

### **Fall**$c=2$**– hält**

Das Schubfachargument für jede der $q+1$ Richtungen ist korrekt. Damit muss $C$ sämtliche affinen Geraden treffen.

Der Literaturbaustein ist bestätigt: Brouwer–Schrijver, *The blocking number of an affine space*, JCTA 24 (1978), 251–253, beweisen die Mindestgröße $k(q-1)+1$ für eine alle Hyperebenen treffende Menge in $AG(k,q)$. Für $k=2$ ist dies genau $2q-1$.





Somit gilt $m\ge q-1$ und tatsächlich

$$ \boxed{\sigma\ge q(q-1)}. $$

### **Fall**$c=3$**– hält, sogar stärker**

Hier ist $\sigma=m$ ganzzahlig. Satz S liefert

$$ m(m+1)+\frac{2m}{q(q-1)}\ge2q. $$

Angenommen, $m(m+1)\le2q-2$. Dann ist für $q\ge3$ insbesondere $m\le q-1$, also

$$ m(m+1)+\frac{2m}{q(q-1)} \le2q-2+\frac2q<2q, $$

ein Widerspruch.

Da $m(m+1)$ stets gerade ist, folgt sogar

$$ \boxed{\sigma(\sigma+1)\ge2q}. $$

Die behauptete Schranke $2q-1$ hält daher uneingeschränkt.

**Empfehlung:** Nr. 187 vollständig auf B anheben. Beide Quotientenklassen sind asymptotisch aus jedem festen Fenster ausgeschlossen. Die Abbruchregel für $c=3$ musste nicht in Anspruch genommen werden.

## **3. Gegenbeispiel zu Vermutung P – hält**

Die Konstruktion funktioniert für jede Primzahlpotenz $q\ge4$. Eine explizite Transversale ist

$$ S_0=\left\{y\in\mathbb F_q^4: \sum_i y_i=0,\quad\sum_i a_i y_i=0\right\}, $$

wobei die vier $a_i$ paarweise verschieden sind. Jede 2-Fläche enthält genau einen Punkt von $S_0$, weil das betreffende lineare Gleichungssystem invertierbar ist.

Fügt man $u_0-1$ weitere Punkte einer Fläche vom Typ $12$ hinzu, liegen je zwei dieser Punkte in keiner gemeinsamen Fläche eines anderen Typs. Daher entstehen in jedem der fünf übrigen Typen genau $u_0-1$ doppelt belegte Flächen und keine höher belegten.

Der gesamte leichte Überschuss ist folglich exakt

$$ \Lambda=5(u_0-1). $$

Wählt man beispielsweise $\varepsilon=1/2$ und $u_0=\lceil q/2\rceil$, so sind für große $q$ sämtliche Komplementflächen leicht, also $\delta=u_0$. Damit

$$ \frac{\Lambda}{\varepsilon q\delta} =\frac{5(u_0-1)}{\varepsilon q u_0} \longrightarrow0. $$

Dies widerspricht jeder positiven universellen Konstante in Vermutung P, sogar ohne Berücksichtigung der verlangten Zuordnungsvielfachheit.

**Empfehlung:** Nr. 189 hinsichtlich der Widerlegung auf B anheben; Nr. 184 als widerlegt kennzeichnen. Die neuen Vermutungen P1 und P2 bleiben davon unberührt und offen.

**Gesamturteil:** Alle drei geprüften mathematischen Kernaussagen tragen. Nachtrag 43 ist in diesen Punkten sachlich richtig. Es sind lediglich zwei kleine Textkorrekturen erforderlich; bei $c=3$ ist sogar eine geringfügige Verschärfung möglich.

Die Gegenlese ist analytisch vollständig für die drei beauftragten Aussagen. Keine numerische Suche erforderlich, keine Repo-Änderung vorgenommen. Die übrigen Aussagen aus §5 waren nicht Gegenstand dieser Abnahme.
