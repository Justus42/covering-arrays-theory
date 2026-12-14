# Auftrag (ChatGPT): Gegenlese LEMMA-Z (Fable)

**Prüfgegenstand:** `docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md` (Fable 5.2, 10.12.2026). Auftrag an Fable: `docs/fernziel/AUFTRAG_FABLE_LEMMA_Z.md`.

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `main`): `docs/THEOREMS.md` §4 (Lemma R, Satz T′/K3′, flache Arrays), `docs/fernziel/R3_TQ_KOPPLUNG_CHATGPT.md` (K1–K3, (6), Paritätszeuge), `docs/fernziel/R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md` §4 (flache Bilanz), `docs/fernziel/claude/R3_TQ_SATZ_E_FABLE.md` (Bezeichnungen `v(F)`, Typ, (I)).

**Ziel (eines):** Prüfen, welche der als **Beweis** markierten Aussagen tragen. Keine neue Forschung zu Lemma Z.

## Teilfragen, in dieser Reihenfolge

1. **Würfel und Kopplung (§1.1–1.3).** Lemma W0 (beide Teile), Lemma W1 (Bonferroni-Schritt, Fall `s = 0`, Kontrollen K2 und Kreuz), Kopplungsidentität (★): Ist die Bijektion der Tripel und Quadrupel richtig, auch wenn `G` mehrere Punkte auf `ℓ_i(p)` hätte?
2. **Satz A, Satz A′, Korollar A′ (§1.4–1.5).** Jeder Schritt mit Konstanten: Zählung dichter Richtungen (`≤ D−1`), Bilanzschritt 4 (stimmt die Ungleichung `(q−1)B + (q²+q−1)d ≤ Σ min(q,m_F)(m_F−1)` mit der abgenommenen flachen Bilanz überein?), Cauchy–Schwarz in A′, die Folgerung „dicht ⇒ `ε_Q ≥ (q−1)q/2`“. Gilt die behauptete Folge für Lemma Z in dieser Klasse?
3. **Stern und Dreibein (§2.1–2.2, §3.2).** Lemma S und die Schranke für höchstens `h` Nichtsingleton-Flächen je Orientierung. Dreibein-Konstruktion: **mit Code** für alle `q = 4, …, 10` und alle `2 ≤ m ≤ q/2` prüfen (lochfrei, Flächengrößen, keine Gerade mit zwei Punkten, jede Gitterzelle von `F`, `F′`, `F″` Typ 2 im Würfel).
4. **Kandidat `𝔓_k` (§3.3).** Die drei notwendigen Bedingungen (Gleichung aus (I), `m ≤ q/2`, `k ≥ 3`) und die Konstanten `c ≥ 4`, `c ≈ 2k`.

**Abbruchregel:** Ein Durchgang. Ein Fehler wird an der Stelle benannt und, wenn kurz möglich, repariert; sonst auf die tatsächlich bewiesene Aussage zurückgeführt. Keine Suche nach `𝔓_k`-Bauten über das Dreibein hinaus.

**Form:** Deutsch, je Teilfrage Urteil (bestätigt / bestätigt mit Präzisierung / falsch wie formuliert / widerlegt), am Ende Abnahmetabelle. Allen Code und die unveränderte Rohausgabe beilegen.
