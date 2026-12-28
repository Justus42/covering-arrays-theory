Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlese: Kernstruktur im Raummodell (Nachtrag 322)

28.12.2026 · OpenAI ChatGPT (Dot), andere Modellfamilie als der Autor Opus.

**Lesestand:** `main` bei `b95f1837a56c891139545a7104cd138c3c17f232`, [LEMMA_Z_KERN_STRUKTUR_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/b95f1837a56c891139545a7104cd138c3c17f232/docs/fernziel/LEMMA_Z_KERN_STRUKTUR_OPUS.md), Git-Blob `18d172631f34563ee76dc58f094642c288b55e6e`. Kontext: THEOREMS Zeilen 446–447 (Nr. 422, 423); eigene Vorarbeit `LEMMA_Z_ST_STERN_RESTFALL_DOT.md` §§2,4,5,7,8; `GEGENLESE_ST_STERN_RESTFALL_OPUS.md` §§1.1–1.6. Skripte von Opus `kern.py`, `klein_exhaustiv.py`, `halbkegel.py`, `kegel_clique.py`, `familien.py`, `run_all.sh` gelesen. Keine Repo-Änderung. Belegarten: **H** = selbst hergeleitet/geprüft; **R** = unabhängig exakt nachgerechnet; **Ü** = aus früherer Gegenlese übernommen; **L** = zitierte Standardliteratur. Keine neue Lean-Formalisierung.

# Teil 1 — Urteil zuerst und vollständig

## 0. Tafel

| Gegenstand | Urteil | Begründung / Belegart |
|---|---|---|
| Lemma S, §4 | **hält** | Eindeutiger Schnitt je zulässiger Differenzrichtung, korrekter Summenpreis ρ. H |
| **Satz B, §4**, Konzentration und Konstanten | **hält** | Beide Fälle und 76 B_d√p + 1 stimmen; Fall 1 sogar ohne +1. Keine neue Modellannahme. H |
| Satz B, Anschluss an Satz I und Satz E | **hält** | r+d≤t schließlich erfüllt; asymptotischer, nicht effektiver τ-Schluss unter den expliziten Restfallvoraussetzungen. H/Ü |
| Korollar B1 (3a), b≤√p/2 | **hält** | ρ(z)≤b(b−1)≤p/4; Konstante unabhängig von d, Schluss weiterhin nur festes d und großes p. H/R |
| Korollar B2 (3b), Bogenkern | **hält mit Korrektur** | τ=d nur mit den Restfallvoraussetzungen aus Satz B. Ohne diese ist die wörtliche Fassung falsch: Nr. 422 liefert Z aus zwei Punkten und τ=2d für beliebig große p. H/R |
| Satz H (i)–(iii), §3 | **hält** | Inklusion, Bogen und M₀ korrekt; unabhängig hergeleitet. H/R |
| Satz H (iv), Gleichheit Z=Z_H, m_k und n(t₀) | **hält mit Korrektur** | Endliche Werte stimmen. Im Text fehlt die Gleichheit für allgemeine große p, die für die asymptotische Bogenanwendung nötig ist. **Diese Lücke lässt sich schließen:** Gleichheit gilt für alle Primzahlen p≡3 mod 4, p≥11, mit Hasse-Schranke plus exakt p=11; auch m_k-Verteilung allgemein hergeleitet. H/R/L |
| Globale Aussage in Tafel Nr. 2, b(Z)=(p−3)/2 | **hält mit Korrektur** | Ohne Schwelle nur ≥; p=3,7 liefern andere Werte. Mit dem ergänzten Beweis gilt Gleichheit für alle p≡3 mod 4, p≥11. H/R |
| Dualbild und **Lemma P**, §2 | **hält** | Polarität ist genau die richtige Äquivalenz, Tangentenpunkte entsprechen Polaren. H/R |
| Globale Folgerung „nur p=5,7“, §0 Nr.4 / §2 | **hält mit Korrektur** | Für p=5,7,11,13 stimmen die Zahlen. Für p=3 gibt es ebenfalls einen ganzen Kernkegelschnitt. Für p≥17 war die globale Negativaussage nicht hergeleitet; neu unabhängig p=17,19 negativ, keine Klassifikation aller größeren p. R/H |
| §5.1 / Tafel Nr.5: bei p=5,7 alle Nicht-Sonderfälle R=0 | **falsch** | p=7: genau 1.092 normierte Nicht-Sonderfall-Graphen mit R>0 (davon 588 mit R=4). Der Originalprüfer prüft R nur an einem Rekordhalter, nicht an allen f. R |
| §5.2–5.3: Binome, Halbkegel und Zweiklassenfamilie | **hält mit Korrektur** | Alle angegebenen Binomzahlen und Halbkegelwerte stimmen; der p=17-Rekord hat je nach Parametrisierung zwei bzw. vier Vertreter, nicht nur einen Funktionsvektor. Kein neuer W-Typ. R |
| §5.4–5.5 heuristische Suchen | **hält mit Korrektur** | Als Suchbefunde, nicht Vollständigkeit; eigene unabhängige Prüfung konzentriert sich auf 1–4 des Auftrags. Kein eigener Gesamtnachlauf der heuristischen Suchen. Ü |
| Reduktion (R*) / Punkt 8, §6 | **hält mit Korrektur** | Präzise: die Menge der Punkte mit ρ>p/4 ist nicht kollinear. p=17 ist bereits ein Nicht-Sonderfall mit dieser Eigenschaft; Tafel Nr.8 „bekannt nur Sonderfall“ falsch. Korrektur ändert den asymptotischen Hauptschluss nicht. H/R |

**Gesamturteil:** **hält mit Korrektur.** Der neue tragende Konzentrationssatz B ist richtig; die erweiterte schwache (St*)-Schranke schließt den behaupteten Teil des Restfalls. Die kleinen Vollaufzählungen sind jedoch unzutreffend interpretiert: der p=7-Fehler muss ausdrücklich berichtigt werden. Zudem sind zwei zu breite globale Formulierungen einzugrenzen. Für die Halbkegelschnitt-Familie lässt sich der fehlende Übergang von den endlichen Rechnungen zum allgemeinen Bogenkern tatsächlich herstellen. Die allgemeine Restvermutung bleibt offen.

## 1. Satz B — genaue Kontrolle der Konzentration und des Anschlusses

### 1.1 Lemma S (H)

Sei w₀ ein fester W-Punkt. Die sicheren Partner von w₀ zerfallen in C_z auf Geraden durch w₀, mit z∈Z(K). Die Definition von Z schließt insbesondere Spaltenrichtungen aus. Sind z≠z′ und w∈C_z, w′∈C_{z′}, so liegt die Differenzrichtung auf der Projektivgerade Λ=zz′. Sie kann weder z noch z′ sein: sonst läge w′ bzw. w auf der anderen radialen Geraden durch w₀. Jede der übrigen s_Λ−2 sicheren Richtungen auf Λ liefert höchstens einen Schnittpunkt mit der Zielgeraden. Das gilt auch, wenn diese Zielgerade nur teilweise mit W belegt ist. Also höchstens s_Λ−2 sichere Partner in einer anderen Klasse. Auf jeder Λ durch z gibt es s_Λ−1 mögliche andere Klassen; insgesamt höchstens

\[
 \rho(z)=\sum_{\Lambda\ni z}(s_\Lambda-1)(s_\Lambda-2).
\]

Die eigene Klasse wird ausdrücklich **nicht** mitgezählt. Alle ihre Punkte sind sichere Partner. Der Preis ist daher ein Preis der Beziehungen zwischen verschiedenen radialen Klassen, nicht eine Schranke für sämtliche sicheren Partner eines W-Punktes. Der Text setzt ihn genau an den passenden Stellen ein.

### 1.2 Wahl von w₀, N und der Schwelle (H)

Satz P (Nr. 423, früher unabhängig gegengelesen) liefert E≤E₀=6B_d p^{3/2}. Bezeichne n=p+d. Ein W-Punkt hat Konfliktgrad höchstens 2E₀/n≤12B_d√p. Setze δ auf diesen Grad und N=n−1−δ, die genaue Anzahl seiner sicheren Partner.

Aus p≥64(12B_d+1)² folgt √p≥8(12B_d+1) und daher

\[
1+12B_d\sqrt p\le (12B_d+1)\sqrt p\le p/8.
\]

Also N≥7p/8+d≥7p/8. Keine Rundung geht in die falsche Richtung. Für z außerhalb der gewählten ℓ und jede Λ durch z gilt bei s_Λ≥2

\[
(s_\Lambda-2)^2\le(s_\Lambda-1)(s_\Lambda-2)\le\rho(z)\le p/4.
\]

Also s_Λ−2≤√p/2; bei s_Λ=1 ist die benötigte Schranke ohnehin trivial (es gibt keine zweite Klasse auf Λ). Die Schwelle ist bewusst sehr grob und tatsächlich effektiv für die Ebenenkonzentration.

### 1.3 Fall 1, vier Konstanten (H)

Gibt es ein z∉ℓ mit n_z≥N/2, dann hat jeder Partner aus P₀ außerhalb C_z höchstens √p/2 sichere Partner in C_z, nach Lemma S am gleichen Projektivgeradenabschnitt (die Abschätzung benutzt das qualifizierte z). Folglich hat er mindestens n_z−√p/2≥N/4 Konflikte. Letzte Ungleichung folgt aus √p/2≤N/4, also schon aus p≥(16/7)².

Jede so gezählte Konfliktkante hat genau einen Endpunkt außerhalb C_z; keine Doppeltzählung. Daraus

\[
 N-n_z\le \frac{4E_0}{N}\le \frac{192}{7}B_d\sqrt p<28 B_d\sqrt p.
\]

Die affine Gerade w₀+⟨z⟩ enthält w₀ und n_z Punkte. Daher verfehlt jede Ebene durch sie höchstens δ+(N−n_z)≤40B_d√p Punkte. Der Text nimmt 1+40B_d√p, weil er w₀ nicht erneut einsetzt; das ist eine harmlose schwächere Schranke, keine fehlende Einheit. Sowohl die Konstante 28 als auch die 40 sind richtig.

### 1.4 Fall 2 (H)

Für alle z außerhalb ℓ gilt jetzt n_z<N/2. Jeder Punkt in einer solchen Klasse besitzt im induzierten Graphen auf P₀ mindestens

\[
N-n_z-\rho(z)\ge N/2-p/4\ge 7p/16-p/4=3p/16
\]

Konfliktpartner. Das ist eine Zählung orientierter Paare; jede unorientierte Konfliktkante tritt höchstens zweimal auf, auch wenn beide Endpunkte außerhalb der Ebene liegen. Damit

\[
\sum_{z\notin\ell} n_z\le\frac{2E_0}{3p/16}=\frac{32E_0}{3p}=64B_d\sqrt p.
\]

Die anderen Klassen sowie w₀ liegen in Π=w₀+ℓ̃. Hinzu kommen schlimmstenfalls sämtliche δ Konfliktpartner von w₀ außerhalb Π. Also |W\Π|≤(64+12)B_d√p=76B_d√p. Für beide Fälle gilt die im Satz angegebene gemeinsame Schranke 76B_d√p+1. Kein Zählfehler, kein Bedarf an weiterer Struktur von K oder einem Teilkörperargument. Auch wenn Z⊆ℓ (kein z außerhalb), läuft der Fall 2 unverändert.

### 1.5 Anschluss an Satz I/E (H/Ü)

Die **Konzentration** selbst verwendet weder eine reiche Spalte noch die Momentenbedingungen. Der **Löschschluss** benötigt hingegen die zusätzliche Voraussetzung: p prim, d fest, höchstens eine reiche Spalte, K nicht p−1 kollinear plus eine. Genau dann liefert Satz I (Nr. 423) für hinreichend großes p das Momentenfenster (M) bis t=⌊p^{51/100}⌋. Die Inzidenzexponenten wurden in der Gegenlese von Nr. 423 geprüft; deren externer Literaturinput wird übernommen. Hier ist keine neue Anwendung des Inzidenzsatzes erforderlich.

Für r=|W\Π| gilt

\[
 r+d\le 76B_d\sqrt p+1+d\le t<p-1
\]

schließlich, weil p^{0,01}→∞. Insbesondere r<p. Also ist Satz E anwendbar (Nr. 423 §4): r≤d, der ebene W-Teil deckt sämtliche Sekantenklassen, und Nr. 419 entfernt d−r weitere Punkte. Das liefert τ≤d; τ≥d folgt, weil jeder Konfliktfreie Satz bezüglich einer Sekante höchstens p Punkte hat. Die Gleichheit τ=d ist damit korrekt, **unter den Restfallvoraussetzungen**, und nicht bedingungslos in der allgemeinen Konzentrationslage. Die Konstante 76 führt, selbst unabhängig von der unbekannten Inzidenzschwelle, bei d=2 im Momentenvergleich zu einem p in der Größenordnung 228^{100}. Das ist eine asymptotische Aussage; die Zahl 64(12B_d+1)² ist nur die Schwelle für die Ebene und **nicht** die Schwelle für τ=d. Opus trennt das im Effektivitätsabsatz richtig. Ich würde dies auch in der späteren THEOREMS-Zeile ausdrücklich beibehalten.

## 2. Korollare 3a und 3b (B1/B2)

### 2.1 Korollar B1 (H/R): Konstante unabhängig von d

Für z∈Z\ℓ zerlegen die Geraden durch z die übrigen b−1 außerplanaren Kernpunkte. Schreibe a_Λ=|Z∩Λ\ℓ|−1. Dann a_Λ≥0 und Σa_Λ=b−1. Weil jede Λ≠ℓ höchstens einen Punkt auf ℓ hat, folgt s_Λ≤a_Λ+2. Auch bei s_Λ=1 ist die benötigte Ungleichung richtig, denn der Beitrag zur ρ-Summe ist null. Also

\[
  \rho(z)\le\sum_\Lambda a_\Lambda(a_\Lambda+1)
  \le (b-1)^2+(b-1)=b(b-1)\le p/4
\]

für b≤√p/2. Keine zusätzliche Annahme an die Größe von Z∩ℓ, insbesondere darf diese groß sein. Der Fall b=0 ist leer, b=1 ergibt ρ=0 außerhalb ℓ. Die neue Konstante ist tatsächlich unabhängig von d; die alte Schranke b+1≤√p/(64B_d) aus Nr. 423 §5.2 wird verbessert. Das τ-Ergebnis erbt alle Voraussetzungen und die asymptotische Schwelle von Satz B. Das beigefügte Programm prüft die Identität und Ungleichung zusätzlich an 40 unabhängig generierten Kernmengen Z, sogar ohne die Herkunft aus K vorauszusetzen.

### 2.2 Korollar B2 (H/R): notwendiger Zusatz

Wenn Z ein Bogen ist, ist ρ=0 auf Z. Die Bedingung von Satz B ist sogar dann erfüllt, wenn nur die Punkte außerhalb einer bestimmten ℓ auf keiner Kerndreiergerade liegen. Aber B2 darf lediglich folgern:

> Für festes d, hinreichend große Primzahlen p und K mit höchstens einer reichen Spalte, nicht vom Typ p−1 kollinear plus eine, impliziert ein Bogenkern τ_W=d.

Diese Einschränkung folgt zwingend aus §1.5. Ohne sie ist die wörtliche Aussage „Jeder Bogenkern ergibt τ_W=d“ **falsch für beliebig große p**: Nr. 422 Satz 3 besitzt zwei reiche Spalten, Z={P₁,P₂}, also einen Bogen mit R(Z)=0, und für d≥2, p≥3d+1 eine W-Schicht mit τ_W=2d. Daran ist der Konzentrationsteil von B nicht schuld; die W-Schichten liegen ohnehin auf wenigen nahezu befüllten Richtungen, aber der Momenteneingang I fehlt.

**Unabhängig nachgerechnet:** für d=2 und p=7,11,17,31 die dortige K-Konstruktion mit A: X₃=0, p−2 K-Punkten auf A, x₁=(0,0,1), x₂=(1,−1,1). Mit z₀=(1,−2,1) und z₁=(0,1,1) ist Z genau {z₀,z₁}. Wir setzen die fehlenden Punkte auf g=F_pz₀ auf c=0,1 und konstruieren vier Außenpunkte mit dem in Nr. 422 angegebenen Ansatz; die zwei freien Koeffizienten werden exakt auf (B)/(G) kontrolliert. Jeder Außenpunkt hat höchstens einen sicheren Partner in den p−2 verbliebenen g-Punkten. Daher α(W)=p−2 und τ=4=2d in allen vier Proben. Für die Unbeschränktheit in p ist das bereits gegengelesene Nr. 422 Satz 3 der Eingang. Beispiel p=7 vollständig in `ref/check.txt`.

Bei K=Halbkegelschnitt ist der Zusatz später durch §3.3 erfüllt, denn keine Spalte ist reich. Ein isoliert gerechneter 8-Bogen bei p=13 erfüllt die **geometrische** Prämisse, aber das asymptotische Korollar liefert nicht schon τ=d für genau p=13. Ein endlicher Schluss wäre gesondert (z. B. via Nr. 422 mit passenden endlichen Eingängen) zu führen. Die W-Suchbefunde in Opus §5.5 werden dadurch nicht bestritten.

## 3. Satz H — unabhängige Konstruktion und Reparatur des asymptotischen Anschlusses

### 3.1 Inklusion, Bogen, M₀ (H)

Sei p≡3 mod 4; Q die Nichtnullquadrate, N die Nichtquadrate. Die Parabel x=y² und die Achse y=0 liefern

\[
 K=\{(s^2,s):s\in Q\}\cup\{(x,0):x\in N\cup\{0\}\}.
\]

Weil −1 Nichtquadrat ist, ist Quadrieren auf Q injektiv und damit eine Permutation von Q. Das beweist |K|=p, Graphdarstellung und p verschiedene x-Koordinaten. Der Fernpunkt V=(0,0,1) ist sicher. Für P=(t²,t), t∈N, gibt es keine Sekante aus zwei Parabelpunkten (Nichtentartung der Parabel), keine aus zwei Achsenpunkten (P liegt nicht auf der Achse). Die gemischte Sekante von einem Parabelpunkt s∈Q zu P schneidet y=0 bei −ts. Dieser Wert ist quadratisch, weil sowohl −1 als auch t nichtquadratisch sind; somit ist der Schnittpunkt kein K-Achsenpunkt. Also P sicher. Zwei solcher P mit gleicher x-Koordinate hätten t′=−t, was bei t,t′∈N unmöglich ist. Folglich ist

\[
 Z_H=\{(1,t^2,t):t\in N\}\cup\{V\}
\]

ein Bogen der Größe (p+1)/2. Für jede Projektivgerade enthält ihr Schnitt mit Z_H höchstens zwei Punkte; daher b(Z)≥(p−3)/2 ohne Annahme über weitere Nuklei. M₀=(p+1)/2 auf y=0, außerhalb davon höchstens zwei Parabelpunkte und ein Achsenpunkt. Bei p=3 ist K eine nichtkollineare Dreiermenge, also M₀=2; für p≥7 ist die Achse maximal. Der Gegenbeispielcharakter gegenüber der Strukturvermutung der älteren Gegenlese folgt bereits aus b(Z)≥(p−3)/2. Auch der minimale Austauschpreis zu einer p−1-kollinearen Menge ist mindestens p−1−M₀=(p−3)/2, also linear, nicht O(√p). Das ist eine präzise Bedeutung von „nicht nahe am §3-Typ“.

### 3.2 Endliche Nachrechnung (R)

Eigener projektiver Bitmasken-Prüfer (`check.py`) erzeugt sämtliche Sekanten aus K-Paaren; Z ist genau das Komplement ihrer Vereinigung. Beide Konstruktionen von K werden verglichen. Resultate:

| p | Größe Z_H | Größe Z | Z=Z_H? | b | R | M₀ | n(t₀) |
|---:|---:|---:|---|---:|---:|---:|---:|
| 3 |2|4|nein|2|0|2|0|
| 7 |4|7|nein|4|4|4|0|
| 11 |6|6|ja|4|0|6|6|
| 19 |10|10|ja|8|0|10|10|
| 23 |12|12|ja|10|0|12|12|
| 31 |16|16|ja|14|0|16|16|
| 43 |22|22|ja|20|0|22|22|
| 47 |24|24|ja|22|0|24|24|
| 59 |30|30|ja|28|0|30|30|

**Befund:** sämtliche angegebenen Werte für 11≤p≤59 richtig. Aber bei p=7 ist R=4>7/4: Z_H ist zwar ein Bogen, Z selbst ist es nicht. §3(i)–(iii) halten; nur die Übertragung „Satz B mit ρ≡0“ wäre ohne einen allgemeinen Nachweis Z=Z_H beziehungsweise einer anderen ρ-Abschätzung für Z nicht gerechtfertigt. Genau dieser Nachweis fehlt im gelesenen Text und wird im folgenden Absatz repariert. Außerdem ist b=(p−3)/2 in der Ergebnistafel auf p≥11 einzuschränken, nicht lediglich aus der Inklusion zu folgern.

### 3.3 Korrektur: für sämtliche p≡3 mod 4, p≥11 gilt bereits Z=Z_H (H/L/R)

Das schließt die Lücke in der allgemeinen Bogenanwendung mit einem kurzen Standard-Charaktersummenargument. Benutze χ als quadratischen Charakter mit χ(0)=0. Für ein quadratisches Polynom (x−a)(x−b) mit verschiedenen Wurzeln gilt Σ_xχ((x−a)(x−b))=−1 (durch Quadratergänzung und Zählen der Faktorisierung einer nichtnull Konstante). Für drei verschiedene Wurzeln gilt die Hasse-Schranke |Σ_xχ(x(x−c)(x−b))|≤2√p: die zugehörige Weierstraßkurve ist glatt (p ungerade und die drei Wurzeln verschieden), hat einen Fernpunkt, also genau p+1 plus diese Charaktersumme Punkte. Literaturinput Hasse, z. B. [MIT 18.783, Lecture 7, Point counting](https://math.mit.edu/classes/18.783/2023/LectureNotes7.pdf). Dieser Standardinput wird nicht neu hergeleitet.

**Fernpunkte:** Außer V entspricht jeder Fernpunkt einer endlichen Steigung m. Er wäre sicher genau dann, wenn (x,y)↦y−mx auf K bijektiv wäre. m=0 scheitert an der Achse. Bei m∈Q hat s=m⁻¹∈Q den Wert s−ms²=0, der schon bei (0,0) erscheint. Bei m∈N dagegen ist −m∈Q. Die Achsenpunkte besetzen genau N∪{0}, sodass s−ms² für alle s∈Q in Q liegen müsste. Also χ(1−x)=1 für alle x∈N. Das widerspricht der exakten Summe

\[
 2\sum_{x\in N}\chi(1-x)
 =\sum_{x\ne0}\chi(1-x)-\sum_x\chi(x(1-x))=-1-1=-2,
\]

weil χ(−1)=−1. Damit ist V der einzige sichere Fernpunkt.

**Affine Punkte:** Ein sicherer Punkt (a,b) hat b≠0, weil auf y=0 bereits mindestens zwei K-Punkte liegen. Sei c=a/b. Liegt a=b², dann ist er genau einer der schon aufgezählten Punkte von Z_H (b∈N). Andernfalls c≠b. Für jeden s∈Q mit s≠b muss die Verbindung von (a,b) nach (s²,s) die Achse in einem Nichtnullquadrat treffen, sonst wäre sie eine Sekante von K. Der Schnitt hat x-Koordinate

\[
 u_s=\frac{as-bs^2}{s-b}=\frac{-bs(s-c)}{s-b}.
\]

Folglich ist c∉Q (sonst bei s=c Schnitt in 0), und

\[
  \chi((s-c)(s-b))=\chi(-b)\quad(s\in Q,\ s\ne b).
\]

Die Quadratsumme A=Σ_{s∈Q}χ((s-c)(s-b)) hat daher Betrag mindestens (p−3)/2. Andererseits

\[
 2A=\sum_{s\ne0}\chi((s-c)(s-b))
       +\sum_s\chi(s(s-c)(s-b)).
\]

Die erste Summe hat Betrag ≤2, da c≠b. Falls c≠0, ist die zweite Summe nach Hasse ≤2√p im Betrag. Falls c=0, ist sie Σ_{s≠0}χ(s-b)=−χ(−b), also Betrag 1 und erst recht ≤2√p. Daraus |A|≤1+√p. Für p> (1+√6)² (insbesondere p≥13) ist (p−3)/2>1+√p, ein Widerspruch. Bei p=11 ist die endliche Probe in §3.2 vollständig. Somit gilt Z=Z_H für alle p≡3 mod 4, p≥11. Diese Reparatur ist ein Beweis des bisher nur nachgerechneten allgemeinen Anschlusses, keine Behauptung über einen anderen K-Typ.

**m_k-Verteilung (H):** Von einem Parabelpunkt P_s aus liefert jeder Achsen-K-Punkt eine andere Sekante. Jeder andere Parabel-K-Punkt P_t liegt bereits auf einer dieser Sekanten, denn die Achsenkoordinate −st ist hier Nichtquadrat (s,t∈Q). Somit m=(p+1)/2 für alle (p−1)/2 Parabel-K-Punkte. Beim Achsenpunkt 0 sind die (p−1)/2 Parabelverbindungen verschieden, weil keine Sekante zwischen zwei Parabel-K-Punkten durch 0 geht; mit der Achse ist m=(p+1)/2. Bei einem Nichtquadrat x auf der Achse paart die Involution s↦−x/s die Elemente von Q; sie hat dort genau einen Fixpunkt (eindeutig quadratisches s mit s²=−x). Die Sekanten zu Parabel-K-Punkten entsprechen den Bahnen, mit der Achse m=(p+5)/4. Also

\[
\#\{k:m_k=(p+1)/2\}=(p+1)/2,\qquad
\#\{k:m_k=(p+5)/4\}=(p-1)/2
\]

(für p≥7 sind die Werte verschieden, p=3 fallen sie zusammen). Keine reiche Spalte bei d≥1. Für p≥11 gilt (p+5)/4≤t₀=⌈(p+4)/3⌉<(p+1)/2, also n(t₀)=(p+1)/2>t₀. Damit greift bei d≤2 und den Schwellen aus Nr. 422 Satz 5; für beliebiges festes d und p hinreichend groß folgt τ=d nun tatsächlich aus Satz B/I/E, denn ρ(Z)=0 für **alle** p≡3 mod 4, p≥11. Das ursprüngliche Gegenbeispiel zur groben Kernstrukturvermutung ist mithin harmlos für (St*), auch jenseits der geprüften Primzahlen bis 59.

## 4. Lemma P, Vollständigkeit der Rechnung und genaue Reduktion in Punkt 8

### 4.1 Polarität (H)

Dualisiere K in ein Arrangement p verschiedener Geraden. Ihre Schnittpunkte zweier oder mehrerer Geraden bilden V. Ein primärer Kernpunkt z ist genau dann sicher, wenn seine duale Gerade V meidet: eine Sekante durch z dualisiert in einen Schnittpunkt auf dieser Geraden. Eine der K-Geraden selbst enthält Schnittpunkte, also wird diese Ausnahme automatisch ausgeschlossen (p≥2).

Sei C nichtentarteter Kegelschnitt im dualen Koordinatenraum. Alle Tangenten an C meiden V genau dann, wenn sämtliche Ecken strikt innere Punkte von C sind (Kegelschnittpunkte liegen auf einer Tangente, äußere auf zwei). In ungerader Charakteristik vertauscht die Polarität innere Punkte und Passanten. Für verschiedene K-Geraden L,M gilt (L∩M)^⊥=L^⊥M^⊥. Somit ist die angegebene Polaritätsäquivalenz in beiden Richtungen korrekt. Wenn die Pole kollinear sind, sind die K-Geraden konkurrent und K kollinear, also nicht spannend. Ein Pol selbst auf C würde eine Tangente als K-Gerade liefern, deren Schnittpunkte mit den anderen K-Geraden niemals inner sein können; die Programmbeschränkung auf Punkte außerhalb C ist deshalb richtig.

**Belegart Literatur:** Der genaue Begriff heißt „exterior set of a conic“. G. Van de Voorde, [On sets without tangents and exterior sets of a conic, arXiv:1201.0484](https://arxiv.org/pdf/1201.0484), §1.1 und Theorem 15, verwendet diese Definition und untersucht insbesondere Erweiterungen großer Mengen *äußerer Punkte* auf einer Passante. Der dort in Theorem 1 zitierte Blokhuis–Seress–Wilbrink-Satz betrifft (q+1)/2 **äußere** Punkte; er ist nicht ohne weiteres eine Klassifikation aller gemischten Pole vom Betrag p. Die Primärquelle von Blokhuis–Seress–Wilbrink (Combinatorica 12, 143–147) ist nicht als vollständiger Beweis für Opus' globale p-Aussage geprüft. Daher ist das Literaturstück ein passender Anschluss, kein Ersatz der fehlenden allgemeinen Schranke. 

### 4.2 Unabhängiges exaktes Außenmengenregister (R)

`cliques.py`: Die Kanten des Passantengraphen werden unabhängig vom Opus-Code aus den Linienmasken erzeugt, die keinen Punkt des Kegelschnitts enthalten. Aus einer beliebigen C-Punkt-Projektion folgt |S|≤p+1 (die p+1 Strahlen dürfen jeweils höchstens einen S-Punkt enthalten); jede Passante erreicht p+1. Die nichtkollineare Maximalclique wird getrennt gesucht. Der exakte Verzweige-und-Beschränke-Algorithmus erzeugt Kandidaten als Bitmengen, verwendet die gültige Obergrenze einer gierigen Färbung des Kandidatengraphen und schneidet kollineare Teilcliquen nur dann ab, wenn auch alle noch möglichen Ergänzungen auf derselben Geraden liegen. Er besucht alle Cliquen, die eine bessere nichtkollineare Größe liefern könnten. Die konkreten Maximierer werden wieder gegen alle Verbindungsgeraden geprüft. Bei erreichter Zielgröße erfolgt zudem der polare Rücktest C^dual⊆Z(K).

| p | größtes S | größtes nichtkollineares S | ganzer Kernkegelschnitt möglich? |
|---:|---:|---:|---|
| 3 |4|3|ja|
| 5 |6|5|ja|
| 7 |8|7|ja|
| 11 |12|8|nein|
| 13 |14|9|nein|
| 17 |18|11|nein (zusätzlich nachgerechnet)|
| 19 |20|12|nein (zusätzlich nachgerechnet)|

Für p=5,7,11,13 stimmen Opus' Werte exakt. Für p=3 gibt es sogar die unmittelbare Konstruktion K={(1,0,0),(0,1,0),(0,0,1)}: deren Z sind genau die vier projektiven Punkte mit allen drei Koordinaten ungleich 0, also der nichtentartete Kegelschnitt X₀²+X₁²+X₂²=0 über F₃. Die globale Zeile „nur p=5,7“ muss daher zumindest auf p≥5 eingeschränkt werden. Auch dann liefern vier oder sechs endliche Rechnungen keinen allgemeinen Ausschluss jenseits p=19. Ich empfehle: „Für die geprüften Primzahlen p≤19 sind p=3,5,7 genau die spannenden Fälle.“ Lemma P selbst ist unabhängig davon ein gültiger Satz. Eine allgemeine Klassifikation wird hier nicht behauptet.

### 4.3 Punkt 8 / (R*) — exakte notwendige Restbedingung (H)

Definiere H_ρ={z∈Z:ρ(z)>p/4}. Es gilt unmittelbar

\[
 R(Z)>p/4\quad\Longleftrightarrow\quad H_\rho\text{ liegt auf keiner einzigen Projektivgeraden}.
\]

Bei Z\ℓ leer ist max=0 zu setzen (wie im Skript); es gibt dann keinen schweren Punkt außerhalb. Der neue Rest der schwachen Form, nach Nr. 422/423 und Satz B, ist daher für festes d und hinreichend große p durch drei notwendige Eigenschaften beschrieben: keine reiche Spalte, kein p−1-kollinear-plus-eine-Sondertyp und eine **nichtkollineare Menge schwerer Kernpunkte**. Insbesondere sind mindestens drei nichtkollineare schwere Punkte notwendig. Die informelle Beschreibung „zwei schwere Kernstrukturen“ ist nicht gleichbedeutend mit zwei schweren Geraden: Ein großer ρ-Wert kann von vielen mäßig besetzten Geraden kommen. Die Rechnung Σ_{Λ∋z}(s_Λ−1)=|Z|−1 ist korrekt. Die klassische GSS-Obergrenze |Z|≤2(p−1) wird hier als Nr. 423-Literaturinput übernommen, nicht neu bewiesen. Zwei besonders lange Kerngeraden sind nur ein möglicher Typ.

Jede Kerngerade mit wenigstens zwei Kernpunkten (sogar mit einem) ist höchstens einfach von K besetzt. Wenn sie leer ist, kann man sie als Ferngerade wählen; ihre sicheren Punkte sind die fehlenden Richtungen der affinen p-Menge. Die Richtungsschranke liefert |Z∩Λ|≤(p−1)/2 (Rédei–Szőnyi, übernommener Standardinput). Da jeder Kernpunkt genau eine K-freie Gerade hat, ist auch die behauptete Klassenzerlegung über diese Geraden richtig. Wenn Λ genau einen K-Punkt k trägt, wähle jeweils z∞∈Z∩Λ als vertikalen Fernpunkt und dessen K-freie Gerade als Ferngerade. Dann befinden sich die s_Λ−1 anderen Kernpunkte auf derselben vertikalen affinen Geraden durch k. Das Nukleuskriterium aus Nr. 423 §7 gibt s_Λ−1≤r(k)−1, mithin r(k)≥s_Λ, außer in dem dort separat behandelten p−1-kollinearen Fall. Die Graphcharts wechseln mit z∞, deshalb ist der Schritt zur gemeinsamen Bedingung an mehreren K-Punkten noch offen. Die Formulierung in §6 Punkt 2 ist in genau diesem Sinne korrekt. Lemma F folgt aus dem zitierten Blokhuis–Wilbrink-Resultat: ein Q auf ℓ_z liefert einen Nukleus der (p+1)-Menge K∪{Q}, für Q∉K und z≠Q; K∪{Q} ist nicht kollinear. Es ist nur ein übernommener Literaturanschluss und geht nicht in Satz B ein.

**Korrektur der Hürde:** Die Tabelle Nr.8 behauptet, bekanntes Beispiel des schweren Restes sei nur der Sondertyp p−1 kollinear plus eine. Das widerspricht dem eigenen §5: p=17 mit f=x¹³+6x⁵ hat |Z|=12, b=8, R=6>17/4, M₀=5, keine reiche Spalte schon bei d=1. Unabhängig nachgerechnet haben **alle zwölf** Kernpunkte ρ=6; also ist H_ρ nichtkollinear. Bei kleinen Primzahlen tritt die geometrische Alternative somit auch außerhalb des Sonderfalls ein. Sie ist kein Gegenbeispiel zur schwachen Form und sagt nichts über ein asymptotisches Scheitern. Die neue B*-Vermutung muss ausdrücklich asymptotisch formuliert bleiben, wie Opus es getan hat.

### 4.4 Weitere Zählkorrektur: p=7 (R)

Opus' `klein_exhaustiv.py` durchläuft tatsächlich sämtliche normalisierten Graphen f(0)=f(1)=0. Diese Überdeckung ist korrekt, wenn Z≠∅: aus einem Kernpunkt entsteht der Graphchart; Subtraktion der affinen Geraden durch (0,f(0)),(1,f(1)) normiert ihn. Ein Z-leerer Fall wäre für R ohnehin trivial. **Aber:** die Routine `rho_profile` wird nur innerhalb `if b > best[M0][0]` ausgeführt. Sie kontrolliert daher einen Rekordhalter je M₀, nicht alle R-Werte aller Datensätze. Die Tabelle Nr.5 des Textes verallgemeinert das Ergebnis unzulässig.

Unser Programm berechnet R für **jeden** spannenden Graphen (124 bei p=5, 16.806 bei p=7), nicht bloß Rekorde. Für p=5 ist R=0 in den 104 Nicht-Sonderfällen korrekt. Für p=7 ergeben sich folgende Nicht-Sonderfälle mit R>0:

| M₀ | Größe Z | b | R | Anzahl |
|---:|---:|---:|---:|---:|---:|
|4|6|3|2|252|
|4|7|4|4|588|
|5|6|3|2|252|
| | | | **Summe** | **1092** |

Konkreter normalisierter Gegenbeleg: p=7, f=(0,0,0,0,0,1,3), M₀=5, R=2. Noch einfacher ist der Halbkegelschnitt H bei p=7 selbst: M₀=4, |Z|=7, R=4. Das ist kein §3-Sonderfall (M₀≤p−2). Für p=7 haben also auch außerhalb des Sondertyps 1.092 der 16.764 spannenden normalisierten Graphen R>p/4. Die Rekordwerte b=6 (bei 8-Bogen) bzw. die R=0-Aussage am ausgewählten Rekordhalter bleiben richtig. Die allgemeine R=0-Aussage in Nr.5 und die textliche Bezeichnung der einzigen kleinen Abweichung sind zu berichtigen. Das ändert keine Herleitung von Satz B oder der asymptotischen Hürde.

### 4.5 Familienrechnung und Grenzen (R/Ü)

`families.py` im eigenen ZIP berechnet sämtliche R-Werte (nicht nur für Rekordhalter) mittels des projektiven Inzidenzprüfers. Sie bestätigt die Binomzahlen aus Opus §5.2: 367/669/1693/2463, maximale b=4/0/8/8; Anzahl mit b≥3: 2/0/2/2; davon Bögen 2/0/0/2. Die einzigen R>p/4 in diesem Bereich sind bei p=17 die zwei Funktionen x¹³+6x⁵, x¹³+11x⁵ (gleiche Größen b=8, |Z|=12, R=6). In der Zweiklassenfamilie sind es bei p=17 vier Parameterpaare (m,c)=(5,8),(5,15),(13,2),(13,9), alle mit denselben Größen. Die übrigen angegebenen Primzahlen p=13,19,23,29,31 haben in dieser Familie keine R>p/4 außerhalb des Sonderfalls. Das stimmt mit der **Typen**-Beschreibung im Bericht überein; eine vollständige Klassifikation sämtlicher Graphen ab p=11 ist damit nicht geleistet. Die heuristische Suche und W-Schichten-Experimente wurden als solche gelesen, nicht in diesem Auftrag nochmals vollständig ausgeführt. Sie können B* nicht beweisen und schließen die Existenz anderer W-Schichten nicht aus.

---

# Teil 2 — Was sich ergibt (vermutet, keine ausgeführten Beweise)

1. Die passende geometrische Zielaussage ist nicht „viele Kerne liegen nahe einer Geraden“, sondern **die schweren Kernpunkte sind für große p kollinear**. Ein bloßer Satz über zwei sehr lange Kerngeraden wäre zu schwach, weil auch viele kurze Kerndreier einen großen ρ-Preis erzeugen können. Die volle gemeinsame Nukleus-Bedingung an drei nichtkollinearen schweren Punkten ist der nächste natürliche Ansatz.
2. In einem Restmodell dürfte die gleichzeitige hohe Hasse-Berührordnung in mehreren Graphcharts mit der Sekanteninzidenz und den Hermite-Momenten gekoppelt werden müssen. Der Halbkegelschnitt ist jetzt ein analytisch kontrollierter Positivtest: große, stark verteilte **leichte** Kerne dürfen nicht versehentlich als unzulässig aussortiert werden.
3. Die Literatur zu exterior sets of conics gibt einen sauber benannten Zusatzhebel für ganze Kernkegelschnitte. Sie sollte mit den kleinen exakten Nichtkollinear-Maxima abgeglichen werden, bevor eine allgemeine Nicht-Existenz p≥11 in einen Satz übernommen wird; eine bloße Vergrößerung des Cliquenprogramms ersetzt diese Strukturfrage nicht.

## Reproduzierbarkeit

Eigene Programme `check.py` (Projektiv-Inzidenzmasken, Konstanten, B1, H, vollständige kleine Graphen, echte (B)/(G)-Gegenprobe zu unbeschränktem B2), `cliques.py` (maximale nichtkollineare exterior sets, eigene bitset-Suche mit Färbungsobergrenze), `families.py` (vollständige Binom-/Zweiklassenfamilien inklusive R). Im ZIP: POSIX-`run.sh`, Referenzdateien und Laufprotokoll. Kein Heuristiklauf ist in einem Ausschluss als Volltest benutzt. Das eigene Programm überprüft insbesondere alle 16.806 spannenden normierten Graphen p=7 und erkennt den unzulässigen Schluss im ursprünglichen Rekordhalter-Skript. Die ursprüngliche Opus-Laufzeit-/Referenzangabe wurde gelesen, aber nicht mit `run_all.sh` vollständig wiederholt; der Auftrag verlangte eigene Prüfprogramme und diese wurden vollständig ausgeführt.

**Vollständiger eigener Referenzlauf:** `PYTHONSAFEPATH=1 sh run.sh`, Code 0, Wandzeit 23,09 s; alle drei Referenzen exakt bestätigt.
