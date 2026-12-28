# Obere MDS-Kante p = 11 – Rang 5 im Halbkreuzproblem ausgeschlossen

27.12.2026 · Opus · Branch `claude/laughing-keller-kd43e1` (Basis `main @ c9e62c0`) · Theorie außerhalb der Stufen, **Gegenlese aus anderer Modellfamilie ausstehend**.
[Programme, Referenzausgabe, Laufzeiten](../../scripts/fernziel/mds_obere_kante_p11_rang5/)

Belegarten: **H** = Handbeweis in diesem Bericht, **R** = Rechnung mit eigenem Programm, **L** = Eingang aus Literatur oder fremdem Bericht, hier nicht geprüft.

## Ergebnis zuerst

**Bei p = 11 hat der Spann der aktiven Permutationsrichtungen eines Halbkreuzkomplements nie Dimension 5.** Die Raumerzeugung läuft über alle 1664 nichtorthogonalen Paarbahnen. Den total isotropen Fall gibt es bei Rang 5 nicht (Witt-Index 4). Genau ein Kandidatenraum erreicht die Prüfstufe: der Raum der bezüglich einer Punktspiegelung der Stellen ungeraden Formen, mit 384 Permutationsrichtungen. Ihn streicht die Regel der gewichteten Summen (G) schon allein; Differenzregel (D) und (S) allein streichen ihn nicht (korrigiert nach [Gegenlese Dot](GEGENLESE_RANG5_DDMAX_DOT.md), Nachtrag 312, siehe §5.1). Es gibt **keinen Überlebenden**.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| (W) Ab Rang 5 enthält jeder aktive Spann ein nichtorthogonales aktives Paar | H (Witt-Index) | p = 11; allgemein ab Rang (p−1)/2 |
| (B⁺) Starke Breite: Für jedes D und jede Auswertung φ auf U, die kein Vielfaches von D ist, nimmt φ auf dem D-normierten aktiven Träger mindestens 7 Werte an | H aus Astras Breitenlemma (Rédei, L) | jeder Rang |
| (F) Forderungslemma: Ein nichtorthogonales aktives Paar stellt 550 Forderungen (55 Normierungen × 10 Punkte seiner Geraden). Jede muss ein aktives Paar aus derselben Gruppe modulo L erfüllen; dafür gilt eine geschlossene Formel | H; Formel R (660 000/660 000 gegen direkte Vektorrechnung) | p = 11, jeder Rang |
| **Kein aktiver Spann der Dimension 5** | Vollständigkeit der Erzeugung H (§3); Erzeugung und Prüfung R (`rang5.c`); einziger Kandidatenraum unabhängig nachgeprüft R (`pruefe_raeume.py`) | p = 11, alle Halbkreuzkomplemente in H |
| Rang-4-Gegenprobe mit den Masken aus (F): 0 Kandidatenräume über alle 1664 nichtorthogonalen Anker (2 min) | R | bestätigt Astras Fall 4.2 mit anderer Erzeugung; der total isotrope Rang-4-Fall ist **nicht** gegengeprüft |
| Rangunabhängig: Für 728 der 1664 nichtorthogonalen Typen ist eine Ankerforderung durch kein Kandidatenpaar erfüllbar. Kein Typ über 1219 ist kleinstes nichtorthogonales aktives Paar | R | jedes aktive System mit nichtorthogonalem Paar, also jeder Rang ≥ 5 |
| Periodenraum der doppelten Punktierung jeder gruppenaffinen Hülle eines (13, 11⁹, 5)₁₁-Codes: 1 ≤ dim V ≤ 4 | Folgerung; Eingänge Dot (Rang ≤ 3 ⇒ linear, lineares F ausgeschlossen) L | p = 11 |

Damit bleibt im Halbkreuzproblem bei 11 für ein nichtlineares Komplement nur **6 ≤ r ≤ 9**. Mit derselben Erzeugung wäre Rang 6 nicht machbar: Die Hochrechnung ergibt ≈ 8·10¹⁰ Raumprüfungen (§7). Der Zielcode bleibt offen.

## 1. Rahmen

Bezeichnungen wie bei [Astra](MDS_OBERE_KANTE_P11_ASTRA.md) §1–3. H = {x ∈ F₁₁¹¹ : Σx = 0}, F ein Komplement des Halbkreuzes in H. Eine aktive Frequenz ist eine Permutationsrichtung in W = (summenfreie Formen)/Konstanten, dim W = 9. A ist die Menge der aktiven projektiven Punkte, U = ⟨A⟩, r = dim U, V = U^⊥ ⊆ H, dim V = 10 − r. Gegenlese der Eingänge: [Gegenlese Opus](GEGENLESE_P11_NACHBARN_OPUS.md), Teil 1 (A).

Verwendet werden aus Astra §2–3 (dort gegengelesen, H):
- das Breitenlemma: B(v) ist einelementig oder hat ≥ (p+3)/2 = 7 Elemente;
- (S): Jeder Nichtpermutationspunkt auf der Geraden eines aktiven Paares liegt auf der Geraden eines zweiten aktiven Paares;
- die Differenzregel: x_D − y_D hat ≥ 2 geordnete Darstellungen;
- die gewichteten Summen: (1−t)x_D + t·y_D außerhalb P_D hat ≥ 2 geordnete Darstellungen mit demselben t, bei t = 1/2 mindestens 3.

Die Symmetrien sind dieselben wie bei Astra §4: Stellenpermutationen, Wertaffinitäten, Galois. Die Paarbahnen werden wie bei Astra nach dem kleinsten lexikographischen Code nummeriert: **1836 Bahnen, 172 orthogonal, 1664 nichtorthogonal** (R, Union-Find mit Erzeugern i ↦ i+1, i ↦ 2i, Inversion; dieselbe Nummerierung wie `rank.cpp`, siehe Gegenlese). Jede Permutation ist isotrop, denn Σi² = 385 ≡ 0.

## 2. Drei Werkzeuge

### 2.1 (W) Witt-Index

**Lemma W.** Ist r ≥ 5, so enthält A zwei nichtorthogonale Punkte.

*Beweis (H).* Die Form ⟨λ, μ⟩ = Σλᵢμᵢ ist auf W wohldefiniert. Auf dem summenfreien Raum S₀ (dim 10) ist ihr Radikal S₀ ∩ S₀^⊥ = S₀ ∩ ⟨𝟙⟩ = ⟨𝟙⟩, denn 𝟙·𝟙 = 11 = 0. Also ist die Form auf W = S₀/⟨𝟙⟩ nichtausgeartet, dim W = 9. Ein total isotroper Teilraum hat daher Dimension ≤ ⌊9/2⌋ = 4. Wären alle Paare in A orthogonal, so wäre U von paarweise orthogonalen isotropen Vektoren erzeugt und damit total isotrop, also r ≤ 4. ∎

Astras Fall 4.1 entfällt also bei Rang 5 ganz. Allgemein: dim W = p − 2, Witt-Index ≤ (p−3)/2.

### 2.2 (B⁺) Starke Breite

**Lemma B⁺.** Sei D = e_b − e_a und A_D = {λ/λ(D) : [λ] ∈ A}. Jede lineare Form φ auf U, die kein Vielfaches von D|_U ist, nimmt auf A_D mindestens 7 Werte an.

*Beweis (H).* Jede Form auf U ist Auswertung an einem v ∈ H, denn H paart perfekt mit F₁₁¹¹/Konstanten. Nach dem Breitenlemma ist B(v) einelementig oder hat ≥ 7 Elemente. Ist B(v) = {m}, so verschwindet v − mD auf A, also auf U = ⟨A⟩, und φ = m·D|_U. ∎

Folgerungen: (i) |A| ≥ 10, denn vier unabhängige aktive Punkte spannen eine Hyperebene, außerhalb liegen ≥ 6. (ii) Jeder aktive Punkt hat ≥ 9 aktive Partner. (iii) Für jede Menge S ⊇ A und jedes solche φ hat φ(S_D) ≥ 7 Werte. Das prüft `full_breadth` für alle 55 D und alle (11^(r−1) − 1)/10 Formen modulo D und Skalierung, also 1464 je D bei r = 5. Astras Test benutzt nur v = e_j − e_a.

### 2.3 (F) Forderungslemma

Sei (X, y) ein nichtorthogonales aktives Paar und L = ⟨X, y⟩. Auf L liegen nur X und y als Permutationen, denn (X+ty)·(X+ty) = 2t(X·y) ≠ 0 (Astra §4.2). Jede Permutation z ∉ L hat eine eindeutige Zerlegung

  z = α·(q + rX + sy),  q = normierter Vertreter von z modulo L (Gruppe von z).

Ein Paar (u, v) derselben Gruppe mit Parametern (r₁, s₁), (r₂, s₂), r₁ ≠ r₂, s₁ ≠ s₂, schneidet L im Punkt m_t = [X + t·y], t = (s₁−s₂)/(r₁−r₂). Für D setze ξ = X(D), η = y(D), δ₂ = q(D) + r₂ξ + s₂η (≠ 0, denn v(D) = α₂δ₂).

**Lemma F.** (a) Für jedes D und jeden der zehn Punkte m ∈ L \ {X, y} verlangt die Differenzregel (falls m(D) = 0) bzw. die gewichtete Summe zum Gewicht σ_D(m) (falls m(D) ≠ 0) ein weiteres aktives geordnetes Paar (u, v). Dieses liegt außerhalb von L, seine Gerade schneidet L in m, und u, v liegen in derselben Gruppe modulo L. Das sind **550 Forderungen (D, m)**.
(b) Ein Paar der Gruppe q, das L in m_t schneidet, erfüllt die Forderung (D, m_t) in einer seiner beiden Ordnungen genau dann, wenn

  δ₂ = η·(s₂ − s₁)  oder  δ₂ = ξ·(r₂ − r₁).

*Beweis (H).* (a) Für m(D) ≠ 0 ist m_D = (1−σ)X_D + σy_D mit σ ≠ 0, 1. Das ist kein Punkt von P_D, denn m ist nicht isotrop. Die Regel verlangt neben (X, y) eine weitere Darstellung (1−σ)u_D + σv_D, bei σ = 1/2 neben (X, y) und (y, X). Ist u = X, so folgt v = y. Ist u = y oder v = X, so liegt der andere Punkt auf L und ist keine Permutation, außer im Fall (y, X) bei σ = 1/2. Also liegen u, v außerhalb von L, und (1−σ)u_D + σv_D ∈ L heißt: gleiche Gruppe, Gerade durch m. Für m(D) = 0 ist m = [X_D − y_D], und die Differenzregel verlangt u_D − v_D = X_D − y_D mit (u, v) ≠ (X, y); (y, X) liefert das Negative.
(b) Mit u′ = q + r₁X + s₁y, v′ = q + r₂X + s₂y, δᵢ = u′(D) bzw. v′(D):
- Fall δ₁ ≠ δ₂: Das Gewicht τ mit verschwindendem q-Anteil von (1−τ)u′/δ₁ + τv′/δ₂ ist τ = δ₂/(δ₂−δ₁). Der Punkt ist ((r₂−r₁)X + (s₂−s₁)y)/(δ₂−δ₁) = (1−σ)X/ξ + σy/η mit σ = η(s₂−s₁)/(δ₂−δ₁). Die Ordnung (u, v) passt genau bei τ = σ, also δ₂ = η(s₂−s₁). Die Ordnung (v, u) passt genau bei 1 − τ = σ, also δ₂ = ξ(r₂−r₁).
- Fall δ₁ = δ₂ = δ: Dann ist u_D − v_D = ((r₁−r₂)X + (s₁−s₂)y)/δ = μ(X_D − y_D) mit μ = ξ(r₁−r₂)/δ. Verlangt ist μ = ±1. Wegen ξ(r₁−r₂) = −η(s₁−s₂) sind das genau die beiden Gleichungen. ∎

R: `rang5 selbsttest` vergleicht die Formel mit der direkten Rechnung über alle σ, Ordnungen und Differenzen. Grundlage sind 40 zufällige Anker und je 300 Paare: **660 000 von 660 000 (Paar, D) gleich**. Außerdem wird an diesen Ankern jede Permutation über die Zerlegung zurückgerechnet.

Gegenüber Astras Zehn-Bit-Maske (Bit = Punkt m, (S)) verlangt die Maske hier dieselbe Abdeckung für jedes der 55 D mit der richtigen Skalierung. Ein Paar erfüllt im Mittel etwa ein Viertel seiner 55 Forderungen (R: 162 829 von 660 000). Jeder Punkt von L braucht daher in der Regel mehrere Deckpaare.

## 3. Raumerzeugung und ihre Vollständigkeit (wie Astra §4)

Angenommen, r = 5. Nach (W) gibt es nichtorthogonale aktive Paare. Wähle eines mit kleinster Bahnnummer k und normiere es durch eine Symmetrie zu X = id, y = Vertreter von k. Das Bild von F ist wieder ein Komplement mit demselben Rang.

1. **Kandidaten.** Jedes aktive z ∉ {X, y} erfüllt: z ⊥ X oder Bahn(X, z) ≥ k, und z ⊥ y oder Bahn(y, z) ≥ k. Ebenso hat jedes aktive Paar (u, v) mit u ̸⊥ v Bahn ≥ k (wie Astra, zusätzlich auf die Paare innerhalb der Gruppen angewandt).
2. **Masken.** Gruppen = Bilder aller Permutationen in P(W/L) ≅ PG(6, 11). Die Maske einer Gruppe ist die Menge der Forderungen aus (F), die ein Kandidatenpaar der Gruppe erfüllt. Nach (F) liegt für jede Forderung eine Gruppe mit dieser Forderung in der Ebene Π = U/L. Π ist projektiv eine Ebene, denn dim U/L = 3.
3. **Erzeugung.** Sei r₀ die Forderung mit den wenigsten Gruppen. Π enthält eine Gruppe a aus deren Pool; die Schleife läuft über alle.
   - Deckt a schon alle 550 Forderungen, bricht das Programm mit Meldung ab. Das ist im Lauf **nie** eingetreten.
   - Sonst sei r₁ die seltenste Forderung, die a nicht deckt. Π enthält eine Gruppe b aus dem Pool von r₁, b ≠ a, und damit die Gerade ab. Die Vereinigung der Masken auf den zwölf Punkten von ab hängt nur von der Geraden ab. Daher darf jede Gerade nur einmal besucht werden.
   - Deckt die Gerade alles, so ist H₀ = ⟨L, a, b⟩ eine Hyperebene von U mit dem aktiven Punkt X. Nach (B⁺) liegen ≥ 6 aktive Punkte außerhalb, alle mit demselben Bild modulo H₀. Jede Kandidatenklasse modulo H₀ mit ≥ 6 Elementen liefert einen Raum. Auch dieser Zweig ist im Lauf **nie** eingetreten.
   - Sonst sei r₂ die seltenste noch fehlende Forderung. Jede Gruppe auf ab verfehlt r₂. Π enthält also eine Gruppe c aus dem Pool von r₂ außerhalb von ab, und Π = ⟨a, b, c⟩. Geprüft wird, ob die Masken der 121 übrigen Punkte von Π die Lücke schließen. Nur dann ist U = ⟨L, Π⟩ ein Kandidatenraum.
4. **Prüfung.** P = alle Permutationen von U, nicht nur Kandidaten. Ecken sind X, y und die Kandidaten in U; Anfangspaare sind die zulässigen Paare aus 1. Gemeinsamer Fixpunkt:
   - Differenzregel und gewichtete Summen (alle 55 D, t = 2…10, Ausnahme w ∈ P_D);
   - (S) bis zum Fixpunkt;
   - Ecken mit < 9 Partnern fallen (Folgerung ii).
   - Fällt X, y oder das Paar (X, y), ist der Raum erledigt.

   Danach müssen die Überlebenden Rang 5 haben und (B⁺) erfüllen. Jede Regel ist notwendig. Mit Zählern über überlebende Paare wird induktiv kein aktives Paar gestrichen (Astra §3, Gegenlese).

Damit ist jeder mögliche aktive Spann vom Rang 5 bis auf die Symmetrien in der Erzeugung enthalten, und jeder erzeugte Raum ist vollständig geprüft. Mehrfachbesuche werden über kanonische Stufenformen (Ebenen) und Geraden ausgeschlossen. Die Kandidatenauswahl schwächt keinen Test, denn P bleibt die volle Permutationsmenge.

## 4. Größenabschätzung vor der Rechnung

Kosten fallen in der Erzeugung an (Ebenenprüfungen mit je 121 Tabellenzugriffen). Die Prüfung ist wegen der seltenen Kandidatenräume vernachlässigbar. Zuerst liefen 14 Einzelanker (`rang5 schaetz`, nur Erzeugung), dann jede 40. nichtorthogonale Bahn (`rang5 stichprobe 40`, 42 Anker). Zeiten auf einem Kern (Intel Xeon 2,6 GHz):

| Anker k | 1 | 2 | 3 | 5 | 10 | 31 | 50 | 100 | 200 | 400 | 600 | 900 | 1835 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Zeit [s] | 6,4 | 29,5 | 51,8 | 26,0 | 31,6 | 19,9 | 20,5 | 5,9 | 1,8 | 0,8 | 0,11 | 0,08 | 0,06 |
| Ebenenprüfungen | 0,88 M | 5,7 M | 6,7 M | 5,3 M | 6,9 M | 3,0 M | 6,1 M | 1,4 M | 0,53 M | 0,25 M | 11 700 | 100 | 0 |

**Hochrechnung aus der Stichprobe:** 2 818 CPU-s ≈ 0,8 CPU-Stunden, 5,66·10⁸ Ebenenprüfungen, 0 Kandidatenräume in der Stichprobe. Das liegt weit unter der Abbruchgrenze von 8 CPU-Stunden auf zwei Kernen, also lief die volle Rechnung. Im maßgeblichen Lauf (`run_all.sh`, gcc -O2, zwei Prozesse) waren es **2 809 CPU-s** und **5,89·10⁸** Ebenenprüfungen. Hochrechnung und Lauf stimmen also auf 1 % überein. Ein Vorlauf mit `-march=native` neben anderen Prozessen brauchte 3 235 CPU-s. Die Einzelzeiten der teuren Anker k ≤ 100 schwanken stark (20–70 s). Arbeitsspeicher etwa 0,2 GB je Prozess.

## 5. Rechnung und Ergebnis

`run_all.sh` rechnet alle 1664 nichtorthogonalen Anker in zwei Prozessen (ungerade und gerade k). Summen über alle Anker, R:

| Größe | Wert |
|---|---:|
| Anker (nichtorthogonale Paarbahnen) | 1664 |
| davon ohne erfüllbare Forderung (kleinster Pool 0) | 728 |
| maskierte Gruppen (Summe über Anker) | 9 145 359 |
| besuchte Geraden ab | 4 264 436 |
| Ebenenprüfungen ⟨a, b, c⟩ | 589 116 960 |
| Gruppen mit voller Maske / Geraden mit voller Abdeckung | 0 / 0 |
| Kandidatenräume (volle Abdeckung aller 550 Forderungen) | **1** (Anker 3) |
| davon im Fixpunkt gefallen / überlebend | 1 / **0** |

`run_all.sh` brauchte insgesamt 2 245 s Wandzeit (37 min), davon 2 809 CPU-s für den Rang-5-Teil auf zwei Prozessen. Die Werte des maßgeblichen Laufs stehen in [`laufzeit.txt`](../../scripts/fernziel/mds_obere_kante_p11_rang5/laufzeit.txt).

### 5.1 Der einzige Kandidatenraum, einzeln untersucht

Anker 3: X = id, y = (0,1,2,3,4,5,6,8,7,10,9). Der Raum U hat **384 Permutationsrichtungen**, davon 374 Kandidaten.

- **Struktur (R, `analyse_raeume.py`):** U = {λ : λ(i) + λ(6−i) = 2λ(3)}, die bezüglich der Punktspiegelung i ↦ 6 − i der Stellen ungeraden Formen. Bis auf eine Stellenverschiebung ist das U_odd = {λ(i) + λ(−i) = 2λ(0)}, dim = 6 − 1 = 5. Seine Permutationen sind genau die „vorzeichenbehafteten Permutationen“ π(−i) = −π(i) (nach Normierung π(0) = 0): 2⁵·5! = 3840 Stück, projektiv 384. Der Stabilisator in S₁₁ hat Ordnung **3840** = |B₅| (Hyperoktaedergruppe auf den fünf Paaren {i, 6−i}, ein Fixpunkt). Bis auf Symmetrie gibt es nur einen solchen Raum, denn alle Involutionen mit genau einem Fixpunkt sind konjugiert.
- **Warum er nur bei Anker 3 erscheint:** Unter seinen Permutationen gibt es auch nichtorthogonale Paare vom Typ 1 (R). Als Anker vom Typ 1 deckt er die 550 Forderungen aber nicht: Der Anker-1-Lauf erzeugt keinen Raum. Als Anker vom Typ 3 deckt er sie. Dabei fallen die zehn Permutationen als Kandidaten weg, die mit X oder y ein Paar vom Typ 1 oder 2 bilden.
- **Prüfung (R, beide Programme):** Fixpunkt aller Regeln: Der Anker fällt. `pruefe_raeume.py` (unabhängig, Python) zählt alle Permutationen über 11⁵ Koeffizienten nach (384, Liste vollständig) und kommt zum selben Ergebnis: „Anker fällt“.
- **Einzelregeln (korrigiert, Nachtrag 312).** Die ursprüngliche Fassung behauptete, jede der Regeln D, G, S streiche den Anker schon allein. Das war falsch. In `rang5.c` (alte Z. 331–334) stand die Löschschleife für Ecken mit Grad < 9 außerhalb des Blocks `if (rule_k)`. Ohne `K` war `deg` überall 0, und jeder Einzelregellauf löschte alle Ecken, unabhängig von der Regel. Gefunden hat das Dot ([Gegenlese](GEGENLESE_RANG5_DDMAX_DOT.md), A.4). Jetzt stehen Gradberechnung und Löschung im selben Block. Die Neurechnung (`run_all.sh`, Abschnitt 7; R) bestätigt Dots unabhängige Rechnung genau:

  | Regeln | Ergebnis am Raum von Anker 3 |
  |---|---|
  | D allein | Anker bleibt, Fixpunkt mit 68 741 Restpaaren |
  | G allein | **Anker fällt** |
  | S allein | Anker bleibt, Fixpunkt mit 68 841 Restpaaren (keine Streichung) |
  | D, S und Grad (ohne G) | Anker bleibt, 68 741 Restpaare |
  | alle (D, G, S, Grad) | Anker fällt |

  Der Ausschluss hängt also an G allein. G ist eine notwendige Regel, das Hauptergebnis bleibt. Falsch war nur die behauptete dreifache Absicherung. Der gemeinsame Lauf setzt `rule_k = 1` und war vom Fehler nicht betroffen: Die Abschnitte 0–6 der neuen Referenzausgabe sind byteweise gleich der alten.

Der ungerade Raum ist der natürliche Rang-5-Kandidat mit sehr großer Symmetrie. Er besteht die Abdeckung aller 550 Forderungen des Ankers, scheitert aber an der Iteration der gewichteten Summen.

## 6. Kontrollen

| Kontrolle | Ergebnis | Belegart |
|---|---|---|
| Selbsttest Zerlegung z = α(q + rX + sy), 40 Anker × alle Permutationen | alle richtig | R |
| Selbsttest Forderungsformel (F b) gegen direkte Rechnung | 660 000/660 000 | R |
| Gepflanzt, Rang 5: Forderungsmenge := Vereinigung der Masken einer zufälligen Ebene; die Suche muss sie treffen | Anker 600: 20/20, Anker 300: 4/4 direkt gefunden | R |
| Gepflanzt, Zweig „Gerade deckt alles“ (Forderungen := Vereinigung über eine Gerade) | 10/10 über diesen Zweig erreicht | R |
| Gepflanzt, Zweig „Gruppe deckt alles“ (Forderungen := Maske einer Gruppe), Rang 5 und Rang 4 | 10/10 bzw. 10/10 | R |
| Gepflanzt, Rang 4 (Gerade) | Anker 31: 30/30, Anker 3: 10/10 | R |
| Rang-4-Gegenprobe (`rang5 rang4`) über alle 1664 nichtorthogonalen Anker | 0 Kandidatenräume, also auch Astras zwei (S)-Überlebende ausgeschlossen. Mit der Gegenlese übereinstimmend: Diese fallen an Differenzen und gewichteten Summen. | R |
| Unabhängige Nachprüfung aller Kandidatenräume (`pruefe_raeume.py`): eigene Bahnformel, eigene Permutationszählung, eigener Fixpunkt, eigene Breite | 1/1 gleich („Anker fällt“) | R |

Die gepflanzten Kontrollen prüfen die Suchlogik (seltenste Forderung, Gerade, Ebene, Zweige) gegen bekannte Treffer. Die Zweige „volle Gerade“ und „volle Gruppe“ werden im Kontrollmodus nur bis zur Verzweigung verfolgt; ihre Fortsetzung über (B⁺) ist Handargument und kam im echten Lauf nicht vor.

## 7. Einordnung

### 7.1 Periodenraum

Mit Astra (r ≠ 4, B) und diesem Bericht (r ≠ 5) bleibt für ein nichtlineares Komplement 6 ≤ r ≤ 9. Rang ≤ 3 erzwingt lineares F (Dot, Halbkreuz §2), und lineares F mit zwei Erweiterungen ist ausgeschlossen (Dot, Nr. 408 §1.2); beides **L**, von mir nicht gegengelesen. Es folgt **dim V = 10 − r ∈ {1, 2, 3, 4}**, also: Jede gruppenaffine Hülle eines (13, 11⁹, 5)₁₁-Codes hat in ihren Summenkarten einen Periodenraum der doppelten Punktierung mit **dim V ≤ 4**. Die Untergrenze dim V ≥ 1 gilt stets, denn 𝟙 ∈ V. Für den Code selbst folgt daraus kein Ausschluss. Ohne gruppenaffine Hülle fehlt der Summenraum ganz (Astra, Hürde).

### 7.2 Ränge 6–9

1. **Was rangunabhängig trägt.** (W) gilt für jeden Rang ≥ 5, (B⁺) und (F) für jeden Rang. Insbesondere gilt die Pool-0-Aussage für jedes aktive System mit nichtorthogonalem Paar, also jeden Rang ≥ 5 (R): Bei 728 Typen ist eine Ankerforderung durch kein Kandidatenpaar erfüllbar. Das kleinste nichtorthogonale aktive Paar hat einen der übrigen 936 Typen, alle ≤ 1219.
2. **Kosten derselben Erzeugung bei Rang 6 (R, Hochrechnung).** U/L ist dann ein projektiver Raum der Dimension 3, und eine vierte Gruppe d kommt hinzu. Die Stichprobe (jede 40. Bahn, jede 64. Ebene, Pool der seltensten noch fehlenden Forderung) ergibt **≈ 8·10¹⁰ Räume ⟨a, b, c, d⟩** mit je 1210 neuen Punkten, also grob 10¹⁴ Tabellenzugriffe oder einige hundert CPU-Stunden. Das ist nicht machbar.
3. **Vorschlag für Rang 6 und 7 (Vermutung, nicht gerechnet).** Statt über Gruppen über das **Paar** (u, v) verzweigen, das die seltenste Forderung erfüllt. Pools in der Größenordnung 10²–10³ je Anker geben ≈ 10⁵–10⁶ Rahmen {X, y, u, v} (Vierpunkt in einer Ebene). Dann sind sechs aktive Paare bekannt, mit zusammen 6 × 550 Forderungen. Die nächste Stufe gruppiert modulo π = ⟨X, y, u⟩ (Quotient P⁵) mit 3300-Bit-Masken. Bei Rang 6 ist U/π eine Ebene, bei Rang 7 ein Raum. Je Rahmen kostet das Gruppieren ≈ 20 ms, insgesamt also Stunden. Ob die Masken dann so selten decken wie bei Rang 5, ist offen.
4. **Ränge 8 und 9 dual (Vermutung).** Über die Form gilt U^⊥ ∩ W ≅ V/⟨𝟙⟩, dim 9 − r. Bei r = 8 ist U = w^⊥ für einen Punkt w ∈ P(W): A liegt in den rund 33 000 zu w orthogonalen Permutationen, w nur bis auf Symmetrie. Bei r = 9 ist U = W und die Erzeugung entfällt. Dann müsste ein Argument die Regeln auf allen Permutationen tragen, etwa der Forderungsfixpunkt über alle Anker gleichzeitig. Die 728 unerfüllbaren Typen sind ein Anfang dafür.

## 8. Reproduktion

```bash
cd scripts/fernziel/mds_obere_kante_p11_rang5
sha256sum -c SHA256SUMS
bash run_all.sh        # schreibt ausgabe.neu (ohne Zeiten) und laufzeit.neu, vergleicht mit ausgabe.txt
```

C99 (gnu99) und Python 3, nur Standardbibliotheken, kein Solver, kein Zufall außer festen Seeds (Selbsttest 20261227, Kontrollen 1–7). Die Ausgabe ist deterministisch und enthält keine Zeiten. Die Wandzeit steht in `laufzeit.txt`. Ein zweiter vollständiger Lauf (46 min Wandzeit, 3 608 CPU-s im Rang-5-Teil) war byteweise identisch mit der ursprünglichen `ausgabe.txt` (SHA-256 `7f31bf35…`). **Nachtrag 312:** Nach der Korrektur von `rang5.c` lief `run_all.sh` am 27.12.2026 neu (43 min Wandzeit, 3 278 CPU-s im Rang-5-Teil, Xeon 2,8 GHz). Die Abschnitte 0–6 sind byteweise gleich, Abschnitt 7 ist korrigiert (§5.1). Neue SHA-256 von `ausgabe.txt` in `SHA256SUMS`. `ausgabe.neu` und `laufzeit.neu` werden nicht eingecheckt. Für jeden Anker stehen in `ausgabe.txt` alle Zähler. Einzelanker: `rang5 anker k`, nur Erzeugung: `rang5 schaetz k`, Hochrechnung: `rang5 stichprobe 40`.

## 9. Offene Punkte für die Gegenlese

1. Die Vollständigkeit (§3) ist ein Handargument über den Code (`search`, `line_full`, `plane_found`). Besonders zu prüfen: die Entdopplung der Geraden (Vereinigung nur von der Geraden abhängig) und die Kandidatenfilter auf Paaren innerhalb der Gruppen.
2. Lemma F (b) ist von Hand hergeleitet und an 660 000 Fällen gegen die direkte Regelrechnung geprüft. Lemma F (a) ist die Übersetzung von Astra §3 und sollte unabhängig nachvollzogen werden.
3. Der Witt-Schluss (W) ersetzt Astras Fall 4.1 für Rang 5 vollständig und wurde nicht gerechnet. Kurz prüfen: Nichtausgeartetheit auf W, Isotropie aller Permutationen.
4. Eingänge Dot (Rang ≤ 3, Nr. 408) sind für die Periodenfolgerung weiter L.

## HANDOVER

```text
branch: claude/laughing-keller-kd43e1
commit: siehe PR
target: MDS obere Kante p=11, Halbkreuzproblem, Rang 5
ergebnis: kein aktiver Spann der Dimension 5 (1664 nichtorth. Anker voll, total isotrop entfaellt per Witt-Index 4); 1 Kandidatenraum (ungerader Raum, 384 Perm., Stabilisator B5) faellt
folgerung: nichtlineares Komplement 6<=r<=9; dim V<=4 (bedingt auf Dot r<=3, Nr. 408, L)
live_record: keiner
run_log: unveraendert laut Auftrag (AGENTS.md verlangt Eintrag; Abweichung auf Anweisung); letzte 3: LEMMA-Z-BESTANDSAUFNAHME, GEGENLESE-BST-282-286, LEMMA-Z-ST-STERN-KORANG
gate_status: Verifier-SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, geschuetzte Pfade ohne Diff, Repro 2x byteidentisch
files: 8 neu (Bericht + rang5.c, pruefe_raeume.py, analyse_raeume.py, run_all.sh, ausgabe.txt, laufzeit.txt, SHA256SUMS) / 0 geaendert / geschuetzte Pfade: leer
deviations: RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag); Vorab-Schaetzung 2818 CPU-s, massgeblicher Lauf 2809 CPU-s (Vorlauf 3235 CPU-s); Budget: Vorlauf 27 min Wand, run_all 2x je ca. 37 min Wand (Repro-Vergleich byteweise); total isotroper Rang-4-Fall nicht gegengeprueft; Zweige volle Gerade/Gruppe im Lauf nie erreicht, nur per Kontrolle bis zur Verzweigung
unverified: Vollstaendigkeit §3 (H, Codelesung); Lemma W, B+, F(a) (H); Redei (L); Dot r<=3 und Nr. 408 (L); §7.2 Punkte 3-4 Vermutungen
repro: cd scripts/fernziel/mds_obere_kante_p11_rang5 && sha256sum -c SHA256SUMS && bash run_all.sh
sha256: 7f31bf3557a9509ddc8b81e5319c29361f53b645f017e99dba09fb8d15d5bac9 (ausgabe.txt)
decision_question: (1) Gegenlese aus anderer Modellfamilie beauftragen, danach als B eintragen? (2) Rang 6/7 ueber Paar-Rahmen mit 3300-Bit-Masken (Vorhersage: Stunden, nicht gerechnet)? (3) Rang 8/9 dual ueber w^perp?
```
