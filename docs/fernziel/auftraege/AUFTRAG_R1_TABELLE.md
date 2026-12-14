# Auftrag R1-TABELLE: beste bewiesene Untergrenze für kleine `q` (`docs/fernziel/AUFTRAG_R1_TABELLE.md`)

- Datum 06.12.2026. Auftraggeber und Abnahme: Claude (Opus), Prüfer R1. Ausführung: Claude Code (Cloud) oder Fable, ein Durchgang. Runde R1, Punkt 1 ([Übergabe](../../UEBERGABE_R1_2026-12-06.md) §3).
- Branch `claude/r1-tabelle-<kürzel>`, PR gegen `main`, Justus merged. Keine Meldung nach außen (`RULES.md`, „Meldung nach außen“).
- Ergebnis: `docs/fernziel/R1_TABELLE.md`, `data/r1_untergrenzen.csv`, Code unter `scripts/r1_tabelle/` (nur Python-Standardbibliothek, `fractions.Fraction`, keine Gleitkommaentscheidung).

## Ziel

Für jedes ungerade `q` mit `7 ≤ q ≤ 101` die größte untere Schranke `Δ(3, q+2, q) ≥ d(q)`, die aus den **abgenommenen** R1-Ungleichungen (Belegart A oder B) folgt, und der Vergleich mit `chrispbsmolen/ca-tools`, `table/lower_bounds.csv` am aktuellen Commit (bisher R15 = CKRS Thm. 8.1: 11 für `q = 7, 9`, sonst 12).

## Schranken (je eine Spalte)

| ID | Schranke | Beleg | Quelle |
|---|---|---|---|
| S0 | CKRS Thm. 8.1 (Tabellenwert) | Literatur | `lower_bounds.csv`, Commit notieren |
| S1 | `D(q) = min{2q, ⌈q²(q−1)L/(C(q+1,3) − L)⌉}`, `L = ⌈q/4⌉` | B | [`R1_CKRS_UNGERADE_SEKANTEN.md`](../R1_CKRS_UNGERADE_SEKANTEN.md) §4–§5 |
| S2 | `2q`, nur wo Bruck–Ryser eine projektive Ebene der Ordnung `q` ausschließt (`q ≡ 1 mod 4`, keine Summe zweier Quadrate) | B | [`R1_KOPPLUNG_SUPERLINEAR.md`](../R1_KOPPLUNG_SUPERLINEAR.md) §1 |
| S3 | K1-fin | B | ebd. §5, §8.1 |
| S4 | K3-fin, Schwelle `b` frei optimiert | A (oct #67) | ebd. §7.3; [`K3_STUFE_B_LEAN_ABNAHME_CLAUDE.md`](../K3_STUFE_B_LEAN_ABNAHME_CLAUDE.md) |
| S5 | **K-Kette:** (4.1), (W) = (7.1), (M7), Budgets (2.5), (7.3) mit den **exakten** Konstanten bei diesem `q` (nicht den Vereinfachungen aus §5.3, die erst ab `q ≥ 101` gelten), affine Mittelung (M8), (M9), (M11); `b` frei. `d` gilt als ausgeschlossen, wenn die wurzelfreie Form von `a + g < 1` exakt rational gezeigt ist (wie in `K4Chain.lean`: rationale `α, γ` mit `a⁴ < α⁴`, `g² < γ²`, `α + γ < 1`) | Eingänge A/B, Auswertung Rechnung | [`R1_EXPONENT_32_CHATGPT.md`](../R1_EXPONENT_32_CHATGPT.md) §5.1–§5.3, [Gegenlese](../R1_EXPONENT_32_GEGENLESE_CLAUDE.md) |
| S6 | Unterzertifikat `L` von `d_M` aus Stufe 2 (nur `q = 7, 9, 13, 21, 31, 51, 71, 101`) | **C**, nur zur Information, zählt nicht | ebd. §4.3 |

Zu jedem `d` gilt: Eine Schranke „schließt `d` aus“ heißt, die Ungleichungskette ist für `N = q³ + d` verletzt. `d(q)` ist das kleinste nicht ausgeschlossene `d`. Für S4 und S5 ist das Ausschließen in `d` monoton zu belegen oder für jedes `d` bis zum Ergebnis einzeln zu prüfen.

## Vorhersage (Vorab-Prüfregel)

S1 dominiert bis etwa `q ≈ 25`, danach S3 bis S5 (K1-fin: 49 bei `q = 31`, 229 bei `q = 101`). Bei `q = 101` muss S5 mindestens 339 liefern, denn K4-fin gibt `9d² > q³`, also `d ≥ ⌈101^{3/2}/3⌉ = 339`. Erwartet wird, dass jedes `q ≥ 9` über dem Tabellenwert 12 liegt.

## Kontrollen (Pflicht)

- **Positiv:** S1 reproduziert 17, 23, 41 bei `q = 9, 13, 25`; S3 reproduziert die Spalte K1-fin in R1_KOPPLUNG §8.1; S5 ergibt bei `q = 101` mindestens 339. Weicht eines ab: Lauf ungültig, Fehler suchen.
- **Gegen oben:** jede Schranke kleiner als `Δ` der Tabelle (`table/ca_frame.csv`, z. B. 127 bei `q = 7`, 216 bei `q = 9`); S4 und S5 höchstens gleich dem Oberzertifikat `U` von `d_M` aus R1_EXPONENT_32 §4.3 (sonst widerspricht die Rechnung dem fraktionalen Profilmodell, also Fehler).
- **Zweitimplementierung:** S1 und S5 in einer getrennt geschriebenen zweiten Datei; beide Ausgaben identisch.

## Ausgabe

Tabelle `q | S0 | S1 … S5 | max(S1–S5) | maßgebliche Schranke | CAN-Untergrenze q³ + max | Obergrenze Tabelle | S6`. Dazu ein Satz je Spalte, welche Belegart sie trägt. Am Ende Schlussbericht mit `HANDOVER`-Block (`RULES.md` §5), `decision_question`: welche Zeilen Justus als Untergrenzen bei ca-tools melden lassen will (nur Vorschlag; Meldung nach außen braucht seine Freigabe je Paket).

## Regeln

- Nur S1–S5 zählen. Nichts aus S6 oder aus nicht abgenommenen Herleitungen in die Spalte „max“.
- Keine neue Mathematik in diesem Auftrag. Wer eine bessere Ungleichung sieht, notiert sie als Hinweis (C).
- `docs/RUN_LOG.md` (Kurzzeile) und `STATUS.md` im selben PR; `ANSAETZE.md` Zeile `R1-RUNDE` aktualisieren.
