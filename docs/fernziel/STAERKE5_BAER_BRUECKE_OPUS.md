Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 – Baer-Brücke für den Hall-Einzelnachbartest: das Büschel durch b₀

28.12.2026 · Opus (Anthropic) · Branch `claude/staerke5-baer-bruecke-opus` (Basis `main`). Auftrag: [Gegenlese Nachbarstruktur](GEGENLESE_NACHBAR_STRUKTUR_OPUS.md), Teil 2 Punkt 2. Eingänge: THEOREMS Nr. 413 (Satz G), Nr. 416, Nr. 421, Nr. 427 (Zwei-Baer-Bogenlemma), Ball–Lavrauw Satz 39 in der Fassung von [`STAERKE5_HALL_HH_OPUS.md`](STAERKE5_HALL_HH_OPUS.md) §2. Skripte: [`scripts/fernziel/staerke5_baer_bruecke/`](../../scripts/fernziel/staerke5_baer_bruecke/). `RUN_LOG`, `THEOREMS`, `STATUS` sind auftragsgemäß unverändert.

Belegarten: **H** = von Hand hergeleitet, **R** = mit eigenem Programm vollständig nachgerechnet, **Z** = Zeuge (explizite Auswahl, per 6×6-Rang aller Dreier geprüft), **S** = Heuristik (lokale Suche, keine Vollständigkeit), **L** = Literatur/Eingang übernommen, hier nicht neu geprüft, **V** = Vermutung.

---

## Ergebnis zuerst

**Die Brücke ist nicht bewiesen.** Ich habe sie aber auf eine einzige, scharf formulierte Lücke zurückgeführt (Vermutung B). Die Daten zeigen bei p = 7 deutlich in ihre Richtung, reichen aber nur bis |M| = 18, weit unter der Schwelle 40.

| Nr. | Ergebnis | Belegart | Geltungsbereich |
|---|---|---|---|
| 1 | **Die richtige Baer-Teilgerade ist b₀ = (Π₀ ∩ Π₁) ∖ {V}**, die F_p-Punkte der stets äußeren Geraden ℓ₀: c = 0. Die äußeren Geraden selbst tragen die Brücke nicht: Bei h ≥ 1 sind sie nie ein Büschel. Bei h = 0 und voller Spreizung bilden sie genau dann für jedes u ein Büschel, wenn die ausgelassenen Komponenten mit X, Y einen Regulus bilden; das Zentrum liegt dann auf b₀. | H; R an 13 echten Zeugen (Frage 1) | p ungerade |
| 2 | **Büschellemma S:** Die p+1 Baer-Teilebenen Π_λ = diag(1,λ,1)Π₀ (λ ∈ F*/F_p*) schneiden sich paarweise in b₀ ∪ {V}; Π₁ ist eine davon. Jede Gerade L_m(u) trifft jede λΠ₀ in genau einem Punkt, mit Spur u·A_m(α′I + β′N D_m), wobei 1/λ = α′+β′θ. | H; R (alle 13 Zeugen, alle u, alle 8 λ) | p ungerade |
| 3 | **Drehung:** (A_m, B_m) ↦ (A_m E_m, B_m E_m) mit E_m = α′I + β′N D_m erhält DD (sie bildet K(u) kollinear ab) und bildet Π_λ auf Π₀ ab. Der Seitenwechsel (A,B,D) ↦ (B, μA, D) aus Nr. 421 ist ein Spezialfall. Die Drehgruppe ist zyklisch der Ordnung p+1. | H; R (13 Zeugen × 8 Drehungen) | p ungerade |
| 4 | **Freiheitskriterium (Satz F):** b₀ liegt in K(u) auf keiner Sekante ⇔ keine der p+1 Teilebenen Π_λ hat eine Sekante ⇔ für alle i ≠ k sind uΔA_{ik} und uΔB_{ik} linear unabhängig. Für alle u zugleich: ⇔ kein ΔA_{ik}⁻¹ΔB_{ik} hat einen Eigenwert in F_p („büschelfrei“). | H; R (die drei Kriterien stimmen an allen 816 geprüften Scheiben überein) | p ungerade |
| 5 | **Reduktion (Satz R):** Ist b₀ für **ein** u frei, dann gilt \|M\| ≤ p²−p−3. Damit wären dd, dh und hh für p ≥ 7 ausgeschlossen. Für h = 0 (dd) gibt es einen elementaren Paritätsbeweis ohne Satz G. | H auf Satz G (L) | p ≥ 7; h = 0 jedes ungerade p |
| 6 | **Lemma D (Dichotomie, aus Ball–Lavrauw 39):** Bei \|K\| ≥ 2t+2 liegt jeder Punkt außerhalb von K auf höchstens 2t Tangenten oder auf gar keiner Sekante. | H auf BL39 (L); R als Probe | q ungerade |
| 7 | **Teilsatz BB:** Für eine hypothetische DD-Auswahl mit \|M\| = p²−p−h, h ≤ 2, p ≥ 7 gilt: Zu **jedem** u gibt es einen Punkt von b₀ mit mindestens ⌈(p²−3p−1−3h)/2⌉ Sekanten. Insbesondere hat M mindestens so viele Büschelpaare (Paare, bei denen ΔA⁻¹ΔB einen F_p-Eigenwert hat). | H | p ≥ 7, h ≤ 2 |
| 8 | **Daten: Große DD-Auswahlen sind büschelfrei.** Alle neun Zeugen der Größe 14–15 aus Nr. 421 sind für jedes u büschelfrei. Ihre einzige sekantenfreie Baer-Teilgerade ist b₀. Die Zeugen der Größe 10–12 (regulär, Hall, Royle 885) sind es nicht. | R, Z | p = 7 |
| 9 | **Eigene Suche (zwei Becken):** Ab Größe 13 (mit Spreizung; bei André {1,3} und Dickson schon ab 12) bzw. 15 (freies A) sind alle gefundenen maximalen DD-Zustände büschelfrei. Auswahlen mit Büschelpaar erreichen höchstens 12 (mit Spreizung) bzw. 14 (freies A). Erzwingt man die Büschelbedingung, findet die Suche bei André {1,2} die Größe 15, ohne Zwang nur 11 (Nr. 421 fand dort ohne Zwang 14). Bei regulär und Hall bleibt das büschelfreie Becken klein (8 bzw. 10). | S, Z | p = 7, gerechnete Markierungen |
| 10 | **Vermutung B (die genaue Hürde):** Jede DD-Auswahl mit \|M\| ≥ p²−p−2 ist an mindestens einem u büschelfrei. Stärkere Form B⁺, gestützt durch Nr. 8–9: Eine DD-Auswahl mit Büschelpaar hat höchstens f(p) Elemente, f(7) ≈ 12–14. | V | – |
| 11 | **Frage 3:** Nr. 1–7 gelten für alle p ≥ 7. Der Einzelnachbartest Nr. 416 ist damit **nicht** ohne Katalog erledigt; es fehlt genau Vermutung B. | – | – |

**Kern.** Π₀ und Π₁ sind nicht zwei getrennte Gitter. Sie gehören zu einem Büschel von p+1 Baer-Teilebenen mit gemeinsamer Teilgerade b₀. Über die lineare Familie c_m(u) sieht jede Gerade L_m(u) jede Teilebene des Büschels in genau einem Punkt, und eine Drehung der Auswahl führt jede Teilebene in Π₀ über (Nr. 2–3). Damit wird „b₀ ist sekantenfrei“ zu einer reinen Paarbedingung an die Matrizen (Nr. 4). Gilt sie für ein u, so schließt Satz G alle drei Typen aus (Nr. 5). Eine hypothetische Auswahl am Rand müsste also an **jedem** u viele Büschelpaare haben (Nr. 7). Die echten großen Auswahlen haben dagegen gar keine (Nr. 8–9). Offen bleibt der Satz, der diesen Widerspruch über die ganze Spanne bis p²−p−2 erzwingt.

---

## 1. Bezeichnungen (aus Nr. 427)

q = p², F = F_p(θ), θ² = N Nichtquadrat, μ = 1/N; im Code p = 7, N = 3. Eine DD-Auswahl ist eine Menge von Tripeln (D_m, A_m, B_m = A_m D_m), m ∈ M ⊂ F ∖ F_p. Dabei ist D_m durch m festgelegt (Dot §1.1), und {A_m}, {B_m} sind partielle Spreizsätze (paarweise invertierbare Differenzen, alle invertierbar). DD gilt für alle Dreier. h = p²−p−|M|.

Für u ∈ F_p² ∖ 0 ist K(u) = {y_m = [m : c_m(u) : 1]} ∪ {V = [0:1:0]} in der dualen Ebene, mit c_m(u) = Φ_m(uA_m). Dabei ist Φ_m: F_p² → F, (X,Y) ↦ Y − mX, eine F_p-lineare Bijektion (m ∉ F_p).

Dots Identität (Nr. 427 §1.1) lautet Φ_m(x) = θ·Φ_m(x D_m) für **alle** x ∈ F_p². Das ist eine Polynomidentität in X, Y, und L_m(u) geht durch θ·uB_m. Es gilt |K| = q−p+1−h und t := q+2−|K| = p+1+h (Tangenten je Punkt).

Π₀ = PG(2,p), Π₁ = diag(1,θ,1)Π₀. ℓ₀ ist die Gerade c = 0, b₀ = {[s:0:1] : s ∈ F_p} ∪ {[1:0:0]} ihre Baer-Teilgerade, P_s bezeichnet den Punkt [s:0:1] (P_∞ = [1:0:0]).

ℓ₀ ist für jedes u eine äußere Gerade: c_m(u) ≠ 0, weil uA_m ≠ 0, und V ∉ ℓ₀.

## 2. Büschellemma S und Drehung (H, R)

**Lemma S.** (a) Φ_m(x·(α′I + β′N D_m)) = (α′+β′θ)·Φ_m(x) für alle x ∈ F_p², α′, β′ ∈ F_p.

(b) Für λ ∈ F* sei Π_λ = diag(1,λ,1)Π₀. Π_λ hängt nur von λ modulo F_p* ab, also gibt es p+1 solche Teilebenen, und Π_θ = Π₁. Je zwei verschiedene schneiden sich in b₀ ∪ {V}. Jede Gerade durch einen Punkt von b₀ ist Gerade mindestens einer Π_λ; die Geraden ℓ₀ und P_sV gehören zu allen.

(c) Jeder Punkt y_m liegt auf genau einer Geraden von Π_λ, die nicht durch V geht. Ihre Spur (das (X,Y) ∈ F_p² mit c_m/λ = Y − mX) ist u·A_m E_m, mit E_m = α′I + β′N D_m und 1/λ = α′+β′θ.

(d) Π_λ hat genau dann keine K(u)-Sekante, wenn m ↦ u·A_m E_m injektiv ist.

*Beweis.* (a) Setze in Φ_m(x) = θΦ_m(xD_m) für x den Vektor xND_m ein. Wegen D_m² = μI und Nμ = 1 folgt Φ_m(xND_m) = θΦ_m(x). Der Rest folgt aus der F_p-Linearität.

(b) Ein Punkt in Π₀ ∩ Π_λ hat c ∈ F_p·k ∩ λF_p·k, also c = 0 (das ergibt b₀) oder m = z = 0 (das ergibt V). Eine Gerade durch P_s hat die Koordinaten [a : b : −as]; für a ≠ 0, b ≠ 0 ist sie die Π_λ-Gerade [1 : β/λ : −s] mit λ = β/b. Die Grenzfälle sind ℓ₀ und P_sV.

(c) c_m/λ = (α′+β′θ)Φ_m(uA_m) = Φ_m(uA_mE_m) nach (a). Weil Φ_m bijektiv ist, ist das die eindeutige Spur.

(d) folgt wie (ZB) in Nr. 427: Zwei K-Punkte liegen genau dann auf derselben Π_λ-Geraden, wenn ihre Spuren gleich sind. Die Geraden von Π_λ durch V enthalten nur V, weil m ∉ F_p. □

**Drehung.** Wegen A_mE_m = α′A_m + β′N B_m und E_mD_m = D_mE_m bildet (A, B) ↦ (AE, BE) die Familie auf c′_m(u) = c_m(u)/λ ab, also K′(u) = diag(1, 1/λ, 1)·K(u). Das ist eine Kollineation. Bögen bleiben Bögen, und DD ist nach Nr. 427 (Übersetzung, dort an 3000 Dreiern nachgerechnet) gleichwertig zu „K(u) ist für jedes u ein Bogen“. Also bleibt DD erhalten.

Für α′ = 0, β′ = 1 ergibt sich A′ = NB und B′ = NBD = NAD² = A. Das ist der Seitenwechsel von Nr. 421 bis auf den Skalar N. Die Drehungen bilden die zyklische Gruppe F*/F_p* der Ordnung p+1.

Die Paarbedingung „A′ partieller Spreizsatz“ bleibt dabei **nicht** erhalten. Sie ist genau die Bedingung (d) für Π_λ.

R (`zeugen.cpp`): Die Spurformel (c) stimmt an allen 13 Zeugen für alle 8 u-Klassen und alle 8 λ. DD (6×6-Rang aller Dreier) bleibt unter allen 8 Drehungen erhalten, 104/104.

## 3. Freiheitskriterium (Satz F, H, R)

**Satz F.** Für u ≠ 0 sind gleichwertig:
1. kein Punkt von b₀ liegt auf einer K(u)-Sekante;
2. keine der p+1 Teilebenen Π_λ hat eine K(u)-Sekante;
3. für alle i ≠ k ∈ M sind uΔA_{ik} und uΔB_{ik} linear unabhängig (ΔA_{ik} = A_i − A_k, ebenso ΔB).

*Beweis.* (1)⇔(2): Eine Sekante durch P ∈ b₀ ist weder PV (nur V) noch ℓ₀ (äußere Gerade), nach Lemma S(b) also eine Π_λ-Gerade. Umgekehrt trifft jede Π_λ-Gerade, die nicht durch V geht und nicht ℓ₀ ist, ℓ₀ in einem Punkt von ℓ₀ ∩ Π_λ = b₀.

(2)⇔(3): Nach S(c, d) hat Π_λ genau dann eine Sekante, wenn es i ≠ k mit u(α′ΔA + β′NΔB) = 0 gibt. Das Paar (α′, β′N) durchläuft dabei bis auf Skalar alle Richtungen von F_p², und ΔA, ΔB sind invertierbar. □

**Folgerung (alle u).** b₀ ist genau dann für jedes u frei, wenn für kein Paar det(ΔB − λΔA) = 0 mit λ ∈ F_p gilt. Das heißt: Kein ΔA⁻¹ΔB hat einen Eigenwert in F_p, gleichwertig ist jede gedrehte A-Menge ein partieller Spreizsatz. Ich nenne ein Paar mit F_p-Eigenwert ein **Büschelpaar** und die Auswahl ohne solche Paare **büschelfrei**.

Ein Büschelpaar stört höchstens zwei projektive u, nämlich je Wurzel λ den Kern. Nur wenn ΔB ∈ F_p·ΔA, stört es alle p+1.

R: An allen 816 geprüften Scheiben (91 echte Auswahlen und Teilauswahlen, 11 konstruierte Zeugen, je 8 u-Klassen) stimmen die drei Kriterien je Scheibe überein: „alle 8 Punkte von b₀ frei“ (direkte Sekantenzählung in PG(2,49)), „keine der 8 Teilebenen des Büschels hat eine Sekante“ und das Paarkriterium.

## 4. Reduktion auf Satz G (Satz R, H + L)

**Satz R.** Sei p ≥ 7 und M eine DD-Auswahl mit |M| ≥ p²−p−2. Dann ist b₀ für **kein** u frei. Ist umgekehrt b₀ für ein u frei, so gilt |M| ≤ p²−p−3.

*Beweis.* b₀ ist eine Baer-Teilgerade von ℓ₀. Ist sie in K(u) frei, gibt Satz G (Nr. 413, L) |K| ≤ q−p−2, also |M| ≤ q−p−3. □

Damit würde **ein einziges** büschelfreies u die Typen dd (h = 0), dh (h = 1) und hh (h = 2) bei p ≥ 7 ausschließen. Satz G braucht nur die Teilgerade, nicht die Familie über u.

**h = 0 ohne Satz G (Parität, H).** Sei h = 0 und b₀ in K(u) frei. Dann gilt |K| = q−p+1 (ungerade) und t = p+1.

- ℓ₀ ist äußere Gerade, also trifft jede der |K|·t Tangenten ℓ₀ in genau einem Punkt: Σ_{P∈ℓ₀} τ(P) = (p+1)|K|.
- Die p+1 freien Punkte von b₀ tragen je |K| Tangenten, das ist schon die ganze Summe. Also gilt τ(P) = 0 auf ℓ₀ ∖ b₀.
- Für P ∉ K gilt aber |K| = τ(P) + 2σ(P). Also ist τ(P) ungerade, insbesondere ≥ 1. Widerspruch, denn ℓ₀ ∖ b₀ ≠ ∅. □

Für h = 1, 2 greift die Parität nicht; dort trägt Satz G.

## 5. Lemma D und Teilsatz BB (H)

**Lemma D (Dichotomie).** Sei K ein Bogen in PG(2,q), q ungerade, |K| = q+2−t ≥ 2t+2, und P ∉ K. Dann ist τ(P) ≤ 2t, oder P liegt auf keiner Sekante.

*Beweis.* Nach Ball–Lavrauw Satz 39 (Fassung BL in STAERKE5_HALL_HH_OPUS §2, L) gibt es eine Form φ vom Grad 2t mit φ(X×y) = c_y f_y(X)², c_y ≠ 0.

- Jede Tangente Z an y ∈ K ist Nullstelle von φ: Für X ∈ Z ∖ {y} ist Z = X×y und f_y(X) = 0.
- Eingeschränkt auf das Büschel von P ist φ eine binäre Form vom Grad 2t oder identisch null. Sie verschwindet an allen τ(P) Tangenten durch P.
- Ist τ(P) > 2t, verschwindet sie also identisch. Für y ∈ K folgt φ(P×y) = c_y f_y(P)² = 0. Dann liegt P auf einer Tangente in y, und das ist die Gerade Py. Also ist jede Gerade Py eine Tangente. □

Lemma D ist die Büschelfassung von Lemma A aus Nr. 413. R (`dichotomie.cpp`) prüft es nur an Kegelschnitten mit 1–15 entfernten Punkten in PG(2,49), je 4 Ziehungen: 0 Verletzungen, dazu Parität und Summenprobe. Das ist eine Plausibilitätsprobe, kein Test am kritischen Fall.

**Teilsatz BB.** Sei p ≥ 7, h ≤ 2 und M eine DD-Auswahl mit |M| = p²−p−h. Dann gibt es für jedes u ≠ 0 ein s ∈ F_p ∪ {∞}, sodass mindestens ⌈(p²−3p−1−3h)/2⌉ Sekanten von K(u) durch P_s gehen. Jede davon ist ein Büschelpaar an diesem u (Satz F). Insbesondere hat M mindestens ⌈(p²−3p−1−3h)/2⌉ Büschelpaare; bei p = 7 sind das 14, 12 bzw. 11 für h = 0, 1, 2.

*Beweis.* Nach Satz R ist b₀ nicht frei, also gibt es ein P_s, das kein freier Punkt ist. Es gilt |K| ≥ 2t+2 ⇔ p²−3p−3−3h ≥ 0, was für p ≥ 7 und h ≤ 2 zutrifft. Lemma D gibt τ(P_s) ≤ 2t.

Durch P_s gehen die Tangente P_sV, die äußere Gerade ℓ₀ und Geraden, die die |M| übrigen Punkte je einfach oder doppelt treffen. Also hat P_s höchstens 2t−1 Einfachgeraden und mindestens (|M| − 2t + 1)/2 Doppelgeraden. Eingesetzt ergibt das (p²−3p−1−3h)/2. □

Die Zählung über alle u ergibt keinen Widerspruch. Gebraucht werden mindestens (p+1)·⌈(p²−3p−1−3h)/2⌉ Paar-u-Inzidenzen, verfügbar sind bis zu 2·C(|M|,2) ≈ p⁴. Lemma D macht aus einem einzigen Büschelpaar an u sofort rund p²/2 Büschelpaare an demselben u. Eine Größenschranke folgt daraus aber nicht.

## 6. Daten

### 6.1 Frage 1: die äußeren Π-Geraden (R)

`zeugen.cpp`, 13 echte DD-Auswahlen (`zeugen.txt`, DD selbst geprüft) und je 6 zufällige Teilauswahlen (−2, −4), alle 8 u-Klassen, Π₀ und Π₁. Die Zahl der äußeren Geraden ist 57 − (|M|+8), also 34–39. Bei echten Zeugen ist h = 27–32, weit weg vom Rand h ≤ 2.

| Befund | Wert |
|---|---|
| höchste Zahl äußerer Geraden durch einen Punkt ≠ V | an jeder Scheibe 7 = p (volles Büschel ohne die V-Gerade) |
| Zahl solcher vollen Büschelpunkte je Scheibe | 1 bis 13, ohne erkennbare Regel |
| ℓ₀ (c = 0) | an jeder Scheibe äußer in Π₀ und Π₁ (auch hergeleitet, §1) |

Bei so vielen äußeren Geraden sind volle Büschel zu erwarten. Die Daten sagen über die Lage am Rand also nichts.

Hergeleitet (H): Die äußeren Π₀-Geraden entsprechen W(u) = F_p² ∖ {uA_m}, mit p+h Punkten einschließlich 0. Ein Büschel ohne die V-Gerade hat p Geraden, also ist für h ≥ 1 keine Büschellage möglich.

Für h = 0 im Modell der vollen Spreizung (𝒜 ∪ {0} Spreizsatz, 𝒜′ = die p−1 ausgelassenen Matrizen) gilt W(u) = {0} ∪ u𝒜′. Das ist genau dann für jedes u kollinear, wenn A⁻¹A′ für A, A′ ∈ 𝒜′ jeden Vektor als Eigenvektor hat, also skalar ist. Dann ist 𝒜′ = F_p*·A₀, und die ausgelassenen Komponenten bilden mit X, Y den Regulus {y = xλA₀}. Das Büschelzentrum ist dann der b₀-Punkt mit der Steigung von uA₀.

Die Vermutung der Gegenlese („Büschel oder duale Baer-Teilgerade“) zeigt also auf b₀. Ein Büschel äußerer Geraden macht aber noch keinen Punkt von b₀ frei. Das richtige Kriterium ist Satz F.

### 6.2 Die echten Zeugen und das Büschel (R, Z)

`ref/zeugen.txt`. Z(i,k) bezeichnet die Zahl der u-Klassen mit uΔA ∥ uΔB.

| Zeuge (Quelle) | \|M\| | Paare mit Z > 0 | b₀ frei (u-Klassen) | sekantenfreie Baer-Teilgeraden je u | gedrehtes A partieller Spreizsatz |
|---|---:|---:|---:|---|---:|
| Dickson, außerg. FK, André {1,2}, {1,2,3}, {1,3,4}, sr3, sr4 (Nr. 421) | 14 | 0 | 8/8 | genau 1 (= b₀) | 8/8 |
| André {1,3}, {3,4} (Nr. 421) | 15 | 0 | 8/8 | genau 1 (= b₀) | 8/8 |
| Hall (Nr. 421) | 12 | 29 von 66 (6 davon mit ΔB ∈ F_pΔA) | 0/8 | 0 (7 u), 1 (1 u) | 2/8 |
| regulär, exakter Teillauf (Nr. 421) | 12 | 42 von 66 | 0/8 | 0 | 2/8 |
| Royle 885 z10, z12 (Gegenlese) | 10, 12 | 26 von 45, 35 von 66 | 0/8 | bis 17 bzw. 0 | 2/8 |

Bei den Zeugen ab 14 ist b₀ an jedem u die **einzige** sekantenfreie Baer-Teilgerade unter allen 857 850 Teilgeraden von PG(2,49). An den Teilauswahlen der Größe 13 von André {1,3} gilt das ebenfalls; bei Größe 11 gibt es 1–4.

Die Bögen sind klein: |K| = 16, t = 35, weit unter der BL39-Schwelle. Satz G greift dort nicht, er verlangt |K| > q−p−2 = 40.

### 6.3 Eigene Suche: zwei Becken (S, Z)

`ddsuche.cpp`, Tabu-Suche wie `untergrenze.c` aus Nr. 421 (Kandidaten über DD-A-Bitmasken), eigene Umsetzung. Jeder beste Zeuge ist per 6×6-Rang geprüft. Gezählt werden alle **maximalen Zustände** (keine zulässige Erweiterung) nach Größe. „Frei“ heißt: A beliebig aus GL₂(7) mit paarweise invertierbaren Differenzen, ohne Spreizung, also genau die Voraussetzung des Bogenlemmas. Mit `buendel` wird die Büschelbedingung als Paarbedingung erzwungen.

| Kandidaten (Marke) | Lauf | größter Zustand mit Büschelpaar | Größen, ab denen alle Zustände büschelfrei sind | größter Zeuge |
|---|---|---:|---|---:|
| André {1,3} (2,4) | 2 × 3·10⁵ | 11 | 12–14 | 14 |
| Dickson {1,2,4} (2,9) | 2 × 3·10⁵ | 11 | 12–14 | 14 |
| Hall (4,5) | 2 × 3·10⁵ | 12 | – (kein büschelfreier maximaler Zustand) | 12 |
| regulär (∞,0) | 2 × 3·10⁵ | 11 | – | 11 |
| André {1,2} (3,16) | 2 × 3·10⁵ | 11 | – | 11 |
| frei | 2 × 3·10⁵ | 14 (2 von 9300 Zuständen) | 15–18 | 18 |
| regulär (∞,0), Büschel erzwungen | 2 × 10⁵ | – | – | 8 |
| Hall (4,5), Büschel erzwungen | 2 × 10⁵ | – | – | 10 |
| André {1,2} (3,16), Büschel erzwungen | 2 × 10⁵ | – | – | 15 (Nr. 421 fand ohne Zwang 14) |
| André {1,3} (2,4), Büschel erzwungen | 2 × 10⁵ | – | – | 15 |
| frei, Büschel erzwungen | 1 × 3·10⁵ | – | – | 18 |

Genaue Histogramme: `ref/suche.txt`.

Lesart:
- Es gibt zwei Becken. Das generische Becken mit Büschelpaaren endet bei p = 7 bei 11–12 (mit Spreizung) bzw. 14 (frei). Das büschelfreie Becken reicht bis 15 bzw. 18.
- Bei regulär und Hall ist das büschelfreie Becken klein (8 bzw. 10). Dort sind die größten Auswahlen nicht büschelfrei. Das widerspricht Vermutung B⁺ nicht: Deren Inhalt ist „Büschelpaar ⇒ klein“, nicht „groß ⇒ büschelfrei für jeden Typ“.
- Alle Zahlen sind Heuristik ohne Vollständigkeit.

Konstruierte Zeugen (die besten Zustände jedes Laufs) analysiert `zeugen.cpp` wie die echten: `ref/konstruiert.txt`, Befund in §6.4.

### 6.4 Konstruierte Zeugen (R)

`ref/konstruiert.txt`: die besten Zustände der elf Läufe aus §6.3, alle per 6×6-Rang geprüft. „Freie Punkte“ sind Punkte auf keiner Sekante.

| Zeuge | \|M\| | Paare mit Büschelpaar | b₀ frei (u-Klassen) | freie Punkte je u | sekantenfreie Baer-Teilgeraden je u |
|---|---:|---:|---:|---:|---|
| André {1,3} (2,4) | 14 | 0 | 8/8 | 151 | 1 (= b₀) |
| Dickson (2,9) | 14 | 0 | 8/8 | 160 | 1 (= b₀) |
| Hall (4,5) | 12 | 25 von 66 | 0/8 (je 7 der 8 Punkte frei) | 329–357 | 0 |
| regulär (∞,0) | 11 | 29 von 55 | 0/8 | 465–479 | 0–2 |
| André {1,2} (3,16) | 11 | 27 von 55 | 0/8 | 471–484 | 0–3 |
| frei | 18 | 0 | 8/8 | 22 | 1 (= b₀) |
| regulär, Büschel erzwungen | 8 | 0 | 8/8 | 1070 | nicht gezählt |
| Hall, Büschel erzwungen | 10 | 0 | 8/8 | 640 | 13 |
| André {1,2}, Büschel erzwungen | 15 | 0 | 8/8 | 91 | 1 (= b₀) |
| André {1,3}, Büschel erzwungen | 15 | 0 | 8/8 | 88 | 1 (= b₀) |
| frei, Büschel erzwungen | 18 | 0 | 8/8 | 21 | 1 (= b₀) |

Befund:
- Ab |M| = 14 ist b₀ an jeder Scheibe die einzige sekantenfreie Baer-Teilgerade.
- Die freien Punkte werden mit wachsender Größe schnell weniger: 21–22 bei |M| = 18, davon 8 auf b₀.
- Bei allen 11 Zeugen erhält jede der 8 Drehungen DD. Bei den büschelfreien sind alle gedrehten A-Mengen partielle Spreizsätze, bei den anderen nur 2–4 der 8 (stets die beiden Achsen A und B).

Am Rand würde Satz G die Freiheit von b₀ verbieten (Satz R). Die konstruierten Zeugen zeigen, dass b₀ bei ihrer Größe tatsächlich frei ist, aber Satz G greift dort nicht (\|K\| ≤ 19 < 41).

## 7. Die genaue Hürde

Gebraucht wird ein Satz der Form:

> **Vermutung B.** Für p ≥ 7 ist jede DD-Auswahl (A, B partielle Spreizsätze) mit |M| ≥ p²−p−2 an mindestens einem u büschelfrei, d. h. es gibt u ≠ 0 mit uΔA_{ik} ∦ uΔB_{ik} für alle Paare.

Mit Satz R folgt daraus sofort der Ausschluss von dd, dh und hh für alle p ≥ 7 ohne Katalog.

Was vorliegt:
- **Richtung.** Teilsatz BB zeigt, dass eine Gegenbeispielauswahl an **jedem** u mindestens ≈ p²/2 Büschelpaare mit gemeinsamem b₀-Punkt hätte. Die echten großen Auswahlen haben keine (§6.2), und die Suche findet Büschelpaare nur bis Größe 12 bzw. 14 (§6.3).
- **Warum der Beweis nicht schließt.** Lemma D verwandelt ein Büschelpaar in viele, liefert aber keine Größenschranke; die Zählung über u ist mit p⁴ Paaren verträglich (§5). In der gedrehten Lage ist ein Büschelpaar eine A-Kollision. Für die gedrehten A-Mengen gibt es aber keine Spreizungsannahme: Nur λ = 0 (A) und λ = θ (B) kommen aus Nachbarspreizungen. DD allein verbietet A-Kollisionen nicht, nur dreifache Konkurrenz.
- **Nicht benutzt.** Satz HR (hermitescher Rang ≥ 8) hat in diesem Weg keine Rolle gefunden: Er betrifft die einzelne Scheibe und unterscheidet nicht zwischen den Becken.
- **Datenlücke.** Bei p = 7 reicht die Rechnung bis |M| ≈ 18, die Schwelle liegt bei 40. Die Daten prüfen B⁺ also nur weit unterhalb der Schwelle.

Naheliegende nächste Schritte:
1. Den Mechanismus „Büschelpaar ⇒ klein“ bei p = 7 exakt machen. Die Entscheidung „gibt es eine DD-Auswahl der Größe 15 mit Büschelpaar“ lässt sich mit dem Baum aus Nr. 421 und einem festgelegten Büschelpaar als Startkante stellen; durch die Drehung kann man das Paar zur A-Kollision normieren.
2. Lemma D auf die p+1 gedrehten Lagen gleichzeitig anwenden. Ein Büschelpaar an (u, λ) ist in der Drehlage λ eine Π₀-Sekante; Π₀ hat dann weniger als |K|+p Tangenten. Ob sich daraus mit der Tangentenbilanz von Nr. 427 §1.1 ein Widerspruch ergibt, habe ich nicht zu Ende gerechnet.

## 8. Frage 3: Tragweite für alle p ≥ 7

| Baustein | p-Bereich |
|---|---|
| Lemma S, Drehung, Satz F | jedes ungerade p |
| Satz R | p ≥ 7 (Satz G); für h = 0 jedes ungerade p (Parität) |
| Lemma D | q ungerade, \|K\| ≥ 2t+2 |
| Teilsatz BB | p ≥ 7, h ≤ 2 (dort ist p²−3p−3−3h ≥ 0) |
| Vermutung B | offen; ohne sie ist Nr. 416 nicht ohne Katalog erledigt |

## 9. Reproduktion und Gates

- `sh scripts/fernziel/staerke5_baer_bruecke/run_all.sh` prüft `SHA256SUMS`, übersetzt `zeugen.cpp`, `ddsuche.cpp`, `dichotomie.cpp` (nur C++17-Standardbibliothek, eigener Code), rechnet alles und vergleicht fünf Ausgaben mit `ref/` (ohne Zeiten). Laufzeit etwa 17 min auf einem Kern, fast alles Suche; der Prüflauf gegen `ref/` war erfolgreich („alle Referenzen gleich“).
- Die Suche verwendet einen eigenen deterministischen Zufallsgenerator (xorshift), damit die Ergebnisse plattformunabhängig gleich bleiben.
- Eingabedaten: `zeugen.txt`, abgeschrieben aus STAERKE5_DD_MAXIMUM_P7_OPUS §3 und `gegenlese_nachbar_struktur_opus/witnesses.txt`. Die Markierungstransformation in `ddsuche.cpp` reproduziert die A-Mengen der Zeugen (geprüft: alle 15 A der Zeugen André {1,3} und {3,4} liegen in der umgerechneten Menge).
- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK; `git diff origin/main -- verifiers/`: leer.
- RUN_LOG, THEOREMS, STATUS nicht angefasst (Auftrag).

## 10. Selbstkritik

- Satz G (Nr. 413) und Ball–Lavrauw 39 sind übernommen (L). Satz R und Lemma D hängen an ihnen.
- In der Gegenlese habe ich eine Büschel- oder duale Baer-Lage der äußeren Geraden selbst vermutet. Diese Vermutung ist für h ≥ 1 falsch gestellt (§6.1). Die tragende Struktur ist b₀, nicht die Lage der äußeren Geraden.
- Die Daten zu den zwei Becken stammen aus einer Heuristik. Insbesondere sind 12 bzw. 14 keine bewiesenen Maxima für Auswahlen mit Büschelpaar.
