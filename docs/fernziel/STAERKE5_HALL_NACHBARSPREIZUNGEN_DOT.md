Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: Einzelnachbartest für Hall-Quotienten – André- und Fastkörperspreizungen in Ordnung 49

Dot (ChatGPT; genaue Modellversion nicht verifiziert), 27.12.2026. Nur gelesen; keine Änderung am Repo, kein Lean. Lesestand [8e2682b5dff547aeeb189934890818c40b581db5](https://github.com/Justus42/covering-arrays-theory/commit/8e2682b5dff547aeeb189934890818c40b581db5), Merge #800, Nachtrag 298.

## Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Einzelnachbarprinzip:** Aus Hall-H, Paar-Komplementarität und DD entsteht ein vollständiger Test auf der *einen* gegebenen markierten Spreizung. Die zweite Spreizung darf unbekannt bleiben. | hergeleitet | ungerades p, dd/dh |
| **p=7: jeder der beiden Nachbarn eines sichtbaren spurfreien Baer-Paares kann weder desarguessch noch Hall sein.** | nachgerechnet (1 bzw. 260 normierte Fälle), hergeleiteter Übertrag | beliebige Markierung, keine Annahme über den anderen Nachbarn |
| **p=7: auch beide nichtdesarguesschen Fastkörperebenen fallen einzeln** (Dickson/André und außergewöhnlicher Zassenhaus-Fastkörper) | nachgerechnet (445 bzw. 342 normierte Fälle), Klassifikation übernommen | beliebige Markierung, dd/dh |
| **p=7: jede André-Ebene fällt als einzelner Nachbar, wenn wenigstens eine ihrer beiden ursprünglichen André-Achsen markiert ist.** | nachgerechnet (99 gemeinsame Familien, 55.399.209 Suchknoten, keine CAP) | alle 64 Normschalter, beide Achsenrollen; andere Nachbarebene beliebig |
| Beide Nachbarn André mit jeweils beiden ursprünglichen Achsen markiert | hergeleitet für p≥11; nachgerechnet für p=5,7 schon ohne DD | hierfür genügt der alte C-Preis in vier homogenen Teilträgern; bei p=7 höchstens 24 verschiedene D |
| **Jeder noch mögliche Nachbar bei p=7 hat mit jedem regulären Spread höchstens 36 Komponenten gemeinsam.** | hergeleitet aus Geometrie und Einzelnachbartest | sichtbares spurfreies Baer-Paar, beliebige Markierung |
| DD erzwingt keine lokale Regulusvervollständigung: explizite 9-Label-Konfiguration mit fehlender Reguluslinie | nachgerechnet, unabhängiger Blockrang | zwei André-Wechsel, nur Teilmodell; kein Gegenbeispiel zur vollen MDS-Hypothese |
| Verbleibende Ebene-Typen bei Ordnung 49 | hergeleitet aus Literaturkatalog und Tests | 1.343 von 1.347 Typen nicht einzeln ausgeschlossen; bei fünf davon (übrige André) die markierten Achsen eingeschränkt |
| Allgemeiner Hall-Ausschluss in Ordnung 49 oder für alle p; alle anderen markierten André-Ebenen | offen | keine Aussage für Typ hh |

**Kern:** Man muss nicht zwei konkrete Spreizungen zugleich klassifizieren. Für jede vorgegebene Spreizung des ersten Nachbarn sind die anderen Matrizen (B_m) durch ihre Zuordnung zu den festen (D_m) bereits bestimmt. Die volle DD-Bedingung lässt sich als gemeinsamer Singularitätsfilter im *ersten* Graphsatz rechnen. Bei p=7 sterben die überprüften Familien spätestens mit sehr wenigen festgehaltenen Kanten, obwohl 41 Kanten gebraucht werden. Dadurch wird aus dem früheren Paarausschluss erstmals ein Ausschluss einzelner Nachbarn, unabhängig vom Typ der jeweils anderen Ebene.

## 0. Eingänge und Abgrenzung

**Übernommen:** Nr. 410, 411 und Nachträge 297, 298; `docs/fernziel/STAERKE5_HALL_OPUS.md` §§1–3 (H1/H2, HK), `MDS_QUOTIENTEN_KOPPLUNG_DOT.md` §2 (Q,H,G), `GEGENLESE_HALL_KOPPLUNG_HELIUM.md` (Vorzeichenkorrektur), `STAERKE5_HALL_DRITTQUOTIENT_DOT.md` §2 und `STAERKE5_HALL_GEBROCHENE_TRAEGER_DOT.md` §§1–3 (Hall-H, D-Klasse, DD, C,C₁,C₂). Lesestand oben. Die Eingänge werden nicht erneut vollständig gegengelesen; die neue Einzelnachbarrechnung beruht auf ihnen. Keine Annahme über die vollständige MDS-Ergänzbarkeit der unten geprüften partiellen Modelle.

(p) ungerade prim, (q=p^2), (F=mathbb F_q). Im ursprünglichen Hall-Quotienten sind zwei Komponenten verborgen; (h=0,1) zählt die verborgenen geerbten Komponenten (dd/dh). Die sichtbaren geerbten Steigungen (min M) haben (|M|=p^2-p-h). Fixiere ein sichtbares spurfreies Baer-Paar. In den gemeinsamen Koordinaten des übernommenen Drittquotientenberichts gelten

```
B_m=A_m D_m,  tr D_m=0,  det D_m=ρ=−μ,  D_m²=μ I,
μ∈F_p* Nichtquadrat.
```

Die (D_m) sind verschiedene Elemente der ganzen Spur-null-Klasse (D) mit (|D|=p(p-1)) (bei dd die ganze Klasse, bei dh fehlt genau eine Matrix). Beide Graphfamilien A und B sind nichtsingulär, paarweise komplementär und in den entsprechenden, wirklich markierten Nachbarspreizungen enthalten. Der Test verwendet nur diese Eingänge und DD; weder G noch zusätzliche Baer-Tangenten müssen benutzt werden. Typ hh wird nicht bearbeitet.

## 1. Teilfrage 1: Was ein großer regulärer Teil geometrisch bedeuten würde

### 1.1 Regulusabschluss ist kein lokaler Schluss aus DD

**Hergeleitet:** Drei paarweise windschiefe Linien in PG(3,p) bestimmen ihren Regulus eindeutig. In Koordinaten mit zwei Achsen x=0, y=0 kann die dritte als y=x geschrieben werden; der Regulus besteht aus den Graphen y=λx, λ∈F_p, und der Fernkomponente. Liegen die drei in einem regulären Spread, ist dieser Regulus ganz in *diesem* regulären Spread. In einem beliebigen Spread ist die letzte Aussage falsch. Insbesondere legt DD durch drei gekoppelte Komponenten nur eine Ungleichung für die drei beschrifteten Matrizen fest. DD enthält keinen Gleichheits- oder Existenzsatz für die übrigen p−2 Komponenten desselben Regulus.

**Nachgerechnet (konkrete negative Kontrolle):** Das Programm `regulus_probe.py` konstruiert bei p=7 eine André-Spreizung, deren zwei Normklassen 1,2 gewechselt sind (siehe §2.1). Eine partielle Beschriftung mit neun verschiedenen D erfüllt Hall-H, die Paar-Komplementarität von A,B,D und *alle* 84 DD-Dreier. Mit Matrixkodierung (a p^3+b p^2+c p+d), für die Matrix mit Zeilen (a,b),(c,d), liefert es

| A | B | D |
|---:|---:|---:|
|114|525|817|
|2114|290|2248|
|916|2174|84|
|679|2252|461|
|2055|2284|252|
|1884|1045|2339|
|1403|1827|1271|
|966|2353|175|
|531|2316|426|

Die ersten drei A-Komponenten erzeugen den Regulus mit den acht Komponenten
114, 2114, 916, 1310, 1720, 1711, ∞, 515. Insbesondere fehlt 515 in der gewählten André-Spreizung. Die direkte Berechnung erfolgt durch Zerlegung nach den ersten beiden markierten Linien: für drei Graphen a,b,c ist (T=(c-a)(b-c)^{-1}); die weiteren Regulusrichtungen sind durch die Graphen mit Koordinaten (v=ulambda T) in dieser Zerlegung gegeben. In den ursprünglichen Graphkoordinaten ist das ((I+lambda T)^{-1}(a+lambda Tb)), oder bei (I+lambda T=0) die Fernkomponente. Hier sind sämtliche angegebenen Werte direkt bestimmt. `independent.py` prüft alle 84 DD-Dreier mittels wirklichem 6×6-Blockrang.

**Grenze des Gegenbeispiels:** Nur neun statt mindestens 41 geerbte Label. Ein globaler Satz für die volle Menge (M) ist damit nicht widerlegt. Aber der vorgesehene lokale Regulusabschluss durch drei Komponenten und DD kann nicht als Induktionslemma benutzt werden. Die zweite Graphfamilie des Beispiels ist lediglich eine partielle Spreizmenge; ihre Vervollständigung wird nicht behauptet.

### 1.2 Neuer elementarer regulärer Abstand

**Hergeleitet (Abstandslemma):** Ist (S_0) ein regulärer Spread in PG(3,p), (S) ein Spread und

```
|S ∩ S₀| > p²+1−2p,
```

so ist S entweder regulär (S=S₀), oder S entsteht aus S₀ durch Ersetzen genau eines Regulus durch seinen Gegenregulus, ist also Hall. Keine Prioritätsaussage über dieses elementare Lemma.

Beweis: Jede Linie (ellin Ssetminus S_0) trifft genau p+1 verschiedene Komponenten von S₀, eine je Punkt von (ell). Zwei Punkte auf derselben S₀-Linie würden (ellin S_0) ergeben. Das Trefferset (R_ell) ist ein Regulus des regulären Spreads. Dafür kann man S₀ als Feldreduktion von PG(1,p²) schreiben. Die beiden F_p-Basisvektoren der nichtregulären Linie (ell) sind über F_{p²} unabhängig, sonst wäre (ell) eine reguläre Komponente. Nach einem F_{p²}-linearen Basiswechsel erscheinen die p+1 betroffenen Richtungen als PG(1,p), also als Baer-Teilgerade bzw. Regulus. Alle Komponenten von (R_ell) fehlen in S, da S seine Linien paarweise disjunkt enthält.

Zwei verschiedene Reguli eines regulären Spreads haben höchstens zwei gemeinsame Linien: drei bestimmen den Regulus. Treffen also zwei neue Linien unterschiedliche Reguli, fehlen in S mindestens (2(p+1)-2=2p) alte Komponenten. Dies ist unter der behaupteten strikten Schranke unmöglich. Daher treffen sämtliche neuen Linien denselben Regulus R. Jede solche Linie liegt im Gegenregulus von R (drei R-Linien reichen, um die gemeinsame Regel zu bestimmen). Es gibt p+1 Gegenreguluslinien, also höchstens p+1 neue und mindestens p+1 fehlende Komponenten. Weil beide Spreads p²+1 Linien haben, sind die Zahlen gleich. Also sind exakt R herausgenommen und der gesamte Gegenregulus eingesetzt. □

**Hergeleitet (Folgerung):** Bei p=7 ergibt die Einzelprüfung unten, dass weder Hall noch regulär als einzelner Nachbar vorkommt. Damit hat jeder hypothetische Nachbar höchstens (49+1-14=36) Linien mit *jedem* regulären Spread gemeinsam. Insbesondere bleiben bei (|M|≥41) mindestens fünf (bei dd sechs) der sichtbaren geerbten A- bzw. B-Komponenten außerhalb jedes regulären Trägers. Dies gilt unabhängig von der Achsenlage, also auch wenn die reguläre Vergleichsspreizung weder W noch die andere Baer-Achse enthält.

Das ist eine tatsächliche strukturelle Einschränkung in der entgegengesetzten Richtung zur zunächst erwogenen Erzwingung sehr großer regulärer Teilspreizungen. Würde man ≥37 gemeinsame reguläre Linien aus den vollen Gleichungen herleiten, wäre der Hall-Fall p=7 sofort ausgeschlossen. Eine solche Herleitung steht nicht; die neun Label oben zeigen jedenfalls, warum lokale Reguluszählung allein das nicht leistet.

**Präzises Hindernis allgemein:** Die Triple-Zählung über Reguli erfüllt für jede Spreizung (S) die Identität (sum_R inom{|Scap R|}{3}=inom{|S|}{3}). Sie sagt nicht, wie viele der R-Mengen ganz enthalten sind. Ohne einen zusätzlichen globalen Satz zur Rang-/DD-Verteilung hat sie keinen Schluss auf große Schnittmengen mit *einem* regulären Spread. Auch die früheren Gegenbeispiele G₁/G₁ und G₂/G₂ ohne DD bleiben für diese Frage relevant.

## 2. Teilfrage 2: Welche Nachbarfamilien lassen sich ausschließen?

### 2.1 Zweiteilige André-Träger

**Hergeleitet:** Bezeichne im zweidimensionalen F_p-Raum (F) die Skalarkarten durch (K={M_a:ain F}) und die Frobeniusabbildung durch (	au). Die André-Spreizung mit ursprünglichen Achsen x=0 und y=0 besitzt, außer diesen beiden Achsen, genau die (p^2-1) Graphmatrizen

```
S_C={ M_a : a≠0, N(a)∉C } ∪ { M_a τ : a≠0, N(a)∈C },
C⊆F_p*.
```

Die Normformel (det M_a=N(a)), (det	au=-1) und (det(M_a-M_b	au)=N(a)-N(b)) (bis auf Wahl der rechten/ linken Frobeniuskonvention) zeigen, dass der Wechsel pro Normfaser genau die Bedingung für paarweise komplementäre Graphen ist. Jede Normfaser hat p+1 Elemente. Insbesondere ist auch jede vollständige monomial/Frobenius-Spreizung mit Graphen in diesen zwei Trägern von dieser Form: zwei unterschiedliche Typen innerhalb derselben Normfaser sind unverträglich, und vollständige Größe erzwingt sämtliche Koeffizienten. Dies umfasst die entsprechenden verallgemeinerten André-Spreizungen in Grad zwei; keine Aussage über andere Konstruktionen, die nur ähnlich heißen.

Die Normkreise sind Reguli (Norm-1-Kreis parametrisiert durch ((t+θ)/(t-θ)), (tin F_pcup{∞}), in F_{p²}, (θ^p=-θ)); Multiplikation mit einem a₀ von gegebener Norm liefert jede Faser. Die Gegenreguluslinien sind die gedrehten Graphen (M_aτ) mit derselben Norm, da sie jeden der p+1 ursprünglichen Graphen schneiden und untereinander disjunkt sind. Ein einzelner Normwechsel ist daher Hall.

**Hergeleitet:** Sind beide Nachbarn André und bei beiden die ursprünglichen zwei Achsen markiert, zerfällt jede sichtbare Familie in zwei homogene Matrixträger (eingebettetes Feld bzw. dessen rechte Translate). Auf den vier möglichen Schnittfamilien gilt Lemma C des Drittquotientenberichts (höchstens 2(p+1) Indizes je Schnitt). Somit

```
|M| ≤ 8(p+1).
```

Für p≥11 gilt (p^2-p-1>8(p+1)), also Ausschluss beider solcher Nachbarn. Keine Annahme von Rang 1. Das allein schließt keinen einzelnen André-Nachbarn bei p≥11 aus.

**Nachgerechnet:** Für p=5,7 ist schon die Hall-H-Kandidatenmenge in der entspannteren Vereinigung beider Normalisatorträger zu klein: alle (Ain K^*cup K^*	au), (Bin (L^*cup L^*	au)Z). K kann durch simultane Konjugation fixiert werden, L läuft durch p(p−1)/2 eingebettete Körper, Z durch p(p²−1) projektive Rahmen (Skalare absorbiert die Vereinigung). `normalizers.cpp` zählt alle verschiedenen (D) der festen Spur-/Determinantenklasse mit (AD) in der B-Vereinigung. Maximum 14 bei p=5, 24 bei p=7, statt benötigter 19 bzw. 41. Das verwendet weder Paar-Komplementarität noch DD. Der zusätzliche echte Normmaskentest `andre.cpp` bei p=7 durchläuft 3.612.672 Einstellungen mit wirklichen Normschaltern und ergibt ebenfalls maximal 24 mögliche D. Die Reduktion der ersten Maske per Normmultiplikation und Komplement ist eine tatsächliche Linkskoordinatenänderung der beiden Familien; dafür wird B über alle Schalter und Rahmen durchlaufen.

### 2.2 Ausnahmsweiser Fastkörper: expliziter Graphsatz

**Hergeleitet/nachgerechnet:** Über F₇ sei
```
i = ((0,1),(-1,0)),       j = ((3,2),(2,-3)),
k = i j,                 h = (I+i+j+k)/2,
s = (i+j)/3.
```
Erzeuge G durch i,j,h,s. Die exakte Gruppenaufzählung in `exceptional.cpp` ergibt 48 Elemente, alle Determinante 1, für jedes (g≠I) gilt (det(g-I)≠0). Für verschiedene g,h folgt (det(g-h)≠0) durch Multiplikation mit g⁻¹. G ist also scharf transitiv auf den 48 Nichtnullzeilenvektoren. Wähle eine Nichtnullzeile e und für jedes y≠0 das eindeutige (g_yin G) mit (e g_y=y); definiere (xcirc y=xg_y,;xcirc0=0). Gruppenschluss liefert Assoziativität, und Linearität der (g_y) liefert die passende Distributivität. Das ist ein Fastkörper-Graphsatz. Eine weitere direkte Gruppenprüfung durchläuft alle zyklischen Untergruppen, testet ihren Normalstatus und ob ein zyklischer Quotient erzeugt wird: G ist nicht metazyklisch.

**Übernommen:** Zassenhaus' Klassifikation der endlichen Fastkörper (1935, [Originalfundstelle](https://doi.org/10.1007/BF02940723); nicht erneut im Originalbeweis geprüft) und die in der [Magma-Dokumentation](https://docs.magma-maths.org/v2.30-1/BasicRings/Nearfields/nearfield-code.html) nachlesbare Liste: genau ein außergewöhnlicher Fastkörper der Ordnung 7², reguläre Fastkörpergruppen metazyklisch. Die drei Fastkörper der Ordnung 49 sind der Körper F₄₉, der reguläre Dickson-Typ sowie der außergewöhnliche Typ; die Dokumentation zu [Nearfield Planes](https://docs.magma-maths.org/BasicRings/Nearfields/nearfield-planes.html) unterscheidet deren Ebenen. Der oben direkt erzeugte nichtmetazyklische Graphsatz repräsentiert also den außergewöhnlichen Typ. Der reguläre Dickson-Typ ist der André-Wechsel der drei Nichtquadrat-Normwerte 3,5,6 (oder die komplementäre, äquivalente Maske). Keine eigene Klassifikation der Fastkörper oder der 1.347 Ebenen.

### 2.3 Der neue Blick: nur einen tatsächlichen Nachbarspread festhalten

**Hergeleitet:** Sei S ein vorgegebener kompletter markierter Nachbarspread (A-Seite) und (mathcal A) seine p²−1 nichtnulligen Graphmatrizen. Die sichtbaren A-Werte müssen in (mathcal A) liegen. Wir lassen die zweite Spreizung vollständig frei. Einer Kante ((d,a)), (d∈D, a∈mathcal A), ordnen wir zwingend (b=ad) zu. Eine Lösung des notwendigen Problems ist eine Auswahl von mindestens (p^2-p-1) Kanten mit verschiedenen D- und A-Werten, paarweise nichtsingulären B-Differenzen und DD für sämtlichen Dreier. Das erfordert *nicht*, dass die B-Werte zu einer vollen zweiten Spreizung ergänzt werden können. Daher ist das Problem eine echte Entspannung der verlangten MDS-Lage. Ein negativer Test schließt S als einzelnen Nachbarn aus.

**Hergeleitet, symmetrischer Übertrag:** Für den anderen Nachbarn als festgehaltene A-Seite vertausche A,B und D,D⁻¹. Da D²=μI, kann man anschließend die zweite Familie mit μ skalieren: (A'=B, B'=μA, D'=D). Paar-Komplementarität bleibt erhalten. DD beschreibt die Nichtkonkurrenz der drei Gleichungen (y+xD_i=uB_i); Vertauschen von x,y und die entsprechende Skalierung ist eine invertierbare Transformation des Systems. Also gilt die gleiche notwendige DD-Bedingung. Es wird keine formale Inversion der DD-Formel vorausgesetzt. Damit darf jeder einzeln geprüfte Spread auf beiden Seiten ausgeschlossen werden.

**Hergeleitet:** Für jedes Paar bereits gewählter Kanten i,j setze

```
F=(B_j−B_i)(D_j−D_i)⁻¹,   E=B_i−F D_i.
```

DD für einen weiteren Index k ist gleich

```
det(B_k−E−F D_k) ≠ 0
⇔ det(A_k−(F+E D_k⁻¹)) ≠ 0 .                 (DD-A)
```

Der zweite Schritt multipliziert rechts mit D_k⁻¹, also einem invertierbaren Faktor. Genau dies ist der entscheidende Rechengewinn. Für jede Zielmatrix T∈M₂(F_p) speichere einmal

```
Bad(T)={a∈𝒜 : det(a−T)=0}.
```

Bei einer schon gewählten Kante i muss (A_k) außerdem verschieden von A_i und außerhalb (Bad(B_iD_k^{-1})) sein. Diese Tests sind exakt die Paarbedingung für B, weil (B_k=A_k D_k). Verschiedene Mitglieder der gegebenen Spreizung haben automatisch invertierbare A-Differenzen. Für verschiedene D gilt dies ebenfalls, da D²=μI: stimmen zwei auf einem Nichtnullvektor v überein, stimmen sie auch auf Dv überein, und v,Dv bilden wegen Irreduzibilität eine Basis.

**Hergeleitet (allgemeine Kontrolle):** Für den vollständigen Graphsatz einschließlich 0 hat Bad(T) genau eine Komponente, falls (T) der Spreizung angehört. Andernfalls genau p+1: für jede der p+1 projektiven Zeilenrichtungen u gibt es genau eine Komponente a mit u a=u T, und zwei verschiedene Richtungen könnten nur dann dasselbe a liefern, wenn a=T. (Bei der Nichtnullversion wird die 0 gegebenenfalls weggelassen.) Diese Zählung ist von der Spreizungsart unabhängig. Also ist ein lokaler Bad-Preis allein kein Charakteristikum von Regularität. `independent.py` bestätigt über alle 2.401 T: 49 Nachbarschaften der Größe 1, 2.352 der Größe 8 im vollständigen André-Graphsatz.

Damit ist ein effizienter, feldgrößenunabhängig formulierter Einzelnachbartest hergeleitet. Numerisch wird hier nur p=7 (und beim alten Doppelträgerpreis p=5) entschieden.

## 3. Teilfrage 3: vollständige Markierungs- und DD-Rechnungen für p=7

### 3.1 Vollständigkeit des Baums

**Hergeleitet:** Es genügt eine 41-Auswahl aus der vollständigen D-Klasse mit 42 Matrizen, weil dd mit 42 durch Weglassen einer Kante eine solche implizieren würde. Für jede D-Richtung wird eine gemeinsame Domäne zulässiger A-Matrizen gehalten. Wähle D mit kleinster nichtleerer Domäne; verzweige über jedes zulässige A und, wenn noch genügend D-Domänen vorhanden sind, über die Auslassung dieses D. Setze B=A D, streiche in jeder anderen Domäne die Paarverbote und für jedes Paar aus neuer und früherer Kante die exakten Verbote (DD-A). Ein Knoten mit zu wenigen nichtleeren Domänen kann die Zielgröße nicht mehr erreichen. Alle früheren Dreier bleiben erfüllt; jede neue Kante wird gemeinsam mit sämtlichen früheren Paaren geprüft. Vollständigkeit folgt induktiv, weil eine wahre Fortsetzung in mindestens einem der beiden Typen von Zweig liegen muss und wegen der notwendigen Verbote nicht entfernt wird.

**Hergeleitet:** Nur für Zielgröße 41 gilt die folgende Symmetrie vollständig: Fixiere die erste Matrix d₀∈D. In einer 41-Auswahl ist wenigstens eines aus ({d₀,-d₀}) vertreten. Falls nur (-d₀), ändere gleichzeitig D und B in ihr Negatives. Hall-H, Paarbedingungen und DD bleiben erhalten; A bleibt unverändert. Damit kann d₀ als enthalten angenommen werden. Für jedes mögliche A₀ am Index d₀ normiere durch gemeinsame Linksmultiplikation A₀⁻¹ beide Familien auf erstes A=I. Diese Operation verändert die rechte D-Klasse nicht. Anschließend darf simultan konjugiert werden mit einem projektiven Element g, das d₀ auf d₀ oder −d₀ bringt; im zweiten Fall folgt die eben genannte Skalierung. Bei p=7 sind dies 2(p+1)=16 Elemente, direkt geprüft. Der resultierende normalisierte A-Graphsatz kann für die feste Anfangskante ein für alle Mal abgelegt werden. Eine vollständige D-Auswahl ohne d₀ und −d₀ hätte höchstens 40 Elemente und braucht nicht mitgerechnet zu werden.

### 3.2 Markierungen der tatsächlichen André- bzw. Fastkörperebenen

**Hergeleitet:** Die Markierung besteht aus zwei **geordneten** verschiedenen Komponenten einer vollen Spreizung. Wir bilden zunächst jede André-Spreizung aus den 64 möglichen Normmasken. Die ursprüngliche gemeinsame Linienvereinigung (U) besteht aus beiden 48er Normalisatoren sowie 0 und ∞. Verwendet werden ausschließlich explizite Permutationen dieser Vereinigung: linke/rechte Feldmultiplikation, linke/rechte Frobeniuskomponente, Vertauschung der ursprünglichen Achsen (Inversion des Graphes). Diese sind wirkliche lineare Transformationen des vierdimensionalen Raums. Für jede Transformation und jeden Normschalter prüft das Programm, dass die Bildmenge wiederum genau eine der 64 tatsächlichen Spreizungen ist. Danach bildet es Bahnen der Tripel (Normmaske, erster markierter Raum, zweiter markierter Raum). Eine kleinere als die volle Automorphismengruppe ist sicher: sie erzeugt höchstens zusätzliche Vertreter, keine fehlenden.

Bei einem Repräsentanten werden die beiden geordneten markierten Räume als Koordinatenachsen gewählt. Alle übrigen 48 Graphmatrizen werden durch eine tatsächliche 4×4-Basisumrechnung erzeugt. Eine andere Basis an denselben Achsen führt genau zu Links-/Rechtsmultiplikation der Graphen; durch gleichzeitige Koordinatenänderung von A,B und Konjugation von D bleibt das notwendige Problem dasselbe. Die anschließende Normierung bei d₀ gemäß §3.1 wird für **alle 48** ersten A-Werte durchgeführt und durch exakte Mengenvergleiche dedupliziert. Keine Klassifikation nichtisomorpher Ebenen wird damit behauptet.

Für den außergewöhnlichen Fastkörper verwende seine konkrete Gruppe G aus §2.2. Linke und rechte Multiplikationen mit G und Vertauschung der zwei ursprünglichen Achsen sind wiederum wirkliche Graphpermutationen. Die direkte Paaraufzählung umfasst alle 50·49 geordneten Marken, nicht nur den üblichen Fastkörperrahmen.

**Nachgerechnet:** 156.800 markierte André-Einstellungen (64·50·49), daraus 370 Vertreter und 17.760 Normierungszertifikate (370·48). Insgesamt 10.900 verschiedene normalisierte A-Graphmengen in diesem großen Register; nicht sämtliche davon werden geprüft. Die tatsächlich im Einzelnachbartest ausgewählten Typen haben folgende Bilanz:

| Typ | markierte Vertreter | normierte Fälle | DD-Knoten | CAP | positive 41-Auswahl |
|---|---:|---:|---:|---:|---:|
| desarguessch (Normmaske 0) | 18 | 1 | 65.862 | 0 | 0 |
| Hall (Normmaske 1) | 79 | 260 | 18.312.391 | 0 | 0 |
| regulärer Dickson-Fastkörper (Maske 11, äquivalent 52) | 14 | 445 | 30.085.783 | 0 | 0 |
| außergewöhnlicher Fastkörper | 10 | 342 | 22.940.864 | 0 | 0 |
| Summe | | 1.048 | 71.404.900 | 0 | 0 |

Der letzte Typ hat 2.450 Ausgangsmarkierungen und 480 Einzel-Normierungszertifikate. Die Suche erhält das tatsächliche A-Register, die B-Spreizung wird nirgends vorgegeben. Die maximale erreichte Tiefe liegt bei fünf oder sechs je nach Typ. Aufzählung aller übrigen Varianten von André mit beliebiger Markierung findet **nicht** statt; ihre 10.194 weiteren normalisierten Fälle (10.900−1−260−445) werden hier nicht als negativ gezählt.

**Nachgerechnet:** Als erster Kontrolllauf wurden bereits alle acht Vertreter der ursprünglichen André-Achsen bei p=7 unabhängig im Einzelbaum `single.cpp` durchlaufen. Die Normalmasken sind 0,1,3,5,7,11,12,13 (Bit j−1 entspricht Norm j). Normrotation und Komplement liefern sämtliche 64. 2.594.488 Suchknoten, keine CAP, keine positive Auswahl; sowohl die Maske mit zwei Wechseln als auch die Fastkörpermaske ausdrücklich darunter. Dieser Lauf benutzt noch die getrennte Behandlung beider Möglichkeiten (d₀ ausgewählt oder d₀ ausgelassen) und echte linke Multiplikatoren, statt der Vorzeichenvereinfachung in §3.1.

### 3.3 Voller Test bei mindestens einer ursprünglichen André-Achse

**Hergeleitet:** Bei jeder Normmaske sind 0,∞ vorhanden. Unter der wirklichen Gruppe der Linienvereinigung bilden die Paare mit wenigstens einer ursprünglichen Achse genau drei Bahnarten: (0, endliche Graphlinie), (0,∞), (endliche Graphlinie,0), wobei Vertauschung der ursprünglichen Achsen äquivalente Rollen normalisiert. Das wird durch vollständige BFS über die 8.738 komplementären geordneten Linienpaare der Vereinigung U unabhängig ausgezählt. Von den insgesamt 21 Markarten sind genau Nr. 0,1,2 die gesuchten.

Anstatt nach Wahl des markierten Paares eine Normmaske vorzeitig festzulegen, konstruiere sämtliche wirklichen André-Sätze, die beide Achsen sowie den ersten gewählten Graphen A₀ enthalten. Normiere das **ganze Bündel** dieser Graphsätze gemeinsam wie in §3.1. Das Bündel ist ein endlicher Satz von tatsächlichen Graphsätzen, kein neuer Spread. Für jeden A-Kandidaten ist bekannt, in welchen Bündelmitgliedern er liegt. Der Baum hält zusätzlich eine Bitmenge P zulässiger Bündelmitglieder: nach Wahl von A wird P mit dessen Mitgliedermenge geschnitten. Alle D-Domänen werden mit der Vereinigung der noch möglichen Bündelmitglieder geschnitten; ein einzelnes Bündelmitglied wird entfernt, sobald es in weniger als der noch notwendigen Zahl von D-Domänen überhaupt einen Vertreter besitzt. Eine wahre Lösung lebt in *einem und demselben* Mitglied und kann dabei nicht gelöscht werden. Insbesondere wird nicht je D oder je DD-Dreier eine andere Normmaske erlaubt. Paarverbote und DD-A gelten wie zuvor.

**Nachgerechnet:** Aus den 21 Linienpaararten entstehen insgesamt 1.744 Anfangswertmodelle und 1.314 normierte gemeinsame Familien. Für die drei Arten 0,1,2 sind es 272 wirkliche Anfangswertzuordnungen und 99 verschiedene normierte Familien (49,1,49). Ausschließlich diese 99 werden vollständig im gemeinsamen Baum `familysearch.cpp` durchlaufen:

| Ziel | gemeinsam normierte Familien | Knoten | maximale erreichte Tiefe | CAP | positive |
|---|---:|---:|---:|---:|---:|
| 41 geerbte Label | 99 | 55.399.209 | 5 | 0 | 0 |

Die 27 letzten Familien wurden in einer zweiten Teilrechnung wiederholt; sämtliche Entscheidungszeilen waren bytegleich. Somit ist **jede** der acht André-Ebenen der Ordnung 49 als Einzelnachbar ausgeschlossen, sobald wenigstens eine ursprüngliche André-Achse unter den beiden ausgezeichneten Achsen ist. Das ist eine Bedingung an die konkrete Realisierung des Spreads: wenn ein isomorphes Modell mit dieser Achsenlage existiert, fällt es ebenfalls. Über die restlichen 1.215 gemeinsamen Familien (beide ausgezeichneten Achsen außerhalb der ursprünglichen beiden) wird kein Ausschluss behauptet.

**Nachgerechnet (Zwischenkontrolle):** Der frühere geplante Doppelnachbartest ist als `canonical_full.cpp` ebenfalls durchgeführt. Halte auf erster Seite die Vereinigung (K^*cup K^*	au) fest und markiere den zweiten André-Spread beliebig. Links- bzw. Rechtsrahmen des zweiten können modulo Multiplikation mit dem ersten Normalisator gewählt werden (je 21 Nebenklassen; zusätzlich alle Skalare), da die erste tatsächliche André-Normmaske dadurch lediglich in eine andere Normmaske derselben vollständigen Familie übergeht. Über 1.270.080 Einstellungen bleiben 164.748 bei bloßer D-Deckung, nur sechs nach den separaten A/D- und B/D-Matching-Obergrenzen. Nach Einsetzen aller 64 tatsächlichen ersten Normschalter verbleiben zwölf positive Matchingmodelle; alle fallen mit DD in zusammen 276 Knoten, keine CAP. Das ist durch den neueren Einzelnachbartest überholt, aber eine unabhängige Kontrolle am nicht-Hall-Fall.

### 3.4 Gegenproben und Reproduktion

**Nachgerechnet:** `markcheck.py` berechnet die Koordinaten der markierten Spreads unabhängig durch direkte Punktzerlegung (statt 4×4-Inversion): alle 370 André- und zehn außergewöhnlichen Markvertreter stimmen. Es prüft außerdem alle 272 wirklichen gemeinsamen Anfangsfamilien der drei betrachteten Markarten direkt als Mengen.

`independent.py` prüft die 17.760 + 480 Normierungszeugnisse durch direkte Matrixmultiplikation, inklusive aller Wirkungen auf d₀. 1.500 Vergleiche der Extrapolationsformel DD-A gegen den direkten 6×6-Blockrang: 1.248 positiv, 252 negativ, alle stimmen überein. Das Neunermodell aus §1.1 erfüllt alle 84 direkten Dreierbedingungen; außerdem wird ein tatsächlich paarweise zulässiges, DD-negatives Dreiermodell ausgegeben. Kein positiver notwendiger Test wird als Code ausgegeben. Bei `familycontrol.cpp` 160 kleine deterministische Teilmengenentscheidungen gegen vollständige direkte Enumeration mit 6×6-Rang: 146 positiv, 14 negativ, alle stimmen, einschließlich gemeinsamer Bündel-Mitgliedschaft.

Das ZIP enthält C++17-Quellen, Python 3 (Standardbibliothek), Referenzentscheidungen, POSIX-`run.sh`, Eingangsprüfsummen und die vollständige Registerbilanz der tatsächlich entschiedenen Teile. Die größeren Suchgänge liefen einzeln oder zu zweit vollständig mit den angegebenen Ausgaben, ohne dass CAP gestrichen wurden. Der vollständige zusammenhängende Wrapper verwendet dieselben Komponenten und vergleicht die Referenzen; er wurde nach Verpackung nicht zusätzlich ein weiteres Mal komplett ausgeführt. Erwartete gesamte Realzeit auf einer vergleichbaren Zwei-Kern-Maschine ungefähr 7–10 Minuten. Die getrennte Hall-/Dickson-/Zassenhaus-Rechnung benötigte jeweils ca. 1:52, 2:43 und 1:56 unter paralleler Last; der 99-Familienlauf ca. 5 Minuten CPU. Keine Repo-Änderung.

## 4. Einordnung in den bekannten Katalog der Ordnung 49

**Übernommen:** Mathon–Royle, *The translation planes of order 49*, DCC 5 (1995), 57–72, [DOI](https://doi.org/10.1007/BF01388504), im Verlagsabstract gelesen: 1.347 Translationsebenen. Charnes–Dempwolff, [Math. Comp. 67 (1998), 1207–1224](https://pages.cs.wisc.edu/~athula/dcc/charnesDempwolff.pdf), §§2 und 4, im Original gelesen: unabhängige Aufzählung, 973 bis Polarität, 1.347 bis Äquivalenz. Keine Wiederholung dieser Klassifikation.

**Übernommen:** Dover, *Computational Enumeration of André Planes*, JCMCC 120 (2024), [DOI und Volltext](https://doi.org/10.61091/jcmcc120-39), Tabelle 5: die nicht-Hall-, nichtdesarguesschen André-Typen in Mathon–Royles Reihenfolge sind

| Normwechsel laut Dover | Seriennummer | Hier |
|---|---:|---|
| {3,4} | 1344 | mindestens eine ursprüngliche markierte Achse fällt; sonst offen |
| {4,6} | 1343 | ebenso |
| {3,5} | 1345 | ebenso |
| {3,5,6} | 1339 | **jede Markierung fällt** (regulärer Fastkörper) |
| {1,3,5} | 1324 | mindestens eine ursprüngliche markierte Achse fällt; sonst offen |
| {1,3,6} | 1328 | ebenso |

Diese Seriennummern sind Literaturdaten, nicht durch eigene Isomorphieklassifikation ermittelt. Die beiden zusätzlich ausgeschlossenen klassischen Typen (regulär, Hall) und der außergewöhnliche Fastkörper werden mit ihren Namen angegeben; ihre Seriennummern habe ich hier nicht zuverlässig aus einer Primärtabelle identifiziert. Die vier ausgeschlossenen Ebenen sind paarweise verschieden. Also bleiben **1.343 Katalogtypen prinzipiell möglich** (nicht: tatsächlich realisierbar). Für fünf davon gilt bereits die oben beschriebene Markierungsrestriktion. Die übrigen 1.338 Typen wurden nicht durchgerechnet; zu ihnen zählen auch außerhalb des gewöhnlichen/verallgemeinerten monomialen André-Verfahrens liegende Ebenenfamilien. Keine nur aus Gruppengröße, Rang oder einer ähnlichen Bezeichnung erschlossene Zuordnung.

## Was sich ergibt

1. **Hergeleitet/nachgerechnet:** Bei p=7 müssen jetzt beide Nachbarn jedes sichtbaren spurfreien Baer-Paares außerhalb der vier einzeln ausgeschlossenen Ebenen-Typen liegen. Da die p+1 Baer-Klassen in (p+1)/2 disjunkte spurfreie Paare zerfallen und höchstens 2−h dieser Paare durch verborgene Baer-Komponenten zerstört werden, braucht ein hypothetischer ursprünglicher Hall-Quotient bei jeder betrachteten N_XY-Familie mindestens (4+2h) verschiedene solche Nachbarquotienten. Jeder hat mit jedem regulären Spread höchstens 36 gemeinsame Linien. Das ist wesentlich schärfer als die bisherige Forderung nach mindestens (2+h) nicht-Hall-/nichtregulären Nachbarn.

2. **Hergeleitet:** Das Einzelnachbarprinzip trennt die eigentliche schwere Rechnung von der zweiten unbekannten Spreizung. Es lässt sich auf bekannte katalogisierte Spreizungen anwenden, ohne sie zu klassifizieren oder auf Isomorphie neu zu testen. Eine Vervollständigung von B ist dabei nicht einmal nötig. Die übrigen 1.215 André-Markfamilien bzw. ein gezieltes Register anderer publizierter markierter Spreizungen sind natürliche Eingänge für den nächsten Test; ein vollständiger Durchlauf aller 1.347 Ebenen ist hier nicht erfolgt.

3. **Vermutet (kein Eingang):** Die hohe, bereits nach fünf oder sechs gewählten Kanten wirksame DD-Vernichtung könnte sich als allgemeiner geometrischer Deckungssatz für die extrapolierten Zielmatrizen (F+ED_k^{-1}) formulieren lassen. Die Bad-Identität und die lokale Regulus-Gegenprobe zeigen beide Leitplanken: Nicht die bloße Zahl der p+1 verbotenen Komponenten je Ziel genügt, sondern deren für *viele* k gemeinsam erzwungene Überlappungsstruktur. Ein solcher Satz wäre statt der großen Katalogrechnung ein Weg zum vollen Hall-Ausschluss. Er ist hier nicht hergeleitet. Typ hh bleibt außerhalb des Auftrags.
