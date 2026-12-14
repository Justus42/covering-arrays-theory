# Abnahme: Kopplung schwerer Flächen (ChatGPT, 08.12.2026)

- **Lieferung:** [`R3_TQ_KOPPLUNG_CHATGPT.md`](R3_TQ_KOPPLUNG_CHATGPT.md), unverändert. Auftrag: [`AUFTRAG_R3_TQ_KOPPLUNG.md`](auftraege/AUFTRAG_R3_TQ_KOPPLUNG.md).
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft. Rechnung: Ausgabe [`ideen/r3r4_tq_kopplung.txt`](ideen/r3r4_tq_kopplung.txt). Der Code ist dort nicht abgelegt, sondern in der Sitzung gelaufen: Zählung je Orientierung an den ca-tools-Arrays `(4,6,4)` mit 340 Zeilen und `(5,7,5)` mit 4250.

## Zwei Fehler im Auftrag (Claude)

1. **Falscher Exponent.** Für `d = ω(q^{q−2})` reicht `κ = o(q²)`, nicht `o(q³)` wie im Auftrag. ChatGPT hat das korrigiert (§0.1); die Korrektur stimmt.
2. **Zu weit gefasst.** Der Auftrag verlangte die Kopplung für **alle** Arrays. Die richtige Klasse sind Arrays mit kleinem Überschuss, `d ≤ K q^{q−2}`. Der Paritätszeuge (Satz K2) zeigt, dass die universelle Fassung falsch ist.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| Lemma K1 | Je Orientierung `Σ_{F∥p} M_F = d + e_p`, also `R_L ≤ s d + E_S` | elementar (Flächen einer Orientierung zerlegen den Würfel). Rechnung: Gleichheit je Orientierung an beiden Arrays | B |
| Satz K2 | Paritätszeuge `Σ x_i = 0` über `Z_q`: alle Flächen volle Permutationen, `E = H_0 = 0`, `d = (q−1)B`, `R_L = Jd` | nachvollzogen. Damit ist jede universelle Abschätzung `R_L ≤ κ d` mit `κ < J` falsch; der Zeuge ist aber dicht | B |
| Satz K3 | Höchstens `s` schwere Orientierungen ⇒ `(LJ + q + 1 + (q−L)s) d + qE ≥ (q−1)B + H_0`. Bei `s = 1` gilt `d ≥ (2/L + o(1)) q^{q−1}`. | folgt aus K1 und der Schwanzungleichung | **B** (Zwischenziel (a), verallgemeinert) |
| (6) | `d ≤ K q^{q−2}` ⇒ schwere Flächen in `s ≥ (1/K − o(1)) q²` Orientierungen | folgt | B |
| Vermutung §1.3 | eingeschränkte Kopplung für kleines `d` | als Vermutung markiert | – |

**Messung:** Beide echten Arrays haben bei `L = 2` schwere Flächen in fast allen Orientierungen. Bei `(4,6,4)` sind es 15 von 15 (`r_p` zwischen 6 und 26), bei `(5,7,5)` 19 von 21 (bis 750). Das passt zu (6).

## Einordnung

- **Ertrag:** Klein, aber sauber. Die Untergrenze in der richtigen Ordnung gilt jetzt für flache Arrays und für Arrays mit schweren Flächen in wenigen Orientierungen. Ein Array mit kleinem Überschuss muss schwere Flächen haben, und zwar in quadratisch vielen Orientierungen mit dem gesamten Überschuss darauf.
- **Was offen bleibt, ist der Kern von Z1.** Man muss zeigen: Schwere Permutationsflächen in fast allen Orientierungen zugleich, bei kleinem Überschuss, sind unmöglich. Der Paritätszeuge zeigt, dass sie bei großem Überschuss sehr wohl gehen. Ein Beweis muss also den kleinen Überschuss selbst benutzen, nicht nur die Lage der Flächen.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-KOPPLUNG (08.12.2026)
branch: claude/tq-kopplung-1208
result: K1, K2, K3, (6) B; universelle Kopplung widerlegt (Paritätszeuge); eingeschränkte Kopplung offen
evidence: Beweise gelesen; Zählung je Orientierung an (4,6,4), (5,7,5): K1 mit Gleichheit, s = 15/15 und 19/21
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: keine
deviations: Auftrag mit zwei Fehlern (Exponent, Klasse), in der Lieferung korrigiert
next: Entscheidung Justus zur weiteren Arbeit an Z1
```
