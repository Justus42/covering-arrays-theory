> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 07:05
> - Batch: Auftrag claude:msgbatch_01Js3znaZkzUCc9DxuhAYm96, abgegeben 09.12.2026, 06:16, fertig 09.12.2026, 06:22
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 94.725 · Ausgabe 55.312 (davon Denken 51.521)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,49 US-$ (Eingabe 94.725 × 4 $/M, Ausgabe inkl. Denken 55.312 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

**Befund:** Alle sieben Prüfpunkte sind geprüft, ich habe keinen Fehler gefunden; `3,01 ab 48559` hält. Gerechnet habe ich von Hand, ohne Code.

## Handprüfung bei q = 5

| Menge | k | X | Z | T | zh | nzh | D_C | L_C | R_C | ρ |
|---|---|---|---|---|---|---|---|---|---|---|
| `S₂` | 3 | 30 | 15 | 0 | 6 | 0 | 4 | 8 | 3 | 1 |
| `S₃(5)` | 4 | 48 | 12 | 4 | 8 | 1 | 6 | 9 | 2 | 36/35 |
| `C_*` | 5 | 30 | 45 | 0 | 0 | 30 | 0 | 0 | 10 | 9/5 |

- **M1** stimmt an allen dreien: `18 − 0 = 4 + 8 + 6`, `24 − 1 = 6 + 9 + 8`, `30 − 30 = 0`.
- **M2b** stimmt: `0 ≤ 12 + 3`, `1 ≤ 16 + 2`, `30 = 20 + 10` (scharf).
- Die Werte decken sich mit den Rohausgaben von M und O.

## Die sieben Prüfpunkte

**1. M1/M2: geprüft.**
- Durch `p` geht je Klasse genau eine Ebene, und zwei Ebenen verschiedener Klassen teilen eine Gerade durch `p`. Die Kirschenzahl am Punkt ist also wirklich `C(j_p, 2)`.
- `Σ_p j_p = Σ_{m≥2} m_F = 3k + ν = 6k − D_C`, und `j − C(j,2) = 1` genau für `j = 1, 2`. Daraus folgt M1.
- M2a: Für `2 ≤ m ≤ q` ist die rechte Seite minus `m(m−1)` gleich `(m−2)(q−m) ≥ 0`. Für `m ≥ q` ist die rechte Seite bei `m = q` gleich `q² − q` und wächst.
- Summiert: `X ≤ (q−1)D + 6k`. Mit `D ≤ 6k − nzh` folgt `(q−1)·nzh ≤ 6qk − X = 3qk + Z`, also M2b.

**2. M3: geprüft.**
- In `C_*` hat jede Ebene das Profil `(2,2,2)`. Sie ist Z und nicht H, weil `2 < 3q/4` für `q ≥ 3`. Alle `2q` Punkte haben `j_p = 3`, alle Kirschen sind ZZ, also `nzh = 6k` und `R = 2k`.
- Die Erweiterung zum echten Array ändert die Ebenen des Schnitts nicht, weil sie ganz im Schnitt liegen.
- Widerlegt ist damit jeder universelle reine Faktor unter 6 je Schnitt, für jedes `q ≥ 3`. Nicht widerlegt sind bedingte Schranken; `C_*` hat `ρ = 3 − 6/q` und liegt weit im schlechten Bereich. Genau das nutzt M2.

**3. M4/M4a: geprüft.**
- Aus `T_C ≥ 0` folgt `Z_C ≤ q·k·ρ_C`, also `R_C ≤ (q/(q−1))·k·[ρ_C − 1 + 4/q]_+`. Mit `y_C ≥ 0` (aus D3′) ist das höchstens `α·k·y_C + 4k/(Q−1)`, auch im negativen Klammerfall.
- Die gekoppelte Ungleichung folgt aus Q1 (`Σ(zh − nzh) ≤ 6K/q`), N4c auf guten und `zh − nzh ≥ −4k − R_C` auf schlechten Schnitten, dazu `N_g ≤ K_g/((1−u)q)`.
- `Z_C` wird nicht doppelt verbraucht. Alle Schritte sind wahre Ungleichungen über dasselbe tatsächliche `y`. Erst das Ergebnis `ρ̄ ≥ 1 + a` geht genau einmal in `Z + G ≥ K·ρ̄` ein.
- Die Q4-Bilanz habe ich neu hergeleitet: `G = X − (qL − nN) + (q^n − N − n₀)` ergibt die Identität. `Σ_C Z_C = qZ` und `C(t,3) ≤ (n/3)·C(t−1,2)` stimmen.

**4. M5/O3: geprüft.**
- Je Schnitt ist `∫₀^{U−δ} 1{ρ_C − 1 > s} ds ≤ max(0, ρ_C − 1) ≤ y_C`. Für `ρ_C < 1` steht links 0, und `y_C ≥ 0` gilt wegen `e = 12/Q ≥ 12/q`.
- Die Aussage gilt also auch für Schnitte mit `ρ_C < 1`, aber nur dank D3′ und damit nur ab `q ≥ 4592`.
- Die Auflösung `y(1 + αA) ≥ I − HA` ist korrekt. `4 + θ > 0` gilt, weil `θ ≥ θ(U) = 3/52`.

**5. N Kern: geprüft.** Den Rest der Kette (N1d bis N1h, N2, N3a bis N3f, N4) habe ich mitgerechnet, ebenfalls ohne Fund.
- **N1c:** Die `A`-`B`-Inzidenzen sind `2(s₁ + s₂)`, jede hat genau einen `B`-Endpunkt, also `Σ_B R_v = R`. Weiter `a_v + b_v ≤ d + 2m₀ + m₁ ≤ 2d + 2m₀ + R_v`.
- Die Funktion `g` ist bei `t = h/4` stetig, monoton und `h/8`-Lipschitz. `g(2d) ≤ d²` ist äquivalent zu `(d − h/8)² ≥ 0`. `Σ_B m₀ = 3s₀`.
- Probe mit `h = q` bei großem `q`: An `S₂` gilt Gleichheit (`6q − 8` beidseitig, `R = 0`). An `S₃` steht `6q − 5 ≤ 6q − 2`.
- **N3d:** Zuerst `F_H ≥ (3q/8)·D_*`, also `D_* ≤ (8/3)fq`. Dann `Σ d_a·d_b ≤ D_*²/4`, also `F_H ≥ (1/2 − 2f/3)·q·D_* ≥ (4/9)·q·D_*`, weil `f ≤ (2−U)U = 53/729 < 1/12`.
- Mit `F_H ≤ fq² − (9x−4)q` und `(9/4)(9x−4) ≥ 10,5` folgt `D_* ≤ (9/4)fq − 2`. Das ist nicht zirkulär: Die erste Schranke braucht nur `d_a, d_b ≤ q/4`.
- D3′: In allen drei Teilbereichen ist `X/(qk) ≤ 2 + 10/q`, also `ρ ≥ (q−10)/(q+2) ≥ 1 − 12/q`. Die Schwelle 4592 ist `56·(10·8 + 2)`.

**6. O2: geprüft.**
- N4a normiert nach `k = xq` gibt `k·[27/2 − 81u/2 − 23/(2x)]`, minimal bei `x = 1 − u`. `θ_N` ist also Koeffizient von `k`, ohne weiteren Faktor `1/(1+2u)`.
- `θ` fällt, und `u = s + 16/Q ≥ u_q = s + 16/q`. Damit ist `θ(u_q) ≥ θ(u)` und `k ≥ (1−u)q`. `θ(U) = 12 − 621/52 = 3/52`.
- `H` Term für Term: `4b/(Q−1) ≤ 4/(Q−1)`; `6/q ≤ 6/Q`; `2(1−b)/((1−u)q) ≤ 27/(13Q)`. Es fehlt kein Term.

**7. Konstante: geprüft.**
- Geschlossene Form: `4 + θ = (12 − 116u + 81u²)/(2(1−u))` stimmt. Die Nullstellen sind `u₁ = 0,1122459624` und `u₂ = 1,3198528030`, die Partialbruchgewichte `0,7351349858` und `0,2648650142`.
- Grenzwert: `A∞ = 0,0074544069`, `I∞ = 1/27 − 4A∞ = 0,0072194096`, `a∞ = 0,0071659914`, `c∞ = 3,01078764`.
- `Q = 10⁵`: `A = 0,0074277217`, `I = 0,0071661503`, `H = 1,207696·10⁻⁴`, `a = 0,0069924236`. Mit exaktem Nenner `0,3321778946` ist **`c = 3,0104050157`**. Behauptet war `3,010405015599`.
- `Q = 48559`: `A = 0,0073994123`, `I = 0,0071098918`, `H = 2,487079·10⁻⁴`, `a = 0,0068087193`. Der Nenner ist `0,3322190709`, der Zähler `0,9999794065`, also `c ≈ 3,01 + 9,5·10⁻⁹`.
- `Q = 48558`: Die Steigung ist `1,62·10⁻⁸` je Einheit von `Q`, also `c ≈ 3,01 − 6,7·10⁻⁹`. Diesen Wert habe ich über die Steigung bestimmt, nicht direkt gerechnet.
- Beide Werte passen zu den behaupteten `…009387` und `…993179`. Der Abstand zur Marke ist dünn (7 bis 9·10⁻⁹), mein Handfehler liegt bei etwa 10⁻⁹. Das bestätigt die Schwelle, ersetzt aber das rationale Zertifikat nicht.
- Die Uniformität für `q ≥ Q` stimmt: Bei festem `a(Q)` wächst die rechte Seite in `q`.

## Abschluss

**`3,01 ab 48559` bestätigt**: `Δ ≥ 3,01·q^{q−2}` für echte Arrays ab `q ≥ 48559`, mit `3,010405` ab `10⁵`, wobei 48559 nur die kleinste Schwelle dieser Formel ist.
