# Stärke 5, q = 49 – Körperblock-Kern über den letzten Lift (Weg b)

**Ergebnis zuerst.** Ich habe Weg (b) gewählt und vollständig versucht. Ein Körperblock ≥ 26 wird nicht erzwungen, und auch kein gleichwertiges Hindernis über den letzten Lift. Abbruch nach der Abbruchregel: Die verbleibende Hürde fällt **im Kern mit (V∅) zusammen**. Beide verlangen denselben fehlenden Baustein, nämlich aus einer Fastebene, deren induzierte Spreizungen alle weit von regulär sind, eine Körper- oder Ergänzungsstruktur zu gewinnen. Wörtlich sind es zwei verschiedene Formen (§6).

Erreicht ist Folgendes:

- **Satz V:** Die gute Skalarmenge X aus Satz HL ist die Menge der tiefen Löcher der Paarbasis. Ein guter Skalar ist dasselbe wie ein fraktionaler MDS-Code [50, 9/2, 46], der die Paarbasis enthält. Eine Gerade in X ist genau die 51. Komponente.
- **Satz HL-Δ:** Das ist die verlangte Verallgemeinerung von HL. Hat eine der 50 Fastebenen D/u einen K-Block ≥ 26, oder teilt einer der 1225 Zweierquotienten ≥ 35 Komponenten mit einer regulären Spreizung, dann ist X = ∅; im Hall-Fall existiert die Paarbasis nicht.
- **Warum das für den Code nichts Neues liefert:** Die Fastebenen D_c/u sind genau die 50 Fastebenen des Codes durch c. Die Zweierquotienten sind genau die 1225 Dreierschnitte durch c. Auf diesen schließen Korollar 26 und D34 dasselbe schon aus.
- **Reduktion (P4):** Es genügt eine reine Stärke-4-Aussage über additive [q+1, 4]-MDS-Codes. Bei p = 3 ist sie vollständig nachgerechnet.
- **Satz MB (Momentenblindheit):** Damit begründe ich, warum Weg (a) in Summenform nicht tragen kann.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz V:** ℓ ∈ X ⇔ w (Vertreter von ℓ in k^{2n}/D) hat von D Abstand n − 4 (tiefes Loch) ⇔ D ⊕ k·w ist ein fraktionaler additiver MDS-Code [n, 9/2, n − 4]. Eine projektive Gerade in X ⇔ es gibt D ⊂ E ⊂ (k²)ⁿ, E ein ganzzahliger [n, 5, n − 4]-MDS-Code ⇔ ein (n+1, q⁵, n−3)-Code, der D als Verkürzung hat | H; N (p = 3) | jede Paarbasis, h = 2, p ungerade |
| Längenschranken schließen einen guten Skalar nicht aus: BLP Satz 14/15 erlauben n ≤ 60 (treu) bzw. n ≤ 53 (untreu an c); fraktionale MDS-Codes über F₉ sind länger als RS ([12, 5/2, 10]) | Ü (Ball–Lavrauw–Popatia) / H | q = 49 |
| **Satz HL-Δ:** X(D) = ∅, sobald (i) eine Fastebene D/u für ein eingebettetes K ≥ 26 K-lineare Komponenten hat oder (ii) ein Zweierquotient ≥ 35 Komponenten mit einer regulären Spreizung teilt (dann regulär: X = ∅; Hall: D existiert nicht) | H/Ü (HL, Korollar 26, Abstand+, Nr. 432) | jede additive [50, 4]-Paarbasis über F₄₉ |
| Für die Paarbasis D_c des Codes sind (i)/(ii) genau die schon ausgeschlossenen Lagen der 50 Fastebenen und 1225 Dreierschnitte durch c. Verbleibende Zone: alle Zweierquotienten mit \|S∩R\| ≤ 34 (31–34 nur als zwei disjunkte Reguluswechsel), alle Blöcke ≤ 25 | H | — |
| **Reduktion (P4):** Hat jeder additive [q+1, 4]-MDS-Code über F_{p²} einen regulären Zweierquotienten, so gibt es keinen additiven (q+2, q⁵, q−2)-Code. (PE) ∧ (PO) ⇒ (P4) | H | p ungerade |
| p = 3: alle **126** Normalformen additiver [10, 4, 7]₉-Codes (vier Achsen + Diagonale + fünf Graphen) aufgezählt; alle 45 Zweierquotienten jeweils regulär, X = ∅ am Vertreter. (P4) gilt bei p = 3 | N | q = 9, vollständig |
| p = 3, Kontrollen: projektiver RS₄ (n = 10): X = ∅ (HL); affiner RS₄ (n = 9): X ist **genau eine** projektive Gerade (4 Punkte), also ist der letzte Lift eindeutig | N | q = 9 |
| **Satz MB:** Für jeden 49-Pseudo-Bogen in PG(5,7) ist Σ_J C(b_J, k) für k ≤ 4 unabhängig vom Bogen (C(49,4)·21 bei k = 4). Bei k = 5 erlaubt die Kappung b ≤ 25 bis zu 18 687 463; die K-lineare Fastebene hat nur 2 259 684. Kein Argument über Summen von ≤ 5-Punkt-Daten erzwingt b ≥ 26 | H; N (p = 5, 7 exakt) | alle Pseudo-Bögen der Ordnung 49 (25) |
| Erzwingung eines K-Blocks ≥ 26 / einer Geraden-freien X für D_c | offen (V), Hürde §6 | — |

**Lesestand.** main @ `38e508c` (nach #937). Gelesen: STATUS, AGENTS, RULES §5, FELD; [Körperabstieg](STAERKE5_KOERPERABSTIEG_DOT.md) ganz; [MR-Körperblock](STAERKE5_MR_KOERPERBLOCK_DOT.md) ganz; [Gegenlese Körperabstieg](GEGENLESE_KOERPERABSTIEG_OPUS.md) Teil 2; [RA direkt](STAERKE5_RA_DIREKT_OPUS.md) ganz; [Kette](STAERKE5_ADDITIV49_KETTE_DOT.md) §3.1; THEOREMS Nr. 357–360, 364, 403, 413, 427, 432, 452, 459, 461–464. Extern gelesen: Ball–Lavrauw–Popatia, *Griesmer type bounds for additive codes over finite fields, integral and fractional MDS codes*, [arXiv:2406.08916v6](https://arxiv.org/abs/2406.08916), Sätze 9, 14, 15, 23, Tabelle 3, Bemerkung 27.

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. Keine Fremdgegenlese. Keine Prioritätsbehauptung: Satz V ist eine elementare Umformulierung, (P4) bei p = 3 folgt vermutlich auch aus der Klassifikation von Ball–Gamboa–Lavrauw (nicht nachgelesen).

## 1. Wahl des Weges

[H] **Warum nicht (a).** Alle Aussagen im J5-Rahmen sind Obergrenzen: Korollar 26 (≤ 21 gute Graphen je Achsentripel), CK (≤ p + 1 gemeinsam), J3/J5 (Σ y ≤ 210, Σ x ≤ 290), D34. Ziel (a) braucht dagegen eine Untergrenze für gemeinsame Invarianz. Satz MB (§5) zeigt, dass eine solche Untergrenze nicht aus Zählungen über Rahmen kommen kann. Ein Summenargument müsste zeigen, dass die Fastebenen des Codes auf Fünferrahmen mehr als achtmal so körperkohärent sind wie die K-lineare Fastebene. Das ist absurd. Es bleibt nur die punktweise Aussage „∃ J₀ und drei Achsen mit 22 gemeinsamen Invarianten“. Über alle Sechs-Anker-Eichungen ist das wörtlich (K26) selbst: Drei Blockkomponenten werden Achsen, eine vierte die Diagonale. Weg (a) enthält also keinen Zwischenschritt, der (K26) nicht schon voraussetzt.

[H] **Warum (b).** Satz HL ist eine exakte Charakterisierung und hat eine Zwischenstufe, die (a) fehlt: den einzelnen Skalar (X ≠ ∅) vor der Geraden. Ein Ausschluss schon auf Skalarebene wäre ein echter Teilschritt. §§2–4 prüfen, wie weit er trägt.

## 2. Satz V: gute Skalare sind tiefe Löcher

[Ü] Setting von Satz HL (Nr. 462 §5.1): D ist eine additive Paarbasis, also ein F₇-Raum der Dimension 8 in (k²)ⁿ mit n = 50, k = F₇. Je vier Koordinaten surjektiv ⇔ jedes Wort ≠ 0 hat ≤ 3 Nullblöcke. H ist die 8 × 2n-Blockspaltenmatrix, R = ker H und R_S = R ∩ ⊕_{i∈S} k²_i für |S| = 5. Die gute Skalarmenge ist X = {[ℓ] ∈ P(R*) : ℓ|R_S ≠ 0 ∀S}.

**Satz V.** Sei w ∈ k^{2n} ein Vertreter von ℓ ∈ R* ≅ k^{2n}/D.

1. ℓ|R_S = 0 ⇔ es gibt d ∈ D mit (w − d)|_S = 0.
2. ℓ ∈ X ⇔ jedes Wort von w + D hat höchstens 4 Nullblöcke ⇔ d(w, D) = n − 4 ⇔ D⁺ = D ⊕ k·w ist ein fraktionaler additiver MDS-Code [n, 9/2, n − 4].
3. Ein 2-dimensionaler Raum W mit W∖0 ⊂ X (projektive Gerade) ⇔ E = D ⊕ W ist ein ganzzahliger additiver [n, 5, n − 4]-MDS-Code. Hängt man c := (E → E/D ≅ k²) als neue Koordinate an, so entsteht ein (n+1, q⁵, n − 3)-Code, verkürzt an c gleich D und punktiert an c gleich E.

*Herleitung.* (1) R_S ist der Kern von H_S (die zehn Spalten von S), also der Annullator von D|_S in k^{10}. Daher ist w|_S ⊥ R_S ⇔ w|_S ∈ (R_S)^⊥ = D|_S. (2) folgt aus (1) über alle S. Wegen je-vier-surjektiv hat jede Nebenklasse Abstand ≤ n − 4, also ist n − 4 der größtmögliche Abstand. Ein Wort d + s·w mit s ∈ k* ist s(w + d/s). (3) Wörter von E außerhalb D haben ≤ 4 Nullblöcke, solche in D ≤ 3. Nach dem Anhängen von c haben Wörter außerhalb D dort einen Nicht-Null-Eintrag. □

[H] Für n = 50 ist Satz HL damit die Aussage „D liegt unter einem ganzzahligen [50, 5, 46]-Code“, und der einzelne Skalar die Aussage „D liegt unter einem fraktionalen [50, 9/2, 46]-Code“. Für die Paarbasis D_c eines hypothetischen Codes ist X ⊇ L_c, eine projektive Gerade mit p + 1 = 8 Punkten.

[Ü/H] **Längenschranken helfen nicht.** Nach Ball–Lavrauw–Popatia Satz 14 gilt für einen treuen fraktionalen MDS-Code mit r = 9, h = 2, k = 5, r₀ = 1: n ≤ k − 2 + q + (q − 1)/(p − 1) = 3 + 49 + 8 = **60**. Für den an c untreuen 51er gilt nach Satz 15 n ≤ q + k − 1 + (q − p²)/(p − 1) = **53**. Beides lässt 50 bzw. 51 zu. Fraktionale Codes überschreiten die RS-Länge tatsächlich: über F₉ gibt es sechs Klassen [12, 5/2, 10] (Tabelle 3, Bemerkung 27), also Länge q + 3. Ein Beweis von X = ∅ kann also nicht über die Länge laufen. Er muss benutzen, dass D selbst ganzzahlig MDS der Länge q + 1 ist.

[N] Kontrollen bei p = 3 (`lift_p3.py`, vollständige Aufzählung von R*):

| Paarbasis | n | dim R* | Fünfermengen | X |
|---|---:|---:|---:|---|
| RS₄ projektiv (F₉) | 10 | 12 | 252 | leer (3¹² Skalare geprüft) |
| RS₄ affin (F₉) | 9 | 10 | 126 | 4 Punkte = genau 1 projektive Gerade |

Satz V (2) direkt: Für gute w haben alle 3⁸ Wörter von D + w höchstens 4 Nullblöcke (8 Stichproben). Für schlechte w hat mindestens ein Wort ≥ 5 Nullblöcke (20 Stichproben). Im affinen Fall ist X genau die Gerade {x⁴·λ : λ ∈ F₉*}/F₃*. Der letzte Lift ist eindeutig; er ist die ∞-Koordinate des doppelt erweiterten RS-Codes.

## 3. Satz HL-Δ: die verlangte Verallgemeinerung

**Satz HL-Δ.** Sei D eine additive [50, 4, 47]-Paarbasis über F₄₉: 50 Komponenten in F₇⁸, je vier direkt.

- (i) Hat für ein u die Fastebene D/u (49 Komponenten in F₇⁶, je drei direkt) bezüglich irgendeiner eingebetteten Körperstruktur K ≥ 26 K-lineare Komponenten, so ist X(D) = ∅.
- (ii) Teilt für ein Paar u, v die (Bruck-ergänzte) Spreizung S_{uv} von D/{u,v} mit einer regulären Spreizung R ≥ 35 Komponenten, so ist S_{uv} regulär und X(D) = ∅, oder S_{uv} ist Hall und D existiert nicht.
- (iii) Ist X(D) ≠ ∅, so gilt für alle u, v und alle regulären R: |S_{uv} ∩ R| ≤ 34, und 31 ≤ |S_{uv} ∩ R| ≤ 34 nur als genau zwei disjunkte Reguluswechsel. Alle Fastebenen D/u haben für alle K höchstens 25 K-lineare Komponenten.

*Herleitung.* (i) Korollar 26 (Nr. 461) gilt für den isolierten 49-Pseudo-Bogen D/u. Also ist D/u ganz K-linear. Für jedes v ist D/{u,v} = (D/u)/v der Quotient nach einer K-Geraden. Die 48 Bilder sind K-Geraden, also Komponenten der regulären Spreizung von K. Die Bruck-Ergänzung (Defizienz 2) ist eindeutig, also ist S_{uv} regulär. Satz HL (Nr. 462): X = ∅. (ii) Abstand+ (Nr. 427) ist ein reiner Spreizungssatz. δ = 50 − |S ∩ R| ≤ 15 < 20 erzwingt disjunkte volle Reguluswechsel, δ ∈ {0, 8}. δ = 0: HL. δ = 8: S_{uv} ist Hall(49). In D/{u,v} liefern die beiden Familien der Paarbasis Bögen der Form (HL-Beweis, Ü). Nr. 432 schließt jeden Bogen der Form in Hall(49) aus. (iii) ist die Kontraposition, mit D34 (Nr. 459) für 31–34. □

[H] **Was das für den Code bedeutet.** Für die Paarbasis D_c (Code verkürzt an c) ist D_c/u = N_{uc}, eine Fastebene des Codes, und D_c/{u,v} der Dreierschnitt {u, v, c}. Die Voraussetzungen (i) und (ii) sind dort schon durch Korollar 26 + N3 bzw. D34 + Nr. 360/432 ausgeschlossen. HL-Δ schiebt den Ausschluss von der Geraden auf den einzelnen Skalar, aber **nicht in eine neue Zone**. Für den Code bleibt genau die Zone aus (iii). Jede weitere Verallgemeinerung von HL braucht eine Aussage über Zweierquotienten mit |S ∩ R| ≤ 34. Für 31–34 ist das die Zweifach-André-Lage, darunter die 1339 Nicht-André-Typen (Nr. 459). Einen solchen Satz habe ich nicht. Der Weg über „Satz D für nahezu reguläre Ebenen“ scheitert schon am Ansatz: In der Zweifach-André-Lage sind ≥ 32 der 48 Bogengeraden desarguessche Geraden. Ein dualer Bogen dieser Größe in PG(2,49) liegt aber nicht zwangsläufig auf einem Kegelschnitt (die Segre-Schwelle liegt bei q − √q/4 + 7/4 = 49). Ich verfolge das nicht weiter.

## 4. Reduktion (P4): eine reine Stärke-4-Form

> **(P4).** Jeder additive [q+1, 4, q−2]-MDS-Code über F_{p²} (Pseudo-Bogen aus q + 1 Geraden in PG(7, p)) hat einen Zweierquotienten mit regulärer Spreizung.

[H] (P4) ⇒ kein additiver (q+2, q⁵, q−2)-Code. D_c ist ein solcher [q+1, 4]-Code, seine Zweierquotienten sind die Dreierschnitte durch c, und ein regulärer Dreierschnitt widerspricht Nr. 360/364 (oder HL). (P4) enthält **keine** Stärke-5-Information. Es ist eine Aussage über Objekte der Länge q + 1, für die nach Satz K (Nr. 357) die Länge q + 2 schon unmöglich ist.

[H] Einordnung: Sei (PE) „jeder q-Pseudo-Bogen in PG(5, p) ist zu einem Pseudo-Oval ergänzbar“ und (PO) „jedes Pseudo-Oval in PG(5, p) ist elementar“. Dann gilt (PE) ∧ (PO) ⇒ (P4): D/u ergänzt sich zu einem elementaren Pseudo-Oval. Dessen induzierte Spreizung bei v ist regulär und enthält die 48 Komponenten von D/{u,v}, und die Bruck-Ergänzung ist eindeutig. (PE) allein genügt nach Satz RA (Nr. 403) schon für den Widerspruch. (P4) ist davon unabhängig formuliert und braucht nur **einen** regulären Quotienten unter 1225.

[N] **p = 3, vollständig** (`paarbasen_p3.py`). Normalform: vier Achsen von F₃⁸, die fünfte Komponente als Diagonale, die übrigen fünf als Graphen (I, A, B, C) mit A, B, C ∈ GL₂(3). Diese Normalform ist ohne Einschränkung, weil je vier Komponenten direkt sind. Es gibt 2910 mit den Ankern verträgliche Graphen und 11 700 verträgliche Paare; alle 4-Teilmengen wurden per Rang geprüft. Ergebnis: **126** Normalformen (Mengen von fünf Graphen), und bei **allen** sind die 45 Zweierquotienten regulär. Am Vertreter ist X = ∅ (3¹² Skalare). (P4) gilt also bei p = 3. Das ist kein Beleg für p = 7: Bei p = 3 gibt es nur zwei Spreizungstypen, und Hall(9) trägt Bögen der Form (Nr. 432 erst ab s ≥ 7).

## 5. Satz MB: Momentenblindheit der Körperblöcke (zu Weg a)

[H] Sei A ein 49-Pseudo-Bogen in F₇⁶ (je drei Komponenten direkt) und 𝒥 die Menge der eingebetteten Körperalgebren K ≅ F₄₉ in End(F₇⁶). Für J ∈ 𝒥 sei b_J die Zahl der J-invarianten Komponenten. Dann gilt

    Σ_J C(b_J, k) = Σ_{F ⊂ A, |F| = k} t(F),   t(F) = #{J : F J-invariant}.

**Satz MB.**

1. Für k ≤ 4 ist t(F) unabhängig von F und von A, nämlich 21 für k = 4. Denn GL₆(7) wirkt transitiv auf einzelne, disjunkte Paare, direkte Tripel und Viererrahmen (drei Achsen + Diagonale, CK-Normierung). Die invarianten Körper eines Viererrahmens sind diag(J₀, J₀, J₀), also p(p−1)/2 = 21 Stück. Also ist Σ_J C(b_J, k) für k ≤ 4 für alle Pseudo-Bögen gleich; für k = 4 ist es 21·C(49, 4) = 4 449 396.
2. Für k = 5 ist t ∈ {0, 1, 21}. Dabei ist t = 21 genau bei skalarem Graphen, t = 1 bei einem Graphen in einem quadratischen Körper und sonst t = 0. Aus der Kappung b_J ≤ 25 (Korollar 26 im Code) folgt nur Σ_J C(b_J, 5) ≤ (21/5)·Σ_J C(b_J, 4) = 18 687 463,2.
3. [N] Die K-lineare Fastebene (Kegelschnitt ohne einen Punkt) hat exakt Σ_J C(b_J, 5) = 2 259 684 (1 889 244 Rahmen mit t = 1, 17 640 mit t = 21), also Faktor 8,27 unter der Kappung. Bei p = 5 sind es 58 800 gegen 278 300 (Faktor 4,73).

*Folgerung.* Eine Untergrenze vom Typ Σ_J f(b_J) aus ≤ 5-Punkt-Daten, die max b ≥ 26 erzwingt, müsste die Codefastebenen stärker körperkohärent machen als die lineare Fastebene. J3/J5 sind Sechs-Anker-Summen derselben Art; sie liefern nur Obergrenzen. Für (a) braucht es eine **punktweise** Aussage. Das deckt sich mit M2-I (Nr. 462) auf der Seite der Lochmomente.

## 6. Die genaue Hürde und der Vergleich mit (V∅)

[V] Nach §§2–5 lautet die verbleibende Aussage in drei gleichwertigen Fassungen (gleichwertig über Korollar 26, D34 und HL-Δ):

> **(H_K)** In einem hypothetischen additiven (51, 49⁵, 47)₄₉-Code hat eine Fastebene einen K-Block ≥ 26.
> ⇔ ein Dreierschnitt hat eine reguläre Sternspreizung
> ⇔ für ein c hat die Paarbasis D_c einen regulären Zweierquotienten (dann X(D_c) = ∅, im Widerspruch zu L_c ⊂ X).
>
> Hinreichend ohne Stärke 5: (P4).

**Genaue Hürde.** Nötig ist ein Linearitätssatz für q-Pseudo-Bögen in PG(5, 7) bzw. (q+1)-Pseudo-Bögen in PG(7, 7), deren sämtliche induzierte Spreizungen Abstand ≥ 16 von jeder regulären haben. Die Zone ist exakt durch §3 (iii) beschrieben. Eingang ist nur DD, gegebenenfalls mit der Kopplung aus MR. Die vorhandenen Werkzeuge treffen diese Zone nicht. Korollar 26 braucht ≥ 26 Blockkomponenten als Eingang, und D34/Abstand+ brauchen ≥ 35 reguläre Komponenten. Penttila–Van de Voorde braucht eine desarguessche Eingangsspreizung. Momente bis Ordnung 5 sind blind (MB), und Lochmomente zweiter Ordnung ebenfalls (M2-I). Ein Beweis muss nach Nr. 462 zudem die fast volle Länge benutzen.

**Vergleich mit (V∅).** (V∅) (Nr. 464) lautet: An jedem T mit nichtregulärem Stern und vollem MR ist eine der drei Fastebenen ergänzbar.

- Formal verschieden: (H_K) verlangt Linearität einer einzigen Fastebene irgendwo. (V∅) verlangt Ergänzbarkeit einer von drei Fastebenen an jedem T (oder an ≥ 15 938 Tripeln, Folgerung G). Linear ⇒ ergänzbar (Penttila–Van de Voorde), also ist (H_K) je Fastebene stärker und im Quantor schwächer. Keine der beiden folgt lokal aus der anderen.
- Im Kern gleich: Beide scheitern an genau demselben fehlenden Baustein. Aus DD-Daten einer Fastebene, deren Sterne alle nichtdesarguessch und weit von regulär sind, muss eine Körperstruktur (H_K) oder eine Ergänzung (V∅) gewonnen werden. Beide sind nur unter der Existenzannahme leer wahr und damit gleichwertig zur Nichtexistenz.

**Nach der Abbruchregel: Die Hürde fällt im Kern mit (V∅) zusammen. Stopp.**

## 7. Rechnungen und Reproduktion

[N] [`scripts/fernziel/staerke5_koerperblock_kern_opus/`](../../scripts/fernziel/staerke5_koerperblock_kern_opus/):

- `lift_p3.py`: Satz HL/V bei p = 3. Vollständige Aufzählung von R*, gute Skalare über alle Fünfermengen, Geraden in X, direkte Tiefes-Loch-Probe. Braucht numpy.
- `paarbasen_p3.py`: vollständige Normalformaufzählung der additiven [10, 4, 7]₉-Codes, Regularität aller 45 Zweierquotienten, X am Vertreter. Braucht numpy.
- `momente.py`: Satz MB, exakt über alle Fünferrahmen der K-linearen Fastebene bei p = 5 (53 130) und p = 7 (1 906 884). Nur Standardbibliothek.
- `run_all.sh`: prüft `SHA256SUMS`, rechnet alles und vergleicht zeilengenau mit `referenz.txt` (ohne Zeiten).

Laufzeit `sh run_all.sh`: etwa 2¾ min auf einem Kern. Alle Rechnungen sind deterministisch, ohne Zufall. Gesamtverbrauch mit Vorversuchen unter 15 CPU-Minuten; eine Reduktion nach der 2-Stunden-Regel war nicht nötig. Suchraum vor der Rechnung: R* bei p = 3 hat 3¹² = 531 441 Vektoren × 252 Fünfermengen; die Normalformsuche hat 2910 Kandidaten und 4,2 Mio. Paare. Bei p = 5 wären es 5⁴⁴ Skalare; ein X-Test ist dort nur strukturell möglich (HL), nicht durch Aufzählen.

## 8. Prüfstatus

- Neu und nicht gegengelesen: Satz V, HL-Δ (Verknüpfung), (P4) samt Einordnung, Satz MB, die p = 3-Aufzählung.
- Übernommen ohne neue Prüfung: Satz HL samt der „zwei Bögen der Form“ im Zweierquotienten (Nr. 462), Korollar 26 (Nr. 461), Abstand+ (Nr. 427), D34 (Nr. 459), Nr. 360/364/432, Satz RA (Nr. 403), Penttila–Van de Voorde (nach Kette §1.3), Ball–Lavrauw–Popatia Sätze 14, 15 und Tabelle 3 (im Original gelesen).
- Die Aussage zur Segre-Schwelle in §3 ist eine Einschätzung zur Aussichtslosigkeit, kein Satz.
- RUN_LOG, THEOREMS und STATUS sind nicht verändert (Auftrag).
