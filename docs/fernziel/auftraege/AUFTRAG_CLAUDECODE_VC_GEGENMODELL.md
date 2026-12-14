# Auftrag Claude Code (Sonnet): Gegenmodell-Suche für Packungs-Stabilität

**Repo:** github.com/Justus42/covering-arrays-theory, Basis `main`.
- Neuer Branch `claude/vc-suche`, am Ende PR öffnen, nicht mergen, danach nichts mehr auf den Branch pushen.
- Keine Bridge-Anfragen.

## Frage

Gibt es in einer linearen lateinischen Hülle `L = {x ∈ F_q^r : Σx_i = 0}` mit `r ≤ q` eine Überdeckung `S ⊆ L` mit großem Quotienten `vc(S)/e(S)`, deutlich über 2 und am besten wachsend mit `r`?
- Eine Überdeckung trifft jede 2-Fläche.
- `e = |S| − q^{r−2}`.
- `vc(S) = |S| − α(S)`, wobei `α(S)` die größte Packung in `S` ist (höchstens ein Punkt je 2-Fläche).

Definitionen und Prüfwerkzeuge: [Stufe 4](../claude/R3_TQ_STUFE4_FABLE.md) §§0–2, `scripts/fernziel/stufe4/` und [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachträge 33–34. Bisher gemessen ist `vc/e ≤ 2` (Nr. 156).

## Vorgehen

Die Methode wählst du selbst: lokale Suche, ILP/CP-SAT mit Zielfunktion `vc/e` bei festem `e`, oder strukturierte Kandidaten. Beispiele für Kandidaten:
- mehrere Transversalen gemischt,
- Vereinigungen von Teilflachs,
- Schnitte von Überdeckungen höherer Stufe (`r = q+1` ohne Transversale) mit `r`-Flachs.

Mindestens `q = 4, 5, 7` und `r = 4, 5, 6`, soweit es rechnerisch geht. `α(S)` bitte exakt bestimmen (ILP), keine Heuristik.

**Abbruch:** nach etwa 2 h Rechenzeit. Dann liefern, was da ist.

## Lieferung

- `docs/fernziel/R3_TQ_VC_SUCHE_CLAUDECODE.md` mit einer Tabelle: `q`, `r`, `e`, `vc`, `vc/e`, Zeuge, Methode, Status (optimal oder gefunden).
- Bei `vc/e > 2` die Zeugen als Dateien und eine unabhängige Prüfung.
- Skripte unter `scripts/fernziel/vc_suche/` mit Rohausgabe.
- Eine RUN_LOG-Zeile.
- THEOREMS, STATUS und ANSAETZE nicht anfassen.
