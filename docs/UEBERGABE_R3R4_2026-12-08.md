# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-08.md`)

Stand 08.12.2026 abends, Claude (Opus, Orchestrator-Chat R3/R4). Nachfolger von [`UEBERGABE_R3R4_2026-12-07.md`](UEBERGABE_R3R4_2026-12-07.md); dort §0, §1 und §4 gelten weiter.

## 0. Rolle und Haltung

- Du bist **Prüfer und Orchestrator** für R3/R4. Repos: `Justus42/covering-arrays-theory` (Arbeit über Branch und PR, Justus mergt) und `Justus42/open-conjecture-targets` (nur lesen).
- **Ziel von Justus:** keine schnelle Einreichung, sondern hochqualitative, gut geprüfte Forschung an den Grenzen. Wann eine Runde die letzte ist, entscheidet Justus. Die nächste Einreichung gehört einem anderen Projekt (N2M). R1 ist publiziert (Zenodo 10.5281/zenodo.24971487).
- **Arbeitsteilung:**
  - Theorie an ChatGPT: kleine Aufträge mit einem Ziel, wenigen Teilfragen und Abbruchregel. Es hat sich bewährt, zwei unabhängige Aufträge parallel in getrennten Chats laufen zu lassen.
  - Rechnung an Claude Code (Opus).
  - Literatur an Gemini Deep Research (ein Prompt).
  - Antigravity hat kaum Kapazität.
  - Du schreibst Aufträge als Datei unter `docs/fernziel/AUFTRAG_*.md` und gibst Justus einen kurzen Kopierprompt.
- **Abnahme:** Prüfer ≠ Autor. Jeden Beweisschritt selbst nachrechnen und jede Lieferung mit **eigenem Code** prüfen (Compute-Tool, Skripte unter `scripts/fernziel/ideen/`, Ausgaben unter `docs/fernziel/ideen/`). Dann Abnahmedokument mit Urteilstabelle und HANDOVER, Tafel (`FERNZIEL.md`), `docs/ANSAETZE.md`, RUN_LOG-Kurzzeile (≤ 300 Zeichen), `STATUS.md` (≤ 4.000 Zeichen), PR.
- **Technik:** PR anlegen per `gh api repos/Justus42/covering-arrays-theory/pulls -f title=… -f head=… -f base=main -F body=@datei` (GraphQL gesperrt). Lokale ca-tools-Kopie: `/home/claude/ext/ca-tools` (Stand `ef9c21c`, Arrays unter `table/arrays/`).
- **Eigene Fehler offen benennen.** Am 08.12. waren zwei Aufträge falsch zugeschnitten: falscher Exponent und eine zu weite Klasse. Vor dem Versand die Folgerungskette selbst durchrechnen.

## 1. Stand R3/R4 (Kurzfassung; Einzelheiten in FERNZIEL und ANSAETZE)

**Hauptaussage unverändert:** Für `q = s + 1` gilt `Δ(t, t+2, q) = Θ(q^{t−1})`. Die Konstante liegt zwischen `121/120` und 3.

**Rang-Klasse: ausgereizt.**
- K4 (Untergrenze 2) und RS-RATIONAL/-GERADE (Obergrenze 2) für `t ≤ q − 2`.
- Elliptische Codes liegen bei mindestens 3,47.
- Lift-Bauart: kein Weg (Ordnung `q^q` bei Primzahlen).
- Die Konstante 2 ist für allgemeine Arrays schon durch gieriges Augmentieren (CKRS Gl. (5)) bekannt.

**Färbungen: geparkt.**
- `p(3) = 5` und `p(q) ≤ q² − q` sind bewiesen (B).
- Nützlich wären Färbungen erst ab `p(q) ≥ q² − 3q`; die beste bekannte liegt bei etwa `q²/2`.

**Diagonale `t = q` (Hauptfront seit 08.12.):**

| Klasse | Untergrenze `Δ(q, q+2, q)` | Status | Quelle |
|---|---|---|---|
| alle Arrays | `(2√10 − 4 − o(1)) q^{q−2}`, endlich ab `q = 3` (`q = 5`: 190, `q = 6`: 2124, `q = 7`: 29037) | B | [3D-Reichweite](fernziel/R3_TQ_3D_REICHWEITE_ABNAHME_CLAUDE.md) |
| flache Arrays (`m_F ≤ C`) | `(2/C + o(1)) q^{q−1}` | B | [TQ-UNTEN](fernziel/R3_TQ_UNTEN_ABNAHME_CLAUDE.md) |
| schwere Flächen in `O(q)` Orientierungen | `Ω(q^{q−1})` | B | [Kopplung](fernziel/R3_TQ_KOPPLUNG_ABNAHME_CLAUDE.md) |
| alle Mehrfachflächen volle Permutationen | genau `(q−1) q^q` | B | [Konstante/Ordnung](fernziel/R3_TQ_KONSTANTE_ORDNUNG_ABNAHME_CLAUDE.md) |
| obere Schranke | Rang-Bau `≈ 3 q^{q−1}`; Tabelle `q = 4, 5`: 1,3 bzw. 1,8 `q^{q−1}` | – | – |

**Werkzeuge der Diagonale:**
- Exaktes Konto K4a: `(qJ+q+1)d + qE = (q−1)B + H_0 + qP_1 + Z + G`.
- Lokale 3-Schnitt-Lemmata R1–R3 (offene Zweikantenwege, binäre Markierung).
- Exakte Gewichtung `Σ_S T̃_S = qG`.
- Wiederholungsidentität R6.

**Hindernisse (Methodengrenzen):**
- Satz H: Jedes Argument muss alle Orientierungen nutzen und leere Flächen hoch bepreisen.
- Fraktionale Relaxierungen enden bei B2.
- Rein additive 3-Schnitt-Methoden enden bei `c ≤ 4` (C+; Scheinkonto aus Muster `S_1`).
- Der Paritätszeuge `Σ x_i = 0` zeigt: Ein Beweis muss den kleinen Überschuss selbst benutzen.

## 2. Offene Fragen, nach Priorität

1. **Ordnung auf der Diagonale.** Gesucht ist `Δ(q, q+2, q) = ω(q^{q−2})`. Nötig ist eine Kopplung über mehrere überlappende 3-Schnitte (gemeinsame Realisierbarkeit). Ansatzpunkte:
   - Das Scheinkonto aus R9 benutzt Zweierflächen in Geradenlage, also wiederholte Koordinatengeraden. Eine globale Seltenheitsaussage dafür bei kleinem `d` würde es ausschließen.
   - Starrheit O1 quantitativ machen.
2. **Konstante:** Das Intervall `0,32 ≤ c* ≤ 4` für die Methode verengen. Das ist billiger und sicherer als Frage 1.
3. **Brückentest R1** (erst nach Frage 1 oder 2): Verletzt der `q^{3/2}`-Relaxierungszeuge aus R1 (`data/r1_satz_c_zeugen.csv`) die lokalen 3-Schnitt-Bedingungen? Wenn nein, wird „R1 über 3/2“ geparkt. Quelle: [`IDEEN_R1_EXPONENT_UND_BODEN_2026-12-08.md`](fernziel/IDEEN_R1_EXPONENT_UND_BODEN_2026-12-08.md) §2.
4. **Übertrag auf `t > q`:** Gilt R7 sinngemäß für `n = t + 2 > q + 2`? Der Schritt `L_q ≥ n/q` gilt bis etwa `n ≤ 2q + 2`. Das gäbe weitere Tabellenzellen, etwa `(5,7,4)`, `(6,8,4)` und `(6,8,5)`.
5. Literatur für `t = q` (Vertex-Turán, Stabilität im `q`-ären Würfel) wurde bisher nicht gezielt gesucht. Ein Gemini-Auftrag wäre möglich.

## 3. Laufendes und Termine

- **Böden:** [`BODEN_ABGLEICH`](fernziel/boden/BODEN_ABGLEICH.md) (PR #265, gemergt). 18 direkte Verbesserungen gegen ca-tools `ea7b0e2`. Neu seit dem Abgleich: `CAN(5,7,5) ≥ 3315` und `CAN(6,8,6) ≥ 48780` aus R7 (B). Vor dem Issue mit einem Befehl neu rechnen und R7 ergänzen.
- **ca-tools-Issue:** gebündelt (R1 + R2/R3), erst nach Veröffentlichung des R3/R4-Manuskripts. Nichts nach außen ohne Freigabe von Justus.
- **Manuskript R3/R4 (F5):** ruht, bis Justus die Forschung für ausgereizt erklärt. Kandidaten:
  - Hauptaussage `Θ(1/q)`;
  - Klassensatz (K4 + RS) als Methodengrenze;
  - Diagonalsätze von heute;
  - Satz H und M3-Grenze als Hindernisse;
  - `p(3) = 5`, `p(q) ≤ q² − q`.
- **Vor jeder Formulierung nach außen** (siehe Abnahme §2.2a): CKRS Gl. (5) zitieren, Berlekamp–Welch einordnen, Dür 1991a und Colbourn 2014a im Volltext lesen.

## 4. Erste Schritte im neuen Chat

1. Repos klonen und diese Datei, `STATUS.md`, `docs/ANSAETZE.md` sowie die Abnahme der 3D-Reichweite lesen.
2. Justus in höchstens 8 Zeilen den Stand bestätigen und Frage 1 oder 2 als nächsten ChatGPT-Auftrag vorschlagen, mit Begründung.
3. Erst nach seiner Freigabe Aufträge schreiben.
