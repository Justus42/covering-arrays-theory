# Auftrag IDEEN: neue Ansätze für R1 und R2, beide Richtungen (`docs/fernziel/AUFTRAG_IDEEN.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Fable (Claude Code), ein Großauftrag; schwere Rechnungen an Opus/Sonnet-Subagenten.
- Ergebnis: `docs/fernziel/IDEEN_FABLE.md`, Skripte unter `scripts/fernziel/ideen/`. Branch + PR, Justus merged. Tafel (`FERNZIEL.md`) nicht ändern.
- Pflichtlektüre nach `AGENTS.md` §1, dazu [`docs/FELD.md`](../../FELD.md), `FERNZIEL.md` (R1, R2) und die dort verlinkten Methodengrenzen.
- Anlass: Die Untergrenzenwege in R1 (Momente/Streuung, paarminimal) und R2 (Parität, Lochschranke) sind an bewiesenen Methodengrenzen. Beide Male lag der Widerlegungszeuge in **unseren eigenen Konstruktionen** und wäre mit einer Stunde Rechnung früher sichtbar gewesen. Dieser Auftrag sucht neue Ideen und filtert sie zuerst an den Zeugen.

## Lage (Tafel, Stand 06.12.)

**R1** (`t = 3`, `k = q+2`, `q` ungerade): `Ω(q^{7/5})` (K3, B) gegen `O(q²)` auf `q = 2^h−1` (Fusion, `Δ ≤ 3q²+3q`), sonst `O(q^{5/2})` (LIN-2D) bzw. `O(q^{2,525})`.
**R2** (`t = q−1`, `k = q+2`): `(1−o(1)) q^{t−2}` (R2-K, B) gegen `(4+o(1)) q^{t−1}` auf `q = 2^h+1` (Rang, Lean A), sonst `q^{t−1/2}` (LIN-2D).

**Geschlossen (nicht wiederholen, außer mit ausdrücklich benanntem neuem Input):**
- R1: alles, was nur Projektionen auf ≤ 3 Spalten benutzt, auch mit lokaler Parität: höchstens Exponent `3/2` (fraktionaler Zeuge `d ≈ 4q^{3/2}`). Momentenziel (G)/`Z'_θ` für zeilen- und paarminimale Arrays falsch (G4, PZ, PQ). Wiederbelebung nur über Kardinalitäts-Optimalität oder G6.
- R1 oben: Fusion plus Streichen kommt für `k > 12` nicht unter `(q+1)³ − 2`; jeder Bau mit fast vollständigem RS-/OA-Kern auf `q+1` Spalten hat `Δ ≥ q(q−1)²/(q+1)`. `Δ = o(q²)` braucht einen Bau **ohne** solchen Kern.
- R2: Paritätsbilanz plus jede lineare oder konkave Lochschranke: höchstens `(2e+o(1)) q^{t−2}` (M1). Dreieckswörter (Konstante `1 → 3/2`) nur als Nachtrag, nicht Ziel.
- SDP nach Gijswijt–Polak auf 2-Flächen: Negativbefund (TB-SDP).

**Zeugen** (alle in Repo oder ca-tools): Fusion-Arrays `q = 2^h−1`; Rang-Arrays `q = s+1` (RA1, Lean); LIN-2D-Lifts; Tabellen-Arrays `q ≤ 9` (`ca_frame.csv`); die fraktionalen Zeugen der R1-Methodengrenzen.

## Phase 1: Ideen (breit)

8–12 Ansätze, beide Richtungen, beide Zellen. Je Idee höchstens eine halbe Seite: Zielzelle und Richtung; Mechanismus; **welcher Input neu ist** gegenüber der Liste „geschlossen“; was im besten Fall herauskäme (Exponent oder Konstante); Aufwand.
Anregungen, nicht bindend: Entropie/Shearer über alle Spalten; Polynom-, Nullstellensatz- oder Slice-Rang-Argumente (die besten Bauten sind Rang-Bauten); LP mit Projektionen auf 4+ Spalten; Kardinalitäts-Optimalität als Austauschargument; Container. Oben: R1-Bau ohne RS-Kern (algebraische Kurven höheren Grades, Hybride aus Zufall und Algebra); Fusion bzw. Rang auf weitere `q`; R2-Konstante 4. Auch die Gegenfrage ist zulässig: Ist in R1 `q²` die wahre Ordnung?

## Phase 2: Zeugenfilter (vor jeder Ausarbeitung)

- **Untergrenze:** Die Schlüsselungleichung der Idee in dem Regime, in dem sie benutzt würde, an den Zeugen nachrechnen, **über eine Familie von `q`** (Formel oder mindestens fünf Werte, nicht nur `q ≤ 7`). Lokale Ideen auch gegen die fraktionalen Zeugen. Die Probe darf nicht tautologisch sein (Lehre R1-G/R2-UNTEN): geprüft wird die Ungleichung selbst, nicht eine Umformung, die im kleinen Regime automatisch gilt.
- **Obergrenze:** Zeigen, an welcher Stelle der Bau die bekannte Konstruktionsgrenze umgeht; Kandidaten für kleine `q` tatsächlich bauen und mit ca-tools verifizieren.
- Urteil je Idee: **verworfen** (mit Zeuge bzw. Grenze), **überlebt**, **offen** (Probe nicht durchführbar, Grund).

## Phase 3: Ausarbeitung

Höchstens zwei Überlebende, möglichst eine je Richtung: bis zu einem Satz (Status C, Beweis ausgeschrieben) oder bis zu einem klaren Abbruch mit Zeuge.

## Regeln und Abbruch

- Alles Status C; kein Neuheitsanspruch, keine Literaturrecherche über das Repo hinaus.
- Rechnungen bitgenau reproduzierbar: Skript plus Ausgabe, keine Handkorrekturen in Ausgabedateien (Lehre R2-LOCH §6).
- Sterben in Phase 2 alle Ideen, ist das ein gültiges Ergebnis: Tabelle plus Empfehlung, Schluss.

## Lieferung `IDEEN_FABLE.md`

1. Tabelle aller Ideen: Zelle, Richtung, neuer Input, Urteil, Zeuge/Grenze, Skript.
2. Ausarbeitung der Überlebenden.
3. Prüfliste für die Gegenlese (welche Schritte, welche Rechnungen, welche Belegart beantragt).
4. Empfehlung: Was sollte als Nächstes wer (ChatGPT, Fable, Antigravity, Lean) tun?
