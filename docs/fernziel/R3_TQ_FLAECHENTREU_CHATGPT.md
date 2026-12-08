# Auftrag B2 – Flächentreue Kopplung gegen das Scheinkonto

**Arbeitsstand: Beweis für die Nichtexistenz der drei konkreten Scheinkonten; allgemeine Teilfrage 1 offen. Keine Statusänderung im Repo.**

Lesestand: `Justus42/covering-arrays-theory`, `main @ cc565a212a16c9a65fab30dcf310ff6991772b72` (08.12.2026). Die zunächst über `main` geholten sechs Dateien wurden anhand ihrer Blob-SHAs gegen diesen Commit abgeglichen; alle sechs stimmen überein.

Lesebasis unter `docs/fernziel/`: `AUFTRAG_R3_TQ_FLAECHENTREU.md`; `R3_TQ_3D_REICHWEITE_CHATGPT.md` §4.1/4.3 (R8 zur Definition des dort referenzierten Zeugen); `R3_TQ_M3_KONSTANTE_CHATGPT.md` §1.3/3 (Zeugentabelle §1.4 für die Prüfpflicht); `R3_TQ_SCHEINKONTO_PRUEFUNG_CLAUDE.md` („Was die Prüfung nicht zeigt“); `R3_TQ_M3_GERADEN_ABNAHME_CLAUDE.md`; zur Prüfpflicht die ausdrücklich genannte `R3_TQ_KONSTANTE_ORDNUNG_ABNAHME_CLAUDE.md`. Keine Literaturrecherche, keine Repo-Änderung, keine Bearbeitung des Parallelauftrags A2.

## 0. Ergebnis und Abgrenzung

**Status: Beweis.** Das exakte Konto M25–M29 mit ausschließlich $S_0$- und $S_2$-Schnitten und der angegebenen ausgeglichenen Rollenverteilung ist für **jedes $q\ge4$** in M3+ unmöglich. Die Obstruktion benutzt nur die Größe $m_F$ der gemeinsamen Flächen, nicht die Lage ihrer Punkte und nicht einmal die beiden Projektionsgrößen $a_F,b_F$.

Der Grund ist stärker als die bloße Abgeschlossenheit aktiver Schnitte: Eine einzelne Zweierrolle in einer festen Dreierorientierung muss sich in jeder äußeren Koordinatenrichtung mindestens $(q-2)$-fach fortpflanzen. Sie benötigt daher mindestens $(q-2)^{q-1}$ Schnitte. Das M25-Konto liefert für diese Rolle nur $a_*/3\sim q^{q-3}$. Zusätzlich ergibt sich für $q\ge40$ eine rein kombinatorische Fünf-Schnitt-Obstruktion gegen **jede** nichtleere Familie ausschließlich aus $S_0$ und $S_2$, auch ohne die M25-Rollenhäufigkeiten.

Auch die konkreten Konten R9 mit $S_1$ und G6–G14 mit Muster (6) scheitern asymptotisch an derselben Fortpflanzung. Die erste Aussage ist für R9 bereits ab $q=4$ gültig.

**Status: Skizze/offen.** Dies entscheidet nicht die Disjunktion in Teilfrage 1: Andere, gemischte lokale Profile könnten eine M3+-Realisierung mit Defizitquote $1/3+O(1/q)$ tragen. Weder ist eine solche Realisierung konstruiert noch ist sie ausgeschlossen. Daher wird Teilfrage 2 gemäß Abbruchregel nicht begonnen. Insbesondere wird keine neue universelle Konstante $\gamma$ und keine Verbesserung für echte Arrays behauptet.

## 1. Einordnung von M3+

**Status: Beweis.** Schreibe $n=q+2$, $B=q^{n-2}=q^q$, $J=\binom n2$, $M=q^{n-3}=B/q$, $d=N-B$. Eine $r$-Fläche ist eine koordinatenparallele Teilmenge des Würfels mit $r$ freien Achsen. M3+ verlangt für jede konkrete 2-Fläche $F$ genau ein Tripel $(m_F,a_F,b_F)$ mit den Projektionsgrößen in festgelegter Achsenreihenfolge. Alle $q=n-2$ sie enthaltenden 3-Schnitte müssen dieses Tripel realisieren. Jedes echte Array erfüllt diese Bedingung tautologisch, weil die Zahlen aus derselben Menge $A\cap F$ stammen.

Die Skizze zur exakten Punktmengenkopplung stimmt: Verlangt man statt des Tripels die exakte Punktmenge jeder gemeinsamen 2-Fläche, stimmen die Belegungsindikatoren eines Punktes $p$ in allen ihn enthaltenden Flächen überein. Zwei Orientierungen mit gemeinsamer Achse liegen zusammen in einem 3-Schnitt durch $p$. Disjunkte Orientierungen $\{i,j\}$ und $\{k,l\}$ lassen sich durch $\{i,k\}$ verbinden. Definiere $p\in A$ genau dann, wenn dieser gemeinsame Indikator eins ist. Dann sind alle lokalen 3-Schnitt-Mengen genau die Einschränkungen von $A$ (partitioniere einen 3-Schnitt in parallele 2-Flächen). Umgekehrt erfüllt jede echte Menge die exakte Punktkopplung. Damit liegt die Kennzahlenkopplung logisch zwischen M3 und der exakten Realisierung; strikte Inklusion zur exakten Punktkopplung wird hier nicht behauptet.

**Status: Beweis.** Im S2-Konto sind die angegebenen Inzidenzzahlen richtig: Je 2-Flächenorientierung gibt es $d/3$ Zweierflächen und $2a_*/3$ partielle Permutationsflächen. Multipliziert mit $qJ$ ergeben sich $qJd/3$ bzw. $2qJa_*/3$ Inzidenzen. Diese Gleichheiten allein erzwingen keine passende Anordnung der konkreten Flächen.

## 2. Vier-Schnitt-Graph: die konkrete Kopplung

### F1 – Allgemeine Inzidenzstruktur

**Status: Beweis.** Zunächst $E=0$. Für einen 3-Schnitt $S$ setze $k(S)=|S|-q$. Alle seine Ebenen sind nichtleer. In jeder der drei Ebenenklassen gilt

$$\sum_{F\parallel\text{Klasse}}(m_F-1)=k(S).$$

Ein Schnitt ist aktiv genau dann, wenn $k(S)>0$. Dann enthält er in jeder Ebenenklasse mindestens eine Nichtsingleton-Fläche. Ein inaktiver Schnitt enthält ausschließlich Singletons; seine Belegung ist ein $S_0$ bis auf unabhängige Wertumbenennungen.

Fixiere einen 4-Schnitt $W$ mit freien Achsen $I=\{i,j,k,l\}$. Für $i\in I$ bezeichnet $S_i(u)$ den 3-Schnitt in $W$ mit $i=u$. Es gibt vier Klassen mit je $q$ Knoten. Für $i\ne j$ schneiden sich $S_i(u)$ und $S_j(v)$ in genau einer 2-Fläche $F_{ij}(u,v)$. Diese ist in M3+ auf beiden Seiten gleich profiliert. Zeichne eine Kante genau dann, wenn $m_F>1$, und markiere sie mit $m_F$ (gegebenenfalls auch mit den Projektionszahlen). Dies ist ein einfacher vierpartiter Graph.

Sei $A_i(W)$ die Zahl aktiver Knoten der Klasse $i$. Für jedes aktive $S_i(u)$ und jedes $j\ne i$ gilt

$$1\le h_j(S_i(u)):=\#\{v:m_{F_{ij}(u,v)}>1\}\le A_j(W).\tag{F1}$$

Insbesondere hat jeder 4-Schnitt, der überhaupt einen aktiven 3-Schnitt enthält, in allen vier Klassen aktive Knoten. Mehr noch: Für alle Klassenpaare $i,j$ gilt

$$\sum_u k(S_i(u))=\sum_{u,v}(m_{F_{ij}(u,v)}-1)=\sum_v k(S_j(v))=:K(W).\tag{F2}$$

Damit ist das lokale Überschussbudget in allen vier Zerlegungen von $W$ dasselbe. F1–F2 gelten für **beliebige** lochfreie M3+-Profile, nicht nur für die nachfolgenden Zeugen. Sie sind notwendige, nicht hinreichende Bedingungen. Mit Löchern bleibt die Summenidentität F2 mit dem vorzeichenbehafteten $m_F-1$ gültig; F1 setzt dagegen $E=0$ voraus.

### F2 – Spezialstruktur bei zwei getrennten Mehrfachtypen

**Status: Beweis.** Betrachte zunächst ausschließlich $S_0$ und $S_2$ mit $q\ge4$. Eine aktive lokale Belegung hat in zwei Ebenenklassen je eine partielle Permutation der Größe $q-1$ (schwere Kante, H) und in der dritten Klasse genau $r=q-2$ Zweierflächen (leichte Kanten, L). In allen Klassen sind die übrigen Flächen Singletons. H und L sind anhand von $m_F$ eindeutig unterscheidbar. Die Achse, deren Fixierung die L-Klasse liefert, heiße Zweierrolle.

Für ein Klassenpaar $i,j$ bezeichne $L_{ij}$ die Menge der aktiven Knoten der Klasse $i$, die ihre L-Klasse in Richtung $j$ haben. Schreibe $\ell_{ij}=|L_{ij}|$. Die L-Kanten zwischen $L_{ij}$ und $L_{ji}$ bilden einen einfachen bipartiten $r$-regulären Graphen: Ein L-Endpunkt auf der Gegenseite muss selbst die passende L-Rolle haben, sonst hätte die gemeinsame Fläche eine andere Größe. Die H-Kanten zwischen den übrigen aktiven Knoten beider Klassen bilden einen 1-regulären bipartiten Graphen. Somit

$$r\ell_{ij}=r\ell_{ji},\qquad A_i(W)-\ell_{ij}=A_j(W)-\ell_{ji}.\tag{F3}$$

Also sind alle vier aktiven Klassen gleich groß, und jede nichtleere $L_{ij}$ hat mindestens $r$ Knoten. Jeder aktive Knoten hat eine L-Rolle; folglich ist in einem nichtleeren $W$ jede Klasse mindestens $r$-fach aktiv.

**Status: Beweis.** Für $q\ge5$ ist $2r>q$. In einer Klasse können daher nicht zwei verschiedene L-Rollen vorkommen: deren Knotenmengen wären disjunkt und beide mindestens $r$ groß. Die vier aktiven Klassen haben jeweils genau einen L-Partner, und F3 erzwingt Reziprozität. Die L-Partnerschaft ist also eine perfekte Paarung der vier Achsen. Die H-Kanten bilden zwischen den jeweils nicht gepaarten Klassen paarweise Bijektionen der aktiven Knoten. Jede Klasse hat dieselbe Größe $a\in\{q-2,q-1,q\}$. Bei $q=4$ ist die Eindeutigkeit der Paarung nicht behauptet; F3 und die untere Grenze $r=2$ gelten weiterhin.

Diese Aussagen sind bedingt auf die ausschließliche Verwendung der genannten Profile. Insbesondere ist keine intrinsische Ungleichung gegen $S_2$ formuliert.

## 3. Fortpflanzung einer konkreten Rolle

### F3 – Linienabschluss und Produktuntergrenze

**Status: Beweis.** Fixiere eine Dreierorientierung $T$ und eine Achse $j\in T$. Sei $U_{T,j}\subseteq[q]^{n-3}$ die Menge aller festen äußeren Koordinatentupel, deren $T$-Schnitt aktiv ist und die L-Rolle $j$ hat. Im reinen $S_2$-Konto trifft jede Koordinatengerade im Parameterraum $U_{T,j}$ entweder gar nicht oder in mindestens $r=q-2$ Punkten.

Denn sei ein solcher Schnitt gegeben und sei $x\notin T$ die variable äußere Koordinate. Die Gerade entspricht den $q$ parallelen $T$-Schnitten eines 4-Schnitts mit freien Achsen $T\cup\{x\}$. Der gegebene Schnitt ist ein Knoten der Klasse $x$, der zu $L_{xj}$ gehört. Nach F3 muss $|L_{xj}|\ge r$ sein. Die Knoten dieser Menge sind genau die Schnitte mit gleicher L-Rolle $j$ auf der betrachteten Parametergeraden. Das gilt auch bei $q=4$, ohne Eindeutigkeit der Paarung.

Elementares Produktlemma: Wenn $U\ne\varnothing$ in $[q]^s$ jede Koordinatengerade entweder in null oder mindestens $r$ Punkten trifft, so gilt $|U|\ge r^s$. Beweis durch Induktion über $s$: Die Projektion auf die ersten $s-1$ Koordinaten besitzt dieselbe Eigenschaft. Denn eine nichtleere Projektionsgerade enthält einen Punkt mit einer Hebung; halte deren letzte Koordinate fest und benutze die Eigenschaft von $U$. Über jedem Punkt der Projektion liegen mindestens $r$ Punkte von $U$. Damit folgt die Behauptung, einschließlich $s=0$.

Es folgt für jede nichtleere Rolle

$$\boxed{|U_{T,j}|\ge (q-2)^{n-3}=(q-2)^{q-1}.}\tag{F4}$$

Dasselbe Produktlemma gilt für die gesamte aktive Familie, weil auch ihre nichtleeren Parametergeraden mindestens $r$ aktive Schnitte enthalten. Die Rollenfassung F4 ist aber schärfer, wenn alle drei Rollen vertreten sind.

### F4 – Widerspruch zu M25–M29 für alle $q\ge4$

**Status: Beweis.** In M25 ist $a_*=d/(q-2)$ und jede Rolle tritt exakt $a_*/3$-mal auf. Alle drei Rollen sind nichtleer. Mit $F'_q=(q^3-q+3)/3$ gilt

$$\frac{a_*}{3}=\left\lceil\frac{(q-1)B}{3(q-2)F'_q}\right\rceil.$$

Für $q\ge6$ folgt wegen $3F'_q\ge q(q^2-1)$ und $M=B/q$

$$\frac{a_*}{3M}\le \frac1{(q-2)(q+1)}+\frac1M\le\frac1{28}+\frac1{6^5}<0.036.$$

Dagegen fordert F4 mindestens

$$\frac{(q-2)^{q-1}}M=(1-2/q)^{q-1}\ge\exp[-2(q-1)/(q-2)]\ge e^{-5/2}>0.08.$$

Hier wurde $\log(1-u)\ge-u/(1-u)$ für $0<u<1$ verwendet. Für $q=4,5$ gilt direkt $a_*/3=7,34$, während F4 mindestens $8,81$ fordert. Somit ist das Konto für jedes $q\ge4$ ausgeschlossen. Für $q=3$ fallen H und L in der Flächengröße zusammen, und dieser Beweis ist nicht anwendbar; der Grenzauftrag benötigt diesen Sonderfall nicht.

Insbesondere wäre schon bei einem reinen, nichtleeren $S_0/S_2$-Konto ohne Rollenausgleich $d\ge(q-2)^q\sim e^{-2}B$ nötig. Dies ist eine Aussage über diese Profilklasse, nicht über beliebige M3+-Konten.

### F5 – Zusätzliche Fünf-Schnitt-Obstruktion für reine S2-Familien

**Status: Beweis.** Für $q\ge40$ gibt es sogar unabhängig von M25 keine nichtleere aktive Familie, die überall nur $S_0$ und $S_2$ verwendet. Fixiere einen 5-Schnitt mit fünf freien Achsen, der einen aktiven 3-Schnitt enthält. Er existiert, da $n\ge5$. Durch F1 und den Austausch je einer freien Achse hat jede der zehn Dreierorientierungen des 5-Schnitts mindestens einen aktiven Schnitt. (Der Graph auf Dreier-Teilmengen einer Fünfermenge, benachbart bei einem Achsenaustausch, ist zusammenhängend.)

Je Orientierung ist die aktive Teilmenge des zweidimensionalen Parameterraums nach F3/Produktlemma mindestens $(q-2)^2$ groß. Ein gleichmäßig gewählter Würfelpunkt im 5-Schnitt liegt daher für jede feste Dreierorientierung mit Wahrscheinlichkeit mindestens $(1-2/q)^2$ in einem aktiven 3-Schnitt. Wegen

$$10[1-(1-2/q)^2]<1\qquad(q\ge40)$$

existiert ein Punkt $p$, dessen zehn 3-Schnitte sämtlich aktiv sind.

Für jedes Tripel $T$ der fünf Achsen sei $j(T)$ seine L-Rolle am Punkt $p$ und $e(T)=T\setminus\{j(T)\}$ das Paar der beiden anderen Achsen. Auf jeder Vierermenge durch $p$ gilt die perfekte L-Paarung aus F2. Für ein beliebiges Paar $\{a,b\}$ in dieser Vierermenge folgt: Es wird in einem der beiden Tripel, die das Paar enthalten, als $e(T)$ gewählt genau dann, wenn es auch im anderen gewählt wird. (Sind die restlichen Achsen $c,d$, dann sind beide Aussagen äquivalent zur L-Paarung $c\leftrightarrow d$.)

Somit ist die Auswahl eines Paares unabhängig davon, welche dritte Achse der fünf man hinzunimmt. Zeichne die ausgewählten Paare als Kanten eines Graphen auf fünf Achsen. Jedes Tripel enthält genau eine Kante. Zwei inzidente Kanten würden aber ein Tripel mit mindestens zwei Kanten bilden. Der Graph ist also eine Paarung, und auf fünf Knoten besitzt jede Paarung eine unabhängige Dreiermenge. Widerspruch.

**Reichweite:** F5 verbietet nicht das lokale Muster $S_2$. Es verbietet seine ausschließliche Verwendung neben neutralen Schnitten in einer nichtleeren gekoppelten Familie. Die Schwelle 40 stammt aus einer einfachen Vereinigungsabschätzung, nicht aus einer Optimierung. Jeder 5-Schnitt mit einem S2-Schnitt muss bei $q\ge40$ mindestens einen anderen lokalen Profiltyp als $S_0,S_2$ enthalten. Daraus allein folgt keine konstante Mindestquote von Überschuss oder Defizit, die solche Typen tragen müssen.

## 4. Kurze Prüfung von R9 und Muster (6)

**Status: Beweis.** Für $S_1$ besteht die H-Klasse aus einer vollen Permutation der Größe $q$, die beiden anderen Klassen besitzen je $q-1$ Zweierflächen in Geradenlage. Muster (6) besitzt dieselbe Größenverteilung, nur sind seine Zweierflächen in Permutationslage. Für jedes der beiden **reinen** Konten wiederholt sich F3 mit $r=q-1$: Ein Knoten hat in Bezug auf jede andere Klasse entweder genau eine H-Kante oder $q-1$ L-Kanten; die beiden Seiten müssen den Typ identisch sehen. Die Mengen $L_{ij}$ sind jetzt innerhalb einer Klasse nicht disjunkt, da ein aktiver Knoten zwei L-Rollen hat. Die Gleichheiten F3 gelten trotzdem, ebenso das Produktlemma für jede feste L-Rolle $j$. Damit

$$|U_{T,j}|\ge(q-1)^{q-1}\qquad\text{falls }U_{T,j}\ne\varnothing.\tag{F6}$$

Auch ohne Rollenausgleich ist die Gesamtzahl aktiver Schnitte je nichtleerer Orientierung mindestens $(q-1)^{q-1}$. Die gesamte aktive Familie ist also asymptotisch mindestens mit Dichte $e^{-1}$ belegt. Bei beiden Profilen ist $k_*=q-1$.

**R9 (S1). Status: Beweis.** Die vorgegebenen aktiven Schnitte haben Dichte $(6+o(1))/q^2$. Bei ausgeglichenen H-Rollen ist jede L-Rolle $2a_*/3$-fach vertreten, also muss $2a_*/3\ge(q-1)^{q-1}$ gelten. Für $q=4,5$ ergeben R9 (25) die Werte $20,118$, statt mindestens $27,256$. Für $q\ge6$ kann man explizit abschätzen: Mit $F_q=(q^3-q^2+6)/6$ gilt

$$\frac{2a_*}{3M}\le\frac{2q}{3F_q}+\frac2M\le \frac4{q(q-1)}+\frac2M<0.135,$$

während $(1-1/q)^{q-1}\ge e^{-1}>0.36$. Also ist R9 für jedes $q\ge4$ nicht flächentreu realisierbar. Der Sonderfall $q=3$ bleibt hier unentschieden.

**Muster (6). Status: Beweis.** Im konkret abgenommenen Konto G6–G14 gilt $Z=(2q-4)Jd/3$, $P_1=nd$, $U_3=\binom n3d$ und $G=\binom{n-1}{2}d=qJd/n$ (Dreifachanschlüsse auf $d$ Außenpunkten mit $D=n$). Einsetzen in K4a ergibt

$$H_0=\left[qJ+q+1-qn-(2q-4)J/3-qJ/n\right]d-(q-1)B.$$

Der eckige Koeffizient ist $q^3/6+O(q^2)$. Das konkrete knapp gerundete Scheinkonto hat daher $d=(6+o(1))B/q^2$ und aktive Dichte $(6+o(1))/q^2$. Schon die rollenunabhängige Folgerung von F6 verlangt hingegen $d\ge(q-1)^q\sim e^{-1}B$. Damit scheitert auch dieses konkrete Konto für hinreichend große $q$. Kein Anspruch einer Prüfung seiner Rundung für sämtliche kleinen $q$: die Abnahme enthält nicht sämtliche endlichen Rundungsdaten des G-Kontos.

## 5. Prüfpflicht

### 5.1 Lokale Zeugen

**Status: Beweis.** Die folgenden Größenprofile ergeben sich direkt aus den in der Lesebasis angegebenen Punktmengen (Werte zyklisch modulo $q$). In jeder Zeile steht das Größenprofil einer Ebenenklasse; $1^s$ bezeichnet $s$ Singletons.

| Profil | erste Klasse | zweite Klasse | dritte Klasse | k | e |
|---|---|---|---|---:|---:|
| S0 | $1^q$ | $1^q$ | $1^q$ | 0 | 0 |
| S1 | $(q,1^{q-1})$ | $(2^{q-1},1)$ | $(2^{q-1},1)$ | $q-1$ | 0 |
| S2 | $(q-1,1^{q-1})$ | $(q-1,1^{q-1})$ | $(2^{q-2},1^2)$ | $q-2$ | 0 |
| (6) | $(q,1^{q-1})$ | $(2^{q-1},1)$ | $(2^{q-1},1)$ | $q-1$ | 0 |

Alle Profile erfüllen die lokale Budgetidentität aus F1. Die Graph- und Produktobstruktionen setzen erst bei einer gemeinsamen Realisierung in mehreren Schnitten an; sie setzen die ausschließliche Profilfamilie voraus. Kein lokaler Zeuge wird verboten. Zur direkten Kontrolle: Jeder dieser vier 3-Schnitt-Zeugen kann in ein echtes lochfreies Array eingebettet werden, indem man alle Würfelpunkte außerhalb des betreffenden 3-Schnitts hinzufügt. Jede 2-Fläche innerhalb des Schnitts ist getroffen, jede nicht vollständig darin liegende 2-Fläche enthält einen hinzugefügten Punkt. Die so entstandene Menge erfüllt M3+, aber im Allgemeinen nicht die reine Profilhypothese. Das ist gerade der Unterschied zwischen lokalem Verbot und Kopplungsverbot.

### 5.2 C_lin und K2

**Status: Beweis (symbolische Prüfung).** Bei $C_{\rm lin}$ sind die beiden lokalen Typen aus der Zeugentabelle entweder diagonal (keine Löcher) oder eine volle Permutationsfläche mit $q-1$ leeren parallelen Flächen. In beiden Typen stammen alle Flächenkennzahlen aus einer echten Menge und sind deshalb in allen Schnitten gleich. F2 gilt auch mit Löchern, da für jeden Schnitt schlicht $\sum_F(m_F-1)=|S|-q$ gilt, einschließlich der Beiträge $-1$ leerer Flächen. Die lochfreie Voraussetzung von F1 und den Fortpflanzungslemmata darf auf $C_{\rm lin}$ mit Löchern nicht angewendet werden. Die reine $S_0/S_2$-Hypothese ist ebenfalls nicht erfüllt. Damit entsteht kein Widerspruch mit diesem Zeugen.

Für den Paritätszeugen K2 (eine lineare Summenbedingung auf den Koordinaten, z.B. Summe null modulo $q$) besitzt jede 2-Fläche genau $q$ Punkte in Permutationslage, jeder 3-Schnitt $q^2$ Punkte. Im 4-Schnitt sind alle vier Klassen mit je $q$ aktiven Knoten besetzt, alle Paare der Klassen vollständig bipartit verbunden. F1 lautet $h_j=q=A_j(W)$. F2 hat beidseitig $K(W)=q^2(q-1)$, weil jede der $q^2$ Flächen den Überschuss $q-1$ besitzt. K2 hat keine Zweierrollen der hier behandelten Art für $q\ge4$ und fällt nicht unter die reinen Profilannahmen. Insbesondere wird sein Überschuss $d=(q-1)B$ nicht ausgeschlossen.

### 5.3 Messwerte (4,6,4) und (5,7,5)

**Status: Beweis (Abgleich mit veröffentlichten Aggregaten der Lesebasis, keine Neuberechnung der Roharrays).** Die Abnahme Konstante/Ordnung nennt $(Z+G)/(qJd)\approx0.54,0.62$; die Scheinkontoprüfung nennt $P_1/(nd)\approx0.97,1.00$. Diese Werte sind mit echten Mengen und den obigen bedingten Aussagen vereinbar:

| Konto / Messung | $(Z+G)/(qJd)$, q=4 | q=5 | $P_1/(nd)$ |
|---|---:|---:|---:|
| gemessene echte Arrays | ca. 0.54 | ca. 0.62 | ca. 0.97 / 1.00 |
| S2-Konto M26–M27 | 1/3 | 1/3 | 1 |
| S1-Konto R9 | 2/3 | 2/3 | 2/3 |
| Muster-(6)-Konto G6–G14 | 1/2 | 19/35 | 1 |

Die letzte Zeile ist $(2q-4)/(3q)+1/(q+2)$. Die Messwerte stimmen nicht mit den reinen Scheinkonten überein; keine der speziellen reinen Profilhypothesen darf aus ihnen abgeleitet werden. Für die volle Defizitquote ergeben die Messwerte näherungsweise $0.54+(2/5)0.97=0.928$ und $0.62+(2/6)1=0.9533$. F1/F2 und die exakte Flächentreue gelten für die zugrunde liegenden echten Mengen per Beweis aus §1/2; die gerundeten globalen Aggregate allein erlauben keine unabhängige Überprüfung der konkreten 4-Schnitt-Inzidenzen. Roharrays wurden entsprechend der beschränkten Lesebasis nicht beschafft. Das ist die Grenze des numerischen Teils der Prüfpflicht, nicht eine behauptete neue Rohdatenprüfung.

### 5.4 Exakte arithmetische Kontrolle der Rollenuntergrenze

**Status: Beweis (ausgeführte Ganzzahlrechnung).** Die Rundungen aus M25 und R9 (25) wurden für $q=4,\ldots,8$ mit ganzzahliger Aufrundung ausgewertet. Der Code ist vollständig und reproduziert die unten wiedergegebene tatsächliche Ausgabe.

```python
for q in range(4, 9):
    B = q**q
    k = q-2
    F = (q**3-q+3)//3
    den = 3*k*F
    a3 = ((q-1)*B + den-1)//den
    Q = q-1
    Fn = q**3-q*q+6  # 6 F_q aus R9
    den1 = 3*Q*Fn
    a13 = (6*(q-1)*B + den1-1)//den1
    print(q, a3, (q-2)**(q-1), 2*a13, (q-1)**(q-1))
```

Rohoutput (Spalten: q, M25-Anzahl je L-Rolle, F4-Minimum, R9-Anzahl je L-Rolle, F6-Minimum):

```text
4 7 8 20 27
5 34 81 118 256
6 274 1024 1004 3125
7 2916 15625 10982 46656
8 38607 279936 147818 823543
```

Alle zehn Vergleiche widersprechen der jeweiligen notwendigen Rollenuntergrenze. Das sind keine SAT- oder Exhaustivsuche über M3+, sondern Kontrollen des symbolischen Ausschlussbeweises.

## 6. Allgemeine Konten und Abbruch

**Status: Beweis.** F1–F2 bleiben für beliebige lochfreie M3+-Konten erhalten. Die entscheidende Verstärkung F3/F4 setzt jedoch voraus, dass der Typ einer Mehrfachfläche in allen benachbarten Schnitten eine L-Rolle desselben festen Grades erzwingt. Für eine beliebige Belegung kann eine Zweierfläche in einer Ebenenklasse auftreten, die nur eine oder wenige solche Flächen enthält. Aus ihrer Flächentreue folgt dann kein $(q-2)$-regulärer Teilgraph. Der Beweis der hohen Produktuntergrenze trägt nicht auf eine Mischung allgemeiner Profile über. Auch F5 liefert zunächst nur die Anwesenheit mindestens eines fremden Profiltyps in jedem betreffenden 5-Schnitt, keine gewichtete Mindesthäufigkeit.

**Status: Skizze (offene Teilfrage in einem Satz).** Kann ein gemischtes M3+-Konto mit $d=O(q^{q-2})$ die durch F1–F2 erzwungene Verteilung der Mehrfachflächen und Überschüsse über die 4-Schnitte so organisieren, dass die zur Auflösung von F3/F5 nötigen anderen Profile insgesamt dennoch die Defizitquote $(Z+G+qP_1)/(qJd)\le1/3+O(1/q)$ zulassen?

**Status: Beweis (logische Reichweite).** Der Ausschluss der konkreten M3-Zeugen allein hebt die Obergrenze für die M3+-Methodenstärke nicht an: Ein anderer Zeuge könnte dieselbe asymptotische Quote erreichen. Insbesondere wäre eine neue universelle Untergrenze $\gamma>1/3$ nötig, um die bisherige Methodenbarriere $c^*_{\rm M3}\le1$ tatsächlich zu überschreiten; eine Verbesserung von $1/6$ um ein kleineres positives $\eta$ wäre bereits ein quantitativer Fortschritt, aber noch kein Überschreiten dieser Barriere. Keine dieser universellen Folgerungen wird hier hergeleitet.

**Abbruchregel eingehalten:** Ein Durchgang; Teilfrage 1 in ihrer allgemeinen Form nicht entschieden. Keine Bearbeitung von Teilfrage 2 und keine neue Behauptung über $\Delta$.

**Antwort auf Teilfrage 1: offen für beliebige M3+-Konten mit der geforderten Quote; Nein für das konkrete S2-Konto M25–M29 (alle $q\ge4$), ebenso für R9 (alle $q\ge4$) und Muster (6) (asymptotisch); kein neues universelles $\gamma$ und keine neue Folgerung für $\Delta$.**
