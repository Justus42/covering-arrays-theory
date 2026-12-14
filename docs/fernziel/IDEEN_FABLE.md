# IDEEN – neue Ansätze für R1 und R2, beide Richtungen, mit Zeugenfilter (`docs/fernziel/IDEEN_FABLE.md`)

- Datum 06.12.2026, Phase Fernziel. Ausführung: Fable (Claude Code); Rechnungen durch Opus- und Sonnet-Subagenten nach schriftlicher Spezifikation, von Fable nachgerechnet (§6). Auftrag: [`AUFTRAG_IDEEN.md`](auftraege/AUFTRAG_IDEEN.md).
- Status aller Aussagen bei Abgabe: **C** (Herleitung, nicht gegengelesen). Kein Neuheitsanspruch, keine Literatursuche über das Repo hinaus. Die Tafel ([`FERNZIEL.md`](FERNZIEL.md)) ist in diesem Bericht nicht geändert.
- Nachtrag 06.12. nach der Gegenlese (Claude, [`IDEEN_FABLE_GEGENLESE_CLAUDE.md`](IDEEN_FABLE_GEGENLESE_CLAUDE.md), PR #183): RL, RL-R2 und RG (a)–(c) sind dort **B**; ZP, Zylindersumme und die Urteile der Ideen sind nicht geprüft und bleiben C bzw. D. Korrigiert ist die Kurzform von RL-R2: `(3g + 4 + o(1)) q^{t−1}` gilt für `g = o(√q)`; für jedes `q` gilt `(1 + O((g+1)/q)) (3g + 4) q^{t−1}` (§3.1). Die exakte Form (RL-R2) ist unverändert. Die vier Arrays aus `rang_grenze` sind jetzt mit beiden Verifiern geprüft (§3.3, §6).
- Skripte: [`scripts/fernziel/ideen/`](../../scripts/fernziel/ideen/), Ausgaben: [`ideen/`](ideen/).

## 0. Ergebnis

Zwölf Ideen: sechs für R1, fünf für R2, eine für beide; sechs je Richtung. Nach dem Zeugenfilter: sieben verworfen, zwei offen (keine Probe möglich), eine verworfen für die Ordnung und offen für die Konstante, zwei überlebt. Ausgearbeitet sind die beiden Überlebenden, beide in R2.

1. **R2 oben (RL, §3.1).** Der Rang-Bau mit wiederholten Labels gibt für **jedes** `q` und jede Primzahlpotenz `s ≤ q − 1` ein `CA(⌊q^{q+2} p(s)⌋; q − 1, q + 2, q)`. Mit `g` = Abstand von `q − 1` zur größten Primzahlpotenz darunter: `Δ(q−1, q+2, q) ≤ (1 + O((g+1)/q)) (3g + 4) q^{t−1}`, für `g = o(√q)` also `(3g + 4 + o(1)) q^{t−1}`. Auf der Tafel steht für allgemeines `q` bisher der Exponent `t`. Gebaut und dual verifiziert für `q = 4, 5, 6, 7`. Kein Tabellenwert unterboten.
2. **R2, Grenze der Rang-Klasse (RG, §3.2).** Jedes Array dieser Bauart, mit beliebigem `T`, `s` und beliebigen Labels, hat `Δ ≥ (q − 1) q^{t−2}`. Die Ordnung `q^{t−1}` ist für die Klasse exakt; `Δ = o(q^{t−1})` braucht einen anderen Bau. Idee 12 (Konstante 4 durch strukturierte `T`) ist damit bis auf die Konstante erledigt; die Rechnung spricht für 4 (lokale Suche endet bei `q = 3, 4` genau auf der Zylindersumme `S_min`).
3. **R2 unten (ZP, §3.4).** `q^t (q³ − V) ≤ (V + k q³) x + 2q E₂` mit dem Kreuzgehalt `E₂` der Zellen, also `Δ (1 + ω) ≥ (1 − o(1)) q^{t−1}`. Das ist ein bedingter Satz: Er gibt `Δ ≥ c q^{t−1}` für Arrays mit beschränktem `ω`. Unbedingt gibt er nichts über R2-K hinaus, weil die Rang-Arrays `ω ≈ (q − 1)/4` haben. Die Tafel ändert sich dadurch nicht.
4. **R1.** Keine der sechs R1-Ideen überlebt. Das LP über die Abstandsverteilung bleibt linear in `q` (`d_min = 46` bei `q = 41`); der Rang-Bau ohne OA-Kern hat `N = 2q³ − q²`; der ganzzahlige Bau des fraktionalen Zeugen scheitert an E5.

Abbruch im Sinn des Auftrags: Für R1 ist das Ergebnis „Tabelle plus Empfehlung“. Für R2 unten ist der Satz ZP der klare Abbruch mit Zeuge (Rang-Arrays), nicht ein Fortschritt an der Schranke.

## 1. Tabelle aller Ideen

| Nr. | Idee | Zelle | Richtung | Neuer Input | Urteil | Zeuge bzw. Grenze | Skript, Ausgabe |
|---:|---|---|---|---|---|---|---|
| 1 | LP-ATOM | R1 | unten | Delsarte auf allen Spalten, Atom `a_0 ≥ 1`, gemittelte Parität | verworfen | LP-Optimum selbst: `d_min ≤ 1,14 q` für `q = 5, …, 41` | `lp_atom.py`, [`lp_atom.txt`](ideen/lp_atom.txt) |
| 2 | ENTROPIE | R1, R2 | unten | alle Spalten gleichzeitig | verworfen | paritätsblind: Hyperoval-OA bzw. erweiterte perfekte Codes, `q = 2^h`, `Δ = 0` | – (Formel) |
| 3 | AUSTAUSCH | R1 | unten | Kardinalitätsoptimalität | offen | kein optimales Array für `q ≥ 5` bekannt, Probe nicht durchführbar | – |
| 4 | SEGRE | R1 | unten | Polynommethode | offen | keine prüfbare Schlüsselungleichung (Schnitte ohne Koordinaten) | – |
| 5 | RANG-MDS | R1 | oben | Rang-Bau ohne OA-Kern | verworfen | `N = 2q³ − q²` für `q = 3, …, 17` (zehn Werte, dual verifiziert) | `rang_mds_r1.py`, [`rang_mds_r1.txt`](ideen/rang_mds_r1.txt) |
| 6 | GRUPPEN-ARRAY | R1 | oben | kein Körper der Ordnung `q` | verworfen | `q³` teilt `N`, also `N ≥ 2q³` (alle `q`) | – (Formel) |
| 7 | BLOCKZEILEN | R1 | oben | fraktionaler Zeuge als Bauplan | verworfen | E3/E5: kein CA mit ganzem Paarüberschuss auf einer Permutation (alle ungeraden `q`) | – (Satz im Repo) |
| 8 | ZELLPROFIL | R2 | unten | Kreuzgehalt `E₂` statt Budget in `x` | überlebt als bedingter Satz ZP; unbedingt verworfen | Rang-Arrays: `ω` = 0,35–0,47; 0,72–0,89; 1,72; 5,03 für `q = 3, 5, 9, 17` | `zellprofil.py`, [`zellprofil.txt`](ideen/zellprofil.txt) |
| 9 | LINIENKONSISTENZ | R2 | unten | Kopplung benachbarter Wörter | verworfen | führt auf die Bedingung von ZP zurück, keine neue Ungleichung | – |
| 10 | RANG-LABEL | R2 | oben | Rang-Bau für alle `q` | **überlebt** (Satz RL) | gebaut `q = 4, 5, 6, 7`, 22 Arrays dual verifiziert; Formel `q ≤ 200` | `rang_label.py`, [`rang_label_formel.txt`](ideen/rang_label_formel.txt), [`rang_label_bau.txt`](ideen/rang_label_bau.txt) |
| 11 | RANG-PG | R2 | oben | Symbole = Punkte von `PG(2, s)` | verworfen (dominiert) | Ordnung `q^{t−1/2}`; auf `q = 7, 13, 21, 31, 57, 73, 91` überall schlechter als RL | `rang_label.py` (Teil `formel`) |
| 12 | KONSTANTE 4 | R2 | oben | strukturierte `T` | verworfen für die Ordnung (Satz RG), offen für die Konstante | `x ≥ (q − 1) q^{t−2}` für jedes `T`; Suche `q = 3, 4, 5, 6`: bestes `x/((q−1)q^{t−2})` = 4,00; 4,00; 6,12; 6,18 | `rang_grenze.py`, [`rang_grenze.txt`](ideen/rang_grenze.txt); `zylindersumme.py`, [`zylindersumme.txt`](ideen/zylindersumme.txt) |

## 2. Die Ideen einzeln (Phase 1) und ihr Filter (Phase 2)

Je Idee: Zelle und Richtung; Mechanismus; neuer Input gegenüber der Liste „geschlossen“ im Auftrag; bester Fall; Aufwand; dann die Probe und das Urteil.

### Idee 1: LP-ATOM (R1, unten)

- **Mechanismus.** Delsarte-LP über die Abstandsverteilung `a_i` (geordnete Zeilenpaare im Abstand `i`, durch `N`) des ganzen Arrays auf allen `k = q + 2` Spalten: `a_0 ≥ 1` (jede Zeile mit sich selbst), `Σ a_i = N`, `Σ_i a_i K_j(i) ≥ 0` für alle `j ≤ k`, dazu die Projektionsmomente `P_j = Σ_i C(k−i, j) a_i` für `j = 1, 2, 3` in den durch Überdeckung und Ganzzahligkeit erlaubten Intervallen und die über die Zeilen gemittelte Paritätsungleichung (4.1): `P_3 − C(k,3) ≥ A_q − (P_1 − kq²)/2`.
- **Neuer Input.** Positivität auf allen Spalten (`j ≥ 4`) und das Atom `a_0 ≥ 1`. Für ein Maß mit nichtnegativen Gewichten sind die Delsarte-Ungleichungen automatisch erfüllt; der fraktionale Zeuge kann also nur am Atom scheitern. (4.1) zählt `s ≠ r`, das Atom geht dort ein.
- **Bester Fall.** Eine Schranke `d ≥ c q^θ` mit `θ > 7/5`, zunächst als Zahl je `q`.
- **Aufwand.** Klein (exaktes LP mit höchstens 44 Variablen).
- **Probe.** Lauf `IDEEN-LP-ATOM` ([`lp_atom.txt`](ideen/lp_atom.txt)): exaktes LP (jede Zulässigkeit durch einen rationalen Punkt, jede Unzulässigkeit durch ein Farkas-Zertifikat belegt) für alle ungeraden `q = 3, …, 41`. Kleinstes zulässiges `d`:

| `q` | 5 | 7 | 9 | 11 | 13 | 17 | 21 | 25 | 29 | 33 | 37 | 41 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `d_min`, mit Parität (mit und ohne Atom gleich) | 3 | 5 | 8 | 10 | 12 | 17 | 22 | 27 | 32 | 37 | 42 | 46 |
| `d_min`, ohne Parität | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| zum Vergleich `⌊(9/4)^{1/5} q^{7/5}⌋` | 11 | 17 | 25 | 33 | 42 | 62 | 83 | 106 | 131 | 157 | 184 | 212 |

Bei `q = 3` ist `d_min = 3` (Atom ohne Parität: 3; Parität ohne Atom: 1). Die Nebenbedingungen C1–C4 gelten an sechs echten Arrays (Fusion `q = 3, 7`; gierig gebaute `q = 3, 5, 7, 9`), die Probe prüft also die Ungleichungen selbst. Ohne Parität ist für `q ≥ 5` die Abstandsverteilung eines hypothetischen MDS-Codes zulässig (`d = 0`).
- **Urteil: verworfen.** Zeuge ist die LP-Lösung selbst, über die ganze Familie `q = 5, …, 41`: `d_min/q` liegt zwischen 0,6 und 1,14, `d_min/q²` fällt auf 0,027. Das LP bleibt linear in `q` und liegt unter K3 und sogar unter den endlichen Werten R1b (10 bei `q = 5`, 11 bei `q = 7`). Grund: In C3 ist `Σ z² ≤ d²` erlaubt (aller Tripelüberschuss in einer Faser je Projektion); damit erfüllt schon `d ≈ √(3/2)·q` die gemittelte Parität. Das Atom ändert für `q ≥ 5` nichts. Positivität auf allen Spalten ersetzt die fehlende Kontrolle über die Konzentration nicht.

### Idee 2: ENTROPIE (R1 und R2, unten)

- **Mechanismus.** Zufällige Zeile `X`; Shearer oder Han über alle Spalten gegen die Randentropien der `t`-Projektionen, die wegen der Überdeckung fast `t log q` sind.
- **Neuer Input.** Alle Spalten gleichzeitig.
- **Bester Fall.** `Δ ≥ c q^θ` ohne Paritätsargument.
- **Aufwand.** Klein.
- **Probe und Urteil: verworfen.** Entropieungleichungen unterscheiden gerades und ungerades `q` nicht. In R1 ist für jedes `q = 2^h` der Hyperoval-OA ein `CA(q³; 3, q+2, q)`: gleichverteilte Zeile, alle Tripelprojektionen exakt gleichverteilt, `d = 0`. Jede Ungleichung, die nur Entropien von Spaltenmengen und die Überdeckung benutzt, ist dort mit `d = 0` erfüllt, über die ganze Familie `q = 2^h`. In R2 dasselbe mit den erweiterten 1-perfekten Codes bei `q = 2^h` (`t = q − 1`, `k = q + 2`, `Δ = 0`). Ohne einen Baustein, der `q` ungerade sieht, kommt nichts heraus; mit ihm ist man bei (4.1) bzw. (3.5).

### Idee 3: AUSTAUSCH (R1, unten)

- **Mechanismus.** Kardinalitätsoptimalität als Austauschargument: Wenn `j` Zeilen durch `j − 1` ersetzbar sind, ist das Array nicht optimal. Ziel wäre das Momentenziel (G) für optimale Arrays (auf zeilen- und paarminimalen ist es falsch: G4, PZ, PQ).
- **Neuer Input.** Optimalität statt Minimalität.
- **Bester Fall.** Wiederbelebung von R1-G (`θ` bis `3/2`).
- **Aufwand.** Groß und unbestimmt.
- **Probe und Urteil: offen.** Die Probe ist nicht durchführbar: `CAN(3, q+2, q)` ist nur für `q = 3` bekannt (33). Für `q ≥ 5` gibt es kein Array, dessen Optimalität belegt ist, also keinen Zeugen, an dem sich eine Austauschungleichung über eine Familie von `q` prüfen ließe. Die Tabellen-Arrays sind nicht als optimal bekannt. Eine konkrete Austauschregel, die auf den Fusion-Arrays `j` Zeilen durch `j − 1` ersetzt, wurde nicht gefunden.

### Idee 4: SEGRE (R1, unten)

- **Mechanismus.** Polynommethode wie in Segres Satz: Die `q + 2` Spalten als Punkte, ein Tangentenpolynom je Symbolschnitt, Nullstellensatz für die Zahl der Abweichungen.
- **Neuer Input.** Algebraische Struktur statt Zählen.
- **Bester Fall.** `Δ ≥ c q²` auf Primzahlen.
- **Aufwand.** Groß.
- **Probe und Urteil: offen (keine prüfbare Ungleichung).** Ein Symbolschnitt eines beliebigen CA ist ein Fast-Netz ohne Koordinaten; Segres Lemma braucht `PG(2, q)`. E3/E5 ersetzen die Koordinaten durch einen Projektor im Inzidenzraum, aber nur im Grenzfall `Ω = 0`. Eine quantitative Fassung, die sich an den Fusion-Arrays nachrechnen ließe, ist in diesem Auftrag nicht entstanden. Kein Urteil über den Weg; es fehlt die Schlüsselungleichung.

### Idee 5: RANG-MDS (R1, oben)

- **Mechanismus.** Rang-Bau ohne RS-Kern. Lesart als Code (§3.2): `K = F_s`, `L = F_{s²}`, `q = s + 1`, Symbole `L^×/K^×`, `C ⊂ L^n` ein `K`-Unterraum der Dimension 4, `n = q + 2`. `A(C)` = Wörter, die zu einem `c ∈ C ∖ {0}` passen (Nullstellen frei). `A(C)` hat Stärke 3. Wahl: `C` = `L`-linearer `[n, 2]`-MDS-Code, damit kein Codewort mehr als eine Nullstelle hat.
- **Neuer Input.** Kein OA-Kern auf `q + 1` Spalten (U5 greift nicht).
- **Bester Fall.** `N = q³ + O(q²)` für alle `q = s + 1`.
- **Aufwand.** Klein.
- **Probe und Urteil: verworfen.** Zählung: `q(s² + 1)` projektive Codewörter, davon `nq` mit genau einer Nullstelle (je `q` Wörter), der Rest ohne (je ein Wort): `N = q(s² + 1) − nq + nq² = 2q³ − q²`, also `Δ = q³ − q²`. Rechnung ([`rang_mds_r1.txt`](ideen/rang_mds_r1.txt)): für `s = 2, 3, 4, 5, 7, 8, 9, 11, 13, 16` ist `N = 2q³ − q²` exakt (zum Beispiel 225, 1377, 9537 für `q = 5, 9, 17`); alle zehn Arrays von beiden Verifiern bestätigt (Stärke 3), Negativkontrolle Exit 1. Zufällige `C` sind größer (kleinstes `N` je `s` zwischen 123 bei `q = 3` und 11073 bei `q = 17`). Grund: Schon die Codewörter ohne Nullstelle sind `≈ q³` viele, die mit einer Nullstelle geben weitere `≈ q³` Wörter. Gegen Fusion (`3q²`) und Tabelle (`5q²` bis `7q²`) dominiert.

### Idee 6: GRUPPEN-ARRAY (R1, oben)

- **Mechanismus.** Zeilen = Elemente einer Gruppe `G`, Spalte `i` = Nebenklasse nach einer Untergruppe `H_i` vom Index `q`; Überdeckung heißt `H_a H_b H_c`-Bedingungen an je drei Untergruppen. Nichtabelsche `G` der Ordnung nahe `q³`.
- **Neuer Input.** Kein Körper der Ordnung `q` nötig.
- **Bester Fall.** `N = q³ + O(q²)` für `q` ohne Körper.
- **Aufwand.** Klein.
- **Probe und Urteil: verworfen.** Jede Tripelprojektion `G → G/H_a × G/H_b × G/H_c` hat Fasern gleicher Größe `|H_a ∩ H_b ∩ H_c|`; surjektiv heißt `q³` teilt `|G|`. Also `N = q³` (ein OA, für ungerades `q` unmöglich) oder `N ≥ 2q³`. Gegen `3q²` ist das dominiert. Das Argument ist eine Formel und gilt für alle `q`.

### Idee 7: BLOCKZEILEN (R1, oben)

- **Mechanismus.** Den fraktionalen Zeugen der Methodengrenze ganzzahlig bauen: OA-artiger Hauptteil plus `≈ 4q^{3/2}` Zeilen, die ein Symbol `≈ c√q`-mal wiederholen (für `q = m²` etwa über Baer-Untergeraden).
- **Neuer Input.** Gegenüber R1-BAUPLAN (geparkt: RS-Kern plus Zusatzzeilen, Suche bei `q = 7`) kein RS-Kern, sondern Blockstruktur auf Quadraten.
- **Bester Fall.** `Δ = O(q^{3/2})`, damit wäre R1 bis auf den Exponenten `7/5` gegen `3/2` geschlossen.
- **Aufwand.** Mittel.
- **Probe und Urteil: verworfen.** Der Zeuge hat seinen ganzen Paarüberschuss auf der identischen Permutation (`(a, a)` je Spaltenpaar). Nach E3/E5 hat für kein ungerades `q ≥ 3` ein `CA(N; 3, q+2, q)` den ganzen Paarüberschuss auf einer Permutation je Spaltenpaar, gleich welches `N`. Die Grenze gilt für alle ungeraden `q`; der Bauplan ist in dieser Form nicht realisierbar. Eine Abschwächung (ein Teil des Überschusses abseits der Permutation) ist genau das Regime von R1-F (`d · P ≥ (3/2 − o(1)) q²`) und bräuchte `P → ∞`; dafür liegt kein Bau vor.

### Idee 8: ZELLPROFIL (R2, unten)

- **Mechanismus.** Die Lochschranke von R2-K nicht linear in `x` abschätzen, sondern in der Form `H_c ≤ Σ_F (a_F − 1)(b_F − 1)` stehen lassen und über die Punktierungen summieren. Die Summe ist eine Größe des vollen Arrays, der Kreuzgehalt `E₂` der Zellen.
- **Neuer Input.** Kein lineares oder konkaves Budget in `x` (M1 greift nicht), sondern eine zweite Zählgröße je Zelle.
- **Bester Fall.** `Δ ≥ c q^{t−1}`, falls `E₂ = O(q⁴ x)`.
- **Aufwand.** Klein.
- **Probe und Urteil: überlebt als bedingter Satz, als unbedingte Schranke verworfen.** Satz ZP (§3.4): `Δ (1 + ω) ≥ (1 − o(1)) q^{t−1}`. Zeuge gegen die unbedingte Fassung: Rang-Arrays, `ω ≈ (q − 1)/4` (§3.5).

### Idee 9: LINIENKONSISTENZ (R2, unten)

- **Mechanismus.** Aus R2-LOCH §7: Die `q − 1` Wörter einer Achsengeraden über einem einfach überdeckten punktierten Wort teilen sich dieselbe Kante in `G_w`. Ziel: eine Ungleichung, die die Packung „fast jedes `G_w` ein fast perfektes Matching“ ausschließt.
- **Neuer Input.** Kopplung benachbarter `w` statt Summation über einzelne `w`.
- **Bester Fall.** `Δ ≥ c q^{t−1}`.
- **Aufwand.** Mittel.
- **Probe und Urteil: verworfen (führt auf Idee 8 zurück).** Im Idealbild (`x = ε q^{t−1}`, jedes `w` hat genau eine Spalte mit `f_c ≠ 1`) ist die lokale Bilanz widerspruchsfrei: Eine volle Permutationszelle mit `m` Zeilen liefert in jeder ihrer drei Punktierungen `m(m − 1)` doppelt überdeckte Wörter für `m − 1` Überschuss; jedes doppelt überdeckte punktierte Wort bedient entlang seiner Geraden `q − 2` Lochwörter anderer Spalten. Die Zählung entlang der Geraden gibt genau die Bilanz `Σ_c H_c ≈ Σ_c #{f_c ≥ 2}` und damit die Bedingung `E₂ ≥ (1/2 − o(1)) q^{t+2}` aus ZP, nichts darüber hinaus. Formel in `q`; Zeuge im Sinn einer Gegenkonstruktion gibt es nicht, aber auch keine neue Ungleichung.

### Idee 10: RANG-LABEL (R2, oben)

- **Mechanismus.** Rang-Bau über `F_s` mit `s + 1 < q`: mehrere Symbole je Punkt von `PG(1, s)` (O6, dort für `r = 2`), jetzt mit `r = 3`.
- **Neuer Input.** Alle `q`, nicht nur `q = 2^h + 1`.
- **Bester Fall.** `Δ ≤ C q^{t−1}` für alle `q` mit beschränktem Abstand zur nächsten Primzahlpotenz darunter.
- **Aufwand.** Klein.
- **Probe und Urteil: überlebt.** Satz RL, Folgerung RL-R2 (§3.1): `Δ ≤ (1 + O((g+1)/q)) (3g + 4) q^{t−1}`. Gebaut und dual verifiziert für `q = 4, 5, 6, 7` (§3.3). Grenze: Satz RG (§3.2).

### Idee 11: RANG-PG (R2, oben)

- **Mechanismus.** Symbole = Punkte von `PG(m − 1, s)`, `q = (s^m − 1)/(s − 1)`, `T_i : K^m → K^D`, `D = t + mr − 1`; Überdeckung wie RA1 (`mr > D − t`).
- **Neuer Input.** Weitere `q` (`7, 13, 21, 31, 57, 73, 91, …` für `m = 3`).
- **Bester Fall.** `Δ ≤ C q^{t−1}` auf diesen `q`.
- **Aufwand.** Klein.
- **Probe und Urteil: verworfen (dominiert).** `p ≈ s^{−(m−1)r}` und `q^r/s^{(m−1)r} ≈ (1 + 1/s)^r`, also `Δ ≈ (r + 1) q^t/s ≈ 4 q^{t − 1/(m−1)}`: für `m = 3` die Ordnung `q^{t−1/2}`. RL gibt auf denselben `q` die Ordnung `(3g + 4) q^{t−1}`. Rechnung ([`rang_label_formel.txt`](ideen/rang_label_formel.txt)): Auf `q = 7, 13, 21, 31, 57, 73, 91` ist der Wert der Ebenen-Variante `x/q^{t−1} = 67,1; 45,7; 42,3; 42,9; 47,7; 50,8; 54,2`, der von RL `17,0; 10,6; 8,9; 8,2; 15,3; 7,5; 7,4`. RL ist überall kleiner.

### Idee 12: KONSTANTE 4 (R2, oben)

- **Mechanismus.** Strukturierte statt zufälliger `T` im Rang-Bau, um unter `(4 + o(1)) q^{t−1}` zu kommen, im besten Fall unter die Ordnung `q^{t−1}`.
- **Neuer Input.** Wahl von `T`.
- **Bester Fall.** `Δ = o(q^{t−1})` auf `q = 2^h + 1`.
- **Aufwand.** Mittel.
- **Probe und Urteil: verworfen für die Ordnung, offen für die Konstante.** Satz RG (§3.2): Jedes `T` hat `x ≥ (q − 1) q^{t−2}`. Offen bleibt die Konstante zwischen 1 und 4; für `T` mit kleinen Überlappungen zwischen 3 und 4. Rechnung in §3.3: Die lokale Suche über `T` endet bei `q = 3` und `q = 4` in allen vier Läufen bei `|A_T| = 17` bzw. `112`. Das ist genau die Zylindersumme `S_min` (§3.2), in Einheiten `(q−1) q^{t−2}` der Wert 4,00. Bei `q = 5` endet sie bei 1237 (`S_min = 1265`, Tabelle 825), bei `q = 6` bei 14446 (nicht konvergiert). Die Rechnung spricht für die Konstante 4 in der Klasse; darunter kommt man nur über Überlappungen von Zylindern (2 % bei `q = 5`).

**Nicht als Idee gezählt.** Fusion von einer Primzahlpotenz `Q = q + c` aus gibt in R1 `Δ ≈ 3c q²`; das ist bekannt (Tabelle `q = 23`: `25³ − 13`). Die Gegenfrage „ist in R1 `q²` die wahre Ordnung?“ hat in diesem Auftrag keinen neuen Ansatz bekommen; der einzige Hebel in der Richtung bleibt R1-F (`d · P ≥ (3/2 − o(1)) q²`).

## 3. Ausarbeitung der Überlebenden (Phase 3)

Alles in diesem Abschnitt hat Status C. Notation der Rang-Konstruktion wie in [RA1](R3_RANG_ALLGEMEIN.md): `s` Primzahlpotenz, `K = F_s`, `PG(1, s)` die `s + 1` Punkte von `K²` mit Vertretern `u_P ≠ 0`; `t ≥ 0`, `r ≥ 1`, `n = t + r`, `D = t + 2r − 1`; `T = (T_1, …, T_n)` beliebige lineare Abbildungen `K² → K^D`; `A_T = {b ∈ PG(1,s)^n : Rang(T_1 u_{b_1}, …, T_n u_{b_n}) < n}`. RA1: `A_T` ist für jedes `T` ein CA der Stärke `t`. RA2: Für gleichverteiltes `T` ist `E|A_T| = (s+1)^n p` mit `p = p(s, t, r) = 1 − ∏_{h=r}^{t+2r−1} (1 − s^{−h})`.

### 3.1 Oben, R2: Rang-Bau mit wiederholten Labels (RL)

Der Mechanismus steht für `r = 2` in [O6](R3_OBEN.md) (dort nur qualitativ, `γ(q) → 0`). Hier wird er für beliebiges `r` mit der exakten Größe aufgeschrieben und für R2 (`r = 3`) ausgewertet.

**Satz RL.** Seien `q ≥ 3`, `t ≥ 0`, `r ≥ 1` ganz und `s ≤ q − 1` eine Primzahlpotenz. Dann

`CAN(t, t + r, q) ≤ B(q, s, t, r) := ⌊ q^{t+r} · p(s, t, r) ⌋`.

*Beweis.* Sei `Q` eine Menge mit `q` Symbolen und `π : Q → PG(1, s)` surjektiv (möglich wegen `q ≥ s + 1`). Für `a ∈ Q^n` sei `π(a) = (π(a_1), …, π(a_n))`. Setze `A_T^π = {a ∈ Q^n : π(a) ∈ A_T}`.

*Überdeckung.* Gegeben `t` Spalten `F` und Symbole `(a_i)_{i ∈ F}`. Nach RA1 gibt es `b ∈ A_T` mit `b_i = π(a_i)` für `i ∈ F`. Wähle für `i ∉ F` ein `a_i ∈ π^{−1}(b_i)`; das Urbild ist nicht leer. Dann ist `a ∈ A_T^π` und setzt die Vorgabe fort. Das gilt für jedes `T`.

*Größe.* Für ein festes `a ∈ Q^n` und gleichverteiltes `T` sind die Vektoren `T_i u_{π(a_i)}` unabhängig und gleichverteilt in `K^D` (Beweis von RA2; er benutzt nur `u ≠ 0` und die Unabhängigkeit der `T_i`). Also `P(a ∈ A_T^π) = p` und `E|A_T^π| = q^n p`. Ein `T` hat `|A_T^π| ≤ q^n p`, und `|A_T^π|` ist ganz. ∎

**Folgerung RL-R2.** Sei `q ≥ 3`, `t = q − 1`, `r = 3`, `s` die größte Primzahlpotenz `≤ q − 1`, `g = q − 1 − s` und `y = (g + 1)/s`, also `q = s(1 + y)`. Mit `p ≤ s^{−3} · s/(s − 1)` (RA3) gilt

`Δ(q − 1, q + 2, q) ≤ q^t · [ (1 + y)³ · s/(s − 1) − 1 ]`.  (RL-R2)

Die Klammer ist `(3g + 4)/s · (1 + O((g+1)/s))` (wegen `s ≥ q/2` ist `y ≤ 1`), also für jedes `q`

`Δ(q − 1, q + 2, q) ≤ (1 + O((g+1)/q)) (3g + 4) q^{t−1}`,

und für `g = o(√q)`, insbesondere für beschränktes `g`, `Δ(q − 1, q + 2, q) ≤ (3g + 4 + o(1)) q^{t−1}`. Die rechte Seite von (RL-R2) liegt um mindestens `6(g+1)²/s` Einheiten `q^{t−1}` über `3g + 4`; für `g ≥ c√q` folgt die Form `3g + 4 + o(1)` aus (RL-R2) deshalb nicht (Beispiel `q = 121`, `g = 7`: 28,89 gegen `3g + 4 = 25`, §3.3).

*Beweis.* `B − q^t ≤ q^{t+3} s^{−3} s/(s−1) − q^t = q^t [(q/s)³ s/(s−1) − 1]`. Entwickeln: `(1 + y)³ = 1 + 3y + 3y² + y³`, `s/(s−1) = 1 + 1/(s−1)`; der lineare Teil ist `3y + 1/(s−1) = (3g + 4)/s + O(s^{−2})`, der Rest ist `3y² + y³ + O(y/s) = O(y) · (3g + 4)/s`, und `q^t/s = q^{t−1}(1 + y)`. Ausmultipliziert: `Δ/q^{t−1} ≤ 3(g+1)(1+y)(1 + y + y²/3) + (1+y)⁴ s/(s−1)`. ∎

Für `g = 0` (`q = s + 1`) ist das RA4 mit der Konstante 4. Für jedes `q` mit beschränktem `g` (zum Beispiel `q − 1` oder `q − 2` Primzahlpotenz) ist die Ordnung `q^{t−1}`. Für alle `q` folgt mit jeder Lückenschranke `g ≤ G(q)` die Ordnung `G(q) q^{t−1}`; mit dem Exponenten `0,525`, den die Tafel bei R1 schon benutzt (`O(q^{2,525})`), ist das `O(q^{t−0,475})`. Auf der Tafel steht für allgemeines `q` bisher der Exponent `t`. Gegen LIN-2D auf Quadraten (`Δ ≤ q^{t−1/2}`) ist RL-R2 asymptotisch genau dann besser, wenn `3g + 4 < √q`. Endliche Werte: §3.3.

Nicht behauptet: ein Tabellenwert. Bei `q = 7` (`s = 5`) ist `B − q^t` etwa das Fünffache des Tabellenwerts (§3.3). Die Aussage ist eine Existenzaussage über `T`; die gebauten Arrays in §3.3 sind Stichproben, kein Minimum.

**Warum `3g`, und warum Labels von unten.** Im Label-Array liegt über jedem Wort von `A_T` das ganze Urbild, also `∏_i |π^{−1}(b_i)|` Wörter; nötig für die Überdeckung ist der Faktor `(q/(s+1))^t`, bezahlt wird `(q/(s+1))^{t+3}`. Der Rest `(q/(s+1))³ ≈ 1 + 3g/q` ist der Verlust. Der umgekehrte Weg (Rang-Array über der nächsten Primzahlpotenz `s′ + 1 ≥ q`, dann Symbole verschmelzen) kostet `((s′+1)/q)^t`, bei `t = q − 1` also einen konstanten Faktor `≈ e^{s′+1−q}` auf `q^t` und damit die Ordnung `q^t`.

### 3.2 Grenze der Rang-Klasse (RG)

**Satz RG.** Seien `q ≥ s + 1`, `t ≥ 2`, `r ≥ 1`, `T` beliebig, `π : Q → PG(1, s)` surjektiv, `A = A_T^π` (für `q = s + 1` ist das `A_T`). Für eine Spalte `j` sei

`B_j = {b ∈ Q^{[n]∖j} : die n − 1 Vektoren T_i u_{π(b_i)}, i ≠ j, sind linear abhängig}`.

(a) `B_j` ist ein CA der Stärke `t − 2` auf `n − 1` Spalten, also `|B_j| ≥ CAN(t − 2, t + r − 1, q) ≥ q^{t−2}`.
(b) `|A| − q^t ≥ (q − 1) · max_j |B_j| ≥ (q − 1) q^{t−2}`.
(c) Für jede `t`-Menge `F` mit Komplement `I` gilt `|A| − q^t ≥ (q − 1) Σ_{j ∈ I} |B_j| − Σ_{j < j′ ∈ I} |Ω_{jj′}|`, wobei `Ω_{jj′} = {a ∈ Q^n : a_{−j} ∈ B_j und a_{−j′} ∈ B_{j′}}` (`a_{−j}` = `a` ohne die Stelle `j`).

*Beweis.* (a) Die `n − 1` Abbildungen `T_i`, `i ≠ j`, mit `t′ = t − 2`, `r′ = r + 1` haben `n′ = t′ + r′ = n − 1` und `D′ = t′ + 2r′ − 1 = t + 2r − 1 = D`. Das ist die Lage von RA1; RA1 gilt für beliebige Abbildungen, und der Überdeckungsteil von RL überträgt es auf Labels.

(b) Ist `b ∈ B_j`, so bleiben die Vektoren abhängig, wenn man einen weiteren hinzunimmt: Für jedes Symbol `σ` liegt `(b, σ)` in `A`. Zu jedem `b ∈ B_j` enthält `A` also die Achsengerade `ℓ_b = {(b, σ) : σ ∈ Q}` mit `q` Wörtern; verschiedene `b` geben disjunkte Geraden. Wähle eine `t`-Menge `F ∌ j` (möglich, da `r ≥ 1`) und zerlege `A` nach den Werten auf `F` in `q^t` Zellen. Jede Zelle ist nicht leer (Stärke `t`), und `|A| − q^t = Σ_τ (|Zelle_τ| − 1)`. Jede Gerade `ℓ_b` liegt in genau einer Zelle, weil `F ∌ j`. Enthält eine Zelle `m ≥ 1` dieser Geraden, so ist `|Zelle| − 1 ≥ qm − 1 ≥ (q − 1)m`. Summe über die Zellen: `|A| − q^t ≥ (q − 1)|B_j|`.

(c) Sei `U_j = ⋃_{b ∈ B_j} ℓ_b`, `|U_j| = q|B_j|`, und `U = ⋃_{j ∈ I} U_j`. Nach Bonferroni ist `|U| ≥ q Σ_{j ∈ I} |B_j| − Σ_{j<j′} |U_j ∩ U_{j′}|`, und `U_j ∩ U_{j′} = Ω_{jj′}`. Jede Gerade `ℓ_b`, `b ∈ B_j`, `j ∈ I`, liegt in einer Zelle zu `F`. Die Zahl der Zellen, die `U` treffen, ist höchstens die Zahl der Geraden, `Σ_{j ∈ I} |B_j|`. Also `|A| − q^t ≥ |U| − #{Zellen, die U treffen} ≥ (q − 1) Σ_{j ∈ I}|B_j| − Σ |Ω_{jj′}|`. ∎

**Folgerung für R2 und R3.** Jedes Array der Rang-Klasse (beliebiges `s`, beliebige `T`, beliebige Labels) hat in R2 (`t = q − 1`, `r = 3`) und in R3 (`t = q`, `r = 2`) den Überschuss `x ≥ (q − 1) q^{t−2} = (1 − 1/q) q^{t−1}`. Mit RL-R2 ist die Ordnung des besten Rang-Arrays für beschränktes `g` genau `q^{t−1}`; die Konstante liegt zwischen `1 − o(1)` und `3g + 4 + o(1)`. `Δ = o(q^{t−1})` verlangt einen Bau außerhalb dieser Klasse. Das ist das R2-Gegenstück zur R1-Konstruktionsgrenze U5.

**Zur Konstante (D, mit Rechnung in §3.3).** Für gleichverteiltes `T` ist `E|B_j| = q^{n−1} p(s, t−2, r+1) = (1 + o(1)) q^{t−2}` und `E|Ω_{jj′}| = O(q^{t−2})`, also gibt (c) `x ≥ (3 − o(1)) q^{t−1}` für typische `T`, gegen `E[x] = (4 + o(1)) q^{t−1}`. Das passt zur Zellzerlegung in R2-LOCH §4.2: drei Viertel des Überschusses liegen in vollen Geraden (das ist der durch (c) erzwungene Teil), ein Viertel in vollen 3D-Permutationszellen (zweidimensionaler Kern, nicht erzwungen). Mit großen `Ω` sichert (b) nur die Konstante 1.

**Lesart als Code (D).** Sei `Φ : (K²)^n → K^D`, `(x_i) ↦ Σ T_i x_i`, und `C = ker Φ` (`dim_K C ≥ 2n − D = t + 1`). Dann ist `b ∈ A_T` genau dann, wenn es ein `c ∈ C ∖ {0}` gibt mit `c_i ∈ K u_{b_i}` für alle `i`. Ein Codewort mit Nullstellenmenge `Z` trägt den Zylinder mit `q^{|Z|}` Wörtern bei. `B_j` sind die Wörter der Codewörter mit `c_j = 0`; der Teilcode hat Dimension `≥ t − 1`, daher (a). In R2 ist `(s^{t+1} − 1)/(s − 1) ≈ s^t (1 + 1/s)` die Zahl der projektiven Codewörter, aber `q^t ≈ e · s^t`: Der größte Teil von `A_T` besteht aus Zylindern von Codewörtern mit Nullstellen. Diese Lesart liegt auch der R1-Probe RANG-MDS (Idee 5) zugrunde.

**Zylindersumme (C für die Ungleichungen, D für die Deutung).** Sei `S(C) = Σ_{[c]} q^{z(c)}` die Summe der Zylindergrößen über die projektiven Codewörter (`z(c)` = Zahl der Nullstellen). Dann `|A_T| ≤ S(C)`, mit Gleichheit genau dann, wenn kein Wort zu zwei verschiedenen projektiven Codewörtern passt. Wegen `q^z = (1 + s)^z = Σ_{J ⊆ Z(c)} s^{|J|}` ist `S(C) = Σ_{J ⊆ [n]} s^{|J|} |P(C_J)|` mit `C_J = {c ∈ C : c_J = 0}`, und `dim C_J ≥ t + 1 − 2|J|` gibt

`S(C) ≥ S_min(s, t) := Σ_{j=0}^{⌊t/2⌋} C(n, j) s^j (s^{t+1−2j} − 1)/(s − 1)`.

Für `r = 3`, `t = q − 1` ist `S_min = q^t (1 + (4 + o(1))/q)` (numerisch, [`zylindersumme.txt`](ideen/zylindersumme.txt), `q` bis 129; nicht bewiesen). Ein Array der Klasse liegt also nur dann um `ε q^{t−1}` unter `S_min − q^t`, wenn die Überzählung `S(C) − |A_T|` mindestens `ε q^{t−1}` beträgt. Von den vier Einheiten sind drei die Geraden aus (c) (Codewörter mit einer Nullstelle auf den freien Stellen), die vierte sind zusätzliche Codewörter in den Räumen `C_τ` (die Permutationszellen). Für `t = 3`, `n = q + 2` ist `S_min = 2q³ − q²`, der Wert aus Idee 5; ein `F_{s²}`-linearer MDS-Code hat `S(C) = S_min`. Ob Überlappungen einen positiven Anteil ausmachen können, ist offen (Rechnung in §3.3: bestes gefundenes `|A_T|` gleich `S_min` bei `q = 3, 4`, 2 % darunter bei `q = 5`).

### 3.3 Rechnungen zu RL und RG

**RL, Formel** (Lauf `IDEEN-RANG-LABEL`, [`rang_label_formel.txt`](ideen/rang_label_formel.txt), exakte Arithmetik, `q = 3, …, 200`). Spalte `x_B/q^{t−1}` mit `x_B = B(q, s, q−1, 3) − q^t`:

| `q` | 5 | 7 | 9 | 11 | 13 | 25 | 49 | 81 | 121 | 169 | 199 | 200 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `s` | 4 | 5 | 8 | 9 | 11 | 23 | 47 | 79 | 113 | 167 | 197 | 199 |
| `g` | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 7 | 1 | 1 | 0 |
| `3g + 4` | 4 | 7 | 4 | 7 | 7 | 7 | 7 | 7 | 25 | 7 | 7 | 4 |
| `x_B/q^{t−1}` | 7,96 | 16,97 | 5,64 | 11,59 | 10,60 | 8,56 | 7,73 | 7,43 | 28,89 | 7,20 | 7,17 | 4,06 |
| LIN-2D: `√q` | – | – | 3 | – | – | 5 | 7 | 9 | 11 | 13 | – | – |

Im Bereich `q ≤ 200` ist `g = 0` für 60 Werte, `g = 1` für 51 Werte, das Maximum ist `g = 9` (`q = 149, 191`). Die größte Primzahlpotenz `s ≤ q − 1` gibt stets das kleinste `B` (0 Ausnahmen). Die Konvergenz gegen `3g + 4` ist langsam (`q = 25`: 8,56 statt 7). Auf den Quadraten im Bereich ist RL nur für `q = 81, 169, 196` besser als `q^{t−1/2}`, für `q = 4, 9, 16, 25, 36, 49, 64, 100, 121, 144` nicht. Der Gewinn von RL liegt bei den Nicht-Quadraten, für die bisher nur der Exponent `t` auf der Tafel steht.

**RL, gebaute Arrays** ([`rang_label_bau.txt`](ideen/rang_label_bau.txt)). `π(j)` = Punkt Nr. `j mod (s + 1)`, `T` aus `random.Random(seed)`. 22 Arrays, alle von `ca_verify` und `verify_independent.py` bestätigt (Exit 0/0); neun Negativkontrollen (Zeilen einer Zelle entfernt) Exit 1/1.

| `(q, s)` | `g` | `t, k` | `N` (Seeds 1, 2, 3) | `q^t` | `B` |
|---|---:|---|---|---:|---:|
| (4, 2) | 1 | 3, 6 | 1000, 2216, 576 | 64 | 929 |
| (4, 3) | 0 | 3, 6 | 166, 139, 277 | 64 | 224 |
| (5, 2) | 2 | 4, 7 | 11029, 13761, 12830 | 625 | 17843 |
| (5, 3) | 1 | 4, 7 | 2943, 5267, 5422 | 625 | 4278 |
| (5, 4) | 0 | 4, 7 | 1565, 1265, 1393 | 625 | 1620 |
| (6, 4) | 1 | 5, 8 | 37678, 35463, 30778 | 7776 | 34845 |
| (6, 5) | 0 | 5, 8 | 15581, 18036, 15831 | 7776 | 16768 |
| (7, 4) | 2 | 6, 9 | 759335 (Seed 1) | 117649 | 837197 |
| (7, 5) | 1 | 6, 9 | 387940 (Seed 1) | 117649 | 402863 |

`B` ist eine Schranke für das beste `T`, nicht für jedes; einzelne Seeds liegen darüber. Bei `q = 7` ist `N − q^t = 270291` gegen den Tabellenwert 45619: kein Tabellenanspruch. Die Probe belegt, was der Filter für Obergrenzen verlangt: Der Bau überdeckt für `q ≠ s + 1`, und seine Größe folgt der Formel.

**RG, Rechnung** (Lauf `IDEEN-RANG-GRENZE`, [`rang_grenze.txt`](ideen/rang_grenze.txt)). R2-Zellen `q = 3, 4, 5, 6` (`s = 2, 3, 4, 5`), ohne Labels. Stichprobe über gleichverteilte `T` und lokale Suche (einen Eintrag oder eine Spalte eines `T_i` ersetzen; annehmen, wenn `|A_T|` nicht wächst; vier Läufe je Zelle mit festem Zugbudget). Auf allen 21 767 geprüften `T` gelten (a) und (b), auf den 6 216 voll geprüften auch die Überdeckung; (c) gilt in der Form `x ≥ G3 − 3·O` in jeder Stichprobe (`G3 = (q−1) min_I Σ_{j ∈ I} |B_j|`, `O = max_{j<j′} |Ω_{jj′}|`). Unabhängig davon hat Fable (a), (b) und (c) mit einem eigenen kurzen Skript für `s = 2` nachgerechnet, auch mit Labels (`q = 4, 5`) und für `t ≠ q − 1`; ohne Verstoß (nicht im Repo, kein Beleg).

| | `q = 3` | `q = 4` | `q = 5` | `q = 6` |
|---|---:|---:|---:|---:|
| `q^t` | 9 | 64 | 625 | 7776 |
| RG (b): `q^t + (q−1) q^{t−2}` | 11 | 76 | 725 | 8856 |
| `E\|A_T\|` | 54,4 | 224,1 | 1620,7 | 16768,1 |
| Stichprobe: Minimum (Anzahl `T`) | 17 (2000) | 121 (2000) | 1253 (2000) | 14961 (200) |
| lokale Suche: bestes `\|A_T\|` | 17 | 112 | 1237 | 14446 |
| dessen `x / ((q−1) q^{t−2})` | 4,00 | 4,00 | 6,12 | 6,18 |
| Zylindersumme `S_min` ([`zylindersumme.txt`](ideen/zylindersumme.txt)) | 17 | 112 | 1265 | 14346 |
| Vergleichswert im Repo | 11 (`CAN`) | 64 (OA) | 825 (Tabelle) | – |

Die vier besten Arrays sind mit `ca_verify` und `verify_independent.py` bestätigt (Exit 0/0). Lesart:

- (b) ist bei diesen `q` nicht scharf: Die besten Rang-Arrays liegen beim Vier- bis Sechsfachen von `(q−1) q^{t−2}` und weit über den Vergleichswerten. Die Rang-Klasse ist bei kleinem `q` nicht konkurrenzfähig.
- Bei `q = 3` und `q = 4` enden alle vier Suchläufe bei `S_min` (17 bzw. 112), in Einheiten `(q−1) q^{t−2}` genau 4. Bei `q = 5` liegt das beste Array 2 % unter `S_min` (1237 gegen 1265): Zylinder verschiedener Codewörter überlappen. Bei `q = 6` ist die Suche nicht konvergiert (beste Züge kurz vor Ende des Budgets).
- Im besten Array bei `q = 5` verteilt sich der Überschuss 612 im Tripel der letzten drei Spalten auf 77 volle Geraden (308), 24 Permutationszellen (96) und 15 sonstige Zellen (208).
- `S_min/q^t − 1 = (4 + o(1))/q`: `x_S/q^{t−1}` = 5,54; 4,75; 4,36; 4,18; 4,09 für `q = 9, 17, 33, 65, 129`. Ab `q ≈ 14` stimmt das auf drei Stellen mit dem Erwartungswert für zufällige `T` überein.

### 3.4 Unten, R2: Zellprofil (ZP)

Lage wie in [R2-K](R2_R3_KOPPLUNG.md) §3: `q ≥ 3` ungerade, `k = q + 2`, `t = q − 1`, `n = q + 1`, `J = C(q+1, 2)`, `V = q² + q − 1`, ein beliebiges `CA(q^t + x; t, k, q)` (Zeilen mit Vielfachheit). Für ein Spaltentripel `S` und `τ ∈ Q^{[k]∖S}` ist die **Zelle** `(S, τ)` die Multimenge der Zeilen, die außerhalb `S` gleich `τ` sind; sie hat `1 + z` Zeilen, und `Σ_τ z = x` für jedes `S`. Für `j ∈ S` sei `n_j` die Zahl der verschiedenen Symbole, die die Zeilen der Zelle in Spalte `j` zeigen. Der **Kreuzgehalt** der Zelle ist

`e₂(S, τ) = Σ_{c ∈ S} ∏_{j ∈ S∖c} (n_j − 1)`, `E₂ = Σ_S Σ_τ e₂(S, τ)`.

Eine Zelle, deren Zeilen auf einer Achsengeraden liegen, hat `e₂ = 0`. Eine Zelle mit `m` Zeilen, die sich paarweise in allen drei Stellen unterscheiden, hat `e₂ = 3(m − 1)²`. Stets `e₂ ≤ 3 min(z, q − 1)² ≤ 3(q − 1) z`.

**Satz ZP.** Für jedes solche Array gilt

`q^t (q³ − V) ≤ (V + k q³) x + 2q E₂`.  (ZP)

Mit `ω := E₂ / (3 C(k, 3) x) ∈ [0, q − 1]` (mittlerer Kreuzgehalt je Überschusseinheit, durch 3) ist das

`x ≥ q^t (q³ − V) / (V + k q³ + q k (k−1)(k−2) ω) = (1 − o(1)) q^{t−1} / (1 + ω)`.

*Beweis.* Fixiere eine Spalte `c`. `p_c`, `f_c`, `H_c`, `D_c`, `W_0` wie in R2-K §3. Sei `U` die Menge der verschiedenen punktierten Wörter, `|U| = q^{n−2} + e′`. `U` ist ein CA der Stärke `n − 2`, also `e′ ≥ 0`. Für eine Koordinatenfläche `F` von `Q^n` (zwei Stellen frei) seien `m_F = |U ∩ F| ≥ 1` und `a_F, b_F` die Zahlen der verschiedenen Symbole in den beiden freien Stellen. R2-K (7.2), für die Menge `U` hergeleitet, lautet

`H_c ≤ q^n − q²|U| + Σ_F ((a_F − 1)(b_F − 1) + m_F − 1)`.

Je Orientierung zerlegen die Flächen `U`, also `Σ_F (m_F − 1) = J e′`. Mit `q^n = q² q^{n−2}`:

`H_c ≤ −(q² − J) e′ + X_c`, `X_c := Σ_F (a_F − 1)(b_F − 1)`.  (Z1)

Wegen `q² > J` und `e′ ≥ 0` folgt `H_c ≤ X_c` (Z2). Wiederholte Zeilen stören nicht: `H_c` und `a_F, b_F` hängen nur von `U` ab.

Eine Fläche `F` der Punktierung `c` mit freien Stellen `{a, b}` und festen Werten `τ` auf den übrigen `t` Spalten entspricht der Zelle `(S, τ)` mit `S = {a, b, c}`: Die punktierten Zeilen in `F` sind die Zeilen der Zelle, `a_F = n_a`, `b_F = n_b`. Jede Zelle tritt so für jedes `c ∈ S` genau einmal auf. Also `Σ_c X_c = E₂`.

Der Rest ist die Kette von R2-K: (3.6) gibt `|W_0| ≥ q^k − V(q^t + x)`. (3.5) und die ersten drei Zeilen von (3.7) geben `|W_0| ≤ q Σ_c D_c`, und (3.1) ist `D_c = q² x + 2H_c`. Zusammen

`q^k − V(q^t + x) ≤ k q³ x + 2q Σ_c H_c ≤ k q³ x + 2q E₂`.

Mit `q^k = q^t q³` ist das (ZP). Für die zweite Form: `2q E₂ = 6q C(k,3) ω x = q k(k−1)(k−2) ω x`; `V + k q³ = (1 + o(1)) q⁴` und `q k(k−1)(k−2) = (1 + o(1)) q⁴`. ∎

Benutzt wird `q` ungerade nur in (3.5) (Parität, `k` ungerade).

**Folgerungen.**
1. *Gebundene Zellen.* Hat jede Zelle höchstens `1 + z₀` Zeilen, so ist `e₂ ≤ 3z² ≤ 3 z₀ z`, also `ω ≤ z₀` und `Δ ≥ (1 − o(1)) q^{t−1}/(1 + z₀)`. Liegen in jeder Zelle alle Zeilen auf einer Achsengeraden (`E₂ = 0`), so ist `Δ ≥ (1 − o(1)) q^{t−1}`.
2. *Notwendige Struktur.* `Δ = o(q^{t−1})` verlangt `E₂ ≥ (1/2 − o(1)) q^{t+2}`, also `ω → ∞`: fast aller Kreuzgehalt in Zellen mit vielen Zeilen, die in mindestens zwei Stellen streuen.
3. *R2-K als Grenzfall.* Mit `ω ≤ q − 1` gibt ZP `x ≥ (1 − o(1)) q^{t−2}`, also R2-K ohne den Term mit `π_q`.

**Schärfere Form (ZP′).** Mit `r_c = N − |U_c|` (Zahl der Zeilen, deren punktiertes Wort schon vorkam) ist `e′ = x − r_c`, und (Z1) summiert sich zu

`q^t (q³ − V) ≤ (V + k q²) x + q² (q − 1) R + 2q E₂`, `R = Σ_c r_c ≤ k x`.  (ZP′)

Für ein Array, dessen Überschuss ganz in vollen Achsengeraden liegt (`E₂ = 0`, je Richtung gleich viele Geraden, `R = kx/3`), gibt (ZP′) `x ≥ (3 − o(1)) q^{t−1}`.

**Was ZP nicht leistet.** Die Hoffnung hinter der Idee war `ω = O(1)` für alle Arrays oder wenigstens für alle bekannten. Das ist falsch: Die Rang-Arrays haben `ω ≈ (q − 1)/4` (§3.5), weil ein Viertel ihres Überschusses in vollen Permutationszellen liegt. ZP gibt dort `x ≳ 4 q^{t−2}`, bei wahrem `x ≈ 4 q^{t−1}`. Die Tafel ändert sich nicht. ZP ist R2-K vor der letzten Maximierung; neu ist nur die Lesart als bedingte Schranke `Δ (1 + ω) ≥ (1 − o(1)) q^{t−1}` und die Messung von `ω`. Damit ist die offene Frage aus R2-LOCH §7 als Zahl gefasst: Gibt es R2-Arrays mit `ω → ∞` **und** `x = o(q^{t−1})`? Alle bekannten Arrays mit großem `ω` haben `x ≥ c q^{t−1}`.

### 3.5 Rechnung zu ZP

Lauf `IDEEN-ZELLPROFIL` ([`zellprofil.txt`](ideen/zellprofil.txt)). Geprüft wurden je Array (Z1), (Z2) für jede Punktierung, die Identität `Σ_c X_c = E₂`, (ZP), (ZP′), R2-K, die Überdeckung und `Σ_τ z = x` für jedes Tripel. Verstöße: 0. Die Rang-Arrays `q = 3, 5` und die Lifts stimmen in `N`, Array-Hash und `H_c` mit R2-LOCH überein.

| Array | `N` | `x` | `x/q^{t−1}` | `ω` | (ZP) rechts/links | (ZP′) rechts/links | R2-K rechts/links | `max_c H_c/X_c` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rang `q = 3`, Seed `…501` | 29 | 20 | 6,67 | 0,473 | 32,1 | 23,6 | 57,8 | 0,250 |
| Rang `q = 3`, Seed `…502` | 53 | 44 | 14,67 | 0,348 | 63,8 | 48,3 | 127,1 | 0,056 |
| Rang `q = 3`, Seed `…503` | 37 | 28 | 9,33 | 0,452 | 44,2 | 32,7 | 80,9 | 0,067 |
| Rang `q = 5`, Seed `…501` | 1585 | 960 | 7,68 | 0,890 | 29,4 | 21,9 | 70,5 | 0,295 |
| Rang `q = 5`, Seed `…502` | 1389 | 764 | 6,11 | 0,870 | 23,2 | 17,1 | 56,1 | 0,300 |
| Rang `q = 5`, Seed `…503` | 2009 | 1384 | 11,07 | 0,724 | 38,4 | 28,6 | 101,6 | 0,266 |
| Lift `q = 5` (`m = 34`) | 850 | 225 | 1,80 | 1,320 | 8,6 | 6,0 | 16,5 | 0,259 |
| Lift `q = 7` (`m = 68`, Tabellenwert) | 163268 | 45619 | 2,71 | 1,485 | 11,3 | 7,7 | 29,2 | 0,201 |
| Kontrolle `q = 3` mit 8 Zeilenkopien | 37 | 28 | 9,33 | 0,338 | 40,2 | 31,7 | 80,9 | 0,250 |

Stichprobe an Rang-Arrays (Zellen aus `rang_mc.py`, keine `H_c`): `q = 9`: `ω̂ = 1,72`, `q = 17`: `ω̂ = 5,03`; der Kreuzgehalt liegt zu 56 % bzw. 82 % in vollen Permutationszellen, Geradenzellen haben `e₂ = 0`.

Lesart:
- Über die Familie `q = 3, 5, 9, 17` wächst `ω` der Rang-Arrays (0,35–0,47; 0,72–0,89; 1,72; 5,03), passend zu `ω ≈ (q − 1)/4` aus L4 in R2-LOCH. Die unbedingte Fassung („`ω` beschränkt“) ist damit an der Familie widerlegt, an der schon R2-LOCH scheiterte.
- (ZP) ist an allen Arrays um einen Faktor 8 bis 64 nicht scharf, (ZP′) um 6 bis 48, beide jeweils etwa halb so weit wie R2-K. Die aus (ZP) folgende Untergrenze für `x` ist bei diesen kleinen `q` negativ (der Term `2q E₂` übersteigt die linke Seite schon allein); ein endlicher Gewinn gegen R2-K (15 bei `q = 5`, 1565 bei `q = 7`) entsteht nicht.
- Die Probe ist nicht tautologisch: (Z2) vergleicht zwei unabhängig gezählte Größen; `H_c/X_c` liegt zwischen 0,06 und 0,30. Der Abstand zur Gleichheit sitzt zu einem Teil in (Z2) (Faktor 3 bis 5, bei zwei der `q = 3`-Arrays 15 bis 18) und zum anderen in der Paritätsbilanz (3.5).
- Die Lifts haben keine Geradenzellen; ihr Überschuss liegt in Zellen, die in zwei Stellen streuen. Auch dort ist `ω > 1`.

## 4. Prüfliste für die Gegenlese

Beantragte Belegart: RL, RG, ZP als Herleitung C, nach Gegenlese B. Die Rechnungen als „Rechnung exakt“ (Formeltabellen, Zellprofil), „dual verifiziert, POS/NEG“ (gebaute Arrays; kein Tabellenanspruch, nichts unter `results/`), „exaktes LP“ (LP-ATOM) und „Stichprobe/Suche mit festem Budget“ (`rang_grenze`, `q = 9, 17` im Zellprofil). Die Urteile zu den Ideen 2, 3, 4, 6, 7, 9 sind Argumente (D), keine Sätze.

1. **RL (§3.1).** Überdeckung: RA1 wird für das Punktwort `π(a)` benutzt, das Urbild der Fortsetzung ist nicht leer. Größe: Unabhängigkeit und Gleichverteilung der `T_i u_{π(a_i)}` für ein festes Wort (RA2), auch wenn zwei Stellen denselben Punkt tragen. RL-R2: `q = s(1 + y)`, Entwicklung der Klammer, Fehlerterm `O((g+1)/s)`; Vergleichsschwelle `3g + 4 < √q` gegen LIN-2D ist nur asymptotisch gemeint (endliche Werte in `rang_label_formel.txt`).
2. **RG (§3.2).** (a) `D′ = D` für `(t − 2, r + 1)`. (b) Geraden zu verschiedenen `b` disjunkt; `F ∌ j`; `qm − 1 ≥ (q − 1)m`. (c) `U_j ∩ U_{j′} = Ω_{jj′}`; die Zahl der von `U` getroffenen Zellen ist höchstens die Zahl der Geraden. Der Absatz „Zur Konstante“ ist D: `E|Ω_{jj′}| = O(q^{t−2})` ist nur der Ordnung nach begründet. Zylindersumme: `S(C) = Σ_J s^{|J|} |P(C_J)|`, `dim C_J ≥ t + 1 − 2|J|`, `|A_T| ≤ S(C)`; die Asymptotik `S_min = q^t(1 + (4+o(1))/q)` ist nur numerisch belegt (`zylindersumme.txt`).
3. **ZP (§3.4).** (7.2) aus R2-K gilt für die Menge `U`; `Σ_F (m_F − 1) = J e′`; `e′ ≥ 0`; Zuordnung Fläche ↔ Zelle und `Σ_c X_c = E₂`; die Kette (3.1), (3.5)–(3.7) unverändert. (ZP′): `e′ = x − r_c`. Folgerung 1: `e₂ ≤ 3z²`.
4. **Rechnungen (§6).** Hashes der Ausgaben; zwei Läufe bytegleich; bei `zellprofil` der Abgleich mit R2-LOCH (`N`, Array-Hash, `H_c`); bei `rang_label_bau` und `rang_mds_r1` die Exit-Codes beider Verifier und der Negativkontrollen; bei `lp_atom` die Gültigkeit von C1–C4 an echten Arrays (Abschnitt 5 der Ausgabe) und die Art des Unzulässigkeitsbelegs.
5. **Urteile.** Idee 2: Reicht „paritätsblind“ als Grund, oder gibt es eine Entropiefassung, die (4.1) bzw. (3.5) aufnimmt? Idee 7: Trifft E5 den Zeugen in der gebauten Form (ganzer Paarüberschuss auf `(a, a)`)? Idee 9: Die Rückführung auf ZP ist nur skizziert. Ideen 3 und 4 sind als „offen“ geführt, weil keine prüfbare Ungleichung vorliegt, nicht weil eine Probe bestanden wäre.

## 5. Empfehlung

- **Gegenlese (Claude/Opus, danach ChatGPT):** RL, RG, ZP nach der Prüfliste. Bei Abnahme Tafelvorschlag für R2 (nicht von mir eingetragen): Zeile „Obergrenze, alle `q`: `Δ ≤ (1 + O((g+1)/q)) (3g + 4) q^{t−1}`, `g` = Abstand von `q − 1` zur größten Primzahlpotenz darunter (RL)“; Zeile „Konstruktionsgrenze: jeder Rang-Bau, auch mit Labels, hat `Δ ≥ (q − 1) q^{t−2}` (RG)“; in der Lückenzeile „`t` (allgemein)“ durch „`t − 0,475` (allgemein), `t − 1` bei beschränktem `g`“ ersetzen. ZP gehört höchstens als Zusatz zur Zeile „Methodengrenze, Parität“.
- **Lean:** RL ist ein kurzer Zusatz zu den formalisierten RA1/RA2 (Surjektion der Symbole, Urbild eines CA ist ein CA, Erwartungswert unverändert). RG (b) ist elementar und ebenfalls formalisierbar. ZP erst nach einer Formalisierung von R2-K.
- **ChatGPT (Theorie):** (i) Konstante der Rang-Klasse: Nach der Zylindersumme (§3.2) ist 4 die Konstante, solange Zylinder verschiedener Codewörter kaum überlappen. Kann der Anteil der Überlappungen positiv sein (bei `q = 5` sind es 2 %)? Wenn nein, ist RG auf `(4 − o(1)) q^{t−1}` zu schärfen und die Rang-Klasse in R2 bis auf `o(1)` bestimmt. (ii) R2 unten: eine Ungleichung, die `ω` nach oben an `x` koppelt. Nach ZP genügt `ω = o(q^{t−1}/x)` nicht auszuschließen, man braucht die Aussage „großes `ω` kostet Überschuss“; an den gerechneten Arrays liegt `(1 + ω) x / q^{t−1}` zwischen 4,2 (Lift `q = 5`) und 20.
- **Fable (Rechnung):** `ω` und `E₂` an den Tabellen-Arrays `q = 9` (Lift, `N ≈ 9^8`) und an den LIN-2D-Lifts über den Quotienten, um die Familie für (ii) zu verbreitern; exakte Suche bei `q = 3` nach dem Maximum von `E₂` bei festem `x` (Gegenstück zu R2-LOCH §6).
- **Antigravity (Suche):** nur falls (i) einen Kandidaten liefert: lokale Suche über `T` bei `q = 5, 6` mit größerem Budget als hier; ohne Vorhersage unter dem Tabellenwert kein Suchauftrag (`RULES.md` §4).
- **R1:** In diesem Auftrag ist für R1 nichts übrig geblieben. Der einzige nicht verworfene Punkt ist der Austauschweg (Idee 3), und der hat keinen Zeugen. Ein neuer R1-Auftrag lohnt erst mit einem konkreten Bau ohne OA-Kern oder mit einer Ungleichung für `P` in R1-F.

## 6. Rechnungen und Reproduktion

Hardware: Cloud-Container, Intel Xeon 2,10 GHz, 4 Kerne, 15 GB RAM. Python 3.13.18 (nur Standardbibliothek; `zellprofil.py` zusätzlich numpy), gcc 13.3.0. C-Helfer werden von den Skripten selbst übersetzt. Ausgaben ohne Zeit- und Pfadangaben, exakte Ganzzahlen und Brüche, Seeds fest und in den Ausgaben genannt. Keine Handkorrektur in einer Ausgabedatei. Jeder Lauf wurde vom Subagenten zweimal und danach von Fable ein weiteres Mal ausgeführt; alle Läufe bytegleich. Laufzeiten aus dem Nachlauf (einzeln, bis zu 2 Threads). Nachtrag: `rang_grenze` ist nach der Ergänzung des zweiten Verifiers von Fable zweimal neu gerechnet (parallel, bytegleich); die Ausgabe unterscheidet sich von der vorigen (`1b208fd8…de5a`) nur in den vier Verifier-Zusätzen.

| Lauf-ID | Zielzelle | Befehl (aus dem Repo-Wurzelverzeichnis) | Laufzeit | Ausgabe | SHA-256 der Ausgabe |
|---|---|---|---:|---|---|
| `IDEEN-LP-ATOM` | `CA(q³+d; 3, q+2, q)`, `q = 3, …, 41` ungerade | `python3 scripts/fernziel/ideen/lp_atom.py` | 29 s | `lp_atom.txt` | `0192541e9de05a4c3461e6964802a46d0b4ab7661512616e8b8b0793ed0cd662` |
| `IDEEN-RANG-MDS` | `CA(2q³−q²; 3, q+2, q)`, `q = s+1`, `s ≤ 16` | `python3 scripts/fernziel/ideen/rang_mds_r1.py --out docs/fernziel/ideen/rang_mds_r1.txt` | 5 s | `rang_mds_r1.txt` | `911e173d53c21444b36bd150b38f035ea9fca241a7eb680dffbbd60a1c836bc7` |
| `IDEEN-RANG-LABEL` | `CA(N; q−1, q+2, q)`, Formel `q ≤ 200` | `python3 scripts/fernziel/ideen/rang_label.py --part formel --out docs/fernziel/ideen/rang_label_formel.txt` | 21 s | `rang_label_formel.txt` | `de10359995f3dbb4f684bb6880055698543d187eff9aba4fa5658e9baf9ac043` |
| | dieselbe Zelle, gebaut `q = 4, 5, 6, 7` | `python3 scripts/fernziel/ideen/rang_label.py --part bau --out docs/fernziel/ideen/rang_label_bau.txt` | 65 s | `rang_label_bau.txt` | `330838db252ee58cd51d258d65db4fbdf8563cf9440561073f7a545cbf14f6ad` |
| `IDEEN-ZELLPROFIL` | `CA(q^t+x; q−1, q+2, q)`, `q = 3, 5, 7` exakt, `q = 9, 17` Stichprobe | `python3 scripts/fernziel/ideen/zellprofil.py --out docs/fernziel/ideen/zellprofil.txt --build-dir <tmp>/build --threads 2` | 44 s | `zellprofil.txt` | `298519ff962cd5617c057089ba2a847f571ca84d6f1eabe3dd4c657370c71ce7` |
| `IDEEN-RANG-GRENZE` | `CA(N; q−1, q+2, q)`, `q = 3, 4, 5, 6`, Rang-Klasse | `python3 scripts/fernziel/ideen/rang_grenze.py --out docs/fernziel/ideen/rang_grenze.txt --scratch <tmp>` | 10 min | `rang_grenze.txt` | `9025d3cd31a45a6449add35838bb3bbf1131c56dc3bd0c226f5a686197c1bb2b` |
| | Formel `S_min`, `q = 3, …, 129` | `python3 scripts/fernziel/ideen/zylindersumme.py` | < 1 s | `zylindersumme.txt` | `39ace7cac0e2bc95a17c26a436fdfb7885c15511423d86d80e0e03c8c3336ef8` |

Pflichtfelder nach `AGENTS.md` §2, soweit nicht in der Tabelle:

- **Modus/Algorithmus.** `IDEEN-LP-ATOM`: Zulässigkeits-LP in rationaler Arithmetik, Float-Simplex nur als Wegweiser, jede Entscheidung durch exakten Punkt bzw. Farkas-Zertifikat belegt; `q ≤ 9` lückenloser Scan in `d`, sonst Bisektion (Monotonie zwischen den Proben angenommen, `d_min` und `d_min − 1` exakt belegt). `IDEEN-RANG-MDS`, `IDEEN-RANG-LABEL` (Teil `bau`): vollständige Aufzählung des Arrays, danach `./verifiers/ca_verify` und `verifiers/verify_independent.py`, je eine Negativkontrolle je Zelle. `IDEEN-RANG-LABEL` (Teil `formel`): exakte Auswertung von `B(q, s, q−1, 3)`. `IDEEN-ZELLPROFIL`: vollständige Zell- und Lochzählung (Rang `q = 3, 5`, Lifts `q = 5, 7`), Zellstichprobe (`q = 9`: 20 000, `q = 17`: 4 000 Zellen). `IDEEN-RANG-GRENZE`: Stichprobe über `T` und lokale Suche mit festem Zugbudget.
- **Parameter und Seeds.** `lp_atom`: gieriger Kontrollbau mit Seed 20261206. `rang_mds_r1`: Zufallscodes Seeds 1–3. `rang_label`: Seeds 1–3 (`q ≤ 6`), 1 (`q = 7`). `zellprofil`: Rang-Arrays Seeds 2026120501–03, Stichprobe `T`-Seed 2026120601, Zell-Seed 2026120602. `rang_grenze`: in der Ausgabe.
- **Durchsatz.** Kein Suchlauf mit Zügen außer der lokalen Suche in `IDEEN-RANG-GRENZE` (Budgets je Lauf 20 000 Züge bei `q = 3, 4`, 10 000 bei `q = 5`, 1 000 bei `q = 6`, je vier Läufe, dazu 6 200 Stichproben; zusammen 204 000 Züge in 10 min, im Mittel rund 340 Züge/s). `rang_label` baut das größte Array (759 335 Zeilen, `q = 7`, `s = 4`) samt beiden Verifiern in unter einer Minute.
- **Bestwert.** Kein Kandidat mit `unc == 0` unter einem Tabellenwert; nichts unter `results/`. Kleinstes gebautes R2-Array je Zelle in §3.3.
- **Belegart.** `IDEEN-LP-ATOM`: exaktes LP, Negativbefund. `IDEEN-RANG-MDS`: Rechnung exakt, 10 Arrays dual verifiziert (POS/NEG), Negativbefund. `IDEEN-RANG-LABEL`: Rechnung exakt; 22 Arrays dual verifiziert (POS/NEG), Positivkontrolle der Bauart, kein Tabellenanspruch. `IDEEN-ZELLPROFIL`: Rechnung exakt plus Stichprobe. `IDEEN-RANG-GRENZE`: Stichprobe und heuristische Suche mit festem Budget, die vier besten Arrays dual verifiziert; die Schranke RG selbst ist Herleitung (B nach Gegenlese).

Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer, `python3 verifiers/test_verifiers.py` 23/23 (Verifier nach `README.md` übersetzt, Binärdatei nicht im Repo). Geschützte Pfade ohne Diff.

Nicht gerechnet: `ω` an den Tabellen-Arrays `q = 9` und an LIN-2D-Lifts; die Konstante in RG (c) für `q ≥ 8`; eine Suche nach Arrays außerhalb der Rang-Klasse.
