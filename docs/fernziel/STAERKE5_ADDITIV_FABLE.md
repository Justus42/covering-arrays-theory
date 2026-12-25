Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: additive Codes

25.12.2026 · STAERKE5-ADDITIV · Fable (Claude Code, Cloud-Sitzung) · Basis `main @ 55f12ec` (nach Merge #766) · Handbeweise **nicht gegengelesen (C)**; Rechnungen mit Befehl in §6. Kein Schreibzugriff auf das Repo: Bericht und Programme liegen als Dateien bei, nichts ist committet, nichts eingetragen.

Grundlage: [Lemma Λ, Satz DH, Lemma E](STAERKE5_HALBKOERPER_D_OPUS.md); [Satz D](STAERKE5_DESARGUES_OPUS.md); THEOREMS Nr. 358 (Satz S5), 359 (Lemma U), 364 (Satz L), 369, 373, 376, 380–385, 391, 395, 397; Abnahme 2, Nachträge 255, 265, 266.
Literatur (im Netz nachgeschlagen, §7): Penttila–Van de Voorde 2013; Ball–Gamboa–Lavrauw 2023; Adriaensen–Ball 2023; Pavese–Santonastaso 2026; Dover 2019 (Tabelle der 21 Translationsebenen der Ordnung 25); Dempwolff 1994 (nur Katalogeintrag).

Bezeichnungen. $q=p^h$ ungerade, $C\subseteq\mathbb F_q^{\,q+2}$ ein **additiver** ($\mathbb F_p$-linearer) $(q+2,q^5,q-2)_q$-Code. $K_i$ ist der Kern der $i$-ten Koordinate, $C_S=\bigcap_{i\in S}K_i$ für eine Spaltenmenge $S$; für $|S|\le5$ ist $\dim_{\mathbb F_p}C_S=(5-|S|)h$. Jeder Dreierschnitt ist eine Nebenklasse eines $Z_T=C_T$ mit $|T|=3$; es genügt also $Z_T$. $A(Z)$ ist die affine Ebene, $\Pi(Z)$ ihre duale projektive Ebene, „Bogen der Form“ wie in Satz D. Im Bild von $A(Z)$ ist ein Bogen der Form eine Wahl von je einer Geraden aus jeder der $q-1$ sichtbaren Parallelklassen, von denen keine drei durch einen Punkt gehen.

## Teil 1 · Ergebnis und Urteil

**Urteil in sechs Sätzen.**
(1) **Für $q=25$ gibt es keinen additiven $(27,25^5,23)_{25}$-Code.** Das ist eine vollständige Rechnung über alle Spreads von $PG(3,5)$ (eigene Aufzählung, 21 Klassen), ohne Annahme. Stärker: In keinem $(27,25^5,23)_{25}$-Code, auch keinem nichtlinearen, ist ein Dreierschnitt nach Umbenennung additiv.
(2) **Für $q=27$ gilt dasselbe**, bedingt auf Dempwolffs Klassifikation der Translationsebenen der Ordnung 27 (sieben Ebenen; die sieben Spreads sind hier gefunden und unterschieden, ihre Vollständigkeit ist zitiert, nicht gerechnet).
(3) Der Grund ist gröber als die Lokalform: **In allen 20 nicht desarguesschen Translationsebenen der Ordnung 25 und bei jedem Paar verborgener Klassen gibt es überhaupt keinen Bogen der Form.** Bei Ordnung 27 gibt es Bögen der Form nur in der Halbkörperebene (verallgemeinerter verschränkter Körper) und dort nur, wenn die Scherungsklasse verborgen ist (Typ I). (E_V) und (H_V) werden für $q=25$ also gar nicht gebraucht, weil es nichts zu ergänzen gibt.
(4) **Allgemein** ($q\ge15$) folgt der Ausschluss additiver Codes aus einer einzigen Aussage: **(PE)** „jeder Pseudo-Bogen aus $q$ Elementen in $PG(3h-1,p)$ liegt in einem Pseudo-Oval“. Das ist Satz S5 (Nr. 358) in additiver Sprache; (H_V), Satz W und (Ü) fallen weg. (PE) ist in der Literatur als offene Frage benannt (Penttila–Van de Voorde 2013, nach Bemerkung 9).
(5) **Die Additivität zwingt die Bögen nicht zu DO-Bögen.** Sie macht aus (E) aber eine lineare Frage: Die Ergänzbarkeit einer additiven Fastebene ist gleichwertig dazu, dass **ein** Paar verborgener Klassen einen „dünnen“ Teilraum aufspannt (Lemma D). Von Segres Beweis überleben zwei von drei Schritten: die Zählung (§3.3) und ein Tangentenlemma, aber nur als Determinante (Lemma DT, über ein Wilson-Lemma für Spreizmengen). Der dritte Schritt (algebraische Hüllkurve, Bézout) hat ohne Körperstruktur kein Gegenstück. Dort ist die Wand.
(6) **Nicht gangbar** sind Dualität und Gewichtsverteilung (keine neue Bedingung) und die Schranke von Thas (für $k=5$ nur $n\le q+3$); Einzelheiten in §4.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Lemma 1.** Die Wörter mit Nullstellenmenge genau $T$ ($|T|=3$) sind $2(q-1)$ Stück und bilden mit $0$ zwei $h$-dimensionale Teilräume $a_T,b_T$. Das sind die beiden Bruck-Zusatzklassen von $A(Z_T)$. | Handbeweis (C), auf Bruck (S0) | $q\ge5$ ungerade, $C$ additiv |
| **Lemma 2 (N3).** Jedes nicht kopunktale Tripel von Geraden aus drei sichtbaren Klassen von $A(Z_T)$ liegt in mindestens drei Bögen der Form. | Handbeweis (C), elementar; ist Satz L (c), Nr. 364 (B), im additiven Fall | wie oben |
| **Satz A25.** Kein additiver $(27,25^5,23)_{25}$-Code. Kein $(27,25^5,23)_{25}$-Code hat einen nach Umbenennung additiven Dreierschnitt. | **Rechnung**, vollständig: Aufzählung aller 451 480 normierten Spreizmengen, 21 Klassen, 237 Bahnen von Klassenpaaren; Gegenproben §6. Zweiter Teil zusätzlich auf Lemma Λ (C) und Satz L (B) | $q=25$ |
| **Befund Z25.** In jeder der 20 nicht desarguesschen Translationsebenen der Ordnung 25 gibt es bei keinem Paar verborgener Klassen einen Bogen der Form. $PG(2,25)$: genau 2 je Tripel, $2q^2(q-1)$ insgesamt. | Rechnung, vollständig | $q=25$ |
| **Folgerung K25.** Additive MDS-Codes über $\mathbb F_{25}$ mit $k\ge5$ haben Länge $n\le k+21$. | aus Satz A25, Verkürzen | $q=25$ |
| **Folgerung P25.** Jeder Pseudo-Bogen aus mindestens 25 Geraden in $PG(5,5)$ liegt in einem Pseudo-Kegelschnitt; jeder additive $(n,25^3,n-2)_{25}$-Code mit $n\ge25$ ist zu einem linearen Code äquivalent. (PE) gilt für $q=25$. | Befund Z25 und Lemma D, plus Literatur aus zweiter Hand (Steinke 2000, Casse–Thas–Wild 1985, zitiert nach Penttila–Van de Voorde) | $q=25$, $k=3$ |
| **Satz A27.** Kein additiver $(29,27^5,25)_{27}$-Code; kein solcher Code mit einem additiven Dreierschnitt. | Rechnung über sieben Spreads; Vollständigkeit der Liste: Dempwolff 1994 (**zitiert**) | $q=27$ |
| **Befund Z27.** Ordnung 27: In den fünf nicht desarguesschen Ebenen ohne Scherungsklasse gibt es bei keinem Klassenpaar einen Bogen der Form. In der Halbkörperebene gibt es keinen an den 351 Paaren ohne Scherungsklasse (Typ II) und genau 2 modulo Translationen an den 27 Paaren mit Scherungsklasse (Typ I). $PG(2,27)$: $2(q-1)=52$. | Rechnung | $q=27$ |
| **Lemma D (dünn).** Eine additive Fastebene $N(X,Y)$ ist genau dann ergänzbar, wenn es $i\ne j$ und verborgene Klassen $\tau_i,\tau_j$ gibt, sodass kein Wort $\ne0$ aus $\tau_i\oplus\tau_j$ zwei Nullstellen hat. Die Ergänzung ist dann additiv. | Handbeweis (C); eine Richtung benutzt Lemma U (Nr. 359, B) | $q\ge5$ ungerade |
| **Satz RA (Reduktion).** $q\ge15$: In einem additiven $(q+2,q^5,q-2)_q$-Code ist über jedem Tripel mindestens einer der drei Pseudo-Bögen aus $q$ Elementen vollständig. Also: (PE) ⇒ kein additiver Code. | Lemma D (C) + Satz S5 (Nr. 358, B) | $q\ge15$ ungerade |
| **Zählidentitäten** für die $2q$ verborgenen Klassen einer additiven Fastebene: Parität, erstes und zweites Moment; im ergänzbaren Fall ist die Verteilung erzwungen. | Handbeweis (C), elementar | $q$ ungerade |
| **Lemma WS (Wilson für Spreizmengen).** Für jede Spreizmenge $\Sigma_0\ni0$ aus $p^h$ Matrizen in $M_h(\mathbb F_p)$ ist $\prod_{\sigma\ne0}\det\sigma=(-1)^h$. | Handbeweis (C); Rechnung: alle 23 Spreads der Ordnungen 9 und 25 mit allen Bezugspaaren, 40 Spreads der Ordnung 49 | $p$ ungerade, jedes $h$ |
| **Lemma DT (determinantales Tangentenlemma).** Für drei Elemente eines Pseudo-Bogens aus $q$ Elementen gilt $\prod_{i=1}^3\det(\tau_i)\det(\tau_i')=(-1)^h$ für die je zwei Tangentialräume. Für Pseudo-Ovale: $\det\tau_1\det\tau_2\det\tau_3=(-1)^h$. Für $h=1$ ist das Segres Lemma. | Handbeweis (C) aus Lemma WS | $q>4$ ungerade |
| **Vermutung (Z).** Eine Translationsebene ungerader Ordnung trägt bezüglich zweier verborgener Klassen nur dann einen Bogen der Form, wenn sie desarguessch ist oder eine Halbkörperebene, deren Scherungsklasse verborgen ist. | **Vermutung**; gerechnet: Ordnung 9, 25 vollständig, 27 27 für die sieben Ebenen vollständig | — |

Keine Aussage über einen Tabellenwert: Die Sätze betreffen nur additive Codes und Codes mit einem additiven Dreierschnitt. Nichts davon ist eingetragen. Ob Satz A25 in der Literatur steht, habe ich nur über drei Suchanfragen geprüft (§7): Ball–Gamboa–Lavrauw nennen $\mathbb F_{25}$ und $\mathbb F_{27}$ ausdrücklich offen. **Nicht als neu melden**, bevor eine Literaturwache gelaufen ist.

### 1. Wörterbuch: additive Codes, Pseudo-Bögen, Ebenen

**1.1 Pseudo-Bogen.** Sei $U=C^*$ der $\mathbb F_p$-Dualraum ($\dim 5h$) und $A_i=K_i^\perp$ ($\dim h$). MDS heißt: je fünf der $A_i$ bilden eine direkte Summe. Das ist ein Pseudo-Bogen aus $q+2$ Elementen in $PG(5h-1,p)$ (Ball–Gamboa–Lavrauw; Adriaensen–Ball). Der Quotient nach $A_X\oplus A_Y$ ist ein Pseudo-Bogen $\mathcal K_{XY}$ aus $q$ Elementen in $PG(3h-1,p)$, dual dazu der Teilcode $N_{XY}=C_{\{X,Y\}}$ (die Laguerre-Fastebene $N(X,Y)$). Der Quotient nach drei Elementen ist eine partielle Spreizung mit $q-1$ Elementen, dual dazu $Z_T$.

| Code | Geometrie |
|---|---|
| $C$, additiv, $(q+2,q^5,q-2)_q$ | Pseudo-Bogen aus $q+2$ Elementen in $PG(5h-1,p)$ |
| $N_{XY}=C_{\{X,Y\}}$, $\dim 3h$, Länge $q$ | Pseudo-Bogen aus $q$ Elementen in $PG(3h-1,p)$; Laguerre-Fastebene |
| $Z_T=C_T$, $\dim 2h$ | Translationsebene $A(Z_T)$, Spreizung $\{C_{T\cup j}\}\cup\{a_T,b_T\}$ |
| Wörter mit Nullstellenmenge genau $T$ | die zwei Zusatzklassen $a_T,b_T$ (Lemma 1) |
| Wort $c\in N_{XY}\setminus Z_T$ | Bogen der Form in $A(Z_T)$ (Lemma 2) |
| $N_{XY}$ verlängerbar auf Länge $q+1$ | $\mathcal K_{XY}$ liegt in einem Pseudo-Oval; Fastebene ergänzbar (Lemma D) |

**1.2 Lemma 1 (verborgene Klassen).** *Sei $T$ ein Tripel von Spalten, $J$ das Komplement. Die Menge $W_T$ der Wörter aus $C$ mit Nullstellenmenge genau $T$ hat $2(q-1)$ Elemente, und $W_T\cup\{0\}=a_T\cup b_T$ mit zwei $h$-dimensionalen Teilräumen, $a_T\cap b_T=0$. Zusammen mit den $S_j=C_{T\cup\{j\}}$, $j\in J$, bilden sie die Spreizung der Translationsebene $A(Z_T)$.*

*Beweis.* Ein Wort $\ne0$ aus $Z_T$ hat höchstens vier Nullstellen. Die $S_j\setminus0$ sind disjunkt, je $q-1$ Wörter. Also $|W_T|=q^2-1-(q-1)^2=2(q-1)$. Die $S_j$ sind eine partielle Spreizung von $Z_T$ mit $q-1$ Komponenten, das zugehörige Netz hat Defizienz 2. Nach Bruck (S0, $q>4$) hat es genau eine Ergänzung. Jede Translation $z\mapsto z+u$, $u\in Z_T$, ist ein Automorphismus des Netzes, der jede Klasse festlässt, also wegen der Eindeutigkeit eine Kollineation von $A(Z_T)$; sie hat ungerade Ordnung $p$ und lässt deshalb beide Zusatzklassen fest (das ist Lemma Λ). Sei $\ell$ die Gerade einer Zusatzklasse durch $0$. Für $u\in\ell$ ist $\ell+u$ die Gerade derselben Klasse durch $u$, also $\ell+u=\ell$. Damit ist $\ell$ eine Untergruppe der Ordnung $q$, also ein $\mathbb F_p$-Teilraum der Dimension $h$. Ihre Punkte $\ne0$ liegen auf keiner Netzgeraden durch $0$, also in $W_T$. Zwei Zusatzklassen geben $2(q-1)$ solche Punkte, das ist ganz $W_T$. $\square$

**1.3 Lemma 2 (Familienbögen; (N3)).** *Sei $T=\{X,Y,W\}$. (a) Für $c\in N_{XY}\setminus Z_T$ sind die Geraden $L_j(c)=\{z\in Z_T:z_j=c_j\}$, $j\in J$, ein Bogen der Form. (b) Sind $L_1,L_2,L_3$ Geraden aus drei verschiedenen sichtbaren Klassen ohne gemeinsamen Punkt, so gibt es genau je ein Wort $c^W\in N_{XY}$, $c^X\in N_{YW}$, $c^Y\in N_{XW}$, dessen Bogen die drei Geraden enthält, und die drei Bögen sind verschieden.*

*Beweis.* (a) Läge $z$ auf drei der Geraden, hätte $c-z$ fünf Nullstellen, also $c=z\in Z_T$. (b) Fünf Koordinaten bestimmen ein Wort. $c^W_W\ne0$, sonst wäre $c^W\in Z_T$ ein gemeinsamer Punkt. Stimmten $c^W$ und $c^X$ auf $J$ überein, so auf $q-1+1\ge5$ Stellen, also $c^W=c^X\in Z_T$. $\square$

**(N3)** heißt im Folgenden die Bedingung „jedes nicht kopunktale Tripel aus drei sichtbaren Klassen liegt in mindestens drei Bögen der Form“ an eine Translationsebene mit zwei ausgezeichneten Klassen. Ein additiver Code verlangt (N3) für **jede** der $\binom{q+2}{3}$ Ebenen $A(Z_T)$ mit dem Paar $\{a_T,b_T\}$. Für den Ausschluss genügt eine.

**1.4 Bekanntes dazu.** Für $q=p$ ist additiv gleich linear (Satz D erledigt das). Für $q=9$ ist alles bekannt (Nr. 324, 363; Ball–Gamboa–Lavrauw klassifizieren alle additiven MDS-Codes über $\mathbb F_9$). Der kleinste Fall danach ist $q=25$, dann 27, 49, 81.

### 2. Die Rechnung: $q=25$ und $q=27$

**2.1 Verfahren.** Jede Translationsebene der Ordnung $p^h$ mit Kern $\supseteq\mathbb F_p$ kommt von einer Spreizung von $\mathbb F_p^{2h}$. Nach Wahl dreier Komponenten als $x=0$, $y=0$, $y=x$ ist sie eine **normierte Spreizmenge**: $q$ Matrizen $\Sigma_0\subset M_h(\mathbb F_p)$ mit $0,I\in\Sigma_0$ und invertierbaren Differenzen; Komponenten $y=x\sigma$ und $x=0$. Die erste Zeile durchläuft dabei jeden Vektor genau einmal. $A(Z_T)$ mit $\{a_T,b_T\}$ ist eine solche Ebene mit einem ungeordneten Paar von Komponenten. Für (N3) zähle ich je Ebene und je Paar die Bögen der Form durch ein Tripel $(L_1,L_2,L_3)$: $L_1,L_2$ durch den Ursprung in den ersten beiden sichtbaren Klassen, $L_3$ in der dritten, nicht durch den Ursprung. Die Summe über alle $L_3$ ist die Zahl **aller** Bögen der Form modulo Translationen.

**2.2 Ordnung 25, Spreads.** `spreads.c` zählt alle normierten Spreizmengen über $\mathbb F_5$ auf: **451 480** (6,8 Mio. Knoten, 1,2 s). `classify.c` zerlegt sie mit erzeugenden Umnormierungen in **21 Klassen** unter $GL(4,5)$. `stab.c` zählt je Klasse unabhängig den Stabilisator in $GL(4,5)$; in allen 21 Klassen gilt Klassengröße · Stabilisator $=7\,488\,000=|GL(4,5)|\cdot15600/(806\cdot625\cdot480)$ (Bahnformel). Die 21 Stabilisatorordnungen stimmen als Multimenge mit den Gruppenordnungen in Dovers Tabelle der 21 Ebenen von Czerwinski–Oakden überein (dort Gruppenordnung $=625\cdot$ Stabilisator). Die Zahl aller Spreads von $PG(3,5)$ ist danach $451\,480\cdot15\,500=6\,997\,940\,000$. Die Bahnformel belegt zugleich, dass jede gefundene Klasse eine volle Bahn ist; die Summe 451 480 ergibt sich auch aus Dovers 21 Gruppenordnungen. Satz A25 hängt damit an keiner zitierten Klassifikation.

| Klasse | Stabilisator in $GL(4,5)$ | normierte Spreizmengen | Ebene nach Dover (Zuordnung über die Gruppenordnung) | Bahnen von Klassenpaaren | Bögen der Form mod Translationen | Paarbahnen mit (N3) |
|---|---|---|---|---|---|---|
| 83 | 748800 | 10 | S1, desarguessch | 1 | 48 $=2(q-1)$ | 0 |
| 8495 | 7680 | 975 | B5 | 5 | 0 | 0 |
| 7 | 5760 | 1300 | S2, Hall | 8 | 0 | 0 |
| 41 | 4608 | 1625 | A2, exzeptioneller Fastkörper | 6 | 0 | 0 |
| 7688 | 2880 | 2600 | B4, Hering | 5 | 0 | 0 |
| 213 | 2400 | 3120 | A3, Fisher | 6 | 0 | 0 |
| 11 | 2304 | 3250 | S4, André, regulärer Fastkörper | 8 | 0 | 0 |
| 8 | 1152 | 6500 | S3 (André) oder S5 (subregulär) | 11 | 0 | 0 |
| 3 | 1152 | 6500 | S3 (André) oder S5 (subregulär) | 9 | 0 | 0 |
| 214 | 576 | 13000 | A1 oder A6 | 15 | 0 | 0 |
| 0 | 576 | 13000 | A1 oder A6 | 12 | 0 | 0 |
| 2 | 480 | 15600 | A7 | 8 | 0 | 0 |
| 7690 | 384 | 19500 | B7 | 15 | 0 | 0 |
| 17 | 288 | 26000 | A4 | 15 | 0 | 0 |
| 8814 | 208 | 36000 | B1 oder B2, fahnentransitiv | 10 | 0 | 0 |
| 8812 | 208 | 36000 | B1 oder B2, fahnentransitiv | 10 | 0 | 0 |
| 7686 | 192 | 39000 | A8 oder B6 | 16 | 0 | 0 |
| 16 | 192 | 39000 | A8 oder B6 | 12 | 0 | 0 |
| 7680 | 144 | 52000 | B3 | 18 | 0 | 0 |
| 5362 | 128 | 58500 | B8 | 21 | 0 | 0 |
| 1 | 96 | 78000 | A5 | 26 | 0 | 0 |

Summen: 451 480 normierte Spreizmengen, 237 Paarbahnen, $3{,}32\cdot10^9$ Suchknoten. „Klasse“ ist die Kennung in `output.txt`. Wo zwei Ebenen dieselbe Gruppenordnung haben, ist die Zuordnung zu Dovers Namen offen; für das Ergebnis ist sie unerheblich. Klasse 7 (Hall) bestätigt Nr. 362 („an der Translationslinie kein Bogen der Form“) mit einem anderen Programm.


**2.3 Satz A25.** *Es gibt keinen additiven $(27,25^5,23)_{25}$-Code. Genauer: Keine Translationsebene der Ordnung 25 erfüllt (N3) für irgendein Paar von Parallelklassen.*

*Beweis.* Lemma 2 und die Tabelle: In den 20 nicht desarguesschen Klassen ist die Zahl der Bögen der Form in allen 236 Paarbahnen null, in $PG(2,25)$ liegt jedes der 24 geprüften Tripel in genau zwei Bögen (alle 325 Paare sind dort eine Bahn). $\square$

**Zusatz (nichtlineare Codes).** Ist in einem beliebigen $(27,25^5,23)_{25}$-Code ein Dreierschnitt $Z$ nach Umbenennung additiv, so ist $V(Z)$ Translationspunkt von $\Pi(Z)$ (Lemma Λ, C), $A(Z)$ also eine Translationsebene der Ordnung 25, und Satz L (c) (Nr. 364, B) verlangt (N3). Das gibt es nicht. In der Sprache von [Halbkörper-D](STAERKE5_HALBKOERPER_D_OPUS.md): Bei Ordnung 25 trägt keine Lage am Translationspunkt einer dualen Translationsebene eine Lokalform, und außerhalb von $PG(2,25)$ nicht einmal einen Bogen der Form.

**2.4 Folgerungen für $q=25$.**

- **K25.** Ein additiver $(n,25^k,n-k+1)_{25}$-Code mit $k\ge5$ hat $n\le k+21$: Festhalten von $k-5$ Nullen gibt einen additiven $(n-k+5,25^5)$-MDS-Code. Thas' Schranke gibt $k+23$, Satz K (Nr. 357) $k+22$.
- **P25.** Sei $\mathcal K$ ein Pseudo-Bogen aus 25 Geraden in $PG(5,5)$, $N$ der duale Code (Länge 25, $\dim_{\mathbb F_5}N=6$). Für jedes Element $i$ und jedes $c\in N\setminus H_i$ ist $\{L_j(c)\}_{j\ne i}$ ein Bogen der Form in der Ebene von $H_i$ (Beweis wie Lemma 2 (a)). Nach Befund Z25 ist diese Ebene desarguessch, und zwar für jedes $i$. Dann: (1) Steinke 2000 (zitiert als Satz 10 bei Penttila–Van de Voorde): Eine Fastebene ungerader Ordnung $\ge7$ mit einer desarguesschen Ableitung ist zur miquelschen Laguerre-Ebene ergänzbar. (2) Lemma D: Die Ergänzung ist additiv, also ein (duales) Pseudo-Oval. (3) Casse–Thas–Wild 1985 (dort Satz 7): Ein Pseudo-Oval in ungerader Charakteristik mit einer desarguesschen Ableitung ist ein Pseudo-Kegelschnitt. Also liegt $\mathcal K$ in einem Pseudo-Kegelschnitt: **(PE) gilt für $q=25$**, jedes Pseudo-Oval in $PG(5,5)$ ist ein Pseudo-Kegelschnitt, und jeder additive $(n,25^3,n-2)_{25}$-Code mit $n\ge25$ ist zu einem linearen äquivalent (Kriterium bei Adriaensen–Ball und Pavese–Santonastaso). Dasselbe folgt direkt aus Korollar 20 von Penttila–Van de Voorde, wenn der zweitgrößte vollständige Bogen in $PG(2,25)$ weniger als 25 Punkte hat ($m_2'(25)=21$, **aus dem Gedächtnis**). Für $n=26$ ist das der Fall „so gut wie linear“, den Ball–Gamboa–Lavrauw für $\mathbb F_{25}$ offen lassen. Belegart: Rechnung plus Literatur aus zweiter Hand.

**2.5 Ordnung 27.** Eine vollständige eigene Aufzählung der Spreizmengen aus $3\times3$-Matrizen über $\mathbb F_3$ war mir zu teuer (Vorlauf: 2358 Lösungen in 60 s, erwartet 4 253 616). Stattdessen: `sample3.c` zieht 300 Spreizmengen mit zufälliger Suchreihenfolge, `inv3.c` trennt sie mit einer Invariante in sechs Klassen; dazu die desarguessche. Die Stabilisatorordnungen in $GL(6,3)$ (exakt gezählt) sind

| Vertreter | Stabilisator | normierte Spreizmengen $=220\,776\,192/\text{Stab}$ | Ebene (Zuordnung über die Gruppe, **nicht geprüft**) |
|---|---|---|---|
| 1 | 1 533 168 | 144 | desarguessch, $\Gamma L(2,27)$ |
| 2 | 168 | 1 314 144 | fahnentransitiv |
| 3 | 162 | 1 362 816 | Sherk |
| 4 | 168 | 1 314 144 | fahnentransitiv |
| 5 | 2184 | 101 088 | Hering, $SL(2,13)$ |
| 6 | 2028 | 108 864 | André |
| 7 | 4212 | 52 416 | verallgemeinerter verschränkter Körper (Halbkörper) |

Sieben paarweise inäquivalente Spreads. Nach Dempwolff (1994) gibt es bis auf Isomorphie genau sieben Translationsebenen der Ordnung 27; damit ist die Liste vollständig. **Diese Vollständigkeit ist zitiert, nicht gerechnet.** Eine volle Aufzählung müsste 4 253 616 normierte Spreizmengen liefern; das wäre die Gegenprobe.

| Vertreter | Ebene | Scherungsklassen | Bahnen von Klassenpaaren (Größen) | Bögen der Form mod Translationen |
|---|---|---|---|---|
| 1 | desarguessch | alle 28 | 1 (378) | 52 $=2(q-1)$, je Tripel genau 2 |
| 2 | fahnentransitiv | keine | 6 (84, 84, 84, 84, 14, 28) | 0 |
| 3 | Sherk | keine | 6 (81, 81, 27, 81, 81, 27) | 0 |
| 4 | fahnentransitiv | keine | 9 (42, 42, 42, 84, 84, 42, 14, 14, 14) | 0 |
| 5 | Hering | keine | 3 (182, 182, 14) | 0 |
| 6 | André | keine | 6 (78, 78, 169, 26, 26, 1) | 0 |
| 7 | Halbkörper | eine | 2 (351, 27) | 351 Paare ohne Scherungsklasse (Typ II): 0; 27 Paare mit Scherungsklasse (Typ I): 2, je Tripel höchstens 1 |

Gezählt sind alle 13 Tripelklassen je Paarbahn (vollständig, $4{,}50\cdot10^9$ Knoten). Der Wert 2 an Typ I sind die $2\cdot729=1458$ Bögen aus Nr. 369, also genau die DO-Bögen ($|N_m|-1=2$).


**Satz A27.** *Unter Dempwolffs Klassifikation gibt es keinen additiven $(29,27^5,25)_{27}$-Code, und kein $(29,27^5,25)_{27}$-Code hat einen nach Umbenennung additiven Dreierschnitt.* Beweis wie A25. Für `tw27` an Typ I war das schon Nr. 369; neu sind die übrigen fünf Ebenen und alle Paare.

**2.6 Befund und Vermutung (Z).** Bei den Ordnungen 9, 25 und 27 trägt eine Translationsebene bezüglich eines Klassenpaars $\{a,b\}$ genau in zwei Fällen Bögen der Form: $PG(2,q)$ mit $2(q-1)$ Bögen modulo Translationen (zwei je Tripel), und die Halbkörperebene der Ordnung 27 an Typ I mit zwei Bögen modulo Translationen (höchstens einer je Tripel). In den übrigen 1 + 20 + 5 Ebenen (Hall(9); alle nicht desarguesschen der Ordnung 25; fahnentransitiv, Sherk, Hering, André bei 27) und an Typ II der Halbkörperebene gibt es keinen einzigen. Insbesondere sind (E_V) und (H_V) an Typ I der Ordnung 27 durch Rechnung wahr: Jeder Bogen der Form ist dort ein DO-Bogen.

**Vermutung (Z).** *Trägt eine Translationsebene ungerader Ordnung bezüglich zweier verborgener Klassen $a,b$ einen Bogen der Form, so ist sie desarguessch oder eine Halbkörperebene, und im zweiten Fall ist $a$ oder $b$ die Scherungsklasse.*

Für $h=2$ gibt es keine echten Halbkörper; dort heißt (Z): **nur $PG(2,p^2)$**. Aus (Z) für $h=2$ folgte ohne weitere Annahme: kein additiver $(p^2+2,p^{10},p^2-2)_{p^2}$-Code, und über P25 hinaus die Linearität aller additiven MDS-Codes der Dimension 3 und Länge $\ge p^2$ über $\mathbb F_{p^2}$. Einen Beweis habe ich nicht. Die Suche stirbt nicht früh (je Paar etwa $1{,}4\cdot10^7$ Knoten, so viele wie in $PG(2,25)$); das Hindernis ist global, nicht lokal. Gegenüber [Halbkörper-D](STAERKE5_HALBKOERPER_D_OPUS.md) sagt (Z) an der Lage am Translationspunkt mehr als (E_V) ∧ (H_V): nicht nur „keine exotischen Bögen an Typ I“, sondern „außerhalb von Typ I gar keine Bögen“.

**Übersetzung in Ovale.** Eine *Parabel* zur Klasse $a$ sei eine Menge von $q$ affinen Punkten, je einer auf jeder Geraden der Klasse $a$, keine drei kollinear; mit dem Fernpunkt $(a)$ ist das ein Oval mit Tangente $\ell_\infty$. Seine $q$ affinen Tangenten liegen in den $q$ Klassen $\ne a$, je eine. Lässt man die Tangente der Klasse $b$ weg, entsteht ein über $b$ ergänzbarer Bogen der Form zum Paar $\{a,b\}$, und jeder solche Bogen entsteht so. (Z) enthält also: Parabeln gibt es außerhalb von $PG(2,q)$ nur in Halbkörperebenen, und nur zur Scherungsklasse. Für die Ordnungen 9, 25, 27 ist das gerechnet. Das passt zu Satz PL/Satz A (Nr. 376) und zu den Büschel-Befunden 25/27.

### 3. Allgemeine Theorie für additive Codes

Durchweg: $N=N_{XY}$ ($\dim 3h$), $I$ die $q$ Spalten außer $X,Y$, $H_i=N\cap K_i$ ($\dim 2h$), $S_{ij}=H_i\cap H_j$ ($\dim h$, $i\ne j$), $a_i,b_i\subset H_i$ die verborgenen Klassen (Lemma 1 mit $T=\{X,Y,i\}$). Je drei $H_i$ schneiden sich trivial.

**3.1 Dünne Teilräume, Lemma D.** Ein Teilraum $E\subseteq N$ heiße **dünn**, wenn jedes Wort $\ne0$ aus $E$ höchstens eine Nullstelle in $I$ hat. Die $a_i,b_i$ sind dünn; dünne Teilräume haben Dimension $\le 2h$.

**Lemma D.** *Gleichwertig sind:*
*(i) $N$ lässt sich zu einem additiven $(q+1,q^3,q-1)_q$-Code verlängern (der Pseudo-Bogen $\mathcal K_{XY}$ liegt in einem Pseudo-Oval);*
*(i′) die Fastebene $N(X,Y)$ ist ergänzbar (als $OA(q^3;3,q+1,q)$, ohne Additivität);*
*(ii) es gibt einen dünnen Teilraum der Dimension $2h$;*
*(iii) es gibt $i\ne j$ und $\tau_i\in\{a_i,b_i\}$, $\tau_j\in\{a_j,b_j\}$ mit $\tau_i\oplus\tau_j$ dünn.*
*Ein dünner Teilraum $D$ der Dimension $2h$ enthält für jedes $l\in I$ genau eine der Klassen $a_l,b_l$, und $D=\tau_i\oplus\tau_j$ für je zwei davon.*

*Beweis.* (ii)⇒(i): Die neue Koordinate sei $N\to N/D\cong\mathbb F_q$. Ein Wort $\ne0$ mit Null in der neuen Spalte liegt in $D$, hat also höchstens eine weitere Nullstelle; alle anderen haben höchstens zwei. (i)⇒(ii): $D$ sei der Kern der neuen Koordinate. (iii)⇒(ii) ist klar. (ii)⇒(iii) und der Zusatz: $\dim(D\cap H_l)\ge h$, und die Wörter $\ne0$ darin haben genau die Nullstelle $l$, liegen also in $a_l\cup b_l$. Ein Teilraum in der Vereinigung zweier Teilräume mit trivialem Schnitt liegt in einem von beiden; also $D\cap H_l\in\{a_l,b_l\}$. (i′)⇒(i): Nach Lemma U (Nr. 359, B) ist die Ergänzung bis auf Umbenennung eindeutig. Translationen mit $u\in N$ bilden Ergänzungen auf Ergänzungen ab, erhalten also die Zerlegung von $N$ in die $q$ Fasern der neuen Spalte. Die Faser $D$ durch $0$ erfüllt $D+u=D$ für $u\in D$, ist also ein Teilraum, und die Fasern sind seine Nebenklassen. $\square$

Das additive Sternkriterium ist damit schärfer als Nr. 360: Ein einziges Klassenpaar entscheidet. Das „flache“ Paar aus Lemma PR (Nr. 359) ist hier das Paar mit dünner Summe.

**Bogenweise Fassung.** Für $c\in N\setminus H_W$ ist der Bogen $\{L_j(c)\}$ in der Ebene von $H_W$ genau dann über die Klasse $\tau_W$ ergänzbar, wenn es $c''\in c+H_W$ gibt, sodass $\tau_W\oplus\mathbb F_p c''$ dünn ist (Ergänzungsgerade $c-c''+\tau_W$). Ist $N$ ergänzbar mit $D\cap H_W=b_W$, so ist jeder Familienbogen über $b_W$ ergänzbar ($c''\in(c+H_W)\cap D$). Die Umkehrung, von bogenweiser Ergänzbarkeit zu (ii), habe ich nicht: Es fehlt die Abgeschlossenheit der dünnen Nebenklassen unter Addition.

**3.2 Satz RA (Reduktion).** *Sei $q=p^h\ge15$ ungerade und $C$ ein additiver $(q+2,q^5,q-2)_q$-Code. Dann ist für je drei Spalten $X,Y,W$ mindestens einer der Pseudo-Bögen $\mathcal K_{XY},\mathcal K_{XW},\mathcal K_{YW}$ (je $q$ Elemente in $PG(3h-1,p)$) in keinem Pseudo-Oval enthalten. Gilt*

- **(PE$_q$)** *jeder Pseudo-Bogen aus $q$ Elementen in $PG(3h-1,p)$, $q=p^h$ ungerade, liegt in einem Pseudo-Oval,*

*so gibt es keinen additiven $(q+2,q^5,q-2)_q$-Code.*

*Beweis.* Satz S5 (Nr. 358, B): Für ungerades $q\ge15$ sind nie alle drei Fastebenen eines Dreierschnitts ergänzbar. Lemma D übersetzt. $\square$

Was das gegenüber Satz DH ändert: (H_V), (W_V), (Ü) und (L_T) kommen nicht mehr vor. Es bleibt eine Ergänzbarkeitsaussage, aber eine im Vektorraum, nicht in der Ebene: (PE) spricht über Teilräume von $\mathbb F_p^{3h}$ und ist für $h=1$ Segres Satz „jeder $q$-Bogen liegt in einem Kegelschnitt“. Bekannt ist (PE) für $q=9$ (Penttila–Van de Voorde, Rechnung) und jetzt $q=25$ (P25). Die Autoren stellen die Frage nach vollständigen Pseudo-Bögen der Größe $q^n$ ausdrücklich als offen.

Kleine $q$: $q=5,7,11,13$ sind prim (additiv = linear, Satz D), $q=9$ ist bekannt. Satz RA deckt also zusammen mit (PE) alle ungeraden $q$ ab.

**3.3 Zählung an den $2q$ verborgenen Klassen.** Sei $\theta=(q-1)/(p-1)$. Für eine $\mathbb F_p$-Hyperebene $\Phi\subset N$, die kein $H_i$ enthält, sei $t(\Phi)$ die Zahl der Klassen $a_i,b_i$ in $\Phi$.

- **Parität.** $\Phi\cap H_i$ ist eine Hyperebene von $H_i$ und enthält genau eine Komponente der Spreizung von $H_i$: ein $S_{ij}$, oder $a_i$, oder $b_i$. „$\Phi\supseteq S_{ij}$“ ist symmetrisch in $i,j$. Also ist $t(\Phi)\equiv q\equiv1\pmod2$. (Dasselbe Argument mit $q+2$ statt $q$ Elementen ist Thas' Beweis, dass es für ungerades $q$ keine Pseudo-Hyperovale gibt.)
- **Momente.** Es gibt $\theta(q^2+1)$ solche Hyperebenen, $\sum t=2q^2\theta$, $\sum t(t-1)=4q(q-1)\theta$. Mit $t=2x+1$: $\sum x=\theta(q^2-1)/2$ und $\sum x(x-1)=\theta(q-1)(q-3)/4$.
- **Starrheit.** Ist $N$ ergänzbar mit dünnem $D$, so haben die $\theta$ Hyperebenen über $D$ jeweils $t=q$, und sie schöpfen $\sum x(x-1)$ aus. Alle anderen haben dann $t\in\{1,3\}$ ($t=3$ genau $\theta q(q-1)/2$-mal).

*Beweis der Momente.* Je zwei der $2q$ Klassen spannen einen $2h$-dimensionalen Raum auf, der in $\theta$ Hyperebenen liegt; jede Klasse liegt in $(q+1)\theta$ Hyperebenen. Die $q\theta$ Hyperebenen über einem $H_i$ enthalten genau $a_i,b_i$ und sind abzuziehen. $\square$

Für $q>3$ gibt es also immer Hyperebenen mit $t\ge5$. In $PG(2,q)$ ist das der Punkt, an dem Segre mit Bézout fertig ist: Eine Gerade der dualen Ebene mit mehr als vier Punkten der Hüllkurve vierter Klasse ist eine Komponente.

**3.4 Lemma WS und Lemma DT.**

**Lemma WS (Wilson für Spreizmengen).** *Sei $F=\mathbb F_s$, $s$ ungerade, und $\Sigma\subset GL_h(F)$ mit $|\Sigma|=s^h-1$, sodass $\Sigma\cup\{0\}$ invertierbare Differenzen hat. Dann ist $\prod_{\sigma\in\Sigma}\det\sigma=(-1)^h$.*

*Beweis.* Sei $R$ die Menge der Vektoren $\ne0$ mit erster von null verschiedener Koordinate 1, und für $v\ne0$ sei $v=\lambda(v)r(v)$ mit $\lambda(v)\in F^*$, $r(v)\in R$. Für $g\in GL_h(F)$ sei $\mathrm T(g)=\prod_{r\in R}\lambda(rg)$. Weil $r\mapsto r(rg)$ eine Permutation von $R$ ist, ist $\mathrm T$ ein Homomorphismus nach $F^*$ (die Verlagerung der monomialen Darstellung auf $F^h\setminus0$). Er faktorisiert über $\det$ (Kommutatorgruppe $SL_h$), und auf $\mathrm{diag}(a,1,\dots,1)$ ist $\mathrm T=a^{s^{h-1}}=a$. Also $\mathrm T=\det$. Für festes $x\ne0$ ist $\sigma\mapsto x\sigma$ eine Bijektion $\Sigma\to F^h\setminus0$. Damit
$$\prod_{\sigma}\det\sigma=\prod_{r\in R}\prod_{\sigma}\lambda(r\sigma)=\Bigl(\prod_{v\ne0}\lambda(v)\Bigr)^{|R|}=\bigl((-1)^{|R|}\bigr)^{|R|}=(-1)^{|R|},$$
und $|R|=1+s+\dots+s^{h-1}\equiv h\pmod 2$. $\square$

Das Produkt hängt nicht von den Basen ab ($|\Sigma|$ ist durch $s-1$ teilbar). Rechnung (`detprod.py`): Wert 1 für alle 2 + 21 Spreads der Ordnungen 9 und 25 mit allen $q(q+1)$ Bezugspaaren und für 40 Spreads der Ordnung 49.

**Lemma DT (determinantales Tangentenlemma).** *Sei $\mathcal K$ ein Pseudo-Bogen aus $q=p^h>4$ Elementen in $M=\mathbb F_p^{3h}$ und $B_1,B_2,B_3\in\mathcal K$, also $M=B_1\oplus B_2\oplus B_3$. Die zwei Tangentialräume in $B_1$ sind modulo $B_1$ Graphen von Isomorphismen $\tau_1,\tau_1':B_2\to B_3$; zyklisch $\tau_2,\tau_2':B_3\to B_1$ und $\tau_3,\tau_3':B_1\to B_2$. Dann gilt bezüglich beliebiger fester Basen*
$$\det(\tau_1\tau_1')\,\det(\tau_2\tau_2')\,\det(\tau_3\tau_3')=(-1)^h .$$
*Für ein Pseudo-Oval (je ein Tangentialraum) gilt $\det\tau_1\det\tau_2\det\tau_3=(-1)^h$.*

*Beweis.* Ein weiteres Element ist $B_l=\{(x,x\alpha_l,x\beta_l)\}$ mit Isomorphismen $\alpha_l:B_1\to B_2$, $\beta_l:B_1\to B_3$. Modulo $B_1$, $B_2$, $B_3$ wird es zum Graphen von $\alpha_l^{-1}\beta_l$, $\beta_l^{-1}$, $\alpha_l$; das Produkt der drei Determinanten ist 1. Die Spreizmenge in $M/B_1$ ist $\{0\}\cup\{\alpha_l^{-1}\beta_l\}\cup\{\tau_1,\tau_1'\}$ (Bruck/Lemma 1 für die Vervollständigung); Lemma WS dreimal anwenden und multiplizieren gibt $(-1)^{3h}$. $\square$

Für $h=1$ ist das Segres Lemma ($\tau_1\tau_2\tau_3=-1$ am Kegelschnitt $x_1x_2+x_2x_3+x_3x_1=0$).

**Holonomie.** Drei Tangentialräume (je einer in $B_1,B_2,B_3$) schneiden sich in einem Raum der Dimension $\dim\ker(\tau_1\tau_2\tau_3-1)$. Sie gehen genau dann durch ein gemeinsames $h$-dimensionales Element, wenn $\tau_1\tau_2\tau_3=1$. (PE) sagt: Man kann in jedem Element einen Tangentialraum so wählen, dass alle Dreiecke Holonomie 1 haben. Lemma DT ist davon nur der Schatten unter $\det$: Haben die $b$-Tangenten Holonomie 1, so haben die $a$-Tangenten Holonomie mit Determinante $(-1)^h$, wie es für ein Pseudo-Oval sein muss.

**Wo Segre abbricht.** Segres Beweis für $q$-Bögen hat drei Schritte: (a) Lemma der Tangenten, (b) daraus eine algebraische Hüllkurve der Klasse 4 durch die $2q$ Tangenten, (c) Zählung plus Bézout: ein Punkt auf mindestens fünf Tangenten liegt auf allen. Für Pseudo-Bögen gibt es (c) zur Hälfte (§3.3: Hyperebenen mit $t\ge5$ existieren) und (a) nur modulo Determinante. Aus einer Gleichung in $\mathbb F_p^*$ (für $p=3$ ein Vorzeichen) lässt sich kein $h$-dimensionaler Raum rekonstruieren, und für (b) fehlt das Objekt: Die Klassen $a_i\cup b_i$ haben in $H_i$ Kodimension $h$, sind also für $h>1$ keine Hyperfläche. Eine „Hüllvarietät“ müsste auf der Graßmannschen leben. Das ist die genaue Stelle, an der der additive Fall dieselbe Wand trifft wie der allgemeine.

### 4. Was nicht geht, mit Grund

1. **„Die additive Struktur zwingt die drei Bögen zu DO-Bögen.“** Nein, jedenfalls nicht von selbst. Die Familie $\mathcal A_W$ ist mit den Geraden zusammen der $\mathbb F_p$-Raum $N_{XY}$; modulo $Z_T$ hat sie Dimension $h$. Die DO-Bögen an Typ I bilden modulo Geraden einen Raum der Dimension $\log_p|N_m|\le h/2$ (Nr. 381). Wären alle Familienbögen DO-Bögen, wäre man also sofort fertig, und zwar ohne Tripelargument. Aber Abgeschlossenheit unter Addition erzwingt weder Ergänzbarkeit noch Quadratizität: Sie ist gerade die MDS-Eigenschaft von $N_{XY}$ und in $PG(2,q)$ für jede Kegelschnittfamilie erfüllt. Was die Rechnung zeigt, ist etwas anderes und Stärkeres: In den nicht desarguesschen Translationsebenen der Ordnungen 25 und 27 gibt es außer den DO-Bögen an Typ I **gar keine** Bögen der Form. Die Additivität hilft über die Lage (Translationspunkt), nicht über die Gestalt der Bögen.
2. **Dualität.** Der spurduale Code ist ein additiver $(q+2,q^{q-3},6)_q$-MDS-Code. Seine Geometrie ist wieder ein Pseudo-Bogen, mit denselben Quotienten; es entsteht keine neue Bedingung.
3. **Gewichtsverteilung.** Sie ist für MDS-Codes durch die Parameter bestimmt und für die hypothetischen Parameter nichtnegativ und ganzzahlig. Die Zählung über $\mathbb F_p$-Hyperebenen gibt die Momente aus §3.3 und keinen Widerspruch.
4. **Thas' Schranke** für Pseudo-Bögen ($n\le q+k-2$ für ungerades $q$, aus dem Paritätsargument bei $k=3$) gibt für $k=5$ nur $n\le q+3$. Satz K gibt $q+2$. Die Lücke zu $q+1$ ist genau die Frage.
5. **Adriaensen–Ball** (additive Codes mit linearen Projektionen sind linear) verlangt lineare Projektionen; das ist die Annahme von Satz D, D2.
6. **Balls Methode** (Tangentenlemma in höherer Dimension, Interpolation) braucht Skalare aus $\mathbb F_q$. Die Determinantenfassung (Lemma DT) trägt die Interpolation nicht: Im Quotienten liegt statt einer binären Form vom Grad 2 eine quadratische Form auf $\Lambda^h\mathbb F_p^{2h}$.

### 5. Offene Aussagen, genau benannt

| Name | Aussage | reicht für | Stand |
|---|---|---|---|
| **(PE$_q$)** | Jeder Pseudo-Bogen aus $q=p^h$ Elementen in $PG(3h-1,p)$, $p$ ungerade, liegt in einem Pseudo-Oval. Gleichwertig (Lemma D): Jede additive Laguerre-Fastebene der Ordnung $q$ ist ergänzbar; es gibt ein Klassenpaar mit dünner Summe. | kein additiver $(q+2,q^5,q-2)_q$-Code, $q\ge15$ (Satz RA) | offen (Penttila–Van de Voorde); bekannt $q$ prim (Segre), $q=9$, $q=25$ (P25) |
| **(Z)** | Bögen der Form in Translationsebenen nur desarguessch oder Halbkörper an Typ I | $h=2$: kein Code mit additivem Dreierschnitt. $h\ge3$: es bleibt Typ I der Halbkörperebenen, dort Satz DH | Vermutung; Ordnung 9, 25 gerechnet, 27 27 für die sieben Ebenen vollständig |
| **(Z$_2$)** | Fall $h=2$ von (Z): Bögen der Form nur in $PG(2,p^2)$ | kein additiver Code über $\mathbb F_{p^2}$; (PE$_{p^2}$) | Vermutung; $p=3,5$ gerechnet |
| Hüllvarietät | ein Gegenstück zu Segres Hüllkurve für Pseudo-Bögen | (PE) | kein Ansatz |

Kleinste offene additive Fälle nach dieser Notiz: $q=49$ (1347 Translationsebenen, Mathon–Royle) und $q=81$.

### 6. Rechnungen und Reproduktion

Lauf `STAERKE5-ADDITIV`, 25.12.2026, Zielzelle $CA(q^5;5,q+2,q)$ für $q=25,27$ über die Ebenen $A(Z)$ (keine Suche nach Arrays, kein Array). gcc 13.3.0 (`-O2`, nur C-Standardbibliothek), Python 3.13.18 (nur Standardbibliothek), Intel Xeon 2,10 GHz, 4 Kerne. Zufall nur in `sample3.c` (`srand(1)`, glibc); die sieben Vertreter liegen als `reps27.txt` bei, die Ergebnisse hängen nicht am Zufall. Kein Bestwert im Sinn von `unc`.

| Teil | Programm | Was | Ergebnis |
|---|---|---|---|
| A | `spreads.c` | alle normierten Spreizmengen aus $2\times2$-Matrizen über $\mathbb F_p$ (Tiefensuche über die zweite Zeile als Funktion der ersten) | $p=3$: 12; $p=5$: 451 480 |
| B | `classify.c` | Klassen unter $GL(4,p)$ per Union-Find mit erzeugenden Umnormierungen | 2 bzw. 21 Klassen |
| C | `stab.c` | Stabilisator je Klasse, unabhängig gezählt; Bahnformel | alle 23 Zeilen „OK“ |
| D | `arcs.c` | Bögen der Form je Klasse und Paarbahn (Homothetien und Paarbahnen reduziert; `NOORBIT=1` schaltet die Bahnreduktion ab) | §2.2; Ordnung 9: Hall 0, $PG(2,9)$ 16 |
| E | `check2.c`, `check_arcs.py` | zweite Programme mit eigenen Datenstrukturen (Geraden als Punktmengen, Zähler je Punkt), ohne Reduktionen | Ordnung 9 alle 90 Fälle gleich; Ordnung 25: $PG(2,25)$ 48, Hall, A5, B8 je ein Paar: 0 |
| F | `arcs.c` mit `NOORBIT=1` | Klassen 1 (A5) und 8495 (B5): alle 325 Paare einzeln | je 325-mal 0 (nicht in `run_all.sh`, je etwa 35 min) |
| G | `detprod.py` | $\prod\det$ über alle Bezugspaare | Wert 1 überall (Lemma WS); dazu 40 Spreizmengen der Ordnung 49 aus einem 20-s-Vorlauf von `spreads 7` (nicht in `run_all.sh`) |
| H | `sample3.c`, `inv3.c`, `verify27.py` | Ordnung 27: Stichprobe (`./sample3 aus.txt 0 300 1`), Invariante, Spreizungsprüfung, Scherungsklassen, Stabilisatoren | sieben Vertreter in `reps27.txt` |
| I | `arcs27.c`, `check2_27.c` | Ordnung 27: Bögen der Form; zweites Programm an Halbkörper Typ I und Hering | §2.5; zweites Programm: Typ I, Paar $\{0,6\}$, erste 8 von 26 dritten Geraden: 2 Bögen (Geraden 3 und 6, ein Paar unter $-1$); Hering, erste 4: 0 |
| J | `check_moments.py` | Probe von Lemma 1, Lemma D und §3.3 an der Fastebene des Kegelschnitts über $GF(9)$ | zwei Teilräume je Stelle; genau ein dünnes Klassenpaar; Verteilung von $t$: 180, 144, 4 wie vorhergesagt |

Kontrollen, die an fremden Ergebnissen hängen: Gruppenordnungen aller 21 Ebenen der Ordnung 25 gegen Dovers Tabelle; $2q^2(q-1)$ Bögen in $PG(2,q)$ für $q=9,25,27$ (Satz D, Rechnung A); Hall(9) und Hall(25) ohne Bogen an der Translationslinie (R_PN, Nr. 362); 1458 Bögen an Typ I von `tw27` (Nr. 369).

Laufzeit `run_all.sh`: 34 min 3 s Wanduhr auf 4 Kernen (während anderer Läufe gemessen, also eher zu hoch). `run_27_full.sh`: etwa 1,5 Stunden. Durchsatz der Bogensuche etwa $4\cdot10^6$ Knoten/s je Kern.

```bash
cd staerke5_additiv
sha256sum -c SHA256SUMS      # Quellen, reps27.txt, output.txt, output_27_full.txt
./run_all.sh                 # schreibt output.txt neu (deterministisch)
./run_27_full.sh             # schreibt output_27_full.txt neu
sha256sum -c SHA256SUMS
```

SHA-256 `output.txt`: `264ae500d3328bcf4ff36aca60e2c07e205a19e1affb6482c6894ad78144f09e`.
SHA-256 `output_27_full.txt`: `6bdb881cd909ddb0c91630860d29a84814528bcda23bb85885135c5115604bae`.

Nicht ausgeführt: die Verifier des Repos (`verifiers/`), weil kein Array entsteht und nichts im Repo geändert ist.


## Teil 2 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Gegenlese und Literaturwache für Satz A25 und P25.** A25 ist eine Rechnung mit kurzer Begründung (Lemma 1, Lemma 2); P25 hängt an Steinke 2000 und Casse–Thas–Wild 1985, beide hier nur aus zweiter Hand. Vor jeder Meldung: Wache zu additiven MDS-Codes über $\mathbb F_{25}$ seit 2023.
2. **Volle Spread-Aufzählung der Ordnung 27** (erwartet 4 253 616 normierte Spreizmengen) macht Satz A27 von Dempwolff unabhängig. Geschätzt 30 CPU-Stunden ohne Symmetriebrechung.
3. **(Z$_2$) für $p=7$**: 1347 Ebenen der Ordnung 49. Die Spreads lassen sich wie hier aufzählen, aber die Bogensuche ist mit diesem Programm bei $q=49$ nicht machbar: Von $q=25$ auf $q=27$ wächst sie je Tripel von 2,3 auf 10 Mio. Knoten. Nötig ist Theorie oder eine Suche, die mehr nutzt als einen einzelnen Bogen. Vorhersage: keine Bögen außerhalb $PG(2,49)$.
4. **(Z$_2$) beweisen.** Gleichwertige Fassung: Ein Bogen der Form $\lambda$ macht aus $Z$ den $\mathbb F_p$-Code $Z\oplus\mathbb F_p\lambda$ der Dimension $2h+1$, dessen Wörter $\ne0$ höchstens zwei Nullstellen haben. Dual für $h=2$: $p^2-1$ Geraden in $PG(4,p)$, von denen keine drei in einem gemeinsamen Hyperraum liegen und die von einem Punkt $O$ aus auf eine partielle Spreizung von $PG(3,p)$ projizieren. (Z$_2$) sagt: Dann ist die vervollständigte Spreizung regulär. Das ist ein Satz über Geraden in $PG(4,p)$ und sieht angreifbarer aus als (E_V).
5. **Lemma WS und Lemma DT** einer Fremdgegenlese geben; ob sie bekannt sind (Thas, Eier und TGQ), habe ich nicht gesucht.

## Credit

Opus (Lemma Λ, Satz DH, Satz D; die Frage nach dem additiven Fall), Fable (Satz L, Satz S5, Lemma U), Sol (Sternkriterium), Dot (Bruck im Original). Neu hier (Fable): Lemma 1, Lemma 2 als eigenständige additive Fassung, Sätze A25 und A27, Befunde Z25/Z27, Folgerungen K25 und P25, Lemma D, Satz RA, Zählidentitäten, Lemma WS, Lemma DT, Vermutung (Z). Literatur: Penttila–Van de Voorde (Frage (PE), Korollar 20), Thas (Paritätsargument), Czerwinski–Oakden/Dover, Dempwolff.

## HANDOVER

```text
branch: keiner (nur Lesezugriff auf covering-arrays-theory; Bericht und Programme als Dateien)
commit: keiner
target: CA(q^5;5,q+2,q), q = 25, 27: Ausschluss additiver Codes über die Ebenen A(Z); keine Suche nach Arrays
live_record: unverändert; kein Tabellenwert, kein Array
gate_status: verifiers nicht ausgeführt (nichts im Repo geändert)
files: STAERKE5_ADDITIV_FABLE.md; staerke5_additiv/ (14 Quellen, reps27.txt, c9.txt, c25.txt, run_all.sh,
  run_27_full.sh, output.txt, output_27_full.txt, laufzeit.txt, SHA256SUMS)
deviations: kein RUN_LOG-/STATUS-/THEOREMS-/ANSAETZE-Eintrag; Ordnung 27 nicht vollständig aufgezählt
  (Liste der sieben Spreads auf Dempwolff gestützt); q = 49 nicht gerechnet (Suche geschätzt zu teuer);
  Python-Gegenprobe bei Ordnung 25 nach etwa 12 min abgebrochen und durch check2.c ersetzt
unverified: Lemma 1, Lemma 2, Lemma D, Satz RA, Zählidentitäten, Lemma WS, Lemma DT (Handbeweise C);
  Satz A25, Befund Z25 (Rechnung, Gegenproben eigenfamiliär); Satz A27 (Rechnung + Dempwolff zitiert);
  Folgerung P25 (Literatur zweiter Hand: Steinke 2000, Casse-Thas-Wild 1985, Penttila-Van de Voorde 2013);
  m_2'(25) = 21 und die Namen der Ebenen der Ordnung 27 aus dem Gedächtnis; Neuheit nicht geprüft
repro: cd staerke5_additiv && ./run_all.sh && sha256sum -c SHA256SUMS
  output.txt 264ae500d3328bcf4ff36aca60e2c07e205a19e1affb6482c6894ad78144f09e
decision_question: (1) Satz A25 + Befund Z25 als B-r-Zeile aufnehmen (nach Reproduktion und Fremdgegenlese von
  Lemma 1/2)? Formel: Bögen der Form mod Translationen = 0 in 20 Ebenen, 48 in PG(2,25); verlangt 72.
  Tabellenwert: unverändert (nur additive Codes). (2) Literaturwache zu additiven MDS-Codes über F_25 vor jeder
  Meldung. (3) Nächster Schritt: (Z_2) als Satz über Geraden in PG(4,p) angreifen, oder volle Aufzählung Ordnung 27.
```


### 7. Literatur

- T. Penttila, G. Van de Voorde, *Extending pseudo-arcs in odd characteristic*, Finite Fields Appl. 22 (2013), 101–113; [arXiv:1512.04826](https://arxiv.org/abs/1512.04826). Gelesen: Einleitung, §4–§7 (Satz 7 = Casse–Thas–Wild, Satz 10 = Steinke, Kor. 20, die Frage nach Bemerkung 9, Rechnung für $PG(5,3)$).
- S. Ball, G. Gamboa, M. Lavrauw, *On additive MDS codes over small fields*, Adv. Math. Commun. 17 (2023); [arXiv:2012.06183](https://arxiv.org/abs/2012.06183). Nur Zusammenfassung und Suchauszug ($\mathbb F_{25}$, $\mathbb F_{27}$ offen).
- S. Adriaensen, S. Ball, *On additive MDS codes with linear projections*, Finite Fields Appl. 91 (2023); [arXiv:2209.09767](https://arxiv.org/abs/2209.09767). Nur Zusammenfassung.
- F. Pavese, P. Santonastaso, *On pseudo-arcs from normal rational curve and additive MDS codes*, [arXiv:2602.23130](https://arxiv.org/abs/2602.23130) (2026). Gelesen: Einleitung, §4 (Wörterbuch, Kriterium „äquivalent zu linear ⟺ in desarguesscher Spreizung“).
- J. M. Dover, *A genealogy of the translation planes of order 25*, [arXiv:1902.07838](https://arxiv.org/abs/1902.07838). Tabelle 1 (21 Ebenen, Gruppenordnungen).
- T. Czerwinski, D. Oakden, *The translation planes of order twenty-five*, J. Combin. Theory A 59 (1992). Nur über Dover.
- U. Dempwolff, *Translation planes of order 27*, Des. Codes Cryptogr. 4 (1994), 105–121. Nur Katalogeintrag: „genau sieben“ ([MaRDI](https://portal.mardi4nfdi.de/wiki/Item:Q1321561)).
- J. A. Thas, Rend. Mat. (6) 4 (1971), 459–532 (Pseudo-Bögen, Paritätsargument). Nur über die beiden Arbeiten oben.
- R. Mathon, G. Royle, *The translation planes of order 49*, Des. Codes Cryptogr. 5 (1995). Nur über Dover (1347 Ebenen).

