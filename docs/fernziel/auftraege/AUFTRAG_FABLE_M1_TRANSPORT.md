# Auftrag (Fable über die Bridge): Moonshot M1 — Gegenlese Hall-Transport und simultane Projektionsschranke

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese deiner neuen Aussagen:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist.

(Ersetzt die frühere, nicht abgeschickte Fassung „Stufe 1: Transportgesetz formulieren“: ChatGPT hat inzwischen ein Transportgesetz geliefert.)

## Lesebasis (alle mitgeschickt)

`R3_TQ_HALL_TRANSPORT_CHATGPT.md` (Prüfling, ganz), `R3_TQ_BESTANDSAUFNAHME_CHATGPT.md` (§2–§3), `R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md`, `claude/R3_TQ_SATZ_E_FABLE.md` (K3′, Satz T′, Lemma R), `claude/R3_TQ_LEMMA_Z_FABLE.md` (Dreibein §2.2), `docs/THEOREMS.md` §4.

## Rahmen

Die Bestandsaufnahme verlangt statt weiterer Klassen-Bilanzen ein globales Gesetz, das kontrolliert, wo Fremdinzidenzen landen. ChatGPT schlägt vor (Handherleitung, **nicht gegengelesen**):
- **H0** (lokal, Kantenüberdeckung im 3-Würfel): `0 ≤ h(Q; I, K) ≤ e_Q`.
- **H1** (global, alle Arrays): `V ≤ H + 5E` mit `H = Σ_Q Σ_{I,K} h`, `E = Jd`. Folge im billigen Fenster `d ≤ CB/q²`: `H ≥ (1 − o(1))qB`, also `H/(qE) ≥ 2/C − o(1)`, bei trivialem Deckel `H ≤ qE`.
- **Grenzen:** Das Dreibein sättigt den lokalen Deckel (`Σh = 3e_Q − 1`); eine **Lift-Konstruktion** zeigt, dass eine einzelne linienüberdeckende Projektion `A_i` mit `|A_i| = B + 2B/q²` Hall-Defekt `≈ (1/3)·binom(q+1, 2)·δ` tragen kann. Offen ist die **simultane** Realisierbarkeit aller `n` Projektionen eines gemeinsamen billigen `S` (Farbbedingung §5).

Meine Vorprüfung (Claude): H1 Schritte 2–4 plausibel (Markenmasse `2V`; behaltene ≤ `2E + 2H`; gelöschte ≤ `8E` über `m_G ≤ 2e_G`); `|A| = (q² + 2)q^{k−3}` stimmt.

## Ziel (eines)

**H0/H1 und die Lift-Konstruktion als Beweis bestätigen oder widerlegen, und dann eine simultane Schranke `H = o(qE)` im billigen Fenster beweisen** — oder die genaue Stelle, an der jede solche Schranke bricht.

Teilfragen, in dieser Reihenfolge:

1. **Gegenlese.** H0 (Kantenüberdeckungs-Identität mit Parallelkanten), H1 Schritte 1–5 (besonders (b), (c) und die Gruppierung `(G, p, i)` in Schritt 4), Dreibein-Kontrolle §4.1, Lift §4.3 (Linienüberdeckung, `H(A)`-Formel). Je bestätigt / lückenhaft (Stelle + Reparatur) / falsch.
2. **Simultan.** `H` ist die Summe der Hall-Defekte aller `n` Projektionen `A_i = π_{−i}(S)`. Welche Kopplung zwischen den `A_i` erzwingt, dass nicht alle zugleich Defekte auf der Skala `binom(q+1, 2)·δ_i` tragen? Nutze die Farbformulierung (§5), Satz T′ und die Bilanz K3′. Ziel: `H = o(qB)` bei `d ≤ CB/q²`, damit Widerspruch zu H1 und Lemma Z.
3. **Nur falls 2 scheitert:** die genaue Obstruktion und eine kleine endliche Fassung (die ChatGPT parallel bei `q = 3, 4` rechnet, siehe `AUFTRAG_CHATGPT_HALL_TEST.md`) als Prüfstein benennen.

## Abbruchregel (hart)

Wenn Teilfrage 1 einen Fehler in H1 findet: dort stoppen, Stelle und ggf. Reparatur liefern. In Teilfrage 2 sofort stoppen, wenn die Schranke nur `Θ(qE)` mit anderer Konstante gibt oder punktweise `D ≤ 2`, gleich große Partner, Typ `≤ 2` oder Geradeneinfachheit zurückfordert. Ein lokales Argument nicht als global ausgeben.

## Form

Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. Untergrenzen nicht aufrunden; endliche Prüfungen nicht verallgemeinern.
