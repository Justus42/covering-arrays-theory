# Abnahme LEMMA-Z (Fable 5.2, Gegenlese ChatGPT), 10.12.2026

Prüfer: Claude (Opus 5.5). Prüfgegenstand: [`claude/R3_TQ_LEMMA_Z_FABLE.md`](claude/R3_TQ_LEMMA_Z_FABLE.md). Auftrag: [`AUFTRAG_FABLE_LEMMA_Z.md`](auftraege/AUFTRAG_FABLE_LEMMA_Z.md). Gegenlese: [`R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md`](R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md) (Code und Rohausgabe im Anhang dort). Eigene Prüfung: [`abnahme_lemma_z_check.py`](../../scripts/fernziel/ideen/abnahme_lemma_z_check.py), Ausgabe [`ABNAHME_LEMMA_Z_AUSGABE.txt`](ideen/ABNAHME_LEMMA_Z_AUSGABE.txt).

**Ergebnis.** Lemma Z (und damit `Δ = ω(q^{q−2})`) bleibt offen. Übernommen als **B**: Würfellemmata W0/W1, Kopplungsidentität (★), Satz A, Satz A′ mit Korollar, Lemma D, Lemma S mit Trägerschranken, Dreibein-Konstruktion. Lemma Z ist damit in zwei Teilklassen bewiesen (volle Permutationsflächen plus kleine Flächen, mit Nabenschranke oder ohne halbvolle Würfel).

## Übernommen (B)

| Aussage | Inhalt | Prüfung |
|---|---|---|
| W0 | Jeder 3-Würfel hat in allen drei Orientierungen denselben Überschuss `ε_Q`; Verunreinigungsschranke `y_c + z_c ≥ q − 1 − (q−a)(q−b) − e_c(Q)` | ChatGPT Hand + 21 Kontrollwürfel |
| W1 | volle Fläche `F`, `s` volle Orthogonalflächen im Würfel: `light(F,c) ≥ (q−1)(1+s)/4` für `s ≤ q−1` | ChatGPT (Bonferroni, K2, Kreuz, `s = 0`) |
| (★) | `Σ_{F∈𝒱′}Σ_c light(F,c) = Σ_{(p,i)} D′_{p,i}λ_{p,i}` für jede Familie voller Flächen | ChatGPT Bijektion + Zählung an vier Mengen; eigene Zählung Parität ohne Ursprung `q = 3`: 120 = 120 |
| Satz A | jede Fläche voll oder `≤ L` Punkte, jeder Punkt in `≤ D ≤ q/2` vollen Flächen: `d ≥ (q−1)q^q/(LJ(1+4D) − q² − q + 1)` | ChatGPT Schritt für Schritt; Bilanz = abgenommene flache Bilanz ohne `E₁ + H′` |
| Satz A′, Korollar | ohne dichte Richtung: `R(𝒱₀) ≤ 64L(L−1)(q+1)/(q(q−1))·R_l`; kein Würfel mit `≥ q(q+1)/2` Punkten ⇒ `d = Ω(q^{q−1}/L²)` | ChatGPT (Cauchy–Schwarz, Faktoren) |
| Lemma D | dicht ⇒ `v(F) ≤ (3/4)q² − (2/3)q`; global nur `c ≥ 8/3` und nur bei `L² = o(q)` | ChatGPT |
| Lemma S, §3.2 | ein Nichtsingleton je Orientierung ⇒ gemeinsamer Fixwertpunkt `z` (nicht nötig in `S`); `d ≥ ((q−1)B − (q+1)hJq²)/(LJ+q+1)` bei `≤ h` schweren Flächen je Orientierung | ChatGPT |
| Dreibein | für jedes `2 ≤ m ≤ q/2` ein lochfreier Würfel mit je einer `m`-Fläche je Orientierung, keine Doppelgerade, alle Gitterzellen Typ 2 im Würfel | ChatGPT 16 Fälle (`q ≤ 10`); eigener Code 25 Fälle (`q ≤ 12`) |

**Folge für Lemma Z (B):** in Klasse (a) gilt `η_ε → 0` bei `L(1+D) = o(q)` (Satz A) bzw. bei `L² = o(q)` ohne halbvolle Würfel (Korollar A′). Das allgemeine Lemma Z folgt nicht.

## Korrigiert

1. **W0-Lesart:** `(q−a)(q−b) < q−1` heißt nicht `a, b ≥ q − O(√q)`; ein Defizit kann null, das andere linear sein.
2. **Dreibein „kein Stern“:** nur für die *besetzte* Inzidenz richtig. Geometrisch gehen alle drei Flächen durch `(a₁,0,0)` (unbesetzt). Das Dreibein widerlegt einen lokalen Zwang zu Gitterverunreinigung, nicht Lemma Z.
3. **`𝔓_k`, `m ≤ q/2`:** Beweis lückenhaft (setzt `m(k−1) < q` voraus). `k ≥ 3` bleibt durch ChatGPTs Reparatur (Fall `k = 2` direkt), ebenso `c = (2+o(1))k ≥ 6` im Regime `c = O(1)`. `m ≈ (q+2k+2)/k` gestrichen; exakt gilt `m = 1 + [q−1 + (q²d+n₀)/(B+d)]/k`.
4. §2.3 („groß erzwingt klein“) bleibt Skizze.

## Stand der Ordnungsfrage danach

- Bewiesen: `ω` für flache Arrays (`Θ(q^{q−1})`), für Arrays mit schweren Flächen in wenigen Orientierungen (K3), für Korang 4 (K4) und jetzt für volle Permutationsflächen mit kleinen Naben oder ohne halbvolle Würfel.
- Offen genau zwei Stellen: (i) **K2-Inseln** (dichte Würfel mit vielen vollen Flächen), (ii) **Teilpermutationen mit `m ≤ q/2`** (Dreibeine), deren Verträglichkeit über 4-Würfel ungeklärt ist (Kandidat `𝔓_k`).
- Fables Vorschlag: endlicher SAT-Test, ob `𝔓_3`-artige Mengen schon in `[q]⁴` (etwa `q = 6`) an der 4-Würfel-Verträglichkeit scheitern. Billig, aber nur ein Indiz; vor einem Auftrag Modell genau festlegen (welche Reinheitsbedingungen lokal prüfbar sind).

## Credit

Würfellemmata, (★), Satz A/A′, Lemma D, Lemma S, Dreibein, Kandidat `𝔓_k`: Fable 5.2 (Claude). Präzisierungen, Reparatur `k ≥ 3`, Lücke bei `m ≤ q/2`, alle Rechenkontrollen: ChatGPT. Abnahme und eigene Kontrollen: Claude Opus 5.5.
