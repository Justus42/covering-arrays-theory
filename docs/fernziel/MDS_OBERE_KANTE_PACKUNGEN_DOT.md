Außerhalb der Stufen, ungeprüft, kein Status.

# Obere MDS-Kante: Halbkreuz-Kachelung und gemeinsamer Packungstest

26.12.2026 · Ein Ziel: Fortsetzung von Nr. 405, nichtlineare MDS-Codes der Länge \(p+2\), Stärke \(p-2\), Abstand 5. Keine Änderung am Repo, kein Lean.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Die lokalen Bedingungen sind bei \(p=7\) gemeinsam widersprüchlich.** Es genügen die 210 Gewicht-5-Wörter durch ein festes Spaltenpaar um einen Codepunkt. | Herleitung + vollständige endliche Rechnung, zwei verschiedene Endtests | Beliebige Codes \((9,7^5,5)_7\); keine Gruppenaffinität nötig |
| Eine einzige gruppenaffine Hülle liefert eine Halbkreuzpflasterung von \(\mathbb Z^{p-1}\); eine Gitterpflasterung führt zum Widerspruch. | Hergeleitet | Primzahlen \(p\ge7\), V1 auf die Corrádi-Vermutung zurückgeführt |
| **Eine lineare doppelte Punktierung genügt bereits** zum Ausschluss von C. | Hergeleitet | Primzahlen \(p\ge7\), mit Segre und Nr. 357 |
| Bei \(p=7\) ist der Ein-Hüllen-Fall zusätzlich durch einen kleinen Viererschnitttest ausgeschlossen (20 von 20 normierten Schnitten affin). | Hergeleitet + nachgerechnet | unabhängig vom allgemeinen Packungstest |
| Die globale Kantenschranke für gruppenaffine Hüllen sinkt von \(p+2\) auf \(p+1\). | Hergeleitet | alle Primzahlen \(p\ge7\) |
| Die Viererschnittmethode kann nicht einfach auf \(p=11\) übertragen werden: nichtaffine Summen-Null-Schnitte sogar mit zwei zusätzlichen orthogonalen Spalten. | Nachgerechnet an konkretem Zeugen | \(p=11\), Fables Fünfeck |
| V1 und die gesamte obere Kante für \(p\ge11\) | Offen | kein Ausschluss behauptet |

**Wichtigster Befund:** Der p=7-Ausschluss benötigt weder Linearität noch eine einzige gruppenaffine Hülle, weder Satz K noch Rédei, noch die Klassifikation aller MDS-Codes. Der bekannte Fall wird durch einen lokalen, körperfreien Test entschieden. Zwei unabhängig formulierte vollständige Endtests schließen je 16 752 Matrizen in zwei Symmetrietypen aus. Der Fall p=7 als Nichtexistenzsatz selbst ist nicht neu (KKÖ 2015, Cor. III.8); die heutige Beweisroute ist der Gegenstand dieses Berichts. Die eigene Herleitung und der Prüfer sind noch nicht gegengelesen.

## 0. Eingänge und Lesestand

Gelesen auf main, 26.12.2026:

- [MDS_OBERE_KANTE_RELATIONEN_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_OBERE_KANTE_RELATIONEN_DOT.md), Blob 1a8bb5ea76e52eacc8594e8ac6e937d955f6f150, §§2–6.
- [GEGENLESE_OBERE_KANTE_NEON.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/GEGENLESE_OBERE_KANTE_NEON.md), Blob 08483a3e22d8e2320d9026713f6629180f455fb5.
- [R4_MDS_MOONSHOT_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R4_MDS_MOONSHOT_FABLE.md), Blob ee640d85146db1b03c0af85e997f692e8113c5e9, §§3.6–3.8.
- Satz K, Nr. 357, [Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-23-000114&version=1), in Teil 1/2 ausschließlich für die Nichtexistenz eines linearen Codes der Stärke 4 mit \(p+2\) Spalten.
- [Segre, Ovals in a finite projective plane (1955), Satz I](https://doi.org/10.4153/CJM-1955-045-x), wie in Nr. 405 §4 übernommen.
- [Kokkala–Krotov–Östergård, On the Classification of MDS Codes, arXiv:1411.5822](https://arxiv.org/pdf/1411.5822), Cor. III.8 im Volltext S. 6 gelesen: q=5,7, Dimension mindestens 2, Abstand größer 2, Länge höchstens q+1. Damit ist der heutige Spezialfall der Nichtexistenz bereits bekannt. Keine Prioritätsbehauptung für die heutige Methode.

Notation wie zuvor: \(C\) ist ein hypothetischer Code der Länge \(p+2\), \(E_i=C^{(i)}\), \(F_{ij}=C^{(ij)}\) und \(L_{ij}\) die lateinische Hülle der doppelten Punktierung, nach T1 in Fables §3.6. Jede Punktierung in bis zu vier Spalten bleibt injektiv. Gruppenaffin heißt Isotopie zum Summen-Null-Code über \(\mathbb F_p\). Das Alphabet wird bei Bedarf je Spalte umbenannt.

## 1. Teilfrage 1: Eine einzige Hülle

### 1.1 Fourierlemma für eine Kodimension-eins-Teilmenge

[Hergeleitet] Sei \(W\) ein linearer Raum über \(\mathbb F_p\), \(A\subset W\), \( |A|=|W|/p\). Sei \(\mathcal D\) eine Menge von nichtnull Richtungen in \(W\), derart dass jede Gerade parallel zu einer Richtung in \(\mathcal D\) höchstens einen Punkt von \(A\) trifft. Wegen der Mächtigkeit trifft jede solche Gerade genau einen Punkt. Für \(f=1_A\) und jede solche Richtung \(v\) gilt

\[
\sum_{b\in\mathbb F_p} f(w+bv)=1.
\]

Fouriertransformation über der additiven Gruppe von \(W\) zeigt bei jeder Frequenz \(\ell\in W^*\setminus\{0\}\):
\[
\widehat f(\ell)\sum_{b\in\mathbb F_p}\exp(2\pi i b\ell(v)/p)=0.
\]
Insbesondere verschwindet \(\widehat f(\ell)\) bei \(\ell(v)=0\). Da \(f\) nicht konstant ist, gibt es eine nichtnull Frequenz \(\ell\) im Träger, die auf keiner Richtung in \(\mathcal D\) verschwindet. Diese Aussage betrifft zunächst nur eine lineare Ersatzmenge \(\ker\ell\) (nicht automatisch \(A\)).

### 1.2 Eine lineare doppelte Punktierung reicht

[Hergeleitet] Angenommen, \(F_{ab}\) ist **in den Karten einer gruppenaffinen Hülle** linear (nach Normierung eines Codeworts auf 0). Dann liegt \(F_{ab}\) in \(H=\{\sum x_i=0\}\subset\mathbb F_p^p\). Die zweite unabhängige Paritätsgleichung sei \(\sum \lambda_i x_i=0\). Wegen Mindestabstand 3 sind die \(p\) Koeffizienten \(\lambda_i\) paarweise verschieden, also alle Elemente von \(\mathbb F_p\).

Die fehlende Spalte a liefert eine Färbung von \(F_{ab}\) mit \(p\) Farben, die auf jeder Geraden in Minimalgewichtsrichtung 3 jede Farbe genau einmal annimmt (sonst hätte die Punktierung \(E_b\) Abstand höchstens 3). Betrachte den Indikator einer Farbklasse. Nach §1.1 sind seine nichtkonstanten Fourierfrequenzen durch Vektoren \(\mu=(\mu_i)\) modulo \(\langle\boldsymbol1,\lambda\rangle\) dargestellt, für die keine drei Spalten von
\[
\begin{pmatrix}1&\cdots&1\\\lambda_1&\cdots&\lambda_p\\\mu_1&\cdots&\mu_p\end{pmatrix}
\]
abhängig sind: jede Dreiermenge trägt genau eine nichtnull Minimalgewichtsrichtung, und die Frequenz muss darauf nichtnull sein.

Füge den Punkt \((0,0,1)\) hinzu. Mit ihm und zwei Graphpunkten entsteht wegen der verschiedenen \(\lambda_i\) nie ein kollineares Tripel. Man erhält ein Oval in \(PG(2,p)\), das nach Segre auf einem nichtsingulären Kegelschnitt liegt. Dessen Gleichung in Koordinaten \(X,Y,Z\) hat wegen \((0,0,1)\) keinen \(Z^2\)-Term. Auf den Graphpunkten lautet die Gleichung
\[
A+B\lambda+C\lambda^2+(D+E\lambda)\mu=0.
\]
Falls \(E\ne0\), gibt es eine Stelle \(\lambda_0\) mit \(D+E\lambda_0=0\). Da der Graph alle \(\lambda\) enthält, müsste dann die gesamte Gerade \(Y=\lambda_0 X\) auf dem Kegelschnitt liegen, ausgeschlossen. Also \(E=0\), \(D\ne0\) (sonst wäre das Polynom in \(\lambda\) identisch null), und \(\mu\) ist ein quadratisches Polynom in \(\lambda\), mit nichtnull quadratischem Koeffizienten (sonst wäre die Frequenz null).

Damit liegen **alle** möglichen nichtnull Fourierfrequenzen jeder Farbklasse auf derselben eindimensionalen Frequenzgeraden, erzeugt von \((\lambda_i^2)_i\) modulo \(\boldsymbol1,\lambda\). Durch Fourierinversion ist der Indikator auf den Fasern der zugehörigen linearen Form konstant. Eine Farbklasse hat genau die Größe einer Faser; sie ist deshalb eine einzige Faser. Durch eine Bijektion der Farbsymbole wird die Erweiterung \(E_b\) linear. Wie in Nr. 405 §4 führt die verbleibende Spalte b mit §1.1 (Richtungen Gewicht 4) dann zu einer linearen Erweiterung der Länge \(p+2\), Dimension \(p-2\), Abstand 5. Das gewöhnliche lineare Dual hat Dimension 4 und ist nach Satz K unmöglich.

Die Annahme der gemeinsamen Karten ist bei einer linearen beziehungsweise affin-linearen doppelten Punktierung redundant: Wenn \(F_{ab}\) in irgendwelchen Karten linear ist, hat ihre Rang-2-Paritätsmatrix \(p\) verschiedene Spaltenrichtungen; die einzige fehlende Richtung in \(PG(1,p)\) bestimmt eine nichtnull Zeilenkombination ohne Nullkoeffizienten. Das Urbild der fehlenden Syndromrichtung ist genau \(F_{ab}\cup\{\text{Löcher}\}\): ein Nichtnullsyndrom ist genau dann durch einen Fehler vom Gewicht 1 erreichbar, wenn es auf einer vorhandenen Spaltenrichtung liegt. Somit kann man in diesen Karten die eindeutige Hülle durch skalare Koordinatenänderungen auf Summen-Null normieren und dabei \(F_{ab}\) linear lassen.

**Fazit:** Eine einzige affine doppelte Punktierung ist schon zu viel. Es braucht keinen dritten Stern, falls man diese Linearität aus einer Hülle erhält.

### 1.3 Der allgemeine Engpass ist eine alte Kachelvermutung

[Hergeleitet] Sei \(L_{ab}=H=\{\sum x_j=0\}\). Der Raum \(H\) ist über die Basis \(e_j-e_p\), \(j=1,\ldots,p-1\), isomorph zu \(\mathbb F_p^{p-1}\). Definiere \(S=\{0,e_1-e_p,\ldots,e_{p-1}-e_p\}\subset H\). Dann gilt die eindeutige additive Zerlegung
\[
H=F_{ab}\oplus S.
\]
Denn eine Kollision \(f+s=f'+s'\) mit \(s\ne s'\) gäbe \(f-f'=s'-s\) vom Gewicht 2, ausgeschlossen. Die beiden Mächtigkeiten multiplizieren sich zu \(|H|\).

Umgekehrt ist jedes Komplement von \(S\) in \(H\) ein Abstand-3-Code. Eine Kollision verbietet zunächst die Differenzen \(e_i-e_j\). **Für die Umkehr muss man alle Nichtnullvielfachen verbieten.** Das folgt für Primzahl \(p\) aus dem folgenden Charakterargument: Aus der Faltung \(1_F*1_S=1\) folgt an jeder nichtnull Frequenz \(\ell\) im Träger von \(1_F\), dass \(\sum_{s\in S}\zeta^{\ell(s)}=0\). Da \(|S|=p\), sind die \(\ell(s)\) sämtliche p Werte je einmal (Irreduzibilität von \(\Phi_p\)); folglich gilt dieselbe Faltung für \(bS\) mit jedem \(b\ne0\). Nun sind alle Nichtnullvielfachen \(b(e_i-e_j)\) verboten. Gewicht 1 ist in \(H\) ohnehin unmöglich. Die Größe des Komplements ist \(p^{p-2}\), also MDS.

Zusätzlich sind sämtliche nichtnull Fourierfrequenzen von \(1_F\) durch Permutationen der p Koeffizienten dargestellt: \(\ell(e_j-e_p)\) muss alle Nichtnullwerte durchlaufen. Ihre Summe ist null, daher verschwinden sie auf dem Wort \(\boldsymbol1\) (das wegen Charakteristik p selbst in H liegt). Fourierinversion zeigt somit: \(F+\boldsymbol1=F\). Diese Periodizität allein ist schwächer als Linearität.

Hebt man die eindeutige Zerlegung modulo \(p\) nach \(\mathbb Z^{p-1}\), ergibt sich eine Pflasterung durch das Halbkreuz \(\{0,\mathbf e_1,\ldots,\mathbf e_{p-1}\}\) mit Zentren in der Urbildmenge von \(F_{ab}\). Wenn diese Pflasterung eine Gitterpflasterung ist, ist die Urbildmenge ein Gitter (bei 0 als Zentrum); ihr Bild modulo \(p\) ist ein Unterraum und \(F_{ab}\) linear. §1.2 schließt \(C\) aus.

[Übernommen, Primärquellen gelesen] Das ist der Gegenstand der **Corrádi-Vermutung**, in der Form bei Peter Horak und Dongryul Kim, [50 Years of the Golomb–Welch Conjecture, arXiv:1706.03589v3](https://arxiv.org/pdf/1706.03589), S. 10–11, Conjectures 36/37 und Theorem 41. Für die Halbkreuzgröße 7 wird dort Gitterstarrheit angegeben. In [Polynomial Method in Tilings, arXiv:1603.00051](https://arxiv.org/pdf/1603.00051), §5, Corollary 33, gilt sie für alle erzeugenden Primzahlkacheln bis Größe 7. Der 2018er Überblick weist auf Szabós frühere rechnerische Bestätigung in der Gruppensprache hin. Eine gezielte Suche nach einem allgemeinen Satz einschließlich p=11 lieferte keinen neueren Nachweis; dies ist keine erschöpfende Prioritätsprüfung. **Nicht** genügt die schwächere Aussage, dass irgendeine Gitterpflasterung existiert, oder dass jede Pflasterung periodisch ist. Hier muss gerade das vorliegende Zentrumssystem ein Gitter sein.

Damit ist V1 für jede Primzahl, für die Corrádis Halbkreuzvermutung trägt, hergeleitet; insbesondere für 7. Für größere Primzahlen ist das keine unbedingte Antwort. Um die genaue Stärke einzuordnen: Das Zwischenziel "jede MDS-Teilmenge des Summen-Null-Raums in Länge p ist linear" beinhaltet das entsprechende endliche Halbkreuzproblem. V1 selbst ist schwächer, weil sie nur die **zweimal erweiterbaren** Komplemente betrifft. Ich habe keinen Schluss von einem Komplement auf eine zweite gruppenaffine Hülle für sämtliche Primzahlen gefunden.

### 1.4 Kleine eigene Kontrolle bei p=7; warum nicht einfach p=11?

[Hergeleitet] Hat ein MDS-Code der Länge \(n\ge4\), Dimension \(n-2\), Abstand 3 die Summe seiner Koordinaten konstant, und sind alle seine Viererabschnitte affin, ist er selbst affin. Schreibe die letzten zwei Koordinaten als Funktionen \(f,g\) der \(n-2\) freien Koordinaten. Fixiere alle bis auf zwei freie Koordinaten. Der Viererabschnitt mit den beiden Ausgabekoordinaten ist ein Stärke-2-OA auf vier Spalten, mit konstanter Summe. Gibt es dort nur affine Lösungen, so ist \(f\) auf jeder zweidimensionalen Koordinatenfläche affin. Die erste Differenz in einer beliebigen Koordinate ist unabhängig von anderen Koordinaten und unabhängig vom Wert in dieser Koordinate; daher ist \(f\) global eine affine lineare Funktion. Wegen der Summenbedingung gilt dasselbe für \(g\).

[Nachgerechnet, vollständig] four.py: nach Verschieben der Ausgabekarte und der Summenkonstante ist jede Viererfläche von der Form \((x,y,f(x,y),-x-y-f(x,y))\), \(f(0,0)=0\). Für jede Zeile x werden alle Permutationen \(r(y)\) gewählt, für die \(y+r(y)\) ebenfalls eine Permutation ist. Die Spaltenbedingungen erzwingen, dass \(f\) und \(x+y+f\) in jeder Spalte Permutationen sind. Die letzte Paarprojektion (beide Ausgaben) ist bijektiv genau dann, wenn \(f\) auf jeder Gegendiagonalen \(x+y=z\) eine Permutation ist. Die Rekursion enumeriert jede Zeile und verwirft ausschließlich Verletzungen dieser drei Injektivitäten. Ergebnis: p=5 genau 6 normierte Tafeln, alle affin; p=7 **20 Tafeln, alle affin**. Somit folgt §1.2 bei p=7 auch ohne den übernommenen Halbkreuzsatz.

[Nachgerechnet, Gegenprobe] p=11: Fables Fünfeck-Konstruktion (wie in Nr. 405, Prüfer pentagon() verwendet) liefert 1331 Wörter der Länge 5 in der Summen-Null-Hyperfläche. Hier ist \(z=3\) von Ordnung 5, \(P=(1,3,9,5,4)\), \(Q=(1,4,5,9,3)\). Es werden die Wörter \(w\) mit \((P\cdot w)(Q\cdot w)=0\), dem ersten Wert null oder Quadrat, dem zweiten null oder Nichtquadrat gewählt. Fixiert man je eine Koordinate auf 0, entstehen fünf Stärke-2-OAs der Länge 4, alle nichtaffin in diesen Summenkarten. Es gibt je 88 Transversalen, 4 Auflösungen und **3 ungeordnete Paare orthogonaler Auflösungen**. Eine solche Paarung ergänzt den jeweiligen Viererabschnitt um zwei weitere Spalten zu einem Stärke-2-OA mit sechs Spalten, ohne dessen Summenrelation auf den ersten vier Spalten zu zerstören. pent.py prüft alle Paarprojektionen und zählt die Transversalen und Auflösungen exakt. Damit scheitert selbst die lokale Verschärfung "der Viererschnitt muss um zwei Spalten erweiterbar sein" als allgemeiner Linearitätstest bei p=11.

## 2. Teilfrage 2: Abzählung und globaler Relationsraum

[Hergeleitet] Für eine lateinische Hülle \(L\) mit p Spalten und Stärke \(p-1\) bedeutet ein nichtnull Element des separablen Relationsraums \(V(L)\) nach Nr. 405 §3, dass alle p Komponenten bijektiv sind. Deren Summen-Null-Code enthält L und hat dieselbe Größe, also ist L gruppenaffin. Umgekehrt liefert eine gruppenaffine Hülle eine solche Relation. Daher gilt exakt: nicht gruppenaffin \(\Longleftrightarrow V(L)=0\).

Aus \(F_{ij}\subset L_{ij}\) folgt aber nur \(V(L_{ij})\subset V(F_{ij})\); aus dem Nullraum der Hülle folgt kein Nullraum der kleineren Menge und erst recht kein positiver Relationsrang einer benachbarten Hülle. Auch die oberen Schranken \(\dim V(E_i)\le2,\ \dim V(C)\le3\) liefern keine Untergrenze. In der abstrakten Relaxation aus diesen Rängen und dem Hüllengraphen ist die leere Kantenmenge mit sämtlichen Relationsräumen null zulässig. Das ist kein Codezeuge, sondern zeigt die fehlende Information in der gewünschten Abzählung.

Es ergibt sich immerhin eine schärfere **globale** Schranke, unabhängig von Teil 1.

**Satz G.** Für Primzahlen p≥7 muss die Anzahl gruppenaffiner Hüllen höchstens \(p+1\) sein.

[Hergeleitet] Sei \(\Gamma\) der Hüllengraph. Nr. 405 liefert \(\Delta(\Gamma)\le2\) und \(\dim V(C)\le3\). Bei \(p+2\) Kanten hätte jede der \(p+2\) Ecken Grad genau 2. Die jeweilige affine Hülle liefert eine Relation auf \(C\), mit genau den zwei Nullkomponenten an den Enden ihrer Kante (Normierung am selben Codewort). An jeder Ecke i verschwinden zwei nichtproportionale Relationen, während eine dritte Relation, deren Kante i nicht berührt, an i eine Bijektion ist. Die ersten beiden sind unabhängig, die dritte nicht in deren Spann. Also hat \(V(C)\) Dimension genau 3, und das Bild der Komponentenabbildung
\[
V(C)\longrightarrow \{f_i:\mathbb F_p\to\mathbb F_p,\ f_i(0)=0\}
\]
hat an jeder Koordinate Rang genau 1. Es wird jeweils von einer Bijektion erzeugt.

Wähle nun diese Bijektionen als gemeinsame Symbolkarten. Drei unabhängige Relationen werden darin zu drei linear unabhängigen linearen Gleichungen: ihr Rang ist 3, weil ein Nullvektor der Koeffizientenmatrix genau eine Nullrelation des Funktionenraums wäre. Es gilt also \(C\subset W\) mit \(W\) einem linearen Raum der Dimension \(p-1\). Da \(|C|=p^{p-2}\), ist C darin von Dichte \(1/p\). Auf jeder Geraden einer Richtung von Gewicht höchstens 4 trifft C höchstens einmal. §1.1 liefert einen linearen Kern in W der Dimension \(p-2\), in dem keine nichtnull Richtung von Gewicht ≤4 liegt. Dies ist ein linearer MDS-Code mit den verbotenen Parametern; sein Dual widerspricht Satz K. Damit kann der Hüllengraph nicht vollständig aus Kreisen bestehen, und er hat höchstens \(p+1\) Kanten.

Insbesondere müssen bei p=11 mindestens 66 statt 65, bei p=13 mindestens 91 statt 90 Hüllen nicht gruppenaffin sein. Das ist keine untere Schranke für die Zahl gruppenaffiner Hüllen. Die Zählrichtung der Teilfrage 2 bleibt offen; insbesondere sind keine tatsächlichen nichtgruppenaffinen oberen-Kanten-Codes konstruiert worden.

## 3. Teilfrage 3: vollständiger lokaler Test bei p=7

### 3.1 Reduktion auf ein Spaltenpaar

[Hergeleitet] Der folgende Test benötigt ausschließlich Abstand 5, Index 1 und die Paarregel von Lemma T (ungerade Ordnung). Zur Kontrolle dieser übernommenen Regel sei E eine einfache Punktierung der Länge \(p+1\), Größe \(p^{p-2}\), Abstand 4. Für w im Abstand ≥2 seien die Abweichungspaare der Abstand-2-Codewörter gezählt durch \(m\). Sie sind disjunkt. Mit \(Y\) als Menge dieser w gelten
\[
|Y|=|E|p^2(p-1),\quad
\sum_Y m=|E|\binom{p+1}{2}(p-1)^2,\quad
\sum_Y m(m-1)=6|E|\binom{p+1}{4}(p-1).
\]
Der letzte Ausdruck zählt geordnete Abstand-4-Codewortpaare und ihre sechs Zwischenwörter; die Zahl der Abstand-4-Nachbarn pro Codewort ist \(\binom{p+1}{4}(p-1)\) (nach Fixierung der anderen \(p-3\) Spalten). Für \(u=p+1-2m\) folgt im Mittel \(u(u-2)=0\). Da p ungerade ist, ist u gerade und nichtnegativ; jeder Summand ist nichtnegativ. Somit ist \(u\in\{0,2\}\) punktweise. Dies ist genau T aus Fables §3.6.

Normiere ein Codewort auf 0. Fixiere zwei Spalten a,b; die restlichen sieben seien 0,…,6. Für jede Dreiermenge \(T\) der sieben ist die Fünfermenge \(S=\{a,b\}\cup T\) Träger **genau sechs** Nichtnullwörter: Fixiere die vier Spalten außerhalb von S auf 0. Stärke 5 liefert p=7 Wörter; alle außer dem Nullwort haben wegen Mindestabstand 5 genau diesen Träger. Zwei solche Wörter unterscheiden sich in allen fünf Symbolen, und jede Koordinate durchläuft die sechs Nichtnullsymbole genau einmal.

Es sind insgesamt \(\binom73\cdot6=210\) feste Gewicht-5-Wörter. Für \(s,t\) in den sechs Nichtnullsymbolen der Spalten a,b definiere
\[
M_{s,t}=\{T: \text{das Fünferwort mit Symbol }s\text{ in a hat Symbol }t\text{ in b}\}.
\]
Jede Zeile (festes s) und jede Spalte (festes t) partitioniert die 35 Dreiermengen in sechs Teile. Für jedes T ist die Zuordnung \(s\mapsto t\) eine beliebige Permutation, **nicht** als Multiplikation, Translation oder gemeinsame Symbolkarte eingeschränkt.

Für festes \((s,t)\) betrachte das vollständige Wort x mit diesen zwei Nichtnullsymbolen und sonst 0. Sein nächster Codepunkt ist 0 im Abstand 2. Jedes Codewort im Abstand 3 von x muss Gewicht 5 haben, in a,b mit x übereinstimmen und auf genau einem T zusätzlich Nichtnullsymbole tragen: Der Dreiecksabstand zu 0 ist höchstens 5 und wegen Codeabstand mindestens 5; Gleichheit liefert die Aussage. Deshalb ist \(M_{s,t}\) ein partielles Steiner-Tripelsystem auf den sieben gewöhnlichen Spalten. Zwei Dreiermengen mit gemeinsamem Paar würden zwei Abstand-3-Wörter zu x mit Abstand höchstens 4 zueinander liefern.

Für eine gewöhnliche Spalte i punktieren wir x in i und wenden die Paarregel an. Das Abweichungspaar \(\{a,b\}\) gehört zum Nullwort. Alle anderen Paare kommen von Abstand-3-Codewörtern zu x, die zusätzlich an i abweichen; andernfalls lägen zwei Codewörter im Abstand höchstens 4. Somit entsprechen die anderen Paare genau den Tripeln von \(M_{s,t}\) durch i. Von den \(p+1=8\) Spalten bleiben 0 oder 2 ungepaart. Das Tripelgradmaß an i ist daher 3 oder 2. Anders ausgedrückt, der Leave-Graph auf den sieben Spalten ist von Grad 0 oder 2 an jeder Ecke. Diese Kopplung gilt für alle 36 Zellen gleichzeitig.

### 3.2 Vollständige Matrizenaufzählung

[Nachgerechnet] registry.py verwendet Bitmasken der 35 lexikographisch nummerierten Tripel.

1. Enumeriere alle paar-disjunkten Tripelsysteme auf sieben Ecken mit jedem Grad 2 oder 3. Es gibt **420 mit 5 Tripeln, 210 mit 6, 30 mit 7**. Andere Größen sind ausgeschlossen durch \(\sum_i\deg(i)=3|M|\) und \(2\le\deg(i)\le3\).
2. Partitioniere alle 35 Tripel in sechs solche Systeme (exakte Überdeckung). Es gibt **3360** ungeordnete Partitionen; alle haben Größenprofil (5,5,5,6,7,7). Damit sind reine Zeilenbedingungen verträglich. Beispiel für eine zulässige Partition steht als erste Zeile der ersten Matrix in der Referenzausgabe.
3. Die Gruppe \(S_7\) wirkt durch Umbenennung der gewöhnlichen Spalten. Die Bahnaufzählung über die sechs Nachbartranspositionen (die \(S_7\) erzeugen) liefert **zwei Bahnen zu je 1680 Partitionen**. Die beiden Vertreter sind in der Referenz als sechs Bitmasken angegeben.
4. Normiere eine beliebige Zeile der Matrix (ein s-Symbol) auf einen dieser beiden Vertreter, und permutiere die t-Symbole so, dass die sechs Teile des Vertreters aufsteigend geordnet sind. Alle übrigen s-Symbole können beliebig umbenannt werden, daher werden die übrigen fünf Zeilen aufsteigend sortiert. Keine andere Symmetrie wird angenommen.
5. Enumeriere alle zulässigen weiteren Zeilen (1228 bzw. 1231 in den beiden Fällen). Eine Zeile ist eine Permutation einer der 3360 Partitionen. Sie muss mit der ersten Zeile in jeder Spalte in einer gemeinsamen vollständigen Partition vorkommen. Für alle Spalten wird während der Suche die Schnittmenge der zulässigen vollständigen Partitionen gespeichert. Jede weitere Zeile muss mit den bisherigen Zellen derselben Spalte disjunkt sein und diese Schnittmenge nichtleeren lassen.
6. Ergebnis **je 16 752 vollständige 6×6-Matrizen**. Jede wird anschließend nochmals direkt geprüft: zwölf Zeilen-/Spaltenpartitionen gehören zur Liste, und für jedes Tripel ist die Zuordnung der sechs s- zu sechs t-Symbolen eine Permutation. Die reduzierte Liste enthält keine Wiederholungen in der sortierten Darstellung. Der Prüfer gibt SHA256 der beiden vollständig generierten Register und die erste Matrix je Typ aus.

**Vollständigkeit:** Jedes echte lokale Modell erzeugt eine solche Matrix; die Normalisierung verwendet nur Umbenennungen tatsächlicher Spalten oder Symbole. Die Rekursion verwirft ausschließlich Zeilen, die mit einer bereits festgelegten Zelle kollidieren, deren Spaltenpartition kein Element mehr im vollständigen Register hat, oder zu wenige restliche Zeilen zulässt. Insbesondere keine Bedingung an zyklische Shifts. Die Matrizen sind zunächst noch mit den abstrakten Raum-Bedingungen verträglich; insbesondere demonstrieren sie, warum die einzelne Viererpackung und die Leave-Gradzahlen allein nicht ausreichen.

### 3.3 Der fehlende gemeinsame Symboltest

[Hergeleitet] Fixiere eine der sieben gewöhnlichen Spalten i. Die 15 Tripel \(T\ni i\) tragen je sechs Wörter, parametrisiert durch s. Deren tatsächliche i-Symbole müssen eine Färbung der folgenden 90 Knoten mit sechs Farben bilden:

- Knoten \((T,s)\), \(i\in T\), \(s\in\{1,\ldots,6\}\).
- Für jedes T bilden die sechs Knoten eine Clique: Wörter desselben Trägers müssen in jeder der fünf Spalten verschieden sein.
- Für jede gewöhnliche Spalte \(j\ne i\) und festes s bilden die fünf Knoten mit \(T\supset\{i,j\}\) eine Clique. Bei zwei verschiedenen T ist der Vereinigungs-Träger sechs Spalten groß. Übereinstimmung in a und i würde Abstand höchstens vier liefern.
- Dieselbe Clique für festes t: Übereinstimmung in b und i ist ebenfalls unzulässig. Für jedes T ist der zu t gehörende s-Wert durch die vollständige Matrix eindeutig gegeben.

Das sind direkte Konsequenzen aus **denselben** Viererpackungen für alle vier Spalten \(a,b,i,j\), nicht unabhängige Kopien einer Packung. Alles, was wir für den Widerspruch brauchen, ist eine solche 6-Färbung **für jede Spalte i einzeln**. Die zusätzlich nötige Verträglichkeit der verschiedenen i-Färbungen wird noch nicht verwendet.

[Nachgerechnet, vollständig] Zwei verschiedene Endtests auf jeder der 33 504 Matrizen:

- matrix_color.cpp: direkte exakte Graphfärbung. Die erste Sechserclique wird wegen freier Umbenennung der sechs Symbole auf Farben 0,…,5 festgesetzt. Es wählt jeweils den noch ungefärbten Knoten mit größter Sättigung, dann größtem restlichen Grad, und versucht sämtliche nichtverbotenen Farben. Ein Knoten ohne verfügbare Farbe verwirft den Zweig. Jede positive Zwischenfärbung wird gegen alle Kanten geprüft.
- matrix_cover.cpp: unabhängiger kombinatorischer Test der Einzelfarbklassen. Eine Farbklasse enthält genau einen Knoten pro T; das ist eine Auswahl von je einem s-Wert auf den 15 Kanten des \(K_6\) der anderen sechs gewöhnlichen Spalten (Kante \(jk\leftrightarrow T=\{i,j,k\}\)). An jeder Ecke müssen die gewählten s- und die zugehörigen t-Werte jeweils verschieden sein. Alle solchen Auswahlen werden enumeriert. Eine Färbung existiert genau dann, wenn sechs dieser Klassen die 90 Knoten disjunkt überdecken. Exakte Überdeckung ohne Symmetriereduktion, ohne Suchlimit, ohne Zufall.

| Bahntyp | Matrizen | erste unmögliche gewöhnliche Spalte i=0 | i=1 | i=2 | nach allen 7 Spalten noch möglich |
|---|---:|---:|---:|---:|---:|
| 0 | 16752 | 16588 | 164 | 0 | **0** |
| 1 | 16752 | 16588 | 8 | 156 | **0** |

Beide Endtests ergeben exakt dieselben Zahlen. Die Graphfärbung besucht 50 545 059 bzw. 50 943 738 Rekursionsknoten; der Einzelfarben-/Überdeckungstest 8 684 643 bzw. 8 814 081 Knoten (beide Teilsuchen summiert). Das sind vollständige endliche Ausschlüsse.

**Satz P7 (hergeleitet und vollständig nachgerechnet).** Ein \((9,7^5,5)_7\)-Code existiert nicht. Begründung: jedes hypothetische C hätte um jedes Codewort und jedes fest gewählte Paar die Matrix aus §3.1–2. Ein tatsächliches C muss die 6-Färbungen aus §3.3 für alle gewöhnlichen Spalten besitzen. Jede der vollständigen Matrixmöglichkeiten verletzt mindestens eine davon. Ende.

Dieser Nachweis ignoriert den globalen Affinitätsgraphen sogar vollständig. Es fallen damit insbesondere die Fälle mit **null** gruppenaffinen Hüllen. Die lokale Prüfung hat keine lineare Annahme, keine Miquel-/Desargues-Annahme und keine Annahme über Symboladdition. Der p=7-Ausschluss ist eine bekannte mathematische Aussage (KKÖ); hier ist der lokale Alternativweg von Interesse.

### 3.4 Wo der Übergang zu p≥11 jetzt hängt

[Hergeleitet] Dieselbe Reduktion §3.1 und §3.3 gilt für jedes ungerade p (auch zusammengesetztes q mit p durch q ersetzt). Es gibt \(\binom p3(p-1)\) Gewicht-5-Wörter um das feste Paar. Die \((p-1)\times(p-1)\)-Matrix hat in jeder Zelle ein partielles Steiner-Tripelsystem mit jedem Grad \((p-3)/2\) oder \((p-1)/2\); jede Zeile und Spalte partitioniert sämtliche Dreiermengen. Für jede gewöhnliche Spalte i ist ein Graph mit \((p-1)\binom{p-1}{2}\) Knoten durch \(p-1\) Symbole zu färben, mit denselben drei Arten von Cliquen (Fünferträgersymbole, festes s und festes t). Der Überdeckungstest benutzt entsprechend Kanten des \(K_{p-1}\).

Bei p=11 sind es 165 Tripel, zehn Farben, 45 Kanten in jeder Einzelfarbenwahl und 450 Graphknoten. Die komplette Klassifikation der Zeilenpartitionen und Matrizen habe ich dafür nicht begonnen. Es fehlt eine strukturelle Ausschlussbedingung (beispielsweise ein Zwang an die Familie der zulässigen Einzelfarbklassen), um den kombinatorischen Sprung zu umgehen. Die p=7-Rechnung darf weder für 11 extrapoliert noch als Beleg für den allgemeinen MDS-Fall ausgegeben werden.

## 4. Prüfer

ZIP mit run.sh, Python 3 (Standardbibliothek) und zwei C++17-Programmen (GCC/Clang, 128-Bit-Ganzzahl als Bitmaske im zweiten Test). Keine Bibliothek, keine heuristische Abbruchgrenze, kein Solver-Orakel. Das Programm generiert die 33 504 Matrizen neu, prüft sie und vergleicht alle Ausgaben mit ref/referenz.txt. Die Registrierung der einzelnen Matrixzeilen, die Bahnreduktion und die Färbbarkeit sind im Bericht vollständig abgeleitet. Zur gezielten Gegenprobe: eine Matrix mit duplizierter, einzeln gültiger Zeile wird vom Matrixprüfer verworfen; p=5 und p=7 erlaubte affine Viererflächen werden gefunden; der p=11-Zeuge zeigt die echte Grenze des Viererschnitt-Lemmas. Die Endtests verwenden unterschiedliche Suchobjekte und überprüfen den vollständigen Matrixregisterlauf, nicht nur deren Endzahl. Voller Referenzlauf: 99,65 Sekunden, mit PYTHONSAFEPATH=1 sh run.sh, Fehlercode 0, Referenzvergleich identisch. Keine Lean-Ausführung.

## 5. Was sich ergibt

1. **Der vielversprechendste nächste allgemeine Hebel ist eine Kopplung von Symbolfarben in den Matrixzellen**, nicht eine weitere reine Momentenrechnung. Beim Fall 7 genügte eine einzige gewöhnliche Spalte, um die meisten Matrizen zu verwerfen; die übrigen fielen an der zweiten oder dritten. Für p=11 wäre zuerst eine strukturelle Schranke über die Zahl disjunkter Einzelfarbklassen zu suchen.
2. V1 hat einen präzisen unabhängigen Literaturanschluss: Corrádis Halbkreuzvermutung. Ihr allgemeiner Satz würde V1 erledigen. Vermutet lohnt es sich, die zweimalige Erweiterbarkeit als Zusatzbedingung an die Zentren zu nutzen, statt das stärkere allgemeine Gitterproblem lösen zu wollen.
3. Der globale Relationsraum erzeugt bereits eine schärfere Kantenschranke. Vermutet kann eine ähnliche Fourier-Reduktion bei nur einer nicht eindimensionalen Komponentenabbildung weitere fast gesättigte Hüllengraphen ausschließen; dies ist nicht Teil der heutigen Herleitung.

**Abbruch:** Die drei Teilfragen sind damit bearbeitet. Der lokale Test für p=7 ist vollständig; weder eine zweite gruppenaffine Hülle noch der Ein-Hüllen-Ausschluss für alle größeren Primzahlen ist hergeleitet. Kein allgemeiner Nichtexistenzsatz wird behauptet.
