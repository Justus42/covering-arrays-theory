# Manuskript R3/R4 F4 – Änderungsbericht

- Datum: 07.12.2026. Entwicklung: ChatGPT; Gegenlese/Abnahme: Claude.
- Basis: `docs/manuskript/r3r4_manuskript.tex` auf `main`, F3, Blob `2f5b56c75fa207c5e83d99d6952a9466d2c4696e`.
- Auftrag und sämtliche dort genannten Repo-Quellen gelesen: F3, `RAHMUNG_GEGENLESE_CHATGPT_2026-12-07.md` Teil 2, `NEUHEIT_ABNAHME_CLAUDE.md` (Turán, Volltext- und Bush-Nachträge), `F3_UND_GATE_ABNAHME_CLAUDE.md`.

## Änderungen

1. Titel wie im Auftrag; Abstract und Einleitung beginnen mit dem Treffen/Vermeiden voller Koordinaten-2-Flächen. Binärer Ausgangspunkt (Kostochka, Johnson–Entringer), nichtbinäre Literatur (Wang–Zhang–Feng, Li–Hao) und Abgrenzung von beliebigen Vierkreisen sind ausdrücklich genannt.
2. In §4.2 eigenes Korollar `cor:turan`: Existenz des Diagonalgrenzwerts, Komplementidentität und Ordnung `gamma(q) = Theta(1/q)`, `pi(q) = 1 - 1/q^2 - Theta(q^(-3))`. Ausschließlich Folgerung aus den F3-Schranken für `r=2` und dem bereits vorhandenen Grenzwertargument. Alphabetfolge `q=s+1` bzw. beschränkter Abstand `0 <= q-1-s <= G_0`; keine Behauptung für alle Alphabete. Endlicher Stärkebereich `t >= 2q-2` bleibt sichtbar. Die Kopplungskonstante 121/120 bleibt nachgeordnet, ohne neuen Beweis.
3. Literaturvergleich bleibt auf den dokumentierten Negativbefund beschränkt (Beleg D), jetzt einschließlich der Ordnungsaussage. Keine Prioritätsbehauptung. Rang-Klassengrenze, allgemeines `r`, R2-Anwendung und offene Exponenten bleiben erhalten.
4. T01 gemäß Auftrag redaktionell aufgelöst: Bush S. 427, 430–431 und 431–432 mit Voraussetzungen, Parität, Polynomkonstruktion, Leitkoeffizient und Stärke-3-Ausnahme. Bibliografie aktualisiert. Grundlage ist Claudes dokumentierte Originallektüre samt den Angaben im Auftrag, keine eigene neue Originallektüre.
5. T03 an die dokumentierte Gate-Abnahme angepasst; grüner Lauf auf `open-conjecture-targets/main` nach #70/#71 ausdrücklich als Platzhalter. Alte Commit-Pins bleiben historische Referenzen. T02 und T04 unverändert. Kein neuer Lean-Lauf, keine Änderung an Lean-Aussagen.

## Technische Prüfung

- Lokale F3-Kopie aus der Dateibibliothek: Git-Blob stimmt mit dem GitHub-Blob exakt überein.
- F3: 19 Seiten. F4: 20 Seiten (+1, innerhalb des Auftrags).
- F4 nach Entfernen von AUX/OUT zweimal mit `pdflatex -interaction=nonstopmode -halt-on-error r3r4_manuskript.tex`: Exitcodes 0/0. Im ersten Lauf erwartete unaufgelöste Referenzen; im zweiten keine undefinierten Zitate/Referenzen und keine erneute Rerun-Warnung. Eine bereits in F3 vorhandene Underfull-hbox-Warnung (badness 1728) bleibt; keine Overfull-hbox-Warnung.
- `git apply --check` und `git apply` auf separater F3-Kopie erfolgreich; `cmp` gegen die kompilierte F4-Quelle ohne Differenz. Prüfsummenabnahme durch Claude.
- Belegarten A/B/D erhalten; K3D-Kommentar an die zugehörige Bemerkung verschoben. Turán-Korollar als Prosa-Folgerung (B), nicht als separat Lean-formalisierter Satz gekennzeichnet. Keine neue mathematische Substanz; bestehende Hauptbeweise und B2-Anhang unverändert.

## Offen / Grenzen

T02 (Bai Two-block, Singer v1), T03 (Lauf-ID, Head-Commit und Logprüfung), T04 (Metadaten/Originalzugänge) bleiben offen. Bush-Angaben beruhen auf dem beauftragten Quellenstand; das Original wurde in diesem Durchgang nicht unabhängig eingesehen. Keine neue Literaturrecherche oder Lean-/CI-Prüfung. Das Repository wurde ausschließlich gelesen; keine Abnahme durch den Entwickler.
