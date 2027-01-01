# Stärke 5 / P4 – MAX2 mit echter Mehrsternkopplung: Richtungsebenen, Zweiklassen-Satz und Flock-Rest

**Ergebnis zuerst.** MAX2 ist nicht abgeschlossen: Die zusätzliche Kopplung erzwingt bisher weder drei maximale Punkte noch einen regulären Zweierquotienten. Es gibt aber einen neuen typfreien, sehr niedrigen **Regularitätseingang**: An einem Paar von Spalten lässt sich aus den gekoppelten Kantenwerten für jede der p+1 Richtungen eines Bruck-Lochs eine punktierte affine Ebene AG(2,p) gewinnen. **Zwei gemeinsame Parallelklassen zweier dieser Ebenen genügen für einen regulären Zweierquotienten, für jede ungerade Primzahl p.** Nicht erst 26 oder 35 ganze Körperkomponenten. Das sind zwei Partitionen derselben Indexmenge, keine angenommenen gemeinsamen Körperträger. Der Beweis verwendet Rédei–Megyesi und die Regularität symplektischer Spreizungen über Primkörpern. Bei 49 kann eine einzige gemeinsame Klasse echt nichtregulär sein; die gesamte so markierte Teilklasse hat nur 294 nichtreguläre normalisierte Tabellen und gehört zur Flock-Form. Keine Aussage über die Anzahl isomorpher Typen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz RK:** Äquivalenz der vierfachen Direktheit mit gekoppelten Kantenlisten, Dreiecksgleichung und lokalen Dreier-Rängen; vollständige Rekonstruktion aus zwei Zeilen. | H/N, §§2–3 | beliebiges p, Bruck-Ergänzung zweier Löcher; algebraischer Teil auch für kurze Systeme |
| **Satz AG:** Die geometrisch gekoppelte Kantenliste auf jeder Lochrichtung induziert AG(2,p) mit gesetztem fehlenden Punkt; exaktes Linienzahngesetz für jede Kante, nicht bloß Momente. | H/N, §4 | typfrei |
| **Satz ZK:** Haben zwei Richtungsebenen zwei gemeinsame Parallelklassen, ist die Spreizung regulär. Rangsperre 2 oder 4 für ihre kombinierten Koordinatenräume. | H/Ü/N, §5 | alle ungeraden **Primzahlen** p, nicht beliebige Primzahlpotenzen |
| **Satz R3:** Drei Richtungsebenen rekonstruieren im nichtregulären Fall eindeutig den gesamten markierten Matrixsatz, bis auf gemeinsamen Basiswechsel rechts. | H/Ü, §5 | p prim, tatsächliche Verwirklichung vorausgesetzt |
| **Satz FL:** Eine durchgehend gemeinsame Parallelklasse ist genau eine Translationsrichtung des Matrixsatzes. In Ordnung 25/49 reicht schon eine Klasse zwischen zwei Richtungsebenen für die Flock-Form oder Regularität. | H/N, §6 | erster Teil allgemein; zweiter Teil vollständig für p=3,5,7 in der normalisierten Klasse |
| **Satz MR5:** Bei zwei nicht ergänzbaren Sternen einer [q+1,4]-Basis sind unter den 2(p+1) Richtungsfasern beider Löcher höchstens vier mit leerer Kantenfarbe, Seiten zusammen gezählt. Fünf solche Richtungserfolge erzwingen PE an mindestens einem der beiden Sterne. | H unter MAX2, §7 | p≥7, MAX2 aus Nachtrag 438 noch C; §§2–6 hängen nicht von MAX2 ab |
| **Satz SQ:** Beide fehlenden 2×2-Matrizen einer echten Zeile werden aus ersten/zweitgradigen Potenzsummen als Quadratwurzel eines Polynoms vom Grad ≤2 rekonstruiert, ohne p⁴-Matrizenliste. | H/N, §8 | p ungerade, paarweise invertierbare Differenzen vorausgesetzt |
| Room-Gegenprobe: echte paarorthogonale Einfärbungen auf q−1 Ecken, alle Farben benutzt, lokal vollständige Spreizzeilen, alle Richtungen zugleich; der AG-Test streicht sämtliche Kanten bei p=5,7. Hybrid erfüllt sogar die exakte Rekonstruktion einer Seite. | H/N, §9 | p=5,7; **keine** Gegenbeispiele zum q-Pseudo-Bogen oder zum MDS-Fernziel |
| Erzwingung zweier gemeinsamer Klassen / fünf Maximalrichtungs-Erfolge aus voller MR-Kopplung | V, offen, §10 | kleinste neue Hürde; kein P4-Ausschluss bei 49 |

**Lesestand.** GitHub Justus42/covering-arrays-theory, main nach #954, während der Arbeit #955 (HEAD 47ea84970408bf6af9a8966f995c413fbb3193ac). Gelesen: METHODENPILOT_CA_DOT.md §§2–7 (Nachtrag 438), STAERKE5_KOERPERBLOCK_KERN_OPUS.md §§3–6, STAERKE5_RA_DIREKT_OPUS.md §§1–5, KATALOG_SPREIZUNGEN_49_DOT.md, THEOREMS Nr. 403, 461, 462, 468, 470. Keine Änderung am Repo, kein Lean-Lauf, keine Fremdgegenlese; keine Neuheitsbehauptung. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. Originalquellen in §11.

## 1. Ausgang und Quantoren

[Ü] P4 (Nr. 468): Jeder additive [p²+1,4]-MDS-Code über der Symbolgröße q=p² habe einen regulären Zweierquotienten (Spreizung in PG(3,p)). P4 genügt für den Ausschluss einer additiven Stärke-5-Länge q+2. Bei p=3,5 trägt P4 (Nr. 468/470). Nachtrag 439: Sanchez beansprucht P5 stärker; **keine** Erstpriorität für P5. P4 für p=7 und allgemeine Primzahlen bleibt Ziel.

[Ü] MAX2 (Nachtrag 438, eigene Vorarbeit C): Eine Bruck-ergänzbare q-Pseudo-Bogenform in PG(5,p), p≥7, hat entweder eine Ergänzung zum Pseudo-Oval oder höchstens zwei maximale Projektivpunkte. Maximal bedeutet: Der Punkt liegt außerhalb aller Sekanten, also in genau einer Tangente an jeder Komponente. Hier verwenden wir nur diese Aussage und, wo ausdrücklich genannt, die dortige Zweipunkt-Kopplung (§7).

[H] Sei D eine hypothetische additive [q+1,4]-Basis, im dualen Modell q+1 Unterräume U_i der Dimension 2 in F_p^8, je vier direkt. Nach Quotient an a oder b liegt ein q-Pseudo-Bogen vor. An einem Paar a,b bleiben q−1 Komponenten in F_p^4, also Defizienz 2. Die Bruck-Ergänzung existiert eindeutig für p≥3 (Nr. 470, Gegenlese, Punkt 3); zwei fehlende Komponenten heißen W,V. MAX2-Ziel ist nicht dasselbe wie P4: PE an einem beliebigen Einzelstern impliziert ohne PO noch keine Regularität. PE an wenigstens einem von drei Fastebenen-Sternen **an jedem** Dreierschnitt des Stärke-5-Codes genügt dagegen nach RA/Ramsey (Nr. 403, RA-Direkt §2). Ein regulärer Zweierquotient genügt direkt nach P4/HL. Wir halten beide Hebel getrennt.

## 2. Exakter Kantenlift über einem Loch (RK, Vorwärtsrichtung)

[H] Schreibe Spaltenvektoren, Matrizen wirken links. Wähle einen Schnitt von U_a+U_b als Z=V₀⊕W, wobei V₀ das zweite Bruck-Loch V ist. Auf J, |J|=q−1, hat jede sichtbare Komponente die Form

    U_j = {(X_j v, Y_j v, v, M_j v): v∈F_p²}.          (1)

Dabei sind M_j invertierbar und paarweise verschieden mit invertierbaren Differenzen; die fehlende Nullmatrix gehört zu V. Die vier Koordinatenblöcke sind U_a,U_b,V₀,W.

Für j≠k setze die **symmetrischen** Kantenmatrizen

    A_jk=(X_j−X_k)(M_j−M_k)^−1,
    B_jk=(Y_j−Y_k)(M_j−M_k)^−1.                       (2)

Der Schnitt des Sekantenraums U_j+U_k mit der affinen Faser (0,0,0,w)+U_a+U_b ist der Punkt

    P_jk(w)=(A_jk w,B_jk w).                           (3)

Denn die V-Koordinaten summieren sich zu Null und (M_j−M_k)v=w. Für jedes w≠0 gilt:

* Die q−2 A-Farben bzw. B-Farben der an einem j inzidenten Kanten sind paarweise verschieden. Direktheit von {b,j,k,l} bzw. {a,j,k,l} liefert sogar die Invertierbarkeit der entsprechenden Matrixdifferenzen.
* Alle geordneten Farbpaare P_jk(w) sind verschieden; gleiche Zellen würden einen Nichtnullschnitt zweier Sekantenräume liefern, bei einer gemeinsamen Ecke in deren Komponente, die nicht in der Lochfaser liegt; bei disjunkten Kanten durch Vierer-Direktheit ausgeschlossen.
* Bei einem Dreieck j,k,l gilt

    (A_jk−A_jl)(M_j−M_k)=(A_jl−A_kl)(M_k−M_l)

und dieselbe Gleichung für B. Elimination liefert die echte zusätzliche Kopplung

    Q(j,k,l)=(B_jk−B_jl)(A_jk−A_jl)^−1
            =(B_jl−B_kl)(A_jl−A_kl)^−1.              (TC)

Die Ausdrücke sind invertierbar (Differenzen an gemeinsamen Ecken), und auch die dritte Wahl ist gleich. Die 2-Räume E_jk={(w,A_jk w,B_jk w)} eines Dreiecks liegen in demselben 4-Raum, nämlich y=Qx+Rw mit R=B_jk−Q A_jk. Sie sind paarweise disjunkt.

**Lokaler Vierer-Rang.** Für feste j und drei andere Ecken k,l,m muss

    rank [[ A_jl−A_jk, A_jm−A_jk ],
          [ B_jl−B_jk, B_jm−B_jk ]] = 4.               (SR)

Das ist exakt der 8×8-Blockrang der vier sichtbaren Komponenten minus 4: Eliminiere j,k mit (1), multipliziere Restblock l rechts mit (M_l−M_j)^−1 und analog m. Der Restblock ist die angegebene 4×4-Matrix. Gleichwertig: die drei E-Räume an j sind direkt.

**Rekonstruktion allein aus zwei Zeilen.** Markiere r,s∈J. Verschiebe und normiere M so, dass M_r=0, M_s=I; das verschiebt die Lage des zweiten Lochs, ändert aber A,B nicht. Dann X_r=Y_r=0 durch einen weiteren affinen Scherwechsel; X_s=A_rs,Y_s=B_rs. Für k∉{r,s}:

    M_k=(A_sk−A_rk)^−1(A_sk−A_rs),
    X_k=A_rk M_k, Y_k=B_rk M_k.                         (R)

Damit ist bei der Rekonstruktion **kein** freier zweiter Transport je Kante erlaubt. Der einzige verbliebene Basiswechsel ist der gemeinsame rechte Faktor, vor der Normierung. Dies liefert einen exakten, kleinen Test einer vorgeschlagenen Kantentabelle, nicht die Aufzählung aller Kantentabellen.

## 3. RK, Rückrichtung – reine Dreieckskopplung statt großer Blockliste

[H] Gegeben eine symmetrische Kantentabelle A,B auf J mit |J|=q−1. Verlange (i) beide Differenzen an jeder Ecke invertierbar, (ii) TC für alle Dreiecke, (iii) SR für jede lokale Dreiermenge. Dann existiert die additive [q+1,4]-Basis (1), in der W ein echtes Bruck-Loch ist.

Begründung. Fixiere r. Die Räume E_rj, je drei direkt durch SR, bilden einen Rahmen für die anderen Kanten: TC bedeutet E_jk ⊂ E_rj+E_rk, mit trivialen Schnitten mit den beiden Summanden. Es besteht also für jedes Paar j,k ein invertierbarer Transport T_jk:E_rj→E_rk mit E_jk={u−T_jk u}. Weil bei drei Ecken j,k,l (nicht r) die drei E-Räume an r direkt sind, liefert die 4D-Dreiecksebene von TC unmittelbar

    T_jl = T_kl T_jk.

Denn schreibe ein Element v−T_kl v von E_kl als Summe aus E_jk und E_jl, vergleiche die drei direkten Summanden. Der j-Anteil muss sich aufheben; der k-Anteil ist −T_jk u, der l-Anteil T_jl u. So folgt die Identität für alle u. Wähle einen gemeinsamen 2D-Parameterraum, setze P_r=0, P_j als Einbettungen in E_rj mit dieser kohärenten Transportwahl. Dann E_jk=im(P_j−P_k). Zerlege P_j in die drei Blöcke M_j,X_j,Y_j (Reihenfolge w,x,y). Da die Projektion eines jeden E-Raums auf W bijektiv ist, sind alle M-Differenzen invertierbar. Der fehlende endliche Graph folgt **ohne** Aufzählung: für jedes v≠0 nehmen M_jv genau q−1 Werte in F_p² an. Der fehlende Wert ist −Σ_j M_jv, also ergibt M_* = −Σ_j M_j die letzte Graphmatrix. Verschiebe alle M um −M_*, um (1) zu erhalten.

Nun sind die Vierer mit a und b direkt wegen der M-Differenzen, Vierer mit genau einer Achse wegen (i), Vierer ohne Achsen wegen SR. Die Eliminationsformeln sind exakt die oben angegebenen. Damit trägt die Rückrichtung.

**Folge:** In der Kantenfassung kommt keine zusätzliche unbekannte "globale Geometrie" oberhalb TC/SR mehr vor. Umgekehrt ist eine bloße Kombination zweier orthogonaler Einfärbungen selbst mit vollständigen lokalen Lochzeilen kein MR-Lift. Der Quotient an beliebigen j,k∈J ist durch A,B ebenfalls direkt gegeben: Achsen a,b und die q−3 Graphen Q(j,k,l) für l∈J∖{j,k}. TC erklärt die Identität beider Rekonstruktionsseiten; SR deren DD. In der üblichen Normalform liefert daher (R) eine lineare und TC eine lokale alternative Zertifikatsform.

[N] check.py prüft die volle Kantenrechnung für die RS-Basis über p=3,5,7. matrixcheck.py konstruiert unabhängig von dieser Skalarform direkt 8×2-Koeffizientenblöcke, RS und echte Hermite-/Grad-2-Auswertung. Nach Vierer-Gauß-Normierung mit einem ausgelassenen sichtbaren Block als W werden alle Dreiecksgleichungen und (R) geprüft; in jeder 37. Vierermenge der gewöhnlichen Spalten zusätzlich der direkte 8×8-Rang gegen SR. Hermite hat Längen 7,16,29, also **nicht** die Zielgröße. Die A-Listen spannen dort affin 4 statt 2 Matrixdimensionen. Die Methode ist nicht bloß eine skalare RS-Identität.

## 4. Satz AG – aus der Kantenliste folgen p+1 punktierte affine Ebenen

[H] Für jede Richtung [w]∈PG(W) und jede Kante e=jk betrachte am Zellpunkt (3) die Dreiecke mit F_p-kollinearen drei Zellpunkten:

    B_e(w) = {j,k} ∪ {l: P_jk(w),P_jl(w),P_kl(w) kollinear über F_p}.  (4)

Hier ist F_p-Kollinearität in F_p^4 gemeint, nicht K-Kollinearität über F_{p²}. Die drei Zellpunkte sind verschieden. Wir zeigen: B_e(w) ist eine Linie einer intrinsisch aus A,B bestimmten AG(2,p), allerdings punktiert an der fehlenden Graphmatrix.

Setze v=(M_j−M_k)^−1 w. Die Dreiecksidentität aus §2 und die Invertierbarkeit der A-Differenzen liefern

    P_jk(w),P_jl(w),P_kl(w) F_p-kollinear
        ⇔ (M_j−M_l)v ∈ F_p w.                         (5)

Für die Rückrichtung explizit: Die Vektoren (A_jk−A_jl)w und (A_jl−A_kl)w unterscheiden sich bei Kollinearität um einen Nichtnullskalar. Die exakte Dreiecksidentität erzwingt, dass (M_k−M_l)v ein skalares Vielfaches von w ist. Umgekehrt ergibt die Dreiecksidentität für so ein Vielfaches dieselbe Proportionalität gleichzeitig für A und B.

Wähle nun ein nichtnulliges Zeilenfunktional π_w:W→F_p mit Kern F_p w. Definiere virtuelle Koordinaten der Ecken

    r_j(w)=π_w M_j ∈ F_p²,      r_*(w)=π_w M_* .        (6)

Sie sind alle verschieden, denn M-Differenzen invertierbar; mit fehlendem Punkt sind es q Punkte, also ganz F_p². Die Bedingung rechts in (5) lautet (r_j−r_l)v=0, mithin Kollinearität der r_j,r_k,r_l. **Die Eckenmenge J plus ein fehlender Punkt trägt für jede Lochrichtung eine vollständige desarguessche affine Ebene.** Das ist aus der reinen Zellgeometrie (4) rekonstruierbar, ohne M_j zu kennen:

* B_e hat p oder p−1 Elemente. Jeder Block ist genau eine Linie, bei zwei Ecken eindeutig; je Ecke existieren p lange und eine kurze Linie. Die p+1 kurzen Linien (je p−1 Ecken) sind disjunkt und partitionieren J. Ergänze jede mit demselben neuen Punkt *, den p langen Linien je Ecke muss nichts hinzugefügt werden. Insgesamt q−1 lange, p+1 kurze Linien.
* **Kantengesetz**: Zu jeder Kante gibt es genau p−2 oder p−3 dritte Ecken mit kollinearen Zellen. Letzteres genau wenn * auf der Linie der Kante liegt. Für jedes w gibt es (p+1) C(p−1,2) kurze Kanten, über alle w also (p+1)² C(p−1,2) Defizite. Bei 49 sind es 120 je Richtung, 960 insgesamt. Dreiecke: je Richtung p(p+1) C(p,3)−(p+1) C(p−1,2), bei p=7 genau 1840, insgesamt 14720 Richtungs-Dreiecke.
* Fixiere e=jk und zähle die Defizite über w: Das sind genau die projektiven Eigenrichtungen von (M_j−M_k)^−1(M_j−M_*) auf dem Parameterraum. Die Anzahl ist 0,1,2 oder p+1; bei p+1 ist das Verhältnis ein Nichtnullskalar aus F_p. Die beiden sichtbaren Graphen gehören dann zum selben Regulus durch die beiden Löcher. In regulären Spreizungen sind nur 0 oder p+1 möglich. Der kurze Block durch * markiert also echte Regulusinzidenzen bzw. deren nichtreguläre Einzelschnitte.
* Die Inzidenz ist stärker als die bloße Zahlenbilanz. Eine andere Art Test: Für eine Kante e und feste w, fasse die Strahlen zu allen übrigen Kanten an j bzw. k zusammen. An jeder Seite sind sie paarweise verschieden (SR). Überlappungen können nur über dieselbe dritte Ecke l entstehen, denn für l≠m müssten sich die Bilder der beiden Restblöcke im Vierer-Rang schneiden. Genau p−2 oder p−3 Strahlenpaare überlappen. Das benutzt die vierfache Direktheit, nicht einen künstlichen Gradtest. Denn der Quotient nach j,k hat die beiden 2D-Bilder von E_jl−E_jk bzw. E_km−E_jk als disjunkte Spread-Komponenten, wenn l≠m.

[N] RS full p=3,5,7, beide Löcher: alle Kanten erfüllen (4) und das Defizitgesetz exakt; 12, 30, 56 Linien in der voll rekonstruierten AG(2,p), p+1 kurze, q−1 lange. planes.py vergleicht direkt alle aus Dreiecken gewonnenen Linienmengen mit den üblichen Punktkoordinaten. matrixcheck.py prüft (5) an allen Dreiecken und allen p+1 Richtungen in den kurzen echten Hermite-Modellen; 4, 214, 2189 Treffer bei p=3,5,7. In diesen kurzen Formen wird **nicht** die volle Linienzahlschwelle behauptet. Room und Hybrid in §9 verfehlen bei p=5,7 das Kantengesetz an jeder einzelnen Kante (0 statt mindestens p−3 kollinearer Dritter).

## 5. ZK: zwei gemeinsame Parallelklassen ⇒ regulär (alle ungeraden Primzahlen)

### 5.1 Symplektische Rangsperre (H/Ü)

Normalisiere M_*=0. Ein vollständiger Spreadset besteht aus q Matrizen einschließlich 0. Hat sein F_p-linearer Spann Dimension ≤3, so gilt eine nichttriviale Relation tr(CM)=0 für alle M. C muss invertierbar sein: Wäre C Rang 1, hätte die Relation die Form u M v=0 mit u,v nichtnull, im Widerspruch dazu, dass die Mv über alle q Vektoren laufen. Schreibe C mit Einträgen c_ij. Die invertierbare Matrix

    S = [[c21,c22],[-c11,-c12]]

hat (SM)_12−(SM)_21=tr(CM). Nach dem Koordinatenwechsel W→SW sind also alle Graphmatrizen symmetrisch. Ihre Graphen, samt beiden Achsen, sind total isotrop für die nichtentartete alternierende Form (v,w),(v',w') ↦ vᵀw'−wᵀv'. Es ist eine Spreizung von W₃(p).

[Ü] Ball–Govaerts–Storme, *On ovoids of parabolic quadrics*, Theorem 8 (Original-PDF §3, S. 11), zeigt die Regularität **jeder** Spreizung von W₃(p) für p prim. https://web.mat.upc.edu/simeon.michael.ball/ovoidsofparabolics.pdf. Somit bei primem p kein nichtregulärer Spann von Rang 3 (auch nicht Rang 2). Umgekehrt haben reguläre Spreads in einer Markierung zweier ihrer Komponenten Matrixspann 2: Feldreduktion und Achsentransformation geben eine Links-/Rechtsfassung der Multiplikationsmatrizen von F_{p²}. **Rangsperre: Spann 2 oder 4.**

Zwei verschiedene Lochrichtungen [w₀],[w₁] liefern die Koordinatenräume R_w = {(π_w M_j v)_(j∈J∪{*}):v∈F_p²} ⊂ F_p^q, je Dimension 2. Ihr Summenrang ist genau der Matrixspannrang (π₀,π₁ unabhängig). Im nichtregulären Fall ist er 4, im regulären Fall 2. Ein gemeinsamer nichtnulliger affiner Kovektor nach Fixierung von * genügt also. Eine bloß gemeinsame Faserpartition ohne lineare Wertzuordnung ist schwächer (siehe §6).

### 5.2 Zwei gemeinsame Klassen genügen ohne Annahme der Wertzuordnung (H/Ü)

**Satz ZK.** Die Richtungsebenen zu zwei verschiedenen w sollen auf **derselben** Eckenmenge (einschließlich *) zwei identische Parallelklassen besitzen. Dann ist S regulär.

[H] Wähle unabhängige Zeilen π₀,π₁. Mit linearen Koordinaten in der ersten Richtungsebene sind die beiden gemeinsamen Klassen durch a=const und b=const gegeben; deren Punktkoordinaten laufen über ganz F_p². Durch die gemeinsame Faserpartition besitzt die zweite Richtungsebene eine Koordinatisierung mit zwei Permutationen f,g von F_p (beide fixieren 0). In den **ursprünglich gemeinsamen** Domainkoordinaten lautet ihr zweiter Zeilenvektor

    r_1(a,b)=f(a) u+g(b) v,

mit festen unabhängigen u,v∈F_p²; der erste lautet (a,b). Weil die M-Differenzen invertierbar sind, sind (1,0) und u unabhängig (Paar mit gleichem b), ebenso (0,1) und v (gleiches a).

Entscheidender zusätzlicher Schritt: Für **jede** nichtnullige Zeilenkombination der beiden Zeilen ist der Vektor der Matrixwerte injektiv, insbesondere ist

    (a,b) ↦ (a,0)+f(a)u + (0,b)+g(b)v                     (7)

eine Bijektion auf F_p². Die beiden p-Punkt-Mengen L={(a,0)+f(a)u}, R={(0,b)+g(b)v} faktorisieren also die additive Gruppe F_p² eindeutig.

**Tiling-Lemma (H aus Ü).** Zwei p-Punktsets mit eindeutiger Summe F_p² können nicht beide nichtkollinear sein. Beweis: Für jedes nichttriviale additive Zeichen mit Kern einer Richtung gilt Fourier(1_L)·Fourier(1_R)=0 (Faltung ist konstant 1). Die Summe von p p-ten Einheitswurzeln ist genau dann Null, wenn jede Wurzel einmal vorkommt; denn das Kreisteilungspolynom 1+z+…+z^(p−1) ist minimal und die Koeffizientensumme p. Die Null entspricht einer Richtung, die von der Punktmenge nicht bestimmt wird. Also sind die beiden Mengen bestimmter Richtungen disjunkt. [Ü] Rédei–Megyesi: Eine nichtkollineare p-Punktmenge in AG(2,p) bestimmt mindestens (p+3)/2 Richtungen (Somlai 2024, Theorem 1.1, Originalartikel mit eigenem Beweis, https://doi.org/10.1007/s00013-024-01979-x). Zwei solche Richtungszahlen übersteigen p+1. Daher ist mindestens eine der beiden Mengen eine Gerade.

Wegen der Unabhängigkeit der beteiligten Vektoren folgt aus einer Geraden L bzw. R, dass f bzw. g affine-linear ist (bei Fixierung von * sogar linear). Damit erfüllt der Matrixsatz eine nichttriviale lineare Relation zwischen seinen zwei Zeilen (ein gemeinsamer Kovektor). Die Rangsperre aus §5.1 gibt Regularität.

Dies ergibt ZK für **alle ungeraden Primzahlen**, ohne Typannahme und ohne Rechnung. Für p=p₀^h, h>1, ist weder die benutzte Form des Richtungslemmas noch die Regularitätsklassifikation direkt verfügbar; nicht übertragen.

### 5.3 Rekonstruktion R3 (H aus §5.1)

Seien drei verschiedene Richtungs-Affinebenen eines nichtregulären Spreadsets bekannt (als beschriftete Inzidenzsysteme). Fixiere den Punkt * als Null. In jeder echten AG(2,p) sind zwei Koordinatisierungen, deren gemeinsame Linien erhalten bleiben, durch ein GL₂(F_p) verbunden (Fundamentaltheorem, für den Primkörper ohne Automorphismenanteil). Alternativ rekonstruiere Addition in der Ebene per Parallelogramm, dann Skalare durch wiederholte Addition. Wähle die Zeilenfunktionale als π₁,π₂,π₁+π₂ (durch Skalierung der ersten beiden möglich). Die koordinatisierten Punktlisten r,s,t müssen nach Basiswechseln R,S,T die Gleichung rR+sS=tT erfüllen. Fixiere R=I, also den gemeinsamen rechten Basiswechsel. Aus zwei verschiedenen Ebenen im nichtregulären Fall folgt Rang([s|t])=4 nach §5.1. Die Gleichung hat daher höchstens eine Lösung (je Spalte lineare Auflösung); bei echter Verwirklichung genau eine mit invertierbaren S,T. Aus den ersten beiden Zeilen folgt bereits M_j, der dritte Bildraum legt das Alignment fest. **Im Rang-4-Rest genügen drei beschriftete AG-Ebenen, um die ganze Spreizung eindeutig wiederherzustellen (bis auf gemeinsamen rechten Basiswechsel).** Eine vierte Richtung liefert einen neuen unabhängigen Konsistenztest, nicht neue freie Matrizen. Die Aussage ist über tatsächliche Realisierungen; nicht jede Liste von 3 Affinebenen hat eine Lösung.

## 6. Schärfe bei einer einzigen gemeinsamen Klasse – Flock-Rest

### 6.1 Allgemeine Translationsbedingung (H)

Eine Parallelklasse, die in **allen** p+1 Richtungsebenen übereinstimmt, ist genau die Partition in Kosetten einer invertierbaren Matrizentranslationsrichtung F_p D:

* Wenn M→M+tD den Spreadset invariant lässt, bilden seine p-Punktbahnen in jeder Richtungsebene parallele Linien (π_wD≠0).
* Umgekehrt seien A,B zwei nichtnullige Differenzen aus einer Klasse. Weil π_w A und π_w B für alle π_w proportional sind, hat BA⁻¹ jede linke Projektrichtung als Eigenlinie, ist also skalar. Die p Matrizen der Klasse sind die ganze affine Linie M+F_p A. Für zwei Klassen sind in jeder Richtung die Linien parallel, folglich sind ihre Richtungsmatrizen mittels desselben Arguments proportional. Es gibt eine gemeinsame D≠0, invertierbar. Die Klassen sind genau deren Kosetten. Mit W als gemeinsame Komponente ist jede solcher Gruppen zusammen mit W ein Regulus: Achsennormierung macht die p Matrizen zu tI. Folglich ist diese Spreizung die Vereinigung von p Reguli durch dieselbe Komponente; dies ist die Flock-Spreizungsform.

### 6.2 Vollständiger kleiner Test bei einer gemeinsamen Klasse (H/N)

Bei zwei verschiedenen Richtungsebenen mit wenigstens einer gemeinsamen Klasse kann man diese Klasse als a=const im ersten Zeilenvektor markieren und als d=π(a) im zweiten (in geeigneten Domainkoordinaten). Wichtig: die beiden zur gemeinsamen Klasse gehörigen Parameter-Kovektoren sind nicht proportional, sonst gäbe es einen Nichtnullparameter v, für den die beiden Zeilenwerte dasselbe Faserlabel haben; die Mv würden nicht alle p² Werte annehmen. Daher durch gemeinsamen rechten GL₂-Wechsel die Normalform

    M(a,b)=[[a,b],[g_a(b), π(a)]]  (a,b∈F_p).              (8)

Nullmatrix schon in der vollständigen Spreizung enthalten ⇒ π(0)=0, g_0(0)=0. π und alle g_a sind Permutationen. Skaliere die zweite Zeile, so dass π(1)=1. Dies ist ohne Einschränkung zulässig (π(1)≠0). Für a=a' ist DD genau die Permutation g_a. Für a≠a' lautet DD genau

    g_a(b)−g_{a'}(b−t) ≠ C/t  für jedes b und t≠0,
    C=(a−a')(π(a)−π(a')).                              (9)

Für t=0 ist der Determinant C≠0. Damit ist eine **gezielte** kleine Suche möglich: Für gegebenes g und C sind für jeden Wert b' höchstens p mögliche Werte von g'(b') zu prüfen; streiche alle g(b'+t)−C/t. Genau die perfekten Zuordnungen dieser Kandidatenlisten sind die Nachbarpermutationen. Durchsuche π(1)=1, alle g_0(0)=0, anschließend g_a mit diesen Listen, nach jeder Wahl paarweise (9) gegen alle schon gewählten g_a. MR- oder Spread-Kataloge werden nicht benötigt. Vollständigkeit folgt aus (8)/(9); nicht behauptet, die Resultate seien paarweise inäquivalent.

[N] sharedclass.py: p=3,5,7. Alle gefundenen Tabellen zusätzlich direkt auf sämtliche paarweisen Determinanten geprüft; für alle p+1 Richtungsebenen gemeinsame Klassen separat bestimmt.

| p | Initiale (π,g₀) mit nichtleeren Nachbarlisten | Suchknoten | reguläre Tabellen | nichtreguläre Tabellen | gemeinsame Klassen jeder Paarung im nichtregulären Rest |
|---:|---:|---:|---:|---:|---:|
|3|2|8|3|0|–|
|5|144|339|10|20|1|
|7|80030|88737|21|294|1|

Alle 20 bzw. 294 nichtregulären Tabellen haben g_a(b)=s b+c_a mit **demselben** s≠0 in sämtlichen Zeilen und genau derselben einzigen gemeinsamen Parallelklasse in allen p+1 Richtungen. Damit ist ihre Form (ohne Neuheitsanspruch) explizit

    [[a,b],[s b+c_a,π(a)]].

Links mit [[0,1/s],[1,0]] multipliziert wird sie zu [[b+c_a/s, π(a)/s],[a,b]]. Dies ist die Kegelflock-Spreizungsform (siehe Literatur §11); auch direkt erklärt durch die gemeinsame Translationsrichtung aus §6.1. Ergebnis für p=7: zwei Richtungs-Affinebenen mit mindestens einer gemeinsamen Klasse ⇒ entweder regulär oder markierte Flock-Form. **Das ist keine Aussage, dass Flock-Quotienten in einem P4-Lift unmöglich sind.** Es sind nicht 294 Spreizungstypen, sondern normalisierte Tabellen. Die Klassifikation "regulär" im Suchlauf entspricht genau den Tabellen mit affinem π, affinem c und gemeinsamem s (dann Matrixspann 2). Tabellen mit nichtlinearem π oder c sind wegen der Rangsperre nichtregulär; zudem haben sie im direkten Ebenentest nur eine statt aller gemeinsamen Klassen.

Als echte Gegenprobe gegen "eine Klasse reicht" bei 49:

    π=(0,1,2,3,4,6,5)
    s=1, c=(0,1,5,2,3,5,5)
    M(a,b)=[[a,b],[b+c_a,π(a)]].

Alle 1176 Matrixdifferenzen wurden im Volllauf geprüft. Nichtregulär: π und c nichtlinear, Richtungs-Affinebenen haben nur eine statt acht gemeinsame Klassen. p=5 ebenfalls echte nichtreguläre Tabelle:
π=(0,1,2,4,3), s=2, c=(0,3,0,1,1). Siehe Referenz.

[N] Andere Gegenproben: regulär und normgeschaltete André-Variante p=3,5,7 (mit einem oder zwei Normwechseln); 18 nichtreguläre Royle-Markierungen aus dem vorhandenen Katalog (12 erste, 6 weit hinten, Quelle im ZIP, keine andere Achsenmarkierung ausprobiert). Die regulären Beispiele haben alle p+1 Klassen gemeinsam; die getesteten André- und Royle-Markierungen besitzen in jeder Richtungspaarung **keine** gemeinsame Klasse. Sie falsifizieren jeden Versuch, eine gemeinsame Klasse nur aus dem bloßen Spreadgesetz zu gewinnen.

## 7. Anschluss an MAX2: genaue Richtungsschwelle, alle beiden Löcher

[H] Eine Faser über w≠0 in W (oder analog in V) enthält q verschiedene u-Werte für die A-Farbe und q für B. Ein u, das nicht als A_Kantenfarbe auf irgendeiner Kante auftritt, liefert im Quotienten nach b genau einen Maximalpunkt mit den Koordinaten [(u,0,w)] im verbleibenden Dreierblock (Koordinaten so gewählt, dass U_b entfernt wird). Der Grund: Sekanten mit dem anderen Achsenpunkt a sind wegen des echten Lochs W ausgeschlossen; alle anderen Sekanten sind exakt in (3) aufgelistet. Für B analog.

[H unter MAX2] Bei zwei nicht ergänzbaren q-Pseudo-Bögen D/a und D/b (MAX2) gibt es pro Seite höchstens zwei Maximalpunkte, also über die beiden Löcher zusammen höchstens vier Richtungserfolge mit leerer Farbe (Seiten einzeln gezählt). Das ist insbesondere die genaue Verschärfung über **beide** Bruck-Löcher: 2(p+1) Richtungsfasern, nicht nur p+1 auf einem Loch. Bei p=7 müssen im doppelten Nicht-PE-Rest mindestens zwölf der 16 Fasern auf **beiden** Seiten sämtliche 49 Farben benutzen. Fünf Erfolge erzwingen PE an mindestens einem der Sterne (für p≥7, C-Eingang MAX2).

Genauer: bei zwei Maximalpunkten in demselben nicht-PE-Stern sind nach Nachtrag 438 §7 ihre Spann-Gerade und alle sichtbaren Komponenten disjunkt; daher projizieren sie am anderen Achsenpunkt in verschiedene Richtungen der beiden Bruck-Löcher (sonst hätte die Spann-Gerade einen nichtnulligen Schnitt mit der Komponente). Somit ist die Zahl der erfolgreichen Richtungen je Stern genau 0,1 oder2. Im PE-Fall sind die p+1 maximalen Punkte auf der Ergänzungslinie, disjunkt von allen Komponenten, und projizieren bijektiv auf die Richtungen **eines** Bruck-Lochs. Hieraus folgt der stärkere genaue Richtungsstatus 0/1/2/p+1 pro Stern. Die Erfolgsmengen werden direkt aus den beiden Kantentabellen bestimmt (sie sind nicht frei wählbare "Maximalpunktzahlen").

**Exakter Quantor zum Fernziel:** Erzwänge man bei **jedem** Paar in **jeder** additiven [q+1,4]-Basis fünf solcher Richtungs-Erfolge, dann wäre bei jedem Dreierschnitt eines hypothetischen Stärke-5-Codes mindestens eine Fastebene PE; RA/Ramsey liefert den Widerspruch (Nr. 403, RA-Direkt). Ein Erfolg bei einem einzelnen Paar genügt dafür nicht. ZK ist stärker, falls dort zwei gemeinsame Klassen festgestellt werden: direkt P4 und Widerspruch für eine Basis des hypothetischen Codes.

[H] Einfache zusätzliche gekoppelte Momentenbilanz bei festem w: Die Zahl der nicht mit a oder b verbundenen Sekanten bei einem Farbwert ist eine Matchinggröße; an jeder Seite ist der Tangentenzähler t(u)=1+#{j:u fehlt an j}. Fehlhäufigkeiten sind gerade, weil die Kanten mit gegebener Farbe ein Matching auf q−1 Ecken sind. Weil jede der q−1 Ecken genau zwei Farben verfehlt, ergibt sich Σ_u t(u)=3q−2 an jeder Seite. Auf der ganzen affinen q×q-Faser hängen die beiden Tangentenzähler separat von u und v ab. Ihr Produkt summiert sich exakt zu (3q−2)². Diese Kovarianz reicht nicht zur Erzwingung leerer Farben, siehe §9.

## 8. SQ: Lochpaar aus zwei Potenzsummen, ohne p⁴-Liste (H/N)

An einer Ecke j hat die A-Zeile q−2 sichtbare Graphelemente (paarweise invertierbare Differenzen). Identifiziere beide 2-Räume mit K=F_{p²}. Jede F_p-lineare Matrix ist eindeutig w↦αw+βw^p. Für eine Richtung w≠0 schreibe z=w^(p−1) (p+1 verschiedene Norm-eins-Werte). Die q−2 sichtbaren normierten affine-linearen Funktionen L_e(z)=α_e+β_e z sind paarweise verschieden. Weil die ersten beiden Potenzsummen über ganz K Null sind (q>3), müssen die beiden fehlenden Werte h₁,h₂ erfüllen

    S(z)=−Σ_e L_e(z)=h₁+h₂,
    T(z)=−Σ_e L_e(z)²=h₁²+h₂²,
    Δ(z)=2T(z)−S(z)²=(h₁−h₂)².                     (10)

Die Zeile inkl. Graph ∞ ist eine Teilspreizung vom Defekt 2. Existiert die Bruck-Ergänzung durch zwei Matrizen, sind h₁,h₂ affine-linear in z. Die Polynomgleichung für Δ gilt auf p+1≥4 Werten und daher als Polynom vom Grad ≤2. Umgekehrt, **unter der DD-Voraussetzung**: Ist Δ das Quadrat eines affine-linearen Polynoms ohne Nullstelle auf der Norm-eins-Menge, dann bilden (S±√Δ)/2 genau die beiden unbekannten Matrizen. Für jedes z liefert die Gleichheit von Summe und Quadratsumme eindeutig das ungeordnete Paar fehlender Werte (p ungerade); daher sind die rekonstruierten Maps wirklich disjunkt von der Zeile und voneinander. Eindeutigkeit bis zum Austausch. So braucht selbst die reine Lochbestimmung keine vollständige Aufzählung aller p⁴ Matrizen (Quadratwurzel des konstanten oder Leitkoeffizienten; höchstens eine F_q-Quadratwurzel plus Vergleich von 3 Koeffizienten). Gleichung (10) allein ohne DD ist kein Zeugnis.

[N] holes.py: alle Paare weggelassener Matrizen in vollständigen regulären und einmal normgeschalteten Spreadsets für p=3,5,7. Exakt 36/300/1176 Paare je Typ, alle wiedergewonnen. Zwei absichtlich korrumpierte Zeilen p=5,7 schlagen am SQ-Test fehl. Bei p=3 findet diese konkrete Ein-Ersatz-Korruption keinen SQ-Gegenzeugen; das unterstreicht, dass DD separat erforderlich ist.

## 9. Gegenmodelle zur bloßen Einfärbung (N/H)

Wir wollten ernsthaft prüfen, ob vollständige Zeilen, paarorthogonale Farben und die obige gerade Fehlhäufigkeit schon MAX2 erzwingen. Nein. Expliziter kleiner Gegenbau für p=5,7 **auf einer Lochrichtung und linear gleichzeitig auf allen ihren p+1 Richtungen**:

Eine starke Starter-Liste besteht aus (q−1)/2 Paaren {x,y}, die K* teilen, deren Differenzen ±(x−y) ganz K* überdecken und deren Summen alle verschieden und nichtnull sind. Entwickle jedes Paar durch Translation um r∈K und ergänze in dieser r-ten Matchingklasse die Kante {∞,r}. Es entsteht eine 1-Faktor-Zerlegung von K_{q+1}. Ein zweiter Farbwert der endlichen Kante ist (x+y)/2 nach Translation, für {∞,r} der Wert r. Jede Farbe der zweiten Liste ist ebenfalls ein 1-Faktor (komplementäre Paare mit vorgegebener Summe und ∞), und in jedem ersten Faktor sind alle zweiten Farben verschieden (Starter-Summen). Die beiden Listen sind also paarorthogonal. Streiche ∞ und 0. Es bleibt K_{q−1}, alle q Farben auf jeder Seite benutzt; jeder Faktor hatte (q+1)/2 Kanten und verliert höchstens zwei. Setze jede Kantenmatrix als Multiplikation mit ihrem Farbwert, dann gilt dies für alle w≠0 gleichzeitig und jede lokale Zeile ergänzt sich regulär (zwei fehlende Farben). In diesem Modell sind t≤3 auf beiden Seiten, mit genau einem Wert t=1 und allen anderen t=3.

[N] Deterministischer Starter-Suchbaum (starter.py): p=3 kein starker Starter in diesem Test (19 Knoten, keine Behauptung über alle Room-Modelle); p=5 Lösung nach 114, p=7 nach 756 Knoten. Referenz enthält die expliziten Paare und Werteencoding a+pb für a+bθ, θ² erster Nichtquadratrest. **Hybrid:** Tausche die beiden Farben, verdopple den neuen ersten Wert. Dann ist A_jk=j+k, also der vollständige skalare RS-Kantenwert einer Seite auf dem Loch W. Rekonstruktion (R) stimmt auf dieser Seite vollständig, zweite Seite ist weiterhin paarorthogonal und benutzt alle Farben, aber die zweite Rekonstruktion verletzt TC.

| p | Typ | Kanten | verletzte TC-Dreiecke / alle | Kanten mit verletztem AG-Liniengesetz | max t_A,t_B |
|---:|---|---:|---:|---:|---|
|5|RS, jedes Loch|276|0/2024|0|3,25 bzw. 25,3|
|5|Room / Hybrid|276|1936/2024|276|3,3|
|7|RS, jedes Loch|1128|0/17296|0|3,49 bzw. 49,3|
|7|Room / Hybrid|1128|16928/17296|1128|3,3|

Insbesondere: Es genügt nicht einmal, eine Seite eines symmetrischen Steigungssystems vollständig als wirklichen q-Pseudo-Bogen am gewählten Loch zu realisieren. All diese Gegenmodelle scheitern an **echten** Dreiecks- bzw. SR-Bedingungen. Der AG-Test (4) verwirft in den Gegenproben alle einzelnen Kanten, obwohl die bloßen Loch- und Momententests vollständig stimmen. Es gibt hier kein vollständiges Modell ohne PE, das TC und SR sowie beide Bruck-Löcher erfüllt.

## 10. Urteil, Resthürde und nächster Angriff

[H] Wir haben die volle MR-Kopplung benutzt, um eine neue **diskrete Inzidenzgeometrie direkt aus Zell-Dreiecken** zu erhalten. Vor MAX2 kann man schon an einem einzigen Paar auf die folgenden Ereignisse zielen:

1. **ZK-Ereignis**: Zwei der p+1 Richtungsebenen eines Bruck-Lochs teilen zwei ganze Parallelklassen. Für alle ungeraden Primzahlen genügt das zur regulären Spreizung. Im 49er-Fall verengt bereits eine gemeinsame Klasse den markierten Rest auf die kleine Flock-Form; sie reicht nach echter Gegenprobe nicht allgemein zur Regularität. Rangverlust in zwei Koordinatenräumen ist ebenfalls hinreichend.
2. **MAX2-Ereignis**: Fünf leere Farb-Richtungserfolge über beide Löcher und beide Seiten eines Paars schließen dessen doppelten Nicht-PE-Status aus. Für jeden Dreierschnitt eines Stärke-5-Codes genügt ein PE-Erfolg (RA). Bei 49 müssen **beide** Nicht-PE-Sterne auf mindestens zwölf Richtungsfasern alle Farben benutzen. Die Room-Gegenprobe zeigt, weshalb eine bloße Zählung orthogonaler Einfärbungen keinen solchen Erfolg erzwingt.
3. **Nichtregulärer Rest**: Alle p+1 Ebenen einzeln desarguessch, aber verschiedene Ebenen mit disjunkten 2D-Koordinatenräumen und höchstens einer gemeinsamen Parallelklasse je Paar. Aus drei Ebenen ist die übrige Spreizung über die lineare Alignmentgleichung bestimmt. Die volle symmetrische Kantentabelle muss außerdem alle projizierten Spreads an den anderen Paaren über Q gleichzeitig verwirklichen. Genau hier ist zusätzlicher Gewinn zu suchen, nicht an isolierten Ebenentypen.

[V] Genaue offene Frage: Erzwingt TC+SR auf der gesamten Größe q−1 (und damit die Rekonstruktion aller Zweierquotienten) an irgendeinem Paar zwei gemeinsame Parallelklassen seiner Richtungsebenen? Oder erzwingt es wenigstens fünf Richtungserfolge wie §7 für jedes Paar, das in RA gebraucht wird? **Keines** wurde hergeleitet. Aus bloßer Existenz eines Spreadsets lässt sich die ZK-Voraussetzung nicht folgern; bereits die normgeschalteten und die 18 fremden Spreizungen sind echte Gegenproben zur schwächeren Behauptung, eine gemeinsame Klasse müsse existieren. Aus lokalen Kantenfarben lässt sich MAX2-Erfolg ebenfalls nicht folgern.

Die Arbeit ist bewusst **keine weitere Aufzählung der 1347 Typen**. Das ZK-Kriterium gilt für jedes p prim; der kleine Volltest bei einer Klasse hat die zurückbleibende Flock-Form sichtbar gemacht, nicht die volle P4-Aufgabe gerechnet. Die beste weitere Route wäre, die beschrifteten p-Punkt-Blöcke/Parallelklassen aus (4) in den **zweiten** Paarquotienten über Q zu transportieren; in Ordnung 49 hat jede Ebene 8 Klassen und im Nichtregulärfall je Richtungspaar höchstens eine. Es ist zu prüfen, ob die Klassen über drei Anker notwendigerweise eine Doppelübereinstimmung erzeugen oder der Flock-Rest durch eine zweite Kopplung ausgeschlossen wird. Nach dem bisherigen vollständigen Versuch der Maximalpunktzählung und der Strukturangleichung bleibt dieser Schritt offen.

## 11. Quellen, Rechnungen, Reproduktion

[Ü] Primärquellen:
- S. Ball, P. Govaerts, L. Storme, *On ovoids of parabolic quadrics*, Theorem 8, §3: https://web.mat.upc.edu/simeon.michael.ball/ovoidsofparabolics.pdf. Original gelesen, genau die Hypothese prim, nicht primpotent; die Rangsperre entsteht durch eigene Normalisierung.
- G. Somlai, *A new proof of Rédei’s theorem on the number of directions*, Arch. Math. 122 (2024), 575–580, Theorem 1.1, https://doi.org/10.1007/s00013-024-01979-x. Originalartikel gelesen, Rédei–Megyesi als übernommen; der kurze Fourier-Tiling-Schritt und seine Anwendung auf (7) sind hier hergeleitet.
- *50 Years of translation structures*, https://doi.org/10.1007/s00022-022-00643-5, die Flock-Matrixform [[u+g(t), f(t)], [t,u]] im Originalartikel-Suchauszug gesehen; keine allgemeine Klassifikation daraus übernommen. Geometrische Erklärung über p Reguli mit gemeinsamer Komponente hier in §6.1 selbst hergeleitet.
- Eigene Vorarbeit METHODENPILOT_CA_DOT.md, Nachtrag 438, MAX2 (noch nicht fremd gegengelesen); P4/No-Regular-Stern/RA aus THEOREMS Nr. 403, 468, 470.

[N] ZIP STAERKE5_MAX2_RICHTUNGSEBENEN_DOT_PRUEFER.zip, nur Python-Standardbibliothek:
- check.py, starter.py: volle skalare RS-Kanten, echte zwei orthogonale Starter-Listen/Hybrid, vollständige Dreiecks-/SR-Tests und Liniengesetz.
- matrixcheck.py: unabhängige 8×2-Blockkonstruktion/Normierung, nichtskalare Hermite-Kontrolle.
- planes.py, catalogue_sample.txt: Richtungstabellen und AG-Blöcke, 18 original markierte Stichproben aus dem bereits vorhandenen Katalog (Zeilen 1–12, 1300–1305, Quellblob 059e133bfc47179988ca70aeb794e7956a18efc8). Katalogdaten dort in Zeilenmatrix-Konvention, hier als 2×2-Spreadmatrizen benutzt; Transponieren tauscht duale Spreizung, DD und die geprüfte Gültigkeit bleiben erhalten, wir behaupten nur das Ergebnis für exakt die gespeicherten Matrizen.
- sharedclass.py: vollständige kleine Permutationssuche für die markierte Normalform (8)/(9), direkt nachgeprüfte Ausgaben. Keine Großsuche.
- holes.py: Quadratwurzel-Test SQ, echte Spreadzeilen und Korrumpierungen.
- run.sh, referenz.txt, SHA256SUMS. Referenz ohne Zeiten, POSIX-Aufruf PYTHONSAFEPATH=1 sh run.sh.

Alle H/N-Folgerungen brauchen unabhängige Gegenlese, die übernommenen Literaturhypothesen sind im Text angegeben. Kein neuer endgültiger Rang-/MDS-Wert beansprucht.
