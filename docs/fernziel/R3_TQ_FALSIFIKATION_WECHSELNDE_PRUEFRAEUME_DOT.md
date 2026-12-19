Außerhalb der Stufen, ungeprüft, kein Status.

# Falsifikationstest zu Nr. 293: wechselnde Prüfräume

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Eigenständige Prosa, nicht unabhängig gegengelesen. Keine Repo-Änderung, kein Lean und keine numerische Suche. Anschluss an Nr. 293 und an den berichteten fehlertoleranten Bruen-Schritt.

| Aussage | Belegart | Grenze |
|---|---|---|
| Eine Ausgangsfamilie aus q exakten Schnitten mit **wechselnden** 2-dimensionalen Prüfräumen liefert in der getesteten Bauart keinen Zeugen mit τ≥εqc. | hergeleitet | Gemeinsame voll besetzte Prüfform und gemeinsamer Prüfraum der Dimension ≤3; zusätzliche Zeilen ansonsten frei. |
| Eine fast deckende Anordnung von q affinen Geraden zerfällt bis auf O_C(1) Ausnahmen in eine Parallelklasse oder ein Büschel. | hergeleitet, feldfrei | q Geraden zählen mit Vielfachheiten; höchstens Cq fehlende Punkte. |
| Der Büschelzweig scheitert an mindestens √(q−2) verbotenen Prüfräumen. Der Parallelzweig liegt wieder in der robusten Zone und liefert τ=O_C(c log q). | hergeleitet relativ zum robusten Bruen-Bericht | Keine Aussage über beliebige wechselnde Prüfräume oder über nicht exakte Ausgangsschnitte. |
| Gegenzeuge außerhalb von Nr. 293. | offen | Der getestete Bau scheitert; keine allgemeine lokale Stabilität und kein Lemma Z. |

## 1. Getesteter Wechselbau

Eine Schicht S auf q alten Spalten über F_q (q Primzahlpotenz) habe Stärke q−2 und Größe Q+c mit Q=q^(q−2) und 0≤c≤Cq^(q−3), C fest. Wähle eine Steuerkoordinate. Für jeden ihrer q Werte enthält der Schnitt von S einen affinen Abstand-3-Code C_a auf n=q−1 Datenspalten, mit Größe F=q^(q−3). Die q disjunkten Ausgangsschnitte verbrauchen Q Zeilen; c zusätzliche Zeilen werden **nirgends** eingeschränkt.

Die 2-dimensionalen Prüfräume D_a der C_a dürfen sich mit a ändern. Sie sollen jedoch alle dieselbe voll besetzte Prüfform u enthalten und in einem gemeinsamen Prüfraum E der Dimension höchstens drei liegen. Das erlaubt Änderungen der zweiten Prüfform in einem ganzen projektiven Büschel, statt nur Änderungen der Syndrome. Für dim E=2 ist es bereits das alte gemeinsame Prüfmodell. Im Folgenden dim E=3.

## 2. Geometrisches Hilfslemma (feldfrei)

**Hergeleitet.** Seien q affine Geraden einer affinen Ebene der Ordnung q gegeben, als Multimenge; ihre Vereinigung habe höchstens Cq fehlende Punkte. Dann liegen für große q alle bis auf O_C(1) Geraden in einer Parallelklasse oder in einem Büschel durch einen Punkt.

Beweis. Schreibe R=Σ_P max(m_P−1,0) für den Wiederholungsüberschuss. Da insgesamt q² Inzidenzen vorliegen, ist R gerade die Zahl fehlender Punkte. Die Summe der auf den q Geraden jeweils nichtprivaten Punkte ist Σ_{m_P≥2}m_P≤2R. Eine Basisgerade L enthält also höchstens 2C nichtprivate Punkte. Für q>2C gibt es keine zweite Kopie von L. Die übrigen Geraden zerfallen in höchstens K=1+⌈2C⌉ Gruppen: parallel zu L oder durch einen ihrer nichtprivaten Punkte. Global kosten Mehrfachkopien gleicher Geraden jeweils q Wiederholungseinträge, es gibt also höchstens C zusätzliche Kopien.

In der größten Gruppe gibt es für hinreichend großes q mindestens q/(2K) verschiedene Geraden. Nehme aus irgendeiner anderen Gruppe b verschiedene Geraden. Zwischen beiden Mengen gibt es höchstens q parallele Paare (in einem Büschel höchstens eine Gerade je Richtung; unter zwei Gruppen kann höchstens eine die Parallelgruppe sein). Alle übrigen Paare haben einen Schnittpunkt außerhalb L. Diese Schnittpunkte sind verschieden, da jeder Punkt außerhalb L in jeder der beiden Gruppen auf höchstens einer der verschiedenen Geraden liegt. Folglich
\[
 bq/(2K)-q\le R\le Cq .
\]
Somit b≤2K(C+1), und mit den höchstens C zusätzlichen Kopien liegen insgesamt nur O_C(1) Geraden außerhalb der dominanten Gruppe. Die Basisgerade selbst passt zur Parallelgruppe wie zu jedem gefundenen Büschel.

## 3. Warum das Hilfslemma anwendbar ist

**Hergeleitet.** Lass sowohl die Steuerkoordinate als auch eine beliebige Datenkoordinate j weg. Jede C_a projiziert injektiv auf eine affine Hyperebene im Raum der verbleibenden q−2 Datenkoordinaten. Ihre Normalgerade ist das Bild von D_a∩{w:w_j=0}. Weil u_j≠0, schneidet jede D_a diese Hyperebene in genau einer Geraden, während ihr Schnitt mit E ein 2-dimensionaler Raum E_j ist. Die Normalgeraden liegen alle in diesem E_j (nach Durchstreichen der Nullkoordinate). In der von zwei Basisprüfungen von E_j gebildeten Syndromebene ist jede projizierte Hyperebene daher Urbild einer affinen Geraden. Jede Punktsyndromfaser hat Größe F/q. Die q Ausgangsgeraden fehlen zusammen auf höchstens c/(F/q)≤Cq Punkten: Für jeden dort fehlenden Punkt müssen alle F/q Resttupel von Zusatzzeilen getroffen werden. Das Hilfslemma gilt.

Weiter ist die Abbildung D_a↦D_a∩E_j auf den 2-Räumen durch u injektiv: D_a ist der Spann von u und seiner Schnittgeraden. Gleiche affine Geraden oder gleiche Richtungen nach Projektion bedeuten im Folgenden gleiche Prüfräume, nicht notwendig gleiche affine Syndrome.

## 4. Das Büschel scheitert; die Parallelklasse repariert sich

**Hergeleitet.** Normalisiere u durch Koordinatenskalierung zu (1,…,1). Ergänze es zu einer Basis (u,v,w) von E. Die n Spaltenpunkte (v_i,w_i) sind paarweise verschieden (sonst hätte keine D_a paarweise unabhängige Prüfspalten), und sie sind nicht kollinear (sonst wären die drei Basisprüfungen abhängig). Ein Paar von Spaltenpunkten verbietet genau die projektive zweite Form [α:β], die ihre Differenzrichtung mit αv+βw annihiliert. Verschiedene Differenzrichtungen verbieten verschiedene Prüfräume.

Ein nichtkollinearer Satz aus q−1 Punkten bestimmt mindestens √(q−2) Richtungen: Sei m die Höchstzahl kollinearer Punkte. Ein Punkt außerhalb einer maximal besetzten Geraden sieht m verschiedene Richtungen. Ein fester Punkt sieht mindestens (q−2)/(m−1) Richtungen, weil auf jeder Geraden durch ihn höchstens m−1 weitere Punkte liegen. Das Maximum ist mindestens √(q−2). Folglich sind höchstens q+1−√(q−2) Prüfeinstellungen zugelassen. Im Büschel des Hilfslemmas sind dagegen q−O_C(1) **verschiedene** Geraden mit verschiedenen Richtungen erforderlich: Unter allen q Geraden gibt es höchstens C zusätzliche Kopien. Für q→∞ ist das widersprüchlich.

**Hergeleitet.** In der Parallelalternative haben alle bis auf O_C(1) Ausgangsschnitte denselben Prüfraum D*. Ist ein Ausnahmeschnitt vorhanden, trifft seine projizierte Gerade jede der q−O_C(1) **verschiedenen** dominanten Parallelen. Diese Schnittpunkte sind verschieden, also beträgt der Wiederholungsüberschuss in der Ebene mindestens q−O_C(1). Da jede Punktsyndromfaser F/q Resttupel hat, folgt c≥(1−O_C(1)/q)F, insbesondere F≤2c für große q. Der Gesamtbestand aus dominanten ganzen Schnitten bildet ein gemeinsames Modell M⊂S, mit h=0 und η≤c+O_C(F)=O_C(c). Ohne Ausnahmeschnitte gilt direkt η=c. Im robusten Ein-Steuerkoordinaten-Test gilt die Fensterbedingung, denn (c+L_qη)/F=O_C(log q)=o(√q). Somit
\[
 \tau\le 2c+L_q\eta=O_C(c\log q)=o(qc).
\]

## 5. Reichweite und nächster echter Falsifikationsversuch

**Hergeleitet.** Das affine Geradenlemma sowie die anschließende Richtungszählung benutzen nur Inzidenzen. Der Abschnitt, der diese Geometrie in einer beliebigen Schicht aufspannt und einen dominanten Block in ein gemeinsames Prüfsystem zurückübersetzt, ist dagegen linear und hat hier die gemeinsame voll besetzte Prüfform und den 3-dimensionalen Raum E als echte Voraussetzungen. Eine feldfreie Version würde gemeinsame Quotientenpaletten mit konstanter Fasergröße und eine injektive Zuordnung der dominanten Parallelklasse zu einem gemeinsamen Blockmodell brauchen; Minimumabstand 3 allein liefert dies nicht.

**Offen.** Als nächstes ist entweder volle Beweglichkeit in einem 4-dimensionalen Raum (zwei wechselnde Prüfungen) oder eine Bauart ohne exakten Ausgangscode pro Steuerwert zu testen. Im 4-dimensionalen Fall werden die projizierten Objekte Hyperebenen in einer affinen 3-Ebene; das eben verwendete „außerhalb L trifft sich jedes Paar höchstens einmal“ kontrolliert die Wiederverwendung einer Schnittgeraden dort nicht mehr. Die \(r\approx\sqrt q\)-Variante wurde in diesem ersten Versuch nicht gelöst. Der Bericht ist ein enger Falsifikationstest der vorgeschlagenen Wechselgeometrie, kein Invers-Theorem.

