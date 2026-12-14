# Auftrag UEBERGANG-TQ: Übergangszone `t = q` auf der Diagonalen (`docs/fernziel/AUFTRAG_UEBERGANG_TQ.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code (Theorie; schwere Rechnungen an Subagenten), **ein Durchgang**. Ergebnis: `docs/fernziel/UEBERGANG_TQ.md`, Skripte unter `scripts/fernziel/uebergang/`. Branch + PR, Justus merged. Tafel nicht ändern.
- Anlass: Schritt 3 aus [`STRATEGIE_CHATGPT.md`](../STRATEGIE_CHATGPT.md) (abgenommen in [`STRATEGIE_ABNAHME_CLAUDE.md`](../STRATEGIE_ABNAHME_CLAUDE.md)). Die Ordnung `Θ(q^{t−1})` gilt für `k = t+2` erst ab `t ≥ 2q−2` (Lean A). Bei `t = q` (die ursprüngliche R3-Zelle, z. B. `CAN(4,6,4)`, `CAN(5,7,5)`) stehen B2 mit `(2 − o(1)) q^{t−2}` und die Rang-Konstruktion mit `(3 + O(1/q)) q^{t−1}` (`q = s+1`) gegeneinander: ein Faktor `q`.
- Pflichtlektüre nach `AGENTS.md` §1, dazu `FERNZIEL.md` (R2, R3), `R3_DIAGONALE.md`, `K3D_KOPPLUNG.md`, `IDEEN_FABLE.md` (RG, Zeugenfilter), `R2_LOCH_FABLE.md` (Methodengrenze M1) und `docs/manuskript/r3r4_manuskript.tex` (Theoreme B, C, offene Probleme).

## Frage

Für `t = q`, `k = q + 2` (zuerst auf `q = s + 1`): Gibt es (U) einen Mechanismus, der eine **allgemeine** Untergrenze `Δ ≥ ω(q^{t−2})` liefert, oder (O) einen Bau **außerhalb der vollen Rangklasse** (RG verbietet dort `o(q^{t−1})`) mit `Δ = o(q^{t−1})`? Hilfreich zur Orientierung: `δ_t = Δ(t,t+2,q)/q^t` ist in `t` nicht fallend (Symbolschnitt), also entscheidet die Frage, wie schnell `δ_t` zwischen `t = q` (B2: `δ_q ≥ 2(q−1)/(q³+q²+2) ≈ 2/q²`) und `t = 2q − 2` (`δ ≥ (q−1)/(2q²−q+1) ≈ 1/(2q)`) wächst.

## Gates (aus der Strategie, verbindlich)

1. Vor jeder Ausarbeitung genau benennen, welcher Schritt **nicht** schon in B2, D1/D2, K3D, TB-SDP oder R2-LOCH steckt; Ziel in `Δ` formulieren, nicht in einer Hilfsgröße.
2. **Zeugenfilter:** jede Schlüsselungleichung an echten Arrays prüfen (Rang-Arrays mit `r = 2`, Tabellen-Arrays `q ≤ 9` aus `ca_frame.csv`, Fusion/Lifts, soweit im Parameterbereich), über eine Familie von `q`, nicht nur kleine `q`; keine tautologische Probe. Eine Untergrenze muss mit der Rang-Obergrenze verträglich sein.
3. Kein großes SDP, kein Tabellensuchlauf ohne konkrete neue Nebenbedingung und vorab geschätzte Verbesserung. Rechnungen bitgenau reproduzierbar, keine Handkorrekturen.
4. **Ein** Ideen-/Zeugenfilter-Durchgang; Ausarbeitung nur für eine Idee, die den Filter besteht. Sonst Ergebnis „kein tragfähiger Mechanismus“ mit genauer Abgrenzung.

## Lieferung `UEBERGANG_TQ.md`

Tabelle der Ideen (Mechanismus, neuer Input, Urteil, Zeuge/Grenze, Skript); ggf. Ausarbeitung (Status C); Prüfliste für die Gegenlese; Empfehlung. Einträge in `RUN_LOG.md` und `STATUS.md` (unter 4000 Zeichen). Schluss mit HANDOVER-Block nach `RULES.md` §5.
