> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 14:03
> - Batch: Auftrag claude:msgbatch_012qGkw7K4ao9ntoXKnTwuqk, abgegeben 10.12.2026, 13:25, fertig 10.12.2026, 13:32
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 42.753 · Ausgabe 61.054 (davon Denken 52.204)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,39 US-$ (Eingabe 42.753 × 4 $/M, Ausgabe inkl. Denken 61.054 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Zusatzsymbole ohne Zuschlag je Symbol: Bauweg beendet, Ziel nicht erreicht

## 0. Ergebnis in Kürze

- **Ziel nicht erreicht.** Ich habe keine Alphabetfolge mit `g → ∞` und `g`-unabhängiger Konstante gefunden.
- **Ersatz: ein scharfer Ausschluss.** Jeder Bauweg „Grundstruktur auf `s+1` Symbolen plus `g` Zusatzsymbole, Vervollständigung im Grundalphabet" kostet zwingend `(r·g − o(1))·q^{t−1}` (Satz S′, Beweis). Das Manuskript erreicht `(r·g + r + 1 + o(1))·q^{t−1}`. Der Summand `r·g` (bei `r = 3`: `3g`) ist in dieser Klasse also optimal.
- **Auch Ausdünnen hilft nicht.** Teilmengen der etikettierten Rang-Menge sind durch einen Zwillingszwang (Lemma N, Beweis) gebunden.
- **Notwendige Eigenschaft.** Eine erfolgreiche Konstruktion muss an den freien Koordinaten alle `q` Symbole nahezu gleich häufig verwenden. Kein Teilalphabet darf „abgeschlossen" sein.

Notation: `Q` Alphabet, `q = s + 1 + g`, `n = t + r`, `π: Q → PG(1,s)` surjektiv, `m(P) = |π^{-1}(P)|`. `P₀ ⊂ Q` ist ein Schnitt von `π` (ein „kanonisches" Etikett je Punkt), `Z = Q∖P₀`, `|Z| = g`. Für eine `t`-Menge `F` ist `I = F^c` und eine „`F`-Zelle" die Menge der Zeilen mit festem `F`-Tupel.

## 1. Kostenquelle

**1.1 Formel (Beweis, aus §3.1).** Im Größenbeweis zu Satz A′ gilt für jedes Wort `a ∈ Q^n`: `P(a ∈ A_T^π) = p(s,t,r)`, unabhängig von `π`. Also exakt

`E_T |A_T^π| = q^n·p = q^t · μ₀ · λ`, mit `μ₀ = (s+1)^r·p(s,t,r)` und `λ = (q/(s+1))^r = (1 + g/(s+1))^r`.

- `μ₀ = 1 + (r+1)/s + O_r(s^{-2})` ist der projektive Anteil. Er ist schon bei `g = 0` vorhanden.
- `λ − 1 = r·g/(s+1) + C(r,2)·g²/(s+1)² + …` ist der Etikettenanteil.
- Überschuss: `q^t·[(μ₀ − 1) + μ₀(λ − 1)]`. Der Koeffizient von `q^{t−1}` ist `r·g + (r+1)` plus Fehler `O_r((g+1)²/q)`.

Für `r = 3` ist das `3g + 4` aus (gap-R2)/(gap-relative) in §6. Das ist eine Identität für den Mittelwert, kein Artefakt der Summenschranke (eq:geom).

**1.2 Welche Zeilen sind das (Beweis).** Es gibt keine „fehlenden Tupel" und keine Reparaturzeilen. `A_T^π` ist das volle Urbild. Für festes `F` und `a ∈ Q^F` gilt

`#{w ∈ A_T^π : w_F = a} = Σ_{b ∈ A_T, b_F = π(a)} ∏_{i∈I} m(b_i)`.

Typisch gibt es genau eine projektive Vervollständigung `b`. Trifft sie an einer freien Koordinate `i` einen Punkt mit mehreren Etiketten, stehen alle seine Etiketten in derselben `F`-Zelle. Diese Zwillingszeilen unterscheiden sich in genau einer Koordinate (Abstand 1).

Je Zusatzsymbol `z` (Zwilling des Punktes `P_z`) und je freier Koordinate entsteht in einem Anteil `1/(s+1)` der Zellen eine Extrazeile. Das sind `≈ r·q^{t−1}` Zeilen je Zusatzsymbol. Die auslösende Stelle im Text ist der Satz im Beweis von A′: „For each position `i ∉ F`, choose any element of the nonempty fibre".

**1.3 Einheitliche Lesart (Beweis).** Die Rang-Menge hat Dichte `≈ s^{-r}·s/(s−1)`, nötig wäre `q^{-r}`. Der Quotient ist `(q/s)^r`. Jedes Symbol jenseits der Körpergröße `s` kostet relativ `r/s`, auch das eine Symbol `∞` bei `q = s + 1`. Daher `r(g+1) + 1`.

**1.4 Zahlen (exakt, für `r = 3`).** `E₃ = (q/s)³·s/(s−1) − 1` ist die Klammer aus (gap-R2).

| `s` | `g` | `q` | `λ − 1` | `3g/(s+1)` | `E₃` | `q·E₃` | `3g+4` |
|---|---|---|---|---|---|---|---|
| 4 | 1 | 6 | 91/125 = 0,728 | 0,6 | 7/2 | 21 | 7 |
| 4 | 2 | 7 | 218/125 = 1,744 | 1,2 | 295/48 | 43,02 | 10 |
| 5 | 1 | 7 | 127/216 = 0,588 | 0,5 | 243/100 | 17,01 | 7 |
| 5 | 2 | 8 | 37/27 = 1,370 | 1,0 | 103/25 | 32,96 | 10 |
| 7 | 1 | 9 | 217/512 = 0,424 | 0,375 | 145/98 | 13,32 | 7 |
| 7 | 2 | 10 | 61/64 = 0,953 | 0,75 | 353/147 | 24,01 | 10 |

Bei so kleinem `s` ist `3g + 4` keine brauchbare Näherung, weil `(g+1)/s` nicht klein ist. Die Tabelle dient nur der Codeprüfung.

## 2. Gemeinsame Reparatur

**2.1 Die eine Bauweise (Klasse K).** Alle drei vorgeschlagenen Varianten und die natürliche Verallgemeinerung der Rang-Konstruktion erfüllen dieselbe Bedingung:

> **(H)** Es gibt `P₀ ⊂ Q` mit `|Q∖P₀| = g`, sodass für jede `t`-Menge `F` und jedes `a ∈ Q^F` eine Zeile `w` existiert mit `w_F = a` und `w_i ∈ P₀` für alle `i ∉ F`.

Unter (H) fallen:

- (a) `A_T^π` selbst.
- (b) **G-Rang** als konkreter Vertreter: An jeder Koordinate `i` tragen die `s+1` Grundsymbole die Vektoren `T_i u_b`. Jedes Zusatzsymbol `z` bekommt einen beliebigen Vektor `v_{i,z} ∈ K^D`. Das Array ist die Menge aller Wörter mit abhängiger Vektorfamilie.
- (c) Grund-Array auf `P₀^n` plus gemeinsame Reparaturzeilen, die außerhalb von `F` in `P₀` vervollständigen. Dazu zählen Zusatzsymbole als zweite Projektivstruktur und Positionsmuster aus einem CA kleiner Stärke.

**2.2 G-Rang: Überdeckung und Kosten (Beweis).**

- Überdeckung: Der Beweis aus §3 gilt wörtlich. Bei `dim W = t` liefern die `r` Geraden `T̄_i(K²)` in `K^D/W` (Dimension `2r−1`) eine Vervollständigung aus Grundsymbolen. Bei `dim W < t` ist jede Vervollständigung abhängig.
- Kosten: Bei unabhängig gleichverteilten Vektoren ist jedes Wort mit Wahrscheinlichkeit `p(s,t,r)` abhängig. Also wieder `E|A| = q^n p` mit Konstante `r(g+1) + 1`.
- Folgerung: Freie Vektoren statt Zwillingen ändern den Mittelwert nicht.

**2.3 Satz S (Beweis).** Sei `C` ein `CA(N; t, k, q)` mit `t ≥ 1`, `k ≥ t+1`. Gilt (H) für eine einzige `t`-Menge `F`, so ist `N ≥ q^t + g·q^{t−1}`.

*Beweis.* Wähle `i ∉ F`.
1. Nach (H) gibt es je `F`-Zelle eine Zeile mit `w_i ∈ P₀`. Das sind `q^t` verschiedene Zeilen.
2. Sei `F′` eine `t`-Menge mit `i ∈ F′`. Die `g·q^{t−1}` Tupel auf `F′` mit Zusatzsymbol an `i` brauchen paarweise verschiedene Zeilen mit `w_i ∈ Z`.
3. Beide Mengen sind disjunkt. ∎

**2.4 Satz S′ (Beweis).** Gilt (H) für alle `t`-Mengen, so ist mit `θ = g/q`, einer festen `t`-Menge `F₀` und einer gleichverteilten `r`-Teilmenge `I` von `[n]`

`N − q^t ≥ q^t · E_I[1 − (1−θ)^{|I ∩ F₀|}] ≥ q^t · (C(t,r)/C(t+r,r)) · (1 − (1 − g/q)^r)`.

*Beweis.* Sei `Z(w)` die Menge der Koordinaten von `w` mit Zusatzsymbol.
1. Für jedes `F` sind die `q^t` `P₀`-Zeugen aus (H) verschiedene Zeilen mit `Z(w) ∩ F^c = ∅`. Also `N − q^t ≥ #{w : Z(w) ∩ F^c ≠ ∅}`.
2. Mittelung über alle `F`: `N − q^t ≥ Σ_w P_I(I ∩ Z(w) ≠ ∅)`.
3. Wähle je Tupel `a ∈ Q^{F₀}` eine Zeile `w(a)`. Diese sind verschieden und erfüllen `Z(w(a)) ⊇ S(a)`, wobei `S(a)` die Zusatzsymbol-Positionen von `a` sind.
4. Über alle `a` ist `S(a)` verteilt wie eine Zufallsteilmenge von `F₀` mit Dichte `θ`. Also `Σ_a P_I(I ∩ S(a) ≠ ∅) = q^t·E_I[1 − (1−θ)^{|I∩F₀|}]`.
5. Die zweite Ungleichung behält nur den Fall `I ⊆ F₀`. ∎

**2.5 Folgerung (Beweis).** Für festes `r`, `t ≥ 2q−2` und `g = o(√q)`:

`N − q^t ≥ (r·g − o(1))·q^{t−1}`.

Begründung: `C(t,r)/C(t+r,r) ≥ 1 − r²/t` und `1 − (1−g/q)^r ≥ rg/q − C(r,2)g²/q²`.

Zusammen mit Satz A′ liegt die beste Konstante der Klasse K in `[r·g − o(1), r·g + r + 1 + o(1)]`.

**2.6 Nebenprodukt für §5 (Beweis).** Für alle `T`, `π` gilt `|A_T^π| − q^t ≥ g·q^{t−1}`. Für `g ≥ 1` ist das stärker als Satz C mit `(q−1)q^{t−2}`.

**2.7 Zahlenbeispiele zu S′.** `q = 6`, `g = 1`, `t = 10`, `θ = 1/6`:

- `r = 2`, `n = 12`: `|I∩F₀| = 0, 1, 2` mit Wahrscheinlichkeit `1/66, 20/66, 45/66`. Erwartungswert `(20/66)(1/6) + (45/66)(11/36) = 205/792 ≈ 0,2588`. Also Überschuss `≥ 0,2588·6^{10} ≈ 1,553·q^{t−1}`.
- `r = 3`, `n = 13`: Wahrscheinlichkeiten `1/286, 30/286, 135/286, 120/286`. Erwartungswert `3485/10296 ≈ 0,3385`. Also `≥ 2,03·q^{t−1}`.

Zum Vergleich der Mittelwert der Konstruktion bei `r = 2`, `s = 4`: `36·p(4,10,2) − 1 ≈ 1,950`, also `≈ 11,70·q^{t−1}`, mit `p(4,10,2) ≈ 0,0819499` (Handrechnung, bitte exakt nachrechnen).

**2.8 „Zusatzsymbole nur in Überschusszeilen" (widerlegt, Beweis).** Die Tupel in `Q^F` mit mindestens einem Zusatzsymbol brauchen verschiedene Zeilen. Also enthalten mindestens `q^t(1 − (1−g/q)^t)` Zeilen ein Zusatzsymbol.

- Für `t ≥ 2q−2` ist das ein Anteil `≥ 1 − e^{−2g(1−1/q)}`.
- Beispiel `q = 6`, `g = 1`, `t = 10`: `1 − (5/6)^{10} = 0,8385`.
- Zusatzsymbole sind bei `t ≥ 2q−2` die Hauptmasse, keine Störung. Deshalb gibt es kein Reparaturbild.

**2.9 Lemma N: Ausdünnen von `A_T^π` (Beweis).** Sei `C ⊆ A_T^π` ein CA der Stärke `t`, `b ∈ A_T`, `F′` eine `t`-Menge, und `b` das einzige Wort von `A_T` mit Einschränkung `b_{F′}`. Dann gilt:

1. Zu jeder Hebung `a′ ∈ Q^{F′}` von `b_{F′}` enthält `C` ein `w` mit `w_{F′} = a′` und `π(w) = b`.
2. Ist `i ∈ F′`, `j ∉ F′` mit `m(b_j) = 1` und `F = F′ − i + j`, so liegen mindestens `m(b_i)` Wörter von `C` in einer gemeinsamen `F`-Zelle.

*Beweis.* Ein Zeuge `w ∈ C` für `a′` hat `π(w) ∈ A_T` und stimmt auf `F′` mit `b` überein, also `π(w) = b`. Variiert man nur das Etikett an `i`, sind alle übrigen `F′`-Einträge gleich und `w_j` ist das einzige Etikett von `b_j`. ∎

**2.10 Folgerung aus Lemma N (Skizze).** Eindeutigkeit auf `F′` fehlt nur in einem Zellenanteil `O((r+1)/s)`. Ein Punkt mit einem einzigen Etikett an einer Stelle `j` ist fast immer vorhanden. Also trägt für typisches `T` ein Anteil `≈ r·g/(s+1) − O_r(1/s)` der `F`-Zellen erzwungene Zwillinge. Jede überdeckende Teilmenge hat dann Überschuss `≥ (r·g − O_r(1))·q^{t−1}`. Entfernbar ist höchstens der projektive Anteil `r + 1`.

Es fehlt die saubere Zählung. Die gewichtete Summe über nicht eindeutige Zellen habe ich nicht abgeschätzt.

**2.11 Gemeinsames CA auf den Fasern (Beweis).** `C ∩ π^{-1}(b)` muss ein CA der Stärke `t` auf den Koordinaten mit mehreren Etiketten sein. Deren Anzahl `j(b)` hat Mittelwert `≈ n·g/q ≈ 2g ≪ t`. Bei `j ≤ t` ist das das volle Produkt, also keine Ersparnis. Ersparnis gäbe es erst bei `g ≳ s`. Das ist das verworfene Produktalphabet.

## 3. Abbruch

**Der Bauweg ist beendet.** Die Reparaturen addieren sich symbolweise mit Konstante `≥ r·g − o(1)`, also `c = r`.

**Genaue Stelle.** Die Bedingung (H): Sobald jedes `F`-Tupel einen Zeugen hat, dessen freie Koordinaten im Grundalphabet liegen, sind alle Zeilen mit Zusatzsymbol an einer freien Koordinate reiner Überschuss (Schritt 1 in S′). Von diesen gibt es zwangsläufig `≈ r·g·q^{t−1}` (Schritte 2–4). Im Manuskript ist das die Faserwahl im Beweis von A′.

**Notwendige Eigenschaft jeder Lösung (Beweis, Kontraposition von S′).** Sei `N ≤ q^t + c·q^{t−1}`. Für jedes `Z ⊂ Q` mit `|Z| = g` sei `h_F` die Zahl der `F`-Zellen ohne Zeugen mit freien Koordinaten in `Q∖Z`. Dann gilt

`Mittel_F h_F ≥ (r·g − c − o(1))·q^{t−1}`.

Bei `g ≫ c` muss also ein Zellenanteil `≈ r·g/q` ausschließlich mit Zusatzsymbolen vervollständigt werden. Das ist der Produktwert. Die Vervollständigung muss über ganz `Q` gleichverteilt sein. Architekturen „Grundstruktur plus Zusatz" scheiden damit insgesamt aus.

**Was übrig bleibt (Vermutung, kein Beweis).**

- Dimensionsargumente (Kern von `L`) verlangen, dass die Symbole einer Koordinate alle Punkte eines Unterraums sind. Das gibt `q = (s^m − 1)/(s − 1)` und relativen Überschuss `(r+1)/s`. Nur `m = 2` hat Ordnung `1/q`.
- Arithmetisch braucht eine Abhängigkeitsmenge der Kodimension `c` über `F_{s′}`: `q^r/s′^c = 1 + O(1/q)`.
  - Für `c = r` heißt das `q − s′ = O(1)`.
  - Für `r = 2`, `c = 1`, `s′ ≈ q²` bräuchte man `S, S′ ⊂ PG(1,s′)` mit `|S| = |S′| = q` und `φ(S) ∩ S′ ≠ ∅` für alle `φ ∈ PGL(2,s′)`. Wegen 2-Transitivität hat `|φS ∩ S′|` Mittel `≈ 1` und zweites faktorielles Moment `≈ 1`. Baer-Teilgeraden schneiden sich zum Beispiel oft gar nicht. (Skizze, nicht ausgearbeitet.)
- Einen homogenen Kandidaten habe ich nicht.

## 4. Prüfaufträge für ChatGPT

**(P1) Mittelwert exakt.** `s = 2`, `g = 1`, `q = 4`, `t = 2`, `r = 1`, `n = D = 3`. Alle `64³` Tripel `T` durchzählen.
- Erwartet: Mittel `|A_T^π| = 64·(1 − (1/2)(3/4)(7/8)) = 43` exakt.
- Erwartet: Minimum `≥ 16 + 4 = 20` (Satz S).

**(P2) Stichproben** bei `t = 2`, `r = 1`, `n = D = 3`, `p = 1 − ∏_{h=1}^{3}(1 − s^{-h})`:

| `s` | `g` | `q` | `p` | Mittel `q³p` | Schranke `q² + g·q` |
|---|---|---|---|---|---|
| 4 | 1 | 6 | 1261/4096 | 66,50 | 42 |
| 4 | 2 | 7 | 1261/4096 | 105,60 | 63 |
| 5 | 1 | 7 | 3721/15625 | 81,68 | 56 |
| 5 | 2 | 8 | 3721/15625 | 121,93 | 80 |
| 7 | 1 | 9 | 19153/117649 | 118,68 | 90 |
| 7 | 2 | 10 | 19153/117649 | 162,80 | 120 |

Für jedes gezogene `T` prüfen: Stärke 2 und Größe `≥` Schranke. Das Stichprobenmittel sollte beim angegebenen Mittel liegen.

**(P3) G-Rang.** Wie (P2), aber Zusatzsymbole mit zufälligen Vektoren in `K³`. Gleiche Mittelwerte, gleiche Schranke. Mit `v_{i,z} = 0` ist jedes Wort mit `z` an `i` im Array. Die Überdeckung bleibt, die Größe steigt.

**(P4) Lemma N.** In (P1)/(P2) zu jedem `T` die nach Lemma N(1) erzwungenen Wörter bestimmen (eindeutige `F′`-Zellen, alle Hebungen). Dann ein minimales überdeckendes `C ⊆ A_T^π` suchen (ILP oder gierig) und prüfen, dass es alle erzwungenen Wörter enthält.

**(P5) Zahlen aus 1.4 und 2.7** nachrechnen, insbesondere `205/792`, `3485/10296` und `p(4,10,2)`.

## 5. Tabelle

| Teilfrage | Ergebnis | Status | Was fehlt |
|---|---|---|---|
| 1 Kostenquelle | `E|A_T^π| = q^t·μ₀·λ`; Etikettenanteil `λ − 1 ≈ r·g/(s+1)`; Zwillingszeilen an freien Koordinaten, `≈ r·q^{t−1}` je Zusatzsymbol; keine Reparaturzeilen | Beweis | nichts |
| 1 Zahlen | Tabelle 1.4 | Beweis (Handrechnung) | Codeprüfung (P5) |
| 2 Bauweise G-Rang / Klasse K | überdeckt; Mittel wieder `q^n p`, Konstante `r(g+1)+1` | Beweis | – |
| 2 Satz S | (H) für ein `F` ⇒ Überschuss `≥ g·q^{t−1}`; gilt für jedes `A_T^π` | Beweis | Lean wäre kurz |
| 2 Satz S′ | (H) für alle `F` ⇒ Überschuss `≥ (r·g − o(1))·q^{t−1}` bei `g = o(√q)`, `t ≥ 2q−2` | Beweis | Gegenlese |
| 2 „nur in Überschusszeilen" | Anteil `≥ 1 − e^{−2g(1−1/q)}` aller Zeilen trägt Zusatzsymbole | widerlegt (Beweis) | – |
| 2 Ausdünnen von `A_T^π` | Lemma N: Zwillinge erzwungen | Beweis | – |
| 2 Ausdünnen, Zählung | Überschuss `≥ (r·g − O_r(1))·q^{t−1}` für typisches `T` | Skizze | Zählung der nicht eindeutigen Zellen |
| 3 Abbruch | beendet; Stelle: Bedingung (H), also Faserwahl im Beweis von A′ | Beweis (für K) | – |
| Ziel | Folge mit `g → ∞`, Konstante unabhängig von `g` | offen | homogene Konstruktion |
| Ausblick | lineare Dimensionsargumente geben nur `q = s+1`; Zwei-Körper-Variante scheitert an Schnittverteilung | Vermutung / Skizze | Beweis oder Gegenbeispiel |

Literaturansprüche erhebe ich nicht. Ob S, S′ oder N bekannt sind, habe ich nicht geprüft.
