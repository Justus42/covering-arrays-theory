# Auftrag (Fable über die Bridge): Zusatzsymbole ohne Zuschlag je Symbol — Hauptsatz jenseits der Primzahlpotenz-Lücke

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist.

## Rahmen

Manuskript `docs/manuskript/r3r4_manuskript.tex`: Für festes `r ≥ 2`, `k = t + r`, `t ≥ 2q − 2` hat der Überschuss `CAN − q^t` die Ordnung `q^{t−1}`, aber nur entlang `q = s + 1` (`s` Primzahlpotenz) oder mit beschränkter Lücke `g = q − 1 − s ≤ G₀`. Die Untergrenze braucht keinen Körper; die Einschränkung sitzt allein in der Oberseite (Rang-Konstruktion über `PG(·, s)` plus `g` Zusatzsymbole). §9 (ab Zeile 482): Obergrenze `(3g + 4 + o(1))·q^{t−1}` für `g = o(√q)` — die Konstante wächst linear in `g`. Herunter-Fusionieren von einem größeren Alphabet scheitert, weil `t ≥ 2q − 2` den Faktor `((q+g′)/q)^t` explodieren lässt. Bereits gesichtet und verworfen: Umverteilung der Labels auf dieselben Projektivpunkte (`docs/fernziel/IDEEN_R3R4_FERN_ABNAHME_CLAUDE.md`); naives Produkt zweier Alphabete (relative Überschüsse addieren sich, Zuschlag `~1/√q`).

## Ziel (eines)

**Eine unendliche Alphabetfolge mit `g → ∞`, auf der `CAN(t, t+r, q) − q^t = O(q^{t−1})` mit von `g` unabhängiger Konstante gilt** — oder ein Nachweis, dass ein klar umrissener Bauweg das nicht leisten kann.

Teilfragen, in dieser Reihenfolge:

1. **Kostenquelle.** Woher genau kommt der Summand `3g` (welche Tupel mit Zusatzsymbolen fehlen, wie viele Reparaturzeilen je Symbol)? Formel mit Beleg aus §§3, 9.
2. **Gemeinsame Reparatur.** Eine einzige konkrete Bauweise, bei der die fehlenden Tupel mehrerer Zusatzsymbole von denselben Reparaturzeilen abgedeckt werden (z. B. Zusatzsymbole als Bild einer zweiten, kleineren Projektivstruktur, Reparatur durch ein gemeinsames CA kleiner Stärke, oder Zusatzsymbole nur in Zeilen, die ohnehin Überschuss tragen). Kosten mit Konstante angeben.
3. **Abbruchkriterium:** Addieren sich die Reparaturen wieder symbolweise (Konstante `≥ c·g`), Bauweg mit Begründung beenden und die genaue Stelle nennen.

## Form

Rechnungen von Hand nachprüfbar, für kleine Fälle (`s = 4, 5, 7`, `g = 1, 2`) mit Zahlen, damit ChatGPT sie per Code prüfen kann. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt. Kein Literaturanspruch ohne Fundstelle.
