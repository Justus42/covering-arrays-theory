# R3-TQ-SATZ-T-KONSTANTE (J1) — Satz T, K4a und die additive L4-Schranke

**Arbeitsstand: Beweis zur unabhängigen Gegenlese, ein Durchgang, keine Repo-Statusänderung.**

**Ergebnis (Beweis):** Die Kopplung gelingt exakt, auch für jede Zerlegung der Nichtsingleton-Flächen. Man erhält sogar eine gegenüber Satz T verschärfte gemeinsame Ungleichung (J3). Aber die Kombination der aggregierten Konten K4a, L4 und Satz T (einschließlich aller Zerlegungen und J3) erzwingt keinen asymptotischen Leitkoeffizienten größer als 3. Ein ganzzahliges additives S₂-Konto erfüllt alle diese Ungleichungen mit $d\le3q^{q-2}$ für hinreichend großes $q$ und $d/q^{q-2}\to3$. Dazu wird die Vereinigung der Gitter als abstraktes Inzidenzkonto realisiert, nicht als geometrische Punktmenge. **Kein M3+- oder M3P-Gegenkonto und kein Gegenbeispiel zur bereits bekannten B3-Verstärkung.**

## 0. Lesebasis

**Status: Beweisgrundlage (dokumentierter Abruf).** Repo `Justus42/covering-arrays-theory`, `main`, fixierter Commit [`97e1266c026b56c856fe70963bebb60831ca0418`](https://github.com/Justus42/covering-arrays-theory/commit/97e1266c026b56c856fe70963bebb60831ca0418).

| Datei unter `docs/fernziel/` | Verwendung | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_SATZ_T_KONSTANTE.md` | vollständig, zuerst | `df74ec0b670af0aa09ae47a63426edc15d5483b6` |
| `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md` | §2, L0/L1, Satz T, K1–K3 | nicht protokolliert |
| `R3_TQ_M3P_GEGENKONTO_FABLE_ABNAHME_CLAUDE.md` | Urteil, Abnahme von Satz T | nicht protokolliert |
| `R3_TQ_GERADEN_CHATGPT.md` | K4a, Kontennotation | `13517a923b85afb05a26c74ee48cb5025c67a643` |
| `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` | A1–A6, L1–L10, S₂ | `88f3c8c79edde7dd226136671d78d8014a1ccce3` |
| `R3_TQ_STABILITAET_CHATGPT.md` | B3, insbesondere G5 und C1/C2 | `dc5475c924f7a7c6b2f97a76d8f14ace6f802744` |

Alle Abrufe am genannten Commit; keine weitere Lesedatei, keine Literaturrecherche, keine Repo-Änderung. Die Prüfdaten unten wurden eigenständig erzeugt. Die Dateifassung von B3 ist maßgebend: $10^{-7}$ ist in G5 die schlechte **Überschussquote** $\kappa$, nicht der Gewinn der CAN-Konstante. C2 ergibt ausdrücklich $3+10^{-18}$ für $q\ge10^{63}$. Die Angabe „3 + 10⁻⁷“ in der Auftragsleseliste ist deshalb nicht als bewiesener Leitkoeffizient übernommen. Der vorhandene B3-Beweis wird hier nicht neu abgenommen.

## 1. Teilfrage 1 — exakte Kopplung

### J1. Notation und Gitterkonto

**Status: Beweis.** Setze $n=q+2$, $B=q^q$, $J=\binom n2$, $C\subseteq[q]^n$ eine echte lochfreie Punktmenge, $N=|C|=B+d$. (Für ein minimales Array kann man doppelte Zeilen entfernen.) Zur Unterscheidung von Fables Menge $A$ der voll angeschlossenen Punkte heißt die wirkliche Punktmenge hier $C$. Es gilt $C\subseteq A$, Gleichheit wird für echte Arrays nicht vorausgesetzt.

Für die 2-Fläche $F$ seien $m_F=|C\cap F|\ge1$, $a_F,b_F$ die Projektionsgrößen, $x_F=a_Fb_F-m_F$ und $z_F=q(m_F-1)-x_F$. Schreibe $\mathcal N=\{F:m_F>1\}$. Singleton-Flächen tragen weder $x_F$ noch $z_F$ bei. Das Gitter $G_F$ enthält die $m_F$ wirklichen Punkte und genau $x_F$ weitere Punkte. Je Orientierung gilt $\sum_F(m_F-1)=d$.

Für eine Teilfamilie $\mathcal D\subseteq\mathcal N$ setze

$$ X_d=\sum_{F\in\mathcal D}x_F,\quad M_d=\sum_{F\in\mathcal D}m_F,\quad E_d=\sum_{F\in\mathcal D}(m_F-1),\quad Z_d=\sum_{F\in\mathcal D}z_F. $$

Der Index $d$ an diesen Größen steht für die gewählte Teilfamilie, nicht für den Überschuss. Entsprechend Index $l$ für $\mathcal L=\mathcal N\setminus\mathcal D$. Schreibe $U=\bigcup_{F\in\mathcal D}G_F$. Es folgen exakt

$$ X_d=qE_d-Z_d,\qquad \sum_{F\in\mathcal D} a_Fb_F=X_d+M_d.\tag{J1a}$$

Global $X=\sum_F x_F$, $Z=\sum_Fz_F$, somit $X+Z=qJd$. Jede konkrete 2-Fläche liegt in genau $q$ konkreten 3-Schnitten (eine zusätzliche freie Achse aus den $q$ übrigen; deren fester Wert ist bereits vorgegeben). Daher

$$ X_d=\frac1q\sum_S\sum_{F\subset S,\ F\in\mathcal D}x_F,\quad X=\frac1q\sum_S X_S,\quad Z=\frac1q\sum_S Z_S.\tag{J1b}$$

Insbesondere

$$\boxed{\sum_{F\in\mathcal N}a_Fb_F=X+M_{\mathcal N}=qJd-Z+M_{\mathcal N},\quad Jd\le M_{\mathcal N}\le2Jd.}\tag{J1c}$$

Die letzte Abschätzung folgt aus $m_F-1\le m_F\le2(m_F-1)$ für $F\in\mathcal N$. Sie ist kein asymptotischer Fehler im exakten Konto, sondern der Unterschied zwischen Gittergröße und Zahl äußerer Kreuzungen.

### J2. Satz T in K4a-Notation

**Status: Beweis.** K4a und $X+Z=qJd$ ergeben

$$ X-G=(q-1)B+H_0+qP_1-(q+1)d.\tag{K}$$

Fables Satz T wird mittels J1 exakt zu

$$ (q-1)B\le(q+1)|U|+X-X_d+M_l.\tag{T'}$$

Einsetzen von K zeigt die äquivalente gemeinsame Ungleichung

$$\boxed{X_d-(q+1)|U|\le H_0+G+qP_1+M_l-(q+1)d.}\tag{J2}$$

Für $\mathcal D=\varnothing$ ist Satz T bereits aus K4a und J1c ableitbar: $Jd\ge(q+1)d$ für $q\ge1$, und $H_0,G,P_1\ge0$. Gerade der unzerlegte Satz T ist somit keine unabhängige Zusatzschranke zum exakten Konto. Der interessante Term für andere Zerlegungen ist ausschließlich die mögliche Konzentration von $X_d$ auf kleinem $U$.

### J3. Stärkere Kopplung für echte Arrays

**Status: Beweis.** Für einen Außenpunkt $p\notin C$ sei $D(p)$ die Zahl seiner belegten Richtungen (Fables $t(p)$). Eine Richtung ist belegt, wenn die zugehörige ganze Gerade durch $p$ einen Punkt von $C$ enthält. Dann

$$X=\sum_{p\notin C}\binom{D(p)}2,\qquad G=\sum_{p\notin C,\ D(p)\ge1}\binom{D(p)-1}2,$$

wobei Binomialkoeffizienten mit zu kleinem nichtnegativem Oberindex null sind. Somit $X-G=\sum_{p\notin C}(D(p)-1)_+$. Die erste Identität folgt auch direkt aus J1: Jedes Paar belegter Richtungen liefert genau eine Gitterinzidenz in der durch $p$ bestimmten Fläche. Diese ist bei einem Außenpunkt nie ein Singleton.

Für $p\notin C\cup U$ liegen sämtliche dieser Paarinzidenzen in $\mathcal L$. Der Beitrag $(D(p)-1)_+$ ist höchstens ihre Anzahl. Für $p\in U\setminus C$ ist der Beitrag höchstens $n-1=q+1$. Also

$$ X-G\le\min\{X,\ (q+1)|U\setminus C|+X_l\}. $$

Zusammen mit K folgt die verschärfte gemeinsame Ungleichung

$$\boxed{(q-1)B+H_0+qP_1-(q+1)d\le\min\{qJd-Z,\ (q+1)|U\setminus C|+qE_l-Z_l\}.}\tag{J3}$$

Äquivalent unter K ist

$$\boxed{G\ge \max(0,X_d-(q+1)|U\setminus C|).}\tag{J3a}$$

Anders als J2 zählt J3 die wirklichen Punkte von $U$ nicht im Trägerbudget für die Kreuzungen mit. Sie braucht keine Behauptung über die Gleichheit $A=C$. Sie ist auch dann korrekt, wenn Außenpunkte alle $n$ Richtungen besitzen. Zur Kontrolle, dass J3 Satz T tatsächlich impliziert: Die Inzidenzen wirklicher Punkte in $\mathcal D$ erfüllen $M_d\le J|U\cap C|$. Daher

$$ (q+1)|U\cap C|+M_l\ge (2/n)(M_d+M_l)\ge (2/n)Jd=(q+1)d.$$

Addiert man dies zu J3, so folgt T' mit dem zusätzlichen nichtnegativen Term $H_0+qP_1$ auf der linken Seite. Somit ist J3 im echten Fall mindestens so stark wie jede Zerlegung von Satz T.

### J4. Verhältnis zur L4-Schwelle

**Status: Beweis.** L4 aus A2 beschränkt $X_S$ durch lokale Knotengrade im Projektionsgraphen. Ihre L6-Folge liefert mit $e_q=(33/2)q^{-1/3}+8/q$ für $q\ge6$ und $k(S)>0$ die Schranke $\rho(S)\ge1-e_q$, mit $\rho(S)=[Z_S+(3q/n)T_S]/(qk(S))$. Durch Summation wie in A2 §1.4 gilt $Z+G\ge (1-e_q)qJd/3$. J3a gibt eine zweite, andersartige untere Schranke an $G$. Insbesondere für jede Teilfamilie

$$ Z+G\ge \max\left\{\frac{1-e_q}{3}qJd,\ Z+\bigl(X_d-(q+1)|U\setminus C|\bigr)_+\right\}.\tag{J4}$$

Dies ist eine gemeinsame Ungleichung im Sinne von Teilfrage 1; zusammen mit K4a kann sie direkt in eine untere Schranke an $d$ eingesetzt werden. Ein Zusatzgewinn wird nur dann durch die zweite Seite erzeugt, wenn die gewählten Gitter im Vergleich zu ihrer Kreuzungszahl ausreichend stark überlappen. Große einzelne Gitter sind kein solches Überlappungsargument.

## 2. Teilfrage 2 — Grenze dieser Kombination

### J5. Lokale Daten

**Status: Beweis (additive Relaxation).** Für $q\ge4$ benutze das bekannte Muster S₂ aus A2/B3, mit Werten modulo $q$:

$$ S_2=\{(0,b,b):b\ne0\}\cup\{(a,0,a+1):a\ne0\}. $$

Es ist lochfrei, $|S_2|=2q-2$, $k=q-2$. In der $x$- und $y$-Klasse liegen je eine partielle Permutation mit $m=a=b=q-1$ und $q-1$ Singletons. In der $z$-Klasse liegen $q-2$ Zweierflächen mit $m=a=b=2$ und zwei Singletons. Es gibt keine mehrfach belegten Geraden. Es gibt keine zusätzlichen Dreiecke: Ein $xy$-Paar besitzt entweder $x=0,y\ne0$ oder $y=0,x\ne0$, und in beiden Fällen erzwingt das dritte Koordinatenpaar den Zeilenpunkt. Also

$$ X_S=2(q-1)(q-2)+2(q-2)=2qk,\qquad Z_S=qk,\quad T_S=0,\quad \rho(S_2)=1. $$

Alle L4-Schranken gelten, da S₂ ein echter lokaler Schnitt ist. Der neutrale Schnitt $S_0=\{(a,a,a):a\in[q]\}$ hat $k=X_S=Z_S=T_S=0$.

Je Dreierorientierung verwende $d/k$ aktive Schnitte mit gleichen Häufigkeiten aller sechs Achsenpermutationen, übrige $B/q-d/k$ neutral. Dazu wird $d$ als Vielfaches von $6k$ gewählt. Die additive Symmetrisierung und Verteilungsmarginalen sind genau die in A2 §1.1–1.3. Insbesondere je 2-Flächenorientierung:

| Typ | Anzahl | $m$ | $ab$ | $ab-m$ |
|---|---:|---:|---:|---:|
| schwer | $2d/(3k)$ | $q-1$ | $(q-1)^2$ | $(q-1)(q-2)$ |
| leicht | $d/3$ | $2$ | $4$ | $2$ |
| Singleton | $B-2d/(3k)-d/3$ | $1$ | $1$ | $0$ |

Die Summe der Überschüsse je Orientierung ist $d$. Der schwere Anteil an $X$ ist $(q-1)/q$, also gerade nahezu maximal. Dennoch ist das Konto für L4 billig: $\bar\rho=1$. Alle globalen Konten lauten

$$ X=\tfrac23 qJd,\quad Z=\tfrac13 qJd,\quad G=0,\quad P_1=nd,\quad R=0,\quad \sum_S T_S=0.\tag{J5}$$

### J6. Wahl von d und globale Momente

**Status: Beweis (additive Relaxation).** Setze

$$ f_q=\tfrac23 qJ+q+1-qn=\frac{q^3-q+3}{3},\qquad d=6k\left\lceil\frac{(q-1)B}{6k f_q}\right\rceil,\qquad H_0=f_qd-(q-1)B.\tag{J6}$$

Dann $0\le H_0<6kf_q=O(q^4)$, und K4a gilt exakt nach Einsetzen von J5. Es gilt $d=(3+o(1))B/q^2$ und sogar $d\le3B/q^2$ für hinreichend großes $q$. Denn die ungerundete Zahl ist $3(q-1)B/(q^3-q+3)$; der Abstand zu $3B/q^2$ ist

$$ \frac{3B(q^2-q+3)}{q^2(q^3-q+3)}\sim3B/q^3, $$

und damit größer als die Rundung $6k$ für große $q$. Die Anzahl aktiver Schnitte ist $d/k=o(B/q)$.

Setze $V=(q^2-1)B-d$ (Außenpunkte) und

$$ V_2=X,\qquad V_1=V-X-H_0,\qquad V_0=H_0,\qquad V_j=0\quad(j\ge3).\tag{J7}$$

Alle Anzahlen sind ganzzahlig und nichtnegativ für große $q$: $X=O(qB)$, $V\sim q^2 B$, $H_0=O(q^4)$. Das erste Moment ist wegen K4a $V_1+2V_2=n(q-1)N$, das zweite $X$, das dritte null. Verteile $V_2$ gleichmäßig auf die $J$ Richtungspaare und $V_1$ gleichmäßig auf die $n$ Einzelrichtungen. Beides ist ganzzahlig: $X/J=2qd/3$ und $2X/n=2q(q+1)d/3$. Die acht gerichteten Marginalen je Dreierorientierung stimmen nach A2 §1.2 mit den lokalen Profilen überein (Gesamtzahl, je Einzelrichtung $(q-1)N$, je Paar $X/J$, Tripel null; Inklusion-Exklusion). Damit liegt ein additives M3-Konto vor. Keine globale Flächentreue wird unterstellt.

### J7. Gittervereinigungen: dasselbe Konto erfüllt sämtliche Zerlegungen

**Status: Beweis (abstraktes Inzidenzkonto; nicht M3P).** Die reine Angabe von $\sum ab$ reicht hierfür nicht, denn Satz T kann beliebige Familien auswählen. Wir geben deshalb die Vereinigungen selbst in einem abstrakten Universum der Größe $q^n$ an.

1. Wähle eine Menge $C^*$ aus $N$ abstrakten inneren Punkten, alle mit Typ $n$. Die übrigen Punkte werden nach J7 mit den Typen 0, 1, 2 versehen. Insbesondere gibt es je Orientierung $ij$ genau $X/J$ äußere Punkte mit Richtungsmenge $\{i,j\}$.
2. Für jede Orientierung partitioniere $C^*$ in $B$ Teile mit den Größen der Tabelle J5. Diese Partitionen sind zwischen Orientierungen frei; sie sind nicht als koordinatenfeste Flächen behauptet. Für jede Nichtsingleton-Fläche $F$ in der Tabelle füge ihrem Teil genau $x_F=ab-m$ der äußeren Punkte mit diesem Richtungspaar hinzu. Verteile diese ohne Wiederholung. Dies ist möglich, weil die Summe der $x_F$ pro Orientierung $X/J$ ist. Singletons erhalten keine Außenpunkte. Das so gebildete Gitter $G_F^*$ hat genau $ab$ Punkte.
3. Ein Außenpunkt liegt somit in genau einem Nichtsingleton-Gitter, falls er Typ 2 hat, sonst in keinem. Ein innerer Punkt liegt in genau einem Gitter jeder Orientierung (einschließlich Singleton-Gitter). Die punktweisen Paarinzidenzen stimmen mit den Typen überein. Fables Menge $A$ entspricht hier $C^*$, da keine weiteren Punkte Typ $n$ haben. Auch die innere Gitterinzidenzsumme pro Orientierung ist korrekt.

Für **jede** Teilfamilie $\mathcal D$ der Nichtsingleton-Gitter gilt deshalb gleichzeitig

$$ \left|\bigcup_{F\in\mathcal D}G_F^*\setminus C^*\right|=X_d.\tag{J8}$$

Damit ist $X_d-(q+1)|U\setminus C^*|=-qX_d\le0$. J3a gilt mit $G=0$ für alle Zerlegungen. J3 und J4 gelten ebenso; in J3 ist das Minimum gleich $X$, und K ist exakt. Für den ursprünglichen Satz T kann man zusätzlich unmittelbar rechnen:

$$ (q+1)|U|+\sum_{F\in\mathcal L}ab\ge(q+1)X_d+X_l\ge X\ge(q-1)B.$$

Die letzte Ungleichung folgt aus $f_qd\ge(q-1)B$ und $f_q\le2qJ/3$. Es wird also nicht bloß die Wahl „alle Gitter“ oder „kein Gitter“ überprüft.

**Reichweite (Beweis):** Dieses eine Konto zeigt, dass K4a, L4 samt ihren additiven lokalen Folgerungen, Satz T für alle Zerlegungen sowie die verschärfte Kopplung J3/J4 als numerische/Inzidenzbedingungen gemeinsam keinen asymptotischen Leitkoeffizienten $>3$ liefern. Die über Kreuzungen teuren großen Gitter dürfen im Konto außen disjunkt sein; Satz T bestraft diese Situation nicht. Der Leitkoeffizient 3 ist für die additive Kombination asymptotisch scharf, da die L6/L9-Untergrenze gegen 3 geht.

**Abgrenzung (Beweis):** Die Partitionen in J7 sind nicht als Koordinatenfasern realisiert. Insbesondere fehlen konkrete 4-Schnitt-Überschneidungen und die tatsächliche Identität der Geraden und Projektionen in allen 3-Schnitten. Die bloßen Kardinalitäten $a,b$ und die als Mengen realisierten $G_F^*$ garantieren nicht, dass die Gitter kartesische Produkte wirklicher Projektionen in $[q]^n$ sind. Dies ist die entscheidende zusätzliche Restriktion eines M3P-Kontos. J7 widerlegt weder M3+ noch M3P noch Satz T. Es beweist auch nicht, dass sich unter Ausnutzung der **zusätzlichen geometrischen Struktur** von $U$ keine neue Schranke finden lässt. B3 ist gerade ein Beispiel einer über die additive Kombination hinausgehenden Kopplung und bleibt unverändert. Aus der skalaren B3-Folge darf natürlich bereits $c>3$ gefolgert werden; J7 beansprucht keinen Ausschluss eines solchen Schlusses und keine Optimierung von B3.

**Hindernis in einem Satz (Beweis innerhalb der Relaxation):** L4 erzwingt keine Überlappung der äußeren Kreuzungen verschiedener schwerer Gitter, und bei paarweise disjunkten äußeren Kreuzungen ist jede Zerlegung von Satz T bzw. J3a bereits bezahlt.

## 3. Prüfpflicht und endliche Werte

**Status: Beweis (exakte endliche Nachzählung).** Eigener Code in §4 und vollständige Rohausgabe in §5. Es wurden K2 bei $q=3,4,5$, jeweils zwei zufällige Obermengen von K2, eine zufällig ausgedünnte Menge bei $q=4$ und ein eigener 391-Zeilen-Zeuge in $[4]^6$ geprüft. Die zufälligen K2-Obermengen haben als Sonderfall alle Geraden belegt; die beiden ausgedünnten Mengen ergänzen diesen Test mit unbelegten Geraden und Außenpunkten vom Typ 0. In jedem Test wird zuerst die Lochfreiheit jeder 2-Flächenorientierung direkt geprüft. Gitter werden aus den tatsächlichen belegten Geraden, nicht aus angenäherten Projektionsgrößen, gezählt. Für $q\le4$ werden zusätzlich alle 3-Schnitte separat gezählt, inklusive $X_S,Z_S,T_S$. Die globalen Momente, J1c, K4a sowie J3 und T' wurden exakt nachgerechnet. Für T' und J3 sind dies fünf konkrete Familien pro Menge: leer, alle, schwer ($m\ge q$), zwei Zufallsfamilien. Das ist keine Enumeration aller Teilfamilien; die universelle Aussage folgt aus dem Handbeweis. Die abstrakte Konstruktion J8 ist dagegen für alle Teilfamilien bewiesen.

| $q$ | geprüfte Menge | $N$ | $d$ | $X$ | $Z$ | $G$ | $P_1$ | $H_0$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 3 | K2 | 81 | 54 | 1620 | 0 | 972 | 270 | 0 |
| 4 | K2 | 1024 | 768 | 46080 | 0 | 30720 | 4608 | 0 |
| 5 | K2 | 15625 | 12500 | 1312500 | 0 | 937500 | 87500 | 0 |
| 4 | zufällig ausgedünnt | 519 | 263 | 11068 | 4712 | 4790 | 1578 | 513 |
| 4 | Greedy-Reparatur | 391 | 135 | 4098 | 4002 | 890 | 760 | 75 |

Keine Verletzung. Bei K2 und allen K2-Obermengen erreicht J3a für die Familie aller Nichtsingleton-Gitter Gleichheit: alle äußeren Punkte haben Typ $n$, $X_d-(q+1)|U\setminus C|=G$. Beim 391-Zeilen-Zeugen ist $\max(X_d-(q+1)|U\setminus C|)$ über die fünf geprüften Familien gerade 0, sodass J3a dort keine positive Zusatzschranke an $G$ erzeugt. Das beweist keine Optimalität der Wahl von $\mathcal D$ für diesen Zeugen.

**Einschränkung der fast-optimalen Prüfung (Beweis der Zeugenexistenz, keine Optimalitätsbehauptung):** Der eigene heuristische Zeuge mit $N=391$ ist kleiner als die übrigen eigenen Zufallsmengen, aber noch 51 Zeilen größer als der in B3 §4 erwähnte Messwert $N=340$ ($d=84$). Er wird nicht als fast optimal im strengen Sinn bezeichnet; der ursprüngliche 340-Zeilen-Zeuge ist nicht Bestandteil der erlaubten Lesebasis. Ein näher am bekannten Wert liegender Zeuge wurde in diesem Durchgang nicht gewonnen. Die Zeilenliste (Basis-4-Indizes) ist in der Rohausgabe enthalten und durch die Prüfsoftware unabhängig von der Heuristik kontrollierbar.

**Status: Beweis (arithmetische Kontrolle).** Die ganzzahligen S₂-Konten wurden für $q=5,6,7,10,20,50,100$ kontrolliert, einschließlich K4a, Rundung und Nichtnegativität. Sie haben $d/q^{q-2}<3$ in sämtlichen geprüften Fällen. Das sind keine echten Arrays. Für $q=5,6,7$ ergibt sich keine neue endliche CAN-Schranke in diesem Durchgang; zur Vergleichbarkeit die unveränderten, in A2 L9/M6 angegebenen Werte (exakt nachgerechnet):

| q | bisheriges L9: $\Delta\ge$ | bisheriges L9: CAN $\ge$ | $d/q^{q-2}$ des abstrakten S₂-Kontos (gerundet) |
|---:|---:|---:|---:|
| 5 | 196 | 3321 | 2.448000 |
| 6 | 2192 | 48848 | 2.537037 |
| 7 | 29973 | 853516 | 2.602487 |

Die neue Kopplung J3 ist endlich gültig, liefert aber ohne zusätzliche Trägerabschätzung keinen hier nachgewiesenen neuen endlichen universellen Wert. B3s große Schwelle wird nicht numerisch getestet.

## 4. Eigener Prüfcode

**Status: Beweis (ausgeführte exakte Kontrollen).** Reproduktion: C++-Block als `near.cpp` speichern, `g++ -O3 -std=c++17 near.cpp -o near && ./near > near.out` ausführen; Python-Block als `j1.py` speichern und `python j1.py` ausführen (NumPy erforderlich). Der C++-Code ist eine beschränkte Heuristik, kein Optimalitätsalgorithmus. Die Verifikation der resultierenden Menge erfolgt unabhängig in Python. Keine Repo-Datei wurde geschrieben oder ausgeführt.

### 4.1 Greedy-Reparatur (C++17)

```cpp
#include <array>
#include <vector>
#include <random>
#include <algorithm>
#include <iostream>
using namespace std;
int main(){const int M=4096,J=15,B=256,K=3840;mt19937 rng(20261208);array<array<int,J>,M> fs;array<vector<int>,K> inv; for(int w=0;w<M;w++){int a[6],v=w;for(int i=5;i>=0;i--){a[i]=v%4;v/=4;}int h=0;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){int key=0;for(int k=0;k<6;k++)if(k!=i&&k!=j)key=key*4+a[k];int c=h*B+key;fs[w][h++]=c;inv[c].push_back(w);}}
 vector<int> selected,holes;array<int,M> pos;pos.fill(-1);array<int,K> count{}, hp;hp.fill(-1);for(int c=0;c<K;c++){hp[c]=holes.size();holes.push_back(c);}auto inc=[&](int c){if(count[c]++==0){int i=hp[c];holes[i]=holes.back();hp[holes[i]]=i;holes.pop_back();hp[c]=-1;}};auto dec=[&](int c){if(--count[c]==0){hp[c]=holes.size();holes.push_back(c);}};auto add=[&](int w){pos[w]=selected.size();selected.push_back(w);for(int c:fs[w])inc(c);};auto del=[&](int w){int i=pos[w];selected[i]=selected.back();pos[selected[i]]=i;selected.pop_back();pos[w]=-1;for(int c:fs[w])dec(c);};
 auto gain=[&](int w){int r=0;for(int c:fs[w])r+=count[c]==0;return r;};auto loss=[&](int w){int r=0;for(int c:fs[w])r+=count[c]==1;return r;};
 while(!holes.empty()){int c=holes[rng()%holes.size()],best=-1,bg=-1;for(int w:inv[c])if(pos[w]<0){int g=gain(w);if(g>bg){bg=g;best=w;}}add(best);}
 vector<int> best=selected;cout<<"initial "<<best.size()<<endl;
 for(int level=0;level<100;level++){int rem=selected[rng()%selected.size()];for(int h=0;h<50;h++){int w=selected[rng()%selected.size()];if(loss(w)<loss(rem))rem=w;}del(rem); bool solved=false;
 for(int it=0;it<250000;it++){if(holes.empty()){solved=true;break;}int c=holes[rng()%holes.size()];int w=inv[c][rng()%16];if(rng()%5){for(int v:inv[c])if(gain(v)>gain(w))w=v;}add(w);int r=selected[rng()%selected.size()];if(rng()%100<90){for(int j=0;j<20;j++){int v=selected[rng()%selected.size()];if(v!=w&&(r==w||loss(v)<loss(r)))r=v;}}if(r==w){do{r=selected[rng()%selected.size()];}while(r==w);}del(r);}
 if(!solved&&!holes.empty())break;best=selected;cout<<"cover "<<best.size()<<endl;}
 sort(best.begin(),best.end());cout<<"indices";for(int w:best)cout<<" "<<w;cout<<endl;}

```

### 4.2 Exakte Prüfung (Python)

```python
import numpy as np
from itertools import combinations
from math import comb, ceil
from fractions import Fraction as F
rng=np.random.default_rng(20261208)

def geometry(q):
    n=q+2; B=q**q; M=q**n
    pts=np.array(np.unravel_index(np.arange(M),(q,)*n)).T
    pairs=list(combinations(range(n),2))
    def key(skip):
        a=np.zeros(M,dtype=np.int64)
        for h in range(n):
            if h not in skip:a=q*a+pts[:,h]
        return a
    f=np.array([key(ij) for ij in pairs]); l=np.array([key((i,)) for i in range(n)])
    k2=(pts.sum(axis=1)%q==0)
    return n,B,M,pts,pairs,f,l,k2

def measure(q,geom,A,label):
    n,B,M,pts,pairs,f,l,k2=geom; J=len(pairs); N=int(A.sum()); d=N-B
    occ=np.array([np.bincount(l[i,A],minlength=q**(n-1))>0 for i in range(n)])
    flags=np.array([occ[i,l[i]] for i in range(n)])
    D=flags.sum(axis=0); DD=D[~A]; H0=int((DD==0).sum()); P1=int(occ.sum())-n*B
    X=sum(int((DD==j).sum())*comb(j,2) for j in range(2,n+1))
    G=sum(int((DD==j).sum())*comb(j-1,2) for j in range(3,n+1))
    Z=q*J*d-X; T=sum(int((DD==j).sum())*comb(j,3) for j in range(3,n+1))
    assert (q*J+q+1)*d==(q-1)*B+H0+Z+G+q*P1
    grid=[]; mult=[]; x=[]; Fsum=0; Fm=0
    for h,(i,j) in enumerate(pairs):
        m=np.bincount(f[h,A],minlength=B); assert m.min()>=1
        g=flags[i]&flags[j]; ab=np.bincount(f[h,g],minlength=B)
        assert np.all(ab>=m); assert np.all(ab[m==1]==1)
        Fsum+=int(ab[m>1].sum()); Fm+=int(m[m>1].sum())
        grid.append(g&(m[f[h]]>1)); mult.append(m); x.append(ab-m)
    assert Fsum==X+Fm
    assert X==sum(int(v.sum()) for v in x)
    # Independent local slice counting for q<=4: count actual plane grids and local triples.
    if q<=4:
        idx={p:h for h,p in enumerate(pairs)}
        sx=sz=st=sk=0
        for i,j,k in combinations(range(n),3):
            key=np.zeros(M,dtype=np.int64)
            for h in range(n):
                if h not in (i,j,k):key=q*key+pts[:,h]
            c=np.bincount(key[A],minlength=B//q)-q; assert c.min()>=0
            xx=np.zeros(B//q,dtype=np.int64)
            for a,b in [(i,j),(i,k),(j,k)]:
                p=idx[a,b]; ix=np.flatnonzero(flags[a]&flags[b]&~A)
                xx+=np.bincount(key[ix],minlength=B//q)
            tt=np.bincount(key[flags[i]&flags[j]&flags[k]&~A],minlength=B//q)
            zz=3*q*c-xx; assert zz.min()>=0; assert np.all(xx>=3*tt)
            sx+=int(xx.sum()); sz+=int(zz.sum()); st+=int(tt.sum()); sk+=int(c.sum())
        assert (sx,sz,st,sk)==(q*X,q*Z,T,comb(n,3)*d)
    # For arbitrary selected subsets of non-singletons, count the actual union.
    base=X-G; mn=None; mt=None; maxL=None
    for mode in ('empty','all','heavy','random20','random80'):
        U=np.zeros(M,dtype=bool); Xd=0; abs_d=0
        for h,(i,j) in enumerate(pairs):
            m=mult[h]; non=m>1
            if mode=='empty': sel=np.zeros(B,dtype=bool)
            elif mode=='all':sel=non
            elif mode=='heavy':sel=m>=q
            else:sel=non&(rng.random(B)<(0.2 if mode=='random20' else 0.8))
            U|=grid[h]&sel[f[h]]
            Xd+=int(x[h][sel].sum()); abs_d+=int((x[h]+m)[sel].sum())
        L=Xd-(q+1)*int((U&~A).sum()); slack=G-max(0,L)
        slackT=(q+1)*int(U.sum())+Fsum-abs_d-(q-1)*B
        assert slack>=0 and slackT>=0
        assert base<=min(X,(q+1)*int((U&~A).sum())+X-Xd)
        mn=slack if mn is None else min(mn,slack); mt=slackT if mt is None else min(mt,slackT)
        maxL=L if maxL is None else max(maxL,L)
    print(q,label,'N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL=',N,d,X,Z,G,P1,H0,T,Fsum,Fm,mn,mt,maxL,flush=True)

def prune(q,geom,reps=8):
    n,B,M,pts,pairs,f,l,k2=geom; best=None; bestn=M
    for rep in range(reps):
        A=np.ones(M,dtype=bool) if rep%2 else k2.copy()
        counts=np.array([np.bincount(row[A],minlength=B) for row in f])
        js=np.arange(len(pairs));
        for w in rng.permutation(np.flatnonzero(A)):
            ff=f[:,w]
            if np.all(counts[js,ff]>1):counts[js,ff]-=1;A[w]=False
        if int(A.sum())<bestn:best=A;bestn=int(A.sum())
    return best

for q in (3,4,5):
    geom=geometry(q); n,B,M,pts,pairs,f,l,k2=geom
    measure(q,geom,k2,'K2')
    for p in (0.03,0.2):measure(q,geom,k2|(rng.random(M)<p),f'K2+random{p}')
    if q==4:
        A=prune(q,geom,12); measure(q,geom,A,'random-pruned-best-of-12')
        print('q4 witness indices=',','.join(map(str,np.flatnonzero(A))),flush=True)

for q in (5,6,7,10,20,50,100):
    n=q+2; B=q**q; J=comb(n,2); k=q-2; step=6*k; f=F(q**3-q+3,3)
    d=step*ceil(F((q-1)*B,1)/(f*step)); X=F(2*q*J*d,3); Z=F(q*J*d,3); G=0; P1=n*d; H0=f*d-(q-1)*B
    V2=X; V=(q*q-1)*B-d; V1=V-V2-H0
    assert d//k<=B//q and V1>=0 and H0>=0
    assert (q*J+q+1)*d==(q-1)*B+H0+Z+q*P1
    assert X>=(q-1)*B and d<=3*B//q**2
    print('account',q,'d/B*q^2=',float(F(d*q*q,B)),'H0=',H0,'all splits via X')

for q in (5,6,7):
    n=q+2;J=comb(n,2);B=q**q
    b=F(q*q-1,2*q*q); gamma=(1-F(2*q,(q+1)**2))*b/3+F(2,q+1)
    lb=ceil(F((q-1)*B,1)/(q*J*(1-gamma)+q+1))
    print('L9/M6',q,'delta',lb,'CAN',B+lb)
# Read the last line of the included C++ search's stdout.
with open('near.out') as fp:
    ids=list(map(int,fp.readlines()[-1].split()[1:]))
geom=geometry(4); A=np.zeros(4**6,dtype=bool); A[ids]=True
measure(4,geom,A,'greedy-repair-391')

```

## 5. Tatsächliche Rohausgabe

**Status: Beweis (protokollierte Ausführung).**

### 5.1 C++-Suche

```text
initial 430
cover 429
cover 428
cover 427
cover 426
cover 425
cover 424
cover 423
cover 422
cover 421
cover 420
cover 419
cover 418
cover 417
cover 416
cover 415
cover 414
cover 413
cover 412
cover 411
cover 410
cover 409
cover 408
cover 407
cover 406
cover 405
cover 404
cover 403
cover 402
cover 401
cover 400
cover 399
cover 398
cover 397
cover 396
cover 395
cover 394
cover 393
cover 392
cover 391
indices 6 19 32 45 50 56 58 63 67 73 76 94 107 112 119 138 152 157 166 178 187 200 212 213 239 241 254 264 271 274 291 297 310 334 341 347 362 364 369 383 387 401 412 426 436 446 455 461 464 486 507 513 518 532 542 555 556 573 580 591 593 621 626 632 640 663 675 677 684 698 714 730 738 745 759 764 768 793 807 814 821 843 848 865 870 892 898 901 911 918 936 953 961 991 996 1005 1011 1018 1035 1040 1050 1053 1061 1067 1078 1093 1096 1106 1119 1122 1137 1153 1156 1175 1193 1198 1212 1226 1229 1235 1252 1271 1273 1282 1289 1303 1308 1326 1329 1359 1361 1383 1398 1400 1414 1429 1440 1451 1459 1466 1469 1476 1499 1502 1505 1522 1550 1556 1569 1587 1588 1593 1603 1625 1636 1642 1662 1675 1677 1682 1688 1695 1703 1714 1733 1740 1744 1750 1768 1775 1790 1796 1805 1823 1832 1842 1855 1856 1866 1870 1876 1880 1900 1901 1909 1915 1928 1937 1950 1955 1968 1975 1984 1991 2009 2022 2044 2060 2075 2087 2094 2097 2118 2131 2132 2152 2157 2170 2173 2183 2185 2206 2208 2229 2242 2255 2257 2282 2292 2299 2317 2320 2328 2340 2345 2359 2362 2368 2373 2379 2398 2402 2405 2425 2444 2451 2457 2468 2479 2482 2506 2518 2525 2529 2531 2556 2568 2581 2591 2598 2608 2633 2638 2652 2663 2667 2675 2690 2705 2721 2742 2744 2749 2751 2756 2763 2778 2796 2801 2819 2822 2827 2834 2849 2876 2881 2906 2909 2927 2932 2944 2964 2986 2989 2993 3003 3017 3022 3031 3032 3040 3045 3062 3070 3072 3085 3094 3114 3116 3123 3124 3129 3131 3138 3144 3161 3175 3196 3214 3215 3216 3221 3235 3258 3270 3283 3290 3292 3297 3312 3333 3339 3345 3366 3376 3388 3405 3412 3427 3438 3450 3457 3464 3482 3501 3511 3522 3529 3551 3560 3566 3573 3591 3594 3603 3608 3612 3618 3621 3646 3649 3663 3670 3671 3680 3701 3707 3716 3739 3753 3758 3761 3779 3805 3807 3815 3826 3832 3850 3856 3861 3887 3896 3911 3923 3932 3945 3954 3969 3995 3998 4002 4004 4022 4028 4044 4050 4052 4075 4093 4095

```

### 5.2 Python-Prüfung

```text
3 K2 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 81 54 1620 0 972 270 0 1620 2430 810 0 918 972
3 K2+random0.03 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 86 59 1570 200 942 270 0 1570 2430 860 0 918 942
3 K2+random0.2 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 110 83 1330 1160 798 270 0 1330 2430 1100 0 918 798
4 K2 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 1024 768 46080 0 30720 4608 0 61440 61440 15360 0 19712 30720
4 K2+random0.03 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 1103 847 44895 5925 29930 4608 0 59860 61440 16545 0 19712 29930
4 K2+random0.2 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 1653 1397 36645 47175 24430 4608 0 48860 61440 24795 0 19712 24430
4 random-pruned-best-of-12 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 519 263 11068 4712 4790 1578 513 6452 17590 6522 4790 16367 0
q4 witness indices= 10,13,22,37,47,49,52,59,62,67,73,76,85,100,110,122,130,133,136,143,155,158,167,179,182,185,206,208,227,230,233,236,248,262,265,277,280,299,304,314,317,325,328,335,350,359,371,374,385,388,400,407,425,428,434,461,467,470,473,476,482,497,514,520,527,529,532,544,554,557,572,587,590,602,617,626,629,632,647,659,665,674,680,692,702,710,713,722,725,735,740,747,752,759,765,782,784,791,797,803,809,812,831,832,845,851,857,860,866,869,881,884,894,905,917,929,939,944,951,954,957,962,965,968,975,990,1002,1011,1014,1027,1042,1048,1055,1057,1060,1067,1070,1079,1093,1096,1103,1105,1118,1130,1133,1139,1148,1153,1163,1166,1168,1178,1181,1187,1205,1229,1238,1241,1244,1250,1253,1265,1275,1278,1282,1310,1312,1319,1322,1337,1340,1345,1348,1355,1360,1367,1382,1388,1397,1400,1407,1418,1421,1433,1448,1457,1460,1467,1475,1490,1493,1496,1505,1518,1530,1537,1540,1550,1559,1562,1565,1571,1574,1586,1589,1607,1622,1625,1628,1647,1649,1670,1673,1676,1682,1685,1695,1707,1710,1722,1725,1736,1743,1755,1760,1773,1779,1782,1788,1792,1802,1805,1811,1814,1826,1851,1862,1874,1880,1887,1889,1904,1914,1922,1937,1940,1947,1959,1965,1980,1985,1988,1995,1998,2007,2010,2019,2025,2028,2037,2040,2056,2065,2080,2087,2093,2102,2105,2123,2135,2138,2141,2147,2150,2156,2162,2183,2195,2204,2213,2216,2225,2228,2238,2243,2246,2249,2252,2271,2283,2295,2308,2318,2330,2345,2354,2367,2368,2378,2381,2390,2393,2408,2415,2420,2430,2441,2450,2456,2463,2468,2475,2478,2480,2490,2493,2501,2504,2511,2513,2516,2526,2528,2535,2547,2553,2556,2567,2573,2579,2585,2588,2594,2597,2612,2619,2627,2642,2648,2657,2667,2670,2679,2685,2696,2705,2708,2720,2730,2733,2739,2753,2766,2768,2790,2802,2808,2815,2819,2834,2837,2840,2847,2852,2862,2877,2882,2885,2907,2912,2931,2937,2940,2945,2958,2967,2982,2997,3000,3008,3015,3018,3021,3033,3045,3048,3055,3070,3076,3083,3086,3098,3101,3107,3116,3122,3128,3135,3136,3143,3146,3158,3164,3173,3185,3188,3195,3203,3209,3221,3236,3246,3248,3261,3266,3281,3284,3291,3306,3309,3315,3328,3335,3338,3347,3350,3365,3368,3375,3377,3380,3404,3410,3413,3425,3435,3438,3447,3453,3461,3471,3483,3488,3501,3507,3510,3513,3531,3534,3536,3549,3555,3561,3573,3587,3590,3593,3596,3608,3617,3632,3653,3656,3663,3668,3675,3678,3680,3687,3693,3705,3713,3723,3728,3750,3756,3762,3775,3776,3786,3795,3801,3810,3816,3828,3838,3845,3857,3867,3882,3891,3894,3900,3915,3927,3939,3945,3948,3954,3957,3968,3975,3978,3981,3987,3990,3996,4008,4015,4030,4038,4041,4044,4050,4056,4063,4068,4087,4090
5 K2 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 15625 12500 1312500 0 937500 87500 0 2187500 1640625 328125 0 456250 937500
5 K2+random0.03 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 17408 14283 1275057 224658 910755 87500 0 2125095 1640625 365568 0 456250 910755
5 K2+random0.2 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 28025 24900 1052100 1562400 751500 87500 0 1753500 1640625 588525 0 456250 751500
account 5 d/B*q^2= 2.448 H0= 46 all splits via X
account 6 d/B*q^2= 2.537037037037037 H0= 168 all splits via X
account 7 d/B*q^2= 2.602487058963527 H0= 1362 all splits via X
account 10 d/B*q^2= 2.71903344 H0= 6864 all splits via X
account 20 d/B*q^2= 2.8560691469372417 H0= 175352 all splits via X
account 50 d/B*q^2= 2.9411058558017813 H0= 6322688 all splits via X
account 100 d/B*q^2= 2.9702881179474407 H0= 175769592 all splits via X
L9/M6 5 delta 196 CAN 3321
L9/M6 6 delta 2192 CAN 48848
L9/M6 7 delta 29973 CAN 853516
4 greedy-repair-391 N,d,X,Z,G,P1,H0,T3,grid,mass,minSlackJ,minSlackT,maxL= 391 135 4098 4002 890 760 75 1011 7827 3729 890 7059 0
```

## 6. Abschluss und Abbruch

**Status: Beweis zur Gegenlese.** Teilfrage 1 ist durch J1–J4 geschlossen; Teilfrage 2 ist in der verlangten Form einer Grenze der kombinierten Zählbedingungen durch J5–J8 geschlossen. Der eine Durchgang ist beendet. Gegenleseschwerpunkte: Außenpunktgewicht in J3, Rundung und gerichtete Marginalen in J6, gleichzeitige Gültigkeit für beliebige Zerlegungen in J7 sowie die strikte Unterscheidung von abstrakter Gitterinzidenz und M3P. Kein weiterer Beweisversuch zu geometrischer Gitterlokalisierung oder M3P, keine Repo-Änderung.

**Grenze der Kombination: K4a + additive L4-Schranke + Satz T (alle Zerlegungen, sogar J3) haben ohne weitere geometrische Kopplung den asymptotischen Leitkoeffizienten 3; eine neue Konstante $c>3$ für echte Arrays ist aus dieser Kombination nicht gewonnen.**
