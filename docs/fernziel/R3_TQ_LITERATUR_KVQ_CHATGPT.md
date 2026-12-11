# Literatur-KVQ: Stabilität fast optimaler Orthogonal- und Überdeckungsarrays im MDS-Bereich

## Ergebnis in Kürze

Die beiden zuvor ungesicherten arXiv-Treffer **existieren tatsächlich**, unter genau den angegebenen IDs und mit den angegebenen Titeln. Besonders `arXiv:2608.25716` ist fachlich sehr nah am Repo-Problem: Es beweist für **beliebige, auch nichtlineare Codes** an Parametern eines perfekten Einfehlercodes eine quantitative Ungleichung, die den Überschuss einer quadratischen Hamming-Ball-Diskrepanz durch den quadratischen **Tiling defect**  
\[
\Phi_1(C)=\sum_x (|C\cap B_1(x)|-1)^2
\]
kontrolliert. Das ist ein echter Stabilitätssatz und kein bloßes Gleichheits- oder MDS-Rigiditätsergebnis. citeturn719232view0turn243191view0

Er liefert **KV-Q aber nicht unmittelbar**. Der entscheidende Unterschied ist, dass der Satz Codes mit **exakt der perfekten Kardinalität** \(N=b=q^{q-1}\) behandelt, während KV-Q Mengen \(T\) mit \(|T|=b+s\), \(0\le s\le C_0b/q^2\), betrachtet; außerdem ist die bewiesene Richtung „kleiner Diskrepanzüberschuss \(\Rightarrow\) kleiner Ball-Tiling-Defekt“, während KV-Q aus „kleiner Kardinalitätsüberschuss + vollständige 2-Flächenüberdeckung“ eine Schranke für die **2-Flächenmultiplikitäten** \(Q(T)\) gewinnen muss. citeturn243191view0turn206276view0

Die übrige von mir gefundene Literatur zu near-MDS/AMDS-Codes, Orthogonalarrays nahe Schranken, universal optimalen Codes und nahezu perfekten Coverings liefert nützliche Struktur oder Extremalprinzipien, verlangt aber typischerweise **Linearität, Mindestdistanz oder feste Parameter** und schließt daher die zentrale Lücke des Repo-Problems nicht. Insbesondere habe ich in diesem Suchdurchgang **keinen veröffentlichten Satz gefunden**, der für \(n=q+1,\ |T|=q^{q-1}+O(q^{q-3})\), vollständige \((q-1)\)-Projektionen und ohne Mindestdistanz bereits
\[
Q(T)=o(q\,q^{q-1})
\]
oder KV-P/KV-2 impliziert. Das ist ausdrücklich eine Aussage über diesen Suchdurchgang, keine Neuheitsbehauptung.

## Verifikation der beiden arXiv-Arbeiten

### `arXiv:2608.01134`

Die Arbeit existiert: **Aryeh Lev Zabokritskiy (Yohananov), “Perfect Codes As Exact Minimizers Of Quadratic Discrepancy In q-ary Hamming Spaces”**, zuerst eingereicht am **2. August 2026**, in der geprüften arXiv-Fassung zuletzt revidiert am **5. November 2026**. arXiv gibt auch den DataCite-DOI `10.48550/arXiv.2608.01134` an. citeturn914543academia7turn914543search0  
Link: [arXiv:2608.01134](https://arxiv.org/abs/2608.01134)

Der Hauptsatz, **Theorem 2.1**, besagt: Wenn die gegebenen Hamming-Parameter einen perfekten Code zulassen, dann minimieren unter **allen Teilmengen derselben Kardinalität** genau die perfekten Codes die totale quadratische Ball-Diskrepanz; weder Additivität noch Linearität wird vorausgesetzt. Für Einfehlerparameter gibt **Theorem 2.2** sogar einen expliziten parameterabhängigen unteren Benchmark, dessen Gleichheit genau perfektes Tiling charakterisiert. citeturn719232view1

Für den Repo-Fall ist besonders wichtig, dass \(n=q+1\) genau in die Einfehler-Hamming-Parameter fällt, denn
\[
1+n(q-1)=1+(q+1)(q-1)=q^2,
\]
also hat ein perfekter Code die Kardinalität \(q^{q+1}/q^2=q^{q-1}=b\). Das Paper umfasst beliebige Alphabete über eine lediglich zur Fourier-Analyse gewählte abelsche Gruppenstruktur und beliebige nichtlineare Wettbewerber; gerade diese Allgemeinheit passt wesentlich besser zu \(T\) als klassische near-MDS-Literatur. citeturn719232view1

Was es **nicht** beweist, ist eine quantitative Stabilität aus der bloßen Nähe der Kardinalität oder aus einer Covering-Bedingung. Theorem 2.1/2.2 behandelt \(|C|=b\), nicht \(|T|=b+s\), und sagt zunächst „Diskrepanz \(\ge\) Benchmark, Gleichheit genau perfekt“. Damit ist der Status **relevant, aber für KV-Q allein nicht ausreichend**. citeturn719232view1

### `arXiv:2608.25716`

Auch diese Arbeit existiert: **Valery (Binyamin) Grishin und Aryeh Lev Zabokritskiy (Yohananov), “Quantitative Tiling Stability From Quadratic Discrepancy In Hamming Spaces”**, zuerst eingereicht am **26. August 2026**, zuletzt revidiert am **5. November 2026**; arXiv führt `10.48550/arXiv.2608.25716`. citeturn914543academia8turn914543search1  
Link: [arXiv:2608.25716](https://arxiv.org/abs/2608.25716)

Dies ist der stärkste Treffer. Die Autoren definieren
\[
D^{L_2}(C)=\sum_{t=0}^n\sum_x\left(\frac{|C\cap B(x,t)|}{N}-\frac{V_t}{q^n}\right)^2
\]
und bei perfekter Volumenbilanz \(NV_e=q^n\) den Tiling-Defekt
\[
\Phi_e(C)=\sum_x(m_{e,C}(x)-1)^2.
\]
**Lemma 2.1** identifiziert \(\Phi_e\) zugleich mit einer Summe paarweiser Ballüberlappungen und zeigt unter anderem \(2H_e(C)\le \Phi_e(C)\). citeturn719232view0

Für Einfehlerparameter beweist **Theorem 4.1**
\[
D^{L_2}(C)-\delta^{(1)}_{n,q}\ge \frac{\Phi_1(C)}{N^2}
\]
für **jeden** \(N\)-Wort-Code bei der perfekten Kardinalität \(N=q^n/(1+n(q-1))\), ohne Linearitäts- oder Mindestdistanzannahme. **Theorem 4.2** gibt sogar eine zweiseitige Vergleichsungleichung zwischen Diskrepanzüberschuss und \(\Phi_1/N^2\), und **Proposition 4.3** zeigt, dass der untere parameterabhängige Koeffizient mindestens \(1\) ist. citeturn243191view0

Noch näher an den Repo-Größen ist **Lemma 3.6**:
\[
\Phi_1(C)=N\bigl(qA_1+2A_2\bigr),
\]
wobei \(NA_i\) die Zahl geordneter Codewortpaare im Abstand \(i\) ist. Der Beweis benutzt genau die lokale Geometrie, dass zwei Radius-1-Bälle bei Abstand \(1\) in \(q\) Punkten und bei Abstand \(2\) in zwei Punkten schneiden. citeturn243191view0

Damit liegt die Arbeit mathematisch unmittelbar neben \(Q\): Aus der Definition der 2-Flächen folgt für \(T\subset[q]^{q+1}\), wenn \(P_i\) die Zahl geordneter Paare in Abstand \(i\) ist,
\[
\sum_F m_F(m_F-1)=qP_1+P_2,
\]
weil ein Abstand-1-Paar in genau \(q=n-1\) Koordinaten-2-Flächen und ein Abstand-2-Paar in genau einer liegt. Mit der im Auftrag angegebenen Identität \(\sum_Fm_F(m_F-1)=Q+J's\) erhält man daher
\[
Q=qP_1+P_2-J's.
\]
Bei \(s=0\) sind also \(Q\) und \(\Phi_1=qP_1+2P_2\) bis auf einen Faktor \(2\) vergleichbar; genau dort ist `2608.25716` nahezu ein Stabilitätssatz für die gesuchte lokale Überlappungsgröße. Für \(s>0\) fällt jedoch die Voraussetzung \(NV_1=q^n\) weg, und die Zentrierung bei Multiplikität \(1\) erhält einen nichttrivialen Massenterm. Das Paper selbst weist in §7.3 darauf hin, dass bei anderen Kardinalitäten ein anderes „reference profile“ nötig wird und dass die Ausdehnung des totalen Diskrepanzvergleichs auf solche Situationen offen ist. citeturn206276view0

**Status: hoch relevant / echter Baustein, aber keine direkte Lösung von KV-Q.** Insbesondere ist die Implikationsrichtung nicht umkehrbar: Der Satz setzt Kontrolle des Diskrepanzüberschusses voraus; KV-Q müsste erst aus \(s\) und der vollständigen Flächenüberdeckung eine solche Kontrolle oder unmittelbar Kontrolle von \(P_1,P_2\) erzeugen. citeturn243191view0

## Weitere Literaturtreffer und ihre Reichweite

**Alexander Barg, “Stolarsky’s invariance principle for finite metric spaces” (2021).** Barg entwickelt die quadratische Diskrepanz im Hammingraum, ihre Krawtchouk-/Energiedarstellung und zeigt insbesondere, dass binäre perfekte Codes unter Teilmengen gleicher Kardinalität minimale Diskrepanz besitzen. Das ist der unmittelbare Vorläufer der beiden 2026er Arbeiten; es liefert Exact-Optimality, aber keinen für \(b+s\) geeigneten Stabilitätssatz. Die 2026er Arbeiten referenzieren Barg u.a. für Theorem 2.1, die Hamming-Kernel und den binären Minimierungssatz. citeturn709930academia3turn189901view1  
Link: [arXiv:2005.12995](https://arxiv.org/abs/2005.12995).  
**Relevanz:** nahe, aber schwächer als `2608.25716`.

**Henry Cohn und Yufei Zhao, “Energy-minimizing error-correcting codes” (2014).** Die Arbeit beweist Universaloptimalität vieler Codes im Hammingraum, darunter Hamming-, Golay- und Reed–Solomon-Codes, über LP/Energieargumente; außerdem bleibt die so bewiesene Universaloptimalität nach Entfernen eines Codewortes erhalten. citeturn709930academia1 Die 2026er Diskrepanzarbeit verweist ausdrücklich auf Cohn–Zhao als Vorgeschichte der Universaloptimalität der \(q\)-ären Hammingcodes. citeturn719232view1  
Link: [arXiv:1212.1913](https://arxiv.org/abs/1212.1913).  
**Relevanz:** methodisch interessant für „benachbarte Kardinalität“, aber die Richtung ist die falsche für KV-Q: ein Wort **löschen** statt \(s\) zusätzliche Zeilen bei erzwungener Covering-Eigenschaft hinzuzufügen; auch folgt Universaloptimalität nicht automatisch als quantitative \(Q\)-Stabilität.

**P. G. Boyvalenkov, P. D. Dragnev, D. P. Hardin, E. B. Saff, M. M. Stoyanova, “Energy bounds for codes and designs in Hamming spaces” (2017).** Die Arbeit gibt universelle Energieuntergrenzen für Codes und Designs mittels Levenshtein-artiger Quadraturen; Hamming-, Golay- und MDS-Codes gehören zu den Gleichheits-/Universaloptimalitätsbeispielen. citeturn709930academia2turn709930search5 Die 2026er Arbeit identifiziert ihren Einfehlerbenchmark für \(q\ge4\) ausdrücklich mit einem solchen Energie-LP-Bound am Stärke-2-Rao-Endpunkt. citeturn719232view1  
Link: [arXiv:1510.03406](https://arxiv.org/abs/1510.03406).  
**Relevanz:** liefert den spektralen/LP-Unterbau, aber keine Stabilität aus bloßem Kardinalitätsüberschuss und Covering.

**Andreas Faldum und Wolfgang Willems, “Codes of Small Defect” (1997).** Die geprüften Metadaten und das Abstract behandeln **lineare** \([n,k,d]_q\)-Codes mit kleinem Singleton-Defekt, insbesondere almost-MDS-Codes \(d=n-k\), und bestimmen deren Gewichtsverteilung bis auf einen Parameter; der Ansatz setzt also gerade eine starke Mindestdistanz- und Linearitätsstruktur voraus. citeturn257846search0turn257846search6  
Link: [DOI: 10.1023/A:1008247720662](https://doi.org/10.1023/A:1008247720662).  
**Relevanz:** nur entfernt verwandt. Für \(T\) ist weder Linearität noch \(d_{\min}\ge2\) gegeben; „near-MDS“ im üblichen Code-Sinn kann deshalb nicht direkt auf KV-Q angewendet werden. Ich habe hier Abstract/Metadaten geprüft, nicht den vollständigen Beweistext.

**Luis Martínez, María Merino, Juan Manuel Montoya, Josué Tonelli-Cueto, “Almost Orthogonal Arrays: Theory and Search Three Ways” (2024).** Die Arbeit systematisiert verschiedene Relaxationen von Orthogonalität und optimiert explizite Nichtorthogonalitätsmaße mit Integer Programming, lokalen Suchverfahren und algebraischen Konstruktionen. citeturn861283academia8 Die öffentlich beschriebenen Datensätze und Experimente konzentrieren sich insbesondere auf klassische „almost orthogonal array“-Metriken und in Teilen Stärke \(2\), nicht auf den hier gleichzeitig wachsenden Regime \(t=q-1,\ k=q+1,\ v=q\). citeturn861283search0  
Link: [arXiv:2406.19516](https://arxiv.org/abs/2406.19516).  
**Relevanz:** terminologisch und methodisch verwandt, aber kein asymptotischer Stabilitätssatz für KV-Q; die Quadratik ist nicht dieselbe wie die verlangte Flächenüberschussgröße im MDS-Endpunkt.

**“New covering array numbers” (Applied Mathematics and Computation, 2019).** Diese Primärarbeit benutzt rekursive Zerlegungen von Covering Arrays und bestimmt mehrere exakte kleine CAN-Werte; sie zitiert bzw. verwendet außerdem den exakten Spezialfall
\[
\operatorname{CAN}(t,t+2,2)=\left\lfloor \frac43\,2^t\right\rfloor
\]
für binäres Alphabet. citeturn257846search4turn950908search0  
Link: [ScienceDirect-Artikel](https://www.sciencedirect.com/science/article/pii/S0096300319300864).  
**Relevanz:** bestätigt, dass \(k=t+2\) als Sonderregime untersucht wird, aber der bekannte exakte Satz betrifft \(v=2\), während hier \(v=t+1=q\to\infty\); daraus folgt keine quantitative Starrheit der fast optimalen Arrays im Repo-Regime.

**Avital Boruchovsky, Tuvi Etzion, Ron M. Roth, “On Nearly Perfect Covering Codes” (2024/2025).** Diese Arbeit untersucht binäre Covering Codes mit Radius \(1\), die den van-Wee-Bound mit Gleichheit erreichen, und gibt strukturelle Klassifikationen nach Nachbarschaftsdistanzen sowie Distanz-/Gewichtsverteilungen. citeturn581586academia0  
Link: [arXiv:2405.00258](https://arxiv.org/abs/2405.00258).  
**Relevanz:** thematisch näher als klassische near-MDS-Arbeiten, weil es wirklich um **Covering** nahe perfekter Parameter geht; jedoch ist das Alphabet binär, die Optimalitätsannahme eine andere, und die Resultate liefern keine uniforme \(q\to\infty\)-Schranke für \(Q\).

**Gabriel Sac Himelfarb und Moshe Schwartz, “On Nearly-Perfect Covering Codes Beyond Radius One” (2026).** Die Autoren zeigen für binäre Codes, dass die ursprüngliche van-Wee-Gleichheit bei Radius \(R\ge2\) nicht erreichbar ist, verfeinern die Schranke unter Einbeziehung der Mindestdistanz und klassifizieren bestimmte nearly-perfect Fälle für \(R=2,3\). citeturn581586academia1  
Link: [arXiv:2608.12595](https://arxiv.org/abs/2608.12595).  
**Relevanz:** nützlich als Warnung, dass near-perfect-Covering-Stabilität stark von Mindestdistanz und Radius abhängen kann; für den Repo-Fall \(R=1\), wachsendes Alphabet und ohne Mindestdistanz ist es nicht direkt einsetzbar.

## Was sich daraus für KV-Q ableiten lässt

Die stärkste einschlägige Literatur ist eindeutig Grishin–Zabokritskiy: Ihr Theorem 4.1/4.2 liefert genau am Hamming-Endpunkt \(n=q+1,\ N=b\) eine uniforme quantitative Kontrolle einer quadratischen lokalen Überlappungsgröße für **beliebige** Wettbewerber und vermeidet damit die beiden Hauptprobleme der near-MDS-Literatur, Linearität und Mindestdistanz. citeturn243191view0 Die Repo-Größe \(Q\) ist bei \(s=0\) über die Abstand-1/2-Paarzählung eng mit ihrem \(\Phi_1\) verwandt, so dass dieses Paper als echter Baustein und nicht nur als Analogie einzustufen ist. Der fehlende Brückenschritt ist eine **perturbative Version bei Kardinalität \(b+s\)**, die aus vollständiger \((q-1)\)-Projektions-/2-Flächenüberdeckung und \(s=O(b/q^2)\) entweder einen geeigneten Diskrepanzüberschuss oder direkt die Abstand-1/2-Paarmasse kontrolliert; gerade andere Kardinalitäten und andere Referenzprofile werden im Paper als offene Richtung genannt. citeturn206276view0 Klassische AMDS/NMDS-, OA- und Covering-Code-Ergebnisse ersetzen diesen Schritt nicht, weil sie zusätzliche Mindestdistanz-, Linearitäts-, binäre oder festparametrige Voraussetzungen besitzen. Daher liefert die gefundene Literatur **noch kein direktes KV-Q, KV-P oder KV-2**, wohl aber erstmals einen sehr konkreten spektralen Stabilitätsmechanismus, an den eine \(b+s\)-Erweiterung anknüpfen könnte.

## Quellen

Die im Bericht tatsächlich herangezogenen, verifizierbaren Quellen sind:

- A. L. Zabokritskiy (Yohananov), *Perfect Codes As Exact Minimizers Of Quadratic Discrepancy In q-ary Hamming Spaces*, arXiv:2608.01134: [https://arxiv.org/abs/2608.01134](https://arxiv.org/abs/2608.01134). citeturn914543academia7turn719232view1
- V. B. Grishin, A. L. Zabokritskiy (Yohananov), *Quantitative Tiling Stability From Quadratic Discrepancy In Hamming Spaces*, arXiv:2608.25716: [https://arxiv.org/abs/2608.25716](https://arxiv.org/abs/2608.25716). citeturn914543academia8turn243191view0
- A. Barg, *Stolarsky’s invariance principle for finite metric spaces*, arXiv:2005.12995: [https://arxiv.org/abs/2005.12995](https://arxiv.org/abs/2005.12995). citeturn709930academia3
- H. Cohn, Y. Zhao, *Energy-minimizing error-correcting codes*, arXiv:1212.1913: [https://arxiv.org/abs/1212.1913](https://arxiv.org/abs/1212.1913). citeturn709930academia1
- P. G. Boyvalenkov et al., *Energy bounds for codes and designs in Hamming spaces*, arXiv:1510.03406: [https://arxiv.org/abs/1510.03406](https://arxiv.org/abs/1510.03406). citeturn709930academia2turn709930search5
- A. Faldum, W. Willems, *Codes of Small Defect*, Designs, Codes and Cryptography 10 (1997), 341–350: [https://doi.org/10.1023/A:1008247720662](https://doi.org/10.1023/A:1008247720662). citeturn257846search0
- L. Martínez, M. Merino, J. M. Montoya, J. Tonelli-Cueto, *Almost Orthogonal Arrays: Theory and Search Three Ways*, arXiv:2406.19516: [https://arxiv.org/abs/2406.19516](https://arxiv.org/abs/2406.19516). citeturn861283academia8
- *New covering array numbers*, Applied Mathematics and Computation (2019): [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0096300319300864). citeturn257846search4
- A. Boruchovsky, T. Etzion, R. M. Roth, *On Nearly Perfect Covering Codes*, arXiv:2405.00258: [https://arxiv.org/abs/2405.00258](https://arxiv.org/abs/2405.00258). citeturn581586academia0
- G. Sac Himelfarb, M. Schwartz, *On Nearly-Perfect Covering Codes Beyond Radius One*, arXiv:2608.12595: [https://arxiv.org/abs/2608.12595](https://arxiv.org/abs/2608.12595). citeturn581586academia1