# Stärke 5 – Körperabstieg, Sekantenmomente und die Baer-Paar-Kopplung

**Ergebnis zuerst.** Ein wesentlich kleinerer **typenunabhängiger** Körperblock genügt. Für einen Pseudo-Bogen aus 49 zweidimensionalen F₇-Unterräumen in F₇⁶ gilt bezüglich *jeder* eingebetteten Kopie K = F₄₉:

> Entweder sind alle 49 Komponenten K-linear, oder höchstens **25** sind K-linear.

Das gilt schon für die isolierte additive Fastebene, ohne Annahme über ihre Sternspreizungen. In einem hypothetischen Stärke-5-Code fällt also bereits ein kohärenter Körperblock mit **26** Komponenten (bisher 36 in der Kettenanalyse, 41 für die isolierte Fastebene). Die kritischen Zahlen 26 und 27 brauchen unterschiedliche Schritte. Bei 27 erzwingen die gemeinsamen Sekantenmomente exakt elf Paare von Fremdkomponenten. Das Transportieren ihrer Baer-Teilgeraden über sämtliche 27 Blocksterne kostet mehr Wiederholungen, als geometrisch möglich sind. Keine André-Annahme und kein Spreizungskatalog.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz F2: Außengewicht auf freien Punkten, höchstens zwei Fremdkomponenten pro K-Punkt | H/N | h=2, beliebige Pseudo-Bögen, jede Körperstruktur |
| Satz M2: exakte erste und zweite Sekantenmomente und ganzzahliger Restpreis | H/N | PG(2,q), keine Ebenentypannahme |
| Satz LP: universeller Preis vieler fremder K-Trägerlinien, inkl. Doppelstellen und Einzelstellen | H/N | h=2; auch bei unvollständigen Pseudo-Bögen |
| Alle nichtvollen Körperblöcke b≥28 fallen für q=49; b=26 fällt ebenfalls | H/N | q-elementiger Pseudo-Bogen, nur DD |
| Bei b=27 bleiben genau 11 vollständig doppelt belegte Baer-Teilgeraden auf 11 fremden Trägerlinien | H/N | q=49, noch ohne Spreizungsergänzung |
| Satz BP: Baer-Paar-Systeme mit L≥2 und b>(q+1)/2 in einem q-elementigen Pseudo-Bogen unmöglich; Anwendung b=27 | H/Ü/N | q=p², p ungerade, Defizienz-2-Ergänzung; Handherleitung |
| **Korollar 26:** b≥26 ⇒ gesamter 49er-Pseudo-Bogen K-linear. Auch Pseudo-Ovale mit 50 Elementen. | H/Ü/N | keine Familienannahme; auch b≥16 bei q=25 für 25er/26er |
| Satz Asym: Nichtvolle K-Blöcke in q-elementigen Pseudo-Bögen haben b≤(2+o(1))p^{3/2} | H | q=p², p→∞; nur DD |
| Körperendomorphismus-Preis: ≥24 nichtinvariante Komponenten, jede kostet Rang 2; Summe ≥48 | H/Ü | jede Fastebene eines hypothetischen additiven Stärke-5-Codes q=49 |
| Satz CK: zwei verschiedene Körperalgebren besitzen höchstens p+1 gemeinsame Codekomponenten; exakter Kommutatortest in Viererrahmen | H/N | h=2; kleinere und volle Pseudo-Bögen |
| Satz J5: zehn kohärente Paarquotienten zusammen höchstens 320 sichtbare K-Komponenten; mindestens einer ≤32 | H/Ü/N | vollständiger Stärke-5-Code q=49, gemeinsame Sechs-Anker-Gauge |
| Erzwingung eines K mit ≥26 Blockkomponenten aus den vollständigen Transportgleichungen | offen (V) | genaue Hürde §8 |

**Lesestand.** Die Arbeitsgrundlage wurde bei main nach #921 (1494e581be27ac8f81149eb63b09018335b6b57f) gelesen; beim Abschluss nach #923 ist [main cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119](https://github.com/Justus42/covering-arrays-theory/commit/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119) der geprüfte Stand. Nr. 458/Nachträge 409–411 umfassen insbesondere die Kettenanalyse und Gegenlesung der Dickson-Berichte. Hier verwendet werden vor allem Nr. 358/359, 360/364, 403 sowie die Wörterbuch- und Bruck-Eingänge aus STAERKE5_ADDITIV_FABLE.md; vgl. STAERKE5_ADDITIV49_KETTE_DOT.md §1, §3. D34 aus §3.1 ist der Vergleich, aber kein Eingang der neuen Blockschranke.

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. Eigene Herleitungen und Prüfprogramme, noch keine unabhängige Fremdgegenlese; Lean nicht ausgeführt. Nur gelesen, keine Änderung am Repo.

## 1. Was der Methodenpilot tatsächlich übernimmt

[Ü] Peter Scholze, [Shtukas over Spec(Z): Ein Jugendtraum](https://people.mpim-bonn.mpg.de/scholze/Jugendtraum.pdf), Dezember 2026, Definition 2.1, Satz 2.2, Lemma 2.4 (Frobenius-Abstieg), §3 Satz 3.1 (Verklebung), §4.4 (ausdrücklich ein Forschungsprogramm), §7 (Transmutation). Gelesen wurden diese relevanten Stellen, nicht das vollständige Manuskript gegengelesen. Ergänzend [Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), §1. Keine Anwendung eines neuen schwierigen Shtuka-Satzes beansprucht.

[H] Der hier fruchtbare Transfer ist bescheidener: Halte die Körperstruktur als *zusätzliche globale algebraische Struktur* fest, statt jede lokale Ebene unabhängig zu klassifizieren. Ein 2D-Codepunkt trägt entweder diese Struktur oder nicht. Die nichttragenden Punkte lassen sich als tatsächliche Baer-Teilgeraden im selben K-Projektivraum verfolgen. Insbesondere transportiert man **dieselben** Fremdkomponenten durch alle lokalen Quotienten, nicht separat gewählte Markierungen. Dieser zweite Schritt ist im Grenzfall b=27 entscheidend.

[Ü] Vorarbeiten im Repo: Satz R* / P aus STAERKE5_REGULAERE_TRAEGER_DOT.md, Satz T / F / N aus STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md, Normalform G/CT/MR/W aus STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md. Nr. 413, Satz G über sekantenfreie Baer-Teilgeraden, liefert mit **einer** Fremdkomponente lokal b≤40. Die neue Rechnung über sämtliche Fremdkomponenten ist nicht die Kegelschnitthüllkurve von Nr. 413 und benötigt deren Größenvoraussetzung nicht. Eine externe Neuheitswache wäre vor Einreichung nötig; es gibt einschlägige Arbeiten über elementare Pseudo-Ovale, etwa [Penttila–Van de Voorde 2013](https://doi.org/10.1016/j.ffa.2013.03.002) (Abstract gelesen: ein vollständig desarguesscher einzelner induzierter Spread als Eingang) und [On additive MDS codes with linear projections](https://www.sciencedirect.com/science/article/pii/S1071579723000977) (Abschnitte zur Pseudo-Bogen-Geometrie gesichtet). Keine Prioritätsbehauptung aus dieser Stichprobe.

## 2. Körperstruktur und gemeinsames Außengewicht

[H] Schreibe allgemeiner k=Fₚ, K=Fₚ², q=p². Die Herleitungen gelten ebenso für k=F_s mit s eine ungerade Primzahlpotenz, wenn man überall p durch s ersetzt. V=K³ (als k-Raum 6-dimensional). Ein Pseudo-Bogen A besteht aus n zweidimensionalen k-Räumen U, je drei direkte Summe V. Für die Hauptanwendung n=q.

Fixiere eine beliebige K-Struktur auf V (eine unital eingebettete Körperalgebra in End_k(V)). Sei B die Menge **aller** K-invarianten Komponenten von A. Diese sind K-Geraden im Vektorraum, also Punkte eines gewöhnlichen Bogens B⊂PG(2,K). Schreibe b=|B|, m=n−b. Wähle keine neue K-Struktur für die anderen Sterne.

Für U∉B hat KU, die K-lineare Hülle von U, Dimension 2 über K. Sei ℓ_U deren projektive Gerade. Die p+1 projektiven k-Punkte von U liefern p+1 verschiedene K-Punkte

    P(U) = {K v : 0≠v∈U} ⊂ ℓ_U .

Andernfalls lägen zwei k-unabhängige Vektoren in einer K-Geraden und U wäre selbst K-invariant. In einer k-Basis u,v von U (auch K-unabhängig) ist P(U) die Baer-Teilgerade mit homogenen Koordinaten [a:b]∈PG(1,k).

Sei F die Menge der Punkte z von PG(2,K), die nicht auf einer Sekante von B liegen und nicht zu B gehören (b≥3).

**Satz F2.** P(U)⊂F. Jeder z∈F kann zu höchstens zwei verschiedenen P(U) gehören. Folglich

    |F| ≥ ceil(m(p+1)/2).                            (F2)

*Herleitung.* Wäre Kv mit v∈U\0 auf einer Sekante zweier Blockpunkte Kx,Ky, dann läge v in Kx⊕Ky; die drei ursprünglichen k-Komponenten wären nicht direkt. Liegt z in drei verschiedenen P(U), so liefern die drei U nichtnullige k-Vektoren in derselben zweidimensionalen k-Komponente z. Diese drei Vektoren sind abhängig, auch das widerspricht DD. Zwei gehören durchaus vor; siehe §7. □

[H] Werden alle K-Punkte von P(U) mit ihrer Multiplizität 1 oder 2 in F aufgezählt, dann gilt: Wenn f=|F| und alle freien Punkte belegt wären, wäre die Zahl der Einzelstellen s=2f−m(p+1). **Im Allgemeinen** können freie Punkte unbesetzt sein! Deshalb ist s lediglich eine obere Schranke für die Zahl wirklich einfach belegter Punkte. Alle folgenden Abzüge verwenden s ausschließlich als obere Schranke. Wenn f=m(p+1)/2 gilt, ist dagegen jeder freie Punkt exakt doppelt belegt. Ausgeschrieben: 2f−m(p+1)=n_1+2n_0, wobei n_0,n_1 die Zahl null- bzw. einfach belegter freier Punkte bezeichnen.

[H] Weitere einfache Geometrie:
- ℓ_U enthält höchstens einen Punkt von B; zwei würden DD verletzen.
- Liegt X∈B auf ℓ_U, dann ist U⊕X=KU. Kein anderes Fremd-U' darf irgendeinen K-Punkt von P(U) teilen, denn U' müsste KU treffen. Eine solche Komponente verbraucht also p+1 Einzelstellen. Sie heißt hier tangential.
- Liegen zwei Fremdkomponenten U,U' auf derselben Trägerlinie ℓ, dann ist ihr k-Summenraum der ganze 4D-Raum Kℓ. Keine dritte Codekomponente (auch kein Blockpunkt) trifft ihn. Insbesondere können auf ℓ höchstens zwei Fremdkomponenten liegen und kein drittes P(U'') hat einen Punkt auf ℓ. Solche Linien sind äußer zu B.

## 3. Sekantenmomente und der Trägerlinienpreis ohne Hüllkurve

### 3.1 Satz M2: zwei exakte Momente

[H] Für z außerhalb B sei μ(z) die Zahl der Sekanten von B durch z. Es gibt N=q²+q+1−b Punkte außerhalb B. Setze

    S = binom(b,2)(q−1),
    T = S + 6 binom(b,4).

Dann gilt Σ_z μ(z)=S und Σ_z μ(z)²=T.

Jede Sekante enthält genau zwei Blockpunkte und q−1 Außenpunkte. Je zwei verschiedene Sekanten schneiden sich außerhalb B genau dann, wenn ihr Paar von Endpunkten disjunkt ist; pro Vierermenge sind es drei ungeordnete Sekantenpaare. Das zählt Σ binom(μ,2)=3 binom(b,4).

[H] Cauchy-Schwarz auf den N−f Punkten mit μ>0 liefert

    f ≤ N − S²/T
      = (m+2)(m²+3m+q²−q+2)/(b²−5b+2q+4),          (M)
       wenn n=q, m=q−b.

Wichtiger bei q=49 ist das ganzzahlige Moment. Setze c=floor(T/S)≥1. Definiere die nichtnegative Energie

    E = Σ_{μ(z)>0} (μ(z)−c)(μ(z)−c−1)
      = T − (2c+1) S + c(c+1)(N−f).                (ME)

Denn für jeden ganzzahligen Wert ist das Produkt zweier aufeinanderfolgender Zahlen nichtnegativ. Somit

    f ≤ Fmax = N − ceil(((2c+1)S−T)/(c(c+1))).       (MI)

Dies ist kein Gleitkommafilter; alle anschließenden Zahlen sind ganzzahlig.

[H] **Asymptotischer Schluss für volle q-Bögen.** Falls m>0, wähle bei b≥3 einen Blockpunkt X nicht auf dem Träger ℓ_U einer Fremdkomponente. Die p+1 Punkte P(U) liefern p+1 verschiedene Tangenten durch X; daher p+1≤q+2−b=m+2 und m≥p−1. Zusammen mit (F2),(M):

    (p+1)/2 ≤ (1+2/m) (m²+3m+q²−q+2) / (b²−5b+2q+4).

Für p→∞ gilt m≥p−1, der Zähler nach Ausklammerung ≤(2+o(1))q². Für b→∞ ist der Nenner ≥(1−o(1))b². Also b²≤(4+o(1))p³, d. h. b≤(2+o(1))p^{3/2}. Bounded b erfüllen das ohnehin. Damit gibt es asymptotisch eine viel stärkere globale Körperblockschwelle als q−p−2, obwohl **keine** Spreizung als André, Hall oder regulär angenommen wird.

### 3.2 Satz LP: Preis aller äußeren Trägerlinien

[H] Unter den m Fremdkomponenten seien a tangential (Träger enthält Blockpunkt). Schreibe s=2f−m(p+1) wie oben. Dann 0≤a≤floor(s/(p+1)). Die übrigen h=m−a Komponenten liegen auf L verschiedenen äußeren Trägerlinien, wobei ceil(h/2)≤L≤h. Unter den L Linien sind genau u=2L−h einfach (eine Fremdkomponente) und h−L doppelt belegt.

Sei

    D = binom(b,2) − (c+1)(q−p).

Auf jeder äußeren Trägerlinie ℓ gilt Σ_{z∈ℓ} μ(z)=binom(b,2), weil jede Sekante ℓ genau einmal trifft. Auf ℓ liegen mindestens p+1 freie Punkte. Höchstens q−p Punkte tragen μ>0. Setze e(z)=max(μ(z)−c−1,0) für μ>0. Deshalb Σ_{ℓ} e(z)≥max(D,0).

Sei r(z) die Zahl der L äußeren Träger durch z. Dann ist

    Σ_{μ>0} r(z)e(z) ≥ L max(D,0).

Für ganze e,r≥0 gilt 2re≤e(e+1)+r(r−1), weil (e−r)(e−r+1)≥0. Zudem e(e+1)≤(μ−c)(μ−c−1). Sei P_F die Anzahl ungeordneter Paare dieser L Linien, die sich in F schneiden. Andere Schnitte können nicht in B liegen. Daher Σ_{μ>0} binom(r(z),2)=binom(L,2)−P_F. Summieren ergibt

    E ≥ 2( L max(D,0) − binom(L,2) + P_F).           (LP)

Dies zählt gemeinsam die Energie aller Trägerlinien statt die grobe Schranke für jede Linie einzeln. Am Rand b=26,27 ist D positiv.

[H] Zwei zusätzliche **ganzzahlige** Bedingungen an P_F:

    s' = s − a(p+1),
    s' ≥ u max(p+2−u,0),
    P_F ≥ max(0, ceil((u(p+1)−s')/2)).               (LP+)

Eine auf einer einfach belegten äußeren Linie liegende Fremdkomponente kann ihre Baer-Punkte nicht mit Komponenten tangentialer Träger teilen (dort alle Einzelstellen), und nicht mit einer Komponente doppelt belegter Träger (dort verbietet DD jedem Dritten die Linie). Mit jeder der übrigen u−1 einfach belegten Linien kann sie höchstens einen Punkt teilen. Dadurch entstehen für u Linien mindestens u max(p+2−u,0) Einzelstellen außerhalb der tangentialen. Die übrigen mindestens u(p+1)−s' Doppelzählungen zählen jede gemeinsame Stelle zweimal. Zwei verschiedene Linien können höchstens einen Punkt gemeinsam haben. Mit möglicherweise unbesetzten freien Punkten bleibt die Ungleichung gültig, da s' die Zahl der verbleibenden Einzelstellen nur nach oben abschätzt.

### 3.3 Schwellen aus F2, MI, LP und LP+

[N] Exakte Zahlen (bounds.py). Maximalwert bedeutet **nur** „durch diese Zahlenbedingungen nicht ausgeschlossen“, kein Existenzbeleg. Das Programm prüft jede größere b-Stufe, keine Monotonieannahme:

| p | Max b<q nach F2+MI | Max b<q nach LP/LP+ | endgültige hier gezeigte Obergrenze nichtvoller Blöcke |
|---:|---:|---:|---:|
|5|18|15|15|
|7|27|27|**25** (§4)|
|11|56|54|54|
|13|73|72|72|
|17|112|111|111|
|19|134|134|134|
|23|181|181|181|
|29|262|262|262|
|31|291|290|290|

Für p=5 wird b=16,…,24 durch dieselben integeren Ungleichungen ausgeschlossen (keine Bruck-Ergänzung benötigt). Für p=7 genügt F2+MI allein für b=28,…,48. Die Stufen 26 und 27 sind interessant, da der Zweitmoment allein sie offen lässt.

## 4. Der 49er-Rand: 26 und 27

### 4.1 b=26: reine Energie

[H/N] q=49, m=23, N=2425, S=15600, T=105300, c=6, D=31. F2 und MI geben 92≤f≤103. An f=92 ist E=486, und je zusätzlich freiem Punkt sinkt E um 42. Die Zahl der Einzelstellen s=2f−184 ist ≤22; also a≤2, h≥21, L≥11, L≤23. Auf diesem ganzen L-Intervall gilt

    E ≥ 2(31L − binom(L,2)) ≥ 572 > 486.

Widerspruch, ohne irgendwelche weiteren Eingänge.

### 4.2 b=27: exakt elf Fremdpaare

[H/N] m=22, N=2424, S=16848, T=122148, c=7, D=15. Es gilt 88≤f≤92 und

|f|88|89|90|91|92|
|---|---:|---:|---:|---:|---:|
|E|244|188|132|76|20|
|s (höchstens Einzelstellen)|0|2|4|6|8|

a≤1, L≥11, L≤22. Auf diesem Intervall liefert LP bereits E≥min_L 2(15L−binom(L,2))=198. Also f=88, E=244 und s=0. Jeder freie Punkt ist nun wirklich exakt doppelt belegt. Alle Trägerlinien sind äußer (a=0).

Stehen zwei Komponenten auf derselben Linie, müssen ihre Baer-Teilgeraden übereinstimmen, denn keine dritte darf diese Linie treffen; sonst gäbe es Einzelstellen. Sind u einfach belegte Linien vorhanden, so müssen alle acht Baer-Punkte jeder solchen Linie mit jeweils anderen einfachen Linien geteilt werden. Daher u≥9, und weil u=2L−22 gerade ist, u≥10 bzw. L≥16. P_F≥4u. Für L=16,…,22 ist

    2(15L−binom(L,2)+4(2L−22)) ≥ 320 >244.

Also u=0, L=11: alle 22 Fremdkomponenten zerfallen in elf Paare auf elf verschiedenen äußeren Trägerlinien. Auf jeder Linie ist die gemeinsame Baer-Teilgerade acht Punkte groß. Die elf Baer-Teilgeraden sind paarweise disjunkt; die Schnittpunkte der Trägerlinien liegen auf keiner der beiden Baer-Teilgeraden. Das ist bei b=27 die einzige nicht ausgeschlossene Zahlenlage; es ist **keine** Konstruktion.

### 4.3 Zwei geometrische Grundlagen für echte gemeinsame Projektionen

[H] (i) Zwei verschiedene Baer-Teilgeraden in PG(1,K) haben höchstens zwei gemeinsame Punkte: drei verschiedene Punkte bestimmen eine eindeutige Baer-Teilgerade (per projektiver Normierung auf 0,1,∞). Für festes p wurde die Aussage zusätzlich an allen p(p²+1) Baer-Teilgeraden geprüft.

(ii) **Zentrenlemma C.** Seien ℓ₁≠ℓ₂ K-Geraden mit Baer-Teilgeraden P₁,P₂ und O=ℓ₁∩ℓ₂∉P₁∪P₂. Die Zentren X außerhalb der beiden Linien, deren Zentralprojektion ℓ₁→ℓ₂ das ganze P₁ auf P₂ abbildet, liegen auf *einer K-Geraden*. Insbesondere höchstens zwei Zentren in einem gewöhnlichen Bogen.

*Herleitung (Frobenius-Abstieg).* Jede Baer-Teilgerade P_i hat eine eindeutige projektive Frobenius-Involution τ_i ihrer K-Geraden, deren Fixpunktmenge P_i ist. Normiere P_i auf PG(1,k), dann ist τ_i die koordinatenweise p-Potenz. Die Wahl der Normierung ist irrelevant: eine Projektivität, die PG(1,k) mengenweise erhält, liegt in PGL₂(k), da ihre Wirkung auf drei Standardpunkte durch ein Element von PGL₂(k) eindeutig bestimmt ist. Sie kommutiert mit Frobenius. Eine Projektivität von ℓ₁ nach ℓ₂ mit P₁↦P₂ konjugiert also τ₁ nach τ₂. Die Perspektivität π_X fixiert O, daher π_X(τ₁(O))=τ₂(O). Beide Punkte sind verschieden von O und voneinander. Folglich liegt X auf der Verbindungsgeraden τ₁(O)τ₂(O). □

Das ist die relevante Abstiegsbedingung: die geometrische Kopplung folgt aus der Fixpunktstruktur, nicht aus den Größen einzelner Spreizungen.

[N] geometry.py rechnet dies zusätzlich an drei verschiedenen Kreispaaren beider Ordnungen nach. Mit O als Fernpunkt sind die Baer-Teilgeraden, die O nicht enthalten, Normkreise. Jede getestete Kreisposition besitzt genau p+1 Perspektivzentren, alle auf der vorhergesagten Geraden. Das bestätigt auch, dass eine behauptete Eindeutigkeit des Zentrums falsch wäre.

### 4.4 Satz BP: die gemeinsame Baer-Paar-Kopplung

[H/Ü] Allgemein q=p² ungerade: Angenommen, ein q-elementiger Pseudo-Bogen habe einen K-Block B von b Punkten, und seine m=q−b>0 übrigen Komponenten seien sämtlich in L=m/2 Paaren wie in §4.2 angeordnet: zwei pro äußerer K-Trägerlinie mit derselben Baer-Teilgeraden. Die L Linien sind verschieden. Wir verwenden die **übernommene** Defizienz-2-Ergänzung aus Bruck / Lemma 1 in STAERKE5_ADDITIV_FABLE: Der Quotient nach jeder der b Blockkomponenten X ist eine partielle Spreizung aus q−1 Komponenten in 4D über k und ergänzt sich mit genau zwei 2D-Räumen zur vollen Spreizung. Für q=49 ist dieser Eingang im Repo bereits verwendet. Die folgende Rechnung setzt keine Typannahme über diese Ergänzung.

Im Quotienten V/X ist K wieder ein Körperendomorphismus. Die b−1 übrigen Blockpunkte werden zu K-Richtungen und besetzen diese vollständig: p+1 projektive k-Punkte je Richtung. Jede äußere Trägerlinie wird durch die K-lineare Quotientenabbildung (X liegt nicht auf ihr) bijektiv auf PG(1,K) abgebildet. Somit besetzen die beiden Komponenten des Paares genau dieselbe projizierte Baer-Teilgerade, je zwei k-Punkte pro K-Richtung. Es sind verschiedene k-Punkte, weil die beiden Komponenten im Quotienten disjunkt sind (DD). Der von den echten Fremdkomponenten besetzte Teil einer nicht schon durch B belegten K-Richtung hat also **gerade** Kardinalität.

Die zwei Ergänzungskomponenten können K-linear oder nicht K-linear sein. Da p+1 gerade ist, muss auch ihre gemeinsame Restbelegung je Richtung gerade sein. Deshalb:

- Sind sie beide K-linear, belegen sie zwei neue Richtungen ganz. Auf den übrigen Richtungen liegen die L projizierten Baer-Teilgeraden (mit Vielfachheiten); jede benutzte Richtung ist exakt (p+1)/2-mal belegt.
- Ist eine nicht K-linear, so ist auch die andere nicht K-linear, und ihre beiden Baer-Teilgeraden in PG(1,K) sind identisch: andernfalls gäbe es eine Richtung mit ungerader Restbelegung. Man fügt diese zusätzliche Baer-Teilgerade als **eine** Kopie hinzu. Nun gibt es L+1 Baer-Teilgeraden, wieder mit konstanter Überdeckungszahl (p+1)/2 auf allen benutzten Richtungen.

Angenommen, eine dieser projizierten Baer-Teilgeraden komme nur einmal vor. Auf jedem ihrer p+1 Punkte müssen noch (p−1)/2 weitere Kopien liegen. Ihre Summe der Durchschnitte mit allen übrigen Kopien wäre also

    (p+1)(p−1)/2 = (q−1)/2.

Da eine einmal vorkommende Baer-Teilgerade jede andere in höchstens zwei Punkten trifft, ist die Summe ≤2L, sogar ≤2(L−1) im ersten Lochfall. Falls b>(q+1)/2, ist 2L=q−b<(q−1)/2. **Also kommt jede projizierte Teilgerade mindestens zweimal vor.**

Im ersten Lochfall gibt es mindestens floor(L/2) gleich projizierte Paare von *ursprünglichen* Baer-Teilgeraden. Im zweiten Lochfall streicht man die Lochpaar-Kopie; danach gibt es höchstens eine einmal vorkommende Teilgerade, also ebenfalls mindestens floor(L/2) gleich projizierte Paare (eine Gruppe mit r≥2 liefert binom(r,2)≥r/2; bei L ungerade ist der Fall mit einer einzelnen Kopie genau floor(L/2)). Im Fall L=1 ist schon die erste Nichtsingletonforderung unmöglich bzw. kann im zweiten Lochfall der eine tatsächliche und das Lochpaar identisch sein; die nachfolgende Zählung braucht L≥2.

Für jedes der binom(L,2) ursprünglichen Paare darf nach Zentrenlemma C die Gleichheit an höchstens zwei Blockpunkten eintreten. Somit

    b floor(L/2) ≤ 2 binom(L,2) = L(L−1).

Für L≥2 folgt b≤2L (bei geradem L sogar ≤2L−2). Das ist unvereinbar mit b>(q+1)/2, da 2L=q−b. **Im Sonderfall L=1** gilt die gleiche Unmöglichkeit bei p≥7 aus dem im Repo bereits geprüften Satz G (Nr. 413) über eine sekantenfreie Baer-Teilgerade: b=q−2>q−p−2. Ohne diesen zusätzlichen Eingang beanspruchen wir BP nur für L≥2. Die Anwendung b=27 hat L=11 und braucht Satz G nicht. □

**Spezialisierung b=27.** p=7, L=11. Die projizierten Teilgeraden haben Größe 8 und Überdeckungszahl 4. Eine einzelne Kopie bräuchte also 24 Schnittinzidenzen; maximal 20 (11 Kopien) oder 22 (12 Kopien), unmöglich. Bei 11 Kopien ohne Einzelne mindestens sieben gleich projizierte ursprüngliche Paare (Gruppierung 3+2+2+2+2). Bei 12 Kopien ohne Einzelne mit anschließender Entfernung von einer Lochpaar-Kopie mindestens fünf (Gruppierung 2+2+2+2+2+2 vor Entfernung). Somit über alle 27 Anker mindestens 27·5=135 Wiederholungsinzidenzen. Zentrenlemma C gestattet höchstens 2 binom(11,2)=110. Widerspruch.

### 4.5 Korollar 26

[H/Ü/N] In einem 49-elementigen Pseudo-Bogen kann eine vorgegebene K-Struktur keinen maximalen Block b∈{26,…,48} haben. Ist b≥26, müssen alle 49 Komponenten K-linear sein. Die Gleichheit 25 wird nicht behauptet. Für Pseudo-Ovale mit 50 Elementen gilt dieselbe Schwelle: hätte ein 50er zwischen 26 und 49 K-Komponenten, könnte man einen Punkt so entfernen, dass der entstehende 49er weiterhin ≥26 und <49 K-Komponenten besitzt. Der 25er/26er-Fall über F₅ analog mit Schwelle 16.

[Ü/H] Für einen hypothetischen vollständigen additiven (51,49⁵,47)_49-Code genügt **ein solcher Block in einer Fastebene** zum Widerspruch. Ist die Fastebene über K linear, so ist jede ihrer induzierten (dualen) sichtbaren partiellen Spreizungen in einer regulären Spreizung enthalten; diese ist nach Bruck die eindeutige Ergänzung. Nach N3 (Nr. 364; vgl. Nr. 360 und Fable Lemma 2) müsste es im zugehörigen desarguesschen Dreierschnitt drei verschiedene Bögen der Form über demselben nichtkopunktalen Tripel geben; nach Satz D/Segre sind es höchstens zwei. Das ist der schon etablierte Anschluss, nicht eine neue unabhängige Prüfung von N3.

Keine neue untere Schranke für CAN(5,51,49) beansprucht: das noch fehlende Glied ist die Erzwingung eines solchen Blocks (oder eines anderen Ausschlusses).

## 5. Körperendomorphismus als kompakter linearer Test

### 5.1 Rangpreis ohne Typ

[H] Sei J∈End_k(V) mit irreduziblem quadratischem Minimalpolynom; k[J] ist ein K. Für jeden 2D-Raum U setze

    δ_J(U) = rank(U → V/U, u ↦ Ju+U).

Entweder U ist K-linear und δ=0, oder δ=2. Denn wäre U∩JU≠0, so wären u,Ju für ein u≠0 beide in U, wegen Irreduzibilität k-unabhängig; die quadratische Gleichung für J macht dann U J-invariant. Andernfalls U+JU hat Dimension 4 und δ=2.

Für eine 49er-Fastebene eines hypothetischen Stärke-5-Codes folgt aus Korollar 26 und dem Ausschluss des vollen K-linearen Falles

    Σ_U δ_J(U) = 2(49−b) ≥ 48.                      (KP)

Das ist ein typunabhängiger Preis für **jedes** J. Andersherum genügt es, einen einzigen J zu konstruieren, dessen Gesamtkosten ≤46 sind. Kein Abgleich unmarkierter Ebenentypen, keine Loch-/Normklassenliste. Im vollständigen q-elementigen Pseudo-Bogen ohne Stärke-5-Einbettung gilt die Alternative Kosten 0 oder ≥48.

### 5.2 Satz CK: Viererrahmen und Schnitt von Körperblöcken

[H] Wähle vier 2D-Komponenten eines Pseudo-Bogens. Die ersten drei bilden V=E₁⊕E₂⊕E₃. Die Projektionen des vierten auf jedes E_i sind Isomorphismen (DD). Man identifiziert sie so, dass die vier Komponenten die drei Achsen und die Diagonale {(x,x,x)} sind. Jeder k-Endomorphismus, der diese vier Räume erhält, hat Form diag(J₀,J₀,J₀), J₀∈M₂(k). Alle anderen Komponenten sind eindeutig Graphen {(x,A_i x,B_i x)} mit A_i,B_i invertierbar.

Die Invarianzbedingung lautet exakt

    A_i J₀ = J₀ A_i,   B_i J₀ = J₀ B_i.            (CK)

Für eine gemeinsame irreduzible quadratische Körperstruktur genügt daher ein einziger 2×2-Endomorphismus. Ein nichtskalares 2×2 A hat Zentralisator kI+kA (z. B. einen zyklischen Vektor v mit v,Av unabhängig wählen; die Wirkung eines kommutierenden Operators auf v bestimmt ihn). Ein nichtskalares A kann von einem irreduziblen J₀ nur dann kommutiert werden, wenn k[A] bereits der quadratische Körper ist. Mit anderen Worten: jede nichtskalare Matrix eines guten Graphen identifiziert die einzige mögliche Körperalgebra. Skalare Graphen sind in allen Körpern gut. Die quadratische Prüfung „charakteristisches Polynom irreduzibel“ braucht nur p Skalarwerte.

**Konsequenz.** Für einen fest gewählten Viererrahmen braucht man nicht über alle möglichen 2×2-Matrixkörper zu verzweigen. Dedup die aus A_i,B_i mit irreduziblem Polynom gewonnenen Körper und zähle jeweils die gemeinsam kommutierenden Graphen. Ein Block mit >p+1 Komponenten enthält bei vier Ankern wenigstens einen nichtskalaren Graphen: andernfalls lägen alle seine Punkte in der Baer-Teilebene PG(2,k), in der ein Bogen ungerader Ordnung höchstens p+1 Punkte hat. Eine 49er-Graphliste mit Viererrahmen hat nur 45 übrige Graphen; es gibt insgesamt lediglich p(p−1)/2=21 verschiedene eingebettete Körperkandidaten bei p=7. Keine Ebenenklassifikation.

[H] **Schnittsatz.** Zwei verschiedene eingebettete Körperalgebren auf V haben höchstens p+1 gemeinsame invariante Komponenten desselben Pseudo-Bogens. Sind vier gemeinsam vorhanden, normiere sie wie oben. Die beiden Algebren werden zu zwei verschiedenen quadratischen Unterkörpern von M₂(k); jeder von beiden kommutiert nur mit sich selbst. Alle gemeinsam invarianten Graphen sind somit skalar, weil der Schnitt verschiedener quadratischer Körper kI ist. Also wieder ein Bogen in PG(2,k), Länge ≤p+1. Bei weniger als vier trivial (p≥3). Insbesondere kann eine 49er-Liste **höchstens zwei** verschiedene Körperblöcke vom Umfang 25 besitzen, denn drei Mengen von je 25 mit paarweisen Schnitten ≤8 hätten Vereinigung ≥75−24=51. Das ist eine qualitative Einschränkung für weitere Dichte-/Abstiegsargumente.

[N] frames.py prüft für p=5,7 alle 2×2-Matrizen auf den Zentralisatorrang und zählt die irreduziblen Körperalgebren unabhängig. Die Daten bestätigen 10 bzw. 21 Körper. Die Existenz eines großen guten Blocks ist hier nicht unterstellt oder aus der Zahl der Kandidaten gefolgert.

## 6. Gemeinsamer Körperpreis über zehn gekoppelte Quotienten

[H] **Satz J5.** Im vollen 10D-Dualraum eines hypothetischen (51,49⁵,47)_49-Codes wähle fünf Codekomponenten als Achsen E₁,…,E₅; die sechste normiere zur Diagonalen. Alle weiteren 45 heißen U_j und sind Graphen mit invertierbaren 2×2-Koeffizienten A_{rj}, r=1,…,5 (A_{1j}=I möglich). Die fünffache Unabhängigkeit erlaubt genau diese Normierung. Dies ist ein gemeinsames Koordinatensystem, keine fünf unabhängig gewählten Körper.

Wähle jetzt ein irreduzibles J₀∈M₂(k) und benutze in allen fünf Achsen denselben J₀. Für jedes j bilden die fünf konjugierten Operatoren

    C_{rj}=A_{rj}^{−1} J₀ A_{rj}

eine Gleichheitspartition der fünf Achsen. Sei x_j die Anzahl gleicher Paare und y_j die Anzahl gleicher Tripel in dieser Partition.

Für jeden der zehn möglichen Tripel von Achsen quotientiere nach den zwei anderen (Fastebene). U_j ist im entstehenden 6D-Raum unter diag J₀ invariant genau dann, wenn die drei C_{rj} gleich sind: dann gibt es denselben Operator auf dem Parameterraum der 2D-Komponente. Die drei erhaltenen Achsen und die Diagonale sind sowieso K-linear. Korollar 26 verlangt daher für jedes Tripel höchstens 25−4=21 gute übrige U_j. Somit

    Σ_j y_j ≤ 10·21 = 210.                         (J3)

Analog zählt x_j die sichtbaren K-Komponenten unter den übrigen U_j in allen zehn Dreierschnitten (jeweils nach drei Achsen quotientieren, zwei erhalten). In jedem dieser 4D-Räume sind zwei Achsen und die Diagonale schon sichtbar und K-linear.

Die vollständigen Partitionstypen mit (x,y) sind

| Teile | x | y |
|---|---:|---:|
|5|10|10|
|4+1|6|4|
|3+2|4|1|
|3+1+1|3|1|
|2+2+1|2|0|
|2+1+1+1|1|0|
|1+1+1+1+1|0|0|

Damit 3x≤2y+10 in jeder Zeile. Summieren:

    Σ_j x_j ≤ (2·210+10·45)/3 = 290.
    Σ über die zehn Dreierschnitte (# sichtbare K-Komponenten) ≤290+30=320.  (J5)

Also kann nicht in allen zehn kohärent markierten Dreierschnitten der reguläre Träger ≥33 sichtbare Komponenten haben. Mindestens einer hat ≤32, d. h. mindestens 16 seiner 48 sichtbaren Komponenten sind außerhalb dieses *gemeinsamen* K. Die zwei unsichtbaren Lochkomponenten wurden hierbei nicht als regulär oder nichtregulär angenommen.

Dieser Schluss verlangt keinen Ebenentyp und keine Wahl dominanter Träger. Er ist eine konkrete gemischte Dichteobergrenze auf der Ebene des vollständigen Codes. Er ist nicht die Dichteuntergrenze, die bisher fehlt.

[H] Für den gesamten 10D-Pseudo-Bogen gilt ferner: Eine eingebettete Körperstruktur kann bei hypothetischer Existenz höchstens 27 Komponenten invariant lassen. Denn aus ≥28 könnte man zwei K-invariante Komponenten ausquotientieren, sodass eine 6D-Fastebene mindestens 26 K-lineare Komponenten enthielte. In der Sechs-Anker-Gauge folgt das auch aus J3 (jede weitere voll invariante Komponente liefert zehn gute Tripel, höchstens 21 solche zusätzlich zu sechs Ankern). Die Rangkosten einer solchen K-Struktur sind ≥2(51−27)=48. Wegen h=2 gilt die Null-oder-zwei-Dichotomie auch im 10D-Raum.

[N] frames.py enumeriert unabhängig alle 52 beschrifteten Gleichheitspartitionen; geometry.py prüft J5s Invarianzmechanismus außerdem an einem **echten** partiellen 7-Komponenten-Pseudo-Bogen in 10D: fünf Achsen, Diagonale, ein Graph mit vier K-linearen Multiplikationsblöcken und einem semilinearen Block. Alle 21 Fünfertupel sind direkt. Dieser Graph liegt in genau vier der zehn quotientenbezogenen gemeinsamen Körperstrukturen. Die Normwerte wurden so gewählt, dass alle benötigten Blockdifferenzen invertierbar sind. Positive Kontrolle für den Transport, negative Kontrolle für die falsche Behauptung, fünfweise Unabhängigkeit allein erzwinge auf kurzen Listen gemeinsame K-Linearität.

## 7. Unabhängige Nachrechnungen, Gegenproben und Reproduzierbarkeit

[N] Der tar-freie ZIP-Prüfer enthält reine Python-Standardbibliothek und POSIX-run.sh (keine Installation). Er vergleicht jede Ausgabe mit ihrer Referenz; SHA256SUMS umfasst die Programme und Referenzen. Keine Zeiten in Referenzen. Ein vollständiger Lauf aus dem erneut entpackten ZIP mit gesetztem PYTHONSAFEPATH=1 und `sh run.sh` endete mit Rückgabecode 0; alle Prüfsummen und drei Referenzausgaben waren identisch. Es werden **keine** 1347 Spreizungen aufgezählt. Konkret:

- bounds.py: ganzzahlige Schranken und unabhängige rationale Umformung von (M), alle größeren b-Stufen für die Tafel, vereinfachter LP-Schluss bei b=26 (ohne LP+) und Grenzfall b=27, zusätzlich konkrete Partitionen der Baer-Paar-Kopplung.
- geometry.py: direkte Aufzählung aller PG(2,p²)-Punkte, Sekanten und externen Geraden für Kegelschnitt-Teilmengen und echte Fremdmodelle bei p=5,7. Die direkt gezählten ersten und zweiten Momente stimmen genau, ebenso die linearen LP-Summen. Für p=7,b=27 hat die getestete Kegelschnitt-Teilmenge lediglich 23 freie Punkte, nicht die erforderlichen 88. Das beweist nichts über alle Bögen, kontrolliert aber die Formeln.
- Vollständige PG(1,p²)-Baer-Teilgeraden als Normkreise und affine k-Geraden mit Fernpunkt: 130 (p=5), 350 (p=7), alle Paarschnitte gezählt. Zentrenlemma C auf drei Kreispositionen pro Ordnung durch tatsächliche Projektionen nachgerechnet.
- **Gegenprobe A zur Multiplizität:** Wähle auf dem Kegelschnitt (t,t²,1) die t=a+bω mit a∈k, 1≤b≤(p−1)/2 (p=5,7 als Primzahlen). Keine Sekante hat Richtung in der Baer-Teilgeraden PG(1,k) auf der Ferngeraden, weil die t-Summen keine reinen k-Elemente sind. Die zwei Fremdkomponenten U=k(1,0,0)+k(0,1,0) und ωU besitzen genau dieselben p+1 Baer-Punkte; sie sind disjunkt und liegen auf einer äußeren Linie. Mit allen Blockpunkten entsteht wirklich ein Pseudo-Bogen: zwei Fremde + Block sind direkt, ein Fremder + zwei Blockpunkte sind direkt, drei Blockpunkte sind direkt. Für p=5: b=10, 12 Komponenten, 220 Dreiertupel; p=7: b=21, 23 Komponenten, 1771 Dreiertupel. Alle diese Ränge wurden geprüft. Die gemeinsame Endomorphismenalgebra sinkt von Dimension 2 (nur Block) auf 1 (mit den zwei Fremden). Damit ist der Verlust an Körperstruktur tatsächlich vorhanden. Die Schranke „jede Baer-Stelle nur einmal“ wäre falsch; ebenso „jeder größere partielle Pseudo-Bogen ist K-linear“. Dies sind **keine** 25er/49er-Gegenbeispiele.
- **Gegenprobe B zur Trägerberührung:** Nimmt man echt einen Blockpunkt auf der Trägerlinie des Fremdpaars, sind die betreffenden Zweier-Summen weiterhin direkt (Rang 4), aber die Dreier-Summe liegt in derselben 4D-Ebene. Der Prüfer erkennt Rang 4 statt 6. Genau dieser DD-Test verbietet das Teilen von Baer-Punkten an tangentialen Trägern.
- **Gegenprobe C:** Der reguläre q-Bogen (Kegelschnitt minus Fernpunkt) hat q K-lineare Komponenten und Endomorphismenraumdimension 2. Er fällt nicht durch die Aussage über *nichtvolle* Körperblöcke; N3 benötigt erst den zusätzlichen Stärke-5-Kontext. Dazu der echte 7-Komponenten-Stärke-5-Prüfstein aus §6. Damit sind lokale und globale Voraussetzungen getrennt.
- frames.py: vollständige 2×2-Zentralisator-Rangtabellen, 52 beschriftete Partitionen der fünf Achsen.

Alle neuen Handherleitungen in §§2–6 habe ich selbst hergeleitet. Fable/N3/Bruck und frühere Repo-Sätze sind gelesene Eingänge. Keine unabhängige vollständige Kopie des alten Kataloglaufs, kein Lean und keine externe Prioritätssicherung.

## 8. Was sich ergibt / genaue verbleibende Hürde

1. **Erreichter Methodenwechsel.** Statt eine 35er-Überlappung einer einzelnen Spreizung oder einen 36er-Block zu erzwingen, reicht ein echter 26er-Block. Die bisherige D34-Argumentation bleibt richtig als einzelner Spread-Satz, aber ihre globale Blockschwelle ist überholt. Die Abschlüsse aus B20/HP/H15 bleiben wichtig für kleinere Blöcke innerhalb von André-Systemen. Neu ist gerade der typenfreie Bereich 26–35 und die gemeinsame Bedingung J5. Auch für die isolierte Pseudo-Oval-Frage (PG(5,7)) ist der große Körperblock jetzt starr, ohne eine komplette Ebenenklassifikation.

2. **Nächster konkreter Angriff (V):** Im echten gemeinsamen G/CT/MR/W-Eingang oder in der Sechs-Anker-Gauge der fünf Achsen einen einzigen quadratischen Körper J₀ mit ausreichend großem gemeinsamen Zentralisatorpreis erzwingen. Konkret ist es nun ausreichend, an drei behaltenen Achsen **22** der 45 zusätzlichen Graphen gemeinsam J₀-invariant zu machen (22+4=26). Oder eine Dichteverletzung Σ x_j>290 für einen kohärenten J₀. Zentralisatoren sind kleine lineare Gleichungen, die neuen Obergrenzen gelten einschließlich aller bislang nicht zugeordneten Spreizungstypen. Die untere Schranke aus MR/CT/W ist aber nicht hergeleitet; man kann einen beliebigen J₀ nicht einfach als Körper der Sterne voraussetzen. Die kurzen echten Gegenmodelle in §7 verhindern diesen Fehlschluss. 

3. **Rest b≤25:** Das hier eingesetzte Sekantenmoment benötigt bei b≤25 nicht mehr die nahezu totale Doppelbelegung; die klare Baer-Paar-Struktur kann fehlen. Ein erneuter Versuch mit isolierten Kappenregistern wäre deshalb kein natürlicher Anschluss. Die interessantere Frage ist eine gemischte Dichte-/Rangidentität über die zehn Quotienten, die ihren Körper gleichzeitig beschneidet, oder eine Stabilität der Sekantenmomente beim Übergang zwischen Fastebenen. Die vorliegende Aussage schließt nicht sämtliche nicht-André-Systeme aus und entscheidet weder die allgemeine additive noch die nichtlineare MDS-Vermutung.
