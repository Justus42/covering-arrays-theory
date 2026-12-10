# Auftrag (ChatGPT, mit Code): Gegenlese TEILPERM-ROBUST (Fable) — fünf tragende Stellen

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): `docs/fernziel/claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` (Prüfling, ganz), `docs/fernziel/AUFTRAG_FABLE_TEILPERM_ROBUST.md` (Auftrag, Klasse `𝔓^rob(ε)`), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_TEILPERM_CHATGPT.md` (C1, C2, Satz D im exakten Fall), dazu nach Bedarf `docs/fernziel/claude/R3_TQ_TEILPERM_GLOBAL_FABLE.md`.

**Hintergrund.** Fable überträgt (C1), (C2), Lemma M und Satz D auf schwankende `m_F` und `k(p)` (Fall `L = 1`), bricht den starren Bereich unter `ε ≤ 1/4` durch eine Konstruktion und bewertet affine Kerne. Lemma Z bleibt offen; die Gegenlese entscheidet, was davon B wird.

**Ziel (eines):** Die fünf tragenden Stellen, die Fable am Ende von §5 nennt, je als **bestätigt**, **lückenhaft (Stelle + Reparatur)** oder **falsch (Gegenbeispiel)** einstufen.

## Teilfragen, in dieser Reihenfolge

1. **C2^w:** die Zählung `2m_P(q−1)` in der Ebene und die Injektivität der äußeren Punkte; dazu kurz die Bilanzzeile `Σ m_F(m_F−1) = (q−1)B + (q²+q−1)d + n₀` und die Folgerung `d ≥ (4−o(1))q^{q−2}` (Tabelle, Zeile „1, Bilanz“).
2. **Satz D^rob, Schritte 1–4:** Trichotomie unter (R) mit `m_F ≤ (q+1)/2`, Schluss von Gleichheit auf `D ∈ {0,2}`, `h ≤ 1`, gleiche Größe der drei Flächen im Würfel.
3. **Lemma G.5 (Fall `r = 4`) und G.6** (Injektivität der Endgeraden, Schranke `(q+1)H′ ≥ 2^{q−1}`).
4. **Satz Aff, Schritte 3 und 5** (`q` gerade, `d > q^{q−1}(q−1)/3`).
5. **Doppel-Dreibein** (`ε ≤ 1/4`): mit Code für ein kleines `q` die Konstruktion ausschreiben und prüfen: Klasse (i)–(iii) lokal im 3-Würfel, zwei schwere Flächen je Orientierung, die geprüften Geraden bleiben im eigenen Block.

## Form

Deutsch. Je Teilfrage: Urteil, Begründung, bei Lücke die genaue Zeile und ein Reparaturvorschlag. Am Ende Tabelle: Stelle | Urteil | Belegart-Vorschlag (B / Skizze / falsch). Code und unveränderte Rohausgabe beilegen. Untergrenzen nicht aufrunden; endliche Rechnungen nicht als allgemeine Aussagen ausgeben. **Abbruchregel:** Ein Durchgang. Gelingt eine Stelle nicht in vertretbarer Zeit, „offen“ mit Grund und weiter zur nächsten. F3/F4 (SAT) sind **nicht** Gegenstand.
