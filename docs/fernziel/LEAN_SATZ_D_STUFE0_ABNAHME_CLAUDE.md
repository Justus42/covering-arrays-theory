# Abnahme LEAN-SATZ-D Stufe 0 (`docs/fernziel/LEAN_SATZ_D_STUFE0_ABNAHME_CLAUDE.md`)

**Stand:** 07.12.2026, Claude (Opus). Gegenstand: `Justus42/open-conjecture-targets` PR #72 (Branch `claude/kind-wozniak-9bhgux`, Commit `c79e5ab`), `ziele/can-464/versuche/lean-satz-d-bauplan.md`, SHA-256 `2e7977e6…5713` (nachgerechnet). Auftrag [`AUFTRAG_LEAN_SATZ_D.md`](auftraege/AUFTRAG_LEAN_SATZ_D.md).

**Urteil: Bauplan trägt, Stufe 1 freigeben (Option A).**

| Punkt | Urteil |
|---|---|
| `FurediOutstanding q` (`q²+q+2` paarweise verschiedene `(q+1)`-Blöcke auf `q²+q+1` Punkten, paarüberdeckend ⇒ ein Block `b₀`, ohne den jedes Paar genau einmal überdeckt ist) | passt zu Füredi Thm. 2.1 (verschiedene Kanten, „enthält eine projektive Ebene der Ordnung n“); Duplikatfall erledigt Satz D selbst. Angenommen |
| Gegenprobe `L + 1` bei `q = 3` | Befund richtig: `D(3) = min(6, ⌈18/3⌉) = 6`, mit `L + 1`: `min(6, 18) = 6`, Kappung bei `2q`. Ersatz (5-Punkt-Menge in PG(2,3) mit genau einem kollinearen Tripel gegen die Variante `L + 1` des Lemmas) angenommen |
| Lemma `triples` aus `parityLemma` mit `D = 0` | trägt: `4T ≥ q − 1/q`, `4T` ganz ⇒ `4T ≥ q` ⇒ `T ≥ ⌈q/4⌉` |
| Formabweichungen: `q³ + D q ≤ N`; Rechnung in `ℕ`; Zusatz mit `2 ≤ q` | alle angenommen. `ℕ`-Decke als `(a + b − 1)/b` mit einem Bindungs-Check gegen die rationale Formel an mehreren `q`; der Zusatz braucht keine Parität, `2 ≤ q` ist die stärkere Aussage |
| Zeilengrenze (10 077 Zeilen gesamt) | kein Problem: Grenze gilt je Datei (PalomarPolicy, CONTRIBUTING.md; geklärt 06.12. in `versuche/lean-k3-stufe-a.md`) |
| Füredi nicht gelesen | Lücke, nicht Fehler. Ein gespeicherter Abzug des Artikels (OCR, teils unleserlich) war über die Web-Abfrage lesbar: Thm. 2.1 wie oben; Werkzeuge: de Bruijn–Erdős mit Gleichheitsfall, **Vanstones Einbettungssatz** (1-schneidende `(n+1)`-uniforme Hypergraphen mit genug Kanten liegen in einer Ebene), Doppelzählung, Dualität; keine lineare Algebra. Wortlaut am Original prüfen |
| Sonderfall „schweres Wort“ als Füredi-Ersatz | eigene Herleitung des Agenten, ungeprüft; nicht verfolgen, solange Stufe 1 läuft |
| Umgebung „Mathe-Lean“ um `old.renyi.hu`, `www.renyi.hu` erweitert | von Justus bestätigt; kann bleiben oder entfernt werden |

**Folge für Stufe 2:** Wer Füredi in Lean beweist, muss Vanstones Einbettung mitbeweisen. Das ist eine eigene größere Arbeit. Empfehlung: Stufe 2 parken. Die Einreichung braucht sie nicht (Manuskript: Füredi zitiert, Satz D Belegart B, mit Stufe 1 „A unter Füredis Satz“).

**Offen:** Originaltext Füredi 1989 (Discrete Math. 74, 321–324). Wenn Justus ihn beschafft (Verlag, Elsevier-Archiv), lese ich Thm. 2.1 wörtlich gegen; damit fällt im Manuskript auch der Hinweis „Füredi nicht selbst gelesen“.

## Nachtrag 07.12., Original gelesen (Claude)

Füredi 1989 im Verlags-PDF gelesen (von Justus beschafft, nicht im Repo). **Thm. 2.1:** „Suppose that V is a set of n²+n+1 elements and E is a family of (n+1)-element subsets covering all pairs of V, such that |E| = n²+n+2. Then E contains a finite projective plane of order n.“ Keine Einschränkung an `n`. Der Beweis beginnt mit dem nicht-minimalen Fall (dann ist `E ∖ {E}` schon eine Ebene); damit ist auch der Fall doppelter Blöcke abgedeckt, `Function.Injective B` in `FurediOutstanding` ist also unnötig, aber unschädlich (macht die Annahme schwächer). Werkzeuge: de Bruijn–Erdős (1.1), Vanstones Einbettung (1.3, im Scan unleserlich, laut Text „more than n² members“), Doppelzählung, Dualität. Bestätigt: Stufe 2 bräuchte Vanstone. Manuskript angepasst: Zitat `Theorem 2.1`, Limitationen „Füredi gelesen“.

## Stufe 1 (07.12., oct PR #72, Commits `3638d3e`, `4df792e`): angenommen

- Aussagen `DSmallChallenge.lean` (SHA-256 `bd4730ad…669b`, nachgerechnet) gegen das Manuskript gelesen: `SatzD` (`FurediOutstanding q → Odd q → 3 ≤ q → CA → q³ + dBound q ≤ N`), `SatzDNoPlane` (Mathlib-`ProjectivePlane`, `2 ≤ q`), `SatzDFree` (`q³ + q ≤ N`), `TriplesLemma` (exakte Paarüberdeckung, `3 ≤ q`, ungerade). Wiederholte Zeilen erlaubt. Passt.
- Build-Log Lauf 36 (aus dem Job-Log rekonstruiert, Blob-Host gesperrt wie bei K4-REST): `sorry` nur in `Challenge.lean` (bestehend, erlaubt); `#print axioms` für `triplesLemma`, `satzD`, `satzDNoPlane`, `satzDFree` und alle Kontrollen nur `propext, Classical.choice, Quot.sound`.
- Bindungen als `example : SatzD := satzD` usw. in `DSmallChecks.lean`; Kontrollen (Nicht-Leerheit bei `q = 2`, `CAN(3,5,3) ≥ 33`, ℕ = ℚ bei `q = 3, 5, 7, 25`, Gegenprobe PG(2,3)) vorhanden.
- Belegart Satz D: **A unter der Annahme `FurediOutstanding`** (Füredi Thm. 2.1 im Original gelesen, siehe Nachtrag oben).

## Fund Dot (07.12.): Gardiner 2026 und Sane 1991

Geprüft im Repo `renidrag/covering` (MIT, Rob Gardiner, „with AI assistance“), Commit `5f6e50d6`, Datei `coverings/q2-plus-q-plus-2-q-plus-2-3/proof.md` §1, erstmals am 25.10.2026 (`77b7a4c`):

1. **Lemma 2 ist dort schon bewiesen,** in jeder abstrakten projektiven Ebene ungerader Ordnung, sogar etwas schärfer: `q² − 1 ≤ (4q−2)T(A)` (Tangenten/ungerade Sekanten tragen `q + 1 − i` Außenpunkte, nicht `q`), Decke gleich `⌈q/4⌉`. Unser Lemma (im Repo ab 06.12.) ist jünger. Gardiner wendet es auf Überdeckungsdesigns `C(q²+q+2, q+2, 3)` an, nicht auf Covering Arrays. **Folge:** Lemma 2 im Manuskript Gardiner zuschreiben; Satz D = Gardiners Lemma + CKRS-Zählung (mit Füredi); eigener Beitrag bleibt Lemma 1 (Parität mit Mehrfachbelegung, Kopplung der Schnitte) und alles darauf.
2. **Füredis Satz ist bei Gardiner in Lean bewiesen** (`lean/CoveringDesigns/ProjectiveLinkBounds/Deletion.lean`, `theorem furedi_sane_deletion`, elementarer Beweis nach Sane, JCMCC 9 (1991) 209–219, Thm. 3.1; indizierte Blöcke, Duplikate erlaubt). Toolchain 4.34.1 (bei uns 4.35.0). Damit wird Lean-Stufe 2 klein: Datei mit Quellenangabe übernehmen (MIT erlaubt das mit Copyright-Vermerk), an `FurediOutstanding` anbinden. Nicht geprüft: Gardiners Build und Axiome; das zeigt unser Gate beim Übernehmen.
3. **Schärfere Parität für Lemma 1:** Gardiners Außenpunktzählung überträgt sich auf unsere Schnitte (geprüft, Skizze): `(q+1−h)·1_ungerade(h) ≤ (4q−2)C(h,3) + q(2h − h²)` für alle `h ≥ 0`, also `q² − 1 ≤ (4q−2)T + 2qD` statt `4qT + 2qD`. Dot meldet daraus `9Δ² > q³` ab `q ≥ 61` (exakt gerechnet). Von mir nicht nachgerechnet; Lean bleibt bei 81.
