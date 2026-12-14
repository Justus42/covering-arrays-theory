# Auftrag (Claude Code): ORDNUNG-MESSUNG — erste Schritte der Ideenrunde an den besten Arrays

**Modell:** Claude Code, Opus. **Budget:** höchstens 2 h Sitzung, Rechenzeit unter 30 min. Ein Durchgang. **Art:** Messung an vorhandenen Arrays, keine Suche, keine Beweise, keine Deutung über die Zahlen hinaus.

## Ziel (eines)

Messen, welcher Ansatz der Ideenrunde zur Ordnung `Δ = ω(q^{q−2})` an echten Arrays Halt findet ([Sichtung](../R3_TQ_IDEEN_ORDNUNG_SICHTUNG_CLAUDE.md)). Gemessen werden die ersten Schritte von:
- Fable Ansatz 1 (Sternbilanz),
- Fable Ansatz 3 (W/L/E),
- Astra Ansatz 1 (Komplement schwerer Gitter),
- dazu der Behrend-Schnitt als Kontrolle.

## Regeln

- Pflicht vor jeder Aktion: `AGENTS.md`, `STATUS.md`, `RULES.md` lesen.
- `verifiers/` strikt nur lesen. Vor dem Commit `sha256sum -c verifiers/SHA256SUMS` ausführen und `git diff main -- verifiers/` prüfen (muss leer sein).
- Eigener Branch, PR gegen `main`; Justus mergt. `STATUS.md` ≤ 4.000 Zeichen, RUN_LOG-Kurzzeile ≤ 300 Zeichen, Schlussbericht mit HANDOVER nach `RULES.md` §5.
- Arrays und Herkunft genau wie in `docs/fernziel/messung/SATZ_T_MESSUNG.md` (ca-tools @ `0030f9b`, nur lesen, kein fremder Code). Jedes Array vor der Messung mit eigenem Code als `CA(N; q, q+2, q)` prüfen.
- Vorhandenen eigenen Code aus `scripts/fernziel/messung/satz_t_messung.py` darfst du wiederverwenden. Neuer Code nur mit Standardbibliothek, unter `scripts/fernziel/messung/`.

## Grundlagen

- Ideen: `docs/fernziel/claude/R3_TQ_IDEEN_ORDNUNG_FABLE.md` (Ansätze 1 und 3), `docs/fernziel/openrouter/R3_TQ_IDEEN_ORDNUNG_ASTRA.md` (Ansatz 1).
- Begriffe: `docs/fernziel/messung/SATZ_T_MESSUNG.md`, `docs/fernziel/claude/R3_TQ_DICHOTOMIE_FABLE.md` §1 (Z, H, Kirschen).

## Arrays

`CA(340; 4, 6, 4)` und `CA(4250; 5, 7, 5)`, dazu `CA(33; 3, 5, 3)` als Kontrollfall. `S ⊆ [q]^n`, `n = q+2`. Eine 2-Fläche hat eine Orientierung `{a, b}` (die beiden freien Achsen). `m_F = |S ∩ F|`; `a_F`, `b_F` sind die Projektionsgrößen.

## Messgrößen

**M1 — Sternbilanz (Fable 1).**
- Typen: Z heißt `m_F = 2`; H heißt `min(a_F, b_F) ≥ 3q/4`.
- Für jeden Punkt `p ∈ S` und jede Achse `v` sind `z_v(p)` und `h_v(p)` die Zahl der Z- bzw. H-Flächen durch `p`, deren Orientierung `v` enthält.
- Zu liefern:
  - die gemeinsame Verteilung von `(z_v, h_v)` über alle `(p, v)`;
  - `Σ_{p,v} z_v h_v` und der Anteil davon mit `h_v ≥ 3`;
  - der Sterngrad `s* = max h_v(p)`;
  - zum Vergleich `Jd` mit `J = C(n,2)`.
- Weil die H-Schwelle bei `q = 4, 5` grob ist, alles zusätzlich mit „H′: `m_F ≥ 3`“ statt H.

**M2 — W/L/E-Tripel (Fable 3).**
- Effizient heißt `a_F b_F − m_F ≥ ε·q·(m_F − 1)`, für `ε ∈ {1/4, 1/2}`.
- Für jedes Tripel `(p, F, c)` mit `p ∈ S ∩ F`, `m_F ≥ 3`, Orientierung `{a, b}` und `c ∉ {a, b}` betrachte die Querflächen `F_ac(p)` und `F_bc(p)` durch `p`. Rolle:
  - **E**, wenn eine Querfläche effizient ist;
  - sonst **L**, wenn eine ein Nichtsingleton ist;
  - sonst **W**.
- Zu liefern:
  - Anzahl je Rolle, ungewichtet und mit `(m_F − 1)` gewichtet;
  - `s_ε = max_{p,v} e_v(p)`, wobei `e_v(p)` die Zahl effizienter Flächen durch `p` mit Achse `v` ist;
  - der Anteil des Überschusses `Σ(m_F − 1)` in effizienten Flächen.

**M3 — Komplement schwerer Gitter (Astra 1).**
- Für jede Fläche `F` mit `m_F ≥ 3`, Orientierung `{i, j}`, Projektionsmengen `A`, `B′`: `V = ([q]∖A) × ([q]∖B′)` als Zellen von `F`.
- Prüfe für jedes solche `F` die Ungleichung `W_F + D_F + Σ_{p∈V} (t(p) − 1)_+ ≥ q(q−1) − (q−a)(q−b)`, mit den Definitionen aus Astras Datei §1:
  - `t(p)` ist die Zahl der belegten Geraden durch `p`;
  - `W_F` zählt Punkte in den `q(q−1)` parallelen Flächen, die sich in genau einem Festwert unterscheiden, mit `ij`-Paar außerhalb `V`;
  - `D_F` zählt die Geradenwiederholungen über `V`.
- Gilt sie irgendwo nicht, ist das ein Befund: Beispiel festhalten.
- Mehrfachnutzung: Zähle für jede Zelle `p ∈ V(F)` mit `t(p) ≥ 2`, wie viele Flächen `F` mit `m_F ≥ 3` sie als Zahler beanspruchen. Zu liefern sind die Verteilung dieser Vielfachheit und das Verhältnis `Σ_F (rechte Seite) / Σ_p (t(p) − 1)_+`, wobei jede Zelle einmal gezählt wird.

**M4 — Behrend-Kontrolle (Fable 3, Kalibrierung).** Für `q = 9` und `q = 11`:
- `A ⊂ Z_q` maximal ohne dreigliedrige arithmetische Folge (Brute Force);
- `C = {(x, x+a, x+2a) : x ∈ Z_q, a ∈ A}`;
- prüfen: lochfrei, alle `3q` Ebenen partielle Permutationen der Größe `|A|`, `T = 0`, `ρ = 3 − 3|A|/q` (`ρ` wie in `SATZ_T_MESSUNG.md`).

## Gate 0

- K2 (`Σ x_i ≡ 0` in `[q]^n`, `q = 3, 4`): M1 bis M3 von Hand vorhersagbar (alle Flächen voll, `V = ∅`). Vorhersage und Messung gleich.
- M4 mit `A = {0, 1}` bei `q = 8` (der Zeuge `C_*`): `ρ = 9/4`.
- Ein absichtlich beschädigtes Array (eine Zeile gelöscht) wird als nicht abdeckend erkannt.

## Lieferung

- `docs/fernziel/messung/ORDNUNG_MESSUNG.md`: Tabellen je Array zu M1–M4, Gate 0, Pflichtfelder nach `AGENTS.md` §2. Je Messgröße ein Satz, was gemessen wurde. Keine Deutung über die Zahlen hinaus.
- CSV der Rohzahlen unter `docs/fernziel/messung/`.

**Abbruchregel.** Wird M3 bei `q = 5` zu teuer, M3 nur an einer Stichprobe von 2.000 schweren Flächen rechnen (Seed angeben). Nach einem Durchgang aufhören, auch wenn Fragen offen bleiben.
