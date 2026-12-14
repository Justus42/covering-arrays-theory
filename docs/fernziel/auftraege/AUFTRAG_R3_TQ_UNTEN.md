# Auftrag (ChatGPT): Untergrenze auf der Diagonale `t = q`

**Ziel (eines):** `Δ(q) := CAN(q, q+2, q) − q^q ≥ ω(q^{q−2})`, also mehr als die bekannte Schranke `(2 − o(1)) q^{q−2}`. Ideal wäre `Ω(q^{q−1})`, gefordert ist das nicht.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in `docs/fernziel/IDEEN_R3R4_FERN.md` §1: `A ⊂ [q]^n` trifft jede Koordinaten-2-Fläche, `n = q + 2`, `d = |A| − q^q`, `u = q^{q−1}`, `m_F = |A ∩ F|`, `E` = Zahl der leeren Flächen.

Lesebasis:
- `IDEEN_R3R4_FERN.md` §1, §3.1 (Messwerte), §4.2 (Satz H)
- `UEBERGANG_TQ.md` §1 und §2 (wo der Faktor `q` verloren geht; acht gescheiterte Ideen)
- `R3_DIAGONALE.md` (D12): Grenze der Kreuzungsrelaxation
- `FERNZIEL.md`, Zeilen „Untergrenze B2“ und „Methodengrenze, `t = q`“

Keine Literaturrecherche, keine Repo-Änderung.

**Was jeder Beweis überwinden muss** (bekannt, bitte nicht neu herleiten):
1. **Fraktionale Relaxierungen enden bei B2.** LP und SDP geben höchstens `O(q^{q−2})`, das Bernoulli-Profil `δ = 2/q` (D12) erfüllt alle 2-Flächen- und Richtungsstatistiken. Ein Beweis muss also Ganzzahligkeit benutzen.
2. **Satz H:** Lässt man eine Orientierung weg, ist `d = 0` erreichbar (`C_lin`, linear; leere Flächen nur in dieser Orientierung, paarweise disjunkt). Ein Beweis muss Orientierungsmengen mit chromatischer Zahl `≥ q + 2` benutzen und jede leere Fläche mit mindestens `c/(q−1)` Punkten bewerten. Die bisherige Kette schafft nur `O(1/q²)`.
3. **Reale Arrays:** Die besten Arrays (`q = 4, 5`, `d ≈ 1,3 u` bzw. `1,8 u`) haben keine vollen Geraden, fast keine Wörter im Abstand `≥ 2` (`H_0 ≈ 0`) und `m_F ≤ 4`. Geraden- und Lochargumente greifen deshalb nicht.

**Teilfragen.**
1. **Hauptziel:** Beweise `Δ(q) ≥ ω(q^{q−2})`. Naheliegender Kern: Wo in `C_lin` eine leere Fläche „einen ganzen Punkt kostet“, muss in einem echten Array dieselbe Ganzzahligkeit einen Überschuss erzwingen. Etwa so: Wenn `A` auf `K_{q+2}` ohne eine Kante wenige Überschusspunkte hat, ist es nahe an einer linearen Struktur, und die fehlende Orientierung kostet dann viel.
2. **Zwischenziel, falls 1 nicht gelingt:** derselbe Beweis für die Teilklasse der „flachen“ Arrays mit `m_F ≤ C` für alle Flächen (`C` fest). Die realen Arrays gehören dazu; `C_lin` gehört nicht dazu.
3. **Falls beides nicht gelingt:** Beschreibe das nächste Hindernis als expliziten Zeugen. Gesucht ist eine ganzzahlige oder gemischte Struktur, die alle Flächen trifft oder fast alle, mit `d = O(q^{q−2})`. Alternativ: Begründe, warum eine Struktur dieser Art nicht existieren kann.

**Lieferung.** Eine Markdown-Datei `R3_TQ_UNTEN_CHATGPT.md`. Jede Aussage bekommt einen Status: Beweis, Skizze oder Vermutung. Jede Ungleichung soll für `q = 3, 4, 5` an `C_lin` und an den Zahlen aus §3.1 prüfbar sein (Gleichheitsfälle nennen). Am Ende ein Satz: Welche der drei Teilfragen ist beantwortet?

**Abbruchregel.** Ein Durchgang. Steht nach dem Versuch an Teilfrage 1 und 2 kein Beweis, liefere Teilfrage 3 und höre auf.
