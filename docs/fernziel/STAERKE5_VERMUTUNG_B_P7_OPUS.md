Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 – Vermutung B bei p = 7 als Matchingproblem

28.12.2026 · Opus (Anthropic) · Branch `claude/staerke5-vermutung-b-p7-opus` (Basis `main`). Auftrag: [Gegenlese Baer-Brücke](GEGENLESE_BAER_BRUECKE_DOT.md), Teil 2 Punkt 1 (Dots Vorschlag), mit Korrektur K2. Eingänge: THEOREMS Nr. 427 (Bogenübersetzung DD ⇔ K(u) Bogen für alle u), Nr. 428 (Satz F, Satz R, Lemma D, Teilsatz BB). Skripte: [`scripts/fernziel/staerke5_vermutung_b_p7/`](../../scripts/fernziel/staerke5_vermutung_b_p7/). `RUN_LOG`, `THEOREMS`, `STATUS` sind auftragsgemäß unverändert.

Belegarten: **H** = von Hand hergeleitet, **R** = mit eigenem Programm vollständig nachgerechnet, **Z** = Zeuge (explizite Auswahl, per 6×6-Rang aller Dreier und Determinanten direkt geprüft), **S** = Suche ohne Vollständigkeit, **G** = Größenabschätzung (Knuth-Schätzer, statistisch), **L** = Eingang übernommen, hier nicht neu geprüft, **V** = Vermutung.

---

## Ergebnis zuerst

**Die Matchingfrage ist bei p = 7 nicht entschieden (Abbruchregel).** Der vollständige Baum für „11 disjunkte Paare im selben (u, P)-Büschel“ hat nach Knuth-Schätzung etwa 10¹⁴ bis 10¹⁵ Knoten, also rund 10¹⁰ Sekunden. Das liegt fünf bis sechs Größenordnungen über dem Budget. Entschieden ist dagegen: Die Normierung ist mit beiden Originalachsen zulässig, die Paarbedingung zerfällt in eine Gleichung für die erste Zeile und lineare Ungleichungen für die zweite. Bei p = 7 gibt es Auswahlen mit **7** Paaren. Bei p = 5 ist das exakte Maximum 5, und genau diese BB-Schwelle erreicht schon eine Auswahl der Größe 10. Alle gefundenen Paarzeugen sind inklusionsmaximal.

| Nr. | Ergebnis | Belegart | Geltungsbereich |
|---|---|---|---|
| 1 | **Normierung mit beiden Achsen (K2):** Links- und Rechtsmultiplikation A ↦ gAh, D ↦ h⁻¹Dh erhalten DD und **beide** Spreizbedingungen, ohne A und B zu mischen. Damit sind u = (1,0), P = P∞ und für eine gepaarte Steigung m₀ = θ, f₀ ∈ {k+θ : k ≠ 0}, g₀ = θf₀ ohne Einschränkung. Es wird nicht gedreht. | H; R (Gruppenwirkung an 300 Zufallsauswahlen, Regularität auf den Steigungen) | p ungerade |
| 2 | **Koordinaten (m, f, g):** A_m ↔ (f, g) = (Φ_m(Zeile 1), Φ_m(Zeile 2)) ist bijektiv; c_m(u) = u₁f + u₂g. Paar an (u = (1,0), P∞) ⇔ f_i = f_j. Paarwerte liegen nie in den Klassen F_p* (A-Kollision) und θF_p* (B-Kollision). | H; R (alle 84 672 Elemente) | p ungerade |
| 3 | **Dreierform:** DD(i,j,k) ⇔ Δf = det[1 m f] und Δg = det[1 m g] sind F_p-linear unabhängig ⇔ Im(Δf·Δḡ) ≠ 0. Bei festen f-Werten ist jede DD-, Spreiz- und Rangbedingung eine **lineare Form ≠ 0** in den F_p-Koordinaten der g-Werte. | H auf Nr. 427 (L); R (360 114 Zufallsdreier gegen 6×6-Rang, 0 Abweichungen) | p ungerade |
| 4 | **Größe des vollständigen Baums** (11 Paare, p = 7): Mittel ≈ 10¹⁵, Median ≈ 10¹⁴ Knoten bei ≈ 3·10⁴ Knoten/s. Schon „6 Paare“ hat denselben Baum: Die Schranke schneidet erst ab etwa 5 Paaren. | G (10⁵ Knuth-Proben je Ziel) | p = 7 |
| 5 | **Kalibrierung, exakt:** p = 3: höchstens 2 Paare (vollständiger Baum, 60 Knoten). p = 5: höchstens **5** Paare (vollständiger Baum zu Ziel 6, 2,1·10⁸ Knoten), und 5 werden erreicht, Zeuge mit 10 Elementen. Die BB-Schwelle bei p = 5 (h = 0) ist genau 5. | R; Z | p = 3, 5 |
| 6 | **p = 7, Zeugen:** 7 Paare (14 Elemente, invariant unter einer Involution; an **jedem** u mindestens 5 Paare durch einen Punkt von b₀). Ferner zwei Zeugen mit 6 Paaren. Kein Zeuge mit 8. | Z; S | p = 7 |
| 7 | **Symmetrische Teilräume:** Unter einer zyklischen Gruppe der Ordnung 6, die u und P∞ festhält, sind höchstens **6** Paare möglich (alle zulässigen Varianten vollständig durchgerechnet). Unter Ordnung 3 hat nur eine Variante zulässige Bahnen; die Suche dort erreicht 6. | R; S | p = 7 |
| 8 | **Erweiterbarkeit:** Alle Paarzeugen (7, 6, 6 Paare bei p = 7; 5 bei p = 5) sind inklusionsmaximal; kein einziges weiteres Element passt. Bis zu einer vollen Auswahl (40 Elemente) fehlen 26 Elemente. | R (direkt über alle freien Steigungen und alle invertierbaren A) | p = 5, 7 |
| 9 | **Frage 4:** Nr. 1–3 gelten für jedes ungerade p. Das Matchingargument allein trägt nach Nr. 5 nicht allgemein: Bei p = 5 ist die Paarforderung schon mit einer halb so großen Auswahl erfüllbar. Ein allgemeiner Beweis braucht die Kopplung von Paarzahl **und** Größe. | H; R | – |

**Kern.** Dots Vorschlag ist sauber formulierbar: Nach Normierung ist die erste Zeile jedes gepaarten A_m durch m und den gemeinsamen Wert f festgelegt, und die zweiten Zeilen bilden ein Problem „lineare Formen ≠ 0“ über F_7. Für einen Widerspruch reicht die Struktur aber nicht ohne vollständige Suche. Diese Suche ist zu groß. Die Daten zeigen auch, dass die Paarzahl allein zu schwach ist: Bei p = 5 erreicht eine kleine Auswahl die BB-Schwelle, und bei p = 7 steigt die gefundene Paarzahl mit jeder besseren Suche (5, 6, 7).

---

## 1. Aufgabe und Lesestand

Lesestand: `main` am 28.12.2026 (Nachtrag 329, THEOREMS Nr. 428). Gelesen: [Baer-Brücke](STAERKE5_BAER_BRUECKE_OPUS.md), [Gegenlese Dot](GEGENLESE_BAER_BRUECKE_DOT.md), `scripts/fernziel/staerke5_baer_bruecke/geo.h`, `zeugen.cpp`, `zeugen.txt`. Satz R, Lemma D und Teilsatz BB werden als Eingang übernommen (L, THEOREMS Nr. 428, Belegart B).

Die Frage: Teilsatz BB liefert für eine Auswahl mit |M| = p² − p − h (h ≤ 2) an **jedem** u einen Punkt P ∈ b₀ mit mindestens 14, 12 bzw. 11 disjunkten Sekantenpaaren (p = 7). Gibt es eine DD-Auswahl mit beiden Spreizbedingungen und mindestens 11 Paaren durch denselben Punkt? Gibt es keine, folgt Vermutung B für p = 7.

Bezeichnungen wie in Nr. 428: q = p², F = F_p(θ), θ² = N (p = 7: N = 3; p = 5: N = 2; p = 3: N = 2), Φ_m(X, Y) = Y − mX, D_m nach Dot §1.1, B_m = A_m D_m, K(u) = {[m : c_m(u) : 1]} ∪ {V}, P∞ = [1:0:0], P_s = [s:0:1].

## 2. Koordinaten und Normierung (H, R)

### 2.1 Koordinaten

Für m ∉ F_p ist Φ_m: F_p² → F eine F_p-lineare Bijektion. Setze

  f_m = Φ_m(Zeile 1 von A_m), g_m = Φ_m(Zeile 2 von A_m).

**Lemma K.** (a) A ↦ (f, g) ist eine Bijektion M₂(F_p) → F². (b) c_m(u) = Φ_m(uA_m) = u₁f_m + u₂g_m. (c) A_m ist invertierbar ⇔ f_m, g_m sind F_p-linear unabhängig ⇔ Im(f_m ḡ_m) ≠ 0. (d) Die Zeilen von B_m haben die Bilder f_m/θ und g_m/θ unter Φ_m.

*Beweis.* (a), (b), (c) folgen aus Linearität und Bijektivität von Φ_m. Für (c): x, y ∈ F mit y ≠ 0 sind genau dann abhängig, wenn x/y = xȳ/N(y) ∈ F_p, also xȳ ∈ F_p; für y = 0 ist xȳ = 0. (d) ist Dots Identität Φ_m(xD_m) = Φ_m(x)/θ (geprüft in `verify`, Punkt 1). □

**Lemma DD (Dreierform).** Für drei verschiedene Steigungen sei Δf = det[[1, m_i, f_i], [1, m_j, f_j], [1, m_k, f_k]], ebenso Δg. Dann gilt DD(i, j, k) ⇔ Δf, Δg sind F_p-linear unabhängig ⇔ Im(Δf·Δḡ) ≠ 0.

*Beweis.* Nach Nr. 427 (L) ist DD gleichwertig dazu, dass K(u) für jedes u ≠ 0 ein Bogen ist. Drei Punkte [m : c : 1] mit verschiedenen m sind genau dann kollinear, wenn det[1 m c] = 0. V liegt mit zwei Punkten nur bei gleichem m auf einer Geraden. Wegen (b) ist det[1 m c(u)] = u₁Δf + u₂Δg. Diese Form verschwindet für kein u ≠ 0 genau dann, wenn Δf, Δg unabhängig sind. □

R: 360 114 Zufallsdreier (ein Viertel davon mit f_i = f_j), Vergleich mit dem 6×6-Rang des DD-Systems aus `geo.h`: 0 Abweichungen. Für p = 3 und p = 5 ebenso (208 214 bzw. 327 977 Dreier).

**Lemma P (Paare).** Die Sekante durch y_i, y_j in K(u) geht durch P∞ ⇔ c_i(u) = c_j(u). Sie geht durch P_s ⇔ c_i/(m_i − s) = c_j/(m_j − s). Insbesondere ist ein Paar an (u = (1,0), P∞) genau f_i = f_j.

*Beweis.* Geraden durch [1:0:0] haben die Form βc + γz = 0, also c/z konstant. Geraden durch [s:0:1] haben α(m − s) + βc = 0 mit β ≠ 0 (sonst Gerade m = s durch V). □ R: 1 250 240 Fälle gegen Kollinearität in PG(2,49), 0 Abweichungen.

**Folgerung (Paarklassen).** Ist f_i = f_j = φ ∈ F_p*, so sind die ersten Zeilen beide (0, φ), also A_i − A_j singulär. Ist φ ∈ θF_p*, gilt dasselbe für B. Paarwerte liegen also in den p − 1 übrigen Klassen von F*/F_p*. Je Klasse gibt es p − 1 waagrechte Geraden (ohne ℓ₀), insgesamt (p − 1)² = 36 Paarwerte bei p = 7.

**Lemma L (lineare Struktur, Dots Punkt).** Sind die Steigungen und die f-Werte fest, dann ist jede Bedingung eine lineare Form ≠ 0 in den F_p-Koordinaten der g-Werte:
- Rang: Im(f_m ḡ_m) ≠ 0;
- A-Spreizung i, j: Mit δ₁ = Φ_i⁻¹(f_i) − Φ_j⁻¹(f_j) ≠ 0 und δ₂ = Φ_i⁻¹(g_i) − Φ_j⁻¹(g_j) gilt δ₁ ∧ δ₂ ≠ 0;
- B-Spreizung: ebenso mit f/θ, g/θ;
- DD(i, j, k): Im(Δg/Δf) ≠ 0 (Δf ≠ 0 ist dann Bogenbedingung an K(1,0)).

Gepaarte Elemente haben also eine festgelegte erste Zeile, und die zweiten Zeilen müssen außerhalb einer Hyperebenenschar von F_p^{2n} liegen. Für ein Paar (i, j) mit Wert φ und ein weiteres Element k verbietet DD genau die p Werte g_k ∈ G_ij(m_k) + (f_k − φ)F_p, wobei G_ij die Gerade durch (m_i, g_i), (m_j, g_j) ist.

### 2.2 Normierung mit beiden Originalachsen (Korrektur K2)

**Lemma N.** Für g, h ∈ GL₂(F_p) sei A′_m = gA_mh, D′ = h⁻¹D_mh (also B′ = gB_mh).
(a) D′ liegt wieder in der Klasse (Spur 0, D′² = μI), definiert also eine Steigung m′. Die Abbildung m ↦ m′ ist die Möbiuswirkung m′ = (dm + b)/(a + cm) für h = [[a, b], [c, d]].
(b) DD und beide partiellen Spreizbedingungen bleiben erhalten.
(c) Es gilt Φ_{m′}(xh) = κ_m Φ_m(x) mit κ_m = det h/(a + cm). Also c′_{m′}(u) = κ_m c_m(ug) für die neue Lage.

*Beweis.* (a) Konjugation erhält Spur und D² = μI. Der Spaltenvektor (−m, 1)ᵀ ist Eigenvektor von D_m zum Eigenwert 1/θ (Dots Identität), also ist h⁻¹(−m, 1)ᵀ Eigenvektor von D′, das gibt m′ und h(−m′, 1)ᵀ = κ_m(−m, 1)ᵀ mit κ_m = −cm′ + d = det h/(a + cm). (b) Das DD-System xD_i + y = uB_i geht über in (xh⁻¹)D_i + yh⁻¹ = (ug)B_i, bei Rechtsmultiplikation mit h⁻¹ und Ersetzung u ↦ ug. Spreizbedingungen: Differenzen werden mit invertierbaren Matrizen multipliziert. A und B werden nicht gemischt. (c) folgt aus (a). □

Damit:
- **u = (1, 0)**: g durchläuft GL₂ transitiv auf u ≠ 0.
- **P = P∞**: Für h mit a/c = −s ist κ_m ∝ 1/(m − s), also werden Paare an P_s nach Lemma P zu Paaren an P∞. Obere Dreiecksmatrizen (c = 0) haben κ = d konstant und erhalten Paare an P∞; untere Dreiecksmatrizen g erhalten u bis auf Skalar und multiplizieren f mit g₁₁.
- **m₀ = θ**: Die oberen Dreiecksmatrizen modulo Skalaren (Ordnung p(p − 1)) wirken auf den p² − p Steigungen regulär (R: jede Steigung genau einmal getroffen).
- **f₀, g₀**: g = [[a, 0], [c, d]] bildet (f, g) auf (af, cf + dg) ab. f₀ lässt sich auf einen Klassenvertreter k + θ (k ≠ 0) bringen, g₀ auf θf₀, denn F/F_p f₀ ist eindimensional.

Die Drehung (A, B) ↦ (AE, BE) aus Nr. 428 wird **nicht** benutzt. Die Achsenklassen 1 und θ bleiben in jeder Lage die A- und die B-Spreizbedingung (K2). R: 300 Zufallsauswahlen mit Paaren, je eine zufällige Wirkung (allgemein, dreieckig, nur rechts), DD-Status, Spreizstatus und Paarzahl an (u = (1,0), P∞) bleiben gleich (300/300).

## 3. Der vollständige Baum und seine Größe (R, G)

### 3.1 Algorithmus (`paare.cpp`, Modus `exact`)

Gesucht sind Mengen von Paaren. Ungepaarte Elemente können weggelassen werden: Eine Teilauswahl einer DD-Auswahl ist DD und erfüllt beide Spreizbedingungen. Für jede freie Steigung x und jeden Wert f hält das Programm die Bitmaske dom[x][f] der zulässigen g (Rang, A- und B-Spreizung gegen alle gewählten Elemente, DD gegen alle gewählten Paare von Elementen). Das Hinzufügen eines Elements aktualisiert alle Masken mit den Formen aus Lemma L.

Verzweigung: kleinste freie Steigung x. Entweder wird x gepaart (Wahl von f, g_x, dann Partner y und g_y aus den aktualisierten Masken), oder x bleibt frei. An der Wurzel gilt die Normierung aus 2.2 (x = θ gepaart, f₀ ∈ {k+θ}, g₀ = θf₀). Schranke: Zahl der Werte f, für die noch mindestens zwei freie Steigungen eine nichtleere Maske haben, höchstens die halbe Zahl der Steigungen mit nichtleerer Maske. Jede Paarmenge wird genau einmal erzeugt.

R: Die Masken stimmen an 444 480 Zufallskandidaten (p = 7) mit der direkten Prüfung überein (0 Abweichungen), ebenso bei p = 3 und p = 5.

### 3.2 Größe (G)

Knuth-Schätzer auf genau diesem Baum (Zwischenknoten (f, g_x) mitgezählt), je 10⁵ Proben (`ref/knuth.txt`):

| p | Ziel | Mittel | Median | 90 %-Quantil | erreichte Paarzahl auf dem Zufallspfad (Anteil) |
|---|---:|---:|---:|---:|---|
| 7 | 11 | 2,3·10¹⁵ | 8,8·10¹³ | 5,4·10¹⁴ | 1–4, einmal 5 |
| 7 | 6 | 4,7·10¹⁵ | 8,7·10¹³ | 7,3·10¹⁴ | 1–4, 109-mal 5 |
| 5 | 5 | 1,9·10⁹ | 2,2·10⁷ | 9,9·10⁷ | 1–3, einmal 4 |

Für Ziel 6 und Ziel 11 ist der Baum praktisch gleich: Die Schranke schneidet erst, wenn die Masken fast leer sind (ab etwa 4–5 Paaren). Gemessener Durchsatz bei p = 7: 1–3·10⁴ Knoten/s auf einem Kern. Das ergibt 10⁹ bis 10¹¹ s. Zur Probe bei p = 5: Der tatsächliche Lauf brauchte 5·10⁷ Knoten bis zum Treffer und 4·5,2·10⁷ Knoten für den vollständigen Baum zu Ziel 6, im Bereich zwischen Median und 90 %-Quantil der Schätzung.

Dieselbe Größenordnung ergibt ein einfaches Zufallsmodell (H, grob): Ein Dreier verletzt DD mit Wahrscheinlichkeit 385/2401 ≈ 0,16, ein Paar die A- oder B-Spreizung je mit ≈ 0,16. Die Zahl der zulässigen Paarmengen mit 4 bis 5 Paaren liegt dann bei e⁴⁵ bis e⁵⁰ vor Symmetrie (Gruppe ≈ 10⁴). Echte Auswahlen sind stärker strukturiert als das Modell; die Schätzung sagt nur, dass ohne neuen Gedanken kein vollständiger Lauf möglich ist.

**Folgerung.** 11 Paare lassen sich bei p = 7 nicht durch vollständige Suche ausschließen; derselbe Baum wäre schon für 8 Paare nötig. Auch die Verschärfung auf alle 8 u-Klassen hilft hier nicht: Sie wirkt erst an Knoten, die der Baum ohnehin nicht erreicht.

## 4. Kalibrierung bei p = 3 und p = 5 (R, Z)

Bei p = 5 ist die Frage ebenfalls sinnvoll: Für h = 0 gilt Satz R über die Paritätsfassung für jedes ungerade p, Lemma D braucht |K| = 21 ≥ 2t + 2 = 14, und BB liefert ⌈(25 − 15 − 1)/2⌉ = 5 Paare. Hätte keine Auswahl 5 Paare, wäre dd bei p = 5 ohne Katalog ausgeschlossen.

- **p = 3** (`exact 3 0`, vollständig, 60 Knoten): höchstens **2** Paare an einem (u, P).
- **p = 5, Ziel 5** (`exact 5 5`): **erreicht** nach 49 874 430 Knoten. Zeuge mit 10 Elementen, direkt geprüft. Er hat an u = (1,0) und u = (1,1) je 5 Paare durch einen Punkt von b₀. Er ist inklusionsmaximal (4800 Kandidaten, keiner zulässig).
- **p = 5, Ziel 6** (`exact 5 6`): **nicht erreichbar**, vollständiger Baum mit 207 128 940 Knoten (alle vier Wurzelklassen). Das Maximum bei p = 5 ist also **genau 5**.

Bei p = 5 ist die BB-Forderung also mit 10 von 20 Steigungen erfüllbar. Ein Widerspruch zu |M| = 20 muss dort aus der Größe kommen, nicht aus der Paarzahl.

## 5. Zeugen bei p = 7 (Z, S, R)

`ref/zeugen_paare.txt`, `ref/sym.txt`, `ref/ziel.txt`, `ref/heur.txt`, `ref/symlns.txt`. Die Zeugen stehen in [`zeugen_paare_p7.txt`](../../scripts/fernziel/staerke5_vermutung_b_p7/zeugen_paare_p7.txt).

| Weg | Paare an u = (1,0), bester Punkt von b₀ | \|M\| | min über u von max über s | Belegart |
|---|---:|---:|---:|---|
| Hall12 aus Nr. 421 (zum Vergleich) | 5 (an P∞) | 12 | 4 | R |
| regulär12 aus Nr. 421 | 2 | 12 | 2 | R |
| Royle 885 z10, z12 | 3 | 10, 12 | 1 | R |
| übrige 9 Originalzeugen (Größe 14–15, büschelfrei) | 0 | 14–15 | 0 | R |
| Nachbarschaftssuche auf Paarmengen (`heur`, 30 000 Runden im Vorlauf, 5000 im Standardlauf) | 5 | 10 | – | S |
| Baum mit Zufallsreihenfolge und Neustarts (`ziel`) | 6 | 12 | 2 | Z |
| invariant unter Ordnung 6 (`sym 7 6`, alle zulässigen Varianten vollständig) | **6 = Maximum** in diesem Teilraum | 12 | 1 | R, Z |
| invariant unter Ordnung 3 (5 von 6 Varianten ohne zulässige Bahn, R; die sechste mit 3 Läufen à 2·10⁶ Knoten, S) | 6 | 12 | 2 | R, S |
| invariant unter einer Involution (`sym 7 2`; 24 Läufe der Vorfassung und 13 der Endfassung, je 2–3·10⁶ Knoten) | **7** (einmal), sonst 6 | 14 | **5** | Z, S |

**Gruppen.** Die Untergruppen von Stab(u, P∞) aus Links- und Rechtsmultiplikationen, die jede Bahn auf verschiedene Steigungen legen und f nur mit einer Konstanten multiplizieren, sind bis auf Konjugation zyklisch (eine Translation m ↦ m + b läge im Kern jedes Charakters nach F_p*, ihre p Bilder hätten dasselbe f): h = diag(1, β), g = diag(β^k, β^j) mit β der Ordnung 6, 3 oder 2 (H). f wird mit β^{k+1} multipliziert. Der Kern dieses Charakters muss höchstens Ordnung 2 haben, sonst liegen drei Punkte auf einer waagrechten Geraden. Bei Kern der Ordnung 2 ist jede Bahn eine Vereinigung von Paaren (Ordnung 6, k ∈ {1, 3}: drei Paare je Bahn; Ordnung 2, k = 1: ein Paar je Bahn, Involution m ↦ −m). Bei trivialem Kern entstehen Paare nur zwischen Bahnen.

**Der 7-Paar-Zeuge** (14 Elemente, 7 Bahnen der Involution) hat an u = (1,0) 7 Paare durch P∞, an drei weiteren u-Klassen 7 Paare durch einen b₀-Punkt und an den übrigen vier je 5. Die Verschärfung „für alle 8 u gleichzeitig“ erfüllt er also mit 5. Die Paarwerte liegen in vier der sechs zulässigen Klassen (3, 2, 1, 1 Paare). Die Nachbarschaftssuche (`symlns`, bis zu 5 Bahnen entfernen und exakt mit 10⁶ Knoten vervollständigen, 200 Runden) findet von ihm aus nur wieder 7.

**Klassen.** Die Vermutung „höchstens ein Paar je Klasse und Punkt“ ist falsch: Der Ordnung-6-Zeuge hat alle 6 Paare in **einer** Klasse (f = s(1+θ), s ∈ F_7*), also alle 6 waagrechten Geraden einer Teilebene Π_λ durch P∞.

**Erweiterbarkeit (R).** Alle drei p = 7-Zeugen sind inklusionsmaximal: Kein Element mit freier Steigung und invertierbarem A ist mit ihnen DD-verträglich (56 448 bzw. 60 480 Kandidaten direkt geprüft, 0 zulässig). Sie sind also keine Teile großer Auswahlen. Die größten bekannten DD-Auswahlen (14–18, Nr. 421 und Nr. 428 §6) haben dagegen keine Paare.

## 6. Die Hürde und Frage 4

**Was fehlt.** Gebraucht wird eine Aussage, die Paarzahl und Größe koppelt. Die reine Paarfrage ist zu schwach: Paare entstehen in kleinen, inklusionsmaximalen Auswahlen, und ihre Zahl wächst mit der Suchtiefe (5, 6, 7). Ob 11 erreichbar ist, bleibt offen. Für einen Ausschluss müsste man mindestens 10¹⁴ Knoten oder einen neuen Gedanken haben.

**Mögliche Kopplung (V).** In einer Auswahl der Größe p² − p − h ist jede Steigung bis auf h belegt. Die BB-Paare sitzen also in einer fast vollen Auswahl. Ein vollständiger Test „11 Paare **und** Erweiterbarkeit auf 40“ ist dasselbe Problem wie der Einzelnachbartest ohne Katalog. Die Daten (Nr. 8) zeigen, dass schon 7 Paare das Weiterwachsen blockieren. Eine mögliche Form:

> **Vermutung PG.** Für p ≥ 7 hat eine DD-Auswahl mit beiden Spreizbedingungen und k Sekantenpaaren durch einen Punkt von b₀ höchstens F(p, k) Elemente, mit F(p, k) < p² − p − 2 für k ≥ ⌈(p² − 3p − 7)/2⌉.

PG wäre ebenso stark wie B und ist bislang nur durch die Maximalität der Zeugen gestützt.

**Frage 4 (allgemeines p).** Nr. 1–3 (Normierung mit beiden Achsen, Koordinaten, Dreierform, lineare Struktur) gelten wörtlich für jedes ungerade p. Das Matchingargument selbst trägt nicht als reiner Paarsatz: Schon bei p = 5 ist die BB-Schwelle mit einer halb so großen Auswahl erfüllbar. Eine p-freie Fassung bräuchte eine Paarschranke der Form „höchstens c·p Paare durch einen b₀-Punkt“. Die Daten widersprechen ihr nicht (Maximum 2 bei p = 3, genau 5 bei p = 5, mindestens 7 bei p = 7), aber sie ist nicht gezeigt. Ohne Kopplung an die Größe reicht sie bei p = 5 nicht, dort fallen Maximum und Schwelle zusammen.

**Wo ein Beweis ansetzen könnte (V).** (1) Nach Lemma L ist bei festen ersten Zeilen das Restproblem eine Frage über Hyperebenenvermeidung in F_p^{2n}. Ein algebraisches Kriterium (kombinatorischer Nullstellensatz für das Produkt der linearen Formen) könnte zeigen, dass bei vielen Paaren die zweiten Zeilen nicht mehr wählbar sind. (2) Die Zeugen mit vielen Paaren sind invariant unter Untergruppen von Stab(u, P∞). Eine Klassifikation der Paarstrukturen über diese Gruppe könnte die Suche auf wenige Bahnen reduzieren.

## 7. Reproduktion und Gates

- `sh scripts/fernziel/staerke5_vermutung_b_p7/run_all.sh` prüft `SHA256SUMS`, übersetzt `paare.cpp` (nur C++17-Standardbibliothek, eigener Code) und vergleicht neun Ausgaben mit `ref/` (ohne Zeiten). Standardlauf etwa 15 min auf einem Kern. `FULL=1` rechnet zusätzlich die beiden exakten Läufe bei p = 5 (zusammen etwa 2,5 h; `ref/exakt_p5.txt`, `ref/exakt_p5_ziel6.txt`).
- Zufallsgenerator: eigener xorshift mit festen Seeds, plattformunabhängig.
- Eingabedaten: `../staerke5_baer_bruecke/zeugen.txt` (unverändert, Hash dort), `zeugen_paare_p7.txt`, `zeugen_paare_p5.txt` (hier gefunden).
- Der 7-Paar-Zeuge stammt aus einer Vorfassung der Involutionssuche (Seed 107, Reihenfolge der Bahnen fest). Der Standardlauf prüft ihn direkt (`eval`, `ext`) und reproduziert von ihm aus die Nachbarschaftssuche.
- Verbrauch: etwa 7 CPU-Stunden auf zwei Kernen, keine Fremdmodell-Anfragen.
- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK; `git diff origin/main -- verifiers/`: leer.
- RUN_LOG, THEOREMS, STATUS nicht angefasst (Auftrag).

## 8. Selbstkritik

- Lemma DD stützt sich auf die Bogenübersetzung aus Nr. 427 (L). Die 6×6-Proben sind Stichproben, kein Beweis der Übersetzung.
- Der Knuth-Schätzer hat bei solchen Bäumen eine schwere rechte Flanke; Mittel und Median liegen eine Größenordnung auseinander. Die Aussage „außer Reichweite“ hängt daran nicht: Schon der Median übersteigt das Budget um den Faktor 10⁵.
- Die Suchen in §5 sind nicht vollständig, außer im Ordnung-6-Teilraum. Dass 7 das Maximum bei p = 7 ist, folgt aus nichts. Die Steigerung von 5 auf 7 kam allein durch bessere Suche.
- Die Schranke im exakten Baum ist schwach. Eine bessere Schranke (zulässige Paare je Wert f vorausberechnen) würde den Baum verkleinern, aber nach der Schätzung nicht um sechs Größenordnungen.
