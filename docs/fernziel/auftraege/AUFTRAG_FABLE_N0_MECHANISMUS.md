# Auftrag (Fable über die Bridge): der fehlende Mechanismus — erzwingt der starre Bereich viele Typ-0-Punkte?

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist; ein sauberes Teilergebnis ist mehr wert als ein abgebrochener Volltext.

## Lesebasis (alle mitgeschickt)

Deine Lieferung `claude/R3_TQ_KERN_BELEGUNG_FABLE.md` (ganz), ihre Gegenlese `R3_TQ_GEGENLESE_KERN_BELEGUNG_CHATGPT.md` (§1–§4, §6), die Rechnung `R3_TQ_F4A_CHATGPT.md` (§0–§4; Anhang nur bei Bedarf), `R3_TQ_KERN_DICHTE_CHATGPT.md` mit Prüfung `R3_TQ_KERN_DICHTE_PRUEFUNG_CLAUDE.md`, `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` (§0–§1, D^rob), `docs/THEOREMS.md` §4.

## Rahmen

**B (Gegenlesen ChatGPT, KERN-DICHTE zusätzlich von Hand durch Claude):** Lemma W mit `m̃ ≤ q(q−1)/(2q−3)`; (R) leer für `q = 4, 5, 7`; **Lemma N:** in (R) gilt `d = Θ(q^{q−2} + n₀/q³)`, also Lemma Z ⟺ `n₀ = ω(q^{q+1})`; W3; Lemma Δ. KERN-DICHTE: Für `q = 2^a`, `a ≥ 5`, gibt es Geradenkerne mit `H′ = q^{q−3}`; die Geradenstruktur allein erzwingt also nichts.

**Neu (F4-A, rechnergestützt, B):** Bei `q = 3` ist die Klasse in (R) bei `N = 33` nichtleer, mit `n₀ = 0` und genau dem Profil W2. Alle sechs Spaltenstreichungen des ca-tools-`CA(33; 3, 6, 3)` liegen darin; `N = 34, 35` sind im F4-A-Modell UNSAT. Kern und Belegung sind bei `q = 3` ohne Aufpreis verträglich. `q = 3` ist allerdings der einzige kleine Fall in (R) mit `m = 2`; `q = 4, 5, 7` sind leer.

**Lesart (von mir, prüfen):** `n₀` zählt leere Punkte mit Abstand `≥ 2` zu `S`. `n₀ = 0` heißt: `S` ist ein Überdeckungscode mit Radius 1 in `[q]^{q+2}`, in dem jeder leere Punkt auf höchstens zwei belegten Geraden liegt. Lemma Z in (R) verlangt also, dass solche **fast perfekten Überdeckungen mit Vielfachheit ≤ 2** für große `q` einen Anteil `ω(1/q)` unüberdeckter leerer Punkte lassen. Vielleicht trägt hier ein Nichtexistenz-Argument nach Art perfekter Codes (Lloyd-Bedingung, Tietäväinen–van Lint) oder ein Ergebnis zu mehrfachen Überdeckungen. Das ist eine ungeprüfte Vermutung meinerseits.

## Ziel (eines)

**Eine Untergrenze `n₀ = ω(q^{q+1})` in (R)**, oder eine Konstruktion, die die `q = 3`-Struktur auf unendlich viele `q` mit kleinem `n₀` überträgt (das widerlegte `ω` in (R)), oder die genaue Stelle.

Teilfragen, in dieser Reihenfolge:

1. **Was macht `q = 3` möglich?** Struktur des F4-A-Zeugen (Kreuzwürfel, Kerne, Überdeckung): Welche Eigenschaft hängt an `m = 2` oder `q = 3`, und welche würde sich auf `q = 6, 8, 9` (die nächsten Fälle mit nichtleerem Fenster) übertragen?
2. **Mechanismus.** Prüfe die Überdeckungs-Lesart. Gibt es eine Zählung oder ein Polynom-/Charakterargument (Lloyd-artig, Lemma Δ verschärft, oder lokal-global über die Kreuzwürfel), das für `m ≥ εq` mit `ε > 1/3` viele Typ-0-Punkte erzwingt? Satz-I-Technik, wenn sie passt.
3. **Nur falls 2 scheitert:** eine endliche, exakt entscheidbare Fassung für `q = 6` (`m = 3`), die ChatGPT oder Claude Code rechnen kann, mit Gate (prüft das Modell, nicht den Löser) und realistischer Größe.

## Form

Beweise von Hand nachprüfbar, Konstanten nicht optimieren. Lesebasis vollständig angeben, Untergrenzen nicht aufrunden, endliche Rechnungen nicht als allgemeine Aussagen ausgeben; Literatur nur nennen, wenn du sie sicher kennst, sonst als „zu prüfen“ markieren. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: bestes Teilergebnis und genaue Stelle; Teilfrage 3 nur, wenn Budget bleibt.
