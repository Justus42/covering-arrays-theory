# Auftrag Claude Code (Fable): Packungs-Stabilität

**Repo:** github.com/Justus42/covering-arrays-theory, Basis `main`.
- Neuer Branch `claude/packung`, am Ende PR öffnen, nicht mergen, danach nichts mehr auf den Branch pushen.
- Keine Bridge-Anfragen.
- Rechnungen sind erwünscht. Den Weg wählst du selbst.

## Ziel

Z-T über Packungs-Stabilität. Gegengelesen (Nr. 151, 153, B): Gilt für ein `r = r(q) ≤ q` gemittelt über die `r`-Flachs

`Σ_G vc_G ≤ C·Σ_G e_G` mit `C = o(r)` (uniform),

so folgt Z-T. Bei `r = q` und absolutem `C` folgt sogar `s ≥ c·b/q`.

Gesucht ist ein Beweis von `vc ≤ C·e` für Überdeckungen eines `r`-Flachs. Er darf zunächst für lineare Hüllen und `r = 4` sein, besser für wachsendes `r`. Wenn das nicht geht, dann ein tragender Zwischenschritt. Ein Gegenmodell mit `vc/e ≳ r` in einer linearen Hülle mit `r ≤ q` wäre ebenfalls ein Ergebnis, denn dann ist der Weg zu.

## Lage

- **Satz 5 (B):** `σ_r(S) ≤ vc(S)·r(r−2)(q+r−2)/2`. `vc` ist der Knotenüberdeckungs-Abstand zur größten Packung (höchstens ein Punkt je 2-Fläche).
- **Lemma 5 (B):** `e ≤ vc ≤ min{e + τ, C(r,2)·e}`, dabei ist `τ` der Abstand zur nächsten Transversale.
- **Oberste Stufe:** Bei `r = q+1` gibt es keine Transversale und `vc(T) ≥ s + b/(q+1)`. Stabilität mit beschränktem `C` ist dort gleichwertig zu starkem Z-T, also nicht der Hebel. Bei `r ≤ q` haben lineare Hüllen Transversalen (Abnahme Nachtrag 34).
- **Gemessen (Nr. 156):**
  - `vc/e ≤ 2` in allen gerechneten `r`-Flachs, `4 ≤ r ≤ q ≤ 11`, auch an Schnitten echter `T`.
  - Bei `r = 3` ist `C = 3` nötig (Kreuz).
- **Beobachtungen aus deiner letzten Lieferung:**
  - Teilkreuze kosten `2u − 3` (`q = 5`, optimal).
  - Alle Transversalen im 4-Flach sind affin (`q = 4, 5`).
  - `τ ≥ 1 ⇒ e ≥ 3` oder `4`.

## Material

Alle Pfade relativ zu `docs/`:
- `fernziel/claude/R3_TQ_STUFE4_FABLE.md`
- `fernziel/R3_TQ_GEGENLESE_STUFE4_CHATGPT.md`
- `fernziel/claude/R3_TQ_SCHUBFACH2_FABLE.md` §§0–5
- `fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`, Nachträge 29–34
- `scripts/fernziel/stufe4/`

## Lieferung

- `docs/fernziel/claude/R3_TQ_PACKUNG_FABLE.md` mit Ergebnistabelle (Aussage, Ergebnis, vorgeschlagene Belegart, Stelle) und Bruchstelle.
- Code unter `scripts/fernziel/packung/` mit unveränderter Rohausgabe.
- Eine RUN_LOG-Zeile.
- THEOREMS, STATUS und ANSAETZE nicht anfassen.
