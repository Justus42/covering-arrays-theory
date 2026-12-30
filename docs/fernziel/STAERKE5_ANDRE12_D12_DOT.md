Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 · André {1,2}, Ordnung 49 · Gemischte Doppelprojektion und gemeinsame Translationsparameter

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 30.12.2026. Nur gelesen; kein Eingriff ins Repo, keine Lean-Formalisierung. Lesestand main `8a556f532b47f2b68a363c1106a05b90d2289063` (Merge #884; Nachtrag 371). Eingang: [STAERKE5_ANDRE12_GEOMETRIE_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/8a556f532b47f2b68a363c1106a05b90d2289063/docs/fernziel/STAERKE5_ANDRE12_GEOMETRIE_DOT.md), insbesondere §2, (B), Satz A/D/L, (RH) und KAH; ferner [Nachtrag 365](https://github.com/Justus42/covering-arrays-theory/blob/8a556f532b47f2b68a363c1106a05b90d2289063/docs/fernziel/STAERKE5_ANDRE12_LISTEN_DOT.md), AS11, P7, Nr. 439. Nur der André-Typ {1,2}, h_I=0. H = hergeleitet, N = exakt nachgerechnet, Ü = übernommen, V = vermutet.

## Ergebnis zuerst

**Eine allgemeine RH- oder KAH-Schranke für beliebige zwei Kappen gelingt nicht.** Es gibt aber einen wesentlich präziseren geometrischen Zugang: Die gemischten Projektionen sind paarweise gekoppelte Spreizungsindizes; die relative Lage der beiden Kappen hängt an einem einzigen zweidimensionalen Translationsparameter. Für die zwei gemischten Diagonalverbinder eines 2+2-Vierers gilt eine projektive Involution. Sie liefert eine uniforme Kollisionsschranke; die **tatsächliche** gemeinsame Unterstützung von RH/KAH ist eine stärkere Bedingung, die sich als Schnitt von affinen Translationslisten ausdrücken lässt.

| Ergebnis | Belegart | Geltungsbereich / Grenze |
|---|---|---|
| **Satz M1/M2:** gemischte Schnittstellen auf einer gewöhnlichen Kosette entsprechen gleichen Indizes der beiden gekoppelten Spreizungen; exakte Differenzmengen- und Energieidentität in jeder Translationsfaser. | H/N | Beliebige feste Kappenformen, beliebige relative Offsets. |
| **Satz M3:** die beiden gemischten Diagonalrichtungen eines 2+2-Vierers erfüllen z₁z₂=st in einem gemeinsamen projektiven Chart; gleichzeitige gewöhnliche Richtungen sind ein F₇-Rangschnitt der Dimension 0,1,2. | H/N | Ohne Körperstruktur der gesamten ursprünglichen OA; innerhalb des hier gegebenen André-Modells. |
| **Uniforme Energiegrenzen** (7,7): Σ_J E₁₂,₁₂≥158, gesamte gemischte Energie ≥486; (6,8): ≥151 bzw. ≥472. Zu jedem festgelegten gewöhnlichen Richtungspaar höchstens 0,6 oder 48 Translationswerte je 2+2-Vierer. | H/N | Alle dreierschnittfreien Baer-Blöcke dieses Typs. Grenzen allein erzwingen keine RH-Sperrmenge. |
| **Satz DF:** |A−B|≤46 für |A|=6, |B|=8 in F₇²; bei zwei 7-Mengen Flächenzerlegung nur mit einer kollinearen Menge und transversaler Gegenmenge, sonst höchstens 47. | H/N | Allgemeine additive Kleingeometrie; folglich in *jeder intern klaren gewöhnlichen Translationsfaser* mindestens 3 bzw. mindestens 2 gemischt freie Shifts, außer dem 7×7-Zerlegungsfall. |
| **Satz T/Dual:** Exakte zulässige Translationsmenge als Komplement von Richtungsstreifen; Momentenschranke und Zwei-Koordinaten-Reduktion. Lokale RH-/KAH-Listen teilen sich denselben Translationsparameter und können nicht unabhängig gewählt werden. | H/N | Feste innere Kappenformen; funktioniert auch bei fest gewählten gewöhnlichen Ankern und unvollständiger zweiter Kappe. |
| **Neue kleine vollständige Klassen:** (7,7), Markierung H=(1,3), erste Kappe fest, sechs relative Offsets der zweiten Kappe fest, letzter frei: 45 zulässige Baer-Blöcke, sämtlich ausgeschieden. Analog (6,8), H=(1,6), sieben relative Offsets fest, letzter frei: 73, sämtlich ausgeschieden. | N/H | Alle relativen Translationen und jeder letzte Offset in diesen beiden Klassen; maximal **ein** weiterer gewöhnlicher Anker, dann RH leer. Alle tatsächlich zulässigen Kappen haben Ebenenschnitte (4,4) bzw. (4,4)/(4,5). |
| Alte Teilbäume: alle 29 BAH-Überlebenspfade und **alle** ihre relativen Translationen, festgehaltene gewöhnliche Anker: 51 dreierschnittfreie Lagen, alle schon am *gemeinsamen* Anker-Hall-Fixpunkt leer, ohne KAH-Erweiterung. | N/H | Genau diese alten Präfixe; auch unabhängig nachgerechnet. 432 alte Teilpräfixe mit verstärktem BAH bis n=15 vollständig geprüft. |
| Gegenproben: identische E₁₂,₁₂ von 662 und identische Zahl 491 der exklusiven gemischten Sperroffsets, aber bei *derselben inneren Kappenform* anderes AH-Ergebnis. Beide Kappen können sogar nichteben sein und auf einer gewöhnlichen Geraden kollineare, komplementäre Trefferlisten ergeben. | N | Kein Gegenbeispiel zur Bogenform-Vermutung; Widerlegung der entsprechenden reinen Energie-/Nichtebenheits-Schlüsse. |

Die 118 neuen Blocklagen sind genau die beiden unten spezifizierten kleinen Klassen. Sie sind keine Vollaufzählung aller (7,7)- oder (6,8)-Kappen. Die geforderte uniforme RH/KAH-Aussage **über beide ganzen Klassen** bleibt offen. Der wichtigste nächste Hebel ist nicht ein größerer Kappenregisterlauf, sondern §5: die **gemeinsame** Translationsliste und die gemeinsame AH-Propagation auch auf den bereits gewählten Baerlinien.

## 1. Gleichzeitiges Spreizungsbild und eine exakte Mischidentität

[Ü] Schreibe F=F₄₉, p=7; die beiden Normfamilien C₁,C₂ sind die Richtungen m mit N(m)=1 bzw. 2. In physischer Koordinate x ist ihre Gleichung y=m x^p+c; in u=x^p sind **beide** Familien gerade gewöhnliche F-Linien y=mu+c. Gewöhnliche Richtungen d≠∞ haben in u,y die Gleichung y=d u^p+c (hier d außerhalb C₁∪C₂), die vertikale Richtung u=konstant bleibt vertikal. Die 34 gewöhnlichen Richtungen J sind alle sichtbar, bei h_I=0 bleiben 14 Baerrichtungen sichtbar. Für eine Richtung d sei π_d der F₇-lineare Offset, Kern L_d. Alle verschiedenen Kerne sind komplementäre zweidimensionale F₇-Unterräume des physischen Punktraums.

A_i: y=m_i u+a_i, i=1,…,r; B_j: y=n_j u+b_j, j=1,…,s. Je Einzelkappe dreierschnittfrei. Die Translation t=(w,v) in u,y verschiebt B_j um

    δ_j(t) = v−n_j w = π_{n_j}(t).
    P_ij(t) = (u_ij(t),m_i u_ij(t)+a_i),
    u_ij(t) = (b_j−a_i+δ_j(t))/(m_i−n_j).                 (1)

Dabei müssen w und die physische x-Translation auseinandergehalten werden (w ist deren Frobeniusbild). Zwei unterschiedliche B-δ-Koordinaten bestimmen t eindeutig. Ebenso ist (δ_j,δ_l) gleichverteilt auf F² für verschiedene j,l.

[H] **Satz M1 (gekoppelte Spreizungen).** In den beiden Charts aus §2 des Geometrieberichts erhält man E_P¹,E_P², beide abhängig von demselben physischen P. Die beiden Chartkoordinatenpaare (U₁,V₁),(U₂,V₂) sind über eine feste invertierbare F-lineare 2×2-Umrechnung miteinander verbunden; die K_{m_i} und K'_{n_j} liegen in ihren eigenen Charts. Auf einer gewöhnlichen Kosette ℓ bilden die E_P^a (P∈ℓ) nach Satz (B) zusammen mit der Achsengeraden jeweils eine Spreizung; die beiden Spreizungen sind **durch den gemeinsamen Index P** gepaart. Ein ausgewählter Kappenpunkt K_i liegt auf genau einem Mitglied E^1_Q (Q=A_i∩ℓ); ein K'_j entsprechend auf E^2_{Q'} (Q'=(B_j+t)∩ℓ).

Deshalb gilt

    P_ij(t) ∈ ℓ     genau dann, wenn Q=Q′.                  (2)

Bei dreierschnittfreiem kombiniertem Block enthält jedes Normpaar am gemeinsamen Index höchstens je einen Kappenpunkt. Die Anzahl gemischter Doppelpunkte auf ℓ ist genau die Schnittmenge der beiden Listen von Spreizungsindizes. Insbesondere darf man keine voneinander unabhängigen Permutationen dieser beiden Listen vornehmen. Bei beliebigem t zählen wir zunächst mit Paarlabels, auch wenn mehrere Labels denselben physischen Punkt treffen; das vermeidet stillschweigende Dreierschnittannahmen in Momentenidentitäten.

[H] **Satz M2 (Translationsfaser und additive Kreuzenergie).** Fixiere eine gewöhnliche Kosette ℓ und eine Faser π_ℓ(t)=δ. Wähle einen Repräsentanten t₀. Der Rest (z=t-t₀) liegt in L_ℓ und verschiebt jeden Treffer der zweiten Familie auf ℓ um denselben Punkt z (in einer affinen F₇²-Koordinate von ℓ). Haben beide Einzelkappen auf ℓ getrennte Treffer, seien U,V⊂F₇² ihre Mengen bei t₀. Diese Eigenschaft ist entlang derselben Translationsfaser konstant. Dann

    m12(ℓ,t₀+z) = |U∩(V+z)|,
    Σ_{z∈L_ℓ} m12 = rs,
    {z : m12>0} = U−V,
    2 Σ_z C(m12(ℓ,t₀+z),2) = Σ_{d≠0} r_U(d) r_V(d),      (3)
    r_U(d)=|{(u,u′)∈U²:u−u′=d}|.

Beweis: (2) liefert die eindeutigen Indexlisten; bei Multiplizitäten gilt dieselbe Formel als Kreuzkorrelation gewichteter Listen. Für (3) zählt man zwei verschiedene Paare mit u−v=u′−v′, also u−u′=v−v′≠0. Genau q−|U−V| Shifts lassen ℓ frei von D₁₂. Wenn ℓ intern schon D₁₁ oder D₂₂ trifft, ist sie ohnehin gesperrt. Die additive Formel gilt auf *jeder* solchen Faser; sie ist stärker als eine alleinige Kollisionssumme über alle gewöhnlichen Richtungen.

### 1.1 Direkte RH- und KAH-Interpretation (gemeinsame Lage, nicht bloß Energie)

[H] Für eine konkrete freie Stelle P auf einem festen Anker g und eine noch offene Richtung d sei ℓ(d,P) die Parallelgerade durch P. Setze

    S_{ℓ,j} = {π_{n_j}(A_i∩ℓ)−b_j : i=1,…,r}.
    Z12(ℓ) = ⋃_j {t : δ_j(t)∈S_{ℓ,j}}.                    (4)

Der Kandidat ℓ trifft D₁₂ genau für t∈Z12(ℓ). Für jeden fest bezeichneten Zeugen (i,j) ist dies **ein affiner Translationsstreifen**. Zwei konkrete Zeugen mit verschiedenen B-Indizes bestimmen den gemeinsamen t eindeutig; bei gleichem Index müssen ihre benötigten δ gleich sein, sonst gibt es keinen gemeinsamen t. Diese Regel gilt auch für zwei verschiedene freie Ankerpunkte oder für zwei verschiedene gewöhnliche Richtungen. Die B-Kosettenoffsets selbst sind b_j+δ_j(t); ein KAH-Schlüssel in zwei verschiedenen fest geformten, noch fehlenden B-Richtungen würde ebenfalls einen eindeutigen t festlegen. Festgehaltene gewöhnliche Anker und andere fehlende Baerlinien sind mit ihren tatsächlichen Offsets zu behandeln, nicht unabhängig umnormiert.

Sei U_g die freie Punktmenge bei einem zulässigen t und J_o die Menge offener Richtungen, L=|J_o|. Für T⊆U_g ist jede Richtung d bereits auf den durch D₁₁,D₂₂ oder Ankerdoppelstellen gesperrten Punkten blockiert. Sei R_d(T,t) der Rest von T nach diesen Sperren. Die exakte RH-Fehlerbedingung ist

    #{d ∈ J_o : alle P∈R_d(T,t) erfüllen t∈Z12(ℓ(d,P))}
                  ≥ L−|T|+3.                             (RH12)

Ist R_d leer, zählt die Richtung automatisch. Das ist (RH) aus dem Geometriebericht, nach Doppelstellentypen aufgeteilt: höchstens |T|−3 Richtungen haben überhaupt eine erlaubte Kante nach T. Für die direkte Rechnung kann man (4) als 2401-Bit-Masken schreiben und sämtliche Kreuzungen von Translationstreifen im **selben** Parameterraum führen. Nach notwendiger Listenpropagation darf das verbleibende R_d nochmals schrumpfen. Für KAH ist der Schnitt der lokalen Schlüssel jeweils auf diesem selben Parameter (und auf physischen fehlenden Baer-Offsets) vorzunehmen.

[N] `raymask.py` vergleicht (4) unabhängig mit den tatsächlichen D₁₂-Intersektionen **für alle 2401 Translationen und alle 1666 gewöhnlichen Kosetten**, je an einer (7,7)- und einer (6,8)-Form. Die vollständigen Masken sind identisch. Zusätzlich (3) auf 31.238 bzw. 29.997 intern klaren Translationsfasern mit tatsächlichen Punktlisten und unabhängig berechneter Differenzenergie. Kleinste Anzahl gemischt freier Shifts in diesen Fasern: jeweils 7. Das ist ein Befund über diese Formen, keine allgemeine Siebener-Schranke.

## 2. Uniforme Kollisionsidentitäten und geometrischer Viererpreis

[H] Sei e_d(t) die Kollisionsenergie der **labels** von Paaren Doppelpunkte in gewöhnlicher Richtung d. Paare mit gemeinsamem Linienindex können nur bei physischer Gleichheit kollidieren, da alle gewählten Linien in den abgeleiteten Familien liegen. Bei zulässigem t gibt es daher keine derartigen Kollisionen. Trenne innerhalb D₁₁ und D₂₂ gemäß Satz D ab. Definiere

    E×_d(t) = E_{11,22}+E_{11,12}+E_{22,12}+E_{12,12}

für die restlichen Kollisionspaare ohne gemeinsamen Linienindex. Die drei ersten Summanden zählen verschiedene Typen jeweils einmal, E_{12,12} zählt ungeordnete Paare von D₁₂-Labels. Für beliebiges t werden gemeinsame Indizes auch bei Mehrfachschnitt ausgeschlossen. Jeder gemischte Vierer (nicht alle Normen gleich) besitzt drei Paarungen.

Bei einem 2+2-Vierer mit Paarung 12/12 und verschiedenen i,k und j,l ist t↦P_ij(t)−P_kl(t) eine affine Bijektion F²→F²: (δ_j,δ_l) sind unabhängige Koordinaten und die Richtungen m_i,m_k sind komplementär. Für eine gewöhnliche Offsetgleichheit ergeben sich genau q t. Beim Paar D₁₁/D₂₂ ist das unmittelbar dieselbe Bijektion. Bei einem 3+1-Vierer und Paarung 11/12 ist der variable Punkt auf der fest gewählten A_i eine affine Bijektion in δ_j, und seine gewöhnliche Offsetprojektion ebenfalls. Also genau q t. Den Typ 22/12 erhält man durch Translate um −t. Somit für jedes gewöhnliche d:

    Σ_t E×_d(t) = 3q [ C(r,2)C(s,2)+C(r,3)s+rC(s,3) ],
    Σ_t E_{12,12;d}(t) = 2q C(r,2)C(s,2).                 (5)

Das sind **unkonditionierte** Identitäten. Bei zulässigem t sind sie genau die so bezeichneten Kollisionsenergien; vor der Konditionierung müssen die gemeinsamen Linienindizes tatsächlich abgezogen werden. Das Prädikat "t ist zulässig" ist mit (5) korreliert. Einen unkonditionierten Mittelwert als obere Schranke für jeden gültigen Shift auszugeben wäre falsch.

[N] Je alle 2401 Shifts der neun fixierten Baerformen und alle 34 gewöhnlichen Richtungen: für (7,7) pro Richtung Σ E×=136857, Σ E₁₂,₁₂=43218; für (6,8) 134652 bzw. 41160. Die tatsächlich zulässigen Shifts haben in diesen neun Formen Σ_J E× in den Bereichen 2025…2075 bzw. 1988…2044; die unkonditionierten Mittel über J sind dagegen 1938 bzw. 1906 38/49 (34·2748/49). Das zeigt insbesondere den Selektionseffekt.

### 2.1 Satz M3: die projektive Involution des 2+2-Vierers

[H] Wähle zwei A-Richtungen als Koordinatenbasis a=(1,m), b=(1,k) in F² (m≠k). Die beiden B-Richtungen besitzen in diesem Chart Steigungen s,t∈F*, s≠t (in diesem Absatz ist t **eine Steigung**, nicht der Translationsvektor). Setze den Schnitt der A-Linien zum Ursprung; der Schnitt der B-Linien habe Chartkoordinaten (X,Y). Die vier gemischten Schnittpunkte liegen auf den beiden Koordinatenachsen, ablesbar aus y=Y+s(x−X), y=Y+t(x−X).

Die beiden Verbinder der disjunkten gemischten Paare haben bis auf gemeinsame Vorzeichen **tatsächliche** Differenzvektoren

    v₁ = ((Y−sX)/s, Y−tX),
    v₂ = ((Y−tX)/t, Y−sX).

Also in projektiver Steigung z des Charts:

    z₁ z₂ = s t,       v₂ = M v₁,       M(x,y)=(y/t,sx).   (6)

Bei zulässigem Vierer sind z₁,z₂ weder 0,∞ noch s,t; genau diese vier Chartwerte sind die 4 verbotenen Richtungen der Schnittpunktdifferenz (X,Y). Der Übergang (X,Y)→v₁ ist invertierbar. Der Chart ist eine reguläre F-lineare Koordinatenumrechnung, während die Frage, ob eine Verbindungsrichtung "gewöhnlich" ist, im ursprünglichen u,y durch die Norm der Steigung zu entscheiden ist. Sie ist unabhängig von der F-Skalierung des Vektors. Bezeichne mit S die Bildmenge der zwölf übrigen abgeleiteten Richtungen in diesem Chart. Beide gemischten Verbinder sind nichtgewöhnlich möglich **genau dann**, wenn S∩ι(S)≠∅ mit ι(z)=st/z. Andernfalls wenigstens einer gewöhnlich für jeden zulässigen Vierer, unabhängig von allen Offsets. Umgekehrt ist jeder erlaubte z₁ durch eine Lage des Vierers realisierbar. Das ist ein geometrisches, nicht statistisches Kriterium für den Mindestpreis von Doppelprojektionen.

[N] Unabhängige vollständige lokale Rechnungen:
- `quartet.py`: alle 1680 gemischten Richtungsquartette (448+784+448), jeweils 46 zulässige vierte Offsets, nach Translation und gemeinsamer F-Skalierung der ersten drei Offsets. Diese Normalisierung bewahrt genau die Normtypen der Verbinder. 77.280 Viererlagen, kein Kappenregister. 
- `involution.py`: für die 784 2+2-Richtungsquartette ist S∩ι(S) in 288 Fällen leer; sonst Größen 2 (72), 4 (248), 6 (160), 12 (16). Die 288 leeren Schnittlagen sind unabhängig durch (6) ohne Offsetaufzählung bestätigt.

Summiere pro realem Paar von Richtungsmasken die kleinsten Preise der einzelnen Quartette. Das liefert (unabhängig von gleichzeitiger Realisierbarkeit der Minima) die uniforme Tafel:

| Verteilung | Richtungsmasken | Σ_J E₁₂,₁₂ mindestens | maximal möglicher lokaler Oberwert | Σ_J E× mindestens | maximal möglicher lokaler Oberwert |
|---|---:|---:|---:|---:|---:|
| (7,7) |64|158|882|486|2793|
| (6,8) |28|151|840|472|2748|

Die oberen Werte sind die trivialen Paarzahlen. Die unteren Werte wirken nicht in der Richtung einer garantierten hohen Sättigung: Kollisionen *verkleinern* bei gleicher Zahl Doppelpunkte die Zahl verschiedener verbotener Offsets. Zusammen mit Satz D liefern sie also eher eine Untergrenze der Projektionsluft. Eine Gleichsetzung von viel Energie und wenigen erlaubten Offsets ist nicht zulässig.

[H/N] Noch genauer für **zwei gewöhnliche Richtungen d,e**: in ursprünglichen (u,y)-Koordinaten ist M aus (6) eine invertierbare F-lineare Matrix. Zwei gemischte Verbinder können gleichzeitig die gewöhnlichen Richtungen d,e besitzen genau für

    v₁ ∈ L_d ∩ M⁻¹ L_e.

Die Anzahl relativer Translationen des lokalen 2+2-Vierers mit diesen beiden Kollisionsrichtungen ist exakt p^h−1 mit h=dim_{F_p}(L_d∩M⁻¹L_e). Es gibt keinen unzulässigen nichtnulligen v₁ in L_d, da eine gewöhnliche Komponente keinen nichtnulligen Vektor der vier Baerrichtungen enthält. Für d,e endlich, M=(α β; γ η), ergibt sich die eine F₇-lineare Gleichung

    (γ−e β^p d^p)u + (ηd−eα^p)u^p = 0.                  (7)

Zwei Nullkoeffizienten: h=2; genau einer null: h=0; beide nichtnull: h=1 genau wenn der Quotient Norm 1 hat. Die vertikalen Richtungen bekommt man direkt durch u=0. Diese Rechnung ist unabhängig von der Lage des übrigen Kappenblocks. Sie macht deutlich, dass die beiden gemischten Paarungen bei gleichzeitigen Ankerkollisionen nicht unabhängig gewählt werden dürfen.

| Prüfung über alle 784 2+2-Quartette | h=0 | h=1 | h=2 |
|---|---:|---:|---:|
| gleiche gewöhnliche Richtung d=e (26.656 Fälle) |22.640|3.968|48|
| zwei gewöhnliche Richtungen d,e (906.304 Fälle) |757.520|147.712|1.072|

Die erste Zeile ist vollständig mit den tatsächlichen 49-Vektoren auf L_d gegengeprüft, die zweite stichprobenartig (1/32). Damit besitzt eine vorgegebene doppelte Kollisionsrichtung in über 83 % der Fälle überhaupt keinen Translationswert; sonst höchstens 6 bzw. 48. Werden statt der Richtungen zwei **konkrete gewöhnliche Kosetten** verlangt, müssen die entsprechenden zwei Treffer auf A_i festliegen. Bei zwei verschiedenen B-Indizes liefern diese zwei Offsetgleichungen aus (4) höchstens einen t. Diese zusätzliche Beschränkung ist gerade die gesuchte gemeinsame, nicht die einzelne Projektionsbedingung.

## 3. Ein uniformer additiver Teilsatz für die einzelnen Translationsfasern

[H] Für jedes intern klare ℓ mit r einfachen A-Treffern ist unabhängig von der B-internen Geometrie die Ereigniszahl H(t)=#{j: δ_j(t)∈S_{ℓ,j}}. Je |S_{ℓ,j}|=r, da `π_{n_j}` auf ℓ bijektiv ist. Die Indikatoren sind paarweise unabhängig. Über alle q² Shifts gilt E H=rs/q, E C(H,2)=C(s,2)(r/q)². Wegen H−1≥2 C(H,2)/s für H≥1 folgt

    #{t : D₁₂(t)∩ℓ=∅} ≥ q²−qrs+(s−1)r².

Das sind mindestens 294 Shifts bei (7,7), 301 bei (6,8). [N] In den beiden getesteten Formen sind die kleinsten tatsächlichen Zahlen über die D₁₁-klaren Kosetten 796 bzw.825. Dieser Satz ist unkonditioniert; zulässige Translationen nach allen Dreierschnittbedingungen können ganz anders verteilt sein.

### 3.1 Satz DF: noch genauer in **jeder** intern klaren Faser

[H] Aus M2 bleiben genau q−|U−V| freie Shifts. Im (7,7)-Fall kann der Wert null sein **genau dann**, wenn U und −V eine eindeutige Zerlegung (Pflasterung) des additiven F₇² bilden. Für p=7 hat dies die folgende klare Struktur: Eine Menge ist eine affine F₇-Gerade und die andere transversal zu ihren sieben Parallelkosetten.

Begründung: Für jede nichttriviale F₇-lineare Form f ist bei einer Pflasterung das Produkt der beiden Charakterwerte null. Der Charakterwert einer Siebenermenge verschwindet genau bei den sieben verschiedenen Projektionswerten (Minimalpolynom 1+X+…+X⁶). Also ist jede Richtungsgerade ker f bei mindestens einer der Mengen eine unbestimmte Richtung, d. h. keine Verbindung zweier Punkte. Die Richtungssets der zwei Mengen sind disjunkt. [N] Eine nichtkollineare Siebenermenge bestimmt mindestens fünf der acht Richtungen: fehlt eine Richtung, wähle sie als Vertikale und schreibe die Menge als Graph einer Funktion F₇→F₇. Nach Abziehen einer affinen Funktion f(0)=f(1)=0. Die 7⁵=16.807 Funktionen liefern Richtungshistogramm 1:1, 5:42, 6:630, 7:16.134. Ohne fehlende Richtung ist die Behauptung trivial. Zwei nichtkollineare Mengen bestimmen daher zusammen ≥10 Richtungen, Kollision. Eine der beiden muss kollinear sein; dann ist die Gerade/Fasertransversalität offensichtlich genau das Pflasterungskriterium. Ist keine Pflasterung vorhanden, gibt es sogar mindestens **zwei** freie Shifts: Bei genau einem fehlenden Punkt würde die Summenverteilung von 49 Paaren an genau einem anderen Punkt den Wert zwei annehmen. Ihre erste additive Momentensumme ist null in F₇² (beide Mengen haben Länge 7); das ergäbe Gleichheit von fehlendem und doppeltem Punkt, Widerspruch.

[H/N] Im (6,8)-Fall gilt schärfer als die unmittelbare Zählgrenze:

    Für alle |U|=6, |V|=8 in F₇² gilt |U−V| ≤ 46.           (DF)

Also **mindestens drei** freie Shifts pro intern klarer gewöhnlicher Translationsfaser, völlig unabhängig von den Kappenformen. Hier der kurze endliche Beleg (`difftest.py`, `near47.py`), der keine Kappen aufzählt:

* Ersetze −V durch V. Bei Unterstützung 48 wären alle 48 Paarsummen verschieden und genau z₀ fehlte. Translation setzt z₀=0. Für jede der acht projektiven linearen Formen sind die Projektionshistogramme a,b der Summanden nichtnegative ganzzahlige 7-Tupel der Summen 6,8 und ihre zyklische Faltung ist (6,7,7,7,7,7,7) (nach Wahl des Nullwertes). Für jedes a ist Faltung durch a über Q invertierbar: bei 1 ist Summe 6≠0, an primitiver 7. Wurzel wäre nur ein gleichbesetztes Histogramm null (unmöglich wegen Summe 6). Unter den C(12,6)=924 a sind genau 49 mit ganzzahligem nichtnegativem b. Sortiert ergeben sich drei Profilpaare:

| a | b | Zahl |
|---|---|---:|
|0001122|0111122|21|
|0011112|0011222|21|
|0111111|1111112|7|

* In jedem Fall zählt b höchstens 3 Paare gleicher Projektionswerte. Summation über acht Richtungen gäbe höchstens 24 statt C(8,2)=28. Also Unterstützung 48 unmöglich.
* Bei Unterstützung 47 gibt es zwei fehlende Punkte x,y und einen doppelt getroffenen Punkt w. Setze w=0. Bis auf GL₂(F₇) sind x,y entweder (1,0),(0,1) oder (1,0),(λ,0), λ∈{2,3,4,5,6}. Jede Projektion besitzt Faltung c_i=7−[i=f(x)]−[i=f(y)]+[i=0]. Dieselbe lokale Histogrammrechnung gibt zu jeder Projektion die möglichen ((sum C(a_i,2),sum C(b_i,2))). Eine kleine Summen-DP über die acht Formen muss (15,28) liefern. Sie liefert diesen Punkt nur noch bei λ=2,4 (gleichwertig unter Vertauschung x,y). In diesen beiden Fällen haben a-Projektionen stets Paarzahl ≤2; wegen C(6,2)=15 müssen sieben Richtungspaarzahlen 2 und eine 1 sein. Die 6-Menge ist insbesondere eine affine Kappe (jede Dreiergerade hätte drei gleiche Projektionspaare).
* Normalisiere eine beliebige nichtkollineare Dreiermenge von U auf (0,0),(1,0),(0,1) (Gegentranslation von V erhält w=0). Die drei übrigen Punkte sind vollständig aus den 46 restlichen Punkten gewählt: 15.180 Tupel, davon 120 mit genau dieser Paarverteilung. Für jede dieser 120 Mengen sind alle 48 nichtnulligen x und y=2x geprüft. Die a-Projektionen sind jetzt tatsächlich festgelegt. Bei **allen 5.760** Paaren schlägt wenigstens eine zyklische Marginalgleichung fehl. Das streicht den letzten lokalen Fall ohne eine 8-Punkt-Aufzählung. Bei den Prüfungen wird nur an der Notwendigkeit der Projektionsmarginalen verworfen; Widerspruch genügt. Somit auch Unterstützung 47 unmöglich.

Die benötigte Richtungstafel ist lokal vollständig nachgerechnet. Für 7+7 wurde zusätzlich die Defizit-zwei-Projektions-DP versucht (`near77.py`): sie streicht den Fall eines dreifach getroffenen Punktes und zweier fehlender, nicht jedoch allgemein zwei doppelte Treffer; ich leite keine stärkere allgemeine Mindestzahl als zwei ab.

**Wesentliche Grenze:** DF geht von beiden intern klaren Trefferlisten auf *einer* Kosette aus. Es garantiert nicht, dass die hier freien relativen Shifts gleichzeitig die Dreierschnittbedingungen der übrigen Baerlinien oder die Hall-Bedingungen auf anderen Ankern erfüllen. Auch im (7,7)-Fall dürfen nichtkollineare Kappen im PG(3,7) nicht mit nichtkollinearen Trefferlisten auf jeder gewöhnlichen Kosette identifiziert werden. Gegenprobe `tilecounter.py`: H=(1,3), Kappen mit maximalem Ebenenschnitt 4 und 5,

    A: 6:1 9:38 12:34 21:14 28:7 44:44 47:0
    B: 4:42 14:3 22:0 27:12 29:22 34:38 35:1

Ihre Trefferlisten auf y=0 sind F₇ und iF₇ in der x-Koordinate. Alle 49 relativen Shifts entlang y=0 blockieren diese Kosette durch genau einen gemischten Schnitt. Beim physischen Shift x=9,y=0 ist der kombinierte Baerblock tatsächlich dreierschnittfrei. Das ist kein vollständiger Bogen; es widerlegt nur den Versuch, Nichtebenheit beider Kappen allein gegen eine Pflasterung in einer Translationsfaser einzusetzen.

## 4. Satz T: einheitliche Translationslisten statt unabhängiger Offsetwahl

[H] A sei jetzt die feststehende Linienmenge (erste Baerfamilie, gegebenenfalls bereits gewöhnliche Anker); B die verschiebbare zweite Familie mit feststehender interner Form. Beide seien für sich dreierschnittfrei. Setze die Streifenverbote

    F_m = {π_m(P)−b_m : P∈D(A)}   für die B-Linie (m,b_m),
    F_m = {a_m−π_m(Q) : Q∈D(B)}   für die feste Linie (m,a_m).
    T₀ = {t : π_m(t) ∉ F_m für jede dieser Richtungen}.     (T)

Diese Liste ist **exakt**, nicht nur notwendig: jede neue Dreierkopunktalität im kombinierten Block hat zwei Linien aus der einen und eine aus der anderen Familie. Die beiden Formeln zählen genau diese zwei Typen. Die übrigen Dreier innerhalb einer Familie sind schon ausgeschlossen. Die Richtungskerne sind auch dann paarweise komplementär, wenn A gewöhnliche Anker trägt.

Die beiden kleinsten Komplementlisten (C_m=F\setminus F_m), (C_n) haben den gemeinsamen Parameter t eindeutig kodiert, daher |T₀|≤|C_m||C_n|. Es reicht, dieses kleine Gitter zu durchlaufen und die anderen Richtungen gleichzeitig zu prüfen. Zudem sei Z(t) die Zahl verletzter Richtungsstreifen, S=Σ_m |F_m|, W=Σ_m |F_m|(q−|F_m|). Paarweise Unabhängigkeit der Offsetpaare liefert

    Σ_t Z = qS,    Σ_t Z² = S²+W,
    |T₀| ≤ floor(q² W/(S²+W))  (falls S²+W>0).             (8)

Die letzte Schranke folgt aus Cauchy–Schwarz auf den nichtnulligen Z. Sie gilt uniform für alle Formen; kann aber nicht die Existenz eines einzigen t ausschließen. Tatsächlich ist T₀ selbst in den unten gerechneten Beispielen oft nicht leer. Entscheidend bei der Kopplung ist, dass jede gewählte gewöhnliche Kandidatenkosette zu A als **weitere feste Linie** hinzugefügt werden kann. T(A∪{ℓ},B) schneidet dann denselben Parameterraum. Das sind genau die zulässigen t für diese Kandidatenkosette. Der RH/KAH-Test auf zwei oder mehr Ankern darf deshalb nur solche gemeinsame t behalten. Die Eindeutigkeit von (δ_j,δ_l) aus (1) bleibt auch nach Ergänzung gewöhnlicher Geraden gültig.

[N] Bei allen unten betrachteten vollständigen inneren Formen und alten Präfixen werden (8) exakt geprüft und das Zwei-Koordinaten-Gitter gegen die 2401er-Translationstafel verglichen. **Unabhängige** physische Dreierschnittprüfung (echte 49-Punkt-Geraden) für jede Translation in den neuen kleinen Klassen und in den 29 verschobenen alten Pfaden liefert exakt dieselben T₀.

## 5. Anwendung auf (7,7) und (6,8)

### 5.1 Zwei vollständig aufgezählte kleine Klassen, uniform über relative Offsets

[N/H] Aus den neun alten Achterwurzeln wurde je eine vollständige dreierschnittfreie Baerform durch Wahl des ersten kleinsten verbleibenden B-Domains erzeugt (`find.cpp`: alle neun nach genau sieben Knoten; vorsorgliche Suchgrenze nie erreicht; diese Rechenwahl ist **keine** Aussage über alle möglichen Fortsetzungen). Die Normalformen in `found.txt` sind explizite Eingänge, nicht hypothetisch.

Die neue Klasse für (7,7) nimmt die erste Kappe von ID 0, H=(1,3) und die folgenden relativen B-Offsets, letzter Offset frei:

    A = 6:0 9:0 12:13 21:33 28:43 44:44 47:29
    B = 4:3 14:3 22:4 29:5 27:2 35:4 34:e, e∈F.

Für (6,8) ID 2, H=(1,6):

    A = 9:0 12:0 21:19 28:14 44:6 47:28
    B = 3:26 4:8 29:1 34:1 35:2 27:2 14:6 22:e, e∈F.

In beiden Fällen wird B nach der inneren e-Wahl zusätzlich durch **jedes** t∈F² verschoben. Die festgehaltenen ersten beiden B-Offsets bestimmen den Shift eindeutig; e ist die verbleibende innere freie Koordinate. Die zwei Klassen sind somit tatsächlich vollständig durch einen inneren freien Offset und alle relativen Translationen aufgezählt (keine weitere Form außerhalb dieser Definition). Das gesuchte Profil besitzt h_I=0, da genau die beiden fehlenden Baerrichtungen H verborgen sind.

**Verkürzte vollständige Rechnung:** Man muss e nicht zuerst wählen. Benutze T(A,B\letzte Linie). Für jeden erhaltenen t ist der letzte physische Offset eine freie Wahl genau in der gewöhnlichen Projektions-Komplementliste der fehlenden Baerrichtung, also e=physischer Offset−π_{m_last}(t). Der Prüfer liefert damit exakt dieselben Paare (e,t) wie die unabhängige volle Zwei-Parameter-Aufzählung.

| | (7,7) | (6,8) |
|---|---:|---:|
| intern mögliche letzte Offsets |34|30|
| vollständige Shift-Tests als Gegenrechnung |81.634|72.030|
| im verkürzten Verfahren Zwei-Koordinaten-Gitter am 13er |840|841|
| nach T gültige 13er-Translationen |6|11|
| daraus gültige 14er-Paare (e,t) |45|73|

Alle zulässigen 14er besitzen tatsächlich die Ebenenschnitte (4,4) (45 bzw.62) oder (4,5) (11 bei 6,8), also fallen nicht bereits durch bloße große Ebenenschnitte.

[H/N] Prüfe zunächst RH auf **allen** gewählten Ankern (auch allen Baerlinien), und den notwendigen gemeinsamen Fixpunkt der Matching-Unterstützung: streiche jede Kante, die auf irgendeinem Anker nicht Teil eines linksvollständigen Matchings ist, bis stabil. Ein echtes Objekt bleibt bei jeder Streichung. Für einen Rest wähle eine noch offene gewöhnliche Richtung mit kleinstem Domain und durchlaufe alle dort noch zulässigen Offsets. Die Wahl der Richtung ist adaptiv, schließt aber keinen echten Bogen aus; jeder müsste einen der Offsets realisieren. Nach dem gewöhnlichen Anker dieselben Tests. Es genügt bereits die rohe RH-Leere oder leere Einzelrichtung.

| | (7,7) | (6,8) |
|---|---:|---:|
| 14er geprüft |45|73|
| einzelne rohe Richtung leer |12|12|
| sonst rohe RH-Leere |9|15|
| erst gemeinsamer AH-Fixpunkt leer |17|37|
| verbleiben nach Fixpunkt |7|9|
| alle ersten gewöhnlichen Anker-Offsets |15|18|
| davon einzelne Richtung leer |5|12|
| davon RH auf irgendeiner gewählten Linie leer, alle Richtungen nichtleer |10|6|
| Rest nach **einem** gewöhnlichen Anker |**0**|**0**|

Dies ist eine uniforme Ausschlussaussage über **alle** relativen Translationen dieser zwei expliziten inneren Formklassen. Die maximal drei vorgesehenen Prüfstufen wurden nicht gebraucht; die zweite Ankerstufe hat null Eingänge. Keine Aufzählung aller 7er-/8er-Kappen. Für die neun fixierten Formpaare separat gibt es 23 zulässige t, alle schon am 14er ausgeschlossen (3 einzelne Richtungen, 6 rohe RH, 14 gemeinsamer Fixpunkt). Die zwei erweiterten Klassen enthalten folglich neue, gegenüber diesem Ergebnis nicht durch bloße Translation äquivalente Baerformen.

Ein konkretes Zertifikat in der ersten erweiterten Klasse:

    A: 6:0 9:0 12:13 21:33 28:43 44:44 47:29
    B: 4:21 14:30 22:18 29:20 27:44 35:34 34:42
    gewöhnlicher Anker 5:3.

Auf gewählter Baerlinie 6:0 liegen die sieben freien Punkte (Code 49x+y) 851,947,1153,1949,2155,2203,2347. Ihre gesamte zulässige Richtungsnachbarschaft ist {7,16,17,38}, Defekt 3. Löscht man *nur* D₁₂-Sperren (die belegten Punkte bleiben belegt), entsteht dort wieder ein Matching. Dieses Zeugnis ist daher eine tatsächliche gemischte RH-Sperrmenge, nicht bloß ein Fehlen beliebiger Fortsetzungen.

### 5.2 Alte 432 Teilpräfixe: gemischte Sperren sind der entscheidende Beitrag

[N] `d12.cpp old` verwendet dieselben neun Achterwurzeln, Seed und Auswahlregel wie §4 des Geometrieberichts. Für jeden der 432 ausgewählten 11er-/12er-Präfixe gilt (4) auf allen gewöhnlichen Richtungen; seine admissiblen Translationen als Teilform sind ebenfalls gerechnet. Je alle 216:

| b | Σ_J E× (min–max) | zulässige Shifts, min–max | Summe gültiger Shifts | Summe der Momenten-Obergrenzen (8) |
|---|---:|---:|---:|---:|
|11|630–707|78–143|22.291|116.787|
|12|969–1056|19–47|6.642|89.336|

Beim alten BAH-Pfadtest fallen exakt dieselben 24 bzw. 5 Pfade durch alle Ankerstufen hindurch. In **sämtlichen** 11.604 bzw. 1.305 rohen RH-Unverträglichkeiten auf den zuerst scheiternden gewöhnlichen Ankern wird das Matching wieder möglich, wenn man nur die von D₁₂ verursachten Sperren aus den Offsetmasken entfernt (die bereits belegten Punkte bleiben belegt). Damit sind diese sämtlichen rohen RH-Widersprüche tatsächlich von den gemischten Doppelpunkten abhängig, nicht bloß von der Menge D₁₁∪D₂₂.

Noch wichtiger: Man kann die alte bedingte gewöhnliche Ankerverzweigung einfach durch den gemeinsamen AH-Fixpunkt **aller** aktuell gewählten Linien verstärken. Erneute vollständige Pfadrechnung für dieselben 432 Präfixe:

| Gesamtstufe (b+k) | b=11, Versuche/Rest | b=12, Versuche/Rest |
|---|---:|---:|
| Anfang |216|216|
| erster gewöhnlicher Anker |1719 / 1719|1057 / 1015|
| zweiter |8945 / 8739|2954 / 901|
| dritter |26257 / 8479|1831 / 0|
| vierter |17338 / 0|–|

Damit ist auf diesen Teilpräfixen **kein KAH-Schlüsseltest mehr erforderlich**. Das ist keine neue Aufzählung der neun Wurzeln, sondern eine strengere und kürzere notwendige Prüfung auf genau demselben diagnostischen Sample.

### 5.3 Relative Translationen aller 29 früheren Überlebenspfade

[H/N] Halte bei jedem der 29 alten, unter BAH auf gewöhnlichen Ankern noch bestehenden Pfade seine ersten Baerlinien und seine vier bzw. drei gewöhnlichen Anker fest. Verschiebe seine bisher gewählte **zweite** Baer-Teilfamilie um jeden der 2401 Shifts (T), prüfe alle gültigen Lagen auf AH sämtlicher gewählter Linien. Die KAH-Operation wäre für Reste anschließend aufgerufen worden, es gibt aber keine:

| b | Verteilung nach erster Familiengröße | Quellen | zulässige Shifts | leer (Richtung) | rohe RH | erst nach AH-Propagation | Rest |
|---|---|---:|---:|---:|---:|---:|---:|
|11|(6,8)|8|8|0|6|2|0|
|11|(7,7)|16|37|18|11|8|0|
|12|(6,8)|2|2|0|2|0|0|
|12|(7,7)|3|4|1|1|2|0|
|Summe||29|51|19|20|12|0|

Die vorliegende Probe ist uniform **über alle relativen Offsets** jedes der 29 festen Teilbaer-/Ankerblöcke; nicht uniform über alle inneren Kappenformen bzw. Ankerkonfigurationen insgesamt. `audit.py` rekonstruiert unabhängig die echten physischen 49-Punkt-Geraden, prüft alle 51 gültigen Shifts, jede rohe RH-Seite der gedruckten gemischt-essentiellen Zeugnisse, und berechnet die Matching-Unterstützung auf jedem Anker **durch Festhalten einer Kante und ein neues Matching** (nicht durch die Alternierweg-Routine der C++-Rechnung). Die Zählungen der Zweierklassen 45/73 und ihrer Ankerzweige sowie der 29 alten Quellen und ihrer Shifts stimmen vollständig überein.

## 6. Exakte Hürde und was sich ergibt

[N] Schon die Energie selbst darf man nicht mit der RH-Belegung verwechseln. In ID 0 der neuen vollständigen Klasse bei e=16, also **denselben inneren Formen**:

| physischer Shiftt-Code 49x+y | Σ_J E₁₂,₁₂ | Σ_J E× | exklusiv nur durch D₁₂ gesperrte (Richtung,Offset)-Paare | kleinste gewöhnliche Domain | AH-Fixpunkt |
|---:|---:|---:|---:|---:|---|
|12|662|2078|491|2|besteht|
|1747|662|2079|491|0|leer|

Beide Blöcke sind dreierschnittfrei. Eine zweite Gegenprobe bei (6,8) ID 2, innerer Offset 27, Shift 898, gegenüber innerem Offset 31, Shift 1943: gleiche Σ_J E₁₂,₁₂=625 und gleiche Σ_J E×=2019, aber der erste AH-Fixpunkt leer, der zweite nicht. Diese Proben widerlegen die Bestimmung der AH-Lage aus diesen aggregierten Zahlen; sie sind keine Gegenbeispiele zur Möglichkeit eines stärkeren gemeinsamen Satzes mit einem weiteren gewöhnlichen Anker. Im Sample ist danach alles leer. Die Pflasterungsgegenprobe in §3.1 widerlegt auch die falsche Übertragung der Nichtkollinearität vom projektiven Kappenraum auf sämtliche Trefferlisten.

**Was wirklich fehlt:** Um den geforderten Ausschluss für beliebige (7,7) bzw. (6,8) zu erhalten, müsste man für beliebige innere Kappenformen und jeden t∈T₀ mit allen Richtungslisten nichtleer und stabilisiertem AH einen gemeinsamen RH-Schnitt finden (oder nach fest begrenzter gewöhnlicher Ankerzahl die gemeinsamen KAH-Listen leeren). (4), (6), (7) kontrollieren *welche Translationswerte* lokale gemischte Sperren zugleich erzeugen können. Aber die in (RH12) benötigten Restmengen R_d(T,t) und die Lage der wirksamen Sperrstreifen sind anschließend selbst gemeinsame Funktionen der beiden Formen und der gewählten Anker. Die 7×7-/6×8-Differenzmengenschranken gehen auf der einzelnen Faser sogar in Richtung von **freier** Bewegung, nicht zwangsläufiger Sperrung. Man darf die freien Shifts auf verschiedenen Fasern ebenso wenig unabhängig kombinieren wie verbotene Shifts. Die Momenten-Obergrenze (8) ist viel zu groß, um den verbleibenden gemeinsamen Parameterraum pauschal leer zu machen.

[V] Der nächste sinnvolle Schritt: eine gekoppelte, richtungsweise Hall-Bescheinigung im Translationsparameterraum, mit den rank-0-Fällen aus (7) als strukturellem Vorfilter. Für einen festen RH-Schnitt T müssen die nötigen gemischten Zeugen aller Richtungen durch dieselben zwei δ-Koordinaten erklärt werden. Zwei unterscheidbare B-Indizes legen sie bereits fest. In den realen alten Teilbäumen genügt inzwischen der **all-anchors-AH** statt BAH+KAH; das ist ein konkreter Arbeitsgewinn, den man vor einer Ausweitung verwenden sollte. Ein allgemeiner Satz für die beiden ganzen Verteilungen wird nicht behauptet. Keine neue große Aufzählung, keine anderen Typen.

## 7. Prüfer

ZIP: `run.sh` (POSIX), `SHA256SUMS`, die Quellen und Referenzausgaben ohne Zeiten. Die alten Hilfsfunktionen für Felder, Linien und Matching sind in count.cpp/search.cpp/listtest.cpp/geolib.cpp enthalten (geolib.cpp ist die alte geo.cpp mit umbenanntem Programmeinstieg). `roots.txt` sind die neun alten Achterwurzeln. `find.cpp` liefert die konkret verwendeten neun Baerformen; keine Vollsuche. `d12.cpp` prüft die exakten gemischten Identitäten, die Translationstabellen sowie die beiden neuen Klassen und die alten Pfade. `quartet.py`, `involution.py`, `raymask.py`, `difftest.py`, `near47.py`, `near77.py`, `tilecounter.py`, `planes.py` und `audit.py` enthalten die unabhängig hergeleiteten kleinen geometrischen Rechnungen, die zwei Gegenproben und die unabhängigen physischen Inzidenz-/Matchingrechnungen. Sämtliche Programme sind sequenziell, kein großer Aufzählungslauf. Alle abgeleiteten Eingänge und Statusangaben der früheren Berichte bleiben als solche kenntlich; die neuen Aussagen sind noch nicht fremd gegengelesen.


Vollständiger Lauf des finalen Quellen-/Referenzarchivs: `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0, gemessen **62 Sekunden**, alle zwölf Referenzen byteidentisch. Kein Laufzeitwert ist Teil einer Referenzausgabe.
