# Gegenlese Pseudolösungen in A_q (ChatGPT)

**Auftrag:** `docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_PSEUDO.md`.  
**Repo:** Justus42/covering-arrays-theory, `main`, ausschließlich lesend.  
**Fixierter Commit:** [`08806caa2b88b81f9b62937aabff093f6038ae30`](https://github.com/Justus42/covering-arrays-theory/commit/08806caa2b88b81f9b62937aabff093f6038ae30).  
**Gegenstand:** [Claude Code, §§1–4.2](https://github.com/Justus42/covering-arrays-theory/blob/08806caa2b88b81f9b62937aabff093f6038ae30/docs/fernziel/claude/R3_TQ_PSEUDOLOESUNGEN_CLAUDECODE.md), Abnahme Nachtrag 19, Nr. 113–116. Kein Statuswechsel durch diese Datei selbst.

## 0. Urteil und vorgeschlagene Abnahme

**Teilfrage 1 besteht; keine Abbruchregel ausgelöst. Nr. 113 und 114 tragen als untere Schranken.** Für q=3,4,5 sind die vier verlangten Originalläufe SHA-256-identisch mit den abgelegten Rohdateien. Zusätzlich habe ich alle LP-Koeffizienten unabhängig durch exakte ganzzahlige Charakterzählung gebildet und die Dualzertifikate exakt rational geprüft (auch q=7). Der Originallauf `lp_bahnen.py 7` erreichte beim Zeilenaufbau mein Zeitlimit 120 s; seine unveränderte Teilausgabe liegt bei. Der unabhängige Lauf für q=7 war vollständig erfolgreich. Die Belegart B wird hier für die exakt nachgewiesenen Aussagen vorgeschlagen, nicht für die numerische Identifikation des exakten LP-Optimums oder asymptotische Vermutungen.

| Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|
| §2.1: jede P-/P+-Pseudolösung liefert einen LP-Punkt | Ja; alle Symmetrien legitim | B |
| §2.1: exakte SDP-LP-Umformung | Ja, wenn `1ᵀY1=δ²` ausdrücklich zugefügt und die gemeinten Nebenbedingungen spezifiziert werden | B nach Präzisierung |
| §2.3: volle LL-Zeilen gegenüber nur parallelen LL-Zeilen | **Allgemein bewiesen**, nicht nur bei q=3,4,5; s. §2 | B |
| Nr. 113, P, q=3,4,5 | Exakte Dualpolynome 42δ+6δ², 720δ+16δ², 13600δ+41δ²; sichere Dezimalwerte unten | B |
| Nr. 113, P, q=7 | Unabhängig exakt geprüft: δ>8329,457 | B |
| Nr. 114, P+, echte W | δ≥4,15,99,8768 für q=3,4,5,7; exakte untere Schranken | B |
| Nr. 114, q=3 genau 4 | Nur untere Schranke hier geprüft; obere Schranke separat nach Nr. 59/CP-SAT | bestehende Belegart für Obergrenze unverändert |
| §2.3: R und P+ gleiche LP-Schwelle q=3,4,5 | Numerisch reproduziert; exakte untere Schranken für beide, kein exaktes primales Optimalitätszertifikat vorgelegt | Messung für Gleichheit; B für Untergrenzen |
| Nr. 115: dünne Familie P | Beweis vollständig, sogar optimal unter nichtnegativen P | B |
| §4.1: dünne Familie P+ | Werte bestätigt; exakte quadratische Gleichungen | B |
| Nr. 116: H1 einschließlich Gleichheit | Beweis vollständig, explizite Rekonstruktion F unten | B |
| Nr. 117 (κ), CP-SAT, Eckenaufstieg, sonstige Konstruktionen | Außerhalb des Auftrags, nicht erneut geprüft | unverändert |
| Asymptotische Behauptung, Grad 2 könne kein ω(A/q²) liefern | Folgt nicht aus vier endlichen Datenpunkten | offen/Vermutung, nicht B |

**Korrektur für die Abnahme:** gerundete Werte nicht als wörtliche exakte untere Schranken ausgeben. Insbesondere 2,765 und 13,197 liegen oberhalb der jeweiligen numerischen LP-Schwelle. Sichere P-Werte: 2,7649 / 13,1966 / 90,3048 / 8329,457. Die Aussage über einen etwa konstanten Faktor ist eine Beobachtung bei vier q, kein Monotonie- oder Asymptotiksatz.

## 1. Relaxation und Symmetrisierung

Schreibe n=q^d=qA, d=q, M=q−1, H=Nullsummenhülle, D={e_i−e_j : i<j}. Eine Form ist ein Element des F_q-linearen Dualraums, dargestellt durch q+1 Koeffizienten modulo einer additiven Konstanten. Fixiere den kanonischen nichttrivialen additiven Charakter χ(t)=exp(2πi Tr(t)/p). Die unnormierte Fouriertransformierte sei F̂(f)=Σ_x F(x)χ(−f(x)).

### 1.1 Direkter Nachweis (ohne eine SDP-Äquivalenz vorauszusetzen)

Für beliebiges zulässiges F setze δ=ΣF, Y=FFᵀ. Es gelten Y⪰FFᵀ, tr Y=||F||², 1ᵀY1=δ². Jede Geradensumme E_v(ℓ) liegt in [0,M]. Die vier Produkte E E′, E(M−E′), (M−E)E′, (M−E)(M−E′) sind nichtnegativ. Nach Linearisierung in Y sind sie affine Bedingungen an F,Y. Bei P+ ist die Spuruntergrenze t(δ)=(1−1/q)A+(1−2/q)δ, ebenfalls affin. Fixiere δ. Die Block-PSD-Bedingung `[1 Fᵀ; F Y]⪰0` und alle übrigen Bedingungen sind konvex.

Die Translationen auf H, Koordinatenpermutationen, globalen Skalierungen aus F_q* und Feldautomorphismen sind Punktpermutationen, die die Menge sämtlicher D-Geraden auf sich abbilden. Bei einer Skalierung oder einem Frobeniusbild einer Richtung wird nur der Geradenparameter umparametrisiert. Die Spur und Summe bleiben unverändert. Damit kann über die endliche Gruppe gemittelt werden. Insbesondere ergibt das Translationsmittel

```
F̄(x) = δ/n,
G(z) = (1/n) Σ_u F(u)F(u+z),   Ȳ(x,y)=G(y−x).
```

Für reelles F ist G gerade; Fourier-Inversion gibt `G(z)=n^−2 Σ_f |F̂(f)|² χ(f(z))`. Die folgenden Symmetrien ersetzen die Energien durch ihre Bahnenmittel `X(f)=avg_g |F̂(g·f)|²`. Es bleiben X≥0, X(0)=δ² und Σ_f X(f)=n||F||². Damit ist der gesuchte LP-Punkt konstruiert, ohne eine Rückrichtung zu einer echten Funktion zu behaupten. Speziell gibt es keine zusätzliche Bedingung, die ein echtes F ausschließt.

### 1.2 Bahnen und Koeffizienten

Die Wahl eines normierten Formenvektors (letzte Koordinate null) ist eine Wahl eines Vertreters modulo Konstanten. Die Wirkung von S_(q+1) vertauscht die Koeffizienten; skalare Faktoren und Galois wirken auf die Werte. Auf den Wertvielfachheiten (n_c) ist somit genau die AΓL(1,q)-Äquivalenz zu verwenden. Die affine Verschiebung der Koeffizienten kommt von der Quotientenrepräsentation, nicht von einer zusätzlichen unzulässigen Symmetrie des Problems. Galois wirkt auf additive Charaktere über die Spurinvarianz. Die Klassifikation nach Multimengen ist vollständig: stimmen die Häufigkeiten nach einer solchen Wertabbildung überein, existiert eine Koordinatenpermutation, die die Vektoren ineinander überführt.

Für eine Formenbahn O setze Z_O(z)=#{f∈O:f(z)=0}. Die nichtnull Werte f(z) sind gleich häufig, da Multiplikation aller Formen mit a∈F_q* die Bahn erhält. Weil Σ_(t≠0)χ(t)=−1,

```
K[O,z] = Σ_(f∈O) χ(f(z)) = (q Z_O(z)−|O|)/(q−1) ∈ Z.
```

Dies ist zugleich eine numerisch robustere Berechnung als die Rundung komplexer bzw. reeller Charakterwerte. Die unabhängige Rechnung benutzt ausschließlich diese ganzzahlige Formel. Punktbahnen unter Koordinatenpermutation, Skalierung und Galois dürfen zur Berechnung von K zusammengefasst werden: K ist unter dieser Wirkung invariant. Die beiden Skripte zählen q=3,4,5,7 jeweils 4,6,14,80 Formenbahnen. Die LL-Paarzeilen vor Vorzeichen und Komplementbedingungen sind 8,15,44,388. Im q=7-Code ist es legitim, den ersten Richtungsvektor festzuhalten und nur die drei Fälle gleicher, einen Index teilender und disjunkter zweiter Richtung zu verwenden.

### 1.3 Geradenpaare, PSD und Präzisierungen

Für ℓ=a+F_q v und ℓ′=b+F_q w ist

```
M(v,w,b−a) = Σ_(s,t∈F_q) G(b−a+tw−sv)
           = q²/n² Σ_(f:v,w∈ker f) X(f) χ(f(b−a)).
```

Die mittlere Geradensumme ist μ=qδ/n=δ/A. Die vier Produkte aus §1.1 ergeben genau M(v,w,b−a)≥0, ≤(q−1)μ, ≥2(q−1)μ−(q−1)². Das letzte rechte Glied ist bei δ≤A(q−1)/2 nichtpositiv und dann redundant.

**Textkorrektur:** `Y⪰FFᵀ` nach der Mittelung erzwingt im Nullmodus nur `X(0)≥δ²`. Für Gleichheit muss man `1ᵀY1=δ²` als eigene aus der festen Summe folgende quadratische Identität einsetzen. Alternativ: alle Produkte mit der Summengleichung. Da die Identität für tatsächliches F gilt, ist sie als Relaxationsbedingung legitim. Für den vollständig spezifizierten SDP (mit dieser Identität) ist auch die Rückrichtung auf Ebene der Momente richtig: definiere F̄ konstant, G mittels inverser Fouriertransformation, Ȳ(x,y)=G(y−x). Die nichttrivialen Fourier-Eigenwerte sind X(f)/n≥0 und der Nullmodus von Ȳ−F̄F̄ᵀ verschwindet. Spur und sämtliche Produktbedingungen folgen aus dem LP. Das ist keine Rückrichtung auf echte Funktionen.

R: Die vier Punkt-Geraden- und die drei Punkt-Punkt-Zeilen entstehen aus den entsprechenden Produktungleichungen mit Punktgrenzen [−1/q,1−1/q]. Die Vorzeichen und rechten Seiten in `lp_schranke.py` stimmen (u=δ/n, μ=δ/A). Z.B. `(F+1/q)(M−E)≥0` liefert `S≤M u+M/q−μ/q`; `(1−1/q−F)(M−E)≥0` liefert `S≥(1−1/q)μ+M u−(1−1/q)M`. Die Diagonalzeile der Punkt-Punkt-Obergrenze wird im Maximierungsprogramm weggelassen; sie entspricht dem exakten Spurziel in R. Das Maximierungsprogramm ist daher jedenfalls eine Relaxation. Für die Gleichheit der angegebenen LP-Schwellen reicht die numerische Maximalspur; eine exakte primale Zertifizierung dieser Schwellen wurde nicht durchgeführt. Auf Ebene tatsächlicher F folgt die Zweiwertigkeit aus der nichtnegativen Summe `Σ(F+1/q)(1−1/q−F)=S(δ)−||F||²`.

## 2. Neuer allgemeiner Beweis: nichtparallele Paare sind redundant

Für jede translationsinvariante G (kein weiterer Spektralsatz notwendig) gilt:

```
M(v,v,c) = q Σ_s G(c−sv),
M(v,w,b) = (1/q) Σ_t M(v,v,b+tw).
```

Denn in der ersten Gleichung nimmt die Differenz der zwei Geradenparameter jeden Wert q-mal an; Einsetzen in die zweite Gleichung gibt unmittelbar die Definition der gemischten Paarzeile. Alle drei LL-Ungleichungen haben für festes δ denselben rechten Grenzwert unabhängig von b,v,w. **Jede gemischte LL-Zeile ist damit das arithmetische Mittel von parallelen LL-Zeilen** und redundant. Dies gilt vor oder nach der Koordinaten- und Formenbahnenmittelung, für alle Primzahlpotenzen und alle δ, sofern jeweils dieselben drei LL-Bedingungen verwendet werden. Die Aussage in §2.3 kann also von Messung auf B angehoben werden.

Die Vereinfachung auf nichtnegative Autokorrelationen und R_v(0)≤(q−1)δ ist im relevanten Fenster ebenfalls korrekt: Die parallele Paarzeile ist R_v(c)/A. Aus X≥0 folgt PSD und |R_v(c)|≤R_v(0); die Obergrenze aller Verschiebungen folgt aus der Nullverschiebung. Die Komplement-Untergrenze ist bei δ≤A(q−1)/2 automatisch erfüllt. Außerhalb dieses Bereiches muss sie beibehalten oder separat begründet werden. Der q=7-Originalcode lässt sie weg; das schwächt das LP nur und ist für die unteren Schranken unbedenklich. Alle geprüften Schwellen liegen in dem Bereich, wo sie redundant ist.

## 3. Rechnungen und exakte Zertifikate

### 3.1 Originalcode und Vergleich

Der Container hat keinen GitHub-Netzzugang. Ich habe daher die aus dem fixierten Commit über GitHub gelesenen Quelltexte lokal bytegenau rekonstruiert und per `git hash-object` gegen die GitHub-Blob-SHAs geprüft. Alle fünf Hashes stimmen:

| Datei | Git-Blob-SHA |
|---|---|
| aq.py | 99f2544c87e8a85e15ee141782ba16e7562d8218 |
| lp_rows.py | 761359794648fede65e808bc275f1441564f7caf |
| lp_schranke.py | d662e298c5b80a9a70be25869d25261c2336b777 |
| zertifikat_typen.py | b851b2deff4a3fba2171d1fbcb08a943cf2cad74 |
| lp_bahnen.py | 966550b4e44e6d8a8e2e5adc5c46cecc2355513b |

Umgebung: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, OPENBLAS_NUM_THREADS=1. Das Repo berichtet SciPy 1.18.1; trotzdem stimmen die vier vollständigen Rohdateien **bytegenau**, nach Vergleich mit `scripts/fernziel/pseudo/roh/SHA256SUMS`:

| Ausgabe | SHA-256 (eigener Lauf = Repo) |
|---|---|
| lp_schranke_q3.txt | 6116a3c8ca0bd5c8d60a8cc30a0d8ce4f7d526ee27035fc86d47f26ab3e1cd3d |
| lp_schranke_q4.txt | 9e193bab498ca3221f59a0a9022671ff3ed3f3f76dd4537d7d283d2bcc22b647 |
| lp_schranke_q5.txt | 17027b557787464da499dd9fd64b07c96187b8d731d52ccfc872a345a226e2a9 |
| zertifikat_typen.txt | da3371c8f354da13d26cb92f8fae52c5c3580f949b0a864ede1ab1a74bfaf91d |

Der fünfte Originallauf (`lp_bahnen.py 7`) wurde nach 120 s abgebrochen, nach Aufbau der Charaktertabelle. Keine vollständige Originallauf-Reproduktion bei q=7; die Teilausgabe ist im Paket. Die unabhängige Implementierung (s. §3.3) liefert die Repo-Zahlen vollständig.

### 3.2 Prüfung des Originalzertifikats

Mit `y=(X_O)_(O≠0)≥0`, Zeilen `Cy≤b0+b1δ+b2δ²` und Zielfunktionskoeffizienten c=|O| genügt λ≥0, `λᵀC≥cᵀ`. Dann gilt für alle δ und jeden zulässigen Punkt

```
n ||F||² ≤ δ² + λᵀ(b0+b1δ+b2δ²).
```

Die Originalskripte ermitteln λ numerisch und rationalisieren mit nichtnegativen Vielfachen von 10^−9 (leichter Aufschlag). Die Prüfung des Koeffizientenvergleichs geschieht mit `Fraction` und ganzzahligen Koeffizienten; auch die Polynomkoeffizienten, Zielkoeffizienten, Endpunkte der Bisektion und ggf. der konkave Scheitel sind rational. Die so ermittelte strikte Negativität auf [0,l] ist ein exaktes Ausschlusszertifikat, unabhängig von numerischer Monotonie des LP-Solvers. Im konvexen Fall genügt das Maximum an den Endpunkten, im konkaven Fall ist zusätzlich der Scheitel zu prüfen. Alle angegebenen Prüfungen sind True. Numerische Bisektion allein ist hingegen kein Nachweis globaler LP-Optimalität.

**Zwei kleinere technische Hinweise:** (i) Die ursprüngliche Charaktertabellenberechnung ist eine Gleitkommasumme mit Rundungsassert, daher für sich genommen keine exakte Ganzzahlkonstruktion; die unabhängige Zählung beseitigt diese Lücke. (ii) Die ausgegebenen Dezimalzahlen sind gewöhnlich gerundet, nicht garantiert abgerundet. Die Originalausgabe `zertifiziert >= 2.7650` ist wörtlich nicht durch das Zertifikat gedeckt; entsprechend für einige andere letzte Stellen. (iii) `neg_on` bzw. `neg` werden nur gedruckt, nicht als Abbruch erzwungen; hier durchgehend True. Empfohlen: assert sowie Ausgabe des genauen Bruchs oder Abrunden auf ein Dezimalraster. (iv) `zertifikat_typen.py` benutzt für ungerades q bei der letzten Punktkoordinate `neg[(-sum)%q]`, also +sum statt −sum. Die ausgewiesenen Hamming-Abstände sind trotzdem korrekt, denn das Negieren der letzten Koordinate ist eine Bijektion und ändert keinen Hamming-Abstand. Für korrekte Punktkoordinaten den doppelten Minusoperator entfernen. Die unabhängige Rechnung verwendet −sum.

### 3.3 Unabhängige exakte Reproduktion

`gegenlese_pseudo.py` bildet die Formenbahnen, die Punktbahnen und die K-Koeffizienten neu. Es verwendet die obige ganzzahlige Zählformel; die q=7-Zeilenbildung benutzt einen Transversal von span(v,w), da die Zeile auf dessen Nebenklassen konstant ist. Für v=e_0−e_q und die drei repräsentativen w genügt x_0=0 (parallel) bzw. x_0=x_1=0 (nichtparallel). Die Zeilenzahlen und LP-Schwellen stimmen mit den Originaldateien überein. Für q=3,4,5 wurden die Dualgewichte mit kleinen Nennern exakt rekonstruiert und **ohne Sicherheitsaufschlag** verifiziert. Für q=7 wird ein inflationsrationalisiertes Zertifikat mit exakten Bruchkoeffizienten geprüft. Die Ausgabe enthält alle nichtnull λ samt Zeilenindex (0-basiert, sortierte eindeutige Paarzeilen, je Zeile die gleichen Vorzeichenreihenfolgen wie der Originalcode), die genauen Polynomkoeffizienten und exakten negativen Maximalwerte.

| q | LP-Schwelle P (numerisch) | LP-Schwelle P+ (numerisch) | sicher nachgewiesen P: δ> | sicher nachgewiesen P+: δ> | ganzzahliges δ für echte W |
|---|---:|---:|---:|---:|---:|
| 3 | 2,76498204 | 3,12898801 | 2,7649 | 3,1289 | ≥4 |
| 4 | 13,19663850 | 14,82041416 | 13,1966 | 14,8204 | ≥15 |
| 5 | 90,30487079 | 98,99415404 | 90,3048 | 98,9941 | ≥99 |
| 7 | 8329,46411103 | 8767,32543955 | 8329,457 | 8767,317 | ≥8768 |

Die Zahlen in den beiden Spalten »sicher« sind exakt als rationale Intervallendpunkte getestet. Für q=3,4,5 gilt sogar die genaue polynomiale Ungleichung für beide P und P+:

| q | exakte obere Schranke für n||F||² |
|---|---|
| 3 | 42δ+6δ² |
| 4 | 720δ+16δ² |
| 5 | 13600δ+41δ² |

Damit ist die positive Nullstelle des jeweiligen Differenzpolynoms eine (nicht nur dezimal) exakt spezifizierte untere Schranke. q=7: unabhängig bewiesene P-Schranke `(4116392408883489/500000000)δ+(104303301623/500000000)δ²`, P+-Schranke `(4142434320920889/500000000)δ+(202547394321/1000000000)δ²`. (Diese beiden Zertifikate sind verschieden; die P+-Grenze stammt vom zweiten.) In der q=7-Rohausgabe sind δ=8329,457 und 8767,317 exakt ausgeschlossen. R ist bei q=7 nicht gerechnet. Bei q=3,4,5 stimmen auch die nur-parallelen Schwellen und die H1-Gegenprobe mit den Originaldaten überein. Die Gleichheit der P+- und R-Schwelle ist numerisch bestätigt, keine exakte primale Zertifizierung verlangt oder vorgenommen.

## 4. Dünne Pseudolösungen (§4.1)

Für jede Primzahlpotenz q≥2 wähle q+1 paarweise verschiedene Punkte `(g_i,h_i)` in F_q². Sie können nicht alle auf einer affinen Geraden liegen, da diese q Punkte hat. Daher sind die drei Vektoren 1,g,h linear unabhängig (dies ist eine symmetrische, lückenlose Begründung; die ursprüngliche Formulierung »sonst wären die g_i verschieden« lässt den Fall konstanten g nicht ausdrücklich erkennen). Der Unterraum

```
U={x: Σx_i=g(x)=h(x)=0}
```

hat Dimension q−2 und Größe B=q^(q−2)=A/q. Jede nichttriviale Differenz von Hamming-Gewicht ≤2 in H ist t(e_i−e_j), t≠0. Gehört sie U an, müssten die gewählten Punktpaare an i,j gleich sein. Widerspruch. Somit hat U Mindestabstand mindestens 3, insbesondere liegt auf keiner D-Geraden mehr als ein U-Punkt.

Setze M=q−1, N=(B−1)/M (ganzzahlig, auch q=2), w=√M. N+1≤B, 0≤w≤M. Belege N Punkte mit M, einen weiteren mit w, alle anderen mit 0. Jede Geradensumme ist 0,w oder M. Die Norm ist `N M²+w²=M B=(1−1/q)A`; die Summe ist `δ=NM+w=B−1+√M`. Damit ist Nr. 115 bewiesen, einschließlich q=2 (wo U={0}).

**Verstärkung:** Dies ist die optimale Summe unter allen nichtnegativen Pseudolösungen P, nicht bloß unter dünnen. Denn aus Nichtnegativität und Geradenkappung folgt für jeden Punkt F(x)≤M. Bei vorgegebener Summe δ ist die maximal mögliche Quadratsumme unter 0≤F(x)≤M gleich `j M²+r²`, δ=jM+r, 0≤r<M. Beweis: Verschiebe Masse zwischen zwei partiellen Werten zu einem Randwert, ohne die Summe zu ändern und ohne die Quadratsumme zu verkleinern; iteriere. Um MB zu erreichen, sind mindestens N volle M-Einheiten und ein Rest √M nötig. Die Konstruktion erreicht das Maximum mit erlaubtem Träger. Für q=2 ist dies einfach δ≥1. Für q>2 liegt δ>A/q. Negative Werte sind also für eine Pseudolösung im kleineren Fenster tatsächlich notwendig.

P+: Auf jedem Intervall δ=jM+r wird die Normbedingung zu `r²−t1 r+jM²−t0−t1 jM≥0`, mit t0=(1−1/q)A und t1=1−2/q. Der erste volle Rand jM, an dem die Normbedingung erfüllt ist, wird durch den linearen Ausdruck `j(M²−t1 M)−t0` bestimmt. Auf vorherigen Intervallen bleiben beide Endpunkte negativ und damit das ganze konvexe Differenzpolynom negativ. Das letzte Intervall hat genau eine positive Nullstelle (oder Randgleichheit); die Kapazität U reicht in allen vier Fällen. Die exakten Polynome und Dezimalwerte werden von `duenne_pplus.py` ausgegeben; die Werte 3,808; 20; 147,54; 19079,09 sind bestätigt.

## 5. H1 (§4.2), einschließlich Gleichheit

Voraussetzung: für jede nichttriviale Form mit m(f)≥2 verschwindet F̂(f). Wegen q+1 Koeffizienten in q Werten ist m≥1 für alle Formen. Die Nullform hat m=k und wird separat behandelt. Für verschiedene D-Richtungen v,w ist die Ebene U_vw=span(v,w) zweidimensional. Jede Form in ihrem Annihilator hat mindestens zwei Kollisionen. Also ist die Summe von F auf jeder affinen U_vw-Ebene konstant `σ=δ/q^(d−2)`. Dies folgt durch Fourier-Inversion auf dem Quotienten H/U_vw.

Für festes v und irgendein w≠v enthält jede solche Ebene q parallele v-Geraden. Deren Summen sind nichtnegativ und haben Gesamtsumme σ. Folglich ist die Summe ihrer Quadrate höchstens σ², mit Gleichheit genau dann, wenn höchstens eine positiv ist. Die q^(d−2) Ebenen partitionieren alle v-Geraden, also `||E_v||²≤δ²/q^(d−2)`.

Parseval auf H/F_qv gibt `Σ_(f∈v⊥)|F̂(f)|²=q^(d−1)||E_v||²`. Jede nichttriviale Form mit m=1 wird genau einmal erfasst; die Nullform k-mal. Daher

```
n||F||² = δ² + Σ_v (A||E_v||²−δ²)
         ≤ δ²[1+k(q−1)].
```

Für P ist `n||F||²≥(q−1)A²`, also δ≥A√((q−1)/(1+k(q−1))). Für P+ ergibt dieselbe Ungleichung zusätzlich die stärkere implizite quadratische Bedingung mit t1δ. Der angegebene Gleichheitsfall bezieht sich auf P.

**Explizite Gleichheitskonstruktion** (ersetzt den knappen Kompatibilitätssatz in §4.2): Für jede Richtung v=e_i−e_j existiert eine Form f_v, deren q+1 Koeffizienten alle q Werte benutzen und nur an i,j den gleichen Wert haben. Somit m(f_v)=1 und f_v(w)≠0 für alle anderen Richtungen w. Wähle beliebige a_v∈F_q und setze

```
e=q sqrt((q−1)/(1+k(q−1))),
F(x)=(e/q)[ Σ_v 1_{f_v(x)=a_v} − (k−1)/q ].
```

Für eine Gerade der Richtung v ist der v-Indikator konstant; jeder andere Indikator hat auf der Gerade genau eine Eins, weil f_w(v)≠0. Durch den konstanten Term werden diese k−1 Beiträge exakt aufgehoben. Somit `E_v(ℓ)=e 1_{f_v(ℓ)=a_v}`. Alle E liegen in [0,q−1]: für q≥3 ist e²<q²/k=2q/(q+1)<2, und für q=2 ist e=1. Die Fourier-Stütze jeder Indikatorfunktion liegt auf den Vielfachen von f_v, also auf Null und m=1. Ferner δ=eA/q, und je v gibt es A/q Geraden mit E=e; damit `||E_v||²=e² A/q=δ²/q^(d−2)`. Alle Abschätzungen sind Gleichheiten, die Norm ist genau (1−1/q)A. Dies liefert H1 einschließlich Gleichheit für alle Primzahlpotenzen q≥2, unabhängig von den a_v. Die q=3,4,5-Gegenprobe im LP stimmt numerisch mit dem exakten Ausdruck überein.

Nr. 78: Seine ursprüngliche Abschätzung benutzt `Σ_(v) A||E_v||²≥n||F||²` und `||E_v||²≤Mδ`. Wird die Nullform mitgezählt, ist die erste Ungleichung sogar strikt für δ>0 und k>1, weil die Nullform k-mal gezählt wird; ebenso müssen für Gleichheit alle nichttrivialen Formen auf m=1 liegen. H1 zeigt die deutlich stärkere Schranke bei dieser speziellen Stütze. `δ_H>A/k` für q≥2. Die Schlussfolgerung »Nr. 78 ist nie scharf« gilt damit; die asymptotische Größe δ_H~√2 A/q ist richtig. Die Aussage über m≥2 bei δ<A/q folgt ebenfalls.

## 6. Reproduktion und Lieferumfang

Kein Repository-Write. Die Markdown-Datei ist zur Ablage unter `docs/fernziel/` bestimmt. Im Begleit-ZIP:

- `original/`: fünf hashgeprüfte Originalskripte und ihre vier kompletten, unveränderten Ausgaben; `lp_bahnen_q7.txt` ist die unveränderte Teilausgabe des Timeouts.
- `gegenlese_pseudo.py`, `roh_q345.txt`, `roh_q7.txt`: unabhängiger Code und unveränderte vollständige Ausgaben.
- `duenne_pplus.py`, `roh_duenne_pplus.txt`: unabhängige Kontrolle der dünnen P+-Werte.
- `SHA256SUMS`: Prüfsummen aller gelieferten Dateien (außer der Prüfsummendatei selbst).

Befehle (stdout und stderr gemeinsam in Rohdatei):

```sh
export OPENBLAS_NUM_THREADS=1
cd original
for q in 3 4 5; do python lp_schranke.py "$q" > "lp_schranke_q$q.txt" 2>&1; done
python zertifikat_typen.py > zertifikat_typen.txt 2>&1
# Der Lauf mit 120-s-Timeout wurde abgebrochen:
python lp_bahnen.py 7 > lp_bahnen_q7.txt 2>&1
cd ..
python gegenlese_pseudo.py 3 4 5 > roh_q345.txt 2>&1
python gegenlese_pseudo.py 7 > roh_q7.txt 2>&1
python duenne_pplus.py > roh_duenne_pplus.txt 2>&1
```

**Schluss:** Die endlichen unteren Schranken Nr. 113/114 sind belastbar; die Gleichheit der vollen und parallelen LL-Relaxation ist jetzt ein allgemeiner Satz. Keine Aussage über die asymptotische Stärke des Grad-2-Programms folgt allein aus den vier q. Der nächste Lauf kann wegen §2 die gemischten Paare vollständig weglassen. Die Belegart-Änderung sollte die obigen Rundungskorrekturen und die präzise Momentensummenbedingung einschließen.

## Anhang A: unabhängiger Code (unverändert)

### gegenlese_pseudo.py

```python
#!/usr/bin/env python3
"""Independent reproduction of the pinned repo's LP and certificate-type scripts.
Exact character sums by counting zero field values; no floating point in verification.
Run: python gegenlese_pseudo.py 3 4 5 7
"""
import sys, time
from fractions import Fraction as Fr
import numpy as np
import scipy
from scipy.optimize import linprog

class Field:
    def __init__(self,q):
        self.q=q
        self.add=np.array([[a^b if q==4 else (a+b)%q for b in range(q)] for a in range(q)])
        def mul(a,b):
            if q!=4: return a*b%q
            c=0
            while b:
                if b&1: c^=a
                b>>=1; a<<=1
                if a&4: a^=7
            return c
        self.mul=np.array([[mul(a,b) for b in range(q)] for a in range(q)])
        self.neg=np.array([next(b for b in range(q) if self.add[a,b]==0) for a in range(q)])
        g=[np.arange(q)]
        if q==4: g.append(self.mul[np.arange(q),np.arange(q)])
        self.scal=[self.mul[a,h] for h in g for a in range(1,q)]
        self.aff=[self.add[h,b] for h in self.scal for b in range(q)]
        self.chi=np.array([1.,1.,-1.,-1.]) if q==4 else np.cos(2*np.pi*np.arange(q)/q)

class Model:
    def __init__(self,q):
        self.q=q; self.F=F=Field(q); self.n=n=q**q; self.A=q**(q-1); self.k=q*(q+1)//2
        self.pw=q**np.arange(q); idx=np.arange(n)
        self.P=(idx[:,None]//self.pw)%q
        self.pairs=[(i,j) for i in range(q+1) for j in range(i+1,q+1)]
        self.dirs=[self.vec(i,j) for i,j in self.pairs]
        # For q<=5 reproduce first-seen orbit order; q7 sorted keys as lp_bahnen.py.
        fullforms=np.column_stack([self.P,np.zeros(n,dtype=int)])
        fk=self.keys(fullforms,F.aff)
        vals,first,lab=np.unique(fk,return_index=True,return_inverse=True)
        order=np.argsort(first) if q<=5 else np.arange(len(first))
        self.label=np.argsort(order)[lab]; self.reps=first[order]
        self.size=np.bincount(self.label); self.zero=int(self.label[0]); self.other=np.flatnonzero(np.arange(len(first))!=self.zero)
        self.m=np.array([sum(int(c)*(int(c)-1)//2 for c in np.bincount(fullforms[r],minlength=q)) for r in self.reps])
        assert self.zero==0
        # Point orbit compression: a character sum is invariant under the point action.
        fp=self.full(self.P); pk=self.keys(fp,F.scal)
        _,zrep,self.plabel=np.unique(pk,return_index=True,return_inverse=True)
        K=[]; dif=0.
        for r in zrep:
            val=np.zeros(n,dtype=int)
            for i in range(q): val=F.add[val,F.mul[self.P[:,i],self.P[r,i]]]
            z=np.bincount(self.label[val==0],minlength=len(self.size)); num=q*z-self.size
            assert np.all(num%(q-1)==0)
            row=num//(q-1); K.append(row)
            # Comparison with the repo's real-character sum rounding.
            if q<=5:
                approx=np.bincount(self.label,weights=F.chi[val],minlength=len(self.size))
                dif=max(dif,float(np.max(np.abs(approx-row))))
        self.K=np.array(K,dtype=np.int64).T
        self.max_character_error=dif
    def keys(self,X,maps):
        cnt=np.stack([(X==i).sum(axis=1) for i in range(self.q)],axis=1)
        base=(self.q+2)**np.arange(self.q)[::-1]
        k=None
        for m in maps:
            cur=(cnt[:,np.argsort(m)]*base).sum(axis=1)
            k=cur if k is None else np.minimum(k,cur)
        return k
    def full(self,X):
        s=np.zeros(len(X),dtype=int)
        for i in range(self.q): s=self.F.add[s,X[:,i]]
        return np.column_stack([X,self.F.neg[s]])
    def vec(self,i,j):
        v=np.zeros(self.q,dtype=int)
        if i<self.q: v[i]=1
        if j<self.q: v[j]=self.F.neg[1]
        return v
    def ix(self,X): return (X*self.pw).sum(axis=-1)
    def row_data(self):
        q=self.q; F=self.F; n=self.n; K=self.K; P=self.P; v=self.dirs[0]
        if q<=5:
            ws=self.dirs; ids=np.arange(n)
        else:
            # All first directions are equivalent; three stabilizer orbits of second direction.
            v=self.vec(0,q); ws=[v,self.vec(0,1),self.vec(1,2)]
        LL=[]; PL=[]; rep={}
        for wi,w in enumerate(ws):
            if q==7:
                # Choose a transversal of span(v,w); pair row is constant on its cosets.
                pts=P[(P[:,0]==0)&((P[:,1]==0) if wi else True)]
            else: pts=P
            S=np.zeros((len(self.size),len(pts)),dtype=np.int64)
            for s in range(q):
                for t in range(q):
                    u=F.add[F.mul[t,w],F.neg[F.mul[s,v]]]
                    S+=K[:,self.plabel[self.ix(F.add[pts,u])]]
            LL.append(np.unique(S.T,axis=0))
            if q<=5:
                for b,row in enumerate(S.T):
                    key=tuple(row[1:]);
                    if key not in rep:
                        X=self.full(F.mul[np.arange(q)[:,None],v]); Y=self.full(F.add[P[b],F.mul[np.arange(q)[:,None],w]])
                        rep[key]=(self.pairs[wi],int(np.min((X[:,None,:]!=Y[None,:,:]).sum(axis=2))))
                T=np.zeros_like(S)
                for t in range(q): T+=K[:,self.plabel[self.ix(F.add[P,F.mul[t,w]])]]
                PL.append(np.unique(T.T,axis=0))
        self.rep=rep
        return {'LL':np.unique(np.concatenate(LL),axis=0),'parallel':LL[0],
                'PL':np.unique(np.concatenate(PL),axis=0) if PL else [],'PP':np.unique(K.T,axis=0)}

def build(a,R,kinds,complement=True):
    q=Fr(a.q); A=a.A; Q=a.n**2; rows=[]
    def add(r,s,b0,b1,name):
        rows.append((s*r[1:],Fr(b0),Fr(b1),Fr(-s*int(r[0])),name))
    for kind in kinds:
        for r in R[kind]:
            if kind in ('LL','parallel'):
                add(r,1,0,Q*(q-1)/A,'LL<=(q-1)mu'); add(r,-1,0,0,'LL>=0')
                if complement: add(r,-1,Q*(q-1)**2,-Q*2*(q-1)/A,'LL>=2mu')
            elif kind=='PL':
                add(r,-1,0,Q/(q*A),'PL>=-mu/q'); add(r,1,0,Q*(1-1/q)/A,'PL<=...')
                add(r,1,Q*(q-1)/q,Q*((q-1)/a.n-1/(q*A)),'PL<=...')
                add(r,-1,Q*(1-1/q)*(q-1),-Q*((1-1/q)/A+(q-1)/a.n),'PL>=...')
            elif kind=='PP':
                if np.array_equal(r[1:],a.size[1:]): continue
                add(r,-1,Q/q**2,Q*2/(q*a.n),'PP>=...')
                add(r,-1,Q*(1-1/q)**2,-Q*2*(1-1/q)/a.n,'PP>=...')
                add(r,1,Q*(1/q)*(1-1/q),Q*(1-2/q)/a.n,'PP<=...')
    return rows

def solve(a,rows,d,mask=None):
    c=a.size[1:].astype(float); C=np.array([r[0] for r in rows],float)
    D=Fr(float(d)); b=np.array([float(r[1]+r[2]*D+r[3]*D**2) for r in rows])
    if mask is not None: c=c[mask]; C=C[:,mask]
    s=linprog(-c,A_ub=C,b_ub=b,bounds=(0,None),method='highs')
    if not s.success: return None,s
    return (d*d+c@s.x)/a.n,s

def threshold(a,rows,target,mask=None):
    lo=0.;hi=float(a.A)
    for _ in range(60):
        m=(lo+hi)/2; v,_=solve(a,rows,m,mask)
        if v is not None and v>=target(m)-1e-9: hi=m
        else:lo=m
    return hi

def exact_check(a,rows,lam,plus,claimed):
    # First recover small exact rational multipliers. If that does not work,
    # use the repo's inflated 1e-9-grid rationalization, checked without floats.
    candidates=[('small rational',[Fr(float(max(l,0))).limit_denominator(10**7) for l in lam]),
                ('inflated grid',[Fr(int(round(max(l,0)*1.000001*10**9)),10**9) for l in lam])]
    for label,L in candidates:
        agg=[sum(l*int(r[0][j]) for l,r in zip(L,rows) if l) for j in range(len(a.size)-1)]
        if not (all(l>=0 for l in L) and all(z>=int(c) for z,c in zip(agg,a.size[1:]))): continue
        cs=[sum(l*r[i] for l,r in zip(L,rows) if l)+(i==3) for i in (1,2,3)]
        t0=Fr(a.q-1,a.q)*a.A*a.n; t1=Fr(a.q-2,a.q)*a.n if plus else 0
        p=lambda d:cs[0]-t0+(cs[1]-t1)*d+cs[2]*d*d
        # Exact closed interval verification, not a floating-root claim.
        pts=[Fr(0),claimed]
        if cs[2]<0:
            v=-(cs[1]-t1)/(2*cs[2])
            if 0<v<claimed: pts.append(v)
        ok=all(p(d)<0 for d in pts)
        print('  certificate:',label,'nonnegative and dominates: True; coeffs:',*[str(x) for x in cs],flush=True)
        print('  exact interval [0,%s]: %s; max checked polynomial = %s'%(claimed,ok,max(p(d) for d in pts)),flush=True)
        print('  nonzero multipliers (0-based row, fraction):',[(i,str(l)) for i,l in enumerate(L) if l],flush=True)
        assert ok
        return cs
    raise RuntimeError('No valid rational dual')

def main(q):
    a=Model(q); R=a.row_data(); print('\nq=%d n=%d A=%d k=%d orbits=%d point_orbits=%d'%(q,a.n,a.A,a.k,len(a.size),a.K.shape[1]),flush=True)
    print('orbit (size,m):',list(zip(a.size.tolist(),a.m.tolist())),flush=True)
    if q<=5: print('max character sum float error:',a.max_character_error,flush=True)
    print('LL distinct rows:',len(R['LL']),'parallel:',len(R['parallel']),flush=True)
    t0=(1-1/q)*a.A; tp=lambda d:t0+(1-2/q)*d
    claims={3:('2.765' if False else '2.7649','3.1289'),4:('13.1966','14.8204'),5:('90.3048','98.9941'),7:('8329.457','8767.317')}
    for label,kinds,target,plus in [('P',('LL',),lambda d:t0,False),('P+',('LL',),tp,True)]+([('R',('LL','PL','PP'),tp,True)] if q<=5 else []):
        rows=build(a,R,kinds,complement=q<=5); th=threshold(a,rows,target)
        print('[%s] rows=%d threshold=%.8f'%(label,len(rows),th),flush=True)
        _,s=solve(a,rows,th*(1-1e-4)); lam=-s.ineqlin.marginals
        exact_check(a,rows,lam,plus,Fr(claims[q][int(plus)]))
        if label=='P' and q<=5:
            print('  certificate row types:')
            for i in np.flatnonzero(lam>1e-9):
                r=rows[i]; key=tuple(r[0] if r[4].startswith('LL<=') else -r[0]); w,dist=a.rep[key]
                print('    lam=%.5f %s w=%s dist=%d'%(lam[i],r[4],w,dist))
            par=build(a,R,('parallel',)); print('  parallel-only threshold=%.8f'%threshold(a,par,target))
            mask=a.m[1:]==1; print('  m<=1 threshold=%.8f; H1=%.8f'%(threshold(a,rows,target,mask),a.A*np.sqrt((q-1)/(1+a.k*(q-1)))))
    print('thin delta = %.8f'%(a.A/q-1+np.sqrt(q-1)),flush=True)

if __name__=='__main__':
    print('Python',sys.version.split()[0],'numpy',np.__version__,'scipy',scipy.__version__,flush=True)
    for q in map(int,sys.argv[1:] or [3,4,5]): main(q)
```

### duenne_pplus.py

```python
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
for q in (3,4,5,7):
    A=q**(q-1); M=q-1; t0=F(q-1,q)*A; t1=F(q-2,q)
    N=0
    while N*M*M < t0+t1*N*M: N+=1
    N-=1
    # N saturated points and one residual point r: r^2 - t1*r + N*M^2-t0-t1*N*M=0
    c=N*M*M-t0-t1*N*M
    assert c<0 and M*M-t1*M+c>=0
    disc=t1*t1-4*c
    with localcontext() as ctx:
        ctx.prec=35
        dec=lambda x:D(x.numerator)/D(x.denominator)
        r=(dec(t1)+dec(disc).sqrt())/2
        print(f'q={q}: N={N}, polynomial r^2 - ({t1})r + ({c}), delta={D(N*M)+r:.10f}, support_capacity={q**(q-2)}')
    assert N+1<=q**(q-2)
```

## Anhang B: unabhängige Rohausgaben (unverändert)

### roh_q345.txt

```text
Python 3.13.5 numpy 2.3.5 scipy 1.17.0

q=3 n=27 A=9 k=6 orbits=4 point_orbits=4
orbit (size,m): [(1, 6), (8, 3), (6, 2), (12, 1)]
max character sum float error: 8.881784197001252e-16
LL distinct rows: 8 parallel: 4
[P] rows=24 threshold=2.76498204
  certificate: small rational nonnegative and dominates: True; coeffs: 0 42 6
  exact interval [0,27649/10000]: True; max checked polynomial = -308397/50000000
  nonzero multipliers (0-based row, fraction): [(4, '2/9'), (16, '16/27'), (21, '7/27')]
  certificate row types:
    lam=0.22222 LL>=0 w=(0, 1) dist=2
    lam=0.59259 LL>=0 w=(0, 1) dist=2
    lam=0.25926 LL<=(q-1)mu w=(0, 1) dist=0
  parallel-only threshold=2.76498204
  m<=1 threshold=3.53009043; H1=3.53009043
[P+] rows=24 threshold=3.12898801
  certificate: small rational nonnegative and dominates: True; coeffs: 0 42 6
  exact interval [0,31289/10000]: True; max checked polynomial = -310437/50000000
  nonzero multipliers (0-based row, fraction): [(4, '2/9'), (16, '16/27'), (21, '7/27')]
[R] rows=49 threshold=3.12898801
  certificate: small rational nonnegative and dominates: True; coeffs: 0 42 6
  exact interval [0,31289/10000]: True; max checked polynomial = -310437/50000000
  nonzero multipliers (0-based row, fraction): [(4, '2/9'), (16, '16/27'), (37, '7/9')]
thin delta = 3.41421356

q=4 n=256 A=64 k=10 orbits=6 point_orbits=6
orbit (size,m): [(1, 10), (15, 6), (30, 4), (60, 3), (90, 2), (60, 1)]
max character sum float error: 0.0
LL distinct rows: 15 parallel: 7
[P] rows=45 threshold=13.19663850
  certificate: small rational nonnegative and dominates: True; coeffs: 0 720 16
  exact interval [0,65983/5000]: True; max checked polynomial = -68711/1562500
  nonzero multipliers (0-based row, fraction): [(1, '15/32'), (25, '15/64'), (37, '15/32'), (42, '15/64')]
  certificate row types:
    lam=0.46875 LL>=0 w=(0, 1) dist=4
    lam=0.23438 LL>=0 w=(0, 1) dist=2
    lam=0.46875 LL>=0 w=(0, 1) dist=2
    lam=0.23438 LL<=(q-1)mu w=(0, 1) dist=0
  parallel-only threshold=13.19663850
  m<=1 threshold=19.90947254; H1=19.90947254
[P+] rows=45 threshold=14.82041416
  certificate: small rational nonnegative and dominates: True; coeffs: 0 720 16
  exact interval [0,37051/2500]: True; max checked polynomial = -5899/390625
  nonzero multipliers (0-based row, fraction): [(1, '15/32'), (25, '15/64'), (37, '15/32'), (42, '15/64')]
[R] rows=88 threshold=14.82041416
  certificate: small rational nonnegative and dominates: True; coeffs: 0 720 16
  exact interval [0,37051/2500]: True; max checked polynomial = -5899/390625
  nonzero multipliers (0-based row, fraction): [(1, '15/32'), (25, '15/64'), (37, '15/32'), (42, '15/64')]
thin delta = 16.73205081

q=5 n=3125 A=625 k=15 orbits=14 point_orbits=14
orbit (size,m): [(1, 15), (24, 10), (60, 7), (120, 6), (60, 6), (40, 6), (240, 4), (240, 4), (240, 4), (480, 3), (180, 3), (720, 2), (360, 2), (360, 1)]
max character sum float error: 2.4158453015843406e-13
LL distinct rows: 44 parallel: 20
[P] rows=132 threshold=90.30487079
  certificate: small rational nonnegative and dominates: True; coeffs: 0 13600 41
  exact interval [0,112881/1250]: True; max checked polynomial = -2323399/1562500
  nonzero multipliers (0-based row, fraction): [(4, '42/625'), (13, '72/625'), (19, '54/125'), (22, '48/625'), (25, '24/625'), (28, '24/625'), (76, '288/625'), (112, '168/625'), (124, '8/25'), (129, '136/625')]
  certificate row types:
    lam=0.06720 LL>=0 w=(0, 1) dist=5
    lam=0.11520 LL>=0 w=(0, 1) dist=5
    lam=0.43200 LL>=0 w=(0, 1) dist=5
    lam=0.07680 LL>=0 w=(0, 1) dist=5
    lam=0.03840 LL>=0 w=(0, 1) dist=4
    lam=0.03840 LL>=0 w=(0, 1) dist=4
    lam=0.46080 LL>=0 w=(0, 1) dist=4
    lam=0.26880 LL>=0 w=(0, 1) dist=2
    lam=0.32000 LL>=0 w=(0, 1) dist=2
    lam=0.21760 LL<=(q-1)mu w=(0, 1) dist=0
  parallel-only threshold=90.30487079
  m<=1 threshold=160.04609992; H1=160.04609992
[P+] rows=132 threshold=98.99415404
  certificate: small rational nonnegative and dominates: True; coeffs: 0 13600 41
  exact interval [0,989941/10000]: True; max checked polynomial = -107227279/100000000
  nonzero multipliers (0-based row, fraction): [(4, '42/625'), (13, '72/625'), (19, '54/125'), (22, '48/625'), (25, '24/625'), (28, '24/625'), (76, '288/625'), (112, '168/625'), (124, '8/25'), (129, '136/625')]
[R] rows=251 threshold=98.99415404
  certificate: small rational nonnegative and dominates: True; coeffs: 0 13600 41
  exact interval [0,989941/10000]: True; max checked polynomial = -107227279/100000000
  nonzero multipliers (0-based row, fraction): [(4, '6/625'), (7, '72/625'), (19, '306/625'), (22, '48/625'), (25, '24/625'), (28, '24/625'), (76, '288/625'), (112, '168/625'), (124, '8/25'), (129, '136/625')]
thin delta = 126.00000000
```

### roh_q7.txt

```text
Python 3.13.5 numpy 2.3.5 scipy 1.17.0

q=7 n=823543 A=117649 k=28 orbits=80 point_orbits=80
orbit (size,m): [(1, 28), (48, 21), (168, 16), (336, 13), (210, 12), (336, 15), (1008, 11), (1680, 9), (1680, 9), (1008, 11), (168, 15), (1008, 11), (2520, 8), (3360, 7), (1260, 8), (1680, 9), (1680, 7), (336, 15), (1008, 11), (1680, 9), (1680, 9), (1008, 11), (2016, 10), (5040, 7), (6720, 6), (5040, 7), (2016, 10), (5040, 7), (10080, 5), (10080, 5), (5040, 7), (6720, 6), (10080, 5), (3360, 6), (5040, 7), (2520, 8), (3360, 7), (5040, 7), (10080, 5), (10080, 5), (10080, 5), (7560, 4), (3360, 6), (672, 10), (5040, 7), (6720, 6), (5040, 7), (2016, 10), (10080, 5), (10080, 5), (5040, 7), (10080, 5), (6720, 6), (5040, 7), (10080, 6), (20160, 4), (20160, 4), (10080, 6), (20160, 4), (30240, 3), (20160, 4), (20160, 4), (20160, 4), (5040, 6), (20160, 4), (30240, 3), (20160, 4), (10080, 5), (30240, 3), (15120, 3), (20160, 4), (5040, 4), (20160, 4), (30240, 3), (15120, 3), (40320, 3), (60480, 2), (60480, 2), (30240, 2), (20160, 1)]
LL distinct rows: 388 parallel: 160
[P] rows=776 threshold=8329.46411103
  certificate: inflated grid nonnegative and dominates: True; coeffs: 0 4116392408883489/500000000 104303301623/500000000
  exact interval [0,8329457/1000]: True; max checked polynomial = -208638387759027073/500000000000000
  nonzero multipliers (0-based row, fraction): [(31, '23889637/1000000000'), (51, '715186631/1000000000'), (121, '17421369/62500000'), (129, '71442189/1000000000'), (131, '565355369/1000000000'), (135, '619221/1000000000'), (423, '125519557/500000000'), (431, '5274501/31250000'), (435, '2284041/15625000'), (455, '71258243/500000000'), (465, '33613423/100000000'), (477, '849325173/1000000000'), (489, '175758419/1000000000'), (647, '43013339/1000000000'), (661, '31802507/1000000000'), (763, '337550671/500000000'), (774, '238018763/1000000000')]
[P+] rows=776 threshold=8767.32543955
  certificate: inflated grid nonnegative and dominates: True; coeffs: 0 4142434320920889/500000000 202547394321/1000000000
  exact interval [0,8767317/1000]: True; max checked polynomial = -6809490052814213031/1000000000000000
  nonzero multipliers (0-based row, fraction): [(31, '1756741/31250000'), (51, '333182967/500000000'), (121, '236076533/1000000000'), (129, '17913553/1000000000'), (131, '318064989/500000000'), (135, '7800029/500000000'), (423, '323994079/1000000000'), (431, '70366397/500000000'), (455, '19714567/200000000'), (465, '280395153/1000000000'), (477, '194765007/200000000'), (489, '1842377/20000000'), (647, '81742499/1000000000'), (661, '45630629/500000000'), (763, '641792421/1000000000'), (774, '239524563/1000000000')]
thin delta = 16808.44948974
```

### roh_duenne_pplus.txt

```text
q=3: N=1, polynomial r^2 - (1/3)r + (-8/3), delta=3.8081429670, support_capacity=3
q=4: N=6, polynomial r^2 - (1/2)r + (-3), delta=20.0000000000, support_capacity=16
q=5: N=36, polynomial r^2 - (3/5)r + (-52/5), delta=147.5388269481, support_capacity=125
q=7: N=3179, polynomial r^2 - (5/7)r + (-156/7), delta=19079.0914078799, support_capacity=16807
```

## Anhang C: Original-Rohausgaben (unverändert)

### lp_schranke_q3.txt

```text
q=3 d=3 A=9 k=6 Formenbahnen=4
Bahnen (Groesse, m): [(1, 6), (8, 3), (6, 2), (12, 1)]
Nr. 78 fuer P: delta >= A/k = 3/2 = 1.5000
Nr. 78 fuer P+/echt: delta >= 18/11 = 1.6364

[P] Zeilen=24  LP-Schwelle delta* = 2.764982
  Dualschranke  q^d*E X <= 0 + 42 d + 6 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 2.764980]  (Endpunkte True, Leitkoeffizient 6)

[P+] Zeilen=24  LP-Schwelle delta* = 3.128988
  Dualschranke  q^d*E X <= 0 + 42 d + 6 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 3.128985]  (Endpunkte True, Leitkoeffizient 6)

[R] Zeilen=49  LP-Schwelle delta* = 3.128988
  Dualschranke  q^d*E X <= 0 + 42 d + 6 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 3.128985]  (Endpunkte True, Leitkoeffizient 6)

Zusammenfassung q=3: A/k=1.5000  P: LP 2.7650 (zertifiziert >= 2.7650)  P+: LP 3.1290 (zertifiziert >= 3.1290)  R: LP 3.1290 (zertifiziert >= 3.1290)

[P] Optimum an delta = 2.76498: E X = 6.0000; Energie je Bahn (m, |O|, Anteil):
   O=0: m=6 Anteil 0.0472
   O=1: m=3 |O|=8 X=4.4724 Anteil 0.2209 (X/delta^2=0.5850)
   O=2: m=2 |O|=6 X=4.4724 Anteil 0.1656 (X/delta^2=0.5850)
   O=3: m=1 |O|=12 X=7.6451 Anteil 0.5663 (X/delta^2=1.0000)

[R] Optimum an delta = 3.12899: E X = 7.0430; Energie je Bahn (m, |O|, Anteil):
   O=0: m=6 Anteil 0.0515
   O=1: m=3 |O|=8 X=4.4917 Anteil 0.1890 (X/delta^2=0.4588)
   O=2: m=2 |O|=6 X=4.4917 Anteil 0.1417 (X/delta^2=0.4588)
   O=3: m=1 |O|=12 X=9.7906 Anteil 0.6178 (X/delta^2=1.0000)
  P: delta=   1.3825  max E X = 1.9113  Ziel 6.0000
  P: delta=   2.7650  max E X = 6.0000  Ziel 6.0000
  P: delta=   4.1475  max E X = 10.2742  Ziel 6.0000
  P: delta=   5.5300  max E X = 15.3978  Ziel 6.0000
  P: delta=   6.9125  max E X = 18.8013  Ziel 6.0000
  P: delta=   8.2949  max E X = 20.4379  Ziel 6.0000
```

### lp_schranke_q4.txt

```text
q=4 d=4 A=64 k=10 Formenbahnen=6
Bahnen (Groesse, m): [(1, 10), (15, 6), (30, 4), (60, 3), (90, 2), (60, 1)]
Nr. 78 fuer P: delta >= A/k = 32/5 = 6.4000
Nr. 78 fuer P+/echt: delta >= 48/7 = 6.8571

[P] Zeilen=45  LP-Schwelle delta* = 13.196638
  Dualschranke  q^d*E X <= 0 + 720.001 d + 16 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 13.196628]  (Endpunkte True, Leitkoeffizient 16)

[P+] Zeilen=45  LP-Schwelle delta* = 14.820414
  Dualschranke  q^d*E X <= 0 + 720.001 d + 16 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 14.820401]  (Endpunkte True, Leitkoeffizient 16)

[R] Zeilen=88  LP-Schwelle delta* = 14.820414
  Dualschranke  q^d*E X <= 0 + 720.001 d + 16 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 14.820401]  (Endpunkte True, Leitkoeffizient 16)

Zusammenfassung q=4: A/k=6.4000  P: LP 13.1966 (zertifiziert >= 13.1966)  P+: LP 14.8204 (zertifiziert >= 14.8204)  R: LP 14.8204 (zertifiziert >= 14.8204)

[P] Optimum an delta = 13.19665: E X = 48.0001; Energie je Bahn (m, |O|, Anteil):
   O=0: m=10 Anteil 0.0142
   O=2: m=4 |O|=30 X=76.5479 Anteil 0.1869 (X/delta^2=0.4395)
   O=3: m=3 |O|=60 X=38.2740 Anteil 0.1869 (X/delta^2=0.2198)
   O=5: m=1 |O|=60 X=125.3498 Anteil 0.6121 (X/delta^2=0.7198)

[R] Optimum an delta = 14.82043: E X = 55.4103; Energie je Bahn (m, |O|, Anteil):
   O=0: m=10 Anteil 0.0155
   O=2: m=4 |O|=30 X=81.9559 Anteil 0.1733 (X/delta^2=0.3731)
   O=3: m=3 |O|=60 X=40.9780 Anteil 0.1733 (X/delta^2=0.1866)
   O=5: m=1 |O|=60 X=150.8005 Anteil 0.6379 (X/delta^2=0.6866)
  P: delta=   6.5983  max E X = 21.2789  Ziel 48.0000
  P: delta=  13.1966  max E X = 48.0000  Ziel 48.0000
  P: delta=  19.7950  max E X = 80.1633  Ziel 48.0000
  P: delta=  26.3933  max E X = 117.7689  Ziel 48.0000
  P: delta=  32.9916  max E X = 160.8167  Ziel 48.0000
  P: delta=  39.5899  max E X = 209.3067  Ziel 48.0000
```

### lp_schranke_q5.txt

```text
q=5 d=5 A=625 k=15 Formenbahnen=14
Bahnen (Groesse, m): [(1, 15), (24, 10), (60, 7), (120, 6), (60, 6), (40, 6), (240, 4), (240, 4), (240, 4), (480, 3), (180, 3), (720, 2), (360, 2), (360, 1)]
Nr. 78 fuer P: delta >= A/k = 125/3 = 41.6667
Nr. 78 fuer P+/echt: delta >= 2500/57 = 43.8596

[P] Zeilen=132  LP-Schwelle delta* = 90.304871
  Dualschranke  q^d*E X <= 0 + 13600 d + 41 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 90.304797]  (Endpunkte True, Leitkoeffizient 41)

[P+] Zeilen=132  LP-Schwelle delta* = 98.994154
  Dualschranke  q^d*E X <= 0 + 13600 d + 41 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 98.994066]  (Endpunkte True, Leitkoeffizient 41)

[R] Zeilen=251  LP-Schwelle delta* = 98.994154
  Dualschranke  q^d*E X <= 0 + 13600 d + 41 d^2
  exakt geprueft: Schranke < Ziel fuer alle delta in [0, 98.994066]  (Endpunkte True, Leitkoeffizient 41)

Zusammenfassung q=5: A/k=41.6667  P: LP 90.3049 (zertifiziert >= 90.3048)  P+: LP 98.9942 (zertifiziert >= 98.9941)  R: LP 98.9942 (zertifiziert >= 98.9941)

[P] Optimum an delta = 90.30496: E X = 500.0006; Energie je Bahn (m, |O|, Anteil):
   O=0: m=15 Anteil 0.0052
   O=1: m=10 |O|=24 X=2044.8264 Anteil 0.0314 (X/delta^2=0.2507)
   O=2: m=7 |O|=60 X=48.6395 Anteil 0.0019 (X/delta^2=0.0060)
   O=4: m=6 |O|=60 X=194.5578 Anteil 0.0075 (X/delta^2=0.0239)
   O=8: m=4 |O|=240 X=109.4388 Anteil 0.0168 (X/delta^2=0.0134)
   O=9: m=3 |O|=480 X=342.8310 Anteil 0.1053 (X/delta^2=0.0420)
   O=10: m=3 |O|=180 X=24.3197 Anteil 0.0028 (X/delta^2=0.0030)
   O=11: m=2 |O|=720 X=709.9818 Anteil 0.3272 (X/delta^2=0.0871)
   O=12: m=2 |O|=360 X=734.3015 Anteil 0.1692 (X/delta^2=0.0900)
   O=13: m=1 |O|=360 X=1444.2834 Anteil 0.3328 (X/delta^2=0.1771)

[R] Optimum an delta = 98.99425: E X = 559.3972; Energie je Bahn (m, |O|, Anteil):
   O=0: m=15 Anteil 0.0056
   O=1: m=10 |O|=24 X=2450.6569 Anteil 0.0336 (X/delta^2=0.2501)
   O=2: m=7 |O|=60 X=5.5313 Anteil 0.0002 (X/delta^2=0.0006)
   O=4: m=6 |O|=60 X=22.1251 Anteil 0.0008 (X/delta^2=0.0023)
   O=8: m=4 |O|=240 X=12.4454 Anteil 0.0017 (X/delta^2=0.0013)
   O=9: m=3 |O|=480 X=408.6733 Anteil 0.1122 (X/delta^2=0.0417)
   O=10: m=3 |O|=180 X=2.7656 Anteil 0.0003 (X/delta^2=0.0003)
   O=11: m=2 |O|=720 X=820.1122 Anteil 0.3378 (X/delta^2=0.0837)
   O=12: m=2 |O|=360 X=822.8779 Anteil 0.1695 (X/delta^2=0.0840)
   O=13: m=1 |O|=360 X=1642.9901 Anteil 0.3384 (X/delta^2=0.1677)
  P: delta=  45.1524  max E X = 219.7360  Ziel 500.0000
  P: delta=  90.3049  max E X = 500.0000  Ziel 500.0000
  P: delta= 135.4573  max E X = 816.4124  Ziel 500.0000
  P: delta= 180.6097  max E X = 1172.0568  Ziel 500.0000
  P: delta= 225.7622  max E X = 1569.4546  Ziel 500.0000
  P: delta= 270.9146  max E X = 2008.6058  Ziel 500.0000
```

### zertifikat_typen.txt

```text
q=3: v_0 = (0, 1) (Koordinaten 0..3), Schwelle 2.7650
   lam=0.22222  LL>=0         w=(0, 1)  Abstand der Geraden=2
   lam=0.59259  LL>=0         w=(0, 1)  Abstand der Geraden=2
   lam=0.25926  LL<=(q-1)mu   w=(0, 1)  Abstand der Geraden=0
q=4: v_0 = (0, 1) (Koordinaten 0..4), Schwelle 13.1966
   lam=0.46875  LL>=0         w=(0, 1)  Abstand der Geraden=4
   lam=0.23438  LL>=0         w=(0, 1)  Abstand der Geraden=2
   lam=0.46875  LL>=0         w=(0, 1)  Abstand der Geraden=2
   lam=0.23438  LL<=(q-1)mu   w=(0, 1)  Abstand der Geraden=0
q=5: v_0 = (0, 1) (Koordinaten 0..5), Schwelle 90.3049
   lam=0.06720  LL>=0         w=(0, 1)  Abstand der Geraden=5
   lam=0.11520  LL>=0         w=(0, 1)  Abstand der Geraden=5
   lam=0.43200  LL>=0         w=(0, 1)  Abstand der Geraden=5
   lam=0.07680  LL>=0         w=(0, 1)  Abstand der Geraden=5
   lam=0.03840  LL>=0         w=(0, 1)  Abstand der Geraden=4
   lam=0.03840  LL>=0         w=(0, 1)  Abstand der Geraden=4
   lam=0.46080  LL>=0         w=(0, 1)  Abstand der Geraden=4
   lam=0.26880  LL>=0         w=(0, 1)  Abstand der Geraden=2
   lam=0.32000  LL>=0         w=(0, 1)  Abstand der Geraden=2
   lam=0.21760  LL<=(q-1)mu   w=(0, 1)  Abstand der Geraden=0
```

### lp_bahnen_q7.txt

```text
q=7 n=823543 A=117649 k=28 Formenbahnen=80  t=1.3s
Punktbahnen=80  t=1.7s
K fertig  t=6.5s
```
