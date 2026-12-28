# Gegenlese: Nachbarstruktur für Hall-Quotienten (Dot, Nachtrag 321)

28.12.2026 · Opus (Anthropic) · Branch `claude/affectionate-volta-rhg74b` (Basis `main @ b95f183`)

Gegengelesen (andere Modellfamilie: Dot = OpenAI ChatGPT): [`STAERKE5_NACHBAR_STRUKTUR_DOT.md`](STAERKE5_NACHBAR_STRUKTUR_DOT.md) mit Prüfer [`scripts/fernziel/staerke5_nachbar_struktur_dot/`](../../scripts/fernziel/staerke5_nachbar_struktur_dot/) ([Nachtrag 321](R3_TQ_ABNAHME_2_CLAUDE.md)). Kontext: THEOREMS Nr. 410–413, 416, 421, 425.

Eigene Prüfskripte: [`scripts/fernziel/gegenlese_nachbar_struktur_opus/`](../../scripts/fernziel/gegenlese_nachbar_struktur_opus/) (`katalog_abstand.cpp`, `traeger.cpp`, `typlisten.py`, `boegen.py`, `witnesses.txt`, `run_all.sh`, `ref/`, `SHA256SUMS`, `INPUTS.sha256`). Alles neu geschrieben, kein Code aus Dots Ordner übernommen. `sh run_all.sh` läuft in ≈ 47 s auf einem Kern und vergleicht mit `ref/` (Ausgaben ohne Zeiten).

Belegarten: **H** = von Hand nachvollzogen, **R** = mit eigenem Programm nachgerechnet, **L** = Literatur/Eingang übernommen, hier nicht geprüft.

---

## Teil 1 · Urteil zuerst und vollständig

### Gesamttabelle

| § | Aussage | Urteil | Beleg |
|---|---|---|---|
| 1.1 | Zwei-Baer-Bogenlemma (ZB): K(u) ist Bogen, keine Sekante aus Π₀ oder Π₁, K(u)∩Π_j = {V∞} | **hält** | H; R an zwei echten DD-Auswahlen (\|M\| = 10, 12), alle 48 u |
| 1.1 | Tangentenzählung: genau \|K\|+p = q+1−h Π-Geraden sind Tangenten, in **beiden** Teilebenen | **hält** | H; R (18 bzw. 20 Tangenten, 0 Sekanten, je u und je Π) |
| 1.1 | Übersetzung DD ⇔ „für kein u drei L_m(u) konkurrent“; D ↔ m bijektiv | **hält** | H (Formel für D); R an 3000 Zufallsdreiern, 42 ↔ 42 Labels |
| 1.2 | Kegelschnitt-Ausschluss für p ≥ 7, h ≤ 2 | **hält** | H; R (30 Kegelschnitte: 2S+T-Identität, ≤ 4 Schnittpunkte/Tangenten) |
| 1.3 | 𝒦 ist Bogen der Größe p²−p+1; Tangenten = Normkegelschnitt (NK) | **hält** | H; R (p = 5, 7, drei Beschreibungen gleich) |
| 1.3 | Lemma N4 (≤ 4p+1 Tangenten je Baer-Teilebene), insbesondere G ≢ 0 | **hält mit Korrektur (Darstellung)** | H; R (max. 14 bzw. 16 bei p = 5, 7) |
| 1.3 | Folgerung: kein K(u) in einem projektiven Bild von 𝒦 | **hält** | H |
| 1.4 | Satz HR und Rang ≥ 8 der hermiteschen Veronese-Auswertung | **hält** | H; R (𝒦: Rang 7, +1 Punkt: 8) |
| 2.1 | (W), Abstand+, Gleichheitsfall = Bruen-Kette | **hält** | H; R am Katalog: Spektrum δ_min ⊂ {0, 8, 16} ∪ [20, ∞) |
| 2.1 | (A+), r ≤ 21 bzw. 16, Normierung „Paar mit Schnitt 2“ | **hält** | H; R (Aufzählung ohne (A+)-Schnitt gleich) |
| 2.2 | (PH) notwendig und hinreichend; Fourier-System (F); Ein-Ordnungs-Schluss | **hält** | H. Die Zahl 62 040 ist **nicht** nachgerechnet; sie trägt die Vollständigkeit nicht |
| 3.1 | Vollständigkeit der Nahbereichsaufzählung (support.cpp, build.py), Normierung zweier disjunkter Kreise | **hält** | H (Code gelesen); R: 10 265 / 65 531 Träger, 151 / 883 mit Phasenlösung, gleiche Histogramme |
| 3.2 | Typliste δ ≤ 27 (17 Typen) und δ ≤ 28 (26 Typen), δ = 21, 22, 23, 25, 27 kommen nicht vor | **hält** | R, global am Katalog statt lokal |
| 3.2/3.3 | \|S∩S₀\| ≤ 21 (regulär), ≤ 29 (Hall) | **hält, ist sogar zu schwach** | R + L: mit den vorhandenen Ausschlüssen gilt ≤ 20 bzw. ≤ 28 |
| 3.3 | 1366 Klassen der Typen 885, 896, 920, 925 negativ | **übernommen** | L: nicht wiederholt (wie Nachtrag 321), Entscheider aus Nr. 425 |

Kein Befund „falsch“. Eine Darstellungskorrektur (N4) und eine Verschärfung (§3.3).

### 1. §1.1 Zwei-Baer-Bogenlemma und Tangentenzählung (H, R)

**Koordinaten.** Für m = a+bθ ist D_m = (bn)⁻¹·[[a, a²−b²n], [−1, −a]]: Spur 0, Determinante −1/n = −μ, also D_m² = μI. Umgekehrt hat jede spurfreie Matrix mit D² = μI (μ Nichtquadrat) einen Eintrag unten links ≠ 0, sonst wäre μ ein Quadrat. Daraus folgen b und a eindeutig. Abzählung: p(p−1) auf beiden Seiten. Die Probe, dass L_m(u) durch θ·(X,Y)D_m geht, ist eine Zeile Rechnung: θY′ = mθX′ + c ⇔ bnX′ = aX − Y. `boegen.py` prüft das für jede Gerade jeder Scheibe.

**ZB.** L_m(u) hat Steigung m ∉ F_p und trifft β₀ = F_p² darum in höchstens einem Punkt, nämlich uA_m. Ebenso trifft sie β₁ = θF_p² nur in θ·uB_m. Die Π₀-Geraden mit Koeffizient von c ≠ 0 sind genau die Büschel durch Punkte von β₀. Zwei K-Punkte darauf ergäben u(A_m−A_j) = 0, und die Differenzen sind invertierbar. Die übrigen Π₀-Geraden (m = const ∈ F_p, z = 0) enthalten nur V∞. Für Π₁ gilt dasselbe mit B. Richtig.

**Zählung.** Jeder der \|K\|−1 Punkte außerhalb von Π liegt auf genau einer Π-Geraden. Weil es keine Π-Sekante gibt, ist diese Gerade eine Tangente, und verschiedene Punkte liefern verschiedene Tangenten. Durch V∞ gehen p+1 Π-Geraden, alle tangential. Zusammen \|K\|+p = q+1−h. Es bleiben genau p+h äußere Π-Geraden.

**Rechnung (R).** Zwei echte DD-Auswahlen auf Royle 885 bei Markierung (∞,0), Größe 10 und 12. Die Zeugen stammen aus Dots `dd_independent.cpp`; die DD-Eigenschaft prüft `boegen.py` selbst über alle Dreier per 6×6-Rang. Für alle 48 u gilt: K(u) ist ein Bogen, K∩Π_j = {V∞}, in Π₀ und Π₁ je 0 Sekanten und \|K\|+7 Tangenten (18 bzw. 20). Die Lemmaform „für jede DD-Auswahl, jede Größe“ ist damit an echten Daten belegt. Die Größenannahme ≥ p²−p−2 braucht erst §1.2.

**Übersetzung.** An 3000 Zufallsdreiern (D, A) über den 42 spurfreien D und den 48 Graphmatrizen von 885 gilt ausnahmslos: Rang 6 genau dann, wenn für kein u ≠ 0 die drei L_m(u) konkurrent sind (2472 mit Rang 6, 528 mit Rangabfall). Die Gleichwertigkeit „DD ⇔ Bogen für jedes u“ ist also nicht nur aus Nr. 410 (H4) übernommen, sondern hier in Dots Koordinaten nachgeprüft.

### 2. §1.2 Kegelschnitt-Ausschluss (H, R)

- c²-Term fehlt wegen V∞ ∈ C. Nichtausgeartet ⇒ (α,β) ≠ 0 und Q ≠ 0. Richtig.
- Nicht über beiden Teilebenen definiert: Beim Übergang c → θc wird nur die c-Gruppe mit θ multipliziert. Verhältnisse eines c-Koeffizienten zu einem Q-Koeffizienten müssten in F_p und in θF_p liegen. Richtig.
- Ein über F_p **nicht** definierter Kegelschnitt C trifft Π in ≤ 4 Punkten (C ∩ C^σ, Bézout) und hat ≤ 4 Π-Tangenten (duale Kegelschnitte, p ungerade). Richtig.
- Inzidenzen: (q+1−(r+1)) + (r+1)(p+1) = q+1+p(r+1) = 2S+T. Fehlende Punkte: \|C∖K\| = p+h. Davon zerstört jeder äußere höchstens eine, jeder innere höchstens p+1 Sekanten, also S ≤ p+h+pr. Ergebnis: q−p−3−2h−pr ≤ 0. Mit r ≤ 3 folgt der Widerspruch p²−4p−3−2h > 0 (p = 7, h = 2: 14). Richtig.

R: 30 zufällige nichtausgeartete Kegelschnitte durch V∞ in PG(2,49). Die 2S+T-Identität gilt in beiden Teilebenen, kein Kegelschnitt ist über beiden definiert, und überall gilt \|C∩Π\| ≤ 4 und T ≤ 4.

Literatur: Jungnickel 1987, Prop. 7.1, war hier **nicht zugänglich** (doi.org nicht erreichbar). Der benutzte Inhalt ist aber elementar (Bézout für zwei verschiedene Kegelschnitte und ihre Dualen) und hängt nicht am Zitat.

### 3. §1.3 Norm-Kegelschnitt, Lemma N4, Folgerung (H, R)

**Bogen und Tangenten.** Anzahl (p−1)(p³+1)/(p²−1) = p²−p+1. Das Kollinearitätsargument ist richtig: N(tw), N(1+tw) ∈ F_p ⇒ tw+\overline{tw} ∈ F_p ⇒ tw ist Nullstelle eines F_p-Quadrats ⇒ w ∈ F.

H_b ist hermitesch, weil die Konjugation von F die Einschränkung von x ↦ x^{p³} ist und b ∈ L. Nichtausgeartetheit folgt aus der Spurpaarung, Tangentialität aus dem Witt-Index 1. Proportionalität tritt genau bei b/b′ ∈ L∩F = F_p ein. Damit gibt es p+1 Tangenten je Punkt, also alle.

(NK): N(b x̄) = b²N(x). C_V ist ein Kegelschnitt, weil c/b Grad 3 hat. Richtig.

R: Bei p = 5 und p = 7 stimmen drei Beschreibungen der Tangentenmenge exakt überein: direkte Inzidenzzählung (126 bzw. 344), {[b x̄]} und {[a] : [N(a)] ∈ C_V}. Die Gleichheit mit der dritten zeigt, dass auch die Umkehrung von (NK) dort gilt.

**N4, Korrektur der Darstellung.** Dot schreibt N_i = ℓ_i m_i und behauptet, ℓ₁, ℓ₂, ℓ₃ und m₁, m₂, m₃ seien „jeweils linear unabhängig“, weil die Einbettungsmatrix „über jeder der beiden Einbettungen von F“ invertierbar ist. Das stimmt nur bei der richtigen Zuordnung der Faktoren.

Die Komponenten von N sind σ_j(x)·σ_{j+3}(x) für j = 0, 1, 2. Bei natürlicher Nummerierung (ℓ_j = σ_j, m_j = σ_{j+3}) wäre {σ₀, σ₁, σ₂} gemischt. Die Begründung deckt aber nur {σ₀, σ₂, σ₄} (Einschränkung id auf F) und {σ₁, σ₃, σ₅} (Konjugation auf F).

Weil j und j+3 verschiedene Parität haben, enthält jedes Produkt genau einen geraden und einen ungeraden Faktor. Wählt man ℓ_j als den geraden, m_j als den ungeraden, gilt die Behauptung mit genau Dots Begründung. Danach ist der Beweis lückenlos:
- ggT 1, weil jeder gemeinsame Linearfaktor zwei ℓ's oder zwei m's proportional machen müsste;
- Q₀Q₂ = Q₁² ⇒ Q₀, Q₂ Quadrate;
- alle N_i ∈ Sym²⟨s,t⟩ ⇒ ℓ's in ⟨s,t⟩, Widerspruch.

Zur Quartik-Schranke: Fall mit F_p-Linearfaktor ≤ (p+1)+3p; Fall ohne ≤ 1+3(p+1) ≤ 4p+1 für p ≥ 2. Richtig.

R: Tangenten je Baer-Teilebene der dualen Ebene.

| p | 300 zufällige Teilebenen | alle Teilebenen c·L | Schranke 4p+1 |
|---|---|---|---|
| 5 | 1 bis 14 | stets 6 | 21 |
| 7 | 3 bis 16 | stets 8 | 29 |

Der Prüfer verwirft F-linear abhängige Dreier (15 bzw. 4).

**Folgerung.** Eine K-Tangente, die keine 𝒦′-Tangente ist, ist eine 𝒦′-Sekante durch einen fehlenden Punkt. Es gibt h fehlende Punkte mit je ≤ p+1 Π-Geraden. Rechnung: q+1−h−(4p+1)−h(p+1) = p²−4p−h(p+2); bei p = 7, h = 2 ergibt das 3 > 0. Richtig. Eine Teilebene genügt.

Literatur: Der Link auf Cossidente/Korchmáros (sciencedirect) war hier **nicht erreichbar**. Dot führt den algebraischen Teil selbst aus, und der ist vollständig. Das Zitat dient nur der Namensgebung. Als Standardquellen zum zyklischen Bogen der Größe q−√q+1 kämen Kestenband (1981) sowie Boros–Szőnyi und Fisher–Hirschfeld–Thas (1986) in Frage. Das stammt aus meiner Erinnerung und ist **nicht am Original geprüft**.

### 4. §1.4 Satz HR (H, R)

- Ausgeartete Formen: Rang 1 gibt eine Gerade, Rang 2 gibt p+1 Geraden durch den Radikalpunkt. Ein Bogen hat darauf ≤ 2(p+1) Punkte, also ist jede Büschelform nichtausgeartet.
- T = H₀⁻¹H₁: Wegen T* = H₀TH₀⁻¹ liegt das charakteristische Polynom in F_p[X]. Es hat keine F_p-Nullstelle, ist also irreduzibel und bleibt über F irreduzibel (3 und 2 teilerfremd).
- F[T] ≅ F_{p⁶}; die Adjunktion ist der einzige Automorphismus der Ordnung 2, also x^{p³}. H₀(x,z) = Tr(b x̄ z) mit b ∈ L*, H₁ mit Koeffizient bT. Zwei unabhängige Spurbedingungen ⇒ N(x) ∈ F_p·a ⇒ projektives Bild von 𝒦.

Richtig. Damit gilt für \|K\| ≥ p²−p−1 > 2(p+1), dass der Kern der neunspaltigen Auswertung höchstens 1-dimensional ist, also Rang ≥ 8.

R: 𝒦 hat Rang 7, nach Hinzunahme eines äußeren Punkts Rang 8, wie bei Dot. Zusätzlich: Die Scheiben K(u) der echten DD-Auswahlen (\|K\| = 11, 13) haben alle Rang 9.

### 5. §2.1 Satz Abstand+ und (A+) (H, R)

**(W).** Die Punkte einer fehlenden Linie L werden nur von neuen Linien bedeckt, denn behaltene S₀-Linien sind zu L disjunkt. Jede neue Linie mit L ∈ R_ℓ trifft L in genau einem Punkt.

- Privater Punkt ⇔ n_R = p+1 ⇔ alle Punkte privat. Solche Reguli sind disjunkt zu den übrigen aktiven.
- Im Kern: jede Linie ≥ 2-fach bedeckt, Kern hat ≥ s+1 Reguli.
- Bonferroni: (s+1)·2s − 2·C(s+1,2) = s(s+1). Richtig.

**Gleichheitsfall.** Gleichheit bei Bonferroni bedeutet: keine Dreifachpunkte und alle Paarschnitte gleich 2. Zusammen mit Σ\|A_i\| = 2\|U\| ist jeder Punkt genau doppelt bedeckt. Ein weiterer Regulus bräuchte 4s Inzidenzen, hat aber höchstens 2(s+1); unmöglich für s ≥ 2. (W) gibt n_R + n_{R′} = 2s auf allen Paaren, mit Dreieck also n_R = s. Das ist eine Bruen-Kette ((q+3)/2 Reguli, paarweise Schnitt 2, doppelt überdeckt), in Übereinstimmung mit Dover §2. Richtig.

**(A+).** Cauchy mit Σt = r(p+1) und Σt(t−1) ≤ 2r(r−1) liefert δ′ ≥ r(p+1)²/(2r+p−1). Für p = 7 folgt r ≤ 21 (δ′ ≤ 28) bzw. r ≤ 16 (δ′ ≤ 27). Wären alle Paarschnitte ≤ 1, ergäben r ≥ p+2 und δ′ ≥ (p+2)(p+1)/2 = 36. Richtig.

**Gegenrechnung am Katalog (R, unabhängige Methode).** `katalog_abstand.cpp` berechnet für alle 1347 Spreizungen von PG(3,7) δ_min = 50 − max\|S∩S₀\| über alle regulären S₀. Vorgehen:
- Je Linienpaar wird umkoordinatisiert.
- Die regulären Spreizungen durch x = 0 und y = 0 sind genau {y = x·k·g : k ∈ K*} mit K einem der 21 Teilkörper F₇[J] ≅ F₄₉ und g ∈ GL₂(7).
- Gezählt wird die größte Linksnebenklasse K*g, die die 48 Graphmatrizen trifft.

Ergebnis (Spektrum δ_min : Anzahl): 0:1, 8:1, 16:3, 20:2, 24:10, 26:2, 28:9, 29:1, 30:3, 31:2, 32:60, …, 42:5.

Unter 20 kommen nur Vielfache von 8 vor. Am Rand δ = 20 stehen genau zwei Typen (966, 968), die Bruen-Ketten-Ebenen. Abstand+ ist damit an allen 1347 Typen bestätigt.

### 6. §2.2 Phasen und Fourierfilter (H)

- Die Indexierung der Gegenreguluslinien durch α ∈ F*/F_p* und der feste Versatz s_R(L) sind richtig. Die Gegenlinien sind α·W_R; Dover §2 nennt das die „Bruck kernel map“.
- (PH) ist notwendig und hinreichend: Jede neue Linie liegt in der Vereinigung der Linien ihres Regulus, und genau diese Punkte müssen exakt einmal bedeckt werden.
- (F): Fouriertransformation von (PH); die rechte Seite verschwindet für χ ≠ 1. Dot schreibt χ statt χ̄, das ist eine belanglose Konvention.
- Reduktion mod 17 mit ζ = 16, 4, 2: Ordnungen 2, 4, 8 stimmen. Ein Rangabfall mod 17 entscheidet nichts. Die Logik ist richtig.
- Ein-Ordnungs-Schluss: f(k) + f(k+d/2) = 2·mean ⇒ mean = 1/2 ⇒ t_L = 2 überall. Richtig, ebenso die ℓ-Verallgemeinerung.

Nicht nachgerechnet: die Zahlen 62 040, 34 858 und 27 182 (`fourier.cpp`). Für die Vollständigkeit trägt der Filter nichts, weil `build.py` alle Träger exakt löst.

### 7. §3 Vollständigkeit der Nahbereichsklassifikation, p = 7 (H, R)

**support.cpp gelesen.**
- Die Deduplikation ist global über die sieben Starts (`seen[n]`). Wiederbesuch bricht ab; das ist zulässig, weil der Zustand nur von der Kreismenge abhängt.
- Der Verzweigungspunkt ist ein einfach bedeckter Punkt mit kleinstem Pool. Ist er leer, wird abgebrochen.
- Bei geschlossener Menge wird registriert und weiter über alle Kreise verzweigt.
- Die Schnitte \|U\| ≤ D, r ≤ ⌊3D/(32−D)⌋ und w ≤ 2n(R−n) sind notwendig.

Rahmen: Kreis 0 ist PG(1,7) ∪ {∞} (Dreier (0,1,2)); dazu die sieben Kreise durch 0 und ∞. PGL₂(F₄₉) ist transitiv auf Baer-Teilgeraden, der Stabilisator PGL₂(F₇) 2-transitiv darauf. Die Normierung ist also vollständig.

**Unabhängige Gegenrechnung (R).** `traeger.cpp` unterscheidet sich von Dots Code in folgenden Punkten:
- anderes Körpermodell (i² = −1 statt θ² = 3);
- Aufzählung als Einschluss/Ausschluss-Partition, also jede Familie genau einmal, ohne Deduplikation;
- Phasen nicht über Versatztabellen, sondern als echte Punktmengen der Gegenreguluslinien α·W_R in PG(3,7); dabei wird geprüft, dass die 8 Gegenlinien die 64 Punkte partitionieren;
- exakte Überdeckung der Punkte auf U, jeder Kreis mit ≥ 1 Linie.

| D | geschlossene Träger | mit Phasenlösung | Lösungen | Modelle mod. globaler Skalierung |
|---|---:|---:|---:|---:|
| 27 | 10 265 | 151 | 348 | 151 |
| 28 | 65 531 | 883 | 2 040 | 883 |

Alle Histogramme nach (\|U\|, r) stimmen mit `ref/support*.txt` und `ref/build*.txt` überein, zum Beispiel (28,10): 23 892 Träger, davon 114 mit Lösung, und (28,7): 618. Die Lösungszahlen 2 und 4 decken sich mit Dots „phase-count histogram“.

Ohne den (A+)-Schnitt (r ≤ 60) ergeben sich dieselben Zahlen.

**Normierung zweier disjunkter Kreise (H).** U⁻¹V ist selbstadjungiert. Ein nichtreeller oder doppelter Eigenwert liefert einen gemeinsamen isotropen Vektor. Also gibt es zwei verschiedene F_p-Eigenwerte und eine simultane Diagonalisierung zu Normkreisen N(z) = 1 und N(z) = a. Richtig für jedes ungerade p.

Die Teile „Kern + voller Wechsel“ (240) und „2–3 disjunkte Wechsel“ (77) habe ich nicht separat lokal nachgerechnet. Sie sind durch den globalen Katalogabgleich unten mitgedeckt.

**Typliste (R, global statt lokal).** Aus `katalog_abstand` folgt:

| Bereich | Typen | Abgleich mit Dot §3.2 |
|---|---|---|
| δ_min ≤ 27 (ohne 972, 973) | 17 | identisch |
| δ_min ≤ 28 (ohne 972, 973) | 26 | identisch |
| zusätzlich | δ(972) = 8, δ(973) = 0 | – |

Dots lokale Klassifikation und die globale Katalogrechnung kommen also auf dieselben 28 Katalogzeilen. Die zwei Wege hängen an verschiedenen Voraussetzungen: lokal an (W)/(A+)/(PH), global an der Vollständigkeit des Mathon–Royle-Katalogs.

**Folgerung \|S∩S₀\| ≤ 21.** `typlisten.py` liest die 184 Typen aus Nr. 425 §3.2 und die neun aus Nr. 421 und fügt Dots vier hinzu, zusammen 197. Kein Typ mit δ ≤ 28 ist offen. Die Hall-Ungleichung \|S∩H\| ≤ \|S∩S₀\| + 8 ist richtig. Die Aussage hält, relativ zu den übernommenen Typausschlüssen (L) und Dots 1366 Klassen (L).

**Verschärfung (R + L).** Der einzige Typ mit δ_min = 29 ist **899**, und der steht schon in der 184er-Liste von Nr. 425 (899:63). Die kleinsten δ_min unter den 1150 offenen Typen sind 30 (916, 927). Also gilt mit denselben Eingängen sogar:

- \|S∩S₀\| ≤ 20 für jede reguläre Spreizung,
- \|S∩H\| ≤ 28 für jede Hall-Spreizung.

Diese Verschärfung stützt sich auf die Katalogvollständigkeit (Mathon–Royle), nicht auf die lokale Klassifikation.

### 8. Literatur

| Eingang | Zugang | Befund |
|---|---|---|
| Dover, arXiv:2610.05514 | gelesen (v1, 4.10.2026) | Bei q = 7: 80 zusammenhängende Nester, 55 hemi-ersetzbar (Tab. 2), 69 Komplexklassen (Tab. 3), Zenodo 10.5281/zenodo.22928770. Bruen-Kette: (q+3)/2 Reguli, paarweise Schnitt 2. Alles wie bei Dot zitiert. Dovers Suchstrategie (einfach bedeckten Punkt mit kleinstem Pool reparieren, §4) entspricht der von `support.cpp`; Dover verlangt aber genau Doppelüberdeckung, Dot nur ≥ 2. Dovers Nestlisten können darum Dots gewichtete Fälle (26,7), (26,8), (28,10) nicht ersetzen; Dot sagt das selbst. |
| Jungnickel 1987, Prop. 7.1 | nicht erreichbar (doi.org gesperrt) | Benutzter Inhalt elementar, nicht zitatabhängig |
| Cossidente/Korchmáros (sciencedirect) | nicht erreichbar | Nur Namensgebung; Beweis bei Dot vollständig |
| Baker–Ebert 1988, Penttila–Van de Voorde, Ball–Lavrauw | nicht geprüft | Für die Urteile nicht tragend |

---

## Teil 2 · Was sich ergibt (vermutet, keine ausgeführten Beweise)

1. **Billiger nächster Abstandsschritt.** Die nächsten offenen Typen nach δ_min sind 916, 927 (δ = 30) und 805, 912 (δ = 31). Werden diese vier mit demselben Entscheider negativ getestet, folgt \|S∩S₀\| ≤ 18 und \|S∩H\| ≤ 26. Bei δ = 32 kommen allerdings 15 offene Typen auf einmal dazu (727, 760, 792, …). Danach wird der Abstandsweg teuer. Vermutung: Der Abstandsweg endet bei etwa \|S∩S₀\| ≤ 18; die Brücke „DD erzwingt Nähe“ ist auf diesem Weg nicht zu erwarten.

2. **Die p+h äußeren Baer-Geraden.** Nach ZB fehlen in jeder der beiden Teilebenen genau p+h Geraden in der Tangentenmenge (bei h = 0 genau p). Vermutung: Für große DD-Auswahlen sind diese p Geraden strukturiert, etwa p Geraden eines Büschels durch einen Punkt von Π oder eine duale Baer-Teilgerade. Dann läge eine Baer-Teilgerade vor, deren Punkte auf keiner K-Sekante liegen, und Satz G (Nr. 413: ≤ q−p−2 Punkte) würde direkt greifen, denn \|K\| = q−p+1−h > q−p−2 für h ≤ 2. Prüfbar wäre das zuerst an den Daten: Lage der äußeren Π-Geraden an den größten bekannten DD-Zeugen.

3. **N4 ist weit von scharf.** Gemessen wurden höchstens 16 von erlaubten 29 Tangenten (p = 7) und 14 von 21 (p = 5); die strukturierten Teilebenen c·L tragen genau p+1. Vermutung: Die richtige Schranke liegt bei etwa 2p+2. Für p ≥ 7 bringt das keinen neuen Ausschluss, vielleicht aber den Rand p = 5 mit h ≥ 1 und robustere Fassungen der Folgerung, wenn K(u) nur „fast“ in 𝒦 liegt (mehr fehlende Punkte). Die Scheiben echter DD-Auswahlen haben bisher vollen hermiteschen Rang 9; Rang 8 trat nicht auf.

---

## Gates und Reproduktion

- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK; `git diff origin/main -- verifiers/`: leer.
- `sh scripts/fernziel/gegenlese_nachbar_struktur_opus/run_all.sh`: prüft `SHA256SUMS` und `INPUTS.sha256` (Katalog, 885.graph, Nr.-425-Bericht, Dots Bericht) und vergleicht sieben Ausgaben mit `ref/`; ≈ 47 s.
- RUN_LOG, THEOREMS, STATUS nicht angefasst (Auftrag).
