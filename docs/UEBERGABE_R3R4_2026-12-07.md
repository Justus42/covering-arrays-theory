# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-07.md`)

Stand 07.12.2026, 22 Uhr, Claude (Opus, Prüfer/Orchestrator R1). Für einen neuen Chat, der R3/R4 übernimmt.
R1 wird im bisherigen Chat zu Ende geführt (Palomar-Prüfung läuft, danach Zenodo). Der neue Chat fasst R1 nicht an.

## 0. Auftrag und Haltung

- **Ziel von Justus:** zuerst weiter forschen und das Potenzial von R3/R4 ausreizen, **nicht** möglichst schnell einreichen.
  Einreichung (Manuskript, Lean, Palomar, Zenodo) erst, wenn die Forschung ausgereizt ist und Justus entscheidet.
- **Rolle:** Prüfer und Orchestrator. Lieferungen anderer Chats unabhängig abnehmen (nachrechnen, nicht nur lesen),
  Aufträge und Prompts für ChatGPT, Gemini, Lean-Sitzungen (Claude Code) und Prüfer-Chats schreiben, Branch + PR,
  Justus mergt. Entscheidungen gebündelt mit Pro und Kontra und eigener Empfehlung.
- **Haltung:** ehrlich, bescheiden, gründlich. Justus ist kein Mathematiker und prüft keine Beweise; Belegstufen
  (A Lean, B gegengelesen, C Herleitung) und Prüfer ≠ Autor sind deshalb tragend.
- **Rahmung:** R3/R4 als Arbeit über Vertex-Turán-Dichten von `q`-ären Würfeln, nicht vorrangig über Covering Arrays
  (Gegenlese ChatGPT 07.12.: `docs/manuskript/RAHMUNG_GEGENLESE_CHATGPT_2026-12-07.md`).

## 1. Regeln (aus Justus' Präferenzen und R1)

- Nichts nach außen (Palomar, Zenodo, arXiv, Issues, Mails) ohne Justus' Entscheidung. Keine direkten Commits auf
  `main`; Agenten legen keine Repos an. `verifiers/` read-only.
- Gemini-App-Prompts bei langen Aufgaben in Teilschritten mit OK (nicht für Deep Research: dort ein Prompt).
  Antigravity-Aufträge immer mit Modell (Gemini 4 Neon oder Hydrogen) und Reasoning-Stufe.
- Gemini Bridge kostet Guthaben: jede konkrete Anfrage (Modell, Dateien, Auftrag) vorher von Justus freigeben lassen.
- ChatGPT-Aufträge klein schneiden: ein Ziel, wenige Teilfragen, Abbruchregel.
- Token sparsam: Repo-Dateien nicht vollständig in den Chat holen, gezielt lesen; Rechnungen exakt (Fraction) im
  Kernel, nicht im Kopf.

## 2. Stand R3/R4

- **Tafel:** `docs/fernziel/FERNZIEL.md` §2 (R3: Zeilen 59–73, R4: 76–83), offene Fragen §3.
- **Kernergebnisse (Kurzform):**
  - R3 (`k = t + 2`, `t ≥ q`): `γ(q) = Θ(1/q)` entlang `q = s + 1` (`s` Primzahlpotenz) bzw. beschränkter Lücke;
    untere Schranke Symbolschnitt/B2 und Kreuzungen (`(1 − o(1))/q`), obere Schranke projektive Rang-Konstruktion
    (`(3s+1)/(s(s−1))`). Ordnung `Θ_r(q^{t−1})` für `k = t + r`: beide Schranken **A** (Lean,
    open-conjecture-targets #64). Turán-Korollar `π(q) = 1 − (1 + γ(q))/q²`.
  - R4 (`3 ≤ t ≤ q`, `k = q + 2`): obere Schranke aus der Rang-Konstruktion (RA1/RA2 und CAN-Schranke **A**, #62/#63);
    Konstruktionsgrenze der Rang-Klasse `Δ ≥ (q−1) q^{t−2}` **A** (#65). Untere Schranke für `t ≥ 4`: offen (§3 Nr. 4).
- **Manuskript:** `docs/manuskript/r3r4_manuskript.tex`, Fassung F4 (20 Seiten, angenommen,
  `MANUSKRIPT_R3R4_F4_GEGENLESE_CLAUDE.md`). Offen: T02, T03 (Lauf-ID eines grünen Laufs auf oct `main`), T04
  (Bibliografie-Primärprüfungen). T01 (Bush) erledigt. Notizen: `MANUSKRIPT_R3R4_NOTIZEN.md`.
- **Ansätze:** `docs/ANSAETZE.md` (R3-DIAG, K3D, TB-SDP geparkt; R3-OBEN, RANG-ALLGEMEIN erledigt),
  `docs/fernziel/IDEEN_FABLE.md` (+ Gegenlese).

## 3. Offene Forschungsfragen (Ausgangspunkt, nicht abschließend)

1. Konstante in `γ(q) = Θ(1/q)` bzw. `Θ_r(q^{t−1})` (Lücke `2(r+1) + O_r(1/q)`); `O(1/q)` für alle `q`
   (bisher nur C: `O(q^{−0,475})` über Primzahllücken); Ordnung bei `t = q`.
2. Über `1/q` hinaus: ein Kopplungssatz für schwere Flächen über 3D-Unterflächen (`η = o(q)`, K3D geparkt).
   Dieselbe Art Satz fehlt in R1 (schwere Zellen): ein Fortschritt hier könnte beide Reihen tragen.
3. Methodengrenze: nicht sättigende Profile mit Effizienz `cq`, `c < 1` (FERNZIEL R3 Zeile 71).
4. R4: überhaupt eine mit `q` wachsende untere Schranke für `t ≥ 4`? Rang-Konstruktionen brauchen
   `Δ ≥ (q−1)q^{t−2}`; ein Bau mit `Δ = o(q^{t−1})` müsste außerhalb der Klasse liegen.
5. Turán-Seite: was die Rahmung als Vertex-Turán-Problem an bekannten Methoden öffnet (Literatur WZF, Li–Hao;
   Gemini-Turán-Bericht `docs/fernziel/GEMINI_TURAN_2026-12-06.pdf`).

**Neue Ideen von Gemini und ChatGPT** liegen bei Justus. Erster Schritt: sammeln als
`docs/fernziel/IDEEN_R3R4_<Quelle>.md`, je Idee Ziel, Mechanismus, kleinster Prüffall, Abbruchregel; dann
gebündelt bewerten (Pro/Kontra, Aufwand, Chance) und Justus entscheiden lassen. Zeugenfilter wie in IDEEN_FABLE:
jede Idee zuerst an einem kleinen exakten Fall prüfen.

## 4. Lehren aus R1 (übernehmen)

- **Priorität früh prüfen**, nicht erst vor der Einreichung (Gardiner-Fall: ein öffentliches Repo vom 25.10.2026 war
  mit Lemma 2 zuerst). Neuheit immer als dokumentierten Negativbefund formulieren
  („our documented, non-exhaustive search did not identify …“).
- **Palomar:** ein Eintrag je Manuskript; nur eigene Ergebnisse registrieren (Herkunft `original` erfordert, dass
  keine registrierte Aussage eine fremde formalisiert, adaptiert oder neu beweist, §3.2/§3.3). Fremde Aussagen dürfen
  bewiesen im Repo stehen, aber außerhalb des Comparators. Beziehungen nie beschönigen; `other` in der note erklären.
- **Lean-Repo:** `Justus42/combinatorics-lean` trägt mehrere Projekte; R3/R4 bekäme einen eigenen Ordner.
  `bush-excess/` ist eingereicht und eingefroren: nicht anfassen.
- **Prüfkette:** Prüfer ≠ Autor; Red Teaming durch ChatGPT vor jeder Einreichung; Sprachprüfung billig über
  Gemini Bridge (nach Freigabe).
- **KI-Offenlegung:** keine KI-Mitautorschaft möglich; ausführliche, ehrliche Erklärung (Vorbild: R1-Manuskript
  „Declaration of AI use and verification“, `bush-excess/formalization.yaml`).

## 5. Erste Schritte im neuen Chat

1. Diese Übergabe, FERNZIEL §2–§3, `MANUSKRIPT_R3R4_NOTIZEN.md` und die Rahmungs-Gegenlese lesen.
2. Stand in höchstens 8 Zeilen bestätigen.
3. Die Ideen von Gemini und ChatGPT von Justus entgegennehmen und nach §3 sammeln und bewerten.
4. Einen Forschungsplan vorschlagen (Reihenfolge, wer was, Abbruchregeln), Entscheidungen gebündelt.
