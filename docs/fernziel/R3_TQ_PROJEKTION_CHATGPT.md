# R3-TQ-PROJEKTION (Auftrag G) – Projektionsmengen-Kopplung M3P

**Status: Beweis zur Gegenlese (zwei bedingte Ausschlüsse und eine Teilkonstruktion); allgemeine Ordnungsfrage offen.**

**Ergebnis:** Das dichte C-Konto mit seiner Flächentabelle §3 ist in M3P **unmöglich, unabhängig von der Wahl von f und unabhängig von der Geometrie der dichten OOO-Profile**. Bereits das ursprüngliche Profil P ist für sich genommen nicht projektionsmengenkoppelbar. Eine veränderte dichte OOO-Bauart erlaubt dagegen die Kopplung aller aktiven OO-Projektionen einschließlich der Ankerebenen von OOA. Sie kann jedoch nicht zu einem vollständigen M3P-Konto mit der C-Flächentabelle ergänzt werden. Der Ausschluss erfasst nicht alle dichten Konten; keine neue Untergrenze für echte Covering Arrays wird beansprucht.

## 0. Lesebasis, Rahmen

**Status: Beweisgrundlage (dokumentierte Lesung).** `Justus42/covering-arrays-theory`, Zweig `main`, Commit [`65d6ed02e464f812d2d42c7bf5f3efcf1981d91f`](https://github.com/Justus42/covering-arrays-theory/commit/65d6ed02e464f812d2d42c7bf5f3efcf1981d91f), 08.12.2026.

| Datei unter `docs/fernziel/` | Bereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_PROJEKTION.md` | vollständig | `0226ffdf02f7fe9d89d699b67df3fb364f68b09f` |
| `R3_TQ_ITERATION_CHATGPT.md` (C) | §§2–5, insbesondere Profile und Flächentabelle §3, Anschlusskonto §4 | `1fa9c6374c9f8c4d91458ff32d997108de9e0690` |
| `R3_TQ_M4_CHATGPT.md` (E) | §1, R × T | `f17946e46b2c58d0d598106ce551387671adf1f7` |
| `claude/R3_TQ_ITERATION_FABLE.md` | St4–St5, N1–N7, insbesondere N5 | `da66029ae1d03b3a0add084caa969194467debc6` |
| `R3_TQ_E_ABNAHME_CLAUDE.md` | Einordnung | `c1524563b478110e6b3c559a8cf616e44142582f` |
| `R3_TQ_F_FABLE_ABNAHME_CLAUDE.md` | Einordnung | `3a606dcd1529143e39109e116890b946d452aa9a` |

Keine weiteren Repo-Dateien geöffnet, keine Literaturrecherche, keine Repo-Änderung. Die Dateiaufrufe zur Ermittlung der Abschnittsgrenzen lieferten auch angrenzenden Text; keine außerhalb der genannten Dateien liegenden Quellen benutzt. Die beiden Abnahmen liefern insbesondere die M3+-Grenze 4 (Dreibein) und die negative N5-Prüfung. E liefert lokale Viererschnitt-Realisierbarkeit des dichten Kerns; daraus folgt keine globale Kopplung seiner Projektionsmengen. Der folgende Beweis benutzt weder die noch offenen Mischtypen von E noch eine Annahme der M4-Realisierbarkeit.

Notation wie C: q=3r, r ungerade ≥3, h=q−1 gewöhnliche Achsen O, drei Sonderachsen A, n=q+2, Alphabet Z/qZ. B=q^q, d=N−B. Ein Anker a ist einer der in C ausgewählten Sonderwerte, alle drei Sonderkoordinaten gleich a. f: Z/qZ→{0,1,2} hat Häufigkeiten r,r−1,r+1 in dieser Reihenfolge. Die Menge M aus C liefert nur die Überschussbudgets. M3P koppelt die beiden konkreten Projektionsmengen jeder 2-Fläche, nicht deren Punktmenge. Wir setzen E=0 wie C.

## 1. Vorlemma: M3P koppelt die Existenz jeder konkreten Gerade

**Status: Beweis.** Schreibe L für eine konkrete Koordinatengerade in Richtung i. Für jede 2-Fläche F durch L ist ihr Belegtheitsindikator genau die Mitgliedschaft des fixierten Wertes der anderen freien Achse in deren Projektionsmenge. Zwei solche 2-Flächen mit verschiedenen zweiten Richtungen liegen zusammen in einem 3-Schnitt. Dort zeigen beide denselben Belegtheitsindikator der Geraden L. Wegen M3P gilt dies für die global vorgeschriebenen Projektionsmengen. Daher existiert ein wohldefinierter globaler Indikator e(L)∈{0,1}, der in jedem 3-Schnitt durch L übereinstimmt.

Umgekehrt bestimmen konsistente Indikatoren e(L) sämtliche Projektionsmengen der 2-Flächen. Das ist nur Kopplung der nichtleeren Geraden, nicht ihrer Längen oder Punkte. Ein Singleton F wird allerdings bereits durch seine beiden Projektionen eindeutig als Punkt bestimmt. Insbesondere darf ein Singleton, das in einem Schnitt einen Punkt p enthält, in keinem anderen Schnitt durch F einen anderen Punkt zeigen. Diese beiden Konsequenzen werden unten getrennt benutzt.

## 2. Teilfrage 1: dichter Teil

### 2.1 Der unveränderte Typ P ist unmöglich (Blocklemma)

**Status: Beweis.** Fixiere alle Sonderwerte auf einen Anker a. Angenommen, jeder OOO-Schnitt zeigt eine beliebig unabhängig in den drei Achsen umbenannte Kopie des ursprünglichen P aus C §2. Dann gilt in jedem solchen Schnitt: Die drei Paarprojektionen bestehen jeweils genau aus Paaren verschiedener Restklassen modulo 3 (nach den jeweiligen Umbenennungen). An jedem Würfelpunkt im Schnitt gilt daher:

> Sind zwei der drei Geraden durch den Punkt leer, so ist auch die dritte leer.

Denn im ursprünglichen P sind die leeren Geraden durch Gleichheit der beiden anderen Restklassen charakterisiert. Zwei Gleichheiten implizieren die dritte. Die Aussage ist invariant unter unabhängigen Wertpermutationen.

Für einen Punkt p im gewöhnlichen h-dimensionalen Ankerwürfel gilt wegen M3P und Anwendung auf jedes gewöhnliche Achsentripel: Wenn mindestens zwei gewöhnliche Geraden durch p leer sind, sind alle h leer. Sei V die Menge der Punkte, an denen sämtliche gewöhnlichen Geraden leer sind.

Jede gewöhnliche 2-Fläche F hat nach C in jeder der beiden Richtungen genau r leere Geraden (q−2r=r). Also ist V∩F genau das kartesische Produkt der beiden entsprechenden r-elementigen Wertmengen: Bei jedem ihrer Schnittpunkte sind zwei Geraden leer und damit alle, und umgekehrt. Insbesondere sind alle diese Schnitte nichtleer und Rechtecke der Größe r².

Jede Koordinatengerade, die einen Punkt p∈V enthält, trifft V in genau r Punkten, wie man in einer beliebigen 2-Fläche durch diese Gerade sieht. Betrachte die Komponenten des Graphen auf V, dessen Kanten zwei verschiedene Punkte verbinden, die sich nur in einer Koordinate unterscheiden. Beim Übergang entlang einer Kante bleiben die r-elementigen Fasersets in sämtlichen anderen Koordinaten gleich: Dies folgt aus dem Rechteck in der entsprechenden 2-Fläche; in der Übergangskoordinate gilt es tautologisch. Daher sind alle Fasersets in einer Komponente konstant. Durch sukzessives Ändern der Koordinaten folgt, dass jede Komponente ein voller Produktblock aus h Mengen der Größe r ist. Zwei verschiedene Komponenten haben Hamming-Abstand mindestens 3: Abstand 1 verbindet sie, bei Abstand 2 liefert das Rechteck einen verbindenden Zwischenpunkt.

Zähle V durch eine feste 2-Flächenorientierung: |V|=q^(h−2)r². Es gibt also genau 3^(h−2) Produktblöcke der Größe r^h. Die Hamming-1-Nachbarschaft eines jeden Blocks hat Größe

    r^h + h(q−r)r^(h−1) = (1+2h)r^h.

Diese Nachbarschaften sind paarweise disjunkt wegen des Abstands mindestens 3. Ihr Gesamtvolumen darf q^h nicht übersteigen. Kürzen liefert

    1+2h ≤ 9, also h≤4.                      (G1)

Für C ist h=q−1≥8. Widerspruch. Das betrifft alle Kopien des ursprünglichen P, unabhängig von f und von den Sonderprofilen. Es gilt allgemeiner für einen gewöhnlichen Ankerwürfel mit allen Projektionsgrößen 2r und der obigen transitiven Leergeradenrelation in sämtlichen OOO-Schnitten.

**Reichweite (Beweis):** G1 ist keine Schranke gegen beliebige dichte Profile. Insbesondere muss bei vorgegebenen Projektionsgrößen 2r die Leerrelation in einem 3-Schnitt nicht transitiv sein. E §1 ist mit G1 vereinbar: Sein ternäres Doppelpaar-R ist ein Viererbaustein; die zusätzliche transitive Leerrelation wird nicht verlangt. Auch die unten konstruierte alternative Bauart erfüllt diese nicht.

### 2.2 Alternative globale OO-Regel (Ja für die ausdrücklich geforderten Projektionsbedingungen)

**Status: Beweis.** Wir ändern den OOO-Typ, nicht dessen Flächenzahlen. Für eine aktive OO-Fläche mit zwei gewöhnlichen freien Achsen i,j sei s die Summe aller festgehaltenen gewöhnlichen Werte (mod q). Verlange auf beiden freien Achsen dieselbe Projektionsmenge

    Q(s) = {u∈Z/qZ : s+u ≠ 0 mod 3}.         (G2)

Diese Regel hat Größe 2r. Für die gewöhnlichen Geraden im Ankerwürfel bedeutet sie genau: e(L_i)=1, wenn die Summe der gewöhnlichen Werte außerhalb i nicht 0 modulo 3 ist. Die Regel ist somit unabhängig von der Wahl der 2-Fläche durch die Gerade.

**Lokaler Zeuge für jedes OOO:** Seien s die festgehaltene gewöhnliche Summe des 3-Schnitts und x_i=3b_i+a_i mit b_i∈Z/rZ, a_i∈Z/3Z. Definiere c_i=a_i+2s mod 3, sodass c_i+c_j=a_i+a_j+s mod 3. Verwende als äußere Tripel genau die sechs Permutationen von (0,1,1) und (0,2,2). Für jedes äußere Tripel verwende dieselbe innere Menge

    T = {(x,y,−x−y): x,y∈Z/rZ}
        ∪ {(x,y,1−x−y): x,y∈Z/rZ, x−y∈D},
    D={0,...,(r−1)/2},    |D|=(r+1)/2.

Alle inneren Rechnungen modulo r. Der erste Teil ist eine volle lateinische Fläche (jede Paarprojektion voll). Der zweite ist disjunkt davon. Nach Fixierung von x oder y enthält der zweite Teil |D| Punkte; nach Fixierung von z ebenfalls, da 2 modulo r invertierbar ist und x−y=2x+z−1. Also hat jede Koordinatenebene von T genau ℓ=(3r+1)/2 Punkte. In jeder solchen Ebene ist der erste Teil ein Matching auf allen r Symbolen, der zweite ein disjunktes Teilmatching mit |D| Kanten.

Jede Fixierung eines äußeren Symbols lässt genau zwei äußere Tripel zu, die sich in beiden übrigen Positionen unterscheiden. Für jeden festen äußeren Wert c sind die beiden möglichen Werte auf jeder anderen Position genau {d:c+d≠0}. Da jede Paarprojektion von T voll ist, besitzt die entsprechende 2-Ebene des Produkts genau 2ℓ=q+1 Punkte und auf jeder freien Achse die Projektion Q(s+u), wobei u der fixierte volle q-Wert ist. Dies gilt für alle drei Ebenenklassen und alle q Werte. Somit ist der lokale Zeuge lochfrei, hat q(q+1) Punkte und Überschuss q². Die alternative Regel passt in allen OOO-Schnitten und für alle Summenparameter s, einschließlich q=9 und 15.

Die Gradverteilung in jeder Ebene ist auf jeder Seite: r+1 Werte Grad 2, r−1 Werte Grad 1, r Werte Grad 0. Das folgt aus den zwei disjunkten Blöcken mit je r+|D| Kanten. Die Projektionen sind aber keine Umbenennung der paarweise verschiedenen Restklassen des ursprünglichen P. Beispielsweise sind bei s=0 und äußerem Tripel (1,1,2) genau zwei der drei Geraden leer, die dritte nicht. Damit umgehen wir gerade G1.

### 2.3 OOA-Ankerebenen

**Status: Beweis.** Wähle f(t)=0 für t≡0 mod 3, f(t)=2 für t≡1 mod 3 sowie t=2, und f(t)=1 sonst. Dies hat die verlangten Häufigkeiten. Diese Wahl ist bewusst für G2 getroffen, nicht als M4-taugliche Wahl behauptet. E hat gerade für solche f eine M4-Obstruktion. M3P allein verlangt keine 4-Schnitt-Menge; der nachfolgende Ausschluss ist unabhängig von dieser Wahl.

Für einen OOA-Schnitt mit festgehaltener gewöhnlicher Summe s und freiem Sonderwert z verwende in z=a eine Ebene H aus §2.2 (oder eine Ebene des ursprünglichen P), auf beiden Achsen unabhängig so umbenannt, dass der Grad am Wert u gleich f(s+u) ist. Die gleichen Gradhäufigkeiten machen dies möglich. Also sind die beiden Projektionen genau Q(s). Ergänze wie in C §2.1 auf den Grad-0-Werten zwei disjunkte Matchings, auf den Grad-1-Werten ein Matching, das die vorhandenen Kanten vermeidet, und auf Grad-2-Werten nichts. Die Ergänzung E ist möglich: auf den r−1≥2 Grad-1-Werten erweitere das verbotene Teilmatching zu einem vollen Matching und rotiere dessen Zuordnung um einen Platz. |E|=q−1. Jede Kante von E kommt in genau eine andere Sonderfläche z≠a. So entsteht P_1 mit q+1 Punkten im Anker, q−1 Nichtanker-Singletons und genau zwei Punkten in jeder gewöhnlich fixierten Ebene. Die Sonderprojektion hat Größe 1 genau bei f(s+u)=2, sonst 2; die gewöhnliche Projektion hat stets Größe 2. Damit stimmen alle verlangten Flächenkennzahlen; insbesondere ist die gemeinsame OO-Projektionsregel exakt erfüllt.

**Status: Beweis (Abgrenzung).** Dies entscheidet Teilfrage 1 positiv, sofern sie wie formuliert nur die gemeinsame Regel für die aktiven OO-Flächen und die geforderten Größen in OOO/OOA verlangt. Der unveränderte P-Typ wäre nach G1 unmöglich. Wir behaupten nicht, dass die neue OOO-Familie alle vollständigen M3-Graphisomorphie-Marginalen von C unverändert besitzt, oder dass bereits die OA-, AA- und inaktiven Projektionsmengen global gekoppelt sind. Für ein vollständiges Gegenkonto müssten diese Bedingungen und die Anschlussmomente neu geprüft werden. Der nachfolgende Ausschluss zeigt aber, dass selbst bei freier Wahl aller übrigen Profilgeometrien die Flächentabelle C nicht global ergänzt werden kann.

## 3. Teilfrage 2: Ausschluss der gesamten C-Architektur (unabhängig von P und f)

### 3.1 Voraussetzungen und Aussage

**Status: Beweis.** Wir benutzen nur die folgenden Teile der Flächentabelle C §3, nicht die dichten Größen (q+1,2r,2r) der aktiven OO-Flächen. Fixiere einen Anker a; seien z,z',z'' die drei Sonderachsen.

- Ist in einer OO-Fläche mindestens ein Sonderwert verschieden von den anderen beiden, so ist diese Fläche ein Singleton.
- OA mit zwei festgehaltenen Sonderwerten beide a ist eine Zweierfläche, mit gewöhnlicher Projektion Größe 2 und Sonderprojektion Größe 1 genau bei f(s)=2, sonst Größe 2, s=Summe der festgehaltenen gewöhnlichen Werte. Sind die beiden festgehaltenen Sonderwerte verschieden, ist OA ein Singleton.
- AA mit festgehaltenem Sonderwert a und gewöhnlicher Gesamtsumme verschieden von a ist ein Singleton.
- Die Menge D_2=f^−1(2) hat Größe r+1>2 und ihr Komplement Größe 2r−1>1.

Alle übrigen Details dürfen beliebig verändert werden. Insbesondere ist weder ein bestimmtes P noch P_1, 2.2 oder P_3 vorgeschrieben. Andere Anker sind erlaubt; die obigen Singleton-Aussagen betreffen Situationen, in denen nach C kein anderer Anker die Fläche aktiv macht.

**Satz G3 (Beweis):** Für h=q−1 und q=3r, r≥3 ungerade, sind diese Voraussetzungen mit M3P unvereinbar. Deshalb ist das C-Konto für sämtliche zulässigen f und jede Wahl seiner nichtleeren Ankermenge ausgeschlossen. Dies gilt selbst dann, wenn die OO-Projektionen nach Teilfrage 1 anders gewählt werden.

### 3.2 Drei kurze Schritte zum Widerspruch

**Status: Beweis.** Für einen gewöhnlichen Tupelwert v∈(Z/qZ)^h schreibe σ(v)=Σ_i v_i und s_i(v)=σ(v)−v_i. Die Menge U_z besteht aus den gewöhnlichen Tupeln v, für die die Gerade in Richtung z bei den anderen Sonderwerten z'=z''=a nichtleer ist. Sie ist nach §1 wohldefiniert. Jede gewöhnliche Koordinatengerade im Parameterraum trifft U_z in genau zwei Punkten: Die entsprechende aktive OA-Fläche hat auf der gewöhnlichen Achse genau zwei Projektionswerte. In jedem lokalen Schnitt zeigt diese OA-Fläche wegen m=2 genau einen Punkt auf jeder dieser beiden z-Geraden.

**Schritt I: Anker erzwingbar.** In einem OOA- oder OAA-Schnitt, der eine aktive OA-Fläche mit freier gewöhnlicher Achse j und freier Sonderachse z enthält, gilt bei f(s_j)=2: Beide Punkte dieser Fläche liegen bei z=a. Denn die Sonderprojektion ist ein Singleton {b}; wäre b≠a, so lägen die beiden Punkte im OOA-Fall in der OO-Fläche z=b, im OAA-Fall in der OA-Fläche z=b (andere Sonderwerte b,a). Beide sind nach Voraussetzung Singleton, Widerspruch.

**Schritt II: Fortpflanzung außerhalb des außergewöhnlichen Summenwertes.** Sei v∈U_z, σ(v)≠a und f(s_j(v))=2 für mindestens ein gewöhnliches j. Betrachte den OAA-Schnitt mit freien Achsen j,z,z', der durch v und z=z'=z''=a geht. Die OA-Fläche z'=a enthält auf der z-Geraden bei v einen Punkt, da v∈U_z. Nach Schritt I ist sein Sonderwert z=a. Die AA-Fläche bei gewöhnlichem Tupel v und z''=a ist wegen σ(v)≠a ein Singleton; ihr Punkt muss folglich (z,z')=(a,a) sein. Dies gilt nach §1 für sämtliche Schnitte durch diese Fläche.

Daraus folgen zwei Verwendungen:

(a) In jedem OAA-Schnitt mit freien Achsen i,z,z' durch v und den Anker ist der Punkt bei v,z=z'=z''=a vorhanden, weil die eben identifizierte AA-Fläche ein Singleton ist.

(b) Auch in jedem OOA-Schnitt mit freien Achsen i,k,z durch v und den Anker muss der auf der z-Geraden bei v vorhandene Punkt den Wert z=a haben. Andernfalls hätte er z=b≠a. Die OO-Fläche mit freien i,k, festgehaltenem z=b und z'=z''=a ist ein Singleton mit diesem Punkt. Betrachte nun statt des ursprünglichen OOA-Schnitts den OOA-Schnitt mit freien i,k,z', festgehaltenem z=b,z''=a, durch dieselbe OO-Fläche. Durch die exakte Kopplung des Singletons enthält er denselben Punkt. Damit ist die z'-Gerade bei gewöhnlichem v, z=b,z''=a nichtleer. Nach §1 muss folglich die Projektion der obigen AA-Singletonfläche auf z auch b enthalten. Sie ist aber genau {a}. Widerspruch. Dies zeigt (b) **ohne** die unzulässige Annahme, M3P kopple die konkrete Punktlage auf beliebigen nichtleeren Geraden.

**Schritt III: Eine einzige gewöhnliche Gerade reicht.** Wähle p mit h=q−1 paarweise verschiedenen gewöhnlichen Werten und σ(p)=a. Das geht durch Verwendung sämtlicher q Werte außer −a in beliebiger Reihenfolge, weil die Summe aller q Werte modulo q null ist (q ungerade). Die h Werte s_i(p)=a−p_i sind paarweise verschieden. Da |D_2|>2 und |D_2^c|>1, gibt es i,j mit

    f(s_i(p))≠2,   f(s_j(p))=2.               (G4)

Sei ℓ die gewöhnliche Parametergerade durch p in Richtung i. Sie trifft U_z genau zweimal. Für jeden v∈ℓ\{p} ist σ(v)≠a; unter den s_k(v), k≠i, kommen q−2 verschiedene Werte vor, da die festgehaltenen p_k paarweise verschieden sind. Die Menge D_2 mit mehr als zwei Werten muss darunter vorkommen. Somit erfüllt jeder solche v∈U_z die Voraussetzungen von Schritt II.

Wären beide Punkte von U_z∩ℓ verschieden von p, dann würden nach II(a) beide in dem OAA-Schnitt mit freien i,z,z' in der aktiven OA-Fläche z'=a am Anker z=a liegen. Diese Zweierfläche hätte Sonderprojektion Größe 1, obwohl nach G4 Größe 2 vorgeschrieben ist. Also ist p∈U_z∩ℓ, und der zweite Punkt v ist verschieden von p.

Betrachte den OOA-Schnitt mit freien i,j,z durch p und den Anker. Der Punkt seiner z-Geraden bei p liegt bei z=a nach Schritt I in Richtung j, weil f(s_j(p))=2. Der Punkt seiner z-Geraden bei v liegt ebenfalls bei z=a nach II(b). Beide liegen in der OA-Fläche mit freien i,z und allen übrigen gewöhnlichen Werten wie bei p. Diese hat genau zwei Punkte und deshalb Sonderprojektion {a}. Nach G4 soll ihre Sonderprojektion jedoch Größe 2 haben. Widerspruch. ∎

### 3.3 Konsequenzen und Grenze

**Status: Beweis.** G3 benötigt überhaupt keine Positivität des Richtungsmengenkontos aus C §4. Es scheitert bereits die konkrete Kopplung der Projektionsmengen, bevor F1/F2 oder die Anschlussmomente eine Rolle spielen. Die Größenbudgets F1/F2 gelten für C unverändert durch die Partition von M (C §3.1); ihre Erfüllung widerspricht G3 nicht. Es wäre falsch, aus diesen Budgetidentitäten auf die Existenz der globalen Projektionsregel für alle Flächen zu schließen. Eine Änderung der Konstante 20 durch eine andere Anzahl voller C-Cluster behebt die Obstruktion nicht. Auch eine andere Wahl von f, insbesondere die Intervallfunktion aus C oder eine Wahl ohne volle Restklasse in D_2, behebt sie nicht.

**Status: Beweis (Reichweite).** Das Argument erfasst jede Architektur, die an einem Anker die in §3.1 aufgeführten Voraussetzungen beibehält, also auch beliebige neue dichte OOO-Profile innerhalb dieser Architektur. Es erfasst nicht automatisch das F-Mischkonto mit zusätzlichen kleinen Clustern; die Abnahme von F liefert nicht die benötigte konkrete Singleton-Struktur für diese zusätzlichen Cluster. Es erfasst erst recht nicht sämtliche möglichen Konten mit k=Θ(q²) oder ρ̄≤λ<3. Dass gerade zwei Punkte in jeder OA-Fläche stehen und dass die jeweils benachbarten Nichtankerflächen Singleton sind, ist wesentlich. Ein allgemeines Verbot dichter Profile folgt daraus nicht. Insbesondere keine Behauptung einer Konstante über 4 und keine Ordnungsuntergrenze für echte Arrays.

**Status: Beweis (N5-Abgleich).** Das Dreibein hat eine andere Flächenarchitektur. N5 benutzt drei paarweise komplementär zu koppelnde Projektionen in einem 4-Schnitt durch ein Zentrum. G1 und G3 setzen diese Architektur nicht voraus und liefern keine gegenteilige Existenzbehauptung. Beide Gegenkonten – Dreibein und C – sind nun mit je eigenem Beweis unter M3P ausgeschlossen. Das heißt nicht, dass der Methodenleiter bereits eine neue quantitative Untergrenze hinzugefügt wurde.

## 4. Prüfpflicht

**Status: Beweis (ausgeführte exakte endliche Prüfungen; allgemeine Ausschlüsse durch die obigen Handbeweise).** Für q=9 und q=15 habe ich die folgenden Rechnungen mit eigenem Python-Code ausgeführt:

- ursprüngliches P: sämtliche Paarprojektionen und alle q³ Tripel auf Transitivität der Leergeraden geprüft;
- alternative OOO-Regel: alle q festgehaltenen Summenparameter, alle 3q Ebenen je Schnitt, genaue Projektionsmengen, Größen, Gradverteilungen und Überschüsse;
- OOA und OAA: alle q² Paare aus gewöhnlicher Summe s und Anker a, bei OAA t=a−s, alle 3q Ebenen je Schnitt; AAA: alle q Ankerwerte, alle 3q Ebenen; neutrale lokale Diagonalen für alle vier Typen;
- für die noch nicht global gekoppelten aktiven OA- und AA-Flächen zusätzlich ein bewusst provisorischer Projektionsmengen-Referenzversuch: OA bei Gesamtparameter S aus der OOA-Konstruktion mit fixierter gewöhnlicher Koordinate 0 und Summe S; AA aus der AAA-Ankerebene. Die Anzahl tatsächlicher Abweichungen ist im Output enthalten. Das Scheitern dieser Wahl ist kein Beweis der Unmöglichkeit, G3 ist der Beweis. Es wird keine globale Projektionsregel für die inaktiven Singletons beansprucht. Ihre lokalen Mengen und Kennzahlen werden geprüft, nicht eine nicht existente vollständige Regel.
- G3: für jeden Anker a, alle möglichen i des Zeugen mit f(s_i)≠2, jeden v≠p der betreffenden Parametergeraden und jede mögliche Zweiermenge U_z∩ℓ die kombinatorischen Voraussetzungen der beiden Widerspruchsfälle nachgezählt. Dies ist ein Test der endlichen Fallabdeckung, kein SAT-Beweis über einen ganzen q-dimensionalen Würfel. Die Wahl der konkreten f im Code ist nur eine Testinstanz; der Handbeweis ist von ihrer Lage unabhängig.
- echte Mengen: K2 in [q]^4 (Summe null) und eine zufällige dichte Menge in [q]^4 (Seed 20261208+q, Dichteparameter 0,28), jede der sechs 2-Flächenorientierungen, sämtliche Ebenen lochfrei; Projektionsmengen und globale Geradenindikatoren in allen erweiternden 3-Schnitten nachgezählt. Diese sind echte lokale Mengen; man kann sie, falls ein ganzes n-dimensionales Array gewünscht ist, durch Einfügen aller Punkte außerhalb des gewählten 4-Schnitts lochfrei einbetten. Die Voraussetzungen der Ausschlüsse sind nicht erfüllt: insbesondere sind sämtliche Ebenen der beiden Kontrollmengen von der verlangten aktiven OO-Kennzahl und von der Singleton-Kennzahl verschieden. K2 hat überhaupt keine leeren Geraden und ist mit dem bedingten Blocklemma vereinbar. Für G3 wäre insbesondere die vorgeschriebene Singleton-Struktur nötig; sie fehlt bei beiden Kontrollmengen. Die Tests sollen nicht eine allgemeine quantitative Ungleichung validieren, die hier gerade nicht behauptet wird.

Prüfgrenze: Die kleinen q dienen der lokalen Prüfung (C verlangt für 20 verschiedene Anker q≥21). Der Ausschluss G3 gilt bereits für einen einzigen Anker und damit auch für beliebig viele zulässige Anker. Kein vollständiger M3P-Zeuge wird behauptet; folglich ist die im Auftrag für eine Ja-Antwort verlangte Positivitätsprüfung nicht ausführbar und wird nicht als erledigt ausgegeben. Die alten Positivitätsbeweise aus C werden nicht auf die veränderte OOO-Bauart übertragen.

### 4.1 Code (Python 3, Standardbibliothek)

```python
from itertools import product, combinations
from collections import Counter, defaultdict
import random

def f(q,x):
 r=q//3; x%=q
 return 0 if x%3==0 else 2 if x%3==1 or x==2 else 1

def dense(q,s):
 r=q//3; d=(r+1)//2
 T={(x,y,(-x-y)%r) for x,y in product(range(r),repeat=2)}
 T|={(x,y,(1-x-y)%r) for x,y in product(range(r),repeat=2) if (x-y)%r<d}
 R=[c for c in product(range(3),repeat=3) if sorted(Counter(c).values())==[1,2] and 0 in c and c.count(0)==1]
 return {tuple(3*b[i]+(c[i]-2*s)%3 for i in range(3)) for c in R for b in T}

def face(S,i,u):
 j,k=[j for j in range(3) if j!=i]
 return {(p[j],p[k]) for p in S if p[i]==u}

def proj(H):return tuple(frozenset(p[i] for p in H) for i in range(2))
def stats(H):return (len(H),*(len(x) for x in proj(H)))
def oo_rule(q,S):return frozenset(x for x in range(q) if (S+x)%3!=0)

def one(q,s,a):
 H=face(dense(q,0),0,0)
 maps=[]
 for i in range(2):
  deg=Counter(p[i] for p in H)
  maps.append({x:y for k in range(3) for x,y in zip([x for x in range(q) if deg[x]==k],[y for y in range(q) if f(q,s+y)==k])})
 H={(maps[0][x],maps[1][y]) for x,y in H}
 Z=[x for x in range(q) if f(q,s+x)==0]; B=[x for x in range(q) if f(q,s+x)==1]
 E={(x,Z[(i+j)%len(Z)]) for i,x in enumerate(Z) for j in (0,1)}
 # extend the forbidden partial matching on B to a permutation, then rotate
 bad={x:y for x,y in H if x in B and y in B}
 assert len(set(bad.values()))==len(bad)
 bad.update(zip([x for x in B if x not in bad],[y for y in B if y not in bad.values()]))
 E|={(x,bad[B[(i+1)%len(B)]]) for i,x in enumerate(B)}
 assert len(E)==q-1 and not H&E
 return {(a,x,y) for x,y in H}|{(z,x,y) for z,(x,y) in zip([z for z in range(q) if z!=a],sorted(E))}

def two(q,s,a):
 t=(a-s)%q; b,c=[x for x in range(q) if x!=t][:2]
 z=[a]+[x for x in range(q) if x!=a]
 if f(q,s)==2:
  return {(a,a,t),(a,a,b),(z[1],z[1],t)}|{(j,j,x) for j,x in zip(z[2:],[x for x in range(q) if x not in (t,b)])}
 return {(a,a,t),(a,z[1],b),(z[1],a,c),(z[2],z[2],t)}|{(j,j,x) for j,x in zip(z[3:],[x for x in range(q) if x not in (t,b,c)])}

def three(q,a):
 b=(a+1)%q
 return {(a,a,b),(a,b,a),(b,a,a)}|{(x,x,x) for x in range(q) if x not in (a,b)}

def check_local(q):
 r=q//3; c=Counter(); miss=Counter()
 assert Counter(f(q,x) for x in range(q))==Counter({0:r,1:r-1,2:r+1})
 # Original P: complement of pair projections consists of equal residue classes.
 D=[u for u in range(q) if u%3]; U=[u for u in D if u%3==1]+[2]
 L={(u,2*u%q) for u in D}|{(u,(2*u+3)%q) for u in U}
 P={(x,(x+u)%q,(x+v)%q) for x in range(q) for u,v in L}
 PP=[{tuple(p[j] for j in range(3) if j!=i) for p in P} for i in range(3)]
 for i in range(3):assert PP[i]=={(x,y) for x,y in product(range(q),repeat=2) if x%3!=y%3}
 for p in product(range(q),repeat=3):
  e=sum(tuple(p[j] for j in range(3) if j!=i) not in PP[i] for i in range(3))
  assert e!=2
 c['P_triples']=q**3
 # provisional OA rule from one ordinary extension with fixed symbol 0;
 # provisional AA rule from AAA with the third special fixed at a.
 refOA={(a,S):proj(face(one(q,S,a),1,0)) for a,S in product(range(q),repeat=2)}
 for s in range(q):
  S=dense(q,s); assert len(S)==q*(q+1)
  for i,u in product(range(3),range(q)):
   H=face(S,i,u); assert stats(H)==(q+1,2*r,2*r)
   assert proj(H)==(oo_rule(q,s+u),)*2;c['OOO_OO']+=1
   for k in range(2):
    dg=Counter(p[k] for p in H)
    assert Counter(dg[x] for x in range(q))==Counter({0:r,1:r-1,2:r+1})
 for s,a in product(range(q),repeat=2):
  S=one(q,s,a);assert len(S)==2*q
  for i,u in product(range(3),range(q)):
   H=face(S,i,u);c['OOA_faces']+=1
   if i==0:
    assert stats(H)==((q+1,2*r,2*r) if u==a else (1,1,1))
    if u==a:assert proj(H)==(oo_rule(q,s),)*2;c['OOA_anchor']+=1
   else:
    assert stats(H)==(2,1 if f(q,s+u)==2 else 2,2)
    c['OOA_OA']+=1;miss['OOA_OA']+=proj(H)!=refOA[a,(s+u)%q]
  S=two(q,s,a);assert len(S)==q+1;t=(a-s)%q
  for i,u in product(range(3),range(q)):
   H=face(S,i,u);c['OAA_faces']+=1
   if i<2:
    assert stats(H)==((2,1 if f(q,s)==2 else 2,2) if u==a else (1,1,1))
    if u==a:c['OAA_OA']+=1;miss['OAA_OA']+=proj(H)!=refOA[a,s]
   else:
    assert stats(H)==((2,2,2) if u==t else (1,1,1))
    if u==t:c['OAA_AA']+=1;miss['OAA_AA']+=proj(H)!=proj(face(three(q,a),0,a))
 for a in range(q):
  S=three(q,a);assert len(S)==q+1
  for i,u in product(range(3),range(q)):
   H=face(S,i,u); assert stats(H)==((2,2,2) if u==a else (1,1,1));c['AAA_faces']+=1
   if u==a:assert proj(H)==proj(face(three(q,a),0,a))
 # neutral representatives (not a globally coupled rule)
 S={(x,x,x) for x in range(q)}
 for typ in range(4):
  for i,u in product(range(3),range(q)):
   assert stats(face(S,i,u))==(1,1,1);c['neutral_faces']+=1
 print('q',q,'checks',dict(c),'provisional mismatches',dict(miss))

def obstruction(q):
 # check all anchors, all lines i with f(s_i)!=2, all other line values.
 # the code tests the exact finite combinatorial premises of the forced contradiction,
 # not a purported construction of an impossible global set.
 n=q-1; counts=Counter()
 for a in range(q):
  p=tuple(x for x in range(q) if x!=(-a)%q)
  assert len(p)==n and sum(p)%q==a and len(set(p))==n
  D=[j for j in range(n) if f(q,a-p[j])==2]
  assert D
  for i in range(n):
   if i in D:continue
   counts['i']+=1
   # choose a witness j for p; for each v!=p on line choose j(v)
   j=D[0];assert j!=i
   V=[]
   for u in range(q):
    if u==p[i]:continue
    v=list(p);v[i]=u;sv=sum(v)%q
    assert sv!=a
    assert any(f(q,sv-v[k])==2 for k in range(n) if k!=i)
    V.append(u);counts['v']+=1
   # exactly two U_z positions; if neither p then two forced anchor in OAA,
   # if one p then forced anchor in OOA i,j,z. No other case.
   for x,y in combinations(range(q),2):
    counts['2_subsets']+=1
    if p[i] not in (x,y):assert x in V and y in V;counts['OAA_conflict']+=1
    else:assert j in D and (y if x==p[i] else x) in V;counts['OOA_conflict']+=1
 print('q',q,'obstruction',dict(counts),'box bound',1+2*n,'> 9')

def actual(q,kind):
 rng=random.Random(20261208+q); Q=list(product(range(q),repeat=4))
 S={p for p in Q if (sum(p)%q==0 if kind=='K2' else rng.random()<0.28)}
 # exact faces directly, and via every 3-slice extension
 F=defaultdict(set)
 for p in S:
  for i,j in combinations(range(4),2):
   k,l=[k for k in range(4) if k not in (i,j)]
   F[i,j,p[k],p[l]].add((p[i],p[j]))
 assert len(F)==6*q*q
 N=0;bad=0; C=0; lines={}
 # For a projection value, record the corresponding nonempty-line indicator.
 for (i,j,a,b),H in F.items():
  k,l=[k for k in range(4) if k not in (i,j)]
  for axis,other,pos in [(i,j,1),(j,i,0)]:
   vals=proj(H)[pos]
   for u in range(q):
    fixed={k:a,l:b,other:u};key=(axis,tuple(fixed[t] for t in range(4) if t!=axis))
    hit=u in vals
    if key in lines:assert lines[key]==hit
    lines[key]=hit
 assert len(lines)==4*q**3
 for i,j in combinations(range(4),2):
  k,l=[k for k in range(4) if k not in (i,j)]
  for a,b in product(range(q),repeat=2):
   H=F[i,j,a,b];P=proj(H)
   # direct restrictions of the two 3-slices
   for fixed,value,other,u in [(k,a,l,b),(l,b,k,a)]:
    J={(p[i],p[j]) for p in S if p[fixed]==value and p[other]==u}
    assert proj(J)==P;N+=1
   if stats(H)!=(q+1,2*q//3,2*q//3):bad+=1
   if stats(H)!=(1,1,1):C+=1
 print('q',q,kind,'points',len(S),'faces',len(F),'M3P comparisons',N,'line indicators',len(lines),'not C-active-OO',bad,'not singleton',C)

for q in (9,15):
 check_local(q);obstruction(q)
 for kind in ('K2','random'):actual(q,kind)
```

### 4.2 Tatsächlich erzeugter Rohoutput

```text
q 9 checks {'P_triples': 729, 'OOO_OO': 243, 'OOA_faces': 2187, 'OOA_anchor': 81, 'OOA_OA': 1458, 'OAA_faces': 2187, 'OAA_OA': 162, 'OAA_AA': 81, 'AAA_faces': 243, 'neutral_faces': 108} provisional mismatches {'OOA_OA': 1377, 'OAA_OA': 150, 'OAA_AA': 68}
q 9 obstruction {'i': 40, 'v': 320, '2_subsets': 1440, 'OOA_conflict': 320, 'OAA_conflict': 1120} box bound 17 > 9
q 9 K2 points 729 faces 486 M3P comparisons 972 line indicators 2916 not C-active-OO 486 not singleton 486
q 9 random points 1777 faces 486 M3P comparisons 972 line indicators 2916 not C-active-OO 486 not singleton 486
q 15 checks {'P_triples': 3375, 'OOO_OO': 675, 'OOA_faces': 10125, 'OOA_anchor': 225, 'OOA_OA': 6750, 'OAA_faces': 10125, 'OAA_OA': 450, 'OAA_AA': 225, 'AAA_faces': 675, 'neutral_faces': 180} provisional mismatches {'OOA_OA': 6525, 'OAA_OA': 430, 'OAA_AA': 204}
q 15 obstruction {'i': 126, 'v': 1764, '2_subsets': 13230, 'OOA_conflict': 1764, 'OAA_conflict': 11466} box bound 29 > 9
q 15 K2 points 3375 faces 1350 M3P comparisons 2700 line indicators 13500 not C-active-OO 1350 not singleton 1350
q 15 random points 14126 faces 1350 M3P comparisons 2700 line indicators 13500 not C-active-OO 1350 not singleton 1350
```

**Status: Beweis (Interpretation).** Alle 243 bzw. 675 OOO-Ebenenvergleiche und alle 81 bzw. 225 OOA-Ankervergleiche sind exakt erfolgreich. Die provisorischen OA-/AA-Regeln scheitern, während sämtliche lokalen Kennzahlen stimmen. Alle 1.440 bzw. 13.230 Zweiermengen des G3-Tests fallen in genau einen der beiden Widerspruchsfälle. Die beiden echten Kontrollmengen bestehen alle M3P-Vergleiche. Die Zahlen des Blocklemmas ergeben 17>9 bzw. 29>9. Keine der endlichen Rechnungen wird als Ersatz für einen asymptotischen Beweis verwendet.

## 5. Abbruch und Übergabe

**Status: Beweis.** Ein Durchgang abgeschlossen. Teilfrage 1: konstruktiv Ja für die verlangte OO-Projektionsregel bei geänderter OOO-Bauart; Nein für die unveränderte P-Familie (G1). Teilfrage 2: striktes Nein für die gesamte konkrete C-Flächentabelle (G3), sogar bei beliebigen dichten OOO-Profilen innerhalb dieser Architektur. Kein universelles Nein und kein vollständiges Ja für M3P. Die im Auftrag verlangte stärkere Disjunktion ist damit nicht entschieden; kein zweiter Durchgang und keine Ausweichbehauptung einer neuen Untergrenze.

**Status: Skizze (offene Frage in einem Satz).** Kann ein M3P-Gegenkonto mit d=O(q^(q−2)) und ρ̄≤λ<3 die Zweier-/Singleton-Architektur an den Sonderachsen so ändern, dass es die Fortpflanzung aus G3 umgeht, ohne die globalen Überschuss- und Anschlussbudgets zu verletzen?

**Prüfpriorität für die Gegenlese:** (i) globale Geradenindikatoren aus M3P, (ii) exakte Singleton-Weitergabe in G3, Schritt II(b), insbesondere der Wechsel der freien Sonderachse, (iii) die Auswahl eines gewöhnlichen Tupels mit q−1 verschiedenen Werten und die Fallabdeckung in Schritt III, (iv) Komponenten- und Radius-1-Zählung in G1. Die Entscheidung für die alternative Summenregel und das konkrete f in §2.3 ist eine eigene Konstruktionswahl; G3 hängt von ihr nicht ab.

**Offen: M3P als Ordnungsbarriere ist nicht entschieden; das gesamte C-Konto ist ausgeschlossen, aber weder ein vollständiges alternatives Gegenkonto noch ein robustes Verbot aller dichten Konten und damit keine neue Schranke für echte Arrays ist bewiesen.**
