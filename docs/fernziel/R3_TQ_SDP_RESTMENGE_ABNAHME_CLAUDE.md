# Abnahme SDP-RESTMENGE (Claude Code, PR #338), 10.12.2026

Prüfer: Claude (Opus 5.5). Bericht: [`messung/SDP_RESTMENGE.md`](messung/SDP_RESTMENGE.md). Auftrag: [`AUFTRAG_SDP_RESTMENGE.md`](auftraege/AUFTRAG_SDP_RESTMENGE.md). Eigene Prüfung: [`abnahme_sdp_restmenge_check.py`](../../scripts/fernziel/ideen/abnahme_sdp_restmenge_check.py), Ausgabe [`ABNAHME_SDP_RESTMENGE_AUSGABE.txt`](ideen/ABNAHME_SDP_RESTMENGE_AUSGABE.txt).

**Ergebnis.** Die Drei-Punkt-SDP sieht deutlich mehr als die Delsarte-LP; nach der Entscheidungsregel „trägt“ sie. Übernahme als **numerisch** (Werte) bzw. **C+** (Zertifikate mit Rundungsschranke, nicht exakt rational, nicht gegengelesen).

## Geprüft

| Punkt | Befund |
|---|---|
| Modell (§1) | Bedingungen 1–4 und LP sind gültig für jede Packung; die Beweise im Bericht stimmen mit dem Auftrag überein. Zusatz Satz E (`g(a)+g(b)−T(a,b) ≤ 1`) gültig, ohne Wirkung. |
| Gate 0 | bestanden (LP `175/11`, 9er-Zeuge zulässig, SDP zwischen 9 und `175/11`). |
| Reduktion | zweifach gegengeprüft im Lauf (Eigenwerte ≤ 10⁻¹⁴; SCS ohne Blockreduktion 11,465818). |
| **Eigene Plausibilitätsprobe an neuer Lage** | `q = 4` FC (im Lauf nicht vorgekommen): exaktes `M = 8` per eigenem ILP (HiGHS); mit dem Code des Laufs LP `9,1429`, SDP `8,0000`. Die SDP liegt nicht unter `M` (sonst wäre eine Bedingung ungültig) und ist hier sogar scharf. |
| Eigene Reproduktion | `q = 5` FC: LP 15,909091, SDP 11,465818 (Clarabel, 29 s), gleich dem Bericht. |
| Zertifikat (§5) | Schwache Dualität richtig angesetzt (`0 ≤ x ≤ 1`, `Y = LLᵀ ⪰ 0`, Rundung nach Higham nach oben). Nicht exakt rational; `q = 7` stützt sich auf einen SCS-Lauf an der Zeitgrenze, das Zertifikat gilt aber für jedes `(λ, Y)`. |

## Zahlen

| `q` | Lage | LP | SDP | Zertifikat | `M` | SDP/`q²` |
|---:|---|---:|---:|---|---|---:|
| 4 | FC (Abnahme) | 9,143 | 8,000 | – | 8 | 0,50 |
| 5 | FC | 15,909 | 11,466 | `M ≤ 11` | 9 | 0,46 |
| 5 | FD | 15,909 | 11,314 | `M ≤ 11` | 9 | 0,45 |
| 5 | zufällig | 16,803 | 11,790 | `M ≤ 11` | 9 | 0,47 |
| 7 | FC | 34,429 | 23,076 | `M ≤ 23` | ≥ 13 | 0,47 |

**Lesart.** Die LP wächst relativ (`0,57 → 0,64 → 0,70 q²` bei `q = 4, 5, 7`), die SDP bleibt bei etwa `0,46–0,50 q²`. Drei Körperordnungen sind kein Trend. Würde `M(Λ) ≤ (1−c)q²` für alle Lagen mit `L = J` gelten, folgte im Sternprofil `δ₄ ≥ (2c − o(1))q` (RESTMENGE-SCHRANKE §2), nicht aber `μ(q) = Ω(q)` allgemein (Brücke zu beliebigem `W` offen).

## Offen und Vorschläge (Entscheidung Justus)

1. **Exakte Gegenprüfung `M ≤ 23`** (`q = 7` FC): rationale Rundung von `λ`, `L` und exakte Summen. Hebt die Zertifikate auf B.
2. **Weitere Messpunkte:** `q = 9` FC als Prüfwert (Soll 27, vorbereitet), `q = 8` und `q = 11` für den Trend; `q = 11` vermutlich zu groß für 15 GiB.
3. **Analytischer Dual:** Ein Beweis für alle `q` bräuchte eine explizite duale Lösung (Struktur von `Y` auf den Bahnen). Die numerischen Duale bei `q = 4, 5, 7` sind die Vorlage; das wäre ein Fable-Auftrag.
