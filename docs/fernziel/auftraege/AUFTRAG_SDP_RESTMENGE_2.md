# Auftrag (Claude Code, Opus): SDP-RESTMENGE-2 — exakte Zertifikate, mehr Messpunkte, Duale für die Analyse

**Rahmen.** Repo `Justus42/covering-arrays-theory`, Branch von `main`, ein PR, Justus merged. Ein Durchgang. Zuerst `AGENTS.md`, `RULES.md`, `STATUS.md` lesen. `verifiers/` nur lesen. Cloud-Sitzung mit 4 Kernen und etwa 15 GiB: große Läufe einzeln. Gesamtbudget **höchstens 4 h Wandzeit**.

**Lesebasis:** `docs/fernziel/messung/SDP_RESTMENGE.md` (Modell, Reduktion, Zertifikat §5), `docs/fernziel/R3_TQ_SDP_RESTMENGE_ABNAHME_CLAUDE.md`, Code in `scripts/fernziel/sdp_restmenge/` (weiterverwenden, Änderungen dokumentieren).

## Teil 1: exakte Zertifikate (zuerst, höchstens 1,5 h)

Die Schranken `M ≤ 11` (`q = 5` FC, FD, zufällig) und `M ≤ 23` (`q = 7` FC) exakt nachrechnen, ohne Gleitkomma in der Prüfung:
- `λ` auf nichtnegative Rationalzahlen runden, `L` auf ganze Zahlen nach Skalierung (`L_int = round(2^s·L)`), `Y = L_int L_intᵀ / 4^s` ist dann exakt PSD.
- `⟨Y, C⟩`, `⟨Y, E_v⟩`, `Gᵀλ`, `λᵀh` exakt (ganzzahlig, z. B. `numpy.int64` mit vorab bewiesener Überlaufschranke, oder Python-Integer); Schlussrechnung mit `fractions.Fraction`.
- Fehlen die Dualvektoren eines Laufs, ihn mit `--npz` wiederholen (`q = 7`: etwa 52 min).
- Ergebnis je Fall: exakte rationale Schranke, ihr Abrunden, Laufzeit. Eine Schranke gilt nur, wenn die exakte Rechnung sie bestätigt.

## Teil 2: Messpunkte (danach)

In dieser Reihenfolge, je Lauf vorher Speicherbedarf schätzen und nur starten, wenn er passt:
1. `q = 9` FC (Prüfwert: `M = 27` = LP; SDP muss 27 sein, sonst Stopp und Bericht).
2. `q = 8` FC (Spalten wie in RESTMENGE, Körper aus `abnahme_k4l_bau_check.py`); bester Fund aus RESTMENGE als Zeuge.
3. `q = 11` FC nur, wenn die Schätzung in den Speicher passt; sonst „nicht gelaufen (Speicher)“ mit Zahlen.
Je Lauf: LP, SDP, Zertifikat (Teil-1-Verfahren, exakt), SDP/`q²`.

## Teil 3: Duale für die Analyse (billig)

Für `q = 4` FC (Lage: Kubik `(1,t,t²,t³)` plus `(0,0,0,1)`, `(0,1,0,0)`; exaktes `M = 8`), `q = 5` FC und `q = 7` FC die optimalen Dualvariablen in lesbarer Form ablegen: `λ` je linearer Bedingung (mit Bedeutung), und `Y` als Wert je `G`-Bahn von Paaren `(a, b)` mit Bahnvertreter, Bahngröße und den Invarianten des Vertreters (Zahl der Spalten-Hyperebenen durch `a`, `b`, `a−b`; liegen `a, b` in einer gemeinsamen Sekantenebene; Rang von `⟨a, b⟩` mit den Spalten). Format CSV, je Fall eine Datei. Ziel ist eine spätere Suche nach einer expliziten dualen Lösung für alle `q`; keine eigene Deutung nötig.

## Bericht

- `docs/fernziel/messung/SDP_RESTMENGE_2.md` mit Pflichtfeldern nach AGENTS.md §2; CSV `sdp_restmenge_2.csv` (q, Lage, LP, SDP, exakte Schranke, `M` bzw. bester Fund, SDP/`q²`, Laufzeit, Speicher).
- Belegart: exakte Zertifikate sind **Rechnung, exakt rational**; SDP-Werte numerisch.
- RUN_LOG-Kurzzeile, STATUS (unter 4.000 Zeichen), ANSAETZE `TQ-KORANG`, Verifier-Gates, HANDOVER nach RULES §5.
