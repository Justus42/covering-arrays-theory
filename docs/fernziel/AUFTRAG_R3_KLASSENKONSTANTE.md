# Auftrag R3-KLASSE: Konstante der Rang-Klasse bei `r = 2` (`docs/fernziel/AUFTRAG_R3_KLASSENKONSTANTE.md`)

- **Datum:** 08.12.2026. Auftraggeber: Claude (Orchestrator R3/R4), Freigabe Justus 08.12. Entwickler: **ChatGPT**. Abnahme: Claude.
- **Tafelzeile:** „Konstruktionsgrenze, Rang-Klasse“ ([`FERNZIEL.md`](FERNZIEL.md) §2, Zeile RG). Plan: [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §4, P2.
- **Vorher lesen (nur das):** [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §2.1, §2.3; [`IDEEN_FABLE.md`](IDEEN_FABLE.md) §3.2 (Satz RG, Zylindersumme).
- **Ein Ziel:** Für `r = 2`, `q = s + 1` liegt der Überschuss des besten Rang-Arrays zwischen `(1 − o(1)) q^{t−1}` (RG(b)) und `(3 + o(1)) q^{t−1}` (Mittelung). Verenge dieses Fenster von unten, für **jedes** `T`.

## Gegeben (alles Status C oder D, gehört zur Prüfaufgabe)

- **K1 (C).** `|A_T| = S(C_T) − M(T)`, und für jedes `T` ist `S(C_T) ≥ S_min ≥ (1 − ε)·E[S]` mit exponentiell kleinem `ε`. Also `|A_T| − q^t ≥ (3 − o(1)) q^{t−1} − M(T)`, mit `M(T) = Σ_{d≥2} N_d ((s^d − 1)/(s − 1) − 1)`.
- **V1 (C).** Sei `U_X = Σ_{i∈X} im T_i`. Ist `dim U_X ≤ |X|` für eine Spaltenmenge `X`, so ist `|A_T| ≥ q^{n−1}`: Die abhängigen `X`-Teilwörter bilden ein CA der Stärke `|X| − 1` auf `|X|` Spalten (letzte Spalte: `K² → U_X/W` hat einen Kern). Für jedes brauchbare `T` gilt also `dim U_X ≥ |X| + 1` für alle `X`.
- **V2 (Rechnung, D für die Deutung).** Tensor-Bau `T_i(x,y) = (x p_i, y p_i)`: bei `n = 5` Konstante 2 (`|A_T| = q³ + 2q² − 2q`), getragen von `q` konstanten Wörtern; für `n > 5` reicht das nicht. Lokale Suche (`s ≤ 3`, `n ≤ 6`): Gewinne unter `S_min` nur 3–5 % des Überschusses.

## Teilfragen

1. **K1 und V1 gegenlesen** (je wenige Zeilen): richtig, falsch oder Lücke.
2. **Hauptfrage.** Gilt für jedes `T`: `|A_T| − q^t ≥ (2 − o(1)) q^{t−1}`? Zwei Wege, einer genügt:
   - über RG(c): ein Spaltenpaar `j, j'` mit `|Ω_{jj'}| = o(q^{t−1})` finden, oder zeigen, dass großes `Ω` für alle Paare `|A_T|` selbst groß macht;
   - über `M(T)`: eine Schranke `M(T) ≤ (1 + o(1)) q^{t−1}` (oder `o(q^{t−1})`, das gäbe die Konstante 3) für jedes `T` mit `|A_T| ≤ C q^t`.
   Bereich angeben: `t ≥ q`, `q → ∞`; ist die Aussage gleichmäßig in `t`?
3. **Nur wenn 2 scheitert:** das Hindernis genau benennen. Entweder eine Familie von `T` mit `M(T) ≥ c·q^{t−1}` (realisiert durch einen echten Code `C = ker Φ`, nicht nur verträgliche Zahlen), oder die Stelle, an der beide Wege abbrechen.

## Abbruch und Grenzen

- **Ein Durchgang.** Ohne neue Ungleichung, Konstruktion oder falsifizierbares Lemma: Bericht mit Hindernis, dann parken.
- Keine großen Rechnungen; die Diagnose (kleinstes `|A_T|`, Block-MDS aus Reed–Solomon) läuft getrennt in [`AUFTRAG_R3R4_RECHNUNG.md`](AUFTRAG_R3R4_RECHNUNG.md) Teil B.
- Ein Klassensatz ist keine Untergrenze für `CAN`; `r = 3` nur als Randbemerkung.

## Lieferung

Eine Markdown-Datei (Inhalt für `docs/fernziel/R3_KLASSENKONSTANTE.md`, Status C): Aussagen nummeriert mit Belegart, Lücken ausdrücklich, Prüfliste für die Abnahme. Kein Neuheitsanspruch.
