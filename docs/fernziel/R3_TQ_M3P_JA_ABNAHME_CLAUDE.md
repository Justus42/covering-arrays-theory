# Abnahme: Auftrag H-Ja (M3P-Gegenkonto), ChatGPT 08.12.2026

- **Lieferung** (unverändert): [`R3_TQ_M3P_JA_CHATGPT.md`](R3_TQ_M3P_JA_CHATGPT.md). Auftrag: [H-Ja](auftraege/AUFTRAG_R3_TQ_M3P_JA.md). Lesestand der Lieferung `a1184bd`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Prüfung:** Beide Ausschlüsse sind kurz und von Hand nachgerechnet. Der Liefercode (§3.1) lief unverändert, der Rohoutput §3.2 stimmt zeichengleich (3 s). Eigener Code ist nicht nötig: Die Beweise sind elementar, und die Rechnung dient nur der Diagnose.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| Bauplan I: Sonderachsenbox `K³`, `|K| = b ≥ 2`, gemeinsame OO-Regel `Q(s)` | Im aktiven OOA-Schnitt unmöglich | von Hand: aktive OA-Fläche `m = 1 + |M ∩ F| = b+1`. Für die `r` Werte `u ∉ Q(s)` können ihre Punkte nur in den `q − b` Singleton-Ebenen liegen. Bedarf `r(b+1) ≤ 3r − b` ⇔ `r(b−2) + b ≤ 0`, falsch | **B** |
| Bauplan II: reine Ein-Summen-Regel auf allen Achsen | Translationslemma `P_{i|j}(s) = D_j − s`, also konstante Projektionsgröße je Orientierung. `|D_j| ≥ 2` ergibt `d ≥ q^q`; Singletons ergeben genau einen Punkt je Schnitt, also nicht lochfrei | von Hand: Mit mindestens 4 Achsen lassen sich `u` und `v` unabhängig bei fester Summe `S` wählen. `d = Σ (m_F − 1) ≥ B` über eine Orientierung. Das lineare System ist eindeutig lösbar, weil 2 mod `q` invertierbar ist | **B** |
| Teilzeugen Box (OOO, OAA, AAA, inaktiv) | lokal einzeln passend, global nicht gekoppelt | reproduziert | — |
| Reichweite | sonderwertabhängige OO-Projektionen und Mehrsummen-Regeln nicht erfasst | zutreffend | offen |

## Bewertung

Ein Gegenkonto ist nicht gefunden. Das Ergebnis besteht aus zwei weitere Architekturen, die unter M3P sicher scheitern. Beide Ausschlüsse sind eng an den jeweiligen Bauplan gebunden, aber sauber. Stand unter M3P: Kein Gegenkonto ist bekannt. Ausgeschlossen sind:
- das Dreibein (N5),
- das C-Konto (G3),
- jedes Konto mit dem lokalen Muster H2,
- die Box mit gemeinsamer Q-Regel,
- reine Summenregeln.

Das stützt die Vermutung, dass M3P mehr trägt als die Konstante 4. Ein Beweis ist das nicht.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-H-JA (08.12.2026)
branch: claude/tq-h-ja-abnahme-1208
result: kein M3P-Gegenkonto; Bauplan I (Box K^3 mit gemeinsamer Q-Regel) im OOA-Schnitt unmoeglich (B); Bauplan II (Ein-Summen-Regel) erzwingt d >= q^q oder keinen lochfreien Schnitt (B)
evidence: Handbeweise; Liefercode q = 9/15 zeichengleich reproduziert
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: sonderwertabhaengige OO-Projektionen, Mehrsummen-Regeln
deviations: kein eigener Code (Beweise elementar)
next: Strukturkatalog billiger Schnitte (Rechnung), dann Stabilitaet bis rho ~ 3/2 (Beweis)
```
