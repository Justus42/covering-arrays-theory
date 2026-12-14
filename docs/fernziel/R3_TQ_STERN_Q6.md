# Stern zu Kosten `q−1` in lateinischen Würfeln der Ordnung 6: existiert nicht

**Auftrag:** [`AUFTRAG_STERN_Q6.md`](auftraege/AUFTRAG_STERN_Q6.md), bearbeitet in Claude Code am 14.12.2026, Branch `claude/stern-q6`. Code und unveränderte Rohausgaben: [`scripts/fernziel/stern_q6/`](../../scripts/fernziel/stern_q6/).

**Ergebnis (Teilfrage 1):** Es gibt **keinen** lateinischen Würfel der Ordnung `q = 6`, in dem ein 4-Flach einen Stern `F₁₂ ∪ F₁₃ ∪ F₁₄` enthält und nur den Überschuss `e_K = q−1 = 5` hat. Damit gilt das auch für jedes Kreuz: Nach Lemma K, Teil 1, erzwingt ein Kreuz mit `e_K = q−1` den Stern.

Die Aussage ist dreifach belegt. Jeder Beleg hat einen von `drat-trim` geprüften DRAT-Beweis, und die drei Belege brauchen verschieden viel Handargument:
1. **volles Modell:** braucht nur die Umformung von (K) und die Normierung, §2a, b;
2. **Kern-Modell ungeteilt:** braucht zusätzlich die Struktur von `W`, §2c;
3. **283 Klassen:** braucht zusätzlich die Symmetrie, §2d.

Am wenigsten Handargument braucht Beleg 1.

| Aussage | Ergebnis | Belegart (Vorschlag) | Stelle |
|---|---|---|---|
| Kein Stern zu Kosten `q−1` für `q = 6` (jeder lateinische Würfel), Hauptbeleg: volles Modell | UNSAT (Kissat 848 s bzw. 872 s); DRAT 1,37 GB, `drat-trim` `s VERIFIED` (568 s) | **Rechnung mit geprüftem Zertifikat** + §2a, b; Vorschlag B nach Gegenlese von §2a, b | §2, §3.3 |
| dasselbe, zerlegt in 283 Klassen von `Λ` | jede Klasse UNSAT in ≤ 0,57 s, jeder DRAT-Beweis `s VERIFIED` | Rechnung mit Zertifikat + §2a–d | §2, §3.3 |
| Gegenprobe ohne Zerlegung: Kern-Modell `q = 6` ungeteilt, ohne Symmetriebrechung | UNSAT (Kissat, 373 s); DRAT 626 MB, `drat-trim` `s VERIFIED` (543 s) | Rechnung mit geprüftem Zertifikat + §2a–c | §3.3 |
| `q = 3, 4, 5` (beide Modelle, und `q = 4, 5` zerlegt mit DRAT) | UNSAT, stimmt mit CP-SAT aus Schubfach 2 überein | Rechnung mit Zertifikat (`q = 4, 5` zerlegt) | §3.2 |
| Kernbedingung allein (ohne Würfel) nach Klassen | `q = 5`: 1 von 15 Klassen von `Λ` lösbar; `q = 6`: 4 von 283 | Rechnung (Lösungen nachgeprüft, UNSAT ohne Zertifikat) | §3.2 |
| Teilfrage 2: Stern zu Kosten `q−1` in keinem lateinischen Würfel, jedes `q` | **nicht** bewiesen; keine einfache Begründung gefunden | offen | §4 |

## 1. Problem

Bezeichnungen wie in [Schubfach 2](claude/R3_TQ_SCHUBFACH2_FABLE.md) §5. Im W-Bild (Koordinate 1 wird Farbe) ist gefragt nach

- einer lateinischen Färbung `λ: [q]³ → [q]` (jede Achsengerade regenbogenfarbig), und
- einer Menge `W ⊆ [q]³` mit
  - (S) `W` enthält die drei Achsengeraden durch `0`,
  - (G) `W` trifft jede Achsengerade,
  - (E) jede Farbklasse von `W` trifft jede Ebene `{x_i = c}`,
  - (K) `|W| = q² + q − 1`.

Das ist genau die Lage aus `stern_nichtlinear.py` (Schubfach 2, dort CP-SAT nach 300 s `UNKNOWN` für `q = 6`).

## 2. Reduktion und Zerlegung (Handargument)

**(a) (K) als Klauseln.** Die `q²` Geraden einer Richtung zerlegen `[q]³`. Die Achse trägt `q` Punkte von `W`, jede andere nach (G) mindestens einen. Also ist (K) gleichwertig mit: Jede Gerade außer der Achse trägt genau einen Punkt von `W`. Das gilt dann in jeder der drei Richtungen. Im Modell `voll` steht nur die Fassung für Richtung 1.

**(b) Normierung.** Die Koordinatenwerte werden so umbenannt, dass der Sternpunkt `0` ist, die Farben so, dass `λ(c,0,0) = c`, und die Werte von `x₂`, `x₃` mit festem `0` so, dass `λ(0,c,0) = λ(0,0,c) = c`. Das erhält (S), (G), (E), (K) und die Lateinizität. Es ist dieselbe Normierung wie in `stern_nichtlinear.py`.

**(c) Struktur von `W`** (Lemma K, Teil 1, hier unter der Voraussetzung (S) direkt). Ein Punkt mit genau einer Nullkoordinate, etwa `(x, y, 0)` mit `x, y ≠ 0`, liegt auf der Geraden `(·, y, 0)`. Diese enthält schon den Achsenpunkt `(0, y, 0)`. Nach (a) ist also `(x, y, 0) ∉ W`. Damit ist `W` = Stern ∪ `W′` mit `W′ ⊆ {1..q−1}³`. Jede Gerade mit zwei festen Koordinaten `≠ 0` trägt genau einen Punkt von `W′`. Also ist `W′` der Graph eines lateinischen Quadrats `Λ` der Ordnung `q−1` auf `{1..q−1}`. Umgekehrt erfüllt jedes solche `W` die Bedingungen (S), (G), (K). Das ist das Modell `kern`.

**(d) Symmetrien.** Zwei Arten von Abbildungen führen Lösungen in Lösungen über und erhalten die Normierung:

- Simultane Umbenennung `π ∈ S_{q−1}` der Werte `1..q−1` in allen drei Koordinaten und in den Farben (`π(0) = 0`): `λ′(πx, πy, πz) = π λ(x, y, z)`. Dabei wird `Λ` zu `Λ^π(πx, πy) = π Λ(x, y)`.
- Vertauschung `σ ∈ S₃` der drei Raumkoordinaten. Dabei geht der Graph von `Λ` in eine Konjugierte (Parastrophe) über.

Geraden gehen in Geraden über, Ebenen in Ebenen und Farbklassen in Farbklassen. Die Achsen bleiben Achsen und `λ(c e_i) = c` bleibt erhalten. Deshalb genügt je Bahn von `Λ` unter `G = S_{q−1} × S₃` ein Vertreter. `lam_klassen.py` erzeugt alle lateinischen Quadrate der Ordnung `q−1`. Es zerlegt sie in Bahnen und prüft, dass die Summe der Bahnlängen die Anzahl aller Quadrate ist:

| `q` | lateinische Quadrate der Ordnung `q−1` | Bahnen unter `G` |
|---|---|---|
| 4 | 12 | 3 |
| 5 | 576 | 15 |
| 6 | 161 280 | 283 |

**(e) Folgerung.** Gibt es einen Stern zu Kosten `q−1`, so hat nach (b)–(d) die Instanz `kern` mit `Λ` = einem der Bahnvertreter eine Lösung. Für `q = 6` sind alle 283 Instanzen unlösbar, jede mit geprüftem DRAT-Beweis.

Nicht maschinell geprüft sind nur (a)–(d). Das sind elementare Schritte (Gegenlese erbeten). Für den Hauptbeleg (volles Modell, §3.3) genügen (a) und (b).

## 3. Rechnungen

### 3.1 Kodierung

`stern_cnf.py` schreibt die CNF. Variablen sind `s(p)` (Punkt in `W`), `λ(p, a)` (one-hot) und `t(p, a) ↔ s(p) ∧ λ(p, a)`. Im Modell `kern` kommt `Λ(x, y, d)` hinzu.

- Lateinisch: genau eine Farbe je Zelle, jede Farbe genau einmal je Gerade, paarweise kodiert.
- (G): eine Klausel je Gerade. (E): eine Klausel `∨ t(p, a)` je Ebene und Farbe. (S) und die Normierung als Einheitsklauseln.
- `voll`: (K) als „höchstens ein Punkt“ auf jeder Geraden der Richtung 1 außer der Achse (§2a). Keine Symmetriebrechung.
- `kern`: `s(p) ↔ Λ(p)` auf `{1..q−1}³`, `s = 0` auf Punkten mit genau einer Nullkoordinate, `Λ` lateinisch. Mit `--lam` wird `Λ` durch Einheitsklauseln festgelegt.
- `--nur-W` (Kontrolle): Statt „λ lateinisch“ gilt nur „zwei Punkte von `W` auf einer Geraden haben verschiedene Farben“. Das ist die Kernbedingung ohne lateinische Fortsetzung (wie `stern_kern.py`).

Werkzeuge:
- Kissat 4.0.4 (`arminbiere/kissat` @ `8af8e56`). Deterministisch, Standardparameter, kein Seed nötig.
- `drat-trim` (`marijnheule/drat-trim` @ `2e3b2dc`, `drat-trim.c` SHA-256 `d834b649…a1a0c2ee`).
- Python 3.13. Keine Abhängigkeit außer der Standardbibliothek.

### 3.2 Kontrollen

| Instanz | erwartet | Ergebnis | Rohausgabe |
|---|---|---|---|
| `--nur-W`, `voll`, `q = 3, 4` | unlösbar (`stern_kern.py`) | UNSAT | `roh/kontrolle_nurW_q3/4.txt` |
| `--nur-W`, `voll`, `q = 5, 6` | lösbar (`stern_kern.py`) | SAT (0,7 s / 4,0 s) | `roh/kontrolle_nurW_q5/6.txt` |
| `--nur-W`, `voll`, `q = 7, 8` | lösbar | von Hand abgebrochen nach 282 s bzw. ohne Ergebnis, um Kerne frei zu machen | `roh/kontrolle_nurW_q7/8.txt` |
| `voll`, `kern`, `q = 3, 4, 5` | unlösbar (CP-SAT, Schubfach 2) | UNSAT (bis 3,3 s) | `roh/voll_q*.txt`, `roh/kern_q*.txt` |
| zerlegt, `q = 4` (3 Klassen), `q = 5` (15 Klassen) | unlösbar | alle UNSAT, alle DRAT `VERIFIED` | `roh/zerlegung_q4*`, `roh/zerlegung_q5*` |
| `kern --nur-W` je Klasse, `q = 5` | `stern_kern.py` lösbar | 1 von 15 Klassen SAT (Klasse 011), Lösung nachgeprüft | `roh/kontrolle_kern_klassen_q5.txt` |
| `kern --nur-W` für **alle** 576 Quadrate `Λ`, `q = 5` (Probe zu §2d) | lösbare Menge ist Vereinigung von Bahnen | 2 lösbar, genau die Bahn von Klasse 011 (Länge 2); `G`-invariant | `roh/kontrolle_invarianz_q5.txt` |
| `kern --nur-W` je Klasse, `q = 6` | `stern_kern.py` lösbar | 4 von 283 Klassen SAT (004, 005, 033, 200), Lösungen nachgeprüft | `roh/kontrolle_kern_klassen_q6.txt` |

Die letzten beiden Zeilen sind die Positivkontrolle der Zerlegung: Die Kernbedingung ist für manche Klassen erfüllbar, und `pruefe_kern.py` prüft jede gefundene Lösung direkt an der Definition. Unerfüllbar wird es erst durch die lateinische Fortsetzung. Für `q = 6` scheitert sie an genau diesen vier Klassen von `Λ`.

### 3.3 Hauptlauf `q = 6`

- **Zerlegt** (`zerlegung.sh 6 2 1800` mit `PROOF=1`): 283 Instanzen, je CNF 2 933 Variablen und 19 139 Klauseln. Alle sind UNSAT. Kissat braucht je Instanz höchstens 0,57 s, zusammen 66 s. Jeder DRAT-Beweis (Text, höchstens 1,0 MB, zusammen 186 MB) wurde von `drat-trim` mit `s VERIFIED` geprüft (zusammen 79 s) und danach gelöscht. Rohausgabe je Klasse mit CNF-SHA-256, DRAT-SHA-256 und drat-trim-Urteil: `roh/zerlegung_q6/k001.txt` … `k283.txt`. Übersicht: `roh/zerlegung_q6.txt` (SHA-256 `84474c11…07b44658`). Liste der Klassen: `roh/lam_klassen_q6.txt` (SHA-256 `a479a857…5e2889b61c3a4641`).
- **Gesamtbilanz** (`bilanz.py 6`): `q=6: 283 von 283 Klassen UNSAT mit geprueftem DRAT-Beweis und passender CNF`. Das Skript erzeugt jede CNF neu und vergleicht die SHA-256 mit der Rohausgabe.
- **Kern-Modell ungeteilt** (ohne Symmetriebrechung, also ohne §2d): UNSAT nach 374 s (`roh/kern_q6.txt`). Wiederholung mit binärem DRAT (626 067 922 Byte, SHA-256 `9201617f…3c6602cc`): Kissat 373 s, `drat-trim` `s VERIFIED` nach 543 s (`roh/kern_q6_drat.txt`). Der Beweis wurde danach gelöscht; er entsteht mit Kissat 4.0.4 deterministisch neu.
- **Volles Modell** (ohne §2c und §2d): UNSAT nach 848 s (`roh/voll_q6.txt`). Wiederholung mit binärem DRAT (1 373 380 694 Byte, SHA-256 `3f7a4bd3…6096704b`): Kissat 872 s, `drat-trim` `s VERIFIED` nach 568 s (`roh/voll_q6_drat.txt`). Der Beweis wurde danach gelöscht.
- **CNF-Kopfzeile.** `roh/voll_q6.txt` und `roh/kern_q6*.txt` liefen vor dem Einbau von `--lam`. Ihre CNF unterscheidet sich von der heute erzeugten nur in der Kommentarzeile 1 (`… nur_W=False` statt `… nur_W=False lam=None`), daher die abweichende SHA-256 (für `voll` mit `diff` geprüft). Alle Klauseln sind gleich.

**Laufzeit gesamt:** 12:17–13:00 UTC, also etwa 45 min Wandzeit auf 4 Kernen. Größte Posten: volles Modell 848 s + 872 s (mit DRAT) + 568 s `drat-trim`; Kern-Modell 374 s + 373 s + 543 s; Zerlegung 66 s + 79 s. Das Budget von 2 h ist nicht ausgeschöpft.

Hardware: Cloud-Container, Intel Xeon 2,1 GHz, 4 Threads. Bis zu vier Kissat-Läufe liefen gleichzeitig. Durchsatz in `moves/sec` entfällt (SAT, keine lokale Suche).

## 4. Teilfrage 2: strukturelle Begründung

Ich habe keine gefunden, die einfach wäre. Was die Rechnung zeigt:

- Die Schwierigkeit liegt nicht in der Kernbedingung allein. Nach §2 bilden in jeder Ebene `{x_i = c}`, `c ≠ 0`, die `q` Punkte von `W` eine Transversale des lateinischen Quadrats `λ|_{x_i = c}`. Dazu gehören der Sternpunkt `c e_i` und `q−1` Punkte von `W′`. Für `q = 5, 6, 7, 8` gibt es Paare `(Λ, μ)` mit diesen Farbtransversalen (`stern_kern.py`, und hier 1 bzw. 4 Klassen für `q = 5, 6`).
- Unerfüllbar wird es erst durch die Bedingung, dass sich die `3(q−1)` Transversalen zu **einem** lateinischen Würfel fortsetzen lassen. Diese Bedingung wirkt global: Jede Zelle von `W′` liegt in drei der Ebenen.
- In Gruppenhüllen sieht man den Widerspruch direkt (Lemma K, Teil 3). Allgemein bräuchte man ein Paritäts- oder Zählargument über die Transversalen aller `3(q−1)` Ebenen. Ein solches Argument habe ich nicht.

Belegt sind also nur die Fälle `q ≤ 6` und die Gruppenhüllen. Für allgemeine lateinische Hüllen mit `q ≥ 7` ist die Frage offen. Das ist der nächste rechenbare Fall. Die Zerlegung skaliert schlechter: Es gibt 812 851 200 lateinische Quadrate der Ordnung 6, etwa 5 000-mal so viele wie der Ordnung 5; die Bahnen unter `G` müsste man über Isotopie- und Hauptklassen statt durch volle Aufzählung bilden. Für `q = 7` lohnt sich zuerst ein Filter mit der Kernbedingung je Klasse.

## 5. Belegart (Vorschlag)

- „Kein Stern zu Kosten `q−1` für `q = 6`“: **Rechnung mit geprüftem DRAT-Zertifikat** (volles Modell) plus zwei elementare Umformungen (§2a, b). Nach Gegenlese von §2a, b schlage ich B vor, wie bei anderen Rechnungen mit prüfbaren Zertifikaten (vgl. `P8-Q4-MIN22`). Die DRAT-Dateien liegen nicht im Repo (0,6 bzw. 1,4 GB), sie entstehen mit Kissat 4.0.4 deterministisch neu; ihre SHA-256 stehen in den Rohausgaben.
- Die ungeteilten Läufe sind unabhängige Gegenproben. Das Kern-Modell ohne §2d hat einen geprüften DRAT-Beweis; es braucht also nur §2a–c. Das volle Modell braucht nur §2a, b (Umformung von (K) und Normierung) und hat ebenfalls einen geprüften DRAT-Beweis. Das ist der Hauptbeleg.
- Damit ist Schubfach 2, §5.3, „`q = 6` offen“ erledigt. Lemma K gilt also für **jede** lateinische Hülle mit `q ≤ 6`: Ein Kreuz im 4-Flach kostet dort mehr als `q−1`.

## 6. Reproduktion

```bash
cd scripts/fernziel/stern_q6
# Kissat 4.0.4 und drat-trim bauen (siehe §3.1), Pfade setzen:
export KISSAT=/pfad/kissat DRATTRIM=/pfad/drat-trim
python3 lam_klassen.py 6 > roh/lam_klassen_q6.txt      # 283 Klassen, Probe 161280
PROOF=1 ./zerlegung.sh 6 2 1800                         # 283 x UNSAT + DRAT VERIFIED
python3 bilanz.py 6                                     # Gesamtbilanz, Exit 0
./loese.sh kern_q6 6 --modell kern                      # Gegenprobe ungeteilt (PROOF=1 wie oben)
./loese.sh voll_q6 6 --modell voll                      # Hauptbeleg (mit PROOF=1: DRAT, dann drat-trim)
./kontrolle_kern_klassen.sh 6 > roh/kontrolle_kern_klassen_q6.txt
python3 kontrolle_invarianz.py $KISSAT                  # Probe zu §2d (q = 5)
```

Die CNF-Dateien (`cnf/`) werden nicht versioniert. Sie entstehen deterministisch neu, und ihre SHA-256 stehen in den Rohausgaben.
