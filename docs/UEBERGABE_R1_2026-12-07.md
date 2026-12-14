# Übergabe an den nächsten R1-Chat (`docs/UEBERGABE_R1_2026-12-07.md`)

**Stand:** 07.12.2026 morgens, geschrieben von Claude (Opus), Prüfer und Orchestrator R1. **Rolle des neuen Chats:** dieselbe. Repo `Justus42/covering-arrays-theory` (Branch + PR, Justus merged); `Justus42/open-conjecture-targets` (Lean) nur lesen. Vorgänger: [`UEBERGABE_R1_2026-12-06.md`](UEBERGABE_R1_2026-12-06.md), dessen §0 weiter gilt.

## 0. Lesen

1. `AGENTS.md`, `RULES.md`, `STATUS.md`.
2. Manuskript: [`manuskript/r1_manuskript.tex`](manuskript/r1_manuskript.tex) (F1 + q=7-Bemerkung), [`manuskript/R1_KONZEPT.md`](manuskript/R1_KONZEPT.md), [`manuskript/MANUSKRIPT_R1_F1_GEGENLESE_CLAUDE.md`](manuskript/MANUSKRIPT_R1_F1_GEGENLESE_CLAUDE.md).
3. Über 3/2 hinaus (geparkt): [`fernziel/R1_ASTRA_CD_GEGENLESE_CLAUDE.md`](fernziel/R1_ASTRA_CD_GEGENLESE_CLAUDE.md), [`fernziel/R1_ASTRA_E_GEGENLESE_CLAUDE.md`](fernziel/R1_ASTRA_E_GEGENLESE_CLAUDE.md); Obergrenze: [`fernziel/R1_OBEN_Q2_GEGENLESE_CLAUDE.md`](fernziel/R1_OBEN_Q2_GEGENLESE_CLAUDE.md) (U5′).
4. Neuheit: [`fernziel/NEUHEIT_ABNAHME_CLAUDE.md`](fernziel/NEUHEIT_ABNAHME_CLAUDE.md) (Bush 1952, R1-Abgleich).

## 1. Stand R1

- Satz A (`9Δ² > q³`, ungerades `q ≥ 81`), Korollar B (`Δ > q^{t−3/2}/3` für `k ≥ q+t−1`), Grenzwertkonstante `c* ≈ 0,3879`: **A** (oct #69, #71).
- Satz C (Methodengrenze im Profilmodell): untere Hälfte B; obere Hälfte bisher nur für `q ≥ 1 000 001` (grobe Intervalle). Auftrag [`fernziel/AUFTRAG_R1_SATZ_C_SCHWELLE.md`](fernziel/auftraege/AUFTRAG_R1_SATZ_C_SCHWELLE.md) läuft bzw. ist vergeben; Lieferung abnehmen, Schwelle ins Manuskript.
- Satz D (kleine `q`): **B**, Handbeweis mit Füredi 1989 (Discrete Math. 74, vier Seiten). `q = 7`: `Δ₇ ≥ 14` (Hall, BBFT). Lean-Auftrag [`fernziel/AUFTRAG_LEAN_SATZ_D.md`](fernziel/auftraege/AUFTRAG_LEAN_SATZ_D.md) (PR #224), Stufe 0 (Bauplan) vergeben.
- Exponent: unten 3/2, oben `≈ q²`. Ehrliche Einschätzung: offen; die Methode endet bei 3/2, alle bekannten Bauten haben einen OA-Kern (dort ist `Ω(q²)` bewiesen).
- Empirie oben (AUFTRAG_R1_OBEN_EMPIRIE Stufe 1, versehentlich zweimal gelaufen: PR #222 und #223): kein Bau unter `≈ 2,6 q²` für ungerade `q ≤ 31`; Daten trennen `q^{3/2}` und `q²` bis 31 nicht. Empfehlung an Justus: #223 mergen (Fusions-Arrays `q = 27, 29, 31` dual verifiziert, gzip-Abweichung von `RULES.md` §3 dokumentiert), #222 schließen. Stufe 2: Empfehlung C (parken): keine Vorhersage unter der Tabelle, der Löser scheiterte am 04.12. schon an der Positivkontrolle, ein Fehlschlag wäre ohne Aussage.

## 2. Nächste Schritte bis zur Einreichung

1. Satz-C-Lieferung abnehmen, Schwelle ins Manuskript.
2. Lean Satz D Stufe 0 abnehmen; Stufe 1 freigeben, wenn der Bauplan trägt. Die Einreichung wartet nicht darauf.
3. Unabhängige Gesamtlesung des Manuskripts (Gemini oder frischer ChatGPT-Chat), Prompt erst nach Schritt 1.
4. Palomar (Lean-Kern), danach Zenodo (PDF, DOI, feste Commit-Links). ca-tools-Meldung nur nach zitierbarer Quelle und Justus' OK je Paket.
5. R3/R4 nebenher: T03 (Lauf-ID eines grünen Laufs auf oct `main`, liefert Justus), T02/T04 klein.

## 3. Arbeitsweise (Justus)

- Duzen, ehrlicher Widerspruch, Limitationen immer benennen, tokensparsam.
- Kostenpflichtige Gemini-Bridge/OpenRouter-Anfragen (Astra) nur nach Freigabe der konkreten Anfrage.
- Gemini: normaler Chat in Teilschritten, Deep Research in einem Prompt. ChatGPT liefert Codeblöcke; Prüfsummen rechnet Claude selbst.
- Kopierbare Prompts im Chat; Aufträge als `fernziel/AUFTRAG_*.md` per PR. `verifiers/` nur lesen. Keine Meldung nach außen ohne Freigabe.
- Reines KI-Projekt ohne menschliche Mitautoren; Claude beantwortet Gutachterfragen. Autor: Justus Jeserigk, ORCID 0000-0002-4796-075X.

## 4. Startprompt für den neuen Chat

```
Du übernimmst als Prüfer und Orchestrator mein Covering-Arrays-Projekt mit Fokus R1. Hol dir per add_repo Justus42/covering-arrays-theory (Arbeit, Branch + PR, ich merge) und Justus42/open-conjecture-targets (nur lesen) und klone beide. Lies docs/UEBERGABE_R1_2026-12-07.md und arbeite §0 ab. Bestätige danach in höchstens 8 Zeilen den Stand und mach mit §2 weiter.
```
