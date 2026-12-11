# Auftrag Fable: KV-Q für inklusionsminimale Arrays (Weg 2)

**Lesebasis (mitgeschickt):** `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §§5–8, `claude/R3_TQ_KV_FABLE.md` (Lemma N, Satz Fl), `R3_TQ_GEGENLESE_KV_CHATGPT.md` (Gegenbeispiel zu KV-Q), `R3_TQ_BRUECKE_TILING_CHATGPT.md` §1 (Minimalität), `R3_TQ_KVH_GEGENMODELL_CHATGPT.md` §2 (Schnitt-Reparatur-Familie).

**Notation:** `n = q+1`, `b = q^{q−1}`, `T ⊆ [q]^n` trifft jede 2-Fläche, `|T| = b + s`, Fenster `s ≤ C₀ b/q²`, `m_F = |T ∩ F|`, `Q = Σ_F (m_F − 1)²`, `J = binom(n,2)`. Inklusionsminimal ⇔ jeder Punkt hat eine private 2-Fläche. Bekannt: `Σ_F (m_F − 1) = Js`, `Q + Js = qP₁ + P₂`, Lemma N: `h ≤ Q − q(q−1)s/2`.

**Ziel (eins):** Entscheide, ob für inklusionsminimale `T` im Fenster `Q = o(qb)` gilt (gleichmäßig in `C₀` fest, `q → ∞`). Ein Beweis liefert KV-H und damit Lemma Z.

## Was feststeht

Ohne Minimalität ist die Aussage falsch (Hamming ∪ Teilwürfel, `Q = Θ(q²b)`). Diese Familie minimiert eindeutig zum perfekten Code. Jeder Beweis muss die privaten Flächen also wesentlich benutzen. Wegen `Js ≈ C₀ b/2` bedeutet `Q = o(qb)`: Der Flächenüberschuss sitzt im Mittel in Flächen mit `o(q)` Punkten. Die bekannte Familie hat höchstens 2 Punkte pro Fläche.

## Teilfragen

1. **Kosten einer schweren Fläche.** Sei `F` eine 2-Fläche mit `m_F = m ≥ 2`. Jeder ihrer `m` Punkte braucht eine private Fläche in einer anderen Orientierung. Zeige oder widerlege eine Kostenschranke der Form: Eine schwere Fläche erzwingt Überschuss `≳ m²/q` (oder eine andere Größe, die `Q = o(qb)` ergibt) in anderen Flächen, die nicht doppelt gezählt wird.
2. **Gegenrichtung.** Falls 1 scheitert: Konstruiere eine minimale Familie im Fenster mit `Q ≥ c·qb`. Eine solche Familie widerlegt nur Weg 2, nicht KV-H. Gib dann auch ihr `h` an. Die Konstruktion muss von Hand nachprüfbar sein (Flächenüberdeckung, private Fläche je Punkt, `s`, `Q`, `h`).

## Regeln

- Keine Linearität, keine Mindestdistanz für `T` annehmen. `q` beliebig (nicht nur Primzahlpotenzen), sofern nicht ausdrücklich eingeschränkt.
- **Abbruch:** Wenn nur `Q ≤ c·q·Js` (alte Ordnung) oder nur unter der Zusatzannahme `m_F ≤ L` herauskommt: genaue Lücke benennen, aufhören. Keine Konstantenjagd.
- Status je Aussage: Beweis / Skizze / offen. Datei: `claude/R3_TQ_KVQ_MIN_FABLE.md`.
