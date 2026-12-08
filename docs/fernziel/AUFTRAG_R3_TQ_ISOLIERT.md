# Auftrag J2 (ChatGPT): Isolierte schwere Flächen unter M3P (`t = q`)

**Ziel (eines):** Die letzte Bauweise ausschließen, die Satz T offen lässt: isolierte, dünn belegte schwere Flächen, deren Gitter fast nur aus Punkten vom Typ 2 bestehen. Dazu N5 (Dreibein) zu einem Lemma für alle solchen Konten verallgemeinern. Gelingt der Ausschluss nicht, die genaue Grenze benennen.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in der Lesebasis. Keine Literaturrecherche, keine Repo-Änderung. Lesebasis unter `docs/fernziel/`:
- `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`: §1 (a)–(d), L0, L1, Satz T, §7
- `claude/R3_TQ_ITERATION_FABLE.md`: Dreibein §2, N5
- `katalog/KATALOG_BILLIG.md` und `katalog/katalog_q5.csv`: billige 3-Schnitte
- `R3_TQ_M3P_NEIN_CHATGPT.md`: H2

**Definition M3P** wie in Auftrag G.

**Lage.** Der Katalog zeigt: Die billigsten 3-Schnitte ohne Zweierflächen und ohne Pins haben genau eine schwere Ebene je Richtung. Alle anderen Ebenen sind Singletons. Beispiele:
- `q = 4`, `ρ = 1`: Profil `[3/3/3]` dreimal.
- `q = 5`, `ρ = 6/5`: zwei Klassen dieser Art.

Das ist der lokale Kern des Dreibeins. N5 schließt nur dessen konkrete globale Anordnung aus, nämlich die komplementären Projektionen in einem 4-Schnitt durch ein Zentrum. L1 sagt: Zeugenpunkte in Singleton-Ebenen sind echt und in allen Schnitten gleich.

**Teilfragen (zwei):**
1. **Lemma.** Eine schwere Fläche `F` habe nur Singleton-Ebenen durch ihre Zeugenpunkte, und ihr Gitter liege fast ganz in Typ 2. Leite aus L1 und der Kopplung in den `q` Schnitten durch `F` eine Bedingung ab, die N5 verallgemeinert: Komplementarität oder Disjunktheit der Projektionen benachbarter schwerer Flächen. Beweise, dass solche Flächen in einem M3P-Konto nicht dicht genug liegen können. Gib `d ≥ c·q^{q−2}` mit `c > 4` an, oder die Ordnung.
2. **Grenze.** Gelingt Teil 1 nicht allgemein: Für welche Profilgröße `h` der schweren Flächen (`h = 3` wie im Katalog bis `h = (q−1)/2` wie im Dreibein) greift das Argument, und wo nicht?

**Prüfpflicht.** Das Lemma an echten Mengen prüfen. Es darf K2 und eine zufällige dichte Menge in `[q]^4` nicht ausschließen. Außerdem an den Katalogklassen `q = 5` ohne Zweier/Pin prüfen, ob ihre lokale Gestalt die Voraussetzungen erfüllt. Eigener Code für `q = 9`, Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Ist Teil 1 nicht bewiesen, nicht als Ausschluss ausgeben; liefere die Grenze nach Teil 2 und die Lücke in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_ISOLIERT_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: ausgeschlossen (Konstante oder Ordnung), Grenze bei `h = …` oder offen.
