# p = 11: Rangroute für zyklische Tripel – wo sie endet

22.12.2026 · Fable (Claude Code), Stufe high · Branch `claude/p11-rangroute` · Basis `ce3474b` · Code: [`scripts/fernziel/p11_rangroute/`](../../scripts/fernziel/p11_rangroute/) (`run_all.sh`, `output.txt`, `SHA256SUMS`). **Nicht gegengelesen.** Neuheit nicht geprüft. THEOREMS, RUN_LOG, STATUS und FERNZIEL sind wie beauftragt unverändert.

**Ausgangspunkt.** Nach Nr. 349 hat kein Zweierschnitt eines hypothetischen `(13, 11^t, 14−t)`-Codes (`4 ≤ t ≤ 7`) ein zyklisches Tripel. Satz R ([Fable §6](P11_TRIPELZWANG_FABLE.md)) erzwingt in diesen Netzen viele additive Relationen. Gefragt war, ob sich daraus allein oder zusammen mit der Codestruktur ein zyklisches Tripel erzwingen lässt, mindestens für `t = 6` oder `7`, oder wo die Route endet.

Belegarten: **B** = Beweis im Text (Handbeweis, nicht gegengelesen); **B-r** = Rechnung; **C** = Einschätzung; **Lit.** = bekannte Literatur.

Begriffe und Bezeichnungen (durchgehend `p` prim, `k`-Netz `N` der Ordnung `p`):
- `M` ist die Punkt-Geraden-Inzidenzmatrix (`p²` Zeilen, `kp` Spalten), `W` ihr Spaltenraum in `F_p^{p²}`, `d = rang_p(M)`.
- `V = ker M` ist der Raum der Relationen `(f_1, …, f_k)` mit `Σ_j f_j(c_j(P)) = 0` für alle Punkte `P`. `v = k(p−1) + 1 − d` ist seine Dimension modulo der `k − 1` konstanten Relationen.
- Der **Träger** einer Relation ist die Menge der Klassen mit nichtkonstantem `f_j`. `N` heißt **zyklenfrei**, wenn kein Tripel von Klassen zu `ℤ_p` isotop ist; dann hat jede Relation `≠ 0` einen Träger aus mindestens vier Klassen (Dot K9).
- `k* = (p+3)/2` ist die Klassenzahl, ab der Satz R Relationen erzwingt (`5, 7, 8` für `p = 7, 11, 13`).

---

# Teil 1: Ergebnis und Urteil

**Urteil.** Ein zyklisches Tripel wurde nicht erzwungen, auch nicht für `t = 6` oder `7`. Die Route endet an zwei benennbaren Stellen:

1. **Auf der Ebene eines einzelnen Netzes** ist die hinreichende Aussage aus Fables Folgerung 4 gleichwertig zu „es gibt kein zyklenfreies 8-Netz der Ordnung 11“. Daraus folgt die Eindeutigkeit der projektiven Ebene der Ordnung 11, soweit mir bekannt ein offenes Problem. In einer hypothetischen nichtdesarguesschen Ebene hätten alle 8-Teilnetze Rang `≤ 63`. Jedes Argument, das Zweierschnitte nicht von Teilnetzen einer solchen Ebene unterscheidet, löst also dieses Problem mit oder scheitert (§3).
2. **Mit der Codestruktur** gibt es genau einen Mechanismus der Art von Satz R, der Zweierschnitte koppelt: Die Relationenräume aller Zweierschnitte durch eine gemeinsame Gerade liegen nach Einschränkung in einem Raum der Dimension `(k−2)(p−2)`. Für `t = 6` sind je drei, für `t = 7` je vier dieser Netze dadurch linear gekoppelt (§7). Ein zyklisches Tripel folgt daraus bisher nicht.

Ein Gegenmodell im verlangten Sinn (zyklenfreies Netz der Ordnung 11 mit `≥ 7` Klassen) wurde nicht gefunden; es wäre ein nichtdesarguessches 7-Netz der Ordnung 11, und keines ist bekannt. Gefunden wurde eine Familie zyklenfreier Netze mit `(p−1)/2 = k* − 2` Klassen und `⌊(k−2)²/4⌋` Relationen für jede Primzahl `p ≥ 7` (§5). Bei `p = 11` sind das fünf Klassen; unter den Netzen mit einer Translation ist das vollständig, und keines davon lässt sich zyklenfrei erweitern (§6).

| Nr. | Aussage | Belegart |
|---|---|---|
| 1 | **Satz R⁺.** Für `p ∤ k−1` hat die Form auf `W^⊥/(W ∩ W^⊥)` die Dimension `p² + k − 2d` und die Diskriminante `(−1)^{d−1}(k−1)`. Gleichheit in Satz R verlangt, dass `(−1)^{d−1}(k−1)` ein Quadrat ist. Bei `p = 11` hat jedes 9-Netz Rang `≤ 64`, also `≥ 27` Relationen (statt 26). | B (§1); Probe B-r an allen gerechneten Netzen. Art des Arguments bekannt (Witt; selbstduale Codes von Designs) |
| 2 | **Lemma G.** Für `p ∤ k−1` ist `V` total isotrop: `Σ_j Σ_a f_j(a) g_j(a) = 0` für je zwei Relationen. Folge: `rang_p(M Mᵀ) = 2d − kp`, und `d_k − d_{k−1} ≥ 1`. | B (§2); B-r. Vermutlich bei Peeters, dort nicht nachgelesen |
| 3 | **Komplement-Identität.** Für komplementäre Netze `N, N′` einer affinen Ebene der Ordnung `p` (`2 ≤ k ≤ p−1`): `d(N) − d(N′) = (k − k′)p/2`. | B (§2); Probe B-r an `AG(2, p)`. Lit.: Peeters 1993, Theorem 12 (laut Dot; Volltext hier nicht erreichbar), eigenständig hergeleitet |
| 4 | **Schranke der Netzroute.** „Jedes zyklenfreie 8-Netz der Ordnung 11 hat Rang `≥ 65`“ ⟺ „kein zyklenfreies 8-Netz der Ordnung 11“ ⟹ „jede Ebene der Ordnung 11 ist desarguessch“. In einer hypothetischen nichtdesarguesschen Ebene: `(v_7, v_8, v_9, v_10) = (9 + v_5′, 18 + v_4′, 27, 36)`. | B mit Nr. 350 (§3) |
| 5 | **`t = 6` unter Moorhouse.** Gilt Moorhouses Vermutung, so hat jedes zyklenfreie 9-Netz der Ordnung 11 Rang genau 64, und jedes seiner 126 Viererteilnetze hat genau zwei Relationen (Rang 39). | B, bedingt (§3); Vermutung Lit. (Moorhouse) |
| 6 | **Lemma F.** In einer Relation auf genau vier Klassen eines zyklenfreien Netzes sind 0, 3 oder 4 der `f_j` bijektiv; bei 0 haben alle vier dieselbe Autokorrelation. | B (§4); B-r |
| 7 | **Satz Z.** Für jede Primzahl `p ≥ 7` gibt es ein zyklenfreies Netz `Z(p)` mit `k = (p−1)/2` Klassen und `v ≥ ⌊(k−2)²/4⌋`. Gleichheit für `p ≤ 23`. Es ist ein Teilnetz von Evans/Pott-Netzen (Nr. 347) ohne die Klasse `x`. | B (§5); Gleichheit B-r. Netze Lit. (Evans 1992, Pott 1993) |
| 8 | **Kalibrierung `p = 7`, vollständig.** Jedes 4-Netz der Ordnung 7 hat (zyklische Tripel, `v`) ∈ {(0, 1), (1, 1), (3, 2), (4, 3)}. Zyklenfreie 4-Netze existieren und haben genau eine Relation. Jedes 5-Netz ist desarguessch. | B-r (§6), ein Programm vollständig, zweites an Stichprobe. 5-Netze vermutlich Lit. (Klassifikation der MOLS der Ordnung 7), nicht nachgeschlagen |
| 9 | **`p = 11`, Translationstyp, vollständig.** Zyklenfreie Netze `{y − f(x)}` haben höchstens 5 Klassen: 132 normierte 4-Netze (alle `v = 1`), 44 normierte 5-Netze (alle `v = 2`); das sind genau `Z(11)` und seine Viererteilnetze. Jedes dieser 5-Netze hat genau eine weitere Klasse (`x`, 10 zyklische Tripel). Jedes der 4-Netze hat genau vier weitere Klassen (0, 2, 2, 6 zyklische Tripel). | B-r (§6), ein Programm; Zählungen 3441/2016/788 wie Lazebnik–Thomason 2004 und Dot K11 |
| 10 | **`p = 13`.** Es gibt zyklenfreie 4-Netze mit zwei Relationen (Rang `4p − 5`, Moorhouses Grenze) und zyklenfreie 6-Netze mit vier. Eine Verschärfung von Moorhouse für zyklenfreie Netze gilt also nicht für alle `p`. | B-r (§6) |
| 11 | **Gram-bestimmte Systeme.** Im Code haben nur Familien von Spaltenmengen mit paarweiser Vereinigung `≤ t` eine modulo `p` bestimmte Gram-Matrix. Für `t = 5, 6, 7` erzwingen darunter nur die Zweierschnitte Relationen, für `t = 4` zusätzlich das Paarsystem. | B für Sterne und gleichmäßige Familien (§7), mit Ahlswede–Khachatrian 1997 (Lit.); gemischte Familien C |
| 12 | **Kopplungslemma.** Die Relationenräume der `t − 1` Zweierschnitte durch eine Gerade betten nach Einschränkung auf die `k − 1` gemeinsamen Klassen injektiv in einen Raum der Dimension `(k−2)(p−2)` ein. Bei `p = 11`: abhängig sind je 2 Netze für `t = 4` (Überschuss 9), je 3 für `t = 5, 6` (36, 18), je 4 für `t = 7` (14). | B (§7); Probe B-r an Reed–Solomon-Codes |

## 1. Satz R⁺: die Diskriminante

Sei `b` das Standardskalarprodukt auf `F_p^{p²}` und `Rad = W ∩ W^⊥`. Über `F_p` ist `MᵀM = (J_k − I_k) ⊗ J_p` (Peeters 1993, Lemma 6, laut Dot K12). Für `x ∈ F_p^{kp}` sei `s(x) ∈ F_p^k` der Vektor der Klassensummen.

**Satz R⁺ (B).** Sei `p ∤ k − 1`.
1. `b(Mx, Mx′) = β(s(x), s(x′))` mit `β = J_k − I_k`. Also ist `W/Rad` isometrisch zu `(F_p^k, β)`, `dim Rad = d − k`, und `Rad = {Mx : s(x) = 0}`.
2. `Rad^⊥ = W + W^⊥`, und `Rad^⊥/Rad` ist die orthogonale Summe von `W/Rad` und `W^⊥/Rad`. Insbesondere `dim W^⊥/Rad = p² + k − 2d ≥ 0` (das ist Satz R).
3. Die Diskriminante von `W^⊥/Rad` ist `(−1)^{d−1}(k−1)` modulo Quadraten.
4. Ist `p² + k` gerade und `d = (p² + k)/2`, so ist `(−1)^{d−1}(k−1)` ein Quadrat in `F_p`. Andernfalls gilt `d ≤ (p² + k)/2 − 1`.

*Beweis.* 1 ist die Gram-Identität; `β` ist nicht ausgeartet, weil `det(J_k − I_k) = (−1)^{k−1}(k−1) ≠ 0`. 2: `W + W^⊥ ⊆ Rad^⊥`, und beide haben die Dimension `p² − d + k`. 3: `Rad` ist total isotrop der Dimension `m = d − k`. Nach Witt ist `F_p^{p²} ≅ (Rad^⊥/Rad) ⊥ H^m` mit hyperbolischen Ebenen `H` der Diskriminante `−1`. Die Standardform hat Diskriminante 1, also hat `Rad^⊥/Rad` die Diskriminante `(−1)^m`. Teilen durch `disc(W/Rad) = (−1)^{k−1}(k−1)` gibt `(−1)^{d−1}(k−1)`. 4: Bei Gleichheit ist `W^⊥/Rad = 0` mit Diskriminante 1. □

Das ist das Muster von Bruck–Ryser und von selbstdualen Codes symmetrischer Designs, angewandt auf Netze. Über `F_p` sind Dimension und Diskriminante die einzigen Invarianten einer quadratischen Form; mehr gibt dieser Weg nicht her.

**Folgen bei `p = 11` (B).** Nur `k = 9` ändert sich: `d = 65` verlangte, dass `8` ein Quadrat modulo 11 ist; die Quadrate sind `1, 3, 4, 5, 9`. Also hat jedes 9-Netz der Ordnung 11 Rang `≤ 64` und mindestens 27 Relationen. Für `k = 7` und `k = 11` ist die Bedingung erfüllt (`5` und `1`), für gerades `k` leer.

| `k` | frei | R | R⁺ | erzwungen | Moorhouse zyklenfrei `≥` | Luft |
|---|---|---|---|---|---|---|
| 7 | 71 | 64 | 64 | 7 | 57 | 7 |
| 8 | 81 | 64 | 64 | 17 | 61 | 3 |
| 9 | 91 | 65 | **64** | **27** | 64 | **0** |
| 10 | 101 | 65 | 65 | 36 | 66 | −1 |
| 11 | 111 | 66 | 66 | 45 | 67 | −1 |

Bei `p = 13` verbessert R⁺ die Fälle `k = 7` und `k = 9` um eins, bei `p = 7` keinen (`tabelle.py`).

**Probe (B-r).** `netz.invariants` rechnet an jedem Netz dieses Berichts `dim W^⊥/Rad` und die Quadratklasse der Diskriminante aus und vergleicht mit der Formel: desarguessche Netze für `p = 5, 7, 11, 13` und alle `3 ≤ k ≤ p` (28 Fälle), die Familie `Z(p)` bis `p = 23`, alle Evans/Pott-Netze samt Teilnetzen für `p = 7, 11, 13`, die Zeugen aus Nr. 339 und alle Fünfeck-Schnitte. Kein Widerspruch.

## 2. Isotropie, Zuwachs und Komplement

**Lemma G (B).** Sei `p ∤ k − 1`. Für jede Relation `f` gilt `s_j(f) = Σ_a f_j(a) = 0` für alle `j`, und für je zwei Relationen `f, g` gilt `Σ_j Σ_a f_j(a) g_j(a) = 0`.

*Beweis.* Summiere die Relation über die `p` Punkte einer Geraden der Klasse `i`: `p·f_i + Σ_{j≠i} s_j = 0`, also `Σ_{j≠i} s_j = 0` für jedes `i`. Daraus `s_i = S` für alle `i` und `(k−1)S = 0`, also `S = 0`. Hebe nun `f, g` zu ganzzahligen Vektoren `f̃, g̃`. Dann ist `M f̃ = p·y` und `M g̃ = p·y′` mit ganzzahligen `y, y′`, also `(M f̃)·(M g̃) ≡ 0 (mod p²)`. Über `ℤ` ist `MᵀM = p·I + (J_k − I_k) ⊗ J_p`, also `(M f̃)·(M g̃) = p·(f̃·g̃) + Σ_{i≠j} s_i(f̃) s_j(g̃)`. Die Klassensummen sind durch `p` teilbar, der zweite Term also durch `p²`. Es folgt `f̃·g̃ ≡ 0 (mod p)`. □

**Folgerungen (B).**
1. `rang_p(M Mᵀ) = 2d − kp`. Denn `rang(M Mᵀ) = d − dim(V^⊥ ∩ V)` und `V ⊆ V^⊥` mit `dim V = kp − d`. `M Mᵀ = A + kI` mit der Kollinearitätsmatrix `A` der Punkte; das ist die Größe, für die Peeters p-Ränge von Netzgraphen behandelt.
2. **Überlappung.** Haben zwei Relationen Träger, die sich in genau einer Klasse `j` treffen, so ist `Σ_a f_j(a) g_j(a) = 0`.
3. **Zuwachs.** `d_k − d_{k−1} ≥ 1` für jedes `(k−1)`-Teilnetz. Denn die Relationen von `N_k` modulo denen von `N_{k−1}` betten in die Funktionen auf der letzten Klasse mit Summe null modulo Konstanten ein; dieser Raum hat Dimension `p − 2`. Ein Netz, das in einem `K`-Netz liegt, hat also Rang `≤ R⁺(K) − (K − k)`.

Für die Zweierschnitte bei `p = 11` heißt Folgerung 3: Jedes 8-Teilnetz eines Zweierschnitts für `t ≤ 6` hat Rang `≤ 63` (mindestens 18 Relationen), jedes 7-Teilnetz für `t ≤ 6` Rang `≤ 62` (mindestens 9), jedes 7-Teilnetz für `t = 7` Rang `≤ 63` (mindestens 8).

**Komplement-Identität (B; Lit.: Peeters 1993, Theorem 12 laut Dot).** Seien `N` und `N′` komplementäre Netze einer affinen Ebene der Ordnung `p` mit `k` und `k′ = p + 1 − k` Klassen, `2 ≤ k ≤ p − 1`. Dann `d(N) − d(N′) = (k − k′)·p/2`.

*Beweis.* Je zwei Punkte liegen auf genau einer Geraden der Ebene, also `M Mᵀ + M′M′ᵀ = J + pI ≡ J`. Die Ränge von `M Mᵀ` und `J − M Mᵀ` unterscheiden sich um höchstens 1. Nach Folgerung 1 ist die Differenz `2(d′ − d) + (k − k′)p`, und `k − k′ = 2k − p − 1` ist gerade. Eine gerade Zahl vom Betrag `≤ 1` ist null. □

Für `k = p` gibt dieselbe Rechnung `M Mᵀ ≡ (J_p − I_p) ⊗ J_p` vom Rang `p`, also `d = (p² + p)/2` für jede affine Ebene ohne eine Klasse (bekannt). `komplement.py` prüft Identität und Bausteine an 75 zufälligen Klassenmengen von `AG(2, p)`, `p = 7, 11, 13` (B-r). Für Primzahlordnung sind nur desarguessche Ebenen bekannt; die Probe testet die Rechnung, nicht den allgemeinen Fall.

## 3. Wo die Netzroute endet

**Satz S (B mit Nr. 350).**
1. Die Aussage `S8` = „jedes zyklenfreie 8-Netz der Ordnung 11 hat Rang `≥ 65`“ ist gleichwertig zu „es gibt kein zyklenfreies 8-Netz der Ordnung 11“.
2. Aus `S8` folgt: Jede projektive Ebene der Ordnung 11 ist desarguessch.
3. In einer nichtdesarguesschen affinen Ebene der Ordnung 11 hat jedes `k`-Teilnetz den Rang und die Relationenzahl der folgenden Tabelle; `v_4′, v_5′` sind die Relationenzahlen des komplementären 4- bzw. 5-Netzes.

| `k` | `d_k` | `v_k` | von R⁺ erzwungen |
|---|---|---|---|
| 7 | `62 − v_5′` | `9 + v_5′` | 7 |
| 8 | `63 − v_4′` | `18 + v_4′` | 17 |
| 9 | 64 | 27 | 27 |
| 10 | 65 | 36 | 36 |

*Beweis.* 1: Satz R gibt `≤ 64`. 2: Hätte eine nichtdesarguessche Ebene der Ordnung 11 ein zyklisches Richtungstripel, wäre sie nach Nr. 350 desarguessch. Also sind alle ihre 8-Teilnetze zyklenfrei. 3: Komplement-Identität mit `d_3′ = 3p − 2` (nichtzyklisch), `d_2′ = 2p − 1` und `d_{k′}′ = k′(p−1) + 1 − v_{k′}′`. □

**Lesart.**
- `S8` ist mindestens so stark wie die Eindeutigkeit der Ebene der Ordnung 11. Das gilt ebenso für jede Aussage „kein zyklenfreies `k`-Netz der Ordnung 11“ mit `k ≤ 12`, also für jeden Tripelzwang, der nur ein einzelnes Netz ansieht.
- Das Profil der Tabelle erfüllt alles, was §1 und §2 beweisen: R⁺ mit Gleichheit bei `k = 9, 10`, den Zuwachs 1 von `k = 9` auf `10`, die Isotropie (sie steckt in der Herleitung). Diese Invarianten können eine nichtdesarguessche Ebene nicht ausschließen, also auch kein zyklenfreies 8-Netz (C für „können nicht“; B für die Verträglichkeit).
- Die schwächere Form „nur für 8-Netze, die in einem Zweierschnitt stecken“ braucht eine Eigenschaft, die Zweierschnitte von Teilnetzen einer Ebene trennt. Für `t = 4, 5` gibt es keine: Dort **sind** die Zweierschnitte Teilnetze nichtdesarguesscher Ebenen (Nr. 349). Für `t = 6, 7` (Defekt 3 und 4) ist die Vervollständigung zur Ebene nicht gesichert; Brucks Einbettungssatz greift bei Ordnung 11 nach meiner Erinnerung nur bis Defekt 2 (nicht nachgeschlagen). Die einzige zusätzliche Struktur sind die Nachbarschnitte (§7).

**`t = 6` unter Moorhouse (B, bedingt).** Moorhouses Vermutung `d_k − d_{k−1} ≥ p − k + 1` gibt für ein zyklenfreies Netz `d_k ≥ kp − C(k, 2) + 1`, bei `k = 9` also `≥ 64`. Mit R⁺ ist `d_9 = 64`, und in jeder Kette `N_3 ⊂ N_4 ⊂ … ⊂ N_9` sind alle Zuwächse scharf. Also hat jedes Teilnetz mit `s ≥ 3` Klassen Rang `sp − C(s, 2) + 1`; jedes der 126 Viererteilnetze hat Rang 39 und genau zwei Relationen. Unter Moorhouse wäre `t = 6` damit erledigt, sobald man zeigt: Nicht alle Viererteilnetze eines zyklenfreien 9-Netzes der Ordnung 11 haben zwei Relationen. Dazu §6: Bei `p = 7` (vollständig) und bei `p = 11` im Translationstyp (vollständig) hat jedes zyklenfreie 4-Netz genau eine Relation; bei `p = 13` kommen zwei vor.

## 4. Relationen auf genau vier Klassen

Für `f: F_p → F_p` sei `ν_f(x) = |f^{-1}(x)|` und `ν̂_f(χ) = Σ_a χ(f(a))` für einen nichttrivialen Charakter `χ` von `F_p`.

**Lemma F (B).** Sei `f_1(c_1) + f_2(c_2) + f_3(c_3) + f_4(c_4) = 0` auf einem 4-Netz, alle `f_j` nicht konstant. Dann ist die Zahl der bijektiven `f_j` gleich 0, 3 oder 4. Ist sie 0, so ist `|ν̂_{f_j}(χ)|` für alle vier `j` gleich; gleichwertig haben alle `f_j` dieselbe Autokorrelation `x ↦ #{(a, b) : f_j(a) − f_j(b) = x}`.

*Beweis.* `(c_1, c_2)` durchläuft alle Paare, ebenso `(c_3, c_4)`. Die Verteilung von `f_1(c_1) + f_2(c_2)` über die Punkte ist `ν_1 * ν_2`, die von `−f_3(c_3) − f_4(c_4)` die Spiegelung von `ν_3 * ν_4`. Also `ν̂_1 ν̂_2 = conj(ν̂_3 ν̂_4)`, und ebenso für die beiden anderen Paarungen. `ν̂_j(χ) = 0` gilt genau dann, wenn `f_j` bijektiv ist (Minimalpolynom der `p`-ten Einheitswurzel). Ist `ν̂_1 = 0`, so verschwinden `ν̂_3ν̂_4`, `ν̂_2ν̂_4`, `ν̂_2ν̂_3`, also mindestens zwei weitere. Sind alle vier `≠ 0`, so geben die Beträge der drei Gleichungen `|ν̂_1| = |ν̂_2| = |ν̂_3| = |ν̂_4|`. □

Das ist Dots Häufigkeitsargument (K9) eine Klasse weiter. Bei drei Klassen erzwingt es Bijektionen und damit das zyklische Tripel; bei vier bleibt der Typ „keine Bijektion“ offen. `typen.py` (B-r): Alle Fünfeck-Schnitte und alle Viererteilnetze von `Z(11)`, `Z(13)`, `Z(17)` haben eine Relation mit vier Bijektionen. Der zyklenfreie Zeuge bei `p = 7` hat eine Relation ohne Bijektion. Die zyklenfreien 4-Netze mit `v = 2` bei `p = 13` haben bis auf Skalare 13 Relationen ohne und eine mit vier Bijektionen. Der Fall „genau drei“ kam nicht vor.

## 5. Die Familie Z(p)

Sei `p ≥ 7` prim, `Q` die Menge der Quadrate `≠ 0`, `e ∈ F_p^*` mit `−e ∉ Q` (`e = 1` für `p ≡ 3 (mod 4)`, sonst ein Nichtquadrat). Setze

`S = {(u, 0) : u ∈ Q ∪ {0}} ∪ {(0, w) : w ∈ eQ} ⊂ F_p²`, `λ_g(u, w) = g·u + w/g` für `g ∈ Q`.

`Z(p)` hat die Punkte `(τ, s) ∈ F_p × S` und für jedes `g ∈ Q` die Klasse `c_g = τ + λ_g(s)`.

**Satz Z (B; Gleichheit für `p ≤ 23` B-r).** `Z(p)` ist ein zyklenfreies Netz der Ordnung `p` mit `k = (p−1)/2` Klassen und `v ≥ ⌊(k−2)²/4⌋`. Dasselbe gilt für jede Teilmenge von `Q` als Klassenmenge.

*Beweis.*
- *Netz.* `S` bestimmt die Richtungen `0`, `∞` und `−w/u ∈ −eQ`, also Nichtquadrate. Der Kern von `λ_g − λ_h = (g − h)(u − w/(gh))` hat die Steigung `gh ∈ Q`. Also ist `λ_g − λ_h` auf `S` injektiv, und `(c_g, c_h)` ist auf den `p²` Punkten injektiv.
- *Zyklenfrei.* Mit `x = (λ_g − λ_h)(s)` und `y = c_g` hat das Tripel `(g, h, l)` die Klassen `y`, `y − x`, `y − ψ(x)`. Nach Lemma Q (Fable §2) ist es genau dann zyklisch, wenn `ψ` affin ist, also `λ_g − λ_l = α(λ_g − λ_h)` auf `S` (der Punkt `0 ∈ S` tötet die Konstante). `S` spannt die Ebene auf, also wären `λ_g, λ_h, λ_l` kollinear. Die Punkte `(g, 1/g)` liegen auf dem Kegelschnitt `XY = 1`.
- *Relationen.* Auf `S` ist `uw = 0`, also `λ_g(s)^i = g^i u^i + g^{−i} w^i` für `i ≥ 1`. Für `a ∈ F_p^Q` mit `Σ_g a_g g^i = 0` für alle `|i| ≤ m` ist daher `Σ_g a_g c_g^m = 0` (binomisch nach `τ` entwickeln). Solche `a` bilden einen Raum der Dimension `≥ k − (2m + 1)`. Relationen zu verschiedenem Grad `m` sind unabhängig. Summe über `m ≥ 1`: `⌊(k−2)²/4⌋`. □

| `p` | `k` | zyklische Tripel | Rang | `v` | `⌊(k−2)²/4⌋` | frei | R⁺ |
|---|---|---|---|---|---|---|---|
| 7 | 3 | 0 von 1 | 19 | 0 | 0 | 19 | 25 |
| 11 | 5 | 0 von 10 | 49 | 2 | 2 | 51 | 63 |
| 13 | 6 | 0 von 20 | 69 | 4 | 4 | 73 | 87 |
| 17 | 8 | 0 von 56 | 120 | 9 | 9 | 129 | 148 |
| 19 | 9 | 0 von 84 | 151 | 12 | 12 | 163 | 184 |
| 23 | 11 | 0 von 165 | 223 | 20 | 20 | 243 | 270 |

Zyklizität roh mit zwei Tests je Tripel (Rang `3p − 3`; Zeilenabbildungen bilden eine zyklische Gruppe), `familie_z.py`. Alle Teilnetze mit `s` Klassen haben `v = ⌊(s−2)²/4⌋` (gerechnet bis `p = 19`).

**Einordnung.**
- `Z(p)` ist das Netz der quadratischen Orthomorphismen `θ_{a,b}` (Evans, Pott; Nr. 347) mit `(a, b) = (g, e′/g)`, ohne die Klasse `x`. Die Klasse `x` macht jedes Tripel `(x, g, h)` zyklisch. Die Fünfeck-Schnitte (Nr. 351) sind Viererteilnetze dieser Art; `Z(11)` ist das 5-Netz dazu.
- Zum Vergleich: desarguessch `v = C(k−1, 2)`, Moorhouses Grenze für zyklenfreie Netze `v ≤ k(k−3)/2`, hier `⌊(k−2)²/4⌋`. Die Zahl ist die der Abhängigkeiten von `k` Punkten eines Kegelschnitts in den Graden `1, 2, …`.
- Die Familie endet zwei Klassen unter `k*`. Sie erreicht die Schwelle, ab der Satz R etwas erzwingt, für kein `p`.

## 6. Kalibrierung

**`p = 7`, vollständig (B-r).** `p7_netze.c` durchläuft alle 16 942 080 reduzierten lateinischen Quadrate `L` der Ordnung 7 (bekannte Zahl, vom Programm reproduziert), bestimmt alle Zerlegungen von `L` in sieben Transversalen (das sind alle 4-Netze durch `L`) und zu jedem 4-Netz alle fünften Klassen. Gezählt wird mit Vielfachheit.

| Netze | zyklische Tripel | `v` | Anzahl |
|---|---|---|---|
| 4-Netz | 0 | 1 | 52 920 |
| 4-Netz | 1 | 1 | 282 240 |
| 4-Netz | 3 | 2 | 6 720 |
| 4-Netz | 4 | 3 | 600 |
| 5-Netz | 10 | 6 | 2 400 |

- Zyklenfreie 4-Netze der Ordnung 7 existieren, und jedes hat genau eine Relation (Rang `4p − 4 = 24`). Sie sind nicht vom Translationstyp (dort gibt es bei `p = 7` keine).
- Jedes 5-Netz der Ordnung 7 ist desarguessch. Die Analogie zur hinreichenden Aussage („kein zyklenfreies `k*`-Netz“) ist bei `p = 7` also wahr. Zyklenfreie Netze reichen dort bis `k* − 1 = 4` Klassen.
- Kein 4-Netz hat genau zwei zyklische Tripel (verträglich mit Astras Lemma 1), und jedes 4-Netz hat mindestens eine Relation, obwohl Satz R bei `k = 4` nichts erzwingt.
- Zweites Programm (`p7_probe.py`, eigene Aufzählung, Zyklizität über den Gruppentest): die ersten 20 000 reduzierten Quadrate, 330 Netze, gleiches Histogramm. `ℤ_7` hat 133 Transversalen und 635 Zerlegungen (beides bekannte Zahlen).

**`p = 11`, Translationstyp, vollständig (B-r).** Ein Netz mit den Klassen `y − f(x)`, `f ∈ F`, ist bis auf Isomorphie durch eine Clique normierter Orthomorphismen gegeben; ein Tripel ist genau dann zyklisch, wenn die drei Abbildungen affin kollinear sind (Lemma Q). `translation.py` zählt alle Cliquen und prüft das Kriterium roh gegen die Tripelränge.

| Klassen `k` | Cliquen | mit nichtlinearer Abbildung | zyklenfrei | `v` |
|---|---|---|---|---|
| 3 | 3441 | 3432 | 3432 | 0 |
| 4 | 2016 | 1980 | 132 | 1 |
| 5 | 788 | 704 | 44 | 2 |
| 6 | 126 | 0 | 0 | – |

`erweiterung.py` bestimmt zu jedem der 132 + 44 zyklenfreien Netze **alle** Transversalen und alle weiteren Parallelklassen, ohne Translationsannahme:

| Ausgangsnetz | Transversalen | weitere Klassen | zyklische Tripel danach |
|---|---|---|---|
| jedes der 132 zyklenfreien 4-Netze | 88 | 4 | 0, 2, 2, 6 |
| jedes der 44 zyklenfreien 5-Netze | 33 | 1 | 10 |

- Im Translationstyp ist `Z(11)` alles: Die 44 normierten 5-Netze sind genau die Normierungen von `Z(11)`, die 132 normierten 4-Netze genau die seiner fünf Viererteilnetze (`normierung.py`: Wahl zweier Klassen, des Basispunkts und des Erzeugers der Translation). Jedes zyklenfreie Netz vom Translationstyp mit mindestens vier Klassen ist also `Z(11)` oder ein Viererteilnetz davon.
- Kein zyklenfreies 6-Netz der Ordnung 11 enthält ein zyklenfreies 5-Netz vom Translationstyp. Ein zyklenfreies 5-Netz, das ein Fünfeck-Viererteilnetz enthält, ist vom Typ `Z(11)`.
- Das ist das Netz-Gegenstück zu Nr. 352 (der Fünfeck-Code hat genau eine sechste Spalte).

**Bekannte Netze (B-r, `bekannte.py`).** Je Netz mit Klasse `x`; das y-Netz ist das Netz ohne `x`.

| `p` | Netze | volles Netz: `k`, `d`, `v`, zykl. Tripel | y-Netz: `k`, `v`, zykl. Tripel | größtes zyklenfreies Teilnetz: Klassen, `v` |
|---|---|---|---|---|
| 7 | Evans/Pott (18) | 4, 23, 2, 3 | 3, 0, 0 | 3, `v = 0` |
| 11 | Evans/Pott (250) | 6, 54, 7, 14 | 5, 3, 4 | 3, `v = 0` |
| 11 | Evans/Pott (500) | 6, 55, 6, 12 | 5, 2, 2 | 4, `v = 1` |
| 11 | Evans/Pott (50) | 6, 55, 6, 10 | 5, 2, 0 | 5, `v = 2` |
| 13 | Evans/Pott (252) | 8, 80, 17, 32 | 7, 11, 11 | 4, `v ∈ {1, 2}` |
| 13 | Evans/Pott (168) | 8, 82, 15, 27 | 7, 9, 6 | 4, `v ∈ {1, 2}` |
| 13 | Evans/Pott (84) | 8, 82, 15, 24 | 7, 9, 3 | 6, `v = 4` |
| 13 | Zeuge Nr. 339 | 8, 82, 15, 24 | 7, 9, 3 | 6, `v = 4` |

Gezählt sind inklusionsmaximale Cliquen, keine Isomorphieklassen. Die Fünfeck-Schnitte haben `(k, d, v) = (4, 40, 1)`; die Schnitte der Erweiterung `C_11⁺` haben `(5, 47, 4)` mit 6 und `(5, 45, 6)` mit 10 zyklischen Tripeln.

**Was die Daten sagen (C).**
- Bei `p = 7` und `p = 11` hat jedes bekannte zyklenfreie `k`-Netz genau `⌊(k−2)²/4⌋` Relationen. Wäre das eine Obergrenze, gäbe es bei `p = 11` kein zyklenfreies 7-Netz (6 < 7 erzwungene). Bei `p = 13` ist die Grenze falsch (`v = 2` bei `k = 4`). Als allgemeines Gesetz taugt sie nicht; für `p = 11` ist sie offen.
- Der Abstand zwischen bekannten zyklenfreien Netzen und der Schwelle `k*` ist bei `p = 7` eine Klasse (vollständig) und bei `p = 11, 13` zwei. Zyklenfreie 6-Netze der Ordnung 11 sind weder gefunden noch ausgeschlossen; sie können nicht vom Translationstyp sein.

## 7. Kopplung mit der Codestruktur

Sei `C` ein `(n, p^t, n−t+1)`-Code, `n = p + 2`.

**Gram-bestimmte Systeme (B für Sterne und gleichmäßige Familien; gemischte C).** Der Schluss von Satz R braucht eine Familie `𝓕` von Spaltenmengen, für die alle Schnittzahlen der Indikatoren `[c_A = a]`, `[c_B = b]` modulo `p` feststehen. Das ist genau dann der Fall, wenn `|A ∪ B| ≤ t` für alle `A, B ∈ 𝓕`: Bei `|A ∪ B| < t` ist die Schnittzahl durch `p` teilbar, bei `= t` ist sie 0 oder 1 je nach Verträglichkeit, bei `> t` hängt sie vom Code ab. Dann gilt `rang_p ≤ (p^t + rang G)/2`, und Relationen sind nur erzwungen, wenn die Dimension über `ℚ` größer ist; nötig ist jedenfalls `|𝓕|·p^a > p^t/2` für `a`-Mengen.
- *Sterne* (gemeinsamer Kern der Größe `t − 2s`, Blätter der Größe `s`): `s = 1` sind die Zweierschnitte, `s = 2` das Paarsystem auf Viererschnitten (Fables Zusatz). Genaue Zählung bei `p = 11`, `n = 13`:

| `t` | `s = 1` (Netz, `k = 15 − t`) | `s = 2` | `s = 3` |
|---|---|---|---|
| 4 | 45 | 572 | – |
| 5 | 36 | 0 | – |
| 6 | 27 (R⁺) | 0 | 0 |
| 7 | 17 | 0 | 0 |

- *Andere gleichmäßige Familien:* `a`-Mengen mit paarweisem Schnitt `≥ 2a − t`. Die größten solchen Familien kennt der Satz von Ahlswede–Khachatrian (Lit.). Für `t = 6, 7` erfüllt nur `a = t − 1` die nötige Größe (`tabelle.py`, Teil 4). Dort gibt es zwei Extremalfamilien: den Stern (das Netz) und alle `(t−1)`-Teilmengen einer `t`-Menge; die zweite lebt auf `t` Spalten, also auf ganz `F_p^t`, und sieht den Code nicht.
- *Maximalität:* Eine Menge `B`, die mit allen `I ∪ {j}` eines Netz-Sterns Vereinigung `≤ t` hat, liegt in einem `I ∪ {j}`. Der Stern lässt sich nicht vergrößern.

Folge: Ein Rangschluss dieser Art koppelt für `t = 6, 7` keine zwei Zweierschnitte. Zwei Indikatoren aus Schnitten, deren feste Spaltenmengen sich in zwei Spalten unterscheiden, haben keine feste Schnittzahl.

**Kopplungslemma (B).** Sei `J` eine Menge von `t − 1` Spalten mit festen Werten und `ℓ` die Gerade der `p` Wörter dazu. Sei `C₀` die Menge der übrigen `k − 1 = n − t + 1` Spalten. Für `i ∈ J` sei `N_i` der Zweierschnitt, der `J ∖ {i}` festhält; seine Klassen sind `C₀ ∪ {i}`, und `ℓ` ist eine Gerade der Klasse `i`. Sei `Λ(ℓ)` der Raum der Tupel `(f_j)_{j ∈ C₀}` mit `s(f_j) = 0`, modulo Konstanten, für die `Σ_j f_j(c_j)` auf `ℓ` konstant ist. Dann:
1. `dim Λ(ℓ) = (k − 2)(p − 2)`.
2. Die Einschränkung `V(N_i)/Konstanten → Λ(ℓ)` ist injektiv für jedes `i ∈ J`.
3. Für `i_1, …, i_m ∈ J` mit `Σ_s v(N_{i_s}) > (k−2)(p−2)` gibt es Relationen `f^{(s)}` von `N_{i_s}`, nicht alle null, deren Komponenten auf jeder gemeinsamen Klasse sich zu einer Konstanten addieren. Für `m = 2` heißt das: eine gemeinsame Relation auf den `k − 1` gemeinsamen Klassen, Dimension `≥ v + v′ − (k−2)(p−2)`.

*Beweis.* 1: `(k−1)(p−2)` Dimensionen, und die Bedingung „konstant auf `ℓ`“ sind `p − 2` unabhängige Gleichungen, weil die Summe über `ℓ` schon null ist. 2: Auf `ℓ` ist `c_i` konstant, also liegt das Bild in `Λ(ℓ)` (Summen null nach Lemma G). Liegt eine Relation im Kern, so ist ihr Träger in der einen Klasse `i` enthalten, sie ist also null. 3: Dimensionszählung. □

| `t` | `k` | Relationen je Netz `≥` | `dim Λ(ℓ)` | Netze durch `ℓ` | abhängig ab | Überschuss |
|---|---|---|---|---|---|---|
| 4 | 11 | 45 (genau, §2) | 81 | 3 | 2 | 9 |
| 5 | 10 | 36 | 72 | 4 | 3 | 36 |
| 6 | 9 | 27 | 63 | 5 | 3 | 18 |
| 7 | 8 | 17 | 54 | 6 | 4 | 14 |

- Für `t = 4` teilen je zwei sich kreuzende Zweierschnitte einen mindestens 9-dimensionalen Raum von Relationen auf ihren zehn gemeinsamen Klassen. Für `t = 5` fehlt genau eine Dimension (`72 = 72`).
- Für `t = 6` hilft R⁺ nicht über die Paarschwelle (`54 < 63`), je drei Netze sind gekoppelt. Für `t = 7` fehlen für drei Netze vier Dimensionen (`51 < 54`); mit 18 statt 17 Relationen je Netz, wie in einer Ebene (§3), wären es `54 = 54`.
- Kalibrierung am Reed–Solomon-Code (`kopplung.py`, B-r): In der miquelschen Laguerre-Ebene der Ordnung 11 (12 Spalten) ist der gemeinsame Raum zweier Schnitte 25-dimensional bei 9 erzwungenen und 16 Relationen des ganzen Dreierschnitts; bei Ordnung 7 sind es 9 bei 5 erzwungenen. Bei kürzeren Codes ist nichts erzwungen, gemessen sind 9, 12, 16, 20 für 8 bis 11 Spalten.

**Was das Lemma nicht gibt.** Eine gemeinsame Relation zweier Schnitte ist eine Funktion `H = Σ_{j ∈ C₀} h_j(c_j)` auf dem Dreierschnitt, die auf dem einen Schnitt nur von `c_{i′}`, auf dem anderen nur von `c_i` abhängt. Ein zyklisches Tripel entstünde aus einer Relation des ganzen Dreierschnitts auf genau vier Spalten (Astra, Satz 4). Dazwischen liegt der Schritt von „zwei Schichten“ zu „alle Schichten“ und von „Träger beliebig“ zu „Träger vier“. Beides ist offen.

## 8. Was das für die Frage heißt

**`t = 7`.** Satz R erzwingt 17 Relationen je Zweierschnitt, 8 je 7-Teilnetz. Die Netzroute allein kann nicht schließen, ohne die Ebene der Ordnung 11 mitzuerledigen (§3). Die Kopplung setzt erst bei vier Schnitten durch eine Gerade ein (§7).

**`t = 6`.** R⁺ erzwingt 27 Relationen je Zweierschnitt, 18 je 8-Teilnetz, 9 je 7-Teilnetz. Unter Moorhouse ist jedes Viererteilnetz scharf (Rang 39). Die Kopplung setzt bei drei Schnitten ein.

**Gegenmodell.** Es gibt keines mit `≥ 7` Klassen. Die bekannte Welt zyklenfreier Netze der Ordnung 11 endet bei fünf Klassen und zwei Relationen und lässt sich nicht fortsetzen. Für allgemeines `p` reicht `Z(p)` bis `k* − 2`.

**Was nicht gezeigt ist.**
- Kein Tripelzwang, für kein `t`.
- Zyklenfreie Netze der Ordnung 11 ohne Translation sind nicht klassifiziert, auch nicht mit vier Klassen. Ob ein zyklenfreies 4-Netz der Ordnung 11 zwei Relationen haben kann, ist offen.
- Die Aussage „R⁺, Isotropie und Komplement können kein zyklenfreies 8-Netz ausschließen“ ist eine Einschätzung; bewiesen ist nur die Verträglichkeit mit dem Profil aus §3.
- Peeters' Memorandum wurde nicht gelesen (Host nicht erreichbar). Was davon dort steht, insbesondere Lemma G, R⁺ und die Identität, ist ungeprüft. Moorhouses Arbeiten wurden nur über die Angaben im Repo benutzt.
- `p = 7`: Die vollständige Aufzählung beruht auf einem Programm; das zweite deckt 20 000 von 16,9 Millionen Quadraten ab.

---

# Teil 2: Drei weiterführende Punkte

| Nr. | Punkt | Art | Abbruchkriterium |
|---|---|---|---|
| 1 | **Kopplung ausreizen.** Für `t = 4` (Laguerre-Ebene der Ordnung 11) teilen je zwei sich kreuzende abgeleitete Netze mindestens 9 Relationen. Zu klären: Was ist der gemeinsame Raum in der miquelschen Ebene über die 16 globalen Relationen hinaus (gemessen 25), und folgt aus „gemeinsam für alle Paare“ eine Relation des ganzen Dreierschnitts? Dann dieselbe Frage für drei Schnitte bei `t = 6`. Messung zuerst an den vorhandenen nichtlinearen Codes (`C_11⁺`, Fünfeck-Code) und an Laguerre-Ebenen der Ordnung 7 und 9. | Theorie mit kleiner Rechnung | Gemeinsame Räume in einem nichtlinearen Code ohne jede globale Relation: als Grenze melden |
| 2 | **Zyklenfreie 4-Netze der Ordnung 11 mit zwei Relationen.** Unter Moorhouse hängt `t = 6` daran (§3). Lemma F schränkt die Relationen ein (keine Bijektion, gleiche Autokorrelation, oder vier Bijektionen). Suche nach 4-Netzen mit einer Relation `c_1 + c_2 + c_3 + c_4 = 0` und einer zweiten ohne Bijektion; Kalibrierung an `p = 13`, wo es sie gibt, und an `p = 7`, wo es sie nicht gibt. Gleichzeitig: zyklenfreie 6-Netze der Ordnung 11 ohne Translation, ausgehend von den zwei Erweiterungen mit zwei zyklischen Tripeln aus §6. | Rechnung | Fund bei `p = 11`: Reduktion für `t = 6` in dieser Form aufgeben |
| 3 | **Gegenlese und Literatur.** R⁺, Lemma G, Komplement-Identität, Lemma F, Satz Z und das Kopplungslemma prüfen. Peeters 1993/1995 im Volltext: Stehen Lemma G und R⁺ dort, und deckt Theorem 12 die Identität in dieser Form? Moorhouse (Ranks of Nets) auf den Fall `k = 4` ohne zyklisches Tripel. Die p = 7-Aufzählung mit einem zweiten vollständigen Programm oder gegen Egan–Wanless (MOLS der Ordnung 7). | Gegenlese, ein anderes Modell | Fehler in §1–§3 oder Fundstelle |

# Reproduktion

```
cd scripts/fernziel/p11_rangroute && sha256sum -c SHA256SUMS
./run_all.sh | diff - output.txt        # rund 13 min auf 4 Kernen
```

Lauf-ID `P11-RANGROUTE`. Zielzelle: keine; gerechnet wurde an Netzen der Ordnungen 5 bis 23 und an Reed–Solomon-Codes. Hardware: Container, 4 Kerne (gcc 13.3 `-O2`, Python 3 mit numpy 2.5.3). Kein Seed außer in `komplement.py` (fest `20261222`) und der Stichprobe in `translation.py` (fest 1). Durchsatz (`moves/sec`) entfällt: vollständige Aufzählungen; `p7_netze` verarbeitet 16 942 080 Quadrate in rund 12 Kernminuten. Der Abschlusslauf dauerte 13 min; ein zweiter voller Lauf (`./run_all.sh | diff - output.txt`) war bytegleich.

# HANDOVER

```
branch: claude/p11-rangroute
commit: siehe PR
target: Tripelzwang ueber Rang/Relationen im hypothetischen (13, 11^t, 14-t)-Code, t = 6, 7
ergebnis: kein Tripelzwang. Netzroute: "zyklenfreies 8-Netz hat Rang >= 65" <=> kein zyklenfreies
  8-Netz => Ebene der Ordnung 11 eindeutig; in hypothetischer Ebene Rang(8-Teilnetz) <= 63.
  Neu: Satz R+ (9-Netze Rang <= 64, 27 Relationen; t = 6 unter Moorhouse ohne Luft), Lemma G
  (V isotrop, rang(MM^T) = 2d - kp), Komplement-Identitaet, Lemma F, Familie Z(p) (zyklenfrei,
  (p-1)/2 Klassen, floor((k-2)^2/4) Relationen), Kopplungslemma (t = 6: je 3, t = 7: je 4 Schnitte
  durch eine Gerade abhaengig). p = 7 vollstaendig: zyklenfrei nur bis 4 Klassen, 5-Netze
  desarguessch. p = 11 Translationstyp vollstaendig: zyklenfrei = Z(11) (5 Klassen), nicht erweiterbar
live_record: keiner
run_log (letzte 3, unveraendert): P11-TRIPELZWANG | T4-SAT-BUDGET | LITWACHE-P11-ELATION
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers.py 23/23;
  git diff main -- verifiers/ leer; kein Array unter results/
files: 19 neu (dieses Dokument; scripts/fernziel/p11_rangroute/: 16 Dateien laut SHA256SUMS,
  SHA256SUMS, .gitignore) / 0 geaendert / geschuetzte Pfade: leer
deviations: THEOREMS/RUN_LOG/STATUS/FERNZIEL/ANSAETZE nicht geaendert (Auftrag, entgegen AGENTS.md 2);
  Peeters nicht gelesen (Host nicht erreichbar); keine Suche nach Netzen ohne Translation bei p = 11;
  Budget: Erstlaeufe ca. 35 min (davon ein abgebrochener Gesamtlauf), Abschlusslauf 13 min,
  Repro 1 x 13 min (bytegleich)
unverified: Satz R+, Lemma G, Komplement-Identitaet, Satz S, Lemma F, Satz Z, Kopplungslemma:
  Handbeweise, nicht gegengelesen; p = 7 vollstaendig nur ein Programm; Translationstyp und
  Erweiterungen p = 11 ein Programm; gemischte Gram-Systeme und "Invarianten schliessen Ebene nicht
  aus" Einschaetzung (C); Neuheit offen (R+ und Lemma G vermutlich bekannt)
repro: cd scripts/fernziel/p11_rangroute && sha256sum -c SHA256SUMS && ./run_all.sh | diff - output.txt
  (output.txt SHA-256 2120ff6d356d1ad911e6529ed0f9c48dbb66d387cf45cfe1d70a7f2a9e4b5913)
decision_question: Punkt 1 (Kopplung, Theorie mit Messung an nichtlinearen Codes) vor Punkt 2
  (4-Netze mit zwei Relationen bei p = 11, Rechnung)? Formel/Vorhersage/Tabellenwert: entfaellt
  (keine CA-Zelle)
```
