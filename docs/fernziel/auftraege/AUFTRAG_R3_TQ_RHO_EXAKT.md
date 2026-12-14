# Auftrag A3 (Claude Code): exaktes lokales Minimum `ρ_q` für `q = 4, 5, 6` (`docs/fernziel/AUFTRAG_R3_TQ_RHO_EXAKT.md`)

- **Datum:** 08.12.2026. Auftraggeber: Claude (Orchestrator R3/R4), Freigabe Justus 08.12. Ausführung: **Claude Code (Opus)**, eine Sitzung, höchstens **3 h**. Abnahme: Claude (Orchestrator-Chat).
- **Art:** Rechnung mit Zertifikat, **keine neuen Beweise**.
- **Vorher lesen:** `AGENTS.md`, `RULES.md` §4–§6; [`R3_TQ_A2B2_ABNAHME_CLAUDE.md`](../R3_TQ_A2B2_ABNAHME_CLAUDE.md); [`R3_TQ_M3_KONSTANTE_CHATGPT.md`](../R3_TQ_M3_KONSTANTE_CHATGPT.md) §2 (Formel M6); als Referenz für die lokalen Größen [`r3r4_tq_m3_abnahme.py`](../../../scripts/fernziel/ideen/r3r4_tq_m3_abnahme.py) (`stats`).
- **Ablauf:** Branch und PR gegen `main`, nicht mergen. `verifiers/` nur lesen. Nichts nach außen: kein Issue und kein PR bei ca-tools.

## Ziel (eines)

Bestimme für `q = 4, 5, 6` das exakte lokale Minimum

`ρ_q = min { (Z_S + (3q/n) T_S) / (qk) : S ⊆ [q]^3, alle 3q Ebenen getroffen, k = |S| − q ≥ 1 }`, mit `n = q + 2`.

Gefordert ist ein Zertifikat, also ein bewiesenes Optimum, nicht nur eine Suche. Jedes zertifizierte `ρ_q` geht über die Formel M6 direkt in neue Untergrenzen für `Δ(q, q+2, q)` ein:
- `Γ = θ_q · ρ_q/3 + 2/(q+1)` mit `θ_q = 1 − 2q/(q+1)²`;
- `d ≥ ⌈(q−1) q^q / (qJ(1 − Γ) + q + 1)⌉` mit `J = C(q+2, 2)`;
- `CAN(q, q+2, q) ≥ q^q + d`.

Stand heute ist `ρ_q ≥ (1 − q^{−2})/2`. Bei `ρ_q = 1` würden die Böden steigen: `q = 5` von 3321 auf 3372, `q = 6` von 48848 auf 49410.

## Modell (Vorschlag; Abweichungen im Bericht begründen)

Mit `e = 0` gelten `Z_S = 3qk − X_S` und `X_S = Σ_{w ∉ S} C(D_S(w), 2)`. Dabei ist `D_S(w)` die Zahl der belegten Achsgeraden durch `w`, und `T_S` zählt die `w ∉ S` mit `D_S(w) = 3`. Als MILP:
- `x_c ∈ {0,1}` je Zelle;
- `ℓ_g ∈ {0,1}` je Gerade, mit `ℓ_g ≥ x_c` für alle `c ∈ g` und `ℓ_g ≤ Σ_{c∈g} x_c`;
- `y_w^{ij} ≤ ℓ_{g_i(w)}`, `y_w^{ij} ≤ ℓ_{g_j(w)}`, `y_w^{ij} ≤ 1 − x_w`;
- `t_w ≥ ℓ_1 + ℓ_2 + ℓ_3 − 2 − 3x_w`, `t_w ≥ 0`;
- jede Ebene: `Σ x ≥ 1`;
- `Σ x ≥ q + 1`.

Für ein Ziel `ρ* = a/b` minimiere ganzzahlig skaliert `b·[n(3qk − X) + 3qT] − a·nqk`. Ist das bewiesene Optimum `≥ 0`, dann gilt `ρ_q ≥ ρ*`.

Exaktes `ρ_q` über Dinkelbach: Starte mit `ρ* = ρ(S_2) = 1`; jede Lösung mit negativem Wert liefert ein kleineres `ρ(S)` als neues `ρ*`. Löser: OR-Tools CP-SAT und/oder HiGHS (pip). Symmetriebrechung nur über Wertpermutationen je Achse und Achsenvertauschungen, jede Reduktion begründet.

## Gate 0 (besteht eines nicht: kein Hauptlauf)

- **(a) Modelltreue:** Für 1.000 zufällige lochfreie `S` (`q = 4, 5`) und für `S_0`, `S_1`, `S_2`, Muster (6) und `S_3(q)` müssen `X`, `T` und `Z` aus dem Modell (mit `x` fest gesetzt) mit einem unabhängigen Zählskript übereinstimmen.
- **(b) Positivkontrolle `q = 3`:** `ρ_3` aus dem MILP muss gleich einer vollständigen Aufzählung aller `2^27` Teilmengen sein (in C oder mit numpy-Bitoperationen). Bekannt ist `ρ_3 ≤ 14/15`.
- **(c) Bekannte Werte:** `ρ(S_2) = 1` und `ρ(S_3(q)) = 1 + (q−4)/(q(q+2))`, nachgezählt.

## Hauptlauf

1. `q = 4`, dann `q = 5`, dann `q = 6`, je bis zum Zertifikat:
   - Optimum `≥ 0` bei `ρ* = ρ_q` und `< 0` bei jedem größeren Wert, also Gleichheit, weil der Minimierer erreicht wird;
   - für das letzte `ρ*` mit beiden Lösern bestätigt, oder mit einem Löser plus Nachzählung des Minimierers.
2. **Zeitlimit bei `q = 6`:** Liefere die größte zertifizierte Untergrenze per Bisektion über `ρ*`, mit bewiesener Schranke des Lösers, und den besten Zeugen. Eine zertifizierte Untergrenze ist dann das Ergebnis, ohne Gleichheit.
3. **Nur im Restbudget:** `q = 7`.

## Lieferung

- Skripte unter `scripts/fernziel/rho_exakt/`, reproduzierbar, Ausgaben mit SHA-256.
- Detaildokument `docs/fernziel/R3_TQ_RHO_EXAKT.md` mit allen Pflichtfeldern aus `AGENTS.md` §2. Belegart je `q`: „zertifiziert exakt“, „zertifizierte Untergrenze“ oder „nicht gelaufen“. Dazu:
  - eine Tabelle mit `q`, `ρ_q` (Bruch), Minimierer (Punktliste), `k`, `T`, `r_S`, Struktur in einem Satz (`S_2`-artig?);
  - die neue Schranke `Δ ≥` und `CAN ≥` nach M6;
  - einen Vergleich mit 196 / 2192 und mit den ca-tools-Böden aus [`BODEN_ABGLEICH`](../boden/BODEN_ABGLEICH.md).
- RUN_LOG-Kurzzeile (höchstens 300 Zeichen), ANSAETZE-Zeile `TQ-RHO-EXAKT`, `STATUS.md` (höchstens 4.000 Zeichen), Schlussbericht mit HANDOVER-Block nach `RULES.md` §5.

## Abbruch

- Gate 0 nicht bestanden: melden, kein Hauptlauf.
- Zeitlimit: „nicht gelaufen“ für offene `q`; nur zertifizierte Schranken melden, keine Suchwerte als Schranke.
