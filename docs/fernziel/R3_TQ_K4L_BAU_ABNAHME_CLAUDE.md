# Abnahme: Fable K4L (Schrankenseite) und ChatGPT KORANG4-BAU (Bauseite) — 09.12.2026

- **Prüfer:** Claude (Opus, Orchestrator R3/R4), Autor keiner der beiden Lieferungen.
- **Lieferungen:**
  - [`claude/R3_TQ_K4L_FABLE.md`](claude/R3_TQ_K4L_FABLE.md) (Fable 5.2, Batch; Auftrag [`AUFTRAG_FABLE_K4L.md`](auftraege/AUFTRAG_FABLE_K4L.md)).
  - [`R3_TQ_KORANG4_BAU_CHATGPT.md`](R3_TQ_KORANG4_BAU_CHATGPT.md) (Auftrag [`AUFTRAG_CHATGPT_KORANG4_BAU.md`](auftraege/AUFTRAG_CHATGPT_KORANG4_BAU.md)).
- **Gegenlese über Kreuz:** ChatGPT hat Fable gelesen: [`R3_TQ_GEGENLESE_K4L_CHATGPT.md`](R3_TQ_GEGENLESE_K4L_CHATGPT.md) (Auftrag [`AUFTRAG_CHATGPT_GEGENLESE_K4L.md`](auftraege/AUFTRAG_CHATGPT_GEGENLESE_K4L.md)). Die ChatGPT-Lieferung habe ich selbst von Hand gelesen.
- **Eigener Code:** [`abnahme_k4l_bau_check.py`](../../scripts/fernziel/ideen/abnahme_k4l_bau_check.py), Ausgabe [`ideen/ABNAHME_K4L_BAU_AUSGABE.txt`](ideen/ABNAHME_K4L_BAU_AUSGABE.txt) (`python3 -I`, eigene Körperarithmetik, Liefercode nicht benutzt).

## 1. Fable K4L

| Aussage | Lieferung | Gegenlese ChatGPT | Eigene Prüfung | Status |
|---|---|---|---|---|
| **Satz K4′** | `q²(q−1) + (q²+q−1)δ₄ ≤ J·δ₄(δ₄+1)`, gewichtete Bilanz `Σ_σ C(r_σ,2)X_σ ≥ …` | richtig; Fall abhängiger Paare im Schluss ergänzt | Bilanz an `W34` exakt (474 = 474); Schranken 2, 2, 3, 4, 4, 4 (`q = 3, 4, 5, 7, 8, 9`) gleich | **B** |
| Folge `q = 5` | für jedes `Λ`: `#W ≥ 28` | richtig | gleich | **B** |
| Hyperebenen-Lemma | Sekanten überdecken `P(H)` ⇒ `δ₄ ≥ q` | richtig (zwei verschiedene Spaltenpunkte nötig) | gelesen | **B** |
| **Satz FA** | `q` Punkte auf einer Geraden plus zwei ⇒ `δ₄ ≥ q` | richtig; Rang-4-Annahme (windschiefe Lage) explizit nennen; Innenpunkt im Gleichheitsfall ausschreiben | Lemma 1, Schritte 1–5 von Hand; Prüfwerte `q = 3` (exakt 3), `q = 4, 5` verträglich | **B** |
| Folge F0 (`q = 5`) | `30 ≤ min #W ≤ 34` | richtig | gleich | **B** |
| **Satz FA⁺** | `δ₄(FA) ≥ q(q−1)κ/(3κ+2q)`, `κ ≥ ⌈√q⌉`, prim `κ ≥ (q+1)/2` | richtig; Zitate Bruen 1971 (SIAM J. Appl. Math. 21, 380–392) und Blokhuis 1994 (Combinatorica 14, 111–114) passen | Blockier-Argument `T ∪ {d₀}` von Hand | **B** (mit Literatur) |
| §1.2, „genau `r(r−1)`“ | | falsch, richtig ist „bis zu“ | – | korrigiert |
| §2.1, Summenformel `Σ‖μ_ij‖² ≥ q²(q−1) + δ(q²−q−4)/2` | | richtig | – | **B** |
| §2.1, „im Mittel `≥ 2q + δ`“ | | **falsch** | FB1-Zeuge `q = 3`: Mittel 2 statt 8; FA-Zeuge: 3,4 statt 9 | widerlegt |
| §2.1, „`m_F ≤ 2` überall unmöglich“ | | **falsch** ohne Größenbedingung | FB1-Zeuge `q = 3`, `δ = 2`: nur Belegungen 1 und 2 | widerlegt; richtig nur für `δ = o(q²)` |
| §2.1, Haufen | `≥ 2q/δ` | richtig nach Reparatur: es gibt **ein** Paar mit `max m_F ≥ (2 − o(1))q/δ` | – | **B** (repariert) |
| Stern-Skizze | | nachvollziehbar, kein Bau | – | Skizze |
| FB1 `δ₄ ≥ q − O(√q)` | | Skizze | – | Skizze |

## 2. ChatGPT KORANG4-BAU (von Hand gelesen)

| Aussage | Lieferung | Eigene Prüfung | Status |
|---|---|---|---|
| Reduktion auf Blockiermengen (§1.1) | `W(T)` mit Blockiermenge `T ⊂ PG(2,q)` in einer Hyperebene `H`; Spalten `(p_i, 1)` mit Differenzrichtungen außerhalb `T` | von Hand: `U_ij ∩ H = F_q(p_i − p_j)`, jede Nebenklasse schneidet `H` in einer affinen Geraden dieser Richtung, `W(T)` trifft sie | **B** |
| Rédei-Blockiermenge `T_f` (§1.2), Spaltenlage (§1.3) | `#T_f = q + m_f`, `L = 4q − 1`, triviale Periode | von Hand (Steigungsargument); Code: `L` und Zulässigkeit in allen sechs Fällen | **B** |
| **Familien (§1.4)** | Frobenius: `δ₄ = (q−1)((q−1)/(r−1) − 1)`, für `q = r²`: **`δ₄ = (q−1)√q`** (Baer-Unterebene); Zweisteigung (ungerade `q ≥ 5`): `δ₄ = (q²−1)/2` | Formeln gegen alle sechs Instanzen: 6, 12, 24, 42, 24 stimmen; Code: 0 fehlende Nebenklassen, Stabilisator 1 | **B** |
| Ebenenkern (6) | affine Zweiebene `E ⊆ W` ⇒ `δ₄ ≥ q² − q` | von Hand: Quotient `V/E₀` hat nur `q + 1` Richtungen, ein Paar trifft `E₀`, dort deckt `E` höchstens `q` von `q²` Nebenklassen | **B** |
| Kegel-Schranke (7) | `W = W(T) ⊆ H` ⇒ `δ₄ ≥ (q−1)⌈√q⌉` | von Hand: höchstens eine Spalte in `H`; `T` ist Blockiermenge; Bruen-Zählung `(c−1)² ≥ q` nachgerechnet | **B** |
| Code-Prüfung `q = 3, 4, 5, 7, 8, 9` | alle zulässig, kein Rekord | gleich mit eigenem Code (eigene Körper, eigener Nebenklassen-Test) | **B** |

## Urteil

- **Abgenommen:** K4′, Hyperebenen-Lemma, Satz FA, Satz FA⁺ (Fable); Familien, (6), (7) (ChatGPT). Alle als **B** in THEOREMS §4.
- **Nicht übernommen:** Fables Mittelwertsatz und das Verbot `m_F ≤ 2` in §2.1 (widerlegt), Stern- und FB1-Skizzen.
- **Stand der Frage `μ(q) = min δ₄`:**
  - unten `√(2q) + ½ − o(1)` (K4′), für alle `q`;
  - oben `(q−1)√q` für quadratische `q`, `(q²−1)/2` für Primzahlen (Bauten);
  - nicht einmal `μ(q) = O(q)` ist belegt. Eine periodische Bauweise vom Korang 4 schlägt die bekannte Ordnung `q^{q−1}` also bisher nicht.
- **FA ist asymptotisch die falsche Lage** (`δ₄ = Ω(q^{3/2})`, prim `Ω(q²)`). Der Rekord bei `q = 5` ist ein Effekt kleiner `q`.
- **Rekordchance:** `q = 5` mit F0 nur bei `#W ∈ {30, …, 33}`; `q = 4` mit FA nur bei `#W = 20` exakt; jede andere Lage bei `q = 4` braucht `#W ≤ 20`, nach K4′ möglich ab 18.
- Zu mir: Meine Vorprüfung hatte die `L`-Vermutung als „nirgends verletzt“ gemeldet; das bleibt richtig, die Vermutung ist aber weiter offen.

## HANDOVER

```
HANDOVER
run: ABNAHME-K4L-BAU (09.12.2026)
branch: claude/abnahme-k4l-bau-2 (auf PR #321)
result: K4' B (q=5: #W >= 28 jedes Lambda); Satz FA B (delta4 >= q; F0 30 <= min #W <= 34); FA+ B (Omega(q^{3/2}), prim Omega(q^2)); Bau B: delta4 = (q-1)sqrt q fuer q = r^2, (q^2-1)/2 prim; (6), (7) B; Fable 2.1 Mittelwert und m_F <= 2 widerlegt
evidence: Gegenlese ChatGPT; eigener Code (6 Bauten, W34-Bilanz, Zeugen q=3); Hand
verified: verifiers/ unveraendert
unverified: L-Vermutung; Stern; FB1-Skizze; Ordnung von mu(q)
deviations: keine
next: Entscheidung Justus: Korang-Leiter weiter (allgemeine Lage, mu(q) = O(q)?) oder ruhen lassen; Ergebnis KORANG4-SUCHE Durchgang 2 abwarten
```
