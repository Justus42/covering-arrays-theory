# Abnahme: A3 (`ρ_q` exakt, `q = 4/5/6`), Claude Code 08.12.2026

- **Lieferung** (unverändert): [`R3_TQ_RHO_EXAKT.md`](R3_TQ_RHO_EXAKT.md), Werkzeuge `scripts/fernziel/rho_exakt/`, PR #274 (Commit `e49273b`). Auftrag: [A3](auftraege/AUFTRAG_R3_TQ_RHO_EXAKT.md).
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`rho_unabh.c`](../../scripts/fernziel/ideen/rho_unabh.c), unabhängig geschrieben. Er übernimmt nur R1 und die Wahl der Achse mit kleinstem `Z_c`, beide von Hand nachgerechnet. Die Wertsymmetrie ist eigen begründet: Ebene 0 wird über eine volle Bahnnormalform (`kanon`) gewählt. **R3b wird nicht benutzt.** Ausgaben: [`rho_unabh_q5.txt`](ideen/rho_unabh_q5.txt), [`rho_unabh_q4_schwelle32.txt`](ideen/rho_unabh_q4_schwelle32.txt), [`rho_unabh_q5_schwelle2120.txt`](ideen/rho_unabh_q5_schwelle2120.txt).

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| Identität (I) | `2qkρ = 3(q+1)k − 3q(q−1) + q r_S + V_1 + (3(q−2)/n) V_3`, mit `V_1 + 2V_2 + 3V_3 = qL − 3|S|` | Zufallsmengen (lochfrei), je 600 für `q = 3…7`, exakt mit `Fraction`: 0 Abweichungen. Herleitung aus `W_S` und der Geraden-Doppelzählung von Hand nachvollzogen | **B** |
| R1 | Aus `ρ < a/b` folgt `k(3(q+1)b − 2qa) < 3q(q−1)b`. Für `a/b = 1` heißt das `k ≤ 5/7/9` | von Hand aus (I) mit `r_S, V_1, V_3 ≥ 0`; `kmax` im eigenen Code gleich | B |
| R2 | Achse mit kleinstem `Z_c`, dann `3bZ_x < aqk`; `δ_F ≥ δ_min(m) ≥ 0` | von Hand: `δ = q(m−1) − (ab−m) ≥ (m−1)(q−m)` (Diagonale ist extremal) bzw. `(q+1)(m−q)`. Achsenpermutation erhält `ρ` | B |
| R3 | `P_1` ist Bahnvertreter unter y-, z-Permutation und y↔z-Tausch; die übrigen Ebenen sind sortiert | eigene Variante: `kanon` ist das Minimum über `t ∈ {id, T}` und `σ ∈ S_q` von „Spalten absteigend sortiert“. Das ist klasseninvariant und liegt in der Bahn | B |
| R3b | Stabilisator-Trick für `P_2` | nicht von Hand geprüft. Gegenprobe gegen meinen Code ohne R3b (siehe unten): Minima je `k` und Fundzahlen stimmen überein | C+ (empirisch gestützt) |
| `ρ_4 = 1` | keine lochfreie Menge mit `ρ < 1` | eigener Lauf `k ≤ 5`: 305 856 Blätter, 0 Funde, Minimum `48/48`. Ohne Bahnnormalform: 14,2 Mio. Blätter, 0 Funde | **B** (zwei unabhängige Programme) |
| `ρ_5 = 1` | dto. | eigener Lauf `k ≤ 7`: 4,0·10⁸ Blätter, 0 Funde, Minimum `105/105` (`k = 3`), 3,5 min auf 1 Kern | **B** (zwei unabhängige Programme) |
| `ρ_6 = 1` | dto. (enum_skel, 1,15·10¹⁰ Mengen, Wiederholung byte-gleich) | nicht unabhängig nachgerechnet: mein Code braucht ohne R3b auf 2 Kernen weit über die Sitzung hinaus. Gestützt durch R1–R3 von Hand und die R3b-Gegenprobe bei `q = 4/5` | B− (einfach gerechnet) |
| M6-Böden | `CAN ≥ 285 / 3372 / 49410` | von Hand aus der M6-Formel mit `b = 1`: `768/27,4 → 29`, `12500/50,72 → 247`, `233280/84,71 → 2754` | B (`q = 4/5`), B− (`q = 6`) |

## Kontrollen des eigenen Codes

- **Positivkontrolle `q = 3`:** findet Mengen mit `ρ = 28/30 = 14/15`, wie die Vollaufzählung der Lieferung.
- **Negativkontrolle `q = 4` ohne `T`:** findet 537 888 Mengen mit `ρ < 1` (Modus ohne Bahnnormalform); das Minimum `36/72` ist in beiden Modi gleich.

## R3b-Gegenprobe: gleiche Schwelle, beide Programme

| `q`, Schwelle | `k` | enum_skel (mit R3b): Funde, Minimum | rho_unabh (ohne R3b): Funde, Minimum |
|---|---|---|---|
| 4, `3/2` | 2 / 3 / 4 / 5 / 6 / ≥ 7 | 75, `1` / 370, `1` / 135, `5/4` / 70, `6/5` / 21, `17/12` / keine | 75, `1` / 782, `1` / 1512, `5/4` / 659, `6/5` / 160, `17/12` / keine (bis `k = 10`; `k = 11` siehe unten) |
| 5, `21/20` | 3 / 4 / ≥ 5 | 8, `1` / 10, `36/35` / keine | 8, `1` / 10, `36/35` / keine |

Die Minima stimmen in jedem `k` überein. Die Fundzahlen bei `q = 4` unterscheiden sich, weil die Programme verschiedene Vertreter zählen: Bei mir ist nur `P_1` normiert, bei enum_skel zusätzlich `P_2`. Bei `q = 5` sind sie gleich. Eine Lücke in R3b würde ganze Bahnen verlieren und hätte bei diesen Schwellen sichtbar werden können, ist aber nicht aufgetreten.

Die Ausgabe des Laufs `q = 4` bei `3/2` für `k = 11` ist verloren. Die Ausgabedatei wurde während des Laufs durch ein `git stash` ersetzt. Der Lauf ist nicht wiederholt worden, Kosten etwa 25 min. Für `ρ < 1` selbst genügt `k ≤ 5`, deshalb hängt das Urteil nicht daran.

## Bewertung

Das Ergebnis ist für `q = 4` und `q = 5` unabhängig bestätigt, für `q = 6` plausibel und einfach gerechnet. Die Lieferung ist sauber: Sie hat Gate 0, Kontrollen und Abweichungen offen benannt. Dass MILP `q = 4` nicht beweist, war richtig gemeldet. Folgen: `ρ_4 = ρ_5 = 1` ist gesichert und `ρ_6 = 1` mit Vorbehalt. Damit gelten die M6-Böden 285/3372 voll und 49410 als einfach gerechnet. Sie übertreffen die ca-tools-Böden 257/3126/47952.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-RHO-EXAKT (08.12.2026)
branch: claude/tq-rho-exakt-abnahme-1208 (auf A3-Zweig, main eingemischt)
result: rho_4 = rho_5 = 1 unabhaengig bestaetigt (B); rho_6 = 1 einfach gerechnet (B-); Identitaet (I), R1, R2, R3 geprueft (B), R3b empirisch gestuetzt; M6-Boeden 285/3372 (B), 49410 (B-)
evidence: scripts/fernziel/ideen/rho_unabh.c; Laeufe q = 4 (k <= 5), q = 5 (k <= 7), Schwellenlaeufe q = 4 (3/2), q = 5 (21/20) gegen enum_skel; Identitaetstest q = 3..7
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: q = 6 nicht unabhaengig; R3b nicht von Hand
deviations: keine
next: Justus: (a) Boeden in den BODEN-ABGLEICH aufnehmen (q = 6 als einfach gerechnet kennzeichnen); (b) q = 7 nicht jetzt
```
