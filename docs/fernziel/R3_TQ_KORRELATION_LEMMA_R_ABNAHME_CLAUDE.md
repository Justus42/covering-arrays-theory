# Abnahme: KORRELATION-MESSUNG (Claude Code, PR #308) und Restgegenlese Lemma R (ChatGPT) — 09.12.2026

- **Prüfer:** Claude (Orchestrator), nicht Autor.
- **Prüfung:**
  - Messung mit eigenem, unabhängig geschriebenem Code an denselben Arrays (ca-tools @ `0030f9b`): [`abnahme_korrelation_check.py`](../../scripts/fernziel/ideen/abnahme_korrelation_check.py), Ausgabe [`ideen/ABNAHME_KORRELATION_AUSGABE.txt`](ideen/ABNAHME_KORRELATION_AUSGABE.txt).
  - Gegenlese gegen meine Handprüfung von Lemma R ([Abnahme Satz E](R3_TQ_SATZ_E_ABNAHME_CLAUDE.md)).
  - Liefercode nicht ausgeführt.

## 1. KORRELATION-MESSUNG ([Bericht](messung/KORRELATION_MESSUNG.md))

| Messgröße | Lieferung | Eigene Rechnung | Status |
|---|---|---|---|
| `η_ε` (`ε = 1/4, 1/3, 1/2`) | `103/105`, `289/315`, `163/252` (`q = 4`); `187/189`, `157/189`, `22/189` (`q = 5`) | gleich | **B** |
| K2 (a), (b), (c) | z. B. `q = 5`, `ε = 1/3`: 1,961 / 1,308 / 1,499; H: 0,565 / 0,288 / 1,965 | alle vier Klassen beider Arrays gleich (3 Stellen) | **B** |
| K3 Budget `nd − P₁`, `Σ D_F` | 15; 28 / 10 / 4 (`q = 4`); 0 (`q = 5`) | gleich | **B** |
| K4 Hochtyp-Zellen | 2 116 / 9 750 | gleich | **B** |

**Abweichung:** `STATUS.md` hatte schon vorher mehr als 4.000 Zeichen. Claude Code hat die durch Satz O überholten Zeilen zu Q und N gestrichen. Das ist angemessen.

**Einordnung:**
- Fables erster Überschlag hätte für ein Array mit `d = Θ(q^{q−2})` eine Anreicherung der Überschusszellen in den Außenzonen wertvoller Flächen um etwa den Faktor `q` verlangt. Gemessen ist der Quotient (c) nur 1,06 bis 1,5, bei schweren Flächen 1,0 bzw. 2,0.
- Das ist **kein Befund gegen Lemma Z.** Die gemessenen Arrays haben `d = Θ(q^{q−1})` und brauchen diese Korrelation gar nicht. Lemma Z handelt von hypothetischen Arrays mit `d = O(q^{q−2})`.
- Bei `ε = 1/2` fällt der Anteil `η` von 0,65 auf 0,12, bei kleineren `ε` bleibt er nahe 1. Aus zwei Punkten folgt kein Trend.
- Die Messung kalibriert die bekannten Bauarten, sie entscheidet nichts.

## 2. Restgegenlese Lemma R ([Lieferung](R3_TQ_GEGENLESE_LEMMA_R_CHATGPT.md), SHA-256 `df9de0070a114a4c…`)

| Prüfpunkt | Urteil ChatGPT | Mein Abgleich |
|---|---|---|
| 1 Schritt 1 | korrekt, mit Präzisierung: „wertvoll“ nur für Nichtsingletons (sonst wäre jeder Singleton `0 ≥ 0` wertvoll) | gleich; Präzisierung übernommen |
| 2 Schritte 2–4 | korrekt bei festem `ε`; explizite Fehlerterme `O(1/(Cq) + 1/q²)` | gleich |
| 3 Äquivalenz | korrekt in beiden Richtungen; **`ω ⇒ Z` gilt nur, weil Z dann leer wird**. Der Gehalt liegt in `Z ⇒ ω`: Eine Gegenfolge zu `ω` muss festen Überschussanteil auf wertvollen Flächen tragen | gleich; die Einordnung „engste bekannte Form“ bleibt richtig |
| 4 Naben | korrekt (`Jd ≤ Σ m_F ≤ 2Jd`, Markov, Alternative als Dichotomie mit mindestens einem Zweig) | gleich |
| 5 Abgrenzung zu Lemma L | in der beschriebenen Reichweite richtig | gleich |

Die Prüfung ist von einer anderen Modellfamilie und gründlich. Sie hat zwei eigene Testmengen konstruiert, eine mit einer wertvollen Fläche und eine mit einer isolierten Nicht-Nabe. **Lemma R steht damit als B in THEOREMS**, mit der Nichtsingleton-Präzisierung.

## HANDOVER

```
HANDOVER
run: ABNAHME-KORRELATION-LEMMA-R (09.12.2026)
branch: claude/abnahme-korrelation-r-1209 (enthaelt PR #308, auf aktuellem main zusammengefuehrt)
result: KORRELATION-MESSUNG B (alle Kernzahlen gleich), keine Entscheidung ueber Lemma Z (Arrays d = Theta(q^{q-1})); Lemma R von ChatGPT gegengelesen, B in THEOREMS
evidence: eigener Code abnahme_korrelation_check.py; Gegenlese R mit eigenen Testmengen
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: Liefercode nicht ausgefuehrt
deviations: PR #308 auf veraltetem main; hier zusammengefuehrt (Konflikte RUN_LOG/ANSAETZE)
next: Ideenrunde Korrelationen (zweite Ordnung) mit Fable, ChatGPT, ggf. Neon
```
