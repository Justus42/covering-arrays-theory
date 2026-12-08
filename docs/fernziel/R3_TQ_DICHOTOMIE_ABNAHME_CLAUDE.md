# Abnahme: Auftrag K (ChatGPT) und Fable-Batch Dichotomie — 08.12.2026

- **Lieferungen** (unverändert):
  - [`R3_TQ_DICHOTOMIE_CHATGPT.md`](R3_TQ_DICHOTOMIE_CHATGPT.md) (K)
  - [`claude/R3_TQ_DICHOTOMIE_FABLE.md`](claude/R3_TQ_DICHOTOMIE_FABLE.md) (Fable). Batch `msgbatch_015JH…`, Denkstufe high, vollständig in einem Lauf, etwa 2,30 $.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Prüfung:**
  - Alle Schritte von Hand.
  - Fables Zwischenaussagen aus D4 gegen den Text von D (§D4 „Rollen“) abgeglichen.
  - Integral `I` und Konstantentabelle numerisch nachgerechnet: Simpson gegen die geschlossene Form, dazu mit dem exakten Nenner `qJ(1 − ρ̄/3) + q + 1`.
  - Den Code von K nicht erneut ausgeführt. Er braucht Node.js; seine Arraywerte decken sich mit der schon abgenommenen Messung.

## Fable: `Δ ≥ 3,0008·q^{q−2}` für `q ≥ 10⁸` (echte Arrays)

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| Q1 Kirschenungleichung | `Σ nzh ≥ Σ zh − Σ_{Z∪H} m_F` | von Hand. Jede Kirsche liegt an genau einem `(p, a)`. `C(z,2) + C(h,2) ≥ zh − (z+h)/2`. Jede Fläche wird an zwei Achsen gezählt | **B** |
| Q2 Fall b | `nzh(C) ≤ 6 k_C` in jedem Schnitt | von Hand: `C(j,2) ≤ j` für `j ≤ 3`, `Σ_𝒩 m_F ≤ 6k_C` | **B** |
| Q2 Fall a | guter Schnitt: `zh − nzh ≥ (2 − 84u)q − 2` | von Hand: Bilanz `nzh ≤ Σ j_p − 4·str + t₃`. Ein Punkt in `X* ∩ Y*` hat nur `nzh = 1 ≤ j_p − 2`, schadet also nicht. Benutzt D4: (i) `k`-Intervall; (ii) Restebenen der H-Klassen haben Überschuss `≤ 5uq` (D, Rollen: `k − q + D_* + 1`, normiert `≤ 5u`); (iii) mindestens `(1−8u)q` Zweierflächen mit Punkten in `X*` bzw. `Y*` (D, Menge `I`, `2|I| − k`) | B (stützt sich auf D3/D4, Abnahme C/D: B) |
| Q3 | Anteil schlechter Schnitte `≥ (1−42u)/(4−36u) − 1,13/q`, bei `u = 1/100` etwa 0,159 (D: `4,3·10⁻⁵`) | nachgerechnet, einschließlich der Zahl guter Schnitte `≥ K_g/((1+2u)q)` | B |
| Q4 Bilanz | `(qJ+q+1)d = (q−1)B + n₀ + Z + G + qP₁` und `Z + G ≥ ρ̄·qJd/3` (`Σ T_C = Σ C(t,3) ≤ (n/3)G`) | von Hand; das ist K4a. An den Messwerten `q = 4, 5` exakt (Fables Handprüfung, Zahlen stimmen mit der Messung) | **B** |
| Q4 Konstante | `c = 3,0008` (`q ≥ 10⁸`), `3,0023` (`10⁹`), `3,0028` (`10¹⁰`), Grenze ≈ 3,0030 (abgerundet; Korrektur nach Gegenlese L: zuvor hier aufgerundet 3,0024/3,0029/3,0031) | `I = 0,00206095` per Simpson gleich der geschlossenen Form. Tabelle nachgerechnet, mit exaktem Nenner gleich: 3,000837 / 3,002381 / 3,002869 | **B** |
| Decke | Mit D4 (`u ≤ 1/100`) höchstens 3,0075, Schwelle nicht unter `4·10⁶` | plausibel | — |

**Urteil:** Ich halte den Beweis für richtig. Er verbessert D deutlich: statt `3 + 10⁻⁷` ab `2,5·10¹⁹` jetzt `3,0008` ab `10⁸`. Er gilt nur für echte Arrays, weil Q1 gemeinsame Punkte der Schnitte braucht. Er stützt sich auf zwei Zwischenaussagen aus dem Beweis von D4. Diese habe ich am Text von D geprüft, nicht neu bewiesen. Weil das Ergebnis neu und für das Manuskript wichtig ist: **unabhängige Gegenlese empfohlen**, bevor es als B in THEOREMS steht. *Nachtrag:* Gegenlese L (ChatGPT) bestätigt alle fünf Prüfpunkte, siehe [Abnahme L](R3_TQ_GEGENLESE_Q_ABNAHME_CLAUDE.md).

## K (ChatGPT): robuste isolierte Seite, nichtisolierte Seite offen

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| K1 | robuste Exklusivität: Saubere Zeugen von `F` meiden `π_i(H)` jeder Nachbarfläche; Geradenkapazität mit `r_F + r_H` | von Hand. Kernschritt: Der Punkt auf `L` liegt im Gitter der Singleton-Fläche `F_jl(p)`, ist also `p` | **B** |
| K2 | lokale Schnittschranke `ρ_C ≥ (2R₍₁₎ + R₍₂₎)/q` aus sauberen Inzidenzen | von Hand: `|π_j(H)| ≤ q − R_i`, `ab − m ≤ min(a,b)(m−1)` | **B** |
| K3 | `2k_C + s_C ≤ q + b_C`, `ρ_C ≥ 3 − 3/(2−θ) − 3/q` | von Hand | B |
| K4 | `S₂` hat `ρ = 1` bei fast keinem sauberen Zeugen. Eine naive Mehrkostenbuchung für nichtisolierte Schnitte ist falsch | nachgerechnet | B |
| Teil 2 | nicht begonnen (Abbruchregel) | — | offen |

K liefert brauchbare lokale Werkzeuge, aber keine Konstante. Fable hat die nichtisolierte Seite auf anderem Weg umgangen: über Kirschen und die Struktur guter Schnitte aus D4, nicht über I2/I3.

## HANDOVER

```
HANDOVER
run: ABNAHME-DICHOTOMIE (08.12.2026)
branch: claude/fable-dichotomie-1208
result: Fable Q1-Q4: echte Arrays Delta >= 3,0008 q^{q-2} fuer q >= 10^8 (3,0028 ab 10^10), B nach Handpruefung, stuetzt sich auf D3/D4 (Zwischenaussagen am D-Text geprueft); K: K1-K4 B, keine Konstante
evidence: Handpruefung; numerische Nachrechnung I und Tabelle (Simpson, exakter Nenner)
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: unabhaengige Gegenlese von Q1-Q4 und der D4-Zwischenaussagen; Code K nicht erneut ausgefuehrt (Node)
deviations: keine
next: Gegenlese Fable Q1-Q4 durch ChatGPT (klein); danach Eintrag in THEOREMS und Manuskript
```
