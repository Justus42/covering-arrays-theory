# Manuskript R3/R4 – Fassung 3: Änderungsnachweis

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Abnahme:** Claude (offen)

**Auftragsgrundlage:** `docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4_F3.md`. Interner Entwurf, keine Einreichung und keine externe Weitergabe. Autorplatzhalter `[AUTHOR]` unverändert. Kein Eingriff in die Repositories, keine neue mathematische Herleitung, keine Statusänderung. Ein Durchgang; Abgabe auch mit verbleibenden Literatur- und Reproduktionslücken.

## 1. Ergebnis nach Auftrag

| Punkt | Ort der Änderung in F3 | Befund |
|---|---|---|
| 1 – T05, klassische Werte und Schranken | §4.2, Remark 4.1 „Diagonal limit“, Z. 375–381 | `γ(2)=1/3` (Kostochka; Johnson–Entringer), Tang–Chen 1984a mit `γ(q)≤(q−1)²/(2q−1)`, CKRS Thm. 8.1 mit `CAN(3,5,3)≥33` und `γ(3)≥2/9` aufgenommen. Expliziter Vergleich mit dem allgemeinen Wert `1/8` aus Theorem B. Die asymptotische K3D-Konstante wird nicht als endliche Aussage bei q=3 ausgegeben. |
| 1 – T05, Fehlertoleranz und Negativbefund | §4.2, Remark 4.2 „Vertex Turán interpretation“, Z. 383–393 | Wang–Zhang–Feng: Identifikation `m=n−2`, Beschränkung auf ungerades q, Lemma 3 und Theorem 2; die obere Schranke ist bei festem q und wachsendem n schließlich schlechter als die elementare Schranke. T1–T3 als „not found in the sources examined“, mit Reichweite der Literatursuche; keine Neuheitsbehauptung. T05 entfernt. |
| 2 – Tang–Woo | §7.4, Z. 502–510; Literatur `Castoldi` | Zweiter unabhängiger Sekundärnachweis neben Selényi: Castoldi et al., §2.2, Theorem 1 und Corollary 2, mit exakter Voraussetzung `k≥⌈(M−1)/(q−1)⌉+2` (Modul M statt s, um die Körperordnung s nicht zu überladen). Für `M=2q−1` ergibt sich die zitierte CA-Schranke für `k≥4`. Der Satz wird in keinem Beweis verwendet. Das Original von 1983 bleibt ausdrücklich ungelesen. |
| 3 – T01 Bush | §1, Z. 59; Literatur `Bush` unverändert | Erneuter Abruf über DOI, aktuellen und historischen Project-Euclid-PDF-Endpunkt fehlgeschlagen. Keine Sekundärformulierung als Originalsatz ausgegeben. T01 aktualisiert und beibehalten; Justus kann das Original-PDF beschaffen. |
| 4 – T04 Bibliografie | Z. 722–747, Literatur `Akers`, `BaiTwo`, `RMS`, T04 | Die drei konkreten Primärprüfungen bleiben offen: Akers-Verlagsdatensatz, direkter Zenodo-Datensatz, exakte Druckseite RMS Theorem 6. Zugangsergebnisse dokumentiert; bestehende Lesestandvermerke und vorläufige Metadaten beibehalten. |
| 4 – Ergänzende Bibliografie für T05 und Tang–Woo | Z. 731, 736–737, 741, 745 | Fünf einschlägige Einträge ergänzt: Castoldi et al., Johnson–Entringer, Kostochka, Tang–Chen (Gewichtsverfahren) und Wang–Zhang–Feng. Kein Vermischen des Gewichtsartikels von Tang–Chen mit deren ungelesenem zweiten Artikel von 1984 über lineare Codes. |
| 5 – T03 Commit-Angaben | Kopf Z. 1–10; §8, Z. 513–518 und Z. 554 | CA-Head beim Lesen `3fcc0754ff8910f8783518c00054a24b34a42af2`, Lean-Referenz `eb7031d1dd9c9cd9b501ad503df7a93f47bf0106`. Beide explizit angegeben. Lean-Neubau und Axiom-Gate bleiben Aufgabe von Claude Code. Keine Behauptung, auf diesem Commit neu formal geprüft zu haben. |

Die Zeilenangaben beziehen sich auf die mitgelieferte TeX-Datei. Hauptsätze, Abstract (einschließlich der Geltungsbereichsbeschränkung `t≥2q−2`), mathematische Beweise, Anhang A und das Statement on AI use wurden inhaltlich nicht geändert. Die beiden Bemerkungen zur Diagonalen sind die ausdrücklich beauftragten Literaturergänzungen. Keine R1-Aussage (K3/K4) aufgenommen; der schon in F1/F2 vorhandene K3D-Grenzwert zur Diagonalen bleibt davon getrennt.

## 2. Literaturabgleich T05 und Zugriffsstände

### 2.1 Abgleich der zugewiesenen Quellen

- `NEUHEIT_ABNAHME_CLAUDE.md`, „Turán-Lesart“ und „Nachtrag Volltexte“: maßgeblicher Bericht für die spätere Volltextlektüre von Li–Hao, Wang–Zhang–Feng und Castoldi et al.; die frühere Paywall-Markierung bei Gemini ist dadurch für diese drei Arbeiten überholt.
- `GEMINI_TURAN_2026-12-06.pdf`: PDF mit 27 Seiten, Blob `27f5a560222a33e4a86e75e14edcd811b013ffb1`. Der gewöhnliche Webabruf (Raw-URL und GitHub-Blob-URL) und der UTF-8-Fetch scheiterten. Das PDF ließ sich jedoch über den GitHub-Dateiabruf mit Base64-Encoding vollständig abrufen; die eingebetteten Textstreams und Unicode-Zuordnungen wurden direkt dekodiert. Gelesen: PDF-S. 16–26, Teilschritt 3 (T1–T3, Vergleichstabelle und Auswertung) und Teilschritt 4 (Fazit), außerdem der zusammenfassende Anfang auf S. 1. Kein visueller Seitenabruf des Repo-PDFs möglich; Textabgleich, keine Aussage über Layout/Diagramme. Die abweichenden Lesestände sind im Text nach der späteren Claude-Abnahme gekennzeichnet.
- `NEUHEIT_VOLLTEXT_CHATGPT.md`: §5 (Tang–Chen 1984a, Thm. 1–2 und Gl. (1), S. 213), §5.1 (Tang–Woo), §2 (binäre Turán-/Daisy-Verfahren), §6.2 (CKRS) und die Zugriffslimits. Blob unverändert gegenüber der früheren Volltext-Lesung. Die Korrektur der Akers-Zuordnung bleibt maßgeblich.

Der Gemini-Vergleich T1–T3 bestätigt nur einen eingeschränkten Negativbefund. Die dort aufgeführten binären Spezialfälle, ternären Einzelwerte, Tabellenwerte und sekundären Angaben zu Bush sind **nicht** als Beleg für einen allgemeinen Satz übernommen worden. Insbesondere wird der von Claude beanstandete Tabellenwert `CAN(6,8,10)≤1 234 567` nicht verwendet. Ebenso wird die Zahl der Beweistypen oder Tabellenzeilen auf einer externen Datenbank nicht als Vollständigkeitsbeleg für die Literatur herangezogen.

### 2.2 Inhaltlicher Befund und Lesestand

| Quelle | Tatsächlich verwendete Information | Lesestand |
|---|---|---|
| Kostochka (1976), Johnson–Entringer (1989) | Klassischer binärer Wert `γ(2)=1/3` | Sekundärabgleich über Gemini/Claude und die zitierte Hyperwürfelliteratur; Castoldi Remark 2 bestätigt die exakte binäre CA-Formel. Die historischen Originalbeweise nicht neu gelesen. |
| Tang–Chen (1984a), *Iterative exhaustive pattern generation for logic testing*, IBM JRD 28, 212–219 | Die Gewichtsrestklassen-Konstruktion führt zur oberen Schranke `(q−1)²/(2q−1)` für γ. | Originalscan/Text im früheren Volltextbericht, Satz 1–2, S. 213; F3 keine neue vollständige Lektüre. [Scan](https://bitsavers.trailing-edge.com/pdf/ibm/IBM_Journal_of_Research_and_Development/282/ibmrd2802K.pdf). |
| CKRS (2010), Thm. 8.1 | `CAN(3,5,3)≥33`, daher durch die schon verwendete Derivationsungleichung `γ(3)≥2/9`. | Originalfundstelle laut Claude-Abnahme geprüft, in F3 übernommen. Keine neue Beweisprüfung. Der Verweis auf Gleichung (7) der Autorenfassung aus F2 bleibt bestehen. |
| Li–Hao (2022) | Die Dichte für die verbotene volle 2-Fläche in `[3]^n` wird in der Arbeit nicht bestimmt. | Originalvolltext von Justus beschafft und Claude gelesen; Gemini hatte nur beschränkten Zugang. |
| Wang–Zhang–Feng (2012), Lemma 3 und Thm. 2 | Exakt dieselbe Treffmengenfrage bei ungeradem q, `m=n−2`. Untergrenze `q^m`, obere Schranke `binom(n−1,m−1) q^m−binom(n−2,m−1) q^(m−1)`. | Originalvolltext von Claude laut Nachtrag gelesen. F3 hat die Autorenliste und bibliografischen Angaben zusätzlich über [Wangs Publikationsliste](https://www.htu.edu.cn/math/2012/1108/c1313a22494/page.htm) kontrolliert; der [DOI-Abruf](https://doi.org/10.1016/j.tcs.2012.06.013) war in F3 nicht verfügbar. Keine selbstständige Wiederlektüre des Artikels behauptet. |
| Castoldi et al. (2026) | Theorem 1 / Corollary 2 zitieren Tang–Woo Thm. 4–5; Remark 2 nennt Johnson–Entringer für den binären Spezialfall. | [Springer-Verlagstext](https://link.springer.com/article/10.1007/s12095-026-00890-2), HTML-Volltext; §2.2 einschließlich Satz, Korollar und Bemerkung direkt geprüft. Autoren in Verlagsreihenfolge, Band 18 (2026), 1429–1446, DOI 10.1007/s12095-026-00890-2. |
| Lv et al. (2020) | In der Abnahme als probabilistische Zuverlässigkeitsarbeit eingeordnet. | Nicht zusätzlich verfolgt; kein Satz übernommen. |

**Präzisierungen:**

1. Die Vergleichsformel bei q=3 ist `2/9 > 1/8` für die endliche, allgemein gültige Untergrenze von Theorem B (und somit für den entsprechenden Grenzwert). Die K3D-Aussage `liminf qγ(q)≥121/120` ist ein Grenzresultat bei q→∞ und lässt sich nicht unmittelbar bei q=3 numerisch auswerten. Diese Unterscheidung ist im Manuskript ausdrücklich formuliert.
2. T1 ist nur auf der Alphabetfolge `q=s+1` als `(3+o(1))/q` genannt; T2 betrifft die allgemeine Unterseite; T3 (`γ<3`) ist als Vergleichsziel aus einem anderen Projektteil bezeichnet, **kein** zusätzlicher Hauptsatz des Manuskripts. Die bestehende Entscheidung, Summenfasern nicht als eigene Konstruktion in dieses Paper aufzunehmen, bleibt bestehen. Der zitierte historische Gewichtsbound ist nur Kontext.
3. Bei Wang–Zhang–Feng steht im Auftrag „schlechter als trivial“. F3 formuliert präziser „eventually worse“ bei festem q und n→∞: die zitierte obere Schranke ist relativ zu `q^t` von quadratischer Ordnung in n; das elementare Nullsummen-Array aus D1 liefert dagegen `q^{t+1}`. Für kurze n wird keine pauschale Abwertung vorgenommen.
4. Die beiden Sekundärnachweise zu Tang–Woo (Selényi und Castoldi) klären den für diesen Vergleich relevanten Gewichtsmechanismus. Sie belegen nicht, dass die ungelesene Originalarbeit keine weiteren Resultate enthält. T02 bleibt wegen der Bai-Volltexte offen und die drei ausdrücklich nicht beschafften Originale bleiben eine Limitation.

## 3. T01 Bush – erneuter Abruf

K. A. Bush, *Orthogonal arrays of index unity*, Ann. Math. Statist. 23 (1952), 426–434, DOI `10.1214/aoms/1177729387`.

| Abruf | Konkreter Befund |
|---|---|
| [DOI](https://doi.org/10.1214/aoms/1177729387) | Umleitung auf `https://projecteuclid.org/euclid.aoms/1177729387`; Ergebnis `Content-Type: text/html`, genau eine extrahierte Zeile `iframe`, kein Artikeltext. |
| [Aktueller Project-Euclid-PDF-Endpunkt](https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-23/issue-3/Orthogonal-Arrays-of-Index-Unity/10.1214/aoms/1177729387.pdf) | Ebenfalls `text/html`, genau eine Zeile `iframe`, kein PDF. |
| [Historischer Download-Endpunkt](https://projecteuclid.org/download/pdf_1/euclid.aoms/1177729387) | `Internal Error`, URL nicht über das Werkzeug erreichbar. |
| Suche nach Titel und DOI | Metadaten und Abstract auffindbar, kein zugänglicher Originalsatz mit Seitenstelle. |

**T01 bleibt.** Das ist kein Nachweis einer Paywall; es ist ein technischer Abrufbefund. Der bereits in F2 nach CKRS Lemma 3.3 korrekt als Konstruktionsbenchmark gekennzeichnete Bereich wird nicht durch einen ungesicherten vollständigen Bush-Satz ersetzt. Benötigt wird das Original-PDF (insbesondere die Schranken in §2 und die exakten Paritäts-/Randfälle). Justus kann es wie im Auftrag vorgesehen beisteuern.

## 4. T04 Bibliografie – verbleibende Primärprüfungen

| Quelle | Versuch und Ergebnis | Konsequenz |
|---|---|---|
| S. B. Akers, 1987 | [DOI 10.1016/0898-1221(87)90077-0](https://doi.org/10.1016/0898-1221(87)90077-0), [ScienceDirect-Artikelroute](https://www.sciencedirect.com/science/article/pii/S0898122187900770) und [Zeitschriftenheft](https://www.sciencedirect.com/journal/computers-and-mathematics-with-applications/vol/13/issue/5) nicht abrufbar (`Internal Error`). Sekundärdaten [SciSpace](https://scispace.com/papers/the-use-of-linear-sums-in-exhaustive-testing-2vbya3yg21) und [Universität Bergamo](https://cs.unibg.it/gargantini/citrepo/listpub_searchable.html) bestätigen Autor, Titel, Band 13, 475–483; Heftangabe 5 bzw. 5–6 nicht einheitlich. | Keine Verlagsverifikation behauptet, keine Heftnummer hinzuerfunden. DOI bleibt als sekundär belegte Angabe gekennzeichnet. Original weiterhin ungelesen. |
| Bai, *Two-block covering arrays from elliptic curves and curves of genus two* | [DOI](https://doi.org/10.5281/zenodo.24055371), [direkter Zenodo-Record](https://zenodo.org/records/24055371), [Zenodo-API](https://zenodo.org/api/records/24055371) jeweils `Internal Error`/nicht erreichbar. | DOI wie F2 aus Abnahme und Metadatenspiegel, nicht als direkt verifiziert ausgegeben; Volltext weiter T02. Nicht mit dem früheren Singer-Manuskript oder der Datenablage 23787055 verwechseln. |
| Raaphorst–Moura–Stevens | [Springer-PDF-Endpunkt](https://link.springer.com/content/pdf/10.1007/s10623-013-9835-2.pdf) leitet auf den [Verlagsartikel](https://link.springer.com/article/10.1007/s10623-013-9835-2) mit Subskriptionsvorschau um; Band 73, 949–968 bestätigt. [HTML-Volltextspiegel](https://www.academia.edu/99939440/A_construction_for_strength_3_covering_arrays_from_linear_feedback_shift_register_sequences) zeigt Theorem 6 und den Beginn von §4 unmittelbar danach, aber keine eindeutige gedruckte Seitenzahl. | Satznummer und Abschnitt belegt; exakte Druckseite offen. Nicht aus der Textposition geschätzt. |

**Ergänzende Einträge:** Castoldi-Metadaten aus der Primärquelle vollständig übernommen. Johnson–Entringer (Journal of Combinatorial Theory B 46, 346–355, DOI 10.1016/0095-8956(89)90054-3) über den dokumentierten Literaturabgleich und die bibliografischen Suchtreffer; kein erneut gelesener Originalbeweis. Kostochkas bibliografische Form (Diskretnyi Analiz 28, 55–64, 1976; russisches Original) ist über Sekundärbibliografien belegt, die Initialen sind nicht einheitlich und daher nicht gesetzt; für externe Redaktion nach Möglichkeit am Original normieren. Tang–Chen 1984a ist mit Originalfundstelle S. 213 aufgenommen, ohne nicht bestätigten DOI. Wang–Zhang–Feng sind mit DOI aus dem Nachtrag, Band/Seiten und über die Autorenliste bestätigter Namensfolge aufgenommen. Diese Ergänzungen sind keine zusätzliche Literaturfreigabe und ändern nicht den bisherigen Nachweisstand der Mathematik.

## 5. Quellenstände und Änderungsintegrität

CA-Repo [`Justus42/covering-arrays-theory`](https://github.com/Justus42/covering-arrays-theory/tree/3fcc0754ff8910f8783518c00054a24b34a42af2), Branch `main`, beim Lesen festgestellter Head:

`3fcc0754ff8910f8783518c00054a24b34a42af2`

Lean-Repo [`Justus42/open-conjecture-targets`](https://github.com/Justus42/open-conjecture-targets/commit/eb7031d1dd9c9cd9b501ad503df7a93f47bf0106), auftragsgemäß `main @ eb7031d`, vollständiger Commit über GitHub aufgelöst:

`eb7031d1dd9c9cd9b501ad503df7a93f47bf0106`

Die CA-Dateien für die F3-Grundlage wurden auf den ermittelten Commit referenziert. Der Auftrag selbst wurde zuerst auf `main` gelesen; seine Blob-ID steht unten. Die Lean-Angabe ist die vorgeschriebene Referenz für den nächsten Reproduktionsschritt, **nicht** das Ergebnis eines neuen Lean-Builds; der auftragsgemäß unveränderte §8 beruht weiter auf den F2-Belegen und den protokollierten Abnahmen.

| Quelle | Git-Blob-SHA (nicht Commit-SHA) |
|---|---|
| `docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4_F3.md` | `c99c65ec2a0f44247cdee266f0ddcc8b94566bad` |
| `docs/manuskript/r3r4_manuskript.tex` (F2 im Repo) | `9e37491e0a212add1dfd1ddf2e72711ab1e75b20` |
| `docs/manuskript/MANUSKRIPT_R3R4_F2_AENDERUNGEN.md` | `55cad5bf5434005332e668bb4f38088b7e83616b` |
| `docs/manuskript/MANUSKRIPT_R3R4_NOTIZEN.md` | `4e5b209d7078fbf0824e354b4230b6beb6edd39b` |
| `docs/fernziel/NEUHEIT_ABNAHME_CLAUDE.md` | `ceb2e380bd97be379ec7a719fa2143638d0a002a` |
| `docs/fernziel/GEMINI_TURAN_2026-12-06.pdf` | `27f5a560222a33e4a86e75e14edcd811b013ffb1` |
| `docs/fernziel/NEUHEIT_VOLLTEXT_CHATGPT.md` | `cd598ccb197a29591576ffaf115f95a73aff645d` |

**Basisprüfung:** Die frühere Chat-Datei der F2 unterschied sich von der abgelegten Repo-Fassung in einem redaktionellen CKRS-Kommentar bzw. der zugehörigen Satzstreichung in Remark 4.1. Die Repo-Version wurde lokal anhand der gelesenen Passage exakt rekonstruiert. `git hash-object` der Ausgangsdatei lieferte `9e37491e0a212add1dfd1ddf2e72711ab1e75b20`, genau den vom GitHub-Abruf gemeldeten Blob. Damit ist die Basis bytegenau die F2 im Repo, nicht bloß die ältere Chat-F2.

**Beweisintegrität:** Ein programmatischer Vergleich aller elf `proof`-Umgebungen in ihrer ursprünglichen Reihenfolge ergab vollständige String-Gleichheit einschließlich mathematischer Formeln und Zeilenumbrüche. Zusätzlich ist der gesamte Text ab `\appendix` bis unmittelbar vor `\begin{thebibliography}` exakt gleich geblieben, einschließlich B2-Hilfslemmata, Aussagen, Beweisen und Herkunftskommentaren. SHA-256 dieses identischen Anhangblocks: `4d8e6d2199e87b0cc2a406df230f3b9ae361f01b9475296c5feec69bbe121225`. Es wurde kein mathematischer Beweis ausgewechselt oder ergänzt.

## 6. Technische Kontrolle

In einem separaten Build-Verzeichnis zweimal ausgeführt:

```sh
pdflatex -interaction=nonstopmode -halt-on-error /mnt/data/r3r4_manuskript.tex
pdflatex -interaction=nonstopmode -halt-on-error /mnt/data/r3r4_manuskript.tex
```

Beide Läufe erfolgreich. Abschließender PDF-Stand: **19 A4-Seiten**, 402127 Byte; keine undefinierten Zitate oder Referenzen, keine LaTeX-Fehler, kein Rerun-Hinweis für Querverweise. Eine Underfull-hbox-Warnung (langer Lean-Bezeichner, Z. 539–540), keine Overfull-Warnung. Der Seitenzuwachs gegenüber den 18 Seiten in F2 folgt aus den ausdrücklich gewünschten Literaturabsätzen, zusätzlichen Einträgen und Commitangaben; keine Beweiskürzung zur Einhaltung der früheren Seitenzahl. Der PDF-Zwischenstand ist nur Kontrollprodukt und nicht Teil der zwei verlangten Lieferdateien. Der Text der neuen Passagen wurde aus dem kompilierten PDF zusätzlich kontrolliert.

SHA-256 der ausgelieferten TeX-Datei: `bc71091bc7607c233f58a990fdec2a6e641847fe522ab158d6785cb21b45c5db`.

## 7. Offene TODOs (vollständige Liste in F3)

| ID | Ort | Noch offen / Zuständigkeit |
|---|---|---|
| T01 | §1, Z. 59 | Original-PDF Bush 1952, genauer Satz mit Bereich, Parität, Randfällen und Seite. Abruf erneut technisch gescheitert. Justus beschafft PDF. |
| T02 | §7.4, Z. 509 | Bai „Two-block“ und Singer v1 als Originalvolltexte; verbleibende Zugriffslücken und vollständiger Zitationskettenabgleich. Tang–Woo, Tang–Chen 1984b und Akers werden gemäß Justus' Entscheidung nicht eigens beschafft und bleiben ausdrücklich ungelesene Originale. Tang–Woo ist nun in der Sache des Gewichtssatzes über zwei unabhängige Sekundärquellen belegt. |
| T03 | §8.4, Z. 554 | Commit-Text erledigt; sauberer gepinnter Lean-Neubau, Statementbindung, Axiom-Gate und archivierte Logs noch offen. Auftrag an Claude Code, nicht durchgeführt. |
| T04 | nach Literatur, Z. 747 | Akers primärer Verlagseintrag, Bai Two-block direkter Zenodo-Datensatz, RMS Theorem 6 exakte Druckseite; alle drei Abrufgrenzen dokumentiert. Ergänzende bibliografische Normalisierung für die später hinzugekommenen historischen Quellen ggf. im Zuge einer externen Redaktion. |

**T05 ist für diesen internen Auftrag abgearbeitet und aus der TeX-Datei entfernt.** Das heißt: dokumentierter Literaturabgleich eingearbeitet und Lesestände offengelegt, nicht: Vollständigkeit des weltweiten Literaturbestands oder Neuheit garantiert. Die allgemeinen Publikationsvoraussetzungen bleiben von dieser internen Erledigung unberührt.

**Abschluss:** Die F3 ist ein vollständiger, kompilierbarer interner Prüfentwurf auf der aktuellen Repo-F2. Vier TODO-Marken verbleiben; insbesondere benötigt T01 das Original-PDF und T03 einen eigenen formalen Lauf. Keine Selbstabnahme, kein PR, kein externer Kontakt.
