# Abnahme-Urteilsliste: Kette TEILPERM → GERADENEINFACH (10.12.2026) — Claude

Urteile des Prüfers (Claude Opus 5.5) zu allen Lieferungen vom 10.12.2026, Grundlage: die jeweilige Gegenlese durch eine andere Modellfamilie und Stichproben von Hand. Diese Liste ist die Vorlage zum Einpflegen in THEOREMS §4, STATUS, ANSAETZE, RUN_LOG und Übergabe; sie ersetzt keine Gegenlese. Abkürzungen: **B** = bewiesen und gegengelesen; **B-r** = rechnergestützt (Code + Rohausgabe); **S** = Skizze; **O** = offen.

| # | Ergebnis | Quelle (Lieferung) | Gegenlese | Urteil | Präzisierung / Reichweite |
|---|---|---|---|---|---|
| 1 | C1 für leere und belegte Geraden; `K ≤ k−1` | `claude/R3_TQ_TEILPERM_GLOBAL_FABLE.md` §1.2 | `R3_TQ_GEGENLESE_TEILPERM_CHATGPT.md` | B | — |
| 2 | C2: `m ≤ (q+1)/2`; Ausschluss `k = 2` | ebd. | ebd. | B | altes `m ≤ q/2` nur bis auf Randlage `m = (q+1)/2` bei ungeradem `q` |
| 3 | Würfelmoment, Satz D.2–D.4 (exaktes `𝔓₃`) | ebd. §1.4 | ebd. | B | — |
| 4 | Teilbarkeit; kein `𝔓_k` für Primzahlen `q ≥ 2k²` | ebd. §1.1 | ebd. §4.2 | B | nur exakte Gleichmäßigkeit |
| 5 | kein `𝔓₃` für `2 ≤ q ≤ 100 000`; F1-Kandidaten `k = 4…8` | ebd. §3 | ebd. §4.3 | B-r | Fables Schluss Z. 170 (endlich ⇒ alle `q`) unzulässig; Rechnung nur ChatGPT |
| 6 | C2^w, Bilanz `d ≥ (4−o(1))q^{q−2}` in `𝔓^rob` | `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` | `R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` | B | exakter Vorfaktor `4(q−1)q²/(q³+q+6)` |
| 7 | Satz D^rob unter (R) | ebd. §1 | ebd. §2 | B | `G_u` = Kreise **und isolierte Ecken** |
| 8 | Lemma G.5, G.6; Satz Aff | ebd. §2 | ebd. §3–§4 | B | (Q) nur für **nichtleere** Familien; Parität direkt bewiesen |
| 9 | Doppel-Dreibein (`ε ≤ 1/4`, lokal) | ebd. | ebd. §5 | B | nur lokal im 3-Würfel |
| 10 | F3: `H′_min = 6` (`q = 3`), `24` (`q = 4`) | `R3_TQ_F3_KERN_CHATGPT.md` | — (ChatGPT selbst) | B-r | UNSAT ohne DRAT-Zertifikat; Zweitprüfung durch andere Familie offen |
| 11 | Permutationskern `H′ = q!`; binäre Zerlegung, `H′ = q^{q−3}` für `q = 2^a`, `a ≥ 5` | `R3_TQ_KERN_DICHTE_CHATGPT.md` | `R3_TQ_KERN_DICHTE_PRUEFUNG_CLAUDE.md` (Hand) | B | nur `q = 2^a`; ungerade `q` offen; polynomielle Kerne durch G.6 ausgeschlossen |
| 12 | Lemma Bel (Belegung 3-Würfel-lokal) | `claude/R3_TQ_KERN_BELEGUNG_FABLE.md` §1 | nicht gegengelesen | S | — |
| 13 | Lemma W, W1 (`(R)` leer für `q = 4, 5, 7`), W3, Lemma N, Lemma Δ | ebd. §2 | `R3_TQ_GEGENLESE_KERN_BELEGUNG_CHATGPT.md` | B | Lemma N: `d = Θ(q^{q−2} + n₀/q³)` uniform; W-Summen nur global |
| 14 | F4-A: `q = 3`, Klasse bei `N = 33` nichtleer (`n₀ = 0`, Profil W2, ca-tools-`CA(33;3,6,3)`); `N = 34, 35` UNSAT | `R3_TQ_F4A_CHATGPT.md` | Zeugen nachgezählt in `R3_TQ_GEGENLESE_N0_MECHANISMUS_CHATGPT.md` §4 | B-r | `N ≤ 32` per Inzidenzbeweis (B); UNSAT ohne DRAT |
| 15 | C1^w in Spielraumform; **Lemma E** (ganze robuste Klasse) | `claude/R3_TQ_N0_MECHANISMUS_FABLE.md` | `R3_TQ_GEGENLESE_N0_MECHANISMUS_CHATGPT.md` | B | Lesart Z. 61 auf feste leere Gerade beziehen |
| 16 | **Satz L:** (R) leer für jedes `q ≥ 4` | ebd. | ebd. §3 | B | Lemma Z in (R) leer erfüllt; Schritte 4–5 zusätzlich von Claude nachgerechnet |
| 17 | Messung: echte Arrays (`q = 4`: 340, `q = 5`: 4250) außerhalb der robusten Klasse | `R3_TQ_LEMMA_E_MESSUNG_CHATGPT.md` | — | Messung | ca-tools `0030f9b` (bei `q = 4` neuere Stände 328) |
| 18 | C1\*, B\*, E\*, L\*, L\*.b (Typterme, geradeneinfach) | `claude/R3_TQ_GERADENEINFACH_FABLE.md` | `R3_TQ_GEGENLESE_GERADENEINFACH_CHATGPT.md` + `_CODE.md` | B | `binom(t−1,2)` polynomial lesen |
| 19 | **Satz P** (Preisformel), P.b/P.c; **Satz F**: Lemma Z (geradeneinfach) ⟺ Fenster `T̄ = O(1)`, `m̃ = Ω(q)`, `n₀ = O(q^{q+1})` leer | ebd. §2 | ebd. §4 | B | P.a: Monotonie nur bei festem `n₀` |
| 20 | Dichotomie D1 (`T̄ → ∞ ⇒ ω`) | ebd. | ebd. | B | — |
| 21 | Dichotomie D2 | ebd. | ebd. §4.4 | B nach Reparatur | nur in Maximum-Fassung: `d/q^{q−2} → ∞ ⟺ max{q/m̃, n₀/q^{q+1}} → ∞` (bei `T̄ = O(1)`) |
| 22 | Lemma Z für geradeneinfache Arrays; Bereich unter (R); nicht geradeneinfache Arrays | — | — | O | Engpass: Strukturterme `Θ_part`, `Θ_D` in L\* |

**Gesamtstand Punkt (ii):** Im starren Bereich (R) erledigt (Satz L). Für geradeneinfache Arrays exakt reduziert auf die Leere eines Fensters (Satz F). Offen: das Fenster, nicht geradeneinfache Arrays, und die Punkte (i) fast volle Flächen mit `δL ≥ 1` und (iii) Schwelle `√q ≲ L < q/2` aus der Übergabe vom 11.12.

**Offene Zweitprüfungen (andere Familie als ChatGPT):** Nr. 5, 10, 14 (rechnergestützt). Nicht dringend; vor einer Einreichung nötig.
