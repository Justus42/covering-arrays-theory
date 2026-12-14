# Auftrag (ChatGPT): Gegenlese K2-INSELN (Fable)

**Prüfgegenstand:** `docs/fernziel/claude/R3_TQ_K2_INSELN_FABLE.md` (Fable 5.2, 10.12.2026). Auftrag an Fable: `docs/fernziel/AUFTRAG_FABLE_K2_INSELN.md`.

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `main`): `docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md` (Bezeichnungen, W1, (★), Satz A′), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md`, `docs/THEOREMS.md` §4 (Lemma R, Satz T′/K3′).

**Ziel (eines):** Prüfen, ob **Korollar Z(a)** trägt: Lemma Z in Klasse (a) für `L² = o(q)` und `d ≥ (1/64 − o(1))·q^{q−3/2}/L`. Keine neue Forschung.

## Teilfragen, in dieser Reihenfolge

1. **Lemma W2** (Würfel lateinisch oder `max h ≤ L`), besonders Schritt 3 (verschiedene Punkte der vollen `F′_β` in `F″_α`), und die Folgerung „dicht ⇔ lateinisch für `2L < q`“. **Lemma K** (`v(F) ≤ 2q(q−1)/(κ_F+2)`).
2. **Satz I (I1):** Schritte 1–5, besonders der Abzug `K·ΣD^K` für lateinische Richtungen (Schritt 2), die Fallunterscheidung (Schritt 3) und die Konstante 1024.
3. **(I2), (I3) und Korollar Z(a):** Abelsche Summation, Einsatz von K3′, die Wahl `K = ⌈2/ε⌉` bzw. `K + 1 = ⌈√q/(32L)⌉`, Bedingung `K ≤ q/2`. Gilt `η_ε = O(L²/(ε²q))` für **alle** Arrays der Klasse?
4. **Rechentest mit Code:** W2 und (★)/(I1)-Zählungen an kleinen echten Mengen der Klasse (a) (selbst gewählt, Klassenzugehörigkeit mit `L` angeben; Hinweis: der Paritätszeuge ohne Ursprung liegt bei `q = 5` vermutlich nicht in Klasse (a) mit `L = 2`, bitte prüfen).

**Abbruchregel:** Ein Durchgang. Fehler an der Stelle benennen und, wenn kurz möglich, reparieren; sonst auf die tatsächlich bewiesene Aussage zurückführen.

**Form:** Deutsch, je Teilfrage Urteil (bestätigt / mit Präzisierung / falsch wie formuliert / widerlegt), Abnahmetabelle am Ende, allen Code und die unveränderte Rohausgabe beilegen.
