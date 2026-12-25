Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Helium: Belegart-C-Punkte der Nachträge 240–247

25.12.2026 · externer Prüfer (Helium, andere Modellfamilie als Claude und ChatGPT) · Basis `main` nach Merge von `#739` (`8e63c6a`).
Geprüft wurden `docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md` (Nachträge 240–247) sowie die verlinkten Berichte in der vorgegebenen Reihenfolge.
Integritätsprüfung: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. Keine bestehenden Dateien geändert.

---

## Teil 1 – Urteil

### 1. Dot, `docs/fernziel/STAERKE5_NACHTANGRIFF_DOT.md` (Nachtrag 247)

| Punkt | Stelle | Urteil | Begründung (nur bei Lücke/falsch oder Konsistenzhinweis) |
|---|---|---|---|
| Nukleusformel `A = L(N_m)`, Körperstruktur von `N_m` | Baustein 08 §1 (Z. 188–212) | **hält** | Normierung `S(a) = B₀(a, e)`, `a ⋆ b = B₀(S⁻¹a, S⁻¹b)`, `u = S(e)` mit `(x, y) ↦ (Sx, y)`, `c ↦ Sc` erhält `S₀`, `P` und bildet `A` per `τ ↦ SτS⁻¹` exakt auf `A' = {T : x ⋆ T(c) = T(x) ⋆ c} = L(N_m)` ab; konsistent mit Opus' Koordinaten aus Nachtrag 241 und mit `I_r(D_⋆) = L(N_m)` bzw. `I_r(D_Q) = S⁻¹ L(N_m) S = A` (Marino–Polverino, Sheekey). Die vier Gleichungen in Z. 208–210 nutzen `b ∈ N_m`, `a ∈ N_m`, `b ∈ N_m`, `a ∈ N_m` korrekt. |
| `\|T₀\| = \|N_m\| − 1`, Schranke `p^(n/ℓ) − 1`, Übergang bei `q − 1` Netzen | Baustein 08 §2 (Z. 214–229) | **hält** | `β` in Z. 217 meint wie bei Opus Satz A (b) additive Bijektionen `W → Φ`; `d ∣ n` mit `d < n` für nicht desarguessche Ebenen (`n ≥ 2`) liefert `\|T₀\| ≤ p^(n/ℓ) − 1` und `\|T \ T₀\| ≥ q − p^(n/ℓ)`. |
| Paritätskriterium `(P)` | Baustein 01 §2 (Z. 71–81) | **hält** | — |
| Rangbüschel, Satz W für `n < p` | Baustein 01 §3 (Z. 83–87) | **hält** | — |
| Grenzfall `n = p` | Baustein 01 §4 (Z. 89–104) | **hält** | Reduktion von `det H_X` mod `X_i^p − X_i` (für `p ≥ 3` gilt `p + 1 < 2p`), Jacobi-Formel `(G)`, `ker C = ker Mᵀ`, Charakterorthogonalität über den Unterraum `ker C` bei ungeradem `n = p`, `dim L_c ≤ 1` und `p^(n−r)(p^r − 1)/(p − 1) > p^r − 1` tragen vollständig (inkl. `p = n = 3`). |
| Rang-eins-Hindernis ohne `n`-Schranke | Baustein 01 §5 (Z. 106–108) | **hält** | — |
| Erweiterung auf Grundkörper `s = p^e`, `n ≤ s` | Baustein 01 §6 (Z. 119) | **hält** | — |
| Gradpreis und `n = p + 1` (`r ≥ n/2`) | Baustein 02 (Z. 126–165) | **hält** | — |
| Zwischenkörper `K = F_{p^e}`, `dim_K W ≤ p` (Spur-Isolation, Gradtrennung, `K`-Linearität) | Baustein 03 (Z. 172–241) | **hält** | Basis-`p`-Ziffern von `E_{ij} = p^i + p^j − 1` (`1 ≤ i ≤ j < e`, `p ≥ 3`) haben eindeutige Ziffer `1` und eindeutigen `(p−1)`-Block (auch für `i = j`); `D − 1 + 2p^(e−1) < p^e`; disjunkte Monomblöcke wegen `D − 1 < p^j`. |
| Albert-Monome `x^(p^k+1)`, `p ≥ 5`, beliebiges `n` | Baustein 05 §§1–2 (Z. 316–358) | **hält** | `h = n/gcd(n, k)` ungerade ist exakt die Planaritätsbedingung; Verschiebung `x ↦ x − m_k` tilgt `a_k` (ändert nur `a_0`); `L⁻¹`, vorzeichenbehaftete `p`-Ziffern-Eindeutigkeit für `p ≥ 5`, `2k ≢ 0 mod n` und Abschluss über `a_0` sind lückenlos. |
| Ternärer Exponentenprüfer (`p = 3`, `n ≤ 40`) | Baustein 05 §3 & `check_monomial.py` | **hält** | Paarregel für `\|S\| = 1` nutzt `ε_s = ε_{−s}` und `2 ≠ 0` in `F_3` korrekt (`s = n/2` ist wegen `h` ungerade ausgeschlossen); `n = 3` durch Baustein 01 §4 abgedeckt. |
| Ternäres Übertragszertifikat (`p = 3`, alle `n`) | Baustein 06 & `check_ternary_infinite.py` | **hält** | Für `n ≥ 8` ist `6 < 2n`, daher kanonische Reduktion eindeutig und `c_L = c_R ∈ {0, 1, 2}`; `nc = 0` für `i ≠ 0, k` nur trivial (`T = U = 0`, `a = b = i`); RHS-Ausschluss gilt auch für `i = 0`; Kurzschlussauswertung in `generic`/`all` sammelt alle Ausnahmen `m ≥ 4` (nur `n = 8`, durch `check_monomial.py` abgedeckt); `n < 8` durch `check_monomial.py` und Baustein 01 §4 abgedeckt. |

### 2. Opus, `docs/fernziel/STAERKE5_S_OPUS.md` (Nachtrag 246)

| Punkt | Stelle | Urteil | Begründung |
|---|---|---|---|
| Satz O (a) und (b) (Untergruppen-Ovale in `Π_f` und `Π_S`) | §1 (Z. 51–63) | **hält** | — |
| Satz W$_D$ (Herleitung aus Segre) | §2 (Z. 65–78) | **hält** | Gilt für alle ungeraden `q` inkl. `q = 3` auf Basis von Segre (1955). (Die Folgerungen D1/D2 nutzen zusätzlich die zitierte, hier nicht primär geprüfte Literatur „Halbkörper der Ordnung `p²` sind Körper“ sowie Satz C (c) aus Nachtrag 244.) |
| Satz K (a)–(e) (Kernzerlegung, duale Zerlegung, Treffpaare, keine Spreizung, `n = 2`) | §3 (Z. 82–98) | **hält** | In (d) folgt `σ(z − z') = z + z' − y` aus der Symmetrie von `B`, damit ist `σ(z − z') − z ∈ U_{z'} ⇔ σ(z − z') − z' ∈ U_z` exakt. In (e) folgt `m ≥ p + 1` aus Schnitt mit einer 2-Ebene aus zwei Geraden verschiedener Teile. |
| Lemma Δ (Dreierbahnen) und Lemma F (drittes Moment) | §3–4 (Z. 100–110) | **hält** | Bei `p = 3` ist `y = −x` durch `ψ(x) = x + σ(x) ≠ −x + σ(x) = ψ(−x)` ausgeschlossen; Bahnlänge ist immer 3. |

### 3. Opus, `docs/fernziel/LEMMA_Z_ST_OPUS.md` (Nachtrag 245)

| Punkt | Stelle | Urteil | Begründung |
|---|---|---|---|
| Satz L (Lift-Fenster, Äquivalenz zu `(St₄)`) | §2 (Z. 43–56) | **hält** | — |
| Satz H (a)–(c) (Hängestelle, Abstand-3-Grad) | §3 (Z. 58–68) | **hält** | — |
| Satz H, Folgerung 1 (numerische Satz-4c-Schwelle) | §3 (Z. 70) | **Lücke** | Behauptet wird: „In einem Lift mit `δ ≥ 2` reinen Zentren ist [`Ê₃ ≥ κ²q²c/192`] von selbst erfüllt, sobald **ein** `T(p′ − p) ≥ q²/768` ist.“ Wegen `Ê₃ = q^{q−4} Σ_{p≠p′} T(p′ − p)` und `c = δ q^{q−4}` liefert ein einzelnes Paar mit `T(p′ − p) = q²/768` nur `Ê₃ ≥ 2 q^{q−4} · q²/768 = q²c / (384 δ)`. Für `κ ≤ 1/2` und `δ = 2` stimmt das exakt (`384 · 2 = 768`); für `δ ≥ 3` (bei `κ = 1/2`) bzw. allgemeines festes `κ > 1/√(2δ)` fehlt der Faktor `δ` (bzw. die Voraussetzung, dass `Σ_{p≠p′} T(p′ − p) ≥ δ κ² q²/192`, etwa `min T ≥ q²/768` bei `κ ≤ 1/2`, wie in den Stichproben `q = 11, 13`). |
| Achsenzählung und Lemma T (`T(u) ≤ q(q−1)/6`) | §3 (Z. 74–78) | **hält** | In der Notation `\|S′₁\| = Σ_s n_s` aus Nr. 307 §4 (2) stimmt `(q − 1)\|S′₁\| + \|S′₂\| = q(q − 1)` und die Folgerung `\|S′₁\| ≥ q/2 − 3T_p/(2(q − 1))` exakt (auch für `n_s = 2`). |
| Satz K (Kompression) und Satz F (Gegenbeispiel zur gebrochenen Fassung) | §4 (Z. 80–94) | **hält** | `f = ½(1_L + 1_{L+s}) + δ q^{−4}` erfüllt für `0 < δ ≤ 1` sogar die Box-Schranke `0 ≤ f(w) ≤ 1` und erreicht `ν*(f) = C(q, 2) δ`. |

### 4. C-Punkte aus den Nachträgen 240–244

| Nachtrag / Bericht | Punkt | Urteil | Begründung |
|---|---|---|---|
| 240, `LEMMA_Z_KD_OPUS.md` | `(H)`, `(HS)`, `(Q)`, `(P)` | **hält** | — |
| 240, `LEMMA_Z_KD_OPUS.md` | `(E′)`, `F4c`, `(KD*)`, `Satz M` | **hält** | — |
| 240, `LEMMA_Z_KD_OPUS.md` | Muldenprofil (§4) | **falsch** | Kein zulässiges Zählbild eines Arrays: verletzt `(L)` und `(FE)` in allen vier Tabellenzeilen (`C = 4`, `q = 64, 256, 1024`: zudem `m = q/2 + 1` gegen `(V)`; `C = 8`, `q = 4096`: Fehlbetrag `1 044 480` in `(L)`), wie in Nachtrag 243 nachgewiesen. |
| 241, `STAERKE5_BUESCHEL_OPUS.md` | `Satz PL`, `Lemma G`, `Folgerung G`, `Satz A` (unter Satz W), Reduktion, `(PZ)`, Befund CM | **hält** | `Satz PL` bedingt auf Qvist und Fables Lemma Q (Nachtrag 236). |
| 241, `STAERKE5_BUESCHEL_OPUS.md` | Nukleus-Absatz (§4, Z. 91) | **Lücke** | Im Bericht selbst als Skizze markiert: es fehlte der Nachweis, dass der Koordinatenwechsel zum Halbkörper mit Eins `\|A\|` erhält, sowie `A = L(N_m)` (beides in Nachtrag 247, Baustein 08 §1, geschlossen). |
| 243, `LEMMA_Z_GROSSCODE_FABLE.md` | `Satz L` (Landebilanz), `(G)`, `L1`, `L2` (`(V)`), `L3` (`(FE)`), `(LS)`, `Satz LK`, `L4` (`(E″)`), `(LSK)`, `(L4)`, `Satz R` | **hält** | — |
| 243, `LEMMA_Z_GROSSCODE_FABLE.md` | Tiefmuldenprofil (§4) | **hält** | Als reines Zählprofil (ausdrücklich kein Array) mit den geprüften Bilanzen konsistent. |
| 244, `STAERKE5_DO_PARABELN_OPUS.md` | `Lemma 0`, `Lemma Z`, `Satz R`, `Satz C`, `Folgerung N`, `Folgerung S` | **hält** | — |

### Skriptprüfungen (lokal ausgeführt)

- `sh scripts/fernziel/staerke5_nachtangriff_dot/run.sh`: Exit 0, alle zehn Prüfer durchgelaufen, Ausgabe bytegleich zu `full-run-06.txt` (inkl. `3997` Übertragstemplates, `47` projizierte Formen, Ausnahme `n = 8`, fünf Nukleusmodelle, `24179` CM-Träger).
- `cd scripts/fernziel/staerke5_s && ./run_all.sh | diff -u output.txt -`: Abschnitte A–C bytegleich zu `output.txt`; Abschnitt D (`sat_s.py`) brach mangels installiertem `pysat` ab (`ModuleNotFoundError: No module named 'pysat'`). Abschnitt E ist wegen des Abbruchs nicht gelaufen.

---

## Teil 2 – Was sich ergibt

1. **Kopplung von Dots linearer Einzelpunktabbildung (`Baustein 08 §§3–4`) mit Opus' Kernzerlegung (`Satz K`):** In einer additiven Familie quadratischer Zusätze erzwingt `s(M)` linear eine bilineare Restform `N(M, w) = M(w) + B_Q(s(M), w)` mit isotropem Bild und `rk C_b ≤ (n − 1)/2`. Es lohnt sich zu prüfen, ob die Linearität von `s` in `Satz K` die Zentren `z = σ(d)` ausreichend einschränkt, um für `n = 3` (oder allgemeine nicht-symmetrische Reste) `N = 0` direkt anzugreifen.
2. **Ganzzahlige `(St₄)`-Schichten vs. `max T(u)` abseits von `q = 9`:** Da `Satz F` jede gebrochene Quotienten-Relaxation auf `F_q⁴` schließt, hängt die Hängestelle für Lifts (`Satz H`, `Lemma T`) an der Frage, ob reine Zentren mit großem `T(p′ − p) ≈ q(q − 1)/6` bei großen `q` überhaupt mit einer `W`-Schicht verträglich sind oder ob die Trisekanten-Gleichheit `T(u) = q(q − 1)/6` an besondere kleine Charakteristiken / Lagen gebunden ist.
3. **Gerichteter Kreuzungsgraph im Fünferschnitt gegen `(KD)`:** Nachdem sowohl das Muldenprofil (240) als auch das Tiefmuldenprofil (243) zeigen, dass Ein-Flächen- und Ein-Stern-Bilanzen `(KD)` nicht erzwingen, bleibt als kleinstes ungeprüftes geometrisches Hindernis die wechselseitige Verträglichkeit von `≈ m²` fremdeckenerzeugenden Kreuzungen zwischen schweren Flächen disjunkter Richtungen im Vierer-/Fünferschnitt.
