Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: Hall-Drittquotient, linearer Tangentenabschluss und der Preis eines gemeinsamen regulären Kerns

26.12.2026 · Dot (ChatGPT; genaue Modellversion nicht verifiziert). Repo nur gelesen, keine Lean-Formalisierung. Lesestand [20a1353469c890247f6d5b4f4b58f87a47ff64e4](https://github.com/Justus42/covering-arrays-theory/commit/20a1353469c890247f6d5b4f4b58f87a47ff64e4); beide Auftragsberichte byteweise gegen diesen Stand verglichen. Kein neuer Prioritätsanspruch.

## Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Tangentenabschluss:** An jedem geerbten Bogenpunkt sind alle sichtbaren Baer-Tangenten verschieden. Die zwei noch fehlenden Tangenten werden durch die zwei verborgenen Graphkomponenten eines benachbarten Quotienten beschrieben; beide Tangentenorte sind linear im Familienparameter. | hergeleitet | alle drei Typen dd, dh, hh, ungerades p≥5 |
| **Segre-Kongruenz:** Für das Dreieck mit dem senkrechten Fernpunkt ergibt sich ohne Rang 1 eine homogene Polynomkongruenz modulo U^pV−UV^p. Ihr Restquotient hat Grad 0,1,2 bei dd,dh,hh. Sie ist im Allgemeinen keine Polynomidentität. | hergeleitet; exakte negative Kontrolle | p≥5 |
| **Drei-Quotienten-Preis:** Zwei sichtbare Baer-Anker mit spurfreier Quotientenrichtung liefern drei gekoppelte Graphfamilien A_m, B_m, D_m mit B_m=A_mD_m, tr D_m=0, det D_m konstant. Liegen A_m und B_m auf gleichzeitig regulären 2-dimensionalen Matrixträgern, gibt es höchstens 2(p+1) solche geerbten Klassen. | hergeleitet; unabhängige vollständige algebraische Proben p=5,7 | ohne Rang 1; alle Typen |
| **Bedingter Hall-Ausschluss:** Zwei benachbarte desarguessche Quotienten sind für alle p≥5 unmöglich. Sind beide benachbarten Quotienten Hall mit beiden ausgezeichneten Achsen in ihrem jeweiligen regulären Ausgangsspread, sind sie für p≥7 unmöglich. Ein regulärer und ein solcher Hall-Quotient sind schon für dd/dh bei p≥5 unmöglich. | hergeleitet | die angegebenen Zusatzvoraussetzungen an die zwei weiteren Quotienten; nicht notwendig jeder Hall-Quotient |
| **Lokales Hindernis (allgemein p):** Es gibt echte additive MDS-Codes der Länge p+6 und Größe p^10, mit einer Hall-kompatiblen Teilspreizung von p+3 Klassen, zwei sichtbaren Baer-Ankern und allen drei Familien von Rang 2. Alle Fünferbedingungen (also auch Q, H, G) gelten. | hergeleitet; unabhängige Rechnung p=5,7,11 | kürzere Codes; die Teilspreizung ist zugleich regulär ergänzbar. Kein Gegenbeispiel zur vollen Hall-Aussage der Länge p²+2 |
| **H/G erzwingen keine gemeinsame Ergänzung der beiden fehlenden Quotientenwerte:** regulärer Normalrationalcubic-Test mit q−3 Beschriftungen, aber keine multiplikative Paarung der jeweils zwei fehlenden Werte. | hergeleitet; Rechnung p=5,7 | selbst Q, H, G allein, ohne Hall-Spezialbedingung, reichen nicht zur virtuellen Ergänzung |
| K25: 11 geerbte + eine Baer-Klasse exakt leer; auch mit zwei Baer-Ankern alle drei Typen bei p=5 leer. Vollständiger gekoppelter Sechserregistertest mit 1 406 Präfixen: H verwirft 2 125 599 Dreiecke zusätzlich zu Paarfiltern; anschließend G weitere 85 764. | nachgerechnet, eigener Bitmengenprüfer | p=5, K25 bzw. volle geerbte Mengen |
| p=7, Typ dd: zwei-Baer-Suche bei 2 Mio. Knoten abgebrochen; 256 breit gestreute Siebenerpräfixe haben **keine Paar-Kante**. | nachgerechnet, begrenzter Test | keine vollständige Aufzählung aller Präfixe |
| Allgemeiner Ausschluss eines einzelnen Hall-Quotienten ohne zusätzliche Annahmen | **offen** | dd, dh und hh bei beliebigem p≥7 |

**Einordnung:** Der dritte Quotient gibt einen tatsächlichen neuen Strukturpreis, und es stehen nun alle Tangenten als lineare Familien zur Verfügung. Der Schluss „Hall allein erzwingt Rang 1“ trägt jedoch nicht als rein lokaler Schluss; dafür gebe ich unten eine explizite allgemeine Konstruktion. Satz R1 ist ohne Zusatzannahmen nicht ersetzt. Insbesondere macht die Rechnung bei Ordnung 49 noch keinen allgemeinen Hall-Ausschluss.

## Eingänge und Notation

Übernommen aus dem Repo:

- [STAERKE5_HALL_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/20a1353469c890247f6d5b4f4b58f87a47ff64e4/docs/fernziel/STAERKE5_HALL_OPUS.md), §§1–4 (Hall-Normalform, H1, H2, H4, R1, SK und Segres Tangentenlemma), §5.3 (K25), §6 (Hürde).
- [MDS_QUOTIENTEN_KOPPLUNG_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/20a1353469c890247f6d5b4f4b58f87a47ff64e4/docs/fernziel/MDS_QUOTIENTEN_KOPPLUNG_DOT.md), insbesondere §2 Lemma Q, (H), (G) und der gültige Domänen-/Paarfilter.
- `STAERKE5_ADDITIV_FABLE.md` §1.2 Lemma 1 und Λ (eindeutige Bruck-Ergänzung eines Netzes der Defizienz zwei zu einer Translationsebene), §1.3 Lemma 2; Lemma D und Satz RA werden nur zur Einordnung benutzt, nicht als zusätzlicher Ausschluss.
- `scripts/fernziel/staerke5_hall/` (hk.c, dd.c, hall.py, probes.py, output.txt, run_all.sh), für den exakten K25-Eingang und Vergleich. Keine erneute gesamte Gegenlesung der Eingangstheoreme.

p ungerade prim, p≥5, q=p², F=F_q=F_p(θ), θ²=n ist ein Nichtquadrat n∈F_p. Die beiden Dimensionen des Alphabetblocks werden als Zeilenvektoren geschrieben. C hypothetischer additiver Code der Länge q+2 mit Dimension 10 über F_p und MDS-Abstand q−2. T={X,Y,W}, Z_T die Verkürzung (Dimension 4), N=N_XY (Dimension 6). Eine (vollendete) Hall-Spreizung von Z_T=F² besteht aus den q−p geerbten Graphklassen S_m (y=mx, m∈F\F_p) und den p+1 Baer-Klassen β_α=αF_p² (α∈F*/F_p*). Zwei Klassen sind verborgen. Sei h die Anzahl der verborgenen geerbten Klassen (h=0,1,2 für dd,dh,hh), M die tatsächlich sichtbaren geerbten Steigungen. |M|=q−p−h; sichtbare Baer-Klassen gibt es p−1+h.

## 1. Teilfrage 1: Alle Tangenten, aber keine erzwungene skalare Identität

### 1.1 Tangentenabschluss durch den benachbarten Quotienten

**Hergeleitet.** Fixiere eine der drei Familien, etwa N_XY, und einen Parameter u≠0 aus V=F_p². Nach Lemma 2 sind die q−1 sichtbaren Hall-Geraden L_j(u) ohne Dreifachkonkurrenz; sie stammen von einem linearen Schnitt V→N/Z_T. Die geerbten Geraden sind in der ursprünglichen desarguesschen Ebene AG(2,q) die Geraden y=mx+c_m(u); die Baer-Geraden sind affine Nebenklassen der entsprechenden 2-dimensionalen F_p-Unterräume.

Für einen geerbten Punkt m fixiere die duale affine Gerade L_m(u). Der duale Bogen

```
K(u) = {(m,c_m(u)):m∈M} ∪ {V∞}
```

hat k=|M|+1 Punkte. Am Punkt P_m(u) sind die nichtsenkrechten Sekanten genau die durch die Schnittpunkte von L_m mit den anderen geerbten Geraden bestimmten dualen Geraden. Die senkrechte Richtung ist die Sekante zu V∞. Alle übrigen q−(|M|−1)=p+1+h Punkte der affinen Geraden L_m(u) sind Tangentenorte. Jede sichtbare Baer-Klasse trifft L_m in genau einem Punkt (die zugehörigen Unterräume sind komplementär). Diese p−1+h Punkte sind paarweise verschieden und keine Schnittpunkte mit anderen geerbten Geraden, weil eine solche Koinzidenz drei sichtbare Hall-Geraden konkurrent machen würde. **Es fehlen also genau zwei Tangentenorte**, bei jedem der drei Typen, nicht etwa p oder p+1.

Die beiden fehlenden Orte sind sogar linear in u. Um das zu sehen, verkürze N zusätzlich in der geerbten Koordinate m. Dies ist Z_{XYm} (Dimension 4), mit Koordinaten (x,u), wobei x die affine Parametrisierung der Geraden L_m(u) in der natürlichen F_q-Koordinate ist. Die W-Koordinate wird durch u gelesen. Jede andere sichtbare Klasse j≠m liefert darin den Graphen x=D_{m,j}(u) eines F_p-linearen Schnittpunkttransporters. Die Komponenten sind disjunkt modulo null, denn drei sichtbare Hall-Geraden haben für u≠0 keinen gemeinsamen Punkt. Zusammen mit u=0 (W-Komponente) sind es q−1 Komponenten. Nach Fables Lemma 1 hat der Quotient Z_{XYm} genau zwei weitere Spreadkomponenten. Sie sind disjunkt zur W-Komponente und damit Graphen zweier F_p-linearer Karten E_m,E'_m:V→F_q. Für jedes u≠0 füllen diese beiden Karten genau die zwei fehlenden Werte der Parametrisierung von L_m(u).

Damit sind **sämtliche** Tangenten als lineare Familien beschrieben, sofern man die wirklichen Quotienten-Spreizungen kennt. Das benutzt die Kopplung an den neuen Quotienten Z_{XYm}, nicht die Rang-1-Annahme. Die Beschreibung sagt allerdings noch nicht, dass die beiden verborgenen Komponenten für verschiedene m zusammen zwei durchgehende additive Spalten definieren: das wäre gerade ein Erweiterungsproblem vom Typ Lemma D.

Für V∞ sind die Tangenten die Ferngerade und die p+h senkrechten Geraden mit m∉M; ihre Gleichungen sind unabhängig vom Parameter u.

### 1.2 Was Segre daraus wirklich liefert

**Hergeleitet.** Schreibe u=(U,V)∈F_p². Jede der t=p+1+h Tangenten an P_m lässt sich in dualen Koordinaten (m',c',z) durch

```
c' − c_m(u) z + x_{m,ℓ}(u)(m'−m z)=0
```

angeben, wobei x_{m,ℓ}(u) einer der gerade bestimmten linearen Schnittpunkttransporter bzw. der zwei verborgenen Transporter ist. Ihre Auswertung an P_n ist der lineare Ausdruck
l_{m,ℓ;n}(u)=c_n(u)−c_m(u)+(n−m)x_{m,ℓ}(u). Er verschwindet für kein u≠0. An V∞ hat die Tangentengleichung Wert 1. Bezeichne das Produkt der Tangenten an V∞, ausgewertet an P_m, mit d_m^∞=∏_{z∈F\M}(m−z); es ist eine von u unabhängige Nichtnullkonstante.

Segres Tangentenlemma in homogener Produktform lautet
T_P(Q)T_Q(R)T_R(P)=(-1)^{t+1}T_P(R)T_Q(P)T_R(Q).
Es folgt aus der von Opus mitgeführten Dreiecksversion: im Grunddreieck sind die Nichtseitentangenten in P durch x_1−λx_2=0 beschrieben, folglich liefert jede Ecke den Faktor (-1)^t zusätzlich zum Tangentenverhältnis; das Produkt der drei λ-Verhältnisse ist -1. Beide Seiten skalieren unter Änderung der Punkt- oder Tangentenvertreter gleich.

Für das Dreieck P_m,P_n,V∞ erhält man damit

```
d_m^∞ ∏_ℓ l_{m,ℓ;n}(U,V)
 − (-1)^(t+1) d_n^∞ ∏_ℓ l_{n,ℓ;m}(U,V)
       = (U^p V−U V^p) R_mn(U,V),                     (S)
```

wobei R_mn ein homogenes Polynom vom Grad h ist. Denn die linke Seite, homogen vom Grad t, verschwindet an allen p+1 Punkten von PG(1,p). Die p+1 verschiedenen projektiven Linearfaktoren ihres Nullstellenträgers haben exakt das Produkt U^pV−UV^p (bis auf Skalierung). Bei dd ist R konstant, bei dh linear, bei hh quadratisch.

Diese Kongruenz ist nicht Segres *skalare* R1-Situation. Die einzelnen Tangenten sind zwar lineare Abbildungen von V nach F_q, aber ihre Nullrichtungen außerhalb PG(1,p) können verschieden sein. Im Rang-1-Fall kann ein einziges skalares c↦ωc benutzt werden, um eine feste Baer-Teilgerade aus Punktverboten zu erhalten (Opus Lemma B1); hier fehlt genau diese Gleichrichtung.

**Hergeleitet, Gegenbeispiel zur beabsichtigten Polynomverschärfung:** Für α∈F\F_p unterscheiden sich die beiden Produkte
P=(U−αV)^(p+1), Q=(U−α^p V)^(p+1)
um (α^p−α)(U^pV−UV^p). Alle Faktoren sind lineare, auf PG(1,p) nichtverschwindende Ausdrücke, und P=Q bei allen F_p-Parametern; trotzdem P≠Q als Polynome. Multiplikation mit h weiteren gemeinsamen nichtverschwindenden Linearfaktoren gibt dieselbe Hürde bei dh/hh. Dies ist eine algebraische Kontrolle, kein behaupteter Hall-Bogen. Es zeigt, warum Linearität plus (S) nicht zur verlangten Polynomidentität oder zu einem einheitlichen Punkt-Tangentensystem genügt. Die dritte Familie muss eine zusätzliche Bedingung liefern.

## 2. Teilfrage 2: ein neuer Drei-Quotienten-Preis ohne Rang 1

### 2.1 Die multiplikative Dreiecksregel mit ursprünglichem Hall-Faktor

**Hergeleitet.** Wähle zwei sichtbare Baer-Klassen, deren Quotient der Skalare spurfreier Typ ist. Solch ein Paar existiert für alle p≥5: in F*/F_p* ist die Multiplikation mit θ eine fixpunktfreie Involution (θ²∈F_p*, θ∉F_p). Die p+1 Klassen zerfallen in (p+1)/2 disjunkte Paare {β_α,β_{αθ}}. Höchstens zwei Paare werden durch die verborgenen Klassen zerstört. Nach gemeinsamer Skalierung heißen die gewählten Klassen β0=F_p² und β1=θ F_p².

Der Schnitt s:V→N kann linear so geändert werden, dass sowohl L_β0(s(u))=β0 als auch L_β1(s(u))=β1 gilt: die beiden affinen Baer-Nebenklassen haben genau einen gemeinsamen Punkt; dieser ist linear im Parameter, weil ihre Richtungen komplementär sind. Ziehe ihn vom ursprünglichen Schnitt ab. Schreibe z=x+θy mit x,y∈F_p² = reelle/θ-Koordinaten der beiden Punkte des Feldpaares. Für m=a+bθ, b≠0, schneidet die geerbte Gerade L_m(s(u)) die beiden Baer-Ebenen in den Punkten (X,Y) bzw. θ(X',Y'). Aus
θY'=mθX'+Y−mX
folgt durch Koeffizientenvergleich
X'=(aX−Y)/(bn), Y'=aX'−bX.
Also gibt es die vom Familienparameter unabhängige Matrix

```
         [ a/(bn)      a²/(bn)−b ]
D_m =    [ −1/(bn)     −a/(bn)   ].                   (D)
```

Insbesondere sind tr D_m=0, det D_m=−1/n, D_m²=(1/n)I und alle D_m für m∈F\F_p verschieden. Die geerbte Richtung in (x,y)-Koordinaten ist y=−xD_m. Definiere die linearen Punktkarten x=u A_m, y=u B_m der beiden Schnittpunkte. Weil L_m nicht durch die gemeinsame Null von β0 und β1 gehen darf, sind A_m und B_m invertierbar.

Es gilt die **gleichzeitige Dreiecksrelation**

```
B_m = A_m D_m.                                       (Hall-H)
```

Sie verbindet genau drei Quotienten desselben N:
- Z_T: Achsen β0 und β1; geerbte Richtungen −D_m.
- Z_{XYβ0}: y=0, Achsen W (u=0) und β1 (x=0); Richtungen x=uA_m.
- Z_{XYβ1}: x=0, Achsen W (u=0) und β0 (y=0); Richtungen y=uB_m.

Die sichtbaren A_m bilden also eine paarweise komplementäre Graphmenge, ebenso die B_m. D_m ist der **feste Hall-Faktor**, nicht ein frei gewählter dritter Matrixbogen. (Hall-H) ist die Dreiecksregel (H) bei der Ankerwahl β0,β1 und dem gemeinsamen Parameter. Die übrigen sichtbaren Baer-Klassen sind Komponenten der jeweiligen Spreizungen; man kann sie nicht als unabhängig existierende Tangentenkerne frei neu wählen.

### 2.2 Lemma C (Preis eines regulären Trägers)

**Hergeleitet.** Sei A_i,B_i jeweils invertierbar in M₂(F_p), innerhalb jeder Folge paarweise verschieden, und seien D_i=A_i⁻¹B_i paarweise verschieden mit

```
tr D_i=0,  det D_i=ρ≠0.
```

Angenommen, alle A_i liegen in einem 2-dimensionalen F_p-Matrixunterraum U_A, dessen Nichtnullmatrizen invertierbar sind; dasselbe für B_i in U_B. Dann gibt es **höchstens 2(p+1)** Indizes.

**Beweis.** Jeder solche Unterraum ist eine rechte Translate eines eingebetteten Körpers: wähle A₀∈U_A\{0}. U_A A₀⁻¹ enthält I. Eine nichtskalare Matrix T darin hat kein Eigenwert in F_p, denn T−λI wäre sonst eine singuläre Nichtnullmatrix des Unterraumes. Ihr charakteristisches Polynom ist daher irreduzibel; Cayley-Hamilton zeigt, dass der Unterraum F_p I+F_p T ein Körper K≅F_{p²} ist. Also U_A=K A₀, entsprechend U_B=L B₀. Schreibe A_i=a_i A₀, B_i=b_i B₀. Die Spur- und Determinantenbedingungen lauten

```
tr(a_i⁻¹ b_i Z)=0, Z=B₀A₀⁻¹ ∈ GL₂(F_p),
det(b_i)/det(a_i)=ρ det(A₀)/det(B₀)=c≠0.
```

Determinante auf K bzw. L ist die Feldnorm. Multiplizieren der Spurzeile mit det(a_i) gibt die bilineare Bedingung
`tr(adj(a_i) b_i Z)=0`.
Die Adjunkte ist eine lineare Bijektion von K; auf einem eingebetteten Feld ist sie die Konjugation.

**Fall K=L.** a_i⁻¹b_i∈K hat feste Norm c. Es gibt höchstens p+1 verschiedene Werte; die D_i sind verschieden, also höchstens p+1 Indizes.

**Fall K≠L.** Die bilineare Form kann nicht Rang null haben. Denn span(KL) ist ein linker K-Modul, enthält K und L, hat F_p-Dimension ≥3, also wegen der K-Modulstruktur Dimension 4. Die nichtnullige Spurform X↦tr(XZ) kann nicht darauf verschwinden.

Hat die bilineare Form Rang zwei, so ist zu jeder der p+1 projektiven Richtungen [a] in K genau eine B-Richtung [b] möglich. Für feste Vertreter a,b ergibt sich D=A₀⁻¹(a⁻¹b)B₀ bis auf einen F_p*-Faktor. Die feste Determinante bestimmt diesen Faktor bis auf höchstens zwei Werte (er erfüllt eine quadratische Gleichung). Damit höchstens 2(p+1) verschiedene D_i.

Hat die Form Rang eins, ist genau eine projektive A-Richtung ausgenommen; bei allen anderen ist dieselbe einzige B-Richtung erzwungen. Aus der ausgenommenen A-Richtung kommen wegen der Verschiedenheit der A_i höchstens p−1 Indizes; bei den anderen kommen wegen der Verschiedenheit der B_i höchstens p−1 Indizes. Insgesamt höchstens 2(p−1). Damit ist die Schranke in allen Fällen hergeleitet. □

**Folgerung C-Hall.** Sind in den beiden Nachbarquotienten jeweils wenigstens |M|−b₀ bzw. |M|−b₁ der geerbten beschrifteten Graphen in einem solchen durch-null-gehenden Matrixträger enthalten, dann zwingt der ursprüngliche Hall-Quotient

```
|M| − b₀ − b₁ ≤ 2(p+1)
b₀+b₁ ≥ p²−3p−h−2.                                  (C-Hall)
```

Denn der Schnitt der beiden Beschriftungsmengen hat Größe wenigstens |M|−b₀−b₁; Lemma C gilt dort mit dem **gleichen** linken Beschriftungssystem m↦D_m. Alle drei Arten von Verschiedenheit sind durch die drei wirklichen Quotientenspreizungen gegeben. Der Satz verwendet weder die Rang-1-Annahme noch eine Identifikation der beiden eingebetteten Körper.

Ein regulärer Spread, der beide markierten Achsen enthält, erscheint durch beliebige feste Basen als genau ein solcher Matrixträger: die zwei Achsen sind über dem regulären F_{p²} eindimensional, ihre Graphen sind Skalarmultiplikationen; eine andere F_p-Basis multipliziert alle Graphmatrizen durch gemeinsame invertierbare Links-/Rechtsmatrizen.

### 2.3 Konkrete Ausschlüsse und die verbleibende Voraussetzung

**Hergeleitet:** Folgende Zusatzlagen schließen einen Hall-Quotienten ohne Rang-1-Annahme aus. Voraussetzung ist jeweils ein sichtbares spurfreies Baer-Paar β0,β1 und die angegebene Lage der beiden Nachbarquotienten aus §2.1.

| Zwei Nachbarquotienten | b₀+b₁ | Ausschlussbereich |
|---|---:|---|
| beide desarguessch | 0 | dd, dh, hh für alle p≥5 |
| einer desarguessch; der andere Hall, beide ausgezeichneten Achsen im regulären Ausgangsspread | ≤p+1 | dd und dh für alle p≥5, hh für p≥7 |
| beide Hall, bei jedem beide ausgezeichneten Achsen im regulären Ausgangsspread | ≤2(p+1) | dd, dh, hh für alle p≥7 |

Die Rechnung ist schlicht |M|>2(p+1)+b₀+b₁. Für den letzten Fall gilt bei p=7 selbst im hh-Fall 40>32; für p=5 und einen regulären plus einen geeignet markierten Hall-Quotienten gilt 20,19>18, aber 18=18 im hh-Fall. Das ist eine echte körpergrößenunabhängige Teilaussage, nicht der volle verlangte Satz R1 ohne Rang 1.

Wenn ein Nachbarquotient Hall ist, aber eine seiner beiden ausgezeichneten Achsen zu den abgeleiteten Komponenten gehört, darf man seiner Mehrheit geerbter Graphen **nicht** einfach einen zweidimensionalen durch-null-gehenden Matrixträger unterstellen. Nach einer allgemeinen Umnormierung ist sie eine gebrochen-lineare Matrixfamilie. Die Homogenität der Spurzeile, auf der Lemma C beruht, fehlt dann. Die Bedingung (H) und (G) gibt bislang keine Garantie für große reguläre Träger in den Nachbarquotienten. Das ist die genaue zusätzliche Lücke zum allgemeinen Hall-Ausschluss.

In einem vollen hypothetischen Code muss also je sichtbarem spurfreien Baer-Paar die Summe b₀+b₁ mindestens p²−3p−h−2 sein, wenn man überhaupt passende durch-null-gehende reguläre Teilträger in beiden Nachbarn misst. Das ist für große p ein starker simultaner Nichtregularitätspreis. Er ist nicht bloß eine Analyse eines isolierten Matrixbogens: ohne die dritte gekoppelte Quotientenspreizung (B_m) wäre die Verschiedenheit dort und damit Lemma C nicht verfügbar.

## 3. Warum die lokale Kopplung Rang 1 nicht erzwingt

Dieser Abschnitt prüft ernsthaft den naheliegenden Zwischenschluss, statt ihn als Vermutung weiterzutragen. Die folgenden kürzeren **echten** Codes erfüllen alle Fünferbedingungen und damit automatisch Q, H, G für alle vorhandenen Anker. Sie können nicht den großen Zielcode ersetzen; vielmehr muss jeder allgemeine Ausschluss die große Hall-Teilmenge wesentlich benutzen.

### 3.1 Ein allgemeines lokales Gegenbeispiel mit p+1 geerbten Richtungen

**Hergeleitet.** Fixiere eine geerbte Matrix D₀ aus (D), also D₀²=n⁻¹I. Es gibt eine Matrix Θ mit Θ²=nI und ΘD₀=−D₀Θ. Denn identifiziere F_p² mit dem von D₀ erzeugten quadratischen Körper. Frobenius τ₀ antikommutiert D₀ (dessen Konjugiertes ist −D₀); für u in diesem Körper hat (uτ₀)²=Norm(u)I. Wähle Norm(u)=n, was wegen der Surjektivität der Feldnorm möglich ist. Setze K=F_p[Θ], einen quadratischen Körper. D₀ konjugiert K durch seinen Frobenius, lässt sich also in der Darstellung von K schreiben als D₀=dτ mit τ der K-Konjugation und d∈K*, Norm(d)=n⁻¹.

Für jedes a∈K*, Norm(a)=1, ist aD₀ spur-null, det(aD₀)=−1/n. Diese p+1 verschiedenen Matrizen sind alle Matrizen D_m geerbter Hall-Richtungen: bei einer spurfreien Matrix mit dieser Determinante muss der linke untere Eintrag ungleich null sein (sonst wäre 1/n ein Quadrat in F_p); die Formel (D) bestimmt b und a der Steigung aus diesem Eintrag und dem Diagonalelement eindeutig. Somit liegt ein p+1-elementiges Stück der geerbten Hall-Klassen zugleich in einem regulären Träger K D₀.

Wähle nun drei verschiedene nichtnull b₁,b₂,b₃∈K mit Norm(b_r)≠1; für p≥5 gibt es dafür genügend Elemente. Setze s_r(a)=κ_r/(a−b_r), κ_r∈K* beliebig, und
`A^r_m=s_r(a), B^r_m=s_r(a) D_m`
als F_p-lineare Multiplikationsmatrizen bzw. Kompositionen. Die ursprüngliche geerbte Richtung sei −D_m, beide Baer-Anker seien sichtbar. Verwende Variablen (x,y,t₁,t₂,t₃)∈K⁵ in kohärenten Koordinaten (y wird einmal durch D₀⁻¹ identifiziert), drei T-Spalten t_r, die beiden β-Spalten y und x und p+1 geerbte Spalten mit Nullbedingungen

```
y+x a − Σ_r t_r κ_r a/(a−b_r)=0,     Norm(a)=1.         (RS)
```

Das ist ein echter linearer Code über K (und additiv über F_p), mit Parametern (p+6,p^10,p+2)_{p²}, Dimension fünf über K. Multipliziert man die Auswertungssäulen mit P(a)=∏_r(a−b_r), erhält man als fünf Koordinatenfunktionen P(a), aP(a), −κ_r aP(a)/(a−b_r). Diese sind linear unabhängig als Polynome vom Grad höchstens vier: Auswertung bei b_r isoliert jeweils die r-te Funktion (b_r,κ_r≠0, b_r verschieden); danach bleiben P,aP unabhängig. Also bilden sie eine Basis der Polynome bis Grad vier. Die drei Spalten t_r entsprechen den Parametern b_r, die y-Spalte dem Parameter 0 und die x-Spalte dem Fernparameter ∞ (Leitkoeffizient). Alle gewählten p+6 Parameter sind verschieden, daher ist jede Fünfersäulenmatrix ein umbasierter Vandermondeblock, invertierbar. Der Code hat alle Fünferbedingungen; in der Verkürzung nach T liegen die zwei sichtbaren Baer-Klassen und genau die gewählten p+1 geerbten Hall-Klassen.

**Wichtig:** Das ist kein Code der Länge q+2. Der verkürzte Klassensatz p+3 bestimmt noch keine eindeutige Hall-Ergänzung; er liegt auch in einem regulären Spread. Die Konstruktion betrachtet wirklich eine Teilspreizung des Hall-Spreads, nicht eine volle Hall-Ableitung. Sie prüft präzise, wie weit *lokale* Kopplung allein führen kann.

### 3.2 Alle drei Familien haben Rang 2 über β0

**Hergeleitet.** Für eine geerbte Steigung m sei π_m die F_p-lineare Isomorphie (X,Y)↦Y−mX in die natürliche Hall-Feldkoordinate F. Weil dieselbe Gerade durch Q und θR geht, gilt als Matrixrelation
`D_m π_m = π_m M_{θ^{-1}}`.
Dabei ist M_{θ^{-1}} die Multiplikation im natürlichen Hall-Feld F, nicht im neuen Feld K.

Im r-ten Teilcode ist die Punktkarte A_m=s(a)∈K, s(a)=κ/(a−b), mit Norm(b)≠1, b≠0. Eine andere Wahl des Schnitts, die β0 unverändert lässt, addiert zu allen A_m dieselbe F_p-lineare Matrix T. Hätte die Familie Rang 1, so gäbe es eine gemeinsame Isomorphie Ω:V→F und Skalare f(a) mit (s(a)+T)π_m=Ω M_{f(a)}. Da Multiplikationen in F mit M_{θ^{-1}} kommutieren, folgt notwendigerweise für eine feste Matrix J=Ω M_{θ^{-1}} Ω⁻¹:

```
(s(a)+T) D_m = J(s(a)+T)   für alle a, Norm(a)=1.       (R)
```

Diese Gleichung gilt auch, wenn ein einzelnes c_m=0 ist. Schreibe im Endomorphismenraum von K die eindeutigen Zerlegungen T=t+wτ, J=j+vτ mit t,w,j,v∈K und τ Frobenius. Für D_m=a dτ (Norm(d)=n⁻¹) spaltet (R) sich in die K- und τ-Komponente:

```
w ā d̄ = j(s(a)+t)+v w̄ ,
(s(a)+t) a d = j w + v( s̄(a)+t̄ ).
```

Auf Norm(a)=1 ist ā=a⁻¹. Multipliziere die erste Gleichung mit a(a−b); das ergibt ein Polynom vom Grad höchstens zwei,
`w d̄ (a−b)=jκ a+(jt+v w̄)a(a−b)`.
Es hat p+1≥6 verschiedene Nullstellen, also ist es identisch null. Einsatz a=0 gibt w=0, Einsatz a=b gibt j=0. Die zweite Gleichung reduziert sich damit auf

```
(κ/(a−b)+t) a d = v( κ̄ a/(1−b̄ a)+t̄ ).
```

Nach Multiplikation mit (a−b)(1−b̄a) ist es eine Polynomgleichung vom Grad höchstens drei. Wieder ist sie eine Identität, da p+1≥6. Einsatz a=b liefert links κ b d(1−Norm(b))≠0, rechts null. Widerspruch. □

Somit gibt es für **jedes** p≥5 explizite echte kurze Codes, deren drei gekoppelte Hall-Familien in dieser lokalen Normalform nicht Rang 1 haben, obwohl alle fünf Koordinatenblöcke unabhängig sind und die zwei Baer-Anker gleichzeitig existieren. Der Schluss aus (Q),(H),(G) und wenigen Hall-Klassen auf Rang 1 ist damit als allgemeine lokale Implikation widerlegt. Ein Schluss, der zwingend die volle große Menge |M|=p²−p−h benutzt, bleibt möglich. Lemma C zeigt gerade, dass diese Länge nicht durch die kleine reguläre Teilkonstruktion erreicht werden kann.

### 3.3 Keine automatische multiplikative Paarung verborgener Werte

**Hergeleitet.** Auch die Hoffnung, aus (H) und (G) allein die Paarung der zwei verborgenen Quotientenwerte zu erzwingen, scheitert bereits rein regulär. In F_q, q ungerade, nehme alle z∈F_q\{0,1,2}, die q−3 Tripel

```
A_z=1/(2z), B_z=−1/(z−1), C_z=1/(2(z−2)).
```

Die drei Folgen sind injektiv und nichtnull; ihre drei punktweisen Quotientenfolgen sind Möbius-Abbildungen und injektiv. Sie erfüllen H exakt. Alle G-Matrizen sind invertierbar: nach Multiplikation jeder Spalte mit z(z−1)(z−2) entstehen die Auswertungen dreier unabhängiger quadratischer Polynome; für drei verschiedene z ist der zugehörige Vandermondeblock invertierbar. Als F_p-Matrizen sind dies reguläre Graphspreads. Die zwei fehlenden invertierbaren Werte in jeder Folge und jeder Quotientenfolge sind eindeutig (die reguläre Ergänzung der partielle Spreizung).

Es gibt dennoch keine Paarung der jeweils zwei fehlenden A- und B-Werte, die die zwei fehlenden Quotienten A/B produziert. Sonst wäre A/B über einer vollständigen Paarung zweier Kopien von F_q* eine dritte Permutation von F_q*. Das Produkt aller Werte einer solchen Quotientenfolge wäre (-1)/(-1)=1, aber das Produkt aller Elemente von F_q* ist -1 (q ungerade). Widerspruch. Der Test betrifft H/G isoliert, nicht die spezielle Spurform D_m eines vollen Hall-Quotienten. Er begründet, weshalb die linearen verborgenen Tangenten aus §1.1 nicht ohne weitere Information zu gemeinsamen Spalten verklebt werden dürfen.

## 4. Teilfrage 3: unabhängige Rechnungen

### 4.1 Kern K25 und die zwei Baer-Anker

**Nachgerechnet.** Der eigene Prüfer `coupled.cpp` verwendet die tatsächlichen natürlichen Hall-Matrizen σ_m=−D_m, keine Punktzähler aus Opus' hk.c/dd.c. Für eine bereits vergebene Matrix C_i (C_i=A_iD_i) ist der zulässige Kandidat C_j in der Ein-Baer-Fassung durch
det(C_j−C_iσ_i⁻¹σ_j)≠0
eingeschränkt; in der Zwei-Baer-Fassung kommt det(C_j)≠0 und det(C_j−C_i)≠0 hinzu. Alle geerbten Dreier werden exakt durch die DD-Interpolante
C_i+(C_k−C_i)(σ_k−σ_i)⁻¹(σ_j−σ_i)
getestet. Die Bitmengen sind die Verschiebungen des nichtsingulären Determinantenkegels. Bei einem Anker darf A_{m1}=0, A_{m2}=I normiert werden; bei zwei Baer-Ankern A bzw. C am ersten geerbten Punkt auf I, ohne die verbotene restliche Translation.

Der K25-Eingang wird aus Opus' `probes.py` / `output.txt` genau rekonstruiert: verstecktes geerbtes Paar 0,1, Teilmengenpositionen 5,11,2,9,4,10,22,17,6,1,8,15. Position 22 ist die Baer-Klasse, die übrigen Positionen bezeichnen die lexikographischen geerbten Hall-Slopes mit Offset zwei. Gemeinsame Skalierung macht die benutzte Baer-Klasse zu β0; bei diesem hh-Eingang kann man die zweite spurfreie Partnerklasse stets sichtbar hinzufügen.

| Eingabe | besuchte Knoten | Resultat |
|---|---:|---|
| K25, eine Baer-Klasse + 11 geerbte | 1 149 498 | 0, vollständig |
| K25 ohne erste geerbte Klasse | 27 500 | konkreter Zeuge, unabhängig als alle Punktbedingungen geprüft |
| K25, zwei Baer-Klassen + 11 geerbte | 1 002 797 | 0, vollständig |
| p=5, zwei Baer-Klassen + alle 20 geerbte (dd) | 790 530 | 0, vollständig |
| p=5, zwei Baer-Klassen + 19 geerbte (dh; ein festes verborgenes geerbtes Element) | 794 309 | 0, vollständig |
| p=5, zwei Baer-Klassen + 18 geerbte (hh; gewähltes Paar 0,1) | 799 799 | 0, vollständig |

Die letzten beiden numerischen Repräsentanten beanspruchen nicht für sich allein eine vollständige neue Klassifikation aller versteckten Paarbahnen; diese ist durch Opus T25 schon separat gerechnet. Für p=5 ist das Ergebnis also eine Reproduktion und methodische Probe, kein neuer Satz zur Existenz. Die ersten beiden Zeilen bestätigen gerade K25 und eine Streichung unabhängig bei anderer Normierung/Verzweigungsregel.

### 4.2 Der zusätzliche dritte gekoppelte Quotient an sämtlichen K25-Sechserpräfixen

**Hergeleitet/Nachgerechnet.** Im Zwei-Baer-Test werden die vollständig erhaltenen 1 406 Sechserpräfixe gespeichert, die jeweils für sich alle bisherigen notwendigen Bedingungen erfüllen. Für zwei Präfixe r,s gibt es zu jeder geerbten Stelle j die Domäne

```
U_j^{rs} = { X Y⁻¹ : X∈D_j^r, Y∈D_j^s }.
```

Da beide äußeren Baer-Koordinaten gleichzeitig verschwinden, sind dies genau die Quotientendomänen von Lemma Q (die zusätzliche Richtung m₁ normalisiert auf I). Für j≠m₁ werden alle Quotienten mit singulärer Differenz zu I ausgeschlossen; I selbst gehört an m₁. Dann gelten der punktweise Filter, erzwungene Singleton-Kollisionen und die iterierte paarweise Stützungsprüfung aus meinem vorherigen Bericht. Keine echte Fortsetzung geht durch diese Filter verloren.

Anschließend werden **alle Dreiecke** des verbleibenden Paargraphen geprüft. Ein zusätzlicher H-Filter ist: Zu jeder sichtbaren Stelle müssen gleichzeitig X∈D^a_j, Y∈D^b_j, Z∈D^c_j existieren, so dass XY⁻¹, YZ⁻¹, XZ⁻¹ in den drei jeweiligen durch Stützung gefilterten Quotientendomänen liegen. Dies ist stärker als drei separat nichtleere Mengen. Im Prüfer werden die zulässigen Paare der wirklichen Matrixwerte pro Stelle in Bitmengen gespeichert; ein Dreieck muss in jedem dieser lokalen tripartiten Graphen einen gemeinsamen Matrixtripelwert haben. Danach wird G für alle Dreier der bei allen drei Präfixen tatsächlich schon festgelegten Klassen getestet. Nicht belegte Klassen werden im G-Test nicht willkürlich festgesetzt. Es gibt keine Suchgrenze in diesem p=5-Register, Paar- und Dreierfilter; es ist aber ausdrücklich keine gemeinsame volle Suche aller Fortsetzungen.

| Teststufe | Anzahl |
|---|---:|
| Ungeordnete Präfixpaare | 987 715 |
| punktweise negativ | 300 878 |
| Singleton-Kollision | 427 123 |
| Stützungsfilter | 84 473 |
| Paar-Kanten | 175 241 |
| Dreiecke aus diesen Kanten | 3 746 829 |
| danach durch gemeinsames H-Matrixtripel negativ | **2 125 599** |
| anschließend durch G auf gemeinsam festgelegten Stellen negativ | **85 764** |
| verbleibende Dreiecke der Relaxation | **1 535 466** |

Der dritte Quotient hat somit einen konkret messbaren Mehrwert: ca. 57 % der vorher nach Paarbedingungen akzeptierten Dreiecke scheitern schon punktweise an der gemeinsamen Matrixwahl; G beseitigt weitere. Er macht aber hier die Relaxation nicht vollständig leer. Weil der einzelne K25-Baum ohnehin vollständig leer ist, folgt aus dieser Rechnung keine neue Nichtexistenzaussage für Ordnung 25.

### 4.3 Ordnung 49

**Nachgerechnet, ausdrücklich begrenzt.** Bei zwei sichtbar gewählten spurfreien Baer-Ankern und allen 42 geerbten Klassen (dd) endet ein einzelner Familienbaum nach 2 000 000 Knoten im Limit. Kein Ausschluss daraus. Ein anderer Lauf speichert 256 Siebenerpräfixe, je aus einem verschiedenen Zweitmatrixzweig, mit fester deterministischer Diversifizierung. Alle 32 640 Paare dieses Registers fallen:

- 27 072 schon punktweise;
- 5 532 durch kollidierende Quotienten-Singletons;
- 36 erst durch Stützungsfortpflanzung;
- **keine Kante**.

Das ist eine ausgewiesene Stichprobe im Raum möglicher Präfixe, keine vollständige Aufzählung aller Zweitmatrixzweige oder Fortsetzungen. Es spricht dafür, dass ein gemeinsam gekoppelt verzweigender Solver bei p=7 früher zum Ziel kommen könnte; gerade die paarweise vollständige Suche wurde hier nicht ausgeführt.

### 4.4 Algebraische Gegenproben und echte kurze Codes

**Nachgerechnet.** `carrier.cpp` enumeriert alle eingebetteten F_{p²}-Körper in M₂(F_p) durch irreduzible charakteristische Polynome, und alle projektiven invertierbaren Z. Es überprüft die Ränge der bilinearen Spurform in Lemma C und die Zahl der möglichen verschiedenartigen Ausgaben bei Rang zwei und gleichen Körpern für jede Determinantenvorgabe. Bei Rang eins prüft es genau die einzige außergewöhnliche A-Richtung und die feste B-Richtung auf den anderen. Die Schranke folgt dann wie im Handbeweis aus der Injektivität beider Folgen.

| p | eingebettete Körper | projektive Z | Maximum Rang 2, verschiedene Körper | Maximum gleicher Körper |
|---:|---:|---:|---:|---:|
|5|10|120|12|6|
|7|21|336|16|8|

Die reellen Hall-Traceless-Matrizen D werden für p=5 vollständig (20) und p=7 (42) mit fester Determinante, Spur null und paarweise nonsingulären Differenzen kontrolliert. `check.py` prüft unabhängig in Punktkoordinaten den positiven K25-minus-Zeugen, die reguläre Q/H/G-Negativkontrolle zur Paarung verborgener Werte für p=5,7 und die Dickson-Kongruenz für p=5,7,11.

`local_construct.py` erzeugt direkt die allgemeine Konstruktion aus §3.1, unabhängig vom Suchprogramm, einschließlich tatsächlicher Fünfer-Rangprüfungen in F_p-Koordinaten und einer vollständigen Prüfung der Rang-1-Definition durch alle p^4 β0-wertigen Schnitttranslationen. Für jede Translation wird getestet, ob die zwei Werte an einer Parameterbasis eine von m unabhängige Quotientenrichtung außerhalb F_p haben. Dies ist äquivalent zur Existenz des gemeinsamen Isomorphismus Ω (für eine von null verschiedene Karte; eine Nullkarte wird zugelassen).

| p | geerbte Klassen | Codelänge | Fünferblöcke unabhängig | Rang 1 in den drei Familien |
|---:|---:|---:|---:|---|
|5|6|11|462|nein, nein, nein|
|7|8|13|1 287|nein, nein, nein|
|11|12|17|6 188|nein, nein, nein|

Die Ausgaben enthalten die tatsächlichen Matrixlisten der drei Familien (lokale Gegenbeispiele, keine Zielcodes der Länge p²+2) und sämtliche gewählten Steigungen, Feld- und Einbettungsparameter.

## Was sich ergibt

1. **Hergeleitet:** Der Rang-1-Ansatz von R1 ist nicht der einzige Weg zu vollständigen Tangenten. Die zwei verborgenen Komponenten der benachbarten Quotienten liefern lineare Resttangenten und damit die niedriggradige Segre-Kongruenz (S). Der fehlende Schluss ist eine *gemeinsame* algebraische Identität oder ein kompatibles Tangentensystem, nicht die Existenz weiterer Tangenten als solcher.
2. **Hergeleitet:** (C-Hall) macht den dritten Quotienten zu einem quantitativen Hindernis. Ein vollständiger Hall-Gegenkandidat muss bei jedem sichtbaren spurfreien Baer-Ankerpaar wenigstens einen der Nachbarquotienten weit von den passenden regulären Trägern entfernt halten. Die echte allgemeine lokale Rang-2-Konstruktion zeigt, dass hierzu die große Menge von q−p−h geerbten Klassen wesentlich ist.
3. **Vermutet (kein Eingang):** Die aussichtsreichste nächste Prüfung ist nicht die Rang-1-Implikation für kleine K25-Kerne, sondern der simultane Fall großer *nichtregulär markierter* Nachbarspreads. Rechnerisch sollten die beiden Familien schon während der DD-Verzweigung gleichzeitig gehalten werden (p=7: 256 verteilte Siebener ohne Paar-Kante); analytisch muss man entweder die Kopplung an die übrigen Baer-Klassen in die gebrochen-linearen Träger einbringen oder die Koeffizienten von (S) über drei Familien gemeinsam beherrschen. Ein solcher Schluss auf den vollen Hall-Ausschluss ist hier nicht erreicht.

## Reproduktion

Beigefügte Skripte und Referenzen; POSIX `run.sh`, C++17 und Python 3 (Standardbibliotheken), maximal zwei Rechenprozesse. `source-sha256.txt` protokolliert die gelesenen Repo-Eingänge; keine Repo-Änderung. Die numerische Klassifikation der Hall-Ebene und die Bruck-Ergänzung sind übernommene Eingänge. Keine Lean-Ausführung und keine unabhängige Fachgegenlesung dieses Berichts.

**Nachgerechnet (Laufvermerk):** Der vollständige frische Replay mit `PYTHONSAFEPATH=1 sh run.sh` endete nach 2 min 18,759 s mit Rückgabecode 0. Sämtliche Referenzausgaben waren byteidentisch, einschließlich des vollständigen K25-Paar-/Dreierregistertests und der unabhängigen Konstruktion für p=5,7,11. Standardfehler leer.
