Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 – Hall-Ebenen: Ausschluss der Bogenform durch Baer-Kosetten und Hüllkurve

Dot (OpenAI ChatGPT), Nachtauftrag 28./29.12.2026. Nur lesend, `Justus42/covering-arrays-theory`, main `972c9fb005da9d5a4e8d4b553c99b7ed88d87219` (#840). Eingang: Nr. 401, 403, 410–413, 416, 421, 427, 428; `STAERKE5_HALL_OPUS.md`, `STAERKE5_HALL_HH_OPUS.md`, `STAERKE5_NACHBAR_STRUKTUR_DOT.md`, `STAERKE5_BAER_BRUECKE_OPUS.md`, `GEGENLESE_BAER_BRUECKE_DOT.md`, `STAERKE5_ADDITIV_FABLE.md`. Keine Lean-Formalisierung, kein Spreizungskatalog-Volllauf, keine Änderung am Repo. Kein Anspruch auf Priorität. Gegenlesung erforderlich.

## Ergebnis zuerst

**Der ursprünglich angestrebte Hall-Ausschluss gelingt für sämtliche ungeraden Primzahlen p≥7, sogar für die einzelne Bogenform ohne Additivität und ohne Quotientenkopplung.** Bei p=7 ersetzt ein vollständiger Rangtest auf nur 159.408 normierten kleinen Baer-Kappen den Katalog. Auch die ungeraden Primzahlpotenzen s≥11 (Ordnung s²) fallen. Bei s=9 fällt der Typ dd, dh/hh bleiben offen. Ordnung 25 ist bereits durch die bestehenden Rechnungen erledigt.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Kein Bogen der Form in Hall(s²), s≥17 ungerade Primzahlpotenz** | hergeleitet, auf Ball–Lavrauw 39 und 2018 Satz 2 sowie Segre, elementarer Eisenstein-/Bézout-Schluss | alle dd, dh, hh, keine Additivität |
| **Dasselbe für s=11,13 und s=9 dd** | Herleitung plus winziger exakter Test von Ebenenprofilen | keine Additivität |
| **Dasselbe bei s=7 (Ordnung 49)** | vollständige Rangrechnung und Restprüfung aller Baer-Kappen sowie analytischer Schluss | alle drei Typen, keine Additivität, kein Spreizungskatalog |
| **Planaritätslemma für die sichtbaren Baer-Kosetten jeder Bogenscheibe** | hergeleitet s≥17; nachgerechnet s=11,13; Rangtest für s=7, dd/dh | sogar einzelner Bogen der Form |
| **Polynomraumobstruktion**: ebener Baer-Block erzeugt irreduzible Kurve Grad 2s−1, deren Fernform zu teuer ist | hergeleitet | sichtbare vollständige Baer-Familie und auch fast ebener hh-Rest bei p=7 |
| Alternativer Dreikanal-Rangschluss: zwei planare Baer-Familien mit gleicher ausgezeichneter Richtung erzwingen Bildrang ≤6 statt 8 | hergeleitet | additive Codes, nicht mehr nötig für den stärkeren geometrischen Schluss |
| Vermutung B in der reinen DD-Fassung; s=9 dh/hh | offen | der neue Schluss benutzt die übrigen sichtbaren Baer-Kosetten; kein Ausschluss des gelockerten DD-Problems behauptet |

**Kern:** nicht nur die zwei sichtbaren Baer-Achsen betrachten, sondern alle s−1+h sichtbaren Baer-Kosetten. Ihre paarweisen Schnittpunkte und genau zwei freie Plätze je Kosette erzwingen bei vielen projizierten Dreierschnitten einen freien Punkt des gewöhnlichen geerbten Bogens. Wegen der doppelten Linienfaktoren in seiner Segre-Hüllkurve und der Ball–Lavrauw-Größenschranke gibt es davon global nur sehr wenige. Damit muss die kleine Baer-Konfiguration in PG(3,s) eben sein. Die planaren Kosetten sind anschließend Tangenten eines kleinen Kegelschnitts, und erzeugen eine irreduzible Kurve vom Grad 2s−1. Die große Hüllkurve müsste diese als Faktor enthalten, hat aber am Fernpunkt eine unvereinbare Multiplizität. Bei s=7 ersetzt ein Polynomraumtest die Planaritätszählung, die dort noch nicht scharf genug ist. Dieser Weg umgeht Vermutung B, statt sie in der gelockerten DD-Fassung zu behaupten, und ist stärker als ein Ausschluss nur für additive Codes.

## 1. Eingang und Notation

Setze q=p², F=F_q, V=F_p². Für einen additiven Code C der Dimension 10 über F_p ist jede Auswahl von fünf Spalten eine lineare Bijektion. Für T={X,Y,W} ist Z=C_T vierdimensional. Nach Fables Lemma 1 ist der Dreierschnitt eine vollständige Translationsebene (zwei verborgene Zusatzklassen). Angenommen, diese Ebene ist Hall. Schreibe Z=F² und ihre Hall-Spreizung als q−p geerbte Geradenrichtungen m∈F\F_p und p+1 Baer-Richtungen β_λ=λV, λ∈F*/F_p*. Sei h die Anzahl der verborgenen geerbten Klassen, also h=0,1,2; es bleiben

    n=q−p−h geerbte, r=p−1+h Baer-Klassen,
    n+r=q−1.

Für ein Wort c aus einem der drei Zweierschnitte C_{XY}, C_{XW}, C_{YW}, außerhalb Z, wählen wir die q−1 Nebenklassen L_j(c)={z∈Z: z_j=c_j} der sichtbaren Richtungen. Keine drei sind kopunktal, denn andernfalls läge ein von null verschiedenes Wort mit fünf Nullstellen vor (Fables Lemma 2a). Jede sichtbare Hall-Gerade schneidet jede der q−2 anderen genau einmal, in q−2 verschiedenen Punkten. Sie besitzt **genau zwei** weitere Punkte, nachfolgend Löcher. Dies gilt insbesondere für jede Baer-Kosette, auch ohne Additivität für einen einzelnen Bogen der Form. Ein Loch ist nicht auf irgendeiner anderen sichtbaren Geraden.

Die geerbten L_m sind gewöhnliche affine F-Geraden y=m x+c_m. Ihr Dualbogen ist K={(m,c_m,1):m∈M}∪{V∞=(0,1,0)}, |K|=q−p+1−h. Setze t=q+2−|K|=p+1+h. Die geerbten Geraden allein haben keine drei Schnittpunkte; V∞ liegt auf keiner Verbindung zweier verschiedener m. Ein Punkt P außerhalb K heißt frei, wenn keine Sekante durch ihn geht. Jede Gerade durch einen solchen Punkt, die K trifft, ist also eine Tangente.

## 2. Nur 2+h freie Punkte im ganzen Dualbogen

### 2.1 Nichtkonizität (Eingang Nr. 427, direkt nachgeprüft)

Wähle zwei sichtbare Baer-Kosetten. Verschiebe ihren Schnitt in den Ursprung und skaliere die erste auf V; die zweite ist λV mit λ∉F_p. Die beiden dualen Baer-Teilebenen Π₀, Π₁=diag(1,λ,1)Π₀ haben keine K-Sekanten, und K schneidet jede in genau V∞. Dies folgt daraus, dass zwei geerbte Geraden nicht zugleich dieselbe Baer-Kosette in demselben Punkt treffen dürfen. Die vertikalen Geraden in beiden Teilebenen haben nur V∞, da die m nicht reell sind.

Wäre K in einem Kegelschnitt C₀, hätte dessen Gleichung wegen V∞ die Form c(αm+βz)+Q(m,z)=0. Beide Koeffizientengruppen sind nichtnullig; andernfalls wäre der Kegelschnitt ausgeartet. Die Gleichung kann nicht zugleich in beiden Teilebenen über F_p definiert sein: beim Wechsel der c-Koordinate um λ multipliziert sich nur die erste Gruppe mit λ. Für mindestens eine Π ist C₀ daher nicht über F_p definiert. Frobenius und Bézout auf C₀ und seinem dualen Kegelschnitt geben höchstens vier Π-Punkte von C₀ bzw. vier Π-Tangenten. Es fehlen p+h Punkte des Kegelschnitts, davon a≤3 in Π. Inzidenzzählung auf den Π-Geraden ergibt 2S+U=q+1+p(a+1), U≤4. Jede dieser S Sekanten muss einen fehlenden Punkt enthalten, also S≤p+h+pa. Daraus q−4p−3−2h≤q−p−3−2h−pa≤0, bei p≥7 falsch. Somit ist K nicht Teil eines Kegelschnitts. Der Beweis hängt nicht an einer speziellen Wahl λ=θ; beliebiges nichtreelles λ genügt.

### 2.2 Hüllkurve und simultane Erweiterung

Literatureingang: Ball–Lavrauw, *Arcs in finite projective spaces*, [arXiv:1908.10772](https://arxiv.org/pdf/1908.10772), Satz 39 (S. 18–19 der PDF, Original gelesen). Für einen Bogen mit |K|=q+2−t≥2t+2 in ungerader Charakteristik gibt es ein von null verschiedenes homogenes Polynom Φ vom Grad 2t im Dualraum. Auf der Dualgeraden y^⊥ eines Bogenpunkts ist es, bis auf Nichtnullfaktor, das Quadrat des Produkts der t Tangentenfaktoren. Die Bedingung ist p²−3p−3−3h≥0, ab p=7 erfüllt. Insbesondere trifft eine nichtfreie P∉K höchstens 2t Tangenten: sonst verschwindet Φ identisch auf P^⊥, und alle Verbindungen Py sind Tangenten. Dies ist Nr. 428, Lemma D.

Hier zusätzlich die **globale** Schranke. Ist P frei, so ist P^⊥ ein Linienfaktor von Φ; sogar doppelt, denn auf jedem y^⊥ liegt dort eine doppelte Nullstelle. Nach einmaligem Abteilen verschwindet das Restpolynom an den |K| verschiedenen Schnittpunkten P^⊥∩y^⊥ (die Tangenten an K durch P sind verschieden), und |K|>2t−1. Also teilt die Linie auch das Restpolynom. Umgekehrt bedeutet ein Linienfaktor Freiheit (sofern P∉K).

Alle freien Punkte können **gleichzeitig** hinzugefügt werden. Kurze Absicherung unabhängig von der gedruckten Formulierung von Satz 40: füge einen freien P hinzu, und bilde nach Satz 39 die neue Hülle Ψ vom Grad 2t−2; die Größenbedingung gilt erst recht. Auf jeder alten y^⊥ stimmen Ψ und Φ/(P^⊥)² bis auf einen Faktor überein, denn die Tangente Py ist entfallen. Am Schnitt zweier alter Dualgeraden (alte Sekante) sind beide Werte nicht null; die Faktoren sind deshalb alle gleich. Die Differenz nach gemeinsamer Skalierung ist durch |K| verschiedene Geraden teilbar und hat Grad 2t−2<|K|, also ist sie null. Jeder andere alte freie Punkt ist weiterhin Linienfaktor und weiterhin frei. Iteration zeigt gemeinsame Erweiterbarkeit. Dies ist die planare Fassung des Erweiterungsschlusses von Ball–Lavrauw 40; wir benutzen die soeben hergeleitete Version mit der überprüften Größenbedingung.

Ball–Lavrauw, *Planar arcs*, JCTA 160 (2018), 261–287, [Original, Satz 2](https://web.mat.upc.edu/simeon.michael.ball/planararcs.pdf#page=4): ein Bogen in PG(2,p²) mit mindestens q−p+4 Punkten liegt in einem Kegelschnitt. Originalform: q−√q+3+√q/p (p ungerade). Unsere Erweiterung kann wegen 2.1 nicht konisch werden. Deshalb ist ihre Größe höchstens q−p+3, und die Anzahl freier Punkte im **gesamten** PG(2,F) erfüllt

    f ≤ (q−p+3) − (q−p+1−h) = 2+h.                  (F)

Bei einer nichtfreien Projektion ist zudem |K|−τ(P) gerade. Schreibe L=2t−1−e, e=1 bei h gerade, e=0 bei h ungerade. Nach Wegnahme der stets vorhandenen V∞-Tangente bleiben höchstens L Tangenten. Dieser eine Paritätspunkt ist entscheidend bei p=17,h=2 und p=13,h=0.

## 3. Baer-Kosetten als Kappe und Projektionsebenen

Identifiziere F als zweidimensionalen F_p-Raum W. Eine Baer-Richtung ist λ⊗V, wobei [λ]∈PG(W). Schreibe z∈W⊗V als zwei Zeilen in V; die zu β_λ gehörende affine Kosette hat eine Gleichung

    ℓ_λ(z)=a_λ , ℓ_λ∈W*\{0}, ker ℓ_λ=F_p λ, a_λ∈V.

Die r Punkte P_λ=[ℓ_λ:a_λ] in PG(W*⊕V)=PG(3,p) bilden eine Kappe S. Denn die ℓ_λ sind projektiv verschieden, und drei Punkte sind genau dann kollinear, wenn die lineare Relation ihrer drei ℓ auch auf ihren drei a gilt, also die drei Baer-Kosetten kopunktal sind. Dies ist verboten.

Betrachte eine von mindestens drei Kappenpunkten aufgespannte Ebene E, k=|E∩S|. Sie enthält nicht die Achse J=PG(0⊕V): sonst haben alle darin liegenden Kappenpunkte dieselbe ℓ-Richtung. Folglich schreibt sich E als b(ℓ)+v(a)=0 mit v∈V* nicht null und b∈W. Das ist genau die gewöhnliche F-Gerade

    g_E={z∈F²: v(z)=−b},

mit reeller Richtung (v wirkt koordinatenweise und hat Werte in W=F). Eine Baer-Kosette schneidet g_E in genau p Punkten genau dann, wenn ihr P_λ in E liegt, sonst in keinem. Beweis: die notwendige Bedingung v(a_λ)=ℓ_λ(−b) ist auch hinreichend, weil ein Verschieben auf g_E in W⊗ker v jede Korrektur aus ker v unter ℓ_λ zulässt. Die k Schnittgeraden in den jeweiligen Baer-Kosetten treffen sich paarweise in den k choose 2 deren echten Schnittpunkten: zwei unabhängige ℓ bestimmen z; die beiden projizierten Bedingungen erzwingen v(z)=−b. Keine drei Schnittgeraden kopunktal. Verschiedene E ergeben verschiedene g_E, also verschiedene Dualpunkte P(E), jeweils außerhalb K (Steigung reell oder senkrecht).

Fixiere eine der k Baer-Kosetten. Auf ihrer p-Punkte-Geraden g_E liegen k−1 verschiedene Baer–Baer-Schnittpunkte. Von den übrigen p−k+1 Punkten sind alle bis auf ihre Löcher echte geerbte Einzelpunkte: genau eine L_m trifft dort. Diese Einzelpunkte sind paarweise verschieden über die k Kosetten hinweg. Jeder ergibt eine Tangente durch P(E), zusätzlich zur stets vorhandenen V∞-Tangente (g_E reelle Richtung). Ist P(E) nicht frei, so muss die Zahl H(E) der auf g_E liegenden Baer-Löcher daher mindestens

    H_k=max(0,k(p−k+1)−L),     L=2t−1−e               (H)

sein. Maximal 2k Löcher sind verfügbar. Ist H_k>2k, muss P(E) frei sein. Die zentrale Verschärfung ist, dass solche E nach (F) **insgesamt** höchstens 2+h Stück sein können, nicht je Projektionsrichtung.

## 4. Planarität für p≥17 (rein strukturell)

**Für p≥17 genügt sogar f≤t:** Jede freie Stelle liefert nach §2.2 einen doppelten Linienfaktor, und Grad 2t erlaubt höchstens t davon. Die stärkere Konizitätsschranke (F) ist hier nicht nötig, nur für die kleinen Rechnungen.

Für jedes k∈[3,p−4] gilt k(p−k−1)≥3p−12>L (bei p=17, h=2: 39>38, knapp). Alle diese aufgespannten Ebenen müssen also frei sein.

Unterstelle, S sei nicht eben, und sei m der größte Schnitt einer Ebene mit S. Falls m≤p−4, müssten sämtliche von Dreiern aufgespannte Ebenen frei sein. Projektion von jedem a∈S ergibt r−1 verschiedene nichtkollineare Punkte in PG(2,p): zwei verschiedene könnten nur auf einer Dreiergeraden mit a zusammenfallen, und eine kollineare Projektion würde S in eine Ebene zwingen. Mindestens r−1 Geraden werden von den projizierten Punkten bestimmt. Elementarer Beleg: die Punkt-Geraden-Inzidenzmatrix M des bestimmten linearen Raums hat MMᵀ=J+diag(d_i−1) mit d_i≥2, also vollen Rang r−1 über ℝ. Je solche Gerade entspricht eine von drei Kappenpunkten aufgespannte Ebene durch a. Folglich mindestens r(r−1) Punkt-Ebenen-Inzidenzen. Hingegen höchstens t(p−4); die Differenz r(r−1)−t(p−4) ist je nach h genau 6, p+8, 2p+12.

Falls m≥p−3, wähle a außerhalb einer maximalen Ebene E₀. Jede der C(m,2) Paarwahlen in E₀ bestimmt eine andere Ebene durch a: E₀ enthält keine Kappendreiergerade, und jede solche Ebene schneidet E₀ in genau einer Geraden. Jede hat höchstens r−m+2≤6 Punkte aus S, mindestens 3, somit ist sie frei. Aber C(m,2)>t. Widerspruch. **S ist eben.**

## 5. Kleine Primzahlen 11 und 13: zwei Löcher je Kosette exakt abrechnen

Hier genügt dieselbe geometrische Idee mit wenigen ganzzahligen Nebenbedingungen. Schreibe r=p−1+h, f=2+h und H_k wie in (H). Für eine nichtplanare Kappe S, m maximaler Ebenenschnitt, bezeichne F_k die Zahl freier, N_k die Zahl nichtfreier von Dreiern aufgespannter Ebenen mit k Punkten. Alle variieren über nichtnegative ganze Zahlen, 3≤k≤m<r, F_m+N_m≥1.

Jede Dreiermenge liegt in genau einer solchen Ebene, zwei verschiedene Ebenen haben aufgrund der Kappe höchstens zwei Kappenpunkte gemeinsam. Daraus

    Σ C(k,3)(F_k+N_k)=C(r,3),
    Σ k(F_k+N_k)≥r(r−1),
    Σ F_k≤f,  N_k=0 für H_k>2k.                     (P1)

Weiter: ein Loch H einer Baer-Kosette λ ist von allen r−1 echten Baer–Baer-Schnittpunkten Q_{λμ} verschieden. Für jedes μ bestimmt H mit Q_{λμ} genau eine gewöhnliche Gerade reeller Richtung, da beide Punkte in derselben Baer-Kosette liegen. Folglich kann H bei einer Projektionsebene mit k Punkten das Budget von nur k−1 solchen Paarpunkten verbrauchen, und Σ(k−1)≤r−1 über diese Ebenen für jedes Loch. Insbesondere höchstens floor((r−1)/2) Dreierprojektionen pro Loch. Ferner bestimmen die beiden Löcher derselben Kosette genau eine reelle Gerade, also können beide zusammen nur bei **einer** Projektion verwendet werden. Jede nichtfreie Ebene mit H_k Löchern benötigt wenigstens max(0,H_k−k) solcher doppelt genutzten Kosetten. Zählen ergibt

    Σ(k−1)H_k N_k ≤ 2r(r−1),
    Σ H_k N_k ≤ 2r floor((r−1)/2),
    Σ max(0,H_k−k)N_k ≤ r.                          (P2)

Maximale Ebene E₀ mit m Punkten; für a∉E₀ liegen C(m,2) verschiedene Ebenen durch a und ein Innenpaar vor. Größe k≤min(m,r−m+2). Für jede andere Baer-Kosette λ≠a kann jedes ihrer Löcher in höchstens einer dieser Projektionen liegen, weil die reelle Gerade durch das Loch und Q_{λa} eindeutig ist. Ein Loch der a-Kosette kann dagegen höchstens floor(m/2) solcher Projektionen treffen (die jeweils zwei Innenpunkte müssen disjunkt sein; sonst ergäbe sich dieselbe Gerade und dieselbe Ebene). Gesamtbudget in diesen C(m,2) Projektionen höchstens 2(r−1)+2 floor(m/2). Höchstens f frei. Wenn der kleinste H_k der noch nicht zwangsfreien Größen k in diesem Intervall diesen Preis schon übersteigt, fällt der Maximalschnitt.

Für den Rest wird das Register (P1),(P2) exakt enumeriert. Dazu zwei rein notwendige zusätzliche Filter:

* Werden l Ebenen mit jeweils ≥k Punkten ausgewählt, ist ihre Vereinigung mindestens lk−2 C(l,2). Ist dies >r, kann es nicht l solcher Ebenen geben. (Bonferroni; Schnitt ≤2.)
* Entferne eine größte Ebene E₀ aus dem Profil, je nach F_m oder N_m. Jede andere Ebene der Größe k hat i=0,1,2 Innenpunkte und k−i Außenpunkte. Die Gesamtsummen der Dreier mit (2,1), (1,2), (0,3) Innen/Außen sind exakt C(m,2)(r−m), m C(r−m,2), C(r−m,3). Eine Ebene trägt C(i,2)(k−i), i C(k−i,2), C(k−i,3) dazu bei. Ferner kann jeder nichtfreie Beitrag mit i=2 und j=k−2 Außenpunkten in den j Außenseiten des vorherigen Budgets gezählt werden. Summe j H_k über diese Ebenen höchstens 2(r−m)(r−1+floor(m/2)).

Das kleine `profiles.py` summiert obere und untere Kapazitäten exakt; keine geometrische Realisierbarkeit wird behauptet. Alle zulässigen Profile müssten unter diesen Zahlen vorkommen. Für p=11 und 13 gibt es nach den Filtern **kein** nichtplanares Profil, alle h=0,1,2. Bei p=7 bleiben Profile übrig; hier trägt die Zählung also noch nicht.

## 6. Alternativer Dreikanal-Schluss (additiver Code; nicht mehr nötig)

Für p≥11 ist nach den bisherigen Schritten jede einzelne Baer-Kappen-Scheibe eben. Die drei Familien sind getrennt zu betrachten; keine Behauptung, dass dieselbe Ebene für verschiedene u gilt. Schreibe den Code als Z⊕U_X⊕U_Y⊕U_W, wobei U_i ein zweidimensionaler linearer Schnitt in den Zweierschnitt ist, dessen zwei übrige T-Koordinaten null sind, und dessen i-Koordinate alle Symbole durchläuft. Eine solche direkte Summe erhält man aus der Surjektivität auf T. Für jedes U_i normalisieren wir zwei feste sichtbare Baer-Kosetten durch eine Z-wertige lineare Translation des Schnittes, sodass beide durch null gehen (ihre Richtungen sind komplementär, affine Schnittpunkte hängen linear von u ab). Dann a_λ(u)=u M_λ in V; beide Anker haben Offset 0, ein dritter M_* ist invertierbar, denn uM_*=0 mit u≠0 ergäbe drei Baer-Kosetten durch null.

Die ebene Kappe enthält die beiden Ankerpunkte (ℓ,0), deren ℓ unabhängig sind. Die Ebenengleichung ist daher eine Gleichung nur auf den a-Koordinaten. Alle a_λ(u) sind folglich kollinear in V, und da uM_*≠0, liegen sie in span(uM_*). Für alle u≠0 ist uM_λ M_*⁻¹ proportional zu u. Eine lineare Abbildung mit jeder projektiven Richtung als Eigenrichtung ist skalar (teste zwei Basisvektoren und ihre Summe). Also M_λ=f_λ M_*. Nach Basiswahl u'=uM_* hat jede **ganze** Familie die Form

    a_λ(u') = f_λ u'.                                 (A)

Dies ist eine Rang-1-Aussage der *Baer-Offsets*, nicht Opus' Rang-1-Annahme für die geerbten Ψ_m.

Für jede Familie i bilden die r Punkte [ℓ_λ:f^i_λ] zusammen mit E=[0:0:1] einen gewöhnlichen Bogen in PG(2,p): keine drei der ersten kollinear; eine Gerade durch E hat nur eine ℓ-Richtung. h=2 ergäbe p+2 Punkte, unmöglich in ungerader Ordnung (elementar: bei einer hypothetischen (p+2)-Menge ohne Dreier trifft jede Gerade durch ein Bogenpunkt genau einen weiteren, alle Geraden haben null oder zwei Punkte; von einem Außenpunkt aus müsste die ungerade Gesamtzahl p+2 gerade sein). **Typ hh fällt.**

Für h=0,1 hat der kleine Bogen p bzw. p+1 Punkte. Beide liegen in einem nichtsingulären Kegelschnitt. Für den (p+1)-Bogen ist das Segres Ovaltheorem. Für den p-Bogen lässt sich die klassische Ergänzung sogar aus dem bereits benutzten Satz 39 selbst kurz herleiten: t=2, Größe p≥7. Wäre kein Außenpunkt frei, hätte jeder Außenpunkt wegen Parität und Lemma D genau 1 oder 3 Tangenten. Es gibt p²+1 Außenpunkte, 2p Tangenten mit je p Außenpunkten, also genau (p²−1)/2 Dreifachtangentenpunkte. Dann wäre die Zahl der Tangentenpaare, die sich außerhalb treffen, 3(p²−1)/2. Direkt ist sie aber C(2p,2)−p=2p²−2p, um (p−1)(p−3)/2 größer. Widerspruch. Ergänze um einen freien Punkt und benutze Segre. Dieser Zusatzbeweis gilt ebenso über jedem ungeraden Körper der Größe ≥7.

Am E ist genau eine Tangente des vollen Kegelschnitts. Die zugehörige ℓ-Richtung d_i ist unter den 2−h verborgenen Baer-Richtungen, denn jede sichtbare Richtung liefert schon eine Sekante durch E. Unter den drei Familien i=X,Y,W müssen zwei dieselbe d_i besitzen (höchstens zwei Optionen). Wähle eine gemeinsame Basis von W*, sodass jene Richtung ∞ ist und die sichtbaren ℓ_t=(−t,1) mit t∈F_p. Eine Normierung jeder ℓ durch Nichtnullskalare ist zugleich Normierung ihres a (entsprechende lineare Umbenennung der Spalte), erlaubt. Die Gleichung des Kegelschnitts in den Koordinaten (ℓ_1,ℓ_2,a) enthält wegen E keinen a²-Term; weil die Tangente an E die Richtung ℓ_2=0 hat, ist der a-Term ein Nichtnullvielfaches von aℓ_2. Daher

    f^i_t = α_i+β_i t+γ_i t²   (γ_i≠0)

für alle sichtbaren t, für beide Familien in **derselben** Parametrisierung. Genau das wird aus der gemeinsamen verborgenen Tangentenrichtung gewonnen.

Betrachte nun das acht-dimensionale Teilstück Z⊕U_i⊕U_j, also den Code-Schnitt mit der verbleibenden T-Spalte null. Auf jeder sichtbaren Baer-Spalte wird die Koordinate durch ℓ_t(z)=−t z_1+z_2 (nach fester Identifikation des Symbolraums mit V) auf Z und durch f^i_t u_i, f^j_t u_j auf den zwei Schnitten gegeben. Vorzeichen oder gemeinsame Skalierungen ändern nicht den Rang. Also ist jede gesamte Baer-Folge der Wert eines **V-wertigen Polynoms Grad ≤2** in t. Ihr Raum hat Dimension höchstens 3·2=6 über F_p. Aber vier sichtbare Baer-Spalten müssen auf diesem 8-dimensionalen Schnitt injektiv sein: zusammen mit der verbleibenden T-Spalte sind es fünf Spalten des MDS-Codes. Mindestens vier sind sichtbar. Rang 8≤6 unmöglich. **Damit fallen dd und dh ebenfalls.**

Beachte den Unterschied zur Baer-Brücke Nr. 428: wir haben Vermutung B für den relaxierten DD-Einzelnachbartest nicht benötigt und nicht entschieden. Der neue Satz benutzt die vollständige Bogenform (alle sichtbaren Baer-Klassen) und den Code-Rang von vier Baer-Spalten plus einem Anker. Er schließt den tatsächlichen Hall-Quotienten aus, nicht notwendigerweise jede isolierte DD-Auswahl.

## 7. Körpererweiterung: ungerade Quadrate, nicht nur Primzahlquadrate

Schreibe jetzt s=ℓ^a (ℓ ungerade prim) statt p als Größe des kleinen Körpers, q=s². Alle Schritte 1–3 gelten wörtlich mit s für p und V=F_s², W=F_q als F_s-Raum, auch für eine einzelne Bogenform. Die zwei Baer-Kosetten, das Hüllkurvenargument, die Parität und die Zählungen hängen nicht an der Primzahlannahme. In 2.2 gibt Ball–Lavrauw 2018 Satz 2 nun die Konizität ab q−s+3+s/ℓ (√q=s), also **f≤1+h+s/ℓ** freie Punkte. Für s≥17 erzwingt weiterhin jedes 3≤k≤s−4 Freiheit. Der große Planaritätsbeweis in §4 bleibt sogar mit f≤t gültig; seine Differenzen und C(s−3,2)>t hängen nur von s und h ab. Damit fällt hh. Für dd/dh trägt §6 mit einer leichten, wichtigen Präzisierung: der Code muss nur additiv über F_ℓ sein. Die Schnitte U_i und die Offsets a_λ: U_i→V sind dann F_ℓ-linear (Dimension jeweils 2a), nicht voraussetzungsgemäß F_s-linear. M_* ist als F_ℓ-lineare Abbildung invertierbar. Setze u'=M_*(u). Die F_ℓ-lineare Abbildung a_λ∘M_*⁻¹:V→V erhält jede F_s-Richtung punktweise als Richtung. Sie ist dennoch eine Multiplikation mit einem einzigen Skalar aus F_s: für x,y F_s-linear unabhängig folgt aus Additivität an x,y,x+y die Gleichheit der drei Skalare; für beliebige parallele Nichtnullvektoren vergleiche mit einem unabhängigen dritten. Also (A) über F_s, ohne zusätzliche Körperlinearität. Der kleine s-Bogen ergänzt sich nach dem kurzen Zählbeweis von §6 zum Oval (Satz 39 gilt s≥7), daher Kegelschnitt. Die zwei Familien mit gemeinsamem d haben V-wertige Grad-2-Folgen über F_s, Bilddimension ≤6a über F_ℓ, während der Schnitt Dimension 8a hat. Widerspruch.

Damit **Hall-Ausschluss für jede ungerade Primzahlpotenz s≥11** (11 und 13 über §5; zwischen 13 und 17 keine ungerade Primzahlpotenz), für additive (s²+2,(s²)^5,s²−2)-Codes schon über dem Primkörper. Die genaue Hall-Annahme ist, dass der Dreierschnitt nach Wahl seiner Translationkoordinaten als Hall-Spreizung von F_q² über F_s erscheint; eine Isomorphie der additiven Translationsebene ist hierbei eine affine F_ℓ-lineare Umkoordinierung der Translationsgruppe. Die stärkere Aussage ohne Additivität folgt nun in §8. Keine Aussage über beliebige Nicht-Hall-Ebenen.

Bei s=9 (ℓ=3) gibt (F) höchstens 4+h freie Punkte. Derselbe Profilprüfer leert den Typ dd (h=0), nicht dh/hh. Zusammen mit §6 oder dem stärkeren §8 fällt dd auch bei Ordnung 81. Ordnung 25 ist nach den bestehenden Rechnungen erledigt. Vor der anschließenden Rangrechnung in §9 wären Ordnung 49 (alle drei Typen) und bei Erweiterung auf Primzahlpotenzen Ordnung 81 (dh/hh) offen. Für Ordnung 9 wird keine neue Aussage beansprucht.

## 8. Stärker: ebene Baer-Blöcke verbieten schon eine einzige Bogenform

Hier wird endgültig kein Dreikanal-Schluss mehr gebraucht. Bezeichnungen s, q=s², F=F_q und θ²=N∈F_s Nichtquadrat. Sei in einer angenommenen Bogenform ein **ebener Teilblock von b sichtbaren Baer-Kosetten** vorhanden. Bisher vorgesehen b=r=s−1 (dd), b=r=s (dh), oder später b=s in einem einzigen hh-Rest bei s=7. Für hh mit b=r=s+1 gibt die kleine Kappe plus E sofort einen unmöglichen (s+2)-Bogen. Für b∈{s−1,s} folgt wie in §6 nach Verschieben zweier Kosetten durch null: die Offsets im Block liegen alle in derselben reellen V-Richtung (hier punktweise, kein u). Die b Punkte [ℓ:f_ℓ] zusammen mit E ergeben einen Kegelschnittbogen der Größe s oder s+1. Der kurze Hüllkurven-/Tangentenpaarbeweis von §6 ergänzt den s-Bogen in ungerader Ordnung s≥7; Segres Ovaltheorem gilt für jede ungerade Primzahlpotenz. Somit ist eine Projektivrichtung als die Tangente in E ausgezeichnet und fehlt im **Block**. Sie muss nicht im gesamten Hall-Netz fehlen.

### 8.1 Normalform auf der gewöhnlichen affine Ebene über F

Multipliziere beide Feldkoordinaten mit einem gemeinsamen F-Skalar, um die ausgezeichnete Baer-Richtung auf θF_s zu legen (die Projektivrichtungen bilden F*/F_s*). Das ist eine Hall-Kollineation und lässt die geerbte Menge in der Menge der nichtreellen Steigungen. Wähle eine invertierbare reelle 2×2-Koordinatentransformation in V, um die gemeinsame Offsetrichtung auf (0,1) zu normieren. Dies ist wiederum eine gewöhnliche F-affine Transformation, die die reellen Richtungen erhält. Die übrigen Baer-Richtungen sind 1+tθ, ℓ_t=Im−t Re. Die Kegelschnittgleichung durch E mit Tangente ℓ_2=0 liefert wie in §6 f_t=α+βt+γt², γ≠0, auf den sichtbaren t im Block. Entferne α,β durch Translation des y-Feldwertes (dessen Im−t Re beliebige affine Funktionen in t liefern kann) und reskaliere y reell um γ⁻¹. Wir erhalten exakt

    Im x = t Re x,          Im y − t Re y = t².          (Q)

Dies gilt auf jeder der b Kosetten, für die b verschiedenen sichtbaren t∈F_s. Alle Schritte erhalten die Bogenform und das Real/Nichtreal-Muster der Steigungen; sie sind keine beliebige F_s-lineare Transformation auf F, die die Desargues-Ebene zerstören könnte.

### 8.2 Eine irreduzible Kurve vom Grad 2s−1

Setze a=Re x, b'=Im x, c=Re y, d'=Im y. Aus (Q) folgt d'a²−b'ac=b'². Mit Frobenius x↦x^s, θ^s=−θ, ergibt Multiplikation mit 4θ²

    θ(x+x^s)(x^s y−x y^s)−(x−x^s)²=0.

Für x≠0 kann durch x² geteilt werden. Auf jedem sichtbaren planaren Baer-Block liegt somit außerhalb x=0 die Kurve

    F(x,y)=θ(1+x^{s−1})(x^{s−1}y−y^s)−(1−x^{s−1})²=0.   (C)

Sie hat Totalgrad 2s−1, und ihre höchste homogene Form ist θ x^{s−2}(x^s y−x y^s). Insbesondere enthält diese **x mit Multiplizität s−1**.

**Absolute Irreduzibilität:** Über einem algebraisch abgeschlossenen Konstantenkörper setze y=x z im rationalen Funktionenkörper. Die Gleichung wird

    z^s−z = R(x) = −(1−x^{s−1})²/[θ x^s(1+x^{s−1})].

Bei einem beliebigen Nullpunkt x₀ von 1+x^{s−1} hat R einen einfachen Pol (s−1 ist in der Charakteristik nichtnull, Zähler dort 4≠0, x₀≠0). Für w=1/z, mit π=x−x₀, ergibt Multiplikation der transformierten Gleichung mit π ein Polynom vom Grad s, dessen Leitkoeffizient πR eine Einheit und dessen übrige Koeffizienten durch π teilbar sind; der konstante Term ist ±π. Eisenstein am diskreten Bewertungsring beweist die Irreduzibilität in F̄(x)[w], also auch in F̄(x)[z]. Der Schritt gilt ebenso bei s=ℓ^a, nicht nur für s prim. Die zwei Koeffizienten 1+x^{s−1} und (1−x^{s−1})² der ursprünglichen y-Gleichung sind teilerfremd. Gauss liefert die Irreduzibilität von F in F̄[x,y] und damit ihrer Homogenisierung. Kein Charakter-Summen-Eingang ist nötig.

### 8.3 Zu viele Tangenten, zu hoher Fernfaktor

Jede der b planaren Baer-Kosetten enthält n echte Tangentenpunkte des gewöhnlichen geerbten Dualbogens (n verschiedene Schnittpunkte mit den geerbten L_m). Sie sind auf verschiedenen Kosetten verschieden, denn drei sichtbare Hall-Geraden dürfen sich nicht treffen. Die b Kosetten schneiden sich auf der gewöhnlichen Geraden x=0 in b verschiedenen F_s-affinen Geraden mit verschiedenen Richtungen und ohne Dreierschnitt. Auf jeder solchen F_s-Geraden liegen b−1 echte Baer–Baer-Schnittpunkte, also höchstens s−b+1 der n Tangentenpunkte. Somit liegen auf F=0 mindestens

    b(n−s+b−1)

verschiedene endliche Tangentenpunkte. Die große algebraische Hülle Φ des geerbten Bogens hat Grad 2t=2(s+1+h). Für die drei benötigten Fälle ist der obige Wert **größer** als (2s−1)·2t ab s=7:

| Typ / Block | n | b | untere Zahl Tangenten bei s=7 | Bézout-Preis |
|---|---:|---:|---:|---:|
| dd | s²−s | s−1 | 240 | 208 |
| dh | s²−s−1 | s | 280 | 234 |
| hh, nur s von s+1 Baer-Kosetten | s²−s−2 | s | 273 | 260 |

Allgemein im ersten Fall kürzt sich s+1, sodass (s−1)(s−2)>2(2s−1), wahr für s≥7. Der dritte (schlechteste Fall b=s) hat Differenz s³−5s²−13s+6≥2s²−13s+6>0 für s≥7; der zweite erst recht. Ferner trägt für s≥9 sogar b=s−1 in jedem h≤2. Bézout erzwingt wegen der absoluten Irreduzibilität von F die Teilbarkeit F|Φ in der affinen Form.

Aber die höchste homogene Form von Φ (Restriktion auf die Dualgerade V∞^⊥, also gewöhnliche Ferngerade der Tangentenkoordinaten) ist ein Nichtnullskalar mal dem **Quadrat des Produkts der t verschiedenen fehlenden Richtungen**: alle s+1 reellen Projektivrichtungen und die h verborgenen geerbten Steigungen. Deshalb ist dort die Multiplizität von x=0 **genau zwei**. Nach F|Φ müsste die höchste Form von F, insbesondere x^{s−1}, diese höchste Form teilen. s−1>2. Widerspruch. Das gelingt ohne irgendeine Aussage über die weiteren Faktoren der großen Hülle.

Damit ist die geometrische Bogenform in Hall(s²) ab s=11 ausgeschlossen, außerdem der dd-Fall s=9. Die einzige Ausnahme, die in der untenstehenden Rechnung bei s=7 hh noch überlebt, besitzt einen planaren Siebenerblock, und fällt exakt durch die dritte Zeile dieser Rechnung. Der alternative Dreikanal-Schluss aus §6 wird nicht mehr benötigt. Insbesondere macht die geometrische Aussage keine Additivitätsvoraussetzung an einen hypothetischen Code: wo dessen Dreierschnitt eine Hall-Ebene mit q−1 sichtbaren und zwei verborgenen Klassen ist und eine Bogenform verlangt (Nr. 401 bzw. Satz L(c)), ist dieser Dreierschnitt ausgeschlossen. Sie ist kein pauschaler Ausschluss aller nichtlinearen Stärke-5-Codes.

## 9. Ordnung 49: vollständige kleine Baer-Kappenrechnung (ohne Spreizungskatalog)

### 9.1 Vollständigkeit des Eingangs und Symmetrie

Für s=p=7 rechnen wir direkt in F_49=F_7(θ), θ²=3. Sichtbare Baer-Richtungen t∈{0,…,6,∞}, mit ℓ_t=(−t,1), ℓ_∞=(1,0). Sieben bzw. acht oder sechs sichtbar, entsprechend h. Für jede sichtbare Menge L (r Richtungen) normalisiere durch Translation die Offsets der ersten beiden Richtungen auf null. Die verbleibenden r−2 Offsets ergeben eine 2×(r−2)-Matrix über F_7. Rang 0 oder 1 genau dann, wenn die Baer-Kappe eben ist (Rang0 ist wegen der sichtbaren Dreier ohnehin unmöglich). Diese Fälle fallen durch §8 bzw. den (s+2)-Bogen. Im nichtplanaren Fall hat die Matrix Rang 2. Die GL₂(F_7)-Wirkung auf den V-Koordinaten erlaubt exakt eine eindeutige reduzierte Zeilenstufenform für ihren Zeilenspann. Es gibt [r−2 über 2]_7 solcher Matrizen, also 2850, 140050, 6865251 vor dem Kappentest. Der Kappentest prüft für sämtliche Dreier, dass die eindeutige ℓ-Relation nicht auch beide Offsetwerte annulliert. Dies ist die genaue Bedingung, dass keine drei Baer-Kosetten zusammentreffen.

Zusätzliche Symmetrie: Multiplikation in F_49* und Frobenius, modulo gemeinsamen F_7*-Skalar, ergibt die Diedergruppe der Ordnung 16 auf den acht Baer-Richtungen. Das transformierte ℓ wird zu ℓ_{t'} neu skaliert und der Offset mit demselben Faktor. Dann neu translieren und Zeilenspann zur Stufenform reduzieren. Jede dieser Transformationen ist eine Hall-Kollineation und erhält die gewöhnliche F_49-Geometrie (Frobenius semilinear). Die Polynomräume unten bleiben ebenfalls erhalten: bei Frobenius werden auch die Koeffizienten konjugiert, sodass der Totalgrad unverändert bleibt; GL₂(F_7) skaliert X^pY−XY^p um die Determinante, gemeinsamer Feldskalar skaliert es um seinen (p+1)-ten Potenzwert, Translation ändert die höchste Form nicht. Es werden Vertreter aller sichtbaren Richtungssets unter Diederwirkung (h0 vier, h1 und h2 je einer) und je alle Vertreter des Stabilisators auf Zeilenspannen erzeugt. Die aufsummierten Bahngrößen werden explizit mit der rohen Zahl aller Kappen verglichen; dadurch ist auch die RREF-/Gruppenbuchführung abgesichert. Kein Kappenpunkt, Geerbten-Rang oder Hall-Ebenentyp wird durch eine Heuristik weggelassen.

| h | sichtbare Richtungsbahnen | nichtplanare Kappen (vor Stabilisator, Summe) | Vertreter |
|---|---:|---:|---:|
| 0 | 4 | 4×1855 | 3338 |
| 1 | 1 | 64905 | 32580 |
| 2 | 1 | 1965258 | 123490 |

### 9.2 Hüllzerfall-Rangtest auf höchstens 336 affinen Punkten

Für eine normierte Baer-Kappe sei U_A die Menge der Punkte, die auf **genau einer** der r sichtbaren Baer-Kosetten liegen. Darin gibt es r(q−r+1)=r(n+2) Punkte, höchstens 2r sind keine Tangentenpunkte der geerbten Hülle. Alle anderen sind Schnittpunkte mit genau einer geerbten Geraden. Definiere die höchste Fernform

    B(X,Y)=(X^7Y−XY^7)²     (Grad 16).

Die Hülle Φ hat Totalgrad genau d=2(p+1+h) und ihre höchste Form ist B mal die h quadrierten nichtreellen fehlenden Richtungsfaktoren (Satz 39 am V∞). Insbesondere B teilt sie. Setze k=5, D=d+k, und Q_D gleich dem Raum aller Polynome vom Grad ≤D, deren höchste homogene Form im Grad D durch B teilbar ist (Nullform erlaubt). Dimension C=binom(D+2,2)−16. Eine Basis: alle Monome Grad <D, dazu B·Monome Grad D−16. Rechne exakt den Rang ihrer Auswertung auf U_A.

Wäre der Bogen vorhanden, so ist 

    {Φg: deg g≤5} ⊂ Q_D

21-dimensional (Polynomring nullteilerfrei). Seine Auswertung kann nur an höchstens 2r Lochpunkten ungleich null sein. Also muss der Auswertungskern von Q_D Dimension mindestens a=21−2r haben. Der Test schließt die Kappe aus, sobald rank≥C−a+1. Dies ist robust gegen **alle** Möglichkeiten, je zwei Löcher zu wählen, ohne solche Löcher überhaupt aufzuzählen. Er prüft lediglich eine notwendige Bedingung, beansprucht keinen hinreichenden Bogenkonstruktor.

| h | D | C | Rangschwelle | Vertreter | Rest nach Stufe 1 |
|---|---:|---:|---:|---:|---:|
| 0 | 21 | 237 | 229 | 3338 | 0 |
| 1 | 23 | 284 | 278 | 32580 | 8 |
| 2 | 25 | 335 | 331 | 123490 | 419 |

`rankcaps.cpp` benutzt nur exakte F_49-Arithmetik mit Multiplikationstafel, F_7-RREF und endlicher Enumeration. SIMD beschleunigt unabhängige F_7-Additionen/Modularsubtraktionen für die beiden Koeffizienten des F_49-Elements; eine skalare Alternative ist vorhanden. Es darf bei Erreichen der Rangschwelle abbrechen, sonst gibt es den exakten Rang aus. Keine CAP, keine Zufallsauswahl. Der Prüfer für Stichproben benutzt eine unabhängige Array-Gauß-Elimination über F_49 und vergleicht 18 vollständige Ränge, einschließlich der beiden ersten Restfälle h1. (Die Stichproben sind nicht das Vollständigkeitsargument.)

### 9.3 Zweite Stufe: tatsächliche verborgene Steigungen und weitere Tangenten

Für jede der 8 bzw. 419 Restkappen bilde den exakten Kern I_D der Auswertung auf U_A mit unabhängiger F_49-Elimination. Nun wähle die h verborgenen nichtreellen Steigungen (42 Möglichkeiten bzw. C(42,2)=861), und fordere, dass die höchste Form nach Abteilung des bekannten B dort jeweils doppelte Nullstellen hat. Das sind 2h lineare Gleichungen über F_49 (Wert und Ableitung). Dies ergibt den Unterraum J⊆I_D, mit Dimension e'. Alle Produkte Φg mit g durch die Lochstütze annulliert liegen in J. Deren Raum hat Dimension ≥a=21−2r. Falls e'<a, ist der Fall erledigt. Falls e'≥a>0, muss außerdem irgendein Produkt die exakte höchste Form in Grad D besitzen: es gibt ein von null verschiedenes annullierendes g und Multiplikation durch eine passende Potenz eines Monoms hebt es auf Grad genau 5. Da Φ Grad genau d hat, ist der Grad des Produkts genau D. Sind sämtliche höchsten Koeffizienten in J null, fällt der Fall ebenfalls.

**Äußertangenten-Bilanz:** Jede geerbte Hall-Gerade besitzt genau zwei weitere Punkte, in keiner sichtbaren Baer-Kosette und auf keiner anderen geerbten Geraden. Diese 2n verschiedenen Punkte sind Tangentenpunkte und außerhalb der gesamten Baer-Vereinigung. An ihnen verschwinden sämtliche Produkte Φg. Bezüglich einer Basis von J bedeutet dies: ihre Auswertungsvektoren liegen in einem Vektorunterraum von Dimension höchstens e'−a. Für alle affinen Punkte außerhalb der Baer-Vereinigung wird dieser Auswertungsvektor gebildet. Nullauswertungsvektoren sind frei mitzählbar. Für Dimension c>0 hat ein solcher Unterraum höchstens (49^c−1)/48 projektive Richtungen; summiere daher die entsprechend vielen größten Multiplizitäten projektiver Auswertungsvektoren (für c=0 nur die Nullvektoren). Dies ist eine **obere** Schranke, unabhängig davon ob die betreffenden Richtungen überhaupt zusammen in einem Unterraum liegen. Ist sie kleiner als 2n, fällt die Konfiguration. So fallen alle 336 h1-Wahlen (8×42).

**Gemeinsame Linienfaktoren:** Vor oder nach obiger Restriktion kann man zudem sämtliche gemeinsamen Nullpunkte von J zählen (einschließlich U_A). Enthält eine gewöhnliche affine F_49-Gerade mehr als D solcher Punkte, ist ihre Gleichung ein Faktor **jedes** Polynoms in J. Sind es j verschiedene Geraden, so teilt ihr Produkt jedes Φg. Höchstens 2+h können Φ selbst teilen, weil sie verschiedenen freien Punkten des geerbten K entsprechen (Abschnitt 2). Die übrigen teilen jedes g im mindestens a-dimensionalen Raum der Lochannullatoren vom Grad ≤5. Sind es b solche Linien, reduziert sich die Dimension dieses Raums auf höchstens C(5−b+2,2). Für h2 (a=5) höchstens b=3; also höchstens 7 gemeinsame Geraden insgesamt. Findet die Rechnung mindestens 8, fällt die Konfiguration ohne weitere Suche. Dieser Schluss ist auch gültig, wenn J eine noch nicht auf die verborgenen Steigungen eingeschränkte Version des Kerns ist. Alle Durchschnitte und Nulltests sind endlich über F_49.

### 9.4 Letzter hh-Rest und geometrischer Schluss

Die einzige danach übrig bleibende Kappenbahn hat Richtungsmaske 255, RREF-Zeilen `100000`, `011531`, in der Ordnung t=0,1,…,6,∞ mit den ersten beiden Offsets null. Der Prüfer rekonstruiert die acht Punkte und kontrolliert per eigenem F_7-Rangtest, dass genau nach Weglassen von t=2 sieben in einer Ebene liegen. Die sieben Kosetten bilden daher den Planarblock mit b=7 aus §8. Auf ihrem irreduziblen Träger Grad 13 liegen ≥273 Tangentenpunkte der großen Hülle Grad 20, über der Bézout-Grenze 260; die höchste Form enthält x⁶ statt x². Damit fällt der letzte hh-Rest **von Hand**, unabhängig von der Wahl der beiden fehlenden nichtreellen m. Es gibt keinen Überlebenden und keine Faktorliste/Bogenkonstruktion. Die direkte Bogenformsuche ist nicht nötig (ein experimenteller Suchbaum für diese Sonderlage wurde abgebrochen, er wird für keinerlei Ausschluss benutzt).

**Somit fallen bei Ordnung 49 alle drei Typen durch die Einzel-Bogenform, ohne DD-Spreizungskatalog und ohne Additivität.**

## 10. Einordnung und Literaturabgrenzung

Der Satz ist **eine Aussage über Bögen durch einen ausgezeichneten Punkt**, nicht die Nichtexistenz sämtlicher Bögen oder Ovale in Hall- oder dualen Hall-Ebenen: in der projektiven dualen Hall-Ebene ist die Bogenform genau ein q-Bogen mit dem zur Translationsgeraden dualen Translationspunkt. Denn Hinzufügen der Translationsgeraden zu den q−1 sichtbaren affinen Hall-Geraden ergibt ein q-elementiges duales Arc; die zwei ausgelassenen Richtungen garantieren, dass auch auf der Translationsgeraden keine drei zusammenlaufen. Umgekehrt entsprechen die übrigen q−1 Linien eines solchen dualen Arc verschiedenen affinen Richtungen. Bekannte Ovale, die den ausgezeichneten Punkt meiden, widersprechen dem nicht.

Kurzer Literaturabgleich, keine maßgebliche Prioritätswache: G. Korchmáros, [Ovali nei piani di Hall di ordine dispari](https://www.bdim.eu/item?fmt=pdf&id=RLINA_1974_8_56_3_315_0), 1974, S. 315–317, konstruiert gewöhnliche Hall-Ovale durch Derivation (Originalpassagen gelesen); Aguglia–Giuzzi, [EJC 15 (2008), N37](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1n37/pdf), Einleitung, besprechen geerbte Ovale auch im dualen Hall-Fall (Original gelesen), ihr eigentlicher Satz betrifft Charakteristik 2. Rinaldi, *Arcs in the Hall planes*, [DOI](https://doi.org/10.1007/BF03322214), 1996, referiert Konstruktionen geerbter Bögen, Volltext nicht geprüft. Blokhuis–Kovács–Nagy–Szőnyi, [Inherited conics in Hall planes](https://arxiv.org/abs/1805.09984), Discrete Mathematics 2019, untersucht vererbte Kegelschnitte; einschlägig als Hintergrund, trägt unseren Ausschluss nicht allein. Auch die aktuelle Arbeit [Inherited conics in André planes of odd order](https://doi.org/10.1007/s10623-026-01999-4) behandelt geerbte gewöhnliche Ovale, nicht in der aufgerufenen Kurzfassung den Spezialpunkt (Abstract/Suchauszug). Eine Neuheitsbehauptung erfordert gesonderte Literaturwache unter älterer Moulton-Terminologie.

### Was sich ergibt (vermutet, höchstens drei Punkte)

1. Der Hall-Ausschluss ist bei Primzahlquadraten wesentlich stärker als der geplante Einzelnachbartest. Ich würde ihn zuerst unabhängig gegenlesen lassen (insbesondere §§2.2, 8.2/8.3, 9.1/9.3), bevor man die riesige Katalogrechnung endgültig streicht. Nr. 428 in der reinen DD-Form bleibt eine eigene, jetzt für den Hall-Ausschluss nicht nötige Vermutung.
2. Für Ordnung 81 sind bei dh/hh jetzt nur nichtplanare Baer-Kappen **ohne ebenen Achterblock** möglich; ein solcher Block würde nach §8 ebenfalls fallen. Ein auf 7–8 Baer-Kosetten reduzierter Hüllraumtest könnte diese beiden kleinen Fälle schließen. Nicht einfach die wesentlich größere RREF-Liste der Ordnung 81 laufen lassen.
3. Der eigentliche allgemeine Hebel ist das Paar aus Hüllraum-Rang und Polynom-Fernfaktor. Bei anderen abgeleiteten Ebenen, besonders André-/subregulären Typen, wären die Baer-Kosetten eines einzelnen Reguluswechsels und die noch gewöhnlichen Linien erneut auf eine kleine Kappe zu projizieren. Es muss dabei neu geprüft werden, wie viele echte Tangenten je Kosette bekannt sind und wie viele Richtungen nach mehreren Ableitungen fehlen. Ein Transfer wird hier nicht behauptet.

## 11. Reproduzierbarkeit

Prüfarchiv: `STAERKE5_HALL_BAER_KOPPLUNG_DOT.zip`. POSIX-`run.sh`, C++17-Compiler mit OpenMP, Python 3 mit NumPy; keine GPU, keine Optimierungstoleranz, keine externen Solver. Vollständige Enumeration für p=7; der Ebenenprofiltest ist eine gelockerte aber für p=11,13 und s=9 h=0 vollständig negative ganzzahlige Rechnung. Vier Threads im Volltest. `rankcaps` beendet einen Rangtest nur nach Erreichen einer gültigen Schranke oder nach Gaußabschluss. Restwahlen werden einschließlich aller 336 (h1) bzw. 360759 (h2=419×861) Labelkombinationen protokolliert. Der letzte einzelne geometrische Rest enthält alle seine möglichen verborgenen Steigungen; sein Siebenerblock wird unabhängig aus dem RREF-Tupel rekonstruiert.

Zwei (mehrere) Gegenproben: echte nichtplanare kleine Baer-Kappen, aber ohne behauptete vollständige Bogenform (Paar-/Dreier- und Lochinzidenzkontrollen); planare Baer-Offsetbeispiele, bei denen der Rangfilter allein **nicht** ausschließt; zwei verschiedene Tangentenrichtungen liefern in §6 tatsächlich Rang 8, während dieselbe nur Rang 6 liefert; Kurvenidentität aus §8 auf sämtlichen affinen Punkten mit x≠0 bei p=7,11,13, zusätzlich die zu schwache Bézout-Zahl 228≤260 für nur sechs planare Kosetten im hh-Fall p=7. Alle 18 ausgewählten SIMD-Vollränge nochmals exakt mit getrenntem Tabellen-Gauß geprüft.

```sh
PYTHONSAFEPATH=1 NPROC=4 sh run.sh
```

Alle Referenzen werden am Ende mit `diff` verglichen. Vollständige Wiederholung: 317 Sekunden Wandzeit (4 Threads), Rückgabecode 0, sämtliche 19 Referenzvergleiche identisch, auch mit gesetztem PYTHONSAFEPATH. Quellstand und Referenzsummen liegen bei. Nichts im Repository verändert.
