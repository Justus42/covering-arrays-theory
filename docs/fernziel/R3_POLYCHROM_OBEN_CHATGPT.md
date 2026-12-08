# R3 – Obere Schranke für die polychromatische Zahl

**Datum:** 08.12.2026. **Rolle:** ChatGPT, ein Durchgang; neuer Beweisvorschlag zur unabhängigen Gegenlese, keine Repo-Statussetzung.

## 0. Ergebnis und Lesebasis

**Beweis (neu):** Für jedes ganzzahlige `q ≥ 3` gilt

\[
\boxed{p(q)\le q^2-q.}
\]

Damit ist die bisherige triviale Schranke `q²−q+1` für alle `q≥3` strikt verbessert (bei `q=3` ist die bekannte Schranke 5 stärker). Der Beweis schließt die Gleichheit in der trivialen Schranke durch eine Kollisionszählung, einen Dreidimensionalitätszwang und eine elementare Kugelpackung aus. Er benutzt keine Körperstruktur und keine Gruppenannahme.

**Beweis (neue notwendige Struktur):** Eine Färbung mit `M≥q²−3q` Farben muss für große `q` in Familien mit nichtleerem Mittelwort Farben mit linear in `q` wachsender Vielfachheit auf *verschiedenen* Wörtern zulassen. Genauer: Es gibt eine solche Familie mit einer Farbe auf mindestens

\[
\left\lceil\frac{q^2(q-1)^2}{M(q^2-M)}\right\rceil-1
\ \ge\ \left\lceil\frac{(q-1)^2}{3q}\right\rceil-1
\]

verschiedenen Wörtern. Eine analoge notwendige Bedingung gilt gleichzeitig für mindestens die Hälfte der Farben, siehe §4.3. Insbesondere wäre eine Familie von Färbungen mit einheitlich `o(q)`-beschränkter Farbvielfachheit in allen Familien mit nichtleerem Mittelwort kein Kandidat für `M=q²−O(q)`.

**Offen:** Die geforderte Schranke `p(q)≤q²−3q` (oder eine konstante proportionale Verbesserung) ist nicht erreicht. Die neue Schranke schließt lediglich den obersten Wert aus; sie ändert die asymptotische Untergrenze der Konstante des Färbungswegs nicht.

Lesebasis: `Justus42/covering-arrays-theory`, Zweig `main`. Ausschließlich folgende Auftrags- bzw. Quellenabschnitte wurden inhaltlich ausgewertet; die Blob-SHAs identifizieren die gelesenen Dateiversionen (kein gemeinsamer Commit-SHA ermittelt):

| Datei unter `docs/fernziel/` | Blob-SHA | Abschnitt |
|---|---|---|
| `AUFTRAG_R3_POLYCHROM_OBEN.md` | `ebdfa5c4b8ca179c4b8b973c6fa75f9aae7041f1` | vollständig |
| `R3_K3_GEGENLESE_CHATGPT.md` | `b0d6222fe792e6fa8c8dfbb0c228b2666fc51cf5` | Wortmodell/Definitionen |
| `FERNZIEL.md` | `8f7d13424da6f61ca4fd651e1e3eda42a348dc80` | Zeile „Polychromatische Zahl“ |
| `R3R4_RECHNUNG.md` | `427fa6c94c98d7412b2d79280050754866ae7843` | §A1 |
| `R3_GRUPPEN_AUSSCHLUSS.md` | `95061fcd07d6f9ebb475a6e14f821f586d981270` | vollständig |

Die Teilabschnitte wurden vor der inhaltlichen Auswertung herausgefiltert. Keine Literaturrecherche, keine erneute SAT-/DRAT-Prüfung, keine Repo-Änderung. Die folgenden Resultate sind eigenständige mathematische Beweise, noch nicht extern gegengelesen oder formalisiert.

## 1. Modell und vollständige Liste der verwendeten Familien

**Beweis/Definition.** Setze `Q={0,1,…,q−1}`, `L=Q\{0}`, `ε=leeres Wort`. Eine zulässige Wortfärbung `χ:L*→[M]` enthält in jeder Familie

\[
F(\alpha,\beta,\gamma)=\{\alpha x\beta y\gamma:x,y\in L\cup\{\varepsilon\}\}
\]

alle `M` Farben. Nach K3 ist das Maximum solcher `M` gleich `p(q)`. Bezeichne mit `D(z)` das Wort, das durch Löschen der Nullen aus einem Vektor `z` entsteht. Zur bequemeren Zählung arbeiten wir auf `Q^n` mit der induzierten Färbung `c(z)=χ(D(z))`. Die folgenden beiden Familientypen sind die **gesamte** benutzte Lesart der Wortmodellbedingungen:

- **(F0)** `F(α,ε,γ)` für beliebige Wörter `α,γ`. Die Familie enthält genau `B=q²−q+1` verschiedene Wörter: das Grundwort, `q−1` Ein-Buchstaben-Einfügungen und `(q−1)²` Zwei-Buchstaben-Einfügungen an derselben Stelle.
- **(Fn)** Für jedes ganzzahlige `n≥2`, jedes `1≤i<j≤n` und jede Belegung `z∈Q^{[n]\{i,j}}` der festen Koordinaten, genau die Familie
  \[
  F\bigl(D(z_{<i}),\ D(z_{i<\cdot<j}),\ D(z_{>j})\bigr).
  \]
  Hier werden die beiden freien Einträge unabhängig durch `Q` geführt. Die Liste ist parametrisch vollständig: `C(n,2)q^{n−2}` Flächen mit Wiederholungen von Wortfamilien. Bei der Zählung werden die `q²` Flächenpunkte mit ihren eventuellen Mehrfachdarstellungen gezählt, nicht nur verschiedene Wörter.

Weitere Familien werden nicht vorausgesetzt. Insbesondere sind alle später verwendeten 3-Würfel und größeren Unterwürfel bloß Sammlungen von Familien (Fn): freie Koordinaten darin beliebig paarweise wählen, alle übrigen festlegen. Jede Zählung auf ihnen lässt sich mit obiger Indexliste reproduzieren.

Aus (F0) folgt sofort `M≤B`. Schreibe im Folgenden `d=q²−M` für den Flächenüberschuss und `e=B−M=d−q+1` für den Überschuss verschiedener Wörter in (F0).

## 2. Teilfrage 1: Ausschluss der trivialen Höchstzahl

### 2.1 Annahme der Gleichheit: Linieninjektivität

**Beweis.** Angenommen, `M=B`. Dann ist jede Familie (F0) auf ihren verschiedenen Wörtern bijektiv gefärbt. In jeder Koordinatenlinie von `Q^n` entstehen durch Löschen der Nullen genau die verschiedenen Wörter `α x γ` für `x∈L∪{ε}`. Sie bilden eine Teilmenge von `F(α,ε,γ)`. Folglich ist jede Koordinatenlinie injektiv gefärbt.

Das gilt für beliebiges `n`, ohne eine zusätzliche Hypothese an `χ`.

### 2.2 Kollisionszählung über alle Familien (Fn)

**Beweis.** Sei `ρ_c` der Anteil der Punkte mit Farbe `c` im `n`-Würfel. Dann `Σ_c ρ_c=1`, und `ρ_c<1`, da alle Farben in jeder Fläche vorkommen und `M>1`.

Für einen Punkt `z` und eine Richtung `i` sei `a_i^c(z)` die Zahl der von `z` verschiedenen Punkte der Farbe `c` auf der Koordinatenlinie in Richtung `i`. Setze `A_c(z)=Σ_i a_i^c(z)`. Nach §2.1 gilt `a_i^c∈{0,1}` und `A_c(z)=0`, wenn `z` selbst Farbe `c` hat. Alle Erwartungen über `z` sind uniform.

Jeder Punkt der Farbe `c` hat `n(q−1)` Nachbarn im Hamming-Abstand 1. Daher

\[
\mathbb E A_c=n(q-1)\rho_c,
\qquad
\mathbb E A_c^2\ge\frac{n^2(q-1)^2\rho_c^2}{1-\rho_c}.
\tag{1}
\]

Die zweite Ungleichung ist Cauchy–Schwarz auf den Punkten, die nicht Farbe `c` haben; auf den übrigen Punkten verschwindet `A_c`.

Für eine Fläche `P` sei `D_c(P)` die Zahl der ungeordneten Paare von Punkten der Farbe `c` in Hamming-Abstand 2, und `D(P)=Σ_c D_c(P)`. Ein solches Paar liegt in genau einer Koordinaten-2-Fläche und besitzt genau zwei gemeinsame Hamming-Nachbarn. Umgekehrt erzeugt ein Paar gleichfarbiger Nachbarn eines Punktes in verschiedenen Richtungen ein solches Paar. Deshalb exakt

\[
\begin{aligned}
\sum_P D_c(P)
 &=\frac12\sum_{z\in Q^n}\sum_{i<j}a_i^c(z)a_j^c(z),\\
\mathbb E_P D_c(P)
 &=\frac{q^2}{2n(n-1)}\bigl(\mathbb E A_c^2-\mathbb E A_c\bigr).
\end{aligned}
\tag{2}
\]

Hier ist `P` uniform in der parametrischen Liste (Fn); für die zweite Gleichung wurden `a_i²=a_i` und die Flächenzahl `C(n,2)q^{n−2}` eingesetzt. Es folgt aus (1), (2) und Cauchy–Schwarz über die Farben, dass

\[
\sum_c\frac{\rho_c^2}{1-\rho_c}\ge\frac{(\sum_c\rho_c)^2}{\sum_c(1-\rho_c)}=\frac1{M-1},
\]

\[
\begin{aligned}
\mathbb E_P D(P)
 &\ge\frac{q^2}{2(n-1)}\left(\frac{n(q-1)^2}{M-1}-(q-1)\right)\\
 &=\binom q2\frac{n-q}{n-1},\qquad M=q^2-q+1.
\end{aligned}
\tag{3}
\]

### 2.3 Fast alle Flächen müssen exakt extremal sein

**Beweis.** Bezeichne mit `r_c(P)≥1` die Farbvielfachheit auf den `q²` Punkten von `P`. Wegen Linieninjektivität sind alle gleichfarbigen Paare diagonal, also `D(P)=Σ_c C(r_c(P),2)`. Ferner `Σ_c(r_c−1)=d=q−1`. Daraus

\[
D(P)=\tfrac12\sum_c\bigl((r_c-1)^2+(r_c-1)\bigr)
\le\tfrac12\bigl((q-1)^2+q-1\bigr)=\binom q2.
\tag{4}
\]

Gleichheit gilt genau dann, wenn eine Farbe auf `q` Punkten erscheint und alle anderen Farben genau einmal. Nenne diese Fläche **gut** und ihre einzige mehrfach auftretende Farbe die **Schwerfarbe**. Die `q` Punkte der Schwerfarbe besetzen wegen Linieninjektivität jede Zeile und jede Spalte genau einmal.

Die ganzzahlige Differenz zwischen (4) und `D(P)` ist auf jeder nichtguten Fläche mindestens 1. Aus (3) folgt daher

\[
\Pr(P\text{ nicht gut})\le\binom q2\frac{q-1}{n-1}\xrightarrow[n\to\infty]{}0.
\tag{5}
\]

Für jedes feste `N≥3` kann nun ein `N`-dimensionaler Koordinatenunterwürfel gewählt werden, in dem **jede** 2-Fläche gut ist: Ziehe die `N` freien Koordinaten uniform und die äußeren festen Einträge uniform. Die erwartete Zahl nichtguter 2-Flächen darin ist genau `C(N,2)q^{N−2}` mal die linke Seite von (5), durch Symmetrie der gleichverteilten Auswahl. Sie ist für genügend großes `n` kleiner als 1; ein Unterwürfel ohne nichtgute Flächen existiert.

Explizit genügt `n≥N` mit

\[
n-1>\binom N2q^{N-2}\binom q2(q-1).
\tag{6}
\]

Es wurden keine Grenzwerte von Färbungen oder zusätzlichen Ramsey-Annahmen benötigt.

### 2.4 Dreidimensionaler Zwang

**Beweis.** Betrachte einen 3-dimensionalen Koordinatenwürfel, in dem alle `3q` Koordinaten-2-Flächen gut sind. Fixiere eine Farbe `c`. Für jede der drei Orientierungen `i` (Koordinate `i` fest, zwei andere frei) sei `s_i` die Zahl der parallelen Flächen mit Schwerfarbe `c`.

Die Gesamtzahl `T_c` ihrer Farbpunkte im 3-Würfel ist unabhängig von der Orientierung; jede der `q` parallelen Flächen enthält einen Punkt, bei Schwerfarbe `c` zusätzlich `q−1`. Also

\[
T_c=q+(q-1)s_1=q+(q-1)s_2=q+(q-1)s_3.
\]

Somit `s_1=s_2=s_3=s`. Die Vereinigung der `s` schweren Flächen in Orientierung 1 und der `s` schweren Flächen in Orientierung 2 enthält mindestens `2sq−s²` Farbpunkte: jede schwere Fläche enthält `q` solche Punkte, jede der `s²` Schnittlinien enthält höchstens einen, wegen Linieninjektivität. Folglich

\[
q+(q-1)s\ge2sq-s^2
\quad\Longrightarrow\quad(s-1)(q-s)\le0.
\tag{7}
\]

Da `0≤s≤q`, bleibt `s∈{0,1,q}`. Falls `s=1`, gibt es eine schwere Fläche in jeder Orientierung. Ihre drei Paar-Schnittlinien enthalten jeweils höchstens einen Farbpunkt. Die Vereinigung enthält daher mindestens `3q−3` Farbpunkte. Andererseits ist `T_c=2q−1`. Für `q≥3` ist `3q−3>2q−1`, ein Widerspruch. Somit hat jede Farbe `s=0` oder `s=q`.

Da jede Fläche genau eine Schwerfarbe hat, gibt es im gesamten 3-Würfel **genau eine** Schwerfarbe, gemeinsam für alle Flächen. Der Schritt `s=1` ist für `q=2` ausdrücklich nicht ausgeschlossen; der bekannte Binärfall bleibt unangetastet.

### 2.5 Weitergabe und Kugelpackung: Widerspruch

**Beweis.** Wähle in §2.3 `N=q+2`. In dem dort gewonnenen vollständig guten Unterwürfel haben je zwei 2-Flächen, die in einem 3-Würfel liegen, nach §2.4 dieselbe Schwerfarbe.

Der so definierte Nachbarschaftsgraph der 2-Flächen ist zusammenhängend: Bei festem freien Koordinatenpaar kann jede weitere feste Koordinate einzeln geändert werden, jeweils innerhalb eines 3-Würfels. Nach Normalisierung aller festen Werte auf null kann das freie Paar über Paare mit einer gemeinsamen Koordinate gewechselt werden, ebenfalls innerhalb eines 3-Würfels. Somit besitzen **sämtliche** 2-Flächen des `N`-Würfels eine gemeinsame Schwerfarbe `c_*`.

Wähle eine beliebige andere Farbe `c≠c_*`. Ihre Punktmenge `C` trifft jede 2-Fläche genau einmal. Durch Partition nach den festen Koordinaten einer Orientierung folgt `|C|=q^{N−2}`. Zwei verschiedene Punkte aus `C` haben Hamming-Abstand mindestens 3: Abstand 1 oder 2 würde sie in dieselbe 2-Fläche bringen. Die Hamming-Kugeln vom Radius 1 um `C` sind deshalb disjunkt; jede enthält `1+N(q−1)` Punkte. Somit

\[
q^{N-2}(1+N(q-1))\le q^N
\quad\Longrightarrow\quad N\le q+1.
\]

Das widerspricht `N=q+2`. Die Annahme `M=q²−q+1` ist widerlegt. Mit der Ganzzahligkeit folgt

\[
\boxed{p(q)\le q^2-q\quad(q\ge3).}\qquad\square
\]

**Beweis (endliche Reichweite).** Tatsächlich genügt bereits das abgeschnittene Modell `M_k(q)` mit `k=n+1` für jedes `n`, das (6) bei `N=q+2` erfüllt. Alle in (F0) zum Linienargument benötigten Familien haben Grundwortlänge höchstens `n−1`; für eine Linie mit sämtlichen `n−1` festen Einträgen ungleich null kann die zugehörige Familie bis Länge `n+1` reichen. Daher wird `k=n+1` gewählt. Die (Fn)-Familien selbst liegen alle in Wortlänge `≤n`. Damit ist `M_{n+1}(q)≤q²−q` unter (6) bewiesen. Diese riesige explizite Schwelle wird nicht als praktisch oder optimal beansprucht und macht keine neue Aussage über die kleinen offenen SAT-Instanzen in §A1.

## 3. Wo der Beweis für `q²−3q` bricht

**Beweis (Diagnose der Voraussetzungen).** Sobald `d>q−1`, hat (F0) einen positiven Überschuss `e=d−q+1`. Die Injektivität der Linien in §2.1 folgt nicht mehr. Selbst bei zusätzlich angenommener Linieninjektivität wäre in (4) die Gesamtzahl `d` der überschüssigen Vorkommen größer; die Schranke durch `C(q,2)` und der Gleichheitszwang aus (3) würden nicht mehr aufeinanderfallen. Daher sind (5) und insbesondere der Dreidimensionalitätszwang (7) für diesen Bereich nicht gerechtfertigt.

Beispielsweise wäre bei `d=3q` in einer einzelnen Fläche eine Verteilung mit etwa drei Farben auf je `q` Punkten und weiteren Wiederholungen durchaus mit dem lokalen Überschuss vereinbar; daraus wird keine global zulässige Färbung behauptet. Das Argument aus §2 nutzt wesentlich, dass genau *eine* Schwerfarbe existiert und alle anderen Farben genau einmal auftreten.

**Offen:** Es fehlt ein Ausschluss der mehrfachen bzw. variablen Schwerfarben in überlappenden Flächen oder eine andere Abschätzung, die den Überschuss von `q−1` auf mindestens `3q` hebt. Eine solche Aussage folgt nicht aus dem oben bewiesenen Gleichheitsfall. Keine Extrapolation der SAT-Daten auf große `q`.

## 4. Teilfrage 2: notwendige Struktur nahe der Schwelle

### 4.1 Wörter der Länge höchstens zwei und benachbarte Einfügestellen

**Beweis.** Für jede Familie (F0) ist die Zahl der Wiederholungen auf *verschiedenen* Wörtern exakt `e=B−M`. Bezeichnet `m_c` die Zahl dieser Wörter mit Farbe `c`, so gilt

\[
\sum_c(m_c-1)=e,\qquad m_c\le e+1=q^2-q+2-M.
\tag{8}
\]

Insbesondere enthält `F(ε,ε,ε)` genau alle Wörter der Länge `≤2`. Bei `M≥q²−3q` können also höchstens `2q+2` dieser Wörter dieselbe Farbe tragen; höchstens `2q+1` Farben kommen dort mehrfach vor, und mindestens `M-(2q+1)` Farben kommen dort genau einmal vor. Dieselben Aussagen gelten für jede feste benachbarte Einfügestelle. Sie sind reine Haushaltsbedingungen, nicht allein ein Ausschluss.

### 4.2 Nichtbenachbarte Einfügestellen müssen hoch konzentrierte Kollisionen haben

**Beweis.** Nun keine Linieninjektivität annehmen. Verwende wieder genau (Fn) und die Notation aus §2.2. Es gilt `0≤a_i^c≤q−1` und `E A_c=n(q−1)ρ_c` wie vorher. Mit `Σ_i(a_i^c)^2≤(q−1)A_c` und Cauchy–Schwarz folgt aus der ersten Gleichung (2)

\[
\begin{aligned}
\mathbb E_P D_c(P)
 &=\frac{q^2}{2n(n-1)}\left(\mathbb E A_c^2-\mathbb E\sum_i(a_i^c)^2\right)\\
 &\ge\frac{q^2(q-1)^2}{2(n-1)}(n\rho_c^2-\rho_c).
\end{aligned}
\tag{9}
\]

Summieren und `Σρ_c²≥1/M` einsetzen:

\[
\mathbb E_P D(P)\ge\frac{q^2(q-1)^2}{2(n-1)}(n/M-1).
\tag{10}
\]

Sei `R(P)=max_c r_c(P)` die maximale Farbvielfachheit auf den Flächenpunkten. Auch ohne Linieninjektivität gilt

\[
D(P)\le\sum_c\binom{r_c(P)}2\le\frac{R(P)}2\sum_c(r_c(P)-1)=\frac{dR(P)}2.
\tag{11}
\]

Somit hat die mittlere maximale Farbvielfachheit im Grenzwert die Untergrenze `q²(q−1)²/(Md)`. Hier `d>0` bereits durch (F0).

Wichtig ist die Unterscheidung zwischen Flächenpunkten und verschiedenen Wörtern. Für eine uniform gewählte Fläche (Fn) beträgt die Wahrscheinlichkeit, dass das Mittelwort `β` leer ist,

\[
\frac{\sum_{h=1}^{n-1}(n-h)q^{-(h-1)}}{\binom n2}
\le\frac{2q}{(q-1)(n-1)}\to0.
\tag{12}
\]

Denn bei Abstand `h=j−i` müssen genau die `h−1` festen inneren Einträge null sein. Da `R(P)≤d+1` auf jeder Fläche, trägt diese verschwindende Teilmenge asymptotisch nichts zur Mittelwertuntergrenze bei.

Für `β≠ε` hat die Wortabbildung der `q²` Flächenpunkte **höchstens eine** Doppelrepräsentation insgesamt: Bei zwei eingefügten Buchstaben ist sie injektiv (feste Wortpositionen); bei null Einfügungen ist sie eindeutig; bei einer Einfügung kann nur `xβ=βy` für zwei einzelne Buchstaben `x,y` eine Gleichheit liefern. Der Buchstabenvergleich zeigt `x=y` und `β=x^k` für ein `k≥1`. Für festes nichtleeres `β` gibt es höchstens ein solches Paar. Die äußeren Wörter `α,γ` lassen sich wegkürzen. Also ist die größte Farbvielfachheit auf verschiedenen Wörtern mindestens `R(P)−1`.

Da `R(P)` ganzzahlig ist und durch (12) fast alle Flächen nichtleeres Mittelwort haben, folgt aus (10), (11) für mindestens eine Familie mit `β≠ε`

\[
\boxed{\max_c|F(\alpha,\beta,\gamma)\cap\chi^{-1}(c)|
\ge\left\lceil\frac{q^2(q-1)^2}{Md}\right\rceil-1.}
\tag{13}
\]

Formal: Wäre die rechte Seite in allen solchen Familien unterschritten, wäre `R(P)≤ceil(q²(q−1)²/(Md))−1` auf allen Flächen mit `β≠ε`, im Grenzwert strikt unter der Untergrenze. Widerspruch.

Bei `d≤3q` und `M≤q²` ist (13) mindestens `ceil((q−1)²/(3q))−1 = q/3−O(1)`. Bei allgemeinem `d=O(q)` ist sie `Ω(q)`. Dies ist ein neues Hindernis, das auf Familien mit nichtleerem Mittelwort beruht und nicht auf dem kurzen Modell allein.

### 4.3 Viele Farben müssen solche Konzentrationen besitzen

**Beweis.** Für jede Farbe `c` sei `B_c` die maximale Vielfachheit auf verschiedenen Wörtern einer Familie mit `β≠ε`. Das Maximum existiert als ganze Zahl zwischen 1 und `d+1`. Setze `K_c=B_c+1`. Auf den Flächen mit `β≠ε` gilt nach §4.2 `r_c≤K_c`, also `D_c(P)≤K_c(r_c(P)−1)/2`. Der Beitrag von `β=ε` geht gemäß (12) gegen null (für festes `q,M` sind alle Flächenvielfachheiten beschränkt).

Die mittlere Farbvielfachheit einer Farbe auf einer uniformen Fläche ist genau `q²ρ_c`, weil jeder Würfelpunkt in gleich vielen Flächen liegt. Wähle eine Teilfolge `n→∞`, auf der alle Farbdichten konvergieren, und bezeichne ihre Grenzwerte erneut mit `ρ_c`. Es gilt `ρ_c≥1/q²`, da jede Fläche jede Farbe trägt. Mit (9) folgt

\[
K_c(q^2\rho_c-1)\ge q^2(q-1)^2\rho_c^2\ge (q-1)^2/q^2.
\tag{14}
\]

Insbesondere ist `q²ρ_c−1>0` für jede Farbe. Die Summe dieser Überschüsse über alle Farben ist genau `d`. Damit

\[
\boxed{\sum_{c=1}^M\frac1{B_c+1}\le\frac{dq^2}{(q-1)^2}.}
\tag{15}
\]

Mindestens die Hälfte der Farben besitzt `q²ρ_c−1≤2d/M`, denn deren Durchschnitt ist `d/M`. Für jede dieser Farben folgt aus (14)

\[
B_c\ge\frac{M(q-1)^2}{2dq^2}-1.
\tag{16}
\]

Bei `M≥q²−3q` und `q>3` liefert das `B_c≥q/6−O(1)` für mindestens die Hälfte der Farben. Dabei dürfen die betreffenden Familien je Farbe verschieden sein; (16) behauptet weder gemeinsame Konzentration aller Farben in einer Familie noch eine Konzentration im Startwortmodell `F(ε,ε,ε)`.

**Folge (Beweis):** Eine Kandidatenbauart, deren Farbvielfachheit auf verschiedenen Wörtern *aller* Familien mit `β≠ε` uniform `o(q)` ist, kann `M=q²−O(q)` nicht erreichen. Ein bloßer Nachweis kleiner mittlerer Vielfachheit genügt dagegen nicht, da seltene große Vielfachheiten die Kollisionsbilanz tragen können.

**Offen:** Es ist nicht gezeigt, dass die Konzentrationen (13)–(16) mit den Budgets (8) bzw. mit Überlappungen verschiedener Familien unverträglich sind. Insbesondere ist eine lineare Vielfachheit an sich mit `d≤3q` vereinbar. Damit bleibt die genaue Zielschranke offen. Es wird kein Kandidatenbau behauptet.

## 5. Teilfrage 3 und Abbruch

Teilfrage 3 ist nach der Auftragsbedingung nicht auszuführen: Der geforderte Ausschluss in Teilfrage 1 wurde nicht erreicht. Die bestehende Gruppenfärbungsanalyse wird nicht erweitert.

**Beweis (Einordnung der erreichten Schranke):** Der aus dem Färbungsweg stammende Ausdruck `q²/p(q)−1` ist für `q≥3` mindestens `1/(q−1)`; das entspricht weiterhin asymptotischer Konstante 1 als Untergrenze *dieses Ausdrucks*, nicht einer unteren Schranke für `γ(q)`. Das verbessert den endlichen Ausschluss, entscheidet aber weder die erreichbare Konstante 3 noch die Konstante 2.

Ein Durchgang beendet. Beste erreichte allgemeine obere Schranke `q²−q`; Bruchstelle: Verlust von Linieninjektivität und Gleichheitszwang bei positivem Zusatzüberschuss. Keine weitere Recherche, kein weiterer Suchlauf, keine Repo-Änderung.

**Schlussurteil: Der Färbungsweg für die asymptotische R3-Konstante ist offen; der neue Ausschluss und die Konzentrationsbedingungen engen ihn ein, töten ihn aber nicht.**
