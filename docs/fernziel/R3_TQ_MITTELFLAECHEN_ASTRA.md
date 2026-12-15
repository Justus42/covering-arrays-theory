# Mittelflächen in Klasse (a) – die Kosten einer vollen Fläche

**Ergebnis (C, Handbeweis zur Gegenlese).** In Klasse (a) gilt Lemma Z für
**`L = o(q^{2/3})`**. Bei höchstens `M` Punkten je Koordinatengerade reicht
alternativ `ML⁴ = o(q³)`, insbesondere `L = o(q^{3/4})` im geradeneinfachen Fall.
Für den Überschuss gilt

`d = Ω(q^{q−2} · max(q/L^{3/2}, q^{3/4}/(LM^{1/4})))`.

Damit ist ein Teil des Intervalls oberhalb von `√q` geschlossen. Für beliebige
Arrays und für allgemeine Kernmengen im Lochschnitt bleibt die Frage offen.

15.12.2026 · MITTELFLAECHEN · Codex (Astra 6.3, medium, von Justus manuell eingestellt; Datei nach Abnahme von `claude/…_FABLE.md` hierher verschoben) ·
R3/R4, `CA(q^q+d; q,q+2,q)`. Theorie, keine Messung oder Suche. Seed, Hardware,
Laufbudget, Durchsatz und Bestwert entfallen.


> **Korrekturen nach Gegenlese (Claude Opus, [Gegenlese](R3_TQ_GEGENLESE_MF_OPUS.md), [Nachtrag 52](R3_TQ_ABNAHME_2_CLAUDE.md)):**
> - K1: Benutzt werden nur W2, Lemma K, K3′ und Lemma R; (2) ersetzt (★), W1 wird nicht gebraucht.
> - K2 (§2.1): `P(F) ≥ E(q−1−L)²/(q(k+1)+E)` gilt für jedes `E`; die Fallgrenze `E ≥ W/8` wird erst im letzten Schritt gebraucht.
> - K3 (§2.2): „mindestens `q/2` Punkte“ genauer `≥ q − 1 − q/8`; im zweiten Fall `≤ (H/16)²` Positionen. Beides ändert nichts.
> - K4: Explizit `d ≥ q^{q−2}·(W/L)/471` für `q ≥ 8`. „Geradeneinfach“ heißt im Projekt `M = 1`; die Aussage gilt für `M = O(1)`.

## 1. Ansatz und Satz

Ausgangspunkt sind Fables [(★) und W1](claude/R3_TQ_LEMMA_Z_FABLE.md) sowie
[W2, Lemma K und Satz I](claude/R3_TQ_K2_INSELN_FABLE.md)
([Abnahme](R3_TQ_K2_INSELN_ABNAHME_CLAUDE.md)).
In I1 kostet die Abschätzung von `Σλ²` zwei Faktoren `L`.
Wir teilen stattdessen jede Last `λ` unter allen vollen Flächen durch die
betreffende Gerade auf. Eine große Zahl solcher Flächen senkt den Preis an
dieser Geraden. Zugleich erzwingt jede weitere volle Fläche zusätzliche
Punkte auf fast allen Querschnitten **der anderen Richtung**. Das begrenzt
den möglichen Rabatt.

Sei `S ⊆ [q]^{q+2}` eine Menge, die jede Koordinaten-2-Fläche trifft,
`B=q^q`, `|S|=B+d`, `J=binom(q+2,2)`. Für jede Fläche sei `m_G=|G∩S|`.
Wir nehmen `q≥8`, `1≤L<q/2` und Klasse (a) an. Jede Fläche ist entweder
voll (eine Permutation mit q Punkten) oder leicht (`m_G≤L`).
Als Geradenschranke kann man immer `M=L` setzen. Definiere

`H = max(q/L, √(q/M)),   W = √(qH) ≤ q,   R_l = Σ_{G leicht}(m_G−1).`

Für eine volle Fläche F sei `k=κ_F` die Anzahl lateinischer Richtungen,
also der Richtungen c quer zu F, in denen der aufgespannte Würfel
`Q_c(F)` nur volle Flächen enthält. Nach W2 gibt es in jedem anderen
Würfel höchstens L volle Flächen je Orientierung.

Für jede Koordinatengerade g in F seien `D_g` die Zahl aller vollen Flächen
durch g und `λ_g=Σ_{G leicht, G⊃g}(m_G−1)`. Setze

`P(F) = Σ_{g in F} λ_g/D_g`  (beide Richtungen, insgesamt 2q Geraden).

**Satz MF (C).** Für jede volle Fläche mit `k<q/4` gilt

`P(F) ≥ qW / (144(k+1)).`                                           (1)

Global gilt

`Σ_{F voll} P(F) = Σ_{g: D_g>0} λ_g ≤ 2L R_l.`                     (2)

Denn jede Gerade mit positivem D trägt genau einen Punkt von S.
Eine leichte Fläche G enthält in jeder ihrer zwei Richtungen höchstens
`m_G` solche Geraden. Das beweist (2) auch bei Geradenwiederholungen.

## 2. Beweis von (1)

Für jede Gerade g in F zähle mit `e_g` die weiteren vollen Flächen durch g,
deren gemeinsamer Würfel mit F nicht lateinisch ist. Schreibe `E=Σ_g e_g`.
Es gilt **exakt**

`D_g = 1+k+e_g.`                                                    (3)

Jede weitere Fläche durch g fügt zur Richtung von g eine dritte Richtung c
hinzu. Für jedes lateinische c gibt es genau eine solche Fläche durch g.
Insbesondere zählt E alle Paare `(c,F′)` aus nicht lateinischen Würfeln
mit F′ voll und quer zu F, jeweils einmal.

### 2.1 Viele Querflächen, E ≥ W/8

Sei F in den Richtungen i,j frei. Fixiere ein gezähltes Paar mit
`F′ ∥ {i,c}`, also `F∩F′ ∥ i`. Schneide den Würfel bei jedem Wert α von i
mit der Fläche `G_α ∥ {j,c}`. Sie enthält einen Punkt von F und einen
von F′. Diese sind verschieden bis auf genau einen Wert α, den des
einzigen Punktes auf der Schnittgeraden. Höchstens L der `G_α` sind
nach W2 voll.

Für mindestens `q−1−L` Werte trägt F′ also eine Einheit zu
`m_{G_α}−1` bei. Gewichte sie mit `1/D_{g_α}`, wobei
`g_α=F∩G_α` eine j-Gerade ist. **Keine Überzählung bei festem F**:
Für dasselbe leichte `G_α` ist c festgelegt, und verschiedene F′ der
betrachteten Orientierung haben verschiedene feste j-Werte. Ihre
Zusatzpunkte sind daher verschieden. Bei vertauschten i,j liegen die
Beiträge auf Flächen der anderen Orientierung. So ist die Summe aller
gewichteten Beiträge höchstens P(F).

Über die q parallelen j-Geraden ist die Summe der D nach (3) höchstens
`q(k+1)+E`. Cauchy–Schwarz auf den beitragenden Geraden gibt je Paar
mindestens `(q−1−L)²/(q(k+1)+E)`. Beide Orientierungen zusammen liefern

`P(F) ≥ E q² / (16(q(k+1)+E)) ≥ qW / (144(k+1)).`

Hier ist `q−1−L≥q/4`. Der Bruch wächst mit E, und bei `E=W/8` gilt
`q(k+1)+W/8 ≤ (9/8)q(k+1)`.

### 2.2 Wenige Querflächen, E < W/8

Es bleiben mindestens `q−k−E ≥ q/2` Richtungen c, deren Würfel nicht
lateinisch ist und **keine** volle Querfläche hat. In jedem solchen
Würfel liegen mindestens `q−1` Punkte außerhalb F, einer oder mehr
in jeder der anderen parallelen Schichten.

Nenne eine Gerade g in F hoch belastet, falls `e_g>q/W`. Ihre Anzahl ist
`≤ EW/q < H/8`. Projiziere die Punkte außerhalb F längs c auf F.
Jeder projizierte Punkt liegt auf einer i- und einer j-Geraden in F.
Wie viele Urbilder können zugleich auf zwei hoch belasteten Geraden landen?

- Falls `H=q/L`, haben schon die Querflächen durch die hoch belasteten
  i-Geraden zusammen höchstens `(H/8)L=q/8` Punkte, weil sie leicht sind.
- Falls `H=√(q/M)`, gibt es höchstens `(H/8)²` Schnittpositionen mit
  je höchstens M Urbildern auf ihrer c-Geraden, zusammen höchstens `q/64`.

Somit liefern mindestens `q/2` Punkte je solchem c einen Beitrag über
eine weniger belastete Gerade g. Wähle je Punkt genau eine davon. Die Fläche
`G=g+L_c` (Aufspannen mit Richtung c) ist leicht und enthält genau
einen Punkt von F. Alle ihr zugewiesenen Punkte außerhalb F passen daher
in `m_G−1`. Auch hier bestimmt G das c eindeutig. Mit (3) folgt

`P(F) ≥ q² / (4(k+1+q/W)) ≥ qW / (8(k+1)).`

Das beweist (1). Die beiden Fälle verwenden verschiedene untere Schranken
für dieselbe Summe. Sie werden an keiner Stelle addiert.

## 3. Wertbilanz und Lemma Z (C)

Wie in [Lemma R](claude/R3_TQ_SATZ_E_FABLE.md#4-reduktion-e-nur-für-wertvolle-flächen) ist `v(F)` die Summe
von `2/t(x)` über leere Gitterzellen von F, wobei `t(x)` die Zahl
belegter Geraden durch x ist. Für leichte Flächen ist `v≤L(m−1)`.
Für volle Flächen gibt Lemma K `v≤2q(q−1)/(k+2)`. Bei `k≥q/4`
sind das höchstens `8(q−1)`, sonst nach (1) höchstens
`288(q−1)P(F)/W`. Mit (2) und `Σ(m−1)=Jd` ergibt sich

`Σ_F v(F) ≤ (L+8+576(q−1)L/W) Jd.`                                 (4)

Für jedes feste ε>0 ist damit der Überschussanteil der ε-wertvollen
Nichtsingleton-Flächen höchstens `(L+8+576(q−1)L/W)/(εq)`.
Das ist `O(L/(εW))`, gleichmäßig über die ganze Klasse.
Aus K3′, `Σv ≥ (q−1)B−(q+1)d`, folgt zudem

`d ≥ (q−1)B / [q+1+J(L+8+576(q−1)L/W)].`

Da `W/L=max(q/L^{3/2}, q^{3/4}/(LM^{1/4}))`, folgen die Aussagen am
Anfang. Die Schranke betrifft d in dieser Klasse. Eine Aussage über
das unbeschränkte Minimum würde einen weiteren Schritt erfordern.

## 4. Reichweite und offene Punkte

Bei `M=L` ist `H=q/L`. Der Übergang entsteht im Beweis, wenn
`E` etwa W ist und etwa H Geraden jeweils etwa `q/W` Querflächen
haben. Dann erlaubt die erste Zählung Kosten der Größenordnung qW,
und die zweite muss zulassen, dass H leichte Querflächen schon q Punkte
aufnehmen. Bei `L≈q^{2/3}` ist `qW≈qL`, genau die Größenordnung des
mittleren Budgets aus (2), falls voller und leichter Überschuss vergleichbar
sind. **Skizze zur Grenze der Abschätzung**, kein Realisierbarkeitsbeleg.

[Nachtrag 49, N5/N6](R3_TQ_ABNAHME_2_CLAUDE.md#nachtrag-49--kurzabnahme-kriterium-b-mit-naben-opus-437-15122026)
betrifft markierte Flächen in Kernmengen. Hier braucht §2.2 jede parallele
Schicht und §2.1 beide Permutationen. Das ist bei unabhängigen Kernen
allein nicht gesichert. Auch [Lemma U, Nr. 185](R3_TQ_ABNAHME_2_CLAUDE.md)
über Konzentration in lateinischen Hüllen liefert diese Voraussetzungen
nicht. Die geparkte Schubfach-Linie bleibt unberührt.

| Frage | Stand | Fehlender Schritt |
|---|---|---|
| Klasse (a), `L=o(q^{2/3})` oder `ML⁴=o(q³)` | C | Gegenlese der Zuordnungen in §2 und der Konstanten in (4) |
| Klasse (a) ab `q^{2/3}` ohne Geradenschranke | offen | Gemeinsame Nutzung derselben leichten Flächen durch viele F begrenzen |
| Geradeneinfach ab `q^{3/4}` bis `q/2` | offen | Die Belegung der Schnittpositionen über verschiedene c koppeln |
| Teilpermutationen, Lochschnitt und allgemeines Lemma Z | offen | Ersatz für die volle Transversale in jedem Querschnitt |
