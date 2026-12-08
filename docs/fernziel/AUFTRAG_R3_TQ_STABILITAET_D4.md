# Auftrag N (ChatGPT): Stabilitätslemma für 3-Schnitte mit kleinerem Fehler und größerem ε-Bereich

**Ziel (eines):** D3/D4 aus Auftrag D durch ein Lemma D4′ ersetzen, dessen Fehlerterm kleiner ist als `20/√q` und dessen Gültigkeitsbereich über `u ≤ 1/100` hinausgeht. Dann in Satz Q (Fable) einsetzen. Das senkt die Schwelle `q₀` und hebt die Decke 3,0075 der Methode.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft Auftrag M (anderer Chat) an Q2 Fall b. Hier gilt Fall b mit Faktor 6 wie geliefert.

**Lesebasis** (vollständig, alles unter `docs/fernziel/`):
- `R3_TQ_KONSTANTE_OPT_CHATGPT.md` (D): §1 vollständig (D1–D4), dazu §4 (Grenze).
- `R3_TQ_STABILITAET_CHATGPT.md` (B3): S1–S4, insbesondere S2a und S4a.
- `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` (A2): §2, L1–L10.
- `claude/R3_TQ_DICHOTOMIE_FABLE.md`: Satz Q. Was er aus D4 braucht: (i) `k`-Intervall, (ii) Restüberschuss je H-Klasse `≤ 5uq`, (iii) mindestens `(1−8u)q` strukturierte Zweier. Daraus entsteht in Q2 Fall a der Koeffizient `84u`.
- `R3_TQ_DICHOTOMIE_ABNAHME_CLAUDE.md`, `R3_TQ_GEGENLESE_Q_ABNAHME_CLAUDE.md`: Prüfstand.
- `ideen/TQ_Q_KONSTANTE_SZENARIEN_AUSGABE.txt` (Skript `scripts/fernziel/ideen/tq_q_konstante_szenarien.py`): Szenarien.

**Woher der Fehler kommt.** In D1 tragen die niedrigen Knoten `3Lk` bei, mit `L ≈ √(28k)` in D4 bzw. `√(10k/3)` in D3. Daraus entstehen `20/√q` und `10/√q`. Der Bereich `u ≤ 1/100` stammt aus der Rollenrechnung von D4 (`1 − 8u > 5u` und die Schranke `D − D_w > 2q`).

**Was ein besseres Lemma bringt** (Szenarien, Fall b Faktor 6, Fehlerterme `δ` in D4 und `ê` in D3 ersetzt):

| Fehler | `u_max` | `q = 10⁵` | `10⁶` | `10⁸` |
|---|---|---:|---:|---:|
| `20/√q + 300/q` (wie D) | 1/100 | — | — | 3,0008 |
| `2/√q` | 1/100 | < 3 | 3,0008 | 3,0029 |
| `300/q` | 1/100 | < 3 | 3,0027 | 3,0031 |
| `300/q` | 1/42 | 3,0012 | 3,0045 | 3,0048 |

Bei `u = 1/42` wird `κ = 0`, weil `2 − 84u = 0`. Ein größerer Bereich nützt also nur, wenn die Koeffizienten von (ii) und (iii) mit wachsen oder kleiner werden.

**Ehrliche Grenze.** Die Bilanz von Q4 verlangt für `c > 3` schon `q > 20/a`. Selbst mit Faktor 4 und `u_max = 1/42` heißt das `q > 4500`. Tabellenzellen bewegt dieser Weg nicht. Ziel ist der Bereich `10⁴` bis `10⁶`.

**Teilfragen (drei, in dieser Reihenfolge):**
1. **Fehler.** Beweise D4′ mit den Aussagen (i)–(iii) von D4 und `u = ε + E(q)`, wobei `E(q)` deutlich kleiner ist als `20/√q + 300/q`. Ziel ist `E(q) = O(1/q)`, sonst `A/√q` mit `A ≤ 2`. Entsprechend für D3: `ρ_C ≥ 1 − ê′(q)`. Alle Konstanten explizit, mit Gültigkeitsbereich in `q`.
2. **Bereich.** Gilt D4′ für `u ≤ u_max` mit `u_max > 1/100`? Gib die Koeffizienten von (ii) und (iii) als Funktionen von `u` an, also `β₂(u)·uq` und `(1 − β₃(u)·u)q`.
3. **Einsetzen.** Leite den neuen Koeffizienten von Fall a (bisher `84u`) her und rechne mit eigenem Code `c` für `q₀ = 10⁴, 10⁵, 10⁶, 10⁸`, dazu die kleinste Schwelle mit `c > 3`. Untergrenzen nur abrunden.

**Prüfpflicht.** D4′ an `S₂`, `S₃(q)` und den Extremfällen aus D (§5) prüfen. Die Konstanten mit exakter oder rationaler Rechnung prüfen, wie D §5. Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Teilfrage 1 hat Vorrang. Gelingt nur ein Teil, zum Beispiel ein besseres `A` bei gleichem Bereich, diesen Teil sauber liefern und Teilfrage 2 offen lassen. Findet sich ein Grund, warum `Θ(1/√q)` für diesen Ansatz nicht zu unterbieten ist, ihn benennen und aufhören. Keine Arbeit an Q2 Fall b.

**Lieferung.** Eine Markdown-Datei `R3_TQ_STABILITAET_D4_CHATGPT.md`. Status je Aussage (Beweis, Skizze, Vermutung). Am Ende ein Satz: neues `E(q)`, `u_max`, Konstante und Schwelle, oder D4 bleibt (mit Grund).
