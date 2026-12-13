# Gegenlese Z-T robust — ChatGPT

| Aussage | Urteil | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| Lemma T | richtig | B (Handbeweis, unabhängige Gegenlese) | §2.2 |
| Satz P einschließlich Klassenform | richtig | B | §2.3 |
| Satz R | richtig; Parameterbereich explizit machen | B | §2.4 |
| Korollar R5 | richtig unter der angegebenen reellen Wurzelbedingung | B | §2.5 |
| KV-L periodisch-linear, Rang ≤ 6, C₁ < 2 | richtig, bedingte Modellklasse | B | §2.6 |
| Prüffamilie | richtig für die gesamte beschränkte Ausreißermenge | B | §2.6 |
| Rang 7, kleine Konstanten | richtig; sämtliche sechs Dezimalgrenzen exakt bestätigt | B + exakte Rechnung | §2.7 |
| Schichtform | richtig mit denselben h-Voraussetzungen wie R | B | §2.8 |
| Satz FL, erste Ungleichung | richtig mit trivialem Fall N₀ ≤ qε vor der Division | B | §2.9 Schritte 1–5 |
| Satz FL, endliche Fensterform und Bogen-Ausschluss | **reparierbar; ohne Vorzeichenbedingung falsch**; explizites Gegenbeispiel | B nach Reparatur + exakte Rechnung | §2.9, zweite Form und Bogen-Fall |
| Qvists Bogenaussage | richtig | Literatur, Lemma 4.3 in Bariffi et al. | §2.9 |
| Lemma U | richtig; Einordnung von Bedingung 2/4 präzisieren | B | §2.10 |
| §3 | Skizze/offen; keine Abnahme | – | §3 |

**Gesamturteil:** Die neue robuste Paarebenen-Methode trägt. Die asymptotische Schranke u ≥ (2−o(1))A/q in Rang 4–6 für jedes feste C₀ und C ist bewiesen. Kein unheilbarer Fehler; Abbruchregel greift nicht. Satz FL hat einen echten, aber lokal reparierbaren Vorzeichenfehler. Die asymptotische Bogen-Folgerung bleibt intakt. Keine Aussage über beliebige KV-L-Konfigurationen.

## 0. Lesestand und Verfahren

Repo `Justus42/covering-arrays-theory`, Zweig `main`, Commit [`c73a85129a5d9703d7c41239dd2b74a550de465b`](https://github.com/Justus42/covering-arrays-theory/commit/c73a85129a5d9703d7c41239dd2b74a550de465b). Der Auftrag nennt intern `claude/zt-robust`, die ausdrückliche Nutzeranweisung nennt `main`; ich habe ausschließlich den fixierten main-Stand gelesen. Keine Änderung am Repo.

Lesebasis (alle Pfade relativ zu diesem Commit):
- [AUFTRAG_CHATGPT_GEGENLESE_ROBUST.md](https://github.com/Justus42/covering-arrays-theory/blob/c73a85129a5d9703d7c41239dd2b74a550de465b/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_ROBUST.md)
- [R3_TQ_ZT_ROBUST_CLAUDECODE.md](https://github.com/Justus42/covering-arrays-theory/blob/c73a85129a5d9703d7c41239dd2b74a550de465b/docs/fernziel/claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md), Prüfgegenstand.
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md` §4.2; `docs/fernziel/R3_TQ_GEGENLESE_FTR_CHATGPT.md` (insbesondere §3); `docs/fernziel/claude/R3_TQ_FT_STOERUNG_FABLE.md` §§1, 3, 4.
- `scripts/fernziel/zt_robust/zt_robust.py` und `zt_robust_out.txt`: Originalausgabe und Struktur des Prüfskripts eingesehen, nicht vollständig erneut ausgeführt und nicht als eigene Rechnung ausgegeben. Unabhängiger Code unten prüft die numerischen Grenzen sowie ein Gegenbeispiel zu FL. Die allgemeinen Aussagen prüfe ich durch Handbeweise. Kein Lean, keine neue Suche nach Arrays.

## 1. Eingänge und Notation

Sei q eine Primzahlpotenz, V=F_q v ⊕ H, dim H=d=r−1, A=q^(d−1), λ_i=v+c_i, q+1 verschiedene c_i; die Spalten spannen V. U₀=W∩H, N₀=|U₀|, O=W\H, u=|O|, δ=|W|−A≥0. Jede der A Nebenklassen einer Paarebene P_ij enthält mindestens einen Punkt. Fenster δ≤C₀A/q², u≤CA/q, D₀=C₀+C, C₀,C≥0. Alle Fouriertransformierten sind unnormiert mit einem festen nichttrivialen additiven Charakter (auch über Erweiterungskörpern korrekt).

Für ein Paar sei R(K)=|O∩K|, E(K)=|W∩K|−1. Dann ΣE=δ und E≥0. Auf den K mit R≥1 gilt E=R−1+|U₀∩K|, also die gemeinsame Ungleichung von Lemma B. Jede Nebenklasse schneidet H in genau einer Geraden der Richtung ν_ij; damit stimmen die A Geraden und A Nebenklassen bijektiv überein. Für die Zahl μ verfehlter Geraden ist μ≤u. Mit G=|U₀∩Gerade|−1 gilt ΣG=δ−u; der positive Teil hat Summe δ−u+μ und Werte ≤q−1. Daher ΣG²≤(q−1)(δ−u+μ)+μ≤τ=(q−1)δ+u. Für eine nichttriviale Form g auf V/P_ij liegen in jeder Niveaumenge A/q Nebenklassen; somit |W∩g⁻¹(a)|=A/q+e(a), e≥0, Σe=δ und |Ŵ(g)|≤δ.

Setze X₀(f)=|Û₀(f)|², S₀=N₀−N₀²/(qA). Parseval auf H liefert Σ_{f≠0}X₀=qA N₀−N₀²=qA S₀. Für jede Richtung ν liefert Parseval auf H/ν die Gleichung Σ_{f⊥ν,f≠0}X₀=AΣG²−(N₀−A)². Summiert über die k verschiedenen Richtungen ist dies genau die m-Identität. **Wichtig:** Anders als in FT-R mit zentrierter Funktion wird hier die Nullfrequenz ausgeschlossen; der abgezogene Term ist richtig. Die elementare Schubfachzählung liefert für jedes f eine Kollision und m(f)≥1, N(f)≥m(f). Also q S₀≤kτ.

Es gilt τ≤D₀A/q. Die Fensterabschätzung S₀≥σA mit σ=1−(1+C)/q benötigt für den im Text angegebenen Konkavitätsbeweis die dort genannte Bedingung δ≤(q−2)A (und A−u≥0, sonst ist σ≤0 und die Untergrenze trivial). Bei R folgt diese Bedingung für q≥3 aus hD₀<qσ≤q−1, h≥1. Bei R5 folgt sie für q≥3 aus √(σA)≥2δ und σ≤1, A≥1. Für q=2 ist r≤3 und r≥3, also A=2; in beiden relevanten Parameterbereichen ist δ=0 (ganzzahlig). Für feste Konstanten und hinreichend großes q ist sie ohnehin erfüllt. D₀=0 ist leer: τ=0 und m-Identität erzwingen S₀=0, im Widerspruch zu N₀=A. In R daher D₀>0 voraussetzen bzw. den leeren Fall abtrennen. Dann k≥k₀=q²σ/D₀. Nicht als unbedingte endliche Abschätzung für beliebig große C₀ zitieren.

## 2. Lemma T und Satz P

### 2.1 Lemma T

Für jedes f≠0 und β∈B(f) gibt es ein Paar mit f(c_i)=f(c_j)=β. Die Fortsetzung g(zv+x)=f(x)−βz verschwindet auf dieser Paarebene und ist nicht null. Das Niveauprofil von W ist A/q+e_β, dasjenige von U₀ ist U_f unabhängig von β. Abziehen liefert O_{f,β}=A/q+e_β−U_f. Zwei solche Profile unterscheiden sich genau um e_β−e_β′, dessen ℓ¹-Norm höchstens Σe_β+Σe_β′=2δ ist. Richtig in jedem Rang des Rahmens.

### 2.2 Satz P

Fixiere i<j, Q=V/P_ij, |Q|=A. Zerlege R=ι+ζ, ι=1_{R>0}, ζ=(R−1)₊. Lemma B liefert Σζ≤δ. Für g≠0 im Annihilator von P_ij ist f=g|_H≠0: wäre f=0, so g(λ_i)=g(v)=0 und g=0. Dann

Û₀(f)=Ŵ(g)−ι̂(g)−ζ̂(g),

also |ι̂(g)|≥(√X₀(f)−2δ)₊. Parseval auf Q: Σ_{g∈Q*}|ι̂(g)|²=A n_ij; bei g=0 ist der Summand n_ij². Deshalb für dieses Paar Σ_{g≠0}(√X₀(g|_H)−2δ)₊²≤A n_ij−n_ij².

**Der entscheidende Faktor:** Für jedes feste f und jedes kollidierende *Indexpaar* gibt es genau eine Fortsetzung g, nämlich g(zv+x)=f(x)−f(c_i)z. Umgekehrt bestimmt jedes Paar mit g im Annihilator einen solchen Eintrag. Selbst wenn zwei Indexpaare dieselbe Paarebene oder dieselbe Fortsetzung haben, werden sie auf beiden Seiten mit derselben Multiplizität gezählt. Keine Ersetzung von N(f) durch m(f) in dieser Bijektion. Summation über sämtliche binom(q+1,2) Paare ergibt genau (★). n_ij≤u und A n_ij−n_ij²≤A n_ij≤Au. Damit ist der Faktor binom(q+1,2)Au korrekt. Es ist keine disjunkte globale Verteilung der Fouriermasse über Paare nötig.

Klassenform: für t∈F_q^* sind die g-Fourierwerte von W die Fourierwerte des Niveauüberschusses e. Parseval über F_q ergibt Σ_{t≠0}|Ê(tg)|²=qΣe²−δ²≤(q−1)δ². Für ζ ist dasselbe mit Masse Σζ≤δ richtig. Minkowski auf den q−1 Skalaren liefert √Y₀≤√Y_ι+2√(q−1)δ. Korrekt.

## 3. Satz R und R5

### 3.1 Lokalisierung, Konstanten und Monotonie

Setze h≥1, hD₀<qσ, λ=σ−(q+1)D₀/(2qh)>0, γ=D₀/[σ(1−hD₀/(qσ))²], θ=√(A/q⁵). Für J={f≠0:m(f)<h} folgt aus der m-Identität

Σ_{f∉J,f≠0}X₀ ≤ Akτ/h ≤ (q+1)D₀A²/(2h),

also S_J=Σ_J X₀≥qA²λ.

Bei gleichverteiltem f∈H* sind für zwei verschiedene projektive Richtungen deren Repräsentanten linear unabhängig. Die beiden Werte von f sind uniform auf F_q²; die Nullereignisse sind paarweise unabhängig. Somit Em=k/q, Var m=k(q−1)/q². Tschebyschow auf allen qA Formen (das Weglassen von f=0 kann die Anzahl nur verkleinern) liefert |J|≤qAk(q−1)/(k−qh)². Die Ableitung von k/(k−qh)² ist −(k+qh)/(k−qh)³<0. Aus k≥k₀>qh folgt durch Einsetzen

|J|≤ A(1−1/q)D₀/[σ(1−hD₀/(qσ))²] ≤ Aγ.

Für a≥0 gilt (a−2δ)₊²≥a²−4δa (auch a≤2δ). Satz P, N≥1 und Cauchy–Schwarz ergeben

binom(q+1,2)Au ≥ S_J−4δ√(|J|S_J) ≥ S_J−4δ√(Aγ S_J).

Falls die behauptete Klammer λ−4C₀θ√(γλ) nicht positiv ist, ist die Schranke trivial. Andernfalls √λ>4C₀θ√γ. Mit s₀=qA²λ folgt √s₀>4C₀θA√(qγ)≥4δ√(Aγ), denn θA√q=A^(3/2)/q². Also ist s↦s−4δ√(Aγs) für s≥s₀ steigend (die schwächere Voraussetzung √s≥2δ√(Aγ) genügt). Einsetzen und Teilen ergibt exakt

u ≥ (2A/(q+1)) [λ−4C₀θ√(γλ)].

Die Normierung stimmt: 4δ√(Aγ·qA²λ)/(qA²) ≤ 4C₀√(A/q⁵)√(γλ), θ=q^((r−7)/2). Kein Faktor q oder q−1 fehlt.

### 3.2 Asymptotik

Für h=ceil√q gilt bei festen Konstanten λ=1−O(q^(−1/2)), γ→D₀ und hD₀<qσ für große q. Für r≤6 ist θ≤q^(−1/2). Die Klammer tendiert gleichmäßig bei festen C₀,C gegen 1. Da q/(q+1)→1, folgt u/(A/q)≥2−o(1). Das gilt in Rang 4,5,6 (auch im niedrigeren zulässigen Rang 3); kein Beschränken auf kleine C₀. Die Fensterannahme u≤CA/q mit festem C bleibt wesentlich. Für r=7 ist θ=1, Grenzwert der Klammer 1−4C₀√D₀. Die veröffentlichten fünf Zahlenanzeigen sind exakt nachgeprüft, siehe Anhang; q=10^4 usw. sind keine Primzahlpotenzen und daher nur arithmetische Illustrationen, keine geometrischen Instanzen. Für die Anzeigen wurden die h-Werte aus der Originalausgabe verwendet, nicht h=ceil√q.

### 3.3 R5

Über alle f≠0 ist Σ√X₀≤√(qA·qA S₀)=qA√S₀. Also aus P direkt u≥2(S₀−4δ√S₀)/(q+1). Falls √(σA)≥2δ (σ≥0), ist s↦s−4δ√s auf dem benötigten Intervall steigend. Einsetzen ergibt mit √A/q²=q^((r−6)/2) genau die zweite Schranke. In Rang 5 und 4 verschwindet die relative Korrektur asymptotisch. In Rang 6 im Allgemeinen nicht. R5 richtig.

## 4. Korollare und Schichtform

KV-L aus WEG4 §4.2 hat insbesondere |T\P|≤C₁b/q. Bei T=Λ⁻¹(W), P⊆L=Λ⁻¹(H) und Fasergröße a gilt b=Aa, |T|−b=δa und ua≤|T\P|. Daher genau δ≤C₀A/q², u≤C₁A/q. Für C₁<2 widerspricht dies R für große q in Rang ≤6. Mit C₁=7C₀ ergibt sich C₀<2/7 (streng). Keine Umkehrung und keine Widerlegung allgemeiner KV-L; die periodisch-lineare Einschränkung ist wesentlich. Falls C₁=2, ist das Ergebnis nicht ausschließend.

Fables Prüffamilie: Π der Dimension r−3 nicht in H hat |(x₀+Π)\H|=q^(r−3)−q^(r−4)=(1−1/q)A/q. Falls O darin enthalten ist, gilt dieselbe Obergrenze; Satz R schließt für große q aus, unabhängig von U₀, Transversalität oder additiver Energie. Auch O mit u≤(2−η)A/q für festes 0<η≤2 ist ausgeschlossen (η>2 ist leer). Wenn lediglich *ein Teil* von O ein solcher Flat ist, kann Satz R allein ihn nicht ausschließen. Diese Lesart in §3.2 ausdrücklich beibehalten.

Rang 7: Aus R mit h→∞, h=o(q), folgt Ausschluss bei 2(1−4C₀√(C₀+C))>C. Die äquivalente rationale Bedingung ist C<2 und (2−C)²>64C₀²(C₀+C). Für C=7C₀ sind beide Seiten nach geeigneter Umstellung streng monoton bis zur Wurzel (C₀≥0, C<2); gleichfalls für festes C<2. Die exakten Tests für alle sechs angegebenen Schwellen bestehen, und das nächsthöhere Millionstel verfehlt die Bedingung. Insbesondere C₀≤0,131525 bei C=7C₀ ist korrekt, nicht aufrunden. Die Bedingung ist hinreichend, kein Gegenmodell jenseits der Schwelle.

Schichtform: für jedes f≠0 wähle eine kollidierende Fortsetzung. Dann √X₀≤δ+Σ_z|Ô_z(f)|. Cauchy–Schwarz in ℓ belegten Schichten und Parseval auf H ergibt Σ_f(Σ_z|Ô_z(f)|)²≤ℓ qA u. Die linke Seite dominiert Σ_J(√X₀−δ)₊²≥S_J−2δ√(Aγ S_J). Derselbe Monotonieschritt wie oben, mit 2 statt 4, liefert ℓu≥A[λ−2C₀θ√(γλ)]. Die Aussage benötigt die h- und λ-Voraussetzungen von R, wie aus der Notation ersichtlich; diese bitte in die Satzform aufnehmen. In Rang ≤6 folgt ℓu≥(1−o(1))A. Für C>0 folgt ℓ≥(1−o(1))q/C; bei C=0 entfällt Division und es gibt für große q kein W. Das ist die behauptete Erweiterung von H-R.

## 5. Satz FL

### 5.1 Hauptungleichung

Unter den angegebenen Voraussetzungen hat Π Dimension d−2, Π+H=V. Weil Π∩P_ij=0, bildet P_ij injektiv in V/Π ab, die beiden Spaltenbilder sind unabhängig; damit sind die q+1 projektiven Punkte von M verschieden. Für jede Richtung ν_ij ist ihr Bild ungleich null und definiert p(ν_ij).

Für eine Sekante L_M von M ist Z+P_ij eine affine Hyperebene, und zwar unabhängig vom repräsentierenden Paar mit dieser Sekante: sie ist das Urbild der affinen Nebenklasse des zweidimensionalen Raumes im Quotienten. Die zugehörige nichttriviale Form ψ verschwindet auf Π; ihre Einschränkung φ auf H ist nicht null, da Π+H=V. K=(Z+P_ij)∩H ist also eine affine Hyperebene von H. In Z+P_ij gibt es |Z|=q^(d−2)=A/q verschiedene Nebenklassen von P_ij, jede mit genau einem Punkt aus Z. Für jede mit Z-Punkt außerhalb H gilt |U₀∩Nebenklasse|≤E; für jede mit Z-Punkt in H gilt ≤1+E. Summation ergibt |U₀∩K|≤|Z∩H|+δ=A/q²+δ=ε. Auch bei weiteren Ausreißern korrekt.

Verschiedene Sekanten liefern verschiedene affine Hyperebenen Z+P. Hätten zwei denselben Schnitt K mit H, enthielten beide die affine Hülle von K und einem Punkt von Z außerhalb H. Diese hat Dimension d und wäre schon die gesamte Hyperebene. Also kein doppeltes Lochniveau innerhalb derselben Klasse [φ].

**Kleine Reparatur vor Schritt 3:** Falls N₀≤qε ist die beanspruchte Hauptungleichung trivial. Andernfalls ist N₀/q−ε>0 und es können nicht alle q Niveaus Löcher sein; e≤q−1. Die e Lochabweichungen haben jeweils Betrag ≥a=N₀/q−ε, Summe ≤−ea. Die übrigen q−e Abweichungen haben Summe ≥ea. Cauchy–Schwarz gibt

Y₀=qΣ(U_φ−N₀/q)² ≥ q(ea²+e²a²/(q−e)) = e(N₀−qε)²/(q−e) ≥ e(N₀−qε)²/(q−1).

Damit ist die Division durch q−e gerechtfertigt und die Formel mit positivem Teil in allen Fällen brauchbar.

Für eine Sekante ist φ(ν)=0 genau dann, wenn p(ν) auf ihr liegt. Abzählen der inzidenten Paare (Sekante, Richtung) ergibt Σ_{Sekanten}m(φ)=Σ_ν s(ν)=k s̄. Die Anzahl e_[φ] zählt die Sekanten mit dieser Klasse korrekt. Somit Σ_[φ]m(φ)Y₀≥k s̄ (N₀−qε)₊²/(q−1), und die m-Identität begrenzt sie durch Akτ. Da k>0, folgt genau die Hauptungleichung (N₀−qε)₊² s̄≤(q−1)Aτ. Diese trägt.

### 5.2 Erster echter Fehler: Vorzeichen in der Fensterform

Originalwortlaut (Zeile 312 bzw. Anzeige vor dem Beweis): „Die zweite Form folgt mit `N₀ − qε ≥ A(1 − (1 + C₀ + C)/q)` und `τ ≤ D₀A/q`.“ Die Untergrenze darf nicht blind quadriert werden. Korrekt ist

**s̄ · (1 − (1+D₀)/q)₊² ≤ D₀(1 − 1/q).**

Alternativ die ursprüngliche zweite Form nur unter q≥1+D₀ behaupten. Im Bogenfall ist daher die notwendige Bedingung

**(q − 1 − D₀)₊² ≤ 2qD₀.**

Der Ausschluss gilt für q>1+2D₀+√(3D₀²+2D₀), wie am Ende der Originalpassage angegeben: dies ist exakt die obere Wurzel des Quadrats und garantiert das Vorzeichen. Die ohne Vorzeichenbedingung formulierte Ausschlussregel `(q−1−D₀)² > 2qD₀` ist dagegen falsch. Der untere Ast des Quadrats darf nicht verwendet werden. Alle festen D₀ und hinreichend großen q bleiben erfasst; kein Einfluss auf Satz R oder andere Korollare.

**Explizites Gegenbeispiel zur unbedingten endlichen Form:** q=3, r=4, V=F₃⁴, H={x:Σx_i=0}, λ_i=e_i (normiert bezüglich H), Π=F₃(1,1,1,1), Z=Π, W=V. Π ist nicht in H, schneidet jede Koordinaten-Paarebene trivial. Im Quotienten V/Π bilden die vier Spaltenbilder einen 4-Bogen, denn jede Dreiermenge ist unabhängig (die einzige Relation auf den vier Bildern hat alle vier Koeffizienten ungleich null). W ist zulässig und enthält Z\H. A=9, N₀=27, δ=72, u=54; wähle feste C₀=72, C=18, D₀=90. Das Fenster gilt mit Gleichheit. Alle sechs Richtungen haben s=1. Die falsch formulierte zweite Form verlangt 7744/9≤60; die falsch formulierte Ausschlussregel greift wegen 7744>540, obwohl W existiert. Das ist ein Gegenbeispiel zum unbedingten *endlichen Wortlaut*, nicht zum asymptotischen Satz oder zu KV-L. Der unabhängige Code bestätigt alle geometrischen Voraussetzungen und die Zahlen. Reparatur in wenigen Zeilen, daher kein Abbruch.

### 5.3 Qvist und Anwendung auf M

Quelle der ursprünglichen Zuschreibung: Bertil Qvist, *Some remarks concerning curves of the second degree in a finite plane*, Ann. Acad. Sci. Fennicae Ser. A I Math.-Phys. 134 (1952), 27 S. [Bibliotheksnachweis](https://data.nationallibrary.fi/bib/me/W00076209700). Originaltext nicht selbst eingesehen. Genaue Aussage und Beweis geprüft in J. Bariffi, S. Mattheus, A. Neri, J. Rosenthal, *Moderate Density Parity-Check Codes from Projective Bundles*, Lemma 4.3, Druckseite 2950, [DOI 10.1007/s10623-022-01054-y](https://doi.org/10.1007/s10623-022-01054-y); [Preprint arXiv:2103.09722](https://arxiv.org/abs/2103.09722). Dort: ein Oval hat q+1 Tangenten; bei ungeradem q hat jeder Außenpunkt null oder zwei Tangenten; bei geradem q sind alle Tangenten konkurrent. Diese genaue Fassung genügt, kein Rückgriff auf Segres Klassifikation erforderlich.

Auch direkt: Für einen Außenpunkt gilt 2s+t=q+1. Bei ungeradem q ist t gerade. Auf einer festen Tangente liegen q Außenpunkte, jeder mit mindestens einer weiteren Tangente. Die q übrigen Tangenten verteilen sich daher je einmal auf diese Punkte. Bei geradem q ist t ungerade. Auf einer festen Sekante liegen q−1 Außenpunkte. Die beiden Tangenten an ihren Endpunkten treffen diese Außenpunkte nicht, die q−1 übrigen Tangenten müssen also je genau einen treffen. Ein Schnittpunkt zweier Tangenten liegt folglich auf keiner Sekante; dann t=q+1. Damit ist insbesondere jeder Außenpunkt auf einer Sekante bei geradem q auf genau einer Tangente.

Für ν=ν_ij liegt p(ν) auf der Sekante der beiden unabhängigen Spaltenbilder, ist verschieden von beiden (die Differenz unabhängiger Vektoren ist nicht proportional zu einem). Da M ein Bogen ist, ist p(ν) kein Punkt von M. Für ungerades q ergibt Qvist s≥(q−1)/2; für gerades q sogar s=q/2. Der Nukleus ist nie auf einer Sekante. Somit s̄≥(q−1)/2, und die korrigierte Fensterform liefert exakt den oben reparierten Bogen-Ausschluss. Er bleibt unabhängig vom Rang und von weiteren Ausreißern gültig, sofern das Fenster und die Voraussetzungen an Π erfüllt sind.

## 6. Lemma U und KV-L-Bedingungen

Für jedes feste i gibt es höchstens u Scherpunkte x−zc_i. Wähle j≠i; der Scherpunkt ist w−zλ_i und liegt in w+P_ij. Alle Scherpunkte dieser i-Familie, die zu U₀ gehören, liegen also in Ausreißer-Nebenklassen dieses festen Paares. Lemma B beschränkt deren gesamte U₀-Punktzahl durch δ. Vereinigung über i liefert |Σ(O)|≤(q+1)u, |U₀∩Σ(O)|≤(q+1)δ. Richtig.

Im Fenster sind dies |Σ(O)|≤C(q+1)A/q und |U₀∩Σ(O)|+u≤[(1+1/q)C₀+C]A/q. Das bestätigt nur die *Größenordnung* der beiden aus Bedingung 4 hergeleiteten Schranken, nicht deren identische Konstante C₁ und nicht Bedingung 4 selbst. Die zusätzliche Freiheit in der Wahl von P kann weiterhin Bedeutung haben. WEG4 Bedingung 2 umfasst außer Unabhängigkeit auch |P|≥qb−C₁b. Nur der Unabhängigkeitsteil ist für P⊆L automatisch: die lineare Hülle L hat keine zwei Wörter im Hammingabstand 1, da die definierende Linearform in jeder Koordinatenrichtung nicht null ist. Die Größenforderung ist separat. Die Aussage „Unabhängigkeit von P ist in dieser Klasse kein Hebel“ ist genau in diesem eingeschränkten Sinn richtig. Sie behauptet nicht, dass die gesamte Bedingung 2 oder 4 redundant wäre; die verkürzte Formulierung in der Ergebnistabelle korrigieren.

## 7. Skizzen, Prüfgrenze, Empfehlung

§3.1: C₁=2 ist die erreichte asymptotische Methodenschwelle, keine bewiesene scharfe geometrische Grenze. Zwei Flats auf der Ausreißerskala sind keine vollständigen zulässigen W. Die strikte Unüberwindbarkeit durch jede mögliche Auswertung von P ist nicht belegt; als Skizze belassen. §3.2: Nicht-Bogen-Lage bleibt offen in der angegebenen Reichweite; einzelne Flats nur bei O insgesamt beschränkt durch R ausgeschlossen. §3.3: Z7 unter Störung offen. Kein Versuch, diese Skizzen zu beweisen.

Originalskript und Rohausgabe: Die 34 Konfigurationen belegen die angegebenen Tests, nicht die asymptotischen Aussagen. Die Originalausgabe enthält in einigen Fällen h=2 beim Tschebyschow-Test (anders als die pauschale Beschreibung „nur h=1“ in §4); dies ist eine Dokumentationspräzisierung. Der Autor nennt die R-Anzeigen Gleitkomma; hier wurden sie unabhängig mit rationalen Vergleichen bestätigt. Ich habe das vollständige Autorenskript nicht erneut ausgeführt, sondern die Gleichungen unabhängig bewiesen und eigene exakte Kontrollen ausgeführt. Die Rohausgabe im Anhang stammt ausschließlich aus diesem eigenen Lauf. Keine erschöpfende Arraysuche.

**Empfehlung:** P/R und ihre Korollare auf B anheben; bei R die zulässigen Parameter explizit nennen. FL erst nach Einfügung des positiven Teils und der e=q-Fallunterscheidung auf B anheben. In Kopf/Kurzfassung den FL-Ausschluss ausdrücklich auf q>1+2D₀+√(3D₀²+2D₀) beschränken (oder positives Teilquadrat). Lemma U auf B, aber nicht die Redundanz ganzer KV-L-Bedingungen behaupten. Allgemeines KV-L und robuste Rang-7-Aussage für beliebiges C₀ bleiben offen. Keine neuen Sätze.

## Anhang A — eigener vollständiger Code (`check_robust.py`)

```python
from fractions import Fraction as F
from itertools import product, combinations

# Exact threshold checks, including next millionth (no float).
for label, c, coupled in [('7C0',None,True),('0',F(0),False),('0.5',F(1,2),False),('1',F(1),False),('1.5',F(3,2),False),('1.9',F(19,10),False)]:
    def ok(n):
        a=F(n,10**6); b=7*a if coupled else c
        return b<2 and (2-b)**2>64*a*a*(a+b)
    lo,hi=0,10**6
    while hi-lo>1:
        m=(lo+hi)//2
        if ok(m): lo=m
        else: hi=m
    assert ok(lo) and not ok(lo+1)
    print(f'C={label}: {lo//10**6}.{lo%10**6:06d} passes; next millionth fails')

# Certify displayed lower bounds for R, with h from author's raw output.
# q values here are arithmetic illustrations, not claimed field orders.
for q,r,c0,c,h,n in [(10**4,6,F(1),F(1),20,17886),(10**6,6,F(1),F(1),60,19554),(10**8,6,F(2),F(19,10),300,19838),(10**8,7,F(1,20),F(1),300,15869),(10**12,7,F(1,20),F(19,10),3000,14408)]:
    D=c0+c; s=1-(1+c)/q
    l=s-F(q+1,2*q)*D/h; g=D/(s*(1-h*D/(q*s))**2)
    theta2=F(q)**(r-7)
    assert h*D<q*s and l>0
    def lower(n):
        z=l-F(n,10**4)*F(q+1,2*q)
        return z>=0 and z*z>=16*c0*c0*theta2*g*l
    assert lower(n) and not lower(n+1)
    print(f'R q={q} r={r} h={h}: {n//10000}.{n%10000:04d} certified; next unit fails')

# FL counterexample: standard basis in original coordinates, H=sum=0,
# Pi = span(1,1,1,1); quotient by Pi, W=V.
q=3; r=4; A=q**(r-2)
V=list(product(range(q),repeat=r)); W=set(V)
E=[tuple(int(i==j) for j in range(r)) for i in range(r)]
H={x for x in V if sum(x)%q==0}
Pi={tuple([t]*r) for t in range(q)}
assert len(Pi)==q and len(Pi&H)==1
for i,j in combinations(range(r),2):
    P={x for x in V if all(x[k]==0 for k in range(r) if k not in (i,j))}
    assert P&Pi=={(0,)*r}
    assert len({tuple(x[k] for k in range(r) if k not in (i,j)) for x in W})==A
# Quotient coordinates x_1-x_4, x_2-x_4, x_3-x_4.
M=[tuple((x[i]-x[3])%q for i in range(3)) for x in E]
def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%q
assert all(det(*t) for t in combinations(M,3))
ss=[]
for i,j in combinations(range(r),2):
    p=tuple((a-b)%q for a,b in zip(M[i],M[j]))
    ss.append(sum(det(a,b,p)==0 for a,b in combinations(M,2)))
sbar=F(sum(ss),len(ss)); N0=len(W&H); u=len(W-H); delta=len(W)-A
C0=F(delta*q*q,A); C=F(u*q,A); D=C0+C
assert delta==C0*A/q**2 and u==C*A/q
assert (q-1-D)**2>2*q*D
old=sbar*(1-(1+D)/q)**2; rhs=D*(1-F(1,q))
assert old>rhs
print('FL counterexample q=3 r=4: W=V, all 6 pair quotients covered, Pi transversal, M oval')
print(f'A={A} N0={N0} u={u} delta={delta} C0={C0} C={C} D0={D}')
print(f'secant counts={ss}; mean={sbar}')
print(f'claimed squared exclusion: {(q-1-D)**2} > {2*q*D}')
print(f'claimed second FL inequality: {old} <= {rhs} is false')
eps=F(A,q*q)+delta; tau=(q-1)*delta+u
lhs=max(0,N0-q*eps)**2*sbar; rhs=(q-1)*A*tau
assert lhs<=rhs
print(f'original FL inequality with positive part: {lhs} <= {rhs} PASS')
```

## Anhang B — unveränderte Rohausgabe

Aufruf: `python3 -I check_robust.py`

```text
C=7C0: 0.131525 passes; next millionth fails
C=0: 0.396850 passes; next millionth fails
C=0.5: 0.220841 passes; next millionth fails
C=1: 0.118208 passes; next millionth fails
C=1.5: 0.050198 passes; next millionth fails
C=1.9: 0.009046 passes; next millionth fails
R q=10000 r=6 h=20: 1.7886 certified; next unit fails
R q=1000000 r=6 h=60: 1.9554 certified; next unit fails
R q=100000000 r=6 h=300: 1.9838 certified; next unit fails
R q=100000000 r=7 h=300: 1.5869 certified; next unit fails
R q=1000000000000 r=7 h=3000: 1.4408 certified; next unit fails
FL counterexample q=3 r=4: W=V, all 6 pair quotients covered, Pi transversal, M oval
A=9 N0=27 u=54 delta=72 C0=72 C=18 D0=90
secant counts=[1, 1, 1, 1, 1, 1]; mean=1
claimed squared exclusion: 7744 > 540
claimed second FL inequality: 7744/9 <= 60 is false
original FL inequality with positive part: 0 <= 3564 PASS
```
