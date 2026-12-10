# Abnahme RESTMENGE-SCHRANKE (Fable 5.2, Gegenlese ChatGPT), 10.12.2026

Prüfer: Claude (Opus 5.5). Prüfgegenstand: [`claude/R3_TQ_RESTMENGE_SCHRANKE_FABLE.md`](claude/R3_TQ_RESTMENGE_SCHRANKE_FABLE.md). Gegenlese: [`R3_TQ_GEGENLESE_RESTMENGE_SCHRANKE_CHATGPT.md`](R3_TQ_GEGENLESE_RESTMENGE_SCHRANKE_CHATGPT.md) (Code und Rohausgaben dort §7). Eigene Prüfung: [`abnahme_restmenge_schranke_check.py`](../../scripts/fernziel/ideen/abnahme_restmenge_schranke_check.py), Ausgabe [`ABNAHME_RESTMENGE_SCHRANKE_AUSGABE.txt`](ideen/ABNAHME_RESTMENGE_SCHRANKE_AUSGABE.txt).

**Ergebnis.** Das Ziel `M(Λ) ≤ (1−c)q²` ist nicht erreicht und bleibt offen. Übernommen als **B**: Satz Φ, Lemma S (mit robuster Fassung und Gleichwertigkeit der *optimierten* LP-Schranken), der Handbeweis `M = 27` bei `q = 9` FC, Satz H (mit Ergänzung) und die axiale Schranke §2.2. Drei Formulierungen sind falsch und werden gestrichen oder korrigiert (unten).

## Übernommen (B)

| Aussage | Inhalt | Prüfung |
|---|---|---|
| Satz Φ | Für jede Packung `R`, `m = #R > 0`: `Σ_{u≠0} binom(r(u)−1,2)·F(u) = a·m·(M₀ − m)`, `a = q(q+1)/2`, `M₀ = q(q²−q+2)/(q+1)`; daraus R-F `M ≤ q²−2q+3` | ChatGPT exakt (ganzzahlig in `Z[z]/(z^p−1)`) an vier Zeugen; eigene Arithmetik der Summen für `(5,9)`, `(9,27)`: 1260, 48114 |
| Lemma S | Hyperebenenfamilie mit Gewichten: `m ≤ 1 + (q−1)S/(S − q·s_max)`; optimiert gleichwertig zur RESTMENGE-LP (`M ≤ q(q+γ)/(1+γ)`), nicht zum ganzzahligen `M` | ChatGPT; R-F-Gewichte `binom(r_H−1,2)` geben `γ = 2/(q−1)` |
| `q = 9` FC von Hand | 13 Hyperebenen durch `λ*`, alle 78 Paare in fünf Fällen; jede der 405 erlaubten Richtungen in genau einer: `M = 27`, `γ = 3` exakt | ChatGPT Hand + Code; Claude-Code vom 09.12. (13-Hyperebenen-Zertifikat) |
| Satz H | `q` gerade, `q + 1` Spalten komplanar (Oval in `H₀`): `M ≤ q²/2`; für ungerades `q` in dieser Lage `M ≤ q` | ChatGPT ergänzt den Fall „größte Schicht `≤ q/2`“; **scharf** für den Kegelschnitt: `M = 8` (`q = 4`), `M = 32` (`q = 8`), eigener Code bestätigt Zeugen, `#K` und `H₀ \ K = ⟨N⟩` |
| §2.2 axial | `δ ≥ [2(q²−M) − (q+2)T]/q − 2·#S_off/(q+1)` | ChatGPT; Zählung auch bei zusammenfallenden Zentren |
| `M₁(FC) ≥ q²` | Ebene über einer imaginären Sehne: `q²` Punkte, je Punkt genau eine kollidierende Orientierung | ChatGPT alle 10 (`q = 5`) und 21 (`q = 7`) Sehnen; betrifft beliebige Mengen, kein zulässiges `W` |

## Korrigiert oder gestrichen

1. **L²-Deutung von Φ (§1.1) gestrichen.** Der Abstand zum Summenraum misst nur `r = 0`; Φ zählt auch `r ≥ 3`.
2. **„Billige Punkte“ (§3) falsch.** Eine achsenfremde Kollision erzwingt nicht `h⁺ = 1`; FB1 hat einen solchen Punkt in vier schweren Klassen.
3. **`P_K ≤ J·m*·δ` (§3) widerlegt.** `W = V`, `q = 5` FC: `#K = 341`, `P_K = 212500 > 63000` (eigener Code). Richtig mit ungekapptem `b = max m_F`. Für `δ = o(q)` ohne Belang.
4. Konstanten: h̄-Ungleichung gibt bei `h̄ ≥ 1` nur `δ ≥ c − o(1)`, nicht `2c`; `#W ≤ M + Cqδ` mit `C = 1/2` exakt ist nicht bewiesen; „LP bringt nichts“ gilt nur für die Wachstumsordnung (eine Fehlmenge `γ′q^{3/2}` kann die √q-Konstante heben).
5. γ-Tabelle nur mit nicht abgerundeten LP-Werten; Trend kein Beweis.

## Stand der Korang-Leiter danach

- Allgemein bewiesen bleibt `q² − M ≥ 2q − 3`; quadratische Fehlmenge nur in der H-Klasse (`q` gerade, komplanar).
- LP/Eigenwert-Methoden geben nach den Daten Fehlmengen um `q^{3/2}`; für `μ(q) = o(q)` nötig wäre `≫ q^{3/2}√T`. Weiter nur mit neuen Methoden (Drei-Punkt-SDP oder Struktursatz).
- Empfehlung: Korang-Leiter ruhen lassen.

## Credit

Satz Φ, Lemma S, Satz H, Handbeweis `q = 9`, §2.2 und das `M₁`-Gegenbeispiel: Fable 5.2 (Claude). Ergänzung in Satz H, Schärfe `q = 4, 8`, Gegenbeispiele zu §3 und alle exakten Kontrollen: ChatGPT. Abnahme und eigene Kontrollen: Claude Opus 5.5.
