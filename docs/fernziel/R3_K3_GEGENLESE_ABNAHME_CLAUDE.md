# Abnahme: Gegenlese K3 (ChatGPT, 08.12.2026)

- **Lieferung:** [`R3_K3_GEGENLESE_CHATGPT.md`](R3_K3_GEGENLESE_CHATGPT.md), unverändert abgelegt. Auftrag: [`AUFTRAG_R3_K3_GEGENLESE.md`](auftraege/AUFTRAG_R3_K3_GEGENLESE.md).
- **Prüfer:** Claude (Orchestrator). Autor der K3-Skizze war Claude ([Bewertung §2.4](IDEEN_R3R4_BEWERTUNG_CLAUDE.md)); der ausgeschriebene Beweis stammt von ChatGPT, die Prüfung des Ausschriebs hier.
- **Namenshinweis:** „K3“ bezeichnet hier das **Wortmodell** für `p(q)` (R3/R4), nicht K3 aus R1/Lean (`K3_POLYNOM`, `K3_STUFE_*`). Vorschlag: in neuen R3-Texten „Wortmodell-Satz“ schreiben.

## Urteil

| Teil | ChatGPT | Prüfung Claude | Status |
|---|---|---|---|
| K3 ⇐ (Wortfärbung gibt Würfelfärbung) | richtig | nachvollzogen | **B** |
| K3 ⇒ (Ramsey + Kompaktheit) | richtig, ausgeschrieben | nachvollzogen: Farbvektoren `C_j` über alle Typen gleicher Länge, absteigende Homogenisierung `j = k … 1`, Restmenge `|A| = k` reicht für `a + b + d + 2 ≤ k` Stellen; Freistelle `0` ↔ leerer Buchstabe; König auf dem Baum gültiger Teilfärbungen. Keine Lücke gefunden. | **B** |
| Gruppenlemma §A2.1 | richtig für Palette `H\G`, sonst zu präzisieren | Einwand trifft die Formulierung „genau dann“ des Lemmas: notwendig und hinreichend für die Bildpalette ist `(H ∩ K) a S b S = K` (`K = ⟨S⟩`). **Folgenlos:** Das ist dieselbe Bedingung für die Gruppe `K` mit Untergruppe `H ∩ K`; die Suche über alle Gruppen bis Ordnung 60 enthält `K` schon. `SL(2,3)` bei `q = 7` (`M = 24`) wurde mit `S·b·S = G` für alle `b` geprüft (ABNAHME-247), erfüllt also die volle Bedingung. | Lemma mit Präzisierung **B**; `γ(7) ≤ 25/24` unverändert |
| `p(3) = 5` | richtig mit „für alle hinreichend großen `n`“ | Prämisse `M_5(3) = 5`: DRAT auf vier Wegen (Entwickler) plus dritte, eigene Kodierung (ABNAHME-247); `vp` jetzt mathematisch begründet. Zusatzrechnung unten. | **B** (Grenzwert `p(3)`); explizite Schwelle offen |
| `vp`, `vpl` | richtig (Mathematik) | Kodierung in `run_sat.py` (§A1.2, Punkt 3) entspricht der begründeten Normalform; die Befunde für `q = 3` hängen nicht an `vpl` (`A/vp` allein reicht). | **B** |

## Zusatzrechnung: Schwelle für `p_n(3)`

Ziel: Den Schließlich-Quantor durch ein explizites `n_0` ersetzen (da `p_n` nicht steigt, genügt ein `n_0` mit „6 Farben unlösbar“). Skript [`r3r4_k3_pn.py`](../../scripts/fernziel/ideen/r3r4_k3_pn.py), Ausgabe [`ideen/r3r4_k3_pn.txt`](ideen/r3r4_k3_pn.txt): direkte Würfelkodierung, CaDiCaL, 2·10⁶ Konflikte je Instanz.

| `n` | Ergebnis | Zeit |
|---|---|---|
| 3, 4 | `p_n(3) = 9` (alle Lösungen nachgeprüft) | ≤ 2,2 s |
| 5, 6 | 6 Farben: offen (Budget) | je ≈ 62 s |

`n ≤ 4` ist erwartbar: Eine lineare Abbildung `F_3^4 → F_3^2`, deren Spalten paarweise unabhängig sind (die 4 Punkte von `PG(1,3)`), färbt jede 2-Fläche mit allen 9 Farben; allgemein `p_n(q) = q²` für `n ≤ q + 1`, `q` Primzahlpotenz. Ab `n = 5` ist der direkte Würfel ohne starke Symmetriebrechung im Budget nicht entscheidbar. **Befund:** Die Schwelle `n_0` bleibt offen (`5 ≤ n_0`, `5 ≤ p_5(3) ≤ 9`). Für `γ(3)` zählt nur der Grenzwert; weiterer Rechenaufwand lohnt nicht.

Die `vpl`-Kodierung in [`polychrom_sat.py`](../../scripts/fernziel/r3r4/polychrom_sat.py) (Funktion `canonical`, Z. 64 ff.) gelesen: Sie verlangt genau die von ChatGPT begründete Präfixform (Block der Farbe des leeren Worts, danach zusammenhängende Blöcke nicht steigender Größe).

## Folgen

- **Tafel/ANSAETZE:** „`p(3) = 5` unter K3 (C)“ wird „`p(3) = 5` (B; K3 gegengelesen, DRAT)“. Damit gilt `γ(3) ≤ 4/5` als bestmögliche Schranke **aus polychromatischen Färbungen**; über `γ(3)` selbst sagt das nichts (Färbungen sind Zerlegungen, Überdeckungen dürfen sich überlappen).
- Lieferungen bleiben unverändert; die Präzisierung des Gruppenlemmas steht nur hier und in der Tafel.
- Keine neue Aufgabe aus dieser Gegenlese.

## HANDOVER

```
HANDOVER
run: ABNAHME-K3-GEGENLESE (08.12.2026)
branch: claude/k3-gegenlese-1208
result: K3 (Wortmodell) B; p(3) = 5 B für den Grenzwert; Gruppenlemma präzisiert, folgenlos; vp/vpl B
evidence: Gegenlese ChatGPT + Prüfung Claude; Prämisse M_5(3) = 5 DRAT (4 Wege) + eigene Kodierung; Zusatzrechnung p_n(3)
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: Ramsey-Schwelle nicht explizit; DRAT-Beweise nicht selbst erneut geprüft
deviations: keine
next: P5 (IDEEN_R3R4_FERN) abnehmen; Gemini RS-Vorarbeiten abgleichen
```
