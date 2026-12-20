# NACHOPT-4250 (Opus): Nachoptimierung von `CA(4250; 5, 7, 5)`

> **Ergebnis.**
> - **Kein Array mit `N ≤ 4249`.** Das beste Array bleibt das Ausgangsarray `CA(4250; 5, 7, 5)` (`results/phase7/CA_4250_5_7_5.txt`, SHA-256 `0fb696c8…`).
> - **Don't-cares: 0 von 29 750 Einträgen.** Jede Zeile deckt mindestens 5 Fünfer-Tupel als einzige, und deren Einträge belegen in jeder Zeile alle 7 Spalten. Darum gibt es kein verschmelzbares Zeilenpaar (0 von 9 029 125 Paaren).
> - **Lokale Suche bei `N = 4249`:** Nach dem Streichen einer am wenigsten benötigten Zeile sind 5 Tupel offen. Kein Lauf kam darunter: 23 SA-Läufe, zusammen etwa 101 CPU-Minuten.
> - **Automorphismengruppe:** Ordnung 125, nämlich genau die Translationen um Polynome vom Grad ≤ 2 auf den fünf Auswertungsspalten. Es gibt 34 Zeilenbahnen zu je 125 Zeilen, und alle Spalten bleiben fest. Keine Bahn ist entbehrlich: Streicht man eine ganze Bahn (`N = 4125`), bleiben 625 Tupel offen. Bei Bahnsuche unter Untergruppen der Ordnung 5 (Ziel `N = 4245`) sind von 25 offenen Tupeln aus keine Verbesserungen gefunden worden.
> - **Belegart:** Heuristische Suche erfolglos, Zielwert nicht erreicht (Ursache in §5). Das ist keine Nichtexistenzaussage. Nichts eingereicht, keine Meldung nach außen. Wie beauftragt sind `docs/THEOREMS.md`, `docs/RUN_LOG.md` und `STATUS.md` nicht geändert; die Kurzzeile steht in §7.

- **Datum / Phase:** 20.12.2026, Fernziel (Obergrenze `(5,7,5)`). Ausführung: Claude Code (Cloud), eine Sitzung, Basis `main @ 9a4234e`.
- **Lauf-ID:** `NACHOPT-4250-OPUS`. **Zielzelle:** `CA(N; 5, 7, 5)`, Ziel `N ≤ 4249`.
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne, gcc 13.3 `-O2`, Python 3 (pynauty 2.8.8.1 nur für §3).
- **Zeit:** Rechnung 10:28–10:59 UTC, rund 31 min Wandzeit auf bis zu 4 Kernen, also etwa 101 CPU-Minuten (Grenze etwa 2 h). Danach folgten Prüfung und Bericht.
- **Code und Logs:** [`scripts/fernziel/nachopt_4250/`](../../scripts/fernziel/nachopt_4250/), Logs in `out/`, Prüfsummen in `SHA256SUMS`, Befehle in [`laeufe.sh`](../../scripts/fernziel/nachopt_4250/laeufe.sh).

## 0. Ausgangsarray

`CA(4250; 5, 7, 5)` ist der Lift `L_5(R)` der 34 Vertreter `R = data/phase7/R_q5_m34.txt`, erzeugt mit `scripts/phase7_lift.py`. Jede Zeile hat die Form `(P(0), …, P(4), a, b)` mit `P(x) = a0 + a1 x + a2 x² + c x³ + d x⁴` über GF(5), wobei `(c, d, a, b) ∈ R` und `(a0, a1, a2)` frei ist. Damit besteht das Array aus 34 Nebenklassen zu je 125 Zeilen (periodisch, Korang 4; vgl. [Übergabe](../UEBERGABE_R3R4_2026-12-10.md)).

Tupelvielfachheiten über alle 21 · 3125 = 65 625 Paare aus Spaltenmenge und Tupel ([`out/dontcare_4250.txt`](../../scripts/fernziel/nachopt_4250/out/dontcare_4250.txt)):

| Vielfachheit | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Anzahl | 47 750 | 12 375 | 5 250 | 250 |

Knapp drei Viertel aller Tupel sind also nur einmal gedeckt. Der Überschuss beträgt 23 625 Deckungen, das sind 1125 Zeilen zu je 21 Tupeln (4250 − 3125). Er ist aber so verteilt, dass jede Zeile mindestens 5 Tupel als einzige deckt; er lässt sich nicht in einer Zeile sammeln.

## 1. Don't-care-Analyse und Zeilen-Verschmelzung

Programm: [`dontcare.c`](../../scripts/fernziel/nachopt_4250/dontcare.c). Ein Eintrag `(r, j)` ist **Pflicht**, wenn es eine Spaltenmenge `S ∋ j` gibt, auf der Zeile `r` ihr Tupel als einzige deckt. Alle übrigen Einträge sind Don't-cares, also frei änderbar, ohne Deckung zu verlieren. Zwei Zeilen sind **verschmelzbar**, wenn ihre Pflichteinträge auf gemeinsamen Spalten übereinstimmen. Eine verschmolzene Zeile deckt alle einzig gedeckten Tupel beider Zeilen, und die übrigen Tupel bleiben von anderen Zeilen gedeckt.

| Größe | Wert |
|---|---|
| Don't-cares | **0** von 29 750 |
| Zeilen nach Zahl der Pflichteinträge | 7: alle 4250 |
| Zeilen nach Zahl einzig gedeckter Tupel | 5: 125, 6: 625, 7: 1000, 8: 125, 13: 250, 14: 625, 15: 750, 16: 625, 17: 125 |
| am wenigsten benötigte Zeile | Index 1875 (Dateizeile 1876, `0 2 1 4 3 4 0`), 5 einzige Tupel; dazu 124 weitere mit 5 |
| verschmelzbare Paare | **0** |

Die 125 Zeilen mit nur 5 einzigen Tupeln bilden genau eine Nebenklasse, nämlich den Vertreter `(c, d, a, b) = (2, 0, 4, 0)` (Indizes 1875–1999). Selbst diese 5 Tupel überdecken zusammen alle 7 Spalten. Das Post-Optimierungsverfahren (Don't-cares markieren, Zeilen verschmelzen) hat also keinen Ansatzpunkt. Methode 1 bringt nichts.

## 2. Lokale Suche bei fester Zeilenzahl 4249

Programm: [`sa4249.c`](../../scripts/fernziel/nachopt_4250/sa4249.c), nur Standardbibliothek. Start ist das 4250er ohne die Zeile mit Index 1875 (5 offene Tupel); Varianten streichen 1876, 1877 (ebenfalls 5) oder 250 (6 einzige Tupel). Kosten sind die offenen Paare aus Spaltenmenge und Tupel. Pro Zug wird ein offenes Tupel `(S, τ)` gezogen. Dann gibt es drei Zugarten:

- `cand > 0`: so viele Zufallszeilen; jede bekommt auf `S` das Tupel `τ` (bis zu 5 Einträge ändern sich), die beste wird nach Metropolis angenommen.
- `cand = 0`: alle Zeilen, die `τ` auf `S` bis auf **genau eine** Stelle schon tragen (Abstand-1-Zug, ein Eintrag ändert sich), davon die beste.
- `cand = −1`: eine zufällige solche Abstand-1-Zeile, Metropolis.

Die Temperatur fällt geometrisch von `T0` auf `T1` je Stufe (`stage` Züge) und beginnt dann neu.

| Lauf | gestrichen | Zug | T0 → T1, Stufe | Zeit | Durchsatz (Züge/s) | bester `unc` | Ende |
|---|---|---|---|---|---|---|---|
| sw_0.5_4 | 1875 | cand 4 | 0,5 → 0,05, 5·10⁶ | 40 s | 1,2·10⁶ | 5 | 6 |
| sw_0.3_8 | 1875 | cand 8 | 0,3 → 0,05 | 40 s | 6,3·10⁵ | 5 | 5 |
| sw_0.25_1 | 1875 | cand 1 | 0,25 → 0,02 | 40 s | 4,9·10⁶ | 5 | 6 |
| sw_0.15_4 | 1875 | cand 4 | 0,15 → 0,02 | 40 s | 1,3·10⁶ | 5 | 5 |
| l_0.6 | 1875 | cand 4 | 0,6 → 0,08, 3·10⁷ | 300 s | 1,2·10⁶ | 5 | 7 |
| l_0.7 | 1875 | cand 4 | 0,7 → 0,08 | 300 s | 1,2·10⁶ | 5 | 5 |
| l_0.8 | 1875 | cand 4 | 0,8 → 0,08 | 300 s | 9,6·10⁵ | 5 | 579 |
| l_1.0 | 1875 | cand 4 | 1,0 → 0,08 | 300 s | 9,0·10⁵ | 5 | 924 |
| d1_0.5 … d1_3.0 (4 Läufe) | 1875 | cand 0 | 0,5 / 1 / 2 / 3 → 0,2, 3·10⁵ | je 60 s | 3,5–4,3·10⁴ | 5 | 5–7 |
| r_m1_10 | 1875 | cand −1 | 1,0 → 0,2, 2·10⁶ | 600 s | 3,0·10⁴ | 5 | 1575 |
| r_m1_20 | 1875 | cand −1 | 2,0 → 0,3 | 600 s | 2,5·10⁴ | 5 | 4041 |
| r_c4_07 | 1875 | cand 4 | 0,7 → 0,1, 6·10⁷ | 600 s | 1,2·10⁶ | 5 | 47 |
| f_a | 1876 | cand 0 | 1,0 → 0,2, 3·10⁶ | 600 s | 3,5·10⁴ | 5 | 7 |
| f_b | 1877 | cand 0 | 0,5 konstant | 600 s | 3,6·10⁴ | 5 | 5 |
| f_c | 250 | cand 4 | 0,6 → 0,1, 6·10⁷ | 600 s | 1,2·10⁶ | 5 (Start 6) | 46 |

Seeds stehen in `laeufe.sh` und in der ersten Logzeile. Das Bild ist in allen Varianten gleich:

- **Kalt (T ≤ 0,7) oder Bestzug:** Die Suche wandert auf einem Plateau von 5–7 offenen Tupeln. Das „Loch“ wird verschoben, aber nie kleiner als 5.
- **Heiß (T ≥ 0,8) oder Zufallszug:** Die Struktur schmilzt auf Hunderte bis Tausende offene Tupel und findet in der Stufe nicht mehr unter 5 zurück.

Der einzige Lauf mit einer Verbesserung gegenüber dem Start ist f_c (6 → 5); er erreicht damit nur den Wert, den das Streichen einer 5er-Zeile ohnehin liefert.

## 3. Automorphismengruppe und Bahnsuche

**Gruppe.** Programm: [`aut.py`](../../scripts/fernziel/nachopt_4250/aut.py) (pynauty). Der Graph hat Zeilenknoten, Knoten für jedes Paar (Spalte, Symbol) und Spaltenknoten in drei Farben. Seine Automorphismen sind genau die Spaltenpermutationen mit Symbolpermutationen je Spalte, die die Zeilenmenge erhalten. Ergebnis ([`out/aut_4250.json`](../../scripts/fernziel/nachopt_4250/out/aut_4250.json), 6,5 s):

- `|Aut| = 125`, mit 3 Erzeugern. Alle 7 Spalten bleiben fest. Die drei Erzeuger von nauty wirken auf den Spalten 0–4 als Addition der Auswertungsvektoren von `3x² + 2x`, `4x² + 2x` und `3x² + x + 1` (linear unabhängig) und auf `a`, `b` trivial. Die Gruppe ist also genau `T ≅ Z_5³`, die Translationen um Polynome vom Grad ≤ 2.
- Es gibt 34 Zeilenbahnen zu je 125 Zeilen; das sind die Nebenklassen aus §0. Spiegelungen, Skalierungen oder Spaltentausche (etwa aus `AGL(1,5)` auf den Auswertungspunkten) erhalten `R` nicht.

**Entbehrliche Bahnen.** Weil jede Zeile Pflicht ist (§1), ist keine Zeile und damit keine Bahn ersatzlos entbehrlich. Unter `T` sind nur Vielfache von 125 möglich. Streicht man die günstigste Bahn, bleiben bei `N = 4125` noch **625** Tupel offen. Das ist die Frage `|W| = 33` aus KORANG4-SUCHE und wurde hier nicht weiter verfolgt. Unter `H ≤ T` mit `|H| = 25` bleiben nach Streichen einer Bahn (`N = 4225`) **125** offen. Unter allen 31 Untergruppen mit `|H| = 5` bleiben (`N = 4245`) jeweils **25** offen; der Wert ist für alle 31 gleich.

**Bahn-SA unter `|H| = 5`.** Programm: [`sa_bahn.c`](../../scripts/fernziel/nachopt_4250/sa_bahn.c). Der Startwert sind die 850 `H`-Bahnen des 4250ers. Die günstigste Bahn wird gestrichen, dann läuft SA auf den 849 Vertretern. Ein Zug setzt das offene Tupel über ein zufälliges `h ∈ H` in einen Vertreter und ändert damit 5 Zeilen. Die Bewertung zählt exakt über alle Zeilen der Bahn.

| Lauf | `H` (Erzeuger `a0,a1,a2`) | T0 → T1 | cand | Zeit | Durchsatz | bester `unc` | Ende |
|---|---|---|---|---|---|---|---|
| b5_1 | ⟨1⟩ | 1,0 → 0,1 | 4 | 60 s | 1,1·10⁵ | 25 | 25 |
| b5_2 | ⟨x⟩ | 2,0 → 0,1 | 4 | 60 s | 1,2·10⁵ | 25 | 25 |
| b5_3 | ⟨x²⟩ | 0,6 → 0,1 | 4 | 60 s | 1,1·10⁵ | 25 | 25 |
| b5_4 | ⟨1+x+x²⟩ | 1,5 → 0,1 | 4 | 60 s | 1,1·10⁵ | 25 | 25 |
| r_b5 | ⟨x²⟩ | 6,0 → 0,5 | 2 | 600 s | 2,2·10⁵ | 25 | 1305 |

Kein Lauf kommt unter den Startwert. Ein Bahnzug ändert bis zu 25 Einträge, und weil jeder Eintrag Pflicht ist, kostet er sofort viele einzige Tupel. Bei mäßiger Temperatur wird praktisch nichts angenommen, bei hoher schmilzt das Array.

## 4. Prüfung

Log: [`out/pruef.log`](../../scripts/fernziel/nachopt_4250/out/pruef.log), erzeugt mit [`pruefe.sh`](../../scripts/fernziel/nachopt_4250/pruefe.sh). Weil kein neues Array entstand, wurden das Ausgangsarray und als Negativkontrolle dasselbe Array ohne Dateizeile 1876 geprüft (`N = 4249`; das ist der Startpunkt von §2 mit 5 fehlenden Tupeln). Eigener Prüfer: [`pruef.py`](../../scripts/fernziel/nachopt_4250/pruef.py), Standardbibliothek, zählt alle 21 Projektionen und teilt keinen Code mit den Suchprogrammen. Fremdprüfer: `ca_verify.c` aus `chrispbsmolen/ca-tools` @ `9f3b76756780c5a4b08306a9e20809c6e59ae225`, SHA-256 der Quelle `689441c9…ab54d1`.

| Datei | `pruef.py` | ca-tools `ca_verify` | `verifiers/ca_verify` | `verify_independent.py` |
|---|---|---|---|---|
| `CA_4250_5_7_5.txt` (`0fb696c8…`) | rc 0 | rc 0 | rc 0 | rc 0 |
| ohne Zeile 1876 (`N = 4249`) | rc 1 (5 fehlend) | rc 1 | rc 1 | rc 1 |

Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.

## 5. Einordnung (Ursache des Misserfolgs)

1. **Starr bis in jeden Eintrag.** 0 Don't-cares und 73 % einfach gedeckte Tupel: Das 4250er ist kein „lockeres“ Array mit Spielraum, sondern ein dicht gepacktes, algebraisches Gebilde. Jede Einzeländerung zerstört mindestens eine einzige Deckung.
2. **Plateau bei 5.** Die beste Zug-Klasse (Abstand 1) verschiebt das Loch von 5 Tupeln, ohne es zu verkleinern. Für 4249 müsste die Suche das Array tiefgreifend umbauen; bei der Temperatur, die das erlaubt, verliert SA aber die Struktur (Hunderte offene Tupel).
3. **Symmetrie hilft hier nicht.** Die volle Gruppe ist nur `T` (125); jede invariante Verkleinerung unter `T` ist ein Schritt um 125 (`|W| = 33`), unter kleineren Untergruppen sind die Bahnzüge noch gröber als die Einzelzüge.

Nicht versucht, als Vorschlag: (a) exakte Reparatur, etwa ein ILP oder SAT-Modell, das nach Streichen von 2–3 Zeilen eine kleine Nachbarschaft (alle Zeilen, die die offenen Tupel bis auf eine oder zwei Stellen tragen) exakt neu belegt; (b) Suche auf dem Raum der Vertreterlisten `R` mit gemischten Nebenklassen-Größen, etwa Nebenklassen von Unterräumen der Dimension 2 statt 3.

## 6. Dateien

`scripts/fernziel/nachopt_4250/`: `dontcare.c`, `sa4249.c`, `sa_bahn.c`, `aut.py`, `pruef.py`, `laeufe.sh`, `pruefe.sh`, `out/` (23 Lauflogs, `dontcare_4250.txt`, `aut_4250.json`, `pruef.log`), `SHA256SUMS`. Kein neues Array.

Hinweis zu `sa_bahn.c`: Das Feld der Gruppenelemente war zuerst für `|H| ≤ 25` bemessen. Für die Zusatzmessung mit `|H| = 125` (§3, 625 offen) wurde es auf 125 vergrößert. Die Läufe mit `|H| = 5` und `25` betrifft das nicht.

## 7. Kurzzeile für `docs/RUN_LOG.md` (nicht eingetragen, Auftrag)

`2026-12-20 | NACHOPT-4250-OPUS | CA(≤4249;5,7,5) aus 4250er | 0 Don't-cares, 0 Verschmelzungen; SA N=4249 bester unc 5, Bahn-SA |H|=5 bester 25; |Aut|=125 | Heuristische Suche erfolglos (starr, Plateau 5) | docs/fernziel/R3_TQ_NACHOPT_4250_OPUS.md`
