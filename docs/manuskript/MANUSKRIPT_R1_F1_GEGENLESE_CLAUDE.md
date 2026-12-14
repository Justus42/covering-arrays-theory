# Gegenlese Manuskript R1 F1 (`docs/manuskript/MANUSKRIPT_R1_F1_GEGENLESE_CLAUDE.md`)

**Stand:** 07.12.2026, Claude (Opus). Lieferung ChatGPT (zweiter Versuch nach Filter-Abbruch), Auftrag [`AUFTRAG_MANUSKRIPT_R1_F1.md`](../fernziel/auftraege/AUFTRAG_MANUSKRIPT_R1_F1.md). `pdflatex` zweimal: 10 Seiten, 0 Fehler, keine undefinierten Referenzen.

| Abschnitt | Urteil |
|---|---|
| Abstract, Einleitung (Bush-Rahmung, CKRS, SMM bei `k = q+3`, keine Prioritätsbehauptung) | angenommen |
| §2 Überschüsse, Budgets | trägt |
| §3 Lemma Parität/Kopplung; Bemerkung `d = 0` ⇒ Bush (`t = 3`) | trägt |
| §4 Satz A ab 81: Konstanten `A₀ = 131200/531441`, `s₀ = 2324/2187`, `r₀`, `p₀`, `t₀`, `a⁴`, `g²` | gegen die exakte Rechnung vom 06.12. geprüft, gleich |
| §4 wurzelfreie Grenzwertform ⇔ liminf | trägt |
| §5 Korollar B | trägt |
| §6 Satz C (Untergrenze jetzt ab 81, Zeuge wie gegengelesen) | trägt |
| §7 Lemma kollineare Tripel (`Σ i a_i = Σ i(i−1) a_i = (q+2)(q+1)`, `a₁ = Σ i(i−2) a_i`, `i(i−2) + 1_ungerade ≤ 4C(i,3)`), Satz D (Schnitt mit Überschuss ≤ 1, Füredi, `BQ ≤ (Q+d)(B−L)`, Ceiling `(3q−1)/2`) | nachgerechnet, trägt |
| §7 Tabelle | gegen `data/r1_untergrenzen.csv` geprüft |
| §8 Fusion (Hyperoval-OA mit Spalten `P(x)`, `a`, `b`; Stärke 3 in Charakteristik 2), U5, U5′ | trägt |
| §9 Limitationen, KI-Einsatz, Daten | angenommen nach Korrektur |

**Von Claude korrigiert (redaktionell, keine Mathematik):** (1) Füredi war nicht selbst gelesen; Theoremnummer entfernt, „wie in CKRS angewandt“; Limitationen entsprechend. (2) BBFT: „gegen die arXiv-Fassung geprüft“. (3) `\todo{R1-OBEN-Q2}` aufgelöst (Ansatz geparkt). (4) Fusion: Hinweis auf `3q² + 3q − 1` (CKRS Lemma 3.1). (5) Bibliografie SMM, BBFT, Csajbók, Ball–Csajbók, Fan vervollständigt (Metadaten aus dem Neuheitsabgleich; Volltexte außer BBFT nicht gelesen).

**Offen vor Zenodo:** ORCID (Justus), Zenodo-DOI, feste Commit-Links; Bai 2026 Einleitung prüfen; ein unabhängiger Lesedurchgang des Ganzen (Vorschlag: ChatGPT oder Gemini als „Gutachter“).
