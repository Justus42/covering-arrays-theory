# R1-VIER-SPALTEN: Überlebt der fraktionale Zeuge Bedingungen auf vier Spalten? (`docs/fernziel/R1_VIER_SPALTEN_FABLE.md`)

- **Datum:** 06.12.2026. **Ausführung:** Fable, ein Durchgang. **Auftrag:** [`AUFTRAG_R1_VIER_SPALTEN.md`](AUFTRAG_R1_VIER_SPALTEN.md). **Abnahme:** Claude (Opus), keine Selbstabnahme.
- **Stand: Stufe 0 vorgelegt, Stufentor. Stufe 1 ist nicht begonnen.** Der Zeuge aus [`R1_EXPONENT_32_CHATGPT.md`](R1_EXPONENT_32_CHATGPT.md) §2.1 ist nicht gegen die Klasse gerechnet, kein echtes Array ist geprüft.
- **Belegart:** alles Neue C (Herleitung), bis zur Gegenlese. Rechnung nur für das Beispiel zu Bedingung (2), exakt rational, Code und Ausgabe im Anhang. Kein Neuheitsurteil.
- Gelesen: `R1_GEGENLESE_K_CLAUDE.md` §2, §4; `R1_EXPONENT_32_CHATGPT.md` §2.1 (dazu §1, §2.2); `R1_LOKALE_PARITAET_GRENZE.md` §4–§5 (dazu §1–§3, §6); `R1_KOPPLUNG_SUPERLINEAR.md` §2–§4 für (P), (3.5), (4.1).

## 0. Ergebnis der Stufe 0

Gewählt ist eine Klasse mit einem Parameter, vorgelegt in ihren zwei Endpunkten:

- **𝒦₁ = 𝒦(1):** ein gemeinsames Vergleichsmaß je Zeile, an `w` gebunden und von `w` dominiert, mit exakten Tripelfasern und LP+. Das ist Vorschlag (a) des Auftrags, wörtlich ausformuliert.
- **𝒦₂ = 𝒦(∞):** dasselbe ohne Dominanz. Kontrollklasse: Sie trennt, ob die Bindung an `w` oder erst die Dominanz den Ausschlag gibt.

Für beide sind (1), (2), (3) in §4 belegt. Drei naheliegende Fassungen sind in §2 ausgeschieden, je mit einem kurzen Argument: Ein gemeinsames Maß **ohne** Bindung an `w` ist gleichwertig zur alten Relaxation (V1). Vorschlag (b) ist wörtlich vom Typ P∞ und über ein gemeinsames Maß nur ein Korrekturterm niedriger Ordnung (V2). Vorschlag (c) ist wörtlich eine Identität und damit vom Typ P0 (V3).

Zwei Vorbehalte gehören zur Abnahme (§5): 𝒦₁ ist nicht als mischungsstabil belegt, und bei `q = 151, 1001, 10001` verletzt schon der alte Maßzeuge LP+ (Tabelle in `R1_LOKALE_PARITAET_GRENZE.md` §6), sodass Stufe 1 den neuen Teil getrennt ausweisen muss.

## 1. Rahmen

`q` ungerade, `k = q + 2`, Alphabet `V`. Ein **fraktionales Array** ist ein Maß `w ≥ 0` auf `V^k` mit Masse `N = q³ + d` und `n_J(u) := w({s : s|_J = u}) ≥ 1` für alle `|J| = 3`, `u ∈ V^J`. Überschüsse `e_i, δ_ij, m_J` wie in `R1_KOPPLUNG_SUPERLINEAR.md` §2. Ein echtes Array ist das Zählmaß seiner Zeilen (Wiederholungen erlaubt). Für ein Trägerwort `r` (`w_r > 0`):

- Faser `F_J(r) = {s : s|_J = r|_J}`, Übereinstimmungsmenge `A(r,s) = {i : r_i = s_i}`, `a(r,s) = |A(r,s)|`.
- **Einheitstripel** von `r`: ein `J` mit `n_J(r|_J) = 1`, also `m_J(r) = 0`. `U_r` ist die Vereinigung der Fasern `F_J(r)` über alle Einheitstripel von `r`.
- Für `j` und `σ ≠ r_j`: `D_{j,σ}(r) = Σ_{i≠j} δ_{ji}(σ, r_i)` und `E_{j,σ}(r) = Σ_{i<i', i,i'≠j} m_{\{j,i,i'\}}(σ, r_i, r_{i'})`, beide aus `w`. `C_q = (q² − 1)/(4q)`.

Die Pole des Auftrags: **P0** verlangt nur verträgliche Ränder; **P∞** zieht die Zeile `r` selbst ab, verlangt also `w_r ≥ 1`.

## 2. Was nicht trägt (Herleitung C)

**V1. Ein gemeinsames Maß ohne Bindung an `w` ist nichts Neues.** Sei `μ_{r,J}` eine Lösung der Relaxation aus `R1_LOKALE_PARITAET_GRENZE.md` §5.1 (Masse `m_J(r)` auf `F_J(r)`). Zu `s ∈ F_J(r)` sei `s^J` das Wort mit `s^J_i = s_i`, falls `i ∈ J` oder `s_i ≠ r_i`, und sonst einem beliebigen Symbol `≠ r_i`. Dann `A(r, s^J) = J`. Das Maß `ρ_r = Σ_J (Bild von μ_{r,J} unter s ↦ s^J)` hat `ρ_r(F_J(r)) = m_J(r)` für **alle** `J` zugleich, und für `σ ≠ r_j` gilt `Σ_{J∌j} ρ_r(F_J(r) ∩ {s_j = σ}) ≥ T*_{j,σ}(r)`, weil `s_j = σ ≠ r_j` erhalten bleibt. Jede Lösung von §5.1 gibt also ein gemeinsames Maß mit denselben Fasermassen und mindestens denselben Schnittzahlen. Folgerung: „gemeinsames `ρ_r` mit Fasermassen `m_J(r)` und LP+“ ist ohne weitere Bindung gleichwertig zu §5.1 und erfüllt Bedingung (3) nicht. Die Bindung an `w` (Träger, Symmetrie, Dominanz) ist der eigentliche Inhalt.

**V2. Vorschlag (b), `H₄`.** In einem echten Array gilt für jede Zeile, weil `s` zu genau `k − a(r,s)` Spalten `j` in einem Fremdschnitt liegt und `(k − a)·C(a,3) = (k − 3)·C(a,3) − 4·C(a,4)`:

`Σ_j Σ_{σ≠r_j} T_{j,σ}(r) = (k − 3)·H(r) − 4·H₄(r)`, `H₄(r) = Σ_{s≠r} C(a(r,s), 4)`.

- Wörtlich fraktional ist `H₄(r) = Σ_{|Q|=4} (n_Q(r|_Q) − 1)`. Die Forderung `n_Q(r|_Q) ≥ 1` auf dem Träger verletzt jedes Objekt, dessen Projektion auf `Q` mehr als `N` Zellen trägt; im Zeilenmittel lautet sie `Σ_Q Σ_u n_Q(u)² ≥ N·C(k,4)`. Das ist P∞ in der Sprache der Viererzellen (so auch `R1_LOKALE_PARITAET_GRENZE.md` §4.2).
- Über ein gemeinsames Maß definiert ist `H₄ ≥ 0` automatisch, und die Identität gibt nur `(k − 3)·H(r) ≥ k·A_q − (k − 1)·S(r)/2 + 4·H₄(r)` (Summe von (P) über alle `j`, mit `Σ_{σ≠r_j} D_{j,σ} ≤ S − e_j`). Eine Vergleichszeile mit `a(r,s) = h` verliert dabei den Anteil `(h − 3)/(k − 3)` ihres Beitrags; für `h = O(√q)` ist das niedrige Ordnung.

**V3. Vorschlag (c), Zeilenmittel.** `Σ_r w_r Σ_s w_s (k − a)·C(a,3)` hat keinen Selbstterm (`k − a = 0` bei `s = r`) und ist gleich `(k − 3)·Σ_J Σ_u n_J(u)² − 4·Σ_Q Σ_u n_Q(u)²`. Die gemittelte obere Seite mit Selbstabzug im Mittel, `(k − 3)·(Σ_JΣ_u n_J² − N·C(k,3)) − 4·(Σ_QΣ_u n_Q² − N·C(k,4))`, ist wegen `(k − 3)·C(k,3) = 4·C(k,4)` derselbe Ausdruck: für **jedes** Maß `w` eine Identität. Die gemittelte untere Seite ist die wörtliche Zählung, die der Zeuge nach §4.1 dort um den Faktor `Θ(q)` übererfüllt. Gemittelt wird am Zeugen also nichts geprüft: P0.

Es bleibt die zeilenweise Fassung mit Bindung an `w`, also (a).

## 3. Die Klasse 𝒦(C)

Sei `1 ≤ C ≤ ∞`. Ein fraktionales Array `w` liegt in **𝒦(C)**, wenn es eine Funktion `g` auf Paaren von Trägerwörtern gibt mit:

- **(B) Bindung:** `g(r,s) = g(s,r)` und `0 ≤ g ≤ C` (bei `C = ∞`: `0 ≤ g < ∞`). Das Vergleichsmaß von `r` ist `ρ_r := g(r,·)·w`. Vergleichszeilen sind damit Trägerwörter von `w`, dieselben für alle Tripel von `r`, und die Paarverteilung `w_r·ρ_r(s)` ist symmetrisch.
- **(F) Tripelfasern:** `ρ_r(F_J(r)) = m_J(r) = n_J(r|_J) − 1` für jedes Trägerwort `r` und **jedes** Tripel `J`.
- **(L) LP+:** für alle `r`, `j`, `σ ≠ r_j`: `T^ρ_{j,σ}(r) := Σ_{s: s_j=σ} ρ_r(s)·C(#{i≠j : s_i=r_i}, 3) ≥ C_q − D_{j,σ}(r)/2 + ((q+1)/(2q))·E_{j,σ}(r)`.

**𝒦₁ = 𝒦(1)**, **𝒦₂ = 𝒦(∞)**; `𝒦₁ ⊂ 𝒦₂`. Mit `τ_r := w − ρ_r` lautet 𝒦₁: Es gibt ein „Selbstmaß“ `0 ≤ τ_r ≤ w` mit `τ_r(F_J(r)) = 1` für alle `J` und symmetrischem `w_r·τ_r(s)`. P∞ ist der Sonderfall `τ_r = δ_r`. Verlangt wird der Selbstabzug nur auf Tripeln; Paar-, Spalten- und Gesamtmasse von `τ_r` sind frei (mit `τ_r(F_{ij}(r)) = 1` für alle Paare folgte `τ_r({r}) = 1`, also `w_r ≥ 1`; das wäre P∞).

Aus (F) folgt `Σ_{σ≠r_j} T^ρ_{j,σ}(r) ≤ Σ_J ρ_r(F_J(r)) = H(r)`, also (4.1) wie bisher. Die Klasse tritt zu den bisherigen Bedingungen hinzu, sie ersetzt keine.

**Messgröße für Stufe 1:** `C*(w)` = kleinstes `C` mit `w ∈ 𝒦(C)`, getrennt für (B)+(F) allein und für (B)+(F)+(L). Echte Arrays haben `C* = 1`.

## 4. Belege (1)–(3)

**(1) Jedes echte `CA(N; 3, q+2, q)` liegt in 𝒦₁ (also in 𝒦₂).** Setze `g(r,s) = 1` für `s ≠ r` und `g(r,r) = 1 − 1/w_r` (`w_r` = Vielfachheit des Worts). Dann `0 ≤ g ≤ 1`, `g` symmetrisch, `ρ_r = w − δ_r` = Zählmaß der anderen Zeilenindizes. (F): `ρ_r(F_J(r)) = n_J(r|_J) − 1`. (L): Wegen `σ ≠ r_j` liegt keine Kopie von `r` im Schnitt, also ist `T^ρ_{j,σ}(r)` die Zahl aus (3.5) der K-Datei; `D` ist das dortige `D`, und `E` ist die Summe der Paarüberschüsse in der Transversale (Paare mit `∞` haben Überschuss 0). (L) ist dann `4T ≥ q − 1/q − 2D + (2 + 2/q)E` aus §3.4 dort, Belegart B (`R1_GEGENLESE_K_CLAUDE.md` §1, §4). Wiederholte Zeilen sind erlaubt, keine Minimalität.

**(2) 𝒦₁ ist nicht gleichwertig zur Ganzzahligkeit.** Das Gleichmaß `U_c`: jedes Wort mit Gewicht `c·q^{3−k}`, `N = c·q³`, alle `n_J(u) = c`. Mit `g(r,s) = 1 − (1/c)·[a(r,s) ≥ 3]` gilt (B) (`g ∈ {1, 1 − 1/c}`, hängt nur von `a(r,s)` ab) und (F) (`(1 − 1/c)·c = c − 1`). Für (L): `T^ρ = (c − 1)·C(q+1,3)/q`, `D = (q+1)·q·(c − 1)`, `E = C(q+1,2)·(c − 1)`, also

`T^ρ − (C_q − D/2 + ((q+1)/(2q))·E) = ((q² − 1)/4)·((5/3)(c − 1) − 1/q)`.

Mit diesem `g` gilt (L) genau für `c ≥ 1 + 3/(5q)`; dann `U_c ∈ 𝒦₁`. Jedes Gewicht ist `c·q^{−(q−1)} < 1`; kein Wort kann als ganze Zeile abgezogen werden, P∞ ist verletzt. Zwei Fälle:

- `c = 2`: `N = 2q³`, alle Projektionen auf höchstens drei Spalten ganzzahlig (`2q²`, `2q`, `2`), `d = q³`.
- `c = 1 + 3/(5q)`: `d = (3/5)q²`, Tripelüberschuss `3/(5q)` nicht ganzzahlig. Dieses Objekt liegt **nicht** in der alten Profilrelaxation (das `R`-Budget (2.5) nutzt ganzzahlige Tripelzellen).

Rechnung (Anhang): exakt durch Aufzählung aller Wörter für `q = 3` (alle 243 Zeilen) und `q = 5` (3 Zeilen; `U_c` und `g` sind unter spaltenweisen Symbolpermutationen invariant, diese wirken transitiv auf den Wörtern). Kleinste Reserve gleich der Formel, bei `c = 1 + 3/(5q)` genau 0; Negativkontrolle `c = 1 + 1/(2q)` verletzt (L).

Nebenfolgerung: Aus 𝒦₁ zusammen mit Überdeckung, aber ohne ganzzahlige Projektionen, folgt nichts über `d ≥ (3/5)q²` hinaus. Das ist mit Fusion (`d ≤ 3q² + 3q`) und den Tabellen-Arrays verträglich.

**(3) 𝒦 koppelt verschiedene Tripel derselben Zeile über gemeinsame Vergleichszeilen.** Aus (F) an einem Einheitstripel `J'` folgt `ρ_r(F_{J'}(r)) = 0`, also `g(r,·) = 0` `w`-fast überall auf `U_r`. Mit (B) folgt für jedes Tripel `J`:

`m_J(r) = ρ_r(F_J(r) ∖ U_r) ≤ C·w(F_J(r) ∖ U_r)`.  **(U_C)**

In Worten: Eine Vergleichszeile, die den Überschuss von `J` trägt, darf mit `r` auf keinem Einheitstripel `J'` übereinstimmen; in einem echten Array ist das trivial, weil `F_{J'}(r)` nur `r` enthält. `w(F_J(r) ∩ F_{J'}(r))` ist eine Zellmasse auf `J ∪ J'`, also auf 4 bis 6 Spalten; (U_C) fragt nach der Vereinigung über alle `J'`. Diese Information haben (4.1), (2.1)–(2.5), (W), (M7) und LP+ nicht: Sie hängen nur an Projektionen auf höchstens drei Spalten und an Maßen je Tripel, und nach V1 ist jede Lösung dort durch Wörter mit `A(r,s) = J` darstellbar. Der abgenommene Maßzeuge `μ_{r,J} = (M/(1+M))·w|_{F_J(r)}` (§5.2 dort) ist symmetrisch und dominiert, aber kein gemeinsames Maß im Sinn von (F), sobald `w(F_J(r) ∩ U_r) > 0`: Er legt Masse auf Wörter, die mit `r` zusätzlich außerhalb des Blocks übereinstimmen. Ob ein anderes `g` existiert, ist die Frage der Stufe 1.

## 5. Einordnung und Vorbehalte

| | verlangt | Urteil |
|---|---|---|
| P0 | verträgliche Ränder | leer |
| §5.1 dort, gleichwertig „gemeinsames Maß, frei“ (V1) | Maß je Tripel, LP+ | abgenommen, Zeuge überlebt asymptotisch |
| **𝒦₂ = 𝒦(∞)** | gemeinsames Maß auf Trägerwörtern, symmetrisch, (F), (L) | neu |
| **𝒦₁ = 𝒦(1)** | zusätzlich `g ≤ 1` | neu, Vorschlag (a) |
| P∞ | `τ_r = δ_r` | trifft jedes Objekt mit `w_r < 1` |

1. **Mischungsstabilität nicht belegt.** Das Mittel zweier verschiedener echter Arrays braucht für eine Zeile mit Gewicht ½ ein Selbstmaß aus den Zeilen des anderen Arrays; das ist nicht gesichert. 𝒦₁ ist damit nicht als konvexe Relaxation ausgewiesen. Eine Verletzung von 𝒦₁ zeigt, dass der Zeuge keine „Entmischung“ auf Tripelebene besitzt; ob eine Mittelungsmethode wie K1–K3 das nutzen kann, ist offen. Die konvexe Alternative (Stufe-2-Lift: symmetrisches Paarmaß mit Rand `(N−1)w`, jede gewurzelte Zeile überdeckt, LP+ je Wurzel) ist nicht gewählt: Ihr Test verlangt ein Paarmaß auf Bahnen von Wortpaaren und ist kein billiger Vorab-Test.
2. **LP+ bei den verlangten `q`.** Für `q = 151, 1001, 10001` verletzt der alte Maßzeuge LP+ (`U_q < 1`, Tabelle §6 dort; erfüllt ab `q = 100001`). Stufe 1 weist deshalb (B)+(F) und (L) getrennt aus und nimmt `q = 100001` hinzu, sonst wäre ein Scheitern bei kleinen `q` keine Aussage über 𝒦.
3. **(2) in der Zielgröße.** Ein ausgebreitetes Objekt in 𝒦₁ mit ganzzahligen Projektionen auf höchstens drei Spalten kenne ich nur bei `d = q³` (`c = 2`). Für `d = o(q³)` ist offen, ob 𝒦₁ zusammen mit der alten Relaxation solche Objekte zulässt.

**Überschlag, nicht gerechnet, kein Befund.** Im Zeugen stimmen zwei Wörter derselben Faser `F_J(r)`, `J ⊂ B`, außerhalb ihrer Blöcke mit Wahrscheinlichkeit nahe `1 − 1/e` überein; jede solche Übereinstimmung liegt auf einem Einheitstripel von `r`. Dann wäre `w(F_J(r) ∖ U_r) ≈ (1+M)/e < M`, also (U_1) verletzt und `C* ≈ e`. Erwartung: 𝒦₁ verletzt um einen konstanten Faktor, 𝒦₂ offen (die Reserve `9/8` aus §5.3 dort ist knapp). Das ist Stufe 1.

## 6. Plan für Stufe 1 (nicht ausgeführt)

1. Zeuge wörtlich: `w(F_J(r) ∖ U_r)` exakt je Zeilentyp (Summe über `L'`, Blockschnitt, Ein-/Ausschluss für die Übereinstimmungen außerhalb); daraus `C*` für (B)+(F). Dann (L) mit `g` als LP über Paartypen. `q = 151, 1001, 10001, 100001`, Asymptotik symbolisch.
2. Bei Verletzung: Einblock-Familie (beliebige Mischung über `L`, `M` frei, `d = O(q^{3/2})`) als LP gegen (U_1) und gegen 𝒦₂.
3. Positivkontrolle: 𝒦₁ exakt an `CA(165; 3, 7, 5)` und `CA(470; 3, 9, 7)` (Quellen wie `R1_C_STREUUNG.md` §3), dazu Fusion `q = 7`: (F), (L) für alle `r, j, σ`, (U_1) für alle `r, J`. Zusatz zu Vorbehalt 1: 𝒦₁ am Mittel zweier echter Arrays.

## 7. Entscheidungsfrage (Stufentor)

- **A:** 𝒦₁ und 𝒦₂ wie in §3, Stufe 1 nach §6. Mein Vorschlag.
- **B:** nur 𝒦₁.
- **C:** statt 𝒦₂ der konvexe Stufe-2-Lift (Vorbehalt 1), mit größerem Aufwand und ohne Zusage, dass ein Durchgang reicht.
- **D:** Abbruch nach Stufe 0, falls 𝒦₁ wegen Vorbehalt 1 als zu nah an P∞ gilt.

## Anhang A: Code

[`scripts/r1_vier_spalten/stufe0_beispiel.py`](../../scripts/r1_vier_spalten/stufe0_beispiel.py), SHA-256 `589974c20ff153ce99043072c12f8c7c6b1deb1908acc628fffffaeaf238bfc2`. Nur Standardbibliothek, `Fraction`, Python 3.13.18. Aufruf: `python3 scripts/r1_vier_spalten/stufe0_beispiel.py`, 25 s, ein Kern. Zweimal ausgeführt, Ausgabe byte-gleich. Die Projektionen `n_ij`, `n_J` werden aus der Aufzählung gezählt, nicht aus der Formel eingesetzt.

## Anhang B: Unveränderte Ausgabe

[`scripts/r1_vier_spalten/stufe0_beispiel.out`](../../scripts/r1_vier_spalten/stufe0_beispiel.out), SHA-256 `e4f3de734976a602701799651e31a7f29d7cb518d8ee91c84b06f4755c36b62a`.

```text
Grenze: q=3 k=5 c=6/5 N=162/5 d=27/5 Gewicht=2/15 Zeilen=243 Zellen3=True minTripel=6/5 (B)=True (F)=True (L)=True minReserve=0 Formel=0 gleich=True
ganzzahlig: q=3 k=5 c=2 N=54 d=27 Gewicht=2/9 Zeilen=243 Zellen3=True minTripel=2 (B)=True (F)=True (L)=True minReserve=8/3 Formel=8/3 gleich=True
NEG: q=3 k=5 c=7/6 N=63/2 d=9/2 Gewicht=7/54 Zeilen=243 Zellen3=True minTripel=7/6 (B)=True (F)=True (L)=False minReserve=-1/9 Formel=-1/9 gleich=True
Grenze: q=5 k=7 c=28/25 N=140 d=15 Gewicht=28/15625 Zeilen=3 Zellen3=True minTripel=28/25 (B)=True (F)=True (L)=True minReserve=0 Formel=0 gleich=True
ganzzahlig: q=5 k=7 c=2 N=250 d=125 Gewicht=2/625 Zeilen=3 Zellen3=True minTripel=2 (B)=True (F)=True (L)=True minReserve=44/5 Formel=44/5 gleich=True
NEG: q=5 k=7 c=11/10 N=275/2 d=25/2 Gewicht=11/6250 Zeilen=3 Zellen3=True minTripel=11/10 (B)=True (F)=True (L)=False minReserve=-1/5 Formel=-1/5 gleich=True
GESAMT PASS
```
