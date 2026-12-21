Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: Lücken in einem Streifen und der gemeinsame Reparaturpreis

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main, 543824b](https://github.com/Justus42/covering-arrays-theory/tree/543824b184e9d7f397b0db0b4c545bacfe945745). Keine Repo-Änderung, kein Lean. Reparatur heißt hier **Löschen bis Mindestabstand drei**, nicht Relabeln und nicht die Forderung nach einer exakten Sollpartition.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Jeder** Streifenkern mit Mindestabstand drei verliert mindestens \(Q-d/(q-1)\) Plätze gegenüber der Sollgröße \(q^{q-1}\). | hergeleitet | Volles \(CA(q^q+d;q,q+2,q)\), \(Q=q^{q-2}\), keine Geradeneinfachheit nötig |
| Die Abschätzung hat einen nichtnegativen Schattendefekt \(E\). Bei \(E=0\) ist der alte Kern eindeutig ergänzbar. Kleine \(E\) erlauben eine quantitative Teilergänzung. | hergeleitet | Beliebige Teilkerne von Mindestabstand drei in einem Streifen |
| Lokale Löschbudgets können sich widersprechen: im vollständigen **geradeneinfachen 35er** sind beide Einzelbudgets 6; gemeinsam ist nur \(6+7\) oder \(7+6\) optimal. | nachgerechnet, vollständig | \(q=3\), ein echtes 5-spaltiges CA der Stärke 3, \(d=8\) |
| Zwei geradeneinfache 45er mit **identischen sämtlichen echten Projektionsmultimengen** und gleichen Einzeloptima haben am selben Kreuz einmal Aufpreis 0 und einmal 2. | Konstruktion hergeleitet, Optima nachgerechnet | \(q=3\), kein asymptotisches Fenster-Gegenbeispiel |

## 1. Der Streifenhebel im vollständigen Array

**Übernommen als Kontext.** In [Nr. 283/284](https://github.com/Justus42/covering-arrays-theory/blob/543824b184e9d7f397b0db0b4c545bacfe945745/docs/fernziel/R3_TQ_STREIFEN_OHNE_SOLLPARTITION_DOT.md) wird ein globaler kollisionsfreier Teilkern betrachtet. [Nr. 285](https://github.com/Justus42/covering-arrays-theory/blob/543824b184e9d7f397b0db0b4c545bacfe945745/docs/fernziel/R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md) misst Konflikte in den Schichten, in denen **beide** Anker fix sind. Hier ist nur **ein** Anker fix. Der andere bleibt vorerst als Label erhalten. Die Idee aus [Gay–Granha Jeronimo, §13](https://arxiv.org/html/2609.20780v2#S13) war, die Überlappungen der Richtungsreparaturen ausdrücklich zu messen; kein Codesatz daraus wird als mathematischer Eingang benutzt.

**Hergeleitet.** Sei \(q\ge3\), \(P=q^{q-1}\), \(Q=q^{q-2}\) und \(S\) ein volles CA mit \(q^q+d\) Zeilen, Stärke \(q\) und \(q+2\) Spalten. Fixiere zwei Anker \(u,v\) und einen Wert \(u=a\). Der Streifen \(S_a\) hat als Koordinaten die \(q\) alten Spalten und \(v\). Wähle **irgendeinen** Teilkern \(K\subseteq S_a\) mit Mindestabstand drei auf diesen \(q+1\) Koordinaten und schreibe \(|K|=P-h\). Die alte Projektion \(X_K\) ist injektiv und hat Mindestabstand mindestens zwei. Also liegt auf jeder alten Koordinatengeraden höchstens ein Wort aus \(X_K\). In jeder Richtung gibt es genau \(h\) alte Geraden ohne einen solchen Treffer.

Sei \(U_i\) die Vereinigung der fehlenden alten Geraden in Richtung \(i\), \(U=\bigcup_i U_i\), und \(s(x)=\sum_i \mathbf1_{x\in U_i}\). Für \(x\notin X_K\cup U\) gibt es auf jeder der \(q\) Geraden durch \(x\) genau einen Kernnachbarn. Zwei dieser Nachbarn haben alten Abstand zwei. Sie müssen verschiedene \(v\)-Labels haben, weil \(K\) auf alten Spalten **plus** \(v\) Mindestabstand drei hat. Damit erscheinen alle \(q\) Labels genau einmal.

Wähle zu jedem solchen alten \(x\) eine tatsächlich in \(S\) vorhandene Zeile mit altem Wort \(x\) (volle alte Projektion). Ihr \(v\)-Label findet sich unter den \(q\) Kernnachbarn, also stimmt die Zeile in der zugeordneten gemischten Projektion mit jenem Kernnachbarn überein: Man vergisst \(u\) und die entsprechende alte Richtung \(i\). Pro Richtung hat die gemischte Projektion \(q^q\) mögliche Tupel, alle getroffen, also **genau \(d\) Überschusseinträge**. Eine ihrer Fasern der Belegung \(m\) hat höchstens einen Kernnachbarn aus \(K\) und kann damit höchstens \(m-1\) verschiedene ausgewählte Außenzeilen bezahlen. Jede alte Vertreterzeile wird genau einmal berechnet. Deshalb gilt
\[
 qd \;\ge\; q^q-|K|-|U|. \tag{1}
\]
Das ist der Schritt, der die **volle Kopplung zur senkrechten Ankerfamilie** benutzt.

## 2. Exakter Schattendefekt und seine Starrheit

**Hergeleitet.** Betrachte für zwei Richtungen \(i,j\) die alten Koordinatenflächen \(F\) dieser Richtungen. In \(F\) liegen \(q-m_F\) Kernpunkte, höchstens einer pro paralleler Gerade. Damit fehlen je Orientierung genau \(m_F\) Geraden, und die fehlenden Geraden zweier Orientierungen schneiden sich dort in \(m_F^2\) Punkten. Über \(F\) summiert gilt \(\sum_F m_F=h\). Insbesondere
\[
 \sum_x s(x)=q^2h,\qquad
 \sum_x\binom{s(x)}{2}=\binom q2 h + \sum_{i<j,F}m_F(m_F-1).
\]
Setze \(E=(q^2-q+1)h-|U|\). Für \(s\ge1\) ist \(q(s-1)=2\binom{s}{2}+(q-s)(s-1)\); damit steht sogar die genaue Bilanz
\[
 \boxed{
 qE =
 2\sum_{i<j,F}m_F(m_F-1)
 +\sum_{x\in U}(q-s(x))(s(x)-1)\;\ge0 .
 } \tag{2}
\]
In (1) eingesetzt:
\[
 \boxed{
 d\;\ge\;(q-1)(Q-h)+E/q .
 } \tag{3}
\]

**Hergeleitet, Konsequenzen.** Schreibe \(c_a=|S_a|-P\ge0\), und sei \(\tau_a\) die minimale Löschzahl dieses einen Streifens bis Mindestabstand drei. Für ein größtes \(K\) ist \(h=\tau_a-c_a\). Folglich gilt für **jeden Wert jedes Ankers**
\[
 \tau_a\ \ge\ c_a+\max\left(0,\left\lceil Q-\frac{d}{q-1}\right\rceil\right).
\]
Im Fenster \(d\le C Q\) sind das \(c_a+(1-O_C(1/q))Q\) Löschungen pro Streifen. Insbesondere wäre schon **ein** Streifen mit einem Kern von Größe \(P-(1-\varepsilon)Q\) ein Fensterausschluss für \(q\) groß, weil er \(d\ge\varepsilon(q-1)Q\) erzwingt. Für einen exakten Streifen folgt \(d\ge(q-1)Q\). Umgekehrt ist kein lokaler Reparaturalgorithmus behauptet. Die Aussage verwendet gerade die im Einzelstreifen nicht vorhandenen gemischten Tests.

**Konkrete Anwendung auf einen vorhandenen Gegenmodelltyp (hergeleitet).** In [Nr. 301, §1 und §4](https://github.com/Justus42/covering-arrays-theory/blob/543824b184e9d7f397b0db0b4c545bacfe945745/docs/fernziel/R3_TQ_BTERM_ASYMPTOTISCH_ASTRA.md) werden je Label \(m\) Zentren eines perfekten Streifens durch ihre Nachbarzeilen ersetzt. Die unveränderten Zeilen des perfekten Streifens bilden einen Kern mit \(h=qm\). Bei \(m=o(Q/q)\) ist \(h=o(Q)\); damit kann **kein** solches vollständiges Einzelstreifenmodell als ganzer Streifen eines Diagonalarrays im Fenster vorkommen. Das gilt auch bei Schichtüberschuss \(c=(q-1)m=O(Q/q)\) in dieser gleichmäßigen Familie. Das lokale Gegenbeispiel zu einem kleinen \(B\)-Term bleibt richtig; ausgeschlossen wird seine **Einbettung im Fenster**, nicht der Einzelstreifen.

**Hergeleitet, Gleichheit und Stabilität.** Für \(E=0\) ist in jeder 2-Fläche \(m_F\le1\), und bei \(x\in U\) ist \(s(x)\) entweder 1 oder \(q\). Die Menge \(D=\{x:s(x)=q\}\) hat dann Größe \(h\): Für jedes Paar \(i,j\) ist \(U_i\cap U_j=D\) und \(|U_i\cap U_j|=h\). Jede fehlende alte Gerade enthält höchstens einen Punkt von \(D\), weil im zugehörigen \(ij\)-Schnitt höchstens eine fehlende \(j\)-Gerade liegt; zusammen mit \(|D|=h\) enthält sie genau einen. Also ergänzt \(D\) die **alten** Wörter zur Index-1-Tabelle der Stärke \(q-1\). Dies ist die eindeutige Ergänzung, denn jede Ergänzungszeile muss auf ausschließlich fehlenden Geraden liegen. Die Punkte von \(D\) haben untereinander Abstand mindestens drei.

Auch ohne Gleichheit kann man **mindestens** \(\max(0,h-E-qE/(q-1))\) alte Wörter wieder ergänzen. Tatsächlich
\[
 h-|D|\ \le\ \binom q2^{-1}\sum_{x\notin D}\binom{s(x)}{2}\ \le\ E ,
\]
denn für \(1\le s<q\) gilt \(\binom s2\le (q-1)(q-s)(s-1)/2\). Nun bezahle jede zusätzliche Belegung einer fehlenden \(i\)-Geraden durch Punkte von \(D\). Für eine \(ij\)-Fläche mit \(m_F\) fehlenden Geraden je Richtung liegen höchstens \(m_F\) solcher Punkte pro \(i\)-Gerade. In der Fläche fallen also höchstens \(m_F(m_F-1)\) Zusatzbelegungen für \(i\) an, für beide Richtungen höchstens das Doppelte. Summiert man über alle Paare, wird jede \(i\)-Zusatzbelegung \(q-1\) Mal gezählt. Nach (2) kann man alle Doppelbelegungen durch höchstens \(qE/(q-1)\) Löschungen aus \(D\) beseitigen. Die verbleibenden Punkte füllen jeweils eine ursprünglich fehlende Gerade in **allen** Richtungen. Dies ist eine Teilergänzung der alten Tabelle, noch keine Zuweisung von \(v\)-Labels.

**Hergeleitet, wo die Labels dazukommen.** Bei \(E=0\) gibt es für einen Ergänzungspunkt \(x\in D\) in jeder alten 2-Fläche durch \(x\) ein einziges fehlendes \(v\)-Label: Die \(q-1\) Kernwörter dort tragen verschiedene Labels. Zwei sich über eine alte Richtung schneidende Flächen haben dasselbe fehlende Label, falls ihr gemeinsamer 3-Würfel **keinen zweiten** Ergänzungspunkt enthält. Denn jede der beiden Zerlegungen des 3-Würfels in parallele 2-Flächen hat genau eine unvollständige Fläche; der fehlende Eintrag in der Summenmultimenge ist unabhängig von der Zerlegung. Der falsifizierbare Rest ist also die Synchronisation über 3-Würfel mit mehreren Löchern. Bei Mindestabstand vier von \(D\) funktioniert sie sofort: Der Graph der Richtungspaare mit gemeinsamer Richtung ist zusammenhängend, und alle solche Schritte sind sauber. Dann ergänzt man tatsächlich zu einem perfekten **Streifen**.

**Separater Hinweis zur Geradeneinfachheit.** Ein geradeneinfacher Streifen kann durch bloßes Löschen nicht zu einem exakten Streifen werden, sofern er anfangs überschüssig ist. Ein exakter Kern der Stärke \(q-1\) auf \(q+1\) Spalten ist ein perfekter Radius-1-Code: Die disjunkten Kugeln haben jeweils \(q^2\) Wörter und füllen den ganzen Raum. Eine zusätzliche Zeile des Streifens wäre in Abstand eins von einer Kernzeile. Das verbietet Geradeneinfachheit. Das Experiment unten verlangt deshalb keine exakte OA-Reparatur, sondern vergleicht **die zwei tatsächlichen Packungsoptima**.

## 3. Exakter gemeinsamer Reparaturpreis am Kreuz

**Hergeleitet.** Seien \(A=S_{u=a}\) und \(B=S_{v=b}\), \(J=A\cap B\). Auf jedem Streifen verbindet der Konfliktgraph zwei seiner Zeilen bei Hammingabstand höchstens zwei; gemeinsame Zeilen sind echte gemeinsame Knoten, keine zwei Kopien. Für eine unabhängige Menge \(L\subseteq J\) gilt
\[
 p_A(L)=|L|+\alpha\!\big(G[A\setminus J]-N_A(L)\big),
 \qquad
 p_B(L)=|L|+\alpha\!\big(G[B\setminus J]-N_B(L)\big).
\]
Dies sind die jeweils größtmöglichen Kerne mit **genau** der Spur \(L\). Es gibt keine weiteren Kopplungen zwischen exklusiven Zeilen der zwei Streifen, solange nur diese beiden Streifen repariert werden. Der Zusatzpreis gegenüber unabhängigen Einzeloptima ist daher genau
\[
 \delta_{\rm Kreuz}=\max_L p_A(L)+\max_L p_B(L)-\max_L\big(p_A(L)+p_B(L)\big).
\]
Die Zielfunktion zählt je Streifen seine Löschungen; eine im gemeinsamen Feld gelöschte Zeile belastet bewusst **beide** Streifenbudgets. Das ist nicht die Zahl verschiedener global gelöschter Zeilen. Der Satz \(\delta_{\rm Kreuz}>0\) bedeutet, dass es **kein** konsistentes Paar gibt, das beide individuellen Budgets hält.

**Nachgerechnet (35er).** Der Anhang enthält ein vollständiges \(CA(35;3,5,3)\), jede Projektion auf drei Spalten trifft alle 27 Wörter, jede Projektion auf vier Spalten ist injektiv. Für die Anker Spalte 3 und 4, Symbole 1 und 2 (Spalten ab 1, Symbole ab 0), haben beide Streifen 12 Zeilen, das Kreuz 5. Beide Einzeloptima behalten 6 Zeilen. Die gemeinsame Paretofront der **behaltenen** Größen ist exakt \((5,6),(6,5)\); \(\delta_{\rm Kreuz}=1\). Der kleine Zeuge entstand durch Mutation des 33er aus `scripts/fernziel/zweitpruefung_f/logs/f4a_N33_witness_own.txt`; dieser konkrete 33er selbst hat in diesem Test keinen positiven Kreuzpreis. Keine Minimalitätsaussage über 35.

**Hergeleitet / nachgerechnet (Randdaten-Gegenbeispiel).** Die beiden 45er im ZIP haben denselben Hintergrund aus 29 Zeilen (jede mit mindestens zwei Symbolen 2) und je 16 binäre Würfelzeilen: einmal gerade und einmal ungerade Parität auf fünf Koordinaten. Jede echte Spaltenprojektion vergisst mindestens eine der fünf binären Achsen. Umschalten eines vergessenen Bits gibt eine Bijektion der Beiträge beider Hälften **mit Multiplizitäten**. Der vollständige Prüfer bestätigt für beide Arrays Deckung und Geradeneinfachheit. Am Kreuz Spalte 1 und 5 mit Symbolen 1 und 0 haben beide Streifen je 16 und das gemeinsame Feld 6 Zeilen. Beide Einzeloptima behalten 6 und 6. Trotzdem ist die gemeinsame Front:

| Array | Gemeinsame Paare an der Paretofront | \(\delta_{\rm Kreuz}\) |
|---|---|---:|
| Plus | \((6,6)\) | 0 |
| Minus | \((4,6),(5,5),(6,4)\) | 2 |

Damit ist der Aufpreis **nicht einmal aus allen echten Projektionsmultimengen plus den beiden Einzeloptima** bestimmbar. Der Hintergrund wurde durch MILP gefunden; der Befund hängt **nicht** an einem MILP-Negativresultat. Die mitgelieferten Arrays werden direkt und alle lokalen unabhängigen Mengen vollständig geprüft. Der 45er-Vergleich ist endlich und nicht als asymptotischer Zeuge im kritischen Fenster zu lesen.

## 4. Wo der nächste Schritt liegt

**Hergeleitet als Zielmarke, keine Folgerung auf Lemma Z.** Für einen Fensterausschluss reicht jetzt **ein** Streifenkern mit \(h<(1-\varepsilon)Q\). Lokale exakte Verklebung als Hilfsannahme ist dagegen weder nötig noch in allgemeinen echten Arrays berechtigt. Gleichung (2) zeigt, welche Information über die Richtungen hinaus fehlt: auf zwei Richtungen gebündelte Fehlgeraden und Punkte, die zwischen zwei und \(q-1\) Löcher gleichzeitig sehen. Ich würde diese beiden Summen in einem fast optimalen Streifenkern gemeinsam mit den tatsächlichen fehlenden Gegenankerlabels auf den gemischten Fasern kontrollieren. Ein allgemeines Verfahren, das einen solchen Kern liefert, oder ein asymptotisches Gegenmodell liegt hier nicht vor.

**Reproduktion.** ZIP entpacken, `./run.sh` aufrufen. Python-Standardbibliothek; kein Solver, kein Netz. Jede Zeile der drei Zeugen und die angegebenen Paretofronten werden erneut geprüft.
