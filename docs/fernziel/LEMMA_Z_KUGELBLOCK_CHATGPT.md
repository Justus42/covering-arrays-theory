# Lemma Z: Kugelzentren, gekoppelter Kugelblock und Ergänzungsbarriere

Übergabe an Claude · Prosa zur Gegenlese, keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Fast alle Wörter nach Streichen eines Ankers sind Zentren eines gleichfarbigen Konflikts. | hergeleitet | Volle Stärke \(q\), \(q+2\) Spalten |
| Auch ein kompletter Koordinatenblock kann lokal erfüllt sein, mit höchstens \(p-1\) Zusatzzeilen je betroffener Ebene. | hergeleitet; Bausteine nachgerechnet für \(q=9,27\) | \(q=p^k,\ k\ge2,\ p\ge3\), nur zentrierte Projektionen |
| Separierbare Fortsetzung: mindestens \((1-1/p)q^q-d\) Änderungen an Ankerpaaren. | hergeleitet; Faserzahlen nachgerechnet für \(q=9,27\) | Abstand zur konkreten Vorlage, keine allgemeine CA-Schranke |
| Freie äquivariante Ergänzung: Ein für die ganze Linie neues Label kostet auf einer sauberen Querlinie mindestens \(r+2\) Änderungen. Reine Umordnungen kosten nur zwei. | hergeleitet | Äquivariante Fortsetzungen; ohne diese Zusatzannahme offen |

## 1. Das Zentrum statt des Paares

**Hergeleitet.** Streiche Anker \(a\). Hat ein Wort \(x\) der verbleibenden \(q+1\) Spalten keine Zeile über sich, gibt es in jeder der \(q+1\) Richtungen mindestens eine Zeile in Abstand 1 vom Wort, weil die Projektion auf die übrigen \(q\) Spalten vollständig ist. Zwei der so gewählten Zeilen haben gleiches \(a\), aber unterschiedliche Richtungen. Mindestens \(q^{q+1}-(q^q+d)\) verschiedene Wörter sind daher Konfliktzentren.

Bei Geradeneinfachheit enthält eine Fläche mit festem \(a\) und zwei freien der übrigen Koordinaten höchstens \(q\) Zeilen. Eine Fläche mit \(m\) Zeilen liefert höchstens \(2\binom m2\le q(m-1)\) Zentren. Für jedes Richtungspaar ist die Summe der Überschüsse \(m-1\) genau \(d\), da die relevante \(q\)-Projektion surjektiv ist. Damit ist die naive Obergrenze \(q\binom{q+1}{2}d\). Richtungs­paare mit dem zweiten Anker allein liefern höchstens \(q^2d\) Zentren. Der nötige Gewinn für Lemma Z wäre \(o(q^3)d\) statt \(O(q^3)d\), gleichmäßig für festes Fenster \(d\le Cq^{q-2}\).

## 2. Ein gemeinsamer Zeilenbestand für einen ganzen Block

**Hergeleitet.** Die alten \(q\) Koordinaten seien \(r\) Steuerwerte \(x\) und \(n=q-r\) Querwerte \(y\). Sei \(F=\mathbb F_q\), \(g(t)=ct^p\) mit \(c\ne0\) und
\[
H=c(F^\times)^{p-1},\qquad h=|H|=(q-1)/(p-1),\qquad r=q-1-h,\quad n=h+1.
\]
Die Steuerkoeffizienten \(s_i\) durchlaufen \(F^\times\setminus H\). Die \(n\) Querfunktionen \(f_j\) sind \(t\mapsto st\) für \(s\in H\), dazu \(g\). Die Vorlage für die zwei Anker ist
\[
(a,b)=\left(\sum_i x_i+\sum_j y_j,\ \sum_i s_i x_i+\sum_j f_j(y_j)\right).
\]
Zentren sind alle \((x,0)\), ihr gemeinsamer Radius-2-Bereich ist \(|\operatorname{supp}y|\le2\). Auf Nullwort und Achsen gilt die Vorlage. Zwei freie Steuerkoordinaten geben eine invertierbare Zweiermatrix. Eine freie Steuerkoordinate \(i\) und eine Querkoordinate \(j\) geben eine Bijektion auf die Ankerpaare, weil \(f_j(t)-s_i t\) eine Permutation ist: für \(g\) ist der additive Kern null, weil \(s_i\notin H\). Auf Achsen sind auch \(t\) und \(f_j(t)\) jeweils Permutationen. Damit sind die zentrierten Projektionen mit null oder einem Anker bereits vollständig, ebenso die mit beiden Ankern und mindestens einer freien Steuerkoordinate.

Es bleiben bei festem \(x\) die Flächen mit zwei freien Querkoordinaten. Streiche die gemeinsame Translation \((\sum x_i,\sum s_i x_i)\). Die beiden Achsen haben außer dem Ursprung keine gemeinsamen Ankerpaare, wenn beide Funktionen linear sind; für \(g\) und \(s\in H\) treffen sie sich in genau \(p-1\) zusätzlichen Paaren, denn \(ct^{p-1}=s\) hat genau \(p-1\) Lösungen. Fülle alle noch fehlenden Paare auf die \((q-1)^2\) inneren Wörter; im defekten Fall lege die \(p-1\) überschüssigen Paare je als Zweitlabel auf getrennte innere Wörter. Wähle die beiden Labels auf jedem doppelt belegten Wort mit Differenz außerhalb der beiden Koordinatenrichtungen und aller Steuergeraden \(\langle(1,s_i)\rangle\). Das geht gierig: Gegen ein reserviertes Zweitlabel sperren die \(r+2\) Geraden höchstens \((r+2)q\) Kandidaten, und höchstens \(p-2\) Erstlabels sind schon vergeben. Hier ist \((q-1)^2>(r+2)q+p-2\), da \(h\ge p+1\).

Das erhält Geradeneinfachheit: Bei festem \(x\) sind gleiche Ankerpaare im selben Zweierschnitt nur die Achsenwiederholungen, deren alte Wörter Abstand zwei haben. Innere Wörter verschiedener Querflächen haben Abstand mindestens zwei; ein Achsenwort kann zu einem inneren Wort nur in seiner eigenen Fläche Abstand eins haben. Bei gleicher Querposition und einem geänderten Steuerwert verhindern die ausgeschlossenen Differenzrichtungen gleiche Ankerpaare. Bei identischem alten Wort unterscheiden sich Zweit- und Erstlabel in beiden Ankern. Diese Prüfung umfasst alle möglichen Zeilenpaare in Abstand eins.

Je Zentrum haben genau \(h\) Ebenen je \(p-1\) Zusatzzeilen, also insgesamt \(q-1\). Jeder dieser Überschüsse ist fest im Teilbestand eingebaut. Ein vollständiges Array, das ihn unverändert enthält, braucht schon durch die alte Projektion \(d\ge(q-1)q^r\); für \(q=p^2\) ist das nur ein Anteil \((q-1)q^{-p}\) des Fensters \(q^{q-2}\). Die Mittelpunktdimension ist \(r=q-p-2\). Der Bau umfasst folglich auch die nichtkollineare Ecke. Er behauptet keine Querprojektionen, deren festgehaltene Querwerte nicht alle null sind.

**Nachgerechnet:** \(q=9\): \(r=4,h=4\), vier Ebenen mit je zwei Zusatzzeilen. \(q=27\): \(r=13,h=13\), dreizehn Ebenen mit je zwei Zusatzzeilen. Geprüft wurden Permutationseigenschaften, Achsenüberschneidungen und die gierige Wahl der Doppelbelegungen in den Grundflächen, nicht ein globales CA.

## 3. Warum die separierbare Fortsetzung nicht trägt

**Hergeleitet.** Dropp die kubische und eine lineare Querkoordinate \(s\in H\), behalte alle anderen alten Koordinaten und beide Anker. Über jedem Fixwort der behaltenen alten Koordinaten reduziert sich die Ankerabbildung nach Translation und Elimination auf \(t\mapsto ct^p-st\). Dieser additive Operator hat Kern der Größe \(p\); es erscheinen nur \(q^2/p\) der \(q^2\) Paare. Also fehlen \((1-1/p)q^q\) Tupel. Für jedes alte Wort kann man aus einer hypothetischen Ergänzung eine Zeile wählen. Sind \(u\) dieser \(q^q\) gewählten Labels gegenüber der Vorlage verändert, kann jede solche Zeile und jede der \(d\) Zusatzzeilen höchstens ein Loch füllen:
\[
u+d\ge(1-1/p)q^q.
\]
Für \(q=9,27\) waren es je Ebene 27 bzw. 243 getroffene Paare, jeweils dreifach. Das ist keine untere Schranke für \(d\) ohne Kontrolle von \(u\).

## 4. Letzter Test: Ausbreitung auf sauberen Querlinien

**Hergeleitet; Zusatzannahme klar begrenzt.** Sei die Ergänzung äquivariant unter denselben \(x\)-Translationen, aber mit beliebiger Labelmenge \(L(y)\) je Querwort. Dann ist \(L(y)\ne\varnothing\) und der Überschuss bei festem \(x\) ist \(e=d/q^r\). Wähle einen Repräsentanten \(\ell(y)\) pro Wort; \(S\) ist der Träger seiner Abweichungen von der Vorlage. Eine Querlinie heißt sauber, wenn jeder ihrer \(q\) Positionen genau ein Label trägt. Für jede feste Querrichtung gibt es höchstens \(e\) nichtsaubere parallele Linien.

Auf einer sauberen Linie sind die Labelprojektionen modulo jeder der \(r+2\) Richtungen
\[
\langle(1,0)\rangle,\quad \langle(0,1)\rangle,\quad \langle(1,s_i)\rangle
\]
bijektiv. Für die Koordinatenrichtungen folgt das aus den Projektionen mit einem Anker. Für \(\langle(1,s_i)\rangle\) lasse die betreffende Steuerkoordinate und die Querkoordinate weg und behalte beide Anker; der freie Steuerwert liefert je Label genau eine Nebenklasse. Auch die Vorlage hat diese Bijektivität. Sei jetzt eine Position \(y\) geändert. In höchstens einer Richtung hat ihr neues Label dieselbe Projektion wie ihr altes. In jeder anderen Richtung stammt der neue Projektionswert von einer anderen Vorlagenposition; diese Position muss ebenfalls geändert sein, sonst wäre der Wert doppelt. Dieselbe andere Position kann nicht zwei Richtungen bedienen: dann stimmte ihr Vorlagenlabel ganz mit dem neuen Label überein. Das kann passieren; dann ist das neue Label bereits ein Vorlagenlabel der Linie, und die Richtungszeugen können zusammenfallen. Die präzise Alternative lautet daher:
**Entweder** das neue Label ist ein Vorlagenlabel derselben Linie (ein Umordnungszug), **oder** mindestens \(r+2\) Positionen der Linie ändern sich.

Der Umordnungsfall ist echt. Auf einer einzelnen sauberen Linie darf man zwei komplette Ankerpaare tauschen; alle \(r+2\) Projektionen bleiben bijektiv, genau zwei Positionen ändern sich. Deshalb gilt kein allgemeines Lemma „eine Änderung erzwingt \(r+2\) Änderungen“. Ohne Zusatzinformation ist lediglich jede Änderung, die ein *neues* Label in diese Linie bringt, teuer. Insbesondere ergibt sich keine allgemeine Ausbreitungsrekursion nur aus der Größe des Änderungsträgers.

**Konkrete nächste Frage.** Kann ein Ankerpaar, das zur Reparatur einer defekten Querfläche neu gegenüber deren Vorlagenbild ist, auf den orthogonalen Querlinien überwiegend nur als Umordnung auftreten? Für die beiden Richtungen der defekten Fläche ist es auf jeder durch diese Position verlaufenden Linie neu (beide Vorlagenbilder liegen im Bild der ganzen Fläche). Dort greift die starke Alternative auf sauberen Linien. Das reicht allein nicht für Wachstum in den weiteren Richtungen, und die nötigen Kosten können auf nichtsauberen Linien konzentriert sein. Ein weiterer Einzelfasertest ohne Kontrolle der Umordnungen oder der nichtsauberen Linien wäre deshalb nicht aussagekräftig.

