# Auftrag R1-SATZ-C-SCHWELLE: Methodengrenze ab kleinem `q` (`docs/fernziel/AUFTRAG_R1_SATZ_C_SCHWELLE.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: Claude Code (Opus 5.5, medium), ein Durchgang. Branch + PR, Justus merged.
- Ziel: Satz C des Manuskripts (`docs/manuskript/r1_manuskript.tex` §6) gilt bisher für die obere Schranke erst ab `q ≥ 1000001`, weil der Beweis grobe Intervalle für `t = √q ≥ 1000` benutzt. Gesucht ist die kleinste Schwelle `q₁`, ab der der Einblock-Zeuge für **jedes** ungerade `q ≥ q₁` zulässig ist, am liebsten `q₁ ≤ 81` (dann passen Unter- und Obergrenze im Satz zusammen).

## Vorgehen

1. Für jedes ungerade `q` von 9 bis 1000001 exakt rational prüfen (nur Python-Standardbibliothek, `fractions`): `m = ⌈4√q⌉`, `d = qm`; die Längen `L₀, L₁, L₂` wie im Manuskript; Mischungsgewichte aus den beiden Faktorialmomenten (lineares 3×3-System); Bedingungen: alle Gewichte > 0, `3 ≤ L₀ < L₁ < L₂`, `k − L_i ≤ q − 1`, Kopplung `m·C(L,3) + km/2 ≥ A` auf jedem Typ. Die Budgets sind im Beweis allgemein (zellweise) gezeigt und brauchen keine Einzelprüfung; zur Kontrolle an 20 Stichproben trotzdem rechnen.
2. Wo die Standardlängen scheitern: die drei Längen pro `q` frei wählen (Suche über `3 ≤ L₀ < L₁ < L₂ ≤ k`, positive Gewichte, Kopplung), gleiches `m`. Ergebnis je `q` in einer CSV.
3. `q₁` := kleinstes `q`, ab dem alle ungeraden `q ≤ 1000001` bestehen. Für `q > 1000001` gilt der analytische Beweis des Manuskripts.
4. Zweitimplementierung der Prüfung (getrennt geschrieben), identische Ausgabe; Laufzeit und Byte-Gleichheit eines Wiederholungslaufs angeben.

## Lieferung

`data/r1_satz_c_zeugen.csv` (q, Längen, Gewichte als Brüche oder Zertifikat-Hash), Skripte unter `scripts/r1_satz_c/`, Bericht `docs/fernziel/R1_SATZ_C_SCHWELLE.md` mit `q₁` und einem Textvorschlag für Satz C („for odd `q ≥ q₁`, … (computer-checked for `q ≤ 10⁶+1`, analytic beyond)“). RUN_LOG, STATUS, HANDOVER nach `RULES.md`.
