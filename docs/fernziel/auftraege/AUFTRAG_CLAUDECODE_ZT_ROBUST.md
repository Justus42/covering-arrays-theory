# Auftrag Claude Code: Z-T robust – Schritt Richtung KV-L

**Repo:** github.com/Justus42/covering-arrays-theory. **Modell:** Opus 5.5, Denkstufe high. Mathematische Forschungsarbeit mit Rechenkontrollen; du darfst und sollst eigenen Code schreiben und ausführen.

**Vorher:** `AGENTS.md`, `RULES.md` lesen. Neuer Branch `claude/zt-robust` von `main`. Am Ende PR per `gh api repos/Justus42/covering-arrays-theory/pulls …`; Justus mergt. **Nicht ändern:** `STATUS.md`, `docs/THEOREMS.md`, `docs/ANSAETZE.md`, `docs/fernziel/FERNZIEL.md` (die zieht parallel ein anderer Auftrag nach). Nur eigene Dateien anlegen und eine Kurzzeile in `docs/RUN_LOG.md` anhängen.

**Lesebasis:**
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md` §4.1–4.2 – KV-U, KV-L (Bedingungen 1–4), Z-T
- `docs/fernziel/claude/R3_TQ_FT_STOERUNG_FABLE.md` und `docs/fernziel/R3_TQ_GEGENLESE_FTR_CHATGPT.md` – FT-R (abgenommen, Nr. 75)
- `docs/fernziel/R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md` §2 – H-R (Vorbild)
- `docs/fernziel/claude/R3_TQ_RANG7_STRUKTUR_FABLE.md` und `docs/fernziel/R3_TQ_GEGENLESE_Z7_CHATGPT.md` – Satz Z7 (abgenommen nach Korrektur)
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Stand aller Nummern

**Fernziel:** Stabilitätssatz für lateinische Hyperwürfel (Z-T), robust gegen Störung der Hülle (KV-L), daraus Lemma Z und `Δ(q, q+2, q) = ω(q^{q−2})`.

**Stand:** Z-T gilt für periodische `T` in einer exakten `F_q`-linearen Hülle bis Rang 7. Für gestörte Hüllen gibt es nur FT-R (Rang 5/6): Ausreißer außerhalb der Hülle müssen zahlreich und additiv stark strukturiert sein (`Λ(O) ≥ (1−o(1))A²/(C₀+C)`). Strukturierte Ausreißer, etwa fast ein affiner Unterraum, sind nicht ausgeschlossen.

**Ziel:** Den Schritt von der exakten zur gestörten Hülle voranbringen, in den Rängen, in denen Z-T schon steht (≤ 7). Mögliche Richtungen, nicht verbindlich:
- strukturierte Ausreißer (Unterraum-artig) ausschließen oder ein Gegenmodell bauen, das FT-R erfüllt und trotzdem im Fenster liegt;
- eine robuste Fassung von Z7 (Skalarklassen-Argument mit Ausreißern) für Rang 7;
- prüfen, ob die Unabhängigkeit von `P` (KV-L, Bedingung 2), die H-R und FT-R nicht nutzen, den entscheidenden Hebel liefert.

Wähle den Weg, der dir am tragfähigsten erscheint. Ein Gegenmodell ist ebenso ein Ergebnis wie ein Satz. Rechne kleine Fälle exakt nach, wo es etwas prüft. Erwarte bei kleinem `q` keine asymptotische Aussage aus Daten.

## Was zurückkommen soll

- Datei `docs/fernziel/claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md`: oben Ergebnistabelle (Aussage | Ergebnis | vorgeschlagene Belegart | Stelle), darunter Beweise bzw. Skizzen, klar getrennt; Konstanten und Schwellen mit Abhängigkeit von `q`, `C₀`, `C`; Untergrenzen nicht aufrunden.
- Code unter `scripts/fernziel/zt_robust/` mit unveränderter Rohausgabe in der Datei oder daneben; Python mit `-I`, nur Standardbibliothek oder NumPy.
- Wenn das Ziel nicht erreicht wird: das stärkste Teilergebnis, die genaueste Stelle, an der es hängt, und was als Nächstes zu versuchen wäre.
- `verifiers/` nicht anfassen. Kurzzeile in `docs/RUN_LOG.md` (≤ 300 Zeichen).
