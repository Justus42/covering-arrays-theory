# Abnahme: ORDNUNG-MESSUNG (Claude Code, PR #300) — 09.12.2026

- **Lieferung:** [`ORDNUNG_MESSUNG.md`](ORDNUNG_MESSUNG.md), Commit `994f11f`.
- **Prüfer:** Claude (Orchestrator), nicht Autor des Liefercodes.
- **Prüfung:**
  - Arrays selbst aus ca-tools @ `0030f9b` geholt; SHA-256 `dd10b6b7…` und `0fb696c8…` gleich.
  - M1–M4 mit eigenem, unabhängig geschriebenem Code nachgerechnet: [`abnahme_ordnung_messung_check.py`](../../../scripts/fernziel/ideen/abnahme_ordnung_messung_check.py), Ausgabe [`ABNAHME_ORDNUNG_MESSUNG_AUSGABE.txt`](../ideen/ABNAHME_ORDNUNG_MESSUNG_AUSGABE.txt).
  - Liefercode nicht ausgeführt.

| Messgröße | Lieferung | Eigene Rechnung | Status |
|---|---|---|---|
| M1 H: `s*`, `Σ z_v h_v`, Anteil `h_v ≥ 3` | 3 / 506 / 2,4 % (`q = 4`); 2 / 2875 / 0 (`q = 5`) | gleich (6/253; 0) | **B** |
| M1 H′ | `s*` 4 / 6; Anteil 19,8 % / 46,7 % | gleich (64/323; 113/242) | **B** |
| M2 effizienter Überschuss `ε = 1/4`, `1/2` | 98 % / 90 %; 100 % / 48 % | gleich (103/105, 9/10; 1, 10/21) | **B** |
| M2 W/L/E bei `ε = 1/2`, `s_ε` | 166/263/775, 5; 11875/24000/47875, 6 | gleich | **B** |
| M3 Verletzungen, Summe rechte Seite, Verhältnis, Vielfachheit | 0, 1050, 525/46, nur 1; 0, 88750, 355/81, 1/2/10 | gleich, auch die Verteilung (9875 / 375 / 500 Zellen) | **B** |
| M4 Behrend `q = 9, 11` | max. `|A| = 4`; 27 bzw. 55 Mengen; `ρ = 5/3`, `21/11` | gleich | **B** |

**Abweichungen der Lieferung:**
- „Effizient“ nur für `m_F ≥ 2`. Das ist richtig: Sonst wäre jede Singleton-Fläche effizient. Mein Auftrag war hier ungenau.
- Z schließt Pins ein. Das entspricht dem Auftrag.
- `(3,5,3)` über gestrichene Spalten wie in SATZ-T-MESSUNG.

Alle drei Abweichungen sind angemessen.

## Einordnung

- **Grenze der Daten:** Es gibt nur diese zwei Arrays der Diagonale (`q = 4, 5`, laut MANIFEST). Beide gehören zu Bauarten mit `d = Θ(q^{q−1})`: `d/q^{q−2} = 5,25` bzw. `9`. Trends in `q` lassen sich aus zwei Punkten nicht ablesen. Die Daten beschreiben bekannte Konstruktionen, nicht das Optimum.
- **Fable 3 (W/L/E):** Der E-Zweig trägt die meisten Tripel (64 % bzw. 57 %). Bei `ε = 1/4` liegt fast der ganze Überschuss in effizienten Flächen. Fables notwendige Bedingung für `ω` (effizienter Anteil `o(1)`) ist an diesen Arrays nicht zu sehen. Bei `ε = 1/2` fällt der Anteil aber von 90 % auf 48 %. Offen.
- **Fable 1 (Lemma S):** `s*` ist mit H klein (3, 2), mit H′ etwa `q` (4, 6). Bei so kleinem `q` sagt das über `s* = o(q)` nichts.
- **Astra 1:** Keine Verletzung. Die Vielfachheit der Zahler ist klein: fast immer 1, höchstens 10 bei `q = 5`. Der lokale Bedarf übersteigt die einfach gezählte Zahlerkapazität um den Faktor 11,4 bzw. 4,4. Den Rest tragen die Wand- und Wiederholungsterme `W_F`, `D_F`. Die kleine Vielfachheit war Astras Voraussetzung für eine Iteration. Sie ist an den Daten erfüllt.

## HANDOVER

```
HANDOVER
run: ABNAHME-ORDNUNG-MESSUNG (09.12.2026)
branch: claude/abnahme-ordnung-messung-1209 (auf PR #300)
result: M1-M4 unabhaengig nachgerechnet, alle Werte gleich; B. Einordnung: nur q = 4, 5 vorhanden (Bauarten mit d = Theta(q^{q-1})), keine Trends; Astra 1: Vielfachheit klein (1, max 10)
evidence: eigener Code abnahme_ordnung_messung_check.py an ca-tools @ 0030f9b (SHA gleich)
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: Liefercode nicht ausgefuehrt
deviations: keine
next: Theorieauftrag zu Astra 1 (globale Fassung mit Vielfachheitskontrolle); Lemma S nachrangig
```
