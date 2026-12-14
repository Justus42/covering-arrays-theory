# Auftrag NEUHEIT-VOLLTEXT: Literaturabgleich im Volltext für das Paket R3/R4 (`docs/fernziel/AUFTRAG_NEUHEIT_VOLLTEXT.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: ChatGPT (mit Websuche), ein Durchgang. Ergebnis: `NEUHEIT_VOLLTEXT_CHATGPT.md`.
- Anlass: Zwei Deep-Research-Läufe (Gemini 04./05.12.) fanden nichts, lasen aber mehrere Quellen nur als Abstract. Eine externe Einschätzung (Gemini, 06.12.) nennt zusätzlich die projektiven CA-Bauten über `PG(1, s)`. Vor jedem Manuskript muss klar sein, ob unsere Sätze dort ganz oder als Spezialfall stehen.

## Zu prüfende Aussagen (Status B; eine Lean-Fassung von (R) ist A)

- **(R) Rang-Konstruktion.** `s` Primzahlpotenz, `q = s+1`, Symbole = Punkte von `PG(1, s)` mit Vertretern `u_a ∈ F_s²`, `n = t+r`, `D = t+2r−1`, lineare `T_i: F_s² → F_s^D`. `A = {a ∈ [q]^n : rang(T_1 u_{a_1}, …, T_n u_{a_n}) < n}` trifft jede `t`-Fläche; bei geeigneter Wahl `CAN(t, t+r, q) ≤ ⌊q^{t+r}(1 − ∏_{h=r}^{t+2r−1}(1 − s^{−h}))⌋`, also `Δ ≤ (r+1+o(1)) q^{t−1}`. Folgerungen: `t = q−1`, `k = q+2`, `q = 2^h+1`: `Δ ≤ (4+o(1)) q^{q−2}`; mit unserer Untergrenze `Δ(t, t+r, q) = Θ(q^{t−1})` für festes `r`, `t ≥ 2q−2`.
- **(S) Summenfasern.** `CAN(t, t+2, q) ≤ ⌊q^{t+2}/(2q−1)⌋` (Koordinatensumme mod `2q−1`) und `CAN(t, t+2, q) ≤ ⌊q^{t+2}/⌊(q+1)²/4⌋⌋` (Achsenmenge); also `γ(q) < 3` für `Δ/q^t`.

## Quellen, im Volltext

1. Bai 2026 (Zenodo, frei).
2. Ellis–Ivan–Leader 2024 (arXiv) und seine Nachfolger mit nichtbinärem Alphabet oder `PG(1, ·)`.
3. Chateauneuf–Colbourn–Kreher 1999 (`PSL(2, q)`-Bauten auf der projektiven Geraden).
4. Raaphorst–Moura–Stevens 2014 (LFSR- bzw. projektive Bauten, Stärke 3).
5. Tang–Chen 1984 (IBM J. Res. Dev. 28, 212–219), für (S).
6. Sarkar–Colbourn 2017 und CKRS 2010 Lemma 3.3, nur zur Abgrenzung.
7. Selbst gefundene Arbeiten zu Covering Arrays aus Rangbedingungen, Unterraum- oder Rangmetrik-Codes über `F_s` mit `q = s+1` Symbolen.

## Je Quelle liefern

Zugang (Volltext / nur Abstract / nicht erreichbar); falls einschlägig: Satz- und Seitenzahl, Aussage mit eigenen Worten, Verhältnis zu (R) bzw. (S): **enthält / Spezialfall / verwandt, aber verschieden / unabhängig**, mit einem Satz Begründung (welcher Parameter oder welcher Mechanismus unterscheidet sich). Nicht erreichbare Quellen offen benennen, nichts aus Abstracts erschließen.

## Regeln

Keine Bewertung der Beweise, keine neue Mathematik, kein Urteil „neu“; nur Abgleich. Zitate unter 15 Wörtern. Schluss: Tabelle Quelle × (R)/(S), dann höchstens fünf Sätze Gesamtbild und die Liste dessen, was Justus selbst beschaffen müsste (Paywall).
