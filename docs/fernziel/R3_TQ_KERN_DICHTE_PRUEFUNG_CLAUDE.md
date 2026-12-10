# Prüfung KERN-DICHTE (ChatGPT) durch Claude — Handprüfung, 10.12.2026

Prüfling: [`R3_TQ_KERN_DICHTE_CHATGPT.md`](R3_TQ_KERN_DICHTE_CHATGPT.md). Gegenlese durch eine andere Modellfamilie (Claude Opus 5.5, Orchestrator). Jeder Schritt von Hand nachgerechnet; **kein eigener Code** (Budget). Die endlichen Kontrollen von ChatGPT (`q = 4` vollständig, `q = 8 … 64` symbolisch) liegen im Bericht.

| Stelle | Prüfung | Urteil |
|---|---|---|
| §1.2 Permutationskern, (Q1) | `x` liegt auf einer ausgewählten `b`-Geraden ⇔ `x` ohne Koordinate `b` ist eine Permutation; dann kommt genau ein Symbol doppelt vor, und genau dessen zwei Positionen sind entfernbar: Grad 2, sonst 0. | bestätigt |
| §1.2, (Q2) | Zwei Permutationswörter, die in `q−1` Stellen übereinstimmen, sind gleich. | bestätigt |
| §1.3 nicht polynomiell | G.6: `H′ ≥ 2^{q−1}/(q+1)`. Meine Vermutung `q(q−1)(q−2)` war damit von vornherein falsch; `q! = q(q−1)(q−2)` nur für `q = 3, 4`. | bestätigt (eigener Fehler) |
| §2.2 Quotient `AG(2,q)`, `q = 2^a` | `tX + t² = sX + s²` ⇔ `(t+s)X = (t+s)²` ⇒ Schnitt `(t+s, ts)`; kein dritter Parameter; Schnitte mit `X = 0` in `(0,t²)` verschieden (Frobenius bijektiv). `φ(e_t) = (1,t)` ist Richtung von `g_t`, `φ(e_∞) = (0,1)` von `g_∞`. (Q2): Änderung einer festen Koordinate `c` verschiebt das Bild um `v·φ(e_c)`, nicht parallel zu `g_b`. | bestätigt |
| §2.3 Label konstant auf eigener Geraden | `x_b ↦ x_b + v`: `Ψ` ändert sich um `b∧v`, `b∧X` ebenso; Summe `0`. Bei `∞` keine Änderung. | bestätigt |
| §2.3 gleiche Labels am Schnittpunkt | `X = b+c` ⇒ `λ_b + λ_c = (b+c)∧(b+c) = 0` (alternierend); mit `∞`: `X = 0`. Daher Behalten/Streichen beider Geraden zugleich, (Q1) bleibt; (Q2) wird vererbt. | bestätigt |
| §2.4 `Ψ|_W` surjektiv | `w_0 = w_t = u`, `w_∞ = tu`: `φ(w) = (0,0)` in Charakteristik 2, `Ψ(w) = t∧u`; mit `t = e_i`, `u = e_j` alle Basiselemente von `∧²V`. | bestätigt |
| §2.4 gleiche Klassengrößen | Feste `b`, `z ∈ g_b`: ausgewählte `b`-Geraden ↔ Punkte von `x₀ + W` (Bijektion Gerade → `g_b`); dort ist `X` konstant, `λ_b = λ_b(x₀) + Ψ(w)`. Jede Faser hat `|W|/2^D = q^{q−1}/2^{a(a−1)/2}` Elemente. | bestätigt |
| §2.5 Dichte `q^{q−3}` | `D = a(a−1)/2 ≥ 2a` ⇔ `a ≥ 5`; `2^{D−2a}` Labels geben `q^{q−1}/2^{2a} = q^{q−3}`. | bestätigt |

**Urteil: B** für §1.2, §2.2–§2.5 (Handprüfung Claude + Code ChatGPT). Charakteristik 2 wird an zwei Stellen wesentlich gebraucht (Schnittpunktformel, Auslöschung `2·b∧v = 0`).

**Reichweite.** Nur `q = 2^a`, `a ≥ 5`; ungerade `q` offen. Gezeigt ist: (Q) hat auf dieser Folge die Antwort Ja; Lemma Z im Bereich (R) kann nicht aus (Q1)/(Q2) allein folgen. Nicht gezeigt: Belegbarkeit eines Kerns, Verträglichkeit über alle `i`, ein Array.
