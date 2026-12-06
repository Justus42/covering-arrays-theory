# Gegenlese R1-METHODENGRENZE (`docs/fernziel/R1_METHODENGRENZE_GEGENLESE_CLAUDE.md`)

**Stand:** 07.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Auftrag: Prompt vom 06.12. abends (im Chat; Inhalt: Modell, Satz mit explizitem `q₁`, Bemerkung zur Reichweite, ≤ 2 Seiten). Gegenstand: [`../manuskript/R1_METHODENGRENZE.tex`](../manuskript/R1_METHODENGRENZE.tex), [`R1_METHODENGRENZE_CHATGPT.md`](R1_METHODENGRENZE_CHATGPT.md). Prüfsummen fehlten erneut in der Lieferung; SHA-256 der eingegangenen Dateien im Commit.

| Schritt | Urteil |
|---|---|
| Modell `𝓜(q,d)`: ganzzahlige Profile, Dominanz `m_J ≤ δ_ij ≤ e_i`, (4.1) je Profil, vier Mittelwertbudgets | sauber; echte CA liefern zulässige Punkte (`d_𝓜 ≤ Δ`) |
| Untergrenze `d_𝓜 > q^{3/2}/3` (`q ≥ 101`): K4-Beweis nutzt nur Dominanz, (4.1), Budgets | trägt; ab `q ≥ 81` ebenso |
| Typgrößen `L₀, L₁, L₂` für `t = √q ≥ 1000`: `(L_i − j)/t` in `[.74,.75]`, `[1.99,2]`, `[11.98,12]` | nachgerechnet (Rest ≤ `3/t`, `4/t`, `14/t`) |
| Boxen für `a_i, c_i`; `U ∈ (.99, 1.01)`, `V ∈ (3.98, 4.02)` | nachgerechnet |
| Positivität: Steigungen von `P₀` (< 4 zu `P₁`, > 11 zu `P₂`, Ziel in `(4, 11)`), `a₀ < U < a₁ < a₂` | trägt; Ziel liegt im Kegel vor der Kante `P₁P₂`, da diese ganz bei `a ≥ a₁` liegt |
| Zellmassen `q + m`, `1 + m`, `q² + m`; nicht konstante Paare `q`, Tripel `1` (Symmetrie + Randsummen, auch `(a,b,c)` verschieden) | trägt |
| Budgets mit Wortgewichten; `m + 1 ≤ 2m` (ganzzahliges `m ≥ 1`) | trägt |
| (4.1) je Typ: `H ≥ 4t·(.74t)³/6 = (50653/187500)q² > q²/4 > A` | nachgerechnet |
| Reichweite: kein CA, kein Ausschluss von Ganzzahligkeit oder ≥ 4-Spalten-Information | korrekt formuliert |
| Code Anhang | nicht erneut ausgeführt; alle gleichmäßigen Ungleichungen von Hand nachvollzogen, die Einzel-`q` sind nur Kontrolle |

**Urteil: B.** Satz „profile method limit“: `q^{3/2}/3 < d_𝓜(q) ≤ q⌈4√q⌉` für ungerades `q ≥ 1000001`; Exponent im Modell exakt, Konstantenlücke 1/3 bis 4. Schwelle `q₁` nicht optimiert (Darstellung, nicht Gehalt).
