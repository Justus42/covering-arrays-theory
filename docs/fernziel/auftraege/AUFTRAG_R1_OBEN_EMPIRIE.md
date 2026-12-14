# Auftrag R1-OBEN-EMPIRIE: Wie wächst `Δ(3, q+2, q)` wirklich? (`docs/fernziel/AUFTRAG_R1_OBEN_EMPIRIE.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: Claude Code (Opus 5.5, high), zwei Stufen mit Stufentor. Branch + PR, Justus merged. Keine Meldung nach außen.
- Frage: Ist `Δ = Θ(q^{3/2})` (Untergrenze K4) oder eher `Θ(q²)` (bekannte Bauten) plausibel? Die Antwort ist empirisch (Belegart C), dient der Einordnung im Manuskript und der Wahl der nächsten Forschungsrichtung.

## Stufe 1: Bestandsaufnahme (billig, dann anhalten)

1. Für jedes ungerade `q ≤ 31` den besten bekannten Wert `Δ` aus `chrispbsmolen/ca-tools` (`table/ca_frame.csv`, Minimum über Stärke 3, `v = q`, `k ≥ q+2`; Commit notieren) und die Herkunft (Bauart). Dazu eigene Bauten des Repos (Fusion, LIN-2D, Phase-8-Arrays).
2. Quotienten `Δ/q²` und `Δ/q^{3/2}`, Anpassung eines Exponenten (log-log, mit und ohne Fusion-Familie), unsere Untergrenzen aus `data/r1_untergrenzen.csv` daneben.
3. Kurzer Bericht, dann **anhalten**.

## Stufe 2 (nach OK): gezielte Bauversuche

Leitidee aus Astra E (`docs/fernziel/R1_ASTRA_E_GEGENLESE_CLAUDE.md`): ein Gegenbeispiel zu `q²` müsste Wörter mit makroskopischen Symbolklassen enthalten (etwa zwei Symbole zu je halber Länge) und den Reed–Solomon-Kern weitgehend aufgeben (U5′, Astra B). Versuche bei `q = 7, 9, 11`:
- Startlösungen aus gerundeten fraktionalen Zeugen (Einblock-Wörter mit variablem Block) plus Zwei-Klassen-Wörtern, dann lokale Suche mit `solvers/ca3_search` (std-only).
- Budget insgesamt ≤ 2 h Rechenzeit, je Lauf ≤ 30 min; Positivkontrolle: bekannte Tabellen-Arrays reproduzieren den Tabellenwert.
- Jedes Array: beide Verifier (`./verifiers/ca_verify`, `verify_independent.py`) mit Exit 0; Werte gegen Tabelle.

## Bericht

Je `q`: bester gefundener `Δ` gegen Tabelle und gegen `q^{3/2}`, `q²`; welche Startstruktur half; Einschätzung, ob eine Bauart mit `o(q²)` in Sicht ist. Ein Array unter der Tabelle ist Nebenbefund (Meldung nur mit Freigabe von Justus). RUN_LOG, STATUS, Ansatzregister (`R1-OBEN-EMPIRIE`), HANDOVER nach `RULES.md`.
