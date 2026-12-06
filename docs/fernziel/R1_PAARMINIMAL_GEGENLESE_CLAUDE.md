# Gegenlese R1-PAARMINIMAL (`docs/fernziel/R1_PAARMINIMAL_GEGENLESE_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug: [`R1_PAARMINIMAL.md`](R1_PAARMINIMAL.md). Kein Neuheitsanspruch.

| Teil | Urteil | Belegart |
|---|---|---|
| PM1 Paarbedingung `a_i = b_i` auf `S(a) ∩ S(b)` | trägt: gemeinsam kritische Zellen (Belegung 2) liegen auf Koordinaten mit `a = b` und erzwingen nichts Neues; Konstruktion von `w` konsistent. | B |
| PM2 private Zellen im rohen G4-Array | trägt: Zellen ≠ `r|_J` haben alte Zeugen; `r|_J` mit `h = |J∩V| ≤ 2` hat `≥ C(v−h, 3−h) ≥ 2` Ersatzzeugen. Alle Ersatzpaare zusammenlegbar (direkt: durch `r`). | B |
| PM3 vollständiger Abbau auf der Fusionsfamilie | trägt: Zusammenlegen zu `r` stellt `A0` wieder her, restliche Ersatzwörter löschbar; zweite Nullzeile löschbar (8 Quelltripel je Nullzelle). Paarminimalität für `Q ≥ 16`: je Zeile `≥ Q−4` unfusionierte Auswertungen, alle privat erzwungen; zwei Polynome vom Grad ≤ 2 stimmen höchstens zweimal überein. `M_F ≤ 7 T d_F`. | B |
| PM4 `|F0| ≤ 4·C(v,2) + 1` unveränderte Ersatzwörter | trägt: höchstens ein „gutes“ `I`; sonst Paar `P ⊆ I` mit `c(P) ≤ |B_0| + 1 ≤ 4` (Privatheit von `J`). | B |
| §4 Rechnung `q = 7` | konsistent mit PM2/PM3; nicht neu ausgeführt. | Rechnung (fremd) |
| §3 Reichweite | trägt: kein Gegenbeispiel und keine Schranke für (G) in der paarminimalen Klasse. | D |

## Einordnung

- **Paarminimalität sieht durch G4 hindurch:** Der Weg in PM3 macht die Ersetzung einfach rückgängig. Das unbedingte Gegenbeispiel aus GEGENLESE-R1G-GLOBAL gilt nur für zeilenminimale Arrays.
- **Kardinalitätsoptimale Arrays sind paarminimal** (sonst verkleinert Zusammenlegen `N`). Eine Streuungsschranke für paarminimale Arrays gäbe daher direkt eine Schranke für `CAN`. Die Klasse ist damit eine zulässige Beweiseingabe für R1, und G4 schließt sie nicht aus.
- **Offen (D):** (G) bzw. `Z'_θ` für paarminimale Arrays; ein G4-Ersatz, der das Zusammenlegen übersteht (Ersatzwörter mit Konflikten nach PM1 außerhalb von `V`), ist nicht untersucht.
