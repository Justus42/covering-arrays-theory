Außerhalb der Stufen, ungeprüft, kein Status.

# MDS-Nachtangriff: Parabelbüschel, Satz W, Nukleus und simultane Tangenten

25. Dezember 2026 · ChatGPT (Dot) · Lesestand [a66329bcaa168eb151196cdbe7f1bec4fbd9279a](https://github.com/Justus42/covering-arrays-theory/commit/a66329bcaa168eb151196cdbe7f1bec4fbd9279a), Merge #736, Nachträge 243–244. Dieser Stand war auch bei der Abschlusskontrolle unverändert.

## Kurzübersicht

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Nukleusformel A=L(N_m)** aus Opus' Vermutung in §4; exakte Anzahl der symmetrischen Vertreter gleich Nukleusgröße minus eins | hergeleitet, fünf Modelle nachgerechnet | kommutativer Präsemikörper; keine Annahme von Satz W für andere Vertreter |
| Nichtdesarguessche Translationsebene: höchstens p^(n/ℓ)−1 symmetrische Vertreter, ℓ kleinster Primteiler von n≥2 | hergeleitet | normiertes Büschel am Translationspunkt; bei ungeradem n höchstens q^(1/3)−1; bei primem n höchstens p−1 |
| q−1 Netze ausschließlich mit solchen Vertretern erzwingen Desargues | hergeleitet aus übernommenem geometrischem Übergang | ergänzbare Fastebene am Translationspunkt; **kein allgemeiner Stärke-5-Satz** |
| **Satz W für alle planaren homogenen Quadraten in Dimension n≤p** | hergeleitet | q=p^n, p ungerade |
| W auch bei K-quadratischer Struktur mit relativer Dimension ≤p und nur F_p-linearem Zusatz | hergeleitet | K=F_(p^e), beliebiges e; additive Verdrehungen werden ausgeschlossen |
| **W für alle planaren Albert-Monome x^(p^k+1)**, jede Dimension, jede ungerade Charakteristik, ihre EA-Klassen | hergeleitet + endlicher symbolischer Prüfer | bei p=3 dimensionsunabhängiges Übertragszertifikat, nicht bloß Tests bis n=40 |
| Im normierten W-Rest: Rang eins unmöglich; bei n=p+1 Rang M≥n/2; Gradpreis für nichttriviale Mittelpunktsräume | hergeleitet | allgemeines planares homogenes Q |
| **Gemeinsame lineare Einzelpunktabbildung** in ganzen additiven Familien; residualer skalarer Büschelrang ≤(n−1)/2 | hergeleitet | homogen quadratisches Q, ungerades n, additive Familie; keine Spreizung vorausgesetzt |
| Affine Familie kompatibler Zusätze erzwingt ganze lineare Hülle | hergeleitet | quadratisches Q, additive Spreizmenge bzw. Teilraum, p ungerade |
| Nichtquadratische ternäre planare Funktionen haben ≥3^(n−2) nichtparallele Differenzrichtungsfamilien; globale Konstanz in einer Hyperebene genügt für Quadratik | hergeleitet | F_3^n |
| Rang-eins-Zusatz auch für **nichtquadratische** gerade planare Funktionen ausgeschlossen | hergeleitet, lokaler Prüfer | p=3 ganz, p=5,7 unter schwacher Regularität aller Skalarkomponenten; n≥2 |
| Volle Bildverteilung folgt aus Parität und schwacher Regularität; beiderseitige Walsh-Dualität der Spreizung | hergeleitet | schwach reguläre Skalarkomponenten, für Dualität volle additive Spreizung |
| CM-Dualität führt in den Dreispur-Familien auf Grad vier; exakter Trägerfilter | hergeleitet + nachgerechnet | n=3t+1,3t+2, k=2t+1; Trägerrechnung nur 1≤t≤5; keine allgemeine CM-Entscheidung |
| W für beliebiges DO-Q, (S), (R), (E), (PN), allgemeine Nichtexistenz bei Stärke 5 | nicht entschieden | insbesondere nichtadditive Spreizungen und nichtquadratische Parabeln bleiben |

**Urteil:** Der wichtigste unmittelbar an CA anschließende Fortschritt ist die genaue Nukleusformel aus Baustein 08 (Opus' ausdrücklich formulierte Vermutung); sie gibt in nichtdesarguesschen Halbköperebenen einen erheblich kleineren symmetrischen Teil als bislang q−1. Der stärkste allgemeine algebraische Fortschritt ist Satz W in den genannten drei großen Bereichen. Beides zusammen macht den verbleibenden nicht-symmetrischen Teil präziser angreifbar. Der Morgenbericht enthält jedoch **keine** unbedingte Fortsetzung von Satz K auf Stärke 5.

### Warum die Ergebnisse zusammengehören

Ziel des Repo-Strangs ist (SS), über (R) (Regulärität der Schichten) und (PN) (höchstens q−1 disjunkte Parabelnetze je Fahne), bzw. die geometrischen Bedingungen (E), (C), (TT). Am Translationspunkt reduziert Opus das Problem auf normierte Graphovale, für die jeder der q additiven Richtungsterme eine höchstens zweifache Faser hat. Für eine homogene quadratische planare Funktion Q ist der Schlüssel Satz W:

    C(Q):={M additiv: Q+M hat überall höchstens zwei Urbilder}
        = { B_Q(·,c): c∈V }.

Wenn W für einen Vertreter gilt, gehört der Vertreter in den symmetrischen Teil des Büschels. Sobald ein solcher Typ existiert, ist dieser Teil nach Baustein 08 exakt über den mittleren Nukleus beschrieben. Die Zahl der Ausnahmen, die eine nichtdesarguessche Ebene mit voller Familie q−1 Netzen benötigen würde, beträgt mindestens q−p^(n/ℓ). Für beliebige andere Parabeln ist das keine Ausschlusszählung. Die neu gewonnene Linearität des Tangententransports liefert aber nun einen simultanen, statt einzelner, Fehlerraum für quadratische Vertreter.

### Empfehlung für Claude: Gegenlesen in dieser Reihenfolge

1. **08 §§1–2 (Nukleus):** kurzer struktureller Beweis, vom Hauptsatz W unabhängig. Prüfen, dass die Normierung zur Eins in Opus' Koordinaten genau die gewünschte Spreizung erhält, sowie den geometrischen Übergang von Fable zu q−1 Netzen. Der Schluss für ausschließlich symmetrische Parabeln ist von einer allgemeineren Klassifikationsbehauptung strikt zu trennen.
2. **01 §§2–4 und 03 (W):** Paritätsinversion, Grenzfall dimension n=p und Spurisolation. Dann **05–06**: eigenständige Nachprüfung des unendlichen ternären Übertragszertifikats; hier ist der Grenzfall nicht einfach eine extrapolierte Rechnung.
3. **08 §§3–5:** lineare Einzelpunkte, gleichzeitiger isotroper Rest; nächster Angriff vorzugsweise auf die residuale bilineare Form N statt weiterer kleiner Tabellen.
4. **04, 07:** als eigenständige Strukturfilter und negative Kontrollen; insbesondere der p=11-Kosetzeuge und die dichten CM-Zusätze benennen genaue methodische Grenzen.

### Arbeits- und Prüfprotokoll

Eigene Herleitungen und kleine exakte Rechnungen in der initialen Nachtphase und den stündlichen Folgephasen (01:00 bis 06:00 MEZ), Abschluss und Bündelung 07:00 MEZ. Das war Folgearbeit in mehreren Phasen, keine Behauptung durchgehender CPU-Auslastung. Repo nur gelesen; keine Änderungen, keine Kontakte oder Veröffentlichung, keine Lean-Ausführung. Die hergeleiteten Aussagen sind noch nicht von einem anderen Modell gegengelesen. Literaturstellen werden als gelesen bzw. nur als Suchbefund ausgewiesen. Eine Prioritätsprüfung für diese neuen Lemmata wurde nicht durchgeführt.

Beigefügter ZIP-Prüfer: POSIX `sh run.sh`, nur Python-Standardbibliothek, mit gesetztem PYTHONSAFEPATH=1 vollständig nachgelaufen, Code 0, Gesamtzeit **74,179 Sekunden** beim letzten Volltest. Jedes Skript wird gegen seine beigelegte Referenzausgabe verglichen; vollständiges Laufprotokoll im ZIP. Unter anderem 42 476 additive Abbildungen für die W-Paritätskontrolle, 3 997 symbolische Übertragstemplates mit 47 projizierten Formen, 24 179 Koeffiziententräger im CM-Filter, 14 742 direkte CM-Skalarhistogramme, fünf Nukleusmodelle mit unabhängigen Gleichungssystemen. Keine dieser Modellzählungen wird als vollständige Klassifikation beliebiger planarer Funktionen missverstanden.

Die folgenden acht Bausteine enthalten die vollständigen Herleitungen in der Reihenfolge ihres Entstehens. Verweise auf die ursprünglichen Dateinamen meinen die gleichnamigen Bausteine hier im gebündelten Bericht. **Insbesondere ist die alte Dimensionsgrenze aus 05 §3 durch 06 ersetzt**; die anschließende PN-Begrenzung aus 05 wird durch 08 präzisiert.


---

**Baustein 1 – Ursprung: 01-W.md**

## MDS-Nacht: Schritt 1 — Faserparität, Matrixbüschel, Satz W
Lesestand main nach #736 (Commit a66329bcaa168eb151196cdbe7f1bec4fbd9279a; die zu Grunde liegenden Berichte sind Nachträge 241 und 244). 25.12.2026.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Paritätskriterium für Satz W, äquivalentes singuläres symmetrisches Büschel | hergeleitet | p ungerade, beliebiges n |
| Satz W | hergeleitet, Gegenlese ausstehend | n ≤ p, q=p^n, alle homogenen quadratischen planaren Q |
| Nach Verschiebung des Einzelpunkts kann M nicht Rang 1 haben | hergeleitet | beliebiges p,n |
| (S) für beliebige planare Funktionen, (PN) ohne Zusatzannahmen | offen | keine Schlussfolgerung daraus |

### 1. Eingänge und Bezeichnungen

Übernommen: [Opus, Büschelschranke, §4](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_BUESCHEL_OPUS.md), [DO-Parabeln, §§1–4](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_DO_PARABELN_OPUS.md). Satz W behauptet für W=F_p^n, p ungerade, homogen quadratisches planares Q und lineares M: Q+M hat höchstens zwei Urbilder je Wert genau dann, wenn M=B_Q(·,c) für ein c. B_Q(x,y)=Q(x+y)-Q(x)-Q(y). Planar bedeutet: x↦Q(x+d)-Q(x) ist bijektiv für jedes d≠0. Gleichwertig ist B_Q(·,d) bijektiv für d≠0. Satz A in der ersten Quelle (noch nicht fremdgeprüft) nutzt Satz W zur Büschelschranke für den quadratischen Teil. Die allgemeinere Vermutung (S) in der zweiten Quelle sagt, jede planare 2-zu-1-Funktion sei punktsymmetrisch.

### 2. Paritätskriterium

Hergeleitet. Sei f=Q+M. Jede planare Abbildung F:W→W besitzt (q−1)/2 ungeordnete Paare gleicher Werte: für jede der q−1 Nichtnulldifferenzen genau ein geordnetes Paar. Wenn |F⁻¹(y)|≤2, gibt es also genau einen Einzelpunkt s; die übrigen Punkte sind gepaart. Verschieben wir x↦x+s und subtrahieren f(s), entsteht erneut Q+M' mit M'=M+B_Q(·,s), einziger Nullstelle 0 und einzelnem Faserwert 0. Es genügt M'=0 zu zeigen. Im Folgenden ist diese Normierung vorgenommen; f(0)=0 und f(x)≠0 für x≠0.

Für jedes b∈W*≅F_p^n, b≠0, schreibe bQ(x)=xᵀA_b x und bM(x)=2v_bᵀx. A_b symmetrisch, linear in b, v_b ebenfalls. A_b ist invertierbar: aus A_b d=0 für d≠0 folgte bB_Q(x,d)=0 für alle x, im Widerspruch zur Bijektivität von B_Q(·,d) und b≠0. Quadratische Ergänzung mit c_b=−A_b⁻¹v_b liefert
b f(x)=(x−c_b)ᵀA_b(x−c_b)−v_bᵀA_b⁻¹v_b.
Skalarfasern des rechten quadratischen Teils haben gerade Kardinalität außer beim Wert 0, weil z↦−z alle Punkte außer 0 disjunkt paart. Die Skalarfasern der linken Seite haben ebenfalls gerade Kardinalität außer bei 0 (Summe der Vektorfasern). Folglich
v_bᵀA_b⁻¹v_b=0.                                                        (P)
Allgemein, ohne Normierung, ist die rechte Seite −b f(s).

Konverse: Sei f planar und gelte (P) für alle b≠0. Dann hat jede Skalarprojektion nur beim Wert 0 ungerade Fasergröße. Bezeichne par(y)=|f⁻¹(y)| mod 2. Für y∈W summiere die Paritätsgleichungen b·z=b·y über alle projektiven Richtungen b. Ein z=y erscheint N=(p^n−1)/(p−1)-mal, ein z≠y erscheint N'=(p^{n−1}−1)/(p−1)-mal. Modulo 2 gilt N−N'=p^{n−1}=1; die Gesamtparität ist 1. Daher par(y)=1_{y=0}. Aus der Planarität folgt die obige exakte Paarzahl (q−1)/2. Für jede Fasergröße m gilt binom(m,2) ≥ floor(m/2); Gleichheit genau m≤2. Aus der Parität folgt Summe floor(m/2)=(q−1)/2. Also durch Gleichheit aller Summanden f höchstens 2-zu-1, Einzelwert 0. Damit ist (P) exakt.

### 3. Rangbüschel und n<p

Hergeleitet. H_b=[[A_b,v_b],[v_bᵀ,0]] ist nach (P) für b≠0 von Rang n, Kernlinie ⟨(c_b,1)⟩. Die gemeinsame isotrope Menge aller H_b ist genau die letzte Koordinatenachse: (x,t)ᵀH_b(x,t)=b(Q(x)+t M(x)), bei t≠0 durch Normierung und Homogenität nur x=0, bei t=0 durch Planarität von Q nur x=0. Insbesondere f(c_b)=0 ⇒ c_b=0.

Gow, [Dimension bounds for constant rank subspaces of symmetric bilinear forms over a finite field, arXiv:1502.05547v2, Theorem 1](https://arxiv.org/pdf/1502.05547), gelesen: Bei einem Rang-r-Büschel über einem Körper mit mindestens r+1 Elementen ist der Radikalraum eines Glieds isotrop für jedes andere Glied. Hier r=n. Kurzer eigener Beweis: det(H_a+T H_b) verschwindet für alle T∈F_p und hat Grad höchstens n (da det H_b=0). In einer Basis mit letztem Vektor (c_b,1) ist der Leitkoeffizient des Grades n ein von null verschiedener Faktor mal (c_b,1)ᵀH_a(c_b,1). Für n<p ist das Polynom identisch null. Daraus b' f(c_b)=0 für jedes b'=a, also c_b=0 und v_b=0. Folglich M=0. Rückrichtung Q+B_Q(·,c)=Q(x+c)−Q(c) ist durch Planarität und Punktsymmetrie höchstens 2-zu-1 (Paare ±x, eindeutige Lösung für jede Differenz).

### 4. Grenzfall n=p (neu)

Hergeleitet. D(X)=det H_X ist homogen vom Grad n+1=p+1 und verschwindet auf ganz F_p^n. Die einzige mögliche Form ist
D(X)=Σ_{i<j} a_ij (X_i^p X_j−X_i X_j^p).
Denn die eindeutige Reduktion jedes Monoms modulo X_i^p−X_i ist ein Polynom mit jedem Einzelgrad <p und verschwindet genau dann auf F_p^n, wenn es null ist (Induktion über Variablen). Monome ohne Exponenten ≥p bleiben unverändert; X_i^{p+1} reduzieren zu X_i² und X_i^p X_j, X_j^p X_i zum selben X_i X_j. Die Koeffizienten müssen daher wie behauptet sein. Die Gradienten an rationalen Punkten sind C b mit C alternierend (Vorzeichenkonvention irrelevant, C_{ji}=a_ij, C_{ij}=−a_ij).

Für b≠0 gilt außerdem adj(H_b)=det(A_b) (c_b,1)(c_b,1)ᵀ: H_b hat Rang n, der letzte Kofaktor ist det A_b. Ableitung der Determinante in Richtung a gibt
aᵀ Cb=det(A_b)·a f(c_b), also Cb=det(A_b) f(c_b).                     (G)
Somit ist Cb=0 genau dann, wenn c_b=0, genau dann, wenn v_b=0. Es folgt ker C=ker Mᵀ (einschließlich b=0). Setze r=rk C=rk M. Ist r=0, fertig. Da n=p ungerade, alternierend C und r>0, ist r gerade und n−r≥1.

Für alle nichtnull c_b gilt F(c_b):=f(c_b) ∈im C=(ker C)^⊥=im M. Also Q(c_b)=F(c_b)−M(c_b)∈im M. Die Zahl der x mit Q(x)∈im M ist exakt p^r: Jede nichtnull lineare Kombination der n−r Gleichungen aQ(x)=0 (a∈ker C) ist eine nichtausgeartete quadratische Form auf ungerade-dimensionalem Raum, hat p^{n−1} Nullstellen. Doppelzählung der Paare (x,a) mit aQ(x)=0 gibt p^r; alternativ orthogonale additive Charaktere, bei ungeradem n sind die Nichtnullcharaktersummen skalarweise entgegengesetzt. Selbständiger Zählnachweis der Nullstellenzahl: Diagonalisiere die Form. Die Charaktersumme für skaliertes b ist die Summe bei b=1 mal Legendre(b)^n, durch die Anzahl der Urbilder der Quadrate; Summe über b≠0 ist 0 bei n ungerade. (Körper F_p, üblicher additive Charakter über C.) Daraus höchstens p^r−1 verschiedene nichtnull c_b.

Umgekehrt: Für jeden festen c≠0 bilden b mit H_b(c,1)=0 einen linearen Unterraum L_c; auf L_c ist C injektiv (da ker C=ker Mᵀ die Zentren 0 liefert). Nach (G) liegt C(L_c) in der Linie ⟨f(c)⟩. Also dim L_c≤1. Jedes projektive b außerhalb ker C liefert somit ein verschiedenes nichtnull Zentrum. Es gibt
(p^n−p^{n−r})/(p−1)=p^{n−r}(p^r−1)/(p−1)>p^r−1
solche b. Widerspruch. Satz W gilt daher auch für n=p.
Achtung: Dies ist ein Satz über alle planaren DO-Funktionen, nicht die Klassifikation aller planaren Funktionen; (S), die Existenz nichtquadratischer Parabeln und (PN) allgemein bleiben offen.

### 5. Rang-eins-Hindernis ohne n-Schranke

Hergeleitet. Gilt (P) nach Normierung und rk M=1, dann liegen alle nichtnull c_b in ker M: Aus A_b c_b=−v_b folgt bQ(c_b)=0 durch (P), ebenso bM(c_b)=2v_bᵀc_b=0, und für b außerhalb ker Mᵀ ist b auf der eindimensionalen im M injektiv. Für c≠0 ist die Menge b mit Zentrum c ein linearer Raum von Dimension ≤rk M=1: H_b(c,1)=0 impliziert b(B_Q(·,c)+M)=0 und b↦ restriction auf im M ist injektiv auf diesem Raum (B_Q(·,c) invertierbar). Daher liefern alle p^{n−1} projektiven b außerhalb ker Mᵀ unterschiedliche nichtnull c in ker M, der nur p^{n−1}−1 Nichtnullpunkte hat. Widerspruch.

### Offene Wege für die folgende Phase
- n>p: projektives Nullstellenideal liefert D=Σ P_ij(X)(X_i^p X_j−X_i X_j^p) mit deg P_ij=n−p. Gradient an rationalen Punkten C(b)b mit alternierender polynomialer Matrix. Für n=p+1 beginnt C(b) linear; die lineare Faserzählung aus §4 greift nicht mehr automatisch. Gesucht: weitere Restriktion durch invertierbare A_b, oder Spezialfälle niedrigen Rangs von M.
- Alternativer Weg: primaler Starter. Für d≠0 Zentrum c(d)=−B_Q(·,d)⁻¹ M(d), invariant unter Skalierung von d. Fibers E_c=ker(B_Q(·,c)+M) partitionieren W\{0}. Punktmengen c+E_c\{c} müssen W\{0} disjunkt partitionieren; dies folgt aus 2-zu-1 und ist äquivalent. E_0=ker M. Bei c≠0 injiziert M auf E_c. Diese zusätzliche affine Partition könnte r=2 oder p=3 lösen.
- Unabhängig: stärkste erreichbare geometrische Folge im Rahmen (E)+(PN) sauber formulieren; nicht aus Satz W allein Stärke 5 behaupten.

### 6. Exakter unabhängiger Kontrolltest

Nachgerechnet: check_W.py erzeugt Vektorraummodelle von F_(p^n), prüft Planarität der gewählten Q und die Linearität von B, enumeriert sämtliche additiven M für sechs Modelle, prüft die Vektorfasern einerseits, skalare quadratische Ergänzung andererseits (Tabelle aller linearen Terme auf jeder projektiven Richtung). Keine Instanz wird über die erwartete Formel ausgefiltert. Alle drei Kriterien (direkt, Parität, M im B_Q-Spann) stimmen. Ausgabe in check_W.reference.txt, 42 476 geprüfte M (Summe im Skript nachrechnen). Das ist eine Kontrolle der Reduktion, nicht der Beweis für alle DO-Funktionen. Keine Lean-Ausführung.

Ergänzung (hergeleitet): Die Herleitungen §§2–5 gelten über einer beliebigen ungeraden endlichen Grundkörpergröße s, wenn Q über diesem Körper quadratisch und M über ihm linear ist (statt bloß F_p-linear), mit n≤s. In §4 werden X_i^s−X_i und der quadratische Charakter des Grundkörpers verwendet. Für allgemeine additive M über F_(p^n) darf eine größere Grundkörperstruktur nicht ohne Linearitätsnachweis genutzt werden.


---

**Baustein 2 – Ursprung: 02-Rangpreis.md**

## MDS-Nacht: Schritt 2 — Gradpreis des beweglichen Kerns

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Jeder nichttriviale normierte Mittelpunkt c hat einen Richtungsraum der Dimension höchstens n−p+1 | hergeleitet | n≥p, p ungerade |
| Bei n=p+1 muss ein Gegenbeispiel zu W normierten Rang M ≥ n/2 haben | hergeleitet | alle p ungerade, n=p+1 |

Notation aus 01-W.md, §§2–4. In diesem Abschnitt stets Q+M am Einzelpunkt 0 normiert; Voraussetzung 2-zu-1 (also (P)). K=ker Mᵀ, U=im M, r=dim U.

#### Gradpreis für die Mittelpunktsräume

Hergeleitet. D(X)=det H_X ist homogen von Grad n+1. Da D auf ganz F_p^n verschwindet, hat jedes Monom mit nichtverschwindendem Koeffizient mindestens einen Exponenten ≥p: Anderenfalls bliebe es bei Reduktion mod X_i^p−X_i vom Grad n+1, während reduzierte Monome mit einem zu großen Exponenten Totalgrad ≤n−p+2 haben. Die reduzierte Funktion ist null. Bei formaler Ableitung eines Monoms verschwindet dieses, wenn der abgeleitete Exponent durch p teilbar ist; sonst bleibt mindestens ein Exponent ≥p (auch wenn die Ableitung an der einzigen zu großen Stelle geschieht). Nach Reduktion des Gradienten ist sein Totalgrad ≤n−p+1. Insbesondere gibt es einen polynomialen Vertreter G(b) für ∇D(b) von Grad ≤n−p+1, und G(0)=0. Alle seinen nichtverschwindenden Monome haben Grad ≡n mod (p−1), denn nur Vielfache von p−1 wurden reduziert.

Für c≠0 sei L_c={b:H_b(c,1)=0}; das ist ein linearer Raum und nach (G) aus 01-W.md liegt G(b) auf der Linie ⟨f(c)⟩ für b∈L_c, ungleich null für b≠0. Wähle eine Linearform a mit a f(c)=1. Dann hat a G|L_c nur die Nullstelle 0 und Grad ≤n−p+1. Die elementare Chevalley-Warning-Folgerung (Summe 1−P^(p−1) über F_p^d, alle Monome in mindestens einer Variablen mit Grad <p−1) verbietet dies, wenn dim L_c>n−p+1. Also dim L_c≤min(r,n−p+1) (r-Schranke wie 01-W.md). Für n=p ergibt das nochmals dim L_c≤1. Für n=p+1 folgt dim L_c≤2.

#### n=p+1: der halbe Rangpreis

Hergeleitet. Wähle Koordinaten b=(k,λ) mit k∈K und λ∈F_p^r komplementär. Da v_b linear nur von λ abhängt, ist jedes Monom von D mindestens quadratisch in λ. D hat Grad p+2. Wie oben müssen alle Monome einen Exponenten ≥p tragen. Ist der große Exponent an einer k-Stelle, so ist er exakt p (p+1 würde nur eine λ-Stufe erlauben, p+2 keine); die beiden übrigen Faktoren sind λ-Faktoren. Die Ableitung nach irgendeinem k_i ist dann identisch null. Ist der große Exponent an einer λ-Stelle, so hat ein Term mit k_i genau ein oder zwei übrige Faktoren. Für einen Beitrag zum Gradienten in einer k-Stelle nach Reduktion gibt es drei Typen:
- λ_j^(p+1) k_i → Ableitung λ_j^(p+1) → λ_j².
- λ_j^p λ_h k_i → Ableitung λ_j^p λ_h → λ_j λ_h.
- λ_j^p k_i k_h → Ableitung λ_j^p k_h → λ_j k_h.
Der dritte Typ ist jedoch im D-Verbleib unmöglich: Reduktion liefert das Monom λ_j k_i k_h, das nur mit λ_j^p k_i k_h oder einer Potenz p an einer k-Stelle zusammenfallen könnte. Letztere hätte aktive Gesamtstufe eins und ist ausgeschlossen. Auch wenn i=h gilt: ein Monom mit k_i^(p+1) λ_j hat nur eine λ-Stufe. Der Koeffizient des dritten Typs ist daher null. Fälle p=3 mit Potenz p+2 an einer Stelle haben keinen k-Gradienten, und die betrachteten Grad-3-Monome mit λ und k gemischt reduzieren nicht weiter. Somit hängen die K-Komponenten des Gradienten nur von λ ab, und sind quadratisch in λ.

Formal: G_K(b) = w(λ), als Funktion in K*. Dabei entspricht K* kanonisch W/U; die Projektion des Gradienten nach W/U ist durch die K-Komponenten gegeben.

Für ein festes λ≠0, variiere k über K. Die p^(n−r) resultierenden Mittelpunkte c_b sind nichtnull und paarweise verschieden. Wären zwei gleich, so läge ihre Differenz b−b' in L_c∩K; dieser Schnitt ist null, da A_a für jedes a≠0 invertierbar und v_a=0 auf K ist. Nach (G) gilt Q(c_b) mod U = f(c_b) mod U ∈ ⟨w(λ)⟩. Alle c_b liegen folglich in Q⁻¹(V_λ) für einen linearen Raum V_λ der Dimension d≤r+1.

Für jedes lineare V⊆W der Dimension d gilt
|Q⁻¹(V)| ≤ p^d + (1−p^(d−n)) p^(n/2) < p^d + p^(n/2) (d<n).
Begründung: Charakterorthogonalität über V^⊥ ergibt p^(d−n) Summe aller Σ_x ζ^(bQ(x)); der Nullcharakter liefert p^d, jeder Nichtnullcharakter hat Betrag p^(n/2), da bQ nichtentartet (Quadratsummen oder Planarität). n=p+1 ist gerade. Ist r≤n/2−1, so ist d≤n/2, und
p^(n−r) ≥ p^(n/2+1) > 2p^(n/2) ≥ p^d+p^(n/2).
Widerspruch. Somit hat jedes Gegenbeispiel im Grenzzweig n=p+1 Rang r≥n/2. Dies ist ein Rangfilter, kein Ausschluss des Gesamtfalls. Für n=4,p=3 bleiben r=2,3,4; für n=6,p=5 bleiben r=3,4,5,6.

#### Ergänzung: volle Verteilung

Hergeleitet. In 01-W.md §2 liefert (P) mehr als die Faserparität: Für jedes b hat b(Q+M) dieselbe Verteilung wie bQ. Charakterinversion (oder Summen über alle Hyperebenen und Differenz p^(n−1) ihrer Inzidenzzahlen) liefert gleiche Vektor-Faserverteilung. Auch Q+tM für jedes t∈F_p hat dieselbe Verteilung, da (P) bei tM unverändert gilt. Daher Q(x)+F_p M(x)⊆Q(W) für alle x. Die volle affine Linie muss für M(x)≠0 außerhalb 0 liegen. Dies zeigt, dass eine starke Linie-im-Bild-Bedingung gilt; sie allein ist noch kein Widerspruch.

#### Hängestelle

Im n=p+1-Zweig hoher Rang ist die Menge der Punkte mit Q(c)∈U+⟨w(λ)⟩ zu groß. Ein neues Argument muss die Abhängigkeit verschiedener λ benutzen oder die Normalform des symmetrischen Büschels über kleine Körper weiter einschränken.


---

**Baustein 3 – Ursprung: 03-Unterkoerper.md**

## MDS-Nacht: Schritt 3 — Frobenius-Komponenten über einem Zwischenkörper

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz W bei quadratischer Zwischenkörperstruktur, auch für beliebige additive Störung | hergeleitet | K=F_(p^e), p ungerade, dim_K W ≤ p |
| Störung muss nach Normierung K-linear sein | hergeleitet | dieselben Eingänge, e≥2 |

Das erweitert 01-W.md §6: Dort war die K-Linearität von M vorausgesetzt. Hier wird sie aus der Faserbedingung gewonnen, sofern Q über K homogen quadratisch ist und die K-Dimension klein genug ist. Insbesondere darf die absolute F_p-Dimension e·dim_K W größer als p sein. Nicht jede planare DO-Funktion hat einen solchen Zwischenkörper.

### 1. Trace-Komponenten

Hergeleitet. Sei K=F_s, s=p^e, D=dim_K W≤p, Q:K^D→K^D homogen quadratisch und planar. M ist lediglich F_p-linear. Normiere Q+M wie in 01-W.md am Einzelpunkt 0. Die Normierungsaddition B_Q(·,c) ist K-linear. Schreibe bQ(x)=x^T A_b x für b∈K^D, A_b über K, linear in b und invertierbar für b≠0. Mit der Spur tr:K→F_p erhält jede F_p-Linearform auf K^D die Form tr(b·x). Jede additive Abbildung M besitzt eindeutig eine Darstellung

    M(x)=2 Σ_{i=0}^{e−1} M_i x^{[p^i]}

mit Matrizen M_i über K. Existenz/Eindeutigkeit folgt koordinatenweise: Ein Linearisierungspolynom Σ a_i X^{p^i} ist additiv und hat Grad <s; die Koeffizientenabbildung ist injektiv und Quelle/Ziel haben gleich viele Elemente. Potenzen in K komponentenweise.

Für festes b und λ∈K* ist die lineare Form tr(λ b·M(x)) gleich tr(2 v(λ,b)^T x), wobei

    v(λ,b)=Σ_{j=0}^{e−1} λ^{p^j} v_j(b),
    v_j(b)=N_j b^{[p^j]}

für feste D×D-Matrizen N_j. Denn tr(k x^{p^i})=tr(k^{p^{e−i}}x), und j=−i mod e. N_0=M_0^T; N_{e−i}=(M_i^T)^{[p^{e−i}]} bei i>0. Die nichtentartete Spurpaarung folgt z.B. daraus, dass tr(X) ein nichtnull Polynom vom Grad <s ist und Multiplikation mit Nichtnullskalaren bijektiv ist.

Die quadratische Ergänzung geschieht schon über K: Die kritische Konstante der F_p-Form tr(λ b·(Q+M)(x)) ist −tr(λ^(−1) v(λ,b)^T A_b^(−1) v(λ,b)). Die ungerade Einzelparität muss wie in 01-W.md §2 beim Wert 0 liegen. Also für jedes b≠0 und λ≠0

    0 = tr( Σ_{i,j} λ^(p^i+p^j−1) v_i(b)^T A_b^(−1) v_j(b) ).     (T)

Keine K-Linearität von M ist benutzt.

### 2. Isolierung der verdrehten Komponenten

Hergeleitet. Die Potenzexponenten in (T) sind modulo s−1 zu betrachten; die Spur summiert ihre p-zyklischen Verschiebungen. Für e≥2, 1≤i≤j<e ist E_ij=p^i+p^j−1. In der e-stelligen Basis-p-Darstellung hat E_ij genau einen zusammenhängenden Block von i Ziffern p−1 (beginnend an Stelle 0), genau eine Ziffer 1 an Stelle j und sonst 0. Weil p≥3, ist die Ziffer p−1 von 1 verschieden. Diese e-stellige zyklische Ziffernfolge hat vollen Orbit e (genau eine 1); die Orbits für verschiedene geordnete Paare i≤j mit i≥1 sind verschieden (der Anfang des eindeutigen Blocks bestimmt die Rotation, seine Länge i und die Position der 1 bestimmen j). Auch die Exponenten E_0j=p^j haben keinen p−1-Block und gehören nicht zu diesen Orbits. Das betrifft insbesondere die Diagonalen E_jj für j≥1. Sämtliche betrachteten Exponenten sind positiv und kleiner als s−1.

Ersetze in (T) alle Potenzen durch ihre Repräsentanten in {0,…,s−2}; dieses Polynom über K verschwindet auf s−1 Punkten und hat Grad ≤s−2. Jeder Koeffizient ist null. Am Exponenten E_jj wird durch die eindeutige Orbitzugehörigkeit allein der unverdrillte Diagonalterm getroffen. Daraus

    v_j(b)^T A_b^(−1) v_j(b)=0   für jedes b≠0 und jedes j≥1.       (D_j)

(Analog verschwinden die Kreuzterme i,j≥1; nicht benötigt.) Die Tests in check_trace.py kontrollieren die Exponenten und das vollständige Spursystem unabhängig für kleine K.

### 3. Gradtrennung — kein verdrehter Anteil

Hergeleitet. Setze m_j=p^j≥p. Multipliziere (D_j) mit det A_b und definiere

    P_j(b)=(N_j b^{[m_j]})^T adj(A_b) (N_j b^{[m_j]}).

P_j ist homogen vom Grad D−1+2m_j, verschwindet für jedes b∈K^D (bei b=0 auch), und

    D−1+2m_j ≤ p−1+2p^(e−1) < p^e=s

für p≥3, e≥2 (im engsten Grenzfall p=3,e=2: 8<9). Daher ist P_j das Nullpolynom, nicht nur die Nullfunktion, per Induktion über die Variablen und Grad <s in jeder Variablen.

Schreibe a_l für die Spalten von N_j. In der Expansion

    P_j(b)=Σ_l b_l^(2m_j) a_l^T adj(A_b)a_l
      +2 Σ_{l<h} b_l^m_j b_h^m_j a_l^T adj(A_b)a_h

haben die Koeffizientenpolynome Grad D−1<m_j. Die Monomblöcke sind disjunkt: Ganzzahlige Division jedes Exponenten durch m_j ergibt eindeutig den Trägerindex 2e_l bzw. e_l+e_h; der Rest ist das Monom des Koeffizientenpolynoms. Also a_l^T adj(A_b)a_l ist für jedes l identisch null, mithin a_l^T A_b^(−1)a_l=0 für alle b≠0.

Für festes v≠0 ist b↦A_b v eine K-lineare Bijektion K^D→K^D: Falls b≠0, ist A_b invertierbar, also A_b v≠0. Somit läuft für festes a_l≠0 der Vektor A_b^(−1)a_l bei b≠0 über alle Nichtnullvektoren. Nicht alle können orthogonal zu a_l sein. Widerspruch, folglich a_l=0 für alle l und N_j=0. Daher verschwinden alle M_i mit i>0. Dies ist der gesuchte K-Linearitätsschluss.

### 4. Abschluss und Grenze

Hergeleitet. Jetzt ist M K-linear, Q+M weiter 2-zu-1. 01-W.md §§3–4, über K formuliert, liefert M=0 nach Normierung, da D≤p≤s (für e≥2 sogar D<s). Für e=1 direkt 01-W.md. Damit gilt W für jede planare homogene K-quadratische Abbildung Q mit K-Dimension höchstens p und **jeder** additiven Störung M. Der Beweis setzt nicht voraus, dass der aus M entstehende H-Raum ursprünglich über K definiert war.

Verbleibend: Q mit keinem geeigneten Zwischenkörper (z.B. absoluter Nukleus F_p und D>p) sowie K-Dimension >p. In letzterem Zweig können die Frobenius-Monomblöcke insbesondere für j=1 überschneiden; der Schluss aus (D_j) auf einzelne Spalten ist dann nicht automatisch zulässig. Keine Aussage über beliebige nichtquadratische planare Funktionen oder (PN) insgesamt.

**Einzelfilter außerhalb D≤p (hergeleitet):** Die Spur-Isolation §2 gilt ohne Dimensionsschranke. Eine Komponente j≥1 fällt bereits einzeln, wenn D−1<p^j und D−1+2p^j<s. Das folgt wörtlich aus §3 für dieses j; andere Komponenten müssen dazu nicht verschwinden. So bleiben für größere relative Dimension gegebenenfalls nur die niedrigsten Frobenius-Komponenten. Bei e=2, p=3, D≥4 reicht dieser einzelne Test nicht mehr.

**Kontrolle (nachgerechnet):** 28 Paare (p,e) mit p∈{3,5,7,11}, 2≤e≤8: vollständige Exponentenorbit-Arithmetik; zusätzlich über F9 alle 729 Spurkoeffizientensysteme tr(aλ+bλ³+cλ⁵). Genau neun Nullsysteme, alle mit c=0 und a+b³=0. Das ist nur eine Kontrolle der Trennung, nicht ein Instanzersatz für den obigen Beweis. Keine Lean-Ausführung. Literatur-Suchläufe (nur Treffertexte) zu parabolischen Ovals und konstant-rangigen Räumen fanden keinen direkten Satz, der diesen Schluss enthält. Keine Prioritätsaussage.


---

**Baustein 4 – Ursprung: 04-Parallelklassen.md**

## MDS-Nacht: Schritt 4 — ternäre Differenzgeraden und Abstand zur quadratischen Klasse

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Planare Funktionen mit ausschließlich parallelen Differenzgeraden sind quadratisch (bis auf affine Terme) | hergeleitet | F_3^n, beliebiges n |
| Eine nichtquadratische planare Funktion hat mindestens 3^(n−2) nichtparallele Differenzrichtungs-Familien | hergeleitet | n≥2 |
| Eine Hyperebene aus konstanten zweiten Differenzen erzwingt globale quadratische Struktur | hergeleitet | F_3^n, n≥2 |
| Coulter–Matthews-Kontrolle x^14 | nachgerechnet | q=81,243: sämtliche Richtungsfamilien nichtparallel |

Diese Aussagen betreffen den allgemeineren Satz (S) aus [DO-Parabeln, §4](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_DO_PARABELN_OPUS.md). Sie benötigen zunächst nicht einmal die 2-zu-1-Annahme. Sie liefern eine neue Erkennung quadratischer Struktur, nicht die Symmetrie beliebiger nichtquadratischer Funktionen. Bei den quadratischen Fällen ist anschließend Satz W (01–03) anwendbar, soweit dessen Dimensionsbedingungen erfüllt sind.

### 1. Parallelität und konstanten zweite Differenzen

Hergeleitet. W=F_3^n, f:W→W planar, also Δ_d f(x)=f(x+d)−f(x) bijektiv für d≠0. Schreibe

    S_d(x)=f(x−d)+f(x)+f(x+d).

S_d ist die zentrierte zweite Differenz (−2=1 in F3). Auf jeder 3-Punkte-Geraden x+F3 d summieren sich die drei Δ_d f-Werte zu null. Sie sind verschieden (Planarität), also bilden sie eine affine Gerade im Zielraum. Ihre Richtung ist ⟨S_d(x)⟩: z.B. Δ_d f(x+d)−Δ_d f(x)=S_d(x). Insbesondere S_d(x)≠0. Für festes projektives d partitionieren diese q/3 Bildgeraden den Zielraum. Nenne d parallel, wenn alle Bildgeraden parallel sind, äquivalent S_d(x)∈L_d\{0} für eine feste 1D-Richtung L_d. Nenne d konstant, wenn S_d selbst konstant ist. Konstanz impliziert Parallelität.

Sind d,e parallel und L_d≠L_e, so liegt S_e S_d (Komposition der beiden linearen Summenoperatoren auf Funktionen) gleichzeitig in L_d und L_e, ist also null. Das bedeutet: Die drei S_d-Werte auf jeder e-Geraden summieren sich zu null. Diese drei Werte sind Nichtnullvektoren in L_d, also ± ein fixer Vektor. In F3 können drei solche Werte nur bei Gleichheit Summe null haben. S_d ist invariant unter Translation um e. Folglich ist S_d invariant unter dem von allen parallelen e mit L_e≠L_d erzeugten Vektorraum V_d.

Für beliebige Abbildung g in einen F3-Vektorraum ist folgende Ebenenregel exakt. In einer affinen 3×3-Ebene ist die Summe der vier Geradensummen durch x gleich der Summe über die ganze Ebene: x wird viermal gezählt, die anderen Punkte einmal, und 4=1. Wenn für drei der vier projektiven Richtungen die zweite Differenz überall null ist, so ist die Ebenensumme null und daher die vierte zweite Differenz null. Dieselbe Regel gilt für Konstanz statt Null: Aus drei konstanten Geradensummen folgt Ebenensumme 3·Konstante=0; die vierte Geradensumme ist negative Summe der anderen drei Konstanten. Also hat die Menge B der nichtnullen Richtungen (bzw. nichtkonstanten Richtungen) keinen projektiven Einzeltreffer auf einer Geraden. Ist B nichtleer, folgt durch die Geraden durch a∈B

    |B| ≥ 1+(3^(n−1)−1)/2 = (3^(n−1)+1)/2.                        (B)

Denn es gibt (3^(n−1)−1)/2 projektive Geraden durch a, und die anderen Punkte dieser Geraden sind disjunkt.

### 2. Quantitative Nichtparallelitätslücke

Hergeleitet. Es gebe N<3^(n−2) nichtparallele Richtungen. Angenommen ein paralleles d sei nicht konstant. Dann ist V_d aus §1 ein echter Unterraum. Setze g=f mod L_d. Für jede parallele Richtung e außerhalb V_d gilt L_e=L_d, somit S_e g=0. Der nichtnull-Richtungsraum B von g hat außerhalb V_d folglich nur nichtparallele Richtungen (≤N).

B ist nichtleer: Andernfalls ist g auf allen affinen Geraden affin. Daraus folgt globale Affinität (Mittelpunktgleichung g((x+y)/2)=(g(x)+g(y))/2, nach Normierung g(0)=0 additiv). Dann ist Δ_d f modulo L_d konstant, im Widerspruch zur Bijektivität des Differenzenoperators für n≥2 (Bildgröße ≤3<3^n).

Falls B∩V_d leer (gemeint projektiv), widerspricht die allgemeine Untergrenze (B) der Schranke |B|≤N. Andernfalls wähle a∈B∩V_d. Durch a gibt es mindestens 3^(n−2) projektive Geraden, die nicht in V_d liegen: Schon für eine Hyperebene V'⊇V_d sind es ((3^(n−1)−1)−(3^(n−2)−1))/2=3^(n−2). Jede solche Gerade braucht einen weiteren B-Punkt außerhalb V_d, und diese Punkte sind paarweise verschieden. Also N≥3^(n−2), Widerspruch. Somit sind alle parallelen Richtungen konstant. Die nichtkonstanten Richtungen sind jetzt höchstens N; erneut (B) erzwingt, dass es keine gibt.

Alle zweiten Differenzen konstant ⇒ f=Q+M+c mit Q homogen quadratisch. Elementarer Beweis über die eindeutige reduzierte Polynomdarstellung (Einzelgrade ≤2) jeder Koordinate der Funktion: S_{e_i} konstant bedeutet, dass der Koeffizient von x_i² unabhängig von allen anderen Variablen ist (in der Charakteristik 3 ist S_{e_i} x_i²=2). Subtrahiere diese reinen Quadrate; übrig bleibt ein multiaffines Polynom. Für e_i+e_j ist seine zweite Differenz das Doppelte des Koeffizienten von x_i x_j als Polynom in den restlichen Variablen. Dieser ist konstant, also hat kein Monom mit wenigstens drei verschiedenen Faktoren einen nichtnullen Koeffizienten. Planarität von f impliziert Planarität von Q, weil affine Teile nur Konstanten in den ersten Differenzen ergänzen. Damit ist die Lücke hergeleitet. Bei n=2 ist jede Geradenpartition des Zielraums zwangsläufig parallel, da zwei nichtparallele Geraden sich schneiden. Bei n=1 ist jede Funktion quadratisch als reduziertes Polynom.

### 3. Hyperebenen-Satz (stärkerer lokaler Strukturtest)

Hergeleitet. Sei V eine Hyperebene im Definitionsraum und gelte S_d konstant für jedes d∈V\{0}. Wähle Koordinaten x=(v,t) mit t∈F3, v∈V. Für jeden t liefert dasselbe Polynomargument wie §2 eine quadratische Funktion in v; der homogene quadratische Teil ist wegen der **global** konstanten zweiten Differenzen für alle t derselbe (bestimme die reinen Quadrate über Basisrichtungen und die Mischterme über deren Summen). Die t-Abhängigkeit des linearen v-Anteils ist eine Funktion von einer F3-Variablen, hat also Grad ≤2, und der reine t-Anteil ebenfalls. Nach Abzug eines affinen Terms bleibt

    f(v,t)=Q(v,t)+t² A(v),

mit Q homogen quadratisch und A:V→W linear. Wir zeigen A=0.

(a) Für Verschiebung d=(a,1), a∈V, und festes t ist die Differenz Δ_d f(v,t) eine affine Abbildung in v mit linearem Teil

    B_Q((v,0),(a,1))+(2t+1) A(v).

Die drei Bilder für t=0,1,2 sind nach Planarität disjunkte affine Hyperebenen (jede Größe 3^(n−1)). In einem Vektorraum schneiden sich affine Hyperebenen mit verschiedenen Richtungsräumen, deshalb haben alle drei denselben Richtungsraum U_a. Beim mittleren t=1 ist 2t+1=0, somit U_a=B_Q(V×{0},(a,1)). Subtraktion der linearen Teile bei t≠1 zeigt im A⊆U_a für jedes a.

(b) Q ist planar. Für d=(a,1) unterscheiden sich die Differenzen von f und Q nur um (2t+1)A(v)+(t+1)² A(a), einen Vektor in U_a. Daher sind ihre drei Bildkosets modulo U_a dieselben; der lineare v-Teil der Q-Differenz ist bijektiv auf U_a. Also ist Δ_d Q bijektiv. Richtungen d=(a,2) folgen durch Negation. Für d=(a,0) mit a≠0 ist der lineare v-Teil B_Q(V×{0},(a,0)) injektiv (da f planar). Seine Bildhyperebene U ist unabhängig von t. Die drei Bildkosets von Δ_d f bilden im eindimensionalen W/U ein Permutationspolynom in t von Grad ≤2, dessen quadratischer Term t² A(a) mod U ist. Über F3 kann ein Polynom mit nichtnullen quadratischen Koeffizienten keine Permutation sein (quadratische Ergänzung paart ±). Somit A(a)∈U; die Kosets für Q sind dieselben. Auch hier ist Δ_d Q bijektiv.

(c) Für Q planar ist A_b (die symmetrische Koeffizientenmatrix der Skalarquadratik bQ) für alle b≠0 invertierbar (01-W.md §2). Jeder U_a hat einen eindimensionalen dualen Annullator ⟨b_a⟩, denn U_a ist eine Hyperebene. Diese 3^(n−1) Projektivpunkte b_a sind verschieden: Wenn b annihiliert U_a und U_{a'}, dann liegen A_b(a,1) und A_b(a',1) beide auf der eindimensionalen Annullatorlinie von V. Invertierbarkeit von A_b und letzte Koordinate 1 liefern a=a'. Eine Hyperebene im Dualraum enthält nur (3^(n−1)−1)/2 Projektivpunkte, also spannen alle b_a den Dualraum auf. Somit ⋂_a U_a=0. Aus (a) folgt A=0, f quadratisch bis auf affine Terme. Dies ist nur ein Hyperebenen-Test auf bereits **konstante**, nicht bloß parallele Richtungen.

### 4. Exakte Kontrollen und Grenzen

Nachgerechnet: check_parallel.py prüft über konkret dargestellten F9, F27, F81, F243 die Planarität, alle S_d und die Parallelität der Bildgeraden für x², x^4 bzw. x^14. Ausgabe: 4/4 und 13/13 parallele konstante Familien (quadratisch); bei x^14 in q=81,243 sind alle 40 bzw. 121 Richtungsfamilien nichtparallel. Damit ist eine pauschale Parallelitätsbehauptung für planare Funktionen falsch. Diese Potenzen sind sämtlich gerade, also trotz der Nichtparallelität punktsymmetrisch und 2-zu-1; (S) wurde nicht widerlegt. Zusätzlich: alle 8191 nichtleeren Punktmengen in PG(2,3), die keinen Geraden-Einzeltreffer haben, minimale Größe 6 (78 Mengen). Die elementare allgemeine Schranke (B) gibt dort 5, ist also nicht immer scharf. Prüfcode und Referenz im Gesamt-run.sh.

Offen: Bei allgemeinen nichtquadratischen planaren Funktionen, insbesondere den Coulter–Matthews-artigen stark nichtparallelen Familien, ist (S) nicht über diesen Test entschieden. Eine Übertragung von §3 auf eine Hyperebene bloß paralleler Richtungen müsste zunächst zeigen, dass der quadratische v-Teil unabhängig vom Koset t gewählt werden kann; genau dies ist hier vorausgesetzt bzw. aus Konstanz hergeleitet. Auch (PN) oder (E) folgt daraus nicht allgemein.

**Negativkontrolle zum letzten Satz (hergeleitet/nachgerechnet):** Auf F3² sind Q(x,y)=(x²+xy,y²−xy) und Q′(x,y)=(x²+xy,−y²+xy) verschiedene planare Quadrate, deren punktweise Nichtnullwerte auf denselben Projektivlinien liegen. An (1,0) stimmen die Vorzeichen überein, an (0,1) nicht. Planarität beider direkt für alle Differenzen geprüft. Dies zeigt an einem lokalen Modell, warum die Richtung der zweiten Differenz auf zwei Kosets nicht schon den gemeinsamen homogenen quadratischen Teil erzwingt; es ist kein globales planares Gegenbeispiel zum Hyperebenen-Satz oder zu (S).


---

**Baustein 5 – Ursprung: 05-Monomiale-W.md**

## MDS-Nacht: Schritt 5 — W für planare Monome in beliebiger Erweiterungsdimension

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz W für Albert-Monome Q=x^(p^k+1) | hergeleitet | p≥5, jede Dimension n, n/gcd(n,k) ungerade |
| Analog in Charakteristik 3 bis zur berechneten Dimension | hergeleitet + nachgerechnet | siehe check_monomial.py und Referenzausgabe, n≤40 |

Dies ist der erste Nachtangriff, der die Beschränkung n≤p ohne Annahme eines großen Zwischenkörpers bei einer ganzen Klasse entfernt. Insbesondere die Albert-Monome in Primdimension n>p mit gcd(n,k)=1 sind erfasst. Durch additive Eingangs- und Ausgangsbijektionen folgt dies auch für ihre EA-Klassen (C-Kriterium in [Opus, §4](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_BUESCHEL_OPUS.md), oder direkt durch Konjugieren der Polarform). Keine Aussage über alle DO-Klassen.

### 1. Rohe Spurgleichung und feste inverse Polarform

Hergeleitet. K=F_(p^n), n≥2, 0<k<n, g=gcd(n,k), h=n/g ungerade. Q(x)=x^(1+p^k), planare Quadratik: B_Q(d,x)=d x^(p^k)+d^(p^k)x; für d≠0 hat diese lineare Abbildung nur die Nullstelle 0, weil z^(p^k)=−z für h ungerade z=0 ergibt (Iterieren h-mal). Für alle 

    f(x)=Q(x)+M(x),    M(x)=Σ_i m_i x^(p^i)

mit höchstens 2-zu-1 gilt Satz W, wenn wir zeigen, dass nach geeigneter Verschiebung M=0. Vorab verschiebe x↦x−m_k und subtrahiere f(−m_k); der neue additive Term ist M(x)−B_Q(x,m_k), also m_k=0. Anders als 01-W wird NICHT zusätzlich auf den Einzelpunkt null normiert. Sei y0 der eindeutige Einzelwert; Existenz aus der Planarität wie in 01-W §2.

Für λ∈K* ist f_λ(x)=λ^(−1−p^k) f(λx) 2-zu-1 mit Einzelwert λ^(−1−p^k)y0 (bekannt auch ohne Kenntnis des Einzelpunkts). Sei tr=Tr_(K/Fp). In der Skalarprojektion tr(f_λ(x)) lässt sich der additive Teil als tr(v_λ x) schreiben mit

    v_λ=Σ_i a_i λ^e_i,    a_i=m_i^(p^(−i)),   e_i=1−p^(−i)−p^(k−i)  mod p^n−1.

Dabei sind Frobenius-Indizes stets modulo n, z.B. p^(−i) als p^(n−i) im Exponentenring. Das folgt aus tr(c x^(p^i))=tr(c^(p^(−i))x). Die skalare Polarisierung von tr Q wird durch L(c)=c^(p^k)+c^(p^(−k)) repräsentiert: tr B_Q(c,x)=tr(L(c)x). Aus L(c)^(p^k)=c^(p^(2k))+c folgt, da h ungerade,

    L^(-1)(v)= (1/2) Σ_{j=0}^{h−1} (−1)^j v^(p^(k(2j+1))).       (I)

Denn F:x↦x^(p^k) hat Ordnung h und (1+F²) Σ_{j=0}^{h−1}(−F²)^j=2. Die Indizes s=k(2j+1) mod n durchlaufen alle Vielfachen von g genau einmal; bezeichne den Koeffizienten ε_s=±1/2. Es gilt ε_s=ε_{−s} (j↦h−1−j).

Mit c=L^(-1)(v_λ) liefert quadratische Ergänzung tr(Q(x)+M_λ(x))=tr(Q(x+c)−Q(c)). Die linke Seite hat nach Faserparität allein beim Wert tr(λ^(−1−p^k)y0) eine ungerade Faser; die rechte allein bei −tr Q(c). Da tr(v_λ c)=2 tr Q(c), folgt **für jedes λ≠0**

    tr( Σ_{i,l,s} ε_s a_i a_l^(p^s) λ^(e_i+p^s e_l) )
      = −2 tr(y0 λ^(−1−p^k)).                                    (M)

Diese rohe Gleichung gilt auch dann, wenn nach der Translation der Einzelwert nicht 0 ist.

### 2. Isolierung für p≥5 ohne Dimensionsschranke

Hergeleitet. Schreibweise für Exponenten: ein zyklischer Vektor mit n vorzeichenbehafteten p-Ziffern, interpretiert modulo p^n−1. Der Vektor für e_i hat +1 bei 0, −1 bei −i und k−i (Indices modulo n, gleiche Positionen addieren). Jeder Exponent e_i+p^s e_l sowie jeder Frobenius-Shift davon hat Ziffern zwischen −2 und 2 und Ziffernsumme −2: die beiden negativen Stellen jedes e_i sind verschieden (k≠0). Der rechte Exponent −1−p^k hat ebenfalls Ziffernsumme −2 und Ziffern in diesem Intervall.

**Eindeutigkeit:** Zwei solche Vektoren, die modulo p^n−1 denselben Exponenten darstellen, sind gleich. Ihre Differenz hat Ziffern in [−4,4]⊆[−(p−1),p−1], Summe 0. Ihr ganzzahliger Wert liegt in [−(p^n−1),p^n−1]; die Randwerte würden alle Ziffern ±(p−1) erfordern, ausgeschlossen durch Summe 0. Also ist der Wert 0. Von der untersten Stelle aus modulo p folgt induktiv, dass jede Ziffer 0 ist (Beträge <p). Damit ist kein Übertrag zwischen unterschiedlichen Ziffernvektoren bei p≥5 möglich.

Fixiere i≠0,k. Der Exponent 2e_i hat +2 an 0, −2 an zwei verschiedenen anderen Stellen. Ein Term e_a+p^s e_b kann nach einer Frobenius-Rotation nur dann +2 an 0 haben, wenn s=0 und die Rotation 0 ist: jeder Summand hat höchstens eine positive 1. Um an beiden negativen Stellen −2 zu erreichen, müssen die negativen Zweiermengen beider e-Summanden identisch mit {−i,k−i} sein. Dies erzwingt a=b=i, denn die einzige alternative Vertauschung der beiden Stellen erforderte 2k=0 modulo n, unmöglich bei h ungerade>1. RHS von (M) besitzt keine positive Ziffer und kann nicht kollidieren. Somit ist der Koeffizient von λ^(2e_i) in (M) ausschließlich ε_0 a_i². Formale Auswertung ist zulässig: Potenzen in {0,…,p^n−2} reduzieren, die Spur ausmultiplizieren, Polynom vom Grad höchstens p^n−2 verschwindet auf p^n−1 Punkten ⇒ Nullpolynom. Also a_i=0.

Da a_k=0 durch Translation, bleibt allein a_0. e_0=−p^k, seine Diagonale hat eine einzige −2-Ziffer; alle Exponenten e_0+p^s e_0 mit s≠0 haben zwei −1-Ziffern, ebenso RHS. Der Orbit der Diagonale hat Länge n und ihr Koeffizient ist ε_0 a_0². Also auch a_0=0. Vor der Translation war M(x)=B_Q(x,m_k); dies ist W. Rückrichtung 01-W. Der Fall k=0 ist x², schon in 03-Unterkoerper.md (D=1,K=F_(p^n)) enthalten.

### 3. Charakteristik 3: endlicher Exponentenprüfer

Hergeleitet/nachgerechnet. Die Eindeutigkeit der Ziffernvektoren fällt in F3 durch Überträge aus. Stattdessen arbeitet check_monomial.py **nur** mit exakten ganzzahligen Exponenten modulo 3^n−1 und ihren Frobenius-Orbits. Für feste (n,k), h ungerade, beginnt die Menge S potentiell nichtnuller Koeffizienten bei allen i außer k. RHS liegt in einem festen Orbit. Für i∈S darf a_i gestrichen werden, wenn der Orbit von 2e_i Länge n hat, nicht der RHS-Orbit ist und unter den mit S verträglichen Termen (a,b,s) ausschließlich (i,i,0) darin liegt. Dieser Schluss folgt exakt aus dem isolierten Koeffizienten wie oben, ggf. nach mehreren Runden. Die volle Orbitslänge verhindert ein unbemerktes Vielfaches der Charakteristik bei der Spur.

Zusatzregel für eine einzelne verbliebene Komponente i: Liegt ein Orbit voller Länge n außerhalb RHS, der innerhalb S genau die zwei Terme (i,i,s),(i,i,−s), s≠0 enthält, so ist sein Koeffizient nach Rotation das Doppelte eines Nichtnullterms, sofern a_i≠0. Denn ε_s=ε_{−s} und die beiden Beiträge sind durch den Frobenius p^s ineinander überführbar: Exponent und Koeffizient zugleich. Da 2 in F3 nichtnull ist, fällt auch a_i. Kein Test setzt a_i pauschal auf eine spezielle Körperzahl oder verwendet eine Zufallsentscheidung.

Die Referenzausgabe nennt die berechnete Dimensionsgrenze, Zahl der Paare, Iterationen und kleinen Reste. Die n=3-Reste sind durch 01-W (n=p) abgedeckt. Das ist ein endlicher Ausschluss der Monomfamilie bis zur Grenze, keine unendliche Klassifikation aller planaren Funktionen. Die Einschränkung h ungerade ist genau der planare Monomfall: falls h gerade, hat z^(p^k−1)=−1 eine Lösung (zyklische multiplikative Gruppe, Quotient (p^n−1)/(p^g−1) gerade), also ist die Quadratik nicht planar. 

### 4. Anschluss an PN, Begrenzung

Hergeleitet. Für jede Parabel am Translationspunkt, deren quadratischer Teil in einer hier erfassten Monom-EA-Klasse liegt, gilt der Schluss von Opus Satz A(a): Nach Nullstellen-Normierung ist f homogen quadratisch, die Spreizmenge muss genau die Polarisierungsspreizung sein. Daraus folgt der von Opus beschriebene DO-Teil, sofern alle seine Elemente in erfassten Klassen liegen (oder eine einzige solche Parabel die Spreizmenge festlegt und für andere ein unabhängiger Schluss mit derselben Spreizmenge möglich ist). Eine beliebige nichtquadratische Parabel wird nicht ausgeschlossen. In Charakteristik 3 ist ein unendlicher Übertragsbeweis noch offen, obwohl der endliche Filter gut greift. Für nichtmonomiale planare DO-Formen in voller Dimension bleibt W offen, und (PN), (R), (E) bleiben allgemein offen.

**Nachrechnung:** 496 ternäre Monome bis n=40, davon sämtliche nach dem Orbit- und Paarfilter erledigt bis auf die zwei n=3-Fälle (analytisch 01-W); 12 988 Koeffizienten durch den Filter gestrichen, höchstens vier Runden. Paarregel nur n=5,k=1,4 nötig. Zusätzlich p=5,7 bis n=12 (je 38 Fälle) ohne Rest. check_inverse.py kontrolliert in F27 für alle 27 Verschiebungen und 26 Skalierungen die inverse Polarform, die adjungierte Linearform an allen 27 Argumenten sowie die rohe Phasengleichung (M); bestanden. Kein Lean. Keine Prioritätsaussage.


---

**Baustein 6 – Ursprung: 06-Ternaere-Monomfamilie.md**

## MDS-Nacht: Schritt 6 — ternäre Albert-Monome, ohne Dimensionsgrenze

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz W für alle planaren Monome x^(p^k+1), jetzt auch p=3 | hergeleitet + endlicher symbolischer Prüfer | alle ungeraden Primzahlen p und alle Erweiterungsdimensionen n |
| Für p=3 reichen universelle Übertragsmuster mit höchstens zwei Überträgen je Seite | hergeleitet | n≥8; kleine n und Ausnahme n=8 durch exakten Filter abgedeckt |

Dies ergänzt 05-Monomiale-W.md §3; dessen Aufzählung bis n=40 ist hier nicht die Grundlage des unendlichen Schlusses. Der folgende Prüfer umfasst eine dimensionsunabhängige endliche Fallmenge über zyklische Exponenten, keine Aufzählung bis zu einer geratenen Grenze. Es ist Prosa plus Rechnung, noch nicht gegengelesen und kein Lean-Nachweis.

### 1. Sechs Stellen statt 3^n Exponenten

Hergeleitet. Notation aus 05-Monomiale-W.md (rohe Spurgleichung (M), der Koeffizient a_k=0 durch Eingangsverschiebung, 0<k<n, h=n/gcd(n,k) ungerade). In F_(3^n) betrachte den Diagonalexponenten 2e_i. Ein Beitrag e_a+3^s e_b nach zyklischer Spurrotation t kollidiert genau dann modulo 3^n−1, wenn die folgenden beiden Summen aus sechs positiven Potenzen von 3 übereinstimmen. Indexarithmetik modulo n; die Listen geben nur die Potenzpositionen an:

    L=(0,0,C,C+k,D,D+k),
    R=(−i,−i,k−i,k−i,T,U),                                      (L/R)
    T=t, U=t+s, C=T−a, D=U−b.

Wir erlauben hier jedes s∈Z/n, nicht nur die Vielfachen von gcd(n,k). Das macht die Konkurrenzliste größer und ist daher eine sichere Lockerung für Ausschlüsse.

Bei n≥8 kann jede Seite kanonisch reduziert werden, indem drei gleiche Positionen j durch eine Position j+1 (zyklisch) ersetzt werden. Pro Seite sinkt die Zahl der Einheiten um zwei, also höchstens zwei Überträge, dann bleiben nur Ziffern 0,1,2. Wegen höchstens sechs Einheiten sind bei n≥8 nie alle n Ziffern gleich 2; der kanonische Wert liegt in [0,3^n−2]. Zwei Seiten sind modulo 3^n−1 genau dann gleich, wenn die reduzierten Positionsmultimengen identisch sind. Hierzu muss die Zahl der Überträge beider Seiten gleich sein (anfangs je sechs Einheiten).

Für den RHS-Exponenten aus (M) gilt dieselbe Darstellung mit vier Einheiten: L=(0,0,T,T+k), R=(−i,−i,k−i,k−i). Rechts gibt es keinen Übertrag, weil die zwei Stellen verschieden und je doppelt belegt sind. Also darf auch links keiner stattfinden. Falls i≠0,k, fehlt rechts die Stelle 0, links nicht. Falls i=0, müssten die zwei übrigen linken Stellen T,T+k beide gleich k sein, unmöglich. i=k ist gestrichen. Folglich gibt es **keinen** RHS-Konkurrenten in jeder unserer Kandidatenzeilen, einschließlich i=0.

Ein Kollisionsmuster ohne Übertrag für i≠0,k liefert Gleichheit der vorzeichenbehafteten Ziffernvektoren. Der positive Doppelplatz 0 zwingt T=U=0; die beiden negativen Doppelplätze erzwingen a=b=i wie in 05-Monomiale-W §2 (2k≠0, weil h>1 ungerade). Es ist also nur der unverdrillte Diagonalterm. Auch eine kürzere Spurorbitlänge würde eine nichttriviale Kollision mit a=b=i, s=0 und t≠0 erzeugen und wird vom gleichen Test ausgeschlossen.

### 2. Erste universelle Fallmenge

Hergeleitet/nachgerechnet. Die beiden Seiten (L/R) werden als Listen ganzzahliger linearer Formen in C,D,T,U,i,k,1 geschrieben. Für einen Übertrag wählt der Prüfer drei Listenstellen z1,z2,z3, setzt die zwei Kongruenzen z1=z2=z3 (mod n) und ersetzt die drei Stellen durch z1+1. Nach einem oder zwei Überträgen erzeugt er jede Bijektion der Restlisten und setzt für jedes gematchte Paar eine Kongruenz. Da alle wirklichen Gleichheiten durch die kanonische Reduktion darstellbar sind, sind diese Muster eine vollständige Obermenge aller nichttrivialen Exponentenkollisionen. Zusätzliche Muster dürfen unzulässig sein; sie erschweren den Ausschluss nur.

Der Prüfer eliminiert zunächst C,D,T,U, dann i, mittels Einheitskoeffizienten ±1 in den Kongruenzen; Zeilenoperationen sind nur Addition, Subtraktion und Vorzeichenwechsel, insbesondere keine Division durch einen nichtinvertierbaren Modulrest. Verworfen werden ausschließlich Zeilen, die n≥8, k≠0, 2k≠0 oder das hier vorausgesetzte i≠0,k direkt verletzen (z.B. Konstante 0<|c|<8 gleich 0 modulo n). Verbleibend sind 47 projizierte Formen aus 3997 Carry/Matching-Templates. Jede hat die Form i+α k+β=0 modulo n und mindestens eine der Kongruenzen

    k=±1,   2k=±1,   2k=±2                                      (K)

(mod n). **Das ist ein endlicher symbolischer Test**, nicht eine Folgerung aus den n≤40-Rechnungen (siehe assert im Prüfer). Auch wenn einzelne projizierte Formen nicht hinreichend für eine Kollision sind, ist die Notwendigkeit ausreichend.

Ist keine Kongruenz (K) erfüllt, fallen daher alle i≠0,k durch Diagonalisolierung. Bei nur a_0 als Rest gilt e_0=−3^k, und −2·3^k hat als einzige negative Zweierziffer einen vollen Orbit, verschieden von den Paaren negativer Einer für s≠0 oder RHS (gewöhnliche eindeutige ternäre Darstellung der positiven Gegenzahlen, n≥8). Also fällt auch a_0.

### 3. Symbolische Restfamilien statt einer Dimensionsgrenze

Hergeleitet/nachgerechnet. Schreibe n=2m+r, r∈{0,1}, m≥4. Die Lösungen von (K) sind genau

- k=1 oder k=n−1, für beide r;
- bei r=0: k=m−1 oder m+1 (zusätzlich zu ±1);
- bei r=1: k=m oder m+1.

Jedes k ist also eine affine ganzzahlige Form in m. Aus den projizierten Gleichungen i+αk+β=0 entstehen entsprechend endlich viele affine Kandidaten für i, zusammen mit i=0. Modulo n gleiche Kandidaten werden zusammengefasst, i=k gestrichen. Nun werden exakt die Carry/Matching-Templates aus §1 mit diesem festen i, a,b aus der Restliste und k eingesetzt. Nur T,U bleiben frei. Einheitselimination lässt nur Kongruenzen A m+B=0 modulo 2m+r übrig; wenn T,U nicht eindeutig fixiert wären, würde das Muster nicht als bloßer Diagonalterm wegfallen.

Der Schritt zur **unendlichen** Gültigkeit ist dieser: Eine solche Kongruenz bedeutet

    (A−2j)m=jr−B   für ein ganzzahliges j.

Für m≥4 gilt |j|≤|A|+|B| (ein großzügiger, elementarer Betragstest). Alle j in diesem endlichen Intervall werden geprüft. Entweder beide Seitenkoeffizienten sind 0 (identische Gültigkeit für jedes m), oder es gibt höchstens einen ganzzahligen Ausnahmewert m≥4. Der Prüfer registriert jede solche Ausnahme. Alle Prüfungen der ersten Kandidatenliste und der nachfolgenden Konkurrenzgleichungen werden für identische Gültigkeit ausgeführt; alle nichtidentischen möglichen Fälle sind in der Ausnahmeliste enthalten. Bei Kurzschlussauswertung wird eine verworfene Konjunktion außerhalb der Ausnahme des ersten abweisenden Glieds sicher falsch; für die Obermenge genügt dies. Für eine generisch mögliche Kollision werden die eliminierten T,U zurücksubstituiert. Ist sie bei a=b=i und T=U=0 nur der Diagonalterm, bleibt sie unschädlich; sonst bleibt die Kollision als mögliche Konkurrenz erhalten. Damit werden insbesondere nichttriviale Spurrotationen nicht übersehen.

Für die generischen acht Familien streicht der Prüfer sukzessive jeden Diagonalindex, der keine mögliche Konkurrenz mehr hat. Alle Listen leeren sich in zwei bzw. drei Runden. Der einzige positive ganzzahlige Ausnahmeparameter in der vollständigen Rechnung ist n=8. Dieser liegt ebenso wie alle n<8 im exakt abgeprüften Bereich aus 05-Monomiale-W. n=3 wurde dort unabhängig analytisch in 01-W abgeschlossen. Für n≥8 außerhalb der registrierten Ausnahme ist **kein** n-Limit benutzt.

### 4. Geltung und reproduzierbare Belege

Nachgerechnet: check_ternary_infinite.py gibt acht leere generische Restlisten und Ausnahme n=8 aus; Referenzausgabe beigelegt. Der Prüfer enthält keine Polynomauswertung mit exponentieller Feldgröße und keine Solverentscheidung. Er benutzt nur kleine ganzzahlige Kongruenzen, vollständige Übertragstripel/Bijektionen und elementare Zeilenoperationen. Voller Lauf über run.sh (mit PYTHONSAFEPATH) vergleicht auch den zuvor unabhängigen endlichen Exponentenprüfer, der n=8 abdeckt, und die Rohspurkontrolle. Die Zahl 3997 ist die Zahl der erzeugten symbolischen Templates nach Zusammenfassung doppelter Listen/Relationen, nicht Zahl von Körpern oder einzelnen Funktionen.

Hergeleitet: Zusammen mit §2 von 05-Monomiale-W gilt Satz W nun für alle planaren Albert-Monome in ungerader Charakteristik ohne Dimensionsschranke (einschließlich x² über 03-Unterkoerper), und damit die EA-Klassen. Der Ansatz entscheidet nicht den allgemeinen Satz W für beliebige DO-Funktionen, noch (S) für Coulter–Matthews oder PN ohne Zusatzannahmen. Die Übertragungsmethode ist für diese Monomfamilie stark, aber bei einer Summe mehrerer quadratischer Monome ist die inverse Polarform nach Skalierung nicht mehr das feste linearisierte Polynom (I); dies bezeichnet die genaue Grenze des Transfers.


---

**Baustein 7 – Ursprung: 07-Rang-eins-CM.md**

## Siebter Baustein: Rang-eins-Preis jenseits der quadratischen Parabeln; CM-Phasen

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Kein additiver Rang-eins-Zusatz erhält die 2-zu-1-Eigenschaft einer geraden planaren Funktion | hergeleitet | q=3^n, n≥2, keine Quadratik oder Walsh-Regularität |
| Derselbe Ausschluss bei p=5,7 | hergeleitet + exakter lokaler Test | q=p^n, n≥2, alle skalaren Projektionen schwach regulär |
| Bei schwacher Regularität ist die gesamte Bildverteilung eines 2-zu-1-Zusatzes eine Translation der alten; bei Rang eins kann deren Einzelwert für jedes ungerade p und n≥2 nur null sein | hergeleitet | beliebige gerade planare Funktion, f(0)=0 |
| Coulter–Matthews, n=3t+1,3t+2, k=2t+1: Koeffizientenfilter gegen dünn besetzte additiv-linearisierte Zusätze | hergeleitete Reduktion, nachgerechnet für 1≤t≤5 | keine allgemeine Aussage über C(f) |
| Bei p=11 trägt der lokale Zyklus-/Paarpreis mit Einzelwert null allein nicht | nachgerechnet, exakter negativer Kontrollzeuge | gelockertes Kosetmodell, kein planares Funktionsgegenbeispiel |

### 1. Graph und Paarbilanz

**Hergeleitet.** Sei V=F_p^n mit ungeradem p, f:V→V planar und gerade, f(0)=0. Planarität bedeutet, dass x↦f(x+a)−f(x) für jedes a≠0 eine Permutation ist. Für f(x)=f(y) mit x≠y gibt es die bekannte Lösung x=−y der Differenzgleichung, und deren Eindeutigkeit erzwingt genau diese Lösung. Also ist S=f(V) eine Menge von (q+1)/2 Werten, mit Einzelwert 0 und sonst je einer Zweierfaser {x,−x}.

Für w≠0 zählen die geordneten Paare (x,y) mit f(x)−f(y)=w genau q−1: zu jeder Nichtnullrichtung x−y exakt eines. In der Bildmenge ist daher

    4 N_w = q−1 + 2·1_{w∈S} + 2·1_{−w∈S},   N_w=|S∩(S+w)|.    (1)

Denn Bildwertepaarungen ohne den Einzelwert zählen mit Gewicht 4, Paarungen mit 0 mit Gewicht 2.

Sei M additiv, von Rang eins über F_p, mit Bild W=⟨w⟩. Es soll g=f+M wiederum 2-zu-1 sein (ein Einzelwert, sonst Fasern der Größe genau zwei für getroffene Werte). Sogar höchstens zwei genügt: g bleibt planar und für jeden ungerichteten Nichtnullunterschied liefert es genau eine Kollisionspaarung, insgesamt (q−1)/2 Paare.

Für jedes aktive Paar {x,−x} mit M(x)≠0 zeichne die ungerichtete Kante f(x)−M(x) ↔ f(x)+M(x). Ihr Mittelpunkt ist f(x). Alle Mittelpunkte verschieden, also schlingen- und mehrfachkantenfreier Graph. Inaktive Paare liefern zwei Urbilder am Mittelpunkt und verbieten dort jede Kante. Die Anzahl aktiver Kanten ist E=(q−q/p)/2, für jede halbe Differenzklasse {dw,−dw}, 1≤d≤(p−1)/2, genau q/p.

Die Kanten liegen in Kosets von W. Abseits von W sind ihre Endpunkte alle vom Grad zwei, da kein Einzelwert dort liegen kann: in jedem Koset bleibt die Zahl der Urbilder gleich, und nur W hat eine ungerade Zahl. In W gibt es ggf. einen Pfad vom alten Einzelfaserwert 0 zum neuen Einzelfaserwert y₀: 0 trägt schon ein Urbild und y₀ hat nur eines. Wenn y₀=0, haben alle nichtisolierten Vertices Grad zwei und 0 ist isoliert.

### 2. Ternärer Satz ohne Regularität

**Hergeleitet.** Für p=3 gibt es in jedem Koset genau drei Punkte. Außerhalb von W kann es also nur ein Dreieck oder keine aktiven Kanten geben. Beim Dreieck sind die drei Mittelpunkte die drei Punkte selbst. Jeder Dreieckskoset trägt daher zu N_w genau drei bei und zu E genau drei.

Im Sonderkoset W ist 0 einer der Bildwerte, nie aktiver Mittelpunkt. Es gibt höchstens zwei aktive Kanten. Bei nur einer Kante sind mindestens zwei Punkte einschließlich 0 in S∩W, folglich mindestens ein Beitrag zu N_w; bei zwei Kanten liegen alle drei Punkte in S, folglich drei Beiträge zu N_w. Deshalb stets E≤N_w. Nach (1) müsste q/3≤(q+3)/4. Für q≥27 Widerspruch. Für q=9 wäre Gleichheit nötig, also N_w=3 und beide w,−w∈S. Dann trägt der Sonderkoset drei zu N_w, aber höchstens zwei zu E bei: wieder Widerspruch. Für q=3 ist der Ausschluss tatsächlich falsch, etwa x²+x.

Dies gilt also für jeden geraden planaren f über F_3^n, nicht nur DO oder Coulter–Matthews. Der Satz ist von dem Rang-eins-Satz für den normalisierten quadratischen Zusatz in 01-W.md zu unterscheiden: hier ist f bereits gerade und der Zusatz selbst hat Rang eins.

### 3. Schwache Regularität liefert eine volle Bildbedingung

**Hergeleitet.** Für einen Nichtnullfunktionalwert b schreibe W_b(v)=Σ_x ζ^{⟨b,f(x)⟩+⟨v,x⟩}, ζ=exp(2πi/p). Zusatzannahme: jede skalare Projektion ist schwach regulär, in der Form W_b(v)=W_b(0)ζ^{h_b(v)}, h_b(0)=0. Die Vorzeichen bzw. Konstanten dürfen mit b wechseln.

Geradheit gibt W_b(0)≡1 mod 2Z[ζ]. Aus 2-zu-1 von g=f+M folgt W_b(M*b)≡ζ^{⟨b,y₀⟩} mod 2. Verschiedene p-te Einheitswurzeln bleiben mod 2 verschieden: in einem Restkörper eines maximalen Ideals über 2 erfüllt die Restklasse von ζ die zyklotomische Gleichung, ist nicht 1 (da Φ_p(1)=p ungerade), also von Ordnung p. Damit h_b(M*b)=⟨b,y₀⟩. In der komplexen Fouriertransformation gilt nun dieselbe Gleichung ohne Reduktion mod 2, d.h. W_b(M*b)=ζ^{⟨b,y₀⟩}W_b(0). Einschließlich des Nullfunktionals bedeutet Fourierinversion auf V: **die volle Fasergrößenverteilung von g ist die von f um y₀ verschoben.** Insbesondere g(V)=S+y₀. Stärker als eine Vielfachheiten-Parität.

**Hergeleitet (Rang eins, jedes ungerade p).** In jedem Koset C des Bildraums W ist nicht nur die Zahl, sondern die Summe der Werte aller Urbilder (als Vektorsumme über F_p) unter f→f+M unverändert: aktive Paare haben dieselbe Summe, inaktive bleiben, und x=0 bleibt. Nach der Translationsgleichheit verändert sich die Summe andererseits um h_C y₀, wo h_C die Anzahl aller Urbilder von C ist. Der Einzelwert y₀ liegt in W. Wenn y₀≠0, müssen daher alle h_C durch p teilbar sein.

Aber Planarität ergibt Σ_C h_C²=(2q−1)+(p−1)(q−1)=q+p(q−1), denn für Unterschied null gibt es 2q−1 Paare und für jeden der p−1 Nichtnullvektoren in W genau q−1. Die linke Seite wäre durch p² teilbar; die rechte Seite ist für n≥2 modulo p² gleich −p. Widerspruch. Also **y₀=0**.

Bei schwacher Regularität gilt dieser Schritt für jedes ungerade p; bei Rang r lautet die Paarbilanz q+p^r(q−1) und verliert ab r=2 die benötigte p-adische Unvereinbarkeit.

### 4. Rang eins bei p=5 und p=7

**Hergeleitet.** Nach Abschnitt 3 ist S=g(V) und der Einzelwert 0. In einem Koset seien A die aktiven Mittelpunkte, I die inaktiven. Die Endpunktmenge der Kanten ist exakt A, denn jeder aktive Bildwert muss zwei Urbilder haben, jeder inaktive hat sie schon, und 0 darf nicht getroffen werden. Also einfacher 2-regulärer Graph auf A, dessen Kantenmittelpunkte A jeweils genau einmal treffen.

**Nachgerechnet.** Der unabhängige check_rank_one.py zählt sämtliche Teilmengen der Primkörpergeraden und sämtliche Zuordnungen einer Kante a±d zu jedem aktiven Mittelpunkt a. Bei p=5 ist jede nichtleere aktive Menge mindestens vier groß (0,0,0,5 mögliche Mengen der Größen 1,2,3,4); bei p=7 mindestens fünf (0,0,0,0,21). Es wird keine quadratische Funktion angenommen.

**Hergeleitet.** Mit dieser Mindestgröße m_p folgt

    Σ_C binom(|S∩C|,2) ≥ Σ_C binom(|A_C|,2) ≥ (m_p−1)/2 · q(p−1)/(2p).

Links steht exakt die Summe N_{dw} über d=1,…,(p−1)/2, also höchstens (p−1)(q+3)/8. Für p=5 ist der Mindestwert 3q/5 gegen höchstens (q+3)/2; für p=7 6q/7 gegen höchstens 3(q+3)/4. Widersprüche für alle q≥p².

**Nachgerechnet, Grenze der Methode.** Bei p=11 existiert der lokale aktive Fünfer A={0,1,2,4,7}, Kanten mit Mittelpunkt und halbem Abstand (0,4),(1,1),(2,2),(4,3),(7,5). Die Endpunkte sind wieder A, alle fünf Richtungen treten einmal auf. Jede der fünf Richtungen hat genau zwei Beiträge zu N_{dw}(A). In einem Koset kann man S=A oder S=F_11 setzen (im zweiten Fall die übrigen sechs Punkte inaktiv). Mischung im Verhältnis 11:1 erfüllt exakt alle normierten asymptotischen Bilanzwerte s=11/2,E_d=1,N_{dw}=11/4. Koordinaten sind lokale Kosetkoordinaten, nicht der globale Sonderkoset durch 0. Ein Modell mit solchen Daten ist noch keine planare Funktion. Es zeigt nur, dass dieses lokale Bilanzsystem allein im führenden Term ab p=11 nicht den Rang-eins-Ausschluss liefert.

### 5. Coulter–Matthews: Zusatz zu C(f)

**Übernommen, Original gelesen.** Hu–Zhang–Shao, [On the Dual of the Coulter-Matthews Bent Functions, arXiv:1604.00515](https://arxiv.org/pdf/1604.00515), Satz 3; Hu–Yang–Tang, [A General Formula for the Dual of the Coulter-Matthews Bent Functions, arXiv:1707.04783](https://arxiv.org/pdf/1707.04783), §2.3, Sätze 1–3 (Seite 5 des PDF, Formeln am Seitenbild abgelesen). Der Coulter–Matthews-Exponent d=(3^k+1)/2, k ungerade, gcd(n,k)=1, liefert planare Monome mit schwach regulären Skalarkomponenten. Die spezielle Phasenformel hat drei Spurterme für n=3t+1 bzw. 3t+2, k=2t+1.

**Hergeleitet.** Abschnitt 2 gilt schon für sämtliche CM-Monome, und Abschnitt 3 liefert bei einem beliebigen additiven Zusatz die exakte gemeinsame Bildverteilung. Die alte Bildmenge ist die Menge der Quadrate samt null, da gcd(d,3^n−1)=2. Jeder mögliche Zusatz muss nach der Verschiebung um seinen Einzelwert wiederum nur Quadrate treffen; die zugehörigen Fasern der Nichtnullquadrate haben genau zwei Elemente. Keine Behauptung, dass dies alle Zusätze ausschließt.

**Hergeleitete exakte Reduktion.** Identifiziere V mit F_{3^n}, benutze die Spurpaarung und schreibe das adjungierte additive Polynom v(b)=Σ_i c_i b^{3^i}. In den Spezialfamilien ist die Phasengleichung aus Abschnitt 3

    Tr(Σ_{(J,a,ε)} ε b^{−a} ∏_{j∈J} v(b)^{3^j}) = Tr(b y₀)  (b≠0).   (2)

Liste (J,a,ε) nach den Originalformeln:
- n=3t+1: ((0,0,t+1,2t+1),3^{2t+1}+3^{t+1}+1,−1); ((0,2t),−3^{2t}+3^t+1,−1); ((0,0),−3^{2t+1}+3^{t+1}+1,+1).
- n=3t+2: ((0,2t+2),3^{2t+2}−3^{t+1}+3,−1); ((0,t+1,2t+1,2t+1),3^{2t+2}+3^{t+1}+1,−1); ((0,0),−3^{2t+2}+3^{t+1}+3,+1).

Als Zeichenkontrolle gilt stets da≡Σ_{j∈J}3^j modulo 3^n−1. Unabhängig hiervon rechnet check_cm_formula.py die tatsächlichen skalaren Häufigkeiten in F81 und F243 für alle linearen Koeffizienten und Nichtnull-Skalare mit höchstens zwei nichtnullen Basisstellen nach: 2 592 bzw. 12 150 Vergleiche.

Fixiere die genaue Stützmenge I der c_i≠0. Für jeden Term und jede Indexfolge i_j∈I entsteht der Exponent e=Σ_j 3^{i_j+j}−a modulo 3^n−1. Die Spur rotiert Exponenten durch Multiplikation mit 3. Ignoriere kurze Bahnen und die Bahn von 1 (rechte Seite). Für alle anderen Bahnen wird der Koeffizient beim kleinsten Exponenten exakt gebildet: drehe alle auftretenden Monome der c_i in die zugehörige Frobeniuspotenz, fasse gleiche Monome mit Vorzeichen modulo 3 zusammen. Die Funktionen b^e sind auf der multiplikativen Gruppe unabhängig (Grad kleiner als deren Größe). Enthält ein solcher Koeffizient genau ein nichtnulles Monom, kann er bei exakt diesem Träger nicht verschwinden. Dieser Träger fällt. Notwendiger Test, kein vollständiger Test der Gleichung (2).

**Nachgerechnet.** check_cm_sparse.py setzt das exakt und ohne Feldsuche über Koeffizienten um. Für t=2 bis 5 fällt mindestens jede Stützmenge der Größe bis vier; bei Größe fünf bleibt in n=7 eine Menge, in den anderen Dimensionen n=8,10,11,13,14,16,17 keine. Die vollständigen Anzahlen auch für t=1 stehen in der Referenzausgabe. Die Geltung über Koeffizienten beliebiger Größe folgt aus der Monom-Unmöglichkeit, aber die Dimensionsgrenze ist echt. Kein Schluss auf dichte Zusätze: bei vollem Träger hat die gleiche Koeffizientensuche für diese Dimensionen keinen einzigen Einmonom-Koeffizienten. Die allgemeine Formel aus Hu–Yang–Tang hat zudem in anderen Familien mehr Spurterme.

**Nächster Schritt (vermutet):** Ein tatsächlicher Nichtnullzusatz zu einem nichtquadratischen CM-Monom müsste im erfassten Bereich additiven Rang mindestens zwei sowie mehrere Nichtnull-Frobeniuskoeffizienten besitzen und die Bildquadratebedingung vollständig erfüllen. Für die dichten Zusätze fehlt eine Kopplung der Spurkoeffizienten, nicht ein größerer Brute-Force-Trägertest. Rang-eins-Ausschlüsse allein liefern noch keine PN-Büschelschranke, da die Differenzen im Büschel vollen Rang haben. Keine allgemeine Behauptung über (S), (PN), (E) oder Stärke 5.


---

**Baustein 8 – Ursprung: 08-Nukleus-Dualitaet.md**

## Achter Baustein: exakte Nukleusformel, gemeinsamer Tangentenraum und Walsh-Dualität

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Opus' vermutete Nukleusformel A=L(N_m) folgt ohne Satz W | hergeleitet | kommutativer Präsemikörper, nach expliziter Normierung zur Eins |
| Exakt N_m-Größe minus eins symmetrische Vertreter im normierten Parabelbüschel; nichtdesarguessch höchstens p^(n/ℓ)−1, ℓ kleinster Primteiler von n | hergeleitet | Translationspunkt, sobald ein solcher Vertreter vorhanden ist; sonst null |
| Jede ganze additive Familie von 2-zu-1-Zusätzen zu Q hat eine lineare Einzelpunktabbildung | hergeleitet | Q homogen quadratisch planar, n ungerade, jedes ungerade p |
| Eine affine Familie L+Φ kompatibler Zusätze zu Q erzwingt auch die Verträglichkeit der ganzen linearen Hülle ⟨L,Φ⟩ | hergeleitet | Φ additiver Teilraum, Q homogen quadratisch planar, jedes p ungerade |
| Gleichzeitige Walsh-Dualität von f und der Einzelwertabbildung der Spreizung | hergeleitet | f gerade planar, alle skalaren Projektionen schwach regulär, additive Spreizmenge |
| CM-Dualität reduziert einen hypothetischen Vertreter der Dreispur-Familien auf einen weiteren geraden planaren Vertreter von Grad genau vier | hergeleitet | CM n=3t+1 oder 3t+2, k=2t+1, t≥1, additive Spreizung; kein Ausschluss |

### 1. Opus' Nukleus-Vermutung

**Übernommen, gelesen:** [STAERKE5_BUESCHEL_OPUS.md, §4, Satz A und Absatz Nukleus](https://github.com/Justus42/covering-arrays-theory/blob/a66329bcaa168eb151196cdbe7f1bec4fbd9279a/docs/fernziel/STAERKE5_BUESCHEL_OPUS.md). Opus zählt symmetrische additive Bijektionen β:W→Φ mittels eines festen β₀ und des Raums A={τ∈End(W): B₀(x,τc)=B₀(τx,c) für alle x,c}, B₀(x,c)=β₀(c)(x). Er kennt die Inklusion der Links-Multiplikationen des mittleren Nukleus in A; die Gleichheit A=L(N_m) ist dort vermutet und in mehreren Modellen gerechnet.

**Hergeleitet.** B₀ ist symmetrisch, biadditiv, zu jedem nichtnullen Argument ist die Abbildung im anderen Argument bijektiv. Zur Normalisierung wähle e≠0 und definiere S(a)=B₀(a,e). S ist eine additive Bijektion. Auf demselben Vektorraum definiere

    a⋆b = B₀(S⁻¹a,S⁻¹b).

Dann ist ⋆ kommutativ, distributiv und hat keine Nullteiler. u=S(e) ist die Eins, denn u⋆a=B₀(e,S⁻¹a)=a. Das ist eine kommutative Halbkörpermultiplikation mit Eins (entsprechend koordinatisierte isomorphe Translationsebene: x-Koordinate mit S umetikettieren; Spreadparameter mit S umetikettieren; y-Koordinate unverändert). Der Selbstadjungiertenraum wird über τ↦SτS⁻¹ exakt zum Raum

    A'={T : x⋆T(c)=T(x)⋆c für alle x,c}.

Setze c=u: x⋆T(u)=T(x). Also ist T notwendig die Multiplikation L_a mit a=T(u). Die verbleibende Bedingung für L_a ist genau

    x⋆(a⋆c)=(x⋆a)⋆c,

also a∈N_m (mittlerer Nukleus). Auch die Umkehrung folgt unmittelbar. Damit A'=L(N_m). Die Gleichheit benötigt weder W noch die Klassifikation planarer Funktionen.

**Hergeleitet.** N_m ist ein Körper: additive Abgeschlossenheit direkt aus Distributivität; die multiplikative folgt für a,b∈N_m aus

    x⋆((a⋆b)⋆y) = x⋆(a⋆(b⋆y))
                 = (x⋆a)⋆(b⋆y) = ((x⋆a)⋆b)⋆y
                 = (x⋆(a⋆b))⋆y.

Die auf N_m eingeschränkte Multiplikation ist assoziativ (mittleres Argument im Nukleus). Eins liegt darin, keine Nullteiler; ein endlicher kommutativer Ring mit Eins ohne Nullteiler ist ein Körper. W ist ein Vektorraum über N_m, denn für a,b∈N_m ist L_a L_b=L_{a⋆b}; insbesondere |N_m|=p^d mit d|n. Falls N_m=W, ist die ganze Multiplikation assoziativ, also ein endlicher Körper und die Ebene desarguessch.

### 2. Was das für die Büschelschranke liefert

**Hergeleitet, auf Basis von Opus' Koordinaten aus Satz A.** Definiere den *symmetrischen Teil* des normierten Büschels T₀ als alle homogenen quadratischen planaren Q, für die Φ={B_Q(·,c):c∈W}. Dies ist bewusst nicht die Menge aller quadratischen Parabeln, solange Satz W nicht allgemein steht. Äquivalent sind alle Vertreter, für die sämtliche Richtungsfunktionen punktsymmetrisch sind (Opus, STAERKE5_DO_PARABELN_OPUS.md, Satz R). 
Ist T₀ nichtleer, so fixiere β₀ aus einem seiner Vertreter. Die Gleichung β(x)(c)=β(c)(x) parametrisiert genau T₀, denn jeder solche β ist eine additive Bijektion und erzeugt den planaren Q(x)=β(x)(x)/2; dessen Verschiebungen sind aus der Polarisation 2-zu-1. Umgekehrt ist β_Q=B_Q(·,c) eines solchen Q. Die β sind β₀τ, wobei τ∈A nichtnull. In §1 sind die Nichtnull-T alle invertierbar, denn L_a ist bijektiv für a≠0. Folglich

    |T₀| = |N_m|−1.

Sind W-Bedingungen für einen Teil der quadratischen Parabeln verfügbar (etwa n≤p, relative Dimension≤p aus 03, oder EA-Klassen der in 05–06 erfassten Albert-Monome), liegen diese nach Opus A(a) **alle** in T₀. Das Argument braucht W nicht für andere Funktionen: Für einen Vertreter Q+L genügt W für sein eigenes Q; der eindeutige Nullwert zwingt L=0, die q Richtungszusätze erzwingen Φ=B_Q. Umgekehrt liegen alle Elemente T₀ unabhängig von W im Büschel.

In einer nichtdesarguesschen Ebene ist d<n, also |T₀|≤sqrt(q)−1, sogar p^(n/ℓ)−1 mit ℓ dem kleinsten Primteiler von n≥2; bei ungeradem n≥3 höchstens q^(1/3)−1, bei primem n höchstens p−1. Dies ist eine strengere Schranke als q−1 für **den symmetrischen Teil**. Bei n=1 existiert keine nichtdesarguessche Halbköperdarstellung.

Je zwei Vertreter in T₀ erfüllen die (TT)- und (C)-Folgerungen aus Opus A(d), weil A unter Differenzen abgeschlossen und jeder Nichtnullunterschied invertierbar ist. Kein Nachweis von (TT)/(C) für andere Vertreter.

Übernommen (geometrischer Übergang): Opus [STAERKE5_R_PN_OPUS.md, Satz T](https://github.com/Justus42/covering-arrays-theory/blob/a66329bcaa168eb151196cdbe7f1bec4fbd9279a/docs/fernziel/STAERKE5_R_PN_OPUS.md) und Fable [STAERKE5_SS_FABLE.md, Sätze 4 und 6](https://github.com/Justus42/covering-arrays-theory/blob/a66329bcaa168eb151196cdbe7f1bec4fbd9279a/docs/fernziel/STAERKE5_SS_FABLE.md): am Translationspunkt zählt T die disjunkten Elationsnetze; die ergänzbare Fastebene einer Familie erfordert q−1 verträgliche reguläre Schichten derselben Fahne.

**Hergeleitete Konsequenz**, nur in diesem Translations- und Ergänzungsfall: Sind q−1 Netze einer solchen Familie vorhanden und ihre normierten Vertreter sämtlich in T₀ (z.B. sämtlich in einer W-erfassten quadratischen Klasse), muss der mittlere Nukleus Größe q haben, die Ebene ist desarguessch. Ist die Ebene nichtdesarguessch und hat q−1 Netze, erfordert dies mindestens q−p^(n/ℓ) Vertreter außerhalb T₀, auch wenn es einen symmetrischen Vertreter gibt; ohne einen solchen sind es alle. Jeder dieser Vertreter hat mindestens eine nicht punktsymmetrische Richtungsfunktion und liefert somit ein Hindernis zu (S). Das benennt den Umfang der noch notwendigen Ausnahmen, schließt sie aber nicht aus.

### 3. Lineare Einzelpunkte für ganze quadratische Familien (ungerades n)

**Hergeleitet.** Sei Q:V→V planar, homogen quadratisch, und D ein beliebiger F_p-linearer Raum additiver Abbildungen M:V→V, so dass Q+M für jede M∈D 2-zu-1 ist. D muss nicht einmal eine Spreizung sein. Schreibe s(M) für die einzigartige Einzelfaserstelle und y(M)=(Q+M)(s(M)) für ihren Wert. Mit der skalaren Ergänzung aus 01-W ist für jedes b≠0

    b y(M) = − v_b(M)^T A_b⁻¹ v_b(M),

wobei bM(x)=2v_b(M)^T x. Also ist y:D→V homogen quadratisch (betrachte eine Basis der b). Die volle Vektorverteilung von Q+M ist die von Q um y(M) verschoben (01-W, 07). Damit ist

    R: V⊕D→V, R(x,M)=Q(x)+M(x)−y(M)

homogen quadratisch, R(V⊕D)=S=Q(V) und die Nullmenge von R ist exakt Γ={(s(M),M):M∈D}.

Für ungerades n enthält S keine ganze nichttriviale Ursprungsgerade. Genauer: Für t∈F_p^* nonsquare gilt S∩tS={0}. Denn alle Nichtnull-Skalarformen bQ sind nichtentartete Quadriken in n Variablen. Ihre Charaktersummen für t b bzw. b unterscheiden sich um den Faktor η(t)^n=−1. Diese Aussage folgt direkt aus Diagonalisierung und Skalierung der eindimensionalen Gauss-Summe. Fourierinversion zeigt, dass die Summe der Faserhistogramme von Q und tQ konstant 2 ist: beim Nullfunktional addieren sie sich zu 2q, bei allen anderen zu null. Jede getroffene Nichtnullfaser hat Größe zwei, also ist S∩tS={0}.

Für u,v∈Γ und λ,μ∈F_p gilt

    R(λu+μv) = λμ B_R(u,v) ∈ S.

Wenn B_R(u,v)≠0, läge die ganze Gerade in S; also B_R(u,v)=0. Damit ist Γ unter Addition und Skalierung abgeschlossen. Weil Γ der Graph des überall definierten s ist, ist s F_p-linear. Für eine volle Spreizung ist s sogar bijektiv: Zwei verschiedene M,M' mit derselben Einzelpunktstelle bedeuten zwei verschiedene Tangentenrichtungen in einem Punkt des Ovals; alternativ ist die Bijektion nach Opus' Tangentenlemma übernommen. Die Linearität selbst braucht diese Geometrie nicht.

**Hergeleitet, weiterer Filter.** Schreibe in den Koordinaten x=w+s(M)

    R(w+s(M),M)= Q(w)+N(M,w),  N(M,w)=M(w)+B_Q(s(M),w).

N ist bilinear. Für jedes b≠0 hat die zugehörige skalare Quadrik auf V⊕D Rang n: Ergänzung mit dem b-kritischen (von M linear abhängigen) Zentrum eliminiert sämtliche M-Quadratik. In den neuen Koordinaten hat die symmetrische Matrix Form [[A_b,C_b],[C_b^T,0]], also C_b^T A_b⁻¹ C_b=0. Der Bildraum von C_b ist total isotrop für A_b⁻¹. Aus Nichtentartung und dim U≤dim U^⊥=n−dim U folgt

    rang C_b ≤ (n−1)/2.

Es gibt also in einer vollständigen kompatiblen Spreizung wenigstens einen gemeinsamen linearen Tangententransport; Abweichungen liegen in einem simultanen Büschel niedrigen Ranges. Noch nicht gezeigt: N=0. Gerade das wäre die fehlende Schlussbrücke zu W/PN ohne Einzelnormalform.

### 4. Affine quadratische Familien

**Hergeleitet.** C(Q) ist durch homogene quadratische Gleichungen in den Koeffizienten von M gegeben. Tatsächlich ist gemäß 01-W, §2 (einschließlich der nichtnormierten Version) genau die notwendige und hinreichende Forderung, dass

    F_b(M)=v_b(M)^T A_b⁻¹ v_b(M)

als Funktion b linear ist. Der vorzeichenverkehrte gemeinsame Funktionswert ist der Einzelwert von Q+M. Zur Konversen verschiebt man den einzigen ungeraden Projektionswert zurück nach null und benutzt die dort hergeleitete Paritätsinversion und Paarzahl. In einer festen Basis b_i sind das die quadratischen Gleichungen D_b(M)=F_b(M)−Σ_i b_i F_{b_i}(M)=0.

Sei Φ ein additiver Teilraum und L+Φ⊆C(Q). Für M∈Φ gilt D_b(L)=D_b(L+M)=D_b(L−M)=0. Summe liefert 2D_b(M)=0, Differenz die Polarisation in (L,M)=0. Daher D_b(αL+M)=0 für alle α,M; ⟨L,Φ⟩⊆C(Q). 
Insbesondere kann eine normalisierte quadratische Parabel Q+L einer **additiven** Spreizung ohne W stets auf Q selbst zurückgeführt werden, was die bloße Ovalbedingung betrifft. Ist n ungerade, gilt für die Einzelpunktabbildung nach §3 auf dem ganzen ⟨L,Φ⟩ Linearität, und s(L)=0 (f(0)=0 unique). Die Singletonstelle zum Richtungsparameter M ist bei Q+L dieselbe wie bei Q. Nötig zur völligen Beseitigung von L bleibt die Starrheit des residualen Zusatzes N. Für eine nichtadditive Spreizmenge wurde keine lineare Hülle behauptet.

### 5. Gemeinsame Walsh-Dualität

**Hergeleitet.** Jetzt sei f nur gerade, planar, f(0)=0; alle skalaren Projektionen seien schwach regulär wie in 07. Sei Φ={M_k:k∈K} eine additive Spreizung, K≅F_p^n; B(k,x)=M_k(x) ist bilinear und in jedem Nichtnullargument eine Bijektion im anderen. Alle f+M_k sollen 2-zu-1 sein. y(k) ist ihr Einzelwert. Fixiere b≠0. k↦v_b(k)=M_k^*b ist linear bijektiv: ein Nichtnull k mit M_k^*b=0 widerspricht der Bijektivität von M_k. Aus §3 in 07:

    W_b(v_b(k))=W_b(0) ζ^{⟨b,y(k)⟩}.

Da f gerade ist, gilt y(−k)=y(k), y(0)=0. Planarität gibt |W_b(v)|=sqrt(q), durch Quadratbildung und die Differenzpermutation. Fourierinversion der obigen Gleichung auf v und komplexe Konjugation liefern für jedes x

    Σ_k ζ^{⟨b, B(k,x)−y(k)⟩}
        = (q / conj(W_b(0))) ζ^{−⟨b,f(x)⟩}
        = W_b(0) ζ^{−⟨b,f(x)⟩}.                         (D)

Für die transponierte Spreizung N_x:k↦B(k,x) gilt damit: alle Skalarkomponenten von f_dual=−y haben flache und schwach reguläre Walsh-Transformation. Aus flachem Spektrum folgt Planarität von f_dual: Fourierinversion in der Frequenzvariable gibt verschwindende Autokorrelation für jeden nichtnullen Eingabeunterschied und jeden nichtnullen Ausgabefunktionalwert, daher ist sein Differenzbild uniform über V. Formel (D), jetzt Fourierinversion in b, liefert die volle Fasergrößenverteilung von −y+N_x als diejenige von f−f(x). Insbesondere wieder 2-zu-1, Einzelwert −f(x), und der Grundvertreter −y ist gerade, planar und hat exakt dieselbe Bildmenge S wie f. Das ist eine algebraische Version der Netzeselbstdualität von Opus, zusätzlich mit simultanem Walsh-Phasen-Zwang. Keine Neuheitsbehauptung zur allgemeinen Bent-Dualität.

Für f=Q homogen quadratisch ist y homogen quadratisch, wie §3. Umgekehrt: falls y homogen quadratisch wäre, hätte die duale Konstruktion (D) nur quadratische Phasen und f wäre quadratisch. Diese Folgerung benutzt nicht Satz W.

**Übernommen aus Hu–Yang–Tang, arXiv:1707.04783, Sätze 2–3, und hergeleitet:** Bei den nichtquadratischen CM-Monomen f=x^((3^k+1)/2), k=2t+1, n=3t+1 oder 3t+2, besitzt h_b(v) eine Darstellung als Spurpolynom mit zwei quadratischen und einem Term von p-Gewicht vier (vgl. 07). Weil v_b(k) linear ist, ist jede skalare Komponente von y höchstens von algebraischem Grad vier (in reduzierten Primkörperkoordinaten). Da y gerade ist und y(0)=0, sind nur gerade Gradstufen möglich. Quadratik von y würde Quadratik von f implizieren, die hier ausgeschlossen ist (CM-Exponent von p-Gewicht k+1≥4 und seine Frobeniusrotationen; ein nichtnuller Skalarspurterm enthält diesen Exponenten mit voller Bahn oder jedenfalls f selbst hat diesen p-Gewichtgrad). Also muss der hypothetische duale Parabelvertreter genau Grad vier besitzen. Das ist eine Reduktion auf eine konkrete algebraische Gradfamilie, kein Ausschluss von CM-Parabeln. Eine Klassifikation beliebiger planarer Funktionen von Grad vier fand ich im kurzen Suchlauf nicht; Treffer zu vektoriell dual-bent betreffen in der Regel andere, b-unabhängige Variablenwechsel und werden hier nicht als Eingang verwendet.

### 6. Prüfer

**Nachgerechnet.** check_nucleus.py berechnet A unabhängig als vollständiges homogenes lineares Gleichungssystem in n² Koeffizienten. Dann normiert es die fünf gewählten Multiplikationen explizit zur Eins und enumeriert den mittleren Nukleus (Basispaare genügen wegen Trilinearität). Die Größen stimmen in allen Fällen; für die nichtassoziativen Albert-Beispiele 27 und 243 jeweils |N_m|=3, also genau zwei symmetrische Parabelvertreter. Zusätzlich 122 direkte Histogrammvergleiche für die kleinen kanonischen Spreizungen und ihre transponierten Spreizungen sowie explizite Additivitätsprüfung der Einzelfaserstelle. Keine Aussage, damit seien beliebige Spreizungen dieser Ordnungen aufgezählt.

**Hängestelle:** R und PN allgemein, der Ausschluss nichtquadratischer Parabeln, W für unbedeckte DO-Klassen. Positive Resultate 01–08 erlauben jetzt die gezielte Klassifikation des nicht-symmetrischen Restes, keine vorbehaltlose Stärke-5-Folgerung.


---

## Abschluss

Die vollständige allgemeine Aussage (PN), die Ergänzbarkeit (E)/(R) und die Nichtexistenz für Stärke 5 bleiben zu entscheiden. Die nächste gemeinsame Frage ist, ob die in Baustein 08 erhaltene bilineare Restform N bei einer kompatiblen quadratischen Spreizung identisch null sein muss. Eine Widerlegung von (S) liegt nicht vor.
