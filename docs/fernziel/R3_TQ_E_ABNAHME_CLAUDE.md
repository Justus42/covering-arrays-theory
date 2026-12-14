# Abnahme: Auftrag E (4-Schnitt-Kopplung am C-Konto), ChatGPT 08.12.2026

- **Lieferung** (unverändert): [`R3_TQ_M4_CHATGPT.md`](R3_TQ_M4_CHATGPT.md). Auftrag: [E](auftraege/AUFTRAG_R3_TQ_M4.md). Lesestand `f340a8e`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`r3r4_tq_e_abnahme.py`](../../scripts/fernziel/ideen/r3r4_tq_e_abnahme.py), Ausgabe [`ideen/r3r4_tq_e_abnahme.txt`](ideen/r3r4_tq_e_abnahme.txt). Die Konstruktion ist nach dem Text neu implementiert.

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| §1 OOOO | `S = R × T`: 18 ternäre „Doppelpaar“-Wörter mal innere Menge `T` mit Paarindex `(3r+1)/2` und vollen Dreierprojektionen. Jede 2-Ebene in `[q]^4` hat `q+1` Punkte und Projektionen `(2r, 2r)` | Rechnung `q = 9, 15, 21` (Fälle `r = 3` mit Baustein A5, `r = 5, 7` über `Z/r`): alle `6q²` Ebenen, `|S| = q²(q+1)`, 3-Schnitte `q(q+1)`. Baustein A4/A5 geprüft. Fall `9 | r` (Körper `F_{3^a}`) nur von Hand | **B** |
| §2.1 Paritätslemma | Enthält `f⁻¹(2)` eine volle Restklasse mod 3, ist kein aktiver OOOA-Schnitt realisierbar | von Hand: Nichtanker-Schnitte sind Diagonalen; jedes zulässige Tripel hat Restklassenmuster `{0,1,1}`, `{0,2,2}`, `{1,1,1}` oder `{2,2,2}`; `q` Nullen auf `q` Tripel erzwingen genau eine Null je Tripel; Zahl der Einsen gerade gegen `q` ungerade. Restklassenmuster für `q = 9, 15, 21` gerechnet | B |
| §2.2 | Intervallinstanz bei `q = 9`: unmöglich, ganzzahliges Zertifikat (E9) | 35 zulässige Tripel, Maximum 0, Summenschranke 42 > 0, alle sechs Paare zulässig; Budgets `M_uu ∈ [3,6]`, `M_uv ∈ [6,12]` von Hand | B (nur `q = 9`) |
| §2.3 OOAA | nur Teilkonstruktion; zwei Abweichungen benannt | gelesen | C |
| §2.4 OAAA | realisierbar, alle 20 Anker zugleich (`q > 80`) | gelesen, Greedy-Schranken plausibel; nicht selbst gerechnet | C+ |

## Einordnung

- **Der dichte Kern ist kein Hindernis.** Die OOOO-Konstruktion ist eine echte Menge in `[q]^4` mit genau den Flächenkennzahlen des C-Profils `P`, und das für jedes ungerade `q = 3r`. Ein lokales Verbot des dichten Profils über Kennzahlen ist damit ausgeschlossen.
- **M4 hängt an der Wahl von `f`.** C gibt nur die Häufigkeiten von `f` vor. Mit einer vollen Restklasse in `f⁻¹(2)` scheitert das C-Konto an M4. Für die Intervallinstanz ist die Frage bei großem `q` offen.
- **E ist teilweise überholt.** Seit F-1 ist das Dreibein das schärfste M3+-Gegenkonto, und es fällt schon unter der Kopplung der Projektionsmengen (N5). Der nächste Prüfstein ist deshalb die Kopplung der Projektionsmengen an den dichten Konten: Auftrag G.
- **Hinweis für G:** In `R × T` hängt die Projektionsmenge jeder 2-Ebene nur von den äußeren Symbolen der fixierten Koordinaten ab. Das ist ein Kandidat für eine global konsistente Zuordnung der Projektionsmengen.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-E (08.12.2026)
branch: claude/tq-f-fable-abnahme-1208
result: OOOO-Kern des C-Kontos als echte Menge in [q]^4 realisierbar, jedes ungerade q = 3r (B); Paritätslemma: C-Konto mit Restklasse in f^-1(2) scheitert an M4 (B); Intervallinstanz q = 9 unmöglich (B), groß offen; OOAA offen, OAAA C+
evidence: scripts/fernziel/ideen/r3r4_tq_e_abnahme.py; OOOO q = 9/15/21 alle Ebenen; Zertifikat E9; Restklassenmuster q = 9/15/21
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: Fall 9 | r nur von Hand; OAAA und OOAA nicht gerechnet
deviations: keine
next: Auftrag G (Projektionsmengen-Kopplung an den dichten Konten)
```
