# Auftrag (ChatGPT, mit Code): Gegenlese KERN-BELEGUNG (Fable) — fünf tragende Stellen

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): `docs/fernziel/claude/R3_TQ_KERN_BELEGUNG_FABLE.md` (Prüfling, ganz), `docs/fernziel/AUFTRAG_FABLE_KERN_BELEGUNG.md` (Auftrag), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` (C2^w, Bilanz, D^rob, Doppel-Dreibein), nach Bedarf `docs/fernziel/claude/R3_TQ_TEILPERM_ROBUST_FABLE.md`.

**Hintergrund.** Nach KERN-DICHTE ist (Q) auf `q = 2^a` mit Ja beantwortet; Lemma Z im starren Bereich (R) muss also aus der Belegung kommen. Fable formuliert die Belegung (Lemma Bel), beweist Lemma W (`2m_Q ≤ q − 1 + ω_Q`), folgert leere Fälle (`q = 5, 7`) und Lemma N: in (R) gilt `d = Θ(q^{q−2}) + Θ(n₀/q³)`, also Lemma Z ⟺ `n₀ = ω(q^{q+1})`.

**Ziel (eines):** Die fünf tragenden Stellen, die Fable am Ende von §5 nennt, und Lemma N je als **bestätigt**, **lückenhaft (Stelle + Reparatur)** oder **falsch (Gegenbeispiel)** einstufen.

## Teilfragen, in dieser Reihenfolge

1. **Lemma W, Schritte 1, 2, 3 und 6** (Einschluss-Ausschluss für drei Ebenen; `u_Q` als Gitterzelle von `Z₀`; die beiden Summenidentitäten über die Bijektion Zentrumsgeraden ↔ Geraden mit `D = 2`).
2. **Korollar W1** und die leeren Fälle `q = 5, 7` (`21 > 20`, `44 > 42`), dazu „(R) unerfüllbar für `q = 4`“.
3. **Lemma N** (`d = Θ(q^{q−2}) + Θ(n₀/q³)` in (R), Äquivalenz zu `n₀ = ω(q^{q+1})`) und die Bilanzschranke aus der Tabelle, Zeile „2, Bilanz“.
4. **Lemma Δ, Schritte 3–5** (Term `r = 1` mit Geradeneinfachheit; `Σ_{r≥2}(−1)^r binom(n,r) = n − 1`).
5. **Rechenkontrolle:** Lemma W am Dreibein (`q = 4`, `m = 2`, LEMMA_Z §4) und am lokalen Doppel-Dreibein (`q = 8`) in lokaler Fassung zählen; Lemma Δ an zwei kleinen echten Arrays, wenn ohne großen Aufwand möglich (sonst begründet weglassen). Lokale Fassung ausdrücklich von der globalen trennen.

## Form

Deutsch. Je Teilfrage: Urteil, Begründung, bei Lücke die genaue Zeile und ein Reparaturvorschlag. Am Ende Tabelle: Stelle | Urteil | Belegart-Vorschlag (B / Skizze / falsch). Code und unveränderte Rohausgabe beilegen. Untergrenzen nicht aufrunden; endliche Rechnungen nicht als allgemeine Aussagen ausgeben. **Abbruchregel:** Ein Durchgang. Gelingt eine Stelle nicht in vertretbarer Zeit, „offen“ mit Grund und weiter zur nächsten. F4-A/F4-B (SAT) sind **nicht** Gegenstand.
