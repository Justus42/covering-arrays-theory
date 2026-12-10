# Auftrag (ChatGPT, mit Code): Gegenlese N0-MECHANISMUS (Fable) — Satz L zuerst

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): `docs/fernziel/claude/R3_TQ_N0_MECHANISMUS_FABLE.md` (Prüfling, ganz), `docs/fernziel/AUFTRAG_FABLE_N0_MECHANISMUS.md` (Auftrag), deine Gegenlesen `docs/fernziel/R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` (C1^w, C2^w, D^rob) und `docs/fernziel/R3_TQ_GEGENLESE_KERN_BELEGUNG_CHATGPT.md` (Lemma W), dein Bericht `docs/fernziel/R3_TQ_F4A_CHATGPT.md` (Zeugen `q = 3`).

**Hintergrund.** Fable beansprucht als Beweis: **Satz L** — unter (R) gilt `Σ_F (3m_F − q)(q − 2m_F + 1) ≤ 0`, also `m_F = (q+1)/2` für jede schwere Fläche, und mit Lemma W ist **(R) für jedes `q ≥ 4` leer**. Damit wäre der starre Bereich vollständig erledigt (Lemma Z dort leer erfüllt). Das ist stark und muss vorrangig geprüft werden. Meine Vorprüfung (Claude): Schritte 4 und 5 stimmen (`3m_F − q ≥ 3` aus (R) ganzzahlig; `(q+1)/2 ≤ q(q−1)/(2q−3)` ⇔ `q ≤ 3`). Getragen wird alles von Lemma E und Satz L, Schritte 2–3.

**Ziel (eines):** Satz L samt Lemma E als **bestätigt**, **lückenhaft (Stelle + Reparatur)** oder **falsch (Gegenbeispiel)** einstufen.

## Teilfragen, in dieser Reihenfolge

1. **C1^w in Spielraumform** (Fable §7, Stelle 1): `n₁(κ) = q − 1 − λ(κ)` auf belegten, `n₁ + 2n₀ = q − 1 − λ` auf leeren Geraden.
2. **Lemma E, Schritte 2 und 3:** Ist die zweite Gerade von `F` durch einen Typ-1-Punkt leer mit `D ≥ 1`? Ist `(x, F) ↦ (x, ℓ)` injektiv? Gilt Lemma E in der ganzen robusten Klasse, wie behauptet?
3. **Satz L, Schritte 2–5:** Zählung `2m_F` belegte und `2(q − m_F)` leere Geraden je schwerer Fläche, jede in genau zwei gleich großen schweren Flächen (D^rob); Herleitung der Summe; Schluss auf Leere für `q ≥ 4`.
4. **Rechenkontrolle:** Lemma E und die Summe aus Satz L an den beiden F4-A-Zeugen (`q = 3`, erwartet Gleichheit bzw. Summe `0`) direkt zählen. Wenn ohne großen Aufwand möglich, zusätzlich ein Test, der Satz L ernsthaft gefährden könnte (z. B. Lemma E an einem lokalen Objekt mit `m > (q+1)/2` oder an einem echten Array außerhalb von (R)); lokale und globale Fassung trennen.

## Form

Deutsch. Je Teilfrage: Urteil, Begründung, bei Lücke die genaue Zeile und ein Reparaturvorschlag. Am Ende Tabelle: Stelle | Urteil | Belegart-Vorschlag (B / Skizze / falsch). Code und unveränderte Rohausgabe beilegen. Untergrenzen nicht aufrunden; endliche Rechnungen nicht als allgemeine Aussagen ausgeben. **Abbruchregel:** Ein Durchgang. Findest du einen Fehler in Satz L, genau dort stoppen, Stelle und Gegenbeispiel (falls vorhanden) liefern. Vorschlag F5 (`q = 4`) ist **nicht** Gegenstand.
