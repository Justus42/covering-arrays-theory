# Auftrag (Fable über die Bridge): Mehrwürfelkopplung — Gegenlese MK1–MK3 und eine Kapazitätsschranke für fremde Typ-2-Kanten

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese deiner neuen Aussagen:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist.

## Lesebasis (alle mitgeschickt)

`R3_TQ_MEHRWUERFEL_KOPPLUNG_CHATGPT.md` (Prüfling, ganz), `claude/R3_TQ_M1_HALL_FABLE.md` (deine H2, Kirschen, Zweig (W)), `R3_TQ_M2_DELSARTE_CHATGPT.md` (§0, §3: Diagnose „lokal realisierbar besteht jeden Ein-Würfel-Test“), `R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md`, `claude/R3_TQ_SATZ_E_FABLE.md` (K3′, Lemma R), `docs/THEOREMS.md` §4.

## Rahmen

Beide Moonshots sind an derselben Stelle gescheitert: Was in **einem** Würfel realisierbar ist, besteht jeden Ein-Würfel-Test; gebraucht wird ein Gesetz, das **mehrere Würfel desselben Arrays** koppelt. ChatGPT liefert dazu erstmals Kandidaten (Handherleitung, nicht gegengelesen):
- **MK1** (alle Arrays): `e_{R_A} ≥ Σ_β max_{c∈A} w_c(β)` — positionsgetreue Hüllkurve über Nachbarwürfel.
- **MK2a/b** (geradeneinfach): exklusive Schnittgeradenplätze mit expliziten Fehlertermen `U`, `b`, `θ`, `B`.
- **Unter vollständiger Isolation `K = 0`** (dein Zweig (W)): `m ≤ ((5−√17)/4)q + O(1)`, `d ≥ (5+√17−o(1))q^{q−2}`; bei einheitlicher Größe `m ≤ (q+2)/6`, `d ≥ (12−o(1))q^{q−2}`.
- **MK3:** Unter `K = 0` erzwingt jede schwere Fläche `Y_F ≥ (q−m)m + q(m−1)` **fremde Typ-2-Punkte**, je einer gerichteten Kante `F → H` zu einer orthogonalen schweren Fläche im selben 4-Würfel; 4-Würfel mit `h_R = 1` tragen keine solche Kante.

Alles bisher nur Konstanten. Der von ChatGPT benannte Hebel: eine **Kapazitätsschranke** `Σ_{F wertvoll} Y_F = o(qE)` über gemeinsame 5-Würfel oder eine globale Trägerstruktur — gegen die erzwungene Untergrenze `Σ Y_F = Ω(qE)`.

## Ziel (eines)

**MK1–MK3 prüfen, und dann im Isolationszweig (W) entscheiden, ob die Kanten `F → H` eine Kapazitätsschranke haben, die mit MK3 kollidiert** — oder die genaue Stelle, an der jede solche Schranke wieder nur eine Konstante gibt.

Teilfragen, in dieser Reihenfolge:

1. **Gegenlese.** MK1 (und die Ausnahmenzählung §1.1), MK2a/b mit den Konstanten in §3, MK3 samt Ausschluss `h_R = 1` und der Kantenschranke „höchstens eine gerichtete Kante je gegenüberliegendem Paar“. Je bestätigt / lückenhaft (Stelle + Reparatur) / falsch.
2. **Kapazität.** Zähle die Kanten `F → H` über 5-Würfel (oder über Paare `(F, H)` mit gemeinsamem 4-Würfel und ihre Lage zu den Gittern dritter Flächen). Gibt es eine obere Schranke, die bei `m ≥ εq` mit `Σ Y_F ≥ Ω(qE)` kollidiert? Ziel: Widerspruch im Zweig (W), also `ω(q^{q−2})` dort; dann Rückweg von `K = 0` zu `K = o(qE)` (H2).
3. **Nur falls 2 scheitert:** die genaue Stelle und ein kleiner Prüfstein (endliche Fassung, `q ≤ 6`), den ChatGPT rechnen kann.

## Abbruchregel (hart)

In Teilfrage 1 bei einem Fehler in MK2/MK3 dort stoppen. In Teilfrage 2 sofort stoppen, wenn die Schranke nur eine andere Konstante vor `q^{q−2}` gibt, oder wenn sie Annahmen braucht, die im Zweig (W) nicht folgen (gleiche Größen, `D ≤ 2` punktweise, Körperstruktur). Ein lokales Argument nicht als global ausgeben.

## Form

Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. Untergrenzen nicht aufrunden; endliche Prüfungen nicht verallgemeinern.
