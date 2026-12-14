# Abnahme: Konstante über 2 und Ordnungsfrage auf der Diagonale `t = q` (ChatGPT, 08.12.2026, zwei parallele Lieferungen)

- **Lieferungen**, beide unverändert abgelegt:
  - [`R3_TQ_KONSTANTE_CHATGPT.md`](R3_TQ_KONSTANTE_CHATGPT.md), Auftrag [`AUFTRAG_R3_TQ_KONSTANTE.md`](auftraege/AUFTRAG_R3_TQ_KONSTANTE.md)
  - [`R3_TQ_ORDNUNG_CHATGPT.md`](R3_TQ_ORDNUNG_CHATGPT.md), Auftrag [`AUFTRAG_R3_TQ_ORDNUNG.md`](auftraege/AUFTRAG_R3_TQ_ORDNUNG.md)
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Prüfrechnung, eigener Code:** [`r3r4_tq_k4a.py`](../../scripts/fernziel/ideen/r3r4_tq_k4a.py), Ausgabe [`ideen/r3r4_tq_k4a.txt`](ideen/r3r4_tq_k4a.txt) (3 s).

## 1. KONSTANTE: `Δ(q, q+2, q) ≥ (2 + 2/29999 − o(1)) q^{q−2}` für alle Arrays, `q ≥ 1000`. Angenommen, **B**

| Schritt | Prüfung | Ergebnis |
|---|---|---|
| K4a (exaktes Konto) `(qJ+q+1)d + qE = (q−1)B + H_0 + qP_1 + Z + G` | Herleitung nachgerechnet, auch die allgemeine Form für `n = t+2` mit `(n(q−1)+1−q²)B` und `n − 1`. Rechnung: **9/9 Mengen exakt** (`C_lin` mit `q` = 3, 4, 5; Paritätszeuge mit `q` = 3, 4; vier ca-tools-Arrays) | richtig |
| K4b `U_3 ≤ (n/3) G` | punktweise `C(D,3) = (D/3)·C(D−1,2)`. Rechnung: 9/9 | richtig |
| Mehrfachzählung `Σ_S T_S = U_3` | Jede Wahl von drei belegten Richtungen eines Außenpunkts bestimmt genau einen 3-Schnitt. Rechnung: alle Schnitte abgezählt, **9/9 gleich** | richtig |
| K5 (lokale Alternative), §2.1 | gute Ebenen: `m_F ∈ [0,999q, 1,01q]`, `a_F, b_F ≥ 0,998q`; höchstens `0,02q` Punkte über dem ersten je Zeile oder Spalte | nachgerechnet |
| K5, §2.2 | lokale Zählung je Klasse `k + e_i`, daraus (10) | nachgerechnet |
| K5, §2.3 | Vereinigung der Punkte aus guten `x`- und `z`-Ebenen in nichtguten `y`-Ebenen; Überlappung `≤ h_x(h_z + 0,02q)`; Koeffizient 0,32 | nachgerechnet; der Schluss `W_y ≥ |U| − (q − h_y)` stimmt |
| K5, §2.4 | Zellen `(x,y,z)` mit drei belegten Achsen: alle drei Begründungen geprüft; Abzug der belegten Zellen `≤ 1,01 q h_x`; Zahlenwert 0,836 > 0,8 | nachgerechnet |
| K6, Hauptsatz | Mehrfachzählungen `q`, `q`, `d` je Tripel; `n/(1500q) ≤ 1`; `C(n,3) = qJ/3` | nachgerechnet |

Kein Fehler gefunden. Die Schwelle `q ≥ 1000` und die Konstanten sind grob gewählt, aber alle explizit.

**Bedeutung:**
- Das ist die **erste Verbesserung der Konstante 2** aus B2 auf der Diagonale (B2 ist in Lean formalisiert), gültig für alle Arrays und ohne Zusatzannahme. Quantitativ ist sie winzig (`c = 2/29999`).
- Wertvoller ist der Hebel: das exakte Konto K4a. Das Gefälle gegenüber B2 ist genau `Z + G` (Flächendefizit plus Dreifachanschlüsse). Lokal in 3-Schnitten gilt: Defizit, Loch oder Dreifachanschluss.
- **Messung:** Bei den echten Arrays ist `(Z + G)/(qJd)` gleich 0,54 bei `(4,6,4)` und 0,62 bei `(5,7,5)`. Die Methode braucht nur `1/30000`. Der Spielraum der lokalen Abschätzung ist also groß.
- Für die Ordnung `ω(q^{q−2})` bräuchte man `Z + G ≥ (1 − o(1)) qJd`.

## 2. ORDNUNG: Starrheit voller Permutationsflächen. Angenommen, **B**

| Teil | Prüfung | Status |
|---|---|---|
| Lemma O1 (3D: alle Fasern Singleton oder voll ⇒ `h ∈ {0, q}`) | Beweis nachvollzogen (`2 ≤ h ≤ q−1`: Singleton-Faser trifft `h` volle Fasern; `h = 1`: `(a, b_*, c_*) ∈ S` für alle `a ≠ a_*`). Rechnung: vollständige Aufzählung bei `q = 3`, keine Menge mit `h = 1, 2` | B |
| O2, O3 (Fortpflanzung, Dichotomie `|A| ∈ {q^{n−2}, q^{n−1}}`) | Zusammenhang des Hamming-Graphen auf den festen Koordinaten | B |
| Satz O4 (alle Mehrfachflächen voll ⇒ `d = (q−1)q^q`) | `|A| = B` ist durch K4a mit `E = 0` ausgeschlossen | B |
| Lokales Muster (6) | Profile `(q, 1^{q−1})`, `(2^{q−1}, 1)`, `(2^{q−1}, 1)`, keine doppelt belegte Gerade; Rechnung für `q = 3, 4, 5` bestätigt | B |
| (1)–(5) | Wiederholung der bekannten Budgets, kein Gewinn (ehrlich ausgewiesen) | – |

**Bedeutung:** O1 ist die exakte Version dessen, was K5 quantitativ leistet. Beide Lieferungen zeigen unabhängig voneinander: Im 3-Schnitt koppeln sich volle Flächen verschiedener Richtungen zwingend. Die Klasse mit nur vollen Mehrfachflächen hat genau die Größe des Paritätszeugen. Muster (6) zeigt, dass die Starrheit ohne die Zusatzannahme lokal bricht.

## 3. Stand auf der Diagonale nach diesem Tag

| Klasse | Untergrenze für `Δ(q, q+2, q)` | Status |
|---|---|---|
| alle Arrays | `(2 + 2/29999 − o(1)) q^{q−2}` (`q ≥ 1000`) | B (neu) |
| flache Arrays (`m_F ≤ C`) | `(2/C + o(1)) q^{q−1}` | B |
| schwere Flächen in `O(q)` Orientierungen | `Ω(q^{q−1})` | B |
| alle Mehrfachflächen volle Permutationen | genau `(q−1) q^q` | B |
| obere Schranke | `(3 + O(1/q)) q^{q−1}` (Rang-Bau), Tabelle bei `q = 4, 5`: 1,3 bzw. 1,8 `q^{q−1}` | – |

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-KONSTANTE-ORDNUNG (08.12.2026)
branch: claude/tq-konstante-ordnung-1208
result: Konstante 2 + 2/29999 für alle Arrays (q ≥ 1000) B; Starrheit O1–O4 B; Ordnung allgemein offen
evidence: alle Beweisschritte gelesen; K4a, K4b, Σ T_S = U_3 exakt an 9 Mengen; O1 vollständig bei q = 3; Muster (6) q = 3, 4, 5
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: K5 für q ≥ 1000 nicht rechnerisch prüfbar (nur Beweis gelesen)
deviations: keine
next: Entscheidung Justus: Reichweite der 3-Schnitt-Methode (Konstante optimieren, Grenze der Methode)
```
