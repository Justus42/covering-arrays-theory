# Auftrag (Claude Code): KORRELATION-MESSUNG — wertvolle Flächen und Überschusszellen an den besten Arrays

**Modell:** Claude Code, Opus. **Budget:** höchstens 2 h Sitzung, Rechenzeit unter 30 min. Ein Durchgang. **Art:** Messung an vorhandenen Arrays, keine Suche, keine Beweise, keine Deutung über die Zahlen hinaus.

## Ziel (eines)

Die Ordnungsfrage `Δ = ω(q^{q−2})` ist auf Lemma Z zurückgeführt: Wertvolle Flächen tragen nur einen verschwindenden Überschussanteil ([Fable, Satz E](../claude/R3_TQ_SATZ_E_FABLE.md), [Abnahme](../R3_TQ_SATZ_E_ABNAHME_CLAUDE.md)). Fable zeigt dort in drei Überschlägen (§6), dass Zählungen erster Ordnung genau aufgehen und nur eine **Korrelation** helfen kann. Diese Messung prüft an den echten Arrays, ob und wie stark diese Korrelationen auftreten. Sie liefert die Zahlen für eine anschließende Ideenrunde.

## Regeln

- Pflicht vor jeder Aktion: `AGENTS.md`, `STATUS.md`, `RULES.md` lesen.
- `verifiers/` strikt nur lesen. Vor dem Commit `sha256sum -c verifiers/SHA256SUMS` ausführen und `git diff main -- verifiers/` prüfen (muss leer sein).
- Eigener Branch, PR gegen `main`; Justus mergt. `STATUS.md` ≤ 4.000 Zeichen, RUN_LOG-Kurzzeile ≤ 300 Zeichen, Schlussbericht mit HANDOVER nach `RULES.md` §5.
- Arrays und Herkunft wie in `docs/fernziel/messung/ORDNUNG_MESSUNG.md` (ca-tools @ `0030f9b`, nur lesen, kein fremder Code, Arrays vorher mit eigenem Code als `CA(N; q, q+2, q)` prüfen). Eigenen Code aus `scripts/fernziel/messung/ordnung_messung.py` darfst du wiederverwenden. Neuer Code nur mit Standardbibliothek, unter `scripts/fernziel/messung/`.

## Begriffe (wie Fable §1 und §4)

- `S ⊆ [q]^n`, `n = q+2`, `B = q^q`, `d = |S| − B`, `J = C(n,2)`.
- Für `x ∉ S` ist `t(x)` die Zahl der belegten Geraden durch `x`.
- Eine Fläche `F` mit Orientierung `{i, j}` hat:
  - Punktzahl `m_F`,
  - Projektionsmengen `A`, `B′` mit Größen `a`, `b`,
  - **Gitter** `G_F = A × B′` und **Außenzone** `V(F) = ([q]∖A) × ([q]∖B′)`, beide als Zellen der Ebene von `F`.
- Wert: `v(F) = Σ_{x ∈ G_F∖S} 2/t(x)`.
- `F` heißt **ε-wertvoll**, wenn `m_F ≥ 2` und `v(F) ≥ ε·q·(m_F − 1)`. Schwer heißt `m_F ≥ 3`.
- **Überschusszelle:** `x ∉ S` mit `t(x) ≥ 2`, Gewicht `t(x) − 1`. Nach Fable (I) gilt `Σ_{x∉S}(t−1)_+ = (q−1)B − (q+1)d + n₀ + qP₁`.

## Messgrößen (für `ε ∈ {1/4, 1/3, 1/2}`)

**K1 — Wertverteilung.**
- Verteilung von `v(F)/(m_F − 1)` über alle Flächen mit `m_F ≥ 2`, getrennt für `m_F = 2` und `m_F ≥ 3`.
- `η_ε`: der Überschussanteil `Σ(m_F − 1)` auf ε-wertvollen Flächen, geteilt durch `Jd`.
- `v̄ = Σ_F v(F)/(Jd)`. Kontrolle: `11/6` (`q = 4`), `361/189` (`q = 5`).

**K2 — Außenzonen (Fable §6, erster Überschlag).**
- Für jede Zelle `x ∉ S`: `c_ε(x)`, die Zahl der ε-wertvollen Flächen `F` mit `x ∈ V(F)`; ebenso `c_H(x)` für schwere Flächen.
- Zu liefern sind:
  - **(a)** das mit `t − 1` gewichtete Mittel von `c_ε` über die Überschusszellen;
  - **(b)** das ungewichtete Mittel von `c_ε` über alle `x ∉ S`;
  - **(c)** der Quotient (a)/(b). Ein Wert über 1 heißt: Überschusszellen liegen bevorzugt in Außenzonen.
- Dazu die Verteilung von `c_ε` über die Überschusszellen. Dasselbe für `c_H`.

**K3 — Wiederholte Geraden (Fable §6, zweiter Überschlag).**
- `D_F = Σ_{x∈V(F)} Σ_{k∉{i,j}} (r_k(x) − 1)_+`, mit `r_k(x)` = Punkte von `S` auf der Geraden `L_k(x)`.
- Zu liefern ist `Σ_F D_F` über ε-wertvolle und über schwere `F`, im Vergleich zum Gesamtbudget der Geradenwiederholungen `nd − P₁`.

**K4 — Hochtyp-Punkte (Fable §6, dritter Überschlag).**
- Anzahl der `x ∉ S` mit `t(x) ≥ q/2`.
- Anteil der Gitterzellen `Σ |G_F∖S|` der ε-wertvollen Flächen, die Hochtyp-Zellen sind.

## Gate 0

- K2-Menge (`Σ x_i ≡ 0` in `[q]^n`, `q = 3, 4`): `v̄ = 2q/(q+2)`, alle Außenzonen leer (`c ≡ 0`, `D_F = 0`). Für jedes `ε` sind entweder alle Flächen wertvoll oder keine; vorher von Hand bestimmen und mit der Messung vergleichen.
- (I) an beiden Arrays exakt.
- Ein absichtlich beschädigtes Array (eine Zeile gelöscht) wird als nicht abdeckend erkannt.

## Lieferung

- `docs/fernziel/messung/KORRELATION_MESSUNG.md`: Tabellen je Array zu K1–K4 und je `ε`, Gate 0, Pflichtfelder nach `AGENTS.md` §2. Je Messgröße ein Satz, was gemessen wurde; keine Deutung über die Zahlen hinaus.
- CSV der Rohzahlen unter `docs/fernziel/messung/`.

**Abbruchregel.** Wird K2 bei `q = 5` zu teuer, `c_ε` an einer Stichprobe von 20.000 Zellen `x ∉ S` rechnen (Seed angeben). Nach einem Durchgang aufhören.
