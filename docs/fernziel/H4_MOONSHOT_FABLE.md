# H4-Moonshot: Lässt sich H4 loswerden oder verkleinern?

21.12.2026 · Fable · Branch `claude/h4-moonshot` · Code: [`scripts/fernziel/h4_moonshot/`](../../scripts/fernziel/h4_moonshot/) (mit `SHA256SUMS`, `output.txt`, `planar_output.txt`)

Grundlage: [`LEAN_MDS_Q9_BAUPLAN_OPUS.md`](LEAN_MDS_Q9_BAUPLAN_OPUS.md), [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md) (Nr. 330), [`LITERATURWACHE_330_DOT.md`](LITERATURWACHE_330_DOT.md), [`R4_MDS_MOONSHOT_FABLE.md`](R4_MDS_MOONSHOT_FABLE.md) (MDS-MOONSHOT), Egan–Wanless 2016 (arXiv:1406.3681, hier im Volltext gelesen; „EW“). THEOREMS, RUN_LOG, STATUS, FERNZIEL sind nicht geändert (Auftrag).

Belegarten in diesem Dokument: **H** = Handbeweis, **R** = Rechnung (exakt, wenn nicht anders vermerkt), **V** = Vermutung oder Schätzung. Nichts hier ist gegengelesen.

> **H4:** Jedes 4-MOLS(9), als `(6, 9², 5)`-Code, ist äquivalent zu einem der 96 Spezies-Vertreter nach Egan–Wanless.
> **E:** Es gibt keinen MDS-Code über 9 Symbolen mit `n ≥ 11`, `k ≥ 2`, `d ≥ 3`.

## Teil 1: Ergebnis und Urteil

### 1.0 Urteil

**Kein Weg trägt. E ohne H4 ist nicht in Sicht, und eine klassische, besser abgesicherte Ersatzvoraussetzung gibt es nicht.** Es gibt aber eine echte Abschwächung der Form von H4 (Punkt 3 der Tabelle).

| Richtung | Ergebnis | Belegart |
|---|---|---|
| 1. Argument für `(11, 9⁷, 5)` ohne Klassifikation | Die ganze Tripelstufe ist blind. Drei verschiedene Relaxationen (Tripel von Codewörtern mit allen Design-Gleichungen; Ganzzahligkeit je Codewortpaar; ein einzelnes tiefes Loch des Vorgängers `(10, 9⁶, 5)`) lassen die Zielzelle zu, jeweils mit einem exakt geprüften rationalen Punkt. Bei `q = 5` schlagen dieselben Programme an, bei `k = 3` liefert die Paar-Rechnung Bushs Parität. | R (exakt), §1.2 |
| 2. Suche nur über 4-MOLS, die Zweierschnitt eines `(7, 9³, 5)`-Codes sein können | Kein Gewinn. Die Schichtbedingung greift erst am fertigen 4-MOLS; die Kosten liegen in der Erzeugung, nicht im Schichtschritt (Verhältnis etwa 1300 : 1). Nicht als Kernel-Zertifikat prüfbar. | R aus EW-Zahlen und Nr. 330; Hochrechnung V, §1.3 |
| 3. Kleinere Voraussetzung | LKT (die vier Ebenen) trägt allein genau den Teil „mindestens ein einbettbarer Zweierschnitt“ (Satz L). Für den Rest gibt es keinen klassischen Satz. **Neu:** Auf den EW-Daten enthält jedes der 96 4-MOLS(9) ein planares lateinisches Quadrat. Damit lässt sich H4 durch die listenfreie, echt schwächere Aussage **HP** ersetzen, zum Preis einer zusätzlichen eigenen Rechnung B4. HP stammt aber aus derselben Quelle wie H4. | R (auf EW-Daten), Zerlegung H, §1.4 |

**Kleinste sinnvolle Voraussetzung:** H4, oder HP, wenn die Zusatzrechnung B4 im Kernel bezahlbar ist (nicht gemessen, §2 Punkt 1). Besser abgesichert ist keine von beiden: Beide hängen an der einen Durchmusterung aller 19 270 853 541 Spezies lateinischer Quadrate der Ordnung 9 durch EW.

### 1.1 Was H4 in der Kette leistet

Die Kette K7 hält einen Zweierschnitt `X` fest und rechnet von dort aufwärts. Aus den Läufen von Nr. 330 (`mds_q9_t7/output.txt`, hier nicht neu gerechnet) folgt ohne Zusatzannahme:

- **Satz L (R, Zerlegung H).** Vorausgesetzt nur die Klassifikation der Ebenen der Ordnung 9 (LKT): Kein `(11, 9⁷, 5)_9`-Code hat einen Zweierschnitt, der sich in eine affine Ebene der Ordnung 9 einbetten lässt.
  - Begründung: Die 27 einbettbaren Spezies folgen aus den Ebenen. Der Schritt K7.1 auf diesen 27 liefert schon alle 6 Klassen von `(7, 9³, 5)` (jede Klasse hat eine einbettbare Schicht, Tabelle in Nr. 330 §3). Die Schritte K7.2–K7.5 hängen nur an diesen 6 Klassen.
- H4 wird also nur gebraucht, um Codes auszuschließen, deren **sämtliche** `C(11,5)·9⁵ = 27 280 638` Zweierschnitte in den 69 nicht einbettbaren Spezies liegen.
- Von diesen 69 setzt sich nur eine fort (`EWmax5:6/−2`), und ihre Klasse `t3c0f6fbdb114` hat auf Stufe 4 keinen Kandidaten.
- Staffelung nach `t`: `t = 4` braucht die Ebenen (und die Vervollständigung von Netzen der Defizienz 1), `t = 5` die Ebenen und Bruck/Shrikhande (Defizienz 2), `t = 6` die 56 Spezies von 5-MOLS(9), `t = 7` H4. Da H4 die anderen Listen durch kleine Erweiterungsrechnungen liefert (Bauplan B5–B8), ist H4 als einzige Voraussetzung am sparsamsten. Am besten abgesichert ist der Teil, der nur die Ebenen braucht: `t ∉ {6, 7}` und Satz L.

### 1.2 Richtung 1: ein Argument ohne Klassifikation

**Stand vorher.** MDS-MOONSHOT §3.7 und A7: Die äußere Verteilung eines hypothetischen `(q+2, q^{q−2}, 5)`-Codes (Überdeckungsradius 3, fast-Steiner-Tripelsysteme, erste und zweite Momente) ist für `q ≥ 7` widerspruchsfrei. Verkürzen und Punktieren führen nie von `t = 7` auf einen Randfall. Die SDP-Stufe war dort nur eingeschätzt („erwarte Blindheit“), nicht gerechnet.

**Neu gerechnet.** Drei Relaxationen, alle exakt über `ℚ`. Konfiguration eines Tripels `(x, y, z)`: `c = (c₀,…,c₄)`, je Koordinate einer der fünf Typen `x=y=z`, `y≠x=z`, `z≠x=y`, `y=z≠x`, alle verschieden.

**(a) Tripel-Relaxation** (`tripel.py`). Unbekannt sind die gemittelten Tripelzahlen `Λ_c` eines `(n, q^k, d)`-Codes. Bedingungen:
- Abstände in `{0} ∪ [d, n]`; Paarzahlen gleich den MDS-Gewichten; Symmetrie unter Rollentausch von `x, y, z`.
- **Design-Gleichungen (H).** Für jedes `i` und jedes `s = (s₀,…,s₄)` mit `|s| = k`:
  `Σ_{c: d(x,y)=i} Π_r C(c_r, s_r) Λ_c = |C| · Multinom(n; s, n−k) · C(n−k, i−s₁−s₃−s₄) · A_i/C(n,i) · (q−1)^{s₂} (q−2)^{s₄}`.
  Beweis: Zu festem `x ∈ C` und festem Träger der Größe `i` gibt es `A_i/C(n,i)` Codewörter `y` (MDS). Sind die Typen auf `k` Koordinaten vorgeschrieben, so sind dort die Werte von `z` bis auf `(q−1)^{s₂}(q−2)^{s₄}` Möglichkeiten festgelegt, und jede legt genau ein `z ∈ C` fest (Stärke `k`, Index 1).
- Positiv-Semidefinitheit von `R` und `R′` nach Schrijver bzw. Gijswijt–Schrijver–Tanaka, blockzerlegt über die Terwilliger-Algebra von `H(n, q)`.
- Kontrolle der Blockformeln gegen volle `qⁿ × qⁿ`-Matrizen (8 Fälle) und aller Gleichungen an Reed–Solomon-Codes (5 Fälle), R.

**(b) Paar-Ganzzahligkeit** (`paar.py`). Für ein festes Paar `x, y` im Abstand `i` gelten dieselben Gleichungen ohne Mittelung, und die Zahlen sind ganz. Geprüft wird, ob es eine nichtnegative ganzzahlige Lösung gibt (HiGHS-MILP; der gefundene Punkt wird in ganzen Zahlen nachgerechnet).

**(c) Loch-Relaxation** (`loch.py`). Ein `(n+1, q^{k+1}, d)`-Code hat eine Schicht `C′ = (n, q^k, d)`, und jedes Wort einer anderen Schicht ist ein tiefes Loch `w` von `C′` (Abstand `≥ n−k` zu allen Codewörtern). Unbekannt sind die Paarzahlen um ein einzelnes Loch. Bedingungen: äußere Verteilung des Lochs (eindeutig bestimmt, H), Design-Gleichungen, Kovarianzmatrix `R_w − a aᵀ ⪰ 0` mit Kern `(R_w − a aᵀ) E_j = 0` für `j = 0…k` (`E_j` Idempotente des Hamming-Schemas; `C′ − w` ist ein Design der Stärke `k`). Wäre das unzulässig, hätte jeder `(10, 9⁶, 5)`-Code Überdeckungsradius `≤ 3`, und `t = 7` fiele ohne Klassifikation.

**Ergebnis (R, exakt; `output.txt`).** „Zulässig“ heißt: Ein rationaler Punkt erfüllt alle Bedingungen in exakter Rechnung (PSD über Kongruenz-Elimination in `ℚ`). „Unzulässig“ heißt: exakter Farkas-Beleg.

| Zelle | (a) Tripel: Bahnen / Rang / frei | (a) Urteil | (b) Paare | (c) Loch der Schicht |
|---|---|---|---|---|
| `(7, 5³, 5)_5` | 6 / 6 / 0 | **unzulässig** (einziger Punkt nicht PSD) | halbzahlig bei `i = 7` | `(6, 5², 5)`: zulässig |
| `(7, 5⁴, 4)_5` | 33 / 32 / 1 | **unzulässig** (LP, Farkas) | – | `(6, 5³, 4)`: **unzulässig** |
| `(9, 7^k, ·)_7`, `k = 3…6` | 6/6/0, 35/32/3, 65/62/3, 101/100/1 | zulässig | `k = 3`: halbzahlig; `k = 5`: ganzzahlig lösbar | zulässig (`k−1 = 2…5`) |
| `(10, 8^k, ·)_8`, `k = 4, 5, 6` | 35/32/3, 68/62/6, 110/107/3 | zulässig | `k = 6`: ganzzahlig lösbar | zulässig |
| `(11, 9³, 9)_9` | 6 / 6 / 0 | zulässig (einziger Punkt) | **halbzahlig** (`189/2` bei `i = 11`: Bush) | zulässig |
| `(11, 9⁴, 8)_9` | 35 / 32 / 3 | zulässig | lösbar | zulässig |
| `(11, 9⁵, 7)_9` | 69 / 62 / 7 | zulässig | lösbar | zulässig |
| `(11, 9⁶, 6)_9` | 117 / 110 / 7 | zulässig | lösbar | zulässig |
| **`(11, 9⁷, 5)_9`** | **171 / 168 / 3** | **zulässig**, Punkt im Inneren (Radius 0,10) | lösbar für alle `i = 5…11` | **zulässig** (`(10, 9⁶, 5)`, 13 freie Parameter, Radius 0,27) |
| `(11, 9⁸, 4)_9` | 225 / 224 / 1 | zulässig (Randpunkt) | lösbar | zulässig (Randpunkt) |

- Positivkontrollen: 17 Zellen mit existierendem Code (a) und 10 Schichten mit echten Löchern (c) sind alle zulässig.
- **Nebenbefund 1 (R).** Die Tripelverteilung eines `(11, 9⁷, 5)`-Codes ist durch Abstand und Stärke bis auf **3 reelle Parameter** bestimmt (Rang 168 von 171 Bahnen).
- **Nebenbefund 2 (R an 4 Zellen und allen `i`; Grund als Skizze).** Je Paar im Abstand `i` ist die Zahl der freien Parameter gleich der Zahl der zulässigen Konfigurationen, in denen `z` auf mehr als `k` Koordinaten mit `x` oder `y` übereinstimmt (bei `t = 7`: 3, 7, 13, 21, 24, 22, 14 für `i = 5…11`). Grund: Möbius-Inversion legt alle anderen Zahlen fest.
- Bei `q = 5` sieht die Tripelstufe den Widerspruch, bei `q ≥ 7` nicht. Das passt zu MDS-MOONSHOT §3.7 (einziger lokaler Widerspruch bei `q = 5`).

**Deutung.** Was aus Paaren und Tripeln von Wörtern, Abständen, Stärke, Nichtnegativität, Ganzzahligkeit je Paar und Semidefinitheit folgt, verbietet `(11, 9⁷, 5)` nicht. Ein klassifikationsfreies Zertifikat müsste mindestens Quadrupel sehen (§2 Punkt 3) oder eine Struktur benutzen, die keine Konvexrelaxation kennt, so wie Satz A bei `t = 4` Segres Satz benutzt.

**Weitere Anregungen aus dem Auftrag.**
- *Verbindungen zwischen `t = 5, 6, 7`:* Kein Weg gefunden. Ein Teilcode `(11, 9⁶, 6)` in einem `(11, 9⁷, 5)`-Code existiert nicht von selbst; die Ketten K5–K7 haben verschiedene Basen (6-, 5-, 4-MOLS). V.
- *Schicht ⇒ nicht maximal?* Keines der 22 maximalen 4-MOLS setzt sich fort. Das ist kein Hinweis auf einen Satz: Bei 8 fortsetzbaren unter 96 Spezies tritt „0 von 22“ unter Unabhängigkeit mit Wahrscheinlichkeit etwa 0,11 ein. V.
- *Schicht ⇒ einbettbar?* Falsch auf Stufe 3: Die Klasse `t3c0f6fbdb114` hat 36 nicht einbettbare Schichten (Nr. 330, `output.txt`). R.

### 1.3 Richtung 2: eine Suche nur über die Zweierschnitte

**Wo EW die Arbeit hat (EW §§3–4, Tab. 4–6; gelesen).**

| Objekt der Ordnung 9 | Spezies |
|---|---|
| lateinische Quadrate | 19 270 853 541, davon 348 498 052 mit Partner |
| 2-MOLS | 91 846 374, davon nur 433 nicht maximal |
| 3-MOLS | 371, davon 232 maximal |
| 4-MOLS | 96, davon 22 maximal |
| 5- / 6- / 7- / 8-MOLS | 56 / 15 / 11 / 7 |

- EW erzeugen die Spezies der Quadrate „on the fly“ und suchen zu jedem alle Partner; die Partnersuche schafft „über 1200 typische Quadrate je Sekunde“. Das sind mindestens `1,6·10⁷` CPU-Sekunden (186 CPU-Tage), ohne die Erzeugung der Quadrate.
- Alles Weitere (433 → 371 → 96) ist klein. Der Engpass ist der Nachweis, dass kein Quadrat außerhalb der gefundenen zu einem 4-MOLS gehört.

**Warum die Schichtbedingung nicht früh abschneidet.**
- Eine Schicht `X` eines `(7, 9³, 5)`-Codes braucht 648 Wörter, die mit jedem Wort von `X` höchstens 2 Stellen teilen und die offenen Tripelmuster exakt überdecken. Alle 96 Spezies haben 17 010–23 328 solche Wörter, und in keiner gibt es ein Muster mit weniger als zwei Kandidaten (Bauplan §2.4, `pat_test`). Die 88 Sackgassen zeigen sich erst in tiefer Suche (alle 96 zusammen `1,32·10⁸` Knoten mit Symmetrie). R.
- An einem unfertigen 4-MOLS greift die Bedingung noch weniger. Jede solche Suche muss also vollständige 4-MOLS erzeugen. Gespart wird nur am Schichtschritt K7.1, und der kostet 12 130 CPU-Sekunden, weniger als 0,1 % der EW-Durchmusterung. R.
- Eine direkte Suche nach `(7, 9³, 5)`-Codes ohne Umweg über Quadrate bräuchte einen eigenen Vollständigkeitsbeweis und liefe über Zwischenobjekte, deren Zahl ich nur grob schätzen kann: etwa `10¹⁰` Klassen von Zwei-Schichten-Keimen, danach mehr. V.

**Kernel-Zertifikat?** Nein.
- Hochrechnung mit dem Faktor des Bauplans für K7.1 (0,5–5 CPU-Tage Kernel für `1,2·10⁴` native CPU-Sekunden): 2–18 CPU-Jahre allein für die Partnersuche. V.
- Ein Zertifikat der Vollständigkeit bräuchte mindestens einen Eintrag je Spezies lateinischer Quadrate: über `1,9·10¹⁰` Einträge, mehr als 0,5 TB. Dazu käme ein in Lean bewiesener Erzeuger aller Spezies. V.

### 1.4 Richtung 3: eine kleinere Voraussetzung

**Kandidaten.**

| Voraussetzung | trägt | Quelle, Absicherung | Urteil |
|---|---|---|---|
| H8: vier Ebenen der Ordnung 9 (LKT 1991) | `t = 4, 5`; Satz L | klassisch; EWs eigene Aufzählung findet dieselben 7 Spezies von 8-MOLS (Abgleich mit Owens–Preece, EW §7) | reicht nicht für `t = 6, 7` |
| H5: 56 Spezies von 5-MOLS(9) | zusätzlich `t = 6` | EW | reicht nicht für `t = 7` |
| H4: 96 Spezies von 4-MOLS(9) | alles | EW, zweimal gerechnet; gemeinsamer Code: Erzeuger der Quadrate und Isomorphiefilter (EW §7) | heutiger Stand |
| H2nm: 433 nicht maximale 2-MOLS(9) | alles, mit kleinen Erweiterungsrechnungen | EW, derselbe Lauf | größere Liste, kein Gewinn |
| H3D: 6 Klassen von `(7, 9³, 5)` | `t = 7` ohne K7.1 | Nr. 330 selbst | zirkulär |
| **HP: jedes 4-MOLS(9) enthält ein planares Quadrat** | alles, mit Zusatzrechnung B4 | EW-Daten (hier nachgerechnet); EW Tab. 14 für die maximalen | echt schwächer als H4, gleiche Quelle |

**Befund zu den 96 Spezies (R, `planar.py`, `planar_output.txt`).** Ein lateinisches Quadrat heißt planar, wenn es als Spaltentripel in einer affinen Ebene der Ordnung 9 vorkommt (11 Spezies, die Arten a–k von Owens–Preece; nachgerechnet: 11).
- **Jedes der 96 4-MOLS(9) enthält unter seinen 20 Quadraten mindestens 2 planare.** Für die 22 maximalen steht das bei EW (Tab. 14 und Text dazu); für die 74 nicht maximalen ist es hier gerechnet.
- Alle 96 haben eine Automorphismengruppe gerader Ordnung (kleinste Ordnung 4).
- Genau 28 Spezies sind „paarweise planar“ (alle 15 Paare kommen in einer Ebene vor): die 27 einbettbaren und `EWmax5:6/−2`. **Alle 8 fortsetzbaren Spezies liegen in diesen 28.**
- Kontrollen im selben Lauf: 96 = 74 + 22, 27 einbettbar, 11 planare Quadrate, 23 Paare aus Ebenen.

**Folgerung (Zerlegung H, auf den Daten R).** Sei
> **HP:** Jedes 4-MOLS(9) enthält drei Spalten, deren lateinisches Quadrat zu einem der 11 planaren Quadrate paratop ist.

- H4 ⇒ HP (Rechnung oben).
- HP ⇒ H4, sofern die Rechnung **B4** das Erwartete liefert: Zu jedem der 11 planaren Quadrate alle Tripel paarweise orthogonaler Partner bestimmen und zeigen, dass jedes entstehende 4-MOLS zu einem der 96 Vertreter äquivalent ist. B4 ist nicht gerechnet.
- HP ist echt schwächer: HP sagt nichts über 4-MOLS mit planarem Quadrat, das leistet B4 selbst. Die Voraussetzung im Lean-Satz schrumpft von 96 Datensätzen zu je vier Quadraten auf einen Satz und 11 Quadrate.
- **Grenzen.** HP ist nicht klassisch und nicht besser abgesichert. Ein Gegenbeispiel wäre ein 4-MOLS(9) aus lauter nicht planaren Quadraten; das schließt nur die EW-Durchmusterung aus. Bei 3-MOLS(9) gibt es solche Mengen (39 maximale vom Typ N, EW Tab. 14).
- **Kosten.** B4 startet von 11 statt `1,9·10¹⁰` Quadraten. Das Quadrat der elementar-abelschen Gruppe hat 12 445 836 Partner (EW §3, nativ 17 s). Mit Wurzel-Symmetrie erwarte ich die Größenordnung von K7.1 oder darunter. V, nicht gemessen.

**Was nicht geht.**
- Ein Handlemma „jeder Zweierschnitt eines `(7, 9³, 5)`-Codes enthält ein planares Quadrat“ (oder ist paarweise planar) würde HP auf das Nötige verkleinern und B4 auf 28 Spezies. Ich habe keinen Beweisansatz. Die Beobachtung „alle 8 fortsetzbaren sind paarweise planar“ ist statistisch deutlich (unter Unabhängigkeit etwa `2·10⁻⁵`), fällt aber fast mit „einbettbar“ zusammen. V.
- Eine Voraussetzung, die sich im Kernel nachrechnen ließe und H4 ersetzt, gibt es nach §1.3 nicht.

## Teil 2: weiterführende Punkte

1. **B4 nativ messen, dann zwischen H4 und HP entscheiden.** Alle 4-MOLS(9) bestimmen, die eines der 11 planaren Quadrate enthalten (Transversalen, 1-Partitionen, Tripel orthogonaler Partner, Isomorphiezertifikate gegen die 96). Vorhersage: genau die 96 Spezies. Gemessen wird die Knotenzahl mit und ohne Symmetrie. Liegt sie in der Größenordnung von K7.1, ist HP + B4 eine Alternative zu H4 im Lean-Satz. Nebenertrag: eine zweite, vom EW-Katalog der 4-MOLS unabhängige Herleitung der 96 Vertreter aus HP. Aufwand: klein (Minuten Rechenzeit, V).
2. **Staffelung im Lean-Satz sichtbar machen.** Satz L und `t ∈ {2, 3, 4, 5, 8}`, `t ≥ 9` als eigene Sätze führen, die nur die Ebenen voraussetzen; `t = 6, 7` unter H4 bzw. HP. Das kostet keine zusätzliche Rechnung, denn K7.1 auf den 27 einbettbaren Spezies ist Teil von K7.1. Für `t = 5` ohne H4 müsste Bruck/Shrikhande (Defizienz 2) von Hand in Lean stehen; das ist ein eigener, nicht kleiner Handbeweis.
3. **Vier-Punkt-Stufe als letzter klassifikationsfreier Test.** 15 Typen je Koordinate, `C(25,14) = 4 457 400` Konfigurationen bei `n = 11`, rund `1,9·10⁵` Bahnen. Erst die billige Stufe: Design-Gleichungen und Ganzzahligkeit je Tripel (wie `paar.py`, dünne exakte Elimination, Stunden). Nur wenn dort ein fest bestimmter Wert gebrochen oder negativ ist, lohnt die Quadrupel-SDP. Erwartung: gering (V); Grund: Die Tripelstufe hat bei `t = 7` einen inneren Punkt, und freie Parameter sitzen genau dort, wo ein Wort mit mehr als `k` Koordinaten an die Bezugswörter gebunden ist. Abbruchkriterium: kein gebrochener oder negativer fest bestimmter Wert auf der Tripel-Ganzzahligkeitsstufe.

## Kontrollen und Reproduktion

- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK; `git diff origin/main -- verifiers/` leer. Kein Array, kein Verifier-Lauf nötig.
- `run_all.sh`: 53 s, ein Prozess, zwei Läufe bytegleich. `planar.py`: 29 s, braucht `dreadnaut` (nauty 2.8.8) und die Daten aus `mds_q9_t7/`.
- Hardware: Cloud-Container, 4 Threads, 15 GiB; Python 3.13, python-flint 0.9.0, SciPy 1.18.1 (HiGHS). Gleitkomma dient nur als Vorschlag (Zentrum, MILP-Punkt); jedes Urteil ist exakt nachgerechnet, außer „lösbar“ in (b) bei Zeitüberschreitung (kam nicht vor).
- Nicht gerechnet: B4; die Vier-Punkt-Stufe; Satz L als eigener Lauf (er ist aus `mds_q9_t7/output.txt` abgelesen).

## HANDOVER

```
branch: claude/h4-moonshot
commit: siehe PR
target: E (MDS q = 9) ohne H4 oder mit schwaecherer Voraussetzung
ergebnis: kein Weg ohne H4; Tripelstufe exakt blind fuer (11, 9^t, 12-t), t = 3..8 (drei Relaxationen);
  Suche ueber Zweierschnitte ohne Gewinn (EW >= 1,6e7 CPU-s gegen K7.1 1,2e4); H4 ersetzbar durch
  HP (jedes 4-MOLS(9) enthaelt planares Quadrat) plus Rechnung B4 (nicht gerechnet)
live_record: keiner
run_log (letzte 3, unveraendert): nicht geaendert (Auftrag)
gate_status: verifiers SHA 3/3 OK, git diff origin/main -- verifiers/ leer; kein Array
files: neu docs/fernziel/H4_MOONSHOT_FABLE.md, scripts/fernziel/h4_moonshot/ (9 Dateien) / geaendert keine /
  geschuetzte Pfade: leer
deviations: ANSAETZE/INDEX nicht geaendert (wie bei den Vorberichten, Abnahme traegt ein); nauty per apt
  nachinstalliert (2.8.8); B4 und Vier-Punkt-Stufe nicht gerechnet; Budget ca. 3 h Wanduhr, Rechnung < 10 min
unverified: Blockformeln nur gegen volle Matrizen bis q^n = 256 und an RS-Codes geprueft (R); freie Parameter =
  Konfigurationen mit > k gebundenen Koordinaten (R an 4 Zellen, Grund Skizze); Satz L aus Nr.-330-Ausgabe
  abgelesen (R, nicht neu gerechnet); Kernel-Hochrechnungen 2-18 CPU-Jahre und Groesse von B4 (V);
  Zwei-Schichten-Keime ca. 1e10 (V); nichts gegengelesen
repro: cd scripts/fernziel/h4_moonshot && sha256sum -c SHA256SUMS && ./run_all.sh 2>/dev/null | diff - output.txt
  && python3 planar.py | diff - planar_output.txt
decision_question: (1) B4 nativ messen (Vorhersage: 96 Spezies aus 11 planaren Quadraten, Knoten in der
  Groessenordnung von K7.1 = 1,3e8 oder darunter)? (2) Danach H4 (96 Datensaetze) oder HP (1 Satz, 11 Quadrate)
  + B4 als Voraussetzung im Lean-Satz? (3) Satz L und t notin {6,7} als eigene, nur von den Ebenen abhaengige
  Saetze fuehren?
```
