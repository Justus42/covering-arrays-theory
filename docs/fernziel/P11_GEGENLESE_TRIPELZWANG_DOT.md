# Gegenlese Tripelzwang und Abgleich Lazebnik–Thomason

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert), 22.12.2026. Lesestand: `covering-arrays-theory/main`, Merge #645, `ce3474b5bdb27351e624583b88d5e457960a08c3`. Repo ausschließlich gelesen. Grundlage: `docs/fernziel/P11_TRIPELZWANG_FABLE.md`, `P11_GEGENLESE_FOLGEN_348_DOT.md` K6, `GDR_LITERATURWACHE_P11_ELATION.pdf` und Nachträge 178/180 in `R3_TQ_ABNAHME_2_CLAUDE.md`.

## Teil 1 – Urteil

| Gegenstand | Urteil | Belegart und Geltungsbereich |
|---|---|---|
| Satz T.1 (§2), MDS-Kriterium | trägt mit Präzisierung K1 | Handbeweis für alle angegebenen p,t,n; die Äquivalenz betrifft **Existenz** eines kurzen Differenzwortes, nicht jedes Wort desselben Syndroms. |
| Lemma Q (§2) | trägt, K2 | Handbeweis über dem Primkörper; Polynomgrad ≤p−1. |
| Satz T.2–3 (§2), Zyklenkriterium | trägt mit Präzisierung K2 | Handbeweis; MDS garantiert die dritte paarweise Bijektion. |
| Satz 5E (§3), Fünfeck-Familie | trägt mit Präzisierung K3/K4 | Handbeweis für jedes prime p≡1 mod 5; eigene vollständige OA- und Isotopieprüfungen für p=11 und 31. |
| Lemma 0 (§1), Reduktion aus Z_s und Nr. 349 | trägt mit Präzisierung K5 | Handbeweis relativ zu Nr. 349, 4≤t≤7. Z_3(11,6) **oder** Z_4(11,6) genügt; beide sind offen. |
| §4, Nachrechnung (p=13, (7,3)) und Familie | trägt im nachgerechneten Umfang, K6 | Originalcode und unabhängiges Differenzmengenverfahren verglichen; Detailprotokoll unten. p=13 zusätzlich alle 208 nichtlinearen Listen roh geprüft; keine Wiederholung aller früheren Klassifikationen. |
| Lemma N, §5 | trägt, K7 | Handbeweis für ganze Nebenklassenfamilie. |
| Eindeutigkeit der sechsten Spalte und keine siebte, §5 | trägt, K8 | Eigenständige exakte Bitmaskenrechnung, vollständig über die drei expliziten Wortorbits; 33 Netze, 1 Zerlegung; im erweiterten Code bereits kein Netz durch das Nullwort. |
| Satz R und Folgerungen, §6 | trägt mit Präzisierungen K9–K10 | Handbeweis, bedingte Moorhouse-Folgerungen klar abgrenzen. Gram-Identität schon bei Peeters 1993. |
| Abgleich LT 2004 gegen K6 meiner früheren Gegenlese | trägt; kein Widerspruch, K11 | Original gelesen und eigene vollständige Orthomorphismengraph-Rechnung. max2=3 entspricht maximal K=6, nicht K=3. |
| Literatur: Priorität Fünfeck / zyklenfreier (5,p³,3)-Code | offen / nicht gefunden, K12 | Kurze gezielte Literaturwache; keine Neuheitsgarantie. |

**Gesamturteil:** Die angefragten zentralen Sätze tragen. Satz R ist ein elementares Rangkorollar bekannter Gram-Rechnungen und sollte nicht als neuer zentraler Satz verkauft werden. Satz 5E ist dagegen ein substanzielles Gegenmodell zur lokalen Zwangshoffnung; seine Existenz und das eindeutig einzige Aufsteigen bei p=11 sind in dieser Gegenlese unabhängig nachgerechnet. Der GDR-Abgleich ist vollständig aufgelöst. Die ungelöste Stufe ist weiterhin sechs Spalten, nicht die schon entschiedene Fünfeckfrage.

### A. Handbeweise und Rechnung

**K1 – Satz T.1, §2 (Präzisierung des Quantors).** Sei H eine r×n-Prüfmatrix mit jeder r-Menge unabhängig und r=n−t+1. Sie ist surjektiv; U=ker H hat Dimension t−1 und Mindestabstand r+1. Aus |S|=p folgt |C|=p^t. Bei verschiedenen Syndromen s,s′ gilt:

*Es existieren Wörter c,c′ mit diesen Syndromen und Abstand ≤r−1 genau dann, wenn s−s′ in einem Aufspann von r−1 Spalten von H liegt.*

Richtung hin: Unterstützung des Differenzwortes (bis r−1) ergänzen. Rückrichtung: Wähle eine Koeffizientendarstellung e des Syndromunterschieds auf T, wähle irgendein Urbild c′ von s′ und setze c=c′+e. Das beliebig vorab gewählte Paar c,c′ braucht nicht kurz zu sein; diesen Satz im Original entsprechend ändern. Da der Aufspann von T Kodimension eins hat, ist das Verbot genau Injektivität von λ_T auf S. Der Beweis verarbeitet auch kurze Differenzen innerhalb einer Nebenklasse (dort bereits durch U ausgeschlossen). Singleton liefert dann d=r, nicht bloß d≥r.

**K2 – Lemma Q, Satz T.2–3 (Ausarbeitung, kein Ergebnisfehler).** Bei unterschiedlichen x,x₀ haben beide Differenzpolynome in y wirklich die behaupteten Grade: Der jeweilige führende Koeffizient bleibt ungleich null, denn e,e′ liegen in 1,…,p−1 und ψ ist injektiv. Nach Subtraktion sind die Grade höchstens p−2; die Gleichheit für alle F_p-Werte ist somit eine Polynomidentität. Gleichheit der Grade und der Leitkoeffizienten gibt genau ψ(x)=ψ(x₀)+(b_e/c_e)(x₀−x). Die Primzahlbedingung ist entscheidend; über Erweiterungskörpern funktioniert dieselbe Ableitung nicht allgemein.

Im Zweierschnitt sind I fest (t−2 Spalten), J frei (r+1). Die Standprojektion U→F_p^I ist surjektiv, weil U linear MDS ist; daher ist der affine Vertreter c₀(s) für **jedes** s∈S verfügbar. Das auf I verschwindende U hat Dimension eins, und der erzeugende u hat keine weitere Nullkoordinate (sonst hätte er zu kleines Gewicht). Die Funktionaldifferenz c_j/u_j−c_k/u_k löscht u aus. Ergänzung auf I gelingt, weil der verbleibende Funktionalwert über U→F_p^I faktorisiert. Damit liegen μ_jk und μ_jl in der zweidimensionalen Annullatorebene der r−2 übrigen freien Spalten und sind unabhängig (auswerten an g_l). Teil T.1 garantiert, dass μ_jk auf S bijektiv ist. Im Diagramm y,y−x,y−ψ(x) ist auch ψ−id bijektiv, weil das Tripel tatsächlich ein 3-Netz ist. Ist ψ affin, hat seine Steigung daher weder 0 noch 1; durch lineare Symbolumbenennung ist das Tripel zyklisch. Umgekehrt liefert jede Isotopie zu Z_p drei bijektive Funktionen mit additiver Gleichung; Q erzwingt ψ affin. Der gesuchte nichtnullige Annullator existiert genau dann, wenn ⟨S−S⟩+⟨g_T′⟩ einen echten Unterraum bildet. Für T.3 jede (r−2)-Menge zu r+1 freien Spalten ergänzen. Der Zusatzcount C(t+1,3)·p^{t−2} stimmt: n−(r−2)=t+1. Bei r=3 bedeutet die Aussage präzise, dass S nicht in einer affinen 2-Ebene mit Richtungsraum enthaltend irgendein g_m liegt.

**K3 – Satz 5E, §3 (Handbeweis).** Bei primem p≡1 mod 5 ist p ungerade und damit ≡1 mod 10. Das Element ζ der Ordnung 5 ist ein Quadrat. Die fünf g_i sind verschiedene Punkte auf der nichtentarteten Konik xy=z²; Schnitt mit einer projektiven Geraden hat höchstens zwei Punkte. Die Ebene durch g_i,g_j schneidet z=0 im Vektor g_i−g_j, dessen Steigung genau −ζ^{−i−j} ist. Die fünf Exponenten mod 5 treten unter den zehn ungeordneten Paaren jeweils zweimal auf (für jede Summe mod 5 gibt es zwei Paare verschiedener Indizes). Alle Sekantenrichtungen gehören also zu −Quadrate. S hat 1+(p−1)/2+(p−1)/2=p Punkte. Differenzen innerhalb einer der Achsen bestimmen 0 bzw. ∞; zwischen den Achsen bestimmen sie −n/s mit n Nichtquadrat und s Quadrat. Keine dieser Richtungen ist eine der Sekantenrichtungen −ζ^j. Das beweist T.1. Die Differenzen spannen genau z=0; jeder g_i hat dritte Koordinate 1. Somit gilt T.3 für jede Spalte. Die Aussage ist über beliebigen äquivalenten Symbolbenennungen invariant: Ein linearer MDS-Code hätte in jedem Zweierschnitt nur zyklische Tripel. 5E liefert daher sogar Codes, die **nicht zu linear** äquivalent sind, nicht bloß nichtlineare Wortlisten.

Eigene rohe Prüfung (Anhang C1): Ich habe sämtliche Wörter aus den Gleichungen neu erzeugt und alle Dreierprojektionen **ohne** Satz T als Mengen verglichen. Jede Zweierschicht und jede Tripelprojektion wurde zum lateinischen Quadrat gelesen. Für die Isotopie: Bei einer Latin square row permutation r_x, normalisiere nach r₀ durch r_x∘r₀⁻¹ auf der Symbolmenge. Ein zyklisches Quadrat ergibt eine Menge von p Elementen eines regulären zyklischen Permutationsgruppe (Konjugation/Zeilen- und Spaltenumbenennung ändern das nicht). Umgekehrt ist eine solche Menge durch Beschriftung der regulären Wirkung das zyklische Quadrat. Da p prim ist, genügt der Test, ob die p Potenzen eines beliebigen Nichtidentitätselements genau diese Zeilenmenge bilden.

| p | Länge | Wörter | OA(3) | zyklisch / gesamt (eigener Test) |
|---:|---:|---:|---|---:|
| 11 | 5 | 1 331 | ja | 0 / 220 |
| 11 | 6 (Zusatzzelle A+B) | 1 331 | ja | 440 / 660 |
| 31 | 5 | 29 791 | ja | 0 / 620 |

**K4 – Rang der 4-Netze und Nebenbehauptungen (Präzisierung).** Die lineare Abhängigkeit dreier Funktionaldifferenzen auf der Ebene von S liefert mindestens eine nichtkonstante additive Relation auf höchstens vier Klassen (alle vier tatsächlich beteiligt, weil kein zyklisches Dreiernetz). Sie liefert für sich nicht *höchstens eine*. Die Behauptung „genau eine“ sollte für p=11 auf die nachgerechnete Rangzahl 40 bei nominal freiem Rang 41 gestützt werden. Eigenständiger Gaußtest (Anhang C5) an allen 55 Schichten ergibt tatsächlich {40:55}. Die Gleichheit wird in 5E nicht benötigt. Der Vergleichscode C_θ hat MDS genau unter den genannten Bedingungen: Bei einer bekannten 1., 2. bzw. 3. Eingabekoordinate und den beiden Funktionswerten muss θ−β id bijektiv sein, β−1≠0 sein bzw. θ−id bijektiv sein; bei zwei bekannten Inputs sind θ und β≠0 die übrigen Bedingungen, die restlichen Informationsmengen sind sofort invertierbar. Der Vergleichscode ist nicht die zyklenfreie Familie.

**K5 – Lemma 0, §1 und Abgrenzung (Präzisierung).** Fixiere t−s Spalten des hypothetischen (13,11^t,14−t)-MDS-Codes, dann bleiben 13−t+s Spalten und 11^s Wörter. Die MDS-Eigenschaft ist in jeder weiteren der s Projektionen erhalten. Punktierung auf n≥s Spalten erhalten Größe und die s-fache Bijektivität. Ein Zweierschnitt des punktierten Codes ist die Projektion eines Zweierschnittes des Ausgangscodes (insgesamt fixiert: t−s+s−2=t−2). Ein zyklisches Tripel bleibt dabei dasselbe Tripel. Nr. 349 schließt es aus. Die Aufwärtsmonotonien folgen genauso. Für alle vier t=4,…,7 reicht Z_3(11,n) mit n≤9 oder Z_4(11,n) mit n≤10; insbesondere je die Stufe sechs. Sechs ist die **erste offene Stufe**, nicht die einzig mögliche hinreichende Aussage. Das Gegenmodell mit fünf Spalten widerlegt Z_3(11,5), nicht Z_3(11,6) und nicht Lemma Z im CA-Fernziel. Die Beziehung zwischen Z_3(11,12) und Laguerre-Ebenen benötigt zusätzlich die anderswo zitierten geometrischen Sätze; diese Äquivalenz ist für Lemma 0 nicht nötig und wird hier nicht neu gegengelesen.

Kalibrierung ist auch literarisch abgesichert: Kokkala–Krotov–Östergård, [On the Classification of MDS Codes, IEEE TIT 2015](https://arxiv.org/abs/1411.5822), weisen die Linearäquivalenz für q=5,7, Dimension ≥3 und Abstand ≥3 nach. Das beinhaltet (5,p³,3) und liefert das behauptete Z_3(p,5). „Linear“ dort und hier immer als *äquivalent zu linear* verstehen.

**K6 – §4: Nachrechnung und Vollständigkeit des Geltungsbereichs.** Die Datei-Hashes in SHA256SUMS stimmen nach Wiedererzeugung der beiden Wortlisten (11/11). Ich habe den originalen unabhängigen Zählweg gegenprobe.py um die gewünschten Parameter ergänzt, ohne seine Suchfunktion zu ändern: Die verbotene Differenzmenge ist H(e) für e mit Gewicht ≤n−t; zulässige p-Mengen mit 0 entsprechen vollständigen Teilgraphen auf den restlichen p−1 Punkten. Vergleich gegen nebenklassen.c, das die Funktionalbedingung testet. Die volle vorherige (6,4)-Suche mit 1548 Bögen und die anderen p=5,7,11-Fälle habe ich nicht noch einmal vollständig nachlaufen lassen. Für deren Reduktion: Die Projektivität eines [n,2]-MDS-Codes ist durch ein n-Set in PG(1,p) gegeben; bei r=3 und sechs Spalten bilden die ersten vier Punkte eines Bogens einen projektiven Rahmen, so ist die normierte Bogenaufzählung vollständig. Die Klassifikation setzt **U linear** und die volle Translationengröße voraus.

Ergänzte Gegenprobe (vollständig gelaufen):

| p | (n,t), Repräsentant | alle normalisierten S (Gegenprobe / Original) | davon Geraden |
|---:|---|---:|---:|
| 13 | (5,3), (0,1,2,3,4) | 229 / 229 | 73 |
| 13 | (5,3), (0,1,2,3,5) | 125 / 125 | 73 |
| 13 | (5,3), (0,1,2,4,5) | 73 / 73 | 73 |
| 11 | (7,3), (0,1,2,3,4,5,6) | 127 / 127 | 127 |
| 11 | (7,3), (0,1,2,3,4,5,8) | 138 / 138 | 138 |

Alle fünf Vergleiche OK. Die p=13-Mehrmengen (156 und 52) sowie die Abwesenheit nichtlinearer S in den beiden (7,3)-Klassen sind damit in einer zweiten Suchformulierung nachgerechnet.

Die Folgerung F beschränkt nur diese Nebenklassenfamilie: Eine lineare Translationengruppe der Ordnung 11^{t−1} ist nach Symbolnormalisierung ein (t−1)-dimensionaler Unterraum. Ist U nicht MDS, enthält sie wegen d(C)=r ein Wort mit genau t−1 Nullkoordinaten, daraus im Zweierschnitt eine nichttriviale Translation, die eine verbleibende Spalte festhält. Daraus entsteht ein zyklisches Tripel (die benutzte Astra-Lemma-Kette). Ist U MDS, bleibt die Familie bei Schichtung/Punktierung in den genannten Zielformaten erhalten. Das liefert die Reduktion in F; für p=11 habe ich die 22 normalisierten S zusätzlich an der tatsächlichen Fünfeck-Prüfmatrix abgeglichen (Anhang C6). Keine Klassifikation nichttranslationsinvarianter kurzer Codes. Die p=13-Gegenprobe zählt **Gesamt-S und Geraden**. Zusätzlich habe ich sämtliche vom C-Programm ausgegebenen 208 nichtlinearen S bei p=13 mit dem rohen Tripelprüfer C1 überprüft (Anhang C7, Code-Wortlisten aus der geprüften Repo-Hilfsfunktion F.code_from). Aus jeder Wortliste wurden alle 3-Projektionen und alle 260 Tripel geprüft, ohne das Zyklenkriterium T.3:

- Repräsentant (0,1,2,3,4): 156 Codes mit je 52 zyklischen Tripeln.
- Repräsentant (0,1,2,3,5): 26 Codes mit null, 26 mit je 52 zyklischen Tripeln.
- Repräsentant (0,1,2,4,5): keine nichtlinearen S.

Damit ist auch die Zahl 26 zyklenfreier **normalisierter Mengen** (keine 26 Isomorphieklassen) durch einen rohen Test nachgerechnet. Für p=11 liefert C6 sogar an der H-Matrix des Fünfecks exakt die 22 nichtlinearen S als Mengen: Die 11 Translationen um einen Punkt aus S, jeweils für den Skalar 1 und 2 (Nichtquadrat), sind genau die gefundenen Mengen. Der unabhängige Gegenprobenzähler bestätigt 65 insgesamt, 43 Geraden. Weil es laut den vollständig gezählten zwei PGL(2,11)-Klassen nur eine mit nichtlinearen S gibt, ist das zugleich der behauptete Äquivalenzschluss. Alternativ sieht man, dass der Zeilenraum von (ζ^{2i},ζ^{-2i}) der Kern von H ist; projektive Spaltenverhältnisse sind die fünften Einheitswurzeln.

**K7 – Lemma N und neues Tripelbild, §5 (trägt).** Nebenklassen sind echte Abstandsblöcke: Zwei Wörter derselben Nebenklasse haben Abstand ≥r+1, andere haben ≥r und gewinnen ein weiteres verschiedenes Symbol. Die erweiterte Dimension bleibt t; Singleton gibt d=r+1. Im Fünfeck-Code ist A+B auf den p Syndromen bijektiv (Quadrate, Nichtquadrate, 0). In den Ableitungen an der zusätzlichen Spalte bleiben die affinen Nebenklassen, also 11 lineare 5-Netze mit insgesamt 110 zyklischen Tripeln. Bei Fixierung einer alten Spalte enthält die Ableitung je Syndrom eine affine Gerade mit nichtnulligen Richtungswerten auf allen übrigen alten Stellen. Ein Tripel mit neuer Spalte und zwei alten Stellen ist nach Skalieren und Relabeln von s von der Form (s,τ,τ+ψ(s)) mit ψ bijektiv (OA-Bedingung), also zyklisch. In 5·11 Ableitungen sind das 6 Tripel je Ableitung, zusammen 330. Alte Tripel bleiben nach Punktieren dieselben und nichtzyklisch. Zusammen 440 von 660. Das erklärt den obigen unabhängigen Ausgabecount.

**K8 – Eindeutigkeit der sechsten Spalte: unabhängige Vollrechnung.** Eine neue Spalte ist bis auf Umbenennen ihrer Symbole äquivalent zu einer Partition der 1 331 Zeilen in elf Netze der Größe 121. Jedes Netz deckt jede Paarbelegung genau einmal ab. Anhang C2 implementiert Algorithmus X mit Integer-Bitmasken (keine Dancing Links und keine Datenübernahme aus aufstieg.c). Bei Auswahl eines Wortes werden alle Wörter, die eine schon belegte Paarbelegung teilen, aus den Kandidaten entfernt. Gebraucht wird diejenige noch leere Paarzelle mit der kleinsten aktuellen Kandidatenzahl; über sämtliche Kandidaten wird verzweigt. Alle Paare müssen genau einmal getroffen sein, daher ist die Rekursion vollständig und endet genau bei Netzen.

Eine Vollrechnung durch jedes Wort ist nicht notwendig. Die Automorphismen w ↦ a·w+u, a ein von null verschiedenes Quadrat, u∈ker H, erhalten C. Die drei Wortorbits sind das Nullsyndrom, die nichtnulligen A-Quadratsyndrome und die B-Nichtquadratsyndrome; ausdrücklich: Quadrat-Skalierung wirkt transitiv auf jeder der beiden Nichtnullmengen, und Translationen in ker H regulär innerhalb jeder Nebenklasse. Das Programm bestimmt in jedem Orbit ein Repräsentantenwort und rechnet **alle** Netze durch dieses Wort aus. Es setzt anschließend alle diese Netze mit den konkreten Automorphismen auf jedes andere Wort um und dedupliziert. Jede ausgegebene 121er-Menge wird roh auf alle zehn Paarprojektionen geprüft. Damit ist die Vereinfachung kein zufälliger Stichprobentest.

Eigene Ausgabe:

```
root 0 (0, 0, 0, 0, 0) nets 13 nodes 2444
root 1 (0, 0, 1, 7, 3) nets 2 nodes 922
root 2 (0, 0, 2, 1, 8) nets 2 nodes 915
all nets 33 incidence histogram {2: 1210, 13: 121}
partitions 1
ext agrees with unique partition by syndrome; OA(3) checked
root 0 (0, 0, 0, 0, 0, 0) nets 0 nodes 116
```

Die exakte zweite Überdeckung der 1 331 Wörter durch die 33 Netze hat genau eine Lösung; jede Klasse ist ein Syndrom, somit ist die neue Spalte A+B bis auf Symbolpermutation eindeutig. Die direkt konstruierte Erweiterung ist erneut OA(3)-geprüft. Für eine siebte Spalte müsste auch das Nullwort in einem Netz liegen; Algorithmus X für dieses eine Wort ist vollständig und liefert null. Gegenüber Fables eigenem zweiten Programm (das nur ausgewählte Wörter zählte) ist dies ein Vollständigkeitsnachweis für die sechste Spalte. Lauf ca. 0,32 s, reine Standardbibliothek. Keine Deckelung der Lösungszahl.

**K9 – Satz R, §6 (trägt; Gleichheit der Gram-Ränge ausschreiben).** Schreibe M für p²×kp, Spaltenraum W mit d=dim W. Über F_p ist M^T M=(J_k−I_k)⊗J_p. Der Rang von J_p ist eins, der von J_k−I_k ist k, außer wenn k−1=0 in F_p, dann k−1: Jeder Kernvektor ist konstant und die genannte Kongruenz entscheidet. Das gilt auch bei p=2 und k=1. Für jede Matrix M stellt M^TM die bilineare Punkt-Skalarproduktform auf W auf einem erzeugenden System dar; ihr Rang ist **genau** d−dim(W∩W^⊥). Äquivalent direkt Sylvesters Rangungleichung rank(M^TM)≥2d−p². Somit folgt d≤⌊(p²+k−ε)/2⌋ mit ε=1 für k≡1 mod p, sonst 0. Die Rechnung verlangt keine Desargues-Annahme und funktioniert sogar für Netze der Ordnung q mit p|q, wenn p² durch q² und J_p durch J_q ersetzt werden.

Für ein k-Netz ist der Relationenraum modulo den k−1 konstanten Relationen k(p−1)+1−d-dimensional. Die Tabelle p=11 ergibt bei k=7,…,11 tatsächlich jeweils mindestens 7,17,26,36,45. Ein nichttrivialer Relationsvektor mit höchstens zwei Stützklassen ist durch Paarbijektivität unmöglich. Bei drei Stützklassen erzwingt eine nichtkonstante additive Relation über F_p ein zyklisches Tripel, wie auch Moorhouse 2006 §1 und §6: Elementarer Beweis durch Häufigkeiten. Wenn f in f(x)+g(y)+h(L(x,y))=0 nichtkonstant ist, ist bei festem x die Häufigkeitsverteilung von h eine Translation und Spiegelung der von g; zwei verschiedene x-Werte erzwingen Invarianz unter einer Nichtnulltranslation von F_p. Also hat jede F_p-Faser Größe eins, g und h sind bijektiv. Dasselbe mit vertauschten Rollen liefert f bijektiv. Somit ist das Tripel isotop zur Addition. Nr. 349 schließt dies aus.

**K10 – Folgerungen des Rangsatzes (trägt unter angegebener Bedingung).** Moorhouses conjecture der Rangzunahme (bei Ordnung p) liefert aus nichtzyklischem 3-Netz den unteren Rang kp−C(k,2)+1. Vergleich mit R: Ungerundet ist die Differenz zur Obergrenze (2−(p−k)²)/2; bei p=11 tritt der Widerspruch genau für k=10,11,12 ein (die verschärfte Schranke für k=12 bleibt konsistent damit). In den Zweierschnitten k=15−t werden so **bedingt** t=4,5 ausgeschlossen, nicht 6,7. Die Proposition „jedes zyklenfreie 8-Netz hat Rang ≥65“ steht zur R-Obergrenze 64 im Widerspruch und würde daher unbedingt die vier Zellen erschließen, falls bewiesen. Die bereits bekannten Fünfeck-Schnitte zeigen, warum additive Relationen allein noch kein Tripel erzwingen.

Der Zusatz zu Stärke 4 trägt ebenfalls: Über Q zerfallen Paarfunktionen eindeutig in Konstanten, zentrierte Einzelkoordinatenfunktionen und zentrierte zweifache Interaktionen; paarweise orthogonal durch die Stärke 4. Deshalb Rang 1+n(p−1)+C(n,2)(p−1)². Modulo p ist die Gram-Blockmatrix auf Paar-Indikatoren Null, wenn die Spaltenpaare überlappen (einschließlich inkompatibler Belegungen); bei disjunkten Paaren ist jeder Eintrag 1. Also Disjunktheitsmatrix der Spaltenpaare tensoriert J_{p²}, deren Rang höchstens C(n,2). Derselbe Sylvester-Schluss ergibt die angegebene Obergrenze. Original rang.py ist nachgelaufen (mit explizitem PYTHONPATH für PYTHONSAFEPATH), sämtliche 66 Ausgabezeilen sind bytegleich zum Abschnitt in output.txt. Die Tabellenspalte „erzwungene Relationen“ meint zusätzliche Relationen gegenüber dem rationalen Rang. Für p=11,n=13 etwa 7931−7359=572; keine Inkonsistenz mit der bekannten Größe bei n=12.

### B. K11 – Abgleich mit Lazebnik–Thomason (vollständig aufgelöst)

Primärquelle: F. Lazebnik und A. Thomason, *Orthomorphisms and the Construction of Projective Planes*, Math. Comp. 73 (2004), 1547–1557; [Autorenfassung](https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/3/7714/files/2022/02/thomlazB.pdf), §§2.3,3,4, Table 1, §4.1 (PDF-S.5–7; insbesondere S.6). GDR-PDF §§2.1–2.2 und Nachtrag 180, K1 ebenfalls gelesen.

**Die Größen sind verschieden, aber entsprechen exakt.** In meinem früheren K6 war K der **gesamte Netzgrad**. Das normierte translationsinvariante Netz hat die drei fixen Spalten

    x, y, y+x,

und zusätzlich K−3 Spalten y+f_i(x). Durch Symbolverschiebung darf f_i(0)=0 gelten. Orthogonalität mit den drei Ankern verlangt, dass f_i und f_i−id Permutationen sind. Orthogonalität zweier Zusatzspalten verlangt, dass f_i−f_j eine Permutation ist. Daher sind die zusätzlichen Funktionen K−3 Knoten einer Clique im normierten Orthomorphismengraphen. LT zählt Knoten, nicht Parallelklassen. Neben den Zusatzfunktionen zählt die normierte Konstruktion die beiden Funktionen 0 und id und die zusätzliche Koordinatenspalte x. Eine Clique der Größe r entspricht somit **K=r+3**, bzw. r+1 MOLS.

LT §4 definiert max2 als Größe einer größten maximalen Clique, die kleiner als q−2 ist. Bei q=11 gibt es genau eine 9-Clique (die neun linearen f=ax mit a≠0,1). Jede rein lineare Unterclique ist erweiterbar zu dieser Clique, jede Clique mit nichtlinearer Funktion kann nicht in ihr liegen. Daher ist max2=3 genau die größte Größe einer Clique, die wenigstens eine nichtlineare Funktion enthält. In unserem K bedeutet das K≤6. Dabei ist „nichtlinear“ bezogen auf die fixen Anker auch gleichbedeutend mit nichtdesarguessch: Eine Isotopie des geordneten Additionsdreinetzes über Primkörpern ist affin (nach Entfernen der Konstanten ist die Symbolkarte additiv). Folglich kann in der gewählten Ankerkarte ein desarguessches Teilnetz keine nichtaffine Zusatzfunktion haben.

Ein kleiner Wortlautpunkt in LT §3: Der Satz über Kanten benutzt dort wörtlich „π − σ is an orthomorphism of G“. Gemeint ist, wie §2.3, die lineare 9-Clique und die Zähldaten zeigen, dass die Differenz eine **Permutation** ist. Die strengere Lesart würde z.B. die linearen Nachbarn mit Steigungsdifferenz 1 falsch entfernen. GDR verwendet bereits die richtige Definition.

Eigenständiger dritter Zählweg (Anhang C3): alle 10! Permutationen mit 0 fix, Filter f−id, paarweiser Differenzpermutationstest, rekursive Zählung aller ungeordneten Cliquen. Keine Benutzung alter Listen/Funktionsfamilien. Ergebnis:

| K (Netzgrad) | r=K−3 (LT-Clique) | alle Cliquen | davon mit nichtlinearer Funktion |
|---:|---:|---:|---:|
| 4 | 1 | 3441 | **3432** |
| 5 | 2 | 2016 | **1980** |
| 6 | 3 | 788 | **704** |
| 7 | 4 | 126 | **0** |
| 8 | 5 | 126 | 0 |
| 9 | 6 | 84 | 0 |
| 10 | 7 | 36 | 0 |
| 11 | 8 | 9 | 0 |
| 12 | 9 | 1 | 0 |

2640 isolierte Knoten und neun lineare Knoten, 2016 Kanten; ebenso LT Table 1 und §4.1. Die Anzahl linearer r-Cliquen ist stets C(9,r). Bei K=4 werden neun lineare Knoten abgezogen; bei K=5 36 Kanten; bei K=6 84 Dreiecke. 788−84=704. Der letzte nichtlineare Eintrag entspricht exakt max2=3. **Alle Werte meiner früheren K6 bleiben korrekt.**

**Priorität:** Die translationsinvariante Teilaussage der Nr. 348 ist seit LT 2004 (samt älteren Arbeiten, siehe GDR) bekannt; die Elationsfolgerung Nr. 350 folgt bereits über orthomorphismenbasierte Netze. Nicht identisch damit ist der uneingeschränkte Suchraum beliebiger 7-Netze mit einem zyklischen Tripel ohne gemeinsame Translation. Die Vollständigkeitsgegenlese Nr. 348 betrachtete 37 851 Transversalen und ihre Partitionen; LT die 3 441 Orthomorphismen. In einer Einreichung diese Trennung ausdrücklich machen, die reine Elationsfolgerung als bekannten Kontrollschluss kennzeichnen; die neue Behauptung wäre die Verstärkung **ohne** Translationsannahme. Keine absolute Prioritätsgarantie zu letztem Punkt.

### C. K12 – Literatur kurz (R und Fünfeck)

**Satz R: bekannte algebraische Rechnung; keine Neuheitsbehauptung.** Moorhouse, [Ranks of Nets, QRS 14 (2006), 61–72](https://ericmoorhouse.org/pub/qrs.pdf), §§1–2,7; [Codes of Nets and Projective Planes](https://ericmoorhouse.org/pub/4nets.pdf), §1 und [On codes of Bruck nets and projective planes](https://ericmoorhouse.org/pub/dp.pdf), Theorem 1 liefern die Rangkonvention, die bekannten 3-Netzwerte und die Vermutung bzw. den desarguesschen Rang, aber ich fand in diesen Texten die exakte allgemeine obere Formel nicht als eigenen Satz. René Peeters, [On the p-ranks of Latin square graphs, Tilburg Memorandum 600 (1993)](https://pure.uvt.nl/ws/files/598158/P-RANKS_.PDF#page=7), Lemma 6, enthält bereits **dieselbe** Gram-Matrix modulo p in transponierter Inzidenzkonvention (n statt p für die Netzordnung), dazu relation (2). K9 ist ihre unmittelbare Konsequenz per klassischer Sylvester-Ungleichung. Peeters' Lemma 11 erwähnt unter p‖n auch den bekannten Rang der gesamten affinen Ebene, und Theorem 12 gibt eine Komplement-Rangidentität für Netze einer affinen Ebene. Bibliographisch: Peeters, *On the p-ranks of net graphs*, Des. Codes Cryptogr. 5 (1995), 139–153; hier wurde die frei erreichbare 1993er Fassung gelesen, nicht die Druckfassung. Empfehlung: Satz R als elementares Gram-Lemma mit Verweis auf Peeters verwenden; ob die explizite Formel irgendwo separat steht, ist zweitrangig und nicht abschließend entschieden. Übrigens widerlegt das Howard–Myrvold-4-Netz der Ordnung 10 die allgemeine, auf zusammengesetzte Ordnungen ausgedehnte Moorhouse-Vermutung; siehe [Moorhouses Beispiel](https://mail.ericmoorhouse.org/pub/howard_myrvold.html). Das berührt die hier nur **bedingt** benutzte Primzahlfassung nicht.

**Pentagon / zyklenfreier (5,p³,3)-Code:** in gezielter Wache nicht gefunden. Bekannter Hintergrund ist die Geometrie der p-Punkt-Mengen mit wenigen Richtungen, gerade auch Lovász–Schrijver mit Schwelle (p+3)/2. Folgende konkreten Vergleichsquellen:

| Quelle | Abgrenzung |
|---|---|
| Alderson–Bruen–Silverman, [Maximum distance separable codes and arcs in projective spaces](https://arxiv.org/pdf/math/0507604#page=1), JCTA 114 (2007), 1101–1117, §§4–6, insb. Thm. 4.4 und Kor. 6.6 | Original gelesen: Richtungsgrenze und Transversalgeometrie bekannte Bausteine. Kor. 6.6 betrifft Erweiterung **durch eine weitere Spalte** eines linearen Codes derselben Dimension k ab n>(p−3)/2+k für p prim. Keine explizite Fünfeck-Konstruktion gefunden; hier wird die Dimension einer Untercodefamilie durch Auswahl von p Nebenklassen erhöht, nicht ein linearer (5,p³,3)-Code um eine Spalte verlängert. Lemma 1.4 nennt bereits das allgemeine Partitionierungskriterium für eine Spaltenerweiterung. |
| Ji–Yin, [Constructions of new orthogonal arrays and covering arrays of strength three](https://doi.org/10.1016/j.jcta.2009.06.002), JCTA 117 (2010), 236–247 | Originalabstract zugänglich; OA(3,5,v) und OA(3,6,v) für die genannten Kongruenzbedingungen, mittels Differenzmatrizen. Die Existenz ohne Zyklenbedingung ist hier ohnehin klassisch. Kein Anspruch zu nichtzyklischen Zweierschnitten gefunden. **Volltext dieses Artikels nicht erreichbar**, daher genaue Äquivalenz zu einer dortigen speziellen Konstruktion offen. |
| KKÖ 2015, [Originalabstract und Preprint](https://arxiv.org/abs/1411.5822) | Vollständige Linearäquivalenz bei q=5,7 für t≥3,d≥3. Keine solche Aussage zu p≥11. |
| V. Potapov, [Embedding in MDS codes and Latin cubes](https://arxiv.org/abs/2109.14962), 2022 | Einbettung in größere Alphabete, kein Beleg für die hier fest vorgegebenen ungeraden Primalphabete und alle nichtzyklischen Zweierschnitte. |

Suchbegriffe u.a. „nonlinear MDS pentagon“, „regular pentagon MDS code“, „MDS code F11 5 3“, „orthogonal arrays strength three noncyclic“, „Bruen Silverman directions“. Die kurzen Recherchen ergaben keinen früheren expliziten Satz 5E oder Klassifikationssatz für alle (5,11³,3) mit dieser Eigenschaft. **Nicht gefunden ist nicht gleich neu.** Der richtige Gegenstand einer möglichen Einreichung ist null zyklische Dreierprojektionen in *allen* Zweierschnitten für die Familie prime p≡1 mod 5, plus vollständige eindeutige sechste Spalte bei p=11. Nicht einfach die Existenz eines nichtlinearen Codes, und erst recht kein neuer CA-Katalogwert. Die verwendeten Richtungsbeispiele, Syndrome und Erweiterungsgrundlagen gehören zitiert.

## Teil 2 – Was sich ergibt (vermutet)

1. Die nächste sinnvolle Stufe ist Z_3(11,6), denn jede seiner fünfspaltigen Punktierungen müsste außerhalb der Fünfeck-Klasse liegen. Eine gezielte Suche nach einem anderen kurzen Gegenmodell mit lediglich einer Translation bleibt viel kleiner als eine allgemeine 11-Ebenenklassifikation.
2. Peeters' Komplement-Rangidentität (Theorem 12 im 1993er Memorandum) könnte die Rangfrage enger mit bekannten Bruck-Vervollständigungen koppeln. Besonders interessant wäre, welche von Fables vier- und mehrklassigen Relationen in einem ergänzbaren Netz nicht gleichzeitig möglich sind. Nur bei tatsächlich ergänzbaren Netzen anwenden.
3. Die Fünfeck-Sekanten haben ungewöhnlich wenige Richtungen; ähnliche Punktbogen-/Syndromkombinationen außerhalb p≡1 mod 5 dürften den passendsten Falsifikationstest für einen allgemeinen Tripelzwang liefern. Der p=13-Fund aus §4 ist ein geeignetes Prüfbeispiel, keine neue allgemeine Behauptung.

## Anhang – Reproduktion

Die folgenden eigenen Programme brauchen nur Standard-Python bzw. C++17. Die Repo-Gegenprobe wurde lokal mit unverändertem `gegenprobe.py`, `familie.py` und `nebenklassen.c` (Hashabgleich) ausgeführt; die einzige zusätzliche Aufrufdatei ist unten angegeben. Eigene Rohprüfer wurden unabhängig von Fables Suchprogramm geschrieben. Keine Repo-Änderung.

### C1. independent_cycles.py (OA und Tripelprüfung)

```python
from itertools import product,combinations
from collections import defaultdict,Counter
def code(p):
 z=next(i for i in range(2,p) if pow(i,5,p)==1)
 Q={i*i%p for i in range(1,p)}; N=set(range(1,p))-Q
 A=[pow(z,i,p) for i in range(5)];B=[pow(z,-i,p) for i in range(5)]
 C=[]
 for v in product(range(p),repeat=4):
    w=v+(-sum(v)%p,)
    a=sum(x*y for x,y in zip(A,w))%p;b=sum(x*y for x,y in zip(B,w))%p
    if (a,b)==(0,0) or (a in Q and b==0) or (a==0 and b in N):
        C.append(w)
 return C,A,B
def iscyc(L,p):
 inv=[0]*p
 for i,v in enumerate(L[0]):inv[v]=i
 G={tuple(r[inv[i]] for i in range(p)) for r in L}
 g=tuple(L[1][inv[i]] for i in range(p))
 P=set();h=tuple(range(p))
 for _ in range(p):P.add(h);h=tuple(g[i] for i in h)
 return G==P and len(P)==p and h==tuple(range(p))
def check(C,p):
 k=len(C[0]);assert len(C)==p**3
 assert all(len({tuple(w[i] for i in J) for w in C})==p**3 for J in combinations(range(k),3))
 n=cyc=0; byfix={}
 for f in range(k):
    groups=defaultdict(list)
    for w in C:groups[w[f]].append(w)
    cnt=0
    for J in combinations([i for i in range(k) if i!=f],3):
        a,b,c=J
        for arr in groups.values():
            L=[[None]*p for _ in range(p)]
            for w in arr:L[w[a]][w[b]]=w[c]
            assert all(len(set(r))==p for r in L)
            flag=iscyc(L,p);cyc+=flag;cnt+=flag;n+=1
    byfix[f]=cnt
 print(p,k,len(C),'cyclic',cyc,'of',n,'byfix',byfix)
for p in (11,31):
 C,A,B=code(p);check(C,p)
 if p==11:
    D=[w+(sum((a+b)*x for a,b,x in zip(A,B,w))%p,) for w in C]
    check(D,p)
```

### C2. independent_extension.py (vollständige Prüfung der sechsten und siebten Spalte)

```python
from itertools import product,combinations
from collections import Counter
p=11
Q={x*x%p for x in range(1,p)}
N=set(range(1,p))-Q
def syndrome(w):
    return sum(pow(3,i,p)*w[i] for i in range(5))%p,sum(pow(4,i,p)*w[i] for i in range(5))%p
def code():
    C=[]
    for v in product(range(p),repeat=4):
        w=v+(-sum(v)%p,)
        a,b=syndrome(w)
        if (a,b)==(0,0) or (a in Q and b==0) or (a==0 and b in N):C.append(w)
    assert len(C)==p**3
    assert all(len({tuple(w[i] for i in J) for w in C})==p**3 for J in combinations(range(5),3))
    return C
def family(C,root):
    k=len(C[0]); pairs=list(combinations(range(k),2)); L=len(pairs)*p*p
    items=[tuple(j*p*p+w[a]*p+w[b] for j,(a,b) in enumerate(pairs)) for w in C]
    col=[0]*L
    for i,ii in enumerate(items):
        for j in ii:col[j]|=1<<i
    def conflict(ii):
        v=0
        for j in ii:v|=col[j]
        return v
    bad=list(map(conflict,items))
    cover=[sum(1<<j for j in ii) for ii in items]
    allw=(1<<len(C))-1; allc=(1<<L)-1
    result=[];nodes=0
    def rec(cand,open_,sel):
        nonlocal nodes
        nodes+=1
        if not open_:
            assert len(sel)==p*p
            result.append(tuple(sorted(sel)));return
        if cand.bit_count()<p*p-len(sel):return
        m=open_;opts=None;best=len(C)+1
        while m:
            low=m&-m;j=low.bit_length()-1;m^=low
            u=cand&col[j];n=u.bit_count()
            if n==0:return
            if n<best:opts=u;best=n
            if n==1:break
        while opts:
            low=opts&-opts;i=low.bit_length()-1;opts^=low
            rec(cand&~bad[i],open_&~cover[i],sel+[i])
    rec(allw&~bad[root],allc&~cover[root],[root])
    print('root',root,C[root],'nets',len(result),'nodes',nodes,flush=True)
    return result
C=code(); I={w:i for i,w in enumerate(C)}; sy=list(map(syndrome,C))
# Translation group ker H and square scaling preserve C. 3 orbits: zero, A squares, B nonsquares.
key=lambda s:0 if s==(0,0) else (1 if s[0] else 2)
roots=[next(i for i,s in enumerate(sy) if key(s)==j) for j in range(3)]
rootnets=[family(C,r) for r in roots]
allnets=set()
for v,(a,b) in zip(C,sy):
    o=key((a,b)); root=roots[o]; w=C[root]; aa,bb=sy[root]
    m=1 if o==0 else (a*pow(aa,-1,p)%p if aa else b*pow(bb,-1,p)%p)
    assert m in Q
    sh=tuple((u-m*t)%p for u,t in zip(v,w))
    assert sum(sh)%p==0 and syndrome(sh)==(0,0)
    for net in rootnets[o]:
        new=tuple(sorted(I[tuple((m*t+u)%p for t,u in zip(C[j],sh))] for j in net))
        allnets.add(new)
nets=sorted(allnets)
for net in nets:
    assert len(net)==121
    for a,b in combinations(range(5),2):assert len({(C[i][a],C[i][b]) for i in net})==121
inc=Counter(x for net in nets for x in net); print('all nets',len(nets),'incidence histogram',dict(sorted(Counter(inc[i] for i in range(len(C))).items())))
sets=[sum(1<<i for i in net) for net in nets]
cols=[[k for k,m in enumerate(sets) if m>>i&1] for i in range(len(C))]
solutions=[]
def part(m,sol):
    if not m:solutions.append(tuple(sol));return
    i=(m&-m).bit_length()-1
    for k in cols[i]:
        if (sets[k]&m)==sets[k]:part(m^sets[k],sol+[k])
part((1<<len(C))-1,[])
print('partitions',len(solutions))
for sol in solutions:
    ext=[None]*len(C)
    for a,j in enumerate(sol):
        synd={sy[i] for i in nets[j]};assert len(synd)==1
        for i in nets[j]:ext[i]=C[i]+(a,)
    assert all(len({tuple(w[i] for i in J) for w in ext})==p**3 for J in combinations(range(6),3))
    print('ext agrees with unique partition by syndrome; OA(3) checked')
    # seventh column: fix zero word; no net through it
    assert not family(ext,0)
```

### C3. orthocheck.cpp (normierter Orthomorphismengraph p=11)

```cpp
#include <bits/stdc++.h>
using namespace std;
int main(){
 const int p=11;array<int,p> a{};iota(a.begin(),a.end(),0);
 vector<array<int,p>> vs;vector<bool> lin;
 do {int m=0;bool ok=1;for(int i=0;i<p;i++){int j=(a[i]-i+p)%p;if(m>>j&1){ok=0;break;}m|=1<<j;}if(!ok)continue;vs.push_back(a);ok=1;for(int i=0;i<p;i++)if(a[i]!=a[1]*i%p)ok=0;lin.push_back(ok);}while(next_permutation(a.begin()+1,a.end()));
 int n=vs.size();vector<vector<int>> adj(n);vector<vector<bool>> E(n,vector<bool>(n));long long edges=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int mask=0;bool ok=1;for(int k=0;k<p;k++){int d=(vs[i][k]-vs[j][k]+p)%p;if(mask>>d&1){ok=0;break;}mask|=1<<d;}if(ok){++edges;adj[i].push_back(j);adj[j].push_back(i);E[i][j]=E[j][i]=1;}}
 vector<long long> cnt(10),non(10);vector<int> v;
 function<void(vector<int>const&,bool)> rec=[&](auto const&C,bool nonlin){if(!v.empty()){cnt[v.size()]++;non[v.size()]+=nonlin;}for(int k=0;k<(int)C.size();k++){int x=C[k];vector<int>D;for(int j=k+1;j<(int)C.size();j++)if(E[x][C[j]])D.push_back(C[j]);v.push_back(x);rec(D,nonlin||!lin[x]);v.pop_back();}};
 vector<int>C(n);iota(C.begin(),C.end(),0);rec(C,0);
 cout<<"vertices "<<n<<" edges "<<edges<<" linear "<<count(lin.begin(),lin.end(),true)<<" isolated "<<count_if(adj.begin(),adj.end(),[](auto const&v){return v.empty();})<<"\n";
 for(int i=1;i<=9;i++)cout<<"K="<<i+3<<" clique="<<i<<" total="<<cnt[i]<<" nonlinear="<<non[i]<<"\n";
}
```

Aufruf: `g++ -O3 -std=c++17 orthocheck.cpp -o orthocheck && ./orthocheck`.

### C4. extra_gegenprobe.py (Original Gegenprobe mit zusätzlichen Parametern)

```python
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import familie as F
import gegenprobe as G
for p,n in [(13,5),(11,7)]:
    for tau,_ in F.pgl2_classes(p,n):
        ok,got=G.compare(F.H_from_points(tau,p),p,3,f'p={p} ({n},3) tau={tau}')
        assert ok
```

Im lokalen Skriptverzeichnis vorher `gcc -O2 nebenklassen.c -o nebenklassen`. Aufruf `PYTHONSAFEPATH=1 python3 -u extra_gegenprobe.py`. p=13 dauert gegenüber den anderen Rechnungen am längsten.

### C5. independent_ranks.py (Rang aller 55 Fünfeck-Schichten)

Neben C1 als `independent_cycles.py` speichern.

```python
from collections import Counter
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from independent_cycles import code
def rank(A,p):
    A=[list(row) for row in A]; n=len(A); w=len(A[0]);r=0
    for j in range(w):
        i=next((i for i in range(r,n) if A[i][j]%p),None)
        if i is None:continue
        A[i],A[r]=A[r],A[i]
        m=pow(A[r][j],-1,p);A[r]=[(x*m)%p for x in A[r]]
        for k in range(r+1,n):
            v=A[k][j]
            if v:A[k]=[(x-v*y)%p for x,y in zip(A[k],A[r])]
        r+=1
    return r
C,_,_=code(11)
H=Counter()
for f in range(5):
    for a in range(11):
        M=[[int(w[j]==x) for j in range(5) if j!=f for x in range(11)] for w in C if w[f]==a]
        H[rank(M,11)]+=1
print('55 Fuenfeck-4-Netze:',dict(H))
```

Ausgabe: `55 Fuenfeck-4-Netze: {40: 55}`.

### C6. pentclass.py (genaue 22 normalisierte Fünfeck-S, p=11)

Im lokalen Repo-Skriptverzeichnis, neben dem gebauten nebenklassen.c ausführen.

```python
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import familie as F
import gegenprobe as G
p=11
H=[[pow(3,i,p) for i in range(5)],[pow(4,i,p) for i in range(5)],[1]*5]
S={(0,0,0)}|{(i*i%p,0,0) for i in range(1,p)}|{(0,2*i*i%p,0) for i in range(1,p)}
def enc(v):return sum(x*p**i for i,x in enumerate(v))
orbit={frozenset(enc(tuple(a*(x-y)%p for x,y in zip(v,s))) for v in S) for a in (1,2) for s in S}
sols,cnt=F.run(p,3,F.functionals(H,p))
got={frozenset([0]+s) for d,s in sols if d>1}
assert len(got)==len(orbit)==22 and got==orbit
assert G.count(H,p,3)==(65,43)
print('Pentagon H: 22 nonlinear normalized S = two translation classes under scalar 1,2; total 65, lines 43')
```

Ausgabe: `Pentagon H: 22 nonlinear normalized S = two translation classes under scalar 1,2; total 65, lines 43`.

### C7. raw13.py (alle nichtlinearen p=13-Listen roh prüfen)

Neben C1 und den Repo-Skripten als `raw13.py`. Keine neue Klassifikationssuche, sondern Prüfung der aus dem C-Programm kommenden Listen, deren Gesamtzahlen die unabhängige Gegenprobe aus C4 bestätigt.

```python
import os,sys,contextlib,io
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import familie as F
with contextlib.redirect_stdout(io.StringIO()):
 from independent_cycles import check
from collections import Counter
p=13
for tau,_ in F.pgl2_classes(p,5):
 H=F.H_from_points(tau,p)
 sols,cnt=F.run(p,len(H),F.functionals(H,p))
 raw=Counter()
 for dim,S in sols:
    if dim==1:continue
    C=F.code_from(S,H,p)
    with contextlib.redirect_stdout(io.StringIO()) as out:check(C,p)
    vals=out.getvalue().split(); n=int(vals[4]); raw[n]+=1
 print(tau,'nonlinear candidates: cyclic triplets histogram',dict(sorted(raw.items())),flush=True)
```
