# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-20.md`)

Stand: 20.12.2026, nachmittags. Geschrieben vom Orchestrator-Chat (Claude) am Ende eines langen Chats.

- Nachfolger von [`UEBERGABE_R3R4_2026-12-14b.md`](UEBERGABE_R3R4_2026-12-14b.md). Dessen §0 gilt weiter, soweit hier nichts anderes steht.
- Alle Urteile ab Nr. 171: [`fernziel/R3_TQ_ABNAHME_2_CLAUDE.md`](fernziel/R3_TQ_ABNAHME_2_CLAUDE.md), derzeit Nachtrag 39–116. Bei Widerspruch gilt der spätere Nachtrag. Register: [`THEOREMS.md`](THEOREMS.md); Läufe: [`RUN_LOG.md`](RUN_LOG.md).

## 0. Arbeitsregeln (Stand 20.12.)

- **PRs:** Jede Lieferung kommt auf einen frischen Branch von `main` mit eigenem PR. Nach dem Nennen eines PR wird nichts mehr auf dessen Branch gepusht. Ist eine Lieferung noch offen, wird auf ihrem Branch gestapelt, der neue PR „enthält #…“, und Justus mergt nur den neuen.
- **Gegenlese** immer über Kreuz zwischen den Modellfamilien: Claude (Opus, Fable), GPT (Dot, Astra) und Gemini (Helium, Neon). Sie wird gebündelt am Abschnittsende beauftragt und ist zweiteilig: Teil 1 das Urteil, vollständig; Teil 2 „Was sich ergibt“ mit höchstens drei vermuteten Punkten. Eine Weiterentwicklung durch den Gegenleser (z. B. Dots K5 zu Nr. 305) bleibt C, bis jemand anderes sie gegenliest.
- **Modelle:**
  - **Dot:** ChatGPT-Chat, liefert `.md`-Uploads. Er läuft außerhalb des gemeinsamen ChatGPT/Codex-Limits und ist derzeit das Arbeitspferd.
  - **Astra:** Codex, Stufe medium. Nur für neue Ansätze; derzeit im Nutzungslimit.
  - **Gemini 4 Helium,** Reasoning high: Standard in Antigravity.
  - **Gemini 4 Neon:** für harte Brocken, mit eng gefasstem Auftrag. Neon hat Nr. 305 und 307 gut geliefert.
  - **Fable:** sparsam einsetzen, mit offenem Auftrag.
  - **Opus** (Claude Code): für Rechnungen und Gegenlesen.
  - Antigravity und Claude Code schreiben ihre Datei selbst und öffnen einen PR. Dots Uploads legt der Orchestrator mit Prüfer unter `scripts/fernziel/<thema>/` ab.
- **STATUS.md** bleibt unter 4000 Zeichen.
- **Fokus** liegt auf Lemma Z. Die Obergrenzen-Seite ruht, siehe §1. Die ca-tools-Einreichung bleibt gebündelt und wird später neu überlegt.

## 1. Kurzstand

**Diagonale `t = q`, `k = q + 2`.**

| q | Untergrenze (B) | Obergrenze |
|---|---|---|
| 4 | 294 (blinde Ecken, Nr. 277) | 328 (Projekt), Katalog 340 |
| 5 | 3459 (Nr. 278) | 4250 (Coset-Lift) |
| 6 | 50191 (Nr. 279) | 70761 |

Für die Obergrenzen gilt: Die Bahnsuche (Nachtrag 104) kam nur auf 4550. Die Nachoptimierung des 4250ers (Nachtrag 105) war ohne Erfolg, das Array hat 0 Don't-cares und eine Automorphismengruppe der Ordnung 125.

**Lemma Z** (`CAN(q, q+2, q) − q^q = ω(q^{q−2})`), geradeneinfacher Fall. Die Reduktionskette sieht so aus:

| Schritt | Aussage | Nr. | Belegart |
|---|---|---|---|
| Teilkern | `(q²−1)h + 2q²d ≥ (q−1)B` | 283 | B |
| Schichten | Im Fenster gibt es `≥ (½−o(1))q` Schichten mit `M_λ ≥ qc_λ/(8C)`. Lemma Z folgt aus `M_λ = o(qc_λ)`. | 285 | B |
| Lineare Zeugen | alle getesteten linearen und affinen Modelle ausgeschlossen | 292–294, 296, 297 | B |
| Schichtstabilität | `M ≤ τ ≤ c + h_ab + ((q−1)/2)B + Σp_ij` | 299 | B |
| B-Term | Streifen mit `min B ~ c` bei `M = o(qc)`. `B = o(c)` ist also nicht notwendig. | 300, 301 | B / C |
| Naben-Dichotomie R′ | Für nabenarme Arrays genügt (St): `M < κq²c` bei `μQ/q² ≤ c ≤ KQ/q²`. | 302 | B |
| Kleine Defekte | Dichotomie `M ≤ c` oder `M ≥ ⌊q/2⌋`; Reduktion auf reine Mehrfachphantome; Box-Ausschluss | 305 (Satz 4 in der Fassung K5) | B |
| (St)-Packung | Für festes `c` gilt `M = O(q^{3/2})`. Bei Zentrenabstand `≥ 4` gilt `M ≤ qc` (unter Korrekturmultiset). | 307 | B |
| Nabenarmut | Schnittbudget über den Ankertransport; Nahpaarmasse; Kugelloch-Hindernis | 303, 304, 306 | C (306: B) |

## 2. Wo es hängt

1. **(St) im Fenster `c ~ Q/q²`** (Nr. 307 §6.2). Ohne Korrekturmultiset ist makroskopische Perkolation von `S △ C_0` mit Radius `> 0,417q` nicht ausgeschlossen. Mit Korrekturmultiset liegt die erzwungene Abstand-3-Clusterung genau auf Zufallsdichte. Auch für kleines `K` reicht sie nicht zum Ausschluss (Nachtrag 114, K5), und über Nr. 302 ist kleines `K` nicht erreichbar.
2. **Nabenarmut** (Nr. 304, 306). Sie hängt an der Nahpaarmasse `D_2–D_4` und am Trefferanteil `η`. Viele Kugellöcher (`H_0 = ω(B/√q)`) würden den Weg über `D_*` sprengen. Die Linie ruht, bis (St) geklärt ist.
3. **Satz 4 aus Nr. 305** hat eine Lücke (K4). Dots Reparatur K5 trägt (Nachtrag 115), der Punkt ist erledigt: Unter (G) gilt `M ≤ c`. Für festes `c` bleiben nur nicht-gruppenaffine Scheiben offen.
4. **Nicht geradeneinfacher Fall:** Er ist in R′ nicht ausgeführt.

Einschätzung: Seit Nr. 298 hat jeder Lauf korrekt geliefert, aber jeder hat die Frage verschoben statt geschlossen. Der echte Fortschritt des Tages: Das Ziel wurde von `o(qc)` auf einen festen Bruchteil abgeschwächt (Nr. 302), und die lokale Seite von (St) ist geklärt (Nr. 305, 307).

## 3. Laufend bei Übergabe

- **Dot:** Gegenlese von Nr. 307 ist zurück und abgenommen (Nachtrag 114): alle Sätze B. Die Abstand-3-Clusterung deutet nicht auf (St) als falsch hin, ein kleineres `K` umgeht die Lücke nicht.
- **Gemini 4 Helium:** Gegenlese von Nr. 306 und K5 ist zurück und abgenommen (Nachtrag 115): beide B. Der Weg zur Nabenarmut über `D_*` ist praktisch aus.
- **Fable:** offene Hebelsuche zu Lemma Z ist zurück (Nachtrag 116): Abbruchfall, kein Hebel. Die Teilfrage (B-T) ist mit Ja beantwortet (Nr. 310), der Bias-Weg ist damit zu.

**Entscheidung Justus (20.12., abends):** Die Fernziele laufen weiter, Lemma Z wird **nicht** geparkt. Die offenen C-Nummern 301, 303, 304, 308–310 werden einmal gebündelt gegengelesen ([Auftrag](fernziel/auftraege/AUFTRAG_GEMINI_ABSCHLUSS_GEGENLESE_LEMMA_Z_12-20.md)). (St) wird nicht erneut direkt beauftragt.
