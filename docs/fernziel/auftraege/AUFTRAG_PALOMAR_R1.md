# Auftrag PALOMAR-R1: R1-Lean-Kern für Palomar (`docs/fernziel/AUFTRAG_PALOMAR_R1.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: Stufe 0 und 1 Claude Code im Lean-Chat (Opus, hoch), Stufe 2 ein **eigener** Prüfer-Chat, der an Stufe 0–1 nicht beteiligt war. Branch + PR, Justus merged. Nichts geht nach außen (Protokoll §9): Die Einreichung bei Palomar macht Justus.
- Ziel: ein schlankes, öffentliches Lean-Repo mit dem R1-Kern, das Palomars Regeln erfüllt (RULES §7: „eigenes, schlankes Lean-Repo erst zur Veröffentlichung“), mit Prüfung nach Protokoll §5.
- Inhalt (Aussagen unverändert aus `Justus42/open-conjecture-targets` @ `main` nach PR #73, `ziele/can-464/lean/Can464/`):

| Manuskript (F2, PR #236) | Lean-Aussage | Datei heute |
|---|---|---|
| Lemma 1 (Parität und Kopplung) | `ParityLemma`, `CouplingBound` | `K3CouplingChallenge.lean` |
| Satz A, endlich ab `q ≥ 81` | `K4FinBound81` | `K4RestChallenge.lean` |
| Satz A, Grenzwert (wurzelfrei) | `K4LimitBound` | `K4RestChallenge.lean` |
| Korollar B | `K4Corollary` | `K4RestChallenge.lean` |
| Lemma 2 (Gardiner), Satz D, Zusatz | `TriplesLemma`, `SatzDUnconditional`, `SatzDNoPlaneUnconditional` | `DSmallChallenge.lean`, `DSmallFurediSaneChallenge.lean` |

Nicht aufnehmen: R3/R4-Aussagen, Satz C, Tabellenwerte.

## Stufe 0: Regeln und Bauplan, dann STOPP

1. Palomars aktuelle Regeln selbst lesen (Stand Protokoll §10 ist vom 26.11.2026 und sagt „vor einer Einreichung neu lesen“): `PalomarRegistry/PalomarPolicy` (`CONTRIBUTING.md`), `PalomarSubmission` (`toolchains.json`, Vorlagen, Prüfskript), ein bis zwei angenommene Einreichungen als Muster. Mit Commit und SHA-256 jeder gelesenen Datei. Abweichungen gegen Protokoll §10 auflisten (Toolchain 4.35.0 erlaubt? Modulsystem, Zeilen- und Größengrenzen, Pflichtfelder wie Autoren, ORCID, `automation.methods`, Lizenz, Relevanzprüfung).
2. Abhängigkeitshülle: welche `Can464/*.lean`-Dateien die Beweise der Tabelle oben brauchen (`lake`-Importgraph), Zeilenzahl je Datei, gesamt.
3. Bauplan für das neue Repo (Name als Vorschlag, z. B. `bush-excess-lean`; Justus legt es an): eine Aussage-Datei `Challenge.lean` (nur Mathlib, höchstens 1 000 Zeilen, Docstrings mit Verweis auf die Manuskriptabschnitte; Begriffe wie `IsCoveringArray` einmal definiert), Beweisdateien, Bindungsdatei (`example : K4FinBound81 := …`), CI mit Axiom-Gate wie in `can-464`, Lizenz Apache-2.0 oben plus MIT-Vermerk Gardiner in der übernommenen Datei, README mit Autor Justus Jeserigk (ORCID 0000-0002-4796-075X), KI-Einsatz, Bezug zu Manuskript und Zenodo (DOI folgt).
4. Prüfregel: Punkt 3 aus Protokoll §5.1 („Aussage aus formal-conjectures“) entfällt für eigene Aussagen; Vorschlag für den Ersatz wie bei R3 (`ZIEL.md` Nr. 7, Vergleichsprüfer).
5. Bericht `ziele/can-464/versuche/palomar-r1-bauplan.md`, HANDOVER. Anhalten.

## Stufe 1 (nach OK): Repo bauen und Vortest

- Dateien bytegleich übernehmen, wo möglich; jede Änderung (Namensraum, Importe) im Bericht mit Diff. Aussagen nicht ändern.
- CI grün, Axiom-Gate grün, volles Build-Log mit SHA-256 (RULES §7). Vortest mit Palomars eigenem Prüfskript, falls lokal ausführbar; sonst genau sagen, was nicht geprüft werden konnte.
- Kontrolle: jede Aussage der neuen `Challenge.lean` textgleich zur Quelle in `can-464` (Skriptvergleich im Bericht).

## Stufe 2: Prüfer (eigener Chat)

- Protokoll §5.1 Punkte 1, 2, 4 und der Ersatz für Punkt 3 aus Stufe 0: frischer Checkout, CI-Lauf auf `main` des neuen Repos, Axiome, Zeile-für-Zeile-Vergleich der Aussagen mit dem Manuskript (F2) und mit `can-464`. Ergebnis als Prüfvermerk; erst danach Status „geprüft“.

## Danach (Justus)

Einreichung bei Palomar, dann Zenodo (Manuskript-PDF, DOI), DOI und Commits ins Manuskript.
