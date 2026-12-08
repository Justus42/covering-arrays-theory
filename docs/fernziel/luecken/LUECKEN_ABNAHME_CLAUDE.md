# Abnahme: LUECKEN (Claude Code, PR #280), 08.12.2026

- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Reproduktion:** ca-tools wurde als Sparse-Clone von `table/` auf Commit `5882e8f` geholt. Die Hashes von `ca_frame.csv` (`e1f52a78…`) und `lower_bounds.csv` (`412b4c29…`) stimmen mit dem Bericht überein. `luecken.py` lief in 24 s; `LUECKEN.csv` ist byte-gleich (SHA-256 `01c054ad…`).
- **Unabhängige Stichprobe:** eigener Code, der direkt aus den beiden Tabellen und `BODEN_ABGLEICH.csv` liest. Obergrenze ist das Minimum von `N` über `k' ≥ k`.

| Prüfpunkt | Bericht | eigene Rechnung | Befund |
|---|---|---|---|
| `CAN(3,7,3)` | 37 / 39 | 37 / 39 (row, CITED) | gleich |
| `CAN(4,6,3)` | 99 / 111 | 99 / 111 | gleich |
| `CAN(4,6,4)` | 285 / 328 | 285 / 328 (derived, VERIFIED) | gleich. Die Abweichung vom Soll 340 ist richtig erklärt: 328 ist eine abgeleitete Frame-Stufe |
| `CAN(5,7,5)` | 3372 / 4250 | 3372 / 4250 | gleich |
| `CAN(3,5,3)`, `CAN(2,8,4)` | gelöst; 21 / 22 | 33 / 33; 21 / 22 | gleich |
| kleinster Abstand bei `t, v ≥ 3` | 2 bei `(3,7,3)` | 2 bei `(3,7,3)`, danach 3 bei `(3,11,3)` und 4 bei `(3,8,4)` | gleich |
| Abstand 1 bei `t, v ≥ 3` | keiner | keiner | gleich |
| kleinster Abstand auf der Diagonale | 12 bei `(4,6,3)` | 12 bei `(4,6,3)`, dann 18 bei `(3,5,6)` und 43 bei `(4,6,4)` | gleich |

**Urteil:** abgenommen, Rechnung exakt und zweifach geprüft. Die Einordnung K1–K3 ist ein Argument und ausdrücklich so gekennzeichnet. Die Zahlen darin habe ich nachgerechnet: `99 = 3·33`, `22·4 = 88`, `88·4 = 352`, Überschuss 10–12 bei `(3,7,3)`.

**Empfehlung zur Entscheidungsfrage:**
- **K2 `CAN(4,6,3)`** mit dem Teilziel, `N = 99` auszuschließen, ist für die Theorie am nützlichsten. Dort entsteht das erste exakte Strukturdatum auf der Diagonale bei `t > q`.
- **K1** ist der beste Kandidat für einen vollständigen Exaktwert.
- **K3** dient nur als Eichung.

Ein Exaktlauf ist teuer und soll erst nach den laufenden Theorie-Aufträgen kommen, mit eigenem Auftrag und Gate 0.

```
HANDOVER
run: ABNAHME-LUECKEN (08.12.2026)
branch: claude/luecken-abnahme-katalog-1208
result: LUECKEN abgenommen; CSV byte-gleich reproduziert (ca-tools 5882e8f, Sparse-Clone table/); Stichprobe 8 Pruefpunkte gleich
evidence: eigene Stichprobe (Tabellen direkt gelesen), Reproduktion luecken.py
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: Erreichbarkeit K1-K3 (Argument)
deviations: keine
next: Exaktlauf erst nach Freigabe, Vorschlag K2-Teilziel N = 99
```
