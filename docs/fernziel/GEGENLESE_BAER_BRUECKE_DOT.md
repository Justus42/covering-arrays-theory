Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlese Baer-Brücke für den Hall-Einzelnachbartest
28.12.2026 · OpenAI ChatGPT (Dot, genaue Modellversion nicht verifiziert)

## Teil 1 – Urteil zuerst

**Gesamturteil: hält mit Korrektur.** Satz R, Satz F, Büschellemma S, die Drehung als DD-Erhalter, Lemma D und Teilsatz BB tragen. Die eigenen Rechnerproben stimmen in allen geprüften Punkten mit Opus überein. Drei Präzisierungen betreffen die Projektivität der Drehgruppe, die Grenzen der Normierung eines Büschelpaares bei einer nachfolgenden Suche und die Paar-u-Obergrenze in der Anwesenheit von Skalarpaaren. Keine davon beschädigt R, F oder BB. Die Brücke ist tatsächlich auf Vermutung B reduziert, nicht bis zum allgemeinen Hall-Ausschluss geschlossen.

| Aussage | Urteil | Begründung / Belegart |
|---|---|---|
| R, §4, p≥7 | hält | aus Satz G, dessen Beweis bereits gegengelesen ist; K(u) ist Bogen, hat genau M-Größe plus 1 Punkte |
| Parität h=0, §4 | hält | vollständige Tangentenbilanz auf ℓ₀, direkte Rechnung |
| F, §3, einschließlich Eigenwerte | hält | direkte Äquivalenz; 104 Scheiben an 13 Originalzeugen nachgerechnet |
| S (a)–(d), §2 | hält | algebraische Identität und Inzidenzargument; auch P∞ berücksichtigt |
| Drehung, §2 | hält mit Korrektur | DD direkt aus dem linearen Gleichungssystem; zyklische Gruppe p+1 erst modulo gemeinsamer F_p*-Skalierung |
| D, §5 | hält | BL39 im Original gelesen; alle Voraussetzungen und Spezialisierungen korrekt |
| BB, §5 | hält mit Korrektur der nachfolgenden Zählbemerkung | richtige Ganzzahlgrenze; tatsächlich disjunkte Paare an einem festen Punkt |
| §6.1 äußere Geraden und Regulus | hält | affine Dualität; bei h=0 mit voller Spreizung; Zentrum auf b₀ |
| §6.2 Zeugendaten | hält (Stichprobe) | alle 13 echten Zeugen separat nachgerechnet, freie Baer-Teilgeraden zusätzlich für zwei Scheiben |
| §6.3–6.4 Heuristik | hält als Heuristik | kein Maximum; Tabusuche nicht vollständig wiederholt |
| §7 Normierung für Folgeangriff | hält mit Korrektur | Drehung erhält DD, aber nicht die zwei ausgezeichneten Spreizsätze; die Originalachsen müssen mitgeführt werden |
| Vermutung B | offen / vermutet | kein Schluss aus der Zahl der Büschelpaar-Inzidenzen; Daten weit unter Zielschwelle |

**Lesestand.** [main 0639f6332dcbb6c7004a574d4993d76d80c3e6c3](https://github.com/Justus42/covering-arrays-theory/commit/0639f6332dcbb6c7004a574d4993d76d80c3e6c3), Nachtrag 327. [Geprüfter Opus-Bericht](https://github.com/Justus42/covering-arrays-theory/blob/0639f6332dcbb6c7004a574d4993d76d80c3e6c3/docs/fernziel/STAERKE5_BAER_BRUECKE_OPUS.md), Blob a52d314f33fba0b8807840418f7551be1b5e355b. Kontext Nr. 413, 416, 421, 427, insbesondere [Nachbarstruktur](https://github.com/Justus42/covering-arrays-theory/blob/0639f6332dcbb6c7004a574d4993d76d80c3e6c3/docs/fernziel/STAERKE5_NACHBAR_STRUKTUR_DOT.md) §1.1. Die Eingänge des Hall- und Einzelnachbartests werden übernommen, nicht erneut als gesamte MDS-Kette geprüft. Keine Repo-Änderung, keine Lean-Ausführung.

## 1. Satz R und Parität

Schreibe q=p², F=F_q=F_p(θ), θ²=N ein Nichtquadrat, μ=N⁻¹. Zu den DD-Daten A_m,B_m=A_mD_m gehört c_m(u)=Φ_m(uA_m), Φ_m(X,Y)=Y−mX für m∉F_p. Die beiden Markierungen liefern partielle Spreizsätze A und B, also invertierbare Matrizen und paarweise invertierbare Differenzen. Nr. 427 §1.1 liefert, dass für jedes u≠0 die Punkte K(u)={ [m:c_m(u):1] : m∈M }∪{V=[0:1:0]} einen Bogen bilden. Die ausgezeichneten Steigungen m sind verschieden. Da Φ_m bijektiv und A_m invertierbar ist, gilt c_m(u)≠0. Insbesondere liegt kein Bogenpunkt auf ℓ₀:c=0, und b₀ = ℓ₀(F_p) ist wirklich eine Baer-Teilgerade mit p+1 Punkten.

**Satz R (hält).** Satz G (Nr. 413; [STAERKE5_HALL_HH_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/0639f6332dcbb6c7004a574d4993d76d80c3e6c3/docs/fernziel/STAERKE5_HALL_HH_OPUS.md), §3) liefert für einen solchen Bogen mit sekantenfreier Baer-Teilgerade |K|≤q−p−2 für p≥7. Also |M|≤q−p−3. Es bedarf weder Rang 1 noch der Regularität eines Nachbarquotienten. Der Satz G wurde bereits in GEGENLESE_HALL_HH_GROSS_ABSCHLUSS_DOT.md geprüft; dort ist lediglich die eigenständige Formulierung von K0 für kleine Bögen zu präzisieren, nicht Satz G selbst. Hier ist ℓ₀ ohnehin äußer, die K0-Präzisierung spielt keine Rolle. Ich habe den Anschluss und die Größenbedingungen erneut gelesen, nicht die gesamte Quartiken-Gegenlese dupliziert.

Für h=0, k=|K|=q−p+1, t=q+2−k=p+1, ist k ungerade. Jede der k·t Tangenten trifft die äußere ℓ₀ genau einmal; keine Tangente ist ℓ₀. Zählen nach Schnittpunkt liefert Σ τ(P)=kt. Wenn b₀ frei wäre, wären alle k Geraden von P zu den k Bogenpunkten Tangenten, für jedes der p+1 P∈b₀. Ihr Gesamtbeitrag ist (p+1)k=kt. Es bliebe τ(P)=0 für sämtliche q−p Punkte außerhalb b₀ auf ℓ₀. Andererseits partitionieren die Geraden durch einen äußeren Punkt den Bogen in Ein- und Zweiermengen, also k=τ(P)+2σ(P). Somit τ(P) ungerade und ≥1, Widerspruch. Das braucht Satz G und BL nicht, gilt auch bei p=3,5. Bei h=1 ist k gerade; bei h=2 ist k zwar ungerade, aber die freie Teilgerade lässt 2k Tangenteninzidenzen übrig. Der h=0-Schluss trägt dort nicht unverändert.

## 2. Freiheitskriterium F

Für u fixiert bedeutet Invertibilität von ΔA, ΔB, dass uΔA und uΔB beide ungleich null sind. Die Unabhängigkeit dieser beiden Zeilen ist äquivalent dazu, dass keine nichttriviale Mischung α′uΔA+β′N uΔB null ist.

Aus S(c) folgt: Zwei verschiedene Punkte y_m,y_k liegen auf einer Geraden der markierten Teilebene Π_λ genau dann, wenn ihre eindeutigen Spuren uA_mE_m, uA_kE_k übereinstimmen, E_m=α′I+β′ND_m mit λ⁻¹=α′+β′θ. Eine Gerade durch V ist nie eine Sekante, weil die m verschieden sind. Ferner liegt eine Sekante von K durch b₀ in mindestens einer Π_λ (siehe §3), und jede Sekante einer Π_λ trifft ℓ₀ in b₀: Sie ist weder ℓ₀ noch durch V. Das gibt (1)⇔(2)⇔(3) exakt.

Global über u: Ist uΔB=γuΔA, so ist v=uΔA ein nichtnulliger linker Eigenvektor von ΔA⁻¹ΔB zum Eigenwert γ∈F_p. Umgekehrt setzt jeder solche v das passende u=vΔA⁻¹ frei. Daher ist das behauptete Eigenwertkriterium exakt. Ein nichtskalares 2×2-Produkt hat höchstens zwei Eigenlinien (bei Jordanblock nur eine, bei irreduziblem charakteristischem Polynom keine). Bei skalarem Produkt stört das Paar jede der p+1 u-Klassen. Der Text nimmt diesen Ausnahmefall korrekt aus der Zweiergrenze aus. Wichtig: „an einem u frei“ ist schwächer als „kein Paar hat einen Grundkörpereigenwert“. Letzteres ist Freiheit für **alle** u. Vermutung B verlangt nur ersteres.

Rechnerisch rekonstruiere ich D_m und die Matrizen, bilde K und alle Sekanten aus eigener GF(49)-Arithmetik und vergleiche die drei Bedingungen getrennt. Das Eigenwertkriterium wird zusätzlich durch die Nullstellen von det(ΔB−γΔA) geprüft. Resultat: alle 104 Scheiben stimmen, siehe §5.

## 3. Büschellemma S und Drehung

(a) Aus Φ_m(xD)=θ⁻¹Φ_m(x) und D²=μI folgt Φ_m(xND)=θΦ_m(x). Linearität liefert Φ_m(xE)=(α′+β′θ)Φ_m(x).

(b) Für λ≠0 hängt Π_λ nur von der Klasse λF_p* ab. Ein Punkt mit (m,z)≠(0,0) in beiden Teilebenen kann nach gemeinsamer Normierung dieser beiden Koordinaten nur c∈λF_p∩λ′F_p haben, also bei verschiedenen Klassen nur c=0. Der Sonderpunkt (m,z)=(0,0) ist V. Daher Schnitt b₀∪{V}. Eine Gerade [a:b:c] durch einen Punkt von b₀ hat einen über F_p linear abhängigen Vektor (a,c), der sich, falls nicht null, gemeinsam in F_p² normieren lässt. Danach kann man λ so wählen, dass λb∈F_p. Genau dies bedeutet, dass die Gerade zu Π_λ gehört. Für (a,c)=0 ist die Gerade ℓ₀; für b=0 ist sie eine Gerade durch V und einen Punkt von b₀. Diese liegen in allen Teilebenen. Das Argument umfasst ausdrücklich P∞; im Bericht ist die endliche Schreibweise P_s ausführlich gegeben.

(c) Der Punkt y_m mit m∉F_p liegt außerhalb der Teilebene. Eine Baer-Gerade durch ihn, die nicht durch V geht, hat eindeutig die Form c/λ=Y−mX für X,Y∈F_p. Die Bijektivität von Φ_m und (a) identifizieren (X,Y) mit uA_mE_m. (d) ergibt sich aus der Eindeutigkeit. Die Formulierung in der Übersicht „jede Gerade L_m(u) trifft jede Teilebene“ ist primal formuliert; im verwendeten Dualmodell handelt es sich um den einzigen Träger in der Teilebene durch y_m. Kein mathematischer Unterschied.

**Drehung (hält).** A′=AE=α′A+β′NB, B′=BE=α′B+β′A. Die beiden Ausdrücke benutzen dieselbe Liste und dasselbe m. Jedes E invertierbar, denn (α′I+β′ND)(α′I−β′ND)=(α′²−Nβ′²)I≠0. Da E mit D kommutiert, B′=A′D. c'_m=c_m/λ, also sind die Bögen projektiv äquivalent.

Man kann DD auch ohne Bogenlemma erhalten: Für einen Dreier laute das System xD_m+y=uB'_m. Multipliziere jede Gleichung rechts mit E_m⁻¹=(α′I−β′ND_m)/(α′²−Nβ′²). Es entsteht
((α′x−β′Ny)D_m+(α′y−β′x))/(α′²−Nβ′²)=uB_m.
Die Umformung in x,y ist unabhängig vom Label und invertierbar. Der neue Dreier hat genau dann einen nichttrivialen Kern, wenn der alte einen hat.

**K1, Präzisierung.** Über tatsächlichen Matrizen bilden diese Drehungen eine Wirkung von F*, Ordnung p²−1 (parametrisiert durch α′+β′θ). Erst modulo einer gemeinsamen Nichtnullskalierung der gesamten A- und B-Liste ist sie F*/F_p*, zyklisch der Ordnung p+1. Für Bögen und DD ist die gemeinsame Skalierung irrelevant. Für α′=0,β′=1 entsteht (NB,A), das ist der Seitenwechsel (B,μA) bis auf die gemeinsame Skalierung N. Alles für R/F benötigte bleibt erhalten.

**K2, Einschränkung zu §7 Nr. 1.** Aus der Drehung folgt nicht, dass die gedrehten A und B wieder beide partielle Spreizsätze sind. Gerade der Büschelpaar-Start wäre in der normalisierten Lage eine A-Kollision. Wenn man mit der bereits vorhandenen Suchroutine für zwei partielle Spreizsätze arbeitet, würde sie diesen Zustand sofort, aber unzulässig als A-Kollision verwerfen. Die Normierung ist zulässig für DD allein; für das ursprüngliche Problem muss man beide ursprünglichen Spreizbedingungen als zwei anders markierte Drehstellungen mitführen. Im λ-Index entspricht A der Klasse 1 (nicht dem Ausdruck „λ=0“ in §7, außer wenn dort der affine Mischparameter β′/α′ gemeint ist). Die Originalachsen sind die Klassen 1, θ. Die Quelle selbst erwähnt bereits ausdrücklich den Verlust der Spreizbedingung; die Präzisierung ist für einen zukünftigen vollständigen Test wichtig.

## 4. Lemma D, BB und äußere Geraden

**D (hält).** Ball–Lavrauw, [Arcs in finite projective spaces, arXiv:1908.10772v2, S. 18–19, Theorem 39](https://arxiv.org/pdf/1908.10772), Satz und Beweis im Original eingesehen. Setze deren Raumparameter k=3 und m=2 (nicht Breite oder Label). Für q ungerade stimmt m−1≡q mod 2. Die Größenhypothese lautet |K|≥2t+2, als zusätzliche Voraussetzung ausdrücklich vorhanden. Nach der Normierung der Tangentenprodukte ergibt sich die Segre-Hüllform in Geradenkoordinaten, von Grad 2t; die Restriktion auf y* ist das Quadrat des Tangentenprodukts bis auf einen Nichtnullskalar. Der feste Vorzeichenwechsel zwischen den gelöschten Minoren und Kreuzproduktkoordinaten ist unschädlich.

Jede Tangente liefert eine Nullstelle. Auf dem Büschel durch P∉K ist φ eine homogene binäre Form vom Grad 2t (oder das Nullpolynom). Bei τ(P)>2t ist die Restriktion identisch null, nicht bloß eine Funktion, die auf F_q-Punkten verschwindet: Es gibt mehr verschiedene projektive Nullstellen als Grad. Für jedes y∈K ist dann φ(P×y)=0, daher Py Tangente in y. Folglich σ(P)=0. Keine Annahme einer glatten oder irreduziblen Hüllkurve wird gebraucht. Auch die Hüllform selbst ist nicht null, weil die Quadrat-Restriktion auf y* nicht null ist. Dies ist genau die benötigte Dichotomie. In §5 geprüft: eigene Conic-Teilmengen für q=49 mit k=50,49,48,43,40,35. Die Größenhypothese gilt selbst für den kleinsten Test k=35,t=16.

**BB (hält).** Für h∈{0,1,2} und p≥7 folgt k=q−p+1−h, t=p+1+h, k−(2t+2)=p²−3p−3−3h≥0. R liefert für jedes u einen P_s∈b₀ mit σ(P_s)>0. Nach D hat er τ≤2t. Gleichung k=τ+2σ gibt
σ≥ceil((k−2t)/2)=ceil((p²−3p−1−3h)/2).
Genau die Zahlen 14,12,11 bei p=7. Opus' Zählung mit der V-Tangente ist dasselbe, ohne Rundungsfehler. Alle Doppelgeraden durch P_s sind Sekanten zwischen verschiedenen Labels m,k (V kann nicht dabei sein). Da K Bogen ist, paaren sie **disjunkte** Labels; für jedes Paar lässt F den Büschelverstoß an diesem u erkennen. Damit liefert BB sogar die direkt in der Suchproblemstellung nutzbare Matchingforderung, nicht bloß eine Untergrenze der Gesamtzahl von Paaren. Über u dürfen diese Paare erneut vorkommen; die Quersumme ergibt allein keinen Widerspruch. **K3, Korrektur der Zählbemerkung nach BB.** Wegen skalarer ΔA⁻¹ΔB ist 2·binom(|M|,2) nicht einmal die allgemeine Obergrenze für Paar-u-Inzidenzen: Skalarpaare tragen p+1 bei. Der Text hatte dies in F korrekt erwähnt; die in §5 genannte 2·binom-Zahl ist nur ohne Skalarpaare eine Obergrenze. Das betrifft ausschließlich die Begründung, warum die grobe Zählung nicht schließt; die größere korrekte Obergrenze stärkt diese negative Bewertung. Für echte Zeugen (Hall) existieren solche Skalarpaare, siehe §5. 

**§6.1 (hält).** In Π₀ sind die Geraden nicht durch V über F_p² parametrisiert. Die fehlenden Spuren sind W(u)=F_p²\{uA_m}. Sie enthalten 0 und p+h Punkte, und entsprechen den äußeren Baer-Geraden. Ein volles Büschel äußeren Geraden ohne die V-Gerade enthält p Geraden; bei h≥1 ist daher nicht die gesamte Menge ein solches Büschel. Bei h=0 und voller Spreizung gilt W(u)={0}∪u𝒜′, die p−1 ausgelassenen invertierbaren Matrizen. Die Menge u𝒜′ bildet für jedes u eine Richtung genau dann, wenn für jeweils zwei A,A′ alle nichtnulligen uA auf einer Eigenlinie von A⁻¹A′ liegen. Dies erzwingt A′=cA. Weil die p−1 Matrizen verschieden sind, sind sämtliche Nichtnullskalare vertreten. Mit der Null- und Vertikalkomponente ergibt sich der volle Regulus. Die gemeinsame Gerade ℓ₀ ist äußer und gehört zu diesem Büschel; sein Zentrum liegt daher auf b₀. Die Definition verlangt eine volle Spreizung lediglich in diesem Regulus-Teil, nicht bei R/F.

## 5. Eigene Rechnerprobe

Im ZIP sind die Quelldaten `zeugen.txt` (Git-Blob 7fdb9ac2c7cd9c9ae5c9f918b6b2c34bdba17c1c; unverändert aus `scripts/fernziel/staerke5_baer_bruecke/`), eigener Python-Prüfer `check.py`, Ausgabe und POSIX-run.sh. Kein Code aus Opus' Prüfer übernommen. Die D_m werden nicht aus einer vorberechneten Steigungsliste gelesen, sondern über die Gleichung Φ_m=θΦ_mD_m erzeugt. Alle 42 Matrizen, die D²-Identität und die Φ-Identität für alle x∈F₇² werden geprüft. Die 6×6-Systeme werden durch Gauß-Elimination über F₇ unabhängig entschieden; für die Geometrie werden Projektivpunkte und ihre Sekanten separat in F₄₉ erzeugt. Drehung und Spreiztest werden für jede der 8 Klassen durchgeführt. Keine Tabusuche und kein Katalog-Volllauf.

| Zeuge | Größe M | Paare mit Büschelverstoß | freie u | DD-Drehungen | A-Spreizstellungen |
|---|---:|---:|---:|---:|---:|
| Hall |12|29 (davon 6 mit 8 u)|0/8|8/8|2/8|
| regulär |12|42|0/8|8/8|2/8|
| Royle 885 z10 |10|26|0/8|8/8|2/8|
| Royle 885 z12 |12|35|0/8|8/8|2/8|
| Dickson, außergewöhnlicher FK, André 12/123/134, sr3, sr4 (7 Zeugen) |14|0 jeweils|8/8|8/8|8/8|
| André 13/34 (2 Zeugen) |15|0 jeweils|8/8|8/8|8/8|

Alle 13 Originalzeugen, 104 Scheiben und 104 Drehungen bestätigen die Aussagen. Ergänzend wurden in u=(1,0) alle freien Baer-Teilgeraden zweier Scheiben unabhängig ermittelt: Hall12 hat 335 freie Punkte und keine freie Baer-Teilgerade; André13_15 hat 97 freie Punkte und genau eine solche Teilgerade, b₀. Die Rechnung nutzt die Eindeutigkeit der Baer-Teilgerade durch drei verschiedene Punkte einer Geraden (Projektivität von PG(1,p²) bringt sie nach ∞,0,1). Sie zählt alle Tripel freier Punkte auf Geraden mit ≥p+1 freien Punkten und dedupliziert. Kein globaler Volltest aller freien Teilgeraden aller Scheiben beansprucht.

Die Conic-Proben bestätigen für Nicht-Erweiterungspunkte τ≤2t, für Erweiterungspunkte τ=k (z.B. k=35,t=16: 15 freie Punkte, max. τ=17 bei nichtfreien). Das ist ausdrücklich ein Test von D und Parität an einer bekannten Familie, keine nachgerechnete Existenz eines kritischen DD-Bogens. Die Suchhistogramme in §6.3/4 wurden gelesen, nicht neu erzeugt. Wegen Maximalität statt Maximum und der heuristischen Natur können sie B nicht begründen.

Reproduktion: `PYTHONSAFEPATH=1 sh run.sh`, Standardbibliothek; vollständiger Referenzvergleich 5,8 s, Rückgabecode 0. Die Datenhashprüfung und der Verweis auf BL39 sind in ref/sources.txt erläutert.

## Teil 2 – Was sich ergibt (vermutet)

1. **B als Matchingproblem, nicht als einzelne Startkante.** Mein bevorzugter nächster Angriff wäre, bei p=7 gleich die gesamte BB-Forderung zu nutzen: mindestens 11 disjunkte Paare im selben (u,P_s)-Büschel (12 oder 14 in den anderen Restfällen). Bei Normierung von u=(1,0), P_s=P∞ bedeutet eine Paarung exakt gleiche c_m(u); die erste Zeile von A_m ist dann durch m und diese gemeinsame F₄₉-Koordinate bestimmt. Ein Test über die noch offenen zweiten Zeilen ist erheblich strukturierter als ein freier DD-Maximalbaum. Die zwei Originalachsen müssen in der Normierung markiert bleiben (K2). Ob die Matching-/Dreier-Kopplung bereits bei 11 Paaren widersprüchlich ist, bleibt zu prüfen. Das wäre auch ohne Vollständigkeit des Spreizungskatalogs ein direkter Weg zu B.

2. **Hüllkurve nach Zahl der freien Punkte auf b₀ statt ganz oder gar nicht.** Verallgemeinere Satz G, indem man nur die tatsächlich freien b₀-Punkte abspaltet. Bei genau einem nichtfreien Punkt beträgt der Restgrad 2,4,6 für h=0,1,2. Bei h≤1 könnte die frühere Kegelschnitt-/Quartikenanalyse nachgearbeitet werden; der verbleibende Sextikfall braucht neue Argumente. Damit ließe sich möglicherweise BB von einem einzelnen großen Matching auf mehrere gleichzeitig große Matchings verstärken. Die zwei Baer-Anker bieten dabei zusätzliche Beschränkungen, die Satz G nicht benötigt.

3. **Komplementkopplung der Steigungsspreizsätze.** Für jeden festen Bogenpunkt i sind die Abbildungen u↦(c_j(u)−c_i(u))/(m_j−m_i) ein fast vollständiger partieller Spreizsatz (DD, Nr. 421), aber dieselben u und c_j verbinden die Räume für verschiedene i. Kandidat für einen strukturellen Satz: Die beiden ausgezeichneten Achsen und diese Kopplung zwingen die gemeinsamen fehlenden Steigungen in mindestens einer Scheibe zu genau den b₀-Tangenten. Ein Reparatur-/Ergänzungssatz für einen einzelnen partiellen Spreizsatz reicht nicht; es geht um die simultane Familie. Diese Richtung ist konzeptionell näher an B als weitere isolierte Typgrenzen, bislang jedoch ohne tragendes Ergänzungslemma.

**Empfehlung:** Punkt 1 zuerst. Er nutzt die neue Baer-Brücke vollständig und prüft die übrig gebliebene Lücke am kritischen Rand, statt weitere kleine heuristische Zeugen zu produzieren. Ein allgemeiner Ausschluss folgt aus den Gegenlese-Ergebnissen noch nicht.
