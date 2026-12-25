Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese Opus: Korollar 1b, (LV)-Profile, Helium q = 25

25.12.2026 · Claude Code (Anthropic, Opus) · Lesestand `main @ d7163d9` (nach #757) · Gegenstand: [`LEMMA_Z_LS_NEON.md`](LEMMA_Z_LS_NEON.md) und [`LEMMA_Z_LV_NEON.md`](LEMMA_Z_LV_NEON.md) (Gemini 4 Neon), [`HELIUM_RECHNUNGEN_W_S_ST.md`](HELIUM_RECHNUNGEN_W_S_ST.md) (Gemini 4 Helium); Abnahme in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md), Nachträge 258–260. Andere Modellfamilie als die Autoren. Prüfer: [`scripts/fernziel/gegenlese_259_260/`](../../scripts/fernziel/gegenlese_259_260/) (`run_all.sh`, `SHA256SUMS`; Laufzeit siehe §Reproduktion). THEOREMS, RUN_LOG, STATUS und FERNZIEL sind nicht geändert.

Notation wie bei Neon: `n = q+2`, `B = q^q`, `Q = q^{q−2}`, `J = C(q+2,2)`, `|S| = B + d`, `d = cQ`, `|K| = (1−ε)B`, `L(S) = H₀ + Λ₃`, `A_K, A_S, A_KS` die durch `B` geteilten Gram-Einträge aus Nr. 386.

---

## Teil 1 – Urteil

| Nr. | Aussage | Urteil |
|---|---|---|
| A1 | LS-Neon Satz 1 (1), Unschärferelation, samt Streichung über drei disjunkte Ankerpaare | **hält** (eine Zwischenschranke im Fall `ε > 1 − c/(q−1)` ist für `c > 6` falsch notiert, nicht tragend) |
| A2 | LS-Neon Satz 1 (2), `M_max ≥ c/(3(c−2))·B/q − O_c(B/q²)` | **hält** (ist R″ + unbedingter Teil von S2c, Nr. 371 + 386) |
| A3 | LS-Neon Korollar 1b, `(St_{1/q}) ⇒` Lemma Z ohne (FC₀) und ohne Schranke an `L(S)` | **hält** als Implikation; Präzisierungen (a)–(c) |
| A4 | Ersetzt 1b die Reduktion R″ (Nr. 371)? | **nein**: 1b *benutzt* R″ unverändert und ersetzt nur (FC₀), um den Preis einer um den Faktor `q` stärkeren Schichtaussage |
| A5 | LS-Neon Korollar 1a (Komplementarität) | **hält** mit Präzisierung: „Verletzung von (St)“ braucht (St) ohne untere Fenstergrenze; „keine Reduktion“ ist Deutung, nicht Satz |
| B1 | LV-Neon Satz 1a (Paritätshyperebene) | **hält** (volle Zählung `q = 2 … 5`) |
| B2 | LV-Neon Satz 1b (`V₀ ∪ W₁ ∪ W₂`) | **hält** (volle Zählung `q = 2 … 5`, Neons Zahlen `q = 2, 3, 4` exakt) |
| B3 | LV-Neon Profil I: N14, (V), Flächenform, S2 | **hält** an allen acht Tabellenzeilen (exakt); Profil ist nicht ganzzahlig (`h ∉ ℤ`), die übrigen 20 Bilanzen nicht nachgerechnet |
| C1 | Helium, 3-Geraden-Bildmengentheorem `q = 25` | **hält** (kurzer Handbeweis unten, zwei Aufzählungen) |
| C2 | Helium, Fallzerlegung `q = 25` in sechs Fälle | **hält** (Handbeweis, Aufzählung aller 2400 Bildlagen); damit ist (S) für `q = 25` durch die sechs DRAT-Zertifikate gedeckt |
| C3 | Helium Teil 3, Symmetriebrechung `q = 4, c = 2` (Viererzerlegung) | **hält**; Heliums Modell verlangt keine Geradeneinfachheit (Relaxierung, also stärker); M = 6 als Maximum stützt sich auf den Zeugen aus Nr. 379 |

### A. LEMMA_Z_LS_NEON: Satz 1, Korollare 1a und 1b

**A1, Streichung über drei disjunkte Ankerpaare: hält.** Ein Abstand-2-Paar in `S` unterscheidet sich in zwei Spalten. Diese treffen höchstens zwei der drei disjunkten Paare `e₁, e₂, e₃`; auf dem dritten `e_r` stimmen beide Zeilen überein, das Paar liegt in einer Ankerschicht `S_{e_r,λ}` und ist dort eine Kante von `G₂`. Die Endpunkte eines maximalen Matchings bilden eine Knotenüberdeckung von `G₂(S_{e_r,λ})`. Nach dem Streichen bleibt also kein Abstand-2-Paar, und Abstand 1 schließt die Geradeneinfachheit aus. Gestrichen werden höchstens `2·Σ_r Σ_λ M^{(r)}_λ ≤ 6 M_max` Zeilen, also `ε ≤ 6 M_max/B − d/B`. Das ist R″ wörtlich. Brute force (A1 im Prüfer): 20 zufällige geradeneinfache Mengen in `[4]⁶`, Rest stets mit Mindestabstand 3, Quote gestrichen/`6M_max` höchstens 0,34.

**A1, Rechenkette zu (1): hält.** Geprüft Schritt für Schritt:
- `(1 + 1/q)(ε + 2/q) ≤ 2` für `q ≥ 4`; `q(q+1)ε − 2(q−1) < q(q+1)ε` verkleinert die rechte Seite von S2a; `(q−1)²/(q(q+1)) ≥ 1 − 3/q`; `4(a−c)² ≥ 4a² − 8ac` mit `a = (q−1)(1−ε)`.
- Multiplikation mit `ε` und Addition von `4ε(1 − 3/q)` gibt `ε(4 + c + 2L/B) ≥ 4 − (12 + 8c)/q`.
- Exakt in Brüchen (A2): Für jedes `ε` zwischen Delsarte-Schranke und 1 ist das kleinste mit S2 verträgliche `L/B` eingesetzt; 9975 Gitterpunkte (`q = 8 … 1024`, `c = ½ … 16`), keine Verletzung.

Ein Notationsfehler, nicht tragend: Im Fall `ε > 1 − c/(q−1)` schreibt Neon `(4+c)m₀ ≥ 2/3 − c(4+c)/(6(q−1))`. Für `c > 6` ist das schwächer als die behauptete Schranke `2/3 − (2 + 4c/3)/q`. Richtig ist `(4+c)(1 − c/(q−1)) ≥ 4` für `q ≥ c + 5`, also `(4+c)m₀ ≥ 2/3` ohne Fehlerglied. Die Voraussetzung `q ≥ 2C + 2` deckt das für `C ≥ 3`.

Die Bemerkung zum Mittel `M̄` über alle Ankerpaare stimmt, aber nicht mit der genannten Begründung. Eine Partition in `⌊(q+2)/2⌋` Paare streicht `q`-mal mehr. Richtig: Für jedes Tripel disjunkter Paare gilt `ε_Tripel ≤ 2Σ_r M^{(e_r)}/B`. Das Minimum über alle Tripel ist höchstens das Mittel, also `≤ 6M̄/B`, sogar ohne Faktor `1 + O(1/q)`.

**A2, Satz 1 (2): hält.** Das ist R″ zusammen mit dem unbedingten Teil von S2c (Nr. 386, **B**): `6M_max ≥ U + d ≥ (2 + 4/(c−2) − O(c/q))·B/q`. Exakt (A3): `ε_min·q` aus S2 mit `2P₂ ≤ qJd` und `P_KR ≤ Jd` liegt bei `q = 256` bis 8 % unter `2c/(c−2)` (bei `c = 2,5`: 9,21 gegen 10), bei `q = 65536` gleichauf. Das Fehlerglied ist also echt, und die Form mit `(c−2) + (2c+3)/q` im Nenner ist gleichmäßig in `c ∈ (2, C]`. Das braucht 1b.

**A3, Korollar 1b: hält als Implikation.** Geprüft:
- **Schichten mit `c_λ = 0`:** exaktes `OA(Q; q−2, q, q)`, Mindestabstand 3, `M = 0`. Jede Ankerschicht ist geradeneinfach und blockierend in `[q]^q`, also `c_λ ≥ 0`.
- **Fensterschichten:** `Σ M ≤ q·d/(7(C−2)) = c/(7(C−2))·B/q`.
- **Schwere Schichten** (`c_λ > 3(C−2)Q/q`): nach Markov höchstens `cq/(3(C−2))` Stück, je `M ≤ (Q + c_λ)/2`, zusammen `≤ c/(6(C−2))·B/q + cB/(2q²)`.
- **Vergleich:** Summe `≤ (13c/(42(C−2)) + C/(2q))·B/q`. Die untere Schranke aus (2) fällt in `c`, die obere steigt. Beide an `c = C` verglichen: `14C/(42(C−2))` gegen `13C/(42(C−2))`. Der Abstand `C/(42(C−2))·B/q` ist gleichmäßig in `c`; der Widerspruch steht also für alle `q ≥ q₀(C)`.
- **Fall `c ≤ 2`:** richtig, sogar schärfer: `L ≥ 0` und `2P₂ ≤ qJd` erzwingen `c ≥ 2(q−1)/(q+1)`. Dann gilt `L ≤ 2B + O(B/q²)` und nach (1) `M_max ≥ B/15 − O(B/q)`. Die obere Schranke derselben Zerlegung ist `O(B/q)`.
- **Exakt (A3):** Widerspruch für alle Gitterwerte `c ∈ [2(q−1)/(q+1), C]` ab `q = 128` (`C = 4, 5`) bzw. `q = 256` (`C = 3, 8, 16`). Bei `c = C` ist der Abstand knapp: `q = 4096`, `C = 5` ergibt 0,555 gegen 0,517.

Präzisierungen zu A3:
- (a) **Asymptotik der Voraussetzung.** `(St_{1/q})` wird nur für `q ≥ q₀(C)` gebraucht und sollte so formuliert sein. Bei kleinem `q` ist sie verletzt: `q = 4, c = 2` hat `M = 6 = 0,75·qc` (Nr. 389); `q = 5`, `δ = 3, 4` hat ferne Schichten mit `M_W = 5` (Nr. 379).
- (b) **„In Nr. 379 entspricht das `M_W = o(q)`“ ist ungenau.** Für Lifts `T = Λ⁻¹(W)` ist `c_T = δQ/q²`. Jede Konfliktkante von `W` hebt sich zu einem perfekten Matching zwischen zwei Fasern, und eine Knotenüberdeckung von `W` hebt sich zu einer von `T`. Also gilt `M_W·Q/q² ≤ M(T) ≤ 2M_W·Q/q²`. `(St_{1/q})` heißt dann `M_W ≤ δq/(7(C−2))` (notwendig) bzw. `M_W ≤ δq/(14(C−2))` (hinreichend). Das ist `O(δq)` mit kleiner Konstante, nicht `o(q)`. Wegen des verbreiterten Fensters muss es für alle `δ ≤ 3(C−2)q` gelten, nicht nur für festes `δ` (siehe Teil 2, Punkt 1).
- (c) **Untere Fenstergrenze.** `(St_{1/q})` verlangt die Schranke schon ab `c_T = 1`; (St) in Nr. 302 hat eine untere Grenze `μQ/q²`. Ohne eine Schranke für Schichten mit kleinem `c_λ` bricht 1b: bis zu `q²` solcher Schichten zu je `M ≤ Q/2` ergäben `B/2`. Für `c_T < Q/q²` genügt allerdings weniger, etwa `M(T) ≤ q·max(c_T, Q/q²)/(K′(C−2))` mit größerem `K′`. Nachgerechnet habe ich diese Abschwächung nicht.

**Ob `(St_{1/q})` selbst falsch ist:** Ein Gegenbeispiel ist mir nicht bekannt.
- Nahe Lift-Schichten (`M_W ≤ δ`), Achsensterne (`M_W = δ + 1`, Nr. 379/LEMMA_Z_ST4) und ganz `[q]^q`-Schichten der Form „OA plus Löcher“ oder „OA minus Wort plus Stern“ (`M ≤ c_T`) erfüllen sie für großes `q`.
- Nr. 307 Satz 4b (`M ≤ qc` bei Zentrenabstand ≥ 4) liegt um den Faktor `7(C−2)` darüber.
- Nr. 305 Satz 1 lässt als zweite Alternative `M ≥ ⌊q/2⌋` zu. Gäbe es dafür Schichten mit `c_T < 3,5(C−2)` für große `q`, so wäre `(St_{1/q})` falsch. Das ist offen (Teil 2, Punkt 2).

**A4, R″ ersetzt? Nein.** 1b ist R″ (Nr. 371, Streichung unverändert) plus der *unbedingte* Teil von S2c statt (FC₀). Ersetzt ist nur das zweite Glied der Kette, (FC₀). Dafür wird (St) zu `(St_{1/q})` verschärft, in drei Richtungen:
- Schranke `q c_T/(7(C−2))` statt `κq²c_T`,
- obere Fenstergrenze `3(C−2)Q/q` statt `KQ/q²`,
- untere Fenstergrenze `1` statt `μQ/q²`.

Es gibt jetzt zwei getrennte Wege zu Lemma Z: (St) + (FC₀) über Nr. 371 und `(St_{1/q})` allein über 1b. Keiner der beiden macht den anderen überflüssig, denn `(St_{1/q})` ist echt stärker als (St). Die Abnahme-Einordnung „beseitigt den zweiten Strang (KD/FC₀) ganz“ (Nachtrag 259) gilt nur auf dem zweiten Weg.

**A5, Korollar 1a: hält mit Präzisierung.**
- **Erster Spiegelpunkt.** Aus `L ≤ λB` folgt nach Satz 1 (1) `M_max ≥ 2B/(3(4+C+2λ)) − O(CB/q)`. Ein Verstoß gegen (St) folgt daraus nur, wenn (St) bis `c_T = 1` hinunter gilt; mit der unteren Grenze `μQ/q²` aus Nr. 302 können Schichten mit kleinem `c_λ` das ganze `M_max` tragen. Schwere Schichten tragen höchstens `cB/(2K)`, daher `κ = Ω(1/(C(C+λ)))` bei `K ≳ C(C+λ)`; das stimmt.
- **Zweiter und dritter Spiegelpunkt** stimmen.
- **„Keine Reduktion in eine Richtung“ ist Deutung, kein Satz.** Bewiesen ist: Unter (St) ist `(LV)_W` gleichwertig zu Lemma Z. Die Umkehrung „unter `(LV)_W` ist (St) gleichwertig zu Lemma Z“ gilt nicht, denn Lemma Z sagt nichts über einzelne Schichten.
- **Strukturteil:** Die Mittelungsformel (Faktor `C(q,2)/C(q+2,2)`) und die Schichtidentität `Σ_{x∉T}(cov_T(x) − 1) = −(q−1)Q + (q²−q+1)c_T` habe ich von Hand nachgerechnet. Beide stimmen.

### B. LEMMA_Z_LV_NEON: Satz 1a/1b, Profil I

**B1, Satz 1a: hält.**
- `H` ist geradeneinfach und blockierend, `cov ≡ q+2` außerhalb, `L = (q+1)/2·q²d`.
- Volle Zählung `q = 2, 3, 4, 5`, dazu die Verlustidentität getrennt über `P₂`: `L = 24, 972, 30720, 937500`, jeweils gleich der Formel.
- `H` ist ein lateinischer Hyperwürfel. Der Wert `(q+1)/2` ist genau die Obergrenze aus Opus' Satz A (Nachtrag 257), also kein Widerspruch.

**B2, Satz 1b: hält.**
- Die Ausnahmepaare `{1, q+2}`, `{2, q+1}`, die Blockierung durch `W₁`, `W₂`, die Unabhängigkeit der drei Formen auf `H`, die Flächenzahl `(q + ½ + 1/(2q))B` und die Rechnung in der Flächenform sind von Hand geprüft.
- Volle Zählung (B2, `F₄` explizit): `q = 2, 3, 4` gibt exakt Neons Werte (`|S| = 7, 57, 592`; `L = 17, 450, 10800`; `H₀ = 1, 24, 432`).
- Bei `q = 5` ist `|S| = 7625`, `L = 271000`, `L/(q²d) = 2,409 > 2`.
- Beide Familien liegen bei `d ≥ (2 − 3/q)B`, weit außerhalb des Fensters, wie Neon selbst sagt.

**B3, Profil I: hält an allen acht Tabellenzeilen** (exakt in Brüchen, B3 im Prüfer).
- **N14:** `H₀ = Jdm − (q−1)B − (q²+q−1)d`, `N₁ = (B+d)(q+2)(q−1) − 2Jdm ≥ 0`, Punktzahl `H₀ + N₁ + N₂ = (q²−1)B − d`.
- **Flächenform:** `L = Σ_F(m_F−1)² − (q−1)B − (q²−q−4)d/2` gibt denselben Wert wie N14 und wie Neons geschlossene Form `C(q³+q+6)/(4q²) − (q−1)`.
- **(V):** `2m = q+1`; `d(q³+q+6) ≥ 4(q−1)B` für `C > 4`; Geradenform `D(m−1) = q−1` mit `D = 2`, also Gleichheit in (G).
- **S2:** Die Quotienten `A_K A_S/A_KS²` sind für `P_KR = 0` 2,033 / 1,496 / 1,054 / 19,682 / 58,903 / 1,151 / 1,125 / 1,500. Das sind exakt Neons Spalte; bei `P_KR = Jd` liegen sie etwas höher. S2 tötet das Profil also nicht.
- **Zusätzlich geprüft:**
  - Würfelbilanz: Der gesamte Würfelüberschuss `C(q+2,3)·d` sitzt in den `Jhq/3` schweren Würfeln mit `k = m−1`, alle anderen Würfel sind exakt. Das passt zu den 3-Flügel-Sternen.
  - (LS) hat je Fläche Gleichheit.
  - Der Stern `T₃` ist für `q = 3 … 11` geradeneinfach und trifft jede Ebene, mit genau einer schweren Ebene der Größe `(q+1)/2` je Orientierung.

Präzisierungen zu B3:
- **Nicht ganzzahlig.** `h·B = 2CQ/(q−1)` ist wegen `ggT(q−1, q) = 1` nur für `(q−1) | 2C` ganz, an keiner der acht Zeilen. Profil I ist ein rationales Zählprofil (wie Fables Tiefmulde). Neon behauptet keine Existenz, aber „besteht alle Bilanzen“ gilt nur für die gebrochene Fassung.
- **Satz 3.** „(St) erfüllt“ setzt zusätzlich eine gleichmäßige Schichtverteilung voraus (`c_λ = CQ/q²`, `|R ∩ S_λ|` gleich verteilt). Das Profil legt sie nicht fest; es ist eine weitere Profilannahme.
- **Umfang der Prüfung.** Die übrigen 20 der 25 Bilanzen ((FE), (E″), (H), (P), (Q), F4c, S3 usw.) habe ich nicht nachgerechnet; für sie bleibt Belegart C.

### C. HELIUM_RECHNUNGEN: q = 25 und Teil 3

**C1, 3-Geraden-Bildmengentheorem: hält.**
- **Voraussetzungen.** Planar und höchstens 2-zu-1 erzwingt `Σ_y N_y² = 2q − 1`: Je `a ≠ 0` gibt es genau ein `x` mit `f(x+a) = f(x)`. Also gibt es genau ein Singleton und `(q−1)/2 = 12` Doppelfasern. Nach Translation ist `f(0) = 0` einziges Urbild von 0, und `|I| = 12`.
- **Fourier.** Für `b ≠ 0` ist `x ↦ ⟨b, f(x)⟩` bent, also `|S_b|² = 25` mit `S_b = 1 + 2n₀ + Σ 2n_kζ^k`.
- **Kurzer Handbeweis** (statt Aufzählung): Die Galois-Konjugierten von `S_b` sind die `S_{tb}`, `t ∈ F₅^×`, alle vom Betrag 5. Also ist `N(S_b) = 5⁴`, `(S_b) = (5)` und `S_b = ±5ζ^j` (Kronecker). In der Basis `1, ζ, ζ², ζ³` ist der konstante Koeffizient `1 + 2(n₀ − n₄)` ungerade, alle anderen sind gerade. Das erzwingt `j = 0`. Aus `S_b = 5` folgt `(4,2,2,2,2)`, aus `S_b = −5` folgt `(0,3,3,3,3)`.
- **Folgerung.** Jede Gerade durch 0 trägt 0 oder 4 Punkte von `I`; mit `|I| = 12` ist `I` genau die Vereinigung dreier punktierter Geraden.
- **Rechnung (C1):** Aufzählung komplex und über die Normform gibt dieselben zwei Lösungen.

**C2, Fallzerlegung: hält.**
- **Kollinear-Ausschluss** (`p = 5`): Liegen alle Faserpaare auf Geraden, so ist auf jeder Geraden nur die Paarung `{x, −x}, {2x, 3x}` mit Planarität verträglich; dann ist `f` gerade. Ein Gegenbeispiel hat also ein unabhängiges Faserpaar `{x, y}`.
- **Normierung.** `B` ist durch `Bx = e₁`, `By = e₂` festgelegt, `A` durch `A f(x) = e₁` bis auf `Stab(e₁) ≅ AGL(1,5)`.
- **Werte von `v = f(e₁+e₂)`.** `v ≠ 0` (Singleton), `v ≠ e₁` (Faser voll), `v ≠ 2e₁` (Planarität bei `d = e₁`: `D_{e₁}f(0) = e₁ = D_{e₁}f(e₂)` wäre doppelt).
  - `v ∉ ⟨e₁⟩`: Genau ein `A ∈ Stab(e₁)` bildet `v` auf `e₂` ab. Die dritte Gerade ist dann eine der vier `⟨e₁ + te₂⟩`, das sind die Fälle `indep:t`.
  - `v ∈ {3e₁, 4e₁}`: `AGL(1,5)` wirkt scharf 2-fach transitiv auf den fünf übrigen Geraden, die beiden freien Geraden lassen sich also auf `⟨e₂⟩, ⟨e₁+e₂⟩` legen, ohne `f(e₁), f(e₂), f(e₁+e₂)` zu ändern. Das sind die Fälle `dep:3`, `dep:4`.
- **Rechnung (C2):** Alle 2400 Bildlagen `(c, v, I)` zu einem unabhängigen Paar werden von einem `A ∈ GL(2,5)` auf einen der sechs Fälle abgebildet (je 480 auf `indep:t`, je 240 auf `dep:k`), keine bleibt übrig.
- **Kodierung.** `sat_s_q25_3line.py` habe ich gelesen. Die Klauseln „exakte Starterpartition“ folgen aus Planarität und Faserstruktur, weil jedes `±d` von genau einem Faserpaar benutzt wird. Sie sind zulässig.
- **Unabhängiger Gegenlauf (C3)**, eigene Kodierung **ohne** 3-Geraden-Satz, nur mit `f(e₁) = f(e₂) = e₁`, `f(e₁+e₂) ∈ {e₂, 3e₁, 4e₁}`, Planarität funktional über Differenzvariablen kodiert: in allen drei Fällen **nicht entschieden** (Zeitlimit 1800 s je Fall, CaDiCaL 1.9.5; ohne Planarität jeweils SAT). Die Kodierung ist durch Einsetzproben kontrolliert: `x²` über `F₂₅` wird angenommen, `x²` mit zwei vertauschten Faserwerten (2:1, nicht planar) verworfen. Der Gegenlauf trägt das Urteil also nicht; es ruht auf dem Handbeweis zu C1/C2 und auf Heliums DRAT-Zertifikaten.

Damit ist **(S) für `q = 25` durch Heliums sechs DRAT-Zertifikate gedeckt**. Die Zertifikate selbst hat die Abnahme reproduziert (Nachtrag 260). Bedingt war nur der Satz; er hält.

**C3, Symmetriebrechung Teil 3: hält.**
- **Schubfach.** Je Richtung gibt es 16 Fasern mit `Σ e_F = 2`, also `M_I ≤ 2`, und `M ≥ 7` erzwingt eine Richtung mit `M_I = 2`. Dort hat das Muster genau zwei Fasern der Größe 2, alle anderen der Größe 1, und beide Kanten liegen im Matching. Die vier Wörter sind damit in keiner anderen Richtung matchbar; dieses Zusatzwissen benutzt die Kodierung zu Recht.
- **Normierung unter `S₄ ≀ S₄`.** Erst `I₀ = {2,3}`, dann `F₁ = (0,0)` per Symbolpermutation in den Spalten 0, 1. `F₂ = (a,b)`: Ist eine Koordinate 0, wird nach Tausch der Spalten 0 ↔ 1 daraus `(0,1)` (A); sonst `(1,1)` (B). Danach `w₁ₐ = 0` und `w₁_b` mit einer oder zwei Abweichungen in den Spalten 2, 3 (Fall 1 bzw. 2). Alle benutzten Abbildungen fixieren `I₀`, `F₁` und `F₂`. Die vier Fälle sind erschöpfend.
- **Modell.** Heliums Kodierung verlangt keine Geradeneinfachheit (Fall „Distanz 1“, und `verify_layer` prüft sie nicht). Das ist eine Relaxierung: UNSAT dort schließt geradeneinfache Schichten erst recht aus. Für geradeneinfache Schichten sind die Fälle A1, B1 leer.
- **Erreichtes Maximum.** Heliums Positivkontrolle `check_m6` beweist ohne Geradeneinfachheit nichts darüber, dass `M = 6` erreicht wird. Das stützt sich auf den Zeugen `S_q4_c2_M6.txt` aus Nr. 379: geradeneinfach, `|S| = 18`, `M = 6` (im Schnellteil geprüft). Unabhängig davon findet eine symmetriefreie SAT-Kodierung (nur `(0,0,0,0) ∈ S`) eine geradeneinfache Schicht mit `M = 6` in etwa 2 s.
- **Gegenläufe `M ≥ 7`, geradeneinfach:** (C4) nur `(0,0,0,0) ∈ S`; (C5) nur die offensichtlich zulässige Brechung `I₀ = {2,3}`, eine Kantenfaser `(0,0)`. Beide **nicht entschieden** (Zeitlimit 1800 s). Ein früherer Lauf von C4 ohne wirksames Zeitlimit war nach 45 min ebenfalls offen. Auch hier ruht das Urteil auf dem Handargument zur Zulässigkeit der Brechung; Heliums UNSAT selbst ist nicht nachgerechnet.

---

## Teil 2 – Was sich ergibt (vermutet)

1. **`(St_{1/q})` und (F₄) sind auf Lifts mit festem `δ` dasselbe; neu ist nur `δ ≍ q`.** Nach Satz N (LEMMA_Z_ST4_OPUS) gilt für festes `δ`: (F₄) ⇒ `M_W ≤ δ` ⇒ `(St_{1/q})` auf diesen Lifts ⇒ (St₄). Unter (V_ε) gilt auch (St₄) ⇒ (F₄), weil eine ferne Schicht dann `M_W ≥ min(εq², ρ*)/2 ≍ q²` hat, und das ist mehr als `δq/(7(C−2))`. Wegen der Dichotomie „`M_W ≤ δ` oder `M_W ≍ q²`“ kostet die Verschärfung um den Faktor `q` bei festem `δ` also nichts. Was `(St_{1/q})` auf Lifts darüber hinaus verlangt, ist das verbreiterte Fenster `q − 2 ≤ δ ≤ 3(C−2)q`. Dort ist Satz S leer (`ρ* = 1`), und ferne Schichten gibt es (Achsenstern). Nötig wäre eine `δ`-gleichmäßige Schranke `M_W ≤ δq/(14(C−2))`. Achsensterne und ihre disjunkten Vereinigungen (`M_W ≈ δ(1 + 1/(q−2))`) erfüllen sie weit. Die Einordnung in Nachtrag 259 („unter (F₄) gälte `(St_{1/q})` auf allen Lifts“) gilt also nur für `δ ≤ q − 3`.

2. **Schichten, die keine Lifts sind, kleiner Überschuss: Satz S gilt vermutlich wörtlich in `[q]^q`.** Lemma A braucht nur „Transversale = Code mit Mindestabstand 3, der jede Fläche einmal trifft“. Das gilt für jedes exakte `OA(Q; q−2, q, q)` `C₀`: Ein `e ∉ C₀` hat höchstens einen Nachbarn in `C₀`, jeder andere Schatten liegt in genau einer Fläche mit `e`. Dann gilt (S1) `(ρ + c)(ρ + q − 2) ≥ ρ·C(q,2)` für `T` gegen jedes `C₀`: Entweder ist `C₀ ⊆ T` (dann `M ≤ τ ≤ c_T`), oder `T` verfehlt von jedem exakten OA mindestens etwa `q²/2 − O(c_T q)` Wörter. Für `c_T ≤ q − 3` reduziert sich `(St_{1/q})` dann auf eine volldimensionale Fassung von (F₄): Für große `q` gibt es keine fernen Schichten mit kleinem `c_T`. Das ist genau die zweite Alternative `M ≥ ⌊q/2⌋` aus Nr. 305 Satz 1. Bewiesen ist sie nur, wenn die guten Scheiben gruppenaffin sind (Nr. 305 Satz 4). Es fehlen die nicht gruppenaffinen MDS-Codes (`q = p²`, Nr. 305 §7.2) und ein (V_ε)-Gegenstück in `[q]^q`.

3. **Schichten, die keine Lifts sind, großer Überschuss: Es fehlt ein Bezugs-OA, nicht eine Matchingschranke.** Für `q ≤ c_T ≤ 3(C−2)Q/q` hilft die Schattenzählung nicht mehr (die Lücke verschwindet wie bei Lifts ab `δ ≈ q`), und Korang-`r`-Lifts schwächen sie je Korang um den Faktor `q` (LEMMA_Z_ST4 §7). Nr. 307 Satz 2b gibt aber relativ zu einem *gegebenen* exakten OA `C₀` für jede Komponente von `T △ C₀` mit Radius `≤ αq` die Schranke `|A_ℓ| + |R_ℓ| ≤ C(α)c_ℓ`. Zerfällt `T △ C₀` ganz in solche Komponenten, so folgt `M ≤ τ ≤ C(α)c_T`. Das ist mit Abstand stärker als `(St_{1/q})`, weil `C(α)` nicht von `q` abhängt. Vermutet: `(St_{1/q})` folgt aus einer Aussage **(Ref_α)**: „Jede geradeneinfache blockierende Schicht im verbreiterten Fenster hat ein exaktes OA `C₀`, relativ zu dem alle Komponenten von `T △ C₀` Radius `≤ αq` haben.“ Die offene Stelle verschiebt sich dann von „wie groß ist `M`“ zu „gibt es ein Bezugs-OA in lokaler Nähe“, wie bei (F₄). Den Komponentenbegriff und die Voraussetzungen von Nr. 307 Satz 2b habe ich dafür nicht nachgeprüft.

---

## Reproduktion

`scripts/fernziel/gegenlese_259_260/run_all.sh` prüft `SHA256SUMS`, führt die drei Prüfer aus und vergleicht mit `output.txt` (bytegleich). Zeiten gehen nach `stderr`. Schnellteil: etwa 7 s (4 vCPU). `GEGENLESE_SAT=1 ./run_all.sh` hängt die SAT-Gegenläufe an (sequenziell bis etwa 2,5 h, Zeitlimit 1800 s je Instanz) und vergleicht mit `output_sat.txt`; diese Datei stammt aus parallelen Einzelläufen derselben Funktionen. Abhängigkeiten: Python 3, `networkx`, `python-sat` (CaDiCaL 1.9.5; `pip install python-sat networkx`).

| Prüfer | Inhalt | Laufzeit |
|---|---|---|
| `a_satz1_korollar1b.py` | A1 Streichung `[4]⁶`; A2 Satz 1 (1) exakt; A3 Satz 1 (2), Korollar 1b, `q₀(C)` | ≈ 4 s |
| `b_lv_profile.py` | B1/B2 volle Zählung Satz 1a/1b `q ≤ 5`; B3 Profil I exakt; B4 3-Flügel-Stern | ≈ 2 s |
| `c_helium_checks.py` | `schnell`: C1 3-Geraden; C2 Fallzerlegung; Zeuge Nr. 379. `sat`: C3 `q = 25` ohne 3-Geraden-Satz; C4/C5 `q = 4`, `c = 2`, `M ≥ 7` ohne bzw. mit minimaler Brechung | ≈ 1 s (`schnell`); `sat` bis ≈ 2,5 h, alle UNSAT-Instanzen nicht entschieden |

Hardware: 4 vCPU (Container), ein Prozess je Prüfer.
