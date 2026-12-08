# Auftrag (Claude Code): BODEN-ABGLEICH – eigene Untergrenzen gegen ca-tools

**Modell:** Claude Code, Opus. **Budget:** höchstens 2 h, ein Durchgang. **Art:** Rechnung und Abgleich, **keine neuen Beweise**.

## Ziel

Alle bewiesenen unteren Schranken dieses Repos im Bereich von ca-tools exakt gegen die dort geführten Böden (`table/lower_bounds.csv`) vergleichen. Das Ergebnis dient für eine Tabelle im R3/R4-Manuskript und als Grundlage für ein späteres gebündeltes ca-tools-Issue. Das Issue selbst ist **nicht** Teil dieses Auftrags: keine Meldung nach außen, kein Issue, kein PR bei ca-tools.

## Regeln

- Pflicht vor jeder Aktion: `AGENTS.md`, `STATUS.md`, `RULES.md` lesen.
- `verifiers/` strikt nur lesen. Vor dem Commit `sha256sum -c verifiers/SHA256SUMS` und `git diff main -- verifiers/` (muss leer sein).
- Eigener Branch, PR gegen `main`; Justus mergt. Kein Commit auf `main`.
- `STATUS.md` höchstens 4.000 Zeichen. RUN_LOG-Kurzzeile höchstens 300 Zeichen. Schlussbericht mit HANDOVER-Block nach `RULES.md` §5.
- R1-Manuskript, `bush-excess/` und `submission/` nicht anfassen.

## Quellen der eigenen Schranken

Nur Status **A** oder **B** gehen in den Vergleich ein. C-Werte kommen in eine getrennte Liste.

| Schranke | Fundstelle | Bereich |
|---|---|---|
| R1 Satz D, Korollar B (`t = 3`, `k = v + 2`) | R1-Manuskript, `docs/fernziel/R1_TABELLE.md`, FERNZIEL R1 | `v = 9…25` |
| R2-K | `docs/fernziel/FERNZIEL.md` Zeile „Untergrenze R2-K“ | `t = q − 1`, `k = q + 2` |
| B2 (Lean, A) | FERNZIEL Zeile „Untergrenze B2“; `lean/Can464/`; Werte bei `t = q`: 22, 170, 25095 für `q = 4, 5, 7` (`UEBERGANG_TQ.md` §1) | Diagonale `k = t + 2`, auch `t > q` |
| R3-Diagonale D1/D2, „große `t`“ | FERNZIEL Zeilen „Untergrenze, große `t`“ und „Ordnung, `k = t + r`“ | `t ≥ 2q − 2` |
| weitere A/B-Schranken | FERNZIEL, `docs/THEOREMS.md` | nur wenn explizit auswertbar |

Formeln werden exakt mit ganzen Zahlen oder Brüchen ausgewertet, ohne Gleitkomma. Ist eine Formel nicht eindeutig auswertbar, etwa wegen eines Asymptotik-Terms ohne explizite Konstante, wird sie **nicht geraten**, sondern als „unklar“ mit Fundstelle gelistet.

## Vorgehen

1. ca-tools (`chrispbsmolen/ca-tools`) frisch klonen und den Commit-SHA notieren. Gelesen werden `table/lower_bounds.csv` und die Regelbeschreibungen.
2. Für jede Zelle `(t, k, v)` im ca-tools-Bereich (`t` 2–6, `v ≤ 25`; binär `t ≤ 10`) den eigenen Wert und den Boden vergleichen.
3. **Fortpflanzung:** Die eigenen Verbesserungen werden mit der ca-tools-Regel `CAN(t, k, v) ≥ v · CAN(t−1, k−1, v)` (Regel R2 dort) und der Monotonie in `k` weitergetragen. Abgeleitete Verbesserungen werden als „abgeleitet“ markiert, mit der Ausgangszelle.
4. Gegenkontrolle: Bekannte Werte müssen herauskommen, zum Beispiel `CAN(3,11,9) ≥ 746`, `CAN(4,7,5) ≥ 640`, `CAN(4,6,4) ≥ 278`. Weicht etwas ab, wird es im Bericht genannt und **nicht** angepasst.

## Lieferung

- `docs/fernziel/boden/BODEN_ABGLEICH.csv`, Spalten: `t, k, v, eigener_wert, ca_tools_boden, differenz, satz, fundstelle, status (A/B), direkt_oder_abgeleitet, ca_tools_commit`. Nur Zeilen mit `differenz > 0`; dazu eine zweite Datei für C-Werte und unklare Fälle.
- `docs/fernziel/boden/BODEN_ABGLEICH.md`: Detaildokument mit den Pflichtfeldern nach `AGENTS.md` §2. Darin eine Tabelle der echten direkten Verbesserungen, die Zahl der abgeleiteten, die Abweichungen der Gegenkontrolle und den Hinweis, dass der Abgleich am Tag eines Issues gegen den dann aktuellen Stand zu wiederholen ist.
- Skript unter `scripts/fernziel/boden/`, reproduzierbar mit `python3 … <pfad_zu_ca-tools>`, Ausgabe mit sha256.
- Zeilen in RUN_LOG, ANSAETZE (neue Zeile `BODEN-ABGLEICH`) und STATUS.

## Abbruchregel

Ein Durchgang. Kein Beweis und keine Verschärfung einer Schranke. Ist eine Quelle nicht auswertbar, wird sie gelistet, nicht ergänzt. Nach 2 h Schluss mit dem erreichten Stand.
