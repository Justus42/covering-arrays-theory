Außerhalb der Stufen, ungeprüft, kein Status.

# Ein-Zeilen-Phantom: Parallelschnitte, Achsenstarrheit und Abstand

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Eigenständige Prosa, nicht unabhängig gegengelesen. Keine Repo-Änderung. Anschluss an den Viererschnitt-Test; kein neuer Repo-Lesestand.

| Aussage | Belegart | Grenze |
|---|---|---|
| Vier exakte Nichtphantom-Schnitte derselben Achse, die affine Nebenklassen eines gemeinsamen linearen Codes sind, zwingen die ganze Schicht in eine Prüfsummen-Hyperebene, die genau diese Achse auslässt. | hergeleitet | Primzahlpotenzen q ≥ 7; gemeinsamer linearer Code in den gewählten Alphabetkoordinaten |
| Zwei Achsen mit je vier solchen Schnitten sind unmöglich. | hergeleitet | Keine Aussage, dass eine solche Achse existiert |
| Zu jedem affinen exakten Referenzarray fehlen mindestens (q−4)·2^(q−3) seiner Zeilen. Auf mindestens q−1 Achsen sind je mindestens q−4 exakte Nichtphantom-Schnitte verändert. | hergeleitet | Exponentiell in q, aber o(q^(q−3)); kein Lemma Z |
| Für primes q ≥ 7 sind auch q−2 parallele Nichtphantom-Schnitte auf nur einer Achse unmöglich. | hergeleitet | Zusammenhangsbeweis nutzt die Primkörpereigenschaft |
| Eine einzige Vollträger-Prüfsummengleichung kann nicht alle Zeilen **und** das Phantom enthalten. | hergeleitet | Eigenständige Variante, keine allgemeine Linearitätsaussage |
| Prüfgraph für q=7 außerhalb der beiden Restklassen: nach 15 Kantenlöschungen bleiben alle 4.802 Knoten verbunden (zwei Testpunkte). | gerechnet | Nur Plausibilitätskontrolle, keine Suche nach Phantomschichten |

## 1. Modell

**Hergeleitet / Anschluss.** Sei q ≥ 7 eine Primzahlpotenz und S eine Schicht aus q^(q−2)+1 Zeilen in F_q^q. Jede Projektion auf q−2 Koordinaten enthält jedes Wort einmal und genau ein Wort doppelt. Das doppelte Wort ist in jeder Projektion die Projektion desselben x, und x fehlt in S. Die Eindeutigkeit dieses Phantomworts folgt aus der im Vorgängerbericht beschriebenen Verträglichkeit der Überschussmarginalen: Für jede beibehaltene Koordinate verbindet der Johnson-Graph die ausgelassenen Paare, und benachbarte Paare ergeben denselben Überschuss nach Projektion auf den gemeinsamen Schnitt. Ein Schnitt in Achse i mit Wert ungleich x_i ist damit exakt von Länge l=q−1 und Stärke l−2. Er enthält q^(l−2) verschiedene Wörter. S selbst ist ebenfalls einfach: Eine doppelte volle Zeile müsste in jeder Projektion auf das Phantomwort fallen und daher x sein.

## 2. Vier Nebenklassen erzwingen eine globale Gleichung

**Hergeleitet.** Auf einer Achse seien mindestens vier der exakten Nichtphantom-Schnitte Nebenklassen desselben linearen Codes C=ker H der Länge l, Dimension l−2 und Mindestabstand 3. H ist eine 2×l-Prüfmatrix mit paarweise unabhängigen Spalten h_j. Durch Löschen der Koordinate j projiziert eine Nebenklasse mit Syndrom s auf diejenige affine Hyperebene, deren Syndrom modulo F_q h_j gleich s modulo F_q h_j ist. Das ist eine Bijektion auf diese Hyperebene.

Zwei bekannte Schnitte dürfen in keiner der l Löschprojektionen zusammenfallen: Sonst wären q^(l−2)>1 Wörter doppelt, obwohl nur die Phantomprojektion doppelt sein darf. Ihre Syndrome sind verschieden und alle Differenzrichtungen meiden die l Spaltenrichtungen. Unter den q+1 Richtungen in F_q² bleiben genau zwei übrig. Drei nicht kollineare Punkte hätten drei Differenzrichtungen. Alle bekannten Syndrome liegen also auf einer affinen Geraden L, deren Richtung von jeder Spaltenrichtung verschieden ist.

Setze P=H⁻¹(L). Hat ein Wort w Syndrom außerhalb L, so liefern die Geraden von Hw zu mindestens vier bekannten Syndromen mindestens vier verschiedene Richtungen. Mindestens zwei davon sind Spaltenrichtungen. In den zugehörigen Löschprojektionen trifft w bereits belegte Wörter; da w selbst nicht zu den bekannten Schnitten gehört, müssen beide Treffer Phantomprojektionen sein. Gleichheit mit der Projektion des Phantoms nach zwei verschiedenen Einzellöschungen erzwingt w=x', wobei x' das in der Schnittachse punktierte Phantom ist.

**Hergeleitet.** Der einzige mögliche Ausreißer x' liegt tatsächlich nicht außerhalb P. Sei M die punktierte Zeilenmultimenge, und schreibe k=M(x'), falls x'∉P. Jede Einzellöschung bildet P bijektiv auf F_q^(l−1) ab. Sei w_j∈P der eindeutige Punkt, der nach Löschen von j dieselbe Projektion hat wie x'. Die w_j sind paarweise verschieden. Die j-te Marginale erzwingt M(w)=1 für w∈P außer w_j und M(w_j)=2−k. Durch Vergleich zweier Löschungen folgt k=1 und M=1_P+δ_x'. Der einzige Ausreißer müsste in einem exakten Nichtphantom-Schnitt sitzen, da x in S fehlt. Eine definierende affine lineare Form von P summiert sich auf einem exakten Schnitt zu null: konstante und lineare Beiträge verschwinden wegen der Schnittgröße und der gleichmäßigen eindimensionalen Marginalen (l≥6). Genau ein Ausreißer ist damit unmöglich. Also x'∈P und alle punktierten Zeilen liegen in P. Die zurückgehobene Hyperebene lässt die gewählte Achse aus; auf den übrigen Koordinaten sind ihre Koeffizienten ungleich null, weil die Richtung von L keine Spaltenrichtung ist.

## 3. Zwei Achsen und eine quantitative Zahl

**Hergeleitet.** Für zwei verschiedene Schnittachsen haben die beiden Gleichungen verschiedene Träger, also unabhängige Normalen. Ihr gemeinsamer affiner Lösungsraum enthält nur q^(q−2) Wörter. S hat q^(q−2)+1 verschiedene Wörter. Somit kann höchstens **eine** Achse vier exakte Schnitte vom gemeinsamen Nebenklassentyp besitzen. Es wird nicht verlangt, dass die beiden hypothetischen Codes aus demselben Referenzarray kommen.

**Hergeleitet.** Sei A ein beliebiges affines exaktes Referenzarray der Länge q und Stärke q−2 über F_q. Für jede Achse sind seine q Schnitte affine Nebenklassen eines gemeinsamen linearen Codes von Länge l und Abstand 3. Falls auf einer Achse vier Nichtphantom-Schnitte von S zeilengleich mit A sind, gilt dort §2. Auf daher mindestens q−1 Achsen stimmen höchstens drei der jeweiligen q−1 Nichtphantom-Schnitte mit A überein; mindestens q−4 sind verändert.

**Hergeleitet.** Zwei verschiedene exakte Schnitte der Stärke t=l−2 unterscheiden sich in wenigstens 2^t Zeilen **je Richtung**. Elementarer Beweis: Ihre Differenz ist eine nichtnull ganzzahlige Tabelle mit verschwindenden Marginalen auf bis zu t Koordinaten. Für t=0 folgt positive Masse ≥1 aus Gesamtsumme null. Für t>0 wähle eine Koordinate, die den Träger tatsächlich trennt (es gibt mindestens zwei Trägerpunkte). Mindestens zwei ihrer Schnitte sind nichtnull und haben jeweils verschwindende Marginalen bis t−1. Die positiven Massen addieren sich; Induktion liefert 2^t. Für binäre [t]-Trades ist das Standard, siehe [Ghorbani–Kamali–Khosrovshahi–Krotov](https://arxiv.org/abs/1810.02296); hier gilt dieselbe Rechnung alphabetunabhängig.

Auf einer der mindestens q−1 Achsen sind die veränderten Nichtphantom-Schnitte disjunkt. Daher
\[
|A\setminus S|\ \ge\ (q-4)\,2^{q-3}.
\]
Nicht über alle Achsen aufsummieren: Dasselbe fehlende Wort kann auf vielen Achsen auftreten. Die Zahl vergleicht S mit einem **festen affinen exakten** A, nicht mit beliebigen oder achsenweise wechselnden nichtlinearen Sollmodellen.

## 4. Der Ein-Achsen-Ausschluss mit q−2 bekannten Schnitten

**Hergeleitet.** Sei nun q prim. Unter q−2 bekannten Nebenklassen liefert §2 die Hyperebene P. Da P bei jeder Einzellöschung bijektiv projiziert, ist die projizierte Multimenge genau P plus eine zweite Kopie von x'. Nur zwei Klassen von P in Richtung der Syndromgeraden L sind noch unvergeben. Sitzt x' in einer dieser Restklassen, können seine beiden Kopien nur in den beiden freien Schnitten sitzen. Das ist unmöglich: Der Phantomschnitt enthält x' nicht und der einzige übrige exakte Schnitt erlaubt keine Doppelzeile.

**Hergeleitet.** Liegt x' in einer bekannten Klasse, muss seine zweite Kopie in den einzigen übrigen exakten Schnitt. Normalisiere P durch Translation und Koordinatenskalierung zu Σw_j=0. Die zwei Restklassen A₀,A₁ sind Niveaus einer zweiten Form f(w)=Σ t_jw_j mit paarweise verschiedenen t_j. Verbinde die beiden Klassen bei Hamming-Abstand 2, außer auf Zweiflächen durch x'. Auf jeder verbleibenden Kante müssen die Enden verschiedenen freien Schnitten gehören, da höchstens auf Phantomfasern eine Projektion doppelt auftreten darf. Der volle Graph ist zusammenhängend: Für Niveauunterschied δ≠0 sei v_ij der eindeutige Schritt auf i,j mit f(v_ij)=δ und Σv_ij=0. Die v_1j bilden eine Basis von P. Die Differenzen v_1j−v_12 erzeugen als Vektorraum ker(f|P), und über dem Primkörper auch als additive Gruppe. Durch Zweischrittwege werden diese Differenzen realisiert.

Jede gelöschte Kante a,b=a+v_ij ist ersetzbar. Wähle zwei verschiedene Schritte v,w mit Niveauzuwachs δ, deren Träger ganz außerhalb {i,j} liegen (dort stehen mindestens drei Koordinaten zur Verfügung). Verwende den Weg
\[
 a,\ a+v,\ a+v-w,\ b+v-w,\ b-w,\ b.
\]
Weil x' in P liegt, unterscheiden sich a und b von x' in genau zwei Koordinaten, nämlich i,j. Alle inneren Wegpunkte unterscheiden sich zusätzlich außerhalb {i,j} von x'. Daher liegt keine Kante dieses Weges auf einer Zweifläche durch x'. Der verbleibende Graph ist zusammenhängend. Seine Zweifärbung ist bis auf Tausch eindeutig und belegt den exakten freien Schnitt bereits mit q^(l−2) Wörtern. Die zusätzliche Kopie von x' hat keinen Platz.

**Gerechnet.** Plausibilitätscheck des Graphen bei q=7, l=6, t_j=0,…,5 und Restzuständen f=0,1. Je 2.401 Knoten pro Klasse. Für den Punkt (5,2,0,0,0,0) in P mit f=2 wurden 15 Kanten gestrichen, alle 4.802 Knoten blieben verbunden. Dasselbe ergab der separate Check für den Punkt (1,0,0,0,0,0) außerhalb P (dieser Punkt ist im Satz schon nach §2 ausgeschlossen). Nicht alle Phantomlagen wurden enumeriert; das erledigt der Wegbeweis, nicht das Programm.

## 5. Vollträger-Prüfsumme: Fourier-Test in der vollen Dimension

**Hergeleitet.** Gäbe es eine affine lineare Gleichung mit lauter nichtnull Koeffizienten, die S und x enthält, normalisiere ihre Hyperebene H zu Σw_j=0 (jetzt **q**, nicht q−1 Koordinaten). Die signierte Tabelle g=1_S−δ_x auf H hat auf jeder Geraden in Richtung e_i−e_j die Summe 1. Für ein nichttriviales additives Zeichen von H, dargestellt durch eine Frequenz α∈F_q^q modulo Konstantenvektoren, kann der Fourier-Koeffizient nur ungleich null sein, wenn alle α_i verschieden sind. Denn bei α_i=α_j ist das Zeichen auf der betreffenden Richtung trivial, und die konstanten Geradensummen lassen nur den trivialen Koeffizienten übrig. Das gilt auch über Erweiterungskörpern, mit Spurzeichen: Für α_i≠α_j ist die Paarung auf dem ganzen F_q-Parameter nichttrivial.

Bei q Koordinaten sind die α_i dann eine Permutation des Körpers, also Σα_i=0. Alle zugelassenen Zeichen sind deshalb invariant unter Verschiebung um jeden Vielfachen des Einsvektors, der in H liegt. Das macht g invariant unter diesen Verschiebungen. Der einzige negative Wert bei x könnte folglich nicht allein stehen. Widerspruch. Dasselbe Argument verbietet eine negative Stelle für jede ganzzahlige signierte Tabelle mit denselben Geradensummen und negativer Gesamtmasse kleiner als q.

**Offen.** §5 setzt voraus, dass die Gleichung sowohl die Zeilen als auch die Korrekturwörter enthält. Die in §2 erzwungene Gleichung hat gerade **keinen** Vollträger und wird daher nicht von §5 ausgeschlossen.

## 6. Folgerung für Nr. 275 / Lemma Z

**Offen.** Das Ein-Zeilen-Phantom auf der vollen Diagonale ist für q≥7 nicht allgemein ausgeschlossen. Der neue Abstand misst Änderungen gegenüber einer affinen Referenz; er ist nicht die Zahl zusätzlicher Zeilen. Insbesondere liegt (q−4)·2^(q−3) weit unter der für die Stabilitätsbrücke relevanten Zeilenskala q^(q−3). Nichtlineare Nachbarschnitte und größere Überschüsse bleiben offen. Der tragfähige nächste Test wäre ein **Stabilitätssatz für viele fast parallele Schnitte**, der Gleichheit der Schnitte in §2 durch kontrollierte Abweichung ersetzt, oder eine Schranke für negative Stellen in mehreren gekoppelten Prüfsummenmodellen. Keine weiteren isolierten Viererschnitt-Suchen nötig.

