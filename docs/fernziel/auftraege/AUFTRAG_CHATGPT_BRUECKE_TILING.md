# Auftrag (ChatGPT, mit Websuche und Code): BRÜCKE-TILING — Tiling-Stabilität von `N = b` auf `N = b + s` für inklusionsminimale kurze Arrays

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/synthese-kv`): `docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` (§3 und **§5**), deine Berichte `docs/fernziel/R3_TQ_LITERATUR_KVQ_CHATGPT.md` und `docs/fernziel/R3_TQ_GEGENLESE_KV_CHATGPT.md` (§1 Lemma N, §6 Gegenbeispiel), `docs/fernziel/claude/R3_TQ_KV_FABLE.md` §2. **Volltext** von Grishin–Zabokritskiy, [arXiv:2608.25716](https://arxiv.org/abs/2608.25716) (Thm. 4.1/4.2, Lemma 2.1, Lemma 3.6, §7.3).

**Hintergrund.** Lemma Z folgt aus KV-H; im Fenster `s ≤ C₀b/q²` ist KV-H gleichwertig zu `E(T) = Σ_x (N(x)−1)_+ = o(qb)` mit Ballvielfachheit `N(x) = |T ∩ B₁(x)|` in `[q]^{q+1}`. KV-Q (Flächenmoment) ist widerlegt. Claude reduziert KV-H auf **inklusionsminimale** lochfreie `T` (Monotonie der Löcher; Synthese §5, Gegenlese offen). Grishin–Zabokritskiy kontrollieren `Φ₁ = Σ_x (N(x)−1)²` bei `N = b` über den Diskrepanzüberschuss; die Erweiterung auf andere Kardinalitäten nennen sie offen.

**Ziel (eines):** Für inklusionsminimale lochfreie `T ⊆ [q]^{q+1}` mit `|T| = b + s`, `s ≤ C₀b/q²`, entweder `h(T) = o(qb)` (bzw. `E(T) = o(qb)`) beweisen — über eine Störungsfassung von Thm. 4.1/4.2 oder einen anderen Weg —, oder die genaue Stelle angeben, an der der Brückenschritt scheitert.

## Teilfragen, in dieser Reihenfolge

1. **Prüfe die Reduktion** (Monotonie `h(T′) ≥ h(T)` für `T′ ⊆ T`; Existenz eines inklusionsminimalen `T′` mit `s′ ≤ s`) und was Inklusionsminimalität strukturell gibt (jeder Punkt allein in einer 2-Fläche; Folgen für Ballvielfachheiten, Abstand-1- und Abstand-2-Paare).
2. **Brückenschritt:** Lässt sich der Diskrepanzüberschuss `D^{L₂}(T) − δ` für `|T| = b + s` mit vollständiger 2-Flächenüberdeckung (und Minimalität) nach oben beschränken, sodass Thm. 4.1 bzw. eine Störungsfassung `Φ₁(T) = o(q·b)` oder direkt `h = o(qb)` liefert? Bezugsprofil für `N ≠ b` explizit wählen (Paper §7.3). Jede Übernahme aus dem Paper mit Satz-/Gleichungsnummer belegen.
3. **Kontrolle mit Code:** Hamming-Codes `q = 3, 4, 5` plus wenige Zusatzpunkte (minimiert) und die Schichten `T_a` der echten Arrays (aus dem Pilot) — Diskrepanz, `Φ₁`, `E`, `h`, und ob Minimalität die Größen verändert. Gegenbeispiel aus Gegenlese KV §6 als Negativkontrolle: es darf nach Minimierung keine große `Φ₁` mehr zeigen.

**Abbruchregel:** Ein Durchgang. Wenn der Brückenschritt nur eine Schranke der Form `h ≤ c·q³s` ergibt oder Linearität/Mindestdistanz voraussetzt, dort stoppen und die Stelle nennen. Keine neue Konstantenjagd in `q+2` Spalten. **Form:** Deutsch; Status je Aussage (Beweis / Skizze / Vermutung / widerlegt); nur nachprüfbare Zitate mit Link; endliche Rechnungen nicht verallgemeinern; Code und unveränderte Rohausgabe beilegen.
