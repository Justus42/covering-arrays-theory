# Auftrag (ChatGPT, mit Code): Gegenlese MK-KAPAZITAET (Fable) — fünf tragende Stellen

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/mehrwuerfel`): `docs/fernziel/claude/R3_TQ_MK_KAPAZITAET_FABLE.md` (Prüfling, ganz), `docs/fernziel/AUFTRAG_FABLE_MK_KAPAZITAET.md`, dein Bericht `docs/fernziel/R3_TQ_MEHRWUERFEL_KOPPLUNG_CHATGPT.md` (MK1–MK3), nach Bedarf `docs/fernziel/claude/R3_TQ_M1_HALL_FABLE.md` (Kirschen, H2).

**Hintergrund.** Fable bestätigt MK1–MK3 und zeigt, dass die Kantenzählung keine Kapazitätsschranke `Σ Y_F = o(qE)` liefert (Lemma Y: `ΣY_F` ist unter `K = 0` exakt festgelegt). Neu beansprucht Fable als Beweis: **Lemma MK2c** (`(q−m)(q−2m) ≥ q(3m−1)`, `m ≤ 0,1771q`, `d ≥ (6+2√7−o(1))q^{q−2}` unter `K = 0`) und einen **Nebenbefund** (`K = 0` ⇒ `d < q^{q−1}`; kein Array mit `K = 0` für `q ≤ 21`).

**Ziel (eines):** Die fünf tragenden Stellen aus Fables §4 je als **bestätigt**, **lückenhaft (Stelle + Reparatur)** oder **falsch (Gegenbeispiel)** einstufen.

## Teilfragen, in dieser Reihenfolge

1. **Lemma Y.2** (schwere Fläche durch einen Typ-2-Punkt mit genau einer gemeinsamen Richtung ⇒ Kirsche) und die Identität `Y_F = (q−m)m + Σ_c e_{F+L_c} + n₀(F)`.
2. **MK2c, Schritte 4 und 5** (Zeilen- und Spaltenmarken im Außenblock disjunkt; `Σ m_G = Σ_c e_{F+L_c} + P_i`; Marken nicht in den Streifen) und die daraus folgenden Konstanten.
3. **Nebenbefund:** `Σ_{F schwer} m_F = Jd + H_F ≤ (n/2)(B+d)` und die Fallprüfung `m = 2, 3, 4` für `q ≤ 21`.
4. **§2.2 (a):** `2n₂(ℓ) ≤ q + 1 − D(ℓ)` und `Σ_ℓ D(ℓ) = Σ_F 2(q−m_F)`.
5. **Rechenkontrolle:** Die Identitäten aus Lemma Y und §2.2 an Objekten zählen, auf die sie zutreffen. Echte Arrays erfüllen `K = 0` nicht (laut Fable erst ab `q ≥ 22` möglich); prüfe deshalb, welche Teilidentitäten auch ohne `K = 0` gelten, und zähle diese an `CA(340; 4, 6, 4)` und `CA(4250; 5, 7, 5)` (ca-tools `0030f9b`). Lokale und globale Fassung trennen.

## Form

Deutsch. Je Teilfrage: Urteil, Begründung, bei Lücke die genaue Zeile und ein Reparaturvorschlag. Am Ende Tabelle: Stelle | Urteil | Belegart-Vorschlag (B / Skizze / falsch). Code und unveränderte Rohausgabe beilegen. Untergrenzen nicht aufrunden; endliche Rechnungen nicht verallgemeinern. **Abbruchregel:** Ein Durchgang; bei einem Fehler in MK2c dort stoppen und die Stelle nennen. Fables Prüfstein-Vorschläge (Bit- und Sternmodell) sind **nicht** Gegenstand.
