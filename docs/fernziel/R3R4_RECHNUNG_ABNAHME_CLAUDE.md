# Abnahme R3R4-RECHNUNG (PR #247) (`docs/fernziel/R3R4_RECHNUNG_ABNAHME_CLAUDE.md`)

- **Datum:** 08.12.2026. Abnehmer: Claude (Orchestrator R3/R4). Entwickler: Claude Code (Opus), Branch `claude/peaceful-einstein-2mlvu7`, Commit `03317c3`. Gegenstand: [`R3R4_RECHNUNG.md`](R3R4_RECHNUNG.md), Auftrag [`AUFTRAG_R3R4_RECHNUNG.md`](auftraege/AUFTRAG_R3R4_RECHNUNG.md).
- **Verfahren:** Bericht gelesen; die drei tragenden Befunde mit eigenem Code nachgerechnet ([`r3r4_abnahme_247.py`](../../scripts/fernziel/ideen/r3r4_abnahme_247.py), Ausgabe [`ideen/r3r4_abnahme_247.txt`](ideen/r3r4_abnahme_247.txt), 2 s). Die DRAT-Beweise und die Gruppensuche selbst wurden nicht wiederholt.

## 1. Urteil: angenommen

| Befund | Prüfung der Abnahme | Beleg |
|---|---|---|
| `SL(2,3)`, `q = 7`, `M = 24`: `S·b·S = G` für alle `b` | eigene Matrizen über `F_3` und die abgelegte Multiplikationstafel: 0 Verstöße; Wortmodell bis `k = 4` mit eigener Familienerzeugung (235 Familien): 0 Verstöße; alle 24 Farbklassen auf `[7]^5` sind `CA` der Stärke 3; kleinste Klasse per Faltung 670, 4.811, 34.041, 1.678.940 (`n = 5, 6, 7, 9`), wie im Bericht | **B**: `CAN(t, t+2, 7) ≤ ⌊7^{t+2}/24⌋`, `γ(7) ≤ 25/24` |
| `M_5(3) = M_6(3) = 5` | eigene Familien, eigene Wert-Präzedenz, CaDiCaL: `(3,5,6)` und `(3,6,6)` unlösbar, `(3,4,6)` und `(3,5,5)` lösbar | DRAT (Entwickler, 4 Wege) plus dritte Kodierung; `p(3) = 5` nur unter K3 (C) |
| B2: beste Arrays | zwei abgelegte `T` nachgezählt: 466 (`s = 3`, `n = 6`) und 1.809 (`s = 2`, `n = 8`); beide über der Klassengrenze K4 (352, 1.053) | Rechnung |
| Symmetriebrechung `vp`, `vpl` | Begründungen gelesen, schlüssig; die Befunde für `q = 3` hängen nicht an `vpl` | – |
| Gruppensuche „vollständig bis Ordnung 60“ | Zahl der Gruppen (312) stimmt; Suche nicht wiederholt | C (Vollständigkeit) |

Formales: `STATUS.md` 3.998 Zeichen, Kurzzeilen `≤ 300` Zeichen, `verifiers/` unverändert. PR #247 war nach dem Merge von #246 nicht mehr konfliktfrei (`STATUS.md`, `docs/ANSAETZE.md`, `docs/RUN_LOG.md`); dieser Branch enthält #247 unverändert, den Merge von `main` mit aufgelösten Konflikten und die Abnahme.

## 2. Einordnung

- **`q = 7`:** erste Schranke aus einer nicht abelschen Gruppe; für dieses eine Alphabet die beste bekannte obere Schranke für `γ` (vorher `4/3`). `q = 7` ist zugleich das kleinste `q`, für das `q − 1` keine Primzahlpotenz ist. Tabellenrelevanz: keine (für `t < 7` gibt es OAs; `t ≥ 7` steht nicht in der Tabelle).
- **Kein Schritt zu „alle Alphabete“:** `M/q²` der besten Färbungen liegt für `q = 3…7` bei 0,49–0,56. Keine Gruppe der Ordnung `≤ 60` übertrifft die abelsche Grenze `q(q+1)/2`; `SL(2,3)` schlägt nur die beste zyklische Summenfaser (24 gegen 21, Grenze 28). Bei `q = 3` ist im Wortmodell mehr als 5 ausgeschlossen. Nach der Regel für negative Befunde ist das ein Befund für diese `q`, keine Methodengrenze; zusammen mit der binären Trennung aus der Literatur (Abgleich §1, Frage 2) spricht aber nichts dafür, dass Färbungen `q² − Cq` erreichen.
- **Teil B:** Außerhalb des RS-Bereichs (`n > s + 1`) liegt der Gewinn unter `S_min` bei 0,19–0,42 Einheiten `q^{t−1}`, in den vier Zellen `n ≥ 7` bei 0,19–0,25; im RS-Bereich ist es eine volle Einheit (0,8 bei `q = 5`). Die Zellen sind zu klein (`q ≤ 5`), um die Konstante für `t ≥ q` zu entscheiden.
- **Abweichungen des Entwicklers** (offene SAT-Fälle, kein DRAT bei Kissat, Wortumkehr ungenutzt, Automaten nicht gerechnet): begründet und folgenlos für die angenommenen Befunde.

## 3. Was offen bleibt

K3 (Ramsey-Reduktion) und das Gruppenlemma sind von Claude formuliert und von Claude Code mitgeprüft, aber von keinem fremden Modell gelesen. Davon hängen nur die negativen Aussagen ab (`p(3) = 5`); die Schranke für `q = 7` braucht nur die einfache Richtung.

## 4. Entscheidungen (Justus)

1. **Gegenlese K3 und Gruppenlemma** durch ChatGPT (klein). Empfehlung: ja.
2. **`q = 4, 5` nachsetzen** (obere Schranken per Cube-and-Conquer). Empfehlung: nein; teuer (Beweise im GB-Bereich), und ein Ergebnis für zwei kleine `q` ändert die Einschätzung nicht.
3. **Gruppen jenseits Ordnung 60, `q ≥ 8`** (heuristische Suche in `SL(2,5)`, `PSL(2,7)`, `AGL(1,q)` u. a.). Empfehlung: zurückstellen; die Frage, ob nicht abelsche Gruppen `q²/2` übertreffen können, gehört zuerst als Theoriefrage in P5.
4. **P5 (Ideenauftrag `t = q`, alle `q`) jetzt starten**, mit den Befunden von heute als Eingabe (Klassengrenze 2, `p(3) = 5`, Literatur zu Polynommethode und Färbungen). Empfehlung: ja. Offen: in welchem Modell.

**Entscheidung Justus (08.12.2026):** Nr. 1 ja ([`AUFTRAG_R3_K3_GEGENLESE.md`](auftraege/AUFTRAG_R3_K3_GEGENLESE.md)); Nr. 2 nein; Nr. 3 zurückgestellt, als Theoriefrage in P5; Nr. 4 ja, Ausführung Claude Code ([`AUFTRAG_IDEEN_R3R4_FERN.md`](auftraege/AUFTRAG_IDEEN_R3R4_FERN.md)).

```
HANDOVER
branch: claude/abnahme-247-1208   commit: siehe PR
target: Abnahme PR #247 (R3R4-RECHNUNG); keine Zielzelle
live_record: entfällt
run_log (letzte 3): R3R4-KLASSE-B1 | R3R4-KLASSE-B2 | ABNAHME-247
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3; git diff main -- verifiers/ leer
files: 4 neu / 5 geaendert (STATUS.md, ANSAETZE.md, RUN_LOG.md, FERNZIEL.md, GEMINI_R3R4_LITERATUR_ABGLEICH_CLAUDE.md) / geschuetzte Pfade: leer
deviations: DRAT-Beweise und Gruppensuche nicht wiederholt; Wortmodell nur bis k = 4 nachgerechnet (Entwickler: k = 6)
unverified: K3, Gruppenlemma (C); Vollstaendigkeit der Gruppensuche (C); Nachtrag RH (Websuche, nicht begutachtet)
repro: python3 scripts/fernziel/ideen/r3r4_abnahme_247.py <Verzeichnis mit q7_24_3.json und zwei .T-Dateien aus docs/fernziel/r3r4/>
decision_question: §4 Nr. 1–4
```
