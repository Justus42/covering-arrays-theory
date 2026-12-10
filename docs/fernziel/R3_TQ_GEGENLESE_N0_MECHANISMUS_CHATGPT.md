# Gegenlese N0-MECHANISMUS (Fable) – Satz L zuerst

**Gesamturteil: bestätigt (B).** Lemma E und Satz L sind mathematisch richtig. Insbesondere ist die robuste Klasse unter (R) für jedes q≥4 leer. Kein Gegenbeispiel, keine tragende Lücke. Die beiden F4-A-Zeugen bestätigen sämtliche gezählten Größen; ein zusätzlicher lokaler Überlastungszeuge prüft die Injektion nichttrivial und demonstriert die Notwendigkeit der globalen Dimensionsannahme. Lemma Z außerhalb von (R) bleibt offen.

## 0. Lesestand und Rahmen

Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, fixierter Commit [`ce9e92b91d4ed014083dcd4739c37b0c150c8243`](https://github.com/Justus42/covering-arrays-theory/commit/ce9e92b91d4ed014083dcd4739c37b0c150c8243). Lesebasis (Pfade relativ zu `docs/fernziel/`, alle Abrufe an diesem Commit):

- [`AUFTRAG_CHATGPT_GEGENLESE_N0_MECHANISMUS.md`](https://github.com/Justus42/covering-arrays-theory/blob/ce9e92b91d4ed014083dcd4739c37b0c150c8243/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_N0_MECHANISMUS.md), ganz, Blob `04b89758d707fed0332e0c4954c5db53da724133`;
- [`claude/R3_TQ_N0_MECHANISMUS_FABLE.md`](https://github.com/Justus42/covering-arrays-theory/blob/ce9e92b91d4ed014083dcd4739c37b0c150c8243/docs/fernziel/claude/R3_TQ_N0_MECHANISMUS_FABLE.md), ganz (211 Zeilen einschließlich Schluss-Leerzeile), Blob `b8d5888fb45f62bd8bed0fc2cc024287174fb42d`; alle nachstehenden Zeilenangaben zum Prüfling beziehen sich hierauf;
- `AUFTRAG_FABLE_N0_MECHANISMUS.md`, ganz, Blob `a350981cdf27912490d48f3a1bb8193b55b61b56`;
- `R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md`, insbesondere §§0–2 und Abnahme (C1^w, C2^w, D^rob), Blob `b7ba07f9a7eb76e9de6aba579564dbb95ec8b55e`;
- `R3_TQ_GEGENLESE_KERN_BELEGUNG_CHATGPT.md`, insbesondere §§0–3 und Abnahme (W, globale Bijektion, Bilanz), Blob `9c14fa61239562d6a35d70a603f7ce5834c50132`;
- `R3_TQ_F4A_CHATGPT.md`, §§0–4, insbesondere die beiden expliziten Wortlisten in §2, Blob `94ffcda2ca6ff9db82cad7c3a7c67903a74da102`.

Ein Durchgang, vier Teilfragen in Reihenfolge, nur lesender Repozugriff. Kein F5, keine neue SAT-Suche. Für die optional verlangte Zusatzkontrolle wähle ich einen expliziten isolierten 3-Würfel mit q=4 und m=3; das ist **kein F5-Array** in sechs Dimensionen. Die beigefügte Rechnung ist unabhängig von der früheren F4-A-Auswertung; sie übernimmt lediglich die beiden Wortlisten. Keine Klassifikation oder Behauptung für alle lokalen Objekte aus dem einzelnen Zeugen.

Notation: n=q+2, S⊆[q]^n, q≥2. Jede Koordinaten-2-Fläche ist nichtleer und eine Teilpermutation; jede leere Gitterzelle einer schweren Fläche hat global höchstens zwei belegte Geraden. Schwer bedeutet m_F=|F∩S|≥2 (ggf. zusätzlich m_F≥εq). Für eine Gerade ℓ seien D(ℓ) die Zahl schwerer Flächen durch ℓ und λ(ℓ)=Σ_{F⊃ℓ, schwer}(m_F−1). Für x∉S ist t(x) die Zahl belegter Richtungsgeraden durch x; n_j(ℓ) zählt die leeren Punkte vom Typ j auf ℓ. Jede Gerade enthält höchstens einen S-Punkt, da sonst eine durch sie gehende Fläche keine Teilpermutation wäre. Jeder leere Punkt hat t≤2: Zwei belegte Geraden durch ihn bestimmen eine schwere Fläche, in der er eine leere Gitterzelle ist. Die Zellregel verbietet eine dritte. (R) ist die strikte Voraussetzung 3(m_F−1)>q−1 für alle schweren F. C2^w liefert 2m_F≤q+1.

## 1. C1^w in Spielraumform (Prüfling Z. 40–44)

**Urteil: bestätigt (B).**

Sei ℓ eine Gerade mit Richtung i. Die n−1=q+1 Koordinaten-2-Flächen durch ℓ sind die Flächen mit freier Richtungspaarung {i,j}, j≠i. Ihre Teile außerhalb ℓ sind disjunkt. Jeder S-Punkt außerhalb ℓ in einer dieser Flächen projiziert auf genau einen Punkt x∈ℓ und belegt dort die j-Gerade. Für festes j kann nicht zweimal dasselbe x auftreten (Geradeneinfachheit). Umgekehrt stammt jede solche belegte Querrichtung von genau einem S-Punkt. Die Zählung betrifft Paare (x,j), nicht bloß verschiedene x.

- **Belegte ℓ:** Sie enthält genau einen S-Punkt p. Die äußeren Geraden durch p können keinen zweiten S-Punkt enthalten. Für alle übrigen x auf ℓ ist die i-Gerade bereits belegt; der Beitrag der Querrichtungen ist t(x)−1∈{0,1}. Die Fläche F durch ℓ liefert genau m_F−1 solcher Querrichtungsinzidenzen. Singletons liefern null. Also `n₂(ℓ)=λ(ℓ)`, `n₀(ℓ)=0` und `n₁(ℓ)=q−1−λ(ℓ)`.
- **Leere ℓ:** Jeder x auf ℓ ist leer und alle belegten Richtungen durch x sind Querrichtungen. Jede Fläche F durch ℓ liefert jetzt m_F Inzidenzen. Da alle q+1 Flächen nichtleer sind, gilt `Σ_{x∈ℓ} t(x)=q+1+λ(ℓ)`. Somit `n₁+2n₂=q+1+λ`, `n₀+n₁+n₂=q`. Subtraktion ergibt `n₂−n₀=1+λ` und `n₁+2n₀=q−1−λ`.

In beiden Fällen folgt s(ℓ)=q−1−λ(ℓ)≥0. Die gemeinsame Spielraumform ist exakt und benutzt weder (R) noch einheitliche Flächengrößen noch D^rob. Für die leere Gerade wird die globale Dimension n=q+2 entscheidend benutzt. Keine Übertragung dieses konstanten Terms auf einen isolierten Würfel (siehe §4.2).

## 2. Lemma E, Schritte 2–3 (Z. 48–59)

**Urteil: bestätigt (B), in der gesamten robusten Klasse.**

Definiere die beiden endlichen Inzidenzmengen

```
P = {(x,F): x∉S, t(x)=1, F schwer, κ_x⊂F},
T = {(x,ℓ): x∉S, t(x)=1, ℓ leer, x∈ℓ, D(ℓ)≥1},
```

wobei κ_x die eindeutig bestimmte belegte Gerade durch x ist. Für jedes (x,F)∈P besitzt F genau zwei Richtungen. Die erste Gerade durch x ist κ_x, die zweite heiße ℓ. Diese zweite Gerade ist leer, da t(x)=1; D(ℓ)≥1, weil F selbst schwer ist und ℓ⊂F. Daher liegt (x,ℓ) in T.

**Injektivität:** Sind die Bilder zweier Paare gleich, so haben sie dasselbe x und dieselbe ℓ. Aus x rekonstruiert man κ_x eindeutig. Die beiden verschiedenen Richtungen und der gemeinsame Punkt x bestimmen genau eine Koordinaten-2-Fläche: F. Somit sind die Urbilder gleich. Insbesondere ist die Zuweisung auch dann injektiv, wenn eine leere Gerade in mehr als zwei schweren Flächen liegt; an einem gegebenen Typ-1-Punkt kann nur diejenige dieser Flächen zum Urbild gehören, welche κ_x enthält. Verschiedene Typ-1-Punkte derselben leeren Geraden dürfen dagegen verschiedene Urbildflächen bestimmen.

Durch C1^w und direktes Zählen gilt

```
|P| = Σ_{κ belegt} D(κ)n₁(κ) = Σ_{κ belegt} D(κ)s(κ),
|T| = Σ_{ℓ leer, D≥1} n₁(ℓ)
    = Σ_{ℓ leer, D≥1} [s(ℓ)−2n₀(ℓ)].
```

Die Injektion liefert |P|≤|T| und somit exakt Lemma E:

`Σ_{κ belegt} D(κ)s(κ) + 2Σ_{ℓ leer,D≥1} n₀(ℓ) ≤ Σ_{ℓ leer,D≥1} s(ℓ)`.

Der Mechanismus zählt Punkt-Geraden-Inzidenzen und ihre Richtung, nicht verschiedene Punkte allein. Eine Surjektivität wird nicht gebraucht und gilt allgemein nicht. Der Satz benötigt keine positive untere Schranke für m_F außer der Definition „schwer“, insbesondere nicht (R), keine Kern-Regularität, keine Feldstruktur. Die Injektion selbst ist sogar dimensionsunabhängig (bei entsprechenden Typ- und Geradenbedingungen); die Spielraumform nutzt §1.

**Redaktionelle Präzisierung, keine Beweislücke:** Z. 61 („Jeder Typ-1-Punkt gehört nur zu der Fläche, die seine belegte Gerade enthält“) sollte auf eine *festgehaltene leere Gerade ℓ* bezogen werden. Ein Typ-1-Punkt kann durchaus in mehreren schweren Flächen liegen, die seine einzige belegte Gerade enthalten; er wird dann auf verschiedenen leeren Geraden gezählt. Der formale Beweis Z. 53–59 macht dies bereits richtig.

## 3. Satz L, Schritte 2–5 (Z. 67–83)

**Urteil: bestätigt (B).** Der Schluss für alle q≥4 folgt ohne irgendeine endliche Rechnung.

### 3.1 Struktur und Doppelzählung (Z. 75–78)

D^rob unter (R) liefert D∈{0,2} auf *allen* Geraden, nicht nur den belegten. Sind F,G die beiden schweren Flächen einer aktiven Geraden ℓ, so haben sie verschiedene zweite Richtungen (für eine Orientierung existiert nur eine Fläche durch ℓ), spannen einen eindeutigen 3-Würfel auf und haben dort gleiche Größe. Deshalb kann m_ℓ=|F∩S|=|G∩S| definiert werden. Insbesondere gilt λ(ℓ)=2(m_ℓ−1) und s(ℓ)=q−2m_ℓ+1. D^rob gilt nach der bereits geprüften Trichotomie und globalen Momentgleichheit auch bei gemischten Größen in verschiedenen Kreuzwürfeln; keine globale Einheitlichkeit von m wird angenommen.

Eine schwere Teilpermutation F der Größe m_F besitzt in jeder der beiden Richtungen genau m_F verschiedene belegte Geraden und q−m_F leere. Die beiden Richtungsfamilien sind disjunkt. Diese Eigenschaft wird hier global verwendet, weil jede solche Gerade genau zwei gleich große schwere Flächen enthält. Zähle für eine beliebige Funktion φ die gewichteten Inzidenzen (F,ℓ):

```
2Σ_{κ belegt,D=2} φ(m_κ) = Σ_F 2m_F φ(m_F),
2Σ_{ℓ leer,D=2} φ(m_ℓ) = Σ_F 2(q−m_F) φ(m_F).
```

Division durch 2 liefert die beiden Identitäten aus Z. 77–78. Kein Faktor fehlt. Insbesondere wird auch eine leere Gerade mit zwei schweren Flächen genau zweimal, nicht einmal je leerem Punkt gezählt.

### 3.2 Einsetzen und Vorzeichen (Z. 79–80)

Setze σ(m)=q−2m+1. Geraden mit D=0 liefern links keinen Beitrag und werden rechts in Lemma E nicht gezählt. Unter (R) ersetzt D=2 den Faktor D in der belegten Summe. Die vorigen Identitäten ergeben

```
Σ_{κ belegt} D(κ)s(κ) = 2Σ_F m_F σ(m_F),
Σ_{ℓ leer,D≥1} s(ℓ)   = Σ_F (q−m_F) σ(m_F).
```

Mit Lemma E folgt, unter expliziter Beibehaltung des nichtnegativen Typ-0-Terms,

`Σ_F (3m_F−q)(q−2m_F+1) + 2Σ_{ℓ leer,D=2} n₀(ℓ) ≤ 0`.

Das ist genau (L1), einschließlich des Faktors 2 und der Einschränkung D=2. Z. 79 schreibt die beiden Spielraumsummen aus; der zusätzliche Typ-0-Term aus Lemma E bleibt unverändert stehen. Für maximale Leseklarheit kann man ihn direkt in der Zwischenzeile wiederholen.

Aus (R) folgt `3m_F>q+2`. Da q und m_F ganzzahlig sind, ist `3m_F−q≥3`. C2^w gibt `q−2m_F+1≥0`. Alle Summanden in (L1) sind damit nichtnegativ. Die Gesamtsumme ist nichtpositiv, also null. Weil der erste Faktor jedes Flächensummanden strikt positiv ist, gilt für **jede** schwere Fläche

`m_F=(q+1)/2`.

Außerdem ist der Typ-0-Term null (keine Typ-0-Punkte auf aktiven leeren Geraden). Das ist keine Aussage über Typ-0-Punkte außerhalb des Kerns. Schon hier ist jedes gerade q ausgeschlossen, weil m ganzzahlig ist und schwere Flächen existieren.

### 3.3 Nichtleere Flächenfamilie und Lemma W (Z. 81–83)

Die Nichtleere ist keine Zusatzannahme: d=|S|−q^q≥0 aus Lochfreiheit, und d=0 würde sämtliche Flächen zu Singletons machen. Dann wäre n₂=0, da ein Typ-2-Punkt eine schwere Fläche bestimmt. Die bereits bestätigte globale Bilanz verlangt dagegen `n₂−n₀=(q−1)q^q+(q²+q−1)d`, bei d=0 also eine strikt positive Zahl, unmöglich. Somit d>0 und mindestens eine schwere Fläche. H>0 rechtfertigt die Mittelwertdivision.

Lemma W liefert unter D^rob

`m̄ ≤ q(q−1)/(2q−3)`.

Mit m̄=(q+1)/2 und 2q−3>0 für q≥2 erhält man exakt

```
(q+1)(2q−3) ≤ 2q(q−1)
2q²−q−3 ≤ 2q²−2q
q ≤ 3.
```

Für q≥4 ist das ein Widerspruch. Bei q=2 ist schon das Größenfenster leer; q=3 bleibt als einzig mögliche Alphabetgröße und wird durch F4-A realisiert (in der ε-parametrisierten Klasse natürlich nur für ε≤2/3).

**Unabhängige Kontrolle der direkten Variante Z. 83:** Jeder Kreuzwürfel Q hat drei schwere Flächen der Größe m=(q+1)/2, und W gibt `2m≤q−1+ω_Q`, `ω_Q≤2`. Also ω_Q=2. Die geprüfte globale Bijektion zwischen Zentrumsgeraden und Geraden mit D=2 gibt `#Q=qH/3` und `Σ_Q o_Q=Σ_F m_F=H(q+1)/2`. Da ω_Q=o_Q−τ_Q≤o_Q,

`2qH/3 = Σ_Q ω_Q ≤ Σ_Q o_Q = H(q+1)/2`.

Division durch H>0 und Multiplikation mit 6 ergibt 4q≤3q+3, d.h. q≤3. Diese Variante trägt ebenfalls. Sie ist nicht von einer stillschweigenden Annahme τ_Q=0 abhängig.

**Reichweite:** Satz L und das daraus folgende L.c sind bewiesen: jedes robuste Mitglied für q≥4 muss wenigstens eine schwere Fläche mit `3(m_F−1)≤q−1` enthalten. Insbesondere ist für ε>(q+2)/(3q) die robuste ε-Klasse leer; die Ungleichung muss strikt bleiben. Keine Aussage über die Gleichheitsschwelle, die gesamte robuste Klasse, die allgemeine CA-Untergrenze oder die genaue Einordnung von P₃ (L.e verlangt die nicht beauftragte Definition aus TEILPERM_GLOBAL). Lemma Z ist in (R) leer erfüllt, nicht allgemein bewiesen.

## 4. Rechenkontrolle

**Urteil: bestanden (B, rechnergestützt für die konkreten Zeugen).** Python-Standardbibliothek, keine Solveraufrufe. Der Prüfer bildet alle Koordinatengeraden und -flächen aus den Wörtern, prüft Lochfreiheit, Geradeneinfachheit und Typ≤2, berechnet m_F, D, λ und die Typenzahlen für jede einzelne Gerade. Er konstruiert P, T und die tatsächlichen Bilder der Injektion und prüft Mitgliedschaft, Rekonstruktion und Eindeutigkeit. Für die beiden globalen Zeugen werden zusätzlich (R), D^rob, die beiden Geradenzahlen je Fläche, L1 sowie alle 3-Würfel und die W-Summen geprüft. Die Zählung setzt die zu verifizierenden D-Werte nicht voraus.

### 4.1 Beide F4-A-Zeugen (q=3, n=5)

W1 ist die Projektion des ca-tools-Arrays aus F4-A §2.1, W2 der unabhängige Solverzeuge aus §2.2. Die Wortlisten werden unverändert in den Code übernommen. Kein erneuter SAT-Lauf und keine Behauptung, dass W1 und W2 nicht isomorph sind.

Bezeichne A=Σ_{κ belegt}D(κ)s(κ), B₀=2Σ_{ℓ leer,D≥1}n₀(ℓ), C=Σ_{ℓ leer,D≥1}s(ℓ), L=Σ_F(3m_F−q)(q−2m_F+1). Dann gilt E als A+B₀≤C und L1 als L+B₀≤0 unter (R).

| Größe | W1 | W2 |
|---|---:|---:|
| N | 33 | 33 |
| schwere Flächen H, alle m=2 | 60 | 60 |
| n₀,n₁,n₂ (global) | 0,90,120 | 0,90,120 |
| belegte Geraden D=0 / D=2 | 45 / 120 | 45 / 120 |
| leere Geraden D=0 / D=2 | 180 / 60 | 180 / 60 |
| C1 geprüfte Geraden / Fehler | 405 / 0 | 405 / 0 |
| P / Bild / T | 0 / 0 / 0 | 0 / 0 / 0 |
| A / B₀ / C | 0 / 0 / 0 | 0 / 0 / 0 |
| L / L+B₀ | 0 / 0 | 0 / 0 |
| Kreuzwürfel (m,τ,o)=(2,0,2) | 60 | 60 |
| Σ_Q o_Q | 120 | 120 |

Alle 180 aktiven Geraden sind gesättigt (λ=2, s=0); insbesondere haben die aktiven leeren Geraden weder Typ-0- noch Typ-1-Punkte. Die erwarteten Gleichheiten treten exakt ein. Da P und T beide leer sind, prüfen diese Beispiele den nichttrivialen Teil der Injektion allein nicht. Deshalb die optionale nächste Kontrolle.

### 4.2 Optionaler ernsthafter lokaler Belastungstest (q=4, n=3, m_max=3)

Eigener expliziter Würfel `S={000,110,220,031,312,233}`. Die Ebene z=0 enthält die drei Punkte 000,110,220, also m=3>(q+1)/2=5/2. Alle 12 Koordinatenebenen sind nichtleer (7 Singletons, 4 Zweipunktflächen, 1 Dreipunktfläche), alle 48 Geraden sind einfach, alle 58 leeren Punkte haben Typ ≤2. Damit ein tatsächlich zulässiges lokales Objekt, aber kein globales Mitglied der robusten Klasse in [4]^6. Die lokale Wahl erfordert keine Suche; sie dient gerade zur Prüfung der Injektion mit nichtleerer Quelle und nichtgesättigten Geraden.

**Lokale Formel (Beweis):** In Dimension n gibt es n−1 Flächen durch eine Gerade. Auf belegten Geraden bleibt `s_occ=q−1−λ=n₁` unverändert. Auf leeren Geraden lautet bei Lochfreiheit und Typ≤2 die Rechnung dagegen

```
n₁+2n₂ = (n−1)+λ,
n₀+n₁+n₂ = q,
s_empty := n₁+2n₀ = 2q−(n−1)−λ.
```

Die Injektion §2 ist für jede Dimension unverändert. Sie liefert die dimensionsgerechte lokale Ungleichung `Σ_{κ belegt}D(κ)s_occ(κ) + 2Σ_{ℓ leer,D≥1}n₀(ℓ) ≤ Σ_{ℓ leer,D≥1}s_empty(ℓ)`. Erst n=q+2 macht beide Spielräume gleich `q−1−λ`.

Im Überlastungswürfel zählt der Prüfer |P|=25, |Bild|=25, |T|=32, also 7 nicht erreichte Zielinzidenzen. Die drei Summen sind A=25, B₀=38, C=70. Die korrekte lokale E-Fassung ergibt `63≤70`, nichttrivial. Die unzulässige Übernahme des globalen Spielraums auf leere Geraden ergibt hingegen C=25 und die falsche Ungleichung `63≤25`. Sie scheitert bereits an der C1-Identität auf sämtlichen 30 leeren Geraden. Das ist **kein Gegenbeispiel zu Lemma E oder Satz L**, sondern eine gezielte Negativkontrolle ihrer Dimensionsvoraussetzung. Der Würfel hat außerdem Geraden mit D=1 und unterschiedliche Flächengrößen; L1 ist dort gar nicht ableitbar.

Der optionale Test ist bewusst lokal; kein echtes globales Array außerhalb (R) wurde gesucht oder behauptet. Kein F5, keine Extrapolation aus endlichen Kontrollen.

## 5. Abnahmetabelle und Abschluss

| Stelle | Urteil | Belegart-Vorschlag |
|---|---|---|
| C1^w, belegte Gerade, Z. 43 | bestätigt | B |
| C1^w, leere Gerade, Z. 44 | bestätigt; n=q+2 wesentlich | B |
| Lemma E, zweite Gerade und D≥1, Z. 54–57 | bestätigt | B |
| Lemma E, Injektion, Z. 58–59 | bestätigt, ohne (R) | B |
| Lemma E, erläuternde Lesart Z. 61 | bestätigte Injektion; feste leere Gerade explizit nennen | B |
| Satz L, D^rob und gleich große Partner, Z. 75 | bestätigt | B |
| Satz L, Doppelzählung Z. 76–78 | bestätigt | B |
| L1, Einsetzen, Z. 79 | bestätigt, Typ-0-Term ausdrücklich beibehalten | B |
| Satz L, Vorzeichen Z. 80 | bestätigt | B |
| Satz L, W und H>0, Z. 81–83 | bestätigt, beide Varianten | B |
| (R) leer für q≥4 | bestätigt, kein asymptotischer oder rechnerischer Vorbehalt | B |
| F4-A, zwei q=3-Zeugen | bestätigt, E und L1 Gleichheit | B (rechnergestützt) |
| Lokaler Überlastungszeuge | bestätigt für dimensionsgerechtes E; keine globale Aussage | B (Beweis + Rechnung) |
| Übertragung des globalen leeren Spielraums auf n=3 | falsch, aber nicht Teil von Fables Satz | falsch (lokaler Zeuge) |
| L.e / Lemma Z außerhalb (R) | nicht Gegenstand der Abnahme bzw. offen | Skizze/offen |

**Abbruchregel eingehalten:** kein Fehler in Satz L gefunden; alle vier Teilfragen im einen Durchgang abgearbeitet. Die zwei kleinen redaktionellen Klarstellungen betreffen keine tragende Lücke. Die unabhängige Rechnung prüft die beiden beauftragten globalen Zeugen und genau einen optionalen lokalen Zeugen. Es wurden weder F5 noch weitere Forschungsrichtungen bearbeitet, kein Repo verändert. Empfehlung: Lemma E und Satz L als B übernehmen und den starren Bereich (R) für q≥4 als leer markieren. Lemma Z unterhalb bzw. außerhalb (R) bleibt die offene Stelle. Nicht beauftragte Aussagen des Prüflings (z.B. Spektral-/Lloyd-Bemerkungen) sind durch diese Abnahme nicht automatisch mitgeprüft.

## Anhang: vollständiger Code und unveränderte Rohausgabe

Reproduktion (Python 3, nur Standardbibliothek): `python n0_mechanismus_check.py > n0_mechanismus_raw.txt 2>&1`. Der folgende Code ist der tatsächlich ausgeführte Code; das Protokoll ist die tatsächliche, unveränderte Ausgabe dieses Laufs, nicht aus Tabellen rekonstruiert.

### `n0_mechanismus_check.py`

```python
#!/usr/bin/env python3
from itertools import product, combinations
from collections import Counter, defaultdict

W1='''00000 00122 00211 01021 01102 01212 01220 02012 02110 02121 02201
10012 10120 10202 10221 11022 11111 11200 12001 12020 12102 12210
20021 20101 20112 20210 21002 21010 21120 21201 22011 22100 22222'''
W2='''00022 00110 00201 01011 01120 01200 01212 02000 02102 02111 02221
10011 10100 10121 10202 11002 11020 11112 11221 12001 12122 12210
20000 20112 20211 20220 21010 21101 21222 22012 22021 22120 22202'''

def check(label,q,n,words,rigid=False):
    S={tuple(map(int,w)) for w in words.split()}
    P=list(product(range(q),repeat=n))
    def key(x,I):
        return (I,tuple(-1 if i in I else a for i,a in enumerate(x)))
    def build(r):
        d=defaultdict(set)
        for I in combinations(range(n),r):
            for x in P: d[key(x,I)].add(x)
        return d
    L,F=build(1),build(2)
    occ={l:len(A&S) for l,A in L.items()}
    size={f:len(A&S) for f,A in F.items()}
    H={f for f in F if size[f]>=2}
    assert max(occ.values())==1 and min(size.values())>=1
    dirs={x:[key(x,(i,)) for i in range(n) if occ[key(x,(i,))]] for x in P if x not in S}
    t={x:len(v) for x,v in dirs.items()}
    assert max(t.values())<=2
    through=defaultdict(list)
    for f in H:
        I,_=f
        for x in F[f]:
            for i in I:
                l=key(x,(i,))
                if f not in through[l]: through[l].append(f)
    D={l:len(through[l]) for l in L}
    lam={l:sum(size[f]-1 for f in through[l]) for l in L}
    # Dimension-aware slack: the occupied formula is unchanged;
    # on empty lines the baseline is n-1 (all planes through the line).
    slack={l:(q-1 if occ[l] else 2*q-(n-1))-lam[l] for l in L}
    count={l:Counter(t[x] for x in A if x not in S) for l,A in L.items()}
    for l in L:
        c=count[l]
        if occ[l]: assert c[0]==0 and c[2]==lam[l] and c[1]==slack[l]
        else: assert c[2]-c[0]==n-1-q+lam[l] and c[1]+2*c[0]==slack[l]
        assert slack[l]>=0
    src={(x,f) for x,v in dirs.items() if len(v)==1 for f in through[v[0]]}
    target={(x,l) for l,A in L.items() if not occ[l] and D[l]>=1 for x in A if t[x]==1}
    image=[]
    for x,f in sorted(src):
        i=dirs[x][0][0][0]
        j,=set(f[0])-{i}
        l=key(x,(j,))
        assert (x,l) in target
        assert key(x,tuple(sorted((i,j))))==f
        image.append((x,l))
    assert len(set(image))==len(src)
    active_empty=[l for l in L if not occ[l] and D[l]>=1]
    a=sum(D[l]*slack[l] for l in L if occ[l])
    b=2*sum(count[l][0] for l in active_empty)
    c=sum(slack[l] for l in active_empty)
    assert a==len(src) and c-b==len(target) and a+b<=c
    print(f'{label}: q={q} n={n} N={len(S)} words={" ".join("".join(map(str,x)) for x in sorted(S))}')
    print('  faces',sorted(Counter(size.values()).items()),'types',[(i,Counter(t.values())[i]) for i in range(3)])
    print('  occupied D histogram',sorted(Counter(D[l] for l in L if occ[l]).items()))
    print('  empty D histogram',sorted(Counter(D[l] for l in L if not occ[l]).items()))
    print('  active occupied (D,lambda,slack)',sorted(Counter((D[l],lam[l],slack[l]) for l in L if occ[l] and D[l]).items()))
    print('  active empty (D,lambda,slack)',sorted(Counter((D[l],lam[l],slack[l]) for l in active_empty).items()))
    print('  C1 dimension-aware: checked lines',len(L),'violations 0')
    print('  injection source/image/target',len(src),len(set(image)),len(target),'unused',len(target-set(image)))
    print('  E terms A,B,C',a,b,c,'gap C-A-B',c-a-b)
    if rigid:
        assert n==q+2 and all(3*size[f]>q+2 for f in H)
        assert all(v in (0,2) for v in D.values())
        for l in L:
            if D[l]: assert len({size[f] for f in through[l]})==1
        for f in H:
            lines=[l for l in L if f in through[l]]
            assert len(lines)==2*q and sum(occ[l] for l in lines)==2*size[f]
        h=sum((3*size[f]-q)*(q-2*size[f]+1) for f in H)
        assert h==a-c and h+b<=0
        Q=build(3); cross=Counter(); o_sum=0
        for u,A in Q.items():
            hs=[f for f in H if F[f]<=A]
            if not hs: assert len(A&S)==q; continue
            assert len(hs)==3 and len({f[0] for f in hs})==3
            assert len({size[f] for f in hs})==1
            centre,=set.intersection(*(F[f] for f in hs))
            o=sum(bool(F[f]&F[g]&S) for f,g in combinations(hs,2))
            tau=int(centre in S); m=size[hs[0]]
            assert 2*m<=q-1+o-tau and o-tau<=2
            cross[(m,tau,o)]+=1; o_sum+=o
        assert 3*sum(cross.values())==q*len(H)
        assert o_sum==sum(size[f] for f in H)
        assert (2*q-3)*sum(size[f] for f in H)<=q*(q-1)*len(H)
        print('  R and Drob confirmed; H',len(H),'L face sum',h,'L1 total',h+b)
        print('  W cross (m,tau,o)',sorted(cross.items()),'sum o',o_sum)
        assert (a,b,c,h)==(0,0,0,0)
    else:
        # What would go wrong if the global slack were blindly used locally?
        bad=sum(count[l][1]+2*count[l][0]!=q-1-lam[l] for l in L if not occ[l])
        wrong_b=sum(2*count[l][0] for l in active_empty)
        wrong_c=sum(q-1-lam[l] for l in active_empty)
        print('  local max m',max(size.values()),'2m > q+1',2*max(size.values())>q+1)
        print('  wrongly transplanted global C1 failures',bad,'global slack E terms',a,wrong_b,wrong_c)
        assert 2*max(size.values())>q+1
    print('  PASS')

if __name__=='__main__':
    check('F4-A ca-tools projection',3,5,W1,True)
    check('F4-A solver witness',3,5,W2,True)
    check('local overload',4,3,'000 110 220 031 312 233')
    print('ALL CHECKS PASSED')

```

### `n0_mechanismus_raw.txt`

```text
F4-A ca-tools projection: q=3 n=5 N=33 words=00000 00122 00211 01021 01102 01212 01220 02012 02110 02121 02201 10012 10120 10202 10221 11022 11111 11200 12001 12020 12102 12210 20021 20101 20112 20210 21002 21010 21120 21201 22011 22100 22222
  faces [(1, 210), (2, 60)] types [(0, 0), (1, 90), (2, 120)]
  occupied D histogram [(0, 45), (2, 120)]
  empty D histogram [(0, 180), (2, 60)]
  active occupied (D,lambda,slack) [((2, 2, 0), 120)]
  active empty (D,lambda,slack) [((2, 2, 0), 60)]
  C1 dimension-aware: checked lines 405 violations 0
  injection source/image/target 0 0 0 unused 0
  E terms A,B,C 0 0 0 gap C-A-B 0
  R and Drob confirmed; H 60 L face sum 0 L1 total 0
  W cross (m,tau,o) [((2, 0, 2), 60)] sum o 120
  PASS
F4-A solver witness: q=3 n=5 N=33 words=00022 00110 00201 01011 01120 01200 01212 02000 02102 02111 02221 10011 10100 10121 10202 11002 11020 11112 11221 12001 12122 12210 20000 20112 20211 20220 21010 21101 21222 22012 22021 22120 22202
  faces [(1, 210), (2, 60)] types [(0, 0), (1, 90), (2, 120)]
  occupied D histogram [(0, 45), (2, 120)]
  empty D histogram [(0, 180), (2, 60)]
  active occupied (D,lambda,slack) [((2, 2, 0), 120)]
  active empty (D,lambda,slack) [((2, 2, 0), 60)]
  C1 dimension-aware: checked lines 405 violations 0
  injection source/image/target 0 0 0 unused 0
  E terms A,B,C 0 0 0 gap C-A-B 0
  R and Drob confirmed; H 60 L face sum 0 L1 total 0
  W cross (m,tau,o) [((2, 0, 2), 60)] sum o 120
  PASS
local overload: q=4 n=3 N=6 words=000 031 110 220 233 312
  faces [(1, 7), (2, 4), (3, 1)] types [(0, 18), (1, 26), (2, 14)]
  occupied D histogram [(0, 1), (1, 12), (2, 5)]
  empty D histogram [(0, 15), (1, 12), (2, 3)]
  active occupied (D,lambda,slack) [((1, 1, 2), 9), ((1, 2, 1), 3), ((2, 2, 1), 2), ((2, 3, 0), 3)]
  active empty (D,lambda,slack) [((1, 1, 5), 11), ((1, 2, 4), 1), ((2, 2, 4), 2), ((2, 3, 3), 1)]
  C1 dimension-aware: checked lines 48 violations 0
  injection source/image/target 25 25 32 unused 7
  E terms A,B,C 25 38 70 gap C-A-B 7
  local max m 3 2m > q+1 True
  wrongly transplanted global C1 failures 30 global slack E terms 25 38 25
  PASS
ALL CHECKS PASSED
```
