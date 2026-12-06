# Manuskript R3/R4 – Fassung 2: Änderungsnachweis

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Abnahme:** Claude (offen)

**Auftragsgrundlage:** `docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4_F2.md`. Interner Arbeitsentwurf, nicht zur Einreichung oder externen Weitergabe. Die Autorzeile bleibt `[AUTHOR]`. Keine Änderung an den Repositories, keine neue mathematische Herleitung, keine Statusänderung durch diesen Bericht.

## 1. Änderungen nach Auftrag

Die Zeilenangaben beziehen sich auf die mitgelieferte F2-TeX-Datei.

| Punkt | Ort | Änderung und Beleg |
|---|---|---|
| 1 – RL/RG Lean A | Abstract; §1; §2.1, Theorem A′ und C; §§3.1, 5, 6 und 8 | Die endlichen Aussagen RL1, RL2 und RG(a),(b) erhalten Beleg A gemäß `RL_RG_LEAN_ABNAHME_CLAUDE.md`. Die asymptotischen RL-R2-Auswertungen, die Ordnungsaussagen als Asymptotik und die weitergehenden Prosaresultate bleiben B. RG(c) wird nicht als formalisiert ausgegeben. |
| 2 – Bush | §1, Zeilen 53–58; Literatur `Bush` | Vollständiger bibliographischer Eintrag mit DOI. Das Original war nicht lesbar; deshalb bleibt T01 bestehen. Als überprüfbarer Zwischenstand wird nur die bei CKRS, Lemma 3.3, verwendete Konstruktion für Primzahlpotenz q, 2≤t≤q, Breite q+1 genannt. Diese wird ausdrücklich nicht als universelle maximale Breite ausgegeben. |
| 3 – Hauptsätze vorziehen | §2.1 (Zeilen 120–200), §3–5; Anhang A (ab Zeile 551) | Definitionen der Rangarrays und alle Hauptaussagen A, A′, explizites Korollar, B, C und Ordnungskorollar stehen zusammen vor den Beweisen; alle Hauptsätze stehen auf Druckseite 4. Der gesamte B2-Text samt Aussage und Beweiskette wurde aus dem Hauptteil in Anhang A verschoben. Die Beweise zu den übrigen Resultaten bleiben an ihren sachlichen Orten. |
| 4 – γ und CKRS | §4.2, Bemerkung „Diagonal limit“, Zeilen 359–369 | Die Monotonie wird der klassischen CKRS-Ableitungsungleichung zugeordnet; die Gleichungsnummer im eingesehenen Autoren-Preprint ist (7), nicht (8). Der elementare obere Bound γ≤q−1 wird getrennt durch die bereits vorhandene Nullsummenkonstruktion D1 erläutert. Keine Neuheitsbehauptung für den Grenzwert. Der stärkere K3D-Grenzwert bleibt B und wird nicht auf endliches t=q übertragen. |
| 5 – Übergangsbereich | Abstract; §1; §4.2; §9 | Explizit: uniforme Ordnung Θ_r(q^{t−1}) für festes r≥2 und q=s+1 (bzw. beschränkte Lücke) nur im Satzregime t≥2q−2. Bei t=q auf der Diagonalen stehen asymptotisch die B2-Untergrenze (2−o(1))q^{t−2} und die Rang-Obergrenze (3+O(1/q))q^{t−1} gegenüber. Die Lücke im Exponenten bleibt offen. Kein Schluss von einer Klassenuntergrenze auf CAN. |
| 6 – Knoten-Turán | §4.2, Bemerkung „Vertex Turán interpretation“, Zeilen 371–377 | Äquivalenz zwischen Treffermengen sämtlicher voller Koordinaten-2-Flächen und CA(N;n−2,n,q) ohne doppelte Zeilen; komplementäre Grenzdichte 1−(1+γ(q))/q², Trefferdichte (1+γ(q))/q². Abgrenzung von beliebigen Vierzyklen. Li–Hao bei q=3 nach dokumentierter Gegenlese: die Dichte der vollen verbotenen Fläche wird dort nicht bestimmt. Keine universelle Neuheitsbehauptung; T05 ergänzt. Grundlage: `R3_DIAGONALE.md`, D1 und Abschnitt 2, `NEUHEIT_ABNAHME_CLAUDE.md`, A5. |
| 7 – Literatur | §7.4; Literaturverzeichnis, Zeilen 697–718 | Fehlende Metadaten soweit überprüfbar ergänzt; insbesondere Bush, Alon, CCK, CKRS, Ellis–Ivan–Leader (beide Arbeiten), Li–Hao, Sarkar–Colbourn und Tang–Chen. Akers und Bai Two-block mit ausdrücklich vorläufigem Metadatenstatus. Lesestände der Quellen nicht hochgestuft; reduzierte TODOs T02/T04 bleiben. |

Die strukturelle Änderung ist bewusst eine **Umstellung statt Neufassung der Mathematik**. Alle 11 `proof`-Umgebungen sind gegenüber der GitHub-Fassung 1 textidentisch (Vergleich als Multimenge der vollständigen Umgebungen); auch der vollständige verschobene B2-Block stimmt textidentisch überein. Belegkommentare und Querverweise außerhalb der Beweisblöcke sind aktualisiert.

## 2. Lean-Zuordnung

Gelesen wurden die drei im Auftrag genannten Dateien `RankLabelChallenge.lean`, `RankLabelChain.lean`, `RankLabelChecks.lean` im zweiten Repository.

| Aussage | Formale Deklaration | Reichweite |
|---|---|---|
| RL1 – Überdeckung | `Can464.RankLabel.labelCover : LabelCover` | Jede Aufzählung mit der vollen Rangverlustmenge als Bild ist ein CA, auch bei Wiederholungen. |
| RL2 – Größe | `Can464.RankLabel.labelSize : LabelSize` | Existenz einer wiederholungsfreien Aufzählung mit der ganzzahligen Produktungleichung, äquivalent zur endlichen Schranke in A′. |
| RG – Klassengrenze | `Can464.RankLabel.classBound : ClassBound` | Untere Kardinalitätsschranke für die volle Rangverlustmenge bei t≥2. |

Die Checks-Datei bindet die drei Aussagen an die zugehörigen Typen, prüft die Existenz der Aufzählung und gibt die Axiome aus. Die dokumentierte Abnahme von PR #65, Lauf 26 (`47670114320`), nennt für alle drei nur `propext`, `Classical.choice`, `Quot.sound`. Das ist ein übernommener CI-Befund, **kein in diesem Auftrag neu ausgeführter Lean-Build**. Es besteht weiterhin kein automatisches Fehler-Gate für unerlaubte Axiome gemäß dem Abnahmevermerk. `RankLabelChain.lean` beweist RG über eine feste gestrichene Spalte; die zusätzliche Schnittabschätzung RG(c) wird dadurch nicht beansprucht.

## 3. Primärquellenkontrolle und Bibliographie

### Bush (T01)

- K. A. Bush, *Orthogonal arrays of index unity*, Ann. Math. Statist. **23** (1952), 426–434, [DOI](https://doi.org/10.1214/aoms/1177729387). Metadaten u.a. über [CiNii](https://cir.nii.ac.jp/crid/1363670319044624256) bestätigt.
- Versucht: Project Euclid (Artikelseite, PDF, DOI-Ziel, [alter PDF-Pfad](https://projecteuclid.org/download/pdf_1/euclid.aoms/1177729387)), außerdem [JSTOR](https://www.jstor.org/stable/2236685) und PDF-Pfad. Keine lesbaren Originalsatzseiten erhalten. Der genaue Satz, seine Fallunterscheidungen und Originalseiten können deshalb nicht als nachgelesen ausgegeben werden.
- Folglich keine Übernahme eines bloß sekundär zitierten vollständigen Bush-Satzes. T01 bleibt offen, wie vom Auftrag für den Fall fehlenden Zugangs ausdrücklich vorgesehen.

### CKRS (Korrektur der Gleichungsnummer)

In der [frei zugänglichen Autorenfassung](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf) wurden die einschlägigen Seiten des Originals als PDF angesehen:

- Seite 5, Gleichung **(7)**: `CAN(s,n,q) ≤ floor(CAN(s+1,n+1,q)/q)`. Dies ist der Symbolschnitt, aus dem die Monotonie des normalisierten diagonalen Überschusses folgt.
- Seite 7, Lemma 3.3 samt Beweis: die polynomialen Arrays mit `CAN(s,q+1,q)=q^s` für eine Primzahlpotenz q und 2≤s≤q liefern den gesicherten Konstruktions-Benchmark für die Einleitung.
- Die in der Abnahme genannte Gleichung (8) ist im eingesehenen Preprint nicht die Symbolschnitt-Ungleichung. Da die Satzfassung des Journals nicht unabhängig eingesehen wurde, verweist F2 ausdrücklich auf die **Nummer der Autorenfassung**; eine unterschiedliche Nummerierung der Druckfassung ist nicht ausgeschlossen.
- Der Nullsummen-Bound und die Folgerung für γ bleiben der vorhandenen elementaren D1-Argumentation zugeordnet; CKRS wird nicht ungesichert als Quelle der gesamten γ-Bemerkung ausgegeben.
- Bibliographischer Eintrag: [DOI 10.1016/j.dam.2010.03.008](https://doi.org/10.1016/j.dam.2010.03.008), Discrete Applied Mathematics 158 (2010), 1158–1180.

### Weitere bibliographische Ergänzungen

| Eintrag | Überprüfbare Metadaten / Fundstelle | Lesestand |
|---|---|---|
| Alon | [Verlagsartikel](https://www.sciencedirect.com/science/article/pii/S1071579724001527), Finite Fields and Their Applications 100 (2024), 102513, DOI [10.1016/j.ffa.2024.102513](https://doi.org/10.1016/j.ffa.2024.102513) | Vorhandener Volltext-Lesestand unverändert. |
| Chateauneuf–Colbourn–Kreher | [Verlags-DOI](https://doi.org/10.1023/A:1008379710317), DCC 16 (1999), 235–242; Initiale M. A. ergänzt. | Autoren-Preprint. |
| Ellis–Ivan–Leader | [Verlag](https://doi.org/10.1112/blms.13171), Bull. London Math. Soc. 56 (2024), 3838–3853; [Small hypercubes](https://doi.org/10.1137/24M1710413), SIAM J. Discrete Math. 39 (2025), 1363–1371. | Volltext gemäß F1; Small hypercubes arXiv. |
| Li–Hao | [Verlagsartikel](https://www.sciencedirect.com/science/article/pii/S0166218X22000130), Discrete Applied Mathematics 311 (2022), 129–141, DOI [10.1016/j.dam.2022.01.015](https://doi.org/10.1016/j.dam.2022.01.015). | Volltext-Lesestand aus der späteren Gegenlese; F2 kontrolliert Metadaten, nicht den kompletten Artikel erneut. |
| Sarkar–Colbourn | [Verlags-DOI](https://doi.org/10.1137/16M1067767), SIAM J. Discrete Math. 31 (2017), 1277–1293. | ArXiv-Volltext. |
| Tang–Chen | [IEEE-DOI](https://doi.org/10.1109/TC.1984.1676501), IEEE Transactions on Computers C-33 (1984), 845–850. | Original nicht gelesen. |
| Akers | Vorläufige Sekundärmetadaten: S. B. Akers, 13 (1987), 475–483, DOI 10.1016/0898-1221(87)90077-0 ([Sekundärnachweis](https://scispace.com/papers/the-use-of-linear-sums-in-exhaustive-testing-2vbya3yg21)); Verlagsnachweis nicht abrufbar. | Original nicht gelesen; T04. |
| Bai Two-block | DOI 10.5281/zenodo.24055371 gemäß Neuheitsabnahme und Metadatenspiegel; direkter Zenodo-Abgleich nicht gelungen. | Originalvolltext nicht geprüft; T02/T04. |
| Raaphorst–Moura–Stevens | DOI und Artikelspanne aus F1 beibehalten; genaue gedruckte Satzseite weiterhin nicht gesichert. | HTML-Volltext; T04. |

Die bibliographischen Änderungen begründen keine zusätzliche Prioritäts- oder Neuheitsbehauptung. Insbesondere gelten die dokumentierten Zugriffsbeschränkungen für Tang–Chen 1984b, Tang–Woo und Akers unverändert. Die Entscheidung aus dem Neuheitsnachtrag, diese drei Originale nicht eigens zu beschaffen, wurde respektiert.

## 4. Offene TODOs (vollständige Liste in F2)

| ID | Ort (TeX-Zeile) | Offen / Grund |
|---|---|---|
| T01 | §1, 58 | Originalsatz Bush mit Parameterbereich, Paritäts- und Randfällen und Seitenzahl nicht überprüft; Originalzugang fehlgeschlagen. |
| T02 | §7.4, 489 | Bai Two-block und Singer v1 noch nicht im Originalvolltext abgeglichen. Die drei ausdrücklich nicht beschafften Testgenerierungs-Originale bleiben als Einschränkung ausgewiesen. |
| T03 | §8.4, 530 | Auf exakten Commits gepinnter Lean-Neubau einschließlich Axiom-Gate und archivierter Logs. PR-65-Befund übernommen, kein eigener Lauf. |
| T04 | Nach Literatur, 718 | Primärverifikation Akers-Metadaten, direkter Zenodo-Abgleich Bai Two-block, exakte Druckseite bei Raaphorst–Moura–Stevens. Li–Hao-Metadaten sind in F2 überprüft und aus dem TODO entfernt. |
| T05 | §4.2, 377 | Gemini-Literaturabgleich Turán ausstehend; keine neue umfassende Literaturabnahme behauptet. |

## 5. Quellenstand und technische Kontrolle

### GitHub-Lesestand

Basis: `Justus42/covering-arrays-theory`, `main`. Die F1-Datei aus dem Repo (nicht eine eventuell ältere Chat-Datei) ist die Grundlage. Ihr vollständiger Git-Blob-Hash wurde lokal mit `git hash-object` reproduziert. Die folgenden Hashes sind **Blob-SHAs**, nicht Commit-SHAs.

| Datei | Blob-SHA |
|---|---|
| `docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4_F2.md` | `b021f9e6015c8eb34f39c5979e0bea093aaf3a18` |
| `docs/manuskript/r3r4_manuskript.tex` | `f5de06157d579d6f5fa084497612b0f0b2facc77` |
| `MANUSKRIPT_R3R4_NOTIZEN.md` | `4e5b209d7078fbf0824e354b4230b6beb6edd39b` |
| `MANUSKRIPT_R3R4_GEGENLESE_CLAUDE.md` | `af4bd5701c3cc38b4e612da958b875d195c409de` |
| `docs/fernziel/STRATEGIE_CHATGPT.md` | `b58639c1e031cc2e3f66a65a1ba77ea36fc850f0` |
| `STRATEGIE_ABNAHME_CLAUDE.md` | `1a5cfce65be881410da6bc7fbf32c96b1351113b` |
| `RL_RG_LEAN_ABNAHME_CLAUDE.md` | `983bc199f08d3bb6bcff15b281db1a2915d13ab8` |
| `NEUHEIT_ABNAHME_CLAUDE.md` | `1c2f887d23eb6562684f037a413faa5eeebbd6c3` |

Lean-Repository `Justus42/open-conjecture-targets`, `main`, Pfad `ziele/can-464/lean/Can464/`:

| Datei | Blob-SHA |
|---|---|
| `RankLabelChallenge.lean` | `4c964a18d7e52f494bcde39d4ed275dad58fc51b` |
| `RankLabelChain.lean` | `c12f3169595acf877cf06f732fe84e55b9a8e447` |
| `RankLabelChecks.lean` | `2ecced6b0aab3c446dfd3c813a8461519fba4f69` |

Nach den Abrufen beobachtete Branch-Heads: CA `ed57012e75e7742775d84454f9ee3c61fe9dcdad`, Lean `4fb605eccb5816179833ed782b362283baefa8b1`. Die Abrufe wurden nicht atomar auf diese beiden nachträglich ermittelten Commits gepinnt. Die jeweiligen Blob-SHAs dokumentieren die tatsächlich gelesenen Versionen.

### Prüfergebnis der LaTeX-Fassung

- Befehl: `pdflatex -interaction=nonstopmode -halt-on-error r3r4_manuskript.tex`, zweimal ausgeführt.
- Ergebnis: 18 A4-Seiten, keine Kompilierfehler, keine undefinierten Zitate oder Referenzen, keine Overfull-Warnungen. Zwei nicht fatale Underfull-Warnungen (eine vbox, eine hbox) im zweiten Lauf.
- Textvergleich: 11/11 vollständige Beweisumgebungen unverändert, keine hinzugefügt oder entfernt. Verschobener B2-Text unverändert; SHA-256 des ursprünglichen Blocks `2427735bae8c82165ef671fab849ec592f0e8f9d56da73ff4c62408cfa0072f9`.
- SHA-256 der ausgelieferten TeX-Datei: `599476158a1797607bb5d067683070549924cc610c328f36e5a91cd77c889ef9`.

## 6. Einschätzung für die Abnahme

F2 übernimmt die seit F1 hinzugekommene formale Absicherung von A′ und C, ohne die akzeptierten mathematischen Beweise zu verändern. Die Resultate sind auf den ersten Seiten sichtbar, der lange B2-Beweis bleibt vollständig im Anhang verfügbar, und der Grenzbereich t=q ist deutlicher vom Ordnungssatz getrennt. Der CKRS-Abgleich hat eine editionsabhängige bzw. im geprüften Preprint falsche Gleichungsangabe sichtbar gemacht, die nun präzise bezeichnet wird. Die wichtigsten verbliebenen Aufgaben sind der originale Bush-Satz, der gezielte Turán-Literaturabgleich und die reproduzierbare Lean-Axiomkontrolle; auch die ausdrücklich benannten Literaturzugangslücken bestehen weiter. Eine Freigabe zur Einreichung oder externe Weitergabe wird nicht beansprucht.
