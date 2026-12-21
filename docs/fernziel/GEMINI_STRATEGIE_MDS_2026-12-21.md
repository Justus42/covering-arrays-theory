Der Weg von $q = 9$ zur allgemeinen nichtlinearen MDS-Vermutung führt **nicht** über größere Computer-Klassifikationen, sondern über einen gezielten Methodenwechsel: weg von der *Eindeutigkeit* isolierter Zweierschnitte hin zur *Nicht-Erweiterbarkeit* über alle Schichten hinweg. Der erfolgversprechendste Hebel liegt an den beiden äußersten Rändern — dem unteren Rand $t = 4$ (wo ein einzelner Satz Bushs Schranke für *alle* $t \ge 4$ drückt) und dem oberen Rand $d = 5$ (direkt neben Bespalovs $d = 4$-Beweis).

---

## 1. Die zwei Wände vor der Gesamtvermutung

Bevor man neue Werkzeuge baut, lohnt ein nüchterner Blick darauf, warum der bisherige Ansatz ab $q = 10$ bzw. $q = 11$ an harte Grenzen stößt:

* **Die Kombinatorik-Wand:** Bei $q = 9$ startet die Hebung bei $96$ Spezies von $4$-MOLS($9$), gewonnen aus der vollständigen Liste der lateinischen Quadrate der Ordnung $9$. Schon bei der nächsten Primzahl $q = 11$ explodiert die Zahl der lateinischen Quadrate auf eine völlig unaufzählbare Größenordnung — vollständige MOLS-Startlisten für $q \ge 10$ gibt es schlicht nicht.


* **Die Desargues-Falle:** Der geometrische Weg in §5.1 schließt $(p+2, p^t, d)_p$ bis $t \approx (3p/8)^{1/3}$ nur *unter der Annahme* aus, dass jede projektive Ebene der Ordnung $p$ desarguessch ist. Wer versucht, zuerst alle Laguerre- oder projektiven Ebenen von Primzahlordnung zu klassifizieren, trägt eine jahrhundertealte, vermutlich schwerere Vermutung auf dem Rücken mit.



Der entscheidende Mutmacher: **Die Gesamtvermutung braucht gar keine Klassifikation projektiver Ebenen.** Weder Bushs Beweis für $t = 3$ (ungerades $q$) noch Bespalovs Beweis für $t = q - 1$ ($d = 4$, ungerades $q$) bestimmt, wie die Schnitte aussehen — beide nutzen allein, dass sich *kein* solches Objekt um eine weitere Schicht erweitern lässt.

---

## 2. Realistischer Stufenplan

Statt die volle Vermutung frontal anzugreifen, lässt sie sich in vier sauber gestaffelte Teilziele zerlegen (zuerst für **ungerade Primzahlen $p$**, weil dort zusammengesetzte Effekte wie die unbekannte MOLS-Zahl bei $q = 10$ entfallen):

| Etappe | Konkretes Ziel | Warum genau hier ansetzen? | Realistische Hürde |
| --- | --- | --- | --- |
| **0. Basis sichern** | `q = 9` abschließen (F8-Filter auf den $69$ nicht einbettbaren $4$-MOLS, `t=5,6,7`-Audits, `hexagon:2610.00217v1` prüfen) | Sauberes Fundament und $215$-Klassen-Labor für alle späteren Tests an nichtlinearen Codes

 | Technisch / organisatorisch |
| **1. Zwischenklassen** | $(p+2, p^t, d)_p$ unter schwächeren Strukturannahmen: additive Codes, Gruppencodes, Codes mit kleiner Automorphismengruppe (aufbauend auf Astra 337)

 | Erlaubt kontrollierte Brücken vom linearen zum unbeschränkten Fall; liefert direkt publizierbare Teilsätze | Mittel (überbrückt die Lücke zu beliebigen Codes noch nicht) |
| **2. Unterer Rand ($t = 4$)** | $(p+2, p^4, p-1)_p$ für alle ungeraden Primzahlen $p$ (erster offener Fall: $p = 11$) | **Doppelter Gewinn:** Durch Verkürzen von $(p+t-2, p^t, p-1)_p$ um $t - 4$ Stellen drückt dieser *eine* Satz Bushs Schranke $n \le p + t - 2$ sofort für **alle** $4 \le t < p$ auf $p + t - 3$. | Hoch, aber Defizienz $\delta = 1$ (eindeutige Netz-Vervollständigung!) |
| **3. Oberer Rand ($d = 5$)** | $(p+2, p^{p-2}, 5)_p$ (direkt unter Bespalovs $d = 4$, $t = p - 1$)

 | Berührt keine projektiven Ebenen; angreifbar über Spektraltheorie / Bitrades im Hamming-Graph | Hoch (kein komplett regulärer Code mehr) |
| **4. Mitte & gerade/zusammengesetzte $q$** | $5 \le t \le p - 3$ sowie $q = p^e$ und $q = 10$ (dort bei $n = 12$ ab $t = 6$ offen, bei $n = 11$ ab $t = 5$)

 | Schließt die Gesamtvermutung; braucht vermutlich ein neues allgemeines Prinzip | Sehr hoch |

---

## 3. Fünf kreative Methodentransfers (mit ehrlichem Haken)

Um nicht in bloße Analogie-Inflation zu verfallen, enthält jeder Vorschlag die **exakte mathematische Brücke**, den **neuen Hebel**, den **ehrlichen Haken** und einen **sofort prüfbaren ersten Test**.

### 1. Gewebegeometrie (Blaschke–Bol–Chern) & feldfreies Tangenten-Lemma

In der klassischen Differentialgeometrie untersucht man $k$-Gewebe (Familien von $k$ Blätterungen in allgemeiner Lage) über ihre **abelschen Relationen** und die **Blaschke-Krümmung** — ein genaues Pendant zu euren endlichen Netzen und zu Segres Tangenten-Lemma.

* **Die Brücke:** In Balls linearem Beweis spielen die $\delta = t - 3$ fehlenden Tangentialhyperebenen durch einen $(t-2)$-Teilbogen die Hauptrolle. Bei **$t = 4$** ($(q+2, q^4, q-1)_q$) hat jeder Zweierschnitt $C_{ij}(a, b)$ die Defizienz **$\delta = 1$** ($q$-Netz der Ordnung $q$) und lässt sich daher **eindeutig und völlig ohne Körper** zu einer affinen Ebene $\Pi_{ij}(a, b)$ vervollständigen. Die einzige fehlende Parallelklasse $T_{ij}(a, b)$ ist die *exakte nichtlineare Tangentenrichtung* (eine kanonische Partition von $C_{ij}(a, b)$ in $q$ Blöcke der Größe $q$ mit paarweisem Abstand $q$).
* **Der neue Hebel:** Nimm eine einzelne externe Zeile $w \in C_1(1)$ (ohne Einschränkung $w = (0,\dots,0)$) neben einer Laguerre-Schicht $C_1(0)$. Im abgeschlossenen Zweierschnitt $\overline{\Pi}_{1,2}(0,0)$ schneiden die $q$ Geraden $x_j = 0$ ($j = 3,\dots,q+2$) zusammen mit der Ferngeraden $\ell_\infty$ ein **duales $(q+1)$-Oval** aus (kein Punkt liegt auf drei dieser Geraden, da $d_H \ge q - 2$). Weil $q$ ungerade ist, liefert reine Parität auf jeder Tangenten-Geraden $L \in T_{1,2}(0,0)$, dass $L$ **genau einen** der $q$ eindeutigen Grad-1-Punkte $p_j$ trifft — *völlig ohne Desargues*! Parallel dazu fragt die Gewebegeometrie für alle $t$ nach **globalen modularen abelschen Relationen** $\sum_i f_i(x_i) \equiv 0 \pmod p$ auf dem *ganzen* $(p+2)$-Code (dem $p$-Rang der gesamten Punkt-Codewort-Inzidenzmatrix), statt nur auf einem einzelnen $4$-Netz.
* **Ehrlicher Haken:** Ein einzelnes duales Oval existiert auch in nicht-desarguesschen Ebenen; der Widerspruch muss erst aus der **Verklebung** der $q + 1$ dualen Ovale in derselben Laguerre-Schicht $C_1(0)$ kommen (analog zu Segres Lemma der Tangenten in $\mathrm{PG}(3, q)$). Beim $p$-Rang ist selbst Moorhouses Vermutung für einzelne $4$-Netze offen.
* **Erster Test:** Prüft für $t = 4$ an einer einzelnen Schicht $C_1(0)$, ob bereits die Existenz von *einem* Außenwort $w$ (oder von zwei gekoppelten Außenwörtern $w, w'$ in derselben Schicht $C_1(1)$) über die kanonischen Partitionen $T_{ij}$ eine Paritäts- oder Kreuzungs-Obstruktion erzeugt — und vergleicht den globalen $p$-Rang der $215$ Klassen bei $q = 9$.



### 2. Endliche Permutationsgruppen & nicht-abelsche Wachstumssätze (Burnside, EKR auf $S_p$)

Euer größter offener Engpass in §5.3 lautet: In einem beliebigen $k$-Netz von Primzahlordnung $p$ lassen sich nicht ohne Weiteres zwei zyklische Tripel mit gemeinsamem Klassenpaar erzwingen. Die Theorie der Permutationsgruppen macht daraus eine scharfe Aussage über *Teilmengen von $S_p$*.

* **Die Brücke:** Ein $3$-Netz (lateinisches Quadrat) der Primzahlordnung $p$ ist äquivalent zu einer **scharf transitiven Teilmenge** $S \subseteq S_p$ der Größe $p$ mit $\mathrm{id} \in S$ (für alle $\sigma \ne \tau$ ist $\sigma^{-1}\tau$ fixpunktfrei). Nach **Burnsides Satz** erzeugt jedes solche $S$ entweder eine $2$-transitive Gruppe (meist $A_p$ oder $S_p$) oder liegt in $\mathrm{AGL}_1(p)$. Da jedes Nicht-Translations-Element in $\mathrm{AGL}_1(p)$ einen eindeutigen Fixpunkt hat, *muss* im zweiten Fall $S = \mathbb{Z}/p$ sein — also exakt ein zyklisches Tripel! Ein $k$-Netz besteht somit aus $k - 2$ scharf transitiven Mengen $S^{(1)}, \dots, S^{(k-2)} \subseteq S_p$, die paarweise **genau 1-schneidend** sind ($\sigma^{-1}\tau$ hat genau einen Fixpunkt).
* **Der neue Hebel:** Die nicht-abelsche Fourier-Analyse und Darstellungstheorie auf $S_p$ (wie bei Erdős–Ko–Rado für Permutationen, Ellis–Friedgut–Pilpel) erlaubt es, die Indikatorfunktionen $1_{S^{(i)}}$ auf die niedrigdimensionalen irreduziblen Darstellungen von $S_p$ (die Haken-Darstellungen $(p-1,1)$, $(p-2,2)$, $(p-2,1,1)$) zu projizieren und scharfe Spektralschranken (Hoffman–Delsarte für den $1$-Schnitt-Graphen auf $S_p$) auf die **gekoppelten** $p$ Nachbarschnitte eines $3$-Schnitts anzuwenden.
* **Ehrlicher Haken:** Für ein *einzelnes* $k$-Netz zeigen die Evans/Pott-Beispiele (etwa $k = 6$ bei $p = 11$), dass nicht-zyklische Mengen lange koexistieren können. Der Hebel trägt nur, wenn man die Kopplung von $p$ Schichten gleichzeitig in die Charaktersumme steckt.


* **Erster Test:** Projiziert $1_{S^{(i)}}$ für zyklische Netze und für die Evans/Pott-Beispiele bei $p = 7$ und $p = 11$ auf die Standarddarstellung und prüft, wie stark die gemeinsame Bedingung aus $p$ benachbarten Schichten das Spektrum einengt.

### 3. Spektrale Graphentheorie & Eigenfunktionen-Theorie im Hamming-Schema (für $d = 5$)

Bespalov (2022) und Vorob'ev (2025) haben $d = 4$ ($t = q - 1$) nicht über Geometrie, sondern über die feine Struktur von Eigenfunktionen und *equitable partitions* im Hamming-Graphen $H(n, q)$ gelöst.

* **Die Brücke:** Die Fourier-Transformation des Indikators $1_C$ eines $\mathrm{OA}(q^t; t, n, q)$ verschwindet auf allen Eigenräumen $U_1, \dots, U_t$ des Hamming-Graphen. Für **$d = 5$** ($n = q + 2$, $t = q - 2$) lebt $1_C - q^{-4}$ **ausschließlich in den vier obersten Eigenräumen** $U_{q-1} \oplus U_q \oplus U_{q+1} \oplus U_{q+2}$ (bei $d = 4$ sind es die obersten drei). Das ist ein extrem schmalbandiges $\{0, 1\}$-Objekt.
* **Der neue Hebel:** Techniken aus der Theorie der **minimalen Eigenfunktionen**, **Bitrades** (Krotov–Potapov) und der **ganzzahligen Quotientenmatrizen** (lokale $q$-adische Teilbarkeitsbedingungen an die Nachbarschaften zweier Codewörter) greifen *ohne* jede Linearitäts- oder Desargues-Annahme — und umgehen die gesamte MOLS-Klassifikation.
* **Ehrlicher Haken:** Bei $d = 5$ haben die disjunkten Radius-2-Kugeln zusammen das Volumen $V_2 = \frac{1}{2}(q^4 + q^3 - q^2 + q)$ und decken nur rund die **Hälfte** von $H(q+2, q)$ ab. Anders als ein erweiterter $1$-perfekter Code ($d = 4$) ist $C$ daher *nicht* komplett regulär — man braucht stattdessen *lokale* Eigenfunktionen (über gewichtete Teilpartitionen) oder $4$-Punkt-Koeffizienten.
* **Erster Test:** Versucht, die Nichtexistenz von $(7, 5^3, 5)_5$, $(9, 7^5, 5)_7$ und $(11, 9^7, 5)_9$ als *reinen* Ganzzahligkeits- oder Eigenfunktionen-Widerspruch zu reproduzieren, ohne eine einzige MOLS-Liste anzufassen.

### 4. Polynommethode & „Gauge-invariante“ kommutative Algebra über $\mathbb{F}_p$

Der lineare Beweis in Charakteristik $2$ (`PALOMAR-2026-10-15-000014`) nutzt kommutative Algebra — konkret die Dimension eines Quotientenideals (*colon ideal*). Überraschenderweise behält auch ein völlig *nichtlinearer* Code eine harte algebraische Signatur.

* **Die Brücke:** Identifiziere $\Sigma$ in jeder Spalte beliebig mit $\mathbb{F}_p$. Der eindeutige reduzierte Indikator $1_C(x) = \sum_\alpha c_\alpha x^\alpha \in \mathbb{F}_p[x_1,\dots,x_n]/(x_i^p - x_i)$ erfüllt $1_C^2 = 1_C$, und die OA-Eigenschaft zwingt **fast alle obersten Koeffizienten auf null**: Für jedes $\alpha$ mit höchstens $t$ Einträgen $< p - 1$ gilt $c_\alpha = (-1)^{n-t}$, falls exakt $t$ Einträge $0$ und die übrigen $n - t$ Einträge $p - 1$ sind, und **sonst $c_\alpha = 0$**. Ein linearer Code hat zusätzlich Gesamtgrad $(n - t)(p - 1)$ (sozusagen ein minimaler Reed–Muller-Typ).
* **Der neue Hebel:** Das Verschwindungsideal $I(C)$ liefert einen artinschen Quotienten der Dimension $p^t$, dessen Hilbert-Funktion, **Macaulay-Wachstum** und **Alon–Füredi-/Nullstellensatz-Schranken** keinerlei Linearität voraussetzen. Selbst wenn man die „Eichung“ (Symbolwahl in $S_p^n$) optimiert — etwa indem man zuerst eine Schicht normiert —, erzwingt das Verschwinden der hohen Monome zusammen mit $1_C^2 = 1_C$ ein starres Gleichungssystem für den **minimalen Reed–Muller-Grad** $\min_{g \in S_p^n} \deg_{\mathbb{F}_p}(1_{g(C)})$.
* **Ehrlicher Haken:** Eine beliebige Symbolpermutation in $S_p$ bläht ein lineares Polynom sofort auf Grad $p - 2$ auf. Rohe Grad-Schranken sind also nicht eichinvariant; man muss entweder über die Eichung optimieren oder eine gezielte Normalform (wie Astra 343) vorschalten.


* **Erster Test:** Berechnet den minimalen $\mathbb{F}_p$-Grad und die Hilbert-Funktion für bekannte lineare vs. nichtlineare MDS-Codes (etwa $(6, 5^2, 5)_5$ und kleine nichtlineare Codes bei $q = 4, 7$) und prüft, ob sich Bushs $t = 3$-Schranke kurz über $I(C)$ beweisen lässt.

### 5. Universelle Algebra ($t$-äre Quasigruppen) & Topologie von Deformationen (Bitrades)

Ein einzelnes $k$-Netz ist ein statisches Bild; ein MDS-Code der Stärke $t \ge 3$ ist eine **$1$-Parameter-Familie** von $k$-Netzen, die streng ineinander einrasten müssen.

* **Die Brücke:** Ein $(q+2, q^t, q+3-t)_q$-Code ist ein System aus $q + 2 - t$ paarweise orthogonalen **$t$-ären Quasigruppen** (im Sinne von Belousov, Hosszú–Gluskin und Potapov–Krotov). In jedem Dreierschnitt (Länge $k + 1$) bilden die $q$ Schichten $N_0, \dots, N_{q-1}$ genau $q$ disjunkte $k$-Netze der Ordnung $q$, sodass **zwei Wörter aus verschiedenen Schichten stets in höchstens zwei Koordinaten übereinstimmen** (unabhängig von $t$ und $q$!). Der Übergang von $N_a$ zu $N_{a'}$ ist eine globale, verzahnungsfreie Deformation; lokale Abweichungen von der Gruppenstruktur sind die **Reidemeister-Obstruktionen** (Holonomie/Krümmung) und **Latin Bitrades** (die sich als orientierte Triangulierungen auf Flächen einbetten lassen).
* **Der neue Hebel:** Aus Sicht der **höherdimensionalen Quasigruppen** (Reduzierbarkeit, Korrelationsimmunität) und der **nicht-abelschen Čech-Kohomologie** darf sich die lokale Krümmung (Nicht-Desarguesheit / Interkalate) nicht beliebig von Schicht zu Schicht ändern, wenn $q$ Schichten gleichzeitig maximal-2-Übereinstimmung einhalten müssen.
* **Ehrlicher Haken:** Lokales Switching entlang kleiner Bitrades ist genau der Mechanismus, mit dem nicht-desarguessche Netze und nicht-gruppenaffine Codes *gebaut* werden. Der Beweis muss zeigen, dass ein solcher Switch nicht simultan in $q$ paarweise verträglichen Schichten bei Länge $q + 2$ überlebt.
* **Erster Test:** Zählt auf den $69$ nicht einbettbaren $4$-MOLS($9$) und den $27$ einbettbaren die Dichte der Reidemeister-Verletzungen und prüft, ob sich die nicht einbettbaren Netze genau in denjenigen Fasern verfangen, die die F8-Bedingung aus der letzten Gegenlese brechen.



---

## 4. Drei verführerische Sackgassen (Analogie-Inflation vermeiden)

Genauso wichtig wie neue Ideen ist es, drei populäre „ferne“ Gebiete sofort auszusortieren, die auf den ersten Blick nach einem Treffer klingen, aber nachweislich strukturell blind für die MDS-Vermutung sind:

* **Nicht-Shannon-Entropie-Ungleichungen (Zhang–Yeung, Ingleton, Copy Lemma):** Zwar definiert $X$ gleichverteilt auf $C$ das uniforme Matroid $U_{t, n}$ — alle diese Ungleichungen sind aber *skaleninvariant* in $\log q$. Da $U_{t, n}$ über hinreichend großen Körpern $\mathbb{F}_Q$ linear darstellbar ist, erfüllt es **jede** Shannon- und lineare Rangungleichung für beliebig großes $n$.
* **Reine Quanten-MDS- / AME-Schranken (Rains-Shadow):** Ein $\mathrm{OA}(q^t; t, n, q)$ liefert zwar $t$-uniforme Quantenzustände, aber rein quantenmechanische Schranken sind strikt *schwächer* als klassische — sichtbar daran, dass der Quantenzustand $\mathrm{AME}(4, 6)$ existiert, obwohl es kein $2$-MOLS($6$) gibt. Ohne die klassische *Minimal-Support*-Bedingung bringen sie keinen schärferen Schnitt als Bush.
* **Standard-Spektralexpansion / HDX (und Delsarte-LP / $3$-Punkt-SDP):** Ein MDS-Code ist bis zum Grad $t$ bereits maximal pseudozufällig; alle $2$-Punkt-Delsarte-Grenzen bleiben bei $n \le q + t - 1$ stehen, und selbst die $3$-Punkt-/SDP-Relaxationen (Terwilliger-Algebra) ließen bei $q = 9$ noch numerische Schein-Lösungen zu. *(Erst $4$-Punkt-SDPs / Lasserre-Stufe $4$ auf $S_q \wr S_n$-Invarianten sehen die eigentliche Nicht-Desarguesheit — sind aber als generische Rechnung für $q = 11$ enorm teuer.)*



---

Für euer konkretes Setup — kein HPC-Cluster, dafür blitzschnelles Testen kleiner Hypothesen an eurem $q = 9$-Katalog und $p = 11$ mit späterer Lean-4-Absicherung — stechen **zwei** Fäden klar hervor: die **feldfreie Tangenten-Geometrie bei $t = 4$** (weil $\delta = 1$ sofort eine kanonische Struktur ohne Desargues schenkt und im Erfolgsfall alle $t \ge 4$ mitzieht) sowie die **Eigenfunktionen-/Bitrade-Linie bei $d = 5$** (als direkter Nachfolger von Bespalov). Reizt dich als erster enger, falsifizierbarer Pilot eher der **$t = 4$-Angriff** (duale Ovale und $T_{ij}$-Verklebung bei $p = 11$) oder der **$d = 5$-Angriff** (Spektrum/Eigenfunktionen an $(7, 5^3, 5)_5$ und $(11, 9^7, 5)_9$)?