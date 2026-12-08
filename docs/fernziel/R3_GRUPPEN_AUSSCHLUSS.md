# Gruppenfärbungen: zwei Ausschlusskriterien (ChatGPT) und Gegenlese (`docs/fernziel/R3_GRUPPEN_AUSSCHLUSS.md`)

- **Datum:** 08.12.2026. Quelle: Chattext von ChatGPT, von Justus um 09:44 Uhr weitergegeben („zur Gegenlese“), hier inhaltlich wiedergegeben. Gegenlese: Claude (Orchestrator R3/R4). Rechnung: [`r3r4_gruppen_ausschluss.py`](../../scripts/fernziel/ideen/r3r4_gruppen_ausschluss.py), Ausgabe [`ideen/r3r4_gruppen_ausschluss.txt`](ideen/r3r4_gruppen_ausschluss.txt) (2 s).
- **Rahmen:** reguläre Gruppenfärbung (`H = 1`): `S ⊆ G`, `|S| = q`, `S·b·S = G` für jedes `b ∈ G`; dann `p(q) ≥ |G|` ([`R3R4_RECHNUNG.md`](R3R4_RECHNUNG.md) §A2.1). Nebenklassenfärbungen (`H ≠ 1`) sind nicht erfasst.

## 1. Ungerade Ordnung: `|G| ≤ q(q+1)/2` — angenommen, B

**Aussage.** Ist `|G|` ungerade und `S·b·S = G` für jedes `b`, so ist `|G| ≤ q(q+1)/2`.

**Beweis (nach der Skizze von ChatGPT, ausgeschrieben).** Für jedes `b` liegt `b^{−1}` in `S b S`, also `s b t b = 1` für ein Paar `(s, t)`. Das heißt `(bt)² = s^{−1}t`. In einer Gruppe ungerader Ordnung ist Quadrieren bijektiv; mit `r = √(s^{−1}t)` ist `b = r t^{−1}`. Das Paar `(t, s)` gibt `r^{−1} s^{−1}`, und `r t^{−1} s = r·(s^{−1}t)^{−1} = r·r^{−2} = r^{−1}`, also dasselbe `b`. Jedes `b` gehört damit zu einem ungeordneten Paar aus `S` (mit Wiederholung); davon gibt es `q(q+1)/2`. ∎

**Rechnung.** In `Z_7 ⋊ Z_3`, `Z_13 ⋊ Z_3`, `Z_11 ⋊ Z_5` (nicht abelsch, ungerade), `q = 3…7`, je 300 zufällige `S`: Die Menge `{b : b^{−1} ∈ S b S}` ist in allen 4.500 Fällen gleich `{√(s^{−1}t)·t^{−1}}` und nie größer als `q(q+1)/2`.

**Folge.** Die abelsche Grenze gilt für alle Gruppen ungerader Ordnung. Mehr als `q(q+1)/2` Farben kann eine reguläre Gruppenfärbung nur in Gruppen gerader Ordnung haben.

**Zusatz der Gegenlese (C).** Für beliebige Ordnung, mit `ρ(x)` = Zahl der Quadratwurzeln von `x`: `|G| ≤ q·ρ(1) + ½ Σ_{s≠t} ρ(s^{−1}t)` (dieselbe Paarung `(s, t, y) ↔ (t, s, y^{−1})`). Über `q(q+1)/2` kommt man also nur, wenn die Quotienten `s^{−1}t` viele Quadratwurzeln haben. In `SL(2,3)` ist `ρ(1) = 2`, `ρ(−1) = 6`.

## 2. Volle affine Gruppe `AGL(1, s)`: `q − s = Ω(s^{1/3})` — plausibel, C (kein Beweistext)

**Aussage der Quelle.** In `G = AGL(1, s)` (Ordnung `s(s−1)`) verlangt `S·b·S = G` für alle `b`, dass `q − s = Ω(s^{1/3})`. Damit gibt diese Bauart nicht `q² − O(q)` Farben.

**Was die Gegenlese nachvollzogen hat.**
- *Umformulierung (hergeleitet, richtig):* Mit `b = (β, γ)` und `(a, c)·(a', c') = (aa', ac' + c)` ist die Ausgabe von `(s, t)` gleich `(a_s β a_t, a_s β c_t + c_s + γ a_s)`. Für festes `β` und festen Zielmultiplikator `A` muss die Punktmenge `P_A = {(a_s, a_s β c_t + c_s) : a_s a_t = A/β}` jede nichtvertikale Gerade `y = C − γx` der affinen Ebene treffen.
- *Blockierungsschranke (gerechnet, Beweis fehlt):* Eine Menge in `AG(2, s)`, die jede nichtvertikale Gerade trifft und auf genau `d` vertikalen Geraden liegt, hat mindestens `s + d − 1` Punkte. Erschöpfend bestätigt für `s = 3, 4, 5` und alle `d` (Minimum genau `s + d − 1`). Für `d = s` ist das die Schranke von Jamison und Brouwer–Schrijver; die Fassung mit `d` ist in der Quelle nur zitiert, nicht bewiesen. Summiert über `A` (`Σ_A d_A = d²` bei `d` belegten Multiplikatoren) bleibt für Kollisionen höchstens `q² − (s−1)² − d²`.
- *Kollisionsschranke (nicht geprüft):* „bei `d < s/4` im Mittel über `β` mindestens `9s²/(64d)`“. Die Größenordnung `s²/d` ist nachvollziehbar (in einer Faserpaarung fallen `n·n'` Paare auf höchstens `s` Werte; gemittelt über die Skalierung gibt es etwa `n²n'²/s` geordnete Kollisionen bei Vielfachheit höchstens `min(n, n')`); die Konstante und die Randbedingungen nicht.
- *Zusammensetzung:* `c·s²/d ≤ 2s(q − s + 1) − d²` für jedes `d` erzwingt `q − s ≳ s^{1/3}` (Minimum bei `d ≈ s^{2/3}`). Stimmen beide Bausteine, folgt die Aussage.

**Urteil.** Mechanismus schlüssig, zwei Bausteine ohne Beweistext; bis zur Lieferung Status C. Reichweite laut Quelle: nur die volle affine Gruppe mit `H = 1`; affine Untergruppen, Nebenklassenfärbungen und `SL(2,3)` sind nicht berührt.

## 3. Folgen

- Zur zurückgestellten Suche in größeren Gruppen (Abnahme PR #247, §4 Nr. 3): Gruppen ungerader Ordnung scheiden aus (B), die volle affine Gruppe als Weg zu `q² − O(q)` voraussichtlich auch (C). Übrig bleiben Gruppen gerader Ordnung mit vielen Quadratwurzeln (etwa `SL(2, p)`, `PSL(2, p)`), affine Untergruppen und Nebenklassenfärbungen.
- Zu P5, Vorüberlegung 3 (`|G| ≤ (1/2 + o(1)) q²`?): für ungerade Ordnung beantwortet, und zwar exakt.
