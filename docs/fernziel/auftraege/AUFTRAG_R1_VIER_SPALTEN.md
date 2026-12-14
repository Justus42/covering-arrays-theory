# Auftrag R1-VIER-SPALTEN: Überlebt der fraktionale Zeuge Bedingungen auf vier Spalten? (`docs/fernziel/AUFTRAG_R1_VIER_SPALTEN.md`)

- Datum 06.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: Fable, ein Durchgang, **Fernschuss, billiger Vorab-Test**. Gegenlese: Claude; Rechnungen zusätzlich von einem zweiten Modell nachrechnen lassen. Runde R1, Punkt 2.
- Ergebnis: `docs/fernziel/R1_VIER_SPALTEN_FABLE.md`, Code vollständig im Anhang oder unter `scripts/r1_vier_spalten/`.

## Ausgangslage

Die Methode (4.1) plus alle Projektionen auf höchstens 3 Spalten kommt nicht über `q^{3/2}`: Der fraktionale Zeuge mit `M = ⌈4√q⌉`, `d = qM`, Zeilentyp „ein Symbol auf einem Block `B` der Länge `L`, sonst paarweise verschieden“, `L ∈ {⌊¾√q⌋, 2⌊√q⌋, 12⌊√q⌋}`, Grenzgewichte `128/135, 1/20, 1/540`, erfüllt alles ([`R1_GEGENLESE_K_CLAUDE.md`](../R1_GEGENLESE_K_CLAUDE.md) §2, [`R1_EXPONENT_32_CHATGPT.md`](../R1_EXPONENT_32_CHATGPT.md) §2.1). Auch die lokale Parität mit getrennten Vergleichsmaßen je Tripel lässt ihn zu ([`R1_LOKALE_PARITAET_GRENZE.md`](../R1_LOKALE_PARITAET_GRENZE.md) §5). Offen ist, ob Bedingungen, die **mehrere Tripel gemeinsam** betreffen (also Projektionen auf ≥ 4 Spalten), ihn ausschließen.

## Stufe 0: die Frage scharf machen (Pflicht, mit Stufentor)

„Bedingungen auf vier Spalten“ ist ohne Festlegung keine Frage. Zwei Pole sind wertlos:

- **P0, nur Randverträglichkeit:** Der Zeuge ist ein Maß auf ganzen Wörtern. Seine Vierspaltenränder sind automatisch nichtnegativ und mit den Dreierrändern verträglich. Er „überlebt“, ohne dass etwas gelernt ist.
- **P∞, volle Ganzzahligkeit:** Eine Viererzelle des Zeugen hat Masse etwa `N/q⁴ ≈ 1/q`; die wörtliche Zählung mit Selbstabzug verletzt `Σ_σ T ≤ H(r)` um den Faktor `Θ(q)` (LOKALE_PARITAET §4.2). Er „stirbt“, aber das tut jedes fraktionale Objekt.

Gesucht ist eine Klasse `𝒦` von Bedingungen dazwischen, mit Beweis für:

1. Jedes echte `CA(N; 3, q+2, q)` (Wiederholungen erlaubt) erfüllt `𝒦`.
2. `𝒦` ist für fraktionale Objekte formulierbar und **nicht** gleichwertig zur Ganzzahligkeit (Gegenbeispiel: ein nicht ganzzahliges Objekt, das `𝒦` erfüllt).
3. `𝒦` koppelt verschiedene Tripel derselben Zeile über gemeinsame Vergleichszeilen, nutzt also Information, die (4.1), (2.1)–(2.5), (W), (M7) und LP+ nicht haben.

Vorschläge, nicht bindend: (a) ein gemeinsames Vergleichsmaß `ρ_r` je Zeile statt `μ_{r,J}` je Tripel, mit Fasermassen `m_J(r)` für alle `J`, Symmetrie der Paarverteilung und Dominanz `ρ_r ≤ Nμ`, aber ohne exakten Selbstabzug; (b) eine Stufe-4-Relaxation über Paare von Zeilen mit Übereinstimmungsmenge `A(r, s)`, gekoppelt über `H(r) = Σ_s C(a(r,s), 3)` und das Vierer-Gegenstück `H₄(r) = Σ_s C(a(r,s), 4)`; (c) über alle Zeilen gemittelte Paritätsungleichungen mit Vierspaltenstatistik.

**Stufentor:** höchstens zwei Klassen auswählen, (1)–(3) je in wenigen Zeilen belegen, dann anhalten und an Justus melden. Weiter erst nach Abnahme der Klasse durch Claude.

## Stufe 1: Test

1. Den Zeugen aus §2.1 wörtlich gegen `𝒦` prüfen: exakt rational für `q = 151, 1001, 10001`, dazu die Asymptotik symbolisch.
2. Verletzt er `𝒦`: dieselbe Prüfung für die ganze Familie der Einblock-Zeugen (beliebige Mischung über `L`, `M` frei, `d = O(q^{3/2})`) als LP. Ein einzelner gescheiterter Zeuge beweist nichts.
3. **Positivkontrolle:** `𝒦` an mindestens zwei echten Arrays exakt prüfen (Tabellen-Arrays `q = 5, 7` wie in [`R1_C_STREUUNG.md`](../R1_C_STREUUNG.md) §3, oder Fusion `q = 7`). Verletzt ein echtes Array `𝒦`, ist `𝒦` falsch.

## Entscheidung

- **Zeuge (oder ein Einblock-Zeuge mit `d = O(q^{3/2})`) erfüllt `𝒦`:** Der Weg über `𝒦` ist tot. Ein Satz, B nach Gegenlese.
- **Die ganze Einblock-Familie verletzt `𝒦`:** benennen, welche Ungleichung aus `𝒦` verletzt wird, um welchen Faktor in `q`, und welcher Exponent im besten Fall aus `𝒦` folgen könnte (Abschätzung, C). Das ist der Ansatz für mehr als `3/2`, kein Beweis.
- **Unentschieden:** ehrlicher Abbruch mit Grund.

## Regeln

- Ein Durchgang. Kein Beweis einer neuen Untergrenze verlangt; alles Neue ist C.
- Zeugenfilter: Jede Folgerung muss mit Fusion-Arrays (`q = 2^h − 1`, `d ≤ 3q² + 3q`) und den Tabellen-Arrays verträglich sein. Keine Minimalitätsannahmen (G3/G4, PZ, PQ widerlegen die naheliegenden).
- Rechnungen mit vollständigem Code und unveränderter Ausgabe; Zahlen im Text nur aus der Ausgabe.
- Schlussbericht mit `HANDOVER`-Block (`RULES.md` §5); `ANSAETZE.md` Zeile `R1-RUNDE` aktualisieren.
