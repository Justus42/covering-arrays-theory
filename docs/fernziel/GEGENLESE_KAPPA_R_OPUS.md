Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Opus: Lemma Z · Quadratisches Wachstum der Würfelkonstanten (Astra, Nachtrag 390)

30.12.2026 · Claude Code (Anthropic, Opus) · Lesestand `main @ 0aaa0d4` (nach #903) · Gegenstand: [`LEMMA_Z_KAPPA_R_ASTRA.md`](LEMMA_Z_KAPPA_R_ASTRA.md) (Astra, OpenAI) mit [`scripts/fernziel/lemma_z_kappa_r_astra/`](../../scripts/fernziel/lemma_z_kappa_r_astra/). Kontext: [THEOREMS](../THEOREMS.md) Nr. 449, 450; [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md) Nachtrag 389, 390; [`LEMMA_Z_ANKERKOPPLUNG_OPUS.md`](LEMMA_Z_ANKERKOPPLUNG_OPUS.md) (Definition κ_r, Korollare H1–H3). Andere Modellfamilie als die Autorin.

Eigenes Prüfpaket: [`scripts/fernziel/gegenlese_kappa_r_opus/`](../../scripts/fernziel/gegenlese_kappa_r_opus/) (`run_all.sh`, `reference.txt` ohne Zeiten, `SHA256SUMS`). Es ist nach dem Text von §§2–6 geschrieben. Astras `check.py` habe ich nicht als Vorlage benutzt. Nur seine Ausgabe habe ich verglichen und zur Erklärung einer Abweichung den Ergänzungsteil gelesen (Zeilen 225–262). Laufzeit etwa 2,5 Minuten auf einem Kern (Intel Xeon 2,1 GHz), Python 3.13, NumPy 2.5. THEOREMS, RUN_LOG und STATUS sind nicht geändert.

Bezeichnungen wie bei Astra: `b = C(r,2)`, `q = pL`, `L = 2^d`, `m = q/2`, `N = q^{r−2}`, `I_T`, `J_A`, `X_B`, `Z`, `g_B`, `F`.

---

## Teil 1 – Urteil

| Nr. | Aussage | Fundstelle | Urteil | Begründung (Kurzform) |
|---|---|---|---|---|
| 1 | Grobe Komponente: `E I_T = 1/p`, verschiedene `I_T` gemeinsam `1/p²`, `E` grob von `J_A` gleich `1/p²` | §2 „Grobe Komponente“ | **hält**, Begründung ungenau | Richtig über die Prüfvektoren: Der duale Code von RS[r, r−4] ist MDS[r, 4]. Die Prüfung zu `R∖T` hat genau diesen Träger, zwei verschiedene Träger sind linear unabhängig. „Jede hat eine eigene Koordinate“ trifft das nur ungefähr. Exakt geprüft für r = 4 … 10 (Rang über F_p). |
| 2 | Feine Komponente: jedes einzelne fehlende Symbol eindeutig ergänzbar; daraus (2) | §2 „Feine Komponente“, (2) | **hält** | Je Paar A und Achse ℓ ist die d×d-Teilmatrix der Bedingungen invertierbar. Exakt über F_2 für r = 4 … 10, mit und ohne freies Zusatzbit (Teil A). Bei r = 4 im Würfel: `#J_A = N/(pq)` und Spaltenzahl je Schnitt gleich `I_T` (Teil B). |
| 3 | Hälften: gleichzeitige Wahl in allen Schnitten durch dieselbe Fläche, komplementär an jeder Achse | §2 „Auswahl“ | **hält** | Der Wert `c_{A,i}` ist wohldefiniert, weil die r−3 Gleichheiten `f^k = f^{k'}` Teil von `J_A` sind. Daher ist keine nachträgliche 2-Färbung nötig. Komplementarität ist die Identität `[j>k] ⊕ [k>j] = 1` bei gleichem `u_{T,i}`. Ohne die Versätze gäbe es ungerade Kreise (für r = 4 von Hand: drei Flächen `{1,2},{1,3},{1,4}` paarweise im Schnitt), die Versätze schließen sie aus. Exakt: (G) und (K) für r ≤ 10; im Würfel r = 4 zerlegt jede Schnittachse sich genau einmal (32 Schnitte). |
| 4 | Formel (3): `d_B = mJ_B + Σ_{T⊃B} I_T + X_B` exakt | §2 „Vorgabe“ | **hält** | Für \|A∩B\| = 1 liegt jeder Beitrag in `T = A∪B`, für A = B im Term `mJ_B`, für disjunkte im Term `X_B`. Im Würfel r = 4 auf allen 6N Flächen exakt bestätigt (p = 3, 5, 7). |
| 5 | Ergebnis geradeneinfach und blockierend | §3.3, §5, §6 | **hält**, mit Präzisierung | P selbst ist **nicht** geradeneinfach, auch nicht innerhalb eines Schnitts. Die Flächen `{i,j}` bei `x_k = a` und `{i,k}` bei `x_j = b` schneiden sich in der i-Geraden `(·, b, a)`. Diese trägt zwei Wörter, wenn `b ∈ H_j` und `a ∈ H'_k` liegen. Das sind bis zu drei Kollisionen je ausgezeichnetem Schnitt, bei r = 4 deterministisch 30 in 32 Schnitten. §3.3 Fall 2 („Übereinstimmung außerhalb von B, A∩B ≠ ∅“) erfasst genau diese Fälle: höchstens ein Wort je Fläche, Kosten O(N/(pq)). Die gepackten Wörter haben Abstand ≥ 3 zu allem. Die Reparatur erhält die Geradeneinfachheit. Im Würfel nach Streichung, Ergänzung und Reparatur: geradeneinfach, blockierend, Satz K in allen sechs Orientierungen. |
| 6 | §3.1: `E_y Z(Z−1) = O(p⁻²)` | §3 Teil 1 | **hält** | Punktweise `E X_B ≤ (Zahl der A)·L/m`; Paare verschiedener Einträge `≤ 1/(m(m−1))` bei O(L²) Paaren; Doppelzählung desselben Eintrags `O(1/(pq))`. Trend: `p²·E Z(Z−1)` = 44,2 / 44,0 / 44,6 / 44,3 / 44,3 / 44,4 / 44,2 für p = 5 … 23. |
| 7 | §3.2: Mittel von `X_B` über die dritte Achse `O(1/p)` | §3 Teil 2 | **hält** | Fall „A trifft T“: deterministisch höchstens L Wörter, also Mittel ≤ 1/p. Fall „A disjunkt zu T“: qL Flächen, Chernoff `(e/4)^{8L}`, Vereinigung über `O(q^{r−3})` Schnitte geht gegen 0, da L linear in q wächst. Gemessen: `p·max = 0,5` für alle p. |
| 8 | §3.3: Konfliktzahl `O(|P|/p)`, Streichung von `O(N/p²)` Einträgen | §3 Teil 3 | **hält** | Fall 1 kostet je Wort `(r−2)/m`, Fall 2 mit A∩B ≠ ∅ höchstens ein Wort je Fläche, Fall 2 disjunkt im Mittel `L/m`. Würfel: 43/37/34 Konfliktpaare, 38/36/32 Streichungen bei p = 3/5/7. Die meisten sind die Schnittkollisionen aus Nr. 5. |
| 9 | §4: Verträglichkeit, (5) mit `M_{R∖B}F = g_B`, punktweise `F = 1 − Z + O(1/p)`, Abschneiden `O(1/p²)`, Masse (6) | §4 | **hält** | Verträglichkeit und Wohldefiniertheit von `a_V` exakt (r = 4). Alle Randverteilungen von F stimmen ganzzahlig mit `g_B`. Masse genau `N + N/(2p) − |P|` (96, 800, 2016). Die Konstante `a_U = (C(r,3) − (r−2))/p − X_B` ist bestätigt. `p·max|F − (1−Z)| = 4,5` für alle p. Trend `p²·E|F − F_cut|`: 14,3 / 20,9 / 29,7 / 32,6 / 36,7 / 38,2 / 40,6 (p = 5 … 23). Das ist steigend mit kleiner werdenden Zuwächsen, verträglich mit einer Schranke der Größenordnung 50. Ein Beleg ist das nicht. Der Beweis in §4 ist vollständig: `|F| ≤ (Z−1) + O(1/p)` auf `{Z ≥ 1}`. |
| 10 | Rundungslemma (Nibble) | §5 | **hält** | Bekannter Satz in fraktionaler Form: J. Kahn, *A linear programming perspective on the Frankl–Rödl–Pippenger theorem*, Random Structures Algorithms 8 (1996) 149–157. Ein Matching der Größe `(1−o(1))·Σf` existiert, wenn die gemeinsame Last o(1) ist. Astras Skizze ist in ihren Schritten richtig. Geprüft: Produktformel einschließlich der Kanten mit `|e∩U| = b`, Mittel und Varianz der neuen Last, Summenformel `η(1−bη)Σs^k = (1−bη)(1−s^t)`. Die gemeinsame Last `2/q` folgt aus `w ≤ 2/q²`, also aus `F ≤ 2` auf `{Z = 0}`. Das gilt erst für große p; bei r = 4 ist dort `F = 1 + 4,5/p`. |
| 11 | Trefferidentität: `#getroffene B-Flächen = N(1 − EF) + O(N/p²)` | §5 Schluss | **hält** | Exakte Form `= N(1−EF) − N·E(V_B−1)_+` im Würfel für alle B bestätigt. |
| 12 | Reparatur mit Stoppschwelle `Kq` | §6 | **hält** | ≥ q²/2 Wahlen, je Schnitt Wahrscheinlichkeit ≤ `2/q^a`, `E e^Y ≤ exp(2b(e−1)q)`, Vereinigung `C(r,3)q^{r−3}e^{−q} < 1`. |
| 13 | Bilanz: gleicher Überschuss je Orientierung, `ε = N/(2p) + O(N/p²)` | §1 (1), §4 (6), §6 | **hält**, Konstante groß | Eine Orientierung zahlt Überschuss nur auf ihren eigenen ausgezeichneten Flächen (je `m−1 + O(r)`). Die Wörter der anderen Orientierungen decken ihre übrigen Flächen genau einmal (Nr. 4). Den Sollüberschuss zahlt man daher einmal, nicht b-mal. Satz K im Würfel bestätigt. Die Konstante in `O(N/p²)` ist groß. Bei r = 4 fehlen vor der Reparatur je Orientierung etwa `N·E(V_B−1)_+ + (M_sign − M_cut)`, das sind 125 + 219 Flächen bei p = 7. Grob gilt `ε ≈ N/(2p)·(1 + c/p)` mit c in der Größenordnung 10¹–10². |
| 14 | Beitrag jeder Orientierung zu D: `b·(N/(pq))·m(m−1)` Kreuzungen, Überschneidungen ≤ N/p | §6 „Kreuzungen“ | **hält** | `Pr(J_A = J_B = 1) ≤ 1/(pq²)` über eine Achse in A∖B. Fein: Rang der vereinigten Bedingungen ≥ 2d (r ≤ 10). Grob: Kodimension ≥ 3 (r ≤ 10). Würfel: alle verbliebenen Kreuzungen haben h ≥ 2. `Kreuzungen/(q·N/(2p))` = 2,39 / 2,64 / 2,76 → 3 = b/2 (p = 3/5/7). |
| 15 | Genau zwei Treffer: `Σ_{h≥3}(h−1) = O(qN/p²)`, `#{h=2}/(qε) = b/2 + O(1/p)` | §6 | **hält** | `Σ_y C(h,2) = Σ_F n_F(n_F−1)` ist bei Geradeneinfachheit exakt (Würfel: 13 098 / 33 990 / 58 292). Der Vergleich `n_F` gegen `max(1, t_F)` mit Zuwachs ≤ 2q ist richtig. |
| 16 | Erweiterung auf alle großen q (`F_2^d × Z/t`, Einbettung in `[q]^r`, zweite Reparatur) | §6 Schluss | **hält** | Die Summe-null-Bedingung erhält die eindeutige Ergänzung; L wächst linear in t. Einbettung: Fehlende Flächen `O(q^{r−3})`, also ε um `O(N/q)` größer, D nimmt nicht ab, `#{h=2}` fällt um `O(N)`. Beides ist klein gegen `qN/p`. „o(N)“ ist hier sogar O(N/q). |
| 17 | `liminf_q κ_r(q) ≥ r(r−1)/4` für jedes feste r ≥ 4 | Ergebnis, §6 | **hält** | Folgt aus Nr. 13–16. Neu ist das erst ab r = 6 (r = 4: 3 < 4 aus Nr. 450; r = 5: 5 = 2r − ⌈2√r⌉; r = 6: 15/2 > 7). Bei kleinem q sieht man es nicht: Bei r = 4 und p ≤ 7 liegt `D/(qε)` mit meiner Ergänzung bei 0,64–1,07, mit Astras bei 1,59 (Nr. 20). |
| 18 | (K) aus Nr. 449 (Korollar H3) ist falsch | Ergebnis | **hält** | `limsup_q κ_r/r² ≥ (r−1)/(4r) → 1/4 ≠ 0`. Die Implikation „(K) ⇒ Lemma Z“ bleibt richtig. Ihre Voraussetzung ist unerfüllbar. |
| 19 | Grenzwert von `K_r/(r(r−1))` existiert, zwischen 1/4 und 1/3, „höchstens 1/3 − 1/30 000 000 (Stand C)“ | Ergebnis | **hält mit Korrektur** | Existenz aus H2(a) (Monotonie überträgt sich auf limsup), untere Schranke aus Nr. 17. Die obere Konstante ist nach Heliums Korrektur K9 (Nachtrag 389, Nr. 450, B) nur `1/3 − 1/60 000 000`. Der Text verweist noch auf den alten Stand. |
| 20 | Über H1 ist der Faktor vor Q bei festem r höchstens 4 | Ergebnis | **hält**, präzisiert | H1 ergibt `d/Q ≥ (q−1)q² / (κ_r(q)·q(q+1)(q+2)/(r(r−1)) − (q²+q−1)) = r(r−1)/κ_r(q)·(1 + O(1/q))`. Mit dem liminf gilt `≤ 4 + o(1)` für **jedes** große q, nicht nur entlang einer Teilfolge. Mit Nr. 450 ist der Faktor bei r = 4 sogar nur 3. Das gilt für die Route über κ_r, also das schlechteste Würfelverhalten. Die mittlere Ungleichung von Satz H mit arrayspezifischem `Σ_K D_K` ist davon nicht betroffen. |
| 21 | Kontrollrechnungen | §7 | **hält** | `run_all.sh` hier in 4,6 s, Ausgabe gleich `reference.txt`. Unabhängig übereinstimmend: `plant = 960`, `signed_mass = 800`, Nenner 16 000 und die Form der Z-Verteilung. Abweichend wegen Seed und Ergänzungsregel: ε 1206 gegen 1086, D 76 855 gegen 33 164. Astra kappt das Packen nicht (737 > ⌊M⌋ = 670) und repariert mit dem lexikographisch ersten zulässigen Punkt. Das häuft Reparaturwörter und erzeugt viele Punkte mit h ≥ 3 (8652 gegen 787). Ich kappe bei ⌊M⌋ wie im Beweis und repariere zufällig. Beide Ergänzungen sind nur Funktionsproben. |

**Gesamturteil.** Die Konstruktion hält. Ergebnis ist `liminf_q κ_r(q) ≥ r(r−1)/4` für jedes feste r ≥ 4, also ist (K) aus Nr. 449 falsch. Zu korrigieren ist eine Konstante: obere Schranke `1/3 − 1/60 000 000` statt `1/30 000 000`. Zu präzisieren sind zwei Punkte: Die Vorgabe P ist schon innerhalb eines Schnitts nicht geradeneinfach (das erfasst §3.3), und die Fehlerkonstanten sind groß. Ich sehe keine Lücke. Die Grenzübergänge sind Handbeweise. Die Rechnungen prüfen die exakten Identitäten (r = 4 im vollen Würfel, §2 algebraisch bis r = 10) und den Verlauf der Fehlerterme in p (p ≤ 23, L = 8 fest).

### Zu Schwerpunkt 1 (§§1–2)

Die Wahl der Hälften ist ein Färbungsproblem. Für jede Achse i bilden die ausgezeichneten `{i,·}`-Flächen die Knoten. Zwei Knoten sind verbunden, wenn sie in einem gemeinsamen Schnitt mit `I_T = 1` liegen. Bei r = 4 hat dieser Graph Dreiecke, sobald `{1,2}`-, `{1,3}`- und `{1,4}`-Flächen paarweise einen Schnitt teilen. Mit Astras Gleichungen ergibt das Dreieck

`bit(123,1)@b = bit(124,1)@a = bit(134,1)@c = bit(123,1)@b ⊕ 1`,

also einen Widerspruch. Die Versätze `[j>k]` sind genau ein Kozyklus, der alle ungeraden Kreise verbietet. Allgemein muss man das nicht prüfen: `c_{A,i} := f^k_{A,i}` ist auf `{J_A = 1}` für alle k gleich, also eine Funktion der Fläche. In jedem Schnitt lesen beide Flächen dasselbe `u_{T,i}` (es hängt nur von `x_{−T}` ab) mit entgegengesetztem Versatz. Teil A bestätigt das als Identität affiner Formen für alle `(T,i)`, r ≤ 10.

### Zu Schwerpunkt 2 (Bilanz)

Die Bilanz beruht auf (3). Sie ist exakt, und `g_B` ist dadurch auf jedem Dreierschnitt verträglich. Der Satz-K-Zwang (gleicher Überschuss in allen Orientierungen) wird nicht durch Wörter erkauft. Er wird durch die Vorgabe selbst erfüllt: In einem Schnitt mit `I_T = 1` liegen `3m = q + m` Wörter. Jede der drei Orientierungen sieht dort q − 1 einfach besetzte Flächen und eine Fläche mit m + 1 Wörtern. Je Schnitt ist `D_T/(q ε_T) = 3m/q = 3/2`, global `b/2` (Nr. 14).

### Zu Schwerpunkt 3 (§6)

Ich habe keine Einwände. Die Reihenfolge der Grenzübergänge (erst L → ∞ bei festem p, dann p → ∞) wird überall eingehalten. Bei fester Größe L = 8 wächst der Rundungsverlust relativ zu `N/p²` mit p (Würfel: ε − N/(2p) = 6,1 / 14,5 / 21,6 in Einheiten `N/p²`). Das ist kein Widerspruch, sondern der Grund für diese Reihenfolge.

### Zu Schwerpunkt 4 (Folgerungen)

(K) ist falsch (Nr. 18). Die Umrechnung über H1 stimmt (Nr. 20). Die Formulierung in Nachtrag 390 („Die Würfelhierarchie liefert bei festem r höchstens den Faktor 4 vor Q“) ist richtig, wenn „Würfelhierarchie“ H1 mit κ_r meint.

---

## Teil 2 – Was sich ergibt (vermutet, nicht bewiesen)

1. **Diagonale Form bleibt offen.** H1 gilt für jedes r ≤ n. Es genügt daher schon `κ_{r(q)}(q) = o(r(q)²)` entlang einer einzigen Folge `r(q) → ∞` mit `r(q) = o(q)`, um Lemma Z zu erhalten. Astras Satz betrifft nur festes r. Die Konstruktion braucht `q ≥ p·2^d` mit `d ≥ 3·C(r−1,3)`. Mit Zufallsfunktionalen statt reservierter Bits reichen nach Teil A schon `d = 3, 7, 11, 14, 17, 19, 21` für r = 4 … 10 (Astra: 3 … 252), also etwa `2r + O(1)`. Vermutung: Mit in r gleichmäßigen Konstanten reicht die Konstruktion bis `r ≈ c·log q`. Eine diagonale Bedingung käme dann erst für `r(q) ≫ log q` in Frage. Die Gleichmäßigkeit in r habe ich nicht geprüft. Die Konstanten wachsen mindestens wie `C(r,3) + b/2` (bei r = 4 ist `p·E Z = 7`).
2. **Vermutung `lim K_r/(r(r−1)) = 1/4`.** Die obere Schranke 1/3 kommt von `κ_3 = 2` je Dreierschnitt (H2(a) mit s = 3). In Astras Konstruktion hat jeder aktive Schnitt nur das Verhältnis 3/2 (drei Halbflächen). Die Muster mit `κ_3 ≈ 2` („Zeile und Spalte voll“, W3) verlangen volle Flächen. In hoher Dimension zwingt Satz K dann Überschuss in alle Orientierungen des Schnitts (Ankerkopplung §5.3). Vermutet: Das mittlere Schnittverhältnis ist für r → ∞ höchstens 3/2 + o(1).
3. **Kleine q zeigen das quadratische Wachstum nicht.** Die Fehlerkonstante in (1) ist schon bei r = 4 groß, grob `c/p` mit c in der Größenordnung 10¹–10² (Teil 1, Nr. 13). Vermutung: Für r = 6 übertrifft die Konstruktion die Gitterschranke 7 erst bei p in der Größenordnung von Tausenden, also bei q ≫ 10⁶. Messungen von κ_r bei kleinem q (Enumeration, lokale Suche) sind für die Frage nach K_r dann nicht aussagekräftig.

---

## Anhang – Prüfpaket

Aufruf aus dem Repository:

    bash scripts/fernziel/gegenlese_kappa_r_opus/run_all.sh

| Datei | Inhalt |
|---|---|
| `bits.py` | Teil A: §2 als affine Formen über F_2. Eindeutige Ergänzung (E), Gleichheit der `f^k` (G), Komplementarität (K) und Paarrang (P) für r = 4 … 10. Grobe Komponente als Rang über F_p. Kleinste Bitzahl mit Zufallsfunktionalen (je 10 Versuche, Seed 20261230). |
| `wuerfel.py` | Teil B: volle Konstruktion bei r = 4, d = 3, p = 3, 5, 7 (q = 24, 40, 56; Seeds 4490–4492, Ergänzung und Reparatur Seed + 1, + 2). Geprüft werden (2), die Hälften, (3), Z, Konflikte, Verträglichkeit, (5) ganzzahlig, Masse, Abschneiden, Kürzen und die Trefferidentität. Dann gewichtet-zufällige Ergänzung mit Kappe ⌊M⌋ und Reparatur. Am Ende Geradeneinfachheit, Blockierung, Satz K, Paaridentität, Kreuzungen, ε, D und h-Verteilung. |
| `trend.py` | Teil C: Fehlerterme aus §§3–4 für p = 5, 7, 11, 13, 17, 19, 23 bei L = 8, schichtweise und exakt. |
| `reference.txt` | Referenzausgabe ohne Zeiten. |
| `SHA256SUMS` | Prüfsummen aller fünf Dateien. |

Belegart: Teil A ist exakte Rechnung für die genannten r. Teil B ist exakte Rechnung für ein Beispiel je p. Teil C ist exakte Rechnung je p, der Grenzverlauf ist nur Indiz. Die Urteile zu §§3–6 beruhen auf Handprüfung.
