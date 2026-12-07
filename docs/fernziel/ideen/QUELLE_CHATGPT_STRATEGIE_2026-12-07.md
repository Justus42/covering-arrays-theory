# Strategische Einschätzung und Forschungsvorschläge für den CA-Orchestrator

**Stand:** 07.12.2026, abends. **Verfasser:** ChatGPT (GPT-6.2), zur Weitergabe an den orchestrierenden Claude-Chat durch Justus. **Rolle:** strategischer Berater, nicht Abnehmer. Diese Datei ist kein Arbeitsauftrag, keine Freigabe und keine Statusänderung. Alle neuen Forschungsziele sind Einschätzungen (Belegart D); bedingte mathematische Folgerungen sind als solche zu lesen.

**Bezugsstand:** `Justus42/covering-arrays-theory` @ `1394efa52b0e07277d2e1e2a4960adaf28653aeb`, `Justus42/combinatorics-lean` @ `be975552f0210c4ef143ecc768439e9f6ec8ff4f`, `Justus42/open-conjecture-targets` @ `0a3bfa5f1ec0f34bf03d36ab25c2ce988b2038c8` (beim heutigen Projektabgleich). Für die Strategie insbesondere erneut eingesehen: D9/D10, K3D, RG und der F4-Entwurf. Spätere Änderungen, Freigaben und Einreichungen bitte vor Auftragsvergabe anhand der aktuellen Repos feststellen. Keine neue vollständige Literatur- oder Beweisprüfung.

## 1. Urteil in Kürze

Geminis Einschätzung trifft die Entwicklung des Projekts: Von konstruktionsgetragenen Tabellenverbesserungen sind wir zu einer quantitativen Theorie des Überschusses über der OA-Grenze gekommen, einschließlich echter allgemeiner Untergrenzen, formalisierten Hauptsätzen und nachgewiesenen Grenzen bestimmter Methoden. Das ist der wissenschaftlich entscheidende Fortschritt, nicht die Anzahl der ca-tools-Zellen.

- **R1 jetzt abschließen und einreichen.** Kein weiterer Angriff auf den Exponenten als Vorbedingung. Die Publikation besitzt bereits eine klare mathematische Geschichte.
- **R3/R4 ist das nächste Hauptprojekt.** Der projektive Rangdefekt-Bau in Kombination mit allgemeinen Untergrenzen ergibt eine bemerkenswert kompakte extremal-kombinatorische Geschichte, die auch für die Vertex-Turán- und Codierungstheorie relevant sein kann.
- Vor R3/R4 höchstens eine klar begrenzte Forschungsrunde, die entweder vorhandene Resultate konsolidiert oder einen konkreten strukturellen Mehrwert testet. Keine offene Serie immer neuer Verbesserungswünsche.
- Langfristig sind die richtige Ordnung für *alle* Alphabete und das Übergangsregime bei t≈q wichtiger als eine kleine Änderung der asymptotischen Konstanten. Die Konstantenfrage lohnt vor allem, wenn sie zu einem Strukturtheorem führt.
- Neue Tabellenrekorde nur aus einer mathematisch interessanten Bauweise bzw. als Diagnose oder Verifikation, nicht als Selbstzweck.

Bei der projektübergreifenden Ressourcenverteilung würde ich bis zur R3/R4-Einreichung grob 55 % CA/R3-R4, 35 % N2M und 10 % ergänzende Erkundung/Literaturwache ansetzen. Das sind Orientierungswerte, keine Vorgabe und kein Rechenbudget. Innerhalb des CA-Projekts nach R1 zunächst etwa 60 % Konsolidierung/Manuskript, 30 % struktureller Rang-Klassen-Vorstoß, 10 % offene Ideen/Literatur.

## 2. R1: Ernten, nicht nachbessern um jeden Preis

Der Entwurf *A quantitative strengthening of Bush's bound for strength-three covering arrays* bündelt eine Untergrenze Δ_q > q^(3/2)/3 für ungerade q≥81, die asymptotische Konstante ca. 0,3879, eine Übertragung auf höhere Stärke, einen scharfen Exponenten in einer präzisen Relaxation (Theorem C) sowie verbesserte endliche Schranken (Theorem D). Symbolfusion liefert O(q²) auf der Folge q=2^h−1. Die Lücke zwischen Exponenten 3/2 und 2 bleibt offen.

**Was vor der geplanten Einreichung noch zählt:**

1. Abgleich des finalen Manuskripts mit dem einen Palomar-Paket aus `bush-excess/`: sechs Theoreme in Challenge/Comparator, zusätzliche Theoreme außerhalb des Claim-Sets getrennt, Umfang der Lean-Deckung präzise. Insbesondere Theorem C nicht als Lean-Theorem ausgeben; die Prosa-/Rechenanteile und die lineare Folgerung von D getrennt kennzeichnen. Exakte Schwelle und Grenzwertform am finalen Stand prüfen.
2. Herkunft transparent: Bush und CKRS für das Gerüst, Gardiner für das geometrische Paritätslemma und seine Lean-Vorarbeit; K4 für allgemeine Covering Arrays mit Überschuss ist davon abzugrenzen. Keine Behauptung absoluter Priorität nach einer endlichen Literatursuche.
3. Letzte redaktionelle/technische Prüfung, Freigabe durch Justus, dann Veröffentlichung. Palomar ist Register mit Maschinenprüfung, kein menschliches Peer Review. Zenodo-Preprint ist ebenfalls keine Begutachtung.

Die Aussage, R1 sei bereits gut referee-fähig, ist eine Einschätzung, kein Nachweis: Eine menschliche fachliche Begutachtung fehlt. Diese Unsicherheit ist kein Grund, den Preprint bis zu einer neuen mathematischen Verbesserung zurückzuhalten.

**Parken:** R1 >3/2, sofern kein neuer Mechanismus vorliegt. Die LP-/Profilzeugen, die lokalen Paritätsvarianten, die Streuungs- und Momentengegenbeispiele bei zeilen- bzw. paarminimalen Arrays sind echte Warnsignale. Wiederaufnahme nur mit gemeinsam realisierten Projektionen/Zeilen, Kardinalitätsoptimalität, getrimmten Momenten oder einem anderen globalen Invariant – nicht durch weiteres Umgewichten bereits ausgereizter Ungleichungen. Auch die vier-Spalten-Probe der letzten Runde vor einem Folgeauftrag nachlesen.

## 3. R3/R4: Was die vorhandene Story bereits trägt

Notation: Δ(t,k,q)=CAN(t,k,q)−q^t; δ_t=Δ(t,t+2,q)/q^t, γ(q)=lim_{t→∞}δ_t. Die Äquivalenz zu Treffmengen aller vollen Koordinaten-2-Flächen ergibt die Vermeidungsdichte π(q)=1−(1+γ(q))/q². Dies betrifft volle q-äre Koordinatenflächen, nicht beliebige Vierzyklen oder beliebig eingebettete Würfel.

Für q=s+1 (s Primzahlpotenz) und k=t+r liefert die projektive Rang-Konstruktion mit n=t+r, D=t+2r−1:

```
A_T = {b∈PG(1,s)^n : rank(T_1 u_b1,…,T_n u_bn)<n},
T_i: F_s² → F_s^D.
CAN(t,t+r,q) ≤ floor(q^(t+r) [1−∏_{h=r}^{t+2r−1}(1−s^(−h))]).
```

Für jedes feste r≥2 ergibt sich obere Ordnung (r+1+O_r(1/q))q^(t−1); wiederholte Labels verallgemeinern den Bau auf q≥s+1. Bei beschränktem Abstand g=q−1−s bleibt die obere Ordnung erhalten. Für beliebiges q ist γ(q)→0 erreichbar, aber die optimale Ordnung O(1/q) ist nicht gezeigt.

F4 verwendet die einfache B2-Untergrenze für t≥2q−2, asymptotisch (1/2−o(1))q^(t−1). D9/D10 und K3D sind für die asymptotische Diagonale stärker (B, nicht als Lean-A ausgeben): liminf qγ(q)≥121/120 statt 1/2. Obere Konstante ≤3 auf q=s+1. Die derzeitige Story ist damit substanziell auch ohne neue Forschung; insbesondere ist die Größenordnung entlang der genannten Alphabetfolgen bereits bestimmt.

## 4. Priorität 1: Vorhandene Theorie optimal ins Manuskript einbauen

**Vorschlag für einen abgegrenzten Auftrag: R3-STARKER-HAUPTSATZ.** Entwickler und Abnehmer getrennt.

Leseliste: `docs/manuskript/r3r4_manuskript.tex`, `docs/fernziel/R3_DIAGONALE.md` D1–D3 und D9–D13 samt Gegenlese, `K3D_KOPPLUNG.md` §0, §3–5 samt Gegenlese, `R3_RANG_ALLGEMEIN.md` RA1–RA4, `IDEEN_FABLE.md` RL/RG samt Gegenlese, einschlägige Lean-Abnahmen und `NEUHEIT_ABNAHME_CLAUDE.md`.

Ziel: Ein kurzes, möglichst starkes, in sich geschlossenes Hauptsatzpaket, das vorhandene Resultate korrekt verbindet, ohne neue Beweislücken aufzureißen. Insbesondere:

- Die Diagonale als eigentliche Vertex-Turán-Aussage präsentieren, stärkere D9/D10-Grenze und ggf. K3D im Haupttext oder mit sauberem Beweis im Anhang. Der kleine zusätzliche K3D-Konstantengewinn ist nur dann den Platz wert, wenn die lokale/globale Kopplung als eigener interessanter Mechanismus verständlich wird. Andernfalls D9/D10 als Hauptbeweis und K3D separat.
- Die endliche Reichweite aus B2 ausnutzen. Aus D2, mit u=t+1, gilt δ_t ≥ (q−1)(u−q)/(q·binom(u,2)+u−q) für t≥q. Für t≈λq mit festem λ>1 ergibt qδ_t asymptotisch ≥2(λ−1)/λ²; bei t≥2q−2 benutzt man die Monotonie und die Konstante 1/2. Damit folgt für jedes feste ε>0 die richtige Ordnung Δ=Θ_{r,ε}(q^(t−1)) bereits gleichmäßig für t≥(1+ε)q auf den geeigneten Alphabetfolgen (via Spaltenlöschung für festes r≥2). Das ist eine kurze Folgerung vorhandener Aussagen, keine Behauptung für t=q oder t=q+o(q). Bei ε>1 kann direkt die bisherige Schranke benutzt werden. Ein Lean-Status für die neue Folgerung ist damit nicht behauptet.
- D9b liefert im gemeinsamen Grenzregime n/q→λ>1 zusätzlich mindestens 1−1/λ als asymptotischen Vorfaktor für qδ_t, wenn die genannten Uniformitätsvoraussetzungen erfüllt sind. Für n/q→∞ geht dieser gegen 1. Nicht mit dem zuerst t→∞ genommenen Grenzwert oder der K3D-Konstante im Übergangsregime verwechseln.
- Endliche Produktform, beschränkte Lücke zu einer Primzahlpotenz, Belegarten und tatsächliche Formulierungen der Lean-Theoreme einheitlich halten. Vor Veröffentlichung aktuelle offene Gates (T03 usw.) prüfen, nicht aus alten Übersichten extrapolieren.

**Lieferung:** Hauptsatzaussagen mit allen Quantoren; kurze Beweise/Folgerungen, genaue Quellen und Belegarten; Entscheidung, welche Verstärkung in F5 gehört und was nur in die Diskussion. Anschließend separate Gegenlese. Lean-Auftrag nur für bereits tragfähige, publikationsrelevante Aussagen. Abbruch: Wenn der umfangreiche K3D-Beweis das Manuskript unverhältnismäßig aufbläht, D9/D10 bevorzugen; kein neues Großprojekt daraus machen.

## 5. Priorität 2: Strukturelle Untersuchung der Rang-Klasse (mein bevorzugter neuer Forschungsauftrag)

**Vorschlag: RANG-ZYLINDER-STRUKTUR.** Geminis Vorschlag einer Konstantenoptimierung ist sinnvoll, doch der Hebel sollte die Algebra sein, nicht die Zahl kleiner Testarrays. Fables §3.2 enthält bereits eine präzise Code-Lesart. Diese halte ich für besonders wertvoll.

Schreibe Φ:(F_s²)^n→F_s^D, (x_i)↦Σ_i T_i x_i und C=ker Φ. Ein nichtnulles projektives Codewort [c] trägt einen Zylinder Z(c): an jedem Nichtnullblock wird der projektive Buchstabe festgelegt, an Nullblöcken ist das Symbol frei. A_T ist exakt die Vereinigung dieser Zylinder. Für q=s+1 ist |Z(c)|=q^{z(c)}. Die Zylindersumme S(C)=Σ_[c]q^{z(c)} ist dagegen nur eine Obergrenze für die Vereinigung.

**Wichtig:** Kleine Stichproben, geringe Überlappungen bei zufälligen T und eine Untergrenze für S(C) beweisen keine Untergrenze für |A_T|. RG(b) erzwingt bereits Δ≥(q−1)q^(t−2) innerhalb der Klasse. RG(c) zählt mehrere volle Koordinatengeraden abzüglich ihrer Überlappung. Das ist der Startpunkt, nicht das Ziel. Fables Zahlen zur Konstante 4 beziehen sich auf r=3/R2; für r=2/R3 ist die Mittelungskonstante 3. Keine automatische Übertragung.

**Erste Teilfrage (Theorie):** Kann man die durch mehrere Codewörter verursachte Zylinderüberzählung exakt durch lokale Kernelldimensionen ausdrücken und zusammen mit RG(c) kontrollieren? Für ein Wort b sei C_b=C∩(⊕_i F_s u_{b_i}); dann ist die Vielfachheit seiner Überdeckung durch projektive Codewörter genau (s^{dim C_b}−1)/(s−1). Folglich ist S(C)−|A_T| die Summe dieser Vielfachheiten minus 1 über alle b∈A_T. Diese elementare Identität ist ein möglicher Ansatz, kein neuer Schrankenbeweis. Sie ist auch aus den vorhandenen Zylinderformeln herleitbar. Gesucht ist ein Zusammenhang zwischen dim C_b≥2, den Nullblock-Teilcodes C_J und dem Überschuss in denselben Projektionszellen. Sind starke Überlappungen billig oder erzwingen sie weitere Überschusskosten?

**Zweite Teilfrage (falls die erste trägt):** Für r=2 zunächst untersuchen, ob RG(c) im Regime großer t eine Verbesserung über die Klassenkonstante 1 erlaubt oder ob eine explizite strukturierte Wahl von Φ die Mittelungskonstante 3 um einen festen Betrag unterschreitet. Ein Gegenprofil muss von einem echten Code C mit passender Dimension/Abbildung realisiert werden, nicht nur aus formal kompatiblen Zahlen bestehen. Ein unterer Klassensatz darf nicht als allgemeine CAN-Untergrenze etikettiert werden.

Diagnostische Rechnungen: Vorhandene `rang_grenze`- und `zylindersumme`-Daten wiederverwenden. Bei Bedarf kleine r=2-Instanzen über s=3,4,5 gegen zufällige T und explizite strukturierte Codes vergleichen, jeweils mit vollständiger Überdeckungsprüfung. Ein paar kleine gute Instanzen sind kein Nachweis einer Verbesserung von γ: Dafür braucht es einen dimensionsunabhängigen Bau oder eine gleichmäßige Abschätzung für t→∞. Keine aufwendige reine Rekordoptimierung.

**Wertvolle Ergebnisse, absteigend nach Zielart:** universelle Konstruktion mit oberer Konstante <3; asymptotisch scharfe Klassencharakterisierung; explizite neue Struktur-/Stabilitätsaussage über Kernräume; sauberer Negativbefund mit realisiertem Gegenprofil. Ein Beweis, dass 3 in der Klasse optimal ist, wäre auch ohne bessere allgemeine Schranke ein schöner eigenständiger Satz.

**Abbruch:** Ein Theorie-Durchgang und, wenn sinnvoll, ein separat budgetierter exakter Diagnosetest. Ohne belastbare neue Ungleichung, Konstruktion oder falsifizierbares strukturelles Lemma parken. Publikation nicht blockieren. Auch ein ausbleibender empirischer Gewinn ist keine Klassenoptimalität.

## 6. Priorität 3: Größere Ziele nach R3/R4

### 6.1 Richtige Ordnung für alle Alphabete

Das strategisch wertvollste CA-Fernziel ist γ(q)=Θ(1/q) für alle q→∞, äquivalent zu π(q)=1−q^(−2)−Θ(q^(−3)). Die allgemeine Unterseite liegt bereits vor; es fehlt eine obere Konstruktion, die nicht von einem beschränkten Abstand zu einer Primzahlpotenz abhängt. Der Unterschied zu einer Konstantenverbesserung auf einer speziellen Folge ist qualitativ.

Geminis Warnungen gegen naive Fusion von oben, Ring-/Produktkonstruktionen und feste modulare Summenfasern sind nützlich, aber keine allgemeinen Unmöglichkeitssätze. Die Formel für den Label-Bau zeigt, warum bloße Anpassung der Alphabetgröße über Primzahllücken nicht genügt. Ein neuer Mechanismus müsste beispielsweise eine heterogene projektive Symbolstruktur mit gemeinsamer Reparatur der Abhängigkeitszeugen liefern oder vollständig ohne Feldstruktur auskommen. Ein unstrukturierter Reparaturschritt pro freier Spaltenpaarwahl ist angesichts t→∞ nicht überzeugend.

Kontrollpunkt für einen späteren Konzeptsprint: Ein Modell, in dem für jede Wahl der zwei freien Stellen und jede Belegung der übrigen Koordinaten eine gemeinsame Abhängigkeit/Überdeckung existiert und die Trefferwahrscheinlichkeit gleichmäßig ≤q^(−2)(1+C/q) ist. Beide Eigenschaften müssen getrennt nachgewiesen werden. Kein asymptotischer Anspruch bei nur endlichem t. Wenn der Sprint keinen solchen algebraischen oder kombinatorischen Ansatz erzeugt, parken.

### 6.2 Übergang t=q und R2

Bei t=q liegt zwischen der allgemeinen unteren Ordnung q^(t−2) und der oberen q^(t−1) eine echte Exponentenlücke. Bei t=q+o(q) ist das ebenfalls ein sensibles Übergangsregime; die B2-Folgerung aus §4 löst es nicht gleichmäßig. RG begrenzt nur die Rang-Klasse. Für einen allgemeinen Satz ist eine globale Kopplung von Punktierungen bzw. gemeinsamen Unterflächen erforderlich. R2-LOCH hat bereits gewichtige Gegenbefunde gegen rein additive/konkave Lochbudgets. Weiterarbeit nur mit neuen gemeinsamen Realisierungsbedingungen, nicht durch nochmaliges Summieren der alten Punktierungsungleichungen.

### 6.3 R1 oberhalb 3/2

Eigenständiges Folgeprojekt. Erst testen, ob die relevanten Gegenprofile an gemeinsam realisierten vier- oder höherdimensionalen Unterflächen scheitern, und ob das quantitativ skalierbar ist. Alternativ einen Bau ohne vollen/fast vollen RS-Kern suchen (U5/U5′ und weitere Kernrestriktionen beachten). Keine bloße Erweiterung der bisherigen Relaxation ohne Gegenzeugenfilter.

## 7. Ablauf und Entscheidungspunkte

1. R1 finaler Abgleich und Freigabe durch Justus; dann einreichen, soweit die letzten Gates erfüllt sind.
2. R3-STARKER-HAUPTSATZ und RANG-ZYLINDER-STRUKTUR parallel, jeweils ein begrenzter Durchgang. Separater Abnehmer; keine automatische Übernahme neuer C-Aussagen in F5.
3. F5 nur mit abgenommenem Material; Manuskript, formale Deckung, Literaturhinweise und Neuheitsformulierungen abgleichen. R3/R4 nicht auf das universelle q oder t=q warten lassen.
4. Nach Einreichung neue Schwerpunktentscheidung: universelles q gegen R1-Folgeprojekt und Übergang t=q abwägen. Wenn die Rang-Klassen-Theorie ein tragfähiges Lemma liefert, diesen Pfad zuerst fortführen.

**Empfohlene Entscheidung an Justus:** Die zwei begrenzten R3-Aufträge freigeben, nicht eine offene allgemeine „Verbessere R3“-Runde. Kein Zwang, sämtliche genannten Ideen zu verfolgen.

## 8. Primärquellen und Einordnung

- CA-Hauptstand: https://github.com/Justus42/covering-arrays-theory/blob/1394efa52b0e07277d2e1e2a4960adaf28653aeb/STATUS.md
- Fernzieltafel: https://github.com/Justus42/covering-arrays-theory/blob/1394efa52b0e07277d2e1e2a4960adaf28653aeb/docs/fernziel/FERNZIEL.md
- D9/D10: https://github.com/Justus42/covering-arrays-theory/blob/1394efa52b0e07277d2e1e2a4960adaf28653aeb/docs/fernziel/R3_DIAGONALE.md
- K3D: https://github.com/Justus42/covering-arrays-theory/blob/1394efa52b0e07277d2e1e2a4960adaf28653aeb/docs/fernziel/K3D_KOPPLUNG.md
- Fable/RG: https://github.com/Justus42/covering-arrays-theory/blob/1394efa52b0e07277d2e1e2a4960adaf28653aeb/docs/fernziel/IDEEN_FABLE.md
- F4: https://github.com/Justus42/covering-arrays-theory/blob/1394efa52b0e07277d2e1e2a4960adaf28653aeb/docs/manuskript/r3r4_manuskript.tex
- R1-Paket: https://github.com/Justus42/combinatorics-lean/tree/be975552f0210c4ef143ecc768439e9f6ec8ff4f/bush-excess

Die Gewichtung ist eine strategische Empfehlung. Es wurde kein neuer Lean-Lauf ausgeführt, keine neue Neuheit behauptet und keine der vorgeschlagenen Forschungsfragen als gelöst eingestuft. Die Analogie zu N2M (globale Kopplung statt ausgeschöpfter lokaler Budgets) ist ein strategischer Kompass, kein übertragener Beweis.
