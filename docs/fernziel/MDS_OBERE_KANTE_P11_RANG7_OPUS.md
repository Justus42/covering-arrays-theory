# Obere MDS-Kante p = 11 – Rang 7 im Halbkreuzproblem: der ungerade Raum und die Regel G im Quotienten

28.12.2026 · Opus · Branch `claude/optimistic-knuth-ql75kj` (Basis `main @ 5a1de41`) · Theorie außerhalb der Stufen, **Gegenlese aus anderer Modellfamilie ausstehend**.
[Programme, Referenzausgabe](../../scripts/fernziel/mds_obere_kante_p11_rang7/) · Vorgänger: [Rang 6](MDS_OBERE_KANTE_P11_RANG6_OPUS.md) (Nr. 424), [Gegenlese Dot](GEGENLESE_RANG6_KATALOG49_DOT.md) (Nachtrag 320, Teil 2 Punkt 1, A.3, K2)

Belegarten: **H** = Handbeweis in diesem Bericht, **R** = Rechnung mit eigenem Programm (`quot7.c`), **R2** = zusätzlich mit dem unabhängigen Prüfer `pruefe7.py` nachgerechnet, **L** = Eingang aus früheren Berichten, hier nicht neu geprüft, **V** = Vermutung oder Hochrechnung.

## Ergebnis zuerst

**Rang 7 ist nicht ausgeschlossen.** Offen bleibt 7 ≤ r ≤ 9. Nach der Abbruchregel liefere ich das Lemma zu U_odd (soweit bewiesen), die Größenabschätzung und eine Teilrechnung.

1. **G im Quotienten (H).** Für U_odd = U_odd(3) zerfällt W orthogonal in U_odd ⊕ E (ungerade und gerade Formen bezüglich i ↦ 6 − i), Q = W/U_odd ≅ E ≅ F₁₁⁴. **Lemma Q:** Ein G-Ziel in U_odd wird nur von Paaren in U_odd oder von Paaren derselben Faser (gleiche Klasse in PG(3, 11)) dargestellt, und ein Faserpaar mit ρ_D(x) ≠ ρ_D(y) trifft U_odd je Normierung D für genau ein Gewicht t = ρ_D(x)/(ρ_D(x) − ρ_D(y)). Daraus folgen zwei gleichmäßige Zeugnistypen (**Stufe 1**, **Stufe 2**, §3) und die **Antimonotonie** des G-Fixpunkts (Lemma M).
2. **Warum alle Kandidaten bei U_odd landen (H + R2, Rest V).** U_odd deckt allein alle 550 Forderungen des Ankers 3 (R2), und jede Faser hat ≥ 128 Permutationen (R2). Damit ist **jede** Erweiterung U ⊇ U_odd Kandidatenraum des Rang-6-Laufs. Das erklärt die Zahl 1464 = (11⁴−1)/10 an Anker 3 (Lemma U). Dass *kein anderer* Raum vom Rang ≤ 6 die Forderungen deckt, ist eine Dichtefrage: Zufällige Räume durch das Ankerpaar haben bei Rang 6 im Mittel 1,1 Stützen je Forderung und ≥ 57 ungedeckte Forderungen (2000 Stichproben, R). U_odd hat 384 statt im Mittel 25 Permutationen. Ein Handbeweis für „nur U_odd“ fehlt (V).
3. **Rang 6 gleichmäßig (R).** Stufe 1, also ein Fixpunkt nur auf den Paaren von U_odd, in dem die Faserstützen von c als unlöschbar zählen, streicht das Ankerpaar 3 für **alle 1464 Punkte c** (799 Bahnvertreter). Das ersetzt die 1464 Einzelprüfungen durch Zeugnisse, die die Faser nur als Blockade sehen. Sie gelten zugleich für jeden Raum, dessen Permutationen in U_odd ∪ F_c liegen (Satz S1).
4. **Rang 7 über U_odd (R, Teilrechnung).** Stufe 1 und Stufe 2 reichen bei Rang 7 nicht. Das Ankerpaar bleibt an allen geprüften Geraden blockiert (§4.2). Der **exakte G-Fixpunkt** (Regel G allein, beide Ordnungen, alle 55 D) streicht das Ankerpaar dagegen an jeder gerechneten Geradenbahn: **1645 von 8 246 Bahnvertretern** (jede 5. Bahn in fester Reihenfolge ohne die größten Geraden; 3 228 der 16 226 Geraden), **0 Überlebende**. Unentschieden bleiben die fünf Bahnvertreter der Stichprobe mit |P| = 5760 (7 Geraden). An e = 0 lief der Fixpunkt 30 CPU-min, an e = 2571 rund 11 CPU-min, jeweils ohne Ergebnis; die drei übrigen habe ich nicht gestartet.
5. **Außerhalb von U_odd (R, V).** **Ja, es gibt Rang-7-Räume ohne U_odd, die alle 550 Ankerforderungen decken.** Zwei Beispiele aus 1000 zufälligen Räumen durch das Ankerpaar 3 (R2); in beiden fällt das Ankerpaar an G (R). Hochrechnung: etwa 2·10⁻³ · 2,9·10¹⁰ ≈ 6·10⁷ solche Räume allein für Anker 3 (V). Die Rahmen-Erzeugung von Rang 6 ist dafür nicht machbar (§5.2). Bei Rang 7 verliert die Forderungsdeckung ihre Filterwirkung, bei Rang 8 verschwindet sie ganz: 99 von 100 zufälligen Rang-8-Räumen decken alles. Im vollen Paarsystem von Rang-8-Räumen fällt keines von 180 geprüften Paaren (6 Räume) im ersten G-Schritt (R). G allein wird Rang 8 und 9 also nicht ausschließen (V).
6. **K2 (Leer-REQ, Gruppe voll).** Dieses Paket hat keine Rahmen-Erzeugung, also keine solchen Zweige. Jeder unerwartete Zustand bricht mit `ABBRUCH` und Exit-Code 3 ab, und `run_all.sh` gibt den Fehler weiter (§6).

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| W = U_odd ⊥ E; Lemma Q (a)–(d) | H; (b), (c) R2 an Stichproben, (b) zusätzlich als Abbruchprüfung in `ziele` über alle 550 Ankerziele und alle Kandidatenpaare | p = 11, jede Normierung D, jedes t |
| Lemma M (Antimonotonie des Fixpunkts) | H | jeder Raum U ⊇ L, Regeln D, G, K |
| Sätze S1, S2 (gleichmäßige Zeugnisse) | H | alle U, deren Permutationen außerhalb U_odd in Fasern aus C liegen |
| Lemma U: U_odd deckt 550/550 Forderungen von Anker 3 (Anker 5: 544, 7: 545, 9: 525); Fasern 128 … 768 | R2 (3, 5), R (7, 9) | U_odd(3) |
| Rang 6: Stufe 1 streicht Anker 3 an allen 1464 Punkten | R | Anker 3, alle U ⊇ U_odd vom Rang 6 |
| Rang 7: Stufe 1 und 2 blockiert an 10 Geraden; exakter G-Fixpunkt: Anker fällt an 1645 von 1650 Bahnvertretern der Stichprobe, 5 unentschieden | R | Anker 3, Teilrechnung |
| Rang 7 ohne U_odd: zwei deckende Räume, beide fallen an G | R2 (Deckung), R (Fixpunkt) | Anker 3, zwei Beispiele |
| Dichte- und Startdichte-Tabellen; Hochrechnungen | R (Stichproben), V (Hochrechnung) | §5 |

## 1. Rahmen

Bezeichnungen wie im [Rang-6-Bericht](MDS_OBERE_KANTE_P11_RANG6_OPUS.md) §1: W = summenfreie Formen auf Z₁₁ modulo Konstanten, dim W = 9, Form ⟨λ, μ⟩ = Σλᵢμᵢ. A ist die Menge der aktiven projektiven Permutationsrichtungen, U = ⟨A⟩, r = dim U. Permutationen sind normiert (λ(0) = 0, λ(1) = 1), Paarbahnen nummeriert wie in `rang5.c`/`rang6.c` (1836 Bahnen, 1664 nichtorthogonal; R2). Anker: nichtorthogonales aktives Paar kleinster Bahn k, X = id, Y = Vertreter von k, L = ⟨X, Y⟩; Ecken sind X, Y und die Kandidaten (z ⊥ X oder Bahn(X, z) ≥ k, ebenso für Y); Anfangspaare: orthogonal oder Bahn ≥ k.

**Regel G** (Astra §3, L): Für ein aktives geordnetes Paar (x, y), D = e_b − e_a und t ∉ {0, 1} sei x_D = x/x(D) (Vertreter mit Wert 0 an a) und w = (1 − t)x_D + t·y_D. Liegt w nicht in P_D (normierte Permutationen von U), so hat w mindestens zwei geordnete Darstellungen (1 − t)x′_D + t·y′_D mit aktiven Paaren, bei t = 1/2 mindestens drei. Es genügt t ∈ {2, …, 6} mit beiden Ordnungen. Der **Fixpunkt** startet mit allen Anfangspaaren und streicht Paare, deren Ziel zu wenige überlebende Darstellungen hat; aktive Paare werden nie gestrichen (L). Das Ankerpaar „fällt“, wenn es gestrichen wird. Programme: `fixpoint` (Hash, wie `rang6.c`) und `fixpoint_fast` (direkte Indizierung, gleiche Rechnung; an drei Räumen und mit `LANGSAM=1` mit identischem Ergebnis verglichen, R).

**Der ungerade Raum.** U_odd = U_odd(3) = {λ : λ(3 + t) + λ(3 − t) = 2λ(3), t = 1, …, 5}, dim 5, mit 384 Permutationen (Nr. 420). Anker 3: X = id, Y = (0,1,2,3,4,5,6,8,7,10,9), beide in U_odd. Der Stabilisator von {X, Y} in Stab(U_odd) hat Ordnung 4 (R).

## 2. Warum die Kandidaten bei U_odd landen

### 2.1 Zerlegung (H)

Sei s: i ↦ 6 − i (mod 11), Fixpunkt 3. Für eine Form λ sei λ^±(i) = (λ(i) ± λ(s i))/2. Konstanten sind gerade, also sind beide Teile auf W wohldefiniert. Beide sind summenfrei: Σλ⁻ = 0, denn λ⁻(3) = 0 und die Paare {i, s i} heben sich auf; Σλ⁺ = Σλ = 0. Also W = W⁻ ⊕ W⁺, und W⁻ = U_odd (λ⁺ konstant). Es ist dim W⁺ = 9 − 5 = 4. Die Zerlegung ist orthogonal: In Σ λ⁻(i)μ⁺(i) heben sich die Summanden zu i und s i auf. Die Form ist auf W nichtentartet (Lemma W, L), also auf beiden Summanden. Auf U_odd ist sie 2·Σ_{t=1}^{5} λ(3+t)², hat also Witt-Index 2. Der Quotient ist

  φ: W → Q = W/U_odd ≅ W⁺,  φ(λ) = (λ(3+t) + λ(3−t) − 2λ(3))_{t=1..5},  Σ_t φ_t = Σλ − 11λ(3) = 0.

Die projektiven Punkte von Q heißen **Klassen** (1464 Stück); die **Faser** F_c ist die Menge der Permutationen der Klasse c. Jede Klasse enthält Permutationen, die Fasergrößen liegen zwischen 128 und 768 (R2). Für x ∈ F_c schreibe φ(x) = α_x·ĉ mit festem Vertreter ĉ und setze ρ_D(x) = α_x/x(D) ∈ F₁₁^*.

### 2.2 Lemma U (H + R2)

**Lemma U.** (a) Jede der 550 Forderungen des Ankers 3 (Lemma F, L) wird schon von Kandidatenpaaren in U_odd erfüllt; der kleinste Überschuss über die verlangte Darstellungszahl ist 3 (R2). (b) Jede Faser hat mindestens 128 Permutationen (R2); dass in jeder Faser mindestens 6 davon Kandidaten sind, zeigt der Rang-6-Lauf, der alle 1464 Erweiterungen fand (L). (c) Folglich besteht **jeder** Raum U ⊇ U_odd vom Rang 6 die Forderungs- und Breitenstufe der Rang-6-Erzeugung an Anker 3, und die Erzeugung findet alle 1464 Erweiterungen. (c) stützt sich auf die Beschreibung der Erzeugung im Rang-6-Bericht §3 (L).

*Beweis von (c) (H).* Ein Rahmen aus Kandidatenpaaren in U_odd hat nach (a) seine Ankerforderungen in U_odd gedeckt. Der Rang-5-Lauf hat U_odd als Kandidatenraum gefunden (Nr. 420, L), also sind auch die Rahmenforderungen eines solchen Rahmens in U_odd gedeckt. Im Quotienten U/π liegt dann die Gerade U_odd/π, deren Masken bereits alles decken. Der Rang-6-Lauf geht in den Zweig „Gerade deckt alles“ bzw. in die Endstufe und verlangt nach B⁺ nur noch eine Klasse mit ≥ 6 Kandidaten. Nach (b) erfüllt das jede Klasse. ∎ Der Beweis ist eine Skizze entlang der Programmstruktur, kein unabhängiger Beweis.

Für die anderen Anker mit (X, Y) ⊂ U_odd(3) (k = 5, 7, 9) deckt U_odd 544, 545 bzw. 525 Forderungen (R). Insgesamt liegen bei 50 der 1664 nichtorthogonalen Anker beide Ankerpunkte in einem ungeraden Raum U_odd(c) zu einem Zentrum c (R, `ankerliste`).

### 2.3 Warum kein anderer Raum (V, mit Messung)

Eine Forderung (D, t) des Ankers verlangt ein weiteres Paar mit vorgegebener Zielsumme. In einem Raum U vom Rang r mit |P(U)| Permutationen ist die erwartete Zahl solcher Paare etwa |P(U)|²/11^{r−1}. Für zufällige Räume ist |P(U)| ≈ 9!·11^{r−9}. Gemessen an zufälligen Räumen durch das Ankerpaar 3 (R, `dichte`):

| Rang r | mittlere \|P(U)\| | Stützen je Ankerforderung | ungedeckte Forderungen | alle 550 gedeckt |
|---:|---:|---:|---|---:|
| 6 | 274 | 1,09 | 57 … 472 (2000 Räume) | 0 |
| 7 | 3002 | 12,1 | 0 … 44 (1000 Räume) | **2** |
| 8 | 33 000 | 132 | 0 … 1 (100 Räume) | 99 |

Bei Rang 5 und 6 reicht die zufällige Dichte bei weitem nicht. Ein Kandidatenraum braucht eine etwa zehnfache Dichte an Permutationen, und die liefert nur ein Raum mit Symmetrie. U_odd ist der Fixraum der Abbildung λ ↦ −λ∘s; seine Permutationen sind genau die, die s in die Wertspiegelung um π(3) überführen (384 statt im Mittel 9!·11⁻⁴ ≈ 25). Jede Erweiterung erbt diesen Überschuss (512 … 1152 statt 274). Das ist eine Erklärung, kein Beweis. Ein Lemma „ein Raum vom Rang ≤ 6, der alle Ankerforderungen deckt, enthält einen ungeraden Raum“ habe ich nicht bewiesen. Es ist für Rang 5 und 6 durch die vollständigen Rechnungen Nr. 420 und 424 belegt (R, L), aber nicht von Hand. Über den Witt-Index kommt man hier nicht weiter: U_odd ist nichtentartet mit Witt-Index 2, und Lemma W (L) liefert nur das nichtorthogonale Paar. **Ab Rang 7 gilt die Aussage nicht mehr** (§5.1).

## 3. G in den Koordinaten des Quotienten

### 3.1 Lemma Q (H)

Sei U ⊇ L beliebig, (x, y) ein geordnetes Paar von Permutationen, D, t ∉ {0, 1} und w = (1 − t)x_D + t·y_D. Weil φ linear ist und Konstanten tötet, gilt

  φ(w) = (1 − t)·φ(x)/x(D) + t·φ(y)/y(D).

**Lemma Q.** (a) Jede Darstellung (x′, y′) von w (gleiches D, gleiches t) erfüllt dieselbe Gleichung mit φ(w).
(b) Ist w ∈ U_odd, so liegen x′, y′ beide in U_odd oder beide in derselben Faser F_c, und dann ist ρ_D(y′)/ρ_D(x′) = −(1 − t)/t.
(c) Für ein Paar x, y ∈ F_c gibt es bei ρ_D(x) ≠ ρ_D(y) genau ein t ∉ {0, 1} mit G-Ziel in U_odd, nämlich t = ρ_D(x)/(ρ_D(x) − ρ_D(y)). Bei ρ_D(x) = ρ_D(y) gibt es keines; dann liegt die Differenz x_D − y_D in U_odd (Differenzregel).
(d) Ist φ(w) ≠ 0 mit Klasse q, so haben die darstellenden Paare die Klassen {0, q}, {q, q} oder zwei verschiedene Klassen c₁ ≠ c₂ mit q auf der Geraden c₁c₂, q ∉ {c₁, c₂}.

*Beweis.* (a) ist die Linearität. (b) Aus 0 = (1 − t)φ(x′)/x′(D) + t·φ(y′)/y′(D) mit t, 1 − t ≠ 0 folgt, dass φ(x′) = 0 genau dann gilt, wenn φ(y′) = 0, sonst sind beide proportional, also in derselben Klasse; einsetzen gibt das Verhältnis. (c) (1 − t)ρ_x + tρ_y = 0 ⇔ t(ρ_x − ρ_y) = ρ_x; die Lösung ist ≠ 0 (ρ_x ≠ 0) und ≠ 1 (ρ_y ≠ 0). Bei ρ_x = ρ_y hätte die Gleichung nur die Lösung ρ_x = 0, aber es ist φ(x_D − y_D) = (ρ_x − ρ_y)ĉ = 0. (d) Sind φ(x′), φ(y′) unabhängig, so ist die Kombination mit zwei von null verschiedenen Koeffizienten ein Punkt der Geraden c₁c₂ außer c₁, c₂. Die übrigen Fälle sind klar. ∎

Lemma Q (b) ist im Programm `ziele` eine Abbruchprüfung über alle 550 Ankerziele und alle Kandidatenpaare. `pruefe7.py` bestätigt (b) und (c) an Stichproben (R2). Zahlen (R): Jedes der 550 Ankerziele hat neben mindestens 5 geordneten U_odd-Darstellungen Faserstützen in 71 bis 1176 Klassen, im Mittel 356. Das Ziel bei D = (2,3), t = 1/2, an dem das Ankerpaar bei Rang 5 und 6 meist fällt, hat 6 geordnete U_odd-Darstellungen (das Ankerpaar und zwei weitere Paare) und 640 Faserstützen in 259 Klassen.

### 3.2 Lemma M: Antimonotonie (H)

**Lemma M.** Seien L ⊆ U ⊆ U′. Fällt das Ankerpaar im exakten Fixpunkt (Regeln aus D, G, K) von U′, so fällt es auch in dem von U.

*Beweis.* Die Löschregeln sind monoton: Ist ein Paar bezüglich einer Menge lebender Paare löschbar, so auch bezüglich jeder Teilmenge. Daher ist das Ergebnis des Fixpunkts die größte stabile Paarmenge und hängt nicht von der Reihenfolge ab. Folge der Löschfolge von U′ und behalte die Paare aus U. Für ein solches Paar und sein Ziel w gilt w ∈ U, und w ist genau dann eine Permutation von U′, wenn es eine von U ist. Die Ausnahme ist also dieselbe. Die lebenden Darstellungen in U sind eine Teilmenge der lebenden Darstellungen in U′ (Induktion). Bei Regel K ist der Grad in U höchstens der in U′. ∎

Ein Ausschluss bei Rang 8 würde also alle 133 Rang-7-Räume einer Ebene erledigen. §5.3 zeigt, warum das an G scheitert.

### 3.3 Gleichmäßige Zeugnisse: Stufe 1 und Stufe 2 (H)

Sei C eine Menge von Klassen und f_C(w) die Zahl der geordneten Kandidatenpaare (zulässig im Sinn des Ankers) in Fasern aus C, die das U_odd-Ziel w darstellen.

**Stufe 1.** Fixpunkt nur auf den Paaren von U_odd (Ecken X, Y und die Kandidaten in U_odd). Für ein Ziel w zählt die Zahl der lebenden U_odd-Darstellungen plus f_C(w) (Faserpaare als unlöschbar).

**Satz S1.** Fällt das Ankerpaar in Stufe 1 zu C, so fällt es im exakten G-Fixpunkt **jedes** Raums U ⊇ L, dessen Permutationen außerhalb U_odd alle in Fasern aus C liegen. Insbesondere gilt das für alle U ⊇ U_odd mit P(U/U_odd) ⊆ C.

*Beweis.* Induktion über die Löschfolge der Stufe 1. Ein dort gelöschtes U_odd-Paar hat ein Ziel w ∈ U_odd mit (lebende U_odd-Darstellungen) + f_C(w) < Bedarf. Nach Lemma Q (b) sind die Darstellungen von w in U U_odd-Paare oder Paare derselben Faser einer Klasse von U, also aus C. Ihre lebende Zahl im exakten Lauf ist daher höchstens die in Stufe 1 gezählte. Die Ausnahme w ∈ P_D ist in beiden Läufen dieselbe, denn w ∈ U_odd. Die Kandidatenauswahl ist dieselbe. Nach Lemma M (Monotonie der Regeln) ist jede gültige Löschung im exakten Fixpunkt enthalten. ∎

**Stufe 2.** Wie Stufe 1, aber zusätzlich sind die Faserpaare aus C löschbar, und zwar nur über ihre U_odd-Ziele (je D ein t nach Lemma Q c, bei ρ gleich die Differenz).

**Satz S2.** Wie S1 mit Stufe 2.

*Beweis.* Nach Lemma Q (b) haben U_odd-Ziele nur U_odd-Paare und Faserpaare als Darstellungen. Beide liegen in der löschbaren Menge der Stufe 2, die Zählung ist also exakt, bis auf zusätzliche Faserpaare aus Klassen von C, die nicht in U liegen. Das macht den Lauf nur vorsichtiger. Der Rest wie bei S1. ∎

Stufe 1 und Stufe 2 sind **G direkt in den Koordinaten von Q**: Die Faser einer Klasse c geht nur über f_{c}(w) ein, und diese Zahl hängt nach Lemma Q (c) nur von den Werten ρ_D auf F_c ab. Ein Erfolg mit C = alle Klassen würde Anker 3 in jedem Rang ausschließen. Das ist nicht der Fall, denn jedes Ankerziel hat Faserstützen in mindestens 71 Klassen.

## 4. Rechnungen über U_odd (Anker 3)

### 4.1 Rang 6: Stufe 1 genügt überall (R)

`quot7 lokal6 3` rechnet Stufe 1 für alle 799 Bahnvertreter der 1464 Klassen unter dem Ankerstabilisator: **Das Ankerpaar fällt in allen 799 Fällen.** Ort des Falls: 671-mal in Runde 1 (537-mal bei D = (2,3), t = 1/2), sonst in Runde 2 bis 18. Mit Satz S1 folgt: Für jeden Raum U ⊇ L, dessen Permutationen in U_odd ∪ F_c liegen, insbesondere für jede der 1464 Erweiterungen, fällt Anker 3 an G. Dabei werden **nur Paare in U_odd gelöscht**, die Faser zählt nur als Blockade. Das bestätigt Dots Ergebnis A.3 (alle 1464 Räume fallen an G, L) auf einem anderen Weg und liefert für jeden Punkt ein Zeugnis innerhalb des 5-dimensionalen Raums U_odd. Dots 177 „langen“ Fälle brauchen in Stufe 1 keine Faserlöschung, nur mehr Runden.

### 4.2 Rang 7: Stufe 1 und 2 reichen nicht (R)

`quot7 lokal7 3 0 825` rechnet Stufe 1 und Stufe 2 an jeder 825. Geradenbahn (10 Geraden, Klassen und Runden in `ausgabe.txt`, Abschnitt 5):

| Stufe | Ergebnis | Runden bis zur Blockade | gelöschte Paare |
|---|---|---|---|
| 1 (nur U_odd-Paare löschbar) | 10/10 BLOCKIERT | 3 … 8 | — |
| 2 (Faserpaare über U_odd-Ziele löschbar) | 10/10 BLOCKIERT | 3 … 14 | U_odd 218 … 4 462, Faser 128 … 10 013 (von 0,27 … 1,36 Mio. Faserpaaren) |

„BLOCKIERT“ heißt: Der Fixpunkt ist stabil und das Ankerpaar lebt noch. Nach den Sätzen S1 und S2 folgt daraus nichts über den exakten Fixpunkt. An denselben Geraden fällt das Ankerpaar im exakten Fixpunkt (9 von 10 in Abschnitt 8; die zehnte ist e = 0 mit |P| = 5760, unentschieden). Gleichmäßige Zeugnisse nur aus U_odd-Zielen gibt es bei Rang 7 also nicht.

Der Grund ist Lemma Q zusammen mit den Zahlen in §3.1: Ein Ankerziel hat in im Mittel 356 von 1464 Klassen Faserstützen. Eine Gerade (12 Klassen) trifft im Mittel 12 · 356/1464 ≈ 2,9 solche Klassen; unter Unabhängigkeit bliebe nur etwa (1 − 356/1464)¹² ≈ 3,5 % der Ankerziele ohne Faserblockade (V). Der exakte Fall bei Rang 7 braucht deshalb Ziele außerhalb U_odd. Das folgt aus Satz S2: Reichten U_odd-Ziele, so fiele das Ankerpaar schon in Stufe 2. Deren Stützen sind nach Lemma Q (d) auch Kreuzpaare zweier verschiedener Fasern der Geraden. Für diese Kopplung habe ich kein gleichmäßiges Argument.

### 4.3 Rang 7: exakter G-Fixpunkt, Teilrechnung (R)

Die 16 226 Geraden von PG(3, 11) zerfallen unter dem Ankerstabilisator in 8 246 Bahnen (R). |P(U)| liegt zwischen 2592 und 5760, am häufigsten 3200 (R). Der exakte Fixpunkt kostet je Gerade 2 bis 86 CPU-s, bei |P| = 5760 über 10 CPU-min. Alle Bahnen hätten ohne die großen Geraden etwa 12 CPU-h gekostet, also über dem Budget. Gerechnet ist **jede fünfte Bahn** in der festen Aufzählungsreihenfolge (Bahnvertreter Nr. 0 und 5 mod 10, also `rang7 3 0 10` und `rang7 3 5 10`), ohne die Geraden mit |P| = 5760:

| Größe | Wert |
|---|---|
| Bahnvertreter in der Stichprobe | 1650 |
| davon gerechnet (\|P\| < 5760) | 1645 (3 228 Geraden mit Bahnlänge, \|P\| 2592 … 4608) |
| Ankerpaar fällt | **1645**; in Runde 1: 1288, Runde 2: 354, Runde 3: 3 |
| Ort des Falls in Runde 1 | D = 35, t = 1/2: 951; D = 19, t = 1/2: 335; sonst 2 |
| Ankerpaar überlebt | **0** |
| unentschieden (\|P\| = 5760) | e = 0 (Bahnlänge 1, 30 CPU-min abgebrochen), e = 2571 (2, ≈ 11 CPU-min abgebrochen), e = 1330, 14753, 14907 (nicht gestartet) |
| Rechenzeit Fixpunkte | 8 870 CPU-s für die 1645 Geraden, höchstens 86 s je Gerade |

Die Gerade e = 0 ist die Gerade durch die Klassen 0 und 1. Ihr Raum ist U = {π(7) + π(10) = π(8) + π(9) = 2π(3)}, ihr gerader Anteil liegt auf t ∈ {1, 2, 3}. Ein Ergebnis für die 5760er-Geraden steht aus; bei ihnen ist der Fixpunkt um ein Vielfaches teurer. Ob dort das Ankerpaar überlebt, ist offen.

Je 3 Zeilen aus beiden Binärständen habe ich gegeneinander verglichen (181 Zeilen stammen aus einem früheren Übersetzungsstand mit unveränderten Modi `rang7`/`fixpoint_fast`): identisch. Ebenso 4 Punkte aus `lokal6`.

Beispiele einzeln (`fix`, `fixh`): Gerade durch die Klassen 5 und 700 (|P| = 3392): fällt in Runde 1 bei D = 35, t = 1/2.

## 5. Rest außerhalb von U_odd; Ränge 8 und 9

### 5.1 Es gibt deckende Rang-7-Räume ohne U_odd (R2, R)

Unter 1000 zufälligen Räumen vom Rang 7 durch das Ankerpaar 3 (`dichte 3 7 1000 3`) decken **zwei** alle 550 Ankerforderungen. Beide enthalten U_odd(3) nicht (R2):

| U = {h₁, h₂}^⊥ | \|P(U)\| | Deckung | exakter G-Fixpunkt |
|---|---:|---|---|
| h = 06AAA784092, 904893A3A37 | 2992 | 550/550 (R2) | Anker fällt, Runde 1, D = 1, t = 3 |
| h = 028336016A5, A1336360968 | 3020 | 550/550 (R2) | Anker fällt, Runde 1, D = 2, t = 4 |

Damit ist die Frage aus dem Auftrag beantwortet. Rang-7-Kandidaten ohne U_odd gibt es auf der Stufe der Ankerforderungen in großer Zahl. Die Dichte hängt stark vom Anker ab (R, 1000 Räume je Anker):

| Anker k | Ecken (Kandidaten + X, Y) | Stützen je Forderung | ungedeckt, kleinster Wert | alle gedeckt |
|---:|---:|---:|---:|---:|
| 3 | 3000 | 12,1 | 0 | 2 |
| 50 | 2900 | 5,2 | 2 | 0 |
| 300 | 2232 | 2,6 | 23 | 0 |
| 1000 | 819 | 0,19 | 372 | 0 |

Der Kandidatenfilter (Bahn ≥ k) macht große Anker harmlos; das Problem sitzt bei kleinen k.

### 5.2 Größenabschätzung der Rahmen-Erzeugung bei Rang 7 (V)

- **Ankerstufe.** Die Zahl der Rang-7-Räume durch L ist die Zahl der 5-dimensionalen Unterräume von W/L (dim 7), also [7 über 2]₁₁ = (11⁷−1)(11⁶−1)/((11²−1)(11−1)) ≈ 2,88·10¹⁰. Mit der gemessenen Rate 2/1000 sind es **≈ 6·10⁷ Räume**, die allein die Ankerforderungen von Anker 3 decken (Poisson-Fehler: Faktor ≈ 3). Für k = 50 liegt die Rate unter 10⁻³.
- **Rahmenstufe.** Die Rahmen-Erzeugung verlangt zusätzlich die Forderungen der übrigen drei oder fünf nichtorthogonalen Rahmenpaare (Rang-6-Bericht, Lemma R2, L). Durch einen Dreierrahmen π gehen [6 über 2]₁₁ ≈ 2,4·10⁸ Räume vom Rang 7, und der Rang-6-Lauf bearbeitete 38 760 Rahmen über alle Anker (L). Wie viele davon alle Rahmenforderungen decken, lässt sich aus der Stichprobe nicht schätzen: Die Deckungsereignisse sind stark gekoppelt (ein Raum mit vielen Permutationen deckt alle Paare zugleich), und schon für den Anker allein liegt die Rate mit 2 Treffern nur auf einen Faktor ≈ 3 genau fest.
- **Suchaufwand.** Die Stufe 3 der Rang-6-Erzeugung lief über 3,4·10⁸ Geraden im Quotienten U/π. Bei Rang 7 ist U/π eine Ebene in PG(5, 11), grob 10¹⁰ Ebenen (Rang-6-Bericht §7, L). Weil die Masken bei Rang 7 viel häufiger decken (12 statt 1 Stütze je Forderung), schneiden die Schlüsselschnitte schlechter. Ich schätze das auf deutlich über 100 CPU-h (V). Dazu kommen die Prüfungen mit 2 bis 80 CPU-s je Raum über U_odd (R) und mehr bei großen Räumen.
- **Folgerung.** Die Rahmen-Erzeugung von Rang 6 ist im Prinzip auf Rang 7 erweiterbar (zweite Rahmenstufe, Rang-6-Bericht §7), aber nicht im Budget von 8 CPU-h. Nach der Abbruchregel habe ich sie nicht gerechnet. Stattdessen: die Stichprobe in §5.1 mit den beiden geprüften Beispielen.

### 5.3 Startdichte: wann G überhaupt greift (R, V)

Ein Paar „fällt sofort“, wenn im vollen Paarsystem des Raums (alle Kandidatenpaare lebend) eines seiner G-Ziele zu wenige Darstellungen hat. `start` misst den Anteil an zufälligen zulässigen Paaren:

| Rang | Räume | mittlere \|P\| | Paare sofort fallend | Ankerpaar sofort fallend |
|---:|---|---:|---:|---:|
| 6 | zufällig durch L (20 × 50 Paare) | 276 | 1000/1000 | 20/20 |
| 6 | über U_odd (20 × 50) | 610 | 644/1000 | 0/20 |
| 7 | zufällig durch L (10 × 50) | 2990 | 497/500 | 10/10 |
| 7 | über U_odd (10 × 50) | 3315 | 443/500 | 0/10 |
| 8 | zufällig durch L (3 × 30) | 33 051 | 0/90 | 0/3 |
| 8 | über U_odd (3 × 30) | 33 152 | 0/90 | 0/3 |

Bei Rang 7 fallen die meisten Paare schon im ersten Schritt. Daher ist der exakte Fixpunkt schnell und streicht den Anker. Bei Rang 8 fällt kein geprüftes Paar sofort: Jedes G-Ziel hat im Mittel über 100 Darstellungen. Der Fixpunkt kommt dann gar nicht in Gang. Mit Lemma M heißt das auch: Über einen Rang-8-Ausschluss ist mit G kein Rang-7-Paket zu gewinnen. **Vermutung (V):** Für Rang 8 und 9 trägt G allein nicht. Dort braucht es ein anderes Argument, etwa über den dualen Punkt w = U^⊥ bei r = 8 (A ⊆ w^⊥, ≈ 33 000 Permutationen) oder über die Breite (B⁺) für alle Auswertungen.

## 6. Korrektur K2

Dots Korrektur K2 betrifft die Rahmen-Erzeugung (`search` in `rang6.c`: Leer-REQ, Gruppe deckt alles). Dieses Paket enthält **keine** Rahmen-Erzeugung; Kandidatenräume entstehen hier entweder als alle Räume über U_odd (Geraden von PG(3, 11), vollständig aufgezählt, 16 226 = (11²+1)(11²+11+1)) oder als Stichproben. Es gibt daher keinen nicht implementierten Zweig. Jeder Zustand außerhalb des Behandelten endet mit `ABBRUCH: …` und Exit-Code 3: Anker nicht im Raum, Rang von U_a ≠ r, Pufferüberlauf (`MAXN`, `MAXP`, `nk`, `nfk`), falsche Klassen- oder Geradenzahl, Verletzung von Lemma Q in `ziele`. `zusammenfassung7.py` bricht bei einer `ABBRUCH`-Zeile oder doppelten Einträgen mit Fehler ab, und `run_all.sh` läuft mit `set -euo pipefail` und wartet auf jeden Prozess mit Fehlerweitergabe. Die Referenzausgabe enthält keine `ABBRUCH`-Zeile. **Für ein künftiges Rang-7-Rahmenprogramm:** beide Zweige aus K2 entweder implementieren (Leer-REQ: dann deckt bereits π alles, und die Endstufe läuft über alle Ebenen des Quotienten durch keinen festen Punkt, d.h. B⁺ direkt auf π anwenden) oder hart abbrechen und als „nicht gelaufen“ werten.

## 7. Einordnung und nächste Schritte

- **Stand:** r ≤ 6 ausgeschlossen (Nr. 415, 420, 424). Rang 7: über U_odd ist Anker 3 an jeder gerechneten Geradenbahn gefallen (1645 von 8 246 Bahnvertretern; 5 Bahnvertreter der Stichprobe mit |P| = 5760 unentschieden); vollständig ist das nicht. Außerhalb U_odd gibt es viele deckende Räume, zwei Beispiele fallen. Keine Ausschlussaussage für Rang 7.
- **Was dieser Bericht liefert:** Lemma Q, Lemma M, Sätze S1/S2 (H); die Erklärung von „1464 = alle“ (Lemma U); gleichmäßige Rang-6-Zeugnisse nur in U_odd (R); die Dichteschwelle zwischen Rang 6 und 8 (R, V).
- **Nächster Schritt Rang 7 über U_odd (Vorschlag):** Die restlichen 4/5 der Geradenbahnen rechnen, ≈ 9 CPU-h mit `rang7 3 i 10`, i ∉ {0, 5}. Danach dasselbe für die Anker 5, 7, 9 und die übrigen 46 Anker mit ungeradem Raum, jeweils nur Geraden, deren Fasern die fehlenden Ankerforderungen decken.
- **Nächster Schritt Rang 7 allgemein (Vorschlag):** Statt Raumaufzählung eine Aussage der Form „in jedem Rang-7-Raum durch L fällt das Ankerpaar an G“ über eine Zählung der sofort fallenden Paare (§5.3) und eine Kaskade. Die Startdichte bei Rang 7 (89 % der Paare über U_odd und 99 % in zufälligen Räumen fallen sofort, das Ankerpaar über U_odd nie sofort) macht eine solche Kaskade plausibel; bewiesen ist sie nicht (V).
- **Ränge 8, 9:** G allein reicht nach §5.3 nicht (V). Dual über U^⊥ arbeiten.

## 8. Reproduktion

```bash
cd scripts/fernziel/mds_obere_kante_p11_rang7
sha256sum -c SHA256SUMS
bash run_all.sh          # voll, ~3,5 CPU-h; vergleicht mit ausgabe.txt
LANG=0 bash run_all.sh   # ohne die Abschnitte 4 und 8 (~0,4 CPU-h)
```

C99 (gnu99) und Python 3, nur Standardbibliotheken, kein Solver; feste Seeds. Die Ausgabe enthält keine Zeiten und hängt nicht von NPROC ab (`zusammenfassung7.py` sortiert je Raum). Referenzausgabe `ausgabe.txt` SHA-256 `00e8066c252663f188c30f254c85925969bc4b9043078e7cbd87362a3784d85d`. Die Laufzeiten stehen in `laufzeit.txt`. Abschnitt 8 rechnet die Stichprobe mit `RANG7E` (Liste aus `NURSTAT=1`). Die 181 Zeilen des ersten Teils stammen aus einem früheren Übersetzungsstand mit unveränderten Modi; Stichprobenvergleich identisch (§4.3).

## HANDOVER

```text
branch: claude/optimistic-knuth-ql75kj (Basis main @ 5a1de41)
commit: Kopf des Branches (Bericht, Skripte, Referenzausgabe in einem Commit)
target: obere MDS-Kante p = 11, Halbkreuzproblem, Rang 7 (offen 7 ≤ r ≤ 9)
live_record: unverändert (keine CA-Zelle betroffen)
run_log_last3: MDS-P11-RANG6 | STAERKE5-KATALOG49 | GEGENLESE-RANG6-KATALOG49 (main @ 5a1de41)
gate_status: verifiers SHA256SUMS 3/3 OK; test_verifiers 23/23; git diff main -- verifiers/ leer
files: 8 neu (docs/fernziel/MDS_OBERE_KANTE_P11_RANG7_OPUS.md; scripts/fernziel/mds_obere_kante_p11_rang7/
       {quot7.c,pruefe7.py,zusammenfassung7.py,run_all.sh,ausgabe.txt,laufzeit.txt,SHA256SUMS}) /
       0 geaendert / geschuetzte Pfade: leer
result: Rang 7 nicht ausgeschlossen. Lemma Q, M, S1, S2 (H); Rang 6 Stufe 1: 799/799 Punkte fallen;
        Rang 7 über U_odd, Anker 3: 1645/1650 Stichproben-Bahnvertreter fallen, 0 überleben, 5 unentschieden;
        Rang 7 ohne U_odd: 2/1000 Räume decken alle 550 Ankerforderungen, beide fallen
deviations: RUN_LOG, THEOREMS, STATUS nicht angefasst (Auftrag, abweichend von AGENTS.md §2);
            Rang 7 nur Teilrechnung (jede 5. Bahn, Anker 3), 5 Bahnvertreter mit |P| = 5760 offen;
            Rahmen-Erzeugung Rang 7 nicht gebaut (Abbruchregel, Schätzung > 100 CPU-h);
            Budget: rund 7 CPU-h gesamt, davon 2,5 CPU-h Abschnitt 8, 0,7 Abschnitt 4, 1 CPU-h abgebrochene Läufe
unverified: Lemma Q, M, S1, S2 und Lemma U (c) (H, Gegenlese ausstehend);
            "nur U_odd deckt bei r ≤ 6" (V, nur durch Nr. 420/424 gerechnet);
            Hochrechnung 6·10⁷ deckende Rang-7-Räume ohne U_odd (V); "G trägt bei Rang 8, 9 nicht" (V);
            Eingänge D, G, F, W, B⁺, Rang-6-Erzeugung (L)
repro: cd scripts/fernziel/mds_obere_kante_p11_rang7 && sha256sum -c SHA256SUMS && bash run_all.sh
       ausgabe.txt SHA-256 00e8066c252663f188c30f254c85925969bc4b9043078e7cbd87362a3784d85d
decision_question: (A) Rest Rang 7 über U_odd, Anker 3: Kosten (8246 − 1650 − 9) · 8870 s/1645 ≈ 9,9 CPU-h
       + 14 Geraden mit |P| = 5760 (je > 10 CPU-min); Vorhersage alle fallen; Tabelle 1645/1650 gefallen.
       (B) Gegenlese Lemma Q/M/S1/S2 zuerst; Vorhersage hält; Tabelle Stufe 1 Rang 6 799/799.
       (C) Rang 8/9 ohne G (dual über U^⊥); Vorhersage G allein greift nicht; Tabelle Startdichte r = 8: 0/90.
```
