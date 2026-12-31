# Stärke 5, Ordnung 49 – gemischter André-Abschluss: nichtvolle K-Blöcke b = 15–19 (Baustein A, Teil 2)

31.12.2026 · Opus (Anthropic) · Lesestand `main @ cdc3fe9` (Merge #923, nach Merge von #923 begonnen). Außerhalb der Stufen; `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

**Ergebnis zuerst.** Alle fünf Restblöcke fallen, ohne Fallunterscheidung nach b. Hebel ist eine Außenpunkt-Schranke, nicht die Bogengeometrie des Blocks:

1. **Normmengenlemma (NM).** Ist i ein niedrig-alternativ passender Stern und liegt die K-Spanngerade ℓ_u eines Außenpunkts u nicht durch i, so ist das Bild der Baer-Teilgeraden β_u ⊂ ℓ_u (die K-Punkte von L_u) im Büschel von i genau einer der vier **nicht gewechselten** Normkreise bezüglich der Achsen von i. Das ist KQ mit zusätzlicher Normklasse.
2. **Dreizentrenschranke (DZ).** Drei niedrig-alternativ passende Blocksterne i, j, k lassen höchstens **8** Geraden ℓ (nicht durch i, j, k) zu, auf denen eine Baer-Teilgerade an allen dreien ein nicht gewechselter Kreisschnitt ist. Ausnahme ist nur die Lage **SSS**: An jeder Ecke liegen die beiden anderen auf demselben Kreis. Dort ist das Maximum 28. Zwei unabhängige Programme rechnen das vollständig.
3. **Ausschluss.** In einem K-Block mit m ≥ 10 niedrig-alternativen Sternen gibt es stets ein Nicht-SSS-Dreieck (ein Kreis trägt höchstens 8 weitere Blockpunkte). Die Außenpunkte, deren Spanngerade das Dreieck meidet, brauchen mindestens b − 4 ≥ 11 verschiedene solche Geraden. **Widerspruch für jedes b = 15, …, 19**, denn die Mindestzahlen aus 404 (11, 14, 13, 14, 14) sind alle ≥ 10.
4. **Gesättigte Lage s = 13, b = 17:** Sie ist ein Spezialfall. Alle 32 Außenpunkte meiden jedes niedrige Dreieck, also wären 16 Geraden nötig, höchstens 8 sind möglich. Es bleibt keine Restform.

Mit B20 (Nr. 456), B15-dom und der Mischtabelle aus 404 folgt bedingt: **In einem All-André-System erzwingt jeder K-Block mit b ≥ 15 volle K-Starrheit.** Die Bedingungen nennt die Tabelle.

| Nr. | Aussage | Belegart | Geltung / Eingänge |
|---|---|---|---|
| G1 | NM: β_u wird von i aus auf einen nicht gewechselten Normkreis projiziert (für jedes U, |U| = 2 und 3) | H, N (literal in F₇⁴ und F₇⁶) | Ordnung 49; André-Stern mit K-Träger als einem seiner beiden André-Träger; i ∉ ℓ_u |
| G2 | Zu zwei nicht gewechselten Kreisen an i und j gehören genau 8 Geraden mit gemeinsamem Schnitt; zusammen höchstens 128 | H, N | ij liegt in Σ_i und Σ_j, also auf keinem nicht gewechselten Kreis |
| G3 | DZ: Nicht-SSS-Dreieck ⇒ ≤ 8 gemeinsame Außengeraden; SSS ≤ 28 | N (2 unabhängige Programme), H (Normierung) | drei niedrig-alternative Zentren; zusätzlich jede Mischung mit halbierten passenden Sternen (|U| = 3): ebenfalls ≤ 8 außerhalb SSS |
| G4 | m ≥ 10 niedrig-alternative Blocksterne ⇒ es gibt ein Nicht-SSS-Dreieck | H | Bogen: jede Gerade durch einen Blockpunkt trägt ≤ 1 weiteren |
| G5 | **Satz MA19:** Ein K-Block mit 15 ≤ b ≤ 19 und mindestens 10 niedrig-alternativ passenden Sternen ist unmöglich | H/N | DD, D2-Zählung, G1–G4 |
| G6 | Nichtvolle Blöcke b = 15–19 des gemischten Falls ausgeschlossen; gesättigte Lage s = 13, b = 17 ohne Restform | H/N/Ü | Mischtabelle 404 §3.2–3.3 (C), S3⁺/B20 (Nr. 456) |
| G7 | Resttafel 410: Zeilen s = 13 und s = 14–15 fallen, sofern die beiden homogenen DL-Tests negativ enden | H, bedingt | 404/407 (C), DL-Tests (laufen, hier nicht gedoppelt) |
| G8 | Die reine Bogenbedingung (Richtungen in einer 18er-Σ-Menge) schließt nichts aus: 15 Kegelschnittpunkte über einer Σ-Menge sind sämtlich Zentren | N | Kontrolle, warum die Außenpunkte nötig sind |

H = hergeleitet, N = nachgerechnet (eigene exakte Rechnung), Ü = übernommen. Keine Fremdgegenlese. Die Programme sind eigene Neuschreibungen ohne Repo-Code als Bibliothek. Kein Lean-Lauf.

**Rechenzeit.** Abschätzung vorab: höchstens 10⁸–10⁹ Elementaroperationen, also Sekunden bis wenige Minuten. Die Symmetriereduktion (AGL(1,49) × AGL(1,49) auf den beiden Büscheln) ist eingebaut, damit nicht über alle Konfigurationen gezählt werden muss. Tatsächlich: `tri 2 2 2` 17 s, `independent` 2,5 min, alle Typmischungen zusammen etwa 6 min auf 1 Kern. Die Grenze von 2 CPU-Stunden ist weit entfernt.

## 1. Modell und Bezeichnungen [Ü]

Wie in 391/394/400/404: V = F₇⁶, 49 Zweiräume L_i, jede Dreiersumme direkt (DD). K = F₄₉ ist der gemeinsame Körper eines K-Blocks B, b = |B|. Die Punkte von B bilden einen Bogen in PG(2,K). n = 49 − b ist die Zahl der Außenpunkte. θ² = η = 3. Elemente a + bθ werden als a + 7b kodiert.

Für u ∉ B ist H_u = K·L_u ein K-Zweiraum, die Gerade ℓ_u ⊂ PG(2,K). Es gilt: u ist an i ∈ B genau dann K-gut, wenn i ∈ ℓ_u. ℓ_u enthält höchstens einen Blockpunkt (DD), und eine K-Gerade trägt höchstens zwei Außenpunkte (drei lägen in einem F₇-Vierraum). Die K-Punkte von L_u bilden eine Baer-Teilgerade β_u ⊂ ℓ_u mit 8 Punkten.

**Niedrig-alternativ passender Stern i** (404 §3.2): Die Sternspreizung S_i ist zweifach gewechselt, |U_i| = 2. Der von K induzierte reguläre Träger R_i ist ihr *kleiner* alternativer Träger mit |S_i ∩ R_i| = 18. Der dominante Träger D_i hat den Generator T_i. Er ist K-linear, nicht skalar, T_i² = ηI (KQ, Nr. 453). Seine Eigenlinien heißen die beiden **Achsen** von i, Geraden durch i in PG(2,K).

## 2. Normmengenlemma [H, N]

In K-Koordinaten von V/L_i mit T_i = diag(θ, −θ) (Eigenbasis; Skalierung beider Koordinaten frei) gilt:

* Die K-Linien sind y = zx. Die D_i-Linien außerhalb der Achsen sind die Graphen y = c·x̄, c ∈ K*. Begründung: φ(θx) = −θφ(x) erzwingt, dass φ antilinear ist.
* Die K-Linie y = zx trifft die D-Linie y = c x̄ genau dann, wenn z/c ∈ μ₈, also N(z) = N(c). Die acht K-Linien eines Normkreises und die acht D-Linien gleicher Norm sind Regulus und Gegenregulus.
* Daraus folgt S_i = Achsen ∪ {y = zx : N(z) ∈ U_i} ∪ {y = c x̄ : N(c) ∉ U_i}, also |S_i ∩ R_i| = 2 + 16 = 18.

Sei u außen und i ∉ ℓ_u. Das Bild W_u von L_u in V/L_i ist eine Komponente von S_i und keine K-Linie. Also ist W_u = {y = c x̄} mit N(c) ∉ U_i. Seine K-Punkte sind die Steigungen c·x̄/x, also der ganze Kreis N(z) = N(c). Die Projektion H_u → V/L_i ist ein K-Isomorphismus. Deshalb gilt:

> **NM.** Die Zentralprojektion von β_u aus i ist der Normkreis N = N(c) ∉ U_i bezüglich der Achsen von i.

Umgekehrt ist jeder nicht-K-lineare Zweiraum, dessen K-Punkte einen Kreis bezüglich der Achsen bilden, T_i-invariant (Transversalen eines Regulus). Die Bedingung ist also scharf. Dasselbe gilt wörtlich für halbierte passende Sterne (|U| = 3, drei nicht gewechselte Kreise).

[N] `normmengen.py` klassifiziert alle 2850 Zweiräume von F₇⁴ = K². Ergebnis: 50 K-Linien, 48 T-invariante Nicht-K-Räume, genau 48 Nicht-K-Räume mit Kreis-K-Punkten, 8 je Norm. Die Äquivalenz „T-invariant ⇔ Kreis“ gilt ausnahmslos. Alle 35 André-Spreizungen (|U| = 2, 3) partitionieren die 2400 Vektoren. Außerdem wurden 400 zufällige Hebungen nach F₇⁶ = K³ geprüft (zufällige Achsenlage g ∈ GL₂(K)). Dabei sind die K-Punkte von L_u, aus i projiziert, stets der Kreis der D-Norm.

## 3. Zwei Zentren: 8 Geraden je Kreispaar [H]

Normiere i = (1:0:0), j = (0:1:0), affine Punkte (a, b, 1). Die Richtung von i ist b, die von j ist a, die Gerade ij ist ∞. Geraden ℓ nicht durch i, j entsprechen den affinen Abbildungen a ↦ ρa + τ, ρ ≠ 0 (2352 Stück).

Weil j ∈ B, liegt ij in Σ_i = Achsen ∪ U-Kreise, also auf keinem nicht gewechselten Kreis. Für nicht gewechselte Kreise C ∋ an i und C′ an j haben ℓ ∩ C und ℓ ∩ C′ genau dann denselben Schnitt, wenn ρC′ + τ = C. Die Projektivitäten C′ → C mit ∞ ↦ ∞ bilden eine Nebenklasse des Stabilisators eines Punkts außerhalb der Baer-Teilgeraden in PGL(2,7). Dieser Stabilisator hat Ordnung 336/42 = 8. Also gibt es **genau 8 Geraden je Kreispaar** und höchstens 16·8 = 128 insgesamt. Die Rechnung bestätigt in allen Normalformen 128 Einträge. Sind beide Formen Achsenform, fallen sie auf 48 Geraden zusammen.

## 4. Dreizentrenschranke DZ [N, H]

**Normierung [H].** Der Stabilisator von (i, j) in PGL(3,49) hat Ordnung 2352² und wirkt treu als AGL(1,49) × AGL(1,49) auf den beiden Büscheln. ij ist fest, beide Büschel werden unabhängig affin umgerechnet. Eine Σ-Konfiguration (Achsen, U) mit ∞ ∈ Σ ist daher affin äquivalent zu einer von zwei Formen:

* **Achsenform:** Achsen (0, ∞).
* **Kreisform:** Achsen (−1, 0), φ(∞) = 1.

Die restliche Normskalierung erlaubt 1 ∈ U. Mitgeführt werden *alle* U ∋ 1 ohne weitere Reduktion: für |U| = 2 fünf je Form, also 10 Formen je Zentrum. Der dritte Punkt k = (a₀, b₀) durchläuft alle 17·17 Lagen mit a₀ ∈ Σ_j, b₀ ∈ Σ_i. Seine Achsen (1225 Paare) und sein U_k (15) sind frei, unter der Nebenbedingung, dass ki und kj in Σ_k liegen.

**Rechnung `tri.cpp` [N].** Für jede Gerade aus §3, die nicht durch k geht, wird der Schnitt β aus k projiziert (P, 8 Punkte). P wird als Baer-Teilgerade geprüft und ihre Involution σ_P explizit gebildet. Dann ist P genau dann ein Kreis bezüglich der Achsen {x, y} von k, wenn y = σ_P(x) gilt (21 Paare je P). Die Konstanz der Norm auf P wird zusätzlich je Fall kontrolliert. Gezählt werden verschiedene Geraden mit nicht gewechselter Klasse, maximiert über (Achsen_k, U_k). Ausgegeben wird je Dreieckskategorie: A = eine der beiden anderen Ecken liegt auf einer Achse, S = beide auf demselben Kreis, D = auf verschiedenen Kreisen.

**Gegenrechnung `independent.cpp` [N].** Sie arbeitet buchstäblich in PG(2,49) mit 3-Vektoren und Log-Tafeln. Schnitte werden als Punktmengen aller 2451 Geraden gebildet. Der Kreistest an k läuft über **alle** 1225 Achsenpaare direkt per Doppelverhältnisnorm, ohne Baer-Involution. Die Normalformen sind anders gewählt: Achsenform mit allen 15 U, Kreisform mit Achsen bei 2 und 5 und Bezug ij. Es werden 400 Formpaare und 115.600 k-Lagen gerechnet.

| Kategorie | AAA | AAS | AAD | ASS | ASD | ADD | SSD | SDD | DDD | SSS |
|---|---|---|---|---|---|---|---|---|---|---|
| max. gemeinsame Außengeraden (`tri` = `independent`) | 7 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | **28** |

Beide Programme liefern dieselben Kategorienmaxima (`run_all.sh` vergleicht sie byteweise). `tri` deckt 28.900 Dreiecksnormalformen ab. Werte über 8 treten nur in SSS auf (1.225 Fälle, Werte 17–28). Für alle Mischungen mit halbierten passenden Zentren (|U| = 3 an beliebigen Ecken; `tri 2 2 3`, `3 2 2`, `2 3 3`, `3 3 2`, `3 3 3`) ist das Maximum außerhalb SSS 6 oder 8. Für SSS liegt es bei 16–22.

**Schärfe.** 8 wird angenommen, ebenso 28 in SSS. Das sind lokale Maxima der Dreieckslage. Es ist nicht behauptet, dass sie in einem ganzen DD-System vorkommen.

## 5. Satz MA19 und Abschluss b = 15–19 [H/N]

**G4.** Liegen an einem Zentrum x alle übrigen m − 1 niedrig-alternativen Zentren auf einem einzigen Kreis, so ist m − 1 ≤ 8, denn ein Kreis hat 8 Geraden mit je ≤ 1 weiterem Blockpunkt. Bei m ≥ 10 gibt es also y, z mit Kategorie A oder D an x, und das Dreieck xyz ist nicht SSS.

**Satz MA19.** Sei 15 ≤ b ≤ 19, B ein K-Block mit m ≥ 10 niedrig-alternativ passenden Sternen. Wähle ein Nicht-SSS-Dreieck {i, j, k} unter ihnen. An jedem der drei Zentren sind die K-guten Außenpunkte Komponenten von S ∩ R neben den b − 1 Blockrichtungen, also g ≤ 18 − (b − 1) = 19 − b. Mindestens n − 3(19 − b) = 2b − 8 Außenpunkte haben eine Spanngerade, die das Dreieck meidet. Nach NM ist jede davon eine DZ-Gerade, und jede trägt höchstens zwei Außenpunkte:

| b | n | g ≤ | meidende Außenpunkte ≥ | nötige Geraden ≥ | DZ |
|---:|---:|---:|---:|---:|---:|
| 15 | 34 | 4 | 22 | 11 | 8 |
| 16 | 33 | 3 | 24 | 12 | 8 |
| 17 | 32 | 2 | 26 | 13 | 8 |
| 18 | 31 | 1 | 28 | 14 | 8 |
| 19 | 30 | 0 | 30 | 15 | 8 |

Das ist in jeder Zeile ein Widerspruch. □

**Anwendung.** Nach 404 §3.2–3.3 (C, Mischtabelle) braucht ein nichtvoller Block b = 15, 16, 17, 18, 19 mindestens 11, 14, 13, 14, 14 niedrig-alternativ passende Sterne, jeweils ≥ 10. MA19 schließt also alle nichtvollen Blöcke b = 15–19 aus. Für b = 15 werden die höchstens drei nichtpassenden Dickson-Sterne nicht benutzt. Eine Symmetriereduktion jenseits der Büschelnormierung war nicht nötig, und es ist kein b unentschieden.

**Gesättigte Lage s = 13, b = 17 (410 §2.2) [H].** Die vier hoch-passenden Sterne belegen alle 32 Außenpunkte K-gut. Die 13 niedrig-alternativen haben deshalb keinen K-guten Außenanschluss. Für jedes Dreieck der 13 meiden alle 32 Außenpunkte dessen Zentren, also wären 16 DZ-Geraden nötig. Bei 13 ≥ 10 Zentren gibt es nach G4 ein Nicht-SSS-Dreieck, und das trägt höchstens 8 solche Geraden: Widerspruch. Eine reine SSS-Lage aller 13 ist nach G4 unmöglich, weil ein Kreis höchstens 8 weitere Zentren trägt. Es bleibt **keine Restform**.

**Folgerung (bedingt) [H].**

* Mit B20 (Nr. 456) und B15-dom (404) erzwingt in einem All-André-System jeder K-Block mit b ≥ 15 volle K-Starrheit.
* In der Resttafel von 410 §2.2 fallen damit die Zeilen s = 13 und s = 14–15, sofern die beiden homogenen DL-Tests negativ enden (dort ist ein hoch-hoher Anfang mit b ≥ 15 erzwungen). Diese Tests wurden hier nicht gedoppelt.
* Offen bleibt der Bereich s = 16–30, in dem der Anfang selbst nicht erzwungen ist.

## 6. Kontrolle: Warum die Bogengeometrie allein nicht reicht [N]

Liegt ein Bogen auf einem Kegelschnitt, so ist die Projektion aus einem seiner Punkte eine Projektivität. Wählt man 15 Kegelschnittpunkte (1, t, t²) mit t aus einer Σ-Menge {0, ∞} ∪ N⁻¹{1, 2}, so liegen die 14 Richtungen an jedem Punkt in einer Σ-Menge. `arith.py` prüft das: **15 von 15 Punkten sind Zentren.** Eine H15-artige Bogenrechnung („höchstens drei Zentren“) gibt es hier also nicht. Die Schnittschranke muss über die Außenpunkte laufen. Das ist der Unterschied zur Vermutung in GEGENLESE_DICKSON_HELIUM Teil 2 Punkt 3: Die Schranke wirkt nicht auf die Blockrichtungen, sondern auf die Außen-Baer-Teilgeraden.

## 7. Was sich ergibt (V) und genaue Hürden

1. DZ ist typfrei unter den passenden André-Sternen (|U| = 2 alternativ oder |U| = 3). Bei hoch-passenden Zentren ist g bis 27 − b groß, deshalb trägt die Außenzählung nur mit niedrig-alternativen Ecken. Für Blöcke mit weniger als 10 niedrig-alternativen Sternen bleibt SSS (bis 28 Geraden) die Hürde. Eine Viererzentrenrechnung in reiner SSS-Lage wäre der nächste lokale Schritt. Für den Auftrag ist sie nicht nötig.
2. Für s = 16–30 ist nicht der Block das Problem, sondern der Anfang (MP/DL für niedrige und hohe Typen gemeinsam).
3. Eintragung (Abnahme): G1–G6 als neue Aussagen mit Belegart H/N, abhängig von 404 (C) und Nr. 453/456. G7 bleibt bedingt auf die DL-Tests.

## Reproduktion

`sh scripts/fernziel/staerke5_gemischt_andre_opus/run_all.sh` (POSIX sh, g++ C++17, python3 Standardbibliothek). Das Skript

* prüft zuerst `SHA256SUMS`,
* übersetzt `tri.cpp` und `independent.cpp`,
* rechnet `tri` für alle sechs Typmischungen sowie `independent`, `normmengen.py` und `arith.py`,
* vergleicht alles byteweise mit `ref/` (ohne Zeiten),
* gleicht die Kategorienmaxima beider Programme ab,
* bricht ab, wenn irgendeine Nicht-SSS-Kategorie 8 übersteigt.

Wandzeit 4 min 37 s (7 min CPU) auf diesem Rechner. Endausgabe `all checks OK`.
