# Auftrag (ChatGPT): KORANG-S4 — periodische echte Mengen mit Korang ≤ 4

**Ziel (eines):** Einen vollständigen, sauberen Beweis liefern, dass periodische echte Mengen mit Korang `s ≤ 4` (Kern ist `s = 4`) auf der Diagonale `t = q`, `k = q+2` den Überschuss `d = ω(q^{q−2})` brauchen. Mit expliziten Schranken. Das ist die unterste Sprosse der Korang-Leiter ([Sichtung](../R3_TQ_IDEEN_KORRELATION_SICHTUNG_CLAUDE.md)). Fables Skizze B2 dazu ist bisher ungeprüft.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Repo-Änderung. Literatur nur aus dem eigenen Wissen zu klassischen Sätzen (Jamison, Brouwer–Schrijver, Rédei, Alon–Füredi), jeweils mit Fundstelle. Ein Durchgang. Parallel läuft eine Messung (Claude Code); nicht darauf warten.

**Lesebasis** (vollständig, alles unter `docs/fernziel/`):
- `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`: §4 B1 und B2 (Fables Skizze), Satz T, K1.
- `claude/R3_TQ_IDEEN_KORRELATION_FABLE.md`: Ansatz 2 (Korang-Leiter, Jamison-Sprosse).
- `R3_TQ_IDEEN_KORRELATION_CHATGPT.md`: Ansatz 3 (Korang-5-Modell).
- `R3_TQ_IDEEN_KORRELATION_SICHTUNG_CLAUDE.md`: Einordnung.
- `IDEEN_FABLE.md` §3.2 (Satz RG, Rang-Klasse): eine **andere** Klasse; zur Abgrenzung.

**Rahmenmodell.**
- `q` Primzahlpotenz, `Λ: F_q^{q+2} → F_q^s` linear und surjektiv mit Spalten `λ_1, …, λ_{q+2}`, `W ⊆ F_q^s`, `S = Λ^{-1}(W)`.
- Dann ist `|S| = |W|·q^{q+2−s}` und `d = q^{q+2−s}·(|W| − q^{s−2})`.
- `d = O(q^{q−2})` heißt `δ_s := |W| − q^{s−2} = O(q^{s−4})`. Für `s = 3` wäre das `δ₃ = 0`, also ein OA der Stärke `q` mit `q+2` Spalten; das verbietet die Bush-Schranke. Also gilt dort sofort `d ≥ q^{q−1}`. **Die erste echte Sprosse ist `s = 4`:** `d = O(q^{q−2})` heißt dort `δ₄ = O(1)`.

**Teilfragen (drei, in dieser Reihenfolge):**
1. **Reduktion.** Wann ist `S` echt? Genau dann, wenn `W` jede Nebenklasse jedes Unterraums `⟨λ_i, λ_j⟩` trifft. Sauber begründen, auch für abhängige Spaltenpaare (dann ist der Unterraum eindimensional), und die Formel für `d` bestätigen.
2. **Sprosse `s = 3`, nur zur Kalibrierung, kurz.** Bestätige `δ₃ ≥ 1` (Bush). Prüfe Fables Jamison-Schluss `δ₃ ≥ q − 1` für Bögen. Sag, ob und wie er für beliebige `Λ` gilt (Projektion längs `λ_i`; welche Richtungen kommen vor?). Höchstens eine halbe Seite.
3. **Sprosse `s = 4`.**
   - Fables Skizze B2 prüfen und ohne Rückgriff auf M3P-Begriffe neu beweisen: `δ₄ = |W| − q² → ∞`, möglichst `δ₄ ≥ c·q`.
   - Folgerung explizit: Jede periodische echte Menge mit `s ≤ 4` hat `d ≥ c·q^{q−1}` bzw. `d/q^{q−2} → ∞`.
   - Abgrenzung zu Satz RG in einem Absatz.

**Prüfpflicht.** Eigener Code:
- Für `q = 3, 4, 5` und einige `Λ` (Bogen, Normkurve, degenerierte Fälle) die Reduktion aus Teilfrage 1 an konkreten `W` nachprüfen.
- Für `s = 3` das kleinste `|W|` exakt bestimmen, mindestens für `q = 3` und `q = 4`, und mit der Schranke vergleichen.

Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Hält B2 nicht, genau benennen wo, die beste bewiesene Aussage liefern und aufhören. Keine Arbeit an `s ≥ 5`.

**Lieferung.** Eine Markdown-Datei `R3_TQ_KORANG_S4_CHATGPT.md`. Status je Aussage (Beweis, Skizze, Vermutung). Am Ende ein Satz: was für `s = 3` und `s = 4` bewiesen ist.
