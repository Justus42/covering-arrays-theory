# Abnahme: Untergrenze auf der Diagonale `t = q` (ChatGPT, 08.12.2026)

- **Lieferung:** [`R3_TQ_UNTEN_CHATGPT.md`](R3_TQ_UNTEN_CHATGPT.md), unverändert. Auftrag: [`AUFTRAG_R3_TQ_UNTEN.md`](auftraege/AUFTRAG_R3_TQ_UNTEN.md).
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Prüfrechnung, eigener Code:** [`r3r4_tq_flach.py`](../../scripts/fernziel/ideen/r3r4_tq_flach.py), Ausgabe [`ideen/r3r4_tq_flach.txt`](ideen/r3r4_tq_flach.txt) (2 s). Exakt gezählt wurden `m_F`, `a_F`, `b_F`, `X`, `E`, `H_0`, `R_L`, und zwar an `C_lin` (`q = 3, 4, 5`) und an vier echten Tabellen-Arrays aus ca-tools: `(4,6,4)` mit 340 Zeilen, `(5,7,5)` mit 4250, `(4,6,3)` mit 111 und `(5,7,4)` mit 1312.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| (1) | `Σ M_F = Jd + E`; `X ≥ (q−1)B − (q+1)d + H_0` | Herleitung nachvollzogen (`Σ_{w∉A} C(D,2) = X`). Rechnung: 7/7 Mengen | B |
| Lemma 1 | `a_F b_F − m_F ≤ min(m_F, q)(m_F − 1)` | elementar; Rechnung: alle Flächen aller 7 Mengen | B |
| Lemma 2 | `(LJ + q + 1)d + LE + (q − L)R_L ≥ (q−1)B + H_0` | nachvollzogen. Rechnung: alle `L`, alle 7 Mengen. Reserve bei `C_lin` exakt 0 für jedes `L`. Die Reserven der beiden Diagonal-Arrays stimmen mit §4 der Lieferung überein (4686, 2568; 88750, 75250). | **B** |
| Satz (flach) | `m_F ≤ C` überall ⇒ `d ≥ ⌈((q−1)B + H_0)/(min(C,q)J + q + 1)⌉ = (2/C + o(1)) q^{q−1}` | folgt aus Lemma 2 mit `E = 0`, `R_L = 0` | **B** |
| §2 (Konzentration) | Gilt `d ≤ K q^{q−2}`, so tragen Flächen mit mehr als `L = o(q)` Punkten einen Überschuss `R_L ≥ (1 − o(1)) q^q`. Auch bei linearer Schwelle `L = αq` gilt `R_L = Ω(q^q)`. | folgt aus Lemma 2 | B |
| §2 Vermutung | Schwanzabschätzung `R_L = o(B)`, die den allgemeinen Fall schließen würde | klar als Vermutung markiert | – |

Zusatz der Prüfung: Lemma 2 gilt genauso für `n = t + 2 > q + 2`, mit `(n(q−1)+1−q²)B` rechts und `n − 1` statt `q + 1`. An `(4,6,3)` und `(5,7,4)` ist es erfüllt. Asymptotisch trägt diese Fassung nur nahe `t = q`.

## Einordnung

1. **Erstmals die richtige Ordnung, aber nur für flache Arrays.** Für Arrays mit beschränkter Flächenbelegung ist `Δ(q, q+2, q) = Θ(q^{q−1})` jetzt bewiesen. Die Lücke von genau einem Faktor `q` (B2 gegen Rang-Bau) ist für diese Klasse geschlossen. Alle vier gemessenen Tabellen-Arrays sind flach: höchstens 4 Punkte je Fläche bei `q = 4, 5`, höchstens 6 bei `(5,7,4)`.
2. **Die Frage hat damit eine klare Form.** Ein Array mit `d = o(q^{q−1})` muss Flächen mit unbeschränkt vielen Punkten haben, und zwar in Masse: Überschuss der Ordnung `q^q` auf schweren Flächen. Das ist die Gestalt von `C_lin` (volle Permutationsflächen). Für Z1 bleibt genau eine Aussage zu beweisen: **Schwere Flächen kosten.** Der Konzentration muss ein Preis gegenüberstehen, wenn alle Flächen getroffen sind.
3. **Mit Satz H passt das genau zusammen.** In `C_lin` sitzen die schweren Flächen gegenüber leeren Flächen; Lemma 2 ist dort mit Gleichheit erfüllt. Ein Beweis des allgemeinen Falls muss zeigen, dass schwere Permutationsflächen ohne leere Flächen anderswo nicht billig zu haben sind. Das ist die Kopplung über Orientierungen, die laut §2 fehlt.
4. **Für Tabellenzellen bringt das nichts.** Bei kleinem `q` ist B2 stärker (22 und 170 gegen 12 und 139).

## Status für die Tafel

Neue Zeile „Untergrenze `t = q`, flache Arrays“, B. Die allgemeine Frage Z1 bleibt offen, jetzt reduziert auf die Kopplung schwerer Flächen.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-UNTEN (08.12.2026)
branch: claude/tq-unten-1208
result: Lemma 1, Lemma 2 (Schwanzungleichung), Satz für flache Arrays (d ≥ (2/C+o(1)) q^{q−1}) B; Konzentration §2 B; Z1 allgemein offen
evidence: Beweise gelesen; exakte Zählung an C_lin (q = 3, 4, 5) und vier ca-tools-Arrays, alle Ungleichungen erfüllt, C_lin mit Reserve 0
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: keine
deviations: keine
next: Entscheidung Justus: Auftrag „schwere Flächen kosten“ (Kopplung über Orientierungen)
```
