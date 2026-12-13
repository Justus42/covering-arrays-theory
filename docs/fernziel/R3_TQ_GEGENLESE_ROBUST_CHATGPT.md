# Gegenlese: Z-T robust (Claude Code)

**Datum:** 13.12.2026. **Status:** unabhängige Gegenlese, kein neuer Satz, kein Register- oder Repo-Status.

| Aussage | Urteil | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| Lemma T | richtig | B (Handbeweis, unabhängige exakte Kontrolle) | §2.2 |
| Satz P einschließlich Klassenform | richtig | B | §2.3 |
| Satz R | richtig; endlichen Definitionsbereich der Vorabschätzung ausdrücklich machen | B nach Präzisierung | §1, §2.4 |
| R5 | richtig unter angegebener Wurzelbedingung; kleine Randfallpräzisierung | B | §2.5 |
| KV-L periodisch-linear, Rang ≤6 | richtig, mit der ausdrücklich vorausgesetzten linearen lateinischen Hülle | B | §2.6 |
| Prüffamilie | richtig für die gesamte Ausreißermenge im angegebenen Fenster | B | §2.6 |
| Rang 7, kleine Konstanten | richtig; sämtliche sechs Dezimalschwellen exakt bestätigt | B | §2.7 |
| Schichtform | richtig, dieselben Voraussetzungen wie R | B | §2.8 |
| FL, Hauptungleichung | richtig mit kurzer Fallunterscheidung bei der Klassenenergie | B nach Reparatur | §2.9 Schritte 1–5 |
| FL, endliche Fensterform und Bogen-Ausschluss | **reparierbar; ohne Positivteil bzw. Vorzeichenbedingung falsch** | B erst nach Reparatur; Qvist Literaturbeleg | §2.9, letzte Zeilen |
| Lemma U und Bedingung 2 | richtig in der definierten Klasse; keine Entbehrlichkeit von Bedingung 4 bewiesen | B mit Reichweitenpräzisierung | §2.10 |
| §3 (Skizzen) | offen, nicht abgenommen | Skizze/offen | §3.1–3.3 |

**Gesamturteil:** Die tragende Paarebenen-Ungleichung und die robuste Lokalisierung bestehen die Gegenlese. Insbesondere bleibt der Faktor 2 im asymptotischen Ausschluss bei Rang 4–6 für jedes feste C₀ und C bestehen. Die Rang-7-Schwelle 0,131525 bei C=7C₀ ist korrekt abgerundet. FL enthält einen echten, aber lokal reparierbaren Fehler im endlichen Korollar; sein asymptotischer Bogen-Ausschluss bleibt bestehen. Kein nicht in wenigen Zeilen reparierbarer Fehler gefunden; die Abbruchregel wurde daher nicht ausgelöst.

## 0. Lesestand und Beleggrenzen

Repo `Justus42/covering-arrays-theory`, Branch `claude/zt-robust`, aufgelöster Head [`4d731200314dbefb06480a7eb5dd2950dc341fb2`](https://github.com/Justus42/covering-arrays-theory/commit/4d731200314dbefb06480a7eb5dd2950dc341fb2). Gelesene Dateien (Git-Blob-SHAs, keine Commit-SHAs):

- [`AUFTRAG_CHATGPT_GEGENLESE_ROBUST.md`](https://github.com/Justus42/covering-arrays-theory/blob/4d731200314dbefb06480a7eb5dd2950dc341fb2/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_ROBUST.md): `651f3148807d1cde7b44991c5e763447d80c0f9d`.
- [`R3_TQ_ZT_ROBUST_CLAUDECODE.md`](https://github.com/Justus42/covering-arrays-theory/blob/4d731200314dbefb06480a7eb5dd2950dc341fb2/docs/fernziel/claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md): `3b89d2fe1c1a6645ebe8f94d7e5ccaae82e02b4a`, vollständig.
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md` §4.2: `6f8ab0fa5a67ec87012b803e56f38c50f9b346c0`.
- `docs/fernziel/R3_TQ_GEGENLESE_FTR_CHATGPT.md`: siehe Datei auf Lesestand (Blob-SHA nicht separat notiert). Vergleich mit FT-R, insbesondere §2–3.
- `docs/fernziel/claude/R3_TQ_FT_STOERUNG_FABLE.md` §§2–4: `8ed1fa96e77e1c0ce0f6dc03487aa92e64a128b5`.
- `scripts/fernziel/zt_robust/zt_robust.py`: `1102a975a2b3726f66ee3911137046acfffce37b`, Code gelesen; `zt_robust_out.txt`: `1a4c100de0edfe63ddb2886f0850c73fcd2a59f9`, Ausgabe ausgewertet. Das Autorenskript wurde nicht erneut ausgeführt und seine SHA-256-Angaben nicht neu berechnet. Stattdessen unabhängige Prüfung mit eigenem Code (Anhang), keine Suchrechnung.

Belegart B ist eine **Empfehlung** für die unabhängig gegengelesenen Handbeweise nach den genannten Reparaturen, nicht eine bereits erfolgte Hochstufung. Die numerischen Tests sind Kontrollen, keine Beweise der Asymptotik. Repository unverändert.

## 1. Eingänge und Vorabschätzungen

Bezeichnungen wie im Prüfgegenstand: V=F_q v ⊕ H, dim H=d=r−1, A=q^{d−1}, |H|=qA, |V/P_ij|=A. U₀=W∩H, O=W\H, u=|O|, δ=|W|−A≥0. N₀=A+δ−u. Die Spalten λ_i=v+c_i sind paarweise verschieden und spannen V. N(f) zählt Paare mit gleicher f-Auswertung, m(f) zählt verschiedene annullierte Differenzrichtungen, B(f) die Kollisionswerte.

**Kollisionsbedingung:** q+1 Werte in q Klassen erzwingen ein Paar. Jeder Richtung in D, die f annulliert, entspricht mindestens ein solches Paar; verschiedene Richtungen brauchen verschiedene Paare. Also N(f)≥m(f)≥1. Die Einschränkung P_ij^⊥→H* ist injektiv und ihr Bild ist ν_ij^⊥: g(zv+x)=f(x)−βz, β=f(c_i)=f(c_j). Eine Form, die auf H verschwindet und λ_i annulliert, verschwindet auf V.

**Lemma 1:** Jede g-Niveaumenge, g∈P_ij^⊥\{0}, besteht aus genau A/q Paarebenennebenklassen. Mit E(K)=|W∩K|−1≥0 und Σ_K E(K)=δ folgt e(c)=Σ_{K⊂g⁻¹(c)} E(K)≥0, Σ_c e(c)=δ. Für einen nichttrivialen additiven Charakter χ verschwindet die konstante Niveausumme; |Ŵ(g)|≤δ. Das gilt auch für nichtprime q: f≠0 ist surjektiv und χ∘f nichttrivial. Die additive Dualität durch χ ist perfekt, weil für jedes g≠0 die Abbildung g surjektiv ist.

**Lemma A:** Für ν fixiert und ein repräsentierendes Paar seien c_ℓ=|U₀∩ℓ|, μ die Anzahl leerer ν-Geraden in H. Jede Paarebenennebenklasse schneidet H in genau einer ν-Geraden. Daher μ≤u. Auf nichtleeren Geraden gilt (c_ℓ−1)²≤(q−1)(c_ℓ−1), und deren lineare Summe ist N₀−(A−μ)=δ−u+μ. Die leeren Geraden liefern μ zur quadratischen Summe. Insgesamt

`Σ_ℓ (c_ℓ−1)² ≤ (q−1)(δ−u+μ)+μ ≤ (q−1)δ+u=τ`.

Die μ-Terme sollten in der verkürzten Beweiszeile in §1 ausdrücklich stehen.

**Lemma B:** Für R(K)=|O∩K|≥1 gilt E(K)=R(K)−1+|U₀∩K|; summiert über solche K ergibt dies die zitierte Schranke. Keine Voraussetzung über Position oder Unabhängigkeit von O.

**m-Identität:** Auf H/ν besitzt die Funktion G(ℓ)=c_ℓ−1 an allen nichttrivialen Frequenzen f⊥ν die Fourierwerte Û₀(f), an 0 den Wert δ−u. Parseval über A Elemente gibt `Σ_{f≠0,f⊥ν} X₀(f)=AΣ G²−(δ−u)²`. Summe über verschiedene ν ergibt exakt die angegebene Identität, einschließlich des Faktors k vor dem abgezogenen Quadrat. Ferner `Σ_{f≠0} X₀(f)=qA N₀−N₀²=qA S₀`. Somit `q S₀≤kτ`. Bei S₀>0 ist τ>0.

**Fenster:** τ≤D₀A/q gilt unmittelbar. Für S₀≥σA braucht die in §1 angeführte Randpunktrechnung einen Bereich, in dem δ≤(q−2)A gilt; dies folgt nicht für beliebige endliche q allein aus der Bezeichnung „Fenster“ mit beliebigen Konstanten. Für q≥3 und C₀≤q²(q−2) ist die Bedingung erfüllt. Bei σ≤0 ist die Schranke ohnehin trivial. Bei σ>0 ist A−u≥0, und die Konkavität liefert am unteren Rand `(A−u)(1−(A−u)/(qA))≥(A−u)(1−1/q)≥σ A`, am oberen Rand `S(A+δ)−S(A)=δ((q−2)A−δ)/(qA)≥0`. Für Satz R folgt die Bedingung bei q≥3 schon aus hD₀<qσ: C₀≤D₀<qσ≤q−1, also δ<A/q. Für R5 mit der angegebenen Wurzelbedingung folgt δ≤√A/2≤(q−2)A. Die asymptotischen Korollare sind ohnehin im gültigen Bereich. Bei q=2 kann wegen r≤q+1 nur r=3 im betrachteten Rangbereich auftreten, A=2. Die Voraussetzungen von R erzwingen C₀<1 und damit ganzzahlig δ=0; die R5-Wurzelbedingung erzwingt ebenfalls δ=0. Somit ist S₀≥σA auch in diesen beiden Randfällen gültig. D₀=0 und σ>0 ist unmöglich für ein zulässiges W, denn δ=u=0, τ=0 und S₀>0 widersprechen qS₀≤kτ. Für die Formeln mit γ_h bzw. k₀ kann D₀>0 ausdrücklich vorausgesetzt werden. Kein asymptotischer Verlust.

## 2. Lemma T und Satz P

### 2.1 Lemma T

Für jedes β∈B(f) wähle ein kollidierendes Paar. Die Fortsetzung g_{f,β} annulliert die Paarebene. Nach Lemma 1 ist das W-Profil A/q+e_β(c). Sein U₀-Anteil ist U_f(c), weil g|H=f. Subtraktion gibt die behauptete Identität; die Differenz zweier β-Profile ist exakt e_β−e_β′. Ihre ℓ¹-Norm ist höchstens Σe_β+Σe_β′=2δ. Alle Behauptungen stimmen. Keine Aussage über Gleichheit der Ausreißermengen selbst.

### 2.2 Satz P: Abrechnung je Paarebene

Fixiere i<j und Q=V/P_ij. Auf Q definiere R(K), ι(K)=1_{R(K)>0}, ζ(K)=R(K)−ι(K). Dann R=ι+ζ und Σζ≤δ. Für jedes g∈P_ij^⊥\{0} ist χ∘g ein Charakter von Q, und mit f=g|H

`Û₀(f)=Ŵ(g)−Ô(g)=Ŵ(g)−ι̂(g)−ζ̂(g)`.

Dreiecksungleichung mit |Ŵ(g)|≤δ und |ζ̂(g)|≤δ ergibt `(√X₀(f)−2δ)_+≤|ι̂(g)|`. Das Quadrieren ist wegen beider nichtnegativer Seiten erlaubt. Parseval auf Q liefert Σ_g|ι̂(g)|²=A n_ij. Der Nullterm ist n_ij², also bleibt A n_ij−n_ij².

**Entscheidende Bijektion:** Für jedes geordnete Objekt (i<j,g≠0 in P_ij^⊥) gibt es genau ein f≠0 mit f(c_i)=f(c_j). Umgekehrt ist zu (f,i<j) bei Kollision g eindeutig durch β=f(c_i) bestimmt. Daher wird ein f exakt N(f)-mal gezählt, nicht m(f)-mal. Kollisionen gleicher Richtung oder gleichen β werden nicht dedupliziert: Die Abrechnung erfolgt paarweise auf jeweils einem eigenen Quotienten, und derselbe g kann zu mehreren Paaren gehören. Dies ist bereits in der Summe über Paare budgetiert. Die Paaranzahl ist q(q+1)/2; n_ij≤u und A n_ij−n_ij²≤A u. Damit

`Σ_{f≠0} N(f)(√X₀(f)−2δ)_+² ≤ Σ_{i<j}(A n_ij−n_ij²) ≤ q(q+1)A u/2`.

Der Faktor stimmt exakt, ohne Schichtzahl oder zusätzliche q-Faktoren. Es gibt keine Doppelabrechnung außerhalb des gewollten N-Gewichts.

**Klassenform:** Fixiere [f] und das Paar. Der Vektor der q−1 Fourierwerte bei tg, t≠0, erfüllt die Dreiecksungleichung in ℓ². Die Norm² der Ŵ-Komponente ist `q Σ_c e(c)²−δ²≤(q−1)δ²`; für ζ gilt analog mit s=Σζ≤δ die Schranke `(q−1)s²≤(q−1)δ²`. Die ι-Komponente hat Norm √Y_ι. Also `√Y₀≤2√(q−1)δ+√Y_ι`. Kein Problem in Erweiterungskörpern. Das ist eine eigene gültige Klassenform, nicht als Ersatz für den punktweisen Beweis von P benötigt.

## 3. Satz R und R5

### 3.1 Lokalisierung: Masse, Kardinalität, Konstanten

J_h={f≠0:m(f)<h}. Die m-Identität und Markov ergeben

`Σ_{m≥h} X₀ ≤ Akτ/h ≤ (q+1)D₀ A²/(2h)`

(hier sind nur nichttriviale Frequenzen gemeint). Somit S_J=Σ_{J_h}X₀≥qA² λ_h mit `λ_h=σ−(q+1)D₀/(2qh)`.

Für gleichverteiltes f∈H* sind die Indikatoren I_ν=1_{f(ν)=0} Bernoulli(1/q). Für verschiedene projektive Richtungen ν,ν′ sind zwei nichtnull Richtungsvektoren linear unabhängig, und f↦(f(v_ν),f(v_ν′)) ist surjektiv auf F_q². Daher paarweise Unabhängigkeit (nicht gemeinsame Unabhängigkeit), E m=k/q, Var m=k(q−1)/q². Nullfrequenz bleibt in der Wahrscheinlichkeitsrechnung enthalten; ihre Entfernung kann die Ereigniszahl nur verkleinern. Bei k>qh liefert Tschebyschow

`|J_h| ≤ qA k(q−1)/(k−qh)²`.

Für x>qh hat x/(x−qh)² die Ableitung `−(x+qh)/(x−qh)³<0`. Aus qS₀≤kτ folgt k≥q²σ/D₀=k₀>qh. Einsetzen ergibt

`qA k₀(q−1)/(k₀−qh)² = A(1−1/q) D₀/[σ(1−hD₀/(qσ))²] ≤ Aγ_h`.

Alle Konstanten einschließlich q−1 korrekt. h kann reell sein, die Wahl einer ganzen Zahl ist unproblematisch.

### 3.2 Energieabschätzung und Monotonie

Mit a≥0 gilt `(a−2δ)_+²≥a²−4δa` auch wenn a<2δ. N≥1, P und Cauchy–Schwarz geben

`q(q+1)Au/2 ≥ S_J−4δ√(|J_h| S_J) ≥ S_J−4δ√(Aγ_h S_J)`.

Setze b=4δ√(Aγ_h), L=qA²λ_h. Wenn die behauptete Klammer λ_h−4C₀θ√(γ_h λ_h)>0 ist, dann √λ_h>4C₀θ√γ_h. Somit √L=A√q√λ_h >4C₀θ A√q√γ_h≥b, denn θ A√q=A^(3/2)/q² und δ≤C₀A/q². Die Funktion s−b√s ist auf [L,∞) monoton (Ableitung 1−b/(2√s)>0), so dass die Einsetzung der unteren Massenschranke zulässig ist. Ist die Klammer nichtpositiv, folgt die Behauptung aus u≥0. Einsetzen liefert

`S_J−b√S_J ≥ qA²[λ_h−4C₀ √(A/q⁵) √(γ_h λ_h)]`.

Nach Division durch q(q+1)A/2 genau Satz R. Exponent θ=q^{(r−7)/2} stimmt. Keine Verwendung der unrobusten punktweisen Schranke X₀≤δ².

### 3.3 Asymptotik

Bei festen C₀,C, h=⌈√q⌉ und q→∞ durch Primzahlpotenzen: hD₀/(qσ)=O(D₀/√q)→0, λ_h=1−O((1+C)/q+D₀/√q), γ_h→D₀. Für r≤6 gilt θ≤q^(−1/2), also die Klammer 1−O_{C₀,C}(q^(−1/2)); damit `u≥(2−o(1))A/q` gleichmäßig im Fenster. In Rang 7 ist θ=1, und die Klammer konvergiert gegen 1−4C₀√D₀. Die Schlussfolgerung gilt für jedes feste C₀, aber immer mit festem C (oder durch die betrachtete feste Ausreißerschranke). Kein Anspruch auf Ausschluss beliebig großer C gleichzeitig. Die konkreten numerischen Werte sind im Anhang unabhängig exakt kontrolliert, mit den h-Werten aus dem Autorenskript, nicht mit h=⌈√q⌉. Die ausgewählten q=10^k sind keine Primzahlpotenzen; die Zahlen sind lediglich Auswertungen der reellen Schrankenformel, keine endlichen Körperbeispiele.

### 3.4 R5

P über alle nichttrivialen f, dann N≥1 und Cauchy–Schwarz: `Σ_{f≠0}√X₀≤√((qA−1)qA S₀)≤qA√S₀`. Folglich `q(q+1)Au/2≥qA(S₀−4δ√S₀)`. Erste Schranke unbedingt. Für σ≥0 und √(σA)≥2δ ist s−4δ√s auf [σA,∞) monoton. Die im Abschnitt 1 erklärte S₀-Abschätzung ist in diesem Bereich gültig. `δ√(σA)/A≤C₀√σ·√A/q²=C₀√σ q^{(r−6)/2}`. Die zweite Schranke ist korrekt, die Rangauswertung ebenfalls. Bei σ=δ=0 ist der betreffende untere Ausdruck null; keine Division durch σ vornehmen. Bei negativer σ ist die Wurzelbedingung nicht definiert und die zweite Form wird nicht behauptet.

## 4. Korollare

### 4.1 KV-L und Prüffamilie (§2.6)

Sei T=Λ⁻¹(W) mit surjektiver F_q-linearer Λ und fester Fasergröße a. Die lineare lateinische Hülle L=Λ⁻¹(H) enthalte P; die Spalten können wegen ihrer Nichtnull-Höhen normiert werden. Die Lochfreiheit von T bedeutet, dass W sämtliche Nebenklassen der Paarebenen trifft: die Bilder der Koordinaten-2-Flächen sind genau diese affinen Paarebenen. Dabei ist b=q^{q−1}=Aa, |T|−b=aδ. Jede der u Ausreißerfasern ist vollständig in T\P. Deshalb `a u≤|T\P|≤C₁ b/q`, also `u≤C₁ A/q`; Bedingung 1 liefert δ≤C₀A/q². Unabhängigkeit von P wird für diesen Schluss nicht benötigt. Für festes C₁<2 widerspricht dies R für alle hinreichend großen q. C₁=7C₀ liefert C₀<2/7, strikt. Es gibt keinen Ausschluss bei C₁=2 aus dieser Grenzrechnung allein. Es handelt sich nicht um allgemeines KV-L mit nichtperiodischem T oder nichtlinearer Hülle.

Fables Prüffamilie besteht aus einem affinen (r−3)-Flat Z, dessen Richtung nicht in H liegt. Genau q^(r−4)=A/q² Punkte liegen in H, insgesamt |Z|=A/q. Somit |Z\H|=(1−1/q)A/q. Wenn die gesamte Ausreißermenge O⊆Z\H ist, dann gilt R mit C=1, W unmöglich in Rang 4–6 für große q. Allgemeiner C=2−η (0<η≤2). Das ist kein Ausschluss des bloßen Enthaltenseins Z\H⊆O bei weiteren Ausreißern mit u≥2A/q; für solche Fälle dient FL unter seinen zusätzlichen Voraussetzungen. Diese Unterscheidung ist in §3.2 des Autorentextes wichtig.

### 4.2 Rang 7 (§2.7)

Der Grenzwert der normierten R-Schranke ist `2(1−4C₀√(C₀+C))`. Die strikte Ungleichung gegen C genügt für Ausschluss bei großen q. Für C≥0 ist sie äquivalent zu `C<2` und `(2−C)²>64 C₀²(C₀+C)`; nicht einfach blind quadrieren. Bei C=7C₀ ist der Polynomtest `(2−7C₀)²>512 C₀³` mit C₀<2/7. In diesem Intervall fällt die linke Seite, die rechte steigt. Für festes C<2 ist die rechte Seite ebenfalls monoton in C₀≥0. Der Code prüft beide benachbarten Millionstel per Fraction und bestätigt alle sechs Tabellenwerte, insbesondere 0,131525 (strikt erfüllt), während 0,131526 die Bedingung nicht erfüllt. Für Werte C₀≤0,131525 folgt der Ausschluss also einheitlich im Sinne des behaupteten q₀(C₀,C), nicht nur für C₀ gleich der Dezimalzahl. Kein Aufrunden. Die Grenze ist eine Schwelle des Arguments, keine Existenzgrenze.

### 4.3 Schichtform (§2.8)

Für jedes f≠0 wähle einen Kollisionswert β und die Fortsetzung g. `|Û₀(f)|≤δ+|Ô(g)|≤δ+Σ_z |Ô_z(f)|`. Der Schichtenfaktor ist ℓ, weil nur ℓ nichtleere Schichten summiert werden. Für jedes f gilt `(Σ_z|Ô_z(f)|)²≤ℓ Σ_z|Ô_z(f)|²`. Summe über H* einschließlich Nullterm gibt `≤ℓ qA u`. Einschränken auf J_h liefert die untere Schranke `S_J−2δ√(|J_h| S_J)`; die Monotonie aus R gilt mit 2 statt 4, unter positiver Klammer, sonst trivial. Division durch qA ergibt exakt `ℓu≥A[λ_h−2C₀θ√(γ_h λ_h)]`. Dieselben Voraussetzungen an h, σ und D₀ wie R müssen ausdrücklich mitgelesen werden. In Rang ≤6 ergibt das bei festen C₀,C die behauptete Asymptotik; die Division zu ℓ≥(1−o(1))q/C ist nur für C>0 sinnvoll (C=0 bereits ausgeschlossen). Diese Erweiterung verwendet nicht die frühere Einschränkung C₀<1.

## 5. Satz FL

### 5.1 Lochhyperebenen

Π der Dimension d−2, Π nicht in H, Π∩P_ij=0, Z=x₀+Π. Im dreidimensionalen Quotienten V/Π sind μ_i,μ_j für jedes Paar unabhängig. Ein projektives Bild p(ν_ij) existiert, weil λ_i−λ_j∈P_ij\{0}, also nicht in Π; die Richtung in H ist dieselbe. Diese Aussagen hängen nicht vom ausgewählten repräsentierenden Paar ab.

Jede **verschiedene projektive Sekantengerade** L entspricht der linearen Hyperebene Π+P_ij (Dimension d) und der affinen Hyperebene Z+P_ij. Verschiedene Paare auf derselben Sekante liefern dieselbe Hyperebene; sie werden in FL nicht mehrfach gezählt. Die zugehörige Form ψ kann via Determinante im Quotienten gewählt werden. Da ψ P_ij annulliert, aber ψ≠0, ist φ=ψ|H≠0, wie in Abschnitt 1. Der Schnitt K mit H ist eine affine Hyperebene in H. |Z|=q^(d−2)=A/q, |Z∩H|=q^(d−3)=A/q², denn die Höhenabbildung auf Π ist surjektiv. Jeder Punkt z∈Z bestimmt eine andere Paarebenennebenklasse (Differenzen in Π und Π∩P_ij=0); genau A/q Nebenklassen liegen in Z+P_ij. Wenn z außerhalb H liegt, enthält die Klasse den gegebenen W-Punkt z, daher |U₀∩(z+P_ij)|≤E(z+P_ij). Andernfalls gilt ≤1+E. Summation über die A/q Klassen ergibt ≤|Z∩H|+δ=ε. Weitere Ausreißer schaden dieser Abschätzung nicht.

Verschiedene Sekanten geben verschiedene K: Falls zwei Hyperebenen denselben Schnitt K mit H besitzen, enthalten beide K und Z. Weil K Dimension d−1 hat und Z einen Punkt außerhalb H besitzt, hat aff(K∪Z) mindestens Dimension d; beide Hyperebenen sind d-dimensional und damit gleich. Die Zuordnung zu normalisierten Form-Niveau-Paaren ([φ], Niveau) ist somit injektiv. (Niveau ist relativ zu einem festen Repräsentanten der Klasse zu verstehen.)

### 5.2 Klassenenergie: kleine Reparatur

Für eine Klasse mit e verschiedenen Lochniveaus gilt Y₀=qΣ_a(U_φ(a)−N₀/q)². **Falls N₀≤qε**, ist die benötigte untere Schranke null und unmittelbar wahr. Nicht durch q−e dividieren. **Falls N₀>qε**, ist e<q, weil andernfalls N₀=Σ_a U_φ(a)≤qε. Auf e Niveaus ist die Abweichung höchstens −(N₀/q−ε). Die übrigen q−e Niveaus haben Abweichungssumme mindestens e(N₀/q−ε). Cauchy–Schwarz ergibt

`Y₀ ≥ q[e (N₀/q−ε)² + e²(N₀/q−ε)²/(q−e)] = e(N₀−qε)²/(q−e) ≥ e(N₀−qε)²/(q−1)`.

Damit gilt die letzte Schranke mit Positivteil stets. Der Originaltext verwendet den Zwischenausdruck mit q−e ohne diese Fallunterscheidung; bei e=q ist er nicht definiert. Das ist lokal reparierbar.

### 5.3 Doppelte Zählung und Hauptaussage

Für jede Sekante L gilt φ_L(ν)=0 genau dann, wenn p(ν)∈L, weil ψ_L im Quotienten die Sekantengerade annulliert. Zähle Inzidenzen zwischen den **verschiedenen Sekanten** und den **verschiedenen ursprünglichen Richtungen** ν∈D. Verschiedene ν dürfen dasselbe p(ν) haben, bleiben aber in beiden Summen getrennt. Daher `Σ_L m(φ_L)=Σ_ν s(ν)=k s̄`. Mit der Klassenenergieabschätzung und der m-Identität folgt

`k s̄ (N₀−qε)_+²/(q−1) ≤ Σ_[f] m(f)Y₀([f]) ≤ Akτ`.

k≥1, also Hauptungleichung FL korrekt. Keine Bogenannahme bis hier.

### 5.4 Tatsächlicher Fehler in der endlichen Fensterform

Im Original steht: `s̄ · (1 − (1+D₀)/q)² ≤ D₀(1 − 1/q)`. Dies folgt nicht ohne Vorzeichenbedingung, denn aus `N₀−qε = A+δ−u−A/q−qδ = A(1−1/q)−u−(q−1)δ ≥ A(1−(1+D₀)/q)` folgt nur eine Abschätzung des **Positivteils**. Richtig ist

` s̄ · (1 − (1+D₀)/q)_+² ≤ D₀(1 − 1/q). `

Alternativ q≥1+D₀ ausdrücklich voraussetzen. Derselbe Fehler tritt in der Bogen-Folgerung beim Weglassen des Positivteils auf. Richtig ist `(q−1−D₀)_+²≤2qD₀`. Die hinreichende Ausschlussbedingung ist `(q−1−D₀)_+²>2qD₀`, äquivalent zur bereits angegebenen **oberen** Wurzel `q>1+2D₀+√(3D₀²+2D₀)` für D₀≥0. Die untere Wurzel des unqualifiziert quadrierten Ausdrucks ist nicht zulässig. Da die asymptotische Anwendung feste D₀ und große q verwendet, bleibt sie unverändert.

**Konkretes Gegenbeispiel zur unqualifizierten endlichen Ausschlussbehauptung:** q=3, r=4, V=F₃⁴, H={Σ x_i=0}, λ_i=e_i, Π=⟨(1,1,1,2)⟩, Z=Π, W=V. Die Spalten sind bereits bezüglich der Höhenform normiert (wähle v=e₄). Π liegt nicht in H (Summe=2), und jeder Nichtnullvektor von Π hat alle vier Koordinaten ungleich null, also Π∩P_ij=0. Die Bilder der vier Basisvektoren in V/Π bilden einen 4-Bogen: keine drei sind abhängig, da eine Abhängigkeit eine Linearkombination von höchstens drei Basisvektoren in Π bedeuten würde. W ist zulässig und enthält Z\H. A=9, |W|=81, δ=72, u=54. Setze C₀=72, C=18, D₀=90; dann gelten die Fensterbedingungen mit Gleichheit. Dennoch `(q−1−D₀)²=7744>540=2qD₀`, obwohl die Konfiguration existiert. Dies ist kein Gegenbeispiel zur Hauptungleichung oder zur asymptotischen Form. Im Beispiel ist der relevante Positivteil null. Die unabhängige Rechnung im Anhang kontrolliert Bogen, Transversalität und Werte exakt. Der Fehler ist durch die angegebene kurze Reparatur vollständig behoben und löst die Abbruchregel nicht aus.

### 5.5 Qvist und der Bogen-Fall

Quelle überprüft: Bertil Qvist, *Some remarks concerning curves of the second degree in a finite plane*, Annales Academiae Scientiarum Fennicae, Series A I, Nr. 134 (1952), 1–27. Bibliographischer Nachweis: [Finnische Nationalbibliothek](https://data.nationallibrary.fi/bib/me/W00076209700), [Segre 1955, Literatur Nr. 7](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/ovals-in-a-finite-projective-plane/C436473E65277F46C5A60279667CE257). Genaue Aussage unabhängig bestätigt durch Biondi–Durante–Penttila, *Harmonic ovals*, J. Geometry 115, Art. 22 (2024), [DOI:10.1007/s00022-024-00720-x](https://link.springer.com/article/10.1007/s00022-024-00720-x), Theoreme 3.7 und 3.8: bei ungerader endlicher Ordnung bilden die Tangenten eines Ovals ein Oval in der dualen Ebene, bei gerader Ordnung sind alle Tangenten konkurrent. Der Originaltext von 1952 wurde nicht im Volltext eingesehen; keine ursprüngliche Satznummer behauptet.

Daraus folgt exakt die benötigte Form: Ein (q+1)-Bogen besitzt an jedem seiner Punkte genau eine Tangente (q Sekanten durch diesen Punkt und insgesamt q+1 Geraden). Für einen Punkt außerhalb des Ovals ist 2s+t=q+1. Bei ungeradem q liefert das gerade t, und die duale Oval-Aussage gibt t≤2, also t=0 oder 2. Bei geradem q sind die q+1 Tangenten sämtliche Geraden durch den Nukleus. Ein Punkt auf einer Sekante ist nicht der Nukleus und liegt daher auf genau einer Tangente. Im FL-Aufbau ist p(ν) auf einer Sekante, aber verschieden von deren zwei Ovalpunkten: das Bild von λ_i−λ_j ist wegen der linearen Unabhängigkeit von μ_i,μ_j kein Vielfaches eines von ihnen. Es kann kein dritter Ovalpunkt auf dieser Sekante liegen. Somit stets s≥(q−1)/2 (für gerades q sogar s=q/2). Die zitierte Bogenaussage und ihre Anwendung sind korrekt. Nach der Reparatur aus §5.4 folgt der Ausschluss für jedes r≥4 unter den FL-Voraussetzungen, sobald die obere Wurzelschwelle erreicht ist (strikt). Die Hauptungleichung gilt auch ohne Bogen und mit weiteren Ausreißern; der Bogen-Ausschluss ist ausdrücklich konditional.

## 6. Lemma U und KV-L-Bedingungen

Für jedes i gibt es höchstens u verschiedene Scherpunkte x−zc_i. Also |Σ(O)|≤(q+1)u. Fixiere i und ein beliebiges j≠i. Der zu w=zv+x gehörige Scherpunkt in H ist w−zλ_i, liegt also in der Paarebenennebenklasse w+P_ij mit Ausreißer w. Nach Lemma B liegen in der Vereinigung aller solcher Klassen höchstens δ **verschiedene** U₀-Punkte. Summation über i (eventuelle Wiederholungen nur Überzählung) ergibt |U₀∩Σ(O)|≤(q+1)δ. Beweis korrekt.

Die vier KV-L-Bedingungen sind Lochfreiheit/Überschuss, Unabhängigkeit und Größe von P, |T\P|-Schranke, und Ausschluss von T-Nachbarn eines P-Punktes im Abstand ≤1 (außer sich selbst). In einer F_q-linearen lateinischen Hülle L hat keine Koordinatenrichtung einen Nichtnullvektor in L: eine Koordinatengerade trifft L genau einmal. Daher sind alle Teilmengen P⊆L unabhängig. Bedingung 2 in ihrem **Unabhängigkeitsteil** ist automatisch; ihre Größenbedingung |P|≥qb−C₁b ist nicht automatisch. Der Satz „Bedingung 2 … automatisch erfüllt“ ist entsprechend zu präzisieren.

Bedingung 4 liefert mit P⊆L und Fasergröße a: Jede Scherpunktfaser ist P-frei, weil jeder Punkt dieser Faser einen T-Punkt der Ausreißerfaser als Koordinatennachbarn besitzt (Verschiebung in der i-ten Koordinate). Mit |L\P|≤C₁b folgt |Σ(O)|≤C₁A. Die U₀-Scherpunktfasern und die u Ausreißerfasern sind disjunkte Teilmengen von T\P; Bedingung 3 gibt |U₀∩Σ(O)|+u≤C₁A/q. Lemma U und das Fenster geben dagegen |Σ(O)|≤(1+1/q)CA sowie |U₀∩Σ(O)|+u≤[(1+1/q)C₀+C]A/q. Damit ist „bis auf Konstanten“ richtig, nicht aber die Behauptung, Bedingung 4 folge logisch aus der Zulässigkeit oder sei ohne weiteren Beweis entbehrlich. Auch konstante Verbesserungen können am kritischen Wert C₁=2 relevant sein. Nur die Unabhängigkeit von P als solche ist in der definierten linearen Hülle kein zusätzlicher Hebel. Außerhalb dieser Hülle bleibt ihre Rolle offen; nichtlineares P innerhalb einer linearen Hülle ist natürlich ebenfalls unabhängig.

## 7. Skizzen und Autorencode: Einordnung, keine neuen Sätze

§3.1: Die Schranke 2 ist die Grenze der gegebenen Abschätzung N≥1, nicht eine bewiesene scharfe Grenze der vollständigen P-Ungleichung oder der geometrischen Klasse. Zwei Flats mit der angegebenen Anzahl sind kein zulässiges W im Fenster. Die nicht ausgeschriebene Rechnung ist kein Beleg. Die formulierten Gleichheits-/Konzentrationsbedingungen sind heuristisch, nicht als Gleichheitscharakterisierung abnehmen (insbesondere ist die Fouriermasse des Quotienten definitionsgemäß auf dessen Fortsetzungen abgerechnet; Nichtnullfrequenzen und Kollisionsgewichte müssen unterschieden werden).

§3.2: Nicht-Bogen-Fall weiterhin offen in der angegebenen Reichweite. „Ein einzelner Flat … erledigt“ nur dann, wenn O insgesamt in der Prüffamilie bzw. unter der Ausreißerschwelle liegt; bloße Enthaltenheit reicht nicht. Keine neue Suche.

§3.3: Die nichtrobuste Voraussetzung der punktweisen KL-Schranke ist durch Löcher nicht automatisch gegeben. Kein robustes Z7 für beliebige Konstanten aus diesem Text. Die dort genannten Budgets nicht als abgenommene Resultate behandelt.

Autorencode: Die ausgelesene Rohausgabe enthält 34 Konfigurationen, 275 Zeilen mit PASS, 18 Flat-Fälle und 3 Bogen-Fälle. Das entspricht dem Bericht. Die getesteten h-Listen sind [1], [1,2] und [1,2,3], nicht ausschließlich h=1 wie in §4 Punkt 2 behauptet. Der Code prüft Tschebyschow bei diesen h-Werten direkt. Er prüft für q=3,4 die punktweisen P-Wurzelvergleiche exakt, die affichierte Summe aber per Gleitkomma; sie ist ausdrücklich nur Anzeige. Für q=5,7 werden die Klassenformen geprüft. FL prüft die Klassenenergie nur für N₀−qε>0 und vermeidet damit den genannten Nennerfehler; der fehlerhafte unqualifizierte Fenster-/Bogen-Ausschluss wird nicht geprüft. Die bis auf 6 Dezimalstellen ausgegebenen Rang-7-Grenzen wurden im Autorencode nach rationaler Bisektion noch mit Float-Formatierung dargestellt; die unabhängige Integer-Rasterprüfung unten bestätigt ihre tatsächliche Abrundung. Keine Konfiguration des Autorenskripts belegt die aktive asymptotische R-Schranke. Kleine Felder können die allgemeinen Rechnungen kontrollieren, nicht die asymptotischen Korollare beweisen.

**Empfehlung:** P/R und die genannten Korollare zur Abnahme vorschlagen; FL erst nach Einfügung von Positivteil/Vorzeichenbedingung und Fallunterscheidung e=q. In U ausdrücklich nur den Unabhängigkeitsteil der KV-L-Bedingung 2 als automatisch bezeichnen. Die Schwellengrenzen und die offenen Skizzen nicht zu einem allgemeinen KV-L-Ausschluss ausweiten.

## Anhang A – unabhängiger vollständiger Prüfcode

`python3 -I check_zt_robust.py > check_zt_robust_out.txt`

Nur Standardbibliothek; kein Zufall. Exakte Brüche, ganzzahlige Fourier-Norm in Z[ω] mit ω²+ω+1=0, Wurzelvergleiche durch vorzeichenkontrollierte Quadrierung. Die OA3 stammt aus der früheren FT-R-Gegenlese; ihre Projektionen werden erneut direkt geprüft. Drei kleine W-Konfigurationen (darunter aktive P-Terme) kontrollieren T, P, Lemma B und U. Keine erschöpfende Arraysuche. Die R-Werte werden als exakte Formelauswertungen geprüft, nicht als geometrische Beispiele. Der FL-Gegenfall kontrolliert die falsche endliche Folgerung; keine Gegenbehauptung zur Hauptungleichung. Die Rohdatei ist unveränderte Standardausgabe des erfolgreichen Laufs.

```python
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter

# Exact decimal floors for the rank-7 boundary by integer binary search.
D=10**6
def test7(x,c):
    return 2-c>0 and (2-c)**2>64*x*x*(x+c)
for c in [None,F(0),F(1,2),F(1),F(3,2),F(19,10)]:
    def ok(i):
        x=F(i,D); return test7(x,7*x if c is None else c)
    lo,hi=0,D
    while hi-lo>1:
        m=(lo+hi)//2
        if ok(m): lo=m
        else: hi=m
    assert ok(lo) and not ok(lo+1)
    print('rank7 C='+('7*C0' if c is None else str(c)),f'floor={lo//D}.{lo%D:06d}', 'strict at floor, false at next grid point')

# Verify finite R displays without floating point; compare bound >= t by squaring.
for q,r,c0,c,h in [(10**4,6,F(1),F(1),20),(10**6,6,F(1),F(1),60),(10**8,6,F(2),F(19,10),300),(10**8,7,F(1,20),F(1),300),(10**12,7,F(1,20),F(19,10),3000)]:
    A=q**(r-2); d0=c0+c; sig=1-(1+c)/q
    lam=sig-F(q+1,2*q*h)*d0
    gam=d0/(sig*(1-h*d0/(q*sig))**2)
    assert h*d0<q*sig and lam>0
    rad=16*c0*c0*F(A,q**5)*gam*lam
    def ok(i):
        x=lam-F(i,10000)*F(q+1,2*q)
        return x>=0 and x*x>=rad
    lo,hi=0,20001
    assert ok(lo) and not ok(hi)
    while hi-lo>1:
        m=(lo+hi)//2
        if ok(m): lo=m
        else: hi=m
    print(f'R q={q} r={r} h={h}: floor={lo//10000}.{lo%10000:04d}')

# Independent q=3 checks in original coordinates, lambda_i=e_i, H=sum=0.
q=3; V=list(product(range(q),repeat=4)); pairs=list(combinations(range(4),2)); A=9
H={w for w in V if sum(w)%q==0}
def dot(a,b): return sum(x*y for x,y in zip(a,b))%q
def key(w,ij): return tuple(w[k] for k in range(4) if k not in ij)
def abs2(vals):
    c=Counter(vals); a,b=c[0]-c[2],c[1]-c[2]
    return a*a-a*b+b*b

def check(W,label):
    U=W&H; O=W-H; delta=len(W)-A; u=len(O); energy=0; terms=active=0
    forms=list(product(range(q),repeat=3)); profchecks=0
    for f in forms[1:]:
        # f on H represented by (f,0); extensions g=(f,0)-beta*sum.
        ff=f+(0,); prof=Counter(dot(ff,x) for x in U); bs=[b for b,n in Counter(ff).items() if n>=2]
        e={}; op={}
        for b in bs:
            g=tuple((a-b)%q for a in ff)
            pw=Counter(dot(g,w) for w in W); op[b]=Counter(dot(g,w) for w in O)
            e[b]=[pw[t]-A//q for t in range(q)]
            assert min(e[b])>=0 and sum(e[b])==delta
            assert all(op[b][t]==A//q+e[b][t]-prof[t] for t in range(q))
        for b,c in combinations(bs,2):
            diff=[op[b][t]-op[c][t] for t in range(q)]
            assert diff==[e[b][t]-e[c][t] for t in range(q)] and sum(map(abs,diff))<=2*delta
            profchecks+=1
    for ij in pairs:
        assert len({key(w,ij) for w in W})==A
        R=Counter(key(w,ij) for w in O); n=len(R); energy+=A*n-n*n
        assert sum(v-1 for v in R.values())+sum(key(w,ij) in R for w in U)<=delta
        comp=[k for k in range(4) if k not in ij]; total=0
        for a,b in product(range(q),repeat=2):
            if not (a or b): continue
            g=[0]*4; g[comp[0]]=a; g[comp[1]]=b
            X=abs2(dot(g,w) for w in U); I=abs2((a*t[0]+b*t[1])%q for t in R)
            total+=I; terms+=1; active+=X>4*delta*delta
            z=X-I-4*delta*delta
            assert z<=0 or z*z<=16*delta*delta*I
        assert total==A*n-n*n
    assert energy<=len(pairs)*A*u
    shear={tuple((x-(sum(w)%q if j==i else 0))%q for j,x in enumerate(w)) for w in O for i in range(4)}
    assert len(shear)<=4*u and len(shear&U)<=4*delta
    print(f'{label}: delta={delta} u={u} T comparisons={profchecks} P terms={terms} active={active} quotient energy={energy} <= {len(pairs)*A*u}; PASS')

OA={tuple(map(int,w)) for w in '0002 0111 0220 1021 1100 1212 2010 2122 2201'.split()}
check(OA,'OA3'); check(OA|{(0,0,0,0)},'OA3+one'); check(set(V),'V')
# Counterexample to FL's unqualified squared corollary; quotient by Pi=(1,1,1,2).
p=(1,1,1,2); Pi={tuple(t*x%q for x in p) for t in range(q)}
assert len(Pi&H)==1 and all(all(x==0 for x in w) or any(w[k] for k in range(4) if k not in ij) for w in Pi for ij in pairs)
# quotient map y -> (y0-2*y3,y1-2*y3,y2-2*y3)
def quot(w): return tuple((w[i]-2*w[3])%q for i in range(3))
def cross(a,b): return tuple((a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3])%q for i in range(3))
mu=[quot(tuple(int(i==j) for j in range(4))) for i in range(4)]
assert all(dot(cross(a,b),c)!=0 for a,b,c in combinations(mu,3))
sec=[cross(mu[i],mu[j]) for i,j in pairs]
s=[sum(dot(n,tuple((a-b)%q for a,b in zip(mu[i],mu[j])))==0 for n in sec) for i,j in pairs]
W=set(V); delta=len(W)-A; u=len(W-H); c0=F(delta*q*q,A); c=F(u*q,A); d0=c0+c
assert (q-1-d0)**2>2*q*d0
print(f'FL counterexample q={q} r=4: |W|={len(W)} delta={delta} u={u} C0={c0} C={c} D0={d0}; arc=True; s={s}; square={(q-1-d0)**2} > {2*q*d0}; W admissible')

```

## Anhang B – unveränderte Rohausgabe

```text
rank7 C=7*C0 floor=0.131525 strict at floor, false at next grid point
rank7 C=0 floor=0.396850 strict at floor, false at next grid point
rank7 C=1/2 floor=0.220841 strict at floor, false at next grid point
rank7 C=1 floor=0.118208 strict at floor, false at next grid point
rank7 C=3/2 floor=0.050198 strict at floor, false at next grid point
rank7 C=19/10 floor=0.009046 strict at floor, false at next grid point
R q=10000 r=6 h=20: floor=1.7886
R q=1000000 r=6 h=60: floor=1.9554
R q=100000000 r=6 h=300: floor=1.9838
R q=100000000 r=7 h=300: floor=1.5869
R q=1000000000000 r=7 h=3000: floor=1.4408
OA3: delta=0 u=6 T comparisons=6 P terms=48 active=12 quotient energy=108 <= 324; PASS
OA3+one: delta=1 u=6 T comparisons=6 P terms=48 active=12 quotient energy=108 <= 324; PASS
V: delta=72 u=54 T comparisons=6 P terms=48 active=0 quotient energy=0 <= 2916; PASS
FL counterexample q=3 r=4: |W|=81 delta=72 u=54 C0=72 C=18 D0=90; arc=True; s=[1, 1, 2, 1, 2, 2]; square=7744 > 540; W admissible
```
