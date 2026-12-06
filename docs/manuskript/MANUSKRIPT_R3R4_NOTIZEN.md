# MANUSKRIPT R3/R4 – interne Notizen zur Abnahme

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Abnahme:** Claude (Opus)  
**Gegenstand:** `r3r4_manuskript.tex`, interner englischer Entwurf, `amsart`, Autor `[AUTHOR]`. Keine Einreichung, kein Kontakt nach außen, keine Änderung an einem Repository, keine Statusänderung.

## 1. Vollständiges Verzeichnis der `\todo`-Marken

| ID | Ort im Manuskript | Grund und Aufgabe für die Abnahme |
|---|---|---|
| T01 | §1 Introduction, unmittelbar nach dem Absatz zur Bush-Schranke (TeX-Zeile 54) | Der Auftrag verlangt die Einordnung zur Bush-Schranke. Die beiden zugelassenen Neuheitsdateien nennen Bush bzw. Reed–Solomon/Bush als Ausgangspunkt, geben aber keinen vollständigen Primärbeleg mit exaktem Parameterbereich. Der Entwurf nennt deshalb nur den Benchmark und behauptet keinen präzisen Satz über alle Parameter. Primärbeleg und genaue Voraussetzungen vor einer späteren externen Fassung ergänzen. |
| T02 | §7.4 Related work, Access limits (Zeile 609) | Tang–Woo 1983, Tang–Chen 1984b und Akers 1987 sind nicht im Originalvolltext gelesen. Bai „Two-block“ sowie Singer v1 fehlen ebenfalls im Volltext. Außerdem fehlt der vollständige Datenbank- und Zitationskettenabgleich. Für Rang-Konstruktionen ist insbesondere Tang–Chen 1984b prioritär. Der Entwurf zieht aus diesen ungelesenen Quellen keinerlei mathematische Folgerung. |
| T03 | §8.3 Formal verification, Axioms and scope (Zeile 644) | Die formalen Quelldateien wurden über GitHub gelesen; die CI- und Axiomangaben stammen aus den in der Tafel verlinkten Abnahmen. Kein eigener Lean-Lauf, keine eigene Prüfung des vollständigen CI-Logs und kein automatisches Axiom-Gate in der dokumentierten CI. Vor einer abschließenden Fassung die exakten Commit-Stände pinnen, Lean neu bauen und Axiomlisten einschließlich Rang-Brücke sichern. |
| T04 | Nach der Bibliografie (Zeile 683) | Vollständige bibliografische Angaben und Druckseiten aus den zugelassenen Berichten sind nicht überall vorhanden: Li–Hao, Akers, Bai „Two-block“, genaue Druckseite bei Raaphorst–Moura–Stevens. Keine fehlenden Band-, Seiten- oder DOI-Angaben erfunden. Die Lesestandmarkierungen bleiben absichtlich im internen Literaturverzeichnis. |

**Mathematische Lücken:** In den beauftragten Beweisketten RA1/RA2, RL, RA3, B2/D1/D2 und RG(a)/(b) wurde bei der Übertragung keine konkrete fehlende Beweisstufe festgestellt, die eine eigene mathematische Ergänzung erfordert hätte. Die TODOs sind Beleg-, Literatur- und Reproduktionslücken, keine Widerlegung eines der Hauptsätze. Das ist keine unabhängige Neuabnahme der mathematischen Beweise; die im Auftrag geforderte Abnahme bleibt bei Claude. Insbesondere wurden keine neuen Hilfssätze gesucht und keine der ausgeschlossenen Rechnungen als Beweis eingefügt.

## 2. Widersprüche, Mehrdeutigkeiten und Notationskollisionen

| Nr. | Quellenbefund | Behandlung im Manuskript |
|---|---|---|
| N1 | `FERNZIEL.md`, R2, „Konstruktionsgrenze“ benutzt Δ auch für den Überschuss jedes Rang-Arrays; Δ ist im Auftrag eigentlich als `CAN − q^t` definiert. `IDEEN_FABLE.md` RG(b) schreibt korrekt `|A|−q^t`. | Theorem C benutzt ausdrücklich `|A|−q^t`. Es ist kein allgemeiner CAN-Lower-Bound. Die Aussage gilt für die vollständige Rangverlustmenge bzw. ihr volles Urbild, nicht für beliebige ausgedünnte Teilmengen. |
| N2 | RA1–RA4 verwenden `s` für die Körperordnung, `n=t+r`, `D=t+2r−1`, `r` für die freien Spalten. B2 (`Challenge.lean`, Prosakette) verwendet `s=q−1`, `n=t+1`, `D=q^t s(n−q)`, `r=y mod s`. Bei Labels kann `s≠q−1` sein. | B2 erhält die lokalen Symbole `σ=q−1`, `u=t+1`, `𝒟=q^t σ(u−q)`, `ρ(z)=z mod σ`. In §4 bezeichnet `J` ausschließlich `binom(u,2)`. Das globale `r` bleibt Spaltenüberschuss. |
| N3 | Die Rank-Konstruktion benötigt eine Symbolmenge aus genau `s+1` projektiven Richtungen; bei RL gibt es `q≥s+1` verschiedene Labels, von denen mehrere dieselbe Richtung bezeichnen. | `A_T` ist projektiv; `A_T^π=π^{-1}(A_T)` ist das Label-Array. Die Überdeckungsargumente und die Mittelung werden getrennt geführt. Das Alphabet `Q` bezeichnet im Haupttext eine Menge, während in §7 das großgeschriebene `Q` der Fremdnotation die Körperordnung bezeichnet; dieser Wechsel ist durch den Literaturkontext kenntlich. |
| N4 | In `IDEEN_FABLE.md` RL-R2 und der Gegenlese ist die ursprüngliche additive Asymptotik für `g=o(q)` ausdrücklich korrigiert: `(3g+4+o(1))` folgt so nur bei `g=o(√q)`; bei `g=o(q)` gilt die relative Form. | §6 übernimmt die korrigierte relative Fehlerform `O((g+1)/q)` und die additive Form nur im zulässigen Bereich. Bei `q=p+2` mit ungerader Primzahl ist `g≤1`, nicht zwingend `g=1`. |
| N5 | Der Auftrag schreibt im Ordnungskorollar auch bei „beschränktem g“ `Θ_r`. Die Gegenlese von RL bestätigt die Verallgemeinerung, ohne den Index des Θ-Symbols zu präzisieren. | Für `q=s+1` bleibt `Θ_r`. Für `0≤g≤G_0` wird `Θ_{r,G_0}` bzw. die Abhängigkeit von beiden festen Schranken explizit. Die obere Abschätzung ist dieselbe geometrische Reihe aus RA3, angewandt auf RL; keine weitere mathematische Methode. |
| N6 | Der Auftrag enthält die Schreibweise `Δ ≤ q^t(…) = (r+1+O_r(1/q))q^{t−1}`. In der Tafel R4 steht bei `r ≍ q` kurz „nur Θ(q^t)“. RA5 und die Gegenlese präzisieren, dass bei variablem r nur die Ordnung der **garantierten Schranke** gemeint ist. | §3.2 trennt exakte Ungleichung und asymptotische obere Schranke. Keine Gleichheit für das tatsächliche Δ und keine Θ-Behauptung bei wachsendem r. RA5 ist nicht als zusätzlicher Satz aufgenommen. |
| N7 | `R3_DIAGONALE.md` D1/D2 enthält eine Symbolschnittfortsetzung für alle `t≥2q−2`, K3D-3 dagegen eine Grenzaussage bei festem q und t→∞, danach q→∞. Die Tafel enthält sowohl eine Zeile „Ordnung“ für große t als auch die ältere Frage nach der Ordnung bei `t=q`. | Theorem B/Korollar gelten uniform ab `2q−2`. Die K3D-Konstante `121/120` wird nur in der Bemerkung über γ genannt. Kein Übertragen auf `t=q`. In R2 gilt die allgemeine Θ-Aussage nicht, da `q−1<2q−2`. |
| N8 | B2s Flächenrechnung Glieder 4–7 setzt verschiedene Zeilen voraus; der Satz B2 und L1 gelten mit Wiederholungen. `RangBruecke.lean` arbeitet mit Mengen, `Challenge.lean` und `R3OrderChain.lean` mit Zeilenindizes. | §2 unterscheidet die Modelle; im Lochlemma wird nur die Endungleichung über Monotonie auf Wiederholungen übertragen. Das Aufladen auf Projektionen zählt ausdrücklich Indizes. Für die Obergrenze ist das Ausrollen eines endlichen Zeilensatzes in eine Liste unschädlich; L2 stellt diese Verbindung her. |
| N9 | `Challenge.lean` enthält absichtlich `sorry` bei B2; `Solution.lean` benutzt dagegen `B2.b2_bound_of_glieder`. Die Beweise in `RangAllgemein.lean` und der CA-Rangprosa haben unterschiedliche Form (ein Kernargument versus Quotienten-Fallunterscheidung). | §8 verweist auf `Can464.Solution.b2_bound`, nicht auf das offene Challenge-Theorem. Beide Fassungen des Rangarguments werden klar unterschieden. Der mathematische Text übernimmt die Fallunterscheidung aus RA1. |
| N10 | `R3_RANG_LEAN_ABNAHME_CLAUDE.md` nennt im ursprünglichen Stand die Rang-Brücke und RA3 als nicht formalisiert; der Nachtrag (PR 63) schließt die Brücke, PR 64 formalisiert L1–L3. `RangAllgemein.lean` formuliert RA2 bereits für beliebige endliche Labeltypen, aber noch nicht die labelled CA-Eigenschaft. | Beleg A für RA1/RA2 inklusive Brücke und für die endlichen Schranken L1–L3; Beleg B für RL als ganzen CA-Satz, RG und Asymptotik. Die Größenabschätzung von RL ist als formaler Spezialfall von `ra2_general` erkennbar. |
| N11 | `NEUHEIT_VOLLTEXT_CHATGPT.md` §5.2 führt „The use of linear sums in exhaustive testing“ als Tang–Chen (1987); die spätere Korrektur in `NEUHEIT_ABNAHME_CLAUDE.md` nennt Akers. Li–Hao war im Gemini-Abgleich nur Abstract/Paywall, wurde aber laut späterer Claude-Abnahme im Original gelesen. | Akers 1987 und Li–Hao mit dem korrigierten Lesestand geführt. Tang–Chen 1984b (`Logic test pattern generation using linear codes`) bleibt separat als ungelesen gekennzeichnet. Keine Sachbehauptung aus einem ungelesenen Original. |
| N12 | `R3_RANG_ALLGEMEIN.md`, `R3_DIAGONALE.md`, `IDEEN_FABLE.md` und `K3D_KOPPLUNG.md` enthalten ursprüngliche C-Markierungen neben inzwischen akzeptierten Sätzen. `FERNZIEL.md` und die Gegenlesedateien sind zeitlich später bzw. maßgeblich für die Belegart. | Kommentare nennen die aktuelle dokumentierte Belegart und die eigentliche Beweisquelle. Keine Selbstabnahme; K3D-3 wird entsprechend Auftrag/Tafel als B zitiert, ohne seine Rechnung oder Beweiskette einzubauen. |
| N13 | Der Auftrag sagt „keine Summenfasern“, verlangt aber zugleich γ und D1. D1 benutzt für die Existenz des Grenzwerts ein einfaches Nullsummen-Array als obere Schranke. | Nur dieser D1-Schritt in Remark 4.1; keine D4-/D5-Aussage, keine Achsenmenge, keine modulare Basisfaserkonstruktion, keine entsprechende Literaturdebatte. Tang–Chen 1984a wird deshalb nicht als eigener Literaturabschnitt aufgenommen. |

## 3. Abgleich mit dem Auftrag (Umfang und Quellen)

| Gegenstand | Ort / Behandlung | Beleg gemäß Quellenstand |
|---|---|---|
| A (RA1/RA2) | §3, vollständige Überdeckung und Mittelung | A |
| A′ (RL) | §3.1, vollständige Übertragung über Surjektion | B (Größenanteil A) |
| Explizites Korollar (RA3/L3) | §3.2, geometrische Summe und feste-r-Asymptotik | A endlich / B asymptotisch |
| B (B2/D1/D2/L1) | §4.1–4.2, B2-Glieder 0–11 in Prosa, Symbolschnitt und Spaltenstreichung | A |
| Ordnung | §4.3, uniform in t, beschränkte Lücke präzisiert | B, endliche Zutaten A |
| C (RG) | §5, gekürzter Rangverlust und erzwungene volle Geraden | B |
| Anwendung R2 | §6, beide geforderten Alphabetfolgen, R2-K nur genannt | B |
| γ (K3D) | Remark 4.1, Grenzwert und Konstante, K3D-Beweis nicht aufgenommen | B |
| Literatur, Formalisierung, offene Fragen, KI | §§7–9, Statement on AI use, References | Lesestand / A–D getrennt |

Kein R1, keine D4/D5-Summenfasern, keine Tabellenrekorde, kein ZP, keine Zylindersumme. RA1-max erscheint nicht als zusätzlicher mathematischer Satz; die kleinste Lean-Negativkontrolle ist nur in §8 als formaler Umfangshinweis erwähnt. B2-Zellbeispiele aus Gliedern 12–14 sind nicht als Resultate aufgenommen. Die Hilfslemmata zur Projektion und Lochzählung sind lediglich die Glieder der ausdrücklich beauftragten B2-Kette, keine zusätzlichen Forschungsresultate.

### Quellenstand / Reproduzierbarkeit

Alle Abrufe über GitHub auf `main`; die folgenden Blob-SHAs sind die beim Lesen gelieferten Dateifingerabdrücke (keine Commit-SHAs). Nach den Abrufen beobachtete Branch-Heads: CA `c70f2ca9d17bf92ae29a4d5242e3fc362e30b616`, Lean `0dbfcffc6e67725e718de2c6fcb1619a71c102`. Die früheren Abrufe wurden nicht auf diese beiden nachträglich ermittelten Commits gepinnt. Deshalb sind die Einzel-Blob-SHAs der belastbarere Nachweis für die gelesenen Dateien; die Heads nicht als garantierter atomarer Snapshot missverstehen.

CA-Repo [`Justus42/covering-arrays-theory`, `docs/fernziel/`](https://github.com/Justus42/covering-arrays-theory/tree/main/docs/fernziel):

| Datei | Blob-SHA |
|---|---|
| AUFTRAG_MANUSKRIPT_R3R4.md | `720cf5aa4199eb418408ff6aa859b370629631bd` |
| FERNZIEL.md | `6ca9e44a7417ec9ed962247a06c7737770d43e0d` |
| R3_RANG_ALLGEMEIN.md | `9686dc731a2ef6c72e809b1bcedfb54eaea4d970` |
| R3_RANG_GEGENLESE_CLAUDE.md | `56f76d47d144c0581966207840cab88b736d4818` |
| R3_DIAGONALE.md | `20d0f6ccefeabbba4618abbd2ba3b17910ac8553` |
| IDEEN_FABLE.md | `ae9cbc01dcf05316179357f5d5412cf5f0e2c59d` |
| IDEEN_FABLE_GEGENLESE_CLAUDE.md | `cfb74d11905b283a9bbb1ddecea3d982b4acdd80` |
| K3D_KOPPLUNG.md | `f9b3209baa3c63b90a2ddf53adf19306b704379c` |
| NEUHEIT_ABNAHME_CLAUDE.md | `870e40b750ca9661d06b7136e300ff89f00961ca` |
| NEUHEIT_VOLLTEXT_CHATGPT.md | `cd598ccb197a29591576ffaf115f95a73aff645d` |
| R3_RANG_LEAN_ABNAHME_CLAUDE.md (in der Tafel verlinkter Axiom-/CI-Beleg) | `697bb54c8541a5bfb47041780ff9d240dc50ea2a` |
| R3_ORDNUNG_LEAN_ABNAHME_CLAUDE.md (ebenso) | `d794a0f902b43963c4252cd7bac187f44432145c` |

Lean-Repo [`Justus42/open-conjecture-targets`, `ziele/can-464/lean/Can464/`](https://github.com/Justus42/open-conjecture-targets/tree/main/ziele/can-464/lean/Can464):

| Datei | Blob-SHA |
|---|---|
| RangAllgemein.lean | `a59ad0eb06b6ad8ddcba8d1b368c51a6fcfc65bf` |
| RangBruecke.lean | `43ee2625fc099ab8ade00e705acd7b1e7f3f3ece` |
| R3OrderChallenge.lean | `0c2e25c72aeea3650ea8a31047456b0293409cc5` |
| R3OrderChain.lean | `f2855fe94717ba9685edfce108860620ad6f08f0` |
| Challenge.lean | `a8e527f0e447862c9ce9e04824b2ca78f5153b35` |
| Solution.lean | `51116be040a6ea6aa299bb5c64c44abaaeb20815` |
| `ziele/can-464/behauptungen/b2-symbolschnitt-t-t2-q.md` (in Challenge.lean genannte Prosa) | `276b7569fa8b2ecea73d56714cab01775903939f` |

**Technische Kontrolle:** `pdflatex -interaction=nonstopmode -halt-on-error r3r4_manuskript.tex`, zweimal im abschließenden Layout ausgeführt; Ergebnis 16 A4-Seiten, keine Kompilierfehler, keine undefinierten Zitate oder Referenzen, eine harmlose Underfull-hbox-Warnung bei einem langen Lean-Bezeichner. Entscheidung für `amsart` 10pt mit 14 cm Textbreite und 22 cm Texthöhe, um den gewünschten Umfang ohne Kürzung der B2-Prosa einzuhalten. Der PDF-Zwischenstand diente nur der Kompilierkontrolle und ist nicht Teil der Lieferung. Keine externe Literatursuche in diesem Manuskriptdurchgang; nur die dokumentierten Lesestände der beiden Neuheitsberichte übernommen. Kein erneuter Lean-Build und keine eigene Ausführung der mathematischen Rechenversuche.

## 4. Einschätzung (fünf Sätze)

Das Paket trägt als ein zusammenhängendes Paper, weil die projektive Rang-Konstruktion und die uniforme Untergrenze unabhängig voneinander hergeleitet werden und im festgelegten Parameterregime zu einer passenden Ordnung führen. Die Klassenuntergrenze und die Anwendung R2 sind sinnvolle Ergänzungen, solange sie klar von der globalen Θ-Aussage getrennt bleiben. Der größte noch offene Punkt für eine externe Fassung ist der Primärliteraturabgleich, insbesondere Tang–Chen 1984b, gefolgt von der präzisen Bush-Einordnung. Die B2-Prosa ist der längste Beweisteil und sollte bei der Abnahme nochmals auf Übereinstimmung der Zählgrößen, Vorzeichen und Wiederholungsbehandlung mit der akzeptierten Kette geprüft werden. Der Entwurf ist als internes Prüfmanuskript verwendbar, nicht als einreichungsfertiger Artikel.
