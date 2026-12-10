# Auftrag (Fable über die Bridge): Lemma Z — schwere Flächen bei kleinem Überschuss

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT. **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 6.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist; ein sauberes Teilergebnis ist mehr wert als ein abgebrochener Volltext.

## Rahmen

Echte Arrays `CA(B + d; q, q+2, q)` als Mengen `S ⊆ F_q^{q+2}`, `B = q^q`, `J = binom(q+2, 2)` Orientierungen von 2-Flächen, Belegung `m_F`. Bezeichnungen wie in deinen Lieferungen `claude/R3_TQ_SATZ_E_FABLE.md` und `claude/R3_TQ_MU_OQ_FABLE.md`.

**Bekannt (alle B, Fundstellen in `docs/THEOREMS.md` §4):**
- **Lemma R:** `d/q^{q−2} ≥ q²(q−1)/(q+1+Jq(η_ε+ε))`, `η_ε` = Überschussanteil auf `ε`-wertvollen Flächen (`v(F) ≥ εq(m_F−1)`). Also `Δ = ω(q^{q−2})` ⇔ **Lemma Z**: für feste `ε, C` gilt `η_ε → 0` auf Arrays mit `d ≤ Cq^{q−2}`.
- **Satz T′ / K3′:** `d(q+1+Jv̄) = (q−1)B + n₀ + qP₁`; Schichtfolgerungen nur mit `εc ≤ 1`.
- **Kopplung (ChatGPT, `R3_TQ_KOPPLUNG_CHATGPT.md`):** K1 `Σ_{F∥p} M_F = d + e_p` je Orientierung; K3: höchstens `s` schwere Orientierungen ⇒ `d ≥ (2/L + o(1))q^{q−1}` bei `s = 1`; (6): `d ≤ Kq^{q−2}` ⇒ schwere Flächen in `≥ (1/K − o(1))q²` Orientierungen. **Paritätszeuge K2** (`Σx_i = 0`): alle Flächen volle Permutationen, aber `d = (q−1)B` — eine universelle Kopplung ist falsch, ein Beweis muss den kleinen Überschuss selbst benutzen.
- **Flache Arrays:** `m_F ≤ C` überall ⇒ `d ≥ ⌈(q−1)q^q/(min(C,q)J − q² − q + 1)⌉`, also `Θ(q^{q−1})`. Beweisidee (ChatGPT, `R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md` §4): Schwellenbilanz aus deinem Satz Ü, auf beliebige Arrays übertragen.
- **Periodisch (Korang 4):** K4 `δ₄ ≥ (√2 − o(1))√q`; Starrheit: ein Haufen je Orientierung ⇒ alle Haufen durch einen Punkt; Satz Z (≤ 2 Haufen ⇒ ≤ 2 Sterne). Dort gilt `ω` also schon.
- **Was nicht reicht** (`docs/UEBERGABE_R3R4_2026-12-10.md` §1): Zählungen erster Ordnung, schnittlokale Argumente (Behrend), Komplementlemma, Delsarte-LP, Paarebene.

## Ziel (eines)

**Lemma Z beweisen** oder eine Folge echter Arrays mit `d = O(q^{q−2})` und `η_ε ≥ c > 0` konstruieren (das widerlegte `ω`).

Teilfragen, in dieser Reihenfolge:

1. **Übertragung der Schwellenbilanz auf schwere Flächen.** Die flache Schranke kommt aus einer Bilanz, in der jede Fläche höchstens `C` kostet. Lässt sich eine gewichtete Fassung angeben, in der eine schwere Fläche nur dann „billig“ ist, wenn ihre Punkte in anderen Orientierungen teuer sind? Ziel: aus `d ≤ Cq^{q−2}` und (6) einen Widerspruch oder `η_ε → 0`.
2. **Starrheit ohne Periodizität.** Gilt eine Fassung des Starrheitssatzes für beliebige Arrays: Haben schwere Flächen in `Ω(q²)` Orientierungen bei kleinem `d` eine gemeinsame Struktur (Stern um wenige Punkte, Unterwürfel, Paritätsklasse)? Wenn ja: Kostet diese Struktur `ω(q^{q−2})`?
3. **Teilziel, falls 1–2 scheitern:** Lemma Z für eine natürliche Teilklasse, z. B. (a) alle schweren Flächen sind volle Permutationsflächen, oder (b) je Orientierung liegen die schweren Flächen in höchstens `h` Haufen (fest). Oder umgekehrt eine konkrete Kandidatenstruktur für ein Gegenbeispiel, die K1, (6) und T′ erfüllt, mit der Stelle, an der sie bricht.

## Prüfwerte

`(4,6,4)`: bestes Array 328 (`d = 72 = 4,5·q^{q−2}`); `(5,7,5)`: 4250 (`d = 1125 = 9·q^{q−2}`), periodisch Korang 4. Gemessen: schwere Flächen in 15/15 bzw. 19/21 Orientierungen (bei `L = 2`). Untergrenzen: A3/M6 285 / 3372; Satz O `3,01·q^{q−2}` ab `q ≥ 48 559`.

## Form

Beweise vollständig, von Hand nachprüfbar. Am Ende eine Tabelle: Teilfrage | Ergebnis | Status | was fehlt. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: Teilfrage 3 mit dem besten Teilergebnis und der genauen Stelle, an der es hängt. Keine Wiederholung der bekannten Ergebnisse oben, nur Verweise.
