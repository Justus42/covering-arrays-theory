# Auftrag (Claude Code): SPEKTRAL-MESSUNG — Paaridentität (II) und Periodizität der besten Arrays

**Modell:** Claude Code, Opus. **Budget:** höchstens 2 h Sitzung, Rechenzeit unter 30 min. Ein Durchgang. **Art:** Messung und Identitätsprüfung, keine Suche, keine Beweise, keine Deutung über die Zahlen hinaus.

## Ziel (eines)

Die Bausteine der [Sichtung Korrelationen](../R3_TQ_IDEEN_KORRELATION_SICHTUNG_CLAUDE.md) an echten Mengen prüfen:
- Fables Paaridentität (II) samt (III) ([Fable](../claude/R3_TQ_IDEEN_KORRELATION_FABLE.md), „Vorab“);
- ob die besten Arrays periodisch sind, also invariant unter einer Translationsgruppe. Das ist die Grundlage für die Korang-Leiter.

## Regeln

- Pflicht vor jeder Aktion: `AGENTS.md`, `STATUS.md`, `RULES.md` lesen.
- `verifiers/` strikt nur lesen. Vor dem Commit `sha256sum -c verifiers/SHA256SUMS` ausführen und `git diff main -- verifiers/` prüfen (muss leer sein).
- Eigener Branch, PR gegen den **aktuellen** `main`; Justus mergt. `STATUS.md` ≤ 4.000 Zeichen, RUN_LOG-Kurzzeile ≤ 300 Zeichen, HANDOVER nach `RULES.md` §5.
- Arrays wie in `docs/fernziel/messung/ORDNUNG_MESSUNG.md` (ca-tools @ `0030f9b`, nur lesen, kein fremder Code, vorher mit eigenem Code als `CA(N; q, q+2, q)` prüfen).
- Eigenen Code aus `scripts/fernziel/messung/` darfst du wiederverwenden. Neuer Code nur mit Standardbibliothek, unter `scripts/fernziel/messung/`. Ganzzahlig bzw. mit `Fraction` rechnen.

## Messgrößen

**P1 — Abstandsverteilung und Spektrum.**
- Für `S ⊆ [q]^n` (`n = q+2`, `N = |S|`, `B = q^q`, `d = N − B`, `J = C(n,2)`) ist `D_i` die Zahl der **geordneten** Paare in `S` mit Hamming-Abstand `i`, mit `D_0 = N`.
- `a_k = Σ_i D_i·K_k(i)`, mit den Krawtchouk-Polynomen `K_k(i) = Σ_j (−1)^j (q−1)^{k−j} C(i,j) C(n−i,k−j)`. Das ist `Σ_{wt(u)=k} |f̂(u)|²` für `f̂(u) = Σ_x 1_S(x) ω^{−⟨u,x⟩}`. Kontrolle: `Σ_k a_k = q^n·N`, alle `a_k ≥ 0`.
- `τ(u) = n − wt(u)`, `M = Σ_{k≥1} a_k`, `Q̂ = Σ_{k≥1} a_k·C(n−k−1, 2)`. Dabei ist `C(m,2) = 0` für `m < 2`.

**P2 — Identitäten.**
- **(II):** `B·(D₁ + D₂) = N·[(q−1)B + C(q+1,2)·d] + Q̂`. Gilt sie nur bis auf einen Normierungsfaktor (andere Konvention für `f̂`), gib den Faktor an und prüfe die angepasste Form.
- **(III)** im Fall `D₁ = 0`: `n₀ + qP₁ + G = (J+q−1)·d + C(q+1,2)·d²/B + Q̂/B`, mit `n₀`, `P₁`, `G` wie in `docs/fernziel/claude/R3_TQ_DICHOTOMIE_FABLE.md` Q4.
- `Rep = D₂ − X` mit `X = Σ_F (a_F b_F − m_F)`.

**P3 — Kennzahlen:** `Q̂/(qB²)`, `a_{q+2}/M`, Massenanteil `a_{n−1}/M` (Charaktere mit genau einer Nullkoordinate), `Rep`, `D₁`.

**P4 — Periodizität.**
- `q = 5` (Primzahl): Bestimme die Stabilisatorgruppe `K = {v ∈ Z_5^7 : S + v = S}`. Kandidaten sind `v = y − x` für ein festes `x ∈ S` und alle `y ∈ S`.
- `q = 4`: dasselbe für `Z_4^6` und für `(Z_2²)^6` (Symbole als 2-Bit-Wörter, Addition XOR), jeweils für die Kodierung der Datei.
- Je Fall: `|K|`, eine Basis und der Korang `s = n − log_q |K|`, falls `|K|` eine Potenz von `q` ist.
- Falls `K` nicht trivial ist: den Quotienten `W = S/K` (als Menge in `Z_q^n/K`, mit einer gewählten Abbildung `Λ`), `|W|` und `δ = |W| − q^{s−2}`.
- Für `q = 5` zusätzlich `Ŵ` nach `τ(v) = #{i : ⟨v, λ_i⟩ = 0}` tabellieren.
- Falls der Code der Rang-Konstruktion (`docs/fernziel/R3_RANG_ALLGEMEIN.md`) im Repo liegt: ein Rang-Array bei `q = 5` erzeugen und ebenso prüfen.

## Gate 0

- K2-Menge (`Σ x_i ≡ 0` in `Z_q^n`, `q = 3, 4, 5`): Fables Kontrolle `Q̂ = a_{q+2} = M`; (II) exakt; P4 findet `|K| = q^{n−1}` (Korang 1).
- Der ganze Würfel `[q]^n` (`q = 3`): `Q̂ = 0`.
- (II) an drei zufälligen echten Mengen (K2 plus Zufallspunkte, `q = 3, 4`).
- Ein beschädigtes Array (eine Zeile gelöscht) wird als nicht abdeckend erkannt.

## Lieferung

- `docs/fernziel/messung/SPEKTRAL_MESSUNG.md`: Tabellen P1–P4, Gate 0, Pflichtfelder nach `AGENTS.md` §2. Je Messgröße ein Satz, was gemessen wurde; keine Deutung.
- CSV der Rohzahlen unter `docs/fernziel/messung/`.

**Abbruchregel.** Gilt (II) an K2 nicht, auch nicht bis auf einen Faktor, Messung abbrechen und den Befund liefern. Nach einem Durchgang aufhören.
