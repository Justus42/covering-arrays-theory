# Auftrag (Fable über die Bridge): Kritische Verkürzung — Gegenlese KV1/KV-A und Angriff auf die Loch-Stabilität KV-H

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese deiner neuen Aussagen:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist.

## Lesebasis (alle mitgeschickt)

`R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md` (Prüfling, ganz), `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` (Stand und Diagnose), `claude/R3_TQ_MK_KAPAZITAET_FABLE.md` (§0, §4), `claude/R3_TQ_SATZ_E_FABLE.md` (K3′), `docs/THEOREMS.md` §4.

## Rahmen

Drei Wege (Hall, Delsarte/Gram, Mehrwürfel-Kanten) endeten in exakten Identitäten „Bedarf = Kapazität“; Zählungen erster Ordnung liefern nur Konstanten (Synthese §2). ChatGPT wechselt die Art der Aussage: Lemma Z als **Stabilität** in kritischer Dimension `k = q+1`.
- **KV1:** Schichten `T_a ⊆ [q]^k` (lochfrei bezüglich 2-Flächen, `|T_a| = b + s_a`, `b = q^{q−1}`); gemeinsamer privater Kern `P`, `|P| ≥ B − (2q+1)d`; daraus `h_a = |[q]^k ∖ N₁(T_a)| ≥ (q−1)b − (2q+1)d − s_a` und Schnittmengen über Farbmengen.
- **KV-H (offen):** Für festes `C₀` haben alle lochfreien `T ⊆ [q]^k` mit `s ≤ C₀ b/q²` nur `o(qb)` Löcher. KV-H ⇒ Lemma Z.
- **KV-A:** `sup_C |C ∩ T_a| = O(b/q)` gegen alle 1-perfekten Codes `C` für eine geeignete Farbe; offenes Ziel: fast minimale `T` teilen `ω(b/q)` mit einem 1-perfekten Code.
- Exakte Bilanz für kurze Arrays: `h(T) = V_T + q(s − P₁^T)`; daraus nur `h ≤ Θ(q³ s)`.

## Ziel (eines)

**KV1 und KV-A als Beweis bestätigen oder widerlegen, und dann KV-H (oder eine schwächere, für Lemma Z noch ausreichende Variante über viele Farben gleichzeitig) beweisen** — oder ein kurzes Array mit `s = O(b/q²)` und `h = Ω(qb)` angeben, oder die genaue Stelle.

Teilfragen, in dieser Reihenfolge:

1. **Gegenlese** KV1 (Kern `P`, Zählung, Lochschnittmengen, Wahl der Farbe mit `s_a ≤ d/q`), die Bilanz `h(T) = V_T + q(s − P₁^T)`, die Folgerung KV-H ⇒ Lemma Z, und die notwendige Bedingung in KV-A (`|P| ≤ I + k(b − I)`, Markov-Wahl der Farbe).
2. **Stabilität.** Struktur fast minimaler kurzer Arrays: Was erzwingt `s ≤ C₀ b/q²` lokal (fast alle 2-Flächen Singletons, Minimaldistanz fast überall 3)? Lässt sich daraus eine Lochschranke `h ≤ M(q)·q² s` mit `M(q) = o(q)` gewinnen, etwa über die Verteilung der Nicht-Singleton-Flächen, über Distanz-2-Paare, über Schranken für fast perfekte Codes (Lloyd-, Delsarte- oder Tiling-Stabilität), oder über die gemeinsamen Löcher **mehrerer** Farben aus KV1, falls KV-H für ein einzelnes `T` zu stark ist?
3. **Nur falls 2 scheitert:** ein Gegenmodell (kurzes Array mit `s = O(b/q²)`, `h = Ω(qb)`) oder die genaue Stelle; prüfbar durch ChatGPT (dort läuft parallel ein periodischer Pilot über Rang-4-Quotienten, `AUFTRAG_CHATGPT_KV_PILOT.md`).

## Abbruchregel (hart)

In Teilfrage 1 bei einem Fehler in KV1 dort stoppen. In Teilfrage 2 sofort stoppen, wenn die Schranke nur `h ≤ c·q³ s` (andere Konstante) gibt oder Isolation, gleiche Flächengrößen bzw. Körperstruktur ohne Begründung voraussetzt. Literatur nur nennen, wenn du sie sicher kennst; sonst „zu prüfen“. Ein lokales Argument nicht als global ausgeben.

## Form

Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. Untergrenzen nicht aufrunden; endliche Prüfungen nicht verallgemeinern.
