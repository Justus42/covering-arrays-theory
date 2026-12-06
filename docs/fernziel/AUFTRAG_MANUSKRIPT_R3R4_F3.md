# Auftrag MANUSKRIPT-R3R4, Fassung 3 (`docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4_F3.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: ChatGPT, ein Durchgang. Ergebnis: überarbeitete `r3r4_manuskript.tex` plus `MANUSKRIPT_R3R4_F3_AENDERUNGEN.md` (Deutsch), beide vollständig als Datei zum Herunterladen; Claude legt sie per PR ab. Weiterhin interner Entwurf, keine Einreichung, Autor `[AUTHOR]`.
- Ziel: die Literatur- und Belegschulden des R3/R4-Pakets schließen, soweit ohne Lean-Lauf möglich (T01, T02, T04, T05; T03 nur die Commit-Angaben).
- Grundlage (Repo `Justus42/covering-arrays-theory`, `main`): `docs/manuskript/r3r4_manuskript.tex` (F2), `MANUSKRIPT_R3R4_F2_AENDERUNGEN.md`, `MANUSKRIPT_R3R4_NOTIZEN.md`; `docs/fernziel/NEUHEIT_ABNAHME_CLAUDE.md` (Abschnitte „Turán-Lesart“ und „Nachtrag Volltexte“), `GEMINI_TURAN_2026-12-06.pdf` (nur Fazit und Abgleich T1–T3), `NEUHEIT_VOLLTEXT_CHATGPT.md`.

## Änderungen

1. **T05 Turán (Bemerkung „Vertex Turán interpretation“ und Bemerkung γ):** den Befund aus `NEUHEIT_ABNAHME_CLAUDE.md` einarbeiten, jeweils mit Lesestand:
   - bekannt: `γ(2) = 1/3` (Kostochka; Johnson–Entringer); Tang–Chen 1984 (Gewichtsverfahren) gibt nur `γ(q) ≤ (q−1)²/(2q−1)`;
   - `q = 3`: `CAN(3, 5, 3) ≥ 33` (CKRS Thm. 8.1) gibt per Symbolschnitt `γ(3) ≥ 2/9`; ausdrücklich sagen, dass das bei `q = 3` stärker ist als die allgemeine Untergrenze aus Theorem B bzw. Remark γ;
   - Wang–Zhang–Feng, TCS 460 (2012) (Volltext gelesen): `f(n, m)` mit `m = n − 2` ist genau dieses Problem; dort nur `f ≥ q^t` und eine Obergrenze schlechter als trivial;
   - in der gelesenen Turán-, CA- und Codeliteratur keine der Aussagen `γ ≤ (3+o(1))/q`, `γ = Ω(1/q)`, `γ < 3`. Formulierung „not found in the sources examined“, keine Neuheitsaussage.
   - `\todo{T05}` entfernen.
2. **Access limits (§7.4):** Tang–Woo 1983 ist über zwei unabhängige Sekundärquellen belegt: Selényi 1987 und Castoldi et al., Cryptogr. Commun. 18 (2026) 1429–1446, Thm. 1 / Kor. 2 (Gewicht `≡ c mod s`; für Stärke `k − 2` also `CAN(k−2, k, q) ≤ ⌊q^k/(2q−1)⌋`). Castoldi in die Bibliografie (Metadaten aus Primärquelle). Original bleibt ungelesen und bleibt Limitation; der Satz wird in keinem Beweis benutzt.
3. **T01 Bush:** erneut versuchen, K. A. Bush, Ann. Math. Statist. 23 (1952) 426–434 im Original zu lesen (Project Euclid, DOI 10.1214/aoms/1177729387). Gelingt es: Satz, Parameterbereich (Parität, Randfälle) und Seite zitieren und die Einleitung darauf stützen. Gelingt es nicht: TODO lassen und im Änderungsbericht den genauen Fehler nennen; Justus besorgt dann das PDF.
4. **T04 Bibliografie:** Akers 1987 gegen den Verlagseintrag, Bai „Two-block“ direkt bei Zenodo, Satzseite bei Raaphorst–Moura–Stevens. Nichts erfinden; was nicht prüfbar ist, im TODO lassen.
5. **T03, nur Text:** Quellen-Kommentare im Kopf und §8 auf die Stände `covering-arrays-theory main` (aktueller Head beim Lesen, Commit nennen) und `open-conjecture-targets main @ eb7031d` setzen. Der Lean-Neubau mit Axiom-Gate bleibt TODO (geht an Claude Code, nicht Teil dieses Auftrags).

## Regeln

- Keine neue Mathematik; Beweise nicht ändern. Nichts zu R1 (K3/K4) ins Manuskript: ob R1 ein eigenes Manuskript wird, entscheidet Justus noch.
- Jede Änderung mit Ort in der Änderungsliste; am Ende Liste der offenen TODOs.
- Kompilieren wie bei Fassung 2 (`pdflatex` zweimal, keine undefinierten Referenzen).
- Abbruch: nach einem Durchgang abgeben, auch wenn T01/T04 offen bleiben.

## Startzeile für ChatGPT

> Lies `docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4_F3.md` im Repo `Justus42/covering-arrays-theory` (main) und führe ihn in einem Durchgang aus. Liefere beide Dateien vollständig zum Herunterladen.
