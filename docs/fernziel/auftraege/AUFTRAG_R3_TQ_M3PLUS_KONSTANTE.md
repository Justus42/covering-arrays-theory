# Auftrag F (ChatGPT): Wo liegt die Grenze der Flächen-Kopplung M3+? (`t = q`, Konstante)

**Ziel (eines):** Die bestmögliche Konstante, die M3+ beweisen kann, eingrenzen, vorrangig **von oben**: das kleinste asymptotische `d/q^{q−2}` eines M3+-Kontos. Bekannt sind:
- untere Grenze `3 + 10⁻⁷` (B3/D);
- obere Grenze `20` aus dem Gegenkonto von C, mit `ρ̄ → 7/3`. Mit kleinerer Clusterzahl `C` wohl etwa 9, ungeprüft.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_ITERATION_CHATGPT.md`, vollständig: Gegenkonto
- `R3_TQ_CD_ABNAHME_CLAUDE.md`
- `R3_TQ_STABILITAET_CHATGPT.md`: S1, G1–G5
- `R3_TQ_M3_ABSCHLUSS_CHATGPT.md`: §1, Scheinkonto-Lemma A1–A4

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft ein unabhängiger Auftrag E (4-Schnitt-Kopplung); nicht darauf eingehen.

**Ausgangslage.**
- Ein M3+-Konto mit globaler Quote `γ = (Z + G + qP_1)/(qJd)` begrenzt jede M3+-Untergrenze ungefähr auf `d/q^{q−2} ≈ 2/(1−γ)`, Fehler `o(1)`. Für C mit `γ → 7/9` ist das 9.
- Die Clusterzahl `C` muss die Positivität des Restkontos (`v_∅ ≥ 0`) sichern.
- **Zum Vergleich, Messwerte:** Das Tabellen-Array `(5,7,5)` hat `d/q^{q−2} = 9`, das Array `(4,6,4)` hat 5,25.

**Teilfragen (zwei):**
1. **Obere Seite.** Konstruiere ein M3+-Konto mit kleinerem `ρ̄` bzw. kleinerem `d/q^{q−2}` als C, oder begründe, warum Kontobauten dieser Art nicht unter einen Wert `λ` kommen. Ansatzpunkte:
   - die kleinste Clusterzahl, die C erlaubt, als exakte Asymptotik;
   - dichte Profile mit `ρ < 7/3` statt `P`;
   - Mischungen mit Profilen mittlerer Größe (`k = Θ(q)`, etwa `S_1`- oder Muster-(6)-artig), sofern sie in M3+ ohne die Fortpflanzung aus B2/B3 anzuordnen sind.

   Jedes Konto ist vollständig wie in C §3–§4 nachzuweisen: Flächentabelle, F1/F2, gerichtete Momente, Positivität.
2. **Untere Seite (nur ein Schritt).** Beweise in M3+ eine sichtbare Untergrenze `ρ̄ ≥ λ_1` mit `λ_1 ≥ 1,1`, gegebenenfalls nur für großes `q`. Oder benenne präzise, welcher Profiltyp das verhindert. Ansatz: C §1 teilt die Überschüsse in Regime ein; zu zeigen wäre, dass Profile mit `k = Θ(q)` und `ρ ≤ λ_1` sich fortpflanzen müssen (wie G1/G2) und dichte Profile `ρ ≥ λ_1` haben.

**Prüfpflicht.**
- Jedes Konto mit eigenem Code für mindestens zwei zulässige `q` exakt nachrechnen: Profile, Kennzahlen gegen die Flächentabelle, Momente, K4a.
- Untere Schranken an `S_0`, `S_1`, `S_2`, `S_3(q)`, Muster (6), `P` und K2 prüfen. Sie dürfen das C-Konto nicht verbieten.

**Abbruchregel.** Ein Durchgang. Bringt Teilfrage 1 keine Verbesserung, liefere den exakten C-Wert mit minimalem `C` und den Grund in einem Satz. Teilfrage 2 nur im Rest des Durchgangs.

**Lieferung.** Eine Markdown-Datei `R3_TQ_M3PLUS_KONSTANTE_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: das beste bewiesene Intervall für die M3+-Konstante (untere und obere Grenze für `d/q^{q−2}`).
