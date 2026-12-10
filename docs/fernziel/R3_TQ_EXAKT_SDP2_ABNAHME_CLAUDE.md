# Abnahme EXAKT-KLEIN (PR #341) und SDP-RESTMENGE-2 (PR #342), 10.12.2026

Prüfer: Claude (Opus 5.5). Beide Läufe: Claude Code (Cloud). Berichte: [`messung/EXAKT_KLEIN.md`](messung/EXAKT_KLEIN.md), [`messung/SDP_RESTMENGE_2.md`](messung/SDP_RESTMENGE_2.md). Eigene Nachprüfung: Ausgabe [`ABNAHME_SDP2_ZERTIFIKATE_AUSGABE.txt`](ideen/ABNAHME_SDP2_ZERTIFIKATE_AUSGABE.txt). Beide PRs sind hier zusammengeführt (Konflikte in STATUS und RUN_LOG aufgelöst).

## SDP-RESTMENGE-2: angenommen, Zertifikate **B**

- **Exakte Zertifikate**, mit `pruefe_zertifikat.py` (löserfrei, rationale Arithmetik) von mir neu gerechnet: `q = 5` FC `M ≤ 11` (Bruch ≈ 11,4660), `q = 7` FC `M ≤ 23` (≈ 23,0766), `q = 8` FC `M ≤ 32` (≈ 32,4347). Prüfsummen der Daten wie im Bericht.
- **Modellgültigkeit:** an `q = 4` FC gegen exaktes ILP geprüft (SDP 8 = `M`, erste Abnahme); `q = 9` FC SDP = 27 = `M`.
- **Frobenius-Erweiterung (`q = 8`, `q = 9`), von Hand geprüft:** `σ(x) = x^p` koordinatenweise ist eine additive Bijektion von `V`; die FC-Spalten sind als Menge `σ`-stabil (Kubik `(1,t,t²,t³) ↦ (1,t^p,…)`, Zusatzpunkte fest), also `σ(K) = K` und `σ(A) = A`. `σ` bildet Packungen auf Packungen ab und permutiert die Bedingungen 1–4 und die LP-Familie (Hyperebenen auf Hyperebenen). Mitteln über die erweiterte Gruppe ist damit zulässig; die Schranke bleibt gültig.
- **Zahlen:** SDP/`q²` = 0,50 · 0,46 · 0,47 · 0,51 · 0,33 bei `q = 4, 5, 7, 8, 9` (FC). `q = 9` ist der Sonderfall `M` = LP = 27. Kein monotoner Trend; `q = 11` geschätzt ≥ 755 GiB, nicht rechenbar mit dieser Formulierung.
- **Duale** (`q = 4, 5, 7` FC) als CSV abgelegt; Vorlage für einen Auftrag zum analytischen Dual.

## EXAKT-KLEIN: angenommen, kein Befund über die Werte

- **Teil A `m₃(3)`:** 4 weitere Teilfälle `UNSAT` mit `s VERIFIED` (1401/29, 1403/22, 26, 28); offen 1401/30, 34, 1403/31 (+33 ≡ 30). `42 ≤ m₃(3) ≤ 43` bleibt. Kette byte-gleich reproduziert (1403/17). Der Auftrag nannte 49 offene Fälle; nach dem Nachtrag §6.5 in `M3_EXAKT_KLEIN.md` waren es 8 — meine Auftragsangabe war veraltet.
- **Teil B `CAN(2,8,4)`:** Gate 0 bestanden (Literatur: offen, 21–22; Positivkontrolle `CAN(2,6,4) = 19` mit DRAT und beiden Verifiern). 0 von 21 Fällen entschieden. Ursache: Kodierung zu schwach (schon `CA(20;2,7,4)` nicht in 1000 s widerlegt; Kokkala et al. brauchten für `CA(21;7,4)` laut Bericht rund 130 Kernjahre). Ehrlich berichtet.
- **Empfehlung:** `CAN(2,8,4)` ruhen lassen. `m₃(3)`-Rest nur bei freier Rechenzeit (je Fall ≥ 2 h + DRAT).
