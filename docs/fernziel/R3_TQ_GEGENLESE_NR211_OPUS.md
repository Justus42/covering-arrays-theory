# Gegenlese Nr. 211 – lineare Verschärfung von N6(b)

**Gegenlese · Claude Code (Opus) · 15.12.2026.** Basis `main` bei `9015f57`. Gegenstand: §3 „Verschärfung“ in [`R3_TQ_GEGENLESE_NABEN_CHATGPT.md`](R3_TQ_GEGENLESE_NABEN_CHATGPT.md), eingeordnet in [Nachtrag 51](R3_TQ_ABNAHME_2_CLAUDE.md). Grundlagen: [N6](R3_TQ_KRITERIUM_B_NABEN_OPUS.md) §§4–5, [#383](R3_TQ_LOCHSCHNITT_KREISE_CODEX.md) Satz 2 und §4. Modellwechsel: ChatGPT → Opus.

**Urteil: hält mit Korrektur (Text).** Ungleichung, Summation, Wahl von `L` und Faktor ½ stimmen samt Konstanten. Die Schwelle `q ≥ 32` ist für die Konstante 33 scharf. Benutzt wird die **dritte Zeile von (3)** in #383. **Belegart-Empfehlung: B** für Nr. 211 in der Fassung von §3 unten.

## 1. Welche Klassenbedingung

`𝓡` besteht nach #383 §4 (Kriterium B) aus den unabhängigen `R ⊂ U`, die die ersten drei Zeilen von (3) erfüllen. Benutzt wird nur die dritte:

`Σ_{F: o(F)=o} (|R∩F| − 2)_+ ≤ 16Cb/q²` für **jede** Orientierung `o` von `W = [q]^{q+1}`.

Größe (Zeile 1) und reguläre Zellen (Zeile 2) gehen nicht ein, ebenso wenig die Unabhängigkeit (außer in Bemerkung (iii)). Für die Anwendung in N6(a), `R = X_c ∪ X_{c′}`, liefert (4) aus #383 diese Zeile mit `s_c + s_{c′} ≤ 16Cb/q²`.

## 2. Prüfung der Schritte

Sei `R = X ⊔ X′ ∈ 𝓡` mit `max_o m_o(X, X′) ≤ T := 16Cb/q²` (Verletzung von `F_M`) und `Γ(X) + Γ(X′) ≥ μqb`. Für eine Fläche `F` sei `u = |X∩F|`, `v = |X′∩F|`. Dann ist `u + v = |R∩F|`, denn `X, X′` sind disjunkt.

**(a) Punktweise Ungleichung.** `(u−1)_+ + (v−1)_+ ≤ (u+v−2)_+ + 1_{max(u,v)≥2}` gilt. Für `u, v ≥ 1` ist die linke Seite `u+v−2`. Für `u = 0` ist links `(v−1)_+`, rechts `(v−2)_+ + 1_{v≥2}`, und beide Seiten sind gleich. Gleichheit gilt genau bei `min(u,v) = 0` oder `max(u,v) ≤ 1`. Exakt geprüft für `u, v ≤ 300` (§4).

**(b) Summation.** Je Orientierung gilt `Σ_F (u+v−2)_+ ≤ T` (dritte Klassenbedingung) und `Σ_F 1_{max(u,v)≥2} = m_o(X,X′) ≤ T` (Verletzung von `F_M`). Also `Σ_F [(u−1)_+ + (v−1)_+] ≤ 2T`. Über die `C(q+1,2)` Orientierungen von `W`:

`C(q+1,2)·32Cb/q² = 16C(1 + 1/q)·b.` ✓

Das ist der Wert der Gegenlese. Er ist doppelt so groß wie `Σ_o m_o ≤ 8C(1+1/q)b` in N6(b). Der Gewinn liegt woanders: Gezählt wird nun der Überschuss `(u−1)_+` statt der Zahl markierter Flächen.

**(c) Masse kleiner Flächen.** Für `0 ≤ u ≤ L` ist `u(u−1) ≤ L(u−1)_+`. Auf den Flächen mit `max(u,v) ≤ L` ist die Masse also höchstens `16C(1+1/q)L·b`.

**(d) Wahl von `L` und Faktor ½.** Mit `L = μq/(33C)` ist das `≤ μqb·(16/33)(1+1/q) ≤ μqb/2` genau dann, wenn `32(1+1/q) ≤ 33`, also `q ≥ 32`. Bei `q = 31` ist `32·32/31 ≈ 33,03`. Die Flächen mit `max(u,v) > L` tragen daher mindestens `Γ − μqb/2 ≥ max(μqb/2, Γ/2)`. Beide Lesarten von „die Hälfte“ (der geforderten Masse `μqb` und der tatsächlichen Masse `Γ`) gelten.

**(e) Schärfe.** Flächen `(u, v) = (⌊L⌋, 0)` schöpfen (c) bis auf das Abrunden aus. Mit (a)–(c) allein ist die Schwelle also bis auf den Faktor `33/32·(1+1/q)` nicht zu verbessern.

## 3. Textkorrekturen (für Nachtrag 51 und den Kasten in N6)

1. **„Besetzung“ präzisieren.** Bewiesen ist `max(u,v) > μq/(33C)`, also mehr als `L` Punkte **eines Teils** der Zerlegung. Das ist stärker als `|R∩F| > L`. Nachtrag 51 schreibt „Besetzung `≥ μq/(33C)`“. Richtig ist „mehr als `μq/(33C)` Punkte einer Farbe“.
2. **„Kernflächen“ gilt nur in der Anwendung.** `F_M` quantifiziert über beliebige `R ∈ 𝓡` und beliebige Zerlegungen. Die Aussage betrifft dort Flächen mit vielen Punkten eines Teils. „Kernflächen“ sind es für `R = X_c ∪ X_{c′}` in N6(a).
3. **Voraussetzung `q ≥ 32` mitführen.** Für `q < 32` gilt dieselbe Rechnung mit `L = μq/(32C(1+1/q))`.

Fassung für das Register:

> **Nr. 211.** Sei `q ≥ 32`, `R ∈ 𝓡` (#383, mit Zeile 3 von (3)), `R = X ⊔ X′` mit `max_o m_o(X,X′) ≤ 16Cb/q²`. Dann tragen die Flächen mit mehr als `μq/(33C)` Punkten von `X` oder von `X′` mindestens `Γ(X)+Γ(X′) − μqb/2` der Masse. Gilt `Γ(X)+Γ(X′) ≥ μqb`, so ist das mindestens die Hälfte.

## 4. Bemerkungen (nicht Teil der Aussage, aus derselben Rechnung)

- (i) **Nur für `L ≥ 2` gehaltvoll.** Für `μq/(33C) < 2` sagt die Aussage nichts, denn Masse liegt ohnehin nur auf Flächen mit `u ≥ 2` oder `v ≥ 2`. Sie greift also ab `q ≥ 66C/μ`, asymptotisch im Fenster.
- (ii) **Zahl schwerer Flächen.** Aus (b) folgt, dass es höchstens `16C(1+1/q)b/L = O_{C,μ}(b/q)` Flächen mit `max(u,v) > L` gibt.
- (iii) **Obere Grenze für `μ`.** `R` ist unabhängig, also gilt `u + v ≤ q` und `u(u−1) ≤ q(u−1)_+`. Mit (b) folgt `Γ(X)+Γ(X′) ≤ 16C(q+1)b`. Für `μ > 16C(1+1/q)` ist `F_M` also automatisch erfüllt. Im gehaltvollen Bereich gilt deshalb `L < (16/33)(q+1) < q/2 + 1`. Die schweren Flächen liegen damit im Bereich `Θ(q)` unterhalb von `q/2`. Das passt zur Einordnung in Nachtrag 51/54.
- Nicht geprüft und nicht Gegenstand: N6(a), (M), Nabenzweig. Die Einordnung in Nachtrag 51 („Lochschnitt-Linie braucht nur Flächen `Ω(q)`“) folgt aus Nr. 211 **als notwendige Bedingung** für das Scheitern von `F_M`. Ein Ausschluss solcher Flächen ist damit nicht gegeben.

## 5. Kontrollrechnung

Code: [`scripts/fernziel/nr211_gegenlese/check_nr211.py`](../../scripts/fernziel/nr211_gegenlese/check_nr211.py), Python 3, nur Standardbibliothek, exakt mit `Fraction`, ohne Zufall. Er prüft (a) für `u, v ≤ 300` samt Gleichheitsfall, (c) für rationale `L < 200`, die Orientierungssumme und die Schwelle `q ≥ 32` (scharf) für `q < 2000`, (iii) für `q < 120`, und (e) an drei Beispielen. Laufzeit 0,15 s, 1 Thread, Cloud-Container.

```bash
python3 scripts/fernziel/nr211_gegenlese/check_nr211.py
```

```text
6929088f43785ccc0dedf1b5ab25917e36c5d604c86c74d66ed0ba88dd7d3beb  check_nr211.py
7562ce77d9b292d4f4e9a725db1b931e487962a5188f6a517928705b69b7ec59  out_check_nr211.txt
```

Eigenprüfung: Der erste Ansatz für (iii) mit dem Faktor `q−1` scheiterte an vollen Flächen (`u = q`). Das Skript hat ihn verworfen, richtig ist der Faktor `q`. Verifier unverändert: `sha256sum -c` 3/3, `test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.

**Belegart:** Handprüfung der Herleitung durch einen zweiten Modelltyp, dazu exakte Kontrolle der elementaren Ungleichungen und Konstanten. Empfehlung **B** für Nr. 211 in der Fassung von §3. `F_M`, `B_N` und Lemma Z bleiben offen.
