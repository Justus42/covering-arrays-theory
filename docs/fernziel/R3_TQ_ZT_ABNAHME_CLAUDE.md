# Kurzabnahme Z-T-Runde 11.12. (Nr. 58, Störungs-Pilot, Hyperebenen-Satz)

Stand: 11.12.2026, 13:30. Claude (Opus 5.5), Orchestrator R3/R4. Kurzabnahme nach §0 der Übergabe vom 11.12.: Kernschritte von Hand nachgerechnet, kein eigener Code. Lieferungen: [Nr. 58](R3_TQ_NR58_CHATGPT.md), [Störung](R3_TQ_ZT_STOERUNG_CHATGPT.md), [Hyperebenen-Satz](R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md) (alle ChatGPT, Lesestand `a9f162e`).

**Fernziel (seit 11.12. ausdrücklich):** Stabilitätssatz für lateinische Hyperwürfel. Jede Teilmenge `T` eines lateinischen Hyperwürfels `L ⊆ [q]^{q+1}`, die alle 2-Flächen trifft, hat `s = |T| − b = ω(b/q²)` (Z-T). Zuerst für additive `L`, dann robust gegen Störung (KV-L), daraus Lemma Z.

## Urteile

| Nr. | Aussage | Quelle | Urteil | Belegart |
|---|---|---|---|---|
| 58 | Z-T periodisch Rang 4, komplanar: `s ≥ (1 − 1/q)·b` | Fable §4.2 | **leer.** Normierte Spalten spannen bei Rang 4 den ganzen affinen Dreiraum auf, also sind sie nie komplanar (von Hand nachgerechnet). Aus dem Register streichen. | B |
| 60 | Periodisch **Rang 3** in additiver Hülle: `s ≥ (1 − 1/q)·b`, scharf (Kreuz) | Nr.-58-Gegenlese §4 | richtig; Jamison / Brouwer–Schrijver im Original geprüft (ChatGPT), Übertragung von Hand nachgerechnet | B |
| 61 | **Satz H:** `T = Λ^{-1}(W) ⊆ L` additiv, Rang `r`, `A = q^{r−2}`, `δ = \|W\| − A`: `qδ² ≥ (q−1)A + (q−2)δ` | Hyperebenen §1 | Kern von Hand nachgerechnet: Schubfach auf den `q+1` normierten Spalten ⇒ jede affine Hyperebene von `H` trägt `≥ A/q` Punkte; Inzidenzidentität `Σ(m − N/q)² = AN − N²/q` mit `M − M′ = A`, `M′ − M/q = −1/q`; Abschluss stimmt. | B |
| 61a | Folgen: Rang 4 `s ≥ b/q`, Rang 5 `s ≥ (1−o(1))·b/q^{3/2}` – Z-T in beiden Rangklassen; Rang 6 nur Konstante | Hyperebenen §1.4 | richtig (Rang 4: `δ = q − 1` verletzt, `δ = q` erfüllt H) | B |
| 61b | Additive `F₄`-Hülle (`q = 4`, `Λ = id`, Rang 5): `s_min ≥ 8` | Hyperebenen §1.4 | richtig; `q = 3` analog `s ≥ 3` (wahr: 4) | B |
| 62 | Lange Arrays (`q+2` Spalten), `W` in einer Hyperebene: dieselbe Schranke; in dieser Teilklasse Korang 4 von `√q` auf `q` | Hyperebenen §1.5 | plausibel, Abgleich mit KORANG-S4 / Satz U offen | C (Gegenlese) |
| 63 | **H-R:** Ausreißer außerhalb `H` müssen über `Ω(q)` Schichten verteilt sein | Hyperebenen §2 | Dreiecksungleichung plausibel, nicht nachgerechnet | C (Gegenlese) |
| 64 | Volle Ränge: Hyperebenenbedingungen allein reichen nicht (Zufallsmenge) | Hyperebenen §3.1 | plausibel; benennt die Grenze von H | C |
| 65 | Z-T unter Störung, Messung | Störungs-Pilot | `q = 3`: `s = 4` bis Defekt `m ≤ 2` (alle `r ≤ 3`), `m = 6, 9`: `s = 3`; fünf Zellen nur Intervall. Kein Zusammenbruch. `r = 1` absorbierbar (Lemma im Bericht). `q = 4`: Suche nur mit `P ⊆ F₄`-Hülle, nur Obergrenzen. | Messung |
| 66 | `F₄`-Hülle: neue Obergrenze `s ≤ 24` (88 Punkte), also mit 61b: **`8 ≤ s_min(F₄) ≤ 24`** (vorher 3–31) | Störungs-Pilot §3 | Zeuge von ChatGPT mit getrenntem Prüfcode verifiziert; eigene Nachprüfung offen | Messung |

## Lesart

- **Erster echter Fortschritt Richtung Fernziel.** Satz H beweist Z-T für alle periodischen `T` mit Quotientenrang 4 oder 5, ohne Lageannahme. Das ersetzt Nr. 58, die leer war.
- **Grenze:** Satz H trägt nur bei stark periodischen `T` (Kern der Dimension `q + 1 − r`). Im vollen Rang `r = q + 1` gibt er nur `δ ≳ √A`, und §3.1 zeigt, dass Hyperebenenzählung allein dort nicht reicht. Der Sprung zu Rang 6 und höher braucht eine neue Zutat. Das Schubfach liefert eine Kollision nur für Kodimension 1.
- **Pilot:** `q = 3` ist zu klein für eine Asymptotik. Die Hülle wirkt bei kleinem Defekt robust, ein Gegensignal gibt es nicht. Bei `q = 4` war die Suche auf `P ⊆ F₄`-Hülle eingeschränkt.
- **Minimalitätsprüfung (§0):** Satz H ist eine Untergrenze für `|W|`; nichtminimale Mengen sind größer und widerlegen nichts. Er benutzt zwar ein zweites Moment, aber nur als Hilfsmittel; der Eingang ist eine Aussage erster Ordnung (jede Hyperebene trägt `≥ A/q` Punkte).

## Offen / nächste Schritte

1. Gegenlese durch andere Modellfamilie (Fable): Nr. 62, 63, 64; Abgleich von Nr. 62 mit KORANG-S4 und Satz U.
2. Rang ≥ 6: Gibt es einen Ersatz für das Schubfach (mehrere Kollisionen je Form, Unterräume höherer Kodimension)? Erst Gegenmodell suchen (Hyperebenen §3.2), dann beweisen.
3. Eigene Nachprüfung des `F₄`-Zeugen `s = 24`.
4. Register: Nr. 58 streichen, Nr. 60–66 in `THEOREMS.md` (zusammen mit Nr. 23–59).

## HANDOVER

- Branch `claude/zt-moonshot`, Aufträge `AUFTRAG_CHATGPT_NR58.md`, `AUFTRAG_CHATGPT_ZT_STOERUNG.md`; drei Lieferungen und diese Abnahme.
- `verifiers/` unberührt. Kein Array, keine Meldung nach außen.

## Nachtrag 11.12. 14:30 (Fable-Gegenlese, Rang 6)

Lieferungen: [Fable-Gegenlese](claude/R3_TQ_GEGENLESE_H_FABLE.md) (`claude:msgbatch_01RyJVpaWV91XtLk78BLieE7`, ~1,08 $), [Rang 6](R3_TQ_RANG6_CHATGPT.md) (ChatGPT, Lesestand `73b40c6`). Gelesen: Fable vollständig; Rang 6 §0–5 und `verify.log`, nicht Code und Zeugenlisten.

| Nr. | Aussage | Urteil | Belegart |
|---|---|---|---|
| 61 | Satz H | Randfälle geprüft (Fable): keine Voraussetzung fehlt. Präzisierung: `ℓ` muss `F_q`-linear sein (Z/4-Hülle nicht erfasst); „mindestens `q+1` Spalten außerhalb `H`“ ist nötig (Gegenbeispiel mit `q` Spalten). **Priorität:** Der Schubfachschritt steht für Rang 4 schon im Bau Korang 4 §1.6 (7), auf Kegeln dort stärker. Neu sind Varianzidentität, Nicht-Kegel, Rang ≥ 5. | B (bleibt) |
| 62 | Lange Arrays, `W` in Hyperebene | richtig, mit Korang-4-Bau verträglich (Baer-Kegel: Belegungsschranke `A/q` dort scharf); schließt in der Hyperebenenklasse `δ₄ = o(q)` aus | C → **B** |
| 63 | H-R | richtig; „`Ω(q)` Schichten“ nur bei `u = O(A/q)`, allgemein `ℓu ≥ (1 − o(1))A`; (d) ab `q ≥ q₀(C, C₀)`. Erledigt von KV-L nur `C₁ < 1` oder `o(q)` Schichten. | C → **B** |
| 64 | Zufallsgrenze für Hyperebenenzählung | richtig ab `q ≥ 11`, nur `d = q`. Skizze Fable: greift bei festem Rang ab `r ≥ 8`; **Rang 6 und 7 entscheidet weder H noch das Zufallsmodell.** | C → **B** (Existenzaussage) |
| 67 | Rang 6 exakt reduziert auf Blockieren der Sekantenrichtungen in `AG(5, q)`; bei `q = 5` nur eine Lage von `C` | Rang 6 §1 | B |
| 68 | Echte lineare Zylinder `W = π^{-1}(W₀)` haben `δ ≥ c·q^{(9−k)/2}`, also nie `O(q²)` | Rang 6 §3, von Hand nachgerechnet (H auf `W₀`) | B |
| 69 | Kein Kern der Kodimension 2 enthält für jede Lage von `C` eine Sekante (Vereinigungsschranke `\|D\|/q² < 1`); daraus `ker f ∪ ker g` blockiert alles, also allgemein `s ≤ (1 − 1/q)·b` in jeder additiven Hülle | Rang 6 §4, von Hand nachgerechnet | B |
| 70 | Suchmessung Rang 5/6 (`q = 5, 7`), Heuristik 5–8 s | **ohne Aussagekraft:** bei `q = 7` liegen die Werte (2024–2058) praktisch auf der trivialen Zwei-Hyperebenen-Schranke `q⁴ − q³ = 2058`, bei `q = 5` (435) knapp darunter (500). Die Suche ist kaum über ihren Startwert hinausgekommen. | Messung (schwach) |

**Eigener Fehler:** Die Signalschwelle `δ/q² < 1/2` bei `q = 7` im Auftrag RANG6 war durch Satz H bereits ausgeschlossen (`H/q² > 0,93`). Vor dem Versand nicht nachgerechnet.

**Lesart:** Die Front liegt bei Rang 6 und 7: H liefert dort nur eine Konstante, die Zufallsgrenze greift noch nicht. Zylinder sind ausgeschlossen, die Kodimension-2-Verfeinerung von H ist ausgeschlossen. Offen ist, ob nichtzylindrische `W` mit `δ = O(q²)` existieren; die Messung sagt dazu nichts.

## Nachtrag 2, 11.12. 15:10 (Satz FT, Tomographie)

Lieferung: [Tomographie](R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md) (ChatGPT, eigener Moonshot von Justus, Lesestand `main @ 7d2c669`). Gegenlese Claude (andere Modellfamilie), jeder Schritt von Hand, kein eigener Code.

| Nr. | Aussage | Urteil | Belegart |
|---|---|---|---|
| 71 | **Satz FT:** `W ⊆ F_q^d` trifft jede Gerade mit Richtung in `D` (Sekantenrichtungen von `≥ q+1` verschiedenen Punkten): `A ≤ qδ + √q·δ^{3/2}`, schärfer FT+ und FT-k | Nachgerechnet: (1) `0 ≤ E_v ≤ q−1`, `ΣE_v = δ`; (2) für `f ∈ v^⊥` ist `F̂(f)` die Transformierte von `E_v`, also `\|F̂\| ≤ δ`, Parseval auf `H/v` gibt `A·ΣE_v²`; `m(f) ≥ 1` per Schubfach, daher `X ≤ δ²` überall; `E m = k/q`, `Var m = k(q−1)/q²` (paarweise Unabhängigkeit, weil `D` dedupliziert ist); `E X = S` (Parseval, nachgerechnet); `E(mX) = (1/q)Σ_vΣ_ℓ E_v² ≤ k(q−1)δ/q`; Kovarianzschluss, `k` kürzt sich über (7) heraus. Keine Lücke gefunden. | **B** |
| 71a | Fester Rang `r ≥ 5`: `δ ≥ (1−o(1))q^{(2r−5)/3}`, `s/(b/q²) ≥ (1−o(1))q^{(7−r)/3}`: **Z-T für periodische `T` in Rang 5 und 6**; Rang 7 nur Konstante; Rang 4 bleibt H besser | Asymptotik nachgerechnet | B |
| 71b | `F₄`-Hülle (`Λ = id`, Rang 5): `s_min ≥ 10` (FT+, `δ = 9` verletzt, `δ = 10` erfüllt, nachgerechnet); `F₅`-Hülle (Rang 6 = voll): `s_min ≥ 40` | exakt; mit Nr. 66: **`10 ≤ s_min(F₄) ≤ 24`** | B |
| 71c | Lange Arrays, `W` in Hyperebene: Rang 6 ebenfalls ausgeschlossen | wie Nr. 62 | B |
| 72 | Rang 7: hinreichend wäre, dass für jedes feste `h` die Frequenzen mit `m(f) < h` nur `o(q^{d−1})` ausmachen, uniform in `C` | nur Anschlussziel, Gegenkandidaten (viele parallele Sekanten) zuerst | offen |

**Lesart:** FT ist ein anderer Hebel als H: Es benutzt die tatsächlichen Geradenüberschüsse (Obergrenze `q − 1`), nicht nur Hyperebenenbelegungen, und die exakt berechenbare Varianz der Sekantenmultiplizität. Die Front verschiebt sich auf Rang 7. Im vollen Rang (`d = q`) gibt FT nur `δ ≳ b^{2/3}q^{−1/3}`, also kein allgemeines Z-T. Priorität (Fourier-Methoden für Richtungs-Blockiermengen) nicht geprüft; vor einer Veröffentlichung Literaturprüfung.

## Nachtrag 3, 11.12. 15:40 (Rang 7 viertes Moment, FT-R)

Lieferungen: [Rang 7 Moment](R3_TQ_RANG7_MOMENT_CHATGPT.md) (ChatGPT, Lesestand `edafdb3`), [FT-R](claude/R3_TQ_FT_STOERUNG_FABLE.md) (Fable `claude:msgbatch_01CeVkCiF3J8aVUioagQ4YTn`, ~1,63 $). Gelesen: ChatGPT §0–4 und `check.log`; Fable Kopf und Ergebnistabelle.

| Nr. | Aussage | Urteil | Belegart |
|---|---|---|---|
| 72 | Hinreichende Bedingung Rang 7: `P(m < h) = o(1/q)` uniform | **in dieser Allgemeinheit falsch** (Nr. 73); die Implikation selbst bleibt richtig | widerlegt |
| 73 | **Gegenfamilie „zwei windschiefe Geraden“**, `q = 2^e ≥ 8`: `C = {t e₁ : t ∈ S′} ∪ {e₃ + t e₂ : t ∈ S} ∪ {e₄, e₅, e₆}` mit `S` additive `F₂`-Hyperebene: `k = q²/4 + 2q − 1`, `q·P(m < 4) ≥ (q−1)²(q−2)/(2q³) → 1/2`; viertes zentrales Moment `Ω(q⁵)` | von Hand nachgerechnet: Richtungszahl; auf dem Ereignis `a = b ≠ 0`, `c ∉ aS`, `u, v, w` verschieden ist `f` auf den `q−2` Kernpunkten injektiv (Nebenklassen `aS`, `c + aS` disjunkt), also höchstens drei kollidierende Paare; Zählung `(q−1)²(q−2)/(2q⁴)`. Exakte Enumeration `q = 8` zweifach (ChatGPT). | B |
| 74 | Exakte Formel für das vierte zentrale Moment von `m` aus den Rangzählungen der Tripel und Quadrupel von `D` | gegen 22 vollständige Histogramme exakt geprüft (ChatGPT); nicht von Hand | Code |
| 75 | **FT-R** (Fable): robuste Form von FT mit Ausreißern `O = W ∖ H`; für `u = 0` genau FT+. Im Fenster, Rang 5/6, `u ≤ CA/q`: additive Energie `Λ(O) ≥ (1−o(1))A²/(C₀+C)`; Rang 6 zusätzlich `u ≥ (1−o(1))C₀^{−1/3}q^{8/3}`. Kein Gegenmodell; strukturierte Ausreißer (affiner Unterraum der Dimension `r−3`) nicht ausgeschlossen. | Beweisvorschlag, Gegenlese durch ChatGPT offen | C |

**Lesart:**
- Der Zählweg zu Rang 7 ist zu: Für die Gegenlage sind Frequenzen mit kleinem `m` genau so häufig, wie Tschebyschow erlaubt. Offen bleibt eine gewichtete Fassung (Fourierenergie auf den seltenen Frequenzen statt ihrer Anzahl), und ob es zu dieser Lage überhaupt ein `W` mit kleinem Überschuss gibt. Die Lage `C` aus Nr. 73 ist damit der natürliche Kandidat für eine Gegenmodellsuche zu Z-T in Rang 7.
- FT-R sagt, falls richtig: Im Fenster müssen Ausreißer außerhalb der Hülle zahlreich **und** additiv stark strukturiert sein. Das ist eine Strukturaussage in Richtung KV-L, kein Ausschluss.

## Nachtrag 4, 11.12. 16:05 (Gegenlese FT-R, Rang 7 gewichtet)

Lieferungen: [Gegenlese FT-R](R3_TQ_GEGENLESE_FTR_CHATGPT.md) (ChatGPT, Lesestand `96b66ea`), [Rang 7 gewichtet](claude/R3_TQ_RANG7_GEWICHTET_FABLE.md) (Fable `claude:msgbatch_01QxrLMx1NdXT3dMvkEkwNXK`, ~2,19 $). Gelesen: ChatGPT vollständig ohne Anhang-Code; Fable Kopf und Ergebnistabelle.

| Nr. | Aussage | Urteil | Belegart |
|---|---|---|---|
| 75 | FT-R | **richtig** (ChatGPT, unabhängige Herleitung und exakter Code). Präzisierungen: Fehlerterm `O(1/q + ρ^{1/4})` statt `O(ρ^{1/4})`; Rang-6-Vorfaktor `C₀^{−1/3}` braucht die Fallunterscheidung `u ≥ q^{17/6}` bzw. `u < q^{17/6}`; (b) nur im Ast `S₀ ≥ τ`. Beleggrenze: Keiner der sechs geometrischen Testfälle liegt im aktiven Ast; dort trägt die Handrechnung. | C → **B** |
| 76 | Die Lage aus Nr. 73 ist **kein Gegenmodell**: seltene Frequenzen annullieren nur die `3q−3` Richtungen durch `e₄, e₅, e₆`, daraus `δ > q⁴/4` | Fable, Handrechnung, nicht gegengelesen | C |
| 77 | **Scheibenlemma** (Richtungen in einem `u`-dimensionalen Unterraum kosten zusammen höchstens `q^{(u−1)/2} + 1` effektive Richtungen) und **Satz G** (gewichtete Aufspaltung, `h` darf mit `q` wachsen) | Fable, nicht gegengelesen | C |
| 78 | In **jeder** `F_q`-linearen Hülle, jedem Rang (auch voll): `δ ≥ A/k ≥ 2A/(q(q+1))`, also `s ≥ 2b/(q² + q)` | von Hand nachgerechnet: FT (7) mit `S ≥ (1−1/q)A` und `k ≤ q(q+1)/2` | B |
| 78a | `F₅`-Hülle: `s_min ≥ 44` (vorher 40) | nachgerechnet: `k = 15`, `S = 500 + 0,6δ ≤ 12δ` ⇒ `δ ≥ 43,86` | B |
| 79 | Rang 7 allgemein: `E[X·1_{m<h}] = o(A)` nicht entschieden. Notwendig für ein `W` im Fenster: Frequenzen mit `m < 2C₀` annullieren zusammen mehr als `(3/4 − 1/q)q²/C₀` verschiedene Richtungen | Fable, offene Stelle benannt | offen |

**Lesart:**
- FT-R ist abgenommen: Im Fenster (Rang 5/6) müssen Ausreißer außerhalb der linearen Hülle zahlreich und additiv stark strukturiert sein.
- Rang 7: Die Gegenlage des Zählwegs ist selbst weit vom Fenster entfernt. Die Werkzeuge aus Nr. 77 machen Rang 7 zu einer Frage über die Lage der „seltenen“ Richtungen (Nr. 79). Gegenlese von Nr. 76/77 durch ChatGPT steht aus.
- Nr. 78 ist die erste Z-T-artige Schranke für **alle** additiven Hüllen, aber nur mit Konstante 2, nicht `ω`.

## Nachtrag 5, 11.12. 17:55 (Gegenlese Rang 7 gewichtet)

Lieferung: [Gegenlese](R3_TQ_GEGENLESE_RANG7G_CHATGPT.md) (ChatGPT, Lesestand `def31a6`). Gelesen vollständig ohne Anhang-Code.

| Nr. | Urteil | Belegart |
|---|---|---|
| 76 | richtig in der Schranke `δ ≥ (q−1)q⁵/(4q²−7q+5) > q⁴/4`. **Präzisierung:** Nicht alle seltenen Frequenzen annullieren nur die `3q−3` Außenrichtungen (Gegenbeispiel `q = 8`, `f = (0,1,1,2,4,6)`, `m = 1`, annulliert nur `e₁`). Richtig: Die Frequenzen in `G` (keine Kernrichtung annulliert) annullieren ausschließlich die `3q−3` Außenrichtungen; die Energiebilanz behandelt `G` und `G^c` getrennt. | C → **B** |
| 77 | Lemma S (mit Wegfall von „+1“ ab `u = 3`) und Satz G richtig. Satz G gilt für jedes `h`; eine günstige Überdeckung bei wachsendem `h` muss eigens gezeigt werden. | C → **B** |
| 77a | `F₂`-verdrehte Lage (`q = 2^e ≥ 8`): Zählweg scheitert ebenfalls (`q·P(m < 2) ≥ (q−1)/(8q)`), trotzdem `δ ≥ (q−1)q⁴/(2q+2√q+8)` | **B** |
| 79 | Notwendige Bedingung richtig: im Fenster `\|D_h\| > (3/4 − 1/q)q²/C₀` für `h = 2C₀`, und `P(m < h) > (3/4 − 1/q)/(C₀²q)`. Rang 7 allgemein offen. | **B** (notwendige Bedingung) |
| – | Momentkurve | Skizze, C |

**Stand Z-T am Abend des 11.12.:** periodisch Rang 4–6 bewiesen (H, FT), robust in Rang 5/6 (FT-R), jede lineare Hülle `s ≥ 2b/(q²+q)` (Nr. 78). Rang 7: Werkzeuge (Lemma S, Satz G) und eine notwendige Bedingung abgenommen; zwei Prüflagen (Nr. 73, `F₂`-verdreht) liegen weit außerhalb des Fensters. Offen ist die gewichtete Überdeckung für beliebige Lagen.

## Nachtrag 6, 11.12. 19:40 (Literatur- und Prioritätsprüfung)

Lieferung: [Literatur Z-T](R3_TQ_LITERATUR_ZT_CHATGPT.md) (ChatGPT Deep Research, mit Exportkorrektur). Gelesen vollständig.

| Kürzel | Befund | Folge fürs Manuskript |
|---|---|---|
| R3 (Nr. 60) | geometrischer Kern klassisch: Brouwer–Schrijver 1978 (Original geöffnet), Jamison 1977 (nur Verlagseintrag) | Brouwer–Schrijver zitieren; nur die Reduktion auf `AG(2, q)` ist Projektschritt |
| H (Nr. 61) | Bausteine bekannt (Bruen, Ball: `t`-fache Blockiermengen; Vinh: spektrale Inzidenz), identische oder implizierende Aussage nicht gefunden | Vorliteratur nennen, nur die Kombination behaupten; Priorität Bau Korang 4 §1.6 intern |
| FT (Nr. 71) | Umfeld bekannt (Carbery–Stones–Wright, Koh–Kwak: X-ray/Radon über endlichen Körpern; Ellenberg–Oberlin–Tao: Kakeya, aber mit „enthält eine Gerade“ statt „trifft jede Gerade“), Aussage nicht gefunden | nicht als „erste Fourier-Methode für Blockiermengen“ darstellen |
| S/G (Nr. 77) | Umfeld bekannt, Aussage nicht gefunden; „Subspace coverings with multiplicities“ (Bishnoi–Boyadzhiyska–Das–Mészáros) ist ein anderes Problem | wie FT |
| Z | Stabilitätsaussage mit Skala `ω(b/q²)` nicht gefunden; nearly perfect covering codes (Boruchovsky–Etzion–Roth 2025, binär) nur verwandt | als offene Frage motivieren |

**Exportkorrektur übernommen:** Der Bericht verwechselte in Abschnitt Z die Hülle `L` (Größe `q^q`, Mindestabstand 2) mit einer Teilmenge `T` der Größe `b`. Richtig: Ein `T ⊆ L` der Größe `b`, das jede 2-Fläche trifft, wäre ein perfekter Radius-1-Code; das ist in `L` unmöglich, weil Punkte von `L ∖ T` zu `T` Abstand ≥ 2 haben. Also `s > 0` für jede lateinische Hülle, auch nichtlineare (elementar, B); asymptotisch nichts.

**Beleggrenzen:** knapp 20 Volltexte, keine Neuheitsbehauptung („in den geprüften Quellen nicht gefunden“). Zwei Autorenangaben im Bericht waren falsch und sind im Export korrigiert; Jamison nicht im Volltext; Quelle [15] (Math. Z. 2026) und die Übersicht 2024 bibliographisch unvollständig. Vor einem Manuskript alle Zitate mit einer Zitatprüfung nachziehen.

## Nachtrag 7, 11.12. 21:20 (Rang 7 Dichotomie, Fable)

Lieferung: [Rang 7 Dichotomie](claude/R3_TQ_RANG7_DICHOTOMIE_FABLE.md) (Fable, Erstlauf `claude:msgbatch_01NJeyYyCUuBcot29qjS16Cn` ohne Text bei Tokengrenze, ~2,83 $; Fortsetzung `claude:msgbatch_013J8MPLyR4QZchHcCj7Kpny`, ~0,97 $). Gelesen: Kopf und Ergebnistabelle.

| Nr. | Aussage | Belegart |
|---|---|---|
| 80 | Dichotomie als Beweisschema bricht: Unterraummaße `K_u` trennen die Fälle nicht (`F₂`-verdreht: `K_u < 4q`, trotzdem schwerer Tail); ab dem sechsten Moment trägt allein die Nullform zu viel | C |
| 81 | **Satz M** (Fall II): `t₂ + u₂ = o(q⁵)` und `u₃′ = o(q⁶)` ⇒ kein `W` im Fenster; bereinigte Formel für das vierte Moment mit positiven Koeffizienten ab `q ≥ 4` | C |
| 82 | **Satz R** (Fall I): schwere Richtungen sind immer billig; es bleibt die Energie auf fast injektiven Formen `J_N`. Billige Klassen: fast alle Punkte in einem affinen Vierraum, auf `o(√q)` Geraden, oder mit „festem Kern“ ⇒ Z-T | C |
| 83 | Notwendige Bedingung, schärfer als Nr. 79: mindestens `q²/(4C₀)` Richtungen mit je `≥ q³/(2C₀²)` fast injektiven Formen in `v^⊥` | C |
| 84 | Neue Gegenfamilie zum Zählweg über Primkörpern: verdrehte Kubik (`space3`), `q ≡ 2 mod 3`, `q·P(m < 4) → 1`; kein Gegenmodell zu Z-T (`δ > q⁴/4`). Plausibel gegen das `q = 11`-Histogramm aus Rang 7 Moment (`q·P(m<4) = 204720/161051 ≈ 1,27`) | C |
| 85 | Offene Stelle Rang 7: können die Kollisionen fast injektiver Formen über `Θ(q²)` Richtungen wandern? Ansatz: Potenzsummen-Relation | offen |

**Lesart:** Rang 7 ist nicht geschlossen, aber eingegrenzt: Alles läuft auf fast injektive Formen und die Frage hinaus, ob ihre Kollisionen über viele Richtungen streuen können. Gegenlese der Nr. 80–84 durch ChatGPT steht aus.

## Nachtrag 8, 11.12. 22:30 (Gegenlese Rang 7 Dichotomie)

Lieferung: [Gegenlese](R3_TQ_GEGENLESE_DICHOTOMIE_CHATGPT.md) (ChatGPT, Lesestand `15b2772`). Gelesen vollständig.

| Nr. | Urteil | Belegart |
|---|---|---|
| 80 | richtig für die konkrete Momentobstruktion (Nullform, Beispielrechnungen); K₅-Aussage nur im Fenster (`k = Θ(q²)`). **Nicht gezeigt:** dass keine Unterraumstatistik eine Dichotomie leisten kann | C → **B** (eingeschränkt) |
| 81 | bereinigte Momentformel exakt an 22/22 Histogrammen; Satz M richtig. Reparatur: `M4 ≥ q^{−u}[(K_u − μ)_+]⁴` (positive Teilklammer) | C → **B** |
| 82 | Satz R und die drei billigen Klassen richtig; bei „festem Kern“ Schwellen und großes `q` explizit, nicht für jedes kleine `q` (`q = 7, 11` space3: interne Richtungen schon in `J₂` bzw. `J₄` getroffen) | C → **B** |
| 83 | richtig, alle Konstanten tragen | C → **B** |
| 84 | richtig; Grenzwert `q·P(m<4) → 1` durch ergänzte obere Schranke `≤ 1 − 1/q²` (ungerade Primkörper `q ≡ 2 mod 3`) belegt; `q = 11` exakt reproduziert | C → **B** |
| 85 | offen. Messung (25 Lagen, `q = 7–13`, `N = 2, 4, 8`): `J₂` trifft je nach Lage alle bis eine Richtung (Momentkurve `q = 13`: 1 von 91); ab `J₄` fast immer volle Unterstützung. Bei kleinem `q` liegt `N` aber nahe am Mittel `μ ≈ q/2`, also keine Aussage über die Asymptotik; Energie nicht messbar ohne `W` | Messung |

**Stand Rang 7:** Werkzeuge (Lemma S, Satz G, Satz M, Satz R), billige Klassen und notwendige Bedingungen sind abgenommen. Offen bleibt allein Nr. 85: ob bei wachsendem `q` die Kollisionen fast injektiver Formen über `Θ(q²)` Richtungen streuen können.

## Nachtrag 9, 11.12. 23:30 (Rang 7 wandernde Kollisionen, Fable)

Lieferung: [Rang 7 Kollisionen](claude/R3_TQ_RANG7_KOLLISIONEN_FABLE.md) (Fable, Erstlauf `claude:msgbatch_01TidaPqGr8NrqZM9VY6vNAD` ohne Text bei Tokengrenze, ~2,94 $; Fortsetzung `claude:msgbatch_01D3EMATDBh72TJV1prqVjWh`, ~1,12 $). Auftrag bewusst offen gestellt. Gelesen: Kopf und Ergebnistabelle.

| Nr. | Aussage | Belegart |
|---|---|---|
| 86 | Schattenungleichung `Σ_{f∈U^⊥} X ≥ q^{−(u−1)} Σ_{f∈v^⊥} X` für jeden Unterraum `U ∋ v`, jeder Rang | C |
| 87 | Satz O: im Fenster muss Energie auf Formen mit überdurchschnittlich vielen annullierten Richtungen liegen (`q ≥ 8C₀²`) | C |
| 88 | Satz A: mindestens `q²/(8C₀)` Richtungen tragen Mengen `Λ_v` fast injektiver Formen der Größe `Θ(q³)` mit fast maximaler additiver Energie (`≥ q⁹/(256C₀⁷)`); höchstens `32C₀³q^{3/2}` solche Richtungen in einem Vierraum | C |
| 89 | σ-Regel für Formen mit genau einer Kollision, Lemma J2, Satz Q (`q` ungerade, Rangbedingung ⇒ `δ ≥ (4−o(1))q³`, nur Konstante) | C |
| 90 | Hankel-Ansatz (Potenzsummen) in der vorgeschlagenen Form falsch (Momentkurve) | C |
| 91 | Modellsatz: Überschuss je Richtung exakt auf einem affinen Dreiraum ist unmöglich | C (Modell), Übertragung Skizze |
| 85 | offen; enger gefasst: fehlt der robuste Schritt „hohe additive Energie ⇒ Dreiraum-Struktur“ in allen Charakteristiken | offen |

**Lesart:** Rang 7 ist nicht geschlossen, aber auf ein Problem der additiven Kombinatorik zurückgeführt: Mengen fast maximaler additiver Energie müssen strukturiert sein (Balog–Szemerédi–Gowers, Freiman-Typ-Sätze). Ob die bekannten inversen Sätze (mit Verlusten, die nur von `C₀` abhängen) die Struktur liefern, die der Modellsatz braucht, ist die nächste Frage. Gegenlese der Nr. 86–91 durch ChatGPT steht aus.

## Nachtrag 10, 12.12. 08:40 (Gegenlese Rang 7 Kollisionen)

Lieferung: [Gegenlese](R3_TQ_GEGENLESE_KOLLISIONEN_CHATGPT.md) (ChatGPT, Lesestand `04813c5`). Gelesen vollständig.

| Nr. | Urteil | Belegart |
|---|---|---|
| 86 | Schattenungleichung richtig (Parseval auf `H/U`, Kreuzterme nichtnegativ) | C → **B** |
| 87 | Satz O richtig mit Schwelle `q ≥ 8C₀²` und Konstante; „logisch unabhängig“ nicht bewiesen, richtig ist „zusätzliche notwendige Bedingung“ | C → **B** |
| 88 | Satz A richtig mit allen Konstanten; „fast maximal“ heißt konstanter Anteil `c(C₀)` von `\|Λ\|³`, nicht `1 − o(1)`; Vierraumschranke richtig | C → **B** |
| 89 | σ-Regel, Lemma J2, Satz Q richtig; Satz Q braucht `q ≥ 5` und Ausnahmerichtungen `ξ = o(q²)` für die Kurzfassung `δ ≥ (4−o(1))q³`; σ-Regel an allen fünf Momentlagen exakt bestätigt | C → **B** |
| 90 | Widerlegung des konkreten Hankel-Nichtverschwindens richtig; keine allgemeine Aussage gegen Potenzsummenmethoden | C → **B** |
| 91 | richtig **nur im exakten Modell** M1–M3 (gesättigte Defekte `q−1` auf genau einem affinen Dreiraum je Richtung) | **B** (Modell) |

**Was für die Übertragung fehlt (ChatGPT §6.4):** Satz A liefert additive Struktur der **Frequenzen** im Dualraum; der Modellsatz braucht Struktur der **Liniendefekte** im Urraum (gesättigt bei `q−1`, auf einem Dreiraum). Dazwischen liegen: eine robuste Fassung von M1, der Weg vom Fourierträger zu den Defekten, mehrere Flachstücke je Richtung, und in Erweiterungskörpern der Unterschied zwischen `F_p`-additiver und `F_q`-linearer Struktur. Der Engpass ist also breiter als „BSG + Freiman“.

## Nachtrag 11, 12.12. 09:35 (Rang 7 Struktur, Fable: Beweisvorschlag Z7)

Lieferung: [Rang 7 Struktur](claude/R3_TQ_RANG7_STRUKTUR_FABLE.md) (Fable `claude:msgbatch_01TojiNihVZKVWHKTEZWJ7o1`, ~2,52 $, ohne Fortsetzung). Auftrag offen gestellt. Gelesen: Kopf und Ergebnistabelle.

| Nr. | Aussage | Belegart |
|---|---|---|
| 92 | Lemma KL: `Σ_{t≠0} X(tf) = q·Σ_a h_a² − δ²`, `h_a = \|W ∩ f^{-1}(a)\| − q⁴ ≥ 0` (Hyperebenenüberschüsse) | C; von Claude nachgerechnet (Parseval auf `F_q`, `h_a ≥ 0` wie in Satz H) |
| 93 | Satz F (robustes M1/M3): jede gute Richtung hat einen affinen Dreiraum `B_v ∋ v` mit `\|W ∩ B_v\| ≥ q² + βq³` und vielen gesättigten `J_N`-Klassen | C |
| 94 | Lemma AX: Energie je projektivem Punkt begrenzt; höchstens `C_A q^{3/2}` gute `v` mit `a ∈ U_v` (`q ≥ 121C₀³`) | C |
| 95 | Satz KR: einseitige Kreuzung, robust, mehrere Flachstücke je Richtung erlaubt | C |
| 96 | **Satz Z7: Z-T für periodische `T` vom Quotientenrang 7** (`F_q`-lineare Hülle, `q ≥ q₀(C₀)`) | C, **Gegenlese vordringlich** |
| 97 | Brücke „additive Energie ⇒ Dreiraum“ über inverse Sätze in der gestellten Form falsch (Bohr-Kasten, `F_p`-Unterraum) | C |
| 98 | quantitativ `δ ≥ q^{3+ε₀}` | Skizze |

**Lesart:** Fable umgeht die inversen Sätze: `J_N` ist unter `F_q^*` abgeschlossen, zusammen mit `|J_N ∩ v^⊥| = O(q³)` erzwingt das gesättigte Skalarklassen und damit schwere Hyperebenen im Urraum; der `F_p`/`F_q`-Unterschied entfällt. Falls die Gegenlese hält, ist Z-T für periodische `T` bis Rang 7 bewiesen. Fable hatte den Originaltext von Satz R nicht vorliegen (nur die Gegenlese-Angaben); die Eingänge E1–E4 sind gegen die abgenommenen Fassungen zu prüfen.

## Nachtrag 12, 12.12. 09:45 (Gegenlese Satz Z7)

Lieferung: [Gegenlese Z7](R3_TQ_GEGENLESE_Z7_CHATGPT.md) (ChatGPT, Lesestand `c41f08c`, Handrechnung ohne Code). Gelesen vollständig.

| Nr. | Urteil | Belegart |
|---|---|---|
| E1–E4 | stimmen mit den abgenommenen Fassungen überein; `J_N` skalarabgeschlossen, `0 ∉ J_N` | B |
| 92–94 | richtig mit allen Konstanten (Schwellen in Satz F und E3 präzisiert) | C → **B** |
| 95 | Schubfachschluss in Schritt 4 trägt die Konstante nicht (ein `F_v` kann mehrere schwere Ebenen enthalten); **lokale Reparatur:** `c_K = β⁴/(16C₀⁴)` | C → **B** nach Korrektur |
| 96 | **Satz Z7 richtig** nach der Korrektur; alle Schwellen nur von `C₀` abhängig | C → **B** |
| 97 | Gegenmodelle tragen als abstrakte Defektfunktionen; Skalarabschluss des `F_p`-Modells `Θ(q^{7/2})` statt `Θ(q⁴)` | C → **B** (korrigiert) |
| 98 | Exponent `q^{3+ε₀}` nicht abgenommen | Skizze |

**Stand:** Z-T ist für periodische `T` in `F_q`-linearer Hülle bis Quotientenrang 7 bewiesen (Satz H, FT, Z7), qualitativ (`q ≥ q₀(C₀)`). Nicht erfasst: Rang ≥ 8, voller Rang, nichtlineare Hüllen, KV-L.

## Nachtrag 13, 13.12. 22:55 (Z-T rangunabhängig, Fable)

Lieferung: [Z-T rangunabhängig](claude/R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md) (Fable, Erstlauf `claude:msgbatch_015vohRTJiiMKegr4khD6X4X` ohne Text, ~2,78 $; Fortsetzung `claude:msgbatch_017NrS2wZm9h728rXbsi9Hpt`, ~1,09 $). Ziel nicht erreicht, kein Gegenmodell. Gelesen vollständig.

| Nr. | Aussage | Belegart |
|---|---|---|
| 99 | Voller Rang ist eine einzige Lage `A_q` (`D = {e_i − e_j}`, `m(f)` = Kollisionen auf den Koordinaten); ein Beweis für `A_q` wäre Z-T für jede `F_q`-lineare Hülle | C (Umformulierung) |
| 100 | Z7 und seine Eingänge benutzen von `1_W` nur `0 ≤ E_v ≤ q−1`, Masse `δ`, `‖F‖² ≥ (1−1/q)A` (Pseudolösungen) | C |
| 101 | Satz T (jeder Rang): im Fenster Mindestmasse `m²X` auf Formen mit `m ≥ (1+1/(4C₀))θ`; Folgerung: weniger als `q²/(9C₀³) − 1` solche Formen `≠ 0` ⇒ Fenster leer. Greift nicht für strukturierte Lagen, auch nicht für `A_q` | C |
| 102 | Korrektur zu Fables §8 (Nr. 96-Lieferung): Sättigung im hohen Rang ist mit `J_N` verträglich (Flächenmodell in `A_q`); das Modell scheitert erst an der Kreuzung | C (Modell) |
| 103 | Zwei Bruchstellen ab Rang 8: (Sat) nicht erzwungen; E4 (Lemma S wertlos für Kodimension 2 ab `d ≥ 7`) | Skizze |

**Nächste Schritte laut Fable:** (1) Pseudolösungen im Fenster für kleine `q` per SDP mit `S_{q+1}`-Symmetrie in `A_q` entscheiden (reicht der Fourier-Weg prinzipiell?); (2) ungesättigter Fall direkt in `A_q` (Permanenten-Kern, nur überschlagen); (3) Ersatz für E4; (4) Gegenlese §3, §4.

## Nachtrag 14, 13.12. 23:30 (Gegenlese #379, Codex-Lochschnitt)

Lieferung: [Lochschnitt](R3_TQ_LOCHSCHNITT_CODEX.md) (PR #379, Branch `codex/tq-lochschnitt`). Gegenlese durch mich (Kreuzmodell: Codex/GPT, gelesen von Claude), §§1–7 vollständig, alle Abschätzungen von Hand nachgerechnet.

| Nr. | Aussage | Ergebnis | Belegart |
|---|---|---|---|
| 104 | Notwendige Bedingung (1): aus einem CA mit Überschuss `d ≤ CB/q²` gibt es `h` Schichten mit `|Y_I| ≥ hB/4`, `|U_I \ A_J| ≤ 8CB/h`, `|A_J \ U_I| ≤ 3Cb` und `min L_I ≤ (1+8C)qB`; dazu die unabhängige Menge `X` mit disjunkten behaltenen Geraden | korrekt. Geprüft: Kern `|P| ≥ B−(2q+1)d`, `X ⊂ U_I`, Zuweisung über Schubfach (`k = q+1` Treffer, `q` Farben), (3) in beiden Fällen, `ΣM ≤ q·C(k,2)·d` über `min(u,q)²−u ≤ q(u−1)`, Streichzählung `2(k−1)Σs_c`, Disjunktheit über Abstand genau 2 | **B** |
| 105 | Folgerung: (4) für jedes feste `C` ⇒ Lemma Z | korrekt (trivial aus Nr. 104) | **B** |
| 106 | §6 Gegenprobe: zwei Familien isometrischer Schichten (Sternersetzung im perfekten Code `K`) mit `|U_I| = q−h` bzw. `0` | korrekt, `q = 5` im Skript bestätigt | **B** |
| 107 | Zwischenlemma (4) | offen | — |

**Anmerkungen.** (a) Die Konstanten sind großzügig, z. B. ist der Verlust in §4 höchstens `B + 5CqB`. (b) Im Extremfall verlangt (4) im Kern: `m` Farbklassen in `U_I`, deren Kugeln an fast jedem `y ∈ Y_I` alle Farben zeigen, also fast perfekte Codes (Mindestabstand 3, Größe `≈ b`) im Lochschnitt von `h` kurzen Arrays. Das ist dieselbe Starrheit wie beim perfekten Code `K`: Eine exakte Schicht hat überhaupt keine Löcher (`B_1(K) = W`). (c) (4) ist eine **Lockerung**: Klassengrößen und Flächenabdeckung der Farben aus `J` fallen weg. Hauptrisiko des Wegs ist, dass (4) für künstliche Familien falsch ist. Ein Gegenbeispiel kenne ich nicht. (d) §6 zeigt, dass Momente einzelner Schichten (4) nicht entscheiden. Das passt zu Fables Befund (Nr. 100), dass zweite Momente allein nicht reichen dürften.

**Empfehlung:** #379 mergen.

## Nachtrag 15, 13.12. 23:15 (Gegenlese Z-T robust, ChatGPT)

Lieferung: [Gegenlese Z-T robust](R3_TQ_GEGENLESE_ROBUST_CHATGPT.md) zu [Z-T robust](claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md) (#378). Prüfcode aus Anhang A von mir neu ausgeführt, die Rohausgabe ist identisch mit Anhang B. Den FL-Gegenfall habe ich nachvollzogen: `W = V`, `q = 3`, `C₀ = 72`, also weit außerhalb jedes echten Fensters. Er trifft nur das unqualifiziert quadrierte endliche Korollar.

| Aussage (Z-T robust) | Belegart |
|---|---|
| Lemma T, Satz P mit Klassenform, Lemma A/B, `m`-Identität | **B** |
| Satz R (Definitionsbereich der Vorabschätzung `δ ≤ (q−2)A` ausdrücklich, für R automatisch); R5 | **B** |
| KV-L periodisch-linear mit linearer lateinischer Hülle, Rang ≤ 6, `C₁ < 2` (bzw. `C₀ < 2/7`); Prüffamilie (gesamte Ausreißermenge im Flat) | **B** |
| Rang 7, kleine Konstanten, `C₀ ≤ 0,131525` bei `C = 7C₀` (alle sechs Schwellen exakt bestätigt) | **B** |
| Schichtform | **B** |
| FL Hauptungleichung, mit Fallunterscheidung `N₀ ≤ qε` / `e < q` (Gegenlese §5.2) | **B** in reparierter Fassung |
| FL endliche Fensterform und Bogen-Ausschluss: nur mit Positivteil, `(q−1−D₀)_+² > 2qD₀`, obere Wurzel; Qvist bestätigt | **B** in reparierter Fassung; die unqualifizierte Fassung ist falsch |
| Lemma U; Bedingung 2 nur im **Unabhängigkeitsteil** automatisch; Bedingung 4 folgt nur bis auf Konstanten | **B** mit dieser Reichweite |
| §3 (zwei Flats, Nicht-Bogen, robustes Z7) | Skizze, offen |

**Folge:** Damit ist B: In der periodisch-linearen Klasse ist KV-L für `C₁ < 2` in Rang ≤ 6 ausgeschlossen. Die Schranke `C₁ = 2` ist nur die Grenze der Abschätzung `N ≥ 1`, keine bewiesene Scharfheit. Nächster Rechentest wäre die exakte Zwei-Flat-Rechnung (Rang 5, `q = 5, 7`), Entscheidungsfrage (c) im Bericht von #378.

## Nachtrag 16, 13.12. 23:20 (Gegenlese Satz T und Flächenmodell, ChatGPT)

Lieferung: [Gegenlese Satz T](R3_TQ_GEGENLESE_SATZ_T_CHATGPT.md). Prüfcode von mir neu ausgeführt, die Rohausgabe ist identisch. Das Zusatzlemma (höchstens eine Fläche je Koordinatenpaar) habe ich nachvollzogen: `E_v(Φ′/v) = |W∩Φ′| − |Φ′|/q` hängt nicht von der Richtung ab.

| Nr. | Aussage | Belegart |
|---|---|---|
| 101 | Satz T, Schritte 1–4, in jedem Rang; Fensterfolgen (`κ ≤ C₀`, `θ ≥ 8κ` für `q ≥ 8C₀²`, Tail `≥ q^{6−d}/(16C₀³)`, weniger als `q²/(9C₀³) − 1` schwere Nichtnullformen ⇒ Fenster leer); gilt auch für Pseudolösungen | **B** (C → B, Konstanten unverändert) |
| 102 | Lokales Flächenmodell im vollen Rang: `≤ 6` Kollisionen, genau `q²(q−1)` Formen in `J_7` (`q ≥ 7`, gemessen `q = 7, 11`); lokale Sättigung mit `J_7` verträglich | **B (Modell)** + Messung |
| 102a | Kreuzung im exakten Modell (alle `D` modelliert) führt zum Widerspruch, nach drei Ergänzungen: Zählung der Hyperflächen in Schritt 1, Zusatzlemma zur Eindeutigkeit der Koordinatenpaare, Auswahl `w`-paralleler Flächen vor dem Quotienten | **B (Modell)** in ergänzter Fassung |
| — | Übertragung auf beliebiges `W` oder Pseudolösungen, Z-T ab Rang 8 | offen |

**Wichtig für den Pseudolösungs-Auftrag:** Satz T benutzt keine Zweiwertigkeit, die Kreuzung dagegen schon (`B_v ⊂ W`). Gibt es Pseudolösungen im Fenster, fällt genau die Kreuzung als Werkzeug weg.

## Nachtrag 17, 13.12. 23:25 (zweiter unabhängiger Lauf der Gegenlese Z-T robust)

[Zweiter Lauf](R3_TQ_GEGENLESE_ROBUST_CHATGPT_2.md): Derselbe Auftrag wurde versehentlich zweimal abgeschickt. Gelesen wurde `main` bei `c73a851`. Eigener Code, von mir neu ausgeführt, die Rohausgabe ist identisch. Die Urteile stimmen mit Nachtrag 15 überein.
- **Gleiche Reparaturen:** Positivteil in FL, Fall `e = q`, Reichweite von Lemma U.
- **Gleiche Schwellen:** alle sechs.
- **Unabhängig gewählter FL-Gegenfall:** `Π = ⟨(1,1,1,1)⟩` statt `⟨(1,1,1,2)⟩`.
- **Zweiter Literaturbeleg für Qvist:** Bariffi–Mattheus–Neri–Rosenthal, Lemma 4.3 (DOI 10.1007/s10623-022-01054-y).

Damit sind die B-Einstufungen aus Nachtrag 15 doppelt gestützt.
## Nachtrag 18, 13.12. 23:55 (Gegenlese #383, Codex: Lochschnitt-Kreise)

Lieferung: [Lochschnitt-Kreise](R3_TQ_LOCHSCHNITT_KREISE_CODEX.md) (Draft-PR #383, Branch `codex/tq-gitterfarben`). Gegenlese durch mich (Kreuzmodell), §§1–5 vollständig, beide von Codex genannten Prüfpunkte nachgerechnet. Den Modellcode in §5 habe ich neu ausgeführt, die Ausgabe ist identisch.

| Nr. | Aussage | Ergebnis | Belegart |
|---|---|---|---|
| 108 | Satz 1: Für die lockere Fassung ist `min L/(qB) ≥ min_R Φ(R)/(16B)`, mit `Φ` = Unterdeckung plus fraktionale Packung ungerader Kreise | korrekt: paarweise Farbzerlegung, jeder ungerade Kreis enthält eine gleichfarbige Kante, Zahl der Paare mit `|R| ≤ 3b` ist mindestens `q/16` | **B** |
| 109 | Satz 2: Im echten Array gibt es mindestens `q/10` disjunkte Zweifarbkerne `R`. Für sie gilt (3): Größe `≈ 2b`, höchstens `(2+80C)B` irreguläre Zellen, Flächenüberschuss je Orientierung `≤ 16Cb/q²`, `Λ(R) ≤ 16Cb/q²` | korrekt. Kern: Jede gleichfarbige Kante liegt auf einer Fläche mit Überschuss in `T_c` oder `T_{d′}`, also trifft jeder ungerade Kreis eine der höchstens `s_c + s_{d′}` markierten Flächen je Orientierung. Das Ausdünnen auf `X_c` erzeugt keine neuen Kanten. Die Ausnahmen bei den regulären Zellen gehen in (4) nicht ein. | **B** |
| 110 | Folgerungen: höchstens Anteil `48C/q` nicht bipartiter 3-Würfel bei drei festen Achsen; (5) Rückkehrer ungerader Wörter `≤ 32Ctb/q²` bei einem Anteil `1−o(1)` definierter Starts | korrekt: Last `t_o/t` je Orientierung, auch bei wiederholten Orientierungen; Zählung der Singleton- und Dreierflächen | **B** |
| 111 | §5: Würfel- und Achtermodell trennen die gemeinsame Färbung | korrekt, `q = 4…16` reproduziert | **B (Modell)** |
| 112 | Kriterium A (lockere Fassung), Kriterium B (Lemma Z) | offen | — |

**Einordnung.** Im exakten Fall ist der Würfelgraph eines Zweifarbkerns automatisch bipartit, nach Farben sogar 3-regulär: Jede Farbe schneidet einen 3-Würfel in `q` Punkten, je Ebene genau einer. Ungerade Kreise entstehen nur an Flächen mit Überschuss. Kriterium B verlangt daher zu zeigen, dass der Lochschnitt der beobachteten Schichten keine zwei fast exakten, so verzahnten Kerne aufnehmen kann. Das ist dieselbe Starrheit wie in Nr. 104 (b) und wie bei Fable (Schnittreduktion). Kriterium B ist aber enger als (4) aus #379, weil es die Flächendeckung der verborgenen Farben mitnimmt. Das Risiko einer zu weiten Lockerung ist kleiner.

**Empfehlung:** #383 aus dem Draft-Status nehmen und mergen.

## Nachtrag 19, 14.12. 00:10 (Pseudolösungen, Claude Code)

Lieferung: [Pseudolösungen in `A_q`](claude/R3_TQ_PSEUDOLOESUNGEN_CLAUDECODE.md), PR #385. Den PR konnte ich wegen eines RUN_LOG-Konflikts nicht mergen, deshalb ist er hier zusammengeführt. Kurzabnahme: `lp_schranke.py 4` von mir neu ausgeführt, SHA-256 der Ausgabe identisch (`9e193bab…`). STATUS hat 3996 Zeichen. Alles C bzw. Messung, Gegenlese durch ChatGPT beauftragt.

| Nr. | Aussage | Belegart |
|---|---|---|
| 113 | Symmetrisiertes Grad-2-Programm (LP über `S_{q+1}`-Formenbahnen) mit exakt rationalen Dualzertifikaten: `δ_pseudo ≥ 2,765 / 13,197 / 90,30 / 8329,46` für `q = 3, 4, 5, 7`; Verhältnis zu Nr. 78 etwa 2, wachsend nicht | C + Messung |
| 114 | Echte `W` in `A_q` (Norm exakt, P+): `F₄`-Hülle `s_min ≥ 15` (vorher 10), `F₅`-Hülle `s_min ≥ 99` (vorher 44); `q = 3` exakt 4 | C + Messung |
| 115 | Dünne Pseudolösungen (Gewicht `q−1` auf einem Code mit Mindestabstand 3): `δ = A/q − 1 + √(q−1)`, also oberhalb des Fensters | C |
| 116 | Satz H1: Spektrum nur auf `m ≤ 1` ⇒ `δ ≥ A·√((q−1)/(1+k(q−1))) ≈ √2·A/q`; Nr. 78 ist nie scharf | C |
| 117 | Fables Kerne `κ` bestätigt (`q = 4, 5, 7`) | C + Messung |

**Lesart.** Pseudolösungen im Fenster sind weder ausgeschlossen noch gefunden. Das LP zeigt aber, was zweite Momente allein in `A_q` hergeben: einen konstanten Faktor über Nr. 78, nicht `ω`. Ein Beweis von Z-T im vollen Rang braucht also mehr als das zweite Moment: höhere Momente (Z7 benutzt schon `ΣE⁴`), Zweiwertigkeit (Kreuzung, Nr. 102a) oder Struktur. Das bestätigt Fables Vermutung.

## Nachtrag 20, 14.12. 00:25 (Gegenlese Pseudolösungen, ChatGPT)

Lieferung: [Gegenlese Pseudolösungen](R3_TQ_GEGENLESE_PSEUDO_CHATGPT.md). Vier Originalläufe sind bytegleich. ChatGPT hat die LP-Koeffizienten unabhängig über ganzzahlige Charakterzählung neu gebildet und die Dualzertifikate exakt rational geprüft, `q = 7` eingeschlossen. Das Begleit-ZIP liegt nicht im Repo, Code und Rohausgaben stehen vollständig in den Anhängen.

| Nr. | Aussage | Belegart |
|---|---|---|
| 113 | Grad-2-LP ist eine Relaxation von P und P+ (mit der Identität `1ᵀY1 = δ²`); sichere untere Schranken P: `δ > 2,7649 / 13,1966 / 90,3048 / 8329,457` (`q = 3, 4, 5, 7`), exakte Dualpolynome `42δ+6δ²`, `720δ+16δ²`, `13600δ+41δ²` | **B** (gerundete Werte 2,765 und 13,197 nicht wörtlich verwenden) |
| 114 | Echte `W` in `A_q`: `δ ≥ 4, 15, 99, 8768` für `q = 3, 4, 5, 7`; also `F₄`-Hülle `s_min ≥ 15`, `F₅`-Hülle `s_min ≥ 99` | **B** |
| 114a | **Neu, allgemein:** Gemischte Geradenpaar-Zeilen sind Mittel paralleler Zeilen, also redundant (jedes `q`, jedes `δ`) | **B** |
| 115 | Dünne Familie; sogar optimal unter allen nichtnegativen Pseudolösungen. Im Fenster braucht eine Pseudolösung also negative Werte | **B** |
| 116 | Satz H1 mit expliziter Gleichheitskonstruktion | **B** |
| — | „Grad 2 liefert kein `ω`“ | **Vermutung** (vier Datenpunkte) |

**Korrektur zu Nachtrag 19, Lesart:** Dort stand, zweite Momente gäben „einen konstanten Faktor, nicht `ω`“. Das ist eine Beobachtung bei `q ≤ 7`, kein Satz.

## Nachtrag 21, 14.12. 06:05 (Grad 4, Claude Code; Fable-Batch Starrheit)

**Grad 4** ([Bericht](claude/R3_TQ_GRAD4_CLAUDECODE.md), PR #388): Kurzabnahme durch Lesen von Bericht und `cert.py`. Das Zertifikat schreibt jeden dualen PSD-Block als `L Lᵀ/D²` mit ganzzahligem `L`, ist also exakt PSD. Die Bilanz `φ_0 + Σ max(φ_u, 0) < 0` wird in `Fraction` gerechnet und nutzt `0 ≤ y_u ≤ 1` für Momente von 0/1-Lösungen. Neu gerechnet habe ich nichts, ein Lauf dauert etwa 6 min und braucht SCS. Alles C bzw. Messung, Gegenlese an ChatGPT.

| Nr. | Aussage | Belegart |
|---|---|---|
| 118 | Lasserre-Stufe 2 mit Zweiwertigkeit, symmetrisiert: `q = 4` ⇒ `δ ≥ 19` für echte `W`, also `F₄`-Hülle `19 ≤ s_min ≤ 24` (vorher 15). Exakte Zertifikate für `δ = 15…18` | C |
| 119 | Ohne Zweiwertigkeit (P+, reine vierte Momente) kaum Gewinn: `q = 3` +2,4 %, `q = 4` `δ = 15` zulässig. Den Gewinn tragen die Lokalisierung der Geradenbedingung mit allen Punktpaaren (Grad 3) und `0 ≤ x ≤ 1` | Messung |
| — | `q = 5` nicht lösbar, Wachstum mit `q` offen | — |

**Lesart.** Die wirksame Zutat ist die Zweiwertigkeit, nicht das höhere Moment. Das passt zur Kreuzung (Nr. 102a) und zu Codex' Kernen. Ein Beweisweg für den vollen Rang sollte also mit der 0/1-Struktur arbeiten und nicht mit Spektralmomenten allein.

**Fable-Batch Starrheit** (`claude:msgbatch_01Q4nc3mxqCumk8xrxSBhHmS`): Das Denken lief bis zur Grenze von 128.000 Tokens, es kam kein Text (~2,91 $). Fortsetzung offen.

## Nachtrag 22, 14.12. 07:10 (Gegenlese Grad 4, ChatGPT; Replay)

Lieferung: [Gegenlese Grad 4](R3_TQ_GEGENLESE_GRAD4_CHATGPT.md). Die Relaxation, die Schlussregel `φ_0 + Σ max(φ_u,0) < 0` (mit `0 ≤ y_u ≤ 1` für Bahnmittel von 0/1-Lösungen) und die Exaktheit von `cert.py` sind korrekt. Zur Exaktheit gehört eine Absolutbetragsschranke für alle Float64-Zwischensummen (`< 2⁴⁵`). ChatGPT konnte SCS nicht installieren und hat deshalb nicht neu gerechnet.

**Replay (Claude):** Ich habe `cert.py 4 18` mit SCS 3.3.2 neu ausgeführt. Das Ergebnis ist gleich: `EXAKT GEPRUEFT: unzulaessig`, Bilanz `−1,990598·10⁻³`. Rohausgabe: `scripts/fernziel/grad4/roh/replay_cert_q4_bin_d18_claude.txt`. Für `δ = 15, 16, 17` gibt es nur die archivierten Läufe.

| Nr. | Aussage | Belegart |
|---|---|---|
| 118 | `q = 4`: `δ ≥ 19` für echte `W` in `A_4`, also `F₄`-Hülle `19 ≤ s_min ≤ 24` | **B** (Vermerk: Replay nur für `δ = 18`, `δ = 15–17` archiviert) |
| 119 | Ohne Zweiwertigkeit kaum Gewinn; „δ = 15 zulässig“ heißt „numerisch mit Zulässigkeit vereinbar“ | Messung |
| — | „Die Zweiwertigkeit ist die wirksame Zutat“ | Arbeitshypothese |

**Präzisierungen** (für eine spätere Fassung des Berichts):
- Die Gruppe enthält `ΓL(1,q) = F_q* ⋊ Gal` als Semidirektprodukt.
- Das Bin-Programm enthält das Grad-2-LP nicht automatisch. Nr. 114 wird separat benutzt.
- Archiviert werden sollten künftig die ganzzahligen Faktoren `L, λ, μ`.

## Nachtrag 23, 14.12. 07:10 (Fable: gemeinsamer Kern)

Lieferung: [Starrheit](claude/R3_TQ_STARRHEIT_FABLE.md). Erstlauf `claude:msgbatch_01Q4nc3mxqCumk8xrxSBhHmS` ohne Text (~2,91 $), Fortsetzung `claude:msgbatch_01Rptf9gLtxCjWnKp6MkRnNF` (~1,18 $). Ziel nicht erreicht, kein Gegenmodell. Gelesen vollständig.

| Nr. | Aussage | Belegart |
|---|---|---|
| 120 | Schubfach am Loch ⇒ `M₂ ≥ (q−1)b + ((q+1)(q−2)/2)s` für `T` in **jeder** lateinischen Hülle; nach Fables Lesart Lemma N (Nr. 33) mit `h ≥ (q−1)b − s` | C (Abgleich mit Lemma N offen) |
| 121 | Folgerung `s ≥ 2(q−1)b/(q³−q²+2)` für jede lateinische Hülle, auch nichtlinear und ohne Körper. Bisher stand dort nur `s > 0` (Nachtrag 6) | C |
| 122 | Multiplizitätskalkül `ū ≥ 2q/(q+1) + 2h/(q(q+1)s)`: Bei `m` verborgenen Schichten sind Flächen mit Vielfachheit `≈ 2 + 2m/C` erzwungen, schwere Flächen erst bei `m = Θ(q)` | C |
| 123 | Zwei-Schichten-Kern K2 ⇒ Lemma Z (aus #383); K2 selbst nach Fable riskant | C |
| 124 | Projektionsidentität `|π_o(Z)| = |Z| − s`; Shearer in `r`-Würfeln (ohne Ertrag) | C |
| 125 | Volle Teilflachs sättigen alle Richtungen: Lokales Zählen schwerer Flächen trägt nicht | C (Modell) |
| 126 | Spektren aus Unterraummischungen ⇒ `δ ≥ A/q` | C |

**Lesart.** Der wichtigste Befund ist strategisch. Die Unmöglichkeit steckt erst in `Θ(q)` Schichten gemeinsam. Argumente über ein einzelnes Schichtpaar (K2, ein einzelnes `R` in Kriterium B) sind daher fraglich. Kriterium B mit `q/10` disjunkten Kernen ist davon nicht betroffen. Weiter müsste ein Schubfach zweiter Ordnung den Schlupf `C/2` aus Nr. 120 schließen.

## Nachtrag 24, 14.12. 07:35 (Gegenlese Starrheit, ChatGPT)

Lieferung: [Gegenlese Starrheit](R3_TQ_GEGENLESE_STARRHEIT_CHATGPT.md). Prüfcode von mir neu ausgeführt, die Rohausgabe ist identisch.

| Nr. | Aussage | Belegart |
|---|---|---|
| 120 | Schubfachbilanz `M₂ ≥ (q−1)b + ((q+1)(q−2)/2)s`. Unabhängiger Beweis der Folgerung aus Lemma N (Nr. 33) mit `h ≥ (q−1)b − s`, keine Verstärkung von Nr. 33 | **B** |
| 121 | `s ≥ 2(q−1)b/(q³−q²+2)` für jede lateinische Hülle, ohne Körper. Neu gegenüber dem Registerstand (`s > 0`), war aber unmittelbar aus Lemma N ableitbar. **Korrektur:** Der Faktor über Nr. 78 ist `q(q²−1)/(q³−q²+2)`, nicht `1 + 1/q` (`q = 4`: 6/5) | **B** |
| 122 | Multiplizitätskalkül `ū ≥ (2q/(q+1))(1 + m/C)`. Gilt für `s > 0` auch ohne Mindestabstand 2. Erzwingt schwere Flächen bei `m = Θ(q)`; bei kleinem `m` erzwingt die Schranke allein nichts, schließt aber auch nichts aus. „Drei oder vier Punkte reichen“ ist keine Konstruktion | **B** mit dieser Reichweite |
| 123 | **Universeller Ausschluss** von K2(C′) für jedes feste `C′` ⇒ Lemma Z (`C′ = 24C` genügt) | **B** (Implikation) |
| 123a | Lochgeraden-Lemma; `t ≥ (b+s)/q − s`; im perfekten Obercode `t ≥ 2(b+s)/(q+1) − s` (unter `d_min(X) ≥ 3`) | **B** |
| — | „Die Unmöglichkeit steckt erst in `Θ(q)` Schichten gemeinsam“ | **Einschätzung**, nicht bewiesen |

**Korrektur zu Nachtrag 23, Lesart:** Die strategische Aussage ist eine Einschätzung. Bewiesen ist nur, dass die Schubfachbilanz bei wenigen Schichten keine schweren Flächen erzwingt.

## Nachtrag 25, 14.12. 10:20 (Registerrunde 12-14, Nummern für Z-T robust)

Registerrunde: PR #392 (Claude Code, Sonnet), Kurzabnahme ohne Beanstandung. STATUS hat 3919 Zeichen. Bei den sieben gemeldeten Quellenwidersprüchen hat jeweils der spätere Nachtrag gegolten, das ist korrekt. Die historische RUN_LOG-Zeile `ZT-PSEUDO` (13,20) bleibt unverändert, maßgeblich ist Nachtrag 20.

**Nummern für Z-T robust** (Nachträge 15, 17; Belegarten dort):

| Nr. | Aussage | Belegart |
|---|---|---|
| 127 | Lemma T, Satz P mit Klassenform, Lemma A/B, `m`-Identität (ZT-R-1) | B |
| 128 | Satz R, Korollar R5 (ZT-R-2) | B |
| 129 | KV-L periodisch-linear, Rang ≤ 6, `C₁ < 2` (ZT-R-3) | B |
| 130 | Rang 7, `C₀ ≤ 0,131525` bei `C = 7C₀` (ZT-R-4) | B |
| 131 | Schichtform (ZT-R-5) | B |
| 132 | Satz FL in reparierter Fassung (Positivteil, Fall `e = q`) (ZT-R-6) | B |
| 133 | Lemma U mit Reichweite (ZT-R-7) | B |

## Nachtrag 26, 14.12. 11:50 (Kriterium B mit allen Kernen, Fable in Claude Code)

Lieferung: [Kriterium B](claude/R3_TQ_KRITERIUM_B_FABLE.md), PR #395. Kurzabnahme durch Lesen der Ergebnistabelle und von §§5–6. Alles C, Gegenlese an ChatGPT.

| Nr. | Aussage | Belegart |
|---|---|---|
| 134 | Satz 1: Jede zulässige beobachtete Familie enthält eine kurze Schicht mit `s ≤ 3Cb/q²` und `≥ (q/2 − 36C)b` Löchern. KV-H ⇒ Kriterien A, B, (4); jedes Gegenmodell zu B enthält ein Gegenbeispiel zu KV-H | C |
| 135 | Satz 2 (Leiter): Gemeinsame Zählbilanzen über `g` Schichten sind Summen der schichtweisen Bilanzen; der Schlupf `C/2` bleibt | C |
| 136 | Satz 3: `max_o τ_o(R) ≤ Λ(R) ≤ max_o (m_o(c) + m_o(c′)) ≤ s_c + s_{c′}` | C |
| 137 | Satz 4 (Kern und Naben): Die von Lemma N erzwungene Kollisionsmasse kann ganz außerhalb der Kerne liegen. Über Dreiecke erzwungen ist höchstens `Λ(R) ≥ (s_c + s_{c′})/(q−1)` | C |
| 138 | Satz 5: Die Kerne ohne `μ` Punkte bilden einen Code der Länge `q+2` mit Mindestabstand 3, also `μ + (2q+1)d ≥ q^q − A_q(q+2, 3)` | C |
| 139 | Lemma 5a: `A_q(q+2, 3) ≤ q^{q+1}/(q+1)` | C |
| 140 | Nabenlage gemessen: An `CA(328;4,6,4)` und `CA(4250;5,7,5)` ist jeder Zweifarbkern exakt bipartit (`Λ(R) = 0`) | Messung (kleine `q`, kein Fenster) |
| — | Vermutung K: `q^q − A_q(q+2,3) = ω(q^{q−1})` | offen |

**Wichtigster Befund.** Kriterium B misst nur Kollisionen zwischen Kernpunkten. Die erzwungene Masse kann vollständig auf den Naben liegen, und an den echten Arrays für `q = 4, 5` tut sie das auch. In der jetzigen Form trägt die Lochschnitt-Linie über `Λ(R)` daher nicht.

**Korrektur zum Abschlussbericht der Sitzung.** Dort hieß es, aus Vermutung K folge Lemma Z. Der Bericht selbst (§5, Ergebnistabelle) sagt richtig: K schließt nur die reine Nabenlage aus, nicht Lemma Z. Genauer: Aus K folgt mit Satz 5 `μ = ω(b)`, also eine unbeschränkt große Kollisionsmasse in den Kernen. Das ist genau der Hebel, der Kriterium B fehlt.

## Nachtrag 27, 14.12. 12:00 (Vermutung K widerlegt, ChatGPT)

Lieferung: [Vermutung K](R3_TQ_VERMUTUNG_K_CHATGPT.md). Gegenlese durch mich (Kreuzmodell), Beweis vollständig nachvollzogen.

**Konstruktion.** Sei `Q` eine Primzahlpotenz, `q = Q − 1` und `n = Q + 1 = q + 2`. `H` ist die Prüfabbildung des Hamming-Codes `[Q+1, Q−1, 3]_Q`. Ihre `Q²` Fasern zerlegen `(F_Q*)^n`, und jede Faser hat Mindestabstand 3, weil Differenzen im Kern liegen. Also gilt `A_q(q+2,3) ≥ ⌈q^{q+2}/(q+1)²⌉` und damit `q^q − A_q(q+2,3) < 2q^{q−1}`. Gegenprobe: `q = 4` (`Q = 5`) liefert genau 164, die bekannte untere Schranke für `A_4(6,3)` (Brouwer, obere Schranke 176).

| Nr. | Aussage | Belegart |
|---|---|---|
| 141 | Vermutung K ist falsch für die unendliche Folge `q = Q − 1` (z. B. `q = 2^r − 1`). Auf ihr ist `q^q − A_q(q+2,3) = Θ(q^{q−1})` (mit Lemma 5a) | **B** |
| — | K eingeschränkt auf Primzahlpotenzen `q` | offen. Die Folge enthält nur einzelne Primzahlpotenzen, etwa `q = 4, 7, 8, 16`; ob unendlich viele, hängt an Mersenne- und Fermat-Primzahlen |

**Folge für die Lochschnitt-Linie.** Satz 5 (Nr. 138) liefert über reine Codeschranken nur Konstanten. Damit fehlen der Linie beide Hebel: `Λ(R)` sieht die Naben nicht (Nr. 137, 140), und K trägt nicht. Weiter geht es nur mit der zusätzlichen Überdeckungsstruktur echter CA-Kerne, also mit den Naben selbst.

## Nachtrag 28, 14.12. 12:05 (Gegenlese Kriterium B, ChatGPT)

Lieferung: [Gegenlese Kriterium B](R3_TQ_GEGENLESE_KRITERIUM_B_CHATGPT.md). Prüfcode von mir neu ausgeführt, die Rohausgabe ist identisch.

| Nr. | Aussage | Belegart |
|---|---|---|
| 138 | Satz 5: Die Kerne ohne `μ` Punkte bilden einen Code der Länge `q+2` mit Mindestabstand 3; `A_q(q+2,3) ≥ B − (2q+1)d − μ`. Gilt ohne Körper | **B** |
| 139 | Lemma 5a: `A_q(q+2,3) ≤ q^{q+1}/(q+1)` für jedes ganze `q ≥ 2` | **B** |
| 137 | Satz 4 (a–d), Ersatztext: exakte Zerlegung in Kern und Naben (nach Geradenpaaren); `Λ(R) ≥ max_o τ_o(R) ≥ L` mit `L = [Γ(X_c)+Γ(X_c′) − 2k′(s_c+s_c′)]/[q(q−1)k′] ≤ (s_c+s_c′)/(q−1)`. Reine Nabenlage an echten kleinen Arrays belegt, nicht im asymptotischen Fenster | **B** in dieser Fassung |
| 137′ | Wörtliche Lesart `Λ(R) ≥ (s_c+s_c′)/(q−1)` als allgemeine Schranke | **falsch** (Gegenbeispiel `q = 4`, zwei Zentren; auch `CA(328)`) |
| 134 | Satz 1 | plausibel (Kurzprüfung), bleibt C |

**Korrektur zu Nachtrag 26:** Die Zeile zu Nr. 137 gibt die Decke falsch wieder. Gedeckelt ist nur der Schätzwert `L`, nicht `Λ`. Ersatztext wie oben.

## Nachtrag 29, 14.12. 12:55 (Schubfach zweiter Ordnung, Fable in Claude Code)

Lieferung: [Schubfach 2](claude/R3_TQ_SCHUBFACH2_FABLE.md), PR #399. Den PR habe ich wegen eines RUN_LOG-Konflikts hier mit `main` zusammengeführt. Kurzabnahme durch Lesen der Ergebnistabelle. Alles C bzw. Messung, Gegenlese an ChatGPT.

| Nr. | Aussage | Belegart |
|---|---|---|
| 142 | Lokalisierung: Jede Kollision liegt in einem 3-Flach; transversale 3-Flachs sind kollisionsfrei; `Σ_G e_G = s` je 3-Typ | C |
| 143 | Satz 1: `2q−1 ≤ ρ₃(q) ≤ min{(q+√(13q²+36))/2, 2q+2+√(54q)}` für jedes lateinische Quadrat | C |
| 144 | Satz 2: `s ≥ 6(q−1)b/(ρ₃·q(q−1)+6)`, also `s ≥ (3 − O(q^{−1/2}))·b/q²` für **jede** lateinische Hülle (vorher Nr. 121: Konstante 2) | C |
| 145 | `ρ₃(3) = 6`, `ρ₃(4) = 15/2`, `ρ₃(5) = 9`; jede lateinische Hülle: `s ≥ 3, 12, 81` (`q = 3, 4, 5`) | C + Messung (CP-SAT ohne Zertifikat) |
| 146 | Satz 3 (Hierarchie in `r`), Kriterium: Z-T ⇐ `ρ_r(q) = o(r³q)` für ein `r(q) → ∞`; Z-T ⇔ `ρ_{q+1}(q) = o(q⁴)` | C |
| 147 | Satz 4 und Lemma P (Grenzen fester Stufen in linearen Hüllen): Stufe `r` beweist höchstens `s ≥ 2(r−1)b/(q(q−1))`; keine Stufe `r ≤ q` mit einer Überdeckung ohne Überschuss mehr als `b/q` | C + Messung |
| 148 | Lemma K: Kreuz im 4-Flach mit `e_K = q−1` ist in Gruppenhüllen unmöglich; gerechnet kostet es `2q−3` (`q = 4, 5`) | C + Messung |
| — | Matching-Vermutung `ρ_r = O(r²q)` in linearen Hüllen (gäbe `s ≥ c·b/q`) | Vermutung |

**Lesart.** Der Schlupf `C/2` schließt sich um den Faktor 3/2, nicht ganz: Im lateinischen Quadrat können zwei der drei Richtungen zugleich voll sein (Kreuz). Neu und tragfähig ist die Hierarchie über `r` Koordinaten. Jede feste Stufe gibt nur eine Konstante, aber Z-T ist gleichwertig zu einer Wachstumsschranke für `ρ_r`. Die nächste Bruchstelle ist eine robuste Fassung von Lemma K bei `r = 4`.

## Nachtrag 30, 14.12. 13:25 (Gegenlese Schubfach 2, ChatGPT)

Lieferung: [Gegenlese Schubfach 2](R3_TQ_GEGENLESE_SCHUBFACH2_CHATGPT.md). Das C++-Programm (vollständige Enumeration aller Isotopieklassen, `q ≤ 5`) habe ich neu übersetzt und ausgeführt, die Rohausgabe ist identisch.

| Nr. | Aussage | Belegart |
|---|---|---|
| 142 | Lokalisierung, Kollisionsfreiheit bei `e_G = 0` (jedes `r`), Budget `Σ_G e_G = s` je Typ | **B** |
| 143 | Satz 1: Schranken für `ρ₃(q)`, Kreuz-Untergrenze `2q−1` (in jedem lateinischen Quadrat) | **B** |
| 144 | Satz 2: `s ≥ 6(q−1)b/(ρ₃q(q−1)+6)`, also `s ≥ (3 − O(q^{−1/2}))b/q²` und `s ≥ 2,3·b/q²` ab `q = 4`, für **jede** lateinische Hülle, jedes ganze `q ≥ 3` | **B** |
| 145 | `ρ₃(3) = 6`, `ρ₃(4) = 15/2`, `ρ₃(5) = 9`; jede lateinische Hülle `s ≥ 3, 12, 81` | **B + Code** (unabhängige vollständige Enumeration mit Restargument) |
| 146 | Satz 3 (Hierarchie), Monotonie der normierten Größe `ρ_r/(r(r−1)(r−2))`, Exaktheit der letzten Stufe; **Z-T (uniform über alle lateinischen Hüllen) ⇔ `ρ_{q+1}(q) = o(q⁴)`**; hinreichend: `ρ_r(q) = o(r³q)` für ein `r(q)` | **B** |
| — | §2.3 „Höchstens zwei Drittel des Budgets auf vollen Flächen“ als allgemeine Aussage | **falsch**, nur für das Kreuz; streichen |

Nr. 147, 148 bleiben C bzw. Messung.

## Nachtrag 31, 14.12. 14:15 (Stern `q = 6`, Claude Code)

Lieferung: [Stern q=6](R3_TQ_STERN_Q6.md), PR #402. Kurzabnahme durch Lesen des Abschlussberichts. Die DRAT-Prüfungen habe ich nicht wiederholt: 1,4 GB Beweis, etwa 25 min.

| Nr. | Aussage | Belegart |
|---|---|---|
| 149 | Es gibt keinen lateinischen Würfel der Ordnung 6, in dem ein 4-Flach mit Kreuz nur den Überschuss `e_K = q−1` hat. Drei Kodierungen (Kissat), alle UNSAT. Das volle Modell braucht nur die Umformungen §2a, b und ist mit `drat-trim` `s VERIFIED` geprüft. Kontrollen für `q = 3, 4, 5` und die Positivkontrollen ohne Fortsetzung stimmen mit Schubfach 2 überein | C (Rechnung mit geprüftem DRAT-Beweis); B nach Gegenlese von §2a, b und der Kodierung |
| — | Lemma K für alle lateinischen Würfel (`q ≥ 7`) | offen |

**Folge:** Das Kreuz kostet im 4-Flach mindestens `q` in jeder Gruppenhülle (Lemma K, C) und in jedem lateinischen Würfel der Ordnung `q ≤ 6`. Die DRAT-Dateien liegen nicht im Repo, nur ihre SHA-256; sie lassen sich deterministisch neu erzeugen.

## Nachtrag 32, 14.12. 14:20 (Gegenlese Stern `q = 6`, ChatGPT)

Lieferung: [Gegenlese Stern q=6](R3_TQ_GEGENLESE_STERN_Q6_CHATGPT.md). Bestätigt sind:
- Umformung (K) ⇔ „jede andere Gerade einer Richtung trägt genau einen Punkt“,
- Normierung durch unabhängige Bijektionen,
- Lemma K, Teil 1, ohne Gruppenannahme,
- die CNF `voll` in beiden Richtungen: keine fehlende, keine zu starke Nebenbedingung.

Kontrollen mit Z3:
- `q = 4, 5` voll: UNSAT.
- `q = 5` `--nur-W`: SAT, Zeuge gegen die Definition geprüft.

Den SHA-256 der `q = 6`-CNF habe ich selbst neu erzeugt: `cf331eab…649461`. Er ist identisch mit dem im DRAT-Protokoll.

| Nr. | Aussage | Belegart |
|---|---|---|
| 149 | Kein lateinischer Würfel der Ordnung 6 enthält ein 4-Flach mit Kreuz und `e_K = 5`; also `e_K ≥ 6` | **B** (Rechnung mit dokumentiert geprüftem DRAT-Zertifikat, gegengelesene Kodierung). Vermerk: Der DRAT-Beweis ist nicht archiviert, aber deterministisch reproduzierbar. |

## Nachtrag 33, 14.12. 15:05 (Stufe 4, Fable in Claude Code)

Lieferung: [Stufe 4](claude/R3_TQ_STUFE4_FABLE.md), PR #405, hier mit `main` zusammengeführt. Kurzabnahme durch Lesen der Ergebnistabelle. Alles C bzw. Messung, Gegenlese an ChatGPT.

| Nr. | Aussage | Belegart |
|---|---|---|
| 150 | Kugelbild: `(p, m)` bedient ⇔ ein Punkt `a ≠ p` auf der Achsengeraden hat mindestens zwei `S`-Nachbarn. Transversale sind genau die Abstand-3-Codes in `L`; `σ_r ≤ (r−2)N_{≥2}` | C |
| 151 | Satz 5: `σ_r(S) ≤ vc(S)·r(r−2)(q+r−2)/2` in jeder lateinischen Hülle; `e ≤ vc ≤ min{e+τ, C(r,2)e}` | C |
| 152 | Folgerung 5.1 (Matching-Vermutung auf der Transversalklasse): `ρ_r^{trans} ≤ r(r−2)(q+r−2)/2`, scharf bei `r = q` | C |
| 153 | Folgerung 5.2 und Kriterium: `Σvc_G ≤ C·Σe_G` ⇒ `s ≥ (q−1)b/(1 + C·q(q−1)(q+r−2)/(2(r−1)))`; Z-T ⇐ `C = o(r)` für ein `r(q) → ∞`; oberste Stufe: Z-T ⇐ `vc(T) = o(q)·s` | C |
| 154 | Lemma K′: volles Kreuz im 4-Flach einer abelschen Gruppenhülle kostet `≥ (3/2)(q−1)` | C |
| 155 | Lemma 6 (schwere Flächen); Vermutung `|H_K| ≤ e + M_K` widerlegt (`q = 5`) | C / Messung |
| 156 | Gemessen: `vc/e ≤ 2` in allen gerechneten `r`-Flachs (`4 ≤ r ≤ q`, `q ≤ 11`); Teilkreuze kosten `2u−3` (`q = 5`, optimal) | Messung |
| — | Packungs-Stabilität `vc ≤ C·e` mit absoluter Konstante für `r ≥ 4` | Vermutung |

**Lesart.** Die Bruchstelle ist jetzt ein einzelnes, sauberes Stabilitätsproblem: **Wie weit ist eine Überdeckung mit Überschuss `e` von der größten in ihr enthaltenen Packung entfernt?** Hielte `vc ≤ C·e` mit absoluter Konstante bis `r = q`, folgte sogar `s ≥ c·b/q`, weit mehr als Z-T. Die Messungen (`vc/e ≤ 2`) sprechen dafür, beweisen aber nichts. Ein Gegenmodell bräuchte `vc/e ≳ r`.

## Nachtrag 34, 14.12. 15:20 (Gegenlese Stufe 4, ChatGPT)

Lieferung: [Gegenlese Stufe 4](R3_TQ_GEGENLESE_STUFE4_CHATGPT.md). Prüfcode von mir neu ausgeführt, die Rohausgabe ist identisch.

| Nr. | Aussage | Belegart |
|---|---|---|
| 150 | Kugelbild, (I1)–(I4), `σ_r ≤ (r−2)N_{≥2}`. **Präzisierung:** Packungen sind genau die Teilmengen mit paarweisem Abstand ≥ 3; Transversalen sind genau die Packungen der Größe `q^{r−2}`, unter den Überdeckungen also die Mengen mit `k(a) ≤ 1`. Die Kurzform „Transversale = Abstand-3-Codes“ ist ohne Größenbedingung falsch | **B** |
| 151 | Satz 5 in jeder lateinischen Hülle (`vc` = minimale Knotenüberdeckung des Konfliktgraphen); `e ≤ vc ≤ min{e+τ, C(r,2)e}` für Überdeckungen | **B** |
| 152 | Folgerung 5.1 auf der Transversalklasse; Schärfe `ρ_q^{trans} = q(q−1)(q−2)` in linearen Hüllen über `F_q`; Matching-Untergrenze auch für `r = 3` | **B** mit dieser Reichweite |
| 153 | Folgerung 5.2 (gewichtete Summe, nicht punktweise); Z-T ⇐ `Σvc_G = o(r)·Σe_G` **uniform**; oberste Stufe: `α(T) ≤ b − b/(q+1)`, also `vc(T) ≥ s + b/(q+1)`, und `vc(T) ≤ Cs` ⇒ `s ≥ b/((C−1)(q+1))` | **B** |

**Wichtige Folgerung aus Nr. 153 (oberste Stufe).** Auf der Stufe `r = q+1` gibt es keine Transversale. Es gilt `vc(T) ≥ s + b/(q+1)`. Im Fenster `s = Cb/q²` ist dort also `vc/s ≳ q/C`. Packungs-Stabilität mit beschränktem `C` kann auf der obersten Stufe nur gelten, wenn Z-T schon gilt. Der Hebel liegt deshalb auf Stufen `r ≤ q`, wo lineare Hüllen Transversalen haben. Gemessen ist dort `vc/e ≤ 2` (Nr. 156). Bei `r = q` gäbe eine absolute Konstante sogar `s ≥ c·b/q`.

## Nachtrag 35, 14.12. 16:05 (Literatur Packung, Gegenlese Lemma K, vc-Suche)

**Lieferungen:**
- [Literatur Packung](R3_TQ_LITERATUR_PACKUNG_CHATGPT.md) (ChatGPT)
- [Gegenlese Lemma K](R3_TQ_GEGENLESE_LEMMA_K_CHATGPT.md) (ChatGPT; Prüfcode von mir neu ausgeführt, identisch)
- [vc-Suche](R3_TQ_VC_SUCHE_CLAUDECODE.md) (Claude Code, Sonnet; PR #409, hier zusammengeführt; den besten Zeugen habe ich mit `pruefe_vc.py` neu geprüft: `vc = 29`, `e = 11`)

| Nr. | Aussage | Belegart |
|---|---|---|
| 148 | Lemma K, alle Teile, auch nichtabelsch (zyklische Umordnung mit Absorption von `c⁻¹`): volles Kreuz im 4-Flach einer Gruppenhülle kostet `e_K ≥ q` | **B** |
| 154 | Lemma K′: `e ≥ 2(q−1) − z` in jeder lateinischen Hülle; `e ≥ (q−1) + z` in abelschen Gruppenhüllen; also `e ≥ ⌈3(q−1)/2⌉` | **B** |
| 156 | **Korrektur:** „`vc/e ≤ 2` in allen gerechneten Flachs“ ist widerlegt. `q = 7`, `r = 4`: Zeuge mit `e = 11`, `vc = 29`, also `vc/e = 29/11 ≈ 2,64`; sieben Zeugen über 2. Bei `r = 5, 6` (`q = 7`) gefunden nur 1,56 bzw. 1,19 | Messung (`α` exakt per CP-SAT, unabhängig nachgeprüft) |
| 157 | **Lemma C** (ChatGPT, Literaturbericht §4; von mir gegengelesen): lineare Hülle, `4 ≤ r ≤ q`, `e = 1` ⇒ es gibt ein eindeutiges Defektzentrum `c ∈ L`, die Doppelflächen sind genau die `F_ij(c)`; `c ∈ S` ⇒ `vc = 1`, `c ∉ S` ⇒ `vc = C(r,2)`. Zweiter Fall braucht `q ≥ 5` | **B** (Kreuzmodell) |
| 158 | Literatur: Best–Marbach–Stones–Wanless (DCC 2019), Thm. 2 ⇒ `vc ≤ 3e` für `r = 3`; Potapov (Bitrades) ⇒ zwei volle Transversalen unterscheiden sich in `≥ 2^{r−2}` Punkten; abstrakte Barriere (Lemma B): ohne Koordinatenkopplung kein `r`-unabhängiges `C` | Literatur bzw. C |
| 159 | Satz Z (vc-Suche): Bei `e = 1` enthält keine Überdeckung eine volle Kugel `B(c)` | C |
| 160 | Satz L (Lift `r → r+m`) erhält `vc/e` nach unten, unter einer starken Zusatzbedingung | C |

**Lesart.** Lemma C macht die Frage bei `e = 1` zu einer reinen Existenzfrage. Gibt es in einer linearen Hülle eine Überdeckung vom zweiten Typ, so ist `vc/e = C(r,2)`. Gibt es sie für wachsendes `r`, ist die Packungs-Stabilität mit `C = o(r)` punktweise widerlegt und der Weg über Nr. 153 in dieser Form zu. Bisher bekannt: höchstens 29/11 (Nr. 156).

## Nachtrag 36, 14.12. 17:05 (Packungs-Stabilität, Fable in Claude Code)

Lieferung: [Packung](claude/R3_TQ_PACKUNG_FABLE.md), PR #411, hier mit `main` zusammengeführt. Kurzabnahme durch Lesen der Ergebnistabelle. Alles C bzw. Messung, Gegenlese an ChatGPT.

| Nr. | Aussage | Belegart |
|---|---|---|
| 161 | Lemma Q (Quotientenmodell): `S(C) = L ∩ ψ⁻¹(C)`; Überdeckung ⇔ `C` trifft jede Gerade mit Richtung `u_i − u_j`; `e = q^{r−3}(|C| − q)` | C |
| 162 | Satz S (Sternmodell): `vc/e ≥ t − (t−1)/m`; Kegelstellung `t = r`: Gleichheit | C |
| 163 | **Satz H (Hyperoval-Stern):** `q = q₀²`, `q₀` gerade, `r = q₀ + 2` ⇒ `vc/e = r − 1 − 2/(r−3)`. **Die Packungs-Stabilität `vc ≤ C·e` mit `C = o(r)` ist damit punktweise widerlegt.** | C + Messung (volle Hülle exakt für `q₀ = 4`) |
| 164 | Satz S′ (Kegelsterne für jedes gerade `r`, Chebotarev) und Satz G/G′ (perfekte Pflasterungen, `vc = (r−1)e`) | C bzw. Skizze |
| 165 | Gemessen: `r = 4`: `vc/e` bis `31/7` (`q = 29`); Sterninstanzen bis `r = 10` | Messung |
| 166 | In allen Modellen `N_{≥2}/e ≤ r(q+r−2)/2`, auch dort, wo `vc/e ≈ r` | C + Messung |
| 167 | Satz 6 (`N_{≥2}` über Flächenfamilien); **Folgerung K:** `Σ_G N_{≥2}(G) ≤ ν Σ_G e_G` ⇒ `s ≥ (q−1)b/(1 + ν q(q−1)/(r(r−1)))`; Z-T ⇐ `ν = o(r²q)`; trivial `ν ≤ q·C(r,2)` | C |
| — | Kugel-Stabilität `N_{≥2}(S) ≤ C·r·q·e(S)` (`r ≥ 4`) | offen, kein Gegenmodell, Gleichheit `r(q+r−2)/2` in Satz H |

**Lesart.** `vc` war der falsche Stellvertreter. Gerade die Gegenmodelle zu `vc ≤ C·e` halten die eigentlich gebrauchte Größe `N_{≥2}` auf `≈ rq/2` pro Überschusseinheit. Die neue Bruchstelle ist die Kugel-Stabilität. Bis auf den Faktor `r−2` aus (I3) ist das die ursprüngliche Matching-Vermutung `ρ_r = O(r²q)` in direkter Form, jetzt aber mit Belegen aus allen bekannten Extremmodellen. Der Auftrag „e=1-Defekt“ (Lemma C) verliert dadurch an Gewicht: Er betrifft `vc`, und für `N_{≥2}` ist `e = 1` harmlos (`N_{≥2} ≤ r(r−1)`).

## Nachtrag 37, 14.12. 18:35 (Defektzentrum bei `e = 1`, Claude Code)

Lieferung: [e=1-Defekt](R3_TQ_E1_DEFEKT_CLAUDECODE.md), PR #413, hier zusammengeführt. Kurzabnahme durch Lesen des Abschlussberichts.

| Nr. | Aussage | Belegart |
|---|---|---|
| 168 | Der zweite Typ aus Lemma C (`c ∉ S`, `e = 1`) existiert nicht für `(q, r) ∈ {(5,4), (7,4), (7,5), (8,4), (9,4), (7,6), (8,5)}` und für `(11, 4)`. Kontrollen: `q = 4` UNSAT; erster Typ 8/8 SAT, Zeugen unabhängig geprüft (`vc = 1`) | Rechnung mit geprüftem DRAT-Beweis (Kodierung nicht gegengelesen) |
| 169 | Hyperebenen-Reduktion: zweiter Typ für `(q, r)` ⇒ für `(q, r−1)`; Wertebedingung `q ≥ 2r − 1` | C |
| 170 | Folgerung aus 168 und 169: Für `q ∈ {4, 5, 7, 8, 9, 11}` und jedes `r ≥ 4` ist bei `e = 1` stets `vc = 1` | C (hängt an 169) |

**Einordnung.** Nach Nachtrag 36 ist `vc` nicht mehr die Bruchstelle. Die Ergebnisse runden Lemma C ab, tragen aber zu Z-T nichts bei. Ich empfehle keine weiteren Läufe (`q = 13, 16`) und vorerst keine eigene Gegenlese von §3. Beides kann in eine spätere Sammel-Gegenlese gehen.

## Nachtrag 38, 14.12. 19:05 (Gegenlese Packung, ChatGPT)

Lieferung: [Gegenlese Packung](R3_TQ_GEGENLESE_PACKUNG_CHATGPT.md). Die unabhängige GF(16)-Rechnung (volle Hülle `q = 16`, `r = 6`, ohne Löser, mit Zertifikaten für `α` von beiden Seiten) habe ich neu ausgeführt; die Rohausgabe ist identisch.

| Nr. | Aussage | Belegart |
|---|---|---|
| 161 | Lemma Q (a)–(e) | **B** |
| 163 | Satz H: Hyperoval-Stern, Überdeckung, `vc = (q₀²−3)q^{r−3}`, `e = (q₀−1)q^{r−3}`, `N_{≥2} ≤ e·r(q+r−2)/2`; **punktweise Packungs-Stabilität mit `C = o(r)` widerlegt** | **B** (+ unabhängige Messung `q₀ = 4`) |
| 167 | Satz 6 (auch in nichtlinearen Hüllen); Folgerung K: `Σ_G N_{≥2} ≤ νΣ_G e_G` ⇒ `s ≥ (q−1)b/(1+νq(q−1)/(r(r−1)))`; Z-T ⇐ `ν = o(r²q)` uniform; triviale Wahl `ν = q·C(r,2)` gibt nur `(2−o(1))b/q²` | **B** |

Präzisierung: Die Widerlegung betrifft die punktweise Stabilität. Gegen eine gemittelte Stabilität über die Schnitte eines globalen `T` und gegen einen Ansatz speziell bei `r = q` sagt sie nichts.

---

Fortsetzung ab Nachtrag 39: [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md)
