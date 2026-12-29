Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: Baer-Kosetten und Hüllkurve in André- und subregulären Ebenen

29.12.2026 · STAERKE5-ANDRE-BAER · Opus (Claude Code, Cloud-Sitzung) · Basis `main @ aa15da4` (#843) · Branch `claude/vigilant-ritchie-wcjnmt`. Handbeweise **nicht gegengelesen (C)**. Dots Hall-Beweis (Nachtrag 335) ist ungeprüft und wird hier **nur als Methode** benutzt: Jede Aussage, die einen seiner Schritte übernimmt, trägt den Vermerk M.

Eingang: Fables Vermutung (Z) ([STAERKE5_ADDITIV_FABLE.md](STAERKE5_ADDITIV_FABLE.md) §2.6, §5), Dots Hall-Ausschluss ([STAERKE5_HALL_BAER_KOPPLUNG_DOT.md](STAERKE5_HALL_BAER_KOPPLUNG_DOT.md), Nachtrag 335), Nr. 421, 425, 427, 428. Skripte: [`scripts/fernziel/staerke5_andre_baer/`](../../scripts/fernziel/staerke5_andre_baer/).

**Belegarten.** H = Handbeweis hier (C, ungegengelesen); M = Schritt aus Dots Methode übernommen (Nachtrag 335, ungeprüft); L = Literatur (Ball–Lavrauw, *Arcs in finite projective spaces*, Satz 39; Segres Ovalsatz; beide wie bei Dot zitiert, hier nicht neu gelesen); R = exakte Rechnung mit Befehl in §6; V = Vermutung.

## Ergebnis zuerst

**Kein allgemeiner Satz für André-Ebenen mit K ≥ 2 ersetzten Reguli.** Die Methode bricht an genau einer Stelle: an der **Planarität der Baer-Kappe** (Dot §4). Für K ≥ 2 erlaubt Lemma D an einem nichtfreien Punkt bis zu L = 2t−1−[t gerade] ≥ 4s+2 Tangenten. Eine Ebene mit k = 3 Kappenpunkten liefert aber nur 3(s−2) sichere Tangenten. Also wird keine Dreierebene frei erzwungen, für kein s. Die verdrehte Kubik (s+1 Kosetten, keine vier Kappenpunkte in einer Ebene) besteht dann alle übertragenen Bedingungen. Die übrigen Kernschritte (Baer-Kappe, Hülle und freie Punkte, ebener Block, Kurve (C), Fernform) übertragen sich, Familie für Familie, auf jede subreguläre Ebene mit K ≤ (s−4)/5; die Hilfsrechnungen für kleine s (Profiltest §5, Rangtest §9) nicht. Die einzige natürliche Familie, in der die ganze Methode trägt, ist K = 1, also Hall.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Bogenform (§1).** In einer subregulären Ebene der Ordnung s² (K ersetzte Reguli, h_I verborgene geerbte Klassen) gibt es n = s²+1−K(s+1)−h_I geerbte Geraden (gewöhnliche F-Geraden) und r = K(s+1)−(2−h_I) Baer-Kosetten in K Familien λB_i. Jede Baer-Kosette hat genau n echte Tangentenpunkte, r_i−1 Schnitte in der eigenen Familie, r−r_i in fremden Familien und 2 Löcher. Der Hülle fehlen t = K(s+1)+h_I Richtungen: die K Reguli und die h_I verborgenen geerbten Steigungen. Ihre Fernform ist ∏_c (Y^{s+1}−cX^{s+1})² · ∏_verb (Y−mX)² (André-Koordinaten). | H; Strukturlemmata R (S1–S6, q = 25, 49, auch eine subreguläre Nicht-André-Ebene) | jede subreguläre Ebene, s ungerade |
| **André-Dualform (§1.3).** In André-Koordinaten (y = m x^{σ(m)} + c_m) sind drei Geraden gleichen Typs genau dann kopunktal, wenn die Punkte (m, c_m) in AG(2,q) kollinear sind. (x,y) ↦ (x^s,y) vertauscht ersetzte und nicht ersetzte Normklassen; deshalb K_eff = min(K, s−1−K). | H; R (S7, S8) | André |
| **Lemma V.** Ist eine ersetzte Familie ganz sichtbar, so ist ihre Kappe nicht eben (sonst gäbe es einen (s+2)-Bogen in PG(2,s)). | H (nach M §8) | jedes s, jedes K |
| **Satz PB (planarer Block).** Ist K ≤ (s−4)/5, so gibt es keinen Bogen der Form, bei dem s−1 oder mehr sichtbare Kosetten einer ersetzten Familie koplanare Kappenpunkte haben. Insbesondere ist keine Familienkappe eben. Die genauen Schwellen stehen in Tabelle 1: K = 1: s ≥ 7 für die ganze Kappe; K = 2: s ≥ 13; K = 3: s ≥ 17; K = 4: s ≥ 23. | M (§8: Kegelschnitt, Kurve (C), Fernform) + L + H (Übertragung, Schwelle s ≥ 5K+4 von Hand) + R (Tabellen bis s = 400 bzw. 2000) | subregulär, alle h_I |
| **Satz FF (Freiheitsfenster).** Hat eine Ebene k Kappenpunkte und gilt k(s−k−1) > L+(K−1)(s+1), so ist ihr Dualpunkt frei. Über alle Familien zusammen gibt es höchstens t solche Ebenen. Für großes s beginnt das Fenster bei k = 3K. | M (§3, §2.2) + H (fremde Familien) | subregulär, (BL) |
| **Bruchstelle (§3).** Für K ≥ 2 liegt k = 3 für kein s im Fenster (L ≥ 4s+2 > 3(s−2)). Die verdrehte Kubik mit imaginärer Sehne J ist eine Kappe aus s+1 Kosetten mit höchstens 3 Punkten je Ebene; sie verletzt weder PB noch FF. Bei K = 1 (Hall) fällt sie für s ≥ 17, denn alle C(s+1,3) Dreierebenen müssten frei sein und C(s+1,3) > t. | H + R (`kubik.py`: Kappe für s ≤ 23, Realisierung in GF(49)², GF(121)²; `schwellen.py` bis s = 400) | K ≥ 2 |
| **Stärkster Teilsatz T.** Sei K ≤ (s−4)/5. In jedem Bogen der Form hat jede Familienkappe S_i ⊂ PG(3,s) höchstens s−2 Punkte in jeder Ebene. Ebenen mit Schnittgröße im Fenster FF gibt es über alle Familien zusammen höchstens t = K(s+1)+h_I. Die Aussage ist scharf in dem Sinn, dass Kappen ohne Ebenen mit ≥ 4 Punkten nicht erfasst werden. | aus PB, FF | subregulär |
| **Zwei disjunkte Reguli liegen stets in einem gemeinsamen André-Netz** (subregulär vom Index 2 = André). Bei drei Reguli nicht: q = 25 hat 1950 disjunkte Tripel, 650 davon ohne gemeinsames Netz. | H (Skizze: Polare der äußeren Schnittgeraden) + R (300 bzw. 100 Zufallspaare, Tripel vollständig) | q = 25, 49 |
| **Gegenprobe q = 25, 27 (§5).** Mit einem eigenen Programm neu gerechnet: 0 Bögen der Form bei Hall, André {1,2}, André {1,4} (Fastkörper) und einer subregulären Nicht-André-Ebene (3 Reguli), über alle Paarbahnen. André 27: 0. Positivkontrollen: PG(2,25) 48, PG(2,27) 52. Das stimmt mit Fable überein. Die Methode selbst sagt bei s = 5 nichts (Bézout scheitert) und ist bei q = 27 nicht anwendbar (keine Baer-Teilebenen; jede gewöhnliche Gerade trifft jede ersetzte Nebenklasse in genau einem Punkt). | R | — |
| **Gegenprobe p = 7 (§5).** Von den neun Typen aus Nr. 421 erfasst die Methode nur Hall. Für André {1,2}, {1,3}, {3,4} (K_eff = 2) und {1,2,3}, {1,3,4}, Dickson (K_eff = 3) scheitert schon (BL) für h_I ≥ 1 bzw. alle h_I, und (PB) ist nicht erfüllt. Kein Widerspruch zu Nr. 421 (dort ein anderer Test: Einzelnachbar). | R | p = 7 |

Kein Tabellenwert, kein Array, kein Eintrag in RUN_LOG, THEOREMS oder STATUS (Auftrag).

## 1. Die Bogenform in subregulären und André-Ebenen

### 1.1 Spreizung und Familien

Sei s ungerade Primzahlpotenz, q = s², F = F_q, und D = {y = mx : m ∈ F ∪ {∞}} die reguläre Spreizung. Ein **Regulus** von D ist eine Baer-Teilgerade R = g(PG(1,s)) ⊂ PG(1,q) mit g ∈ PGL(2,q). Seine Gegenreguluskomponenten sind die Baer-Teilebenen λB mit B = G(F_s²) (G ∈ GL(2,q) über g) und λ ∈ F*/F_s*. Eine **subreguläre Ebene** Π entsteht, wenn man K paarweise disjunkte Reguli R_1, …, R_K durch ihre Gegenreguli ersetzt. **André:** Alle R_i liegen in einem André-Netz, das heißt nach Koordinatenwahl R_c = {m : N(m) = c} mit c ∈ C ⊂ F_s*, |C| = K, N(m) = m^{s+1}. Die ersetzten Komponenten sind dann {y = m x^s : N(m) = c}, ihre Nebenklassen y = m x^s + c_m. Hall ist K = 1.

Rechnung S2/S3: Jede ersetzte Komponente ist eine affine Baer-Teilebene. Die Komponenten einer Familie sind genau die F*-Vielfachen einer von ihnen. Die Richtungsmenge jeder Komponente ist der Regulus.

### 1.2 Zählung der Bogenform

Zwei Klassen sind verborgen: h_I geerbte und h_B = 2−h_I Baer-Klassen; h_i davon in Familie i. Dann gilt:

    n   = q+1−K(s+1)−h_I       sichtbare geerbte Geraden y = m x + c_m (gewöhnliche F-Geraden)
    r   = K(s+1)−h_B           sichtbare Baer-Kosetten, r_i = s+1−h_i je Familie, n + r = q − 1
    |K| = n+1                  Dualbogen der geerbten Geraden samt V∞ (Ferngerade)
    t   = q+2−|K| = K(s+1)+h_I fehlende Richtungen der Hülle

**Geerbt** sind die n Klassen aus D, deren Geraden gewöhnliche F-Geraden bleiben. **Baer-Kosetten** sind die r Nebenklassen der Gegenreguli, also affine Baer-Teilebenen. Punkte einer sichtbaren Baer-Kosette β der Familie i (q = n + (r_i−1) + (r−r_i) + 2):

- **n echte Tangentenpunkte**, nämlich die Schnitte mit den n geerbten Geraden. Sie sind paarweise verschieden und liegen auf keiner weiteren sichtbaren Geraden (sonst wären drei kopunktal). Also verschwindet die Hülle Φ dort.
- r_i − 1 Schnitte mit Kosetten der eigenen Familie,
- r − r_i Schnitte mit Kosetten fremder Familien (**neu gegenüber Hall**),
- genau 2 Löcher.

**Fehlende Richtungen.** Den Tangenten an V∞ entsprechen die t Steigungen ohne sichtbare geerbte Gerade, nämlich ⋃R_i und die h_I verborgenen geerbten Steigungen. Nach Ball–Lavrauw (Satz 39, L) ist die Fernform von Φ ein Skalar mal dem Quadrat ihres Produkts. In André-Koordinaten ist das ∏_{c∈C}(Y^{s+1}−cX^{s+1})² · ∏_{verb}(Y−m_vX)². Jede fehlende Richtung tritt **genau doppelt** auf.

### 1.3 André-Dualform und Symmetrie

**Lemma AD (H, R: S7).** Drei Geraden y = m_j x^e + c_j gleichen Typs (e = 1 oder e = s) sind genau dann kopunktal, wenn die Punkte (m_j, c_j) in AG(2,q) kollinear sind. *Beweis.* Für e = s: Aus m_1x^s+c_1 = m_2x^s+c_2 folgt x^s = (c_2−c_1)/(m_1−m_2), und x ist eindeutig. Die dritte Gleichung verlangt (c_3−c_1)/(m_1−m_3) = (c_2−c_1)/(m_1−m_2). □

Eine Bogenform in einer André-Ebene ist also eine Menge von q−1 Punkten (m, c_m) über den sichtbaren Steigungen, in der jede Typklasse für sich keine drei kollinearen Punkte hat. Dazu kommen gemischte, „verdrehte“ Bedingungen; für zwei Baer-Geraden und eine geerbte lautet sie: Mit u = (c_2−c_1)/(m_1−m_2) gilt m_3u^s+c_3 ≠ m_1u+c_1.

**Lemma S (H, R: S8).** φ(x,y) = (x^s, y) ist F_s-linear und bildet André(C) auf André(F_s* \ C) ab. Damit ist André mit K ersetzten Normklassen isomorph zu André mit s−1−K, und K_eff = min(K, s−1−K). Für K_eff = 1 ist das Hall.

**Lemma 2R (H-Skizze, R).** Zwei disjunkte Reguli liegen stets in einem gemeinsamen André-Netz. *Skizze:* Im Modell der elliptischen Quadrik Q ⊂ PG(3,s) entsprechen Kreise Ebenen. Zwei disjunkte Kreise geben eine zu Q äußere Schnittgerade ℓ. Deren Polare ℓ^⊥ ist eine Sekante, und ihre beiden Punkte sind die Träger, bezüglich derer beide Kreise Normkreise sind. Rechnung: q = 25 mit 300, q = 49 mit 100 zufälligen disjunkten Paaren, jedes mit Trägerpaar. Subreguläre Ebenen vom Index 2 sind also André. Erst ab drei Reguli gibt es echte Nicht-André-Fälle: Bei q = 25 sind 650 der 1950 disjunkten Tripel ohne gemeinsames Netz.

## 2. Was sich von Dots Beweis überträgt

Der Schlüssel: **Jeder Schritt Dots betrifft eine einzelne Familie und die geerbten Geraden.** In den Koordinaten z' = G_i^{-1} z der Familie i ist sie die Hall-Familie λF_s², und die geerbten Geraden bleiben gewöhnliche F-Geraden (G_i ist F-linear). Die fremden Familien gehen nur über ihre Schnittpunkte ein.

| Schritt (Dot) | überträgt? | Bedingung, neue Größe | Belegart |
|---|---|---|---|
| §3 Kappe S_i ⊂ PG(3,s) je Familie, r_i Punkte; kopunktal ⇔ kollinear | ja, wörtlich | — | M; R (S5: q = 25 voll, je 312 500 Tripel; q = 49 Stichprobe) |
| §3 Ebene E ↔ gewöhnliche Gerade g_E mit Richtung in R_i; Kosette in E ⇔ g_E trifft sie in s Punkten | ja | — | M; R (S6: s²(s+1) Geraden ↔ verschiedene Ebenen) |
| Fremde Familien auf g_E | **neu** | jede fremde Kosette trifft g_E in **genau einem** Punkt (Baer-Teilebene, Richtung nicht in R_j) | H; R (S4) |
| §2.2 Hülle Φ vom Grad 2t, Lemma D, Linienfaktoren | ja, wenn (BL): s² ≥ 3K(s+1)+3h_I | t wächst linear in K | L, M |
| §2.2 Freie Punkte: f ≤ t (doppelte Linienfaktoren) | ja | die Kegelschnittschranke (F) bräuchte Dots Nichtkonizität (§2.1); nicht übertragen, nicht nötig | M |
| §3 (H): sichere Tangenten auf g_E | ja, abgeschwächt | k(s−k+1) − H(E) − X(E), X(E) ≤ r−r_i ≤ (K−1)(s+1) fremde Punkte | H |
| §4 Planarität (k = 3 erzwungen frei) | **nur K = 1** | k(s−k−1) > L + (K−1)(s+1) scheitert für K ≥ 2 bei k = 3 | H, R |
| §5 Profiltest s = 11, 13 | nein für K ≥ 2 | H_3 = 0: Dreierebenen haben keine Lochpflicht | H |
| §8 ebener Block → Kegelschnitt-Offsets → (Q) → Kurve (C), Grad 2s−1 | ja, je Familie | b ≥ s−1 koplanare Kosetten; b = s+1 ist sofort unmöglich | M |
| §8.3 Bézout: b(n−s+b−1) > 2t(2s−1) | ja für K ≤ (s−4)/5 | n, t wie §1.2 | M + H |
| §8.3 Fernform: x^{s−1} ∣ top(Φ) unmöglich | ja | die reelle Richtung x = 0 der Familie ist fehlend, also mit Vielfachheit genau 2 | M + H |
| §9 Rangtest (s = 7) | formal ja, praktisch nein | (BL) scheitert bei s = 7 für K ≥ 2, h_I ≥ 1 | R |

### 2.1 Satz PB (planarer Block)

**Satz PB.** *Sei Π subregulär der Ordnung s² mit K ≥ 1 ersetzten Reguli, s ungerade Primzahlpotenz, und K ≤ (s−4)/5. Dann gibt es zu keinem verborgenen Klassenpaar einen Bogen der Form, in dem für eine Familie i mindestens s−1 sichtbare Kosetten koplanare Kappenpunkte haben.*

*Beweis (M + H).* Angenommen, b ≥ s−1 Kosetten der Familie i liegen koplanar. Für b = s+1 entsteht mit E = J ∩ Ebene ein (s+2)-Bogen in PG(2,s); das ist unmöglich (Lemma V). Sonst nimm b ∈ {s−1, s} der Kosetten. In den Koordinaten der Familie folgt aus Dot §6/§8: Die Offsets liegen auf einer reellen Geraden, die b Punkte bilden mit E einen Bogen der Größe ≥ s, und dieser liegt in einem Kegelschnitt (Segre bzw. Dots Ergänzung für s ≥ 7). Die Normalform (Q) ist erreichbar. Alle benutzten Transformationen sind F-affin (Skalar aus F, reelle 2×2-Matrix, Translation). Sie erhalten die gewöhnlichen Geraden und die Menge der reellen Richtungen der Familie i. Was mit den anderen Familien geschieht, spielt keine Rolle.

Die b Kosetten liegen (für x ≠ 0) auf der absolut irreduziblen Kurve (C) vom Grad 2s−1, deren Fernform θx^{s−2}(x^sy−xy^s) ist. Auf ihr liegen mindestens b(n−s+b−1) Tangentenpunkte (§1.2: je Kosette n, davon höchstens s−b+1 auf x = 0). Diese Zahl hängt nicht an den fremden Familien. Aus b(n−s+b−1) > 2t(2s−1) folgt nach Bézout F ∣ Φ. Dann teilt x^{s−1} die Fernform von Φ. Aber x = 0 ist eine reelle Richtung der Familie i, also fehlend, und hat in der Fernform Vielfachheit genau 2 < s−1. Widerspruch.

Schwelle von Hand (H): Ungünstigster Fall h_I = 2, b = s−1, K = (s−4)/5. Dann ist 5·[(s−1)(n−2) − 2t(2s−1)] = 13s² − 44s + 23 > 0. Die Differenz (s−1)(n−2) − 2t(2s−1) fällt in K (n fällt, t wächst); deshalb gilt die Ungleichung für alle kleineren K, und b = s ist schwächer (s(n−1) − (s−1)(n−2) = n+s−2 > 0). (BL) folgt aus 2s² + 9s − 18 ≥ 0. Die Rechnung bestätigt das für alle ungeraden s < 2000, K < 60. □

**Tabelle 1 (R, `schwellen.py`).** Kleinstes s, ab dem die Bedingung für alle h_I gilt (geprüft bis s = 400):

| K | (BL) | PB, ganze Familienkappe | PB, Teilblock b ≥ s−1 |
|---|---|---|---|
| 1 | 5 | 7 | 9 |
| 2 | 9 | 13 | 13 |
| 3 | 11 | 17 | 17 |
| 4 | 17 | 23 | 23 |
| 5 | 17 | 27 | 27 |
| 6 | 23 | 37 | 37 |
| 10 | 37 | 53 | 53 |

Die erste Zeile (K = 1: s ≥ 7) reproduziert Dots Tabelle §8.3 (dd 240 > 208, dh 280 > 234). Der Teilblock b = s−1 bei h_I = 2 und s = 7 (228 ≤ 260) ist genau Dots „zu schwache Bézout-Zahl“.

### 2.2 Satz FF (Freiheitsfenster)

**Satz FF.** *Es gelte (BL). Sei E eine Ebene mit k Punkten der Kappe S_i und k(s−k+1) − 2k − (r−r_i) > L, L = 2t−1−[t gerade]. Dann ist der Dualpunkt von g_E frei. Freie Punkte gibt es höchstens t; verschiedene (i, E) geben verschiedene g_E.*

*Beweis (M + H).* Auf jeder der k Teilgeraden (je s Punkte) liegen k−1 Schnitte der eigenen Familie. Jeder übrige Punkt ist ein Loch, ein Schnitt mit genau einer geerbten Geraden (Tangentenpunkt) oder ein Schnitt mit genau einer fremden Kosette. Fremde Kosetten treffen g_E je **einmal** (S4). Also gibt es mindestens k(s−k+1) − H(E) − X(E) Tangenten außer der Fern-Tangente, mit H(E) ≤ 2k und X(E) ≤ r−r_i. Ist der Punkt nicht frei, so gibt es nach Lemma D und Parität (|K|−τ gerade) höchstens L solche Tangenten. Die Richtungen der g_E liegen in R_i, und die Reguli sind disjunkt; daher ist die Zuordnung injektiv. f ≤ t: Jeder freie Punkt ist ein doppelter Linienfaktor von Φ, und Φ hat Grad 2t. □

Für großes s beginnt das Fenster bei k = 3K (K = 2: 6, K = 3: 9, K = 4: 12, K = 5: 15; Tabelle 2 in der Referenzausgabe) und reicht bis etwa s − 3K.

### 2.3 Teilsatz T

**Teilsatz T.** *Sei K ≤ (s−4)/5. In jedem Bogen der Form einer subregulären Ebene der Ordnung s² mit K ersetzten Reguli gilt für jede Familienkappe S_i ⊂ PG(3,s) (|S_i| = s+1−h_i):*
*(a) Keine Ebene enthält s−1 oder mehr Punkte von S_i (PB); insbesondere ist S_i nicht eben.*
*(b) Ebenen, deren Schnittgröße k im Fenster FF liegt, gibt es über alle Familien zusammen höchstens t = K(s+1)+h_I.*
*Für K = 1 und s ≥ 17 liegt k = 3 im Fenster; dann folgt aus (b) die Planarität (Dot §4) und mit (a) der Ausschluss. Das ist Dots Hall-Satz.*

## 3. Die Bruchstelle

**Genau hier bricht es:** Dot §4, erster Satz: „Für jedes k ∈ [3, p−4] gilt k(p−k−1) ≥ 3p−12 > L.“ Bei Hall ist L = 2t−1−e ≈ 2s+2h. Bei K ≥ 2 ist

    L ≥ 2·(2(s+1)) − 2 = 4s + 2 > 3(s − 2) ≥ k(s−k+1) − 2k für k = 3.

Keine Dreierebene wird frei erzwungen. Das gilt für **jedes** s, nicht nur für kleine. Rechnung: alle ungeraden s ≤ 400, 2 ≤ K ≤ 30, h_I ≤ 2. Ursache ist nicht die neue Größe X(E) der fremden Familien, sondern das Wachstum der Hüllkurvenklasse: Ein nichtfreier Punkt darf bis zu 2t ≈ 2K(s+1) Tangenten haben, eine Dreierebene liefert nur etwa 3s.

**Rechnung, die den Bruch zeigt (`kubik.py`, R).** Die Kappe X(t:u) = [−tN : uN : t³ : u³] mit N = t² − νu² (ν Nichtquadrat) ist eine verdrehte Kubik. Die Achse J ist eine imaginäre Sehne (N = 0). Daher ist ℓ nie null, und die Projektion von J ist bijektiv auf PG(1,s). Das sind s+1 Kosetten aller s+1 Komponenten einer Familie, paarweise schneidend, keine drei kopunktal.

- Für s = 7, 11, 13, 17, 19, 23 geprüft: Die Punkte sind eine Kappe, keine vier liegen in einer Ebene (alle Teilmengen).
- Direkt in GF(49)² und GF(121)² realisiert. Jede gewöhnliche Gerade reeller Richtung trifft höchstens 3 der Kosetten in s Punkten. Verteilung bei s = 11: 440 / 660 / 132 / 220 Geraden mit 0 / 1 / 2 / 3 Kosetten; 220 = C(12,3).
- Bei K = 1 und s ≥ 17 sind alle C(s+1,3) Dreierebenen frei erzwungen, und C(s+1,3) > t (s = 17: 816 > 20). Die Kubik fällt.
- Bei K = 2 liegt k = 3 nie im Fenster. Das Fenster beginnt bei k_min = 10, 8, 7, 7, 6 für s = 23, 29, 31, 37, 47. Die Kubik hat keine Ebene mit ≥ 4 Punkten; PB und FF sind leer erfüllt.

Damit ist Teilsatz T für K ≥ 2 das Stärkste, was diese Methode ohne neuen Baustein liefert. Ein Beweis von (Z) für André-Ebenen müsste nichtebene Familienkappen mit kleinen Ebenenschnitten ausschließen; die verdrehte Kubik ist der kanonische Testfall.

## 4. Was die anderen Schritte bei K ≥ 2 noch geben

- **Lemma V** (jedes s): Bei K ≥ 3 ist mindestens eine Familie ganz sichtbar (nur 2 verborgene Klassen). Ihre Kappe hat s+1 Punkte, ist nicht eben und projiziert bijektiv auf PG(1,s).
- **André-Symmetrie:** K und s−1−K sind gleichwertig. Die Schwellen gelten also für K_eff = min(K, s−1−K). André-Ebenen mit K_eff = 1 sind Hall.
- **Nichtkonizität (Dot §2.1)** wird nicht gebraucht (f ≤ t genügt). Sie würde f ≤ (K−1)(s+1)+h_I+2 geben, also nichts Besseres.

## 5. Gegenprobe

### 5.1 q = 25 und q = 27: unabhängige Bogensuche

`bogen.c` ist ein neues Programm. Es arbeitet mit Geraden als Punktlisten, Vorwärtsprüfung über Bitmasken, dynamischer Klassenwahl und Homothetie-Reduktion an der dritten Klasse; es übernimmt nichts von Fables `arcs.c`. Es zählt die Bögen der Form modulo Translationen, für jede Bahn verborgener Klassenpaare unter einer im Programm nachgeprüften Kollineationsgruppe ((x,y) ↦ (ax^f, by^f), Vertauschung). Die Summe der Bahngrößen ist jeweils C(q+1,2).

| Ebene | K | Paarbahnen | Bögen der Form | Fable |
|---|---|---|---|---|
| PG(2,25) (Positivkontrolle, ein Paar) | 0 | 1 von 10 | 48 = 2(q−1) | 48 |
| Hall(25) | 1 | 23 (alle) | 0 | 0 |
| André {1,2}, q = 25 | 2 | 19 (alle) | 0 | 0 |
| André {1,4} (regulärer Fastkörper), q = 25 | 2 | 14 (alle) | 0 | 0 |
| subregulär, 3 Reguli ohne gemeinsames André-Netz, q = 25 | 3 | 32 (alle) | 0 | 0 (alle 20) |
| PG(2,27) (Positivkontrolle, ein Paar) | 0 | 1 von 7 | 52 | 52 |
| André, q = 27 (y = m x³ auf N = 1) | — | 10 (alle) | 0 | 0 |

Die genauen Zeilen stehen in `referenz/ausgabe.txt`, Abschnitt 5.

Einordnung: Fables Befunde stimmen. **Die Methode sagt bei s = 5 nichts.** (PB) verlangt s ≥ 7 (Kegelschnitt-Ergänzung), und die Bézout-Ungleichung scheitert dort bei allen K, für K ≥ 2 schon (BL). Ein Widerspruch zwischen Methode und Rechnung ist also nicht möglich. Die Nullen bei q = 25 sind stärker als alles, was die Methode dort liefern könnte. **q = 27** ist kein Quadrat: Es gibt keine Baer-Teilebenen. Jede gewöhnliche Gerade nicht ersetzter Steigung trifft jede ersetzte Nebenklasse in genau einem Punkt (4914 von 4914 Paaren). Kappe, Ebenen ↔ Geraden und Kurve (C) sind dort nicht definiert.

### 5.2 Die neun Typen bei p = 7

| Typ (Nr. 421) | K_eff | (BL) h_I = 0/1/2 | PB (ganze Kappe) | Methode greift? |
|---|---|---|---|---|
| regulär | 0 | — | — | nein (desarguessch, Bögen existieren) |
| Hall {1} | 1 | ja/ja/ja | ja | ja (Dots Satz, hier nicht geprüft) |
| André {1,2}, {1,3}, {3,4} | 2 | ja/nein/nein | nur h_I = 2 (trivial: Lemma V) | nein |
| André {1,2,3}, {1,3,4}, Dickson {1,2,4} | 3 | nein/nein/nein | nur h_I = 2 (trivial) | nein |
| außergewöhnlicher Fastkörper | — | — | — | nicht als subregulär behandelt |

Kein Konflikt mit Nr. 421 und Nr. 425. Dort fallen diese Typen als **Einzelnachbar** eines Hall-Quotienten; das ist eine andere Aussage als die Bogenform. Bei p = 7 bleibt für K ≥ 2 nur der Katalog- bzw. Rangweg (Dot §9). Er bräuchte dort (BL), und das scheitert schon.

## 6. Rechnungen und Reproduktion

Lauf `STAERKE5-ANDRE-BAER`, 29.12.2026. Zielzelle `CA(q^5; 5, q+2, q)` über die Dreierschnitt-Ebenen (keine Array-Suche, kein Array). gcc 13.3.0 (`-O2`, C99), Python 3 (nur Standardbibliothek). Cloud-Container mit 4 Kernen. Kein Zufall außer festen Seeds in `struktur.py` (Stichproben S5 bei q = 49, S7, Zwei-Kreise-Test). Kein `unc`-Bestwert.

| Datei | Inhalt |
|---|---|
| `gf.py` | GF(p^h) mit geprüftem irreduziblem Polynom |
| `ebene.py` | reguläre, André- und subreguläre Spreizungen, Spreizungsprüfung, Kollineationen, Paarbahnen, Dateiausgabe |
| `struktur.py` | S1–S8 (§1, §2), Zwei-Kreise-Test, Nicht-André-Tripel |
| `schwellen.py` | Tabellen 1–3: (BL), (PB), Fenster FF, Bruch bei k = 3 |
| `kubik.py` | verdrehte Kubik als Familienkappe, Realisierung, Zählung (§3) |
| `typen.py` | Gegenprobe p = 7, q = 25, q = 27 (§5) |
| `bauen.py`, `bogen.c` | Ebenendateien und unabhängige Bogensuche (§5.1) |
| `run_all.sh` | alles; Ausgabe `ausgabe.neu`, byteweiser Vergleich mit `referenz/ausgabe.txt` |

```bash
cd scripts/fernziel/staerke5_andre_baer
sha256sum -c SHA256SUMS
JOBS=4 bash run_all.sh      # "Referenzvergleich: OK"
```

Laufzeit `run_all.sh`: 10 min 54 s Wandzeit, 40,6 CPU-Minuten (JOBS=4). Davon Bogensuche q = 25: etwa 10 s je Paarbahn (2,6·10⁷ Knoten), q = 27: etwa 2 min je Paarbahn (2,5·10⁸ Knoten). Durchsatz etwa 2·10⁶ Knoten/s je Kern. Zweiter Lauf byteweise gleich (Referenzvergleich OK).

## 7. Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Kappen niedrigen Grades.** Sind die Offsets einer Familie Polynome vom Grad d in t (eben: d = 2, Kubik: d = 3), so liefert die Elimination von t eine Kurve vom Grad etwa (2d−1)s, analog zu (C). Bézout trägt, solange dieser Grad mal 2t unter etwa s³ bleibt, also für d ≲ s/(4K). Als Erstes die Kubik prüfen: Irreduzibilität und Fernform. Allgemeine Kappen (d ≈ s) bleiben offen.
2. **Kopplung der Familien.** Jeder Kreuzpunkt X_{λμ} zweier Familien liegt auf s+1 Ebenen durch P_λ und auf s+1 Ebenen durch P_μ. Die Kappen S_i und S_j sind also nicht unabhängig. Dieser Zusammenhang ist hier nicht ausgenutzt.
3. **Kleinster offener Fall mit voller Übertragung:** K = 2 bei s = 13 (Ordnung 169). Dort gelten (BL) und (PB), das Fenster ist aber leer. Ein Rangtest nach Dot §9 wäre der direkte Weg; Aufwand ungeschätzt.

## Credit

Fable (Vermutung (Z), Rechnungen 25/27), Dot (Baer-Kappe, Hüllkurvenschluss, Kurve (C), Nr. 427), Opus (Nr. 421, 425, 428). Neu hier (Opus): Übertragungstabelle §2, Satz PB samt Schwelle K ≤ (s−4)/5, Satz FF mit fremden Familien, Teilsatz T, Bruchstelle mit der Kubik als Zeugen, André-Dualform, Zwei-Reguli-Lemma, die unabhängige Bogensuche.

## HANDOVER

```text
branch: claude/vigilant-ritchie-wcjnmt
commit: siehe PR (Bericht + scripts/fernziel/staerke5_andre_baer/)
target: (Z) fuer Andre-/subregulaere Ebenen der Ordnung s^2 (Bogenform); keine Array-Suche
live_record: unveraendert; kein Tabellenwert, kein Array
run_log_last3 (nicht angefasst): STAERKE5-VERMUTUNG-B-P7 (#841); GEGENLESE-SCHWERE-KERNE (#842);
  STAERKE5-HALL-BAER-KOPPLUNG (Dot, Upload)
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; test_verifiers 23/23; git diff main -- verifiers/ leer
files: neu docs/fernziel/STAERKE5_ANDRE_BAER_OPUS.md, scripts/fernziel/staerke5_andre_baer/ (8 Quellen, run_all.sh,
  referenz/ausgabe.txt, SHA256SUMS) / geaendert: keine / geschuetzte Pfade: leer
deviations: kein allgemeiner Satz fuer K >= 2 (Abbruchregel: Bruchstelle, Teilsatz T, Kubik-Rechnung geliefert);
  Dots Beweis ungeprueft als Methode verwendet; Nichtkonizitaet (Dot 2.1) nicht uebertragen; aussergewoehnlicher
  Fastkoerper p = 7 nicht behandelt; q = 25 Positivkontrolle nur ein Paar
unverified: Satz PB, Satz FF, Teilsatz T (H auf M: Dot §2.2, §3, §6, §8 ungeprueft); Lemma 2R (Skizze);
  Ball-Lavrauw Satz 39 und Segre zitiert (L); Bogensuche q = 25, 27 (R, ein Programm, eigenfamiliaer)
repro: cd scripts/fernziel/staerke5_andre_baer && JOBS=4 bash run_all.sh (10 min 54 s, 4 Kerne);
  referenz/ausgabe.txt SHA-256 6c297d083db79ebf69f6264a327a5242a8d98512ef5443eaf750f506f3ffb50a
decision_question: (1) Fremdgegenlese (nicht Claude) fuer §2 (Uebertragung) zusammen mit Dots Nachtrag 335?
  (2) Naechster Schritt: Kubik-Kurve (Vorschlag 1) oder Rangtest K = 2, s = 13 (Vorschlag 3)?
  Formel/Vorhersage/Tabellenwert: entfaellt (keine Zelle)
```
