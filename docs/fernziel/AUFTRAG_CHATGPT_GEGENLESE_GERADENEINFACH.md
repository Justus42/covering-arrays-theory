# Auftrag (ChatGPT, mit Code): Gegenlese GERADENEINFACH (Fable) — fünf tragende Stellen und Rechenkontrolle an q = 5

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): `docs/fernziel/claude/R3_TQ_GERADENEINFACH_FABLE.md` (Prüfling, ganz), `docs/fernziel/AUFTRAG_FABLE_GERADENEINFACH.md` (Auftrag), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_N0_MECHANISMUS_CHATGPT.md` (C1^w, Lemma E, Satz L) und deine Messung `docs/fernziel/R3_TQ_LEMMA_E_MESSUNG_CHATGPT.md` (Code, Rohdaten). Array: ca-tools `0030f9b`, `table/arrays/CA_4250_5_7_5.txt` (nur lesen).

**Hintergrund.** Fable überträgt C1, C2, Bilanz, Lemma E und Satz L als exakte Identitäten mit Typtermen auf alle geradeneinfachen Arrays (C1\*, C2\*, B\*, E\*, L\*), beweist eine Preisformel (Satz P: `d·(2J·m̃/T̄ − q² − q + 1) = (q−1)B + n₀`, daraus `d ≥ (1 − 4/q)·T̄·q^{q−2}`) und eine Äquivalenz: Lemma Z für geradeneinfache Arrays ⟺ das Fenster `T̄ = O(1)`, `m̃ = Ω(q)`, `n₀ = O(q^{q+1})` ist leer. Lemma Z selbst bleibt offen.

**Ziel (eines):** Die fünf tragenden Stellen, die Fable in §4 nennt, je als **bestätigt**, **lückenhaft (Stelle + Reparatur)** oder **falsch (Gegenbeispiel)** einstufen.

## Teilfragen, in dieser Reihenfolge

1. **C1\*** (Umrechnung `Σ_{j≥2} n_j = λ − θ` auf belegten, `= 1 + λ + n₀ − θ` auf leeren Geraden).
2. **B\*** (`binom(t,2) − (t−1) = binom(t−1,2)`, Wert 1 bei `t = 0`; „Typ `t` ist Gitterzelle von genau `binom(t,2)` Flächen“).
3. **E\*** (Bild der Injektion = Zielpaare mit schwerer aufgespannter Fläche) und **L\*** Schritt 2 mit L\*.b (`D(κ) ≥ t − 1`).
4. **Satz P und Satz F** (`Jd·m̃ = V·T̄/2`; `q(q−1)/((q+1)(q+2)) ≥ 1 − 4/q`) und die Äquivalenz zum Fenster.
5. **Rechenkontrolle:** `Y`, `Θ_typ`, `Θ_part`, `Θ_D`, `Ψ`, `T̄`, `m̃` am `CA(4250; 5, 7, 5)` direkt zählen und mit Fable §1.4 vergleichen (Fable: `Ψ = 14125`, `Y = 68625`, `Θ = (−154375, 178875, 65375)`); B\* und Satz P dort als Gleichungen prüfen.

## Form

Deutsch. Je Teilfrage: Urteil, Begründung, bei Lücke die genaue Zeile und ein Reparaturvorschlag. Am Ende Tabelle: Stelle | Urteil | Belegart-Vorschlag (B / Skizze / falsch). Code und unveränderte Rohausgabe beilegen. Untergrenzen nicht aufrunden; Messungen nicht als allgemeine Aussagen ausgeben. **Abbruchregel:** Ein Durchgang. Gelingt eine Stelle nicht in vertretbarer Zeit, „offen“ mit Grund und weiter zur nächsten; die Rechenkontrolle wird in jedem Fall gemacht.
