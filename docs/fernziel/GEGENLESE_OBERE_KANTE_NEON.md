Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Neon: MDS obere Kante (`MDS_OBERE_KANTE_RELATIONEN_DOT.md`)

25.12.2026 · Gegenstand: [`docs/fernziel/MDS_OBERE_KANTE_RELATIONEN_DOT.md`](MDS_OBERE_KANTE_RELATIONEN_DOT.md) auf `main` @ `5d7fdc3` (nach Merge von `#772`). Prüfer: [`scripts/fernziel/mds_obere_kante_dot/run.sh`](../../scripts/fernziel/mds_obere_kante_dot/run.sh), vollständig ausgeführt. Keine bestehenden Dateien geändert.

---

## Teil 1 – Urteil zuerst und vollständig

### Gesamtübersicht

| Nr. | Prüfpunkt | Stelle (`MDS_OBERE_KANTE_RELATIONEN_DOT.md`) | Urteil |
|---|---|---|---|
| 1a | §3 Relationslemma, Teil 1 ($\ge t+1$ bijektive Komponenten, Charakterargument mit $b_i$) | §3, Z. 84–107 | **hält** |
| 1b | §3 Relationslemma, Teil 2 ($\dim V(D) \le N-t$) | §3, Z. 92, 109 | **hält** |
| 1c | §3 Relationslemma, Teil 3 (Gleichheit $\Rightarrow$ linearer $[N,N-t,t+1]_p$-MDS-Code) + Übertrag mit Ball | §3, Z. 93, 111–115 | **hält** |
| 2a | §4 Segre-Schritt im Relationsraum ($\dim V(E_i)=3 \Rightarrow E_i$ linear bis auf Symbolkarten) | §4, Z. 119–132 | **hält** |
| 2b | §4 Fourier-Erweiterungsschluss (lineares $E_i \Rightarrow$ linearer $[p+2,p-2,5]_p$-Code $\Rightarrow$ Widerspruch) | §4, Z. 134–138 | **hält** |
| 3 | §5 Maximalgrad 2 im Graphen $\Gamma$ der gruppenaffinen Hüllen (Schnittzählung $p^{p-1}$ gegen $p^{p-2}$ mit §2.1, Tabelle) | §5, Z. 140–160 | **hält** |
| 4 | §2.1 Dreifach-Stern (Stichprobe inkl. Momentenkontrolle zu Lemma T/T1) | §2.1, Z. 31–48 | **hält** |
| P | Prüfer `scripts/fernziel/mds_obere_kante_dot/run.sh` (`check.py`, `ref/referenz.txt`, `SHA256SUMS`) | §7, Z. 176–194 | **hält** |

Alle vier geprüften Beweisabschnitte (§3, §4, §5 sowie stichprobenartig §2.1) tragen ohne Lücke. Die nachfolgenden Einzelprüfungen belegen jeweils die kritischen Übergänge und Randbedingungen.

---

### 1. §3 Relationslemma (Z. 84–115) — **hält**

**Voraussetzungen und Wohldefiniertheit (Z. 84–88):** Aus $t < N$ und $2t > N$ folgen automatisch $t \ge 2$ und $N \ge 3$ (für $t=1$ wäre $2t=2 \le N$). Da $|D|=p^t>0$, existiert $d^0 \in D$. Ein Wechsel des Normierungsworts $d^0 \mapsto d^1 \in D$ induziert über $f_i \mapsto f_i - f_i(d_i^1)$ einen kanonischen Isomorphismus, der Bijektivität je Komponente und alle Differenzen $f_i(x_i)-f_i(y_i)$ invariant lässt; $V(D)$ ist ein endlichdimensionaler $\mathbb F_p$-Unterraum von $\mathbb F_p^{N(p-1)}$.

**Teil 1 (Z. 91, 95–107) — hält:**
- *Trägergröße $s > t$ (Z. 95):* Für $f \neq 0$ ist $S=\{i: f_i \not\equiv 0\} \neq \emptyset$. Wegen $f_i(d_i^0)=0$ ist jedes $f_i$ ($i \in S$) nichtkonstant. Wäre $s \le t$, liefert die OA-Stärke $t$ zu beliebigem $i \in S$ und $a \in A$ ein Wort $d \in D$ mit $d_i=a$ und $d_j=d_j^0$ für alle $j \in S\setminus\{i\}$; damit $f_i(a)=0$ für alle $a \in A$, Widerspruch.
- *Betrag $0 \le b_i < 1$ (Z. 97):* Da $\zeta=\exp(2\pi i/p)$ Ordnung $p$ hat, ist $\zeta^{f_i(a)}$ für $f_i(a)\in\mathbb F_p$ wohldefiniert. Gleichheit in $|\sum_{a\in A}\zeta^{f_i(a)}| \le p$ tritt genau dann ein, wenn alle $\zeta^{f_i(a)}$ identisch sind, also $f_i$ konstant wäre; für $i \in S$ folgt $0 \le b_i < 1$.
- *Produktidentität (Z. 99–102):* Für jede $t$-Menge $T \subset S$ gilt $|T|=t$ und $1 \le |S\setminus T|=s-t \le N-t < t$ wegen $2t>N$. Auf ganz $D$ gilt $\sum_{i\in T} f_i(d_i) = -\sum_{i\in S\setminus T} f_i(d_i)$ in $\mathbb F_p$, also $\zeta^{\sum_{i\in T} f_i(d_i)} = \overline{\zeta^{\sum_{i\in S\setminus T} f_i(d_i)}}$. Weil $D$ ein OA der Stärke $t$ ist, sind die Koordinaten innerhalb von $T$ und innerhalb von $S\setminus T$ jeweils unabhängig und gleichverteilt auf $A$. Erwartungswertbildung über $d\in D$ und Betragsnahme ergeben exakt $\prod_{i\in T} b_i = \prod_{i\in S\setminus T} b_i$.
- *Ausschluss von $0$ bis $t$ Nullstellen (Z. 103–105):* Sind alle $b_i>0$, liefert der Austausch eines $i\in T$ gegen ein $j\in S\setminus T$ durch Division der beiden positiven Produktgleichungen $b_i/b_j = b_j/b_i$, also $b_i=b_j=b\in(0,1)$ für alle $i,j\in S$ (da $T\neq\emptyset$ und $S\setminus T\neq\emptyset$). Dann wäre $b^t = b^{s-t}$, im Widerspruch zu $t>s-t$ und $0<b<1$. (Randkontrolle zur Schärfe von $2t>N$: Bei $2t=N$, etwa dem linearen $[4,2,3]_3$-MDS-Code $\{(x,y,x+y,x+2y)\}$, erfüllt $f_i(z)=z^2$ die Identität $x^2+y^2+(x+y)^2+(x+2y)^2\equiv 0\pmod 3$ mit $0$ bijektiven Komponenten und konstantem $b_i=1/\sqrt 3$.) Liegen zwischen $1$ und $t$ Nullstellen vor, wählt man $T$ so, dass es alle Nullstellen umfasst: links $0$, rechts ein nichtleeres Produkt positiver Zahlen, Widerspruch. Also sind mindestens $t+1$ der $b_i$ gleich $0$.
- *Primzahlschluss auf Bijektivität (Z. 107):* Mit den Vielfachheiten $m_r=|\{a\in A: f_i(a)=r\}|\in\mathbb Z_{\ge 0}$ ($\sum m_r=p$) bedeutet $b_i=0$ genau $\sum_{r=0}^{p-1} m_r \zeta^r = 0$. Da das Kreisteilungspolynom $\Phi_p(X)=1+X+\dots+X^{p-1}$ über $\mathbb Q$ irreduzibel ist und Grad $p-1$ hat, sind alle $m_r$ gleich, wegen $\sum m_r=p$ also $m_r=1$. Daher ist $f_i$ bijektiv.

**Teil 2 (Z. 92, 109) — hält:** Für $r=N-t\ge 1$, beliebige $r$ paarweise verschiedene Koordinaten $i_1,\dots,i_r$ und beliebige Paare $x_{i_m}\neq y_{i_m}$ in $A$ ist $\Phi: V(D)\to\mathbb F_p^r$, $f\mapsto (f_{i_m}(x_{i_m})-f_{i_m}(y_{i_m}))_{m=1}^r$, $\mathbb F_p$-linear. Ein $f\in\ker(\Phi)\setminus\{0\}$ wäre an mindestens $r$ Koordinaten nicht injektiv, also nicht bijektiv, und hätte höchstens $N-r=t$ bijektive Komponenten, im Widerspruch zu Teil 1. Also ist $\Phi$ injektiv und $\dim V(D)\le r=N-t$.

**Teil 3 und Übertrag (Z. 93, 111–115) — hält:** Bei $\dim V(D)=r$ mit Basis $(f^{(a)})_{a=1}^r$ hat die $r\times N$-Matrix $G$ mit Einträgen $G_{a,i}=f_i^{(a)}(x_i)-f_i^{(a)}(y_i)$ die Eigenschaft, dass für jede $r$-Spaltenauswahl $S$ und jedes $c\in\mathbb F_p^r$ gilt: $c G_S = \Phi_S(\sum_a c_a f^{(a)})$. Injektivität von $\Phi_S$ erzwingt $\det G_S \neq 0$, also sind je $r$ Spalten von $G$ linear unabhängig. Der Zeilenraum von $G$ hat Dimension $r=N-t$, und kein Nichtnull-Codewort $cG$ kann $r$ Nullstellen haben, also Mindestabstand $\ge N-(r-1)=t+1$ (mit Singleton exakt $t+1$): ein linearer $[N,N-t,t+1]_p$-MDS-Code. Der Übertrag in Z. 113 greift korrekt auf Balls linearen MDS-Satz für $N=p+2$ und $2\le N-t\le p$ zurück (für $t=p-2, p\ge 7$ sind $2t=2p-4>p+2$ und $N-t=4\in[2,p]$ erfüllt, also $\dim V(C)\le 3$). Die Abgrenzung zu Primzahlpotenzen in Z. 115 ist zutreffend.

---

### 2. §4 $\dim V(E_i) \le 2$ für $p \ge 7$ (Z. 117–138) — **hält**

**Voraussetzung für §3 (Z. 124):** $E_i$ ist ein Index-1-$OA(p^{p-2}; p-2, p+1, p)$, also $N'=p+1$, $t=p-2$. Die Bedingung $2t>N'$ lautet $2p-4>p+1 \iff p>5$, genau $p\ge 7$ für Primzahlen. Damit liefert §3 Teil 2 sofort $\dim V(E_i)\le (p+1)-(p-2)=3$.

**Segre-Schritt im Relationsraum (Z. 124–132) — hält:**
- Unter der Annahme $\dim V(E_i)=3$ mit Basis $f^{(1)},f^{(2)},f^{(3)}$ (gemeinsam normiert an $d^0\in E_i$) und $v_j(a)=(f_j^{(1)}(a),f_j^{(2)}(a),f_j^{(3)}(a))\in\mathbb F_p^3$ impliziert der Injektivitätsbeweis aus §3 Teil 2/3, dass je drei Differenzvektoren $v_{j_m}(a_m)-v_{j_m}(b_m)$ ($a_m\neq b_m$) aus drei verschiedenen Positionen $j_1,j_2,j_3$ linear unabhängig in $\mathbb F_p^3$ sind. Insbesondere ist jede Differenz $v_j(a)-v_j(b)$ ($a\neq b$) ungleich $0$, und je zwei Differenzen aus verschiedenen Positionen sind nicht proportional.
- Eine beliebige Wahl je einer Differenz pro Position ergibt daher $p+1$ paarweise verschiedene Punkte in $PG(2,p)$, von denen keine drei kollinear sind: ein Oval. Da $p\ge 7$ ungerade ist, liegt es nach Segre (1955, Theorem I) auf einem eindeutig bestimmten nichtsingulären Kegelschnitt $\mathcal C$ (mit genau $p+1$ Punkten).
- Ersetzt man die Differenz in einer einzigen Position $j$ durch eine beliebige andere Differenz $v_j(a')-v_j(b')$ ($a'\neq b'$), bleibt die $(p+1)$-Menge ein Oval (insbesondere ist der neue Punkt verschieden von den übrigen $p$ Punkten), liegt also wieder auf einem nichtsingulären Kegelschnitt $\mathcal C'$. Da $|\mathcal C \cap \mathcal C'| \ge p \ge 7 > 4$ (schon fünf Punkte in allgemeiner Lage legen den Kegelschnitt eindeutig fest), folgt $\mathcal C'=\mathcal C$. Der einzig freie $(p+1)$-te Punkt auf $\mathcal C$ außerhalb der $p$ festgehaltenen Punkte ist der ursprüngliche Punkt für $j$.
- Damit liegen für jedes $j$ alle Differenzen $v_j(a)-v_j(b)$ ($a\neq b$) in einer festen Geraden $\mathbb F_p h_j \setminus \{0\}$. Mit $v_j(d_j^0)=0$ erhält man $v_j(a)=g_j(a)h_j$ mit eindeutig bestimmtem $g_j:A\to\mathbb F_p$; da $v_j(a)-v_j(b)\neq 0$ für $a\neq b$, ist $g_j$ injektiv, also bijektiv.
- Nach koordinatenweiser Umbenennung $\gamma(d)=(g_j(d_j))_{j\neq i}$ liegt $\gamma(E_i)$ im Kern der $3\times(p+1)$-Matrix $H$ mit Spalten $h_j$. Je drei Spalten von $H$ sind linear unabhängig, also $\operatorname{Rang}(H)=3$, $|\ker H|=p^{p-2}=|\gamma(E_i)|$, folglich $\gamma(E_i)=\ker(H)$ (ein linearer $[p+1,p-2,4]_p$-MDS-Code).

**Fourier-Erweiterungsschluss (Z. 134–138) — hält:**
- Der selbständige Beweis für den Primzahlfall (Z. 136) ist vollständig und kommt ohne externe Berufung auf Alderson–Gács (Z. 134) aus: Sei $U=\gamma(E_i)\subseteq\mathbb F_p^{p+1}$ der lineare $[p+1,p-2,4]_p$-Code. Da $C$ Mindestabstand $5>1$ hat, bestimmt jedes $u\in U$ sein Urbild in $C$ eindeutig; dessen $i$-te Koordinate definiert eine Färbung $\varphi:U\to A$.
- Da $U$ linear mit $d(U)=4$ ist (Wörter vom Gewicht $4$ existieren wegen Singleton bzw. linearer Abhängigkeit je $4$ Spalten von $H$), hat jedes Paar auf einer affinen Geraden $u+\mathbb F_p v$ mit $\operatorname{wt}(v)=4$ in $U$ Abstand $4$. Gleiche Farben ergäben in $C$ Abstand $4<5$, also treten alle $p$ Farben auf jeder solchen Geraden je genau einmal auf.
- Für eine feste Farbe und ihren Indikator $F:U\to\{0,1\}$ gilt somit $G_v(u):=\sum_{a\in\mathbb F_p} F(u+av)=1$ für alle $u\in U$ und jedes $v\in U$ mit $\operatorname{wt}(v)=4$. Insbesondere hat $F$ den Mittelwert $\widehat F(0)=1/p$ und ist nicht konstant.
- Für die Fourierkoeffizienten $\widehat G(\lambda)=|U|^{-1}\sum_{u\in U} G(u)\zeta^{-\lambda(u)}$ ($\lambda\in U^*=\operatorname{Hom}_{\mathbb F_p}(U,\mathbb F_p)$) gilt nach Substitution $u'=u+av$:
  $$\widehat{G_v}(\lambda) = \widehat F(\lambda)\sum_{a\in\mathbb F_p}\zeta^{a\lambda(v)} = \begin{cases} p\,\widehat F(\lambda), & \lambda(v)=0, \\ 0, & \lambda(v)\neq 0. \end{cases}$$
  Andererseits ist $G_v\equiv 1$, also $\widehat{G_v}(\lambda)=0$ für jedes $\lambda\neq 0$. Daher folgt $\widehat F(\lambda)=0$ für jedes $\lambda\in U^*\setminus\{0\}$, das auf irgendeinem Gewicht-4-Wort $v\in U$ verschwindet.
- Wären alle nichtkonstanten Fourierkoeffizienten $0$, wäre $F\equiv 1/p$ konstant (Fourierinversion). Also existiert ein $\lambda\in U^*\setminus\{0\}$ mit $\widehat F(\lambda)\neq 0$; dieses verschwindet auf keinem Wort vom Gewicht $4$.
- Die lineare Erweiterung $\widetilde U=\{(u,\lambda(u)):u\in U\}\subseteq\mathbb F_p^{p+2}$ hat Dimension $p-2$ und Mindestgewicht $\ge 5$ (für $\operatorname{wt}(u)=4$ ist $\lambda(u)\neq 0$, für $\operatorname{wt}(u)\ge 5$ trivial), nach Singleton exakt $5$. Ihr lineares Dual $\widetilde U^\perp$ ist ein linearer $[p+2,4,p-1]_p$-MDS-Code, also ein Index-1-$OA(p^4;4,p+2,p)$, ausgeschlossen für jedes ungerade $p\ge 7$ durch Satz K (und ebenso durch Ball 2012 oder bereits Segre 1955 in $PG(3,p)$). Widerspruch zur Annahme $\dim V(E_i)=3$.

*Kleine sprachliche Randnotiz (keine Lücke):* In Z. 136 formuliert der Text gerafft, „die linke Seite“ werde „durch den Faktor $p$ multipliziert“; gemeint ist exakt die oben ausgeschriebene Beziehung $\widehat{G_v}(\lambda) = p\,\widehat F(\lambda)$ bei $\lambda(v)=0$.

---

### 3. §5 Maximalgrad 2 im Graphen der gruppenaffinen Hüllen (Z. 140–160) — **hält**

- **Konstruktion von $r_a, r_b, r_c \in V(E_i)$ (Z. 144):** Haben drei verschiedene Nachbarn $a,b,c$ von $i$ gruppenaffine Hüllen $L_{ia},L_{ib},L_{ic}$, so definiert jedes $L_{ij}$ ($j\in\{a,b,c\}$) nach §1 (Z. 27) durch Bijektionen $\phi_k^{(j)}:A\to\mathbb F_p$ ($k\in I\setminus\{i,j\}$) exakt die Menge $\sum_{k\neq i,j} \phi_k^{(j)}(w_k)=0$. Setzt man $r_{j,j}\equiv 0$ und $r_{j,k}(x)=\phi_k^{(j)}(x)-\phi_k^{(j)}(d_k^0)$ für $k\neq i,j$, so ist $r_j$ an $d^0\in E_i$ auf $0$ normiert. Entscheidend ist: Weil $d^0\in E_i$ nach Punktierung in $j$ in $F_{ij}\subseteq L_{ij}$ liegt, ist die konstante Summe $\sum_{k\neq i,j}\phi_k^{(j)}(d_k^0)=0$. Daher gilt für **jedes** Wort $w\in A^{I\setminus\{i\}}$ (nicht nur für $w\in E_i$):
  $$w \in L_{ij}^{\mathrm{cyl}} \iff \sum_{k\in I\setminus\{i\}} r_{j,k}(w_k) = 0.$$
  Insbesondere liegt $r_j$ in $V(E_i)$, und jede Komponente $r_{j,k}$ ($k\neq j$) ist als verschobene Bijektion wieder bijektiv.
- **Lineare Abhängigkeit auf ganz $A^{I\setminus\{i\}}$ (Z. 146):** Die Träger $\operatorname{supp}(r_j)=(I\setminus\{i\})\setminus\{j\}$ sind für paarweise verschiedene $a,b,c$ paarweise verschieden; insbesondere sind $r_a,r_b$ linear unabhängig in $V(E_i)$. Wegen $\dim V(E_i)\le 2$ (§4) gilt $r_c=\alpha r_a+\beta r_b$ in $V(E_i)$, also komponenten- und punktweise auf ganz $A$. Durch Summieren folgt für **alle** $w\in A^{I\setminus\{i\}}$, dass aus $\sum_k r_{a,k}(w_k)=0$ und $\sum_k r_{b,k}(w_k)=0$ automatisch $\sum_k r_{c,k}(w_k)=0$ folgt. Also ist $L_{ia}^{\mathrm{cyl}}\cap L_{ib}^{\mathrm{cyl}}\cap L_{ic}^{\mathrm{cyl}} = L_{ia}^{\mathrm{cyl}}\cap L_{ib}^{\mathrm{cyl}}$.
- **Schnittzählung (Z. 148):** In $A^{I\setminus\{i\}}$ (Länge $p+1$) lassen sich die $p-1$ Symbole auf $I\setminus\{i,a,b\}$ frei wählen ($p^{p-1}$ Möglichkeiten). Die Gleichung von $r_a$ enthält $w_a$ nicht ($r_{a,a}\equiv 0$) und hängt bijektiv von $w_b$ ab, bestimmt also $w_b$ eindeutig; symmetrisch bestimmt $r_b$ das Symbol $w_a$ eindeutig, unabhängig von $w_b$. Damit hat der Dreifachschnitt genau $p^{p-1}$ Wörter. Nach §2.1 ist der Dreifachschnitt jedoch exakt $E_i$ mit $p^{p-2}$ Wörtern — Widerspruch.
- **Gradsumme und Tabelle (Z. 150–160):** Aus $\Delta(\Gamma)\le 2$ auf $p+2$ Ecken folgt $|E(\Gamma)|\le p+2$, also mindestens $\binom{p+2}{2}-(p+2)=(p+2)(p-1)/2$ nicht gruppenaffine Hüllen. Alle fünf Tabellenzeilen ($p=7,11,13,17,19$: $36/9/27$, $78/13/65$, $105/15/90$, $171/19/152$, $210/21/189$) stimmen exakt.

---

### 4. §2.1 Dreifach-Stern (Stichprobe, Z. 31–48) — **hält**

Die vollständige Fallunterscheidung nach $d(w,E_i)$ für $w\in A^{I\setminus\{i\}}$ (ungerade $q\ge 5$) trägt direkt:
- $d(w,E_i)=0$: $w^{(j)}\in F_{ij}\subseteq L_{ij}$ für alle $j$, also in allen $q+1$ Hüllen.
- $d(w,E_i)=1$: Eindeutiges nächstes Codewort $e\in E_i$ (Abstand $4$) mit Abweichungsstelle $j$; $w^{(j)}=e^{(j)}\in F_{ij}$, während für $k\neq j$ gilt $d(w^{(k)},e^{(k)})=1$ und $d(w^{(k)},(e')^{(k)})\ge 2$ für alle $e'\neq e$ (denn $d(w^{(k)},(e')^{(k)})=0$ hieße $d(w,e')\le 1$, also $d(e,e')\le 2<4$). Somit liegt $w$ in genau einer Hülle.
- $d(w,E_i)\ge 2$: Kein $w^{(j)}$ liegt in $F_{ij}$ (sonst $d(w,E_i)\le 1$). Genau dann ist $d(w^{(j)},F_{ij})=1$, wenn es ein $e\in E_i$ mit $d(w,e)=2$ und $j\in D_w(e)$ gibt. Nach Lemma T (dessen Momentenrechnung in Z. 47 — $|Y|=|E|q^2(q-1)$, $\sum m = |E|\binom{q+1}{2}(q-1)^2$, $\sum m(m-1) = 6|E|\binom{q+1}{4}(q-1)$, $\mathbb E[u(u-2)]=0$ und die Herleitung von T1 — vollständig nachgerechnet wurde und exakt stimmt) bleiben für ungerades $q$ genau $u(w)\in\{0,2\}$ Positionen ungepaart; genau diese liefern $d(w^{(j)},F_{ij})\ge 2$, also $w\in L_{ij}^{\mathrm{cyl}}$.
- Folglich liegen genau die Wörter aus $E_i$ in drei (oder mehr) verschiedenen Hüllen $L_{ij}^{\mathrm{cyl}},L_{ik}^{\mathrm{cyl}},L_{i\ell}^{\mathrm{cyl}}$, also $E_i=L_{ij}^{\mathrm{cyl}}\cap L_{ik}^{\mathrm{cyl}}\cap L_{i\ell}^{\mathrm{cyl}}$. Auch die Indikatorformel auf vollständigen Wörtern (Z. 45) stimmt.

---

### Prüfer (`scripts/fernziel/mds_obere_kante_dot/`) — **hält**

- `sha256sum -c scripts/fernziel/mds_obere_kante_dot/SHA256SUMS`: 6/6 `OK`.
- `PYTHONSAFEPATH=1 sh scripts/fernziel/mds_obere_kante_dot/run.sh`: Exit-Code `0`, `Referenzvergleich: identisch` gegen `ref/referenz.txt`.
- Stichprobe des Codes (`src/check.py`): In `relations()` (Z. 41–58) ist der vorzeitige Abbruch von `rref_kernel` bei `rankmax = d - expected` sauber abgesichert, weil anschließend alle gefundenen Basisvektoren an **allen** Codewörtern von `C` geprüft werden (obere und untere Schranke an die Kerndimension stimmen überein). Alle Kontrollwerte (Syndrome $p=5,7,11,13$, Kegelschnitt-Ersetzung, `[8,5,4]_7` inkl. nichtaffiner Umbenennung, Fünfeck-Code über $\mathbb F_{11}$, Erweiterungsfunktionale, zyklische Packungen und Gegenproben) passen zu den Angaben in §7.

---

## Teil 2 – Was sich ergibt

Höchstens drei vermutete bzw. weiterführende Punkte, die sich unmittelbar aus den geprüften Schlüssen ergeben (nicht voll ausgearbeitet, Belegart: Skizze/Vermutung):

1. **Grad-2-Starrheit durch Rédeis Richtungssatz und Fourier-Reduktion auf $L_{ia}\cap L_{ib}$ (möglicher Hebel zu $\Delta(\Gamma)\le 1$):**
   Bereits wenn eine Ecke $i$ in $\Gamma$ Grad $2$ hat (zwei gruppenaffine Hüllen $L_{ia},L_{ib}$), zwingt §3 Teil 1 jede Linearkombination $r_a-\lambda r_b\in V(E_i)\setminus\{0\}$ ($\lambda\in\mathbb F_p^\times$) zu höchstens $2$ nichtbijektiven Komponenten — alle unter den $p-1$ gemeinsamen Koordinaten $K=I\setminus\{i,a,b\}$. Für die Übergangspermutation $\pi_k := r_{a,k}\circ r_{b,k}^{-1}$ auf $\mathbb F_p$ sind die „schlechten“ $\lambda$ genau die Richtungen $D(\pi_k)\subseteq\mathbb F_p^\times$ des Graphen von $\pi_k$ in $AG(2,p)$, also $\sum_{k\in K}|D(\pi_k)|\le 2(p-1)$. Nach Rédeis Richtungssatz ($|D(\pi_k)|=1$ für affine $\pi_k$, sonst $\ge (p+3)/2$) folgt für $p\ge 7$ sofort, dass **höchstens eine** Koordinate $k_0\in K$ eine nichtaffine Übergangskarte haben kann (bei $m\ge 2$ wäre die Summe mindestens $2\cdot\frac{p+3}{2}+(p-3)=2p>2(p-1)$).
   Im Fall $m=0$ (alle $p-1$ Übergänge linear, $r_{a,k}=c_k r_{b,k}$) ist $W=L_{ia}^{\mathrm{cyl}}\cap L_{ib}^{\mathrm{cyl}}$ ein $(p-1)$-dimensionaler linearer Raum, der $E_i$ in Kodimension $1$ enthält. Wendet man den Fourier-Schluss aus §4 auf $\mathbf 1_{E_i}:W\to\{0,1\}$ entlang aller Richtungen in $W$ vom Gewicht $\le 3$ an, erzwingt Segre vermutlich (für $p=7$ stichprobenartig nachgerechnet: exakt $4$ projektive Frequenzen), dass die $p-1$ Steigungen $c_k$ in $(p-1)/2$ gleiche Paare einer Nebenklasse von $(\mathbb F_p^\times)^2$ zerfallen und der Fourierträger von $\mathbf 1_{E_i}$ von $(p-1)!$ (§6) auf höchstens $2^{(p-3)/2}$ projektive Richtungen schrumpft. Vermutung: Kopplung dieses stark eingeschränkten Spektrums mit der fehlenden Koordinate $i$ (und Behandlung von $m=1$) könnte den Maximalgrad weiter auf $\Delta(\Gamma)\le 1$ drücken.

2. **Ungenutzte globale Bindung $\dim V(C)\le 3$ gegenüber lokalem $\Delta(\Gamma)\le 2$:**
   §5 nutzt nur das lokale $\dim V(E_i)\le 2$ an einzelnen Ecken und gewinnt daraus $|E(\Gamma)|\le p+2$. Gleichzeitig liefert §3 (Z. 113) global $\dim V(C)\le 3$, und jede Kante $e\in E(\Gamma)$ ergibt eine Relation $R_e\in V(C)$ mit Träger $I\setminus e$. Je vier Kanten von $\Gamma$ sind daher in $V(C)$ linear abhängig, sodass der Schnitt dreier Hüllenzylinder bereits im vierten enthalten sein muss (etwa bei $K_3+K_2$, $P_4$, $C_4$ oder vier disjunkten Kanten). Es lohnt zu prüfen, ob sich aus dieser globalen Inklusion zusammen mit dem Mindestabstand $5$ (oder der Vier-Spalten-Struktur) eine drastisch kleinere globale Kantenschranke als $p+2$ (bis hin zu $|E(\Gamma)|\le 3$) gewinnen lässt.

3. **Genaue Reichweite von §3 (beliebiger Index $\lambda$ nach oben, echte Schranke bei Primzahlpotenzen):**
   - *Ohne Index 1:* §3 (alle drei Teile) verwendet nirgends Index $1$, sondern nur die Gleichverteilung aller $t$-Tupel; das Relationslemma gilt unverändert für jedes $OA(\lambda p^t; t, N, p)$ mit $2t>N$ und beliebigem Index $\lambda\ge 1$. Erst der Gleichheits- und Erweiterungsschritt in §4 benötigt Index $1$ (bzw. $|E_i|=p^{p-2}$ und Abstand $5$).
   - *Primzahlpotenzen $q=p^e$ ($e\ge 2$):* Die Bemerkung in Z. 115 verschärft sich: Selbst wenn man den Bildbereich von $V(D)$ von $\mathbb F_p$ auf $\mathbb F_q$ erweitert, scheitert §3 Teil 1/2 bereits am linearen $[q+1,q-2,4]_q$-MDS-Code. Kombiniert man zwei duale Gewicht-$(q-1)$-Wörter $h^{(1)},h^{(2)}$ (Nullstellen $\{1,2\}$ bzw. $\{2,3\}$) per $f_j(x)=\operatorname{Tr}_{\mathbb F_q/\mathbb F_p}(h_j^{(1)}x)+\alpha\operatorname{Tr}_{\mathbb F_q/\mathbb F_p}(h_j^{(2)}x)$ ($\alpha\notin\mathbb F_p$), entstehen mindestens $3=N-t$ nichtbijektive Komponenten und $\dim_{\mathbb F_q}V_{\mathbb F_q}(D)\ge e(N-t)$. Ein Primzahlpotenz-Analogon müsste daher die Relationenklasse stärker einschränken (z. B. $\mathbb F_q$-kompatibel) oder ganz ohne das Relationslemma auskommen.
