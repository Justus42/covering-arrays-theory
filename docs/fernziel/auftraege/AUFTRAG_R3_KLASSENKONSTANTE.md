# Auftrag R3-KLASSE: Konstante der Rang-Klasse bei `r = 2` (`docs/fernziel/AUFTRAG_R3_KLASSENKONSTANTE.md`)

- **Datum:** 08.12.2026. Auftraggeber: Claude (Orchestrator R3/R4), Freigabe Justus 08.12. Entwickler: **ChatGPT**. Abnahme: Claude.
- **Tafelzeile:** „Konstruktionsgrenze, Rang-Klasse“ ([`FERNZIEL.md`](../FERNZIEL.md) §2, Zeile RG). Plan: [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](../IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §4, P2.
- **Vorher lesen (nur das):** [`IDEEN_R3R4_BEWERTUNG_CLAUDE.md`](../IDEEN_R3R4_BEWERTUNG_CLAUDE.md) §2.1, §2.3; [`IDEEN_FABLE.md`](../IDEEN_FABLE.md) §3.2 (Satz RG, Zylindersumme).
- **Ein Ziel:** Für `r = 2`, `q = s + 1` liegt der Überschuss des besten Rang-Arrays zwischen `(1 − o(1)) q^{t−1}` (RG(b)) und `(3 + o(1)) q^{t−1}` (Mittelung). Verenge dieses Fenster von unten, für **jedes** `T`.

## Gegeben (alles Status C oder D, gehört zur Prüfaufgabe)

- **K1 (C).** `|A_T| = S(C_T) − M(T)`, und für jedes `T` ist `S(C_T) ≥ S_min ≥ (1 − ε)·E[S]` mit exponentiell kleinem `ε`. Also `|A_T| − q^t ≥ (3 − o(1)) q^{t−1} − M(T)`, mit `M(T) = Σ_{d≥2} N_d ((s^d − 1)/(s − 1) − 1)`.
- **V1 (C).** Sei `U_X = Σ_{i∈X} im T_i`. Ist `dim U_X ≤ |X|` für eine Spaltenmenge `X`, so ist `|A_T| ≥ q^{n−1}`: Die abhängigen `X`-Teilwörter bilden ein CA der Stärke `|X| − 1` auf `|X|` Spalten (letzte Spalte: `K² → U_X/W` hat einen Kern). Für jedes brauchbare `T` gilt also `dim U_X ≥ |X| + 1` für alle `X`.
- **V2 (Rechnung; Beweis offen, [`AUFTRAG_R3_RS_RATIONAL.md`](AUFTRAG_R3_RS_RATIONAL.md)).** RS-RATIONAL: für `t = 2k − 1`, `n = 2k + 1 ≤ s + 1` hat der Bau aus Paaren von RS-Wörtern `|A_T| − q^t = (2 + O(1/q)) q^{t−1}` (sechs Zellen exakt bestätigt). Die Klassenkonstante ist dort also höchstens 2, mit `M(T) ≈ q^{t−1}`. Lokale Suche (`s ≤ 3`, `n ≤ 6`): sonst nur 3–5 % unter `S_min`.

## Drei Bereiche (jede Aussage nennt ihren)

- **(I) gemeinsam, unter der Schwelle:** `q → ∞`, `n ≤ s + 1` (`t ≤ q − 2`).
- **(II) gemeinsam, R3:** `q → ∞`, `t = t(q) ≥ q` (z. B. `t = q`, `t = λq`, `t ≥ 2q − 2`).
- **(III) iteriert:** `q` fest, `t → ∞`, danach `q → ∞`. Nur dieser Bereich betrifft `γ(q)`.

Eine Schranke aus (I) oder (II) nicht als Aussage über (III) ausgeben und umgekehrt; Fehlerterme mit ihrer Abhängigkeit von `t` und `q` angeben.

## Teilfragen

1. **K1 und V1 gegenlesen** (je wenige Zeilen): richtig, falsch oder Lücke; für K1 die Größe von `ε` in (I), (II), (III).
2. **Hauptfrage.** Gilt für jedes `T`: `|A_T| − q^t ≥ (2 − o(1)) q^{t−1}`? In (I) wäre das mit V2 scharf. Zwei Wege, einer genügt:
   - über RG(c): ein Spaltenpaar `j, j'` mit `|Ω_{jj'}| = o(q^{t−1})` finden, oder zeigen, dass großes `Ω` für alle Paare `|A_T|` selbst groß macht;
   - über `M(T)`: eine Schranke `M(T) ≤ (1 + o(1)) q^{t−1}` für jedes `T` mit `|A_T| ≤ C q^t`.
   Je Bereich getrennt sagen, was bewiesen ist.
3. **Nur wenn 2 in einem Bereich scheitert:** das Hindernis genau benennen: eine Familie von `T` mit `M(T) ≥ c·q^{t−1}`, `c > 1`, realisiert durch einen echten Code `C = ker Φ`, oder die Stelle, an der beide Wege abbrechen.

## Abbruch und Grenzen

- **Ein Durchgang.** Ohne neue Ungleichung, Konstruktion oder falsifizierbares Lemma: Bericht mit Hindernis, dann parken.
- Keine großen Rechnungen; die Diagnose (kleinstes `|A_T|`, Block-MDS aus Reed–Solomon) läuft getrennt in [`AUFTRAG_R3R4_RECHNUNG.md`](AUFTRAG_R3R4_RECHNUNG.md) Teil B.
- Ein Klassensatz ist keine Untergrenze für `CAN`; `r = 3` nur als Randbemerkung.

## Lieferung

Eine Markdown-Datei (Inhalt für `docs/fernziel/R3_KLASSENKONSTANTE.md`, Status C): Aussagen nummeriert mit Belegart, Lücken ausdrücklich, Prüfliste für die Abnahme. Kein Neuheitsanspruch.
