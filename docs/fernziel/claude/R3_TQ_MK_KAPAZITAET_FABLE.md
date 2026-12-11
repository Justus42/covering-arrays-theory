> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 05:50
> - Batch: Auftrag claude:msgbatch_01WVKqaJ2VKNo93hLDSqBVDR, abgegeben 11.12.2026, 00:03, fertig 11.12.2026, 00:09
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 77.676 · Ausgabe 60.980 (davon Denken 51.321)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,53 US-$ (Eingabe 77.676 × 4 $/M, Ausgabe inkl. Denken 60.980 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Gegenlese MK1–MK3 und Kapazitätsfrage im Isolationszweig (W)

**Ergebnis.**
- **Teilfrage 1:** MK1 (mit §1.1, §1.2), MK2a/b, die Konstanten in §3/§3.1, MK3, der Ausschluss `h_R = 1` und die Kantenschranke sind korrekt. Ich habe keinen Fehler gefunden, nur Präzisierungen.
- **Teilfrage 2:** Eine Kapazitätsschranke `Σ Y_F = o(qE)` gibt es auf dem Kantenweg nicht. `Σ_F Y_F` ist unter `K = 0` keine freie Größe, sondern durch eine exakte Identität festgelegt (Lemma Y). Jede Kantenzählung über Geraden, 4-Würfel oder 5-Würfel hat Bedarf und Kapazität in derselben Ordnung in `q`. Die Abbruchregel greift.
- **Beifang (neu, nur Konstanten):** Eine zweiseitige Fassung von MK2b (Lemma MK2c) hebt die Konstante bei schwankenden Größen von `5+√17 ≈ 9,12` auf `6+2√7 ≈ 11,29`. Dazu: `K = 0` erzwingt `d < q^{q−1}`, und Arrays mit `K = 0` gibt es höchstens für `q ≥ 22`.
- **Teilfrage 3:** Ein globaler Prüfstein mit `q ≤ 6` ist unter `K = 0` leer. Ich schlage ein lokales Sternmodell vor (§3).

Alles ist Handrechnung in einem Durchgang, kein Code. Die neuen Aussagen in §2 sind nicht gegengelesen.

## 1. Gegenlese

| Stelle | Urteil | Anmerkung |
|---|---|---|
| MK1, MK1.2 | bestätigt (Beweis) | Die Schicht `j = β` von `R_A` ist ein `(|A|+1)`-Würfel. Sein Überschuss ist die Summe über eine Partition in parallele 2-Flächen, also mindestens jeder einzelne Summand. Bei `|A| = 1` gilt Gleichheit. |
| §1.1 Ausnahmenzählung | bestätigt (Beweis) | Kapazität `D(ℓ)(m−1) ≤ q−1` folgt für leere und belegte Geraden aus Typ ≤ 2. Ausnahmepaare `≤ q·binom(Dmax−1,2)`, Anteil `O(1/(ε²q))`. Die Summenform `q(2q−Dmax)(m−1)/2` stimmt. |
| §1.2 Vierwürfelmoment | bestätigt (Beweis) | Bei `h_R = 1` ist `e_R = m−1 < 2(m−1)`, also ist `(c,d)` Ausnahmepaar von `F`. Daraus `Σh² ≥ 2Σh − Σ_{h=1}h`. |
| MK2a | bestätigt (Beweis) | Tragend: das Bild `x` eines Punkts `p` mit `D_p(j) = 1` hat Typ genau 1. Eine weitere belegte Richtung `k` macht die `{j,k}`-Fläche durch `x` schwer, und sie enthält die `j`-Gerade von `p`. Injektivität in `G` über Geradeneinfachheit, zwischen verschiedenen `G` über Typ 1. |
| MK2b | bestätigt (Beweis) | `e_G + r_G = 2e_G + 1 − b_G`. Partnersumme `≥ q(m−1) − U`, Partnerzahl `≥ q − U`. Linke Seite `≥ q(2m−1) − 3U`. |
| §3, `K = 0` | bestätigt (Beweis) | `K = 0` gibt Geradeneinfachheit, `t ≤ 2`, `U = b = θ = B = 0`. Quadratik `2m² − 5qm + q² + q ≥ 0`, `2/α = 5+√17`. Exakt: `d ≥ (q−1)q^q/(m_max·J − q² − q + 1)`. |
| §3.1 einheitlich | bestätigt (Beweis) | Schubfach: `q` Partner auf `q−m` Geraden, also `3(2m−1) ≤ q−1`. |
| MK3 | bestätigt (Beweis) | Schärfer gilt eine Gleichung, siehe Lemma Y. |
| Kantenschranke | bestätigt (Beweis) | `F ∩ H = {x}`. `F → H` verlangt die belegten Richtungen `{c,d}` an `x`, `H → F` verlangt `{i,j}`. Bei Typ 2 geht nur eines. Also `Σ_F Y_F ≤ 3Σ_R h_R²`. |
| Ausschluss `h_R = 1` | bestätigt (Beweis) | Nur in der einheitlichen Klasse, weil Schichtüberschüsse Vielfache von `m−1` sein müssen. Der Mittelpunkt `z` ist leer, und alle vier Geraden durch `z` in `R` sind leer. |

**Präzisierungen (Beweis).**
- **`K = 0` und `D ≤ 2`.** Das Schubfachargument aus §3.1 braucht keine einheitliche Größe für die Aussage: jede schwere Fläche hat eine leere Gerade mit `D ≥ 3`. Die Annahme „`D ≤ 2` punktweise“ ist unter `K = 0` also nicht nur unbewiesen, sondern falsch. Das passt zu Satz L.
- **MK2b bei kleinem `q`.** Für `m = 2` lautet die Bedingung `(q−1)(q−8) ≥ 0`. Schon MK2b schließt `K = 0` für `q ≤ 7` aus. Das betrifft Prüfstein 2 aus meiner H2-Antwort: „min `d` unter `K = 0`“ ist bei `q = 3, 4` unerfüllbar.

## 2. Kapazität

Durchweg gilt `K = 0`. Für eine schwere Fläche `F = {i,j}` mit `m = m_F` heißt **Außenblock** die Menge der `(q−m)²` Zellen von `F`, deren `i`- und `j`-Gerade leer sind. `hv(x)` ist die Zahl schwerer Flächen durch `x`, `hf(Q)` die Zahl schwerer Flächen im 3-Würfel `Q`.

### 2.1 Lemma Y: MK3 ist eine Gleichung

**Status: Beweis (neu, nicht gegengelesen).**

1. Für jede schwere `F` gilt `Y_F = (q−m)m + Σ_c e_{F+L_c} + n₀(F)`, mit `n₀(F)` der Zahl der Typ-0-Punkte in `F`.
2. Für jeden Typ-2-Punkt `x` mit eigener Fläche `H` gilt: Jede andere schwere Fläche durch `x` hat ein zu `H` disjunktes Richtungspaar, und `x` liegt in ihrem Außenblock. Also `Σ_F Y_F = Σ_{t(x)=2} (hv(x) − 1)`.
3. Summiert:

   `Σ_{t(x)=2} (hv(x) − 1) = Σ_{F schwer} m_F(q−m_F) + Σ_Q e_Q·hf(Q) + Σ_{t(x)=0} hv(x)`.

4. Geradenform: `Σ_F Y_F = ½·Σ_{ℓ leer} D(ℓ)·n₂(ℓ)` mit `n₂(ℓ) = 1 + Σ_{G⊃ℓ} e_G + n₀(ℓ)`.

**Beweis.**
1. Die Rechnung aus MK3 ist exakt. `U = 0` legt den ganzen Partnerüberschuss auf leere Zeilen. Typ-0-Punkte von `F` liegen im Außenblock.
2. Teilt eine schwere `F′ ≠ H` durch `x` genau eine Richtung `c` mit `H`, so enthält sie den `S`-Punkt auf der `c`-Geraden von `x`. Das ist eine Kirsche mit `H`.
3. Jede schwere `F` liegt in genau `q` 3-Würfeln `F + L_c`.
4. Jede fremde schwere Fläche durch `x` enthält genau zwei leere Geraden durch `x`. ∎

**Folge.** Unter `K = 0` ist `Σ Y_F ≥ (q − m_max)·E`, unabhängig von `d`. Eine Kapazitätsschranke `o(qE)` wäre deshalb kein Fenstersatz, sondern der Satz „es gibt kein Array mit `K = 0`“. Und sie müsste die rechte Seite von 3 von oben beschränken, also die mittlere Zahl fremder schwerer Flächen durch Typ-2-Punkte.

Bei einheitlichem `m = εq` ist `N₂ = V = m·E`. Die mittlere Fremdlast eines Typ-2-Punkts ist nach Lemma Y mindestens `[(q−m)m + q(m−1)]/(m(m−1)) ≈ 2/ε − 1`. Das ist eine Konstante.

### 2.2 Drei Kantenzählungen, alle ohne Faktor `q`

**(a) Über Geraden (Gitter dritter Flächen). Status: Beweis.** Aus `n₁(ℓ) ≥ Σ_G m_G` und `n₀ + n₁ + n₂ = q` folgt `2n₂(ℓ) ≤ q + 1 − D(ℓ)`. Mit Lemma Y.4 und `Σ_ℓ D(ℓ) = Σ_F 2(q−m_F)`:

`Σ_F Y_F ≤ ¼·Σ_ℓ D(ℓ)(q+1−D(ℓ)) ≤ (q/2)·Σ_F (q−m_F) ≤ q²H_F/2`.

Bei `m = εq` ist das `qE/(2ε)`. Der Bedarf ist `(2−ε)qE`. Der Quotient Bedarf/Kapazität ist etwa `4ε`. Ausgeschrieben je Fläche ist das wieder MK2b. Die Zählung über gemeinsame leere Geraden gibt also dieselbe Konstante, nichts Neues.

**(b) Über 4-Würfel. Status: Beweis.**
- Kapazität: `3·Σ_{h_R≥2} h_R²`. Bei festem `Σ h_R = H_F·binom(q,2)/6` ist sie am kleinsten, wenn alle `h_R = 2` sind, und beträgt dann `H_F·binom(q,2) ≈ H_F q²/2`.
- Bedarf: `H_F·(2ε−ε²)q²`. Der Quotient ist `2(2ε−ε²) ≤ 0,65` im zulässigen Bereich `ε ≤ 0,177`.
- Nach §1.1 haben ohnehin fast alle 4-Würfel um eine schwere Fläche `h_R ≥ 2`. `Σ h_R²` ist von oben durch nichts in der Lesebasis beschränkt.
- Eine schärfere Kantenzahl je `h = 2`-Würfel (unter 12) würde nur die Konstante verschieben. Kollision bräuchte weniger als `24(2ε−ε²) ≤ 7,8` Kanten je solchem Würfel, und auch das schlösse nur einen Bereich von `ε` aus.

**(c) Über 5-Würfel. Status: Skizze (Größenordnungen).** Jede Kante liegt in `q−2` 5-Würfeln. Bei `d = c·q^{q−2}`:
- Bedarf je 5-Würfel im Mittel: etwa `60c(2−ε)` Kanten.
- Schwere Flächen je Orientierung im Mittel: `c/ε`.
- Kapazität je 5-Würfel: bis zu `O(h_T²)` Paare gegenüberliegender schwerer Flächen im selben 4-Teilwürfel.

Beides ist `Θ(1)` je 5-Würfel. Bei unabhängiger Lage wären es `O(1/q)` Kanten. Das erzwingt Korrelation, verbietet aber nichts. Es ist dasselbe Muster wie bei den Außenzonen in SATZ_E §6.

**(d) Punktweise. Status: Beweis.** An einem Typ-2-Punkt erlaubt MK2a auf jeder der `q` freien Geraden bis zu `(q−1)/(2m−1)` schwere Flächen. Die lokale Kapazität für `hv(x) − 1` ist also etwa `q/(4ε)`, der Bedarf im Mittel `2/ε − 1`. Der Faktor `q` steht auf der falschen Seite.

### 2.3 Lemma MK2c: zweiseitige Außenblockbilanz

Das ist die einzige Verschärfung, die ich aus der gleichzeitigen Betrachtung beider Orientierungen gewonnen habe.

**Status: Beweis (neu, nicht gegengelesen).** Unter `K = 0` gilt für jede schwere `F` mit `m = m_F`:

`(q−m)(q−2m) ≥ 3·Σ_c e_{F+L_c} + P_i + P_j + 2n₀(F) ≥ q(3m−1)`.

Dabei ist `P_i` die Zahl schwerer Partner der Orientierung `{i,c}`, `P_j` entsprechend für `{j,c}`.

**Beweis.**
1. Die Zellen von `F` zerfallen so: `m` Punkte von `S`, `m²−m` Gitterzellen vom Typ 2, `2m(q−m)` Streifenzellen vom Typ genau 1, und der Außenblock.
2. Im Außenblock liegen genau die `Y_F` fremden Typ-2-Punkte und die `n₀(F)` Typ-0-Punkte. Der Rest hat Typ 1.
3. Jeder schwere `i`-Partner `G = ℓ + L_c` projiziert seine `m_G` Punkte längs `c` auf Typ-1-Zellen der leeren Zeile `ℓ` (MK2a mit `r_G = m_G`). Diese Zellen liegen im Außenblock. Dasselbe gilt für jeden schweren `j`-Partner `G′` und seine Spalte.
4. **Zeilen- und Spaltenmarken sind verschieden.** Fällt eine Marke von `G = {i,c}` mit einer von `G′ = {j,c′}` zusammen, so ist `c = c′`, und beide Marken kommen vom selben Punkt `p`. Dann liegt `p` in den schweren Flächen `G` und `G′` mit gemeinsamer Richtung `c`. Das ist eine Kirsche.
5. Also `n₁(Außenblock) ≥ Σ_{i-Partner} m_G + Σ_{j-Partner} m_{G′} = 2·Σ_c e_{F+L_c} + P_i + P_j`. Beide Partnerüberschüsse summieren sich je `c` zu `e_{F+L_c}`.
6. Einsetzen in `(q−m)² = n₀ + n₁ + Y_F` mit Lemma Y.1. Zuletzt `e_{F+L_c} ≥ m−1` und `P_i, P_j ≥ q`. ∎

**Folgen (Beweis, bedingt durch `K = 0`).**
- `2m² − 6qm + q² + q ≥ 0`, also `m ≤ (3q − √(7q²−2q))/2 = ((3−√7)/2)·q + O(1) ≈ 0,1771·q`.
- `d ≥ (6 + 2√7 − o(1))·q^{q−2} ≈ 11,2915·q^{q−2}` für jedes Array mit `K = 0`, auch bei schwankenden Größen. Vorher `9,1231`.
- Bei einheitlicher Größe bleibt es bei `m ≤ (q+2)/6` und der Konstante 12, weil `1/6 < 0,1771`.

**Nebenbefund. Status: Beweis (neu, nicht gegengelesen).**
- An jedem `S`-Punkt sind die schweren Orientierungen paarweise disjunkt, also höchstens `n/2` Stück. Summiert: `Jd + H_F = Σ_{F schwer} m_F ≤ (q+2)(B+d)/2`. Daraus **`d < q^{q−1}`** unter `K = 0`.
- Zusammen mit `d ≥ (q−1)q^q/(m_max·J − q² − q + 1)` folgt `m_max·J > 2q² − 1`, also `m_max ≥ 4` für `q ≥ 10`.
- MK2c erlaubt `m = 2` erst ab `q ≥ 11`, `m = 3` ab `q ≥ 16`, `m = 4` ab `q ≥ 22`. Für `q ≤ 9` scheitert schon `m = 2`.
- Also: **Arrays mit `K = 0` gibt es höchstens für `q ≥ 22`.** Das ist ein endlicher Befund, keine Aussage über große `q`.

### 2.4 Abbruch und genaue Stelle

**Status der Zielaussage „Kapazitätsschranke kollidiert mit MK3“:** auf dem Kantenweg **widerlegt als Hebel**. Die Aussage „Zweig (W) ist leer“ selbst ist weder bewiesen noch widerlegt.

**Die Stelle.** MK2a/b/c, MK3 und alle Zählungen aus §2.2 haben nach Normierung die Form „Bedarf(ε) ≤ Kapazität(ε)“, mit Quotient `Θ(ε)` und ohne Abhängigkeit von `q`.
- Sie schließen `ε > 0,1771` aus. Für kleine `ε` wächst der Spielraum.
- Ein reines Zählkonto erfüllt für jedes feste `ε ≤ 0,177` alle diese Bedingungen gleichzeitig. Je Fläche sind `(2ε−ε²)q²` fremde Typ-2-Zellen und `2εq²` Marken in `(1−ε)²q²` Außenblockzellen unterzubringen. Das ist kein Zeuge, nur der Grund, warum Zählen nicht kollidiert.
- **Status: Skizze.** Ich habe das für die Zählungen (a) bis (d) gerechnet, nicht für jede denkbare Inzidenzzählung bewiesen.

**Was fehlt, in einem Satz:** eine obere Schranke für die mittlere Fremdlast der Typ-2-Punkte unter `2q/m − 1`, also ein Gesetz, das von der lokalen Kapazität `q/(4ε)` einen Faktor der Ordnung `q` wegnimmt. Nach Lemma Y.3 ist das gleichwertig zu einer oberen Schranke für `Σ_Q e_Q·hf(Q)`. Die Lesebasis kennt dafür nur untere Schranken.

**Rückweg `K = 0 → K = o(qE)`:** nicht begonnen, weil Schritt 2 keinen Widerspruch liefert. MK2c hat dieselben Fehlergrößen `U, b, θ, B` wie MK2b.

**Nicht geprüft:** ob ein Objekt mit `K = 0` für irgendein `q ≥ 22` existiert. Ich habe weder eines gebaut noch eines ausgeschlossen.

## 3. Prüfstein

Ein globaler Test mit `q ≤ 6` ist unter `K = 0` leer (§2.3). Ein echter globaler Test bräuchte `q ≥ 22` und ist nicht rechenbar. Rechenbar ist der **Stern einer schweren Fläche**: `F` mit ihren `q` Nachbarwürfeln enthält alle `n` Geraden durch jede Zelle von `F`, also deren vollen Typ.

**Stufe 1, Bitmodell `B(q,m)`** mit `q³` Variablen `o_c(x)` („`c`-Gerade durch `x ∈ F` belegt“). `P` ist eine Teilpermutation der Größe `m`, `r_c(β)` und `s_c(α)` sind Zeilen- und Spaltensummen von `o_c`.
1. `o_c(p) = 1` für `p ∈ P`. Zeilen und Spalten durch `P` haben `r_c = s_c = 1`.
2. Typ: für `x ∉ P` ist [Zeile belegt] + [Spalte belegt] + `Σ_c o_c(x) ≤ 2`.
3. `r_c(β) ≥ 1`, `s_c(α) ≥ 1`, `Σ_x o_c(x) ≥ q + m − 1` für jedes `c`.
4. Kirschenfreiheit:
   - Ist `o_c(x) = 1`, so nicht zugleich `r_c ≥ 2` und `s_c ≥ 2` an `x`.
   - Ist `o_c(x) = o_d(x) = 1`, so sind `r_c, s_c, r_d, s_d` an `x` alle 1.
   - Ist `r_c(β) ≥ 2`, so haben alle Zellen der Zeile mit `o_c = 1` Typ 1. Für Spalten entsprechend.

**Vorhersage aus MK2c:** `B(q,2)` ist UNSAT für `q ≤ 10`; MK2b allein verbietet nur `q ≤ 7`. Ein SAT bei `q = 8, 9, 10` widerlegt MK2c. `B(11,2)` erwarte ich SAT: meine Handzählung geht mit `44 + 29 + 8 = 81` Zellen genau auf, eine Belegung habe ich nicht angegeben (Vermutung).

**Stufe 2, Sternmodell `St(q,m)`:**
- `q` Mengen `S_c ⊆ [q]³`, alle mit derselben Grundschicht `P`.
- Jede ist geradeneinfach und lochfrei.
- An jedem Punkt hat höchstens eine der drei Schichten mindestens zwei Punkte.
- Dazu die Bedingungen 2 und 4 von oben über die Projektionen.

Zu rechnen: `St(11,2)`, `St(12,2)`, `St(16,3)`.
- SAT heißt: MK2c ist auf Sternebene scharf, und der Stern trägt keine weitere Schranke.
- UNSAT heißt: es gibt ein weiteres lokales Gesetz. Das wäre der interessante Ausgang.

Beides sind endliche Befunde ohne Aussage über `q → ∞` und ohne Aussage über globale Existenz. An SAT-Lösungen lassen sich Lemma Y.1 und Schritt 4 von MK2c direkt nachzählen.

## 4. Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, MK1, §1.1, §1.2 | bestätigt | Beweis | – |
| 1, MK2a, MK2b | bestätigt | Beweis | – |
| 1, §3, §3.1 Konstanten | bestätigt: `5+√17`, einheitlich 12 | Beweis | – |
| 1, MK3, Kantenschranke, `h_R = 1` | bestätigt; MK3 ist eine Gleichung; `h_R = 1` nur einheitlich | Beweis | – |
| 2, Lemma Y | `Y_F = (q−m)m + Σ_c e_{F+L_c} + n₀(F)`; `ΣY_F = Σ_{t=2}(hv−1) = ½Σ_ℓ D·n₂` | Beweis (neu) | Gegenlese |
| 2, Kapazität über Geraden | `ΣY_F ≤ q²H_F/2`; gleichwertig zu MK2b | Beweis | – |
| 2, Kapazität über 4-Würfel | Bedarf/Kapazität `≤ 0,65` | Beweis | obere Schranke für `Σh_R²` |
| 2, Kapazität über 5-Würfel | beide `Θ(1)` je Würfel | Skizze | – |
| 2, Lemma MK2c | `(q−m)(q−2m) ≥ q(3m−1)`; `m ≤ 0,1771q`; `d ≥ (6+2√7−o(1))q^{q−2}` unter `K = 0` | Beweis (neu) | Gegenlese, Stufe 1 |
| 2, Nebenbefund | `K = 0` ⇒ `d < q^{q−1}`; kein Array mit `K = 0` für `q ≤ 21` | Beweis (neu) | Gegenlese |
| 2, Ziel „Kollision, `ω` in (W)“ | nicht erreicht; Kantenzählungen geben nur Konstanten | Hebel: widerlegt; Aussage: offen | Schranke für Fremdlast der Typ-2-Punkte bzw. für `Σ_Q e_Q·hf(Q)` |
| 2, Rückweg zu `K = o(qE)` | nicht begonnen | – | setzt Schritt 2 voraus |
| 3, Prüfstein | global bei `q ≤ 6` leer; Bitmodell und Sternmodell | Vorschlag | Rechnung |

**Tragende Stellen für die Gegenlese:**
1. **Lemma Y.2:** Eine schwere Fläche durch einen Typ-2-Punkt, die genau eine Richtung mit dessen eigener Fläche teilt, erzeugt eine Kirsche.
2. **MK2c, Schritt 4:** Zeilen- und Spaltenmarken im Außenblock fallen nie zusammen.
3. **MK2c, Schritt 5:** `Σ m_G` über `i`-Partner ist `Σ_c e_{F+L_c} + P_i`, und alle Marken liegen im Außenblock, nicht in den Streifen.
4. **Nebenbefund:** `Σ_{F schwer} m_F = Jd + H_F ≤ (n/2)(B+d)`, dann die Fallprüfung `m = 2, 3, 4` gegen `m_max·J > 2q² − 1`.
5. **§2.2 (a):** `2n₂(ℓ) ≤ q + 1 − D(ℓ)` und `Σ_ℓ D(ℓ) = Σ_F 2(q−m_F)`.

**Empfehlung.** MK1–MK3 als korrekt ablegen, mit MK2c als schärferer Form von MK2b. Den Kantenweg zur Kapazität schließen. Ein Angriff auf Zweig (W) muss an der Fremdlast der Typ-2-Punkte ansetzen, also an einer oberen Schranke für `Σ_Q e_Q·hf(Q)`.
