# Auftrag D – sichtbare Konstante über 3 auf der Diagonale t=q

**Status: Beweis zur unabhängigen Gegenlese, keine Repo-Statusänderung.**

**Ergebnis (Beweis):** Die lokale Fehlerrate verbessert sich von $O(q^{-1/3})$ auf $O(q^{-1/2})$, die Stabilität von $O(\sqrt u)$ auf $O(u)$. Ein gewichtetes Paarungsargument mit mindestens vier statt nur einer Unverträglichkeit ergibt explizit

$$\Delta(q,q+2,q)\ge (3+10^{-7})q^{q-2}\quad(q\ge2{,}5\cdot10^{19}).$$

Alternativ gilt $\eta=8\cdot10^{-8}$ schon ab $q\ge6{,}4\cdot10^{17}$. Die unten angegebene endliche Formel verbessert die ursprüngliche M6-Schranke erstmals bei $q=1215$ (und für jedes größere ganzzahlige $q$). Der Richtwert $10^{-3}$ bei $10^{12}$ wird nicht erreicht. Die Grenze dieser konkreten Konstantenkette wird in §4 erläutert; keine allgemeine Unmöglichkeitsaussage über M3+.

## 0. Lesebasis und Rahmen

**Status: Beweisgrundlage (dokumentierte Lesung).** `Justus42/covering-arrays-theory`, `main` auf Commit [`3d620c1457d94b904b5490ebc9700310edc492d5`](https://github.com/Justus42/covering-arrays-theory/commit/3d620c1457d94b904b5490ebc9700310edc492d5).

| Datei unter `docs/fernziel/` | Lesebereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_KONSTANTE_OPT.md` | vollständig; gegen fixierten Commit abgeglichen | `f4931da649aef43c6278951a68b06ad9739b3cda` |
| `R3_TQ_STABILITAET_CHATGPT.md` (B3) | vollständig | `dc5475c924f7a7c6b2f97a76d8f14ace6f802744` |
| `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` (A2) | §2, L1–L10 | `88f3c8c79edde7dd226136671d78d8014a1ccce3` |
| `R3_TQ_STABILITAET_ABNAHME_CLAUDE.md` | vollständig | `09855f2ab7dc1946869457ec375c3c46ed8a5c0f` |

Keine Literaturrecherche; keine Änderung am Repo; kein Eingriff in Auftrag C. Notation und Lochfreiheit wie B3. Die globale Rechnung benutzt die bereits abgenommenen Kontenidentitäten von B3 und A2 §2.3. Insbesondere genügen die gemeinsamen Flächengrößen in M3+. Die neue Argumentation betrifft aktive Schnitte; $k=0$ wird nicht normiert.

## 1. Teilfrage 1 – neuer lokaler Fehler

### D1. Defizitfinanzierte Hoch-hoch-Kanten (Beweis)

Sei $S$ lochfrei, $|S|=q+k$, $k>0$. Im tripartiten Projektionsgraphen benutze $m_v,a_v,b_v,X,W,T$ wie A2. Setze $h=\min(q,k+1)$; in den folgenden Zwischenrechnungen darf auch ein größeres $h\le q$ verwendet werden, sofern alle Grade höchstens $h$ sind.

Für ganze $L\ge1$ heißen Knoten hoch, wenn beide Grade $>L$ sind. In jeder Klasse gibt es höchstens $\lfloor k/L\rfloor$ hohe Knoten, weil $\sum_{v\text{ in Klasse}}(m_v-1)=k$. Seien $0<\alpha<1$, $0<\lambda\le1$ und

$$c=\frac{1-\alpha}{2(1+\alpha)},\qquad L^2\ge\frac{k}{\lambda c}.$$

Ein hoher Knoten heißt stark, wenn $\min(a_v,b_v)\ge\alpha h$, sonst schwach. Schreibe $E_{ss}$ für die Zahl der Kanten zwischen starken Knoten, $D_w$ für die Gradsumme der schwachen hohen Knoten und

$$F_s=\sum_{v\text{ stark}}\left[\frac h2(a_v+b_v)-a_vb_v\right].$$

Dann gilt die neue Ungleichung

$$\boxed{W\le X\le3Lk+h(q+k)+hE_{ss}-F_s-(1-\lambda)chD_w.}\tag{D1}$$

Beweis: Niedrige Knoten tragen höchstens $3Lk$ zu $X$ bei (L4). Für alle hohen Knoten benutze $a_vb_v\le h(a_v+b_v)/2$. Bei schwachen hohen Knoten ist die Abweichung davon mindestens $ch(a_v+b_v)$, denn $a_vb_v/(a_v+b_v)\le \alpha h/(1+\alpha)$. Wie in L4 ist die Hoch-Niedrig-Kantenzahl höchstens $2(q+k)$. Daher gilt vor Defizitverrechnung

$$X\le3Lk+h(q+k)+hE_{hh}-F_s-chD_w.$$

Jede Hoch-hoch-Kante, die keine Stark-stark-Kante ist, hat mindestens einen schwachen hohen Endpunkt. Ein solcher Endpunkt hat höchstens $2k/L$ hohe Nachbarn (nur die beiden anderen Klassen); wegen $a_v+b_v>2L$ ist dies höchstens $(k/L^2)(a_v+b_v)\le\lambda c(a_v+b_v)$. Summation, nötigenfalls mit Doppelzählung, ergibt $E_{hh}-E_{ss}\le\lambda cD_w$. Das liefert D1. Auch $L>q$ ist als triviale Niedrigschranke zulässig; dadurch wird die Formel bei kleinen $q$ nicht unzulässig.

Sind $r_i$ starke Knoten in Klasse $i$, so gilt zusätzlich

$$E_{ss}\le r_1r_2+r_1r_3+r_2r_3,\qquad r_i\le\left\lfloor\frac{k}{\max(L,\lceil\alpha h\rceil-1)}\right\rfloor.\tag{D2}$$

Der wesentliche Gewinn ist nicht allein der Ersatz der Binomialschranke durch die tripartite Kantenzahl (dies ändert den Exponenten nicht), sondern die Bezahlung der schwachen Hoch-hoch-Kanten aus den ohnehin vorhandenen Produktdefiziten. Nur die endlich vielen starken Knoten bleiben im Fehlerbudget.

### D3. Uniformer Fehler (Beweis)

Wähle $\alpha=1/4$, $\lambda=1$, also $c=3/10$, und $L=\lceil\sqrt{10k/3}\rceil$. Für $q\ge24$ und $q/2<k<3q$ gilt

$$\frac{W}{qk}\le \frac{h(q+k)}{qk}+\frac{3L}{q}+\frac{h E_{ss}}{qk}.$$

Der erste Term ist höchstens $2+3/q$ wie in L5. Der zweite ist höchstens $10/\sqrt q+3/q$, weil $3\sqrt{10}<10$.

Für $k\ge q$ ist $h=q$. Schreibe $r=\lfloor k/(\lceil q/4\rceil-1)\rfloor$. Dann $r\le14$ für $q\ge24$, und

$$\frac{E_{ss}}{k}\le\frac{3r^2}{k}\le\frac{3r}{\lceil q/4\rceil-1}\le\frac{202}{q}.$$

Für $k<q$ ist $h=k+1$ und $k>q/2\ge12$. Dann $r\le\lfloor4k/(k-3)\rfloor\le5$, sodass $hE_{ss}/(qk)\le75(1+1/k)/q\le82/q$. Die äußeren Bereiche $k\le q/2$ bzw. $k\ge3q$ erledigen L1 bzw. L2 mit $W/(qk)\le2$. Zusammen mit L6 folgt

$$\boxed{\rho(S)\ge1-e(q),\qquad e(q)=10/\sqrt q+250/q\quad(q\ge24).}\tag{D3}$$

Die Konstante 250 enthält Reserve (aus der obigen Rechnung genügen 210). Für die endliche rationale Rechnung benutzen wir $\widehat e(q)=10/\lfloor\sqrt q\rfloor+250/q\ge e(q)$. Kein Anspruch auf Optimalität der Fehlerkonstanten.

### D4. Lineare Stabilität (Beweis)

Sei $\rho(S)\le1+\varepsilon$, $\varepsilon>0$, und

$$u=\varepsilon+20/\sqrt q+300/q\le1/100.$$

Dann gelten die folgenden drei Aussagen (gegenüber S1 wird nur die für G1/G2 benötigte Struktur beansprucht):

* $(1-u)q\le k\le(1+2u)q$;
* genau eine L-Rolle mit mindestens $(1-8u)q$ Flächen $(m,a,b)=(2,2,2)$;
* in jeder H-Rolle höchstens $5u q$ Zweierflächen (auch ohne Projektionsbedingung).

**Konzentration.** Die Voraussetzung erzwingt $q>4\cdot10^6$. Nach B3 S2a und L1/L2 zunächst $q/2\le k\le4q$. D1 mit der Wahl von D3 funktioniert auch in diesem erweiterten Intervall: bei $k\ge q$ ist $r\le16$, $3r/(q/4-1)<193/q$, und $3\sqrt{40/3}<11$; bei $k<q$ gilt die vorige kleine Schranke. Somit

$$X/(qk)\le h(q+k)/(qk)+11/\sqrt q+200/q.$$

Aus $X\ge W\ge(2-\varepsilon-6/q)qk$ folgt $h(q+k)/(qk)\ge2-u+3/q$. Bei $k<q$ benutze $h(q+k)/(qk)\le1+k/q+3/q$; bei $k\ge q$ ist der Ausdruck $1+q/k$. Dies ergibt die behaupteten Grenzen, sogar $k/q\le1/(1-u)$ im zweiten Fall.

**Zwei starke Ebenen mit linearem Gesamtdefizit.** Wähle jetzt in D1 $h=q$, $\alpha=3/4$, $c=1/14$, $\lambda=1/2$, $L=\lceil\sqrt{28k}\rceil$. Pro Klasse existiert höchstens ein starker Knoten, da zwei starke mindestens $2(3q/4-1)>k$ Überschuss erfordern. Daher $E_{ss}\le3$. Alle Knoten mit beiden Graden mindestens $3q/4$ sind hoch. Setze $x=k/q$ und $f=1-x+ux$. Aus D1 und S2a ergibt sich

$$F_s+(q/28)D_w\le f q^2,\tag{D4a}$$

weil $3L/q+3/k+6/q\le20/\sqrt q+300/q$ (nutze $x\le1.02$, $3\sqrt{28\cdot1.02}<17$ und $x\ge0.99$). Insbesondere $0\le f\le(2+2u)u$.

Die gesamte hohe Gradsumme $D$ erfüllt $D\le2(q+k)+6(k/L)^2\le2(q+k)+3k/14<4.5q$. Drei starke Knoten mit Grad mindestens $1.5q$ sind somit unmöglich. Andererseits $P=\sum_{v\text{ hoch}}a_vb_v\ge W-3Lk\ge(2-u)qk$, also $D\ge2(2-u)k$. Aus D4a folgt $D_w\le28(2+2u)u q$, sodass

$$D-D_w\ge [2(2-u)(1-u)-28(2+2u)u]q>2q$$

für $u\le1/100$. Es sind also genau zwei starke Knoten, in verschiedenen Klassen.

Für einen starken Knoten schreibe die Graddefizite $d_a=q-a$, $d_b=q-b$. Da beide höchstens $q/4$ sind, gilt

$$q(a+b)/2-ab=q(d_a+d_b)/2-d_ad_b\ge(3q/8)(d_a+d_b).$$

Die Summe $D_*$ aller vier Graddefizite der zwei starken Knoten ist daher höchstens $(8/3)f q$. Dieser lineare Verlust ersetzt den Wurzelverlust aus B3 S3.

**Rollen.** Seien die starken Ebenen $x=x_*$ und $y=y_*$ (hier sind $x,y$ Koordinatennamen; in den Formeln unten bleibt $x=k/q$ die normierte Zahl). In jeder H-Klasse verbrauchen die übrigen Ebenen höchstens $k-q+D_*+1$ Überschuss. Daher ist die Zahl ihrer Zweierflächen geteilt durch $q$ höchstens

$$x-1+(8/3)f+1/q=(5/3)(1-x)+(8/3)ux+1/q\le5u.$$

In der dritten Klasse haben mindestens $q-d_{xz}-d_{yz}$ Werte beide starke Ebenen als Nachbarn. Die Anzahl der Werte, bei denen beide Punkte identisch sind, ist höchstens $k+2-q+d_{xy}$ (maximale Multiplizität wie S4). Es verbleiben mindestens $q-D_*-(k-q)-2$ Werte mit zwei Punkten, die sich in beiden Projektionen unterscheiden. Wie S4a gilt: Aus $I$ solchen Werten und Gesamtüberschuss $k$ folgen mindestens $2|I|-k$ echte $(2,2,2)$-Flächen. Der normierte Verlust ist folglich höchstens

$$2D_*/q+3(x-1)+4/q\le(7/3)(1-x)+(16/3)ux+4/q\le8u.$$

Die letzten beiden Abschätzungen benutzen $1-x\le u$, $x\le1+2u$ und $1/q\le u/300$. Die Rollen sind eindeutig, weil $1-8u>5u$. Dies schließt $T>0$ nicht aus; die Multiplikitätsrechnung hat solche Anschlüsse berücksichtigt.

## 2. Teilfrage 2 – gewichtete Kette neu optimiert

### D5. Parametrisierte G1/G2 (Beweis)

Fixiere $u\le1/100$, $0<\varepsilon<u$ und fordere $20/\sqrt q+300/q\le u-\varepsilon$. Gut/schlecht wie B3. Schreibe

$$\ell=1-u,\quad r=1+2u,\quad \delta_L=8u,\quad \delta_H=5u.$$

Zuverlässigkeit eines 4-Schnitts: $K>0$, $b(W)\le\beta K$, mit $0<\beta<1$. Setze

$$B=\frac{r}{1-\beta},\quad A=\ell(1-\delta_L-3\beta B),\quad C=\beta B+\delta_H.$$

Fordere $A>0$. G1a wird zu $K/(Bq)\le g_i\le K/(\ell q)$. In einer Klasse wähle $g_{ij}\ge g_i/3$. Die Zweierkantenbilanz G1b liefert $g_j\ge(1-\delta_L-3\beta B)q$, daher $K\ge A q^2$. Aus $g_i\le q$ folgt $K\le B q^2$. Also $g_i\ge(A/B)q$.

Die G2-Endpunktbilanz (schlecht, gut mit H-Richtung, gut mit L-Richtung) gibt ohne die alte Vergröberung $K\le2q^2$

$$g_{ij}[(1-\delta_L)q-g_{ji}]\le Cq^2.$$

Wähle erneut $g_{ij}\ge A q/(3B)$; dann $g_{ji}\ge d_1 q$, und in Gegenrichtung $g_{ij}\ge d_2 q$, wobei

$$d_1=1-\delta_L-3BC/A,\quad d_2=1-\delta_L-C/d_1,\quad p=\min(d_1,d_2).$$

Fordere $d_1,d_2>1/2$. Für jede Klasse ergibt sich eine eindeutige dominante reziproke L-Richtung; diese bilden die perfekte Paarung des 4-Schnitts. Jede Klasse hat mindestens $p q$ gute dominant gepaarte Knoten. Dieser Teil ist exakt die Kantenbilanz von G1/G2 mit getrennten lokalen L-/H-Verlusten.

### D6. Mittelung statt schlechtester Orientierungsränder (Beweis)

Betrachte den 5-Schnitt mit $K_5=K>0$ und $b_5=b$. Angenommen $b\le c_5K$. Für jede ausgelassene Achse $i$ sei $U_i$ der Überschuss in den nichtzuverlässigen 4-Schnitten, $R_i$ die Menge der zuverlässigen Parameterwerte und $z_i=|R_i|/q$. Jede der zehn Dreierorientierungen liegt in genau zwei Viererorientierungen; daher $\sum_i U_i\le2b/\beta$. Die Anzahl zwei folgt aus den zwei ausgelassenen Achsen eines Tripels. Dieser Faktor ist für die Mittelung wichtig.

Schreibe $\bar z=(\sum_i z_i)/5$. Aus $Aq^2\le K(W)\le Bq^2$ in zuverlässigen Schnitten folgt

$$\bar z\le K/(Aq^3),\qquad \bar z\ge (1-2c_5/(5\beta))K/(Bq^3).\tag{D6a}$$

Für die Dreierorientierung $T=I\setminus\{i,j\}$ sei $b_T$ ihr schlechter Überschuss. Im Parameterrechteck $R_i\times R_j$ steckt mindestens $K-U_i-U_j-b_T$ guter Überschuss. Andererseits ist dieser höchstens $r q^3 z_i z_j$. Summiere über alle zehn Paare:

$$10K-4\sum_i U_i-b\le r q^3\sum_{i<j}z_i z_j\le10r q^3\bar z^2.$$

Die letzte Ungleichung ist $\sum z_i^2\ge5\bar z^2$. Mit D6a folgt bei $t=c_5/\beta$ und positivem $M=1-(4/5+\beta/10)t$

$$K\ge M A^2q^3/r,\qquad \bar z\ge (1-2t/5)M A^2/(Br).\tag{D6b}$$

### D7. Vier Unverträglichkeiten statt Vereinigungsabschätzung (Beweis)

An einem gleichverteilten Punkt des 5-Würfels wähle in jedem der fünf 4-Schnitte seine dominante Paarung, falls zuverlässig, sonst irgendeine Paarung. Für je zwei verschiedene ausgelassene Achsen $i,j$ ist eine Unverträglichkeit vorhanden, wenn der Partner von $j$ in der Paarung ohne $i$ verschieden vom Partner von $i$ in der Paarung ohne $j$ ist. Es gibt genau $3^5=243$ Paarungstupel. Die exakte vollständige Aufzählung im beigefügten Code ergibt die Verteilung

| Zahl Unverträglichkeiten | Tupel |
|---:|---:|
| 4 | 15 |
| 5 | 72 |
| 7 | 60 |
| 8 | 90 |
| 10 | 6 |

Insbesondere mindestens vier bei jedem Punkt. Die endliche Aufzählung ist hier der Beweis der kleinen kombinatorischen Hilfsaussage, nicht ein Zufallstest.

Ist der 4-Schnitt ohne $i$ zuverlässig und der Knoten mit Parameter $j$ gut und dominant, so stimmt seine intrinsische L-Rolle mit dem betreffenden Partner überein. Sind beide gerichteten Bedingungen für $i,j$ erfüllt, ist das Paar verträglich. Somit kann jede Unverträglichkeit durch wenigstens eine fehlgeschlagene gerichtete Bedingung bezahlt werden. Die Erfolgswahrscheinlichkeit der Bedingung $(i,j)$ ist mindestens $z_i p$ (bedingt auf den Wert von $i$ ist der Wert von $j$ uniform). Erwartungswerte ergeben

$$4\le \mathbb E[\#\text{ Unverträglichkeiten}]\le \sum_{i\ne j}(1-z_i p)=20(1-p\bar z).$$

Widerspruch zu D6b, falls

$$\boxed{\frac{pA^2}{Br}(1-2t/5)(1-(4/5+\beta/10)t)>4/5.}\tag{D7}$$

Damit ist $b_5>c_5 K_5$ für jeden aktiven 5-Schnitt bewiesen. G5 summiert dies exakt, ohne zusätzlichen Verlust außer dem unvermeidlichen Faktor 10 der zehn Dreierorientierungen: der schlechte Anteil im überschussgewichteten globalen Mittel ist mindestens $\kappa=c_5/10=\beta t/10$. Keine Orientierung einzeln wird so eingeschränkt.

## 3. Teilfrage 3 – Formel, Parameterwahl und Schwelle

### D8. Endliche Formel (Beweis)

Für alle ganzzahligen $q\ge3$ definiere die ursprüngliche M6-Quote $b_0(q)=(1-q^{-2})/2$ und

$$b_{\rm loc}(q)=\begin{cases}b_0(q),&q<24,\\\max\{b_0(q),1-\widehat e(q)\},&q\ge24.\end{cases}$$

Für zulässige feste Parameter nach D5–D7 und $Q_s$ mit $20/\sqrt{Q_s}+300/Q_s\le u-\varepsilon$ setze

$$b(q)=\begin{cases}b_{\rm loc}(q),&q<Q_s,\\(1-\kappa)b_{\rm loc}(q)+\kappa(1+\varepsilon),&q\ge Q_s.\end{cases}$$

Da $b_{\rm loc}\le1$, liefert D7 in der zweiten Zeile eine gültige Untergrenze für die überschussgewichtete mittlere Quote; die erste Zeile gilt bereits lokal. Summiere wie B3 C1, dann $Z+G\ge b(q)qJd/3$. Die Verstärkung aus L9 folgt auch für ein Mittel anstelle eines lokalen Minimums: Aus $Z\ge(q+1)^2(nd-P_1)/2$ und $G\ge0$ folgt

$$Z+G+qP_1\ge\left(1-\frac{2q}{(q+1)^2}\right)(Z+G)+qnd.$$

Somit ist mit $J=\binom{q+2}{2}$

$$\Gamma(q)=\left(1-\frac{2q}{(q+1)^2}\right)\frac{b(q)}3+\frac{2}{q+1},$$

$$\boxed{\Delta(q,q+2,q)\ge\left\lceil\frac{(q-1)q^q}{qJ(1-\Gamma(q))+q+1}\right\rceil.}\tag{D8}$$

Für die angegebenen Parameter ist der Nenner positiv (unterhalb $Q_s$ gilt $b\le1$, oberhalb $Q_s$ gilt $b\le1+\varepsilon$ bei riesigem $q$). Für echte Arrays ist $H_0=0$ zulässig. Keine zusätzliche Behauptung über die genaue lokale endliche Minimalquote.

Die erste strikte Verbesserung der **hier gewählten** endlichen Formel gegenüber M6 mit $b_0$ tritt bei $q=1215$ ein. Die Differenz $1-\widehat e(q)-b_0(q)=1/2-10/\lfloor\sqrt q\rfloor-250/q+1/(2q^2)$ steigt mit $q$ (zwischen den Sprüngen von $\lfloor\sqrt q\rfloor$ strikt, an den Sprüngen ebenfalls). Bei 1214 ist sie $-2411/50109064$, bei 1215 ist sie $3046/25095825$. Der Code prüft die ganzzahligen aufgerundeten Grenzen bei 1215 exakt. Auch für jedes größere $q$ verbessert sich die aufgerundete Grenze strikt: Für $q\ge1215$ ist der Unterschied der beiden ungerundeten Ausdrücke mindestens $(b(q)-b_0(q))q^{q-2}/24>1$, weil $qJ\ge q^3/2$, beide Nenner höchstens $q^3$ sind und $1-2q/(q+1)^2\ge1/2$. (L8 heißt in A2 bereits $b'_q$; hier wird wie im Auftrag mit der ausdrücklich genannten ursprünglichen Quote $b_0$ verglichen, nicht behauptet, dass jede mögliche optimierte L8-Auswertung erst bei 1215 besser wird.)

### D9. Expliziter Gewinn als Parameterfunktion (Beweis)

Schreibe $a=\kappa\varepsilon=\beta t\varepsilon/10$. Für $q\ge Q_s$ ist $b(q)\ge1+a-\widehat e(q)$. Daher $\gamma\ge (1+a-\widehat e(q))/3$. Wie B3 C2, für $a>\widehat e(Q)$ und $q\ge Q\ge Q_s$,

$$\frac{\Delta}{q^{q-2}}\ge\frac{1-1/Q}{1/3-(a-\widehat e(Q))/6+3/Q}.$$

Hier wird der normierte Nenner mit höchstens $3/Q$ zusätzlich zum Hauptterm abgeschätzt, exakt wie in C2. Somit ist eine explizite Funktion für den erzielbaren Gewinn

$$\boxed{\eta(Q)=\frac{1-1/Q}{1/3-(\beta t\varepsilon/10-\widehat e(Q))/6+3/Q}-3.}\tag{D9}$$

Jede kleinere positive rationale Zahl ist ebenfalls zulässig. Der asymptotische Gewinn aus D9 ist $3a/(2-a)$; dies ist keine Behauptung, dass die tatsächliche Leitkonstante diesen Wert annimmt.

### D10. Geprüfte Parameter und beste Wahl im angegebenen Raster (Beweis)

Alle Entscheidungen wurden mit `Fraction` getroffen. Raster: $u=i/10000$, $1\le i\le100$; $\beta=j/10000$, $1\le j\le400$; $\varepsilon=u-10^{-6}$; $t$ in Schritten $1/10000$ bis $1/4$. Bei jedem Paar $(u,\beta)$ wird das größte zulässige $t$ per binärer Suche gefunden (die linke Seite D7 fällt in diesem Intervall). Optimiert wird $a$, nicht eine unbewiesene globale Optimumsaussage. Das Rastermaximum lautet

| Parameter | exakter Wert |
|---|---:|
| $u$ | $1/625$ |
| $\varepsilon$ | $1599/1000000$ |
| $\delta_L$ | $8/625$ |
| $\delta_H$ | $1/125$ |
| $\beta$ | $71/10000$ |
| $t$ | $121/2000$ |
| $c_5=\beta t$ | $8591/20000000$ |
| $\kappa$ | $8591/200000000$ |
| $a$ | $13737009/200000000000000$ |

Die linke Seite D7 minus $4/5$ ist exakt

`54355229363359016926388982571/5133501500989198684692382812500000 > 0`.

$A\approx0.964134$, $B\approx1.010374$, $p\approx0.939496$. Die Stabilitätsschwelle $Q_s=(21\cdot10^6)^2=441000000000000$ genügt. Die folgenden beiden Paare sind exakt nach D9 geprüft:

| $\eta$ | hinreichende Schwelle $Q$ |
|---:|---:|
| $8\cdot10^{-8}$ | $640000000000000000$ |
| $10^{-7}$ | $25000000000000000000$ |

Die höhere Konstante ist die Hauptergebniswahl, die niedrigere illustriert den Schwellenkompromiss. Asymptotisch liefert dieselbe Wahl etwa $1.0303\cdot10^{-7}$ Zusatzkonstante. Keine Behauptung, dass feinere Raster keine weitere Verbesserung liefern.

## 4. Grenze und Prüfpflicht

**Status: Beweis (Grenze dieser konkreten hinreichenden Konstantenkette).** Der Richtwert ist mit D5–D7 nicht erzielbar: Aus D7 folgt insbesondere $p A^2/(Br)>4/5$. Wegen $p\le1$, $B,r\ge1$ und $A\le1-3\beta$ muss $\beta<0.037$ gelten (denn $0.889^2<4/5$). Weiter folgt aus D7 $1-(4/5+\beta/10)t>4/5$, somit $t<1/4$. Mit $\varepsilon<u\le0.01$ ergibt sich $a<0.01\cdot0.037\cdot0.25/10=9.25\cdot10^{-6}$. Der asymptotische Gewinn $3a/(2-a)$ ist deshalb kleiner als $1.4\cdot10^{-5}$, sogar ohne lokalen Fehler. Dies ist eine Grenze der hier verwendeten Zertifikatsbedingungen und der daraus gewählten Gewinnformel, **keine** obere Schranke für die wirkliche Kopplungsstärke oder die tatsächliche CAN. Der verbleibende Verlust sitzt primär in der Zuverlässigkeitsschwelle und der Umwandlung von $\beta t$ in $\kappa$, ferner in der kleinen guten Toleranz $\varepsilon$. Für den Richtwert müsste insbesondere die gewichtete globale Obstruktion substanziell schärfer werden. Die lokale Fehlerrate ist dagegen tatsächlich verbessert.

**Status: Beweis (Prüfung der lokalen Zeugen).** Die D1-Abschätzung ist allgemein für jeden lochfreien Projektionsgraphen der vorgegebenen Art bewiesen; sie beruht weder auf $T=0$ noch auf eindeutigen Geradenbelegungen. Die Muster aus B3 wurden unabhängig aus ihren Punktlisten konstruiert (S0 ist die Diagonale). S0 hat $k=X=W=T=0$; es wird nicht normiert. S1, Muster (6) und K2 haben für großes $q$ Quoten nahe 2, 2 bzw. 3 und sind nicht gut; kein Stabilitätswiderspruch. S2 und S3(q) haben die erforderlichen zwei großen Ebenen, $q-2$ bzw. $q-1$ echte L-Zweierflächen, und geringe H-Restüberschüsse; bei den hier hohen Schwellen erfüllen sie die neue lineare Stabilitätsstruktur. Der Zeuge S3(3) ist die Punktmenge $\{(0,b,b):b=0,1,2\}\cup\{(a,0,a):a=0,1,2\}$ mit $k=2$, $X=16$, $T=2$, $W=10$ und $\rho=14/15$. D1 gilt auch an diesem Zeugen; D3/D4 setzen explizit größere $q$ voraus. Der Code prüft D1 mit beiden Parameterwahlen, D2 und die Quotengrenze an allen vorgeschriebenen aktiven Mustern bei $q=3,4,5,8,16,24,32,64$. Bei K2 bleiben die B3-Konten und die schlechte Rolle unverändert. Die Hoch-schwellen-Stabilität selbst wird symbolisch bewiesen, nicht durch numerische Würfel in der Größenordnung von $Q_s$ getestet.

## 5. Reproduzierbare exakte Rechnung

**Status: Beweis (ausgeführte Rechnung; Rastermaximum, endliche Paarungsaufzählung und lokale Kontrollen).** Der Code benötigt nur die Python-Standardbibliothek. Dezimalangaben dienen ausschließlich der Anzeige; alle Entscheidungen, Schwellen und Testungleichungen werden exakt mit Ganzzahlen oder Brüchen gerechnet.

```python
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import isqrt

def ceil(x): return -(-x.numerator//x.denominator)
def rootceil(x):
    z=isqrt(ceil(x)); return z if z*z>=x else z+1

def chain(u,beta):
    l=1-u; r=1+2*u; dl=8*u; dh=5*u
    B=r/(1-beta); A=l*(1-dl-3*beta*B)
    if A<=0: return None
    C=beta*B+dh
    d1=1-dl-3*B*C/A
    if d1<=F(1,2): return None
    d2=1-dl-C/d1; d=min(d1,d2)
    if d<=F(1,2): return None
    s=d*A*A/(B*r)
    if s<=F(4,5): return None
    return A,B,C,d,s

def ok(s,beta,t):
    return s*(1-F(2,5)*t)*(1-(F(4,5)+beta/10)*t)>F(4,5)

best=None
for i in range(1,101):
    u=F(i,10000); eps=u-F(1,10**6)
    for j in range(1,401):
        beta=F(j,10000); ch=chain(u,beta)
        if ch is None:continue
        lo,hi=0,2500
        while lo+1<hi:
            mid=(lo+hi)//2
            if ok(ch[-1],beta,F(mid,10000)):lo=mid
            else:hi=mid
        t=F(lo,10000); a=beta*t*eps/10
        if best is None or a>best[0]:best=(a,u,beta,t,eps)
print('grid best a,u,beta,t,eps',best)
a,u,beta,t,eps=best
A,B,C,d,s=chain(u,beta)
print('A,B,C,d,s decimal',*[float(z) for z in (A,B,C,d,s)])
print('pairing margin exact',s*(1-F(2,5)*t)*(1-(F(4,5)+beta/10)*t)-F(4,5))
assert ok(s,beta,t)
Qst=(21*10**6)**2
assert F(20,isqrt(Qst))+F(300,Qst)<=u-eps

def eg(q):return F(10,isqrt(q))+F(250,q)
def b0(q):return (1-F(1,q*q))/2
def b_local(q):return max(b0(q),1-eg(q)) if q>=24 else b0(q)
def gamma(q,b):return (1-F(2*q,(q+1)**2))*b/3+F(2,q+1)
def bound(q,b):return ceil(F((q-1)*q**q)/(q*F((q+2)*(q+1),2)*(1-gamma(q,b))+q+1))
first=next(q for q in range(24,2000) if b_local(q)>b0(q))
print('first local improvement',first, 'difference',b_local(first)-b0(first),'previous',1-eg(first-1)-b0(first-1))
print('M6 integer strictly improves',bound(first,b_local(first))>bound(first,b0(first)))
assert bound(first,b_local(first))>bound(first,b0(first))
# guarantee strict integer difference for all later q: difference in real d >1 via lower bound on delta b and numerator.
# difference = N*qJ*(1-2q/(q+1)^2)*delta_b/(3*den1*den0), den_i <= qJ+q+1.
# for q>=first, qJ>=q^3/2, qJ+q+1<=q^3 for q>=5, factor>=1/2, q-1>=q/2
# difference >= delta_b*q^(q-2)/24.
assert (b_local(first)-b0(first))*first**(first-2)>24
for eta,Q in [(F(8,10**8),64*10**16),(F(1,10**7),25*10**18)]:
    e=eg(Q)
    assert Q>=Qst and a>e
    margin=1-F(1,Q)-(3+eta)*(F(1,3)-(a-e)/6+F(3,Q))
    print('eta,Q,margin',eta,Q,margin)
    assert margin>=0
# Exact pairing count
I=range(5); P=[]
for i in I:
    x,y,z,w=[j for j in I if j!=i]
    P.append([{x:y,y:x,z:w,w:z},{x:z,z:x,y:w,w:y},{x:w,w:x,y:z,z:y}])
counts=Counter(sum(p[i][j]!=p[j][i] for i,j in combinations(I,2)) for p in product(*P))
assert min(counts)==4
print('pair mismatches',sorted(counts.items()))
# Exact local tests, including the q=3 witness S3.
def patterns(q):
    R=range(q)
    return dict(S0={(a,a,a) for a in R},S1={(0,b,b) for b in R}|{(a,a,a) for a in R if a}, S2={(0,b,b) for b in R if b}|{(a,0,(a+1)%q) for a in R if a}, S6={(0,b,b) for b in R}|{(a,a,(a+1)%q) for a in R if a}, S3={(0,b,b) for b in R}|{(a,0,a) for a in R if a}, K2={(a,b,(-a-b)%q) for a,b in product(R,repeat=2)})
def local(q,S):
    verts=[]; edges=set(); k=len(S)-q
    for i in range(3):
        js=[j for j in range(3) if j!=i]
        for v in range(q):
            W=[w for w in S if w[i]==v]; assert W
            a,b=[len({w[j] for w in W}) for j in js]
            verts.append(((i,v),len(W),a,b))
    for w in S:
        for i,j in combinations(range(3),2):edges.add(((i,w[i]),(j,w[j])))
    X=sum(a*b-m for _,m,a,b in verts)
    T=sum(all(((i,w[i]),(j,w[j])) in edges for i,j in combinations(range(3),2)) for w in product(range(q),repeat=3) if w not in S)
    W=X-3*T
    if k==0: assert X==W==T==0; return None
    rho=F(3*q*k-X,q*k)+F(3*T,(q+2)*k)
    h=min(q,k+1)
    for H,alpha,lam in [(h,F(1,4),F(1)),(q,F(3,4),F(1,2))]:
        c=(1-alpha)/(2*(1+alpha))
        L=rootceil(F(k)/(lam*c))
        for L in {L,L+1,max(q,L)}:
            assert L*L*lam*c>=k
            high=[v for v,m,a,b in verts if min(a,b)>L]
            strong={v for v,m,a,b in verts if v in high and min(a,b)>=alpha*H}
            weak=set(high)-strong
            E=sum(v in strong and w in strong for v,w in edges)
            fs=sum(F(H,2)*(a+b)-a*b for v,m,a,b in verts if v in strong)
            dw=sum(a+b for v,m,a,b in verts if v in weak)
            assert X<=3*L*k+H*(q+k)+H*E-fs-(1-lam)*c*H*dw
            R=[sum(v[0]==i for v in strong) for i in range(3)]
            assert E<=sum(R[i]*R[j] for i,j in combinations(range(3),2))
    if q>=24: assert rho>=1-eg(q)
    return rho
for q in (3,4,5,8,16,24,32,64):
    res={n:local(q,S) for n,S in patterns(q).items()}
    if q==3: assert res['S3']==F(14,15)
    print('q',q,'rho',res)
# Additional rational checks of uniform numerical estimates in D3/D4.
assert 9*10<100 and 9*F(40,3)<121
assert F(12*24,24-4)<15
assert F(42*24,24//4-1)==F(1008,5) < 202
assert 75*F(13,12)<82
assert F(48*4*10**6,10**6-1)<193
U=F(1,100)
assert 9*28*(1+2*U)<17**2
assert 2*(2+2*U)+F(3,14)*(1+2*U)<F(9,2)
assert 2*(2-U)*(1-U)-28*(2+2*U)*U>2
assert F(5,3)+F(8,3)*(1+2*U)+F(1,300)<5
assert F(7,3)+F(16,3)*(1+2*U)+F(4,300)<8
assert F(889,1000)**2<F(4,5)
amax=F(1,100)*F(37,1000)*F(1,4)/10
assert 3*amax/(2-amax)<F(14,10**6)
print('D3/D4 and chain ceiling rational checks OK')

```

Tatsächliche Rohausgabe:

```text
grid best a,u,beta,t,eps (Fraction(13737009, 200000000000000), Fraction(1, 625), Fraction(71, 10000), Fraction(121, 2000), Fraction(1599, 1000000))
A,B,C,d,s decimal 0.9641339547265586 1.0103736529358445 0.015173652935844497 0.9394958638578869 0.8615888941277464
pairing margin exact 54355229363359016926388982571/5133501500989198684692382812500000
first local improvement 1215 difference 3046/25095825 previous -2411/50109064
M6 integer strictly improves True
eta,Q,margin 1/12500000 640000000000000000 17110276458357133/12000000000000000000000000
eta,Q,margin 1/10000000 25000000000000000000 3446352256531183/375000000000000000000000000
pair mismatches [(4, 15), (5, 72), (7, 60), (8, 90), (10, 6)]
q 3 rho {'S0': None, 'S1': Fraction(2, 1), 'S2': Fraction(1, 1), 'S6': Fraction(19, 15), 'S3': Fraction(14, 15), 'K2': Fraction(9, 5)}
q 4 rho {'S0': None, 'S1': Fraction(2, 1), 'S2': Fraction(1, 1), 'S6': Fraction(3, 2), 'S3': Fraction(1, 1), 'K2': Fraction(2, 1)}
q 5 rho {'S0': None, 'S1': Fraction(2, 1), 'S2': Fraction(1, 1), 'S6': Fraction(57, 35), 'S3': Fraction(36, 35), 'K2': Fraction(15, 7)}
q 8 rho {'S0': None, 'S1': Fraction(2, 1), 'S2': Fraction(1, 1), 'S6': Fraction(9, 5), 'S3': Fraction(21, 20), 'K2': Fraction(12, 5)}
q 16 rho {'S0': None, 'S1': Fraction(2, 1), 'S2': Fraction(1, 1), 'S6': Fraction(23, 12), 'S3': Fraction(25, 24), 'K2': Fraction(8, 3)}
q 24 rho {'S0': None, 'S1': Fraction(2, 1), 'S2': Fraction(1, 1), 'S6': Fraction(76, 39), 'S3': Fraction(161, 156), 'K2': Fraction(36, 13)}
q 32 rho {'S0': None, 'S1': Fraction(2, 1), 'S2': Fraction(1, 1), 'S6': Fraction(267, 136), 'S3': Fraction(279, 272), 'K2': Fraction(48, 17)}
q 64 rho {'S0': None, 'S1': Fraction(2, 1), 'S2': Fraction(1, 1), 'S6': Fraction(349, 176), 'S3': Fraction(357, 352), 'K2': Fraction(32, 11)}
D3/D4 and chain ceiling rational checks OK
```

## 6. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Ein Durchgang abgeschlossen. Teilfrage 1 erreicht die geforderte Exponentenverbesserung; Teilfrage 2 liefert die lineare Stabilität und die gemittelte Paarungsobstruktion; Teilfrage 3 liefert eine rationale endliche Formel und explizite Schwellen. Prüfpflicht erfüllt durch die symbolischen Argumente und die angegebenen exakten Rechnungen. Nicht erreicht: der Richtwert $10^{-3}$ bei $10^{12}$; keine globale Optimierung über alle möglichen Kopplungsbeweise, keine exakte Bestimmung der lokalen Quote. Gegenleseschwerpunkte sind D1 (Defizitverrechnung ohne Zeilenmultiplizität), D4a (linearer Rollenverlust), D6 (zweifache Orientierungssumme), D7 (gerichtete Ereignisse und endliche Paarungsaufzählung) sowie D8/D9 (Normierung). Keine Repo-Änderung, keine Literaturrecherche, keine weitere Iteration.

**Bestes hier explizit zertifiziertes $\eta=10^{-7}$ bei $Q=25000000000000000000$; die endliche Formel schlägt die ursprüngliche M6 ab $q=1215$.**
