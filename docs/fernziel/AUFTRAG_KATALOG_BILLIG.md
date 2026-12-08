# Auftrag (Claude Code): KATALOG-BILLIG – billige lochfreie 3-Schnitte bis `ρ < 3/2`

**Modell:** Claude Code, Opus. **Budget:** höchstens 3 h Sitzung, Rechenzeit insgesamt höchstens 2 h. Ein Durchgang. **Art:** vollständige Aufzählung mit Klassifikation, keine neuen Beweise.

## Ziel (eines)

Für `q = 4` vollständig, für `q = 5` so weit wie möglich alle lochfreien `S ⊆ [q]^3` mit kleiner lokaler Quote `ρ(S)` bis auf Symmetrie auflisten. Anschließend nach den Flächentypen sortieren, die in den M3P-Hindernissen vorkommen. Die Frage dahinter lautet: Welche lokalen Bauformen haben billige Schnitte, und kommen die Bausteine des Lemmas H2 dort zwangsläufig vor? Der Katalog ist Datengrundlage für einen späteren Beweisauftrag „Stabilität bis `ρ ≈ 3/2`“.

## Regeln

- Pflicht vor jeder Aktion: `AGENTS.md`, `STATUS.md` und `RULES.md` lesen.
- `verifiers/` strikt nur lesen. Vor dem Commit `sha256sum -c verifiers/SHA256SUMS` ausführen und `git diff main -- verifiers/` prüfen (muss leer sein).
- Eigener Branch, PR gegen `main`; Justus mergt.
- `STATUS.md` höchstens 4.000 Zeichen, RUN_LOG-Kurzzeile höchstens 300 Zeichen. Schlussbericht mit HANDOVER-Block nach `RULES.md` §5.

## Grundlagen im Repo

- `docs/fernziel/R3_TQ_RHO_EXAKT.md` (A3) und `scripts/fernziel/rho_exakt/`: Definitionen von `ρ`, `Z`, `T`, Aufzähler `enum_skel` mit Schwelle `a/b`, Reduktionen R1–R3b.
- Abnahme A3 und `scripts/fernziel/ideen/rho_unabh.c`: unabhängiger Aufzähler ohne R3b. Er hat bei `q = 4` (`3/2`) und `q = 5` (`21/20`) dieselben Minima je `k` wie `enum_skel`.
- `docs/fernziel/R3_TQ_M3P_NEIN_CHATGPT.md` §1: Lemma H2 mit Zielfläche `(2, 2, 2)`, Pin-Fläche (`m = 2`, eine Projektionsgröße 1), Singleton-Wände.

## Vorgehen

1. **Aufzählung.** Alle lochfreien `S` mit `ρ(S) < a/b`:
   - `q = 4`: `a/b = 3/2` (R1 gibt `k ≤ 11`).
   - `q = 5`: zuerst `5/4`, dann in Schritten bis höchstens `3/2`, solange es ins Rechenbudget passt.
   - `enum_skel` oder `rho_unabh` darf erweitert werden, damit jede gefundene Menge ausgegeben wird, nicht nur Minima.
2. **Klassen.** Jede Menge unter der vollen Symmetriegruppe kanonisieren: Achsenpermutationen `S_3` und Wertpermutationen je Achse `S_q^3`. Die Reduktionen R3/R3b decken Bahnen nur einmal ab, deshalb wird erst nach der Kanonisierung gezählt.
3. **Merkmale je Klasse.**
   - `k` und `ρ` exakt, `Z` und `T`.
   - das Flächenprofil: Multimenge der `(m, a, b)` je Ebenenklasse.
   - die Zahl der Flächen je Typ, mit Anteil am Überschuss `k = Σ(m−1)/3`:
     - Singleton `(1,1,1)`,
     - Zweierfläche `(2,2,2)`,
     - Pin (`m = 2`, eine Projektionsgröße 1),
     - schwer (`m ≥ 3`).
   - Geradenlängen.
   - ob die Klasse in einer Ebenenklasse das Muster „Zweierfläche plus Pin plus Singleton-Wand“ lokal enthält. Das ist die 3-Schnitt-Spur von H2a–c, so weit sie in einem einzelnen Schnitt sichtbar ist.
4. **Zusammenfassung.**
   - Histogramm von `ρ`.
   - Profil-Familien mit Anzahl der Klassen.
   - die Kernfrage: **Gibt es billige Klassen (`ρ < 3/2`) ganz ohne Zweierflächen und Pins, also nur mit Singletons und schweren Flächen?** Wenn ja: Liste mit kleinstem `ρ`.
   - Vergleich `q = 4` mit `q = 5`: Welche Familien bleiben, welche verschwinden?

## Gate 0 (vor dem Hauptlauf)

- **Reproduktion:** Die Minima je `k` bei `q = 4` (`3/2`) und `q = 5` (`21/20`) müssen der Abnahme A3 entsprechen: `48/48`, `72/72`, `120/96`, `144/120`, `204/144` bzw. `105/105`, `144/140`.
- **Kanonisierung:** An 1.000 zufälligen Mengen muss die kanonische Form unter zufälliger Gruppenoperation gleich bleiben. Zwei Mengen aus verschiedenen Bahnen müssen verschieden bleiben (Negativkontrolle).
- **Merkmale:** Einmal an Hand geprüften Beispielen nachrechnen, etwa der `ρ = 1`-Menge bei `q = 4`, `k = 2`.

## Lieferung

- `docs/fernziel/katalog/KATALOG_BILLIG.md`: Ergebnis, Tabellen, Kernfrage, Gate 0, Pflichtfelder nach `AGENTS.md` §2.
- `docs/fernziel/katalog/katalog_q4.csv` und `katalog_q5.csv`: eine Zeile je Klasse mit allen Merkmalen und einem kanonischen Vertreter.

**Abbruchregel.** Ist `q = 5` nicht einmal bei `5/4` im Budget, nur `q = 4` liefern und die Laufzeitschätzung nennen. Keine Deutung über die Daten hinaus. Kleine `q` sind weit vom asymptotischen Bereich entfernt; das ist im Bericht zu sagen.
