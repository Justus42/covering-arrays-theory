Außerhalb der Stufen, ungeprüft, kein Status.

# Obere MDS-Kante, p = 11: der Fourierpreis zweier Erweiterungen des Halbkreuzes

26.12.2026 · Ein Ziel: V1 über den Corrádi-Anschluss. Nur lesend, keine Lean-Formalisierung. Der parallele lokale Matrixtest bei Astra wurde **nicht** bearbeitet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Jede einzelne Erweiterung hat einen exakt gepaarten Fourierträger**: fünf doppelte Werte und einen Einzelwert bei p = 11 | Hergeleitet | Alle ungeraden Primzahlen, auch nur eine Erweiterung |
| **Bei zwei Erweiterungen müssen im Mittel über die beiden Spalten und ihre Nichtnullcharaktere mindestens 36 % der Fourierenergie außerhalb der quadratischen Werteklasse liegen** | Hergeleitet + exaktes rationales Zertifikat: sogar 91 455 193 / 252 000 000 > 9/25 | p = 11, beliebige Farben, keine zusätzliche Periodizität vorausgesetzt |
| Der vollständige symmetrisierte Zweipunkt-Test (einschließlich Nichtnegativität aller Differenzmassen) besteht mit rationalem Zeugen | Vollständig nachgerechnet | p = 11, Relaxation; **kein** Codezeuge |
| Ein nichtaffines Zentrumssystem müsste Fourier-Spannrang mindestens 4 bzw. Periodenrang höchstens 6 haben | Hergeleitet, mit Szabó–Ward 1998 und Rédei | p = 11, bereits ohne Erweiterungen |
| V1 selbst | Offen | Die gemeinsame Fourier-Phasenkopplung bzw. exakte Färbung des Periodenquotienten fehlt |

**Urteil:** Der Halbkreuz-Anschluss liefert jetzt eine wesentlich engere notwendige Bedingung, aber keinen vollständigen Ausschluss. Der stärkste Befund ist nicht die reine Fourier-Nullstellenbedingung, sondern der erzwungene hohe Anteil *nichtquadratischer* Frequenzen. Ich habe die gesamte Zweipunkt-Relaxation entschieden und ein positives rationales Zeugnis gefunden. Sie darf nicht mit der Klasse echter zweimal erweiterbarer Komplemente verwechselt werden. Eine vollständige endliche Entscheidung dieser letzten Klasse ist nicht erreicht.

## 0. Eingänge

Übernommen und gelesen auf main:

- [MDS_OBERE_KANTE_PACKUNGEN_DOT.md §1.2–1.3](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_OBERE_KANTE_PACKUNGEN_DOT.md): Halbkreuz-Äquivalenz, Fourier-Periodizität und Ausschluss einer linearen doppelten Punktierung über Segre.
- [MDS_OBERE_KANTE_RELATIONEN_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_OBERE_KANTE_RELATIONEN_DOT.md) sowie [Neons Gegenlese](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/GEGENLESE_OBERE_KANTE_NEON.md): die Fourier-Erweiterungsargumente.
- [Corrádi-Vermutung in Horak–Kim, arXiv:1706.03589v3](https://arxiv.org/pdf/1706.03589), Conj. 36/37; der größenbeschränkte Satz aus dem vorigen Bericht bleibt Eingang.
- Für den Periodenrang: Szabó–Ward, *Factoring elementary groups of prime cube order into subsets*, Math. Comp. 67 (1998), 1199–1206, [DOI](https://doi.org/10.1090/S0025-5718-98-00929-6), [zugänglicher Volltext](https://electronicsandbooks.com/edt/manual/Magazine/M/Mathematics%20of%20Computation/1960-2002/pdf/1998_v067_n223/2585179.pdf#page=1), ausdrücklich §6 für p = 11 gelesen: die 50 verbleibenden lateinischen Quadrate stellen zerlegbare Faktoren dar; normierte Faktorisierung von F_p³ hat mindestens einen Faktor, der nicht den ganzen Raum aufspannt. Nicht selbst nachgerechnet. Für Dimension zwei Rédeis Richtungssatz (auch [neuer Beweis](https://doi.org/10.1007/s00013-024-01979-x), Satzaussage gelesen): p nichtkollineare Punkte bestimmen mindestens (p+3)/2 Richtungen.
- Ergänzender Literaturhinweis, **nicht** als Beweiseingang: Sziklai, [arXiv:2611.12153v1](https://arxiv.org/abs/2611.12153), Satz 1.1 im Volltext gelesen, beansprucht seit 9.11.2026 die starke Zylindervermutung in F_p³. Die Arbeit könnte für Quotienten größerer Dimension inspirieren; hier genügt der ältere Satz von Szabó–Ward. Keine Prüfung des neuen Beweises, keine Prioritätsbehauptung für die hiesigen Fourier-Folgerungen.

## 1. Zusatzbedingungen aus der Erweiterbarkeit

[Hergeleitet] Sei p ungerade prim, H = {x in F_p^p : Σx_i=0}, S = {0,e_i−e_p : 1≤i<p}. Normiere eine gruppenaffine Hülle auf H und einen Codepunkt auf 0. Das Zentrumssystem F erfüllt H = F ⊕ S, |F|=p^{p−2}. Nach dem vorigen Bericht trifft jede Gerade parallel zu einer Wurzel e_i−e_j genau ein Zentrum; F+1=F.

Die zwei Farben seien a,b:F→F_p, mit C={(x,a(x),b(x)):x∈F}. Die genaue Zusatzanforderung ist:

- Für d_H(x,y)=3 müssen **beide** Farben verschieden sein.
- Für d_H(x,y)=4 muss mindestens eine verschieden sein.
- Für d_H≥5 ist keine weitere Bedingung nötig.

Zusammen mit der eindeutigen Halbkreuzzerlegung ist das bereits äquivalent zur Existenz des gesuchten C: F hat Abstand 3, die Ergänzung erhält |F| und hat Abstand mindestens 5; die Singleton-Schranke ist Gleichheit. Insbesondere treffen für jede Dreiermenge freier gewöhnlicher Spalten die p Zentren in einer Faser der übrigen p−3 Spalten jede a-Farbe und jede b-Farbe genau einmal. Für je vier freie Spalten liegen p² Zentren in der Faser, und ihre geordneten Farbpaare kommen genau einmal vor. Dabei folgen die Mächtigkeiten aus der Index-1-Eigenschaft (jede Projektion von C auf p−2 Spalten ist bijektiv). Die Farben müssen keineswegs auf den Perioden von F konstant sein.

### 1.1 Die präzisen Fourierträger

[Hergeleitet] Sei ζ=e^(2πi/p). Das Skalarprodukt auf H wird durch gleichverteilte Mittelwerte normiert. Eine Frequenz λ in H* wird durch einen Vektor (λ_1,…,λ_p) modulo Addition eines konstanten Vektors dargestellt. Schreibe
```
g_rs(x) = 1_F(x) ζ^(r a(x)+s b(x)),   (r,s)∈F_p²,
ĝ_rs(λ) = E_{x∈H} g_rs(x) ζ^(−λ·x),
Q_rs(λ) = p |ĝ_rs(λ)|².
```
Außerhalb F ist g_rs null. Parseval liefert Σ_λ Q_rs(λ)=1. Sei m(λ) die größte Multiplizität eines Koeffizienten von λ; sei k die Zahl der Nichtnullwerte unter r,s. Nach Subtraktion eines häufigsten Koeffizienten von allen λ_i besitzt die betreffende Charakterfunktion auf C höchstens p−m(λ)+k nichttriviale Koordinaten. Falls diese Zahl ≤p−2 und der Charakter nicht trivial ist, ist sein Mittel wegen Stärke p−2 null. Daraus:

- (r,s)=(0,0): nur Nullfrequenz und Permutationen aller p Werte; Masse bei 0 genau 1/p, Permutationsmasse (p−1)/p.
- k=1: m(λ)≤2, auch die Nullfrequenz ist verboten.
- k=2: m(λ)≤3, auch die Nullfrequenz ist verboten.

Die zweite Aussage lässt sich **scharf** verschärfen. Sei L_ij die normierte Mittelwertprojektion entlang der Wurzelgeraden e_i−e_j. Jede Gerade enthält genau ein Zentrum; daher hat L_ij g_rs überall Betrag 1/p. Parseval für diese Projektion gibt
```
Σ_{λ:λ_i=λ_j} Q_rs(λ) = p ||L_ij g_rs||² = 1/p.
```
Summiere über i<j. Mit n_v(λ)=|{i:λ_i=v}| gilt
```
E_{Q_rs} Σ_v binom(n_v,2) = binom(p,2)/p = (p−1)/2.
```
Bei k=1 sind alle n_v≤2, also ist der Summand höchstens (p−1)/2. Die Gleichheit im Mittel zwingt jeden Punkt positiven Gewichts zum Maximum. **Eine Frequenz einer einzelnen Erweiterung besteht also aus (p−1)/2 Doppelwerten und genau einem Einzelwert.** Das ist keine Annahme der Rechnung.

Bei p=11 nenne diesen Typ T. Nach Verschiebung des Einzelwertes auf 0 besteht T aus fünf verschiedenen Nichtnullwerten D, je zweimal, und 0 einmal. Es gibt modulo gemeinsamer Skalierung 26 Typen. Der ausgezeichnete *quadratische* Typ T_Q besteht darin, dass D ein skalares Vielfaches der fünf von null verschiedenen Quadrate ist. T_Q ist eine einzige dieser 26 Bahnen. Falls zusätzlich Σλ_i=0, bleiben nur 3 Bahnen (22 Fünfermengen vor Skalierung), eine davon T_Q.

Aus F+1=F folgt ĝ_00(λ)=0, falls Σλ_i≠0. Für die anderen Charaktere ist das **nicht** von selbst richtig. Sämtliche 26 T-Bahnen werden im unbedingten Test zugelassen. Bei λ∈T_Q ist Σλ_i=0, weil die fünf Quadrate Summe 0 haben. Für ein lineares F ist ausschließlich T_Q möglich: Segre-Schritt des vorigen Berichts §1.2 gibt bis auf additive Konstante und linearen Term die quadratische Erweiterungsform in einer Permutationskarte. Für jede Nichtnullfrequenz der Farbe sind die Werte eines quadratischen Polynoms mit nichtnull quadratischem Koeffizienten genau vom Typ T_Q.

### 1.2 Die fehlenden Farben an einem Loch sind selbst Funktionen mit disjunkten Fourierträgern

[Hergeleitet] Sei w∈H\F. Für jedes gewöhnliche Paar i,j sei x_ij(w) das eindeutige Zentrum auf w+F_p(e_i−e_j). So entsteht eine Kantenfärbung des K_p durch a(x_ij(w)) und unabhängig davon durch b(x_ij(w)). An einem festen i sind die p−1 Zentren verschieden und unterscheiden sich paarweise in höchstens drei gewöhnlichen Stellen; wegen Abstand 5 unterscheiden sich beide Farben. Jede der beiden Färbungen ist daher eine richtige Kantenfärbung mit p Farben. Jede Farbklasse ist ein Matching mit höchstens (p−1)/2 Kanten; die Kantenzahl p(p−1)/2 sättigt alle p Klassen. Jeder Farbe fehlt genau ein Punkt, und an jedem Punkt fehlt genau eine Farbe.

Außerdem sind auf allen Kanten des K_p die **geordneten** Paare (a,b) verschieden: zwei verschiedene Zentren aus dem K_p unterscheiden sich in höchstens vier gewöhnlichen Stellen. Hier wird die zweite Erweiterung echt benutzt. Das sind zwei orthogonale Naheinsfaktorisierungen, allerdings kohärent für **alle** w, nicht bloß ein isolierter Raum.

Definiere h_i^a(w) als die an i fehlende a-Farbe, wenn w∉F; auf F als a(w). Analog h_i^b. Für r≠0 und den unnormierten Linienoperator P_ij=p L_ij gilt punktweise
```
ζ^(r h_i^a(w)) = p g_r0(w) − Σ_{j≠i} P_ij g_r0(w).
```
Auf F bleibt (p−(p−1))g_r0; außerhalb F sind die p−1 summierten Wurzeln genau alle Farben bis auf die fehlende, und die Summe aller p Wurzeln ist null. Im Fourierbild multipliziert die rechte Seite ĝ_r0(λ) mit p(2−n_{λ_i}). Nach §1.1 ist der Beitrag also null, falls λ_i doppelt vorkommt; er ist p ĝ_r0(λ), falls i der Einzelwert ist. Damit zerfallen die p fehlenden-Farb-Funktionen in **disjunkte Frequenzträger nach dem Einzelindex i**. Analog für b. Jede ist eine echte p-Phasenfunktion, keine beliebige komplexe Linearkombination.

Das verschärft das ursprüngliche Halbkreuzproblem qualitativ: Neben einem einzigen Indikator mit Permutationsträger stehen p linear gekoppelte p-Phasenfunktionen je Farbe. Der gemeinsame Phasenschluss ist ein neuer Ansatzpunkt, noch kein Gittertheorem. Ich benutze diese punktweisen Phasenbedingungen nicht ungekennzeichnet in der nachfolgenden Zweipunkt-Relaxation.

## 2. Gitterstarrheit: was bei p=11 bereits fällt

[Hergeleitet mit genannten Eingängen] Sei V={v∈H:F+v=F} die volle additive Periodengruppe. Sie ist ein F_p-Unterraum und enthält 1. Fourierinversion identifiziert V mit dem Annullator des Spanns des Fourierträgers von 1_F. Setze r=dim(H/V). Im Quotienten gilt H/V = (S/V) ⊕ (F/V), mit p verschiedenen Kachelpunkten (sonst Kollision wegen V-Periodizität), die den Quotienten aufspannen. |F/V|=p^{r−1}. Wir haben 0∈F und S.

- r=1: F/V besteht nur aus 0; F ist linear.
- r=2: Beide Faktoren sind p-Punkt-Mengen. Durch den Dilatationsschluss des vorigen Berichts (oder die Fourier-Faltung in diesem Quotienten) ist die Faktorisierung auch für jedes Nichtnullvielfache des Kachelfaktors gültig. Also bestimmen die beiden Faktoren keine gemeinsame Richtung. Wären beide nichtkollinear, ergäbe Rédei mindestens 2·7=14 Richtungen in einer projektiven Geraden mit nur 12 Punkten. Der Kachelfaktor spannt den Quotienten auf, daher ist F/V eine Gerade und F linear.
- r=3: Szabó–Ward schließen für p=11 bereits jede normierte Faktorisierung aus, bei der beide Faktoren aufspannen. Der Kachelfaktor spannt auf. Daher ist F/V in einer echten Unterebene enthalten und wegen |F/V|=p² die ganze Unterebene. F ist linear.

Das lineare F ist in jedem Fall unzulässig nach §1.2 des Vorgängerberichts (Segre macht die erste Erweiterung linear bis auf Farbkarte, Fourier liefert eine lineare zweite Erweiterung, Dualität und Satz K schließen diese aus). Folglich müsste ein Kandidat r≥4 haben; in H mit Dimension 10 bedeutet das dim V≤6. Zusammen mit F+1=F verbleiben Periodenränge 1 bis 6. Dieser Schluss löst die Halbkreuzvermutung nicht für die verbleibenden Quotientendimensionen 4,…,9.

Die eigentliche neue Verschärfung mit den zwei Farben folgt aus der Rechnung unten: Selbst wenn sich F nicht als Gitter auszeichnet, kann sich seine einzelne Erweiterung nicht einfach wie der quadratische RS-Hebungstyp verhalten. **Beide Farben zusammen müssen im Mittel über 36 % nichtquadratische Fourierenergie beitragen.** Für diesen Schluss wird keinerlei zusätzliche Periodizität der Farben angenommen.

## 3. Endlicher Fourier-Test bei p = 11

### 3.1 Exakte notwendige Zweipunktbedingungen

[Hergeleitet] Die Rechnungsgröße ist die Autokorrelation, also das Fourierbild der Differenzzählungen. Schreibe

ρ_rs(w)=E_{x∈H} g_rs(x+w) conj(g_rs(x)) / (1/p) = Σ_λ Q_rs(λ) ζ^(λ·w).

Sie ist der auf |F| normierte, mit den Farbunterschieden gewichtete Zählwert. Mitteln über gewöhnliche Spaltenpermutationen, gemeinsamen Nichtnullskalar der gewöhnlichen Koordinaten, unabhängige Nichtnullskalarwechsel der zwei Farbsymbole und Tausch a↔b erhält alle notwendigen linearen Bedingungen. Die drei verbleibenden Gruppen seien A=ρ_00, B=mittlere ρ_rs mit genau einem Nichtnullindex, C′=mittlere ρ_rs mit zwei. Hier ist C′ eine Korrelationsfunktion, nicht der Code C.

Wegen §1.1 ist A nach der Mittelung **bestimmt**:
```
A(w) = (1 + (p−1) E_perm(w))/p,
B(w) = Σ_{L∈T} b_L E_L(w),   b_L≥0, Σ b_L=1,
C'(w)= Σ_{L∈R} c_L E_L(w),   c_L≥0, Σ c_L=1.
```
R sind sämtliche Bahnen mit höchstens drei gleichen Koeffizienten. E_L ist der gleichgewichtete Charakterwert der Frequenzbahn L; sie enthält alle Positionspermutationen und gemeinsamen Nichtnullskalare, Addition einer Konstante ist im Dual H* ohne Wirkung. Bei w∈H ist E_L rational:
```
E_L(w) = (p N_0−N)/((p−1) N),
```
N ist die Zahl der verschiedenen Permutationen des Multisets w, N_0 zählt darunter diejenigen mit Skalarprodukt 0 gegen einen fest gewählten Vertreter von L. Denn die Summe der p−1 nichttrivialen Potenzen eines Einheitswurzelcharakters ist −1. Die Vertauschung des permutierten Arguments (w statt L) ändert den Mittelwert nicht.

Fourierinversion in den zwei Farben: Bis auf den positiven Faktor p^(-2) sind die drei Differenzmassen für Farbtypen (gleich,gleich), (gleich,verschieden) und (verschieden,verschieden)
```
U=A+20 B+100 C'
V=A+9 B−10 C'
W=A−2 B+C'.
```
Sie müssen überall ≥0 sein. Darüber hinaus U=0 für 1≤Gew(w)≤4, V=0 für Gew(w)≤3 und W=0 für Gew(w)≤2. Das ist genau die Nichtnegativität und der Mindestabstand der *gemittelten* Differenzzählungen. U(0)=p², V(0)=W(0)=0. Die Nullstellen auf den verbotenen Fourierfrequenzen, die Halbkreuzkorrelation und ihre Periodizität sind schon in den Trägermengen eingebaut. Die Gleichgewichtsbedingungen benutzen **nicht** die Annahme F linear.

### 3.2 Durchführung und Ergebnis

[Nachgerechnet, vollständig für dieses lineare Problem] Die Bahnaufzählung läuft über alle sortierten 11-Tupel der Koeffizienten. Es gibt 26 T-Bahnen, 1423 R-Bahnen, zusätzlich die Permutationsbahn. Die 1449 Unbekannten b,c sind die gesamten Massen pro Bahn, nicht pro Einzelvektor. Die Differenzvektoren w∈H haben 3235 Bahnen unter Positionspermutation und gemeinsamem Nichtnullskalar. Alle wurden beim Auffinden des Zertifikats berechnet. Der Test ist anders als Astras lokaler Matrixtest: hier werden weder Gewicht-5-Wörter um einen Codepunkt noch feste Paare als Tripelsysteme aufgezählt.

Die Zielfunktion ist Σ_{L∈T\T_Q} b_L. Ein numerischer LP-Lauf fand 0,36292977… als Minimum. **Ich verwende nicht die numerische Optimalität als Beleg.** Das beigelegte duale Zertifikat mit 81 rationalen Termen, zwei Normierungskoeffizienten und 76 gewöhnlichen Differenzklassen liefert unabhängig vom Solver die strenge Untergrenze
```
91 455 193 / 252 000 000 = 0,3629174325… > 9/25.
```
Die 76 Klassen sind nur die im Zertifikat tatsächlich gebrauchten. Der Prüfer testet die duale Ungleichung komponentenweise gegen **alle** 1449 Frequenzbahnen. Alle Multiplikatoren vor Ungleichungen haben das richtige Vorzeichen, und die rechte Seite ergibt exakt den angegebenen Bruch. Damit trägt der Ausschluss des rein quadratischen Falls für beide Farben auch ohne Periodizitätsannahme an a,b.

**Wesentliche Grenze:** Die ganze Relaxation ist nicht leer. Ich fand einen rationalen zulässigen Massensatz, mit nur 17 von null verschiedenen Bahnmassen, in dem alle benutzten Frequenzen sogar Σλ_i=0 haben. Dieser Zeuge hat daher zusätzlich diagonale Periodizität. In diesem Zeugen genügt es, die Differenzvektoren zusätzlich nach Diagonaltranslation zu gruppieren: 320 Klassen. Der exakte Prüfer erhält 939 positive und 21 Nullwerte der drei U,V,W. Die erforderlichen Mindestabstandsnullen liegen alle darunter. Der nichtquadratische Massenanteil des Zeugen ist 1 213 390 815 / 3 019 931 399. Der Zeuge ist ein Satz rationaler Fourierenergien, **kein** existierendes F, keine Färbung und kein Gegenbeispiel zu V1. Insbesondere werden keine ganzzahligen, ungemittelten Zählwerte oder einzelnen Fourierphasen beansprucht.

Die Rechnung ist damit ein vollständiger Test auf der Ebene der symmetrisierten Zweipunktbedingungen, nicht eine Entscheidung der gesamten im Auftrag bezeichneten Klasse. Das negative Ergebnis für diese Methode ist wesentlich stärker als die bloße Vermutung, ein LP könne zu schwach sein: Ein expliziter zulässiger Punkt überlebt alle diese Bedingungen.

### 3.3 Der exakte verbleibende Schritt

[Hergeleitet] Die verlorene Information ist z.B. die gemeinsame punktweise Identität der p² Funktionen:
```
g_rs g_uv = g_(r+u,s+v).
```
Sie umfasst bereits g_00²=g_00, die Tatsache, dass g_rs dieselbe Trägermenge F haben, sowie die Verträglichkeit der beiden echten p-Phasenfarben. Im Fourierbild ist sie eine Faltungsidentität **mit Phasen**, nicht nur Betragsquadraten. Hinzu kommen die in §1.2 hergeleiteten echten p-Phasenfunktionen mit disjunkten Einzelwertträgern. Der rationale Zweipunktzeuge erfüllt diese nicht nachweislich. Ein Schluss „positiver LP-Punkt ⇒ Code“ wäre falsch.

Für eine exakte, noch nicht ausgeführte Vollentscheidung kann man statt eines Kachelsystems auf H zuerst dessen Quotienten modulo der sicheren Periode 1 aufbauen. Schreibe gewöhnliche Wörter so, dass die letzte Stelle null ist; dies ist eine eindeutige Wahl jedes Orbits modulo 1. Der Raum Q=H/⟨1⟩ hat 11^9=2 357 947 691 Punkte. Ein Zentrumssystem im Quotienten hat 11^8=214 358 881 Punkte. Es muss ein exaktes Komplement des Bildes von S sein. Hierzu genügen die diskreten exakten Überdeckungsgleichungen mit 0/1-Variablen, je Q-Punkt genau eine seiner elf möglichen Zentrumpositionen.

Hat man ein solches Zentrumssystem, muss man je Zentrum u zwei Farbfolgen a_u(t),b_u(t), t∈F_11, finden. Für zwei verschiedene Zentren u,v bilde den Vektor w=u−v ihrer repräsentierten Differenz im ursprünglichen H. Genau wenn ein Wert s in w mindestens siebenmal vorkommt, gibt es einen Liftunterschied mit gewöhnlichem Abstand ≤4. Dieser s ist eindeutig (2·7>11). Für Abstand d=3 sind für jedes t die beiden zugehörigen Farben auf den Lifts (u,t),(v,t+s) verschieden, für d=4 ihre Farbpaare verschieden. Abstände <3 sind durch das echte Halbkreuzkomplement verboten. Für zwei Lifts desselben Zentrums ist der gewöhnliche Abstand 11. Das sind **exakt** sämtliche verbleibenden Färbungsbedingungen, mit einer einzigen Verschiebung pro Kante. Umgekehrt erzeugt jede Lösung dieses Quotientenmodells einen echten Code, weil sie alle paarweisen Mindestabstände und die richtige Mächtigkeit besitzt. Dies ist eine vollständige endliche Formulierung, keine Näherung durch punktweise unabhängige lokale Modelle.

Ich habe keinen vollständigen Rechenlauf über die exakten Überdeckungen und dieses verschobene Färbungssystem durchgeführt: Schon 2,36 Milliarden Quotientenvariablen sind für den direkten Volltest nicht sinnvoll. Die stärkere Beschränkung über die volle Periodengruppe ersetzt diese nur, wenn deren Rang bekannt ist; §2 zeigt lediglich, welche kleinen Quotientendimensionen nicht vorkommen können. Es gibt also **kein** Ausschlusszertifikat für alle echten zweimal erweiterbaren Komplemente. Abbruch hier: der Fehlerterm der Projektion auf Fourierenergien ist genau die gemeinsame Phasenkopplung, und der exakte Punktmodelltest braucht eine weitere Symmetrie- oder Strukturreduktion.

## 4. Prüfer und Kontrollen

Alle eigenen Programme und Zertifikate sind im beigelegten ZIP. Der Standardlauf benötigt lediglich Python 3 (Standardbibliothek) und einen C++17-Compiler; **kein** LP-Paket. `run.sh` (POSIX) berechnet die Frequenzbahnen neu, zählt die Skalarproduktnullen für das duale Zertifikat und für sämtliche 320 Quotientenklassen des primalen Zeugen, verifiziert alle Brüche mit `Fraction` und vergleicht die Ausgaben mit Referenzen. Der ganzzahlige DP im C++-Programm ordnet die Komponenten von w den festgelegten λ-Koeffizienten nacheinander zu. Zustand: noch verfügbare Häufigkeiten der w-Werte und aktuelle Skalarproduktsumme modulo 11. Jede verschiedene Permutation wird genau einmal gezählt. Nenner und Zähler passen in 32 Bit (höchstens 11!). Die unabhängige Kontrolle iteriert für die dünnen w die geordneten Positionen der Nichtnullwerte direkt; 55 Vergleiche stimmen exakt. Die vollständige Frequenzabdeckung wird ohne Zufallsfilter aus den Multisets erzeugt. Zusätzlich vergleicht quotient_control.py die verschobenen Färbungsbedingungen mit dem direkten Paarabstand für p=3 (gültiges Beispiel, null Verletzungen) und p=5 (ungültige Farbwahlen, genau 500 Verletzungen in beiden Rechnungen). Der Standardlauf unter gesetztem PYTHONSAFEPATH endet mit Code 0 und identischen Referenzen, in rund fünf Sekunden.

Wegen der großen Datenmenge sind nur die Zertifikate, nicht die komplette 3235×1450-Zähltabelle beigelegt. `./hist` ohne Argument generiert sie vollständig neu; `./hist shift` liefert die 320 Klassen des periodischen Zeugen. Dynamische Programmierung und exakte Zertifikatsprüfung genügen zum Nachvollziehen der beiden Rechnungen. Der numerische Suchlauf war nur ein Hilfsmittel zur Wahl der dualen Multiplikatoren und des primalen Zeugen. Keine Lean-Ausführung.

## Was sich ergibt

1. **Prüfstein mit konkreter Zahl:** Ein Beweis, dass jede einzelne gültige Erweiterung eines Halbkreuzkomplements bei p=11 überwiegend quadratischen Fourierträger hat (im Mittel weniger als 9/25 Energie außerhalb T_Q), würde V1 schließen. Der rein quadratische Fall fällt bereits. Ob eine solche Schranke für echte Phasenfunktionen gilt, ist nicht hergeleitet.
2. **Phasen statt weiterer Zweipunkt-LPs:** Die p Einzelindex-Projektionen aus §1.2 sind zugleich Einheitswurzelfunktionen, auf F gleich und außerhalb F vollständig verschieden. Das ist eine besonders enge Form der fehlenden gemeinsamen Faltungsidentitäten; hier würde ich den nächsten Ansatz beginnen, nicht bei einem weiteren symmetrisierten Zweipunkt-Test.
3. **Periodenquotient mit Verschiebung:** Für p=11 verbleiben nur Quotientendimensionen 4,…,9, bei denen jede Färbungskante genau eine Verschiebung trägt. Diese Form könnte einen exakten Test in kleinen Quotiententypen ermöglichen. Sie ist noch keine Aufzählung aller nichtlinearen Zentren.

