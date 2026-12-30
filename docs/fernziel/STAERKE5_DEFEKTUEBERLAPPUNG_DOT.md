# Stärke 5 – erzwungene Defektüberlappung und der gemischte Defektraum

**Ergebnis zuerst:** Weg (a) liefert einen typunabhängigen Überlappungssatz. Es gelingt, sowohl gemeinsame Defektendpunkte in den ursprünglichen Sternarrays als auch echte gemeinsame Defektkanten in einem vierdimensionalen Raum in großer Zahl zu erzwingen. Die zweite Aussage geht über die isolierten Matchingbedingungen hinaus und benutzt (MR) für zwei Familien. Die Überlappung liegt aber zum großen Teil außerhalb der beiden ursprünglichen Lochachsen. Genau dort greift Satz M des Nachtrags 380 nicht. Weder (E) für eine noch (E) für alle drei Fastebenen folgt bisher. Ein konkretes neues Zählproblem über drei gekoppelte Kantenfärbungen bleibt.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| A: Summe der gemeinsamen Endpunkt-Richtungs-Inzidenzen über 24 Kandidatenpaare mindestens 4(q−2)(p−2)−24p | H/N | h=2, q=p², drei Familien mit gemeinsamen Transporten, p ungerade ≥5 |
| B: echte gemeinsame Defektkerne über vier Kandidatenpaarungen, mindestens p(q−4) projektive Inzidenzen, davon mindestens p(q−4)−8(p+1) abseits beider Lochachsen | H/N | h=2, jedes Familienpaar mit (MR) für k≤2, echte Defizienz-2-Lochpaare |
| C: exakte globale Identität über die übrigen sichtbaren Richtungen, durch zwei gekoppelte echte Kantenfärbungen | H/N | dieselben Voraussetzungen; alle Anker gleichzeitig |
| Gegenproben: große Endpunktüberlappung ohne eine einzige gemeinsame Defektkante; volle Defektkerne ausschließlich abseits der ursprünglichen Achsen | N/H | echte Vierdimensionalitäts-Normalform der Länge q+1, p=5,7; keine vollständige hypothetische Stärke-5-Normalform |
| Erzwingung von (E) und Anschluss an S5 | offen (V) | nötige zusätzliche Auswertung von (MR) k=3; §5 |

Lesestand: Merge von [#897](https://github.com/Justus42/covering-arrays-theory/pull/897), `680889da1de69e7ed07437d94b0134d356148992`, vor Beginn geprüft. Grundlage [STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/680889da1de69e7ed07437d94b0134d356148992/docs/fernziel/STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md), insbesondere G, W, L, P, M (Nachtrag 380), und Nr. 358/359. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Repo nur gelesen; keine Lean-Ausführung. Die neuen Herleitungen sind noch nicht fremd gegengelesen.

## 1. Gemeinsame, an einem Stern normierte Lochwurzeln

[Ü] Notation wie Nachtrag 380 §1: J hat n=q−1 sichtbare Spalten. Die gemeinsame Normalform lautet in Zeilenkoordinaten

    y = x σ_i + Σ_r t_r C_i^r,
    U_ij^r = (C_i^r − C_j^r)(σ_j − σ_i)⁻¹,
    V_ij^r = C_i^r + U_ij^r σ_i.

Alle σ_i und ihre paarweisen Differenzen sind invertierbar. Die q−2 sichtbaren Matrizen eines Sterns ergänzen sich eindeutig um zwei endliche Matrizen (Bruck/Lemma U, Eingänge wie in Nachtrag 380). Das Lochpaar in V ist das Bild des Lochpaares in U unter A ↦ C_i^r + Aσ_i. Die gemischten Ränge (MR) für k Familien bedeuten äquivalent, dass die Blockspalten (I,σ_i,C_i^{r₁},…,C_i^{r_k})ᵗ auf je k+2 verschiedenen i gemeinsam unabhängig sind.

[H] Fixiere o∈J. Eine gemeinsame Änderung der y-Basis und Verschiebungen der t-Abschnitte machen σ_o=I, C_o^r=0. Sei dann {L₀,L₁} das Lochpaar in U_o einer Familie (gleich V_o). Der weitere Wechsel

    P = (L₁−L₀)⁻¹,
    C'_i = P(C_i+L₀(σ_i−I))

ergibt U' = P(U−L₀), V' = P(V−L₀). Er ändert σ nicht. Somit können die Lochpaare **aller Familien gleichzeitig** auf {0,I} normiert werden, ohne gemeinsame Transporte oder gemischte Ränge zu verlieren. Die x- und y-Werte derselben Wurzel stimmen am Referenzanker überein. Setze X_i^r=U_oi^r, X_o^r=0 als bloße Hilfsnotation (nicht als sichtbare Kante). Für i≠o gilt

    C_i^r=X_i^r(I−σ_i),    X_i^r und X_i^r−I invertierbar.       (T0)

Die Rechnung gilt auch für nichtkommutierende Matrizen; sie benötigt keine Desargues-Annahme.

## 2. Satz A: erzwungene gemeinsame Endpunkte

[H] Schreibe m=q−2=n−1. Für i≠o und eine projektive Spaltenrichtung w∈PG(1,p) setze v=σ_i⁻¹w. Die vier ursprünglichen Kandidaten einer Familie (x-Wurzeln 0,I, y-Wurzeln 0,I) kollidieren genau dann mit sichtbaren Kanten am Stern i, wenn das zugehörige Ziel unter den q−2 Werten U_ij w vorkommt. Die vier Ziele sind in derselben Koordinate

    0, w, −C_i v, (I−C_i)v.                                   (A1)

Sie sind innerhalb einer Achse verschieden. Auch gleiche Wurzeln auf verschiedenen Achsen können nicht kollidieren: C_i und C_i+σ_i−I sind wegen (T0) invertierbar. Nur die beiden diagonalen Gleichheiten sind möglich:

    (I−C_i)v=0,     (C_i+σ_i)v=0.

Sei d_r(i,w) ihre Anzahl (0,1,2). Für jede der zwei Gleichheiten kann die gesamte Matrix an höchstens zwei Sternen verschwinden: Bei drei verschiedenen i mit C_i=I wären alle U_ij zwischen diesen drei Sternen null; bei drei mit C_i=−σ_i wären alle U_ij=I. Beides widerspricht bereits (MR) k=1. An allen anderen Sternen hat eine nichtnullige 2×2-Matrix höchstens eine projektive Kernrichtung. Damit

    Σ_{i≠o,w} d_r(i,w) ≤ 2m+4p.                               (A2)

Seien a_r,b_r∈{0,1,2} die Zahl der kollidierenden x- bzw. y-Wurzeln an (i,w), wobei im y-Chart v benutzt wird. Zwei Werte fehlen unter den q−2 sichtbaren; daher a_r+b_r≥2−d_r. Für drei Familien gilt

    Σ_{r<s}(a_r a_s+b_r b_s) ≥ 4−2Σ_r d_r.                     (A3)

Begründung: Ist Σd≥2, ist die rechte Seite nichtpositiv. Ist Σd=0, genügt es, Vektoren mit Summe 2 zu betrachten, also (2,0),(1,1),(0,2). Minimum der drei Skalarprodukte ist 4. Ist Σd=1, haben zwei Vektoren Summe ≥2, der dritte ≥1. Die ersten beiden haben entweder Skalarprodukt ≥2 oder sind komplementär auf den zwei Achsen verteilt, dann trägt der dritte mindestens 2 bei. Dies sind alle Fälle (auch 27 Fälle der möglichen d-Tupel im Prüfer).

Summation liefert

    Σ_{r<s, Achse, a,c∈{0,1}} Σ_w |End(M^{r,a}_w)∩End(M^{s,c}_w)|
      ≥ 4m(p+1)−6(2m+4p)
      = 4m(p−2)−24p.                                          (A4)

M bezeichnet jeweils das Matching der sichtbaren Defektkanten des betreffenden Kandidaten; am Referenzanker ist kein Defekt. Im y-Chart wird bei jedem i die Bijektion w↦[σ_i⁻¹w] benutzt; nach Summation sind dies gerade die wirklichen gemeinsamen y-Richtungen. Das ist keine Annahme gemeinsamer unveränderter y-Labels entlang eines Pfads.

Bei p=5 ergibt (A4) 156, bei p=7 bereits 772. Über die 24 festen Kandidatenpaare hat mindestens eines ≥7 bzw. ≥33 gemeinsame Endpunkt-Richtungs-Inzidenzen. Satz M1 beschränkt die gemeinsamen *Kanten* bei jedem solchen Paar auf höchstens eine pro Richtung, also höchstens 2(p+1) Endpunkt-Inzidenzen auf denselben Kanten. Für p=7 folgen damit in mindestens einem Paar **mindestens 17 gemeinsame Endpunkt-Richtungs-Inzidenzen mit verschiedenen Partnern**.

[H] Noch ein einfacher Preis ohne Richtungen: An jedem i≠o können die zwei echten Lochmatrizen in U höchstens zwei der vier Kandidaten als gute Kandidaten abdecken, außer wenn ein Zielmatrixpaar genau zusammenfällt. Die beiden möglichen Diagonalen sind C_i=I bzw. C_i=−σ_i, jede an höchstens zwei i. Also insgesamt höchstens 4+2m+4=2n+6 gute Kandidaten-Stern-Paare pro Familie, mithin ≥2n−6 schlechte. Mindestens ein Kandidat hat ≥(q−4)/2 schlechte Sterne (ganzzahlig aufzurunden, also ≥(q−3)/2). Dies liefert gerade **keine** obere Schranke, die die partiellen Blöcke in Satz M3 minimal machen würde.

## 3. Satz B: der gemeinsame Defektkern im vierdimensionalen Raum

### 3.1 Zwei Achsen zusammen statt getrennt

[H] Fixiere zwei Familien r,s und einen Anker o mit Normierung T0. Für a,c∈{0,1} verknüpfe in jeder Familie die gleichnamigen x- und y-Wurzeln am o. Das Paar bezeichnet eine gemeinsame lineare Auswertungsabbildung auf dem Basisspaltenraum E=Fₚ⁴. Schreibe dessen Vektoren als z=(u,v)ᵗ und P_i=(I,σ_i)ᵗ. Definiere

    F_i^r = C_i^r+a(σ_i−I)=(aI−X_i^r)(σ_i−I),    F_o^r=0,
    F_i^s = C_i^s+c(σ_i−I)=(cI−X_i^s)(σ_i−I),    F_o^s=0.

Für i≠o sind diese Matrizen invertierbar. Für e=ij mit i,j≠o sei

    K_e^{ac} = ker [ V_ij^r−aI    aI−U_ij^r
                     V_ij^s−cI    cI−U_ij^s ] ⊆ E.            (B1)

Im Gegensatz zu M1, das nur den Schnitt mit einer Lochachse zählt, ist dies der volle gemeinsame Defektkern. Da P_i,P_j komplementär sind, hat z eine eindeutige Darstellung P_i v_i+P_j v_j. Einsetzen in (B1) ergibt exakt die zwei Gleichungen F_i^r v_i+F_j^r v_j=0 und F_i^s v_i+F_j^s v_j=0. Hier wird V_ij−U_ij σ_i=C_i benutzt.

Aus (MR) k=2 folgen drei Eigenschaften:

* K_e∩K_f=0 für verschiedene Kanten. Denn zwei Darstellungen desselben z sowie die beiden Nullgleichungen ergäben eine Relation auf höchstens vier Blockspalten (I,σ,F^r,F^s)ᵗ. Bei disjunkten Kanten ist sie nichttrivial; bei einem gemeinsamen Index würde z in dessen P_i liegen, was durch die Invertierbarkeit von F_i ausgeschlossen ist.
* K_e trifft P_i,P_j und P_o trivial: für die Endpunkte direkt aus F_i,F_j invertierbar; für P_o würde die dritte Blockspalte mit F_o=0 dieselbe Darstellung ergeben, was MR verbietet.
* Auf jeder der beiden ursprünglichen Lochachsen hat die Gesamtheit der K_e eines festen (a,c) höchstens p+1 projektive Punkte; das ist genau der alte M1, nun als Spezialfall im gemeinsamen Raum.

Die Verschiebung zu F ist eine invertierbare Blockzeilenoperation, deshalb gelten die verwendeten Unabhängigkeiten auch nach T0.

### 3.2 Ein anderer Schnitt gibt einen Preis für die vollen Kerne

[H] Verkürze die ursprüngliche Normalform an o und am dritten t-Anker. Es ergibt sich eine Fastebene N' mit n−1=m sichtbaren Spalten und zwei t-Ankern, insgesamt q Spalten. In geeigneter Zeilenbasis sind ihre Blockspalten (I,X_i^r,X_i^s)ᵗ (i≠o); die beiden t-Anker sind die zwei verbleibenden Koordinatenachsen. Dies folgt durch Eliminieren von y an o, Dividieren jeder sichtbaren Spalte durch σ_i−I und feste Vorzeichenwahl. Betrachte die vier **neuen** Spalten E_ac=(I,aI,cI)ᵗ. Die Unabhängigkeit von Tripeln mit einem alten t-Anker folgt aus (T0); die Tripel mit zwei sichtbaren Spalten sind genau dann unabhängig, wenn K_e^{ac}=0. Also erweitert E_ac die Fastebene N' genau dann, wenn sämtliche K_e^{ac} null sind. Nach dem Eindeutigkeitssatz U (Ü, Nr. 359) können höchstens eine der vier Spalten gelingen; wenigstens drei Kombinationen haben einen gemeinsamen nichtzero Defektkern. Der neue Schnitt ist nicht eine der drei ursprünglichen Fastebenen.

Jetzt der quantitative Teil. Setze X=X^r und Y=X^s. Projiziere N' durch den sichtbaren Stern i≠o. Neben den beiden t-Achsen liegen q−3 sichtbare invertierbare Graphmatrizen

    Γ_ij=(Y_j−Y_i)(X_j−X_i)⁻¹,  j≠i,o.

Die beiden fehlenden endlichen invertierbaren Matrizen ergänzen diesen Teilspread. Die vier Kandidaten projizieren zu

    R_i^{ac}=(cI−Y_i)(aI−X_i)⁻¹.

Bei gleichem a oder gleichem c sind die Differenzen invertierbar (bei gleichem c folgt dies aus der Inversendifferenzformel und T0). Die Gleichheit der beiden diagonalen Matrixpaare ist äquivalent zu

    R_i^{00}=R_i^{11} ⇔ Y_i=X_i,
    R_i^{01}=R_i^{10} ⇔ Y_i=I−X_i.

Jeweils höchstens zwei i können eine solche Gleichheit liefern, sonst liegen drei Blockspalten von N' in einem Raum von Dimension 4 und wären abhängig. Deshalb ist die Zahl d(i,w) der doppelten Ziele R_i^{ac}w über alle i und w höchstens 2m+4p, wie in (A2). Unter den q−1 Nichtnullwerten Γ_ij w fehlen genau zwei. Von vier Zielen sind mindestens 2−d(i,w) getroffen.

Ein Treffer entspricht bijektiv einem projektiven Punkt in K_ij^{ac} mit markiertem Endpunkt i. Im Detail: Setze t=(aI−X_i)⁻¹w und b=(X_j−X_i)⁻¹w. Dann lautet die Gleichheit Γ_ij w=R_i^{ac}w genau

    E_ac t = (I,X_i,Y_i)ᵗ(t−b)+(I,X_j,Y_j)ᵗb.

Definiere v_i=(σ_i−I)⁻¹(t−b), v_j=(σ_j−I)⁻¹b. Die beiden Residualgleichungen aus §3.1 gelten; damit liegt z=P_i v_i+P_j v_j in K_ij^{ac}. Umgekehrt gewinnt man t=(σ_i−I)v_i+(σ_j−I)v_j, daraus w=(aI−X_i)t. Bei t=0 wäre die obige Darstellung eine Relation zwischen zwei verschiedenen alten Blockspalten, also trivial. Die Konstruktion ist linear und injektiv bis auf Skalierung, und jeder K-Punkt ergibt genau einen Treffer pro Endpunkt. Damit

    2 Σ_{a,c; e} |PG(K_e^{ac})|
       ≥ 2m(p+1)−(2m+4p) = 2p(m−2),
    Σ_{a,c; e} |PG(K_e^{ac})| ≥ p(q−4).                        (B2)

Da pro Kombination höchstens 2(p+1) Punkte auf den beiden alten Achsen liegen, bleiben

    Σ_{a,c; e} |PG(K_e^{ac}) ohne alte Achsen|
       ≥ p(q−4)−8(p+1).                                       (B3)

p=5: 105 insgesamt, 57 außerhalb der Achsen. p=7: 315 insgesamt, 251 außerhalb. Gezählt wird mit den markierten Kandidatenpaarungen; Punkte verschiedener Paarungen müssen nicht verschieden sein. Innerhalb einer Paarung sind sie verschieden.

**Wichtig:** (B3) erzwingt echte gemeinsame Defekte, ist aber nicht die für M1 benötigte Wiederholung auf einer festen ursprünglichen Lochachse. Vielmehr erzwingt es Defekte gerade auf den *übrigen* Spreadkomponenten. Diese werden im nächsten Satz exakt lokalisiert.

## 4. Satz C: gemeinsame Kantenfärbungen bei allen Ankerwechseln

[H] Kehre zu unnormierten C und σ zurück; bezeichne mit L eine der zwei U-Lochmatrizen am jeweiligen Referenzanker o und mit M_o=C_o+Lσ_o die korrespondierende V-Lochmatrix. Die Vollabbildung im Defektkern ist jetzt (V_ij−M_o)u+(L−U_ij)v. Die Normalisierung T0 verändert diese Gleichung nur durch invertierbare Basiswechsel.

Die vollständige Spreizung von E=Fₚ⁴ besteht aus den beiden alten Achsen und P_k, k∈J. Fixiere k und eine projektive Richtung w. Auf dem vollständigen Graphen der q−2 übrigen sichtbaren Indizes ist

    γ_r(ij;k,w) = (V_ij^r−U_ij^r σ_k)w                            (C1)

eine echte Kantenfärbung mit q−1 Farben Fₚ² ohne C_k^r w. Denn am Stern i≠k kann man schreiben γ=(C_i^r+U_ij^r(σ_i−σ_k))w. Die q−2 sichtbaren Werte am i sind verschieden, j=k hat Farbe C_k^r w, nach dessen Weglassen sind q−3 Farben sichtbar. Es fehlen genau zwei Farben am i, nämlich

    H_i^r(k,w) = { (C_i^r+L(σ_i−σ_k))w : L ein U-Loch am i }.  (C2)

Für r≠s sind die **geordneten Farbpaare auf den Kanten eindeutig**. Gleiche Farbpaare für zwei Kanten lieferten zwei Darstellungen desselben P_k w unter den Spalten (I,σ,C^r,C^s)ᵗ. (MR) k=2 verbietet dies bei disjunkten Kanten; bei gemeinsamem Endpunkt i müsste P_k w in P_i liegen, unmöglich. Sei `E_{k,w}^{rs}` die Menge der tatsächlich besetzten Farbpaare.

Ein gemeinsamer Defekt auf der sichtbaren Richtung P_k w für einen Referenzanker o≠k liegt genau dann vor, wenn das Farbpaar der Defektkante zum Lochrechteck H_o^r(k,w)×H_o^s(k,w) gehört. Wegen C2 und der Invertierbarkeit der Lochdifferenzen sind an o die beiden dazugehörigen Wurzeln eindeutig. Die Kante kann nicht durch o oder k gehen. In Summe folgt die exakte Identität

    Σ_o Σ_{vier Wurzelpaarungen; e}
        |PG(K_e) außerhalb der alten Achsen|
     = Σ_{k,[w]} Σ_{o≠k} | (H_o^r(k,w) × H_o^s(k,w)) ∩ E_{k,w}^{rs} |. (C3)

Links zählen wir Wurzelpaare, bei denen U und V pro Familie über dieselbe Wurzel am o gekoppelt sind, wie in B. Aus B3 gilt insbesondere

    rechte Seite ≥ (q−1) [p(q−4)−8(p+1)].

Das sind 1368 bzw. 12048 bei p=5 bzw. 7. Das ist eine gemeinsame Ankerwechselbedingung in Form einer Besetzungsbilanz; sie ist unabhängig vom Typ aller Quotienten. Die beiden alten Achsen bleiben global dieselben. Es wäre nicht zulässig, sichtbar P_k einfach in eine der ursprünglichen Lochachsen umzubenennen und M1 auf demselben (E)-Kandidaten nochmals anzuwenden.

## 5. Kleine Tests, Gegenproben und die genaue Grenze

[N] Der Prüfer übernimmt aus dem früheren `check.py` (Nachtrag 380) die exakte Matrixarithmetik und die RS-Konstruktion als `base.py`. Keine Kappenregister. Matrizen der Multiplikation in Fₚ² mit θ²=2 bzw. 3, echte Lochpaare durch Momentenrekonstruktion, literal Kernberechnung über Fₚ. Alle Kanten und alle p+1 Richtungen der kleinen konstruierten Beispiele, keine Suche über unbekannte Spreizungen.

* **Genuine zwei Familien mit zwei Löchern:** σ=s∈F_q*, C¹=s², C²=s⁻¹. Die vier Blockzeilen sind nach Multiplikation der s-Spalte mit s die Vandermonde-Spalten zu den Potenzen 0,1,2,3 (H). Zusammen mit zwei t-Ankern echte MDS-Normalform der Dimension 4, Länge q+1. Für die Endpunkt-Zählung mit drei Familien wird außerdem eine skalierte Dublette C³=2s² eingesetzt, deren MR2-Verletzung demonstriert wird. Die dreifarbigen Zahlen sind daher ausdrücklich eine Relaxationsprobe, nicht drei echte Familien mit zwei Löchern.
* **Unabhängige Kontrolle:** A4 wird sowohl als Summe der Zielwerte als auch direkt anhand der Matchings berechnet. B2 wird einmal durch Gauß-Elimination in den 4×4-Residualmatrizen und einmal durch die projizierten Kandidaten-Graphen ermittelt. C3 wird in Feldkoordinaten einerseits über die Determinanten der Gleichung (B1), andererseits über die Zielrechtecke der zwei Kantenfärbungen gezählt. Beide Zählwege stimmen exakt. Zusätzlich invertierbare nichtkommutierende Basiswechsel und unabhängige Verschiebungen der drei Abschnitte mit erneuter echter Lochrekonstruktion.
* **Echte drei Familien, drei Löcher:** zweite Gegenprobe mit RS-Länge q+1, Dimension 5, T={0,1,∞}, C-Pfade aus Nachtrag 380 §5.1. Die volle gemeinsame MR3-Eigenschaft folgt aus Vandermonde; literal Blockränge werden pro Dimension auf je 120 zufälligen, reproduzierbaren Indextupeln geprüft. Die echten drei Löcher werden nicht durch künstliche zwei ersetzt. Auch hier große Endpunktüberlappung ohne eine einzige gemeinsame Defektkante. Dies ist eine Gegenprobe zum isolierten Einsatz von MR3 ohne die exakte Zweilochzahl, kein Gegenbeispiel zur vollständigen Hypothese.

| Größe | p=5 | p=7 |
|---|---:|---:|
| A4 theoretische Untergrenze | 156 | 772 |
| A4 dreifarbige Relaxationsprobe | 1656 | 4704 |
| Echtes erfolgloses Paar: gemeinsame Endpunkt-Inzidenzen, gemeinsame Kanten-Inzidenzen | 126, 0 | 360, 0 |
| Größte alternierende Komponente dieses Paares | 10 | 14 |
| B2 echte zwei Familien: volle Kernpunkte | 198 | 552 |
| Davon außerhalb alter Achsen | 186 | 536 |
| B3 theoretische Untergrenze außerhalb | 57 | 251 |
| Kombination (a,c)=(1,0): nur außerhalb der Achsen, Kernpunkte | 66 | 184 |
| C3 über alle Referenzanker | 4464 | 25728 |
| C3 einzelne (k,[w])-Zelle min=max | 31 | 67 |
| Genuine drei Familien mit drei Löchern: gemeinsamer Endpunktpreis bei null gemeinsamen Kanten | 120 | 352 |
| Größte alternierende Komponente dazu | 22 | 46 |

Die alternierenden Komponenten sind Komponenten der Vereinigung bzw. symmetrischen Differenz zweier Defektmatchings; sie dürfen nicht mit Komponenten des **Schnittgraphen** in M2 verwechselt werden. Bei der Vollkernprobe sind jeweils drei der vier Kandidatenkombinationen nicht ergänzend für N', jede mit 11 bzw. 23 nichttrivialen 2D-Kernen, während eine alle K_e=0 hat.

### Abbruchstelle

[H] A zwingt eine große Menge gemeinsamer Endpunkte, aber ihre Partner können auseinanderlaufen. B erzwingt gemeinsame Kanten, aber überwiegend in Richtungen P_k, die im ursprünglichen gemeinsamen Z sichtbare Komponenten sind. C verfolgt diese Überlappungen bei sämtlichen Referenzankern exakt. Alle drei Aussagen sind vereinbar mit den jeweils echten lokalen Zweifamilien-Proben. Auch mit MR3 allein ist das A-Problem nicht beseitigt (Dreilochprobe). Satz M3 liefert eine Schranke für **kleine partielle Blöcke**; A garantiert nur große Fehlermengen, nicht kleine partielle Blöcke. Der Schritt von A/B/C zu einer Verletzung von M1–M3 bleibt somit offen.

[Ü] Satz S5 aus Nr. 358 benötigt bei q≥15 alle drei Ergänzungen an einem Dreierschnitt. Ein einzelner Erfolg wäre nur ein Zwischenschritt. Hier ist außerdem Additivität Eingang; auch ein vollständiger Erfolg dieser Route würde nicht unmittelbar (E) ohne Additivität liefern.

## 6. Was sich ergibt (V)

1. Die neue brauchbare globale Größe ist die linke Seite von C3. Der nächste gezielte Hebel ist eine obere Schranke der belegten Lochrechtecke in **drei** gekoppelten Kantenfärbungen, die (MR) k=3 und die Zweilochzahl gleichzeitig ausnutzt. Nur die Eindeutigkeit der Paarfarben reicht nicht, wie die echten Zweifamilienzahlen zeigen.
2. Man sollte die projektiven Vollkerne B1 über alle drei Familien gemeinsam behandeln. (MR) k=3 könnte insbesondere gemeinsame Darstellungszyklen zwischen den verschiedenen Paarfamilien auf höchstens fünf sichtbaren Spalten ausschließen. Ziel ist eine zusätzliche Einschränkung von C3, nicht nochmals eine größere Endpunktschranke.
3. Ein Kandidat mit langen alternierenden Pfaden ist kein Widerspruch zu M2. Für den nächsten Angriff sollte man stattdessen die tatsächlichen Partner und Farbreste in C1–C3 aufbewahren. Eine reine Überlappungszählung ohne diese Zusatzinformation kann den fehlenden Schritt nicht leisten.

## Reproduktion

ZIP: `check.py`, `base.py` (aus früherem Prüfer), `run.sh`, `ref.txt`, `SHA256SUMS`. Python-Standardbibliothek. POSIX-Shell, SHA256-Prüfung aller vier Nutzdateien, deterministischer Referenzvergleich, keine Zeiten in der Referenz. Aufruf: `PYTHONSAFEPATH=1 sh run.sh`. Keine externen Daten notwendig. Kein großer Suchlauf; keine Änderung am Repo.

[N] Ausgeführter Abnahmelauf: `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0, Referenz bytegleich und SHA256-Prüfung bestanden (rund 6,8 Sekunden).
