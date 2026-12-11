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
