# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-09.md`)

Stand 08.12.2026, 24 Uhr, Claude (Opus, Orchestrator-Chat R3/R4). Nachfolger von [`UEBERGABE_R3R4_2026-12-08.md`](UEBERGABE_R3R4_2026-12-08.md). Dort gilt §0 (Rolle, Arbeitsteilung, Abnahme, Technik) weiter. Seine §1–§3 sind durch diese Datei überholt.

## 0. Ergänzungen zu Rolle und Technik

- **Fable-Batches über die Gemini Bridge** (`ask_claude`, Modell `claude-fable-5-2`):
  - Nur nach ausdrücklicher Freigabe der konkreten Anfrage durch Justus abschicken. Die Sicherheitsprüfung kann den Aufruf trotzdem blockieren; dann Justus um erneute Bestätigung bitten, nichts umgehen.
  - Einstellungen: immer `batch: true` und `max_output_tokens: 128000`.
  - Läuft das Denken bis zur Grenze und es kommt kein Text, mit `continue_from` und „Liefere die Antwort.“ fortsetzen. Das ist ein neuer bezahlter Aufruf und braucht eine eigene Freigabe.
  - Eingabe: `prompt_file` und `files` aus dem Repo, `ref` = Commit-SHA.
  - Abholen: `batch_job` mit `save_to` unter `docs/fernziel/claude/`. `ref` muss dort ein Branch-Name sein; die Bridge legt den Branch an.
  - Kosten bisher etwa 1 bis 4 $ je Anfrage. Das Console-Guthaben verfällt etwa Ende Dezember.
- **Lesebasis vollständig angeben.** J1 hat die Konstante falsch eingeordnet, weil D in der Lesebasis fehlte.
- **Untergrenzen nie aufrunden** (Gegenlese L hat das bei mir beanstandet).
- **PR-Reihenfolge:** Justus mergt oft schnell. Vor jedem Nachschieben prüfen, ob der PR schon gemergt ist, sonst einen neuen PR öffnen. Bei Registerkonflikten den Zweig auf dem letzten offenen PR aufbauen oder `main` einmischen, kein Force-Push.
- **Rechenaufträge:** Claude Code arbeitet auf vorgegebenen `ccr-…`-Branches. Abnahme dann auf einem eigenen Zweig, der den PR enthält.

## 1. Stand `t = q`, `k = q + 2` (Einzelheiten: FERNZIEL Tafel, ANSAETZE `TQ-*`, THEOREMS §4)

**Untergrenzen für echte Arrays:**

| Schranke | Gültigkeit | Quelle |
|---|---|---|
| `Δ ≥ (3 − o(1)) q^{q−2}` | asymptotisch | M3, L4 |
| `Δ ≥ (3 + 10⁻⁷) q^{q−2}` | `q ≥ 2,5·10¹⁹` | D |
| **`Δ ≥ 3,0008 q^{q−2}`**, `3,0028` ab `10¹⁰` | `q ≥ 10⁸` | **Satz Q**, Fable, gegengelesen ([Abnahme](fernziel/R3_TQ_DICHOTOMIE_ABNAHME_CLAUDE.md), [L](fernziel/R3_TQ_GEGENLESE_Q_ABNAHME_CLAUDE.md)); Methodendecke ≈ 3,0075 |
| endlich `CAN ≥ 285 / 3372 / 49410` | `q = 4 / 5 / 6` | A3, M6, `ρ_q = 1` |

**Obergrenzen:**
- Eigene Rang-Konstruktionen (FERNZIEL): `Δ ≤ (3 + o(1)) q^{q−1}` für `q = s + 1`.
- Publiziert ist auf der Diagonale nur `Θ(q^q)`: CKRS und Bai mit `c ≤ q/2` ([Literatur-Abgleich](fernziel/DEEP_RESEARCH_CAN_DIAGONALE_ABGLEICH_CLAUDE.md)). Beide Richtungen sind also Kandidaten für Neuheit.

**Methodenleiter** (Relaxationen; alle Untergrenzen in ihnen gelten auch für echte Arrays):

| Kopplung | bewiesen | Grenze der Methode |
|---|---|---|
| M3 | 3 | 3 |
| M3+ (Flächenzahlen) | `3 + 10⁻⁷` | 4 (Dreibein) |
| M3P (Projektionsmengen) | wie M3+; bedingt 8 bei reiner Isolation (J2) | kein Gegenkonto bekannt |

Unter M3P sind ausgeschlossen:
- Dreibein (N5),
- C-Konto (G3; zweimal, auch über Satz T),
- F,
- alle isolierten Anker-Cluster bis `h = O(log q)` (I),
- Box, Summenregeln und ≤ 2 Formen (H-Ja, Satz T).

Offen bleiben nur Bauweisen mit verstreuten schweren Gittern.

**Werkzeuge:**
- Satz T: globales Trägerhindernis. Unzerlegt folgt er schon aus K4a (J1).
- H2: lokales Ankermuster.
- I1–I5 und K1–K3: Isolation und Geradenkapazität.
- Kirschenungleichung Q1.
- Katalog billiger 3-Schnitte (`q = 4, 5`).
- Messung an CA(340;4,6,4) und CA(4250;5,7,5): Echte Arrays haben keine isolierten schweren Flächen, sondern Blöcke.

## 2. Offene Fragen, nach Priorität

1. **Konstante weiter heben.** Satz Q stößt bei etwa 3,0075 an die Decke von D4 (`u ≤ 1/100`, Fehler `20/√q`). Nötig ist ein Stabilitätslemma für 3-Schnitte mit größerem `ε`-Bereich und kleinerem Fehler. Fable hält Q2 Fall b mit Faktor 4 statt 6 für machbar, das gäbe etwa 3,004 (Skizze). Eine kleine, gut abgrenzbare Aufgabe für ChatGPT.
2. **Schwelle senken.** `q₀ = 10⁸` stammt aus `20/√q < 1/100`. Ein besseres D3/D4 senkt `q₀`. Ziel wäre eine Konstante über 3 für mittlere `q`, die auch Tabellenzellen bewegt.
3. **Ordnung `ω(q^{q−2})`.** Die Daten sprechen dafür (Messung, Satz T K3: Schichten kosten `q^{q−1}`). Fehlender Satz: überschussgewichteter Strukturzwang für gemischte Konten (Lücke K, J2).
4. **Manuskript.** Satz Q ist der neue Hauptsatz der Diagonale. Justus entscheidet, wann die Forschung ausgereizt ist; dann Bestand sichern (Satz Q, A3/M6, Satz T, Methodenleiter, Obergrenze `O(q^{q−1})`).
5. **Vorgemerkt:** RANG-REPARATUR (ANSAETZE), Exaktlauf `CAN(4,6,3)` Teilziel `N = 99` oder `CAN(3,7,3)` (LUECKEN).

## 3. Laufendes

- Keine offenen Aufträge. Alle Lieferungen bis L sind abgenommen.
- Offen ist der PR dieser Übergabe; danach ist `main` vollständig.
- Böden: A3/M6 im Nachtrag zu `BODEN_ABGLEICH`. Das Issue an ca-tools kommt erst nach dem Manuskript, nichts nach außen ohne Freigabe.

## 4. Erste Schritte im neuen Chat

1. Repos klonen. Diese Datei, `STATUS.md`, `docs/ANSAETZE.md` (Zeile `TQ-PROJ`) und die Abnahme der Dichotomie lesen.
2. Justus in höchstens 8 Zeilen den Stand bestätigen und Frage 1 oder 2 als nächsten Auftrag vorschlagen, mit Begründung.
3. Erst nach seiner Freigabe Aufträge schreiben.
