# Auftrag LEAN-R3-ORDNUNG: Ordnung `Θ(q^{t−1})` für `k = t + r` in Lean (`docs/fernziel/AUFTRAG_LEAN_R3_ORDNUNG.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code im Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464`; Branch + PR dort, Justus merged.
- Ziel: Tafelzeile R3 „Ordnung, `k = t + r`“ von B auf A heben. Beide Schranken als explizite Ungleichungen, ohne Asymptotik.
- Regeln: die Konventionen des Zielrepos (Aussagen zuerst in einer eigenen Aussage-Datei als `def … : Prop` wie `B3Challenge.lean`, `sorry` nur wo erlaubt, Axiome nur `propext`, `Classical.choice`, `Quot.sound`, Actions grün). Bestehende Aussagen nicht ändern. Lauf in `ziele/can-464/versuche/` und `STATUS.md` dort eintragen.

## Bausteine im Repo

- `Challenge.lean`/`Solution.lean`: `IsCoveringArray N t k q A` für `A : Fin N → Fin k → Fin q`; `b2_bound`: für `2 ≤ q ≤ t` und `CA(N; t, t+2, q)` gilt `dB2 t q ≤ q · lhsB2 t q (N − q^t)`.
- `RangBruecke.lean`: eigene Definition `IsCoveringArray t (A : Set (Fin n → Q))`; `exists_coveringArray` (Rang-Schranke, Symboltyp `ℙ K (Fin 2 → K)`, `card_lines`).

## Zu beweisen

**(L1) Untergrenze.** Für `q ≥ 2`, `r ≥ 2`, `t ≥ 2q − 2` und jedes `CA(N; t, t+r, q)` (Definition aus `Challenge.lean`):
`(2q² − q + 1) · (N − q^t) ≥ q^t · (q − 1)` in `ℤ`.

Weg (alles im Repo-Dokument `covering-arrays-theory/docs/fernziel/R3_DIAGONALE.md` D1, D2):
1. *Spalten streichen:* Ein `CA(N; t, t+r, q)` ergibt durch Weglassen von `r − 2` Spalten ein `CA(N; t, t+2, q)`.
2. *Symbolschnitt (D1):* Aus einem `CA(N; t, t+2, q)` mit `t ≥ 1` entstehen durch Fixieren von Spalte 0 auf jedes Symbol `q` zeilendisjunkte `CA(N_a; t−1, t+1, q)`, `Σ N_a = N`. Daraus: Gilt `c · (M − q^{t−1}) ≥ q^{t−1} · e` für jedes `CA(M; t−1, t+1, q)`, dann `c · (N − q^t) ≥ q^t · e` für jedes `CA(N; t, t+2, q)`. Induktion ab `t₀ = 2q − 2`.
3. *B2 bei `t₀ = 2q − 2` (D2):* Mit `u = t₀ + 1 = 2q − 1`, `s = q − 1`, `J = C(u, 2)`, `x = N − q^{t₀} ≥ 0`: aus `b2_bound` und `q·⌊x/q⌋ ≤ x`, `r(s − r) ≥ 0`, `qJ − us > 0` folgt `q^{t₀} s (u − q) ≤ (qJ + u − q) · x`. Bei `u = 2q − 1` ist `qJ + u − q = (u − q)(2q² − q + 1)` (Identität `qJ + u − q − (u − q)D₀ = (q/2)(u − 2q + 1)(u − 2q)`), und `u − q = q − 1 > 0` kürzt sich.

**(L2) Obergrenze in derselben Definition.** Für einen endlichen Körper `K` mit `|K| = s`, `q = s + 1`, `t ≥ 0`, `r ≥ 1` gibt es `N` und ein `CA(N; t, t+r, q)` im Sinn von `Challenge.lean` mit
`N · s^{D·n} + q^n · ∏_{j<n} (s^D − s^j) ≤ q^n · s^{D·n}`, `n = t + r`, `D = t + 2r − 1`.
Weg: `exists_coveringArray` über eine Bijektion `ℙ K (Fin 2 → K) ≃ Fin q` (`card_lines`) und eine Aufzählung der Menge als `Fin N → …` in die `Challenge`-Definition übertragen.

**(L3) optional, nur wenn (L1), (L2) fertig:** explizit `N − q^t ≤ q^t · ((1 + 1/s)^r · s/(s − 1) − 1)` für die Rang-Arrays (`R3_RANG_ALLGEMEIN.md`, Pflichtpunkt 2), als rationale Ungleichung.

## Abbruch und Lieferung

- Stellt sich eine Aussage als falsch oder falsch formuliert heraus: Aussage nicht anpassen, Befund melden, anhalten.
- Lieferung: PR im Zielrepo mit Aussage-Datei, Beweisen, Actions-Lauf; im PR-Text die Aussagen wörtlich, Axiomliste, Lauf-ID. Abnahme durch Claude (Aussagen gegen R3_DIAGONALE D1/D2 und RA-Satz).
