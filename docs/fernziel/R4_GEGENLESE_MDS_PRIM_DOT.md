Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlese zu Fables Primzahl-MDS-Sätzen und bedingter Bruck-Folgerung

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Gelesen: [Fable §§2.1–2.5](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R4_MDS_PRIM_FABLE.md), [Nachtrag 141](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md) und [Literaturwache 324/325 §6](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/LITERATURWACHE_324_325_CHATGPT.md). Keine Repo-Änderung und kein neuer Klassifikationslauf.

| Satz | Urteil | Belegart | Geltungsbereich |
|---|---|---|---|
| Lemma S (§2.2) | **trägt** | Gegenlese des Beweises, mit ausgeschriebenem letzten Schritt | Primkörper, \(m>k\ge2\); koordinatenweise Symbolbijektionen |
| Satz 1 (§2.2) | **trägt** | Gegenlese und Rekonstruktion der gemeinsamen Koordinaten und Richtungen | \(t\ge4,\ d\ge2\); alle Schichten in drei ausgewählten Spalten sind jeweils zu einem affinen Code äquivalent |
| Satz 3 (§2.4) | **trägt**, mit Präzisierungen K2/K3 | Gegenlese der Propagation; Satz von Ball im Original | Unter \(R(p,d+2)\) und den angegebenen Parametern; das lineare Längenverbot braucht \(t\le p\) |
| Satz 4 (§2.5), mit Folgerung 4 | **trägt mit Korrektur** K4/K5 | Gram-Abschätzung und lineare Hebung geprüft; Bogenliteratur im Original | Ungerades \(q\) für Reinheit; Primkörper für den Übergang zu \(R(p,m)\); die Kegelschnittannahme ist separat nötig |

## Teil 1: Befunde und Reparaturen

### K1. §2.2, Lemma S und Satz 1: gemeinsame Koordinaten und Richtung sind gerechtfertigt

**Art:** Ausgeschriebene Zwischenschritte, keine Lücke. Nach Auswahl eines Wortes und seiner Bildzeile kann man beide affinen Codes verschieben, sodass jede \(\rho_j\) nullfixierend ist. Für eine Informationsmenge \(I\) und \(j\notin I\) liefert der Vergleich an \(j\) mit jeweils einem freien Eintrag \(\rho_j(a_i x)=b_i\rho_i(x)\). Mit zwei freien Einträgen und nichtnulligen \(a_i,b_i\) erhält man Additivität auf dem ganzen Alphabet, nicht nur auf den tatsächlich auftretenden Werten eines Teilschnitts. Additivität über \(\mathbb F_p\) bedeutet \(\mathbb F_p\)-Linearität. Damit sind die Karten für \(I\cup\{j\}\) affin; für jede weitere Außenspalte genügt dieselbe Informationsmenge und ein Eintrag darin.

Die Symbolkarten einer konkreten Spalte aus den beiden anderen Schichtfamilien werden immer über einen nichtleeren Zweifachschnitt verglichen. Dieser hat Dimension \(t-2\ge2\); seine Länge \(n-2\) ist wegen \(d\ge2\) strikt größer. Man kann je Koordinate **eine** Karte auswählen; die Übergänge zu allen Karten, in denen diese Koordinate frei ist, sind affin. In den gemeinsamen Karten sind für die erste Schichtfamilie die Richtungsräume der Schnitte mit Spalte 2 bzw. 3 unabhängig vom fixierten Wert der Spalte 1. Ihre Dimensionen sind \(t-2\), ihr Schnitt hat Dimension \(t-3\) (OA-Stärke oder Surjektivität der zwei Koordinaten auf dieser Schicht). Also erzeugen sie den ganzen \((t-1)\)-dimensionalen Richtungsraum. Dasselbe für die zweite Schichtfamilie. Die Vereinigung \(c+D+E\subseteq C\) folgt, indem man zuerst entlang der jeweiligen ersten Schicht und dann entlang der durch den neuen Punkt gehenden zweiten Schicht geht. Da \(D\) und \(E\) jeweils schichtunabhängig sind, kommen genau \(p^t\) Punkte zusammen. Folgerung 1 durch Induktion ab \(t=3\) ist damit gerechtfertigt.

### K2. §2.4, Satz 3: Schnittgraph und Normierung

**Art:** Präzisierung, keine zusätzliche geometrische Annahme. Ein Zweierschnitt wird durch \(t-2\) festgehaltene Koordinaten samt Symbolen bezeichnet, ein Dreierschnitt durch \(t-3\). Bei einem Symbolwechsel auf einer gehaltenen Koordinate streicht man genau diese Koordinate aus der Spezifikation. Bei einem Tausch von einer gehaltenen gegen eine freie Koordinate behalten beide Zweierschnitte genau \(t-3\) gleiche Festlegungen. Die entsprechenden Dreierschnitte sind nichtleer; der Graph ist zusammenhängend. Jeder Dreierschnitt besitzt einen Zweierschnitt, und nach \(R(p,d+2)\) werden alle Dreierschnitte linear. Ihre linearen Zweierschnitte haben in Generator-Koordinaten \(d+1\) verschiedene projektive Richtungen. Die Definition in §2.1 verlangt höchstens \(p\) endliche Richtungen. Das ist hier automatisch erfüllt, weil schon der anfängliche desarguessche Zweierschnitt in dieser Definition \(d+1\le p\) erzwingt. Eine ungenutzte Richtung kann mittels eines Basiswechsels nach \(\infty\) geschickt werden; alle benutzten Richtungen erhalten dann die verlangte Darstellung \(mx+k\), nach Skalierung je Spalte. Folgerung 1 hebt zur Linearität von \(C\). Für die Längenschranke wird [Ball 2012, S. 733 und Thm. 1.1](https://ems.press/content/serial-article-files/31828) auf die Spalten einer Generator-Matrix angewendet.

### K3. §2.4, Hilfslemmata B–D: drei kleine Klarstellungen

**Art und Reparatur.**
1. **B:** „Linear auf \(P\)“ im Bahnkriterium meint affin in den fest normierten Symbolkoordinaten. Wird nur Linearität bis auf Symbolkarten vorausgesetzt, folgt nicht automatisch, dass dieselben neuen Karten auch \(N\) affin machen: \(N\) ist nach dem Punktieren nur eine ausgezeichnete Teilmenge. Für den benutzten Weg braucht man diese stärkere Auslegung nicht: Eine Bahn liefert direkt \(C'|_P=N+\mathbb F_p k\) in den fixen Karten. Formuliere B deshalb ausdrücklich in festen Karten und benutze in C–D nur diese Version.
2. **C:** Bei der Konstruktion des letzten Wortes liegen \(p_1,p_3,p_4\) nicht kollinear, also ist dieses Wort ebenfalls ein Bogenwort und liegt nicht in \(N\). Für \(p_3\) bleiben mindestens drei mögliche Spalten von \(c''\), von denen die erste Gerade höchstens zwei treffen kann. Für \(p_4\) bleiben mindestens zwei Spalten; die Gerade durch \(p_1,p_3\) trifft \(c''\) schon in \(p_3\) und kann davon höchstens eine weitere treffen.
3. **D:** Die Richtung einer Differenz in \((\lambda,m)\) ist für eine Übereinstimmung in Spalte \(x\) genau die durch \(\Delta m=-\kappa(x)\Delta\lambda\) gegebene Richtung. Der Satz von [Lovász–Schrijver 1981](https://ir.cwi.nl/pub/10047/10047D.pdf#page=1) gilt mit der angegebenen Schwelle. In der Ebenenrechnung schneiden \(p-1\) Geraden der dritten Familie die beiden gewählten Geraden in verschiedenen Punkten und liegen somit in \(\Pi\); jede Gerade der ersten Familie trifft diese \(p-1\) Geraden in verschiedenen Punkten. Zwei genügen (hier \(p\ge5\)). Daher \(F=\Pi\). Beim letzten Parallelitätsschritt geht es um \(F\ne N\); die Schicht \(N\) ist bereits die Grundebene. In der dreidimensionalen affinen Menge sind disjunkte Ebenen parallel.

### K4. §2.5, Satz 4: gelöschte Terme der Gram-Matrix

**Art:** Zählkorrektur im Wortlaut, keine Änderung der Schranke. \(|\mathbb F_q\setminus P'|=r+1\), nicht \(r\). Setze nichttriviale multiplikative Charaktere in null zu null fort. Bei verschiedenen endlichen Wurzeln werden **zwei Nullterme** (die beiden Wurzeln) mitgelöscht; daher verschwinden höchstens \(r-1\) Nichtnullterme. Die vollständige Korrelation ist \(-1\), denn der Quotient der Linearformen nimmt, außerhalb der Polstelle, jeden Wert außer 1 einmal an. Beim Paar konstant/linear wird **ein Nullterm** mitgelöscht; höchstens \(r\) Nichtnullterme verschwinden von einer vollständigen Summe null. Beide Typen haben damit tatsächlich Betrag höchstens \(r\). Mit Diagonale \(q-1-r\) folgt strikte Dominanz aus \(r^2+1<q\). Die Fourier-Inversion gibt konstante Indikatoren \(\mathbf 1_{\Lambda_L}\). Wegen der disjunkten Abdeckung und der Zahl \(q-1\) ist genau einer identisch eins. Die Kegelschnitte sind nicht ausgeartet (\(m\ge6\)); ihr Tangentenparameter kann nicht über \(P\) liegen, da die Senkrechte dort schon \(V\) und einen Graphpunkt enthält.

### K5. §2.5, Folgerung 4: Reichweite von Segre und korrekte Indexierung

**Art:** Literatur- und Indexpräzisierung. Mit \(m=|P|+1=d+2\) ist \(r=p+2-m=p-d\). Lemma D verlangt \(r+1<(p+3)/2\), nicht \(r<(p+3)/2\); die stärkere Gram-Bedingung impliziert die richtige Forderung, denn \(\sqrt{p-1}<(p+1)/2\). Für \(m=p,p+1\) genügt Segres klassischer Satz über \(p\)- und \((p+1)\)-Bögen (Einordnung in [Ball–Lavrauw, *Planar arcs*, §1](https://arxiv.org/pdf/1705.10940#page=2)). Für \(m=p-1\) und ungerades \(p\ge17\) ist der zitierte Befund tatsächlich belegt: [Ball–Lavrauw, Korollar 8](https://arxiv.org/pdf/1705.10940#page=7) listet die vollständigen \((q-1)\)-Bögen nur für \(q=7,9,11,13\). Da ein Bogen der Größe \(p-1\), der nicht vollständig ist, zu einem \(p\)-Bogen ergänzt werden kann, liegt er dann auf einer Konik. Für den Bruck-Bereich bei größerem \(t\) verwende ich jedoch explizit **Ball–Lavrauw, Satz 3**, nicht eine pauschale Behauptung „Segre gilt“: Für Primzahl \(p\) liegt jeder Bogen der Größe mindestens \(p-\sqrt p+7/2\) auf einer Konik.

## Teil 2: Bedingter Satz und konkreter Bereich

**Satz.** Sei \(p\ge7\) prim, und sei jede projektive Ebene der Ordnung \(p\) desarguessch. Dann gibt es für jedes ganzzahlige
\[
 4\le t,\qquad p>p_B(t-4),\qquad
 p_B(x)=\tfrac12x^4+x^3+x^2+\tfrac32x
\]
kein \(OA(p^t;t,p+2,p)\) mit Index 1. Für \(p=5\) gilt derselbe bedingte Schluss im Bereich dieser Methode bei \(t=4\), indem man die Propagation aus Satz 3 wortgleich verwendet (siehe unten). Für \(p=2,3\) ist der Bereich \(t\ge4,\ d\ge4\) leer.

**Beweis.** Setze \(d=p+3-t\), \(m=d+2=p+5-t\). Vor dem Vereinfachen sind die zu prüfenden Bedingungen aus Satz 3/4 und Ball
\[
 4\le t\le p-1,\qquad t-2<(p+3)/2,\qquad (t-3)^2+1<p,
\]
sowie die Kegelschnittannahme für \(m\)-Bögen und die Bruck-Bedingung. Äquivalent sind die drei oberen arithmetischen Grenzen \(t\le p-1,\ t\le(p+5)/2,\ t\le3+\lfloor\sqrt{p-2}\rfloor\) für ungerades \(p\).

1. **Netz.** Aus einem hypothetischen OA entsteht durch Fixieren von \(t-2\) Spalten ein Index-1-OA der Stärke zwei mit \(p^2\) Punkten und \(d+1=p+4-t\) Parallelklassen. Die Defizienz ist \((p+1)-(d+1)=t-3\). [Bruck 1963, Thm. 4.3 und Korollar, S. 446–447](https://msp.org/pjm/1963/13-2/pjm-v13-n2-p05-s.pdf#page=26) liefern die affine Einbettung für \(t\ge5\) bei \(p>p_B(t-4)\); bei \(t=4\) gilt der Defizienz-1-Fall (hier ist \(p_B(0)=0\) nur die einheitliche Schreibweise). Projektiv abschließen und die Hypothese anwenden: Das Netz sitzt in \(AG(2,p)\). Mindestens eine Parallelrichtung bleibt unbenutzt, also kann die fehlende Richtung für die Darstellung in Fables §2.1 als senkrechte Richtung dienen.
2. **Arithmetik und Bögen.** Für \(t=4,5\) und \(p\ge7\) gelten die drei arithmetischen Bedingungen, und \(m=p+1,p\) fällt unter Segre. Für \(x=t-4\ge2\) gilt \(p_B(x)>(x+5/2)^2\); die Differenz ist bei \(x=2\) positiv und für \(x\ge2\) strikt wachsend. Daher \(t<\sqrt p+3/2\). Insbesondere sind \(t\le p-1\) und \((t-3)^2+1<p\) erfüllt, und aus letzterer Bedingung folgt \(t-2<(p+3)/2\). Außerdem \(m>p-\sqrt p+7/2\), also liegen die Bögen nach Ball–Lavrauw auf Koniken. Somit **schneidet keine der Satz-3/4-Bedingungen** den angegebenen Bruck-Bereich weiter ab.
3. **Hebung und Widerspruch.** Satz 4, Lemma C und D in der geprüften Fassung ergeben \(R(p,m)\). Satz 3 hebt vom vorhandenen desarguesschen Zweierschnitt zur Linearität des ganzen Codes. Dann erzwingt Ball \(n\le p+1\), im Widerspruch zu \(n=p+2\). Bei \(p=5,t=4\) sind \(d=4,m=6,|P|=5,r=1\); C, D, Satz 4 und Ball greifen. Die Propagation selbst braucht nur \(R(5,6)\), die Schnittstruktur und Satz 1, nicht die gedruckte Schranke \(p\ge7\). Damit trägt dieses kleine Randstück separat. □

| \(p\) | Bereich aus der geprüften Kette | Nächste Bruck-Hürde |
|---:|:---|:---|
| 11 | \(4\le t\le5\) | \(t=6\) verlangt \(p>23\) |
| 13 | \(4\le t\le5\) | \(t=6\) verlangt \(p>23\) |
| 17 | \(4\le t\le5\) | \(t=6\) verlangt \(p>23\) |
| 19 | \(4\le t\le5\) | \(t=6\) verlangt \(p>23\) |
| 23 | \(4\le t\le5\) | Gleichheit \(p=p_B(2)=23\) reicht nicht |
| 101 | \(4\le t\le7\) | \(p_B(3)=81<101\), aber \(p_B(4)=214\) |

Für \(p=11,13\) erweitern die in §2.6 gerechneten \(R\)-Fälle den Bereich **unter der Ebenenhypothese allein** nicht: Dort fehlt gerade die gesicherte Einbettung des Netzes. Die Tabelle ist die Reichweite dieser Beweiskette, keine Behauptung über Existenz außerhalb des Bereichs.

