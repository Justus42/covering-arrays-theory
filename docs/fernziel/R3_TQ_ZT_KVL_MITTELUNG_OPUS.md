# Z-T: robuster Übergang zu KV-L über Mittelung beider Endpunkte (V1)

23.12.2026 · Opus (Claude Code) · Auftrag: Teil 2, V1 der [Gegenlese](R3_TQ_ZT_GEGENLESE_OPUS.md). Grundlagen: Nr. 57, 96, 127–133, 361 und [Z-T robust](claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md). Prüfer: [`scripts/fernziel/zt_kvl_mittelung/`](../../scripts/fernziel/zt_kvl_mittelung/). Keine Änderung an Registern.

## Ergebnis

**Antwort.** V1 trägt nicht bis KV-L. Die Mittelung beider Endpunkte beseitigt die Decke $u\approx A/(4q)$ im Verlustschema (§2). Dahinter liegt aber eine zweite Decke im Klassenschritt, also vor jeder Richtungswahl: Die Löcher bringen zusammen die Energie $\approx kAu$ mit. Sobald $\kappa C_1\ge2$ ist, mit $\kappa=2k/q^2\approx1$, kann diese Energie die ganze untere Schranke $\sum X\approx qA^2$ aufzehren (§3). Ich nenne das die Kappungsdecke. Es ist dieselbe Grenze $C_1=2$ wie in Nr. 129 und Z-T robust §3.1. Erreichbar ist mit V1 deshalb höchstens $u\ge(2/\kappa-o(1))A/q$ bei beliebigem $C_0$. Für KV-L in Rang 7 heißt das $C_0<2/(7\kappa)$, unter einer Streuungsbedingung, und nicht $7C_0$ für alle $C_0$.

Nebenbei fällt eine elementare Schranke ab (§1). In jedem Rang ist KV-L periodisch-linear für $C_0<1/4-O(1/q)$ ausgeschlossen, ohne Bedingung an die Lage. Das ist ein Korollar von FT-R (a) aus Nr. 127. Im Register steht es nicht, und es überholt Nr. 130 ($C_0\le0{,}131525$).

| Nr. | Aussage | Belegart | Stelle |
|---|---|---|---|
| 0 | Korollar: $(1-1/q)C_0+C_1\ge2\sigma q/(q+1)$ für jedes nichtleere Fenster, jeder Rang, jede Lage. KV-L ($C_1=7C_0$) leer für $C_0<c_0(q)=1/4-O(1/q)$ | C, elementar aus Nr. 127 (B). Prüfer (Z) exakt | §1 |
| 1 | Lemma 1 (Mittelung): erwarteter Verlust $\sum_\ell\pi(\ell)h(\ell)\le H_{\max}\sqrt{s\,Q_U/(n(n-1))}$ mit $s=\lceil u/H_{\max}\rceil\approx C_1q$; Streuungslemma der Gegenlese folgt aus $Q_U=o(q)$ | C, Prüfer (L1) exakt | §2 |
| 2 | Lemma K (kombinierte Kappung) und Kappungsdecke $\kappa C_1<2$ | C. Die Decke ist eine Grenze der Abschätzung, Scharfheit nicht bewiesen. Prüfer (LK) für die Einzelschritte | §3 |
| 3 | Satz-Skizze: Rang 7, Mitglieder mit (S), dann kein $W$ mit $\delta\le C_0R$, $u\le C_1A/q$, $\kappa C_1<2$, jedes feste $C_0$, $q\ge q_0$. KV-L Rang 7 für $C_0<2/(7\kappa)$ | Skizze (C−), Konstanten nicht ausgeschrieben | §4 |
| 4 | Streuung gemessen: $q=7,11,13$, vier Lagen, alle Räume der Kodimension drei. Reiche Räume werden mit $q$ selten (generisch ab $q=11$ keine). Wo es sie gibt (HM, RD), sind sie konzentriert. $Q_U$ wächst nur in HM und RD | Messung, reproduziert | §5 |
| 5 | Negativ-Analyse: In der Hyperebenenlage liegt $\pi_U$ für alle $U\subset\Pi_0$ auf einer Geraden von $\mathbf P(H/U)$, Sperrkosten $<7C_0A/q$. Diese $U$ sind aber keine Mitglieder (Rédei-Schranke). Eine Rédei-Lage liefert genau ein reiches konzentriertes $U$ | B (elementar) für die Geometrie, Messung, Rest offene Frage | §6 |
| 6 | Lemma S (Schattenmaß): exakte Monotonie ohne Lochverlust in jeder Lage, kostet Einschränkung auf eine Spaltengruppe; offen ist (4) für $\sim q/L$ Mitglieder | C für das Lemma, Prüfer (S); Rest Vermutung | §7 |

Ein begründeter Negativbefund im Sinn des Auftrags, also eine Lage, in der die $\pi$ für die Mitglieder unvermeidlich auf $O(1)$ Geraden sitzen, ist **nicht** gefunden. Die Hindernisse oben sind Grenzen der Abschätzung, keine Gegenbeispiele.

## 0. Bezeichnungen

Wie in Z-T robust §1 und Codex (RANG8, AUSREISSER): $V=\mathbb F_q\oplus H$, $H=\mathbb F_q^d$, Spalten $(1,c_i)$, $n=q+1$. Ferner $A=q^{d-1}$, $R=q^{d-3}$, $W_0=W\cap H$, $u=|W\setminus H|$ und $\delta=|W|-A$. Das Fenster ist $\delta\le C_0R$, $u\le C_1A/q$; KV-L periodisch-linear heißt $C_1=7C_0$ (Nr. 129, 130). Quotientenrang 7 ist $d=6$. $D$ ist die Menge der Sekantenrichtungen, $k=|D|\le\binom{q+1}2$ und $\kappa:=2k/q^2\le1+1/q$. Weiter $F=1_{W_0}-1/q$ und $X(f)=|\hat F(f)|^2$. Für $v\in D$ ist $G_v(\ell)=|W_0\cap\ell|-1$ auf den $A$ Geraden der Richtung $v$, $E_v^\pm=(\pm G_v)_+$, und $h_v$ ist die Zahl der leeren $v$-Geraden. Für $f\ne0$ gilt $m(f)=|D\cap f^\perp|\ge1$, und $N(f)$ ist die Zahl der Spaltenpaare mit $f(c_a)=f(c_b)$.

Mitglieder sind wie in RANG8 (2): $B_v=x_v+U_v$ der Kodimension drei mit $v\subset U_v$, $F(B_v)\ge\beta R$, $|D\cap U_v|\le4L$, und $U_v^\perp$ enthält $\gg q^2/L^5$ große Klassen mit $m\le4L$. Den letzten Punkt nenne ich **reich**.

## 1. Korollar 0: elementare Zählschranke

**Aussage.** Für jedes zulässige $W$ in der periodisch-linearen Klasse, jeden Rang:

$$
(q-1)\delta+u\;\ge\;\frac{qS_0}{k}\;\ge\;\frac{2S_0}{q+1},\qquad S_0=N_0\Bigl(1-\frac{N_0}{qA}\Bigr),\ N_0=|W_0|.
$$

Im Fenster gilt $S_0\ge\sigma A$ mit $\sigma=1-(1+C_1)/q$. Also ist das Fenster leer, falls

$$
(1-1/q)\,C_0+C_1\;<\;\frac{2\sigma q}{q+1}.
$$

Für $C_1=7C_0$ ist es leer für $C_0<c_0(q):=\dfrac{2(q-1)}{(8-1/q)(q+1)+14}=\dfrac14-\dfrac{29}{32q}+O(q^{-2})$. Zum Beispiel ist $c_0(101)=0{,}2413$.

**Beweis.** Das ist FT-R (a) aus Z-T robust §1 (Nr. 127): $qA\,S_0=\sum_{f\ne0}X\le\sum m X\le Ak\tau$ mit $\tau=(q-1)\delta+u$ (Lemma A, $m$-Identität). Dazu kommen $k\le q(q+1)/2$ und $\tau\le((1-1/q)C_0+C_1)A/q$. Die Untergrenze $S_0\ge\sigma A$ steht dort ebenfalls. Mit $C_1=7C_0$ wird $\sigma=1-(1+7C_0)/q$, und Auflösen nach $C_0$ gibt $c_0(q)$. □

**Einordnung.**
- Der Fall $u=0$ ist Nr. 78.
- Nr. 130 schließt in Rang 7 nur $C_0\le0{,}131525$ aus. Die Bedingung dort lautet $2(1-4C_0\sqrt{C_0+C})>C$ und ist asymptotisch für $C_0+C\ge1/64$ schwächer als $C<2\sigma q/(q+1)-(1-1/q)C_0$.
- Nr. 129 (Rang $\le6$, $C_1<2$ für jedes $C_0$, also $C_0<2/7$) bleibt stärker.
- In der Anwendungsform von Nr. 57 ($C_0'=3C$, $C_1=7C$, also $\delta\le3CR$ und $u\le7CA/q$) gibt das Korollar $10C\ge2-O(1/q)$, also leer für $C<1/5-O(1/q)$.
- Gesucht habe ich in THEOREMS, Z-T robust, der Gegenlese ROBUST und der ZT-Abnahme. Ausgesprochen ist die Folgerung dort nicht.

**Prüfer (Z).** An fünf zulässigen Instanzen ($p=5,7$, $d=4,5$, mit und ohne Ausreißer) prüft er exakt: $m\ge1$, $\sum X=pA\,S_0$, $T_v\le A\tau$ je Richtung, $\sum_vT_v=\sum mX$ und $\tau\ge pS_0/k$.

## 2. Lemma 1: Mittelung beider Endpunkte

Sei $B=B_v=x_v+U$ mit $v\subset U$, Kodimension drei. Sei $w=c_a-c_b$ für ein gleichverteiltes geordnetes Spaltenpaar $a\ne b$, und $\ell=\bar w$ sein Bild in $\mathbf P(H/U)$, falls $w\notin U$.

**Lemma 1.**
- (a) $F(B+\langle w\rangle)-F(B)=\sum E_v^+-\sum E_v^-$ über die $v$-Geraden in den $q-1$ neuen Nebenklassen $x_v+tw+U$, $t\ne0$. Also $F(B+\langle w\rangle)\ge F(B)-h(\ell)$, wobei $h(\ell)$ die leeren $v$-Geraden auf der affinen Geraden $\bar x_v+\langle\ell\rangle$ ohne $\bar x_v$ zählt.
- (b) $0\le h(\ell)\le H_{\max}:=(q-1)R/q$ und $\sum_\ell h(\ell)\le h_v\le u$. Die Geraden durch $\bar x_v$ zerlegen die übrigen Nebenklassen.
- (c) Mit $\pi(\ell)=\mathrm{coll}_U(\ell)/(n(n-1))$, wobei $\mathrm{coll}_U(\ell)$ die geordneten Paare mit $\bar w=\ell$ zählt, und $s=\lceil u/H_{\max}\rceil$ gilt
$$
\mathbb E[\text{Verlust}]=\sum_\ell\pi(\ell)h(\ell)\;\le\;H_{\max}\cdot\pi_{(s)}\;\le\;H_{\max}\sqrt{s\,\frac{Q_U}{n(n-1)}},\qquad Q_U:=\frac{\sum_\ell\mathrm{coll}_U(\ell)^2}{n(n-1)}.
$$
Hier ist $\pi_{(s)}$ die Masse der $s$ schwersten Punkte.

**Beweis.**
- (a) und (b) folgen wie in RANG8 §5: Die Differenz zerfällt in Nebenklassen von $U$, diese in $v$-Geraden. Eine $v$-Gerade trägt $G_v\ge-1$, und $-1$ heißt leer. Jede leere Gerade liegt in einer Nebenklasse von $P_{ij}$ mit Ausreißer, also gilt $h_v\le u$ (Lemma A in Nr. 127).
- (c): Umordnung, da $h\le H_{\max}$ und $\sum h\le u$, danach Cauchy–Schwarz. □

**Folgerung.** Im Fenster ist $s\le C_1q^2/(q-1)+1$. Also
$$
\mathbb E[\text{Verlust}]\le R\sqrt{C_1Q_U/q}\,(1+O(1/q)).
$$
Das ist $o(R)$, sobald $Q_U=o(q/C_1)$. Das Streuungslemma der Gegenlese verlangt, dass keine $C_1q$ Punkte von $\mathbf P(H/U)$ zusammen Paarmasse $\ge\beta/8$ tragen. Es folgt aus $Q_U\le\beta^2q/(64C_1)$, und schon eine Schranke $\max_\ell\mathrm{coll}_U(\ell)=o(q)$ genügt. Gegen die einseitige Wahl ($c$ fest, nur $x$ zufällig) fällt damit der Faktor $\theta\ge1/(q+2)$ weg. Dieser Faktor erzwang die Decke $u\approx A/(4q)$ der Gegenlese.

**Für die Momentkurve, Skizze.** Es gilt $\mathrm{coll}_U(\ell)\le\#\{(s,t),\,s\ne t:g_1(s,t)=g_2(s,t)=0\}+12$. Dabei sind $g_i=f_i(c_t-c_s)/(t-s)$ symmetrische Polynome vom Grad $\le5$, und $f_1,f_2$ spannen die Formen auf, die auf $U+\ell$ verschwinden. Die $12$ deckt die Paare mit dem Zusatzpunkt, je Richtung höchstens sechs. Nach Bézout gibt es $\le25$ Lösungen, außer wenn $g_1,g_2$ einen gemeinsamen Faktor haben. Der bekannte Fall ist $t+s$, also die Involution $t\mapsto-t$ mit $f_1=f_3=f_5=0$. Er legt $\approx q$ Paare auf **einen** Punkt, $\pi=O(1/q)$, und ist harmlos. Eine vollständige Liste der Ausnahmebüschel habe ich nicht. Gemessen ist $Q_U\le10{,}6$ ($q=11$), siehe §5.

**Prüfer (L1).** Für jedes geordnete Spaltenpaar und je vier Zufallsräume $U$ je Richtung prüft er exakt: die Zerlegung (a) als Gleichung, $h\le H_{\max}$, $\sum h\le u$, $\mathbb E=\sum\pi h$ und beide Schranken in (c). Verlust tritt in 1440, 1668, 2098 bzw. 5038 Paarwahlen auf. $F(B+w)<F(B)$ kommt tatsächlich vor (972, 46, 2024 Fälle), das Lemma ist also nicht leer.

## 3. Lemma K und die Kappungsdecke

V1 behandelt den Verlust **nach** der Wahl der Mitglieder. Mitglieder entstehen in RANG8 §§2–3 aber aus Klassen, deren Energie vom Überschussmaß kommt. Bei Löchern ist $\hat F=\hat E_v^+-\hat E_v^-$ auf $v^\perp$, und Codex' §3 lässt sich nur auf $E_v^+$ anwenden. Es ist ein nichtnegatives Maß mit Masse $\mu_v\le\delta$ und Einzelgewichten $\le q-1$.

Für eine Klasse $[f]\subset v^\perp$ sei $Y=\sum_{t\ne0}X(tf)$ und $Y^\pm$ entsprechend mit $\hat E_v^\pm$. Nenne die Inzidenz $(v,[f])$ **gut**, wenn $Y^+\ge\varepsilon Y$.

**Lemma K.** Für $h\ge1$, $0<\varepsilon<1$ gilt
$$
\sum_{\substack{(v,[f])\text{ gut}\\ m(f)\le h}}Y\;\ge\;\sum_{f\ne0}X\;-\;\frac1h\sum_vT_v\;-\;\frac{1}{(1-\sqrt\varepsilon)^2}\sum_v\bigl(A h_v-h_v^2\bigr).
$$
Für gute Inzidenzen gilt außerdem $Y^+\le(q-1)\mu_v^2\le(q-1)\delta^2$, und $Y\le Y^+/\varepsilon$.

**Beweis.**
- Die Inzidenzsumme über alle $(v,[f])$ mit $m\le h$ ist $\sum_{m\le h}mX\ge\sum X-\sum_{m>h}X\ge\sum X-\frac1h\sum mX$, und $\sum mX=\sum_vT_v$.
- Ist $Y^+<\varepsilon Y$, so folgt aus Minkowski $\sqrt Y\le\sqrt{Y^+}+\sqrt{Y^-}$, dass $Y\le(1-\sqrt\varepsilon)^{-2}Y^-$.
- Parseval auf $H/v$ für den Lochindikator gibt $\sum_{f\in v^\perp\setminus0}|\hat E_v^-|^2=Ah_v-h_v^2$.
- Die letzte Zeile: $|\hat E^+|\le\mu_v$. □

**Bilanz im Fenster.** Es gilt $\sum X\ge\sigma qA^2$ und $\sum_vT_v\le kA\tau\le\frac{\kappa}{2}(C_0+C_1)qA^2$. Die Lochenergie ist $\sum_v(Ah_v-h_v^2)\le kAu\le\frac{\kappa C_1}{2}qA^2$. Also
$$
\sum_{\text{gut},\,m\le h}Y\;\ge\;qA^2\Bigl[\sigma-\frac{\kappa(C_0+C_1)}{2h}-\frac{\kappa C_1}{2(1-\sqrt\varepsilon)^2}\Bigr].
$$
Positiv für großes $h$ und kleines $\varepsilon$ genau dann, wenn $\kappa C_1<2\sigma$. Das ist die **Kappungsdecke**.

**Einordnung.**
- Codex' eigene Buchung (AUSREISSER §1) kappt zuerst $X$ bei $4L^2R^2$ und streicht dann schlechte Inzidenzen. Sie zieht so zweimal $4kAu$ von $3q^5R^2/8$ ab und braucht grob $\kappa C_1<3/32$. Lemma K kommt ohne die erste Kappung aus, denn gute Klassen sind über $Y\le Y^+/\varepsilon\le(q-1)\delta^2/\varepsilon$ automatisch gedeckelt. Damit gewinnt es grob den Faktor 20, mehr nicht.
- Die Decke ist unabhängig von der Richtungswahl in §5. Keine Variante von V1 kommt über sie hinaus.
- Die Lochenergie ist nicht bloß abgeschätzt, sondern exakt vorhanden: Jeder Ausreißer deckt für **jede** Richtung genau eine $v$-Gerade, also ist $h_v=u$ für alle $v$ möglich, und dann ist die Lochenergie gleich $k(Au-u^2)$. Offen ist nur, ob sie auf Formen mit kleinem $m$ fallen muss oder durch $E^+$ kompensiert wird.
- Es ist dieselbe Stelle wie Satz P mit $N\ge1$ (Nr. 127, 129) und Z-T robust §3.1. Zwei disjunkte transversale Flats liegen dort genau auf der Schranke.
- Scharf ist die Decke damit nicht bewiesen: Ein $W$ mit $\kappa C_1\ge2$ im Fenster kenne ich nicht.

**Prüfer (LK).** Er prüft exakt die Parseval-Identität für $E^-$, $Y^+\le(p-1)\mu^2$ und die Klassenungleichung $Y\le(1-\sqrt\varepsilon)^{-2}Y^-$ an allen Klassen mit $Y^+<Y/4$. Solche Klassen gibt es: 18, 412 und 78 in drei der fünf Instanzen.

## 4. Was V1 bestenfalls trägt

**Satz-Skizze.** Rang 7 ($d=6$), periodisch-linear, $q\ge q_0(C_0,C_1)$. Angenommen, es gelten:
- (S) Für jeden Raum $U$ der Kodimension drei mit $|D\cap U|\le h$ und reichem $U^\perp$ ist $Q_U\le K$, mit festem $K$.
- (S$_0$) Für jeden Raum $A$ der Kodimension drei haben höchstens $(1-\eta)n(n-1)$ geordnete Paare $c_a-c_b\in A$.

Dann gibt es kein zulässiges $W$ mit $\delta\le C_0R$ und $u\le C_1A/q$, sobald $\kappa C_1<2$, für **jedes** feste $C_0$.

**Folgerung.** KV-L periodisch-linear in Rang 7 ist unter (S), (S$_0$) für $C_0<2/(7\kappa)$ ausgeschlossen. Bei generischer Lage ist $\kappa=1+1/q$, also $C_0<2/7-O(1/q)$. Das ist die Rang-7-Fassung von Nr. 129. Korollar 0 gibt ohne Bedingung $1/4$.

**Gang.** Codex' Kette RANG8 §§2–5 mit festem $L$, mit drei Ersetzungen:
1. In §2 tritt Lemma K an die Stelle der Klassenbuchung. Die guten Inzidenzen liefern große Klassen für $E_v^+$, und §3 gibt $E_v^+(B_v/v)\ge\beta R$. Davon gehen höchstens $R/q$ Löcher in $B_v$ ab, also $F(B_v)\ge\beta R/2$.
2. (3) wird durch (3R) aus AUSREISSER §2 ersetzt. In (4) kommt zu $T_v$ der Term $Au$ hinzu, was nur Konstanten ändert.
3. In §5 wird $w$ als zufälliges Paar gewählt, beim zweiten Durchgang bedingt auf $w\notin A_1$. Das ist mit (S$_0$) eine Bedingung positiver Wahrscheinlichkeit. Nach Lemma 1 und Markov behalten die meisten Paare $F(B_v+w)\ge F(B_v)/2$. Durch Mittelung über die Paare (Fubini) gibt es ein festes $w$, für das das bei den meisten Mitgliedern zugleich gilt; nur so ist Codex' Cauchy-Schritt mit einem gemeinsamen $w$ anwendbar.

Ausgeschrieben habe ich die Konstanten nicht. Belegart C−.

**Warum nicht mehr.** KV-L verlangt $C_1=7C_0$ für **jedes** $C_0$. Ab $C_0\ge2/(7\kappa)$ liegt man jenseits der Kappungsdecke, unabhängig von (S). Für KV-L in Rang 7 fehlt eine Aussage, die die Lochenergie von den Formen mit kleinem $m$ fernhält. Z-T robust §3.1 nennt sie in $N$-Form: $\sum N X\ge(1+\eta)\sum X$ verschiebt auf $C_1=2(1+\eta)$, und KV-L für alle $C_0$ braucht $\bar N\to\infty$.

## 5. Messung: Streuung von $\pi_U$

`streuung.c` geht für $d=6$ **jeden** Raum $U$ der Kodimension drei durch, der mindestens eine Richtung aus $D$ enthält. Für jeden berechnet es:
- $\mathrm{coll}_U$ auf den $q^2+q+1$ Punkten von $\mathbf P(H/U)$;
- $\mathrm{pin}$, die Paare in $U$;
- $S_1$, die schwerste Punktmasse, und $S_q$, die Masse der $q$ schwersten Punkte, also $C_1=1$;
- $Q_U$;
- $\Lambda_U$, die größte Masse auf einer Geraden von $\mathbf P(H/U)$, gleich $2(\max_{[f]\subset U^\perp}N(f)-\mathrm{pin})/(n(n-1))$;
- den Reichtum, den Anteil der Klassen $[f]\subset U^\perp$ mit $N(f)\le\mathrm{pin}+1$, also mit höchstens einer Kollision außerhalb von $U$. Das ist ein Ersatz für „$U^\perp$ enthält viele Klassen mit $m\le4L$“ bei kleinem $L$.

Lagen:
- **M**: Momentkurve $(t,\dots,t^6)$ plus ein Zufallspunkt.
- **Z**: $q+1$ Zufallspunkte.
- **HM**: Momentkurve $(t,\dots,t^5,0)$ in der Hyperebene $\Pi=\{x_6=0\}$ plus ein Punkt mit $x_6=1$.
- **RD**: Rédei-Lage $(s,\,s^{(q+1)/2},\,r(t),\,0)$ mit $s(t)=t$ außer $s(1)=s(0)$, $r$ zufällig in $\mathbb F_q^3$, plus ein Punkt mit $x_6=1$.

Seed 20261223, 4 Threads, deterministisch.

| $q$ | Lage | $U$ gesamt | $\max Q_U$ | $\max S_q$ | $\max\Lambda$ (außerhalb $\Pi_0$) | konzentriert ($\Lambda\ge\frac12$) | davon reich ($\ge\frac14$) |
|---|---|---|---|---|---|---|---|
| 7 | M | 3 794 560 | 8,07 | 0,857 | 0,536 (0,536) | 923 538 | 1 027 |
| 7 | Z | 3 665 771 | 15,21 | 0,857 | 0,714 (0,714) | 1 398 271 | 14 070 |
| 7 | HM | 3 794 560 | 8,64 | 0,857 | 0,714 (0,500) | 737 695 | 2 415 |
| 7 | RD | 3 794 556 | 9,50 | 0,857 | 0,714 (0,536) | 750 521 | 2 365 |
| 11 | M | 126 891 727 | 10,58 | 0,697 | 0,364 (0,364) | 0 | 0 |
| 11 | Z | 126 894 506 | 14,76 | 0,636 | 0,545 (0,545) | 515 828 | 0 |
| 11 | HM | 126 890 841 | 16,55 | 0,864 | 0,818 (0,364) | 707 850 | 0 |
| 11 | RD | 125 035 200 | 25,55 | 0,894 | 0,818 (0,530) | 1 187 700 | 1 |
| 13 | Z | 469 870 400 | 9,10 | 0,626 | 0,396 (0,396) | 0 | 0 |
| 13 | HM | 469 864 980 | 18,29 | 0,890 | 0,846 (0,231) | 1 911 897 | 0 |
| 13 | RD | 454 819 004 | 45,85 | 0,912 | 0,846 (0,593) | 3 190 556 | 1 |

Spalten: $\max Q_U$ und $\max S_q$ über alle $U$; $\Lambda$ und die beiden letzten Spalten über $U$ mit $\mathrm{pin}\le2$. Die Momentkurve M ist bei $q=13$ entartet und nicht gerechnet.

**Streuung unter den reichen $U$** (Mitgliedskandidaten, $\mathrm{pin}\le2$):

| $q$ | Lage | Reichtum $\ge\frac18$: Anzahl | $\max S_q$ | $\max Q_U$ | Reichtum $\ge\frac14$: Anzahl | $\max S_q$ | $\max Q_U$ |
|---|---|---|---|---|---|---|---|
| 7 | M | 807 412 | 0,821 | 8,07 | 2 108 | 0,786 | 8,07 |
| 7 | Z | 1 061 223 | 0,857 | 15,21 | 16 847 | 0,857 | 15,21 |
| 7 | HM | 343 770 | 0,857 | 8,64 | 5 145 | 0,857 | 8,29 |
| 7 | RD | 814 904 | 0,857 | 9,50 | 3 013 | 0,857 | 9,50 |
| 11 | M | 0 | — | — | 0 | — | — |
| 11 | Z | 0 | — | — | 0 | — | — |
| 11 | HM | 990 | 0,864 | 16,55 | 0 | — | — |
| 11 | RD | 1 133 | 0,894 | 25,55 | 1 | 0,894 | 20,88 |
| 13 | Z | 0 | — | — | 0 | — | — |
| 13 | HM | 0 | — | — | 0 | — | — |
| 13 | RD | 134 | 0,912 | 45,58 | 1 | 0,912 | 28,44 |

Lesart:
- **Kleine $q$ sind nur ein schwacher Test.** Es gibt höchstens $\binom{14}2=91$ Paare, die Maxima laufen aber über bis zu $4{,}7\cdot10^8$ Räume. Zufällige Häufungen bestimmen daher die Maxima. Die Momentkurve ist bei $q=7$ entartet ($t^6=1$, $t^3=\chi(t)$), ebenso bei $q=11$ ($t^5=\chi$) und $q=13$ ($t^6=\chi$). Für $q=13$ ist deshalb Z der generische Vertreter.
- **$Q_U$ insgesamt.**
  - In Z fällt das Maximum: $15{,}2$, dann $14{,}8$, dann $9{,}1$. In M liegt es bei $8{,}1$ und $10{,}6$.
  - In HM wächst es etwa wie $q$ ($8{,}6$, $16{,}5$, $18{,}3$), weil auf $\Pi_0$ je Bildpunkt $\approx q$ Paare liegen (§6).
  - In RD wächst es deutlich ($9{,}5$, $25{,}5$, $45{,}8$). Der Rédei-Graph $x\mapsto x^{(q+1)/2}=x\chi(x)$ liegt auf den zwei Geraden $y=\pm x$, und das gibt Punktkonzentration ($S_1$ bis $0{,}48$ bei $q=13$).
- **Reiche Räume werden selten.** Mit Reichtum $\ge1/8$ und $\mathrm{pin}\le2$ gibt es:
  - in Z und M ab $q=11$ keine mehr;
  - in HM $343\,770$, dann $990$, dann $0$;
  - in RD $814\,904$, dann $1\,133$, dann $134$.

  Wo es sie gibt (HM bei $q=11$, RD), sind sie konzentriert. Das ist die Lage, vor der §6 warnt, und sie stirbt mit wachsendem $q$ aus. Mit Reichtum $\ge1/4$ bleibt ab $q=11$ nur das eingebaute $U=\langle e_3,e_4,e_5\rangle$ der Rédei-Lage. Dort ist $\Lambda=0{,}818$ bzw. $0{,}846$, es gibt 17 bzw. 20 Bildpunkte, und der Reichtum ist $0{,}376$ bzw. $0{,}393$.
- **HM:** Alle Räume $U\subset\Pi_0$ haben $\Lambda\ge0{,}742$ ($q=11$) bzw. $\ge0{,}791$ ($q=13$). Außerhalb von $\Pi_0$ ist $\Lambda\le0{,}364$ bzw. $0{,}231$. Der größte Reichtum auf $\Pi_0$ fällt: $0{,}421$, dann $0{,}263$, dann $0{,}240$. Das passt zu $\approx3/q$ (§6).
- **Folgerung für (S).** Auf den reichen Räumen ist $\max Q_U$ in allen generischen Lagen leer, weil es keine reichen Räume gibt. In den strukturierten Lagen ist es groß, aber nur auf aussterbend wenigen Räumen. Ein Gegenbeispiel zu (S) für Mitglieder zeigen die Daten nicht. Ein Beleg für (S) sind sie wegen der kleinen $q$ auch nicht.

## 6. Negativ-Analyse: wo $\pi$ konzentriert sein kann

**Hyperebenenlage (B, elementar).** Liegen $q$ Spalten in einer affinen Hyperebene $\Pi$ und eine außerhalb, und ist $U\subset\Pi_0$ (Richtungsraum von $\Pi$), dann gilt:
- Alle $\binom q2$ Paare der Hyperebene liegen in $\Pi_0$, ihr Bild also auf **einer** Geraden von $\mathbf P(H/U)$, nämlich $\mathbf P(\Pi_0/U)$.
- $\Lambda_U=(q(q-1)-2\,\mathrm{pin})/(n(n-1))\to1$.
- Das Bild von $D$ hat höchstens $(q+1)+q=2q+1$ Punkte.

Wer V1 für dieses $U$ sperren will, legt Löcher auf diese $2q+1$ Punkte, je $F(B_v)$ viele. Dazu kommt höchstens der Überschuss $\delta$ in den neuen Nebenklassen. Jedes Loch kostet einen Ausreißer. Zusammen sind das höchstens $(2q+1)F(B_v)+\delta\le(2+O(1/q))\min(C_0,1)A/q+C_0R<7C_0A/q$, also liegt es im KV-L-Budget.

**Warum das kein Gegenbeispiel ist (Skizze).** Ein Mitglied braucht reiches $U^\perp$. Für $U\subset\Pi_0$ liegt $x_\Pi$ (die Normale von $\Pi$) in $U^\perp$. Jede Klasse $[f]\subset U^\perp$ hat die Form $f=a x_\Pi+g$ mit $g$ aus einem festen Zweierbüschel, und auf den $q$ Hyperebenenspalten wirkt nur $g$. Sei $P\subset\mathbb F_q^2$ das Bild dieser Spalten unter $(g_1,g_2)$. Dann ist $N(f)$ mindestens die Zahl der von $P$ bestimmten Kollisionen in Richtung $[g]$.
- Nach Rédei bestimmen $q$ nicht kollineare Punkte bei primem $q$ mindestens $(q+3)/2$ Richtungen. Höchstens $(q-1)/2$ der $q+1$ Büschelklassen sind also injektiv auf $P$.
- Reich heißt: ein fester Anteil der Büschelklassen hat $\le4L$ Kollisionen. Das verlangt, dass $P$ nahe an einer Rédei-Menge liegt, also bei primem $q$ affin äquivalent zum Graphen von $x^{(q+1)/2}$ (Lovász–Schrijver).
- Für die Momentkurve (Lage HM) ist $g=b_1g_1+b_2g_2$ auf den Hyperebenenspalten ein Polynom $p(t)$ vom Grad $\le5$. $N_{\text{Bulk}}(g)$ zählt die rationalen Punkte $s\ne t$ der Kurve $(p(t)-p(s))/(t-s)=0$ vom Grad $\le4$.
  - Hat sie eine absolut irreduzible Komponente über $\mathbb F_q$, so sind das nach Weil $q-O(\sqrt q)$ Punkte.
  - Fast injektiv ist $p$ also nur, wenn $p$ ausnahmehaft ist. Für großes $q$ gegenüber dem Grad sind das bis auf affine Transformationen nur Potenzen und Dickson-Polynome.
  - Ein Büschel trifft diese endlich vielen Familien in $O(1)$ Punkten, außer es liegt ganz darin.
  - Also ist der Reichtum auf $\Pi_0$ von der Ordnung $O(1/q)$.

  Skizze (C−). Die Klassifikation ist zitiert, nicht nachgeprüft. Die Messung passt dazu: Der größte Reichtum auf $\Pi_0$ ist $0{,}421$, $0{,}263$ und $0{,}240$ bei $q=7,11,13$. Bei $q=11$ permutiert zum Beispiel $t^3$ den Körper, ein Büschel $\langle t,t^3\rangle$ hätte also zwei injektive Klassen. Räume mit Reichtum $\ge1/8$ und $\mathrm{pin}\le2$ gibt es in HM bei $q=13$ keine mehr.
- Ist $P$ kollinear, liegt Punktkonzentration vor: $\Theta(q^2)$ Paare in einem Raum $T=U+\ell$ der Kodimension zwei. Das läuft auf (3R) hinaus. Skizze, nicht ausgeführt.

**Rédei-Lage.** RD baut $P$ als Rédei-Graphen und erzwingt mit $s(1)=s(0)$ eine Richtung in $U=\langle e_3,e_4,e_5\rangle$. Dann ist $U$ zugleich konzentriert und reich, auch bei $q=11$ (§5). Das ist aber **ein** Raum. Codex' Familie hat $\gg q^2/L^{61}$ Mitglieder, und V1 braucht die Streuung nur für die meisten. Ein Hindernis wäre erst eine Lage mit $\Omega(q^2/L^{O(1)})$ Räumen, die zugleich reich und konzentriert sind, je einer pro Richtung $v\subset U_v$.

**Offene Frage.** Gibt es eine Lage von $q+1$ Punkten in $\mathbb F_q^6$, in der für $\Omega(q^2)$ Richtungen $v\in D$ ein Raum $U\ni v$ der Kodimension drei mit $|D\cap U|=O(1)$ existiert, dessen Paarbild auf $O(q)$ Punkten von $\mathbf P(H/U)$ fast die ganze Masse trägt und dessen $U^\perp$ reich ist? Für $U\subset\Pi_0$ hieße das: Die Hyperebenenspalten müssten unter $\Omega(q^2)$ verschiedenen Zweierprojektionen Rédei-artig sein. Ein Beispiel kenne ich nicht. Für eine Polynomkurve spricht Weil dagegen.

## 7. Lemma S: Schattenmaß statt $F$

Für eine Spalte $i$ sei $S_i$ das Bild von $W$ unter $(z,x)\mapsto x-zc_i$, ohne Vielfachheit, und $e_i(X)=|S_i\cap X|-|X|/q$.

**Lemma S.**
- (a) $S_i\supseteq W_0$ und $|S_i|\le|W|=A+\delta$.
- (b) $S_i$ trifft jede Gerade jeder Richtung $c_j-c_i$, $j\ne i$ (Gruppe $i$). Der Überschuss je Gerade liegt in $[0,q-1]$, zusammen höchstens $\delta$.
- (c) Für $v$ aus Gruppe $i$, $B=x+U$ mit $v\subset U$ und beliebiges $w$ gilt $e_i(B+\langle w\rangle)\ge e_i(B)\ge E_v^+(B/v)$. Liegt auch $w$ in Gruppe $i$, so ist $e_i$ auf $H/w$ ein nichtnegatives Maß.

**Beweis.**
- (a) ist klar.
- (b): Die Projektion längs $(1,c_i)$ bildet die Nebenklassen von $P_{ij}$ bijektiv auf die $(c_j-c_i)$-Geraden ab, und $W$ trifft jede Nebenklasse.
- (c): Die Differenz besteht aus Nebenklassen von $U$, also aus $v$-Geraden mit Überschuss $\ge0$. Die zweite Ungleichung gilt, weil jede $v$-Gerade in $B$ mindestens einen Punkt von $S_i$ trägt und $S_i\supseteq W_0$. □

Für Gruppe $i$ ist $S_i$ also eine Lösung ohne Löcher. Die Monotonie aus RANG8 §5 gilt exakt, ohne Verlust und ohne jede Streuungsannahme. Der Prüfer (S) zeigt, dass das Lemma nicht leer ist: In 0, 203, 6 bzw. 391 Fällen fällt $F(B+w)<F(B)$, während $e_i$ monoton bleibt.

**Preis.**
- §5 muss innerhalb einer Gruppe laufen ($v$, $w_1$, $w_2$ aus Gruppe $i$). Der Cauchy-Schritt braucht für alle Mitglieder **ein** nichtnegatives Maß auf $H/w$, also ein festes $i$ mit $w$ aus Gruppe $i$. Eine Gruppe spannt $H$ auf, weil die Spalten affin aufspannen. Es bleiben aber nur $\gg q/L$ Mitglieder statt $q^2/L$.
- (3) und (5) übertragen sich.
- Der duale Schluss braucht dann **(4$_G$)**: $\#\{v\in\text{Gruppe }i: Q\subset U_v\}=o(q/L^{121})$. Codex' (4) gibt nur $L^9q^{3/2}$ und ist hier nutzlos.

**Vermutung.** Eine Kontrolle vierter Momente der Bildrichtungen in $H/Q$ statt Tschebyschow ergibt $O(L^9)$ für (4). Dafür spricht, dass der Tschebyschow-Schritt in (4) den Faktor $q^{3/2}$ allein aus dem Fall $z\approx q^{3/2}$ holt.
- Ein dritter Durchgang mit $w_3\notin A_1+A_2$ führt einen Teil der (4)-Fälle auf (3) oder ein eindeutiges $U$ zurück.
- Offen bleiben die entarteten Unterfälle: Schnittgerade in $\bar A_1$, Restebene in $A_4$.

**Die Decke bleibt.** Setzt man das Schattenmaß schon in §2 ein, entfällt $u$ in $T_v$. Dafür unterscheidet sich $\hat e_i$ von $\hat F$ auf $v^\perp$ genau um die Lochfüllung, deren Energie wieder $\approx Ah_v$ je Richtung beträgt. Überschlag: Positiv bleibt die Bilanz nur für $(\sqrt2-\sqrt{C_1})^2>C_0$. Das ist dieselbe Grenze $C_1<2$, und für KV-L ($C_0<1/(4+\sqrt7)\approx0{,}15$) ist es schlechter als Korollar 0. Vermutung, nicht ausgeschrieben.

## 8. Prüfer und Laufzeiten

[`scripts/fernziel/zt_kvl_mittelung/`](../../scripts/fernziel/zt_kvl_mittelung/), eigener Code. Hashes in `SHA256SUMS`.
- `lemmata.py` (numpy, Seed 20261223) prüft (Z), (L1), (LK) und (S) exakt an fünf zulässigen Instanzen mit Löchern und Ausreißern ($p=5$, $d=5$; $p=7$, $d=4$; $p=5$, $d=4$ mit $u=0$). Laufzeit 15 s. Die Instanzen liegen weit außerhalb des Fensters, weil kleine $p$ das erzwingen; geprüft werden nur die Einzelschritte.
- `streuung.c` (C11, pthreads) macht die Vollaufzählung aus §5. Laufzeiten auf Intel Xeon 2,80 GHz mit 4 Threads: $q=7$ etwa 2 s je Lage, $q=11$ etwa 2 min, $q=13$ 8 bis 14 min je Lage. Keine Einzelrechnung über 1 h.
- `run_all.sh` erzeugt `output.txt` vollständig.
  - Erstlauf 09:23–09:56 (33 min) ohne die Zeilen „reich (>= …)“.
  - Zweiter Lauf 09:57–10:33 (36 min) mit diesen Zeilen; er ist `output.txt`.
  - Alle Zeilen des Erstlaufs stimmen im zweiten Lauf Zeichen für Zeichen überein. Das ist der Reproduktionsnachweis.
  - Nach dem zweiten Lauf wurde in `run_all.sh` nur der Laufzeitkommentar geändert.

## 9. Nicht geprüft

- Die Konstanten der Satz-Skizze (§4) sind nicht ausgeschrieben, insbesondere $q_0(C_0,C_1)$.
- (S) ist für keine Lage bewiesen. Für die Momentkurve fehlt die Liste der Büschel mit gemeinsamem Faktor (§2).
- Die Weil-Abschätzung in §6 ist heuristisch, die Rückführung der Punktkonzentration auf (3R) nur skizziert.
- Ob die Kappungsdecke scharf ist, also ob es im Fenster ein $W$ mit $\kappa C_1\ge2$ gibt, ist offen.
- (4$_G$) ist offen.
- Rang 8 und nichtlineare Hüllen habe ich nicht betrachtet.
