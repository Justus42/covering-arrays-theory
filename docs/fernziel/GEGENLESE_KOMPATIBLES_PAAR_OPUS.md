Außerhalb der Stufen. Fremdgegenlese, kein Status. `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

# Gegenlese Stärke 5: Inkompatible Sterne im Matrixprodukt, Ordnung 49 (Nachtrag 396)

31.12.2026 · Opus (Claude Code, Anthropic) · Autor der Vorlage: Dot (OpenAI), also eine andere Modellfamilie · Lesestand `main @ b39ef64`

Gelesen:
- [`STAERKE5_KOMPATIBLES_PAAR_DOT.md`](STAERKE5_KOMPATIBLES_PAAR_DOT.md), vollständig, und Dots Prüfer unter [`scripts/fernziel/staerke5_kompatibles_paar_dot/`](../../scripts/fernziel/staerke5_kompatibles_paar_dot/) (`marks.cpp`, `dd.cpp`, `audit.cpp`, `audit.py`, `second.py`, `replay.sh`);
- [THEOREMS](../THEOREMS.md) Nr. 452, 453 (Zeilen);
- [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), Nachträge 391, 394, 396, 397;
- dazu aus [`STAERKE5_REGULAERE_DICHTE_DOT.md`](STAERKE5_REGULAERE_DICHTE_DOT.md) §0, §1.1, §2 (D2/D4), §5 (Satz S) und §6, weil KP49 diese Definitionen und Eingänge benutzt.

Prüfskripte: [`scripts/fernziel/gegenlese_kompatibles_paar_opus/`](../../scripts/fernziel/gegenlese_kompatibles_paar_opus/). `opus_search.cpp` und `checks.py` sind eigener Code. Dots Programme habe ich nur laufen lassen: `run.sh` vollständig (Rückgabe 0, Referenz identisch, „all checks OK“, 102 s) und `marks.cpp` allein, um Dots Zeilenlisten mit meinen Klassen zu vergleichen.

Belegarten:
- **[H✓]**: Handbeweis Zeile für Zeile nachvollzogen.
- **[R]**: eigene exakte Rechnung mit eigenem Code.
- **[E]**: eigenes Argument dieser Gegenlese, ungeprüft (C).

Bezeichnungen wie bei Dot: V = F_p⁶, Achsen L_a, L_b, L_i, C = G_a ∩ G_b, L_j = {(A_j x, B_j x, x)}, Q_j = B_j A_j⁻¹, nach Normierung A ∈ G₀*, B ∈ H*, H ≠ G₀.

---

## Teil 1. Urteil

### 1.0 Übersicht

| Nr. | Aussage | Fundstelle | Urteil | Begründung |
|---|---|---|---|---|
| K1 | V = L_a ⊕ L_b ⊕ L_i; jedes L_j (j ∉ {a,b,i}) ist {(A_j x, B_j x, x)} mit A_j, B_j ∈ GL₂ | §2.1 | **hält** [H✓] | L_j ∩ (L_a+L_b) = 0 (DD mit a,b) macht L_j zum Graphen über L_i. A_j x = 0 hieße L_j ∩ (L_b+L_i) ≠ 0, verboten durch DD(j,b,i); B_j analog mit DD(j,a,i). |
| K2 | A_j ∈ A₀K_b*, B_j ∈ B₀K_a* für j ∈ C∖{i}; K_a, K_b sind die induzierten Körper auf V/(L_a+L_b); Kompatibilität ⇔ K_a = K_b | §2.1 | **hält** [H✓, R] | Siehe 1.1. Die Orientierung ist richtig: K_b ist der Körper von R_b auf dem Bild von L_i in V/L_b, und die Projektion L_i → V/(L_a+L_b) ist ein K_b-äquivarianter Isomorphismus. Da Körper als Mengen verglichen werden, gibt es keine Vorzeichenwahl. `checks.py` prüft das literal an je 40 Zufallsfällen (inkompatibel/kompatibel: 28/12 bei p = 5, 30/10 bei p = 7). |
| K3 | A_j paarweise verschieden (DD(j,k,b)), B_j paarweise verschieden (DD(j,k,a)) | §2.1 | **hält** [H✓] | A_j = A_k ergibt (0,(B_j−B_k)x,0) ∈ (L_j+L_k) ∩ L_b. |
| K4 | Q_j ∈ F*MG* mit F = B₀K_aB₀⁻¹, G = A₀K_bA₀⁻¹, M = B₀A₀⁻¹; inkompatibel ⇔ M⁻¹FM ≠ G; Q_j sind verschiedene Steigungen von S_i mit invertierbaren Differenzen | §2.2 | **hält** [H✓] | B₀k_ak_bA₀⁻¹ = (B₀k_aB₀⁻¹)·M·(A₀k_bA₀⁻¹). M⁻¹FM = A₀K_aA₀⁻¹ und G = A₀K_bA₀⁻¹, also Gleichheit genau bei K_a = K_b. Invertierbare Differenzen kommen aus DD(i,j,k). |
| K5 | H ⊗ G → M₂(F_p) ist ein Isomorphismus für H ≠ G; \|H*G*\| = (p−1)(p+1)², bei H = G nur q−1 | §2.2 (MP) | **hält** [H✓, R] | Der Beweis mit G = span(I,U) ist vollständig. [R]: alle 441 bzw. 100 geordneten Körperpaare bei p = 7 bzw. 5 haben genau diese Produktgrößen. |
| K6 | Jedes Q im nichtdegenerierten Block hat genau p−1 Darstellungen; die Richtungen von A und B sind durch Q bestimmt | §2.3 | **hält** [H✓, R] | f M g⁻¹ = f′M g′⁻¹ ⇒ f′⁻¹f ∈ F ∩ MGM⁻¹ = F_p I. [R] literal in `checks.py`. |
| K7 | Zeilen-/Spaltenkapazität: höchstens p−1 je Richtung | §2.3 | **hält** [H✓] | Folgt aus K3 und K6: Eine Richtung enthält nur die p−1 Skalarvielfachen. |
| K8 | Zellkapazität p−2 | §2.3 | **hält** [H✓, R] | Bei p−1 Punkten in einer Zelle wären α ↦ β und α ↦ β/α Bijektionen von F_p*, also ein vollständiges Mapping der zyklischen Gruppe gerader Ordnung. Das Wilson-Argument (Produkt 1 statt −1) schließt das aus. [R]: Bei p = 5, 7 gibt es keine solche Permutation. |
| K9 | Eingänge U = ∅, {1}, {1,3}, {1,2}, {1,6} (p = 7) bzw. ∅, {1}, {1,2}, {1,4} (p = 5) decken jede Sternspreizung mit ≤ 2 Wechseln | §3.1 | **hält** relativ zu Satz S [H✓, R] | y ↦ ty dreht alle Normklassen um Norm(t); Inversion durch Vertauschen. [R]: alle 22 bzw. 11 Mengen \|U\| ≤ 2 sind skaliert ein Typ. Satz S ist übernommen und als Nr. 453 B. |
| K10 | Markierung: alle geordneten Paare; Norm-1-Reduktion auf p+1 erste Komponenten; unsichtbare Komponenten bleiben in der Karte | §3.2 | **hält** [H✓, R] | (x,y) ↦ (x,ty) mit Norm(t) = 1 erhält die Spreizung, fixiert 0 und ∞ und ist auf jeder Normklasse transitiv. Mehr Steigungen können nur Überlebende hinzufügen. [R]: Ohne Reduktion (alle 2 450 Markierungen) entsteht dieselbe Klassenmenge. **Präzisierung:** Der „Zweitlauf“ mit DD-Suche (`p7flow`) lief mit reduzierten Markierungen. Der Lauf mit allen Markierungen (`p7raw`) wurde nur kanonisiert, nicht durchsucht. Wegen gleicher Bahnmengen ist das ohne Folgen. |
| K11 | Alle 21 bzw. 10 eingebetteten Körper; vollständige Partition von GL₂ in Doppelnebenklassen der Größen q−1 und (p−1)(p+1)² | §3.3 | **hält** [R] | Eigene Erzeugung über alle T mit irreduziblem charakteristischem Polynom (nicht T² = N). Die Partition wurde je Paar durch direkte Bahnbildung (f,g) ↦ fMg geprüft. |
| K12 | Symmetriereduktionen: Linksnormierung mit M⁻¹, simultane Konjugation T, Wirkung Q ↦ hQg, Registrierung ganzer Bahnen | §3.4 | **hält** [H✓, R] | Siehe 1.2. Alle drei Operationen sind Basiswechsel des Teilsystems (in L_b; in L_a, L_b, L_i gleichzeitig; in L_a und L_b). Die Registrierung überspringt nur Listen, die schon äquivalent sind. [R]: Meine kanonische Form ist von der Reihenfolge unabhängig. Ihre Klassenmenge ist gleich dem Bild von Dots Zeilen (siehe 1.4). |
| K13 | Die vier Dreiertypen sind alle Dreier; (DD*) ist die exakte Form des 6×6-Rangs | §4.1 | **hält** [H✓] | Die Fälle 3 Achsen, 2+1, 1+2 und 0+3 sind erschöpfend. Für 0+3: Abziehen der ersten Blockspalte, dann Rechtsmultiplikation mit diag(ΔA_j⁻¹, ΔA_k⁻¹). ΔA ist invertierbar, weil es die Differenz zweier verschiedener Elemente derselben Nebenklasse von G₀* ist. Rang 6 ⇔ det(S_v(j) − S_v(k)) ≠ 0. Die Bedingung ist symmetrisch im Tripel. |
| K14 | Ausschlussbaum vollständig: Invariante, Färbungsschranke, Wurzelwahl | §4.2, `dd.cpp` | **hält** [H✓, R] | Siehe 1.3. |
| K15 | DD14: 6 756 Bahnen, 0 Überlebende; DD13: 13 178 Bahnen, 0 Überlebende | §4.3 | **hält** [R] | Eigene Suche (andere Schranke, literale 4×4-Determinante statt S_v): 3 234 bzw. 6 045 Klassen, 0 Überlebende. Dots Lauf reproduziert. |
| K16 | Kontrolle p = 5: Ziel 9 fällt; Ziel 8 hat drei Überlebende mit je 165 direkten Dreiern | §4.3 | **hält** [R], mit Präzisierung | Eigene Rechnung: Ziel 9 ergibt 0 von 252 Klassen. Ziel 8 ergibt 3 von 553 Klassen. Alle drei liegen in Dots Zeilen und sind literal mit 11 Räumen und 165 direkten Dreiern geprüft. **Präzisierung:** Zwei der drei Zeugen, die `dd.cpp` ausgibt (Zeilen 26 und 130), sind dieselbe 8-Menge. Die drei Bahnen sind verschieden, die ausgegebenen Zeugen aber nur zwei. |
| K17 | `second.py`: tatsächliche Maxima 8, 8, 9, 10, 9 in je einem Maximalfall | §4.3 | **hält** für die gewählten Fälle; Präzisierung | Das globale lokale Maximum ist 11 [R]. Mit Filter 14 und Suchziel 11 gibt es 16 Klassen mit literal vollständig direkten 14er-Systemen; Ziel 12 fällt in allen 11 088 Klassen. |
| K18 | \|C\| ≥ 15 für jedes gegenseitig gute Paar | §5 | **hält** [H✓] | Unter 47 Indizes außer a, b sind höchstens d_a + d_b ≤ 2·16 schlecht. d ≤ 2(p+1) gilt, weil zwei Wechsel höchstens 16 Komponenten aus R entfernen. b ∈ G_a und a ∈ G_b sind hier schon herausgenommen. |
| K19 | Anwendung von DD14 | §5 | **hält** [H✓] | Bei Inkompatibilität liegen die ≥ 14 Steigungen von C∖{i} nach K4 in **einer** nichtdegenerierten Doppelnebenklasse der Karte von S_i mit Achsen (L_a, L_b). Lemma L (K9–K12) erfasst diese Karte und diesen Block. K13–K15 schließen 14 Punkte aus. Gebraucht werden: ≤ 2 Wechsel an a, b (Zählung) und an i (Lemma L). |
| K20 | Mindestens 392 gegenseitig gute Paare | §5 | **hält** [H✓, R] | 1 176 − 49·16. Jede fehlende gegenseitige Kante verbraucht eine gerichtete schlechte Kante. |
| K21 | Schluss auf Korollar 49′: vollständige lokale Starrheit | §5 | **hält** relativ zu Nr. 453 [H✓] | KP49 liefert ein gegenseitig gutes Paar mit kompatiblen dominanten Trägern. Das ist genau der Eingang von 49′ (Nachtrag 394 §4, Nachtrag 397 B). Die Abgrenzung in §5/§6 (kein unbedingter Ausschluss der Ordnung 49) ist richtig. |
| K22 | Stärkere lokale Fassung: ≥ 14 gemeinsame gute Indizes und ein i mit ≤ 2 Wechseln ⇒ kompatibel | §1, §4.3 | **hält** [H✓, R] | 14 = i + 13, also DD13. Nach eigener Rechnung (DD12) reicht schon \|C\| ≥ 13. |
| K23 | p = 5-Nebenfolgerung (ein Wechsel): b ≥ 13, alle Blocksterne passend, b(19−b) ≤ 25 ⇒ b ≥ 18, Widerspruch zu 2p−2+d = 14 | §5 | **hält** [H✓], mit Präzisierung | Die Zählung aus 391 §2 lautet b(q−d−b) ≤ q−b. Dot hat rechts q−b durch q ersetzt. Das ist gültig, aber nicht scharf: Scharf folgt b ≥ 19. Der Schluss bleibt gleich. |
| K24 | Abgrenzung: keine symbolische Schranke für allgemeines p, kein Ausschluss ohne Zweiwechselannahme | §6 | **hält** | Keine Formulierung im Bericht geht darüber hinaus. |

**Gesamturteil:** Alle 24 geprüften Aussagen halten. Keine Aussage braucht eine Korrektur. Vier Präzisierungen (K10, K16, K17, K23) betreffen Wortlaut oder Schärfe, nicht den Schluss. Satz KP49 und die Folgerung über Korollar 49′ halten unter den angegebenen Voraussetzungen: höchstens zwei Regulus-Ersetzungen je Stern; Satz S und 49′ als Eingänge, beide Nr. 453 B.

### 1.1 Zu K2: Orientierung der Körper auf dem Doppelquotienten

In V/L_b ≅ L_a ⊕ L_i sind die Bilder von L_a und L_i Komponenten von R_b, weil a, i ∈ G_b. Also sind sie K-invariant für den Körper K von R_b, mit Einschränkungen K|_{L_a}, K|_{L_i}. Ein Graph {(Tx, x)} ist genau dann K-Linie, wenn T k|_{L_i} = k|_{L_a} T für alle k. Für ein festes invertierbares A₀ dieser Art kommutiert A₀⁻¹T mit K|_{L_i}. Der Zentralisator eines Körpers in M₂ ist der Körper selbst, also T ∈ A₀·K|_{L_i}. Das ist D_A = A₀K_b mit K_b = K|_{L_i}.

Der Körper auf V/(L_a+L_b) = (V/L_b)/L̄_a ist der Quotientkörper. Die Projektion L_i → V/(L_a+L_b) ist bijektiv und vertauscht mit K, weil L_i invariant ist. Daher ist der transportierte Körper genau K_b. Dasselbe gilt für K_a über V/L_a. Kompatibilität (391 §1.1: Gleichheit der eingebetteten Körper) ist daher K_a = K_b in End(L_i).

`checks.py` rechnet diese Kette literal nach. Es wählt Operatoren diag(T_a, T_i) mit T² = N, löst die invarianten Graphen durch Durchprobieren aller Matrizen und vergleicht. Ergebnisse:
- Die Steigungsmenge hat (p−1)(p+1)² Elemente genau bei verschiedenen Körpern auf L_i, sonst q−1.
- Die Darstellungszahl ist p−1 bzw. q−1.

### 1.2 Zu K12: Zulässigkeit der Symmetriereduktionen

Die Daten eines Falls sind die Steigungsliste P ⊆ F*MG* einer Karte. Ein Teilsystem ist eine Auswahl von Paaren (A,B) mit A ∈ G*, B ∈ F*M, BA⁻¹ ∈ P und allen Dreiern direkt. Drei Abbildungen erhalten diese Struktur samt allen Dreierbedingungen:

1. B ↦ M⁻¹B, also Q ↦ M⁻¹Q. Das ist ein Basiswechsel in L_b; F*M wird zu H* mit H = M⁻¹FM.
2. (A,B) ↦ (TAT⁻¹, TBT⁻¹), also Q ↦ TQT⁻¹. Das ist derselbe Basiswechsel T in L_a, L_b und L_i; G, H werden zu TGT⁻¹, THT⁻¹.
3. (A,B) ↦ (g⁻¹A, hB) mit h ∈ H*, g ∈ G₀*, also Q ↦ hQg. Das ist ein Basiswechsel in L_a und L_b.

In allen drei Fällen bleiben die Determinantenbedingungen erhalten (det(XYZ) = det X det Y det Z). Dot wählt T mit kleinstem erreichbarem H-Index und registriert die Bahn unter (3). Damit wird jeder Rohfall auf eine äquivalente Liste abgebildet, und die Deduplizierung entfernt nur äquivalente Listen. Es geht nichts verloren.

Dots Bahnen sind nicht die vollen Bahnen der zulässigen Gruppe: Konjugation mit Elementen von N(G₀) ∩ N(H), die nicht in H*G₀* liegen, ist zusätzlich erlaubt. Das erzeugt nur Redundanz. Meine kanonische Form nimmt diese Konjugationen mit. Die Gruppe H*×G₀*/F_p* wirkt einfach transitiv auf H*G₀* (384 = 384 bei p = 7). Ich minimiere daher über alle Gruppenelemente, die ein Listenelement auf I schicken. Das ist eine Klasseninvariante, unabhängig von der Reihenfolge. Ergebnis: 6 756 → 3 234 und 13 178 → 6 045 Klassen, jeweils mengengleich mit dem Bild von Dots Zeilen.

### 1.3 Zu K14: Vollständigkeit des Ausschlussbaums

Invariante von `dd.cpp` bei gewählter Menge X, Rest P und Graph A:
- (i) Für k ∈ P und x, y ∈ X ist {x,y,k} direkt, und k ist mit jedem x paarverträglich.
- (ii) Für eine Kante k–l in A ist {x,k,l} für jedes x ∈ X direkt, und k, l sind paarverträglich.

Beim Hinzufügen von j gelten:
- P′ = P ∩ A[j] erhält (i) für die neuen Paare (x,j);
- A′[k] = A[k] ∩ center(j)[k] ∩ P′ erhält (ii) für das neue Zentrum j.

Weil (DD*) im Tripel symmetrisch ist (beide Seiten sind „6×6-Rang voll“), reicht ein Zentrum je Tripel.

Die gierige Färbung ist eine obere Schranke für Cliquen in A. Im rückwärts durchlaufenen Präfix sind nur noch Ecken mit Farbe ≤ c übrig, also Cliquengröße ≤ c. Der Abbruch bei `colors[l] < need` ist korrekt.

Die Wurzel ist die kleinste gewählte Steigung, mit fester erster Hebung. Das ist zulässig: (A,B) ↦ (tA,tB) ist eine Symmetrie, die alle Steigungen festhält und auf den p−1 Hebungen einer Steigung transitiv wirkt. Spätere Zentren werden nur aus größeren Steigungen gewählt. Bei positiven Blättern prüft `validate()` alle Dreier erneut.

Meine eigene Suche benutzt eine andere Schranke (verschiedene Steigungen im Rest) und den literalen 4×4-Block [[ΔA_j, ΔA_k],[ΔB_j, ΔB_k]] statt S_v. Sie kommt zu demselben Befund.

### 1.4 Eigene Rechnung (R)

`opus_search.cpp` ist unabhängig von Dots Code:
- eigene Matrixkodierung;
- Körper über irreduzible charakteristische Polynome;
- Spreizungen aus F_{p²}-Arithmetik mit Konjugation als x^p, Spreizungseigenschaft durch Punktzählung geprüft;
- Karten durch Lösen des 4×4-Systems;
- Doppelnebenklassen durch Bahnbildung;
- eigene kanonische Form;
- eigene DD-Suche.

Dots `marks.cpp` erzeugt nur die Vergleichslisten.

| Lauf | Fälle nach Kapazität | Klassen (eigene Form) | Bild von Dots Zeilen | Überlebende |
|---|---:|---:|---|---:|
| p = 7, Ziel 14, einfache Kapazität | 137 478 | 3 234 | 6 756 → 3 234, gleich | **0** |
| dito, alle 2 450 Markierungen | 154 754 | 3 234 | gleich | (nicht erneut gesucht) |
| p = 7, Ziel 13, Fluss | 265 794 | 6 045 | 13 178 → 6 045, gleich | **0** |
| p = 7, Ziel 12, Fluss | 508 754 | 11 088 | (kein Dot-Lauf) | **0** |
| p = 7, Filter 14, Suchziel 11 | 137 478 | 3 234 | – | 16 (literal je 14 Räume, 364 Dreier direkt) |
| p = 5, Ziel 9, Fluss | 11 116 | 252 | 514 → 252, gleich | 0 |
| p = 5, Ziel 8, Fluss | 23 338 | 553 | 1 249 → 553, gleich | 3 (alle in Dots Zeilen, je 165 Dreier direkt) |

Bei p = 7 zähle ich 1 214 exakte Karten, Dot 1 216. Ohne Reduktion sind es 1 352 gegen 1 351. Die Abweichung kommt von der Basiswahl in den Achsen. Exakte Karten sind nur bis auf Links-/Rechtsmultiplikation bestimmt, und diese wird über die Doppelnebenklassen vollständig abgedeckt. Die Klassenmengen stimmen überein.

Folge aus den Läufen: Im Modell von Lemma L ist das Maximum zusätzlicher gemeinsamer Punkte bei p = 7 genau 11, bei p = 5 genau 8. Ein inkompatibles Ankerpaar hat also höchstens \|C\| ≤ 12. KP49 braucht 15.

Reproduktion: `sh scripts/fernziel/gegenlese_kompatibles_paar_opus/run_all.sh`, rund 9 Minuten auf 4 Threads. Darin läuft auch Dots `run.sh`. Die Ausgabe wird mit `ref.txt` verglichen, die keine Zeiten enthält (SHA-256 `c067781b2cadc23ea082dfbde62e1176a28d1fae5a1e15b2f933a89b8c62b650`, auch in `SHA256SUMS`).

---

## Teil 2. Was sich ergibt (vermutet)

1. **[V] Symbolische Schranke 2p−2.** Die gemessenen Maxima sind 8 = 2p−2 (p = 5) und 11 = 2p−3 (p = 7). Vermutung: In einem nichtdegenerierten Segre-Block einer Spreizung mit ≤ 2 Wechseln haben DD-Systeme höchstens 2p−2 Punkte. Mit \|C\| ≥ q−2−4(p+1) > 2p−1 für p ≥ 7 würde das DD14 durch einen Handbeweis ersetzen. Ein Test bei p = 11 wäre mit demselben Verfahren machbar, aber teurer.
2. **[V] Reserve in der Zählung.** Wegen \|C\| ≤ 12 (eigene DD12-Rechnung) reicht für KP49 schon d_a + d_b ≤ 34 statt 32, also zwei schlechte Indizes mehr je Paar. Für drei Wechsel an einem Anker genügt das ohne Zusatzargument nicht (47 − 16 − 24 = 7). Vermutlich hilft die Reserve nur dort, wo von den zusätzlich gewechselten Komponenten höchstens zwei sichtbar und schlecht sind. Das ist nicht geprüft.
3. **[V] Zertifikat.** Die 3 234 Klassen mit voller Normalisatorsymmetrie und die Schranke „verschiedene Steigungen“ ergeben ein kleines, reihenfolgeunabhängiges Zertifikat. Es eignet sich vermutlich für einen späteren Lean- oder Prüfprotokoll-Lauf besser als die 6 756 reihenfolgeabhängigen Bahnen.
