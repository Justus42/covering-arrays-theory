Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: Satz D für Halbkörperebenen?

25.12.2026 · STAERKE5-HALBKOERPER-D · Opus (Claude Code, Cloud-Sitzung) · Basis `main @ cb6b561` (nach Merge #761) · Handbeweise **nicht gegengelesen (C)**; Rechnungen mit Befehl in §5.

Grundlage: [Satz D](STAERKE5_DESARGUES_OPUS.md) (Quantoren §1, Satz D §2, D2 (d)); [THEOREMS](../THEOREMS.md) Nr. 364 (Satz L), 368, 369, 373, 376 (Satz PL, Satz A), 378 (Satz C, Folgerung S), 380 (Satz W_D), 381 (Nukleusformel), 382, 383, 384, 385, 388, 391, 395; [Bruchstellen B1–B4 (Neon)](STAERKE5_R_HALBKOERPER_NEON.md); [Büschel](STAERKE5_BUESCHEL_OPUS.md) (Satz T (a) in Koordinaten, Befunde 25/27/49/81); [(R), (PN)](STAERKE5_R_PN_OPUS.md) (Satz 6′, Befund D81); [Schicht](STAERKE5_SCHICHT_FABLE.md) (Satz E, Satz H).
Code: [`scripts/fernziel/staerke5_halbkoerper_d/`](../../scripts/fernziel/staerke5_halbkoerper_d/), [Ausgabe](../../scripts/fernziel/staerke5_halbkoerper_d/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_halbkoerper_d/SHA256SUMS).

Bezeichnungen wie in Satz D: $C$ ein $(q+2,q^5,q-2)_q$-Code, $q$ ungerade, $Z$ ein Dreierschnitt, $\Pi(Z)$ die Ebene, $(\Pi(Z),V,\{a,b\})$ die Lage, „Bogen der Form“ = ein Punkt auf jeder der $q-1$ sichtbaren Geraden durch $V$, mit $V$ ein $q$-Bogen. $K$ ist ein kommutativer Halbkörper mit Eins der Ordnung $q=p^n$, $N_m$ sein mittlerer Nukleus, $\Pi(K)$ die Ebene mit Geraden $y=x\circ m+t$, $x=c$, $\ell_\infty$. In $\Pi(K)$ (nicht desarguessch) ist $(\infty)$ der einzige Translationspunkt und $\ell_\infty$ die einzige Translationsgerade.

## Teil 1 · Ergebnis und Urteil

**Urteil in vier Sätzen.**
(1) **Die Lage ist nicht wählbar.** Zu $Z$ gehört genau eine Lage. $V$ ist genau dann Translationspunkt von $\Pi(Z)$, wenn $Z$ nach Umbenennung additiv ist (Lemma Λ). Der Code erzwingt an seiner Lage nur die Lokalform. Dass er $V=(\infty)$ erzwingt, ist offen; für `tw27` folgt es aus Nr. 368/369 (Schichten nur an Typ I).
(2) **Am Translationspunkt gibt es ein Gegenstück zu Satz D, aber nur bedingt.** Unter Satz W ist die Zahl der quadratischen ergänzbaren Bogenbahnen dort $\delta\le|N_m|-1$ (statt $2(q-1)$ in $PG(2,q)$), und je Tripel liegt höchstens **ein** solcher Bogen (statt zwei). Der Widerspruch zu „drei Bögen je Tripel“ folgt, sobald es in der Lage keine **exotischen** Bögen gibt (nicht ergänzbare $q$-Bögen oder nicht quadratische Parabeln). Ohne diese Annahme verlangt der Code mindestens $3(q-1)-\delta$ exotische Elationsbahnen (Satz DH).
(3) **Segre leistet in $PG(2,q)$ drei Dinge, im Halbkörper ist nur das dritte da:** $q$-Bogen ⊂ Oval (fehlt: (E_V)), Oval quadratisch (fehlt: (H_V), Teil von (S)), Zählung (vorhanden: Satz A, Nr. 381, Satz W wo bewiesen). Unbedingt gilt der Widerspruch nur in bekannten Fällen: desarguessch (Satz D) und Ordnung 27 (Nr. 369). Für $n\le p$ und $q=81$ fällt nur Satz W als Voraussetzung weg.
(4) **Für $q=11,13$ trägt der Weg nichts.** Ebenen von Primordnung mit Translationspunkt sind desarguessch; die Lücke ist genau die Annahme von Satz D.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Lemma Λ.** $V$ ist Translationspunkt von $\Pi(Z)$ $\iff$ eine Gruppe der Ordnung $q^2$ aus spaltenweisen Symbolpermutationen erhält $Z$ und wirkt regulär auf den $q^2$ Zeilen. Für $\Pi(Z)\cong\Pi(K)$ nicht desarguessch: $V=(\infty)$ $\iff$ $Z$ additiv; Typ I $\iff$ die Scherungsrichtung der affinen Ebene $A(Z)$ ist eine Bruck-Zusatzklasse. | Handbeweis (C), elementar mit Bruck (S0) | $q\ge5$ ungerade |
| **Folgerung Λ1.** Ist $C$ $\mathbb F_p$-linear (additiv), so ist jedes $V(Z)$ Translationspunkt von $\Pi(Z)$. | C | wie oben |
| **Lagentypen.** In $\Pi(K)$ gibt es $(q^2+q+1)\binom{q+1}2$ Lagen in sechs Typen; Satz PL wirkt an beiden Fahnen nur bei $V=(\infty)$ (Typ I, II), an einer bei Typ III, sonst nicht. Typ I ist eine Bahn aus $q$ Lagen. | C; Zählung für $q=27$ an Nr. 368 (286 146 Lagen, 27 mit Schicht) | $K$ kein Körper |
| **Satz DH (quantitativ).** Ist $V(Z)$ Translationspunkt und gilt (W_V), so hat die Lage mindestens $3(q-1)-\delta$ Elationsbahnen exotischer Bögen der Form (je $q^2$ Bögen). $\delta=2(q-1)$ (desarguessch), $\delta=\lvert N_m\rvert-1$ (kommutative Halbkörperebene, Typ I), sonst $\delta=0$. | C auf Satz L (B), Satz PL, Satz A (B), Nr. 381 (B), Lemma A (Neon, C) | $q\ge5$ ungerade |
| **Folgerung DH (Widerspruchsform).** (W_V) ∧ (H_V) ∧ (E_V) an der Lage eines $Z$ mit Translationspunkt $V$ ⇒ kein solcher Code. Dann liegt jedes nicht kollineare τ in höchstens einem Bogen der Form (Typ I) bzw. keinem (Typ II); verlangt sind drei. | C | wie oben |
| **Lemma E.** Zwei verschiedene DO-Bögen $y=(x\star A)\star x+x\star m+t$ ($A\in N_m^*$) teilen höchstens zwei sichtbare Punkte; je Tripel höchstens einer, je Paar genau $\lvert N_m\rvert-1$. | Handbeweis (C), elementar; Rechnung A | jeder kommutative Halbkörper ungerader Ordnung |
| **Rechnung A.** DO-Sektor an Typ I: $PG(2,27)$, `tw27`, Dickson 81, $PG(2,125)$, Albert 125, 243, 343: $n_2^{DO}=\lvert N_m\rvert-1$ je Paar (26, 2, 8, 124, 4, 2, 6), höchstens ein DO-Bogen je τ; verlangt $3(q-1)$. | Rechnung, ein Programm; Paare und Tripel als Stichprobe | genannte Ebenen |
| **Rechnung B.** Unter $h_\mu:(x,y)\mapsto(\mu x,\mu^{p^k+1}y)$, $\mu\in C_d$, invariante Bögen der Form in Albert-Ebenen an Typ I: nur die $\lvert N_m\rvert-1$ DO-Bögen, kein vollständiger, keiner über $b$ ergänzbar (Albert 125: $C_{31}$; 243: $C_{121}$, $C_{22}$; 343: $C_{171}$ bis $C_{18}$; 1331: $C_{133}$; `tw27`: $C_{13}$, $C_2$). | Rechnung, vollständig je Gruppe; Kontrollen $PG(2,q)$; Gegenprobe zweites Verfahren | genannte Gruppen |
| Unbedingte Fälle des Widerspruchs | desarguessch: Satz D; `tw27`: Nr. 369 (B-r). Beide **bekannt** | — |
| Dickson 81, Albert 125, 343, 1331 (W bewiesen): offen sind (H_V), (E_V) an Typ I/II und (L_T) für $V\neq(\infty)$ | **offen** | — |
| $q=11,13$ | Weg trägt nichts; Lücke = Desargues-Annahme von Satz D | — |

Kein neuer Ausschluss für irgendein $q$, keine Aussage über einen Tabellenwert. Nichts davon ist eingetragen.

### 1. Die Lage (Frage 1)

**1.1 Keine Wahl.** Nach Satz D §1 gehört zu $Z$ genau eine Lage: $V$ ist der Punkt, durch den die $q-1$ sichtbaren Geraden gehen, $a,b$ sind die Bruck-Zusatzklassen. Die Kette braucht eine Lage, aber es ist **die** Lage von $Z$. „Π(Z) ist Halbkörperebene“ ist eine Aussage über den Isomorphietyp der Ebene, nicht über die Stellung von $V$. Andere Dreierschnitte liefern andere Ebenen, und keine bekannte Aussage verbindet $\Pi(Z)$ und $\Pi(Z')$. Eine Lage „wählen“ kann man nur, indem man einen anderen Dreierschnitt nimmt, und dann ist offen, ob dessen Ebene noch eine Halbkörperebene ist.

**1.2 Lemma Λ (wann $V$ Translationspunkt ist).** Sei $A(Z)$ die affine Ergänzung (S0) und $\sigma$ ihr projektiver Abschluss mit Ferngerade $\ell$. Dann ist $\Pi(Z)=\sigma^*$ und $V=\ell^*$.

(a) $V$ ist Translationspunkt von $\Pi(Z)$ $\iff$ $\ell$ ist Translationsgerade von $\sigma$ $\iff$ $A(Z)$ ist Translationsebene.
(b) $A(Z)$ ist Translationsebene $\iff$ es gibt eine Gruppe $G$ der Ordnung $q^2$ von Automorphismen des Netzes $Z$, die jede Parallelklasse (Spalte) festlässt und auf den $q^2$ Punkten (Zeilen) regulär wirkt. In Codesprache: $G$ besteht aus spaltenweisen Symbolpermutationen, bildet $Z$ auf sich ab und wirkt regulär auf den Zeilen („$Z$ additiv nach Umbenennung“).

*Beweis.* (a) Dualität. (b) „⇒“: Die Translationen von $A(Z)$ lassen alle Parallelklassen fest. „⇐“: Jedes $g\in G$ bildet die Zusatzlinien von $A(Z)$ auf Zusatzlinien einer Ergänzung von $g(Z)=Z$ ab; nach Bruck (S0) ist die Ergänzung eindeutig, also ist $g$ eine Kollineation von $A(Z)$ und permutiert $\{a,b\}$. $\lvert G\rvert=q^2$ ist ungerade, also bleiben $a$ und $b$ fest. $g\neq1$ lässt alle $q+1$ Parallelklassen fest und hat keinen Fixpunkt (regulär), ist also eine Translation. $\lvert G\rvert=q^2$ gibt die volle Translationsgruppe. $\square$

Das ist Satz D, D2 (d), mit Beweis in beiden Richtungen.

**Folgerung Λ1.** Ist $C$ additiv ($\mathbb F_p$-linear), so ist jeder Dreierschnitt eine Nebenklasse des Teilcodes $C_0$ der Wörter mit Nullen an den drei Fixstellen, $\lvert C_0\rvert=q^2$, und $C_0$ wirkt durch Verschieben regulär. Also ist jedes $V(Z)$ Translationspunkt. Für additive Codes ist die Lage also immer vom Typ I oder II, falls $\Pi(Z)$ eine Halbkörperebene ist.

**Folgerung Λ2 (Typ I).** Sei $\Pi(Z)\cong\Pi(K)$ nicht desarguessch und $V=(\infty)$. Dann ist $\sigma\cong\Pi(K)$ (selbstdual, Neon §1), ihre Scherungsrichtung $S$ (der Punkt $\ell_\infty(\Pi)^*$ auf $\ell$) ist eindeutig. Typ I ($\ell_\infty\in\{a,b\}$) heißt: $S$ ist eine der beiden Zusatzklassen. Typ II: $S$ ist eine sichtbare Spalte.

**1.3 Lagentypen in $\Pi(K)$, $K$ kein Körper.** Die Kollineationsgruppe lässt $(\infty)$ und $\ell_\infty$ fest; die Translationen $(x,y)\mapsto(x+u,y+v)$ und $E_{(\infty)}$ wirken transitiv auf den Senkrechten bzw. affinen Punkten.

| Typ | $V$ | $\{a,b\}$ | Anzahl | Satz PL an $(V,a)$ / $(V,b)$ | $E_V$ |
|---|---|---|---|---|---|
| I | $(\infty)$ | $[x=c]$, $\ell_\infty$ | $q$ | ja / ja | $q^2$ |
| II | $(\infty)$ | $[x=c_1]$, $[x=c_2]$ | $\binom q2$ | ja / ja | $q^2$ |
| III | $(m_0)\neq(\infty)$ | affine Gerade, $\ell_\infty$ | $q^2$ | nein / ja (primal) | $q$ |
| IV | $(m_0)\neq(\infty)$ | zwei affine Geraden | $q\binom q2$ | nein / nein | $q$ |
| V | affin | Senkrechte, nicht senkrechte | $q^3$ | nein / nein | 1 |
| VI | affin | zwei nicht senkrechte | $q^2\binom q2$ | nein / nein | 1 |

Summe $(q^2+q+1)\binom{q+1}2$; für $q=27$ sind das $286\,146$ Lagen, davon 27 vom Typ I, genau die 27 Lagen mit Schicht in `tw27` (Nr. 368). Die Spalte $E_V$ gibt die Ordnung der Elationsgruppe mit Zentrum $V$ (Lenz–Barlotti V.1, aus dem Gedächtnis; für Typ I/II folgt $q^2$ aus der Translationseigenschaft).

**1.4 Was der Code an der Lage erzwingt.** Nur die Lokalform (Nr. 364, Satz L): drei Familien zu je $q-1$ Schichten, also mindestens $3q^2(q-1)$ Bögen der Form, jedes nicht kollineare τ in mindestens drei, Bögen verschiedener Familien mit höchstens drei gemeinsamen sichtbaren Punkten. Nichts davon bezieht sich auf Translationspunkte. Damit der Halbkörper-Weg greift, braucht man eine dieser Aussagen:

- **(L_T)** In einer nicht desarguesschen kommutativen Halbkörperebene trägt keine Lage mit $V\neq(\infty)$ eine Lokalform (schwächer: hat weniger als $3q^2(q-1)$ Bögen der Form). Dann erzwingt der Code $V=(\infty)$, also Typ I oder II, und Satz DH ist anwendbar.
- Oder eine Code-Eigenschaft, die $Z$ additiv macht (Lemma Λ), etwa Additivität des Codes (Folgerung Λ1).

Stand zu (L_T): **`tw27` vollständig** (Nr. 368: Schichten nur an den 27 Lagen vom Typ I; Nr. 369: dort zwei Schichten, keine Familie). Sonst nichts. Rechnung B (§3.3) gibt für Typ III und Typ V nur Stichproben unter einer Gruppe; Typ III ist dabei auch in $PG(2,q)$ leer, die Stichprobe sagt dort also nichts.

**Antwort auf Frage 1.** Nein. Die Lage ist durch $Z$ bestimmt; $V$ ist genau dann der Translationspunkt, wenn $Z$ additiv ist. Der Code erzwingt an der Lage die Lokalform und sonst nichts Bekanntes. Erzwungen ist $V=(\infty)$ nur, wenn man (L_T) für die betreffende Ebene hat; das ist für `tw27` gerechnet und sonst offen.

### 2. Satz DH am Translationspunkt (Frage 2)

**2.1 Bahnzählung.** Sei $V$ Translationspunkt von $\Pi$, $E_V$ die Elationsgruppe ($\lvert E_V\rvert=q^2$), $(V,\{a,b\})$ eine Lage.

**Lemma Z0.** (a) Jeder Bogen der Form $B$ ist genau eins von: über $a$ ergänzbar (Ergänzungspunkt auf $a$, das Oval berührt $b$ in $V$: Parabel der Fahne $(V,b)$), über $b$ ergänzbar (Parabel der Fahne $(V,a)$), vollständig. (b) $E_V$ erhält die Lage und die Art, und jede Bahn hat $q^2$ Bögen. (c) Mit $\nu_b,\nu_a,\nu_0$ für die Zahl der Bahnen der drei Arten hat die Lage $q^2(\nu_a+\nu_b+\nu_0)$ Bögen der Form. (d) Liegt die Lage eines Dreierschnitts vor, so gilt $\nu_a+\nu_b+\nu_0\ge3(q-1)$.

*Beweis.* (a) Ein Ergänzungspunkt $R$ liegt nicht auf einer sichtbaren Geraden (dort lägen $V$, ein Bogenpunkt und $R$), also auf $a$ oder $b$. Zwei Ergänzungen $R_a,R_b$ gibt es nicht: $R_b$ liegt auf der Tangente $b$ des Ovals $O=B\cup\{V,R_a\}$, nach Qvist auf genau zwei Tangenten von $O$ und auf $(q-1)/2\ge2$ Sekanten, von denen höchstens eine durch $R_a$ geht; eine andere ist eine Sekante von $B\cup\{V\}$ durch $R_b$. (b) Elationen mit Zentrum $V$ lassen jede Gerade durch $V$ fest. Fixiert $\gamma\in E_V$ einen Bogen, so fixiert es jeden seiner Punkte (einer je sichtbarer Gerade); zwei davon liegen auf verschiedenen Geraden durch $V$, also nicht beide auf der Achse von $\gamma$: $\gamma=1$. (c) aus (b). (d) Satz L: drei Familien zu $q^2(q-1)$ Bögen, paarweise verschieden (Bögen verschiedener Familien teilen höchstens drei sichtbare Punkte, $q-1\ge4$). Also $q^2(\nu_a+\nu_b+\nu_0)\ge3q^2(q-1)$. $\square$

$\nu_b$ ist die Büschelzahl $\lvert T\rvert$ an der Fahne $(V,b)$ (Büschel §1: jede Elationsbahn von Parabeln hat genau ein Element im normierten Büschel). (d) braucht weder Satz E noch die Netzeigenschaft der Bahnen, nur die Zahl der Bögen.

**2.2 Der quadratische Teil.** Zerlege $\nu_x=\nu_x^{DO}+\nu_x^{nq}$ ($x=a,b$) nach „quadratisch plus affin in den Koordinaten von Satz PL zur Fahne“ und „nicht quadratisch“. Voraussetzung:

- **(W_V)** Satz W gilt für jede planare DO-Funktion $Q$ auf $(\mathbb F_p^n,+)$, die quadratischer Teil einer Parabel an $(V,a)$ oder $(V,b)$ ist. Hinreichend: **(W_q)** Satz W für alle planaren DO-Funktionen der Ordnung $q$.

**Lemma A\*.** Unter (W_V) ist $\nu_a^{DO}+\nu_b^{DO}=\delta$ mit

| $\Pi$ | Lage | $\delta$ |
|---|---|---|
| desarguessch | jede | $2(q-1)$ |
| $\sigma=\Pi^*$ Halbkörperebene eines (bis auf Isotopie) kommutativen Halbkörpers $K$, nicht desarguessch | Typ I (Scherungsrichtung verborgen) | $\lvert N_m(K)\rvert-1$ |
| sonst (Typ II; duale Translationsebene ohne Scherungspunkt; nicht kommutativer Halbkörper) | — | 0 |

*Beweis.* Satz A (a) (Nr. 376, unter Satz W): $T_{DO}\neq\emptyset$ an $P=x^*$ ⇒ die Spreizmenge an $P$ ist additiv, also $P$ Scherungspunkt, und sie ist Spreizmenge eines kommutativen Präsemikörpers. Ein nicht desarguessches $\sigma$ hat höchstens einen Scherungspunkt auf der Translationsgeraden (zwei geben eine Moufang-Ebene; Neon, Lemma A, mit Artin–Zorn). Am Scherungspunkt ist $\lvert T_{DO}\rvert=\lvert A\rvert-1$ (Satz A (c)) und $A=L(N_m)$ (Nr. 381). Desarguessch: $\lvert A\rvert=q$ an jedem Punkt. $\square$

**2.3 Satz DH.** *Sei $q\ge5$ ungerade, $C$ ein $(q+2,q^5,q-2)_q$-Code und $Z$ ein Dreierschnitt, dessen Punkt $V$ Translationspunkt von $\Pi(Z)$ ist (gleichwertig: $Z$ additiv, Lemma Λ). Es gelte (W_V). Dann gilt in der Lage von $Z$*
$$\nu_a^{nq}+\nu_b^{nq}+\nu_0\;\ge\;3(q-1)-\delta ,$$
*die Lage enthält also mindestens $q^2\,(3(q-1)-\delta)$ exotische Bögen der Form: vollständige $q$-Bögen durch $V$ oder Bögen nicht quadratischer Parabeln. Für $\Pi(Z)\cong\Pi(K)$ nicht desarguessch ist $3(q-1)-\delta\ge3(q-1)-(\sqrt q-1)$.*

*Beweis.* Lemma Z0 (d) und Lemma A\*; $\lvert N_m\rvert\le\sqrt q$, weil $N_m$ echter Teilkörper ist. $\square$

**Folgerung DH (Widerspruchsform).** Gelten an der Lage eines solchen $Z$ zusätzlich

- **(H_V)** jede Parabel an $(V,a)$ und $(V,b)$ ist in den Koordinaten von Satz PL quadratisch plus affin, und
- **(E_V)** kein Bogen der Form der Lage ist vollständig (Satz 6′: alle Elationsschichten an $V$ regulär),

so existiert $C$ nicht. Denn $3(q-1)-\delta\ge q-1>0$ in jedem Fall.

**Pigeonhole-Fassung.** Gilt nur (E_V), so trägt eine der beiden Fahnen mehr als $q-1$ Parabelbahnen: die Büschelschranke $\lvert T\rvert\le q-1$ (Satz T, gleichwertig (PN) am Translationspunkt) scheitert dort. Das ist die Reduktion (E) ∧ (PN) ⇒ (D3) aus Nr. 373, eingeschränkt auf eine Lage. Satz DH sagt zusätzlich, wie viele der Bahnen nicht quadratisch sein müssen.

**2.4 Das Tripelargument wie in Satz D.** Unter (W_V), (H_V), (E_V) ist jeder Bogen der Form an Typ I ein DO-Bogen der Scherungsfahne, in Koordinaten von $\Pi(K)$ (mit dem Kaplansky-Isotop $\star$, Eins $1$):
$$g_{A,m,t}(x)=(x\star A)\star x+x\star m+t,\qquad A\in N_m^*,\ m,t\in K .$$
(Die Bahn von $g_{A,0,0}$ unter $E_V$ ist $\{g_{A,m,t}\}$; Satz A mit Nr. 381 sagt, dass es keine weiteren gibt; Neon Satz 2.)

**Lemma E.** *(a) Zwei verschiedene Bögen $g_{A,m,t}\ne g_{A',m',t'}$ stimmen an höchstens zwei Stellen $x\in K^*$ überein. (b) Durch zwei Punkte auf zwei sichtbaren Geraden gehen genau $\lvert N_m\rvert-1$ dieser Bögen, durch drei nicht kollineare höchstens einer.*

*Beweis.* (a) $Q_A(x)=(x\star A)\star x$ ist additiv in $A$. Die Differenz ist $h=g_{D,n,s}$ mit $D=A-A'$. Ist $D=0$, so ist $h(x)=x\star n+s$ eine Gerade, mit zwei Nullstellen schon $n=s=0$. Ist $D\in N_m^*$, so ist $\{(x,h(x))\}\cup\{(\infty)\}$ ein Oval (Satz A (b), ohne Satz W; Nr. 368), und die Gerade $y=0$ trifft es höchstens zweimal. (b) Je $A$ bestimmen zwei Punkte mit verschiedenem $x$ genau ein $(m,t)$. Drei Punkte in zwei Bögen widersprechen (a). $\square$

**Folgerung DH-τ.** Unter (W_V), (H_V), (E_V) liegt an Typ I jedes nicht kollineare τ in höchstens einem Bogen der Form, an Typ II in keinem; Satz L verlangt drei. In $PG(2,q)$ sind es genau zwei (Satz D, S3). Der Abstand ist im Halbkörper also größer, nicht kleiner. Im Mittel liegt ein τ an Typ I in $(\lvert N_m\rvert-1)/(q-1)$ Bögen (Rechnung A: `tw27` 367 von 4744 gezählten Tripeln mit einem Bogen, sonst keiner).

**2.5 Segre zerlegt.**

| Baustein in Satz D (Segre, $PG(2,q)$) | Rolle | Gegenstück an $V=(\infty)$ | Stand |
|---|---|---|---|
| (S-a) jeder $q$-Bogen liegt in einem Oval | keine vollständigen Bögen der Form | (E_V) | offen; `tw27` gerechnet (Nr. 369) |
| (S-b) jedes Oval ist ein Kegelschnitt | Parabeln quadratisch | (H_V) | offen; folgt aus (S) für diese Parabeln (Nr. 378, Folgerung S); (S) bewiesen für $q\le13$, 25, 27 |
| (S-c) Kegelschnitte zählen: $q-1$ je Fahne | $\nu^{DO}$ | Satz A + Nr. 381 unter (W_V) | bewiesen, wo (W_q) gilt |
| (S-d) $PGL(3,q)$ transitiv auf Lagen | jede Lage ist „am Translationspunkt“ | Lemma Λ, (L_T) | offen; `tw27` gerechnet |

Satz D braucht keinen Baustein einzeln zu nennen, weil Segre alle vier auf einmal gibt. Im Halbkörper ist nur (S-c) da.

**2.6 Geltungsbereich.** „W_q“ heißt Satz W für alle planaren DO-Funktionen der Ordnung $q$; „W_K“ nur für die DO-Funktion $x\star x$ des Halbkörpers selbst.

| Klasse | (W_q) | (W_K) | (H_V) | (E_V) | Widerspruch unbedingt? |
|---|---|---|---|---|---|
| desarguessch, jedes ungerade $q$ | aus Segre (W_D, Nr. 380) | ja | Segre | Segre | **ja** (= Satz D) |
| Ordnung 27 (`tw27`, `tw27op`) | ja ($n=3\le p$, Nr. 382) | ja | ja ((S) für alle planaren Funktionen der Ordnung 27, Nr. 385) | `tw27`: ja (Nr. 369, vollständig) | **ja**, bekannt (Nr. 369) |
| $n\le p$: Albert $p^3$ ($p\ge5$: 125, 343, 1331, …), Albert $5^5$, Dickson $5^4$, $7^4$, … | ja (Nr. 382) | ja | offen | offen | nein; Satz DH quantitativ ja |
| $q=81$: Dickson 81 und alle DO der Ordnung 81 | ja (Nr. 385) | ja | offen | offen (nur $G$-invariant, Befund D81) | nein; Satz DH quantitativ ja |
| Albert $x^{p^k+1}$ mit $n>p$ (243, 729 mit $k=2$, $3^n$) | offen | ja (Nr. 383) | offen | offen | nein; quantitativ nur mit (Ü) |
| Folgerung N ($\dim_N W\le p$; Dickson mit $2\,\mathrm{ord}(\sigma)\le p$) | offen außerhalb $n\le p$ | ja (Nr. 391) | offen | offen | nein; quantitativ nur mit (Ü) |
| gerechnete Tafeln (Nr. 388: ZKW, BB(5,1,2), BHB, CM-DY, ACW, WZ14; Ganley, Cohen–Ganley 729) | nur wo $n\le p$ oder $q<243$ | ja | offen | offen | nein |

**(Ü) Übertragung.** Satz A wendet Satz W auf den quadratischen Teil $Q$ einer **beliebigen** DO-Parabel an, nicht nur auf $x\star x$. Ob $\Phi_P\subseteq L-C(Q)$ (Parabelbedingung) schon erzwingt, dass $Q$ zu $K$ isotop ist, habe ich nicht gezeigt. Gilt (Ü), so reicht (W_K), und die Zeilen Albert $n>p$, Folgerung N und Tafeln rücken zu „Satz DH quantitativ ja“ auf. Kleinster Fall, in dem (Ü) etwas ändert: Ordnung 243.

**2.7 Einordnung.** Mathematisch ist Satz DH die Reduktion (E) ∧ (PN) ⇒ (D3) (Nr. 373) an einer einzigen Lage, mit Satz A und der Nukleusformel als Zähler. Neu gegenüber dem Bestand sind nur: die Bedingung an die Lage (Lemma Λ, Typ I/II, Folgerung Λ1), die Zahl $3(q-1)-\delta$, Lemma E (≤ 1 je τ) und die Tabelle 2.6. Neons Bruchstelle (B3) (Mischung in einer Schicht) wird nicht gebraucht, weil Satz DH nur Bögen zählt und keine Schicht als regulär nachweist.

**Antwort auf Frage 2.** Ein Widerspruch folgt nicht direkt aus Satz PL/A, Nukleusformel und Satz W; diese liefern nur den Zählteil (S-c). Mit (H_V) und (E_V) folgt er, und zwar stärker als in $PG(2,q)$ (≤ 1 statt 2 je τ). Unbedingt nur desarguessch und Ordnung 27, beides bekannt.

### 3. Was fehlt (Frage 3)

**3.1 Genau benannt.**

| Lücke | Inhalt | wo nötig | kleinster offener Fall |
|---|---|---|---|
| (E_V) = (B1) | kein vollständiger $q$-Bogen der Form in der Lage an $V=(\infty)$; gleichwertig (R) für die Elationsschichten an $V$ (Satz 6′) | Typ I und II | Dickson 81 (Typ I nur $G$-invariant, Befund D81), Albert 125 (Rechnung B nur $C_{31}$ und Obergruppen; $C_4$ abgebrochen) |
| (H_V) = (B2) | jede Parabel an $(V,a)$, $(V,b)$ quadratisch; folgt aus (S) für die planaren $f$ mit $\Phi_P\subseteq L-C(f)$; für $p\ge5$ aus der Dembowski–Ostrom-Vermutung | Typ I und II | Dickson 81 ($p=3$, (S) offen ab 81), Albert 125 |
| (W_V) | Satz W für die quadratischen Teile | nur wo (W_q) fehlt | Ordnung 243 (Albert 243: W_K ja, W_q offen) |
| (Ü) | Parabelbedingung ⇒ $Q$ isotop zu $K$ | um (W_K) statt (W_q) zu benutzen | Ordnung 243 |
| (L_T) = (B4) | keine Lokalform an $V\neq(\infty)$ | Typ III–VI | Dickson 81, Albert 125; `tw27` erledigt |
| (B3) | Mischbüschel in Schichten | **nicht nötig** für Satz DH | — |

**3.2 Warum keine volle Suche.** Ein Bogen der Form an Typ I durch ein festes Punktpaar ist eine Tiefensuche über $q-3$ Geraden. Mit der Heuristik „ein neuer Punkt ist mit Wahrscheinlichkeit $e^{-s^2/(2q)}$ zulässig“ wächst die Zahl der Teilbögen bis etwa $\exp(s\ln q-s^3/(6q))$ bei $s=\sqrt{2q\ln q}$: rund $10^{30}$ für $q=81$ und $10^{44}$ für $q=125$ nach Abzug der Paarnormierung (Schätzung, nicht gerechnet). Für $q=27$ war es machbar (Nr. 369, Büschel `lauf27.sh` 31 min je Punkt). Ab 81 bleiben Gruppenreduktion oder Theorie.

**3.3 Rechnung B: invariante Bögen in Albert-Ebenen.** Für den Albert-Präsemikörper $x\circ y=x^{p^k}y+xy^{p^k}$ über $GF(p^n)$ ist $h_\mu:(x,y)\mapsto(\mu x,\mu^{p^k+1}y)$ für jedes $\mu\in GF(q)^*$ eine Kollineation; sie fixiert $(\infty)$, $[x=0]$, $\ell_\infty$, $(0)$, $(0,0)$ und $y=0$. Damit sind die Lagen I $((\infty),\{[x=0],\ell_\infty\})$, III $((0),\{y=0,\ell_\infty\})$ und V $((0,0),\{[x=0],y=0\})$ unter $C_d\le GF(q)^*$ fest. `inv_suche.c` zählt **alle** $C_d$-invarianten Bögen der Form dieser Lagen (Tiefensuche über die Werte auf den $(q-1)/d$ Nebenklassen) und ordnet sie ein. Jede Untergruppe von $E_V\rtimes C_{q-1}$, deren Ordnung zu $p$ teilerfremd ist, ist zu einer solchen $C_d$ konjugiert (Schur–Zassenhaus); eine unter ihr invariante $E_V$-Bahn enthält einen invarianten Bogen. Für Typ I erfasst die Suche also jede Elationsbahn, die unter einem $p'$-Element von $C_{q-1}$ fest ist.

| Ebene | $\lvert N_m\rvert-1$ | Lage I: Gruppen, Ergebnis | Lage V | Lage III |
|---|---|---|---|---|
| $PG(2,27)$ (Kontrolle) | 26 | $C_{13}$: 26 DO | 26 über $a$ | 0 |
| `tw27` | 2 | $C_{13}$, $C_2$: 2 bzw. 54 = 2·27 DO | 2 | 0 |
| $PG(2,125)$ (Kontrolle) | 124 | $C_{31}$: 124 DO | 124 über $a$ | 0 |
| Albert 125 | 4 | $C_{31}$: 4 DO | 4 | 0 |
| Albert 243 ($k=1,2$) | 2 | $C_{121}$, $C_{22}$: 2 DO | 2 | 0 |
| $PG(2,343)$ (Kontrolle) | 342 | $C_{171}$: 342 DO | — | 0 |
| Albert 343 | 6 | $C_{171}$, $C_{57}$, $C_{19}$, $C_{18}$: 6 DO | 6 | 0 |
| Albert 1331 | 10 | $C_{133}$: 10 DO | — | — |

In keinem Fall ein vollständiger Bogen, ein über $b$ ergänzbarer Bogen oder eine nicht quadratische Parabel. Bei `tw27` mit $C_2$ ergeben die 54 Bögen genau die 2 bekannten Bahnen (der Zentralisator von $h_{-1}$ in $E_V$ hat Ordnung 27). Lage III ist auch in $PG(2,q)$ leer (die Gruppe wirkt dort ohne invariante Bögen), die Spalte sagt also nichts über (L_T). Lage V liefert die Ovale $y=Q_A(x)$ durch den Ursprung, wieder genau $\lvert N_m\rvert-1$ invariante. **Abgebrochen nach 900 s** (Vorläufe, nicht in `run_all.sh`): Albert 125 mit $C_4$, Albert 243 mit $C_{11}$, Albert 343 mit $C_9$, jeweils ohne Befund bis zum Abbruch.

Das ist eine Stütze für (H_V) ∧ (E_V) an Typ I, kein Beweis: Ein Gegenbeispiel müsste ohne Symmetrie dieser Art sein. Der Code verlangt in Albert 125 mindestens $3\cdot124-4=368$ exotische Bahnen; keine davon ist unter $C_{31}$ fest.

**Antwort auf Frage 3.** Es fehlen (E_V) und (H_V) an Typ I/II (für $q=81$ und $n\le p$ genau diese zwei), (W_V) bzw. (Ü) ab Ordnung 243, und (L_T) für die übrigen Lagen. Kleinste Testfälle: Dickson 81 ($p=3$) und Albert 125 ($p\ge5$); für (Ü) Albert 243.

### 4. Andere Ebenen; $q=11,13$ (Frage 4, nur Einordnung)

- **Duale Translationsebenen ohne Scherungspunkt** (Hall, André, Fastkörper, verallgemeinerte André; jeweils dual): Am Translationspunkt ist unter (W_V) $\delta=0$, alle verlangten $3(q-1)$ Bahnen müssen exotisch sein. Gerechnet sind dort sogar alle Parabeln: $\lvert T\rvert=0$ an allen Fahnen am Translationspunkt von `hall25`, `nf25`, `andre25`, `anf25`, `gandre27a/b` (Büschel, Befund 25/27, vollständig), DO-Teil 0 für die sechs Nicht-Halbkörperebenen der Ordnung 49. In der dualen Hall-Ebene der Ordnung 9 hat keine Lage am Translationspunkt überhaupt einen Bogen der Form (R_PN). Es bliebe also nur (E_V); dort ist es eine reine Frage nach vollständigen $q$-Bögen.
- **Ebenen ohne Translationspunkt.** Hughes-Ebenen (Ordnung $q^2$, Lenz–Barlotti I.1), Figueroa-Ebenen ($q^3$), Ebenen planarer Funktionen (Coulter–Matthews 81: $\lvert E_V\rvert=q$, Satz P mit Schicht an einem Nicht-Translationspunkt): Satz PL, Satz A und Satz W greifen nicht. Daten: Hughes(9) vollständig (Nr. 363, über einen anderen Weg ausgeschlossen; dort gibt es Tripel mit drei Bögen), Hughes(25) Stichprobe (Mittel je τ unter 0,1). Für diese Ebenen gibt es keinen strukturellen Zugang, nur die Zählstufen, und die entscheiden nicht (Nr. 367).
- **$q=11,13$.** Ebenen von Primordnung mit einem Translationspunkt sind desarguessch (Kern $\mathbb F_p$, Satz D, D2 (d)), ebenso Ebenen einer planaren Funktion auf $\mathbb F_p$ (Gluck, Rónyai–Szőnyi, Hiramine; aus dem Gedächtnis). Für $q=11$ ist eine Ebene mit nichttrivialer Elation desarguessch (Nr. 350). Eine hypothetische nicht desarguessche $\Pi(Z)$ der Ordnung 11 hat also gar keine Elation, $E_V=1$ für jedes $V$; Lemma Z0 und alles danach fallen weg. Der Halbkörper-Weg trägt für 11 und 13 nichts. **Die Lücke ist genau die Annahme von Satz D**: (D3) für Ebenen der Ordnung 11 ohne Elationen bzw. der Ordnung 13 ohne Translationspunkt, oder die Vermutung „Primordnung ⇒ desarguessch“. Selbst (E) hilft über Zählung nicht (Satz S5 braucht $q\ge15$). Quantitativ verlangt der Code eine Lage mit mindestens $3q^2(q-1)$ Bögen der Form, 3630 für $q=11$ und 6084 für $q=13$, das 1,5-Fache von $PG(2,q)$ (2420, 4056), und drei Bögen je nicht kollinearem τ; eine allgemeine obere Schranke dafür (BZ) ist nicht bekannt.

### 5. Rechnungen und Reproduktion

Lauf `STAERKE5-HALBKOERPER-D`, 25.12.2026, Zielzelle $CA(q^5;5,q+2,q)$ über $\Pi(Z)$ (nur Kontrollen und Stichproben an Ebenen, keine Suche nach Arrays, kein Array). Python 3.13.18 (nur Standardbibliothek), gcc 13 (`-O2`, nur C-Standardbibliothek), Intel Xeon 2,3 GHz, 4 Kerne, Rechnungen einfädig. Kein Zufall außer festen Seeds in `do_sektor.py` (Paar- und Tripelstichprobe). Durchsatz der Tiefensuche etwa $10^6$–$10^7$ Knoten/s je nach $q$ (Knotenzahlen in `output.txt`, Zeiten in `laufzeit.txt`); kein Bestwert im Sinn von `unc`.

| Teil | Programm | Was | Ergebnis |
|---|---|---|---|
| A | `do_sektor.py` | Tafel prüfen (kommutativ, nullteilerfrei, Distributivität Stichprobe), Kaplansky-Isotop, $N_m$; DO-Bögen $g_A$ als Ovale; je Paar $\lvert N_m\rvert-1$ (200 Paare); je τ (alle dritten Punkte zu drei Paaren, 3000 Zufallstripel) | siehe Tabelle Teil 1; max. 1 DO-Bogen je τ überall; desarguessch genau 1 je τ; Fehler 0 |
| B | `inv_suche.c` | $C_d$-invariante Bögen der Form, Lagen I, III, V; Einordnung; Nachprüfung an allen Geraden; Kollineationsprüfung $h_\mu$ | §3.3 |
| C | `gegenprobe.py` | zweites Verfahren: $PG(2,5)$, $PG(2,7)$ alle Bögen der Form aller drei Lagen in homogenen Koordinaten, dann invariante gezählt; $PG(2,27)$ und `tw27` als Inzidenzstruktur mit $C_{13}$; Vergleich mit `inv_suche.c` | 21 Fälle, Abweichungen 0 |

Laufzeit `run_all.sh`: 302 s bzw. 294 s Wanduhr in zwei Läufen, `output.txt` bytegleich (einfädig, 35 Fälle `inv_suche` plus Python-Teile). Längste Einzelrechnung: Albert 343, Lage I, $C_{18}$, 138 s bzw. 135 s, $1{,}68\cdot10^8$ Knoten.

```bash
cd scripts/fernziel/staerke5_halbkoerper_d
sha256sum -c SHA256SUMS          # do_sektor.py, gegenprobe.py, inv_suche.c, run_all.sh, output.txt
./run_all.sh                     # schreibt output.txt neu (deterministisch), Zeiten nach laufzeit.txt
sha256sum -c SHA256SUMS
```

SHA-256 `output.txt`: `652a6484cf541397c54fd74fdfb1e647092a09ff216600e331423cee07595b12`.

Integrität: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer. Bestehende Datei geändert: nur die Zeile STAERKE5 in `docs/ANSAETZE.md`.

## Teil 2 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **(E_V) an Typ I in Albert 125 mit kleinerer Gruppe.** $C_4$ lief 900 s ohne Ende. Mit Elationsnormalform ($g(x_1)=g(x_2)=0$) und $C_4$ statt reiner Gruppenreduktion ließe sich die Suche vermutlich um den Faktor $q^2/\lvert\text{Zentralisator}\rvert$ kürzen. Vorhersage: nur die 4 DO-Bahnen.
2. **(Ü) beweisen oder widerlegen.** Frage: Erzwingt $\Phi_K\subseteq L-C(Q)$ ($Q$ planar DO), dass $Q$ zu $K$ isotop ist? Rechenbar für alle DO der Ordnung 81 (die 44 Teilräume aus Nr. 385) gegen die Dickson-Spreizmenge. Vorhersage: ja.
3. **(L_T) in Dickson 81 an Typ III–VI** mit den Gruppen aus Befund D81. Vorhersage: keine Schicht.
4. Für die Darstellung: Satz D und Satz DH zusammen zeigen, dass bei Stärke 5 in jeder bekannten Ebenenklasse mit Translationspunkt genau Segres Teile (S-a), (S-b) fehlen. Das ist eine klare Formulierung des offenen Kerns, kein Fortschritt am Kern.

## Credit

Fable (Satz L, Satz E, Satz H, Reduktion (E)+(PN)), Opus (Satz PL, Satz A, Satz C, Satz W_D, Folgerung N, Satz 6′, Satz D), ChatGPT/Dot (Nukleusformel, Satz W für $n\le p$ und Albert), Gemini 4 Neon (Bruchstellen B1–B4, Lemma A, Satz 2), Gemini 4 Helium (Satz W für 16 Tafeln, (S) für $q=25$). Neu hier (Opus): Lemma Λ in beiden Richtungen, Folgerung Λ1/Λ2, Lagentypen-Tabelle, Lemma Z0, Lemma A\* als Zusammenstellung, Satz DH, Lemma E, Tabelle 2.6, (Ü), Rechnungen A–C.

## HANDOVER

```text
branch: claude/loving-hamilton-oap2zs (frisch von main @ cb6b561)
commit: siehe PR "Stärke 5: Satz D für Halbkörperebenen?"
target: CA(q^5;5,q+2,q), q ungerade; Satz D am Translationspunkt (Satz DH), keine Suche nach Arrays
live_record: unverändert; kein Tabellenwert, kein Array
run_log_last3: HELIUM-W-S-ST (B-r / C) | GEGENLESE-H-253-257 (B) | GEGENLESE-259-260 (B)
gate_status: verifiers 3/3 OK, test_verifiers 23/23, git diff main -- verifiers/ leer
files: 8 neu (Bericht, do_sektor.py, gegenprobe.py, inv_suche.c, run_all.sh, output.txt, laufzeit.txt, SHA256SUMS)
  / 1 geändert (docs/ANSAETZE.md, Zeile STAERKE5) / geschützte Pfade: leer
deviations: kein RUN_LOG-/STATUS-/THEOREMS-Eintrag (Auftrag); (E_V), (H_V) nicht gerechnet (volle Suche
  ab q = 81 nicht machbar, §3.2), nur gruppeninvariante Bögen; Vorläufe C_4 (125), C_11 (243), C_9 (343)
  nach 900 s abgebrochen; Budget: Vorläufe ca. 50 CPU-min, run_all.sh 302 s
unverified: Lemma Λ, Λ1, Λ2, Lemma Z0, Lemma A*, Satz DH, Lemma E, Lagentypen (Handbeweise C, nicht gegengelesen);
  Lenz-Barlotti-Angaben, Gluck/Rónyai-Szőnyi/Hiramine aus dem Gedächtnis; Suchschätzung §3.2 heuristisch;
  Rechnung A Stichprobe (Paare, Tripel); Rechnung B vollständig nur je genannter Gruppe
repro: cd scripts/fernziel/staerke5_halbkoerper_d && ./run_all.sh && sha256sum -c SHA256SUMS
  output.txt 652a6484cf541397c54fd74fdfb1e647092a09ff216600e331423cee07595b12
decision_question: (1) Satz DH + Lemma Λ als C-Zeile zur Gegenlese geben? Formel: nu_nq + nu_0 >= 3(q-1) - delta,
  delta = |N_m| - 1 (Typ I); Vorhersage: hält; Tabellenwert: unverändert.
  (2) Nächster Rechenschritt: (Ü) an Ordnung 81 (Teil 2, Punkt 2) oder (E_V) Albert 125 mit C_4 + Elationsnormalform;
  Vorhersage: (Ü) ja, nur DO-Bahnen; Tabellenwert: unverändert.
```
