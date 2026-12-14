# Kriterium B mit allen Kernen gemeinsam: Ziel nicht erreicht, fünf Teilergebnisse mit Bruchstelle

**Ungeprüft · Belegart C · Claude Code · 14.12.2026.** Auftrag: [`AUFTRAG_FABLE_CC_KRITERIUM_B.md`](../auftraege/AUFTRAG_FABLE_CC_KRITERIUM_B.md). Basis `main` bei `b9ddf29`. Handbeweise, dazu eine exakte Kontrollrechnung an zwei echten Arrays (§7). Nicht gegengelesen.

**Lemma Z ist nicht bewiesen, Kriterium B ist nicht bewiesen, und ich habe kein Gegenmodell zu Kriterium B.** Unten steht, was ich beweisen kann und wo die Linie bricht.

## Ergebnistabelle

| Aussage | Ergebnis | Belegart (Vorschlag) | Stelle |
|---|---|---|---|
| Lemma Z, Kriterium B | nicht erreicht, kein Gegenmodell | offen | §6 |
| Satz 1: Jede zulässige beobachtete Familie enthält eine kurze Schicht mit `s ≤ 3Cb/q²` und mindestens `(q/2 − 36C)b` Löchern. Also KV-H ⇒ Kriterium A, B und (4) aus #379 (leer erfüllt), und jedes Gegenmodell zu B enthält ein Gegenbeispiel zu KV-H | bewiesen | C | §1 |
| Satz 2 (Leiter): Für jede Farbmenge `G` gilt `g(q−1)b − q(q+1)d ≤ Γ_G ≤ q·C(q+1,2)·s_G`. Die gemeinsame Zählbilanz über `g` Schichten ist die Summe der schichtweisen Bilanzen | bewiesen, an `q = 4, 5` nachgerechnet | C | §2 |
| Satz 3: `max_o τ_o(R) ≤ Λ(R) ≤ max_o (m_o(c) + m_o(c′)) ≤ s_c + s_{c′}` | bewiesen (obere Seite ist #383 mit Flächenzahl statt Überschuss) | C | §3 |
| Satz 4 (Kern und Naben): Lemma N erzwingt je Farbe Kollisionsmasse `≥ (q−1)b − (2q+1)d − (q+1)s_c`. Kriterium B sieht davon nur den Kernanteil. Über Dreiecke erzwingt selbst der volle Kernanteil höchstens `Λ(R) ≥ (s_c + s_{c′})/(q−1)` | bewiesen, nachgerechnet | C | §4 |
| Satz 5 (alle Kerne als ein Code): Der Kern ohne `μ` Punkte ist ein Code der Länge `q+2` mit Mindestabstand 3, also `μ + (2q+1)d ≥ q^q − A_q(q+2, 3)` | bewiesen, nachgerechnet | C | §5 |
| Lemma 5a: `A_q(q+2, 3) ≤ q^{q+1}/(q+1)` | bewiesen; nicht mit der Literatur abgeglichen | C | §5 |
| Nabenlage: An `CA(328;4,6,4)` (alle 6 Spalten) und `CA(4250;5,7,5)` (6 von 7 Spalten, davon 2 mit leerem Kern) ist jeder Zweifarbkern exakt bipartit (`Λ(R) = 0`), die gesamte Kollisionsmasse liegt außerhalb der Kerne | Rechnung, kleine `q`, kein Fenster | C (Messung) | §7 |
| Vermutung K: `q^q − A_q(q+2, 3) = ω(q^{q−1})` | offen; schlösse die reine Nabenlage aus, nicht Lemma Z | offen | §5, §6 |

**Kernbefund.** Alle Kerne gemeinsam liefern zwei Dinge. Als Zählbilanz liefern sie nichts über die schichtweise Bilanz hinaus (Satz 2). Als ein Objekt sind sie ein Abstand-3-Code der Länge `q+2` (Satz 5). Kriterium B misst nur die Kerne. Der schwere Flächenüberschuss, den Lemma N erzwingt, kann vollständig in den Nichtkernpunkten liegen (Satz 4), und dann ist `Λ(R) = 0`.

## 0. Bezeichnungen

Wie in [#379](../R3_TQ_LOCHSCHNITT_CODEX.md) und [#383](../R3_TQ_LOCHSCHNITT_KREISE_CODEX.md): `k = q+1`, `W = [q]^k`, `B = q^q`, `b = B/q`, `k′ = C(q+1, 2)` Orientierungen, `b` Flächen je Orientierung.

- `S ⊂ [q]^{q+2}` ist ein Covering Array der Stärke `q` als Menge, `|S| = B + d`. Nach Fixieren einer Spalte: Schichten `T_a ⊂ W`, `|T_a| = b + s_a`, `Σ s_a = d`, Vereinigung `A`, `δ = |A| − B ≤ d`. Jede Achsengerade trifft `A`.
- `P ⊂ A` ist der Kern: einfarbige Punkte, die auf jeder ihrer `k` Geraden allein in `A` liegen. `|P| ≥ B − (2q+1)d` (#379, (2)).
- `X_c = P ∩ T_c` (Kern der Farbe `c`), `N_c = T_c ∖ P` (Naben), `r_c = |N_c|`.
- Für `T ⊂ W` und `y ∈ W`: `n_T(y)` ist die Zahl der Geraden durch `y`, die `T` treffen. Die **Kollisionsmasse** ist `Γ(T) = Σ_{y∉T} C(n_T(y), 2)`.

**Lemma 0.** `Γ(T) = Σ_F (ρ_F γ_F − u_F)` über alle Flächen, mit `u_F = |T∩F|` und `ρ_F, γ_F` der Zahl der von `T∩F` besetzten Zeilen und Spalten von `F`. Für kurzes `T` ist `Γ(T) ≤ q k′ s(T)`. Hat `T` keine zwei Punkte auf einer Geraden, so ist `Γ(T) = Σ_F u_F(u_F − 1)`.

*Beweis.* Ein Paar von Geraden `j ≠ j′` durch `y ∉ T`, die beide `T` treffen, ist dasselbe wie: In der Fläche `F_{jj′}(y)` sind Zeile und Spalte von `y` besetzt. Es gibt `ρ_F γ_F` solche Zellen, darunter alle `u_F` Punkte von `T`. Weiter ist `ρ_F γ_F − u_F ≤ min(u_F, q)² − u_F ≤ q(u_F − 1)` für `u_F ≥ 1`, und `Σ_F (u_F − 1) = s` je Orientierung. □

## 1. Satz 1: Kriterium B liegt zwischen KV-H und Lemma Z

**Satz 1.** Sei `q ≥ 3`, `h = ⌊q/2⌋`, `m = q − h`, und `(T_a)_{a∈I}` eine Familie von `h` kurzen Arrays mit den lockeren Voraussetzungen aus #383 §1. Dann gibt es `a ∈ I` mit

`s_a ≤ 3Cb/q²` und `|H(T_a)| ≥ (q/2 − 36C)·b`.

*Beweis.* Ein `a` hat `s_a ≤ CB/(hq²) = Cb/(hq) ≤ 2Cb/(q(q−1)) ≤ 3Cb/q²`. Für jedes `a ∈ I` ist `U ⊆ H(T_a)`, und `|U| ≥ mb − 12CB/h ≥ (q/2)b − 24Cqb/(q−1) ≥ (q/2 − 36C)b`. □

**Folgerung.** KV-H in der Form „für jedes `C₀` hat jedes kurze `T` mit `s ≤ C₀b/q²` ab `q ≥ q₀(C₀)` weniger als `qb/3` Löcher“ liefert für `q ≥ max(q₀(3C), 216C + 1)`: Es gibt keine zulässige Familie. Kriterium A, Kriterium B und (4) aus #379 gelten dann mit `inf ∅ = +∞`. Weder `Y` noch die Klasse `𝓡` gehen ein.

**Lesart.**
- KV-H ⇒ Lemma Z ist bekannt (Nr. 32). Neu ist nur die Einordnung: KV-H ⇒ Kriterium B ⇒ Lemma Z.
- Ein Gegenmodell zu Kriterium B braucht zuerst eine zulässige Familie, also ein Gegenbeispiel zu KV-H auf Niveau `qb/3`. Das erklärt, warum ich keines bauen konnte: Es wäre ein Ergebnis für sich.
- Die Lochschnitt-Linie kann gegenüber KV-H nur über `𝓡` und `Λ` gewinnen. §3 und §4 zeigen, wie wenig dort erzwungen ist.

## 2. Satz 2: Die Leiter der gemeinsamen Zählbilanzen

Für eine Farbmenge `G` mit `g = |G|` sei `A_G = ⋃_{a∈G} T_a`, `s_G = Σ_{a∈G} s_a`, `Γ_G = Σ_{a∈G} Γ(T_a)`, und `o_G(y)` die Zahl der Geraden durch `y`, die `A_G` treffen.

**Satz 2.** Für jedes `G` gilt

`g(q−1)b − q(q+1)d ≤ Σ_{y∉A} (o_G(y) − g)_+ ≤ Σ_{y∉A_G} (o_G(y) − g)_+ ≤ Γ_G ≤ q k′ s_G`.

*Beweis, obere Seite.* Sei `y ∉ A_G`. Jede der `o_G(y)` Geraden trifft ein `T_a` mit `a ∈ G`, also `Σ_{a∈G} n_{T_a}(y) ≥ o_G(y)`. Mit `C(n, 2) ≥ (n−1)_+` folgt `Σ_{a∈G} C(n_{T_a}(y), 2) ≥ o_G(y) − g`. Summieren über `y` und Lemma 0.

*Beweis, untere Seite.* Fixiere eine Richtung. Die Geraden haben `Σ_ℓ (|A∩ℓ| − 1) = δ`. Mindestens `|A_G| − δ` Geraden treffen `A_G`, und auf ihnen liegen zusammen mindestens `(q−1)(|A_G| − δ) − δ` Punkte außerhalb `A`. Punktweise gilt `Σ_{a∈G} 1_{T_a} − 1_{A_G} ≤ Σ_a 1_{T_a} − 1_A`, also `|A_G| ≥ gb − d + δ`. Über die `q+1` Richtungen: `Σ_{y∉A} o_G(y) ≥ (q²−1)gb − q(q+1)d`. Mit `|W∖A| ≤ (q²−q)b` folgt die Behauptung. □

**Was die Leiter sagt.**
- `g = q`: Das ist die bekannte Bilanz erster Ordnung, `d ≥ (2 − o(1))B/q²`.
- `G = J` (verborgene Farben): An jedem `y ∉ A` mit `o_I(y) ≤ h` sehen `m + 1` Geraden nur `m` verborgene Farben. Die Zahl dieser Stellen ist durch die beobachteten Schichten bestimmt, etwa `(m/q)(q−1)B`. Sie belastet das verborgene Budget `q k′ s_J`. Das ist die Kopplung „Budgets und Überdeckung passen gleichzeitig“ aus dem Auftrag.
- `g = 2`: Kriterium B (ungerade Kreise).
- **Bruchstelle.** Der Beweis der oberen Seite summiert schichtweise. Auf jeder Sprosse ist das Hindernis eine Clique: `g + 1` Punkte von `g` Farben in einer Kugel. Diese Cliquen zählt Lemma N schon je Schicht. Der Schlupf bleibt `C/2`, wie in Nr. 120. Für kleine `g` ist Satz 2 sogar schwächer als Lemma N je Schicht, weil der Fehler `q(q+1)d` nicht mit `g` fällt.
- Andere Cliquen helfen nicht: Punkte mit paarweisem Abstand 2 liegen in einer Fläche, in einer Kugel, oder es sind höchstens vier. Hindernisse, die keine Cliquen sind, kenne ich nur für `g = 2` (ungerade Kreise). Für `g ≥ 3` habe ich kein erzwungenes gefunden.

## 3. Satz 3: Zwei Schranken für `Λ(R)`

Für unabhängiges `R ⊂ W` sei `τ_o(R)` die Zahl der Flächen der Orientierung `o` mit mindestens drei Punkten von `R`. Für eine Farbe `c` sei `m_o(c)` die Zahl der Flächen der Orientierung `o` mit mindestens zwei Punkten von `T_c`. Es ist `m_o(c) ≤ s_c`.

**Satz 3.** (a) `Λ(R) ≥ max_o τ_o(R)` für jedes unabhängige `R`. (b) Für `R = X_c ∪ X_{c′}` aus einem echten Array ist `Λ(R) ≤ max_o (m_o(c) + m_o(c′)) ≤ s_c + s_{c′}`.

*Beweis.* (a) Drei Punkte von `R` in einer Fläche bilden ein Dreieck, dessen Kanten alle diese Fläche als Kennzeichnung tragen. Gib in der besten Orientierung `o*` je einem Dreieck pro solcher Fläche Gewicht 1. Die Last ist 1 in `o*` und 0 sonst. (b) Wie in #383, Satz 2: Jeder ungerade Kreis trifft eine markierte Fläche, also `Σ_D w_D ≤ Σ_o (m_o(c) + m_o(c′))·max_{F∈o} l_F ≤ max_o (m_o(c) + m_o(c′))`. □

Bei schweren Flächen ist `m_o(c) ≈ s_c/(u−1)`, also weit unter `s_c`. Die letzte Zeile von (3) in #383 ist dann um den Faktor `u − 1` unscharf.

## 4. Satz 4: Kern und Naben

**Satz 4.** In einem echten Array gilt für jede Farbe `c`:

(a) `Γ(T_c) ≥ |P∖T_c| + q² s_c − q ε_c ≥ (q−1)b − (2q+1)d − (q+1)s_c`. Dabei ist `ε_c = Σ_{Richtungen} Σ_ℓ (|T_c∩ℓ| − 1)_+ ≤ (q+1)s_c`.

(b) `Γ(T_c) = Γ(X_c) + Γ^N_c`. Dabei zählt `Γ(X_c) = Σ_F u(u−1)` mit `u = |X_c∩F|` die Kollisionen zwischen Kernpunkten, und `Γ^N_c` die Kollisionen, an denen eine Nabe beteiligt ist.

(c) Für `R = X_c ∪ X_{c′}`:
`Λ(R) ≥ max_o τ_o(R) ≥ [Γ(X_c) + Γ(X_{c′}) − 2k′(s_c + s_{c′})] / (q(q−1)k′)`.

(d) Die rechte Seite von (c) ist höchstens `(s_c + s_{c′})/(q−1)`.

*Beweis.* (a) Je Richtung treffen `|T_c| − ε_j` Geraden `T_c`, also `Σ_{y∉T_c} n_{T_c}(y) = (q²−1)|T_c| − qε_c`. Punkte von `P∖T_c` haben `n_{T_c} = 0`. Also haben höchstens `q²b − |T_c| − |P∖T_c|` Punkte außerhalb `T_c` ein `n ≥ 1`. Mit `C(n, 2) ≥ (n−1)_+` folgt die erste Ungleichung. Für die zweite: `u_F − 1 ≥ Σ_{ℓ⊂F} (|T_c∩ℓ| − 1)_+` gibt `ε_j ≤ s_c`, und `|P∖T_c| ≥ B − (2q+1)d − b − s_c`.

(b) Für `y ∈ N_c` ist `n_{X_c}(y) = 0`, sonst läge ein Kernpunkt mit `y` auf einer Geraden. Also zählt `Γ(X_c)` genau die Tripel aus `y ∉ T_c` und zwei Geraden, die beide `X_c` treffen. `X_c` ist unabhängig, daher die Formel aus Lemma 0.

(c) Eine Fläche mit höchstens zwei Punkten von `R` trägt höchstens 2 zu `Γ(X_c) + Γ(X_{c′})` bei, und nur wenn sie markiert ist. Davon gibt es höchstens `k′(s_c + s_{c′})`. Eine Fläche mit mindestens drei Punkten enthält höchstens `q` Punkte von `R` und trägt höchstens `q(q−1)` bei.

(d) `Γ(X_c) ≤ Γ(T_c) ≤ q k′ s_c`. □

**Lesart.**
- Lemma N erzwingt je Farbe die Kollisionsmasse `≈ (q−1)b`. Bei `s_c ≈ Cb/q²` heißt das: mittlere Flächenvielfachheit `≳ 2q/C` (Nr. 122).
- Kriterium B sieht nur `Γ(X_c)`. Liegt die Masse in `Γ^N_c`, ist sie unsichtbar. Eine obere Schranke für `Γ^N_c` habe ich nicht. Die Schranke `r_c ≤ 24Cb/q` aus #383 schließt nicht aus, dass die Naben selbst schwere Flächen bilden und die ganze Masse tragen. Eine Konstruktion dafür habe ich auch nicht.
- Liegt die ganze Masse in den Kernen, erzwingen Dreiecke nach (c) nur `Λ(R) ≳ 4b/q³`. Die Decke dieses Wegs ist nach (d) `(s_c + s_{c′})/(q−1)`. Kriterium B verlangt `Λ(R) > 16Cb/q² ≥ s_c + s_{c′}`.
- **Es fehlt ein Faktor `q − 1`.** Er müsste aus langen ungeraden Kreisen über viele Orientierungen kommen. Für solche Kreise habe ich keinen Zwang gefunden.

## 5. Satz 5: Alle Kerne als ein Code

Sei `μ` die Zahl der Kernpunkte, die mit einem zweiten Kernpunkt derselben Farbe in einer Fläche liegen.

**Satz 5.** Die Zeilen `(c, x)` mit `x ∈ X_c`, ohne die `μ` genannten Punkte, bilden einen Code in `[q]^{q+2}` mit Mindestabstand 3. Also

`μ + (2q+1)d ≥ q^q − A_q(q+2, 3)`.

*Beweis.* Zwei solche Zeilen gleicher Farbe: Abstand 1 scheidet aus (Kernpunkte sind auf ihren Geraden allein), Abstand 2 hieße gemeinsame Fläche. Verschiedene Farben: gleicher Punkt scheidet aus (einfarbig), Abstand 1 in `W` ebenfalls. □

**Lemma 5a.** `A_q(q+2, 3) ≤ q^{q+1}/(q+1)`.

*Beweis.* Sei der Code nach einer Spalte in Schichten `X_a ⊂ W` zerlegt, `t_a = b − |X_a|`. Jedes `X_a` hat Mindestabstand 3 und genau `t_a` leere Flächen je Orientierung. Sei `Y_a = ⋃_{a′≠a} X_{a′}`, alles Löcher von `X_a`. Nach dem Lochgeraden-Lemma (Nr. 123a) liegt jede Gerade durch ein Loch in einer leeren Fläche, jedes `p ∈ Y_a` also in mindestens `(q+1)/2` leeren Flächen. Eine leere Fläche enthält höchstens einen Punkt jeder anderen Farbe, also höchstens `q − 1` Punkte von `Y_a`. Daher `|Y_a|(q+1)/2 ≤ (q−1)k′t_a`, das heißt `|Y_a| ≤ q(q−1)t_a`. Summieren über `a`: `(q−1)|Code| ≤ q(q−1)(B − |Code|)`. □

Das liegt knapp unter der Kugelpackungsschranke `q^{q+2}/(q²+q−1)`. Zahlen: `q = 3`: 20, `q = 4`: 204. Aus dem Gedächtnis, **nicht nachgeprüft**: `A_3(5,3) = 18`, `A_4(6,3) = 164`. Das wären `q^q − A = 1,00·b` und `1,44·b`.

**Lesart.**
- Im Fenster `d = Cb/q` ist `(2q+1)d ≈ 2Cb`. Satz 5 mit Lemma 5a greift nur für `C < 1/2` und ist dort leer.
- **Reine Nabenlage** heiße: `Γ(X_c) = 0` für alle `c`. Dann ist `μ = 0`, jeder Zweifarbkern ist exakt bipartit, `Λ(R) = 0`, und die dritte Zeile von (3) in #383 gilt mit null. Kriterium B müsste diese Lage allein aus den beobachteten Schichten ausschließen.
- Die reine Nabenlage verlangt einen Abstand-3-Code der Länge `q+2` mit `q^q − O(q^{q−1})` Wörtern. **Vermutung K** (`q^q − A_q(q+2,3) = ω(q^{q−1})`) schlösse sie aus und gäbe allgemein `μ = ω(b)`.
- Vermutung K ist weder notwendig noch hinreichend für Lemma Z. Sie ist die Aussage, ohne die jedes Kriterium, das nur die Kerne ansieht, ins Leere greifen kann.

## 6. Bruchstelle und nächste Schritte

**Wo es bricht.**
1. Zulässigkeit der beobachteten Familie ist schon die KV-H-Frage (Satz 1).
2. Gemeinsame Zählbilanzen über mehrere Kerne sind Summen schichtweiser Bilanzen (Satz 2). Der Schlupf `C/2` bleibt.
3. `Λ(R)` sieht nur Kollisionen zwischen Kernpunkten. Erzwungen ist höchstens ein Anteil `1/(q−1)` der Schwelle, und auch der nur, wenn die Masse nicht in den Naben liegt (Satz 4).
4. Die gemeinsame Struktur aller Kerne ist ein Abstand-3-Code der Länge `q+2`. Ob so ein Code `q^q − O(q^{q−1})` Wörter haben kann, weiß ich nicht (Satz 5).

**Einschätzung.** Die Lochschnitt-Linie über `Λ(R)` trägt in der jetzigen Form nicht. Der Grund ist kein Gegenmodell, sondern eine Lücke im Hebel: Was Lemma N erzwingt, kommt bei `Λ` höchstens mit Faktor `1/(q−1)` an oder gar nicht.

**Nächste Schritte, nach erwartetem Ertrag.**
1. **Vermutung K prüfen.** Literatur zu `A_q(q+2, 3)` (Länge eins über dem perfekten Code) und Delsarte-LP für kleine `q`. Das ist eine reine Codefrage und klein.
2. **Naben beschreiben.** Naben liegen auf doppelt getroffenen Geraden. In der Nabenlage bilden sie selbst schwere Flächen (`Γ^N_c ≈ (q−1)b` bei `r_c ≤ 24Cb/q`). Eine Schranke für `Γ^N_c` aus der Geradenstruktur wäre der fehlende Teil zu Satz 4.
3. **Kriterium B umstellen.** Statt `Λ(R) > 16Cb/q²` die Decke `max_o (m_o(c) + m_o(c′))` aus Satz 3 verwenden und die Naben in die Klasse `𝓡` aufnehmen.

## 7. Kontrollrechnung

Code: [`scripts/fernziel/kriterium_b/kriterium_b_check.py`](../../../scripts/fernziel/kriterium_b/kriterium_b_check.py), Python 3, nur Standardbibliothek, ganzzahlig, kein Zufall. Unveränderte Rohausgabe: [`out/q4_CA_328.txt`](../../../scripts/fernziel/kriterium_b/out/q4_CA_328.txt), [`out/q5_CA_4250.txt`](../../../scripts/fernziel/kriterium_b/out/q5_CA_4250.txt).

| Feld | Wert |
|---|---|
| Datum / Phase | 14.12.2026, Fernziel R3/R4 |
| Lauf-ID | `KRITERIUM-B` |
| Zielzelle | `CA(N; q, q+2, q)`; Eingaben `CA(328; 4, 6, 4)` und `CA(4250; 5, 7, 5)` (nur gelesen) |
| Modus | exakte Prüfung der Sätze 2 bis 5 per `assert`, für jede der `q+2` fixierten Spalten; Satz 2 für `G = {0,…,g−1}`, Satz 3 für alle Farbpaare |
| Parameter, Seed | keine, deterministisch |
| Hardware | Cloud-Container, 1 Thread |
| Laufzeit | 0,2 s (`q = 4`), 2,5 s (`q = 5`) |
| Durchsatz, Bestwert | entfällt (keine Suche) |
| Belegart | Kontrollrechnung zu Handbeweisen, C |

```bash
cd scripts/fernziel/kriterium_b
python3 kriterium_b_check.py ../nachopt464/out/CA_328_4_6_4_start_c0.txt 4 > out/q4_CA_328.txt
python3 kriterium_b_check.py ../../../results/phase7/CA_4250_5_7_5.txt 5 > out/q5_CA_4250.txt
```

SHA-256:

```text
736a6613eeee1172e219204adf9b4f63328de2879703d1461cf4da7ad5a9a094  kriterium_b_check.py
a757a6b06c5a8d73ad3a1b5133f03c7d6a21370d8a46504b8dfc00528ce41d32  out/q4_CA_328.txt
0ce20ae0695ffd41734a552d248481cc925d89bb7ebc1c25c6c7b6b540814380  out/q5_CA_4250.txt
2a16c13d2d32b08af0ed0071c335db1607d84f08557d1a3378e52df33d25d079  CA_328_4_6_4_start_c0.txt
0fb696c821d25467be4d6625b37f81d0cb7956afb47350ed9f035ca9104505ec  CA_4250_5_7_5.txt
```

**Befund.**
- Alle Prüfungen bestehen an beiden Arrays und allen Spalten.
- **Reichweite.** Beide Arrays liegen weit außerhalb des Fensters (`d/q^{q−2} = 4,5` und `9`, aber `(2q+1)d > B`). Die unteren Schranken in Satz 2, 4(a) und 5 sind dort negativ, also leer. Geprüft sind damit die oberen Ketten, die Zerlegung in 4(b), Satz 3 und die Codeeigenschaft in Satz 5.
- `q = 4`: In jeder Spalte ist `|P| = 70`, `Γ(T_c) ≈ 400`, `Γ(X_c) = 0`. Alle Zweifarbkerne (34 bis 36 Punkte) haben keine gleichfarbige Kante.
- `q = 5`: `|P|` ist 0, 125, 250, 125, 125, 0, 625 für die Spalten 0 bis 6. In sechs Spalten ist `Γ(X_c) = 0`, in zweien davon ist der Kern leer. In Spalte 2 ist `Γ(X_c) = 50` je Farbe: Jeder Zweifarbkern hat 100 Punkte und 50 gleichfarbige Kanten, alle auf ungeraden Kreisen, bei `max_o τ_o = 0`. Ungerade Kreise ohne Dreieck kommen also vor.
- Die Verifier wurden nicht verändert: `sha256sum -c verifiers/SHA256SUMS` 3/3, `git diff main -- verifiers/` leer.

## 8. Was auf Argument statt Rechnung beruht

- Sätze 1 bis 5 und Lemma 5a: Handbeweise. Die Rechnung prüft nur die Ungleichungen an zwei kleinen Arrays, nicht die Asymptotik.
- „Mehr als Cliquen gibt es nicht“ in §2: Fallunterscheidung für drei Punkte von Hand, nicht gerechnet.
- Die Werte `A_3(5,3) = 18` und `A_4(6,3) = 164`: aus dem Gedächtnis.
- Die Einschätzung in §6 ist eine Einschätzung.
