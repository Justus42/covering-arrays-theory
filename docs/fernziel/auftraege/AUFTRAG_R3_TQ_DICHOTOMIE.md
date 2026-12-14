# Auftrag K (ChatGPT): Dichotomie isoliert / nicht isoliert — Konstante über 3 für echte Arrays (`t = q`)

**Ziel (eines):** Eine Untergrenze `Δ(q, q+2, q) ≥ c·q^{q−2}` für **echte** Arrays mit `c > 3` und einer **expliziten, möglichst kleinen Schwelle** `q ≥ q₀`. Bisher gilt `3 + 10⁻⁷` erst ab `q ≥ 2,5·10¹⁹` (D). Jeder Gewinn bei realistischer Schwelle zählt, etwa `c = 3,01` ab `q ≥ 10⁴`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in der Lesebasis. Keine Literaturrecherche, keine Repo-Änderung. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_ISOLIERT_CHATGPT.md` (J2): I0–I5, besonders I2, I3, I4
- `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`: L0, L1, Satz T, K3
- `R3_TQ_J_MESSUNG_ABNAHME_CLAUDE.md`: Urteile zu J1, J2 und Messung
- `R3_TQ_KONSTANTE_OPT_CHATGPT.md` (D): bisherige Konstante `3 + 10⁻⁷` und ihre Schwelle
- `R3_TQ_STABILITAET_CHATGPT.md` (B3): Stabilitätslemma, gewichtete Fünf-Schnitt-Obstruktion
- `messung/SATZ_T_MESSUNG.md`: echte Arrays `q = 4, 5`

Echte Arrays erfüllen M3P. Alles, was unter M3P bewiesen ist, gilt also für sie.

**Lage.**
- J1: Reine Zählung (K4a, L4, Satz T) endet bei 3. Mehr braucht Geometrie.
- J2: Unter reiner Isolation gilt `8 − o(1)`. Es fehlt die Fassung für gemischte Konten.
- Messung: Echte Arrays haben keine isolierten schweren Flächen, sondern Blöcke und Schichten. Satz T K3 macht Schichten teuer (`Ω(q^{q−1})`).

Gesucht ist eine Dichotomie mit Kostenverteilung:
- **Fall a:** Eine schwere Fläche (oder ein billiger Schnitt) ist fast isoliert. Dann greift eine robuste Fassung von I2/I3, die Kapazität der gemeinsamen Geraden.
- **Fall b:** Sie ist es nicht. Dann tragen die nicht-trivialen Nachbarebenen durch ihre Zeugenpunkte zusätzlichen Überschuss, der sich im Konto K4a, in Satz T oder über die Schichtkosten aus K3 verrechnen lässt.

**Teilfragen (zwei):**
1. **Lemma.** Formuliere die Dichotomie mit einem Parameter, etwa dem Anteil der Zeugenpunkte mit beiden Singleton-Wänden. Beweise für beide Fälle eine Kostenschranke je Überschusseinheit, die über der bisherigen lokalen Quote liegt.
2. **Konstante.** Füge die Fälle zu `c > 3` zusammen. Gib `c` und `q₀` explizit an und vergleiche mit D. Gelingt nur eine Seite, liefere sie mit genauer Benennung der Lücke.

**Prüfpflicht.**
- Die Ungleichungen an echten Mengen prüfen: K2, Zufallsmengen in `[q]^{q+2}` für `q = 3, 4`, dazu die echten Arrays aus der Messung (CA(340;4,6,4), CA(4250;5,7,5); Daten über die Messung im Repo).
- Die endliche Schranke für `q = 5, 6, 7` gegen M6 (196/2192/29973) und A3 (CAN 285/3372/49410 für `q = 4/5/6`) stellen.
- Eigener Code, Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Ist Teil 1 nicht bewiesen, nicht zu Teil 2 übergehen. Liefere dann die beste Teilaussage und die Lücke in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_DICHOTOMIE_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: `c = …` ab `q₀ = …` für echte Arrays, oder Lücke.
