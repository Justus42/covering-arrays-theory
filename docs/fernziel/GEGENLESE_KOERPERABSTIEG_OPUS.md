# Gegenlese: Körperabstieg (Nachtrag 417) und MR-Körperblock (Nachtrag 418), Dot

31.12.2026 · Opus (Anthropic), andere Modellfamilie als der Autor (Dot/OpenAI), Fremdgegenlese
außerhalb der Stufen · Branch `claude/youthful-johnson-62je2f`, Basis `main @ 0799096` (nach #929, #930).

Gegenstand:
- A) [STAERKE5_KOERPERABSTIEG_DOT.md](STAERKE5_KOERPERABSTIEG_DOT.md) (SHA-256 `e4c491c2…6f38`),
  Prüfer [`scripts/fernziel/staerke5_koerperabstieg_dot/`](../../scripts/fernziel/staerke5_koerperabstieg_dot/).
- B) [STAERKE5_MR_KOERPERBLOCK_DOT.md](STAERKE5_MR_KOERPERBLOCK_DOT.md) (SHA-256 `9cd8769b…487f`),
  Prüfer [`scripts/fernziel/staerke5_mr_koerperblock_dot/`](../../scripts/fernziel/staerke5_mr_koerperblock_dot/).

Eigene Prüfer: [`scripts/fernziel/gegenlese_koerperabstieg_opus/`](../../scripts/fernziel/gegenlese_koerperabstieg_opus/)
(`sh run_all.sh`, etwa 50 s, Python-Standardbibliothek, feste Seeds, Referenz in `ref/` ohne Zeiten;
`run_all.sh` ruft am Ende Dots beide `run.sh` unverändert auf). `RUN_LOG`, `THEOREMS`, `STATUS`
unverändert.

Belegarten: **H** = von mir per Hand nachvollzogen, **R** = mit eigenem Programm nachgerechnet,
**Ü** = Repo-Eingang (B oder C), nicht erneut geprüft, **Z** = Literatur, nicht gelesen.
Dots Prüfer: A `sha256sum -c` 7/7 OK, `run.sh` Rückgabe 0, drei Referenzen identisch (4,5 s);
B `sha256sum -c` 12/12 OK, `run.sh` Rückgabe 0, fünf Referenzen und JSON identisch (8,8 s).

---

# Teil 1: Urteil

## 1.0 Übersicht

| Aussage (Dot) | Fundstelle | Urteil | Begründung |
|---|---|---|---|
| P(U) ist Baer-Teilgerade auf ℓ_U, \|P(U)\| = p+1 | A §2 | **hält** | H: zwei k-unabhängige Vektoren in einer K-Geraden machen U K-invariant |
| **Satz F2**: P(U) ⊂ F; jeder freie Punkt in ≤ 2 P(U); \|F\| ≥ ⌈m(p+1)/2⌉ | A §2 | **hält** | H: Sekantenpunkt ⇒ U ∩ (X⊕Y) ≠ 0; drei Vektoren in 2D-Raum z ⇒ Relation zwischen drei Komponenten |
| Unbesetzte freie Punkte: s = 2f − m(p+1) = n₁ + 2n₀ nur obere Schranke für Einzelstellen | A §2 | **hält** | H: Identität nachgerechnet; s wird überall nur als obere Schranke benutzt (a ≤ ⌊s/(p+1)⌋, LP+). Bei b = 27 erzwingt s = 0 tatsächlich n₀ = n₁ = 0 |
| Tangential, Doppellinie, ≤ 1 Blockpunkt auf ℓ_U | A §2 | **hält** | H: U ⊕ X = KU bzw. U ⊕ U′ = Kℓ; jeder dritte Vektor darin verletzt DD |
| **Satz M2**: Σμ = S, Σμ² = T = S + 6·C(b,4) | A §3.1 | **hält** | H; R an vier zufälligen Bögen (p = 5, 7) exakt |
| (M) geschlossene Form von N − S²/T | A §3.1 | **hält** | R: 353 Fälle (p = 3…13), 0 Abweichungen, exakt rational |
| Energie (ME), Schranke (MI) | A §3.1 | **hält** | H: (μ−c)(μ−c−1) ≥ 0 für ganze μ, c; gilt für jedes ganze c ≥ 1 |
| Asymptotik b ≤ (2+o(1))p^{3/2} | A §3.1 | **hält** | H: p+1 verschiedene Tangenten durch einen Blockpunkt ⇒ m ≥ p−1 |
| **Satz LP** | A §3.2 | **hält** | H: Σ_ℓ μ = C(b,2) auf äußerer Linie, ≤ q−p Punkte mit μ > 0, 2re ≤ e(e+1) + r(r−1); Schnitte äußerer Linien nie in B |
| **LP+** (s′ ≥ u·max(p+2−u,0), P_F ≥ ⌈(u(p+1)−s′)/2⌉) | A §3.2 | **hält** | H: Punkte einfach belegter Linien teilen nur mit anderen einfach belegten Linien, je höchstens einen |
| Tafel §3.3 für p = 5, 7 | A §3.3 | **hält** | R: eigene Implementierung, jede Stufe 3 ≤ b ≤ q−1 einzeln: p=5 F2+MI 18, LP/LP+ 15; p=7 F2+MI 27 (28…48 lückenlos), LP/LP+ 27 (26 fällt). Alle c gleichzeitig ändern nichts |
| b = 26: E ≥ 572 > 486 | A §4.1 | **hält** | R: m=23, N=2425, S=15600, T=105300, c=6, D=31, f ∈ [92,103], E(92)=486, −42 je f; L ≥ 11 (bei f ≤ 95 sogar 12, Minimum 612) |
| b = 27: f = 88, s = 0, a = 0, u = 0, L = 11 | A §4.2 | **hält** | R: E = 244…20 auf f = 88…92; LP-Minimum 198 lässt nur f = 88; u ∈ {2,…,8} unmöglich (u−1 < 8), u ≥ 10 kostet ≥ 320 > 244; einziger Zustand (88, 0, 11) |
| Elf disjunkte Baer-Teilgeraden; Schnittpunkte der Träger nicht darauf | A §4.2 | **hält** | H: ein Punkt von P(U) auf fremdem Träger ℓ′ liegt in Kℓ′ = U₁′ ⊕ U₂′ (DD) |
| Zwei Baer-Teilgeraden teilen ≤ 2 Punkte | A §4.3 (i) | **hält** | R: alle 130 bzw. 350 Teilgeraden, alle Paare, Maximum 2 |
| **Zentrenlemma C** | A §4.3 (ii) | **hält** | H: π_X τ₁ π_X⁻¹ = τ₂ und π_X(O) = O ⇒ X ∈ τ₁(O)τ₂(O). R an 20 eigenen zufälligen Paaren (beliebige Geraden, nicht nur Normkreise): stets genau p+1 Zentren, alle auf der Geraden; Negativkontrolle trennt |
| **Satz BP**: Defizienz-2-Ergänzung je Anker, Parität je K-Richtung, beide Lochfälle, b·⌊L/2⌋ ≤ L(L−1) | A §4.4 | **hält** (ein stiller Schritt ergänzt, s. 1.2) | H; Bruck/Lemma 1 Ü. R: Einzelkopie scheitert (24 > 20 bzw. 22); Mindestpaare 7 (11 Kopien) bzw. 5 (12 Kopien), 27·5 = 135 > 110; alle geraden m, L ≥ 2, b > (q+1)/2 für p = 5, 7, 11 widersprüchlich |
| **Korollar 26** (q = 49), Schwelle 16 bei q = 25 | A §4.5 | **hält** | b ≥ 28 F2+MI, 26 LP, 27 BP (R/H). p=5: LP/LP+ schließt 16…24 aus (R) |
| Pseudo-Ovale mit 50 Elementen | A §4.5 | **hält** | H: bei 27 ≤ b ≤ 49 eine K-Komponente, bei b = 26 eine fremde entfernen |
| Anschluss an den Code über N3, Nr. 360/364 | A §4.5 | **hält** (Ü) | K-linear ⇒ jeder Dreierschnitt regulär ⇒ ≤ 2 Bögen (Satz D) gegen 3 (Lemma 2); kein Kegelschnitt-Schritt nötig |
| Rangpreis δ_J ∈ {0, 2}, (KP) Σδ ≥ 48 | A §5.1 | **hält** | H: u, Ju ∈ U ⇒ U J-invariant (irreduzibles Minimalpolynom) |
| **Satz CK**, Zentralisator k[A], ≤ p+1 gemeinsame Komponenten, 21 bzw. 10 Körper | A §5.2 | **hält** | H; R: 21 (p=7), 10 (p=5) Teilkörper; drei 25er-Blöcke ⇒ ≥ 51 > 49 |
| **Satz J5**: Partitionstafel, 3x ≤ 2y + 10, Σx ≤ 290, Σ ≤ 320 | A §6 | **hält** | R: alle 52 Partitionen, 7 Typen, Minimalabstand 0; ganzzahliges Maximum von Σx unter Σy ≤ 210 ist genau 290 |
| Globale Schranke ≤ 27 invariante Komponenten im 10D-Raum | A §6 | **hält** | H: zwei invariante ausquotientieren ⇒ Fastebene mit ≥ 26 |
| **Satz R0** (MR mit festem Anker, beliebige Spreizung) | B §2 | **hält** | H: Polynomgrad ≤ k nach Multiplikation mit den Polen; CT-Identität algebraisch geprüft. R: p=5 mit **regulärer** Grundspreizung (Dot: halbierte André): 759/5313/8855 MR-Tests und 759 CT-Tests ohne Fehler, globale MR1 scheitern (37/39/34) |
| Hermite-Konstruktion, Stärke 5 auf 29 Spalten | B §4.2 | **hält** | H: fünf Nullungen ⇒ Teiler vom Grad 10 (bzw. 8 bei Grad ≤ 7). R: alle 118 755 Fünfertupel direkt |
| Maximaler K-Block 6 in den 27er-Fastebenen (p = 7), 5 bei p = 5 | B §4.2 | **hält** | R mit eigenem Verfahren (Dreieranker + Konjugation, nicht Dots Viererrahmen): volle 29er-Liste Maximum 6; **alle 210** Fastebenen (nicht nur Dots drei) Maximum 6; p = 5 alle 45: 5 |
| **Analytische Blockschranke** max(6, (p+5)/2) | B §4.3 | **hält mit Korrektur** (nur Schärfung) | H: Eigenebene E, Projektion, Geschlechtszählung, Deckinvolution. Im Fall ψ ≠ ψ^p sind auch reelle Fixpunkte Übereinstimmungspunkte, also ≤ 3 statt 4; ohne Einfluss auf das Maximum |
| **Satz HL**: (EXT) ⇔ X enthält projektive Gerade | B §5.1 | **hält** | H: Blockmatrix [[H,0],[L,I]]; Fünferprüfung ohne c ⇔ L\|R_S invertierbar ⇔ kein αℓ+βm verschwindet auf R_S |
| Chebyshev-Quoten 48/N₅ und 288/(55 N₅) | B §5.1 | **hält** | R: exakt rational |
| Regulärer Zweierquotient verhindert jede Skalarerweiterung | B §5.1 | **hält** (Ü: Satz D) | H: Wort mit a = b = 0, s ≠ 0 existiert (dim 5 > 4), liefert Bogen über seinem eigenen Tripel; dort liefern a, b zwei weitere, alle drei verschieden |
| **M2-I** (falsche Liftfamilie bei p = 7) | B §5.3 | **hält** | R: 1+2+4 ≡ 1+4+16 ≡ 0, Kuben ≡ 3 (mod 7); −3 Quadrat mod 7, nicht mod 5; s und B passen (−1 ≡ 6 ≡ 20); 1176/18 424 Tripel. H: Differenzen bei S ∋ j* invertierbar aus Stärke 4 |

**Gesamturteil.** Beide Lieferungen halten. Korollar 26 ist mit den angegebenen Eingängen
(Bruck/Lemma 1 für BP, N3/Satz D für den Code-Anschluss) richtig, und alle ganzzahligen Schranken
stimmen mit eigenen Programmen überein. Eine Korrektur betrifft nur eine Zwischenschranke in B §4.3
(Schärfung). In BP fehlte ein stiller Schritt, er ist in 1.2 ergänzt.

## 1.1 Zu A §2–§4.2: F2, Momente, LP, Randzahlen

- **Unbesetzte freie Punkte.** Die Rechnung ist sauber getrennt. f = |F| zählt alle Punkte mit
  μ = 0 außerhalb von B, besetzt oder nicht. In (ME) und (MI) gehen nur Punkte mit μ > 0 ein,
  also genau N − f Stück. In F2, a ≤ ⌊s/(p+1)⌋ und LP+ wird s nur nach oben benutzt. Das ist
  zulässig, weil n₁ ≤ n₁ + 2n₀ = s. Erst bei b = 27, f = 88 folgt s = 0 und damit n₀ = n₁ = 0.
  Die anschließende Aussage „jeder freie Punkt exakt doppelt belegt“ ist daher korrekt.
- **Wahl von c.** (ME), (MI) und LP gelten für jedes ganze c ≥ 1 (das D in LP mit demselben c).
  Mein Programm verlangt LP für alle c von 1 bis 3⌊T/S⌋+3 gleichzeitig mit denselben (f, a, L).
  Für p = 5, 7 schließt das keine weitere Stufe aus. Dots c = ⌊T/S⌋ verschenkt also nichts.
- **p = 5.** F2+MI allein ist nicht monoton: 17 und 19…24 fallen, 18 nicht. Dots Programm prüft
  jede Stufe einzeln, die Tafelzahl 18 ist richtig. LP/LP+ schließt 16…24 aus (bei b = 16 schon
  ohne LP+: E ≤ 40 < 180).
- **b = 26.** Dots Zahlen stimmen alle (Ausgabe `ref/schranken.txt`). Feiner: für f ≤ 95 ist
  a = 0, also L ≥ 12 und das LP-Minimum 612. Am Schluss ändert das nichts.
- **b = 27.** Die LP-Kette ergibt genau einen Zustand (f, a, L) = (88, 0, 11). Das stimmt mit
  Dots `bounds.txt` überein. Ohne LP+ (P_F = 0) bleiben 12 Zustände, alle mit f = 88; das
  Paarargument u ≥ 10 ist also nötig.

## 1.2 Zu A §4.3–§4.5: Zentrenlemma C, Satz BP, Korollar 26

- **Zentrenlemma C.** Der Frobenius-Schluss ist vollständig. Die Involution mit Fixmenge P_i
  ist eindeutig: Eine Kollineation von PG(1,K), die drei Punkte von P_i festhält, ist in
  Normierung x ↦ x oder x ↦ x^p. Zusatz aus der Rechnung: Die Zahl der Zentren ist **immer genau
  p+1**, nicht nur an Dots Kreispositionen. Grund: Die Projektivitäten ℓ₁ → ℓ₂ mit P₁ ↦ P₂ sind
  eine PGL₂(p)-Nebenklasse. Diejenigen mit O ↦ O sind Perspektivitäten, und ihre Zahl ist die
  Ordnung des Stabilisators eines nichtreellen Punkts in PGL₂(p), also p(p²−1)/(p²−p) = p+1.
  Geprüft an 12 (p = 5) und 8 (p = 7) Paaren mit zufälligen Geraden und Basen. Gegenprobe: Für
  eine andere Teilgerade P₂′ auf derselben Geraden liegen 0 ihrer Zentren auf der mit P₂
  berechneten Geraden.
- **Satz BP, ergänzter Schritt.** Dot benutzt stillschweigend, dass die projizierten
  Fremdkomponenten keine der b−1 Blockrichtungen treffen. Das folgt aus F2: Läge z ∈ P(U) auf
  der Geraden XY mit Y ∈ B, so läge z auf einer Sekante. Erst damit sind die übrigen m+2
  Richtungen genau die von Paaren und Ergänzung überdeckten. Der Rest (gerade Restbelegung,
  Ergänzung beide K-linear oder beide nicht und dann gleich, Einzelkopie unmöglich wegen
  (q−1)/2 > 2L, Mindestzahl gleich projizierter Paare ⌊L/2⌋, Kapazität zwei Anker je Paar) ist
  richtig. Die Gruppierungen 3+2+2+2+2 (7 Paare) und 2+2+2+2+2+2 mit entfernter Lochkopie
  (5 Paare) sind die Minima; mein Programm zählt alle Partitionen in Teile ≥ 2 durch.
- **Eingang Bruck.** Die Defizienz-2-Ergänzung ist Fable Lemma 1 (dort für Z_T im Code, hier
  für den Quotienten V/X eines beliebigen Pseudo-Bogens; derselbe Satz von Bruck über partielle
  Spreizungen von PG(3,p) mit Defizienz 2). Ich habe Bruck nicht neu geprüft (Ü).
- **Korollar 26.** Lückenlos: 28…48 (F2+MI), 26 (LP), 27 (LP → Paarlage → BP). Für den Code:
  Ist eine Fastebene ganz K-linear, so ist jeder ihrer Quotienten nach einer Komponente die
  reguläre Spreizung (48 K-Geraden, Bruck-eindeutig ergänzt). Dann widersprechen Lemma 2 (N3,
  drei Bögen) und Satz D (desarguessch zwei). Das ist genau der Anschluss aus Nr. 459.

## 1.3 Zu A §5–§6: Rangpreis, Satz CK, Satz J5

Alle Schritte halten. Bei J5 ist die Normierung richtig: Strukturen, die drei Achsen und die
Diagonale erhalten, sind diag(J₀,J₀,J₀); U_j ist im Quotienten genau dann invariant, wenn die
behaltenen C_{rj} = A_{rj}⁻¹J₀A_{rj} gleich sind. Die Tafel (x, y) und 3x ≤ 2y + 10 sind exakt,
und 290 ist auch das ganzzahlige Optimum. Die Schranke ist also mit diesen Eingängen nicht zu
verbessern. Die Aussage gilt für **ein festes** J₀ in allen zehn Quotienten; Dot sagt das.

## 1.4 Zu B: R0, Hermite, §4.3, HL, M2-I

- **R0.** Die Differenzenmatrix mit Anker 0 ist eine K-Matrix aus Werten von 1, t, 1/t,
  1/(t−1). Eine Relation hätte nach Multiplikation mit höchstens zwei Polen Grad ≤ k und k+1
  Nullstellen. Die CT-Identität habe ich algebraisch geprüft: beide Seiten sind
  (D_i−D_j)(Δ_i⁻¹ − Δ_j⁻¹)⁻¹ mit Δ = σ − σ₀. R0 gilt also für jede Grundspreizung. Meine Rechnung
  benutzt absichtlich die reguläre statt Dots André-Spreizung.
- **Hermite, K-Block.** Eigenes Verfahren: Jeder Block mit ≥ 3 Elementen enthält ein
  Ankertripel. In dessen Koordinaten hat die Struktur die Form diag(J₁,J₂,J₃), und J₁ ist ein
  fester Erzeuger eines der p(p−1)/2 Teilkörper. Eine weitere Komponente {(x, xA, xB)} ist genau
  dann invariant, wenn (J₂, J₃) = (A⁻¹J₁A, B⁻¹J₁B). Gruppiert man nach diesem Schlüssel, erhält
  man die Blöcke exakt. Es werden alle Blöcke der vollen 29er-Liste (Grad < 6, alle 21
  nichtreellen Klassen) gesammelt; der Block einer Teilliste ist der Schnitt. Ergebnis p = 7:
  Maximum 6, Blöcke der Größe 6: 504, alle vom Typ 4 nichtreell + 2 reell (∞ als reell gezählt).
  Kontrollen: Kegelschnitt p = 5 (25 von 25), p = 7 (14 von 14), gepflanzt (8 K-Geraden plus
  4 zufällige Nicht-K-Geraden: J_std-Block genau gefunden).
- **§4.3.** Der Beweis hält. Nachvollzogen: E und E^p sind komplementär, eine invariante
  Komponente trifft E. Kein reeller Kurvenpunkt liegt in E, Basispunkte sind höchstens d ≤ 3.
  Im birationalen Fall zählt das Geschlecht der Bildkurve, die Bedingungen sind unabhängig
  (Hermite-Interpolation an verschiedenen Punkten). Damit d + (4−d)(3−d)/2 ≤ 6. Im
  nichtbirationalen Fall bleibt nur d = 1, e = 4 mit Deckinvolution ψ. **Korrektur (Schärfung):**
  Ist ψ ≠ ψ^p, dann ist jeder reelle Fixpunkt von ψ auch Fixpunkt von ψ^p, also ein
  Übereinstimmungspunkt. Zusammen mit den Paaren gibt es davon höchstens zwei, insgesamt also
  ≤ 1 + 2 = 3 gute Komponenten (Dot: 4). Am Maximum max(6, (p+5)/2) ändert das nichts. Der
  Typ der gefundenen 6er-Blöcke (Basispunkt + 3 Paare + 2 reelle) passt zum Fall ψ = ψ^p mit
  r = 2, der für p = 7 genau 6 = (p+5)/2 gibt.
- **HL.** Äquivalenz richtig. Beim Zweierquotienten: Das Wort mit a = b = 0 und s ≠ 0 gibt einen
  Bogen über **seinem eigenen** nichtkopunktalen Tripel. Über diesem liefern die Familien a, b
  zwei weitere (Strenge 4 und Lemma-2-Argument), und alle drei sind verschieden. Satz D (Ü) gibt
  dort höchstens zwei. Das Argument hält.
- **M2-I.** Hält. Die Momentenbedingung (D2) ist mit der Liste (46 × 0, A x) und den Löchern
  2Ax, 4Ax erfüllt, die dritte Potenzsumme nicht. Bei p = 5 hat 1 + c₁ + c₂ = 1 + c₁² + c₂² = 0
  keine Lösung.
- **Nicht geprüft:** Die Zuschreibung der Hermite-Konstruktion an Pavese–Santonastaso
  (arXiv 2602.23130). arXiv ist aus dieser Umgebung nicht erreichbar (Z). Für das Ergebnis ist
  sie unerheblich, die Konstruktion ist hier vollständig nachgerechnet.

## 1.5 Dots Prüfer

Beide `run.sh` laufen mit Rückgabe 0, alle Referenzen identisch. Inhaltlicher Vergleich:
`bounds.txt` und meine `schranken.txt` stimmen in jeder Randzahl überein (b = 16 bei p = 5,
b = 26, 27; Tafelmaxima 18/15 und 27/27). Dots `geometry.txt` (p+1 Zentren je Kreisposition)
stimmt mit meinen allgemeinen Kreispaaren überein. Die Hermite-Maxima aus `twist.txt` (6, 6, 6
und 5, 5, 5) ergeben sich auch aus meinem unabhängigen Verfahren, und zwar für alle 210
(bzw. 45) Fastebenen.

---

# Teil 2: Was sich ergibt (vermutet, nicht bewiesen)

1. **25 ist die Grenze dieser Methode.** Bei b = 25 lassen F2, MI, LP und LP+ noch 771 Zustände
   (f, a, L) zu, bei b = 24 noch 403. Auch die Wahl aller c gleichzeitig hilft nicht. Der
   Einzelkopie-Schritt von BP braucht (q−1)/2 > 2L und versagt genau bei b = (q+1)/2 = 25
   (24 = 24). Vermutung: Eine Schwelle unter 26 braucht einen neuen Eingang, etwa die
   Überdeckung je Anker auch ohne vollständige Doppelbelegung. Schärfere Zahlen in derselben
   Momentenkette genügen nicht.
2. **Hermite-Dichte wächst linear in p.** Die 6er-Blöcke bei p = 7 haben alle den Typ aus dem
   Fall ψ = ψ^p in §4.3. Vermutung: Für p ≥ 11 ist das Maximum genau (p+5)/2. Die kurzen echten
   MR-Modelle hätten dann K-Dichte Θ(p), während Korollar 26 etwa q/2 verlangt. Das würde Dots
   Diagnose stützen, dass die fast zweifache Ausfüllung der Richtungen der fehlende Eingang ist.
3. **Zentrengerade explizit.** Für jedes Paar äußerer Träger ist die Zentrengerade
   τ₁(O)τ₂(O) explizit, und sie trägt stets genau p+1 Zentren. Vermutung: Mit dieser Geraden
   lässt sich BP auf Lagen mit wenigen einfach belegten Trägern (kleines u > 0) ausdehnen. Dann
   könnte b = 25 doch erreichbar werden, wenn man es mit einer schwächeren Paarstruktur aus LP
   verbindet.

---

## Reproduktion

```
sh scripts/fernziel/gegenlese_koerperabstieg_opus/run_all.sh
```

Prüft `SHA256SUMS` (10 Dateien), rechnet `schranken.py`, `zentren.py`, `hermite.py` und
`kleinrechnungen.py` und vergleicht mit `ref/`. Danach laufen Dots beide Prüfer. Laufzeit
≈ 50 s auf 4 Kernen (einfädig), Rückgabe 0.

```
HANDOVER
branch: claude/youthful-johnson-62je2f (Basis main @ 0799096)
target: Fremdgegenlese Nachtrag 417 (Koerperabstieg) und 418 (MR-Koerperblock), Dot
files: 1 Doku + 11 Pruefdateien neu (5 .py, run_all.sh, SHA256SUMS, 4 ref) / 0 geaendert / geschuetzte Pfade: leer
verdict: A haelt vollstaendig (BP: ein stiller Schritt ergaenzt); B haelt, §4.3 mit Schaerfung (4 -> 3 im Fall psi != psi^p)
own_numbers: p=5 Max F2+MI 18, LP 15; p=7 F2+MI 27, LP 27, b=26 572>486, b=27 einziger Zustand (88,0,11), BP 135>110; Hermite p=7 Max 6 in allen 210 Fastebenen
deviations: keine; RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag); P.-S.-Zuschreibung nicht gelesen (arXiv nicht erreichbar)
unverified: Bruck/Fable Lemma 1, Lemma 2 (N3), Satz D (Ue); Asymptotik A §3.1 und §4.3 nur H; Teil 2 Vermutung
repro: sh scripts/fernziel/gegenlese_koerperabstieg_opus/run_all.sh (ca. 50 s, rc 0)
decision_question: Korollar 26 (A) und Nachtrag 418 (B) nach dieser Fremdgegenlese als B eintragen?
```
