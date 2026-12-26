Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Opus: obere MDS-Kante, Packungstest (`MDS_OBERE_KANTE_PACKUNGEN_DOT.md`)

26.12.2026 · Gegenleser: Claude (Anthropic). Der Autor Dot ist ein OpenAI-Modell, die Gegenlese kommt also aus einer anderen Modellfamilie.

- **Gegenstand:** [`MDS_OBERE_KANTE_PACKUNGEN_DOT.md`](MDS_OBERE_KANTE_PACKUNGEN_DOT.md) auf `main` @ `2e1899a` (Blob `182d3d72`).
- **Dots Prüfer:** [`scripts/fernziel/mds_packungen_dot/`](../../scripts/fernziel/mds_packungen_dot/), vollständig ausgeführt.
- **Abnahme:** [R3_TQ_ABNAHME_2_CLAUDE.md](R3_TQ_ABNAHME_2_CLAUDE.md), Nachtrag 279. Die Kontrollpunkte dort sind unten einzeln beantwortet.
- **Neu im Repo:** dieses Dokument und eine unabhängige Nachrechnung unter [`scripts/fernziel/gegenlese_packungen_opus/`](../../scripts/fernziel/gegenlese_packungen_opus/).
- **Nicht geändert:** RUN_LOG, THEOREMS, STATUS und Dots Dateien.

---

## Teil 1 – Urteil

### Übersicht

| Abschnitt | Prüfpunkt | Stelle bei Dot | Urteil |
|---|---|---|---|
| 1 | Reduktion auf das Spaltenpaar, Paarregel (Lemma T), Grad 2/3 | §3.1 | **hält** |
| 2 | Zeilen- und Spaltenpartitionen, Normierung und Vollständigkeit in `registry.py` | §3.2 | **hält** |
| 3 | Drei Cliquenarten der Färbung, beide Endtests | §3.3 | **hält** |
| 3c | Satz P7: kein $(9,7^5,5)_7$-Code | §3.3 | **hält.** Die Aussage selbst ist bekannt (KKÖ, Kor. III.8, Wortlaut bestätigt). |
| 4 | Eine lineare doppelte Punktierung führt zum Widerspruch | §1.1, §1.2 | **hält.** Anmerkung 4c: Satz K ist hier nicht nötig. |
| 5 | Zerlegung $H=F\oplus S$, Charakterargument, Rückführung V1 → Corrádi | §1.3 | **hält.** Quellen geprüft; eine fehlende Zitatstelle ist nachzutragen (5e). |
| 6 | Satz G: höchstens $p+1$ gruppenaffine Hüllen | §2 | **hält** |

Es gibt keinen Befund der Art „hält nicht“. Die Anmerkungen unten sind Präzisierungen und blockieren nichts.

### Reproduktion

Gates vor der Abnahme:
- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK.
- `python3 verifiers/test_verifiers.py`: 23/23, nach lokalem Kompilieren von `ca_verify`.
- `git diff main -- verifiers/`: leer.

Dots Prüfer:
- `sha256sum -c` auf die Prüfer-SHA256SUMS: 8/8 OK.
- `sh run.sh` lief in 127 s auf 4 Threads, Intel Xeon 2,1 GHz, mit Exit 0 und der Ausgabe „Referenzvergleich: identisch“.
- Zahlen der Ausgabe:
  - 420, 210 und 30 gute Zellen.
  - 3360 Partitionen, alle mit Profil (5,5,5,6,7,7).
  - 2 Bahnen zu je 1680.
  - 1228 bzw. 1231 Zeilenkandidaten.
  - Je 16 752 Matrizen.
  - Erste unmögliche Spalte: 16588/164/0 für Typ 0 und 16588/8/156 für Typ 1, in beiden Endtests gleich.

**Unabhängige Nachrechnung.** [`gegenlese_packungen_opus/indep.cpp`](../../scripts/fernziel/gegenlese_packungen_opus/indep.cpp) ist ein einziges C++-Programm. Es übernimmt nichts aus Dots Code und rechnet anders:

| Schritt | Dot | Nachrechnung |
|---|---|---|
| Gute Zellen | Rekursion mit Paarmaske | Brute Force über alle 5-, 6- und 7-Teilmengen der 35 Tripel (Gosper) |
| Partitionen | Exact Cover, kleinste Optionsliste | Exact Cover über das kleinste freie Tripel |
| Bahnen | BFS über 6 Nachbartranspositionen | Anwendung aller 5040 Permutationen |
| Zeilenkandidaten | Kozugehörigkeit mit der ersten Zeile | **nur** spaltenweise Disjunktheit zur ersten Zeile (17 833 bzw. 17 837) |
| Matrizen | Suche über Zeilen mit Schnittmengen-Masken | Exact Cover nur über Spalte 0; die übrigen Spalten werden per Zählargument erzwungen (s. 2b) |
| Färbung | DSATUR bzw. Einzelfarbklassen + Exact Cover | feste Reihenfolge Tripel für Tripel, danach vollständige Kantenprobe |

Ergebnis:
- Alle Zwischenzahlen stimmen mit Dots Ausgabe überein.
- Die beiden Matrizenregister sind **byte-identisch** mit Dots Registern: SHA-256 `017012ae…1eee196` und `3eb29e08…d475ea1`, mit `cmp` geprüft.
- Die Verteilung der ersten unmöglichen Spalte ist identisch. Keine Matrix ist in allen 7 Spalten färbbar.
- Laufzeit 17 s. Befehl: `sh scripts/fernziel/gegenlese_packungen_opus/run.sh [<Verzeichnis mit Dots matrices*.txt>]`.

---

### 1. §3.1 – Reduktion auf das Spaltenpaar, Gradbedingung: hält

Jeden Schritt habe ich für allgemeines ungerades $p$ nachgerechnet.

**1a. Lemma T.** Sei $E$ eine einfache Punktierung: Länge $p+1$, $|E|=p^{p-2}$, Abstand 4.
- Die Einerkugeln sind disjunkt. Deshalb gilt $|Y|=p^{p+1}-|E|p^2=|E|p^2(p-1)$.
- Die Abweichungspaare der Abstand-2-Codewörter zu einem $w$ sind disjunkt. Zwei Paare mit gemeinsamer Stelle gäben Codewörter im Abstand $\le3$.
- Für ein geordnetes Paar im Abstand 4 gibt es genau 6 Zwischenwörter mit $d=2$ zu beiden. Außerhalb der vier Stellen muss $w$ mit beiden übereinstimmen, innerhalb jeweils mit einem von beiden.
- $A_4=\binom{p+1}{4}(p-1)$, weil das Fixieren von $p-3=k-1$ Spalten eine Gerade von $p$ Codewörtern lässt.
- Daraus folgen $\mathbb E[m]=(p^2-1)/(2p)$ und $\mathbb E[m^2]=(p^2-1)/4$, also $\mathbb E[(p+1-2m)(p-1-2m)]=(p^2-1)-2(p^2-1)+(p^2-1)=0$.
- $u=p+1-2m$ ist gerade und nichtnegativ, und für gerades $u\ge0$ gilt $u(u-2)\ge0$. Also ist $u\in\{0,2\}$ punktweise.
- Nebenbei folgt Überdeckungsradius 2: Ein Wort mit $m=0$ hätte $u=p+1\ge4$.

**1b. Sechs Wörter je Fünferträger.**
- Index 1 und Stärke 5: Werden die vier Spalten außerhalb von $S$ auf 0 fixiert, bleiben genau 7 Codewörter.
- Wegen $d=5$ hat jedes Nichtnullwort genau den Träger $S$.
- Zwei Nichtnullwörter stimmen außerhalb von $S$ überein und unterscheiden sich daher in allen fünf Stellen von $S$. Damit ist jede Spalte von $S$ eine Bijektion auf die sechs Nichtnullsymbole. Insbesondere ist $s\mapsto t$ je Tripel eine Permutation, und jede Zeile und jede Spalte partitioniert die 35 Tripel.

**1c. Gleichheit in der Dreiecksungleichung.**
- Mit $x=(s,t,0,\dots,0)$ gilt $d(c,x)\ge \mathrm{wt}(c)-2$, mit Gleichheit genau dann, wenn $c_a=s$ und $c_b=t$.
- $d(c,x)=3$ und $\mathrm{wt}(c)\ge5$ erzwingen Gleichheit, also $\mathrm{wt}(c)=5$.
- Zwei Tripel derselben Zelle mit gemeinsamem Paar gäben zwei Codewörter, die sich nur auf 4 Stellen unterscheiden. Also ist jede Zelle ein partielles Steiner-Tripelsystem.

**1d. Paarregel an $x$, punktiert in $i$.**
- Der Abstand von $x'$ zu $E_i$ ist genau 2. Ein Codewort $c\ne0$ hätte sonst $d(c,x)\le2$, aber $d(c,x)\ge d(c,0)-2\ge3$.
- Die Codewörter im Abstand 2 von $x'$ sind das Nullwort mit dem Paar $\{a,b\}$ und die Wörter zu $T\ni i$ mit dem Paar $T\setminus\{i\}$.
- Also ist $m=1+\deg_i$ und $u=8-2m\in\{0,2\}$, das heißt $\deg_i\in\{2,3\}$. Allgemein gilt $\deg_i\in\{(p-3)/2,(p-1)/2\}$.

**1e. Benutzte Voraussetzungen.** Nur Index 1, $d=5$ und $p$ ungerade. Weder ein Körper noch eine Gruppenstruktur auf dem Alphabet wird gebraucht. Das stimmt mit Dots Aussage überein.

### 2. §3.2 – Partitionen, Normierung und Vollständigkeit von `registry.py`: hält

Antwort auf den Kontrollpunkt aus Nachtrag 279: **Ja, jede echte Matrix wird erfasst.**

**2a. Normierung.** Benutzt werden nur Abbildungen, die den Abstand erhalten und das Nullwort sowie das Paar $\{a,b\}$ festhalten:
- $S_7$ auf den gewöhnlichen Spalten. Sie wirkt auf alle Zellen gleich.
- Umbenennung der Nichtnullsymbole in $a$. Das permutiert die Zeilen.
- Umbenennung der Nichtnullsymbole in $b$. Das permutiert die Spalten.

Damit lässt sich jede echte Matrix so umformen, dass gilt:
1. Eine beliebig gewählte Zeile wird per $S_7$ in die Bahn ihres Vertreters gebracht. Der Vertreter ist das lexikographische Minimum der Bahn, so wie `registry.py` es wählt.
2. Per $t$-Permutation steht der Vertreter $R$ als aufsteigendes Tupel in Zeile 0.
3. Per $s$-Permutation sind die übrigen fünf Zeilen aufsteigend sortiert.

`solve` wählt die Zeilen mit streng wachsendem Index aus der sortierten Kandidatenliste. Das ist genau die Form aus Punkt 3. Der Stabilisator der Normierung wird nicht herausgeteilt. Das erzeugt nur Mehrfachvertreter und schadet der Vollständigkeit nicht.

**2b. Die Filter sind reine Notwendigkeitsfilter.**
- Ein Zeilenkandidat muss jede Zelle $m$ einer Spalte $j$ zusammen mit $R[j]$ in einer Partition haben (`adj`). Das ist notwendig, weil die echte Spalte $j$ selbst eine Partition aus der Liste ist.
- Die Schnittmengen-Masken `B` und die Schranke `len(ds)>=5-len(A)` sind ebenfalls notwendig.
- Es gibt sogar ein stärkeres Zählargument. Sechs Zeilen sind sechs Partitionen der 35 Tripel, zusammen also 210 Tripelvorkommen. Sind die Zellen jeder Spalte paarweise disjunkt, hat jede Spalte höchstens 35 Tripel. Also hat jede Spalte genau 35, und ihre 6 nichtleeren guten Zellen bilden eine Partition aus der Liste.
- Die Spaltenbedingung ist damit **gleichwertig** zur bloßen Disjunktheit. Der Kozugehörigkeitsfilter schneidet nur ab.
- Die Nachrechnung verzichtet genau auf diesen Filter: 17 833 statt 1228 Kandidaten. Sie findet dieselben 16 752 Matrizen je Typ, byte-identisch.

**2c. Bahnen.** Die Nachbartranspositionen erzeugen $S_7$, die BFS-Hülle ist also die volle Bahn. Die Nachrechnung mit allen 5040 Permutationen ergibt ebenfalls 2 Bahnen zu je 1680 (Stabilisatorordnung 3).

**2d. Kleine Präzisierungen** (nicht blockierend):
- In §3.2, Punkt 5, „Eine Zeile … muss mit der ersten Zeile in jeder Spalte in einer gemeinsamen vollständigen Partition vorkommen“: Das ist eine Folgerung, keine zusätzliche Annahme. Der Satz aus 2b sollte in den Text, dann ist die Vollständigkeit ohne Codelektüre sichtbar.
- Dass ein und dieselbe Matrix in beiden Registern vorkommen kann, wenn sie Zeilen aus beiden Bahnen hat, sollte erwähnt werden. Für den Ausschluss ist das unerheblich.

### 3. §3.3 – Drei Cliquenarten und Endtests: hält

**3a. Cliquen.**
- Gleiches $T$: Die sechs Wörter eines Trägers unterscheiden sich überall.
- Festes $s$ und $j\ne i$: Zwei Wörter mit Trägern $\{a,b,i,j,k\}$ und $\{a,b,i,j,k'\}$ stimmen auf den drei Spalten außerhalb der Vereinigung überein. Gleichen sie sich zusätzlich in $a$ und $i$, ist ihr Abstand $\le4$.
- Festes $t$: dasselbe Argument mit $b$ statt $a$.

**3b. Code.**
- In `matrix_color.cpp` sind `A` die $s$-Cliquen und `B` die $t$-Cliquen über `C[b][ts[k]]==a`. Die Sechserclique ist je $T$ gesetzt.
- Die erste Sechserclique auf die Farben 0–5 festzulegen ist zulässig. Die Nichtnullsymbole der gewöhnlichen Spalte $i$ lassen sich umbenennen, ohne die Matrix zu ändern, die nur $a$-/$b$-Symbole und Träger enthält.
- In `matrix_cover.cpp` ist die Einzelfarbklasse genau eine Wahl von $s$ je Kante des $K_6$. Sie ist an jeder Ecke $s$- und $t$-injektiv, und die Überdeckung ist exakt.
- Beide Programme sind ohne Limit und ohne Zufall, und negative Ergebnisse werden nur bei erschöpfter Suche gemeldet.

**3c. Satz P7.**
- Die Kette aus Lokalmatrix, Registerzugehörigkeit und 7 notwendigen Färbbarkeitsbedingungen ist lückenlos.
- Sie benutzt nur ein Codewort und ein Spaltenpaar. Die Verträglichkeit der Färbungen verschiedener $i$ wird nicht gebraucht.
- Die Einordnung bei Dot ist korrekt. KKÖ, arXiv:1411.5822, S. 6, Kor. III.8, lautet wörtlich: „For q ∈ {5, 7}, k ≥ 2 and d = n − k + 1 > 2, there exists an (n, q^k, n − k + 1)_q MDS code if and only if n ≤ q + 1.“
- Neu ist nur die Route. Bei KKÖ läuft der Beweis über die Linearität aller Graeco-Latin-Würfel der Ordnung 5 und 7 und dann über Ball.

### 4. §1.1–§1.2 – Eine lineare doppelte Punktierung führt zum Widerspruch: hält

**4a. §1.1.**
- Die Geraden in Richtung $v$ zerlegen $W$ in $|W|/p$ Klassen. Wegen $|A|=|W|/p$ und „höchstens einer“ trifft jede Gerade genau einen Punkt.
- Die Faltung mit $1_{\langle v\rangle}$ gibt $\hat f(\ell)\cdot p\,[\ell(v)=0]=0$ für $\ell\ne0$.

**4b. §1.2, Schritt für Schritt.**
- *Gewichts-3-Richtungen.* Die Paritätsmatrix $\binom{\mathbf 1}{\lambda}$ hat paarweise unabhängige Spalten. Jede Dreiermenge trägt daher genau eine Richtung, und alle drei Einträge sind nichtnull. Die Bedingung $\mu\cdot v\ne0$ ist gleichwertig zur Regularität der $3\times3$-Untermatrix von $(\mathbf 1;\lambda;\mu)$.
- *Färbung.* Auf einer Geraden in Gewichts-3-Richtung unterscheiden sich zwei Punkte in genau 3 Stellen von $F_{ab}$. In $E_b$ müssen sie sich also auch in $a$ unterscheiden. Das gibt $p$ verschiedene Farben auf $p$ Punkten.
- *Oval.* Die Punkte $(1,\lambda_i,\mu_i)$ und $(0,0,1)$ ergeben $p+1$ Punkte ohne kollineares Tripel. Die Determinante mit $(0,0,1)$ ist $\lambda_j-\lambda_i\ne0$. Nach Segre ($p$ ungerade) liegen sie auf einem nichtsingulären Kegelschnitt.
- *E = 0.* Wegen $(0,0,1)$ hat die Gleichung keinen $Z^2$-Term. Ist $E\ne0$, so liegt $\lambda_0=-D/E$ in $\mathbb F_p$ und wird von einem Graphpunkt angenommen. Auf der Geraden $Y=\lambda_0X$ wird die Form zu $X^2(A+B\lambda_0+C\lambda_0^2)=0$. Der Kegelschnitt enthielte also eine Gerade, ein Widerspruch. Ist $D=E=0$, verschwindet $A+B\lambda+C\lambda^2$ an $p\ge3$ Stellen, und die Form ist null.
- *Folgerung.* $\mu\equiv\gamma\lambda^2 \pmod{\langle\mathbf 1,\lambda\rangle}$ mit $\gamma\ne0$. Dass $\lambda^2\notin\langle\mathbf 1,\lambda\rangle$, folgt aus Vandermonde für $p\ge3$.
- *Eine Faser.* Der Träger von $\hat f$ liegt in $\{0\}\cup\mathbb F_p^\*\ell_0$. Also ist $f$ auf den Fasern von $\ell_0|_W$ konstant. Wegen $|A|=$ Fasergröße ist $A$ genau eine Faser. Die $p$ Farben entsprechen bijektiv den $p$ Fasern, und nach Umbenennung gilt $c_a=\ell_0(c)$.
- *Zweiter Schritt.* $E_b$ ist ein linearer $[p+1,p-2,4]$-Code. Die $b$-Farbklassen treffen jede Gerade in Gewichts-4-Richtung höchstens einmal, denn sonst wäre der Abstand in $C$ $\le4$. §1.1 liefert ein $\ell$, das auf allen Gewichts-4-Vektoren von $E_b$ nicht verschwindet. Daraus folgt der lineare $[p+2,p-2,5]$-Code $\{(w,\ell(w))\}$.

**4c. Anmerkung.**
- Für den Schlussschritt genügt der lineare Satz: Ein linearer MDS-Code $[p+2,4]$ über $\mathbb F_p$ existiert nicht. Das ist Ball 2012 für Primkörper, den Nr. 405 ohnehin benutzt; für $k=4$, $q$ ungerade, auch klassisch über Bögen in $PG(3,q)$.
- Satz K (Nr. 357) ist stärker als nötig. Er ist korrekt verwendet, aber die Abhängigkeit des Ergebnisses von Satz K ist nur scheinbar. Das ist für spätere Einträge nützlich, weil §1.2 dann ohne den Lean-Satz steht.

**4d. Redundanz der gemeinsamen Karten.** Nr. 405 §2 definiert $L_{ij}=F_{ij}\cup\{\text{Löcher}\}$, und diese Definition passt genau zum Syndromargument:
- Die fehlende Richtung $d\in PG(1,p)$ liefert eine Funktionale $\varphi$ mit $\varphi(h_i)\ne0$ für alle $i$.
- $\{x:\varphi(Hx)=0\}$ ist genau $F\cup$ Löcher.
- Ein Nichtnullsyndrom auf $d$ ist durch kein Gewicht-1-Wort erreichbar. Ein Syndrom auf einer vorhandenen Richtung ist erreichbar und gehört deshalb zu einem Wort im Abstand 1.

Das hält.

### 5. §1.3 – Halbkreuzzerlegung und Rückführung auf Corrádi: hält

**5a. Zerlegung.**
- $s'-s$ hat für $s\ne s'$ immer Gewicht 2. Eine Kollision widerspräche also $d=3$.
- $|F||S|=p^{p-2}\cdot p=|H|$.

**5b. Charakterargument.**
- Aus $1_F*1_S=1_H$ folgt $\hat 1_F(\ell)\hat 1_S(\ell)=0$ für $\ell\ne0$.
- Ist $\sum_k n_k\zeta^k=0$ mit $\sum n_k=p$, so ist das Polynom ein Vielfaches von $\Phi_p$ vom Grad $\le p-1$. Also sind alle $n_k=1$.
- Dasselbe gilt für $bS$. Damit sind alle $\pm b(e_i-e_j)$ als Differenzen verboten, $F$ hat Abstand 3 und ist MDS.

**5c. Periodizität.**
- Die Darstellung $\mu_j=\ell(e_j-e_p)$, $\mu_p=0$ ist eine Permutation von $\mathbb F_p$.
- Es gilt $\mathbf 1=\sum_{j<p}(e_j-e_p)$ in $\mathbb F_p^p$, also $\ell(\mathbf 1)=\sum_{x\ne0}x=0$ für $p\ge3$.
- Daraus folgt $F+\mathbf 1=F$. Das stimmt.

**5d. Lift.** $\pi^{-1}(F)$ ist eine Pflasterung von $\mathbb Z^{p-1}$ durch das Halbkreuz $\{0,e_1,\dots,e_{p-1}\}$. Die eindeutige Zerlegung modulo $p$ überträgt sich. Wegen $0\in F$ ist ein Gitter $L$ eine Untergruppe, und $\pi(L)=F$ ist ein Unterraum.

**5e. Quellen-Stichprobe.** Die PDFs wurden heruntergeladen und der Text lokal extrahiert.

- Horak–Kim, *50 Years of the Golomb–Welch Conjecture*, arXiv:1706.03589v3:
  - S. 10, Conjecture 36: „Let V = {0, v₁, …, v_{p−1}} be a prime size tile, and suppose that v₁, …, v_{p−1} generate Zⁿ as an abelian group. Then all tilings of Zⁿ by translates V are lattice.“
  - Conjecture 37: „For p a prime, any tiling of Z^{p−1} by the semi-cross V_{p−1} = {0, e₁, …, e_{p−1}} is lattice.“
  - Dazu: „an equivalent conjecture, called Corrádi's conjecture, is stated in [34] … verified up to p ≤ 7 … the proof given by Szábo relies on a computer search“.
  - S. 11, Theorem 41: „Conjecture 36 is true for p = 7.“
  - **Bestätigt.**
- Horak–Kim, *Polynomial Method in Tilings*, arXiv:1603.00051v1 (Titel laut PDF v1):
  - §5 „A Conjecture on Lattice Tilings“, Conjecture 20, Theorem 24 (prim, $q\le7$, erzeugend: jede Pflasterung ist ein Gitter).
  - Corollary 33: „… of a prime size q ≤ 7 … Then there is a unique tiling, up to a congruency, … and this tiling is lattice.“
  - **Bestätigt.** Die arXiv-Abstractseite führt laut Abruf heute den Titel „Algebraic Method in Tilings“. Das sollte für das Zitat vermerkt werden.
- **Nachzutragen:** Dots Periodizität $F+\mathbf 1=F$ ist in derselben Arbeit Corollary 29: „W is a codeword if and only if W ± (1, 1, …, 1) …“. Dot behauptet hier keine Neuheit, das Zitat sollte aber in den Text.

**5f. Stärke der Rückführung.** Sie ist richtig eingeordnet.
- Gebraucht wird nur der endliche, $p$-periodische Fall: Jede Faktorisierung $\mathbb Z_p^{p-1}=F\oplus S$ mit $0\in F$ hat $F$ als Untergruppe.
- Das ist schwächer als Conjecture 37 für beliebige Pflasterungen von $\mathbb Z^{p-1}$.
- Dots Satz „nicht genügt …, dass jede Pflasterung periodisch ist“ ist korrekt.
- V1 ist damit für $p=7$ unbedingt hergeleitet und für $p\ge11$ an Corrádi gebunden. Genau so steht es bei Dot.

### 6. Satz G – höchstens $p+1$ gruppenaffine Hüllen: hält

Antwort auf den Kontrollpunkt „Rang 1 je Koordinate ⇒ gemeinsame Karten ⇒ $C\subset W$, $\dim W=p-1$“: Der Schritt hält.

**6a. 2-regulär.** Nr. 405 §5 liefert $\Delta\le2$, und $\Delta\le2$ mit $p+2$ Kanten auf $p+2$ Ecken erzwingt Grad genau 2 an jeder Ecke.

**6b. $\dim V(C)=3$.**
- An der Ecke $i$ mit Kanten $\{i,j\}$ und $\{i,k\}$ ist $r_{ij}$ null in $j$, und $r_{ik}$ ist in $j$ bijektiv. Die beiden sind also unabhängig.
- Eine Kante $e''$, die $i$ nicht berührt, gibt es, weil $p\ge1$ weitere Kanten existieren. Ihr $r_{e''}$ ist in $i$ bijektiv und liegt nicht im Spann, dessen $i$-Komponente null ist.
- Mit $\dim V(C)\le3$ (Nr. 405 §3, über Ball) folgt Gleichheit.

**6c. Rang 1.**
- Der Kern der Komponentenabbildung an $i$ enthält $\langle r_{ij},r_{ik}\rangle$, hat also Dimension $\ge2$. Das Bild hat daher Dimension $\le1$ und ist nichtnull.
- Das Bild ist $\mathbb F_p g_i$ mit einer Bijektion $g_i$. Insbesondere hat jede Relation an $i$ die Komponente $c_i(r)\,g_i$.

**6d. Lineare Gleichungen.**
- In den Karten $y_i=g_i(x_i)$ wird jede Relation zu $\sum_i c_i(r)y_i=0$.
- $r\mapsto(c_i(r))_i$ ist linear und injektiv, also ergeben sich drei unabhängige Gleichungen.
- Daraus folgt $C\subset W$ mit $\dim W=p-1$ und Dichte $1/p$.
- Die Karten sind koordinatenweise Bijektionen und erhalten deshalb den Hammingabstand. Jede Gerade in einer Richtung vom Gewicht $\le4$ trifft $C$ höchstens einmal.
- §1.1 liefert dann $\ker\ell\subset W$, $\dim p-2$, ohne Nichtnullvektoren vom Gewicht $\le4$. Das ist ein linearer $[p+2,p-2,5]$-Code, ein Widerspruch. Wie in 4c genügt hier der lineare Satz.

**6e. Zahlen.** $\binom{13}{2}-12=66$ und $\binom{15}{2}-14=91$ stimmen.

**6f. Anmerkung.** Der Beweis braucht nur zwei Dinge: $\dim V(C)=3$ und einen zweidimensionalen Kern an **jeder** Koordinate. Die Kanten liefern nur die Kernvektoren (s. Teil 2, Punkt 3).

---

## Teil 2 – Was sich ergibt (vermutet, keine Beweise)

1. **Leave-Zerlegungen als Strukturbedingung für $p\ge11$.**
   - In jeder Zeile und jeder Spalte der $(p-1)\times(p-1)$-Matrix kommt jedes Paar gewöhnlicher Spalten in $p-2$ Tripeln vor, in jeder Zelle höchstens einmal. Es fehlt also in genau einer Zelle.
   - Die Leave-Graphen der $p-1$ Zellen zerlegen daher $K_p$. Jede Ecke ist in genau $(p-1)/2$ Zellen „voll“. Bei $p=7$ habe ich das an 2000 Matrizen nachgerechnet.
   - Mit $x$ vollen Ecken und Teilbarkeit durch 3 folgt $x\equiv1 \pmod 3$.
   - Bei $p=11$ gibt es kein STS(11). Jede Zelle hat dann 15, 16 oder 17 Tripel (Leave $C_4$ bei der maximalen Packung). Die Zeilenprofile sind nur $(n_{17},n_{16},n_{15})\in\{(5,5,0),(6,3,1),(7,1,2)\}$. Das ist eine Abzählung, maschinell nicht geprüft.
   - Vermutung: Diese Zerlegungsstruktur und ihre Verträglichkeit mit den Färbungen aus §3.3 machen die Zeilenklassifikation bei $p=11$ ohne den vollen kombinatorischen Sprung zugänglich.

2. **Horak–Kims Werkzeugkasten für V1.**
   - Die Periodizität aus §1.3 ist dort Cor. 29.
   - Die Zählungen der Codewörter vom Typ $[1^k]$ und $[m^k]$ (Lemma 38, Kor. 27–31) sind das natürliche Instrument, um die **zweifache Erweiterbarkeit** als Zusatzbedingung an die Zentren einzubringen. Das ist Dots §5.2.
   - Offene Frage: Ist Szabós bzw. Horak–Kims Fallanalyse für $p=7$ im Kern dasselbe lokale Objekt wie Dots Spaltenpaar-Matrix? Falls ja, ließe sich ein gemeinsamer lokaler Test für $p=11$ formulieren, der zugleich den endlichen Corrádi-Fall berührt.

3. **Satz G bei $p+1$ Kanten.**
   - Dann ist $\Gamma$ entweder ein Kreissystem plus isolierte Ecke oder hat genau zwei Ecken vom Grad 1. Nur dort kann der Rang der Komponentenabbildung größer als 1 sein.
   - Nach Festlegen der Karten an allen übrigen Koordinaten liegt eine lineare Menge mit höchstens zwei nichtlinearen Koordinaten vor. Das ist strukturell die Lage von §1.2: ein linearer Träger und eine oder zwei Farbspalten.
   - Vermutung: Fourier zusammen mit Segre schließt auch diesen Fall aus und senkt die Schranke auf $p$.
   - Offene Teilfrage: Bei der isolierten Ecke ist der Rang bis 3 möglich. Ob dort trotzdem eine zweidimensionale Kernbedingung erzwungen wird, ist nicht geprüft.
