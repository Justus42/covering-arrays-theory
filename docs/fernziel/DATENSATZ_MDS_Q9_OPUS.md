# Datensatz MDS q = 9 (d ≥ 5) und schlanker Prüfer

21.12.2026 · Opus · Branch `claude/mds-q9-datensatz` · Daten und Prüfer: [`data/mds_q9/`](../../data/mds_q9/) ([README](../../data/mds_q9/README.md), DE/EN). Grundlage: [`MDS_Q9_TABELLE_CA_OPUS.md`](MDS_Q9_TABELLE_CA_OPUS.md) (Nr. 317/324/325/330), [`LITERATURWACHE_324_325_CHATGPT.md`](LITERATURWACHE_324_325_CHATGPT.md), [`LITERATURWACHE_330_DOT.md`](LITERATURWACHE_330_DOT.md).

## Ergebnis in Kürze

- **Datensatz.** Die 215 Klassen der Tabelle (`(n, 9^k, n−k+1)_9`, `k ≥ 2`, `d ≥ 5`) liegen als Wortlisten vor, je Klasse eine Datei `codes/<id>.txt.gz`. Das Format ist das kanonische Array-Format (`RULES.md` §2), 5,4 MB insgesamt. Dazu kommen `classes.json` und `classes.csv` mit diesen Feldern:
  - Parameter;
  - SHA-256 der Wortliste;
  - Traces-Hash und Name aus der Tabelle;
  - `|Aut|`;
  - Status (linear / additiv / nicht additiv);
  - Herkunft, Verkürzungen und Punktierungen (als Klassen-IDs);
  - Literaturbezug;
  - Invariante;
  - Zertifikate.
- **Beschriftung.** Lineare Klassen sind als GF(9)-Unterraum abgelegt, additive als GF(3)-Unterraum. Die Kodierung ist `s = a + 3b ↔ a + b·i`, mit `i² = −1`. Der additive `(8, 9³, 6)_9`-Vertreter ist **wortgleich der Code von Ball–Gamboa–Lavrauw** (arXiv:2012.06183v1, §6, GF(9)-Formel). Der additive `(7, 9³, 5)_9`-Vertreter ist dessen Punktierung an Spalte 0.
- **Prüfer** `check_mds_q9.py`: 196 Zeilen, nur die Python-Standardbibliothek, kein nauty, kein Import aus `scripts/`. Er prüft für alle 215 Klassen:
  - Prüfsumme und Parameter;
  - MDS (jede `k`-Projektion bijektiv);
  - linear bzw. additiv (Unterraumtest);
  - nicht additiv (Zeugenpaar);
  - nicht linear bei den additiven Klassen (Netzzertifikat);
  - paarweise Nichtäquivalenz in allen 15 Zellen.

  **Ergebnis: bestanden, 0 Fehler.** Die Zellenzahlen (Klassen / linear / additiv) stimmen mit der Tabelle überein.
- **Gegenprobe.** `verifiers/ca_verify.c`, nur gelesen und lokal übersetzt, bestätigt alle 215 Listen als `CA(9^k; k, n, 9)` (P9 in `output.txt`).
- **Abgleich mit der Literatur:** keine Widersprüche (§4).
  - Der BGL-Code stimmt Wort für Wort.
  - Die doppelt erweiterten RS-Codes `[10, k]` (k = 2…6) und Glynns 10-Bogen treffen je genau eine Klasse.
  - Die Zahlen linear/additiv stimmen in allen 9 Zellen mit `k ≤ 3` mit BGL Tab. 3/4 überein.
  - Additiv nichtlinear mit `k ≥ 3` gibt es nur bei `(7,3)` und `(8,3)`, wie bei BGL.
- **Nicht belegt** (Prüfer):
  - die Vollständigkeit der Liste;
  - `|Aut|`;
  - die Herkunftsangaben;
  - die Traces-Hashes.

## 1. Erzeugung

Die Vertreter stammen aus derselben Kette wie die Tabelle (`gen_classes.py` und `table.py` aus `scripts/fernziel/q9_tabelle_ca/`, unverändert). Der Neulauf dauerte 167 s bzw. 233 s. Er reproduziert die Tabelle: 215 Klassen, Zellenzahlen gleich, „Abgleich Nr. 330: gleich“ in allen vier Zellen, Abschluss unter Verkürzen und Punktieren erfüllt.

Die Erzeugung (`data/mds_q9/build/`, 197 s + 81 s) läuft so:
1. **Lineare Klassen.** Vertreter aus `gf9lin.py` (Bögen bzw. Dualcodes; bei `(10,5)` RS und Glynn). Sie werden per Körperisomorphismus in die Standardkodierung übertragen.
2. **Additive, nicht lineare Klassen** (10 Netze sowie `(7,3)`, `(8,3)`). Die Beschriftung kommt aus der 3-Sylowgruppe der spaltentreuen Automorphismen: Je Spalte geben zwei GF(3)-Funktionale mit Kern `K_i` das Symbol. Bei `(8,3)` wird der BGL-Code genommen, bei `(7,3)` dessen Punktierung, sobald der kanonische Hash gleich ist (beide sind es).
3. **Übrige Klassen.** Die Wörter werden unverändert übernommen.
4. **Kontrolle.** Jede Umkodierung wird mit Traces gegen den Hash der Tabelle geprüft. Danach werden die Wörter sortiert und gzip-gepackt (`mtime = 0`).
5. **Invarianten und Zertifikate.** `finish_meta.py` berechnet die Invarianten und sucht die Zertifikate (Zeugenpaare, Verkürzungsfolgen). Es benutzt dabei die Funktionen des Prüfers, der alles neu rechnet.

## 2. Der Prüfer

### 2.1 Invariante

Sei `x` ein Codewort und `T` eine `(k−1)`-Spaltenmenge. `N_T` ist die Menge der 9 Wörter, die mit `x` auf `T` übereinstimmen; `x` gehört dazu. Wegen MDS stimmen zwei Wörter von `N_T` außerhalb von `T` nirgends überein.

Für `T ≠ T'` und Spalten `e ≠ f` außerhalb `T ∪ T'` betrachte die Abbildung `u ↦ u' ↦ u''`:
- `u'` ist das Wort in `N_T'` mit `u'_e = u_e`;
- `u''` ist das Wort in `N_T` mit `u''_f = u'_f`.

Das ist eine Permutation von `N_T` mit Fixpunkt `x`, eine Schleife über zwei „Geraden“ durch `x`. Bei `k = 2` ist es die Hintereinanderausführung zweier Parallelprojektionen im Netz. Im desarguesschen Fall ist es eine Streckung um `x`; deren Ordnung hängt vom Doppelverhältnis der vier beteiligten Richtungen ab.

Darauf bauen zwei Invarianten auf:
- `L(x)`: die Multimenge über `T` der Multimengen {(Zyklentyp(p), Vielfachheit(p))} der verschiedenen Schleifenpermutationen `p`;
- `G(C)`: die Multimenge {`L(x)` : `x ∈ C`}.

Beide sind unter Spaltenpermutationen und Symbolpermutationen je Spalte invariant. Unter einer solchen Abbildung gehen `N_T`, die Schleifen und die Vielfachheiten in die entsprechenden Objekte über, und die Permutationen werden nur konjugiert.

Für additive Codes (Unterraum geprüft) ist `L` konstant, denn die Translationen sind spaltentreue Automorphismen und wirken transitiv. Dort wird `L` nur am ersten Wort berechnet.

Verworfene Vorstufen (Erkundung, nicht im Prüfer):
- **Zyklentypen der Lateinquadrate.** Gemeint sind die Lateinquadrate der 3-Spalten-Schnitte. Sie trennen die Klassen nicht, denn bei gruppenartigen Schnitten sind die Typen konstant.
- **Perspektivitäten nur innerhalb eines Schnitts.** Auch mit Spaltenverfeinerung bleiben Kollisionen unter linearen Klassen, darunter Normkurve und Glynn sowie die zwei 8-Bögen in `PG(2,9)`.

Erst die Schleifen zwischen beliebigen `N_T`, `N_T'` trennen alle Klassen. Eine Produkttafel der Schleifenpermutationen ist dafür nicht nötig.

### 2.2 Prüfschritte und was sie belegen

| Schritt | Belegt | Begründung |
|---|---|---|
| P1–P3 | Datei, `9^k` verschiedene Wörter, MDS | alle `C(n,k)` Projektionen bijektiv |
| P4 | `linear` bzw. `additiv` | abgelegte Wörter = GF(9)- bzw. GF(3)-Unterraum (Basis gierig, Erzeugnis = Wortmenge) |
| P5 | `nicht additiv` (also nicht linear) | Zeugenpaar mit `L(x_i) ≠ L(x_j)`. Additiv ⇒ Translationen ⇒ `L` konstant. Bei allen 177 nicht additiven Klassen genügt der Code selbst (Verkürzungsfolge leer). |
| P6 | nicht linear bei den 12 additiven, nicht linearen Klassen | Verkürzung um `k−2` Spalten ergibt ein Netz. Nach Translation ist es ein GF(3)-Unterraum, und sein `G` liegt bei keinem der `C(10, m)` desarguesschen Netze. Grund: Lineare `[m,2,m−1]_9`-Codes sind bis auf Monomialäquivalenz `m` Punkte von `PG(1,9)`. Verkürzungen linearer Codes sind Nebenklassen linearer Codes. |
| P7 | paarweise Nichtäquivalenz in jeder Zelle | Je Paar ist der Additivitätsstatus verschieden (beide belegt) oder `G` verschieden. `G` wird nicht berechnet bei den vier nicht additiven Klassen mit mehr als 729 Wörtern (`n08k4-06`, `n09k4-03`, `n09k5-03`, `n10k5-03`). Jede ist in ihrer Zelle die einzige nicht additive, wird also über den Status getrennt. |
| P8 | abgelegte Werte = Neuberechnung | Invariante, Status, Zertifikate |
| P9 (optional) | `CA(9^k; k, n, 9)` | `ca_verify` (Repo-Verifier, nur gelesen) |

**Nicht belegt:**
- die Vollständigkeit;
- `|Aut|`;
- `origin`, `shortenings`, `punctures`;
- dass `traces_hash` zur Wortliste passt (nur bei der Erzeugung geprüft);
- Äquivalenz bei gleichem `G` mit einem fremden Code.

Die Vollständigkeit beruht auf den Läufen Nr. 317/324/325/330. Deren Eingangsdaten sind die EW-Listen der maximalen 4-/5-MOLS(9) und die vier Ebenen der Ordnung 9 (LKT 1991). Belegart dort: B-r bzw. C, wie in der Tabelle.

### 2.3 Kontrollen (`kontrollen.py`)

- **K1, Invarianz.** Auf alle Klassen der Zellen `n = 6, 10` (bei `k = 2`) und alle `k ≥ 3` wird eine zufällige Äquivalenz angewandt. Das sind Spaltenpermutation und Symbolpermutation je Spalte, mit festem Startwert.
  - Bei bis zu 729 Wörtern wird `G` über alle Wörter neu berechnet, ohne Transitivitätsabkürzung, auch für additive Klassen. Es ist gleich.
  - Bei größeren additiven Klassen ist `L` an drei Zufallswörtern der Kopie gleich `L(x₀)` des Originals.
- **K2, negativ.**
  - Ein geändertes Symbol zerstört MDS.
  - Eine umbenannte lineare Klasse ist in der neuen Beschriftung kein Unterraum.
  - Nicht additive Klassen sind in der abgelegten Beschriftung kein Unterraum.
  - Bei einer linearen Klasse ist `L` an Zufallswörtern gleich.
  - Eine umbenannte Kopie hätte dasselbe `G`. Das Trennkriterium kann also eine doppelt eingetragene Klasse nicht durchlassen.

## 3. Laufprotokoll

| Feld | Wert |
|---|---|
| Datum / Phase | 21.12.2026 / Fernziel, Datensatz |
| Lauf-ID | `MDS-Q9-DATENSATZ` |
| Ziel | 215 Klassen `(n, 9^k, n−k+1)_9`, `d ≥ 5`, als prüfbarer Datensatz; zugleich `CA(9^k; k, n, 9)` |
| Modus | Erzeugung aus der Tabellenkette (nauty/Traces 2.8.8, sympy); Prüfung mit eigenem Prüfer (Standardbibliothek) |
| Parameter / Seed | keine Suche; Zufall nur in `kontrollen.py` (Startwert 20261221) |
| Hardware | Intel Xeon @ 2,30 GHz, 4 Threads |
| Laufzeit | Erzeugung: Ketten 167 s, Tabelle 233 s, Umkodierung 197 s, Invarianten 81 s. `run_all.sh` auf Commit `24e3d08`: 561 s (Prüfer 177 s, Kontrollen 249 s, Abgleich 124 s, `ca_verify` 10 s). Erkundung der Invariante: rund 45 min Wanduhr. |
| Durchsatz | entfällt (keine Suche) |
| Bestwert | 215/215 Klassen MDS und Status belegt; 15/15 Zellen paarweise getrennt; 215/215 `ca_verify` bestanden |
| Belegart | Rechnung, unabhängig geprüft (eigener Prüfer + `ca_verify`). Vollständigkeit: wie Tabelle (nicht Gegenstand). Literaturabgleich: gegen BGL v1 (HTML-Fassung gelesen, §4). |

Kurzzeile (für `docs/RUN_LOG.md`, dort **nicht** eingetragen, Auftrag):
`2026-12-21 | MDS-Q9-DATENSATZ | 215 Klassen (n,9^k,d≥5)_9 | Prüfer: alle MDS, Status belegt, 15 Zellen paarweise getrennt; BGL wortgleich, keine Widersprüche | Rechnung, unabh. Prüfer + ca_verify | docs/fernziel/DATENSATZ_MDS_Q9_OPUS.md`

## 4. Abgleich mit bekannten Fällen (`abgleich_literatur.py`)

| Fall | Quelle | Befund |
|---|---|---|
| additiver nichtlinearer `(8, 9³, 6)_9` | BGL §6, GF(9)-Formel mit `e² = e + 1` | im Prüfer neu gebaut: MDS, GF(3)-Unterraum, kein GF(9)-Unterraum; **wortgleich `n08k3-01`** (Tabelle `368be9f710`); `G` nur dort |
| additiver nichtlinearer `(7, 9³, 5)_9` | BGL, Text vor Tab. 4 (nur genannt, keine Matrix) | BGL-Code an Spalte 0 punktiert = `n07k3-03` (Tabelle `0f6fbdb114`), wortgleich. Die Literaturwache 330 hatte offen gelassen, ob der BGL-Fall unsere Klasse ist; jetzt identifiziert. |
| RS `[10, k, 11−k]_9`, k = 2…6 | klassisch | je genau eine Klasse mit gleichem `G`: `n10k2-01`, `n10k3-01`, `n10k4-01`, `n10k5-01`, `n10k6-01` (jeweils größtes `|Aut|`) |
| Glynns 10-Bogen in `PG(4,9)` | Glynn 1986 | MDS, linear, von RS verschieden; `G` = `n10k5-02` |
| Klassenzahlen `k = 2` | BGL Tab. 4: Punkte von `PG(1,9)` 2,1,1,1,1; Geradenbögen in `PG(3,3)` 5,4,3,2,2 (`m = 6…10`) | linear / additiv gleich in allen 5 Zellen |
| Klassenzahlen `k = 3` | BGL Tab. 3: Punktbögen `PG(2,9)` 3,2,1,1; Geradenbögen `PG(5,3)` 4,3,1,1 (`n = 7…10`) | gleich in allen 4 Zellen |
| additiv nichtlinear, `k ≥ 3`, `d ≥ 4` | BGL: nur `(7,9³,5)`, `(8,9³,6)` und Duale (`d = 4`) | im Datensatz nur in `(7,3)`, `(8,3)` |
| keine Länge 11 | BGL Thm. 16 (additiv) | keine Klasse der Länge 11 (hier ohne Additivitätsannahme, Nr. 317–330) |

**Widersprüche: keine.**

Zwei Vorbehalte zum Abgleich:
- BGL zählen bis auf PΓL-Äquivalenz der Bögen. Dass diese bei additiven MDS-Codes mit unserer Äquivalenz zusammenfällt, ist das Argument aus [`LITERATURWACHE_324_325_CHATGPT.md`](LITERATURWACHE_324_325_CHATGPT.md) §4.1. Es ist hergeleitet, nicht gegengelesen (C).
- Gelesen wurde arXiv:2012.06183v1 in der HTML-Fassung, über einen Hilfsagenten. Die Matrix und die GF(9)-Formel wurden ziffernweise übernommen. Die GF(9)-Formel ergibt einen MDS-Code im passenden Hash. Seitenzahlen der PDF sind nicht geprüft.

Die Zahl 7 der affinen Ebenen sowie 96/56/15/11 Spezies (EW) stimmen wie in der Tabelle; neu geprüft ist hier nur die Paarweise-Verschiedenheit.

## HANDOVER

```
branch: claude/mds-q9-datensatz
commit: siehe PR
target: Datensatz der 215 Klassen (n, 9^k, n-k+1)_9, k>=2, d>=5, mit unabhängigem Prüfer
ergebnis: Prüfer bestanden (215 MDS + Status belegt, 15 Zellen paarweise getrennt); ca_verify 215/215;
  BGL-(8,9^3,6) wortgleich n08k3-01, Punktierung = n07k3-03; RS/Glynn je eine Klasse; BGL Tab. 3/4 gleich; keine Widersprüche
live_record: keiner
run_log (letzte 3, unverändert): DREITEILNETZE-DATEN; LEMMA-Z-KUGELBLOCK; KORREKTUR-V1-V3
gate_status: verifiers SHA 3/3 OK, test_verifiers 23/23, git diff main -- verifiers/ leer; ca_verify nur gelesen und lokal übersetzt; kein Array eingereicht
files: neu data/mds_q9/ (215 codes/*.txt.gz, classes.json/.csv, check_mds_q9.py, kontrollen.py,
  abgleich_literatur.py, run_all.sh, output.txt, SHA256SUMS, README.md, .gitignore, build/),
  docs/fernziel/DATENSATZ_MDS_Q9_OPUS.md / geaendert keine / geschuetzte Pfade: leer
deviations: RUN_LOG, STATUS, THEOREMS, FERNZIEL nicht geändert (Auftrag; Kurzzeile §3 vorbereitet);
  G nicht berechnet für 4 nicht additive Klassen > 729 Wörter (Trennung über Status);
  Budget ca. 1,5 h Wanduhr (Erzeugung ~11 min, Prüflauf 2 x 9,5 min, Erkundung Invariante ~45 min)
unverified: Vollständigkeit der Liste (Ketten Nr. 317-330, EW, LKT; B-r/C wie Tabelle);
  |Aut|, Herkunftsfelder (nur Traces bei Erzeugung);
  PΓL- = Hamming-Äquivalenz für additive MDS (Argument Literaturwache 324/325 §4.1, C);
  BGL-Zitate aus HTML-Fassung v1 über Hilfsagent (Formel durch Rechnung bestätigt)
repro: cd data/mds_q9 && ./run_all.sh > output.txt 2>&1 && sha256sum -c SHA256SUMS
  (classes.json sha256 fea1de8a462364a4496b658fea4f050595b407aeb0c50f8389ef698811522510)
decision_question: (a) Kurzzeile in RUN_LOG und Verweis in STATUS übernehmen? (b) Datensatz auf Zenodo
  mit dem Preprint bündeln (Vorhersage: keine Tabellenänderung, nur Nachnutzbarkeit)? (c) Gegenlese der
  Invariantenbeweise (P5/P6, §2) durch zweites Modell?
```
