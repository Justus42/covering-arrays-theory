# Auftrag GEMINI-RS-VORARBEITEN: Vorarbeiten zu RS-RATIONAL und zur Klassengrenze (`docs/fernziel/AUFTRAG_GEMINI_RS_VORARBEITEN.md`)

Datum 08.12.2026. Auftraggeber Justus, Abnahme Claude (Orchestrator R3/R4). Ausführung: **Gemini Deep Research**, **ein** Prompt, in sich geschlossen.

---

**Prompt (zum Kopieren):**

Du machst einen Literaturabgleich für ein Mathematikprojekt über Covering Arrays. Erfinde keine Quelle, keine Satznummer und keine Formel; gib zu jeder Quelle vollständige Angabe, Link und **Lesestand** (Volltext gelesen / nur Abstract / nicht erreichbar). Schreibe nie „neu“, sondern „nicht gefunden in …“. Führe keine eigenen Rechnungen aus; wenn du doch rechnest, kennzeichne das ausdrücklich als ungeprüft.

**Hintergrund.** Ein Covering Array `CA(N; t, k, v)` ist ein `N × k`-Array über `v` Symbolen, in dem jede Auswahl von `t` Spalten alle `v^t` Tupel enthält; `CAN(t, k, v)` ist das kleinste `N`. Wir betrachten `k = t + 2` und `v = q = s + 1` mit einer Primzahlpotenz `s`.

**Unsere Aussagen (zu prüfen, ob bekannt):**
- (S1) Für `t = 2m − 1`, `n = t + 2 ≤ q`: Identifiziere die Symbole mit den Punkten der projektiven Geraden über `F_s`. Die Menge `A` aller Wörter der Länge `n`, die von einem Paar `(f, g) ≠ 0` von Polynomen vom Grad `< m` „bezeugt“ werden (an jeder Stelle `i` ist `(f(a_i), g(a_i))` null oder zeigt in die Richtung des Symbols), ist ein `CA(N; t, t+2, q)` mit `N = Σ_{e=0}^{m−1} C(n, e) s^e (s^{t−2e} + 1) ≤ q^t + (2 + 4/q) q^{t−1}`. `A` ist die disjunkte Vereinigung der Hamming-Kugeln vom Radius `m − 1 − deg φ` um die Wertevektoren aller rationalen Funktionen `φ` vom Grad `≤ m − 1` (Fehlstellen = Nullstellen eines gemeinsamen Faktors, wie beim Fehlerstellenpolynom von Berlekamp–Welch).
- (S2) Jedes Array einer verwandten Bauart (Wörter über der projektiven Geraden, deren zugeordnete Vektoren linear abhängig sind) hat mindestens `q^t + 2(q − 1) q^{t−2}` Zeilen.

**Frage 1 (Covering Arrays).** Welche Konstruktionen für `CA(N; t, t+2, v)` mit `v` = Primzahlpotenz + 1 und `t < v` sind bekannt, und mit welchem `N`? Insbesondere: (a) die in Tabellen als „Augment OA“ geführte Konstruktion (Erweiterung eines orthogonalen Arrays über `v − 1` Symbolen um ein Symbol): Quelle, genauer Satz, Formel für `N` bei `k = t + 2`; (b) Colbourn–Kéri–Rivas Soriano–Schlage-Puchta, „Covering and radius-covering arrays: constructions and classification“ (2010); (c) Ji–Yin, Li–Ji–Yin, Ji–Li–Yin (Stärke 3, 4, 5; z. B. `CA(v³ + v²/2; 3, 5, v)` oder Überschuss `2v^{t−1}` bei `t = 5`, `k = 7`): genaue Sätze und Voraussetzungen an `v`; (d) Fusion (Colbourn), Chateauneuf–Kreher, Martirosyan–Tran van Trung. Gibt es einen allgemeinen Satz mit Überschuss `(2 + o(1)) v^{t−1}` oder kleiner für `k = t + 2`, alle `t < v`?

**Frage 2 (Codierungstheorie).** Ist die Struktur in (S1) bekannt: Mengen von Wörtern über `P¹(F_s)` in kleinem Hamming-Abstand zu Wertevektoren rationaler Funktionen beschränkten Grades; Zerlegung in disjunkte Kugeln verschiedener Radien; die Anzahlformel? Suchbegriffe: Cauchy-Codes (Dür), rational function codes, rationale Interpolation mit unerreichbaren Punkten, Berlekamp–Welch, Deep Holes und Überdeckungsradius von Reed–Solomon-Codes, Zerlegungen des Hamming-Raums in Kugeln verschiedener Radien, Codes über der projektiven Geraden.

**Frage 3 (Untergrenzen).** Gibt es Untergrenzen für `CAN(t, t+2, v)` oder für eingeschränkte Bauarten, die mit (S2) vergleichbar sind (Überschuss der Ordnung `v^{t−1}` bei `t < v`)?

**Ausgabe.** Je Frage: (i) Quellenliste mit Lesestand; (ii) die relevanten Sätze wörtlich oder genau paraphrasiert mit Fundstelle; (iii) Fazit in höchstens sechs Sätzen: was ist bekannt, was nicht gefunden, was sollten wir im Volltext lesen.

---

Abnahme: Ergebnis an Claude; Ablage `docs/fernziel/GEMINI_RS_VORARBEITEN_<Datum>.pdf`; Abgleich als Nachtrag in `R3_ABNAHME_CLAUDE_2026-12-08.md` §2.2.
