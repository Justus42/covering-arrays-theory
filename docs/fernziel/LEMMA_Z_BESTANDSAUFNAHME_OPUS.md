Außerhalb der Stufen. Entscheidungsdokument, kein Status. Eine einzige eigene Rechnung (§6.2, elementar aus zwei B-Aussagen), Belegart C bis zur Gegenlese.

# Lemma Z (R3, t = q): Bestandsaufnahme und Empfehlung

27.12.2026 · Opus (Claude Code) · Lesestand `main @ 2356f14` (nach Nachtrag 304, Nr. 414) · Auftrag: belastbare Karte des Beweisbaums und Empfehlung für den nächsten Angriff. Keine Skripte. `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

Gelesen: [THEOREMS](../THEOREMS.md) Nr. 283–316, 365–414; [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md) Nachträge 220–304, soweit Lemma Z; [Korollar 1b](LEMMA_Z_LS_NEON.md) §2 vollständig; [Gegenlese 1b](GEGENLESE_259_260_OPUS.md) A1–A4; [Konfliktpaare](R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md) §1 mit [Gegenlese K2](R3_TQ_GEGENLESE_266_297_GEMINI.md); Köpfe von [GROSS_OPUS](LEMMA_Z_GROSS_OPUS.md), [GROSS_PHANTOME](LEMMA_Z_GROSS_PHANTOME.md), [ST1Q_KLEIN](LEMMA_Z_ST1Q_KLEIN_OPUS.md), [Schichtstabilität](R3_TQ_SCHICHTSTABILITAET_ASTRA.md), [Glied Astra](LEMMA_Z_GLIED_ASTRA.md); [ANSAETZE](../ANSAETZE.md) Zeilen TQ-*.

---

## 0. Kurzfassung

1. **Der kleine Überschuss ist für Lemma Z entbehrlich (§6.2).** Opus' Präzisierung (c) zu Korollar 1b („die Schichtschranke wird schon ab `c_T = 1` gebraucht“, Nachtrag 262) übersieht die triviale Schranke `M(T) ≤ C(q,2)·c_T` aus Nr. 285 §1 (B). Mit ihr tragen alle Schichten mit `c_λ < ηQ/q³` zusammen höchstens `ηB/(2q)`. Das passt in den Schlupf von 1b. Damit genügt `(St_{1/q})` auf `Q/(21(C−2)q³) ≤ c_T ≤ 3(C−2)Q/q`. Der ganze Ast `c_T ≤ q − 3` (Nr. 404, 406, `(F_q)`, `(Lin_q)`, `(Lin′_q)`, `(Koh′_q)`, die Phantomsuchen in 4 und 5 Spalten) liegt unterhalb dieser Grenze. Für Lemma Z wird er nicht gebraucht. Dieselbe untere Grenze stand schon in K2 zu Nr. 285 (`Q/(8q³)`, B), ist aber nicht in die 1b-Kette übernommen worden.
2. **Die Reduktion Nr. 283 → 285 (Dot, B) ist mindestens so gut wie Korollar 1b, und sie ist älter.** Sie braucht ein einziges Ankerpaar und keine Geradeneinfachheit. Sie verlangt `M_λ < q·c_λ/(8C)` auf `Q/(8q³) ≤ c_λ ≤ 4CQ/q`. Schon die gemittelte Fassung genügt (§6.3). Ich empfehle, den Baum auf diese Route umzustellen (Route A in §3).
3. **Offen ist damit genau eine Schichtaussage im Fenster `c_T ∈ [Θ(Q/q³), Θ(Q/q)]`**, also im „großen Überschuss“. Sie zerfällt in (H1) Korang-3-Lifts, (H2) Korang-4-Lifts und (H3) Schichten ohne Liftstruktur. Kleiner Überschuss in Lift-Koordinaten (`δ′ = 1, 2`, `δ = 1`) liegt **im** Fenster; Nr. 414 und die Phantomfrage dort bleiben relevant.
4. **Alle bekannten Mechanismen für großes `M/c_T` brauchen einen echten Teilkörper.** Dazu gehören die Baer-Familie, das Baer-Phantom `q = 81` und die MRD-Phantome `(Ph_{s,h})`. Bei Primzahlen gibt es keinen bekannten Mechanismus mit wachsendem `M/c_T`. Korollar 1b und Route A gelten punktweise in `q`, also folgt Lemma Z für Primzahlen aus der Schichtaussage für Primzahlen allein.
5. **Route B ((St) + (FC₀)) parken.** (FC₀) ist nach Satz M (Nr. 375) die Ausschlussfrage selbst. Lokale Zählungen sind erschöpft, ebenso das 2×2-SDP (Nr. 387) und das 3-Punkt-SDP (Nachtrag 231). Hüllenmengen haben maximalen Überdeckungsverlust (Nr. 390). Über `L(S)` ist dort nichts zu gewinnen.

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

### 1.3 Angriffspunkt 2 (neue Ideen; schwer): Struktursatz für (H3) über Primzahlen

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

### 1.4 Angriffspunkt 3 (High-risk): Teilkörper-Phantome entscheiden, dann Lemma Z bei `q = s^h` direkt testen

**Zielaussage.** Für ein festes `s ∈ {3, 4, 5, 7}` gilt eines von beiden:
- (i) Für unendlich viele `h` gibt es ein reines Phantom eines MRD-Codes in `M_h(F_s)` (`(Ph_{s,h})`, Nachtrag 286 §7). Das ergibt Schichten mit `M(T) ≥ (q−1)/(s−1)·c_T = Θ(q)·c_T` bei `q = s^h`.
- (ii) Für alle `h ≥ h₀` gibt es keines.

Bei (i) folgt der zweite Schritt: aus diesen Schichten ein Fensterarray bei `q = s^h` bauen, also Lemma Z selbst dort angreifen.

**Warum High-risk.**
- (i) widerlegt `(St_{1/q})` und (St\*) asymptotisch für unendlich viele Primzahlpotenzen. Die Schichtroute bliebe dann nur für Primzahlen (oder Teilkörper-arme `q`) übrig.
- Eine Gegenrichtung zu Lemma Z ist unwahrscheinlich. Bekannte kleinste Arrays haben `d/Q = 2; 4,5; 9` bei `q = 3, 4, 5`, wachsend.
- Gelänge sie, wäre der R3-Strang erledigt, und die Frage wäre eine ganz andere.
- (ii) schließt dagegen (H1) und den Korang-`(h+1)`-Teil von (H2) auch für Primzahlpotenzen.

Die Werkzeuge kommen aus der Rangmetrik: Gabidulin-Codes, Rangverteilung (schon erzwungen und ganzzahlig, §7 in Nachtrag 286), Delsarte-Dualität. Das ist eine Gemeinschaft, die bisher nicht beteiligt war.

**Teilerfolg.**
- `(Ph_{3,3})` entschieden: Das volle Modell blieb nach 1500 s offen; nötig sind ein Zertifikat oder ein Zeuge.
- Oder ein Rangmetrik-Satz, der `(Ph_{s,h})` für `h ≥ h₀(s)` ausschließt.

### 1.5 Nicht mehr verfolgen (für Lemma Z)

- Kleiner Überschuss `c_T ≤ q − 3`: Satz S′/N′ verfeinern, `(F_q)`, `(Lin′_q)`, `(Koh′_q)`, Phantome in 4 und 5 Spalten (TQ-ST1Q-*). Grund: §6.2.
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
| 11 | `(F_q)` / `(Lin′_q)[c]`, `q` prim | Ä, aber entbehrlich | für festes `c` und große Primzahlen gleichwertig zur Gruppenaffinität langer exakter OAs, mindestens so stark wie die Linearität perfekter `(q+1, q^{q−1}, 3)_q`-Codes (Nr. 406) |
| 12 | `(Koh′_q)`, `q = p²` | S, entbehrlich | ohne Werkzeug; §6.2 macht sie unnötig |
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

**Was die Mittelung kauft.** Keine bekannte Familie verletzt die punktweise Fassung asymptotisch. Die Mittelung ist eine Reserve für den Fall, dass Angriffspunkt 3 eine Teilkörperfamilie mit `M/c_T = Θ(q)` liefert. Dann müsste man zeigen, dass ein Fensterarray keinen festen `c`-gewichteten Anteil seines Überschusses in solchen Schichten tragen kann. Das ist eine Kopplungsaussage zwischen Schichten (vgl. Nr. 370). Ein Werkzeug dafür gibt es noch nicht.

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
- Dasselbe gilt für Freiman/Balog–Szemerédi–Gowers in §1.3 und die Rangmetrik in §1.4: Sie sind als Werkzeugvorschlag gemeint, nicht als Beleg.
