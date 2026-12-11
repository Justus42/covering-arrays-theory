# BRÜCKE-TILING — Störungsfassung des Diskrepanzvergleichs, aber kein skalierender Gewinn

**Ergebnis:** Die Reduktion auf inklusionsminimale 2-flächenlochfreie Mengen ist bewiesen. Eine explizite Störungsfassung von Grishin–Zabokritskiys Theorem 4.2 gilt sogar für jede Kardinalität N=b+s und ohne Minimalitätsannahme. Sie liefert jedoch keine obere Schranke für den benötigten Diskrepanzüberschuss. KV-H und Lemma Z bleiben offen. Die Abbruchregel greift an genau dieser Stelle. Die gesondert vorgeschriebene endliche Kontrolle ist vollständig durchgeführt: alle 59 echten Pilot-Schichten sind bereits inklusionsminimal, während sich bei der früheren Teilwürfel-Gegenfamilie sämtliche Defekte durch Minimierung beseitigen lassen.

## 0. Lesestand

Repo `Justus42/covering-arrays-theory`, Zweig `claude/synthese-kv`, fixierter Commit [`e428a39e80eda218754e33d8e1d8db07351cdc30`](https://github.com/Justus42/covering-arrays-theory/commit/e428a39e80eda218754e33d8e1d8db07351cdc30). Gelesene Lesebasis (Pfade unter `docs/fernziel/`):

- `AUFTRAG_CHATGPT_BRUECKE_TILING.md` (Blob `ec6b14f3fc247a3ef827e4cea24789f52d3c5943`);
- `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §§3,5 (Blob `205b2c0ff7a41298cab7277cb6269c2bc3cf2a16`);
- `R3_TQ_LITERATUR_KVQ_CHATGPT.md` (Blob `3d6427fe0783d14dfd69ca41792c1f915c73cf31`);
- `R3_TQ_GEGENLESE_KV_CHATGPT.md` §§1,6 (Blob `f7919ae9ea035ad7deb42948ed0cd19ba2fcb0df`);
- `claude/R3_TQ_KV_FABLE.md` §2 (Blob `52b140601faef316be08d91ddfe9497e21c710ca`).

Pilot-Eingaben aus dem zuvor gelesenen `R3_TQ_KV_PILOT_CHATGPT.md`: vollständige verlustfreie Kodierung im Code unten, FNV-Prüfsummen `5db70234`, `c1a300af`. Es handelt sich nicht um neu heruntergeladene Originalarrays.

**Primärquelle:** Valery (Binyamin) Grishin und Aryeh Lev Zabokritskiy (Yohananov), *Quantitative Tiling Stability From Quadratic Discrepancy In Hamming Spaces*, [arXiv:2608.25716v3](https://arxiv.org/abs/2608.25716v3), 5. November 2026, 39 PDF-Seiten. Der direkte arXiv-Abruf war nicht zugänglich; der [vollständige PDF-Text über einen Spiegel](https://arxiv.cnoctave.top/pdf/2608.25716) war verfügbar, einschließlich des Versionsstempels. Aus dem Volltext geprüft: §§1–4 (insbesondere Lemma 2.1, Proposition 3.2, Lemmas 3.4/3.6, Theorems 4.1/4.2, Proposition 4.3), §7.3, Schlussdiskussion §8 und die relevanten Ableitungen in Appendix A; die anderen Zweige des Papers (Mehrfehler-, Repetitions- und Golay-Parameter) sind nicht Gegenstand einer unabhängigen Beweisabnahme. Die Seiten 4, 9–11, 25–26 wurden zusätzlich als PDF-Seitenbilder geprüft. Alle nachfolgenden Satznummern beziehen sich auf v3. Keine Behauptung über Literaturpriorität der neuen Störungsrechnung.

Notation: n=q+1, b=q^(q−1), M=q^n=q²b, J=binom(n,2), N=|T|=b+s, u=q²s, m(x)=|T∩B₁(x)|, h=#{x:m(x)=0}, E=Σ(m(x)−1)_+, Φ=Σ(m(x)−1)². Lochfreiheit ohne Zusatz meint stets vollständige 2-Flächenüberdeckung, nicht Radius-1-Überdeckung. P_i zählt geordnete verschiedene T-Paare im Abstand i; A_i=P_i/N für i≥1. Q(T) bezeichnet das Quadratmoment der Flächenüberschüsse aus KV, nicht den Dualvektor des Papers.

## 1. Inklusionsminimalität (Beweis)

### 1.1 Reduktion

Für T'⊆T gilt punktweise m_{T'}≤m_T und somit H(T)⊆H(T'), h(T)≤h(T'). Entferne sukzessive einen Punkt, sofern alle 2-Flächen weiterhin getroffen werden. Endlichkeit garantiert einen Endzustand T' mit keiner zulässigen Einpunktlöschung; dies ist äquivalent zur Inklusionsminimalität, weil Lochfreiheit monoton aufwärts ist. In einer festen Orientierung gibt es b disjunkte Flächen, also N'≥b und 0≤s'≤s. Für jedes feste C₀ bleibt T' im Fenster s'≤C₀b/q². Eine uniforme KV-H-Schranke für die minimalen Mengen impliziert daher KV-H für alle Mengen. Umgekehrt ist die Teilklasse enthalten. **Die Reduktion ist exakt.** Für E gilt diese Monotonie nicht in derselben Richtung; man reduziert h und benutzt erst dann E=h+q²s.

### 1.2 Struktur und Grenzen

Jeder Punkt p einer inklusionsminimalen Menge hat eine private 2-Fläche F mit T∩F={p}; dies ist auch hinreichend. Ist {i,j} die freie Koordinatenmenge dieser Fläche, so fehlen für p alle Nachbarn im Abstand 1 mit Änderung in i oder j sowie alle Abstand-2-Nachbarn mit Differenzmenge {i,j}. Andere Abstand-1- und Abstand-2-Paare bleiben erlaubt. Insbesondere ist eine private 2-Fläche kein privater Hammingball: weder m(p)=1 noch m(x)≤2 überall folgt daraus.

Je Orientierung gilt Σ_F(m_F−1)=s und über alle Orientierungen Σ_F(m_F−1)=Js. Zähle für p∈T die nichtprivaten Orientierungen d(p). Dann gilt

`Σ_p d(p)=Σ_{F:m_F≥2}m_F≤2Js`,

und Minimalität liefert zusätzlich d(p)≤J−1 für jeden Punkt. Im billigen Fenster ist der Mittelwert höchstens `(1+1/q) C₀` (durch N≥b). Das lässt dennoch O(b) Inzidenzen zu; eine kleine Zahl nichtprivater Orientierungen pro Punkt ist keine Schranke für die Zahl anderer Punkte darin. Es gibt keine daraus gerechtfertigte Schranke m_F=o(q), keine Mindestdistanzannahme und keine begründete Kontrolle der schweren Flächen. In §3 sind insbesondere minimale q=4-Schichten mit P₁>0 und P₂>0 explizite endliche Gegenbeispiele gegen einen allgemeinen Mindestabstand ≥2 bzw. ≥3. Auch Φ und E sind dort positiv.

**Negativkontrolle analytisch:** Die frühere Gegenfamilie T=C∪D mit perfektem C und D als Teilwürfel (q−3 freie Koordinaten, vier fest auf 0) besitzt sogar *eindeutig* den minimalen Teilcover C: Ist p∈C\D, gibt es eine freie Koordinate des Teilwürfels (q≥5 sogar zwei); die 2-Fläche mit zwei solchen freien Koordinaten hält mindestens eine von 0 verschiedene der vier festen Koordinaten fest und trifft D daher nicht. Ist p∈C∩D, wähle zwei der vier festen Koordinaten als freie 2-Flächenrichtungen; D trifft diese Fläche nur in p. Da C jede 2-Fläche genau einmal trifft, bleibt jeder Punkt von C in T privat. Folglich kann kein C-Punkt entfernt werden, während jeder Zusatzpunkt außerhalb C redundant bleibt. Nach jeder vollständigen Minimierung ist T'=C, Φ=E=h=Q=0. Das widerlegt nicht KV-H; auch eine auf minimale T beschränkte Φ-Vermutung ist durch diese Familie nicht widerlegt.

## 2. Brücke: Kardinalitätsstörung (Beweis der Vergleichsungleichung; skalierende obere Schranke offen)

### 2.1 Die richtige Zentrierung

Lemma 2.1, (5)–(10) im Paper verwendet (3), N V₁=M, wesentlich. Für N=b+s gilt statt dessen Σm=M+u. Eigenständiges Ausmultiplizieren (Ballintersektionen q bzw. 2 bei Abstand 1 bzw. 2 wie in Lemma 3.6, (31)) ergibt

`E=h+u`,

`Φ=qP₁+2P₂−u = 2h+u+Σ_{m(x)≥2}(m(x)−1)(m(x)−2)`.

Für die spektrale Rechnung zentriere auf den Mittelwert α=N/b=1+u/M. Definiere

`Ψ=Σ_x(m(x)−α)²=Φ−u²/M`.

Das Radius-1-Summand der Diskrepanz aus (1) ist genau Ψ/N². Die Definition der Gesamtdiskrepanz gilt bei jedem N. In der Terminologie von §7.3 ist im Fenster und für hinreichend große q das bestmögliche ganzzahlige Referenzprofil eine 1/2-Multiplizität, mit u Zweien und M−u Einsen (nur als Profil, keine Realisierbarkeit als Code behauptet). Seine zentrierte Quadratsumme ist u−u²/M. Daher definiere den Profilüberschuss

`Ξ=Ψ−(u−u²/M)=Φ−u=2h+Σ_{m(x)≥2}(m(x)−1)(m(x)−2)≥2h`.

Für 0≤u≤M ist Ξ≥0 genau die Abweichung vom ganzzahligen Minimalprofil; die algebraische Identität und Nichtnegativität gelten sogar für größere u. Im billigen Fenster ist u=O(b), u²/M=O(b/q²). Eine uniforme Schranke Ξ=o(qb) wäre äquivalent zu Φ=o(qb) und zu Ψ=o(qb), aber nur *hinreichend* für KV-H: die hohen Mehrfachüberdeckungen im letzten Summanden sind ein möglicher zusätzlicher Verlust. E=o(qb) ist dagegen wegen E=h+u exakt gleichwertig mit KV-H. Für smoothing gilt in der veränderten Kardinalität χ²= M Ψ/(N²q⁴), nicht Φ/M (eigene Rechnung aus der Ausgangsverteilung m/(Nq²)); TV ist nicht mehr einfach h/M. Keine Anwendung der Gleichkardinalitätsformeln (8)–(10) ohne Änderung.

### 2.2 Störungsfassung von Theorem 4.2

**Beweis (neue Herleitung aus den Volltextidentitäten).** Schreibe a_w=A_w^⊥≥0 für w≥1 wie in (19); W(w) aus (20) ist die Quadratsumme der Ball-Fourierkoeffizienten, äquivalent die Koeffizientennorm von `(1+(q−1)z)^(n−w)(1−z)^(w−1)` nach (23). Der Lloyd-Nullpunkt ist k=q in der hier betrachteten Länge. Setze a=W(q−1)−W(q), κ=κ_{n,q} aus (37)/(38), ρ=ρ^{(1)}_{n,q} aus (39). Die lokalen Spektralungleichungen des Papers (41) und (39) betreffen nur W und gelten unabhängig von N; nach Proposition 4.3, (44), ist a≥κ≥q². (Der Buchstabe a ohne Index ist hier die Steigung des Minoranten, nicht eine Farbe.)

Entscheidend ist der Ersatz von Lemma 3.6, (28)–(32). Aus den kardinalitätsfreien Identitäten (26)/(27) mit j=1 folgt mit R=M/N:

`Σ_{w≥1} a_w=R−1`,

`Σ_{w≥1} w a_w=(R/q)(q²−1−A₁)`,

also

`L:=Σ_{w≥1}(w−q)a_w=q−R(1+A₁)/q=q s/N−R A₁/q`.

Anders als (29) hat L einen positiven Massenterm. Die Erweiterung von (22) auf die zentrierte Ψ liefert (durch Parseval ohne konstanten Fourierkoeffizienten)

`B₂:=Σ_{w≥1}(w−q)²a_w=M Ψ/(q²N²)`.

Alternativ folgt die letzte Gleichung aus der veränderten Paarbilanz in §2.1. Die Diskrepanz selbst erfüllt nach (21) für jedes N

`M D^{L₂}(T)=Σ_{w≥1} W(w)a_w`.

Setze den kardinalitätsangepassten algebraischen Benchmark

`δ_N=(R−1)W(q)/M`.

Für N=b ist dies genau δ=δ^(1)_{n,q} aus (34); allgemein δ_N=δ−W(q)s/(bN). Damit lautet das Analogon zu (42) exakt

`M(D^{L₂}(T)−δ_N)=Σ_{w≥1} a_w[W(w)−W(q)]`.

Schreibe t=w−q. Der Minorant (41) besagt W(w)−W(q)≥κt²−(a−κ)t. Summieren und die neuen Momente einsetzen:

`M(D−δ_N) ≥ κ B₂−(a−κ)L`

`= κ M Ψ/(q²N²) − (a−κ) q s/N + (a−κ) R A₁/q`.

Da A₁≥0, folgt mit der bekannten Größe `c_s=(a−κ)q s/(NM)` die **Störungsfassung**

`κ Ψ/(q²N²) ≤ D−δ_N+c_s`,

`D−δ_N ≤ ρ Ψ/N²`.

Die zweite Ungleichung folgt direkt aus dem punktweisen Majoranten (39), wie im Originalbeweis. Für s=0 sind c_s=0, Ψ=Φ, δ_N=δ: exakt (40). Der Beweis setzt weder Körperstruktur der Menge, Mindestdistanz, vollständige Flächenüberdeckung noch Inklusionsminimalität voraus. Die abelsche Gruppenstruktur des Alphabets dient nur der Fourierdarstellung (oder man arbeitet direkt im Assoziationsschema). Eine positive obere Diskrepanzschranke folgt dadurch noch nicht.

Mit dem gewählten 1/2-Profil kann man die untere Benchmark nochmals anheben:

`δ_* := δ_N−c_s+κ(u−u²/M)/(q²N²)`.

Dann gilt sogar

`D−δ_* ≥ κ Ξ/(q²N²) + (a−κ) A₁/(qN) ≥ 2κ h/(q²N²)`.

Dies ist eine gültige Vergleichsungleichung zur korrigierten Kardinalität, keine Aussage, dass δ_* von einem Code angenommen wird oder das tatsächliche Minimum ist. Sie ist auch keine Lösung des weitergehenden Profilproblems des Papers in §7.3: dort geht es um die Minimierung der totalen Diskrepanz bei anderer Kardinalität. Hier entsteht nur ein expliziter unterer Benchmark.

### 2.3 Der fehlende obere Schritt

**Status: offen; Abbruch.** Für den Tiling-Ansatz genügte jetzt im billigen Fenster eine uniforme obere Schranke für *minimale* 2-flächenlochfreie T

`D^{L₂}(T)−δ_* = o(κ/(q b))`.

Denn q²N²/(2κ) mal diese Größe ist o(qb) (N/b=1+O(q⁻²)). Diese Skala hängt von q und dem tatsächlichen κ ab; weder ein bloßes o(1) für D noch eine Aussage über das Minimum von D unter allen N-Mengen genügt. Die Ungleichung aus dem Paper und ihre Störungsfassung zeigen in die andere Richtung: sie *unterbieten* D durch den Defekt und stellen keine obere Schranke für D aus s bereit.

Konkrete Stelle: Nach Ersetzen der beiden Gleichkardinalitätsschritte (29) und (42) bleibt in (41) bzw. im summierten Minoranten die linke Seite D−δ_* als unbekannte Größe. Die vollständige 2-Flächenüberdeckung fixiert nur den ersten Moment Js. Die genaue Projektion/Fourier-Identität aus Fable §2.3 (auf den normierten Dualvektor umgeschrieben) lautet

`Σ_{w=1}^{q−1} binom(n−w,2) a_w = (b Q(T)−J s²)/N²`.

Die quadratische Projektionmasse Q wird also nicht durch s allein ausgerechnet. Der allgemein gültige Paarzusammenhang ist

`Q+Js=qP₁+P₂`,

`Φ+u=qP₁+2P₂≤2(Q+Js)`.

Mit der trivialen Flächenkapazität m_F≤q² bekommt man lediglich Q≤(q²−1)Js und Φ≤2q²Js−u=O(q⁴s). Die Privatflächenbedingung aus §1.2 kontrolliert Inzidenzen, liefert in dieser Rechnung keine kleinere obere Schranke für Q oder die hohe Ballvielfachheit. Insbesondere wäre es zirkulär, in die obere Seite des Störungsvergleichs bereits Ψ=o(qb) einzusetzen, um daraus erneut Ψ=o(qb) zu gewinnen. Dass KV-Q ohne Minimalität sogar falsch ist, wurde analytisch nachgewiesen; über seine minimale Variante wird hier kein Wahrheitsurteil gefällt.

**Verfügbare Schranke für h (Beweis; nur alte Ordnung).** Zur Kontrolle, dass die stärkere Flächenkapazität m_F≤q nicht stillschweigend eingeführt wird, lässt sich direkt der bereits bekannte Geradenansatz verwenden: Sei L₁ die Anzahl belegter Geraden über alle Richtungen und p=L₁−nb≥0. Pro Richtung gibt es mindestens b belegte Geraden, denn die b 2-Flächen einer Orientierung mit dieser Richtung sind getroffen. Für x∉T sei t(x) die Zahl belegter Richtungen durch x und V=Σ_{x∉T}(t(x)−1)_+. Dann folgt aus Σ_{x∉T} t(x)=qL₁−nN und |T^c|=M−N exakt h=V+q(s−p). Für eine 2-Fläche F mit m_F Punkten und a_F,b_F belegten Geraden in den zwei Richtungen gibt es a_F b_F−m_F Punkte außerhalb T, an denen beide Richtungen belegt sind. Folglich V≤Σ_F(a_F b_F−m_F)≤qJs: Die letzte Ungleichung gilt für m≤q über a_F b_F≤m², für m≥q über a_F b_F≤qm. Also

`h≤(qJ+q)s=Θ(q³s)`.

Im Fenster ergibt das nur O(qb), nicht o(qb). Die Tiling-Störungsfassung hat somit den *formalen Kardinalitätsübergang* geliefert, aber den *kombinatorischen oberen Diskrepanzschritt* nicht geschlossen. Dies ist die genaue Abbruchstelle. Kein neuer Konstantenangriff, keine Annahme von Linearität oder Mindestdistanz, kein Rang-5-Pilot. Die folgende Rechnung dient ausschließlich der verlangten endlichen Kontrolle, nicht einem weiteren Forschungsangriff.

## 3. Endliche Kontrolle (Messung, keine Asymptotik)

Verfahren: jede 2-Flächenbelegung direkt prüfen; greedy minimieren, wobei die Zähler aller (n−2)-Projektionen exakt aktualisiert werden. Für die Hammingkontrollen zunächst die hinzugefügten Punkte löschen (bekannter Teilcover); für die echten Schichten rein lexikographische Reihenfolge. Eine einmal private Fläche bleibt bei Löschungen privat. Eine zusätzliche unabhängige Prüfung nach Minimierung zählt für jeden verbleibenden Punkt die Singleton-Flächen und verlangt mindestens eine. Die Löschreihenfolge ist explizit, kein Optimierungsanspruch.

Diskrepanz D nach (1) exakt rational: aus ganzzahligen Sphärenzählungen d=0,...,n entstehen Ballzählungen durch kumulative Summation. Für jede Radiusgröße V_t wird Σm_t²/N²−V_t²/M addiert. Die Sphärenzählungen erfolgen durch sukzessives Falten über jede Koordinate, kein numerischer FFT-Fehler. Unabhängig wird der MacWilliams-Delsarte-Transform aus der geordneten Paarverteilung mittels ganzzahliger Krawtchoukpolynome bestimmt. Kontrolliert werden die beiden geänderten Momente, Parseval, die veränderte Paarbilanz, die Flächen-Paar-Identität, beide Seiten des Störungsvergleichs und der angehobene Profilbenchmark. Alle Rechnungen exakt (Python-Fraction; Ganzzahlarrays bei diesen kleinen Parametern).

### 3.1 Hamming und Negativkontrolle

| q | Zusatzpunkte | s vorher | h vorher | E vorher | Φ vorher | s, h, E, Φ nachher |
|---:|---:|---:|---:|---:|---:|---|
| 3 | 0 / 1 / 2 / 3 | 0/1/2/3 | 0 | 0/9/18/27 | 0/9/24/41 | 0,0,0,0 |
| 4 | 0 / 1 / 2 / 3 | 0/1/2/3 | 0 | 0/16/32/48 | 0/16/40/72 | 0,0,0,0 |
| 5 | 0 / 1 / 2 / 3 | 0/1/2/3 | 0 | 0/25/50/75 | 0/25/60/105 | 0,0,0,0 |
| 5 | Teilwürfel | 24 | 0 | 600 | 2256 | 0,0,0,0 |

Die Negativkontrolle hat Q=1648, Φ=2256 vor und Q=Φ=0 nach Minimierung; die lexikographische Alternative liefert ebenfalls C. D wird dabei von 43270224408/6581265625 auf δ=17808/15625 reduziert. Das ist der endliche Spezialfall der eindeutigen Minimalitätsrechnung in §1.2; das allgemeine Resultat dort ist analytisch, nicht extrapoliert. Alle Hammingcodes mit Zusatzpunkten liegen bereits im Hamming-Covering-Fall h=0, was die Notwendigkeit der getrennten Ausweisung von h, E und Φ zeigt.

### 3.2 Echte Pilot-Arrays

| Array | Schichten | bereits minimal | durch Minimierung geänderte Schichten | Ergebnis |
|---|---:|---:|---:|---|
| CA(340;4,6,4) | 24 | 24 | 0 | alle Identitäten bestanden |
| CA(4250;5,7,5) | 35 | 35 | 0 | alle Identitäten bestanden |

Beispiel q=4, i=1, a=0: N=87, s=23, h=71, E=439, Φ=596, Q=268, P₁=8, P₂=466. Die Schicht ist bereits minimal. Die unkorrigierte Differenz zum perfekten Benchmark ist sogar negativ: D−δ=−6457/121104. Das ist ein konkreter Gegenbeleg gegen die **unveränderte** Übernahme von Theorem 4.1 auf beliebiges N>b, auch unter Inklusionsminimalität. Es ist kein asymptotisches Gegenbeispiel im billigen Fenster. Die korrigierte Differenz D−δ_N+c_s=7447/15138 ist positiv und erfüllt die bewiesene Schranke. q=5, i=6, a=3 ist die perfekte Schicht mit s=h=Φ=0. Die anderen Schichten besitzen überwiegend viel größeren Überschuss als das billige Fenster mit C₀=1. Kein asymptotischer Beleg oder Gegenbeleg für KV-H aus diesen Messungen.

In der Rohausgabe steht `removable` für die Zahl Punkte ohne private Fläche im jeweiligen aktuellen T (nicht die maximal gleichzeitig löschbare Anzahl), `D-delta` für den Vergleich mit (34), `corrected_gap` für D−δ_N+c_s. Der noch weiter korrigierte Profilvergleich wird im Code assert-geprüft. Alle 59 Schichten sind vollständig ausgewiesen, keine Mittelung ersetzt Einzelwerte.

## 4. Abnahme und Abschluss

| Stelle | Urteil | Status |
|---|---|---|
| Reduktion auf inklusionsminimale T | exakt, via Monotonie von h | Beweis |
| Private Fläche je Punkt und Inzidenzbilanz | korrekt; keine Mindestdistanz folgt | Beweis |
| Teilwürfel-Gegenfamilie nach Minimierung | eindeutig C, sämtliche Defekte verschwinden | Beweis + Code |
| Lemma 2.1 bei N=b+s | Massenterm u und Zentrierung notwendig | Beweis |
| Störungsfassung von Thm. 4.2 | bewiesen mit δ_N, c_s und Ψ; Profilbenchmark δ_* | Beweis |
| Unveränderte Thm.-4.1-Ungleichung bei N>b | falsch im Allgemeinen; q=4-Schicht | widerlegt (endlicher Zeuge) |
| D−δ_* = o(κ/(qb)) aus Minimalität und Flächenüberdeckung | nicht hergeleitet | offen |
| KV-H / Lemma Z | kein skalierender Gewinn | offen |

**Empfehlung:** Den Kardinalitätsübergang als nützlichen, sauber normierten Vergleichssatz ablegen, nicht als Beweis von KV-H. Der eigentliche fehlende Satz ist eine obere Kontrolle der Diskrepanz (oder unmittelbar von E bzw. h) für alle minimalen kurzen Arrays; das Paper liefert diese nicht. Die 59 Pilot-Schichten zeigen, dass Minimalität keineswegs nur eine Formalität ist, die alle problematischen Überlappungen automatisch beseitigt. Keine weitere Konstantenjagd; kein neuer Suchlauf über lange Arrays. Keine Repoänderung.

## 5. Vollständiger ausgeführter Python-Code

Aufruf: `python /mnt/data/bruecke_tiling.py > /mnt/data/bruecke_tiling_raw.txt 2>&1`. Python mit NumPy; keine Zufallsauswahl und keine Solver-Timeouts. Eingabekodierung und Feldarithmetik enthalten. Der finale Lauf endete mit PASS.

```python
import numpy as np
from itertools import product,combinations
from fractions import Fraction as F
from math import comb
Q4_HEX='''
0100200000040080820040010028041000010020040080000048080010000002
0408801002014020000200400800100000800100200000041200200100404800
0020040080000001001002004000000848001008001202400004008001002010
1000000200400800020440900100204020080004008001000020040080020001
0820040080080001100000020240080000048010010060802000000400800100
0040080010000002010020000004008082004001002804100001002004008000
1000100202404810040880100001402000020040080010000080010020000004
0004008001002000002004008000000100100200400000084800100800120240
4800100800120240000400800100200000200400800000010010020040000008
2000000400800100022044018000000410080002004008000004008001022010
0001002004088000004008001000001201002000000400808200400100200400
0080010020000004100800020042080004008010020140200002004008001000
0002004008001000008001002000000412080002004208000400801002014020
0010020040000008480000080012024000041080010020000028040080000001
0804008001002000200010040280010000200400800040111000000200480800
8200400100280410000100200400800000400800100000020100200000040080
'''
K5='0144100 0123400 1111100'
R5='0000000 0000023 0000042 0111134 0222204 0333301 0444403 0444412 0132420 0132442 0243031 0304114 0410201 0021313 0214322 0214340 0320433 0431024 0042101 0103210 0103243 0341202 0341221 0341240 0402332 0013444 0124011 0230113 0423120 0423142 0034230 0140304 0201441 0312013'
def parse(s):return [tuple(map(int,x)) for x in s.split()]
def fnv(S):
 h=2166136261
 for c in ''.join(''.join(map(str,p))+'\n' for p in sorted(S)).encode():h=((h^c)*16777619)&0xffffffff
 return f'{h:08x}'
def arrays():
 z=bytes.fromhex(Q4_HEX); S4=[p for i,p in enumerate(product(range(4),repeat=6)) if z[i//8]>>(i%8)&1]
 K={tuple(sum(c*b[j] for c,b in zip(cs,parse(K5)))%5 for j in range(7)) for cs in product(range(5),repeat=3)}
 S5=[tuple((x+y)%5 for x,y in zip(r,k)) for r in parse(R5) for k in K]
 assert fnv(S4)=='5db70234' and fnv(S5)=='c1a300af'
 return [(4,S4),(5,S5)]
def mul(q,a,b):
 if q!=4:return a*b%q
 c=0
 while b:
  if b&1:c^=a
  a<<=1
  if a&4:a^=7
  b>>=1
 return c
def hamming(q):
 def add(a,b):return a^b if q==4 else (a+b)%q
 C=set()
 for p in product(range(q),repeat=q+1):
  x=y=0
  for a,v in enumerate(p[:-1]):x=add(x,v);y=add(y,mul(q,a,v))
  if x==0 and add(y,p[-1])==0:C.add(p)
 return C
def tensor(T,q,n):
 a=np.zeros((q,)*n,dtype=np.int64);a[tuple(np.array(sorted(T)).T)]=1;return a
def minimize(T,q,n,priority=()):
 T=set(T); orient=list(combinations(range(n),n-2)); counts=[{} for _ in orient]
 def keys(p):return [tuple(p[j] for j in u) for u in orient]
 for p in T:
  for d,k in zip(counts,keys(p)):d[k]=d.get(k,0)+1
 assert all(len(d)==q**(n-2) for d in counts)
 for p in list(priority)+sorted(T):
  if p not in T:continue
  kk=keys(p)
  if all(d[k]>1 for d,k in zip(counts,kk)):
   T.remove(p)
   for d,k in zip(counts,kk):d[k]-=1
 assert all(any(d[k]==1 for d,k in zip(counts,keys(p))) for p in T)
 return T

def weights(q,n):
 W={}
 for w in range(1,n+1):
  c=[1]
  for a in [q-1]*(n-w)+[-1]*(w-1):
   z=[0]*(len(c)+1)
   for i,x in enumerate(c):z[i]+=x;z[i+1]+=a*x
   c=z
  W[w]=sum(x*x for x in c)
 a=W[q-1]-W[q];eta=min(F(W[w]-W[q]+a*(w-q),(w-q)*(w-q+1)) for w in W if w not in (q-1,q));k=min(a,eta)
 return W,a,k

def metrics(T,q,n):
 b=q**(n-2);M=q**n;N=len(T);s=N-b;u=q*q*s;J=comb(n,2)
 a=tensor(T,q,n);Q=0;bad=0;private=np.zeros_like(a)
 for ij in combinations(range(n),2):
  m=a.sum(axis=ij,keepdims=True);assert m.min()>=1
  Q+=int(((m-1)**2).sum());private+=m==1
 bad=int(((private==0)&(a==1)).sum())
 # Exact sphere convolution, using each coordinate once.
 spheres=[a]
 for j in range(n):
  z=[np.zeros_like(a) for _ in range(len(spheres)+1)]
  for d,p in enumerate(spheres):z[d]+=p;z[d+1]+=p.sum(axis=j,keepdims=True)-p
  spheres=z
 ball=a.copy();D=F(0);V=0
 for t,p in enumerate(spheres):
  if t:ball+=p
  V+=comb(n,t)*(q-1)**t
  assert int(ball.sum())==N*V
  D+=F(int((ball*ball).sum()),N*N)-F(V*V,M)
 B=a+spheres[1];h=int((B==0).sum());E=int(np.maximum(B-1,0).sum());phi=int(((B-1)**2).sum());P1=int((a*spheres[1]).sum());P2=int((a*spheres[2]).sum())
 assert E==h+u and phi==q*P1+2*P2-u and Q==q*P1+P2-J*s
 psi=F(phi)-F(u*u,M);ex=phi-u
 assert ex>=2*h and psi>=0
 # Independent exact MacWilliams-Delsarte transform from ordered pairs.
 pair=[int((a*v).sum()) for v in spheres]
 def C(i,j):return comb(i,j) if 0<=j<=i else 0
 dual={w:F(sum(pair[d]*sum((-1)**j*(q-1)**(w-j)*C(d,j)*C(n-d,w-j) for j in range(w+1)) for d in range(n+1)),N*N) for w in range(n+1)}
 assert dual[0]==1 and min(dual.values())>=0
 assert sum(dual[w] for w in range(1,n+1))==F(M,N)-1
 assert sum((w-q)*dual[w] for w in range(1,n+1))==F(q*s,N)-F(M*P1,q*N*N)
 assert sum((w-q)**2*dual[w] for w in range(1,n+1))==M*psi/(q*q*N*N)
 W,A,k=weights(q,n);assert D==sum(dual[w]*W[w] for w in W)/M
 delta=F((q*q-1)*W[q],M);deltaN=(F(M,N)-1)*W[q]/M
 correction=(A-k)*F(q*s,N*M);gap=D-deltaN+correction
 assert gap>=k*psi/(q*q*N*N)
 profile_gap=gap-k*(F(u)-F(u*u,M))/(q*q*N*N)
 assert profile_gap>=k*ex/(q*q*N*N)>=2*k*h/(q*q*N*N)
 # Generalized upper comparison (39): same spectral proof, changed baseline.
 rho=max(F(W[w]-W[q],q*q*(w-q)**2) for w in W if w!=q)
 assert D-deltaN<=rho*psi/(N*N)
 return (N,s,h,E,phi,Q,P1,P2,bad,D,D-delta,gap)
def check(label,T,q,priority=()):
 n=q+1;T=set(T);r=metrics(T,q,n);U=minimize(T,q,n,priority);v=metrics(U,q,n)
 assert v[8]==0 and v[2]>=r[2] and v[4]>=0
 print(label,'before',*r,'after',*v)
 return r,v
if __name__=='__main__':
 print('numpy',np.__version__)
 print('columns N s h E Phi Q P1 P2 removable D D-delta corrected_gap')
 for q in (3,4,5):
  C=hamming(q);assert len(C)==q**(q-1)
  check(f'Hamming q={q}',C,q)
  extra=sorted(set(product(range(q),repeat=q+1))-C)
  for j in (1,2,3):
   r,v=check(f'Hamming q={q} extras={j}',C|set(extra[:j]),q,extra[:j]);assert v[1]==v[4]==0
  if q==5:
   D={p+(0,)*4 for p in product(range(q),repeat=q-3)}
   r,v=check('negative q=5 cube',C|D,q,sorted(D-C));assert r[1]==24 and r[5]==1648 and v[1]==v[4]==0
   assert minimize(C|D,q,q+1)==C
   print('negative q=5 lexicographic order also returns C')
 for q,S in arrays():
  print('ARRAY',q,len(S),fnv(S));n=q+2;a=tensor(S,q,n)
  assert all(a.sum(axis=ij).min()>=1 for ij in combinations(range(n),2))
  changed=0
  for i in range(n):
   for c in range(q):
    T={p[:i]+p[i+1:] for p in S if p[i]==c};r,v=check(f'q={q} i={i+1} a={c}',T,q);changed+=r[0]!=v[0]
  print('changed',changed,'of',n*q)
 print('PASS')

```

## 6. Unveränderte Rohausgabe (stdout + stderr)

```text
numpy 2.3.5
columns N s h E Phi Q P1 P2 removable D D-delta corrected_gap
Hamming q=3 before 9 0 0 0 0 0 0 0 0 112/81 0 0 after 9 0 0 0 0 0 0 0 0 112/81 0 0
Hamming q=3 extras=1 before 10 1 0 9 9 6 2 6 1 3043/2025 3/25 43/150 after 9 0 0 0 0 0 0 0 0 112/81 0 0
Hamming q=3 extras=2 before 11 2 0 18 24 18 6 12 2 17602/9801 50/121 260/363 after 9 0 0 0 0 0 0 0 0 112/81 0 0
Hamming q=3 extras=3 before 12 3 0 27 41 28 8 22 3 1247/648 13/24 23/24 after 9 0 0 0 0 0 0 0 0 112/81 0 0
Hamming q=4 before 64 0 0 0 0 0 0 0 0 825/512 0 0 after 64 0 0 0 0 0 0 0 0 825/512 0 0
Hamming q=4 extras=1 before 65 1 0 16 16 10 2 12 1 729221/432640 1003/13520 179/1690 after 64 0 0 0 0 0 0 0 0 825/512 0 0
Hamming q=4 extras=2 before 66 2 0 32 40 28 6 24 2 1049689/557568 4727/17424 727/2178 after 64 0 0 0 0 0 0 0 0 825/512 0 0
Hamming q=4 extras=3 before 67 3 0 48 72 54 12 36 3 5037153/2298368 41679/71824 6039/8978 after 64 0 0 0 0 0 0 0 0 825/512 0 0
Hamming q=5 before 625 0 0 0 0 0 0 0 0 17808/15625 0 0 after 625 0 0 0 0 0 0 0 0 17808/15625 0 0
Hamming q=5 extras=1 before 626 1 0 25 25 15 2 20 1 1770979327/1530765625 210779/12246125 48228/2449225 after 625 0 0 0 0 0 0 0 0 17808/15625 0 0
Hamming q=5 extras=2 before 627 2 0 50 60 40 6 40 2 387953578/323296875 155906/2586375 33742/517275 after 625 0 0 0 0 0 0 0 0 17808/15625 0 0
Hamming q=5 extras=3 before 628 3 0 75 105 75 12 60 3 3908926011/3081125000 3178647/24649000 672279/4929800 after 625 0 0 0 0 0 0 0 0 17808/15625 0 0
negative q=5 cube before 649 24 0 600 2256 1648 232 848 24 43270224408/6581265625 286155816/52650125 57835512/10530025 after 625 0 0 0 0 0 0 0 0 17808/15625 0 0
negative q=5 lexicographic order also returns C
ARRAY 4 340 5db70234
q=4 i=1 a=0 before 87 23 71 439 596 268 8 466 0 6037801/3875328 -6457/121104 7447/15138 after 87 23 71 439 596 268 8 466 0 6037801/3875328 -6457/121104 7447/15138
q=4 i=1 a=1 before 85 21 67 403 540 244 8 422 0 6201233/3699200 7519/115600 8303/14450 after 85 21 67 403 540 244 8 422 0 6201233/3699200 7519/115600 8303/14450
q=4 i=1 a=2 before 83 19 64 368 476 212 6 378 0 5531329/3527168 -4753/110224 5911/13778 after 83 19 64 368 476 212 6 378 0 5531329/3527168 -4753/110224 5911/13778
q=4 i=1 a=3 before 85 21 68 404 540 236 4 430 0 5511057/3699200 -14049/115600 5607/14450 after 85 21 68 404 540 236 4 430 0 5511057/3699200 -14049/115600 5607/14450
q=4 i=2 a=0 before 85 21 67 403 544 246 8 424 0 5848977/3699200 -3489/115600 6927/14450 after 85 21 67 403 544 246 8 424 0 5848977/3699200 -3489/115600 6927/14450
q=4 i=2 a=1 before 86 22 79 431 592 264 6 460 0 1498257/946688 -849/29584 1845/3698 after 86 22 79 431 592 264 6 460 0 1498257/946688 -849/29584 1845/3698
q=4 i=2 a=2 before 86 22 71 423 588 262 6 458 0 37427/22016 61/688 53/86 after 86 22 71 423 588 262 6 458 0 37427/22016 61/688 53/86
q=4 i=2 a=3 before 83 19 68 372 484 216 6 382 0 5441217/3527168 -7569/110224 5559/13778 after 83 19 68 372 484 216 6 382 0 5441217/3527168 -7569/110224 5559/13778
q=4 i=3 a=0 before 84 20 70 390 512 228 6 404 0 357521/225792 -197/7056 817/1764 after 84 20 70 390 512 228 6 404 0 357521/225792 -197/7056 817/1764
q=4 i=3 a=1 before 87 23 68 436 596 276 12 458 0 6154537/3875328 -2809/121104 7903/15138 after 87 23 68 436 596 276 12 458 0 6154537/3875328 -2809/121104 7903/15138
q=4 i=3 a=2 before 86 22 75 427 592 264 6 460 0 1495697/946688 -929/29584 1835/3698 after 86 22 75 427 592 264 6 460 0 1495697/946688 -929/29584 1835/3698
q=4 i=3 a=3 before 83 19 66 370 480 206 2 388 0 5308097/3527168 -11729/110224 5039/13778 after 83 19 66 370 480 206 2 388 0 5308097/3527168 -11729/110224 5039/13778
q=4 i=4 a=0 before 86 22 72 424 580 258 6 454 0 1642129/946688 3647/29584 2407/3698 after 86 22 72 424 580 258 6 454 0 1642129/946688 3647/29584 2407/3698
q=4 i=4 a=1 before 84 20 69 389 516 230 6 406 0 50215/32256 -55/1008 55/126 after 84 20 69 389 516 230 6 406 0 50215/32256 -55/1008 55/126
q=4 i=4 a=2 before 84 20 73 393 524 230 4 414 0 352145/225792 -365/7056 775/1764 after 84 20 73 393 524 230 4 414 0 352145/225792 -365/7056 775/1764
q=4 i=4 a=3 before 86 22 67 419 580 262 8 450 0 1647761/946688 3823/29584 2429/3698 after 86 22 67 419 580 262 8 450 0 1647761/946688 3823/29584 2429/3698
q=4 i=5 a=0 before 84 20 66 386 504 220 4 404 0 355345/225792 -265/7056 200/441 after 84 20 66 386 504 220 4 404 0 355345/225792 -265/7056 200/441
q=4 i=5 a=1 before 86 22 71 423 568 260 10 440 0 1566865/946688 1295/29584 2113/3698 after 86 22 71 423 568 260 10 440 0 1566865/946688 1295/29584 2113/3698
q=4 i=5 a=2 before 87 23 73 441 628 280 6 486 0 6207785/3875328 -1145/121104 8111/15138 after 87 23 73 441 628 280 6 486 0 6207785/3875328 -1145/121104 8111/15138
q=4 i=5 a=3 before 83 19 67 371 492 212 2 394 0 5500609/3527168 -5713/110224 5791/13778 after 83 19 67 371 492 212 2 394 0 5500609/3527168 -5713/110224 5791/13778
q=4 i=6 a=0 before 85 21 71 407 564 248 4 442 0 6121361/3699200 5023/115600 7991/14450 after 85 21 71 407 564 248 4 442 0 6121361/3699200 5023/115600 7991/14450
q=4 i=6 a=1 before 86 22 67 419 572 262 10 442 0 1591441/946688 2063/29584 2209/3698 after 86 22 67 419 572 262 10 442 0 1591441/946688 2063/29584 2209/3698
q=4 i=6 a=2 before 84 20 68 388 508 230 8 398 0 119515/75264 -55/2352 275/588 after 84 20 68 388 508 230 8 398 0 119515/75264 -55/2352 275/588
q=4 i=6 a=3 before 85 21 72 408 552 242 4 436 0 5918609/3699200 -1313/115600 7199/14450 after 85 21 72 408 552 242 4 436 0 5918609/3699200 -1313/115600 7199/14450
changed 0 of 24
ARRAY 5 4250 c1a300af
q=5 i=1 a=0 before 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=1 a=1 before 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=1 a=2 before 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=1 a=3 before 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=1 a=4 before 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1275 6900 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=2 a=0 before 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=2 a=1 before 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=2 a=2 before 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=2 a=3 before 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=2 a=4 before 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450 after 850 225 1250 6875 11175 5025 0 8400 0 79957149/9031250 557313/72250 117399/14450
q=5 i=3 a=0 before 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890 after 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890
q=5 i=3 a=1 before 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890 after 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890
q=5 i=3 a=2 before 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890 after 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890
q=5 i=3 a=3 before 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890 after 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890
q=5 i=3 a=4 before 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890 after 850 225 1200 6825 11075 4975 0 8350 0 79954649/9031250 557293/72250 23479/2890
q=5 i=4 a=0 before 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450 after 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450
q=5 i=4 a=1 before 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450 after 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450
q=5 i=4 a=2 before 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450 after 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450
q=5 i=4 a=3 before 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450 after 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450
q=5 i=4 a=4 before 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450 after 850 225 1200 6825 10975 4925 0 8300 0 79862149/9031250 556553/72250 117247/14450
q=5 i=5 a=0 before 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450 after 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450
q=5 i=5 a=1 before 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450 after 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450
q=5 i=5 a=2 before 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450 after 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450
q=5 i=5 a=3 before 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450 after 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450
q=5 i=5 a=4 before 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450 after 850 225 1325 6950 11375 5125 0 8500 0 80052149/9031250 558073/72250 117551/14450
q=5 i=6 a=0 before 1000 375 1875 11250 22125 10125 0 15750 0 6337089/125000 49557/1000 50139/1000 after 1000 375 1875 11250 22125 10125 0 15750 0 6337089/125000 49557/1000 50139/1000
q=5 i=6 a=1 before 875 250 1000 7250 14250 6500 0 10250 0 50548592/765625 397408/6125 400124/6125 after 875 250 1000 7250 14250 6500 0 10250 0 50548592/765625 397408/6125 400124/6125
q=5 i=6 a=2 before 750 125 500 3625 4375 1875 0 3750 0 361683/15625 2751/125 334/15 after 750 125 500 3625 4375 1875 0 3750 0 361683/15625 2751/125 334/15
q=5 i=6 a=3 before 625 0 0 0 0 0 0 0 0 17808/15625 0 0 after 625 0 0 0 0 0 0 0 0 17808/15625 0 0
q=5 i=6 a=4 before 1000 375 1500 10875 19625 8875 0 14500 0 1582241/31250 12373/250 25037/500 after 1000 375 1500 10875 19625 8875 0 14500 0 1582241/31250 12373/250 25037/500
q=5 i=7 a=0 before 875 250 1000 7250 9250 4000 0 7750 0 19349842/765625 147818/6125 150534/6125 after 875 250 1000 7250 9250 4000 0 7750 0 19349842/765625 147818/6125 150534/6125
q=5 i=7 a=1 before 875 250 1000 7250 14250 6500 0 10250 0 50548592/765625 397408/6125 400124/6125 after 875 250 1000 7250 14250 6500 0 10250 0 50548592/765625 397408/6125 400124/6125
q=5 i=7 a=2 before 875 250 1000 7250 14250 6500 0 10250 0 50548592/765625 397408/6125 400124/6125 after 875 250 1000 7250 14250 6500 0 10250 0 50548592/765625 397408/6125 400124/6125
q=5 i=7 a=3 before 875 250 1000 7250 14250 6500 0 10250 0 50548592/765625 397408/6125 400124/6125 after 875 250 1000 7250 14250 6500 0 10250 0 50548592/765625 397408/6125 400124/6125
q=5 i=7 a=4 before 750 125 500 3625 4375 1875 0 3750 0 361683/15625 2751/125 334/15 after 750 125 500 3625 4375 1875 0 3750 0 361683/15625 2751/125 334/15
changed 0 of 35
PASS
```
