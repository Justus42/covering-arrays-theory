# Auftrag Claude Code (Fable): Schubfach zweiter Ordnung

**Repo:** github.com/Justus42/covering-arrays-theory, Basis `main`.
- Neuer Branch `claude/schubfach2`, am Ende PR öffnen, nicht mergen, danach nichts mehr auf den Branch pushen.
- Keine Bridge-Anfragen.
- Kleine Rechnungen zur Kontrolle sind erwünscht. Den Weg wählst du selbst.

## Ziel

Den Schlupf `C/2` in der Schubfachbilanz schließen (Nr. 120, 121) und damit Z-T beweisen, also `s = ω(b/q²)` für `T` in einer lateinischen Hülle, die jede 2-Fläche trifft. Am besten für jede lateinische Hülle, sonst für `F_q`-lineare im vollen Rang `A_q`. Wenn das nicht gelingt, dann ein tragender Zwischenschritt oder ein Gegenmodell, das zeigt, warum Kollisionszählungen dieser Art nicht reichen.

## Lage

- **Nr. 120 (B):** Am Loch `p` liefern die `q` Flächen `F_{mj}(p)` je Koordinate `m` eine Kollision, weil für die Koordinate `m` nur `q−1` Werte frei sind. Die Bilanz über alle `p, m` gibt `M₂ ≥ (q−1)b + ((q+1)(q−2)/2)s`. Mit `M₂ ≤ (q−1)ks` folgt Nr. 121: `s ≥ 2(q−1)b/(q³−q²+2)`.
- **Schlupf:** Im Fenster `s = Cb/q²` ist die obere Seite bis zum Faktor `C/2` größer als die untere.
  - Gleichheit verlangt `u_F ∈ {1, q}` und genau eine Kollision je `(p, m)`.
  - Das ist exakt unmöglich (Kreuzargument), robust ist bisher nichts gewonnen.
- **Fables Idee** (Starrheit §6, Schritt 2): Die Kollisionen an einem Loch zu verschiedenen `m` bilden Dreiecke mit Spitze `m` und Basis `{j, j′}`. Eine Kopplung zwischen den Basen verschiedener Spitzen wurde nicht gefunden. Dort müsste der Faktor fallen.
- **Weitere Befunde:**
  - Lokales Zählen schwerer Flächen trägt nicht (Nr. 125).
  - Zweite Momente allein reichen bei `q ≤ 7` nicht (Nr. 113).
  - Die 0/1-Struktur trägt (Nr. 118/119, Kreuzung Nr. 102a).

Ob die Dreieckskopplung der richtige Hebel ist oder ein anderer, ist deine Entscheidung.

## Material

Alle Pfade relativ zu `docs/`:
- `UEBERGABE_R3R4_2026-12-14.md`
- `fernziel/claude/R3_TQ_STARRHEIT_FABLE.md`
- `fernziel/R3_TQ_GEGENLESE_STARRHEIT_CHATGPT.md`
- `fernziel/claude/R3_TQ_KV_FABLE.md` §2 (Lemma N)
- `fernziel/claude/R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md`
- `fernziel/R3_TQ_GEGENLESE_SATZ_T_CHATGPT.md`
- `fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`, Nachträge 13, 16, 19–25

## Lieferung

- `docs/fernziel/claude/R3_TQ_SCHUBFACH2_FABLE.md`.
  - Kopf mit Ergebnistabelle: Aussage, Ergebnis, vorgeschlagene Belegart, Stelle.
  - Bei Teilergebnissen die genaue Bruchstelle.
- Code unter `scripts/fernziel/schubfach2/` mit unveränderter Rohausgabe, falls gerechnet.
- Eine RUN_LOG-Zeile.
- THEOREMS, STATUS und ANSAETZE nicht anfassen.
