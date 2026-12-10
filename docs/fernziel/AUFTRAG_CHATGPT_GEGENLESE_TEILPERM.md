# Auftrag (ChatGPT, mit Code): Gegenlese TEILPERM-GLOBAL (Fable) — vier tragende Stellen und F1

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): `docs/fernziel/claude/R3_TQ_TEILPERM_GLOBAL_FABLE.md` (Prüfling, ganz), `docs/fernziel/AUFTRAG_FABLE_TEILPERM_GLOBAL.md` (Auftrag), `docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md` §0 und §3.3 (Definition `𝔓_k`, Bilanz), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md` §4 (Lücke §4.2, Fall `k = 2` §4.3), dein Bericht `docs/fernziel/R3_TQ_VIERWUERFEL_CHATGPT.md` §2.5 (Gradlemma) und die Zeugen dort.

**Hintergrund.** Ein `𝔓_k` mit festem `k ≥ 3` für unendlich viele `q` würde `Δ = ω(q^{q−2})` widerlegen (Auftrag, Rahmen). Fable schließt `𝔓_k` nicht allgemein aus, beansprucht aber mehrere Teilsätze als **Beweis**. Die Gegenlese entscheidet, welche davon Belegart B bekommen können.

**Ziel (eines):** Jede der vier tragenden Stellen und die Rechnung F1 als **bestätigt**, **lückenhaft (Stelle + Reparatur)** oder **falsch (Gegenbeispiel)** einstufen.

## Teilfragen, in dieser Reihenfolge

1. **(C1) für leere Geraden** (Kapazitätslemma, §1.2): Verbraucht jede der `q+1` Flächen durch eine leere Gerade `ℓ` mindestens eine belegte Gerade, und folgt `(m−1)|D(ℓ)| ≤ q−1`, also `K ≤ k−1`?
2. **(C2), Schritt 3** (Flächenfassung, §1.2): Ist die zweite Gerade in der Ebene leer, weil `S ∩ Ebene = F`? Folgt `m ≤ (q+1)/2` ohne Zusatzannahme, und ist damit deine Lücke §4.2 geschlossen? Folgt der Ausschluss `k = 2`?
3. **Satz D.2 und D.3** (Struktursatz `k = 3`, §1.4): die Abzählung „`q` Richtungen gegen `q` Geraden mit `|D| ≤ 2`“ und der Schluss vom Weg auf das Dreieck über die Fläche `{i,c}`.
4. **Teilbarkeit und F1** (§1.1, §3): Die Bilanz `H₁·(Jm − k(m−1)) = k·q^q` mit `H₁ = d/(m−1)` aus `k(m−1)(B+d) = Jmd` herleiten. Dann **F1 rechnen** wie in §3 angegeben (`3 ≤ k ≤ 8`, `q ≤ 10⁵`; Bedingungen dort, die Bedingungen selbst vorher auf Herleitbarkeit prüfen). Prüfen: (a) kein `𝔓_k` für Primzahlen `q ≥ 2k²`; (b) `𝔓₃` unmöglich für `q ≤ 25`; (c) welche `(q, m)` für `k = 3` bleiben, als Liste oder Anzahl je Größenordnung.

Als Rechentest, wenn er nichts kostet: (C1), (C2) und das Würfelmoment `Σ h_Q² ≤ (K−1)Σ h_Q` in der lokalen Fassung an den VIERWÜRFEL-Zeugen zählen (Fable §4).

## Form

Deutsch. Je Teilfrage: Urteil, Begründung, bei Lücke die genaue Zeile und ein Reparaturvorschlag. Am Ende Tabelle: Stelle | Urteil | Belegart-Vorschlag (B / Skizze / falsch). Code und unveränderte Rohausgabe beilegen. Untergrenzen nicht aufrunden. **Abbruchregel:** Ein Durchgang. Gelingt eine Stelle nicht in vertretbarer Zeit, „offen“ mit Grund und weiter zur nächsten; F1 wird in jedem Fall gerechnet. F2 (SAT `q = 7`) ist **nicht** Gegenstand.
