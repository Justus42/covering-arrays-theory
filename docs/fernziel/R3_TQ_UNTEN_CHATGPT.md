# R3-TQ-UNTEN — Untergrenze auf der Diagonale t = q

**Arbeitsstand:** ein Durchgang, eigene Herleitung, noch nicht gegengelesen; keine Statusänderung im Repo.

**Repo:** `Justus42/covering-arrays-theory`, `main`, Commit [`18e3d63a194732583d82553c9df100749e47a64a`](https://github.com/Justus42/covering-arrays-theory/commit/18e3d63a194732583d82553c9df100749e47a64a).

**Ergebnis (Beweis):** Teilfrage 2 ist vollständig beantwortet, sogar mit der idealen Ordnung: Für jede feste ganzzahlige Belegungsgrenze $C\ge 1$ gilt für jedes flache Array auf der Diagonale

$$
\boxed{d\ge \left\lceil\frac{(q-1)q^q}{\min(C,q)\binom{q+2}{2}+q+1}\right\rceil
=\left(\frac{2}{C}+o(1)\right)q^{q-1}\quad(q\to\infty).}
$$

Die asymptotische Gleichheit bezeichnet die rechte Schranke, nicht den tatsächlichen Minimalüberschuss. Insbesondere ergibt $C=4$ die Untergrenze $(1/2+o(1))q^{q-1}$. Das allgemeine Ziel (Teilfrage 1) bleibt offen. Der Versuch dafür liefert eine notwendige Konzentration des Überschusses auf schwere Flächen, siehe §2. Teilfrage 3 ist nach der Abbruchregel nicht erforderlich.

## 0. Lesebasis und Rahmen

Gelesen und am obigen Commit anhand der Blob-SHAs bestätigt:

| Datei unter `docs/fernziel/` | Verwendete Stellen | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_UNTEN.md` | vollständig | `cf90c7edb3184d3eaec7d5a2a6bef8574666ee47` |
| `IDEEN_R3R4_FERN.md` | §1, §3.1, §4.2 | `08551eaa1bc1c7fb592469fe913a1bc8eae9be15` |
| `UEBERGANG_TQ.md` | §1–2 | `f16c3f47ead60554b2b97dd0eaa861575dc6cd6a` |
| `R3_DIAGONALE.md` | D12 | `20d0f6ccefeabbba4618abbd2ba3b17910ac8553` |
| `FERNZIEL.md` | Zeilen „Untergrenze B2“, „Methodengrenze, t = q“ | `4cc89c89e9bdb85fcc6fb299ec63e8fe8256660d` |

Keine Literaturrecherche, keine weiteren Repo-Dateien geöffnet, keine Repo-Änderung. Beim ersten Abruf wurden die vier genannten Quelldateien vollständig geliefert und der Ausgabefilter enthielt teilweise überzählige Abschnitte; die Argumentation verwendet ausschließlich die oben fixierten Stellen. Die Messwerte stammen ausschließlich aus §3.1; die zugrunde liegenden Arrays wurden nicht nochmals geöffnet oder verifiziert. Die drei bekannten Hindernisse werden vorausgesetzt, nicht erneut bewiesen.

Notation wie im Auftrag, mit $B=q^q$, $n=q+2$, $J=\binom n2$, $u=B/q$. Zur Unterscheidung der Belegungsgrenze $C$ von der Kreuzungszahl aus Satz H schreibe ich

$$X=\sum_F(a_Fb_F-m_F),\qquad M_F=(m_F-1)_+.$$

Es gelten für Mengen $A$ (auch mit leeren Flächen) die beiden bereits in der Kette von Satz H1 verwendeten Beziehungen

$$\sum_F M_F=Jd+E,\qquad
(q-1)B+H_0-(q+1)d\le X.\tag{1}$$

**Status: Beweis (übernommen aus H1, vor Einsetzen der Kreuzungsobergrenze).** Für die zweite Beziehung wird $|\pi_i(A)|\ge B$ für alle $i$ vorausgesetzt. Das gilt bei echten Arrays und bei $C_{\rm lin}$; die erste Beziehung gilt ohne diese Voraussetzung. Insbesondere wird nicht nur eine ausgewählte Orientierung benutzt.

## 1. Ein gemeinsamer Hebel: belegungsabhängige Kreuzungsobergrenze

**Lemma 1 (Beweis).** Für jede nichtleere 2-Fläche gilt

$$a_F b_F-m_F\le \min(m_F,q)(m_F-1).\tag{2}$$

Für $m_F\le q$ folgt dies aus $a_F,b_F\le m_F$. Für $m_F\ge q$ gilt $a_F,b_F\le q$ und $q^2-m_F\le q(m_F-1)$, weil $(q+1)(m_F-q)\ge0$. Für leere Flächen sind Kreuzungszahl und $M_F$ beide null.

Gleichheit: Bei $m_F=0,1$ automatisch; für $2\le m_F\le q$ genau dann, wenn sämtliche belegten Zeilen und Spalten verschieden sind (partielles Permutationsmuster); für $m_F>q$ nie. Insbesondere ist der Faktor $q$ aus H1 nur durch entsprechend schwere Flächen erreichbar, nicht durch viele kleine Kollisionen.

Für eine ganze Zahl $1\le L\le q$ definiere den schweren Überschuss

$$R_L=\sum_{F:m_F>L}(m_F-1).$$

**Lemma 2 (Beweis).** Unter der Projektionsvoraussetzung aus (1) gilt die endliche Schwanzungleichung

$$\boxed{(LJ+q+1)d+LE+(q-L)R_L\ge(q-1)B+H_0.}\tag{3}$$

Beweis: (2) liefert für leichte nichtleere Flächen die Obergrenze $L M_F$, für schwere Flächen $qM_F$. Die Summe ist somit höchstens $L(Jd+E)+(q-L)R_L$. Mit (1) folgt (3). Es handelt sich um eine Zählung tatsächlicher ganzzahliger Belegungen, nicht um eine neue Relaxation.

**Gleichheit (Beweis):** Neben der Gleichheit in (1) muss jede nichtleere Fläche mit $m_F\ge2$ in der jeweiligen Obergrenze sättigen: leicht nur bei $m_F=L$ in partieller Permutationslage, schwer nur bei $m_F=q$ in Permutationslage. Für $L=1$ gibt es keine leichten Mehrfachbelegungen. Gleichheit in der zweiten Beziehung aus (1) verlangt $|\pi_i(A)|=B$ für alle $i$ und $D(w)\le2$ an jedem Außenpunkt (siehe H1). Diese Bedingungen sind zusammen hinreichend. Sie gelten für $C_{\rm lin}$ bei jedem $L$: für $L<q$ ist $R_L=E$, für $L=q$ ist $R_L=0$. Daher ist (3) nicht etwa durch stillschweigenden Ausschluss des kalibrierten Gegenzeugen entstanden.

## 2. Teilfrage 1: Versuch für allgemeine Arrays

**Status: Beweis (notwendige Bedingung, nicht das Hauptziel).** Angenommen, eine Folge echter Arrays erfülle für eine feste Konstante $K>0$

$$d\le K B/q^2.$$

Setze $E=0$ in (3). Für jede ganzzahlige Schwelle $L=L(q)=o(q)$ mit $1\le L<q$ ergibt sich

$$R_L\ge \frac{(q-1)B+H_0-(LJ+q+1)d}{q-L},\tag{4}$$

also wegen $J=(q^2+3q+2)/2$

$$R_L\ge (1-o(1))B,\qquad R_L\le Jd\le (K/2+o(1))B.\tag{5}$$

Damit trägt jede solche hypothetische Folge, beispielsweise bei $L=\lfloor\sqrt q\rfloor$, mindestens $(1-o(1))B$ Einheiten Überschuss auf Flächen mit wachsender Belegung. Das ist eine Aussage über Flächeninzidenzen mit Vielfachheiten, nicht über die Zahl verschiedener Array-Zeilen. Die Zahl schwerer Flächen ist höchstens $R_L/L$, da jede schwere Fläche ganzzahlig mindestens $L$ Überschusseinheiten trägt. Wenige schwere Flächen können also weiterhin viel Masse tragen.

Auch eine lineare Schwelle funktioniert: Für festes $0<\alpha<\min(1,2/K)$ und $L=\lfloor\alpha q\rfloor$ (für hinreichend großes $q$) folgt aus (4)

$$\frac{R_L}{B}\ge \frac{1-\alpha K/2}{1-\alpha}-o(1)>0-o(1).\tag{6}$$

Das präzisiert die notwendige Konzentration: Selbst Flächen mit mindestens einem festen positiven Bruchteil von $q$ Punkten müssen einen Überschuss der Ordnung $B$ tragen. Für die Gleichheitsbedingungen der endlichen Versionen (4)–(6) gilt Lemma 2; die asymptotischen Abschätzungen sind keine behaupteten exakten Gleichheiten.

**Status: Skizze (gescheiterter Schließungsschritt).** Die Stabilitätsidee aus dem Auftrag würde diese konzentrierten Mehrfachbelegungen in eine kleine Menge von gestörten Zeilen einer nahezu linearen Struktur überführen. Eine direkte Bereinigung pro Orientierung entfernt jeweils höchstens deren Überschuss; über alle bis auf eine Orientierung addiert sich dieses Budget im kritischen Regime jedoch bereits zur Ordnung $B$. Das ergibt weder eine kleine relative Edit-Distanz noch Linearität der bereinigten Menge. Zudem reicht die bloße Existenz eines perfekten Einpunktmusters auf einem Teil der Orientierungen nach H2 nicht aus. Der Übergang von „wenige schwere Flächen“ zu „wenige zu ändernde Zeilen einer linearen Struktur“ ist deshalb nicht bewiesen.

**Status: Vermutung (möglicher neuer Schließungsschritt).** Ein hinreichender, klar prüfbarer Satz wäre: Für jede Folge echter Arrays mit $d=O(B/q^2)$ existiert eine Schwelle $L=o(q)$ mit $R_L=o(B)$. Das widerspräche (5). Schwächer genügte für jede feste Konstante $K$ eine solche Schwanzabschätzung nur unter $d\le K B/q^2$ und mit einer asymptotischen Obergrenze für $R_L/B$ strikt unter 1. Es fehlt eine Kopplung der **tatsächlichen** schweren Flächen über verschiedene Orientierungen; die Randverteilungen allein geben sie nicht. Die Vermutung ist nicht als Lemma zu verwenden.

**Urteil zu Teilfrage 1:** offen. Die oberen und unteren Grenzen in (5) widersprechen sich bei $K\ge2$ nicht. Die bekannte Größenordnung B2 wird allein dadurch nicht überwunden. Keine Behauptung, dass der Hauptsatz falsch ist.

## 3. Teilfrage 2: vollständiger Beweis für flache Arrays

**Satz (Beweis).** Sei $A$ ein echtes Array auf der Diagonale und gelte $m_F\le C$ für alle 2-Flächen, wobei $C$ eine feste positive ganze Zahl ist. Setze $L=\min(C,q)$. Ist $C\le q$, so ist $R_L=0$; ist $C>q$, so ist der Faktor $q-L$ null, unabhängig von $R_L$. In beiden Fällen entfällt der schwere Term in (3). Wegen $E=0$ folgt exakt

$$d\ge\left\lceil\frac{(q-1)B+H_0}{\min(C,q)J+q+1}\right\rceil.\tag{7}$$

Für jedes feste $C$ ist $L=C$ ab $q\ge C$ und der Nenner $(C/2+o(1))q^2$. Weglassen von $H_0\ge0$ ergibt

$$d\ge(2/C+o(1))B/q=(2/C+o(1))q^{q-1}.\tag{8}$$

Also gilt das Zwischenziel $d=\omega(q^{q-2})$, sogar $d=\Omega(q^{q-1})$. Allgemeiner genügt eine Belegungsgrenze $C(q)=o(q)$: dann liefert (7) mindestens $(2-o(1))B/(q C(q))$ und somit ebenfalls die verlangte strikte Ordnungsverbesserung. Bei $C=1$ existiert überhaupt kein solches echtes Array (jede Orientierung hätte exakt $B$ Zeilen, also $d=0$, im Widerspruch zu (7)).

**Gleichheitsfälle (Beweis).** Vor Rundung ist die unter (7) liegende Kette für echte Arrays mit $q\ge3$ strikt. Wäre sie eine Gleichheit, müsste nach (1) $|\pi_i(A)|=B$ gelten; wegen $d>0$ gäbe es dann eine Koordinatengerade mit mindestens zwei Array-Punkten. Jede 2-Fläche, die diese Gerade enthält, ist eine Mehrfachbelegung mit mindestens zwei Punkten in derselben Zeile oder Spalte, kann also (2) nicht sättigen. Widerspruch. Das schließt Gleichheit nach Aufrundung nicht grundsätzlich aus. Für Mengen mit leeren Flächen bleibt dagegen die vollständige Version (3) maßgeblich; $C_{\rm lin}$ erreicht dort Gleichheit.

### Verträglichkeit mit den drei vorgegebenen Hindernissen

**Status: Beweis (Abgrenzung anhand der bewiesenen Formeln und der vorgegebenen Quellen).**

1. D12 ist kein Gegenbeispiel: Sein lokales Permutationsmuster hat $m_F=q$ und verletzt für $q>C$ die feste Belegungsgrenze. Der neue Beweis verwendet eine exakte ganzzahlige Belegungsbeschränkung; er behauptet nicht, dass die allgemeine LP/SDP-Relaxation ohne diese Zusatzinformation verbessert wurde. Die Schlussfolgerung gilt auch für eine Relaxation, die die gleiche harte Belegungsgrenze tatsächlich erzwingt.
2. H2–H4 bleiben unangetastet. Alle Orientierungen werden in (1) und (3) berücksichtigt. Die Kalibrierung mit leeren Flächen ist in (3) exakt; die scheinbar zu geringe Lochbewertung der flachen Spezialfassung ist kein Widerspruch zu H4, da für $q>C$ der Kalibrierungszeuge außerhalb der Klasse liegt. Für die allgemeine Frage wurde der notwendige höhere Lochpreis nicht gewonnen.
3. Weder volle Geraden noch Löcher werden als positive Zusatzannahme gebraucht. Insbesondere ist $H_0=0$ zugelassen. Die beiden realen Tabellen-Arrays aus §3.1 erfüllen $C=4$; das Verfahren erfasst genau diese flache Klasse. Daraus folgt nicht, dass alle künftigen Extremalarrays flach sein werden.

## 4. Endliche Prüfungen für q = 3, 4, 5

**Status: Beweis (arithmetische Prüfung der Formeln mit den gelieferten Aggregaten, keine erneute Array-Verifikation).**

### 4.1 Kalibrierungszeuge C_lin

Nach H3 ist $d=H_0=0$, $E=(q-1)u$, und sämtliche Mehrfachflächen haben $m_F=q$. Für $L<q$ ist $R_L=E$, für $L=q$ ist $R_L=0$. Die linke Seite von (3) ist daher in beiden Fällen $qE$.

| q | B | J | E | R_2 | linke Seite (3), L=2 | rechte Seite (3) |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 10 | 18 | 18 | 54 | 54 |
| 4 | 256 | 15 | 192 | 192 | 768 | 768 |
| 5 | 3125 | 21 | 2500 | 2500 | 12500 | 12500 |

In (2) gilt für sämtliche Flächen Gleichheit, ebenso in beiden Beziehungen (1). Für (4)–(8) in ihrer Array-Fassung ist $C_{\rm lin}$ wegen $E>0$ nicht zulässig. Die zugrunde liegende Version (3) bleibt dagegen exakt; das ist die relevante Negativkontrolle.

### 4.2 Echte Diagonal-Arrays aus §3.1

In der folgenden Tabelle ist $M=\min(q,C)$ bei den beiden Tabellen-Arrays mit bekannter Belegungsgrenze $C=4$. Bei den übrigen Arrays nehme ich einfach $M=q$, also die ohne Kenntnis der Flächenhistogramme stets gültige Fassung von (3) mit $L=q$. Dies bescheinigt ihnen keine feste Belegungsgrenze. Die Spalte „Schranke“ ist (7) ohne $H_0$ (beim q=4-Tabellen-Array ändert $H_0=6$ die Rundung nicht). Die Prüfreserve ist $(MJ+q+1)d-(q-1)B-H_0$; sofern $H_0$ nicht exakt angegeben ist, ersetze ich es konservativ durch $V=q^{q+2}-N$, also durch eine obere Schranke. Dadurch wird die Prüfreserve nur verkleinert. Keine Rundungsannahme über die angegebenen Lochquoten nötig.

| q | Array | N | d | M | Schranke | Prüfreserve mindestens |
|---:|---|---:|---:|---:|---:|---:|
| 3 | b2 | 45 | 18 | 3 | 2 | 360 |
| 4 | Tabelle | 340 | 84 | 4 | 12 | 4686 |
| 4 | b2 | 466 | 210 | 4 | 12 | 9252 |
| 5 | Tabelle | 4250 | 1125 | 4 | 139 | 88750 |
| 5 | b2 | 5285 | 2160 | 5 | 113 | 154420 |
| 5 | elliptisch | 5725 | 2600 | 5 | 113 | 203700 |

Bei $q=4,5$ gibt B2 nach `UEBERGANG_TQ.md` §1 die stärkeren endlichen Schranken 22 bzw. 170. Die neue Verbesserung für flache Arrays ist asymptotisch, nicht bereits eine bessere kleine Tabellenuntergrenze.

### 4.3 Schwanzungleichung (3) am konkreten Schnitt L=2

Aus den in §3.1 gegebenen Flächenhistogrammen:

- q=4, Tabelle: $\sum_F M_F=1059+2\cdot99+3\cdot1=1260=15\cdot84$; $R_2=2\cdot99+3\cdot1=201$.
- q=5, Tabelle: $\sum_F M_F=12375+2\cdot5250+3\cdot250=23625=21\cdot1125$; $R_2=2\cdot5250+3\cdot250=11250$.

Für die übrigen Arrays liegen keine vollständigen Histogramme in der Lesebasis vor; zur Prüfung der Ungleichung reicht dort sogar $R_2=0$ als unterer Ersatz sowie die obere Lochschranke $V$. Diese Ersetzung behauptet nicht, dass der wirkliche Schwanz null ist.

| q | Array | R_2 (exakt oder unterer Ersatz) | Reserve in (3) mindestens |
|---:|---|---:|---:|
| 3 | b2 | ≥0 | 180 |
| 4 | Tabelle | 201 | 2568 |
| 4 | b2 | ≥0 | 2952 |
| 5 | Tabelle | 11250 | 75250 |
| 5 | b2 | ≥0 | 18340 |
| 5 | elliptisch | ≥0 | 39900 |

Alle Reserven sind strikt positiv. Für $C_{\rm lin}$ ist die Reserve exakt null (vorige Tabelle). Die endliche Untergrenze (4) ist eine Umstellung von (3); ihre Prüfung ist damit dieselbe. Die asymptotischen Aussagen (5), (6), (8) sind keine numerischen Aussagen für die drei kleinen q, sondern Grenzfolgerungen aus den endlichen Formeln.

Für (2) sind die beiden Histogramme zusätzlich quantitativ prüfbar: Bei q=4 ist $\sum_F m_F(m_F-1)=2724$; bei q=5 ist diese Summe $59250$. Beides ist eine obere Schranke für $X$; (1) gibt als untere Schranke $354$ bzw. $5750$. Die Intervallprüfung ist konsistent. Die exakten $X$-Werte und die Gleichheitsmuster einzelner Flächen werden in den erlaubten Aggregaten nicht ausgewiesen; deshalb keine Behauptung einer erneuten Prüfung jeder einzelnen Fläche. Die punktweise Ungleichung selbst ist unabhängig davon bewiesen.

## 5. Abbruch und Übergabe

**Status: Beweis:** Der flache Fall benötigt keine Stabilitätstheorie: Es genügt, die Kreuzungsobergrenze aus H1 mit der tatsächlichen maximalen Belegung zu gewichten. Der Hauptfall erfordert dagegen einen zusätzlichen strukturellen Satz über die schweren Flächen. Das Hindernis ist in (4)–(6) quantitativ eingegrenzt. Der rein flache Beweis enthält weder einen allgemeinen Ausschluss von D12 noch eine neue Stabilitätsaussage über $C_{\rm lin}$.

Ein Durchgang beendet. Kein weiterer Suchlauf, kein unvollständiger numerischer Nichtexistenzbefund und kein behaupteter Beweis der allgemeinen Vermutung. Teilfrage 3 wird entsprechend der Abbruchregel nicht begonnen, weil Teilfrage 2 einen vollständigen Beweis erhalten hat.

**Teilfrage 2 ist beantwortet (Beweis); Teilfrage 1 bleibt offen, und Teilfrage 3 ist nicht erforderlich.**
