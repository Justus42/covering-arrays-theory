# Auftrag R3R4-RECHNUNG: polychromatische Zahl und Minimum der Rang-Klasse (`docs/fernziel/AUFTRAG_R3R4_RECHNUNG.md`)

- **Datum:** 08.12.2026. Auftraggeber: Claude (Orchestrator R3/R4), Freigabe Justus 08.12. Ausführung: **Claude Code (Opus)**, eine Sitzung. Abnahme: Claude (Orchestrator-Chat).
- **Tafelzeilen:** Teil A: neu, „Polychromatische Zahl“ (R3, Obergrenze für alle `q`); Teil B: „Konstruktionsgrenze, Rang-Klasse“ ([`FERNZIEL.md`](../FERNZIEL.md) §2). Plan: [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](../IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §4, P3 und P2.
- **Vorher lesen:** `AGENTS.md`, `RULES.md` §4–§6; Bewertung §2.1, §2.3, §2.4, §5; Skripte [`r3r4_polychrom.py`](../../../scripts/fernziel/ideen/r3r4_polychrom.py), [`r3r4_zeugen.py`](../../../scripts/fernziel/ideen/r3r4_zeugen.py). Für Teil B zusätzlich [`IDEEN_FABLE.md`](../IDEEN_FABLE.md) §3.3 und `scripts/fernziel/ideen/rang_grenze.py` (mit C-Kern).
- **Reihenfolge:** Teil A zuerst und vollständig; Teil B nur im Restbudget. Branch + PR, nicht mergen. `verifiers/` nur lesen.

## Teil A: polychromatische Zahl `p(q)`

**Modell (Bewertung §2.4, K3, Status C).** `L = {1, …, q−1}`. Gesucht ist das größte `M`, zu dem eine Färbung `χ` der Wörter über `L` mit `M` Farben existiert, in der jede Familie `{α x β y γ : x, y ∈ L ∪ {leer}}` alle `M` Farben trägt. `M_k(q)` = dasselbe für Wörter der Länge `≤ k` (fällt in `k`, `M_k(q) ≥ p(q)`). Eine Färbung **aller** Wörter mit `M` Farben gibt `CAN(t, t+2, q) ≤ q^{t+2}/M` für jedes `t`, also `γ(q) ≤ q²/M − 1`.

**Gate 0 (Positivkontrollen; besteht eine nicht: kein Lauf).** (a) `q = 2`: `M_k = 3`. (b) `q = 3`, `k = 3`: 6 lösbar, 7 unlösbar. (c) Die zyklischen Summenfasern aus [`R3_DIAGONALE.md`](../R3_DIAGONALE.md) D6 (`q = 3`: `Z_5`; `q = 4`: `Z_9` mit `{0,1,3,4}`; `q = 5`: Wert aus D6) erfüllen das Modell für jedes gerechnete `k`, mit einem vom Löser unabhängigen Prüfskript.

**A1, obere Schranken (abgeschnittenes Modell).** Entscheide `M_k(q)` für `q = 3`, `k = 5, 6, 7`; `q = 4`, `k = 3, 4, 5`; `q = 5`, `k = 2, 3, 4`. SAT (CaDiCaL oder Kissat) mit Symmetriebrechung (Farbpermutationen; Permutationen von `L`; Wortumkehr), jede Reduktion im Bericht begründet. „Unlösbar“ zählt nur mit DRAT-Zertifikat und geprüftem Ergebnis (`drat-trim`) oder mit zwei unabhängigen Kodierungen.

**A2, untere Schranken für alle Wortlängen (das eigentliche Ziel).** Strukturierte Färbungen, die für jedes `k` gelten:
- **Gruppenfärbungen (Vorüberlegung Claude, C, mitprüfen).** `G` endliche Gruppe, `S ⊆ G` mit `1 ∈ S`, `|S| = q`, `S ∖ {1} = {g_1, …, g_{q−1}}`, `χ(w) = g_{w_1} ⋯ g_{w_k}`. Die Bedingung ist genau: **`S·b·S = G` für jedes `b ∈ ⟨S⟩ = G`**; dann `p(q) ≥ |G|`. Abelsch ist das die Summenfaser (`|G| ≤ q(q+1)/2`); nicht abelsch ist bis `q² − q + 1` Platz. Mit Untergruppe `H` und Farbe `H·χ(w)`: Bedingung `H·a·S·b·S = G` für alle `a, b`; dann `p(q) ≥ [G : H]`.
- Suche: alle Gruppen bis Ordnung 60 (GAP `SmallGroups`, falls installierbar; sonst eigene Familien: Dieder, `AGL(1, p)`, Frobenius-Gruppen, `S_4`, `A_4`, `A_5`, semidirekte Produkte `Z_m ⋊ Z_k`), `q = 3, …, 7`, mit und ohne `H`. Je `q` das größte gefundene `M` und ob die Suche vollständig war.
- Optional im Restbudget: Färbungen über endliche Automaten (Farbe = Funktion des Zustands), `q = 3`, bis 12 Zustände.
- Jede gefundene Färbung: unabhängiges Prüfskript (Bedingung direkt in der Gruppe **und** im abgeschnittenen Wortmodell bis `k = 6`), Erzeuger und Multiplikationstafel als Datei.

**Ergebnisform A.** Tabelle `q` | beste strukturierte Färbung `M` (gilt für alle `t`) | `γ(q) ≤ q²/M − 1` | Vergleich Summenfaser D6 und Rang-Schranke | beste obere Schranke `M_k(q)` mit `k` | Belegart. Dazu ein Satz zum Trend von `M/q²`.

**Abbruch A.** Budget 4 h Wandzeit, je SAT-Instanz 30 min; Zeitlimit: „nicht entschieden“, kein Befund. Findet A2 für `q = 3, 4, 5` nichts über der Summenfaser und sinkt `M_k(q)` in A1 auf deren Wert: als Befund **für diese `q`** festhalten, Ende von Teil A.

**Regel für negative Befunde (Teil A und B).** Ein negativer Befund an kleinen Fällen ist ein Befund für diese Fälle. Er wird nicht als asymptotische Methodengrenze, Trendaussage für große `q` oder Unmöglichkeit formuliert; das verlangt einen gleichmäßigen Beweis und ist nicht Teil dieses Auftrags. Im Bericht je Aussage den Geltungsbereich nennen.

## Teil B: Rang-Klasse, `r = 2` (`n = t + 2`, `D = n + 1`, `q = s + 1`)

**B1, Block-MDS explizit.** `K² ≅ F_{s²}`; für ungerades `n` (`D = 2d`) sei `Φ` die Prüfmatrix eines Reed–Solomon-Codes der Länge `n` und Kodimension `d` über `F_{s²}`, als `K`-lineare Abbildung gelesen. Für `s = 2` (`n = 3, 5`), `s = 3` (`n = 5, 7, 9`), `s = 4` (`n = 5, 7`): `|A_T|`, `S(C)`, `N_d`, Überdeckung; erwartet `S(C) = S_min`. Für gerades `n` eine `K`-Koordinate ergänzen und berichten, ob `S = S_min` erreichbar ist.

**B2, kleinstes `|A_T|`.** `s ∈ {2, 3, 4}`, `n = 5, …, 8` (soweit `q^n ≤ 2·10⁶`): lokale Suche mit festen Seeds, 20 Neustarts je Zelle, festes Zugbudget; Startpunkte: Zufall, Block-MDS (B1), RS-RATIONAL ([`AUFTRAG_R3_RS_RATIONAL.md`](AUFTRAG_R3_RS_RATIONAL.md): `T_i(x,y) = (x h_i, y h_i)`, ungerades `n`; für `n ≤ s + 1` ist `|A_T|` durch die Formel dort vorhergesagt, das ist eine Positivkontrolle; für `n > s + 1` mit dem besten verfügbaren linearen Code der Länge `n` über `F_s`). Zellen mit `n ≤ s + 1` und `n > s + 1` getrennt ausweisen. Je Zelle: bestes `|A_T|`, `S`, `N_d`, und `g(n) = (S_min − |A_T|)/q^{t−1}`.

**Ergebnisform B.** Tabelle je Zelle; ein Satz zum Trend von `g(n)` bei festem `s`. Die besten Arrays je Zelle mit `ca_verify` und `verify_independent.py` prüfen (RULES §3), nicht einreichen.

**Abbruch B.** Budget 2 h Wandzeit. Bleibt `g(n) < 0,3` in allen Zellen und fällt in `n`: „kein Hinweis auf einen Gewinn führender Ordnung“; kein Nachsetzen. Ein Befund aus kleinen Zellen ist weder ein Beweis für noch gegen die Klassenkonstante 3.

## Lieferung

`docs/fernziel/R3R4_RECHNUNG.md` mit Pflichtfeldern nach `AGENTS.md` §2 je Lauf, Kurzzeilen in `docs/RUN_LOG.md`, Skripte unter `scripts/fernziel/r3r4/`, Ausgaben und Zertifikate unter `docs/fernziel/r3r4/` (große Dateien nur mit SHA-256 nennen), Zeilen `POLYCHROM` und `R3-KLASSE` in `docs/ANSAETZE.md`, `STATUS.md` aktualisieren (höchstens 4.000 Zeichen), Schlussbericht mit `HANDOVER`. Keine Meldung nach außen, kein Neuheitsanspruch, keine Tafeländerung (die nimmt die Abnahme vor).
