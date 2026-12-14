# Auftrag (Fable über die Bridge): Teilpermutationen robust — Fall `L = 1` mit schwankendem `m_F` und `k(p)`

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist; ein sauberes Teilergebnis ist mehr wert als ein abgebrochener Volltext.

## Lesebasis (alle mitgeschickt)

Deine Lieferung `claude/R3_TQ_TEILPERM_GLOBAL_FABLE.md` (ganz) und ihre Gegenlese `R3_TQ_GEGENLESE_TEILPERM_CHATGPT.md` (§1–§4, §6; Anhang nur bei Bedarf); `claude/R3_TQ_LEMMA_Z_FABLE.md` (§0, §2.2–§2.3, §3.3); `claude/R3_TQ_FAST_VOLL_FABLE.md` (§1.5, freier Block); `claude/R3_TQ_K2_INSELN_FABLE.md` (Satz I); `docs/THEOREMS.md` §4; `docs/UEBERGABE_R3R4_2026-12-11.md`.

## Rahmen

Gegenlese TEILPERM: **B** sind (C1) für belegte und leere Geraden, (C2) mit `m ≤ (q+1)/2`, Ausschluss `k = 2`, Würfelmoment, Satz D.2–D.4, Teilbarkeit, Primzahlen `q ≥ 2k²`; rechnergestützt kein exaktes `𝔓₃` für `q ≤ 100 000`. Dein Schluss in §3 (Zeile 170) von endlicher Suche auf alle `q` ist unzulässig. Alles Ausgeschlossene hängt an exakter Gleichmäßigkeit (`m_F = m`, `k(p) = k`). Für Lemma Z zählt die robuste Fassung. Du selbst nennst in §2 als richtigen Prüfstein den Fall `L = 1` mit schwankendem `m_F` und `k(p)`.

**Klasse `𝔓^rob(ε)`:** (i) jede Fläche hat einen Punkt oder ist schwer (`L = 1`); (ii) schwere Flächen sind Teilpermutationen mit `εq ≤ m_F ≤ (q+1)/2`; (iii) jede leere Zelle einer schweren Fläche hat Typ `≤ 2`; `k(p)` beliebig. Aus (i) folgt Geradeneinfachheit, aus (iii) wie in §0 „jeder leere Punkt hat Typ `≤ 2`“. Prüfe beides kurz.

## Ziel (eines)

**Lemma Z in `𝔓^rob(ε)`** (für festes `ε`: `d = ω(q^{q−2})`, gleichwertig: solche Arrays mit `d ≤ Cq^{q−2}` gibt es für große `q` nicht), **oder** eine Konstruktion mit `d = O(q^{q−2})`, **oder** die genaue Stelle, an der es bricht.

Teilfragen, in dieser Reihenfolge:

1. **Was überlebt.** (C1) in gewichteter Form (`Σ_{F ⊃ ℓ schwer}(m_F − 1) ≤ q − 1` für belegte und leere `ℓ`), (C2), Würfelmoment, Lemma M und Satz D: Welche gelten wörtlich, welche mit Fehlerterm, welche brechen? Insbesondere: Erzwingt die Bilanz (T′) im Mittel `Σ_{F ∋ p}(m_F − 1) > q − 1`, und gilt Satz D für Punkte, deren gewichteter Grad nur knapp darüber liegt (Analogon zu `k = 3`)?
2. **Lemma Z oder Bruchstelle.** Wenn ein starrer Kern bleibt (Zentrumspermutationen, Dreiecke auf einem positiven Anteil der Punkte): Kostet er `ω(q^{q−2})`? Satz-I-Technik nutzen. Ersatz für Satz P, der nicht robust ist: gibt es eine Zählung, die ohne Teilbarkeit auskommt?
3. **Nur wenn Budget bleibt:** Bedingung (iii) auf mittleren Typ `T` lockern (dein Lemma C, §2): bis zu welchem `T` tragen die Ergebnisse aus 1–2?

## Form

Beweise von Hand nachprüfbar, Konstanten nicht optimieren. Lesebasis vollständig angeben, Untergrenzen nicht aufrunden, endliche Rechnungen nicht als allgemeine Aussagen ausgeben. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: bestes Teilergebnis und genaue Stelle; Teilfrage 3 nur, wenn Budget bleibt.
