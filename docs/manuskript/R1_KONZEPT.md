# Konzept R1-Manuskript (`docs/manuskript/R1_KONZEPT.md`)

**Stand:** 07.12.2026, Claude (Opus), Orchestrator R1. Grundlage: [Übergabe R1](../UEBERGABE_R1_2026-12-06.md), Runde R1 (TABELLE, ELEGANZ, REICHWEITE, Methodengrenze, Neuheit), [`NEUHEIT_ABNAHME_CLAUDE.md`](../fernziel/NEUHEIT_ABNAHME_CLAUDE.md) (Bush 1952, Gemini-Bericht, BBFT). Gerüst: [`r1_manuskript.tex`](r1_manuskript.tex). Veröffentlichung (Entscheidung Justus 06.12.): Lean-Kern bei Palomar, Manuskript als PDF auf Zenodo; Limitationen immer offen.

## 1. Rahmung

**Bushs Satz quantitativ.** Bush (1952) zeigt: Für ungerades `q` gibt es kein OA mit Index 1, Stärke 3 und `q + 2` Spalten (allgemein `k ≤ q + t − 2`). Covering Arrays lockern „genau einmal“ zu „mindestens einmal“. Frage: Wie viele Zeilen über `q³` erzwingt Bushs Hindernis? Bisher bekannt: eine Konstante (12, CKRS 2010). Neu: `Δ > q^{3/2}/3` (Lean), und die Methode ist im Exponenten scharf. Oben: `Δ ≤ 3q² + 3q − 1` entlang `q = 2^h − 1`.

Zielpublikum: Design- und Codierungstheorie (OA, MDS, Bögen); Zweitpublikum Extremalkombinatorik („Supersättigung zu Bush“).

**Titelvorschläge (Entscheidung Justus):**
1. *A quantitative version of Bush's bound for covering arrays of strength three*
2. *Strength-three covering arrays just beyond Bush's bound*
3. *How far from orthogonal? The excess of covering arrays with q + 2 columns*

## 2. Ergebnisse und Belegart

| Nr. | Aussage | Beleg | Quelle |
|---|---|---|---|
| Lemma P | Paritätslemma je Symbolschnitt, Kopplung `H(r) + S(r)/2 ≥ (q−1)(q²−1)/(4q)` je Zeile | A (oct #66) | R1_K4_BEWEIS.tex |
| Bem. | Fall `d = 0`: neuer Beweis von Bushs Satz für `t = 3` | B | ebd. |
| **Satz A** | `9Δ² > q³` für ungerades `q ≥ 101`; `liminf Δ/q^{3/2} ≥ 0,3879` | A / B (Lean beauftragt) | ebd. |
| Bem. | dieselbe Rechnung ab `q ≥ 81` | B (Lean beauftragt) | R1_ELEGANZ |
| **Korollar B** | `Δ(t, k, q) > q^{t−3/2}/3` für `k ≥ q + t − 1` (Reduktion nach Bush/CKRS Gl. (7)) | B (Lean beauftragt) | R1_K4_BEWEIS.tex |
| **Satz C** | Methodengrenze: `q^{3/2}/3 < d_𝓜(q) ≤ q⌈4√q⌉` | B | R1_METHODENGRENZE.tex |
| **Satz D** | Kleine `q`: `Δ ≥ D(q) = min{2q, ⌈q²(q−1)L/(C(q+1,3) − L)⌉}`, `L = ⌈q/4⌉` (Verschärfung CKRS Thm. 8.1; Tripellemma in beliebigen Ebenen); dazu `2q` ohne Ebene | B | R1_CKRS_UNGERADE_SEKANTEN |
| Tabelle | beste Schranke `q = 7…101` (D, `2q`, Satz-A-Kette exakt); bei `q = 101`: 351 | Rechnung, doppelt | R1_TABELLE |
| Obergrenzen | `3q² + 3q − 1` (`q = 2^h − 1`), `q^{5/2} − q^{3/2}` (Quadrate), Tabellenwerte | B / A (Arrays) | R1_OBEN U2a, LIN2D |
| Bem. (optional) | Bauten mit vollem RS-Kern brauchen `Δ ≥ q(q−1)²/(q+1)` | B | R1_OBEN U5 |

## 3. Gliederung (Ziel 10–12 Seiten)

1. **Introduction.** OA mit Index 1, Bush 1952, MDS-Vermutung (Segre, Ball 2012, Fan 2026 nur linear), Covering Arrays, `Δ`. Stand: CKRS Thm. 8.1 (12), `2q` ohne Ebene, `3q` bei `k = q + 3` (Stevens–Moura–Mendelsohn 1998 + Derivation). Ergebnisse A–D, Obergrenzen, Lücke `3/2` gegen `2`. Lean-Artefakt, KI-Einsatz.
2. **Excess calculus.** Überschüsse, Marginalien, Budgets.
3. **Parity and coupling.** Lemma P; Bemerkung `d = 0` (Bush).
4. **Proof of Theorem A.** Fragment R1_K4_BEWEIS; Bemerkungen `q ≥ 81`, Schwellenzählung (Variante (a)).
5. **Higher strength.** Korollar B.
6. **The limit of the method.** Satz C (Fragment R1_METHODENGRENZE); Reichweite (Ganzzahligkeit, ≥ 4 Spalten; Ergebnis R1-VIER-SPALTEN einarbeiten).
7. **Small orders.** Satz D, Tripellemma, Abgrenzung zu BBFT 2014 / Csajbók 2018 / Ball–Csajbók 2020 (nur `PG(2, q)`, nicht übertragbar, da Füredis Ebene beliebig); Tabelle.
8. **Upper bounds and open problems.** Fusion, Baer-Kegel, optional U5; offen: Exponent, Konstante, Desargues-Fall, R4 bei `t = 4` (nichtlineare MDS-Vermutung).
9. **Limitations, formalization and AI use.** Was Lean deckt, was B ist, ungelesene Quellen, keine menschliche Fachbegutachtung; Daten und Code (Zenodo, Repos).

## 4. Limitationen (Pflichtabschnitt, Stand heute)

- Lücke zwischen den Exponenten `3/2` und `2`; Konstanten nicht optimal.
- Satz A explizit erst ab `q ≥ 101` (Lean) bzw. `81`; kleinere `q` nur über Satz D und Tabelle.
- Die Methode kommt beweisbar nicht über `3/2` (Satz C).
- Lean: bisher Satz A (endlich) und Lemma P; Konstante, `q ≥ 81`, Korollar beauftragt (AUFTRAG_LEAN_K4_REST).
- Literatur: teils nur Abstracts gelesen (Gemini-Bericht D); Tang–Woo 1983, Tang–Chen 1984b, Akers 1987 nicht beschafft (betrifft nur Randbemerkungen).
- Vollständig KI-erzeugt; kein menschlicher Fachgutachter.

## 5. Offene Punkte vor dem ersten Entwurf

1. R1-VIER-SPALTEN (Fable, Stufe 1) für §6.
2. LEAN-K4-REST für §4, §5, §9.
3. Bai 2026 (Zenodo 23787051): Einleitung auf Untergrenzen prüfen (Claude).
4. Entscheidungen Justus: Titel; Autorname und ORCID; U5 aufnehmen ja/nein.

**Schreibweg:** ChatGPT schreibt §1–§3 und §7–§9 als F1 (Diff im Codeblock), Claude liest gegen; §4–§6 stehen als Fragmente.
