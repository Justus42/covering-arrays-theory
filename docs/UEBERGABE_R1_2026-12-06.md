# Übergabe an den R1-Chat (`docs/UEBERGABE_R1_2026-12-06.md`)

**Stand:** 06.12.2026 abends, geschrieben von Claude (Opus), bisher Prüfer und Orchestrator des Fernziels Δ. **Rolle des neuen Chats:** Prüfer und Orchestrator mit Fokus R1. Arbeitet im Repo `Justus42/covering-arrays-theory` (Branch + PR, Justus merged); `Justus42/open-conjecture-targets` (Lean) nur lesen.

## 0. Lesen, bevor du etwas tust

1. `AGENTS.md`, `RULES.md` (§7 Lean-Aufträge), `STATUS.md`, [`fernziel/FERNZIEL.md`](fernziel/FERNZIEL.md) §1–§3 (Tafel, Zeilen R1).
2. R1-Mathematik: [`R1_CKRS_UNGERADE_SEKANTEN.md`](fernziel/R1_CKRS_UNGERADE_SEKANTEN.md) (Gerüst, Paritätslemma), [`R1_KOPPLUNG_SUPERLINEAR.md`](fernziel/R1_KOPPLUNG_SUPERLINEAR.md) (K1–K3, Kopplung (4.1)), [`R1_EXPONENT_32_CHATGPT.md`](fernziel/R1_EXPONENT_32_CHATGPT.md) mit [Gegenlese](fernziel/R1_EXPONENT_32_GEGENLESE_CLAUDE.md) (K4, (M7), fraktionaler Zeuge §1.1, Grenzwertform §5.4), [`R1_LOKALE_PARITAET_GRENZE.md`](fernziel/R1_LOKALE_PARITAET_GRENZE.md) (warum 3/2 die Decke der Methode ist), [`R1_OBEN.md`](fernziel/R1_OBEN.md) mit Gegenlese (Obergrenze `≈ q²`).
3. Lean: [`K4_LEAN_ABNAHME_CLAUDE.md`](fernziel/K4_LEAN_ABNAHME_CLAUDE.md), [`K3_STUFE_C_LEAN_ABNAHME_CLAUDE.md`](fernziel/K3_STUFE_C_LEAN_ABNAHME_CLAUDE.md), [`F3_UND_GATE_ABNAHME_CLAUDE.md`](fernziel/F3_UND_GATE_ABNAHME_CLAUDE.md) (Axiom-Gate).
4. Neuheit: [`NEUHEIT_ABNAHME_CLAUDE.md`](fernziel/NEUHEIT_ABNAHME_CLAUDE.md); ein R1-spezifischer Abgleich fehlt.
5. Weitere `R1_*`-Dateien (C bis G, PAARMINIMAL) nur bei Bedarf.

## 1. Stand R1 (Stärke 3, `k = q + 2`, `q` ungerade)

- Untergrenze `Δ > q^{3/2}/3` für ungerades `q ≥ 101` (K4-fin) und (M7): **A** (oct #69, Lauf 32). K3 (`q^{7/5}`) A (oct #66–#68). Asymptotische Konstante `0,3879` B. Vorher in der Literatur: `Δ ≥ 12` (CKRS 2010).
- Methodendecke: Mit Ein- bis Drei-Spalten-Information geht nicht mehr als `q^{3/2}` (fraktionaler Zeuge `d ≈ 4q^{3/2}`). Obergrenze `≈ q²`. Lücke: Exponent 3/2 gegen 2.

## 2. Entscheidungen von Justus (06.12.)

- R1 bekommt ein eigenes Manuskript; die Ressourcen werden bei R1 gebündelt. Vor der Einreichung immer fragen: besser, eleganter, relevanter?
- Eine Runde mit den fünf Punkten aus §3, danach entscheidet **Justus**, ob R1 einreichungsbereit ist.
- R3/R4 läuft nebenher mit minimalem Aufwand (§4).

## 3. Die Runde (Aufträge noch zu schreiben, je eine Datei `fernziel/AUFTRAG_R1_*.md`)

1. **Tabelle kleiner `q`:** beste untere Schranke aus allen bewiesenen R1-Ungleichungen für jedes ungerade `q` von 7 bis etwa 101, gegen die ca-tools-Tabelle (dort bisher 12). Ausführung: Claude Code oder Fable, Code im Repo, Positivkontrolle. Relevanz: sofort sichtbar für die Gemeinde.
2. **Fernschuss, billiger Vorab-Test:** Überlebt der fraktionale Zeuge aus R1_EXPONENT_32 §1.1 die Bedingungen auf **vier** Spalten? Wenn ja: Weg tot, nach einem Durchgang bekannt. Wenn nein: Ansatz für mehr als 3/2. Ausführung: Fable, mit Gegenlese.
3. **Eleganz:** kürzerer Beweis von K4, direkt zur Mittelung statt über K1–K3. Ausführung: ChatGPT, Gegenlese durch dich.
4. **Reichweite:** Übertragung per Symbolschnitt auf größere Stärken (`Δ ≥ q^{t−3/2}/3` auf der Diagonale `k = q + t − 1`); prüfen, ob das sauber folgt. Klein, kann in Punkt 3 mit.
5. **Neuheitsabgleich R1:** Ball–Csajbók, Balister–Bollobás–Füredi–Thompson, Paritäts-/MDS-Literatur, neuere CA-Untergrenzen. Ausführung: Gemini Deep Research oder ChatGPT, Volltexte durch dich gegenlesen.

Regel: eine Runde, je Punkt ein Durchgang. Danach Bericht an Justus. Er entscheidet über Manuskript und Einreichung.

## 4. R3/R4 nebenher

- F3 angenommen. Offen: T01 (Bush-PDF hat Justus, Einarbeitung per ChatGPT als Diff gegen F3, Blob von `bc71091b…`), T03 (nach Merge oct #70 ein grüner Lauf auf `main`, Lauf-ID ins Manuskript), T02/T04 klein.
- Vorschlag an Justus, noch nicht entschieden: die Arbeit stärker als Turán-Ergebnis rahmen. `γ(q) = Θ(1/q)` entlang `q = s + 1` (unten `(q−1)/(2q²−q+1)`, Theorem B; oben `(3+o(1))/q`) ist die stärkste Schlagzeile des Pakets.

## 5. Arbeitsweise

- Justus: Arzt, kein Mathematiker; du, kurz, Ergebnis zuerst, Widerspruch statt Bestätigung, Unbelegtes kennzeichnen. Muss Tokens sparen.
- Belegarten A (Lean), B (gegengelesen), C (Behauptung). Entwickler ≠ Abnehmer.
- ChatGPT-Lieferungen kommen oft nicht als Download an: Diff in einem Codeblock anfordern, Prüfsumme vergleichen.
- Kostenpflichtige Anfragen über die Gemini Bridge nur nach ausdrücklicher Freigabe der konkreten Anfrage.
