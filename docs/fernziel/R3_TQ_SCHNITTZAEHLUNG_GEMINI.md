# Schnittzählung unter (V): Fehlzeilen-Einschluss und Bruchstelle

R3/R4 · 16.12.2026 · `TQ-SCHNITTZAEHLUNG` · Gemini 4 Neon · Basis `dfef0db` ·
Bezug auf [Nr. 256–257](R3_TQ_MITTELPUNKTE_ASTRA.md),
[Leichte Ecken §1–2](R3_TQ_LEICHTE_ECKEN_ASTRA.md) und
[Nachtrag 74–76](R3_TQ_ABNAHME_2_CLAUDE.md).
**C** bezeichnet einen vollständigen Beweisvorschlag zur Gegenlese, **Skizze**
einen offenen Punkt. Kein Registerstatus.

**Kurzergebnis.** Eine Schranke $S_{\mathrm{RHS}} = o(D^2R)$ für die rechte Seite
von Nr. 257 lässt sich aus dem Fehlzeilen-Einschluss und der Überdeckung allein
**nicht** beweisen – auch nicht im Teilbereich $\sqrt{q} \le h \le q^{2/3}$.
Behauptung 2 (**C**) zeigt unbedingt unter (V), dass $S_{\mathrm{RHS}} = o(D^2R)$
zwingend $\sum_{x,i} c(x,i)^2 = o(qR)$ sowie
$\sum_{x,i} \beta_{\mathrm{full}}(x,i)\,c(x,i) = o(DR)$ erfordert; der erste Punkt
ist gerade der offene Ausschluss vieler Mittelpunkte am selben Punkt (Nr. 255).
Der Fehlzeilen-Einschluss aus $N_1 = o(qR)$ (Behauptung 1, **C**) schließt
$h < \sqrt{q/8}$ direkt aus, wird aber ab $h \ge \sqrt{q}$ wegen $D < h$ stumpf.
Behauptung 3 (**C**) liefert den Fensterausschluss unter expliziten
Zusatzannahmen (Z1) + (Z2)/(Z2'), die genau diese beiden Hürden benennen.

---

## 1. Verletzte Eigenschaften im Modell Nr. 256 und mögliche Wirkung auf $|I_i(B,x)\cap J_{ik}(x)|$

1. **Keine echten $H$-Flächen $F\in V$ und kein $h\times h$-Lückenrechteck:**
   Nr. 256 trägt nur Marken statt fast voller Flächen $F\parallel ij'$ ($m_F\ge q-h$);
   ein Nachrüsten bei $b=p$ Mittelpunkten erzwingt $|V|\ge\Omega(R_X/b)$ und sprengt das
   Budget mit $|V|q=\Omega(pR_X)\gg R_X$. Unter (V) zwingt $N_1=o(qR)$ hingegen fast alle
   $i$-Werte jeder behaltenen Querfläche $G\parallel ik$ in die Fehlzeilenmenge $U_i(F)$
   ($|U_i(F)|\le h$) jeder zugehörigen Fläche $F\in V$ (Behauptung 1).
2. **Keine globale Überdeckung ($m_G\ge 1$ überall):**
   Im Modell sind fast alle 2-Flächen leer und alle Blattwerte auf dasselbe
   $\mathbb F_p\subset[q]$ beschränkt, weshalb $I_i(B,x)=J_{ik}(x)$ exakt gilt.
   Ein echtes Array deckt jede 2-Fläche ab ($|S\cap\{x_i=a\}|\in[q^{q-1},q^{q-1}+d]$
   und $\sum_{x\in S\cap B}(m_{G_{ik}(x)}-1)\le e_3(B+L_k)$ je 3-Würfel).
3. **Mögliche Wirkung:** Streuen die $U_i(F)$ – und damit $J_{ik}(x)$ über verschiedene
   $k$ – über $[q]$, sinkt $|I_i(B,x)\cap J_{ik}(x)|$ für $B\notin H$ auf $\approx(m_B-1)D/q$.

---

## 2. Voraussetzungen (V) und Notation

Es gelten durchweg alle sechs Punkte von **(V)** wie in
[Leichte Ecken §1](R3_TQ_LEICHTE_ECKEN_ASTRA.md) und
[Nr. 257](R3_TQ_MITTELPUNKTE_ASTRA.md):
(1) $q\to\infty$, $S\subseteq[q]^{q+2}$ trifft jede 2-Fläche, höchstens ein Punkt je
Koordinatengerade, $d=|S|-q^q$, $R=\binom{q+2}2 d=\sum_G(m_G-1)>0$;
(2) $d\le Cq^{q-2}$ bei festem $C\ge 6$;
(3) $0\le h=o(q)$ ganzzahlig, $H=\{G:m_G\ge q-h\}$;
(4) $T=\max(1,R^{-1}\sum_{G\notin H}m_G(m_G-1))=o(q)$;
(5) $N_1=o(qR)$ zählt mit Vielfachheiten über $F\in V$ und freie Außenrichtungen $k$
(keine weitere $H$-Fläche in $F+L_k$) die Außenpunkte in $F+L_k\setminus F$, deren
Projektion auf $F$ auf genau einer belegten Geraden liegt;
(6) festes $0<\varepsilon<2/C$, Auswahl $V\subseteq H$ mit $w=|V|q/R\ge 2/C-\varepsilon-o(1)$,
$w\le 1/3+o(1)$, $E_F<\sqrt{Tq}$, Tripelmenge $\mathcal T$ mit $|\mathcal T|=(w+o(1))qR$
(höchstens eine Wahl je $(F,k,\text{Außenschicht})$, Projektion im Lückenrechteck
$U_i(F)\times U_j(F)$, Querflächen mit $L<m\le s$), $s=4(h+\lceil\sqrt q\rceil+1)$,
$L=\lfloor\sqrt{q/(h+1)}\rfloor$, $T_Q\le T$. Nach Nr. 245 gilt $T_Q\ge(2w-o(1))q/h$
und $h\to\infty$.

Setze $D:=\lfloor q/(8h)\rfloor\to\infty$ und bilde die Gruppen $(G,k)$ nach Schritt 2
von [Leichte Ecken §2](R3_TQ_LEICHTE_ECKEN_ASTRA.md) für ganz $\mathcal T$ ohne
Kürzung auf $b$ (behalten genau bei $|Y(G,k)|\ge D+1$; es bleiben
$M\ge(3w/4-o(1))qR$ Tripel). Für $B\parallel ij$, $x\in S\cap B$ sei $I_i(B,x)$
die Menge der $i$-Werte von $(S\cap B)\setminus\{x\}$, für die $ik$-Fläche
$G_{ik}(x)$ durch $x$ sei $J_{ik}(x)$ die Menge der $i$-Werte von
$Y(G_{ik}(x),k)\setminus\{x\}$ falls $(G_{ik}(x),k)$ behalten und $x\in Y(G_{ik}(x),k)$,
sonst leer. Die rechte Seite von Nr. 257 ist

$$
S_{\mathrm{RHS}} := \sum_{B,x,i}\sum_{k\notin\{i,j\}}
\min\bigl\{D,|I_i(B,x)\cap J_{ik}(x)|\bigr\}.
$$

Ferner sei für jedes $(x,i)$ mit $x\in S$, $i\in[q+2]$:
$C(x,i):=\{k\ne i: J_{ik}(x)\ne\emptyset\}$, $c(x,i):=|C(x,i)|$,
$\beta_H(x,i):=|\{B\in H: x\in B,\; i\in\operatorname{dir}B\}|$ und
$\beta_{\mathrm{full}}(x,i):=|\{B\in H: m_B=q,\; x\in B,\; i\in\operatorname{dir}B\}|$.

---

## 3. Fehlzeilen-Einschluss aus $N_1=o(qR)$ und seine Grenze (C, unter (V))

Für jede behaltene Gruppe $(G,k)$ mit $G\parallel ik$ sei $\mathcal F(G,k)$ die Menge
aller $F\in V$ (etwa $F\parallel ij'$, $j'\notin\{i,k\}$), die mindestens ein Tripel
$(F,k,y)\in\mathcal T$ mit $y\in Y(G,k)$ tragen. Sei $U_i(F)\subseteq[q]$ die Menge
der fehlenden $i$-Zeilen von $F$ ($|U_i(F)|=q-m_F\le h$) und
$E_1(F,G):=\{u_i: u\in S\cap G,\; u_i\notin U_i(F)\}$.

**Behauptung 1 (C, unter (V)).**
1. Für jede behaltene Gruppe $(G,k)$ mit $G\parallel ik$, jedes $x\in Y(G,k)$ und
   jedes $F\in\mathcal F(G,k)$ gilt
   $$J_{ik}(x)\cup\{x_i\}\subseteq U_i(F)\cup E_1(F,G).$$
2. Summiert über alle behaltenen Gruppen $(G,k)$ und $F\in\mathcal F(G,k)$ gilt
   $$\sum_{(G,k)}\sum_{F\in\mathcal F(G,k)}|E_1(F,G)|\le N_1 = o(qR).$$
3. **Folgerung:** Für jedes feste $\eta>0$ schließt (V) den Bereich
   $h\le\sqrt{q/(8(1+\eta))}$ direkt aus. Ab $h\ge\sqrt q$ gilt dagegen $D<h$,
   sodass (1)–(2) keine Größenkollision mit $|U_i(F)|\le h$ mehr erzwingen.

*Beweis.* (1) ist unmittelbar, da jedes $u\in Y(G,k)\subseteq S\cap G$ entweder
$u_i\in U_i(F)$ oder $u_i\in E_1(F,G)$ erfüllt.
Für (2) sei $F\in\mathcal F(G,k)$ ($F\parallel ij'$) mit einem Zeugen
$(F,k,y)\in\mathcal T$, $y\in Y(G,k)$. Nach (V) ist $k$ freie Außenrichtung von $F$,
$y\in F+L_k\setminus F$, und $y_{j'}\in U_{j'}(F)$ ist eine leere $j'$-Spalte in $F$.
Jedes $u\in S\cap G$ stimmt mit $y$ außerhalb $\{i,k\}$ überein, liegt also in $F+L_k$
mit $u_{j'}=y_{j'}\in U_{j'}(F)$. Da diese $j'$-Spalte in $F$ leer ist, folgt
$u\in F+L_k\setminus F$. Ist zudem $u_i\in E_1(F,G)$, also $u_i\notin U_i(F)$, so liegt
die Projektion $(u_i,u_{j'})$ auf der belegten $i$-Zeile $u_i$ und der leeren
$j'$-Spalte $u_{j'}$ von $F$, also auf **genau einer** belegten Geraden in $F$.
Damit zählt $(F,k,u)$ zu $N_1$. Umgekehrt bestimmt $(F,k,u)$ eindeutig, welche der
beiden Richtungen von $F$ die belegte Zeile trägt (nämlich $i$), und damit eindeutig
$G=G_{ik}(u)$ sowie $u_i$ (nach Geradeneinfachheit). Die Abbildung
$((G,k),F,u_i)\mapsto(F,k,u)$ ist also injektiv in die $N_1$-Menge; das gibt (2).

Für (3): Jedes der $M$ verbliebenen Tripel $(F,k,y)$ benutzt zwei behaltene Gruppen
$(G,k)$ mit $F\in\mathcal F(G,k)$ und erfüllt $y_i\in U_i(F)$, sodass jedes Paar
$((G,k),F)$ höchstens $|U_i(F)|\le h$ Tripel trägt (Geradeneinfachheit auf $G$).
Bei $h\le\sqrt{q/(8(1+\eta))}$ gilt wegen $h\to\infty$ für große $q$ bereits
$D\ge(1+\eta/2)h$; da $u\mapsto u_i$ auf $Y(G,k)\subseteq S\cap G$ geradeneinfach
injektiv ist, folgt $|E_1(F,G)|\ge|Y(G,k)|-|U_i(F)|\ge D-h\ge(\eta/2)h$ für jedes
$((G,k),F)$. Mit (2) folgt
$2M\le\sum_{(G,k)}\sum_{F\in\mathcal F(G,k)}h\le(2/\eta)N_1=o(qR)$, im Widerspruch zu
$M\ge(3w/4-o(1))qR$. $\square$

---

## 4. Genauer Bruchpunkt: Unbedingte untere Schranken für $S_{\mathrm{RHS}}$ (C, unter (V))

**Behauptung 2 (C, unter (V)).** Für große $q$ gelten die beiden unteren Schranken

$$
S_{\mathrm{RHS}} \ge \frac{D^2}{q-1}\sum_{x,i} c(x,i)^2 - 4DR
\qquad\text{mit}\qquad
\left(\frac{3w}{2}-o(1)\right)R \le \sum_{x,i} c(x,i) \le 4R,
\tag{1}
$$

$$
S_{\mathrm{RHS}} \ge D\sum_{x,i} \beta_{\mathrm{full}}(x,i)\,c(x,i).
\tag{2}
$$

Insbesondere erzwingt $S_{\mathrm{RHS}}=o(D^2R)$ für **jedes** $h=o(q)$ (auch im
Teilbereich $\sqrt{q}\le h\le q^{2/3}$) zwingend beide Bedingungen

$$
\sum_{x,i} c(x,i)^2 = o(qR)
\qquad\text{und}\qquad
\sum_{x,i}\beta_{\mathrm{full}}(x,i)\,c(x,i) = o(DR).
\tag{3}
$$

*Beweis.* Für (1) fixiere $(x,i)$. Für jedes $k\in C(x,i)$ hat $J_{ik}(x)$ nach
Geradeneinfachheit auf $G_{ik}(x)$ Mächtigkeit $|Y(G_{ik}(x),k)|-1\ge D$ und liegt in
$[q]\setminus\{x_i\}$. Wähle eine beliebige Teilmenge $J'_{ik}(x)\subseteq J_{ik}(x)$
der Größe exakt $D$. Für jedes geordnete Paar $j\ne k$ in $C(x,i)$ ist
$B:=G_{ij}(x)\parallel ij$ eine 2-Fläche durch $x$ mit $m_B\ge D+1\ge 2$,
$i\in\operatorname{dir}B$ und $k\notin\{i,j\}$. Die Zuordnung
$(x,i,j,k)\mapsto(B,x,i,k)$ ist injektiv (da $B$ und $i$ die zweite Richtung $j$
festlegen). Wegen $Y(B,j)\setminus\{x\}\subseteq(S\cap B)\setminus\{x\}$ gilt
$J'_{ij}(x)\subseteq J_{ij}(x)\subseteq I_i(B,x)$ und $|J'_{ij}(x)\cap J'_{ik}(x)|\le D$,
also $\min\{D,|I_i(B,x)\cap J_{ik}(x)|\}\ge|J'_{ij}(x)\cap J'_{ik}(x)|$.
Mit $\mu'(x,i,a):=|\{k\in C(x,i): a\in J'_{ik}(x)\}|$ und
$\sum_{a\in[q]\setminus\{x_i\}}\mu'(x,i,a)=c(x,i)D$ liefert Cauchy–Schwarz über die
$q-1$ Werte $a\in[q]\setminus\{x_i\}$:

$$
S_{\mathrm{RHS}}
\ge \sum_{x,i}\sum_{\substack{j,k\in C(x,i)\\ j\ne k}}|J'_{ij}(x)\cap J'_{ik}(x)|
= \sum_{x,i}\sum_{a\in[q]\setminus\{x_i\}}\mu'(x,i,a)\bigl(\mu'(x,i,a)-1\bigr)
\ge \frac{D^2}{q-1}\sum_{x,i} c(x,i)^2 - D\sum_{x,i} c(x,i).
$$

Es gilt $\sum_{x,i} c(x,i)=\sum_{x,k} d'_{xk}\le 4R$ wie in (3) von
[Leichte Ecken §2](R3_TQ_LEICHTE_ECKEN_ASTRA.md). Da bei festem $k$ höchstens $q+1$
andere Richtungen $i$ existieren, ist $d'_{xk}-1\le q$ und somit
$(3w/4-o(1))qR\le M\le\sum_{x,k}\binom{d'_{xk}}2\le\frac{q}{2}\sum_{x,k} d'_{xk}$,
also $\sum_{x,i} c(x,i)\ge(3w/2-o(1))R$. Das ergibt (1).

Für (2) sei $B\parallel ij$ eine volle $H$-Fläche ($m_B=q$) mit $x\in S\cap B$.
Für große $q$ gilt $s=o(q)<q=m_B$, weshalb $B$ keine Querfläche eines Tripels aus
$\mathcal T$ sein kann; folglich gilt $j\notin C(x,i)$. Nach Geradeneinfachheit ist
$I_i(B,x)=[q]\setminus\{x_i\}\supseteq J_{ik}(x)$ für jedes $k\in C(x,i)$, also
$\min\{D,|I_i(B,x)\cap J_{ik}(x)|\}=D$. Summieren über alle $B\in H$ mit $m_B=q$,
$x\in S\cap B$, $i\in\operatorname{dir}B$ und $k\in C(x,i)$ liefert (2).
Da $D\to\infty$, ist $4DR=o(D^2R)$, sodass (3) sofort aus (1) und (2) folgt. $\square$

**Warum Schritt 2 hier scheitert.**
- **(Zu (1)):** Selbst wenn die Fehlzeilenmengen $U_i(F)$ und die Gruppenmengen
  $J_{ik}(x)$ maximal gestreut (ohne jede Ausrichtung) über $[q]\setminus\{x_i\}$
  verteilt sind, erzwingt das Schubfachprinzip auf $[q]\setminus\{x_i\}$ allein auf den
  behaltenen Querflächen $B=G_{ij}(x)$ bereits $S_{\mathrm{RHS}}=\Omega(D^2R)$, sobald
  das gewichtete Mittel $\bar c=(\sum c(x,i)^2)/(\sum c(x,i))$ von der Ordnung
  $\Theta(q)$ ist. Genau das tritt beim extremalen lokalen Graphen $K_{q/2,q/2}$ aus
  Nr. 248 (G2) auf. Ein Beweis von $S_{\mathrm{RHS}}=o(D^2R)$ kann daher nicht
  über Schnitt-Dekorrelation gelingen, bevor $\sum_{x,i}c(x,i)^2=o(qR)$ bewiesen ist
  (und damit der Kern von Nr. 255 – das Ausschließen von $\Theta(q)$ Mittelpunkten am
  selben Punkt – bereits gelöst ist). Zudem wirft die Übergangsungleichung
  $K\le S_{\mathrm{RHS}}$ die Bedingung weg, dass $(G_{jk}(y),k)$ selbst behalten ist,
  wodurch $S_{\mathrm{RHS}}$ auch bei bipartitem $\Lambda_x$ alle Paare $(j,k)\in C(x,i)^2$
  mitzählt.
- **(Zu (2)):** Auf vollen Flächen $B\in H\setminus V$ ist $I_i(B,x)=[q]\setminus\{x_i\}$,
  sodass kein Argument über $U_i(F)$ den Schnitt $|I_i(B,x)\cap J_{ik}(x)|$ verkleinert.
  Bereits $|H_{\mathrm{full}}|=\Theta(R/(qh))=o(R/q)$ volle Flächen außerhalb von $V$
  (unsichtbar für $w$, $T$ und $N_1$) genügen bei $c(x,i)=\Theta(q)$ und
  $\beta_{\mathrm{full}}(x,i)=\Theta(D)$ für $S_{\mathrm{RHS}}=\Omega(D^2R)$
  (lokal realisiert im hyperbolischen Quadrikmodell $Q^+(3,p)\subset\operatorname{PG}(3,p)$
  über $\mathbb F_p^4$, $p\ge 5$ prim, $q=p^2$, $h=p$, mit $c(x,i)=(q-1)/2$,
  $\beta_{\mathrm{full}}(x,i)=(p-3)/2$ und paarweise disjunkten Geraden $J_{ik}(x)$
  über verschiedene $k$-Klassen).

---

## 5. Bedingte Schranke unter expliziten Zusatzannahmen (C, unter (V) + Zusatzannahmen)

Setze $\mu(x,i,a):=|\{k\in C(x,i): a\in J_{ik}(x)\}|$ für $a\in[q]\setminus\{x_i\}$.

**Behauptung 3 (C, unter (V) + (Z1) + (Z2) bzw. (Z2')).**
Gilt unter (V) zusätzlich die $H$-Flächen-Bedingung
- **(Z1)** $\sum_{x,i}\beta_H(x,i)\,c(x,i)=o(DR)$

sowie eine der beiden folgenden Bedingungen für $B\notin H$:
- **(Z2)** $\mu(x,i,a)\le M_0$ überall mit $M_0 T=o(D^2)$ (z. B. $M_0=O(1)$ bei $T=o(D^2)$), oder
- **(Z2')** $c(x,i)\le b$ überall mit $bT=o(qD)$ (z. B. $b=O(D)$ für jedes $T=o(q)$)
  und Dekorrelation
  $\sum_{k\in C(x,i)}\min\{D,|I_i(B,x)\cap J_{ik}(x)|\}\le C_0\frac{c(x,i)D}{q}(m_B-1)$
  für alle $(B,x,i)$ mit $B\notin H$ bei festem $C_0$,

so folgt $S_{\mathrm{RHS}}=o(D^2R)$, im Widerspruch zu Nr. 257; das Fenster ist ausgeschlossen.

*Beweis.* Zerlege $S_{\mathrm{RHS}}=S_H+S_{\notin H}$ nach $B\in H$ und $B\notin H$.
Auf $B\in H$ gibt (Z1) unmittelbar
$S_H\le D\sum_{B\in H,x,i} c(x,i)=D\sum_{x,i}\beta_H(x,i)\,c(x,i)=o(D^2R)$.
Auf $B\notin H$ gilt unter (Z2):

$$
S_{\notin H}
\le \sum_{B\notin H,x,i}\sum_{a\in I_i(B,x)}\mu(x,i,a)
\le M_0\sum_{B\notin H} 2m_B(m_B-1)
\le 2M_0 T R = o(D^2R).
$$

Unter (Z2') gilt entsprechend

$$
S_{\notin H}
\le \sum_{B\notin H,x,i} C_0\frac{bD}{q}(m_B-1)
\le \frac{2C_0 bDT}{q}R = o(D^2R).
$$

Zusammen folgt $S_{\mathrm{RHS}}=o(D^2R)$, im Widerspruch zu
$\Omega_{C,\varepsilon}(D^2R)\le K\le S_{\mathrm{RHS}}$ aus Nr. 257. $\square$

*Bemerkung zur Schärfe.* Nach Behauptung 2 ist (Z1) (zumindest auf $H_{\mathrm{full}}$)
notwendig, und in (Z2') erzwingt $bT=o(qD)$ zusammen mit $T\ge\Omega(D)$ (Nr. 245)
genau $b=o(q)$, also dieselbe Schwelle $\bar c=o(q)$ wie (3).

---

## 6. Offene Punkte

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| Behauptung 1 (Fehlzeilen-Einschluss aus $N_1=o(qR)$, Ausschluss $h<\sqrt{q/8}$) | C | Gegenlese |
| Behauptung 2 (unbedingte untere Schranken für $S_{\mathrm{RHS}}$, Notwendigkeit von $\sum c(x,i)^2=o(qR)$ und $\sum\beta_{\mathrm{full}}c=o(DR)$) | C | Gegenlese |
| Behauptung 3 (bedingter Fensterausschluss unter (V) + (Z1) + (Z2)/(Z2')) | C | Gegenlese |
| Nachweis von $\sum_{x,i} c(x,i)^2=o(qR)$ unter (V) (Vorbedingung für $S_{\mathrm{RHS}}=o(D^2R)$) | Skizze | Ausschluss von $c(x,i)=\Theta(q)$ am selben Punkt (Kern von Nr. 255); offene Frage, ob direkte Schranke an $K$ (mit Erhalt der Bedingung $G_{jk}(y)$ behalten) statt $S_{\mathrm{RHS}}$ diese Barriere umgeht |
| Nachweis von (Z1) und (Z2)/(Z2') unter (V) für $h\ge\sqrt q$ | Skizze | Kontrolle voller $H$-Flächen in $H\setminus V$ an aktiven Punkten sowie globale Dekorrelation der Fehlzeilenmengen $U_i(F)$ |
