# Abnahme: Fable-Anfrage M3P-Gegenkonto (Batch, 08.12.2026)

- **Lieferung** (unverändert, von der Bridge abgelegt): [`claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`](claude/R3_TQ_M3P_GEGENKONTO_FABLE.md).
  - Prompt: [`claude/FABLE_M3P_GEGENKONTO_PROMPT.md`](claude/FABLE_M3P_GEGENKONTO_PROMPT.md).
  - Erster Batch `msgbatch_01W5…`: 128.000 Tokens nur Denken, keine Antwort, etwa 2,86 $.
  - Fortsetzung `msgbatch_015t…`: „Liefere die Antwort.“, Denkstufe high, etwa 1,01 $.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Prüfung:** alle Beweise von Hand nachgerechnet, dazu ein Plausibilitätstest an echten lochfreien Mengen. Code: [`r3r4_tq_satz_t.py`](../../scripts/fernziel/ideen/r3r4_tq_satz_t.py), Ausgabe [`ideen/r3r4_tq_satz_t.txt`](ideen/r3r4_tq_satz_t.txt). Bei `q = 3` (30 Mengen) und `q = 4` (6 Mengen) gab es keine Verletzung, beide Varianten `U = ∅` und `U` = alle Gitter. Der Test ist nicht scharf; die Beweiskraft liegt im Handbeweis.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| L0 (Typen) | `{p ∈ F : i, j ∈ τ(p)} = G_F`. Singleton-Punkte liegen in `A`. Nichtsingleton-Gitter tragen Punkte `p ∉ A`. `|A| − B ≤ (q+1) d` je Orientierung | von Hand. Für die letzte Aussage: `ab − 1 ≤ (m−1)(q+1)` in beiden Fällen `m ≤ q` und `m > q` | **B** |
| L1 (Echtheit) | Zeugen in Singleton-Ebenen sind echt. Eine belegte Gerade ohne `A`-Punkt liegt in `q+1` Nichtsingletons | von Hand | B |
| **Satz T** | `(q−1) q^q ≤ (q+1)|U| + Σ_{𝒩^l} a_F b_F` für jede Zerlegung `𝒩 = 𝒩^d ⊔ 𝒩^l` | von Hand Schritt für Schritt. Kernschritte: (1) je Richtung `≥ B` belegte Geraden, also `Σ t ≥ qnB`; (4) Mittelung von L0 über `J` Orientierungen ergibt Faktor `2/(q+2)`; (5) `t − 1 ≤ C(t,2)` gleich Zahl der `𝒩^l`-Gitter bei `p ∉ U`, und der `A`-Term über `𝒩^d` ist `≤ (2/(q+2))·J·|A∩U| = (q+1)|A∩U|` | **B** |
| K1–K3 | schwere Flächen `μ ≳ 2q/C`; viele Punkte mit kleinem Typ; Schichtarchitekturen brauchen `|U| ≈ q^q`, also `d = Ω(q^{q−1})` | von Hand (`ab ≤ (μ+2)(m−1)` geprüft) | B |
| Bauplan A (Box, beliebige Projektionsregel) | für `b = 2` unmöglich ab `q ≥ 17`, für festes `b` ab `q ≳ b³` | Bilanz nachgerechnet: `8q² + 116q + 42` gegen `q²(q−1)`; `q = 17`: 4326 < 4624 | B |
| C-Tabelle über Satz T | mit `c` Ankern: `q²(q−1) ≤ c(q² + 13q)`; bei 20 Ankern verletzt ab `q ≥ 33` | nachgerechnet. Das ist ein zweiter, von G3 unabhängiger Ausschluss, ganz ohne Pins | B |
| B1 (≤ 2 balancierte Formen) | `q²(q−1) ≤ C(C+3)(q+2)(q+1)/2` nötig, falsch für großes `q` | nachgerechnet | B |
| B2 (≥ 3 Formen) | periodische Konten brauchen Korang ≥ 5 | Skizze, nicht geprüft | Skizze |
| Nebenergebnis | jedes M3P-artige Konto hat `d ≥ (2 − o(1)) q^{q−2}` | folgt aus K1 | B (schwächer als M3 mit 3) |

## Bewertung

Das ist die bisher stärkste Lieferung auf der Nein-Seite. Satz T ist ein globales Zählhindernis, das nur die Geradenindikatoren aus M3P braucht. Es trifft Architekturen statt einzelner Konten:
- Jede Bauweise, bei der die Gitter der schweren Flächen in wenigen Schichten liegen, braucht `d = Ω(q^{q−1})`, unabhängig von der Projektionsregel.
- Das C-Konto fällt damit ein zweites Mal, unabhängig von G3.

Offen bleibt nur die Klasse, die Fable präzise benennt: isolierte, dünn belegte schwere Gitter aus Punkten vom Typ 2, etwa nach Art des Dreibeins. Die Vermutung in §7 ist ein klarer nächster Angriffspunkt: Lässt sich `A` mit `O(d)` Punkten zu einer echten Menge ergänzen? Dann wäre M3P bis auf Konstanten so stark wie echte Arrays.

Bei kleinem `q` (9, 15) wirkt Satz T für die Box mit `b = 2` noch nicht. Das ist richtig benannt.

## HANDOVER

```
HANDOVER
run: ABNAHME-FABLE-M3P (08.12.2026)
branch: claude/fable-m3p-gegenkonto-1208
result: kein M3P-Gegenkonto; Satz T (globales Traeger-Zaehlhindernis unter M3P) B; Box mit beliebiger Projektionsregel (q >= 17, b = 2), C-Tabelle (q >= 33, 20 Anker), Regeln mit <= 2 balancierten Formen ausgeschlossen (B); offen: isolierte duenne schwere Gitter (Typ 2)
evidence: Handpruefung aller Schritte; Plausibilitaetstest echte Mengen q = 3, 4 (scripts/fernziel/ideen/r3r4_tq_satz_t.py), 0 Verletzungen
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: B2 (Skizze); Vermutung §7 (A zu echter Menge ergaenzbar)
deviations: erster Batch ohne Antwort (max_tokens), Fortsetzung noetig; Kosten zusammen etwa 3,9 $
next: Abnahme Katalog (#285); danach Beweisauftrag: Vermutung §7 oder Stabilitaet bis rho ~ 3/2
```
