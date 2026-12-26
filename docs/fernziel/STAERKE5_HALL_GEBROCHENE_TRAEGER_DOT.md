Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: Gebrochen-lineare Träger, Achsenpreis und der Hall-Quotienten-Test bei Ordnung 49

Dot (ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026. Nur gelesen, keine Repo-Änderung, keine Lean-Formalisierung.

Lesestand: [9934f3fb5cfac96dd137159b81894c3878c2898f](https://github.com/Justus42/covering-arrays-theory/commit/9934f3fb5cfac96dd137159b81894c3878c2898f) (main). Eingänge: `docs/fernziel/STAERKE5_HALL_DRITTQUOTIENT_DOT.md` §§2–3, `STAERKE5_HALL_OPUS.md` §§1–3, `MDS_QUOTIENTEN_KOPPLUNG_DOT.md` §2 und `GEGENLESE_HALL_KOPPLUNG_HELIUM.md` (einschließlich der Vorzeichenkorrektur in H2). Prüfsummen im ZIP. Nr. 410/411 sind übernommen; der hier entwickelte Achsenpreis und die neuen Rechneraussagen sind nicht fremd gegengelesen.

## Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Drei Normalformen eines regulären Teilträgers einer Hall-Spreizung bei zwei markierten Achsen: homogen, affin bzw. reziprok-affin, feste irreduzible Charakteristik | hergeleitet | alle ungeraden Primzahlen, beide Achsen beliebige Komponenten der Hall-Spreizung |
| **Lemma C₁:** homogener Träger gegen affin/reziprok-affinen Träger, bei irreduziblem spurfreien D | hergeleitet | höchstens (p+1)²/2 gemeinsame Indizes; keine Annahme verschiedener D für diese Schranke nötig |
| Exakte endliche Verschärfung von C₁: **höchstens 11 bei p=5, 23 bei p=7** | nachgerechnet, vollständige Parameteraufzählung und Matching/Oberzertifikate | sämtliche solchen normierten Trägerpaare, nicht nur zufällige Beispiele |
| **Lemma C₂:** Träger mit beiden Achsen abgeleitet gegen einen Träger mit mindestens einer Achse im regulären Ursprung | hergeleitet | höchstens p+1 gemeinsame Indizes, allein durch Determinantenstufen; auch ohne Spur-null |
| Ein allgemeiner C-artiger kleiner Preis für zwei beliebige gebrochen-lineare Träger ist **falsch** | hergeleitet; exakte Gegenproben p=5,7 | beide doppelt abgeleitete Träger: p²−p verschiedene A,B,D; gleich markierte affine Paare: p²−2p. Sie erfüllen Hall-H, aber nicht die geerbte Dreierbedingung. |
| **p=7: alle drei Varianten „je eine abgeleitete Achse“ negativ**; ebenso **beide doppelt abgeleitete Träger negativ** | nachgerechnet; vollständige Suche mit DD (keine CAP) | notwendige Bedingungen auf dem gemeinsamen regulären Teil der beiden Nachbarquotienten; dd und dh |
| **Bedingter Hall-Ausschluss bei Ordnung 49:** Zwei gleichzeitig desarguessche/Hall-Nachbarquotienten sind jetzt in jeder ihrer Achsenlagen unmöglich | hergeleitet aus den vollständigen Rechnungen und C, C₁, C₂ | ursprünglicher Hall-Quotient vom Typ dd/dh, jedes sichtbare spurfreie Baer-Paar; ohne Rang 1 |
| Allgemeiner Hall-Ausschluss ohne Annahme über Nachbarquotienten | offen | insbesondere nicht-Hall-Translationsebenen; bei p≥11 auch zwei einseitig bzw. zwei doppelt abgeleitete Hall-Träger |

**Kern:** Man sollte nicht versuchen, alle gebrochen-linearen Träger in die Homogenität von Lemma C zu zwingen. Die beiden abgeleiteten Achsen geben stattdessen eine feste Determinante; bei einer abgeleiteten Achse liefert die gemeinsame Spur-/Normrechnung einen neuen Matching-Preis. Wo beide Träger „gleich stark“ abgeleitet sind, gibt es sogar nahezu vollzählige algebraische Gegenbeispiele zum bloßen Hall-H-Schluss. Genau dort braucht man die tatsächliche Dreierbedingung (DD). Für p=7 ist ihr vollständiger Test auf den verbliebenen Trägerlagen gelungen.

## 1. Teilfrage 1: Die drei wirklichen Trägerformen

### 1.1 Gemeinsames Diagramm

**Übernommen.** p ungerade prim, p≥5, q=p², Kodehypothese wie zuvor. Der ursprüngliche Hall-Quotient habe h=0 oder 1 verborgene geerbte Klassen (dd bzw. dh). Im sichtbaren geerbten Satz M gilt |M|=p²−p−h. Wir bearbeiten nicht den Rang-1-Fall hh von Opus.

Fixiere ein sichtbares spurfreies Baer-Paar β₀,β₁. Die Konstruktion aus dem Drittquotientenbericht §2.1 liefert die wirklich gleichzeitig gekoppelten Graphfamilien (Zeilenkonvention)

```
B_m = A_m D_m,    tr D_m=0,    det D_m=ρ=−1/n,
D_m²=μ I,         μ=1/n=−ρ ist ein Nichtquadrat.
```

A_m, B_m, D_m sind nichtsingulär, in jeder Folge verschieden und haben paarweise nichtsinguläre Differenzen. Der ursprüngliche D-Satz ist die ganze Konjugationsklasse der spurfreien Matrizen mit Determinante ρ, eingeschränkt auf die sichtbaren m. In Z_{XYβ₀} und Z_{XYβ₁} sind die markierten Achsen jeweils der W-Anteil und der andere Baer-Anker. Es ist nicht erforderlich, die benachbarten eingebetteten Körper zu identifizieren. Wir benutzen den gemeinsamen Rohparameter der einen Familie N_XY, nicht unabhängig gewählte Familienparameter für A und B.

**Hergeleitet.** Der „gemeinsame Basiswechsel“ für die algebraische Untersuchung lautet A↦UAV, B↦UBV, D↦V⁻¹DV mit U,V∈GL₂(F_p). Er erhält die Spur, Determinante, Verschiedenheit, die Spread-Differenzen und die Dreierbedingung aus §3 unten. Eine nichtnullige gemeinsame Skalierung von B und D erhält die Dreierbedingung und ändert ρ um ein Quadrat; sie kann insbesondere ρ⁻¹ wieder auf ρ bringen. Dies rechtfertigt die Normierungen in den Rechneraufzählungen.

### 1.2 Trägerformen G₀, G₁, G₂

**Hergeleitet.** Betrachte einen regulären Spread S einer Hall-Spreizung H, aus dem H durch Ersetzen eines Regulus durch den Gegenregulus hervorgeht. Wir zählen d=0,1,2 der beiden ausgezeichneten Achsen, die in H abgeleitet sind (also nicht zu S gehören). Die Graphfamilie des regulären Teils, dessen Komponenten disjunkt zu den Achsen sind, hat folgende Gestalt, jeweils bis fester invertierbarer Links-/Rechtsfaktoren.

- **G₀ (beide Achsen geerbt):** A=a A₀ mit a in einem eingebetteten Körper K≅F_{p²}; Nichtnullwerte. Das ist der alte homogene Träger. Bei einem vollständig desarguesschen Nachbarquotienten gilt derselbe Typ.
- **G₁ (genau eine Achse abgeleitet):** entweder A=(a+C)A₀ oder A⁻¹=(a+C)A₀, mit a∈K und 0≠C∈Kτ, wobei τ die Frobeniusabbildung auf dem zweidimensionalen F_p-Raum K ist. Nur nichtsinguläre Werte sind zugelassen.
- **G₂ (beide Achsen abgeleitet):** A=U X V, wobei X alle Matrizen mit einer festen irreduziblen quadratischen charakteristischen Gleichung durchläuft. Insbesondere det A ist eine von der Beschriftung unabhängige Nichtnullkonstante. Hier sind nicht beide Achsen im regulären Ausgangsspread.

**Beweis.** G₀ ist die übliche Feldkoordinate, wenn beide Achsen reguläre Komponenten sind. Für G₁ wähle zunächst die geerbte Achse als den Graph-Fernraum. Die regulären Komponenten haben in dieser Karte Graphmatrizen eines affinen zweidimensionalen Matrixraums K+C, bis festen Basisfaktoren: man wählt eine reguläre Nullkomponente, dann wird zur tatsächlichen (nichtregulären) Nullkomponente geschert. Die Scherung addiert eine feste Matrix. In M₂(F_p)=K⊕Kτ zerlegt, kann deren K-Teil durch Umparametrisierung von a beseitigt werden. Der Kτ-Teil ist nicht null, sonst wäre die tatsächliche Nullkomponente regulär. Bei umgekehrter Achsenwahl erscheinen die inversen Graphmatrizen. Die Normformel für C=cτ lautet

```
det(a+cτ) = N_K(a)−N_K(c).                           (N)
```

Sie folgt unmittelbar in der Multiplikations-/Konjugationsbasis des quadratischen Körpers (oder durch Determinante der linearen Karte z↦az+c z^p). Daher gibt es genau p+1 singuläre a, nämlich N(a)=N(c), und p²−p−1 nichtsinguläre a.

Für G₂ genügt die Hall-Normalform: die beiden abgeleiteten Komponenten sind αF_p² und βF_p² für α,β∈F_{p²}*, λ=β/α∉F_p. Skaliere α=1 und schreibe λ²=tλ−d₀, d₀=N(λ)≠0. In den Achsenkoordinaten z=x+λy, x,y∈F_p², hat Multiplikation mit λ die Form (x,y)↦(−d₀y,x+ty). Eine reguläre Komponente ist invariant unter dieser Multiplikation. Ist sie Graph y=xX, ergibt sich

```
d₀ X²+t X+I=0.
```

Das normierte Polynom ist irreduzibel, weil λ∉F_p. Also hat X genau die charakteristische Gleichung mit Spur −t/d₀ und Determinante 1/d₀. Umgekehrt ist jeder Graph einer Matrix mit dieser Gleichung invariant unter der Feldmultiplikation und somit eine reguläre Komponente. Die verschiedenen geerbten Graphen bilden exakt diese Klasse; ihre Größe p²−p folgt auch aus der Zentralisatorgröße p²−1 in GL₂(F_p). Feste Basisänderungen auf den beiden Achsen multiplizieren die Determinante nur mit festen Nichtnullfaktoren. □

**Hergeleitet (Zusammenhang mit der gebrochen-linearen Familie).** In Zeilenkonvention ergibt eine allgemeine Blocktransformation der regulären Graphen (x,xM_a) die neue Graphmatrix (R+M_a S)⁻¹(P+M_a Q), sofern der Nenner invertierbar ist. In Spaltenkonvention steht der inverse Faktor auf der anderen Seite. Die drei obigen Normalformen erfassen genau die Hall-relevanten Fälle dieser gebrochen-linearen Umnormierung. Insbesondere ist G₂ keine affine oder homogene Matrixebene durch Verschieben einiger Punkte; der feste Determinantenwert entsteht geometrisch aus den beiden Achsen des Gegenregulus. Eine beliebige reguläre Teilspreizung mit zwei nichtregulären Achsen muss nicht aus einem Hall-Gegenregulus stammen. Für sie wird G₂ hier nicht behauptet.

### 1.3 Lemma C₁: homogen gegen affin

**Hergeleitet.** Seien K,L eingebettete quadratische Körper in M₂(F_p), A_i=a_i A₀, B_i=(b_i+C)B₀ mit a_i∈K*, b_i∈L, 0≠C=cτ∈Lτ, alle A_i und B_i invertierbar und innerhalb jeder Familie verschieden. Gelte tr(A_i⁻¹B_i)=0, det(A_i⁻¹B_i)=ρ, wobei −ρ ein Nichtquadrat ist. Dann gilt

```
                         #i ≤ (p+1)²/2.              (C₁)
```

Dieselbe Schranke gilt, wenn B_i⁻¹ anstelle von B_i der affine Träger ist. Die Verschiedenheit der D_i ist für C₁ nicht nötig; sie wird auch nicht im Beweis stillschweigend gebraucht.

**Beweis.** Setze Z=B₀A₀⁻¹. Fixiere eine der p+1 projektiven Richtungen in K und einen Vertreter a. Die zugehörigen A-Werte haben Form λa A₀ mit λ∈F_p*. Aus det(A⁻¹B)=ρ folgt mit k=ρ det(a)/det Z≠0

```
N_L(b) = N(c) + k λ².                                (1)
```

Zerlege X=Z adj(a)=ℓ+ℓ'τ in L⊕Lτ. Zyklische Invarianz der Spur, Linearität der Adjunkten und die Multiplikationsformel (cτ)(dτ)=c d̄ liefern aus der Spurzeile

```
Tr_L(ℓ b) = −s,    s=Tr_L(ℓ' c̄).
```

Der Faktor λ kürzt sich heraus; es bleibt eine feste affine Gerade für b pro projektiver A-Richtung. Schreibe ν=N_L(ℓ), C_N=N_L(c)≠0 und Δ=det X=det Z det(a)≠0.

Falls ℓ≠0, wähle θ∈L mit θ²=n_L einem Nichtquadrat, θ̄=−θ. Die Spurzeile hat genau die Lösungen ℓ b=−s/2+θ r mit r∈F_p. Einsetzen in (1) liefert

```
r² = u λ² + w,
u = −k ν/n_L ≠0,       w=(s²/4−C_N ν)/n_L.           (2)
```

**Der entartete Fall w=0.** Hier s²=4 C_N ν≠0. Da Δ=ν−N(ℓ'), gilt

```
4 C_N Δ = s² − 4 C_N N(ℓ') = (ℓ' c̄ − ℓ̄' c)².
```

Die rechte Seite ist wegen Δ≠0 ein Nichtquadrat in F_p (Differenz eines Feldwerts und seines Konjugierten). Bezeichnet χ den quadratischen Charakter, so ist χ(C_N Δ)=−1, χ(C_N ν)=1 und damit χ(Δν)=−1. Andererseits ist χ(u)=χ(Δν), weil −ρ/n_L ein Quadrat und det(a)/det Z bis Quadrat gleich Δ ist. Also ist u ein Nichtquadrat: (2) hat für λ≠0 keine Lösung. Gerade hier ist die irreduzible spurfreie D-Bedingung wesentlich. Ohne sie würde der degenerierte Fall möglicherweise alle λ zulassen.

**Der Fall w≠0.** Für einen Wert λ² gibt es genau zwei nichtnullige λ. Die Gleichung (2) hat entweder zwei verschiedene r (dann höchstens beide A-Werte gleichzeitig matchbar), ein r=0 (dann wegen der Injektivität der B-Werte höchstens einer der beiden A-Werte matchbar) oder keine Lösung. Verschiedene λ² liefern durch u≠0 verschiedene r². Somit ist die Höchstzahl tatsächlich gleichzeitig verwendbarer Indizes dieser Richtung höchstens

```
  (p−1 + Σ_{λ≠0} χ(uλ²+w))/2
    = (p−1−χ(u)−χ(w))/2 ≤ (p+1)/2.
```

Für die Identität der Charaktersumme: Σ_{x∈F_p}χ(x²+c)=−1 für c≠0, da y²−x²=c genau p−1 Lösungen hat (bijektiv zu nichtnulligen y−x und dem erzwungenen y+x). Skaliere mit u und ziehe λ=0 ab. Der Faktor 1/2 oben zählt insbesondere einen doppelt möglichen A-Wert und nur einen B-Wert am Nullradius korrekt. Einfaches Zählen der A-Werte mit nichtleerer Domäne wäre hier zu grob.

**Die Fälle ℓ=0.** Der lineare Operator a↦ℓ von K nach L hat Rang 0,1 oder 2. Bei Rang 2 tritt ℓ=0 bei keinem Projektivvertreter auf. Bei Rang 0 ist a↦ℓ' invertierbar (X=Z adj(a) hat keinen linearen Kern), also ist s=Tr(ℓ' c̄) eine nichtnullige lineare Form. Es bleibt höchstens eine A-Richtung, somit höchstens p−1 Indizes. Bei Rang 1 gibt es genau eine Ausnahme-A-Richtung mit ℓ=0. Verschwindet dort s nicht, entfällt sie. Verschwindet dort s, faktorisiert auch s durch die eindimensionale ℓ-Abbildung: auf allen anderen Richtungen ist dieselbe affine b-Gerade erzwungen. Dort höchstens p **verschiedene B-Werte**, in der Ausnahme höchstens p−1 verschiedene A-Werte. Die Schranke 2p−1≤(p+1)²/2 gilt. In den übrigen Fällen summiert man die obige Schranke (p+1)/2 über höchstens p+1 Richtungen. Damit (C₁). □

**Hergeleitet (reziproke Variante).** Bei reziprok-affinem B invertieren wir beide Folgen: A'_i=A_i⁻¹ liegt wieder auf einem homogenen Körperträger und B'_i=B_i⁻¹ auf dem affinen. A'⁻¹B'=A B⁻¹ ist konjugiert zu D⁻¹, daher spur-null und Determinante ρ⁻¹; −ρ⁻¹ ist gleichfalls ein Nichtquadrat. Die Verschiedenheit beider Folgen bleibt erhalten. D' muss dabei **nicht** verschieden bleiben; genau deshalb ist es wichtig, dass C₁ dies nicht verlangt. Diese Inversion wird nur für die analytische Schranke bzw. Matching-Schranke benutzt, nicht als ungeprüfte Übertragung der DD-Bedingung.

### 1.4 Lemma C₂: ein doppelt abgeleiteter Träger

**Hergeleitet.** Liegt eine der beiden gekoppelten Familien im Typ G₂ und die andere in G₀ oder G₁, so gilt

```
                         #i ≤ p+1.                  (C₂)
```

In G₂ ist det B (oder det A) fest. Da det B=ρ det A, ist auch die Determinante des anderen Trägers fest. Im homogenen Träger ist die Determinante eine feste Vielfache einer Feldnorm; jeder Nichtnull-Normwert hat genau p+1 Urbilder. In G₁ folgt aus (N) ebenfalls eine feste Normstufe. Ist diese Null, gibt es sogar nur ein Urbild. Die reziproke Fassung ändert die Determinante nur durch Inversion. Die Verschiedenheit der anderen Familie begrenzt daher die Zahl der Beschriftungen auf p+1. □

Anders als C₁ braucht C₂ keine Spurannahme. Für einen beliebigen sichtbaren Baer-Ankerpaar-Quotienten (also auch mit nichtspurfreier Skalarrelation) ist die Determinante der D-Matrizen konstant, wie aus G₂ des ursprünglichen Hall-Spreads folgt. Deshalb gilt derselbe Ausschluss C₂ dort ebenfalls. Dies ist ein Hinweis für spätere Kopplungen über mehr als zwei Baer-Anker.

### 1.5 Warum ein allgemeiner kleiner Preis falsch ist

**Hergeleitet, Gegenbeispiel G₂/G₂.** Sei D der ganze Satz der p²−p spurfreien Matrizen mit D²=μI (μ Nichtquadrat). Setze für festes λ∈F_p*

```
A_D = D+λ I,    B_D = μ I+λ D = A_D D.
```

Beide sind invertierbar, denn D besitzt keine F_p-Eigenwerte. Beide haben eine feste irreduzible charakteristische Gleichung: die Eigenwertdifferenzen sind 2√μ bzw. 2λ√μ. Mithin sind sie genau Träger des Typs G₂, wie in §1.2 charakterisiert. Ihr Quotient ist D, und die A-, B- und D-Folgen haben paarweise invertierbare Differenzen. Für zwei verschiedene spurfreie Matrizen D,E mit Quadrat μI könnte (D−E)v=0 bei v≠0 nur bedeuten, dass sie auch auf Dv übereinstimmen, wegen D²=E²; v,Dv bilden eine Basis. Dann D=E, Widerspruch. Das bestätigt auch die Spread-Differenzbedingung. Trotzdem existieren **alle p²−p** Indizes gleichzeitig. Keine C-artige O(p)-Schranke aus Hall-H, Spur, Determinante und Spread-Differenzen allein kann auf G₂/G₂ ausgedehnt werden.

Diese Konstruktion ist **kein** HK-Modell: B_D ist affin-lineare Funktion von D. Für jedes u sind die geerbten Geraden y=uB_D−xD am Punkt x=λu, y=μu alle konkurrent. Gerade die geerbte Dreierbedingung DD fällt aus.

**Hergeleitet, Gegenbeispiel G₁/G₁ mit gleich markierter ferner Achse.** Schreibe K=F_{p²}, n wie zuvor, μ=1/n. Wähle c∈K*, j∈K* mit N(j)=μ; setze J=jτ, so J²=μI, tr J=0. Über alle a∈K mit N(a)≠N(c) verwende

```
A_a = a+cτ,       B_a=J A_a,
D_a=A_a⁻¹ J A_a.
```

A und B sind tatsächlich affine reguläre Graphfamilien mit einer abgeleiteten Nullachse und einer geerbten Fernachse. Denn der affine reguläre Spread (alle Graphen a+C und der Fernraum) enthält die Nullachse nicht; sie trifft p+1 seiner Komponenten (die singulären a). Diese Komponenten sind ein Regulus: in der regulären F_{p²}-Koordinate ist die nichtreguläre Nullachse eine F_p-Ebene mit zwei F_{p²}-unabhängigen Basisvektoren, also wird sie durch eine F_{p²}-lineare Koordinatenänderung zur Baer-Ebene F_p². Die p+1 von ihr getroffenen Komponenten sind dort gerade die regulären Richtungen der F_p-Untergeraden. Nach Derivation ist die Nullachse im Gegenregulus, und der Fernraum bleibt erhalten, weil er die Nullachse nicht trifft. Dasselbe gilt für B, durch die feste invertierbare Transformation J. Beide Folgen haben paarweise invertierbare Differenzen.

Zwei D-Werte sind gleich genau dann, wenn A_{a'}A_a⁻¹ in F_p[J]* liegt. Schreibe A_{a'}=(r+sJ)A_a mit r,s∈F_p. Vergleich der τ-Komponente liefert

```
(1−r)c = s j ā.
```

Außerhalb der F_p-Geraden j ā/c∈F_p erzwingt diese Gleichung r=1,s=0, also a'=a. Auf jener Geraden gibt es p Werte a, und kein solcher Wert hat N(a)=N(c): für a=t c̄/j̄ wäre N(a)/N(c)=t²/μ≠1. Alle p Werte sind hinsichtlich D gleichwertig: r=1−s t und Variation von s ergibt a'=a+s(j c̄−t a), wobei j c̄−t a≠0 wegen μ≠t². Sie durchläuft genau die ganze Gerade. Die p+1 singulären Werte a liegen daher außerhalb der Geraden. Insgesamt bleiben nach Auswahl eines Vertreters auf der Geraden **p²−2p** verschiedene D, zugleich mit paarweise verschiedenen A und B und allen nötigen invertierbaren Differenzen.

Auch diese Konstruktion liefert für p≥5 mehr als 2(p+1) Indizes, und ist für einen großen gemeinsamen Teil eines Hall-Paars (mit bis zu 2p abgeleiteten Ausnahmen) zu lang, um durch eine kleine C-Schranke allgemein ausgeschlossen zu werden. Die DD-Gegenprobe zeigt unten, dass sie diese zusätzliche Bedingung im Allgemeinen nicht erfüllt. Sie widerlegt keine MDS-Vermutung.

## 2. Teilfrage 2: Der verbesserte Hall-Ausschluss

### 2.1 Der gemeinsame reguläre Teil

**Hergeleitet.** Für einen regulären Nachbarspread (R) liegen alle sichtbaren geerbten Originalklassen auf seinem homogenen Graphträger, also b=0. Für einen Hall-Nachbarspread H_d (d ist die Zahl seiner abgeleiteten markierten Achsen) gibt es p+1 abgeleitete Komponenten, von denen d bereits markierte Achsen sind und damit keinem der geerbten Originalindizes entsprechen. In der für uns interessanten Liste A_m bzw. B_m können also höchstens

```
                b(H_d) = p+1−d                      (3)
```

Werte außerhalb seines regulären Trägers liegen. Diese Verschärfung gegenüber dem alten pauschalen b≤p+1 zählt lediglich die beiden ausgezeichneten Achsen mit. Der gemeinsame Teil der beiden Träger hat mindestens |M|−b₀−b₁ Indizes; alle Spur-/Determinantenbedingungen und die geerbte Dreierbedingung bleiben auf ihm erhalten.

Setzt man auf diesen gemeinsamen Teil C, C₁ bzw. C₂ an, folgt die nachstehende Übersicht. Hier „p≥…“ bezeichnet die ungeraden Primzahlen im Geltungsbereich; p=5 hat daneben bereits Opus' ganzen T25-Ausschluss. Die numerische Spalte kommt aus §3, nicht aus einer asymptotischen Abschätzung.

| Paar der Nachbarquotienten | b₀+b₁ höchstens | allgemeine Schranke des gemeinsamen Teils | dd/dh ausgeschlossen durch diese Trägerroute |
|---|---:|---:|---|
| R,R | 0 | 2(p+1) (C) | p≥5 |
| R,H₀ | p+1 | 2(p+1) (C) | p≥5 |
| R,H₁ | p | (p+1)²/2 (C₁) | p≥7 analytisch; p=5 exakter Matching-Test |
| R,H₂ | p−1 | p+1 (C₂) | p≥5 |
| H₀,H₀ | 2p+2 | 2(p+1) (C) | p≥7 |
| H₀,H₁ | 2p+1 | (p+1)²/2 (C₁) | p≥11 analytisch; auch p=7 exakter Matching-Test |
| H₀,H₂ | 2p | p+1 (C₂) | p≥5 |
| H₁,H₁ | 2p | keine kleine allgemeine Schranke aus Hall-H allein | p=7 mit DD (alle Achsenrollen, §3.3) |
| H₁,H₂ | 2p−1 | p+1 (C₂) | p≥5 |
| H₂,H₂ | 2p−2 | Gegenbeispiel mit p²−p | p=7 mit DD (§3.4) |

Die Zahlen folgen jeweils aus p²−p−h−b₀−b₁ > Schranke (h∈{0,1}). Zum Beispiel bei p=7 und H₀,H₁ liegt der gemeinsame Teil bei 27 bzw. 26 Indizes, die exakte Schranke aus §3.2 ist 23. Bei p=5 und R,H₁ sind 15 bzw. 14 nötig, Schranke 11. Die p=5-Lücken in der Tabelle sind nicht als neue p=5-Offenheitsaussagen zu verstehen; T25 ist separat vollständig.

**Hergeleitet.** Für p=7 decken die drei zusätzlich vollständig gerechneten H₁/H₁-Rollen und der H₂/H₂-Test damit **alle** Kombinationen ab, in denen beide Nachbarquotienten desarguessch oder Hall sind. In der ursprünglichen Hall-Spreizung gibt es bei p=7 vier disjunkte spurfreie Baer-Paare; nur 2−h dieser Paare können durch verborgene abgeleitete Komponenten verloren gehen. Also muss ein hypothetischer ursprünglicher Hall-Quotient bei jeder betrachteten Familie N_XY mindestens 2+h *verschiedene* benachbarte Quotienten besitzen, die weder Hall noch desarguessch sind. Denn jedes der mindestens 2+h sichtbaren disjunkten Paare verlangt wenigstens einen solchen Nachbarn. Keine Annahme, dass sämtliche Translationsebenen der Ordnung 49 Hall oder desarguessch seien.

**Offene Grenze:** Die beiden Nachbarquotienten sind im allgemeinen Fall beliebige Translationsebenen. Die bisherige Kopplung erzwingt weder deren Hall-Typ noch einen großen regulären Träger einer der drei Formen. Selbst wenn alle Nachbarn Hall wären, bleiben für p≥11 in der Tabelle H₁/H₁ und H₂/H₂ ohne gleichmäßigen DD-Ausschluss. Deshalb folgt hier kein allgemeiner Satz R1 ohne Rang 1.

## 3. Teilfrage 3: vollständige algebraische Tests für p = 5, 7

### 3.1 Normierung und notwendiger DD-Filter

**Hergeleitet.** Für die Rechnungen werden alle Matrizen über F_p durch vier Basis-p-Ziffern dargestellt. Die Determinante wird immer in F_p gerechnet. Die zulässigen spurfreien D haben die feste irreduzible Gleichung D²=−ρI. Verschiedene D haben daher invertierbare Differenzen (vgl. §1.5). Eine echte gemeinsame geerbte Teilmenge erfüllt zusätzlich die Dreierbedingung aus H1 (I): Für verschiedene i,j,k sind alle drei affinen geerbten Geraden für jeden äußeren Parameter u≠0 nicht konkurrent. In den Koordinaten von Hall-H lauten ihre Gleichungen y+xD_i=uB_i. Eliminiere x aus dem ersten und zweiten Paar:

```
det(B_k−B_i − (B_j−B_i)(D_j−D_i)⁻¹(D_k−D_i)) ≠ 0.    (DD)
```

Äquivalent ist der 6×6-Block mit Zeilenblöcken (D_i,D_j,D_k), (I,I,I), (−B_i,−B_j,−B_k) invertierbar. Denn die Gleichungen sind ein lineares System in den drei zweidimensionalen Zeilenvariablen x,y,u, bei u=0 haben zwei verschiedene D bereits nur die Nulllösung. DD beschränkt sämtliche Dreier derselben Auswahl, nicht nur aufeinanderfolgende Indizes. Es wird nicht angenommen, dass DD allein zur vollständigen MDS-Erweiterung genügt.

### 3.2 Volltest für C₁, C₂ und Normalformen

**Hergeleitet.** Für C₁ kann aA₀ mittels gemeinsamen Basiswechsels auf den ersten eingebetteten Körper K normiert werden. Alle K-Einbettungen sind konjugiert: eine Basis aus einem Vektor v und dessen Bild unter einem irreduziblen Generator stellt jede Einbettung als denselben quadratischen Körper dar. Dann ist B=(b+C)Z, mit L beliebiger eingebetteter Körper, C nichtnull im zu L antikommutierenden Zweierraum und Z invertierbar. Der Skalierungsfaktor von Z kann in b und C absorbiert werden, daher genügt es, Z projektiv zu wählen. Es werden sämtliche L erzeugt, indem alle irreduziblen 2×2-Matrizen durchlaufen und ihre linearen Körperräume dedupliziert werden. Es bleiben p(p−1)/2 Körper, p(p²−1) projektive Z und p²−1 mögliche antikommutierende Verschiebungen C. Die reziproke C₁-Variante ist über gemeinsame Inversion und Skalierung (wie im Beweis, ohne DD) dieselbe Matchingaufgabe.

**Nachgerechnet.** Der bipartite Graph hat die tatsächlich möglichen A- und B-Matrizen als Knoten; ein Paar ist eine Kante genau wenn det(B)=ρ det(A) und tr(A⁻¹B)=0. Eine zulässige Folge verwendet ein Matching. Für jeden einzelnen Graphen ermittelt `mixed.cpp` ein maximales Matching per augmentierendem Weg und erstellt unabhängig aus dem alternierenden Erreichbarkeitsraum die obere Deckung der Kanten: nicht erreichte A-Knoten plus erreichte B-Knoten. Der Prüfer fordert, dass jede Kante getroffen ist und die Deckungsgröße exakt der Matchinggröße entspricht. Daher ist das jeweilige Maximum hier nicht nur ein gefundener unterer Zeuge; es ist ein exakter oberer Matchingwert. D-Verschiedenheit wird dabei bewusst noch entspannt. Vollständige Ergebnisse:

| p | eingebettete L | projektive Z | Verschiebungen | Einstellungen (Matching+obere Deckung) | maximales Matching | Maximum bloß möglicher A-Werte |
|---:|---:|---:|---:|---:|---:|---:|
|5|10|120|24|28.800|**11**|20|
|7|21|336|48|338.688|**23**|34|

Zum Vergleich: C₁ liefert 18 bzw. 32. Die unterschiedlichen Maximalwerte möglicher A und gleichzeitig matchbarer A/B machen sichtbar, warum ein reiner Einzelfaser-Existenztest die neue Schranke verfehlt. Vollständige Histogramme im ZIP.

**Nachgerechnet.** `check_fraction.py` enumeriert unabhängig die tatsächlichen Graphmatrizen aller irreduziblen charakteristischen Gleichungen mit beiden Achsen abgeleitet (10 bzw. 21 Gleichungen). Ihre vollständigen Graphmengen werden gegen alle p⁴ Matrizen mit verlangter Spur/Determinante verglichen; stets exakt p²−p Werte. Für alle 24 bzw. 48 antikommutierenden Verschiebungen werden sämtliche Determinantenstufen im affinen und reziprok-affinen Träger geprüft, stets höchstens p+1 Werte je Nichtnullstufe. Die beiden Gegenbeispiele aus §1.5 liefern:

| p | beide doppelt abgeleitet | je eine abgeleitet, gleich markiert | von den letzteren verworfene DD-Dreier |
|---:|---:|---:|---:|
|5|20 (alle Dreier DD-negativ)|15|40 von 455|
|7|42 (alle Dreier DD-negativ)|35|224 von 6.545|

Sämtliche dieser DD-Vergleiche sind zusätzlich unabhängig durch direkten 6×6-Blockrang gerechnet, einschließlich aller Dreier des ersten Gegenbeispiels. Damit wird nicht nur ein zu strenger hypothetischer Trägerpreis, sondern auch die zusätzliche nötige DD-Bedingung konkret getestet.

### 3.3 Ordnung 49: beide Nachbarquotienten mit je einer abgeleiteten Achse

**Hergeleitet.** Es gibt drei Varianten nach den Rollen der ausgezeichneten Achsen: beide affin, beide reziprok-affin, oder affin gegen reziprok-affin. Für jede werden die tatsächlich möglichen Kanten A,B,D gespeichert, nicht nur das Paar A/B.

Die erste affine Familie wird auf A=a+C₀ normiert, mit einem einzigen festen nichtnulligen C₀ aus dem antikommutierenden Zweierraum des ersten Körpers K. Denn nach Wahl des Körpers und Wegnehmen des rechten Rahmenfaktors kann ein gemeinsamer invertierbarer linker K-Faktor jede Verschiebung cτ auf das gewählte C₀ bringen; der affine K-Anteil bleibt ganz K. Die zweite Familie (in der reziproken Variante ihre Inverse) ist (b+C)Z, mit sämtlichen 338.688 Einstellungen wie oben bei p=7. Bei zwei reziproken Familien normieren wir ihre Inversen P=A⁻¹,Q=B⁻¹; die tatsächliche Gleichung wird dennoch mit D=P Q⁻¹, B=Q⁻¹ geprüft. Es wird also **nicht** einfach DD auf die invertierten Graphwerte übertragen. Bei entgegengesetzten Rollen normieren wir, nötigenfalls nach Vertauschen der beiden Baer-Achsen, A=a+C₀ und B⁻¹=(b+C)Z; det(A)det(B⁻¹)=ρ⁻¹. Die Vertauschung der Baer-Achsen kehrt D um, und die geometrische DD-Bedingung bleibt dieselbe (mit vertauschten x,y). Die Wiederwahl von ρ mittels Skalierung ist zulässig.

**Nachgerechnet.** Im entgegengesetzten Fall ist das maximale A/B-Matching über alle Einstellungen 32 (bei p=5: 15). Selbst die Minima der drei separaten A/B-, A/D-, B/D-Matchingzahlen geben bei p=7 noch 32. Bloße paarweise Injektivität und Spur/Determinante reichen daher nicht zum Ausschluss von 27 Indizes. Der DD-Test ist hier wirklich nötig.

**Hergeleitet.** Im gemeinsamen geerbten Teil der beiden H₁-Spreads liegen nach (3) mindestens 42−2·7=28 Indizes bei dd bzw. 41−2·7=27 bei dh. Es genügt, 27 gleichzeitige Kanten auszuschließen. Die Vorfilter sind drei unabhängige Matching-Obergrenzen entlang A/B, A/D und B/D. Nur wenn alle ≥27 sind, erfolgt die vollständige Auswahl. In einem Suchknoten müssen alle gewählten Kanten verschieden in den drei Koordinaten sein. Wählt man eine weitere Kante, wird sie mit allen bisherigen Paaren auf DD geprüft; die Kandidatenliste wird um alle so inkompatiblen Fortsetzungen reduziert. Als Verzweigungsvariablen dienen die A-Gruppen mit kleinster aktuell nichtleerer Kantenmenge: entweder genau eine ihrer möglichen Kanten, oder (wenn genügend A-Gruppen übrig sind) keine. Dadurch ist jede mögliche Auswahl erfasst. Eine Obergrenze ist jeweils die Zahl noch verfügbarer verschiedener A-, B-, D-Werte. Die Knotenlimits und gegebenenfalls zu große Kantenzahlen werden strikt als CAP behalten.

**Nachgerechnet.** Alle 338.688 normierten Einstellungen je Variante sind vollständig entschieden, mit folgenden Suchzahlen (nur die nach den drei Matching-Obergrenzen noch möglichen Einstellungen treten in den tatsächlichen DD-Baum ein):

| H₁/H₁-Rolle | DD-Bäume | besuchte Knoten | maximale Kantenzahl | CAP | Treffer mit 27 |
|---|---:|---:|---:|---:|---:|
| affin/reziprok |944|37.280|64|0|0|
| affin/affin |848|4.951.104|81|0|0|
| reziprok/reziprok |848|940.688|81|0|0|

Die Knotenbegrenzung 5 Mio. je Einzelbaum führt nirgends zu CAP. Damit sind sämtliche H₁/H₁-Rollen bei Ordnung 49 für dd/dh ausgeschlossen, auch wenn beide Nachbarquotienten Hall an nichtregulären Achsen markiert sind. Dies ist eine neue **bedingte** p=7-Aussage, keine Klassifikation aller Translationsebenen.

### 3.4 Ordnung 49: beide Nachbarquotienten mit je zwei abgeleiteten Achsen

**Hergeleitet.** Hier liegen A und B auf den Klassen aus G₂. Mittels gemeinsamen Basiswechsels kann A exakt auf die Menge ℂ(s_A,d_A) der Matrizen mit Spur s_A und Determinante d_A, irreduzible Charakteristik, gebracht werden. Durch eine gemeinsame skalare Änderung von A,B kann bei s_A≠0 die Spur 1 festgelegt werden; bei s_A=0 sind alle erlaubten Determinanten bis Quadrat äquivalent, da −d_A ein Nichtquadrat ist. Bei p=7 bleiben genau vier (s_A,d_A)-Typen (0,1),(1,3),(1,4),(1,6). Der zweite Träger hat Form ℂ(s_B,d_B) Z: in PℂQ lässt sich P durch die Konjugationsinvarianz von ℂ nach rechts ziehen. det B=ρ det A legt d_B=ρ d_A/det Z fest; s_B läuft durch die irreduziblen Möglichkeiten.

Nochmals kann Z projektiv und jetzt zusätzlich bis simultaner Konjugation normiert werden. Denn die A-Klasse ist unter allen GL₂-Konjugationen invariant; die gleichzeitige Konjugation beider Familien ersetzt Z durch ein konjugiertes Z, die skalare Z-Abweichung wird in s_B,d_B aufgenommen. Es gibt bei p=7 genau neun projektive Konjugationsbahnen von Z. Der unabhängige Python-Prüfer bildet sie durch alle GL₂-Basiswechsel nach, mit Orbitgrößen 1,21,28,42,42,42,48,56,56 (Summe 336). Daraus ergeben sich 126 Einstellungen statt 4.704 vor der letzten Symmetrie. Alle Spuren und Determinanten des normierten B werden tatsächlich geprüft.

**Hergeleitet.** In dd bzw. dh ist der gemeinsame Teil mindestens 42−2·6=30 bzw. 41−2·6=29. Zielgröße 29. Der bloße Hall-H-Test kann hier wie im Gegenbeispiel §1.5 alle 42 zulassen. Ein erster DD-Baumvergleich mit 500.000 Knoten je Einstellung ließ 21 CAP; daraus wurde **kein** Ausschluss gezogen. Der vollständige zweite Algorithmus `doubleDD-clique.cpp` verwendet eine andere endliche Suchform:

- Vorfilter wieder die drei echten Matching-Obergrenzen.
- Der Zentralisator von Z (als projektive GL₂-Gruppe) konjugiert A und B gemeinsam; er erhält die beiden tatsächlichen Träger, D und DD. Um eine Auswahl der Zielgröße zu erfassen, genügt es, eine erste Kante je solcher Kantenbahn festzuhalten: jede mögliche Auswahl enthält mindestens eine Kante, die sich mit ihrer ganzen Auswahl auf ihren Vertreter konjugieren lässt. Alle Bahnen sind durch direkte Aufzählung sämtlicher Zentralisatorelemente erzeugt; kein nur vermuteter Stabilisator.
- Für eine festgehaltene erste Kante i bilden die übrigen zulässigen Kanten einen Graphen. Zwei davon sind benachbart genau wenn i,j,k drei verschiedene A-, B-, D-Werte haben und das wirkliche DD-Kriterium erfüllen. Jede notwendige Restmenge ist deshalb eine Clique in diesem Graphen. Eine gierige Färbung in unabhängige Klassen ist eine obere Cliquengrenze (nicht ein behauptetes Minimum). Bei Auswahl einer Kante wird zusätzlich DD mit sämtlichen bereits ausgewählten Kanten geprüft.
- Der vollständige Cliquenbaum behandelt die Knoten rückwärts nach Farbnummern; die Farbnummer begrenzt die Cliquengröße des noch offenen Präfixes. Jede Auslassung ist entweder diese obere Grenze oder eine echte Paar-/Tripelunverträglichkeit. Bei Erreichen der Suchgrenze von zwei Mio. Knoten pro Einstellung würde CAP geschrieben.

**Nachgerechnet.**

| Stufe | Anzahl |
|---|---:|
| Standardisierte A-Charakteristiktypen |4|
| Projektive Z-Konjugationsklassen |9|
| Vollständige Einstellungen |126|
| Nach Matching-Obergrenzen zu prüfende DD-Bäume |112|
| Besuchte Cliquenknoten |31.686.963|
| Größte Kantenzahl |372|
| CAP |**0**|
| Treffer mit 29 |**0**|

Das neue Cliquenregister enthält je Einstellung die genaue Signatur, Zahl erreichter Kantenbahnen, gierige Farbgrenze und Knotenzahl. Alle 21 vorherigen CAP sind durch den vollständigen Lauf ersetzt. Es wird keine Suchgrenze als Ausschluss benutzt. Damit ist H₂/H₂ bei Ordnung 49 für dd/dh negativ. Dies und §3.3 ergeben zusammen die letzte p=7-Tabellenspalte aus §2.

### 3.5 Unabhängige Kontrollen, lokales Gegenbeispiel

**Nachgerechnet.** Die DD-Blockrangkontrolle in `check_fraction.py` benutzt ein unabhängiges 6×6-Gaußverfahren. In `clique_control.cpp` werden je p=5,7 in wirklichen algebraischen Kantenmengen 100 kleine unabhängige Teilmengen gezogen; für Zielgrößen 3 bis 6 wird der Cliquenalgorithmus mit einer vollständigen direkten Teilmengensuche verglichen, welche alle Dreier als Blockmatrizen rangprüft. Alle 200 Entscheidungen stimmen:

| p | positive | negative | unabhängige 6×6/DD-Vergleiche |
|---:|---:|---:|---:|
|5|83|17|14.628|
|7|98|2|18.028|

Die kleinen positiven Kontrollen sind wichtig: der Cliquenprüfer erklärt nicht einfach jede Kantenkonfiguration für negativ.

**Nachgerechnet.** Das echte lokale Rang-2-Gegenbeispiel aus dem Drittquotientenbericht §3.1 wird für p=5,7 durch `local.py` unabhängig von allen C++-Trägersuchen nochmals konstruiert. Geprüft sind sämtliche 462 bzw. 1.287 Fünferblöcke des Codes der Länge p+6 sowie die Rang-1-Definition für alle β₀-wertigen Schnitttranslationen in allen drei Familien. Die drei Rang-1-Flags sind stets falsch. Zudem liegen die dortigen A-Familien ganz in K und die B-Familien ganz in K D₀, genau p+1 Indizes in beiden homogenen Trägern. Dies respektiert den alten Preis C; die neue Tabelle beansprucht keinen Ausschluss dieser kurzen Codes. Sie benutzt ausdrücklich den vollen geerbten Klassenumfang abzüglich höchstens zweier Hall-Ausnahmebudgets.

## Was sich ergibt

1. **Hergeleitet:** Die fehlende Homogenität lässt sich für einseitig abgeleitete Träger durch eine affine Spur-/Norm-Matchingrechnung und für doppelt abgeleitete Träger durch die konstante Determinante ersetzen. C₁ und C₂ liefern neue p-unabhängige Teilausschlüsse, insbesondere H₀/H₁ und H₀/H₂ oder H₁/H₂. Numerische Matchingwerte sind wesentlich kleiner als die bloßen Punktdomänen.
2. **Hergeleitet/nachgerechnet:** Bei Ordnung 49 muss nun jedes sichtbare spurfreie Baer-Paar eines ursprünglichen Hall-Quotienten dd/dh mindestens einen nicht-Hall-, nichtdesarguesschen Nachbarquotienten haben. Es genügt nicht mehr, sich mit einer anderen Markierung einer weiteren Hall-Ebene zu retten. Die Rechneraussage dafür ist vollständig ohne CAP; ihre mathematischen Eingänge bedürfen der Gegenlesung.
3. **Vermutet (kein Eingang):** Der nächste allgemeine Hebel ist eine gleichmäßige DD-Schranke für die beiden gleichartigen Träger H₁/H₁ bzw. H₂/H₂ oder ein Satz, der nicht-Hall-Nachbarspreads aus der großen gemeinsam markierten geerbten Menge beschränkt. Die Gegenbeispiele §1.5 zeigen eine genaue Grenze: Allein die gebrochen-lineare Trägerform, Hall-H, die Spur- und Determinantenvorgaben und selbst paarweise invertierbare Differenzen reichen nicht. Eine weitere grundsätzliche Tangentenrechnung ohne diesen Dreier-/Mehrquotientenpreis wäre kein Ersatz.

## Reproduktion

Das ZIP enthält C++17-Quellcode (GNU-kompatibler Compiler), Python 3 Standardbibliothek, POSIX-`run.sh`, vollständige Referenzausgaben und die Prüfsummen der gelesenen Repo-Eingänge. Es werden höchstens zwei rechnende Prozesse parallel gestartet. Die eingegebenen Matrizenfamilien sind direkt aus F_p erzeugt, keine fremde Suchliste; nur für die explizite Kontrolle des kurzen Codes wird die eigene frühere Konstruktion verwendet. Der vollständige Knotenbaum bei Ordnung 49 arbeitet nur auf dem DD-Trägertest, nicht auf den übrigen Hall-Ebenen; kein neues hh-Rang-1-Experiment. Keine Aussage über die Priorität der neuen Schranken, keine Änderung am Repo.


**Nachgerechnet (Laufvermerk):** Der vollständige frische Replay `PYTHONSAFEPATH=1 sh run.sh` endete nach 1 min 16,518 s Realzeit mit Rückgabecode 0. Sämtliche Referenzausgaben waren byteidentisch, einschließlich der 112 vollständigen DD-Bäume für H₂/H₂ und der 200 direkten Kontrollentscheidungen. Die einzige Compilerwarnung betrifft den umbenannten, im Kontrollprogramm nicht aufgerufenen alten main-Wrapper. Kein CAP im abschließenden Test.
