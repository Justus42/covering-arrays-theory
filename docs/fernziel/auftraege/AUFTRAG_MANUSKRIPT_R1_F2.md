# Auftrag MANUSKRIPT-R1-F2: Revision nach Gesamtlesung (`docs/fernziel/AUFTRAG_MANUSKRIPT_R1_F2.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: ChatGPT, drei getrennte Chats (Pakete A, B, C), je ein Durchgang; Lieferung als LaTeX in Codeblöcken (Paket A als Diff, B und C als Ersatzabschnitte). Claude setzt zusammen, kompiliert und liest gegen.
- Grundlage: [`GESAMTLESUNG_GEMINI.md`](../../manuskript/GESAMTLESUNG_GEMINI.md) (Einwände je Schritt mit Gegenlese) und Entscheidungen Justus 07.12.: E1 ja, E2 (a), E3 (a) mit Rückfall (a′), E4 ja, E5 Zenodo zuerst, E9 Bemerkung „ab 65 laut Tabelle“ und Hinweis auf Gardiners Zählung, E10 ja.
- Quelle des Manuskripts: `docs/manuskript/r1_manuskript.tex` am Commit `37b67ee`; Rohdatei: https://raw.githubusercontent.com/Justus42/covering-arrays-theory/37b67ee815354bd6dfcbd903f58fd0c8f02797fb/docs/manuskript/r1_manuskript.tex (Justus hängt sie zusätzlich an).
- Allgemein: Belegart nicht hochstufen; Lean-Aussagen (`K4FinBound81`, `K4Corollary`, `K4LimitBound`, Lemma 1 mit `A = (q−1)(q²−1)/(4q)`) bleiben wörtlich gleich. Keine neue Mathematik außer der beauftragten. Keine Literatur erfinden; fehlende Metadaten als `% TODO` markieren.

## Paket A (Redaktion, E4, E9, E10): Diff gegen das ganze Manuskript

1. Gemini Schritt 2, Einwände 1–7: Blöcke als indizierte Familie; zwei Zwischenschritte in Lemma 1 (`|B∖X| ≤ q` bei ungeradem Block; Paare in `X` wegen `λ ≥ 1`); `D_σ`, `T_σ` indizieren, `|B_s ∩ X| = a(r,s)` wegen `σ ≠ r_j`; Äquivalenz `9(N−q³)² > q³ ⇔ N − q³ > q^{3/2}/3` bei Satz A; Hölder-Exponenten `(3/2, 3)` und Fall `R = 0`; Grenzwertschritt mit Subadditivität von `t^{1/4}`, `t^{1/2}`; Notation: Schwelle `b → β`, `t₀ → η₀`.
2. Gemini Schritt 3, Einwände 3–8 (ohne 1, 2: Paket B): drei Relaxationen im „Scope“ als Voruntersuchung kennzeichnen, „exactly“ streichen; Zeuge verletzt die Reinheitsbedingung (Schubfach in der Faser `s_j = r_j`), die schnittweise Kopplung **erfüllt** er, sie schließt andere Profilzeugen aus; „reserve“ → „ratio `(H+S/2)/A`“; Halbsatz `(λ₁+λ₂)(a₁−a₀) < U − a₀ < a₁ − a₀`; Nichtleerheit an der Definition von `d_𝓜`; Korollar B „restrict to `q+t−1` columns“.
3. Gemini Schritt 4, Einwände 4–7: `o ≤ 4T(X)` in die Aussage von Lemma 2; Tabellenspalten „Thm. D“, „Bruck–Ryser“, „Ineq. (7)“, Satz zu S3/S4 streichen; Fusion: `x² − y² = (x−y)²` in Charakteristik 2, direkte Begründung von `3q²+3q−1` (nach dem Verschmelzen decken die Zeilen `P ≡ 0`, `P ≡ 1` nur Zellen `(∗,∗,∗)`, die je `2³ = 8` Urbilder haben; beide streichbar), CKRS Lemma 3.1 als „as in“; Satz „three further construction attempts“ streichen.
4. **E10 Gardiner:** Lemma 2 heißt „Lemma (Gardiner)“ mit Zitat; Gardiners Fassung ist schärfer (`q² − 1 ≤ (4q−2)T(X)`), unsere Fassung `T ≥ ⌈q/4⌉` folgt. Satz D wird als Folgerung aus Gardiners Lemma und der Zählung in CKRS (Beweis von Thm. 8.1) mit Füredi–Sane vorgestellt („We record the consequence …“). In Einleitung und Abstract: eigener Beitrag sind Lemma 1, Satz A, Korollar B, Satz C; Satz D als Anwendung. Bibliografie: R. Gardiner, *Lower bounds for C(q²+q+2, q+2, 3), odd q ≥ 3*, GitHub `renidrag/covering`, Commit `5f6e50d699824ff72233d38e6250fb71915a5be6` (25.10.2026); S. S. Sane, *On affine and projective failed designs*, JCMCC 9 (1991) 209–219 (Thm. 3.1, elementarer Beweis von Füredis Satz).
5. **E9:** Nach Tabelle 1 ein Satz: „The exact chain gives `9Δ_q² > q³` for every odd `q ≥ 65` (and for `q ≤ 21`, `q = 33`), see the data file.“ (Grundlage `data/r1_untergrenzen.csv`, Spalte `max`). Nach Lemma 1 eine Bemerkung: Gardiners Außenpunktzählung (ungerade Sekante mit `i` Punkten trägt `q+1−i` Außenpunkte) schärft die Schnittungleichung zu `q² − 1 ≤ (4q−2)T_σ + 2qD_σ`; keine Schwelle behaupten.
6. **E4, §9 in Zeitschriftenform:** §9 wird kurz „Formalization“ (welche Aussagen in Lean, Namen, Repo mit festem Commit; Lauf- und PR-Nummern nur in einer Fußnote oder im Data-Availability-Teil). Danach unnummeriert: „Declaration of generative AI use“ (Werkzeuge, Rolle, Verantwortung des Autors, keine menschliche Begutachtung bisher, je ein Satz) und „Data availability“ (Zenodo-DOI `% TODO`, Repos mit Commit). Limitationen je ein Satz an der passenden Stelle (Einleitung oder §8), nicht als Liste. Streichen: Tang–Woo, Tang–Chen, Akers (nur Randverweise); Bai (2026, Zenodo 23787051) ordentlich zitieren, sonst streichen; `\bibitem{Review}` (internes Protokoll) streichen. „Literature and review“-Absatz ersetzen durch einen Satz: Prioritätsprüfung dokumentiert, nicht erschöpfend.
7. Füredi: Zitat `\cite[Theorem~2.1]{Furedi}` bleibt; dazu „an elementary proof is due to Sane \cite{Sane}“.

## Paket B (E1): Satz C analytisch ab `τ = √q ≥ 100`, Anhang

1. Den Beweis der oberen Schranke so umschreiben, dass die Intervallrechnung für `τ ≥ 100` (`q ≥ 10⁴`) gilt, mit denselben Standardlängen `L₀ = ⌊3τ/4⌋`, `L₁ = 2⌊τ⌋`, `L₂ = 12⌊τ⌋`, `μ = ⌈4τ⌉` (Umbenennung `t → τ`, `m → μ` in §6). Neue Boxen für `(a_i, c_i)`, `U`, `V`, Steigungen, mit allen Zwischenschritten. Hinweis Claude: Die Kopplung braucht bei `τ = 100` den Term `S/2 = kμ/2` (`(2/3)·0,72³ ≈ 0,249 < 1/4`).
2. Für `q < 10⁴`: exakte Rechnung zitieren (Repo `data/r1_satz_c_zeugen.csv`, alle ungeraden `3 ≤ q ≤ 10001`, drei Implementierungen). Längenwahl für die 63 Fälle `q ≤ 129` (`q ≠ 119`) korrekt definieren: lexikographisch kleinstes Tripel `3 ≤ L₀ < L₁ < L₂ ≤ k` mit positiven Gewichten und Kopplung auf jedem Typ; in allen 63 Fällen `L₁ = L₀ + 1`.
3. Anhang A: Tabelle der 63 Tripel (`q, μ, L₀, L₁, L₂`) aus [`R1_SATZ_C_SCHWELLE.md`](../R1_SATZ_C_SCHWELLE.md) §3 (dort vollständig).
4. Vor der Lieferung selbst prüfen: Gilt die neue Intervallrechnung für jedes `τ ≥ 100`, auch bei den Rundungen `⌊τ⌋`, `⌊3τ/4⌋`? Was nicht geprüft ist, sagen.

## Paket C (E2, E3): Konstruktion LIN-2D und Proposition zu RS-Kernen

1. **LIN-2D (E2 a):** `Δ_q ≤ q^{5/2} − q^{3/2}` für `q = s²` als Proposition mit vollständigem Beweis: Coset-Lift für `k = q+2` mit den hinreichenden Bedingungen (i)–(iii) und Beweis (Quelle [`R1_OBEN.md`](../R1_OBEN.md) §2.3), dann `U`, `R = F^× U ∪ {0}`, `|R| = q² + qs − s`, Injektivität der vier Projektionen (Quelle [`extern/LIN2D_BEWEIS_codex.md`](../../extern/LIN2D_BEWEIS_codex.md)). Herkunft des Lifts korrekt nennen (Repo-Konstruktion, bei ca-tools als `builds_on` geführt, kein Neuheitsanspruch); keine Quelle erfinden.
2. **U5 und U5′ (E3 a):** eine Proposition „Full Reed–Solomon cores“ mit vollständigen Beweisen, eigener Notation (keine Kollision mit `r, b, H, J, L` aus §2–§7). U5: Spektrum des Übereinstimmungsgraphen (Grad `(q³−q)/2`, Eigenwerte über duale Kegelschnitt-Sekanten, kleinster `−q`), Spektralschranke für monochromatische Kanten, Faserzählung `2e(F) ≤ r(r+1) ≤ q·h(F)`, Schluss `d ≥ q(q−1)²/(q+1)`. U5′: warum `d = O(q^{7/3})` o. E.; `2E_σ ≥ (1/2 − o(1))q⁴` aus der Spektralschranke mit `n = q² + O(q^{4/3})`; Polynom vom Grad `L ∼ 6^{1/3}q^{2/3}`; Leitform verschwindet wegen `L < q` nicht identisch, Nullrichtungen `≤ Lq + q + 1`; Schluss `d ≥ (6^{−4/3} − o(1))q^{7/3}`. Quellen: [`R1_OBEN.md`](../R1_OBEN.md) §4.1–4.2, [`R1_OBEN_Q2_CHATGPT.md`](../R1_OBEN_Q2_CHATGPT.md), Gegenlesen [`R1_OBEN_GEGENLESE_CLAUDE.md`](../R1_OBEN_GEGENLESE_CLAUDE.md), [`R1_OBEN_Q2_GEGENLESE_CLAUDE.md`](../R1_OBEN_Q2_GEGENLESE_CLAUDE.md), [`TB_KERN.md`](../TB_KERN.md).
3. Gelingt U5′ nicht vollständig: nur U5 liefern (Rückfall a′) und den Satz „even an `O(q²)` construction must abandon the full core“ streichen. Das ausdrücklich melden.

## Lieferung und Abnahme

- Je Paket: LaTeX-Codeblöcke, eine Liste „was geändert“, eine Liste „nicht selbst geprüft“.
- Claude: Zusammensetzen, `pdflatex` zweimal, Gegenlese (Paket B: exakte Prüfung der Intervallrechnung; Paket C: Beweise Schritt für Schritt), PR.

## Prompts (kopierbar)

Paket A (Anhang: `r1_manuskript.tex`, `GESAMTLESUNG_GEMINI.md`):
```
Du überarbeitest ein LaTeX-Manuskript (angehängt: r1_manuskript.tex) nach einer Begutachtung (angehängt: GESAMTLESUNG_GEMINI.md mit Einwänden und meiner Gegenlese). Auftrag: Paket A in https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/AUFTRAG_MANUSKRIPT_R1_F2.md (Punkte A1–A7). Liefere einen Unified Diff gegen die angehängte Datei in einem Codeblock, danach zwei kurze Listen: "geändert" und "nicht selbst geprüft". Ändere keine Mathematik außer der beauftragten, keine Lean-Aussage, erfinde keine Literatur. Englisch im Manuskript, Antwort sonst Deutsch.
```

Paket B (Anhang: `r1_manuskript.tex`, `R1_SATZ_C_SCHWELLE.md`):
```
Du überarbeitest §6 (Theorem C, Beweis der oberen Schranke) eines LaTeX-Manuskripts (angehängt). Auftrag: Paket B in https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/AUFTRAG_MANUSKRIPT_R1_F2.md (Punkte B1–B4). Ziel: analytischer Beweis für τ = √q ≥ 100 mit allen Zwischenschritten und exakten rationalen Schranken; darunter Verweis auf die exakte Rechnung; Anhang mit den 63 Tripeln aus dem angehängten Bericht §3. Liefere den kompletten neuen §6-Beweis und den Anhang als LaTeX-Codeblöcke, danach "geändert" und "nicht selbst geprüft". Rechne jede Schranke nach, bevor du sie hinschreibst. Antwort Deutsch, Manuskript Englisch.
```

Paket C (Anhang: `r1_manuskript.tex`, `R1_OBEN.md`, `R1_OBEN_Q2_CHATGPT.md`, `extern/LIN2D_BEWEIS_codex.md`):
```
Du schreibst zwei neue Propositionen für §8 eines LaTeX-Manuskripts (angehängt). Auftrag: Paket C in https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/AUFTRAG_MANUSKRIPT_R1_F2.md (Punkte C1–C3): (1) LIN-2D, Δ_q ≤ q^{5/2} − q^{3/2} für q = s², mit vollständigem Beweis; (2) Proposition zu vollständigen Reed–Solomon-Kernen, U5 und U5′ mit vollständigen Beweisen und eigener Notation. Quellen sind angehängt. Liefere LaTeX-Codeblöcke als Ersatz für die bisherigen Absätze in §8, danach "geändert" und "nicht selbst geprüft". Wenn U5′ nicht vollständig gelingt: nur U5 und das ausdrücklich sagen. Erfinde keine Literatur. Antwort Deutsch, Manuskript Englisch.
```
