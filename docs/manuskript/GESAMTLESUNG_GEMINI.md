# Gesamtlesung R1-Manuskript durch Gemini (`docs/manuskript/GESAMTLESUNG_GEMINI.md`)

**Stand:** 07.12.2026. Auftrag [`AUFTRAG_R1_GESAMTLESUNG.md`](../fernziel/AUFTRAG_R1_GESAMTLESUNG.md); Gegenstand PDF am Stand von PR #228 (11 Seiten). Geminis Antworten unverändert, darunter je Schritt die Gegenlese von Claude.

## Schritt 1 (Zusammenfassung, Liste der Hauptaussagen)

Im Chat geliefert, hier nicht abgelegt. Gegenlese Claude: alle sieben Aussagen mit richtigen Schwellen und Seiten wiedergegeben (Satz C oben ab `q ≥ 3`, unten ab 81); kein Einwand.

## Schritt 2 (Abschnitte 2–4), Antwort Gemini

### Gesamtbefund zu den Abschnitten 2–4

Die mathematische Argumentation in den Abschnitten 2 bis 4 trägt. Ich habe **keine FATALEN** Fehler und **keine BEHEBBAREN** Beweislücken gefunden. Alle zentralen Ungleichungen, Summationen, exakten Brüche für $q \ge 81$ sowie die Grenzwertkonstante $c_*$ halten der Nachrechnung stand. Es bestehen ausschließlich **REDAKTIONELLE** Einwände (komprimierte Zwischenschritte, fehlende Indizierung bei Multimengen/Summen, Symbolüberladungen).

---

### Protokoll der Nachrechnung

**Vollständig und exakt nachgerechnet:**

* **Abschnitt 2:** Marginalisierungsidentitäten für $\delta_{ij}$ und $e_i$, lokale Dominanz (1), Identität $H(r) = \sum_{s \neq r} \binom{a(r,s)}{3}$ (auch bei wiederholten Zeilen) sowie alle vier Budget-Ungleichungen in (2), einschließlich der punktweisen Fallunterscheidungen $(q+\delta)\min(\delta,b) \le (q+b)\delta$ und $(q+\delta)\mathbf{1}_{\delta > b} \le (1+q/b)\delta$ für $\delta \ge 0, b > 0$.
* **Abschnitt 3 (Lemma 1):** Punktanzahl $v = q^2+q+1$, Blockgrößen $q+1$, paarweise Überdeckung, $\rho(x)$ und $D$, Paritätsungleichung für $p \notin X$, Identität $\sum_{y \neq x}(\lambda(x,y)-1) = q(\rho(x)-q-1)$, Polynomungleichung $\mathbf{1}_{h\text{ odd}} \le 4\binom{h}{3} + 2h - h^2$ (exakte Faktorisierung $f(h)-1 = \frac{(h-1)(h-3)(2h-1)}{3} \ge 0$ für $h \ge 3$, Einzelprüfung für $h = 0,1,2$), Reduktion auf $o \le 4T + D$ (mit $\vert{}X\vert{} = q+2$ hebt sich der lineare Term exakt weg), $4T \ge q - 1/q - 2D$ sowie die Summation über $\sigma \neq r_j$ zu (3).
* **Abschnitt 4 (Theorem A – allgemeiner Teil):** Zweifache Cauchy-Schwarz-Anwendung auf $M_{ij} = \sqrt{w_{ij}}$, Faktor $1/6$ für ungeordnete Dreiecke, Hölder-Ungleichung mit Exponenten $(3/2, 3)$ und Konstante $2/6^{2/3} = (2/9)^{1/3}$ in (5); Dreieck-Injektion und $3H_l \le Sh$ in (6); beide AM-GM-Schritte für $u^{4/3}$ und $v^2$; Implikation $u^{4/3}+v^2 \ge 1 \implies u+v \ge 1$ für $u,v \ge 0$; Mittelung zu (7).
* **Abschnitt 4 (Theorem A – $q \ge 81$):** $d/q^2 \le 1/27$, $(1+2/q)(1+1/q) \le 6806/6561$, alle fünf Konstanten $A_0 = 131200/531441$, $s_0 = 2324/2187$, $r_0 = 6806/19683$, $p_0 = 17015/19683$, $t_0 = 17015/13122$, sowie die exakten gekürzten Brüche

$$\frac{2p_0^3 r_0}{729 A_0^3} = \frac{41 \cdot 83^4}{2^{19} \cdot 3^6 \cdot 5^3} = \frac{1945791161}{47775744000} < \left(\frac{9}{20}\right)^4,$$


$$\frac{s_0}{A_0}\left(\frac{1}{54} + \frac{t_0}{27}\right) = \frac{7 \cdot 83 \cdot 2947}{2^3 \cdot 3^6 \cdot 5^2 \cdot 41} = \frac{1712207}{5977800} < \left(\frac{54}{100}\right)^2$$



(durch Kreuzmultiplikation bzw. exakte Dezimaldifferenz bestätigt).
* **Abschnitt 4 (Theorem A – Grenzwert & Remark):** Alle fünf Grenzwerte ($1/4, 1, 1/3, 5/6, 5/4$), Vorfaktoren $2000/729$ und $5/3$, numerischer Wert $c_* \approx 0{,}3878997 \approx 0{,}3879$ (gerundet auf 4 Stellen) sowie die Äquivalenz der wurzelfreien rationalen Formulierung zu (4).

**Nicht exakt nachgerechnet:**

* Die Zahlenangaben im kurzen Verweis auf die ältere Schwellen-Version $q \ge 101$ im Remark auf S. 4 ($g < 53/100$; lediglich $d/q^2 \le 1/30$ exakt geprüft, da $9 \cdot 101 = 909 > 900$).



---

### Einwände im Detail

1. **Abschnitt 3, Beweis von Lemma 1, S. 3 – Schwere: REDAKTIONELL (unklar).**
In Abschnitt 1 werden wiederholte Zeilen ausdrücklich zugelassen, und Abschnitt 2 arbeitet sauber mit Zeilenindizes. Im Beweis von Lemma 1 werden die Blöcke jedoch ohne Indizierung als Mengen behandelt ("take the blocks of the rows with $s_j = \sigma$", "$o = \#\{B : h_B \text{ odd}\}$", "$T = \sum_B \binom{h_B}{3}$"). Bei identischen Zeilen entstehen mehrfache identische Punktmengen; die Argumentation ist nur für die **indizierte Blockfamilie (Multimenge)** gültig. Das sollte explizit formuliert werden.
2. **Abschnitt 3, Beweis von Lemma 1, S. 3 – Schwere: REDAKTIONELL (unklar).**
Der Übergang zur Ungleichung $q^2 - 1 \le qo + qD$ lässt zwei kurze, aber notwendige Zwischenbegründungen weg:
* Für einen ungeraden Block folgt $\vert{}B \setminus X\vert{} \le q$ daraus, dass $h_B \ge 1$ ist und $\vert{}B\vert{} = q+1$.
* Die Summation liefert zunächst $\sum_{x \in X} \sum_{p \notin X} (\lambda(p,x) - 1)$, nicht $\sum_{x \in X} \sum_{y \neq x} (\lambda(x,y) - 1)$. Dass man die Paare innerhalb von $X$ hinzuaddieren darf, beruht auf $\lambda(x,y) \ge 1$ für alle $y \neq x$.


3. **Abschnitt 3, Beweis von Lemma 1, S. 3 – Schwere: REDAKTIONELL (unklar).**
Im letzten Absatz des Beweises wird $T = \sum_{s: s_j = \sigma} \binom{a(r,s)}{3}$ lediglich mit "The added blocks meet $X$ twice" begründet. Entscheidend ist zusätzlich, dass wegen $\sigma \neq r_j$ jede solche Zeile $s$ von $r$ verschieden ist und mit $r$ in Spalte $j$ nicht übereinstimmt, sodass $\vert{}B_s \cap X\vert{}$ tatsächlich gleich $a(r,s)$ ist. Außerdem hängen $D$ und $T$ von $\sigma$ ab und werden dennoch ohne Index über $\sigma \neq r_j$ summiert ("$\sum_{\sigma \neq r_j} D \le S$").
4. **Abschnitt 4, Aussage von Theorem A, S. 3 – Schwere: REDAKTIONELL (Geschmack/Konsistenz).**
Theorem A formuliert die endliche Schranke als $9(N-q^3)^2 > q^3$, während der Abstract $N - q^3 > q^{3/2}/3$ zitiert. Wegen $N \ge q^3$ ist beides äquivalent; da diese Äquivalenz in Abschnitt 5 für Corollary B explizit angemerkt wird, sollte sie auch bei Theorem A direkt ausgesprochen werden.
5. **Abschnitt 4, Beweis von Theorem A (Truncation), S. 3 – Schwere: REDAKTIONELL (unklar/knapp).**
In der Herleitung von (5) werden die Hölder-Exponenten ($3/2$ und $3$) nicht genannt, und der Randfall $R = 0$ (für den die Aussage trivial ist) wird stillschweigend mitgenommen. Eine explizite Nennung der Exponenten spart dem Leser die Rückwärtsrechnung.
6. **Abschnitt 4, Beweis von Theorem A (Limit bound), S. 4 – Schwere: REDAKTIONELL (unklar/knapp).**
Der Schritt von $a^4 = (2000/729)x^4 + o(1)$ und $g^2 = (5/3)x^2 + o(1)$ zu $1 \le ((2000/729)^{1/4} + \sqrt{5/3})x + o(1)$ nutzt implizit $\vert{}u-v\vert{}^p \le \vert{}u^p - v^p\vert{}$ (für $u,v \ge 0, p \ge 1$) bzw. die bereits bekannte positive untere Schranke $x > 1/3$ für $q \ge 81$. Für einen Zeitschriftenbeweis wäre es sauberer, entweder direkt auf eine konvergente Teilfolge $x \to x_*$ überzugehen oder die gleichmäßige Stetigkeit von $t \mapsto t^{1/4}, t^{1/2}$ auf kompakten Intervallen $[0, M]$ anzugeben.
7. **Abschnitte 2 und 4, S. 2–4 – Schwere: REDAKTIONELL (Geschmack/Notation).**
Mehrfache Symbolüberladung auf engem Raum: $b$ bezeichnet in Abschnitt 2 erst ein Symbol aus $V$ ($\delta_{ij}(a,b)$) und wenige Zeilen später die reelle Trunkierungsschwelle $b > 0$; $a$ bezeichnet erst ein Symbol aus $V$, dann die Übereinstimmungszahl $a(r,s)$ und in Abschnitt 4 die Mittelungskonstante in (7); $t_0$ in Abschnitt 4 kollidiert optisch mit der Stärke $t$ (und später in Abschnitt 6 mit $t = \sqrt{q}$).



Ich warte auf dein OK für Schritt 3.
### Gegenlese Claude (Schritt 2)

Kein FATAL, kein BEHEBBAR. Geminis exakte Faktorisierungen geprüft (`41·83⁴ = 1945791161`, `2¹⁹·3⁶·5³ = 47775744000`). Alle sieben Einwände sind redaktionell und werden angenommen; Umsetzung gesammelt nach Schritt 5:

| Nr. | Umsetzung |
|---|---|
| 1 | Blöcke als indizierte Familie (Multimenge) benennen |
| 2 | zwei Zwischenschritte ergänzen (`|B∖X| ≤ q` bei ungeradem Block; Paare in `X` dürfen dazu, da `λ ≥ 1`) |
| 3 | `D_σ`, `T_σ` indizieren; `s ≠ r` und `|B_s ∩ X| = a(r,s)` wegen `σ ≠ r_j` ausschreiben |
| 4 | Äquivalenz `9(N−q³)² > q³ ⇔ N − q³ > q^{3/2}/3` bei Satz A nennen |
| 5 | Hölder-Exponenten `(3/2, 3)` und Fall `R = 0` nennen |
| 6 | Grenzwertschritt: Subadditivität von `t ↦ t^{1/4}`, `t^{1/2}` ein Satz |
| 7 | Schwellwert `b` → `β`, Konstante `t₀` → `η₀`; Lean-Namen bleiben (Hinweis in §9 nicht nötig, da nur Prosa) |

## Schritt 3 (Abschnitte 5–6), Antwort Gemini

### Gesamtbefund zu den Abschnitten 5–6

* **Abschnitt 5 (Corollary B):** Der Beweis trägt vollständig; ich habe keine FATALEN oder BEHEBBAREN Mängel gefunden (nur eine geringfügige redaktionelle Überladung von $k$).
* **Abschnitt 6 (Theorem C und Scope):** Der analytische Kern des Beweises für $t \ge 1000$ trägt, und die untere Schranke überträgt sich lückenlos auf das Modell $\mathcal{M}(q,d)$. Ich habe **keine FATALEN** Fehler im asymptotischen Hauptargument gefunden, wohl aber **vier BEHEBBARE** Mängel: einen unnötig riesigen, im Manuskript nicht selbständig geführten Computerbereich ($q \le 10^6+1$), eine unvollständige/fehlerhafte Spezifikation von $L_0$ und $L_2$ für $q \le 129$, unbelegte Exaktheitsbehauptungen zu drei weiteren Relaxierungen sowie eine unpräzise Darstellung der notwendigen Bedingungen im Absatz "Scope".



**Antwort auf die beiden Leitfragen:**

1. **Ist das Modell $\mathcal{M}(q,d)$ sauber definiert?** Im Wesentlichen ja. Da alle Einträge der Zeilenprofile $(e_i, \delta_{ij}, m_J)$ ganzzahlig in $\{0,\dots,d\}$ liegen und die Indexmenge endlich ist, ist der Zustandsraum endlich; Wahrscheinlichkeitsverteilungen, Träger und Erwartungswerte sind ohne maßtheoretische Zusätze wohldefiniert. Alle verwendeten Größen ($S, H, R, P_b, h_b$) hängen nur vom Profil ab. Die Nichtleerheit für großes $d$ (und damit die Wohldefiniertheit von $d_{\mathcal{M}}(q)$) ergibt sich erst im Beweis durch Einbettung echter Covering Arrays und sollte kurz vorab vermerkt werden.


2. **Folgt aus dem Beweis wirklich nur eine Aussage über das Modell?** Ja. Die untere Schranke nutzt nur lokale Dominanz, Kopplung und die Budgets bei $b = 2q/3$, gilt also identisch für $d_{\mathcal{M}}(q)$ und $\Delta_q$ (wegen $d_{\mathcal{M}}(q) \le \Delta_q$). Die obere Schranke konstruiert eine gebrochene Wortverteilung (mit mehr als $N$ Wörtern positiven Gewichts), deren induzierte Profilverteilung in $\mathcal{M}(q,d)$ liegt; sie liefert keine Obergrenze für $\Delta_q$, sondern ausschließlich eine Barriere für Beweismethoden innerhalb der Axiome von $\mathcal{M}(q,d)$. Das wird im Absatz "Scope" korrekt abgegrenzt.



---

### Protokoll der Nachrechnung

**Vollständig und exakt nachgerechnet:**

* **Abschnitt 5 (Corollary B):** Faserzerlegung über $q^{t-3}$ Belegungen auf $t-3$ fixierten Spalten, verbleibende Spaltenzahl $(q+t-1)-(t-3) = q+2$, Summation über disjunkte Fasern zu $\Delta(t,k,q) > \frac{1}{3} q^{t-3/2}$, Äquivalenz zu $q^{2t-3} < 9(N-q^t)^2$.
* **Abschnitt 6 (Übertragung von Theorem A auf $\mathcal{M}(q,d)$):** Überprüfung, dass (5), (6), AM-GM und die Mittelung zu (7) punktweise nur lokale Dominanz, Kopplung und die vier Budgets bei $b = 2q/3$ benötigen.
* **Abschnitt 6 (Zellmassen und Budgets des Einblock-Zeugen):** Exakte Berechnung aller 1-, 2- und 3-Spalten-Zellmassen ($q^2+m$ für Einzelspalten, $q+m$ für konstante Paare, $q$ für ungleiche Paare, $1+m$ für konstante Tripel, $1$ für nichtkonstante Tripel beider Typen), Verifikation von $e_i = m$, $\delta_{ij} = m\mathbf{1}_{r_i=r_j}$, $m_J = m\mathbf{1}_{r\vert{}_J \text{ constant}}$, lokale Dominanz sowie alle vier Erwartungswert-Budgets für jedes $b > 0$ (einschließlich der Notwendigkeit ganzzahliger $m_J$ für $1 + m_J \le 2m_J$ bei $\mathbb{E}R$).
* **Abschnitt 6 (Intervallschranken und Steigungen für $t \ge 1000$):** Alle Grenzen für $(L_i - j)/t$, sämtliche Boxen für $(a_i, c_i)$, die exakten Umformungen von $U$ und $V$, die Boxen $0{,}99 < U < 1{,}01$ und $3{,}98 < V < 4{,}02$, alle Steigungsschranken ($s_{01} \le 10/3 < 4$, $s_{02} \ge 3399/287 > 11$, $116/17 < s_{0*} < 134/13$), sowie der algebraische Nachweis über die baryzentrischen Koordinaten ($\lambda_1, \lambda_2 > 0$ und $(\lambda_1+\lambda_2)(a_1-a_0) < U-a_0 < a_1-a_0 \implies \lambda_1+\lambda_2 < 1$), dass $(U,V)$ strikt im Dreieck liegt.
* **Abschnitt 6 (Kopplung für $t \ge 1000$):** $H \ge \frac{4t}{6}(0{,}74 t)^3 = \frac{50653}{187500} q^2 > q^2/4 > A$.
* **Abschnitt 6 (Stichproben für kleine $q$):**
* Anzahl der Ausnahmefälle $q \le 129$ ohne $q = 119$: exakt $63$.
* $q = 3$: exakte Lösung $L = (3,4,5)$, $(p_0, p_1, p_2) = (5/12, 5/24, 3/8)$ und Wortanzahl von Typ $L_0$: $3\binom{5}{3}(2)_2 = 60 > 48 = N$.
* $q = 5, 11, 65, 67$: Nachweis von $km/2 > A$ (also $L_0 = 0$ nach der wörtlichen Formulierung des Textes).
* $q = 81$: $k=83, m=36, L_0=4$, $H + S/2 = 1638$, $A = 131200/81$, Verhältnis $(H+S/2)/A = 66339/65600$.


* **Abschnitt 6 (Scope):** Wortanzahl $q\binom{k}{L_0}(q-1)_{k-L_0} > N$ für $t \ge 1000$; Schubfachbeweis für die erste notwendige Bedingung (konstante Vergleichszeilen); Gültigkeit der schnittweisen Kopplung für Covering Arrays aus Lemma 1; Größenordnung $\mathbb{E}(L)_4 = O(q^2)$ und 4-Spalten-Masse $O(1)$ im Einblock-Zeugen für großes $q$.

**Nicht nachgerechnet:**

* Die computergestützte Verifikation der positiven Mischwahrscheinlichkeiten, der Kopplungsungleichung und der Wortanzahl $> N$ für die übrigen ungeraden $q$ im Bereich $3 < q \le 10^6 + 1$ (nicht im Manuskript enthalten, verweist auf [11]).


* Die im Absatz "Scope" aus [11] zitierten drei weiteren Relaxierungen (weder definiert noch bewiesen im Manuskript).



---

### Einwände im Detail

1. **Abschnitt 6, Beweis von Theorem C, S. 5–6 – Schwere: BEHEBBAR (unklar / unvollständiger selbständiger Beweis).**
Der analytische Beweis von Theorem C deckt nur $t \ge 1000$ ($q \ge 10^6$) ab. Für alle rund $500{.}000$ kleineren ungeraden Ordnungen $q \le 10^6 + 1$ verlässt sich das Manuskript ausschließlich auf externe Programme in einem nicht archivierten GitHub-Repository [11]; zudem fehlen die konkreten Werte von $L_2$ und die Gewichte für die 63 Ausnahmefälle $q \le 129$ im Text. Die Schwelle $t = 1000$ ist unnötig hoch (selbst ohne Nutzung von $S/2$ gilt $\frac{2}{3}(0{,}75 - 3/t)^3 > 1/4$ bereits ab $t > 104$, mit $S/2$ noch deutlich früher). Für eine Zeitschriftenpublikation sollte der analytische Bereich so weit heruntergezogen werden, dass die verbleibende endliche Restliste vollständig im Manuskript oder einem begutachtbaren Anhang dokumentiert werden kann.
2. **Abschnitt 6, Beweis von Theorem C, S. 5–6 – Schwere: BEHEBBAR (falsch / unvollständige Spezifikation).**
Für die 63 ungeraden $q \le 129$ heißt es: "we take $L_0$ least with $m\binom{L_0}{3} + km/2 \ge A$, $L_1 = L_0 + 1$ and the least admissible $L_2$".
* Diese Vorschrift ist für alle ungeraden $q \le 67$ **falsch**, da bereits $km/2 \ge A$ gilt (z.B. $q=67$: $km/2 = 1138{,}5 > 1105{,}25 \approx A$), sodass das kleinste nichtnegative $L_0$ gleich $0$ wäre und die unmittelbar danach benötigte Voraussetzung $3 \le L_i \le k$ verletzt. Es muss ausdrücklich "$L_0 \ge 3$ least with ..." heißen.
* Der Begriff "admissible $L_2$" bleibt undefiniert (gemeint ist vermutlich $L_1 < L_2 \le k$ derart, dass die zugehörigen Mischwahrscheinlichkeiten strikt positiv sind).


3. **Abschnitt 6, Absatz "Scope", S. 6 – Schwere: BEHEBBAR (unklar / unbelegte Behauptungen).**
Der Absatz behauptet unter bloßem Verweis auf [11] exakte Größenordnungen für drei weitere, im Manuskript nicht definierte Relaxierungen ("admits fractional points with $d = O(q)$", "gives **exactly** order $q$", "gives **exactly** order $q^{3/2}$"). Unbewiesene und nicht einmal formulierte Aussagen mit Verweis auf ein nicht begutachtetes Repository entsprechen nicht dem Standard einer Fachzeitschrift. Sie sollten entweder präzise formuliert und mindestens skizziert oder gestrichen bzw. deutlich als unveröffentlichte Voruntersuchungen ohne Exaktheitsanspruch gekennzeichnet werden.
4. **Abschnitt 6, Absatz "Scope", S. 6–7 – Schwere: BEHEBBAR (unklar / unpräzise).**
Der Satz "the one-block witness violates two necessary conditions that use joint realization of comparison rows together with integral profiles" vermischt zwei verschiedene Ebenen:
* Zur ersten Bedingung (für eine Singleton-Spalte $j$ von $r$ müssen Vergleichszeilen, die mit $r$ nur in $j$ übereinstimmen, Kopien eines konstanten Wortes sein): Die Aussage stimmt zwar für jede ganzzahlige Realisierung der Einblock-Zellmassen (folgt durch Schubfachprinzip in der Faser $s_j = r_j$), wird aber weder begründet noch explizit zu einem Widerspruch mit dem Zeugen geführt.
* Zur zweiten Bedingung (schnittweise Kopplung $\sum_{s: s_j \neq r_j} \binom{a(r,s)}{3} + S(r)/2 \ge A$): Der Text schwächt selbst auf "can fail for profile-level witnesses" ab. Tatsächlich verletzt der Einblock-Zeuge als gewichtete Wortverteilung diese Ungleichung für großes $q$ **nicht** (die 4-Spalten-Zellmasse $M(J \cup \{j\}, (a,a,a,a))$ ist $O(1)$ gegenüber $m \asymp \sqrt{q}$, sodass das Herausnehmen der Zeilen mit $s_j = r_j$ den Wert von $H \ge 0{,}27 q^2$ nur um $O(q^{3/2})$ verändert). Sie scheitert erst bei einer gedachten integralen Realisierung, in der die $m$ zusätzlichen Tripel auf dem $L$-Block von denselben $m$ Vergleichszeilen stammen (oder bei anderen Profilzeugen). Das muss sauber auseinandergehalten werden.


5. **Abschnitt 6, Beweis von Theorem C, S. 6 – Schwere: REDAKTIONELL (unklar).**
Die Angabe "its least reserve is $66339/65600$ at $q = 81$" ist irreführend benannt. Bei $q = 81$ ist $H + S/2 = 1638$ und $A = 131200/81$, sodass $66339/65600$ das **Verhältnis** $(H+S/2)/A$ ist, nicht die Differenz $H + S/2 - A = 1478/81$ ("reserve" suggeriert eine Differenz). Das sollte explizit als Verhältnis $(H+S/2)/A$ bezeichnet werden.
6. **Abschnitt 6, Beweis von Theorem C, S. 6 – Schwere: REDAKTIONELL (unklar/knapp).**
Beim Schluss "As $a_0 < U < a_1 < a_2$, the point lies strictly inside the triangle" ist die geometrische Begründung für die dritte Kante $P_1 P_2$ komprimiert: Dass die Summe der beiden positiven baryzentrischen Gewichte $\lambda_1 + \lambda_2 < 1$ bleibt, folgt aus $(\lambda_1 + \lambda_2)(a_1 - a_0) < \lambda_1(a_1 - a_0) + \lambda_2(a_2 - a_0) = U - a_0 < a_1 - a_0$. Ein halber Satz dazu würde das Argument unmittelbar nachvollziehbar machen.
7. **Abschnitt 6, Definition von $\mathcal{M}(q,d)$, S. 5 – Schwere: REDAKTIONELL (Geschmack/Vollständigkeit).**
Die Definition von $d_{\mathcal{M}}(q)$ setzt stillschweigend voraus, dass $\mathcal{M}(q,d)$ für mindestens ein $d \ge 0$ nichtleer ist. Ein kurzer Hinweis, dass jedes Covering Array eine zulässige Verteilung liefert (also $d_{\mathcal{M}}(q) \le \Delta_q < \infty$), gehört direkt zur Definition, nicht erst in den Beweis.
8. **Abschnitt 5, S. 5, und Abschnitt 6, S. 5 – Schwere: REDAKTIONELL (Geschmack/Notation).**
* Im Beweis von Corollary B (S. 5) wird der feste Parameter $k \ge q+t-1$ durch "Delete columns until $k = q+t-1$" umdefiniert; besser wäre "restrict to $q+t-1$ columns".
* In Abschnitt 6 (S. 5) wird $t = \sqrt{q}$ unmittelbar nach Abschnitt 5 verwendet, wo $t$ die Stärke bezeichnet; ebenso kollidiert $m = \lceil 4t \rceil$ optisch mit dem Tripel-Überschuss $m_J$ im selben Beweis.





Ich warte auf dein OK für Schritt 4.
### Gegenlese Claude (Schritt 3)

Nachgeprüft: `q = 81`: `H + S/2 = 144 + 1494 = 1638`, `A = 131200/81` (stimmt). Zu Nr. 4 bestätigt die eigene Gegenlese von Astra E: Der Einblock-Zeuge **besteht** die schnittweise Kopplung (`≥ (9/32 − o(1))q²`) und scheitert nur am Reinheitslemma; der Manuskripttext behauptet zu viel.

| Nr. | Urteil | Umsetzung |
|---|---|---|
| 1 Rechnerbereich `q ≤ 10⁶+1` zu groß | angenommen (Gewicht: hoch für Gutachter) | Vorschlag: analytischen Teil auf `t ≥ 100` (`q ≥ 10⁴`) senken; dann deckt die schon im Repo liegende CSV (`q ≤ 10001`) den Rest; 63 freie Tripel als Anhangstabelle; Archiv auf Zenodo. Abschätzung Claude: Boxen gehen bei `t = 100` durch, Kopplung braucht dort `S/2` (`(2/3)(0,72)³ ≈ 0,249 < 1/4`). Eigener Auftrag |
| 2 `L₀` „least“ falsch für `q ≤ 67`, „admissible“ undefiniert | angenommen (Fehler im von mir eingefügten Satz) | „lexikographisch kleinstes Tripel `3 ≤ L₀ < L₁ < L₂ ≤ k` mit positiven Gewichten und Kopplung auf jedem Typ; in allen 63 Fällen `L₁ = L₀ + 1`“ |
| 3 drei Relaxationen mit „exactly“ ohne Beweis | angenommen | als Voruntersuchung (Belegart C) kennzeichnen, „exactly“ streichen |
| 4 Zeuge verletzt die schnittweise Kopplung nicht | angenommen | Text: Zeuge verletzt die Reinheitsbedingung (mit kurzem Schubfachargument); die schnittweise Kopplung erfüllt er, sie schließt andere Profilzeugen aus |
| 5 „reserve“ ist ein Verhältnis | angenommen | „least ratio `(H+S/2)/A`“ |
| 6 baryzentrische Begründung knapp | angenommen | Halbsatz `(λ₁+λ₂)(a₁−a₀) < U − a₀ < a₁ − a₀` |
| 7 Nichtleerheit von `𝓜` | angenommen | Satz an die Definition: jedes CA liefert eine zulässige Verteilung |
| 8 Notation `k`, `t`, `m` | angenommen | „restrict to `q+t−1` columns“; `t = √q` → `τ`, `m` → `μ` in §6 |
