# Nachtrag (Claude Code): KORANG4-SUCHE, zweiter Durchgang

**Modell:** Claude Code, Opus. **Budget:** höchstens 4 h Sitzung, Rechenzeit unter 4 h. Ein Durchgang. **Grundlage:** [`AUFTRAG_KORANG4_SUCHE.md`](AUFTRAG_KORANG4_SUCHE.md) gilt weiter, mit den Änderungen unten. Erster Durchgang: [`messung/KORANG4_SUCHE.md`](../messung/KORANG4_SUCHE.md) (PR #315).

## Anlass

- Im ersten Durchgang ist Gate 0 an einer zu strengen Formulierung des Auftrags gescheitert. Verlangt war, dass HiGHS bei F0 in 15 min einen Wert ≤ 34 findet. Das misst die Stärke des Lösers, nicht die Richtigkeit des Modells.
- Das Modell ist bestätigt: Das bekannte `W` mit 34 Punkten ist zulässig. Der Löser fand 35 und meldete als untere Schranke 28.

## Änderungen

**A — Gate 0, Punkt F0.** Statt „ILP liefert ≤ 34“ gilt neu: Das bekannte `W` mit 34 Punkten erfüllt alle Nebenklassen-Bedingungen des Modells. Das ist im ersten Durchgang gezeigt. Die übrigen Gate-0-Punkte bleiben und gelten mit dem Lauf in #315 als bestanden. Im Bericht nur auf ihn verweisen und nicht neu rechnen, es sei denn, der Code wurde geändert.

**B — Lücke 28 bis 34 bei `q = 5` (zuerst).**
- F0 mit dem bekannten 34er-`W` als Startlösung (Warmstart) und 60 min Zeitgrenze. Dafür ist zusätzlich `highspy` erlaubt; die Version kommt in den Bericht.
- Gefragt ist der beste Wert und die untere Schranke am Ende.
- Symmetriebrechung über `x_0 = 1` hinaus ist erlaubt, wenn sie nachweislich zulässig ist (z. B. über den Stabilisator von `Λ` in `GL(4,5)`). Den Nachweis in einem Satz angeben.
- FA (`q = 5`) **nicht** gesondert rechnen: Die Matrix `M = [[0,1,0,0],[1,4,0,0],[0,0,1,0],[0,0,0,1]]` bildet FA auf F0 ab (Abnahme [#315](../R3_TQ_KORANG4_SUCHE_ABNAHME_CLAUDE.md), B). Im Bericht nur darauf verweisen.
- Die LP-Relaxation von F0 ist 25,44 (Abnahme); eine Schranke unter 26 ist also kein Fortschritt.
- Bei `|W| ≤ 33` greift die Rekordregel.

**C — Rekordschwelle `q = 4`.** Neu gilt `|W| ≤ 20` (`N ≤ 320`). Der Tabellenwert ist 328 (ca-tools @ `e788002`); Commit und Datei im Bericht nennen.

**D — Danach die Suche wie beauftragt** (`korang4_lauf.py`, Kandidaten F0 bis FD, Zeitgrenzen wie im Auftrag), in der Reihenfolge `q = 3, 4, 5, 7, 8, 9`.
- Seed und Threadzahl im Bericht nennen.
- Reicht die Rechenzeit nicht, zuerst bei FD und FB kürzen, nicht bei FA und FC.

## Lieferung

- Den Bericht `docs/fernziel/messung/KORANG4_SUCHE.md` um einen Abschnitt „Zweiter Durchgang“ ergänzen, mit Tabelle und CSV wie im Auftrag. B steht ganz oben, getrennt.
- Pflichtfelder, RUN_LOG, STATUS und HANDOVER wie im Auftrag.

**Abbruchregel.**
- Verletzt ein gefundenes `W` die K4-Schranke, sofort anhalten und das `W` mit beiden Prüfungen liefern.
- Verlangt die Rekordregel die Dual-Verifikation eines Treffers, die Suche für dieses `q` beenden.
- Nach einem Durchgang aufhören.
