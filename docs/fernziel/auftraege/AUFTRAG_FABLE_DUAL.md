# Auftrag (Fable über die Bridge): Analytischer Dual der Drei-Punkt-SDP für `M(Λ)`

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist.

## Rahmen

- **Objekt:** `V = F_q^4`, FC-Lage (Kubik `(1,t,t²,t³)` plus `(0,0,0,1)`, `(0,1,0,0)`), `K = ∪ U_ij`, `A = {0} ∪ (V∖K)`. `M(Λ)` = größtes `R` mit `(R−R) ∩ K ⊆ {0}`. Allgemein bekannt: `M ≤ q² − 2q + 3` (deine Satz-Φ-Bilanz).
- **SDP** (Modell und Beweise: `messung/SDP_RESTMENGE.md` §1): Variablen `g(a)`, `T(a,b)`; Bedingungen 1–2, LP-Familie, `M3 = [T(a,b)]_{a,b∈A} ⪰ 0`; Ziel `Σ g`. M4 ist am Optimum nicht aktiv.
- **Werte (exakt zertifiziert):** `q = 4`: 8 (= `M`); `q = 5`: 11,466 (`M = 9`); `q = 7`: 23,077; `q = 8`: 32,435; `q = 9`: 27 (= `M` = LP). SDP/`q²` ≈ 0,50 · 0,46 · 0,47 · 0,51 · 0,33.
- **Duale** (`messung/sdp_restmenge_2/dual_q4_FC.csv`, `dual_q5_FC.csv`; Spalten im Bericht `messung/SDP_RESTMENGE_2.md` §4): `λ` je linearer Bedingung und `Y` je Bahn von Paaren `(a,b)` mit Invarianten (Zahl der Spalten-Hyperebenen durch `a`, `b`, `a−b`, Ränge). Hinweis aus dem Bericht: Bei `q = 5, 7` liegt die Schranke fast ganz im Eintrag `Y_00`.

## Ziel (eines)

**Eine explizite duale Lösung (oder Familie) für alle `q`**, die `M(Λ) ≤ (1 − c)q²` mit festem `c > 0` für die FC-Lage zeigt, oder eine begründete Aussage, warum die Drei-Punkt-SDP asymptotisch keine solche Schranke liefert.

Teilfragen, in dieser Reihenfolge:

1. **Struktur lesen.** Welche linearen Bedingungen sind aktiv, wie hängt `Y` von den Invarianten der Bahn ab (insbesondere bei `q = 4`, wo SDP = `M`)? Ein kleines Ansatzmodell (wenige Parameter, abhängig von Invarianten) formulieren.
2. **Ansatz für alle `q`.** Parametrisierte duale Lösung angeben und zeigen, dass sie zulässig ist (`Y ⪰ 0` z. B. über eine Zerlegung in Charaktere der Translation und Bahnsummen; `λ ≥ 0`), mit Zielwert `f(q)`. Gilt `f(q) ≤ (1−c)q²`?
3. **Rückfall:** Falls kein Beweis: ein konkreter, numerisch prüfbarer Ansatz (Formeln für `Y` und `λ` je Bahn als Funktion von `q` und Invarianten) samt Vorhersage `f(q)` für `q = 5, 7, 8`, damit Claude Code ihn an den vorhandenen Zertifikaten prüfen kann; oder die genaue Stelle, an der die SDP asymptotisch an `q²` heranrücken muss.

## Form

Rechnungen von Hand nachprüfbar. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 2 ohne Beweis: Teilfrage 3. Nichts aus den Berichten wiederholen.
