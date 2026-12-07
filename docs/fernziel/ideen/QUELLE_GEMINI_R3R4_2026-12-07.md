# CA R3/R4: Strategische Einordnung und mathematische Forschungsansätze

**Stand:** 7. Dezember 2026  
**Kontext:** Arbeits- und Ideensammlung im Anschluss an die Forschungsübergabe (`CA_N2M_Forschungsstand_2026-12-07.md`).  
**Epistemischer Status:** Strategische Bewertung und neue mathematische Prosa-Ansätze (ungeprüft, kein abgenommener Projektstatus, keine Lean-Verifikation). Übernommene Projektfakten sind entsprechend eingeordnet; neue Herleitungen müssen vor Weiterverwendung unabhängig gegengelesen und rechnerisch/formal geprüft werden.

---

## 1. Strategische Einordnung von R3/R4

Innerhalb des Gesamtportfolios (CA und N2M) bietet **R3/R4** aktuell das beste Verhältnis aus innermathematischer Relevanz, Prestige, Erfolgschance und fachübergreifendem Nutzen:

* **Innermathematische Relevanz:** Die projektive Rangdefekt-Konstruktion $A_T$ über $\mathrm{PG}(1,s)$ ist konzeptionell schlicht, trägt gleichmäßig für beliebig große Stärke $t$ und verbindet Covering Arrays direkt mit dem **Vertex-Turán-Problem für $q$-äre Würfel** ($\gamma(q) = \Theta(1/q)$ bzw. $\pi(q) = 1 - q^{-2} - \Theta(q^{-3})$ auf geeigneten Alphabetfolgen). Damit verlässt das Projekt die reine Tabellenoptimierung und liefert eine eigenständige Geschichte für die extremale Kombinatorik und endliche Geometrie.
* **Prestige & Wettbewerbslage:** Im Gegensatz zum hochkompetitiven N2M-Feld liegt R3/R4 in ruhigerem, breiterem Terrain. Ein sauberer Satz über Vertex-Turán-Dichten auf $q$-ären Würfeln hat starkes Eigengewicht unabhängig vom Etikett „KI-gestützte Mathematik“.
* **Fachübergreifender Nutzen:** Während reine Untergrenzen (R1, N2M) primär innermathematisch bzw. komplexitätstheoretisch wirken, hat eine **explizite/derandomisierte Variante von $A_T$** direkten Nutzen als kompakter Generator für hochstufiges Combinatorial Interaction Testing (CIT) sowie für Covering Perfect Hash Families und Subcube-Hitting-Sets.
* **Timing:** R3/R4 ist bereits im aktuellen F4-Entwurf eigenständig publikationsfähig. Vor der Einreichung lohnt sich daher nur ein **streng zeitlich begrenzter Aufwertungs-Sprint** mit harten Abbruchkriterien, damit die Veröffentlichung nicht blockiert wird.

---

## 2. Gemeinsamer algebraischer Schlüssel: Dualcode- und Gewichtsenumerator-Identität

Beide Hauptwege – die theoretische Verschärfung (Weg A) und die explizite Derandomisierung (Weg B) – stützen sich auf dieselbe algebraische Umformulierung von $A_T$.

### Setup (übernommen aus Projektstand)
Sei $s$ eine Primzahlpotenz, $K = \mathbb{F}_s$, $q = s+1$, $r \ge 2$, $n = t+r$ und $D = t + 2r - 1 = n + r - 1$. Für lineare Abbildungen $T_i : K^2 \to K^D$ ($i = 1, \dots, n$) ist
$$A_T = \left\{ b \in \mathrm{PG}(1,s)^n : \mathrm{rank}_K(T_1 u_{b_1}, \dots, T_n u_{b_n}) < n \right\}.$$

### Code-Äquivalenz (neue Prosa-Herleitung, noch gegenzulesen)
Definiere die beiden $\mathbb{F}_s$-linearen (additiven) Codes über dem Blockalphabet $K^2$ (Größe $s^2$):
* **Primalcode:** $C = \{ (T_1^T w, \dots, T_n^T w) : w \in K^D \} \subset (K^2)^n$, Dimension $D = n + r - 1$ (bei vollem Spann).
* **Dualcode:** $C^\perp = \{ (v_1, \dots, v_n) \in (K^2)^n : \sum_{i=1}^n T_i v_i = 0 \} \subset (K^2)^n$, Dimension $2n - D = n - r + 1$.

Jedes projektive Codewort $[v] \in \mathbb{P}(C^\perp)$ mit Block-Hamming-Gewicht $\mathrm{wt}(v)$ definiert eine Menge $Z([v]) \subset \mathrm{PG}(1,s)^n$ der Größe $q^{n - \mathrm{wt}(v)}$ (an jeder Position $i$ mit $v_i \neq 0$ ist das projektive Symbol $[v_i]$ fixiert; an den übrigen $n - \mathrm{wt}(v)$ Positionen ist das Symbol frei aus $\mathrm{PG}(1,s)$ wählbar).

Bezeichnet $N_d$ die Anzahl der Wörter $b \in A_T$, für die der Kern der Matrix $(T_1 u_{b_1}, \dots, T_n u_{b_n})$ die Dimension $d \ge 1$ hat, dann gehört jedes solche Wort zu genau $(s^d - 1)/(s - 1)$ projektiven Elementen $[v] \in \mathbb{P}(C^\perp)$. Doppelzählung und die MacWilliams-Identität für Blockgewichte über $K^2$ liefern (für $r = 2$, analog mit $s^{r-1}$ für allgemeines $r$):

$$|A_T| + s N_2 + (s + s^2) N_3 + \dots = \sum_{[v] \in \mathbb{P}(C^\perp)} q^{n - \mathrm{wt}(v)} = \frac{W_{C^\perp}(q, 1) - q^n}{s - 1} = \frac{W_C(q, 1) - s^{r-1} q^n}{s^{r-1}(s - 1)}.$$

Diese Identität zerlegt die Zufallserwartung für $r = 2$,
$$\frac{s^{n-1} - 1}{s - 1} \left(\frac{q}{s}\right)^n \approx \frac{(s+1)^2}{s(s-1)} q^t = \left(1 + \frac{3}{s} + O(s^{-2})\right) q^t,$$
präzise in ihre zwei Ursachen: **$+2/s$** aus dem projektiven Faktor $(q/s)^2 = (1 + 1/s)^2$ und **$+1/s$** aus dem Nenner $s - 1$.

---

## 3. Weg A: Die theoretische Krönung

### Teil A1: Die Konstantenlücke $[1, 3]$ für $q \cdot \gamma(q)$

**Ausgangslage:** Für $q = s+1$ stehen die formalisierte Untergrenze $\approx 1/(2q)$ (B2), die gegengelesenen Prosa-Untergrenzen D9/D10 ($\ge (1 - o(1))/q$) und K3D ($\ge 121/(120q)$) sowie die Rang-Obergrenze $\le (3 + o(1))/q$ nebeneinander; innerhalb der Rang-Klasse gilt die Klassengrenze RG ($\ge 1/q$).

#### Ansatz A1.1: Schärfe der Rang-Klasse ($W_{C^\perp}(q,1)$ und Mehrfachüberdeckung $s N_2$)
Um innerhalb von $A_T$ unter $3/q$ zu kommen, gibt es laut Grundgleichung nur zwei Hebel:
1. **$W_{C^\perp}(q, 1)$ systematisch unter die Zufallserwartung drücken:** Da das Maximum von $\binom{n}{w}(s^2-1)^w q^{n-w}$ bei $w/n = 1 - 1/s$ liegt (tief im Inneren der Gewichtsverteilung, weit über der Singleton-Schranke $1/2$), eliminiert reine Minimaldistanz-Optimierung nur kleine Gewichte und dürfte den Faktor $3/q$ für $t \to \infty$ voraussichtlich nicht senken.
2. **Mehrfachüberdeckung $s N_2$ auf führende Ordnung $\Omega(q^{t-1})$ heben:** Im kleinen Testmodell ($n = 5, t = 3, r = 2, D = 6, s \ge 4$) zeigt eine Blockwahl $T_i(x,y) = (x p_i, y p_i) \in K^3 \oplus K^3$ mit fünf Punkten $p_i \in \mathrm{PG}(2,s)$ in allgemeiner Lage, dass $s N_2$ lokal tatsächlich führende Ordnung erreichen kann ($|A_T| = q^3 + 2q^2 - 2q$ statt $q^3 + 3q^2 - 3q$). Für $t \to \infty$ verliert diese spezielle Aufspaltung den Gewinn jedoch wieder, da konstante Wörter Maß $q^{1-n}$ haben.

* **Kontrollpunkt:** (a) Mittels Delsarte-/MacWilliams-LP für $W_C, W_{C^\perp}$ prüfen, ob sich die Klassengrenze RG über $1/q$ Richtung $2/q$ oder $3/q$ heben lässt; (b) an kleinen Block-Kopplungen ($n = 7, 9, 11$) testen, ob $s N_2$ asymptotisch skaliert.
* **Abbruchkriterium:** Nagelt das MacWilliams-LP $W_{C^\perp}(q,1)$ nahe an der Zufallserwartung fest und laufen kleine gekoppelte Modelle wieder gegen $3/q$, ist $3/q$ voraussichtlich die scharfe Grenze der Rang-Klasse.

#### Ansatz A1.2: Untergrenze schärfen (D9/D10 in F4 + $Q^3$/$Q^4$-Flächen-LP)
* **Sofortgewinn:** D9/D10 ($\gamma(q) \ge (1 - o(1))/q$) sauber in das F4-Manuskript und idealerweise nach Lean hochziehen, sodass das Hauptintervall direkt $[1, 3]$ statt $[1/2, 3]$ lautet.
* **Systematische Erweiterung von K3D:** Die möglichen lokalen Schnitthäufigkeiten einer 2-Flächen-Treffermenge auf $3$- und $4$-dimensionalen Unterwürfeln ($Q^3, Q^4$) als endliches LP (Flag-Algebra-Relaxation) für $q = 3, 4, 5$ exakt lösen.
* **Kontrollpunkt:** LP-Optimum auf $Q^3$-Profilen (und eingeschränkten $Q^4$-Profilen) für $q = 3, 4, 5$ berechnen und die Skalierung gegen $1/q$, $3/(2q)$ und $2/q$ prüfen.
* **Abbruchkriterium:** Sättigt die $Q^3$-Relaxation bereits nahe $121/120$, liefert das LP ein sauberes Methodengrenzen-Resultat (analog zu Theorem C in R1) statt fruchtloser Hand-Optimierung.

---

### Teil A2: Universelles $\gamma(q) = \Theta(1/q)$ für alle großen ganzen $q$

Beim Label-Ansatz mit Lücke $g = q - 1 - s$ steigt die Konstante auf $2g + 3$, was bei allgemeinen $q$ an Primzahllücken scheitert.

#### Dokumentierte Sackgassen (nicht erneut verfolgen)
* **Labeling von unten ($s < q$, Abstand $g$):** Fehler skaliert wie $g/q$, scheitert an Primzahllücken.
* **Fusion oder $\le 2$-$\infty$-Trunkierung von oben ($s > q$, Abstand $h$):** Volle Fusion explodiert für $t \to \infty$ wie $(1 + h/q)^t$; Trunkierung auf höchstens zwei $\infty$-Symbole explodiert im $k=1$-Term wie $n \cdot q^{t-1}$.
* **Produktalphabete / Ringe $\mathbb{Z}/m\mathbb{Z}$ / $\mathbb{P}^1(\mathbb{Z}/m\mathbb{Z})$:** Bei zusammengesetztem $q = q_1 q_2$ oder $m = p_1 p_2$ tritt Rangabfall bereits modulo dem kleinsten Primfaktor auf; Überschuss skaliert wie $\Omega(1/\sqrt{q})$ statt $O(1/q)$.
* **Höhere projektive Räume $\mathrm{PG}(d-1, s)$ ($d \ge 3$):** Für $d = 3$ und $q = s^2 + s + 1$ liefert $D = t + 5$ gültige Überdeckung, aber Überschuss $3/s \approx 3/\sqrt{q}$.
* **Naives Ausdünnen von $\pi^{-1}(A_T)$ auf doppelten Fasern:** Sobald ein Wort $y \in A_T$ zwei Singleton-Koordinaten enthält (fast immer der Fall), ist sein Urbild für dieses Koordinatenpaar eindeutig und nicht streichbar.

#### Ansatz A2.1: Polychromatische 2-Flächen-Färbungen jenseits fester Summenfasern
Jede Färbung $c : Q^{t+2} \to [M]$, bei der jede 2-Fläche alle $M$ Farben trifft, liefert per Schubfachprinzip ein CA der Größe $\le q^{t+2}/M$. Klassische Summenfasern erreichen nur $M = \lfloor (q+1)^2/4 \rfloor$ ($\gamma < 3$), da bei festem Modul ab $t > M$ Gewichte kollidieren. Eine **nicht-lineare / rekursive Färbung** (z. B. über Quasigruppen oder MOLS auf $Q$, die für alle großen $q$ ohne Primzahlpotenz-Bedingung existieren) mit $M = q^2 - O(q)$ würde universelles $\gamma(q) = O(1/q)$ sofort beweisen.
* **Kontrollpunkt:** Per SAT/ILP an $q = 3, 4$ und kleinem $t = 3, 4$ prüfen, ob eine nicht-lineare polychromatische 2-Flächen-Färbung mit $M > \lfloor (q+1)^2/4 \rfloor$ existiert.
* **Abbruchkriterium:** Bleibt $M$ schon bei $q = 3$ bei $4$ oder $5$ stehen oder erzwingt eine einfache Doppelzählung $M \le c q^2$ ($c < 1$) für $t \to \infty$, ist die Zerlegung in disjunkte CAs zu stark.

#### Ansatz A2.2: Empirische Struktursuche am kleinsten Nicht-Primzahlpotenz-Fall $q = 7$
$q = 7$ ist das kleinste Alphabet, für das $q - 1 = 6$ keine Primzahlpotenz ist ($g = 1$).
* **Kontrollpunkt:** Für $q = 7, t \in \{3, 4\}$ prüfen, ob strukturierte oder optimierte Arrays deutlich unter der Label-Schranke liegen und ob sich eine zweistufige Überdeckung (Gerüst + lokale Faser-Balancierung) erkennen lässt.
* **Abbruchkriterium:** Nach einem streng gedeckelten Konzept-Sprint ohne klaren neuen Mechanismus abbrechen und universelles $\gamma(q) = \Theta(1/q)$ prominent als offenes Hauptproblem im F4-Preprint platzieren.

---

### Teil A3: Übergang bei $t = q$ (Langfristlinie, nicht vor F4)

Bei $t = q$ klafft noch ein ganzer Exponent zwischen Untergrenze $\Omega(q^{t-2})$ (B2) und Obergrenze $O(q^{t-1})$ (Rang-Konstruktion). Nach dem Negativresultat R2-LOCH genügen lineare/konkave Lochbudgets nicht; nötig ist eine echte globale Kopplung mehrerer Punktierungen. Dies ist ein eigenständiges Großproblem, das **nach** der F4-Einreichung verfolgt werden sollte.

---

## 4. Weg B: Explizite Konstruktion und Derandomisierung von $A_T$

Über die Dualcode-Identität aus Abschnitt 2 wird die Derandomisierung von $A_T$ zu einem konkreten Codierungsproblem: Gesucht ist ein **expliziter $\mathbb{F}_s$-linearer Code** $C^\perp \subset (K^2)^n$ der Dimension $n - r + 1$, dessen Block-Gewichtsenumerator $W_{C^\perp}(q, 1)$ nahe an der Zufallserwartung liegt.

### Stufe B1: Explizite algebraische Wahl der $T_i$

#### Ansatz B1.1: Explizite Reed–Solomon- / MDS-Codes über $\mathbb{F}_{s^2}$ für $n \le s^2 + 1$
Für gerades $D = n + r - 1$ (für ungerades $D$ mit einer $\mathbb{F}_s$-Koordinaten-Ergänzung) identifiziert man $K^2 \cong \mathbb{F}_{s^2}$ und $K^D \cong \mathbb{F}_{s^2}^{D/2}$ und wählt $C^\perp$ als expliziten **erweiterten Reed–Solomon-Code** $[n, (n-r+1)/2]_{s^2}$ über $\mathbb{F}_{s^2}$.
* **Vorteile:** Null Zufall, $O(n)$ Beschreibungskomplexität (Potenzen von Auswertungspunkten in $\mathbb{F}_{s^2}$), geschlossene Formel für den Gewichtsenumerator $W_{\text{MDS}}(x, y)$. Deckt den gesamten praktisch relevanten Bereich hoher Stärken sowie den R2-/Diagonalbereich $t \approx q$ und $t = 2q - 2$ ab (z. B. für $q = 10, s = 9$ bis $t = 80$).
* **Erstes Indiz:** Im Stichprobentest $n = 5, r = 2$ unterbot der MDS-Code die Zufallserwartung bereits ($s^3 + 6s^2 + 6s + 1$ gegenüber $s^3 + 6s^2 + 16s + \dots$).
* **Kontrollpunkt:** Exakte symbolische und numerische Auswertung von $W_{\text{MDS}}(q, 1)$ gegen die Zufallsschranke für $r = 2, 3$ und alle $n \le s^2 + 1$ ($s \in \{3, 4, 5, 7, 8, 9\}$).
* **Abbruchkriterium:** Sollte $W_{\text{MDS}}(q, 1)$ für bestimmte $(n, s)$ den Mittelwert merklich überschreiten, direkt zu B1.2 übergehen.

#### Ansatz B1.2: Explizite asymptotische Familien für $n \to \infty$ (festes $q$)
Für $t > s^2$ (voller Limes $t \to \infty$) kommen in Frage:
* **Explizite Algebraische-Geometrie-Codes** (Garcia–Stichtenoth-Türme über $\mathbb{F}_{s^2}$) oder **konkatenierte / Wozencraft-Ensemble-Codes** (analog zu Justesen-Codes, wo ein einziger Parameter $O(n)$ die Gewichtsverteilung nahe der Binomialverteilung hält).
* *Hinweis:* Einfache $k$-weise Unabhängigkeit der $T_i$ genügt nicht, da $W_C(q, 1) = \sum_w \prod_{i=1}^n f(T_i^T w)$ ein Produkt über alle $n$ Koordinaten ist.
* **Kontrollpunkt:** Prüfen, ob für eine explizite Wozencraft- oder AG-Familie eine beweisbare Schranke $W_{C^\perp}(q, 1) \le (1 + O(1/q)) q^t$ folgt.
* **Abbruchkriterium:** Erzeugt der asymptotische Nachweis für $n \to \infty$ unverhältnismäßigen Beweis- oder Lean-Overhead, das RS-Resultat für $n \le s^2 + 1$ als expliziten Hauptsatz abschließen.

### Stufe B2: Ausgabelinearer Stream-Generator und praktischer Nutzen

Statt alle $q^{t+r}$ Wörter durchzumustern, nutzt der Generator direkt die Darstellung
$$A_T = \bigcup_{[v] \in \mathbb{P}(C^\perp)} Z([v]).$$

* **Algorithmus:** Iteriere über alle projektiven Codewörter $[v] \in \mathbb{P}(C^\perp)$ (Anzahl $\approx s^{t+1-r}$) und erzeuge den zugehörigen Subcube $Z([v])$ der Größe $q^{n - \mathrm{wt}(v)}$. Um Mehrfachausgaben (den $N_2$-Anteil) ohne Speicher-Hashmap zu vermeiden, wird ein Wort $b \in Z([v])$ genau dann ausgegeben, wenn $[v]$ der lexikographisch kleinste Kernvektor von $M(b)$ ist (prüfbar in $\mathrm{poly}(n)$ per Gauß-Elimination).
* **Laufzeit & Speicher:** Deterministische Erzeugung in Zeit $\tilde{O}(|A_T|)$ statt $O(q^{t+r})$ bei $O(\mathrm{poly}(n))$ Arbeitsspeicher – inklusive eines **On-the-fly-Testoracles**, das zu jeder vorgegebenen $t$-Tupel-Kombination in $O(t^3)$ eine deckende Testzeile berechnet.
* **Kontrollpunkt:** Prototyp für die explizite RS-Familie ($r = 2, s = 4, 5, 7, t \in \{3, 4, 5, 6\}$) implementieren, exakte Größen messen und mit zwei unabhängigen Verifiern prüfen.

---

## 5. Empfohlene Sprint-Reihenfolge

Da beide Wege auf der **Dualcode-/Gewichtsenumerator-Identität** aufbauen, empfiehlt sich ein gestaffelter, günstiger Doppel-Einstieg vor der endgültigen Festlegung des F4-Zuschnitts:

| Schritt | Aufgabe | Ziel / Entscheidungskriterium |
|---|---|---|
| **1. Fundament** | Dualcode-/MacWilliams-Identität für $A_T$ unabhängig gegenlesen (und ggf. in Lean skizzieren) | Gesicherte gemeinsame Basis für Weg A und Weg B |
| **2. Quick Win (Weg B)** | Exakte Auswertung von $W_{\text{MDS}}(q, 1)$ für explizite RS-Codes ($n \le s^2 + 1$) + kleiner Generator-Prototyp | Prüft sofort, ob F4 um einen **expliziten, deterministischen Hauptsatz** (inkl. CIT-Generator) erweitert werden kann |
| **3. Quick Win (Weg A)** | D9/D10 in F4 einziehen + $Q^3$-LP für $q = 3, 4, 5$ und MacWilliams-LP für RG lösen | Schärft das Hauptintervall auf $[1, 3]$ und klärt, ob innerhalb von $A_T$ oder mit $Q^3$-Profilen noch Luft ist |
| **4. Entscheidung** | Kurz-Sprint auf universelles $q$ (A2.1/A2.2) **nur**, wenn Zeitbudget frei ist; danach F4-Preprint einfrieren | Verhindert Endlos-Schleifen; sichert zeitnahe Publikation |