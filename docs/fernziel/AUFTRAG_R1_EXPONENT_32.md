# Auftrag R1-EXPONENT-3/2: Was holt man aus der K3-Ungleichungsfamilie maximal heraus? (`docs/fernziel/AUFTRAG_R1_EXPONENT_32.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: ChatGPT (mit Python-Rechnungen), ein Durchgang, **Fernschuss**. Ergebnis: `R1_EXPONENT_32_CHATGPT.md`, Rechenskripte im Anhang (vollständig, reproduzierbar).
- Ziel: R1 (`t = 3`, `k = q+2`, `q` ungerade) von `Ω(q^{7/5})` (K3) auf `Ω(q^{3/2})` heben, das ist die bewiesene Decke der Methode (fraktionaler Zeuge `d ≈ 4q^{3/2}`). Oder sauber zeigen, warum die bisherigen Ungleichungen das nicht hergeben und welche zusätzliche (≤ 3-Spalten-)Ungleichung fehlt.
- Quellen (Repo `Justus42/covering-arrays-theory`, `main`): `docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md` (§2, §4, §6, §7), `K3_POLYNOM_CHATGPT.md` mit `K3_POLYNOM_GEGENLESE_CLAUDE.md`, `R1_GEGENLESE_K_CLAUDE.md` (§2, §4: fraktionaler Zeuge, LP+), `R1_LOKALE_PARITAET_GRENZE.md`, `FERNZIEL.md` Abschnitt R1 (alle Methodengrenzen und Gegenzeugen).

## Idee

K3 verliert an drei Stellen grob: Markov mit Ausnahmeanteil `3ε`, das Abschneiden bei `b` und die Hölder-Abschätzung (W). Die Ungleichungen gelten **je Zeile**, die Budgets **im Mittel**. Das ist ein Optimierungsproblem über die Verteilung der Zeilenprofile: minimiere `d` unter (4.1) je Zeile, den Dreiecks-/Paarungleichungen je Zeile und den Mittelwertbudgets (2.5), (7.3). Der fraktionale Zeuge zeigt, dass mit allen ≤ 3-Spalten-Daten `d ≈ 4q^{3/2}` zulässig ist. Offen ist, ob schon die K3-Familie `q^{3/2}` erzwingt.

## Stufen (nach jeder Stufe Zwischenergebnis, Abbruch erlaubt)

1. **Formulieren.** Das Optimierungsproblem exakt aufschreiben: Zeilenzustand = Paarprofil `(δ_ij(r))` und Tripelprofil `(m_J(r))` mit den Bedingungen aus §2 (2.3), (4.1); globale Kopplung nur über die Mittelwertbudgets. Prüfen, dass der fraktionale Zeuge aus R1_GEGENLESE_K §2/§4 zulässig ist (sonst ist das Modell falsch).
2. **Rechnen.** Für eine Familie von `q` (mindestens bis `q ≈ 101`, wenn machbar weiter) das Minimum von `d` numerisch bestimmen (LP/konvexe Optimierung über Profiltypen; Carathéodory: wenige Atome). Exponent aus der Folge schätzen. Ergebnis: Liegt das Minimum bei `Θ(q^{7/5})`, `Θ(q^{3/2})` oder dazwischen?
3. **Beweisen (nur wenn Stufe 2 `q^{3/2}` nahelegt).** Aus dem Optimum eine duale Zertifikatsstruktur ablesen (welche Zeilentypen sind extremal, welche Multiplikatoren) und daraus einen Prosa-Beweis von `Δ ≥ c·q^{3/2}` für ungerades `q ≥ q₀` mit explizitem `c` formen.
4. **Sonst:** genau benennen, welcher Zeilentyp `d` unter `q^{3/2}` drückt, und welche **zulässige** zusätzliche Ungleichung (aus Projektionen auf ≤ 3 Spalten, lokaler Parität) ihn ausschließen würde; diese Ungleichung an echten Arrays prüfen.

## Zeugenfilter (Pflicht)

- Jede vorgeschlagene Schranke muss mit dem fraktionalen Zeugen (`d ≈ 4q^{3/2}`) und mit echten Arrays verträglich sein: Fusion-Arrays `q = 2^h − 1` (`d ≤ 3q² + 3q`), Tabellen-Arrays kleiner `q`. Über `3/2` hinaus ist mit dieser Methode bewiesen nichts zu holen; ein Ergebnis darüber ist ein Fehler.
- Keine Minimalitätsannahmen über Arrays (G3/G4, PZ/PQ widerlegen die naheliegenden); nur Aussagen über beliebige CA.
- Probe nicht tautologisch: geprüft wird die Schlüsselungleichung selbst im benutzten Regime.

## Regeln

Status C für alles Neue; Rechnungen mit Skript und Ausgabe, keine Handkorrekturen. Kein Neuheitsurteil. Ehrlicher Abbruch ist ein gültiges Ergebnis („K3-Familie gibt maximal `q^{x}` her, Grund: …“).
