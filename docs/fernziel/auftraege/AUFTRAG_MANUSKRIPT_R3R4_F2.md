# Auftrag MANUSKRIPT-R3R4, Fassung 2 (`docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4_F2.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: ChatGPT, ein Durchgang. Ergebnis: überarbeitete `r3r4_manuskript.tex` plus `MANUSKRIPT_R3R4_F2_AENDERUNGEN.md` (Deutsch). Weiterhin interner Entwurf, keine Einreichung, Autor `[AUTHOR]`.
- Grundlage (Repo `Justus42/covering-arrays-theory`, `main`): `docs/manuskript/r3r4_manuskript.tex`, `MANUSKRIPT_R3R4_NOTIZEN.md`, `MANUSKRIPT_R3R4_GEGENLESE_CLAUDE.md`, `docs/fernziel/STRATEGIE_CHATGPT.md` §2.4/§4 Schritt 1, `STRATEGIE_ABNAHME_CLAUDE.md`, `RL_RG_LEAN_ABNAHME_CLAUDE.md`, `NEUHEIT_ABNAHME_CLAUDE.md` (Nachträge). Lean: `Justus42/open-conjecture-targets`, `ziele/can-464/lean/Can464/RankLabelChallenge.lean`, `RankLabelChain.lean`, `RankLabelChecks.lean`.

## Änderungen

1. **Lean-Stand:** Theorem A′ (RL, endliche Schranke) und Theorem C (RG) sind jetzt Lean A (`labelCover`, `labelSize`, `classBound`, PR #65, Lauf 26). Kommentare, §8 und Abstract anpassen; die Asymptotik von A′ bleibt B.
2. **T01 Bush:** K. A. Bush, *Orthogonal arrays of index unity*, Ann. Math. Statist. 23 (1952) 426–434 (frei auf Project Euclid) im Original lesen; exakte Aussage und Parameterbereich zitieren, die Einleitung darauf stützen. Nicht erreichbar: TODO lassen.
3. **Aufbau:** Hauptsätze (A, A′, B, C, Ordnungskorollar) auf die ersten Seiten; den vollständigen B2-Beweis unverändert in einen Anhang verschieben.
4. **Bemerkung γ:** den elementaren Teil (Grenzwert, `γ ≤ q−1`) CKRS (Gl. (8)) zuordnen; Stelle im Original prüfen.
5. **Geltungsbereich:** In Abstract, Einleitung und offenen Problemen ausdrücklich: Ordnung `Θ(q^{t−1})` nur für `t ≥ 2q−2`; bei `t = q` stehen `q^{t−2}` (B2) und `q^{t−1}` (Rang) gegeneinander, offen.
6. **Turán-Bemerkung:** kurz die Gleichwertigkeit „Menge trifft jede Koordinaten-2-Fläche von `[q]^n`“ ⇔ `CA(N; n−2, n, q)` und damit die Lesart von `γ(q)` als Knoten-Turán-Dichte der vollen 2-Fläche; Li–Hao (`q = 3` offen) nennen. Keine Neuheitsaussage; `\todo{T05: Gemini-Literaturabgleich Turán ausstehend}`.
7. **T04 Bibliografie:** Metadaten aus frei zugänglichen Primärquellen vervollständigen (DOI, Band, Seiten); nichts erfinden; Lesestand-Vermerke beibehalten.

## Regeln

Keine neue Mathematik, Beweise nicht umschreiben außer Verschieben. Jede Änderung in der Änderungsliste mit Ort; offene TODOs auflisten. Kompilieren wie bei Fassung 1.
