# Gegenlese Satz MF2 (Mittelflächen 2 in Klasse (a))

**Ergebnis.** Satz MF2 hält. Ich habe keinen Fehler und keine Doppelzählung gefunden. Die Zuordnung zur weniger geteilten Geraden ist wohldefiniert. (1) und (2) gelten wie behauptet, und die Restlast je Gerade sinkt genau um den Faktor `D_g`. Die Summation in §2.2 stimmt mit allen Konstanten, auch mit 545 in (3). Daraus folgen `d = Ω(q^{q−2}·√(q/(LU)))` und Lemma Z für `LU = o(q)`, insbesondere für `L = o(q)` bei beschränktem `M`. Die Bausteine werden in ihrem Gültigkeitsbereich benutzt. Nötig sind nur Präzisierungen im Text (K1–K5 unten). Explizit gilt `d ≥ q^{q−2}·√(q/(LU))/439` für `q ≥ 8`. §3 (Würfelmodell) hält ebenfalls. **Empfehlung: Nr. 212 → B, Nr. 213 → B (lokale Modellaussage).**

15.12.2026 · Lauf-ID `GEGENLESE-MF2` · Claude Opus (Claude Code) · Gegenstand: [`R3_TQ_MITTELFLAECHEN_2_ASTRA.md`](R3_TQ_MITTELFLAECHEN_2_ASTRA.md) §2, §3 (Codex/Astra, #443), Einordnung [Nachtrag 53](R3_TQ_ABNAHME_2_CLAUDE.md). Zielzelle R3/R4, `CA(q^q+d; q, q+2, q)`. Art der Arbeit: Beweisprüfung von Hand. Dazu kommt eine eigene Rechenkontrolle mit neuem Code im vollen Raum `F_q^{q+2}` (kein Quotient): `q = 5` vollständig, `q = 7, 11` als Stichprobe, Seed 20261215. Das Würfelmodell habe ich für `s = 3, 4, 5` explizit nachgebaut. Hardware: Intel Xeon 2,1 GHz, 4 Threads, davon 1 je Prozess. Python 3.13.18 mit numpy 2.5.3 (nur Teil A). Laufzeit: Kontrolle 57 s, Modell 0,3 s, Reproduktion der Astra-Skripte 6,9 s. Durchsatz und Bestwert entfallen. Die Lieferung und THEOREMS habe ich nicht geändert.

## 1. Zuordnung, (1), (2) und U (§2, §2.1): hält

- **Notation.** `D_g = 1 + k + e_g` ist die Identität (3) aus MF, schon dort gegengelesen. `D_g` hängt nur von `g` ab, `k` nur von `F`, `e_g` von beiden (K1). `E = Σ_{g⊂F} e_g` zählt die Paare `(c, F′)` mit nicht lateinischem `c` und voller Querfläche `F′`.
- **Wohldefiniert, keine Doppelzählung.** Fixiere `F` (frei in `i, j`) und eine Richtung `c` ohne volle Querfläche in `Q_c(F)`. Jeder Punkt `y ∈ S ∩ Q_c(F) ∖ F` hat genau eine Projektion `p = (y_i, y_j)` und damit genau zwei Geraden `g_i ∋ p` (Richtung `i`) und `g_j ∋ p` in `F`. Er wird genau einer davon zugewiesen. Bei Gleichstand der `e` entscheidet eine beliebige, aber feste Wahl. Verschiedene `c` geben verschiedene Würfel, die sich außerhalb von `F` nicht schneiden, und verschiedene Flächen `G = g + L_c`. Ein Punkt wird je `(F, c)` also genau einmal gezählt. Über verschiedene `F` darf derselbe Punkt mehrfach vorkommen. Das ist kein Fehler, denn §2.2 begrenzt die Vielfachheit über `(G, g)` und nicht über Punkte (siehe §2 hier).
- **`h ≤ m_G − 1`.** `G = g + L_c` ist leicht, weil `c` keine volle Querfläche hat. `G ∩ F = g` trägt genau einen Punkt, denn `F` ist eine Permutation. Die zugewiesenen Punkte liegen in `G ∖ F`.
- **(1) hält.** Ein `g` zugewiesener Punkt über `p ∈ g` liegt auf der `c`-Geraden über `p`. Diese liegt in `G` und quer zu `g`, trägt also höchstens `r(G, g)` Punkte, auch wenn `p ∈ S`. Die Projektionen auf `g` werden durch die zweite Gerade `g′ ∋ p` unterschieden. Für jede benutzte `g′` gilt `e_{g′} ≥ e_g` (Wahl des kleineren `e`). Alle `g′` liegen quer zu `g`, also `g′ ≠ g`. Mit `N` benutzten `g′` folgt `h ≤ rN` und `N e_g ≤ Σ_{g′} e_{g′} ≤ E − e_g`. Daraus `h e_g ≤ r(E − e_g)`.
- **(2) hält.** `h D_g = h(k+1) + h e_g ≤ (k+1)(m_G−1) + r(E − e_g) ≤ (k+1)(m_G−1) + rE`. Teilen durch `(k+1)D_g` ergibt (2), auch bei `e_g = 0`. Gleichwertig gilt **`h ≤ [(k+1)(m_G−1) + rE]/D_g`**.
- **Senkt ein hoher Teilungsgrad die Restlast um denselben Faktor? Ja**, und zwar genau in diesem Sinn. Bei festem `(G, g)` liegt `c` fest. Es gibt höchstens `D_g` volle `F ⊃ g`, und jedes trägt höchstens `r·E_F/((k_F+1)D_g)` Restlast. Über alle `F` zusammen ist das höchstens `r(G,g)·max_F E_F/(k_F+1)`. Der Rabatt ist relativ zu `E`. Deshalb braucht §2.2 die Fallunterscheidung `E < A`.
- **U.** `r(G, g)` hängt nur von `G` und der Richtung von `g` ab. Eine Gerade mit `D_g > 0` liegt in einer vollen Fläche und trägt genau einen Punkt. Je Richtung von `G` gibt es also höchstens `m_G` solche Geraden. Damit hat jedes `G` mit `m_G ≥ 2` höchstens `2m_G ≤ 4(m_G−1)` Paare, und `#Paare ≤ 4R_l ≤ 4Jd`. Folglich ist `U = max(1, Σr/(4Jd))` höchstens das **ungewichtete** Mittel von `r` über die Paare, also `1 ≤ U ≤ M ≤ L`. `M ≤ L` gilt in Klasse (a) (Gegenlese MF, §2). `d > 0` folgt wie angegeben aus K3′ zusammen mit `v ≤ q(m−1)` (Lemma K bzw. `L < q`). `U` hängt von `S` ab (K2).

## 2. Summation, Konstanten und Lemma Z (§2.2): hält

- **Gruppe 1 (`k < q/4`, `E < A`, `0 < A ≤ q/4`).** Es gibt mehr als `q − k − E > q/2` Richtungen ohne volle Querfläche, denn jede nicht lateinische Richtung mit voller Querfläche zählt in `E` mindestens einmal. Jede solche Richtung liefert `≥ q−1` Punkte außerhalb `F`, einen in jeder Parallelschicht. Also `Σh ≥ (q/2)(q−1) ≥ q²/4` für `q ≥ 2`. Lemma K gibt `v(F) ≤ 2q(q−1)/(k+2) ≤ 2q²/(k+1) ≤ 8Σh/(k+1)`.
- **Erster Term.** Bei festem `F` und `g` geben verschiedene `c` verschiedene leichte `G ⊃ g`. Also `Σ_{(g,c)} (m_G−1)/D_g ≤ Σ_g λ_g/D_g = P(F)`, summiert `≤ Σ_F P(F) ≤ 2L R_l ≤ 2LJd` (MF (2)).
- **Zweiter Term.** Mit `E/(k+1) ≤ E < A` und höchstens `D_g` vollen `F ⊃ g` je Paar `(G, g)` folgt `≤ A·Σ_{(G,g)} r(G,g) ≤ 4AUJd`. Die Paare sind genau die in `U` gezählten: `D_g ≥ 1` wegen `g ⊂ F`, und `m_G ≥ 2` wegen `h > 0`. Zusammen gibt das `8(2L + 4AU)Jd = (16L + 32AU)Jd`.
- **Gruppe 2 (`k < q/4`, `E ≥ A`).** Die MF-Schranke `P(F) ≥ E(q−1−L)²/(q(k+1)+E)` gilt für jedes `E` (Korrektur K2 zu MF). Mit `q−1−L ≥ q/4`, Monotonie in `E` und `q(k+1) + A ≤ 2q(k+1)` folgt `P(F) ≥ Aq/(32(k+1))`. Daraus `v(F) < 2q²/(k+1) ≤ 64(q/A)P(F)`, summiert `≤ 128(qL/A)Jd`.
- **Gruppe 3 (`k ≥ q/4`).** `v(F) ≤ 8q(q−1)/(q+8) < 8(q−1)`, summiert `≤ 8R_v ≤ 8Jd`. Leichte Flächen: `v ≤ L(m−1)`, summiert `≤ LJd`.
- **(3).** Die Summe `17L + 8 + 32AU + 128qL/A` stimmt. Mit `A = √(qL/U)/4` gilt `A ≤ q/4` genau dann, wenn `L ≤ qU`, und das ist erfüllt. Es ergibt sich `32AU = 8√(qLU)` und `128qL/A = 512√(qLU)`. Wegen `L ≤ √(qL) ≤ √(qLU)` und `1 ≤ √(qLU)` ist der Rest `17L + 8 ≤ 25√(qLU)`. Insgesamt `545√(qLU)`. **Richtig.** Gruppen 1 und 2 verbrauchen beide das volle Budget `2LJd`, obwohl sie disjunkt sind. Das ist großzügig, aber korrekt.
- **Schranke für `d`.** K3′ liefert `(q−1)B − (q+1)d ≤ Σv`, daraus folgt die Formel. Für `q ≥ 8` ist `q(q−1)X/(q+1+545JX)` bei `X = √(qLU) ≥ √q` mindestens `1/438`. Der Ausdruck wächst in `X`, das Minimum über `q` liegt bei `q = 8` (numerisch bis `q = 10⁵` geprüft), der Grenzwert ist `2/545`. Also **`d ≥ q^{q−2}·√(q/(LU))/439`** (K4). `η_ε ≤ Σv/(εqJd) ≤ (545/ε)√(LU/q)` stimmt.
- **Lemma Z.** Lemma Z verlangt `η_ε → 0` für festes `ε` (Lemma R in THEOREMS). Das gilt auf jeder Folge von Arrays der Klasse (a) mit `L·U(S) = o(q)`, ohne Annahme über `d`. Wegen `U ≤ M` gilt es insbesondere unter der Klassenbedingung `ML = o(q)`, bei `M = O(1)` also für `L = o(q)`. Die Folgerung für das Fenster `d ≤ Cq^{q−2}` stimmt: Dort muss `LU ≥ c_C q` gelten, also `U = Ω_C(q/L)`.
- **Voraussetzungen.** In (1)–(3) wird `q ≥ 8` nicht gebraucht. `L < q/2` liefert `q−1−L ≥ (q−1)/2 ≥ q/4` und `L < q` für W2. `q ≥ 8` dient nur der expliziten Konstante, und mit `/682` gilt sie schon ab `q ≥ 4` (K4).
- **Vergleich mit Nr. 208/209.** Bei `U = M` ist MF2 als `d`-Schranke genau dann stärker als `q^{3/4}/(LM^{1/4})`, wenn `L² > Mq`. Es ergänzt MF also und ersetzt es nicht. Als Aussage über Lemma Z ist Nr. 209 dagegen in Nr. 208 ∪ MF2 enthalten. Liegt `L/q^{2/3}` auf einer Teilfolge gegen 0, greift Nr. 208. Sonst gilt `ML = ML⁴/L³ = O(ML⁴/q²) = o(q)`. Damit ist der Stand in Klasse (a): **Lemma Z für `L = o(q^{2/3})` oder `LU = o(q)`** (K5).

## 3. Bausteine im Gültigkeitsbereich: hält

| Baustein (THEOREMS) | Verwendung in MF2 | Bereich eingehalten? |
|---|---|---|
| Satz MF (2), Nr. 208 (B) | `Σ_F P(F) ≤ 2L R_l` in Gruppen 1 und 2 | ja: Klasse (a), Geradenwiederholungen erlaubt |
| Satz MF §2.1 mit Korrektur K2, Nr. 208 (B) | `P(F) ≥ Eq²/(16(q(k+1)+E))` in Gruppe 2 | ja: gilt für jedes `E`, braucht `q−1−L ≥ q/4` und W2 |
| W2 (Zeile Korollar Z(a), B) | nur über MF §2.1 („höchstens `L` der `G_α` voll“) | ja: `L < q/2 < q` |
| Lemma K (ebd., B) | `v(F) ≤ 2q(q−1)/(k+2)` in allen drei Gruppen | ja: `F` voll, Klasse (a), `k = κ_F` gleich definiert (lateinisch = alle `3q` Flächen voll) |
| K3′ (Zeile Satz T′, B) | `Σv ≥ (q−1)B − (q+1)d`; Positivität von `d` | ja: echte Mengen, die jede Fläche treffen |
| Lemma R (B) | Definition `η_ε`, `ε`-wertvoll ⇔ `v ≥ εq(m−1)` | ja: festes `ε` |
| (★), W1, Satz A/A′ | nicht benutzt | – |

Wie MF braucht §2.2 jede Parallelschicht (Treffer) und volle Permutationen. Auf Kernmengen im Lochschnitt überträgt sich MF2 deshalb nicht. Das sagt die Lieferung in §5 selbst.

## 4. Würfelmodell (§3): hält

- **Aufbau.** Im reservierten Würfel zum Schnitt `i = b` ergeben die Punkte `(b, b+t, t)` mit `t = 1, …, q−1` zusammen mit `(b, b)` eine volle `{j,c}`-Fläche. Die `{i,c}`-Fläche bei `x_j = β ≠ b` erhält genau den Zusatzpunkt `t = β − b`, die übrigen `{j,c}`-Flächen keinen. Beim Typ-2-Würfel ist `t ↦ (t mod s, ⌊t/s⌋ mod s)` auf `[0, s³)` gleichverteilt (jedes Paar `s`-mal). Ohne `t = 0` hat `(0,0)` nur `s−1` Vorkommen. `(0,0)` ist die einzige Diagonalstelle im Rechteck `I × J₀`, weil `J₀ ∖ {0} ⊂ [s+1, 2s−1]` und `I = [0, s−1]` disjunkt sind. Daher gilt `M = s`. Querflächen haben höchstens `1 + s²` Punkte, alle Schichten außer `F` sind Singletons, und es gilt `k = 0`, `E = 2s²`, `D = s+1` auf den `2s` markierten Geraden, sonst `D = 1`.
- **Preisformel.** Jeder Zusatzpunkt eines Typ-2-Würfels liegt auf zwei markierten Geraden. Das gibt `2(q−1)/(s+1)` je Richtung. Ein reservierter Würfel trägt `V − 1/D_b` bei, wobei der Gegenschnitt `b` fehlt und unter den `s` Werten genau einmal (`b = 0`) markiert ist. Die Formel stimmt, ebenso `P(F) ~ 2s⁵ + 2s⁵ = 4s⁵ ~ 4qL`.
- **Weitere Angaben.** Leere Positionen außerhalb der markierten Zeilen und Spalten haben Typ 2, also `v(F) ~ q²`. Es gilt `H = s`, `W = s² ~ L` und `ML ~ q`.
- **Zusatzbefund.** Im Modell ist (1) bis auf den Faktor 2 scharf. Bei Gleichstand (beide Geraden markiert, `e = s`) kann eine markierte Gerade alle `s²` Punkte ihrer Querfläche erhalten. Dann gilt `h e_g = s³` gegenüber `r(E − e_g) = s(2s² − s)`. Das Modell liegt genau auf der MF2-Schwelle `ML ~ q`. Es passt also zur Lieferung, dass die lokale Abschätzung dort nichts Stärkeres hergibt.
- **Grenze.** Wie die Lieferung sagt, sind Flächen mit zwei freien Außenrichtungen nicht geprüft. Weder ein globales Gegenkonto noch ein Gegenbeispiel zu Z folgt. Das teile ich.

## 5. Rechenkontrolle

[`check_mf2_opus.py`](../../scripts/fernziel/mf2_gegenlese/check_mf2_opus.py) ist eigener Code ohne `check_mf.py` und `check.py`. Er baut `S = Λ⁻¹(W)` direkt im Raum `F_q^{q+2}` auf. `W` besteht aus 2 bis 4 Geraden in `z = 0`, Spalten `(a, b, 1)`, wahlweise zusätzlich `(1, 2, 0)` bzw. `(1, 3, 0)` für `M > 1`. Klasse (a) wird für jede berührte Fläche geprüft.

- **Teil A, `q = 5`, `L = 2`, 4 Mengen, alle 2500–4375 vollen Flächen.** Geprüft werden `Σ(m−1) = Jd`, `v ≤ L(m−1)`, K3′, MF (2), `Σ_F P(F) = Σλ`, `U ≤ M`, „Gerade mit `D > 0` trägt genau einen Punkt“ sowie (3) und `D_g = 1+k+e_g`. Für `A ∈ {1/2, 1, 5/4}` kommen hinzu: Gruppe 1 (`Σh ≥ q²/4`, `v(F) ≤ 8Σh/(k+1)`, beide Termschranken), Gruppe 2 und Gruppe 3. Keine Verletzung. Wie bei Astra gibt es bei `q = 5` keinen zugewiesenen Punkt mit `e > 0`, (1) wird hier also nicht wirklich gefordert.
- **Teil B, `q = 7` (drei Geraden, `L = 3`) und `q = 11` (vier Geraden, `L = 4`), je 2 Mengen mit `M = 1` und mit `M > 1`, zusammen 1806 volle Flächen als Stichprobe.** Geprüft werden (3) aus MF, `E = #Paare`, die MF-Schranke für `P(F)`, `≥ q−1` Punkte je freier Richtung, `h ≤ m_G − 1` sowie (1) und (2) exakt mit Brüchen. Gleichstände werden zufällig aufgelöst. 155 zugewiesene Punkte haben `e_g > 0`. Das Maximum von `h e_g / (r(E−e_g))` ist `2/3`. Keine Verletzung ([`raw.txt`](../../scripts/fernziel/mf2_gegenlese/raw.txt), Exit 0).
- **Negativkontrolle `NEG=1`** (Zuordnung zur Geraden mit dem größeren `e`). (1) und (2) scheitern 360-mal bei `q = 7` und `q = 11`, zum Beispiel `h = 2, e = 2, r = 1, E = 3` ([`neg.txt`](../../scripts/fernziel/mf2_gegenlese/neg.txt), Exit 1). Die Wahl des kleineren `e` ist also wesentlich.
- **Würfelmodell.** [`star_opus.py`](../../scripts/fernziel/mf2_gegenlese/star_opus.py) baut das Modell für `s = 3, 4, 5` Punkt für Punkt auf. Es prüft Klasse (a) und Treffer in allen Flächen der `q` Würfel, `M = s`, `E = 2s²` und `D`. `P(F)` wird aus den Flächen gezählt (nicht aus der Formel) und stimmt exakt mit der Formel überein: `P/(qL)` = 2,033 / 2,506 / 2,800, wie bei Astra. Die Zahl der leeren Typ-2-Zellen ist gleich der Zahl außerhalb des markierten Kreuzes.
- **Reproduktion Astra.** `check.py` + `star.py` ergeben hier dieselbe SHA-256 `13c54dd1…95bfa0ed` (6,9 s).
- **Grenzen.** Alle Mengen sind linear, `q ≤ 11`, `M ≤ 4`, und in Teil B werden nur lokale Größen geprüft. Die Konstanten sind bei so kleinem `q` nicht aussagekräftig. Die Asymptotik beruht allein auf dem Handbeweis.

## 6. Korrekturen (nur Text)

- **K1 (§2, erster Punkt):** Statt „Nur e hängt auch von F ab“: „`D_g` hängt nur von `g` ab, `k` nur von `F`, `e_g = D_g − 1 − k` von beiden.“
- **K2 (§2, Definition U; Ergebnis):** „gewichtetes Mittel“ präzisieren: `U = max(1, Σr/(4Jd))` ist höchstens das ungewichtete Mittel von `r` über die Paare `(G, g)`, und `r(G, g)` hängt nur von `G` und der Richtung von `g` ab. `U` hängt von `S` ab. „Lemma Z für `LU = o(q)`“ heißt: auf jeder Folge von Arrays der Klasse (a) mit `L·U(S) = o(q)`. Als Klassenbedingung genügt `ML = o(q)`.
- **K3 (§2.1, Beweis von (1)):** Ergänzen: „Alle benutzten `g′` liegen quer zu `g`, daher `Σ e_{g′} ≤ E − e_g`.“ Zu (2) die gleichwertige Form `h ≤ [(k+1)(m_G−1) + rE]/D_g` nennen. Sie zeigt den Faktor `1/D_g` unmittelbar.
- **K4 (Ergebnis, §2.2):** Die Konstante ausweisen: `d ≥ q^{q−2}·√(q/(LU))/439` für `q ≥ 8` (`/682` für `q ≥ 4`). `q ≥ 8` wird in (1)–(3) nicht gebraucht.
- **K5 (§2.2, letzter Absatz):** Statt „ersetzt man … durch `ML = o(q)`“: „ergänzt“. Als `d`-Schranke ist MF2 nur bei `L² > Mq` stärker. Als Aussage über Lemma Z ist Nr. 209 in Nr. 208 ∪ MF2 enthalten. Stand in Klasse (a): Lemma Z für `L = o(q^{2/3})` oder `LU = o(q)`.

## 7. Belegart-Empfehlung

| Nr. | Aussage | Empfehlung |
|---|---|---|
| 212 | Satz MF2: Klasse (a), `L < q/2`: `d ≥ (q−1)B/(q+1+545J√(qLU))`, also `d ≥ q^{q−2}√(q/(LU))/439` (`q ≥ 8`), `η_ε ≤ (545/ε)√(LU/q)`; Lemma Z für `LU = o(q)`, insbesondere `ML = o(q)` und bei `M = O(1)` für `L = o(q)` | **B** (Handbeweis, gegengelesen von Claude Opus als zweiter Modellfamilie neben Codex/Astra; (1), (2) und die Kette zu (3) bei `q = 5, 7, 11` mit eigenem Code gerechnet; Negativkontrolle greift) |
| 213 | Würfelmodell: lokal `P(F) = Θ(qL)` bei `L ~ q^{2/3}`, `M ~ q^{1/3}`, `k = 0` | **B** als lokale Modellaussage mit der angegebenen Grenze (nur die `q` Würfel durch `F`); Formel bei `s = 3, 4, 5` unabhängig nachgezählt |
| 214 | Messung (13 Mengen, Negativkontrolle, fünf Modellgrößen) | Messung, reproduziert (SHA-256 identisch) |

Ob eine zweite Gegenlese durch ChatGPT nötig ist, entscheidet die Abnahme. Bei Übernahme in THEOREMS sollte die Zeile Nr. 208/209 den Hinweis aus K5 erhalten (Nr. 209 ist als Aussage über Lemma Z enthalten).

Reproduktion: `python3 -I scripts/fernziel/mf2_gegenlese/check_mf2_opus.py` (Exit 0, `ALL CHECKS PASSED`, etwa 1 min). Negativkontrolle `NEG=1 …` (360 FEHLER, Exit 1). `python3 -I scripts/fernziel/mf2_gegenlese/star_opus.py`. SHA-256 stehen in `SHA256SUMS` im Skriptordner. SHA-256 von `raw.txt` und `star.txt` verkettet: `9f1efaebf1d0a38df86be7dfde5b15ffa7f84325a4da97db23ae15bc99bc1138`.
