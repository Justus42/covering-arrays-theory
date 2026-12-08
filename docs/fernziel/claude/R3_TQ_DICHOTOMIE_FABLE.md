> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 08.12.2026, 23:40
> - Batch: Auftrag claude:msgbatch_015JHpWchL3zaLT3ZZv122tJ, abgegeben 08.12.2026, 23:14, fertig 08.12.2026, 23:26
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 74.116 · Ausgabe 99.973 (davon Denken 94.392)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,30 US-$ (Eingabe 74.116 × 4 $/M, Ausgabe inkl. Denken 99.973 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Konstante über 3 für echte Arrays: `c = 3,0008` ab `q₀ = 10⁸` (3,0028 ab `10¹⁰`), Ziel 3,01 nicht erreicht

**Ergebnis.** Für echte Arrays beweise ich `Δ ≥ 3,0008·q^{q−2}` für `q ≥ 10⁸` und `Δ ≥ 3,0028·q^{q−2}` für `q ≥ 10¹⁰`. Gegenüber D (`3 + 10⁻⁷` ab `2,5·10¹⁹`) ist der Gewinn rund 10⁴-mal größer bei viel kleinerer Schwelle. Die Marke 3,01 und ein realistisches `q₀` erreiche ich nicht.

**Vorbehalte.**
- Der Beweis stützt sich auf D3 und D4 wie geliefert. Aus D4 brauche ich auch zwei Zwischenaussagen seines Beweises. Den Rollenschritt habe ich von Hand nachgerechnet. D4a und „genau zwei starke Ebenen“ sind ungeprüft übernommen.
- Der Weg ist nicht die vorgeschlagene robuste Fassung von I2/I3. Die habe ich weder bewiesen noch gebraucht. An ihre Stelle tritt eine Zählung an jedem Arraypunkt (Q1).
- Alles ist Handrechnung zur Gegenlese, kein Code.

## 1. Rahmen

**Status: Beweisgrundlage.** `S ⊆ [q]^n` echt, `n = q+2`, `B = q^q`, `d = |S| − B`, `J = C(n,2)`. Ein 3-Schnitt `C` hat Überschuss `k_C`, und `K = Σ_C k_C = C(n,3)·d = qJd/3`. `ρ_C` ist wie in B3/D definiert.

Flächentypen (bei echten Arrays hängen sie nur von der Fläche ab):
- **Z:** `m_F = 2`.
- **H (stark):** `min(a_F, b_F) ≥ 3q/4`.
- `𝒩`: alle Nichtsingletons.

Eine **Kirsche** ist ein Tripel `(p, F, F')`: `p ∈ S`, dazu zwei Nichtsingleton-Flächen durch `p`, die eine Gerade teilen. Sie liegt in genau einem 3-Schnitt, dort sind `F, F'` Ebenen verschiedener Klassen. Sie heißt **gemischt**, wenn eine Fläche Z und die andere H ist, sonst **ungemischt**. `zh(C)` und `nzh(C)` zählen die gemischten und ungemischten Kirschen in `C`.

Eine ungemischte HH-Kirsche ist genau das Gegenteil von I2: zwei schwere Flächen teilen eine belegte Gerade.

**Aus D übernommen** (`ε > 0`, `u = ε + 20/√q + 300/q ≤ 1/100`, Schnitt mit `ρ ≤ 1+ε` heißt gut):
- (D3) `ρ_C ≥ 1 − ê(q)` mit `ê(q) = 10/⌊√q⌋ + 250/q`, für `q ≥ 24`.
- (D4-i) `(1−u)q ≤ k ≤ (1+2u)q`.
- (D4-ii) Genau zwei Ebenen `X*, Y*` sind stark, in verschiedenen Klassen. In jeder dieser Klassen tragen die übrigen Ebenen zusammen höchstens `5uq` Überschuss.
- (D4-iii) In der dritten Klasse gibt es mindestens `(1−8u)q` Ebenen mit genau zwei Punkten `p₁ ∈ X*∖Y*`, `p₂ ∈ Y*∖X*`. Das ist die Menge `I` im Beweis von D4. Ich nenne diese Ebenen strukturierte Zweier.

## 2. Lemma Q1 (Kirschenungleichung)

**Status: Beweis.** Für jede echte Menge gilt

`Σ_C nzh(C) ≥ Σ_C zh(C) − Σ_{F ∈ Z∪H} m_F`.

**Beweis.** Fixiere `p ∈ S` und eine Achse `a`. Unter den `q+1` Flächen durch die Gerade `L_a(p)` seien `z` vom Typ Z, `h` vom Typ H und `D ≥ z+h` Nichtsingletons.
1. Die Kirschen an `(p, a)` sind die `C(D,2)` Paare. Gemischt sind `z·h`.
2. Ungemischt sind mindestens `C(z,2) + C(h,2) = (z² + h² − z − h)/2 ≥ zh − (z+h)/2`.
3. Summe über `(p, a)`: Jede Fläche durch `p` wird an ihren zwei Achsen gezählt. Also ist `Σ_p Σ_a (z+h)/2 = Σ_{F∈Z∪H} m_F`. ∎

Die Ungleichung beißt erst, wenn durch eine Gerade viele Z- und H-Flächen gehen. Genau das erzwingen billige Schnitte bei großem `q`.

## 3. Lemma Q2 (Dichotomie der Schnitte)

**Status: Fall b Beweis; Fall a Beweis auf Grundlage von D4.**

**Fall b (jeder Schnitt).** `nzh(C) ≤ 6·k_C`.

*Beweis.* Sei `j_p` die Zahl der Nichtsingleton-Ebenen von `C` durch `p`. Die Kirschenzahl ist `Σ_p C(j_p, 2) ≤ Σ_p j_p`, weil `j_p ≤ 3`. Weiter ist `Σ_p j_p = Σ_{F∈𝒩(C)} m_F ≤ 2·Σ(m_F − 1) = 6k_C`. Neutrale Schnitte haben keine Kirsche. ∎

**Fall a (guter Schnitt).** `zh(C) − nzh(C) ≥ (2 − 84u)·q − 2`.

*Beweis.* Sei `str ≥ (1−8u)q` die Zahl der strukturierten Zweier.
1. Jeder ihrer `2·str` Punkte trägt die gemischte Kirsche aus Zweier und `X*` bzw. `Y*`. Also `zh ≥ 2·str`.
2. Ein solcher Punkt mit `j_p = 2` trägt keine ungemischte Kirsche, mit `j_p = 3` höchstens zwei. Die dritte Ebene ist dann eine Restebene einer H-Klasse. Nach D4-ii gibt es höchstens `t₃ ≤ 2·2·5uq = 20uq` solche Punkte.
3. Alle anderen Punkte tragen höchstens `j_p` Kirschen. Es ist `Σ_p j_p = 3k + ν` mit `ν ≤ q + 2 + 10uq` Nichtsingleton-Ebenen.
4. Zusammen: `nzh ≤ 3k + ν − 4·str + t₃ ≤ (68u)q + 2`, mit `k ≤ (1+2u)q`. ∎

Kontrolle an `S₂`: `zh = 2(q−2)`, `nzh = 0`. An `S₃(q)`: `zh = 2(q−1)`, `nzh = 1` (der Punkt auf beiden vollen Ebenen).

## 4. Satz Q3 (Anteil schlechter Schnitte, Parameter `u`)

**Status: Beweis auf Grundlage von D4.** Sei `u ≤ 1/100`, `K_g` und `K_b` der Überschuss guter bzw. schlechter Schnitte. Dann

`K_b / K ≥ κ_q(u) := (1 − 42u)/(4 − 36u) − 1,13/q`.

Bei `u = 1/100` ist das `29/182 − 1,13/q ≈ 0,159`. D hatte `κ ≈ 4,3·10⁻⁵`.

**Beweis.**
1. Q1 und Q2 geben `6K_b ≥ Σ_gut [(2−84u)q − 2] − Σ_𝒩 m_F`.
2. Es ist `Σ_𝒩 m_F ≤ 2Jd = 6K/q`. Die Zahl guter Schnitte ist höchstens `K_g/((1−u)q)`, und `q ≥ k_C/(1+2u)`.
3. Mit `θ = (2−84u)/(1+2u)` folgt `6K_b(1 + 1/q) ≥ K_g(θ − 8,03/q)`.
4. Also `K_b/K ≥ (θ − 8,03/q)/(6 + θ)`, und `θ/(6+θ) = (1−42u)/(4−36u)`. ∎

## 5. Satz Q4 (Konstante und Schwelle)

**Status: Beweis auf Grundlage von D3/D4; die Bilanz ist hier neu hergeleitet.**

**Bilanz (K4a für echte Arrays, Beweis).** Sei `X = Σ_F (a_F b_F − m_F) = Σ_{p∉S} C(t(p), 2)` und `Z = qJd − X`. Sei `G = Σ_{p∉S, t≥1} C(t(p)−1, 2)`, `P₁ = L − nB ≥ 0` und `n₀ = #{t = 0}`. Aus `Σ_p t(p) = qL` folgt

`(qJ + q + 1)·d = (q−1)B + n₀ + Z + G + qP₁`.

Mit `Σ_C Z_C = qZ` und `Σ_C T_C = Σ_{p∉S} C(t,3) ≤ (n/3)G` ist `Z + G ≥ ρ̄·qJd/3`. Dabei ist `ρ̄` das überschussgewichtete Mittel von `ρ`. Also

`d ≥ (q−1)B / (qJ(1 − ρ̄/3) + q + 1)`.

**Mittelwert.** Q3 gilt für jede Schwelle `s ∈ (0, 1/100 − δ_q]` mit `δ_q = 20/√q + 300/q`. Mit D3 folgt

`ρ̄ − 1 ≥ ∫_{δ_q}^{1/100} κ_q(u) du − ê(q) ≥ I − δ_q/4 − 0,012/q − ê(q)`,

`I = 7/600 − (11/108)·ln(100/91) = 0,0020609…`

**Konstante.** Für `q ≥ Q` gilt `Δ/q^{q−2} ≥ (1 − 1/Q) / (1/3 − a(Q)/6 + 3/Q)` mit `a(Q) = I − δ_Q/4 − 0,012/Q − ê(Q)`.

| `q₀` | `a(q₀)` | bewiesenes `c` | D zum Vergleich |
|---:|---:|---:|---|
| `10⁸` | 0,000557 | **3,0008** | nichts über 3 |
| `10⁹` | 0,001586 | **3,0023** | nichts über 3 |
| `10¹⁰` | 0,001910 | **3,0028** | nichts über 3 |
| `q → ∞` | 0,002061 | 3,0030 | `3 + 1,03·10⁻⁷` (ab `2,5·10¹⁹`: `3 + 10⁻⁷`) |

Die Methode liefert `c > 3` ab etwa `q ≈ 6·10⁷`. Mit nur einer Schwelle (`u = 1/100`, `κ = 29/182`) erhält man 3,0021 ab `10¹⁰`.

## 6. Handprüfungen

**Status: Beweis (Handrechnung).**

| Prüfung | Rechnung | Befund |
|---|---|---|
| Bilanz an K2 (`Σ x_i ≡ 0`) | `Z = 0`, `G = (q−1)q^{q+1}·C(q+1,2)`, `P₁ = nB(q−1)`; beide Seiten `(q−1)B(q+1)(q²+2q+2)/2` | Gleichheit |
| Bilanz bei `q = 4`, `d = 84` | `65·84 = 5460 = 768 + 6 + 2517 + 213 + 1956` | exakt |
| Bilanz bei `q = 5`, `d = 1125` | `111·1125 = 124 875 = 12 500 + 0 + 58 875 + 14 125 + 39 375` | exakt |
| `ρ̄` der Messung | `q = 4`: `4·2517 + 2·232 = 10 532 = 4·1680·(2633/1680)`; `q = 5`: beide Seiten `2 308 125/7` | exakt; meine Lesart von `Z`, `T`, `ρ` stimmt |
| Q2 Fall b an K2 | `nzh = 3q² ≤ 6q(q−1)` | erfüllt |
| Q2 Fall b, summiert | `q·Σ_𝒩 m_F ≤ 6·Σk`: `9676 ≤ 10 080` (`q = 4`), `207 500 ≤ 236 250` (`q = 5`) | erfüllt, nicht trivial |
| Q1 an K2 | `z = 0`: rechte Seite negativ | erfüllt, leer |
| Q1 an der Messung | `q = 4`: `Σ zh ≤ 148·8 = 1184 < 2266`; `q = 5`: `Σ zh ≤ 1000·10 < 25 750` | erfüllt, leer |
| Q4 gegen `d` | `d/q^{q−2} = 5,25` bzw. `9` | kein Widerspruch; Q4 gilt dort nicht |

Die Prüfungen von Q1 sind leer: Bei `q = 4, 5` gibt es zu wenige starke Flächen. Die Stärke von Q3 lässt sich an den vorhandenen Arrays nicht testen.

## 7. Grenzen

- **Decke der Methode (Beweis).** Im Bereich `u ≤ 1/100` von D4 ist `κ ≤ 1/2` und damit `a ≤ 0,005`. Also bleibt `c ≤ 3,0075`, auch bei idealer Schnittbilanz. Die Schwelle kann nicht unter `4·10⁶` fallen, weil `20/√q < 1/100` nötig ist.
- **Verbesserung (Skizze, nicht bewiesen).** In Fall b lässt sich die 6 wohl auf etwa 4 senken, wenn man leichte Ebenen über `Z_C` bezahlt. Das brächte ungefähr 3,004.
- **Nur echte Arrays.** Q1 braucht gemeinsame Punkte der Schnitte. Für M3P-Konten ist nichts behauptet.
- **Nicht benutzt:** I2/I3, Satz T, K3.

**Lücke in einem Satz:** Für `c ≥ 3,01` bei realistischem `q₀` fehlt ein Stabilitätslemma für 3-Schnitte mit größerem `ε`-Bereich (über 0,013) und kleinerem Fehler als `20/√q`.

## 8. Abschluss

**`c = 3,0008` ab `q₀ = 10⁸` (und `c = 3,0028` ab `q₀ = 10¹⁰`) für echte Arrays, gestützt auf D3/D4 und zur Gegenlese; 3,01 bleibt offen, weil das lokale Stabilitätslemma zu eng ist.**
