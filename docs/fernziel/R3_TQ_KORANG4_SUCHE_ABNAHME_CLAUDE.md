# Abnahme: KORANG4-SUCHE, erster Durchgang (Claude Code, PR #315) — 09.12.2026

- **Prüfer:** Claude (Opus, Orchestrator R3/R4), nicht Autor.
- **Lieferung:** [`messung/KORANG4_SUCHE.md`](messung/KORANG4_SUCHE.md), Auftrag [`AUFTRAG_KORANG4_SUCHE.md`](auftraege/AUFTRAG_KORANG4_SUCHE.md). PR #315 ist bereits gemergt (09.12., 14:03 UTC); diese Abnahme kommt nach.
- **Prüfung:** eigener Code, ohne den Liefercode zu benutzen: [`abnahme_korang4_check.py`](../../scripts/fernziel/ideen/abnahme_korang4_check.py), Ausgabe [`ideen/ABNAHME_KORANG4_AUSGABE.txt`](ideen/ABNAHME_KORANG4_AUSGABE.txt). Gestartet mit `python3 -I` über das Rechenwerkzeug, scipy 1.18.1. Array: ca-tools @ `0030f9b`, `table/arrays/CA_4250_5_7_5.txt`, SHA-256 `0fb696c8…505ec`. Tabelle: ca-tools @ `e788002`.

## Urteilstabelle

| Punkt | Lieferung | Eigene Rechnung | Status |
|---|---|---|---|
| Modell F0 (`q = 5`) | `L = 12`, 300 Bedingungen, 625 Variablen, 7 500 Nichtnull | gleich | **B** |
| Bekanntes `W` (34) im Modell | zulässig, `x_0 = 1`; Überdeckung 1: 211, 2: 72, 3: 15, 4: 2 | gleich; 0 fehlende Nebenklassen | **B** |
| `Λ^{-1}(W34)` | gleich `CA_4250_5_7_5.txt` | gleich als Zeilenmenge (4 250); direkt geprüft: Stärke 5, 0 fehlende Tupel | **B** |
| ILP-Lösung `W35` | zulässig; Überdeckung 1: 199, 2: 85, 3: 13, 4: 3 | gleich; `Λ^{-1}(W35)` ist ein gültiges `CA(4375; 5, 7, 5)` (kein Rekord) | **B** |
| Untere Schranke für F0 | 28 (HiGHS-Dualschranke, Zeitgrenze) | LP-Relaxation 25,444…, also unabhängig `#W ≥ 26`. Die 28 ist damit verträglich, aber nicht nachgerechnet (Schnitte des Lösers). | 26: **B**; 28: Lieferung |
| Gate 0, übrige 41 Punkte | bestanden | Ausgaben-Prüfsummen `out/KORANG4_SHA256SUMS` 16/16 OK; Inhalt nicht neu gerechnet | Lieferung |
| K4 bei `q = 5` | `δ₄ ≥ 2` | gleich (`J = 21`): `δ = 1` verletzt, `δ = 2` erfüllt | **B** |
| Tabellenwert `CA(N; 4, 6, 4)` | 328 (`ca_frame.csv`, VERIFIED, abgeleitet; `derived.csv` `floor(1312/4)`); `ca_table.csv` 340 | gleich @ `e788002` | **B** |
| FA ≅ F0 bei `q = 5` | Argument (3-fach transitiv), keine Rechnung | **explizit:** `M = [[0,1,0,0],[1,4,0,0],[0,0,1,0],[0,0,0,1]] ∈ GL(4,5)` bildet die Spalten von FA auf die von F0 ab (Reihenfolge `(0,1),(1,0),(2,4),(3,3),(4,2)`, `e₃`, `e₄`, ohne Skalierung) | **B** |
| `verifiers/` | unverändert | `sha256sum -c` 3/3, `git diff main -- verifiers/` leer | **B** |

## Urteil

- **Abgenommen als Befund „Gate 0 an der Auftragsformulierung gescheitert, Modell richtig“.** Der Fehler lag in meinem Auftrag, nicht im Lauf (Gate prüfte den Löser statt das Modell).
- Neu durch die Abnahme: **Für F0 gilt `26 ≤ min |W| ≤ 34`**, also `3 ≤ min δ₄ ≤ 9` in dieser Klasse (`Λ` fest). Die Lieferung nennt 28 als Löserschranke, ohne Zertifikat.
- **Folge für den Nachtrag:** Punkt B verlangt FA bei `q = 5` nur ohne explizite Matrix. Die Matrix steht oben; FA bei `q = 5` entfällt damit (identisches Problem wie F0). Im Nachtrag vermerkt.
- **Hinweis zur Lesart:** `min |W|` ist das Minimum für ein festes `Λ`. Ein kleineres `δ₄` bei `q = 5` braucht entweder ein besseres `W` zu F0 oder ein anderes `Λ` (FB, FC, FD).

## HANDOVER

```
HANDOVER
run: ABNAHME-KORANG4-SUCHE (09.12.2026)
branch: claude/abnahme-korang4-1209
result: #315 abgenommen; Modell F0 B, W34 zulaessig und = CA_4250, W35 gueltiges CA(4375;5,7,5); LP |W| >= 26 (B), 28 nur Loeser; FA = M*F0 explizit (B); Tabelle q=4 328 @ e788002 (B)
evidence: eigener Code abnahme_korang4_check.py, Ausgabe ABNAHME_KORANG4_AUSGABE.txt
verified: verifiers/ unveraendert (3/3, diff leer)
unverified: Loeserschranke 28; G0a/G0c-Inhalte nur ueber Pruefsummen
deviations: PR #315 vor der Abnahme gemergt
next: Nachtrag (zweiter Durchgang) an Claude Code; danach Theorieauftrag s = 4 mit L(Lambda) (Frage 2)
```

