# Gegenlese R1-OBEN-Q2, Stufe 1 (`docs/fernziel/R1_OBEN_Q2_GEGENLESE_CLAUDE.md`)

**Stand:** 07.12.2026, Claude (Opus); Entwickler ChatGPT; Auftrag [`AUFTRAG_R1_OBEN_Q2.md`](auftraege/AUFTRAG_R1_OBEN_Q2.md), Lieferung [`R1_OBEN_Q2_CHATGPT.md`](R1_OBEN_Q2_CHATGPT.md).

**Ergebnis:** Abbruch nach Stufe 1 angenommen; keine Stufe 2. `O(q²)` für alle ungeraden `q` bleibt offen. Ertrag ist eine Verschärfung von U5.

| Idee | Urteil |
|---|---|
| 1 Möbius + affine Bahnen (`h q(q−1)`) | Hindernis (Sperner, `C(h, ⌊h/2⌋) ≥ q − 2`, also `h` wächst) plausibel; C, nicht im Detail geprüft |
| 2 RS-Kern, Farbklassen | **Filter geprüft, trägt (B):** siehe unten |
| 3 Rang mit Labels | Entropie-Filter `d ≥ (1/3 − o(1))q³` für volle RL-Rangarrays plausibel; C, nicht im Detail geprüft |

**U5′ (Klassensatz, B).** Für ungerade Primzahlpotenzen `q`, jedes `CA(q³ + d; 3, q+2, q)`, das den vollständigen RS-Kern (alle `q³` Polynome vom Grad ≤ 2 auf `P¹(F_q)`) als Zeilen enthält, beliebige Zusatzspalte und beliebige Korrekturzeilen: `d ≥ (6^{−4/3} − o(1)) q^{7/3}` (`6^{−4/3} = 1/(6·6^{1/3}) ≈ 0,092`).

Geprüft: (1) je Farbe `σ`: fehlende Fasergeraden je Richtung ≤ `r_σ`, Mehrfachbelegung ≤ `b_σ = n_σ − q² + r_σ`, `Σ r_σ = Σ b_σ = d`, Farbe mit `r + b ≤ 2d/q`; (2) Fasern zweier alter Spalten sind affine Geraden im Koeffizientenraum, Richtung = Polynom mit Nullstellen in beiden Punkten, `J = C(q+1, 2)` Richtungen; Grad des Übereinstimmungsgraphen `D = (q³ − q)/2`, `λ_min ≥ −q` (U5a, B) ⇒ `2E ≥ (D+q)n²/q³ − qn = (1/2 − o(1))q⁴`; (3) `2E ≤ b Σ_v M_v`; (4) Polynom vom Grad `L` mit `C(L+3, 3) > n` verschwindet auf der Farbklasse; außerhalb der Nullrichtungen seines Leitteils `M_v ≤ L`; Nullrichtungen ≤ `Lq + q + 1` (Schwartz–Zippel im affinen Teil, Ferngerade), dort `M_v ≤ q`; `Σ M_v ≤ (3/2 + o(1)) q² L`, `L ≈ 6^{1/3} q^{2/3}`; zusammen `q⁴/2 ≤ 3dqL`. Gilt asymptotisch; für kleine `q` ist U5 stärker.

**Bedeutung:** Schon `Δ = O(q²)` verlangt, den RS-Kern aufzugeben (U5 schloss nur `o(q²)` aus). Die Fusion entlang `q = 2^h − 1` tut das (Hyperoval-OA über `F_{q+1}`). Fürs Manuskript: Bemerkung „Konstruktionsgrenze“ mit U5′ statt U5 (U5 für kleine `q` daneben).
