Außerhalb der Stufen, ungeprüft, kein Status.

# Lokaler Test bei p = 11 — Zeilenprofile, Lochbedingung, Symmetrien

26.12.2026 · Ein Ziel: das lokale Modell aus [Dot §3](MDS_OBERE_KANTE_PACKUNGEN_DOT.md) (Nr. 408) bei p = 11 entscheiden, über die Leave-Zerlegungen aus [Gegenlese Teil 2 Punkt 1](GEGENLESE_PACKUNGEN_OPUS.md) und Astras Zeilensymmetrien ([MDS_LOKALTEST_P11_ASTRA.md](MDS_LOKALTEST_P11_ASTRA.md)). Ausgangsstand main `938767e1`. [Code und Zertifikate](../../scripts/fernziel/mds_lokaltest_p11_opus/). Gegenlese aus anderer Modellfamilie ausstehend.

**Urteil.** Das lokale Modell bei p = 11 ist **nicht entschieden** (Abbruchregel greift). Entschieden sind: die Zeilenprofil-Abzählung samt Leave-Typen (Beweis), eine neue lokale Bedingung H (Beweis), der Ausschluss jeder Zeile mit Symmetrie der Ordnung 2 (DRAT), damit die vollständige Liste der symmetrischen Zeilen (Astras 550 Typen, alle Profil (5,5,0)), und der Ausschluss symmetrischer lokaler Modelle in den unten genannten Fällen (DRAT). Es hängt am asymmetrischen Fall: Für die Profile (6,3,1) und (7,1,2) ist nicht einmal bekannt, ob es eine Zeile gibt, und das volle Modell ist für SAT ohne Symmetrie zu groß.

| Nr. | Ergebnis | Belegart | Geltungsbereich |
|---|---|---|---|
| 1 | **Zeilenprofile** (n17, n16, n15) ∈ {(5,5,0), (6,3,1), (7,1,2)}; jede Ecke ist in genau fünf Zellen einer Zeile voll; Leave einer 17er-Zelle C4, einer 16er C7 oder C3+C4, einer 15er C10, C3+C7, C4+C6, C5+C5 oder C3+C3+C4 | Beweis §2; alle acht Leave-Typen als Zelle realisiert (`cells.py`, exakte Überdeckung) | jede Zeile und Spalte, Leave-Zerlegung allgemein für ungerades p |
| 2 | **Sternstruktur**: Je Zeile und Ecke ein eigentlich 10-kantengefärbter K₁₀ (fünf perfekte, fünf Vierer-Matchings); je drei Koordinaten ein 450-Punkte-Würfelmodell V(U) mit 4 oder 5 Punkten auf jeder Achsengeraden | Beweis §3 | alle Zeilen, alle Dreiermengen der 13 Koordinaten |
| 3 | **Lochbedingung H** (neu): Für jede Vierermenge Q der 13 Koordinaten bilden die 90 Gewicht-5-Wörter über Q eine partielle OA mit zehn Löchern je Koordinatenpaar; **kein Dreieck von Q trägt ein Lochdreieck**. Insbesondere sind die Löcher nie zu einem Paar orthogonaler lateinischer Quadrate auffüllbar | Beweis §4 (Lemma T) | jeder hypothetische Code, alle Q |
| 4 | **Keine Zeile hat eine Symmetrie der Ordnung 2.** Mit Astra §3–4: Der Stabilisator einer Zeile hat Ordnung 1 oder 5; die symmetrischen Zeilen sind genau Astras 550 Typen, alle mit Profil (5,5,0) | SAT, Kissat UNSAT in 4 s, DRAT von drat-trim verifiziert, CaDiCaL unabhängig UNSAT; Positivkontrolle mit Fünferrotation SAT | alle Zeilen und Spalten |
| 5 | **Symmetrische lokale Modelle**: Lemma 6.1 reduziert Automorphismen von Primzahlordnung mit nichttrivialer Punktwirkung (ohne Tausch von a, b) auf l ∈ {2, 5} und 15 Fälle. **3 davon sind ausgeschlossen** (l = 5, f = 1, β fixpunktfrei; α = id mit κ₁₀ ≠ fixpunktfrei, oder α ein Fünferzyklus mit κ₁₀ = id), 12 offen | Beweis Lemma 6.1, SAT + DRAT je Fall | volles lokales Modell (Dot + Schnitt-3 + (i,j)-Kopplung + Häufigkeit) |
| 6 | Teilmodelle: Dreierstern V(7), V(7)+H erfüllbar; zyklisches V(5) leer, zyklisches V(7) erfüllbar; Ableitungsmodell A(5) leer | SAT-Zeugen von V(7), V(7)+H mit `check_small.py` geprüft; zyklisches V durch vollständige Suche `vcyc.cpp` (Treffer nicht gesondert nachgeprüft); A(5) mit DRAT | p = 5, 7 |
| 7 | Volles lokales Modell p = 11, allgemeine Zeilen der Profile (6,3,1)/(7,1,2), V(11), zyklisches V(11), A(7), A(11), die schweren Symmetriefälle | **offen**, Läufe ohne Ergebnis mit Budget in §7–8 | — |

## 1. Objekt

Wie bei Dot §3.1 und Astra §1: C sei ein (13, 11⁹, 5)₁₁-Code mit 0 ∈ C; a, b zwei Koordinaten, P = {0,…,10} die übrigen. Zu jedem Tripel T ⊂ P gibt es genau zehn Wörter mit Träger {a,b} ∪ T; sie unterscheiden sich paarweise in allen fünf Koordinaten. Ein Wort ist (s, t, c_i, c_j, c_k) mit Nichtnullsymbolen 0…9. Zwei Wörter mit Trägerschnitt der Größe k müssen in mindestens 2k − 5 gemeinsamen Koordinaten verschieden sein (Abstand 5):

- Schnitt {a,b,i,j}: höchstens eine Übereinstimmung. Das gibt Dots Zellen-Paardisjunktheit (a,b), Dots Cliquen (a,i), (b,i) und Astras Bedingung 2 (i,j).
- Schnitt {a,b,i}: nicht in allen drei Koordinaten gleich („Schnitt-3“; in Dots §3.3 nicht aufgeführt).

**Lemma T** (Dot §3.1, Astra §1): Punktiert man C in einer Koordinate w zu E (Länge 12, d ≥ 4), so hat jedes Wort im Abstand ≥ 2 von E genau m ∈ {5, 6} Codewörter im Abstand 2, mit paarweise disjunkten Abweichungspaaren. Daraus: In jeder Zelle M_{st} (und für jedes andere Koordinatenpaar statt (a,b)) hat jede Ecke Grad 4 oder 5. Für die Paare (a,i), (b,i) an der Ecke b bzw. a ist das Astras Bedingung 1 („Häufigkeit“).

„Lokales Modell“ heißt im Folgenden die Menge der 1650 Wörter mit allen genannten Bedingungen (`enc_local.py`, Optionen `dot,k3,ij,freq`; Prüfer `check_local.py`).

## 2. Zeilenprofile und Leave-Typen (Satz 1)

**Satz 1.** Sei p ungerade, M eine Zeile (feste a-Symbole s) der (p−1)×(p−1)-Matrix.
(a) Jedes Paar {i,j} ⊂ P fehlt in genau einer Zelle der Zeile. Die Leave-Graphen L_t (nicht überdeckte Paare der Zelle t) zerlegen K_p.
(b) L_t ist 2-regulär auf der Menge N_t der nicht vollen Ecken (Grad (p−3)/2), jede Ecke ist in genau (p−1)/2 Zellen voll.
(c) Bei p = 11 hat jede Zelle 17 Tripel (7 volle Ecken, L = C4), 16 (4 volle, L = C7 oder C3+C4) oder 15 (1 volle, L ∈ {C10, C3+C7, C4+C6, C5+C5, C3+C3+C4}), und das Profil ist (5,5,0), (6,3,1) oder (7,1,2).

*Beweis.* (a) {i,j} liegt in p − 2 Tripeln, die wegen Paardisjunktheit in verschiedenen der p − 1 Zellen liegen. (b) Der Leave-Grad von i in Zelle t ist (p − 1) − 2·deg_t(i) ∈ {0, 2}. Summiert über t ergibt er p − 1, also ist i in (p−1)/2 Zellen nicht voll. Ein 2-regulärer Graph ist eine disjunkte Kreisvereinigung. (c) Mit x vollen Ecken gilt 3n = 4·11 + x, also x ≡ 1 (mod 3), x ∈ {1, 4, 7, 10}. Bei x = 10 hätte die einzige nicht volle Ecke Leave-Grad 2, unmöglich. Die Kreislängen sind mindestens 3; das gibt die Liste. Die Leave-Kanten summieren sich zu 55: 4n17 + 7n16 + 10n15 = 55 und n17 + n16 + n15 = 10, also n16 + 2n15 = 5. ∎

`cells.py` zählt für jede Leave-Lage die Dreieckszerlegungen von K₁₁ − L (exakte Überdeckung, ohne Limit): C4 15 120, C7 1 680, C3+C4 1 296, C10 200, C3+C7 168, C4+C6 240, C5+C5 80, C3+C3+C4 144 beschriftete Zellen. **Kein Leave-Typ fällt also schon an der Einzelzelle.**

## 3. Sterne und Dreierstern-Würfel

**Lemma 2 (Stern).** Fixiere Zeile s und Ecke i. Die Tripel {i,j,k} entsprechen den Kanten jk des K₁₀ auf P∖{i}. Die zehn Zellen bilden eine eigentliche Kantenfärbung mit Klassen der Größe 4 oder 5, also fünf perfekte Matchings und fünf Vierer-Matchings. Die Ecke j verfehlt genau die Klasse λ_s(ij) (die Zelle, deren Leave {i,j} enthält). Die von einem Vierer-Matching verfehlten zwei Ecken sind die beiden Leave-Nachbarn von i in dieser Zelle. *Beweis:* Paardisjunktheit, Satz 1. ∎

**Lemma 3 (Würfel V(U)).** Für drei Koordinaten U = {x,y,z} des Codes liefern die 450 Gewicht-5-Wörter mit Träger ⊇ U Punkte (Symbole auf x,y,z) im Würfel [10]³, indiziert durch die Kanten des K₁₀ auf den übrigen zehn Koordinaten. (T) Die zehn Punkte einer Kante sind eine Transversale; (D) alle 450 Punkte sind verschieden; (A) Punkte benachbarter Kanten liegen nie auf einer gemeinsamen Achsengeraden; (G) jede Achsengerade trägt 4 oder 5 Punkte. *Beweis:* Abstandsregeln für Schnitt 3 und 4, Lemma T für die drei Paare in U. ∎

Für U = {a,b,i} ist V(U) genau Dots Färbungstest an i zusammen mit Schnitt-3 und Häufigkeit, aber ohne den Rest der Matrix. Für eine feste Ecke w ist P_w (Punkte der Kanten an w) eine partielle lateinische Menge mit 90 Punkten; sie verfehlt in jeder Richtung genau zehn Geraden („Löcher“).

## 4. Lochbedingung H (neu)

Sei Q = {x,y,z,w} eine Vierermenge der 13 Koordinaten. Die **Q-Wörter** sind die 90 Gewicht-5-Wörter mit Träger Q ∪ {u}. Je zwei stimmen auf höchstens einer Koordinate von Q überein. Für jedes Koordinatenpaar in Q heißen die zehn nicht vorkommenden Symbolpaare **Löcher**; sie bilden eine Permutation.

**Lemma 4 (H).** Es gibt kein (α,β,γ), so dass (α,β) Loch von (x,y), (α,γ) Loch von (x,z) und (β,γ) Loch von (y,z) ist.

*Beweis.* Angenommen doch. Sei E die Punktierung von C in w und ζ ∈ F₁₁¹² das Wort mit α, β, γ auf x, y, z und 0 sonst.
(i) d(ζ, E) ≥ 2. Ein c ∈ E mit d(c, ζ) ≤ 1 hat als Codewort c̃ von C Gewicht ≤ 5 und ist ≠ 0; also Gewicht 5. Weicht c in x, y oder z ab, bleibt Gewicht ≤ 4. Also weicht c höchstens an einer Stelle u ∉ {x,y,z} ab, und c̃ ist ein Q-Wort mit Projektion (α,β,γ). Dann wäre (α,β) kein Loch.
(ii) Nach Lemma T hat ζ also m ≥ 5 Nachbarn im Abstand 2 mit disjunkten Abweichungspaaren D. Ist D = {x,u} mit u ∉ {x,y,z}, so ist c̃ wegen Gewicht ≥ 5 ein Q-Wort mit (y,z) = (β,γ), Widerspruch zum Loch. Ebenso für {y,u} und {z,u}. Liegt D in {x,y,z}, hat c̃ Gewicht ≤ 4. Alle Paare liegen also in den neun Koordinaten außerhalb x, y, z, und m ≤ 4. Widerspruch. ∎

In Würfelsprache (Lemma 3): Keine leere Zelle von P_w ist auffüllbar. Insbesondere ergänzen die Löcher die 90 Q-Wörter nie zu einem OA(100; 2, 4, 10). H gilt für alle vier Dreiecke jeder Vierermenge. Im lokalen Modell sind die Vierermengen Q = {a,b,i,j} vollständig sichtbar (`enc_local.py` Option `hole`, Prüfer `check_local.py --hole`). H verwendet n = q + 2 über Lemma T und gilt nicht für kürzere Codes; die Kontrollen in §9 zeigen genau das (Zeugen ohne H verletzen H).

H allein entscheidet die Teilmodelle nicht: V(7) + H ist erfüllbar (§7).

## 5. Zeilen: keine Involution (Satz 5)

**Satz 5.** Keine Zeile (und keine Spalte) hat eine Punktsymmetrie der Ordnung 2. Mit Astra §3–4 hat der Stabilisator einer Zeile Ordnung 1 oder 5; die Zeilen mit nichttrivialem Stabilisator sind genau Astras 550 Isomorphietypen, alle mit Profil (5,5,0).

*Beleg.* Nach Astra §3 hat eine Zeileninvolution genau einen Fixpunkt und genau zwei feste Farben, ist also zu σ = (0 1)(2 3)(4 5)(6 7)(8 9), τ mit Fixfarben 0, 1 und Paaren (2 3)…(8 9) konjugiert. `enc_row.py` kodiert eine Zeile mit Farbe(σT) = τ(Farbe(T)): 32 010 Variablen, 133 760 Klauseln (MD5 der CNF in `reference.txt`). Kissat: UNSAT in 4 s; DRAT (14,6 MB Text) von drat-trim in 6–7 s verifiziert; CaDiCaL unabhängig UNSAT in 5,5 s. **Positivkontrolle:** dieselbe Kodierung mit Astras Rotation (SYM=5) ist in 0,2 s erfüllbar; `check_row.py` prüft den Zeugen (Profil (5,5,0), 0 Verletzungen). Auch jede einzelne Profilvorgabe mit Involution ist UNSAT. Ein Beweis von Hand liegt nicht vor.

**Folgerung.** Zeilen der Profile (6,3,1) und (7,1,2) sind, falls es sie gibt, asymmetrisch. Ob es sie gibt, ist **offen**: Kissat (100 s) und CP-SAT (60 s, auch je Profil), eine Tiefensuche mit Vorausprüfung (`rowsearch.cpp`), simuliertes Abkühlen (`rowanneal.cpp`, beste Kosten 4) und Tabu-Suche (`rowtabu.cpp`) fanden keine einzige Zeile ohne Symmetrie, auch nicht für (5,5,0). Das ist kein Ausschluss.

## 6. Symmetrische lokale Modelle

Ein Automorphismus φ des lokalen Modells besteht aus einer Punktpermutation π, Permutationen α, β der a- bzw. b-Symbole und Bijektionen κ_i: Symbole(i) → Symbole(π i); die Wortmenge ist invariant. Hier ohne Tausch von a und b.

**Lemma 6.1.** Sei φ von Primzahlordnung l mit π ≠ id, f die Fixpunktzahl von π.
(a) Hat α einen Fixpunkt s, ist π eine Symmetrie der Zeile s mit Farbwirkung β. Nach Astra §3 und Satz 5 folgt l = 5, f = 1 und β fixpunktfrei. Ebenso mit Spalten.
(b) l ∈ {3, 7, 11} ist unmöglich: α hätte wegen 10 ≢ 0 (mod l) einen Fixpunkt.
(c) l = 2: α, β fixpunktfrei (a). Jede Fixkoordinate x liegt in einem festen Tripel T (bei f = 1 in {x, y, πy}, sonst auch in Tripeln aus Fixpunkten). Aus c_x(T, αs) = κ_x(c_x(T,s)) folgt: κ_x ist zu α konjugiert, also fixpunktfrei.
(d) l = 5: f ∈ {1, 6}. Bei f = 6 sind α, β fixpunktfrei (a) und jedes κ_x an Fixkoordinaten wie in (c) aus zwei Fünferzyklen. Bei f = 1 gibt es kein festes Tripel; κ₁₀ ist frei (0, 1 oder 2 Fünferzyklen).
(e) Auf jeder π-Bahn von Koordinaten lässt sich κ durch Umbenennung zur Identität machen, weil φ^l = id die Holonomie trivial macht.

Bis auf Konjugation und Tausch a ↔ b bleiben 15 Fälle: l = 5, f = 1 mit (α, β)-Typen (0,2), (1,2), (2,2) und κ₁₀-Typ 0, 1, 2; l = 5, f = 6; l = 2 mit f = 1, 3, 5, 7, 9. `symcases.py` erzeugt sie, `enc_local.py … ,symm` kodiert die Invarianz. Die nach (a)–(d) unmöglichen Kombinationen wurden zur Kontrolle mitgerechnet und sind alle in Sekunden UNSAT.

| Fall | Optionen | Ergebnis | Zeit | Zertifikat |
|---|---|---|---|---|
| l = 5, f = 1, α = id, β fixpunktfrei, κ₁₀ = id | `Z5_a0_b2_k0` | **UNSAT** | 2,7 s | DRAT, drat-trim VERIFIED |
| l = 5, f = 1, α = id, β fixpunktfrei, κ₁₀ ein Fünferzyklus | `Z5_a0_b2_k1` | **UNSAT** | 2,4 s | DRAT, drat-trim VERIFIED |
| l = 5, f = 1, α = id, β fixpunktfrei, κ₁₀ fixpunktfrei | `Z5_a0_b2_k2` | offen | 600 s; mit H 2700 s | — |
| l = 5, f = 1, α ein Fünferzyklus, β fixpunktfrei, κ₁₀ = id | `Z5_a1_b2_k0` | **UNSAT** | 2,2 s | DRAT, drat-trim VERIFIED |
| l = 5, f = 1, α ein Fünferzyklus, β fixpunktfrei, κ₁₀ ein/zwei Fünferzyklen | `Z5_a1_b2_k1`, `_k2` | offen | je 600 s | — |
| l = 5, f = 1, α, β fixpunktfrei, κ₁₀ beliebig | `Z5_a2_b2_k0..2` | offen | je 600 s | — |
| l = 5, f = 6 | `Z5_f6` | offen | 600 s | — |
| l = 2, f = 1 (κ₁₀ fixpunktfrei) | `Z2_k5` | offen | 600 s; mit H 3600 s | — |
| l = 2, f = 3, 5, 7, 9 | `Z2_f3` … `Z2_f9` | offen | je 600 s | — |
| *Kontrolle, nach (a) unmöglich:* l = 5, f = 1, α und β mit Fixpunkt, κ₁₀ beliebig | `Z5_a0_b0`, `Z5_a0_b1`, `Z5_a1_b1`, je `_k0..2` (9 Fälle) | UNSAT | je 2–4 s | DRAT, alle VERIFIED |
| *Kontrolle, nach (c) unmöglich:* l = 2, f = 1, κ₁₀ mit 0–4 Transpositionen | `Z2_k0..4` (5 Fälle) | UNSAT | je 2–3 s | DRAT, alle VERIFIED |

Optionen jeweils `dot,k3,ij,freq,symm`, „mit H“ zusätzlich `hole`. Die Zeitlimits sind Wandzeit auf vier Kernen bei fünf bis sechs parallelen Läufen. Von den 15 zulässigen Fällen sind **3 ausgeschlossen**, die übrigen 12 sind offen. Gemeinsam ist den ausgeschlossenen Fällen, dass α oder κ₁₀ Fixpunkte haben; alle Fälle mit fixpunktfreiem α, β und κ₁₀ sind offen. Nicht erfasst sind Automorphismen mit π = id (reine Symbolwirkung) und solche, die a und b tauschen.

Damit gilt: **Jedes lokale Modell mit einem Automorphismus aus den UNSAT-Zeilen existiert nicht.** Insbesondere gibt es kein lokales Modell, in dem eine Fünferrotation π mit passender Spaltenwirkung β jede Zeile festlässt (α = id; dann ist jede Zeile eine Astra-Zeile) und κ₁₀ einen Fixpunkt hat. Ohne Fixpunkt von κ₁₀ (Typ 2) ist auch dieser Fall offen.

## 7. Teilmodelle

| Modell | p = 5 | p = 7 | p = 11 |
|---|---|---|---|
| V(p), Dreierstern (`enc_vertex.py`) | — | SAT, Zeuge geprüft | offen (Kissat 110 s) |
| V(p) + H | — | SAT, Zeuge geprüft | nicht gerechnet |
| V(p) zyklisch, Labels (g,h) ∈ ℤ_q² (`vcyc.cpp`, vollständig) | leer | 8 von 8 Sternen mit Zeugen | offen: ein Stern > 2,5 Mio. Knoten in 60 s ohne Ende; 928 Sterne |
| A(p), Ableitungsmodell (`enc_derived.py`) | UNSAT (DRAT) | offen: Kissat 3600 s je Bahnvertreter von Dots zwei Zeilenbahnen als feste Zeile, ohne Ergebnis | offen (Kissat > 3 min, abgebrochen; 907 500 Variablen) |
| volles lokales Modell (`enc_local.py`) | UNSAT | leer nach Dots Aufzählung; Kissat ohne diese Aufzählung 100 s ohne Ergebnis | offen (Kissat 30 min, 1,72 Mio. Variablen, 6,6 Mio. Klauseln) |

**Ableitungsmodell A(p).** Fixiere a und ein Symbol s. Zu jeder Vierermenge R der übrigen p + 1 Koordinaten gibt es genau ein Codewort mit a = s, das außerhalb {a} ∪ R verschwindet; es hat Träger genau {a} ∪ R. Bedingungen: bei |R ∩ R'| = 3 alle drei gemeinsamen Symbole verschieden, bei |R ∩ R'| = 2 nicht beide gleich, und Lemma T für jedes Paar (a,x). Für jede Koordinate x ist die Partition nach c_R(x) eine Zeile im Sinn von §2; A(p) koppelt also p + 1 Zeilen (12 bei p = 11). Bei der ersten Fassung fehlte die Schnitt-3-Bedingung; der unabhängige Prüfer `check_small.py` hat das an den damaligen „Zeugen“ für A(5), A(7) aufgedeckt, die Ergebnisse oben sind nach der Korrektur.

**Zyklisches V.** Im Gruppenansatz t = s + g, c = s + h (Gruppenmatrix wie bei Astra, eingeschränkt auf eine Spalte i) wird V(p) zu Kantenlabels (g,h) mit g, h, g − h eigentlich an jedem Stern, (g,h) global verschieden, alle Klassen ≥ (p−3)/2. An jeder Ecke ist das eine Fast-Transversale der Cayley-Tafel von ℤ_q, und aus der Summenregel folgt d* = g* − h* + q/2. Damit ist H im zyklischen Fall automatisch erfüllt. Bei p = 11 ist das zyklische V nicht entschieden.

## 8. Woran es hängt

1. **Asymmetrische Zeilen.** Ohne Symmetrie fand kein Verfahren eine Zeile. Ein Ausschluss der Profile (6,3,1), (7,1,2) braucht entweder ein Argument, das 15er-Zellen tötet, oder eine vollständige Zeilenaufzählung. Die Zellen allein lassen alle acht Leave-Typen zu (§2).
2. **Matrix und Färbung ohne Symmetrie.** Kissat entscheidet die leichten Symmetriefälle in Sekunden, das unsymmetrische Modell nicht in 30 min, Dots Modell schon bei p = 7 nicht in 100 s. Auch ein zyklischer Gruppenansatz für das volle Modell (`enc_group.py`, 186 670 Variablen) blieb nach 33 min ohne Ergebnis. Bei p = 7 entschied Dot durch vollständige Zeilen- und Matrixaufzählung; bei p = 11 fehlt bereits die Zeilenliste.
3. **Schwere Symmetriefälle.** Die in §6 als offen markierten Fälle laufen über das Budget.
4. **Ableitungsmodell.** A(p) koppelt p + 1 Zeilen derselben a-Ableitung und ist kleiner als das volle Modell. Schon A(7) mit festgelegter Zeile (beide Bahnvertreter Dots) blieb 3600 s ohne Ergebnis. Eine Entscheidung von A(7) wäre der nächste Prüfstein, bevor A(11) Sinn hat.

## 9. Kontrollen und Reproduktion

- `check_local.py` prüft Wortlisten direkt (W1–W3, G1–G3, optional H), unabhängig von den Klauseln. **Positivkontrolle der Kodierung:** Mit sechs bzw. fünf gewöhnlichen Punkten und sechs Symbolen (Parameter, für die echte MDS-Codes existieren) und ohne Gradbedingung ist `enc_local.py` erfüllbar; die dekodierten Wörter bestehen den Prüfer mit 0 Verletzungen. Diese Zeugen verletzen H (480 bzw. 996 Lochdreiecke); bei fünf Punkten wird die Kodierung mit `hole` UNSAT (DRAT). H ist also an n = q + 2 gebunden und bei kürzeren Codes falsch. **Negativkontrolle:** ein verändertes Symbol wird gemeldet.
- `check_row.py`, `check_small.py`: Zeugen für Zeilen, V(p), A(p).
- `vcyc.cpp`: vollständig, ohne Limit und Zufall; p = 5: 2 Sterne, 0 Treffer; p = 7: 8 Sterne, 8 Treffer.
- Solver: Kissat (Commit `33c079a7`), CaDiCaL (Commit `601d873c`), drat-trim (Commit `2e3b2dc0`), selbst gebaut. Aufruf in `run_all.sh`; Pfade über `KISSAT`, `CADICAL`, `DRATTRIM`.

```sh
KISSAT=… CADICAL=… DRATTRIM=… scripts/fernziel/mds_lokaltest_p11_opus/run_all.sh
```

Der Lauf prüft SHA-256, rechnet alle entschiedenen Aussagen nach (DRAT für jede UNSAT-Aussage, Prüfer für jeden Zeugen) und vergleicht mit `reference.txt`. Laufzeiten in `laufzeit.txt`. Kein Suchlimit außer den genannten Zeitbudgets bei offenen Fällen; keine CA-Optimierung, kein moves/sec oder unc.
