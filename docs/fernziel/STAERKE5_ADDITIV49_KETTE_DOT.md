# Stärke 5, Ordnung 49: Welche Bausteine fehlen zum additiven Ausschluss?

**Urteil zuerst.** Der jüngste Dickson-Angriff ist eine erhebliche Vereinfachung *innerhalb der André-Familie*. Er ist aber noch keine Reduktion sämtlicher Translationsebenen der Ordnung 49 auf diese Familie. Selbst wenn die beiden laufenden homogenen Tests von Opus negativ enden, bleibt eine gemischte André-Lücke und vor allem eine typunabhängige Lücke. Letztere ist das eigentliche Problem für einen vollständigen additiven Ausschluss.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der Zielcode ist exakt ein F₇-linearer (51,49⁵,47)₄₉-Code. Es gibt 1275 Fastebenen mit je 49 Sternen, jedoch nur 20 825 verschiedene Dreierschnitte. | H/Ü | hypothetischer Code |
| Für den Widerspruch genügt **ein Tripel mit drei ergänzbaren Fastebenen**; insbesondere genügen 651 ergänzbare Fastebenen. | Ü/H | Satz S5/RA; Mantel |
| Noch stärker: Schon **ein einziger regulärer oder Hall-Dreierschnitt** widerspricht dem Code. | Ü/H | Nr. 360/364/403, 432 |
| Alle-André-Fastebenen mit mindestens 31 niedrigen Sternen sind ausgeschlossen; das ist keine Einzelaussage über jeden niedrig gewechselten Stern. | Ü (B) | Nr. 453–454, 456 |
| Reine Dickson-Halbierung, und reine Halbierung mit ≥12 Dickson-Sternen, fallen unter den Eingängen 404/407. | Ü (C) | alle Sterne André; Gegenlese ausstehend |
| Sind die beiden übrigen homogenen DL-Tests negativ, fällt auch jede reine und jede fast reine Halbierung mit höchstens zwölf niedrigen Sternen. Die gemischte Lücke liegt dann insbesondere bei 13–30 niedrigen Sternen. | H/Ü, bedingt auf C und die laufenden Tests | alle 49 Sterne André |
| **Typfreie Schranke (D34):** Jeder Dreierschnitt des Codes hat höchstens 34 Komponenten mit jeder regulären Spreizung gemeinsam. Daher kann jede globale K-Bogenform höchstens 35 Blocksterne besitzen, unabhängig von den übrigen Sternen. Bei b=32 fällt der Block bereits durch die Außenzählung. | H/Ü | Nr. 427 Abstand+, Nr. 432, Nr. 360; keine André-Annahme |
| Vollständiger additiver Ausschluss der Ordnung 49 | offen (V) | insbesondere nicht-André-Spreizungen und gemischte Systeme |

Lesestand: main, Merge [#921](https://github.com/Justus42/covering-arrays-theory/pull/921), **1494e581be27ac8f81149eb63b09018335b6b57f**, tatsächlich gemergt am 31.12.2026 um 11:35:45 UTC. Nr. 457 ist letzter eingetragener Satz, Nr. 456 der letzte hier einschlägige B-Satz. Nachträge 404 und 407 sind weiterhin C, nicht durch ihre Aufnahme in main automatisch B. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. B/C bezeichnet separat die Einstufung im Repo. Nur gelesen; keine Änderung, keine Lean-Ausführung, keine erneute Vollrechnung der bisherigen Prüfer.

## 1. Die vollständige logische Kette

### 1.1 Code, Kürzung und eindeutige Sternspreizung

[H/Ü] Sei C ⊂ (F₇²)^51 ein F₇-linearer MDS-Code der Dimension 10 über F₇. Jede Projektion auf fünf Koordinaten ist bijektiv. Es gilt n=51, |C|=7¹⁰=49⁵, d_min=51−5+1=47. Dies ist ein OA(49⁵;5,51,49) vom Index 1. Eine größere Länge würde durch Punktierung bereits einen solchen Code liefern. Die Festlegung von zwei bzw. drei Koordinaten auf 0 ergibt:

- N_XY=C_{XY}, dim_F₇=6 auf q=49 verbleibenden Koordinaten; ein OA(49³;3,49,49) bzw. additive Laguerre-Fastebene.
- Z_T=C_T für T={X,Y,i}, dim_F₇=4 auf 48 verbleibenden Koordinaten; partielle Geradenspreizung im PG(3,7). Ihre 48 sichtbaren Komponenten sind S_j=C_{T∪{j}}, dim_F₇=2.
- Zwei weitere Komponenten a_T,b_T ergänzen diese 48 zu einer vollen Spreizung S_T aus 50 Komponenten. Die Nichtnullvektoren der 48 sichtbaren Komponenten sind paarweise disjunkt; es bleiben 7⁴−1−48·(7²−1)=96 Vektoren, genau 2·48. Die eindeutige Defizienz-2-Ergänzung nach Bruck und die Translationen des F₇-Vektorraums liefern die beiden additiven Unterräume, wie in Fable, Nr. 403, Lemma 1. Sie sind keine weiteren Spalten des Codes.

[H] Es gibt C(51,2)=1275 Fastebenen N_XY mit je 49 Sternen i. Die Sternspreizung am i-ten Element der dualen 49-Pseudo-Bogenform in PG(5,7) ist (bis zur Dualisierung der 4D-Räume) genau S_{XYi}. Jede der C(51,3)=20 825 Spreizungen ist in genau drei Fastebenen verankert: N_XY, N_Xi und N_Yi. 1275·49=3·20 825=62 475 Inzidenzen. **Man darf nicht 62 475 unabhängige Spreizungen wählen.**

[Ü] Quellen: [STAERKE5_ADDITIV_FABLE.md, §§1,3](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/STAERKE5_ADDITIV_FABLE.md), Nr. 403; [STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md §2](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md), Nr. 452. Zur Vermeidung einer Dualitätsverwechslung: Der Spread in Z_T wird aus Schnittkernen (sichtbare Geraden) gewonnen; im dualen Pseudo-Bogenmodell sind es Quotienten der Linien L_j. Regularität ist unter dieser Dualisierung invariant. Auch der Hall-Typ und ein disjunkter Reguluswechsel bleiben unter der Polarität erhalten (sie vertauscht Geraden dual, respektiert Reguli und Gegenreguli). Somit gilt die in §3 verwendete Abstandsgrenze in beiden Modellen. Für die verwendeten André-Tests gilt die jeweilige explizite Markierung/Gauge; ein unmarkierter Katalogtyp allein reicht nicht für konkrete DD-Aussagen.

### 1.2 Exakte Eigenschaft für S5/RA

[H/Ü] Ergänzbarkeit E einer einzelnen Fastebene N bedeutet: Es existiert D≤N, dim_F₇ D=4, so dass jedes Nichtnullwort in D höchstens eine der 49 vorhandenen Nullkoordinaten besitzt. Äquivalent: die 49 Linien des dualen Pseudo-Bogens sind in einem Pseudo-Oval der Größe 50 enthalten. Die neue Koordinate ist N→N/D. In jedem Sternraum Z_{XYi} enthält D genau eine der beiden verborgenen Komponenten, nicht beide. Wegen Eindeutigkeit der Ergänzung (Lemma U) ist hier nichtadditive Ergänzbarkeit ebenfalls gleichwertig: die Faser durch 0 ist durch die Translationsinvarianz eine F₇-Untergruppe.

[Ü] **RA** (Nr. 403 §3.2) ist lediglich die additive Übersetzung von **S5** (Nr. 358, nicht Nr. 359). Im hypothetischen Code ist für jedes T mindestens eine der drei Fastebenen *nicht* ergänzbar. Es genügt deshalb ein Tripel T, für das N_XY, N_Xi, N_Yi gleichzeitig E erfüllen. Nr. 359 liefert eindeutige Synchronisation, nicht die Erzwingung von E. Nr. 452 Satz L liefert den exakten Test eines dünnen Raums durch vier Kandidaten bzw. das lineare Lochmatrixkriterium. Keiner dieser Tests sagt, dass irgendeiner erfolgreich sein muss.

[H] Eine schwächere hinreichende globale Zielgröße: Zeichne auf den 51 Spalten die Kante XY genau dann, wenn N_XY ergänzbar ist. Nach S5 ist dieser Graph dreiecksfrei. Nach Mantel hat er höchstens floor(51²/4)=650 Kanten. Also hat ein hypothetischer Code mindestens 625 nicht ergänzbare Fastebenen. Man könnte den Code bereits ausschließen, indem man ≥651 Ergänzungen erzwingt; man muss nicht 1275 lösen. Ohne geometrischen Eingang ist die Grenze scharf als Graphrelaxierung (K_{25,26}). Ein Stern mit E oder eine einzige ergänzbare Fastebene genügt S5 dagegen nicht.

### 1.3 Der kürzere Weg: ein regulärer Stern genügt schon

[Ü/H] Der Code verlangt an jedem einzelnen Z_T die drei Familien der Nr. 403 Lemma 2: Zu jedem nicht kopunktalen Tripel sichtbarer Geraden gibt es **drei verschiedene** Bögen der Form, je einen aus N_XY, N_Xi und N_Yi. Der Bogen besteht aus 48 Geraden, eine pro sichtbarer Klasse, keine drei kopunktal. Die Dualisierung plus der Punkt der Ferngeraden ergibt 49 Punkte eines Bogens. In PG(2,49) liegt ein 49-Bogen auf einem Kegelschnitt. Durch einen festgelegten solchen Geradentripel und den ausgezeichneten Punkt gibt es höchstens zwei Bögen der Form (vgl. Nr. 360/364 und Fable §1.3): Die Tangente des ergänzten Kegelschnitts am ausgezeichneten Punkt muss eine der beiden verborgenen Richtungen sein. Vier Punkte und die Tangente an einem von ihnen bestimmen höchstens einen nichtentarteten Kegelschnitt. Zwei verschiedene Kegelschnitte hätten dort Schnittmultiplizität ≥2 und drei weitere Schnittpunkte, gegen Bézout. Das Verbot der fünften Nullstelle liefert die drei verschiedenen Bögen, also Widerspruch.

Für Hall(49) liefert Nr. 432 noch direkter: Es existiert nicht einmal *ein* Bogen der Form, bei jeder Lage der beiden verborgenen Klassen. Damit scheiden beide Typen einzeln und ohne Familienvoraussetzung aus. Nr. 416/421/425/427 über Nachbarspreizungen waren notwendig, solange der Hall-Quotient nicht ausgeschlossen war; deren negative DD-Tests gelten unter der Hall-Nachbaranforderung, **nicht** als Einzelverbot der getesteten Typen in einem allgemeinen Code.

[Ü] Alternative zu obigem regulären Direktabschluss: Penttila–Van de Voorde, [Extending pseudo-arcs in odd characteristic](https://arxiv.org/pdf/1512.04826), Main Theorem und Satz 2 (Original gelesen): ein genügend großer Pseudo-Bogen mit einer desarguessch ergänzten induzierten Spreizung liegt in einem Pseudo-Kegelschnitt. Ein q-elementiger Pseudo-Bogen bei q=49 erfüllt die Größenforderung (Segre für q-Bögen). Eine reguläre Sternspreizung sichert also E seiner Fastebene, sogar Elementarität. Der Direktabschluss über die drei Bögen nutzt zusätzlich, dass es sich um einen Stern eines echten Stärke-5-Codes handelt. Die allgemeine PE₄₉ für *alle* 49-Pseudo-Bögen ist nicht nötig, wenn es gelingt, nur einen solchen Stern in einem hypothetischen Code zu erzwingen.

**Wichtigster Schluss:** Die neuen André-Sätze müssen nicht erst an allen drei Fastebenen eines Tripels angewendet werden. Sobald auch nur *eine* Fastebene vollständig regulär gemacht ist, steht der Widerspruch schon über ihren regulären Stern. Dies ist eine Verkürzung der Schlusskette, keine automatische Erzwingung der Familienannahmen.

## 2. Welche Typen tatsächlich erfasst sind

### 2.1 Familien und Zahl der Typen

[Ü] Mathon–Royle (1995), unabhängig Dempwolff–Charnes (1998): 1347 Translationsebenen der Ordnung 49. Siehe [Originaldaten und Zuordnung im Repo, KATALOG_SPREIZUNGEN_49_DOT.md §§1,3,4](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/KATALOG_SPREIZUNGEN_49_DOT.md) und [Moorhouse, Katalog](https://www.ericmoorhouse.org/pub/planes49/index.html). Die 973 Basisnummern sind Klassen bis auf Polarität, nicht der Nenner für die Typanteile. Im Katalogbericht wurde der Kern der 973 Basisvertreter nachgerechnet: einmal F₄₉ (regulär), sonst F₇. Die nichtregulären Typen haben also keinen größeren Kern, der den André-Ansatz automatisch ermöglicht.

[Ü] Dover, [Computational Enumeration of André Planes, JCMCC 120 (2024), Tabelle 5](https://combinatorialpress.com/jcmcc-articles/volume-120/computational-enumeration-of-andre-planes/) (Original gelesen): sechs zusätzliche 2D-André-Typen neben der regulären und der Hall-Ebene. Die Zuordnung zu den hier benutzten Normlabeln entstammt der eigenen früheren Katalogarbeit; die Vertreter in der Literatur benutzen teilweise andere Normbezeichnungen. Die kleinen Typzahlen kann man auch durch die 64 Normmengen unter Drehung und Komplement kontrollieren; das allein ersetzt die Isomorphieklassifikation nicht.

| Disjunkte Gruppierung (Dover + Repo) | Anzahl | Status als Stern eines hypothetischen Codes |
|---|---:|---|
| regulär | 1 | einzeln ausgeschlossen (Nr. 360/403) |
| Hall, 1 Ersetzung | 1 | einzeln ausgeschlossen (Nr. 432) |
| André mit effektiv genau 2 Klassenwechseln | 3 | offen einzeln; Kette 453/454/456 schließt bestimmte ganze Sternsysteme aus |
| André mit effektiv genau 3 Klassenwechseln | 3 | Dickson + zwei weitere; offen einzeln; reine Dickson-Systeme nach 404/407 C ausgeschlossen |
| Zassenhaus-Fastkörper | 1 | nicht André; als allgemeiner Stern offen. Nr. 421 nur als Hall-Nachbar |
| übrige Nicht-André-Typen | 1338 | im Allgemeinen offen |
| Summe | 1347 | keine Behauptung, dass alle offenen Typen realisierbar sind |

[H] Effektiv bedeutet min(|U|,6−|U|) in der koaxialen Normdarstellung. Bei p=7 hat ein Normkreis 8 Linien; die zwei alternativen regulären Träger einer André-Spreizung teilen die zwei ursprünglichen Achsen. Die drei Doppelwechseltypen sind (Repo-Notation) {1,2}, {1,3}, {3,4}; die drei Halbierungstypen {1,2,3}, {1,2,4} (Dickson) und {1,2,5}/{1,2,6} bis Drehung/Komp. Die Tabelle identifiziert 8/1347 ≈ 0,59 % der gesamten Typen als André (einschl. regulär und Hall); weitere 1339 sind grundsätzlich außerhalb dieser Familienannahme. **Das ist keine Fortschrittswahrscheinlichkeit:** ein einziger Stern kann vielen kompatiblen oder inkompatiblen Systemen angehören. Gegenwärtig sind 2 der 1347 Typen durch die hier angegebene direkte Einzelausschlusskette erledigt; die 6 weiteren André-Typen sind ausdrücklich nicht einzeln erledigt.

[Ü] Die Fastkörperfamilie ist dabei nicht mit André disjunkt (Dickson zählt schon dazu). Zur Klassifikation der Fastkörper vgl. Grundhöfer–Hering, [Finite nearfields classified, again (2017)](https://doi.org/10.1515/jgth-2017-0004), Satz 2.4(ii) (im Original gelesen), und die [Magma-Dokumentation, Dickson-Paare und Variantenformel](https://docs.magma-maths.usyd.edu.au/BasicRings/Nearfields/nearfield-code.html); zur konkreten Ordnung 49 Repo-Katalog §4 und [Nearfield Planes, Magma-Beispiel](https://docs.magma-maths.usyd.edu.au/BasicRings/Nearfields/nearfield-planes.html) (das dort zusätzlich erzeugte Hughes-Beispiel ist keine Translationsebene; maßgeblich ist die Klassifikation). Beim Dickson-Paar (7,2) ergibt die Variantenformel φ(2)/ord₂(7)=1. Die einzigen nichtfeldlichen Fastkörper-Typen bei 49 sind regulärer Fastkörper im Nearfield-Sinn (Dickson, nicht reguläre Spreizung!) und außergewöhnlicher Fastkörper (Zassenhaus). Keine neue Rechnung der Fastkörperklassifikation.

[Ü/H] Subregulär ist eine wesentlich größere, aber immer noch sehr kleine Familie. Dover, [Nests and nest accessories, arXiv:2610.05514v1 (04.10.2026), §3, Tabelle 1](https://arxiv.org/html/2610.05514v1), zählt bei p=7 genau 19 geometrische Klassen nichtleerer Mengen disjunkter Reguli in der regulären Spreizung. Zusammen mit Orrs Reduktion subregulärer Spreizungen auf disjunkte Reguluswechsel ergibt das **höchstens 20** subreguläre Spreizungstypen einschließlich des regulären, davon acht André. Die 19 sind Mengen von Reguli, nicht automatisch 19 verschiedene resultierende Ebenen. Also mindestens 1327 Typen nicht subregulär; höchstens zwölf zusätzliche subreguläre Nicht-André-Typen. §4/5 desselben Preprints findet 80 verbundene Nester (55 hemi-ersetzbar) und 69 Klassen ersetzbarer Komplexe; das sind wiederum Konstruktionsklassen, keine Zählung nichtisomorpher Ebenen. Eine bloße Ausdehnung auf sämtliche disjunkten Reguluswechsel kann daher niemals den allgemeinen Familieneingang allein liefern. Für weitere Typen (komplexe Nestwechsel, Halb-/Quasikörper, sporadische/generische Ebenen) gibt es hier keine abgesicherte disjunkte Vollzerlegung; nähere Anteile wären V. Kein Katalog neu aufgezählt.

### 2.2 Was nach 404/407 innerhalb von André noch fehlt

[Ü] Stand 456: Alle 49 Sterne einer Fastebene müssen André sein, damit (S3⁺, DD12, B20, Bklein, MIX31) als Kette anwendbar sind. Ein Hall- oder regulärer Stern ist im echten Code unabhängig davon bereits unmöglich; das zusätzliche Resultat MIX31 (Hall/regulär in einem All-André-System) ist eine lokale Starrheitsaussage ohne Benutzung des Stärke-5-Kontexts.

[Ü] Stand 404 (C): Nach H15 gibt es im K-Block b=15 höchstens drei nichtpassende Dickson-Sterne. Bei reiner Halbierung wäre die Außenzählung widersprüchlich. Daraus D15: gegenseitig gutes Paar mit ≥13 gemeinsamen guten Nachbarn → via DD12 kompatibel → b≥15 → vollständige Starrheit für reine Halbierung. Für gemischte Systeme gilt B15-dom: ein niedrig-dominant passender Stern genügt im Block b≥15. B20 erledigt alle Blöcke b≥20 unter der All-André-Annahme. Im noch nichtvollen Block müssen mindestens folgende Zahlen *niedrig-alternativ passender* Sterne anwesend sein:

| b | 15 | 16 | 17 | 18 | 19 |
|---|---:|---:|---:|---:|---:|
| minimale Zahl niedrig-alternativ | 11 | 14 | 13 | 14 | 14 |

[Ü] Stand 407 (C): DL eliminiert das lokale Dickson-Tripel mit höchstens 12 gemeinsamen guten Nachbarn; DA12 aus der Eckenzählung erzwingt den Anfang bei ≥12 Dickson-Sternen. Bei den zwei laufenden homogenen Tests ersetzt Opus in DL nur den Typ der drei Sterne (nicht den gesamten Code). Die Festlegung eines der beiden Träger pro Nachbar und die Eckenzählung funktioniert für *jeden* der drei Halbierungstypen, unabhängig von deren Verteilung außerhalb der zwölf ausgewählten Sterne.

[H] **Verbesserte Resttafel, bedingt auf die beiden weiteren DL-Tests und C 404/407:**
Sei s die Zahl niedriger Sterne in einem All-André-System. Für s≤15 gibt es mindestens 34 halbierte Sterne; also nach Schubfachprinzip mindestens zwölf eines der drei Typen. Es entsteht ein kompatibles Paar *zweier hoher* Sterne mit b≥15. Bei b=15 müssen beide hohe Anker passend sein, aber die 404-Außenzählung lässt höchstens einen hoch-passenden Stern zu. Also ist b≥16. Die obige Tabelle erledigt nun alles, wenn s≤12. Dies erweitert die in 404 genannte hinreichende Schwelle s≤10 für einen beliebigen Anfang auf s≤12 bei einem hoch-hohen Anfang.

| niedrige Sterne s | nach vollständigen homogenen DL-Tests (bedingt) |
|---|---|
| 0–12 | ausgeschlossen |
| 13 | hoch-hoher Anfang erzwungen; einzig möglicher nichtvoller Block b=17, 13 niedrig-alternative und 4 hoch-passende Sterne |
| 14–15 | Anfang erzwungen, aber b=16,…,19 noch möglich |
| 16–30 | Anfang nicht generell erzwungen; auch der gemischte Abschluss kann fehlen |
| 31–49 | Nr. 456 MIX31, bereits B |

[H] Bei s=13 und b=17 folgt sogar Sättigung: vier hohe Sterne benötigen je mindestens 24−16=8 äußere K-gute Anschlüsse, also alle 32 Außenpunkte. Die 13 niedrig-alternativen dürfen keine weiteren K-guten Außenanschlüsse haben. Beide fehlenden Richtungen jedes hoch-passenden Sterns müssen im gewählten Träger liegen (sonst hätte dieser >24 sichtbare). Der kleine alternative Träger eines niedrigen Sterns besitzt 18 Komponenten, davon 16 im Reguluswechselblock sichtbar; beide Löcher liegen ebenfalls in diesem kleinen Träger. Das ist eine enge strukturelle Restform, noch kein Widerspruch. Bei s≥16 sind zwei Aufgaben offen: einen geeigneten Anfang finden und, sofern nur hohe Anker passen, die niedrig-alternativen Blocklagen ausschließen.

[H] Die Tafel ist innerhalb der Familienannahme eine sichere Reduktion, **nicht** notwendig eine vollständige Liste wirklich realisierbarer Systeme. Zur Zeit dieses Berichts sind die beiden nicht-Dickson-DL-Tests noch nicht als Ergebnis übernommen. Die tatsächliche bereits gegengelesene Basis bleibt Nr. 456. Keine Verdoppelung von Opus' laufender Rechnung.

## 3. Neuer typfreier Anschluss: reguläre Überlappung statt Familienklassifikation

### 3.1 Satz D34 und die stärkere Blockschranke

[H/Ü] Sei S irgendeine der tatsächlichen Sternspreizungen des hypothetischen Codes, R irgendeine reguläre Spreizung in demselben 4D-Raum. Setze δ=50−|S∩R|. Nr. 427, Satz Abstand+ in [STAERKE5_NACHBAR_STRUKTUR_DOT.md §2.1](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/STAERKE5_NACHBAR_STRUKTUR_DOT.md), ist ein **reiner Spreizungssatz**, seine Verwendung verlangt keinen Hall-Nachbarn. Für δ< (7+1)(7+3)/4=20 besteht der Abstand aus disjunkten vollständigen Reguluswechseln; δ ist ein Vielfaches von 8. Also:

- |S∩R|≥35 ⇒ δ≤15 ⇒ δ=0 oder 8 ⇒ S regulär oder Hall, Widerspruch nach §1.3.
- |S∩R|≥31 ⇒ δ≤19 ⇒ einzig verbliebene Möglichkeit δ=16, also **genau zwei disjunkte Reguluswechsel** ⇒ niedriger André-Stern mit |S∩R|=34.
- Bei |S∩R|=30 (δ=20) ist nach Abstand+ nur die erste Bruen-Kettenlage möglich.

Damit gilt D34 unabhängig von den anderen Sternen. Das ist erheblich stärker als ein bloßes Verbot regulärer bzw. Hall-Sterne ohne Überlappungsinformation.

[H] In der dualen 49er-Pseudo-Bogenform sei ein K-Block B von b Linien gegeben, also Linien, die 1-dimensional über einem gemeinsamen eingebetteten K=F₄₉ auf dem 6D-Vektorraum sind. Nimm B als die *Menge aller* K-linearen Codepunkte in diesem Raum. Für jeden i∈B induziert K eine reguläre Spreizung R_i im Quotienten; die b−1 Projektionen der übrigen Blockpunkte sind verschiedene Komponenten S_i∩R_i (DD). Folglich b−1≤34, also **b≤35** in einem hypothetischen Stärke-5-Code, ganz ohne Typannahme. Ein erzeugter echter gemeinsamer Körperblock b≥36 reicht somit bereits zum globalen Widerspruch. Hier braucht es weder die Klassifikation des Außensterns noch B20. Die Bedingung darf nicht mit einem bloßen Clique- oder Paargraphen ohne gemeinsamen Körper verwechselt werden; MP/D2/P liefern gerade die passende kohärente K-Einbettung.

[H] Weitere enge Grenze: Bei b=32,…,35 ist b−1≥31; jeder Blockstern liegt in der δ=16-Lage aus D34. Sein Quotiententräger enthält genau 34 Komponenten, davon mindestens 32 sichtbare. Ein äußerer Codepunkt u, nicht K-linear, hat K-Spann K L_u der K-Dimension zwei. Ist seine Projektion an i K-linear, dann enthält die K-Ebene K L_u die Linie L_i. Zwei solche i würden DD verletzen (L_u läge im direkten Summenraum der beiden Blocklinien). Also kann jeder Außenpunkt höchstens einmal K-gut sein. Für b=32 benötigte jeder der 32 Blocksterne mindestens einen K-guten Außenanschluss; es gibt aber nur 17 Außenpunkte. Daher b=32 unmöglich.

Für b=33,…,35 sei h_i die Zahl der beiden Löcher im induzierten regulären Träger am Blockstern i. Die Zahl der K-guten Außenpunkte bei i ist 35−b−h_i≥0, ihre Summe höchstens 49−b. Daher:

| b | äußere Punkte | h_i höchstens | Summe h_i mindestens |
|---:|---:|---:|---:|
|33|16|2|50|
|34|15|1|19|
|35|14|0|0|

Diese Rechnung benutzt keinerlei Zweiträgerüberdeckung der Außensterne. Sie beschreibt genau, warum man MIX31 nicht einfach auf solche großen Blöcke anwenden darf: die mindestens 33 niedrigen Sterne liegen zwar im Block, die übrigen 14–16 Sterne wurden aber noch nicht als André identifiziert.

[Ü/H] Auch eine etwas schwächere ganz lokale Aussage ohne Stärke-5-Einbettung folgt aus Nr. 413, Satz G: Ist L_u nicht K-linear, so ergeben seine F₇-Punkte eine Baer-Teilgerade in PG(2,49) auf der K-Spannlinie; sie trifft keine Sekante des Bogenblocks (DD). Satz G erzwingt b≤49−7−2=40. Somit ergibt b≥41 volle K-Linearität schon einer isolierten additiven Fastebene, ohne Annahme über die Sternfamilien. Für den eigentlichen Stärke-5-Code ist D34 mit b≥36 die stärkere Schlussgrenze.

### 3.2 Welche Aussage würde einen Familienausschluss wirklich global machen?

[H] Selbst ein vollständig negativer André-Systemsatz liefert lediglich:
> Für jede der 1275 Fastebenen muss es wenigstens einen ihrer 49 Dreierschnitte geben, dessen volle Spreizung nicht André ist.

Die Hyperkanten solcher Nicht-André-Dreierschnitte müssen dann alle 1275 Paare der 51 Spalten überdecken. Ein Tripel überdeckt drei Paare; mindestens 425 unterschiedliche Nicht-André-Dreierschnitte wären nötig. Die Zahl ist rein kombinatorisch erreichbar (Steiner-Tripelsystem auf 51 Punkten, im kleinen Prüfer explizit erzeugt). Es gibt **keinen** Widerspruch aus dieser Anzahl oder aus der geringen Zahl der André-Typen! Sie zeigt vielmehr die genaue fehlende Brücke: entweder mindestens eine Fastebene ganz in André erzwingen, oder anders einen einzigen regulären/Hall-Stern, oder die drei (E)-Kandidaten an einem T gleichzeitig erzwingen.

[H/Ü] Diese Brücke muss die echte Stärke-5-Kopplung verwenden. Mit festem T kann der volle Code nach Satz G (Nr. 452) durch 48 sichtbare Matrizen σ_j und drei Folgen C^r_j∈M₂(F₇), r∈T, dargestellt werden: die j-te sichtbare Nullbedingung ist

    y = x σ_j + Σ_r t_r C^r_j.

Die drei Fastebenen sind t_s=0 (s≠r). Gemeinsamer Differenzentransport CT entsteht aus

    U^r_ij=(C^r_i−C^r_j)(σ_j−σ_i)^(-1).

Für R⊂T, |R|=k und verschiedene sichtbare Indizes i,j0,…,jk muss die k×k-Blockmatrix [U^r_ij_l−U^r_ij0] (r∈R, l=1,…,k) invertierbar sein. Blockgröße 2×2, also gewöhnlicher Rang 2k. (MR) k=1,2,3 plus echte Spreizdifferenzen sind exakt äquivalent zur MDS-Eigenschaft (Elimination der zwei Koordinaten x,y). Die bisherigen André-Sätze nutzen hauptsächlich k=1 innerhalb einer Fastebene, nicht die volle Stärke von k=2,3. Dies ist ein entscheidender Unterschied zwischen einer echten Familie dreier Fastebenen und drei unabhängig gecharteten lokalen Pseudo-Bögen.

## 4. Die drei kleinsten fehlenden Forschungseingänge, nach Aufwand

1. **(A) Homogene Halbierung + gemischter André-Abschluss.** (Ü/V) Die zwei laufenden Opus-Tests sind ein konkret abgegrenzter lokaler Eingriff. 407 §5 enthält die exakten Paarraumzahlen 850254 und 3370254 vor weiterer Kompression. Sie schließen zusammen mit H15 die reine Halbierung, und sogar s≤12, sofern sie negativ enden und 404/407 unabhängig halten. Der nächste eigene Angriff sollte dann *nicht* weitere homogene Tests duplizieren, sondern die Sättigung bei s=13/b=17 und die niedrig-alternativen Reste b=16–19 über gemeinsame Eigenachsen (KQ/AB, R⁺, H15) behandeln. Für s=16–30 bleibt zusätzlich die Anfangserzwingung (MP/DL für niedrige und hohe Typen gemeinsam). Mittlerer Aufwand; klare algebraische Normalform und kleine Misch-Lemmaziele. **A allein liefert keinen vollständigen additiven Ausschluss.**

2. **(B) Ein typfreies Körperblock-/Nahsternsargument unter voller Code-Kopplung.** (H/V) Ziel: Aus CT, MR(k=2,3), W und den zwei Lochkomponenten bei einem festen T folgt ein regulärer Teilspread mit ≥35 Linien irgendwo im Code, oder ein K-Block b≥36 in einer der 1275 Fastebenen. Sobald das gezeigt ist, endet die Kette mit D34. Eine schwächere nützliche Zwischenstufe wäre ein K-Block b≥33; §3.1 gibt dann drei eng beschränkte Lagen der Löcher ohne jede André-Annahme. MP/DL (Paar- und Tripelkarten) und R⁺ (Schnittpreis eines Außenträgers) sind Werkzeuge für die erste Stufe, aber ohne reguläre Eingangsblöcke garantieren sie bisher keine solche Nähe. H15 gilt nur am speziellen Dickson-Maximalbild, nicht für beliebige Außenspreizungen. Daher wäre dies eine **neue** typenfreie Dichteaussage, keine reine Anpassung von Konstanten. Alternativer Erfolg: jeden Nicht-André-Stern durch gekoppeltes (N3) direkt ausschließen oder aus mindestens einer Fastebene ausschließen; zusammen mit A genügt letztere Variante. Schwieriger als A, aber viel größerer Hebel. Die generischen 1339 Nicht-André-Typen sind keine kleine Restliste.

3. **(C) Direkte RA-Route als unabhängige Abkürzung, falls B scheitert.** (V) Statt Familienzugehörigkeit zu erzwingen, leite eine typfreie Kopplung der sechs linearen Lochtests (LL) aus MR(k=2,3)/W her, die ein Tripel mit drei erfolgreichen E-Tests liefert (oder ≥651 erfolgreiche Paare global). Dieser Satz würde A und B umgehen; Nr. 358/359/403/452 genügen dann vollständig. Nicht ausreichend: „mindestens ein E aus jedem Tripel“; beide Farben können auf allen Tripeln vorkommen. Nicht verwenden: das widerlegte M3 aus Nachtrag 380. Die bisherigen Versuche 380/385 scheitern an nicht zwingend überlappenden Defektpaarungen und fehlender gemeinsamer Quadrikidentität. Größter theoretischer Hebel, unklarster Beweisweg.

**Empfehlung:** Für das reine André-Zwischenziel A fertigstellen und unabhängig gegenlesen lassen. Parallel B als wirklich neues Hauptziel: die vorhandene Lücke zwischen lokalem (DD) und vollem (MR) mit einer klaren, typfreien Zielschwelle 35/36 angreifen. Die Literaturgrenze von höchstens 20 subregulären Typen spricht dagegen, die gesamte Kraft in weitere Reguluswechsel-Familien zu stecken. C ist die alternative, noch allgemeinere Route, nicht eine dritte zwingend zu beweisende Aussage nach A und B. Kein Kappenregister, kein Katalog-Volllauf.

## 5. Prüfstatus und Quellen

Gelesen am gepinnten Merge: [THEOREMS.md](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/THEOREMS.md) Nr. 358–360, 364, 403, 413, 416, 421, 427, 432, 452–454, 456; die oben verlinkten Texte sowie [STAERKE5_ANDRE3_DOT.md §§4–6](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/STAERKE5_ANDRE3_DOT.md), [STAERKE5_DICKSON15_DOT.md §3](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/STAERKE5_DICKSON15_DOT.md), [STAERKE5_DICKSON_ANFANG_DOT.md §§4–5](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/STAERKE5_DICKSON_ANFANG_DOT.md), [STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/1494e581be27ac8f81149eb63b09018335b6b57f/docs/fernziel/STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md). Die Literaturzahlen sind Ü, aus den bezeichneten Originalstellen bzw. Katalogberichten, keine neue Enumeration.

Eigene H: Kürzungszählung, Mantel- und Paarüberdeckungsreduktion, s≤12 und die gesättigte s=13-Lage (bedingt), D34, b=32-Ausschluss und Lochbilanz, Bogenanschluss an Nr. 413. Keine neue Gegenlese der C-Eingänge oder der großen Rechenprogramme; keine Behauptung zur Neuheit dieser elementaren Folgerungen.

Kleiner N-Prüfer im ZIP: rein kombinatorische Arithmetik, Normmengenorbits, scharfe Graph-Gegenproben (K_{25,26}, Steiner-Tripelsystem), Resttafeln und Abstandszahlen. Keine Durchrechnung eines tatsächlichen neuen MDS-Kandidaten. Die Referenzwerte sind zeitfrei. Der vollständige Lauf mit PYTHONSAFEPATH=1 sh run.sh endet mit Rückgabecode 0; alle Prüfsummen und die Referenzausgabe stimmen. POSIX-run.sh vergleicht mittels diff und sha256sum; keine Abhängigkeiten außer Python 3 und gängigen POSIX-Werkzeugen.
