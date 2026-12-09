# Sichtung: Ideenrunde zur Ordnung `Δ = ω(q^{q−2})` — 09.12.2026

- **Lieferungen:**
  - Fable: [`claude/R3_TQ_IDEEN_ORDNUNG_FABLE.md`](claude/R3_TQ_IDEEN_ORDNUNG_FABLE.md). Zwei Batches: Der erste brach nur mit Denken an der Tokengrenze ab, die Fortsetzung lieferte; zusammen etwa 4,07 $.
  - Astra: [`openrouter/R3_TQ_IDEEN_ORDNUNG_ASTRA.md`](openrouter/R3_TQ_IDEEN_ORDNUNG_ASTRA.md), 0,73 $.
  - Gemini 4 Neon (App, von Justus vermittelt, zwei Schritte nach [`NEON_ORDNUNG_PROMPT.md`](NEON_ORDNUNG_PROMPT.md)): unten zusammengefasst.
  - Prompt: [`claude/IDEEN_ORDNUNG_PROMPT.md`](claude/IDEEN_ORDNUNG_PROMPT.md).
- **Sichter:** Claude (Orchestrator). Das ist eine Sichtung, keine Abnahme: Einzelne Schritte habe ich nachgerechnet, nichts davon ist B.

## Ergebnis in drei Sätzen

Keiner der Vorschläge gibt einen Weg zu `ω`. Was konkret greifbar ist, sind Konstantenverbesserungen unter Bedingungen. Wertvoll sind aber zwei grundsätzliche Einsichten. Reine Massenzählungen über 3-Schnitte gleichen sich zwangsläufig aus. Und kein schnittlokales Argument kann `q^{q−2+ε}` liefern. Echte Arrays leben in dichten Schnitten mit effizienten Ebenenpaaren („E-Zweig“), und dafür fehlt jedes Werkzeug.

## Einsichten (nachgerechnet)

| Einsicht | Quelle | Prüfung |
|---|---|---|
| Mein Hinweis im Prompt war falsch formuliert: Die Restterme `R` können nicht schneller als `q³d` wachsen. Richtig ist: `ω` gilt genau dann, wenn `ρ̄/3 + R/(qJd) → 1` | Astra, Fable gleichlautend | von Hand aus Q4 bestätigt; eigener Fehler |
| Massenzählungen kürzen `|S| − q^q` heraus, weil `3·Σ_C k_C = q·(Überschuss aller 2-Flächen)` eine Identität ist | Gemini (Schritt 2), von mir verschärft | Identität von Hand. Folge: Argumente der Art „nicht alle Masse in guten Schnitten“ heben nur die Konstante. Für `ω` muss fast alle Masse nahe `ρ = 3` liegen (oder `R` trägt) |
| **Behrend-Kalibrierung:** Für ungerades `q` und `A ⊂ Z_q` ohne 3-Progression ist `{(x, x+a, x+2a)}` lochfrei, alle Ebenen sind partielle Permutationen der Größe `|A|`, `T = 0`, `ρ = 3 − 3|A|/q`. Mit `|A| = q^{1−o(1)}` kann kein schnittlokales Argument `Δ ≥ q^{q−2+ε}` geben, `ω` aber schon | Fable, Ansatz 3 | von Hand: Ebenengrößen, Projektionen, `T = 0` (ein Außenpunkt mit allen drei Projektionen erzwingt `a₁ + a₂ = 2a₃`), `X = 3|A|k`. `C_*` ist der Fall `A = {0,1}` |
| Gemini: Erzwingt ein S₂-Schnitt über seine Zweier orthogonale starke Flächen, so ist der ausgerichtete Fall A selten (`D_A ≤ q(q−1)`, Anteil `O(1/q)`); der gespiegelte Fall B widerspricht nicht | Gemini | Fallunterscheidung und `D_A` von Hand. Gilt nur unter „alle aktiven Schnitte S₂“; `D_B` ist grob begründet |

## Ansätze

| Ansatz | Kern | Ertrag, falls er trägt | Einschätzung |
|---|---|---|---|
| Fable 1: Sternbilanz (Lemma S) | Gutes Gewicht über Fasern statt AM-GM: `Σ_gut(θk − 2) ≤ 12 s* K/q` mit Sterngrad `s*` | `s* = o(q)` ⇒ `ρ̄ ≥ 28/27`, Konstante `162/53 ≈ 3,057`; sonst erzwungene Doppelsterne | **Konstante**, nicht `ω`. Lemma kurz und prüfbar |
| Fable 2: flächenweise Geradenkapazität (Lemma K) | Isolierte Fläche koppelt alle `q` Schnitte über ihre unbelegten Geraden | unter Reinheit `5 + √17 ≈ 9,12` statt 8 (J2) | bedingt, nicht `ω` |
| Fable 3: Trichotomie W/L/E | Tripel `(p, F, c)` nach Rolle der Querebenen bepreisen; Lemma L für den L-Zweig | L-Zweig gibt `ω`, falls er Masse trägt; E-Zweig ohne Werkzeug | Programm, nicht Satz |
| Astra 1: Komplement schwerer Gitter | Jede schwere Fläche verlangt Zahlung im Komplement ihres Gitters, lokal Faktor `2/δ − 1` | hängt an der Mehrfachnutzung der Zahler | mittel; erst messen |
| Astra 2: Gitter treffen fast jede Gerade | Bei `d = O(q^{q−2})` decken schwere Gitter mit Singleton-Wänden fast alle Geraden jeder Richtung | ein Widerspruch braucht eine Richtung mit Lücke | gering |

## Empfehlung

1. **Erst messen, dann theoretisieren.** Ein Rechenauftrag an Claude Code bündelt die ersten Schritte von Fable 1, Fable 3 und Astra 1 an `CA(340;4,6,4)` und `CA(4250;5,7,5)`:
   - Verteilung `(z_v, h_v)` je Punkt und Achse und der Sterngrad `s*`;
   - W/L/E-Auszählung aller Tripel mit `m_F ≥ 3` und `s_ε`;
   - Mehrfachnutzung der Zahler bei Astra 1;
   - Behrend-Schnitt `q = 9, 11` als Kontrolle.

   Billig, ohne Theorierisiko, und es entscheidet, welcher Ansatz trägt.
2. **Lemma S** (Fable 1) erst danach als kleinen Theorieauftrag, falls die Messung kleine Sterngrade zeigt.
3. **Ehrlich:** `ω` ist mit den vorhandenen Werkzeugen nicht in Reichweite. Der E-Zweig (dichte Schnitte) braucht eine neue Idee. Nach Satz O ist ein natürlicher Zeitpunkt, den Bestand fürs Manuskript zu sichern (Übergabe §2 Frage 4). Das entscheidet Justus.
