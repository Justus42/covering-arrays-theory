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

## Schritt 4 (Abschnitte 7–8), Antwort Gemini

### Gesamtbefund zu den Abschnitten 7–8

Ich habe **keine FATALEN** Fehler gefunden. Der mathematische Kern von Lemma 2, Theorem D, der Bemerkung zu $q = 7$, der Fusionskonstruktion (9) sowie der Reed–Solomon-Kern-Schranken U5 und U5' ist inhaltlich korrekt. Es liegen jedoch **drei BEHEBBARE** Mängel vor (ungeprüfte Originalvoraussetzungen von Füredis Satz [3] für alle $q \ge 3$, die unbewiesene Behauptung zur Baer-Konstruktion aus [11] sowie die zu stark komprimierte Beweisskizze von U5/U5') und **vier REDAKTIONELLE** Einwände.

**Antwort auf die beiden Leitfragen:**

1. **Lässt Satz D eine beliebige (nicht desarguessche) projektive Ebene zu?** Ja. Weder Lemma 2 noch Theorem D nutzen Koordinaten, Körperstruktur oder den Satz von Desargues; verwendet werden ausschließlich die Inzidenzaxiome einer projektiven Ebene ungerader Ordnung $q \ge 3$ (Punkt-/Geradenzahlen, eindeutige Verbindungsgerade, Geradenpartition durch Außenpunkte). Dass die über Füredis Satz gewonnene Ebene nicht desarguessch sein muss und die BBFT-Schranke [7] daher im Allgemeinen (etwa für $q = 9$) nicht eingesetzt werden darf, wird auf S. 8 korrekt abgegrenzt.


2. **Ist die Bemerkung zu $q = 7$ korrekt begründet?** Strukturell und rechnerisch ja: Da jede projektive Ebene der Ordnung $7$ nach Hall [4, 5] isomorph zu $PG(2,7)$ ist, gilt für die im Beweis von Theorem D konstruierte Ebene tatsächlich die desarguessche Geometrie. Mit $o \ge 12$ liefert $o \le 4T(X)$ sofort $T(X) \ge 3$, und die Rechnung $d \ge \min\{14, \lceil 294 \cdot 3 / 53 \rceil\} = \min\{14, 17\} = 14$, also $CAN(3,9,7) \ge 357$, ist exakt. Zwei kleine Einschränkungen: (i) Den exakten Wortlaut von [7, Theorem 6] habe ich nicht im Original geprüft; ich habe jedoch unabhängig über Segres Satz nachgerechnet, dass jede $9$-elementige Punktmenge in $PG(2,7)$ tatsächlich $T(X) \ge 3$ erfüllt (das Ergebnis $\Delta_7 \ge 14$ stimmt also sicher). (ii) Die benutzte Ungleichung $o \le 4T(X)$ steht bisher nur im Beweis, nicht in der Aussage von Lemma 2.



---

### Protokoll der Nachrechnung

**Vollständig und exakt nachgerechnet:**

* **Abschnitt 7 (Lemma 2):** Außenpunktzahl $q^2-1$, Paritätszählung $qo \ge q^2-1 \implies o \ge q$, Inzidenz- und Paaridentitäten, $a_1 = \sum_{i \ge 3} i(i-2)a_i$, Ungleichung $i(i-2) + \mathbf{1}_{i\text{ odd}} \le 4\binom{i}{3}$ für alle $i \ge 3$ (Differenz $\frac{i(i-2)(2i-5)}{3} - \mathbf{1}_{i\text{ odd}} \ge 0$, Gleichheit bei $i=3$), Herleitung von $o \le 4T(X)$ und $T(X) \ge \lceil q/4 \rceil$ in beliebigen projektiven Ebenen ungerader Ordnung $q \ge 3$.
* **Abschnitt 7 (Theorem D):** Existenz eines Symbolschnitts mit $q^2$ oder $q^2+1$ Zeilen bei $d < 2q$; Paarzählung im Fall $q^2+q+1$ Blöcke; Erhalt aller $q+1$ Spaltenblöcke $C_i$ (eindeutige Deckung von $\{\infty, (i,a)\}$); $OA(q^2;2,q+1,q)$-Eigenschaft von $E$; Bijektion zwischen kollinearen Tripeln in $X_r$ und von $E$ überdeckten Tripelzellen (gültig für alle $Q+d$ Zeilen außerhalb $E$, einschließlich einer eventuellen Überschusszeile mit $r_j = \sigma$); $B > L$ für $q \ge 3$; $BQ \le (Q+d)(B-L)$; Herleitung $\left\lceil \frac{3q^2}{2(q+1)} \right\rceil = \frac{3q-1}{2}$ für ungerade $q \ge 3$. Zusätzlich direkte Verifikation ohne Füredi für $q = 3$, dass jedes $CA(10;2,4,3)$ ein $OA(9;2,4,3)$ enthält.
* **Abschnitt 7 (Remark $q = 7$):** $Q = 294$, $B = 56$, $\lceil 882/53 \rceil = 17$, $\min\{14,17\} = 14$, $7^3 + 14 = 357$; unabhängiger Nachweis von $T(X) \ge 3$ für jede $9$-Menge in $PG(2,7)$ über Segres Satz.
* **Abschnitt 7 (Tabelle 1):** Alle $15$ Einträge der Spalte S1 exakt nachgerechnet (alle stimmen); Bruck–Ryser-Bedingung für ungerade $q$ und alle $15$ Zeilen der Spalte S2 geprüft (nur $q = 21$ ausgeschlossen, $2q = 42$); Anzahl ungerader Ordnungen von $7$ bis $101$ ($= 48$); Spalte S5 exakt nachgerechnet für $q = 7$ ($d = 3$ ausgeschlossen bei $b = 5$ mit $a + g \approx 0{,}898 < 1$, $d = 4$ nicht ausschließbar, also S5 $= 4$).
* **Abschnitt 8 (Fusionskonstruktion):** Interpolationseigenschaft über $\mathbb{F}_{2^h}$ in allen vier Spaltenkonstellationen (insbesondere $x^2 - y^2 = (x-y)^2 \neq 0$ in Charakteristik $2$), Spaltenzahl $Q+1 = q+2$, Symbolzahl $Q-1 = q$, Überschuss $3q^2+3q$ sowie elementarer Nachweis von $3q^2+3q-1$ (Löschbarkeit beider konstanter Zeilen $P \equiv 0, 1$, da $(*,*,*)$ $8$-fach überdeckt wird). Numerische Prüfung von $q^{5/2} - q^{3/2}$ bei $q = 9$ ($216$) und $q = 25$ ($3000$).
* **Abschnitt 8 (U5 und U5'):** Exakte Berechnung von Grad $\frac{q^3-q}{2}$ und sämtlichen Eigenwerten des Cayley-Graphen ($\frac{q^3-q}{2}, \frac{q(q-1)}{2}, 0, -q$) über duale Konik-Sekanten; Spektralschranke $2E \ge \frac{q^3(q-1)^2}{2}$; Faserschranke $2e(F) \le r(r+1) \le q h(F)$ und $d \ge \frac{q(q-1)^2}{q+1}$ (U5). Für U5': Faserbudgets $m_v \le r$ und $\sum (c_v - 1)_+ \le b = n - q^2 + r$, Summen $\sum r_\sigma = \sum b_\sigma = d$, $r+b \le 2d/q$, $2E_\sigma \ge (1/2-o(1))q^4$, Polynomgrad $L \sim 6^{1/3}q^{2/3} < q$, Projektivnullstellenschranke $Lq + q + 1$, $\sum_v M_v \le (3/2+o(1))q^2 L$, $2E_\sigma \le b \sum_v M_v \le (3+o(1))dqL$ und Endkonstante $6^{-4/3}$.

**Nicht nachgerechnet / nicht geprüft:**

* Originaltexte von Füredi [3], Hall [4, 5], CKRS [2] (inkl. `ca-tools`-Tabelle) und BBFT [7, Theorem 6].
* Spalte S5 in Tabelle 1 für die übrigen $14$ Ordnungen $9 \le q \le 101$ (nur für $q = 7$ exakt und bei $q = 81, 101$ auf Plausibilität gegenüber Theorem A und $c_* q^{3/2}$ geprüft).



---

### Einwände im Detail

1. **Abschnitt 7, Beweis von Theorem D, S. 7 – Schwere: BEHEBBAR (unklar / ungeprüfte externe Voraussetzung).**
Der Fall einer $(q^2+1)$-zeiligen Faser ohne doppelte Blöcke stützt sich zentral auf Füredis Satz [3], der laut Abschnitt 9 (S. 10) nicht im Original geprüft, sondern nur sekundär aus CKRS [2] übernommen wurde. Für die Aussage von Theorem D ("For every odd integer $q \ge 3$") muss am Original [3] verifiziert werden, ob die Schranke $q^2+q+2$ tatsächlich für **alle** $q \ge 3$ ohne Mindestordnung $q_0$ gilt (nicht geprüft).
2. **Abschnitt 8 (S. 9) sowie Abschnitt 1 (S. 2) – Schwere: BEHEBBAR (unklar / unbewiesene Behauptung).**
Die Obergrenze $\Delta_q \le q^{5/2} - q^{3/2}$ für Quadratprimzahlpotenzen $q = s^2$ wird lediglich mit einem Verweis auf "(LIN-2D in [11])" behauptet, ohne Konstruktion, Beweis oder publizierte Quelle. In einer Fachzeitschrift muss die Konstruktion entweder kurz im Text angegeben und bewiesen oder aus dem Ergebniskanon gestrichen werden.
3. **Abschnitt 8, Remark (A restriction on full Reed-Solomon cores), S. 9 – Schwere: BEHEBBAR (unklar / lückenhafte Beweisskizze).**
Die Ergebnisse U5 und U5' tragen inhaltlich, aber die 12-zeilige Skizze komprimiert zu viele nicht-triviale Schritte, um als vollständiger Beweis durchzugehen:
* Bei U5 fehlen die Herleitung der Cayley-Eigenwerte über die duale Konik (insbesondere warum $\lambda_{\min} = -q$), die genutzte Spektralungleichung für $E$ sowie die Begründung von $2E \le qH$ (nämlich $2e(F) \le r(r+1) \le q h(F)$ pro Faser).
* Bei U5' fehlen die Begründung, warum $d = O(q^{7/3})$ ohne Einschränkung angenommen werden darf, die Herleitung von $2E_\sigma \ge (1/2 - o(1))q^4$ aus der Spektralungleichung mit $n = q^2 + O(q^{4/3})$ sowie das Argument, dass die führende homogene Form wegen $d_F \le L = o(q) < q$ nicht identisch auf $\mathbb{F}_q^2$ verschwindet (was die Nullstellenschranke $Lq + q + 1$ erst absichert).
* Zudem sind die Symbole $r, b, n, H, J, L$ massiv mit Bedeutungen aus den Abschnitten 2–7 überladen. Entweder sollte dieser Teil als eigene Proposition sauber ausgearbeitet oder (falls er nur als Randbemerkung dienen soll) klarer und notationssauber begründet werden.


4. **Abschnitt 7, Lemma 2 und Remark (Order seven), S. 7–8 – Schwere: REDAKTIONELL (unklar).**
Der Remark zu $q = 7$ nutzt die Ungleichung $o \le 4T(X)$, die nur im Beweis, nicht aber in der Aussage von Lemma 2 formuliert ist. Sie sollte direkt in die Aussage von Lemma 2 aufgenommen werden. (Optional ließe sich $T(X) \ge 3$ für $PG(2,7)$ auch ohne [7, Theorem 6] in wenigen Zeilen direkt aus Segres Satz über $7$- und $8$-Bögen herleiten.)
5. **Abschnitt 7, Tabelle 1 und Begleittext, S. 8 – Schwere: REDAKTIONELL (Geschmack/Darstellung).**
Die Spaltenbezeichnungen `S1`, `S2`, `S5` sind interne Projektkürzel, und der Satz "The additional S3 and S4 inequalities in the full repository table are weaker at the displayed orders" verweist auf im Manuskript überhaupt nicht definierte Schranken. Die Spalten sollten mathematisch beschriftet werden (z. B. "Thm. D", "Bruck–Ryser", "Ineq. (7)") und der Verweis auf `S3`/`S4` gestrichen werden.
6. **Abschnitt 8, Fusionskonstruktion, S. 9 – Schwere: REDAKTIONELL (unklar/knapp).**
Bei "uses $x - y \neq 0$ or $x^2 - y^2 \neq 0$" sollte explizit vermerkt werden, dass $x^2 - y^2 = (x-y)^2 \neq 0$ genau die Charakteristik $2$ ausnutzt. Zudem lässt sich die Verbesserung von $3q^2+3q$ auf $3q^2+3q-1$ hier in einem Satz direkt zeigen (beide Zeilen $P \equiv 0$ und $P \equiv 1$ können gelöscht werden, weil $(*,*,*)$ nach der Fusion $8$-fach überdeckt ist), ohne allein auf [2, Lemma 3.1] zu verweisen.
7. **Abschnitt 8, Schlussabsatz, S. 9 – Schwere: REDAKTIONELL (Geschmack).**
Der Verweis "three further construction attempts recorded in [11] failed at the obstructions above" bezieht sich auf nicht dargestellte Fehlversuche in einem GitHub-Repository und sollte in einem Zeitschriftenmanuskript entfallen.



Ich warte auf dein OK für Schritt 5.
### Gegenlese Claude (Schritt 4)

Kein FATAL. Nachgeprüft: Fusionsverbesserung direkt: nach dem Verschmelzen von `0, 1` sind die Zeilen `P ≡ 0` und `P ≡ 1` überall `∗` und decken nur Zellen `(∗,∗,∗)`; diese haben je `2³ = 8` Urbilder (Index eins), also bleiben nach dem Streichen beider 6. Damit `3q² + 3q − 1` ohne CKRS Lemma 3.1. Geminis Segre-Argument für `T ≥ 3` bei `q = 7` nicht nachgeprüft; BBFT Thm. 6 bleibt die Quelle.

| Nr. | Urteil | Umsetzung |
|---|---|---|
| 1 Füredi für alle `q` | erledigt durch PR #230 (Thm. 2.1 ohne Einschränkung an `n`, Original gelesen); Gemini las den Stand davor | – |
| 2 `q^{5/2} − q^{3/2}` nur per Verweis | angenommen | Entscheidung am Ende: Bau kurz mit Beweis angeben oder als „recorded construction, not proved here“ herabstufen |
| 3 U5/U5′-Skizze zu knapp, Notation überladen | angenommen | Entscheidung am Ende (zusammen mit „U5 aufnehmen?“): als Proposition ausarbeiten oder auf eine Bemerkung ohne Beweisanspruch kürzen |
| 4 `o ≤ 4T(X)` in die Aussage von Lemma 2 | angenommen | Lemma-Aussage ergänzen |
| 5 Spalten S1/S2/S5, Verweis S3/S4 | angenommen | Spalten „Thm. D“, „Bruck–Ryser“, „Ineq. (7)“; S3/S4-Satz streichen |
| 6 Fusion: Charakteristik 2, direkte `−1` | angenommen | Halbsatz `x² − y² = (x−y)²`; direkte Begründung oben, CKRS als „as in“ |
| 7 „three further construction attempts“ | angenommen | Satz streichen |

## Schritt 5 (Gesamturteil), Antwort Gemini

### (a) Empfehlung: **Große Revision**

**Begründung:**
Der mathematische Kern des Manuskripts – Lemma 1, Theorem A und Corollary B – trägt vollständig; ich habe in den Abschnitten 2–8 **keine FATALEN** Fehler gefunden. Das Hauptresultat liefert eine nichttriviale, elementar bewiesene und für alle ungeraden $q \ge 81$ gültige superlineare Verschärfung der Bush-Schranke ohne Primzahlpotenz- oder Linearitätsannahme. Eine Annahme oder bloße kleine Revision scheidet jedoch wegen mehrerer **BEHEBBARER** Mängel in den Abschnitten 6–9 aus:

* Der Beweis von Theorem C lagert rund $500{.}000$ endliche Fälle ($q \le 10^6+1$) an ein externes, nicht archiviertes GitHub-Repository aus und enthält eine falsche bzw. unvollständige Spezifikation für $q \le 129$.
* Der Beweis von Theorem D beruft sich für alle ungeraden $q \ge 3$ zentral auf Füredis Satz [3], von dem Abschnitt 9 ausdrücklich einräumt, dass er nicht im Original geprüft wurde.
* Mehrere Behauptungen (drei weitere Relaxierungen in Abschnitt 6, die Obergrenze $q^{5/2}-q^{3/2}$ in Abschnitt 8) stehen ohne Beweis und ohne publizierte Quelle im Text; die Skizze zu U5/U5' in Abschnitt 8 lässt tragende Beweisschritte aus.
* Abschnitt 9 und das Literaturverzeichnis entsprechen in Ton, Prüfstand der zitierten Literatur und Archivierbarkeit nicht den Anforderungen einer Fachzeitschrift.



---

### (b) Neuheit und Relevanz aus Sicht des Fachs

**Neuheit:**

* **Inhaltlich stark, vorbehaltlich einer belastbaren Prioritätsprüfung:** Der Sprung von einer konstanten unteren Schranke ($\Delta_q \ge 12$, CKRS 2010) auf $\Delta_q = \Omega(q^{3/2})$ für alle ungeraden $q$ ist ein substanzieller Fortschritt. Die Beweismethode – ein rein kombinatorisches Paritäts- und Kopplungsargument in Symbolschnitten ohne Rückgriff auf projektive Ebenen oder Körperstruktur, kombiniert mit gewichteter Dreiecks-Trunkierung und affiner Mittelung – ist eigenständig und konzeptionell sauber. Dass Theorem C zugleich die exakte Barriere der verwendeten Profilrelaxierung beweist, hebt die Arbeit deutlich über reine Ungleichungsmanipulation hinaus.


* **Offene Prioritätsfragen (alle nicht geprüft):** Da der Autor selbst keine erschöpfende Volltext-Prioritätsprüfung beansprucht, bleiben vor einer endgültigen Neuheitsbewertung folgende Fragen offen:


* Gibt es in der Literatur seit 2010 zu Covering Arrays, Transversal Covers, Near-Orthogonal Arrays oder nichtlinearen MDS-Codes (etwa über Delsarte-LP- oder Rao-artige Schranken) bereits lineare oder superlineare untere Schranken für $CAN(3, q+2, q) - q^3$ bei allgemeinen ungeraden $q$? (*nicht geprüft*)
* Ist die Aussage von Lemma 2 ($T(X) \ge \lceil q/4 \rceil$ bzw. $o \le 4T(X)$ für $(q+2)$-Mengen in beliebigen projektiven Ebenen ungerader Ordnung) in der Literatur zu Bögen, Blocking Sets oder ungeraden Sekanten (im Umfeld von [7]–[9] oder älteren Arbeiten) bereits bekannt? (*nicht geprüft*)
* Ist die in Abschnitt 8 nur über das Begleit-Repository angeführte Schranke $\Delta_q \le q^{5/2} - q^{3/2}$ für $q = s^2$ (Baer-artige lineare Konstruktion) in der Covering-Array-Literatur bereits publiziert oder sogar unterboten? (*nicht geprüft*)



**Relevanz:**

* **Theoretische Relevanz (hoch):** Die quantitative Charakterisierung des Übergangs von orthogonalen Arrays ($OA(q^t; t, k, q)$) zu Covering Arrays direkt jenseits der Bush-Schranke ist ein Kernproblem der Design- und Codierungstheorie, zumal allgemeine untere Schranken für $CAN(t,k,q)$ oberhalb elementarer Zählargumente notorisch schwer zu gewinnen sind. Die klare Formulierung des Exponenten-Gaps ($3/2$ vs. $2$ entlang $q = 2^h - 1$) zusammen mit der Methodenbarriere (Theorem C) und der Kern-Obstruktion (U5/U5') liefert eine präzise Vorlage für weiterführende Forschung.


* **Praktische / tabellarische Relevanz (begrenzt):** Für die numerische Konstruktion kleiner Covering Arrays verbessert Theorem D (inkl. $\Delta_7 \ge 14$) zwar die CKRS-Einträge ab $q = 7$ deutlich, bleibt aber weit unter den bekannten oberen Konstruktionswerten (z. B. $14$ vs. $127$ bei $q=7$ oder $41$ vs. $3000$ bei $q=25$). Theorem A greift erst ab $q \ge 81$, und der relative Überschuss $\Delta_q / q^3 = \Omega(q^{-3/2})$ ist asymptotisch klein. Für Zeitschriften wie *Designs, Codes and Cryptography* oder *J. Combin. Des.* zählt jedoch primär der theoretische Durchbruch.



---

### (c) Die zehn wichtigsten Änderungen, nach Gewicht

1. **Originalprüfung von Füredis Satz [3] für alle ungeraden $q \ge 3$ (Abschn. 7, S. 7; Abschn. 9, S. 10) – Schwere: BEHEBBAR (unklar).**
Im Originaltext von [3] verifizieren, ob das Resultat tatsächlich ohne Mindestordnung für alle $q \ge 3$ und exakt für $q^2+q+2$ Blöcke der Größe $q+1$ gilt (*nicht geprüft*). Falls [3] eine Schranke $q \ge q_0$ erfordert, müssen die kleinen Ordnungen (wie $q = 3, 5, \dots$) im Manuskript gesondert und direkt bewiesen werden.
2. **Analytischen Bereich in Theorem C deutlich absenken und $q \le 129$-Vorschrift korrigieren (Abschn. 6, S. 5–6) – Schwere: BEHEBBAR (falsch / unklar).**
In der Vorschrift für $q \le 129$ muss $L_0 \ge 3$ ausdrücklich gefordert werden (ohne dies ergibt sich für alle $q \le 67$ fälschlich $L_0 = 0$) und "admissible $L_2$" definiert werden. Zudem muss die willkürlich hohe Schwelle $t = 1000$ im analytischen Beweis so weit gesenkt werden, dass die verbleibenden endlich vielen kleinen Ordnungen vollständig im Manuskript oder einem begutachtbaren Anhang dokumentiert sind.
3. **Unbewiesene Behauptungen mit bloßem Verweis auf GitHub [11] bereinigen (Abschn. 1, S. 2; Abschn. 6, S. 6; Abschn. 8, S. 9) – Schwere: BEHEBBAR (unklar).**
Die Obergrenze $\Delta_q \le q^{5/2} - q^{3/2}$ ("LIN-2D in [11]") sowie die exakten Größenordnungsbehauptungen zu drei nicht definierten weiteren Relaxierungen im Absatz "Scope" müssen entweder im Manuskript präzise formuliert und bewiesen (oder durch publizierte Literatur belegt) oder gestrichen werden.
4. **Beweis der Reed–Solomon-Kern-Schranken U5 und U5' ausarbeiten oder abtrennen (Abschn. 8, S. 9) – Schwere: BEHEBBAR (unklar).**
Die 12-zeilige Skizze zu U5/U5' lässt wesentliche Beweisschritte aus (Cayley-Eigenwerte über die duale Konik, $2E \le qH$, Spektralschranke für $2E_\sigma$, Nichtverschwinden der führenden homogenen Form wegen $L < q$). Entweder als eigene, vollständig bewiesene und notationssaubere Proposition ausführen oder aus dem Haupttext herausnehmen.
5. **Abschnitt 9 und Literaturapparat auf Zeitschriftenstandard bringen (Abschn. 9, S. 9–11; Literaturverzeichnis, S. 10–11) – Schwere: BEHEBBAR (unklar).**
Alle zitierten Werke (insbesondere [3], [6], [7]–[10]) im Volltext prüfen und die Prioritätsprüfung abschließen; das nicht zugängliche interne "project record" [13] aus dem Literaturverzeichnis streichen; im Fließtext genannte, aber nicht referenzierte Arbeiten (Tang–Woo, Tang–Chen, Akers, Bai) entweder ordentlich zitieren oder streichen; GitHub-Verweise [11], [12] über feste Release-Tags / Commit-Hashes / Zenodo-DOIs archivieren.
6. **Absatz "Scope" zu den beiden notwendigen Bedingungen präzisieren (Abschn. 6, S. 6–7) – Schwere: BEHEBBAR (unklar).**
Sauber trennen zwischen Eigenschaften der gewichteten Wortverteilung des Einblock-Zeugen und Eigenschaften einer hypothetischen integralen Realisierung seiner Zellmassen; insbesondere die Aussage zur schnittweisen Kopplung korrigieren (sie wird vom Einblock-Zeugen als gewichteter Verteilung für großes $q$ gerade nicht verletzt).
7. **Beweis von Lemma 1 präzisieren (Abschn. 3, S. 3) – Schwere: REDAKTIONELL (unklar).**
Blöcke explizit als indizierte Familie (Multimenge) führen, um wiederholte Zeilen sauber abzudecken; die beiden impliziten Schritte in der Herleitung von $q^2 - 1 \le qo + qD$ ($\vert{}B \setminus X\vert{} \le q$ für ungerade Blöcke; $\lambda(x,y) \ge 1$ für $x,y \in X$) ausschreiben; $\sigma$-Abhängigkeit von $D, T$ und die Identität $\vert{}B_s \cap X\vert{} = a(r,s)$ für $s_j = \sigma \neq r_j$ explizit angeben.
8. **Ungleichung $o \le 4T(X)$ in die Aussage von Lemma 2 aufnehmen (Abschn. 7, S. 7–8) – Schwere: REDAKTIONELL (unklar).**
Der Remark zu $q = 7$ nutzt $o \le 4T(X)$ direkt; diese Ungleichung gehört in die Formulierung von Lemma 2, nicht nur in dessen Beweis.
9. **Tabelle 1, Beweisdetails und Projektjargon glätten (Abschn. 4, S. 3–4; Abschn. 6, S. 6; Abschn. 7, S. 8; Abschn. 8, S. 9) – Schwere: REDAKTIONELL (unklar / Geschmack).**
Interne Kürzel `S1`, `S2`, `S5` durch mathematische Spaltentitel ersetzen und Verweis auf undefinierte `S3`/`S4` sowie auf "three further construction attempts" streichen; "reserve" in Theorem C als Verhältnis $(H+S/2)/A$ kennzeichnen; fehlende Kurzschritte (Hölder-Exponenten und konvergente Teilfolge in Theorem A; $\lambda_1+\lambda_2 < 1$ in Theorem C; Charakteristik $2$ und direkte Begründung von $3q^2+3q-1$ in Abschnitt 8) ergänzen.
10. **Symbolüberladungen im gesamten Manuskript auflösen (Abschn. 2, 4, 5, 6, 8) – Schwere: REDAKTIONELL (Geschmack).**
Doppel- und Mehrfachbelegungen von $a, b, t, m, r, H, J, L, k$ systematisch bereinigen (besonders störend: $b$ als Symbol und Schwelle in Abschn. 2; $t$ als Stärke in Abschn. 5 und $\sqrt{q}$ in Abschn. 6; $r, b, H, J, L$ in Abschn. 8).



---

### (d) Was ein menschlicher Gutachter wahrscheinlich zuerst angreifen würde

1. **Das Eingeständnis ungelesener Schlüsselquellen in Abschnitt 9 (S. 10):** Wenn ein Gutachter liest, dass Füredi [3] ohne eigene Lektüre im Beweis von Theorem D verwendet wird, mehrere weitere Referenzen nur sekundär bekannt sind und keine erschöpfende Prioritätsprüfung erfolgt ist, wird er das Manuskript reflexartig als verfrüht eingereichten Arbeitsentwurf einstufen – bei strengen Zeitschriften ein klassischer Grund für eine sofortige Ablehnung ("desk reject" oder "reject and resubmit").
2. **Externe, nicht im Text prüfbare Computer- und Repository-Berufungen (S. 5–6, 8–10):** Ein Gutachter prüft das PDF, nicht ein veränderliches GitHub-Repository. Dass Theorem C ab $q \le 10^6+1$ auf externe Skripte abgewälzt wird, obwohl der analytische Beweis leicht viel weiter hinunterreicht, und dass Tabelle 1 (Spalte S5), "LIN-2D" und drei weitere Relaxierungen allein über [11] gestützt werden, provoziert sofortige Gegenwehr.
3. **Prioritäts- und Literaturverankerung (S. 1, 10–11):** Ein Fachgutachter aus der Covering-Array- oder endliche-Geometrie-Gemeinde wird sofort prüfen, ob die lineare Verschärfung (Lemma 2 / Theorem D) oder Teile der Argumentation in der Literatur zu ungeraden Sekanten, partiellen Ebenen oder Transversal Covers bereits implizit enthalten sind (*nicht geprüft*), und er wird das unpublizierte "project record" [13] im Literaturverzeichnis als unzulässig beanstanden.
4. **Überkomprimierte Beweisprosa (insbesondere U5/U5' auf S. 9 und Lemma 1 auf S. 3):** Gutachter reagieren besonders misstrauisch, wenn ein als KI-gestützt deklariertes Manuskript Beweisschritte stark verkürzt. Gerade bei U5/U5' wird ein menschlicher Gutachter bezweifeln, ob der Autor alle ausgelassenen algebraisch-spektralen Details tatsächlich beherrscht, solange sie nicht ausgeschrieben sind.



---

### (e) Passt der Abschnitt "Limitations, formalization and use of AI"?

**Kurzantwort: In seiner aktuellen Form nein (BEHEBBAR, unklar / Geschmack).**

Die inhaltliche Redlichkeit des Abschnitts ist an sich positiv: Die saubere Abgrenzung der mathematischen Reichweite (Theorem C nur für $\mathcal{M}(q,d)$, U5/U5' nur für volle RS-Kerne), die ehrliche Trennung zwischen Lean-4-formalisierten Sätzen und Prosa-Beweisen sowie die offene Deklaration des KI-Einsatzes sind genau die Transparenz, die moderne Fachzeitschriften einfordern.

Als **nummerierter Abschnitt 9 eines Zeitschriftenmanuskripts** verfehlt der Text jedoch die Gattung und schadet der Einreichung aus vier Gründen:

1. **Preprint-/README-Charakter statt Zeitschriftenformat (REDAKTIONELL, Geschmack):** Sätze wie *"There has been no independent human mathematical peer review"* und *"The intended manuscript archive is Zenodo; an archival DOI will be added upon deposit"* gehören nicht in eine Einreichung bei DCC oder JCD; ebenso wenig gehören interne GitHub-Details wie `PR 66/67/69/71`, `Can464.K4Rest` oder CI-Run-Nummern (`run 47714264538`) in den Haupttext eines Fachartikels.
2. **Falsche Platzierung der einzelnen Bausteine (REDAKTIONELL, Geschmack):**
* *Mathematical scope* wiederholt lediglich, was in der Einleitung und am Ende von Abschnitt 8 stehen sollte, und kann gestrichen oder dort integriert werden.
* *Formal verification* gehört als knapper, sachlicher Absatz in die Einleitung oder als Anhang/Verifikationsnotiz mit Bezug auf eine archivierte Code-Version (Tag/DOI).
* *AI use* und *Data and code availability* gehören in die standardisierten, nicht nummerierten Pflichtabschnitte am Ende des Manuskripts (*Statements and Declarations* / *Declaration of Generative AI Use* / *Data Availability*).


3. **Unterabsatz "Literature and review" ist nicht publikationsreif (BEHEBBAR, unklar):** Eine Zeitschrift erwartet, dass der Autor jede in einem Beweis benutzte Quelle selbst geprüft hat. Zu dokumentieren, welche zitierten Artikel man *nicht* vollständig gelesen hat und welche nicht einmal im Literaturverzeichnis stehenden Artikel man nicht beschaffen konnte, ist keine zulässige "Limitation", sondern eine noch zu schließende Lücke vor der Einreichung.
4. **Fehlende Archivierbarkeit (BEHEBBAR, unklar):** Verweise auf lebende GitHub-Repositories ohne festen Commit-Hash oder archivierten DOI sichern die Reproduzierbarkeit der Lean-Beweise und der CSV-Zertifikate langfristig nicht ab.
### Gegenlese Claude (Schritt 5)

Urteil „große Revision“ ist für den Stand von PR #228 fair; kein FATAL in der ganzen Lesung. Änderung (c)1 (Füredi) ist durch PR #230 erledigt. (c)2–4 und 6 sind die BEHEBBAR-Punkte aus Schritt 3–4; (c)7–10 redaktionell, angenommen. Gemini bewertet als Zeitschriftenmanuskript; die Entscheidung vom 06.12. war Zenodo. Die Kritik an §9 (e) wiegt für Zenodo weniger, kostet aber wenig zu beheben und hält den Zeitschriftenweg offen. Prioritätsfragen (b) sind berechtigt; Lemma 2 (`o ≤ 4T` in beliebigen Ebenen) könnte als Folklore bekannt sein.

## Entscheidungsliste (Stand 07.12., Vorlage an Justus)

| Nr. | Frage | Empfehlung Claude |
|---|---|---|
| E1 | Satz C analytisch ab `t ≥ 100`, 63 Tripel im Anhang | ja (ChatGPT-Auftrag, Gegenlese Claude) |
| E2 | Obergrenze `q^{5/2} − q^{3/2}` (LIN-2D) | herabstufen: Werte als Tabellenwerte von ca-tools zitieren, allgemeine Formel als „recorded construction, not proved here“ |
| E3 | U5/U5′ | aus dem Manuskript streichen, im Repo lassen; ein Satz bei den offenen Problemen |
| E4 | §9 in Zeitschriftenform (Declarations, Data availability, Lean-Absatz kurz) | ja; Ehrlichkeit bleibt in je einem Satz |
| E5 | Veröffentlichungsweg | zeitschriftenfähig schreiben, erst Zenodo, Zeitschrift danach entscheiden |
| E6 | gezielte Prioritätsprüfung (Lemma 2; Untergrenzen seit 2010) | ja, ein Gemini-Deep-Research-Lauf |
| E7 | Lean Satz D Stufe 2 (Füredi + Vanstone) | parken |
| E8 | Titel | aktueller Titel bleibt |

## Zweite Lesung (Fassung F2, PR #236), Antwort Gemini

**Ja, substanziell besser.** Neue Empfehlung: **Kleine Revision** (zuvor: Große Revision).

Alle vier tragenden Baustellen der Erstfassung wurden inhaltlich gelöst:

* **Lemma 2 / Theorem D / Füredi [3]:** Priorität für das Außenpunkt-Paritätsargument sauber Gardiner [4] zugeschrieben, schärfere Schnittungleichung im Remark nach Lemma 1 ergänzt, $o \le 4T(X)$ in die Aussage von Lemma 2 aufgenommen und Theorem D (samt Füredi/Sane) laut Abschnitt 9 ohne unbewiesene Hypothesen in Lean 4 formalisiert.


* **Theorem C:** Analytische Schwelle von $q \ge 10^6$ auf $q \ge 10^4$ ($\tau \ge 100$) abgesenkt, Spezifikation für die 63 Ausnahmefälle ($3 \le L_0 < L_1 < L_2 \le k$) korrigiert und vollständig in Appendix A dokumentiert, Beweis der Reinheitsbedingung (*purity condition*) nachgetragen und Aussage zur schnittweisen Kopplung korrigiert.


* **Abschnitt 8:** Die Baer-artige Konstruktion für Quadratprimzahlpotenzen ($\Delta_q \le q^{5/2}-q^{3/2}$) und beide Reed–Solomon-Kern-Schranken ($d \ge \frac{q(q-1)^2}{q+1}$ und $d \ge (6^{-4/3}-o(1))q^{7/3}$) liegen nun als eigenständige, vollständige und tragfähige Beweise (Proposition 1 und Proposition 2) vor.


* **Struktur und Apparat:** Projektkürzel (`S1`–`S5`) in Tabelle 1 und das unpublizierte "project record" aus dem Literaturverzeichnis entfernt, Eingeständnis ungelesener Schlüsselquellen bereinigt, KI-Deklaration und Datenverfügbarkeit mit festen Commit-Hashes sauber abgetrennt.



Ich habe in den neu hinzugekommenen Beweisen **keine FATALEN** Fehler gefunden. Für die Annahme verbleiben **drei BEHEBBARE** und **sechs REDAKTIONELLE** Einwände.

---

### Protokoll der Nachrechnung (neue bzw. geänderte Teile)

**Vollständig und exakt nachgerechnet:**

* **Abschnitt 3 (Remark nach Lemma 1, S. 3–4):** Punktweise Identität für $h = 0,1,2,3$, exakte Faktorisierung $h(h-2)((4q-2)(h-1)/6 - q)$ für $h \ge 4$, Abschätzung $\ge 8(q-1) \ge q$ für $q \ge 3$ und Summation über $B$ zu $q^2 - 1 \le (4q-2)T_\sigma + 2q D_\sigma$.
* **Abschnitt 4 (Limit bound, S. 5):** Subadditivität $\vert{}u^{1/p} - v^{1/p}\vert{} \le \vert{}u-v\vert{}^{1/p}$ für $u,v \ge 0$ und $p \in \{2,4\}$.
* **Abschnitt 6 (Theorem C, $\tau \ge 100$, S. 6–9):** Längenbedingungen, alle Faktor- und Intervallboxen (dabei einen Ziffernfehler bei $11.86^3$ gefunden, s. u.), Schranken für $U$ und $V$ (dabei zwei Ziffernfehler in der Zwischenrechnung zu $V > 3.99$ gefunden, s. u.), alle vier Steigungsschranken ($7/3 < 4$, $55319/4783 > 11$, $178/27 > 4$, $366/43 < 11$), Kopplungsrechnung $\frac{9}{32}\tau^4 - \frac{11}{8}\tau^3 \ge \frac{107}{400}q^2 > q^2/4 > A$, ganzzahliger Determinanten-Positivitätstest und ganzzahlige Kopplungs- und Rundungsbedingungen.
* **Abschnitt 6 (Appendix A, Stichproben, S. 22):** Exakte Nachrechnung von $q = 3, 5, 81$ (inkl. exakter Gewichte $(35/136, 35/68, 31/136)$ und Minimalität von $L_2 = 7$ bei $q = 5$) sowie der Sonderrolle von $q = 119$ ($12\lfloor \sqrt{119} \rfloor = 120 \le 121 = k$, während $12\lfloor \sqrt{121} \rfloor = 132 > 123$).
* **Abschnitt 6 (Scope – Reinheitsbedingung, S. 12):** Vollständige Prüfung des Zähl- und Unterfaserarguments für Singleton-Spalten ($1 + (q+1)(q-1) = q^2$, verbleibende $\mu$ Zeilen, Widerspruch in der Unterfaser $s'_j = a, s'_i = s_i$).
* **Abschnitt 7 (Lemma 2 und Zusatz zu $9\Delta_q^2 > q^3$, S. 12, 14):** Ungleichung $(q^2-1)/(4q-2) > q/4$ für $q \ge 3$; Stichproben für $9\Delta_q^2 > q^3$ bei $q = 3, 5, 7, 21, 23, 25, 33$ (inkl. Bruck–Ryser für $q = 33 \equiv 1 \pmod 4$, $\Delta_{33} \ge 66$).
* **Abschnitt 8 (Proposition 1, S. 14–16):** Alle drei Überdeckungsbedingungen des Coset-Lifts (auch in Charakteristik $2$), $\mathbb{K}$-Dimensionsargument $\dim_{\mathbb{K}}(\Phi(\mathcal{U}) \cap \mathbb{F}w) \ge 1$, Trivialität aller vier Kerne auf $\mathcal{U}$, $\mathbb{F}$-lineare Unabhängigkeit der Basis $(1,0,\omega,0), (\omega,0,0,\omega), (0,1,1,1)$ und Kardinalität $q\vert{}\mathcal{T}\vert{} = q^3 + q^{5/2} - q^{3/2}$.
* **Abschnitt 8 (Proposition 2, S. 16–21):** Grad $\kappa = (q^3-q)/2$, Charakter-Eigenwerte $\lambda_\theta = q\nu_\theta - j$, duale Konik-Sekanten und Tangentengleichungen in ungerader Charakteristik ($\tau_\theta \le 2$, $\lambda_{\min} = -q$, Gleichheit bei $[0:1:0]$), Spektralschranke (17) und $2\mathcal{E}_{\mathrm{tot}} \ge q^3(q-1)^2/2$, Faserschranke $2\mathcal{E}_{\mathfrak{f}} \le (h_{\mathfrak{f}}+1)h_{\mathfrak{f}} \le q h_{\mathfrak{f}}$ zu (15), farbweise Budgets $\rho_\sigma, \pi_\sigma$ zu (18), Teilfolgenreduktion, $2\mathcal{E}(\mathcal{X}_\sigma) \ge (1/2-o(1))q^4$ (19), (20), Polynomgrad $l_q = (6^{1/3}+o(1))q^{2/3}$, Dehomogenisierung und Nullstellenzählung $(m-j)q + jq = mq \le l_q q$ in $\mathbb{F}^2$ zu (21) sowie Endkonstante $6^{-4/3}$.

**Nicht nachgerechnet / nicht geprüft:**

* Die computergestützte Verifikation der rund $5000$ ungeraden Fälle $3 \le q < 10^4$ in Theorem C (einschließlich der übrigen 60 Einträge in Tabelle 2) und der nicht in Tabelle 1 abgedruckten Ordnungen in `data/r1_untergrenzen.csv` (insbesondere $65 \le q \le 79$ ohne $71$).
* Die Originaltexte von Gardiner [4], Bai [5], IRSI [6] und Sane [7] sowie der Lean-4-Quellcode in [16].



---

### Verbleibende Einwände

1. **Abschnitt 6, Beweis von Theorem C, S. 7 und S. 8 – Schwere: BEHEBBAR (falsch; Ziffernfehler in Zwischenrechnungen).**
Die Zielungleichungen sind richtig, aber drei numerische Zwischengleichungen enthalten falsche Ziffernanzahlen (falls dies nicht nur Artefakte der PDF-Erzeugung sind, im LaTeX-Quelltext korrigieren):
* S. 7: $11.86^3 = 1668.222856$ (im Text steht `1668.22856` – eine Ziffer `2` fehlt).
* S. 8: $\frac{4}{1.00000401} = \frac{400000000}{100000401}$ (8 Nullen im Zähler; im Text stehen nur 7: `40000000`).
* S. 8: Die äquivalente Kreuzmultiplikation zu $> 3.99$ lautet $40000000000 > 399 \cdot 100000401 = 39900159999$ (10 Nullen links; im Text stehen 11: `400000000000`).
*(Hinweis zur Sicherheit: Auf S. 5 im Nenner von $a^4$ bitte ebenfalls im PDF prüfen, dass dort `47775744000` mit drei Siebenen steht.)*


2. **Abschnitt 6, Absatz "Scope", S. 11 – Schwere: BEHEBBAR (falsch / inkonsistent).**
In der Klammer steht noch `(checked for all odd q \le 10^6 + 1; beyond, q\binom{k}{3} > N suffices)`. Das widerspricht S. 9, wonach der endliche Verifikationsbereich und die CSV-Datei jetzt nur bis $q = 10001$ reichen. Überdies ist die Behauptung unnötig schwach: Elementare Rechnung zeigt $q\binom{q+2}{3} > q^3 + q\lceil 4\sqrt{q}\rceil = N$ bereits für **alle** ungeraden $q \ge 11$ (bei $q=11$: $3146 > 1485$), sodass für $q \ge 11$ gar keine Computerprüfung nötig ist und nur $q \in \{3,5,7,9\}$ direkt über $q\binom{k}{L_0}(q-1)_{k-L_0} > N$ abzuhaken sind.
3. **Abschnitt 6 (Scope, S. 11–12) und Abschnitt 7 (S. 14) – Schwere: BEHEBBAR (unklar).**
* Die drei weiteren Relaxierungen auf S. 11 und die Aussage zur schnittweisen Kopplung für den Einblock-Zeugen auf S. 12 bleiben unbelegte Verweise auf ein GitHub-Repository ("not proved here"). Für eine Zeitschrifteneinreichung sollten diese Sätze entweder gestrichen oder ohne konkrete Größenordnungsbehauptungen auf eine knappe Bemerkung zu offenen Verschärfungen reduziert werden.
* Die neue Aussage unter Tabelle 1 (S. 14), dass $9\Delta_q^2 > q^3$ bereits für alle ungeraden $q \ge 65$ (sowie $3 \le q \le 21$ und $q = 33$) gilt, stützt sich für $q \in \{65, 67, 69, 73, 75, 77, 79\}$ auf nicht im Manuskript abgedruckte Zeilen der externen CSV-Datei. Da es nur wenige Ordnungen betrifft, sollten entweder die Zeilen für $q = 33$ und $65 \le q \le 79$ in Tabelle 1 aufgenommen oder der Satz klar als ergänzender Verweis auf das Datenset formuliert werden.


4. **Abschnitt 1 (S. 2) und Schlussabschnitte (S. 21) – Schwere: REDAKTIONELL (falsch / Geschmack).**
* S. 2 verweist noch auf *"Section 9 specifies the scope of the formalization and the extensive use of AI in this work"*; die KI-Nutzung steht jedoch nicht mehr in Section 9, sondern im separaten Abschnitt *Declaration of Generative AI Use*.
* Auf S. 21 gehören Preprint-Formulierungen wie *"The manuscript has not yet undergone independent human mathematical peer review"* und *"intended for archival deposit on Zenodo"* vor einer Zeitschrifteneinreichung entfernt; statt bloßer GitHub-Commits sollte das Zenodo-Archiv vor der finalen Fassung mit festem DOI vorliegen.


5. **Abschnitt 8, Proposition 2, S. 16–20 – Schwere: REDAKTIONELL (unklar / Notation).**
* Dreifache Symbolüberladung von $j$: Spaltenindex ($i, j$ auf S. 16), Anzahl der Richtungen ($j = \vert{}\mathcal{D}\vert{} = \binom{q+1}{2}$ ab S. 17) und Polynomgrad in $X_1$ (S. 20). Zudem kollidieren $A$ (Adjazenzmatrix auf S. 17 vs. Kopplungskonstante in Abschn. 3–6) und $m = \deg G$ (S. 20 vs. $m_J$ in Abschn. 2–6).
* Auf S. 17 sollte kurz vermerkt werden, dass der Cayley-Graph ungerichtet ist (da $\mathfrak{d} \setminus \{0\}$ symmetrisch ist) und $A$ auf $\mathbb{C}^{\mathcal{X}}$ wirkt; auf S. 20, dass wegen $n_\sigma > 0$ notwendig $m = \deg G \ge 1$ gilt.


6. **Abschnitt 3 (Remark, S. 4), Abschnitt 7 (S. 14) und Abschnitt 8 (S. 14) – Schwere: REDAKTIONELL (unklar / Geschmack).**
* S. 4 (Remark nach Lemma 1): Bei $h \ge 4$ kurz die triviale linke Abschätzung $(q+1-h)\mathbf{1}_{h\text{ odd}} \le q - 3 < q \le \text{RHS}$ ergänzen, damit der Schluss unmittelbar dasteht.
* S. 14 (unter Tabelle 1): Fehlende schließende Klammer `)` nach `remaining orders.` korrigieren.
* S. 14 (vor Proposition 1): Die interne Tool-Formulierung *"also recorded as a `builds_on` dependency in `ca-tools`"* streichen oder in normale Fachprosa übersetzen.





---

### Kurzfazit

Das Manuskript hat den Sprung vom Arbeitsentwurf zu einer **einreichungsfähigen Zeitschriftenarbeit** geschafft. Nach Korrektur der Ziffernfehler in Theorem C, der Bereinigung des $10^6+1$-Relikts in *Scope*, der Straffung der unbelegten GitHub-Voruntersuchungen sowie der wenigen verbleibenden Notations- und Querverweis-Kleinigkeiten sehe ich aus Gutachtersicht keinen Grund mehr gegen eine Veröffentlichung in *Designs, Codes and Cryptography* oder *J. Combin. Des.* (vorbehaltlich einer abschließenden Prioritätsprüfung durch Fachgutachter aus dem Umfeld von Gardiner [4] und Colbourn et al. [2]).
### Gegenlese Claude (zweite Lesung)

Urteil „kleine Revision“, kein FATAL. Umgesetzt in PR „F2b“:

| Nr. | Urteil | Umsetzung |
|---|---|---|
| 1 Ziffernfehler | **nicht im Quelltext:** `1668.222856`, `400000000/100000401`, `40000000000`, `47775744000` stehen im `.tex` richtig; Lesefehler aus dem PDF | – |
| 2 Scope `10⁶+1`-Rest | angenommen | Wortzahl jetzt: `q = 3`: `60 > 48`; ungerade `q ≥ 5`: `3 ≤ L₀ ≤ k−3` und `q·C(k,3) > N` (gerechnet bis 200001, darüber offensichtlich) |
| 3 GitHub-Voruntersuchungen; Satz „ab 65“ | angenommen | drei Relaxationen und Kopplungsaussage gestrichen, ein Satz „not analysed here“; Tabelle 1 um `q = 33, 65, 67, 69, 73, 75, 77, 79` ergänzt (Werte aus `data/r1_untergrenzen.csv`) |
| 4 Verweis §9 / Preprint-Sätze | Verweis korrigiert; „no peer review“ und Zenodo-Satz **bleiben** für die Zenodo-Fassung (Entscheidung E4/E5: Limitationen offen) | vor einer Zeitschrift streichen |
| 5 Notation Prop. 2 | angenommen | `ȷ → 𝔍`, Adjazenz `𝖬`, `deg G = ℓ ≥ 1`, Gradindex `t`; Graph ungerichtet, `𝖬` auf `ℂ^𝒳` |
| 6 Remark, Klammer, `builds_on` | Remark und `builds_on` angenommen; Klammer ist im Quelltext geschlossen | – |
