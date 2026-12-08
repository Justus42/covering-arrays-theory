# R3-TQ-GERADEN — Wiederholungsfreies Scheinkonto in M3(0)

**Ergebnis (Beweis für die additive Relaxation M3, Gegenlese ausstehend): Nein.** Bereits das bekannte Muster (6) aus `R3_TQ_ORDNUNG_CHATGPT.md` liefert, zusammen mit dem neutralen Schnitt S₀ und einem neuen Anschlusskonto, eine Folge ganzzahliger additiver Scheinkonten mit

$$R=0,\qquad d=(6+o(1))q^{q-2},\qquad \frac{Z+G+qP_1}{qJd}=\frac23-\frac4{3q}+\frac1{q+2}+\frac2{q+1}\longrightarrow\frac23.$$

Insbesondere ist die verlangte feste Schranke $\gamma=3/4<1$ für alle hinreichend großen $q$ möglich. Der Mechanismus ist genau die im Auftrag angesprochene Gewichtung: Alle lokalen Dreifachanschlüsse kommen im Anschlusskonto von Außenpunkten mit $D(w)=n=q+2$. Das Konto ist **kein echtes Array** und macht keine Aussage über flächentreue Kopplung M3+.

## 0. Lesebasis und Rahmen

**Status: Beweis (dokumentierter Abruf).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, fixierter Commit [`fd5f4d26822543bc595408120d23f8a14f20bde7`](https://github.com/Justus42/covering-arrays-theory/commit/fd5f4d26822543bc595408120d23f8a14f20bde7).

| Datei unter `docs/fernziel/` | Verwendung | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_GERADEN.md` | vollständig, nochmals am Commit | `297b7ee4bb44ddee079999dda715f35ee642f86b` |
| `R3_TQ_3D_REICHWEITE_CHATGPT.md` | vollständig | `8f5c7f8b3df6cfeb52cf8c6061f06031e5effc06` |
| `R3_TQ_SCHEINKONTO_PRUEFUNG_CLAUDE.md` | vollständig | `4aa42e17b9c39e4d9d709b454e539074f8453b9d` |
| `R3_TQ_ORDNUNG_CHATGPT.md` | ausdrücklich verlangtes Muster (6) | `73de8c00b21b6fce2fb52f51cfdb53ba77abaefe` |

Keine Literaturrecherche, keine Repo-Änderung, kein Vorgriff auf den parallelen Auftrag A. Die Kalibrierungen $C_{\rm lin}$, K2 und die Messwerte sind aus der angegebenen Lesebasis entnommen; die ursprünglichen Arrays wurden nicht geöffnet. Eigener exakter Kontrollcode steht in §5.

Notation wie dort: $n=q+2$, $B=q^q$, $J=\binom n2$, $N=B+d$, $E$ leere 2-Flächen, $R=nd-P_1$. Für die globalen Außenpunkte bezeichne $V_j$ die Zahl mit $D(w)=j$. Die M3-Definition in §4.1 der Reichweiten-Datei wird unverändert benutzt, insbesondere Marginalkonsistenz **in der Verteilung**, nicht flächentreue gemeinsame Realisierung.

## 1. Prüfung der Notiz zu R

**Status: Beweis.** Setze $A_q=(q+1)^2/2$. Aus (18), $Z\ge A_q R$, und K4a folgt mit $P_1=nd-R$ exakt

$$
(A_q-q)R\le (qJ+q+1-qn)d+qE-(q-1)B-H_0-G.\tag{G1}
$$

In der Tat ist nach K4a die rechte Seite gleich $Z-qR$. Die Ungleichung ist somit genau (18), umgeschrieben. Für echte Arrays ($E=0$) dürfen $H_0,G\ge0$ auf der rechten Seite verworfen werden. Es ist **nicht nötig**, $H_0=G=0$ anzunehmen, wie es die Notiz zunächst tut. Bei $d=cB/q^2$ mit festem $c>0$ (bzw. $d=(c+o(1))B/q^2$) ergibt Division durch $(A_q-q)nd>0$

$$\frac R{nd}\le 1-\frac2c+o(1).\tag{G2}$$

Hier sind $(A_q-q)n\sim q^3/2$, $qJ+q+1-qn\sim q^3/2$ und $(q-1)B/[(A_q-q)nd]\to2/c$. Die Notiz ist also korrekt, mit dem angegebenen asymptotischen Zusatz. Sie erzwingt $R=o(nd)$ nur im Grenzregime $c=2+o(1)$, nicht für jedes feste $c>2$. Bei R9 mit $c=6$ und $R/(nd)=1/3$ ist die asymptotische rechte Seite $2/3$. Die gemessenen Wiederholungsquoten der Lesebasis (ca. 0,03 und 0) liegen darunter; aus diesen zwei kleinen Arrays folgt keine asymptotische Seltenheitsaussage.

Für die lokale Prüfung von (18) ist nützlich, $r_S=\sum_{i\text{ frei}}(|S|-|\pi_i(S)|)$ zu schreiben. Jede lokale Koordinatengerade liegt in zwei lokalen 2-Flächen; (17) gibt daher

$$Z_S\ge(q+1)r_S.\tag{G3}$$

Auch bei leeren Ebenen gilt dies, weil deren Wiederholungsbeitrag null ist. Die Summation von (G3) reproduziert (18), denn jede globale Richtung kommt in $\binom{n-1}2$ Dreierorientierungen vor und jede 2-Fläche in $q$ Schnitten. Die vorgeschriebenen Prüfungen folgen in §4.

## 2. Lokaler Zeuge ohne Wiederholung

**Status: Beweis.** Schreibe $k_*=q-1$. Verwende exakt Muster (6), hier $S_*$ genannt:

$$S_*=\{(0,b,b):b\in\mathbb Z/q\mathbb Z\}\cup\{(a,a,a+1):a\ne0\}.$$

Die Addition ist modulo $q$; keine Körperstruktur nötig. Die neutrale Belegung ist $S_0=\{(a,a,a):a\in[q]\}$. Für $S_*$ gilt:

$$\boxed{k=k_*,\ e=0,\ r_S=0,\ X_S=(q+4)k_*,\ Z_S=(2q-4)k_*,\ T_S=k_*,\ W_S=(q+1)k_*.}\tag{G4}$$

Beweis:

1. $|S_*|=2q-1$ und alle Koordinatenwerte kommen in jeder der drei Achsen vor. Innerhalb jeder Teilmenge sind alle Paarprojektionen injektiv; zwischen ihnen unterscheidet sich $x$, und die $yz$-Paare sind diagonal bzw. nichtdiagonal. Also $|\pi_i(S_*)|=2q-1$ für alle $i$ und $r_S=0$.
2. In der $x$-Klasse liegen eine volle Permutation und $q-1$ Singletons. Die volle Permutation trägt $q(q-1)$ Kreuzungen bei. In der $y$- und der $z$-Klasse liegen jeweils $q-1$ Zweierflächen und ein Singleton. Beide Koordinatenwerte unterscheiden sich in jeder Zweierfläche, daher sind sie **zweipunktige partielle Permutationen**, nicht Zweierflächen in Geradenlage. Jede trägt $2\cdot2-2=2$ Kreuzungen bei. Somit $X_S=(q+4)k_*$ und $Z_S=3qk_*-X_S=(2q-4)k_*$.
3. Ein Dreieck im Projektionsgraphen mit $x=a\ne0$ ist notwendigerweise $(a,a,a+1)\in S_*$. Für $x=0$ bestehen alle $xy$- und $xz$-Anschlüsse; die $yz$-Kanten sind die $q$ diagonalen Paare und die $q-1$ verschobenen Paare. Genau die verschobenen liefern Außenpunkte $(0,a,a+1)$, $a\ne0$. Also $T_S=k_*$. R1 gibt $W_S=X_S-3T_S=(q+1)k_*$.

Bei $S_0$ sind alle sechs Größen null (einschließlich $k$ und $e$), und alle drei Projektionen haben Größe $q$. Beide Muster sind tatsächliche ganzzahlige lokale Belegungen. Insbesondere erfüllt $S_*$ die vollständige lochfreie Überdeckung und das Verbot wiederholter Geraden exakt.

**Status: Beweis.** Werden die $T_S$ Dreifachanschlüsse mit $D(w)=n$ markiert, dann

$$\widetilde T_S=\frac{3q}{n}k_*,\qquad \frac{Z_S+\widetilde T_S}{3qk_*}=\frac23-\frac4{3q}+\frac1n.\tag{G5}$$

Damit ist $W_S+3T_S-\widetilde T_S=(q+4-3q/n)k_*\sim qk_*$ gerade **nicht** $o(qk_*)$. Das allein wäre noch kein Nein zu Teilfrage 1; notwendig ist die Konsistenz des Anschlusskontos mit den additiven globalen Marginalen. Diese wird jetzt hergestellt.

## 3. Globales ganzzahliges Scheinkonto

### 3.1 Flächen, Geraden, Projektionen

**Status: Beweis innerhalb M3.** Sei $M=B/q$ die Zahl der Schnitte je Dreierorientierung. Wähle $a_*=d/k_*$ aktive Schnitte, mit $a_*$ durch 3 teilbar und $a_*\le M$; die konkrete Wahl von $d$ folgt unten. Je ein Drittel der aktiven Schnitte hat die volle Permutation in jeder der drei Klassen. Die übrigen $M-a_*$ Schnitte sind $S_0$. Je Orientierung gilt $\sum k=d$.

Wie in R9 werden Koordinatenwerte und Positionen symmetrisiert. Die lokalen Belegungen bleiben ganzzahlig, und sämtliche Profilhäufigkeiten pro Orientierung sind ganzzahlig. Auf einer bestimmten 2-Flächenorientierung ergibt sich, unabhängig von der dritten freien Achse:

- $a_*/3=d/(3k_*)$ volle Permutationen;
- $2a_*k_*/3=2d/3$ zweipunktige partielle Permutationen (beide freien Koordinaten verschieden);
- sonst Singletons, keine leeren Flächen.

Ihre Überschüsse summieren sich je Orientierung zu $d/3+2d/3=d$. Unter unabhängigen Permutationen der Koordinatenwerte sind die konkreten Flächenmuster jedes dieser Typen jeweils austauschbar. Daher stimmen die Flächenmarginalverteilungen aus allen Dreierorientierungen überein. Alle belegten Geraden sind Singletons, alle übrigen leer; die Projektion in jeder Richtung hat $B+d$ verschiedene Elemente. Entsprechend stimmen die Geraden- und Zellenmarginalen in der Verteilung überein. Keine flächenweise gemeinsame Belegung wird behauptet.

Durch Summation von (G4) über $\binom n3=qJ/3$ Dreierorientierungen und Division durch $q$ bei Flächenkonten folgt

$$\boxed{E=R=0,\quad P_1=nd,\quad X=\frac{q+4}{3}Jd,\quad Z=\frac{2q-4}{3}Jd,\quad U_3=\binom n3 d.}\tag{G6}$$

Dabei ist $U_3=\sum_{w\notin A}\binom{D(w)}3=\sum_S T_S$ das dritte Anschlussmoment. Die lokalen Wiederholungszahlen sind nicht nur im Mittel null: **jeder einzelne Schnitt hat $r_S=0$**.

### 3.2 Globales Anschlusskonto und K4a

**Status: Beweis innerhalb M3.** Setze $V=q^n-N=(q^2-1)B-d$ und wähle

$$\begin{aligned}
V_n&=d,\\
V_2&=X-Jd=\frac{q+1}{3}Jd,\\
V_0&=h,\\
V_1&=V-h-V_2-V_n,\\
V_j&=0\quad(j\notin\{0,1,2,n\}).
\end{aligned}\tag{G7}$$

Die $d$ Außenpunkte mit $D=n$ sind formal genau die billigen Dreifachanschlüsse. Dann gelten die Anschlussmomente exakt:

$$\sum_j\binom j2V_j=X,\qquad \sum_j\binom j3V_j=U_3,\qquad G=\binom{n-1}2d=\frac{qJ}{n}d.\tag{G8}$$

K4a verlangt

$$h=F_qd-(q-1)B,\qquad F_q=\frac{q^3-2q^2+5q+14}{6}.\tag{G9}$$

Denn $F_q=qJ+q+1-(2q-4)J/3-\binom{n-1}2-qn$. Die erste Anschlussmomentidentität ist ebenfalls genau erfüllt:

$$\sum_j jV_j=V-h+V_2+(n-1)d=q\sum_i|\pi_i|-nN=n(q-1)N.\tag{G10}$$

Zur Kontrolle der Äquivalenz: $X-G=V_2+(n-1)d$ und $h=F_qd-(q-1)B$; Einsetzen und $X+Z=qJd$ geben (G10). Es gibt keinen frei hinzugefügten Momentterm.

### 3.3 Ganzzahlige Wahl und Positivität

**Status: Beweis.** Wähle

$$d=6k_*\left\lceil\frac{(q-1)B}{6k_*F_q}\right\rceil,\qquad a_*=d/k_*,\qquad h=F_qd-(q-1)B.\tag{G11}$$

Für $q\ge3$ ist $F_q>0$. Es folgen $a_*\in6\mathbb Z$, $d\in6\mathbb Z$, $h\in\mathbb Z_{\ge0}$ sowie $0\le h<6k_*F_q=O(q^4)$. Alle Zahlen in (G6)–(G8) sind ganzzahlig. Wegen $F_q\sim q^3/6$ gilt

$$d=(6+o(1))B/q^2,\qquad a_*/M=(6+o(1))/q^2.\tag{G12}$$

Folglich ist $a_*\le M$ für hinreichend große $q$. Weiter $V_2=O(qB)$, $V_n=O(B/q^2)$, $V\sim q^2B$ und $h=O(q^4)=o(q^2B)$. Also $V_1\ge0$ für hinreichend große $q$. (G7) definiert damit ein nichtnegatives ganzzahliges globales Anschlusskonto. Der exakte Test in §5 zeigt Zulässigkeit der konkreten Rundung auch schon für $3\le q\le12$; der asymptotische Beweis benötigt keine endliche Schwelle.

### 3.4 Gerichtete Anschlussmarginale und Gewichte

**Status: Beweis innerhalb M3.** Der entscheidende Zusatz gegenüber R9 ist, dass $U_3>0$. Es genügt nicht, bloß die ungerichteten Momente zu treffen. Für eine feste Dreierorientierung zeigen wir daher die vollständige Übereinstimmung der Häufigkeiten der belegten Achsmengen der lokalen Außenpunkte.

Sei $I$ die Menge der drei freien Achsen. Global verteile die Außenpunkte jeder $D$-Klasse gleichmäßig über die $\binom nD$ möglichen belegten Richtungssets. Für $D=2$ ist die Häufigkeit pro Paar $V_2/J=(q+1)d/3\in\mathbb Z$. Für $D=1$ ist die Häufigkeit pro Richtung $V_1/n\in\mathbb Z$: aus (G10) ist sie $(q-1)N-2V_2/n-d$, und $2V_2/n=(q+1)^2d/3$ ist ganzzahlig. Für $D=n,0$ gibt es nur je ein Richtungsset. Somit sind auch diese gerichteten globalen Häufigkeiten ganzzahlig.

Die lokalen Konten je $I$ ergeben:

- Gesamtzahl lokaler Außenpunkte $V$;
- für jede der drei Richtungen $i\in I$ genau $(q-1)N$ Außenpunkte mit belegter Richtung $i$ (da jede belegte Gerade einen Punkt trägt);
- für jedes der drei Paare $\{i,j\}\subset I$ genau $X/J=(q+4)d/3$ Außenpunkte mit beiden Richtungen belegt (Symmetrie der Rollen und (G4));
- genau $a_*k_*=d$ Außenpunkte mit allen drei Richtungen belegt.

Die Restriktion des globalen Kontos auf $I$ ergibt dieselben vier Arten von Summen: die Gesamtzahl aus (G7), die Einzelrichtung aus (G10), das Paar aus (G8), das Tripel allein aus $V_n=d$. Diese acht Einschlusszählungen (leere Menge, drei Einzelmengen, drei Paare, Tripel) bestimmen durch Inklusion-Exklusion sämtliche acht exakten lokalen Richtungsset-Häufigkeiten. Damit ist die Übereinstimmung **gerichtet**, nicht bloß nach $D_S$.

Insbesondere sind alle lokalen Außenpunkte mit $D_S=3$ vom Typ $D=n$; keiner dieses Typs ist lokal mit $D_S<3$ sichtbar. Für jedes andere lokale Richtungsset können die noch fehlenden externen Richtungen entsprechend den nichtnegativen ganzzahligen globalen Restriktionshäufigkeiten zugeteilt werden. Das kann getrennt je Dreierorientierung geschehen. Symmetrisierung wie in R9 erhält die Verteilungen auf gemeinsamen Flächen, Geraden und Zellen; sie kann auch auf diese Richtungsmarkierungen angewandt werden (Vertauschung der freien und äußeren Rollen bei gleichem Schnittprofil, unter Beibehaltung der jeweiligen Zugehörigkeit zu $I$). Dies ist lediglich eine Zuteilung von Marginalen; keine Behauptung, dass dieselbe Markierung an jedem geometrisch identischen Außenpunkt in allen Schnitten durch ein echtes Array erzeugt wird.

Die exakte Gewichtung (14) wird nicht umgangen:

$$\sum_S\widetilde T_S=\binom n3 d\frac{3q}{n}=q\binom{n-1}2d=qG.\tag{G13}$$

Jede intrinsische lokale Ungleichung von M3 gilt an den tatsächlich konstruierten Mengen $S_0,S_*$; die markierten Anschlusszahlen stimmen mit den globalen Konten überein. Externe Achsrestriktionen, welche aus der Überdeckung außerhalb des betrachteten Schnittes folgen, wären hingegen eine Erweiterung von M3 gemäß dessen Definition §4.1. Die Zuteilung beweist gerade nicht M3+.

### 3.5 Quotient und Antwort

**Status: Beweis für M3(0).** Aus (G6), (G8) und $P_1=nd$ ergibt sich

$$\boxed{\gamma(q)=\frac{Z+G+qP_1}{qJd}=\frac23-\frac4{3q}+\frac1{q+2}+\frac2{q+1}.}\tag{G14}$$

Für $q\ge20$ gilt $\gamma(q)\le2/3+5/(3q)\le3/4$, und die Ganzzahligkeitskonstruktion ist asymptotisch zulässig. Der Grenzwert ist $2/3$. Das Konto liegt in M3(0) und daher in M3($\varepsilon$) für jedes $\varepsilon\ge0$. Es liefert somit insbesondere

$$\gamma^*_{\mathrm{M3}(\varepsilon)}\le\frac23\quad\text{für jedes }\varepsilon\ge0.\tag{G15}$$

Dies ist eine obere Grenze für eine asymptotisch **universell garantierbare** Untergrenze innerhalb der Relaxation, keine obere Grenze für die Quote eines echten Arrays. Ein Optimalitätsnachweis für diese Methodengrenze oder die Konstante innerhalb M3 wird hier ausdrücklich nicht versucht (paralleler Auftrag A).

## 4. Prüfpflicht

**Status: Beweis (symbolische und exakte numerische Kontrolle).** Die folgenden Formeln betreffen sämtliche verlangten Kalibrierungen. Die lokalen Zählwerte sind zusätzlich für $q=3,\ldots,8$ exakt durch die vollständige Punktenumeration in §5 kontrolliert; insbesondere werden alle acht gerichteten Anschlussmengen nachgezählt.

| Muster | $k$ | $e$ | $r_S$ | $X_S$ | $Z_S$ | $T_S$ | $W_S$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S₀ | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S₁ (R8) | $Q$ | 0 | $Q$ | $qQ$ | $2qQ$ | 0 | $qQ$ |
| Muster (6) = S* | $Q$ | 0 | 0 | $(q+4)Q$ | $(2q-4)Q$ | $Q$ | $(q+1)Q$ |
| C_lin, Tripel ohne doppelte Farbe | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C_lin, Tripel mit doppelter Farbe | 0 | $Q$ | 0 | $qQ$ | 0 | 0 | $qQ$ |
| K2 | $qQ$ | 0 | 0 | $3q^2Q$ | 0 | $q^2Q$ | 0 |

Hier $Q=q-1$. G3 gilt für alle Zeilen: bei $S_1$ lautet sie $2qQ\ge(q+1)Q$, bei den übrigen ist die rechte Seite null. Insbesondere wird $S_1$ nicht durch eine universelle lokale Aussage verboten, sondern durch die **Zusatzbedingung** $r_S=0$ aus M3(0) ausgeschlossen. Der C_lin-Typ mit Löchern ist kein lochfreier Schnitt; die robuste G3 respektiert ihn dennoch. G4 und G5 sind Auswertungen eines spezifischen Musters, keine neuen Universalungleichungen.

Explizite kleine wiederholungsfreie Zeugen und der Vergleich S₁:

| q | Muster | $k$ | $X_S$ | $Z_S$ | $T_S$ | $r_S$ | $\frac{Z_S+\widetilde T_S}{3qk}$ bei D=n für Dreifachanschlüsse |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 3 | S₁ | 2 | 6 | 12 | 0 | 2 | 2/3 |
| 3 | S* | 2 | 14 | 4 | 2 | 0 | 19/45 |
| 3 | K2 | 6 | 54 | 0 | 18 | 0 | 3/5 |
| 4 | S₁ | 3 | 12 | 24 | 0 | 3 | 2/3 |
| 4 | S* | 3 | 24 | 12 | 3 | 0 | 1/2 |
| 4 | K2 | 12 | 144 | 0 | 48 | 0 | 2/3 |

Für S₀ und C_lin ist $k=0$, also der normierte lokale Quotient nicht definiert. Bei S* wird nach Einbeziehung der Projektion und der symmetrischen Verteilung daraus der vollständige globale Quotient G14, für $q=3,4$ also $83/90$ bzw. $9/10$. Es wird keine Optimalität der kleinen lokalen Zeugen behauptet.

**Status: Beweis (globale Kalibrierungen).** G1 hat, wie (18), die robuste Lochfassung. Für C_lin gelten $d=R=P_1=Z=G=H_0=0$ und $qE=(q-1)B$, somit Gleichheit $0=0$. G2 ist dort wegen $d=0$ nicht anwendbar. Für K2 sind $R=Z=0$, $P_1=nd$, $E=H_0=0$ und $G=\binom{n-1}2 qd$. Mit G in G1 hat man wiederum Gleichheit. Die vereinfachte Fassung ohne G hat Reserve G. K2 hat $d=(q-1)B$, liegt also außerhalb der festen-c-Asymptotik von G2. Sein Quotient $q/n+2/(q+1)$ stimmt mit der Lesebasis überein und ist bei $q=3,4$ gleich $11/10,16/15$. Er steht nicht im Widerspruch zu G15, denn diese beschränkt eine universell garantierbare Untergrenze, nicht einzelne Konten.

Für R9 (S₀/S₁) gelten $R=nd/3$ und $Z=2qJd/3$. In G1 ist die Reserve $Z-A_qR=(qJd)(2/3-(q+1)/(3q))\ge0$. Die Ausgangsnotiz G2 ist damit kompatibel. Für das neue Konto ist $R=0$, die Reserve in G1 ist schlicht $Z\ge0$. S₀ und S* sind auch nach den lokalen Kriterien von R1–R3 zulässig, da sie tatsächliche Punktmengen sind. Das lokale Muster (6) und das neue Konto sind nicht mit dem C_lin- oder K2-Gesamtprofil zu verwechseln. Die speziellen Kontengleichungen G6–G14 sind Konstruktionseigenschaften, keine Anforderungen an diese anderen Zeugen.

**Status: Beweis (arithmetische Kontrolle).** Kleine vollständige Scheinkonten aus G11:

| q | d | a* | M | H₀ | V₂ | V_n | V₁ | Quotient G14 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 12 | 6 | 9 | 22 | 160 | 12 | 10 | 83/90 |
| 4 | 72 | 24 | 64 | 24 | 1800 | 72 | 1872 | 9/10 |
| 5 | 672 | 168 | 625 | 268 | 28224 | 672 | 45164 | 92/105 |
| 6 | 7470 | 1494 | 7776 | 780 | 488040 | 7470 | 1129200 | 431/504 |
| 7 | 100872 | 16812 | 117649 | 1470 | 9683712 | 100872 | 29643138 | 211/252 |
| 8 | 1608810 | 229830 | 2097152 | 2618 | 217189350 | 1608810 | 836555020 | 37/45 |

Für alle diese Konten ist $R=0$ exakt, nicht gerundet. Die acht gerichteten Restriktionshäufigkeiten wurden für jedes $q=3,\ldots,8$ gegen die expliziten lokalen Punktmengen geprüft, alle gleich. Für $q=9,\ldots,12$ wurden die Kontenformeln, Ganzzahligkeit, K4a und die Momente arithmetisch geprüft, nicht die lokalen Mengen erneut enumeriert. Die beiden realen Messarrays wurden nicht neu ausgezählt; ihre berichteten Wiederholungsquoten motivieren den Auftrag, sind aber nicht Grundlage des Gegenkontos.

## 5. Reproduzierbare Kontrolle (eigener Python-Code, ausgeführt)

**Status: Beweis (exakte endliche Rechnung; der asymptotische Schluss beruht auf §3, nicht auf Extrapolation).** Der folgende Code enumeriert die Kalibrierungen und überprüft das globale Konto mit exakten Brüchen. Ausgabe: sämtliche Assertions bestanden; die kleinen Rohwerte stehen in §4. Python-Standardbibliothek, kein Repo-Code verändert oder ausgeführt.

```python
from itertools import product,combinations,permutations
from collections import Counter
from math import comb
from fractions import Fraction as F

def measure(S,q):
 S=set(S); n=3; k=len(S)-q
 proj=[{tuple(x[j] for j in range(3) if j!=i) for x in S} for i in range(3)]
 e=Z=X=0
 for i in range(3):
  js=[j for j in range(3) if j!=i]
  for v in range(q):
   L=[x for x in S if x[i]==v]; m=len(L)
   a,b=[len({x[j] for x in L}) for j in js]
   e+=not m; X+=a*b-m; Z+=q*max(m-1,0)-(a*b-m)
 flags=Counter()
 for w in product(range(q),repeat=3):
  if w not in S:
   mask=tuple(i for i in range(3) if tuple(w[j] for j in range(3) if j!=i) in proj[i])
   flags[mask]+=1
 T=flags[(0,1,2)]; R=sum(len(S)-len(p) for p in proj)
 assert X==q*(3*k+e)-Z==sum(comb(len(a),2)*c for a,c in flags.items())
 assert Z>=(q+1)*R
 return (k,e,R,X,Z,T,X-3*T),flags, [len(p) for p in proj]

def patterns(q):
 return {'S0':[(a,a,a) for a in range(q)],'S1':[(0,b,b) for b in range(q)]+[(a,a,a) for a in range(1,q)],'S6':[(0,b,b) for b in range(q)]+[(a,a,(a+1)%q) for a in range(1,q)],'Clin-holes':[(0,b,b) for b in range(q)],'K2':[(a,b,(-a-b)%q) for a,b in product(range(q),repeat=2)]}
for q in range(3,9):
 for name,S in patterns(q).items():
  m,flags,p=measure(S,q)
  if q in (3,4): print('local',q,name,m,p,sorted(flags.items()))
  if name=='S6': assert m==(q-1,0,0,(q+4)*(q-1),(2*q-4)*(q-1),q-1,(q+1)*(q-1))
for q in range(3,13):
 n=q+2; J=comb(n,2); B=q**q; M=B//q; k=q-1
 f=F(q**3-2*q*q+5*q+14,6); step=6*k
 d=step*(-(-((q-1)*B)//(step*f))); a=d//k; h=f*d-(q-1)*B
 V=(q*q-1)*B-d; X=F((q+4)*J*d,3); Z=F((2*q-4)*J*d,3); P=n*d; U=comb(n,3)*d; G=comb(n-1,2)*d
 Vn=d; V2=X-J*d; V1=V-h-Vn-V2
 if a>M or V1<0:
  print('global',q,'rounding not feasible',d,a,M,V1);continue
 assert all(v.denominator==1 for v in [h,X,Z,V2,V1]) and 0<=h<step*f
 assert (q*J+q+1)*d==(q-1)*B+h+Z+G+q*P
 assert V1+2*V2+n*Vn==q*n*(B+d)-n*(B+d)
 assert comb(n,2)*Vn+V2==X and comb(n,3)*Vn==U
 # each triple orientation, distribute active counts equally across the three choices of permutation axis
 if q<=8:
  S=patterns(q)['S6']; _,base,_=measure(S,q); _,zero,_=measure(patterns(q)['S0'],q)
  local=Counter({mask:c*(M-a) for mask,c in zero.items()})
  for axis in range(3):
   perm=[axis]+[i for i in range(3) if i!=axis]
   for mask,c in base.items(): local[tuple(sorted(perm[i] for i in mask))]+=c*(a//3)
  for mask in [tuple(c) for r in range(4) for c in combinations(range(3),r)]:
   r=len(mask); expected=F(0)
   for D,v in [(0,h),(1,V1),(2,V2),(n,Vn)]:
    z=D-r
    if 0<=z<=n-3: expected+=F(v*comb(n-3,z),comb(n,D))
   assert local[mask]==expected,(q,mask,local[mask],expected)
 print('global',q,'d',d,'a',a,'M',M,'H0',h,'V2',V2,'Vn',Vn,'V1',V1,'ratio',F(Z+G+q*P,q*J*d),'scaled',float(F(d*q*q,B)))
```

## 6. Abbruch und Übergabe

**Status: Beweis für M3(0), nicht für M3+.** Der Ersatz der geradenliegenden Zweierflächen von R9 durch zweipunktige partielle Permutationen erzeugt $q-1$ Dreifachanschlüsse pro aktivem Schnitt. Anders als bei einem globalen Konto mit nur kleinen $D$ sind diese in M3 billig: Das neue Konto legt alle Dreifachanschlüsse auf $d$ Außenpunkte mit $D=n$, so dass die Kosten $G/(qJd)=1/n$ verschwinden. Das offenbart die fehlende schnittübergreifende Struktur, nicht einen Widerspruch in den lokalen ganzzahligen Mustern. Die Marginalkonsistenz gilt exakt in demselben additiven Sinn wie beim bereits geprüften R9. Die gemeinsame Realisierbarkeit sämtlicher Schnitte oder eine flächentreue Kopplung ist nicht untersucht.

Ein Durchgang beendet. Kein weiterer Angriff auf M3+, kein Versuch zur optimalen Konstanten im parallelen Auftrag A. Empfohlener Gegenlesepunkt: die gerichteten Marginale in §3.4 und deren genaue Abgrenzung von gemeinsamer Realisierbarkeit.

**Teilfrage 1: Nein (Beweis: wiederholungsfreies Scheinkonto in M3(0) mit Grenzquotient 2/3); Teilfrage 2 entfällt gemäß Auftragsbedingung.**
