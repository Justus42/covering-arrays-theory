> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 07:55
> - Batch: Auftrag claude:msgbatch_018zT2MsHwpw5rNkNUTFPv8J, abgegeben 09.12.2026, 07:27, fertig 09.12.2026, 07:28
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 237.410 · Ausgabe 6.005 (davon Denken 2.076)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,07 US-$ (Eingabe 237.410 × 4 $/M, Ausgabe inkl. Denken 6.005 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 237.393 Tokens (Ursprung: Eingabe 109.393, Ausgabe 128.000), gemeldet 237.410
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

**Kurzantwort.** Ich vermute `Δ = ω(q^{q−2})` (Status: Vermutung). Keiner der drei Ansätze beweist das allein, und eine Bauweise mit `O(q^{q−2})` habe ich nicht gefunden. Alle Lemmata unten sind in dieser Antwort hergeleitet, nicht gegengelesen und nicht gerechnet.

**Zum Hinweis (Status: Umformung, von Hand nachgerechnet).** Mit `Z = qJd − X`, `X = Σ_F (a_F b_F − m_F)`, wird Q4 zu `(q+1)d + (X − G) = (q−1)B + n₀ + qP₁`. Der Hinweis stimmt bis auf eine Stelle. Bleibt `ρ̄` von 3 weg, so müssen die Restterme nicht schneller als `q³d` wachsen, sondern `(1−o(1))·D·d` erreichen, mit `D = qJ(1−ρ̄/3)+q+1 = Θ(q³)`. Sie müssen also fast die ganze linke Seite tragen.

**Rahmen für alle drei Ansätze.** Für `ω` muss der Überschuss in ε-effizienten Flächen (`a_F b_F − m_F ≥ εq(m_F−1)`) für jedes feste ε ein `o(1)`-Anteil sein. Für ein Tripel `(p, F, c)` (Punkt `p` auf effizienter Fläche `F` mit Achsen `a,b`, dritte Achse `c`) gibt es drei Rollen:
- **W**: beide Querebenen `F_ac(p)`, `F_bc(p)` sind Singletons.
- **L**: eine Querebene ist ein leichter Nichtsingleton.
- **E**: eine Querebene ist selbst effizient.

Satz Q und J2 mitteln schnittweise. Die Ansätze bilanzieren je Fläche über ihre `q` Schnitte und je Punkt über seinen Typgraphen (Kanten von `K_n`, gefärbt nach Flächentyp durch `p`).

## Ansatz 1 — Sternbilanz (L-Zweig)

**Kernidee.** Q1 schätzt `Σ_v z_v h_v` per AM-GM ab und lässt deshalb 2/3 gutes Gewicht zu. Dabei ist `z_v(p)`, `h_v(p)` die Zahl der Zweier- bzw. H-Flächen durch `p`, deren Orientierung `v` enthält. Zählt man stattdessen Fasern, hängt das gute Gewicht am Sterngrad `s* = max_{p,v} h_v(p)`.

**Lemma S (Status: Skizze).** Aus N4c folgt `zh(C) ≥ θ(u)k_C − 2` je gutem Schnitt. Jede ZH-Kirsche gehört zu einer Zweierfläche und einer H-Fläche mit gemeinsamer Achse. Also
`Σ_gut (θ(u)k_C − 2) ≤ Σ_{p,v} z_v h_v ≤ s*·4·#Zweier ≤ 4 s* Jd = 12 s* K/q`.

**Folgerung (Status: Skizze).**
- Bei `s* = o(q)` tragen gute Schnitte `o(K)`. Dann ist `b(s) → 1` auf `[0, 1/27]`, `ρ̄ ≥ 28/27 − o(1)` und die Konstante `162/53 ≈ 3,057`.
- Ein konstanter guter Anteil `g` erzwingt Doppelsterne: Punkte mit `Ω(gq)` H-Flächen und `Ω(gq)` Zweiern durch dieselbe Gerade.

**Fortsetzung (Status: Vermutung).** Die HH-Kirschen eines Sterns liegen in den Innenschnitten `(v, x_i, x_j)`. Elementar gilt `HH(C) ≤ 3λ·(k_C/(3q/4−1))²`, mit `λ` = größte Punktzahl auf einer Schnittgeraden zweier H-Ebenen. Billig hosten können das nur dichte Schnitte mit `k_C ≳ q²/λ`. Solche Schnitte haben viele Dreiecke; ich erwarte `ρ ≳ 3/2`, gerechnet habe ich es nur grob.

**Warum es nicht wie Q scheitert.** Es braucht keine Starrheit jenseits von `u ≤ 1/27`, nur eine andere Summation. Die Grenze bleibt aber eine Konstante.

**Erster Schritt.** Lemma S gegenlesen, vor allem die Faserzählung und die Lesart „strukturierter Zweier = je ein Punkt aus beiden starken Ebenen“. Dazu an `CA(4250;5,7,5)` die Verteilung von `(z_v, h_v)` je Punkt und Achse messen und den Anteil von `Σ z_v h_v` bei `h_v ≥ 3`.

**Einschätzung.** Hoch für das Lemma und eine Konstante über 3,011, gering für `ω`: der Ansatz trifft nur gute Schnitte.

## Ansatz 2 — Flächenweise Geradenkapazität (W-Zweig, Lücke K)

**Kernidee.** J2/I4 nimmt je Schnitt drei Maxima. Eine isolierte Fläche `F` der Größe `h` braucht aber in jedem ihrer `q` Schnitte Klassenüberschuss `≥ h−1` in der Querklasse. Der kann nur auf ihren `q−h` unbelegten Geraden sitzen, und I2/I3 deckeln jede davon.

**Lemma K (Status: Skizze, unter Reinheit (R) wie I4).**
- Auf einer unbelegten Geraden mit `g ≥ 2` isolierten Flächen gilt `Σ h_j ≤ (q−1+g)/2`. Begründung: Die Resttypen sind `≤ 2`, und alle `q+1−g` Singleton-Flächen durch die Gerade projizieren in den Rest.
- Für die Partner von `F` bleibt je Gerade `≤ (q−1)/2 − h`. Summiert: `q(h−1) ≤ (q−h)((q−1)/2 − h)`.
- Asymptotisch `h ≤ θ*q` mit `θ* = (5−√17)/4 ≈ 0,219` für jede Fläche. Damit `W₂ ≤ θ*q·Jd` und `d ≥ (5+√17 − o(1))·q^{q−2} ≈ 9,12·q^{q−2}` statt 8.

**Robuste Fassung (Status: Vermutung).** Ohne (R) kostet ein Rest der Größe `r` nach I3a `G ≥ r·C((q−1)/r − 1, 2)`. Das wäre der überschussgewichtete Ersatz für I3b. Nach meiner Überschlagsrechnung nimmt er bei `r = δq` nur einen konstanten Faktor.

**Warum anders als J2.** J2 koppelt Paare im selben Schnitt. Hier koppeln alle `q` Schnitte einer Fläche über dieselben Geraden.

**Erster Schritt.** Lemma K gegenlesen: Projektion der Singleton-Flächen in den Rest, Summation über `c`. Am J2-Zeugen `[9]^{11}` (zwei Viererflächen, Typ-8-Punkt) die Zeilenbilanz mit dem `G`-Term nachrechnen.

**Einschätzung.** Mittel für `5+√17` unter (R), gering für `ω`. Reine Isolation scheint auf Konstantenniveau konsistent, und die gemessenen Arrays nutzen sie nicht.

## Ansatz 3 — Trichotomie mit Schwelle ε statt Starrheit (Programm für ω)

**Kernidee.** Die drei Rollen getrennt bepreisen, für alle `ρ < 3` und nicht nur für `ρ ≈ 1`.

**Lemma L (Status: Beweis, elementar, nicht gegengelesen).** `(p,F,c) ↦ (p,G)` mit leichter Querebene `G` hat Fasern `≤ e_u(p)+e_w(p)`. Dabei ist `e_v(p)` die Zahl effizienter Flächen durch `p` mit Achse `v`. Also `#L-Tripel ≤ 4·s_ε·I`, mit `I` = leichter Überschuss und `s_ε = max e_v`.
- Ist ein Anteil `δ` aller Tripel vom Typ L und `s_ε = o(δq)`, so ist der effiziente Überschuss `o(Jd)`, und `ω` folgt in diesem Zweig (Status: Skizze).

**Offen.** Der W-Zweig ist Ansatz 2. Im E-Zweig liegen effiziente Ebenenpaare in dichten Schnitten. Die Messung zeigt, dass echte Arrays dort leben: bei `q = 5` liegen 49 % der Ebenen durch Zeugenpunkte in schweren Flächen.

**Kalibrierung (Status: Skizze).** Für ungerades `q` und `A ⊂ Z_q` ohne 3-Progression ist `{(x, x+a, x+2a)}` lochfrei mit `k = q(|A|−1)`. Alle `3q` Ebenen sind partielle Permutationen der Größe `|A|`, `T = 0`, `ρ = 3 − 3|A|/q`. `C*` ist der Fall `A = {0,1}`; das passt zu `ρ = 9/4` bei `q = 8` in der Rohausgabe. Mit Behrend-Mengen ist `|A| = q^{1−o(1)}`. Also kann kein schnittlokales Argument `Δ ≥ q^{q−2+ε}` liefern, `ω` aber schon.

**Erster Schritt.** An `CA(340;4,6,4)` und `CA(4250;5,7,5)` alle Tripel `(p,F,c)` mit `m_F ≥ 3` nach W/L/E auszählen, dazu `s_ε` und die Zahl paralleler schwerer Flächen je dichtem Schnitt. Zusätzlich den Behrend-Schnitt für `q = 9, 11` mit dem vorhandenen `stats`-Code prüfen.

**Einschätzung.** Gering bis mittel. Lemma L und die Kalibrierung stehen sofort, aber der E-Zweig hat noch kein Werkzeug: Satz T greift bei verstreuten dichten 3-Blöcken nicht.

## Zuerst

Ansatz 1: Lemma S ist in einem kleinen Auftrag prüfbar, verbessert bei Erfolg die Konstante ohne neue Starrheitstheorie und zeigt, ob das verbleibende gute Gewicht in Doppelsternen und dichten Schnitten sitzt, also im E-Zweig von Ansatz 3.
