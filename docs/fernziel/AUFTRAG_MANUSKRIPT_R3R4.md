# Auftrag MANUSKRIPT-R3R4: internes Manuskriptgerüst (`docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: ChatGPT, ein Durchgang. Ergebnis: eine LaTeX-Datei `r3r4_manuskript.tex` (amsart, Englisch) plus `MANUSKRIPT_R3R4_NOTIZEN.md` (Deutsch). Claude legt beides unter `docs/manuskript/` ab.
- **Nur interner Entwurf. Keine Einreichung, kein arXiv, kein Kontakt nach außen** (Entscheidung Justus). Autorzeile als Platzhalter `[AUTHOR]`.
- Zweck: prüfen, ob die Ergebnisse zu Rang-Konstruktion und Ordnung `Θ(q^{t−1})` als ein Paper tragen, und die Lücken sichtbar machen.

## Quellen (Repo `Justus42/covering-arrays-theory`, Branch `main`, über GitHub lesen)

Tafel: `docs/fernziel/FERNZIEL.md` (Abschnitte R2, R3, R4, Belegarten). Beweise: `docs/fernziel/R3_RANG_ALLGEMEIN.md` (RA1–RA4) mit `R3_RANG_GEGENLESE_CLAUDE.md`; `R3_DIAGONALE.md` (D1, D2); `IDEEN_FABLE.md` §3.1–3.2 (RL, RG) mit `IDEEN_FABLE_GEGENLESE_CLAUDE.md`; `K3D_KOPPLUNG.md` (nur für eine Bemerkung). Literatur: `NEUHEIT_ABNAHME_CLAUDE.md`, `NEUHEIT_VOLLTEXT_CHATGPT.md`. Lean: Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464/` (`RangAllgemein.lean`, `RangBruecke.lean`, `R3OrderChallenge.lean`, `R3OrderChain.lean`, `Challenge.lean`, `Solution.lean`).

## Inhalt (Sätze mit Belegart; nur diese)

Notation: `Δ(t, k, q) = CAN(t, k, q) − q^t`; `s` Primzahlpotenz, `K = F_s`; `p(s, t, r) = 1 − ∏_{h=r}^{t+2r−1}(1 − s^{−h})`.

1. **Theorem A (Rang-Konstruktion; RA1, RA2).** Alphabet `PG(1, s)`, `q = s+1`, `n = t+r`, `D = t+2r−1`, `T_i : K² → K^D` linear. `A_T = {b : Rang(T_i u_{b_i})_i < n}` ist für jedes `T` ein `CA` der Stärke `t`; es gibt `T` mit `|A_T| ≤ ⌊q^n p(s,t,r)⌋`. Beleg: Lean A.
2. **Theorem A′ (Labels; RL).** Für jedes `q ≥ 3` und jede Primzahlpotenz `s ≤ q−1`: `CAN(t, t+r, q) ≤ ⌊q^{t+r} p(s,t,r)⌋`. Beleg B.
3. **Korollar (explizit; RA3, Lean L3).** `Δ(t, t+r, s+1) ≤ q^t((1+1/s)^r s/(s−1) − 1) = (r+1+O_r(1/q)) q^{t−1}`. Beleg A (Ungleichung), B (Asymptotik).
4. **Theorem B (Untergrenze; D1, D2, Lean L1).** `q ≥ 2`, `r ≥ 2`, `t ≥ 2q−2`: `(2q²−q+1) Δ(t, t+r, q) ≥ q^t (q−1)`. Beweisweg: Spalten streichen, Symbolschnitt `Δ_t ≥ q Δ_{t−1}`, B2 bei `t₀ = 2q−2`. B2 selbst (Satz und Beweis) aus `Challenge.lean`/`Solution.lean` und den dort verlinkten Prosadateien. Beleg A.
5. **Korollar (Ordnung).** Für festes `r ≥ 2` und `q = s+1` (oder allgemeiner beschränktes `g = q−1−s`): `Δ(t, t+r, q) = Θ_r(q^{t−1})`, gleichmäßig in `t ≥ 2q−2`.
6. **Theorem C (Klassengrenze; RG).** Jedes Array der Form aus A/A′ hat für `t ≥ 2` den Überschuss `≥ (q−1) q^{t−2}`. Beleg B.
7. **Anwendung R2** (`t = q−1`, `k = q+2`, `q` ungerade): `Δ ≤ (4+O(1/q)) q^{q−2}` für `q = 2^h+1`; `Δ ≤ (7+o(1)) q^{q−2}` für `q = p+2`, `p` Primzahl; untere Schranke zum Vergleich nur nennen (`(1 − o(1)) q^{t−2}`, R2-K, B), nicht beweisen.
8. **Bemerkung:** `γ(q) = lim Δ_t/q^t` auf der Diagonale `k = t+2`; `γ(q) ≥ (121/120 − o(1))/q` (K3D, B) nur erwähnen.

Nicht aufnehmen: R1, Summenfasern (D4 bei Tang–Chen 1984 bekannt, D5 ungeklärt), Tabellenrekorde, ZP, Zylindersumme.

## Gliederung

Abstract; 1 Introduction (Problem, Bush-Schranke, Lage knapp jenseits davon, Ergebnisse); 2 Preliminaries; 3 The rank construction (A, A′, Korollar); 4 Lower bound (B, Ordnung); 5 Limits of the rank class (C); 6 Application to `k = q+2`, `t = q−1`; 7 Related work; 8 Formal verification (welche Aussagen in Lean, Dateinamen, Axiome); 9 Open problems; Statement on AI use (wie Bai 2026: Ergebnisse, Beweise und Lean mit KI-Systemen erarbeitet, getrennte Prüfsitzungen, kein menschlicher Gutachter); References.

## Regeln

- Beweise aus den Quellen übernehmen und glätten, **keine neue Mathematik**. Wo eine Quelle eine Lücke lässt oder unklar ist: im Text `\todo{…}` setzen und in den Notizen auflisten, nicht stillschweigend füllen.
- Je Satz ein LaTeX-Kommentar mit Belegart und Quelldatei (`% Beleg A: R3OrderChain.lean lowerBound`).
- Literatur nur, was in den beiden Neuheitsdateien steht; Lesestand dort übernehmen. Kein Satz „new“ oder „first“; höchstens „we did not find this in …“ mit den geprüften Quellen. Tang–Woo 1983, Tang–Chen 1984b und Akers 1987 als ungelesen vermerken.
- Umfang etwa 12–18 Seiten.

## Lieferung `MANUSKRIPT_R3R4_NOTIZEN.md`

1. Liste aller `\todo` mit Ort und Grund.
2. Stellen, an denen Quellen einander widersprechen oder Notation kollidiert.
3. Einschätzung in höchstens fünf Sätzen: Trägt das als ein Paper, was fehlt am meisten?
