> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 10:13
> - Batch: Auftrag claude:msgbatch_01DyegqiG27jkcGwbKUArnrB, abgegeben 09.12.2026, 09:52, fertig 09.12.2026, 10:04
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 78.867 · Ausgabe 96.798 (davon Denken 89.691)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,25 US-$ (Eingabe 78.867 × 4 $/M, Ausgabe inkl. Denken 96.798 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Zielsatz E: Weg C — kein Beweis, kein Gegenentwurf; zwei bewiesene Verschärfungen und eine Reduktion

**Ergebnis.**
- **Weg C.** Zielsatz E ist weder bewiesen noch widerlegt.
- **Bewiesen (Satz T′):** E gilt, sobald der Vereinigungsträger der effizienten Gitter `o(q·B)` Punkte hat; Satz T brauchte `o(B)`.
- **Bewiesen (Reduktion):** `ω` ist äquivalent zu E für die kleinere Klasse der *wertvollen* Flächen (große Projektionen und beschränkter mittlerer Gittertyp).
- **Lücke:** Ich habe kein Zwischenlemma gefunden, das echt schwächer ist als diese Fassung; alle Zählungen erster Ordnung, die ich geprüft habe, gehen bei `d = Θ(q^{q−2})` in derselben Größenordnung auf.

Alles ist Handrechnung, nicht gegengelesen, kein Code.

## 1. Rahmen

**Status: Beweis (aus der Lesebasis).** Für `x ∉ S` sei `t(x)` die Zahl belegter Geraden durch `x`. Sei `L` die Zahl belegter Geraden, `P₁ = L − nB ≥ 0`, `n₀ = #{x ∉ S : t(x) = 0}`. Aus `Σ_{x∉S} t(x) = qL − n|S|` folgt exakt

`Σ_{x∉S} (t(x)−1)_+ = (q−1)B − (q+1)d + n₀ + qP₁`.  (I)

Ein Punkt `x ∉ S` mit `t(x) ≥ 2` liegt in genau `C(t(x),2)` Gittern, alle von Nichtsingleton-Flächen. Also `X = Σ_{x∉S} C(t,2) = Σ_F (a_F b_F − m_F)`.

**Wert einer Fläche.** Setze `v(F) = Σ_{x ∈ G_F∖S} 2/t(x)`. Wegen `C(t,2)·2/t = t−1` gilt `Σ_F v(F) = Σ_{x∉S}(t−1)_+ = X − G`.

## 2. K3′: die Bilanz in Typform

**Status: Beweis.** Mit `v̄ = Σ_F v(F)/(Jd)` gilt exakt

`d = ((q−1)B + n₀ + qP₁) / (q+1 + J·v̄)`, also `d/q^{q−2} ≥ q²(q−1)/(q+1+J·v̄)`.

Das ist (I), umgestellt. Es gilt `v̄ ≤ ē`, mit Gleichheit genau dann, wenn alle Gitterzellen Typ 2 haben. Gegenüber K3 ist der Verlust `G` schon abgezogen.

**Folge.** `d ≤ C·q^{q−2}` erzwingt `v̄ ≥ (2/C − o(1))·q`. Große Projektionen allein genügen dafür nicht; die Gitterzellen müssen im harmonischen Mittel beschränkten Typ haben. K2 zeigt den Unterschied: `ē = q`, aber `v̄ = 2q/(q+2) < 2`.

## 3. Satz T′: Satz T für verstreute Gitter

### Woran Satz T scheitert

**Status: Beweis (Analyse des eigenen Beweises).** Schritt 5 schätzt auf dem Träger `U` jeden Punkt mit `t−1 ≤ q` ab und benutzt danach nur `|U|`. Das trägt nur, wenn Punkte von `U` Typ nahe `q` haben, also bei `|U| ≲ B`. Verstreute Gitter aus Typ-2-Zellen haben `|U| ≈ Σ a_F b_F ≈ qB`. Dort sind die Schritte 1–5 bis auf `n₀` und `qP₁` Gleichungen, und Satz T ist die Identität (I).

### Reparatur

**Satz T′. Status: Beweis.** Sei `𝒟` eine beliebige Menge von Nichtsingleton-Flächen, `U = ⋃_{F∈𝒟} G_F` und `X_l = Σ_{F∈𝒩∖𝒟} (a_F b_F − m_F)`. Dann gilt für jede echte Menge

`(q−1)B − (q+1)d ≤ X_l + √(2·|U∖S|·X)`.

**Beweis.** Sei `W = {x ∉ S : t(x) ≥ 2}`.
1. Nach (I) ist `Σ_W (t−1) ≥ (q−1)B − (q+1)d`.
2. Für `x ∈ W∖U` gehören alle `C(t,2)` Gitter durch `x` zu `𝒩∖𝒟`, und `t−1 ≤ C(t,2)`. Summiert: `Σ_{W∖U}(t−1) ≤ Σ_{𝒩∖𝒟} |G_F∖S| = X_l`.
3. Für `W∩U` gibt Cauchy–Schwarz mit `(t−1)² ≤ 2·C(t,2)`: `Σ_{W∩U}(t−1) ≤ √(|U∖S|·Σ(t−1)²) ≤ √(2|U∖S|·X)`. ∎

**Korollar E′. Status: Beweis.** Sei `d = c·q^{q−2}`, `𝒟 = {F : min(a_F,b_F) ≥ εq}` und `|U∖S| = θ·qB`. Mit `X_l ≤ εqJd` (K4) und `X ≤ qJd` folgt

`√(θc) + εc/2 ≥ 1 − O((1+c)/q)`, also `c ≥ (1−o(1))·min{1/ε, 1/(4θ)}`.

Daraus:
- **Zielsatz E gilt, wenn für jedes feste `ε` der Träger der `ε`-effizienten Gitter `o(qB)` Punkte hat.** Satz T (K3) verlangte `o(B)`.
- Liegen diese Gitter in `λ` Schichten der Kodimension 3, so ist `θ ≤ λ/q²` und `c ≳ q²/(4λ)`. Schichtbauweisen brauchen also `Ω(q²)` Schichten statt `Ω(q)`. Bei der Sonderachsenbox (`|U| = b³q^{q−1}`) rückt die Schwelle von `b³ ≳ q` auf `b³ ≳ q²/c`.
- Umgekehrt hat jedes Array mit `d ≤ Cq^{q−2}` einen Träger `|U_ε∖S| ≥ (1 − εC/2 − o(1))²·qB/C`. Die schweren Gitter überlappen dann im Mittel nur beschränkt oft.

**Grenze. Status: Beweis.** Weiter trägt das Trägerargument nicht. Haben alle Zellen von `U` denselben Typ, ist Schritt 3 eine Gleichung. Verstreute Typ-2-Gitter mit `|U| ≈ qB/c` erfüllen T′ scharf.

## 4. Reduktion: E nur für wertvolle Flächen

**Definition.** `F` heißt `ε`-wertvoll, wenn `v(F) ≥ εq·(m_F−1)`. Sei `η_ε` der Überschussanteil auf `ε`-wertvollen Flächen.

**Lemma R. Status: Beweis.**
1. Eine `ε`-wertvolle Fläche hat `min(a_F,b_F) ≥ εq`, denn `v(F) ≤ a_F b_F − m_F ≤ min(a,b)·(m−1)`. Sie hat auf ihrem Gitter harmonischen Typmittelwert höchstens `2/ε`, denn `v(F) ≥ ε·|G_F∖S|`.
2. Es gilt `v̄ ≤ q(η_ε + ε)`: nicht wertvolle Flächen tragen weniger als `εq(m−1)`, wertvolle höchstens `q(m−1)`.
3. Mit K3′: `d/q^{q−2} ≥ q²(q−1)/(q+1+Jq(η_ε+ε)) = (2−o(1))/(η_ε+ε)`.
4. Umgekehrt erzwingt `d ≤ Cq^{q−2}`, dass `η_ε ≥ 2/C − ε − o(1)`.

**Folge.** `Δ = ω(q^{q−2})` gilt genau dann, wenn für jedes feste `ε` in Arrays mit `d = O(q^{q−2})` der Anteil `η_ε` gegen 0 geht.

Die Klasse ist echt kleiner als die in Zielsatz E. Wertvolle Flächen sind effizient. Die Umkehrung ist falsch: K2-Flächen sind effizient, aber nicht wertvoll (`v(F)/(m−1) = 2q/(q+2)`). Zielsatz E muss also nur für Flächen mit großen Projektionen **und** beschränktem Gittertyp bewiesen werden.

## 5. Punktbilanz: Naben oder Fast-Isolation

**Status: Beweis.** Für `p ∈ S` sei `Γ_p` der Graph auf den `n` Achsen, dessen Kanten die Orientierungen der Nichtsingleton-Flächen durch `p` sind. Sei `j(p)` die Kantenzahl.

1. `Σ_{p∈S} j(p) = Σ_𝒩 m_F ≤ 2Jd`. Bei `d = cq^{q−2}` liegt ein Punkt von `S` im Mittel in höchstens `c(1+o(1))` Nichtsingleton-Flächen, von `J ≈ q²/2`.
2. Für eine Kante `{i,j}` von `Γ_p` und eine dritte Achse `c` heißt das Tripel **W**, wenn `{i,c}` und `{j,c}` keine Kanten sind. Die Zahl der W-Achsen ist mindestens `q + 2 − deg(i) − deg(j)`.
3. Sei `N_σ = {p ∈ S : j(p) ≥ σq}` die Menge der **Naben**. Nach Markov ist `|N_σ| ≤ 2Jd/(σq)`, bei `d = cq^{q−2}` ein Anteil `c/(σq)` von `S`.
4. Für `p ∉ N_σ` und jede Nichtsingleton-Fläche `F ∋ p` sind mehr als `(1−2σ)q` der `q` Tripel `(p,F,c)` vom Typ W.

**Folge (Alternative).** Trägt eine Flächenfamilie `𝓗` den Anteil `η` der Punktinzidenzen `Σ_𝒩 m_F`, so gilt eine von zwei Aussagen:
- **(W)** Mindestens die Hälfte ihrer Inzidenzen `(p,F)` liegt an Nicht-Naben. Dort ist `F` in mehr als `(1−2σ)q` Schnitten beidseitig von Singleton-Wänden umgeben.
- **(N)** Höchstens `2Jd/(σq)` Naben tragen die andere Hälfte. Im Mittel gehen durch eine Nabe mindestens `ησq/4` Flächen aus `𝓗`.

Das verschärft Lemma L der Ideenrunde von der Maximumform zu einer Ausnahmemenge.

**Einordnung. Status: Skizze.**
- Zweig (W) ist die punktweise Fassung von J2. Dort fehlt weiter die robuste Geradenkapazität, und selbst reine Isolation gibt nur die Konstante 8.
- Zweig (N) ist der E-Zweig der Sichtung.
- Für keinen der beiden Zweige folgt hier `ω`.

## 6. Das Zwischenlemma

**Lemma Z (wertvolle Flächen sind selten). Status: Vermutung.** Für jedes feste `ε > 0` und `C` gilt in echten Mengen `S ⊆ [q]^{q+2}` mit `d ≤ Cq^{q−2}`: `η_ε → 0` für `q → ∞`. Ausgeschrieben:

`Σ_{F : v(F) ≥ εq(m_F−1)} (m_F − 1) = o(J·d)`.

**Lemma Z ⇒ ω. Status: Beweis** (Lemma R, Schritt 3). Nach Schritt 4 ist Lemma Z auch notwendig. Es ist also keine echte Abschwächung des Ziels, sondern seine engste bekannte Form: eine Aussage über eine einzige Flächenklasse und einen messbaren Quotienten `v(F)/(m_F−1)`.

**Warum ich nichts Schwächeres anbiete. Status: Skizze (Überschlagsrechnungen).** Ich habe drei Kandidaten für eine zweite, unabhängige Zählung durchgerechnet, jeweils bei `d = cq^{q−2}` mit `Θ(B/q)` wertvollen Flächen:
- **Außenzonen.** Astras Lemma in Typform verlangt je wertvoller Fläche `Θ(q²)` Überschusszellen außerhalb ihres Gitters. Der Gesamtbedarf ist `Θ(qB)`, der Gesamtvorrat an Überschuss ebenfalls. Jede Überschusszelle müsste in der Außenzone von `Θ(1)` wertvollen Flächen liegen; bei unabhängiger Lage wären es `Θ(1/q)`. Das erzwingt eine Korrelation, ist aber kein Widerspruch.
- **Wiederholte Geraden.** Budget `nd` Einheiten; unter der Zusatzannahme reiner Gitter (dann `O(q/ε)` schwere Flächen je Punkt) ergibt das Kapazität `Θ(qB)`, wie der Bedarf.
- **Hochtyp-Punkte** (`t ≥ q/2`). Es gibt höchstens `O(cB/q)`, jeder kann `O(q)` Flächen bedienen. Kapazität `Θ(B)`, Bedarf `Θ(B)`.

In keinem Fall kippt die Bilanz um einen Faktor `q`. Das passt zum Befund aus KOMPLEMENT-GLOBAL und J1. Eine Bauweise habe ich daraus nicht gewonnen: Die Überschläge zeigen nur, dass diese Zählungen nichts verbieten.

**Lücke in einem Satz:** Es fehlt ein Argument, das nicht auf ersten Momenten beruht und zeigt, dass Gitter mit Projektionen `Θ(q)` und beschränktem Typ nicht mit Dichte `Θ(q^{-3})` unter allen Flächen vorkommen können, ohne dass die nach (I) nötigen Fremdinzidenzen ihre Gitter verunreinigen.

**Nächster Schritt (Vorschlag).** An den beiden Arrays je Fläche `v(F)/(m_F−1)` und für Überschusszellen die Zahl der schweren Flächen messen, in deren Außenzone sie liegen. Das prüft die Korrelation aus dem ersten Überschlag direkt.

## 7. Handprüfung

**Status: Beweis (Handrechnung aus den Messberichten).** Zahlen aus `SATZ_T_MESSUNG.md` §1, §3, §5.

| Prüfung | K2 | `CA(340;4,6,4)` | `CA(4250;5,7,5)` |
|---|---|---|---|
| `X = Σ C(t,2)` | `C(n,2)(q−1)qB` | `1941 + 3·156 + 6·19 = 2523` | `23500 + 3·7750 + 6·1875 + 10·125 = 59 250` |
| `ē = X/(Jd)` | `q` | `2523/1260 = 841/420` ✓ | `59 250/23 625 = 158/63` ✓ |
| `Σ v(F) = Σ(t−1)_+` | `(q+1)(q−1)qB` | `2310` | `45 125` |
| `v̄` | `2q/(q+2)` | `11/6 ≈ 1,83` | `361/189 ≈ 1,91` |
| K3′ exakt | `(q−1)B(1+qn) = (q−1)B(q+1)²` ✓ | `(768+6+1956)/32,5 = 84` ✓ | `(12 500+39 375)/(6+21·361/189) = 1125` ✓ |
| K3′-Schranke für `d/q^{q−2}` | `q²(q−1)/(q+1)²` | `1,48` (K3: 1,37; wahr: 5,25) | `2,17` (K3: 1,70; wahr: 9) |
| T′ mit `𝒟 = 𝒩`, exakte linke Seite: `(Σ(t−1))²/(2X) ≤ |U∖S|` | `(q+1)/(q+2)·(q−1)qB ≤ (q−1)qB`, fast scharf | `1058 ≤ 2116` | `17 184 ≤ 33 250` |
| T′ in der Satzform | leer (linke Seite negativ) | `348²/5046 = 24 ≤ 2116` | `5750²/118 500 = 279 ≤ 33 250` |
| mittleres `j(p)` | `J` (jeder Punkt Nabe) | `2419/340 ≈ 7,1` von 15 | `41 500/4250 ≈ 9,8` von 21 |
| schwere Flächen: `v/Σ(m−1)` | `2q/(q+2)` | `370,2/201 ≈ 1,84 ≈ 0,46q` | `23 766,7/11 250 ≈ 2,11 ≈ 0,42q` |
| schwere Gitter: harmonischer Typ | `q+2` | `2,45` | `2,90` |

Lesart:
- **K2** erfüllt die Voraussetzung von E (alle Flächen effizient), aber nicht die von Lemma Z: keine Fläche ist wertvoll, sobald `ε > 2/(q+2)`. E gilt dort wegen `d = (q−1)B`. T′ ist an K2 bis auf den Faktor `(q+1)/(q+2)` scharf. In §5 ist jeder Punkt Nabe; das passt zu M2 (alle Tripel E).
- **Die beiden Arrays** liegen im Bereich „wertvoll“: die schweren Flächen haben `v/(m−1) ≈ 0,4q` bis `0,5q` und Gittertyp unter 3. Bei `q = 4, 5` ist das keine Aussage über `q → ∞`. Es zeigt aber, dass Lemma Z nicht an einer strukturellen Eigenschaft der bekannten Bauarten hängen kann, die schon bei kleinem `q` sichtbar wäre.
- T′ in der Satzform ist bei kleinem `q` schwach, weil `qP₁` (1956 bzw. 39 375) weggelassen wird. Das war schon bei Satz T so (45–48 % der Spanne).
- Die Typ-Zählung der schweren Gitter (`239/145/69` bzw. `6875/19 000/7750/875`) summiert sich zu `453` bzw. `34 500`. Das stimmt mit `Σ_{m≥3}(ab−m)` aus §3 der Messung überein.

## 8. Abschluss

**Weg C: Satz T′ erweitert die Konzentrationsschranke von `|U| = o(B)` auf `|U| = o(qB)` und ist dort scharf, Lemma R reduziert `ω` auf wertvolle Flächen; der Rest (Lemma Z) ist genau die offene Frage, für die nach meiner Prüfung keine Zählung erster Ordnung reicht.**
