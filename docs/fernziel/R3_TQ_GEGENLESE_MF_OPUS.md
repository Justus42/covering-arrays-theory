# Gegenlese Satz MF (Mittelflächen in Klasse (a))

**Ergebnis.** Satz MF hält. Ich habe keinen Fehler gefunden, auch keine Doppelzählung. Die Aufteilung (2), die Identität (3) und beide Zuordnungen in §2 stimmen. Die Konstanten 144 in (1) und 8, 576 in (4) sind richtig. Lemma Z folgt in Klasse (a) für `L = o(q^{2/3})` und für `ML⁴ = o(q³)`. Die Bausteine werden in ihrem Gültigkeitsbereich benutzt. Nötig sind nur Präzisierungen im Text (K1–K4 unten). **Empfehlung: Nr. 208, 209 → B.** Nr. 210 bleibt Skizze.

15.12.2026 · Lauf-ID `GEGENLESE-MF` · Claude Opus (Claude Code) · Gegenstand: [`R3_TQ_MITTELFLAECHEN_ASTRA.md`](R3_TQ_MITTELFLAECHEN_ASTRA.md) §1–3 (Codex, Astra 6.3), Einordnung [Nachtrag 50](R3_TQ_ABNAHME_2_CLAUDE.md). Zielzelle R3/R4, `CA(q^q+d; q, q+2, q)`. Art der Arbeit: Beweisprüfung von Hand. Zusätzlich eine exakte Rechenkontrolle mit `q = 5` an 7 echten Mengen der Klasse (a), Seed 20261215. Hardware: 4 Threads, Xeon 2,1 GHz, Python 3.13, nur Standardbibliothek. Laufzeit 26 s. Durchsatz und Bestwert entfallen. Die Lieferung und THEOREMS habe ich nicht geändert.

## 1. Lastteilung und Zuordnungen (§1, §2): hält

- **(2) hält.** `Σ_F P(F) = Σ_{g: D_g>0} λ_g` ist eine Umordnung. Jede Gerade, die in einer vollen Fläche liegt, trägt genau einen Punkt. Eine leichte Fläche `G` enthält je Richtung höchstens `m_G` belegte Geraden. Also wird ihr `m_G − 1` höchstens `2m_G ≤ 2L` mal gezählt. Das Teilen durch `D_g` verhindert, dass ein `λ_g` mehrfach auf verschiedene `F` verbucht wird. Eine leichte `G ≠ F` schneidet `F` in höchstens einer Geraden. Sie steht deshalb in `P(F)` höchstens einmal.
- **(3) hält exakt.** Durch `g ⊂ F` gehen genau die `q+1` Flächen `g + L_c`. Jede liegt in `Q_c(F)` (für `c` = andere Richtung von `F` ist es `F` selbst). Ein lateinischer Würfel liefert genau eine volle Fläche. Jedes Paar `(c, F′)` mit nicht lateinischem `c` und voller Querfläche `F′` enthält genau eine Gerade von `F`. Also ist `E = Σ_{c nicht lat.} s_c(F)`, und jedes Paar zählt einmal.
- **§2.1 hält.** Für `F′ ∥ {i,c}` mit `x_j = β₀` enthält `G_α` den Punkt von `F` auf `g_α` und den Punkt von `F′` auf der `c`-Geraden `{x_i = α, x_j = β₀}`. Beide fallen genau dann zusammen, wenn der Punkt auf `F ∩ F′` liegt, und das geschieht für genau ein `α`. Nach W2 sind höchstens `L` der `G_α` voll. **Keine Doppelzählung.** Zu festem Paar `(g, G)` mit `G` leicht ist `c` durch `G` bestimmt. Verschiedene `F′` haben verschiedene `β₀`, also verschiedene Zusatzpunkte, und keiner davon ist der `F`-Punkt. Damit passen sie in `m_G − 1`. Beiträge aus `F′ ∥ {j,c}` landen auf Flächen `{i,c}`, also auf anderen Summanden. Cauchy–Schwarz je Paar über verschiedene `j`-Geraden ist richtig. Die Schranke `Σ_{j-Geraden} D ≤ q(k+1) + E` folgt aus (3).
- **§2.2 hält.** Die Zahl der Richtungen ist `n − 2 = q`. Jede nicht lateinische Richtung mit voller Querfläche zählt in `E` mindestens einmal, also gibt es `≥ q − k − E > 5q/8` Richtungen ohne volle Querfläche. Hoch belastete Geraden: `< E/(q/W) < W²/(8q) = H/8`. Zum Fall `H = q/L`: Urbilder über einer hohen `i`-Geraden liegen in deren (leichter) Querfläche. Zum Fall `H = √(q/M)`: Höchstens `(H/8)²` Positionen haben zwei hohe Geraden, über jeder liegen `≤ M` Punkte. **Keine Doppelzählung.** Jeder Punkt wird genau einer niedrigen Geraden `g` zugewiesen. `G = g + L_c` ist leicht (keine volle Querfläche) und trifft `F` genau in `g`, also in einem Punkt. Verschiedene `c` geben verschiedene `G`. Die Schranke `q²/(4(k+1+q/W)) ≥ qW/(8(k+1))` folgt aus `q/W ≥ 1`.
- Die beiden Fälle in §2 werden nur alternativ benutzt, nicht addiert. Das ist korrekt.

**Kontrolle (Rechnung, `q = 5`, `n = 7`).** [`check_mf.py`](../../scripts/fernziel/mf_gegenlese/check_mf.py) baut die Mengen `S = Λ⁻¹(Fe₁ ∪ Fe₂)` über `F_5`. Dabei sind: der gemischte Zeuge der K2-Gegenlese (unabhängig nachgebaut), drei zufällige `Λ`, eine Menge mit `κ ∈ {0,1,2}` und zwei Mengen mit `M = L = 2`. Alle haben `L = 2 < q/2`. Für **jede** volle Fläche (4375 bis 7500 je Menge) wird geprüft:
- (3) exakt und `#Paare = E`;
- in §2.1 jede Zuordnung einzeln (je `(g,G)` höchstens `m_G − 1` verschiedene Zusatzpunkte, alle ungleich dem `F`-Punkt), dazu gewichtete Summe `≤ P(F)` und `P(F) ≥ E(q−1−L)²/(q(k+1)+E)`;
- in §2.2 dasselbe mit `τ = q/W` und `#hoch ≤ E/τ`;
- außerdem (2), W2 für alle Würfel, Lemma K, `v ≤ L(m−1)`, (I)/K3′ exakt und (4).

Ergebnis: 7/7 ohne Verletzung (`raw.txt`). **Negativkontrolle:** Wird der Ausschluss des Schnittpunkts in §2.1 weggelassen (`NEG=1`), schlägt die Kapazitätsprüfung `m_G − 1` an allen 7 Mengen an (`neg.txt`). Grenzen der Kontrolle: Alle Mengen sind linear, `q = 5`, `M ≤ 2`. Die Konstanten in (1) sind auf `q ≥ 8` ausgelegt und hier nicht aussagekräftig (verletzt wird (1) trotzdem nirgends). Die Asymptotik beruht allein auf dem Handbeweis.

## 2. Konstanten in (1), (4) und Wertbilanz (§3): hält

- **(1), Konstante 144:** Aus `L < q/2` und `q ≥ 4` folgt `q − 1 − L ≥ q/4`. `E ↦ Eq²/(16(q(k+1)+E))` ist steigend. Bei `E = W/8` gilt `W/8 ≤ q(k+1)/8` (wegen `W ≤ q`), also ist der Nenner `≤ 18q(k+1)`. Das ergibt `qW/144(k+1)`. §2.2 liefert sogar `qW/8(k+1)`.
- **Volle Flächen:** Für `k ≥ q/4` gilt `2q(q−1)/(k+2) ≤ 8q(q−1)/(q+8) < 8(q−1)`. Für `k < q/4` gilt `2q(q−1)/(k+2) ≤ 2q(q−1)·144P(F)/(qW) = 288(q−1)P(F)/W`.
- **(4):** `Σv ≤ L·R_l + 8R_v + (288(q−1)/W)·2L·R_l`, mit `R_l, R_v ≤ Jd`. Das ist richtig, aber großzügig: Wegen `R_l + R_v = Jd` würde statt der Summe `L + 8 + …` schon `max(L + 576(q−1)L/W, 8)` reichen.
- **`η_ε`:** `Σ_{wertvoll}(m−1) ≤ Σv/(εq)` gibt die behauptete Schranke. Wegen `W ≤ q` und `qL/W ≥ 1` ist sie `O(L/(εW))`.
- **`d`:** Mit K3′ gilt `(q−1)B − (q+1)d ≤ Σv`, daraus folgt die Formel. Für `q ≥ 8` gilt `L + 8 + 576(q−1)L/W ≤ 585·qL/W` und `q + 1 ≤ (9/64)q²`. Daraus ergibt sich explizit **`d ≥ q^{q−2}·(W/L)/471`** (siehe K4).
- **`W/L`:** `W/L = √(qH)/L = max(q/L^{3/2}, q^{3/4}/(LM^{1/4}))`. Also folgt Lemma Z genau für `L^{3/2} = o(q)` oder `ML⁴ = o(q³)`. In Klasse (a) gilt stets `M ≤ L`: Liegt eine Gerade in einer vollen Fläche, trägt sie einen Punkt; sonst liegt sie in einer leichten Fläche. Bei `M = L` ist `H = q/L`, wie in §4 behauptet.
- **Vergleich mit Korollar Z(a):** Bei `M = L` gilt `q^{q−1}/L^{3/2} ≥ q^{q−3/2}/L` für `L ≤ q`, also ist MF auf ganz `[1, q/2)` mindestens so stark. Bei `L = 1` stimmt es mit `Ω(q^{q−1})` aus Satz I überein. Ein Widerspruch zu bekannten Schranken ergibt sich nicht.

## 3. Bausteine im Gültigkeitsbereich: hält

| Baustein (THEOREMS) | Verwendung in MF | Bereich eingehalten? |
|---|---|---|
| W2 (Zeile Korollar Z(a), B) | §1; §2.1 „höchstens `L` der `G_α` voll“ | ja: Klasse (a), `L < q/2 < q` |
| Lemma K (ebd., B) | §3, `v ≤ 2q(q−1)/(κ_F+2)` | ja: `F` voll, Klasse (a); `κ_F` gleich definiert |
| Satz I / Korollar Z(a) (ebd., B) | nur Motivation und Vergleich (I1) | wird nicht als Prämisse benutzt |
| (★), W1 (Zeile Satz A/A′, B) | als „Ausgangspunkt“ genannt | **nicht benutzt.** (2) ersetzt (★) und ist in §1 selbständig bewiesen; §2.1 zählt selbst, ohne W1 |
| Satz A, A′ | gar nicht | – |
| K3′ (Zeile Satz T′, B), Lemma R (B) | §3: `Σv ≥ (q−1)B − (q+1)d`; Definition `η_ε` | ja: echte Mengen, festes `ε` |

Satz MF verlangt keine Annahme über `d`, gilt also für alle Arrays der Klasse. Das ist stärker als die Form von Lemma Z mit `d ≤ Cq^{q−2}`. Die Übertragung auf Kernmengen im Lochschnitt schließt die Lieferung selbst aus (§4). Das teile ich: §2.2 braucht jede parallele Schicht von `Q_c(F)`, §2.1 die volle Permutation `F′`.

## 4. Korrekturen (nur Text)

- **K1 (§1):** „Ausgangspunkt sind (★) und W1“ ergänzen um: „benutzt werden nur W2, Lemma K, K3′ und Lemma R; (2) ersetzt (★)“.
- **K2 (§2.1, Überschrift):** Die Schranke `P(F) ≥ E(q−1−L)²/(q(k+1)+E)` gilt für jedes `E`. Die Fallgrenze `E ≥ W/8` wird erst im letzten Schritt gebraucht.
- **K3 (§2.2):** „mindestens `q/2` Punkte“: genauer `≥ q − 1 − q/8`. Im zweiten Fall genauer `≤ (H/16)²` Positionen. Beides ändert nichts.
- **K4 (Ergebnis, §3):** Die Konstante ausweisen: `d ≥ q^{q−2}·(W/L)/471` für `q ≥ 8`. „Geradeneinfach“ heißt im Projekt `M = 1`; Nr. 209 sagt „`M` beschränkt“. Beides trägt, weil `ML⁴ = o(q³)` bei `M = O(1)` genau `L = o(q^{3/4})` ist.

## 5. Belegart-Empfehlung

| Nr. | Aussage | Empfehlung |
|---|---|---|
| 208 | Satz MF, `d = Ω(q^{q−2}·max(q/L^{3/2}, q^{3/4}/(LM^{1/4})))`, Lemma Z für `L = o(q^{2/3})` | **B** (Handbeweis, gegengelesen von Claude Opus als zweiter Modellfamilie neben Codex/Astra; Identitäten und Zuordnungen bei `q = 5` gerechnet) |
| 209 | Lemma Z für `ML⁴ = o(q³)`, `L = o(q^{3/4})` bei `M = O(1)` | **B** (wie 208) |
| 210 | Grenze bei `L ≈ q^{2/3}` | Skizze (unverändert) |

Ob eine zweite Gegenlese durch ChatGPT nötig ist, wie in Nachtrag 50 vorgesehen, entscheidet die Abnahme.

Reproduktion: `python3 -I scripts/fernziel/mf_gegenlese/check_mf.py` (Exit 0, `ALL CHECKS PASSED`), Negativkontrolle `NEG=1 …` (alle 7 FEHLER, Exit 0). SHA-256 stehen in `SHA256SUMS` im Skriptordner.
