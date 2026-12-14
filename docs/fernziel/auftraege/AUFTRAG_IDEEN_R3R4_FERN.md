# Auftrag IDEEN-FERN (P5): neue Ansätze für `t = q` und für alle Alphabete (`docs/fernziel/AUFTRAG_IDEEN_R3R4_FERN.md`)

- **Datum:** 08.12.2026. Auftraggeber und Abnahme: Claude (Orchestrator R3/R4), Freigabe Justus 08.12. Ausführung: **Claude Code**, eine Sitzung, stärkstes verfügbares Modell; Rechnungen dürfen an Subagenten gehen.
- **Ergebnis:** `docs/fernziel/IDEEN_R3R4_FERN.md`, Skripte unter `scripts/fernziel/fern/`, Ausgaben unter `docs/fernziel/fern/`. Branch + PR, nicht mergen. Tafel (`FERNZIEL.md`) nicht ändern.
- **Pflichtlektüre:** `AGENTS.md` §1; [`FERNZIEL.md`](../FERNZIEL.md) R2–R4; [`R3_ABNAHME_CLAUDE_2026-12-08.md`](../R3_ABNAHME_CLAUDE_2026-12-08.md); [`R3R4_RECHNUNG_ABNAHME_CLAUDE.md`](../R3R4_RECHNUNG_ABNAHME_CLAUDE.md); [`GEMINI_R3R4_LITERATUR_ABGLEICH_CLAUDE.md`](../GEMINI_R3R4_LITERATUR_ABGLEICH_CLAUDE.md); [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](../IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §3.2 und Nachtrag C7; [`UEBERGANG_TQ.md`](../UEBERGANG_TQ.md) (Gates und Negativkontrollen); [`R3_DIAGONALE.md`](../R3_DIAGONALE.md) D9–D13; [`K3D_KOPPLUNG.md`](../K3D_KOPPLUNG.md) §5.
- **Anlass:** Die sicheren Schritte sind getan (Abnahmen vom 08.12.). Offen sind die drei Fragen, an denen jede bekannte Methode endet. Justus will ausdrücklich Fernschüsse; die Einreichung wartet.

## Lage (`k = t + 2`, Überschuss `Δ = CAN − q^t` in Einheiten `q^{t−1}`, `q = s + 1`)

| | untere Schranke | obere Schranke |
|---|---|---|
| alle Arrays, `t ≥ 2q − 2` | `1/2` (A), `121/120` asymptotisch (B) | 3 (Rang, A) |
| alle Arrays, `t = q` | nur `2/q` (B2), also Exponent `t − 2` | 3 |
| Rang-Klasse, jedes `t ≥ 2` | 2 (K4, B) | 2 für `t ≤ q − 2` (RS-RATIONAL, B), sonst 3 |
| `q` ohne nahe Primzahlpotenz | wie oben | `(2g + 3)`, `g` = Abstand; fast alle `q`: `q^{−0,95}` statt `1/q` |

## Drei Zielfragen

- **Z1 (`t = q`, alle Arrays):** eine Untergrenze `ω(q^{t−2})` für `CAN(q, q+2, q) − q^q`, oder ein präzises Hindernis.
- **Z2 (Lücke 1 gegen 2 bis 3):** entweder ein Bau außerhalb der Rang-Klasse mit Konstante unter 2 (die Klasse selbst kann es nicht, K4), oder eine Untergrenze für alle Arrays über `121/120`, oder ein Bau mit Konstante unter 3 für `t ≥ q`.
- **Z3 (alle Alphabete):** ein Bau mit `γ(q) = O(1/q)` ohne Bedingung an `q − 1`; Zwischenziel: eine Folge von `q` mit unbeschränkt wachsendem Abstand zur nächsten Primzahlpotenz.

## Geschlossen (nicht wiederholen, außer mit ausdrücklich benanntem neuem Input)

- Untergrenzen: Summieren der B2-Schnittungleichungen; lineare oder konkave Lochbudgets (R2-LOCH); Kreuzungsrechnung allein (Gegenprofil `δ = 2/q`, D12–D13); Kopplung bis Dimension 3 (K3D: nur `121/120`); 3-Punkt-SDP (TB-SDP); die sieben gefilterten Ideen in `UEBERGANG_TQ.md`.
- Obergrenzen: Summenfasern und jede permutationsinvariante Menge (`γ ≥ (q−1)/(q+1)`, D8); Fusion, Trunkierung, Produktalphabete, Ringe `Z/m`, `PG(d−1, s)` mit `d ≥ 3` (Gemini-Liste, ungeprüft, aber plausibel); Ausdünnen zufälliger Rang-Arrays (bewiesen wirkungslos); alles innerhalb der Rang-Klasse unter 2.
- Färbungen: `p(3) = 5` im Wortmodell; Gruppen bis Ordnung 60 für `q ≤ 7` nie über `q(q+1)/2`; binär ist die Trennung von Färbungszahl und Trefferdichte bewiesen (Ellis–Ivan–Leader, Alon).
- Polynommethode (Rédei, Stepanov, Resultanten): braucht eine gemeinsame Geometrie der Projektionen; für nichtlineare Arrays nichts bekannt.

## Vorüberlegungen des Auftraggebers (alle D, gehören zur Prüfaufgabe)

1. **K4 gilt für jedes Array.** Für eine Treffermenge `A` aller 2-Flächen und Spalten `j ≠ k` sei `L_j` die Menge der vollen Geraden von `A` in Richtung `j`. Dann `|A| − q^t ≥ (q−1)(|π_F(L_j)| + |π_F(L_k)|)`, `F = [n] ∖ {j, k}`. In der Rang-Klasse erzwingt die Bauart `|π_F(L_j)| ≥ q^{t−2}`. Für beliebige Arrays kann `L_j` leer sein; das B2-Extremalprofil bei `t = q` besteht aber gerade aus vollen Geraden. Frage zu Z1: Gibt es eine Dichotomie „viele volle Geraden (dann K4-Zählung) oder wenige (dann müssen die Kugelüberlappungen aus Paaren im Abstand 2 kommen, die je nur eine Fläche doppelt belegen)“, die quantitativ mehr gibt als B2?
2. **Zu Z3:** Die Rang-Bauart hängt an Modularität (zwei Geraden in einem dreidimensionalen Quotienten treffen sich in einem Punkt beider Symbolgeraden); jeder Zusatzbuchstabe kostet `2/q` (Schichtung; die Trefferdichte `(1 + γ(q))/q²` fällt monoton in `q`). Ein Ansatz muss sagen, wie er diese `2/q` vermeidet.
3. **Zu Z2/Z3, Gruppenfärbungen:** Für `S·b·S = G` haben Links- und Rechtsquotienten von `S` dieselbe Verteilung auf Konjugiertenklassen; im Mittel über `b` gibt es mindestens `(q² − q)²/(|G| − 1)` geordnete Kollisionen. `|G| ≥ c q²` mit `c > 1/2` verlangt daher für typische `b` Fasern der Vielfachheit `≥ 1/(c(1−c))`. Lässt sich daraus `|G| ≤ (1/2 + o(1)) q²` beweisen, oder zeigt es, welche Struktur ein Gegenbeispiel haben muss?
4. **Zu Z2, `t ≥ q` in der Rang-Klasse:** RS-RATIONAL endet bei `n = s + 1`; Kurven mit mehr rationalen Punkten (elliptisch bis `s + 1 + 2√s`) erreichen `t ≥ q`, aber ChatGPT erwartet dort eher 3 als 2 (`R3_RS_RATIONAL.md` §3 D2).
5. **C7 (Rédei–Stepanov):** nur mit dem zweistufigen Zeugenfilter aus der Bewertung (erst Rang-Klasse, dann Negativkontrolle an Tabellen-Arrays).

## Phase 1: Ideen

8–12 Ansätze, mindestens zwei je Zielfrage. Je Idee höchstens eine halbe Seite: Zielfrage; Mechanismus; **welcher Input neu ist** gegenüber „Geschlossen“; was im besten Fall herauskäme (Exponent oder Konstante, mit Bereich: gemeinsamer oder iterierter Grenzübergang); kleinster exakter Prüffall mit Vorhersage.

## Phase 2: Zeugenfilter (vor jeder Ausarbeitung)

- **Untergrenzen:** die Schlüsselungleichung an echten Arrays nachrechnen: RS-RATIONAL (`r3r4_rs_rational.py`), zufällige Rang-Arrays, die besten Arrays aus `docs/fernziel/r3r4/b2/`, Tabellen-Arrays aus ca-tools (`(4,6,4)`, `(5,7,5)`), dazu das fraktionale Gegenprofil `δ = 2/q`. Eine Ungleichung, die ein echtes Array verletzt, ist falsch; eine, die das Gegenprofil erfüllt, gibt nichts über B2.
- **Obergrenzen:** kleinsten Fall wirklich bauen und mit `ca_verify` und `verify_independent.py` prüfen; Größe gegen die Vorhersage und gegen K4, RS-RATIONAL und die Tabelle.
- Urteil je Idee: **verworfen** (mit Zeuge oder Grenze), **überlebt**, **offen** (Probe nicht durchführbar, Grund). Je Probe höchstens 30 min Rechenzeit.

## Phase 3: Ausarbeitung

Höchstens zwei Überlebende: bis zu einem Satz mit ausgeschriebenem Beweis (Status C) oder bis zu einem klaren Abbruch mit Zeuge.

## Regeln und Abbruch

- Alles Status C oder D; kein Neuheitsanspruch; keine Literaturrecherche über das Repo hinaus; keine Meldung nach außen.
- Negative Befunde an kleinen Fällen sind Befunde für diese Fälle, keine Methodengrenzen (Regel aus `AUFTRAG_R3R4_RECHNUNG.md`).
- Rechnungen reproduzierbar (Skript plus Ausgabe); Läufe nach `AGENTS.md` §2 in `docs/RUN_LOG.md`; Zeile `IDEEN-FERN` in `docs/ANSAETZE.md`; `STATUS.md` höchstens 4.000 Zeichen.
- Budget: eine Sitzung, höchstens 4 h Wandzeit. Sterben in Phase 2 alle Ideen, ist das ein gültiges Ergebnis: Tabelle, Empfehlung, Schluss.
- Schlussbericht mit `HANDOVER` (RULES §5).
