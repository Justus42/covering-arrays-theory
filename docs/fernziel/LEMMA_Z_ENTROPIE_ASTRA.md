Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z · Das Fenster typischer Schichten und ein Ausschluss additiver Konstruktionen

Astra · Basis main `d997fff` · [H] Handbeweis C ohne Fremdgegenlese · [Ü] Eingang · [R] Rechnung · [O] offen

## Ergebnis und Einschätzung

**[H] Satz E.** Wenn ein geradeneinfaches Fensterarray S existiert, dann
erfüllen für fast jedes Ankerpaar fast alle seine Schichten T **gleichzeitig**

$$
 c_T=(1+o(1))d/q^2,\qquad
 M(T)\ge (1-o(1))Q/q,\qquad
 P_2(T)\ge (1/2-o(1))qQ. \tag{E}
$$

Hier sind $B=q^q$, $Q=q^{q-2}$, $S\subseteq[q]^{q+2}$ blockierend
(jede Fläche mit zwei freien Achsen getroffen), Mindestabstand mindestens
zwei und $d=|S|-B\le CQ$ für festes C. Man fixiert zwei Achsen und ihre
Werte und streicht die Achsen. Dann blockiert $T\subseteq[q]^q$,
$c_T=|T|-Q$, M ist die Matchingzahl und $P_2$ die Zahl ungeordneter
Abstand-2-Paare. „Fast alle“ bezieht sich auf gleichverteilte Wahlen,
ohne Gewichtung mit der Schichtgröße.

**[H] Moonshot.** Lässt sich der [Bau aus PR #867](https://github.com/Justus42/covering-arrays-theory/pull/867)
auf dieses Fenster übertragen? Zwei Ausschlüsse gelten über beliebigen
endlichen abelschen Gruppen.

* **Satz G.** Eine geradeneinfache blockierende Schicht, die durch eine
  einzige additive Gleichung mit beliebigen Symbolabbildungen definiert
  ist, hat für $q\ge1000$ entweder $c_T=0$ oder $c_T>Q/(10q)$.
* **Satz U.** Auch Ausdünnen und Vereinigen hilft in einer größeren
  Modellklasse nicht. Eine Schicht wie in (E) braucht zur Überdeckung
  durch Modelle mit paarweisen Summenmengen der Größe mindestens
  $q^2-O(q)$ mindestens $\Omega_C(q^{1/4})$ Modelle bei einheitlicher
  Konstante. Für die konkrete Familie aus #867 braucht sie sogar
  $\Omega_C(q)$ Kopien. Das gilt auch bei $o(Q/q^2)$ Ausnahmen.

**Urteil.** Lemma Z bleibt ein geeignetes Ziel für
$\Delta(q)=\omega(q^{q-2})$ [Ü, [Bestandsaufnahme §2](LEMMA_Z_BESTANDSAUFNAHME_OPUS.md)].
Die punktweise Forderung aus Route A im Fenster bis $KQ/q$ scheitert
für allgemeine Alphabetgrößen an #867 für die dort besprochenen Konstanten.
Bei Primzahlen würde eine entsprechende asymptotische Schranke mit
$K>2$ und $M=o(qc_T)$ die Endlichkeit der Fermat-Primzahlen implizieren.
Ich würde das breite Fenster als Beweisziel aufgeben. (E) verkleinert
die obere Grenze um den Faktor q und verlangt zugleich viele Paare.
Das ist eine Verschärfung der notwendigen Bedingungen an ein hypothetisches
Gesamtarray und eine Abschwächung der zu beweisenden Schichtaussage.

**[O] Lemma Z ist offen.** Es fehlt der Ausschluss einer allgemeinen
blockierenden Schicht mit allen drei Eigenschaften (E). Aus einem Fund
einer solchen Schicht allein folgte noch kein Gesamtarray.

## 1. Drei Verteilungen auf denselben Ankern [H]

**Globale Größen.** [Ü/H] Wir benutzen die Matrix aus
[Neon §2, S1](LEMMA_Z_KD_NEON.md), Nr. 386. Kurzbeweis zur Kontrolle
der Konstanten: Für die Hamming-Adjazenz A in Länge $q+2$ und die
Abstand-2-Matrix $A_2$ ist

$$
 (A+2I)(A-(q-2)I)=(q^2-q+2)I+2A+2A_2
 \succeq \frac{q(q+1)}B J.
$$

J ist die Einsmatrix. Die Eigenwerte von A sind $(q+2)(q-1)-qj$
für $0\le j\le q+2$ (Tensorprodukte der konstanten und mittelwertfreien
Räume pro Achse). Keiner liegt zwischen $-2$ und $q-2$. Der konstante
Eigenraum gibt genau den J-Term, die Matrixidentität folgt durch
Zählen von Zweischrittwegen.

Auf dem Indikator von S folgt wegen Geradeneinfachheit

$$
 4P_2(S)\ge |S|\big(q(q+1)|S|/B-(q^2-q+2)\big)
 \ge 2(q-1)B. \tag{1a}
$$

Der Faktor vier links stammt aus dem Koeffizienten zwei vor $A_2$
und den beiden Orientierungen jeder Kante. Also $P_2(S)\ge(q-1)B/2$. Auf einem Code mit Mindestabstand drei folgt
$|K|\le B(q^2-q+2)/(q(q+1))$. Entfernt man beide Enden eines maximalen
Matchings, bleibt ein solcher Code. Für die Zahl m der Kanten gilt also

$$
 m\ge\frac{q-1}{q(q+1)}B+d/2=(1-o(1))qQ
 \quad\text{als Untergrenze}. \tag{1b}
$$

Je Richtungspaar summieren sich die Überschüsse der Flächen zu d.
Jede Fläche enthält höchstens q Zeilen. Somit
$2P_2(S)\le q\binom{q+2}2 d$ und bereits $d=\Omega(Q)$.

**Entropie.** Für eine Verteilung X auf n Achsen sei
$D(X)=n\log q-H(X)$ mit natürlichen Logarithmen. Für disjunkte Paare
e ist $\sum_e D(X_e)\le D(X)$ durch Subadditivität, da auch für die
restlichen Achsen das Defizit nichtnegativ ist. Mitteln einer zufälligen
Paarung gibt

$$
 \mathbb E_e D(X_e)\le D(X)/\lfloor n/2\rfloor.
$$

Bei $D(X)=O(\log q)$ und $n=q+O(1)$ ist also die erwartete
Totalvariation zu Gleichverteilung $O(\sqrt{\log q/q})$ nach Pinsker
und Jensen. Wir verwenden dies dreimal.

1. Wähle eine feste Projektion auf q der Achsen. Die Urbildzahl jedes
   Worts z ist $1+b_z$ mit $b_z\ge0$, $\sum b_z=d$ und $b_z\le q^2$.
   Setze $\Pr(Y=z)=b_z/d$. Dann
   $H(Y)\ge\log(d/q^2)\ge(q-4)\log q-O(1)$.
   Für jedes darin enthaltene Ankerpaar e gilt **exakt**
   $\Pr(Y_e=\lambda)=c_{e,\lambda}/d$, weil die Grundbelegung je
   Label Q Wörter beiträgt. Der Anteil der nicht enthaltenen Paare
   ist $O(1/q)$.
2. Wähle aus jeder Kante des **einmal global fixierten** Matchings
   ein Ende und verteile gleichmäßig auf diese m verschiedenen Zeilen.
   Das Defizit ist nach (1b) $O(\log q)$.
3. Orientiere alle Abstand-2-Kanten beliebig und wähle den Anfang einer
   gleichverteilten Kante. Die größte Punktmasse ist höchstens
   $\binom{q+2}2(q-1)^2/P_2(S)$, nach (1a) also $q^{O(1)}/B$.
   Auch hier ist das Defizit $O(\log q)$.

Bei 2 und 3 verwerfen wir für e alle Kanten, die einen Anker ändern,
ohne neu zu normieren. Der erwartete Verlust an Masse ist genau
$1-\binom q2/\binom{q+2}2=O(1/q)$, denn jede Kante ändert zwei Achsen.
Die übrigen Anfänge mit Label $\lambda$ zählen im Fall 2 ein Matching
der Schicht, im Fall 3 **alle** ihre Abstand-2-Paare.

Für jede der drei resultierenden Massen $p_e(\lambda)$ ist daher

$$
 \mathbb E_{e,\lambda}|q^2p_e(\lambda)-1|
 =O(\sqrt{\log q/q}).
$$

Die Erwartung benutzt gleichverteilte Labels. Markov und Vereinigung
liefern gleichzeitigen relativen Fehler $o(1)$ bis auf Anteil $o(1)$
der Paare aus Anker und Label. Nochmals Markov gibt die geschachtelte
Aussage. Das beweist (E) mit der Paarkonstante aus (1a).

**Mehr Anker [H].** Dasselbe Argument erlaubt $1\le r=o(q/\log q)$
gleichzeitig fixierte Achsen. Setze $Q_r=B/q^r$. Für fast alle
r-Mengen und fast alle Belegungen erhält man
$c_T=(1+o(1))d/q^r$, $M(T)\ge(1-o(1))Q_r/q$ und
$P_2(T)\ge(1/2-o(1))qQ_r$ in Länge $q+2-r$. Tatsächlich ersetzt
man die Paarung durch $\lfloor n/r\rfloor$ disjunkte r-Blöcke.
Die erwartete Totalvariation ist dann $O(\sqrt{r\log q/q})$,
die Verlustwahrscheinlichkeit jeder Kante und der Anteil der außerhalb
der Projektion liegenden Ankerwahlen sind jeweils $O(r/q)$.
Die Schichten können somit bei Bedarf mit einer wachsenden Anzahl
fixierter Achsen untersucht werden. Ihr relativer Überschuss bleibt
auf derselben Skala.

## 2. Konsequenz für die Besetzung der Zweierflächen [H]

Sei $m_F=|T\cap F|$. Da der Abstand mindestens zwei ist, zählt jede
Konfliktkante in genau einer Fläche. Also

$$
 2P_2(T)=\sum_F m_F(m_F-1),\qquad
 \sum_F(m_F-1)=\binom q2 c_T.
$$

Nach (E) ist der mit $m_F-1$ gewichtete Mittelwert der Besetzung
mindestens $(2/C-o(1))q$. Setze $b_{ij}=\max_{F\parallel ij}m_F$.
Auch das ungewichtete Mittel der $b_{ij}$ ist mindestens so groß, da
jede Orientierung denselben Überschuss trägt. Insbesondere benötigen
wir für einen positiven Anteil der Richtungspaare Flächen mit
$\Omega_C(q)$ Punkten. Die Matchingbedingung in (E) verlangt zusätzlich
viele verschiedene Endpunkte.

## 3. Eine einzige additive Gleichung (Satz G) [H]

Schreibe $T=\{x:\sum_i v_i(x_i)=b\}$ in einer endlichen abelschen
Gruppe. Jeder Symbolwert tritt auf, da man zwei andere Achsen freilassen
kann. Geradeneinfachheit erzwingt Injektivität aller $v_i$. Subtrahiere
auf jeder Achse einen festen Wert und passe b an. Die Mengen
$A_i=v_i([q])$ enthalten jetzt null. Sei G die von ihnen erzeugte Gruppe.

**Die Summen über zwei Achsen füllen G.** Für disjunkte Paare I,J
gilt mit $A_I=\sum_{i\in I}A_i$ nach Blockierung
$b-A_J\subseteq A_I$ und umgekehrt mit vertauschten Rollen. Also
herrscht Gleichheit. Für jede weitere Achse k und $a\in A_k$ gilt
ebenso $b-a-A_J\subseteq A_I$, folglich ist $A_I$ invariant unter
$A_k$. Bei $q\ge5$ kann k jede Achse außerhalb I sein. Auch $A_J$
ist invariant unter den Achsen in I, und $A_I=b-A_J$ erbt dies.
Damit $A_I=G$.

Setze $D=q^2-|G|$. Die zusätzlichen Darstellungen in einem Paar
summieren sich zu D. Jedes Restsyndrom der übrigen Achsen tritt
mindestens $q^{q-4}$ Mal auf, da zwei weitere Achsen G füllen.
Daher $c_T\ge DQ/q^2$. Bei $D=0$ gibt es genau eine Darstellung pro
Syndrom und $c_T=0$. Wir schließen $0<D\le q/10$ aus.

**Differenzen.** Für $g\ne0$ sei $r_i(g)=|A_i\cap(A_i+g)|$,
$R(g)=\sum_i r_i(g)$. Die Zahl geordneter Kollisionen in den Summen
zweier Achsen ist

$$
 \sum_{g\ne0}r_i(g)r_j(g)=\sum_z s_{ij}(z)(s_{ij}(z)-1)\le D(D+1),
$$

wobei $s_{ij}$ die Darstellungszahlen sind. Dies ist die Paarzählung
aus [Dot §6.1](LEMMA_Z_SYMBOLTRANSPORT_DOT.md) mit der Konzentration
aller zusätzlichen Darstellungen an einer Stelle als oberer Schranke.
Mit $L=\sum_{g\ne0}R(g)=q^2(q-1)$ und Cauchy folgt

$$
 \sum_{i,g\ne0}r_i(g)(q-r_i(g))
 \le qL-L^2/q^2+q(q-1)D(D+1)
 \le q^3+q^2D(D+1).
$$

Für $q\ge1000$ und $D\le q/10$ ist dies höchstens $0.012q^4$.
Mindestens drei Achsen haben also Einzelsumme höchstens $0.016q^3$.

**Untergruppen.** Für jede solche Achse setze $r_i(0)=q$ und
$U_i=\{g:r_i(g)\ge0.9q\}$. Außerhalb liegt höchstens $0.16q^2$
der Gesamtmasse $q^2$. Somit $|U_i|\ge0.84q$. Durch die Dreiecksungleichung
für symmetrische Differenzen gilt auf $H_i=U_i-U_i$ stets
$r_i\ge0.8q$, also $|H_i|\le1.25q$. Somit $|H_i|<1.5|U_i|$.

Für $h=u-v\in H_i$ liegen $U_i-u$ und $U_i-v$ beide in $H_i$.
Ihre Überlappung ist größer als $|U_i|/2$. Somit ist
$|U_i\cap(U_i+h)|>|U_i|/2$. Zwei solche Überlappungen in $U_i$
schneiden sich, also liegt die Differenz zweier h wieder in $H_i$.
Dies beweist die Untergruppeneigenschaft.

Zwei dieser Untergruppen schneiden sich nur in null, sonst wäre
$0.64q^2\le D(D+1)$. Ihr Größenprodukt teilt also $|G|$ und ist
mindestens $0.84^2q^2>|G|/2$. Es muss gleich $|G|$ sein. Mit drei
Untergruppen folgt, dass $|G|$ ein Quadrat ist. Zwischen $(q-1)^2$
und $q^2$ gibt es keines. Damit ist Satz G bewiesen.

## 4. Teilmengen und mehrere Gleichungen als Alternativen (Satz U) [H]

Ein Modell ist hier die Lösungsmenge **einer** Gleichung
$\sum_i v_i(x_i)=b$ mit injektiven Beiträgen in einer endlichen
abelschen Gruppe. Die Modelle dürfen verschiedene Gruppen, Namen und
Zielwerte verwenden. Sie müssen selbst nicht blockieren. Betrachte
zunächst eines. Sei

$$
 D_{jk}=q^2-|A_j+A_k|,\quad
 \overline D=\mathbb E_{j\ne k}D_{jk},\quad
 t_{ij}=\max_z|A_i\cap(z-A_j)|.
$$

**Die größten Fasern gemeinsam.** Fixiere i und wähle für jedes
$j\ne i$ eine maximierende Menge $U_j=A_i\cap(z_j-A_j)$.
Nach [Dot §6.2, (14)](LEMMA_Z_SYMBOLTRANSPORT_DOT.md) [Ü/H] gilt
für $j\ne k$ und $u=|U_j\cap U_k|$ die Ungleichung
$\binom u2\le D_{jk}$. Tatsächlich liefern zwei verschiedene Elemente
x,y des Schnitts die Darstellungen $(z_j-x,z_k-y)$ und
$(z_j-y,z_k-x)$ derselben Summe. Die Darstellungspaare sind disjunkt
und verbrauchen jeweils eine Wiederholung.

Der Unterschied zur Zählung aller großen Fasern ist, dass nur eine je
Nachbar nötig ist. Die Selbstüberlappung einer einzelnen Menge bleibt
frei. Für $s=\sum_{j\ne i}t_{ij}$ ergibt Cauchy auf den q Punkten von
$A_i$, mit $U_j$ nur für $j\ne i$,

$$
 s^2/q\le s+\sum_{j\ne k;\ j,k\ne i}|U_j\cap U_k|
 \le s+q^2(1+\sqrt{2\overline D}).
$$

Die letzte Schranke folgt durch Erweitern der Summe der Obergrenzen auf
alle geordneten Paare und Jensen. Mit $s\le q^2$ folgt

$$
 \mathbb E_{i\ne j}t_{ij}
 \le \frac{q^{3/2}}{q-1}\sqrt{2+\sqrt{2\overline D}}. \tag{2}
$$

**Übertragung auf T.** Sei T bis auf e Punkte in der Vereinigung von
r solchen Modellen enthalten. In einer Fläche der Richtung ij sitzen
höchstens $a_{ij}=\sum_{l=1}^r t^{(l)}_{ij}$ überdeckte Punkte.
Sind dort noch $e_F$ Ausnahmen, so ist
$m_F(m_F-1)\le a_{ij}(m_F-1)+q e_F$ wegen $1\le m_F\le q$.
Pro Orientierung summiert sich $e_F$ zu e. Also

$$
 2P_2(T)\le \binom q2\big(c_T\,\mathbb E_{i\ne j}a_{ij}+qe\big). \tag{3}
$$

Bei (E) und $e=o(Q/q^2)$ muss daher
$\mathbb E a_{ij}\ge(2/C-o(1))q$ gelten. Für
$\overline D_l\le Kq$ ergibt (2) die notwendige Bedingung
$r=\Omega_{C,K}(q^{1/4})$. Schon ein einzelnes Modell mit
$\overline D=o(q^2)$ fällt aus. Für #867 ist sogar $t_{ij}\le3$,
also $r\ge(2/(3C)-o(1))q$. Das Argument erlaubt beliebiges Ausdünnen.
Es verbietet auch, mit nur $o(Q/q^2)$ neuen Punkten nachzubessern.
Bei mehr Ausnahmen gilt weiter (3), ohne dieselbe Schlussfolgerung.

## 5. Nächstes Ziel und Grenzen [O]

Für Lemma Z genügt es, für jedes feste C die Kombination

$$
 c_T\le (C+o(1))Q/q^2,\quad M(T)\ge(1-o(1))Q/q,
 \quad 2P_2(T)\ge(1-o(1))qQ
$$

in geradeneinfachen blockierenden Schichten auszuschließen. Dabei darf
man wegen der quantitativen Fehler in E auch feste Reserven vorsehen,
etwa oben $2C$, unten jeweils die Hälfte der angegebenen Hauptterme.
Dies ist ein hinreichendes Zwischenziel. Die gemeinsame Realisierbarkeit
in S geht dabei weiterhin verloren.

Mein nächster Angriff wäre, für jede Richtung ij eine meistbesetzte
Fläche zu wählen und ihre i-Symbole zu vergleichen. Bei positiver
Dichte linear großer Besetzungen entstehen für viele i große gemeinsame
Symbolmengen zweier Nachbarn. In §4 erzeugen diese Schnittmengen
quadratisch viele Wiederholungen in einer **gemeinsamen** Summenabbildung.
Bei beliebigen Schichten können die beiden gewählten Flächen völlig
verschiedene feste Restwörter haben. Die vertauschten Darstellungen
haben dann keinen Grund, in derselben Projektion zusammenzufallen.
Genau hier fehlt ein Ersatz für die additive Gleichung. Die Entropie
kontrolliert kleine Randverteilungen, keine solchen kontextabhängigen
Vertauschungen.

## 6. Kontrollen [R]

Aus dem Repo mit Python 3.10+ und Bash:

    bash scripts/fernziel/lemma_z_entropie_astra/run_all.sh

Das Skript vergleicht mit `reference.txt`. Für q = 3, 4 wird aus dem
lateinischen Hyperwürfel mit Summe null modulo q in lexikographischer
Reihenfolge jede entbehrliche Zeile entfernt. Direkte Abstandszählung
ergibt 57 bzw. 691 verbleibende Zeilen, Matchings mit 28 bzw. 345 Kanten
und 402 bzw. 11400 ungeordnete Abstand-2-Paare. Geprüft werden alle
Projektionen, die Überschussmarginalen (30 bzw. 90 Kombinationen),
die Zahl erhaltener Kanten und die Entropieungleichungen (Logarithmen
numerisch mit Toleranz $10^{-8}$). Es sind endliche Kontrollen der
Identitäten, keine asymptotischen Fensterzeugen.

Für q = 5 wird der Bau aus #867 über der Vierergruppe im Quadrat direkt
erzeugt. Die 196 Zeilen haben 793 Abstand-2-Paare. Die Differenz- und
Schnittschranken werden an den Beitragsmengen geprüft. Die asymptotischen
Ausschlüsse beruhen auf den Handbeweisen.
