# Auftrag (Claude Code, Opus): NACHOPT-464 — wie weit lässt sich `CA(328; 4, 6, 4)` verkleinern?

**Ziel (eines):** Messen, wie groß die Lücke zwischen unserer Untergrenze `CAN(4,6,4) ≥ 285` (A3/M6) und der besten erreichbaren Obergrenze ist. Ausgang: das Tabellenarray mit 328 Zeilen (ca-tools, abgeleitete Frame-Stufe; Colbourn-Tabelle 340).

**Rahmen.** Repo `Justus42/covering-arrays-theory`, Branch von `main`, ein PR, Justus merged. Ein Durchgang. Zuerst `AGENTS.md`, `RULES.md`, `STATUS.md` lesen. `verifiers/` nur lesen. 4 Kerne. Gesamtbudget **höchstens 3 h Wandzeit**. **Nichts einreichen, nichts nach außen melden** (auch nicht bei einem Rekord; das entscheidet Justus später).

**Lesebasis:** `docs/fernziel/luecken/LUECKEN.md` (Zelle `(4,6,4)`), `docs/fernziel/messung/KORANG4_SUCHE.md` (frühere Suchen bei `q = 4`), ca-tools (`https://github.com/chrispbsmolen/ca-tools`, nur lesen) für das 328er-Array und für Vorbilder der Nachoptimierung (PR #214 Bai XunDi „post-optimisation of table arrays“, PR #179/#191 Tabu-Reparatur van der Galien).

## Gate 0 (höchstens 30 min, sonst Stopp mit Bericht)

1. Das 328er-Array beschaffen und mit beiden Verifiern als `CA(328; 4, 6, 4)` bestätigen.
2. Positivkontrolle: Das eigene Verfahren reproduziert an einem Fall aus PR #214 (Ausgangsarray und Ergebnis aus ca-tools) die dort erreichte Verkleinerung oder kommt ihr auf höchstens 1 Zeile nahe.

## Lauf

- Verfahren frei, dokumentieren: Nachoptimierung nach Nayeri–Colbourn–Konjevod (freie Einträge markieren, Zeilen streichen, Neubelegung), Tabu- oder Annealing-Reparatur bei festem `N`, gern zusätzlich CP-SAT für kleine Reparaturfenster.
- Schrittweise `N = 327, 326, …` bis zur Zeitgrenze; je Stufe Zeit und Bestwert (`unc`) protokollieren.
- Ein gefundenes Array erst nach bestandener Dual-Verifikation werten (beide Verifier, SHA-256, Log nach `results/`, AGENTS.md §2).

## Bericht

- `docs/fernziel/messung/NACHOPT_464.md` mit Pflichtfeldern nach AGENTS.md §2, CSV je `N` (Status, Zeit, bestes `unc`).
- Ergebnis als Lücke: kleinstes verifiziertes `N`, Abstand zu 285, Belegart ehrlich (heuristisch erfolglos unter `N` heißt nichts über die Existenz).
- Strukturnotiz zum besten Array (Zahl voller Flächen, schwere Flächen je Orientierung), weil es als Messobjekt für Lemma Z dient.
- RUN_LOG-Kurzzeile, STATUS (unter 4.000 Zeichen), Verifier-Gates, HANDOVER nach RULES §5.
