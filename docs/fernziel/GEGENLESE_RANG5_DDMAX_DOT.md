Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlese: Rang 5 der oberen MDS-Kante bei p=11 und DD-Maximum bei p=7

Dot (ChatGPT), 27.12.2026. Nur lesend, Zweig main. Gegenstand: `MDS_OBERE_KANTE_P11_RANG5_OPUS.md` (Nachtrag 309) und `STAERKE5_DD_MAXIMUM_P7_OPUS.md` (Nachtrag 310). Die gelesenen Quellblobs sind im Prüf-ZIP genannt. Keine Repo-Änderung, kein Lean. Belegarten: **H** eigenständig hergeleitet, **R** mit eigenen Programmen nachgerechnet, **L** aus den benannten Eingängen übernommen. Die vollständige 589-Millionen-Raumrechnung sowie die 296 DD-Suchläufe wurden nicht erneut ausgeführt; ihre Vollständigkeit wurde am Algorithmus und die Abdeckung am eingecheckten Protokoll geprüft. Eine unabhängige Rechnung am einzigen Kandidaten und eine unabhängige vollständige DD-Entscheidung sind enthalten.

## Teil 1 — Urteil zuerst und vollständig

### A. Vorrang: Rang 5

| Aussage | Urteil | Beleg / Befund |
|---|---|---|
| Lemma W, p=11 | **hält** | H: nichtentarteter neundimensionaler Quotient, total isotrop höchstens 4 |
| Allgemeine Schwelle in W | **hält mit Korrektur** | H: die Permutationsisotropie verlangt p>3; für p=11 ohne Belang |
| (B⁺), starke Breite | **hält** | H aus Rédei-Breitenlemma (L) |
| (F)(a), 550 Forderungen | **hält** | H: jedes alternative Paar liegt außerhalb L, gleiche Quotientengruppe |
| (F)(b), geschlossene Formel | **hält** | H, R: 16.500 unabhängige Vektorproben |
| Vollständigkeit der Raumerzeugung §3 | **hält** | H: lückenlose Verzweigung nach Pools; R: exakt alle 1664 Anker im Protokoll |
| Einziger Kandidatenraum, ungerade Formen, 384 Permutationsrichtungen | **hält** | H, R: genaue Liste unabhängig erzeugt, alle 384 Codes stimmen |
| Jede der drei Regeln D/G/S streicht allein den Anker | **falsch** | R: D und S lassen den Anker stehen; nur G streicht ihn. Ursache in `rang5.c` Zeilen 331–334 |
| Gesamtausschluss Rang 5 | **hält mit Korrektur** | Die notwendige Regel G ALLEIN genügt tatsächlich. Der Fehler in den Einzelregel-Tests betrifft den gemeinsamen Lauf nicht. |

### B. DD-Maximum p=7

| Aussage | Urteil | Beleg / Befund |
|---|---|---|
| DD-Auswahl und Maximum, D-Klasse | **hält** | H, R: 42 D, alle Differenzen invertierbar, D²=5I |
| Markierungsklassen A↦PAQ und kanonische Form | **hält** | H: vollständige Basiswechsel-Bijektion, exakte Normierung über einen Graphen |
| Übergang (A,B,D)↦(B,μA,D) | **hält** | H, R: direkte Rechtsmultiplikation der drei DD-Gleichungen; alle Eigenheiten der Reihenfolge berücksichtigt |
| Ausschluss eines Typs als einzelner Nachbar, falls alle Klassen negativ für Ziel 41 | **hält** | H relativ zum Einzelnachbarprinzip Nr. 416 (L); keine Vervollständigung der B-Seite erforderlich |
| Vollständigkeit Ziel-41-Baum und Protokollabdeckung | **hält** | H: Verzweigungen und Schnitte; R: 296 Klassenentscheidungen mit exakter Vertreterzuordnung und Bahngrößensumme 2450 je Typ; nicht sämtliche Neuberechnungen |
| Unabhängige Stichprobe Dickson, Markierung (∞,0) | **hält** | R: vollständiger unnormalisierter Baum, 4.098.434 Knoten, keine 41-Auswahl |
| Steigungslemma §5 | **hält** | H, R: 5000 direkte 6×6-Rangproben einschließlich Seitenwechsel und Markierung |
| Gesamtausschluss der neun Typen als Einzelnachbarn bei dd/dh | **hält** | relativ zu den Hall-Eingängen und den übrigen Referenzläufen; keine Aussage über das noch offene exakte Maximum. |

### A.1 — Witt- und Breitenargument

Auf S₀={λ∈F₁₁¹¹: Σλᵢ=0} ist das Radikal genau die Konstantengerade: S₀ ist das Orthogonalkomplement von 𝟙 bezüglich der nichtentarteten Skalarproduktform auf F₁₁¹¹. Weil 𝟙²=11=0, liegt diese Gerade in S₀. Also ist W=S₀/⟨𝟙⟩ nichtentartet und dim W=9. Für einen total isotropen U gilt U⊆U^⊥, also 2 dim U≤9. Jede Permutationsform ist isotrop, da 0²+…+10²=385≡0. Zwei unterschiedliche nichtorthogonale aktive Punkte existieren folglich bei Rang 5. Für die Schlussfolgerung braucht man nur die obere Witt-Schranke, nicht den Nachweis, dass sie erreicht wird.

**K1 (Präzisierung):** Der allgemein formulierte Zusatz für Primzahlen setzt p≥5 voraus. Bei p=3 ist Σi²≡2, also ist die angegebene Permutationsisotropie falsch. Im Bericht ist p=11 fixiert, daher keine Auswirkung.

Bei (B⁺) ist die logische Richtung korrekt: jede lineare Form auf U kann als Auswertung eines v∈H realisiert werden, weil H der volle Dualraum der Formen modulo Konstanten ist. D nimmt auf allen Permutationsrichtungen einen Nichtnullwert an. Ist die Wertemenge von φ auf A_D einelementig, m, so annulliert φ−mD sämtliche aktiven Richtungen und damit U. Andernfalls gilt das übernommene Breitenlemma ≥7. Für Rang 5 wählen wir vier unabhängige aktive Richtungen in einer Hyperebene; ein sie annullierendes nichttriviales φ ist kein Vielfaches von D. Null kommt als Wert vor, also liegen mindestens sechs verschiedene aktive Punkte außerhalb. Daraus |A|≥10 bzw. mindestens neun Partner jedes aktiven Punktes. Die Hyperebenenfolgerung verlangt einen aktiven Punkt in der Hyperebene; beide Verwendungen in §3 erfüllen das.

### A.2 — Forderungslemma

Nichtorthogonalität liefert auf L nur die beiden isotropen Endpunkte: (X+ty)²=2t⟨X,y⟩≠0 für t∈F₁₁*, also sind die zehn übrigen projektiven Punkte Nichtpermutationen.

Für eine feste D-Normierung ist λ↦λ/λ(D) auf den Permutationsrichtungen wohldefiniert. Sei m=[X+ty]. Falls m(D)=0, entspricht m der Differenz X_D−y_D, und die Differenzregel verlangt eine zweite geordnete Darstellung. Falls m(D)≠0, entspricht m eindeutig der gewichteten Summe (1−σ)X_D+σ y_D, σ≠0,1. Die ursprüngliche Paarrepräsentation muss durch eine neue ergänzt werden; beim Mittelpunkt ist die Umkehrung bereits die zweite Darstellung und die Schwelle 3 garantiert eine echte weitere. Teilt das neue Paar einen Endpunkt mit X,y, erzwingt die Gleichung auch den anderen Punkt in L. Da L keine weitere Permutation enthält, ist das nur die bereits ausgeschlossene alte Darstellung. Folglich liegen beide neuen Punkte außerhalb L und ihre Bilder modulo L sind proportional. Das beweist die 55×10 Forderungen.

Geschlossene Formel ohne Annahme vertauschbarer Matrizen o.ä.: u'=q+r₁X+s₁y, v'=q+r₂X+s₂y, ξ=X(D), η=y(D), δᵢ=u'(D),v'(D), jeweils ≠0. Schreibe Δr=r₂−r₁, Δs=s₂−s₁. Die Gerade trifft einen der zehn Punkte genau dann, wenn ΔrΔs≠0, ihr Parameter ist t=Δs/Δr.

- Für δ₂≠δ₁ muss der q-Koeffizient der gewichteten Summe verschwinden. Ihr Gewicht ist τ=δ₂/(δ₂−δ₁). Der normalisierte Zielpunkt hat Gewicht σ=ηΔs/(δ₂−δ₁). Gleiche Ordnung: τ=σ ⇔ δ₂=ηΔs. Umgekehrte Ordnung: 1−τ=σ ⇔ −δ₁=ηΔs ⇔ δ₂=ξΔr.
- Für δ₂=δ₁ liegt die Differenz auf derselben projektiven Richtung. Die relative Skala ist ξ(r₁−r₂)/δ₂, und die erlaubte Orientierung verlangt diese gleich ±1. Wegen ξΔr+ηΔs=0 sind dies genau die beiden obigen Bedingungen.

R: `checks.py` konstruiert unabhängig Permutationspaare auf gleichen Quotientengruppen (zufällige nichtorthogonale X,Y, dann explizite affine Kombinationen in der Gruppe), prüft die normalisierten Vektorgleichheiten statt der maskierten Gleichungen. 300 Paare ×55 D = 16.500 Vergleiche, sämtlich gleich; 3.717 wahre Bedingungen. Der Code `pair_mask` in rang5.c, Z.171–181, entspricht der Formel einschließlich beider Orientierungen.

### A.3 — Vollständigkeit der Raumerzeugung

Hier ist die Hauptfrage nicht, ob die 589 Millionen geprüften Ebenen einzeln notwendig sind, sondern ob jede hypothetische aktive Hülle darunter liegt. Die folgende Kette ist vollständig:

1. Lemma W erzwingt ein nichtorthogonales aktives Paar. Wähle die kleinste Bahnnummer unter diesen tatsächlichen Paaren. Stellenvertauschungen normalisieren den ersten Punkt auf id; getrennte Wertaffinitäten und Tausch der Endpunkte ergeben bei festem id genau die Bahn unter affiner Präkomposition und Inversion. Inversion ist zulässig, weil das Paar ungeordnet ist. Galois-Skalierung und Konstantenwechsel bleiben in derselben Projektivrichtung. Orthogonalität ist unter diesen Operationen invariant auf W. Die Schranken mit k streichen somit keine tatsächliche Ecke/kein tatsächliches Paar. Die Bahn von identischen Punkten (Index 0) ist ausgeschlossen.
2. Quotientiere nach L. Jedes tatsächliche Ersatzpaar aus (F) bestimmt eine Gruppe im projektiven U/L. Damit überdecken die Masken der Gruppen dieser Ebene alle 550 Forderungen. Die Programmmasken sind Obermengen der wahren Erfüllungen, weil Kandidaten statt tatsächlicher Punkte verwendet werden. Dies schwächt, aber gefährdet den Ausschluss nicht.
3. Die seltenste Forderung r₀ wird von mindestens einer Gruppe a in der wahren Ebene gedeckt. Der Pool läuft vollständig über solche Gruppen. Ist ihre Maske nicht voll, muss eine Gruppe b derselben Ebene die nächste seltenste fehlende Forderung decken. b≠a. Die projektive Gerade ab hat genau 12 Punkte; `seenL` identifiziert sie per Stufenform. Die Abdeckung ihrer gesamten Maske ist unabhängig von der Wahl der Erzeuger. Es geht daher nichts durch die Deduplication verloren.
4. Eine volle Gruppenmaske wäre ein nicht bearbeiteter Zweig: der echte Code bricht mit Fehler ab, er unterschlägt ihn nicht. Laut dem eingecheckten vollständigen Lauf trat er nie ein. Bei voller Geradenmaske ist ⟨L,a,b⟩ eine vierdimensionale Hyperebene von U mit X darin. (B⁺) liefert sechs tatsächliche aktive Punkte außerhalb, alle derselben projektiven Klasse modulo dieser Hyperebene. Der Alternativzweig `line_full` zählt diese notwendige Klasse aus allen Kandidaten. Auch dieser Zweig trat laut vollständigem Protokoll nie ein.
5. Sonst liefert die nächste seltenste fehlende Forderung eine Gruppe c außerhalb ab. Die Ebene abc hat 133 Punkte = 12 auf ab +121 in c+span(a,b). Der Code summiert alle Masken, verwirft bei fehlender Abdeckung und dedupliziert nur nach reduzierter Stufenform. `collect_and_test` sammelt sämtliche Permutationen der 133 Quotientengruppen aus der Gruppentabelle sowie X,y. Damit ist P die volle Permutationsmenge der Hülle, nicht nur der Kandidatenteil. Die im Quotienten repräsentierte Ebene hat genau Vektordimension 3, also U Rang 5.

Ich habe `init_all`, `anchor_setup`, `build_masks`, `search`, `collect_and_test`, `run_anchor` und die Hauptschleife gelesen. Keine strukturelle Auslassung im echten Rang-5-Lauf gefunden. Die unabhängige Bahnerzeugung in `rang5.cpp` arbeitet anders: nach jedem noch nicht belegten normierten Permutationswort wird seine volle affine Bahn (auch Inverse) direkt ausgezählt. 362.880 projektive Permutationen, 1836 Paarbahnen nach Ausschluss des Diagonalpaares, 172 orthogonale und 1664 nichtorthogonale. **Alle 1664 konkreten nichtorthogonalen Bahnnummern** stimmen exakt mit dem Quellenprotokoll überein; keine fehlenden, keine doppelten. Aus den Ankerzeilen des Protokolls unabhängig aufsummiert:

- 728 Anker mit leerem Pool;
- 9.145.359 maskierte Gruppen; 4.264.436 Geraden; 589.116.960 Ebenenprüfungen;
- keine volle Gruppen- oder Geradenmaske; genau ein Kandidat (Anker 3); kein Überlebender im kombinierten Test.

Diese Zahlen sind Protokollprüfung, keine neue vollständige Suche. Für die gemeinsame Fixpunktprüfung genügt folgendes Invariant: alle echten aktiven Paare bleiben unter D, G, S und Gradfilter erhalten, da deren wahre Ersatzzahlen von den Zählern der noch nicht gestrichenen Paare nach oben beschränkt werden. Bei G werden sämtliche Permutationen P_D, auch die als Ecken ausgeschlossenen, vom Verbot ausgenommen. Deshalb ist die Lockerung sicher. Bei einer tatsächlich aktiven Menge muss außerdem ihr Rang 5 und volle Breite erhalten bleiben. Das sind notwendige, keine hinreichenden Bedingungen.

### A.4 — K2: Fehler bei Einzelregeln, korrigierter Befund

Der Raum der ungeraden Formen um den Fixpunkt 3 hat nach Subtraktion der Konstante λ(3) genau fünf frei wählbare Werte, die anderen fünf sind ihre Negativen. Daher Vektordimension 5 im Quotienten. Die Permutationen mit λ(3)=0 weisen den fünf Punktpaaren fünf verschiedene Gegenwertpaare zu und wählen je ein Vorzeichen: 5!·2⁵=3840. Quotient nach den zehn Nichtnullskalaren ergibt 384. Die Formen spannen den Raum tatsächlich, da der Unterschied zweier Permutationen, die sich nur in einem Vorzeichen unterscheiden, genau einen der fünf freien Koordinatenkanäle liefert. Der Stabilisator muss den Mittelpunkt erhalten und die fünf Gegenwertpaare permutieren: im Evaluationsmodell {0,±e₁,…,±e₅} ist das Symmetriezentrum eindeutig; zwei verschiedene Zentren würden eine nichttriviale Translation erzeugen, die die 11 Punkte in eine einzige affine Gerade zwingen würde. Daher Stabilisatorordnung 2⁵5!=3840.

Mein eigenes C++-Programm konstruiert die 384 Richtungen direkt als vorzeichenbehaftete Permutationen. Die **vollständige Liste der 384 lexikographischen Codes** stimmt byteweise mit der `RAUM 3`-Zeile des Referenzprotokolls überein. Nach minimaler Ankerbahn verbleiben 374 Ecken und 68.841 zulässige ungeordnete Anfangspaare.

**Falsch ist die Aussage in Opus §5.1, jede der Einzelregeln streiche den Anker.** In `rang5.c` stehen in Z.331–334 sinngemäß:

```c
if (rule_k) for (...) { deg[i] = ...; }
for (...) if (vivo[i] && deg[i] < 9) { /* Ecken löschen */ }
```

Die Löschschleife gehört nicht zum `if(rule_k)`. Bei `REGELN=D`, `G` oder `S` ist rule_k=0, und da deg statisch initialisiert ist, sind zunächst alle Werte null. Der „Einzelregeltest“ löscht damit bei jedem dieser getrennten Prozesse alle Ecken unabhängig vom tatsächlichen Einzelregelsignal. Der eigentliche gemeinsame Test setzt rule_k=1 und hat dieses Problem nicht. Auch das im Original angebotene unabhängige Python-Programm prüft den kombinierten Fixpunkt, nicht die Einzelregeln. Im Referenzprotokoll erscheint bei den Einzelregeln deshalb nur „Fixpunkt 1“, nicht der vorgesehene Text „Regeln … Restpaare“.

Reparatur: sowohl Gradberechnung als auch anschließende Löschschleife in dieselben geschweiften Klammern des `if(rule_k)` setzen. Keinerlei Änderung am Repo hier. Ich habe stattdessen einen eigenständigen Prüfer geschrieben, der für jede Einzelregel separat von allen 68.841 Anfangspaaren startet, **keinen** Gradfilter ausführt und bis zur Entfernung des Ankers oder Fixpunkt iteriert:

| Einzelregel | Durchgänge | Restpaare | Anker |
|---|---:|---:|---|
| Differenzen D | 1 | 68.741 | vorhanden |
| Differenzen D | 2 | 68.741 | vorhanden, Fixpunkt |
| Gewichtsregel G | 1 | 41.339 | **entfernt** |
| Projektive Summenregel S | 1 | 68.841 | vorhanden, Fixpunkt |

Damit widerlegt die Nachrechnung den Einzelregelbefund für D und S, bestätigt G dagegen ohne jeden Nebenfilter. Es ist kein Gegenbeispiel zur zugrunde liegenden Nichtexistenzthese.

**Folge:** Der Rang-5-Ausschluss bleibt intakt, denn G ist eine notwendige Regel und eliminiert schon für sich den einzigen Raum mit dem Anker Nr.3. Die Korrektur betrifft die behauptete dreifache unabhängige Absicherung, nicht das Hauptergebnis.

### B.1 — D-Klasse, Definition und Markierung

Für tr D=0 und det D=2 gilt Cayley-Hamilton D²=−2I=5I. 5 ist Nichtquadrat in F₇, daher ist X²−5 irreduzibel, die Matrizen bilden genau eine GL₂-Konjugationsklasse, Zentralisator F₄₉* der Größe48. |GL₂(7)|=(49−1)(49−7)=2016, demnach 42. Auch jede Differenz zweier verschiedener D ist invertierbar: aus (D−D')v=0 und Dv=D'v folgt D(Dv)=D'(Dv)=5v. v,Dv sind unabhängig, weil D keinen Eigenwert in F₇ hat; also wäre D=D'. Mein C++-Programm erzeugt die 42 D exakt und prüft sämtliche Differenzen und Quadratgleichungen.

Eine geordnete Markierung bestimmt zwei komplementäre Zweiräume als Achsen. In der daraus gebildeten direkten Summe sind alle übrigen 48 Räume Graphen invertierbarer 2×2-Matrizen, deren paarweise Differenzen invertierbar sind. Für jedes D genau ein A auszuwählen impliziert B=AD zwingend. Alle übrigen DD-Anforderungen entsprechen dem notwendigen Einzelnachbarproblem aus Nr.416; man verlangt noch nicht, dass die B-Familie zu einer vollständigen Spreizung ergänzt werden kann. Der DD-Max-Begriff ist deshalb wohldefiniert und der negative Test stark genug.

Änderungen der Achsenbasen ändern die Graphmenge durch A↦PAQ. Unter dem selben Wechsel werden B↦PBQ und D↦Q⁻¹DQ. Für Zeilenvektoren gilt

    x' D' + y' − u' B'
      = (x' Q⁻¹ D + y' Q⁻¹ − u'P B) Q.

Dies ist eine invertierbare Variablentransformation; auch die Paarbedingungen sind erhalten. Die Spur- und Determinantenklasse bleibt durch Konjugation invariant. Folglich ist DD-Max auf jeder Klasse gleich.

Die kanonische Form ist korrekt: In jeder PAQ-Bahn kann ein ausgewählter Graph A₀ in I überführt werden. Dann gilt Q=A₀⁻¹ P⁻¹, und der normierte Graphsatz ist P𝒜A₀⁻¹P⁻¹. Skalare P bewirken nichts, also genügt PGL₂(7). Die Minimierung über alle A₀ und P trifft somit alle und nur dieselben normierten Sätze. `common.h` führt diese Schleifen tatsächlich durch; in `marken.c` werden Klassen über die ganzen sortierten 48er-Listen per memcmp verglichen, **nicht** allein über den ausgegebenen Fingerabdruck. Die Markierungskarte selbst baut Q aus den Zeilen der zweiten und ersten Achsen auf und invertiert Q, dann benutzt sie die erste 2×2-Projektion als Graphbasis. Das ist der korrekte Wechsel für „erste x=0, zweite y=0“.

### B.2 — Zweiter Nachbar, Größe 41 und Suchumfang

Aus B=AD, D²=μI folgt B D=μA. Für die DD-Variablen genügt Rechtsmultiplikation jeder Gleichung mit D_i:

    (x D_i + y − u B_i)D_i = y D_i + μx − u μA_i.

Damit ist der Wechsel (x,y,u)↦(y,μx,u) bijektiv; die invertierbaren einzelnen D_i erhalten den Rang der Gesamtheit. So wird die unveränderte D-Klasse mit der neuen A-Seite B und der neuen B-Seite μA verwendet. Die Paarbedingungen bleiben erhalten. Dies rechtfertigt den symmetrischen Einzelnachbarausschluss in beiden Rollen.

Bei sichtbarem spurfreien Baer-Paar liefern die Hall-H- und DD-Eingänge (Nr.416, L) im dd-Fall 42, im dh-Fall 41 gemeinsame geerbte Labels, verschiedene D und A sowie komplementäre B. Aus einer 42-Auswahl entsteht durch Einschränkung eine 41-Auswahl. Ist für jede Markierung der einen betrachteten Spreizung die Existenz einer 41-Auswahl ausgeschlossen, so kann diese Spreizung weder erster noch zweiter Nachbar sein. Es handelt sich nicht um einen Ausschluss des Typs hh oder eines beliebigen Hall-Quotienten ohne sichtbares spurfreies Paar.

`decide.h` ist vollständig: eine wählbare D-Domäne wird in sämtliche zulässigen A-Wahlen und den Auslassungszweig aufgeteilt; nach einer Wahl werden nur notwendige Paar-/Dreierverbote aus weiteren Domänen entfernt. Die Schranken aus Zahl verbleibender nichtleerer D bzw. Zahl verschiedener erreichbarer A sind notwendige Kardinalitätsschranken. Der vorzeitige Abbruch der inneren Domänen-Schleife bei zu vielen leeren Domänen macht den ganzen Knoten unmöglich, daher wird kein zulässiger Ast übersehen. `ziel41.c` ruft den Entscheider mit cap=0 auf. Keine Knotenkappung beim maßgeblichen Ziel 41.

Aus dem Protokoll habe ich für jeden Typ die Klassenrepräsentanten, die Bahngrößen und die späteren Entscheidungszeilen zueinander abgeglichen:

| Typ | Klassen | Summe Bahngrößen | passende negative Ziel-41-Zeilen |
|---|---:|---:|---:|
| regulär | 1 |2450|1|
| Hall |12|2450|12|
| Dickson |14|2450|14|
| außergewöhnlicher FK |10|2450|10|
| André {1,2}|69|2450|69|
| André {1,3}|63|2450|63|
| André {1,2,3}|33|2450|33|
| André {3,4}|34|2450|34|
| André {1,3,4}|60|2450|60|

Alle 296 Entscheidungszeilen passen exakt zum jeweiligen Vertreter. Die Klassensuche und sämtliche 296 Suchläufe sind hier nicht unabhängig neu ausgeführt. Die theoretische Reduktion und vollständige Protokollabdeckung tragen; die unabhängige Stichprobe unten kontrolliert zusätzlich einen echten Suchbaum ohne Symmetriereduktion. Eine vollständige Klassifikation sämtlicher übriger 1338 Typen folgt daraus nicht, ebenso wenig ein exaktes DD-Maximum oder die Konstante 16.

### B.3 — Unabhängiger Dickson-Volltest

`dd.cpp` erzeugt selbst die Dickson-Spreizung mit F₄₉=F₇[t]/(t²−5); die Multiplikation mit a+bt ist für Zeilenvektoren durch [[a,b],[5b,a]] gegeben. Bei quadratischer Norm werden die Graphen durch Voranstellen von Frobenius gewechselt (Normen 1,2,4). Alle 48 Matrizen sind invertierbar und paarweise komplementär. Die ursprüngliche Variante verwendet t²=3; da 3²·5=3 in F₇ gilt, überführt der Basiswechsel diag(1,3) die ursprüngliche Graphmenge in die hier erzeugte. Der Python-Prüfer überprüft diese Gleichheit der beiden 48er-Mengen ausdrücklich. Wir testen damit die echte Marke (∞,0), Klasse 0 des Dickson-Typs, nicht irgendeine andere Spreizung.

Der eigene vollständige Suchbaum hält die A-Domänen als Bitmasken. Er verzweigt nach kleinster nichtleerer Domäne plus Auslassungszweig; alle schon gewählten Paar-/Dreierbedingungen werden in einem einzigen Suchzustand gehalten. Die Matrixprodukte und Differenzen werden durch unabhängige Integer-Tabellen berechnet. Für jede neue Kante und jeden schon vorhandenen Partner werden alle Dreierverbote für die offenen D berechnet. Weder Normierung einer Anfangskante noch Beschränkung der Anzahl Suchknoten.

Ergebnis:

```
Dickson graph matrices 48 D 42 target 41
nodes 4098434 result NO
```

Der Quellenlauf meldet für dieselbe Klasse 7.574.259 Knoten und ebenfalls „keine“. Die voneinander abweichende Zählung ist durch unterschiedlich frühe Schnitte und Domänenreihenfolgen erklärbar; entscheidend ist die vollständige Entscheidung, nicht die Knotengleichheit. Eine bewusst kleinere positive Zielzahl 3 ergibt einen tatsächlich zulässigen Zeugen, dessen Paar- und Dreierbedingungen im Programm verifiziert werden.

### B.4 — Steigungslemma

Für feste i und j setze F=S^i_j, E=B_i−F D_i. Dann ist

    B_k−E−F D_k
      = (B_k−B_i)−S^i_j(D_k−D_i)
      = (S^i_k−S^i_j)(D_k−D_i).

Der rechte Faktor ist invertierbar. Der 6×6-Test ist dazu äquivalent, wie man auch direkt sieht: Subtraktion der i- und j-Gleichung liefert x=u S^i_j, Subtraktion der i- und k-Gleichung liefert x=u S^i_k. Eine nichttriviale Lösung existiert genau dann, wenn u≠0 die Differenz links annulliert; y ist anschließend bestimmt. Die Paarbedingung det(B_k−B_i)≠0 bedeutet S^i_k invertierbar. Somit ist {0,∞} zusammen mit den Steigungen für eine feste Basis i ein partieller Spreizsatz, und die gemeinsame Bedingung für alle Basen ist genau DD. Für A-Steigungen folgt dasselbe über den Seitenwechsel, da μ≠0. Die Zusatzformel mit R^i_k=(D_k−D_i)D_k(D_k−D_i)⁻¹ benutzt nur eine Konjugation von D_k, bleibt also in 𝒟; aus B=A D folgt die angegebene Reihenfolge exakt.

Nachgerechnet in `checks.py`: 5000 Zufallsdreier, eigener 6×6-Gaußtest, Übereinstimmung mit Steigungsdeterminante, Seitenwechsel und zufälligem (P,Q)-Koordinatenwechsel, davon 4197 positive DD-Prüfungen. Kein Widerspruch. Das bestätigt nicht die offene Schranke 16, für die das Lemma allein nicht ausreicht.

## Teil 2 — Was sich ergibt (vermutet)

1. Rang 6: Die volle 550er-Forderungsmaske eines Ankerpaares dürfte allein zu grob sein. Die gezielte Wahl eines konkreten zweiten Paares liefert einen gemeinsam markierten Dreierrahmen und mehrere zusätzliche gewichtete Forderungen; erst deren gleichzeitige Maskenkopplung ist der aussichtsreiche Hebel. Die Differenz- und S-Regel sollten nicht mehr als gleich starke Einzeltests angesetzt werden.
2. Beim DD-Maximum könnten obere Schranken aus der gleichzeitigen Koppelung von Steigungsspreizsätzen für mehrere Basen stärker sein als eine weitere vollständige Suche nach dem exakten Maximum. Ein isolierter Basis- oder Zweibasispreis ist durch die positiven Relaxationszeugen des Opus-Berichts zu schwach.
3. Für Hall-Nachbarn der Ordnung 49 dürfte die Markierungsreduktion auch auf weitere katalogisierte Spreizungen übertragbar sein. Priorität hätte ein exakter Ziel-41-Test pro Klasse statt vollständiger Maximumsuche; ohne den Katalog oder eine strukturelle Klassifikation keine Behauptung über die übrigen Typen.

## Reproduktion

Vollständiger Lauf der eigenen Programme: `PYTHONSAFEPATH=1 sh run.sh`, 66 Sekunden, Rückgabecode 0. Sechs byteweise Referenzvergleiche identisch (Ankerliste, Raumliste, Einzelregelrechnung, DD-Ziel 41, positiver DD-Kontrolltest, algebraische Stichproben). Alle eigenen Ausgaben stehen in `full-run.txt`. Die wesentlich längeren Original-Vollrechnungen sind nicht neu gestartet worden; dieser Unterschied ist für die Belegart der Gesamtergebnisse wichtig.

Die ZIP-Datei enthält nur die eigenen Prüfer und kleine numerische Referenzen (Anker- und Raumcodes aus dem gelesenen Protokoll sowie eigene Ausgaben). Vollständige Quellenpfade im Repo und Blob-IDs sind als Beleg mitgeliefert.
