# Gegenlese Satz T und Flächenmodell (Fable)

**Gesamturteil:** Satz T (§3) und beide Folgerungen im Fenster tragen mit den angegebenen Konstanten, in jedem Rang. Belegart B empfohlen. Das lokale Spektralmodell (§4) trägt für q ≥ 7; die Kreuzungsrechnung ist in der gegebenen Kurzfassung unvollständig, lässt sich aber für das ausdrücklich exakte Modell schließen. Es gibt keinen Ausschluss des allgemeinen vollen Rangs und keinen neuen Z-T-Satz. Abbruchregel nicht ausgelöst.

| Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|
| Satz T, Schritt 1: Σ m²X ≥ θ𝔅 | richtig, aus Nr. 86 | C → B |
| Schritt 2: 𝔅_L ≥ 𝔈/2 | richtig, benutzt m ≥ 1 | C → B |
| Schritte 3–4: Rest ≥ θ𝔈/8 | richtig; ein positiver Term wird weggelassen | C → B |
| Fenster: κ ≤ C₀, θ ≥ 8κ | richtig, q ≥ 8C₀² | C → B |
| Fenster: ungewichteter Tail ≥ q^{6−d}/(16C₀³) | richtig | C → B |
| Weniger als q²/(9C₀³)−1 schwere Nichtnullformen | richtig, mit striktem „weniger“ | C → B |
| §4: höchstens 6 Kollisionen, q²(q−1) Formen in J₇ | richtig (q ≥ 7; auch exakt so viele); q=7,11 getestet | B (Modell) + Messung |
| §4: lokales gesättigtes Spektrum | richtig als lokale Defektfunktion, keine globale Realisierung | B (Modell) |
| §4: Kreuzung 1 | richtig nach Ergänzung der Hyperflächenzählung | B nach Ergänzung (Modell) |
| §4: Kreuzung 2 | Parallelität zu w nicht begründet; reparierbar | B nach Korrektur (Modell) |
| §4: Kreuzung 3 | richtig für die korrigierte Familie im Quotienten H/w | B (Modell) |
| §4: Kreuzung 4 | Zählung braucht Eindeutigkeit der Koordinatenpaare; im exakten Modell beweisbar | B nach Ergänzung (Modell) |
| §4: Kreuzung 5 | richtig asymptotisch nach den Ergänzungen | B nach Korrektur (Modell) |
| Übertragung auf beliebiges W / Z-T ab Rang 8 | nicht bewiesen | offen |

## 0. Lesestand und Reichweite

Repo Justus42/covering-arrays-theory, Branch main, Commit [`c73a85129a5d9703d7c41239dd2b74a550de465b`](https://github.com/Justus42/covering-arrays-theory/commit/c73a85129a5d9703d7c41239dd2b74a550de465b). Nur gelesen, keine Repo-Änderung. Belegart B ist hier die Empfehlung einer unabhängigen mathematischen Gegenlese, keine Lean-Formalisation oder vorgenommene Registeränderung.

Lesebasis unter `docs/fernziel/`:

| Datei | Blob-SHA |
|---|---|
| `AUFTRAG_CHATGPT_GEGENLESE_SATZ_T.md` | `242c00dd65fe99a13ebc23b751e61d6e04b949d8` |
| `claude/R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md` (§§1,3,4; Kontext §2) | `47bda7b00e5959f7de36658b9e4ce1dc3c5396c2` |
| `claude/R3_TQ_RANG7_STRUKTUR_FABLE.md` (Definitionen/Eingänge) | `163cdbe0c4ad6f01ca946025944b11c5da57ce1d` |
| `R3_TQ_GEGENLESE_Z7_CHATGPT.md` (§0) | `35adcb6aad2c75fd0e93e14b9d609fe198482b9f` |
| `R3_TQ_GEGENLESE_KOLLISIONEN_CHATGPT.md` (§§0–2) | `5657674a17a00e02863267a26ddd168e35e1720c` |
| `claude/R3_TQ_RANG7_KOLLISIONEN_FABLE.md` (§§0–2, Nr. 86) | `af9b228d95a79a3118293d66003dd16e69d2f139` |

Notation: H = F_q^d, A = q^{d−1}; D ist die deduplizierte Menge projektiver Sekantenrichtungen einer Lage von q+1 verschiedenen Punkten, k = |D| ≤ q(q+1)/2. Für f ∈ H* bezeichnet m(f) die Zahl der annullierten Richtungen und N(f) die entsprechende Zahl der kollidierenden Punktpaare mit Multiplizität. J_N = {f : N(f) < N}. Insbesondere m ≥ 1 durch das Schubfachprinzip. Im vollen Rang sind N(f) = m(f) und d = q.

Sei W zulässig, d.h. jede D-Gerade wird getroffen, |W| = A+δ, F = 1_W−1/q. Die Fouriertransformation ist unnormiert, X(f)=|F̂(f)|², einschließlich X(0)=δ². Schreibe 𝔈=ΣX, 𝔅=ΣmX und T_v=Σ_{v⊥}X. Für eine Richtung v ist E_v auf H/v die Geradenüberschussfunktion. Es gilt 0 ≤ E_v ≤ q−1, ΣE_v=δ. Da F̂ auf v⊥ mit Ê_v übereinstimmt und jedes f wenigstens ein v annulliert, gilt X≤δ² auf H*.

## 1. Satz T, Schritte 1–4

### Schritt 1: die Schattenungleichung

Für U=⟨v,w⟩ mit v≠w ist dim U=2. Die Nichtnegativität von E_v gibt für das auf H/U aggregierte Maß Ē:

```
Σ_{U⊥} X = q^{d−2} Σ_z Ē(z)²
         ≥ q^{d−2} Σ_l E_v(l)² = T_v/q.
```

Das ist Nr. 86, ohne Rangbeschränkung. Summation über geordnete Paare (v,w), v≠w, zählt jede Form exakt m(f)(m(f)−1) Mal. Insbesondere zählt die Nullform k(k−1) Mal. Daher

```
Σ m(m−1)X ≥ (k−1)/q Σ_v T_v = (k−1)/q · 𝔅,
Σ m²X ≥ [1+(k−1)/q]𝔅 = θ𝔅.
```

Kein Unabhängigkeitsargument über Dreier oder höhere Tupel nötig. Schritt 1 trägt.

### Schritt 2: Energie im unteren Bereich

Aus 𝔈>0 und m≥1 folgt κ=𝔅/𝔈≥1. Setze L=2κ und 𝔅_L=Σ_{m≤L}mX. Dann

```
Σ_{m>L} X ≤ 𝔅/L = 𝔈/2,
𝔅_L ≥ Σ_{m≤L} X ≥ 𝔈/2 = 𝔅/(2κ).
```

Keine Ganzzahligkeit von L notwendig; die Grenzformen mit m=L sind im unteren Bereich enthalten. Schritt 2 trägt.

### Schritte 3–4: Rest

Sei η=1/(4κ), M=(1+η)θ. Unter θ≥8κ gilt L<M. Die Bereiche m≤L, L<m<M und m≥M zerlegen alle Formen. Die Restenergie R=Σ_{m≥M}m²X erfüllt

```
R ≥ θ𝔅 − L𝔅_L − M(𝔅−𝔅_L)
  = −ηθ𝔅 + [(1+η)θ−2κ]𝔅_L
 ≥ −ηθ𝔅 + (θ−2κ)𝔅/(2κ)
  = 𝔅[θ/(4κ)−1]
 ≥ 𝔅θ/(8κ) = θ𝔈/8.
```

Der vorletzte Übergang benutzt θ/(8κ)≥1. Fables Ausdruck entsteht durch Weglassen des nichtnegativen Zusatzterms ηθ𝔅_L und ist eine Untergrenze, keine Identität mit dem exakten Rest. Die Formulierung „mindestens“ ist richtig. Die Gleichheit des ausgedruckten unteren Ausdrucks ist ebenfalls richtig.

**Satz T trägt vollständig.** Tatsächlich genügen abstrakt X≥0, 𝔈>0, m≥1, Σm²X≥θ𝔅 und θ≥8κ. Der Fourier-Kontext liefert diese Hypothesen.

## 2. Folgerungen im Fenster

Setze C=C₀>0. Parseval auf H und H/v liefert

```
𝔈 ≥ q^d(1−1/q)A,
T_v ≤ q^{d−1}(q−1)δ,
1 ≤ κ ≤ kδ/A.
```

Für ein echtes W ist q^{−d}𝔈 = (1−1/q)A+(1−2/q)δ, also die verwendete Untergrenze korrekt für q≥2. Im Fenster δ≤Cq^{d−3} folgt

```
1 ≤ κ ≤ C k/q² ≤ C(q+1)/(2q) ≤ C,
k ≥ A/δ ≥ q²/C,
θ = k/q+(1−1/q) ≥ q/C ≥ 8C ≥ 8κ.
```

Hier ist δ>0, sonst wären alle T_v=0 und wegen m≥1 auch 𝔈=0. Zudem C≥2q/(q+1)>1 notwendig, das Fenster mit C≤1 ist leer. Die geforderte Schwelle q≥8C² reicht daher sicher.

### Normierter ungewichteter Tail

Wegen κ≤C gilt (1+1/(4κ))θ≥(1+1/(4C))θ. Bezeichne den größeren Tail (kleinere Schwelle) mit S_C. Da X≤δ² und alles nichtnegativ ist,

```
q^{−d} Σ_{S_C} m² ≥ q^{−d} θ𝔈/(8δ²)
 ≥ θ(1−1/q)A/(8δ²)
 ≥ (1−1/q) q^{6−d}/(8C³)
 ≥ q^{6−d}/(16C³).
```

Der Faktor q^{−d} ist das Mittel über **alle** Formen, nicht das bedingte Mittel im Tail. Der Exponent 6−d ist richtig.

### Anzahl schwerer Formen

Sei h=|S_C\{0}|. Es gilt k²≤(9/16)q⁴, denn q≥2. Der Nullformbeitrag (sofern sie im Tail liegt) und jeder andere Formbeitrag sind höchstens k². Also

```
q^{6−d}/(16C³) ≤ q^{−d} Σ_{S_C}m²
                  ≤ (h+1)(9/16)q^{4−d},
h ≥ q²/(9C³)−1.
```

Damit exakt die behauptete notwendige Bedingung; bei weniger Nichtnullformen ist das Fenster leer. Die Aussage verwendet keine Rundung und verlangt keine Gleichheit im Grenzfall.

**Pseudolösungen:** Der Schluss gilt auch für reelle F mit den drei Eigenschaften aus Fables §2, sofern E_v die tatsächlich aus demselben F stammenden Geradensummen sind. Dann gilt die Energieuntergrenze per Definition, X≤δ² per Nichtnegativität der E_v und m≥1, und Nr. 86 ebenso. Keine Zweiwertigkeit benutzt. Das belegt nur die Pseudolösungsbehauptung in §3, nicht pauschal jede Aussage aus §2.

**Abnahme:** §3 einschließlich Fensterfolgen C → B. Keine Reparatur der Konstanten notwendig. Die Abbruchregel greift nicht; §4 wird geprüft.

## 3. Flächenmodell: Kollisionszählung und lokale Sättigung

Im vollen Rang H={x∈F_q^{q+1}: Σx_i=0}, H*=F_q^{q+1}/⟨1⟩, d=q. D besteht aus allen e_i−e_j, i<j, mit Multiplizität 1. Eine Form ist ein Koordinatenwertvektor modulo Addition einer Konstanten; m(f)=N(f)=Σ_c binom(n_c,2).

Fixiere v=e_i−e_j und l₁,l₂ verschieden und außerhalb {i,j}. Wähle f_v so, dass seine einzige Kollision das Paar i,j ist; die übrigen q−1 Werte durchlaufen alle vom gemeinsamen Wert verschiedenen Feldelemente. Setze Θ_v=⟨e_{l₁}*,e_{l₂}*,f_v⟩.

Für q≥7 sind die drei Formen modulo Konstanten unabhängig: Auf den Koordinaten außerhalb {l₁,l₂} besitzt f_v mindestens zwei verschiedene Werte, daher muss in einer konstanten Linearkombination zunächst sein Koeffizient t=0 sein; dann verschwinden auch a,b.

Für t≠0 bleiben nach Entfernen der zwei Koordinaten l₁,l₂ genau eine Doppelbelegung und sonst einfache Belegungen. Das Wiedereinfügen der beiden geänderten Werte erzeugt höchstens 2 bzw. 3 zusätzliche kollidierende Paare. Somit m≤1+2+3=6, scharf wenn beide auf den Doppelwert gesetzt werden. Alternativ: Die maximale Multiplikität wird 4, alle anderen Klassen sind dann einfach oder leer. Jede der q²(q−1) Formen mit t≠0 liegt also in J₇. Für t=0 sind mindestens q−1 Koordinaten gleich, also m≥binom(q−1,2)≥15 für q≥7. Genau q²(q−1) der q³ Formen liegen folglich in J₇.

**Präzisierung:** „sonst injektiv“ muss heißen, dass kein weiterer Koordinatenwert mit dem Doppelwert übereinstimmt. Für die Gleichheit der J₇-Zahl genügt q≥7; bei kleineren q darf die t=0-Ausschlussbehauptung nicht ohne Prüfung verwendet werden.

Für a₁,a₂,b∈F_q bezeichne Φ_v={x_l₁=a₁,x_l₂=a₂}, B_v=Φ_v∩{f_v=b} im Urraum H; beide sind v-parallel. Die Dimensionen sind d−2 und d−3. Auf H/v ist B_v/v ein affiner (d−4)-Raum. Für die **lokale** Funktion E_v=(q−1)1_{B_v/v} gilt

```
δ = (q−1)q^{d−4},
X(f)=δ² für f∈Θ_v, X(f)=0 für f∈v⊥\Θ_v.
```

Dies folgt aus der Charakterorthogonalität auf dem Richtungsraum des Flachstücks. Auf v⊥ liegen damit exakt (1−1/q) der Energie auf J₇. Auch die Budgetordnung für die q² schweren t=0-Formen trägt als Einzelrichtungsabschätzung: Σ_{t=0} mX ≤ q²kδ² = O(C²q^{2d−2}). Ihr ungewichteter Beitrag zum Mittel von m auf Θ_v ist Θ(q) (genauer mindestens binom(q−1,2)/q), also auf der Skala k/q. Keine Aussage über die gemeinsame Fourier-Realisierbarkeit aller E_v folgt daraus.

## 4. Flächenmodell: Kreuzungsschritte 1–5

Die folgende Reparatur bleibt im **exakten** Modell: Für jede betrachtete Richtung v gibt es das oben beschriebene Φ_v und B_v, und E_v=(q−1)1_{B_v/v} stammt von demselben echten zulässigen W. Für den Widerspruch müssen Θ(q²) Richtungen so modelliert sein (insbesondere alle D, wie im Vollmodell); die Existenz einer einzelnen lokalen Funktion ist nicht widersprüchlich. Nicht unterstellt wird diese Hypothese für beliebiges W oder signierte Pseudolösungen. Im Folgenden alle D modelliert, q hinreichend groß in Abhängigkeit von C.

### Schritt 1: Wie viele Richtungen pro Fläche?

Für einen v-parallelen affinen Raum S gilt E_v(S/v)=|W∩S|−|S|/q. Auf Φ_v ergibt dies |W∩Φ_v|=q^{d−3}+δ≤(1+C)q^{d−3}. Außerdem B_v⊂W, da alle v-Geraden in B_v den Überschuss q−1 haben.

Haben r verschiedene Richtungen dieselbe Fläche Φ, so liegen in W∩Φ r verschiedene affine Hyperflächen B_v der Größe Q=q^{d−3}. Sie sind verschieden: Eine B_v hat unter den Richtungen e_h−e_j, die parallel zu Φ sind, genau eine Tangentenrichtung, nämlich v, da f_v genau eine Kollision besitzt. Zwei verschiedene B_v schneiden sich in höchstens Q/q Punkten. Cauchy–Schwarz für ihre Indikatorsumme liefert

```
|W∩Φ| ≥ |∪ B_v| ≥ (rQ)²/[rQ+r(r−1)Q/q]
                     = rQ/[1+(r−1)/q].
```

Folglich r(1−(1+C)/q)≤(1+C)(1−1/q); bei q≥2C+1 also r≤2(1+C). Damit mindestens k/[2(1+C)] verschiedene affine Koordinatenflächen.

**Ergänzung zu Schritt 1:** Die bloße obere W-Masse genügt nicht ohne Nachweis der Verschiedenheit und der Schnittgrößen der enthaltenen B_v; die obige Rechnung liefert den behaupteten Faktor.

### Zusatzlemma für Schritte 2 und 4: höchstens eine Fläche je Koordinatenpaar

Zwei verschiedene Φ,Φ′ mit demselben festgesetzten Koordinatenpaar sind disjunkt. Wähle v, dessen exakter Überschuss in Φ liegt. Dann ist v auch parallel zu Φ′. Da E_v≥0 und die gesamte Masse δ in Φ/v liegt, gilt E_v(Φ′/v)=0. Dagegen hat die für Φ′ modellierte Richtung v′ dort die volle Masse δ. Weil beide Richtungen parallel zu Φ′ sind,

```
E_v(Φ′/v)=|W∩Φ′|−|Φ′|/q=E_v′(Φ′/v′)=δ>0,
```

Widerspruch. Somit hat jedes Koordinatenpaar höchstens einen vorkommenden affinen Vertreter. Das ist eine Konsequenz der exakten Konzentration der ganzen Masse, nicht nur einer relativen Sättigung.

### Schritt 2: Massenübertrag nach Auswahl w-paralleler Flächen

Für festes w=e_h−e_j ist Φ genau dann w-parallel, wenn ihr Koordinatenpaar weder h noch j enthält. Fables Formulierung lässt diese Auswahl weg. Ohne sie liefert der Massenübertrag zwar eine Schranke auf (Φ+⟨w⟩)/w, aber die Dimensionen der späteren Schnitte sind nicht dieselben.

Dank Zusatzlemma gibt es höchstens 2q−1 vorkommende Flächen mit einem der beiden verbotenen Koordinatenindizes. Verwirf diese. Die verbleibende Familie hat Größe n mit

```
n ≥ k/[2(1+C)]−(2q−1) ≥ q²/[8(1+C)]
```

für q≥16(1+C), weil k=q(q+1)/2. Auf jeder verbleibenden Fläche gilt für das feste w sogar

```
E_w(Φ/w)=|W∩Φ|−q^{d−3}=δ=(1−1/q)q^{d−3}≥q^{d−3}/2.
```

**Korrektur zu Schritt 2:** Vor dem Massenübertrag nur w-parallele Flächen behalten; Eindeutigkeit der Koordinatenpaare sichert, dass dabei lediglich O(q) der Ω(q²) Flächen entfallen.

### Schritt 3: Cauchy–Schwarz

Setze P_Φ=Φ/w und M(y)=Σ_Φ1_{P_Φ}(y). Alle E_w≥0, Gesamtmasse δ. Für geordnete Paare einschließlich Diagonalen gilt

```
Σ_{Φ,Φ′} E_w(P_Φ∩P_Φ′)=Σ_y E_w(y)M(y)²
 ≥ (Σ_Φ E_w(P_Φ))²/δ
 ≥ n² q^{2d−6}/(4δ) ≥ n²q^{d−3}/(4C).
```

Für die ausgewählte Familie ist P_Φ∩P_Φ′=(Φ∩Φ′)/w: Die Schnittbildung kommutiert hier mit dem Quotienten, weil beide Flächen w-parallel sind. Schritt 3 trägt exakt mit Fables Konstante.

### Schritt 4: obere Schnittbilanz

Die Koordinatenrestriktionen auf H sind unabhängig, solange nicht alle q+1 Koordinaten festgelegt werden; hier werden höchstens vier festgelegt (q≥7). Für verschiedene Flächen mit disjunkten Koordinatenpaaren ist der Schnitt im Urraum d−4-dimensional (oder leer), im Quotienten also d−5-dimensional. Sein Überschuss ist höchstens (q−1)q^{d−5}≤q^{d−4}.

Teilen zwei verschiedene Paare einen Index, hat der Schnitt im Urraum höchstens Dimension d−3 (oder ist leer), im Quotienten höchstens d−4. Der Überschuss ist dann höchstens q^{d−3}. Je gegebenem Koordinatenpaar gibt es höchstens 2(q−1) andere Paare mit genau einem gemeinsamen Index. Dank Zusatzlemma zählt jedes Paar höchstens einmal. Es gibt also höchstens 2nq geordnete solche Paare. Die n Diagonalen kosten je höchstens δ≤Cq^{d−3}. Insgesamt

```
Σ_{Φ,Φ′} E_w(P_Φ∩P_Φ′)
 ≤ n²q^{d−4} + 2nq·q^{d−3} + nCq^{d−3}
 = n²q^{d−4} + 2nq^{d−2} + nCq^{d−3}.
```

Dies ist genau Fables obere Schranke. **Korrektur zu Schritt 4:** Die Zahl 2nq ist ohne Eindeutigkeit der affinen Vertreter eines Koordinatenpaares nicht aus der bloßen Koordinatenzählung ableitbar; das Zusatzlemma stellt diese Eindeutigkeit im exakten Modell her. Bei nur teilweise konzentrierten Defekten müsste man neu zählen.

### Schritt 5: Widerspruch

Nach Division der unteren und oberen Schranke durch n²q^{d−3} müsste gelten

```
1/(4C) ≤ 1/q + 2q/n + C/n
       ≤ [1+16(1+C)]/q + 8C(1+C)/q².
```

Die rechte Seite geht für festes C gegen 0. Damit Widerspruch für alle hinreichend großen q. Die Kreuzung trägt nach den Ergänzungen. Die Rechnung ist für das exakte Modell sogar stärker als erforderlich, da Schritt 2 die volle Masse δ auf jeder Fläche erhält; diese volle Masse war für die Eindeutigkeit entscheidend.

**Reichweite:** §4 belegt, dass die lokale Spektralsättigung mit J₇ verträglich ist, aber eine globale Anordnung der exakten Modellfunktionen für alle (oder Ω(q²)) Richtungen nicht von einem einzigen W im Fenster stammen kann. Er beweist weder, dass ein allgemeines W solche Modellfunktionen besitzt, noch, dass die Kreuzung für Pseudolösungen oder ungesättigte Klassen in dieser Form gilt. Fables Schritt 1 benutzt B_v⊂W, also die Zweiwertigkeit von 1_W; §3 dagegen nicht.

## 5. Ausgeführte Rechnung (Code und unveränderte Rohausgabe)

Nur die lokale Kollisionszählung in Primkörpern q=7,11 wurde programmiert. Keine numerische Suche nach W oder Pseudolösungen, keine numerische Prüfung des asymptotischen Kreuzungsarguments. Der Code enumeriert sämtliche q³ Koeffiziententripel, normalisiert die dualen Repräsentanten modulo Konstanten, prüft die Verschiedenheit, zählt alle kollidierenden Paare direkt aus den Wertmultiplizitäten und gibt die vollständigen Histogramme getrennt nach t=0 und t≠0 aus. Wahl v=e₀−e₁, l₁=2, l₂=3, f_v=(0,0,1,2,…,q−1). Andere erlaubte Wahlen haben dieselbe Zählung durch Permutationen und die freie Wahl a,b.

Ausgeführter Befehl: `python gegenlese_satz_t_check.py | tee gegenlese_satz_t_raw.log` (im Arbeitsverzeichnis der Dateien; tatsächlich mit absoluten Pfaden aufgerufen).

### Code (vollständig)

```python
from collections import Counter
from itertools import product

# Prime fields only. v=e_0-e_1, l1=2, l2=3.
for q in (7, 11):
    f = [0, 0] + list(range(1, q))
    assert len(f) == q + 1
    hist_nonzero_t = Counter()
    hist_zero_t = Counter()
    representatives = set()
    for a, b, t in product(range(q), repeat=3):
        g = [(t*x) % q for x in f]
        g[2] = (g[2] + a) % q
        g[3] = (g[3] + b) % q
        # H* = F_q^(q+1) / <1>; normalize first coordinate to zero.
        representatives.add(tuple((x-g[0]) % q for x in g))
        counts = Counter(g)
        m = sum(n*(n-1)//2 for n in counts.values())
        (hist_nonzero_t if t else hist_zero_t)[m] += 1
    j7 = sum(n for m,n in (hist_nonzero_t+hist_zero_t).items() if m < 7)
    print(f'q={q}, distinct forms={len(representatives)}, expected={q**3}')
    print('t!=0 histogram:', sorted(hist_nonzero_t.items()))
    print('t=0 histogram:', sorted(hist_zero_t.items()))
    print(f'max(t!=0)={max(hist_nonzero_t)}, min(t=0)={min(hist_zero_t)}, J7={j7}, expected={q*q*(q-1)}')
    assert len(representatives) == q**3
    assert max(hist_nonzero_t) == 6
    assert min(hist_zero_t) >= 7
    assert j7 == q*q*(q-1)
print('All assertions passed.')

```

### Rohausgabe (unverändert)

```text
q=7, distinct forms=343, expected=343
t!=0 histogram: [(1, 12), (2, 108), (3, 96), (4, 72), (6, 6)]
t=0 histogram: [(15, 30), (16, 6), (21, 12), (28, 1)]
max(t!=0)=6, min(t=0)=15, J7=294, expected=294
q=11, distinct forms=1331, expected=1331
t!=0 histogram: [(1, 20), (2, 340), (3, 600), (4, 240), (6, 10)]
t=0 histogram: [(45, 90), (46, 10), (55, 20), (66, 1)]
max(t!=0)=6, min(t=0)=45, J7=1210, expected=1210
All assertions passed.
```

## 6. Abnahmeempfehlung

1. Satz T mit beiden Fensterfolgen: B, unveränderte Konstanten; Schritte 1–4 vollständig geprüft.
2. Lokales Flächenmodell: B als Modell (für q≥7), mit exakten Messungen q=7,11; keine Existenz eines gemeinsamen W behaupten.
3. Modellausschluss: B erst nach Ergänzung der Hyperflächenzählung und des Zusatzlemmas zur Eindeutigkeit der Koordinatenpaare sowie Auswahl w-paralleler Flächen vor dem Quotientenschritt.
4. Z-T für höheren oder vollen Rang bleibt offen; keine Abnahme von Fables §5–6, keine weitere Suche.
