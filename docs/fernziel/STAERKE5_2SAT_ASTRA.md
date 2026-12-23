# Stärke 5 mit q + 2 Spalten – leere Paartabellen als Ergänzungshindernis

23.12.2026 · ASTRA · Basis `b228643` (Merge von #688)

**Der unbedingte Code-Ausschluss bleibt offen.** In ungerader Ordnung $q\ge5$ hat jede unerfüllbare SY′-Instanz bereits eine leere Paartabelle. An einem Paar nicht paralleler Punkte sind also alle vier Klassenpaare verboten. Sogar jeder Punkt einer nicht ergänzbaren Fastebene ist an einer solchen Tabelle beteiligt. Damit kann man die Ergänzbarkeit am Stern eines beliebigen Punkts prüfen und die Ergänzung aus diesem Stern rekonstruieren.

Die Code-Einbettung erzwingt drei gekoppelte Zerlegungen derselben Menge sichtbarer, nicht kollinearer Punkttripel. Schon im Reed–Solomon-Modell einer Stärke-4-Ableitung stimmen sämtliche Dreispaltenprojektionen zweier Außenwortfamilien überein, obwohl ihre Oval-Ergänzungspunkte auf entgegengesetzten Zusatzgeraden liegen. Diese Marginalen allein bestimmen folglich selbst die örtliche Klassenrichtung nicht.

| Aussage | Belegart | Bereich |
|---|---|---|
| Zwei Zusatzklassen durch Bruck, SY′ und Eindeutigkeit der Ergänzung | Bestand Nr. 359 (B) | ungerades $q\ge5$ |
| Eine Paartabelle ist leer oder einelementig. Ein oder zwei Kreise genügen als Zeugen für die Leere. | Handbeweis (C), §2 | ungerades $q\ge5$ |
| Sternkriterium, Rekonstruktion und zwei Implikationspfade der Länge 2 | Handbeweis (C), §3 | ungerades $q\ge5$ |
| In einem Code braucht jedes nicht kollineare sichtbare Tripel drei Bögen mit genau diesem gemeinsamen sichtbaren Schnitt. | Handbeweis (C), §4 | hypothetischer Code, ungerades $q\ge15$ |
| Schranke für die Zahl leerer Tabellen im Code | Handbeweis (C) aus dem Sternkriterium, S5 und Mantel, §4 | hypothetischer Code, ungerades $q\ge15$ |
| Gegenläufige Klassenrichtungen bei gleichen Dreispaltenmarginalen | Handbeweis (C), §5 | RS-Modell über ungeraden Primzahlpotenzen $q\ge5$ |
| Sternrekonstruktion, direkter FL-Abgleich und RS-Zweiarme-Kontrolle | Deterministische Rechnung, §6 | $q=5,7,11,17$, voller FL-Abgleich bei $q=5,7$ |

Ausgangspunkte sind [Nr. 357–359](../THEOREMS.md), [Stärke 5](STAERKE5_FABLE.md), [Dreieck, insbesondere N1–N5](STAERKE5_DREIECK_FABLE.md#6-warum-die-vier-wege-des-auftrags-nicht-tragen), [Dots Gegenlese, Teil 2](STAERKE5_DREIECK_GEGENLESE_DOT.md#teil-2--was-sich-ergibt-drei-ansatzpunkte-keine-weiteren-beweise) und [GDRs Literaturwache](GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf), §§3.1–3.2.

## 1. Ableitung und Oval-Ergänzungspunkt

Sei $N$ eine Laguerre-Fastebene $OA(q^3;3,q,q)$, $q\ge5$ ungerade. Für einen Punkt $P$ sei $Z_P$ die Menge der $q^2$ Kreise durch $P$. Die Projektion auf die $q-1$ Erzeuger außerhalb des Erzeugers von $P$ ist ein Netz der Defizienz 2. Bruck ergänzt das Netz eindeutig zu einer affinen Ebene. Ergänzt und dualisiert man projektiv, so erhält man eine Ebene $\Pi_P$ mit einem Punkt $V$. Die $q-1$ sichtbaren Erzeuger und die beiden Zusatzgeraden gehen durch $V$. Jeder sichtbare Punkt liegt auf seiner Erzeugergeraden, und die Kreise $z\in Z_P$ entsprechen genau den Geraden von $\Pi_P$ außerhalb von $V$. Ein Punkt $R\ne V$ einer Zusatzgeraden steht für die Linie von $q$ Kreisen aus $Z_P$, deren Geraden durch $R$ gehen. Diese Linien bilden je Zusatzgerade eine der beiden Klassen an $P$. Das ist die Geometrie aus Nr. 359.

Für einen Kreis $d\notin Z_P$ sei $B_P(d)$ der $q$-Bogen aus $V$ und den $q-1$ Punkten von $d$ auf den sichtbaren Erzeugern. Eine Gerade außerhalb von $V$ kann ihn höchstens zweimal treffen, da zwei verschiedene Kreise höchstens zwei Punkte gemeinsam haben. Jede sichtbare Erzeugergerade ist eine Sekante durch $V$. Ein Punkt, der $B_P(d)$ zu einem Oval ergänzt, liegt daher auf einer der beiden Zusatzgeraden außerhalb von $V$. Er ergänzt genau dann, wenn keine Sekante von $B_P(d)$ durch ihn geht.

**Eindeutigkeit des Punkts (C, Qvist wie in Nr. 357).** Gäbe es zwei Ergänzungspunkte $R,S$, so wären die $q$ Geraden von $S$ zu den Bogenpunkten alle verschieden. Nach Hinzufügen von $R$ wären mindestens $q-1$ davon Tangenten des Ovals. Nur die Gerade $SR$ kann ihren Status ändern. Da $q-1>2$, widerspricht das Qvist. Dieses Argument betrifft auch Bögen ohne einheitliche Klassenwahl in $N$. Vgl. [Gegenlese zu (TB)](STAERKE5_DREIECK_GEGENLESE_DOT.md#5-folgerung-sy-4-z-99103-und-bruck-1963).

## 2. Exakter Test einer Paartabelle (C)

Für nicht parallele Punkte $P,U$ sei $F(P,U)$ die Menge der flachen geordneten Klassenpaare nach SY′. Betrachte einen Kreis $d$ durch $U$, der $P$ auslässt. Für eine vorgegebene Klasse $\kappa_U$ gibt es genau einen Kreis $z\in Z_P\cap Z_U$ auf der $\kappa_U$-Linie von $d$. Denn jede Linie in $Z_U$ überdeckt die $q$ Symbole auf dem Erzeuger von $P$ genau einmal. Insbesondere trifft $z$ den Kreis $d$ nur in $U$.

Für ein Klassenpaar $(\kappa_P,\kappa_U)$ sei $R$ der Punkt der $\kappa_P$-Zusatzgeraden auf der in $\Pi_P$ zu $z$ gehörigen Geraden. Dann ist der für $d$ nötige Teil der Flachheitsbedingung genau, dass alle Kreise der $\kappa_P$-Linie von $z$ den Kreis $d$ höchstens einmal treffen. Das ist gleichbedeutend damit, dass $R$ den Bogen $B_P(d)$ zu einem Oval ergänzt. Die Gerade $VR$ ist eine Tangente des Bogens. Alle anderen Geraden durch $R$ entsprechen den genannten Kreisen durch $P$. Wenn $d$ alle Kreise dieser Linie höchstens einmal trifft, deckt das genau die FL-Vergleiche mit $d$ ab. Umgekehrt gehört in jedem FL-Vergleich mit dem Mittelskreis $z$ der andere Kreis am Punkt $U$ zu den hier betrachteten $d$, denn ein zweiter Kreis derselben Linie an $U$ kann $P$ nicht ebenfalls enthalten.

Ist $R$ vorhanden, so lässt sich auch die verlangte Klasse an $U$ aus $R$ ablesen. Die Gerade $RU$ entspricht einem Kreis $z$ durch $P,U$, der $d$ nur in $U$ trifft. In dem Bruck-Gitter an $U$ liegen $d,z$ in genau einer gemeinsamen Zusatzlinie. Damit ist $\kappa_U$ eindeutig. Nenne das so bestimmte Paar $s_{P,U}(d)$. Fehlt $R$, setze $s_{P,U}(d)=\bot$. Dann gilt exakt

$$
F(P,U)=
\begin{cases}
\{s\}, & s_{P,U}(d)=s\ne\bot\quad\text{für alle }d\in Z_U\setminus Z_P,\\
\varnothing, & \text{sonst}.
\end{cases}
$$

Es gibt $q(q-1)$ solche $d$. Eine leere Tabelle hat damit einen Zeugen aus einem vollständigen $q$-Bogen oder aus zwei Kreisen, die verschiedene Klassenpaare verlangen. Im zweiten Fall können die Ovalpunkte auf verschiedenen Zusatzgeraden an $P$ liegen oder die Linien durch $U$ verschiedene Klassen an $U$ erfordern. Zur Auswertung der symmetrischen Flachheitsbedingung genügt eine der beiden Orientierungen.

## 3. Ein Stern entscheidet die Ergänzbarkeit (C)

**Sternkriterium.** Fixiere einen beliebigen Punkt $P$. Genau dann ist $N$ ergänzbar, wenn $F(P,U)\ne\varnothing$ für alle $q(q-1)$ Punkte $U$ außerhalb des Erzeugers von $P$.

**Beweis.** Die Hinrichtung folgt aus Nr. 359. Für die Rückrichtung sei jede dieser Tabellen einelementig. Zwei nicht parallele Nachbarn $U,U'$ von $P$ liegen auf einem Kreis $d$ außerhalb von $P$, da von den $q$ Kreisen durch $U,U'$ genau einer auch $P$ enthält. Nach §2 bestimmt derselbe Ergänzungspunkt zu $B_P(d)$ beide Klassen an $P$. Sind $U,U'$ parallel, vergleiche beide mit einem Punkt auf einem dritten Erzeuger, verschieden von ihrem und dem von $P$. Folglich verlangen alle Tabellen im Stern dieselbe Klasse $\kappa_P$.

Verwende die $q$ Punkte der Zusatzgeraden von $\kappa_P$ außerhalb von $V$ als neue Symbole. Ein Kreis durch $P$ erhält das Symbol des Schnitts seiner Geraden mit dieser Zusatzgeraden. Jeder andere Kreis $d$ enthält einen zu $P$ nicht parallelen Punkt $U$ und erhält den eindeutigen Oval-Ergänzungspunkt aus §2. Der Punkt ist unabhängig von der Wahl von $U$ und liegt auf der gewählten Zusatzgeraden.

Sei $U$ nicht parallel zu $P$. Jede Linie in der von $F(P,U)$ verlangten Klasse an $U$ enthält genau einen Kreis $z$ durch $P$. Nach §2 haben alle Kreise dieser Linie das neue Symbol von $z$. Verschiedene Linien an $U$ erhalten verschiedene Symbole, denn die $q$ Geraden der gemeinsamen Kreise $Z_P\cap Z_U$ gehen durch $U$ abseits der Zusatzgeraden und treffen diese daher in verschiedenen Punkten. Zwei Kreise gleichen neuen Symbols durch $U$ liegen somit auf einer gemeinsamen Zusatzlinie an $U$ und treffen sich höchstens in $U$. Zwei gemeinsame Punkte verschiedener Kreise können nicht beide auf dem Erzeuger von $P$ liegen. Also haben Kreise mit gleichem neuen Symbol höchstens einen alten Punkt gemeinsam. Für jedes Paar alter nicht paralleler Punkte gibt es bereits $q$ Kreise, die daher alle $q$ neuen Symbole genau einmal tragen. Das neue Symbol ergänzt das OA. $\square$

**Implikationsgraph.** Ist die Instanz unerfüllbar, ist für jeden $P$ mindestens eine seiner Tabellen $F(P,U)$ leer. Das verbietet alle vier Paare $(i,j)$. Für jedes $i\in\{0,1\}$ erhält man etwa die Implikationen $(x_P=i)\Rightarrow(x_U=0)\Rightarrow(x_P=1-i)$. Damit findet sich ein Widerspruch aus zwei gerichteten Pfaden von je zwei Kanten innerhalb derselben Tabelle. Zu den vier verbotenen Paaren kann man je ein $(1,1,2)$-Zeugentripel von Kreisen ausgeben, im Code mit Übereinstimmungszahlen $(3,3,4)$. Ein langes Netz aus jeweils erfüllbaren Paartabellen kann bei ungeradem $q\ge5$ kein eigenständiges Hindernis sein.

## 4. Was die drei Außenwortfamilien im Code erzwingen (C)

Sei jetzt $C=OA(q^5;5,q+2,q)$ vom Index 1, $q\ge15$ ungerade. Für drei Fixpunkte $X,Y,W$ in verschiedenen Spalten seien $J$ die übrigen $q-1$ Spalten und $Z=Z(X,Y,W)$ der gemeinsame Dreierschnitt. Die projizierten Außenwortfamilien $A_X,A_Y,A_W$ entstehen, indem man jeweils nur beim indizierten Fixpunkt ein anderes Symbol verlangt, die beiden anderen festhält und auf $J$ projiziert. Durch Hinzufügen von $V$ zu den Projektionen in $A_W$ entstehen genau die Bögen $B_W(d)$ aus §1 für die Kreise $d$ von $N(X,Y)$ außerhalb von $W$. Je Familie gibt es $q^2(q-1)$ Bögen. Wörter verschiedener Familien teilen genau einen der drei Fixpunkte und können daher auf $J$ höchstens dreimal übereinstimmen.

Für je drei Spalten von $J$ projiziert sich jede der drei Familien **bijektiv auf dasselbe Komplement** der Projektion von $Z$. Fixiert man zum gegebenen Tripel die zwei vorgeschriebenen Fixpunkte, gibt Stärke 5 genau ein Wort. Dieses Wort fällt genau für Tripel aus der Projektion von $Z$ in den Dreierschnitt. Die $q^2$ Tripel aus $Z$ sind gerade die kollinearen Tripel auf den drei sichtbaren Geraden in der Ebene über $Z$. Das zeigt auch, dass alle Randverteilungen auf weniger als drei Spalten gleich sind.

**Punktweise Verschärfung der Bogenkapazität.** Jedes nicht kollineare Tripel $\tau$ auf drei verschiedenen sichtbaren Geraden muss in drei $q$-Bögen durch $V$ liegen, die sich paarweise genau in $\{V\}\cup\tau$ schneiden. Nimmt man die je Familie eindeutigen Wörter über $\tau$, folgt die genaue Schnittmenge aus der Höchstzahl von drei gemeinsamen $J$-Stellen. Für eine Wahl von drei Spalten gibt es $q^3-q^2$ solcher Tripel. Insgesamt entstehen $\binom{q-1}{3}(q^3-q^2)$ Tripel von Bögen aus den drei Familien mit diesem Schnitt. Verschiedene Spaltentripel zählen kein Bogentripel doppelt. Das verschärft die bekannte Kapazitätsanforderung von $3q^2(q-1)$ Bögen auf jede einzelne zulässige Vorgabe $\tau$. [Satz A′, insbesondere die Abzählung in §3.4](R4_MDS_MOONSHOT_FABLE.md#34-satz-a-für-tge5-mit-netzen-der-defizienz-t-3)

In einer desarguesschen Ableitung gibt es für jedes $\tau$ nur zwei Bögen. Nach Segre liegt jeder solche Bogen auf einem Kegelschnitt. In Koordinaten wie in §5 sind die beiden möglichen Tangenten in $V$ die Gerade $x=0$ und die Ferngerade. Die Kegelschnittgleichung hat wegen $V\in K$ keinen $Y^2$-Term. Die Tangente in $V$ erzwingt, dass der Koeffizient von $Y$ entweder proportional zu $X$ oder zu $Z$ ist. Damit ist der sichtbare Teil in einer der beiden Formen aus §5. Je Form legt das Tripel $\tau$ alle drei Koeffizienten eindeutig fest. Der Ausschluss eines desarguesschen Dreierschnitts ist der bekannte Spezialfall. Für eine nicht desarguessche Ebene fehlt eine analoge punktweise Schranke. [Satz A′](R4_MDS_MOONSHOT_FABLE.md)

**Zahl lokaler Hindernisse.** Das Sternkriterium gibt in jeder nicht ergänzbaren Fastebene mindestens $\lceil q^2/2\rceil$ leere ungeordnete Paartabellen, weil jeder der $q^2$ Punkte in mindestens einer solchen Tabelle auftritt. Nach S5 und Mantel gibt es im hypothetischen Code mindestens $(q^3(q+2)+1)/4$ nicht ergänzbare Fastebenen. Über alle Fastebenen müssen also mindestens

$$
\left\lceil q^2/2\right\rceil\,\frac{q^3(q+2)+1}{4}
$$

leere Tabellen auftreten, gezählt je Fastebene. Für $q=15$ sind das mindestens $1\,620\,872$ Einträge. Eine obere Schranke darunter würde den Code ausschließen. Die gleichen Dreispaltenmarginalen liefern eine solche Schranke nicht. [S5 und Mantel](STAERKE5_DREIECK_GEGENLESE_DOT.md#6-5--folgerungen-im-code-z-119127)

## 5. Grenze der Dreispaltenmarginalen (C)

Im RS-Code der Länge $q+1$ verwende die Auswertungen von $f(x)=a_0+a_1x+a_2x^2+a_3x^3$ auf $\mathbb F_q$ und den Wert $a_3$ an $\infty$. Vier Auswertungen bestimmen das Polynom, auch wenn eine davon $a_3$ ist. Fixiere Symbol 0 in den Spalten $0,\infty$. Auf $J=\mathbb F_q^\times$ teile die Werte durch $x$. Der gemeinsame Kern $Z$ hat jetzt die Form $y=a+bx$. Die beiden Außenwortfamilien der Stärke-4-Ableitung haben genau die Formen

$$
y=a+bx+cx^2,\qquad
y=a+bx+c/x,\qquad c\ne0.
$$

Der Kern und seine beiden benannten Zusatzklassen sind bei beiden Familien dieselben. Für drei verschiedene $x$ bestimmen drei $y$-Werte in der ersten Familie ein quadratisches Polynom und in der zweiten ein quadratisches Polynom für $xy$. In beiden Fällen liefert $c=0$ genau die Werte des Kerns. Folglich stimmen sämtliche Dreispaltenmarginalen der beiden Familien bedingungslos überein, einschließlich ihrer Multiplizitäten.

Mit $V=[0:1:0]$ ergänzen sich die quadratischen Bögen jeweils durch $[0:a:1]$ auf $x=0$. Der Graph der echten Quadratik auf allen $x$ bildet mit $V$ ein Oval, weil nicht vertikale Geraden höchstens zwei Lösungen liefern. Die Bögen der zweiten Familie ergänzen sich jeweils durch $[1:b:0]$ auf der Ferngeraden. Eine affine Gerade durch diesen Punkt hat Steigung $b$. Die Gleichung $a+c/x=k$ für ihren Achsenabschnitt $k$ hat wegen $c\ne0$ höchstens eine Lösung. Andere nicht vertikale Geraden treffen den Graphen höchstens zweimal, denn nach Multiplikation mit $x$ entsteht eine quadratische Gleichung. Die vertikalen Geraden und die Ferngerade tragen ebenfalls höchstens zwei Ovalpunkte. Die Eindeutigkeit aus §1 legt damit für alle Bögen der ersten Familie $x=0$ und für alle der zweiten die Ferngerade fest.

Insbesondere hat die Differenz der Anzahlen von Ovalpunkten auf den beiden Zusatzgeraden bei identischen Randdaten die beiden Werte $\pm q^2(q-1)$, gezählt mit den zugehörigen Bögen. Das ist eine Identifizierbarkeitsgrenze für **Dreispaltenprojektionen einzelner Wörter**, auch wenn der gemeinsame Kern vollständig bekannt ist. Sie sagt nichts gegen Statistiken von Tripeln **verschiedener Wörter** mit festgehaltenen Linienklassen oder gegen die in §4 nachgewiesene gleichzeitige Kopplung dreier Familien. Das Modell liefert zwei echte Schichten in einer Stärke-4-Ableitung. Der noch offene Schritt ist, aus den drei Schichten eines hypothetischen Codes oder ihren benachbarten Dreierschnitten genügend leere Tabellen auszuschließen. Die bisherige Gleichheit der Marginalen transportiert die dafür nötigen Ovalpunkte und Zweitklassen nicht. [RS-Modell und Lemma NC](STAERKE5_FABLE.md#4-lemma-nc-zwei-fixpunkte-teilen-keine-ω-klasse)

## 6. Reproduktion und Lesestand

Im Prüfprogramm wird jeder mögliche Ovalpunkt durch Sekantenmarkierung getestet. Bei $q=5,7$ werden alle Sterne rekonstruiert und sämtliche FL-Tabellen über einen direkten Kreisvergleich mit der Bogenmethode abgeglichen. Bei $q=11,17$ wird der Stern von $(0,0)$ rekonstruiert. Jede rekonstruierte neue Spalte besteht die Stärketests mit je zwei alten Spalten. Für alle vier Ordnungen werden in den beiden RS-Familien sämtliche Bögen, Dreispaltenmarginalen und die exakten drei Übereinstimmungen jedes über eine Projektion gepaarten Wortpaars geprüft. Das sind miquelsche Positivkontrollen und eine Rechnung zur Marginalengrenze. Nicht desarguessche Ableitungen und der Code-Ausschluss werden von der Rechnung nicht geprüft.

```sh
cd scripts/fernziel/staerke5_2sat
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
```

[Prüfer](../../scripts/fernziel/staerke5_2sat/check.py) · [Daten](../../scripts/fernziel/staerke5_2sat/output.txt) · [Prüfsummen](../../scripts/fernziel/staerke5_2sat/SHA256SUMS)

Lauf `STAERKE5-2SAT-ASTRA`, 23.12.2026, Zielzelle $CA(q^5;5,q+2,q)$. Deterministische Modellprüfung in Python 3.12.14 (Standardbibliothek und FL-Helfer aus dem Repo), kein Seed, ein Thread auf AMD EPYC 9V74. Zeitlimit 300 s je Aufruf. Erstlauf 4,7 s, Reproduktion 4,6 s mit bytegleicher Ausgabe, zusammen 9,3 s. Keine Suchzüge und kein Bestwert. Bruck wird in Dots Gegengutachten im Original belegt. Qvist und Segre werden im Umfang der zitierten Vorarbeiten benutzt. Die Handbeweise in §§1–5 haben keine Fremdgegenlese.

## HANDOVER

```text
branch: codex/staerke5-2sat-astra
commit: git log -1 --format=%H -- docs/fernziel/STAERKE5_2SAT_ASTRA.md
basis: b228643
target: CA(q^5;5,q+2,q), q ungerade >=15
live_record: n/a (Theorieauftrag)
run_log_basis:
  PREFLIGHT-MDS-Q9 | Messung | t <= 6 passt, t = 7 nicht
  CSP-KONSISTENZ-Q4 | B-r | 4 nicht ergänzbare Klassen erkannt
  GEGENLESE-SY | B | SY′ nach Gegenlese als Nr. 359 eingetragen
gate_status: Modellkontrollen, Ausgabevergleich, Prüfsummen, 23/23 Verifier-Tests OK
files: 5 neu / 0 geändert / geschützte Pfade leer
deviations: Code-Ausschluss offen, 300 s Limit je Aufruf, Laufzeiten 4,7 / 4,6 / 9,3 s
unverified: Handbeweise §§1–5 (C), keine Fremdgegenlese
repro: cd scripts/fernziel/staerke5_2sat && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
output_sha256: 6cdc031ddf947bdc43f5b1975ef7b0790d4232ab2b803a2d93a8d3489db09d70
decision_question: n/a
```
