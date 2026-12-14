# Auftrag (ChatGPT, mit Code): Gegenlese KV (Fable) — sieben tragende Stellen

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/synthese-kv`): `docs/fernziel/claude/R3_TQ_KV_FABLE.md` (Prüfling, ganz), `docs/fernziel/AUFTRAG_FABLE_KV.md`, deine Berichte `docs/fernziel/R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md` und `docs/fernziel/R3_TQ_KV_PILOT_CHATGPT.md` (Code, Hamming-Kontrolle, Rang-4-Schranke).

**Hintergrund.** Fable bestätigt KV1, die Bilanz, KV-H ⇒ Lemma Z und KV-A; KV-H selbst bleibt offen und reduziert sich auf **KV-Q** (`Q(T) = Σ_F (m_F−1)² = o(qb)` im Fenster `s ≤ C₀b/q²`). Neu beansprucht Fable als Beweis: Lemma N (`h = Σ(N−1)_+ − q²s ≤ Q − q(q−1)s/2`), das Scheibenkorollar, Lloyd/Delsarte-Schranken, Satz Fl samt Rang-4-Korollar (unbedeckt `≤ qδ((q+1)δ−q+1)/2` — dieselbe Formel wie deine Kollisionsschranke, unabhängig hergeleitet), die Implikationen KV-P ⇒ Z und KV-2 ⇒ Z und eine Aussage zu `q = 6`.

**Ziel (eines):** Die sieben tragenden Stellen aus Fables §4 je als **bestätigt**, **lückenhaft (Stelle + Reparatur)** oder **falsch (Gegenbeispiel)** einstufen.

## Teilfragen, in dieser Reihenfolge

1. **Lemma N**, Schritte 2–4 (Ballschnitte `q` bzw. 2 bei Abstand 1 bzw. 2; Gewichte `2q` und 2; `J′ − q² = −q(q−1)/2`), mit Code an Hamming-Codes plus wenigen Zusatzpunkten (`q = 3, 4, 5`) und an den Schichten `T_a` der echten Arrays aus dem Pilot.
2. **§2.3 Punkte 2 und 3** (Distanzverteilung `μ`, Fourier-Identität `Σ |T̂(χ)|² = b·Q_U − s²`, Mehrfachzählung `binom(q+1−w, 2)`), mit Code an denselben Objekten.
3. **Rang-4-Korollar**: Abgleich mit deiner Schranke `H ≤ δ[(δ−1)q² + (δ+1)q]/2` (algebraisch identisch?), `Q(T) = q^{q−3}·Q(W)`.
4. **KV-2 ⇒ Z** (`T_{a′} ∩ P ⊆ H(T_a)`, Markov-Wahl für `q ≥ 6`) und **KV-P ⇒ Z**.
5. **`q = 6`** (Verkürzen eines `(q+1, q^{q−1}, 3)`-Codes auf Länge 4) — nur prüfen, was Fable genau behauptet und ob es stimmt.

## Form

Deutsch. Je Teilfrage: Urteil, Begründung, bei Lücke die genaue Zeile und ein Reparaturvorschlag. Am Ende Tabelle: Stelle | Urteil | Belegart-Vorschlag (B / Skizze / falsch). Code und unveränderte Rohausgabe beilegen. Untergrenzen nicht aufrunden; endliche Rechnungen nicht verallgemeinern. **Abbruchregel:** Ein Durchgang; bei einem Fehler in Lemma N dort stoppen. Kein Rang-5-Pilot (separat).
