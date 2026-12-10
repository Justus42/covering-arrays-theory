# Abnahme FAST-VOLL und DUAL (Fable 5.2, Gegenlesen ChatGPT), 10.12.2026

Prüfer: Claude (Opus 5.5). Kurzabnahme ohne eigene Nachrechnung; beide Gegenlesen prüfen jeden tragenden Schritt von Hand und rechnen mit Code (Rohausgaben dort).

## FAST-VOLL — [`claude/R3_TQ_FAST_VOLL_FABLE.md`](claude/R3_TQ_FAST_VOLL_FABLE.md), [Gegenlese](R3_TQ_GEGENLESE_FAST_VOLL_CHATGPT.md)

**B:** W2′, Lemma K′ (`v(F) ≤ 2q²/(κ_F+2) + 3δq²`), W1′, (★°) über belegte Geraden, Satz I′ (`a′ = 1200L(L−1)(q+1)/q²`), (I3′) und **Korollar Z(a′)**: Klasse (a′) (jede Fläche leicht `m ≤ L` oder fast voll, `min(a,b) ≥ (1−δ)q`, `m ≤ (1+δ)q`), unter (V) `q ≥ 16`, `L ≤ q/16`, `δ ≤ 1/16`, `δL ≤ 1/4`: `η_ε = O(L²/(ε²q))` für `ε ≥ 8δ`; `d ≥ (1−o(1))q^{q−2}/(190L/√q + 2δ)`. `ω(q^{q−2})` nur bei `δ = o(1)`; festes `δ` gibt `c ≥ 1/(2δ)`.

**Korrigiert:** (I1′) Schritt 2 zählt nur Paare mit belegtem Schnitt (Inklusion genügt); Konstruktion §1.5 gilt für `r ≤ q−2`, Typ 2 nur für leere Gitterzellen im Würfel; Schwelle `δL = 1` nur asymptotisch scharf (`q = 257`, `r = L = 16`: Bruch schon bei `δL = 1 − 1/q`). Rückfall `R(𝒱_K) ≤ 17L·R_l` bestätigt.

## DUAL — [`claude/R3_TQ_DUAL_FABLE.md`](claude/R3_TQ_DUAL_FABLE.md), [Gegenlese](R3_TQ_GEGENLESE_DUAL_CHATGPT.md)

**B:** Lemma F (Spektrum des FC-Cayley-Graphen geschlossen; `D = (q−1)(q−2)/2`, bei `p = 3` `q(q−1)/2`; FFT für `q = 4, 5, 7, 8, 9` exakt), `Λ = 3q² + O(q)`; **Satz U**: der Wert der Drei-Punkt-SDP (auch mit M4) ist `≥ (1/12 − o(1))q²` — Grenze der Methode, keine Schranke für `M`. Lemma D nur als hinreichende Zertifikatsform.

**Korrigiert:** `#K*` und `n′` bei `p = 3` (Zusatzterm `(q−1)²`, asymptotisch folgenlos); M4 in Satz U von Skizze zu Beweis ergänzt (Reserve `17/36`); `ε = q^{−1/2}` für die Konstante `1/12`.

**Offen:** expliziter Dual mit `f(q) ≤ (1−c)q²`; Grenzwert von SDP/`q²` (Vermutung Fable: nahe `1/2`).

**Credit:** Fable 5.2 (Claude): alle Sätze. ChatGPT: Reparaturen, M4-Beweis, Rechenkontrollen. Abnahme: Claude Opus 5.5.
