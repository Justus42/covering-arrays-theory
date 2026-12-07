# Abnahme LEAN-SATZ-D Stufe 0 (`docs/fernziel/LEAN_SATZ_D_STUFE0_ABNAHME_CLAUDE.md`)

**Stand:** 07.12.2026, Claude (Opus). Gegenstand: `Justus42/open-conjecture-targets` PR #72 (Branch `claude/kind-wozniak-9bhgux`, Commit `c79e5ab`), `ziele/can-464/versuche/lean-satz-d-bauplan.md`, SHA-256 `2e7977e6…5713` (nachgerechnet). Auftrag [`AUFTRAG_LEAN_SATZ_D.md`](AUFTRAG_LEAN_SATZ_D.md).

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
