Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: Vermutung (S) und Satz W, zweiter Teil – Ordnung 81 vollständig, Ordnung 27 vollständig, Nukleusfolgerung aus Dots Zwischenkörpersatz

25.12.2026 · STAERKE5-S2 · Opus (Claude Code) · Basis `8e63c6a` (main nach Merge #739) · Handbeweise **nicht gegengelesen (C)**, Rechnungen mit Befehl in §6.

Bezug: [(S), erster Teil](STAERKE5_S_OPUS.md) (Opus, Nachtrag 246) mit Satz O, Satz W$_D$, Satz K; [Nachtangriff](STAERKE5_NACHTANGRIFF_DOT.md) (ChatGPT „Dot“, Nachtrag 247), im Folgenden „Dot B$k$“ für Baustein $k$ dort; [DO-Parabeln](STAERKE5_DO_PARABELN_OPUS.md) (Nachtrag 244). Bezeichnungen wie im ersten Teil: $W=GF(p)^n$, $q=p^n$ ungerade, $Q$ planar homogen quadratisch, $B(x,y)=Q(x+y)-Q(x)-Q(y)$, $L_c=B(\cdot,c)$, $S=\{L_c\}$, $C(Q)=\{M \text{ additiv}: Q+M \text{ höchstens 2-zu-1}\}$. **Satz W:** $C(Q)=S$. **(S):** planar und höchstens 2-zu-1 ⇒ punktsymmetrisch.

**Kennzeichnung übernommener Schritte.** Auftragsgemäß baue ich auf Dots Ergebnissen nur auf, wo ich die benutzten Schritte selbst nachvollzogen habe. Jeder solche Schritt ist mit **[Dot, nachvollzogen]** markiert, mit Angabe der Stelle. „Nachvollzogen“ heißt: Ich habe jede Zeile des Arguments selbst nachgerechnet; es ist keine unabhängige Gegenlese in einer anderen Modellfamilie. Wo ich nur gelesen habe, steht **[Dot, nur gelesen]**; darauf baue ich nichts.

---

## Teil 1 · Ergebnis und Urteil

1. **(S) nicht entschieden, kein Gegenbeispiel.** Satz W ist allgemein weiter unbewiesen. Die Lücke ist kleiner geworden:
2. **Satz W für alle planaren DO-Funktionen der Ordnung 81 (Rechnung, vollständig).** `klass81.c` zählt alle 4-dimensionalen Teilräume von $\mathrm{Sym}_4(GF(3))$ auf, deren Elemente außer 0 nichtsingulär sind. Das sind genau die planaren DO-Funktionen auf $GF(3)^4$ bis auf $Q\mapsto EQP$. Bis auf Kongruenz gibt es 44 solche Teilräume mit $I$ (864 vor der Kongruenz-Reduktion). Für jeden ist Satz W vollständig geprüft: 0 Verletzungen. Die Idealisator-Invarianten zeigen nur zwei Werte, die des Körpers $GF(81)$ (8 Teilräume) und die des Dickson-Halbkörpers (36). Die Vollständigkeit der Aufzählung ist durch einen zweiten Lauf ohne Büschel-Kanonisierung bestätigt (`lauf_lang.sh`, gleiche 864 Teilräume).
3. **Folgerung: Satz W für jede planare DO-Funktion der Ordnung $q<243$.** Ordnung $p$ und $p^2$: Satz W$_D$ (erster Teil). Ordnung $p^n$ mit $n\le p$: Dot B1 §§3–4 **[Dot, nachvollzogen]**, also etwa 27 und 125. Unter 243 hat nur die Ordnung 81 ($n=4>3$) keine dieser Formen; das ist Punkt 2.
4. **Alle planaren Funktionen der Ordnung 27 sind quadratisch, und (S) gilt für $q=27$ (Rechnung, vollständig).** `planar_bent.c` zählt alle bent-Funktionen $GF(3)^3\to GF(3)$ auf (155 844 normierte, Grade 2, 3, 4). Es zählt dann alle 3-dimensionalen Teilräume auf, die außer 0 nur bent-Funktionen enthalten. Das sind die planaren Funktionen bis auf affine Äquivalenz. Ergebnis: Nur die Bahn der quadratischen bent-Funktionen trägt solche Teilräume. **Jede planare Funktion auf $GF(3)^3$ ist affin äquivalent zu einer quadratischen.** Für jeden Teilraum habe ich alle 19 683 additiven $M$ geprüft: 93 312 Paare $(f,M)$ mit $f+M$ höchstens 2-zu-1, alle punktsymmetrisch. Damit gilt **(S) für alle planaren Funktionen der Ordnung 27**. Zuvor war (S) nur für $q\le13$ bekannt (erster Teil, SAT). Theoretisch folgt (S) für $q=27$ auch aus „alle quadratisch“ zusammen mit Dot B1 §4 ($n=p=3$).
5. **Folgerung N (Nukleus, Anwendung von Dot B3).** Sei $(W,\circ)$ ein kommutativer Halbkörper mit Linksnukleus $N$ und $\dim_N W\le p$. Dann gilt Satz W für $Q(x)=x\circ x$ und alle zu $Q$ linear äquivalenten DO-Funktionen. Der Beweis ist eine Zeile: $Q$ ist $N$-quadratisch, also greift Dots Zwischenkörpersatz **[Dot B3, nachvollzogen]**. **Neu abgedeckt** sind damit die Dickson-Halbkörper $GF(s)^2$ mit Automorphismus $\sigma$, wenn $2\,\mathrm{ord}(\sigma)\le p$. Beispiel: $p=5$, $\mathrm{ord}(\sigma)=2$, alle Ordnungen $5^{4e}$, also auch $n>p$. **Nicht abgedeckt** sind Dickson 81 (Nukleus $GF(3)$, relative Dimension 4 > 3; dafür Punkt 2), Dickson 729, Ganley und Cohen–Ganley der Ordnung 729 (Nukleus $GF(3)$). Satz W ist für diese im ersten Teil gerechnet.
6. **Lemma L (duales Lokalkriterium, Umformulierung von Dots Paritätskriterium).** Es gilt: $Q+M$ ist höchstens 2-zu-1 genau dann, wenn es ein $y_0$ gibt mit $Q(w)+y_0\in\mathrm{Bild}(M+L_w)$ für alle $w\in W$. Die Kerne $\ker(M+L_w)$ zerlegen $W\setminus 0$ (Satz K), die Kokerne $\ker(M+L_w)^\top$ zerlegen $W^\vee\setminus 0$. Lemma L zeigt: Satz W ist eine Aussage über eine einzige Familie $M+S$ linearer Abbildungen. Nachgerechnet an drei Halbkörpern mit 0 Abweichungen. Einen Beweis von Satz W liefert Lemma L nicht.
7. **Coulter–Matthews-DO $x^{10}\pm x^6-x^2$ über $GF(3^5)$:** Satz W gerechnet, für beide Vorzeichen $|C|=243$. Die Idealisatoren $(3,3)$ stimmen mit denen der Albert-Körper der Ordnung 243 überein; diese Invariante trennt also nicht.
8. **Nicht-quadratische Seite:** Dots Rang-eins-Ausschluss für $p=3$ (Dot B7 §2) habe ich nachvollzogen **[Dot, nachvollzogen]**. Ihn auf Rang 2 zu übertragen gelang mir nicht. Für Coulter–Matthews $x^{(3^k+1)/2}$ habe ich nichts Neues.
9. **Ordnung 25 nicht erreicht.** Schon die Aufzählung der bent-Funktionen $GF(5)^2\to GF(5)$ ist mit meiner Tiefensuche zu teuer (§6.4). Die Punkt-für-Punkt-Suche nach Gegenbeispielen zu (S) endet bei $q=25$ in 15 min nicht. Ihre Positivkontrolle besteht dagegen in 86 Knoten.
10. **Urteil.** Satz W ist jetzt für **alle** planaren DO-Funktionen bis Ordnung 242 gesichert: durch Beweis (W$_D$, Dot B1) und durch vollständige Rechnung (81). Er ist außerdem bewiesen für Albert-Monome (Dot B5–B6, nur gelesen) und für Halbkörper mit großem Nukleus (Folgerung N). Kleinste offene Fälle: Ordnung 243 ohne Albert- oder CM-Gestalt, Dickson 729, die Ganley-Familie. Der Kern des Problems ist der Fall „Nukleus $GF(p)$, $n>p$“. Für die nicht-quadratische Seite reicht die Klassifikation planarer Funktionen nur bis 27. Ab 25 braucht man eine neue Idee oder Literaturklassifikationen. Das ist eine Einschätzung.

---

## Teil 2 · Beweise, Rechnungen, Einordnung

### 1. Übernommene Schritte aus Dots Bericht (nachvollzogen)

**[Dot B1 §2, nachvollzogen] Paritätskriterium (P).** Normiere so, dass der Einzelpunkt 0 ist und den Wert 0 hat. Für $b\ne0$ sei $b\,Q(x)=x^\top A_b x$ und $b\,M(x)=2v_b^\top x$. Dann gilt: $Q+M$ ist höchstens 2-zu-1 genau dann, wenn $v_b^\top A_b^{-1}v_b=0$ für alle $b\ne0$. Ich habe beide Richtungen geprüft:
- „⇒“: Quadratische Ergänzung, dann Paarung $z\leftrightarrow -z$ der Skalarfasern.
- „⇐“: Paritätssumme über alle projektiven $b$. Es gilt $N-N'=p^{n-1}\equiv1 \pmod 2$. Dazu die Paarzahl $(q-1)/2$ und $\binom m2\ge\lfloor m/2\rfloor$ mit Gleichheit genau für $m\le2$.

Koordinatenfrei: Jede Komponente $b(Q+M)$ hat genau einen kritischen Punkt $z_b$. Er ist bestimmt durch $b\circ(M+L_{z_b})=0$. (P) sagt dann: $b\big((Q+M)(z_b)\big)=b(y_0)$ für alle $b$, wobei $y_0$ der Wert am Einzelpunkt ist.

**[Dot B1 §§3–4, nachvollzogen] Satz W für $n\le p$.**
- $n<p$: Das Büschel $H_b$ hat Rang $n$. Es gilt $\mathrm{adj}(H_b)=\det(A_b)(c_b,1)(c_b,1)^\top$. Der Leitkoeffizient von $\det(H_a+TH_b)$ ist $\det(A_b)\cdot a\,f(c_b)$. Das Polynom hat Grad $\le n<p$ und verschwindet auf $GF(p)$, ist also null. Daraus folgt $c_b=0$.
- $n=p$: Es gilt $D=\sum a_{ij}(X_i^pX_j-X_iX_j^p)$ und $\nabla D(b)=Cb$ mit alternierendem $C$. Daraus folgen (G) und $\ker C=\ker M^\top$. Für ungerades $n$ hat $\{x:Q(x)\in\mathrm{im}\,M\}$ genau $p^r$ Elemente. Das widerspricht der Zahl der verschiedenen Zentren.

Den Zählschritt (nichtausgeartete Form in ungerader Dimension hat $p^{n-1}$ Nullstellen, Doppelzählung) habe ich selbst nachgerechnet.

**[Dot B3 §§1–4, nachvollzogen] Zwischenkörpersatz.** Sei $K=GF(s)$, $s=p^e$, und $Q$ über $K$ homogen quadratisch mit $D=\dim_K W\le p$. Dann folgt $M=0$ für **jedes** normierte additive $M$. Ich habe geprüft:
- die Darstellung $M=2\sum M_ix^{[p^i]}$ und die Spurgleichung (T);
- die Trennung der Exponenten $E_{ij}=p^i+p^j-1$: Ziffernmuster mit einem Block $p-1$, volle Bahnen, keine Überschneidung mit $E_{0j}$;
- daraus $(D_j)$, die Gradschranke $D-1+2p^j<s$ und die Trennung der Monomblöcke durch ganzzahlige Division durch $p^j$;
- $a^\top A_b^{-1}a=0$ für alle $b$ ⇒ $a=0$, weil $b\mapsto A_bv$ für $v\ne0$ bijektiv ist;
- danach Dot B1 über $K$.

Die K-Fassung von B1 §§2–4 braucht nur $D\le p\le s$; das habe ich ebenfalls geprüft.

**[Dot B2, nachvollzogen] Rangpreis bei $n=p+1$:**
- Die dualen Teile haben Dimension $\le n-p+1$ (Chevalley–Warning).
- Die $K$-Komponenten von $\Gamma=\nabla D$ hängen nur von $\lambda$ ab. Ich bekomme das einfacher aus $D(k,\lambda_0)=\sum a_j(k_j^p-k_j)$.
- $\mathrm{rk}\,M\ge n/2$ folgt aus $|Q^{-1}(V)|<p^d+p^{n/2}$.

Einen Abschluss für $n=p+1$ habe ich nicht gefunden (§4).

**[Dot B7 §2, nachvollzogen] Rang eins, $p=3$, gerade planare $f$ (nicht notwendig quadratisch), $n\ge2$:** Kein additives $M$ vom Rang 1 erhält „höchstens 2-zu-1“. Geprüft habe ich:
- die Dreiecke in den Nebenklassen aus drei Punkten;
- die Identität $4N_w=q-1+2[w\in S]+2[-w\in S]$;
- die Schranken $q/3\le N_w\le(q+3)/4$ und den Sonderfall $q=9$.

**[Dot B8 §1, nachvollzogen, nur kurz] Nukleusformel $A=L(N_m)$:** Es gilt $T=L_{T(u)}$, also $a\in N_m$. Das benutze ich hier nicht weiter.

**[Dot B8 §3, nachvollzogen] Lineare Einzelpunktabbildung:** Für ein einzelnes $M$ ergibt sie nichts Neues: $\mathcal D=GF(p)M\oplus S$, $N=\alpha M$.

**[Dot B5–B6, nur gelesen]** Albert-Monome in jeder Dimension. Darauf baue ich nichts; in Punkt 10 ist das nur als Stand genannt.

### 2. Folgerung N: Satz W bei großem Nukleus

**Aussage.** Sei $(W,+,\circ)$ ein kommutativer Halbkörper der ungeraden Ordnung $q$ mit Linksnukleus $N_l=\{a:(a\circ x)\circ y=a\circ(x\circ y)\ \forall x,y\}$. Ist $\dim_{N_l}W\le p$, so gilt Satz W für $Q(x)=x\circ x$. Dasselbe gilt für jede planare DO-Funktion, die zu einem solchen $Q$ linear äquivalent ist ($Q'=EQP$).

**Beweis (Handbeweis C).** $N_l$ ist ein Körper $GF(p^e)$. Mit $a\cdot x:=a\circ x$ wird $W$ ein $N_l$-Vektorraum: Für $a,b\in N_l$ gilt $(a\circ b)\circ x=a\circ(b\circ x)$ nach Definition von $N_l$. $B(x,y)=2\,x\circ y$ ist $N_l$-bilinear:
- $B(a\cdot x,y)=2(a\circ x)\circ y=2a\circ(x\circ y)$;
- $B(x,a\cdot y)=2(a\circ y)\circ x$ (Kommutativität) $=2a\circ(y\circ x)$.

Also ist $Q$ über $K=N_l$ homogen quadratisch. Planarität ist unabhängig vom Grundkörper. Dot B3 **[nachvollzogen]** gibt $M=0$ nach Normierung für jedes additive $M$. Satz W ist invariant unter $Q\mapsto EQP$, denn $C(EQP)=E\,C(Q)\,P$ und $S(EQP)=E\,S(Q)\,P$. Jede planare DO-Funktion ist linear äquivalent zu $x\circ x$ für den zugehörigen kommutativen Halbkörper (Kaplansky-Trick: $x\circ y=R_e^{-1}(x)*R_e^{-1}(y)$). ∎

**Anwendung Dickson.** Der kommutative Dickson-Halbkörper auf $K^2$, $K=GF(s)$, ist
$(a,b)\circ(c,d)=(ac+j(bd)^\sigma,\ ad+bc)$
mit $j$ Nichtquadrat und $\sigma\ne1$. Sein Linksnukleus ist $F_0=\mathrm{Fix}(\sigma)$ (Literatur, Standard; nicht nachgeschlagen). Also ist $\dim_{F_0}W=2[K:F_0]=2\,\mathrm{ord}(\sigma)$. Folgerung N greift für $2\,\mathrm{ord}(\sigma)\le p$:
- $p=5$: $\mathrm{ord}(\sigma)=2$, also $K=GF(5^{2e})$ und $q=5^{4e}$. Die Ordnung 625 ist schon durch Dot B1 erfasst. Neu sind $5^8,5^{12},\dots$
- $p=7$: $\mathrm{ord}(\sigma)\in\{2,3\}$.
- $p=3$: nie, denn schon $\mathrm{ord}(\sigma)=2$ gibt Dimension 4 > 3.

**Grenze.** Folgerung N sagt nichts über Halbkörper mit Nukleus $GF(p)$ und $n>p$. Dazu gehören Dickson 81 und Dickson 729 (Nukleus $\mathrm{Fix}(\sigma)=GF(3)$). Die Tafeln Ganley 729, Cohen–Ganley 729 und Coulter–Matthews 243 haben $|I_l|=3$ (§6.3 und erster Teil, §7). Wenn $I_l$ dem Linksnukleus entspricht (Standard, nicht nachgeschlagen), ist auch dort der Nukleus $GF(3)$. Dort liegt der offene Kern.

### 3. Lemma L: das duale Lokalkriterium

**Aussage.** Sei $Q$ planar homogen quadratisch und $M$ additiv. Setze $T_w:=M+L_w$. Dann sind gleichwertig:
- (i) $Q+M$ ist höchstens 2-zu-1;
- (ii) es gibt $y_0\in W$ mit $Q(w)+y_0\in\mathrm{Bild}(T_w)$ für alle $w\in W$.

In diesem Fall ist $y_0$ der Wert von $Q+M$ am Einzelpunkt.

**Beweis (Handbeweis C, auf (P) gestützt).** Sei $F=Q+M$ und $b\ne0$. Die Komponente $bF$ ist eine nichtausgeartete quadratische Funktion. Ihr kritischer Punkt $z$ ist bestimmt durch $b\big(B(z,h)+M(h)\big)=0$ für alle $h$, also $b\in\ker T_z^\top$. Für $b\ne0$ gibt es genau ein solches $z$, denn $z\mapsto b\,B(\cdot,z)$ ist eine Bijektion $W\to W^\vee$. Die Mengen $K_w:=\ker T_w^\top\setminus0$ zerlegen also $W^\vee\setminus0$.

Die Paritätsform von (P) ohne Normierung **[Dot B1 §2, nachvollzogen]** lautet: $F$ ist höchstens 2-zu-1 mit Einzelwert $y_0$ genau dann, wenn der kritische Wert jeder Komponente $b(y_0)$ ist. Das heißt: $b\big(F(w)-y_0\big)=0$ für alle $w$ und alle $b\in K_w$. Anders gesagt: $F(w)-y_0\in(\ker T_w^\top)^\perp=\mathrm{Bild}(T_w)$. Wegen $T_w(w)=M(w)+2Q(w)\in\mathrm{Bild}(T_w)$ ist das gleichwertig mit $-Q(w)-y_0\in\mathrm{Bild}(T_w)$. ∎

**Bemerkungen.**
- Primal zerlegen die Kerne $U_w=\ker T_w$ ebenfalls $W\setminus0$. Paare von $F$ mit Mitte $w$ sind genau $\{w\pm u\}$ mit $u\in U_w\setminus0$. Das ist Satz K des ersten Teils (dort mit $T=-2M$ und Mitte $z/2$). Lemma L ist die duale Seite. Beide Zerlegungen gehören zur selben Familie $M+S$.
- Symplektische Fassung: Normiert ist Satz W gleichwertig mit folgender Aussage. Ist $b\mapsto A_bu_b$ linear und $u_b^\top A_bu_b=0$ für alle $b$, so ist $u\equiv0$. Setze dazu $u_b=A_b^{-1}v_b$.
- Rechnung `lokal.py` (Albert $x^4$ über $GF(27)$, $x^2$ über $GF(25)$, Dickson $GF(9)^2$; Seed 1): 753 $M$, darunter 140 mit „höchstens 2-zu-1“. Lemma L stimmt in allen Fällen, 0 Abweichungen.

Für einen Beweis von Satz W nützt Lemma L nur, wenn man die Bilder $\mathrm{Bild}(T_w)$ über $w$ steuern kann. Bei $\dim U_w=1$ für alle $w$ (generischer Fall) sind das Hyperebenen. Die Bedingung (ii) wird dann eine Familie von $q$ Hyperebenenbedingungen an die Punkte $Q(w)+y_0$. Ich sehe nicht, wie man das ohne Segre-Argument schließt.

### 4. Ansätze, die nicht tragen (Negativbefunde)

- **$n=p+1$ direkt.** Auf einem dualen Teil $K_z$ mit $z\ne0$ ist $\det A_b$ als Funktion von $b$ eingeschränkt, aber ich bekomme keine Formel, die gegen Dots Rangschranke rk $M\ge n/2$ arbeitet. Kein Ergebnis.
- **Rang 2 im nicht-quadratischen Fall $p=3$.** Ich habe Dots Zählung aus B7 §2 auf Rang 2 zu übertragen versucht. Die Mittelwertschranke reicht nicht, kein Widerspruch. Kein Ergebnis.
- **Dots lineare Einzelpunktabbildung (B8 §3) für ein einzelnes $M$:** liefert nur $\mathcal D=GF(p)M\oplus S$, nichts Neues.
- **Punkt-für-Punkt-Suche (`ssuche.c`) für $q=25$:** Die Vorwärtsprüfung (MRV) reicht nicht: Die Positivkontrolle besteht sofort, die echten Fälle enden in 15 min nicht (§6.4).
- **Bent-Aufzählung für $GF(5)^2$:** Die Tiefensuche über die Ableitungsbalance ist in Tiefe 6 in 125 Äste geteilt. Ein Ast braucht über 50 s; Ast 0 hat 211 000 Knoten. Ein Gesamtlauf war nach 10 min CPU nicht fertig. Ohne bessere Symmetriebrechung, etwa nach $AGL(2,5)$ schon in der Suche, ist $q=25$ so nicht machbar.

### 5. Literatur

- Dot B1 §3 zitiert Gow (arXiv:1502.05547, Theorem 1). Dot hat es gelesen, ich nicht. Ich benutze nur Dots eigenen Kurzbeweis, den ich nachgerechnet habe.
- Dickson-Halbkörper und ihre Nuklei, Kaplansky-Trick: Standard, nicht nachgeschlagen.
- Literatursuche (alphaXiv, einmal, „planar functions / bent functions, classification p^2, order 25/27“). Treffer: Charakteristik-3-Klassifikationen von Teilfamilien (arXiv:2407.03170), Quadrinome (2404.14291), $GF(q^3)$-Familien (2605.26263). Keine vollständige Klassifikation planarer Funktionen der Ordnung 25 oder 27 gefunden. Eine Prioritätsprüfung zu „alle planaren Funktionen der Ordnung 27 sind quadratisch“ habe ich nicht gemacht. Das Ergebnis ist vielleicht bekannt; ich behaupte keine Neuheit.
- Satz W in der Literatur: weiter Fehlanzeige (Literaturwache GDR, Nachtrag 242).

### 6. Rechnungen

Alles unter [`scripts/fernziel/staerke5_s2/`](../../scripts/fernziel/staerke5_s2/). Nur C-Standardbibliothek (dazu libm, für `wsuche.c` pthreads) und Python-Standardbibliothek. Teil E von `run_all.sh` benutzt unverändert `../staerke5_s/wsuche.c` aus dem ersten Teil; sein Hash steht mit in `SHA256SUMS`. Hardware: Cloud-Container, 4 Kerne. `run_all.sh` läuft 3,5 min (1 Kern), `lauf_lang.sh` 15–18 min mit 4 Kernen. Laufzeiten und Knotenzahlen gehen auf stderr, die Ausgabe ist bytegleich zu `output.txt` bzw. `lang_output.txt`.

#### 6.1 `klass81.c`: Satz W für alle planaren DO-Funktionen der Ordnung 81

**Reduktion.**
- Planare DO $Q:GF(3)^4\to GF(3)^4$ entsprechen bis auf $Q\mapsto EQP$ den 4-dimensionalen Teilräumen $\mathcal A\subset\mathrm{Sym}_4(GF(3))$, deren Elemente außer 0 nichtsingulär sind: $A_b$ ist die Gram-Matrix von $bQ$, $\mathcal A=\{A_b\}$. Kongruenz $A\mapsto P^\top AP$ entspricht $P$, Basiswechsel in $\mathcal A$ entspricht $E$. Satz W ist unter beidem invariant.
- **Jedes $\mathcal A$ enthält ein zu $I$ kongruentes Element.** Für $b\ne0$ sei $\varepsilon_b=\pm1$ der Typ von $bQ$ (hyperbolisch/elliptisch). Die Nullstellenzahl ist $p^{n-1}+\varepsilon_b(p-1)p^{n/2-1}$. Doppelzählung von $\{(b,x):b(Q(x))=0, b\ne0\}$ gibt $(q-1)p^{n-1}$, denn für $x\ne0$ ist $Q(x)\ne0$. Daraus folgt $\sum_b\varepsilon_b=0$, also hat genau die Hälfte der 40 projektiven $b$ Typ $+$. Für $n=4$ heißt das $\det A_b$ Quadrat. Über $GF(3)$ sind Formen gleicher Dimension und gleicher Diskriminante kongruent, also ist ein solches Element zu $I$ kongruent. Das Programm prüft die Hälfte-Aussage an jedem Teilraum („Hälfte-Prüfung 44“).
- **Aufzählung.** $A_1=I$. $A_2$ durchläuft Vertreter der Büschel $\langle I,A_2\rangle$ unter $O(I)$ ($|O(I)|=1152$) und $A_2\mapsto sA_2+cI$; es gibt 9 Büschelklassen. $A_3,A_4$ durchlaufen minimale Vertreter ihrer Nebenklasse, alle neuen Elemente nichtsingulär. Dann zeilenreduzierte Basis, Doppelte entfernt.

**Ergebnis.** 37 908 von 59 049 symmetrischen Matrizen nichtsingulär. A3-Stufe 1334, vollständig 720, **44 verschiedene Teilräume**.

**Satz-W-Suche.** Jedes $M\in C(Q)$ liegt in einer Nebenklasse $M+S$ mit genau einem Vertreter $M(e_0)=0$, denn $c\mapsto B(e_0,c)$ ist bijektiv. Ich suche also alle $M$ mit $M(e_0)=0$ per Tiefensuche über $M(e_1),M(e_2),M(e_3)$. Gefundene Gleichwertpaare werden markiert; disjunkt muss jedes Paar sein. Jeder Fund wird unabhängig über die vollen Fasern geprüft.

**Ergebnis: 44 geprüft, verletzt 0, Fehler 0.** Positivkontrolle: Ohne die Normierung $M(e_0)=0$ findet die Suche in Teilraum 0 genau $81=|S|$ Abbildungen.

**Invarianten.** Ordnungen der Idealisatoren $(|I_l|,|I_r|)$ der Spreizmenge $\{A_b\}$:
- $(3^4,3^4)$: 8 Teilräume (Körper);
- $(3,3^2)$: 36 Teilräume. Das ist derselbe Wert wie bei Dickson 81 im ersten Teil (`wsuche dickson 3 2 1`).

Das bestätigt die Literaturerwartung (zwei kommutative Halbkörper der Ordnung 81) nur im Rahmen dieser Invariante. Für Satz W ist das egal: alle 44 sind gerechnet.

**Vollständigkeitsprobe (`lauf_lang.sh`).** Lauf ohne Büschel-Kanonisierung, jedes der 15 768 $A_2$ einzeln, in 4 Teilen. Die Vereinigung ergibt **864** Teilräume mit $I$; jeder Teil allein findet schon alle 864. Das ist genau die Vereinigung der $O(I)$-Bahnen der 44 (Modus `BAHN`), mengengleich verglichen. Laufzeit 17,5 min Wandzeit, 43 min CPU (4 Kerne, teils mit anderen Läufen geteilt).

#### 6.2 `planar_bent.c`: alle planaren Funktionen der Ordnung 9 und 27, (S)

**Schritt 1: bent-Funktionen.** Eine planare Funktion $f$ hat lauter bent-Komponenten $bf$. Ich zähle die normierten bent-Funktionen $g$ auf ($g(0)=g(e_i)=0$): Tiefensuche, jede Ableitung muss ausgeglichen sein. Die Bentheit prüfe ich unabhängig über die Walsh-Beträge, dazu den algebraischen Grad.
- $q=27$: $|B|=155\,844$, davon Grad 2: 468, Grad 3: 3744, Grad 4: 151 632; Walsh-Fehler 0. Kontrolle: $468=2\cdot|GL(3,3)|/|O(3,3)|$.

**Schritt 2: Bahnen.** Bahnen von $AGL(n,p)\times GF(p)^*$ auf $B$: 6 für $q=27$.

**Schritt 3: Teilräume.** Für jeden Bahnvertreter $f_1$ bestimme ich $P=\{g: lf_1+g\in B\ \forall l\ne0\}$. Dann alle $\{f_1,g_2,g_3\}$ mit $g_2,g_3\in P$ und $xf_1+yg_2+g_3\in B$ für alle $x,y$. Jeder Teilraum enthält ein Element einer Bahn. Nach Transformation mit dem passenden Gruppenelement (Eingabe affin, Ausgabe-Skalar) enthält er den Vertreter.

**Ergebnis $q=27$.**

| Vertreter | Grad | $\lvert P\rvert$ | Teilräume |
|---|---|---|---|
| 0 (quadratisch) | 2 | 624 | 3456 |
| 1 | 3 oder 4 | 108 | 0 |
| 2 | 3 oder 4 | 156 | 0 |
| 3–5 | 3 oder 4 | 0 | 0 |

Alle 3456 Teilräume (mit Wiederholung) haben nur quadratische Basiskomponenten, also nur quadratische Komponenten. **Jede planare Funktion auf $GF(3)^3$ ist affin äquivalent zu einer quadratischen.** Die genauen Grade und Bahnlängen stehen in `output.txt`.

**Schritt 4: (S).** Für jeden Teilraum prüfe ich alle $p^{n^2}$ additiven $M$. (S) für $f$ allein ist nicht invariant, wohl aber „(S) für alle $f+$affin“; genau das wird geprüft. Eingabe-Affinitäten werden zu $f+M'$+Konstante, Ausgabe-Basiswechsel erhalten Fasern und Punktsymmetrie.

| $q$ | $(f,M)$ mit $f+M$ höchstens 2-zu-1 | punktsymmetrisch | nicht punktsymmetrisch | Planaritätsfehler |
|---|---|---|---|---|
| 9 | 162 | 162 | 0 | 0 |
| 27 | 93 312 | 93 312 | **0** | 0 |

Das Ergebnis für $q=9$ stimmt mit Nachtrag 244 überein.

#### 6.3 Weitere Rechnungen in `run_all.sh`

- `bent.c` (Kontrolle von Schritt 1 mit getrenntem Programm): $GF(3)^2$: 18, $GF(5)$: 4, $GF(7)$: 6 normierte bent-Funktionen, alle Grad 2 (Gluck/Rónyai–Szőnyi/Hiramine für Primordnung erwartet). Ein Separatlauf für $GF(3)^3$ gab 155 844, gleich wie oben (2 min, nicht in `run_all.sh`).
- `ssuche.c`: Punkt-für-Punkt-Suche nach Gegenbeispielen zu (S), normiert mit Einzelpunkt 0 und einem nicht symmetrischen Paar.
  - $q=9$ (Paar $\{e_1,e_2\}$): 0 Lösungen.
  - $q=5,7,11,13$ (alle Paare $\{1,c\}$, $c\ne0,\pm1$): 0 Lösungen.
  - Kontrollen mit $\{e_1,-e_1\}$ finden jeweils eine Lösung und prüfen sie unabhängig.
  - Zwei Fehler korrigiert. (1) Fall $c\equiv\pm1$ wird abgewiesen: Bei $p=3$ war $c=2$ das symmetrische Paar und wurde fälschlich als Gegenbeispiel ausgegeben. (2) Zwei neue Paare, die im selben Schritt entstehen, wurden nicht gegeneinander geprüft. Das fiel auf, weil die Kontrolle $p=5$ eine nicht planare „Lösung“ lieferte und die unabhängige Prüfung anschlug. Der Fehler schnitt nur zu wenig ab: Die Ergebnisse „0 Lösungen“ waren auch vorher gültig. Die abgelegte Fassung ist korrigiert.
  - Das bestätigt (S) für $q\le13$ ein drittes Mal (nach Nachtrag 244 und SAT).
- `cm_do_tafel.py` + `../staerke5_s/wsuche.c` (Bauart `tafel`), $f=x^{10}+sx^6-x^2$ über $GF(3^5)$, $s=\pm1$:
  - Planarität und Kommutativität im Programm geprüft;
  - **Satz W gilt, $|C|=243$, Fehler 0**;
  - Idealisatoren $(3,3)$, gleich wie bei Albert $k=1,2$.
- `lokal.py`: Lemma L, siehe §3.

#### 6.4 Nicht verwertete Läufe (Ordnung 25)

Diese Läufe haben kein Ergebnis und gehören nicht zu `run_all.sh`.

| Lauf | Ergebnis |
|---|---|
| `bent 5 2` | nach 10 min 50 s CPU ohne Ende abgebrochen |
| `bent 5 2` geteilt (`SPLIT=6`, 125 Äste) | Äste 1, 2, 7, 30 je über 50 s (Grenze); Ast 0: 211 000 Knoten |
| alte Fassung `ssuche 5 2 0`, `5 2 2`, `5 2 3` (mit Fehler (2), §6.3) | nach etwa 5 min abgebrochen, nicht verwertet |
| korrigierte Fassung, `KONTROLLE=1 ssuche 5 2 0` | Kontrolle bestanden, 86 Knoten |
| korrigierte Fassung, `ssuche 5 2 0` (Paar $\{e_1,e_2\}$), `ssuche 5 2 2` (Paar $\{e_1,2e_1\}$; $c=3$ ist dazu äquivalent) | je 15-min-Grenze ohne Ende, kein Ergebnis |
| `ssuche 3 3 0` (MRV) | in 60 s nicht fertig |

Für $q=27$ ist `ssuche 3 3 0` durch §6.2 ersetzt.

---

## Teil 3 · Was sich ergibt (Vorschläge, nicht ausgeführt)

**(A) Satz W bei Nukleus $GF(3)$, $n=5$.** Kleinster offener Fall. Die Ordnung 243 hat als bekannte Halbkörper Albert (Dot B5–B6) und CM/Ding–Yuan (gerechnet). Eine vollständige Klassifikation wie in §6.1 für $n=5$ hieße 5-dimensionale Teilräume von $\mathrm{Sym}_5(GF(3))$ ($3^{15}$ Matrizen). Das ist mit derselben Methode wohl machbar (Stunden), wenn man die Kanonisierung über $O(Q_0)$ der 5-dimensionalen Form führt. Vorhersage: Satz W gilt.

**(B) Ordnung 81 als Beweisfall für $n=p+1$.** Dickson 81 hat Nukleus $GF(3)$, also $n=4=p+1$ ohne Zwischenkörper: Weder Dot B1 noch B3 noch Folgerung N greifen. Dots Rangpreis (B2) gibt $\mathrm{rk}\,M\ge2$. Die Rechnung §6.1 sagt, dass Satz W hier gilt. Ein Beweis für $n=p+1$, $p=3$ wäre der kleinste echte Schritt über $n\le p$ hinaus. Ein Testfall für Dots Einzelfilter außerhalb $D\le p$ (B3 §4) ist dagegen erst $K=GF(9)$, $D=4$, Ordnung $3^8$.

**(C) Ordnung 25.** Statt Tiefensuche ohne Symmetrie: bent-Funktionen auf $GF(5)^2$ über die bekannte Struktur zählen. Für $n=2$ sind alle bent-Funktionen bekannt regulär oder schwach regulär (Literatur nachzuschlagen). Alternativ zuerst die Bahn unter $AGL(2,5)$ festlegen und dann nur Fortsetzungen zählen. Vorhersage: alle planaren Funktionen der Ordnung 25 quadratisch, (S) gilt.

## Credit

Dot (ChatGPT, Nachtrag 247): Paritätskriterium, Satz W für $n\le p$, Zwischenkörpersatz, Rangpreis $n=p+1$, Rang-eins-Ausschluss $p=3$, Nukleusformel. Die hier benutzten Teile sind oben einzeln als nachvollzogen markiert. Folgerung N ist eine direkte Anwendung von Dot B3. Eigene Beiträge dieses Durchgangs: Klassifikation 81 mit Satz W (Rechnung), Klassifikation 27 mit (S) (Rechnung), Folgerung N, Lemma L, CM-DO 243 (Rechnung).

## HANDOVER

```text
branch: claude/ecstatic-cerf-0mwa5u (von main 8e63c6a)
commit: siehe PR
target: Vermutung (S) und Satz W, zweiter Teil; Theorie und Modellrechnung, kein Suchlauf
ergebnis: (S) nicht entschieden, kein Gegenbeispiel.
  Satz W fuer alle planaren DO der Ordnung 81 (44 Teilraeume bis Kongruenz, 864 mit I; Vollstaendigkeit zweifach);
  mit W_D und Dot B1 (nachvollzogen): Satz W fuer jede planare DO-Funktion der Ordnung < 243.
  Ordnung 27: jede planare Funktion affin aequivalent zu quadratischer; (S) fuer alle planaren f der Ordnung 27.
  Folgerung N: Nukleus N_l mit dim_{N_l} W <= p => Satz W (aus Dot B3, nachvollzogen); deckt Dickson mit 2 ord(sigma) <= p.
  Lemma L: Q + M hoechstens 2-zu-1 <=> es gibt y0 mit Q(w) + y0 in Bild(M + L_w) fuer alle w.
  Rechnung: CM-DO x^10 +- x^6 - x^2 ueber GF(243): Satz W, |C| = 243. Ordnung 25 nicht erreicht.
live_record: keiner
run_log (letzte 3, unveraendert): GDR-SATZ-W | LEMMA-Z-GROSSCODE | STAERKE5-DO-PARABELN
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; run_all.sh Exit 0, zweimal bytegleich
  (3,5 und 3,0 min); lauf_lang.sh Exit 0 (17,5 min), "Vergleich: gleich"
files: 12 neu (1 Bericht, 11 unter scripts/fernziel/staerke5_s2/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); keine Gegenlese;
  Dot-Schritte nur selbst nachgerechnet, nicht fremd gegengelesen; q = 25 abgebrochen (bent-Aufzaehlung 10 min, ssuche 2 x 15 min);
  ssuche hatte zwei Fehler (nur zu schwache Beschneidung bzw. falsches Etikett), gefunden durch die Kontrollen, korrigiert;
  Budget: Rechnung ~1,5 h Wandzeit (verwertet ~25 min, Rest Abbrueche q = 25 und alte Fassungen)
unverified: Folgerung N, Lemma L, Haelfte-Argument in §6.1 (Handbeweis C); Dot B1, B2, B3, B7 §2 (von mir nachvollzogen, nicht
  gegengelesen); Dot B5-B6 (nur gelesen); Dickson-Nukleus, Kaplansky-Trick (Literatur, nicht nachgeschlagen);
  Neuheit von "alle planaren Funktionen der Ordnung 27 quadratisch" nicht geprueft
repro: cd scripts/fernziel/staerke5_s2 && sha256sum -c SHA256SUMS && ./run_all.sh | cmp - output.txt && ./lauf_lang.sh | cmp - lang_output.txt
  output.txt b3c3970e7fa82f75215c39a478936ab670556608bae5a21208095ca40b3fe4e1
  lang_output.txt 68996f73ce2e3cf3e017343b1609a5f2ca8b10625ac2a5751faebdd84df54934
decision_question: (A) Satz W fuer alle planaren DO der Ordnung 243 per Klassifikation wie 81 (Vorhersage: gilt; Stunden Rechnung);
  (B) Dots Gradtrennung fuer Dickson 81 (j = 1, D - 1 + 2p = s) als Beweisfall; (C) Ordnung 25 ueber Struktur der bent-Funktionen
  auf GF(5)^2 statt blinder Tiefensuche
```
