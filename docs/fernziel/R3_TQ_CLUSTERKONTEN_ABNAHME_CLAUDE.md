# Abnahme: Auftrag I (Cluster-Konten unter M3P), ChatGPT 08.12.2026

- **Lieferung** (unverändert): [`R3_TQ_CLUSTERKONTEN_CHATGPT.md`](R3_TQ_CLUSTERKONTEN_CHATGPT.md). Auftrag: [I](auftraege/AUFTRAG_R3_TQ_CLUSTERKONTEN.md). Lesestand der Lieferung `c9f657c`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Prüfung:** Beide Codeblöcke der Lieferung liefen unverändert; der Rohoutput ist zeichengleich (3 s). Eigene Gegenrechnung von `κ*(q)` auf anderem Weg: Ich zähle über Träger `T` und nicht über Multimengen, die Summen über Wiederholungen ergänzt. Code: [`r3r4_tq_i_kappa.py`](../../scripts/fernziel/ideen/r3r4_tq_i_kappa.py), Ausgabe [`ideen/r3r4_tq_i_kappa.txt`](ideen/r3r4_tq_i_kappa.txt). Verteilung und `κ* = 4` stimmen für `q = 9` und `q = 15` überein.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| I1–I3: F fällt | An jedem vollen (`h = q−1`) und jedem kleinen Anker (`h = q−2`) von F sind H2a–d erfüllt | von Hand. Die Wände sind global Singletons: `z₀ = b` bleibt fixiert, alle Anker sind verschieden, beim kleinen Cluster ist `e = 0`. Zeuge: alle Werte außer `{u, v}` mit `u+v = −b`. Fehlwerte 2 bzw. 3 < `r+1` | **B** |
| I4: Klasse mit Isolation | Jede Wand liegt in einem 3-Schnitt, der den betrachteten Cluster trifft. Wegen der Isolation trifft sie keinen anderen | von Hand (drei Schnitte: `i, j*, z` / `j, w, z` / `i, z, w`) | B |
| I5: Reichweite der Zählschranke | `a ≤ r+1` (Kodimension `≤ r+2`); scharf bei `a = r+2` | von Hand, Randbeispiel reproduziert | B |
| I6: genaue Bedingung | Zertifikat genau dann, wenn `D₂ + supp(U) = Q`, `ΣU ∉ D₂`, `|U| = h−1`. Greedy-Abschätzung: `h = O(log q)` reicht | von Hand; Mittelungsargument Standard | B |
| `κ*(9) = κ*(15) = 4` | erste Kodimension ohne garantiertes Zertifikat: 8 bzw. 14 | reproduziert und unabhängig gegengerechnet | B |
| I7: Grenze | Für `h ≤ 3` gibt es überhaupt kein H2-Zertifikat (`|D₂ + T| ≤ 2(r+1) < q`); das ist kein Gegenkonto | von Hand, Rollenanalyse plausibel | B (Argumentgrenze) |

## Bewertung

Damit ist **jedes bekannte M3+-Gegenkonto unter M3P ausgeschlossen**: Dreibein, C und F. Dazu kommt die ganze Klasse isolierter Anker-Cluster bis auf `O(log q)` gewöhnliche Achsen (bei `q = 9, 15` bis Kodimension `q − 2`). Offen bleiben nur sehr kleine Cluster der Größe höchstens `q^{O(log q)}`. Ein Konto mit Überschuss `Θ(q^{q−2})` bräuchte davon sehr viele, also kaum noch „isolierte“ Bauweise.

Die eigentliche offene Frage bleibt dieselbe: Strukturzwang bis `ρ ≈ 3/2` (H-Nein Teil 2) oder ein Gegenkonto ganz anderer Bauart (Fable-Anfrage).

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-I (08.12.2026)
branch: claude/abnahme-i-1208
result: F faellt unter M3P (B); Klassenausschluss isolierter Anker-Cluster bis h - 1 >= kappa*(q), allgemein h = O(log q) (B); kappa*(9) = kappa*(15) = 4 (B); alle bekannten M3+-Gegenkonten unter M3P ausgeschlossen
evidence: Liefercode zeichengleich reproduziert; eigene kappa-Gegenrechnung ueber Traeger (scripts/fernziel/ideen/r3r4_tq_i_kappa.py); Handpruefung I1-I7
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: Cluster mit h <= kappa* (sehr klein), nicht-isolierte Bauarten
deviations: keine
next: Katalog (Claude Code) und Fable-Anfrage abwarten; dann Beweisauftrag Stabilitaet bis rho ~ 3/2
```
