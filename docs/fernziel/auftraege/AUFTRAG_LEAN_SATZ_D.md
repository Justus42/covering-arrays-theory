# Auftrag LEAN-SATZ-D: Satz D (kleine q) in Lean (`docs/fernziel/AUFTRAG_LEAN_SATZ_D.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: Claude Code (Opus, hoch) im Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464`, neue Dateien mit Präfix `DSmall…`, aufbauend auf `IsCoveringArray` und den vorhandenen K3/K4-Dateien (Paritätspunkte, Schnitte), soweit passend. Branch + PR, Justus merged. Ziel: Satz D für den Palomar-Eintrag in Lean (heute Belegart B).
- Mathematik (B): [`../manuskript/r1_manuskript.tex`](../../manuskript/r1_manuskript.tex), Lemma `lem:parity` (Punktmenge mit `q²+q+1` Punkten), Lemma `lem:triples` (`T(X) ≥ ⌈q/4⌉` in jeder projektiven Ebene), Satz D mit Beweis. Füredi, *A projective plane is an outstanding 2-cover*, Discrete Math. 74 (1989) 321–324, vier Seiten, frei auf der Seite des Autors: https://old.renyi.hu/~furedi/PUBS3/furedi_085_A-projective-plane-is-an-outstanding-2-cover.pdf (lesen, nicht ins Repo legen).
- Regeln wie LEAN-K4-REST: `RULES.md` §7 (Build-Log mit SHA-256, Axiom-Gate grün), Aussage-Datei zuerst, Checks-Datei mit Bindung an bestehende Begriffe, `#print axioms` je Hauptaussage. Kein `sorry`, kein `native_decide`, kein `maxHeartbeats`-Hochsetzen ohne Begründung. Bestehende Aussagen und Workflows nicht ändern.

## Stufe 0: Bauplan, dann STOPP

Datei `versuche/lean-satz-d-bauplan.md`:
1. Füredis Satz in der Form, die der Beweis von Satz D braucht (Überdeckung der Paare von `q²+q+1` Punkten durch `q²+q+2` Blöcke der Größe `q+1` ohne doppelten Block enthält eine projektive Ebene), mit Abgleich gegen den Wortlaut des Artikels. Welche Hilfsmittel nutzt sein Beweis (de Bruijn–Erdős, Zählen, lineare Algebra)? Was davon hat Mathlib?
2. Lemmaliste mit Lean-Aussagen und Abhängigkeiten: Schnitt mit `q²` oder `q²+1` Zeilen; Paarüberdeckung; genau `q²+q+1` Blöcke ⇒ Ebene; ein Block mehr ⇒ Duplikat oder Füredi; Ebene ⇒ Index-eins-OA auf den übrigen Spalten; Zählung fehlender Tripelzellen; Lemma `triples`; Schlussarithmetik.
3. Begriff „projektive Ebene der Ordnung q“: Mathlibs `Configuration.ProjectivePlane` mit `order = q` bevorzugen (spätere Anbindung an eine Lean-Fassung von Bruck–Ryser), sonst begründen.
4. Grobe Größe je Lemma und die zwei größten Risiken. Danach anhalten und berichten.

## Stufe 1 (nach OK): Satz D mit Füredi als Annahme

- `FurediOutstanding q : Prop` als Definition, die genau die in Stufe 0 festgelegte Aussage ausdrückt.
- Hauptsatz: `FurediOutstanding q → Odd q → 3 ≤ q → IsCoveringArray N 3 (q+2) q A → D q ≤ N − q³` mit `D q = min (2q) ⌈q²(q−1)L/(C(q+1,3)−L)⌉`, `L = ⌈q/4⌉` (über `ℕ` oder `ℚ`, wie im Bauplan entschieden).
- Zusatz: `FurediOutstanding q → (¬ ∃ Ebene der Ordnung q) → 2q ≤ N − q³`.
- Füredi-freie Fassung ohne Annahme: `q ≤ N − q³` (für `d < q` hat ein Schnitt keinen Überschuss).

## Stufe 2: Füredi beweisen

- `FurediOutstanding q` für alle `q ≥ 2` (oder den Bereich, den der Artikel abdeckt). Danach Satz D und Zusatz ohne Annahme.

## Stufe 3: Tabellenwerte

- `D q` für ungerade `q` von 3 bis 25 per `decide`/`norm_num`. Für `q = 21` gilt `2q` nur über Bruck–Ryser; in Lean als Folgerung aus der Annahme „keine Ebene der Ordnung 21“ stehen lassen, Bruck–Ryser bleibt zitiert. Die Bemerkung zu `q = 7` (Hall, BBFT) gehört nicht zu diesem Auftrag.

## Kontrollen (Pflicht)

- **Nicht-Leerheit:** `FurediOutstanding` ist für ein kleines `q` (Fano-Ebene, `q = 2`) nicht leer; die Annahmen des Hauptsatzes außer der CA-Eigenschaft für `q = 3`, `q = 25` belegen.
- **Positivkontrolle:** `q = 3` liefert `Δ ≥ 6`, also `CAN(3,5,3) ≥ 33` (bekannter Wert 33).
- **Gegenprobe:** eine bewusst zu starke Variante (z. B. `L + 1` in der Schlussarithmetik bei `q = 3`) muss am Beweis scheitern; im Bericht vermerken.

## Abbruch und Bericht

- Stufe 1 allein ist eine gültige Lieferung. Kommt Stufe 2 nicht durch: Stufe 1 als PR, Stelle des Steckenbleibens genau berichten. Kein Herabsetzen der Aussage ohne Rückfrage.
- Bericht `versuche/lean-satz-d-bericht.md`, Zeile in `STATUS.md` des Lean-Repos, Schlussbericht mit `HANDOVER`-Block (`RULES.md` §5).

## Nachtrag 07.12.: Stufe 2 über Gardiner/Sane (Entscheidung Justus E7)

Stufe 1 ist abgenommen ([Abnahme](../LEAN_SATZ_D_STUFE0_ABNAHME_CLAUDE.md)). Stufe 2 nicht selbst beweisen, sondern übernehmen: `renidrag/covering` (MIT, Copyright 2026 Rob Gardiner), Commit `5f6e50d699824ff72233d38e6250fb71915a5be6`, `lean/CoveringDesigns/ProjectiveLinkBounds/Deletion.lean`, `theorem furedi_sane_deletion` (Füredi Thm. 2.1, Beweis nach Sane, JCMCC 9 (1991), Thm. 3.1).

1. Nur die nötigen Deklarationen in neue Dateien `DSmallFurediSane*.lean` kopieren, Kopf mit Quelle (Repo, Commit, Pfad), MIT-Vermerk und Copyright Gardiner. Nichts aus Gardiners Repo importieren (Protokoll §10: nur Mathlib). Anpassung auf unsere Toolchain (4.35.0) erlaubt, jede inhaltliche Änderung im Bericht nennen.
2. `theorem furediOutstanding (q : ℕ) (hq : 2 ≤ q) : FurediOutstanding q` aus `furedi_sane_deletion`; danach `SatzD`, `SatzDNoPlane` ohne Annahme als neue Aussagen (`SatzDUnconditional`, `SatzDNoPlaneUnconditional`), Bindung und `#print axioms` in den Checks. Bestehende Aussagen nicht ändern.
3. Gate grün, volles Build-Log mit SHA-256 (RULES §7). Bericht mit Zeilenzahl der übernommenen Dateien (Grenze je Datei 10 000).
