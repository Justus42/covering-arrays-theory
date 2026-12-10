# Auftrag (Fable über die Bridge): Lemma Z für Teilpermutationen — globale Zählung statt lokaler Hürde

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist; ein sauberes Teilergebnis ist mehr wert als ein abgebrochener Volltext.

## Lesebasis (alle mitgeschickt)

`docs/UEBERGABE_R3R4_2026-12-11.md` (Stand), `docs/THEOREMS.md` §4, deine Lieferungen `claude/R3_TQ_LEMMA_Z_FABLE.md` (§0, §2.2 Dreibein, §3.3 `𝔓_k`), `claude/R3_TQ_K2_INSELN_FABLE.md` (W2, Lemma K, Satz I), `claude/R3_TQ_FAST_VOLL_FABLE.md` (Satz I′, Bruchstelle `δL ≥ 1`), die Gegenlese `R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md` §3–§4, die Abnahmen `R3_TQ_K2_INSELN_ABNAHME_CLAUDE.md` und `R3_TQ_DUAL_FASTVOLL_ABNAHME_CLAUDE.md`, und `R3_TQ_VIERWUERFEL_CHATGPT.md` (nur §2.1, §2.5, §3 nötig; der Rest ist Rohdaten).

## Rahmen

Bezeichnungen wie in deinen Lieferungen: `S ⊆ F_q^{q+2}`, `|S| = B + d`, `B = q^q`, `J = binom(q+2,2)`. **B:** Lemma Z in Klasse (a) und (a′), flache Arrays, Korang 4. **Offen** ist u. a. der Fall, dass schwere Flächen Teilpermutationen mit `m ≤ q/2` sind.

Warum das der Kern ist (von mir nachgerechnet): In `𝔓_k` hat jede Orientierung `d/(m−1)` schwere Flächen, also `k(m−1)(B+d) = Jmd`, und mit deiner Bilanz `d(Jm − q² − q + 1) = (q−1)B + n₀`. Für `m ≈ εq` heißt das `d ≈ (2/ε)·q^{q−2}`, und die schweren Flächen sind `ε`-wertvoll (`v(F)/(m−1) = m`). **Ein `𝔓_k` mit festem `k ≥ 3` für unendlich viele `q` widerlegt also `Δ = ω(q^{q−2})`.** Das Gradlemma (VIERWÜRFEL §2.5, gilt global unter Typ 2) liefert nur `k(m−1) ≤ (q+2)(q−1)/2`. Das ist eine **obere** Schranke für `d` (`d ≲ B/m`) und bei `k(m−1) ≈ q` nicht bindend. Lokal in `[q]⁴` gibt es keine Hürde (VIERWÜRFEL §3). Ein Beweis muss also global zählen.

## Ziel (eines)

**Für festes `k ≥ 3` und große `q`: `𝔓_k` ausschließen**, oder die genaue Stelle angeben, an der jede globale Zählung offen bleibt. Gelingt der Ausschluss, dann Lemma Z für die Klasse „schwere Flächen sind Teilpermutationen mit `εq ≤ m_F ≤ q/2`, leichte haben `m_F ≤ L`, `L² = o(q)`“.

Teilfragen, in dieser Reihenfolge:

1. **Globale Zählung in `𝔓_k`.** Doppelt zählen über Tripel `(F, c, c′)` bzw. Paare schwerer Flächen durch einen Punkt: Typ 2 jeder leeren Zelle global, die Diagonallagen über den `m² − m` Zellen von `F` für jedes Paar `{c, c′}`, die gemeinsamen Zeilen `A^c` und Spalten `B^c` der Dreibeine. Ergibt sich ein Widerspruch für `k` fest und `q → ∞`, oder eine bindende Schranke `k(m−1) ≥ f(q)` mit `f(q)/q → ∞`?
2. **Robuste Fassung.** Gilt das Ergebnis aus 1 ohne exakte Gleichheit von `m` und `k(p)`, mit leichten Flächen `≤ L`? Satz-I-Technik nutzen; Fehlerterme benennen.
3. **Nur falls 1 scheitert:** Kandidatenbau für `𝔓_k` (z. B. algebraisch über Untergruppen oder Nebenklassen, `m = q/k`), mit der Stelle, an der er bricht, **oder** eine endliche, rechenbare Frage (kleines `q`, festes `k`), die ChatGPT oder Claude Code exakt entscheiden kann.

**Prüfwerte:** VIERWÜRFEL: `(q, m) = (6, 3)` lokal `40 ≤ N ≤ 62`, Grad `≤ 4`; `m = 2` bei `q = 4, 5, 6` maximal dicht; Dreibein bei `q = 4`, `m = 2` (LEMMA_Z §4).

## Form

Beweise von Hand nachprüfbar, Konstanten nicht optimieren. Lesebasis vollständig angeben, Untergrenzen nicht aufrunden. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 ohne Beweis: bestes Teilergebnis und genaue Stelle; Teilfrage 2 nur bei Erfolg in 1, Teilfrage 3 nur, wenn Budget bleibt.
