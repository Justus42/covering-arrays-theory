# R3-TQ-DICHOTOMIE (K) — Robuste Singleton-Kapazität, fehlendes nichtisoliertes Kostenkonto

**Status: Beweis zur Gegenlese für eine Seite von Teilfrage 1; zweite Seite offen.** Eine robuste Fassung der Exklusivität I2 gilt auch mit nur einem Teil global sauberer Zeugen. Es gibt darüber hinaus eine rein lokale, quantitativ stärkere Kostenschranke für fast isolierte Schnitte, ohne Ganzzahl- oder große-q-Approximation. Die nichtisolierte Seite lässt sich nicht durch bloßes Verbuchen der Nachbarebenen schließen: Schon das echte lokale Profil S₂ verbraucht viele solche Nachbarinzidenzen bei Quote genau 1. Keine neue unbedingte Konstante über 3; Abbruch vor Teilfrage 2.

## 0. Rahmen und Lesebasis

**Status: Beweisgrundlage (dokumentierte Lesung).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, fixierter Commit [`b9ad2e4417e60c91bb1b93f83d3e6d4417a46400`](https://github.com/Justus42/covering-arrays-theory/commit/b9ad2e4417e60c91bb1b93f83d3e6d4417a46400). Auftragsdatei und Theorie ausschließlich aus der genannten Lesebasis; Dateiabrufe lieferten auch angrenzenden Text derselben Dateien. Keine Literaturrecherche, keine Repo-Änderung. Ein Durchgang.

| Datei unter `docs/fernziel/` | Benutzte Stellen | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_DICHOTOMIE.md` | vollständig | `42fbfec71bafbfedd8606afc862b44bacc1b7fda` |
| `R3_TQ_ISOLIERT_CHATGPT.md` | I0–I5 | `385afc4fbbf626bf4a303cc84effe89465e2dac0` |
| `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md` | L0, L1, T, K3 | `98884e2d581842aca32cb9821905f985f1f690f9` |
| `R3_TQ_J_MESSUNG_ABNAHME_CLAUDE.md` | Urteile | `f2d7d2264dc9267604eb4554b9007f8e3c5d4734` |
| `R3_TQ_KONSTANTE_OPT_CHATGPT.md` | D8, D9, S₂-Kontrolle | `f483c65c6ca64625ffbbda818818f4756600187c` |
| `R3_TQ_STABILITAET_CHATGPT.md` | S1–S4, G5, C1–C2 | `dc5475c924f7a7c6b2f97a76d8f14ace6f802744` |
| `messung/SATZ_T_MESSUNG.md` | Messung und Datenherkunft | `1a5d626cf995757211b0ef7d5c6a1836bfc8ebba` |

Die beiden ausdrücklich verlangten Array-Rohdateien wurden zusätzlich nur für die Prüfpflicht am in der Messung genannten ca-tools-Commit `0030f9bd97c2692e8de8254beb92e18f6b20a644` gelesen. Die Dateinamen wurden über die dortige Quellenangabe und die Dateisuche aufgelöst; keine weitere mathematische Quelle verwendet. Pfade und Blob-SHAs in §4.

Notation: `n=q+2`, `B=q^q`, `J=binom(n,2)`, `S⊂[q]^n` lochfrei, `d=|S|−B`. Jede Koordinaten-2-Fläche ist getroffen; wiederholte Zeilen kann man entfernen. `m_F=|S∩F|`, `a_F,b_F` Projektionsgrößen, `G_F` Gitter, `t(p)` Zahl belegter Richtungen durch p. In einem 3-Schnitt C mit `k_C=|S∩C|−q>0` gilt `Σ(m_F−1)=k_C` in jeder der drei Ebenenklassen. `X_C=Σ_F(a_F b_F−m_F)`, `Z_C=3qk_C−X_C`, `ρ_C=(Z_C+(3q/n)T_C)/(qk_C)`. `T_C` zählt Außenpunkte mit drei belegten Geraden. Neutrale Schnitte haben `k_C=0` und werden nicht normiert. Die Aussagen K1–K4 unten gelten für echte Mengen; K2–K3 als rein lokale Aussagen auch für M3P-Zeugen.

## 1. Teilfrage 1 — isolierte Seite

### K1. Robuste Exklusivität an der gemeinsamen Geraden (I2/I3)

**Status: Beweis.** Sei F eine Nichtsingleton-Fläche mit freien Richtungen i,j. Ein Punkt `p∈S∩F` heißt *global sauber für F*, wenn für alle `l∉{i,j}` die Flächen `F_il(p)` und `F_jl(p)` Singletons sind. Bezeichne die Zahl solcher Punkte mit `r_F`. Die sauberen Punkte haben paarweise verschiedene i- und j-Werte, auch gegenüber den übrigen Zeugen von F: Zwei Punkte mit gleichem i-Wert würden eine senkrechte Singleton-Fläche mit freien j,l doppelt belegen. Dasselbe für j. Daher ist `R_i(F)=π_i(saubere Punkte von F)` von Größe `r_F`, ebenso `R_j(F)`.

Sei H eine beliebige Nichtsingleton-Fläche mit freien Richtungen i,l, die F in einer i-Geraden L trifft. Dann gilt

`R_i(F) ∩ π_i(H) = ∅`.                                                    (K1a)

Beweis: Für einen sauberen Punkt p von F liege `u=p_i` in `π_i(H)`. Der Punkt x auf L mit i-Wert u hat dann eine belegte l-Gerade. Diese liegt in `F_jl(p)`; diese Fläche ist Singleton p. Die l-Gerade müsste also durch p gehen. Da p und x beide in F liegen, ist dann x=p. Folglich ist H die Singleton-Fläche `F_il(p)`, Widerspruch. Das Argument benutzt keine Isolation von H.

Insbesondere enthält L keinen sauberen Zeugen von F. Für `u∈R_i(F)` hat der Punkt x auf L mit Wert u eine belegte j-Gerade und keine belegte Richtung außerhalb `{i,j}` (derselbe Singleton-Beweis für jedes l'). Er hat Typ 1 oder 2, abhängig davon, ob L selbst belegt ist. I2 im exakten Fall erhält man zurück: Ist F vollständig sauber, ist jede belegte i-Gerade von F durch einen sauberen Zeugen belegt und kann nicht die gemeinsame Gerade sein.

Sind auch `r_H>0`, so sind die beiden sauberen Wertmengen disjunkt, und auf ihrer Vereinigung trägt keiner der Punkte eine der übrigen `q−1` Richtungen. Jede übrige Richtung muss auf L mindestens einmal vorkommen, da die entsprechende Fläche lochfrei ist. Mit `s=q−r_F−r_H` gilt also

`Σ_{x∈L, x_i∉R_i(F)∪R_i(H)} t(x) ≥ q−1`,                                (K1b)

`Σ_{x∈L, x_i∉R_i(F)∪R_i(H)} (t(x)−2)_+ ≥ (2(r_F+r_H)−q−1)_+`.             (K1c)

Insbesondere gilt `r_F+r_H≤(q+1)/2`, wenn die Restpunkte Typ ≤2 haben. Ist L belegt, kann man in K1b sogar `t(x)−1` statt `t(x)` verwenden, da die i-Richtung nicht zu den q−1 benötigten Richtungen gehört. K1a–c sind die robuste Form von I2/I3, ohne dass `m_F−r_F` oder `m_H−r_H` null sein müssen. Aber wie in J2 darf die Typannahme im Rest nicht ohne Beweis eingeführt werden.

### K2. Lokale Klassenkapazität ohne globale Reinheit

**Status: Beweis.** Fixiere einen aktiven 3-Schnitt C, Koordinaten 1,2,3. Eine Zeugeninzidenz `(p,F)` mit `m_F>1` heiße *lokal sauber*, wenn beide anderen Ebenen von C durch p Singletons sind. Die Anzahl sauberer Inzidenzen in der Ebenenklasse i (Ebenen `x_i=const`) sei `R_i`. Schreibe `b_C` für die Zahl aller **nicht** sauberen Zeugeninzidenzen auf Nichtsingletons, über alle drei Klassen. Lokale Sauberkeit braucht nur die beiden Wände dieses Schnitts und ist schwächer als globale Sauberkeit in K1.

- Ein sauberer Punkt in Klasse i ist in keiner anderen Nichtsingleton-Ebene von C. Die sauberen Punkte der drei Klassen sind disjunkt; daher `R_1+R_2+R_3≤q+k_C`.
- Für `j≠i` haben alle sauberen Punkte der Klasse i verschiedene j-Werte, da die j-Ebenen Singletons sind. Sei H eine Nichtsingleton-Ebene der Klasse l, wobei i,j,l verschieden sind. Die j-Projektion von H vermeidet alle diese `R_i` Werte: Jeder von ihnen gehört zu einer Singleton-j-Ebene, deren einziger Punkt außerdem in einer Singleton-l-Ebene liegt. Also `|π_j(H)|≤q−R_i`.
- Die beiden Projektionen von H sind deshalb durch `q−R_i` bzw. `q−R_j` beschränkt, und ohnehin durch `k_C+1`, da `m_H≤k_C+1` in einer einzelnen Klasse. Für jede Fläche gilt `ab−m≤min(a,b)(m−1)`: etwa bei `a≤b≤m` ist `ab−m≤(a−1)m≤a(m−1)`.

Setze für l die jeweils anderen zwei Klassen i,j und `M_l=min(q,k_C+1,q−R_i,q−R_j)`. Durch Addition über die Klassen folgt

`X_C≤k_C Σ_l M_l`,

`ρ_C ≥ 3 − (Σ_l M_l)/q = (1/q) Σ_l max(0,q−k_C−1,R_i,R_j)`.               (K2a)

Speziell bei absteigender Sortierung `R_(1)≥R_(2)≥R_(3)` ergibt sich

`ρ_C ≥ (2R_(1)+R_(2))/q`.                                                  (K2b)

Das ist eine robuste Kostenschranke **je Einheit Schnittüberschuss**. Sie greift schon bei einer einzigen Klasse mit vielen sauberen Zeugen, auch wenn andere Flächen gar nicht sauber sind. Beispiel: `R_(1)≥3q/4` impliziert `ρ_C≥3/2` für jedes q. Allgemeiner gibt `R_(1)≥(1/2+η)q` bereits `ρ_C≥1+2η`. Diese Schranke benötigt weder die extrem große Schwelle von B3 S1 noch eine Schichtannahme. Insbesondere zählt ein sauberer Zeuge nicht einfach als eine zusätzliche belegte Ebene: Er nimmt den anderen Klassen einen möglichen Projektionswert weg.

Für einen global fast isolierten schweren F mit `r_F≥3q/4` gilt die entsprechende Aussage in **allen q Schnitten durch F**, denn jeder seiner global sauberen Zeugen ist dort lokal sauber. Für mehrere F im Schnitt wird die Kostenschranke nur einmal auf k_C angewandt, nicht je Fläche erneut. Eine Gewichtung über diese Schnittinzidenzen braucht deshalb einen echten unteren Anteil am Schnittüberschuss.

### K3. Zweite robuste Schranke — Verhältnis nichtsauberer Inzidenzen zum Überschuss

**Status: Beweis.** Setze `M_C=Σ_{F⊂C,m_F>1}m_F`. Ist `s_C` die Zahl der Nichtsingleton-Ebenen, so `M_C=3k_C+s_C` und `M_C=R_1+R_2+R_3+b_C≤q+k_C+b_C`. Damit

`2k_C+s_C≤q+b_C`, insbesondere `2k_C≤q+b_C`.                              (K3a)

Für `0≤θ<2` und `b_C≤θ k_C` folgt `k_C≤q/(2−θ)`. Außerdem `X_C≤3(k_C+1)k_C` durch `a_F,b_F≤m_F≤k_C+1` und `ab−m≤m(m−1)`. Zusammen:

`ρ_C ≥ 3−3/(2−θ)−3/q`.                                                    (K3b)

Für `θ=1/4` und `q≥21` ist die rechte Seite `9/7−3/q≥8/7>1`. Für `θ=0` erhält man mindestens `3/2−3/q` als lokale Quote. Dies ist ein zweites präzises Isolationskriterium, das nicht nur sehr große einzelne Flächen erfasst. Eine äquivalente hinreichende Voraussetzung ist, dass mindestens `23/24` aller Zeugeninzidenzen auf Nichtsingletons lokal sauber sind: `M_C≤6k_C` impliziert dann `b_C≤k_C/4`.

K2a/K3b sind für beliebige lochfreie 3-Schnitte bewiesen. Man darf sie für neutrale Schnitte ohne Division in der Form `Kosten≥(Untergrenze)·qk_C` verwenden. Die reine Isolation aus J2 I4 bleibt stärker auf globaler Ebene, dort wird auch der Typ außerhalb S kontrolliert. K2/K3 brauchen dagegen keine Reinheit auf allen Flächen.

## 2. Nichtisolierte Seite — warum das verlangte zweite Kostenlemma noch fehlt

### K4. Der lokale Gegentyp zur naiven Kostenverrechnung

**Status: Beweis.** Wählt man die Dichotomie `b_C≤k_C/4` versus `b_C>k_C/4` oder „großer sauberer Projektionsblock versus kein solcher Block“, ist die erste Seite durch K2/K3 bezahlt. Auf der zweiten Seite ist die naheliegende Behauptung `ρ_C≥1+δ` für irgendein festes `δ>0` falsch, und zwar bei beliebig großen q.

Betrachte das in D/B3 verwendete Muster S₂:

`S₂={(0,b,b):1≤b≤q−1} ∪ {(a,0,a+1 mod q):1≤a≤q−1}`.

Es ist für q≥4 lochfrei; `k=q−2`. Die beiden großen Ebenen (x=0 und y=0) sind partielle Permutationen der Größe q−1. Auf der dritten Achse überlappen die Projektionen in q−2 Werten: dort liegen exakte Zweierflächen. Die zwei übrigen Werte kommen je einmal vor. Somit `R=(1,1,0)`, `b_C=4(q−2)=4k`, `X_C=2qk`, `T_C=0` und `ρ_C=1`. Die beiden schweren Flächen haben je nur einen lokal sauberen Zeugen, der Anteil geht gegen null.

Zur Nachzählung: `X=2(q−1)(q−2)+2(q−2)=2q(q−2)`. Eine belegte x- und y-Gerade durch einen Außenpunkt mit x,y≠0 kann nicht zugleich eine belegte z-Gerade haben (es gibt in S₂ keine Zeile mit beiden x,y≠0). Bei x=y=0 ist die z-Gerade unbelegt; bei genau einer Null erzwingen die übrigen Projektionen den vorhandenen Punkt. Also T=0. Der einzige saubere Punkt jeder großen Ebene liegt bei einem der beiden nicht überlappten z-Werte.

Diese Konstellation ist nicht nur ein abstraktes Kennzahlenkonto: Sie kann als einzelner 3-Schnitt in einer echten lochfreien Menge auftreten. Betrachte einen Koordinatenschnitt C₀ in `[q]^{q+2}`, setze in ihm S₂ und nehme alle Punkte außerhalb C₀ auf. Jede 2-Fläche in C₀ ist durch S₂ getroffen; jede nicht in C₀ enthaltene 2-Fläche besitzt einen Punkt außerhalb C₀. Das ergibt ein echtes Array. Es ist sehr groß und widerlegt **keine** globale Untergrenze im Bereich `d=O(q^{q−2})`; es widerlegt nur eine unbedingte lokale Mehrkostenbehauptung für nichtisolierte Schnitte, auch unter echter Punktkopplung.

### K5. Nachbarüberschuss: zulässige Buchung und ihre Grenze

**Status: Beweis.** Jede nichtsaubere Inzidenz `(p,F)` in C hat mindestens eine weitere Nichtsingleton-Ebene H durch p. Eine Zuordnung zu so einer Ebene belastet H je Zeugenpunkt höchstens zweimal (die beiden übrigen Ebenen des Schnitts). Daher kann man die nichtsauberen Inzidenzen durch `2Σ_H m_H≤4Σ_H(m_H−1)=12k_C` abschätzen; sogar die triviale Zählung `b_C≤M_C≤6k_C` ist besser. Entscheidend: Die so belasteten Einheiten `m_H−1` sind bereits vollständig Bestandteil der drei Klassenbudgets k_C. Sie sind keine zusätzlichen Einheiten außerhalb des Kontos. S₂ realisiert gerade die intensive Wiederbenutzung derselben Zweierflächen. Global kommt jede 2-Fläche zudem q-mal vor; allein der Wechsel zum Summieren über alle Schnitte schafft kein neues Budget.

Für eine schwere Fläche mit vielen global nichtsauberen Zeugen ist ferner nicht klar, ob die schlechten Wände verteilt oder auf wenigen zusätzlichen Achsen konzentriert sind: Ein Zeuge mit nur einer nichtsingleton senkrechten Wand ist schon global nichtsauber. Umgekehrt bedeutet hohe lokale Nichtsauberkeit noch nicht, dass die betreffenden Gitter in einem kleinen Träger U liegen. Satz T K3 verlangt eine tatsächliche Trägerhypothese (`|U|` klein); keine solche folgt aus Nichtsauberkeit allein. Der Befund q=5 (Blöcke) und der andere Befund q=4 (keine parallelen schweren Nachbarn) aus der Messung dürfen nicht zu einem allgemeinen Schichtzwang erklärt werden.

**Status: Beweis (Grenze der Folgerung).** B3 S1–S4 beschreiben gerade den fast-minimalen Typ mit zwei großen H- und vielen L-Zweierflächen; B3 G5/D7 geben bereits eine globale, überschussgewichtete Obstruktion. K4 zeigt, dass sie durch die hier versuchte punktweise Nichtisolationsbuchung nicht ersetzt werden. Die robuste isolierte Seite K1–K3 erzwingt keine untere Schranke für ihren eigenen Anteil am gesamten Schnittüberschuss. Die bereits akzeptierte D-Schranke bleibt unberührt.

**Status: Vermutung (fehlendes Lemma, nicht bewiesen).** Es fehlt eine überschussgewichtete Fortpflanzungsaussage bei beschränktem `d/q^{q−2}`, die die nichtisolierten schweren Zeugen außerhalb der schon im lokalen H/L-Budget gezählten Nachbarebenen entweder mit einem festen zusätzlichen Defizit in K4a (etwa durch neu erzwungene Mehrfach-Gitterinzidenzen) belastet oder ihre Gitter in einem hinreichend kleinen Träger konzentriert. Alternativ müsste sie einen quantitativ positiven Anteil der Schnittüberschüsse mit K2/K3 erzwingen. Weder die Schranke K1c für Resttypen allein noch die Zahl nichtsauberer Inzidenzen liefert diese Verteilung. Ein globales billiges Gegenarray ist nicht konstruiert.

## 3. Abbruch vor Teilfrage 2; endliche Vergleichswerte

**Status: Beweis (bereits bekannte bzw. bedingte Schranken, keine neue allgemeine Konstante).** Teilfrage 1 ist nur auf der isolierten Seite entschieden. Gemäß Abbruchregel wird keine Kombination zu einem unbedingten `c,q₀` versucht. Zum vorgeschriebenen endlichen Vergleich wird ausschließlich die bestehende Formel D8 bei kleinen q ausgewertet (hier `b=b₀=(1−q⁻²)/2`) und daneben die **bedingte** I4-Schranke für rein isolierte Konten notiert. A3-Werte wie im Auftrag; nicht als neu abgeleitete Werte ausgegeben. `CAN=B+Δ`.

| q | M6: Δ | M6: CAN | A3: CAN (Δ) | Nur unter I4-Reinheit: Δ (CAN) |
|---:|---:|---:|---:|---:|
| 4 | 23 | 279 | 285 (29) | 33 (289) |
| 5 | 196 | 3321 | 3372 (247) | 334 (3459) |
| 6 | 2192 | 48848 | 49410 (2754) | 4166 (50822) |
| 7 | 29973 | 853516 | nicht im Auftrag angegeben | 61766 (885309) |

Die I4-Spalte darf nicht mit A3 zu einer stärkeren unbedingten Schranke zusammengezogen werden. Die M6-Zahlen stimmen genau mit den vorgegebenen 196/2192/29973 überein; A3 ist hier eine andere, stärkere Auswertung bei kleinen q. D liefert weiterhin `3+10⁻⁷` ab `2,5·10¹⁹` bzw. `3+8·10⁻⁸` ab `6,4·10¹⁷`, und seine endliche Formel verbessert die ursprüngliche M6 ab q=1215. Keine Verbesserung dieser Schwellen behauptet.

## 4. Prüfpflicht — echte Mengen und Rohdaten

**Status: Beweis (ausgeführte exakte endliche Prüfungen, kein Ersatz für die obigen symbolischen Argumente).** Die beiden Originaldateien wurden über GitHub am fixierten ca-tools-Commit gelesen, nicht nur die aggregierte Messung übernommen:

- `submissions/smolen-2026-11-cas-published-data/CA_340_4_6_4.txt`, Blob `c448e1ce8a39a97db55b48f127800be76d17aec2`.
- `submissions/jeserigk-ckrs-coset-2026-11/CA_4250_5_7_5.txt`, Blob `4f4858081773adae81940662b027aeaf4732611d`.

Je Datei wurde geprüft: keine doppelten Zeilen, alle `J B` Flächen getroffen, korrekte Schnittüberschusssumme. Für jeden aktiven Schnitt wurden K2a/K2b, K3a und die beiden konkreten Kostengates (`b_C≤k_C/4`, `max R_i≥3q/4`) mit ganzzahligen Produkten geprüft. Global wurden saubere Zeugen und K1a sowie die Richtungsdeckung auf der Restgeraden (wenn beide Flächen saubere Zeugen besitzen) geprüft. Zufallsmenge: deterministischer LCG mit Seed 20261208 je q, zwei Mengen je q bei Dichte 0,65, ohne Nachbesserung; alle vier sind lochfrei. K2 ist die Menge mit Koordinatensumme 0 mod q. Keine Statistik über allgemeine Arrays abgeleitet.

| Menge | aktive Schnitte | Σk | Σb_C | K3-Gate: Schnitte / Σk | K2-Gate: Schnitte / Σk | schwere globale saubere Zeugen |
|---|---:|---:|---:|---:|---:|---:|
| CA(340;4,6,4) | 1214 | 1680 | 6910 | 0 / 0 | 0 / 0 | 0 |
| CA(4250;5,7,5) | 15875 | 39375 | 173125 | 125 / 125 | 0 / 0 | 0 |
| K2 q=3 | 90 | 540 | 2430 | 0 / 0 | 0 / 0 | 0 |
| K2 q=4 | 1280 | 15360 | 61440 | 0 / 0 | 0 / 0 | 0 |

Die q=5-Gate-Schnitte tragen nur `125/39375=1/315` des Überschusses; bei q=5 ist K3b mit θ=1/4 ohnehin schwächer als 1. Das Gate ist deshalb **kein** Nachweis zusätzlicher Kosten bei q=5. K2 und die Zufallsmengen erfüllen alle Ungleichungen, ohne dass eine Isolation vorausgesetzt wird. In diesen dichten Kontrollen und den zwei Originalarrays gab es keine global sauberen Zeugen auf Nichtsingletons, also ist der globale Paartest dort vakuos. Eine zusätzliche nichtvakuose Kontrolle mit erzwungenen Singleton-Wänden wird unten angegeben.

Messungsabgleich: 100 bzw. 5500 schwere Flächen, 0 vereinzelt in 400 bzw. 27500 Paaren (schwere Fläche, Schnitt), Singleton-Wände 947/2408 bzw. 55250/167500, `ρ̄=63192/40320=2633/1680` bzw. `2308125/1378125=1231/735`. Alles stimmt mit der Lesebasis überein. Neu sind die sauberen Zeugen (beide Wände), die globalen sauberen Zeugen und das konkrete K3-Gate.

### 4.1 Eigener Prüfcode (JavaScript)

**Status: Beweis (ausgeführt).** Der folgende Kern wurde für die Originaldateien und die Zufallskontrollen ausgeführt. Die Datei-Einlesehülle am Ende ist die äquivalente lokale Node.js-Fassung des GitHub-Dateiabrufs im ausgeführten Lauf; der Prüfkern ist unverändert. Alle Assertions sind ganzzahlig; Quotienten mit Dezimalpunkt dienen nur der Anzeige. Die Eingaben sind die zwei oben benannten Rohdateien. Aufruf: `node audit.cjs CA_340_4_6_4.txt CA_4250_5_7_5.txt`.

```javascript
function ck(x,msg){if(!x)throw Error(msg)}
function combos(n,k){let a=[];function go(s,v){if(v.length===k){a.push(v);return}for(let i=s;i<n;i++)go(i+1,[...v,i])}go(0,[]);return a}
function cube(q,n){return Array.from({length:q**n},(_,z)=>Array.from({length:n},(_,i)=>Math.floor(z/q**i)%q))}
function audit(q,P,name,n=q+2){let B=q**(n-2),J=combos(n,2),C=combos(n,3),N=P.length;let enc=p=>p.reduce((s,v,i)=>s+v*q**i,0);ck(new Set(P.map(enc)).size===N,"duplicate");
let fs=J.map(A=>{let M=new Map();for(let p of P){let f=enc(p)-A.reduce((s,i)=>s+p[i]*q**i,0);if(!M.has(f))M.set(f,[]);M.get(f).push(p)}ck(M.size===B,"hole");return M});let fd=new Map(J.map((a,i)=>[a.join(),fs[i]]));function face(p,i,j){let A=[i,j].sort((a,b)=>a-b);return fd.get(A.join()).get(enc(p)-p[i]*q**i-p[j]*q**j)}
let heavy=0,globClean=0,globPositive=0,pairs=0,two=0,localIso=0,localHeavy=0,wall=0,wtotal=0;
for(let a=0;a<J.length;a++){let [i,j]=J[a];for(let F of fs[a].values()){if(F.length<2)continue;let clean=F.filter(p=>Array.from({length:n},(_,k)=>k).every(k=>k===i||k===j||(face(p,i,k).length===1&&face(p,j,k).length===1)));if(F.length>=3){heavy++;globClean+=clean.length;globPositive+=Number(clean.length>0)}if(!clean.length)continue;
for(let [u,v] of [[i,j],[j,i]])for(let k=0;k<n;k++){if(k===u||k===v)continue;for(let b=0;b<q;b++){let p=F[0].slice();p[v]=b;let H=face(p,u,k);if(H.length<2)continue;let R=new Set(clean.map(x=>x[u]));ck(H.every(x=>!R.has(x[u])),"global-disjoint");pairs++;let cleanH=H.filter(x=>Array.from({length:n},(_,l)=>l).every(l=>l===u||l===k||(face(x,u,l).length===1&&face(x,k,l).length===1)));if(cleanH.length){two++;let U=new Set([...R,...cleanH.map(x=>x[u])]);let dirsum=0;for(let l=0;l<n;l++)if(l!==u&&l!==v&&l!==k){let W=face(p,u,l);let pr=new Set(W.map(x=>x[u]));ck([...pr].every(z=>!U.has(z)),"global exclusive");dirsum+=pr.size}ck(dirsum>=n-3,"capacity");}}}}}
let active=0,ksum=0,cleanCuts=0,cleanK=0,maxCuts=0,maxK=0,minRho=Infinity,badSum=0, Xsum=0,Tsum=0,baseSum=0,rhoNum=0;
for(let A of C){let M=new Map();for(let p of P){let f=enc(p)-A.reduce((s,i)=>s+p[i]*q**i,0);if(!M.has(f))M.set(f,[]);M.get(f).push(A.map(i=>p[i]))}
for(let S of M.values()){let k=S.length-q;ck(k>=0,"cut hole");if(!k)continue;active++;ksum+=k;let F=[0,1,2].map(i=>Array.from({length:q},(_,v)=>S.filter(p=>p[i]===v)));ck(F.every(a=>a.every(f=>f.length>0)),"cut plane hole");let R=[0,0,0],bad=0,X=0,Xc=[0,0,0];for(let i=0;i<3;i++){let js=[0,1,2].filter(j=>j!==i);for(let f of F[i]){if(f.length===1)continue;let g=f.filter(p=>js.every(j=>F[j][p[j]].length===1));R[i]+=g.length;bad+=f.length-g.length;let [a,b]=js.map(j=>new Set(f.map(p=>p[j])).size);Xc[i]+=a*b-f.length;if(f.length>=3){localHeavy++;localIso+=Number(g.length===f.length);wtotal+=2*f.length;wall+=f.reduce((s,p)=>s+js.reduce((t,j)=>t+Number(F[j][p[j]].length===1),0),0)}}X+=Xc[i]}
let T=0,sp=new Set(S.map(p=>p.join()));let proj=[[0,1],[0,2],[1,2]].map(js=>new Set(S.map(p=>js.map(j=>p[j]).join())));for(let x=0;x<q;x++)for(let y=0;y<q;y++)for(let z=0;z<q;z++)if(!sp.has([x,y,z].join())&&proj[0].has([x,y].join())&&proj[1].has([x,z].join())&&proj[2].has([y,z].join()))T++;
let cost=(q+2)*(3*q*k-X)+3*q*T,den=(q+2)*q*k;
let rr=R.slice().sort((a,b)=>b-a);ck(R.reduce((a,b)=>a+b,0)<=S.length,"clean disjoint");ck(2*k<=q+bad,"bad budget");for(let i=0;i<3;i++){let cap=Math.min(q,k+1,...[0,1,2].filter(j=>j!==i).map(j=>q-R[j]));ck(Xc[i]<=cap*k,"class cap")}
let rb=Array.from({length:3},(_,i)=>Math.max(0,q-k-1,...[0,1,2].filter(j=>j!==i).map(j=>R[j]))).reduce((a,b)=>a+b,0);ck(cost>=rb*(q+2)*k,"rho bound");ck(cost>= (2*rr[0]+rr[1])*(q+2)*k,"rho R bound");
if(4*bad<=k){cleanCuts++;cleanK+=k;ck(7*q*cost>= (9*q-21)*den,"clean cut rho")};if(4*rr[0]>=3*q){maxCuts++;maxK+=k;ck(2*cost>=3*den,"large clean rho")};
minRho=Math.min(minRho,cost/den);badSum+=bad;Xsum+=X;Tsum+=T;rhoNum+=cost;}}
ck(ksum===C.length*(N-B),"global budget");return {name,q,n,N,d:N-B,heavy,globClean,globPositive,pairs,two,localIso,localHeavy,wall,wtotal,active,ksum,cleanCuts,cleanK,maxCuts,maxK,badSum,Xsum,Tsum,rhoNum,rhoDen:(q+2)*q*ksum,minRho}}
const fsio=require('node:fs');
const paths=process.argv.slice(2); ck(paths.length===2,'two input files required');
const names=['submissions/smolen-2026-11-cas-published-data/CA_340_4_6_4.txt','submissions/jeserigk-ckrs-coset-2026-11/CA_4250_5_7_5.txt'];
for(let i=0;i<paths.length;i++){let P=fsio.readFileSync(paths[i],'utf8').trim().split(/\r?\n/).map(x=>x.trim().split(/\s+/).map(Number));console.log(JSON.stringify(audit(i+4,P,names[i])))}
for(let q of [3,4]){let Q=cube(q,q+2);console.log(JSON.stringify(audit(q,Q.filter(p=>p.reduce((a,b)=>a+b,0)%q===0),'K2')));let state=20261208;function rnd(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state/2**32}for(let j=0;j<2;j++){let P=Q.filter(p=>rnd()<.65);console.log(JSON.stringify(audit(q,P,'random '+j)))}}
```

Tatsächlicher Rohoutput des GitHub-Prüflaufs (je Resultat eine Zeile):

```text
{"name":"submissions/smolen-2026-11-cas-published-data/CA_340_4_6_4.txt","q":4,"n":6,"N":340,"d":84,"heavy":100,"globClean":0,"globPositive":0,"pairs":0,"two":0,"localIso":0,"localHeavy":400,"wall":947,"wtotal":2408,"active":1214,"ksum":1680,"cleanCuts":0,"cleanK":0,"maxCuts":0,"maxK":0,"badSum":6910,"Xsum":10092,"Tsum":232,"rhoNum":63192,"rhoDen":40320,"minRho":1}
{"name":"submissions/jeserigk-ckrs-coset-2026-11/CA_4250_5_7_5.txt","q":5,"n":7,"N":4250,"d":1125,"heavy":5500,"globClean":0,"globPositive":0,"pairs":0,"two":0,"localIso":0,"localHeavy":27500,"wall":55250,"wtotal":167500,"active":15875,"ksum":39375,"cleanCuts":125,"cleanK":125,"maxCuts":0,"maxK":0,"badSum":173125,"Xsum":296250,"Tsum":16500,"rhoNum":2308125,"rhoDen":1378125,"minRho":1.1523809523809523}
{"name":"K2","q":3,"n":5,"N":81,"d":54,"heavy":270,"globClean":0,"globPositive":0,"pairs":0,"two":0,"localIso":0,"localHeavy":810,"wall":0,"wtotal":4860,"active":90,"ksum":540,"cleanCuts":0,"cleanK":0,"maxCuts":0,"maxK":0,"badSum":2430,"Xsum":4860,"Tsum":1620,"rhoNum":14580,"rhoDen":8100,"minRho":1.8}
{"name":"random 0","q":3,"n":5,"N":162,"d":135,"heavy":269,"globClean":0,"globPositive":0,"pairs":0,"two":0,"localIso":0,"localHeavy":807,"wall":6,"wtotal":9714,"active":90,"ksum":1350,"cleanCuts":0,"cleanK":0,"maxCuts":0,"maxK":0,"badSum":4857,"Xsum":1953,"Tsum":584,"rhoNum":56241,"rhoDen":20250,"minRho":2.4296296296296296}
{"name":"random 1","q":3,"n":5,"N":164,"d":137,"heavy":269,"globClean":0,"globPositive":0,"pairs":0,"two":0,"localIso":0,"localHeavy":807,"wall":0,"wtotal":9828,"active":90,"ksum":1370,"cleanCuts":0,"cleanK":0,"maxCuts":0,"maxK":0,"badSum":4920,"Xsum":1872,"Tsum":544,"rhoNum":57186,"rhoDen":20550,"minRho":2.5636363636363635}
{"name":"K2","q":4,"n":6,"N":1024,"d":768,"heavy":3840,"globClean":0,"globPositive":0,"pairs":0,"two":0,"localIso":0,"localHeavy":15360,"wall":0,"wtotal":122880,"active":1280,"ksum":15360,"cleanCuts":0,"cleanK":0,"maxCuts":0,"maxK":0,"badSum":61440,"Xsum":184320,"Tsum":61440,"rhoNum":737280,"rhoDen":368640,"minRho":2}
{"name":"random 0","q":4,"n":6,"N":2675,"d":2419,"heavy":3840,"globClean":0,"globPositive":0,"pairs":0,"two":0,"localIso":0,"localHeavy":15360,"wall":0,"wtotal":321000,"active":1280,"ksum":48380,"cleanCuts":0,"cleanK":0,"maxCuts":0,"maxK":0,"badSum":160500,"Xsum":78752,"Tsum":25231,"rhoNum":3313620,"rhoDen":1161120,"minRho":2.6826923076923075}
{"name":"random 1","q":4,"n":6,"N":2708,"d":2452,"heavy":3840,"globClean":0,"globPositive":0,"pairs":0,"two":0,"localIso":0,"localHeavy":15360,"wall":0,"wtotal":324960,"active":1280,"ksum":49040,"cleanCuts":0,"cleanK":0,"maxCuts":0,"maxK":0,"badSum":162480,"Xsum":77888,"Tsum":25126,"rhoNum":3365064,"rhoDen":1176960,"minRho":2.6354166666666665}
```

### 4.2 Zusatzprüfungen: S₂, nichtvakuose Exklusivität, endliche Vergleichsformel

**Status: Beweis (ausgeführter Python-Code).** Für die nichtvakuose Kontrolle erzwinge in einer 2-Fläche die Punkte `(a,a,0,…,0)` für a=1,…,q−1, alle zugehörigen Singleton-Wände und nehme sonst alle zulässigen Punkte. Bei q=3,4 ergibt das echte lochfreie Mengen (vollständige Prüfung aller Flächen); die gewählte Nachbarfläche mit freien Achsen 0,2 besitzt mehrere Punkte, alle bei Wert 0 in Achse 0, disjunkt zur sauberen Projektion der isolierten Fläche. Der Code prüft K1a an diesem Paar, nicht eine allgemeine vollständige Enumeration aller Paare dieser Zusatzmengen. Die Exklusivität ist damit nicht nur in den vakuosen dichten Tests geprüft. Diese Mengen sind bewusst sehr groß und keine Gegenkonten bei kleinem d.

```python
from itertools import product,combinations
from collections import defaultdict
from fractions import Fraction as Q
from math import comb,ceil
for q in (4,5,6,7,9,21):
 S={(0,b,b) for b in range(1,q)}|{(a,0,(a+1)%q) for a in range(1,q)}
 F=[[{p for p in S if p[i]==v} for v in range(q)] for i in range(3)]
 R=[0]*3;b=X=0
 for i in range(3):
  js=[j for j in range(3) if j!=i]
  for f in F[i]:
   assert f
   if len(f)==1:continue
   g=sum(all(len(F[j][p[j]])==1 for j in js) for p in f)
   R[i]+=g;b+=len(f)-g
   X+=len({p[js[0]] for p in f})*len({p[js[1]] for p in f})-len(f)
 pro=[{tuple(p[i] for i in A) for p in S} for A in combinations(range(3),2)]
 T=sum(p not in S and all(tuple(p[i] for i in A) in D for A,D in zip(combinations(range(3),2),pro)) for p in product(range(q),repeat=3))
 k=len(S)-q;rho=Q(3*q*k-X,q*k)+Q(3*T,(q+2)*k)
 assert rho==1 and b==4*k and sorted(R)==[0,1,1]
 print('S2',q,'k',k,'R',R,'bad',b,'X',X,'T',T,'rho',rho)
for q in (3,4):
 n=q+2; P=list(product(range(q),repeat=n)); C=[(a,a)+ (0,)*(n-2) for a in range(1,q)]
 A2=list(combinations(range(n),2)); W=[(i,k) for i in (0,1) for k in range(2,n)]
 def key(p,A):return A,tuple(p[j] for j in range(n) if j not in A)
 walls={key(p,A):p for p in C for A in W}
 S=[p for p in P if (any(p[2:]) or p in C) and all(walls.get(key(p,A),p)==p for A in W)]
 F=defaultdict(list)
 for p in S:
  for A in A2:F[key(p,A)].append(p)
 assert len(F)==len(A2)*q**q
 f=F[(0,1),(0,)*(n-2)];h=F[(0,2),(0,)*(n-2)]
 assert f==C and all(len(F[key(p,A)])==1 for p in C for A in W)
 assert {p[0] for p in f}.isdisjoint({p[0] for p in h}) and len(h)>1
 print('dense isolated control',q,'N',len(S),'faces',len(F),'F',f,'H',h)
for q in range(4,8):
 J=comb(q+2,2);B=q**q;b=Q(q*q-1,2*q*q);g=(1-Q(2*q,(q+1)**2))*b/3+Q(2,q+1)
 d=ceil(Q((q-1)*B,1)/(q*J*(1-g)+q+1));iso=ceil(Q(4*(q-1)*B,(q+1)*(J+4)))
 print('finite',q,'M6 d,N',d,B+d,'I4 conditional d,N',iso,B+iso)

```

Tatsächlicher Rohoutput:

```text
S2 4 k 2 R [1, 1, 0] bad 8 X 16 T 0 rho 1
S2 5 k 3 R [1, 1, 0] bad 12 X 30 T 0 rho 1
S2 6 k 4 R [1, 1, 0] bad 16 X 48 T 0 rho 1
S2 7 k 5 R [1, 1, 0] bad 20 X 70 T 0 rho 1
S2 9 k 7 R [1, 1, 0] bad 28 X 126 T 0 rho 1
S2 21 k 19 R [1, 1, 0] bad 76 X 798 T 0 rho 1
dense isolated control 3 N 188 faces 270 F [(1, 1, 0, 0, 0), (2, 2, 0, 0, 0)] H [(0, 0, 1, 0, 0), (0, 0, 2, 0, 0)]
dense isolated control 4 N 3903 faces 3840 F [(1, 1, 0, 0, 0, 0), (2, 2, 0, 0, 0, 0), (3, 3, 0, 0, 0, 0)] H [(0, 0, 1, 0, 0, 0), (0, 0, 2, 0, 0, 0), (0, 0, 3, 0, 0, 0)]
finite 4 M6 d,N 23 279 I4 conditional d,N 33 289
finite 5 M6 d,N 196 3321 I4 conditional d,N 334 3459
finite 6 M6 d,N 2192 48848 I4 conditional d,N 4166 50822
finite 7 M6 d,N 29973 853516 I4 conditional d,N 61766 885309
```

## 5. Übergabe

**Status: Beweis zur Gegenlese.** K1 verallgemeinert die exakte Exklusivität auf beliebige Anteile sauberer Zeugen. K2 und K3 liefern zwei unabhängige explizite lokale Mehrkostenschranken; insbesondere ist die isolierte Seite nicht mehr auf reine Konten oder die exakte Dreibein-Größe beschränkt. K4 ist ein lokaler Gegenzeuge zur direkten Mehrkostenbehauptung für nichtisolierte Schnitte; K5 lokalisiert die Doppelzählungsgefahr. Die endlichen Prüfungen sind erfolgreich, insbesondere stimmen die Originalarrays mit der Messung überein. Der globale Resttyp-Teil von K1 wurde in den Haupttests nur vakuos geprüft; die Zusatzkontrolle ist nichtvakuos für K1a. Kein Beweis der globalen Kostenverteilung, kein neuer Wert `c,q₀`, keine Änderung an D oder am Repo. Teilfrage 2 gemäß Abbruchregel nicht begonnen.

**Lücke: Es fehlt ein überschussgewichteter geometrischer Satz, der die nichtisolierten H/L-Nachbarschaften jenseits ihrer bereits bezahlten lokalen Überschusseinheiten mit einem festen zusätzlichen Defizit oder einem kleinen Gitterträger belastet, oder einen hinreichenden Anteil des Schnittüberschusses in den durch K2/K3 verteuerten isolierten Fall zwingt.**
