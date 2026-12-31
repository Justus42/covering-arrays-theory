# Obere MDS-Kante p = 11 – Schnittkriterien für die offenen Rang-7-Bahnen

30.12.2026 · Opus · Branch `claude/blissful-fermat-5h9ill` (Basis `main @ 0aaa0d4`, nach #897 und #903) · Theorie außerhalb der Stufen, **Gegenlese aus anderer Modellfamilie ausstehend**.
[Programme, Referenzausgabe](../../scripts/fernziel/mds_p11_schnitt/) · Vorgänger: [Rang 7, Restklasse](MDS_OBERE_KANTE_P11_RANG7_REST_OPUS.md) (Nachtrag 383), [Moonshot Astra](MDS_OBERE_KANTE_P11_MOONSHOT_ASTRA.md) (Nr. 429), [Rang 7 Opus](MDS_OBERE_KANTE_P11_RANG7_OPUS.md) (Nr. 430), [Rang 7 Astra](MDS_OBERE_KANTE_P11_RANG7_ASTRA.md) (Nr. 438)

Belegarten: **H** = Handbeweis in diesem Bericht, **R** = Rechnung mit eigenem Programm (deterministisch, Referenzausgabe), **R2** = zusätzlich unabhängig nachgeprüft (Python, andere Bahnen- und Zerlegungsrechnung), **S** = Schätzung oder Messung ohne Beweiskraft (Knuth-Stichprobe, Laufzeit), **L** = Eingang aus früherem Bericht, hier nicht neu geprüft.

## Ergebnis zuerst

**Kein neues Kriterium schneidet an Teilräumen der Dimension ≤ 3 in W/L. Die Abbruchregel greift.** Keine der 297 offenen Bahnen ist geschlossen. Geliefert werden die getesteten Kandidaten mit gemessener Schnittwirkung, zwei rangunabhängige Ausschlüsse für große k und die genaue Hürde.

| Aussage | Belegart | Wirkung |
|---|---|---|
| **Monotonie-Hürde:** Alle verwendeten Bedingungen (Deckung nach Lemma Z, Rahmen nach Lemma R, Rangtest, Breite (H), G/D/S) sind für das Überleben von U nach oben abgeschlossen. Ein Teilraum R kann deshalb nur geschnitten werden, wenn **jeder** Siebenerraum über R scheitert. Das ist ein Überdeckungsproblem über alle 4-Flächen durch R, kein lokaler Test. | H (§2) | erklärt, warum fast alle Knoten Dimension 4 haben |
| **Lemma Z⁺ / R⁺:** Mz = 0 gilt für jedes Ziel w ∈ U, das keine Permutation ist (Isotropie wird nicht gebraucht). Zeilen aller Paare bekannter aktiver Punkte und Zulässigkeit gegen alle bekannten aktiven Punkte sind notwendig. | H (§3) | Knoten (Schätzung) bei k = 300/340 um Faktor 12 bis 26 kleiner, bei k = 100 um 2,6, bei k = 4 um 1,5; **Rechenzeit je Bahn nicht kleiner** |
| **κ-Lemma:** Für jede aktive Richtung w gibt es eine Klasse s ∉ {0, 1}, in der für alle 55 Richtungen D eine nicht kollineare aktive Zerlegung w = u + v mit v(D) = s·w(D) existiert. | H (§4) | in W 69 Bahnen, **alle unter den 728 mit leerem Pool**; bei k ≤ 400 keine einzige |
| **Satz F (W-Fixpunkt bei eigener Schwelle):** 941 Bahnen sind in keinem Rang minimale Ankerbahn: 728 mit leerem Pool (bekannt) und **213 neu** (k von 656 bis 1 219) | H (§5) + R2 (alle 941 Zeugnisketten, 29 263 Schritte, in Python nachgeprüft) | rangunabhängig; keine der 297 |
| **W-Rangtest mit Q-Zertifikat:** 174 Bahnen belegt (vorher 203 nur modulo p, ohne Zertifikat); 29 weiter nur modulo p | H (Nr. 429) + R (§6) | rangunabhängig; keine der 297 |
| **In jedem Rang ausgeschlossen: 947 von 1 664 Ankerbahnen** (728 + 219 neu; Vereinigung von Satz F und Rangtest) | R | Rang 7, 8, 9; offen für Rang 8/9: 717 Bahnen |
| Andere Bahnordnung hilft nicht: Ohne Bahnminimalität (Schwelle 1) kostet eine Bahn 7,8 · 10⁸ (k = 700) bis 1,05 · 10⁹ Knoten (k = 1 810) | S (§7) | gleich teuer wie die schwerste offene Bahn |

**Genaue Hürde (§2, §7).** Die offenen Bahnen haben k ≤ 346. Dort ist fast jedes Paar zulässig, jede Zeile hat 40 bis über 500 Bildpunkte, und jede bekannte notwendige Bedingung wird beim Vergrößern von U nur leichter erfüllbar. Information, die nach unten wirkt, liefern nur (a) Punkte, die in der exakten Partition ausgeschlossen wurden, und (b) bekannte aktive Punkte über die Bahnminimalität (Lemma R⁺, Bit 4/8). (b) verkleinert den Baum, verteuert aber jeden Knoten im gleichen Maß, weil der Aufbau der Rahmenzeilen schon jetzt die Laufzeit bestimmt (S: bei k = 340 75 von 93 s). Für einen Schnitt an Dimension ≤ 3 fehlt eine Bedingung, die beim Vergrößern von U **schwerer** wird.

## 1. Rahmen und Bezeichnungen (L)

Wie im [Vorgänger](MDS_OBERE_KANTE_P11_RANG7_REST_OPUS.md) §1 bis §3: W = Formen auf Z₁₁ mit Summe 0 modulo Konstanten, dim W = 9; aktive Richtungen sind Permutationen (isotrop); U = ⟨A⟩ vom Rang 7; Anker k = Bahn des bahnminimalen nichtorthogonalen aktiven Paares (a, b) = (id, b_k); L = ⟨a, b⟩; die 550 Zeilen (t, D) zu den Zielen a + t b; Lemma Z (zulässige Fremdspalte in jeder Zeile), Lemma R (Rahmenpaare), Rangtest mit Q-Zertifikat (`cert.h`). Offene Bahnen: `anker_schwer.txt` (297, alle k ≤ 346).

## 2. Monotonie-Hürde (H)

Sei 𝒫(U) die Eigenschaft „U übersteht alle Tests“: Deckung jeder Ankerzeile und jeder Rahmenzeile durch eine zulässige Spalte mit beiden Teilen in U, und die Ankerspalte liegt im Spann der übrigen Spalten in U.

**Behauptung.** U ⊆ U′ und 𝒫(U) ⇒ 𝒫(U′).
*Beweis.* Die Spaltenmenge mit beiden Teilen in U wächst mit U. Eine gedeckte Zeile bleibt gedeckt, der Spann der Fremdspalten wächst, die Zulässigkeit hängt nur von Bahnen ab, nicht von U. Die Breite (H) aus Nr. 438 verlangt mindestens 10 Kandidaten außerhalb jeder Hyperebene; mit 𝒫(U) als Kandidatenmenge gilt dasselbe. □

**Folge.** Ein Knoten der Suche ist ein Teilraum R ⊇ L mit dim(R/L) ≤ 3. Ein Test, der nur R sieht, kann R nicht verwerfen, solange R ⊆ U für ein U mit 𝒫(U) denkbar bleibt. Verwerfen heißt: Jede 4-Fläche Π durch R/L in PG(6, 11) verletzt eine Zeile. Bei 550 Zeilen mit je 40 bis 500 Bildpunkten trifft jede einzelne Zeile fast jede solche Fläche. Der Ausschluss entsteht erst durch das Zusammenspiel vieler Zeilen auf der letzten Stufe. Gemessen (L, Vorgänger §5): bei k = 300 liegen 1,76 von 1,8 · 10⁶ Knoten in Dimension 4, bei k = 100 9,8 von 9,9 · 10⁷.

Nach unten wirkt nur zweierlei: In der exakten Partition ausgeschlossene Punkte (verbotene Punkte) und die Bahnminimalität gegen bekannte aktive Punkte (§3). Beides ist in `r7plus.cpp` umgesetzt.

**Gemeinsame Fourierprodukte mehrerer Zeilen.** Die Variablen z_{x,y} = c_x c_y verschiedener Ziele sind disjunkt, denn ein Paar von Vektoren hat genau eine Summe. Das lineare Gesamtsystem ist blockdiagonal. Mehrere Zeilen desselben Ziels sind im Rangtest schon zusammengefasst. Neue lineare Information entsteht so nicht. Kopplungen zwischen Zielen gibt es nur nichtlinear über Galois (c_{mx} = σ_m(c_x)); das nutzen die Transpositionsregel (Nr. 429) und das κ-Lemma (§4).

## 3. Lemma Z⁺ und Lemma R⁺ (H), Messung (R, S)

**Lemma Z⁺.** Ist w ∈ U keine Permutation, so gilt Mz = 0 für die Zerlegungen w = x + y in Permutationen aus U.
*Beweis.* Wie Nr. 429 (Astra §1): 0 = Σ_{x+y=w} c_x c_y ζ^{k·y(D)} für alle k, denn für k ≠ 0 ist f(u)f(u + kD) = 0, und für k = 0 ist der Koeffizient von f·f = f bei w gleich c_w = 0, da w keine Permutation und damit inaktiv ist. Summanden mit x = 0 oder y = 0 enthalten c_w = 0. Kollineare Zerlegungen x = (1 − s)w, y = sw bräuchten sw als Permutation, also w als Permutation. Damit bleiben nur Zerlegungen in zwei nichtkollineare Permutationen, und die Fourierinversion in k gibt die Zeilen. Die Bedingung w·w ≠ 0 aus Nr. 429 wird nur für diese beiden Ausschlüsse gebraucht. □

**Lemma R⁺.** Seien x, y bekannte aktive Punkte (orthogonal oder nicht) und s ≠ 0 mit w = x + s y keine Permutation. Dann hat die Spalte (x, sy) einen Wert z ≠ 0, und in jeder der 55 Zeilen von w, die diese Spalte trifft, gibt es eine weitere Spalte (u, v) mit z ≠ 0. Ihre Teile u, v sind aktiv. Jedes Paar aus u, v und einem bekannten aktiven Punkt ist gleich, orthogonal oder von Bahn ≥ k. □

Umsetzung in `r7plus.cpp` (Bitmaske EXTRA; EXTRA = 0 ist `rang7.cpp`): 1 = Zeilen der Paare (a, x), (a, y), (b, x), (b, y) je Rahmenpaar; 2 = Kreuzpaare zwischen Rahmenpunkten; 4 = neue Zeilen nur mit Spalten, die gegen **alle** bekannten aktiven Punkte zulässig sind; 8 = vorhandene Zeilen nach jedem Rahmenschritt nachfiltern.

**Knuth-Schätzung, FR = 2, 30 Proben (S, Referenzausgabe §6):**

| k | EXTRA = 0 (`rang7.cpp`) | 4 | 12 | 13 | Faktor 0 → bestes |
|---|---|---|---|---|---|
| 4 | 1,04 · 10⁹ | 1,04 · 10⁹ | 1,03 · 10⁹ | 6,75 · 10⁸ | 1,5 |
| 100 | 9,15 · 10⁷ | 7,21 · 10⁷ | 5,56 · 10⁷ | 3,58 · 10⁷ | 2,6 |
| 300 | 1,86 · 10⁶ | 5,51 · 10⁵ | 3,87 · 10⁵ | 1,57 · 10⁵ | 12 |
| 340 | 1,01 · 10⁶ | 2,27 · 10⁵ | 1,72 · 10⁵ | 3,94 · 10⁴ | 26 |

Keine Probe erreicht einen deckenden Raum (geschätzte Raumzahl 0). Die Wirkung von R⁺ wächst mit k. Bei den kleinsten k, die den Aufwand der 297 Bahnen bestimmen (Referenzausgabe des Vorgängers §6: Bahnen mit k ≤ 100 tragen 3,58 · 10¹⁰ der 4,18 · 10¹⁰ Knoten, 86 %), bleibt sie bei Faktor 1,5 bis 2,6.

**Vollaufzählung zum Vergleich (R für Knoten, S für Zeiten; Referenzausgabe §7):**

| Anker, FR | EXTRA | Knoten (R) | Rahmen (R) | Zeit (S, einzeln) |
|---|---|---|---|---|
| k = 300, FR 2 | 0 | 1 635 818 | 1 546 | 105 s |
| | 4 | 483 589 | 1 546 | 106 s |
| | 8 | 430 639 | 1 412 | 155 s |
| | 12 | 348 047 | 1 412 | 152 bis 168 s |
| k = 340, FR 1 | 0 | 1 717 831 | 57 | 94 s |
| | 13 | 523 378 | 57 | 83 s |

Vorrechnung (S, nicht im Paket): k = 340, FR 2: EXTRA = 0 1 025 633 Knoten in 93 s, EXTRA = 12 177 188 Knoten in 144 s; EXTRA = 7 (Bits 1, 2, 4) bei k = 300: 132 710 Knoten in 603 s.

Alle Läufe enden mit 0 Räumen, 0 unbehandelt; die Positivkontrollen (Anker 3, die ersten 10 Räume über O(3)) finden mit EXTRA = 0, 4, 12 alle 10 Räume, und alle 10 fallen (Referenzausgabe §5). Lemma R⁺ ist also sicher, aber die Zeit je Bahn bleibt gleich: Bei k = 340 entfallen ohne R⁺ 75 von 93 s auf den Aufbau der Rahmenzeilen (davon 23 s Zerlegungen), nur 13 s auf die Knoten der Dimension 4. Bit 8 kostet zusätzlich das Nachfiltern. Hochgerechnet bleiben die 297 Bahnen bei mehreren hundert CPU-Stunden.

**Zweite Ankerwahl.** Bit 4 ist genau die Bahnminimalität über alle bekannten Paare, also die „zweite Ankerwahl“ mit schärferer Zulässigkeit. Mehr gibt die Minimalität nicht her, ohne zusätzliche aktive Punkte zu kennen.

## 4. κ-Lemma (H) und Messung (R)

**Lemma.** Sei w aktiv und D = e_i − e_j. Für s ∈ F₁₁ setze N_s(D) = Σ c_u c_v über die geordneten nichtkollinearen Zerlegungen w = u + v in Permutationen mit v(D) = s·w(D). Dann ist N₀ = N₁ = 0, und für s ∉ {0, 1} ist N_s(D) = κ_s(w) := c_w/11 − c_{(1−s)w} c_{sw}, unabhängig von D. Mindestens ein κ_s(w) ist ≠ 0, sonst hat F Rang 1.

*Beweis.* Wie in Lemma Z⁺ gilt Σ_{x+y=w} c_x c_y ζ^{k·y(D)} = c_w·[k = 0], jetzt mit c_w ≠ 0 und allen Summanden. Inversion in k gibt für jedes j: Σ_{y(D)=j} c_x c_y = c_w/11. Da w(D) ≠ 0, ist j = s·w(D) eine Bijektion. Die kollinearen Summanden sind c_{(1−s)w} c_{sw}, für s = 0, 1 gleich c_w c₀ = c_w/11 (c₀ = 1/11). Das gibt N₀ = N₁ = 0 und die Formel für κ_s.
Sind alle κ_s = 0, so gilt mit g(r) = 11·c_{rw}: g(1 − s) g(s) = g(1) für alle s. Galois σ_m (c_x ↦ c_{mx}) gibt g(a) g(b) = g(a + b) für a + b ≠ 0. Induktiv g(r) = g(1)^r, und g(2) g(10) = g(1) gibt g(1)^{11} = 1. Also |g(1)| = 1, d. h. w·u ist auf F konstant. F liegt in einer affinen Hyperebene von H mit |H|/11 = |F| Elementen, ist also diese Hyperebene. Dann sind nur die Vielfachen von w aktiv, Rang 1. □

**Test in W.** Mit w = a und w = b (beide aktiv): Für mindestens eine der Klassen {2, 10}, {3, 9}, {4, 8}, {5, 7}, {6} (s und 1 − s durch Tausch von u, v) muss jede der 55 Richtungen D eine Zerlegung haben, deren Teilpaare mit a, b, u, v zulässig sind (`kappa.cpp`).
**Ergebnis (R, Referenzausgabe §1):** 69 Bahnen fallen, alle unter den 728 mit leerem Pool. Für k ≤ 400 sind alle fünf Klassen voll gedeckt. Das κ-Lemma bringt bei den offenen Bahnen nichts, weil kleine k fast jede Zerlegung zulassen (§2).

## 5. Satz F: W-Fixpunkt der Paarverbote bei eigener Schwelle (H, R2)

**Satz F.** Für eine Ankerbahn k setze anfangs tot = {Bahnen < k}. Eine nichtorthogonale Bahn q ≥ k stirbt, wenn eine Zeile (t, D) ihres Paares (id, b_q) keine Fremdspalte (x, y) hat, deren nichtorthogonale Teilpaare (x, y), (id, x), (id, y), (b_q, x), (b_q, y) alle lebende Bahnen haben. Stirbt k selbst, so ist k in **keinem** Rang die minimale Ankerbahn.

*Beweis.* Angenommen, k ist minimal. Sei 𝒜 die Menge der Bahnen nichtorthogonaler aktiver Paare; 𝒜 ⊆ {q ≥ k} und k ∈ 𝒜. Induktion über die Todesreihenfolge: Ist q ∈ 𝒜, so bringt eine Symmetrie (wie bei der Bahnnormierung, L) ein aktives Paar der Bahn q auf (id, b_q). Das Ziel id + t·b_q ist nicht isotrop, also keine Permutation. Nach Nr. 429 hat jede Zeile neben der Ankerspalte eine Spalte mit z ≠ 0, deren Teile aktiv sind und in U ⊆ W liegen. Ihre nichtorthogonalen Teilpaare sind aktive Paare, also in 𝒜 und nach Induktion lebend. Die Bahn q stirbt also nie, insbesondere nicht k. Der Rang geht nicht ein, die Spalten werden in ganz W genommen. □

Das unterscheidet sich vom Fixpunkt im Vorgänger (§5, „0 Bahnen“): Dort fehlte die Schwelle k, also die Bahnminimalität.

**Rechnung.** `tabelle.cpp` legt alle 49 907 773 Fremdspalten der 1 664 Paare mit Zeilenmaske und Teilpaarbahnen ab, `fixpunkt.cpp` rechnet den Fixpunkt je k und gibt eine gekürzte Zeugniskette aus (jeder Schritt: Bahn q, Ziel t, Richtung D). `pruef_fix.py` prüft jede Kette unabhängig mit den Bahnen und Zerlegungen aus `gegen.py`.

**Ergebnis (Referenzausgabe §2, §3):** 941 Bahnen tot. 728 davon mit Kettenlänge 1, das ist genau der leere Pool des Vorgängers (unabhängige Bestätigung der 728). **213 neu**, k von 656 bis 1 219, Ketten mit 2 bis 424 Schritten, zusammen 28 535 Schritte. `pruef_fix.py` bestätigt alle 941 Ketten (29 263 Schritte). Unter den 297 offenen Bahnen: 0. Bei kleinem k stirbt fast nichts: bei k = 300 nur 2 von 1 392 Bahnen, bei k = 100 und k = 4 je eine (Vorrechnung, nicht im Paket).

## 6. W-Rangtest mit Zertifikat (R)

Liegt für ein t die Ankerspalte schon in W außerhalb des Spanns aller zulässigen Fremdspalten, so ist k in keinem Rang minimal (Nr. 429, Rangtest mit U = W; jeder kleinere Raum hat weniger Spalten). `wrang.cpp`: Vortest modulo 2³¹ − 1, dann Q-Zertifikat aus `cert.h`. Nur ein belegter Ausschluss zählt.

**Ergebnis (Referenzausgabe §4):** Von den 936 Bahnen ohne leeren Pool fallen modulo p 203 (wie im Vorgänger), davon **174 mit Zertifikat**; 29 bleiben ohne Zertifikat und zählen nicht. Kleinste belegte Bahn k = 460. Satz F und Rangtest überschneiden sich in 168 Bahnen, Vereinigung **219**. Unter den 297 offenen Bahnen: 0.

## 7. Bahnordnung und volle Zulässigkeit (S)

Die Bahnminimalität ist die einzige Quelle der Zulässigkeit. Eine andere Bahnordnung verschiebt nur, welche Bahnen früh kommen; die früh getesteten Bahnen haben dann kaum Verbote. Messung mit Schwelle 1 (alle Paare zulässig, FR = 2, 30 Proben): 7,78 · 10⁸ Knoten bei k = 700 und 1,05 · 10⁹ bei k = 1 810 (Referenzausgabe §6), gegenüber 1,04 · 10⁹ für k = 4 mit Bahnminimalität. Jede Bahn kostet dann so viel wie die schwerste offene Bahn (k = 4). Umordnen hilft nicht.

## 8. Übertragung auf Rang 8 und 9, allgemeines Rangargument

- **In jedem Rang:** 728 (leerer Pool) + 213 (Satz F) + 174 (W-Rangtest), zusammen **947 Bahnen** (R). Diese können in Rang 8 und 9 nicht minimale Ankerbahn sein. Für Rang 8 und 9 bleiben **717 Bahnen**, darunter alle 297 in Rang 7 offenen.
- **Lemma Z⁺, R⁺, κ-Lemma** gelten in jedem Rang (H). In Rang 8 ist die Deckung nach Opus (Rang 6, L) fast immer erfüllt; die Last liegt beim Rangtest je Hyperebene. R⁺ verkleinert dort die Spaltenmengen und damit den Spann, das stärkt den Rangtest. Gemessen ist das nicht.
- **Einschätzung allgemeines Rangargument:** Nicht in Sicht. Alle W-Tests sind rangunabhängig und lassen 717 Bahnen stehen. Ein Argument, das mit sinkendem Rang stärker wird, gibt es nur über den Rangtest (weniger Spalten in kleinerem U), und dieser verliert bei Rang 8 und 9 genau dort an Wirkung, wo die kleinen k liegen. Die Monotonie-Hürde (§2) gilt in jedem Rang. Ohne eine Bedingung, die beim Vergrößern von U schwerer wird, bleibt es bei Aufzählung je Rang.

## 9. Aufwand und Grenzen

- Rechenzeit dieser Arbeit: rund 3 CPU-Stunden Vorrechnungen (S, geschätzt) und drei Läufe von `run_all.sh` mit je rund 68 CPU-Minuten. Die Referenzausgabe stammt aus dem ersten Lauf; dort war ein `comm`-Abgleich (κ-Ausschlüsse außerhalb leerer Pools) mit numerisch sortierter Eingabe aufgerufen, die Zeile wurde nach der Korrektur auf den richtigen Wert 0 gesetzt. Der Lauf mit dem endgültigen Skript stimmt mit der Referenz überein. Eine Schließungsrechnung wurde nicht gestartet: Lemma R⁺ senkt die Zeit je Bahn nicht, eine Ausweitung der Vollaufzählung ohne neues Kriterium war ausgeschlossen.
- Die günstigsten 40 der 297 Bahnen ließen sich mit `rang7.cpp` in rund 1,3 CPU-Stunden schließen (S: 6,95 · 10⁷ Knoten nach den Schätzungen des Vorgängers, Referenzausgabe dort §6, bei gemessen rund 0,065 ms je Knoten für k = 300). Das ist eine Entscheidungsfrage, kein Ergebnis.
- Die Bahnnormierung und die Symmetrie, die (id, b_q) erreicht, sind L (Vorgänger §1, Astra/Helium). Satz F nutzt nur, dass jedes nichtorthogonale aktive Paar auf seinen Bahnvertreter abgebildet werden kann.
- THEOREMS, RUN_LOG und STATUS sind auf Anweisung nicht geändert.

## Reproduktion

```
cd scripts/fernziel/mds_p11_schnitt
sha256sum -c SHA256SUMS
JOBS=4 bash run_all.sh      # 68 CPU-Minuten, 25 min Wandzeit mit 4 Kernen; vergleicht mit ausgabe.txt
```

Benötigt `../mds_p11_rang7_rest` (Header, `gegen.py`, Ankerlisten; per SHA256SUMS geprüft), g++ und Python 3. Speicher: rund 1 GB je Fixpunkt-Prozess, Tabelle 0,9 GB im Temporärverzeichnis.
