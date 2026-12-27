Außerhalb der Stufen. Entscheidungsdokument, kein Status. Eine einzige eigene Rechnung (§6.2, elementar aus zwei B-Aussagen), Belegart C bis zur Gegenlese.

# Lemma Z (R3, t = q): Bestandsaufnahme und Empfehlung

27.12.2026 · Opus (Claude Code) · Lesestand `main @ 2356f14` (nach Nachtrag 304, Nr. 414) · Auftrag: belastbare Karte des Beweisbaums und Empfehlung für den nächsten Angriff. Keine Skripte. `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst. Zusatz vom selben Tag (Stufe-Ä-Glieder, relative Fassung von `(Lin′_q)`): §8, Angriffspunkt 2 neu.

Gelesen: [THEOREMS](../THEOREMS.md) Nr. 283–316, 365–414; [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md) Nachträge 220–304, soweit Lemma Z; [Korollar 1b](LEMMA_Z_LS_NEON.md) §2 vollständig; [Gegenlese 1b](GEGENLESE_259_260_OPUS.md) A1–A4; [Konfliktpaare](R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md) §1 mit [Gegenlese K2](R3_TQ_GEGENLESE_266_297_GEMINI.md); Köpfe von [GROSS_OPUS](LEMMA_Z_GROSS_OPUS.md), [GROSS_PHANTOME](LEMMA_Z_GROSS_PHANTOME.md), [ST1Q_KLEIN](LEMMA_Z_ST1Q_KLEIN_OPUS.md), [Schichtstabilität](R3_TQ_SCHICHTSTABILITAET_ASTRA.md), [Glied Astra](LEMMA_Z_GLIED_ASTRA.md); [ANSAETZE](../ANSAETZE.md) Zeilen TQ-*.

---

## 0. Kurzfassung

1. **Der kleine Überschuss ist für Lemma Z entbehrlich (§6.2).** Opus' Präzisierung (c) zu Korollar 1b („die Schichtschranke wird schon ab `c_T = 1` gebraucht“, Nachtrag 262) übersieht die triviale Schranke `M(T) ≤ C(q,2)·c_T` aus Nr. 285 §1 (B). Mit ihr tragen alle Schichten mit `c_λ < ηQ/q³` zusammen höchstens `ηB/(2q)`. Das passt in den Schlupf von 1b. Damit genügt `(St_{1/q})` auf `Q/(21(C−2)q³) ≤ c_T ≤ 3(C−2)Q/q`. Der ganze Ast `c_T ≤ q − 3` (Nr. 404, 406, `(F_q)`, `(Lin_q)`, `(Lin′_q)`, `(Koh′_q)`, die Phantomsuchen in 4 und 5 Spalten) liegt unterhalb dieser Grenze. Für Lemma Z wird er nicht gebraucht. Dieselbe untere Grenze stand schon in K2 zu Nr. 285 (`Q/(8q³)`, B), ist aber nicht in die 1b-Kette übernommen worden.
2. **Die Reduktion Nr. 283 → 285 (Dot, B) ist mindestens so gut wie Korollar 1b, und sie ist älter.** Sie braucht ein einziges Ankerpaar und keine Geradeneinfachheit. Sie verlangt `M_λ < q·c_λ/(8C)` auf `Q/(8q³) ≤ c_λ ≤ 4CQ/q`. Schon die gemittelte Fassung genügt (§6.3). Ich empfehle, den Baum auf diese Route umzustellen (Route A in §3).
3. **Offen ist damit genau eine Schichtaussage im Fenster `c_T ∈ [Θ(Q/q³), Θ(Q/q)]`**, also im „großen Überschuss“. Sie zerfällt in (H1) Korang-3-Lifts, (H2) Korang-4-Lifts und (H3) Schichten ohne Liftstruktur. Kleiner Überschuss in Lift-Koordinaten (`δ′ = 1, 2`, `δ = 1`) liegt **im** Fenster; Nr. 414 und die Phantomfrage dort bleiben relevant.
4. **Alle bekannten Mechanismen für großes `M/c_T` brauchen einen echten Teilkörper.** Dazu gehören die Baer-Familie, das Baer-Phantom `q = 81` und die MRD-Phantome `(Ph_{s,h})`. Bei Primzahlen gibt es keinen bekannten Mechanismus mit wachsendem `M/c_T`. Korollar 1b und Route A gelten punktweise in `q`, also folgt Lemma Z für Primzahlen aus der Schichtaussage für Primzahlen allein.
5. **Die relative Fassung von `(Lin′_q)[c]` hängt nicht mehr am klassischen Problem (§8.1).** Sie verlangt die Aussage nur für gute Scheiben reiner Phantome. Dann bricht die Kette zur Linearität perfekter Codes: Kein bekannter Weg macht aus einem nichtlinearen langen Code ein Phantom. Die relative Fassung ist gleichwertig zu `(F_q)` selbst und bei `q = 11, 13` in gefesselten Fassungen rechnerisch angreifbar. Sie ist jetzt Angriffspunkt 2. Hält §6.2, ist sie für Lemma Z eine Versicherung und kein Pflichtglied.
6. **Route B ((St) + (FC₀)) parken.** (FC₀) ist nach Satz M (Nr. 375) die Ausschlussfrage selbst. Lokale Zählungen sind erschöpft, ebenso das 2×2-SDP (Nr. 387) und das 3-Punkt-SDP (Nachtrag 231). Hüllenmengen haben maximalen Überdeckungsverlust (Nr. 390). Über `L(S)` ist dort nichts zu gewinnen.

---

## 1. Empfehlung

### 1.0 Vorab, rein technisch (kein Angriffspunkt, keine neue Idee nötig)

- **Gegenlese von §6.2 und §6.3**, eine Seite Rechnung, aus anderer Modellfamilie. Hält sie, dann: Ast „kleiner Überschuss“ in `ANSAETZE.md` als *entbehrlich für Lemma Z* parken. Die Sätze bleiben gültig. Route A als Hauptkette eintragen. Zielaussage (St*) aus §1.1 als einzige offene Aussage der Kette führen.
- **Gegenlese der Nachträge 282 und 286** (Sätze A, C, D, E, G; Sätze 1, 2, 6, 7, Korollar 4, Lemma 8). Sie steht seit 26.12. aus. Angriffspunkt 1 baut direkt darauf auf.

### 1.1 Gemeinsame Zielaussage

> **(St\*)** Es gibt `θ = θ(C) > 0`, `η = η(C) > 0`, `K = K(C)` mit: Für alle `q ≥ q₀(C)` und jede blockierende Schicht `T ⊆ [q]^q`, `|T| = Q + c_T`, `ηQ/q³ ≤ c_T ≤ KQ/q`, gilt `M(T) < θ·q·c_T`.
>
> Für geradeneinfache Arrays reicht (St\*) für geradeneinfache `T` mit `M` über Abstand 2. Für beliebige Arrays braucht man (St\*) für duplikatfreie `T` mit Konflikten im Abstand ≤ 2. Zulässige Konstanten: Route A `θC + C/(2K) + η/2 < 1/2`, z. B. `θ < 5/(16C)` bei `K = 4C`, `η = 1/8`. Route C `θ + 1/(2K) + η/(2c) < 1/(3(c−2))` für `c ∈ (2, C]`, z. B. `θ = 1/(7(C−2))`, `K = 3(C−2)`, `η = 1/(21(C−2))`. Die gemittelte Fassung (§6.3) genügt ebenso.

`(St*)_p` bezeichnet (St\*) nur für Primzahlen `q`.

### 1.2 Angriffspunkt 1 (Astra; plausibel machbar): `(St*)_p` auf allen Lifts kleinen Korangs

**Zielaussage.** Für Primzahlen `p ≥ p₀(C)` gilt:
- (a) **Korang 3:** Für jede spannende Spaltenmenge `K ⊆ PG(2,p)` aus `p` Punkten und jede W-Schicht `W ⊆ F_p³` mit `1 ≤ δ′ ≤ K(C)` ist `τ_W ≤ f(δ′)`, unabhängig von `p`. Schon `τ_W = o(p)·δ′` genügt.
- (b) **Korang 4:** Dasselbe für W-Schichten in `F_p⁴` mit `1 ≤ δ ≤ K(C)·p`, und `τ_W ≤ θpδ`. Zuerst für `δ = 1`: kein reines Phantom (Lemma 8 in Nachtrag 286), sonst `M_W ≥ ⌊p/2⌋`.

**Warum hier.** Bei Primzahlen ist für `δ′ = 1` schon `τ_W ≤ 1` gezeigt (Korollar 2a, mit Balls Richtungssatz, C). Bei zwei reichen Spalten gilt `M ≤ 2c_T` (Satz 6, Blokhuis, C). Offen sind nur Spaltenmengen mit höchstens einer reichen Spalte und `δ′ ≥ 2`. Genau dafür sind die Werkzeuge über Primkörpern gemacht: Rédei-Polynome, Blokhuis (kleine blockierende Mengen), Ball (Richtungen), Stabilitätssätze für blockierende Mengen und Voloch (zweitgrößter vollständiger Bogen `≤ (44/45)p + 8/9`, [Dossier](DOSSIER_NETZE_PRIM_OPUS.md) L9). Ein Fehlschlag hier wäre selbst ein Befund: Er hieße, dass auch ohne Teilkörper `M/c_T` wachsen kann.

**Teilerfolg.** (a) vollständig für Primzahlen. Das schließt (H1) für Primzahlen und macht das Teilkörper-Kriterium zum Satz: Bei Korang 3 entsteht großes `M/c_T` nur über einem echten Teilkörper. Zweiter Teilerfolg: (b) bei `δ = 1` für alle Primzahlen (`(PH₄)_p`).

**Gegenprobe (High-risk; in der ersten Fassung eigener Punkt 3).** Die Teilkörper-Phantomfrage `(Ph_{s,h})` aus Nachtrag 286 §7 bleibt als Kontrollfrage zu Punkt 1 bestehen. Gemeint ist: reine Phantome von MRD-Codes in `M_h(F_s)` für festes `s` und unendlich viele `h`, mit `M ≥ (q−1)/(s−1)·c_T`. Gibt es sie, ist (St\*) für unendlich viele Primzahlpotenzen falsch, und die Schichtroute bleibt auf Primzahlen beschränkt. Ein erster Teilerfolg wäre, `(Ph_{3,3})` zu entscheiden; das volle Modell blieb nach 1500 s offen. Werkzeuge kommen aus der Rangmetrik: Gabidulin-Codes, Rangverteilung, Delsarte-Dualität.

### 1.3 Angriffspunkt 2 (neue Ideen; Versicherung): relative Fassung von `(Lin′_q)`

Herleitung und Fassungen stehen in §8.1. Dort steht auch, warum diese Fassung nicht mehr nachweislich klassisch schwer ist.

**Zielaussage.** Für Primzahlen `q` und `1 ≤ c ≤ q − 6` (mit `c + ⌊log₂ c⌋ ≤ q − 2`) gilt (Lin′_rel,1)[c]: In jedem reinen Phantom `S′` in `q − c + 1` Spalten, das aus einer fernen Schicht entsteht, gibt es Achsen `s, i, j, k`, so dass die Codes `S′ ∩ {x_s = 0, x_i = a}` GA sind und je ein Zeuge auf `j` und `k` PF über `i` ist. Mit Satz 4′ und Satz F folgt (F_q)[c].

Erster Schritt ist Dots Fassung (Dot_rel): eine gemeinsame Gruppenkarte aller Fasern an einer gezielt gewählten Achse `s`, nämlich der Sonderachse einer nicht-GA Scheibe. Dazu kommt das Lemma „gemeinsame Karte ⇒ Parallelität“ für gute Scheiben eines Phantoms.

**Warum hier.**
- **Keine Literaturwand mehr.** Die absolute Fassung ist mindestens so stark wie die Linearität perfekter Codes. Die relative darf die gemeinsame Struktur der Scheiben benutzen: gemeinsame Fasern der Länge `n − 2 ≥ 5`, Nichtverklebbarkeit (Satz 3a), Vererbung am Defekt (Satz F) und Ferne von jedem exakten OA (Satz S′). Keine bekannte Reduktion führt von ihr auf ein Literaturproblem zurück.
- **Nur ein Fall bleibt.** Satz P lässt nur eine gute Scheibe offen, die weder GA noch PF ist. Über Primkörpern ist kein solcher Code bekannt.
- **Übertragbar ins Fenster.** Dieselbe Phantomtechnik ist die offene Hälfte von (H2) bei `δ = 1`: Lemma 8 macht daraus eine reine Phantomfrage. Ein Argument „Phantom mit gemeinsamer Struktur ist unmöglich“ hilft also auch dort, wo Lemma Z es braucht.
- **Versicherung.** Hält §6.2, ist der kleine Überschuss für Lemma Z entbehrlich, und dieser Punkt ist nur eine Absicherung. Fällt §6.2, wird er Pflicht. Priorität deshalb nach Punkt 1.

**Teilerfolg.**
- Das Lemma „gemeinsame Karte an `s` ⇒ PF_s“ für gute Scheiben eines Phantoms (`n ≥ 7`). Es führt (Lin′_rel) auf (Dot_rel) zurück.
- Oder (Lin′_rel) für `c < (q−1)/2`, wo PF = GA ist: Die guten Scheiben langer Phantome sind linear.
- Oder rechnerisch einer der Fälle aus §8.1 (c): das Fenster um den GDR-Code bei `q = 11`, `n = 6` (Dots Punkt 2), oder die gefesselte 6-Spalten-Fassung bei `q = 11`, `c = 5`.

### 1.4 Angriffspunkt 3 (neue Ideen; schwer, High-risk im Ausgang): Struktursatz für (H3) über Primzahlen

**Zielaussage (Strukturlemma).** Für Primzahlen `q` und jede geradeneinfache blockierende Schicht `T` im Fenster aus §1.1 mit `τ(T) ≥ θqc_T` gibt es einen Teil `T′ ⊆ T` mit diesen Eigenschaften:
- `T′` trägt einen festen Anteil der Konfliktpaare;
- `T′` ist bis auf `o(qc_T)` Zeilen ein Lift `Λ⁻¹(W)` vom Korang `r ≤ r₀(C, θ)`.

Mit Angriffspunkt 1 folgt daraus `(St*)_p`.

**Warum hier.** (H3) ist die eigentliche Lücke. Alle bekannten Beispiele mit großem `M/c_T` sind Lifts:
- Baer und die MRD-Phantome;
- die Korang-`r`-Verklebung (Nr. 396).

Bei den übrigen Fernschichten bleibt `M/c_T` klein: Sternkette und Sternbrücke (Nr. 396) haben `M ≤ 2c_T`, die Zeugen bei `q = 7` (Nachtrag 270) erreichen 1,32.

Die direkten Wege sind gesperrt:
- Die gebrochene Kompression ist falsch (Nr. 379, Satz F). Ein Argument muss also die Ganzzahligkeit der Fasern benutzen.
- Ein einzelnes Bezugs-OA hilft nicht ((Ref_α) falsch, Nr. 396).
- Nah/fern (Satz S′) reicht nur bis `c_T ≤ q − 3`.

Neu wäre ein **inverser Satz**: Viele Abstand-2-Konflikte auf der Skala `q·c_T` erzwingen eine Untergruppenstruktur. Das ist ein Freiman- bzw. Balog–Szemerédi–Gowers-Satz über `F_p^q`, angewandt auf die Konfliktdifferenzen `a e_i + b e_j`.

Astras Schichtstabilität (Nr. 299, B) ist der passende Rahmen. Sie gibt `τ = o(qc)`, sobald eine Löschmenge mit kleinem Fehler- und Paarterm existiert. Gesucht ist also, diese Löschmenge zu erzwingen oder ihr Fehlen strukturell zu erklären. Nr. 301 zeigt, dass `B = o(c)` dafür zu stark ist.

**Teilerfolg.** Der Struktursatz für eine natürliche Teilklasse, etwa:
- Schichten, die in einer Richtung periodisch sind (Korang `q − 1`);
- `T = C₀ ∪ R` mit exaktem OA `C₀` (Nahklasse) bei `c_T` im Fenster.

Gleichwertig nützlich: ein Gegenbeispiel ohne Liftstruktur mit `M/c_T → ∞` bei Primzahlen. Damit wäre die Route über Schichten für Primzahlen beendet.

### 1.5 Nicht mehr verfolgen (für Lemma Z)

- Kleiner Überschuss `c_T ≤ q − 3` als **Pflichtglied**: Satz S′/N′ verfeinern, `(F_q)`, die **absolute** Fassung von `(Lin′_q)`, `(Koh′_q)`, freie Phantomsuchen in 4 und 5 Spalten (TQ-ST1Q-*). Grund: §6.2. Ausnahme: die relative Fassung als Versicherung (Punkt 2).
- (FC₀)/(KD)/(LV)_W und Route B insgesamt. Grund: §5, Zeilen 8–10.
- Weitere lokale Bilanzen, 2×2- und 3-Punkt-SDP. Grund: Nr. 314, 387, Nachträge 231, 243, 258.

---

## 2. Begriffe (wie im Repo)

- `n = q + 2`, `B = q^q`, `Q = q^{q−2}`.
- **Fensterarray:** `S ⊆ [q]^{q+2}` blockierend (Stärke `q`), `|S| = B + d`, `d = cQ ≤ CQ`.
- **geradeneinfach:** Mindestabstand ≥ 2.
- **Lemma Z:** Für jedes `C` und `q ≥ q₀(C)` gibt es kein geradeneinfaches Fensterarray. Daraus folgt `Δ(q) = ω(q^{q−2})`.
- **Sockel:** `d ≥ (4 − o(1))Q` für alle Arrays (Nr. 315, B). Nur `C > 4` ist also offen. Für geradeneinfache Arrays gilt zusätzlich `d/Q ≥ 4 + Ω(q^{−1/2})` ([Astra](LEMMA_Z_GLIED_ASTRA.md), C, erst ab `q > 10¹⁴` über 4).
- **Ankerschicht** `S_{e,λ} ⊆ [q]^q`: Ankerpaar `e`, Wert `λ ∈ [q]²`, Überschuss `c_λ`, `Σ_λ c_λ = d`.
- **Schicht** `T ⊆ [q]^q`: blockiert jede 2-Fläche (Stärke `q − 2`), `c_T = |T| − Q`.
- **Konflikte:** `M(T)` ist die Matchingzahl des Abstand-2-Graphen, `τ(T)` seine Knotenüberdeckungszahl, `M ≤ τ ≤ 2M`.
- **Korang-`r`-Lift:** `T = Λ⁻¹(W)`, `W ⊆ F_q^r` W-Schicht mit `|W| = q^{r−2} + δ`. Dann `c_T = δ·q^{q−r}` (`δ′` bei `r = 3`) und `q^{q−r}M_W ≤ M(T) ≤ τ(T) ≤ q^{q−r}τ_W`.
- **Reines Phantom:** Die doppelten Fasern gehen durch ein gemeinsames Wort außerhalb von `T`, und kein Korrekturmuster liegt in `T` (Nr. 286 alt, 305).

Statuskürzel in den Tabellen:
- **B**: Register, fremd gegengelesen.
- **B-r**: Rechnung, reproduziert.
- **C**: Handbeweis ungeprüft.
- **offen**, **falsch**.
- **entbehrlich**: Einschätzung dieses Dokuments.

---

## 3. Der Beweisbaum

```
Lemma Z (geradeneinfach, jedes C, q ≥ q₀(C))                                  offen
│  Sockel d ≥ (4−o(1))Q, alle Arrays (Nr. 315)                                     B
│
├── Route A: Teilkern Nr. 283 → Schichtreduktion Nr. 285 (auch nicht geradeneinfach) B
│     ⇐ (St*) auf Q/(8q³) ≤ c ≤ 4CQ/q, θ < 1/(8C) punktweise bzw. 5/(16C) gemittelt   offen
│
├── Route B: R′ (Nr. 302) → R″ (Nr. 371)                                          B
│     ⇐ (St) ∧ (FC₀)
│        (St): M < κq²c auf μQ/q² ≤ c ≤ KQ/q²                                   offen
│           Lifts F_q⁴: (St) ⇔ (St₄) (Nr. 379); (St₄) ⇐ (F₄) (Nr. 392)        B / offen
│        (FC₀) ⇔ (KD) (Nr. 372) ⇔ „kein Code mit (1−ε)B Wörtern“ (Nr. 375)     B / offen
│           ⇐ L(S) ≤ λB (S2a, Nr. 386) ⇐ (LV)_W                                  B / offen
│              (LV) global                                                        falsch
│              (LV)_W ⇔ Lemma Z auf der Hüllenklasse (Nr. 390 Satz B)             B
│
└── Route C: Korollar 1b (Nr. 393) = R″ + S2c unbedingt (Nr. 386)                   B
      ⇐ (St_{1/q}): M(T) < q c_T/(7(C−2)) auf 1 ≤ c_T ≤ 3(C−2)Q/q                  offen
         │   §6.2: untere Grenze auf Q/(21(C−2)q³) anhebbar                       C (dieses Dok.)
         │
         ├── kleiner Überschuss 1 ≤ c_T ≤ q−3                                  entbehrlich
         │     Satz S′, N′ (Nr. 404): ⇐ (F_q)                                     B
         │     (F_q) ⇐ (Lin_q) (Satz F, Nachtrag 267)                             C
         │        (Lin_q): wahr q = 5, 7 (Lit.); falsch q = 11 und p ≥ 11 (Nr. 402) B-r / Lit.
         │     (F_q) ⇐ (Lin′_q)[c], q prim (Korollar P1, Nr. 406)                  B, bedingt
         │        (Lin′_q)[c] ≈ Gruppenaffinität langer exakter OAs               offen
         │     q = p²: (Koh′_q)                                                   offen
         │        (U_q)                                                           falsch
         │
         └── großer Überschuss q−2 ≤ c_T ≤ 3(C−2)Q/q                               offen
               ├── (H1) Korang-3-Lifts, c_T = δ′q^{q−3}, δ′ ≤ 3(C−2)                offen
               │     Satz A, Lemma B, Satz C (282)                                  C
               │     Korollar D: Bogenspalten, M/c_T → 2δ′+2 (282)                  C
               │     Satz E / E1: Fernlinie, Baer M/c_T = O(√q) (282)               C
               │     Satz 1/2, Korollar 2a: δ′=1, rein ⇒ F_s-linear; q prim ⇒ τ_W ≤ 1 (286) C
               │     Satz 6 (q prim, zwei reiche Spalten ⇒ M ≤ 2c_T), Satz 7 (286)    C
               │     Char. 3: Lemma A/T/R, F3, F3a, H3, F3-2 (Nr. 414)              B
               │     Rest: F_s-linear mit kleinem s; ≤ 1 reiche Spalte; δ′ ≥ 3        offen
               ├── (H2) Korang-4-Lifts, c_T = δq^{q−4}, δ ≤ 3(C−2)q                  offen
               │     Satz S/N nah-fern für δ ≤ q−2 (Nr. 392)                       B
               │     Lemma 8: δ=1, rein ⇒ M_W ≥ ⌊q/2⌋ (286)                          C
               │     δ=1 ohne reines Phantom: q = 5, 7 (SAT ohne DRAT)                C
               │     MRD-Phantome (Ph_{s,h}) (Korang h+1)                            offen
               └── (H3) T ohne Liftstruktur                                         offen
                     Werkzeuge: Nr. 299 (Schichtstabilität), Nr. 307 (4b: M ≤ τ ≤ qc
                     bei Zentrenabstand ≥ 4), Nr. 292–297 (lineare Modelle τ = o(qc)) B
                     Satz G Zwei-Blatt (282): nur c_T < pq, unter dem Fenster         C
```

### 3.1 Glieder im Einzelnen

| # | Glied | Aussage (eine Zeile) | Status | Fundstelle |
|---|---|---|---|---|
| 0 | Lemma Z | kein geradeneinfaches Fensterarray für `q ≥ q₀(C)` | offen | [ANSAETZE](../ANSAETZE.md) Z. 137f.; Ziel 3 in STATUS |
| 0a | Sockel | `Δ ≥ (4−o(1))Q`, alle Arrays; `L_4` lässt `4+o(1)` zu | B | Nr. 315, 314 |
| 0b | Glied Astra | geradeneinfach: `d/Q ≥ 4 + 10⁻⁵/√q − 100/q` (`q ≥ 1000`) | C | [Glied Astra](LEMMA_Z_GLIED_ASTRA.md) |
| A1 | Teilkern | Code `K ⊆ S` gleicher Anker mit altem Abstand ≥ 3: `(q²−1)h + 2q²d ≥ (q−1)B`, also `Σ_λ M_λ ≥ (½−o(1))qQ` | B | Nr. 283; Nachtrag 88, 97 |
| A2 | Schichtreduktion | `M_λ ≤ C(q,2)c_λ`; `M_λ = o(qc_λ)` auf `Q/(8q³) ≤ c_λ ≤ 4CQ/q` ⇒ Lemma Z | B (K2) | Nr. 285; [Gegenlese](R3_TQ_GEGENLESE_266_297_GEMINI.md) K2; Nachtrag 89, 97 |
| B1 | R′ | (St) + Nabenarmut ⇒ Lemma Z | B | Nr. 302; Nachtrag 106f. |
| B2 | R″ | Nabenarmut entbehrlich: `Σ_λ M_λ ≥ cB` an einem von drei Ankerpaaren, sonst großer Code | B | Nr. 371; Nachtrag 233f. |
| B3 | (St) | `M < κq²c` auf `μQ/q² ≤ c ≤ KQ/q²` | offen | Nr. 302 |
| B4 | (St₄) | Lifts aus `F_q⁴`: (St) ⇔ `M_W = o(q²)` bei festem `δ` | B | Nr. 379 (Satz L) |
| B5 | (F₄) ⇒ (St₄) | keine fernen W-Schichten bei festem `δ` ⇒ (St₄) | B (Implikation), (F₄) offen | Nr. 392 |
| B6 | (FC₀) ⇔ (KD) | Überschuss nicht zu festem Anteil in K-armen Würfeln | B (Äquivalenz), offen | Nr. 372 (F4b) |
| B7 | Satz M | (KD) ⇔ kein Code mit `(1−ε)B` Wörtern in `S` | B | Nr. 375 |
| B8 | S2a | `L(S) ≤ λB` ⇒ (FC₀), (KD) | B | Nr. 386 |
| B9 | (LV)_W | `L ≤ κq²d` im Fenster | offen; ⇔ Lemma Z auf Hüllenklasse | Nr. 390 Satz B; Nachtrag 258 |
| C1 | Satz 1 | Unschärfe `(4+c+2L/B)M_max/B ≥ 2/3`; unbedingt `M_max ≥ c/(3(c−2))·B/q` | B | Nr. 393 |
| C2 | Korollar 1b | `(St_{1/q})` für `q ≥ q₀(C)` ⇒ Lemma Z | B | Nr. 393; [Gegenlese](GEGENLESE_259_260_OPUS.md) A3 |
| C3 | 1b′ | wie C2, untere Fenstergrenze `Q/(21(C−2)q³)` | C (§6.2) | dieses Dokument |
| K1 | Satz S′ | `c_T ≤ q−3`: `C₀ ⊆ T` oder `\|C₀∖T\| > (q−4)(q+1)/2 − c_T` | B | Nr. 404 |
| K2 | Satz N′ | `(St_{1/q})` auf `c_T ≤ q−3` ⇐ `(F_q)` | B | Nr. 404 |
| K3 | Satz F | `(Lin_q)` ⇒ `(F_q)` für festes `c` | C | [ST1Q_KLEIN](LEMMA_Z_ST1Q_KLEIN_OPUS.md) §4 |
| K4 | (Lin_q) | jedes exakte `OA(q³;3,5,q)` gruppenaffin | wahr `q = 5, 7` (Lit.); falsch `q = 11` (B-r), `p ≥ 11` (Lit.) | Nr. 402; Nachtrag 273 |
| K5 | Korollar P1 | `q` prim: `(Lin′_q)[c]` ⇒ `(F_q)` | B (bedingt) | Nr. 406 |
| K6 | (Lin′_q)[c] | jedes exakte OA der Länge `q − c` über einer Achse PF | offen | Nr. 406; Nachtrag 276f. |
| K7 | (Koh′_q), (U_q) | `q = p²`: Kohärenz offen; `(U_q)` falsch | offen / falsch (Rechnung) | Nachtrag 276 |
| H1a | Satz A | Korang-3-Lift geradeneinfach blockierend ⇔ W-Schicht | C | [GROSS_OPUS](LEMMA_Z_GROSS_OPUS.md) §2; Nachtrag 282 |
| H1b | Korollar D | Bogenspalten: `M/c_T ≤ τ̄/δ′ → 2δ′+2` ab `q ≥ 18(C−2)(3C−5)` | C | dto. §3.3 |
| H1c | Satz E, E1 | Ausnahmerichtungen auf einer Fernlinie; Baer `M/c_T = O(√q)` | C | dto. |
| H1d | Satz 1/2, Kor. 2a | `δ′ = 1`: Summenpunkt; rein ⇒ `F_s`-linear, `3 ≤ s ≤ √q`; `q` prim ⇒ `τ_W ≤ 1` | C | [GROSS_PHANTOME](LEMMA_Z_GROSS_PHANTOME.md); Nachtrag 286 |
| H1e | Satz 6, 7 | `q` prim, zwei reiche Spalten ⇒ `M ≤ 2c_T`; Kegelschnitt `τ_W ≤ 2δ′` | C | dto. |
| H1f | Nr. 414 | Lemma A/T/R, F3 (`q = 3^h ≥ 27`, kein reines 1-Phantom mit `B(W) ⊇ □`), F3a, H3, F3-2 | B | Nr. 414; Nachtrag 302, 304 |
| H1g | (H1) Rest | Korang 3, `F_s`-lineare `K` mit kleinem `s`, ≤ 1 reiche Spalte, `δ′ ≥ 3` | offen | Nachtrag 282, 286, 302 |
| H2a | Satz S/N (F_q⁴) | nah (`M_W ≤ δ`) oder fern; (St₄) ⇐ (F₄) | B | Nr. 392 |
| H2b | Lemma 8 | Normkurve, `δ = 1`: rein ⇒ `M_W ≥ ⌊q/2⌋` | C; kein Phantom `q = 5, 7` (SAT) | Nachtrag 286 |
| H2c | (Ph_{s,h}) | reines Phantom eines MRD-Codes in `M_h(F_s)` | offen (`(3,3)`: 26 Symmetrieansätze UNSAT) | Nachtrag 286 §7 |
| H3a | (H3) | allgemeines `T` | offen | Nachtrag 282 |
| H3b | Nr. 299 | Schichtstabilität: kleine Fehler- und Paarterme ⇒ `τ = o(qc)` | B | Nr. 299; Nr. 301 (B-Term) |
| H3c | Nr. 307 | Packungsseite: 2b relativ zu einem OA, 3a Phantome `M ≤ (m+1)q/2`, 4b `M ≤ τ ≤ qc` | B | Nr. 307 |
| H3d | Satz G | Zwei-Blatt, `c_T < pq` ⇒ nah, `M ≤ c_T` | C; unterhalb des Fensters (§6.2) | Nachtrag 282 |

---

## 4. Gegenbeispiel-Familien und als falsch bekannte Zwischenziele

### 4.1 Familien

| Familie | Daten | Widerlegt | Widerlegt nicht | Status / Fundstelle |
|---|---|---|---|---|
| **Baer-Familie** `q = r²`, `r ≥ 3` | `c_T = Q/q`, `M = τ = (√q+1)c_T` | `M = O(c_T)` (alte Datenlage `M/c_T ≤ 2,6`); `(St_{1/q})` für `q = r²` mit `r ≤ 7(C−2)`, also `q₀(C) > r²` (`q₀(3) ≥ 50`, `q₀(5) ≥ 362`) | `(St_{1/q})` asymptotisch (`√q = o(q)`), (St\*), Lemma Z | Korollar 4 C, Zeugen B-r für `r = 3…13`; Nachtrag 282, 286 |
| **Baer-Phantom** `q = 81`, `x ↦ x⁹` | reines Phantom, `M = τ = 10c_T` | den Satz nach F3a (alle `D_K ⊆ a□+b`) | F3a (`ggT(e,h) = 1`); `(St_{1/q})` asymptotisch | Dot K4, Nachtrag 304; Nr. 414 |
| **`C(a, θ)`** über `F₁₁`, `θ(z) = 6z + 7z⁶` (und `p ≥ 11`) | exaktes `OA(11³;3,5,11)`, nicht gruppenaffin | `(Lin_q)` ab `q = 11`; Satz F als Route | `(F_q)`; `(Lin′_q)` (die Codes sind PF) | Nr. 402 B-r; Nachtrag 273, 276 |
| **`C*`**, `q = p² ≥ 9` | nicht gruppenaffine MDS-Codes `5 ≤ n ≤ q` | `(Lin_q)` für Quadrate; `(Lin′)` hilft dort nicht | `(Koh′_q)` | Nr. 305 §7.2 |
| **Neons drei Familien** (Korang-`r`-Verklebung, Sternkette, Sternbrücke) | großer Komponentenradius gegen jedes OA | `(Ref_α)` für `α < α*` bzw. `< 1/2` | `(St_{1/q})`: alle haben `M ≤ τ ≤ 2c_T` | Nr. 396 |
| **Ferne Schichten, kleines `q`** | `q = 4, 5`: `M/c_T ≈ 2,5`; `q = 7`: 1,32; Sternbrücke `q = 5`: `M = 11 > 45/7` | `(St_{1/q})` bei kleinem `q` (Quantor `q₀`) | Asymptotik | Nr. 398 B-r; Nachtrag 264, 270 |
| **Achsenstern** | ferne Schicht ab `c_T = q − 2` bzw. `δ = q − 2` | Ausdehnung von S′ über `q − 3` (scharf) | `(St_{1/q})`, denn `M ≤ δ+1` | Nr. 392, 404 |
| **Reine 1-Phantome in `[q]⁴`** | `q = 7, 8, 9` | den Vierspaltentest für `(F_q)` | `(F_q)` | Nr. 399, 288 (d) |
| **Hüllenmengen / Paritätscode** | `L = (q+1)/2·q²d`, scharf | `(LV)` mit absolutem `κ` | Lemma Z | Nr. 390 Satz A, Nr. 394 |
| **Bau E** | `d ≤ 2B`, `κ ≥ q/4 − O(1)` | `(LV)` außerhalb des Fensters | — | Nr. 390 Satz C |
| **Profile I/II** | Zählprofile mit `L = Θ(q·q²d)`, alle 25 Bilanzen | Beweis von `(LV)_W` durch Bilanzen | (St) | Nachtrag 258 (C) |
| **Mulden- / Tiefmuldenprofil** | Zählbilder ohne (KD) | (KD) aus lokalen Bilanzen | — (Tiefmulde durch S2 getötet) | Nr. 375, 377, 386 |
| **2×2-SDP-Zeuge** | erfüllt das volle 2×2-Krawtchouk-SDP, verletzt (KD) | dieses Relax | andere 2-Punkt-Ungleichungen | Nr. 387 |
| **`L_4`-Zeuge** | `d = (4+O(q^{−1/2}))Q`, maximal nabenreich | jeden Beweis aus Daten mit ≤ 4 freien Spalten; Nabenarmut aus Zählungen | — | Nr. 314, 371 |
| **Gebrochene (St₄)** | `f = ½(1_L + 1_{L+s}) + δq⁻⁴`, `ν* = C(q,2)δ` | Kompression auf `F_q⁴` mit gebrochenem Matching | ganzzahlige (St₄) | Nr. 379 Satz K/F |

### 4.2 Als falsch bekannte oder ausgeschöpfte Zwischenziele

| Zwischenziel | Urteil | Fundstelle |
|---|---|---|
| `(LV)`: `L(S) ≤ κq²(\|S\|−B)` global | falsch (`κ = (q+1)/2` scharf) | Nr. 390, 394 |
| `(LV)_W` über Bilanzen | ausgeschlossen (Profile I/II) | Nachtrag 258 (C) |
| `(Ref_α)` in der für Nr. 307 Satz 2b brauchbaren Fassung | falsch | Nr. 396 |
| gebrochene Relaxation / Kompression von (St₄) | falsch | Nr. 379; TQ-ST-KOMPRESSION |
| `(Lin_q)` für `q ≥ 11`; `(U_q)` | falsch | Nr. 402; Nachtrag 276 |
| `M = O(c_T)` gleichmäßig | falsch ab `q = 9` | Baer-Familie |
| Ausdehnung von F3a auf alle `D_K ⊆ a□+b` | falsch | Nr. 414, K4 |
| Trichotomie (Überschuss 2) für `q < 23` | falsch (`q = 5`) | Nr. 414, K5 |
| „(FC₀) unbedingt bei `c = 4`“ | falsch als unbedingt | Nr. 386 |
| Nabenarmut aus Zählungen mit ≤ 4 freien Spalten | unerreichbar | Nr. 371 |
| Zweig (b) als Zwischenschritt | so stark wie Lemma Z | Nr. 366 |
| `(V_σ)` mit `σ ≥ C(q,2) − 1` | falsch (C) | TQ-ST1Q-V-GROSS |
| Lemma-T-Hebel, Polynommethode allein für reine Zentren | ausgeschöpft | TQ-ST4-LEMMAT, -MOMENTE |
| Vierspaltentest für `(F_q)` ab `q = 7` | entscheidet nichts | TQ-ST1Q-VIERSPALTEN |
| 3-Punkt-SDP | asymptotisch ungeeignet (`d/Q` fällt) | Nachtrag 231 |
| V1-Mittelung zu KV-L | Kappungsdecke `C₁ = 2` | Nachtrag 221 |

---

## 5. Schwierigkeit je offenem Glied

Skala:
- **T**: rein technisch.
- **M**: plausibel machbar.
- **S**: schwer, ohne bekanntes Äquivalent.
- **Ä**: gleichwertig zu oder stärker als ein bekanntes offenes Problem bzw. Lemma Z selbst.

| # | Glied | Stufe | Begründung |
|---|---|---|---|
| 1 | Gegenlese 282, 286; §6.2/6.3 dieses Dokuments | T | Lesearbeit, Rechnungen liegen vor |
| 2 | (H1) Korang 3, `q` prim | M | `δ′ = 1` erledigt (Kor. 2a), zwei reiche Spalten erledigt (Satz 6). Rest ist Fallarbeit mit Rédei/Blokhuis/Szőnyi/Voloch über Primkörpern; keine Teilkörper, also keine bekannten Hindernisse |
| 3 | (H1) Korang 3, `q = s^h`, kleines `s` | S, Risiko „falsch“ | hängt an `(Ph_{s,h})`; Charakteristik 3 bei `δ′ = 1` erledigt (F3); `δ′ ≥ 3` und `s ≥ 4` offen; eine Familie mit `Θ(q)` ist nicht ausgeschlossen |
| 4 | (H2) Korang 4, `δ = 1` | M | Lemma 8 macht daraus eine reine Phantomfrage; nah/fern (Nr. 392) liegt vor; `q = 5, 7` gerechnet |
| 5 | (H2) Korang 4, `1 ≤ δ ≤ Kq` | S | Satz S ist für `δ ≥ q − 2` leer, Achsensterne sind dort fern (aber mit kleinem `M`); es braucht ein Argument jenseits von nah/fern |
| 6 | (H3) allgemeines `T` | S | Kern von (St\*). Gebrochene Relaxation falsch, Bezugs-OA-Route falsch, Satz S′ nur bis `q − 3`. Kein bekanntes offenes Problem ist als gleichwertig nachgewiesen. Die Aussage ist eine Stabilitätsaussage für Überdeckungen der Stärke `q − 2` mit Überschuss `Θ(Q/q³)` bis `Θ(Q/q)`; Vergleichbares (Stabilität fast-MDS, Removal-Lemmata für Hyperwürfel) ist nach dem Methodenscreening (Nachtrag 220) nicht in der Literatur |
| 7 | (St) (Route B) | S | um den Faktor `q` schwächer als (St\*), aber nutzlos ohne (FC₀) |
| 8 | (FC₀) / (KD) | Ä | Satz M (Nr. 375): für ein festes Array gleichwertig zur Ausschlussfrage; Zählungen, Bilanzen, 2×2- und 3-Punkt-SDP ausgeschöpft |
| 9 | (LV)_W | Ä | auf der Hüllenklasse gleichwertig zu Lemma Z (Nr. 390 Satz B); Hüllenmengen sättigen `L` |
| 10 | Z-T (Stabilitätssatz lateinischer Hyperwürfel) | Ä (Teilklasse) | Lemma Z auf der Hüllenklasse; bewiesen periodisch-linear bis Rang 7, rangunabhängig offen |
| 11 | `(F_q)` / `(Lin′_q)[c]`, `q` prim | absolut Ä, relativ S; entbehrlich | absolut: für festes `c` und große Primzahlen gleichwertig zur Gruppenaffinität langer exakter OAs, mindestens so stark wie die Linearität perfekter `(q+1, q^{q−1}, 3)_q`-Codes (Nr. 406; Offenheit nur von GDR behauptet). Relativ (nur gute Scheiben eines Phantoms): gleichwertig zu `(F_q)[c]`, keine Reduktion auf ein Literaturproblem bekannt (§8.1) |
| 12 | `(Koh′_q)`, `q = p²` | S, entbehrlich | schon relativ formuliert; ohne Werkzeug; `(U_q)` falsch; §6.2 macht sie unnötig (§8.2) |
| 13 | Nicht geradeneinfache Arrays | M bis S | Route A deckt sie ab, sobald (St\*) für duplikatfreie Schichten mit Abstand-≤2-Konflikten gilt; Abstand-1-Paare sind in Schichten harmlos (Nr. 285 bucht sie mit) |

---

## 6. Umgehungsrouten: Spielräume in Korollar 1b

### 6.1 Was 1b benutzt

Der Beweis (Nr. 393, [Neon](LEMMA_Z_LS_NEON.md) §2) hat drei Bausteine.

1. **Untere Schranke.** R″ streicht die Matchings in drei disjunkten Ankerpaaren; der Rest ist ein Code mit Abstand ≥ 3. Mit dem *unbedingten* Teil von S2c folgt `M_max ≥ c/(3(c−2))·B/q − O_c(B/q²)`, und zwar für das **maximierende** der drei Ankerpaare.
2. **Obere Schranke**, über die `q²` Schichten dieses Ankerpaars:
   - (i) Schichten mit `c_λ = 0` tragen 0.
   - (ii) Fensterschichten tragen nach `(St_{1/q})` höchstens `θcB/q`.
   - (iii) Schwere Schichten `c_λ > KQ/q`: Nach Markov sind es höchstens `cq/K`, je `M ≤ (Q+c_λ)/2`, zusammen `≤ cB/(2Kq) + cB/(2q²)`.
3. **Widerspruch**, wenn `θ + 1/(2K) < 1/(3(c−2))` mit Rand für `O(1/q)`. Bei `θ = 1/(7(C−2))` und `K = 3(C−2)` steht `13/42` gegen `14/42`.

Gebraucht wird also nur die **Summe** über die Schichten **eines** Ankerpaars, **für jedes `q` einzeln**, und nur für `q ≥ q₀(C)`.

### 6.2 Spielraum 1: untere Fenstergrenze (Rechnung, Belegart C)

**Hilfsschranke (Nr. 285 §1, B).** Für jede duplikatfreie blockierende Schicht `T ⊆ [q]^q` gilt `M(T) ≤ C(q,2)·c_T`. Beweis: Jede Matchingkante wird einem Spaltenpaar `I` zugeordnet, das ihren Unterschiedsträger enthält. Auf `I` liegen die Kanten in Projektionsfasern; eine Faser mit `m ≥ 1` Zeilen trägt höchstens `⌊m/2⌋ ≤ m − 1` Kanten. Die Summe über die Fasern ist `c_T`.

**Rechnung.** Sei `η > 0`. Schichten mit `1 ≤ c_λ < ηQ/q³` (höchstens `q²` Stück) tragen zusammen

`Σ M_λ ≤ q² · (q²/2) · ηQ/q³ = ηqQ/2 = η·B/(2q)`.

Das ist eine vierte Klasse (iv) in Schritt 2. Der Widerspruch braucht dann `θ + 1/(2K) + η/(2c) < 1/(3(c−2))` für alle `c ∈ (2, C]`. Mit `θ = 1/(7(C−2))`, `K = 3(C−2)` bleibt der Schlupf `1/(42(C−2))`. Wegen `c > 2` ist `η/(2c) < η/4`. Mit `η = 1/(21(C−2))` verbraucht (iv) die Hälfte des Schlupfs; die andere Hälfte deckt die `O(1/q)`-Glieder für `q ≥ q₀(C)`. Der Fall `c ≤ 2` ist unberührt: Dort ist `M_max ≥ B/15`, und durch Nr. 315 ist er ohnehin leer.

**Ergebnis (Korollar 1b′, C).** Lemma Z folgt aus `(St_{1/q})` eingeschränkt auf `Q/(21(C−2)q³) ≤ c_T ≤ 3(C−2)Q/q`. Wegen `Q/q³ = q^{q−5}` liegt die neue untere Grenze für `q ≥ q₁(C)` weit über `q − 3`. Zum Beispiel `C = 5`, `q ≥ 9`: `9⁴/63 > 104 > 6`.

**Folgen.**
- (a) Der Ast „kleiner Überschuss“ (Nr. 404, 406, `(F_q)`, `(Lin′_q)`, `(Koh′_q)`) ist für Lemma Z entbehrlich. Ebenso Neons Restintervall `q ≤ c_T < (2+α)q − 7` (Nachtrag 263) und die Lücke `1 ≤ c_T < q` aus Dots K2 zu (Ref_α) (Nachtrag 264).
- (b) Opus' Präzisierung (c) in [GEGENLESE_259_260_OPUS](GEGENLESE_259_260_OPUS.md) A3 ist überholt. Dort heißt es, bis zu `q²` Schichten zu je `M ≤ Q/2` ergäben `B/2`. Das stimmt, vergisst aber `M ≤ C(q,2)c_T`.
- (c) In Lift-Koordinaten (`c_T = δq^{q−r}`) heißt die Grenze `δ ≥ ηq^{r−5}`. Bei Korang 3, 4 und 5 bleibt also jedes `δ ≥ 1` im Fenster. Kleines `δ′` bzw. `δ` (Nr. 414, Lemma 8, (F₄) bei `δ = 1`) ist weiter nötig; nur kleines `c_T` in absoluten Zahlen entfällt.
- (d) Satz G (Zwei-Blatt, `c_T < pq`) liegt unter dem Fenster und trägt nichts mehr bei.

### 6.3 Spielraum 2: Mittelung über `T` und Route A

**Gemittelte Fassung.** 1b braucht nicht `M(T) < θqc_T` für jedes `T`, sondern für jedes Fensterarray und jedes der drei Ankerpaare nur

`Σ_{λ : ηQ/q³ ≤ c_λ ≤ KQ/q} M_λ ≤ θ·q·Σ_λ c_λ`.

**Route A (Nr. 283 → 285, B) leistet dasselbe einfacher.**
- Nr. 283 gibt für **jedes** feste Ankerpaar `Σ_λ M_λ ≥ (½ − o(1))qQ`.
- Schwere Schichten (`c_λ > KQ/q`) tragen `≤ CqQ/(2K) + CQ/2`.
- Kleine Schichten (`c_λ < ηQ/q³`) tragen `≤ ηqQ/2`.
- Fensterschichten tragen unter der gemittelten Fassung `≤ θCqQ`.
- Widerspruch bei `θC + C/(2K) + η/2 < 1/2`, also z. B. `θ < 5/(16C)` mit `K = 4C`, `η = 1/8`.

Das ist die Rechnung aus K2 zu Nr. 285 mit Summe statt Einzelschranke.

Vorteile gegenüber 1b:
- ein Ankerpaar statt drei;
- keine Geradeneinfachheit, kein S2c;
- die Schranke steht seit Nachtrag 97 auf B.

Nachteil: Die Konstante ist bei `C` nahe 2 schlechter. Durch den Sockel `C > 4` spielt das keine Rolle.

**Was die Mittelung kauft.** Keine bekannte Familie verletzt die punktweise Fassung asymptotisch. Die Mittelung ist eine Reserve für den Fall, dass die Gegenprobe zu Angriffspunkt 1 (`(Ph_{s,h})`) eine Teilkörperfamilie mit `M/c_T = Θ(q)` liefert. Dann müsste man zeigen, dass ein Fensterarray keinen festen `c`-gewichteten Anteil seines Überschusses in solchen Schichten tragen kann. Das ist eine Kopplungsaussage zwischen Schichten (vgl. Nr. 370). Ein Werkzeug dafür gibt es noch nicht.

### 6.4 Spielraum 3: nur Primzahlen

Korollar 1b und Route A gelten punktweise: Gilt die Schichtaussage bei einem `q ≥ q₀(C)`, so ist dort das Fenster leer. Also gilt:

`(St*)_p` für alle Primzahlen `p ≥ p₀(C)` ⇒ Lemma Z für Primzahlen ⇒ `Δ(p) = ω(p^{p−2})` längs der Primzahlen.

Das ist für R3 ein vollwertiger Satz über unendlich viele `q`.

Was die Einschränkung bringt:
- Alle bekannten Mechanismen mit wachsendem `M/c_T` brauchen einen echten Teilkörper `F_s ⊊ F_q`. Das sind die Baer-Familie, das Baer-Phantom, die `F_s`-linearen reinen Phantome (Korollar 2a) und die MRD-Phantome.
- Für Primzahlen fallen sie alle weg.
- Es bleiben nur Befunde bei kleinem `q` mit festem Verhältnis (2,6 bei `q = 5`, 1,32 bei `q = 7`).
- Der Kleinüberschuss-Ast, der bei Primzahlen an `(Lin′_p)` hinge, ist nach §6.2 ohnehin entbehrlich.

### 6.5 Spielraum 4: großes `q₀`

Großes `q₀` steckt schon im Quantor. Bekannt ist `q₀(C) > r²` für Primzahlpotenzen `r ≤ 7(C−2)` (Baer). Für Primzahlen ist keine untere Schranke an `p₀(C)` über die kleinen Fälle hinaus bekannt.

Die Konstanten lassen sich verschieben (Route C: `θ + 1/(2K) + η/(2c) < 1/(3(c−2))`). Ein breiteres Fenster (großes `K`) erlaubt `θ` bis knapp `1/(3(C−2))`. Mehr ist mit S2c nicht zu holen; der Faktor 6 aus „drei Paare, zwei Endpunkte“ ist strukturell.

### 6.6 Spielraum 5: ein einzelnes `C` (Teilziel „Faktor 4“)

Lemma Z mit einem festen `C = 4 + ε` wäre schon neu: Es läge über der Ecke (Nr. 315) und über der Methodengrenze `L_4` (Nr. 314).

Gebraucht wird dafür:
- Route C: `θ < 1/(3(2+ε)) − 1/(2K) − η/8`, also knapp `1/6`;
- Route A: `θ < 5/(16(4+ε)) ≈ 0,078`.

Die Baer-Familie stört eine feste Konstante nur bis `√q + 1 < θq`, also `q ≳ 1/θ²`.

**Teilerfolg-Maß für alle drei Angriffspunkte.** Die Aussage `(St*)` mit festem `θ` für ein `C > 4` ist die kleinste Fassung, die ein neues R3-Ergebnis gibt.

### 6.7 Spielraum 6: andere Kombination mit (FC₀) / `L(S)`

Satz 1 (1) interpoliert. Aus `L(S) ≤ λB` folgt `M_max ≥ 2B/(3(4 + C + 2λ))`. Damit genügt die Schichtschranke `M ≤ γc_T` mit `γ ≈ q²/(3Cλ)`. Bei `λ = q^{1−β}` hieße das `M/c_T ≲ q^{1+β}/(3C)`: Jede Potenzersparnis bei `L` lockert die Schichtaussage um `q^β`.

Das hilft nicht. Hüllenmengen (`S` in einem lateinischen Hyperwürfel) haben im Fenster `L ≥ H₀ ≥ (q−1)B − d = Θ(qB)` (Nr. 390 Satz B), also `λ = Θ(q)`. Jede Route über `L` muss die Hüllenklasse auf der Schichtseite töten. Dort gilt Lemma Z ⇔ Z-T, rangunabhängig offen.

Route B lohnt erst wieder, wenn ein Struktursatz über Codes mit `(1−ε)B` Wörtern und Abstand 3 im Array vorliegt (Satz M).

### 6.8 Spielraum 7: nicht geradeneinfache Arrays

Route A (Nr. 285) setzt keine Geradeneinfachheit voraus. Mit (St\*) für duplikatfreie Schichten, Konflikte im Abstand ≤ 2, folgt Lemma Z für **alle** Arrays. Damit wäre der in `ANSAETZE.md` (Z. 138) offene Fall miterledigt. Route C kann das nicht.

---

## 7. Belegart dieses Dokuments

- §§3–5 geben den Status der Fundstellen wieder. Bei Abweichung gilt die Fundstelle.
- Die Stufen in §5 sind Einschätzungen.
- §6.2 und §6.3 sind eigene, elementare Rechnungen. Sie bauen auf Nr. 285 §1 (B), Nr. 283 (B) und dem Beweis von Nr. 393 (B) auf. Belegart C; vor jeder Registeränderung braucht es eine Gegenlese aus anderer Modellfamilie.
- Literaturhinweise in §1.2 (Blokhuis, Ball, Szőnyi, Voloch) sind Zeiger aus dem Repo (Nachtrag 286, [Dossier](DOSSIER_NETZE_PRIM_OPUS.md)), nicht neu geprüft.
- Dasselbe gilt für Freiman/Balog–Szemerédi–Gowers in §1.4 und die Rangmetrik in §1.2: Sie sind als Werkzeugvorschlag gemeint, nicht als Beleg.
- §8 (Zusatz) enthält keine neue Rechnung. Der „Kollaps“ (relative Fassung ⟺ `(F_q)[c]`) ist rein logisch aus Satz P. Die Einschätzung „keine bekannte Reduktion“ ist ein Befund über das Repo und die zitierte Literatur, kein Beweis. Die Größen in §8.1 (c) und §8.2 (c) sind Abschätzungen, nicht gerechnet. Die Literaturfragen sind ungeprüft formuliert.

---

## 8. Zusatz: Glieder der Stufe Ä – relative Fassung, Beleglage, kleine Fälle

Zusatzauftrag vom 27.12. Er betrifft alle Glieder, die §5 als **Ä** einstuft (Zeilen 8–11), dazu `(Koh′_q)` (Zeile 12, Stufe S). Je Glied: (a) welche Fassung der Beweis braucht, (b) worauf „offen“ beruht, (c) kleine Fälle. Ich rechne nichts; Größen sind Abschätzungen. Gelesen dafür: [LIN_STRICH](LEMMA_Z_LIN_STRICH_OPUS.md) §§0–7, [Gegenlese Dot](GEGENLESE_LIN_HALL_DOT.md) Teil A und Teil 2, Abnahme 2 Nachträge 273, 276, 277.

### 8.1 `(Lin′_q)[c]`, `q` prim (Nr. 406, Nachträge 276/277)

**(a) Welche Fassung braucht der Beweis?**

Die Kette ist: ferne Schicht `T` mit `c_T = c` ⇒ reines Phantom `S′` in `n ≥ q − c + 1` Spalten (Nr. 287, Lemma E′, Nr. 305 Satz 2a) ⇒ nach Satz F eines in genau `n = q − c + 1 ≥ 7` Spalten ⇒ Widerspruch, falls die guten Scheiben passend strukturiert sind (Satz P, Satz 4′). Die Annahme wird nur auf gute Scheiben **dieses** Phantoms angewandt. Die relative Fassung lautet:

> **(Lin′_rel)[c]** (`q` prim, `1 ≤ c ≤ q − 6`, `c + ⌊log₂ c⌋ ≤ q − 2`). Ist `S′ ⊆ [q]^{q−c+1} ∖ {0}` ein reines Phantom, das nach Satz 2a und Satz F aus einer fernen Schicht mit `c_T = c` entsteht, so ist jede gute Scheibe von `S′` über einer Achse PF.

Schwächer, und für den Beweis genügend, ist die **Ein-Achsen-Fassung** (Satz 4′, in `B_{\{s\}}` nach Satz F):

> **(Lin′_rel,1)[c]** In einem solchen `S′` gibt es paarweise verschiedene Achsen `s, i, j, k` mit diesen Eigenschaften: Die `q − 1` Codes `S′ ∩ {x_s = 0, x_i = a}` (`a ≠ 0`) sind GA, und je ein Code `S′ ∩ {x_s = 0, x_j = b}` bzw. `S′ ∩ {x_s = 0, x_k = b′}` ist PF über `i`.

Das sind `q + 1` exakte OAs der Länge `q − c − 1`. Alle liegen in der einen Hyperebene `{x_s = 0}` durch den Defekt.

Sie haben eine Struktur gemeinsam, die beliebige exakte OAs nicht haben:
1. **Gemeinsame Fasern.** Zwei gute Scheiben auf Achsen `j ≠ k` schneiden sich in einem exakten OA der Länge `n − 2 ≥ 5`. Das ist der Hebel von Lemma K.
2. **Nichtverklebbarkeit.** Die `q − 1` guten Scheiben einer Achse kleben nie zu einem exakten OA zusammen (Nr. 305 Satz 3a).
3. **Vererbung am Defekt.** Die Verkürzungen auf `x_s = 0` sind wieder gute Scheiben eines reinen Phantoms (Satz F). Die Fessel wandert also mit, wenn man Spalten abbaut.
4. **Zählung.** `T` ist weit von jedem exakten OA (Satz S′: `|C₀ ∖ T| > (q−4)(q+1)/2 − c`, mit Lemma A′ für die Schatten). Die Scheiben lassen sich also auch nicht näherungsweise zu einem exakten OA ergänzen.

**Beobachtung (Kollaps).** (Lin′_rel)[c] ist gleichwertig zu (F_q)[c], also dazu, dass es keine ferne Schicht mit `c_T = c` gibt. In die eine Richtung folgt das aus Satz P. In die andere: Ohne ferne Schicht gibt es kein solches Phantom, und die Aussage gilt leer. Dasselbe gilt für (Lin′_rel,1). Die relative Fassung ist also kein Hilfssatz mehr, sondern das Ziel selbst, umformuliert in die Struktur, die ein Beweis benutzen darf. Das ist rein logisch und braucht keine Gegenlese über Satz P hinaus.

**Ist sie noch nachweislich so schwer wie das offene Problem? Nein, die Äquivalenz fällt weg.**

Die Härte der absoluten Fassung kommt aus ihrer Allgemeinheit. Jede 5-spaltige Verkürzung eines perfekten `(q+1, q^{q−1}, 3)_q`-Codes ist Verkürzung *irgendeines* exakten OA der Länge `q − c`, und (Lin′) gilt für alle diese OAs. Mit KKÖ III.6 folgt daraus die Linearität des perfekten Codes (Nachtrag 276; Dot hat das Argument nachvollzogen).

Für die relative Fassung müsste man aus einem nichtlinearen langen Code ein reines Phantom bauen, das ihn als gute Scheibe trägt. Eine solche Konstruktion ist nicht bekannt, und drei Befunde sprechen gegen sie:
- Satz 3a: die Scheiben einer Achse kleben nie;
- Satz P: ein Phantom aus lauter GA- und PF-Scheiben ist unmöglich;
- die SAT-Fenster (LIN_STRICH §4.3): Selbst um lineare Bezugs-OAs entsteht in den Fenstern kein Phantom.

Umgekehrt widerlegt ein nichtlinearer perfekter Code nur die absolute Fassung. Damit gibt es keine bekannte Reduktion, in keine Richtung. Die richtige Stufe für (Lin′_rel) ist **S**: schwer, ohne bekanntes Äquivalent, Schwierigkeit gleich der von (F_q)[c]. Leichter ist sie damit nicht bewiesen, nur nicht mehr nachweislich klassisch.

**Dots Vermutung** (Nachtrag 277, Teil 2, Punkt 1: eine gemeinsame Gruppenkarte aller Fasern an einer gezielt gewählten Achse genügt). Relativ formuliert:

> **(Dot_rel)** Es gibt eine Achse `s`, über der die Fasern `S′ ∩ {x_s = v, x_j = b}` aller guten Scheiben in **einer** Umbenennung der Spalten `≠ s` GA sind (die Untergruppen dürfen von `(v, j, b)` abhängen).

Einordnung:
- **Zwischen den Fassungen.** (Dot_rel) liegt zwischen „alle Scheiben F_s“ (Korollar F2, ohne Kohärenz zu schwach) und „alle Scheiben PF_s“ (Satz 4′ reicht).
- **Was fehlt.** Zu Satz 4′ fehlt nur die **Parallelität**, also gleiche Untergruppe je Scheibe über `x_s`. In Satz 4′ kommt sie aus den Zeugen (Schritt „Parallelität“: `K_a = K_{a′}`). Für (Dot_rel) müsste sie aus den gemeinsamen Fasern (1) folgen.
- **Nächster Schritt.** Ein Lemma „gemeinsame Karte an `s` ⇒ PF_s für gute Scheiben eines Phantoms, `n ≥ 7`“. Es ist plausibel technisch und ein Teilerfolg für sich: Es würde (Lin′_rel) auf (Dot_rel) zurückführen.
- **Gezielte Achse.** Sie ist im Beweis von Satz P schon vorgezeichnet: `s` als Sonderachse einer nicht-GA Scheibe.
- **Prüfstein.** Dots Hinweis auf die Querfasern einer nicht-PF-Scheibe trifft genau den einzigen Fall, den Satz P offenlässt: eine gute Scheibe, die weder GA noch PF ist.

**(b) Worauf stützt sich „offen“?**

| Aussage | Stand | Quelle |
|---|---|---|
| (Lin′)[c] ⇒ Linearität perfekter `(q+1, q^{q−1}, 3)_q`-Codes (über KKÖ Thm III.6) | **geprüft**: Dot hat Thm III.6 im Volltext nachgeschlagen (Primalphabet, zwei orthogonale lateinische Hyperwürfel, `k ≥ 4`, lineare Würfelpaarungen) und die Anwendung nachvollzogen | Nachtrag 277; [Dot](GEGENLESE_LIN_HALL_DOT.md) Teil A |
| Für `c < (q−1)/2`: PF ⟺ GA (Lemma R) | **geprüft** (Gegenlese Dot; Schärfe-Korrektur: erst ab `p ≥ 7` bzw. 11). Rédei bzw. Lovász–Schrijver nur zitiert, für `p = 11, 13` erschöpfend nachgerechnet | Nachtrag 276/277 |
| (Lin_q) falsch für `p ≥ 11` (`C(a, θ)`) | **geprüft** (eigene Rechnung, Nr. 402) | Nachtrag 273 |
| (Lin_q) wahr für `q = 5, 7` (vollständige Klassifikation) | **nur zitiert** (GDR nach Kokkala–Östergård, KKÖ) | Nachtrag 273 |
| Linearität perfekter `(p+1, p^{p−1}, 3)_p`-Codes für Primzahlen `p ≥ 11` ist **offen** (Heden 2008 teilweise) | **nur behauptet** (GDR §2), im Repo nicht nachgelesen | GDR-PDF, Nachtrag 276 |
| Die bekannten nichtlinearen Codes über Primkörpern sind genau die Orthomorphismen-Konstruktionen | **nur behauptet** (GDR §1–2, „nicht nachgelesen“) | LIN_STRICH §4.1 |
| (Lin′_rel)[c] / (F_q)[c] offen | eigener Stand des Repos: kein Beweis, kein Gegenbeispiel; Fenster UNSAT, freie Suche in `[11]⁴` offen | LIN_STRICH §4.3 |

Die Einstufung **Ä** der absoluten Fassung ruht also auf einer geprüften Implikation und einer **ungeprüften Offenheitsbehauptung**. Die relative Fassung hängt an keiner Literaturbehauptung.

**Literaturfrage (ein Satz, für die Literaturwache):**

> Ist für Primzahlen `p ≥ 11` bekannt (bewiesen, widerlegt oder ausdrücklich als offen ausgewiesen, jeweils mit Fundstelle), ob jeder Code mit Parametern `(N, p^{N−2}, 3)_p` und `(p+1)/2 < N ≤ p + 1` – insbesondere jeder perfekte `(p+1, p^{p−1}, 3)_p`-Code – nach spaltenweiser Symbolumbenennung linear ist, und gibt es über Primkörpern überhaupt einen nichtlinearen solchen Code mit `N ≥ 5`, der nicht von der Orthomorphismen-Form `{(z, x, z + Σx, θ(z) + Σβ_r x_r)}` ist?

(Der zweite Halbsatz ist der Fall „weder GA noch PF“, also der einzige, der Satz P entgeht. Wenn nur ein Satz geht, ist er der wichtigere.)

**(c) Kleine Fälle.**

Es gibt eine Gegenläufigkeit. Kleines `c` heißt viele Spalten (`n = q − c + 1`), und genau dort ist die Rechnung unerreichbar. Erreichbar ist nur der Rand `c ≈ q − 6`, also `n = 7`, und die Grenzfälle `n = 6, 5` darunter, wo Satz P nicht mehr greift.

Zum Maßstab: Die freie Suche nach reinen 1-Phantomen in `[11]⁴` (14 641 Zellen) blieb nach 40–60 min offen. Fensterproben in 5 Spalten mit Platte `{0, 1}` (`2·11⁴ ≈ 2,9·10⁴` freie Zellen) liefen 2–4 min, bei `q = 13` rund 7 min.

| Fall | relevant für | Objekt | Größe (freie Zellen) | Einschätzung |
|---|---|---|---|---|
| `q = 11`, `c = 6`, `n = 6`: Fenster um den GDR-Code der Länge 6 (nicht GA, PF), Platte `{0,1}` quer bzw. längs zur Sonderachse | Dots Punkt 2 (Grenze `n = 6`); (F_11)[6] (Nr. 287 erlaubt `c ≤ 7`) | reines Phantom in `[11]⁶`, außerhalb der Platte = GDR6 | `2·11⁵ ≈ 3,2·10⁵`; `15·11⁴ ≈ 2,2·10⁵` Genau-eins-Bedingungen | entscheidbar, geschätzt Stunden (Faktor ~11 über §4.3) |
| `q = 11`, `c = 5`, `n = 7`: (Lin′_rel,1) in `B_{\{s\}}`, 6 Spalten: Scheiben einer Achse `i` linear vorgegeben (GRS-Klassen der Länge 5, wenige), Hyperebene `x_i = 0` frei | erster Fall, in dem Satz P greift und GDR6-Scheiben möglich sind | Phantom in `[11]⁶` mit gefesselter Achse | `11⁵ ≈ 1,6·10⁵` je Vorgabe; Zahl der Vorgaben klein nach Synchronisation (Satz 4′), sonst groß | entscheidbar je Vorgabe (Stunden); vollständig nur mit Symmetriereduktion |
| `q = 11`, `c = 5`, `n = 7`: Fenster um einen linearen Code der Länge 7 | Gegenstück zu §4.3 in 7 Spalten | Phantom in `[11]⁷` | `2·11⁶ ≈ 3,5·10⁶` | Grenzfall, Tage, ohne Garantie; mit Translationssymmetrie `F_11⁵` reduzierbar |
| `q = 13`, `c = 7`, `n = 7`: Fenster um `C(β, θ)` der Länge 7 (= `(13+1)/2`, Lemma R scharf) | erster Fall mit langem nichtlinearen PF-Code als Scheibe | Phantom in `[13]⁷` | `2·13⁶ ≈ 9,7·10⁶` | außer Reichweite ohne neue Fessel |
| `c ≤ 4` bei `q = 11` (`n ≥ 8`) | eigentlicher Fall „festes `c`, `q` groß“ | `11⁸ ≈ 2,1·10⁸` Zellen | — | außer Reichweite |

`q = 7` ist kein Testfall: (Lin_7) gilt nach Klassifikation, also auch die relative Fassung.

### 8.2 `(Koh′_q)`, `q = p²` (Nachtrag 276, LIN_STRICH §2.6)

**(a)** `(Koh′_q)` ist schon relativ formuliert: eine Aussage über reine Phantome in `n ≥ 7` Spalten mit faseraffinen guten Scheiben (Korollar F2). Ein bekanntes offenes Problem als Äquivalent gibt es nicht, deshalb Stufe S, nicht Ä.

Das absolute Gegenstück `(U_q)` ist falsch: Die Fasern von `C*(6)` sind über zwei Achsen faseraffin. Damit fällt der Beweis von Lemma K weg, weil die Faserachse nicht mehr eindeutig ist (Lemma N (c) gilt nur für PF).

Dots Vermutung passt hier am besten. (Dot_rel) mit `s` = Achse 0 der `C*`-artigen Scheiben ist genau die Kohärenz, die Korollar F2 verlangt, und das schon auf **einer** Achse `i` mit zwei Zeugen. Der einzige Unterschied zu `q` prim: Parallelität kann hier nicht aus Lemma N kommen, weil `C*` nicht PF ist.

Kollaps wie in 8.1: Die relative Fassung (mit „aus fernen Schichten“) ist gleichwertig zu `(F_q)` für Quadrate.

**(b)** „Offen“ beruht nur auf dem Repo:
- Rechnungen: `(U_q)` falsch, `C*(5)` und `C*(6)` nur über Achse 0 faseraffin, PF = ∅ (`struktur.py`).
- Keine Literaturbehauptung. Nachtrag 278 (Literaturwache additive MDS-Codes über `F₂₅/F₂₇`) berührt die Frage nur am Rand.

Literaturfrage:

> Gibt es eine Klassifikation oder Strukturaussage für nicht additive Codes `(N, q^{N−2}, 3)_q` über `q = p²` (zuerst `q = 9`, `N = 6, 7`), aus der folgt, ob jeder solche Code über höchstens einer Achse faseradditiv ist oder ob es außer `C*`-artigen Codes weitere gibt?

**(c)** `q = 9`, `c ≤ 3`, also `n = 7, 8, 9`. Ein Fenster um `C*(6)` in `B_{\{s\}}` (6 Spalten, Platte `{0,1}`) hat `2·9⁵ ≈ 1,2·10⁵` freie Zellen und ist entscheidbar (Stunden). Es setzt die Fenster aus ST1Q_KLEIN §5 von 5 auf 6 Spalten fort. Das volle 7-Spalten-Fenster um `C*(7)` hat `2·9⁶ ≈ 1,1·10⁶` freie Zellen, ein Grenzfall. `q = 25` liegt außer Reichweite.

### 8.3 `(FC₀)/(KD)`, `(LV)_W`, Z-T (Zeilen 8–10)

**(a)** Diese drei sind schon relative Fassungen: Sie handeln von einem hypothetischen Fensterarray bzw. von der Hüllenklasse. Ihre Äquivalenz ist eine zu **Lemma Z selbst** oder zu Lemma Z auf einer Teilklasse, kein Literaturproblem:
- Satz M (Nr. 375): für ein festes Array;
- Nr. 390 Satz B: auf der Hüllenklasse.

Eine weitere Relativierung ist nicht möglich, ohne die Äquivalenz zu verlieren, und die Äquivalenz bleibt bestehen. Deshalb gilt §1.5: parken.

**(b)** „Offen“ heißt hier „Lemma Z offen“. Für (FC₀) und (LV)_W gibt es keine Literaturfrage.

Für Z-T fragt nur der Teil „Stabilität lateinischer Hyperwürfel“ nach Literatur. Er ist im Repo ohne geprüfte Fundstelle („rangunabhängig offen“ ist Repo-Stand, TQ-ZT). Literaturfrage, falls gewünscht:

> Gibt es Stabilitätssätze der Form „eine Familie von `q^{q−1}(1 − ε)` Wörtern eines lateinischen Hyperwürfels der Ordnung `q` und Dimension `~q`, die fast alle Linien genau einmal trifft, liegt nahe an einem lateinischen Hyperwürfel, der in Richtung einer Untergruppe periodisch ist“, und wenn ja, mit welchen Fehlerschranken in `q`?

**(c)** Lemma Z ist asymptotisch. Kleine `q` (bekannte Minima `d/Q = 2; 4,5; 9` bei `q = 3, 4, 5`) entscheiden keines dieser Glieder.
