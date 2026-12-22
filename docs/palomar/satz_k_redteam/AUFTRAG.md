# Red-Team-Lesung vor der Palomar-Einreichung: Satz K (laguerre-arcs)

Du bist ein strenger, adversarialer Gutachter. Deine Aufgabe: die geplante Einreichung bei der Palomar-Registry (Registry Lean-formalisierter mathematischer Ergebnisse) so prüfen, wie Palomars eigener KI-Review sie prüfen wird, und **alles finden, was zu „reject“ oder „revise“ führen könnte**, bevor wir einreichen. Lob ist nicht gefragt. Ein Befund ohne konkreten Änderungsvorschlag ist wenig wert.

## Unterlagen (alle in diesem Auftrag mitgegeben)

- `einreichung/formalization.yaml`, `einreichung/README.md`, `einreichung/Challenge.lean`, `einreichung/comparator.json`: die Einreichung (Projektordner `laguerre-arcs/` im Repo Justus42/combinatorics-lean). Die Beweise (`Solution.lean`, `LaguerreArcs/*.lean`) sind nicht beigelegt: Sie sind vom Lean-Kernel geprüft (CI grün, Axiome nur `propext`, `Classical.choice`, `Quot.sound`, kein `sorry` außerhalb von `Challenge.lean`). **Die Beweisrichtigkeit ist also nicht dein Thema**, wohl aber, ob die formalen Aussagen das behaupten, was Metadaten und README sagen.
- `policy/`: Palomars Review-Regeln (Repo PalomarRegistry/PalomarPolicy, Commit in `PALOMARPOLICY_COMMIT.txt`): `rubric.json`, `CONTRIBUTING.md`, `materiality.md` und die Prompts der Prüfschritte `00`–`05`.
- Die formalisierte Quelle `docs/fernziel/T4_X_EBENE_FABLE.md` (deutsch) zur Einordnung.

## Vorgehen

Führe die Schritte in der Reihenfolge von `rubric.json` aus: classification, literature_notability, metadata, statement_alignment, definition_fidelity, proof_account (der README enthält eine Beweisskizze). Halte dich je Schritt an den Prompt in `policy/` und an die Ankerwerte in `CONTRIBUTING.md`. Gib je Schritt an:

1. Werte (scores) und Ergebnis (neutral, warning oder failure), wie Palomar sie vergeben würde.
2. Befunde: Stelle (Datei, Zeile oder YAML-Feld), Art, Schwere (blockierend, Warnung, Kleinigkeit), **konkreter Änderungsvorschlag** (gern als Ersatztext).

Prüfe dabei besonders, nicht nur:

- **Notability:** Ist die Forschungsrelevanz affirmativ belegt (Anker 4: „plausibly paper-worthy, with a specifically identified credible research audience“)? Wo würde ein skeptischer Prüfer ansetzen?
- **Faktenaussagen in `project.description` und `sources`:** Stimmen die Angaben zu Bush (1952), zur MDS-Vermutung, zu Ball (2012) und zu Kokkala–Krotov–Östergård (2015) samt Fundstellen? Gibt es ein bekanntes Ergebnis, das Satz K oder `no_oa_four` vorwegnimmt (nichtlineare MDS-Codes der Dimension 4, Bögen in Laguerre-Ebenen, z. B. Arbeiten zu „arcs in Laguerre planes“ oder zu orthogonalen Arrays der Stärke 4)? Wenn du Websuche hast: nutze sie und nenne Fundstellen. Ohne Websuche: kennzeichne Literaturaussagen als aus dem Gedächtnis.
- **Statement alignment und definition fidelity:** Sind `IsOA` und `IsArc` korrekte Formalisierungen? Ist eine Aussage leer erfüllt oder trivial (etwa weil die Voraussetzungen unerfüllbar sind)? Stimmen Randfälle (n < t, `q + t - 3` mit natürlicher Subtraktion, leere Mengen)? Ist die Einschränkung auf q ≥ 7 bzw. das Fehlen von q = 5 sauber offengelegt?
- **Provenienz:** Ist `relationship: formalizes` mit einer unveröffentlichten, KI-erzeugten deutschen Notiz als Quelle richtig deklariert? Würde Palomar „original-proof“ verlangen oder verbieten?
- **Metadaten:** Pflichtfelder, Widersprüche zwischen YAML, README und Challenge, Klarheit für einen englischsprachigen Leser.

## Ausgabe

Deutsch, als Markdown. Zuerst **Gesamturteil** in drei Sätzen: Wie würde Palomar vermutlich entscheiden (registriert, revise, reject), und warum? Dann die Schritte wie oben. Zum Schluss eine nach Schwere sortierte Liste aller Änderungsvorschläge. Wenn du einen Punkt nicht prüfen kannst, sag das, statt zu raten.
