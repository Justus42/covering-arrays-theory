# Windschiefe Teilung: Momentenschranke und eine schärfere Viererblock-Bedingung

**Außerhalb der Stufen, ungeprüft, kein Status.**

16.12.2026 · R3/R4 · ChatGPT · Repo `Justus42/covering-arrays-theory`, `main`, Stand `9d202137311e11073cd28e440826fb16baad6b7a` (Merge #481). Ausschließlich gelesen. Handbeweis; keine Suche nach Arrays und keine Messung. **C** = vollständiger Beweisvorschlag (gegebenenfalls unter ausdrücklich genannter Voraussetzung); **Skizze** = offener Schritt, kein Satz.

## 0. Ergebnis (C, bedingt; Grenze: Skizze)

Ich erhalte **eine von den Zeugenpunkten unabhängige hinreichende Zusatzannahme für Nr. 243** und zugleich eine stärkere notwendige Häufung in echten Fensterarrays. Kein unbedingter Beweis von `P=o(q²R)` und keine Einkarten-Konstruktion.

Setze

$$T_Q=\max\left(1,\frac1R\sum_{L<m_G\le s}m_G(m_G-1)\right)\le T,$$

mit den Schwellen `L,s` aus Nr. 242. Ziehe `F∈V`, eine geordnete Auswahl verschiedener Außenrichtungen `k,l` und eine der beiden Richtungen `i` von `F` gleichverteilt; sei `W=F+L_k+L_l`. Schreibe `b` für die Zahl der **V-Flächen parallel zu il** in `W` (nicht die Zahl der Zeugen). Für die gewählten Tripel von Nr. 242 gilt für jedes feste `α>0`

$$\frac{P}{q^2R}\ \le\ 2w\Pr\left(b>\alpha q/T_Q\right)+\sqrt{2w\alpha}+o(1).\tag{W1}$$

Daraus:

- **C (bedingter Ausschluss):** Genügt die gemischtorientierte Viererblock-Bedingung `T_Q b/q → 0` in Wahrscheinlichkeit, dann `P=o(q²R)`. Hinreichend ist auch `T e₄(W)/q² → 0` in Wahrscheinlichkeit unter derselben Ziehung. Beide Annahmen betreffen die Flächenfamilie bzw. den Würfelüberschuss **vor** Auswahl der Zeugen. Sie sind nicht in Nr. 232 enthalten.
- **C (erzwungene Häufung):** Für `w_* = 2/C−ε>0`, `p_* = w_* /(1−w_*)` und `α_* = w_*p_*²/2` hat ein Anteil mindestens `p_*/2−o(1)` aller `(F,k,i,l)` jeweils mehr als `α_* q/T_Q` parallele V-Flächen der Partnerorientierung `il`. In diesen Würfeln gilt `e₄(W) ≥ (α_*−o(1))q²/T_Q`. Die Skala aus Nr. 242 war `q²/s`. Der neue Nenner ist das Moment der tatsächlich benutzbaren kleinen Flächen, nicht ihre maximale Größe. Bei `T=o(h)` und `h≫√q` ist der Gewinn unbeschränkt.
- **C (K13 mit Abstand):** Auch eine feste, hinreichend kleine Ausnahmewahrscheinlichkeit oberhalb der Schwelle `α q/T_Q` genügt (§4). Es ist kein Verschwinden des gesamten Viererblocküberschusses erforderlich.
- **Skizze (offen):** Ob die Zusatzannahme folgt, bleibt offen. Der genaue verbleibende Schritt ist eine gemischtorientierte, nach Ausgangsflächen gewichtete Viererblock-Schranke auf der Skala `q/T_Q`, deutlich unter der `O_ε(q)`-Kappe von Nr. 232. Die reine Zählung der momentanen Zeugen lässt ohne eine solche neue Struktur Paare von Ordnung `q²R` zu.

## 1. Ausgangslage und Abgleich mit den Quellen (C)

Gelesen (am genannten Commit):

- [`R3_TQ_ORIENTIERUNGEN_ASTRA.md`](https://github.com/Justus42/covering-arrays-theory/blob/9d202137311e11073cd28e440826fb16baad6b7a/docs/fernziel/R3_TQ_ORIENTIERUNGEN_ASTRA.md), insbesondere §§2, 5, 6 (Nr. 241–243).
- [`R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md`](https://github.com/Justus42/covering-arrays-theory/blob/9d202137311e11073cd28e440826fb16baad6b7a/docs/fernziel/R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md), §§1, 5, 6, B1 und K10–K13.
- [`THEOREMS.md`](https://github.com/Justus42/covering-arrays-theory/blob/9d202137311e11073cd28e440826fb16baad6b7a/docs/THEOREMS.md), Nr. 215, 229, 232, 236–238, 241, 242; ergänzend die Detailbeweise [`R3_TQ_UEBER_KLASSE_A_ASTRA.md`](https://github.com/Justus42/covering-arrays-theory/blob/9d202137311e11073cd28e440826fb16baad6b7a/docs/fernziel/R3_TQ_UEBER_KLASSE_A_ASTRA.md) §§2–3 und [`R3_TQ_GROSSE_LUECKEN_ASTRA.md`](https://github.com/Justus42/covering-arrays-theory/blob/9d202137311e11073cd28e440826fb16baad6b7a/docs/fernziel/R3_TQ_GROSSE_LUECKEN_ASTRA.md) §§1–5.
- [`R3_TQ_DUENN_GETEILT_FABLE.md`](https://github.com/Justus42/covering-arrays-theory/blob/9d202137311e11073cd28e440826fb16baad6b7a/docs/fernziel/claude/R3_TQ_DUENN_GETEILT_FABLE.md) §§2–6.

**C (Ableitung unter den bereits abgenommenen Voraussetzungen).** Es sei eine Folge echter geradeneinfacher Arrays `S⊆[q]^{q+2}` im Fenster `d≤Cq^{q−2}` gegeben. Jede Koordinaten-2-Fläche ist getroffen; jede Koordinatengerade enthält höchstens einen Punkt. Es gelte `h=o(q)`, `H={F:m_F≥q−h}`, `T=max(1, Σ_{F∉H}m_F(m_F−1)/R)=o(q)` und `N₁=o(qR)` im Sinne von Nr. 242. `R=Jd=Σ(m_F−1)`, `J=binom(q+2,2)`, `m_F=|S∩F|`.

Fixiere ein kleines `ε>0` und eine Auswahl `V` wie in Astra §2. Bei `T h²=o(q²)` darf nach Opus B1 die dortige Hilfsschwelle `A` entsprechend geändert werden. Ich verwende ausdrücklich K10: `N₁=o(qR)` ist eine Voraussetzung, nicht eine allgemeine Folge aus `T=o(q)` bei großen Lücken. Ebenso ist `N₂=o(qR)` verfügbar. Schreibe

$$w=|V|q/R,\qquad w\ge 2/C-\varepsilon-o(1),\qquad R_V=(w+o(1))R.$$

Nach Nr. 237 bzw. Astra §3 gilt `w≤1/3+o(1)`, und ohne Beschränkung betrachten wir `C≥6` (darunter schließt bereits Nr. 237 das Fenster bei `T=o(q)` aus). Im Folgenden sind `w` und `1−w` gleichmäßig von null getrennt, wenn `ε<2/C` fest gewählt ist.

Die nach Astra §2 zulässigen `N=(w+o(1))qR` Tripel `(F,k,y)` haben diese Eigenschaften:

1. `F∈V`, `k` frei, `F` ist die einzige H-Fläche im Würfel `F+L_k`. Der Außenpunkt `y∉F` liegt über dem Rechteck der fehlenden Werte. Pro `(F,k,y_k)` gibt es höchstens eine Wahl.
2. Für `F∥ij` sind die beiden Querflächen `ik,jk` durch `y` von Größe `L<m≤s`; die parallele Schicht durch `y` hat Größe `m≤s`, mit `s=4(h+ceil(√q)+1)`, `L=floor(√(q/(h+1)))`.
3. Es gilt `P≥(2w²/(1−w)−o(1))q²R` für geordnete windschiefe Paare mit Zeuge `(G,y,i)`. Das ist Nr. 242, mit K10–K12. Hier ist `P` nicht die Anzahl bloßer Paare von Flächen.

Für große `q` sind `s<q−h`, `L→∞`. Daher liegen alle betrachteten kleinen Querflächen außerhalb `H`. Der in §0 definierte `T_Q` ist höchstens `T`, und `T_Q=o(q)`. Es werden ausschließlich die Flächen und Punkte **derselben** Karte benutzt.

## 2. Zeugenfreie Paarfamilie und Momentenabschätzung (C)

### 2.1 Die richtige Paarfamilie (C)

Fixiere eine kleine Fläche `G∥ik` mit `L<m_G≤s`. Für jede dritte Richtung `j` gibt es den einen Würfel `G+L_j`. Bezeichne eine **potentielle Benutzung** von `G` durch die dortige einzige H-Fläche, wenn diese in `V` liegt und die Orientierung `ij` oder `kj` hat. Im ersten Fall ist die Außenrichtung `k`, die gemeinsame Richtung `i`, im zweiten Fall werden `i,k` vertauscht. Weitere Bedingungen (z.B. Freiheit oder Rechteck) sind für die Oberabschätzung nicht nötig. Es gibt höchstens eine potentielle Benutzung je `j` und somit höchstens `q` potentielle Benutzungen von `G`, **insgesamt über beide Orientierungen**.

Bilde zu jeder `G` die geordneten Paare verschiedener potentieller Benutzungen mit derselben gemeinsamen Richtung und verschiedenen festen Werten der Außenrichtung. Sei `𝓓` die Familie dieser Paare, mit `G` und der gemeinsamen Richtung als Teil ihrer Identität, aber **ohne** Punktzeugen. Schreibe `D=|𝓓|`.

Die zentrale Beobachtung: Für ein Paar `d∈𝓓` ist die Zahl `p_d` seiner tatsächlich gewählten Zeugen höchstens `m_{G(d)}`, und `P=Σ_d p_d`. Denn `G` enthält nur `m_G` Punkte, und je Benutzung und Außenpunkt gibt es höchstens ein Tripel. Aus derselben Eindeutigkeit der H-Fläche in `G+L_j` folgt

$$\#\{d\in\mathcal D:G(d)=G\}\le q(q-1).\tag{2a}$$

Insbesondere darf der Faktor zwei für die gemeinsamen Richtungen **nicht** noch einmal in (2a) eingehen: deren Benutzungen partitionieren die höchstens `q` Benutzungen. (Mit dem Faktor zwei wäre der Beweis ebenfalls möglich, aber schwächer.)

### 2.2 Momentenbilanz (C)

Mit `m_G≥L+1` gilt `m_G² ≤ (1+1/L)m_G(m_G−1)`. Also

$$\sum_{d\in\mathcal D}p_d^2\le\sum_{d\in\mathcal D}m_{G(d)}^2\le q(q-1)(1+1/L)T_QR.$$

Cauchy–Schwarz liefert die (bei `D=0` triviale) Ungleichung

$$P^2\le D\cdot q(q-1)(1+1/L)T_QR.\tag{W2}$$

**Wichtig:** (W2) gilt mit demselben rechten Moment sogar für jede beliebige Teilfamilie von `𝓓`, wenn links nur ihre Zeugen und rechts nur ihre Anzahl verwendet werden. Das erlaubt den Austausch einer globalen Momentannahme gegen eine deutlich schwächere Quantilsannahme.

Aus Nr. 242 folgt bereits die zeugenfreie notwendige Bedingung

$$D\ge\left(\frac{4w^4}{(1-w)^2}-o(1)\right)\frac{q^2R}{T_Q}.\tag{W3}$$

Während ein einzelnes Paar bis zu `s` Zeugen liefern könnte, erzwingt die **globale** quadratische Kostenbilanz die Skala `1/T_Q`, nicht `1/s`. (W3) behauptet nicht, dass die möglichen Paare tatsächlich alle solche Zeugen besitzen.

## 3. Übersetzung in Viererblöcke (C)

### 3.1 Zahl der potentiellen Partner pro Gruppe (C)

Betrachte die gleichverteilte Menge

$$\mathcal Q=\{(F,k,i,l): F\in V,\ i\in\operatorname{dir} F,\ k,l\notin\operatorname{dir}F,\ k\ne l\}.$$

Ihre Größe ist exakt `M_Q=2|V|q(q−1)=2wR(q−1)`. Es werden **alle** Außenrichtungen gezogen, nicht nur erfolgreiche oder freie, also keine Auswahl nach Zeugen. Für `F∥ij` und `γ=(F,k,i,l)` setze

$$b_\gamma=\#\{F'\in V:F'\subseteq W=F+L_k+L_l,\ F'\parallel il\}.$$

Ein `d∈𝓓` mit erster Fläche `F∥ij` und zweiter Fläche `F'∥il` gehört genau einer Gruppe `γ`. Die beiden Flächen legen `G` eindeutig fest: Ihr fester `j`-Wert kommt von `F'`, ihr fester `l`-Wert von `F`; alle übrigen festen Werte sind diejenigen des gemeinsamen Viererwürfels. Somit gibt es für gegebenes `γ` und `F'` höchstens ein potentielles Paar `d`. Das benutzt die gemeinsame Karte. Die Abbildung in `(γ,F')` ist injektiv und

$$D\le\sum_{\gamma\in\mathcal Q}b_\gamma.\tag{3a}$$

Insbesondere genügt als **eine mögliche, stärkere Zusatzannahme** `E_γ b_γ=o(q/T_Q)`. Dann liefert (W2) unmittelbar `P=o(q²R)`. Umgekehrt folgt aus (W3)

$$\mathbb E_\gamma b_\gamma\ge\left(\frac{2w^3}{(1-w)^2}-o(1)\right)\frac q{T_Q}.\tag{3b}$$

Diese notwendige Bedingung genügt noch nicht für die behauptete Quantilsaussage, da ein Moment von seltenen großen Blöcken herrühren könnte.

### 3.2 Begrenzung der Zeugen je Gruppe (C)

Für ein festes `γ=(F,k,i,l)` gibt es höchstens `q−1` tatsächlich gewählte Punkte `y` (eine Wahl je Außenschicht). Jeder bestimmt die gemeinsame Querfläche `G∥ik`. Für den Partner kommt nur der Würfel `G+L_l` in Betracht, und darin ist höchstens eine H-Fläche beteiligt (Auswahllemma). Also liefert diese Gruppe höchstens `q−1` geordnete Paare **mit Zeuge**, unabhängig davon, wie viele potentielle Partner im Viererwürfel liegen. Das ist der zweite, mit (W2) zu kombinierende Kapazitätsschluss.

Für eine Schwelle `b₀≥0` sei `τ=Pr_γ(b_γ>b₀)`. Die hohen Gruppen tragen höchstens `(q−1)M_Q τ` Zeugen. Die potentiellen Paare der niedrigen Gruppen sind nach (3a) höchstens `M_Q b₀` Stück. Für sie gilt (W2) separat. Damit exakt

$$P\le (q-1) M_Q\tau + \sqrt{M_Q b_0\,q(q-1)(1+1/L)T_QR}.\tag{W4}$$

Setze `b₀=α q/T_Q`, auch für nichtganzzahliges `b₀` (die Ereignisse beziehen sich auf die ganzzahligen `b_γ`). Einsetzen von `M_Q=2wR(q−1)` und Division durch `q²R` ergibt

$$\frac{P}{q^2R}\le 2w(1-1/q)^2\tau+ (1-1/q)\sqrt{2w\alpha(1+1/L)}.$$

Das ist (W1), da `L→∞`. Keine Unabhängigkeitsannahme über `G`, `y`, `k`, `l`, `F'` oder die gewählten Punkte wurde benutzt.

## 4. Bedingter Ausschluss und stärkerer notwendiger Viererblockbefund (C)

### 4.1 Bedingung unabhängig von der Wahl der Punkte (C)

**Zusatzannahme Q (quantitative gemischtorientierte Dünnheit):** Für eine Auswahl `V` nach Nr. 242 mit festem `0<ε<2/C` gilt

$$\forall\alpha>0:\quad \Pr_\gamma\left(b_\gamma>\alpha q/T_Q\right)\longrightarrow0.\tag{Q}$$

Dann zunächst `q→∞` in (W1), danach `α↓0`; wegen `w≤1/3+o(1)` folgt `P=o(q²R)`. Dies gilt für **jede** zulässige Wahl der Tripel zu diesem `V`. Zusammen mit Nr. 242 und `w≥2/C−ε−o(1)>0` ergibt sich der Widerspruch. Das ist ein vollständiger Beweis von Nr. 243 im Fenster unter Q und `N₁=o(qR)`.

Eine gröbere, aber unabhängig vom ausgewählten Partnerprofil messbare Zusatzannahme ist

$$T_Q e_4(W)/q^2\longrightarrow0\quad\text{in Wahrscheinlichkeit unter }\gamma.\tag{Q-e}$$

Denn nach Nr. 236, Lemma S, `b_γ(q−h−1) ≤ e₄(W)`. Also impliziert (Q-e) die Bedingung Q; erst recht genügt dieselbe Bedingung mit `T` statt `T_Q`. Q benötigt keine Kontrolle über andere Orientierungen oder über den gesamten Würfelüberschuss. Hingegen sind (Q-e) und insbesondere eine Schranke für das ungewichtete Mittel von `e₄` unterschiedliche Aussagen: die Ziehung hier ist über **V-Flächen**, nicht über alle Viererwürfel. Ein seltener Viererwürfel unter Gleichverteilung kann bei dieser flächengewichteten Ziehung sehr häufig auftreten.

### 4.2 Konkreter fester Abstand für K13 (C)

Sei `w₀=2/C` (hier `0<w₀≤1/3`) und `A₀=2w₀²/(1−w₀)`. Benötigt wird nicht einmal Q. Es genügen feste `α>0`, `η≥0` mit

$$\limsup\Pr_\gamma(b_\gamma>\alpha q/T_Q)\le\eta,\qquad \frac23\eta+\sqrt{2\alpha/3}<A_0.\tag{Q-gap}$$

Denn `w≤1/3+o(1)` und (W1) liefern `limsup P/(q²R)≤(2/3)η+√(2α/3)<A₀`. Sei `δ` die Hälfte der positiven Differenz zu `A₀`; dann gilt für alle großen `q` die obere Schranke aus K13. Für den Widerspruch muss die Zusatzannahme auf einer Auswahl mit genügend kleinem **festem** `ε` gelten, so dass `2(w₀−ε)²/(1−w₀+ε)>A₀−δ` (oder für alle kleinen festen `ε`, was dies sicherstellt). Das ist exakt die Reihenfolge der Quantoren aus K13. Beispiel: `α=3A₀²/32`, `η=3A₀/8` liefern die rechte obere Schranke `A₀/2`. Es genügt eine von null getrennte Lücke, keine vollständige Ausdünnung.

### 4.3 Was ein Fensterarray tatsächlich erzwingt (C)

Teile (W1) und die untere Schranke (5) aus Nr. 242 durch `2w`. Mit `τ_α=Pr(b_γ>α q/T_Q)` folgt

$$\tau_\alpha\ge \frac{w}{1-w}-\sqrt{\frac{\alpha}{2w}}-o(1).\tag{W5}$$

Für `w_* = w₀−ε`, `p_*=w_* /(1−w_*)`, `α_* = w_*p_*²/2` ergibt sich

$$\Pr_\gamma\left(b_\gamma>\alpha_*q/T_Q\right)\ge p_*/2-o(1).\tag{W6}$$

Verwendung von `w≥w_*−o(1)` ist legitim, da `w_*>0` fest ist und die rechte Seite in (W5) mit `w` wächst. Mit Lemma S folgt auf mindestens diesem Anteil (wieder: gleichverteilt über `γ`, nicht über alle `W`)

$$e_4(W)\ge (\alpha_*-o(1))q^2/T_Q.\tag{W7}$$

Anders als (W3) kann (W6) nicht von einer verschwindenden Minderheit von Gruppen mit extrem vielen Partnern erklärt werden. Das ist die eigentliche Verschärfung der Würfelfolge aus Nr. 242. Es ist möglich, eine noch engere Statistik als `b_γ` zu verwenden, indem man nur diejenigen `F'` zählt, die in `𝓓` tatsächlich einen potentiellen Partner bilden. Die obige Form ist absichtlich unabhängig von den Zeugen und einfacher nachzählbar.

## 5. Skalenprüfung und Vergleich mit Nr. 215, 229, 232, 236–238 (C)

### 5.1 Das kleine Moment selbst muss wachsen (C)

Ein zusätzlicher genauer Vergleich verhindert eine falsche Interpretation von (W6) als schon bewiesenen Widerspruch. Für jedes `(F,k)` sei `n_{Fk}` die Zahl gewählter Punkte. In jeder der beiden Querorientierungen stehen höchstens `h` Querflächen zur Verfügung (fehlende Werte der entsprechenden Koordinate von `F`). Summiere die Quadrate der Anzahlen `a_{FkG}` gewählter Punkte pro Querfläche. Für `h>0` gilt

$$\sum_{F,k,G}a_{FkG}^2\ge \frac2h\sum_{F,k}n_{Fk}^2\ge\frac{2N^2}{h|V|q}.$$

Wie in §2 kann eine `G` quer in höchstens `q` verschiedenen `(F,k)` vorkommen, da `G+L_j` die einzige H-Fläche festlegt. Zudem ist `a_{FkG}≤m_G`. Also

$$\sum_{F,k,G}a_{FkG}^2\le q(1+1/L)T_Q R,$$

und folglich

$$T_Q\ge (2w-o(1))\,q/h.\tag{W8}$$

Damit ist `T_Q→∞` auf den betrachteten Folgen (`h=o(q)`). Dies ist eine notwendige Rechteck-Kapazitätsbedingung auf das Mittel, nicht bloß auf ein Maximum. Insbesondere wäre es falsch, `T_Q=o(q/h)` in diesem Bereich als plausible zusätzliche Dünnheit zu behandeln: (W8) schließt sie bereits aus.

Für die Hauptfrage `√q≪h=o(q)` gilt `s=Θ(h)`. Wenn `T_Q=o(h)`, wächst die neue Häufungsskala `q/T_Q` relativ zur alten `q/s` ins Unendliche. Beispielsweise bei `h≈q^{3/4}`, `T≈q^{1/3}` (nur Parameterbeispiel, keine Existenzbehauptung) erfüllt `Th²=o(q²)` die B1-Bedingung. Die alte Zahl paralleler Partner ist von der Ordnung `q^{1/4}`, die neue mindestens von der Ordnung `q^{2/3}` auf positivem Anteil, da `T_Q≤T`. Allgemein erzwingt B1 im Bereich `h=Ω(q^{2/3})` bereits `T=o(h)` und garantiert damit einen unbeschränkten Skalengewinn. Diese Verbesserung schließt das Fenster aber noch nicht aus.

### 5.2 Warum die Kappe Nr. 232 nicht reicht (C)

Nr. 232 begrenzt in typischen nach Wert gewichteten Blöcken die Zahl wertvoller paralleler Flächen auf `O_ε(q)`. Sie kontrolliert zunächst die Orientierung der gezogenen Ausgangsfläche; in W1 wird dagegen die **Partnerorientierung** `il` getestet. Selbst wenn die Kappe von Nr. 232 für diese Partnerorientierung auf allen relevanten Gruppen gälte, wäre sie nicht ausreichend: `q/T_Q=o(q)` nach (W8). Man braucht Q auf einer erheblich feineren Skala oder Q-gap mit festem Abstand. Umgekehrt ist es nach (W8) numerisch möglich, dass `Θ(q/T_Q)` verschiedene fehlende `j`-Werte benutzt werden, da `q/T_Q=O(h)`. Die Rechteckbeschränkung allein liefert daher in W4 keinen Faktor `o(1)`.

Nr. 229 und 241 beruhen auf dem normierten Typ, dessen Unterwert bei `h≫√q` gegen null geht. W1–W8 verlangen keinen positiven Unterwert für diesen Typ; sie benutzen einzig die Auswahl aus Nr. 215/242 und die gemeinsame Lage aller Paarzeugen. Nr. 237/238 bleiben für `C<6` der stärkere Weg.

### 5.3 Eine zweite, gröbere Folgerung in der Sprache von Nr. 236 (C)

Zur Einordnung in Fables Lemma O lässt sich auch die notwendige Orientierungsmischung `μ₄(V)` quantitativ angeben. Für jeden Viererwürfel `W` sei `B_o(W)` der V-Überschuss der Orientierung `o`. Wähle eine Orientierung mit maximalem `B_o`; `E(W)=Σ_o B_o(W)−max_o B_o(W)`. Mindestens eines der beiden Enden jedes windschiefen Paars liegt außerhalb dieser Maximalorientierung, denn die beiden Orientierungen sind verschieden.

Zu einer festgelegten Fläche `F⊂W` gehören höchstens vier Gruppen `γ` in diesem `W` (zwei Wahlmöglichkeiten für die gemeinsame Richtung, zwei für die Reihenfolge der Außendimensionen), je höchstens `q−1` Zeugen. Jede außerhalb der Maximalorientierung liegende V-Fläche kostet mindestens `q−h−1` Überschuss. Wegen Umkehrbarkeit der geordneten Paare ist daher

$$P\le \frac{8(q-1)}{q-h-1}\sum_W E(W).$$

Es gilt `Σ_W Σ_o B_o=binom(q,2)R_V` und `Σ_WE(W)=(1−1/μ₄(V))binom(q,2)R_V`. Hieraus und aus Nr. 242:

$$1-1/\mu_4(V)\ge \frac{w}{2(1-w)}-o(1),\qquad
\mu_4(V)\ge \frac{2(1-w)}{2-3w}-o(1).\tag{W9}$$

Insbesondere würde auch `μ₄(V)=1+o(1)` als unabhängige Zusatzannahme Nr. 243 entscheiden. Dies ist eine explizite quantitative Fassung von „Teilung heißt μ₄>1“ aus Fable §4, keine Verbesserung des allgemeinen Lemma O. Nr. 237 kontrolliert `μ₃(V)` (über freie Dreierwürfel), nicht `μ₄(V)`.

## 6. Abbruchregel: Der exakt noch fehlende Schritt (Skizze)

Der tragende neue Schritt ist abgeschlossen: (W4) bilanziert die Zeugen gegen das Moment der kleinen Flächen und die **zeugenneutrale** gemischte parallele Belegung. Ein unbedingter Abschluss würde jetzt eine Aussage über die Kopplung der beiden Orientierungsfamilien `ij` und `il` in denselben Viererwürfeln benötigen. Konkret wäre auf Fensterfolgen die quantitative Dünnheit Q oder auch nur Q-gap nachzuweisen. Das wäre eine eigenständige geometrische oder kombinatorische Schranke auf Platzierungen (unabhängig von der späteren Ein-Punkt-Schichtauswahl). Die bekannte Dünnheit von Nr. 232 ist auf der falschen Skala, und der freie Dreierwürfel vergleicht die Partner nicht, weil ihre festen `k`-Werte verschieden sind. Die in W8 erzwungene Mindestgröße von `T_Q` zeigt zudem, weshalb die Zahl der fehlenden Werte nicht einfach gegen den erforderlichen Partnergrad ausgespielt werden kann.

Genau an dieser Stelle fehlt die zusätzliche Struktur: eine Kontrolle der **gemischtorientierten Blockprofile unter der V-gewichteten Ziehung**, oder alternativ eine Schranke für `μ₄(V)` aus der Einkarten-Verträglichkeit über mehrere Außenrichtungen. Die reine Bilanz beschränkt nicht, ob die vielen an einer Querfläche befestigten Ausgangsflächen in *anderen* Außenrichtungen gleichzeitig die noch verlangten Schichten bedienen können. Sie ist mit der Größenordnung `P=Θ(q²R)` vereinbar, sofern (W6) erfüllt werden kann; das ist keine Realisierung dieser Größenordnung. Die Fable-Relaxation Nr. 239 ist wegen der rollengetrennten Vorräte pro Karte dafür kein Gegenmodell. Ich habe weder eine solche Einkarten-Realisierung noch die geforderte Profilobergrenze bewiesen. Ich breche hier nach der neuen bedingten Schranke ab; keine Behauptung über alle Fensterfolgen, insbesondere keine Aussage bei `N₁` außerhalb seiner kontrollierten Fälle.

## 7. Offene Punkte

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| W1–W4: Momenten- und Quantilsobergrenze für P | C | unabhängige Gegenlese, insbesondere eindeutige Paarzuordnung und Trennung der beiden Richtungen in (2a) |
| Q oder Q-e ⇒ P=o(q²R) ⇒ Ausschluss unter Nr. 242 | C (bedingt) | Q bzw. Q-e aus der Einkarten-Struktur beweisen; N₁ muss verfügbar sein |
| Q-gap ⇒ K13 mit festem Abstand | C (bedingt) | gemischtorientierte Blockstatistik mit der Schranke aus Q-gap und der richtigen ε-Quantifizierung |
| W6–W7: positivanteilige Häufung auf Skala q/T_Q bzw. q²/T_Q | C | Gegenlese; eine neue unabhängige Profilobergrenze, die dieser Skala widerspricht |
| W8: T_Q≥(2w−o(1))q/h | C | Gegenlese der Cauchy-Zählung über beide Querorientierungen |
| W9: quantitatives μ₄(V)>1 | C | Gegenlese; obere μ₄-Schranke aus der gleichzeitigen Bedienung der Außenrichtungen |
| P=o(q²R) oder K13 ohne Zusatzannahme an die Blockprofile | Skizze | Kontrolle der gemischtorientierten Profile deutlich unter der Nr.-232-Kappe oder eine andere Einkarten-Struktur |
| Modell in einer Karte mit allen Richtungen in beiden Rollen und P=Θ(q²R) | Skizze | vollständige gleichzeitige Schichtbedienung und Überschussabrechnung in einer Karte; kein Modell geliefert |
| Entfernen der N₁-Voraussetzung für √q≪h=o(q) und T=o(q) allein | Skizze | B1 deckt Th²=o(q²) ab; außerhalb dieses Bereichs neue N₁-Kontrolle nötig |

---

**Hinweis der Abnahme (Nachtrag 73):** Gegengelesen von Claude Opus in [`R3_TQ_GEGENLESE_WINDSCHIEF_OPUS.md`](R3_TQ_GEGENLESE_WINDSCHIEF_OPUS.md). Nr. 244–246 tragen als bedingte Aussagen, Textkorrekturen K1–K11 dort. Wichtig: Bei Q-gap werden `α, η` vor `ε` gewählt (K6). Lemma O gibt schon `μ₄(V) ≥ 6w`, stärker als (W9) für `C < 10,61` (K10).
