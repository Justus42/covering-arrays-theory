# R1-EXPONENT-3/2 — Profiloptimierung der K3-Ungleichungsfamilie

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Auftraggeber / Abnahme:** Claude (Opus) · **Status C**, ein Durchgang, keine Selbstabnahme.

**Endstand nach Stufe 3 (Beweisen). Ziel erreicht, Herleitung C.** Für jedes ungerade q≥101 und jedes CA(N;3,q+2,q) gilt `9(N−q³)²>q³`, also `Δ_q>q^(3/2)/3`. Die feste Schwelle b=2q/3 liefert asymptotisch sogar die Konstante `[(2000/729)^(1/4)+√(5/3)]^(-1) ≈ 0,387899736801`. Der Beweis aus M7/M11 in §5 ist allgemein und benötigt die numerischen Profile nicht. Damit hat das vollständige Profilminimum M den Exponenten 3/2 genau. Das exakte endliche Minimum und die optimale Konstante sind nicht bestimmt. Stufe 4 entfällt nach den Auftragsregeln. Unabhängige Gegenlese durch Claude ausstehend.

## 0. Quellenstand und Ergebnis

Nur lesend: `Justus42/covering-arrays-theory`, `main @ c8c21f3bd9b6075160602c9fec94a2bac2dcb826` ([Merge PR #197](https://github.com/Justus42/covering-arrays-theory/commit/c8c21f3bd9b6075160602c9fec94a2bac2dcb826)). Quellen unter `docs/fernziel/`:

| Datei / Abschnitt | Blob-SHA |
|---|---|
| [AUFTRAG_R1_EXPONENT_32.md](https://github.com/Justus42/covering-arrays-theory/blob/c8c21f3bd9b6075160602c9fec94a2bac2dcb826/docs/fernziel/AUFTRAG_R1_EXPONENT_32.md) | `1fa9e2d2bccaf37b9a373962e121abff56429985` |
| [R1_KOPPLUNG_SUPERLINEAR.md](https://github.com/Justus42/covering-arrays-theory/blob/c8c21f3bd9b6075160602c9fec94a2bac2dcb826/docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md), §§2,4,6,7 | `111e87f4e4c1808a55895763fb79e4492a59de83` |
| [K3_POLYNOM_CHATGPT.md](https://github.com/Justus42/covering-arrays-theory/blob/c8c21f3bd9b6075160602c9fec94a2bac2dcb826/docs/fernziel/K3_POLYNOM_CHATGPT.md) | `c2bd96159c4edddc25246b0a415b0f1665ba9cf6` |
| [K3_POLYNOM_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/c8c21f3bd9b6075160602c9fec94a2bac2dcb826/docs/fernziel/K3_POLYNOM_GEGENLESE_CLAUDE.md) | `6f8ef210b945fccc737d6f7cd9e7343284cbff4f` |
| [R1_GEGENLESE_K_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/c8c21f3bd9b6075160602c9fec94a2bac2dcb826/docs/fernziel/R1_GEGENLESE_K_CLAUDE.md), §§2,4 | `300d842a8591b80b9279e52ccdb798d3cef090eb` |
| [R1_LOKALE_PARITAET_GRENZE.md](https://github.com/Justus42/covering-arrays-theory/blob/c8c21f3bd9b6075160602c9fec94a2bac2dcb826/docs/fernziel/R1_LOKALE_PARITAET_GRENZE.md), §§0–7 | `690fa4a375c0d0bba8da181f89eeb0594f0fbe21` |
| [FERNZIEL.md](https://github.com/Justus42/covering-arrays-theory/blob/c8c21f3bd9b6075160602c9fec94a2bac2dcb826/docs/fernziel/FERNZIEL.md), Tafel R1 | `28154ab0b60dbcfcf765296793324dd6a8e5268a` |

**Befund Stufe 1:** Das in der Aufgabe verlangte Profilproblem lässt sich als endliche LP-Zulässigkeitsfrage für jedes feste ganzzahlige d formulieren. Die über alle reellen Schwellwerte b laufenden Budgets können auf endlich viele rationale Ungleichungen zurückgeführt werden. Die notwendige Kopplung der Paarüberschüsse an die Einzelspaltenüberschüsse wird ausdrücklich beibehalten; sie darf beim Übergang zu Profiltypen nicht verloren gehen. Der abgenommene fraktionale Zeuge ist im Kernmodell für hinreichend große q zulässig. Sieben exakte rationale Zeugenprüfungen und drei vollständige Kontrollen an echten Fusionsarrays bestanden. LP+ ist eine getrennte, stärkere Relaxation, deren Maßzeuge erst asymptotisch die verlangten Bedingungen erfüllt; sie wird nicht stillschweigend mit der K3-Familie identifiziert.

**Belegarten:** A/B = bereits abgenommene Eingänge wie in der Tafel (insbesondere (4.1) A; K3 und seine polynomialen Fassungen B). Herleitung C = neue Modellierung und Folgerungen in dieser Datei. Rechnung = ausgeführter Python-Code mit unveränderter Rohausgabe. D = offen/nicht ausgeführt. Keine Repo-Änderung, kein Neuheitsurteil.

## 1. Stufe 1 — Exakte Formulierung (Herleitung C)

### 1.1 Parameter und Zeilenprofil

Fixiere ungerades q≥3, k=q+2, d∈ℤ≥0, N=q³+d, K=binom(k,2), T=binom(k,3). Setze

$$A_q=\frac{(q-1)(q^2-1)}{4q},\quad B_S=\frac{kd(q^2+d)}{N},\quad B_R=\frac{2Td}{N}.$$

Für einen Zeilenindex r in einem echten CA seien wie in §2 der K-Datei

$$x_i=e_i(r_i),\quad y_{ij}=\delta_{ij}(r_i,r_j),\quad z_J=m_J(r|_J),$$

mit i∈[k], ungeordneten Paaren ij und ungeordneten Tripeln J. Das Symbol x_i bezeichnet hier einen Einzelspaltenüberschuss, nicht das Gewicht eines Zeilentyps. Die Werte sind ganze Zahlen, da die Multiplizitäten ganz sind. Aus (2.1)–(2.3) folgt

$$0\le x_i,y_{ij},z_J\le d,\qquad y_{ij}\le\min(x_i,x_j),\qquad z_J\le\min_{ij\subset J}y_{ij}.$$

Insbesondere z_J≤min_{i∈J}x_i. Der zweite Teil ist schon aus (2.2) notwendig: δ_{ij}(a,b) ist ein nichtnegativer Summand in e_i(a) und e_j(b). Dies ist keine zusätzliche geometrische Hypothese. Bei der Modellbildung wird kein Feld vorausgesetzt und keine Minimalität angenommen.

Definiere für ein Profil p=(x,y,z)

$$S_p=\sum_i x_i,\quad R_p=\sum_{|J|=3}\mathbf1_{z_J>0},\quad H_p=\sum_{|J|=3}z_J.$$

Die Kopplung (4.1) ist genau

$$2H_p+S_p\ge2A_q.\tag{M1}$$

Die endliche Menge aller ganzzahligen Profile mit obigen Bedingungen und (M1) heiße Ω(q,d). Bei d=0 ist Ω leer, da A_q>0. Die Formulierung unterscheidet H (mit Multiplizität) und R (ohne Multiplizität).

**Wichtig: explizite Eliminierung von x ist möglich, aber nicht von S.** Definiere $x_i^{\min}=\max_{j\ne i}y_{ij}$. Für ein gegebenes Paar- und Tripelprofil (y,z) muss

$$S_p\ge S_{\min}(y):=\sum_i\max_{j\ne i}y_{ij},\qquad S_p\ge 2A_q-2H_p.$$

Für das nachfolgende reine Budgetmodell ist die kleinste zulässige ganzzahlige Wahl

$$S_p^*=\max\{S_{\min}(y),\lceil2A_q-2H_p\rceil,0\}.$$

Das Profil ist genau dann durch x ergänzbar, wenn S_p^*≤kd; alle ganzzahligen Summen von S_min bis kd sind durch koordinatenweises Erhöhen erreichbar. Die Wahl S_p^* kann jede andere Wahl dominieren, weil im Budgetmodell allein S_p nach oben beschränkt wird. Bei späterer Ergänzung exakter einzelner Marginalbudgets muss diese Eliminierung erneut geprüft werden. Dies ist eine Möglichkeit, die im Auftrag genannten Zustände (Paarprofil, Tripelprofil) exakt zu benutzen, ohne die Einzelspaltenkopplung zu verlieren.

### 1.2 K3-Schwellwertfamilie auf Profilen

Für b>0:

$$P_b(p)=\sum_{i<j}\min(y_{ij},b),\quad h_b(p)=\sum_{i<j}\mathbf1_{y_{ij}>b},$$

$$H_{\rm kl}(p;b)=\sum_J\min(z_J,b),\quad H_{\rm gr}(p;b)=\sum_J(z_J-b)_+.$$

Die Zerlegung H=H_kl+H_gr gilt identisch. Für jedes p∈Ω folgen die polynomialen Zeilenungleichungen aus (W) und (6.1):

$$36H_{\rm kl}^3\le8P_b^3R_p,\qquad36H_{\rm gr}^2\le8d^2 h_b^3.\tag{M2}$$

Begründung: min(z_J,b)≤min der drei abgeschnittenen Paargewichte; die Zahl der positiven Tripel bleibt R_p (auch für nichtganzzahliges b>0). Ein großer Tripelterm ist nur auf einem Dreieck im Graphen y_{ij}>b möglich und ist höchstens d. Das gewichtete Dreieckslemma gilt für beliebige nichtnegative Gewichte, nicht nur für solche, die aus einem Array stammen. Daher sind (M2) für die volle Profilmenge keine separaten Einschränkungen. Ebenso gilt (6.2) mit P=sum y_{ij} (etwa b=d). Ein Modell bloß mit den skalaren Ungleichungen (M2) ohne die Profilstruktur wäre eine weitere Relaxation, nicht dasselbe Optimierungsproblem.

### 1.3 Das endliche LP (M), bei festem d

Gesucht sind Wahrscheinlichkeitsgewichte λ_p≥0 (p∈Ω(q,d)) mit

$$\sum_p\lambda_p=1,\quad \sum_p\lambda_p S_p\le B_S,\quad \sum_p\lambda_p R_p\le B_R,$$

$$\sum_p\lambda_p P_b(p)\le B_b=\frac{(q+b)Kd}{N},\qquad
\sum_p\lambda_p h_b(p)\le C_b=\frac{(1+q/b)Kd}{N}\quad(\forall b>0).\tag{M3}$$

Alle Bedingungen sind linear in λ. Das gesuchte Minimum ist

$$d_M(q)=\min\{d\in\mathbb Z_{\ge0}:\text{(M) zulässig}\}.$$

Alternativ: relaxiere d reell, lasse ganzzahlige Profilwerte≤floor(d) und nutze reelle λ; dies kann den Wert nur senken und ist separat zu kennzeichnen. λ nicht als ganzzahlige Zeilenvielfachheit zu verlangen ist bewusst: Die globale Kopplung soll nur über Mittelwertbudgets erfolgen. Für echte Arrays kann λ als Häufigkeit/N gewählt werden. Alle λ sind bei festem ganzzahligen d durch rationale Daten beschreibbar; bei Zulässigkeit gibt es auch eine rationale Lösung, ohne dass sie tatsächliche Zeilenindizes darstellen muss.

**Beweis der Reduktion der unendlichen Schwellwertfamilie:**

* P_b ist zwischen ganzzahligen Schwellen linear in b (ebenso B_b). Daher genügt der Test für b=1,...,d; b=0 ist automatisch 0≤B_0, b>d folgt aus b=d und wachsender rechter Seite. (6.3) ist gerade der Fall b=d.
* Für j=1,...,d und b∈[j−1,j), b>0, ist h_b(p)=#\{ij:y_{ij}≥j\}. Da C_b monoton fällt, ist die stärkste Bedingung im linksseitigen Grenzwert b↑j. Damit ist die Familie genau äquivalent zu

$$\sum_p\lambda_p\#\{ij:y_{ij}\ge j\}\le\frac{(1+q/j)Kd}{N}\qquad(1\le j\le d).\tag{M4}$$

Für b≥d ist h_b=0. Es wäre nicht korrekt, nur h_j=#\{y>j\} an ganzzahligen Schwellen zu testen; dann ginge der linksseitige Grenzwert verloren.

Das endliche LP hat also 2+2d Budgetzeilen (plus Normierung und Nichtnegativität) mit rationalen Koeffizienten. Wegen der Invarianz unter Spaltenpermutationen darf man Profiltypen bis auf gleichzeitige Umbenennung der k Spalten identifizieren. Die Profilmenge ist riesig: eine grobe obere Schranke ist (d+1)^{k+K+T}. Carathéodory liefert höchstens 2d+3 Atome (Dimension des Budgetvektors höchstens 2d+2), aber **keine q-unabhängige kleine Schranke**. Die Tatsache, dass wenige Atome genügen, macht die Suche nach diesen Atomen nicht trivial.

Ein d mit unzulässigem (M) ist für jedes echte CA ausgeschlossen. In der umgekehrten Richtung ergibt eine zulässige λ-Verteilung kein CA. Also d_M(q)≤Δ_q. Die Ungleichung K3-fin für alle b, ε folgt aus (M1)–(M3) genau durch den bisherigen Markov-Weg (λ ist ein Wahrscheinlichkeitsmaß). Somit gilt die bestehende asymptotische K3-Schranke auch für d_M, ohne neue Argumente. Der abgenommene fraktionale Zeuge wird unten eine obere Schranke für d_M liefern. Die bisher gesicherte Einordnung ist also

$$((9/4)^{1/5}-o(1))q^{7/5}\le d_M(q)\le(4+o(1))q^{3/2}.\tag{M5}$$

Stufe 2 soll entscheiden, wie sich das Profilmodell innerhalb dieses Korridors verhält. Das ist keine neue CAN-Schranke.

### 1.4 Abgrenzung: exakte normalisierte Ressourcen (optional, nicht stillschweigend verwendet)

Es gibt aus den vollständigen (2.1)-Budgets stärkere, exakte lineare Bedingungen auf Profilverteilungen. Für ein echtes CA gilt

$$\mathbb E\sum_i\frac{x_i}{q^2+x_i}=\frac{kd}{N},\quad
\mathbb E\sum_{i<j}\frac{y_{ij}}{q+y_{ij}}=\frac{Kd}{N},\quad
\mathbb E\sum_J\frac{z_J}{1+z_J}=\frac{Td}{N}.\tag{M6}$$

Beispielsweise wird eine Paarzelle mit Überschuss δ genau q+δ-mal über Zeilenindizes gezählt. Der entsprechende Summand δ/(q+δ) addiert sich dadurch zu δ; Summation über alle Zellen eines Spaltenpaars ergibt d. Die anderen beiden Identitäten folgen ebenso. Daraus folgen (M3), etwa punktweise min(y,b)≤(q+b)y/(q+y) und 1_{y>b}≤(1+q/b)y/(q+y); ebenso 1_{z>0}≤2z/(1+z) für ganzzahliges z. Für x≤d gilt x≤(q²+d)x/(q²+x).

Die optionale Variante M_exact benutzt (M6) zusätzlich. Sie bleibt eine notwendige Profilrelaxation; für sie gilt d_M≤d_exact≤Δ_q. Sie ist nicht als identisch mit M ausgewiesen. Insbesondere wäre es methodisch falsch, eine numerische Unzulässigkeit für M_exact als Unzulässigkeit des im Auftrag konkret genannten (M3)-Modells auszugeben. Der Zeugenfilter wird für beide Modelle erfüllt. Der nächste Rechenschritt kann beide getrennt ausweisen, falls praktikabel.

### 1.5 Beobachtung für die spätere Optimierung (Herleitung C, noch kein asymptotischer Abschluss)

Die Profilstruktur enthält eine direkte Beziehung zwischen den bisher getrennt benutzten Größen S und h_b. Für den Graphen der großen Paare sei t_i die Zahl seiner Dreiecke durch Knoten i. Jedes dieser Dreiecke entspricht injektiv einer Kante zwischen zwei anderen Knoten; somit t_i≤h_b. Aus z_J≤min_{i∈J}x_i folgt

$$3H_{\rm gr}\le\sum_{i}x_i t_i\le S_p h_b.\tag{M7}$$

Die erste Ungleichung benutzt, dass jedes positive große Tripel ein Dreieck ist, und dass 3(z_J−b)_+≤sum_{i∈J}x_i; Nichtdreiecke tragen nichts bei. Dies gilt für jeden Schwellwert und jedes Profil, auch außerhalb echter Arrays. (M7) ist also keine zusätzliche Modellannahme. Sie macht deutlich, warum man S nicht unabhängig von y,z wählen darf. Für Stufe 2 bietet sie eine kompakte skalare äußere Relaxation zusammen mit (M2) und (M3). Ob und mit welcher Konstanten daraus der beauftragte asymptotische Abschluss folgt, ist in diesem Zwischenstand bewusst noch nicht ausgewertet; die Stufenfolge wird eingehalten.

## 2. Zeugenfilter für Stufe 1

### 2.1 Fraktionaler Zeuge der Methodengrenze (Herleitung C, auf B-Eingang)

Schreibe M=ceil(4√q) für den im Quelltext m genannten gemeinsamen Überschuss, damit keine Verwechslung mit z_J entsteht. Setze d=qM, N=q³+d. Der Quellzeuge hat e_i(a)=M, δ_{ij}(a,b)=M 1_{a=b}, m_J(u)=M 1_{u konstant}. Für einen Zeilentyp mit Wiederholungsblock B der Größe L und außerhalb paarweise verschiedenen Symbolen (alle verschieden vom wiederholten Symbol) ist das Profil

$$x_i=M\ (\forall i),\quad y_{ij}=M\mathbf1_{ij\subset B},\quad z_J=M\mathbf1_{J\subset B}.$$

Die lokale Kopplung y≤x, z≤y ist offensichtlich. S=kM, R=binom(L,3), H=M binom(L,3). Die drei L-Werte sind die aus der Quelle: floor(3√q/4), 2floor√q, 12floor√q. Für hinreichend großes q sind sie zulässig. Die Mischgewichte lösen exakt

$$\mathbb E(L)_2=(k)_2\frac{q+M}{q^2+M},\qquad\mathbb E(L)_3=(k)_3\frac{1+M}{q^2+M}.$$

Mit X=L/√q tendieren die Stützstellen zu 3/4,2,12, die normierten Sollmomente zu 1,4. Das nichtsinguläre Grenzsystem hat die positiven Gewichte (128/135,1/20,1/540). Also sind die endlichen Gewichte für alle hinreichend großen q positiv. Die einheitliche Verteilung der Wiederholungsblockpositionen, des wiederholten Symbols und der Restsymbole reproduziert die projizierten Multiplizitäten: die beiden Gleichungen liefern die konstanten Paar- bzw. Tripelzellen, die Symmetrie und Marginalien die weiteren Gleichheitstypen. Die fraktionalen Projektionsbudgets sind exakt erfüllt. Daraus folgen (M6) und (M3), weil die jeweilige Zählung mit Gewichten gültig ist. Alternativ ist (M3) direkt aus E R und E binom(L,2) abzulesen. Im Anhang werden beide Wege rational kontrolliert.

Für den kleinsten Typ gilt

$$\frac{H}{q^2}\longrightarrow\frac46(3/4)^3=\frac9{32}>\frac14,\qquad S=kM=O(q^{3/2}),$$

und die übrigen Typen haben größeres H. Damit gilt (M1) für alle hinreichend großen q. Folglich d_M(q), d_exact(q)≤q ceil(4√q), und keine Folgerung allein aus diesen Modellen kann eine asymptotische Untergrenze ω(q^{3/2}) liefern. Die Gewichte sind rational und die lokalen Überschussprofile sogar ganzzahlig; dies ist dennoch keine tatsächliche ganzzahlige Zeilenrealisierung.

### 2.2 LP+ ist nicht die Rohzählung des fraktionalen Arrays

Die auftragsgemäß gelesene lokale Paritätsgrenze §5 enthält eine stärkere, separate Relaxation mit Vergleichsmaßen μ_{r,J} der Masse z_J. Diese sind je Tripel über alle Schnittspalten konsistent, aber nicht über verschiedene Tripel an ein gemeinsames Vergleichszeilenmaß gekoppelt. Sie liefern

$$T^*_{j,\sigma}=\sum_{J:j\notin J}\mu_{r,J}(s_j=\sigma),\quad \sum_{\sigma\ne r_j}T^*_{j,\sigma}\le H_p.$$

Die LP+-Ungleichung verlangt

$$T^*_{j,\sigma}\ge C_q-\tfrac12 D_{j,\sigma}+\frac{q+1}{2q}E_{j,\sigma},\qquad C_q=(q^2-1)/(4q).$$

Hier stehen D,E für die in §2 der lokalen Paritätsdatei definierten **Fremdsymbol**-Überschüsse. Sie lassen sich nicht allein aus y,z der eigenen Zeile ablesen. Das reine Profilmodell M enthält sie nicht. Falls der weitere Angriff LP+ nutzt, müssen diese zusätzlichen Variablen ausdrücklich modelliert werden; man darf die wörtliche fraktionale Vergleichszählung T_raw nicht an die Stelle des Überschussmaßes setzen.

Für den Zeugen mit Wiederholungsblock B sei π=E[(L)_4]/((k−3)E[(L)_3]). Das Vergleichsmaß aus §5.2 hat die Formen

$$T^*_{j,\sigma}=M\binom{L-\mathbf1_{j\in B}}3\frac{1-\pi}{q-1}\ (\sigma\ne a),\qquad
T^*_{j,a}=M\binom L3\pi\ (j\notin B).$$

Für σ≠a ist die rechte LP+-Seite höchstens C_q, für σ=a genau C_q−ML/2+(q+1)M binom(L,2)/(2q). Die normierte vierte Momentgrenze ist E X⁴=79/2, also π~(79/8)q^{-1/2}; die entsprechenden minimalen Verhältnisse tendieren zu 9/8 und 79/16. Daher ist der separate LP+-Zeuge asymptotisch zulässig, wie bereits abgenommen. Die endliche Kontrolle prüft diese Verhältnisse exakt; die negativen Befunde bei kleineren q sind nicht zu verbergen. Sie betreffen nur den konkreten LP+-Maßzeugen, nicht das Kernmodell.

### 2.3 Echte Arrays

Für **jedes** echte CA, mit oder ohne wiederholte Zeilen, liefert dessen empirische Profilverteilung die zulässigen Gewichte. Alle Tabellenarrays sind damit im Modell enthalten; es wird kein Tabellenwert durch einen hypothetischen Profilzeugen ersetzt. Zur numerischen Regression werden zusätzlich die U2a-Fusionsarrays der Tafel für q=3,7,15 unabhängig erzeugt: Q=2^h, Polynome aX²+bX+c über GF(Q), Auswertungen an allen Q Stellen plus Leitkoeffizient, Fusion 0 und 1, genau eine Nullwortkopie entfernt. Die Konstruktion und N=Q³−1 folgen aus der in der Tafel verlinkten Standardfusion; der ausgeführte Code zählt sämtliche Projektionen, prüft Überdeckung, lokale Profilgrenzen, (M1), alle Schwellwertbudgets und (M6). Die kleinen q dienen ausschließlich als Kontrolle, nicht als Asymptotik. Weitere Tabellenarrays wurden in Stufe 1 nicht heruntergeladen: es gibt noch keine neue vorgeschlagene universelle Schranke, die an ihnen getestet werden müsste. Die allgemeine Zulässigkeitsableitung gilt auch für sie.

## 3. Rechnung Stufe 1 und nächster Schritt

| Kontrolle | Ergebnis |
|---|---|
| Grenzgewichte und vierter Moment | exakt bestätigt |
| Fraktionale Profile q=151,1001,10001,100001,1000001,100000001,10000000001 | alle M und M_exact bestanden |
| LP+-Maßzeuge auf denselben Ordnungen | FAIL für die ersten drei; PASS für die vier größeren Kontrollordnungen |
| Echte Fusionsarrays q=3,7,15 | alle M und M_exact bestanden |

Rechnungen mit `Fraction` bzw. exakter `int64`-Arithmetik für die kleinen Fusionen; die angezeigten Dezimalstellen werden nur für die Lesbarkeit gerundet, Vergleiche sind exakt. Die Ausgabe ist unten unverändert eingebunden.

**Plan am Ende von Stufe 1 (inzwischen ausgeführt, siehe §4):** numerische Optimierung für q bis mindestens 101, soweit machbar. Eine eingeschränkte Liste konkreter Profile liefert nur eine obere Schranke für d_M (Zulässigkeit), eine skalare äußere Relaxation nur eine untere (Unzulässigkeit); keine davon darf als exaktes Optimum ausgegeben werden, solange die Lücke nicht geschlossen ist. Sinnvoll ist insbesondere eine Kombination aus expliziten Clique-Profilen, kontrollierten äußeren Schranken einschließlich (M7), und getrennten Rechnungen für das Kernmodell und optional (M6). Kein Schluss aus einer Log-Log-Anpassung allein.

**Prüfliste Claude (Stufe 1):**

1. Prüfe y_{ij}≤x_i,x_j aus (2.2) und die exakte Eliminierung über S_p^*.
2. Prüfe die Definition von Ω und die Richtung d_M≤Δ_q; wiederholte Zeilen sind erlaubt.
3. Prüfe die beiden Schwellwertreduktionen, insbesondere ≥j statt >j in (M4).
4. Prüfe, dass M2 aus den Profilbedingungen folgt, M6 aber ein getrenntes stärkeres Modell ist; keine unzulässige Gleichsetzung.
5. Prüfe M7 über die injektive Zuordnung Dreieck durch i → gegenüberliegende Kante. Noch kein Exponent daraus behauptet.
6. Prüfe die Zulässigkeit des fraktionalen Zeugen und die saubere Trennung T* / T_raw; LP+-Fehlschläge bei kleinen q sind dokumentiert.
7. Führe den vollständigen Code unten erneut aus; SHA-256 der Rohausgabe vergleichen.

**Historischer Stopp nach Stufe 1 gemäß Nutzeranweisung.** Die Fortsetzung wurde durch das folgende „weiter“ autorisiert. Keine Änderung der Anzeigetafel.

## 4. Stufe 2 — Numerische Profiloptimierung und ein allgemeines Ausschlusszertifikat

**Zwischenstand 06.12.2026, Herleitung C / Rechnung.** Die Rechnung liefert zertifizierte Intervalle für das Minimum des in §1.3 definierten Modells M, nicht bloß für eine Auswahl von Graphen. Bis q=10001 wurden alle vorgesehenen Ordnungen bearbeitet. Das numerische Bild spricht klar für 3/2. Das volle ganzzahlige Profiluniversum wurde nicht enumeriert; ein exaktes Optimum für M wird nicht behauptet. Die Lücke zwischen Unter- und Oberzertifikat ist in der Tabelle sichtbar. M_exact und die LP+-Erweiterung werden in Stufe 2 nicht optimiert. Alle neuen Aussagen gelten zunächst C, bis Claude gegengelesen hat.

### 4.1 Unterzertifikat aus dem vollständigen Profilmodell (Herleitung C)

Wir verwenden die in Stufe 1 gefundene Zeilenungleichung (M7), die ausschließlich aus (2.3) und dem großen Paargraphen folgt. Fixiere q,d>0,b>0. Abkürzungen (alle positiv):

$$A=A_q,\quad S_0=B_S,\quad R_0=B_R,\quad P_0=B_b,\quad h_0=C_b.$$

Schreibe s=S/S_0, r=R/R_0, p=P_b/P_0 und t=h_b/h_0 für normierte **Zeilenstatistiken**, nicht Zeilenindizes. Ihre vier Mittelwerte sind höchstens eins. Das folgende Zertifikat benutzt nur diese Mittelwerte, (M1), (7.1), (7.2) und (M7). Es gilt somit für jedes Profil in M, auch wenn dieses kein Clique-Profil ist. Es wird keine unabhängige Verteilung der vier Statistiken angenommen.

Setze

$$a=\left(\frac{2P_0^3R_0}{9A^3}\right)^{1/4},\qquad
u=a\frac{3p+r}{4}.$$

Nach (7.1), $c_0^3=2/9$ und AM–GM mit drei Kopien von p und einer von r gilt

$$\frac{H_{\rm kl}}A\le\frac{c_0P_0R_0^{1/3}}A p r^{1/3}\le u^{4/3},\qquad \mathbb E u\le a.\tag{M8}$$

Für die restliche Kopplungsmasse $H_{\rm gr}+S/2$ gibt es drei Alternativen. Wir verwenden in jeder Rechnung diejenige, die den kleinsten Gesamtbudgetwert ergibt; der Beweis jeder Alternative ist unabhängig von der Wahl.

**Alternative 1 (M7, zusammen mit S/2):** Sei

$$g_1=\sqrt{\frac{S_0(1/2+h_0/3)}A},\qquad
v=g_1\frac{s+(h_b+3/2)/(h_0+3/2)}2.$$

Dann ist $\mathbb E v\le g_1$. Aus (M7) folgt

$$\frac{H_{\rm gr}+S/2}A\le\frac{S(h_b+3/2)}{3A}\le v^2.\tag{M9}$$

Der letzte Schritt ist $xy\le((x+y)/2)^2$ mit $x=s$, $y=(h_b+3/2)/(h_0+3/2)$ und dem konstanten Faktor $g_1^2$. Wäre $a+g_1<1$, so hätte wegen $\mathbb E(u+v)<1$ wenigstens ein Profil positiven Gewichts $u+v<1$. Dort lägen beide nichtnegativen Summanden unter eins, also

$$1\le (H+S/2)/A\le u^{4/3}+v^2\le u+v<1,$$

im Widerspruch zu (M1). Folglich $a+g_1\ge1$ für jede zulässige Lösung.

**Alternative 2 (M7, S/2 getrennt):** Setze $w=S/(2A)$, $v=\sqrt{S_0 h_0/(3A)}(s+t)/2$. Dann $H_{\rm gr}/A\le v^2$ und $S/(2A)=w$. Mit demselben Argument ist notwendig

$$a+g_2\ge1,\qquad g_2=S_0/(2A)+\sqrt{S_0h_0/(3A)}.$$

**Alternative 3 (bisherige große Dreiecksschranke):** Nach (7.2) ist $H_{\rm gr}/A\le v^{3/2}$ mit

$$v=\left(\frac{2d^2h_0^3}{9A^2}\right)^{1/3}t.$$

Also ist ebenfalls notwendig

$$a+g_3\ge1,\qquad g_3=S_0/(2A)+\left(\frac{2d^2h_0^3}{9A^2}\right)^{1/3}.$$

**Gemeinsames Ausschlusskriterium (M10):**

$$\boxed{a+\min(g_1,g_2,g_3)\ge1\quad\text{für jedes }b>0.}\tag{M10}$$

Insbesondere dürfen wir bei einem festen q und d eine beliebige positive rationale Schwelle b auswählen. Eine exakte obere Abschätzung der linken Seite unter 1 schließt das betreffende d für **das gesamte M** aus. M10 ist eine affine Separationsstruktur auf Profilverteilungen: die Zeilenscores sind affine Funktionen der vier Statistiken, jeder Zeilenscore muss mindestens 1 sein (sonst obiger Widerspruch); sein Mittelwert ist durch die angegebene linke Seite beschränkt. Kein Markov-Ausnahmeanteil erforderlich. Dies ist ein konkreter Kandidat für die in Stufe 3 verlangte duale Zertifikatsstruktur.

**Endliche Arithmetik:** Bei jeder getesteten rationalen Schwelle wird die jeweilige Wurzel nach oben auf das Gitter $10^{-8}\mathbb Z$ abgeschätzt. Für $x=a'/b'\ge0$ und Wurzelexponent n liefert der kleinste ganzzahlige Zähler j mit $b'j^n\ge a'10^{8n}$ diese obere Schranke, gefunden per ganzzahliger Bisektion. Alle Entscheidungen `score < 1` benutzen `Fraction`, nicht die angezeigten Dezimalstellen. Für die Schwellenwahl wird aus der festen Menge $b/q\in\{1/64,1/32\}\cup\{i/16:1\le i\le128\}$ mit Gleitkomma ein günstiger Kandidat gewählt; dessen Zertifikat wird vollständig rational geprüft. Damit ist keine vollständige Minimierung über b behauptet. Für festes b wachsen S_0,R_0,P_0,h_0 monoton mit d (alle enthalten $d/(q^3+d)$, S_0 zusätzlich $q^2+d$), ebenso alle drei g und a. Ist d ausgeschlossen, sind daher alle kleineren d ausgeschlossen (d=0 direkt durch M1). Somit liefert der geprüfte letzte Ausschluss `lo` die ganzzahlige Untergrenze L=lo+1. Falls nur d=0 ausgeschlossen wurde, L=1.

### 4.2 Konkrete Profiltypen als obere Zertifikate (Herleitung C / Rechnung)

Für einen Block aus l≥3 Spalten und eine ganze Höhe a≥1 wähle y=a auf allen Paaren des Blocks und null sonst, z=a auf allen Tripeln des Blocks und null sonst. Hier ist a die Profilhöhe, nicht der Koeffizient a aus §4.1. Setze x_i≥a auf dem Block, sonst x_i≥0, mit kleinster zulässiger Gesamtsumme

$$S=\max\{la,\lceil 2A-2a\binom l3\rceil\},\quad R=\binom l3,\quad H=aR.$$

Verwerfe den Typ, wenn a>d oder S>kd. Andernfalls kann x mit Werten bis d und dieser Gesamtsumme gewählt werden, wie in §1.1 hergeleitet; somit ist der Typ tatsächlich in Ω(q,d), nicht nur in einer skalaren Relaxation. Ergänze den leeren Paar-/Tripeltyp mit S=ceil(2A), falls S≤kd. Für festes l dominieren die Profile mit a>ceil(A/(R+l/2)) nicht: Bei der kleineren Grenzhöhe ist M1 bereits erfüllt mit S=la, und S, P_b, h_b sind bei größerem a nur größer bzw. gleich, R bleibt gleich. Die Typen l=1,2 ohne Tripel können vom leeren Typ ersetzt werden, dessen S nie größer ist.

Für q≤101 werden daher alle Höhen von 1 bis min(d,ceil(A/(R+l/2))) für jeden l=3,...,k verwendet. Für q>101 wird aus Laufzeitgründen nur ein festes Höhengitter mit den Rändern, deren Nachbar und sechzehntelweisen Zwischenwerten benutzt (Code). Es werden keine gemischten Mehrblocktypen oder allgemeinen Graphen enumeriert. Dies ist die **innere** Approximation des M-Polytops.

Minimiere mit SciPy/HiGHS bei festem d einen gemeinsamen Budgetmultiplikator t≥0 über Mischungsgewichte der konkreten Typen, deren Summe eins ist. Für jeden der verwendeten Budgetvektoren wird $\mathbb E$ Statistik ≤ t·Originalbudget verlangt. Die Normierung auf Originalbudget dient nur der numerischen Stabilität. Bei t≤1 ist ein zulässiger Kandidat gefunden. Die Schwellwertbedingungen werden durch constraint generation ergänzt: zunächst bis zu 16 gleichmäßig indizierte positive Höhen, danach verletzte Schwellwerte aus dem aktuellen Träger. Für die abschließende rationale Prüfung muss jede positive **besetzte** Höhe getestet werden; zwischen diesen Höhen ist P_b stückweise linear, und h_b konstant bis zum nächsten linksseitigen Grenzwert. Das genügt für alle b>0, wie in §1.3. Insbesondere zählt die Endprüfung bei b=a noch y=a im linksseitigen Tail-Budget mit. Die nichtnegativen Gewichte aus dem numerischen LP werden rationalisiert und wieder normiert; anschließend prüft `exact_check` alle lokalen Voraussetzungen sowie jede benötigte Budgetbedingung exakt. Nur ein so geprüftes Profilgemisch liefert eine obere Schranke U für d_M(q). Die angezeigten rationalen Gewichte sind vollständig in der Rohausgabe enthalten.

Die Bisektion für U verwendet die Suche nach einem numerisch gefundenen und exakt nachgeprüften Kandidaten. Ein Scheitern der numerischen Rekonstruktion ist **kein** Unzulässigkeitszertifikat, auch nicht im eingeschränkten Clique-Modell. Daher wird U nicht als exakt kleinstes Clique-Optimum bezeichnet. Alle behaupteten U sind dagegen exakt zulässige Werte für M, unabhängig vom Erfolg anderer Suchversuche. Die Untergrenze L stammt ausschließlich aus §4.1, nicht aus HiGHS. M_exact mit den zusätzlichen Gleichheiten M6 ist nicht Teil dieses LP; dessen Profilminimum kann höher sein. Die Kandidaten beweisen keine Konstruktion eines CA.

### 4.3 Ergebnisse (Rechnung)

Die Tabelle enthält zertifizierte ganzzahlige Intervalle L≤d_M(q)≤U. Alle Dezimalquotienten und Log-Steigungen sind nur Darstellung, kein asymptotischer Beweis. `full_clique=True` in der Rohausgabe bedeutet ausschließlich die vollständige Einblock-Höhenliste, nicht vollständiges Profiluniversum. Die numerische Lücke bleibt offen; ein exaktes Minimum des vollen M-Problems ist aus den Rechnungen nicht bestimmt.

| q | L | U | L/q^(3/2) | U/q^(3/2) | Einblock-Höhenliste |
|---:|---:|---:|---:|---:|---|
| 3 | 1 | 2 | 0.192450 | 0.384900 | vollständig |
| 5 | 2 | 4 | 0.178885 | 0.357771 | vollständig |
| 7 | 4 | 8 | 0.215980 | 0.431959 | vollständig |
| 9 | 7 | 13 | 0.259259 | 0.481481 | vollständig |
| 13 | 12 | 25 | 0.256015 | 0.533366 | vollständig |
| 21 | 27 | 57 | 0.280566 | 0.592306 | vollständig |
| 31 | 53 | 106 | 0.307067 | 0.614134 | vollständig |
| 51 | 119 | 231 | 0.326732 | 0.634245 | vollständig |
| 71 | 201 | 387 | 0.335976 | 0.646880 | vollständig |
| 101 | 351 | 659 | 0.345800 | 0.649237 | vollständig |
| 201 | 1025 | 1830 | 0.359691 | 0.642180 | Gitter |
| 501 | 4159 | 7143 | 0.370879 | 0.636977 | Gitter |
| 1001 | 11913 | 20038 | 0.376158 | 0.632708 | Gitter |
| 2001 | 33994 | 56248 | 0.379780 | 0.628400 | Gitter |
| 5001 | 135404 | 219627 | 0.382865 | 0.621013 | Gitter |
| 10001 | 384429 | 615011 | 0.384371 | 0.614919 | Gitter |

**Orientierung über Log-Steigungen** (Sekanten der beiden Zertifikatfolgen, nicht des unbekannten exakten Minimums):

| q-Intervall | L | U |
|---|---:|---:|
| 7..21 | 1.738140 | 1.787355 |
| 31..101 | 1.600577 | 1.547060 |
| 101..1001 | 1.536688 | 1.488756 |
| 1001..10001 | 1.509385 | 1.487610 |

Der größte untersuchte Wert q=10001 ergibt 384429≤d_M(10001)≤615011. Beide normierten Endpunkte sind stabil in der Größenordnung eins; der Abstand beträgt etwa Faktor 1,60. Bei q=101 liegt das Intervall bei [351,659]. Die Rechnung reicht damit deutlich über die Auftragsgrenze q≈101 hinaus. Der K3-Wert im kleineren Maßstab q^(7/5) ist nicht der Maßstab, auf den die neuen Zertifikate numerisch hindeuten. **Entscheidung am Stufentor:** Stufe 3 ist angezeigt; die Daten legen 3/2 nahe. Weder ein Log-Fit noch endlich viele Intervalle schließen einen anderen asymptotischen Exponenten aus. Der asymptotische Beweis aus M10 wird erst in Stufe 3 ausgeschrieben, nach dem Nutzer-„weiter“.

### 4.4 Struktur der LP-Träger und der nächsten Beweisidee

Die oberen Zertifikate verwenden bei q≥31 typischerweise vier Atome, bestehend aus zwei verschiedenen Gruppen. Zur Orientierung werden in der Rohausgabe alle Tupel `(l,a,S,R,h)` und sämtliche Mischungsgewichte angegeben. Bei q=10001 treten die folgenden konkreten Typen auf:

| l | Höhe a | S | R | h |
|---:|---:|---:|---:|---:|
| 12 | 110631 | 1327572 | 220 | 66 |
| 13 | 85479 | 1111227 | 286 | 78 |
| 130 | 70 | 9100 | 357760 | 8385 |
| 136 | 61 | 8296 | 410040 | 9180 |

Die hohen, kleinen Cliquen belasten S stark; die flachen, großen Cliquen belasten R und P_b. Die erste Gruppe liegt beim letzten q ungefähr bei Blockgröße q^(1/4) und Höhe q^(5/4), die zweite bei Blockgröße q^(1/2) und Höhe q^(1/2). Dies ist eine beobachtete Struktur dieser LP-Zeugen, keine Klassifikation aller extremalen Profile oder eine asymptotisch verifizierte Profilfamilie.

Der wesentliche Kandidat für Stufe 3 kommt nicht aus dem Log-Fit, sondern aus dem oben hergeleiteten Ausschlusszertifikat M10: Für b von der Größenordnung q kontrolliert (M7) die großen Tripel durch *beide* Mittelwertbudgets S und h_b. Die kleinen Tripel sind weiterhin durch das bisherige gewichtete Dreieckslemma kontrolliert. In der numerischen Rechnung liegt die günstige Schwelle bei den größeren q nahe b/q=11/16; es ist keine asymptotisch optimale Schwelle behauptet. Schon eine feste positive rationale Schwelle proportional zu q ist für den nächsten Schritt naheliegend. Die Herleitung einer expliziten q₀-Schranke mit positivem c wird bewusst dem nächsten Stufentor vorbehalten.

### 4.5 Zeugenfilter und Grenzen der Rechnung

- M10 folgt aus dem Kernmodell M. Da jedes echte CA und die in Stufe 1 kontrollierten fraktionalen Profile M erfüllen, ist die Vereinbarkeit bereits strukturell gesichert. Insbesondere werden keine Minimalitätsannahmen eingeführt. M10 gilt ebenso für M_exact, da dieses M enthält; die U-Zertifikate dagegen nur für M.
- Rechnerisch wurden zusätzlich alle 130 Schwellen des Gitters für die sieben fraktionalen Quellzeugen der Stufe 1, die drei Fusionswerte q=3,7,15 (d=3q²+3q) sowie die in der gelesenen Tafel genannten fünf Tabellenwerte q=7,9,13,23,25 getestet. Kein Wert wird durch den neuen numerischen Ausschlusstest ausgeschlossen. Die Ausgabe `min_upper_score` bezeichnet die kleinste nach oben gerundete Score-Abschätzung auf dem Gitter; sie ist ein Regressionstest des Ausschlussalgorithmus, kein neuer Existenzbeweis. Für die Fusion wurden in Stufe 1 bereits sämtliche Projektionen konstruiert und überprüft. Die fünf Tabellenwerte stammen hier aus FERNZIEL, die jeweiligen Zeilendateien wurden in Stufe 2 nicht erneut heruntergeladen.
- Die obere Schranke der vollständigen fraktionalen Methodengrenze bleibt (4+o(1))q^(3/2). Die deutlich kleineren U-Werte sind nicht als global konsistente ≤3-Spalten-Arrays auszuweisen: Das Profilmodell vergisst genau diese Realisierung. LP+ wird nicht für die Clique-Mischungen behauptet.
- Die theoretisch exakte Formulierung hat exponentiell viele mögliche gewichtete Graphen/Tripelprofile, deshalb ist ihre vollständige numerische Lösung für q bis 101 hier nicht realisiert worden. Carathéodory liefert eine Trägergrößenschranke, keine Enumeration der möglichen Atome. Die Rechnung liefert stattdessen eine echte äußere/innere Einschließung des vollständigen Modells. Die mittlere Zahl der Profile ist nicht die Zeilenzahl eines echten Arrays. Ein asymptotischer Abschluss muss aus einer universellen Herleitung kommen.

**Prüfliste Claude (Stufe 2):**

1. M8 über AM–GM einschließlich der Potenz 4/3; $c_0^3=2/9$.
2. M9 und beide Alternativen, insbesondere die Verschiebung 3/2 und den Faktor 3 aus M7; Nachweis jeder Zeilenscore≥1. Kein Produkt von Mittelwerten als Mittelwert des Produkts ausgegeben.
3. Rationales Ausschlusszertifikat für beliebiges b, Monotonie der Budgets bei festem b und die Richtung L≤d_M.
4. Jede Clique ist ein echter Ω-Profiltyp; ganzzahlige Ergänzbarkeit von x; exakte Schwellwertprüfung, einschließlich des linksseitigen Grenzwerts.
5. U ist ausschließlich ein rational geprüfter zulässiger Wert; keine Behauptung über exaktes Optimum oder über tatsächliche CA-Konstruktion. Die numerischen Träger liefern nur Orientierung.
6. Reproduktion von `stufe2.py` und der unveränderten Ausgabe, einschließlich Filterkontrolle. Rechnerische Befunde und Asymptotik trennen.
7. Prüfe, ob die M10-Zertifikatsstruktur in Stufe 3 den gewünschten Exponenten mit explizitem c und q₀ liefert. Noch kein neuer Exponent eingetragen.

**Historischer Stopp nach Stufe 2 auf Nutzeranweisung.** Stufe 3 wurde anschließend nach „weiter“ ausgeführt (siehe §5). Keine Tafeländerung, kein Neuheitsurteil.

## 5. Stufe 3 — Asymptotischer Beweis und explizite endliche Schranke (Herleitung C)

**Abschluss des Auftrags.** Das Ausschlusszertifikat aus Stufe 2 liefert einen vollständigen Beweis, nicht nur einen numerischen Hinweis. Es gilt für jedes ungerade ganzzahlige q≥101 und jedes CA(N;3,q+2,q), ohne Minimalitätsannahme,

$$\boxed{9(N-q^3)^2>q^3,\qquad N-q^3>\tfrac13q^{3/2}.}\tag{K4-fin}$$

Sogar im schwächeren Profilmodell M gilt diese Ungleichung. Ferner ergibt dieselbe feste Schwelle b=2q/3

$$\boxed{\liminf_{\substack{q\to\infty\\q\text{ ungerade}}}\frac{\Delta_q}{q^{3/2}}\ge c_*:=\frac{1}{(2000/729)^{1/4}+\sqrt{5/3}}=0{,}387899736800\ldots .}\tag{K4}$$

Auch für d_M gilt diese untere Grenzwertaussage. Zusammen mit dem bereits abgenommenen fraktionalen Zeugen folgt $d_M(q)=\Theta(q^{3/2})$. Damit ist der Exponent der K3-Profilfamilie (im exakt definierten Sinn M) entschieden. Die Bezeichnung K4 ist ein vorläufiger Name für die neue Folgerung; K1–K3 werden nicht geändert. Alle neuen Herleitungen bleiben C bis zur unabhängigen Gegenlese. Die numerische Ermittlung des exakten endlichen Profilminimums ist weiterhin offen, aber für diesen Abschluss nicht erforderlich.

### 5.1 Eingänge und Prüfung der entscheidenden neuen Profilungleichung

Sei q≥3 ungerade, k=q+2, d=N−q³. Die Notation ist genau die aus §§1, 4. In einem tatsächlichen CA ist d≥0 durch Stärke 3; d=0 widerspricht (4.1), weil dann alle Überschüsse verschwinden und A_q>0 ist. In M gibt es bei d=0 aus demselben Grund kein Profil. Wir dürfen folglich d>0 voraussetzen.

Es genügen ausschließlich diese Eingänge:

- die Kopplung (4.1), also $H+S/2\ge A_q$ für jede Zeile;
- die aus (2.1)–(2.3) folgenden lokalen Nichtnegativitäts- und Dominanzbedingungen $0\le z_J\le y_{ij}\le\min(x_i,x_j)$ für ij⊂J;
- die Mittelwertbudgets (2.5), (7.3), d.h. (M3);
- das bereits abgenommene gewichtete Dreieckslemma (W) in (7.1).

Insbesondere werden keine Gleichheiten aus M_exact, keine zusätzliche LP+-Bedingung und keine höheren Projektionen gebraucht. Die Eingänge gelten auch für wiederholte Zeilen. Die neue Ungleichung M7 wird zur Selbstkontrolle noch einmal direkt ausgeschrieben.

Fixiere b>0. Sei G_b der einfache Graph auf den k Spalten, in dem ij genau dann eine Kante ist, wenn y_ij>b. Er hat h_b Kanten. Sei D_b die Menge seiner ungeordneten Dreiecke und t_i die Zahl dieser Dreiecke durch Spalte i. Für jedes J mit $(z_J-b)_+>0$ gilt z_J>b und daher y_ij>b für alle ij⊂J. Also liegt J in D_b. Für jedes J∈D_b gilt $3(z_J-b)_+\le\sum_{i\in J}x_i$ (wenn z_J≤b ist die linke Seite null, andernfalls folgt dies aus z_J≤x_i für jedes i∈J). Für festes i ist die Zuordnung eines Dreiecks J durch i zu seiner gegenüberliegenden Kante J ohne i injektiv in die Kantenmenge von G_b; daher t_i≤h_b. Summiere:

$$\begin{aligned}
3H_{\rm gr}&=\sum_{J\in D_b}3(z_J-b)_+\\
&\le\sum_{J\in D_b}\sum_{i\in J}x_i
=\sum_i x_it_i\le h_b\sum_i x_i=h_bS.
\end{aligned}$$

Hier ist kein Mittelwertprodukt verwendet. Die Ungleichung gilt je Zeile, selbst wenn h_b=0 (dann ist H_gr=0). Sie verwendet gerade die Verbindung zwischen Paar- und Einzelspaltenüberschüssen, die der bisherige grobe Ersatz $H_{\rm gr}\le d(2h_b)^{3/2}/6$ in (7.2) nicht ausnutzt. Diese Verbindung stammt vollständig aus ≤3-Spalten-Daten.

### 5.2 Einpunkt-Separation und duale Struktur (vollständige Prüfung von M10, Alternative 1)

Wir verwenden die Abkürzungen $A=A_q$, $S_0=B_S$, $R_0=B_R$, $P_0=B_b$, $h_0=C_b$. Alle sind strikt positiv für d>0, q≥3 und b>0. Die Erwartung E ist über die Profilverteilung (für echte Arrays der gleichmäßige Zeilenmittelwert). Setze

$$s=S/S_0,\quad r=R/R_0,\quad p=P_b/P_0,\quad t=h_b/h_0.$$

Diese Größen sind nichtnegative Zufallsvariablen, jede hat Mittelwert höchstens eins; r steht hier nicht für einen Zeilenindex. Die beiden konstanten Koeffizienten sind

$$a=\left(\frac{2P_0^3R_0}{9A^3}\right)^{1/4},\qquad g=\sqrt{\frac{S_0(1/2+h_0/3)}A}.$$

Mit $c_0^3=2/9$ folgt aus (7.1), durch AM–GM auf p,p,p,r,

$$\frac{H_{\rm kl}}A\le\frac{c_0P_0R_0^{1/3}}A p r^{1/3}
\le\left(a\frac{3p+r}4\right)^{4/3}=:u^{4/3}.$$

Insbesondere E u≤a. Nach M7 gilt, mit $v=g(s+(h_b+3/2)/(h_0+3/2))/2$,

$$\frac{H_{\rm gr}+S/2}{A}\le\frac{S(h_b+3/2)}{3A}\le v^2,
\qquad \mathbb E v\le g.$$

Die zweite Ungleichung ist AM–GM für s und $(h_b+3/2)/(h_0+3/2)$; ihr Produkt mal g² ergibt exakt den vorangehenden Ausdruck. Der verschobene Quotient hat Mittelwert höchstens eins, auch wenn h_b=0 für manche Profile.

Nun ist für jedes Profil $u,v\ge0$ und $1\le (H+S/2)/A\le u^{4/3}+v^2$. Wäre $u+v<1$, dann wären u<1 und v<1, also $u^{4/3}\le u$ und $v^2\le v$; daraus folgte $1\le u+v<1$. Somit gilt auf **jedem** zulässigen Profil $u+v\ge1$. Mittelung ergibt

$$\boxed{1\le a+g.}\tag{M11}$$

Dies ist genau Alternative 1 von M10. Es reicht diese eine Alternative; weder die anderen beiden noch die numerische Wahl der günstigsten Schwelle sind für den Beweis notwendig. Ausgeschrieben ist die affine Separationsungleichung auf jedem Profil

$$\frac{3a}{4P_0}P_b+\frac{a}{4R_0}R+\frac{g}{2S_0}S+
\frac{g}{2(h_0+3/2)}h_b\ge1-\frac{3g}{4(h_0+3/2)}.$$

Die vier nichtnegativen Koeffizienten sind die gesuchten Budgetmultiplikatoren. Ihre Anwendung auf die vier Mittelwertbudgets liefert M11. Dies ist ein konkretes duales Ausschlusszertifikat für das volle LP M, nicht nur für die in Stufe 2 ausgewählten Clique-Profile. Es wird keine statistische Unabhängigkeit und insbesondere keine Abschätzung $\mathbb E(Sh_b)\le\mathbb E S\,\mathbb E h_b$ unterstellt (eine solche wäre im Allgemeinen falsch). Auch die Gleichheit von Optimalwert und dualem Wert eines numerisch gelösten LP ist nicht vorausgesetzt.

Die vorher beobachteten zwei Gruppen von Trägerprofilen haben eine passende qualitative Erklärung: Bei u+v nahe eins muss, falls auch die Kopplung nahe Gleichheit ist, die Masse überwiegend in einem der beiden Terme liegen, da für 0<u,v<1 die Potenzen strikt unter ihren Argumenten liegen. Das ist keine Klassifikation tatsächlicher Extremalprofile und keine Behauptung, M11 sei das scharfe Dualoptimum.

### 5.3 Feste Schwelle und endliche Schranke mit explizitem q₀

Wähle nun **b=2q/3**, unabhängig von d. Wir nehmen zum Widerspruch an, dass q≥101 und $9d^2\le q^3$. Wegen d≥0 ist dies gleichwertig zu $d/q^{3/2}\le1/3$. Da q≥101>100, folgt

$$d/q^2\le1/30,\qquad d^2/q^3\le1/9.$$

Die folgenden fünf rationalen Konstanten sind absichtlich uniform über das gesamte Widerspruchsregime gewählt:

$$\begin{aligned}
A_0&=\tfrac14(1-1/101)(1-1/101^2)=255000/1030301,\\
s_0&=(1+2/101)(1+1/30)=3193/3030,\\
D_0&=(1+2/101)(1+1/101),\\
r_0&=D_0/3=3502/10201,\\
p_0&=5D_0/6=8755/10201,\\
t_0&=5D_0/4=26265/20402.
\end{aligned}$$

Aus N=q³+d≥q³ und den exakten Budgetdefinitionen folgt Zeile für Zeile:

$$\begin{aligned}
 A&=\frac{q^2}{4}(1-1/q)(1-1/q^2)\ge A_0q^2,\\
 S_0&=\frac{(q+2)d(q^2+d)}{N}\le (1+2/q)(1+d/q^2)d\le s_0d,\\
 R_0&=\frac{(q+2)(q+1)q\,d}{3N}\le \tfrac13(1+2/q)(1+1/q)d\le r_0d,\\
 P_0&=\frac{(5q/3)(q+2)(q+1)d}{2N}\le\tfrac56(1+2/q)(1+1/q)d\le p_0d,\\
 h_0&=\frac{(5/2)(q+2)(q+1)d}{2N}\le\tfrac54(1+2/q)(1+1/q)d/q\le t_0 d/q.
\end{aligned}$$

A_0 ist eine neue feste Zahl, nicht A_q; die Kleinbuchstaben s_0,r_0,p_0,t_0 sind reine Koeffizienten und nicht die vorigen normierten Zeilenstatistiken. Mit diesen Abschätzungen und dem angenommenen d folgt

$$\begin{aligned}
a^4&=\frac{2P_0^3R_0}{9A^3}\le\frac{2p_0^3r_0}{9A_0^3}\frac{d^4}{q^6}
\le\frac{2p_0^3r_0}{729 A_0^3}
=\frac{193249862677}{4920750000000} <\left(\frac9{20}\right)^4,\\
g^2&=\frac{S_0(1/2+h_0/3)}A\le\frac{s_0}{A_0}\left(\frac{d}{2q^2}+\frac{t_0 d^2}{3q^3}\right)
\le\frac{s_0}{A_0}\left(\frac1{60}+\frac{t_0}{27}\right)
=\frac{377262529}{1377000000}<\left(\frac{53}{100}\right)^2.
\end{aligned}$$

Alle Vergleiche sind rationale Vergleiche positiver Zahlen (Anhang E, exakt nachgerechnet). Somit

$$1\le a+g<\frac9{20}+\frac{53}{100}=\frac{49}{50}<1,$$

Widerspruch. Das beweist K4-fin mit **c=1/3, q₀=101**, sogar strikt. Kein asymptotischer Schritt wird für diese endliche Aussage benötigt. Der Beweis gilt gleichermaßen für jedes zulässige d des M-Modells. Die Form $9d^2>q^3$ ist polynomial mit ganzzahligen Koeffizienten. Eine mögliche formale Umsetzung kann die rationalen Konstanten 9/20, 53/100 direkt in die Zeilenscores einsetzen, da sie die Wurzeln a und g nach oben abschätzen; die vollständige Lean-Umsetzung wird hier nicht behauptet.

### 5.4 Konstante derselben Schwelle im Grenzwert

Nur zur Einordnung der Stufe-2-Daten und ohne weitere Suche nach einer optimalen Schwelle ergibt sich aus derselben Ungleichung eine bessere asymptotische Konstante. Sei q→∞ entlang einer beliebigen Folge ungerader q mit zulässigem d und beschränktem $x=d/q^{3/2}$. Folgen mit unbeschränktem Verhältnis können den unten behaupteten liminf nicht widerlegen, denn eine Verletzung eines festen unteren Grenzwerts liefert eine beschränkte Teilfolge.

Aus der Beschränktheit folgt $d/q^2=O(q^{-1/2})$ und $d/q^3=O(q^{-3/2})$. Alle fünf normierten Budgets konvergieren damit gleichmäßig für beschränktes x:

$$\frac{A}{q^2}\to\frac14,\qquad \frac{S_0}{d}\to1,\qquad \frac{R_0}{d}\to\frac13,\qquad \frac{P_0}{d}\to\frac56,\qquad \frac{q h_0}{d}\to\frac54.$$

Beispielsweise ist $S_0/d=(1+2/q)(1+d/q^2)/(1+d/q^3)$; die drei anderen Quotienten folgen aus denselben Faktoren und dem festen b. Die Division durch d ist erlaubt, da d>0. Mit M11 erhalten wir

$$\begin{aligned}
a^4&=\left(\frac{2000}{729}+o(1)\right)x^4,\\
g^2&=\frac{S_0}{2A}+\frac{S_0h_0}{3A}=o(1)+\left(\frac53+o(1)\right)x^2.
\end{aligned}$$

Die additive Fehlergröße in g² geht gegen null, weil $S_0/A=O(d/q^2)$. Da x beschränkt und nichtnegativ ist, folgt durch Stetigkeit der Wurzeln (oder $|\sqrt u-\sqrt v|\le\sqrt{|u-v|}$ für u,v≥0):

$$1\le a+g=\left((2000/729)^{1/4}+\sqrt{5/3}\right)x+o(1).$$

Eine Teilfolge mit x≤c_*−η für ein η>0 ist damit unmöglich. Dies liefert K4 für M und echte Arrays. Die Dezimalangabe ist nur Orientierung, maßgeblich ist die exakte algebraische Konstante. Keine Behauptung, c_* sei optimal.

### 5.5 Methodengrenze, Zeugenfilter und Konsequenz

Aus §2.1 folgt für alle hinreichend großen ungeraden q die Zulässigkeit des dortigen fraktionalen Zeugen in M bei $d=q\lceil4\sqrt q\rceil$. Diese ganzzahlige d-Wahl ist zulässig, obwohl die Verteilungsgewichte rational sind. Daher zusammen mit K4-fin

$$\frac13 q^{3/2}<d_M(q)\le q\lceil4\sqrt q\rceil=(4+o(1))q^{3/2}.$$

Das ist **eine asymptotisch exakte Exponentenaussage für M**. Sie gilt auch für das stärkere M_exact, da dessen untere Schranke aus M folgt und der fraktionale Zeuge auch M6 erfüllt. Die im Auftrag zitierte LP+-Erweiterung mit separat je Tripel modellierten Vergleichsmaßen besitzt ebenfalls denselben fraktionalen Zeugen asymptotisch. Keine Übertragung auf die stärkere, hier nicht modellierte gemeinsame Vergleichszeilenrealisierung. Insbesondere keine Behauptung, alle denkbaren ≤3-Spalten-Methoden inklusive bisher nicht modellierter Ganzzahligkeitsbedingungen seien damit ausgeschöpft. Die bekannte Methodengrenze im Sinn der gelesenen Dateien ist im Exponenten erreicht, nicht überschritten.

Für echte Arrays folgt nur die Untergrenze $\Delta_q\ge d_M(q)$, **nicht** eine obere Schranke von Ordnung q^(3/2). Die fraktionale Gegenkonstruktion ist keine tatsächliche CA-Konstruktion. Die echten Fusionen haben d von quadratischer Ordnung und sind mit K4 vereinbar; der Beweis braucht ihre Existenz nicht. Ebenso wurden keine Minimalitäts- oder Kleinüberschussannahmen eingeführt. Der Widerspruch testet konkret alle d≤q^(3/2)/3 innerhalb einer nicht künstlich durch die Konklusion definierten Profilmenge.

**Zeugenfilter (Rechnung):** Stufe 3 prüft die beiden rationalen Konstanten direkt, zusätzlich die Budgetabschätzungen an allen 4.951 ungeraden Ordnungen 101≤q≤10001 beim jeweils größten ganzzahligen d des Widerspruchsbereichs. Sie vergleicht K4-fin mit den sieben einschlägigen Intervallen aus Stufe 2, allen sieben bereits kontrollierten fraktionalen Zeugen und vier größeren Fusion-Formelwerten q=127,255,511,1023 mit d=3q²+3q−1. Die letzte Zahl ergibt sich aus der Fusion von (q+1)³ OA-Zeilen und Entfernung der zwei konstanten Nullbildzeilen: Jede Null-Dreierzelle hat zuvor acht Urbilder, behält sechs; andere Zellen werden nicht verändert. Diese vier Tests sind reine Formelvergleiche, keine neue Enumeration großer Fusionsarrays. Die bisherigen drei vollständig kontrollierten kleinen Fusionsarrays und fünf Tabellenwerte fallen unterhalb der endlichen Schwelle q₀; sie wurden bereits mit dem allgemeinen M10-Score überprüft (§4.5). Keine neue Behauptung zu Tabellenwerten. Sämtliche Assertions der Stufe 3 bestanden. Die numerischen Ausgaben in den Anhängen dokumentieren nur Kontrollen; die universelle Aussage folgt aus §§5.1–5.4 und nicht aus endlich vielen getesteten q.

**Vorschlag für die R1-Tafel nach Gegenlese (jetzt C, nicht eingetragen):**

> Neuer Abschluss (K4): Für jedes ungerade q≥101 gilt $9\Delta_q^2>q^3$. Asymptotisch gilt $\liminf \Delta_q/q^{3/2}\ge[(2000/729)^{1/4}+\sqrt{5/3}]^{-1}\approx0{,}38790$. Die Eingänge sind (4.1), (2.1)–(2.5), (W), (7.3) und die elementare Zeilenabschätzung $3H_{\rm groß}\le S h_b$; affine Separation statt Markov, feste Schwelle b=2q/3. Keine Projektivebene, keine Minimalität, keine höheren Projektionen. Das K3-Profilminimum hat damit genau Exponent 3/2; die bisherige fraktionale Methodengrenze bleibt bestehen. Kein Beleg für eine obere Schranke dieser Ordnung für echte Arrays.

### 5.6 Prüfliste für Claude und Abbruch

| Prüfpunkt | Erwarteter Befund (keine Selbstabnahme) |
|---|---|
| Eingänge und Quantoren | Beliebiges CA, q ungerade ≥3; d>0; Profilrelation y_ij≤x_i,x_j aus (2.2); kein M_exact benötigt |
| M7 | Große Tripel sind Dreiecke; 3(z_J−b)_+≤Σx_i; t_i≤h_b über gegenüberliegende Kanten |
| M11 | Normierung aller vier Budgets; AM–GM für u, v; Verschiebung 3/2; jedes Profil u+v≥1; affine Mittelung ohne Produktbudget |
| K4-fin | b=2q/3; d/q²≤1/30; alle fünf uniformen Koeffizienten; a⁴ und g² exakt; 49/50<1 |
| K4 | Quotienten der fünf Budgets; Konstanten 2000/729 und 5/3; Beschränktheits-/Teilfolgenargument |
| Methodengrenze | Fraktionaler Zeuge erfüllt M und M_exact; LP+ getrennt; keine echte obere Schranke q^(3/2) behauptet |
| Rechnung | Anhang E/F reproduzieren; exakte Vergleiche und reine Dezimaldarstellung auseinanderhalten |
| Reichweite | d_M=Θ(q^(3/2)); Δ nur nach unten; exaktes endliches Optimum und optimale Konstante offen; K1–K3 unverändert |

**Abbruch nach Stufe 3:** Ziel erreicht (Herleitung C), daher ist die bedingte Stufe 4 nicht auszuführen. Stufen 1 und 2 wurden an den Nutzer-Stufentoren unterbrochen; Stufe 3 wurde erst nach dem zweiten „weiter“ ausgeführt. Keine weitere Exponentenjagd, keine Repo- oder Tafeländerung, kein Neuheitsurteil, keine Lean-Behauptung. Unabhängige Abnahme durch Claude ausstehend.


## Anhang A — Vollständiger ausgeführter Python-Code der Stufe 1

Datei `stufe1.py`. Python 3 mit NumPy; keine Netzabhängigkeiten, keine Zufallswahl. SHA-256 des ausgeführten Skripts: `226aa11c84207236ba010c65342b775655b040649d45abd71cd1d50ce5ca4813`.

```python
from fractions import Fraction as F
from math import comb, isqrt, prod
from itertools import combinations, product
import numpy as np


def fall(n,j):
    return prod(range(n-j+1,n+1))


def weights(xs,ys,A,B):
    dx1,dx2=xs[1]-xs[0],xs[2]-xs[0]
    dy1,dy2=ys[1]-ys[0],ys[2]-ys[0]
    det=dx1*dy2-dx2*dy1
    p1=F((A-xs[0])*dy2-(B-ys[0])*dx2,det)
    p2=F(dx1*(B-ys[0])-dy1*(A-xs[0]),det)
    return [1-p1-p2,p1,p2]


def budget_check(q,d,S,R,pair_hist):
    # pair_hist[x] = E number of pairs with excess exactly x,
    # not the number of cells; all values are exact fractions.
    k=q+2; N=q**3+d; K=comb(k,2); T=comb(k,3)
    assert sum(pair_hist.values())==K
    assert S<=F(k*d*(q*q+d),N)
    assert R<=F(2*T*d,N)
    # For P_b, check all breakpoints of both linear sides.
    # For h_b check left limits at every positive weight.
    for b in sorted(set(pair_hist)|{0,d}):
        P=sum(n*min(x,b) for x,n in pair_hist.items())
        assert P<=F((q+b)*K*d,N)
        if b>0:
            h=sum(n for x,n in pair_hist.items() if x>=b)
            assert h<=F((b+q)*K*d,b*N)
    # The independent exact cell-normalized resource identity,
    # only a diagnostic here, not part of the specified coarse LP.
    I=sum(n*F(x,q+x) for x,n in pair_hist.items())
    assert I==F(K*d,N)


def witness(q):
    k=q+2; K=comb(k,2); T=comb(k,3)
    m=isqrt(16*q); m+=int(m*m<16*q)
    d=q*m; N=q**3+d
    L=[isqrt(9*q)//4,2*isqrt(q),12*isqrt(q)]
    assert 4<=L[0]<L[1]<L[2]<=k
    A=F(fall(k,2)*(q+m),q*q+m)
    B=F(fall(k,3)*(1+m),q*q+m)
    p=weights([fall(l,2) for l in L],[fall(l,3) for l in L],A,B)
    assert min(p)>0 and sum(p)==1
    assert sum(w*fall(l,2) for w,l in zip(p,L))==A
    assert sum(w*fall(l,3) for w,l in zip(p,L))==B
    # By symmetry these counts of equal pairs and constant triples
    # reproduce each equal pair cell and each constant triple cell.
    assert F(N,q*K)*sum(w*comb(l,2) for w,l in zip(p,L))==q+m
    assert F(N,q*T)*sum(w*comb(l,3) for w,l in zip(p,L))==1+m
    # all one-column cells, and the remaining equality patterns
    # follow from exact marginals (symbol and column symmetry).
    assert N//q==q*q+m
    S=k*m
    R=sum(w*comb(l,3) for w,l in zip(p,L))
    Pcount=sum(w*comb(l,2) for w,l in zip(p,L))
    # pointwise e=m, delta=m on clique, m_J=m on clique triples:
    assert 0<m<=d
    margin=min(m*comb(l,3)+F(S,2)-F((q-1)*(q*q-1),4*q) for l in L)
    assert margin>=0
    budget_check(q,d,F(S),R,{0:K-Pcount,m:Pcount})
    # optional exact budgets for all three arities, as diagnostic
    assert F(k*m,q*q+m)==F(k*d,N)
    assert R*F(m,1+m)==F(T*d,N)
    # LP+ in the SEPARATE per-triplet comparison-measure model.
    pi=sum(w*fall(l,4) for w,l in zip(p,L))/((k-3)*B)
    C=F(q*q-1,4*q)
    U=min(m*comb(l-1,3)*(1-pi)/((q-1)*C) for l in L)
    V=[]
    for l in L:
        rhs=C-F(m*l,2)+F(q+1,2*q)*m*comb(l,2)
        assert rhs>0
        V.append(m*comb(l,3)*pi/rhs)
    print('FRAC',q,'d',d,'L',L,'p_min',f'{float(min(p)):.8f}',
          'coupling_margin',str(margin),'core','PASS',
          'LP+ ratios',f'{float(U):.6f}',f'{float(min(V)):.6f}',
          'LP+','PASS' if min(U,min(V))>=1 else 'FAIL')


def mul(x,y,h,poly):
    z=0
    while y:
        if y&1: z^=x
        y>>=1; x<<=1
        if x&(1<<h): x^=poly
    return z


def fusion(h,poly):
    Q=1<<h; q=Q-1; k=q+2
    rows=[]
    for a,b,c in product(range(Q),repeat=3):
        if (a,b,c)==(0,0,1): continue
        z=[c^mul(b,x,h,poly)^mul(a,mul(x,x,h,poly),h,poly)
           for x in range(Q)]+[a]
        rows.append([max(0,x-1) for x in z])
    A=np.asarray(rows,dtype=np.int64); N=len(A); d=N-q**3
    assert A.shape==(Q**3-1,k)
    e=[]; delta={}; pair_hist={}; H=np.zeros(N,dtype=np.int64)
    R=np.zeros(N,dtype=np.int64)
    S=np.zeros(N,dtype=np.int64)
    Eexact=F(0); Mexact=F(0)
    for i in range(k):
        c=np.bincount(A[:,i],minlength=q); z=c-q*q
        assert min(z)>=0 and sum(z)==d
        e.append(z[A[:,i]]); S+=e[-1]
        Eexact+=sum(F(int(n)*int(x),q*q+int(x)) for n,x in zip(c,z))/N
    for i,j in combinations(range(k),2):
        c=np.bincount(A[:,i]*q+A[:,j],minlength=q*q); z=c-q
        assert min(z)>=0 and sum(z)==d
        delta[i,j]=z[A[:,i]*q+A[:,j]]
        assert np.all(delta[i,j]<=np.minimum(e[i],e[j]))
        for x,n in zip(z,c):
            x=int(x); pair_hist[x]=pair_hist.get(x,0)+int(n)
    for i,j,l in combinations(range(k),3):
        key=(A[:,i]*q+A[:,j])*q+A[:,l]
        c=np.bincount(key,minlength=q**3); z=c-1
        assert min(z)>=0 and sum(z)==d
        m=z[key]
        assert np.all(m<=delta[i,j]) and np.all(m<=delta[i,l]) and np.all(m<=delta[j,l])
        H+=m; R+=(m>0)
        Mexact+=F(int(z.sum()),N)
    margin=4*q*H+2*q*S-(q-1)*(q*q-1)
    assert min(margin)>=0
    budget_check(q,d,F(int(S.sum()),N),F(int(R.sum()),N),
                 {x:F(n,N) for x,n in pair_hist.items()})
    assert Eexact==F(k*d,N) and Mexact==F(comb(k,3)*d,N)
    print('FUSION',q,'N',N,'d',d,'min_scaled_coupling_margin',int(min(margin)),
          'mean_S',F(int(S.sum()),N),'mean_R',F(int(R.sum()),N),'PASS')


if __name__=='__main__':
    x=[F(3,4),F(2),F(12)]
    p=weights([a*a for a in x],[a**3 for a in x],F(1),F(4))
    assert p==[F(128,135),F(1,20),F(1,540)]
    assert sum(w*a**4 for w,a in zip(p,x))==F(79,2)
    print('LIMIT_WEIGHTS',*[str(w) for w in p],'fourth',F(79,2))
    for q in [151,1001,10001,100001,1000001,100000001,10000000001]:
        witness(q)
    for h,poly in [(2,0b111),(3,0b1011),(4,0b10011)]:
        fusion(h,poly)
    print('STUFE_1: alle Kernmodell- und Fusionskontrollen bestanden; LP+ separat.')

```

## Anhang B — Unveränderte Rohausgabe der Stufe 1

SHA-256 (einschließlich abschließendem Zeilenumbruch): `296a1c2150e935907c215bfe33663d10a912e9103312215cf664f138178c59a4`.

```text
LIMIT_WEIGHTS 128/135 1/20 1/540 fourth 79/2
FRAC 151 d 7550 L [9, 24, 144] p_min 0.00169783 coupling_margin 356775/151 core PASS LP+ ratios 0.177210 3.749624 LP+ FAIL
FRAC 1001 d 127127 L [23, 62, 372] p_min 0.00182463 coupling_margin 76792215/2002 core PASS LP+ ratios 0.561978 4.248910 LP+ FAIL
FRAC 10001 d 4010401 L [75, 200, 1200] p_min 0.00181273 coupling_margin 81620696253/20002 core PASS LP+ ratios 0.939635 4.790218 LP+ FAIL
FRAC 100001 d 126501265 L [237, 632, 3792] p_min 0.00184112 coupling_margin 66885558398895/200002 core PASS LP+ ratios 1.060575 4.881712 LP+ PASS
FRAC 1000001 d 4001004001 L [750, 2000, 12000] p_min 0.00184785 coupling_margin 64392639396075003/2000002 core PASS LP+ ratios 1.105305 4.922559 LP+ PASS
FRAC 100000001 d 4000100040001 L [7500, 20000, 120000] p_min 0.00185145 coupling_margin 62689082514391168875003/200000002 core PASS LP+ ratios 1.123019 4.936004 LP+ PASS
FRAC 10000000001 d 4000010000400001 L [75000, 200000, 1200000] p_min 0.00185181 coupling_margin 62518906450014390679376250003/20000000002 core PASS LP+ ratios 1.124802 4.937350 LP+ PASS
FUSION 3 N 63 d 36 min_scaled_coupling_margin 194 mean_S 1510/21 mean_R 550/63 PASS
FUSION 7 N 511 d 168 min_scaled_coupling_margin 1602 mean_S 20142/73 mean_R 3540/73 PASS
FUSION 15 N 4095 d 720 min_scaled_coupling_margin 12674 mean_S 41650/39 mean_R 26248/117 PASS
STUFE_1: alle Kernmodell- und Fusionskontrollen bestanden; LP+ separat.
```

## Anhang C — Vollständiger ausgeführter Python-Code der Stufe 2

Datei `stufe2.py`. Python 3, NumPy und SciPy 1.17.0; Ausführung mit `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python stufe2.py`. Keine Zufallswahl oder Netzabhängigkeiten. Die Unterzertifikate und die abschließenden Zulässigkeitsprüfungen benutzen rationale Arithmetik; die LP-Suche und die Auswahl der Schwelle benutzen Gleitkomma. Die Rohgewichte können bei einer anderen HiGHS-Version variieren; das Skript prüft jedes ausgegebene obere Zertifikat erneut exakt. SHA-256 des ausgeführten Skripts: `e68c3fcc892b4f0691f77acebd07ac59ddac30c9c4c71f24ebe7fd2d09dd9dfa`.

```python
from fractions import Fraction as F
from math import comb, isqrt, ceil, log
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from functools import lru_cache

SCALE=10**8

def params(q,d):
    k=q+2; N=q**3+d; K=comb(k,2); T=comb(k,3)
    A=F((q-1)*(q*q-1),4*q)
    return A,F(k*d*(q*q+d),N),F(2*T*d,N),F(K*d,N)

def root_upper(x,p):
    # Exact upper bound for x**(1/p), on a fixed rational grid.
    a=x.numerator*SCALE**p; b=x.denominator
    hi=1
    while b*hi**p<a: hi*=2
    lo=0
    while hi-lo>1:
        m=(lo+hi)//2
        if b*m**p>=a: hi=m
        else: lo=m
    return F(hi,SCALE) if a else F(0)

@lru_cache(None)
def thresholds(q):
    return sorted({F(q*i,16) for i in range(1,129)} | {F(q,32),F(q,64)})

def lower_score(q,d,b):
    A,S,R,I=params(q,d); P=(q+b)*I; h=(1+F(q,b))*I
    # The small group cost uses c0^3=2/9; the two alternatives
    # for the large group use M7, with or without the S/2 term.
    sm=root_upper(F(2,9)*P**3*R/A**3,4)
    g1=root_upper(S*(F(1,2)+h/3)/A,2)
    g2=S/(2*A)+root_upper(S*h/(3*A),2)
    # Alternative using (7.2), with c0^2 replaced by exact cube/square.
    # H_large <= d*(2h)^(3/2)/6; normalized score (H_large/A)^(2/3).
    g3=S/(2*A)+root_upper(F(2,9)*d*d*h**3/A**2,3)
    return sm+min(g1,g2,g3)

def lower(q):
    def excluded(d):
        if d==0:return True,None,None
        # Float screen only selects candidate b; exact root arithmetic
        # certifies exclusion. All chosen b are independently allowed.
        A,S,R,I=map(float,params(q,d))
        def estimate(b):
            b=float(b); P=(q+b)*I; h=(1+q/b)*I
            return (2*P**3*R/(9*A**3))**.25 + min((S*(.5+h/3)/A)**.5,S/(2*A)+(S*h/(3*A))**.5,S/(2*A)+(2*d*d*h**3/(9*A*A))**(1/3))
        b=min(thresholds(q),key=estimate)
        z=lower_score(q,d,b)
        return z<1,b,z
    lo=0; hi=q*q*4
    while hi-lo>1:
        mid=(hi+lo)//2
        if excluded(mid)[0]:lo=mid
        else:hi=mid
    if lo==0:return 1,'-',F(0)
    ok,b,z=excluded(lo); assert ok
    # For the fixed b all budget functions and the three alternatives
    # are nondecreasing in d, so all 0<d<=lo are excluded too.
    return lo+1,b,z

def types(q,d,full):
    A,_,_,_=params(q,d); k=q+2
    # l=0 means no positive pair/triple, S filled with x_i.
    out=[]
    S=ceil(2*A)
    if S<=k*d:out.append((0,0,S,0,0))
    for l in range(3,k+1):
        R=comb(l,3); h=comb(l,2)
        amax=min(d,ceil(A/(R+F(l,2))))
        if amax<1:continue
        if full: aa=range(1,amax+1)
        else:
            aa=sorted({1,amax,max(1,amax-1)} | {max(1,ceil(F(amax*i,16))) for i in range(1,16)})
        for a in aa:
            S=max(l*a,ceil(2*A-2*a*R))
            if S<=k*d:out.append((l,a,S,R,h))
    return out

def exact_check(q,d,atoms):
    A,BS,BR,I=params(q,d)
    assert sum(w for p,w in atoms)==1
    if min(w for p,w in atoms)<0:return False
    for (l,a,S,R,h),w in atoms:
        assert 0<=a<=d and S>=l*a and S<= (q+2)*d and S+2*a*R>=2*A
        assert (R,h)==((comb(l,3),comb(l,2)) if l else (0,0))
    if sum(w*p[2] for p,w in atoms)>BS:return False
    if sum(w*p[3] for p,w in atoms)>BR:return False
    for b in sorted({p[1] for p,w in atoms if p[1]>0}):
        if sum(w*p[4]*min(b,p[1]) for p,w in atoms)>(q+b)*I:return False
        if sum(w*p[4] for p,w in atoms if p[1]>=b)>(1+F(q,b))*I:return False
    return True

def upper_lp(q,d,full):
    # Constraint generation: all active-weight breakpoints checked;
    # each LP only uses a subset of threshold constraints until needed.
    A,BS,BR,I=params(q,d); ts=types(q,d,full)
    if not ts:return None,None
    l,a,S,R,h=np.array(ts,dtype=np.float64).T
    n=len(ts); bs=float(BS);br=float(BR);iv=float(I)
    breaks=np.unique(a[a>0]); chosen=set()
    if len(breaks):chosen.update(breaks[np.unique(np.linspace(0,len(breaks)-1,min(16,len(breaks)),dtype=int))])
    base=[np.r_[S/bs,-1.],np.r_[R/br,-1.]]
    c=np.r_[np.zeros(n),1.];eq=np.r_[np.ones(n),0.][None,:]
    for _ in range(50):
        rows=base.copy()
        for b in sorted(chosen):
            rows.append(np.r_[h*np.minimum(a,b)/((q+b)*iv),-1.])
            rows.append(np.r_[h*(a>=b)/((1+q/b)*iv),-1.])
        sol=linprog(c,A_ub=np.asarray(rows),b_ub=np.zeros(len(rows)),A_eq=eq,b_eq=[1.],bounds=(0,None),method='highs')
        if not sol.success: return None,None
        # A restricted-LP lower bound on the minimax cost for these
        # candidate types. It is not a bound for unrestricted M.
        if sol.fun>1+1e-8:return None,float(sol.fun)
        inds=np.flatnonzero(sol.x[:-1]>1e-11)
        # Only occupied types are needed to check all breakpoints.
        supp=set(a[inds][a[inds]>0]);bad=set()
        for b in supp:
            p=np.dot(sol.x[inds],h[inds]*np.minimum(a[inds],b))/((q+b)*iv)
            z=np.dot(sol.x[inds],h[inds]*(a[inds]>=b))/((1+q/b)*iv)
            if max(p,z)>1+1e-9:bad.add(b)
        if bad-chosen:
            chosen|=bad;continue
        weights=[F(float(sol.x[i])).limit_denominator(10**10) for i in inds]
        total=sum(weights); atoms=[(ts[i],w/total) for i,w in zip(inds,weights) if w]
        if exact_check(q,d,atoms):return atoms,float(sol.fun)
        # Near a boundary float reconstruction may fail. Never report
        # a feasible witness without the exact rational check.
        return None,float(sol.fun)
    raise RuntimeError('constraint generation limit')

def upper(q,L):
    full=q<=101
    lo=L-1;hi=max(L,ceil(q**1.5))
    atoms,_=upper_lp(q,hi,full)
    while atoms is None:
        hi*=2; atoms,_=upper_lp(q,hi,full)
    while hi-lo>1:
        mid=(lo+hi)//2; w,_=upper_lp(q,mid,full)
        if w is None:lo=mid
        else:hi=mid;atoms=w
    assert exact_check(q,hi,atoms)
    return hi,atoms,full

if __name__=='__main__':
    qs=[3,5,7,9,13,21,31,51,71,101,201,501,1001,2001,5001,10001]
    data=[]
    for q in qs:
        L,b,z=lower(q);U,atoms,full=upper(q,L)
        print(f'q={q} L={L} U={U} b={b} score={float(z):.10f} L/q^1.5={L/q**1.5:.6f} U/q^1.5={U/q**1.5:.6f} full_clique={full}',flush=True)
        for p,w in atoms:print('  atom',p,'weight',w,flush=True)
        data.append((q,L,U))
    for idx in [5,9,12,15]:
        a,b=data[idx-3],data[idx]
        print(f'log-slope {a[0]}..{b[0]}: lower={log(b[1]/a[1])/log(b[0]/a[0]):.6f} upper={log(b[2]/a[2])/log(b[0]/a[0]):.6f}')
    # Regression of the numerical exclusion test on source witnesses.
    # The source table values are from FERNZIEL (not newly optimized).
    checks=[]
    for q in [151,1001,10001,100001,1000001,100000001,10000000001]:
        m=isqrt(16*q); m+=int(m*m<16*q)
        checks.append(('FRAC',q,q*m))
    checks.extend(('FUSION',q,3*q*q+3*q) for q in (3,7,15))
    checks.extend(('TABLE',q,d) for q,d in [(7,127),(9,216),(13,897),(23,3445),(25,3000)])
    for kind,q,d in checks:
        v=min(lower_score(q,d,b) for b in thresholds(q))
        assert v>=1
        print(f'FILTER {kind} q={q} d={d} min_upper_score={float(v):.9f} NOT_EXCLUDED')
```

## Anhang D — Unveränderte Rohausgabe der Stufe 2

SHA-256 (einschließlich abschließendem Zeilenumbruch): `0c8bda8ab6e4547c3296a9165d1946a11bd4a1ec961018ddc7e9517e5d6c76e6`.

```text
q=3 L=1 U=2 b=- score=0.0000000000 L/q^1.5=0.192450 U/q^1.5=0.384900 full_clique=True
  atom (0, 0, 3, 0, 0) weight 1
q=5 L=2 U=4 b=45/16 score=0.4718170130 L/q^1.5=0.178885 U/q^1.5=0.357771 full_clique=True
  atom (0, 0, 10, 0, 0) weight 37/142
  atom (3, 2, 6, 1, 3) weight 20/71
  atom (4, 1, 4, 4, 6) weight 65/142
q=7 L=4 U=8 b=21/4 score=0.7503794153 L/q^1.5=0.215980 U/q^1.5=0.431959 full_clique=True
  atom (0, 0, 21, 0, 0) weight 115/521
  atom (3, 4, 13, 1, 3) weight 140/521
  atom (4, 2, 8, 4, 6) weight 140/521
  atom (5, 1, 5, 10, 10) weight 126/521
q=9 L=7 U=13 b=117/16 score=0.9661130978 L/q^1.5=0.259259 U/q^1.5=0.481481 full_clique=True
  atom (0, 0, 36, 0, 0) weight 56/2027
  atom (3, 7, 22, 1, 3) weight 630/2027
  atom (4, 3, 12, 4, 6) weight 450/2027
  atom (5, 1, 16, 10, 10) weight 891/2027
q=13 L=12 U=25 b=91/8 score=0.9017359999 L/q^1.5=0.256015 U/q^1.5=0.533366 full_clique=True
  atom (0, 0, 78, 0, 0) weight 16/237
  atom (3, 16, 48, 1, 3) weight 91/237
  atom (5, 3, 18, 10, 10) weight 91/237
  atom (7, 1, 8, 35, 21) weight 13/79
q=21 L=27 U=57 b=21 score=0.9563311463 L/q^1.5=0.280566 U/q^1.5=0.592306 full_clique=True
  atom (3, 42, 126, 1, 3) weight 6517547786943949145987024/14527383618943836929146529
  atom (4, 18, 72, 4, 6) weight 432796532801840557037025/14527383618943836929146529
  atom (7, 3, 21, 35, 21) weight 5831953279344714529795680/14527383618943836929146529
  atom (8, 2, 16, 56, 28) weight 1745086019853332696326800/14527383618943836929146529
q=31 L=53 U=106 b=279/16 score=0.9979088500 L/q^1.5=0.307067 U/q^1.5=0.614134 full_clique=True
  atom (3, 93, 279, 1, 3) weight 230590085303378790474260634413457179060/771464604320605383984668194133462623367
  atom (4, 39, 156, 4, 6) weight 124713296615318236807148697301596875680/771464604320605383984668194133462623367
  atom (8, 4, 32, 56, 28) weight 326683685795073864268492601951873954107/771464604320605383984668194133462623367
  atom (10, 2, 20, 120, 45) weight 89477536606834492434766260466534614520/771464604320605383984668194133462623367
q=51 L=119 U=231 b=255/8 score=0.9999215500 L/q^1.5=0.326732 U/q^1.5=0.634245 full_clique=True
  atom (3, 231, 813, 1, 3) weight 76184020979795521944450045051707039120/854199512095096491670364281894892485897
  atom (4, 106, 427, 4, 6) weight 302117742065193936563171159492691234532/854199512095096491670364281894892485897
  atom (10, 5, 75, 120, 45) weight 1097381107770760865305671710808473251160/2562598536285289475011092845684677457691
  atom (12, 3, 36, 220, 66) weight 330312139379560234182557521243009385575/2562598536285289475011092845684677457691
q=71 L=201 U=387 b=355/8 score=0.9967654400 L/q^1.5=0.335976 U/q^1.5=0.646880 full_clique=True
  atom (4, 207, 829, 4, 6) weight 28157868335476569752616732824677385300/66531171680417796068808844945306650283
  atom (5, 100, 500, 10, 10) weight 1979382900297766023211108502708587658/66531171680417796068808844945306650283
  atom (12, 6, 72, 220, 66) weight 24353697516615418457444636444440778175/66531171680417796068808844945306650283
  atom (13, 4, 197, 286, 78) weight 12040222928028041835536367173479899150/66531171680417796068808844945306650283
q=101 L=351 U=659 b=505/8 score=0.9985612500 L/q^1.5=0.345800 U/q^1.5=0.649237 full_clique=True
  atom (4, 421, 1684, 4, 6) weight 25661517860359484886635727841017528169/86783145311401434878142083448625106169
  atom (5, 202, 1010, 10, 10) weight 13698210229952746224979850535843001250/86783145311401434878142083448625106169
  atom (14, 7, 98, 364, 91) weight 42801818264888661982464927863199547250/86783145311401434878142083448625106169
  atom (18, 3, 154, 816, 153) weight 4621598956200541784061577208565029500/86783145311401434878142083448625106169
q=201 L=1025 U=1830 b=1005/8 score=0.9999374800 L/q^1.5=0.359691 U/q^1.5=0.642180 full_clique=False
  atom (5, 804, 4020, 10, 10) weight 66167790547523156060734675904994836548/146543048045936928967713894366673970333
  atom (6, 437, 2622, 20, 15) weight 1010655878121130443230387459536187560/146543048045936928967713894366673970333
  atom (17, 15, 255, 680, 136) weight 1002780916232239852768921043545808745/146543048045936928967713894366673970333
  atom (20, 9, 180, 1140, 190) weight 78361820704060402610979909958597137480/146543048045936928967713894366673970333
q=501 L=4159 U=7143 b=2505/8 score=0.9999659900 L/q^1.5=0.370879 U/q^1.5=0.636977 full_clique=False
  atom (6, 2723, 16338, 20, 15) weight 1157267826952747939320060273043134457152/2938639995582536738081824042165230183757
  atom (7, 1627, 11389, 35, 21) weight 176850846886647000164758462975512855580/2938639995582536738081824042165230183757
  atom (28, 19, 762, 3276, 378) weight 166788206988763246884472304799829483065/2938639995582536738081824042165230183757
  atom (31, 14, 434, 4495, 465) weight 1437733114754378551712533001346753387960/2938639995582536738081824042165230183757
q=1001 L=11913 U=20038 b=5005/8 score=0.9999513700 L/q^1.5=0.376158 U/q^1.5=0.632708 full_clique=False
  atom (7, 6500, 45500, 35, 21) weight 678283860826202877206912174510347383960/1728192804712864635947829680216923254223
  atom (8, 4171, 33368, 56, 28) weight 110881251525591742596642409298721632980/1728192804712864635947829680216923254223
  atom (42, 22, 924, 11480, 861) weight 504029972819236187022409821765152404998/1728192804712864635947829680216923254223
  atom (44, 19, 836, 13244, 946) weight 434997719541833829121865274642701832285/1728192804712864635947829680216923254223
q=2001 L=33994 U=56248 b=22011/16 score=0.9999950352 L/q^1.5=0.379780 U/q^1.5=0.628400 full_clique=False
  atom (8, 16675, 133400, 56, 28) weight 980852261720330721911148999470750220/3253632162260963199133234949573398963
  atom (9, 11306, 101754, 84, 36) weight 509272880702113059407462626189160703/3253632162260963199133234949573398963
  atom (59, 31, 1829, 32509, 1711) weight 710201031315016958398853392353735708/3253632162260963199133234949573398963
  atom (61, 28, 1708, 35990, 1830) weight 1053305988523502459415769931559752332/3253632162260963199133234949573398963
q=5001 L=135404 U=219627 b=55011/16 score=0.9999964008 L/q^1.5=0.382865 U/q^1.5=0.621013 full_clique=False
  atom (10, 50010, 500100, 120, 45) weight 25653553662723633261927183545068266773/75019479769394396197228434958267988267
  atom (11, 36665, 403315, 165, 55) weight 17959104278041023300997700445577281553/150038959538788792394456869916535976534
  atom (92, 50, 4600, 125580, 4186) weight 32321622345631435364135292792274710855/150038959538788792394456869916535976534
  atom (96, 44, 4224, 142880, 4560) weight 24225562794834533602734754794273725290/75019479769394396197228434958267988267
q=10001 L=384429 U=615011 b=110011/16 score=0.9999974698 L/q^1.5=0.384371 U/q^1.5=0.614919 full_clique=False
  atom (12, 110631, 1327572, 220, 66) weight 1215798143419665272090473621682500486/2674404545910913796468376014821520685
  atom (13, 85479, 1111227, 286, 78) weight 318621499327369173813399999083573/33017340072974244400844148331129885
  atom (130, 70, 9100, 357760, 8385) weight 752735576128736512541671755415289798/2674404545910913796468376014821520685
  atom (136, 61, 8296, 410040, 9180) weight 226687494972331702919115079265986996/891468181970304598822792004940506895
log-slope 7..21: lower=1.738140 upper=1.787355
log-slope 31..101: lower=1.600577 upper=1.547060
log-slope 101..1001: lower=1.536688 upper=1.488756
log-slope 1001..10001: lower=1.509385 upper=1.487610
FILTER FRAC q=151 d=7550 min_upper_score=11.589880510 NOT_EXCLUDED
FILTER FRAC q=1001 d=127127 min_upper_score=10.726026030 NOT_EXCLUDED
FILTER FRAC q=10001 d=4010401 min_upper_score=10.451504740 NOT_EXCLUDED
FILTER FRAC q=100001 d=126501265 min_upper_score=10.348742190 NOT_EXCLUDED
FILTER FRAC q=1000001 d=4001004001 min_upper_score=10.326589300 NOT_EXCLUDED
FILTER FRAC q=100000001 d=4000100040001 min_upper_score=10.314329250 NOT_EXCLUDED
FILTER FRAC q=10000000001 d=4000010000400001 min_upper_score=10.313105560 NOT_EXCLUDED
FILTER FUSION q=3 d=36 min_upper_score=34.753271140 NOT_EXCLUDED
FILTER FUSION q=7 d=168 min_upper_score=37.936791540 NOT_EXCLUDED
FILTER FUSION q=15 d=720 min_upper_score=49.060736010 NOT_EXCLUDED
FILTER TABLE q=7 d=127 min_upper_score=29.389972710 NOT_EXCLUDED
FILTER TABLE q=9 d=216 min_upper_score=32.930106250 NOT_EXCLUDED
FILTER TABLE q=13 d=897 min_upper_score=76.305366430 NOT_EXCLUDED
FILTER TABLE q=23 d=3445 min_upper_score=129.635374720 NOT_EXCLUDED
FILTER TABLE q=25 d=3000 min_upper_score=97.694685080 NOT_EXCLUDED
```


## Anhang E — Vollständiger ausgeführter Python-Code der Stufe 3

`stufe3.py`, SHA-256 `27d4b375a0c89e8051b1b2850c9da36501428bf9a8740ccdf9e5a6bdea835850`. Python-Standardbibliothek; Aufruf `python stufe3.py > stufe3_output.txt`.

```python
from fractions import Fraction as F
from math import comb, isqrt
from decimal import Decimal, localcontext

# Exact constants in the uniform contradiction d <= q^(3/2)/3,
# q >= 101, b = 2q/3. No floating-point decision.
q0 = 101
c = F(1, 3)
D = F((q0+2)*(q0+1), q0*q0)
A0 = (1-F(1,q0))*(1-F(1,q0*q0))/4
s0 = (1+F(2,q0))*(1+F(1,30))
r0 = D/3
p0 = F(5,6)*D
h0 = F(5,4)*D
U = F(9,20)
V = F(53,100)
# a^4 and g_1^2 under the contradiction hypothesis.
A4 = F(2,9)*p0**3*r0*c**4/A0**3
G2 = s0*(c/20+h0*c*c/3)/A0
print('UNIFORM CONSTANTS')
for key,value in [('A0',A0),('s0',s0),('r0',r0),('p0',p0),('h0',h0),
                  ('a4_upper',A4),('U^4',U**4),('g1sq_upper',G2),('V^2',V**2),
                  ('U+V',U+V)]:
    print(key, value)
assert A4 < U**4 and G2 < V**2 and U+V < 1
print('exact constant certificate: PASS')

# Finite regression of the same analytic inequalities, NOT the proof
# of their uniform validity. Monotonicity permits the largest integer d
# in the contradiction region to be used in each check.
print('BOUNDARY REGRESSION')
num = 0
for q in range(q0,10002,2):
    d = isqrt(q**3)//3
    assert 9*d*d <= q**3 < 9*(d+1)**2
    k = q+2
    N = q**3+d
    A = F((q-1)*(q*q-1),4*q)
    BS = F(k*d*(q*q+d),N)
    BR = F(2*comb(k,3)*d,N)
    B = F(5*q,3)*F(comb(k,2)*d,N)
    C = F(5,2)*F(comb(k,2)*d,N)
    assert A >= A0*q*q
    assert BS <= s0*d and BR <= r0*d
    assert B <= p0*d and C <= h0*F(d,q)
    a4 = F(2,9)*B**3*BR/A**3
    g2 = BS*(F(1,2)+C/3)/A
    assert a4 <= A4 and g2 <= G2
    assert a4 < U**4 and g2 < V**2
    num += 1
    if q in (101,501,1001,5001,10001):
        print(q, 'd_boundary', d, 'a^4', f'{float(a4):.9f}',
              'g1^2', f'{float(g2):.9f}', 'PASS')
print('odd q checked:',num)

# Compare the explicit theorem to the previously certified intervals.
intervals = [(101,351,659),(201,1025,1830),(501,4159,7143),
             (1001,11913,20038),(2001,33994,56248),
             (5001,135404,219627),(10001,384429,615011)]
for q,L,W in intervals:
    assert 9*L*L > q**3 and L <= W
print('prior intervals compatible:',len(intervals))

# Frac witness (already checked in stage 1); only comparison with new
# bound, not a reconstruction of its profiles or LP+ here.
for q in [151,1001,10001,100001,1000001,100000001,10000000001]:
    m = isqrt(16*q)
    m += int(m*m<16*q)
    d=q*m
    assert 9*d*d > q**3
print('prior fractional witnesses compatible: 7')

# Fusion values after removal of the two constant zero-image rows
# (U2a, PM3); formula checks, not new full-array enumeration.
for h in (7,8,9,10):
    q=2**h-1
    d=3*q*q+3*q-1
    assert q>=q0 and 9*d*d > q**3
print('larger fusion formula checks: 4')

# Display only: no rounding used in any certificate decision.
with localcontext() as ctx:
    ctx.prec=40
    alpha=(Decimal(2000)/729).sqrt().sqrt()
    gamma=(Decimal(5)/3).sqrt()
    print('alpha =',f'{alpha:.12f}')
    print('gamma =',f'{gamma:.12f}')
    print('asymptotic lower constant =',f'{1/(alpha+gamma):.12f}')
```

## Anhang F — Unveränderte Rohausgabe der Stufe 3

SHA-256 `141d6fa9f892a1f7aeb9e0d618c74e55364717084d9673fa3def6651907453be`.

```text
UNIFORM CONSTANTS
A0 255000/1030301
s0 3193/3030
r0 3502/10201
p0 8755/10201
h0 26265/20402
a4_upper 193249862677/4920750000000
U^4 6561/160000
g1sq_upper 377262529/1377000000
V^2 2809/10000
U+V 49/50
exact constant certificate: PASS
BOUNDARY REGRESSION
101 d_boundary 338 a^4 0.039060848 g1^2 0.272926474 PASS
501 d_boundary 3737 a^4 0.034858624 g1^2 0.220495424 PASS
1001 d_boundary 10556 a^4 0.034370257 g1^2 0.209585692 PASS
5001 d_boundary 117886 a^4 0.033971221 g1^2 0.195756729 PASS
10001 d_boundary 333383 a^4 0.033920831 g1^2 0.192603990 PASS
odd q checked: 4951
prior intervals compatible: 7
prior fractional witnesses compatible: 7
larger fusion formula checks: 4
alpha = 1.286991316987
gamma = 1.290994448736
asymptotic lower constant = 0.387899736801
```
