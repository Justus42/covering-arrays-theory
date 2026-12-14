# Auftrag LEAN-RL-RG: Labels und Klassengrenze in Lean (`docs/fernziel/AUFTRAG_LEAN_RL_RG.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code im Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464`; Branch + PR dort, Justus merged.
- Ziel: Tafel R2 „Obergrenze, Rang mit Labels“ und „Konstruktionsgrenze, Rang-Klasse“ von B auf A; damit ist das Manuskriptpaket R3/R4 ganz A.
- Regeln wie [`AUFTRAG_LEAN_R3_ORDNUNG.md`](AUFTRAG_LEAN_R3_ORDNUNG.md): Aussage-Datei zuerst (`def … : Prop`, nur Mathlib-Import, `IsCoveringArray` wortgleich mit `Challenge.lean`), dann Beweise, Bindung und `#print axioms` in einer Checks-Datei wie `R3OrderChecks.lean`, Actions grün, Bericht in `versuche/`, `STATUS.md` dort. Bestehende Aussagen nicht ändern.
- Quellen der Mathematik: `covering-arrays-theory/docs/fernziel/IDEEN_FABLE.md` §3.1 (RL), §3.2 (RG (a), (b)); Prosa auch in `docs/manuskript/r3r4_manuskript.tex` (Theorem A′, Theorem C).

## Bausteine

`RangAllgemein.lean`: `ra1` (Repräsentantenform: zu beliebigen `T`, `|F| = t`, `u i ≠ 0` auf `F` gibt es `u'` überall ≠ 0, gleich `u` auf `F`, Bilder abhängig), `ra2_general` (beliebiger endlicher Labeltyp `Q` mit `rep : Q → Fin 2 → K`, `rep a ≠ 0`), `linearIndependent_rep_iff` (Skalierung). `RangBruecke.lean`, `R3OrderChain.lean` (Übertragung Menge → `Fin N → …`, `cov_comp`, `cov_slice`).

## Zu beweisen

Gemeinsamer Rahmen: endlicher Körper `K`, `s = |K|`, `q ≥ s + 1`, Labels `Fin q` mit `rep : Fin q → Fin 2 → K`, `rep a ≠ 0`, und **Surjektivität auf die Geraden**: für jedes `v ≠ 0` gibt es `a` und `c ≠ 0` mit `rep a = c • v`. `n = t + r`, `D = t + 2r − 1`, `r ≥ 1`. Für `T : Fin n → (Fin 2 → K) →ₗ[K] (Fin D → K)` sei `A_T = {a : Fin n → Fin q | ¬ LinearIndependent K (fun i => T i (rep (a i)))}`.

**(RL1) Überdeckung.** Für jedes `T` ist `A_T` ein Covering Array der Stärke `t` (Mengenform oder über Aufzählung in der `Challenge`-Form). Weg: `ra1` mit `u i = rep (a i)` auf `F`; für `i ∉ F` ein Label `a′_i` mit `rep a′_i = c_i • u′_i`; Abhängigkeit bleibt unter Skalierung erhalten.

**(RL2) Größe.** Es gibt `N` und ein `CA(N; t, t + r, q)` (Definition `Challenge.lean`) mit `N · s^{Dn} + q^n ∏_{j<n}(s^D − s^j) ≤ q^n · s^{Dn}`. Weg: `ra2_general` mit `Q = Fin q` plus (RL1).

**(RG) Klassengrenze.** Zusätzlich `t ≥ 2`. Für jedes `T`: `q^t + (q − 1) · q^{t−2} ≤ |A_T|`. Weg (IDEEN_FABLE RG (a), (b)): für eine Spalte `j` ist `B_j` (Abhängigkeit der `n − 1` übrigen Bilder) nach RL1 mit `t′ = t − 2`, `r′ = r + 1`, gleichem `D` ein CA der Stärke `t − 2`, also `|B_j| ≥ q^{t−2}`; jedes `b ∈ B_j` gibt eine volle Achsengerade in `A_T`; Zellen nach einer `t`-Menge `F ∌ j`, Zelle mit `m ≥ 1` Geraden hat `≥ qm` Wörter.

## Abbruch und Lieferung

Erweist sich eine Aussage als falsch formuliert: nicht anpassen, melden, anhalten. Lieferung: PR im Zielrepo, im PR-Text die Aussagen wörtlich, Axiomliste, Lauf-ID.
