Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: Vermutung (Z₂)

26.12.2026 · STAERKE5-Z2 · Opus (Claude Code, Cloud-Sitzung) · Basis `main @ 2d01006` (nach Merge #778) · Handbeweise **nicht gegengelesen (C)**; Rechnungen mit Befehl in §7.

Grundlage: [Fable, additive Codes](STAERKE5_ADDITIV_FABLE.md) (§2.6 Vermutung (Z), §5 (Z₂), Teil 2 Punkt 4); THEOREMS Nr. 401, 403 (Satz A25, Lemma 1/2/D, Satz RA, Lemma WS/DT), Nr. 376, 381; [Gegenlese Helium](GEGENLESE_HELIUM_267_272.md) Teil 2 Punkt 1.
Literatur (§9): Hirschfeld–Thas 2025 (Übersicht, Open problem 3 und 6, nur über einen Abruf gelesen); sonst wie bei Fable.

Bezeichnungen. $p$ ungerade Primzahl, $q=p^2$, $V=\mathbb F_p^2$ (Zeilenvektoren), $Z=V\times V$. Eine Spreizung $\mathcal S$ von $PG(3,p)=PG(Z)$ mit zwei ausgezeichneten Komponenten $a,b$ bringt man mit $GL(4,p)$ in die Form $a=\{x=0\}$, $b=\{y=0\}$, übrige Komponenten $S_\sigma=\{(x,x\sigma)\}$ für $\sigma\in\Sigma^*$. Dabei ist $\Sigma^*$ eine Menge von $q-1$ invertierbaren $2\times2$-Matrizen mit invertierbaren Differenzen. $A(\mathcal S)$ ist die Translationsebene, „Bogen der Form“ wie bei Fable: je eine Gerade $L_\sigma$ aus jeder der $q-1$ sichtbaren Klassen $\sigma\in\Sigma^*$, keine drei durch einen Punkt. $L_\sigma=\{(x,y):y=x\sigma+c_\sigma\}$ mit $c_\sigma\in V$.

## Teil 1 · Ergebnis und Urteil

**Urteil in sieben Sätzen.**
(1) Die duale Fassung stimmt und ist eine Äquivalenz (Satz Ü): Bögen der Form zu $\{a,b\}$ entsprechen eineindeutig (bis auf Translationen und Homothetien) den Systemen aus $p^2-1$ Geraden in $PG(4,p)$ und einem Punkt $O$, sodass keine drei Geraden in einer Hyperebene liegen und die Projektion von $O$ aus eine partielle Spreizung ist. (Z₂) heißt dann: Deren Vervollständigung ist regulär.
(2) **(Z₂) ist mindestens so schwer wie ein offenes Problem der Literatur.** Schon die schwächste sinnvolle Fassung, ein zweidimensionaler $\mathbb F_p$-Raum von Bögen mit einer gemeinsamen Ergänzung, ist gleichwertig zu „jedes Pseudo-Oval in $PG(5,p)$ ist ein Pseudo-Kegelschnitt“ (Satz Ä (b)). Das ist der Fall $n=2$, $q=p$ von Open problem 3 bei Hirschfeld–Thas (2025). Für $p=3,5$ ist es bekannt bzw. folgt aus Nr. 401; für $p=7$ ist laut Übersicht nur der Unterfall auf der elliptischen Quadrik bekannt.
(3) Die für Codes und für (PE) nötige Fassung ist **(Z₂^add)** (Lemma DD): Matrizen $C_\sigma$ mit invertierbaren zweiten dividierten Differenzen $(C_\tau-C_\sigma)(\sigma-\tau)^{-1}-(C_\rho-C_\sigma)(\sigma-\rho)^{-1}$. Sie ist gleichwertig zu (PE$_{p^2}$) zusammen mit dem Pseudo-Oval-Problem (Satz Ä (c)). (Z₂) selbst, für einzelne Bögen, ist stärker.
(4) **Der Regulus-Angriff scheitert lokal (Lemma RL):** Über jedem Regulus lassen sich alle $p+1$ Geraden so heben, dass keine drei in einer Hyperebene liegen. Die Bedingung erzwingt also für keine drei Spreizgeraden etwas über ihren Regulus. Jede Regularität muss aus der globalen Zählung kommen. Erhalten bleibt Lemma T (genau eine Transversale je Tripel) mit einer Baer-Folgerung (Lemma B), die nichts ausschließt.
(5) Eine Teilaussage für eine Klasse (André, Hall) für alle $p$ habe ich **nicht**. Der Grund ist (2): Schon für Hall-Ebenen würde ein Beweis den Hall-Fall des Pseudo-Oval-Problems erledigen, und dafür fehlt mir jedes Werkzeug jenseits der Rechnung.
(6) **Ordnung 49 ist nicht gerechnet.** Die Theorie liefert keinen schnelleren Test als die Suche. Gemessen: Die Einzelbogensuche findet in $PG(2,49)$ in $2\cdot10^7$ Knoten keinen Bogen; die additive Suche (Pseudo-Bogen in $PG(5,7)$) schafft rund 2 000 Knoten/s und unterscheidet in $2\cdot10^5$ Knoten $PG(2,49)$ nicht von Hall(49) (§5.4). Das ist „nicht gelaufen“, kein Befund.
(7) Gerechnet und mit zwei neuen, von Fables Programmen unabhängigen Programmen nachgeprüft: Ordnung 9 alle Paare, Ordnung 25 ein Paar je Ebene, beide Fassungen; dazu die Proben zu Satz Ü, Lemma T, Lemma RL, Lemma DD bis $p=7$. **Neu an Daten:** In der additiven Fassung stirbt die Suche in den nicht desarguesschen Ebenen der Ordnung 25 nach wenigen Klassen (in allen 20 Klassen spätestens bei Tiefe 7 von 24, mit und ohne sichtbare Klasse $b$), in der Einzelfassung erst spät (rund $1{,}4\cdot10^7$ Knoten je Paar in allen 21 Ebenen, wie bei Fable).

| Aussage | Belegart | Bereich |
|---|---|---|
| **Satz Ü (duale Fassung).** Für $c:\Sigma^*\to V$ gleichwertig: (i) $\{L_\sigma\}$ ist ein Bogen der Form; (ii) $\sigma\mapsto x\sigma+c_\sigma$ ist für jedes $x$ höchstens 2:1; (iii) $\tau\mapsto D(\sigma,\tau)=(c_\tau-c_\sigma)(\sigma-\tau)^{-1}$ ist für jedes $\sigma$ injektiv; (iv) der $\mathbb F_p$-Code $Z\oplus\mathbb F_p\lambda$ (Dim. 5) hat nur Wörter $\ne0$ mit $\le2$ Nullstellen; (v) $p^2-1$ Geraden in $PG(4,p)$, keine drei in einer Hyperebene, Projektion von $O$ partiell spreizend. Umkehrung: jede Konfiguration (v) kommt so von einem Bogen der Form in der Ebene der vervollständigten (dualen) Spreizung. | Handbeweis (C); Proben E3 | $p$ ungerade |
| **Satz Ä (Einordnung).** (a) (Z₂) ⇒ (Z₂^add) ⇒ (Z₂^ext). (b) (Z₂^ext)$(p)$ ⇔ jedes Pseudo-Oval in $PG(5,p)$ ist ein Pseudo-Kegelschnitt. (c) (Z₂^add)$(p)$ ⇔ (PE$_{p^2}$) und (b). (d) $p\ge5$: (Z₂^add)$(p)$ ⇒ kein additiver $(p^2+2,p^{10},p^2-2)_{p^2}$-Code. | Handbeweis (C) auf Casse–Thas–Wild (zitiert über Hirschfeld–Thas), in (c) zusätzlich Steinke 2000 und Lemma D (beide wie bei Fable, zweite Hand) | $p$ ungerade |
| **Lemma DD (Matrixbogen).** (Z₂^add) ist die Aussage: Gibt es $C_\sigma\in M_2(\mathbb F_p)$ mit $E(\sigma,\tau)-E(\sigma,\rho)\in GL_2(\mathbb F_p)$ für alle verschiedenen $\sigma,\tau,\rho$, $E(\sigma,\tau)=(C_\tau-C_\sigma)(\sigma-\tau)^{-1}$, so ist $\mathcal S$ regulär. In $PG(2,p^2)$: $C_\sigma=\sigma^2$ und $C_\sigma=\sigma^{-1}$. | Handbeweis (C); Proben E4 ($p=3,5,7$) | $p$ ungerade |
| **Lemma T.** Drei paarweise windschiefe Geraden von $PG(4,p)$, die $PG(4,p)$ aufspannen, haben genau eine Transversale. Primal: Das Dreieck dreier Bogengeraden spannt eine Ebene auf, deren Richtung eine Transversale des Regulus der drei Richtungen ist. | Handbeweis (C); Probe E1 ($p=3$, 40 Zufallstripel) | alle $p$ |
| **Lemma RL (Regulus lokal frei).** Zu jedem Regulus $\mathcal R$ von $PG(3,p)$ und jedem Punkt $O$ gibt es Hebungen aller $p+1$ Geraden nach $PG(4,p)$, keine drei in einer Hyperebene. | Handbeweis (C); Probe E2 ($p=3,5,7$) | $p$ ungerade |
| **Lemma B (Baer).** Enthält $\mathcal S$ einen Regulus $\mathcal R$ aus sichtbaren Klassen, so trifft die Baer-Unterebene durch das Dreieck dreier $\mathcal R$-Bogengeraden höchstens $p$ der $p+1$ $\mathcal R$-Bogengeraden. | Handbeweis (C), elementar; nicht verwertet | $p$ ungerade |
| **Befund 9/25.** Ordnung 9, alle 45 Paare: Hall(9) 0 Bögen, $PG(2,9)$ 16; additiv 0 bzw. 2 (ext: 0 bzw. 1). Ordnung 25, Paar $\{25,0\}$ in allen 21 Klassen: Einzelbögen 48 in $PG(2,25)$, sonst 0; additiv 2 in $PG(2,25)$, sonst 0, und die Suche endet in allen 20 nicht desarguesschen Klassen spätestens bei Tiefe 7 von 24. | Rechnung, neue Programme `arcz2.c`, `z2add.c`; deckt sich mit Nr. 401 | Ordnung 9 vollständig, 25 ein Paar je Ebene |
| **Kosten 49.** Einzelbogensuche und additive Suche bei Ordnung 49 nicht durchführbar (§5.4). | Messung mit Knotenlimit; **nicht gelaufen** | Ordnung 49 |

Keine Aussage über einen Tabellenwert und kein Array. Nichts ist eingetragen (THEOREMS, RUN_LOG, STATUS, FERNZIEL nicht geändert, wie beauftragt). Neuheit der Sätze nicht geprüft; Satz Ä (b) dürfte Fachleuten als Umformulierung bekannt sein.

### 1. Die duale Fassung (Satz Ü)

**1.1 Normalform.** Ist $\mathcal S$ eine Spreizung von $PG(3,p)$ mit Komponenten $a\ne b$, so ist $Z=b\oplus a$. In der Basis „erst $b$, dann $a$“ ist $a=\{x=0\}$, $b=\{y=0\}$, und jede weitere Komponente ist als Komplement von $a$ und $b$ der Graph $\{(x,x\sigma)\}$ einer invertierbaren Matrix (`normalize_pair` in `z2lib.py`). Die Matrizen $\Sigma^*$ haben invertierbare Differenzen, und $\Sigma^*\cup\{0\}$ ist eine Spreizmenge.

**Satz Ü.** *Für $c:\Sigma^*\to V$ und $L_\sigma=\{(x,y):y=x\sigma+c_\sigma\}$ sind gleichwertig:*
*(i) $\{L_\sigma\}$ ist ein Bogen der Form zu $\{a,b\}$;*
*(ii) für jedes $x\in V$ ist $\varphi_x:\sigma\mapsto x\sigma+c_\sigma$ höchstens 2:1;*
*(iii) für jedes $\sigma$ ist $\tau\mapsto D(\sigma,\tau)=(c_\tau-c_\sigma)(\sigma-\tau)^{-1}$ auf $\Sigma^*\setminus\{\sigma\}$ injektiv;*
*(iv) die $\mathbb F_p$-lineare Abbildung $(x,y,t)\mapsto(y-x\sigma-tc_\sigma)_{\sigma\in\Sigma^*}$, $x,y\in V$, $t\in\mathbb F_p$, ist injektiv, und ihr Bild $C_c$ (Dimension 5) hat nur Wörter $\ne0$ mit höchstens zwei Nullstellen;*
*(v) im Dualraum $U=C_c^*\cong\mathbb F_p^5$ sind die Geraden $\ell_\sigma=K_\sigma^\perp$ ($K_\sigma$ Kern der Koordinate $\sigma$) und der Punkt $O=Z^\perp$ so, dass $O$ auf keiner Geraden liegt, $\langle O,\ell_\sigma,\ell_\tau\rangle=PG(4,p)$ für $\sigma\ne\tau$ gilt und keine drei Geraden in einer Hyperebene liegen.*
*Die Projektion von $O$ aus bildet $\ell_\sigma$ auf $S_\sigma^\perp\subset Z^*$ ab, also auf $q-1$ Geraden der dualen Spreizung $\mathcal S^\perp$; vervollständigt wird sie durch $a^\perp,b^\perp$. Umgekehrt entsteht jede Konfiguration aus $p^2-1$ Geraden und $O$ wie in (v) auf diese Weise aus einem Bogen der Form in der Translationsebene der vervollständigten Spreizung (dualisiert), eindeutig bis auf Translationen und Homothetien.*

*Beweis.* (i)⇔(ii): $(x,y)\in L_\sigma$ heißt $y=\varphi_x(\sigma)$. (ii)⇔(iii): $L_\sigma\cap L_\tau$ ist der Punkt mit $x=D(\sigma,\tau)$ (eindeutig, weil $\sigma-\tau$ invertierbar ist); auf $L_\sigma$ bestimmt $x$ den Punkt. Also gehen $L_\sigma,L_\tau,L_\rho$ genau dann durch einen Punkt, wenn $D(\sigma,\tau)=D(\sigma,\rho)$. (ii)⇔(iv): Ein Wort mit $t=0$ hat eine Nullstelle in $\sigma$ genau für $(x,y)\in S_\sigma$, also höchstens eine; mit $t\ne0$ darf man $t=1$ setzen, dann sind die Nullstellen die Geraden durch $(x,y)$. Injektiv: Ein Wort mit $q-1\ge3$ Nullstellen gibt es dann nicht. (iv)⇔(v): $K_\sigma$ hat Kodimension 2, weil schon $Z\to V$, $(x,y)\mapsto y-x\sigma$ surjektiv ist. Drei Kerne schneiden sich genau dann trivial, wenn die drei $\ell$ den Raum $U$ aufspannen. $O\in\ell_\sigma$ hieße $K_\sigma\subseteq Z$, aber $K_\sigma\cap Z=S_\sigma$ hat Dimension 2. $\langle O,\ell_\sigma,\ell_\tau\rangle=U$ heißt $Z\cap K_\sigma\cap K_\tau=S_\sigma\cap S_\tau=0$. Projektion: $U/O=C_c^*/Z^\perp\cong Z^*$, und das Bild von $K_\sigma^\perp$ ist $(K_\sigma\cap Z)^\perp=S_\sigma^\perp$. Umkehrung: Zu $(\ell_\sigma,O)$ setze $C=U^*$, $K_\sigma=\ell_\sigma^\perp$, $Z=O^\perp$. Dann sind die $S_\sigma=Z\cap K_\sigma$ zweidimensional und paarweise komplementär, eine partielle Spreizung mit Defizienz 2, nach Bruck eindeutig vervollständigbar ($q\ge9$; so bei Fable, Lemma 1). Für $\lambda\in C\setminus Z$ ist $L_\sigma=\{z\in Z:z\equiv\lambda\bmod K_\sigma\}$ eine Nebenklasse von $S_\sigma$, weil $Z\to C/K_\sigma$ surjektiv mit Kern $S_\sigma$ ist. Drei $L_\sigma$ durch $z$ gäben das Wort $\lambda-z\ne0$ mit drei Nullstellen. Ein anderes $\lambda'=k\lambda+z_0$ ändert den Bogen um Homothetie und Translation. $\square$

**1.2 Zählungen.** Es gibt $\binom{q-1}{2}$ Doppelpunkte, $2(q-1)$ einfache Punkte, auf jeder $L_\sigma$ genau zwei einfache Punkte (das Bild in (iii) verfehlt genau zwei Werte). Dual: Jede $\ell_\sigma$ liegt in genau $p+3$ Hyperebenen ohne weitere Gerade, davon $p+1$ durch $O$ und genau **zwei „Tangentialhyperebenen“ nicht durch $O$**. Jede nicht gewählte Gerade einer sichtbaren Klasse trägt eine ungerade Zahl einfacher Punkte, jede Gerade der Klassen $a,b$ eine gerade (das ist Qvists Parität für das $q$-Bogen-Bild in der dualen Ebene: $q$ Punkte, $q$ ungerade). Probe E3: $c_\sigma=\sigma^2$ und $c_\sigma=\sigma^{-1}$ in $PG(2,p^2)$ geben für $p=3,5,7$ genau diese Zahlen; die duale Konfiguration (v) ist für $p=3,5$ direkt geprüft.

**1.3 Hebungen.** Für feste Spreizung und festes $O$ sind die möglichen $\ell_\sigma$ über $S_\sigma^\perp$ die $p^2$ Geraden der Ebene $\langle O,S_\sigma^\perp\rangle$ nicht durch $O$; sie entsprechen den $c_\sigma\in V$. (Z₂) ist also ein Satz über eine **Wahl von Hebungen**: Lassen sich alle $q-1$ Geraden einer partiellen Spreizung mit Defizienz 2 so nach $PG(4,p)$ heben, dass keine drei in einer Hyperebene liegen, so ist die Spreizung regulär.

**1.4 Kozykel-Form.** $D(\sigma,\tau)(\sigma-\tau)=c_\tau-c_\sigma$ ist ein Korand. Umgekehrt kommt eine Beschriftung $x_{\sigma\tau}=x_{\tau\sigma}\in V$ der Paare genau dann von einem $c$, wenn auf jedem Dreieck $x_{\sigma\tau}(\sigma-\tau)+x_{\tau\rho}(\tau-\rho)+x_{\rho\sigma}(\rho-\sigma)=0$ gilt. (Z₂) sagt: Eine solche Beschriftung, die an jeder Ecke injektiv ist, gibt es nur über einer regulären Spreizung. In $PG(2,p^2)$ mit $c_s=\alpha s^2$ ist $x_{st}=-\alpha(s+t)$.

### 2. Einordnung: drei Fassungen und Pseudo-Ovale (Satz Ä)

**2.1 Fassungen.** Sei $T=\{(y-x\sigma)_\sigma:x,y\in V\}$ das Bild von $Z$ (die „Translationswörter“).

- **(Z₂)** (Fable): Gibt es ein Wort $\lambda\notin T$, sodass alle Wörter von $T\oplus\mathbb F_p\lambda$ außerhalb $T$ höchstens zwei Nullstellen auf $\Sigma^*$ haben, so ist $\mathcal S$ regulär.
- **(Z₂^add):** Dasselbe für einen Raum $N\supset T$ der Dimension 6 statt 5 (ein zweidimensionaler Raum von Bögen modulo Translationen).
- **(Z₂^ext):** Wie (Z₂^add), aber mit nur **einer** verborgenen Klasse $a$: Koordinaten $\Sigma=\Sigma^*\cup\{0\}$ ($q$ Klassen), $N\supset T$ mit $\dim N=6$, Wörter von $N\setminus T$ mit höchstens zwei Nullstellen auf $\Sigma$. (Jeder Bogen in $N$ ist dann eine „Linienparabel“: $q$ Geraden, je eine aus jeder Klasse $\ne a$.)

**Lemma DD.** *Wählt man eine Basis von $N/T$ und schreibt die beiden Bögen als Zeilen einer Matrix $C_\sigma\in M_2(\mathbb F_p)$, so ist $N=\{(y-x\sigma-tC_\sigma)_\sigma:x,y,t\in V\}$, und die Bedingung von (Z₂^add) lautet: Für alle verschiedenen $\sigma,\tau,\rho$ ist*
$$E(\sigma,\tau)-E(\sigma,\rho)\in GL_2(\mathbb F_p),\qquad E(\sigma,\tau)=(C_\tau-C_\sigma)(\sigma-\tau)^{-1}=E(\tau,\sigma).$$
*Für festes $\sigma$ ist $\{E(\sigma,\tau)\}_{\tau\ne\sigma}$ mit $\infty$ eine partielle Spreizmenge mit Defizienz 2: der Quotient des Pseudo-Bogens am Element $\sigma$. Translationen ändern $E$ um eine Konstante ($C_\sigma\mapsto C_\sigma+V'-U'\sigma$ gibt $E\mapsto E+U'$), Basiswechsel um $E\mapsto gE$. In $PG(2,p^2)$ lösen $C_\sigma=\sigma^2$ ($E=-(\sigma+\tau)$) und $C_\sigma=\sigma^{-1}$ ($E=\sigma^{-1}\tau^{-1}$).*

*Beweis.* Ein Wort $(x,y,t)$ mit Nullstellen in $\sigma,\tau,\rho$ erfüllt $x(\sigma-\tau)=t(C_\tau-C_\sigma)$, also $x=tE(\sigma,\tau)=tE(\sigma,\rho)$. Mit $t=0$ folgt $x=0=y$. Also gibt es ein solches Wort genau dann, wenn $t(E(\sigma,\tau)-E(\sigma,\rho))=0$ eine Lösung $t\ne0$ hat. Der Rest ist Nachrechnen. $\square$

Für $h=1$ (Skalare statt Matrizen) ist Lemma DD die Steigungsbedingung eines Bogens: Die zweiten dividierten Differenzen der Punkte $(\sigma,C_\sigma)$ verschwinden nicht, also liegen keine drei auf einer Geraden. (Z₂^add) ist damit die Frage nach einem **Matrixbogen über einer Spreizmenge**: Erzwingt ein „Bogen“ mit Abszissen in $\Sigma^*$, dass $\Sigma^*\cup\{0\}$ ein Körper ist? Die Lösung $C=\sigma^2$ ist die Parabel.

**2.2 Satz Ä.** *Sei $p$ eine ungerade Primzahl.*
*(a) (Z₂) ⇒ (Z₂^add) ⇒ (Z₂^ext).*
*(b) (Z₂^ext) ⇔ (OV$_p$): jedes Pseudo-Oval in $PG(5,p)$ ist ein Pseudo-Kegelschnitt.*
*(c) (Z₂^add) ⇔ (PE$_{p^2}$) ∧ (OV$_p$).*
*(d) Für $p\ge5$: (Z₂^add) ⇒ es gibt keinen additiven $(p^2+2,p^{10},p^2-2)_{p^2}$-Code.*

*Beweis.* (a) Jedes $\lambda\in N\setminus T$ gibt einen Raum wie in (Z₂). Ein ext-Raum auf $\Sigma$ wird durch Streichen der Koordinate $0$ ein Raum auf $\Sigma^*$; die Einschränkung ist injektiv, weil kein Wort $\ne0$ auf $q-1\ge3$ Koordinaten verschwindet.

(b) (Z₂^ext) ⇒ (OV$_p$): Sei $\mathcal O=\{A_0,\dots,A_q\}$ ein Pseudo-Oval aus Geraden in $PG(5,p)=PG(U)$, $C=U^*$, $K_i=A_i^\perp$. Pseudo-Oval heißt: je drei $K_i$ schneiden sich trivial, also hat jedes Wort $\ne0$ des Codes $C\to\prod_i C/K_i$ höchstens zwei Nullstellen. Setze $Z=K_W$ für ein Element $W$. Die $Z\cap K_j$, $j\ne W$, sind $q$ paarweise komplementäre Ebenen von $Z$; mit einer weiteren Komponente $a$ (Defizienz 1) bilden sie eine Spreizung $\mathcal S$ von $Z$. Für $u\in C\setminus Z$ sind $\{z\in Z:z\equiv u\bmod K_j\}$, $j\ne W$, $q$ Geraden, je eine aus jeder Klasse $\ne a$, keine drei durch einen Punkt (sonst hätte $u-z\ne0$ drei Nullstellen). Also trägt $A(\mathcal S)$ einen ext-Raum ($N=C$ eingeschränkt auf die Koordinaten $j\ne W$, injektiv wie in (a)). Nach (Z₂^ext) ist $\mathcal S$ regulär. $\mathcal S$ ist dual zum Quotienten von $\mathcal O$ am Element $A_W$ (wie in Satz Ü), und der ist nach Casse–Thas–Wild genau dann regulär, wenn $\mathcal O$ ein Pseudo-Kegelschnitt ist (Hirschfeld–Thas, Thm. 7.2: für $q$ ungerade ist eine der Spreizungen $\Delta_i,\Delta_i^*$ genau dann regulär, wenn $\mathcal O$ regulär, also ein Pseudo-Kegelschnitt ist).
(OV$_p$) ⇒ (Z₂^ext): Trägt $A(\mathcal S)$ einen ext-Raum $N$ auf $\Sigma$, so füge die Koordinate $W:N\to N/T\cong\mathbb F_p^2$ hinzu. Wörter aus $T\setminus0$ haben die Nullstelle $W$ und höchstens eine weitere (Spreizung), Wörter aus $N\setminus T$ haben in $W$ keine Nullstelle und auf $\Sigma$ höchstens zwei. Das ist ein Code der Länge $q+1$, Dimension 6, mit höchstens zwei Nullstellen je Wort: dual ein Pseudo-Oval aus $q+1$ Geraden in $PG(5,p)$, dessen Quotient bei $A_W$ dual zu $\mathcal S$ ist. Nach (OV$_p$) ist es ein Pseudo-Kegelschnitt, also sind alle Quotienten regulär.

(c) (Z₂^add) ⇒ (PE) ∧ (OV): (OV$_p$) nach (a), (b). (PE$_{p^2}$): Ein Pseudo-Bogen $\mathcal K$ aus $q$ Geraden in $PG(5,p)$ gibt an jedem Element $E$ einen Raum wie in (Z₂^add) (Konstruktion wie in (b), mit $q-1$ statt $q$ Klassen und den zwei Bruck-Zusatzklassen), also sind alle Quotienten regulär. Dann ist die additive Fastebene nach Steinke (2000, Satz 10 bei Penttila–Van de Voorde) ergänzbar, nach Lemma D (Nr. 403) additiv, also liegt $\mathcal K$ in einem Pseudo-Oval. Das ist genau der Schluss von Fables Folgerung P25. (PE) ∧ (OV) ⇒ (Z₂^add): Ein Raum wie in (Z₂^add) gibt einen Pseudo-Bogen $\mathcal K$ aus $q$ Geraden (Koordinaten $\Sigma^*$ und $W$). Nach (PE) liegt er in einem Pseudo-Oval, nach (OV) einem Pseudo-Kegelschnitt. Dessen Quotient bei $A_W$ ist regulär und enthält die $q-1$ Geraden der partiellen Spreizung; die Vervollständigung mit Defizienz 2 ist eindeutig, also ist $\mathcal S$ regulär.

(d) Aus (c) mit Satz RA (Nr. 403; braucht $q\ge15$). Direkt: Fables Lemma 2 liefert in jedem additiven Code die Familien $N_{XY}$, also einen Raum wie in (Z₂^add) über jeder Ebene $A(Z_T)$. $\square$

**2.3 Was das heißt.** (OV$_p$) ist der Fall $n=2$, $q=p$ von Open problem 3 bei Hirschfeld–Thas (2025): „Is every pseudo-oval regular?“ Für $q$ ungerade heißt regulär nach Segre dasselbe wie Pseudo-Kegelschnitt (Bemerkung 6.6 dort). Bekannt laut Übersicht: Pseudo-Ovale in einer hyperbolischen Quadrik $Q^+(5,q)$ sind Pseudo-Kegelschnitte (Shult–Thas); offen ist schon der Unterfall auf der elliptischen Quadrik (Open problem 6), für $q=7$ dort durch Rechnung erledigt (laut Suchauszug, Monzillo u. a., nicht gelesen). Für $p=3$ ist (OV$_3$) nach Penttila–Van de Voorde gerechnet (über Fable, zweite Hand); für $p=5$ folgt (OV$_5$) aus Nr. 401 (Fables P25). **Ein Beweis von (Z₂) für alle $p$ würde also ein offenes Problem über Pseudo-Ovale (gleichwertig: Translations-Verallgemeinerte-Vierecke der Ordnung $(p^2,p^2)$) für alle Primzahlen erledigen.** Ich halte (Z₂) deshalb nicht für den „angreifbareren“ Satz, als den ihn Fables Teil 2 Punkt 4 einschätzt; die Umformulierung in $PG(4,p)$ verschiebt die Schwierigkeit, beseitigt sie nicht.

Die Rangfolge der Fassungen nach Stärke: (Z₂) (einzelne Bögen; schließt zusätzlich Codes mit nur additivem Dreierschnitt aus, Fables Zusatz zu A25) ⇒ (Z₂^add) (reicht für additive Codes und (PE)) ⇒ (Z₂^ext) ⇔ (OV$_p$).

### 3. Der Regulus-Angriff

Frage des Auftrags: Erzwingt „keine drei Geraden in einer Hyperebene“, dass je drei Spreizgeraden ihren Regulus mit in der Spreizung haben? Antwort: **lokal nicht**; Lemma RL zeigt, dass die Bedingung über einem einzelnen Regulus leer ist.

**Lemma T.** *Seien $\ell_1,\ell_2,\ell_3$ paarweise windschiefe Geraden von $PG(4,p)$, die $PG(4,p)$ aufspannen, $H_{ij}=\langle\ell_i,\ell_j\rangle$ (Hyperebenen) und $P_k=\ell_k\cap H_{ij}$. Dann liegen $P_1,P_2,P_3$ auf einer Geraden $t$, und $t$ ist die einzige Gerade, die alle drei $\ell_i$ trifft.*

*Beweis.* $\ell_k\not\subseteq H_{ij}$, weil die drei Geraden $PG(4,p)$ aufspannen; also ist $P_k$ ein Punkt. Eindeutigkeit: Eine Gerade, die $\ell_i$ und $\ell_j$ trifft, liegt in $H_{ij}$ und trifft $\ell_k$ deshalb in $P_k$. Eine Transversale enthält also $P_1,P_2,P_3$, und wegen $P_1\ne P_2$ ($\ell_1,\ell_2$ windschief) ist sie die Gerade $P_1P_2$. Existenz: $P_1\in\ell_1\subseteq H_{13}$ und $P_1\in H_{23}$, ebenso $P_2\in H_{13}\cap H_{23}$. Also liegt $P_1P_2$ in der Ebene $H_{13}\cap H_{23}$, die auch $\ell_3$ enthält; in einer Ebene schneiden sich zwei Geraden. Der Schnittpunkt liegt auf $\ell_3$ und in $H_{12}\supseteq P_1P_2$, ist also $P_3$. $\square$

Mit $O$: $O\notin t$, weil sonst die drei Projektionen einen Punkt gemeinsam hätten. Die Projektion von $t$ ist eine der $p+1$ Transversalen des Regulus $\mathcal R(m_1,m_2,m_3)$ der Projektionen; die übrigen $p$ Transversalen heben sich zu Ebenen durch $O$, die die $\ell_i$ in drei nicht kollinearen Punkten treffen. **Primal** (Bruck–Bose): Die drei Schnittpunkte von $L_1,L_2,L_3$ spannen eine affine Ebene $F$ auf, deren Richtung $n$ die Seitenrichtungen $u_1\in m_1$, $u_2\in m_2$, $u_2-u_1\in m_3$ enthält, also $m_1,m_2,m_3$ trifft: eine Transversale des Regulus. Das ist elementar.

**Lemma RL.** *Sei $\mathcal R=\{m_s:s\in\mathbb F_p\cup\{\infty\}\}$ ein Regulus von $PG(3,p)$, in Koordinaten $m_s=\{(x,sx)\}$, $m_\infty=\{(0,y)\}$, $x,y\in V$, und $U=\mathbb F_p^4\oplus\mathbb F_p$. Die Hebungen $\ell_s=\{(x,sx,x\cdot w_s)\}$, $\ell_\infty=\{(0,y,y\cdot w_\infty)\}$ mit Spaltenvektoren $w_s\in\mathbb F_p^2$ haben genau dann keine drei Geraden in einer Hyperebene, wenn die $p+1$ Punkte $(1:s:w_s)$, $(0:1:w_\infty)$ von $PG(3,p)$ keine drei kollinear haben. Das gilt etwa für $w_s=(s^2,s^3)$, $w_\infty=(0,0)$.*

*Beweis.* Eine Hyperebene $\{(x,y,z):x\cdot\alpha+y\cdot\beta+\gamma z=0\}$ enthält $\ell_s$ genau dann, wenn $\alpha+s\beta+\gamma w_s=0$, und $\ell_\infty$ genau dann, wenn $\beta+\gamma w_\infty=0$. Mit $\gamma=0$ folgt aus zwei endlichen $s$ schon $\alpha=\beta=0$; also $\gamma=1$, und die Bedingung für drei endliche $s_i$ ist $w_{s_i}=-\alpha-s_i\beta$, d. h. die Punkte $(s_i,w_{s_i})$ liegen auf einer affinen Geraden. Mit $\ell_\infty$: $w_{s_1}-w_{s_2}=(s_1-s_2)w_\infty$, d. h. die Gerade durch $(s_1,w_{s_1}),(s_2,w_{s_2})$ hat den Fernpunkt $(0:1:w_\infty)$. Beispiel: $(s,s^2,s^3)$ sind für drei verschiedene $s$ nicht kollinear (Vandermonde), und $w_{s_1}-w_{s_2}=(s_1-s_2)(s_1+s_2,\,s_1^2+s_1s_2+s_2^2)$ ist für $s_1\ne s_2$ nie $(s_1-s_2)\cdot(0,0)$. $\square$

Bemerkenswert ist, dass ebene Bögen hier nicht helfen: Lägen die $p+1$ Punkte in einer Ebene, so wäre der Schnittpunkt der Ebene mit der Geraden $\{(0:0:*)\}$ ein Punkt auf $p+1$ Tangenten eines Ovals, also ein Nukleus; den gibt es für $p$ ungerade nicht. Die Hebung eines Regulus ist also immer „verdrillt“.

**Folgerung.** Keine Bedingung an die Hebungen der Geraden eines einzelnen Regulus (oder an drei, vier beliebige Spreizgeraden) unterscheidet reguläre von nicht regulären Spreizungen. Regularität kann nur aus dem Zusammenspiel vieler Geraden kommen. Das passt zu Fables Befund (die Einzelbogensuche stirbt nicht früh: $1{,}4\cdot10^7$ Knoten je Paar in jeder Ebene der Ordnung 25, §5.2). In der additiven Fassung ist das anders: Dort stirbt die Suche nach wenigen Klassen (§5.3).

**Lemma B (Baer).** *Liegt ein Regulus $\mathcal R$ ganz in $\mathcal S$ und sind alle $p+1$ Klassen von $\mathcal R$ sichtbar, so trifft für je drei $\mathcal R$-Bogengeraden die Ebene $F$ ihres Dreiecks (eine Baer-Unterebene von $A(\mathcal S)$) höchstens $p$ der $p+1$ $\mathcal R$-Bogengeraden.*

*Beweis.* Eine $\mathcal R$-Gerade $L_m$ trifft $F=v+n$ leer oder in einer Geraden von $F$ mit Richtung $n\cap m$; verschiedene $m$ geben verschiedene Richtungen. Träfen alle $p+1$, wären sie mit der Ferngeraden von $F$ $p+2$ Geraden von $PG(2,p)$, keine drei durch einen Punkt: ein duales Hyperoval bei ungeradem $p$. $\square$

Lemma B schließt nichts aus ($PG(2,p^2)$ erfüllt es); es ist die einzige Regulus-Aussage, die ich aus der Bedingung gewinnen konnte.

**Klassenaussagen.** Für André-Ebenen (Hall eingeschlossen) und das Paar $\{x=0,y=0\}$ wirkt die Gruppe $\{(x,y)\mapsto(\alpha x,\beta y):N(\alpha)=N(\beta)\}$ der Ordnung $(q-1)(p+1)$ auf den Bögen, und die sichtbaren Klassen zerfallen in $p-1$ Normklassen-Reguli. Ich habe daraus kein Argument gewonnen. Nach §2.3 wäre ein Beweis für Hall-Ebenen und alle $p$ ein Beweis von (OV$_p$) für alle Pseudo-Ovale mit Hall-Quotient; ein solcher Satz ist mir nicht bekannt.

### 4. Ein schnellerer Test?

Der Auftrag sah eine Rechnung bei $p=7$ nur für den Fall vor, dass die Theorie einen schnelleren Test als die volle Bogensuche liefert. Das tut sie nicht:

- Satz Ü (iii) und die Kozykel-Form sind Umformulierungen; sie ändern den Suchraum nicht.
- Lemma RL schließt lokale Tests über Reguli aus.
- Lemma DD macht die additive Fassung zu einer Suche über $q-1$ Matrizen mit $p^4$ Kandidaten je Klasse. Sie ist schärfer (stirbt bei Ordnung 25 früh), aber bei Ordnung 49 zu breit (§5.4).
- Ein SAT-Ansatz (CaDiCaL über `python-sat`, Kardinalitäten als sequentielle Zähler) braucht schon für ein Paar der Ordnung 25 mehr als 6 Minuten, die Tiefensuche 23 s.

### 5. Rechnungen

Lauf `STAERKE5-Z2`, 26.12.2026. Keine Suche nach Arrays, kein Array, kein `unc`. gcc 13.3.0 (`-O2`, nur C-Standardbibliothek), Python 3 (nur Standardbibliothek), 4 Kerne. Kein Zufall außer `spreads49.py` (`random.Random(7)` für die Erzeuger der Gruppe der Ordnung 48; das Ergebnis wird geprüft, nicht vorausgesetzt).

**5.1 Programme.** `arcz2.c`: Einzelbögen, Tiefensuche mit Vorwärtsprüfung je Punkt (höchstens zwei Geraden), MRV, Translationen durch zwei Geraden durch 0, Homothetien über Vertreter der dritten Klasse. Eingabe ist eine Nebenklassentabelle aus `mktab.py`, die für jede Komponente jedem Punkt von $\mathbb F_p^4$ seine Nebenklasse zuordnet; das Programm kennt keine Matrizen. Es ist damit unabhängig von Fables `arcs.c`. `z2add.c`: Lemma DD als Suche; Punkte $(x,t,y)$, $t\ne0$ normiert; Normierung $C_1=C_2=0$, $C_3=I$; jede Lösung wird mit einer eigenen Zählung über alle $(x,t)\ne0$ nachgeprüft. `mkpair.py` normiert Spreizung und Paar (§1.1). `check_z2.py`: Proben ohne Suche. `spreads49.py`: Spreizungen von $PG(3,7)$.

**5.2 Einzelbögen (`arcz2`).**

| Ordnung | Ebene | Paare | Bögen mod Translationen | Knoten je Paar |
|---|---|---|---|---|
| 9 | Hall (Fable-Klasse 0) | alle 45 | 0 | ≈100 |
| 9 | $PG(2,9)$ (Klasse 1) | alle 45 | 16 | ≈100 |
| 25 | $PG(2,25)$ (Klasse 83) | $\{25,0\}$ | 48 | $1{,}40\cdot10^7$ |
| 25 | 20 nicht desarguessche Klassen | $\{25,0\}$ | 0 | $1{,}40\cdot10^7$ (Spanne $1{,}396$–$1{,}401\cdot10^7$) |

Das deckt sich mit Nr. 401 (Fable: 16 bzw. 48, sonst 0; $2q^2(q-1)$ Bögen insgesamt in $PG(2,q)$, also $2(q-1)$ modulo Translationen). Die Knotenzahl hängt fast nicht von der Ebene ab: Die Suche erkennt die nicht desarguesschen Ebenen nicht früher.

**5.3 Additive Fassung (`z2add`).** „ext“ heißt: Klasse $b$ sichtbar, nur $a$ verborgen.

| Ordnung | Ebene | Paare | Lösungen (normiert) | ext | größte erreichte Tiefe (von $q-1$ bzw. $q$) |
|---|---|---|---|---|---|
| 9 | Hall | alle 45 | 0 | 0 | — |
| 9 | $PG(2,9)$ | alle 45 | 2 | 1 | — |
| 25 | $PG(2,25)$ (Klasse 83) | $\{25,0\}$ | 2 | 1 | 24 bzw. 25 (volle Tiefe); $3{,}1\cdot10^6$ bzw. $3{,}0\cdot10^6$ Knoten |
| 25 | 20 nicht desarguessche Klassen | $\{25,0\}$ | 0 | 0 | **7** in allen 40 Läufen; $7{,}72$–$7{,}83\cdot10^5$ Knoten |

Normiert heißt: $C_1=C_2=0$, $C_3=I$; dann entsprechen die Lösungen eineindeutig den Bogenräumen modulo Translationen. In $PG(2,q)$ sind das genau die zwei Familien $\sigma^2$ und $\sigma^{-1}$ aus Lemma DD; mit sichtbarer Klasse $b=\{y=0\}$ bleibt nur $\sigma^2$, weil $\sigma^{-1}$ über $b$ nicht ergänzbar ist.

**5.4 Ordnung 49: Kostenmessung, nicht gelaufen.**

Paar $\{x=0,y=0\}$ (Komponenten 0 und 1 in `spreads49.py` für `des` und `andre_*`), Teil F von `run_all.sh`, zusammen rund 4 min auf einem Kern (Einzelmessung 4 min 14 s).

| Programm | Ebene | Limit | Ergebnis | Tiefenverteilung (Tiefe: Knoten) |
|---|---|---|---|---|
| `arcz2` (erster Bogen) | $PG(2,49)$ | $2\cdot10^7$ Knoten | kein Bogen gefunden, Limit erreicht | — |
| `z2add` | Hall(49) (`andre_0`) | $2\cdot10^5$ Knoten | Limit | 6: 55, 7: 6 533, 8: 192 402, 9: 1 008 |
| `z2add` | $PG(2,49)$ (`des`) | $2\cdot10^5$ Knoten | Limit | 6: 54, 7: 6 477, 8: 192 165, 9: 1 302 |

Die Rate der additiven Suche liegt bei rund 2 000 Knoten/s; in Tiefe 4 und 5 ist nach $2\cdot10^5$ Knoten jeweils erst der erste Kandidat in Arbeit. **Desarguessche Ebene und Hall-Ebene sind in diesem Fenster nicht zu unterscheiden**, die bekannte Lösung von $PG(2,49)$ (Probe E4) wird nicht erreicht. Bei Ordnung 25 trennten sich die Fälle erst ab Tiefe 7 (dort bricht Hall ab, $PG(2,25)$ hat 66 773 Knoten in Tiefe 7).

Schätzung: Bei Ordnung 25 hat die additive Suche in den Ebenen ohne Lösung rund $10^6$ Knoten; die Breite der ersten Ebenen wächst mit $p^4$ Kandidaten je Klasse. Bei Ordnung 49 liegen schon in Tiefe 8 rund 30 Kinder je Knoten. Ich schätze $10^{11}$ bis $10^{13}$ Knoten je Paar, also Jahre bei dieser Rate. Ohne Symmetriereduktion über die Gruppe der Ebene oder eine bessere Ausbreitung ist Ordnung 49 nicht zu machen, auch nicht für ausgewählte Klassen.

**5.5 Proben ohne Suche (`check_z2.py`).**

| Probe | Ergebnis |
|---|---|
| E1 Lemma T, $p=3$ | 40 von 40 Zufallstripeln (windschief, aufspannend) haben genau eine Transversale (vollständige Aufzählung der Geraden) |
| E2 Lemma RL, $p=3,5,7$ | Hebung $w_s=(s^2,s^3)$, $w_\infty=0$: kein Tripel in einer Hyperebene, Projektionen paarweise windschief |
| E3 Satz Ü, $p=3,5,7$ | $c_s=s^2$ und $c_s=s^{-1}$ in $PG(2,p^2)$: höchstens 2 Geraden je Punkt; einfache Punkte 16, 48, 96 $=2(q-1)$; Doppelpunkte 28, 276, 1128 $=\binom{q-1}{2}$. Dual ($p=3,5$): kein Tripel in einer Hyperebene, $O$ auf keiner Geraden, kein Paar mit $O$ in einer Hyperebene |
| E4 Lemma DD, $p=3,5,7$ | $C=\sigma^2$, $C=\sigma^{-1}$ und $C=\sigma^2$ mit Klasse $0$: höchstens 2 Klassen je Punkt $(x,t,y)$, also Lösungen. Negativproben: $C=\sigma$ (eine Translation, alle Bögen entartet) gibt $q-1$ Klassen durch einen Punkt; $C=\sigma^{-1}$ mit $C_0=0$ gibt 3 |
| E5 Ordnung 49 | `des`, `andre_0` (Hall), `andre_0_1`, `andre_0_2`, `andre_0_3`, `andre_0_1_2`, `andre_0_1_3`, `andre_0_2_4` (reguläre Fastkörperebene), `enf` (Untergruppe der Ordnung 48 von $SL(2,7)$, regulär auf $V\setminus0$: exzeptionelle Fastkörperebene) sind Spreizungen |

E4 zeigt für $p=7$, dass die Bedingung von `z2add` in $PG(2,49)$ erfüllbar ist und die Programme dort das Richtige prüfen würden; gefunden hat die Suche die Lösung im Limit nicht (§5.4).

### 6. Tote Wege (je eine Zeile in `docs/ANSAETZE.md`)

1. **Lokaler Regulusschluss** (`STAERKE5-Z2-REGULUS`): verworfen durch Lemma RL; die Hebungsbedingung ist über jedem Regulus erfüllbar.
2. **SAT für Bögen der Form** (`STAERKE5-Z2-SAT`): CaDiCaL (`python-sat`), mehr als 6 min für ein Paar der Ordnung 25 ohne Ergebnis gegen 23 s Tiefensuche; geparkt.
3. **Bogensuche Ordnung 49** (`STAERKE5-Z2-Q49`): Einzel- und additive Fassung nicht durchführbar (§5.4); geparkt.
4. **(Z₂) als „angreifbarere“ Fassung** (Fable Teil 2 Punkt 4): Satz Ä zeigt, dass schon die schwächste Fassung das Pseudo-Oval-Problem (OV$_p$) ist. Kein toter Weg im strengen Sinn, aber eine Neubewertung; eingetragen bei Zeile 3 als Grund.

### 7. Reproduktion

```bash
cd scripts/fernziel/staerke5_z2
sha256sum -c SHA256SUMS        # Quellen, output.txt
./run_all.sh                   # baut arcz2, z2add; schreibt output.txt neu (deterministisch)
sha256sum -c SHA256SUMS
```

Abhängigkeiten: gcc (C-Standardbibliothek), Python 3 (Standardbibliothek). Eingaben der Ordnungen 9 und 25: `scripts/fernziel/staerke5_additiv/c9.txt`, `c25.txt` (Fable, im Repo). Laufzeit `run_all.sh`: 902 s (15 min 02 s, 4 Kerne, Xeon 2,1 GHz); Einzelheiten in `laufzeit.txt`. Nicht in `run_all.sh`: die SAT-Messung (§4; braucht `python-sat`, nicht im Repo).

SHA-256 `output.txt`: `583bd3edaa0cc8fed4fbf804075d54e00d5a4728c2633490a492555e4c15d5ad`.

Nicht ausgeführt: die Verifier des Repos (`verifiers/`), weil kein Array entsteht; `sha256sum -c verifiers/SHA256SUMS` und `git diff main -- verifiers/` siehe HANDOVER.

## Teil 2 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Literaturwache zu (OV$_p$) für $p=7$.** Wenn (OV$_7$) inzwischen gerechnet ist (die Übersicht nennt nur den elliptischen Fall), folgt (Z₂^ext) für $p=7$ sofort, und für (Z₂^add) fehlt dann nur (PE$_{49}$). Erst lesen, dann rechnen.
2. **Rechnung (OV$_7$) direkt:** Pseudo-Ovale in $PG(5,7)$ über Lemma DD mit Klasse $b$ sichtbar (ext), Ebene für Ebene; das ist dieselbe Suche wie §5.3 und braucht eine Reduktion über die Kollineationsgruppe der Ebene (Bahnen der Kandidaten auf den ersten drei Ebenen). Vorhersage: keine Lösung außer $PG(2,49)$. Ohne Reduktion nicht starten.
3. **Lemma DD als eigene Frage.** „Matrixbögen über Spreizmengen“: Gibt es $C_\sigma$ mit invertierbaren zweiten dividierten Differenzen nur über Körpern? Für Halbkörper-Spreizmengen gibt es mit $C_\sigma=\sigma\circ\sigma$ (kommutativ) einen Kandidaten; das sind Fables DO-Bögen an Typ I. Eine Gegenlese könnte prüfen, ob Lemma DD für $h\ge3$ genau Vermutung (Z) in additiver Form ist.
4. **Gegenlese** von Satz Ü, Satz Ä und Lemma RL aus einer anderen Modellfamilie; Satz Ä (b) gegen Casse–Thas–Wild im Original (Definition der $\Delta_i$ als Quotient).

## Credit

Fable (Vermutung (Z), Lemma 1, 2, D, Satz RA, die Idee der dualen Fassung in $PG(4,p)$, Folgerung P25, deren Schluss in Satz Ä (c) wiederkehrt), Helium (Hinweis auf die Holonomie-Sicht), Opus früher (Satz PL). Neu hier (Opus): Satz Ü als Äquivalenz mit Umkehrung, Satz Ä (Einordnung gegen das Pseudo-Oval-Problem), Lemma DD, Lemma T mit primaler Deutung, Lemma RL, Lemma B, die Programme `arcz2.c`, `z2add.c` und die Kostenmessung bei Ordnung 49. Literatur: Casse–Thas–Wild, Shult–Thas, Hirschfeld–Thas (Übersicht), Penttila–Van de Voorde, Steinke.

## HANDOVER

```text
branch: claude/magical-ramanujan-b24t0a
commit: siehe PR
target: (Z₂), (Z₂^add), (Z₂^ext) für Translationsebenen der Ordnung p², p ungerade
ergebnis: Satz Ü (duale Fassung, Äquivalenz), Satz Ä ((Z₂^ext) ⇔ (OV_p), (Z₂^add) ⇔ (PE) ∧ (OV)), Lemma DD, T, RL, B; Regulusschluss lokal leer
rechnung: Ordnung 9 und 25 reproduziert (arcz2, z2add, ext); Ordnung 49 nicht gelaufen (Knotenlimits)
live_record: keiner
run_log: GEGENLESE-LIN-HALL-DOT | LIT-ADDITIV-25-27 | MDS-OBERE-KANTE-PACKUNG (unverändert)
gate_status: Verifier-SHA 3/3, git diff main -- verifiers/ leer, test_verifiers 23/23, Repro-SHA 12/12, kein CA-Kandidat
files: 14 neu (Bericht, 13 unter scripts/fernziel/staerke5_z2/) / 1 geändert (docs/ANSAETZE.md, 3 Zeilen) / geschützte Pfade leer
deviations: kein Klassensatz (André, Hall) für alle p; p = 7 nicht gerechnet; RUN_LOG, STATUS, THEOREMS, FERNZIEL laut Auftrag nicht geändert; SAT-Messung außerhalb run_all.sh (python-sat); Budget 902 s Repro, rund 1 h Rechnung gesamt
unverified: Satz Ü, Ä, Lemma DD, T, RL, B (Handbeweise, C); Casse–Thas–Wild, Steinke, Penttila–Van de Voorde, Monzillo u. a. aus zweiter Hand (Übersicht, Suchauszug)
repro: cd scripts/fernziel/staerke5_z2 && ./run_all.sh && sha256sum -c SHA256SUMS
sha256: 583bd3edaa0cc8fed4fbf804075d54e00d5a4728c2633490a492555e4c15d5ad (output.txt)
decision_question: (1) Literaturwache (OV_7): Vorhersage gerechnet oder offen, kein Tabellenwert. (2) Bahnreduktion Ordnung 49 (Teil 2 Punkt 2): Vorhersage nur PG(2,49) mit Lösung, Tabellenwert 1347 Ebenen. (3) Gegenlese Satz Ä (b) gegen CTW im Original.
```

### 9. Literatur

- J. W. P. Hirschfeld, J. A. Thas, *Arcs, Caps and Generalisations in a Finite Projective Space*, [arXiv:2503.06243](https://arxiv.org/abs/2503.06243) (2025). Gelesen über einen Abruf der HTML-Fassung bis §8.2: Bemerkung 6.6, Open problem 3 („Is every pseudo-oval regular?“), Thm. 7.2 (Casse–Thas–Wild), Thm. 7.8 (Shult–Thas), Open problem 6 (elliptische Quadrik).
- L. R. A. Casse, J. A. Thas, P. R. Wild, *$(q^n+1)$-sets of $PG(3n-1,q)$, generalized quadrangles and Laguerre planes*, Simon Stevin 59 (1985). Nur über Hirschfeld–Thas und Penttila–Van de Voorde.
- T. Penttila, G. Van de Voorde, *Extending pseudo-arcs in odd characteristic*, Finite Fields Appl. 22 (2013); [arXiv:1512.04826](https://arxiv.org/abs/1512.04826). Nur über Fables Bericht.
- G. F. Steinke, Satz über Fastebenen (2000), zitiert als Satz 10 bei Penttila–Van de Voorde. Nur über Fable.
- Monzillo u. a., Pseudo-Ovale auf $Q^-(5,q)$ ([arXiv:2402.19211](https://arxiv.org/abs/2402.19211)): nur Suchauszug („the only pseudo-ovals contained in $Q^-(5,7)$ are elementary“), nicht gelesen.
- R. Mathon, G. Royle, *The translation planes of order 49*, Des. Codes Cryptogr. 5 (1995). Nur Anzahl 1347, über Fable.
