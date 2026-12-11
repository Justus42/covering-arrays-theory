# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-11b.md`)

Stand: 11.12.2026, 11 Uhr. Verfasst von Claude (Opus 5.5) im Orchestrator-Chat R3/R4.

- Nachfolger von [`UEBERGABE_R3R4_2026-12-11.md`](UEBERGABE_R3R4_2026-12-11.md). Dessen §0, §2 und §4 gelten weiter, ebenso §0 der Übergaben vom 08.12., 09.12. und 10.12. §1, §3 und §5 vom 11.12. sind hiermit ergänzt bzw. überholt.
- Alle Ergebnisse des 11.12. mit Urteilen Nr. 23–59: [`fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md`](fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md). PR #366 gemergt; PR #367 (Branch `claude/kv-wege`) enthält §§8–12 und diese Datei.

## 0. Ergänzungen zur Arbeitsweise

- **Aufträge über Abstands- oder Momentgrößen nur nach Minimalitätsprüfung.** Zweimal (KV-Q, Split-LP) war das Ziel eine Größe zweiter Ordnung und durch „perfekter Code ∪ Teilwürfel“ sofort widerlegt. Vor jedem Auftrag fragen: Ist das Ziel für nichtminimale Mengen schon falsch?
- **Fable:** `ask_claude` mit `prompt_file` + `files` + `ref` = Commit-SHA, Batch, effort high, `max_output_tokens` 128000; Abholen mit `batch_job` und `save_to` nach `docs/fernziel/claude/`. Kosten je Runde zuletzt 1,6–2,4 $.
- **ChatGPT-Aufträge** liegen als `AUFTRAG_CHATGPT_*.md` auf dem Arbeitsbranch; Justus gibt einen Ein-Satz-Prompt weiter (Branch + Datei + „Code und unveränderte Rohausgabe“).

## 1. Stand Ordnungsfrage (Lemma Z), Ergänzung zu §1 vom 11.12.

- **Satz O** (`d ≥ 3,01·B/q²`) bleibt die beste Schranke; Methodengrenze 3,0108.
- **Reduktion:** Lemma Z ⇐ KV-L ⇐ KV-U ⇐ KV-H (Implikationen B; Aussagen offen). Z ⟺ Z-D (Schwellenform von Lemma R).
  - KV-H: kurze lochfreie `T ⊆ [q]^{q+1}`, `s ≤ C₀b/q²` ⇒ `h = o(qb)`; Reduktion auf inklusionsminimale `T` exakt.
  - KV-U: dasselbe nur für unabhängige Lochmengen.
  - KV-L: Eine Farbklasse eines fast lateinischen Hyperwürfels kann nicht billig alle 2-Flächen treffen. Spezialfall Z-T.
- **Gestützt:** Kein Gegenmodell. Alle bekannten minimalen Familien haben `h = O(q·s)`: Schnitt-Reparatur `h = (q−2)s`, Sternersetzung `h = s`, Rang 4 ausgeschlossen.
- **Barrieren (alle B):** Fünf Wege enden an exakten Identitäten (Hall, Delsarte, Mehrwürfel, Fehlfarben/Weg 4 = K3′, Tiling-Brücke nur untere Schranke). Alle Größen zweiter Ordnung (Diskrepanz, `Ψ`, `Φ`, `Q`, `P₂`) sind auch unter Minimalität keine Hebel (Sternersetzung: `Q ≈ qb/2` bei `h = s`). Abstandsverteilungs-LPs sehen Minimalität nicht; Blockverfeinerung bringt bei Symmetrie exakt nichts.
- **Offene Skizze:** Nr. 58, Z-T periodisch Rang 4 komplanar: `s ≥ (1 − 1/q)b` (Jamison / Brouwer–Schrijver), nicht komplanarer Fall offen.

## 2. Nächste Schritte (Vorschlag, Entscheidung Justus)

**Forschung** (jeweils klein, eine Frage):
1. **KV-U angreifen.** Einzige noch nicht angegangene Größe erster Ordnung (unabhängige Löcher). Kandidat für Fable nach einem kurzen ChatGPT-Pilot: Lochstruktur der Schnitt-Reparatur und der `q = 3`-Zeugen (sind die Löcher unabhängig oder auf Geraden gebündelt?).
2. **Nr. 58 prüfen und ausbauen.** ChatGPT: Zitat Jamison / Brouwer–Schrijver und die Übertragung prüfen; dann der nicht komplanare Rang-4-Fall.
3. **Z-T `q = 4` (`F₄`-Hülle) exakt**, lokal auf Justus' Rechner (ILP/SAT mit langem Zeitlimit). Gibt den ersten echten Zahlentest für KV-L.

**Manuskript:**
4. Einpflegen der Nr. 23–59 in `THEOREMS.md`, `STATUS.md`, `RUN_LOG.md` (Codex, sobald Kapazität; sonst Claude Code mit Sonnet).
5. Manuskriptabschnitt „Ordnungsfrage“: Satz O als Hauptsatz; Reduktionskette KV-H ⇒ KV-U ⇒ KV-L ⇒ Z; Barrieren; die beiden minimalen Familien als Beispiele. Vor Einreichung: Zweitprüfungen F1, F3, F4-A, Lift-Enumeration (andere Modellfamilie).

## 3. Start im neuen Chat

Repos per `add_repo`: `Justus42/covering-arrays-theory` (Arbeit, Branch + PR, Justus merged), `Justus42/open-conjecture-targets` (nur lesen). Lies diese Datei, §0 der Übergaben vom 08.12., 09.12., 10.12. und 11.12., sowie `STATUS.md`. Die Synthese vom 11.12. nur bei Bedarf abschnittsweise. Bestätige den Stand in höchstens 8 Zeilen und schlag den nächsten Schritt vor; beauftragt wird erst nach Freigabe.
