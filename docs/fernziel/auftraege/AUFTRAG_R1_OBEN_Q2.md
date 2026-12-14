# Auftrag R1-OBEN-Q2: `Δ(3, q+2, q) = O(q²)` für alle ungeraden `q`? (`docs/fernziel/AUFTRAG_R1_OBEN_Q2.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: ChatGPT (stärkstes verfügbares Modell), ein Durchgang mit zwei Stufen, Stufentor nach Stufe 1. Gegenlese Claude; Arrays nur mit Dual-Verifikation (`RULES.md` §3).
- Ergebnis: `docs/fernziel/R1_OBEN_Q2_CHATGPT.md`; Code vollständig mit Rohausgabe.

## Warum

Im R1-Manuskript steht unten `Δ > q^{3/2}/3` für **alle** ungeraden `q ≥ 81`, oben aber `O(q²)` nur entlang `q = 2^h − 1` (Hyperoval-OA + Fusion, `3q² + 3q − 1`). Für die übrigen `q`: `q^{5/2} − q^{3/2}` (Quadrate, LIN-2D), sonst über die nächste passende Primzahlpotenz und Fusion etwa `3q²·g(q)`, also `O(q^{2,525})`. Eine Obergrenze `Δ ≤ C q²` für alle ungeraden Primzahlpotenzen (besser: alle ungeraden `q`) macht aus „Lücke 3/2 gegen 2 auf einer dünnen Folge“ eine Lücke für alle `q`.

## Bekannt und zu beachten

- [`R1_OBEN.md`](../R1_OBEN.md) mit [Gegenlese](../R1_OBEN_GEGENLESE_CLAUDE.md): U2a/U2b (Fusion, Konstante 3 dort nicht unterschreitbar), **U5** (voller RS-Kern auf `q + 1` Spalten ⇒ `Δ ≥ q(q−1)²/(q+1)`; `O(q²)` damit nicht ausgeschlossen, `o(q²)` schon), U6 (linearer 2D-Quotient ⇒ `q^{5/2}`).
- [`R1_BAUPLAN_TEST.md`](../R1_BAUPLAN_TEST.md) (RS-OA + Zusatzzeilen bei `q = 7`: bestes 252 gegen Tabelle 127; Lücken auf `a ≠ b` nicht bündelbar).
- R2/R3: Rang-Bauten mit Labels erreichen `q^{t−1}` bei beschränktem Abstand `g` (FERNZIEL R2-Zeile, [`IDEEN_FABLE.md`](../IDEEN_FABLE.md) RL/RG) – prüfen, ob eine Variante bei `t = 3`, `k = q + 2` trägt.
- Literatur: CKRS 2010 (Lemma 3.1 Fusion, Lemma 3.3), Bai 2026 (Zenodo 23787051: `q^t + (q−c)q^{t−1}`, `c ≤ ⌊q/2⌋`), Tabellenwerte `ca-tools` (`table/ca_frame.csv`): `Δ` = 127 (`q = 7`), 216 (9), 539 (11), 897 (13).

## Stufe 1: Ideen mit Vorab-Rechnung (dann Stufentor)

Höchstens fünf Bauideen ohne vollständigen RS-Kern oder mit Kern plus Mechanismus, der U5 nicht verletzt. Je Idee: Bauprinzip in 3–5 Sätzen, **Vorhersage** `Δ(q)` als Formel mit Ordnung und Konstante, Gültigkeitsbereich (`q` prim, Primzahlpotenz, beliebig), Zeugenfilter (verträglich mit `Δ > q^{3/2}/3`, U2b, U5, U6), Vergleich mit Tabelle bei `q = 7, 9, 11, 13`. Ideen, deren Vorhersage nicht `O(q²)` für eine dichte Klasse ungerader `q` gibt, nur kurz nennen und verwerfen. **Anhalten** und Bericht an Justus.

## Stufe 2 (nach OK): eine Idee ausarbeiten

Bau mit Beweis der Stärke 3 für alle `q` der Klasse; explizite Schranke `Δ ≤ C q² + O(q^{…})`. Kleine Instanzen (mindestens `q = 7, 11, 13`, wenn in der Klasse) als Arrays erzeugen; beide Verifier (`./verifiers/ca_verify`, `verify_independent.py`) mit Exit 0; Werte gegen die Tabelle. Ein Array unter der Tabelle ist nur Nebenbefund; Meldung nach außen nur mit Freigabe von Justus.

## Regeln

- Alles Neue C. Keine Rekordjagd per Suche (heuristische Läufe höchstens als Kontrolle, je ≤ 10 min).
- Abbruch ist ein gültiges Ergebnis: dann das präzise Hindernis benennen (wie U5/U6).
- Schlussbericht mit `HANDOVER`-Block (`RULES.md` §5); `ANSAETZE.md` neue Zeile `R1-OBEN-Q2`.
