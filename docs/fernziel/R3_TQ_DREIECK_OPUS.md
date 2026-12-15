# Dreiecks-Designs und Partnerbedingung (R3/R4, `t = q`, Schubfach-Linie)

**Auftrag:** Die Frage aus [Kugel](R3_TQ_KUGEL_OPUS.md) §6.3 entscheiden. Gibt es für `r ≥ 6` Überdeckungen mit kleinem Überschuss, schweren Flächen in deutlich mehr als `r` Typen, Matching an jedem Punkt, ohne gemeinsame Zentren und mit `N_{≥2}/e` deutlich über `rq`? Dazu kommt der Abschnitt zur Konzentrationsfrage aus dem Nachtrag zum Auftrag (Nachtrag 40). Bearbeitet in Claude Code am 15.12.2026, Branch `claude/exciting-newton-dqkelo`. Code und Rohausgaben liegen in [`scripts/fernziel/dreieck/`](../../scripts/fernziel/dreieck/). Nicht gegengelesen.

## 0. Ergebnis

- **Exakte Form (C):** Für jedes `r` sind die lokalen Bedingungen aus 3-Flachs jetzt ausgeschrieben (§1). Ein *exaktes* Dreiecks-Design hat `u_F ∈ {1, w}` für alle Flächen und an jedem Punkt ein Matching aus schweren Typen. Dafür gilt:
  - genau `k ≤ 2`;
  - `N_{≥2}/e = C(r,2)·w`;
  - `w ≤ (q−1)/2` (das ist `θ < 1/2`, bisher Skizze).
  - Alle `C(r,2)` Typen sind schwer.
  - Die 3-Flach-Bedingung verbietet `N_{≥2}/e > rq` **nicht**: Für `r = 6` und `q ≥ 6` läge `C(r,2)(q−1)/2` über `rq`.
- **Konstruktionen (C, nachgezählt):** Exakte Designs gibt es für `r = 3` (Stern, jedes ungerade `q`, Satz D3) und für `r = 4` (Dreieck plus vierter Punkt, `q = 2^h ≥ 8`, Satz D4, `N/e = 3q − 6`). Die Schranke `w ≤ (q−1)/2` ist damit scharf. Beide liegen unter Satz M.
- **Bruch bei `r = 5` (Messung, CP-SAT):** Für `r = 5` gibt es kein exaktes Design bei `q = 7, 8` (alle zulässigen `w`). Nach Lemma D3 gibt es dann auch für kein `r ≥ 5` eines. Das gilt ebenso für `q = 5`, für `q = 9` mit `w = 3, 4` und für `q = 11` mit `w = 4, 5`; dort gibt es schon für `r = 4` keines. Bei `q = 8` hätte ein exaktes Design mit `r = 6` den Wert `N/e = 45 > 39 = rq − r²/4`; es existiert nicht.
- **Die Bruchstelle liegt im 4-Flach, nicht im 3-Flach.** In allen gerechneten Fällen mit `w ≥ 3` braucht ein schwerer Punkt in jedem 4-Flach durch seine schwere Fläche `{i,j}` auch die Partnerfläche `{l,m}` schwer (Vermutung A, §3). Aus Vermutung A folgt sofort, dass es für `r ≥ 5` kein exaktes Design gibt (Satz P, C).
- **Robuste Form: offen.** Gefragt sind Designs mit etwas leichtem Überschuss. Ich habe keine Konstruktion mit `N/e > rq` gefunden. Die direkte CP-SAT-Suche (`r = 6`, `q = 7, 8`) liegt bei höchstens `0,72·rq`, und ihre Schranken sind wertlos (§4). Ob ein fehlender Partner `Ω(w)` leichten Überschuss kostet, ist die eigentliche offene Frage (Vermutung P, Skizze). Kugel-Stabilität bleibt offen.
- **Konzentrationsfrage (C, §6):** Das Kriterium aus Nr. 173 lässt sich auf die **Flächen von `T`** zurückführen, unabhängig von `r`. Sei `φ_h` der Anteil des Flächenüberschusses von `T` auf Flächen mit `u_F > h`. Dann gilt `s ≥ (q−1)b/(1 + (h + qφ_h)·q(q−1)/2)`, und `φ_h ≤ f_{h/q}`. Z-T folgt also schon, wenn `φ_{εq} → 0` für jedes `ε`. Ein Gegenbeispiel muss einen festen Anteil seines Überschusses auf Flächen mit `u_F > εq` legen. Genau dort greift die Partnerbedingung.

| Aussage | Stand | Beleg | Ort |
|---|---|---|---|
| Lemma D1: exakte Designs haben `k ≤ 2`, `N_{≥2}/e = C(r,2)·w` | bewiesen | C | §1 |
| Lemma D2: im 3-Flach `n_t(G) = n(G)` für alle drei Typen, `n(G)(2w+1) ≤ q`, also `w ≤ (q−1)/2` | bewiesen | C | §1 |
| Lemma D3: eine schwere Fläche ⇒ alle Typen schwer; Einschränkung auf Unterflachs bleibt exakt | bewiesen | C | §1 |
| Satz D3 (`r = 3`, `q` ungerade, `w = (q−1)/2`), Satz D4 (`r = 4`, `q = 2^h ≥ 8`, `w = q/2 − 1`, `N/e = 3q − 6`) | bewiesen, nachgezählt `q ≤ 32` | C | §2 |
| Kein exaktes Design für `r = 5`, `q = 7, 8`; damit keines für `r ≥ 5` bei `q ∈ {5, 7, 8}` | CP-SAT `INFEASIBLE` | Messung | §3 |
| Vermutung A (Partnerbedingung, `r = 4`, `w ≥ 3`) | geprüft `q = 8` | Messung | §3 |
| Satz P: Vermutung A ⇒ kein exaktes Design für `r ≥ 5`, `w ≥ 3`; unter A gilt für `r = 4` `e ≥ w(w−1)` | bewiesen (bedingt) | C | §3 |
| Direkte Suche `r = 6` (`q = 7, 8`, `c = 3`): kein `N/e > rq` | heuristisch erfolglos | Messung | §4 |
| Satz K′: `s ≥ (q−1)b/(1 + (h + qφ_h)q(q−1)/2)`, `φ_h ≤ f_{h/q}`, Z-T ⇐ `φ_{εq} → 0` | bewiesen | C | §6 |
| Vermutung P (quantitative Partnerbedingung) ⇒ `φ_{εq} → 0` | Skizze | Skizze | §5, §6 |

## 1. Exakte Designs

Bezeichnungen wie in [Kugel](R3_TQ_KUGEL_OPUS.md) §0. `L` ist eine lateinische Hülle mit `r` Koordinaten, `S` eine Überdeckung, `u_F = |S ∩ F|`, `e = |S| − q^{r−2}`. Für `a ∉ L` ist `k(a)` die Zahl der Nachbarn von `a` in `S`.

**Definition.** Sei `w ≥ 2`. `S` heißt *exaktes Design der Breite `w`*, wenn
1. `u_F ∈ {1, w}` für jede 2-Fläche `F` gilt,
2. mindestens eine Fläche schwer ist (`u_F = w`),
3. an jedem Punkt von `S` die Typen der schweren Flächen durch den Punkt ein Matching auf `[r]` bilden.

Das ist der Idealfall aus Kugel §6.1 (Punkte 1–3) mit `θ = w/q`.

**Lemma D1.** In einem exakten Design gilt `k(a) ≤ 2` für alle `a ∉ L`. Jeder Typ hat `n = e/(w−1)` schwere Flächen, und
`N_{≥2} = Σ_F u_F(u_F − 1) = C(r,2)·e·w`, also `N_{≥2}/e = C(r,2)·w`.

*Beweis.*
- Sei `y_i` der Nachbar von `a` in Richtung `i` (in der linearen Hülle `a − δe_i`). Zwei Nachbarn `y_i`, `y_j` stimmen außerhalb von `{i, j}` überein, liegen also auf derselben Fläche vom Typ `ij`.
- Hätte `a` drei Nachbarn `y_i`, `y_j`, `y_l` in `S`, so hätte die Fläche `F_ij(y_i)` mindestens zwei Punkte, also `u = w`, und ebenso `F_il(y_i)`. Am Punkt `y_i` wären dann `ij` und `il` schwer, kein Matching.
- Also ist `k ≤ 2` und `N_{≥2} = N_2 = Σ_a C(k(a), 2) = Σ_F u_F(u_F − 1)` (Paarzählung (P1)).
- Je Typ gilt `Σ_F (u_F − 1) = e` mit `u_F − 1 ∈ {0, w − 1}`. Also hat jeder Typ `e/(w−1)` schwere Flächen, und `Σ_F u_F(u_F−1) = C(r,2)·(e/(w−1))·w(w−1)`. □

**Lemma D2 (3-Flach).** Sei `G` ein 3-Flach mit den Typen `ij`, `il`, `jl` und `e_G = |S ∩ G| − q`.
- Jeder der drei Typen hat in `G` genau `n(G) = e_G/(w−1)` schwere Flächen.
- Die belegten Punktmengen `F ∩ S` der schweren Flächen verschiedener Typen in `G` sind disjunkt (nicht die geometrischen Flächen selbst).
- Es gilt `3n(G)·w ≤ q + n(G)(w−1)`, also `n(G)(2w + 1) ≤ q`.
- Insbesondere ist `w ≤ (q−1)/2`; dafür wählt man `G` durch eine schwere Fläche, also `n(G) ≥ 1` (ein beliebiges `G` kann `n(G) = 0` haben). *(Präzisierungen nach Gegenlese, Nachtrag 42.)*

*Beweis.*
- Die Flächen eines Typs in `G` zerlegen `G`, also hat jeder der drei Typen den Überschuss `e_G` in `G`, und jede Fläche trägt `0` oder `w − 1`.
- Zwei der drei Typen haben immer einen gemeinsamen Index. Ein Punkt auf schweren Flächen zweier Typen verletzt also das Matching.
- Die drei Mengen schwerer Punkte haben je `n(G)·w` Elemente und liegen disjunkt in `S ∩ G`. □

**Lemma D3 (Abschluss, Einschränkung).**
- (a) Hat ein Typ eine schwere Fläche, so haben alle Typen schwere Flächen.
- (b) Sei `W` ein Flach mit Koordinatenmenge `K`, `|K| ≥ 3`, das eine schwere Fläche enthält. Dann ist `S ∩ W` ein exaktes Design der Breite `w` in der lateinischen Hülle `W` mit `|K|` Koordinaten.
- **Folgerung:** Gibt es für `(q, r₀, w)` kein exaktes Design, so auch für kein `r ≥ r₀`.

*Beweis.*
- (a) Ist `F` vom Typ `ij` schwer, so hat das 3-Flach `G_l(F)` nach D2 `n(G) ≥ 1`, also schwere Flächen der Typen `il` und `jl`. Der Kantengraph von `K_r` ist zusammenhängend.
- (b) Die Flächen von `W` sind Flächen von `L` mit demselben `u_F`. Matching und Überdeckung vererben sich. □

**Was das für §6.3 heißt (C).** Nach D1 und D2 hat ein exaktes Design genau `N_{≥2}/e = C(r,2)·w ≤ C(r,2)(q−1)/2`.
- Die obere Schranke `C(r,2)(q−1)/2` liegt genau dann über `rq`, wenn `(r−1)(q−1) > 4q`. Für `r ≤ 5` ist das nie der Fall, für `r = 6` ab `q ≥ 6`.
- Ganzzahlig, mit `w = ⌊(q−1)/2⌋` und `r = 6`, ist `15w > 6q` für ungerade `q ≥ 7` und für gerade `q ≥ 12`. Bei `q = 8` ist `15·3 = 45 < 48 = rq`, aber `> 39 = rq − r²/4` (Satz M). Satz M wird für `r = 6` bei jedem `q ≥ 5` übertroffen.
- Die 3-Flach-Bedingung schließt Dreiecks-Designs also **nicht** aus. Die Skizze „`θ < 1/2`“ aus Kugel §6.3 ist für exakte Designs jetzt bewiesen und scharf (§2), aber zu schwach.

## 2. Konstruktionen

Beide Konstruktionen sind Quotientenmodelle mit `c = 2` ([Kugel](R3_TQ_KUGEL_OPUS.md) §1, Lemma Q). Die schweren Geraden einer Richtung `d` geben schwere Flächen genau der Typen `{i,j}` mit `u_i − u_j ∥ d`.

**Satz D3 (`r = 3`, `q` ungerade, `q ≥ 5`).** Sei `P = {(0,0), (1,0), (0,1)}`; das ist die volle Hülle. Sei `A ⊂ F_q^*` mit `A ⊔ (−A) = F_q^*`. Setze

`C = {(a, 0) : a ∉ A, a ≠ 0} ∪ {(0, b) : b ∈ A} ∪ {(a, −a) : a ∈ A}`.

`C` ist ein exaktes Design der Breite `w = (q−1)/2` mit `e = (q−3)/2` und `N_{≥2}/e = 3(q−1)/2`. Die drei schweren Geraden laufen durch den Punkt `(0,0) ∉ C`; es ist ein Stern mit leerem Zentrum.

*Beweis.*
- Zeilen `y = c ≠ 0` trifft genau einer der Punkte `(0, c)` (falls `c ∈ A`) oder `(−c, c)` (falls `−c ∈ A`, also `c ∉ A`).
- Spalten `x = c ≠ 0` trifft genau `(c, 0)` (falls `c ∉ A`) oder `(c, −c)` (falls `c ∈ A`).
- Diagonalen `x + y = c ≠ 0` trifft genau `(c, 0)` oder `(0, c)`.
- Die Geraden `y = 0`, `x = 0` und `x + y = 0` tragen je `(q−1)/2` Punkte. Sie schneiden sich nur in `(0,0) ∉ C`, also liegt jeder schwere Punkt auf genau einer schweren Geraden. □

**Satz D4 (`r = 4`, `q = 2^h ≥ 8`).** Sei `P = {(0,0), (1,0), (0,1), (1,1)} = F_2²`.
- In Charakteristik 2 sind beide Diagonalen parallel. Jede der drei Richtungen `(1,0)`, `(0,1)`, `(1,1)` trägt also ein perfektes Matching von `[4]`, und zusammen sind das die drei Matchings von `K_4`.
- Sei `U = F_q ∖ {0, 1}` und `B ⊂ U` mit `B ⊔ (B + 1) = U` (aus jedem Paar `{x, x+1}` ein Element). Sei `A = B + 1`.
- Setze `C = {(x, 0) : x ∈ A} ∪ {(0, y) : y ∈ B} ∪ {(x, x + 1) : x ∈ B} ∪ {(1, 1)}`.

Dann ist `S(C)` ein exaktes Design der Breite `w = q/2 − 1` in der linearen Hülle mit `r = 4`, mit `e = q(q/2 − 2)` und `N_{≥2}/e = 6w = 3q − 6`. Die drei schweren Geraden `y = 0`, `x = 0`, `x + y = 1` bilden ein Dreieck mit den Ecken `(0,0)`, `(1,0)`, `(0,1) ∉ C`; der vierte Punkt `(1,1)` des `F_2`-Parallelogramms liegt in `C`.

*Beweis.* Nachrechnen wie bei D3.
- Zeilen `y = c ∈ U` treffen genau `(0, c)` (`c ∈ B`) oder `(c+1, c)` (`c + 1 ∈ B` ⇔ `c ∈ A`). `y = 1` trifft nur `(1,1)`.
- Spalten `x = c ∈ U` treffen genau `(c, 0)` (`c ∈ A`) oder `(c, c+1)` (`c ∈ B`). `x = 1` trifft nur `(1,1)`.
- Diagonalen `x + y = d ∈ U` treffen genau `(d, 0)` (`d ∈ A`) oder `(0, d)` (`d ∈ B`). `x + y = 0` trifft nur `(1,1)`.
- Die drei schweren Geraden tragen je `q/2 − 1` Punkte und schneiden sich außerhalb von `C`.
- Nach Lemma Q (b) ist `u_F = |C ∩ ψ(F)|`. Ein Punkt über einer schweren Geraden der Richtung `d` hat genau die zwei Typen der Matching-Klasse von `d` schwer, also gilt das Matching. Lemma D1 gibt den Wert. □

**Prüfung.** [`konstr.py`](../../scripts/fernziel/dreieck/konstr.py) baut `C`, zählt im Quotienten (Kopien `z − δP`), hebt nach `L` und zählt dort mit dem unabhängigen Zähler [`kugel/zaehle.py`](../../scripts/fernziel/kugel/zaehle.py).
- D3: `q = 5, 7, 9, 11, 13` gibt `N/e = 3w` exakt.
- D4: `q = 8, 16, 32` gibt `18, 42, 90 = 3q − 6`.
- In allen Fällen ist `N_3 = N_4 = 0`, `Π/e = N/e` und `u ∈ {1, w}` je Typ.
- Rohausgabe `roh/lauf1/konstr.txt` und `roh/konstr.txt.q32`.

**Einordnung.** D4 liegt mit `3q − 6` unter Satz M (`4q − 4`) und unter der Paarschranke `6q`. Es ist trotzdem ein Dreiecks-Design im Sinn von §6.3 mit `C(r,2) = 6` schweren Typen. Für `r = 4` gilt aber `C(4,2)/2 = 3 < 4 = r`, so dass es Satz M nicht schlagen kann (Kugel §6.3).

**Ein Design, das kein Quotient ist.** CP-SAT findet bei `q = 8`, `r = 4`, `w = 3` in der vollen Hülle ein exaktes Design mit `e = 16` (Einzelaufruf `exakt.py 8 4 3 60 1`, Ausgabe `roh/exakt_q8_r4_w3.txt`).
- Es hat 8 schwere Flächen je Typ, 72 schwere Punkte mit perfektem Matching und 8 Punkte ohne schwere Fläche.
- Seine Translationsgruppe hat nur die Ordnung 2, also ist es kein gehobener Quotient (ein gehobenes Ebenenmodell wäre unter `ker ψ` mit `q` Elementen invariant).
- Unabhängig gezählt: `N_2 = 288`, `N_3 = 0`, `N/e = 18` (`roh/zaehle_q8_r4_w3_einzel.txt`).
- Die Lösung aus `lauf1.sh` (4 Threads) hat dasselbe Profil und ebenfalls Stabilisator der Ordnung 2 (`roh/profil_q8_r4_w3.txt`, `roh/lauf1/zaehle_q8_r4_w3.txt`).

## 3. Wo es bricht: die Partnerbedingung im 4-Flach

**Rechnungen.** [`exakt.py`](../../scripts/fernziel/dreieck/exakt.py) entscheidet mit CP-SAT, ob es in der vollen linearen Hülle ein exaktes Design gibt.
- Modell: Variablen `x_p` (Punkt in `S`) und `h_F` (Fläche schwer), Bedingungen `Σ_{p∈F} x_p = 1 + (w−1)h_F` und `¬(x_p ∧ h_F ∧ h_{F′})` für Flächen sich schneidender Typen durch `p`.
- Symmetriebruch: `0 ∈ S`, `F_{01}(0)` schwer. Das ist erlaubt, weil `L` unter Translation und Koordinatenvertauschung homogen ist.
- `INFEASIBLE` ist ein Beweis des Lösers (kein DRAT-Zertifikat; deshalb Messung).

| `r` | `q` | `w` | Ergebnis |
|---|---|---|---|
| 3 | 7, 9, 11 | `(q−1)/2` | existiert (vgl. D3) |
| 3 | 8 | 4 | unmöglich (D2: `w ≤ 3,5`) |
| 4 | 5 | 2 | unmöglich |
| 4 | 7 | 2, 3 | unmöglich |
| 4 | 8 | 2, 3 | existiert |
| 4 | 9 | 2 | existiert |
| 4 | 9 | 3, 4 | unmöglich |
| 4 | 11 | 4, 5 | unmöglich |
| 4 | 11 | 2, 3 | offen (600 s `UNKNOWN`) |
| 4 | 16 | 7 | existiert (D4) |
| 5 | 7 | 2, 3 | unmöglich |
| 5 | 8 | 2, 3 | unmöglich |
| 5 | 9 | 2 | offen (900 s `UNKNOWN`) |

Mit Lemma D3 folgt: Bei `q ∈ {5, 7, 8}` gibt es für kein `r ≥ 5` ein exaktes Design, bei `q = 9` keines mit `w ∈ {3, 4}`, bei `q = 11` keines mit `w ∈ {4, 5}` (für `r ≥ 4`). Bei `q = 8` und `r = 6` wäre `N/e = 15·3 = 45` gegen `rq − r²/4 = 39` und `rq = 48`.

**Quotienten mit `r = 6`** ([`qexakt.py`](../../scripts/fernziel/dreieck/qexakt.py), dieselbe Bedingung im Quotienten `F_q^c`):
- `c = 3`, `q = 7`, `P` zufällig (keine drei kollinear, Seeds 1–3), `w = 3`: unmöglich.
- `c = 3`, `q = 8`, `P = F_2³` ohne zwei Punkte (jede Richtung ein Matching), `w = 2, 3`: unmöglich.
- `q = 16`, `c = 3`, `r = 5, 6`: nach 40 s `UNKNOWN`, nicht entschieden.

**Vermutung A (Partnerbedingung).** Sei `r = 4` und `w ≥ 3`. In jedem exakten Design liegt jeder Punkt einer schweren Fläche vom Typ `ij` auch auf einer schweren Fläche des Komplementtyps `lm` (`{i,j,l,m} = [4]`).
- Geprüft mit [`partner.py`](../../scripts/fernziel/dreieck/partner.py): Bei `q = 8`, `w = 3` ist ein Design mit schwerem `F_{01}(0)` und nicht schwerem `F_{23}(0)` unmöglich (CP-SAT).
- Für `w = 2` ist die Vermutung falsch: Bei `q = 8` und `q = 9` gibt es solche Designs.
- Für `q = 5, 7, 9` (`w ≥ 3`) gilt sie leer, weil es keine Designs gibt.
- In D4 gilt sie nach Bauart, weil jede Richtung ein perfektes Matching trägt.
- Bei ungeradem `q` wurde für `r = 4` und `w ≥ 3` kein exaktes Design gefunden: `q = 7, 9` unmöglich, `q = 11` mit `w = 4, 5` unmöglich, mit `w = 3` offen. In D3 (`r = 3`) ist die Struktur ein Stern mit leerem Zentrum statt eines Dreiecks.

**Satz P (bedingt, C).** Aus Vermutung A folgt:
- (a) Für `r ≥ 5` und `w ≥ 3` gibt es kein exaktes Design.
- (b) Jedes exakte Design mit `r = 4` hat `e ≥ w(w−1)`.

*Beweis.*
- (a) Sei `F` vom Typ `ij` schwer, `x ∈ F ∩ S`, und seien `l, m, p` drei weitere Koordinaten. Die 4-Flachs mit den Koordinaten `{i,j,l,m}` und `{i,j,l,p}` durch `F` sind nach D3 (b) exakte Designs mit `r = 4`. Nach A sind `lm` und `lp` an `x` schwer, und beide enthalten `l`. Widerspruch.
- (b) Im Ebenenstück `Q = {y : y_i + y_j = c₁, y_l + y_m = c₂}` (Gitter aus `ij`-Zeilen und `lm`-Spalten) haben Zeilen und Spalten denselben Überschuss `|S ∩ Q| − q`, also gleich viele schwere Zeilen `a` wie schwere Spalten.
  - Nach A liegen die `w` Punkte einer schweren Zeile auf `w` verschiedenen schweren Spalten. Also ist `a ≥ w`.
  - Damit hat der Typ `ij` mindestens `w` schwere Flächen, und `e ≥ w(w−1)`. □

**Warum `r = 5` bricht (Zählung, C).** Ein schwerer Punkt `x` mit Matching `M_x` und schwerer Fläche vom Typ `ij ∈ M_x` liegt in `C(r−2, 2)` 4-Flachs `{i,j,l,m}` durch diese Fläche. Nur in den `|M_x| − 1 ≤ (r−2)/2` Flachs mit `lm ∈ M_x` kann der Partner schwer sein. Für `r = 6` hat also jeder schwere Punkt in mindestens 4 von 6 dieser 4-Flachs keinen Partner; für wachsendes `r` geht der Anteil der Flachs mit Partner wie `1/(r−3)` gegen 0.

## 4. Robuste Form: Direktsuche `r = 6` und ein gescheiterter Kostentest

**Direkte Suche** ([`maxn.py`](../../scripts/fernziel/dreieck/maxn.py)). CP-SAT maximiert im Quotienten `N_{≥2} − λ·m` über Überdeckungen `C` mit `1 ≤ m ≤ m_max`, mit `λ = rq`. Ein positiver Wert wäre eine Überdeckung mit `N/e > rq`.

| Instanz | `λ` | `m_max` | Zeit | bester Wert | Schranke | beste Menge |
|---|---|---|---|---|---|---|
| `q = 7`, `c = 3`, `r = 6`, `P` zufällig (Seed 1) | 42 | 49 | 900 s | −48 | 2016 | `m = 4`, `N/m = 30,0` |
| `q = 8`, `c = 3`, `r = 6`, `P = F_2³∖{011, 111}` | 48 | 64 | 900 s | −536 | 3536 | `m = 35`, `N/m = 32,69` |

Kein Wert über `rq`. Die oberen Schranken des Lösers liegen auf Höhe der Paarschranke und sagen nichts. Belegart: heuristische Suche erfolglos. Ursache: Das LP-Relaxat ist schwach, und für die Optimalität reicht die Laufzeit bei 512 bzw. 343 Punkten und rund 3 600 bzw. 2 100 Kopien nicht.

**Kostentest verworfen.** [`kosten.py`](../../scripts/fernziel/dreieck/kosten.py) sollte messen, wie viel leichten Überschuss (`u_F = 2`) ein fehlender Partner bei `r = 4` mindestens kostet. Getestet wurde mit `q = 8`, `w = 3`, 50 s.
- In Variante B (ohne Partnerverbot) fand der Löser nur `Λ = 100`, obwohl ein exaktes Design mit `Λ = 0` existiert. Variante A (Partner verboten) ergab `Λ = 94`.
- Die untere Schranke war in beiden Fällen 0.
- Die Messung ist damit wertlos und geht nicht in Aussagen ein.

**Was bleibt.** Ob es nichtexakte Dreiecks-Designs mit `N/e ≫ rq` gibt, ist nicht entschieden. Exakt sind sie ab `r = 5` ausgeschlossen (Messung; unter Vermutung A bewiesen). Ein robustes Gegenstück müsste in den 4-Flachs ohne Partner leichten Überschuss tragen. Wie viel, ist die offene Größe.

## 5. Bessere Formulierung der Bruchstelle

1. **Von 3-Flachs zu 4-Flachs.**
   - Die 3-Flach-Bedingung (D2) ist mit Dreiecks-Designs verträglich und scharf (D3, D4). Ein lokaler Ausschluss über 3-Flachs ist daher unmöglich.
   - Die erste lokale Bedingung, die Designs mit `≫ r` schweren Typen trifft, ist die Partnerbedingung im 4-Flach. Für `r = 5` schließt sie exakte Designs schon aus (Messung).
   - Das ersetzt die Formulierung „`θ < 1/2` aus 3-Flachs“ in Kugel §6.3.
2. **Vermutung P (quantitative Partnerbedingung, Skizze).** Es gibt `c > 0` mit folgender Eigenschaft für jede Überdeckung eines 4-Flachs mit einer Fläche `F` vom Typ `ij` und `u_F ≥ εq`: Ist an `δ` Punkten von `F ∩ S` die Komplementfläche nicht schwer, so trägt das 4-Flach mindestens `c·εq·δ` leichten Überschuss, der diesen Punkten zugeordnet ist (mit beschränkter Vielfachheit der Zuordnung).
   - Nach der Zählung in §3 hat jeder schwere Punkt in fast allen seiner 4-Flachs keinen Partner.
   - Damit wäre der leichte Überschuss `Λ` um einen Faktor `Ω(εq)` größer als der schwere Überschuss `H` auf Flächen mit `u_F ≥ εq`.
   - Leicht heiße hier `u_F ≤ 2`, und Flächen mit `2 < u_F < εq` sollen keinen nennenswerten Anteil tragen. Dann gilt `C(r,2)·e = H + Λ` und `N_{≥2} ≤ Σ_F u_F(u_F−1) ≤ qH + 2Λ`, also `N/e ≤ C(r,2)(2 + O(1/ε))`. Das ist `≪ rq` für `r ≪ εq`.
   - Nicht ausgeschrieben. Offen ist vor allem die Vielfachheit der Zuordnung über verschiedene `F`.
3. **`r = r(q) → ∞`.** Für wachsendes `r` braucht ein Dreiecks-Design `e ≈ b/(r−1)` und an fast jedem Punkt von `S` ein fast perfektes schweres Matching (Kugel §6.1).
   - Nach §3 fehlt der Partner dann in einem Anteil `1 − O(1/r)` der 4-Flachs durch jede schwere Fläche.
   - Die Form mit wachsendem `r` ist also gerade die Form, in der die Partnerbedingung am stärksten greift. Ein Beweis von Vermutung P würde Kugel-Stabilität für Dreiecks-Strukturen erledigen. Sterne erledigt schon die Skizze in Kugel §6.2.
4. **Die gemittelte Form (Kugel §7) wird durch §6 ersetzt.** Das Kriterium hängt nur von den Flächen von `T` ab und nicht von `r`.

## 6. Folgen für die Konzentrationsfrage

Bezeichnungen wie in Nr. 173 und Folgerung K (Nr. 167):
- `T ⊆ L ⊆ [q]^n` mit `n = q + 1` ist eine Überdeckung, `|T| = b + s`.
- `G` läuft über die `r`-Flachs, `e_G` ist ihr Überschuss.
- `f_ε` ist der Anteil von `Σ_G e_G` auf Schnitten mit `e_G ≥ εq`.
- Je Typ gilt `Σ_F (u_F − 1) = s`; über alle Flächen von `T` ist die Summe `C(n,2)·s`.

Neu ist der **Flächenanteil**

`φ_h(T) = Σ_{F : u_F > h} (u_F − 1) / (C(n,2)·s)`,

also der Anteil des Flächenüberschusses von `T` auf Flächen mit mehr als `h` Punkten.

**Satz K′ (C).** Für jede ganze Zahl `h ≥ 1` und jedes `3 ≤ r ≤ n` gilt:
- (a) `Σ_G N_{≥2}(G) ≤ C(r,2)·(h + q·φ_h)·Σ_G e_G`, also `s ≥ (q−1)b / (1 + (h + q·φ_h)·q(q−1)/2)`.
- (b) `φ_h ≤ f_{h/q}`.
- (c) Gibt es `h = h(q) = o(q)` mit `φ_h(T) → 0` (gleichmäßig über die betrachteten `T`), so ist `s(T) = ω(b/q²)`.
- Ein Gegenbeispiel zu Z-T im Fenster `s = O(b/q²)` muss also für ein festes `ε > 0` einen festen Anteil seines Flächenüberschusses auf Flächen mit `u_F > εq` legen. Die Schranke (a) hängt nicht von `r` ab.

*Beweis.*
- (a) Paarschranke im Schnitt: `N_{≥2}(G) ≤ Σ_{F⊆G} u_F(u_F − 1)`. Für `u_F ≤ h` ist `u_F(u_F−1) ≤ h(u_F − 1)`, sonst `≤ q(u_F − 1)`.
  - Jede Fläche von `T` vom Typ `ij` liegt in genau `C(n−2, r−2)` `r`-Flachs (eines je Koordinatenmenge `W ⊇ {i,j}`).
  - Also gilt `Σ_G N_{≥2}(G) ≤ C(n−2, r−2)·C(n,2)·s·(h + qφ_h)`.
  - Aus `e_G = C(r,2)^{−1}·Σ_{F⊆G}(u_F − 1)` folgt `Σ_G e_G = C(n,r)·s`. Wegen `C(n−2,r−2)·C(n,2) = C(n,r)·C(r,2)` folgt die erste Ungleichung.
  - Folgerung K mit `ν = C(r,2)(h + qφ_h)` gibt die zweite; `r(r−1)` kürzt sich.
- (b) Jeder Schnitt `G`, der eine Fläche mit `u_F > h` enthält, hat `e_G ≥ u_F − 1 ≥ h`. Also gilt `Σ_{G: e_G ≥ h} e_G ≥ C(r,2)^{−1}·Σ_G Σ_{F⊆G, u_F>h}(u_F−1) = φ_h·Σ_G e_G`.
- (c) Folgt aus (a): Der Nenner ist `o(q)·q²`.
- Diagonalwahl (nach Gegenlese, Nachtrag 42): Gelte für jedes feste `ε > 0` gleichmäßig über die betrachteten `T`, dass `φ_{εq}(T) → 0`. Wähle eine streng wachsende Folge `Q_j ≥ j²` mit `φ_{q/j}(T) ≤ 1/j` für `q ≥ Q_j`. Für `Q_j ≤ q < Q_{j+1}` setze `h(q) = ⌊q/j⌋`; wegen der Ganzzahligkeit von `u_F` ist `φ_{h(q)} = φ_{q/j}`. Also `h = o(q)` und `φ_h → 0` gleichmäßig, und (c) greift.
- Quantitative Umkehrung: Aus `s ≤ Cb/q²` (`C ≥ 1` fest) folgt mit (a) `φ_h ≥ 2/C − h/q − 2/(q²(q−1))`; mit `h = ⌊q/(2C)⌋` also `φ_{q/(2C)} ≥ 1/C` für große `q`. Ein Gegenbeispiel braucht einen festen schweren Anteil. (`s = 0` ist durch Folgerung K mit `ν = 0` ausgeschlossen.) □

**Was das bedeutet.**
- Die Konzentrationsfrage aus Nachtrag 40 ist damit eine Frage über die 2-Flächen von `T` allein: Kann `T` mit `s ~ Cb/q²` einen festen Anteil seines Überschusses auf Flächen mit `u_F > εq` legen?
- Schnitte, deren Überschuss nur aus leichten Flächen besteht, schaden nicht, wie groß ihr `e_G` auch ist: Sie tragen `ν ≤ C(r,2)·h`.
- (b) zeigt, dass diese Form schwächer zu erfüllen ist als `f_ε → 0`, also ein besseres hinreichendes Kriterium.
- Mit `h = 1` gibt (a) die triviale Schranke `(2 − o(1))b/q²`.

**Taugen Satz-M-artige Mengen als schwere Schnitte? (Beobachtung)**
- Ein Satz-M-Schnitt (`r` gerade, `4 ≤ r ≤ 2q`) hat `e_G = q^{r−3}(q−1)` und trägt seinen Überschuss in `r` Typen auf vollen Flächen (`u = q`), in den übrigen Typen auf Flächen mit `u = 2`. Im Fenster ist der mittlere Schnitt `e_G = O(q^{r−4})`. Ein Satz-M-Schnitt bindet also das `q²`-fache des Mittels.
- Seine vollen Flächen sind Flächen von `T`. Jede macht alle `C(n−2, r−2)` Schnitte durch sie schwer (`e ≥ q − 1`, Satz K′ (b)). Schwere Schnitte treten daher in Bündeln um schwere Flächen auf, nie einzeln.
- Satz M auf oberster Stufe (`n = q + 1` Koordinaten) hätte `φ ≈ 2/(n−1) → 0` (nur `n` von `C(n,2)` Typen schwer) und `s ≈ q·b`. Das ist kein Kandidat für das Fenster.

**Taugen Dreiecks-Designs? (C + Messung)**
- Exakte Designs sind die billigste Art, Flächenüberschuss schwer zu halten. Nach D2 trägt in jedem 3-Flach durch eine schwere Fläche der erzwungene Überschuss der beiden anderen Typen wieder auf schweren Flächen (Dreieck oder Stern), und `φ` bleibt 1.
- Das geht für 3 und 4 Koordinaten (D3, D4), aber nach §3 nicht mehr für 5 (Messung; bewiesen unter Vermutung A).
- `T` hat `n = q + 1 ≥ 5` Koordinaten. Jede schwere Fläche von `T` hat also in den meisten 4-Flachs durch sie keinen Partner, und dort muss leichter Überschuss liegen.
- Unter Vermutung P wäre dieser leichte Überschuss um den Faktor `Ω(εq)` größer als der schwere. Dann wäre `φ_{εq} = O(1/(εq)) → 0` und nach Satz K′ Z-T (Skizze).

**Was ein schwerer Schnitt in benachbarten Schnitten erzwingt.**
- (C) Jeder Schnitt durch eine Fläche mit `u_F = u` hat Überschuss `≥ u − 1`, in jedem seiner `C(r,2)` Typen.
- (C) In jedem der `n − 2 = q − 1` 3-Flachs `G_l(F)` durch die Fläche tragen die Typen `il` und `jl` je mindestens `u − 1` Überschuss. Diese 3-Flachs schneiden sich paarweise nur in `F`, also liegen dort `T`-Punkte außerhalb von `F` in mindestens `q − 1` disjunkten Stücken.
- (Messung, bedingt C) In 4-Flachs braucht ein exakter Fortgang den Partner. Nach Satz P (b) haben exakte schwere 4-Schnitte `e_G ≥ w(w−1) ≈ θ²q²`.

**Vorschlag für den Konzentrationsauftrag.** Die Frage gilt `φ_{εq}(T)`, nicht `f_ε`. Konkret: Zeige für `r = 4`-Schnitte eine Form von Vermutung P. Ein fehlender Partner an einem Punkt einer Fläche mit `u_F ≥ εq` erzwingt `Ω(εq)` leichten Überschuss mit beschränkter Vielfachheit. Daraus folgt `φ_{εq} → 0` und mit Satz K′ Z-T bei festem `r`.

## 7. Rechnungen

**Pflichtfelder (`DREIECK-LAUF1`).**
- Datum/Phase: 15.12.2026, R3/R4 `t = q`, Schubfach-Linie (TQ-SCHUBFACH).
- Lauf-ID: `DREIECK-LAUF1` (`lauf1.sh`, Protokoll `roh/lauf1/protokoll.txt`) sowie Einzelaufrufe davor (gleiche Skripte; Ausgaben `roh/*.txt`).
- Zielzelle: keine CA-Zelle. Strukturfrage zu Überdeckungen der linearen Hülle `L ⊂ F_q^r`, `r = 3…6`, `q = 5…32`.
- Modus/Algorithmus: CP-SAT (OR-Tools 9.15.6755) für Existenz (`exakt.py`, `qexakt.py`, `partner.py`) und Optimierung (`maxn.py`, `kosten.py`, `mine.py`). Explizite Konstruktion mit unabhängiger Nachzählung (`konstr.py` + `kugel/zaehle.py`).
- Parameter und Seed: Zeitgrenzen je Aufruf 40–900 s, 1–4 Threads, Löser-Seed 1 (`maxn` 0/1, `qexakt` 0–3).
- Hardware: Cloud-Container, 4 Kerne (nicht näher bekannt).
- Zeit: Einzelaufrufe vor 10:04 UTC (Startzeiten nicht protokolliert, Dauer je Aufruf in der Ausgabe); `maxn.py` 2 × 900 s (09:48–10:04 UTC); `lauf1.sh` 10:16:38–10:19:54 UTC (3 min 16 s Wand).
- Durchsatz (`moves/sec`): entfällt (CP-SAT, keine lokale Suche).
- Bestwert: siehe Tabellen §3, §4. Kein `N/e > rq`.
- Belegart: C (Lemmas D1–D3, Sätze D3, D4, P, K′); Messung (CP-SAT-Existenz/Nichtexistenz, Partnertest); heuristische Suche erfolglos (`maxn.py`; Ursache: schwache Relaxation, zu kurze Laufzeit); Kostentest verworfen (§4).

**Zusätzlich gelaufen, nicht in Aussagen verwendet.**
- `mine.py 8 4 3`: kleinstes `e` eines exakten Designs, 100 s, bestes 16, Schranke 2.
- `exakt.py 11 4 2|3`, `partner.py 11 3`: je 300–600 s `UNKNOWN`.
- `exakt.py 9 5 2`: 900 s `UNKNOWN` (`roh/exakt_q9_r5_w2.txt`).

**Abweichungen.**
- OR-Tools ist eine externe Python-Abhängigkeit (`pip install ortools`). Die Skripte der Kugel-Lieferung waren rein Standardbibliothek. `huelle.py`, `quot.py` und `konstr.py` bleiben ohne OR-Tools lauffähig; die Prüfung der Konstruktionen braucht kein OR-Tools.
- CP-SAT-`INFEASIBLE` ist ohne Zertifikat und daher Messung, nicht B.
- Erster Start von `lauf1.sh` (10:04 UTC, 2 Threads) abgebrochen: `exakt.py 9 4 2` lief 600 s ohne Ergebnis (mit 4 Threads 4,6 s). Neustart mit 4 Threads; Ausgaben des ersten Starts gelöscht.
- Die Einträge in §3 stammen aus `lauf1.sh` (Neustart); die Einzelaufrufe davor gaben dieselben Status. Ausnahmen sind die Einträge „offen“ (`q = 11`, `r = 4`, `w = 2, 3`; `q = 9`, `r = 5`, `w = 2`; `q = 16`, `c = 3`). Sie stammen nur aus Einzelaufrufen; deren Ausgaben stehen in `roh/` bzw. `roh/einzelaufrufe.txt` (aus der Sitzungsausgabe übertragen).

## 8. Reproduktion

```bash
pip install ortools
cd scripts/fernziel/dreieck
./lauf1.sh
python3 konstr.py dreieck 32
python3 maxn.py 7 3 6 zufall 42 49 900 2 1
python3 maxn.py 8 3 6 f2ohne6,7 48 64 900 2 0
```

Deterministisch (ohne CP-SAT) sind `konstr.py stern q` und `konstr.py dreieck q`: `python3 konstr.py dreieck 32 | sha256sum` gibt `e21ca73d2a562bbd9fbd500d2728e77dd02791e1df4f051ba1af0c40669d800a`, `python3 konstr.py stern 13 | sha256sum` gibt `a4d6ff86def3c04db4c949722bd3574c81db8bc3b067315848f23af45ad74110`. SHA-256 aller Rohausgaben: `roh/SHA256SUMS` (`cd scripts/fernziel/dreieck && sha256sum -c roh/SHA256SUMS`).
