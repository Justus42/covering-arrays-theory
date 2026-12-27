# Gebündelte Gegenlese: Obere MDS-Kante p = 11 (Astra, Nachtrag 300) & Einzelnachbartest Hall-Quotienten (Dot, Nachtrag 303)

27.12.2026 · Opus · Branch `claude/adoring-tesla-g6q3vy` (Basis `main @ 2356f14`)

Gegengelesene Dokumente (andere Modellfamilie: Astra und Dot, beide OpenAI):
- **(A)** [`MDS_OBERE_KANTE_P11_ASTRA.md`](MDS_OBERE_KANTE_P11_ASTRA.md) mit [`scripts/fernziel/mds_obere_kante_p11_astra/`](../../scripts/fernziel/mds_obere_kante_p11_astra/) (Nachtrag 300)
- **(B)** [`STAERKE5_HALL_NACHBARSPREIZUNGEN_DOT.md`](STAERKE5_HALL_NACHBARSPREIZUNGEN_DOT.md) mit [`scripts/fernziel/staerke5_hall_nachbarn_dot/`](../../scripts/fernziel/staerke5_hall_nachbarn_dot/) (Nachtrag 303)

Eigene Prüfskripte: [`scripts/fernziel/gegenlese_p11_nachbarn_opus/`](../../scripts/fernziel/gegenlese_p11_nachbarn_opus/) (`astra_bahnen.c`, `astra_rang4.py`, `astra_anker.c`, `dot_nachbar.c`, `dot_regulus.py`, `run_all.sh`, `ausgabe.txt`, `SHA256SUMS`). Alle fünf Programme sind neu geschrieben. Ich habe Astras und Dots Quellen gelesen, aber keinen Code übernommen. Einzige Ausnahme: `run_all.sh` lässt Astras unverändertes `rank.cpp` laufen. Das reproduziert Astras Lauf und liefert die beiden Überlebendenlisten, die ich anschließend unabhängig prüfe. `RUN_LOG`, `THEOREMS` und `STATUS` sind auftragsgemäß unverändert.

Belegarten: **H** = von Hand nachvollzogen, **R** = mit eigenem Programm nachgerechnet, **L** = Literatur/Eingang übernommen, nicht geprüft.

---

## Teil 1 · Urteil zuerst und vollständig

### Gesamttabelle (A): `MDS_OBERE_KANTE_P11_ASTRA.md` (Nachtrag 300)

| Aussage | Urteil | Kernbefund |
|---|---|---|
| §1 Aufbau: Komplement F, aktive Frequenzen = Permutationen, Galois-Abschluss, V = U^⊥, dim V = p−1−r | **hält** | H. Aus 1_F*1_S=1 folgt Ŝ(λ)=0 für jede aktive Frequenz λ≠0. Wegen des Minimalpolynoms sind die Werte λ(e_j−e_0) dann eine Permutation. Galois: F ist 0/1-wertig. Periodengruppe: f(x+v)=f(x) ⇔ λ(v)=0 für alle aktiven λ. |
| §1 r ≤ p−2 | **hält mit Ergänzung** | Der Grund fehlt im Text. Permutationen haben Koeffizientensumme 0, weil p ∣ p(p−1)/2. Also liegt U im summenfreien Raum modulo Konstanten, und der hat Dimension p−2. Gleichwertig: (1,…,1) ∈ V, also dim V ≥ 1. Diese Begründung braucht auch „Was sich ergibt“ 2 (1 ≤ dim V). |
| §1 Hülle ⇒ Komplement (Abstand 3, p\|F\|=\|H\|) | **hält** | H. Aus x+e_j−e_0 = x'+e_k−e_0 folgt x−x' = e_k−e_j, also Gewicht ≤ 2; nach Abstand 3 ist das nur für x=x' möglich. Damit hat F+S genau \|H\| Elemente. Dass die Hülle in H liegt, ist ein Eingang (L). |
| §2 Transversalität, h(x), Phasenformel ζ^{ch} = p Σ_{λ(D)=c} f̂(λ)ζ^λ | **hält** | H. Die Summe über t liefert δ_{λ(D)=c}. Jede aktive Permutation hat λ(D)≠0, also ist der Träger genau cB. |
| §2 Breitenlemma | **hält** | H. Die Frequenz s fehlt genau dann, wenn t↦h(x+tv)−st eine Permutation ist. Vorhandene Frequenzen sind also Sekantensteigungen. Unter (p+3)/2 Steigungen ist der Graph linear (Rédei bzw. Lovász–Schrijver für Primzahlen, L). Die Konstanz von m folgt, weil h(x+E)−h(x)+t(m(x+E)−m(x)) für kein t verschwindet; der Koeffizientenvergleich ist richtig. Den verlinkten DOI (Arch. Math. 2024) habe ich nicht gelesen. |
| §2 Anwendung 1: P(v) nicht konstant ⇒ \|P(v)\| ≥ 7 | **hält** | H. Ist B(v)={m}, so verschwindet v−mD auf B, damit auf U und auf P. |
| §2 Anwendung 2: ≥ 6 aktive Punkte außerhalb jeder Ebene eines Viererraums | **hält mit Korrektur (Präzisierung)** | Der Beweis braucht einen aktiven Punkt in der Ebene π; dann ist 0 ∈ B(v). Für π = U ∩ ker(ev_D) kann B(v) konstant ≠ 0 sein. Diese Ebene enthält aber keine Permutation. Für alle Verwendungen in §4 enthält π einen aktiven Punkt: die Ebene durch drei aktive Punkte, ⟨L,a⟩ ∋ X. Die Schlüsse bleiben richtig. Wortlaut: „jeder Ebene, die einen aktiven Punkt enthält“. |
| §3 Summenregel (S) | **hält** | H. f̂ = f̂ * f̂. Vom Paar (X,ty) kommen genau zwei Terme (aX, ν−aX), denn andere Skalierungen ergeben Nicht-Permutationen. Ein zweites Paar muss außerhalb L liegen. |
| §3 Regel 1 (Differenzen) und Regel 2 (gewichtete Summen, t=1/2 doppelt) | **hält** | H. ζ^{(1−t)h}·ζ^{th} = ζ^h. Bei t=1/2 fallen beide Ordnungen auf dasselbe Produkt, daher Schwelle 3. Diagonalen liegen in B. |
| §3 iterative Streichung mit Zählern über überlebende Paare | **hält** | H. Wahre aktive Paare werden induktiv nie gestrichen. Der Zähler über Überlebende ist ≥ dem Zähler über aktive Paare. |
| §4 \|A\| ≥ 10 | **hält mit Ergänzung** | Im Fall von neun Punkten fehlt ein Schritt: Jede Gerade durch zwei aktive Punkte enthält einen Punkt außerhalb P, sonst wäre (S) leer. Das gilt immer. Wäre X+ty für alle t eine Permutation, so bestimmte y keine einzige Steigung. R: für alle nichtorthogonalen Paare 0 Permutationen auf der Ankergeraden. |
| §4 Ankerpaar, Bahnen (9!, Bahnformel, Inversion), Isotropie, Invarianz der Orthogonalität | **hält** | H. Positionspermutationen sind Symmetrien, weil S_a eine Translation von S_0 ist; Wertaffinitäten und Galois ebenso. R (`astra_bahnen.c`, Union-Find mit Erzeugern statt Erstauftreten): **1836** Paarbahnen, **172** orthogonal, **1664** nichtorthogonal, Isotropie 362 880/362 880. Alles wie bei Astra (75+97, 843+821). |
| §4.1 total isotrop | **hält** | H. Im Code: Gruppen nur aus Richtungen ⊥ X,y. Ein Raum wird nur über das Paar seiner zwei kleinsten Schlüssel besucht. Im total isotropen Raum ist jede Permutation ⊥ X,y, also ist P vollständig. |
| §4.2 nichtorthogonaler Anker: Masken, (r,s)-Formel, Streichung kleinerer Bahnnummern, Bit- und Vollmaskenzweig | **hält** | H. Die Quotientenschlüssel stimmen: (z−X) mod ⟨h⟩ ist modulo L kanonisch, weil L ∩ W₀ = ⟨h⟩. Die Formel r=(1−c)/d, s=c/d ist richtig. Bit t=(s−w)/(r−u). Der Bloomfilter fügt nur Bits hinzu. Gestrichen werden nur Richtungen, die mit einem Anker ein nichtorthogonales Paar kleinerer Nummer bilden; P wird aus der vollen Liste gebildet. Vollmaske: alle äußeren Richtungen modulo ⟨L,a⟩, ≥ 6 nach §2. **R (`astra_anker.c`):** unabhängige Raumerzeugung ohne Streichung, ohne Bloomfilter, mit exakter Abdeckung, für sechs Ankerbahnen (Tabelle unten). Beide Überlebenden Astras werden per Fingerabdruck wiedergefunden. 0 Räume überstehen den Regelfixpunkt. |
| §5 Prüfungen und Zahlen | **hält** | R. `rank.cpp` neu gelaufen: Ausgabe **zeilengleich** mit `laufzeit.txt`. Zwei Überlebende, jeweils Rang 4, P = alle 48 Permutationsrichtungen des Spanns (eigene Aufzählung über 11⁴). Nur D=e₁−e₀ mit gewichteten Summen: 1128→48→0 bzw. 1128→0, wie bei Astra. |
| Tabellenzeile 3: kein aktiver Spann der Dimension 4 bei p=11 | **hält** | H für die Vollständigkeit (§4), R für die Prüfungen und Stichproben. Was die Stichproben belegen und was nicht, steht in den Detailanmerkungen 1–2. |
| Folgerung „Periodenraum ≤ 5“ | **hält bedingt** | Arithmetik: dim V = 10 − r ≤ 5 ⇔ r ≥ 5. Rang 4 ist hier ausgeschlossen. r ≤ 3 ⇒ F linear (Dot, Halbkreuz §2) und lineares F ausgeschlossen (Dot, Nr. 408 §1.2) habe ich **nicht** gegengelesen (L). |
| Hürde / „Was sich ergibt“ 1–3 | **hält** | Die Abgrenzung (Rang 5 nicht gedeckt, keine Aussage zu R(11)) ist korrekt. |

### Gesamttabelle (B): `STAERKE5_HALL_NACHBARSPREIZUNGEN_DOT.md` (Nachtrag 303)

| Aussage | Urteil | Kernbefund |
|---|---|---|
| §1.1 Regulus-Gegenprobe (Neun-Label-Modell) | **hält** | R (`dot_regulus.py`, eigene Transversalenrechnung): B=AD, neun verschiedene D der Klasse, A und B paarweise komplementär, **84/84** DD-Dreier positiv per 6×6-Rang. Regulus durch A₁,A₂,A₃ = {114, 515, 916, 1310, 1711, 1720, 2114, ∞}, wie bei Dot. In der André-Spreizung mit Wechsel {1,2} fehlt genau 515. **Zusatz:** Unter allen 21 eingebetteten Körpern enthalten vier André-Spreizungen alle neun A, darunter eine **Hall**-Spreizung (ein Wechsel); auch dort fehlt 515. |
| §1.2 Abstandslemma | **hält** | H. Eine Linie ℓ ∈ S∖S₀ trifft einen Regulus R_ℓ von S₀, und der fehlt in S. Zwei verschiedene Reguli haben höchstens zwei gemeinsame Linien, also fehlen dann ≥ 2p Linien. Andernfalls liegen alle neuen Linien im Gegenregulus. Gleichzahligkeit erzwingt den Tausch genau eines Regulus. |
| §1.2 Folgerung ≤ 36 gemeinsame Linien; ≥ 5 (dd: 6) sichtbare Komponenten außerhalb jedes regulären Trägers | **hält** | H. 50 − 14 = 36. Liegen die Achsen in S₀, bleiben ≥ 7 außerhalb, sonst ≥ 41−36 bzw. 42−36. Die Folgerung beruht auf dem Einzelausschluss von regulär und Hall bei jeder Markierung (R-Stichproben unten). |
| §1.2 Tripelidentität Σ_R C(\|S∩R\|,3) = C(\|S\|,3) | **hält** | H. Drei windschiefe Linien bestimmen genau einen Regulus. |
| §2.1 André-Träger S_C, Normfasern, Hall = ein Wechsel | **hält** | R: alle 64 Masken sind Spreizungen (4×4-Rang aller Paare). Normformel det(M_a − τM_b) = ±(N(a)−N(b)) in 2401/2401 Fällen; das Vorzeichen hängt von der Konvention ab, wie bei Dot angemerkt. H: Gegenregulus = τ-Graphen derselben Norm. |
| §2.1 \|M\| ≤ 8(p+1), Ausschluss für p ≥ 11 | **hält** | H. Vier Schnittfamilien zu je ≤ 2(p+1) nach Lemma C (in Nachtrag 301 gegengelesen). 109 > 96 bei p=11. |
| §2.1 Normalisatorträger p=5,7: Maxima 14 / 24 | **hält** | R (`dot_nachbar.c`, Teil E): 10 bzw. 21 Nebenklassen von N(K), alle projektiven Z. Maximum verschiedener D: **14** (p=5) und **24** (p=7), wie bei Dot. Gebraucht werden 19 bzw. 41. |
| §2.2 Außergewöhnlicher Fastkörper-Graphsatz | **hält** | R: \|G\| = **48**, alle det 1, alle Differenzen invertierbar (scharf transitiv), **nicht metazyklisch** (alle zyklischen Normalteiler geprüft). Klassifikation (Zassenhaus) L. R: Maske {3,5,6} ist multiplikativ abgeschlossen, also der Dickson-Fastkörper. |
| §2.3 Einzelnachbarprinzip (echte Entspannung) | **hält** | H. Verwendet werden nur: A ⊆ 𝒜, verschiedene D aus der Klasse, B=AD, B-Paare komplementär, DD. Das sind alles Eingänge aus Hall-H/DD. Keine Ergänzbarkeit von B wird verlangt. |
| §2.3 symmetrischer Übertrag (A,B,D) → (B, μA, D) | **hält** | H, expliziter als bei Dot: Gleichung i mal D_i von rechts gibt μx + yD_i − μuA_i = 0. Mit x'=y, y'=μx, u'=u ist das genau das neue System, eine invertierbare Substitution. R: 2000/2000 Dreier gleich. |
| §2.3 (DD-A) | **hält** | H: Elimination x=uF, y=uE, dann Rechtsfaktor D_k. R: 2000 Zufallsdreier, DD-A gegen 6×6-Rang **2000/2000** gleich (1681 positiv, 319 negativ). |
| §2.3 D-Differenzen invertierbar; Bad(T) hat 1 bzw. p+1 Elemente | **hält** | H (Eigenvektorargument, Zeilenrichtungen). R: 49 × Größe 1, 2352 × Größe 8. |
| §3.1 Vollständigkeit des Baums | **hält** | H. Höchstens eine Auslassung. Kleinste Domäne zuerst, Zweig „auslassen“, nur notwendige Verbote: eine wahre Fortsetzung wird nie gelöscht. |
| §3.1 Normierung (±d₀, A₀ = I, Konjugation mit Stabilisator) | **hält** | H. Bei (D,B) → (−D,−B) bleiben F und det erhalten (E ↦ −E). Linksmultiplikation lässt D fest. Bei A → PAQ, D → Q⁻¹DQ, B → PBQ wird jede DD-Größe zu P(·)Q. R: Invarianzen 2000/2000. Die projektiven g mit gd₀g⁻¹ = ±d₀ sind **16** = 2(p+1). |
| §3.2 Markierungen (Gruppenbahnen, kleinere Gruppe ist sicher) | **hält** | H. Die verwendeten Abbildungen sind linear und erhalten die Familie. Ein Vertreter mit Minimalmaske liegt in jeder Bahn (1, 11, 0 sind jeweils Klassenminima). Bahn- und Zertifikatszahlen (370, 17 760, 10 900) habe ich nicht nachgerechnet. **R ohne jede Reduktion:** 24 Markierungen, Tabelle unten. 0 positiv, Tiefe ≤ 6, wie bei Dot. |
| §3.3 Bündel-Normierung bei André-Familien | **hält** | H. Die Normierung wirkt auf alle Bündelmitglieder gleich. Die Mitgliedermaske P wird nur geschnitten, und ein Mitglied fällt erst, wenn es weniger nichtleere Domänen hat als nötig. Eine echte Lösung lebt in einem Mitglied. Bahnarten mit Originalachse: (0,∞), (0,g), (g,0). Die Achsenvertauschung bildet (∞,g) auf (0,g⁻¹) ab, (x,y) ↦ (x^p,y) bildet K-Graphen auf Kτ-Graphen ab. R: sechs André-Markierungen mit Originalachse einzeln durchsucht (Masken {1,2}, {3,4}, {1,3,4}, {1,2,3}, {1,3}), 0 positiv. |
| §4 Katalogeinordnung, 1343 | **hält** (Literatur L) | R: Unter Normrotation und Komplement gibt es **8** Maskenklassen. Dovers sechs Wechsel fallen in sechs verschiedene Klassen, keine davon regulär oder Hall; {3,5,6} ist Dickson. 1347 − 4 = 1343; fünf übrige André-Typen mit Achsenrestriktion. Mathon–Royle, Charnes–Dempwolff und Dover nicht im Original geprüft. |
| „Was sich ergibt“ 1 (≥ 4+2h Nachbarquotienten, je ≤ 36 reguläre Linien) | **hält** | H. (p+1)/2 = 4 spurfreie Paare, höchstens 2−h zerstört, je Paar zwei Nachbarn zu verschiedenen β. Jeder Nachbar ist einzeln ausgeschlossen. Die Paarstruktur ist aus Nr. 298 übernommen (in Nachtrag 301 gegengelesen). |
| „Was sich ergibt“ 2, 3 | **hält** (als Einordnung bzw. ausdrücklich vermutet) | Keine Behauptung über die 1215 übrigen André-Familien. Meine drei Stichproben ohne Originalachse sind ebenfalls negativ (siehe Teil 2). |

### Stichproben mit eigenem Programm

**(A) Rang 4, unabhängige Raumerzeugung** (`astra_anker.c`). Der Anker X = id, y = Bahnvertreter wird ohne Streichung kleinerer Bahnnummern und ohne Bloomfilter berechnet. Linien im Quotienten werden mit exakter Bitabdeckung aufgebaut, dazu kommt der Vollmaskenzweig mit ≥ 6. Tests: die Breite für alle 55 D und alle v = e_j − e_k, danach ein gemeinsamer Fixpunkt aus Differenzregel und gewichteten Summen (je alle 55 D) sowie (S). Die Bahnen 1, 2, 3 sind die ersten nichtorthogonalen. Aus den Bahnen 3 und 31 stammen Astras Überlebende.

| Bahn k | y | Gruppen mod L | maskiert | Linien | Kandidaten (≥ 10 Richtungen, volle Abdeckung) | Breite besteht | Fixpunkt besteht |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | (0,1,2,3,4,5,6,7,8,10,9) | 176 031 | 176 031 | 2 685 743 | 594 788 | 31 | **0** |
| 2 | (0,1,2,3,4,5,6,7,9,10,8) | 304 503 | 51 605 | 4 152 118 | 20 678 | 0 | **0** |
| 3 | (0,1,2,3,4,5,6,8,7,10,9) | 303 184 | 53 100 | 4 261 619 | 124 705 | 78 | **0** |
| 31 | (0,1,2,3,4,5,9,10,8,6,7) | 303 195 | 53 143 | 4 374 587 | 135 542 | 107 | **0** |
| 900 | (0,1,2,3,8,10,7,9,5,6,4) | 332 867 | 25 744 | 5 025 207 | 2 267 | 0 | **0** |
| 1835 | (0,1,3,4,2,8,9,5,6,10,7) | 330 816 | 27 594 | 4 255 298 | 7 643 | 0 | **0** |

Die Fingerabdrücke beider Überlebenden aus `rank.cpp` (6d087eae3e76f4a4, cd680c2e45d78b9c) erscheinen unter den Breiten-Bestehern der Bahnen 3 bzw. 31. Die Raumerzeugung trifft also dieselben Räume.

**(A) Rang 4, Einzelfälle** (`astra_rang4.py`, eigene Regelumsetzung):

| Fall | \|P\| | Breite | nur Differenzen | nur gew. Summen | nur (S) | Fixpunkt |
|---|---:|---|---:|---:|---:|---:|
| Überlebender 0 (Anker Bahn 3) | 48 | besteht | 0 | 0 | 1128 | 0 |
| Überlebender 1 (Anker Bahn 31) | 48 | besteht | 0 | 0 | 1128 | 0 |
| 35 Monomräume ⟨x^a⟩ (\|T\|=4, Rang 4, ≥ 10 Richtungen) | 10–36 | 12 bestehen | – | – | – | 0 in allen 35 |

Positivkontrolle der Paarregeln: Liegen alle Punkte einer affinen Geraden in P, wird kein Paar gestrichen (55/55).

**(B) Einzelnachbarsuche bei p = 7 ohne jede Symmetriereduktion** (`dot_nachbar.c`). Volle Graphmenge der Markierung, alle 42 D, höchstens eine Auslassung. Keine ±d₀-Normierung, keine A₀-Normierung, keine Bahnreduktion. Eine gefundene Auswahl würde per 6×6-Rang aller Dreier geprüft.

| Spreizung | Markierung (Komponentenindex) | Knoten | max. Tiefe | 41-Auswahl |
|---|---|---:|---:|---|
| regulär | (∞,0): (0, 1) | 3 633 122 | 5 | nein |
| Hall {1} | (∞,0): (0, 1) | 3 861 458 | 5 | nein |
| Hall {1} | beide im Gegenregulus: (21, 4) | 4 875 372 | 6 | nein |
| Hall {1} | eine im Gegenregulus: (42, 35) | 3 772 127 | 5 | nein |
| Hall {1} | keine im Gegenregulus: (29, 11) | 3 719 494 | 5 | nein |
| Hall {1} | (0, Gegenregulus): (1, 37) | 3 624 185 | 5 | nein |
| Hall {1} | zufällig: (5, 12) | 3 786 479 | 5 | nein |
| Dickson {3,5,6} | (∞,0): (0, 1) | 4 103 138 | 5 | nein |
| Dickson {3,5,6} | zufällig: (33, 41) | 3 839 591 | 5 | nein |
| Dickson {3,5,6} | zufällig: (7, 19) | 3 698 764 | 5 | nein |
| außerg. Fastkörper | (∞,0): (0, 1) | 6 029 378 | 5 | nein |
| außerg. Fastkörper | (0,∞): (1, 0) | 6 029 378 | 5 | nein |
| außerg. Fastkörper | zufällig: (28, 39) | 3 867 913 | 5 | nein |
| außerg. Fastkörper | zufällig: (26, 7) | 3 695 056 | 5 | nein |
| außerg. Fastkörper | zufällig: (17, 24) | 3 703 658 | 5 | nein |
| André {1,2} | (0, Graph): (1, 2) | 3 706 913 | 5 | nein |
| André {1,2} | (Graph, ∞): (41, 0) | 3 737 651 | 5 | nein |
| André {3,4} | (∞, Graph): (0, 5) | 3 725 438 | 5 | nein |
| André {1,3,4} | (Graph, 0): (3, 1) | 3 743 779 | 5 | nein |
| André {1,2,3} | (0, ∞): (1, 0) | 4 130 674 | 5 | nein |
| André {1,3} | (∞, Graph): (0, 43) | 3 690 719 | 5 | nein |
| André {1,2} | keine Originalachse (über Dot hinaus): (46, 9) | 3 716 368 | 5 | nein |
| André {3,4} | keine Originalachse (über Dot hinaus): (28, 2) | 3 683 982 | 5 | nein |
| André {1,3,4} | keine Originalachse (über Dot hinaus): (48, 41) | 3 690 466 | 5 | nein |

Summe: **24 Markierungen, 96 065 103 Knoten, 0 positiv.** Positivkontrollen mit DD, Marke (∞,0): Auswahlen der Größe 4, 5 und 6 (Hall und außergewöhnlicher Fastkörper) sowie 8 und 10 (Hall) werden sofort gefunden (≤ 368 Knoten). Jede ist per 6×6-Rang aller Dreier bestätigt. Die Suche erklärt also nicht pauschal alles für negativ.

### Detailanmerkungen

1. **(A) Reichweite der Rechnung.** Die Vollständigkeit der Raumerzeugung (§4) ist ein Handargument über den Code. Ich habe es Zeile für Zeile in `rank.cpp` nachvollzogen. Die eigene Raumerzeugung deckt nur sechs der 1664 nichtorthogonalen und keine der 172 orthogonalen Ankerbahnen ab. Sie belegt die Implementierung stichprobenweise, nicht die gesamte Enumeration. Meine Laufzeit liegt bei etwa 20 s je Anker, ohne Streichung kleinerer Bahnnummern. Eine vollständige unabhängige Wiederholung über alle 1836 Bahnen wäre ein Lauf von etwa 10 CPU-Stunden.
2. **(A) Stärke der Regeln.** Astras Differenztest in `rank.cpp` ist nicht iteriert und zählt über ganz P. Schon die iterierte Differenzregel über alle 55 Normierungen streicht beide Überlebende allein. Dasselbe leisten die gewichteten Summen allein; (S) allein streicht dort nichts. Für die Korrektheit ist das unerheblich, für Rang 5 aber nützlich (Teil 2).
3. **(A) Code-Details ohne Einfluss.** In `secant()` bleiben `keys[]` für X und y aus früheren Ankern stehen. Sie werden vor jeder Benutzung über `points[l]==X||y` ausgeschlossen. Die Kandidatenzahl „spaces“ enthält Mehrfachbesuche; der Text sagt das.
4. **(B) Grenze meiner Stichprobe.** Dots Ausschluss „bei jeder Markierung“ beruht für die vier Typen auf Bahnreduktion und Normierung. Ich habe beides von Hand geprüft und 15 Markierungen dieser Typen ohne Reduktion gerechnet, darunter alle Lagen relativ zum Hall-Gegenregulus. Die Vollständigkeit über alle 2450 Markierungen je Typ habe ich nicht unabhängig gerechnet.
5. **(B) Reproduktion von Dots Paket.** Dots eigenes `run.sh` lief in einer Kopie außerhalb des Repos (7 min 27 s, zwei Prozesse) mit „Referenzvergleich: OK“. Das bestätigt die Angabe in Nachtrag 303 (726 s). Indizes in der Tabelle oben: 0 = Achse x=0 (∞), 1 = Achse y=0 (0), ab 2 die Graphen in meiner Aufzählung. Bei Hall {1} sind die Graphen τM_a mit N(a)=1 der Gegenregulus.

---

## Teil 2 · Was sich ergibt (vermutete Punkte, keine Beweise)

1. **(B) Der Einzelnachbartest ist vermutlich typunabhängig.** Alle 24 Markierungen enden in Tiefe 5–6 mit 3,6–6,0 Mio. Knoten. Das gilt für regulär, Hall, beide Fastkörper und André mit und ohne Originalachse; drei André-Markierungen ohne Originalachse liegen außerhalb von Dots Anspruch. Mit DD werden 10-Auswahlen sofort gefunden; größere Ziele habe ich nicht ausgereizt (ein Vorlauf mit Ziel 12 blieb ohne Treffer, endete aber an der Knotengrenze von 50 Mio. und ist kein Befund). Ich vermute, dass das DD-Maximum unter **jeder** festen Spreizung der Ordnung 49 eine kleine Konstante ist, etwa ≤ 2(p+1) = 16, weit unter 41. Dann fielen alle 1347 Typen einzeln. Nächster Test: das exakte Maximum für einige Spreizungen bei p = 7.
2. **(B) Ein Segre-artiger Deckungssatz für die Ziele T_k = F + E·D_k⁻¹.** Für ein festes Paar (i,j) durchläuft D_k⁻¹ = D_k/μ die Quadrik {tr = 0, det = ρ/μ²}. Die Ziele T_k liegen also auf deren affinem Bild, und jedes Ziel sperrt p+1 Komponenten. Ich vermute, dass die Sperrmengen über mehrere Paare (i,j) eine Überlappung erzwingen, ähnlich der Bogenbedingung bei Segre. Daraus folgte eine lineare Schranke für DD-Cliquen. Das entspricht Dots Punkt 3 und meinem Punkt 1 aus der Gegenlese 297/298.
3. **(A) Rang 5 ist vermutlich mit derselben Regelkombination entscheidbar; das Hindernis ist nur die Raumerzeugung.** Die iterierte Differenzregel und die gewichteten Summen über alle 55 Normierungen streichen jeden geprüften Rang-4-Raum vollständig. Für Rang 5 vermute ich als gangbaren Weg: Anker plus volle Maskengruppe a, dann Gruppen modulo ⟨L,a⟩ mit (S)-Masken für die Punkte auf ⟨L,a⟩. Das ist eine zusätzliche Verbindungsstufe statt einer Ebenenaufzählung im Quotienten. Breitenschranke: ≥ 6 aktive Punkte außerhalb jeder Hyperebene mit aktivem Punkt.

---

## Reproduktion & Gates

```
bash scripts/fernziel/gegenlese_p11_nachbarn_opus/run_all.sh
(cd scripts/fernziel/gegenlese_p11_nachbarn_opus && sha256sum -c SHA256SUMS)
```

`run_all.sh` prüft zuerst die `SHA256SUMS` beider Fremdpakete. Dann kompiliert es alle Programme in ein temporäres Verzeichnis (gcc C99 bzw. gnu99, g++ für Astras `rank.cpp`, Python 3 nur Standardbibliothek). Die Ausgabe geht nach `ausgabe.neu` und wird byteweise mit `ausgabe.txt` verglichen. Sie ist deterministisch (fester Seed 20261227) und enthält keine Zeiten. Laufzeit 11 min 38 s Wandzeit (12 min 43 s CPU; AMD EPYC, 4 Kerne, höchstens zwei Prozesse gleichzeitig). Der größte Teil entfällt auf die Dot-Suche (≈ 7,5 min) und `rank.cpp` (≈ 1 min). Ein zweiter vollständiger Lauf war byteweise identisch mit `ausgabe.txt`. `ausgabe.neu` wird nicht eingecheckt.

Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer, geschützte Pfade ohne Diff. Fremdpakete: `SHA256SUMS` von Astra und Dot OK.

## HANDOVER

```text
branch: claude/adoring-tesla-g6q3vy
commit: siehe PR
target: Gegenlese MDS_OBERE_KANTE_P11_ASTRA (Nachtrag 300) und STAERKE5_HALL_NACHBARSPREIZUNGEN_DOT (Nachtrag 303)
ergebnis A: §1-§5 haelt; Ergaenzungen: r<=p-2 (Summe 0), |A|>=10 (Nicht-P-Punkt auf jeder Paargeraden); Korrektur: §2 Anwendung 2 nur fuer Ebenen mit aktivem Punkt (alle Verwendungen erfuellt); Folgerung dim V<=5 haelt bedingt (Dot Halbkreuz §2, Nr. 408 nicht gegengelesen)
ergebnis B: §1.1, §1.2, §2.1, §2.2, §2.3 (Prinzip, DD-A, symm. Uebertrag), §3.1-3.3, §4 haelt; §4 Literatur nicht im Original geprueft
stichproben: A 2 Ueberlebende + 35 Monomraeume + 6 Ankerbahnen unabhaengig erzeugt, 0 Fixpunkt-Ueberlebende; B 24 Markierungen p=7 ohne Symmetriereduktion (Hall 6, ausserg. FK 5, Dickson 3), 96 065 103 Knoten, 0 positiv
live_record: keiner
run_log: unveraendert laut Auftrag (letzte 3: LEMMA-Z-GROSS-ABSCHLUSS, STAERKE5-HALL-NACHBARN, GEGENLESE-HALL-HH-Z)
gate_status: Verifier-SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, geschuetzte Pfade ohne Diff, Repro 2x byteidentisch
files: 9 neu (Bericht + 8 unter scripts/fernziel/gegenlese_p11_nachbarn_opus/) / 0 geaendert / geschuetzte Pfade: leer
deviations: Astras rank.cpp wird zur Reproduktion unveraendert ausgefuehrt (liefert Ueberlebende); unabhaengige Raumerzeugung nur 6/1664 Ankerbahnen, orthogonaler Fall nur per Code-Lesung; Dot-Markierungsbahnen (370, 17 760) nicht nachgezaehlt; Budget Repro 11 min 38 s / gesamt ca. 3 h
unverified: Vollstaendigkeit §4 Astra (H, Codelesung); Rédei-DOI, Zassenhaus, Mathon-Royle, Dover (L); Eingaenge Dot Nr. 408/Halbkreuz §2 (L); Teil-2-Punkte sind Vermutungen
repro: bash scripts/fernziel/gegenlese_p11_nachbarn_opus/run_all.sh && (cd scripts/fernziel/gegenlese_p11_nachbarn_opus && sha256sum -c SHA256SUMS)
sha256: 6854be06d53d09b33988a9b0e839662cde6580c9a2ef8de7bcaf91f044cd1298 (ausgabe.txt)
decision_question: (1) Astra-Rang-4 als B eintragen (mit Ergaenzungen/Korrektur §2)? (2) Dot Nr. 303 als B eintragen? (3) Folgeauftrag exaktes DD-Maximum unter fester Spreizung p=7 (Vorhersage <=16, Tabellenwert entfaellt)? (4) Rang 5 bei Astra mit iterierter Differenzregel?
```
