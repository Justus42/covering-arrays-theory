# Auftrag GEMINI-TURAN: Literaturabgleich Turán-Dichte der 2-Fläche im q-ären Würfel (`docs/fernziel/AUFTRAG_GEMINI_TURAN.md`)

Datum 06.12.2026. Auftraggeber Justus, Abnahme Claude. Ausführung: Gemini Deep Research (App). Der Prompt unten ist in sich geschlossen (die App liest keine Repo-Links) und in Teilschritte mit OK gegliedert.

---

**Prompt (zum Kopieren):**

Du machst einen Literaturabgleich für ein Mathematikprojekt. Arbeite in vier Teilschritten und **warte nach jedem Teilschritt auf mein „OK“**.

**Hintergrund.** Für `q ≥ 2` und `n ≥ 2` sei `[q]^n` der `q`-äre Würfel. Eine *Koordinaten-2-Fläche* entsteht, wenn man `n − 2` Koordinaten festlegt und zwei frei lässt (`q²` Punkte). Sei `h(n, q)` die kleinste Dichte `|A|/q^n` einer Menge `A ⊆ [q]^n`, die jede Koordinaten-2-Fläche trifft. Äquivalent ist `1 − h(n,q)` die größte Dichte einer Menge ohne volle 2-Fläche (Knoten-Turán-Dichte der vollen `q`-ären 2-Fläche). Ebenso äquivalent: `q^n h(n,q) = CAN(n−2, n, q)`, die Covering-Array-Zahl der Stärke `t = n − 2` mit `k = t + 2` Spalten. Schreibe `h(n,q) = (1 + δ)/q²`; `δ` ist in `n` nicht fallend und hat einen Grenzwert `γ(q)`.

**Unsere Aussagen (zu prüfen, ob bekannt):**
- (T1) `γ(q) ≤ (3 + o(1))/q` für `q = s + 1`, `s` Primzahlpotenz; allgemeiner für `k = t + r`: Überschuss `≤ (r+1+o(1)) q^{t−1}` (Konstruktion: Wörter über der projektiven Geraden `PG(1,s)`, deren zugeordnete Vektoren in `F_s^{t+2r−1}` linear abhängig sind).
- (T2) `γ(q) ≥ (q−1)/(2q² − q + 1)` für alle `q ≥ 2` (Zählargument mit Hamming-Kugeln und Symbolschnitten), also `γ(q) = Θ(1/q)` auf `q = s + 1`; asymptotisch sogar `γ(q) ≥ (121/120 − o(1))/q`.
- (T3) `γ(q) < 3` für alle `q` (Summen-/Achsenmengen-Konstruktion).
Bekannt ist uns: `γ(2) = 1/3`; Li und Hao (2022, *The vertex Turán density in 3-ary n-cubes*) bestimmen die Dichte der vollen 2-Fläche für `q = 3` nicht; Ellis–Ivan–Leader (2024) und Alon (2024) behandeln binäre Würfel bzw. Daisies; Tang–Chen (1984) enthalten eine Summen-Konstruktion modulo `2q − 1`.

**Teilschritt 1.** Kläre Begriffe und Suchbegriffe: Unter welchen Namen läuft dieses Problem (vertex Turán density, hypercube Turán, q-ary cube, subcube hitting sets, covering arrays `k = t+2`, sum-free / face-hitting sets, „Zarankiewicz“-artige Würfelprobleme, Kostochka, Johnson–Talbot u. a.)? Nenne den Suchplan. Dann warte.

**Teilschritt 2.** Quellenliste: alle Arbeiten (insbesondere 2015–2026, arXiv eingeschlossen), die Schranken für `h(n,q)`, `γ(q)` oder die Knoten-Turán-Dichte von `q`-ären Unterwürfeln der Dimension `d ≥ 2` mit `q ≥ 3` angeben, auch Arbeiten über Covering Arrays mit `k = t + 2` oder `k = t + r`. Je Quelle: vollständige Angabe, Link, **Lesestand** (Volltext gelesen / nur Abstract / nicht erreichbar). Erfinde keine Quelle und keine Satznummer. Dann warte.

**Teilschritt 3.** Abgleich: Tabelle Quelle × (T1), (T2), (T3) mit „enthält“ / „Spezialfall“ / „verwandt, aber verschieden“ / „unabhängig“ / „offen (kein Volltext)“, je mit einem Satz Begründung und Fundstelle (Satz, Seite). Besonders: Ist die Asymptotik `γ(q) = Θ(1/q)` (oder `h = (1 + Θ(1/q))/q²`) irgendwo bekannt? Ist die Äquivalenz zu Covering Arrays in der Turán-Literatur benutzt? Dann warte.

**Teilschritt 4.** Fazit in höchstens zehn Sätzen: Was ist bekannt, was nicht gefunden, welche Arbeiten sollten wir im Volltext lesen, wer arbeitet aktuell daran. Keine Aussage „neu“, nur „nicht gefunden in …“.

---

Abnahme: Ergebnis (PDF oder Text) an Claude; Ablage `docs/fernziel/GEMINI_TURAN_<Datum>.pdf`, Abgleich in `NEUHEIT_ABNAHME_CLAUDE.md`.
