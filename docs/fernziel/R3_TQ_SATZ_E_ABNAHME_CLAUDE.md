# Abnahme: Fable-Batch Zielsatz E (verstreute effiziente Flächen) — 09.12.2026

- **Lieferung:** [`claude/R3_TQ_SATZ_E_FABLE.md`](claude/R3_TQ_SATZ_E_FABLE.md).
  - Batch `msgbatch_01DyegqiG27jkcGwbKUArnrB`, Denkstufe high, vollständig, etwa 2,25 $.
  - Prompt [`claude/FABLE_SATZ_E_PROMPT.md`](claude/FABLE_SATZ_E_PROMPT.md) @ `065c510`.
- **Prüfer:** Claude (Orchestrator). Einschränkung: gleiche Modellfamilie wie Fable. Für B in THEOREMS ist eine Gegenlese durch ChatGPT nötig.
- **Prüfung:** alle Schritte von Hand. Eigener Code: [`abnahme_satz_e_check.py`](../../scripts/fernziel/ideen/abnahme_satz_e_check.py), Ausgabe [`ideen/ABNAHME_SATZ_E_AUSGABE.txt`](ideen/ABNAHME_SATZ_E_AUSGABE.txt).

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| (I) | `Σ_{x∉S}(t−1)_+ = (q−1)B − (q+1)d + n₀ + qP₁` | von Hand aus `Σ_{x∉S} t = qL − n|S|`; Code: gilt an beiden Arrays und K2 | **B** |
| K3′ | `d = ((q−1)B + n₀ + qP₁)/(q+1+Jv̄)`, `v̄ ≤ ē` | von Hand; Code: reproduziert `d = 84`, `1125`, K2 exakt; `v̄ = 11/6`, `361/189`, K2 `2q/(q+2)` | **B** |
| Satz T′ | `(q−1)B − (q+1)d ≤ X_l + √(2|U∖S|·X)` für jede Flächenmenge `𝒟` | von Hand (Zerlegung `W∖U`, Cauchy-Schwarz mit `(t−1)² ≤ 2C(t,2)`); Code: `1057,5 ≤ 2116`, `17183,7 ≤ 33250`, K2 fast scharf | **B** (Prüfung Claude) |
| Korollar E′ | `√(θc) + εc/2 ≥ 1 − O((1+c)/q)`; E gilt bei Träger `o(qB)` statt `o(B)` | von Hand. **Nachtrag:** Die Schicht- und Boxfolgerungen gelten nur mit der Zusatzbedingung `εc ≤ 1`, die ich übersehen hatte ([Gegenlese](R3_TQ_GEGENLESE_T_STRICH_R_CHATGPT.md), Korrektur 4.3) | **B** (Hauptform, gegengelesen); Schichtfolgerung korrigiert |
| Lemma R | `ε`-wertvoll ⇒ `min(a,b) ≥ εq` und harmonischer Typ `≤ 2/ε`; `d/q^{q−2} ≥ (2−o(1))/(η_ε+ε)`; Lemma Z ⇔ `ω` | von Hand | **B** (Prüfung Claude) |
| §5 Naben | Alternative (W)/(N) per Markov | von Hand | **B** |
| Lemma Z | wertvolle Flächen tragen `o(Jd)` bei `d = O(q^{q−2})` | — | Vermutung (äquivalent zu `ω`) |
| §6 Überschläge | drei Zählungen erster Ordnung gehen auf | plausibel, nicht nachgerechnet | Skizze |
| §7 Tabelle | Handwerte | Code: alle gleich; mittleres `v/(m−1)` der schweren Flächen als Mittel der Quotienten `0,46q` / `0,42q` (Fable: Quotient der Summen) | **B** |

**Urteil:** richtig, Weg C. Neu bewiesen sind zwei Dinge:
- **Satz T′:** Satz T gilt jetzt auch für verstreute Gitter, bis zu einem Träger `o(qB)` statt `o(B)`.
- **Lemma R:** Es reduziert die Ordnungsfrage auf die Frage, ob wertvolle Flächen selten sind (Lemma Z). Wertvoll heißt: große Projektionen und kleiner Gittertyp.

Lemma Z ist zu `ω` äquivalent, also keine Abschwächung, sondern die engste bekannte Form der Frage. Fables Befund deckt sich mit KOMPLEMENT-GLOBAL und J1: Jede Zählung erster Ordnung geht bei `d = Θ(q^{q−2})` auf. Gebraucht wird ein Argument zweiter Ordnung, also über Korrelationen.

## HANDOVER

```
HANDOVER
run: ABNAHME-SATZ-E (09.12.2026)
branch: claude/fable-satz-e-ergebnis-1209
result: Fable Weg C: Satz T' (Traeger o(qB)) und Lemma R (omega <=> Lemma Z: wertvolle Flaechen selten) B nach Pruefung Claude; Lemma Z offen; erste Ordnung reicht nicht
evidence: Handpruefung; eigener Code abnahme_satz_e_check.py ((I), K3', T', Typen an beiden Arrays und K2)
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: Gegenlese durch andere Modellfamilie (ChatGPT) fuer T' und Lemma R
deviations: keine
next: Entscheidung Justus: Korrelationsmessung (Fable-Vorschlag) / Gegenlese T'+R / Manuskript
