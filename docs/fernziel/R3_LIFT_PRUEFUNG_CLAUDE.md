# Prüfung: Trägt die Lift-Bauart auf der Diagonale `t = q`? (Claude, 08.12.2026)

**Anlass.** Die beste Tabellenzelle auf der Diagonale bei `q = 5` ist `CA(4250; 5, 7, 5)`. Ihr Überschuss ist `1,8 u` (`u = q^{t−1}`), weit unter der Rang-Klasse (beste Rang-Arrays ≈ 3,4 u). Das Array ist der Lift dieses Repos: 34 Nebenklassen, also `|R| = 34` im Modell `M(R)` (P5, Idee 4). Frage: Bleibt die Lift-Größe für große `q` bei `q² + O(q)`? Dann gäbe es eine Bauart mit `Δ = O(q^{q−1})` auch für Primzahlen `q`, bei denen `q − 1` keine Primzahlpotenz ist.

**Grundlage (nur Lesen, nichts neu bewiesen).** [`THEOREMS.md`](../THEOREMS.md) §0/§1:
- Aussage A: Der Lift `L_t(R)` ist `CA(|R| · q^{t−2}; t, q+2, q)`.
- Aussage B: Für Primzahlen `q` und `t ≤ q` ist diese Bedingung auch notwendig.
- Satz C.1: Untergrenze `(91/68) p² − O(p)` für Primzahlen.
- Satz C.2 und LIN-2D: `q² + q^{3/2} + O(q)` für Quadrate.
- Status: C.1 und C.2 sind informelle Argumente, gegengelesen; A und B wie dort.

**Folgerung.** Bei `t = q` ist `Δ_Lift = (|R| − q²) q^{q−2}`, also `Δ_Lift / u = (|R| − q²)/q`.

| `q` | `min |R| − q²` | `Δ_Lift / u` | Folge |
|---|---|---|---|
| Primzahl `p` | `≥ (23/68) p² − O(p)` | `≥ (23/68) p − O(1)` | Ordnung `q^q`, nicht `q^{q−1}` |
| Quadrat `q = n²` | `q^{3/2} + O(q)` | `√q + O(1)` | Ordnung `q^{q−1/2}` |
| `q = 5` | 9 | 1,8 | Tabellenwert, kleines `q` |

Der Lift kommt also asymptotisch nicht auf `q^{q−1}`. Unter die ≈ 3 der Rang-Klasse fällt er nur bei kleinem `q`:
- Primzahlen bis etwa `q = 7`: Schranke `(23/68)q`, gibt 2,4 bei `q = 7` und 3,7 bei `q = 11`.
- Quadrate bis `q = 16`: `√q − 9/8`, gibt 2,9 bei `q = 16` und 3,9 bei `q = 25`.

Der Vorsprung bei `(5,7,5)` ist ein Effekt kleiner `q`.

**Urteil.** Die Lift-Bauart ist **kein Weg** zu `O(1/q)` für weitere Alphabete und kein Weg unter die Konstante 3 bei großem `q`. Das stand im Kern schon in [`FELD.md`](../FELD.md) („Einordnung `k = q + 2` bei Quadraten“). Neu ist nur die Übertragung auf die R3-Diagonale. Für Bauarten außerhalb des Modells `M(R)`, etwa die Tabellen-Arrays `(4,6,4)` und `(5,7,4)`, sagt das nichts.

**Status.** Folgerung aus Registersätzen mit deren Status (C.1, C.2 informell); keine Rechnung.
