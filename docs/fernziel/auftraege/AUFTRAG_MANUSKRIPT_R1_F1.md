# Auftrag MANUSKRIPT-R1-F1: erster vollständiger Entwurf (`docs/fernziel/AUFTRAG_MANUSKRIPT_R1_F1.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: ChatGPT, ein Durchgang. Lieferung: **eine** in sich geschlossene Datei `docs/manuskript/r1_manuskript.tex` (ohne `\input`, Fragmente eingearbeitet) vollständig im Codeblock, dazu ein kurzer Änderungsbericht `docs/manuskript/MANUSKRIPT_R1_F1_AENDERUNGEN.md`. Prüfsummen berechnet Claude beim Einlesen.
- Quellen (main): [`../manuskript/R1_KONZEPT.md`](../../manuskript/R1_KONZEPT.md) (Gliederung, Satzliste, Limitationen), [`../manuskript/RAHMUNG_GEGENLESE_CHATGPT_2026-12-07.md`](../../manuskript/RAHMUNG_GEGENLESE_CHATGPT_2026-12-07.md) Teil 1, Fragmente `R1_K4_BEWEIS.tex`, `R1_METHODENGRENZE.tex`, [`R1_CKRS_UNGERADE_SEKANTEN.md`](../R1_CKRS_UNGERADE_SEKANTEN.md) §3–§5 (Satz D, Tripellemma), [`R1_TABELLE.md`](../R1_TABELLE.md) mit `data/r1_untergrenzen.csv`, [`R1_OBEN.md`](../R1_OBEN.md) U2a und U5 mit Gegenlese, [`NEUHEIT_ABNAHME_CLAUDE.md`](../NEUHEIT_ABNAHME_CLAUDE.md) (Bush-Nachtrag, R1-Neuheitsabgleich), Lean-Stand: `open-conjecture-targets` PR #69 (K4-fin ab 101), PR #71 (`K4FinBound81`, `K4Corollary`, `K4LimitBound`; Abnahme Claude 07.12.).

## Festlegungen (Entscheidungen 07.12.)

- Titel: *A quantitative strengthening of Bush's bound for strength-three covering arrays*. Autor: Justus Jeserigk (ORCID als Kommentar-TODO, Justus trägt ein).
- Satz A jetzt **ab `q ≥ 81`** (Lean); Grenzwertform in Lean als wurzelfreie Aussage (Gleichwertigkeit zur liminf-Form im Text in zwei Zeilen begründen). Korollar B in Lean.
- U5 als Bemerkung in „Upper bounds and open problems“, höchstens eine halbe Seite mit Beweisskizze; U6 weglassen.
- Abstract nach ChatGPT 1c: „best previously known general lower bound was a constant (CKRS 2010)“; Methodengrenze ausdrücklich nur für die Profilrelaxation; Obergrenze `O(q²)` nur entlang `q = 2^h − 1`; Konstante `0,3879`; Voraussetzungen des Korollars.
- Fall `d = 0`: Bemerkung „recovers Bush's theorem for `t = 3`“; Bush 1952 S. 430 (Satz `f(s³, s, 3) ≤ s + 1` für ungerades `s`), S. 431 (`k ≤ s + t − 2`, Beweis über abgeleitete Arrays, d. h. dieselbe Reduktion wie Korollar B).

## Aufbau

Wie `R1_KONZEPT.md` §3, mit diesen Änderungen: Notation aus dem K4-Fragment nach §2, Parität und Kopplung nach §3, Beweis von Satz A in §4 (Lean-Namen in Kommentaren lassen), Korollar eigener §5. §7 Tabelle: `q`, `S1`, `S2`, `S5`, max, CKRS-Wert, für `q = 7, 9, …, 25` vollständig, darüber in Auswahl (`31, 51, 71, 81, 101`). §6 Schlusssatz zu Vier-Spalten-Klassen nur als offene Frage, ohne Behauptung. §8 Platzhalter `\todo{R1-OBEN-Q2}` für ein mögliches Ergebnis `O(q²)` für alle ungeraden `q`. §9 Limitationen nach Konzept §4, aktualisiert (Lean-Umfang), KI-Einsatz offen (Werkzeuge: Claude, ChatGPT, Gemini; Lean 4/Mathlib), Daten und Code (Repos, Zenodo).

## Regeln

- Keine neue Mathematik; jede Aussage aus den Quellen mit Belegart im Kommentar (`% Beleg A/B`).
- Literatur nur, was im Repo gelesen oder im Neuheitsabgleich mit Fundstelle steht; BBFT 2014, Csajbók 2018, Ball–Csajbók 2020 als Desargues-Verschärfungen, die im Füredi-Rahmen nicht greifen; Stevens–Moura–Mendelsohn 1998 (`3q` bei `k = q + 3`); Fan 2026 nur als Kontext (linear). Nicht gelesene Quellen kenntlich machen.
- Umfang 10–12 Seiten (`amsart` 10pt wie R3/R4); muss mit `pdflatex` zweimal ohne Fehler und ohne undefinierte Referenzen laufen.
- Wortwahl: „to our knowledge“ nur mit Verweis auf den Abgleich; kein „first“, „record“ ohne Beleg.
