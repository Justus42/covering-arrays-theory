# Lemma Z · Überzählige Kugeltreffer und die Grenze der Lift-Reduktion

## Ergebnis zuerst

**[H] Teilsatz ohne Lift-Annahme.** In einem hypothetischen geradeneinfachen
Fensterarray haben bei jedem Ankerpaar fast alle Schichten T

$$
 \boxed{D(T):=\sum_y (|B_1(y)\cap T|-1)_+\ \ge (1-o(1))qQ.} \tag{1}
$$

Hier ist $B_1$ die abgeschlossene Hammingkugel, $Q=q^{q-2}$.
Daraus folgen $P_2(T)\ge (1-o(1))qQ/2$ und
$M(T)\ge(1-o(1))Q/(2q)$. Für die exakte Schwelle (iv) verwenden
wir weiterhin Satz E bei zufälligem Ankerpaar.
Bei (iii) müssen für (1) $\Omega_C(Q/q)$ schwere Flächen je $\Omega_C(q)$
Wörter mit **beschränkt vielen weiteren mehrfach besetzten Flächen
an einer ihrer Achsen** enthalten (§2).

**[H/Ü] Anwendung.** Für *alle* Lifts vom Korang höchstens fünf
unter (i)–(iii), ohne Spaltenbedingung, gilt
$D(T)\ll_C q^{20/21}Q$. Damit entfällt für (1) auch der Restfall
reicher Ebenen aus Nr. 446. Schon eine Approximation bis auf
$o(Q/q)$ Wörter durch solche Lifts ist ausgeschlossen (§3).

**[H] Grenze des ursprünglichen Ziels.** Auf isolierten Schichten mit (i)–(iii)
kann man (v) bei Erhalt jedes Matchings nachträglich erzwingen, falls
$D(T)\le(1-\eta)Q$ für festes $\eta>0$ oder allgemeiner genügend paarweise verträgliche
Kugellöcher vorhanden sind. Dabei darf C um eine feste Konstante
wachsen. Die zusätzlich erzeugten Paare lassen sich auf Flächen
konzentrieren, denen *jede Mischung* von Lifts vom Korang
$\le(1-\epsilon)q$ nur $o(1)$ ihrer eigenen Paarmasse zuweist
(§§4–5). Es gibt explizite Beispiele zu (i)–(iii),(v) mit diesem
Verhalten und minimalem Korang q. Bei $q=7$ gilt im Test sogar (iv).

**[O]** Weder $(Z_E)$ für isolierte Schichten noch Lemma Z ist
entschieden. Insbesondere wird (1) aus dem Gesamtarray gewonnen.
§6 formuliert zwei getrennte offene Fragen.

Astra · Basis [main 1eba26f8](https://github.com/Justus42/covering-arrays-theory/tree/1eba26f8) ·
[H] Handbeweis C ohne Fremdgegenlese · [R] exakte endliche Rechnung ·
[Ü] übernommener Eingang · [O] offen. Außerhalb der Stufen.

## 1. Vom Gesamtarray zur einzelnen Schicht [H/Ü]

[Ü] Wie in [Satz E, Nr. 441](LEMMA_Z_ENTROPIE_ASTRA.md) sei
$S\subseteq[q]^{q+2}$ von Mindestabstand mindestens zwei, treffe jede
Fläche mit zwei freien Achsen und habe Größe $B+d$, $B=q^q$,
$0\le d\le CQ$ bei festem C. Die Wahl zweier Ankerachsen und ihrer
Symbole liefert nach Streichen der beiden Achsen eine Schicht
$T\subseteq[q]^q$. Es gelten (i) Mindestabstand mindestens zwei und
(ii) Blockierung. Für fast alle Wahlen gilt auch (iii)
$c_T=|T|-Q\le 2CQ/q^2$ nach Satz E. Die weiteren Forderungen in
[$(Z_E)$](GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md)
sind (iv) $M(T)\ge Q/(2q)$ und (v) $P_2(T)\ge qQ/4$.
M und $P_2$ zählen die maximale Matchinggröße bzw. alle ungeordneten
Kanten im Abstand-2-Graphen.

Schreibe $h_A(y)=|A\cap B_1(y)|$ und definiere D wie in (1)
in jeder Länge.

[H] **Direkte Fassung für jedes feste Ankerpaar.** Fixiere die beiden
Achsen. Bezeichne mit $P_a$ die Projektion des Streifens zum ersten
Symbol a auf die q übrigen Achsen, mit $P'_b$ die entsprechende
Projektion zum zweiten Symbol b. Innerhalb jedes Streifens ist die
Projektion injektiv nach Mindestabstand zwei. Beide Projektionen
treffen jede Koordinatengerade, denn man kann die freie Ankerachse
und die Geradenachse variieren. Schreibe
$|P_a|=qQ+d_a$, $|P'_b|=qQ+d'_b$. Alle Überschüsse sind nichtnegativ,
$\sum_a d_a=\sum_b d'_b=d$.

Sei $T=T_{ab}$ und $r_{ab}=|(P_a\cap P'_b)\setminus T|$.
Über einem Restwort z liegen in S genau $m_z$ verschiedene
Ankerpaare mit paarweise verschiedenen ersten und zweiten Symbolen.
Sie tragen $m_z^2-m_z$ zur Summe der r bei. Also

$$
 \sum_{a,b} r_{ab}=\sum_z m_z(m_z-1)\le qd.
$$

Auf jeder Koordinatengeraden in $P_a$ markiere alle Wörter bis
auf eines, wobei das Wort aus T, falls vorhanden, immer verschont
bleibt. Es gibt je Richtung $d_a$ Markierungen. Nach Entfernen
aller markierten Wörter und von T verbleibt eine Menge von mindestens
$(q-1)Q-c_T-(q-1)d_a$ paarweise verträglichen Kugellöchern von T,
also Wörtern mit Abstand mindestens zwei von T und voneinander.
Dasselbe gilt für $P'_b$. Die beiden Mengen überschneiden sich in
höchstens $r_{ab}$ Wörtern. Die Zahl der Kugellöcher insgesamt ist
durch Summieren der Kugelgrößen genau
$(q-1)Q-(1+q(q-1))c_T+D(T)$. Damit

$$
 D(T)\ge(q-1)Q+(q^2-q-1)c_T
          -(q-1)(d_a+d'_b)-r_{ab}. \tag{1a}
$$

Bei gleichverteiltem $(a,b)$ ist der mittlere Verlust aus den letzten
beiden Termen höchstens $(2q-1)d/q=O_C(Q)$. Markov beweist (1)
für jedes feste Achsenpaar außerhalb eines Anteils $O_C(q^{-1/2})$
der Labels mit Fehler $O(\sqrt q Q)$ gegenüber $(q-1)Q$.
Zur Existenz einer Schicht mit (1) und (iii) genügt sogar für jedes
Ankerpaar $\sum_{a,b}c_{T_{ab}}=d$, denn mindestens die Hälfte der
Labels erfüllt (iii). Für die Aussage „fast alle“ bei (iii) verwenden
wir Satz E mit zufälligem Achsenpaar.

**Zweiter Beweis über die Kugeln.** Bei zufälligen Ankern und
Labels gewinnen wir die Untergrenze $D(T)\ge(1-o(1))D(S)/q^2$
für fast alle Wahlen. Für S gilt durch Summieren der Kugelgrößen

$$
 D(S)\ge (1+(q+2)(q-1))|S|-q^{q+2}\ge(q-1)B.
$$

Fixiere an jedem y mit $h_S(y)\ge2$ einen Treffer als Wurzel und
ziehe von ihm je eine Kante zu den anderen Treffern. Diese
$h_S(y)-1$ Kanten erhalten das Label y. Beide Enden unterscheiden
sich von y in jeweils einer und untereinander in zwei Achsen.
Wähle gleichverteilt eine der insgesamt $D(S)$ markierten Kanten.
Das Label Y hat größte Atommasse höchstens $(q+2)/D(S)$.
Sein Entropiedefizit gegenüber der Gleichverteilung ist also $O(\log q)$.

Für ein zufälliges Ankerpaar e ist das mittlere Defizit von $Y_e$
höchstens das Gesamtdefizit geteilt durch $\lfloor(q+2)/2\rfloor$
(Entropiesubadditivität auf einer zufälligen Paarung, wie in Satz E).
Nach Pinsker und Jensen ist die erwartete Totalvariation zur
Gleichverteilung $O(\sqrt{\log q/q})$. Verwirft man jede Kante, die
einen Anker ändert, kostet dies im Mittel höchstens $4/(q+2)$ der
Masse. Sei $p_e(\lambda)$ die übrige Masse bei Label $Y_e=\lambda$,
ohne Neunormierung. Dann gilt
$\mathbb E_{e,\lambda}|q^2p_e(\lambda)-1|=o(1)$ für gleichverteilte Labels.

Alle überlebenden Kanten bei einem y bilden weiterhin einen Stern
in der Schicht. Verschiedene y mit gleichem Ankerlabel bleiben nach
Streichen der Anker verschieden. Also gilt
$D(T_{e,\lambda})\ge D(S)p_e(\lambda)$. Das ergibt (1) durch Markov,
auch in der geschachtelten Fassung „für fast alle Paare fast alle Labels“.

**Vergleich mit den ursprünglichen Tests.** Für jede Schicht mit (i)

$$
 D(T)\le\sum_y\binom{h_T(y)}2=2P_2(T),\qquad
 D(T)\le 2q(q-1)M(T). \tag{2}
$$

Jede Konfliktkante hat zwei gemeinsame Nachbarn. In jeder Kugel
bilden alle Treffer eine Clique. Die Endpunkte eines maximalen
Matchings überdecken alle Kanten, lassen also in jeder Kugel höchstens
einen Treffer übrig. Jeder Endpunkt hat $q(q-1)$ echte Nachbarn,
und um ihn selbst gibt es keinen Überschuss. Das beweist (2).
Für Lemma Z genügt somit schon der Ausschluss von (i)–(iii) und
$D(T)\ge qQ/2$ für alle großen q und jedes feste C.
Für den ursprünglichen Test (iv) allein reicht die asymptotische
Schranke aus (2) bei (1) knapp nicht.

## 2. Welche schweren Flächen zählen [H]

Setze $J=\binom q2$, $e_F=|T\cap F|-1$ und bezeichne mit $F_{ij}(x)$
die ij-Fläche durch x. Für $x\in T$ sei

$$
 n_i(x)=\#\{j\ne i:e_{F_{ij}(x)}>0\},\qquad
 w_i(x)=\sum_{j\ne i}e_{F_{ij}(x)}.
$$

In jeder Orientierung ist $\sum_F e_F=c_T$. Jede mehrfach besetzte
Fläche hat $1+e_F\le2e_F$ Wörter. Es folgt

$$
 \sum_{x,i} n_i(x)\le4Jc_T,\qquad
 D(T)\le L(T):=\sum_{x,i}\min(q-1,w_i(x))\le4P_2(T). \tag{3}
$$

Hier und in (4) läuft x über T. Für die mittlere Schranke zähle zu x die Nachbarn y in Richtung i,
die noch mindestens einen weiteren Treffer haben. Es gibt höchstens
$q-1$ solche y. Jeder weitere Treffer unterscheidet sich von x in
i und genau einer weiteren Achse j und bestimmt y eindeutig, also
gibt es höchstens $w_i(x)$ solche y. Über alle x,i erhält man vor
Abschätzung $\sum_{h_T(y)\ge2}h_T(y)\ge D(T)$. Ohne Kappung zählt
$\sum w_i(x)$ jede Kante viermal.

Sei $0<a<1$, $b\ge1$. Nenne eine Fläche schwer bei $e_F\ge aq$.
Sei N die Zahl geordneter Tripel $(x,i,j)$ mit schwerer Fläche
$F_{ij}(x)$ und $n_i(x)\le b$. Dann

$$
 L(T)\le 4Jc_T q(a+1/b)+qN. \tag{4}
$$

Für $n_i>b$ benutze die Kappung und (3), sonst für jeden positiven
leichten Beitrag höchstens $aq$ und für jeden schweren höchstens q.
Bei (iii) und $D(T)\ge qQ/2$ wähle etwa $a=1/(32C)$ und
$b=32C$. Dann $N\ge Q/4$. Es gibt insgesamt höchstens
$2Jc_T/(aq)$ orientierte schwere Flächen. Daher tragen
$\Omega_C(Q/q)$ davon je $\Omega_C(q)$ der gezählten Wörter
(streiche Flächen mit weniger als $aq/(16C)$ solchen Wörtern,
die zusammen höchstens $Q/8$ beitragen). Nur die erste freie
Achse i ist hier ausgezeichnet.

## 3. Ausschluss im Korang fünf [H/Ü]

Sei nach separater Symbolumbenennung $T=\{x:\Lambda x\in W\}$,
mit Spalten $v_i$ vom Rang r über $\mathbb F_q$. Für große q sind je
zwei Spalten unabhängig [Ü, Nr. 446 §1]. Für $r\le4$ genügt
$P_2=O_C(Q)$ aus derselben Quelle.

Für $r=5$ hat jede ij-Fläche als Bild eine Klasse der Ebene
$B_{ij}=\langle v_i,v_j\rangle$. Liegen in $B_{ij}$ genau s Spalten, so gilt an jedem x einer mehrfach besetzten ij-Fläche
$n_i(x)\ge s-1$. Denn alle Paare aus i und einer anderen dieser
Spalten erzeugen dieselbe Ebene und liefern durch x dieselbe
Besetzung. Folglich benutzt N nur Ebenen mit $s\le b+1$.

[Ü] Nach der h-Fassung aus
[Nr. 446 §5](LEMMA_Z_BRUECKE_ZE_ASTRA.md#5-von-richtungen-zu-paaren)
ist der Anteil aller Achsenpaare, die eine schwere Fläche haben
und deren Ebene höchstens $b+1$ Spalten enthält,
$O_C(a^{-9}\sqrt{(b+1)/q})$ für die unten benutzten Parameter.
Je geordnetem Paar gehören höchstens $2c_T$ Wörter zu mehrfach
besetzten Flächen. Also liefern (3)–(4)

$$
 D(T)\le L(T)\ll_C qQ\left(a+b^{-1}
                  +a^{-9}\sqrt{(b+1)/q}\right).
$$

Mit $a=q^{-1/21}$ und $b=q^{1/21}$ folgt die behauptete Schranke.
Dabei wächst $aq$ und die Schwellenbedingung $a^2q/4\ge2$ aus
Nr. 446 gilt für große q. Der Beweis kontrolliert auch die reichen
Ebenen, ohne etwas über ein Matching in den übrigen Richtungen
vorauszusetzen.

**Stabilität.** Für beliebige Wortmengen T und A in Länge q gilt
$D(T)\le D(A)+(1+q(q-1))|T\setminus A|$, durch Monotonie und
Einfügen einzelner Wörter. Ist A ein solcher Lift mit (i)–(iii)
(auch mit anderer fester Konstante), erzwingt (1) also
$|T\setminus A|\ge(1-o(1))Q/q$. Das gilt auch bei freier Wahl der
Symbolumbenennungen. Die Schranke betrifft die ganze Schicht.

**Eine Variante bei beliebigem Rang [H].** Angenommen, bis auf
$o(q^2)$ Paare liegen die beiden Spalten gemeinsam in einem von
$k=o(q)$ linearen Dreiräumen. Dann ist ebenfalls $D(T)=o(qQ)$.
Das gilt auch, wenn man nur die Paare mit einer schweren Fläche
überdecken kann, für jede feste Schwelle a mit eigener Wahl der Räume.

In der Tat, fixiere einen solchen Raum U mit mindestens einem
Spaltenpaar. Jede affine U-Klasse zerfällt in q Klassen der zugehörigen
Ebene, jede von W getroffen. Schreibe ihre W-Besetzung als $q+u$.
Die u sind nichtnegativ und summieren sich zu $c_T/q^{q-r}$.
Eine schwere Fläche zu irgendeinem Paar in U verlangt $u\ge aq$.
In diesen Klassen gilt $q+u\le(1+1/a)u$. Nach Rückheben liegen
alle so beteiligten Wörter in einer Menge der Größe höchstens
$k(1+1/a)c_T$. In (3) kosten sie höchstens $q^2$ je Wort,
zusammen $o(qQ)$. Die Ausnahmepaare kosten höchstens $4qc_T$
je Paar und die leichten Beiträge zusammen höchstens $4Jc_T aq$.
Lasse erst q wachsen, dann a gegen null gehen. Das erfasst auch
[Opus' Korang-6-Beispiel, Teil 2](GEGENLESE_BRUECKE_ZE_OPUS.md)
mit $q-3$ Spalten in einem Dreiraum.

## 4. Wie sich (v) zu einer Schicht hinzufügen lässt [H]

Die folgende Aussage betrifft das ursprüngliche $(Z_E)$. Die Idee
der Überlagerung stammt aus [Fables Satz Z2](LEMMA_Z_ZWEIG_B_FABLE.md).
Für (i) dürfen zusätzliche Wörter nur aus den Kugellöchern kommen.

**Satz.** Erfülle T (i)–(iii). Es gebe eine Menge U von mindestens
$\beta qQ$ Wörtern mit Abstand mindestens zwei von T und voneinander,
$\beta>0$ fest. Für jedes feste $K>1/\beta$ gibt es dann für alle
großen q eine Obermenge $T'=T\cup R$, $R\subset U$, mit

$$
 |R|=\lfloor KQ/q^2\rfloor,\qquad
 \frac{4P_2(R)}{qQ}\ge K\beta-o(1),\qquad
 M(T)\le M(T')\le M(T)+|R|. \tag{5}
$$

Damit gelten (i)–(iii),(v) mit $C'=C+K/2$ und ein etwaiges (iv)
bleibt erhalten. Zudem ist $D(T')\le D(T)+O_K(Q)$.

**Beweis.** Wähle $A=\prod_i A_i$ mit $|A_i|=m_i$ so, dass

$$
 p=\prod_i(m_i/q)=(1+o(1))K/(\beta q^3)\ge K/(\beta q^3),
 \qquad q-m_i=3\log q+O_{K,\beta}(1).
$$

Dazu runde $q(K/(\beta q^3))^{1/q}$ zunächst überall auf, dann
einzeln ab, solange die untere Grenze hält. Ein Rundungsschritt
ändert das Produkt um einen Faktor $1+O(1/q)$. Bei unabhängiger
gleichverteilter Wahl der $A_i$ hat $U\cap A$ im Mittel mindestens
$KQ/q^2$ Wörter. Wähle eine Realisierung mit mindestens diesem Wert
und daraus R der angegebenen Größe s.

In jeder ij-Orientierung liegen die Wörter aus R auf höchstens
$p q^q/(m_i m_j)=(1+o(1))KQ/(\beta q^3)$ Flächen. Cauchy für
die Besetzungen liefert je Orientierung mindestens
$\tfrac12 s((1-o(1))\beta q-1)$ Paare. Summieren über J beweist
(5). Jede zusätzliche Matchingkante braucht ein neues Wort.
Die Schranke für D folgt aus §3.

**Wann gibt es U?** Zum einen genügt die Einbettung von T in eine
Menge der Größe $qQ$ von Mindestabstand zwei. Zum anderen genügt
ganz ohne Strukturannahme $D(T)\le (1-\eta)Q$ für festes $\eta>0$.
Dies umfasst nach (2) den Fall $P_2(T)\le (1-\eta)Q/2$.

Zum Beweis sei H die Menge aller Kugellöcher. Dann

$$
 |H|=q^q-(1+q(q-1))|T|+D(T)\ge (q-O_C(1))Q.
$$

Für eine Koordinatengerade G ohne T-Wort und $k_G=|G\cap H|$
gilt $\sum_{y\in G} h_T(y)\ge q-1$. Jede der $q-1$ Flächen durch
G liefert mindestens ein T-Wort außerhalb G, das einen Nachbarn
auf G hat. Daher
$(k_G-1)_+\le\sum_{y\in G}(h_T(y)-1)_+$.
Geraden mit T-Wort tragen kein Loch. Summiert folgt

$$
 \sum_G(k_G-1)_+\le qD(T).
$$

Markiere auf jeder nichtleeren Lochgeraden alle bis auf ein Loch
und nimm als U die nirgends markierten Löcher. Es bleiben mindestens
$|H|-qD(T)\ge (\eta-o(1))qQ$. Hier ist der Faktor vor Q wesentlich.
Für beliebiges $D(T)=O(Q)$ liefert diese Rechnung keine positive
Konstante. Als Alternative genügt $\sum_G\binom{k_G}2=O(qQ)$,
denn dann hat der Abstandsgraph zu Distanz eins auf H beschränkten
mittleren Grad. Eine zufällige Reihenfolge liefert durch Auswahl der
vor allen Nachbarn stehenden Punkte im Mittel
$\sum_{x\in H}1/(1+\deg x)\ge |H|^2/(|H|+2\sum_G\binom{k_G}2)$
verträgliche Löcher.

## 5. Kein Lift kleinen Korangs sieht die neue Paarverteilung [H]

Eine Zufallsfläche zu einer Schicht mit $P_2>0$ erhält man durch ein
gleichverteiltes Konfliktpaar und seine eindeutige Fläche. Betrachte
das Ereignis E, dass alle *festen* Koordinaten der Fläche zu ihren
$A_i$ aus §4 gehören. Sämtliche Kanten mit einem Ende in R liegen in E.

Für **jeden** Lift L vom Korang $r\le(1-\epsilon)q$ mit (i) und
$P_2(L)>0$, auch nach separaten Symbolumbenennungen, gilt

$$
 \Pr_L(E)\le (\max_i m_i/q)^{q-r-2}=O_{K,\beta}(q^{-3\epsilon}).
 \tag{6}
$$

Sind die Spalten paarweise unabhängig, kann man den Exponenten
$q-r-2$ durch $q-r$ ersetzen. Zum Beweis bedinge auf die Orientierung
ij und den Wert der Restwortsumme im Quotienten nach
$\langle v_i,v_j\rangle$. Alle Restwörter derselben Faser haben
dieselbe Besetzung und somit dieselbe Paarzahl. Die bedingte Verteilung
ist also gleichverteilt auf der Faser. Wähle eine Basis unter den
projizierten Restspalten. Alle Nichtbasissymbole sind unabhängig
gleichverteilt, denn die Basissymbole sind dann eindeutig bestimmt.
Es gibt mindestens $q-2-r$ solche Symbole, bei unabhängigen Paaren
genau $q-r$. Umbenennungen ändern die Größen der erlaubten Mengen
nicht. Das beweist (6) auch für jede konvexe Mischung solcher
Flächenverteilungen, ohne Beschränkung der Anzahl der Komponenten.
Die Abschätzung ist eine Aussage über normierte Paarmasse. Eine
beliebige nachträgliche Auswahl einzelner Flächen aus jedem Lift
wäre durch (6) nicht kontrolliert.

**Anwendung auf (iv).** Gäbe es Schichten mit (i)–(iv) und den U
aus §4, erhielte man zu jedem festen $\rho>0$ Schichten mit (i)–(v)
und $\Pr_{T'}(E)\ge1-\rho$. Denn $2P_2(T)\le qJc_T$,
während (5) einen beliebig großen festen Vorfaktor erlaubt. Die neue
Konstante in (iii) hängt dann auch von $\rho,\beta$ ab.
Für $P_2(T)=o(qQ)$ genügt jedes feste $K>1/\beta$, um
$\Pr_{T'}(E)=1-o(1)$ zu erreichen. Die Totalvariation zu jeder
Mischung wie in (6) geht in diesem Fall gegen eins.

**Explizite Familie für (i)–(iii),(v).** Indiziere die Achsen mit
$t\in\mathbb F_q$ und starte bei

$$
 T_0=\{x:\sum x_t=\sum t x_t=0\},\qquad
 U=\{x:\sum x_t=0\}\setminus T_0.
$$

Jede Fläche enthält genau ein Wort von $T_0$, weil die zugehörige
Zweispaltenmatrix invertierbar ist. Die Paritätsgleichung sichert (i)
für die Vereinigung. Es gilt $|U|=(q-1)Q$. Wähle etwa
$\beta=3/4$, $K=2$. Hier kann man in einer festen Ordnung jeweils
die ersten $m_i$ Symbole verwenden und die ersten s geeigneten
Wörter nehmen. Denn bei jeder Belegung der ersten $q-2$ Koordinaten
aus dem Produkt haben die letzten beiden zusammen mindestens
$m_{q-1}+m_q-q$ Ergänzungen zur Parität null (Schnitt zweier
Symbolmengen), von denen höchstens eine in $T_0$ liegt. Das gibt
mindestens $(1-o(1))p qQ$ geeignete Wörter. In (5) gilt für große q sogar (iii) mit $C=4$,
da $c_{T_0}=0$. Alle Konflikte liegen in E. Folglich ist der minimale
Korang nach Umbenennungen **genau q**. Bei kleinerem Rang wären die
Spalten paarweise unabhängig nach (i)–(iii) und die schärfere Fassung
von (6) gäbe eine Wahrscheinlichkeit echt kleiner eins.
Weiter gilt $M(T')\le |R|$ und $D(T')=O(Q)$, da $D(T_0)=0$.
Das zeigt die Grenze von (a) auch bei maximalem minimalem Korang.

## 6. Die verbleibende Hürde [O]

* **Für Lemma Z** genügt nach §§1–2 folgender rein lokaler
  Ausschluss ohne Rangparameter. Für jedes feste $a>0$ und jedes
  feste b sollen unter (i)–(iii) nur $o(Q)$ Tripel aus (4) vorkommen.
  Gleichwertig zur Forderung für alle a,b ist $L(T)=o(qQ)$
  (in der Rückrichtung trägt jedes gezählte $(x,i)$ mindestens
  $\min(aq,q-1)$ bei und wird höchstens b-mal gezählt).
  Offen ist, wie man die schweren Flächen bei wechselnden Restwörtern
  auf wenige Paare $(x,i)$ zwingt. Die Zählung in §3 benutzt dafür
  die Gleichheit ganzer Ebenenklassen. Die bloße Größe von $P_2$
  erzwingt sie nach §5 nicht.
* **Für $(Z_E)$ selbst** muss man auch den Bereich $D(T)=o(qQ)$
  kontrollieren. Zum Beispiel ist in der Klasse der Schichten in einer
  Paritätshülle der Ausschluss von (i)–(v) für jedes feste C
  äquivalent zum Ausschluss von (i)–(iv) für jedes feste C.
  Die nichttriviale Richtung ist (5), das die Hülle erhält.
  Ohne Hülle bleibt offen, ob eine Schicht mit großem Matching und
  genügend verträglichen Löchern existiert. §5 ist kein unbedingtes
  Gegenbeispiel zu (b) unter allen fünf Annahmen.

## 7. Kontrollen [R]

Aus dem Repo mit Python 3.10+ und Bash, nur Standardbibliothek

    bash scripts/fernziel/lemma_z_ze_ohne_lift_astra/run_all.sh

[Prüfer](../../scripts/fernziel/lemma_z_ze_ohne_lift_astra/check.py) ·
[Referenzausgabe](../../scripts/fernziel/lemma_z_ze_ohne_lift_astra/reference.txt)

* $q=3,4$. Aus der Paritätshülle modulo q in Länge $q+2$ entfernt
  das Skript lexikographisch alle jeweils entbehrlichen Wörter.
  Für jede Ankerwahl stimmen die Summen von D über die Schichten mit
  der direkten Rechnung unter Sperren der beiden Achsen überein.
  Die Streifenschranke (1a) wird bei jeder Belegung geprüft.
  Im Mittel bleiben $468/1025$ bzw. $95/166$ von $D(S)$ erhalten.
  Geprüft werden auch (3) und die mittlere Verlustschranke.
* $q=5$. Die Basisschicht, eine Überlagerung mit drei Symbolen je
  Achse und ein Austausch des Nullworts gegen vier Achsennachbarn
  prüfen die Lochzählung. Beim Austausch sind es 488 Löcher,
  15 Markierungen und 473 übrig gebliebene verträgliche Löcher.
* $q=11$. Im Beispiel aus Nr. 446 §6 erhält man nach Division durch
  die Kerngröße $P_2=3692$, $D=2200$. Die Rechnung zählt pro
  Syndrom die Treffer in Abstand höchstens eins mit Vielfachheiten.
* Für die Tabelle nehmen wir alle zulässigen Zusätze aus §5 mit
  $A_i=\{0,\ldots,m-1\}$, ohne Ausdünnen. Gezählt wird pro
  Orientierung mit den beiden Restsummen als Zustand. Der Überschuss
  ist die Zahl der Zusatzwörter bei diesem Zustand innerhalb des
  Produkts. Außerhalb des Produkts der Restalphabete ist er null.

| q | m | $c_T$ | $P_2$ | (iii) mit C = 4 und (v) | (iv) |
|---:|---:|---:|---:|---|---|
| 7 | 4 | 1 932 | 68 964 | ja | ja |
| 13 | 8 | 39 028 895 568 | 9 321 852 753 876 | ja | nein |
| 17 | 11 | 27 983 280 784 388 448 | 15 747 789 388 696 434 008 | ja | nein |

Für $q=7$ zählt das Skript zusätzlich alle Flächen direkt an den
18 739 Wörtern und alle Paare ein weiteres Mal durch Ändern zweier
Symbole. Ein explizit geprüftes Matching in die Basisschicht sättigt
alle Zusätze, also $M=1932>Q/(2q)=1200{,}5$. Die Flächen mit
Überschuss 1, 2, 3, 4 haben Häufigkeiten 7476, 6972, 4872, 1134.
Alle Paare liegen in E, während bei unabhängigen Spalten und
Korang fünf höchstens $16/49$ der Paarmasse dort liegen können.
Bei 13 und 17 genügt bereits $M\le c_T<Q/(2q)$. Der Test zeigt,
warum die endliche Erfüllung aller fünf Bedingungen das asymptotische
Ziel nicht widerlegt.
