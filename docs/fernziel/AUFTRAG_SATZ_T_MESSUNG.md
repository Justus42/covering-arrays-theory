# Auftrag (Claude Code): SATZ-T-MESSUNG – Satz T an den besten bekannten Arrays nachmessen

**Modell:** Claude Code, Opus. **Budget:** höchstens 2 h Sitzung, Rechenzeit unter 30 min. Ein Durchgang. **Art:** Messung an vorhandenen Arrays, keine Suche, keine neuen Beweise.

## Ziel (eines)

An den besten bekannten echten Arrays der Diagonale messen, wie viel Spielraum Satz T (Fable) und das Konto aus der 3-Schnitt-Methode (M3) dort lassen. Gemessen wird auch, welche Bauform ihre schweren Flächen haben. Das zeigt, ob Auftrag J1 (Satz T plus K4a) realistisch über die Konstante 3 kommen kann. Es zeigt auch, ob echte fast optimale Arrays die Bauweise mit isolierten schweren Flächen benutzen (Auftrag J2).

## Regeln

- Pflicht vor jeder Aktion: `AGENTS.md`, `STATUS.md` und `RULES.md` lesen.
- `verifiers/` strikt nur lesen. Vor dem Commit `sha256sum -c verifiers/SHA256SUMS` ausführen und `git diff main -- verifiers/` prüfen (muss leer sein).
- Eigener Branch, PR gegen `main`; Justus mergt.
- `STATUS.md` höchstens 4.000 Zeichen, RUN_LOG-Kurzzeile höchstens 300 Zeichen. Schlussbericht mit HANDOVER-Block nach `RULES.md` §5.
- Arrays aus ca-tools werden nur gelesen. Fremden Code aus ca-tools nicht ausführen. Jedes Array vor der Messung mit eigenem Code als `CA(N; t, t+2, q)` prüfen.

## Grundlagen

- `docs/fernziel/claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`: L0, L1, Satz T, K1–K3.
- Abnahme dazu: `docs/fernziel/R3_TQ_M3P_GEGENKONTO_FABLE_ABNAHME_CLAUDE.md`. Plausibilitätstest `scripts/fernziel/ideen/r3r4_tq_satz_t.py`.
- `docs/fernziel/R3_TQ_RHO_EXAKT.md`: `ρ`, `Z`, `T`, Identität (I).
- `docs/fernziel/katalog/KATALOG_BILLIG.md`: Flächentypen Singleton, Zweier, Pin, schwer.

## Arrays

Aus ca-tools (`table/ca_frame.csv`, Spalte `get_ref` bzw. die Dateien unter `table/arrays/`), jeweils die kleinste verfügbare Zeile:
- `CA(328 oder 340; 4, 6, 4)`. 328 ist eine abgeleitete Frame-Stufe; ist dafür keine Datei da, die kleinste vorhandene nehmen.
- `CA(N; 5, 7, 5)` mit `N` möglichst nahe 4250.
- Wenn klein genug: `CA(33; 3, 5, 3)` als Kontrollfall.

Gibt es eine Datei nicht, den Fall auslassen und das nennen.

## Messgrößen je Array

Die Zeilen werden als Menge `S ⊆ [q]^n` gelesen, `n = q + 2`. Mehrfache Zeilen zählen als Vielfachheit; Satz T wird auf die Menge angewandt. Das ist zu nennen.
1. `d = |S| − q^q`, `A` (Punkte mit allen `n` Geraden belegt), Typverteilung `t(p)`, `|A| − B`.
2. Satz T mit `𝒩^d = ∅`: linke Seite `(q−1) q^q`, rechte Seite `Σ_𝒩 a_F b_F`, Verhältnis. Dazu die beste Zerlegung `𝒩^d ⊔ 𝒩^l` nach einfacher Regel, etwa alle schweren Flächen in `𝒩^d`.
3. Flächentypen über alle `J·q^q` 2-Flächen: Anzahlen von Singleton, Zweier, Pin und schwer, Verteilung von `m_F` und `a_F b_F`.
4. Über alle `C(n,3)·q^{n−3}` 3-Schnitte: Verteilung von `k`, `ρ` und Profil-Familie wie im Katalog. Insbesondere: Wie viel des Überschusses tragen Schnitte vom Katalogtyp „ohne Zweier/Pin, isolierte schwere Fläche“? Wie viel tragen Schnitte mit dem H2-Muster?
5. Schwere Flächen: Liegen ihre Gitter vereinzelt, also mit Singleton-Ebenen durch die Zeugenpunkte (L1)? Oder liegen sie in Schichten (K3)?

## Gate 0

- K2 (`Σ x_i = 0` in `[q]^n`, `q = 3, 4`): Satz T wird mit Gleichheit erfüllt (Fable §6).
- Zufällige lochfreie Mengen `q = 3, 4`: keine Verletzung (wie im Plausibilitätstest).
- Array-Prüfung: Ein absichtlich beschädigtes Array (eine Zeile gelöscht) muss als nicht abdeckend erkannt werden.

## Lieferung

- `docs/fernziel/messung/SATZ_T_MESSUNG.md`: Tabellen je Array, kurze Einordnung „Spielraum von Satz T“ und „Bauform der schweren Flächen“, Gate 0, Pflichtfelder nach `AGENTS.md` §2.
- CSV der Rohzahlen je Array unter `docs/fernziel/messung/`.

**Abbruchregel.** Ist die Rechnung über alle 3-Schnitte bei `q = 5` zu teuer, nur Punkte 1–3 liefern und Punkt 4 an einer Stichprobe von 10.000 Schnitten (Seed angeben). Keine Deutung über die Messung hinaus.
