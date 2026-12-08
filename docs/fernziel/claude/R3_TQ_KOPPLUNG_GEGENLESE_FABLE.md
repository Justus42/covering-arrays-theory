> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 08.12.2026, 18:29
> - Batch: Auftrag claude:msgbatch_01RuYpsw8aZ4TH5K4j4S1ehE, abgegeben 08.12.2026, 18:05, fertig 08.12.2026, 18:11
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 73.783 · Ausgabe 54.075 (davon Denken 47.427)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,38 US-$ (Eingabe 73.783 × 4 $/M, Ausgabe inkl. Denken 54.075 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

```markdown
# R3_TQ_KOPPLUNG_GEGENLESE_FABLE.md

**Gegenstand:** B3 (S1–S4, G1–G5, C1/C2) und D (D1–D9), auf Grundlage von A2 (L1–L6) und B2 (M3+, F1/F2).
**Prüfer:** Fable, adversarial, unabhängig von den beiden Abnahmen.

**Gesamturteil:** Kein Fehler und keine Lücke gefunden. Es gibt vier Unschärfen in der Formulierung, keine berührt das Ergebnis. η > 0 steht für echte Arrays.

**Methode:** Alle Ungleichungen sind von Hand nachgerechnet, Zahlenwerte dezimal auf etwa 5–6 Stellen. Kein Code wurde ausgeführt (weder der beigelegte noch eigener). Was nicht ausgeführt ist, steht am Ende.

## 1. Grundlagen, selbst nachgerechnet

| Baustein | Urteil | Begründung |
|---|---|---|
| A2 L1–L6 | korrekt | L1: `m_v ≤ k+1`. L2: jeder offene Weg wird von genau zwei seiner Kanten erfasst, höchstens `3s` Kanten. L3: `m_v − 1 ≥ L` für hohe Knoten. L4: je Zeilendreieck höchstens 2 Hoch-Niedrig-Kanten, `Σ_hoch(a+b) = E_HL + 2E_HH`. L5: `2 + 16,5 q^{-1/3} + 6/q` nachgerechnet. L6 nutzt `Z_S ≥ 0`, je Ebene geprüft. |
| B2 F1/F2 | korrekt | `Σ_F (m_F − 1) = k` je Ebenenklasse (lochfrei). Die Doppelsumme über `F_ij(u,v)` gibt gleiche Klassensummen `K(W)`. |
| K4a, `Z+G ≥ ρ̄·qJd/3` (echte Mengen) | korrekt | Die Lesebasis enthält K4a nicht, daher neu hergeleitet. Sei `D(w)` die Menge der Richtungen, deren Gerade durch `w ∉ A` die Menge `A` trifft, und `G := Σ_w C(|D(w)|−1, 2)`. Aus `1 − j + C(j,2) = C(j−1,2)` folgt `V_0 = V − M_1 + X − G`, und Einsetzen ergibt genau K4a. Mit `T̃_S = Σ 3q/|D(w)|` über die Dreifachanschlüsse gilt `Σ_S T̃_S = qG` und `T̃_S ≥ (3q/n) T_S`. Außerdem `Σ_S Z_S = qZ`, `C(n,3) = qJ/3`, `P_1 ≥ 0`. |
| `Z ≥ (q+1)² R/2` (für D8) | korrekt | Je 2-Fläche ist `(q+1)(a+b)/2 − ab ≥ q` auf `[1,q]²` (bilinear, Ecken geprüft). Jede Gerade liegt in `q+1` 2-Flächen. |

## 2. Urteilstabelle B3

| Schritt | Urteil | Begründung / Reparatur |
|---|---|---|
| S1 | Unschärfe | Die Aussagen 1–5 folgen aus S2–S4. Die L-Rolle ist über (2,2,2)-Flächen definiert, benutzt wird ab G0 nur `m_F = 2`. Reparatur: L-Rolle als die einzige Klasse mit mehr als `q/2` Flächen der Größe 2 definieren. Das ist intrinsisch, und S1.4 liefert es. |
| S2 | korrekt | S2a: `W = (3−ρ)qk − 6T/n`, `T ≤ qk`. Vorbereich `q/2 ≤ k ≤ 4q` aus L1/L2. S2b: Fehler `21 q^{-1/3} + 3/q ≤ 24 q^{-1/3}`. Beide Fälle (`k ≥ q`: `1 + q/k ≥ 2 − u`; `k < q`: `k/q ≥ 1 − u − 3/q`) stimmen. |
| S3 | korrekt | `D ≤ (4+6u)q`, `P ≥ (2−5u)q²`, Defizitsumme `≤ 8uq²`. Nichtstark: `ab/(a+b) ≤ (q/2)(1−τ/2)`, Gradsumme `≤ 32τq`. Starker Rest `> 2q` gibt mindestens 2, `6(1−τ) > 4+6u` gibt höchstens 2. Verschiedene Klassen über `2((1−τ)q − 1) > k`. S3d stimmt (`uq ≥ 1`). |
| S4 | korrekt | Multiplizität `≤ m − a + 1 ≤ (τ+4u)q`, `|I| ≥ (1−3τ−4u)q`. Die zwei Punkte unterscheiden sich in `x` und `y`. `2|I| − k ≥ (1−6τ−10u)q ≥ (1−8τ)q`. H-Klasse: höchstens `(τ+3u)q` Nichtsingletons neben der starken Ebene. S4b: `ε + 27 q^{-1/3} + 6/q ≤ u`. |
| G0 | korrekt | `q ≥ 10^39` gibt `u ≤ 2·10^-11` und `δ_q ≤ 3,6·10^-5 < δ`. Jeder gute Schnitt hat genau eine L-Klasse (mindestens `(1−δ)q` Zweierflächen) und je H-Klasse höchstens `δq` Flächen der Größe 2. |
| G1 | korrekt | Ein schlechter Endpunkt in Klasse `j` trägt höchstens `k` Zweierkanten zur Klasse `i` (Budget seiner `i`-Ebenenklasse). Gute Endpunkte: höchstens `g_ij·g_j` (einfacher Graph). Neutrale: keine. Zahlen: `g_j ≥ 0,9995q`, `K ≥ 0,9994q²`, `K ≤ 1,0002q²`, `g_i ≥ 0,9992q`. |
| G2 | korrekt | Die Dreiteilung ist vollständig und disjunkt (Begründung in §4, Frage 1). `g_ji ≥ 0,9987q`, `g_ij ≥ 0,9993q`. Eindeutigkeit und Reziprozität geben eine fixpunktfreie Involution auf den vier Achsen. |
| G3 | Unschärfe | Inhalt korrekt: `K_5` ist orientierungsunabhängig (F2 und zusammenhängender Austauschgraph), `Σ_v K(W_x(v)) = K_5`, `Σ_v b(W_x(v)) ≤ b_5`, G3a–G3d nachgerechnet (`0,9507q³`, `0,9396q`). Unschärfe: Die Aussage gilt erst ab `q ≥ 10^39`, das steht nicht im Kasten. |
| G4 | korrekt | Vereinigungsschranke `0,35 + 0,20`. Die L-Rolle ist in beiden 4-Schnitten dieselbe (§4, Frage 3). Die Äquivalenz in der Vierermenge und der Schluss „Paarung auf 5 Knoten hat eine kantenfreie Dreiermenge“ stimmen. |
| G5 | korrekt | Jeder konkrete 3-Schnitt liegt in `C(n−3,2)` konkreten 5-Schnitten. `Σ_V K_5 = C(n,5)·d`. `10·C(n,5) = C(n,3)·C(n−3,2)`. Für `K_5 = 0` ist `b_5 = 0`. |
| C1 | Unschärfe | `ρ̄ ≥ 1 − e_q + κ'(ε + e_q) ≥ 1 + κε − e_q` für jeden schlechten Anteil `κ' ≥ κ`. `e_q` aus L6 stimmt. Für echte Mengen ist `γ ≥ ρ̄/3` in §1 nachgerechnet. Unschärfe: C1 gilt erst ab `q ≥ 10^39` und ist ohne Schwelle formuliert. |
| C2 | korrekt | Nenner `≤ 1/3 − a/8 + 3/q`. `(3+a)(…) ≤ 1 − a/24 + 12/q`. `13/q ≤ a/24` und `e_q ≤ a/4` bei `q ≥ 10^63`. |

## 3. Urteilstabelle D

| Schritt | Urteil | Begründung / Reparatur |
|---|---|---|
| D1 | korrekt | Schwach: `ab/(a+b) ≤ αh/(1+α)`, also Defizit `≥ ch(a+b)`. Ein schwacher Knoten hat höchstens `2k/L < (k/L²)(a+b) ≤ λc(a+b)` hohe Nachbarn, also `E_hh − E_ss ≤ λc·D_w`. Der Rest ist L4. |
| D2 | korrekt | Tripartit. Ein starker Knoten hat `m − 1 ≥ max(L, ⌈αh⌉ − 1)`. |
| D3 | korrekt | `c = 3/10`, `3√10 < 10`. Fall `k ≥ q`: `r ≤ 14`, `168/(q−4) ≤ 202/q` ab `q ≥ 24` (knapp: 8,400 gegen 8,417). Fall `k < q`: `r ≤ 5`, `≤ 82/q`. Summe `2 + 10/√q + 208/q`, mit L6 `e(q) ≤ 10/√q + 210/q`. |
| D4 | Unschärfe | Konzentration: `r ≤ 16`, `192/(q−4) < 193/q`, `3√(40/3) < 11`. D4a: `3L/q + 3/k + 6/q ≤ 17/√q + 12,1/q`. `D < 4,26q`. `D − D_w ≥ 3,37q > 2q` bei `u = 1/100`. `q(a+b)/2 − ab ≥ (3q/8)(d_a + d_b)`. Rollenverluste `4,39u ≤ 5u` und `7,79u ≤ 8u`. Unschärfen: `x` ist doppelt belegt (Koordinate und `k/q`). Bei `k < q` wird der Rand `k = q/2` stillschweigend mitgenommen (harmlos). |
| D5 | korrekt | Wie G1/G2 mit `ℓ, r, δ_L, δ_H`. `K/(Bq) ≤ g_i ≤ K/(ℓq)`, `Aq² ≤ K ≤ Bq²`, `C = βB + δ_H`, `d_1`, `d_2` nachgerechnet. `d_1, d_2 > 1/2` gibt Eindeutigkeit und Involution. Jede Klasse hat mindestens `pq` gute dominante Knoten. |
| D6 | korrekt | Faktor 2: Jedes Tripel liegt in genau zwei Vierermengen, also `Σ_i Σ_v b(W_i(v)) = 2b` und `Σ U_i ≤ 2b/β`. Im Rechteck: `≥ K − U_i − U_j − b_T`. Summe: `10K − 4ΣU_i − b ≤ r q³ Σ z_i z_j ≤ 10 r q³ z̄²`. D6a/D6b stimmen. Stillschweigend benutzt und richtig: `U_i` hängt wegen F2 nicht vom Tripel `T ∌ i` ab. |
| D7 | korrekt | Das Minimum 4 habe ich ohne Code bewiesen (siehe §4, Frage 3). `E ≤ Σ_{i≠j}(1 − z_i p) = 20(1 − p z̄)` ist richtig, weil jede Unverträglichkeit mindestens eine fehlgeschlagene gerichtete Bedingung hat. |
| D8 | korrekt | Für echte Arrays: `Γ(q)` aus `Z ≥ (q+1)²R/2` (§1). Nenner positiv. Strikte Verbesserung ab 1215: Differenz `≥ (b − b_0) q^{q−2}/24 > 1`, Monotonie von `1 − ê − b_0` nachvollzogen, Vorzeichenwechsel 1214/1215 dezimal geprüft. Nicht geprüft: `b_0` (M2, nicht in der Lesebasis). Das betrifft nur `q < 1215` und nicht η. |
| D9 | korrekt | `b(q) ≥ 1 + a − ê(q)`. `ê` fällt monoton. Nenner wie C2. Benötigt `a > ê(Q)`. |
| D10 (Zusatz) | korrekt am Parameterpunkt | `A = 0,96413`, `B = 1,01037`, `C = 0,015174`, `d_1 = 0,939496`, `d_2 = 0,97105`, `s = 0,861589`. D7-Marge etwa `1,06·10^-5 > 0`. `a = 6,8685·10^-8`. `Q_s`-Bedingung: `9,524·10^-7 ≤ 10^-6`. Margen `9,19·10^-12` (η = 10^-7) und `1,426·10^-9` (η = 8·10^-8). |

## 4. Zu den sechs Prüffragen

1. **Kantenbilanz, Dreiteilung (G1/G2, D5).** Korrekt.
   - Jede Ungleichung betrifft ein geordnetes Paar `(i,j)` und belastet nur die `i`-Ebenenklasse der Endpunkte in Klasse `j`.
   - Es wird nie über Paare summiert. Jede Ungleichung nutzt einzeln `b_j ≤ b(W) ≤ βK`. Ein Doppelverbrauch von Überschuss ist ausgeschlossen.
   - Vollständig und disjunkt: Jeder Knoten ist neutral, schlecht oder gut. Ein neutraler Knoten trägt keine Kante. Bei einem guten Knoten ist die Richtung zu `i` entweder seine eine L-Klasse oder eine der beiden H-Klassen.
2. **Zerlegungen, Faktor 2 (G3/D6).** Korrekt. Die Überschüsse außerhalb von `R_i` und `R_j` und der schlechte Überschuss werden höchstens doppelt abgezogen, also in der sicheren Richtung.
3. **Intrinsische L-Rolle, Erwartungswert (G4/D7).** Korrekt.
   - Die L-Rolle ist eine Funktion der `m_F` des einen konkreten 3-Schnitts, und „Richtung zu Klasse `c`“ heißt in beiden 4-Schnitten „Ebenenklasse mit `c` fest“.
   - Eigener Beweis für das Minimum 4: `{i,j}` ist genau dann verträglich, wenn `π_i` und `π_j` eine Kante teilen. Sie teilen höchstens eine. Mit `n_e = #{i : e ∈ π_i} ≤ 3` ist die Zahl der verträglichen Paare `Σ_e C(n_e, 2)`.
   - Ist ein `n_e = 3`, so sind drei Paarungen festgelegt, und die Summe ist 5 oder 6. Sind alle `n_e ≤ 2`, so ist sie höchstens 5 (wegen `Σ n_e = 10`). Also höchstens 6 verträgliche und mindestens 4 unverträgliche Paare.
   - Die Erwartungswertschranke folgt, weil die 4 punktweise gilt.
4. **G5.** Korrekt.
5. **Schwellen.** Jeder gute Schnitt hat die benutzte Struktur: genau eine L-Klasse und je H-Klasse höchstens `δq` (B3) bzw. `5uq` (D) Flächen der Größe 2, die starke Ebene eingeschlossen. Voraussetzung ist `q ≥ 10^39` (B3) bzw. `q ≥ Q_s` (D). Die Endaussagen halten das ein.
6. **Echt gegen M3+.**
   - Benutzt werden nur Lochfreiheit, gemeinsame `m_F`, F2, eine lokale Menge je konkretem 3-Schnitt sowie K4a mit `T̃`. Für echte Mengen gilt alles; K4a und `T̃` habe ich dort hergeleitet.
   - Nichts gilt nur in M3+.
   - Die M3+-Fassung selbst habe ich nicht geprüft: K4a und `T̃` sind dort Kontenaxiome aus Dokumenten außerhalb der Lesebasis, und M3+ muss jedem konkreten 3-Schnitt genau eine lokale Menge zuordnen. Für das Ziel ist das unerheblich.

## 5. Nicht ausgeführt

- Kein Python-Lauf, weder B3 §5 noch D §5.
- Exakte Brüche (D7-Marge, D9-Margen, Differenzen bei 1214/1215) nur dezimal geprüft.
- Rastermaximum in D10 nicht geprüft, nur der gewählte Punkt.
- Verteilung 15/72/60/90/6 in D7: Minimum bewiesen, die 15 und die 72 (= 60 + 12) von Hand bestätigt; die Zeilen 7, 8 und 10 nicht.
- Ganzzahlige Schranke bei `q = 1215` nicht ausgerechnet; die Striktheit folgt aus dem Differenzargument.
- M2 (`b_0`) nicht geprüft.

## 6. Schlusssatz

η > 0 steht für echte Arrays: `Δ(q,q+2,q) ≥ (3 + 10^-18) q^{q−2}` für `q ≥ 10^63` (B3) und `≥ (3 + 10^-7) q^{q−2}` für `q ≥ 2,5·10^19` (D). Ein dritter Prüfer sollte noch die nur von Hand geprüften Konstanten in D4 (D4a, Rollenverluste `5u`/`8u`) und S3/S4, die knappe D7-Marge (etwa `10^-5`) per exakter Rechnung, das Rastermaximum in D10 sowie die M3+-Fassung von K4a und `T̃` ansehen.
```
