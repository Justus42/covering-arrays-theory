Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlese: obere MDS-Kante p=11 (Rang 6) und Katalog der Ordnung 49

28.12.2026 · OpenAI ChatGPT (Dot, andere Modellfamilie als Opus) · Repo nur gelesen.

## Teil 1 – Urteil zuerst und vollständig

**Gesamturteil A: hält mit zwei kleinen Präzisierungen.** Der Ausschluss des Rangs 6 trägt unter den angegebenen, bereits gegengelesenen Eingängen. Die Erzeugung ist vollständig; das Protokoll erfasst alle 1664 nichtorthogonalen Anker. Mit einem eigenen Programm konnte ich alle 1469 verschiedenen Raum-Anker-Fälle bei Rang 6 (und den Rang-5-Raum) auf Rang, Inklusion des ungeraden Raums, Anzahl der Permutationsrichtungen und **G allein** kontrollieren. Alle fallen. Damit ist sogar die in §7 nur durch den kombinierten Lauf nahegelegte Behauptung über G für den gesamten Registerinhalt nachgerechnet.

**Gesamturteil B: hält mit Präzisierungen.** Die Vorzeichensymmetrie und Baumgleichheit tragen. Royle 697, Markierungsklasse 0, fällt mit einem unabhängig implementierten Entscheider. „Kein billiger Filter gefunden“ ist gerechtfertigt, nicht die generelle Nichtexistenz eines solchen Filters. Der Rest des Katalogs bleibt offen.

Belegarten: H = selbst hergeleitet/Handprüfung; R = selbst nachgerechnet; L = übernommener Eingang bzw. Originalprotokoll, nicht vollständig neu gerechnet; V = vermutet. Keine Repo-Änderungen. Kein Lean-Lauf.

| Aussage | Urteil | Belegart und Geltungsbereich |
|---|---|---|
| A, R1 | hält | H + R; gewichtete Summen und Differenzen |
| A, R2 | hält | H + R; degenerierter und nichtdegenerierter Rahmen; Zahlenpräzisierung K1 |
| A, F′ | hält | H + R; beide Normierungsfälle |
| A, vollständige Erzeugung §3 | hält mit Korrektur | H (Codeprüfung), R (Ankerregister); zusätzlich nicht behandelter, nicht aufgetretener Leer-REQ-Zweig, K2 |
| A, 1469 Räume und Uodd | hält | vollständige eigene R; alle Ränge, Inklusionen und Permutationszahlen |
| A, G allein | hält | vollständige eigene R für alle 1469 Rang-6-Räume |
| A, Rang-5-Korrektur | hält | H (Code) und R (eigener G-Lauf); D/S-Zahlen aus vorheriger Gegenlese |
| B, Vorzeichenlemma und Normierung | hält | H + R |
| B, Baumgleichheit | hält | H + R, 697/0, beide Originalprogramme |
| B, Stichprobe und Katalogausschluss | hält | R für Stichprobe; L für alle übrigen 21 898 Klassen der erledigten Typen |
| B, §2.2 und Kosten | hält mit Korrektur | H, R/L; fehlender Filter ist kein Unmöglichkeitsresultat |

## A. Rang 6 (Nachtrag 318)

Quellen: `docs/fernziel/MDS_OBERE_KANTE_P11_RANG6_OPUS.md` §§0–9;
`scripts/fernziel/mds_obere_kante_p11_rang6/rang6.c`,
`ausgabe.txt`, `analyse_raeume6.py`, `run_all.sh`;
`scripts/fernziel/mds_obere_kante_p11_rang5/rang5.c`.
Die dem Prüfpaket beiliegenden RAUM- und Ankerzeilen sind wörtliche Ausschnitte aus der Referenzausgabe, deren SHA-256 im Originalmanifest 12f5b89da4cc3c5bdeaf967724ab5dd387add8a5f5f407d5af82ac500aef46dc lautet. Die Eingänge D, G, S, W, B⁺, F nehme ich wie im Auftrag aus Nr. 415/420 und Gegenlese Nachtrag 312. Ich habe sie hier nicht nochmals von der Codeexistenz aus aufgebaut.

### A.1 R1, R2, F′ (H)

**R1.** Für eine Permutationsform ist Q(a)=a·a=Σ_{j=0}^{10}j²=0 mod 11. Die Form ist modulo Konstanten wohldefiniert, weil die Formen summenfrei sind. Für eine gewichtete Summe ist Q((1−s)a_D+s b_D)=2s(1−s)a_D·b_D. Bei s≠0,1 ist der Faktor invertierbar und zwingt denselben Skalarproduktswert für die Ersatzdarstellung. Im Differenzfall Q(a_D−b_D)=−2a_D·b_D; ein Vorzeichen vor der Differenz ändert Q nicht. Auch nach Rückskalierung bleibt Nichtorthogonalität erhalten.

**R2.** Die F-Forderung stellt ein Ersatzpaar außerhalb der Ankergeraden L bereit, dessen Verbindungsgerade L in m₀≠X,y trifft. Damit können keine drei der vier Punkte kollinear sein: Eine Gerade von u,v durch X oder y würde L dort und nicht in m₀ treffen. Da X,y isotrop, aber X·y≠0 sind, ist L hyperbolisch und nichtausgeartet. Der Dreierraum zerfällt orthogonal als L⊥⟨w⟩. Ist Q(w)≠0, würde ein orthogonales Paar verschiedener isotroper Punkte einen zweidimensionalen totalisotropen Teilraum im nichtausgearteten Dreierraum bilden, unmöglich wegen dim T+dim T^⊥=3. Ist Q(w)=0, liegen die isotropen Punkte auf den beiden Geraden ⟨X,w⟩ und ⟨y,w⟩. u und v können nicht auf derselben liegen (Schnittpunkt mit L wäre ein Endpunkt). Damit fallen genau die zwei Paare auf je einer isotropen Geraden als nichtorthogonale Paare weg; alle übrigen vier sind nichtorthogonal. Das ist vollständig.

**F′.** Schreibe m=αa+βb=γu+δv; alle vier Koeffizienten sind ungleich null. Sei e_D die lineare Auswertung an der Koordinatendifferenz D. Bei m(D)≠0 sind die Mischparameter s=βb(D)/m(D) und t=δv(D)/m(D). Die beiden Ordnungen ergeben s=t oder s=1−t, genau die beiden Formeln im Bericht. Bei m(D)=0 haben wir m=αa(D)(a_D−b_D)=γu(D)(u_D−v_D), und αa(D)=−βb(D), γu(D)=−δv(D). Gleichheit der Differenzen bis auf Vorzeichen liefert damit wiederum exakt βb(D)=γu(D) oder δv(D). Alle Divisionen sind legitim: bei einer Permutation ist die Auswertung an zwei verschiedenen Stellen nie null. Das Vorzeichen entspricht lediglich der Vertauschung der Endpunkte.

**Eigene Kontrolle (R).** `geometry.py` liest die zwei verschiedenen in den Raumzeilen tatsächlich vorkommenden Viererrahmen. Zusätzlich wurden mit Seed 87 acht ausdrücklich degenerierte Viererrahmen konstruiert. Für alle zehn: Rang 3, jede Dreiermenge unabhängig, alle isotrop; Verteilung 8 Rahmen mit vier, 2 mit sechs nichtorthogonalen Paaren. Über alle disjunkten Paarungen der vier Rahmenpunkte und alle 55 D: 978 gewichtete Tests, 232 Differenztests, sämtliche direkte Regeltests mit F′ identisch. 335 Erfüllungen bestätigten R1 exakt. Die Prüfer verwenden gewöhnliche F₁₁-Vektorarithmetik und keinen Opus-Code.

**K1 – Präzisierung, keine Beweislücke.** §2.2 nennt 9834 Rahmen mit vier nichtorthogonalen Paaren unter insgesamt 38760 und rechnet dann 28926 mit sechs Paaren. Im Code `run_frame` (Zeilen 736–748) kommt die Erhöhung von `t_nonfp4` *nach* der Rückkehr für sofort tote Rahmen. Die 409 sofort toten sind darin nicht klassifiziert. Unter den 38351 nicht sofort toten Rahmen sind also 9834 Vierer- und 28517 Sechserrahmen. Für die übrigen 409 ist die Verteilung aus dieser Zahl nicht abzulesen. Die zugehörigen Frames werden trotzdem vollständig geprüft; keine Auswirkung auf den Ausschluss.

### A.2 Vollständigkeit der Raumerzeugung (H und R)

Ich habe die logischen Übergänge in §3 gegen die aufgerufenen Funktionen geprüft:

1. **Ankerwahl.** Ein nichtorthogonales Paar minimaler Bahn existiert nach W. Die relative Permutation normalisiert das erste Paar auf X=id, y=Vertreter der Bahn; Vor- und Nachkomposition mit affinen Permutationen sowie Inversion erzeugen die erlaubte Paarbahn. Die Kandidatenfilter (Zeilen 151–174) lassen jeden aktiven Punkt und jedes aktive Paar zu. Das Ersatzpaar zu der seltensten Ankerforderung liegt nach F außerhalb L und in einer gemeinsamen Projektivklasse modulo L. Die beiden Durchläufe von `anchor_pairs` (190–207) zählen und listen genau die Maskentreffer für r₀, kein willkürliches Beschneiden. R1 zeigt zusätzlich, dass das Paar nichtorthogonal ist.
2. **Symmetrie.** Eine Stellenpermutation, die {X,y} projektiv festhält, ist wegen X=id entweder affin oder affin in y. `anchor_stab` (214–221) prüft diese Möglichkeiten ausdrücklich. Normierung, Skalarprodukte, Paarbahn, Forderungen sowie die Prüfregeln sind äquivariant (D wird mittransformiert, bei Umordnung wird das zulässige Vorzeichen berücksichtigt). `run_anchor` (751–778) überspringt nur ein Paar, dessen Bild in der **tatsächlichen** r₀-Liste vorkommt und einen kleineren Schlüssel hat. Die Kette endet. Dass r₀ selbst nicht invariant sein muss, ist unschädlich: Die auf ein Bildpaar transformierte echte aktive Konfiguration gehört zur bearbeiteten Teilaufgabe des Bildpaares.
3. **Rahmenmasken.** RREF und Koordinatenrechnung (306–334) zerlegen z in Projektion auf π und einen normierten Quotientenrest. Jede Erfüllung liegt entweder ganz in π oder besteht aus zwei nichtverschwindenden, proportionalen Quotientenbildern. Interne Paarprüfung (351–360) verwendet bewusst nur Kandidaten; dadurch kann sie eine Forderung zu viel als erfüllt markieren, nie eine echte Erfüllung verlieren. Externe Gruppen (361–381) durchlaufen alle zulässigen Paare. Die Formel (281–300) setzt F′ einschließlich der Normierung des Schnittpunkts um, ohne das ursprüngliche Paar selbst als Ersatz zuzulassen. Eine leere Gruppe für eine verbleibende Forderung ist ein zulässiger Ausschluss.
4. **Quotient.** U/π ist ein 3-dimensionaler Vektorraum. Er muss eine Gruppe a zur seltensten verbleibenden Forderung enthalten; wenn a nicht alles deckt, eine andere Gruppe b zur seltensten fehlenden Forderung. `search` (696–722) durchläuft beide Pools und dedupliziert nur die ganze Gerade durch RREF-Schlüssel, nicht einzelne Punkte. Die Vereinigung enthält alle 12 Punkte der Geraden. Ist sie bereits voll, ist der Urbildraum eine Hyperebene von U mit aktivem X. Nach B⁺ kommen mindestens sechs aktive Kandidaten in derselben neuen Projektivklasse vor; `hyper_full` (620–633) listet alle Klassen beim Erreichen von sechs Treffern. Im anderen Fall (650–695) ist die Endstufe ein exakter Schnitt: Für jede offene Forderung ist mindestens eine der Gruppen in ihrer Poolmenge modulo der bisherigen Geraden proportional zum neuen Punkt c. Das anschließende Durchlaufen aller 11² Punkte der Form c+R ergänzt jede noch offene Prüfung. Die abschließende Maskenvereinigung ist zusätzlich eine Sicherheitsprüfung. Die Streichung intern erfüllter Forderungen oder das Zusammenwerfen unterschiedlicher Ersatzpaare kann nur einen Überschuss an Kandidatenräumen bewirken, keinen Verlust.
5. **Prüfung.** `collect_and_test` sammelt alle Permutationen im Urbild des Quotientenraums, also auch diejenigen, die keine zulässigen aktiven Ecken sind. Dies ist wichtig: G darf eine Permutationsrichtung nicht deshalb für Nichtpermutation halten, weil sie vom Ankerfilter ausgeschlossen wurde. Die Prüfung (442–525) startet mit der vollständigen Kandidatenoberstruktur und entfernt Paare monoton. Das frühe Ende ist eindeutig legitim, sobald das Ankerpaar fehlt. Cache-Schlüssel ist die RREF von U je Anker; bei nicht gelöschtem Anker wird die zusätzliche Rahmenforderung je Rahmen neu geprüft (529–578). Ein negativer früher Ankertest ist vom Rahmen unabhängig.

**K2 – Dokumentation der Abbruchzweige.** §3 beschreibt den bei Rang 6 nicht ausprogrammierten Fall einer alles deckenden Gruppe a. Daneben beendet `search`, 699–700, auch bei leerem REQ (sämtliche Forderungen bereits intern erfüllt) mit Code 2. Beide sind keine Ausschlussregeln, sondern unimplementierte Zweige. Die vollständige Referenzrechnung darf nur bei fehlerfreiem Abschluss als vollständig gelten. `run_all.sh` wartet auf jeden Prozess mit Fehlerweitergabe. Die vollständige Referenz enthält keine solche Meldung, und die Ankerzeilen aller 1664 Anker sind vorhanden, Gruppe-voll-Zahl 0. Der Leer-REQ-Zweig ist deshalb ebenfalls nicht aufgetreten. Als Reparatur dokumentieren, für spätere Rang-7-Programme entweder implementieren oder ebenfalls hart abbrechen.

**Kontrolle des Registers (R).** Eigenständige lexikographische Enumeration aller 9!=362880 normierten Permutationen; Bahnen unter affiner Stellenverschiebung, Multiplikation mit 2 und Inversion. 1837 Bahnen einschließlich der identischen Paarbahn, also 1836 verschiedene Paarbahnen, davon exakt 1664 nichtorthogonal. Der Prüfer vergleicht die *Menge* der Anker-IDs mit allen 3328 Ankerzeilen (je Rang 1664). Summen stimmen: 38760 Rahmen, 2003 symmetrisch übersprungen, 409 sofort tot; Rang 6 genau 1660 Funde, 1469 verschiedene, ein voller Hyperebenenfall, null volle Gruppen, null Überlebende. Die 6,4-CPU-h-Erzeugung selbst habe ich bewusst nicht wiederholt; überprüft habe ich ihre Vollständigkeitsargumente und Codepfade sowie das Ergebnisregister.

### A.3 Alle Räume, ungerader Raum, G allein (R)

**Eigenständiger Registertest.** Für Uodd(3) wird die Dimension 5 durch die fünf antipodalen Paare der Spiegelung i↦6−i gewonnen (modulo Konstanten). Der lineare Quotient wird durch die fünf Werte λ(3+t)+λ(3−t)−2λ(3), t=1,…,5 beschrieben. Sein Kern ist Uodd; die Summe der fünf Werte ist null auf W, also ist der Quotient vierdimensional. Für einen Rang-6-Raum U, der Uodd enthält, bilden die nichtnull Signaturen von U genau eine projektive Richtung im Quotienten.

`check.cpp` rechnet die RREF jeder der 1470 übergebenen Basen selbst, prüft Uodd⊆U und die Lage der vier Rahmenpunkte. Es gruppiert sämtliche 362880 normierten Permutationen nach der Quotientensignatur. Daraus erhält es exakt die vollständige Menge P(U) für jeden Raum, ohne Übernahme von Opus' Permutationslisten. Alle 1470 angegebenen Permutationszahlen stimmen. Die Liste an Anker 3 ist besonders aufschlussreich: **1464=(11⁴−1)/10** ist gerade die Gesamtzahl aller Rang-6-Erweiterungen von Uodd in W. Die Signaturen sind verschieden und erschöpfen sie vollständig. Die fünf Räume bei Anker 5 sind weitere Ankerprüfungen in fünf dieser Räume, nicht fünf zusätzliche geometrisch verschiedene Rang-6-Unterräume.

**Eigenständige unmittelbare Stichprobe.** Für 17 Rang-6-Räume an Anker 3 (die ersten drei und jeden hundertsten), alle fünf an Anker 5 und den Rang-5-Raum habe ich den G-Fixpunkt mit gewöhnlicher modularer Vektorarithmetik und eigenen Paarlisten berechnet. Ausschluss in Runde 1 in allen 23 Fällen. t=2,…,6 genügt, weil t und 1−t bei Berücksichtigung beider Paarordnungen denselben Test liefern. Gezählt werden geordnete Paare, Mindestzahl 2, beim Mittelpunkt 3 (dort zählt das ursprüngliche Paar in beiden Ordnungen). Wenn das Ziel eine Permutation ist, gibt G keine Löschbedingung. Die übrigen Regeln sind abgeschaltet.

| Anker 5, Raum | P(U) | Anfangsecken | Kanten Anfang → beim Abbruch | Erste tödliche G-Normierung | t / Anzahl |
|---|---:|---:|---:|---|---|
| 1 | 768 | 750 | 277791 → 58893 | D=(1,6) | 4 / 1 |
| 2 | 768 | 746 | 273541 → 58937 | D=(1,6) | 4 / 1 |
| 3 | 768 | 744 | 272334 → 58934 | D=(1,6) | 4 / 1 |
| 4 | 768 | 750 | 277695 → 58984 | D=(1,6) | 4 / 1 |
| 5 | 768 | 748 | 275192 → 58906 | D=(1,6) | 4 / 1 |

Bei den fünf Raumprüfungen ist das nichtpermutative G-Ziel identisch (gepackter Schlüssel 95951357902, vier Bit je Koordinate). In der Rang-5-Kontrolle fällt das Ankerpaar bei D=(2,3), t=6, Anzahl 2 (also nur das ursprüngliche ungeordnete Paar), wie auch bei zahlreichen Rang-6-Räumen.

**Über die verlangte Stichprobe hinaus: alle Räume mit G allein geprüft.** `fullcert.cpp` nutzt zunächst für ein ausgewähltes G-Ziel die expliziten alternativen ungeordneten Paare als Abhängigkeiten. Ein Paar wird nur dann entfernt, wenn ein Nichtpermutationsziel außer ihm selbst keine mögliche unterstützende Kante mehr besitzt. Bei der Kurzsuche wird eine unterstützende Kante rekursiv auf eine solche Löschbedingung geprüft; die Rekursionstiefe ist begrenzt und nur bereits erfolgreich gestrichene Kanten werden als tot gespeichert. Ein nicht entschiedener Kurztest zählt **nicht** als Ausschluss. Für alle nicht entschiedenen Räume startet der G-Fixpunkt über den restlichen vollständigen Kandidatengraphen; jedes vorher gestrichene Paar hat eine G-Löschableitung. Somit ist dieser zweite Durchlauf ebenso exakt, verwendet aber bei den meisten Räumen nur sehr wenige Paarprüfungen. Keine D-, S-, Grad- oder Breitenschranke wird für einen Raumtest eingebaut.

| Raumregister | Räume | Kurzer G-Schluss | zusätzlicher G-Fixpunkt | übrig |
|---|---:|---:|---:|---:|
| Rang 5, Anker 3 | 1 | 1 | 0 | 0 |
| Rang 6, Anker 3 | 1464 | 1287 | 177 | 0 |
| Rang 6, Anker 5 | 5 | 5 | 0 | 0 |

Die sechs Teillisten werden vollständig in `summarize.py` zusammengeführt und bei der Wiederholung gegen Referenzen verglichen. Damit ist die Aussage in §7, dass G allein genügt, jetzt auch für jeden Raum nachgerechnet und nicht bloß aus dem kombinierten Lauf extrapoliert. Die Angaben D,t,Anzahl in diesen zusätzlichen Kurztestprotokollen bezeichnen das **versuchte Startziel**, nicht notwendigerweise den letztlich ausschließenden Fixpunktschritt; `Ziel=0` ist dort lediglich ein ungenutztes Ausgabefeld. Die eigentliche G-Stichprobe oben enthält die konkreten tödlichen G-Ziele.

### A.4 Rang-5-Korrektur (H+R)

Der ehemalige Fehler ist entfernt: In `rang5.c`, 331–336, stehen sowohl Gradberechnung als auch Gradlöschung innerhalb von `if(rule_k)`. Die D/S-Referenzwerte 68741 bzw. 68841 restliche Paare entsprechen der früheren Gegenlese Nachtrag 312. In meinem unabhängigen G-Lauf allein fällt der Rang-5-Raum erneut. Die Rang-5-Aussage bleibt unverändert. Ich habe nicht den kompletten neuen Rang-5-Generator separat noch einmal ausgeführt.
## B. Katalog49-Einzelnachbartest (Nachtrag 319)

| Prüfpunkt | Urteil | Begründung / Belegart |
|---|---|---|
| Vorzeichenlemma, Normierung Ziel ≥ 41 | **hält** | Gleichzeitiges Negieren der D- und B-Matrizen erhält die Paar- und DD-Bedingungen. Die Auslassbilanz sichert die kanonische Wurzel (H). |
| Baumgleichheit z41f (SYM=0) / ziel41 | **hält** | Rekursion, Reihenfolge und Schnitte identisch; unabhängige Codelektüre plus konkreter Gleichlauf (H+R). |
| 184 Typen ausgeschlossen | **hält im geprüften Umfang** | Reduktion und Suchlogik halten; Stichprobe Royle 697, Klasse 0 exakt negativ, wie beide Originalprogramme (R). Kein eigener Vollnachlauf aller 21 899 Klassen. |
| §2.2, Vorfilter | **hält mit Korrektur** | Befunde rechtfertigen, dass die erprobten Filter sich nicht lohnten. Keine allgemeine Nichtexistenz billiger Filter und keine obere Schranke aus heuristisch gefundenen Relaxationszeugen (H, R nur übernommen). |

### B.1 Vorzeichennormierung (H)

Für eine Auswahl d ↦ A_d sei B_d=A_d D_d. Ersetze sämtliche (D,B) gleichzeitig durch
(-D,-B), A bleibt unverändert. Spur und Determinante der D-Matrizen bleiben 0 bzw. 2,
also ist D' in derselben Klasse. Differenzen von A bleiben gleich, Differenzen
von B und D erhalten einen Faktor -1; ihre Determinanten bleiben unverändert.
Außerdem ist das 6×6-System xD_i+y-uB_i=0 nach Ersetzung durch
(x',y',u')=(-x,y,-u) äquivalent, sein Rang also unverändert. Die Abbildung
ist involutiv und erhält die Kardinalität.

Für 42 D-Werte und Ziel t≥41 fehlt höchstens einer. Daher kann die erste Wurzel
d0 durch Wahl des Vorzeichens stets benutzt werden. Sind beide d0 und -d0
belegt, müssen ihre A-Indizes verschieden sein; dieselbe Involution
vertauscht diese Indizes und liefert genau die Ordnung A(d0)<A(-d0).
Wenn -d0 fehlt, greift keine Indexordnung. Das ist vollständig für 41 und
42, nicht für t≤40. Die Wurzel in z41f setzt diese Normierung genau um,
einschließlich des zulässigen Weglassens von -d0; die Indexmaske
`~((2ULL << a)-1)` lässt genau Indizes >a (hier höchstens 47).

### B.2 Baumgleichheit (H+R)

Die Funktion dec_rec in decide.h und f_rec in z41f.h wählen bei SYM=0 das
offene D mit minimaler Domänengröße, bei Gleichstand das erste in der
unveränderten Liste. Beide besuchen die A-Indizes aufsteigend, behalten
bei Domänenaktualisierung die Reihenfolge der Restliste und besuchen nach
allen A den Auslasszweig. Beide schneiden nach depth+nopen, nach der
Vereinigung der freien A sowie nach der laufenden Zahl leerer Domänen.

Für B=A_j D_j und bereits gewähltes B_e, D_e schreiben beide
F_e=(B-B_e)(D_j-D_e)^(-1), E_e=B-F_e D_j. Für eine Restposition k werden
zuerst der schon verwendete A-Index und die singulären Differenzen von
B zur neuen B-Matrix gelöscht; dafür testet badmask die Differenz
A_k-B D_k^(-1). Anschließend verbieten die Dreier genau
A_k-F_e-E_e D_k^(-1) mit Determinante 0.

Der neue Code berechnet die gleichen Einträge in der Basis-7-Zeilenkodierung
über ADD/SUB und Zeilenmultiplikationstabellen. Da jede Zeile der
Matrixmultiplikation getrennt ist und `menc=49*r1+r2`, sind die badmask-
Indizes identisch. Bei SYM=0 ist daher durch Rekursionsinduktion auch der
Suchbaum identisch. Frühabbruch bei zu vielen leeren Restdomänen ist
sicher, da keine Erweiterung eine leere Domäne wieder füllen kann.

**Eigene Stichprobe:** Royle-ID 697, Stabilisatorordnung 12 nach
Katalog-metadaten (klein: Minimum unter den 184 erledigten Typen ist 10,
Typ 234), 255 Markierungsklassen. Klasse 0 ist (∞,0), also unmittelbar der
Graphsatz im Katalog. Ergebnis:

| Programm / Methode | Ziel 41 | Knoten |
|---|---:|---:|
| Original ziel41, neu ausgeführt | nein | 7 099 934 |
| Original z41f, SYM=0, neu ausgeführt | nein | 7 099 934 |
| Original z41f, SYM=1, neu ausgeführt | nein | 3 555 696 |
| Eigener Entscheider, keine Vorzeichennormierung | **nein** | **3 791 672** |

Der eigene Entscheider verwendet projektive Zeilenauswertung: det(A-T)=0
genau dann, wenn einer der acht projektiven Zeilenvektoren u ∈ F7²
die Gleichheit uA=uT erfüllt. Für jedes u sind die 48 Bilder uA paarweise
verschieden, weil die A-Differenzen invertierbar sind. Daraus entstehen
die Sperrmasken ohne die übernommenen common.h/ddmax.h-Routinen.
Alle Masken für 2 401·48 Kombinationen werden gegen einzelne Determinanten
geprüft, DD und Vorzeichen auf 9 314 gültigen Stichprobendreiern gegen
direkten 6×6-Gauß. Die eigene Suche hält die Zahl der noch erlaubten
Auslassungen explizit fest, lässt leere Domänen zwangsläufig aus,
verzweigt bei gleichen Domänengrößen am größten D-Code und verzichtet
auf Vorzeichennormierung. Sie prüft durch exakte Schnitte jeden
möglichen Fall: Ziel 41 erlaubt in jeder vollständigen Auswahl höchstens
eine Auslassung; jedes D wird entweder mit einem zulässigen A besetzt
oder ausgelassen, solange das Budget reicht. Keine Heuristik und kein
Knotenlimit. 232 205 erzwungene Auslassungen, maximale erreichte Tiefe 5.
Der positive Kontrollfall Ziel 10 liefert einen expliziten Zeugen,
alle Paare und alle Direktränge im 6×6-System stimmen. Voller eigener
Ziel-41-Lauf: 16,5 s auf einem Kern.

### B.3 Vorfilter und Präzisierungen

Die gemessenen Kosten der Hall-Paarung und der Vorausschau reichen,
um deren Einsatz im vorhandenen Code abzulehnen. Die genannte
Clique-Schranke ist konsistent: 8 projektive Zeilenrichtungen, je 48
nichtnull Zeilenbilder, also 384 Cliquen. Jede Kante (D,A) liegt in je
einer Clique pro Zeilenrichtung, also in acht. Die Schranke 384/8=48 ist
für Ziel 41 zu schwach. Die vollständige Steigungsbedingung aller Basen
ist in der Tat zur Dreierbedingung äquivalent.

Wichtig: Die Werte 38–40 bei nur Paarbedingungen sowie 16–21 für eine
oder zwei feste Basen sind lediglich **Zeugengrößen**, keine oberen
Schranken. Sie widerlegen keinen möglichen Vorfilter, der die
Relaxation exakt auf Existenz einer Größe-41-Auswahl prüft. Das
Hindernis ist vielmehr, dass nach bisheriger Messung ein solcher
Entscheider nicht billig genug ist. Auch die universelle Relaxation
mit GL2 ist durch Baumexplosion noch nicht als erfüllbar bei Ziel 41
nachgewiesen. Formulierung „kein billiger Filter gefunden“ trägt;
„es gibt keinen“ als mathematische Aussage trägt nicht. In §4 Punkt 1
ist zudem „die nächsten 145 Typen (bis 400 Klassen)“ gegen die eigene
kumulative Tabelle §3.3 zu berichtigen: dort sind es 102 Typen
(33 934 Klassen, ≈9,4 CPU-h), nicht 145.


Die Änderung der Kanonisierung in marken2 ist ebenfalls sachlich zulässig: Unter A↦PAQ ist A_j a_1^{-1} bis auf Konjugation invariant. Der lexikographisch minimale sortierte Spur/Determinanten-Fingerabdruck wählt daher eine nichtleere äquivariante Menge der möglichen a_1; die vollständige Minimierung über diese Menge ergibt dieselben Äquivalenzklassen der markierten Spreizungen (nicht notwendigerweise dieselbe Zeichenkette als kanonische Form). Sämtliche Originalklassen über 184 Spreizungen habe ich nicht unabhängig neu erzeugt.

## Teil 2 – Was sich ergibt (vermutet)

1. **G direkt auf dem geraden Quotienten.** Die Rang-6-Erzeugung an Anker 3 findet nicht nur einige Erweiterungen, sondern alle Projektivpunkte des vierdimensionalen Quotienten W/Uodd. Ein einheitlicher G-Schluss in den Quotientenkoordinaten ist deshalb der natürliche Hebel für Rang 7: Ein Kurzzeugnis mit wenigen unterstützenden Paaren ist in vielen der Rang-6-Fälle ausreichend. Vermutet lohnt es sich, die G-Abhängigkeit zunächst für Quotientengeraden statt vollständiger Dreierrahmen zu klassifizieren. Noch keine Rang-7-Aussage.
2. **DD als Pseudobogenproblem.** DD-Auswahlen lassen sich zusammen mit den drei Koordinatengeraden in PG(5,7) als Pseudobögen ansehen. Die 2-Räume sind die Spaltenräume der Blockmatrizen [D; I; −B], zuzüglich der drei Koordinaten-2-Räume. Ein Ziel-41-Zeuge gäbe 44 Elemente. Die Projektion von der dritten Koordinatenachse enthält die vorhandenen D und die beiden Achsen, also fast den vollständigen Spread aus der D-Klasse, den sieben Skalarmatrizen λI und der unendlichen Komponente. Hier wäre eine Kopplungszählung der drei Achsprojektionen ein theoretisch neuer Kandidat. Eine Ausschlussfolgerung ist offen.
3. **Kleine feste Stützmengen statt erneuter teurer Filter.** Die meisten DD-Suchzweige sterben bereits nach vier bis fünf wesentlichen Auswahlentscheidungen. Vermutet kann die direkte Suche nach kleinen inkompatiblen Stützmengen über den 21 ±-Paaren und ihre Wiederverwendung über Markierungen die Rechnung komprimieren. Das ist noch kein notwendiger markierungsunabhängiger Filter.

## Reproduktion

ZIP: `sh run.sh`, POSIX-Shell, C++17 und Python 3 (Standardbibliotheken). NPROC=1…6 (Standard 2) steuert den vollständigen G-Lauf. Die Referenzen sind für feste sechs Teilregister gespeichert; die Zahl paralleler Prozesse ändert sie nicht. Kein Internetzugriff nötig.

- A: eigene Geometrie-, Register- und G-Prüfer mit Original-RAUM/Anker-Zeilen als Eingaben. Keine Wiederholung der ursprünglichen stundenlangen Erzeugung.
- B: eigener DD-Entscheider mit Katalogzeile 697 und positiver Kontrolle; gesondert dokumentierte Originalprogramm-Wiederholung.

Vollständiger eigener Referenzlauf: 1 min 57,8 s Wandzeit mit NPROC=6, 5 min 12,2 s Nutzer-CPU, Rückgabecode 0; auch mit PYTHONSAFEPATH=1.
