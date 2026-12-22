> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 22.12.2026, 22:13
> - Batch: Auftrag claude:msgbatch_018mw9ivsVjepYdGrFYb4d2e, abgegeben 22.12.2026, 22:00, fertig 22.12.2026, 22:05
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 66.908 · Ausgabe 45.574 (davon Denken 37.499)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,18 US-$ (Eingabe 66.908 × 4 $/M, Ausgabe inkl. Denken 45.574 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Red-Team-Lesung: Satz K (laguerre-arcs) vor der Palomar-Einreichung

**Prüfgrundlage.** Ich hatte keine Websuche; alle Literaturaussagen sind aus dem Gedächtnis und so gekennzeichnet. Nicht prüfen konnte ich: `Solution.lean` und `LaguerreArcs/*`, die Dokumente im Repo covering-arrays-theory außer der Fable-Notiz, Commits, Hashes, Toolchain, Lizenzdatei und Quellen nach meinem Wissensstand (z. B. Potapov 2026, Feneux–Neri–Santonastaso).

## Gesamturteil

Ein `rejected` erwarte ich nicht: Die Aussagen sind nicht leer, die Definitionen sind treu, und ein Fachpublikum ist benannt, sodass die Notability-Hürde vermutlich genommen wird. In der jetzigen Fassung ist `neutral` mit drei bis vier dauerhaft veröffentlichten Warnungen am wahrscheinlichsten, `revision_required` aber gut möglich. Die Angriffspunkte sind der in sich widersprüchliche Literaturbericht (q = 5, q = 9, miquelscher Fall, Segre), die für t ≥ q falsche Aussage „one less than Bush's bound“ und die Beweisskizze im Abstract, die dem README widerspricht.

---

## Schritt 1: classification

**Werte:** classification 5, Ergebnis neutral.

Keine Befunde. 51B15 (Laguerre-Geometrien), 05B15 (orthogonale Arrays), 94B65 (Schranken für Codes), 51E21 (Bögen) sowie math.CO und cs.IT treffen alle.

## Schritt 2: literature_notability

**Werte:** notability 4, literature 3, Ergebnis warning. Stuft der Prüfer L1 als materielle Fehlzuschreibung ein, wird daraus literature 2 und failure, also revise.

**Zur Notability.** Positiv zählen das benannte Publikum, der Bezug zu Bush und zur MDS-Vermutung und der Kernel-Beweis. Ein skeptischer Prüfer setzt an drei Stellen an:

- Alle bekannten endlichen Laguerre-Ebenen ungerader Ordnung sind miquelsch, und dort ist der Bogen-Ausschluss bekannt. Der Abstract muss selbst sagen, warum Satz K trotzdem Gehalt hat (siehe L2).
- Die CONTRIBUTING-Klausel zu „purported solutions of famous open problems“ verlangt einen sorgfältigen Vergleich mit der Standardvermutung und einen ernsthaften Literaturbericht. Der jetzige Bericht widerspricht sich selbst (L1).
- Die Belege für die Offenheit der Frage liegen in einem anderen Repo, auf Deutsch, teils als PDF, und sind offline nicht einsehbar (L5).

**Faktencheck der Fundstellen (Gedächtnis).** Diese Angaben stimmen nach meiner Erinnerung:

- Bush, Ann. Math. Statist. 23 (1952) 426–434; Schranke q + t − 2 für ungerades q > t ≥ 3.
- Ball, J. Eur. Math. Soc. 14 (2012) 733–748; lineare MDS-Vermutung für primes q.
- Kokkala–Krotov–Östergård, IEEE Trans. Inf. Theory 61 (2015) 6485–6492, arXiv:1411.5822; Klassifikation der 5- und 7-ären MDS-Codes mit d ≥ 3 per Rechner.

Ein Ergebnis, das Satz K oder `no_oa_four` für allgemeines ungerades q vorwegnimmt, kenne ich nicht. Ausschließen kann ich es ohne Suche nicht.

**Befunde**

**L1. Stand der Technik widersprüchlich.** Stelle: `project.description`, `review.notes` (4), README. Schwere: Warnung mit Revise-Risiko.

- q = 5: Die description schreibt den Fall Kokkala–Krotov–Östergård 2015 zu („computer classification“). Eure eigene Quelle (§3, §9) nennt Kounias–Petros 1975 und zusätzlich das Argument „Ebenen der Ordnung 5 desarguessch, dann Bisi–Rinaldi“.
- q = 9: Die description nennt nur q ∈ {5, 7} als bekannt. `review.notes` nennt aber „odd q ≥ 11“ als offen, der README erwähnt `mds-q9`, und die Quelle sagt, Laguerre-Ebenen der Ordnung 9 seien eindeutig.
- Änderung: einheitlich „bekannt für q ∈ {5, 7, 9}, offen ab q = 11“, mit Quelle je Fall. Kounias–Petros als Quelle aufnehmen (aus dem Gedächtnis: „Orthogonal arrays of strength three and four with index unity“, Sankhyā B 37 (1975) 228–240; Inhalt bitte am Original prüfen).

**L2. Nächstliegende Vorarbeiten fehlen.** Stelle: `sources`, `project.description`. Schwere: Warnung.

- Miquelscher Fall: Bisi–Rinaldi 2000 steht in der Quelle, aber nicht im YAML. Aufnehmen mit dem Vermerk „cited second-hand, not inspected“.
- Linearer Fall der Dimension 4: Das ist Segre 1955 (Bögen in PG(3,q), q ungerade; aus dem Gedächtnis: Ann. Mat. Pura Appl. 39, 357–379). Ball 2012 ist für t = 4 nicht die einschlägige Referenz.
- Alderson–Bruen–Silverman, JCTA 114 (2007): Laut eurer Quelle ist das der Hauptbeleg für „largely open“. Im YAML fehlt die Arbeit.
- Änderung: alle drei als `background` aufnehmen und in der description den Satz ergänzen, dass alle bekannten Ebenen ungerader Ordnung miquelsch sind (Ersatztext unten).

**L3. Suchlücke bei älterer Terminologie.** Stelle: `review.notes` (4). Schwere: Warnung.

Die Suche lief nach eurer Quelle über arXiv, zbMATH und Springer. Nichtlineare MDS-Codes und Laguerre-Strukturen wurden früher unter anderen Namen behandelt. Aus dem Gedächtnis, Details unsicher:

- Heise, „Es gibt keinen optimalen (n+2,3)-Code einer ungeraden Ordnung n“, Math. Z. 164 (1978).
- Heise–Karzel und Halder–Heise zu „Laguerre-m-Strukturen“ bzw. „Ketten-m-Strukturen“.
- Silverman 1960 und Maneri–Silverman 1966/1971.
- Bruen–Silverman, Math. Z. 183 (1983), mit der Bedingung 36 | q.

Änderung: gezielt nachsuchen und die Suchbegriffe in `review.notes` nennen. Zusätzliche Begriffe: „optimal code“, „transversal 4-design“, „extension of Laguerre planes“.

**L4. Notiz zu Kokkala–Krotov–Östergård.** Stelle: `sources[2].note`. Schwere: Kleinigkeit.

Die Formulierung „every non-linear MDS code with k ≥ 3 and d ≥ 3 is equivalent to a linear one“ ist sprachlich schief, und ich kann sie nicht bestätigen. Ersatz mit der Aussage, die eure Quelle selbst zitiert:

> Computer classification of the MDS codes over alphabets of size 5 and 7 with d >= 3; by Corollary III.8 such codes with k >= 2 exist only for n <= q + 1, which excludes n = q + 2, t = 4 for q in {5, 7}. Not used in the proof.

Die Nummer des Korollars und die Nebenbedingung an k bitte am Original prüfen.

**L5. Belege nicht einsehbar.** Stelle: `sources[0].location`, `review.notes`. Schwere: Warnung.

Fable-Notiz, Gegenlese, Falsifikationsbericht und Literaturwache liegen in einem anderen Repo. Der Prüfer arbeitet offline und löst nur Verweise im eingereichten Repo auf. Änderung: alle vier nach `laguerre-arcs/docs/` im Einreichungs-Commit kopieren, dazu eine englische Zusammenfassung der Literaturwache als Markdown.

## Schritt 3: metadata

**Werte:** clarity 3 bis 4, provenance 4, Ergebnis warning.

**Zur Provenienz.** `relationship: formalizes` mit `type: other` ist richtig. Die Notiz liegt datiert und öffentlich vor der Formalisierung, also ist die Formalisierung nicht die Erstdarstellung. `original-proof` würde Palomar hier eher verbieten: Bei einem quellenbasierten Ergebnis ist das laut CONTRIBUTING 3.3 blockierend, ein falsch gewähltes Relationship bei offengelegten Fakten dagegen nur eine Warnung. Nicht umstellen.

**Befunde**

**M1. `related_formalizations` fehlt.** Stelle: YAML. Schwere: Warnung (in CONTRIBUTING 3.3 ausdrücklich so eingestuft).

Der README nennt `bush-excess` (registriert) und `mds-q9`, erklärt das Verhältnis aber nicht. Vorschlag, Platzhalter bitte füllen:

```yaml
related_formalizations:
  - id: "PALOMAR-…"   # bush-excess
    relationship: independent
    note: "Same repository; <Inhalt>. Not imported here; oa_length_le sharpens Bush's bound for 4 <= t < q."
  - id: "Justus42/combinatorics-lean, project mds-q9"
    relationship: independent
    note: "Case q = 9 of no_oa_four by <Methode>; superseded for q = 9 by the present general proof."
```

**M2. Formulierung „first presentation“.** Stelle: `sources[0].note`. Schwere: Kleinigkeit.

Das ist das Triggerwort der Policy für `original-proof`. Ersatz:

> Unpublished, AI-produced research notes in a public repository, dated 22 Dec 2026 and not peer reviewed; the result was first written down there and the Lean project formalizes it.

**M3. Autorschaft der Notiz.** Stelle: `sources[0].authors`. Schwere: Kleinigkeit.

Die Notiz nennt im Kopf „Fable (Claude Code)“ als Verfasser, das YAML nur den Menschen. Bei Quellen dürfen KI-Systeme genannt werden. Ergänzen:

```yaml
contributors:
  - name: "Claude (Anthropic), session label Fable"
    role: "wrote the proof and the text"
```

**M4. Verständlichkeit für englische Leser.** Stelle: description, README. Schwere: Kleinigkeit.

- „Satz K“ beim ersten Auftreten als „Theorem K (German: Satz K)“ einführen.
- „index-one form“ ist eine Eigenprägung. Ersatz: „described as an orthogonal array“.
- Die Spalte „Source (Dot)“ im README zu „Source (section of the read-through)“ umbenennen.
- „as `bush-excess` and `mds-q9`“ im README erläutern.
- „(see review)“ und „(see automation and review)“ aus dem öffentlichen Abstract entfernen.

**M5. Autorenform.** Stelle: `project.authors`. Schwere: Kleinigkeit.

v0.4 sieht Namens-Strings vor; die Mapping-Form mit `orcid` wird nur aus Kompatibilität gelesen. Gegen das Schema validieren oder auf String umstellen.

**M6. Repo-weite mechanische Regeln (nicht prüfbar).** Schwere: potenziell blockierend vor dem Review.

Jede `.lean`-Datei im ganzen Repo braucht den `module`-Header und höchstens 10 000 Zeilen. Das gilt auch für `mds-q9` (Zertifikate, Shards) und `bush-excess`. Vor der Einreichung repo-weit prüfen.

## Schritt 4: statement_alignment

**Werte:** statement_alignment 3 bis 4, Ergebnis warning.

**Geprüft und in Ordnung** (das wären bei Palomar internal notes):

- `no_arc`: Die Folgerung `q ≤ 5` ist für ungerades q gleichwertig zu „kein Bogen für q ≥ 7“.
- Leere Erfüllung: Für q = 1 ist `IsOA 3` leer wahr (n = 2 < 3), die Folgerung gilt trotzdem. Für q = 3 sind die Voraussetzungen erfüllbar.
- `no_oa_four`: n = q + 2 ≥ 9, also kein Randfall.
- `oa_length_le`: Für n < t ist `IsOA` leer wahr, aber dann ist n < t < q + t − 3. Wegen q ≥ 7 schneidet `q + t - 3` nie ab.
- q = 0 ist durch `Odd q` ausgeschlossen.
- Die Parameter (q + 2, q⁴, q − 1)_q und (7, 5⁴, 4)_5 stimmen.
- Die Einschränkung auf q ≥ 7 und das Fehlen von q = 5 sind in description, README, `status.scope` und `fidelity` offengelegt.

**Befunde**

**S1. „one less than Bush's bound“ ist für t ≥ q falsch.** Stelle: description (`oa_length_le`), `sources[1].note`, Challenge-Docstring. Schwere: Warnung mit Revise-Risiko, weil es der öffentliche Abstract ist.

`oa_length_le` hat keine Voraussetzung t < q. Für q ≤ t gibt Bush n ≤ t + 1, und das ist kleiner als q + t − 3. Die Lean-Aussage ist wahr, dort aber schwächer als Bush 1952. Ersatz in der description:

> (oa_length_le) for odd q >= 7 and t >= 4 an index-one orthogonal array of strength t over q symbols has at most q + t - 3 columns. For 4 <= t < q this is one less than Bush's bound q + t - 2; for t >= q Bush's bound n <= t + 1 is already stronger.

`sources[1].note` entsprechend: „… improves it by one for odd q >= 7 and 4 <= t < q.“ Im Challenge-Docstring denselben Satz ergänzen.

**S2. „the MDS conjecture holds for non-linear codes of dimension 4“.** Stelle: description. Schwere: Warnung.

Die Standardvermutung betrifft lineare Codes, und die Code-Form ist nicht formalisiert. Ersatz:

> i.e. no unrestricted (not necessarily linear) code with parameters (q + 2, q^4, q - 1)_q over an alphabet of odd size q >= 7 (q need not be a prime power): the length bound n <= q + 1 of the MDS conjecture holds for such codes with q^4 words. The translation between orthogonal arrays and codes is standard and not formalized.

**S3. Definition des orthogonalen Arrays.** Stelle: description, erster Satz. Schwere: Kleinigkeit. „with n columns“ durch „with n >= t columns“ ersetzen, sonst stimmt „q^t words“ nicht.

## Schritt 5: definition_fidelity

**Werte:** definition_fidelity 4, auditability 5, trust_level high, Ergebnis neutral.

`IsOA` ist die übliche Definition mit Index 1. Die Wahl `Finset` verliert für n ≥ t nichts, weil Index 1 verschiedene Zeilen erzwingt. `IsArc` ist die übliche Definition: q + 1 paarweise nicht parallele Punkte, keine vier auf einem Kreis. K ∉ L folgt für q ≥ 3 von selbst. Die Challenge ist klein und importiert nur Mathlib.

**Befunde**

**D1. Äquivalenz Laguerre-Ebene und OA fehlt unter „Not formalized“.** Stelle: `status.scope`, `fidelity.divergences`, Challenge-Moduldoku. Schwere: Kleinigkeit bis Warnung.

Der Titel spricht von Laguerre-Ebenen, definiert wird ein Ersatzobjekt. Die Äquivalenz stimmt nach meiner Erinnerung im Endlichen (Berühraxiom folgt durch Zählen). Ergänzen in scope und Challenge:

> Not formalized: the standard equivalence between finite Laguerre planes of order q (axiomatic definition) and index-one orthogonal arrays of strength 3 with q + 1 columns over q symbols. Label the q points of each generator by Fin q, independently per generator; conversely the touching axiom follows because the derived structure at a point is an affine plane of order q. [reference]

**D2. Plausibilitätsprüfung nur im entarteten Fall.** Stelle: `Additional.lean`. Schwere: Kleinigkeit.

Für q = 3 ist `IsArc` gleichwertig zu K ∉ L, weil n = 4 ist. Es fehlt ein Beleg, dass `IsOA 3 L` bei q ≥ 7 erfüllbar ist und dass `no_oa_four` scharf ist. Vorschlag: zwei Sätze für q = 7, nämlich Reed–Solomon-Code der Länge 8 mit `IsOA 3` und mit `IsOA 4`. In der Doku ergänzen, dass damit q + t − 3 für t = 4 angenommen wird. Optional in `comparator.json` aufnehmen.

## Schritt 6: proof_account

**Werte:** proof_alignment 3 bis 4, Ergebnis warning. Gegen `Solution.lean` konnte ich nicht prüfen; bewertet ist nur die Konsistenz zwischen description, README und Quelle.

Die Arithmetik im README stimmt: 4·C(q,3) ≤ C(q,2)(q − 1) ist gleichwertig zu q ≤ 5, und die vier Ungleichungen samt Paritätskopplung reichen für die Kette.

**Befunde**

**P1. Der Abstract beschreibt den Beweis anders als der README.** Stelle: description („The proof couples two points of the putative arc … covariance identity“). Schwere: Warnung.

README und Quelle fixieren einen Punkt P des Bogens. Die „zwei Fixpunkte“ der Quelle sind P und der Schichtpunkt R, und R liegt nicht auf K. Außerdem wird laut README nur die Ungleichung Σ t·k ≤ Σ k benutzt, keine Identität. Ersatz:

> The proof fixes one point P of the putative arc K. For every circle E not through P it compares the number k(E) of points of K on E with the number t(E) of tangent circles of K at P that touch E: t and k have the same parity, their first three binomial moments are compared by counting, and the mixed sum of t·k is at most the sum of k. Together these force q <= 5.

**P2. „Qvist property not used“ gegen K1 und K2.** Stelle: README, Abschnitt „Deviation“ und Zeile `Oval`. Schwere: Kleinigkeit.

K2 („two tangents do not touch at P“) ist ein Spezialfall von Qvist. Ersatz: „Qvist's theorem for affine points (0 or 2 tangents) is not used; only its special case for directions (K1, K2), proved directly by parity.“

**P3. Kettenrichtung und Schlussungleichung.** Stelle: README, Abschnitt „Deviation“ und Zeile `Arith`. Schwere: Kleinigkeit.

- Die Kette als „0 = Σ f(k) ≤ Σ f(t) ≤ 0“ schreiben.
- Zur `Arith`-Ungleichung einen Halbsatz ergänzen. Sie besagt n₃ ≤ n₂, also C(q,3) ≤ C(q,2), und ist ein anderer Schluss als Schritt 5 der Quelle.

---

## Alle Änderungsvorschläge nach Schwere

**Vor der Einreichung zwingend (Revise-Risiko oder mechanisch)**

1. S1: „one less than Bush's bound“ auf 4 ≤ t < q einschränken (description, Bush-Notiz, Docstring).
2. L1: Stand der Technik vereinheitlichen (q ∈ {5, 7, 9} bekannt, ab 11 offen); Kounias–Petros aufnehmen.
3. L2: Bisi–Rinaldi, Segre 1955 und Alderson–Bruen–Silverman als `background`; Satz zu den miquelschen Ebenen in die description.
4. P1: Beweis-Satz im Abstract ersetzen.
5. M6: repo-weite Modul- und Zeilenregeln prüfen, auch für `mds-q9`.

**Warnungen (würden dauerhaft mitveröffentlicht)**

6. L5: Belegdokumente ins eingereichte Repo kopieren, englische Zusammenfassung der Literaturwache.
7. M1: `related_formalizations` für `bush-excess` und `mds-q9`.
8. S2: Formulierung zur MDS-Vermutung entschärfen.
9. L3: Nachsuche mit älterer Terminologie und Suchbegriffe dokumentieren.
10. D1: Äquivalenz Laguerre-Ebene und OA unter „Not formalized“ mit Referenz.

**Kleinigkeiten**

11. L4: Notiz zu Kokkala–Krotov–Östergård präzisieren.
12. M2 und M3: „first presentation“ umformulieren; `contributors` für die KI-Sitzung.
13. M4: „Satz K“, „index-one form“, Sitzungsnamen, Verweise im Abstract.
14. D2: Sätze für q = 7 (Erfüllbarkeit, Schärfe).
15. P2 und P3: Qvist-Satz, Kettenrichtung, `Arith`-Erläuterung.
16. S3 und M5: „n >= t“; Autorenform gegen das Schema prüfen.
