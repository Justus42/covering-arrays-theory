# **Literaturbericht: Restmenge&#x20;**\\(M(\Lambda)\\)**&#x20;und Drei-Punkt-Schranken**

**Ergebnis vorweg:** Das Restmengenproblem besitzt mehrere unmittelbare Entsprechungen in der etablierten Literatur, insbesondere in der Codierungstheorie, bei Translationspackungen und bei Richtungsproblemen in endlichen affinen Räumen. Für die spezielle Familie der Sekantenebenen von \\(q+2\\) projektiven Punkten habe ich jedoch bislang keine Literaturstelle gefunden, welche die angestrebte allgemeine quadratische Fehlmenge liefert.

Die Drei-Punkt-SDP des Repos steht methodisch auf etabliertem Boden. Ihre spezielle Anwendung und eine analytische, in \\(q\\) skalierende Dualschranke erscheinen dagegen als eigenständige Forschungsfragen.

## **0. Lesestand**

**Gelesener Commit:** [`00c2cfb3a5cafacacd1104ea1db6a99fcd2cb52b`](https://github.com/Justus42/covering-arrays-theory/commit/00c2cfb3a5cafacacd1104ea1db6a99fcd2cb52b?utm_source=chatgpt.com)

Lesebasis gemäß Auftrag:

- [AUFTRAG_CHATGPT_LIT_RESTMENGE.md](https://github.com/Justus42/covering-arrays-theory/blob/00c2cfb3a5cafacacd1104ea1db6a99fcd2cb52b/docs/fernziel/AUFTRAG_CHATGPT_LIT_RESTMENGE.md?utm_source=chatgpt.com), vollständig.
- [R3_TQ_RESTMENGE_CHATGPT.md](https://github.com/Justus42/covering-arrays-theory/blob/00c2cfb3a5cafacacd1104ea1db6a99fcd2cb52b/docs/fernziel/R3_TQ_RESTMENGE_CHATGPT.md?utm_source=chatgpt.com), §1.
- [SDP_RESTMENGE.md](https://github.com/Justus42/covering-arrays-theory/blob/00c2cfb3a5cafacacd1104ea1db6a99fcd2cb52b/docs/fernziel/messung/SDP_RESTMENGE.md?utm_source=chatgpt.com), §1 und §4.
- [R3_TQ_RESTMENGE_SCHRANKE_ABNAHME_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/00c2cfb3a5cafacacd1104ea1db6a99fcd2cb52b/docs/fernziel/R3_TQ_RESTMENGE_SCHRANKE_ABNAHME_CLAUDE.md?utm_source=chatgpt.com), vollständig.

Ausgangspunkt ist damit die bereits abgenommene allgemeine Schranke

\\[ M(\Lambda)\le q^2-2q+3 \\]

und das offene Ziel

\\[ M(\Lambda)\le (1-c)q^2,\qquad c>0. \\]

Die numerischen SDP-Ergebnisse bei kleinen Körpern sind ausdrücklich noch kein asymptotischer Beleg.

## **1. Teilfrage: Gleichwertige Objekte**

### **1.1 Codierungstheoretische Einordnung**

Die besonders relevante alternative Beschreibung ergibt sich mit der Kontrollmatrix

\\[ H=(\lambda_1,\ldots,\lambda\_{q+2}) \\]

und dem linearen Code \\(C_0=\ker H\\).

Das Restmengenproblem lässt sich als Maximierung eines nicht notwendig linearen Codes der Länge \\(q+2\\) und des Mindestabstands drei auffassen, der eine Vereinigung von Nebenklassen des **fest vorgegebenen** Codes \\(C_0\\) ist.

Die entsprechende Zielgröße ist die Anzahl der verwendeten Nebenklassen.

Daneben gibt es zwei graphentheoretische Beschreibungen. Mit

\\[ S=\bigcup_i\langle\lambda_i\rangle \\]

und dem Nebenklassengraphen

\\[ G\_\Lambda=\operatorname{Cay}(V,S\setminus\\{0\\}) \\]

lautet die alternative Bezeichnung

\\[ M(\Lambda)=\alpha_2(G\_\Lambda)           =\alpha(G\_\Lambda^2). \\]

Hier steht \\(\alpha_2\\) für die maximale Anzahl von Knoten mit paarweisen Graphabständen von mindestens drei.

### **Einordnung des Restmengenproblems**

**Restmenge&#x20;**\\(M(\Lambda)\\)

Verbotene Differenzen auf Sekantenebenen

**Codierungstheorie**

Vereinigung von Nebenklassen mit Mindestabstand 3

**Graphentheorie**

2-Unabhängigkeitszahl eines Nebenklassengraphen

**Endliche Geometrie**

Punktmengen mit verbotenen Richtungen

**Packungstheorie**

Disjunkte Translationen der Vereinigung der Achsen

Diese Einordnung benennt bekannte mathematische Modelle; sie ist kein neuer Schrankenbeweis.

### **1.2 Einschlägige Quellen**

**[1] Michael Kiermaier, Sascha Kurz, Patrick Solé, Michael Stoll, Alfred Wassermann (2023):** *On strongly walk regular graphs, triple sum sets and their codes.* Designs, Codes and Cryptography 91, 645–675.\
DOI: [10.1007/s10623-022-01118-z](https://doi.org/10.1007/s10623-022-01118-z?utm_source=chatgpt.com).

Die Arbeit behandelt projektive Codes und die Spektren ihrer Nebenklassengraphen und liefert damit unmittelbar die passende graphentheoretische Sprache für \\(G\_\Lambda\\), allerdings keine spezielle Bestimmung seiner 2-Unabhängigkeitszahl.

*Lesestatus: Original, einschlägige Abschnitte gesichtet.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://link.springer.com\&sz=32)

Springer Nature Link+1



**[2] Rachel Greenfeld (2026):** *Translational Tilings: Structured or Wild?* Proceedings of the International Congress of Mathematicians 2026.\
DOI: [10.1137/25M1801694](https://doi.org/10.1137/25M1801694?utm_source=chatgpt.com), arXiv:2509.25576.

Die dort verwendete allgemeine Sprache der Translationspackungen erfasst unser Objekt ebenfalls: Gesucht wird die maximale Anzahl paarweise disjunkter Translationen von \\(S\\), wobei die Arbeit keine spezielle Packungsschranke für diese Achsenvereinigung angibt.

*Lesestatus: Original, einschlägige Definitionen gesichtet.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://epubs.siam.org\&sz=32)

Translational Tilings: Structured or Wild?+1



**[3] Alexander A. Davydov, Stefano Marcugini, Fernanda Pambianco (2019, Preprint):** *On planes through points off the twisted cubic in PG(3,q) and multiple covering codes.*\
[arXiv:1909.00207](https://arxiv.org/abs/1909.00207?utm_source=chatgpt.com).

Die Arbeit untersucht die Inzidenzstruktur der getwisteten Kubik und ihre codierungstheoretische Bedeutung, betrifft also genau den geometrischen Ausgangspunkt der Kubik-Lagen, jedoch nicht die maximale affine Packung unter Vermeidung sämtlicher Sekantenrichtungen.

*Lesestatus: Zusammenfassung und bibliografische Angaben.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arxiv.org+1



### **1.3 Besonders relevanter neuer Fund**

**[4] Tim L. Alderson (2026):** *On the Maximality of Additive Codes.*\
[arXiv:2607.22297](https://arxiv.org/abs/2607.22297?utm_source=chatgpt.com), 24. Juli 2026.

Diese Arbeit behandelt in §8 ausdrücklich Mengen von \\(p^2\\) Punkten in \\(\mathrm{AG}(4,p)\\), ihre bestimmten und unbestimmten Richtungen sowie injektive Projektionen entlang zweidimensionaler Unterräume.

*Lesestatus: Original, insbesondere §8, Conjecture 8.1 und Remark 8.2.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arxiv.org+1



Alderson formuliert die folgende offene Vermutung:

> Jede Menge von \\(p^2\\) Punkten in \\(\mathrm{AG}(4,p)\\) bestimmt sämtliche Punkte mindestens einer projektiven Geraden in \\(\mathrm{PG}(3,p)\\).

Dabei ist \\(p\\) prim.

In Remark 8.2 wird explizit der Fall betrachtet, dass die Menge der unbestimmten Richtungen eine vollständige projektive Gerade enthält. Dann kann die affine Punktmenge als Graph einer Abbildung

\\[ f:\mathbb F_p^2\longrightarrow\mathbb F_p^2 \\]

beschrieben werden.

**Das ist eine sehr enge geometrische Verwandtschaft mit unserem Problem.** Der wesentliche Unterschied ist, dass Alderson vollständige Mengen der Größe \\(p^2\\) untersucht, während bei uns bereits die Stabilitätsfrage unterhalb dieser Größe entscheidend ist. Außerdem sind bei uns die verbotenen Richtungen durch die Sekanten einer festen Punktkonfiguration vorgegeben.

Alderson liefert deshalb keine Lösung für \\(M(\Lambda)\\), zeigt aber, dass die zugrunde liegende höherdimensionale Richtungsfrage auch außerhalb unseres Projektes aktuell erforscht wird.

### **Ergebnis Teilfrage 1**

Das Objekt ist als allgemeines Extremalproblem **nicht neu**. Es gehört insbesondere zur Literatur über:

- 2-independence numbers of graphs,
- coset graphs of linear codes,
- nonlinear codes with a prescribed linear subcode,
- translational packing,
- direction-avoiding sets in finite affine spaces.

Nicht gefunden wurde eine Arbeit, die genau die maximale Packungszahl für die Vereinigung der Sekantenebenen einer rangvierigen \\((q+2)\\)-Punktmenge systematisch untersucht.

## **2. Teilfrage: Bekannte obere Schranken**

### **2.1 Spektrale Schranken und Polynommethode**

**[5] Aida Abiad, Gabriel Coutinho, Miquel Àngel Fiol (2019):** *On the k-independence number of graphs.* Discrete Mathematics 342, 2875–2885.\
[arXiv:1803.07042](https://arxiv.org/abs/1803.07042?utm_source=chatgpt.com).

Die Arbeit entwickelt allgemeine polynomielle Eigenwertschranken für die \\(k\\)-Unabhängigkeitszahl und ist wegen \\(M(\Lambda)=\alpha_2(G\_\Lambda)\\) unmittelbar einschlägig.

*Lesestatus: Zusammenfassung sowie die Wiedergabe der einschlägigen Sätze in der neueren Fachliteratur.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arxiv.org+1



Besonders wichtig sind Theorem 3.2 und Corollary 3.3. Für \\(k=2\\) existiert eine geschlossene optimale Schranke innerhalb der dort betrachteten Ratio-Methode.

Diese Literatur sollte bei der späteren Einordnung von Satz \\(\Phi\\) und der R-F-Schranke berücksichtigt werden. Ich behaupte nicht, dass die dortige Schranke stärker ist als die bereits vorliegenden Ergebnisse: Eine solche Spezialisierung wäre eine neue Rechnung und ist laut Auftrag ausgeschlossen.

**[6] Aida Abiad, Gabriel Coutinho, Miquel Àngel Fiol, Bruno Nogueira, Sjanne Zeijlemaker (2020, Preprint):** *Optimization of eigenvalue bounds for the independence and chromatic number of graph powers.*\
[arXiv:2010.12649](https://arxiv.org/abs/2010.12649?utm_source=chatgpt.com).

Die Arbeit optimiert spektrale Schranken für Graphpotenzen und liefert daher einen allgemeinen methodischen Vergleichspunkt für die bereits entwickelte Fourier- und Hyperebenen-LP des Repos.

*Lesestatus: Zusammenfassung.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arxiv.org



**[7] Alexander Schrijver (1979):** *A comparison of the Delsarte and Lovász bounds.* IEEE Transactions on Information Theory 25, 425–429.\
DOI: [10.1109/TIT.1979.1056072](https://doi.org/10.1109/TIT.1979.1056072?utm_source=chatgpt.com).

Die klassische Arbeit erklärt den Zusammenhang zwischen Delsarte-Schranken und der nichtnegativ verstärkten Lovász-Theta-Schranke, zu deren allgemeinem Rahmen die projektive Fourier-LP unseres Cayley-Graphen gehört.

*Lesestatus: bibliografische Angaben und Zusammenfassung.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://research.tue.nl\&sz=32)

research.tue.nl



### **2.2 Drei-Punkt-SDP und höhere Stufen**

**[8] Alexander Schrijver (2005):** *New code upper bounds from the Terwilliger algebra and semidefinite programming.* IEEE Transactions on Information Theory 51, 2859–2866.\
DOI: [10.1109/TIT.2005.851748](https://doi.org/10.1109/TIT.2005.851748?utm_source=chatgpt.com).

Die Arbeit führt die für unser Modell grundlegende Drei-Punkt-Verstärkung der Delsarte-Schranke für binäre Codes ein.

*Lesestatus: Zusammenfassung und zugängliche Originalauszüge.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.scienceopen.com\&sz=32)

scienceopen.com+1



**[9] Dion Gijswijt, Alexander Schrijver, Hajime Tanaka (2006):** *New upper bounds for nonbinary codes based on the Terwilliger algebra and semidefinite programming.* Journal of Combinatorial Theory, Series A 113, 1719–1731.\
DOI: [10.1016/j.jcta.2006.03.010](https://doi.org/10.1016/j.jcta.2006.03.010?utm_source=chatgpt.com).

Diese Arbeit überträgt die Drei-Punkt-Methode auf nichtbinäre Hammingräume und nutzt die Symmetrie zur Blockdiagonalisierung; sie liefert jedoch keine analytische Schranke für unsere speziell vorgegebenen Nebenklassengraphen.

*Lesestatus: Originalauszug und Zusammenfassung.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://diamhomes.ewi.tudelft.nl\&sz=32)

diamhomes.ewi.tudelft.nl+1



**[10] Etienne de Klerk, Dmitrii V. Pasechnik (2007):** *A note on the stability number of an orthogonality graph.* European Journal of Combinatorics 28, 1971–1979.\
DOI: [10.1016/j.ejc.2006.08.011](https://doi.org/10.1016/j.ejc.2006.08.011?utm_source=chatgpt.com), arXiv:math/0505038.

Hier wird die Schrijver-SDP auf einen anderen hochsymmetrischen Cayley-Graphen mit verbotenen Differenzen angewendet und erzielt Verbesserungen gegenüber Delsarte- und Eigenwertschranken.

*Lesestatus: Zusammenfassung und Originalauszüge.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arxiv.org+2



Dies ist für unsere Fragestellung methodisch besonders interessant: Nicht der gewöhnliche Mindestabstand eines Codes steht im Vordergrund, sondern eine speziell verbotene Relation.

**[11] Bart Litjens, Sven Polak, Alexander Schrijver (2017):** *Semidefinite bounds for nonbinary codes based on quadruples.*\
DOI: [10.1007/s10623-016-0216-5](https://doi.org/10.1007/s10623-016-0216-5?utm_source=chatgpt.com), arXiv:1602.02531.

Die Arbeit liefert eine Vier-Punkt-Verstärkung für nichtbinäre Codes, jedoch wiederum ohne allgemeine analytische Lösung des Sekantenpackungsproblems.

*Lesestatus: Zusammenfassung.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arxiv.org+1



### **2.3 Richtungssätze und geometrische Methoden**

**[12] Simeon Ball, András Gács, Péter Sziklai (2008):** *On the number of directions determined by a pair of functions over a prime field.* Journal of Combinatorial Theory, Series A 115, 505–516.\
DOI: [10.1016/j.jcta.2007.08.001](https://doi.org/10.1016/j.jcta.2007.08.001?utm_source=chatgpt.com).

Die Arbeit entwickelt scharfe Richtungsabschätzungen über Primkörpern mit polynomialen Methoden, behandelt aber Punktmengen in dreidimensionalen affinen Räumen und nicht unsere vierdimensionale Packung mit vorgegebenen Sekantenrichtungen.

*Lesestatus: Zusammenfassung und Originalauszüge.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.sciencedirect.com\&sz=32)

sciencedirect.com+2



**[13] Péter Sziklai, Marcella Takáts (2012):** *An extension of the direction problem.*\
[arXiv:1407.5613](https://arxiv.org/abs/1407.5613?utm_source=chatgpt.com).

Die Arbeit verallgemeinert klassische Richtungssätze auf höherdimensionale Unterräume und untersucht strukturelle Konsequenzen vieler unbestimmter Unterräume, allerdings bei anderen extremalen Mengengrößen und einer anderen Definition bestimmter Unterräume.

*Lesestatus: Original, insbesondere §§2–3.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://real.mtak.hu\&sz=32)

real.mtak.hu+1



### **2.4 Vergleich mit unserem Forschungsstand**

| Methode                              | Einschlägigkeit    | Allgemeine quadratische Fehlmenge gefunden? |
| ------------------------------------ | ------------------ | ------------------------------------------- |
| Delsarte/Fourier-LP                  | Direkt             | Nein                                        |
| Spektrale 2-Unabhängigkeitsschranken | Direkt             | Nein                                        |
| Schrijver-Drei-Punkt-SDP             | Direkt adaptierbar | Nein                                        |
| Nichtbinäre Terwilliger-Algebra      | Methodisch hoch    | Nein                                        |
| Rédei-/Ball-Richtungssätze           | Geometrisch hoch   | Nein                                        |
| Höherdimensionale Richtungsprobleme  | Geometrisch hoch   | Nein                                        |
| Vier-Punkt-SDP                       | Methodisch         | Nein                                        |

Die Begrenzung auf kleine \\(q\\) bleibt somit wesentlich. Laut der gelesenen SDP-Datei ergeben sich beispielsweise:

### **Restmengen-Schranken für die FC-Lagen**

Jeweils normiert auf \\(q^2\\), gerundet gemäß Repo-Angaben.

**q = 5**

LP

0,64

SDP

0,46

**q = 7**

LP

0,70

SDP

0,47

Quelle: SDP_RESTMENGE.md, §4. Keine Extrapolation.

Die Literaturrecherche bestätigt die methodische Plausibilität dieses Unterschieds zwischen Zwei- und Drei-Punkt-Schranken, nicht jedoch seine asymptotische Beständigkeit.

### **Ergebnis Teilfrage 2**

**Nicht gefunden wurde eine allgemeine Schranke**

\\[ M(\Lambda)\le (1-c)q^2 \\]

mit einer absoluten positiven Konstanten \\(c\\) für alle zulässigen Lagen.

Ebenso wenig wurde eine einschlägige Konstruktion mit

\\[ M(\Lambda)=q^2-o(q^2) \\]

gefunden.

Insbesondere bleibt die Frage, ob eine quadratische Fehlmenge überhaupt universell gilt, nach dieser Recherche offen.

## **3. Teilfrage: Explizite analytische SDP-Duale**

Hier muss zwischen drei verschiedenen Ergebnistypen unterschieden werden: der allgemeinen Formulierung einer SDP, ihrer expliziten Blockdiagonalisierung und einer analytischen Lösung beziehungsweise einem parametrisierten Dualzertifikat.

Die ersten beiden sind in der Literatur gut etabliert. Der dritte ist wesentlich seltener.

**[14] Christine Bachoc, Frank Vallentin (2008):** *New upper bounds for kissing numbers from semidefinite programming.* Journal of the American Mathematical Society 21, 909–924.\
[arXiv:math/0608426](https://arxiv.org/abs/math/0608426?utm_source=chatgpt.com).

Die Arbeit überträgt die Drei-Punkt-Methode auf sphärische Codes und ist ein wichtiges Vorbild für die Konstruktion stärkerer Schranken mittels matrixwertiger Polynome, betrifft jedoch keine Cayley-Graphen über endlichen Körpern.

*Lesestatus: Zusammenfassung und bibliografische Angaben.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arxiv.org+1



**[15] Zhen-Qi Liao, Wei-Hsuan Yu (2026):** *Nonexistence of strongly regular graphs via multipoint spherical semidefinite bounds.*\
[arXiv:2609.37901v2](https://arxiv.org/abs/2609.37901v2?utm_source=chatgpt.com).

Die aktuelle Revision berichtet neben rationalen höherstufigen Dualzertifikaten auch über exakt bestimmte Drei-Punkt-SDP-Werte für eine parametrisierte Familie sphärischer Zweidistanzmengen.

*Lesestatus: Zusammenfassung der Revision v2; der Volltext war über den benutzten Zugriff nicht zugänglich.*&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.symmetricfunctions.com\&sz=32)

arXiv Combinatorics



Diese Arbeit ist hinsichtlich der **analytischen Lösung einer ganzen parametrisierten SDP-Familie** ein interessanter methodischer Präzedenzfall. Eine Übertragbarkeit auf unsere endlichen Sekantengraphen ist aber nicht festgestellt.

### **Ergebnis Teilfrage 3**

Unter den gesichteten Arbeiten ergibt sich folgendes Bild:

| Gesuchtes Ergebnis                                                 | Literaturfund  |
| ------------------------------------------------------------------ | -------------- |
| Allgemeine Drei-Punkt-SDP                                          | Ja             |
| Explizite Symmetrie- und Blockreduktion                            | Ja             |
| Numerische Verbesserungen für Cayley-Graphen                       | Ja             |
| Exakte Drei-Punkt-SDP-Werte für andere parametrisierte Familien    | Ja             |
| Analytisches Dual für unsere Sekantengraphen                       | Nicht gefunden |
| In \\(q\\) skalierendes Zertifikat für eine quadratische Fehlmenge | Nicht gefunden |

Die Arbeit von de Klerk und Pasechnik [10] ist das nächste gefundene Beispiel für die SDP-Behandlung eines Cayley-Graphen mit einer speziellen verbotenen Relation.

Die Arbeit von Liao und Yu [15] ist ein interessantes aktuelles Beispiel dafür, dass sich bei geeigneter Struktur auch vollständige parametrisierte Drei-Punkt-SDP-Werte bestimmen lassen.

Keine der beiden Arbeiten stellt aber das gesuchte Dualzertifikat zur Verfügung.

## **4. Abschluss: Nächste verwandte Arbeit und Neuheit**

**Graphentheoretisch am nächsten**

Abiad–Coutinho–Fiol (2019)

Die 2-Unabhängigkeitszahl ist exakt die passende allgemeine Extremalgröße.

[arXiv:1803.07042](https://arxiv.org/abs/1803.07042?utm_source=chatgpt.com)

**Geometrisch am nächsten**

Alderson (2026), §8

Vierdimensionale affine Punktmengen, vermiedene Richtungen und injektive Quotientenprojektionen.

[arXiv:2607.22297](https://arxiv.org/abs/2607.22297?utm_source=chatgpt.com)

**SDP-methodisch am nächsten**

de Klerk–Pasechnik (2007)

Drei-Punkt-Schranken für einen Cayley-Graphen mit verbotenen Differenzen.

[arXiv:math/0505038](https://arxiv.org/abs/math/0505038?utm_source=chatgpt.com)

### **Einschätzung der Neuheit**

| Gegenstand                                      | Einschätzung                                          |
| ----------------------------------------------- | ----------------------------------------------------- |
| Allgemeines Packungsproblem                     | Bekannt                                               |
| Beschreibung als Cayley-Graph                   | Bekannt                                               |
| Beschreibung als 2-Unabhängigkeitszahl          | Bekannt                                               |
| Drei-Punkt-SDP als Methode                      | Bekannt                                               |
| Spezielle Sekantenfamilie von \\(q+2\\) Punkten | Wahrscheinlich eigenständiger Untersuchungsgegenstand |
| Bereits ermittelte exakte kleine Restmengen     | Keine entsprechende externe Quelle gefunden           |
| Allgemeine quadratische Fehlmenge               | Eigenständige offene Forschungsfrage                  |
| Analytisches SDP-Dual für diese Familie         | Kein Vorläufer gefunden                               |

Eine spätere Veröffentlichung sollte daher nicht die Neuheit des allgemeinen Packungsmodells oder der Drei-Punkt-SDP beanspruchen. Der mögliche eigenständige Beitrag liegt in der speziellen geometrischen Familie, ihren exakten Packungszahlen und ihren strukturellen Schranken.

### **Gesamturteil für R3/R4**

Die Recherche liefert **keinen fertigen externen Satz, der die offene Restmengenschranke schließt**, wohl aber zwei zusätzliche, substanzielle Literaturanschlüsse: die spektrale Theorie der 2-Unabhängigkeitszahlen und Aldersons aktuelle Forschung zu höherdimensionalen Richtungsproblemen.

Gerade Aldersons offene Vermutung ist ein Indiz dafür, dass die strukturelle Seite unseres Problems mathematisch anspruchsvoll ist und nicht bloß eine übersehene Standardanwendung der klassischen Richtungssätze darstellt.

Die Empfehlung der Claude-Abnahme, die Korang-Leiter zunächst ruhen zu lassen, wird durch diese Recherche nicht entkräftet.

**Abbruchregel eingehalten:** 15 Facharbeiten in den Bericht aufgenommen, drei Teilfragen in der vorgegebenen Reihenfolge behandelt, keine neuen Beweise, keine numerischen Rechnungen oder SDP-Läufe und keine Änderungen am Repository. Die unterschiedlichen Lesetiefen sind bei jeder Quelle ausgewiesen. Die Neuheitseinschätzung ist aufgrund des begrenzten Rechercheumfangs vorläufig und keine abschließende Prioritätsfeststellung.