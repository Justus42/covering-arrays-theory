# Auftrag (Claude Code, Opus): SDP-RESTMENGE — sieht eine Drei-Punkt-SDP mehr als die LP?

**Ziel (eines):** Für die Restmenge `M(Λ)` bei `q = 5` (danach `q = 7`) die Drei-Punkt-SDP-Schranke berechnen und mit der LP-Schranke und dem wahren Wert vergleichen. Die Antwort entscheidet, ob die Korang-Leiter mit SDP-Methoden wieder auflebt.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, Branch von `main`, ein PR, Justus merged. Ein Durchgang. Zuerst `AGENTS.md`, `RULES.md`, `STATUS.md` lesen. `verifiers/` nur lesen. Cloud-Sitzung mit 4 Kernen. Gesamtbudget **höchstens 3 h Wandzeit**.

**Lesebasis:** `docs/fernziel/R3_TQ_RESTMENGE_CHATGPT.md` (Lagen FC, FD, zufällig; Zeugen; projektive Delsarte-LP), `docs/fernziel/R3_TQ_RESTMENGE_SCHRANKE_ABNAHME_CLAUDE.md`, `scripts/fernziel/ideen/abnahme_restmenge_check.py` (Körper, `K`, `q = 5` FC, ILP), `docs/fernziel/TB_SDP.md` und `scripts/fernziel/tb_sdp/` (Löser-Erfahrung: Clarabel, Gegenprobe SCS).

## Problem

`V = F_q^4`, Spaltenlage `Λ` mit `L = J`, `K = ∪ U_ij`, `A = {0} ∪ (V ∖ K)`. `M(Λ)` = größtes `#R` mit `(R − R) ∩ K ⊆ {0}`. Bekannt bei `q = 5`: `M = 9` (FC, FD, zufällig; exakt), reelle LP-Schranke `175/11 ≈ 15,9` (FC).

## Relaxation (Schrijver-Typ, Translationsinvarianz)

Für eine Packung `R` mit `m = #R`: `T(a,b) = #{r ∈ R : r+a, r+b ∈ R}/m`, `g(a) = T(a,0)`. Dann gilt:

1. `T(0,0) = 1`, `T(a,0) = T(a,a) = g(a)`, `T(a,b) = T(b,a) = T(−a, b−a)`, `0 ≤ T(a,b) ≤ g(a)`.
2. `T(a,b) = 0`, falls `a`, `b` oder `a − b` nicht in `A`.
3. `[[1, gᵀ], [g, T]]` über `A` ist PSD (Mittel der Rang-1-Matrizen `(1; 1_{R−r})(1; 1_{R−r})ᵀ`, `r ∈ R`).
4. `[g(a−b) − T(a,b)]` über ganz `V` ist PSD (Summe über `r ∉ R`).
5. Ziel: `max Σ_a g(a)` (`= m`).

Ohne 3 und 4, nur mit `[g(a−b)] ⪰ 0`, ist das die Delsarte-LP. Symmetrie: `K` ist unter Skalaren `F_q^*` und unter dem Stabilisator von `Λ` invariant; Mitteln über diese Gruppe ist erlaubt und soll zur Blockreduktion genutzt werden (Ordnung des Stabilisators angeben). Weitere gültige Bedingungen dürfen ergänzt werden, wenn sie im Bericht bewiesen werden.

## Gate 0 (höchstens 30 min, sonst Stopp mit Bericht)

1. Nur die LP-Stufe bei `q = 5` FC reproduziert `175/11` (Abweichung `< 10⁻⁵`).
2. Der 9er-Zeuge (`q = 5` FC) ergibt einen zulässigen Punkt `(g, T)` mit Zielwert 9 (alle Bedingungen numerisch erfüllt).
3. Die SDP-Schranke liegt zwischen 9 und `175/11`.

## Ablauf und Entscheidungsregel

1. `q = 5`, drei Lagen (FC, FD, zufällig): SDP-Schranke, zwei Löser (Clarabel und SCS), Abweichung angeben.
2. **Entscheidung nach FC bei `q = 5`:** Schranke `≤ 12` ⇒ „trägt“, weiter mit `q = 7` FC (LP 31–34, bester Fund 13–18). Schranke `≥ 14,5` ⇒ „trägt nicht“, Stopp. Dazwischen: `q = 7` FC mit halbem Restbudget.
3. `q = 9` FC nur, wenn `q = 7` in unter 30 min lief (dort `M = 27 =` LP; Prüfwert, nicht Ziel).

## Bericht

- `docs/fernziel/messung/SDP_RESTMENGE.md` mit Pflichtfeldern nach AGENTS.md §2; CSV `sdp_restmenge.csv` (q, Lage, LP, SDP Clarabel, SDP SCS, wahres `M` bzw. bester Fund, Laufzeit, Blockgrößen).
- Belegart ehrlich: **numerisch, kein Zertifikat.** Ein gerundetes duales Zertifikat ist willkommen, aber nicht verlangt.
- RUN_LOG-Kurzzeile, STATUS (unter 4.000 Zeichen), ANSAETZE `TQ-KORANG`, Verifier-Gates, HANDOVER nach RULES §5.
