# R1-VIER-SPALTEN: Überlebt der fraktionale Zeuge Bedingungen auf vier Spalten? (`docs/fernziel/R1_VIER_SPALTEN_FABLE.md`)

- **Datum:** 06.12.2026. **Ausführung:** Fable, ein Durchgang. **Auftrag:** [`AUFTRAG_R1_VIER_SPALTEN.md`](auftraege/AUFTRAG_R1_VIER_SPALTEN.md). **Abnahme:** Claude (Opus), keine Selbstabnahme.
- **Stand: Stufe 0 und Stufe 1 ausgeführt** (Freigabe A mit sechs Auflagen, Justus, 06.12.). Ergebnis der Stufe 1 in §8–§14, Kurzfassung direkt unten. Gegenlese steht aus.
- **Belegart:** alles Neue C (Herleitung), bis zur Gegenlese. Rechnungen exakt rational, Code und unveränderte Ausgabe in den Anhängen. Kein Neuheitsurteil.
- Gelesen: `R1_GEGENLESE_K_CLAUDE.md` §2, §4; `R1_EXPONENT_32_CHATGPT.md` §2.1 (dazu §1, §2.2); `R1_LOKALE_PARITAET_GRENZE.md` §4–§5 (dazu §1–§3, §6); `R1_KOPPLUNG_SUPERLINEAR.md` §2–§4 für (P), (3.5), (4.1).

## Kurzfassung der Stufe 1

- **Zeuge wörtlich** (`q = 151, 1001, 10001, 100001`): verletzt 𝒦₁ durch (U_1), also schon durch (B)+(F). Kleinstes `C`: `1,30 / 1,99 / 2,44 / 2,63`, Grenzwert `e`. (L) getrennt: bei freiem `g` verletzt für `q = 151, 1001`, erfüllt für `q = 10001, 100001`.
- **Ganze Einblock-Familie** (freies `M`, beliebige Längen): kein Mitglied erfüllt 𝒦₁, bei keinem `d` (Satz 3; `q` ungerade `9…499`, `1001`, `10001`, `100001`). Ein kleinstes `c` gibt es nicht.
- **Stärke der Verletzung:** `0,37 ≤ (C* − 1)·c ≤ 0,92` für `c = 2…100`, ohne Wachstum in `q`.
- **𝒦₂ (Kontrolle):** Familie erfüllt 𝒦₂ ab `c ≈ 1,5` bis `1,7`; `c` bleibt beschränkt.
- **Positivkontrolle:** `CA(165; 3, 7, 5)` und `CA(470; 3, 9, 7)` erfüllen 𝒦₁ exakt.
- **Mischung:** Das Mittel zweier echter Arrays verletzt 𝒦₁ und 𝒦₂. Beide Klassen sind nicht konvex. Die Verletzung durch den Zeugen belegt nicht, dass Mittelungsmethoden über `3/2` hinauskommen.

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

1. **Mischungsstabilität nicht belegt.** Das Mittel zweier verschiedener echter Arrays braucht für eine Zeile mit Gewicht ½ ein Selbstmaß aus den Zeilen des anderen Arrays; das ist nicht gesichert. 𝒦₁ ist damit nicht als konvexe Relaxation ausgewiesen. Eine Verletzung von 𝒦₁ zeigt, dass der Zeuge keine „Entmischung“ auf Tripelebene besitzt; ob eine Mittelungsmethode wie K1–K3 das nutzen kann, ist offen. Die konvexe Alternative (Stufe-2-Lift: symmetrisches Paarmaß mit Rand `(N−1)w`, jede gewurzelte Zeile überdeckt, LP+ je Wurzel) ist nicht gewählt: Ihr Test verlangt ein Paarmaß auf Bahnen von Wortpaaren und ist kein billiger Vorab-Test. **Nachtrag Stufe 1:** belegt. Das Mittel zweier echter Arrays verletzt 𝒦₁ und 𝒦₂ (§12).
2. **LP+ bei den verlangten `q`.** Für `q = 151, 1001, 10001` verletzt der alte Maßzeuge LP+ (`U_q < 1`, Tabelle §6 dort; erfüllt ab `q = 100001`). Stufe 1 weist deshalb (B)+(F) und (L) getrennt aus und nimmt `q = 100001` hinzu, sonst wäre ein Scheitern bei kleinen `q` keine Aussage über 𝒦.
3. **(2) in der Zielgröße.** Ein ausgebreitetes Objekt in 𝒦₁ mit ganzzahligen Projektionen auf höchstens drei Spalten kenne ich nur bei `d = q³` (`c = 2`). Für `d = o(q³)` ist offen, ob 𝒦₁ zusammen mit der alten Relaxation solche Objekte zulässt.

**Überschlag, nicht gerechnet, kein Befund.** Im Zeugen stimmen zwei Wörter derselben Faser `F_J(r)`, `J ⊂ B`, außerhalb ihrer Blöcke mit Wahrscheinlichkeit nahe `1 − 1/e` überein; jede solche Übereinstimmung liegt auf einem Einheitstripel von `r`. Dann wäre `w(F_J(r) ∖ U_r) ≈ (1+M)/e < M`, also (U_1) verletzt und `C* ≈ e`. Erwartung: 𝒦₁ verletzt um einen konstanten Faktor, 𝒦₂ offen (die Reserve `9/8` aus §5.3 dort ist knapp). Das ist Stufe 1. **Nachtrag Stufe 1:** gerechnet in §9, `C* → e` bestätigt; 𝒦₂ in §9 und §11.

## 6. Plan für Stufe 1 (Stand Stufentor; ausgeführt in §8–§14)

1. Zeuge wörtlich: `w(F_J(r) ∖ U_r)` exakt je Zeilentyp (Summe über `L'`, Blockschnitt, Ein-/Ausschluss für die Übereinstimmungen außerhalb); daraus `C*` für (B)+(F). Dann (L) mit `g` als LP über Paartypen. `q = 151, 1001, 10001, 100001`, Asymptotik symbolisch.
2. Bei Verletzung: Einblock-Familie (beliebige Mischung über `L`, `M` frei, `d = O(q^{3/2})`) als LP gegen (U_1) und gegen 𝒦₂.
3. Positivkontrolle: 𝒦₁ exakt an `CA(165; 3, 7, 5)` und `CA(470; 3, 9, 7)` (Quellen wie `R1_C_STREUUNG.md` §3), dazu Fusion `q = 7`: (F), (L) für alle `r, j, σ`, (U_1) für alle `r, J`. Zusatz zu Vorbehalt 1: 𝒦₁ am Mittel zweier echter Arrays.

## 7. Entscheidungsfrage (Stufentor)

Entschieden: A mit sechs Auflagen (Justus, 06.12.). Die Fusion `q = 7` aus §6 Punkt 3 ist nicht gerechnet.

- **A:** 𝒦₁ und 𝒦₂ wie in §3, Stufe 1 nach §6. Mein Vorschlag.
- **B:** nur 𝒦₁.
- **C:** statt 𝒦₂ der konvexe Stufe-2-Lift (Vorbehalt 1), mit größerem Aufwand und ohne Zusage, dass ein Durchgang reicht.
- **D:** Abbruch nach Stufe 0, falls 𝒦₁ wegen Vorbehalt 1 als zu nah an P∞ gilt.

## 8. Stufe 1: Aufbau der Rechnung

Freigabe: A (𝒦₁ und 𝒦₂) mit sechs Auflagen (Justus, 06.12.). Umsetzung: (B)+(F) und (L) sind getrennt ausgewiesen, `q = 100001` ist dabei (§9). Kernergebnis ist die Familie mit freiem Vorfaktor (§10). 𝒦₂ ist Kontrolle im selben Umfang (§9, §11). Die konvexe Fassung ist nicht gerechnet (§13). Positivkontrolle an zwei echten Arrays und Mischungstest stehen in §12. Der Vorbehalt der Mischungsstabilität steht in jedem Urteil.

**Familie.** `k = q+2`, `N = q³ + qM`, `d = qM`. Eine Zeile vom Typ `L` trägt ein Symbol `a` auf einem Block `B` der Länge `L` (`3 ≤ L ≤ k`), die übrigen `k−L` Stellen tragen paarweise verschiedene Symbole `≠ a`. Symbol, Block und Rest sind gleichverteilt, Typ `L` hat Wahrscheinlichkeit `p_L`. Die Projektionen auf höchstens drei Spalten sind genau dann die des Zeugen (Überschuss `M` auf konstanten Zellen, sonst 0), wenn

`E[(L)₂] = (k)₂(q+M)/(q²+M)`, `E[(L)₃] = (k)₃(1+M)/(q²+M)`.

Ein **Mitglied** ist ein Paar `(M, p)` mit diesen zwei Gleichungen, `M ≥ 0` reell, beliebig viele Längen. Der Zeuge aus `R1_EXPONENT_32_CHATGPT.md` §2.1 ist das Mitglied mit `M = ⌈4√q⌉` und den Längen `⌊√(9q)⌋//4`, `2⌊√q⌋`, `12⌊√q⌋`. Mitglieder gibt es erst ab `M ≈ √q` (kleinstes ganzes `M`: 12, 31, 99, 316 für `q = 151, 1001, 10001, 100001`).

**Einheitstripel.** Für eine Zeile `r` vom Typ `L` ist `n_J(r|_J) = 1 + M` für `J ⊂ B` und `= 1` sonst. Eine Zeile `s ∈ F_J(r)` mit `J ⊂ B` hat dasselbe Symbol und `J ⊂ B'`. Sie liegt in `U_r` genau dann, wenn sie mit `r` an einer Stelle außerhalb `B ∪ B'` übereinstimmt. Mit

- `ω_L := N p_L (L)₃/(q (k)₃)` (Masse der Typ-`L`-Zeilen in einer konstanten Tripelzelle, `Σ ω_L = 1 + M`),
- `K(L,L') := P(keine Übereinstimmung außerhalb | J ⊂ B ∩ B') = Σ_j (−1)^j (k−L)_j (k−L')_j / (j! ((q−1)_j)²)`

gilt `w(F_J(r) ∖ U_r) = Σ_{L'} ω_{L'} K(L_r, L')`.

**Lemma 1 ((B)+(F) als kleines System).** In der Familie gilt (B)+(F) mit Schranke `C` genau dann, wenn es `G(L,L') = G(L',L) ∈ [0, C]` auf dem Träger gibt mit `Σ_{L'} ω_{L'} K(L,L') G(L,L') = M` für jeden Trägertyp `L`. Herleitung: `g` darf über die Symmetriegruppe der Familie gemittelt werden. `G` ist das mit `C(t,3)` gewichtete Mittel von `g` über die erlaubten Paare der Typen `(L,L')`. Umgekehrt erfüllt `g := G(L_r, L_s)` auf erlaubten Paaren, `0` sonst, (B) und (F). `C*` für (B)+(F) ist der Wert eines LP mit höchstens `m(m+1)/2 + 1` Variablen (`m` Längen) und fällt monoton in `K`.

**Einschließung.** `K` und `P₀(n;Q) := Σ_j (−1)^j C(n,j)/(Q)_j` sind alternierende Reihen mit fallenden Gliedern. Die Teilsummen nach 60 Gliedern schließen den Wert ein, gerundet wird nach außen auf den Nenner `10^45`. Jedes LP wird mit beiden Schranken exakt gelöst (eigenes Simplexverfahren über `Fraction`, Regel von Bland, Lösung nachgerechnet). Probe: Reihe gegen direkte Summe über den Blockschnitt für `q = 9, 151`.

**(L) in der Familie.** `D = M·n_σ`, `E = M·C(n_σ, 2)` wie in `R1_LOKALE_PARITAET_GRENZE.md` §2. Für eine Vergleichszeile `s` sei `t = |B ∩ B'|`, `n = k − L − L' + t`, `u = #{j ∈ B∖B' : s_j kommt in r vor}`, `e = #{j außerhalb : s_j fehlt in r}`.

| Fall | `(j, σ)` | rechte Seite von (L) | Beitrag von `s` je `(j,σ)`, geteilt durch `C(t,3)` |
|---|---|---|---|
| i | `j ∈ B`, `σ` kommt in `r` vor | `C_q − M/2` | `u/(L(k−L))` |
| ii | `j ∈ B`, `σ` fehlt in `r` (`L ≥ 4`) | `C_q` | `(L−t−u)/(L(L−3))` |
| iii | `j ∉ B`, `σ = a` | `C_q − ML/2 + ((q+1)/(2q))·M·C(L,2)` | `(L'−t)/(k−L)` |
| iv | `j ∉ B`, `σ` kommt in `r` vor | `C_q − M/2` | `(n−e)/((k−L)(k−L−1))` |
| v | `j ∉ B`, `σ` fehlt in `r` (`L ≥ 4`) | `C_q` | `e/((k−L)(L−3))` |

- **𝒦₂ (`g` frei), Feinklassen.** `g` darf von `(t, u, e, u', e')` abhängen (`u', e'` mit vertauschten Rollen, `d := u − e = u' − e'`). **Lemma 2:** Ein erlaubtes Zeilenpaar mit diesen Kennzahlen existiert genau dann, wenn `0 ≤ u ≤ L−t`, `0 ≤ u' ≤ L'−t`, `0 ≤ e, e' ≤ n`, `d ≥ 3−t` und nicht `(n = 1, d = e = e' = 0)`. Herleitung C; für `q = 5` durch Aufzählung aller Zeilenpaare bestätigt (77 Klassen, keine Abweichung). (F)+(L) ist damit ein lineares System mit rationalen Koeffizienten ohne Reihen. Eine exakte Lösung ist ein gültiges `g`.
- **Notwendig für jedes `g ≥ 0` (O1–O4).** Mit `b = M·C(L,3)` und `x⁺ = max(x, 0)`, für jeden Trägertyp `L`:
  - O1 (festes `j ∉ B`, Summe über `σ`): `R_iii⁺ + (k−L−1)(C_q−M/2)⁺ + (L−3)C_q ≤ b`.
  - O2 (`j ∈ B`, Mittel über `j`; `t ≥ 3`): `(k−L)(C_q−M/2)⁺ + (L−3)C_q ≤ b·(L−3)/L`.
  - O3 (festes in `r` fehlendes `σ`, Summe über alle `j`; `σ` steht in jeder Vergleichszeile höchstens einmal; `L ≥ 4`): `k·C_q ≤ b`.
  - O4 (festes `σ = r_{i₀}`, Summe über `j ≠ i₀`; `L < k`): `(k−1)(C_q−M/2)⁺ ≤ b`.
- **Endliches `C`, Klassenmodell.** `g` konstant je `(L, L', t)`, Kappen aus der `w⊗w`-Masse der Klasse. Das Modell ist hinreichend, nicht notwendig: Eine exakt bestätigte Lösung ist eine obere Schranke für `C*` von (B)+(F)+(L). Eine Unlösbarkeit im Klassenmodell ist kein Beleg.

Gleitkomma (scipy/HiGHS) dient nur der Kandidatensuche in (L). Jede Aussage „erfüllt" ist exakt rational nachgerechnet, jede Aussage „verletzt" folgt aus einer exakten Ungleichung.

## 9. Zeuge wörtlich

Alle Zahlen aus [`stufe1_zeuge.out`](../../scripts/r1_vier_spalten/stufe1_zeuge.out) (Anhang D). `d/q^{3/2} ≈ 4`.

| `q` | `M` | Längen | (B)+(F): `C*` | (U_1), alle drei Typen | (F)+(L), `g` frei (𝒦₂) | (B)+(F)+(L), Klassenmodell |
|---|---|---|---|---|---|---|
| 151 | 50 | 9, 24, 144 | 1,2962940675 | verletzt | verletzt: O3 = 1,3751 bei `L = 9` | keine Lösung gefunden (kein Beleg) |
| 1001 | 127 | 23, 62, 372 | 1,9888566031 | verletzt | verletzt: O3 = 1,1159 bei `L = 23` | keine Lösung gefunden (kein Beleg) |
| 10001 | 401 | 75, 200, 1200 | 2,4445321231 | verletzt | erfüllt, exakt (5 Feinklassen) | `C ≤ 6,72344406`, exakt bestätigt |
| 100001 | 1265 | 237, 632, 3792 | 2,6271791948 | verletzt | erfüllt, exakt (8 Feinklassen) | `C ≤ 2,62744191`, exakt bestätigt |

`C*` ist auf weniger als `10^{−44}` eingeschlossen. Bindend ist jeweils der kürzeste Typ: `C* = M / w(F_J(r) ∖ U_r)`.

1. **(B)+(F).** Der Zeuge verletzt 𝒦₁ bei allen vier `q`, an jedem Zeilentyp, durch (U_1). Grenzwert: `K(L,L') → 1/e` gliedweise (Glieder `≤ 1/j!`), `Σ ω = 1 + M`, also `C* → e·M/(1+M) → e ≈ 2,718` (Herleitung C). Der Überschlag aus §5 ist damit bestätigt.
2. **(L) getrennt.** Bei freiem `g` scheitert der Zeuge für `q = 151, 1001` an O3 am kürzesten Typ: `k·C_q > M·C(L,3)`. Für `q = 10001, 100001` ist (F)+(L) exakt erfüllt. Das passt zur Tabelle in `R1_LOKALE_PARITAET_GRENZE.md` §6 (dort scheitert der alte Maßzeuge bis `q = 10001`); mit freiem `g` liegt die Grenze zwischen den getesteten Werten `1001` und `10001`. Die asymptotische Aussage dort ist nicht berührt.
3. **(L) kostet bei großem `q` nichts.** Für `q = 100001` liegt die obere Schranke des Klassenmodells beim 1,0001-fachen von `C*` für (B)+(F). Für `q = 10001` liegt sie beim 2,75-fachen; ob das am Klassenmodell oder an (L) liegt, ist nicht entschieden.

**Urteil Zeuge.** 𝒦₁: verletzt, Faktor `C* ∈ [1,30; 2,63]`, Grenzwert `e`. 𝒦₂: verletzt für `q = 151, 1001`, erfüllt für `q = 10001, 100001`. Vorbehalt: 𝒦₁ und 𝒦₂ sind nicht mischungsstabil (§12). Die Verletzung belegt nicht, dass Mittelungsmethoden über `3/2` hinauskommen.

## 10. Familie gegen 𝒦₁ (Kernergebnis)

**Satz 3 (Belegart C; Zertifikat exakt gerechnet).** Sei `q` ungerade mit `9 ≤ q ≤ 499` oder `q ∈ {1001, 10001, 100001}`. Dann erfüllt kein Mitglied der Einblock-Familie (U_1), für kein reelles `M ≥ 0` und keine Wahl der Längen. Kein Einblock-Zeuge liegt in 𝒦₁, bei keinem Vorfaktor `c`.

Beweis. Setze `f(L) = (L)₂(k−L)`, `g(L) = (L)₂(k+1−L)`, `Λ := E[f(L)(L−2)]/E[f]`.

- (a) Aus den Momentgleichungen: `E[g] = (k−1)E[(L)₂] − E[(L)₃] = k(k−1)` und `(N/q)·E[f] = (k)₃(q−1)`. Beide Gleichungen enthalten `M` nicht mehr. Wegen `E[(L)₂] < (k)₂` ist `p_k < 1`.
- (b) Die Viererzelle `(a,a,a,c)`, `c ≠ a`, hat Masse `ν₄ = Σ_L ω_L (k−L)/((k−3)(q−1)) = Λ/(q−1)`. Die Fünferzelle `(a,a,a,c,c')` hat Masse `ν₅ ≤ ν₄/(q−2)`.
- (c) Für eine Trägerzeile `r` vom Typ `L_r < k` und `J ⊂ B` ist `w(F_J(r) ∩ U_r)` die Masse der Vereinigung von `k−L_r` Viererzellen. Bonferroni: `w(F_J(r) ∩ U_r) ≥ (k−L_r)ν₄ − C(k−L_r, 2)ν₅`. (U_C) verlangt `w(F_J(r) ∩ U_r) ≤ ρ := 1 + M(1 − 1/C)`. Also `Λ ≤ ρ·Λ₀(L_r)` mit `Λ₀(L) = 2(q−1)(q−2)/((k−L)(q−5+L))`.
- (d) Sei `L_m` die kleinste Trägerlänge. Typ A: Gilt `g(L) > k(k−1)` auf `[L_m, k−1]`, so folgt aus `g(k) = k(k−1)` und (a) `p_k = 1`, Widerspruch. Typ B: Gibt es `γ > 0` mit `h(L) := k(k−1) − g(L) + γ f(L)(L−2−ρΛ₀(L_m)) > 0` auf `[L_m, k−1]`, so ist `Σ_L p_L h(L) > 0` (`h(k) = 0`, `p_k < 1`), aber die Summe ist `γ E[f](Λ − ρΛ₀(L_m)) ≤ 0`, Widerspruch. Für `L ≥ 2 + ρΛ₀ + 2/γ` ist `h(L) ≥ k(k−1) + (L)₂(k−L−1) > 0`; exakt zu prüfen bleibt ein Anfangsstück.
- (e) Rechnung für `C = 1` (`ρ = 1`, `M` fällt heraus): Für jedes `L_m ∈ [3, k−1]` greift Typ A oder Typ B mit `γ = 1`, bei allen 249 genannten `q`. ∎

Für `q = 3, 5, 7` greift das Zertifikat nicht (`L_m = 3`); dort ist nichts entschieden. Für alle `q ≥ 9` ist der Satz naheliegend, bewiesen ist er nur für die genannten `q`.

**Antwort auf Auflage 2.** Ein kleinstes `c`, bei dem ein Einblock-Zeuge 𝒦₁ erfüllt, gibt es bei keinem der geprüften `q ≥ 9`: Die Familie ist bei jedem Überschuss ausgeschlossen, nicht erst bis `c = 40`. Eine Wachstumsordnung in `q` gibt es deshalb nicht anzugeben.

**Wie stark ist die Verletzung?** Kleinstes `C` der Familie für (B)+(F) bei `M = ⌈c√q⌉`: `C_lb` aus dem Zertifikat mit `ρ > 1` (kein Mitglied erfüllt (U_C) für `C ≤ C_lb`), `C_ub` aus einem Mitglied mit drei Längen (exakt). Aus [`stufe1_familie.out`](../../scripts/r1_vier_spalten/stufe1_familie.out), als Intervall `[C_lb; C_ub]`, auf vier Stellen gerundet (genaue Werte in der Ausgabe):

| `c` | `q = 151` | `q = 1001` | `q = 10001` | `q = 100001` | `(C_ub − 1)·c` bei `q = 100001` |
|---|---|---|---|---|---|
| 1 | [1,5523; 2,1432] | [1,8106; 2,4787] | [1,9050; 2,6379] | [1,8096; 2,6926] | 1,69 |
| 2 | [1,2270; 1,3235] | [1,2884; 1,4003] | [1,3136; 1,4407] | [1,2887; 1,4557] | 0,91 |
| 4 | [1,1019; 1,1392] | [1,1271; 1,1683] | [1,1359; 1,1811] | [1,1263; 1,1857] | 0,74 |
| 8 | [1,0490; 1,0658] | [1,0598; 1,0776] | [1,0637; 1,0831] | [1,0594; 1,0850] | 0,68 |
| 16 | [1,0240; 1,0320] | [1,0291; 1,0374] | [1,0309; 1,0399] | [1,0288; 1,0408] | 0,65 |
| 40 | [1,0095; 1,0126] | [1,0114; 1,0147] | [1,0121; 1,0156] | [1,0113; 1,0159] | 0,64 |
| 100 | [1,0038; 1,0050] | [1,0045; 1,0058] | [1,0048; 1,0062] | [1,0045; 1,0063] | 0,63 |

Die besten gefundenen Mitglieder haben zwei benachbarte Längen bei `√q` (Paarmasse) und konstante Zeilen `L = k` (Tripelmasse). Konstante Zeilen stimmen außerhalb nie überein (`K(L,k) = 1`). Die kurzen Zeilen tragen `ω ≈ √q` und stimmen untereinander mit Wahrscheinlichkeit `≈ 1 − 1/e` überein; daher `C* ≈ 1/(1 − 0,63/c)`.

**Lesart.** Die Verletzung von 𝒦₁ durch die Familie ist bei jedem `c` vorhanden. Ihr Maß erfüllt `0,37 ≤ (C* − 1)·c ≤ 0,92` für `c ≥ 2` und `0,37 ≤ (C* − 1)·c ≤ 0,66` für `c ≥ 16`, bei allen vier `q`; es wächst nicht mit `q`. In 𝒦(1+ε) liegt die Familie ab etwa `c ≈ 0,65/ε` (für `ε ≤ 0,04`). Der Ausschluss durch 𝒦₁ hängt also an der exakten Konstante `C = 1`.

**Urteil Familie.** Ganze Familie verletzt 𝒦₁. Ungleichung: (U_1), eine Folge von (B)+(F); (L) wird nicht gebraucht. Faktor: `C* − 1` zwischen `0,37/c` und `0,92/c` (`c ≥ 2`), beschränkt in `q`. Bester Exponent innerhalb der Familie: keiner, die Familie ist bei jedem `d` ausgeschlossen. Vorbehalt: 𝒦₁ ist nicht mischungsstabil (§12). Die Verletzung belegt nicht, dass Mittelungsmethoden über `3/2` hinauskommen. Für andere fraktionale Zeugen (mehrere Blöcke, andere Träger) ist nichts gezeigt; das Gleichmaß aus §4 liegt bei `d = (3/5)q²` in 𝒦₁.

## 11. Kontrolle 𝒦₂

Aus [`stufe1_k2.out`](../../scripts/r1_vier_spalten/stufe1_k2.out). `M_lb`: kleinstes ganzes `M`, bei dem O1–O4 und die Momentgleichungen vereinbar sind; für `M < M_lb` erfüllt kein Mitglied (F)+(L), bei keinem `g ≥ 0` (exakt). `M_ub`: ein `M` mit exakt angegebenem Mitglied und `g` (Feinklassen).

| `q` | `M_lb` | `M_lb/√q` | `M_ub` | `M_ub/√q` | Mitglied (Längen) |
|---|---|---|---|---|---|
| 151 | 21 | 1,7090 | 21 | 1,7090 | 13, 14, 104, 143, 153 |
| 1001 | 51 | 1,6120 | 51 | 1,6120 | 32, 33, 250, 971, 1003 |
| 10001 | 151 | 1,5099 | 151 | 1,5099 | 101, 5001, 10003 |
| 100001 | 476 | 1,5052 | 477 | 1,5084 | 317, 3804, 100002, 100003 |

**Urteil 𝒦₂.** Die Einblock-Familie erfüllt 𝒦₂ ab `c ≈ 1,5` bis `1,7`; die Schwelle ist für drei `q` exakt bestimmt und fällt mit `q` gegen etwa `1,5` (aus O3: `λ³ ≥ 3/(2c)` bei `L ≈ λ√q`, `λ ≤ 1`). `c` bleibt beschränkt: Über 𝒦₂ ist für den Exponenten nichts zu holen. Die Kontrolle verhält sich wie erwartet (𝒦₂ nahe P0). Vorbehalt: 𝒦₂ ist nicht mischungsstabil (§12).

## 12. Positivkontrolle und Mischung

Aus [`stufe1_positivkontrolle.out`](../../scripts/r1_vier_spalten/stufe1_positivkontrolle.out). Arrays aus `chrispbsmolen/ca-tools`, Commit `f3628a35caed3dc9f08c67cc4781d3efbe0417e1`, `table/arrays/` (Blob-SHAs wie in `R1_C_STREUUNG.md` §3); nicht ins Repo kopiert. Beide Arrays dual verifiziert (`ca_verify` aus `verifiers/ca_verify.c`, `verifiers/verify_independent.py`): `VERIFIED`.

| Array | SHA-256 der Datei | `d` | (F), alle `(r,J)` | (L), alle `(r,j,σ)` | kleinste Reserve in (L) | (U_1) |
|---|---|---|---|---|---|---|
| `CA(165; 3, 7, 5)` | `353aa381…e307ae` | 40 | 5775 von 5775 | 4620, 0 Verletzungen | `8/5` | 0 Verletzungen |
| `CA(470; 3, 9, 7)` | `323a3609…9ec39` | 127 | 39480 von 39480 | 25380, 0 Verletzungen | `16/7` | 0 Verletzungen |

Beide echten Arrays erfüllen 𝒦₁ exakt, mit `g = 1` zwischen verschiedenen Zeilen. Die Fusion `q = 7` ist nicht gerechnet (zwei Arrays genügen dem Auftrag).

**Mischungstest.** `w = (A + A')/2`, `A'` eine isotope Kopie von `A` (Spalten- und Symbolpermutationen, Startwert `20261206 + q`). `w` ist ein fraktionales Objekt mit demselben `N`, alle Tripelzellen `≥ 1`.

| Array | Träger | (U_1) geprüft | verletzt | davon mit `w(F_J(r) ∖ U_r) = 0`, `m_J(r) > 0` |
|---|---|---|---|---|
| `CA(165; 3, 7, 5)` | 329 | 11515 | 758 | ja |
| `CA(470; 3, 9, 7)` | 940 | 78960 | 3220 | ja |

Bei `w(F_J(r) ∖ U_r) = 0` und `m_J(r) > 0` ist (F) für kein `g ≥ 0` erfüllbar. **Das Mittel zweier echter Arrays liegt weder in 𝒦₁ noch in 𝒦₂.** Beide Klassen sind nicht konvex. Der Mechanismus: In einem echten Array enthält die Faser eines Einheitstripels nur die Zeile selbst. Im Mittel hat eine Zeile Gewicht `1/2`, die Einheitsfasern enthalten fremde Zeilen, und `U_r` verschluckt Vergleichszeilen. 𝒦₁ benutzt damit dieselbe Art von Information wie P∞ (eine ganze Zeile je Einheitszelle), in schwächerer Form. Vorbehalt 1 aus §5 ist damit belegt, nicht nur vermutet.

## 13. Urteil der Stufe 1

Entscheidung nach dem Auftrag: **ganze Familie verletzt** (𝒦₁), mit den Angaben aus §10. Im Einzelnen:

1. **Zeuge wörtlich:** verletzt 𝒦₁ bei `q = 151, 1001, 10001, 100001` um den Faktor `1,30` bis `2,63` (Grenzwert `e`), durch (U_1).
2. **Familie:** kein Einblock-Mitglied erfüllt 𝒦₁, bei keinem `d` (Satz 3, geprüfte `q ≥ 9`). Ein kleinstes `c` existiert nicht.
3. **Stärke:** `C* − 1 ≍ 1/c`, ohne Wachstum in `q`. Eine mit `q` wachsende Verletzung zeigt 𝒦₁ in diesem Maß nicht.
4. **𝒦₂ (Kontrolle):** Familie erfüllt 𝒦₂ ab `c ≈ 1,5`; Zeuge erfüllt 𝒦₂ für `q ≥ 10001`.
5. **Positivkontrolle:** bestanden an zwei echten Arrays.
6. **Mischung:** 𝒦₁ und 𝒦₂ sind nicht konvex; schon das Mittel zweier echter Arrays verletzt beide.

**Was das für den Exponenten heißt.** 𝒦₁ trennt die Einblock-Familie von den echten Arrays. Die Trennung beruht auf den Fasern der Einheitstripel, also auf einer nicht konvexen, ganzzahligkeitsnahen Information, und sie ist in der Dominanzkonstante nicht robust. Eine Verletzung durch den Zeugen belegt deshalb nicht, dass Mittelungsmethoden über `3/2` hinauskommen. Für jede Methode, die unter Mittelung echter Arrays stabil ist, bleibt der Zeuge als Hindernis bestehen; das ist durch diesen Durchgang nicht widerlegt und nicht bewiesen.

**Zur konvexen Fassung (Auflage 5).** Nicht gerechnet. Die Bedingung für eine Empfehlung (mit `q` wachsende Verletzung) ist im Maß `C*` nicht erfüllt. Formal ist sie erfüllt, weil kein `c` existiert. Ich empfehle die konvexe Fassung auf dieser Grundlage nicht als nächsten Schritt. Falls sie doch beauftragt wird: Messgröße sollte `C*` sein, nicht `c`, und der Mischungstest aus §12 gehört als erste Kontrolle davor.

## 14. Nicht geprüft

- Satz 3 für `q ≥ 501` außerhalb der drei genannten Werte und für `q = 3, 5, 7`.
- Zeugen außerhalb der Einblock-Familie (mehrere Blöcke, nicht gleichverteilte Reste).
- `C*` für (B)+(F)+(L) exakt: nur obere Schranken im Klassenmodell (`q = 10001, 100001`), für `q = 151, 1001` keine.
- `C_lb` nutzt nur die kürzeste Trägerzeile und Bonferroni zweiter Ordnung; die Lücke zu `C_ub` ist nicht geschlossen.
- Lemma 2 ist hergeleitet und nur für `q = 5` aufgezählt. Die exakt angegebenen 𝒦₂-Lösungen (§9, §11) stützen sich darauf.
- Fusion `q = 7` als drittes Array.
- Gegenlese: steht aus (Claude), keine Selbstabnahme.

## Anhang A: Code der Stufe 0

[`scripts/r1_vier_spalten/stufe0_beispiel.py`](../../scripts/r1_vier_spalten/stufe0_beispiel.py), SHA-256 `589974c20ff153ce99043072c12f8c7c6b1deb1908acc628fffffaeaf238bfc2`. Nur Standardbibliothek, `Fraction`, Python 3.13.18. Aufruf: `python3 scripts/r1_vier_spalten/stufe0_beispiel.py`, 25 s, ein Kern. Zweimal ausgeführt, Ausgabe byte-gleich. Die Projektionen `n_ij`, `n_J` werden aus der Aufzählung gezählt, nicht aus der Formel eingesetzt.

## Anhang B: Unveränderte Ausgabe der Stufe 0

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

## Anhang C: Code und Laufangaben der Stufe 1

Alle Dateien unter [`scripts/r1_vier_spalten/`](../../scripts/r1_vier_spalten/). Python 3.13.18. `einblock.py`, `stufe1_familie.py` und `stufe1_positivkontrolle.py` brauchen nur die Standardbibliothek. `stufe1_zeuge.py` und `stufe1_k2.py` benutzen scipy 1.18.1 (HiGHS) zur Kandidatensuche; jede gemeldete Lösung wird danach exakt nachgerechnet.

| Datei | SHA-256 |
|---|---|
| `einblock.py` | `747b09bacec8e062632461b2b76d9fa5cf54ea4fb21f2331fe7a9a3ba20510eb` |
| `einblock_lp.py` | `2d9a09105b3f202dc1e139cc0cdfd9f1cfa55694eb5c41dfa37a93a9af728216` |
| `stufe1_zeuge.py` | `016b29a25d19ee74c142044cde0c4d3e7a7f4c4a0948ff4a4d129b25654e6688` |
| `stufe1_familie.py` | `502c98145afe1dad25ef4e24d5133e8c9baa5423074ac1618f57f9923c8aa385` |
| `stufe1_k2.py` | `bd6cbd60ea6607263b596b179a2f89a69d267e5ecf69f5ae17555d3f6ec5981b` |
| `stufe1_positivkontrolle.py` | `cd341d71cf4c80a88591f6afdd8ebf3eed1c5cb6bb3ed975c43aad81ce4b9bad` |

| Lauf-ID | Befehl (in `scripts/r1_vier_spalten/`) | Laufzeit | Ausgabe | SHA-256 der Ausgabe |
|---|---|---|---|---|
| `R1-VIER-ZEUGE` | `python3 stufe1_zeuge.py` | 30 s | `stufe1_zeuge.out` | `d989b2c54f89d60d82d171689a9abc6c19fb811891c1beff96cbd5ef6cf51ad2` |
| `R1-VIER-FAMILIE` | `python3 stufe1_familie.py` | 16 s | `stufe1_familie.out` | `c465efce849054d20ae63621fe4b296ac8c4a2b36bd9f7726db802f59ebe1f9d` |
| `R1-VIER-K2` | `python3 stufe1_k2.py` | 125 s | `stufe1_k2.out` | `a1078eddca2909992b95128d062a9a75299c43be99d2741da305b1a96094e5f9` |
| `R1-VIER-POSKONTROLLE` | `python3 stufe1_positivkontrolle.py CA_165_3_7_5.txt 5 CA_470_3_9_7.txt 7` | 3 s | `stufe1_positivkontrolle.out` | `2baaf9cca47588642f6960b9503cce91debd7c6a53c7bb13f625ab316b8c45b0` |

Pflichtfelder nach `AGENTS.md` §2, für alle vier Läufe: Datum 06.12.2026, R1-Runde. Zielzelle `CA(q³ + d; 3, q+2, q)`, fraktional (Zeuge, Familie) bzw. `CA(165; 3, 7, 5)`, `CA(470; 3, 9, 7)` (Positivkontrolle). Modus: exakte Rechnung, kein Suchlauf; Durchsatz und `unc` entfallen. Parameter: `q`-Listen wie in §9–§12; Reihenabbruch 60 Glieder, Nenner `10^45`; einziger Startwert `20261206 + q` (Mischung). Hardware: Intel Xeon 2,10 GHz, 4 Kerne, ein Kern je Lauf. Jeder Lauf zweimal ausgeführt, Ausgabe byte-gleich. Belegart je Lauf: Tabelle in `docs/RUN_LOG.md`.

## Anhang D: Unveränderte Ausgaben der Stufe 1

`stufe1_zeuge.out`:

```
R1-VIER-SPALTEN Stufe 1, Zeuge woertlich
q=151 k=153 M=50 N=3450501 d=7550 d/q^1.5=4.0689 L=[9, 24, 144]
  p=0.79471266 0.20358950 0.00169782  omega=2.6063 16.0883 32.3053  Projektionen<=3 exakt: True
  (U_1) Typ L=9: w(F_J ohne U_r) in [38.571494, 38.571494]  noetig M=50  VERLETZT  Faktor M/w=1.296294
  (U_1) Typ L=24: w(F_J ohne U_r) in [39.491737, 39.491737]  noetig M=50  VERLETZT  Faktor M/w=1.266087
  (U_1) Typ L=144: w(F_J ohne U_r) in [49.926283, 49.926283]  noetig M=50  VERLETZT  Faktor M/w=1.001476
  (B)+(F): C* in [1.2962940675, 1.2962940675]  Breite<1.7e-45  K_1 (C=1): verletzt
  (L) notwendig, Typ L=9: O1..O4 = 0.6590 0.7365 1.3751 0.4613  VERLETZT
  (L) notwendig, Typ L=24: O1..O4 = 0.0870 0.0275 0.0570 0.0191  ok
  (L) notwendig, Typ L=144: O1..O4 = 0.0107 0.0002 0.0002 0.0000  ok
  (F)+(L), g frei (K_2): VERLETZT (exakt, Summenbedingung)
  (B)+(F)+(L) im Klassenmodell: keine Loesung gefunden (HiGHS-Status 2; Gleitkomma, kein Beleg)
q=1001 k=1003 M=127 N=1003130128 d=127127 d/q^1.5=4.0141 L=[23, 62, 372]
  p=0.88390755 0.11426781 0.00182463  omega=9.3561 25.8295 92.8142  Projektionen<=3 exakt: True
  (U_1) Typ L=23: w(F_J ohne U_r) in [63.855785, 63.855785]  noetig M=127  VERLETZT  Faktor M/w=1.988856
  (U_1) Typ L=62: w(F_J ohne U_r) in [65.624914, 65.624914]  noetig M=127  VERLETZT  Faktor M/w=1.935240
  (U_1) Typ L=372: w(F_J ohne U_r) in [81.627188, 81.627188]  noetig M=127  VERLETZT  Faktor M/w=1.555854
  (B)+(F): C* in [1.9888566031, 1.9888566031]  Breite<4.0e-45  K_1 (C=1): verletzt
  (L) notwendig, Typ L=23: O1..O4 = 0.9012 0.9613 1.1159 0.8319  VERLETZT
  (L) notwendig, Typ L=62: O1..O4 = 0.0638 0.0416 0.0522 0.0389  ok
  (L) notwendig, Typ L=372: O1..O4 = 0.0042 0.0001 0.0002 0.0001  ok
  (F)+(L), g frei (K_2): VERLETZT (exakt, Summenbedingung)
  (B)+(F)+(L) im Klassenmodell: keine Loesung gefunden (HiGHS-Status 4; Gleitkomma, kein Beleg)
q=10001 k=10003 M=401 N=1000304040402 d=4010401 d/q^1.5=4.0098 L=[75, 200, 1200]
  p=0.93229013 0.06589713 0.00181273  omega=37.7567 51.9090 312.3341  Projektionen<=3 exakt: True
  (U_1) Typ L=75: w(F_J ohne U_r) in [164.039570, 164.039570]  noetig M=401  VERLETZT  Faktor M/w=2.444532
  (U_1) Typ L=200: w(F_J ohne U_r) in [165.899377, 165.899377]  noetig M=401  VERLETZT  Faktor M/w=2.417127
  (U_1) Typ L=1200: w(F_J ohne U_r) in [181.559269, 181.559269]  noetig M=401  VERLETZT  Faktor M/w=2.208645
  (B)+(F): C* in [2.4445321231, 2.4445321231]  Breite<6.0e-45  K_1 (C=1): verletzt
  (L) notwendig, Typ L=75: O1..O4 = 0.8698 0.8852 0.9236 0.8494  ok
  (L) notwendig, Typ L=200: O1..O4 = 0.0512 0.0444 0.0474 0.0436  ok
  (L) notwendig, Typ L=1200: O1..O4 = 0.0014 0.0002 0.0002 0.0001  ok
  (F)+(L), g frei (K_2): ERFUELLT (exakt), 5 Feinklassen (a,b,t,d,e,e'):
    (0,0,3,0,71,72) (0,2,3,72,0,1) (0,2,74,-35,35,598) (1,1,8,-5,196,197) (2,2,3,598,0,1)
  (B)+(F)+(L) im Klassenmodell: C <= 6.72344406 exakt bestaetigt (122 Klassen, 1813 Variablen); Verhaeltnis zu C*_(B)+(F): 2.750401
q=100001 k=100003 M=1265 N=1000030126801266 d=126501265 d/q^1.5=4.0003 L=[237, 632, 3792]
  p=0.94282116 0.05533771 0.00184111  omega=123.9196 139.0243 1003.0559  Projektionen<=3 exakt: True
  (U_1) Typ L=237: w(F_J ohne U_r) in [481.505031, 481.505031]  noetig M=1265  VERLETZT  Faktor M/w=2.627179
  (U_1) Typ L=632: w(F_J ohne U_r) in [483.351304, 483.351304]  noetig M=1265  VERLETZT  Faktor M/w=2.617144
  (U_1) Typ L=3792: w(F_J ohne U_r) in [498.378697, 498.378697]  noetig M=1265  VERLETZT  Faktor M/w=2.538230
  (B)+(F): C* in [2.6271791948, 2.6271791948]  Breite<6.9e-45  K_1 (C=1): verletzt
  (L) notwendig, Typ L=237: O1..O4 = 0.8857 0.8906 0.9021 0.8793  ok
  (L) notwendig, Typ L=632: O1..O4 = 0.0483 0.0462 0.0471 0.0460  ok
  (L) notwendig, Typ L=3792: O1..O4 = 0.0006 0.0002 0.0002 0.0002  ok
  (F)+(L), g frei (K_2): ERFUELLT (exakt), 8 Feinklassen (a,b,t,d,e,e'):
    (0,0,3,0,233,233) (0,0,236,-233,233,233) (0,1,236,-233,233,629) (0,2,3,0,234,1) (1,1,631,0,0,0) (1,2,3,629,0,1) (2,2,3,3788,0,1) (2,2,3789,0,2,3)
  (B)+(F)+(L) im Klassenmodell: C <= 2.62744191 exakt bestaetigt (299 Klassen, 5755 Variablen); Verhaeltnis zu C*_(B)+(F): 1.000100
Grenzwert (B)+(F): C* -> e = 2.718281...
GESAMT FERTIG
```

`stufe1_familie.out`:

```
R1-VIER-SPALTEN Stufe 1, Familie gegen K_1
Teil A: Zertifikat 'kein Einblock-Mitglied erfuellt (U_1)', jedes reelle M
  q=9: Lg=5 Zertifikat=True (Typ B fuer L_m<Lg mit gamma in ['1'], Typ A sonst)
  q=151: Lg=14 Zertifikat=True (Typ B fuer L_m<Lg mit gamma in ['1'], Typ A sonst)
  q=1001: Lg=33 Zertifikat=True (Typ B fuer L_m<Lg mit gamma in ['1'], Typ A sonst)
  q=10001: Lg=102 Zertifikat=True (Typ B fuer L_m<Lg mit gamma in ['1'], Typ A sonst)
  q=100001: Lg=318 Zertifikat=True (Typ B fuer L_m<Lg mit gamma in ['1'], Typ A sonst)
  alle ungeraden q in [3,499] und 1001, 10001, 100001: 252 Werte, Zertifikat scheitert bei [3, 5, 7]
    q=3: kein gamma fuer L_m=3
    q=5: kein gamma fuer L_m=3
    q=7: kein gamma fuer L_m=3
Teil B: kleinstes C der Familie bei d = q*M, M = ceil(c sqrt q)
  q c M existiert | C_lb (Zertifikat) | C_ub (Mitglied) | (C_ub-1)*c | Mitglied L, p
  q=151: kleinstes ganzes M mit Mitglied = 12 (M/sqrt q = 0.9765)
  151 1 13 ja | 1.552323 | 2.143239 | 1.1432 | L=[13, 37, 76] p=0.990712 0.009229 0.000058
  151 2 25 ja | 1.227013 | 1.323467 | 0.6469 | L=[13, 14, 153] p=0.637962 0.361435 0.000602
  151 4 50 ja | 1.101926 | 1.139217 | 0.5568 | L=[13, 14, 153] p=0.637264 0.361039 0.001695
  151 8 99 ja | 1.049012 | 1.065779 | 0.5262 | L=[13, 14, 153] p=0.635900 0.360267 0.003832
  151 16 197 ja | 1.024032 | 1.032009 | 0.5121 | L=[13, 14, 153] p=0.633190 0.358732 0.008076
  151 40 492 ja | 1.009488 | 1.012575 | 0.5030 | L=[13, 14, 153] p=0.625171 0.354188 0.020639
  151 100 1229 ja | 1.003767 | 1.004996 | 0.4996 | L=[13, 14, 153] p=0.605997 0.343325 0.050676
  q=1001: kleinstes ganzes M mit Mitglied = 31 (M/sqrt q = 0.9798)
  1001 1 32 ja | 1.810586 | 2.478708 | 1.4787 | L=[32, 63, 372] p=0.985121 0.014873 0.000005
  1001 2 64 ja | 1.288404 | 1.400282 | 0.8005 | L=[32, 33, 1003] p=0.333093 0.666873 0.000033
  1001 4 127 ja | 1.127132 | 1.168298 | 0.6731 | L=[32, 33, 1003] p=0.333072 0.666831 0.000096
  1001 8 254 ja | 1.059767 | 1.077617 | 0.6209 | L=[32, 33, 1003] p=0.333030 0.666746 0.000222
  1001 16 507 ja | 1.029064 | 1.037435 | 0.5989 | L=[32, 33, 1003] p=0.332946 0.666578 0.000475
  1001 40 1266 ja | 1.011436 | 1.014662 | 0.5865 | L=[32, 33, 1003] p=0.332694 0.666074 0.001231
  1001 100 3164 ja | 1.004537 | 1.005815 | 0.5815 | L=[32, 33, 1003] p=0.332066 0.664816 0.003117
  q=10001: kleinstes ganzes M mit Mitglied = 99 (M/sqrt q = 0.9900)
  10001 1 101 ja | 1.904950 | 2.637926 | 1.6379 | L=[99, 149, 1200] p=0.967700 0.032296 0.000002
  10001 2 201 ja | 1.313557 | 1.440700 | 0.8814 | L=[101, 102, 10003] p=0.985072 0.014926 0.000001
  10001 4 401 ja | 1.135904 | 1.181095 | 0.7243 | L=[101, 102, 10003] p=0.985070 0.014926 0.000003
  10001 8 801 ja | 1.063706 | 1.083141 | 0.6651 | L=[101, 102, 10003] p=0.985066 0.014926 0.000007
  10001 16 1601 ja | 1.030894 | 1.039937 | 0.6390 | L=[101, 102, 10003] p=0.985058 0.014926 0.000015
  10001 40 4001 ja | 1.012123 | 1.015607 | 0.6242 | L=[101, 102, 10003] p=0.985034 0.014926 0.000039
  10001 100 10001 ja | 1.004814 | 1.006185 | 0.6185 | L=[101, 102, 10003] p=0.984975 0.014925 0.000098
  q=100001: kleinstes ganzes M mit Mitglied = 316 (M/sqrt q = 0.9993)
  100001 1 317 ja | 1.809636 | 2.692643 | 1.6926 | L=[317, 949, 3792] p=0.999853 0.000144 0.000002
  100001 2 633 ja | 1.288734 | 1.455713 | 0.9114 | L=[317, 318, 100003] p=0.767770 0.232229 0.000000
  100001 4 1265 ja | 1.126260 | 1.185746 | 0.7429 | L=[317, 318, 100003] p=0.767770 0.232229 0.000000
  100001 8 2530 ja | 1.059373 | 1.084980 | 0.6798 | L=[317, 318, 100003] p=0.767770 0.232229 0.000000
  100001 16 5060 ja | 1.028822 | 1.040758 | 0.6521 | L=[317, 318, 100003] p=0.767770 0.232229 0.000000
  100001 40 12650 ja | 1.011326 | 1.015914 | 0.6365 | L=[317, 318, 100003] p=0.767769 0.232228 0.000001
  100001 100 31623 ja | 1.004490 | 1.006305 | 0.6305 | L=[317, 318, 100003] p=0.767768 0.232228 0.000003
GESAMT FERTIG
```

`stufe1_k2.out`:

```
R1-VIER-SPALTEN Stufe 1, Kontrolle K_2 an der Einblock-Familie
Selbsttest Feinklassen q=5: 77 Klassen, Abweichungen: 0
q | M_lb (notwendig, exakt) M_lb/sqrt q L_min | M_ub (Mitglied exakt) M_ub/sqrt q | Mitglied
151 | 21 1.7090 13 | 21 1.7090 | L=[13, 14, 104, 143, 153] p=0.693342 0.305964 0.000369 0.000018 0.000305 (10 Feinklassen)
1001 | 51 1.6120 32 | 51 1.6120 | L=[32, 33, 250, 971, 1003] p=0.615101 0.384507 0.000375 0.000000 0.000015 (8 Feinklassen)
10001 | 151 1.5099 101 | 151 1.5099 | L=[101, 5001, 10003] p=0.999999 0.000000 0.000000 (5 Feinklassen)
100001 | 476 1.5052 317 | 477 1.5084 | L=[317, 3804, 100002, 100003] p=0.999989 0.000010 0.000000 0.000000 (10 Feinklassen)
GESAMT FERTIG
```

`stufe1_positivkontrolle.out`:

```
R1-VIER-SPALTEN Stufe 1, Positivkontrolle
Array CA_165_3_7_5.txt sha256=353aa38170ce9be6b38d69c9e1a2c966394be37c7404dc1a767e5dd656e307ae
  N=165 k=7 q=5 d=40 Ueberdeckung t=3: True verschiedene Zeilen: 165
  (B): True (g in {0,1});  (F) fuer alle 5775 Paare (r,J): True
  (L) fuer alle 4620 Tripel (r,j,sigma): Verletzungen=0 kleinste Reserve T-RHS=8/5
  (U_1) fuer alle 5775 Paare (r,J): Verletzungen=0 groesstes m/w=1
  K_1 am Array: ERFUELLT
  Mischung (A + A')/2: Traeger=329 Masse=165 alle Tripelzellen >= 1: True
  Mischung (U_1): Pruefungen=11515 Verletzungen=758 groesstes m/w=unendlich (w=0, m>0)
  -> Mischung verletzt (F) fuer jedes g >= 0: K_1 und K_2 VERLETZT, beide Klassen sind nicht konvex
Array CA_470_3_9_7.txt sha256=323a360956574bbf1c9f2dd3c7ae39f6b31a5469255a6fb51342b3f80469ec39
  N=470 k=9 q=7 d=127 Ueberdeckung t=3: True verschiedene Zeilen: 470
  (B): True (g in {0,1});  (F) fuer alle 39480 Paare (r,J): True
  (L) fuer alle 25380 Tripel (r,j,sigma): Verletzungen=0 kleinste Reserve T-RHS=16/7
  (U_1) fuer alle 39480 Paare (r,J): Verletzungen=0 groesstes m/w=1
  K_1 am Array: ERFUELLT
  Mischung (A + A')/2: Traeger=940 Masse=470 alle Tripelzellen >= 1: True
  Mischung (U_1): Pruefungen=78960 Verletzungen=3220 groesstes m/w=unendlich (w=0, m>0)
  -> Mischung verletzt (F) fuer jedes g >= 0: K_1 und K_2 VERLETZT, beide Klassen sind nicht konvex
GESAMT PASS
```


## HANDOVER

```
HANDOVER
branch: ccr-e37ab9ed-x3kl4g
commit: 8bb2f60 (Stufe 1), 2213a42 (Stufe 0)
target: fraktionaler Zeuge CA(q^3+qM; 3, q+2, q) gegen K_1, K_2; Positivkontrolle CA(165;3,7,5), CA(470;3,9,7)
live_record: keiner (kein Array erzeugt)
run_log:
  R1-VIER-FAMILIE | kein Mitglied erfuellt (U_1), jedes M; (C*-1)c in [0,37; 0,92] | C, Zertifikat exakt
  R1-VIER-K2 | Schwelle M = 21/51/151 exakt, 476-477; c = 1,5-1,7 | exakt
  R1-VIER-POSKONTROLLE | beide Arrays erfuellen (F), (L), (U_1); Mischung verletzt K_1, K_2 | exakt, dual verifiziert
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3; test_verifiers 23/23; git diff origin/main -- geschuetzte Pfade leer; STATUS 3991 Zeichen
files: 10 neu (scripts/r1_vier_spalten: einblock.py, einblock_lp.py, stufe1_{zeuge,familie,k2,positivkontrolle}.{py,out}) / 4 geaendert (docs/fernziel/R1_VIER_SPALTEN_FABLE.md, docs/RUN_LOG.md, docs/ANSAETZE.md, STATUS.md) / geschuetzte Pfade: leer
deviations: Fusion q=7 nicht gerechnet; scipy/HiGHS zur Kandidatensuche in (L), Ergebnisse exakt nachgerechnet; (B)+(F)+(L) nur obere Schranke im Klassenmodell, fuer q=151, 1001 keine; Arrays aus ca-tools nicht ins Repo kopiert; STATUS: "Axiom-Gate oct #70 gemergt" und "Punkte 2-5 los?" gestrichen; origin/main in den Zweig gemergt (Konflikt ANSAETZE R1-RUNDE); Budget: Erstlauf 174 s / Repro 174 s / gesamt 348 s
unverified: Lemma 1, Lemma 2 (nur q=5 aufgezaehlt), O1-O4, Beweisschritte (a)-(d) von Satz 3: Belegart C; Satz 3 ausserhalb der 249 gerechneten q: nicht gezeigt; Grenzwert C* -> e: C; "(C*-1)c ohne Wachstum in q": vier q gerechnet, sonst C
repro: cd scripts/r1_vier_spalten && python3 stufe1_familie.py | sha256sum -> c465efce849054d20ae63621fe4b296ac8c4a2b36bd9f7726db802f59ebe1f9d
decision_question:
  A: VIER-SPALTEN schliessen. Formel: (U_1) M <= w(F_J(r) ohne U_r). Vorhersage: Zeuge bleibt Grenze fuer Mittelungsmethoden. Tabellenwert: C* = 2,63 (q=100001), (C*-1)c <= 0,92.
  B: konvexe Fassung (C) beauftragen. Formel: Stufe-2-Lift, Messgroesse C*. Vorhersage: Familie liegt ab c = 0,65/eps drin. Tabellenwert: C_ub = 1,0159 bei c = 40.
  C: Satz 3 fuer alle q >= 9 beweisen lassen (gamma = 1). Vorhersage: gilt. Tabellenwert: 249 von 249 q.
```
