> **Gemini-Antwort**
>
> - Modell: gemini-helium
> - Datum: 22.12.2026, 22:19
> - Batch: Auftrag gemini:batches/rzjfe5gv5f6o5rznwtfketu6dnlii5ns3w62, abgegeben 22.12.2026, 22:00, fertig 22.12.2026, 22:04; Suchgebühr voll angegeben (Batch-Rabatt nicht belegt)
> - Tokens: Eingabe 44.107 · Antwort 10.556 · Denken 22.508 · gesamt 77.171
> - Kosten unbekannt (kein Preis hinterlegt)
> - Denkstufe: high (thinking_level)
> - Speicherung bei Google: Projekteinstellung
> - Websuche (Google): an · 7 Suchanfragen: `Bespalov 2022 MDS odd`, `Bush odd t-2 OR t - 2 orthogonal array q 1 q t OR t q`, `Bush 1952 Orthogonal arrays of index unity Annals of Mathematical Statistics 426 434`, `if s is odd s t - 2 Bush OR Kounias`, `On sets of vectors of a finite vector space in which every subset of basis size is a basis Ball 201…` und 2 weitere · 8 Quellen
> - Suchgebühr: nicht in der Schätzung enthalten; 5.000 Suchen pro Monat frei (geteilt über alle Modelle ab Gemini 3), danach 0,014 US-$ je Suche (Preisstand 18.11.2026).
> - finishReason: STOP
> - Eingelesen: docs/palomar/satz_k_redteam/AUFTRAG.md (3.750 Zeichen), docs/palomar/satz_k_redteam/einreichung/formalization.yaml (11.817 Zeichen), docs/palomar/satz_k_redteam/einreichung/README.md (5.220 Zeichen), docs/palomar/satz_k_redteam/einreichung/Challenge.lean (4.351 Zeichen), docs/palomar/satz_k_redteam/einreichung/comparator.json (298 Zeichen), docs/palomar/satz_k_redteam/policy/rubric.json (4.348 Zeichen), docs/palomar/satz_k_redteam/policy/CONTRIBUTING.md (66.239 Zeichen), docs/palomar/satz_k_redteam/policy/materiality.md (6.105 Zeichen), docs/palomar/satz_k_redteam/policy/00-classification.md (1.779 Zeichen), docs/palomar/satz_k_redteam/policy/01-metadata.md (4.238 Zeichen), docs/palomar/satz_k_redteam/policy/02-statement-alignment.md (3.059 Zeichen), docs/palomar/satz_k_redteam/policy/03-definition-fidelity.md (3.154 Zeichen), docs/palomar/satz_k_redteam/policy/04-literature-notability.md (3.854 Zeichen), docs/palomar/satz_k_redteam/policy/05-proof-account.md (2.157 Zeichen), docs/palomar/satz_k_redteam/policy/PALOMARPOLICY_COMMIT.txt (41 Zeichen), docs/fernziel/T4_X_EBENE_FABLE.md (40.867 Zeichen)

---

## Gesamturteil

Palomar würde diese Einreichung voraussichtlich mit **`revision_required`** (oder im günstigsten Fall mit **`neutral` plus mehreren Warnungen**) bescheiden – ein **Reject wegen `notability`** ist unwahrscheinlich, weil Satz K und `no_oa_four` (Ausschluss nichtlinearer MDS-Codes der Dimension 4 der Länge `q + 2` für alle ungeraden `q ≥ 7`) klar forschungsrelevant und mit einer plausiblen Zielgruppe (Codierungstheorie, endliche Geometrie, Designtheorie) belegt sind. Zu einer Überarbeitung bzw. deutlichen Warnungen führen mehrere konkret nachweisbare Sach- und Konsistenzfehler: insbesondere die falsche Angabe, `oa_length_le` verbessere Bushs Schranke für *alle* `t ≥ 4` um eins (falsch für `t ≥ q`), die umgekehrte Ungleichungskette `Σ f(t) ≤ 0 = Σ f(k)` in der Beweisskizze des README, die widersprüchliche Beweisbeschreibung („couples two points of the putative arc“) in `project.description`, die ungeklärte Lücke bei `q = 9` zwischen `project.description` (`q ∈ {5, 7}`) und `review.notes` (`q ≥ 11` offen) sowie das Fehlen von **Kounias–Petros (1975)**, **Bisi–Rinaldi (2000)** und `related_formalizations` (`mds-q9`, `bush-excess`). Die formalen Aussagen in `Challenge.lean` selbst sind sauber, nicht leer erfüllt, nicht trivial und getreu formalisiert – die Schwächen liegen fast vollständig in Metadaten, Literaturkontext und Beweisskizze.

---

## Hinweise zu Prüfbarkeitsgrenzen

Folgende Punkte konnten anhand der mitgegebenen Dateien **nicht** geprüft werden:

- **Vollständigkeit des Repos:** `lean-toolchain`, `lakefile.toml`/`lakefile.lean`, `lake-manifest.json`, Wurzel-`LICENSE`, `Checks.lean`, `Additional.lean`, `tools/compare_statements.py`, `Solution.lean` und `LaguerreArcs/*.lean` liegen nicht vor. Daher können mechanische Anforderungen (SPDX-Abgleich, Mathlib-Pin vs. `verso-toolchains.json`, Modul-Header außerhalb von `Challenge.lean`, 10.000-Zeilen-Limit, Freiheit von `native_decide`/konkreten Berechnungen in `Solution.lean`) nicht verifiziert werden.
- **Externe Quellen im Repo `Justus42/covering-arrays-theory`:** Weder `T4_GEGENLESE_SATZ_K_DOT.md` (insb. K3 und SHA-256) noch `T4_SATZ_K_FALSIFIKATION_OPUS.md` noch `GDR_LITERATURWACHE_SATZ_K.pdf` sind beigefügt (Palomars Reviewer arbeitet im Übrigen ebenfalls offline und kann externe Links nicht abrufen).
- **Inhalt von Bisi–Rinaldi (2000) und Kounias–Petros (1975):** Bibliographische Daten sind per Websuche bestätigt; die exakten Volltexte konnten nicht geöffnet werden.

---

## Schritt 1: `classification`

**Werte:** `classification: 5` · **Ergebnis:** `neutral`

Geprüfte Codes (`codes_checked`):
`arxiv:math.CO`, `arxiv:cs.IT`, `msc2020:51B15`, `msc2020:05B15`, `msc2020:94B65`, `msc2020:51E21`.

Alle sechs Codes treffen exakt den Gegenstand (`51B15` Laguerre-Geometrien, `05B15` Orthogonale Arrays, `94B65` Codierungsschranken, `51E21` `k`-Bögen/Ovale; `math.CO` Kombinatorik, `cs.IT` Codierungstheorie). Keine offenkundige Fehlzuordnung; **keine Befunde**.

---

## Schritt 2: `literature_notability`

**Werte:** `notability: 4` · `literature: 3` · **Ergebnis:** `warning` *(Risiko für `revision_required` durch den Bush-Fehler)*

> **Hinweis zur Produktions-Notability:** Palomar prüft `literature_notability` als *zweiten* Schritt und bricht bei `notability < 4` sofort ab (`rejected`). Beide Tests aus `CONTRIBUTING.md` §1 sind hier erfüllt:
> 1. **Paper-Würdigkeit:** Der feldfreie Ausschluss von `(q+1)`-Bögen in *beliebigen* (auch nicht-miquelschen) Laguerre-Ebenen ungerader Ordnung `q ≥ 7` und daraus der Ausschluss nichtlinearer `(q+2, q^4, q-1)_q`-MDS-Codes für alle ungeraden `q ≥ 7` ist ein klassisch publikationsfähiges Ergebnis (JCTA, *Des. Codes Cryptogr.*, *IEEE Trans. Inf. Theory*).
> 2. **Glaubwürdige Zielgruppe:** Ausdrücklich benannt (*"researchers in coding theory, finite geometry and combinatorial design theory"*).
>
> **Wo ein skeptischer Prüfer ansetzt:** (a) Weil keine nicht-miquelsche Laguerre-Ebene ungerader Ordnung bekannt ist, fällt Satz K für alle *bekannten* Ebenen unter Bisi–Rinaldi (2000) – genau diese Arbeit fehlt in `formalization.yaml`, obwohl `no_oa_four` (nichtlineare MDS-Codes) von der Miquel-Frage unabhängig und damit eigenständig stark bleibt. (b) In `project.description` werden `Kokkala–Krotov–Östergård (2015)` und `Ball (2012)` sauber zitiert, aber **Kounias–Petros (1975)** (`q = 5`) und die Klärung von **`q = 9`** fehlen. (c) Die behauptete Verbesserung der Bush-Schranke gilt nur für `4 ≤ t < q`. (d) Die KI-gestützte Prioritätssuche ist nicht von einem menschlichen Fachmann geprüft; ein offline prüfendes Modell kann sie nicht als Beweis werten.

**Faktencheck der zitierten Literatur (per Websuche):**
- **Bush (1952):** Titel *„Orthogonal arrays of index unity“*, *Annals of Mathematical Statistics* 23 (1952), Heft 3, S. 426–434 — **korrekt**. Aussage `n ≤ q + t - 2` für ungerades `q > t ≥ 3` ist korrekt; **aber** für `q ≤ t` bewies Bush die stärkere Schranke `n ≤ t + 1`!
- **Kokkala, Krotov, Östergård (2015):** Titel *„On the classification of MDS codes“*, *IEEE Trans. Inf. Theory* 61(12) (2015), S. 6485–6492; `arXiv:1411.5822` — **korrekt**. Ergebnis: Jeder `(k+d-1, q^k, d)_q`-Code mit `k ≥ 3, d ≥ 3, q ∈ {5, 7}` ist äquivalent zu einem linearen Code derselben Parameter. Für `t = k = 4, n = q + 2` ist `d = q - 1` (`4` bzw. `6`, also `≥ 3`), somit schließt dies `n = q + 2` für `q ∈ {5, 7}` tatsächlich aus.
- **Ball (2012):** Titel *„On sets of vectors of a finite vector space in which every subset of basis size is a basis“*, *J. Eur. Math. Soc.* 14(3) (2012), S. 733–748 — **korrekt**. Beweist `n ≤ q + 1` für `k ≤ p` über `𝔽_q` (`q = p^h`), also insbesondere die MDS-Vermutung für lineare Codes über Primkörpern.
- **Vorwegnahme von Satz K / `no_oa_four`:** Bei gezielter Websuche nach nichtlinearen MDS-Codes der Dimension 4 der Länge `q + 2` (ungerades `q`), `OA(q^4, q+2, q, 4)` und `(q+1)`-Bögen in allgemeinen Laguerre-Ebenen ungerader Ordnung wurde **kein** Ergebnis gefunden, das Satz K oder `no_oa_four` für allgemeines ungerades `q ≥ 7` vorwegnimmt (Bespalov 2022 behandelt den Fall `(q+2, q^{q-1}, 4)_q`, d. h. Mindestabstand `d = 4` / Ko-Dimension 4, nicht Dimension 4; Bisi–Rinaldi 2000 ist laut `T4_X_EBENE_FABLE.md` auf miquelsche Ebenen beschränkt). Da keine Volltextdatenbanken (zbMATH/MathSciNet) durchsucht wurden, bleibt das ein Nicht-Fund, kein Prioritätsbeweis.

### Befunde in Schritt 2

1. **`formalization.yaml` (`project.description` & `sources[1].note`)** · *Faktenfehler / Überbehauptung* · **Schwere: blockierend (bzw. mindestens starke Warnung)**
   - **Problem:** `project.description` behauptet: `(oa_length_le) for odd q >= 7 and t >= 4 an index-one orthogonal array of strength t over q symbols has at most q + t - 3 columns, one less than Bush's bound.` Dieselbe Aussage steht in `sources[1].note`: `Bush's bound; oa_length_le improves it by one for odd q >= 7 and t >= 4.`
   - Das ist für **`t ≥ q`** **falsch**. Bush (1952) zeigt für `q ≤ t` die Schranke **`n ≤ t + 1`**. Für jedes `q ≥ 7` und `t ≥ q` (z. B. `q = 7, t = 7`) gilt `t + 1 = 8 < 11 = q + t - 3`: Die Schranke von `oa_length_le` ist dort um `q - 4 ≥ 3` Spalten **schwächer** als Bushs Schranke.
   - **Änderungsvorschlag (`project.description`):**
     > `(oa_length_le) for odd q >= 7 and t >= 4 an index-one orthogonal array of strength t over q symbols has at most q + t - 3 columns, improving Bush's bound by one in the range 4 <= t < q (for t >= q Bush's bound n <= t + 1 is stronger).`
   - **Änderungsvorschlag (`sources[1].note`):**
     > `"Bush's bound (n <= q + t - 2 for odd q > t >= 3, and n <= t + 1 for q <= t); oa_length_le improves it by one for odd q >= 7 and 4 <= t < q."`

2. **`formalization.yaml` (`sources` & `project.description`)** · *Fehlende einschlägige Vorarbeiten (Kontext)* · **Schwere: Warnung**
   - **Problem:** Sowohl **Kounias & Petros (1975)** (schließt `OA(5^4, 7, 5, 4)`, d. h. `q = 5, t = 4, n = 7`, schon 40 Jahre vor Kokkala–Krotov–Östergård aus; in `T4_X_EBENE_FABLE.md` zitiert!) als auch **Bisi & Rinaldi (2000)** (*Arcs in Laguerre Planes*, *Pure Math. Appl.* 11(1), 23–32; in `T4_X_EBENE_FABLE.md` für den miquelschen Fall zitiert!) fehlen vollständig in `sources` und `project.description`. Ein Fachgutachter in endlicher Geometrie bzw. Designtheorie wird beide sofort vermissen – insbesondere weil `review.notes` selbst schreibt, dass keine nicht-miquelsche Laguerre-Ebene ungerader Ordnung bekannt ist.
   - **Änderungsvorschlag:** Beide Einträge als `relationship: background` in `sources` aufnehmen (bei Bisi–Rinaldi ehrlich vermerken, falls nur sekundär/Abstract eingesehen wurde, gemäß Palomars Regel zu `unconfirmable`/nicht eingesehenen Quellen).
     ```yaml
     - title: "Orthogonal arrays of strength three and four with index unity"
       authors: ["S. Kounias", "C. I. Petros"]
       type: paper
       location: "Sankhyā B 37 (1975) 228-240"
       relationship: background
       note: "Rules out the case q = 5, t = 4, n = 7 prior to Kokkala-Krotov-Östergård (2015). Not used in the proof."
       author_endorsement: not-contacted
     - title: "Arcs in Laguerre Planes"
       authors: ["C. Bisi", "G. Rinaldi"]
       type: paper
       location: "Pure Mathematics and Applications 11 (2000), no. 1, 23-32"
       relationship: background
       note: "Studies k-arcs in Laguerre planes (reported in secondary notes as ruling out (q+1)-arcs in miquelian planes of odd order q >= 5; full text not directly consulted for this entry). Not used in the proof."
       author_endorsement: not-contacted
     ```

3. **`formalization.yaml` (`project.description` vs. `review.notes`)** · *Inkonsistenter Literaturstand (`q = 9`)* · **Schwere: Warnung**
   - **Problem:** `project.description` nennt nur `q in {5, 7}` als ausgeschlossen (`Kokkala, Krotov and Östergård (2015)`). `review.notes` (4) sagt hingegen: `which lists the non-linear case for odd q >= 11 as open`. Der Grund (`q = 9` durch das Schwesterprojekt `mds-q9` im selben Repo ausgeschlossen, vgl. `README.md` Zeile 3 und `T4_X_EBENE_FABLE.md` §4) wird nirgends erklärt.
   - **Änderungsvorschlag (`project.description`):** Nach `Kokkala, Krotov and Östergård (2015), using computer classification` ergänzen:
     > `and q = 9 was ruled out separately in the sibling formalization mds-q9 of this repository (see related_formalizations);`
     (falls `mds-q9` tatsächlich `OA(9^4, 11, 9, 4)` ausschließt – sonst exakt angeben, warum `review.notes` erst ab `q >= 11` von offen spricht!).

4. **`formalization.yaml` (`project.description`)** · *Ungenaues „for all odd q“* · **Schwere: Kleinigkeit**
   - **Problem:** `no argument for all odd q was known` ist unpräzise, weil `q = 3` ein Gegenbeispiel ist (`sanity_oa_four_three`).
   - **Änderungsvorschlag:** `no argument for all odd q >= 5 (or all sufficiently large odd q) was known.`

5. **`formalization.yaml` (`sources[2].note`)** · *Präzisierung Kokkala–Krotov–Östergård* · **Schwere: Kleinigkeit**
   - **Problem:** `every non-linear MDS code with k >= 3 and d >= 3` → Originalaussage gilt für *jeden* `(k+d-1, q^k, d)_q`-Code mit `k ≥ 3, d ≥ 3, q ∈ {5, 7}` (und ergänzt Issue 12 sowie DOI).
   - **Änderungsvorschlag:** `location: "IEEE Transactions on Information Theory 61(12) (2015) 6485-6492; doi:10.1109/TIT.2015.2488659; arXiv:1411.5822"`, `note: "...every (k+d-1, q^k, d)_q MDS code with k >= 3 and d >= 3 is equivalent to a linear one..."`

6. **`formalization.yaml` (`project.description`)** · *Ungenaues „dimension 4“ für nichtlineare Codes* · **Schwere: Kleinigkeit**
   - **Problem:** Nichtlineare Codes haben im strengen Sinn keine Dimension, sondern Größe `q^4` (`log_q M = 4`).
   - **Änderungsvorschlag:** `of dimension 4` → `of size q^4 (strength 4)`.

7. **`formalization.yaml` (`sources[3].note`)** · *Präzisierung Ball (2012)* · **Schwere: Kleinigkeit**
   - **Änderungsvorschlag:** `location: "Journal of the European Mathematical Society 14(3) (2012) 733-748; doi:10.4171/JEMS/316"`, `note: "Proves n <= q + 1 for linear MDS codes of dimension k <= p over F_q (q = p^h), settling the MDS conjecture over prime fields. Not used in the proof."`

---

## Schritt 3: `metadata`

**Werte:** `clarity: 3` · `provenance: 3` · **Ergebnis:** `warning`

**Positive Prüfungen:**
- Pflichtfelder sind vorhanden und sinnvoll befüllt (`version: "v0.4"`, `project.name` 136 Zeichen ≤ 300, `project.description` ca. 2.300 Zeichen ≤ 10.000, `project.license`, `classification`, `automation.methods` mit `method: agent`, `review.status: "agent-reviewed"`).
- **Menschliche Autorschaft (`CONTRIBUTING.md` §3.1):** `project.authors` und `project.responsible_maintainers` enthalten **nur** den Menschen `Justus Jeserigk`; KI-Modelle sind vorbildlich ausschließlich in `automation.methods` und `review` genannt. Kein Verstoß gegen die Leiden-Declaration-Regel!
- **Provenienz (`relationship: formalizes`):** Nach `CONTRIBUTING.md` §3.2 ist `type: original-proof` **nur** zu verwenden, wenn die Formalisierung die *erste* Darstellung des Ergebnisses ist. Da Satz K samt Beweis bereits zuvor in einer per Commit-SHA und SHA-256 gepinnten öffentlichen Datei (`Justus42/covering-arrays-theory@2e387f92...:docs/fernziel/T4_X_EBENE_FABLE.md`) präsentiert wurde, ist `result_origin: source-based` mit `type: other` und `relationship: formalizes` **schema- und regelkonform** – `original-proof` wäre hier sogar falsch!

### Befunde in Schritt 3

1. **`formalization.yaml` (fehlendes Feld `related_formalizations`)** · *Offengelegte frühere Formalisierungen nicht strukturiert erfasst* · **Schwere: Warnung**
   - **Problem:** Sowohl `formalization.yaml` (Kommentar Zeile 3) als auch `README.md` (Zeile 3, 7–8) nennen die Geschwister-Formalisierungen `bush-excess` (laut Angabe bereits in Palomar registriert!) und `mds-q9`. Nach `CONTRIBUTING.md` §3.3 ist ein fehlender `related_formalizations`-Eintrag für offengelegte frühere Formalisierungen eine **Warnung** (kein Blocker).
   - **Änderungsvorschlag:** `related_formalizations` ergänzen (mit `id`, `relationship` aus `{builds-on, adapts, independent, supersedes, other}` und `note`):
     ```yaml
     related_formalizations:
       - id: "Justus42/combinatorics-lean (bush-excess)"
         relationship: other
         note: "Separate registered Palomar entry in the same repository proving Bush-excess results; same Lean/Mathlib toolchain, independent proof."
       - id: "Justus42/combinatorics-lean (mds-q9)"
         relationship: other
         note: "Sibling project in the same repository handling q = 9 separately (note: clarify whether it covers OA(9^4, 11, 9, 4) or a related case)."
     ```

2. **`formalization.yaml` (`sources[0]`)** · *Zwei verschiedene Quelldokumente und Autorschafts-Vermerk vermischt* · **Schwere: Warnung**
   - **Problem:** `sources[0]` bündelt zwei getrennte Dateien mit unterschiedlicher KI-Session-Provenienz (`T4_X_EBENE_FABLE.md` von Claude/Fable und `T4_GEGENLESE_SATZ_K_DOT.md` von ChatGPT/Dot) in **einem** Eintrag, obwohl `sources[0].note` schreibt *„The formalization follows the read-through“* und `alignment` auf `K3 of the read-through` verweist. Zudem trägt `T4_X_EBENE_FABLE.md` im Kopf `Fable (Claude Code)` (und nennt Justus Jeserigk nicht), während `sources[0].authors` nur `Justus Jeserigk` listet.
   - **Änderungsvorschlag:** In zwei Einträge aufspalten und jeweils im `note` transparent auf das Session-Label im Dokumentkopf hinweisen:
     ```yaml
     - title: "t = 4: Was die Kopplung in der Zweiertreffer-Ebene erzwingt (Satz K) [Theorem K]"
       authors: ["Justus Jeserigk"]
       type: other
       relationship: formalizes
       location: "Justus42/covering-arrays-theory@2e387f921ff70ad1bee1a3fdb981a25dbfab4e70:docs/fernziel/T4_X_EBENE_FABLE.md (sections 1-4; in German; SHA-256 dcde1e2b6d767698a00f42786e381f0cf27fa908e23d10934ff5258767ef8b33)"
       note: "Unpublished AI-assisted research note (document header carries AI session label 'Fable (Claude Code)'); not peer reviewed. First presentation of Satz K and its corollaries."
       author_endorsement: participated
     - title: "Read-through of Satz K (T4_GEGENLESE_SATZ_K_DOT.md)"
       authors: ["Justus Jeserigk"]
       type: other
       relationship: background
       location: "Justus42/covering-arrays-theory@2e387f921ff70ad1bee1a3fdb981a25dbfab4e70:docs/fernziel/T4_GEGENLESE_SATZ_K_DOT.md (in German; SHA-256 539ae54b58851d2cb92558c883d7026ad8420e7797b51a5d89dc10974854b1aa)"
       note: "Unpublished AI-generated read-through (ChatGPT session 'Dot') writing out every count and K3 used by the Lean formalization; not peer reviewed."
       author_endorsement: participated
     ```
     *(Alternativ `formalizes` am Read-through und `background` an Fables Entwurf, je nachdem welcher Fassung die Beweisstruktur enger folgt.)*

3. **`formalization.yaml` (`project.authors`)** · *Ältere Mapping-Form statt v0.4-String-Form* · **Schwere: Kleinigkeit**
   - **Problem:** `CONTRIBUTING.md` §3.1 empfiehlt für neue Dateien die String-Form (`- "Justus Jeserigk"`), akzeptiert die Mapping-Form mit `orcid` aber noch aus Kompatibilitätsgründen.
   - **Änderungsvorschlag:** Entweder bewusst behalten (um die ORCID zu dokumentieren) oder in `- "Justus Jeserigk"` ändern und die ORCID separat im `acknowledgements`/Notizfeld führen.

4. **`formalization.yaml` / `README.md` / `Challenge.lean`** · *Deutsche Begriffe für englischsprachiges Publikum* · **Schwere: Kleinigkeit**
   - **Problem:** `Satz K`, `Folgerung 2/3` (`alignment`), `Source (Dot)` (`README.md` Zeile 55) und `(Berührung)` (`README.md` Zeile 47) sind ohne kurze englische Einordnung für internationale Leser leicht holprig. Zudem wird `Dot` im README nirgends als Session-Label von `T4_GEGENLESE_SATZ_K_DOT.md` eingeführt.
   - **Änderungsvorschlag:** Bei Erstnennung `Satz K` als `Theorem K (German: "Satz K")` glossieren; `Folgerung 2/3` durch `Corollary 2/3 (Folgerung 2/3)` ergänzen; im README `Source (Dot)` als `Section in T4_GEGENLESE_SATZ_K_DOT.md ("Dot" read-through)` benennen und `(Berührung)` streichen oder durch `(German: Berührung)` markieren.

5. **`formalization.yaml` (`review.notes` & `project.description`)** · *Klarstellung `project.description` vs. „for every odd q“* · **Schwere: Kleinigkeit**
   - **Problem:** Der Satz `This project proves in Lean 4 with Mathlib, for every odd q, ...` leitet drei Aussagen ein, von denen zwei (`no_oa_four`, `oa_length_le`) `7 ≤ q` voraussetzen.
   - **Änderungsvorschlag:** `for every odd q,` streichen (die Schranke steht ohnehin explizit bei jedem der drei Theoreme).

---

## Schritt 4: `statement_alignment`

**Werte:** `statement_alignment: 4` · **Ergebnis:** `neutral` *(sofern der Bush-Fehler schon in Schritt 2 verbucht wurde; andernfalls `warning` hier)*

Geprüfte Deklarationen (`declarations_checked`):
`LaguerreArcs.no_arc`, `LaguerreArcs.no_oa_four`, `LaguerreArcs.oa_length_le` (`definition_names: []`).

**Einzelprüfung:**
- **`LaguerreArcs.no_arc`:** `∀ (q : ℕ), Odd q → ∀ (L : Finset (Fin (q + 1) → Fin q)), IsOA 3 L → ∀ K : Fin (q + 1) → Fin q, IsArc L K → q ≤ 5`.
  - Randfall `q = 1`: `n = q + 1 = 2 < 3`, sodass `IsOA 3 L` leer erfüllt ist; Konklusion `1 ≤ 5` gilt trivial (harmlos).
  - Für `q ≥ 3`: `n = q + 1 ≥ 4 ≥ 3`, `Odd q` ⇒ `q ≥ 1` (`Fin q` nichtleer). `IsOA 3 L` erzwingt `L.card = q^3` und Eindeutigkeit durch je 3 nicht-parallele Punkte. Für `q = 3` ist die Erfüllbarkeit durch `sanity_three` belegt; für jede ungerade Primzahlpotenz `q ≥ 7` existieren miquelsche Laguerre-Ebenen (`IsOA 3 L`), sodass der Satz **nicht** wegen Unerfüllbarkeit der Ebenen-Definition leer ist.
- **`LaguerreArcs.no_oa_four`:** `∀ (q : ℕ), Odd q → 7 ≤ q → ∀ C : Finset (Fin (q + 2) → Fin q), ¬ IsOA 4 C`.
  - `q ≥ 7` ⇒ `n = q + 2 ≥ 9 ≥ 4`, `Fin q` nichtleer. `IsOA 4 C` ist echt und nicht leer; entspricht genau der Nichtexistenz eines `(q+2, q^4, q-1)_q`-Codes. Das Fehlen von `q = 5` ist in `Challenge.lean`, `README.md` und `formalization.yaml` sauber offengelegt.
- **`LaguerreArcs.oa_length_le`:** `∀ (q t n : ℕ), Odd q → 7 ≤ q → 4 ≤ t → ∀ C : Finset (Fin n → Fin q), IsOA t C → n ≤ q + t - 3`.
  - Natürliche Subtraktion `q + t - 3`: Wegen `q ≥ 7` und `t ≥ 4` ist `q + t ≥ 11 > 3`, also **kein Unterlauf/Abschneiden**.
  - Randfall `n < t`: `IsOA t C` ist leer erfüllt für jedes `C` (auch `C = ∅`), aber `n < t < q + t - 3` gilt ohnehin (harmlos).
  - Die Behauptung in `project.description` („one less than Bush's bound“ für *alle* `t ≥ 4`) wurde bereits unter Schritt 2 gemeldet und wird nach Palomars Einmal-Melde-Regel (`materiality.md`) hier nicht wiederholt.

**Befunde in Schritt 4:** Keine neuen Befunde (der Bush-Befund aus Schritt 2 deckt die einzige Diskrepanz bereits ab).

---

## Schritt 5: `definition_fidelity`

**Werte:** `definition_fidelity: 5` · `auditability: 5` · `trust_level: high` · **Ergebnis:** `neutral`

Geprüfte Deklarationen (`declarations_checked`):
`LaguerreArcs.no_arc`, `LaguerreArcs.no_oa_four`, `LaguerreArcs.oa_length_le`.

**Prüfung:**
- **`Challenge.lean`:** 82 Zeilen (weit unter der 300-Zeilen-Warnung und 1.000-Zeilen-Obergrenze), nutzt Leans Modulsystem (`module`, `public import Mathlib`, `@[expose] public section`), importiert **nur** Mathlib ⇒ `trust_level: high`.
- **`IsOA`:** `∀ S : Finset (Fin n), S.card = t → ∀ a : Fin n → Fin q, ∃! w, w ∈ C ∧ ∀ j ∈ S, w j = a j`.
  - Für `q ≥ 1` und `n ≥ t` exakt äquivalent zur Standarddefinition eines orthogonalen Arrays der Stärke `t` und Index 1 (jede Funktion `S → Fin q` lässt sich auf `Fin n → Fin q` fortsetzen, weil `Fin q` nichtleer ist; somit ist die Projektion `C → (S → Fin q)` bijektiv und `C.card = q^t`). Da `C` ein `Finset` ist, gibt es keine doppelten Zeilen (was bei Index 1 ohnehin für `n ≥ t` ausgeschlossen wäre).
  - Für `n < t` leer erfüllt; in allen drei Theoremen harmlos (vgl. Schritt 4).
  - Die Wahl des Alphabets `Fin q` schränkt die Allgemeinheit nicht ein (Umbenennung der Symbole).
- **`IsArc`:** `∀ w ∈ L, (Finset.univ.filter fun j => w j = K j).card ≤ 3`.
  - Da eine Transversale der `q + 1` Erzeuger genau eine Funktion `K : Fin (q + 1) → Fin q` ist und die Punkte auf `w` die Paare `(j, w j)` sind, zählt der Filter exakt `|w ∩ K|`. Keine versteckten Einschränkungen, keine Umdefinition.
- **Keine manipulierten Definitionen, keine `definition_names`-Lücken.** (`comparator.json` enthält genau die drei Theoreme und die drei Standardaxiome `propext`, `Quot.sound`, `Classical.choice`.)

**Befunde in Schritt 5:** Keine.

---

## Schritt 6: `proof_account`

**Werte:** `proof_alignment: 3` *(vorläufig – `Solution.lean` liegt nicht vor)* · **Ergebnis:** `warning`

*(Hinweis: Eine vollständige Prüfung gegen `Solution.lean` und `LaguerreArcs/*.lean` ist mangels beigefügtem Beweiscode nicht möglich. Die folgenden Befunde betreffen rein interne Widersprüche zwischen den beigelegten Beweisskizzen und `T4_X_EBENE_FABLE.md`.)*

### Befunde in Schritt 6

1. **`README.md` (Zeile 64)** · *Mathematischer Vorzeichen-/Richtungsfehler in der Beweisskizze* · **Schwere: blockierend (bzw. klare Warnung)**
   - **Problem:** Der Absatz *„Deviation from the paper proof“* schreibt:
     > `Steps 3 and 5 only need inequalities between the moments: Σ t ≤ Σ k, Σ C(k,2) ≤ Σ C(t,2), Σ C(t,3) ≤ Σ C(k,3) and Σ t k ≤ Σ k; with the parity coupling (Lemma P) the chain Σ f(t) ≤ 0 = Σ f(k) then closes, which forces t ≤ 3 and equality of all moments (arith_core).`
   - **Prüfung:** Mit `f(t) = [t odd] - t + 2 C(t,2) - 4 C(t,3)` folgt aus `Σ t ≤ Σ k`, `Σ C(k,2) ≤ Σ C(t,2)`, `Σ C(t,3) ≤ Σ C(k,3)` und `Σ [t odd] = Σ [k odd]` nicht `Σ f(t) ≤ Σ f(k)`, sondern umgekehrt **`Σ f(k) ≤ Σ f(t)`**! Und punktweise gilt `f(t) ≤ 0` (mit `< 0` für `t ≥ 4`), also **`Σ f(t) ≤ 0`**. Die Kette lautet daher **`0 = Σ f(k) ≤ Σ f(t) ≤ 0`**, nicht `Σ f(t) ≤ 0 = Σ f(k)`.
   - **Änderungsvorschlag (`README.md`, Zeile 64):**
     > `with the parity coupling (Lemma P) and the pointwise bound f(t) ≤ 0 (strict for t ≥ 4), the chain 0 = Σ f(k) ≤ Σ f(t) ≤ 0 then closes, which forces t ≤ 3 and equality of all moments (arith_core).`
     *(Außerdem zur Lesbarkeit kurz `f(t) = [t odd] − t + 2 C(t,2) − 4 C(t,3)` definieren, da `f` im README bislang unbestimmt verwendet wird!)*

2. **`formalization.yaml` (`project.description`)** · *Falsche Beschreibung der Beweisidee* · **Schwere: Warnung**
   - **Problem:** `project.description` schreibt:
     > `The proof couples two points of the putative arc: a parity rule for the circles tangent at one point, a covariance identity between tangent and secant counts, and a moment computation that forces q <= 5.`
   - **Prüfung:** Weder `README.md` noch `T4_X_EBENE_FABLE.md` (§§2–3) koppeln „zwei Punkte des vermuteten Bogens“! Der Beweis von Satz K fixiert **einen** Punkt `P` des Bogens `K` und koppelt für jeden Kreis `E` außerhalb von `P` die Zahl `t(E)` der Tangenten an `K` in `P`, die `E` berühren, mit der Schnittzahl `k(E) = |E ∩ K|`. (Die „zwei Fixpunkte“ aus `T4_X_EBENE_FABLE.md` stammen aus dem Code-Bild mit `t = 4`: dort ist der zweite Punkt `R = (s, b)`, der die Schicht/Laguerre-Ebene festlegt – und er liegt ausdrücklich **nicht** auf `K`, da `K_s = i ≠ b`.) Außerdem zeigt die Abweichung in `README.md`, dass Schritt 4 im Lean-Beweis keine „covariance identity“, sondern eine *Ungleichung* `Σ t k ≤ Σ k` verwendet.
   - **Änderungsvorschlag (`project.description`):**
     > `The proof fixes one point P of the putative arc and compares, for every circle E not through P, the number t(E) of tangents at P touching E with the intersection count k(E) = |E ∩ K|: a parity congruence t(E) ≡ k(E) (mod 2), moment bounds between t and k, and an upper bound on Σ t(E) k(E) force q <= 5.`

---

## Nach Schwere sortierte Liste aller Änderungsvorschläge

### Blockierend / dringend vor Einreichung beheben
1. **Bush-Schranke in `formalization.yaml` (`project.description` & `sources[1].note`) einschränken:** `oa_length_le` verbessert Bush (1952) nur für **`4 ≤ t < q`** um eins; für `t ≥ q` ist Bushs Schranke `n ≤ t + 1` stärker.
2. **Ungleichungskette in `README.md` (Zeile 64) korrigieren:** `Σ f(t) ≤ 0 = Σ f(k)` → **`0 = Σ f(k) ≤ Σ f(t) ≤ 0`**, und `f(t)` kurz definieren.

### Warnungen (stark empfohlen)
3. **Beweisskizze in `formalization.yaml` (`project.description`) korrigieren:** Nicht „couples two points of the putative arc“ und „covariance identity“, sondern ein Fixpunkt `P ∈ K`, Vergleich von `t(E)` und `k(E)` über Parität, Momentungleichungen und Schranke für `Σ t k`.
4. **Fehlende Vorarbeiten in `sources` (und kurz in `project.description`) nachtragen:** **Kounias & Petros (1975)** (`q = 5`) und **Bisi & Rinaldi (2000)** (miquelsche Laguerre-Ebenen).
5. **`q = 9`-Lücke schließen:** In `project.description` erklären, warum `review.notes` erst ab `odd q >= 11` von offen spricht (Rolle von `mds-q9`).
6. **`related_formalizations` in `formalization.yaml` ergänzen:** Mindestens `bush-excess` und `mds-q9` mit passender `relationship` und `note`.
7. **`sources[0]` aufspalten:** `T4_X_EBENE_FABLE.md` (Fable/Claude) und `T4_GEGENLESE_SATZ_K_DOT.md` (Dot/ChatGPT) als getrennte Einträge führen und die Session-Labels im Dokumentkopf jeweils im `note` erwähnen.

### Kleinigkeiten
8. **`project.description`:** `no argument for all odd q was known` → `for all odd q >= 5 (or all sufficiently large odd q)`; einleitendes `for every odd q,` streichen; `dimension 4` → `size q^4 (strength 4)`.
9. **`sources[2].note` & `sources[3].note`:** DOIs/Heftnummern ergänzen; bei Kokkala–Krotov–Östergård „every `(k+d-1, q^k, d)_q` MDS code“ (nicht nur „non-linear“); bei Ball (2012) `k ≤ p` präzisieren.
10. **Englische Lesbarkeit:** `Satz K` als `Theorem K`, `Folgerung 2/3` als `Corollary 2/3`, `Source (Dot)` im README als Verweis auf `T4_GEGENLESE_SATZ_K_DOT.md` kennzeichnen, `(Berührung)` bereinigen.
11. **`project.authors`:** Optional auf die v0.4-String-Form umstellen (Mapping-Form mit ORCID bleibt aber kompatibel).

---

Quellen der Websuche (Google) – fremde Angaben, ungeprüft, in Googles Reihenfolge. Die Links laufen über Google und können verfallen.

1. `projecteuclid.org` – <https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFT8f6rv9KReM8z_G2f6Quwxd18ceyhlp5XFLUxbV17yin8enbsXmxCVQwT-dH_BQ6DwJ3sEsh4pFYSGbJqEDwCuLv0_mmeljffmWNFiNS3eIlbOerZzpDk5N7IoxptWOg7yunupXXjU3reiaS4FbBWVgvKJA-h6YoqtTskYGXLFrmQ8IQxLi8cIy0j-gApS7Dv0b2NnxYA9LSGEF3LaHUOIVogulL8__pCui4ycZCuVXFv5FonCFCUtoCJbTZDmRZH5zVCIQhwkNQXtQ==>
2. `tue.nl` – <https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCpkbBVXSyN0uinaN4B4qJQuW48qBcAf4NvWFvFO7_PxgMTC3Jh2Supj2F7ejxCublU0Ho_NIln1dnFATB_gFpJRMuE2UNch0zBaGqDH8dpqlLYUgYIAcaVXSHXPsDvPpd_oYIMg==>
3. `dokumen.pub` – <https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGF3pcqJ-DVTVlEkG0kyvoCr5_m5c1kKm6SqkWigYOcDobyf0ekQo-L6Jd--bGjhxSWfjQGex4slTKteI6csvE62pr5E1B5fkCBxpWJsAYd2FbIMEgWg8afC3OHZQaBzd2JCo2MhY9QUMQm6ZD-jMGWanF_6NnbbXlEzuGLDovwElLwyMlmnhNGJ2-ViIh_f1Lb4zAozbyqccmG8cAv1Mm-iglPlH8f264_>
4. `arxiv.org` – <https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGFX8UHZgmsU9NOVbfAhV6YSE5q5wB64Jw1m_lGULzv-jlMwsCDAMZH0HwO6Zoq-WVZ7trWrHpGBf2peNYmgvtTLGkn4gKGcDrnhqSJvC6x1ApgxLE2>
5. `ems.press` – <https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEO_b_Yuj5PWplbFioVHlYt_rC2-sPDa3ibXx77OeW-NQIthWa4IgBBqN-wad3nEpV4iW3tc2TJdV1tXGOeKEVttfXv7zky4WU_Td3R9IqM03gVlKUrsEkXCgjki5R61wUkpE4=>
6. `arxiv.org` – <https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHnbsuKiWR_M-bRKlQEPhZG0SscqatmLnbJ8SC9i24lCK-SgCyb6dBUQelK6Gz4kPgZqRCmgl-RAYSFjo3TzXNFqlawIe9mLvJSBx0sv1IuOgC4xnvxOVQ=>
7. `cineca.it` – <https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHTLGuVlvMqGv7GPH34OiMinNTnY9KfkHAG_3Bo94NVZmpNdMmsGKlsusSHQMPFztBQmgRUYY1C1YPnCr2wknoepaM6-IkUEKYQ_YoUPSJ6uFgojkdMGLp2IzN3-gmRiLfQipTw4qZ-n2X9EA==>
8. `sbg.ac.at` – <https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGukQ-dJ9yWLzonZAU25x4KZXUqZlauuGLBedUpUKG2JKYBIeBFPSUA8hJ2sphpW1x3Ro70uLPtbYGheDzlMK4mR48Ypqa_LB0u5-6i0RSp01HVIvvSITnguL53cxMp>
