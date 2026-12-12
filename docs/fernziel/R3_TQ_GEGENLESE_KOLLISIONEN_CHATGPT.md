# Gegenlese Rang 7 – wandernde Kollisionen (Nr. 86–91)

| Nr. | Urteil | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| 86 | richtig | B | §1 |
| 87 | richtig einschließlich Schwelle und Konstante; Nullform-Kommentar präzisieren | B | §2 |
| 88 | richtig einschließlich beider Größenkonstanten, Energie und Vierraumschranke | B | §3 |
| 89 | richtig; für asymptotische Kurzfassung Ausnahmerichtungen explizit o(q²), für Satz Q q≥5 | B + exakte Messung | §4 |
| 90 | richtig als Widerlegung des konkreten Nichtverschwindensarguments | B | §5 |
| 91 | richtig im exakten Modell; Übertragung nicht bewiesen | B (Modell), offen (Übertragung) | §6 |

**Datum:** 12.12.2026. **Prüfer ≠ Autor.** Keine Repo-Änderung, keine Lean-Formalisation. Alle vier Teilfragen bearbeitet; Abbruchregel nicht ausgelöst. Nr. 85 und allgemeiner Rang 7 bleiben offen. Keine neuen Sätze und kein Versuch, §7 zu schließen. B bezeichnet hier einen gegengelesenen Beweis, nicht eine Formalisation. Die Rechnungen bestätigen die Aussagen in ihrem jeweiligen Geltungsbereich, nicht die weitergehenden heuristischen Deutungen.

## 0. Lesestand

Repo `Justus42/covering-arrays-theory`, Branch `claude/zt-rang7b`, Commit [`04813c586e1bf2269201aac9bc5f431fc3285d39`](https://github.com/Justus42/covering-arrays-theory/commit/04813c586e1bf2269201aac9bc5f431fc3285d39). Alle folgenden Dateien auch über den festen Commit abgefragt; Blob-SHAs:

| Datei unter `docs/fernziel/` | Blob-SHA |
|---|---|
| `AUFTRAG_CHATGPT_GEGENLESE_KOLLISIONEN.md` | `330e932fe7b2dbd0e6acc2f3391b33d10500f0a7` |
| `claude/R3_TQ_RANG7_KOLLISIONEN_FABLE.md` (vollständig) | `af9b228d95a79a3118293d66003dd16e69d2f139` |
| `claude/R3_TQ_RANG7_DICHOTOMIE_FABLE.md` (§0–1) | `dfbd1c4da7212182419e7bbd39795a0d4ad8ec63` |
| `R3_TQ_GEGENLESE_DICHOTOMIE_CHATGPT.md` (§3, §5, Moment-Zeilen von raw.log, zusätzlich §2.1, §4.1) | `dde2d4a28110177414dfd1ff16f950d5a934593e` |
| `R3_TQ_ZT_ABNAHME_CLAUDE.md` (Nachtrag 9) | `a16aae4455e785dcb10a2ccefd5296c82c9a78fc` |

Notation wie in der Lieferung: H=F_q^6, C mit q+1 Punkten, D Menge projektiver Sekantenrichtungen, k=|D|, μ(v) Paarmultiplizität, m(f)=|D∩ker f|, N(f)=Σ_{v⊂ker f} μ(v), J_N={f:N(f)<N}. Alle Frequenzsummen unnormiert, Erwartungswerte mit Faktor q⁻⁶; Nullform eingeschlossen, sofern nicht ausdrücklich ausgeschlossen.

Für zulässiges W mit |W|=q⁵+δ setze F=1_W−1/q und X=|F̂|² (unnormierte Fouriertransformierte). Die v-Linienüberschüsse E_v(l)=|W∩l|−1 sind nichtnegativ, höchstens q−1, und summieren sich zu δ. Auf v^⊥ gilt F̂=Ê_v. Taubenschlag auf C gibt m(f)≥1 für jede Form; daher X≤δ² auf H*. Parseval liefert

```
T_v = q⁵ Σ_l E_v(l)² ≤ q⁵(q−1)δ,
S = E X = (q−1)q⁴+(1−2/q)δ ≥ (q−1)q⁴,
S ≤ E(mX) ≤ κ := k(1−1/q)δ.
```

Insbesondere k≥q⁵/δ≥q²/C₀ im Fenster δ≤C₀q³. Aus k≤q(q+1)/2 folgt C₀≥2q/(q+1)>1. Dies rechtfertigt unten die Verwendung von C₀≥1. μ′=1+(k−1)/q>q/C₀.

## 1. Nr. 86: Schattenungleichung und P2

Für U⊃v mit dim U=u sei Ē(z)=Σ_{l↦z} E_v(l), wobei z über H/U läuft und l über H/v. Auf U^⊥ ist die Transformierte von Ē dieselbe wie diejenige von E_v auf dieser Teilmenge: Der Charakter ist auf jedem Quotientenfaserstück konstant. Parseval auf H/U mit q^(6−u) Elementen ergibt exakt

```
Σ_{f∈U^⊥} X(f) = q^(6−u) Σ_z Ē(z)².
```

Weil E_v(l)≥0, sind alle Kreuzterme in Ē(z)² nichtnegativ. Somit Σ_z Ē(z)²≥Σ_l E_v(l)²=q⁻⁵T_v und die gewünschte Schranke lautet q^(1−u)T_v. Das Argument trägt in jeder Dimension mit entsprechendem Parseval-Faktor; der Quotient der beiden Faktoren bleibt q^(1−u).

Für jedes w≠v aus D ist span(v,w) zweidimensional. Deshalb

```
Σ_{v^⊥}(m−1)X = Σ_{w∈D\{v}} Σ_{span(v,w)^⊥}X
                 ≥ (k−1)T_v/q.
```

Nach Subtraktion erhält man P2: Σ_{v^⊥}(m−μ′)X≥0. μ′ ist wirklich das ungewichtete Mittel auf v^⊥: v ist immer getroffen, jede andere Richtung mit Wahrscheinlichkeit 1/q. Keine Unabhängigkeit der übrigen Richtungen erforderlich. **Nr. 86 richtig.**

## 2. Nr. 87: Satz O, einschließlich endlicher Konstanten

Setze h=2C₀, ε=1/(8C₀), und bezeichne mit L, M, R die drei disjunkten Bereiche m<h, h≤m≤(1+ε)μ′, m>(1+ε)μ′. Unter q≥8C₀² gilt μ′>q/C₀≥8C₀; insbesondere h<μ′. Aus P2:

```
Σ_{v^⊥∩R}(m−μ′)X
 ≥ −Σ_{v^⊥∩L}(m−μ′)X − Σ_{v^⊥∩M}(m−μ′)X
 ≥ (μ′−h)a_v − ε μ′ T_v,
```

mit a_v=Σ_{v^⊥∩L}X. Im mittleren Bereich ist m−μ′ nach oben durch ε μ′ begrenzt, auch wenn m−μ′ negativ ist; das Vorzeichen nach Subtraktion ist richtig. Die Ersetzung der mittleren Energie durch T_v ist zulässig, weil der Koeffizient −ε μ′ negativ ist.

Summiere über v. Jede Frequenz tritt m(f) Mal auf. Da m≥1 und μ′−h>0, ergibt sich nach Division durch q⁶:

```
E[m(m−μ′)X 1_R] ≥ (μ′−h) E[X 1_L] − ε μ′ E[mX].
```

Aus der Grundbilanz und k≤q(q+1)/2 folgt

```
κ ≤ C₀(q²−1)q³/2 ≤ C₀(q−1)q⁴ ≤ C₀ S,
E[X 1_L] ≥ S−κ/h ≥ S/2.
```

Somit ist die rechte Seite mindestens

```
S[(μ′−2C₀)/2 − μ′/8] = S(3μ′/8−C₀) ≥ S μ′/4,
```

wobei die letzte Ungleichung gerade μ′≥8C₀ benutzt. Auf R sind m(m−μ′)>0 und X≤δ²≤C₀²q⁶. Daher

```
Σ_R m(m−μ′) ≥ q⁶ S μ′/(4δ²) ≥ (q−1)q⁵/(4C₀³).
```

Entfernen der Nullform kostet höchstens k²≤q⁴. Die verbleibende Schranke ist mindestens q⁶/(5C₀³), genau dann wenn (für diese Abschätzung)

```
q²−5q ≥ 20 C₀³.
```

Dies folgt aus q≥8C₀², C₀≥1: q≥8, also q−5≥3q/8; damit q(q−5)≥(3/8)q²≥24C₀⁴≥20C₀³. Keine Aufrundung von Untergrenzen. **Nr. 87 richtig mit der behaupteten Schwelle.**

Nebenbemerkung: Die Nullform liegt vor ihrem expliziten Ausschluss durchaus im oberen Bereich R (für große q im Fenster). Die Formulierung, sie liege in keinem Tail, ist nur für die bereits auf Nichtnullformen beschränkte obere Tail-Summe richtig. Kein Fehler in Satz O. Auch „logisch unabhängig“ ist als strenge Nichtimplikationsbehauptung nicht durch die Lieferung bewiesen; korrekt ist „zusätzliche notwendige Bedingung“. Die Schranke impliziert ein unteres Limit der Größenordnung q⁴ für das sechste zentrale Moment ohne Nullform: auf R ist m(m−μ′)≤(1+1/ε)(m−μ′)² und m−μ′>ε μ′=Ω(q), sodass ein Moment o(q⁴) diese Tail-Bedingung verletzt. Das ist eine Kontrolle der behaupteten Einordnung, kein neuer Satz.

## 3. Nr. 88: Satz A und Vierraumzusatz

### 3.1 PSD und Folgerung

Sei E ein nichtnegatives Maß der Masse δ>0. Mit Fourierkonvention Ê(g)=Σ_x E(x)χ_g(x) und komplexen c_g gilt

```
Σ_{g,g′} c_g conjugate(c_g′) Ê(g−g′)
 = Σ_x E(x)|Σ_g c_g χ_g(x)|²
 ≥ |Σ_g c_g Ê(g)|²/δ.
```

Letzte Ungleichung ist gewichtete Cauchy–Schwarz. Wähle c_g=conjugate(Ê(g))/|Ê(g)| für Ê(g)≠0, sonst c_g=1. Die linke Seite ist reell nichtnegativ und höchstens Σ_{g,g′}|Ê(g−g′)| nach Dreiecksungleichung; rechts steht das Quadrat der Summe der Beträge geteilt durch δ. Also Lemma PSD richtig, auch in kleinen Charakteristiken.

Für Λ⊂v^⊥, s=Σ_Λ X, ist |F̂|≤δ, somit Σ_Λ|F̂|≥s/δ. Setze r(d)=#{(g,g′)∈Λ²:g−g′=d}; dann Σ_d r(d)²=E₊(Λ). Alle Differenzen liegen in v^⊥, daher

```
s²/δ³ ≤ Σ_d r(d)|F̂(d)| ≤ (E₊(Λ) T_v)^(1/2),
E₊(Λ) ≥ s⁴/(δ⁶ T_v) ≥ s⁴/(q⁶δ⁷).
```

Für s>0 ist T_v>0. Falls s=0 und T_v=0 ist der erste Quotient 0/0 nicht definiert; die letzte Schranke gilt trivial. Im Satz A und bei der Anwendung in Satz Q reicht stets die letzte, wohldefinierte Form. Keine fehlende q-Potenz.

### 3.2 N1 und Größenkonstanten

Aus Satz R mit h=M=4C₀ und N=16C₀² folgt

```
E[X 1_{J_N}] ≥ (q−1)q⁴ − (q²−1)q³/4
             = (q−1)q³(3q−1)/4.
```

Für e_v=E[X 1_{J_N∩v^⊥}] gilt Σ_v e_v≥E[X 1_{J_N}], während e_v≤(1−1/q)δ≤C₀q³. Die Richtungen mit e_v<q³/2 tragen höchstens kq³/2≤q⁴(q+1)/4 bei. Die übrigen tragen damit mindestens q³(2q²−5q+1)/4 bei. Für q≥5 folgt eine Anzahl ≥q²/(4C₀) (da q²−5q+1≥0). Für jede dieser Richtungen ist Σ_{J_N∩v^⊥}X=q⁶e_v≥q⁹/2. Das ist die in A benötigte, stärkere Form des in N1 enthaltenen Befunds.

Die Richtungsindikatoren sind paarweise unabhängig (verschiedene projektive Richtungen sind linear unabhängig als Paar). Daher m hat Mittel μ=k/q≥q/C₀ und Varianz μ(1−1/q). Wegen m≤N(f) gilt J_N⊂{m<N}. Für q hinreichend groß bei festem C₀ ist μ>N, und Chebyshev gibt

```
|J_N|/q⁶ ≤ μ(1−1/q)/(μ−N)²
          ≤ (C₀/q)(1−N C₀/q)^(-2)
          = (C₀/q)(1+o(1)).
```

Auch Σ_v |J_N∩v^⊥|=Σ_{f∈J_N}m(f)≤N|J_N|≤(1+o(1))16C₀³q⁵. Bezeichne mit b die Zahl der Richtungen mit |J_N∩v^⊥|>144C₀⁴q³. Für hinreichend große q ist der Faktor 1+o(1)≤9/8. Damit

```
b ≤ (1+o(1)) q²/(9C₀) ≤ q²/(8C₀).
```

Unter den mindestens q²/(4C₀) energetisch guten Richtungen verbleiben somit mindestens q²/(8C₀). Für jede setze Λ_v={f∈J_N∩v^⊥: |F̂(f)|≥q³/(24C₀²)}. Der verworfene Teil trägt höchstens

```
144 C₀⁴ q³ · q⁶/(576 C₀⁴) = q⁹/4.
```

Also s≥q⁹/4, und δ² als punktweise Schranke gibt |Λ_v|≥q³/(4C₀²). Die obere Schranke |Λ_v|≤144C₀⁴q³ ist konstruktiv erzwungen. Aus PSD folgt

```
E₊(Λ_v) ≥ (q⁹/4)^4/(q⁶ C₀⁷ q²¹) = q⁹/(256 C₀⁷).
```

Auch die relative Energieaussage folgt, z.B. c(C₀)=1/(256·144³·C₀¹⁹). „Fast maximal“ bedeutet hier konstanten Anteil des trivialen Maximums |Λ|³, nicht 1−o(1). Alle Konstanten bestätigt; q₀ hängt von C₀ ab.

### 3.3 Vierraum

Für einen linearen Vierraum U setze D_U=D∩U. Das bereits gegengelesene Lemma S aus der Lesebasis (Scheibenrechnung, §4.1 der Dichotomie-Gegenlese) gibt E[X 1_{Φ(D_U)}]≤q^(3/2)δ. Es benutzt nichtnegative Überschüsse in den U-Scheiben und die beiden Schranken t² bzw. q³(1−1/q)+(1−2/q)t für ihre normierte Energie; das Minimum ist ≤q^(3/2)t. Die Summe der Scheibenüberschüsse ist δ. Daher

```
Σ_{v∈D_U}e_v
 = E[X 1_{J_N} |D_U∩ker f|]
 ≤ N E[X 1_{Φ(D_U)}] ≤ N q^(3/2)δ.
```

Für g gute Richtungen mit e_v≥q³/2 folgt g≤2N q^(3/2)δ/q³≤32C₀³q^(3/2). Die in A ausgewählten Richtungen sind eine Teilmenge dieser energetisch guten Richtungen. **Nr. 88 richtig.** Keine entsprechende Konzentrationsaussage für bloße Anzahlen ohne X behaupten.

## 4. Nr. 89: σ-Regel, Daten, J2 und Satz Q

### 4.1 σ-Regel

q>2 ist notwendig für die verwendete Identität Σ_{a∈F_q}a=0 (sie folgt etwa durch Multiplikation mit einem a≠0,1). Mit genau einem kollidierenden Punktpaar gibt es genau einen doppelt belegten Wert, alle übrigen Werte genau einmal. Für a₀=f(c)=f(c′) folgt f(σ)=Σ_C f(c)=a₀. Nach Verschiebung um a₀ ist die Multimenge F_q plus eine weitere Null. Für 1≤j≤q−2 ist Σ_{a∈F_q}a^j=0 (zyklische multiplikative Gruppe bzw. Multiplikation mit einem Element mit j-ter Potenz ≠1). Somit stimmen sämtliche Potenzsummen und f(c−σ)=f(c′−σ)=0. Außerdem Σ_C(c−σ)=σ−(q+1)σ=0. Diese Aussage hängt nicht vom Rang ab.

Für die Momentkurve C={(t,t²,…,t⁶):t∈F_q}∪{e₆} gilt bei q=7 in der sechsten Koordinate Σ t⁶=−1, also σ=0∈C. Bei q=8,9,11,13 sind alle sechs Potenzsummen Null, also σ=e₆∈C. Da f(σ) der doppelte Wert ist, muss σ eines der beiden kollidierenden Elemente sein. Deshalb höchstens q Richtungen; die Gleichheit bei vier der Körper und der Einbruch bei q=13 sind Messbefunde, keine Folgerung allein aus der Regel.

**Unabhängige Messung:** Für die fünf angegebenen Momentlagen wurden alle projektiven nichtnull Formen (erste Nichtnullkoordinate 1) neu enumeriert, ohne Verwendung der alten Histogramme als Eingabe außer den Sollwerten für die abschließenden Assertions. Auf jeder Form wurde das tatsächlich doppelte Wertepaar aus den q+1 ausgewerteten Werten bestimmt. Bei genau einer Kollision: σ-Wert, genau zwei zentrierte Nullwerte, sämtliche Potenzsummen j=1,…,q−2 sowie das Auftreten von σ als Endpunkt per Assert geprüft. Die Richtung wurde aus dem tatsächlichen Paar normiert. Jede solche projektive Form hat q−1 Nichtnull-Skalare, die die geprüften Eigenschaften bewahren; Nullform liegt nicht in J₂. In GF(8) und GF(9) polynomialbasierte exakte Arithmetik; kein Gleitkomma. Die Wahl der irreduziblen Polynome ist für die invarianten Zählwerte unerheblich. Vollständiger neuer Code und unveränderte Ausgabe in §8.

| q | σ | Anzahl J₂ | hit/k | Ergebnis |
|---:|---|---:|---:|---|
| 7 | 0 | 5040 | 7/28 | exakt |
| 8 | e₆ | 5040 | 8/36 | exakt |
| 9 | e₆ | 4680 | 9/45 | exakt |
| 11 | e₆ | 2760 | 11/66 | exakt |
| 13 | e₆ | 2976 | 1/91 | exakt |

Bei q=13 ist die einzige getroffene Richtung e₆, also das Paar (0,e₆). Alle fünf Ergebnisse stimmen mit den J₂-Zeilen des alten raw.log überein. Kein Anspruch auf Neuvermessung der übrigen 20 Lagen oder auf Bestimmung von Fourierenergien eines W; der Auftrag verlangt hier die σ-Regel an den Momentdaten, und kein W wurde vorgegeben.

### 4.2 Lemma J2

Setze D₂={v:μ(v)≥2} und b=|D₂|. Dann ist k+b≤Σ μ(v)=q(q+1)/2. Die Formen, die mindestens eine solche Richtung treffen, tragen mit der Vereinigungsschranke höchstens b(1−1/q)δ. Für die übrigen Formen mit m≥2 ist jede getroffene Richtung in D\D₂; zweifache Zählung gibt eine Energie ≤(k−b)(1−1/q)δ/2. Alles Weitere hat m=1 und Paarmultiplizität 1, also N(f)=1. Summation liefert

```
S ≤ E[X 1_{J₂}] + (k+b)(1−1/q)δ/2
  ≤ E[X 1_{J₂}] + (q²−1)δ/4.
```

Für δ≤4(1−η)q³ mit 0<η<1 folgt aus S≥(q−1)q⁴:

```
E[X 1_{J₂}]/S ≥ 1 − (1−η)(q+1)/q ≥ η−1/q.
```

Richtig, auch wenn die letzte Schranke bei kleinen q negativ ist. Keine Rundung.

### 4.3 Satz Q: exakte Rangbedingung

q ungerade und hinreichend groß (insbesondere q≥5, weil j=2 in der σ-Regel benötigt wird). Für jede Richtung v mit μ(v)=1 bezeichne c,c′ das eindeutige Paar. Gut bedeutet **beides**: c̃=c−σ und c̃′=c′−σ sind linear unabhängig, und die Restriktion Q|_{Γ_v} der quadratischen Form Q(f)=Σ_c f(c−σ)² auf Γ_v=span(c̃,c̃′)^⊥ hat Rang ≥3. Γ_v hat dann Dimension 4. ξ zählt alle μ(v)=1-Richtungen, die mindestens eine der beiden Bedingungen verletzen. Richtungen mit μ(v)>1 treffen J₂ nicht und brauchen nicht in ξ gezählt zu werden. Die Hypothese ist ξ≤ηq²/16 für festes 0<η<1. Ohne sie liefert Q keine allgemeine Konstante 4.

Für eine gute Richtung ist Λ=J₂∩v^⊥⊂Z={f∈Γ_v:Q(f)=0}. Die nichttriviale Quadrik hat höchstens 2q³ Nullstellen (Gradschranke für ein nichtnull Polynom; durch Induktion über die Zahl der Variablen). Bei a,a−t∈Z gilt B(a,t)=Q(t), mit B(a,t)=Q(a+t)−Q(a)−Q(t). Für t∈Γ_v außerhalb des Radikals ist dies eine affine Hyperebene. Warum verschwindet Q darauf nicht identisch? Nach Wahl affiner Koordinaten wäre die Restriktion ein Polynom vom Grad ≤2 auf F_q³. Bei q>2 impliziert punktweises Verschwinden identisches polynomiales Verschwinden (jede Einzelvariable hat Grad <q). Dann wäre das affine Hyperebenenpolynom ein Teiler von Q. Ist die Hyperebene durch 0, ist Q ein Produkt linearer Formen und hat Rang ≤2. Liegt sie nicht durch 0, liefert bereits der homogene quadratische Anteil ein Produkt linearer Formen und somit ebenfalls Rang ≤2. Widerspruch. Daher r(t)≤2q² außerhalb des Radikals. Das Radikal hat Dimension ≤1, also ≤q Elemente. Für t im Radikal gilt r(t)≤|Λ|; außerhalb Γ_v ist r(t)=0. Folglich

```
E₊(Λ)=Σ_t r(t)² ≤ 2q² Σ_t r(t) + q |Λ|²
                  = (2q²+q)|Λ|² ≤ 12q⁸.
```

Mit der in §3 geprüften PSD-Folgerung, s_v=Σ_{J₂∩v^⊥}X und δ≤4q³:

```
s_v⁴ ≤ 12 q⁸ q⁶ δ⁷ ≤ 12·4⁷ q³⁵,
s_v ≤ (12·4⁷)^(1/4) q^(35/4) < 22 q^(35/4).
```

Die letzte Konstante ist eine obere Schranke (22⁴=234256>196608). Für die schlechten Richtungen genügt s_v≤T_v≤q⁵(q−1)δ≤4q⁹. Jede J₂-Form trifft genau eine Richtung. Summiere:

```
q⁶ E[X 1_{J₂}] = Σ_v s_v
 ≤ 22·q(q+1)/2 · q^(35/4) + 4ξq⁹
 ≤ 11(q+1)q^(39/4) + (η/4)q¹¹.
```

Lemma J2 unter der Gegenannahme δ≤4(1−η)q³ verlangt hingegen

```
q⁶ E[X 1_{J₂}] ≥ (q−1)q¹⁰(η−1/q)
```

für q>1/η (damit der Faktor nichtnegativ ist). Nach Division durch q¹¹ ist die obere Schranke η/4+11(1+1/q)q^(−1/4), die untere (1−1/q)(η−1/q). Für festes η>0 entsteht für große q ein Widerspruch. Also δ>4(1−η)q³. Die Kurzfassung δ≥(4−o(1))q³ gilt entlang einer Folge mit ξ=o(q²): Für jedes feste η wird dann die Hypothese schließlich erfüllt. Bei ξ=Θ(q²) folgt nur die jeweils zulässige feste Konstante. Dies gehört in die Kurzfassung von Nr. 89.

Die ergänzende Rangformel bei invertierbarer Momentmatrix M ist richtig: Für unabhängige c̃,c̃′ ist Γ_v das bezüglich M orthogonale Komplement des von M⁻¹c̃,M⁻¹c̃′ aufgespannten Zweiraums. Der Radikalraum der Restriktion entspricht dem Radikal der Gram-Matrix G_v dieses Zweiraums. Daher rk(Q|Γ_v)=4−(2−rk G_v)=2+rk G_v. In Char 2 ist Q ein Quadrat einer Linearform (hier sogar Null wegen Σ c̃=0), die Rangbedingung des Satzes wird nicht übertragen. **Nr. 89 richtig mit den genannten Präzisierungen.**

## 5. Nr. 90: Hankel-Nichtverschwinden widerlegt

Bei der Momentkurve plus e₆ ist p_f(t)=Σ_{i=1}^6 f_i t^i. Für j≥1 und 6j<q−1 hat p_f(t)^j nur Monome vom Grad <q−1. Jede solche Potenzsumme ist Null, einschließlich des eventuell konstanten Terms (Σ1=q=0 im Körper). Also P_j(f)=f(e₆)^j. Für den Bereich 1≤j≤floor((q−2)/6) ist dies eine geometrische Folge. Auch j=0 passt, denn P₀=q+1=1. Eine Hankelmatrix, deren sämtliche Indizes in diesem Bereich (ggf. einschließlich 0) liegen, ist ein äußeres Produkt zweier Potenzvektoren, Rang ≤1. Jede Determinante der Größe ≥2 verschwindet identisch als Polynom, nicht nur auf J_N. Für jede feste Hankelgröße kann q hinreichend groß gewählt werden, sodass alle benötigten Indizes verfügbar sind. Der behauptete allgemeine Nichtverschwindensschritt des konkreten Hankel-Ansatzes ist damit falsch. Dies widerlegt nicht die Existenz anderer Polynome oder anderer Hyperflächen. Die Musterfassung für mehrere Kollisionen bleibt Skizze, insbesondere keine unqualifizierte Anwendung von Newton-Identitäten in kleiner Charakteristik. **Nr. 90 richtig.**

## 6. Nr. 91: Exaktes Flachmodell

Geprüft genau unter M1–M3: |D_g|≥cq² mit festem c>0; für jede gute Richtung E_v=(q−1)1_{B_v/v} auf einem affinen Dreiraum B_v⊂W mit Richtungsraum U_v⊃v; kein Vierraum enthält einen positiven Anteil von D_g (asymptotisch max Anteil o(1)); |J_N∩U_v^⊥|≥cq³ mit N fest. Die Konstanten in M3 und |D_g| dürfen auch verschieden sein, solange sie fest positiv bleiben.

### 6.1 Kreuzung

Für v≠w und x∈B_v ist π=x+span(v,w) eine affine Ebene. Sie enthält eine volle v-Gerade in B_v. Die Summe der v-Liniendefekte über die q parallelen v-Geraden in π ist genau |W∩π|−q, ebenso die Summe über die q w-Geraden. Daher gibt es mindestens q−1 Defektmasse auf w-Geraden der Ebene. Nach M1 ist jede nichtnull w-Linienmasse genau q−1 und die betreffende Gerade liegt in B_w. Somit existiert y∈π∩B_w. Da w⊂U_w, ist x∈B_w+v: aus x−y∈span(v,w) kann der w-Anteil in B_w absorbiert werden. Für alle x∈B_v ergibt das B_v⊂B_w+v, also U_v⊂U_w+v. Weil v⊂U_v, folgt dim(U_v∩U_w)≥2 (Quotient nach U_w hat auf U_v Dimension ≤1). Das Argument trägt insbesondere für das im Original benutzte w∉U_v. Falls w∈U_v, aber v∉U_w, vertauscht man die Rollen. Falls beide Einschließungen gelten, enthält der Schnitt bereits die unabhängigen Richtungen v und w. Damit ist die Paarbedingung für **alle** Paare nachgewiesen. (Tatsächlich benötigt der dargestellte Ebenenschritt w∉U_v nicht.)

### 6.2 Schnittklassifikation

Falls alle U_v identisch sind, liegen alle in einem Vierraum. Sonst wähle verschiedene U₁,U₂. Der Schnitt L hat Dimension genau 2, ihre Summe T Dimension 4. Für jedes weitere U sind U∩U₁ und U∩U₂ mindestens zweidimensional. Wenn U nicht L enthält, müssen diese Schnitte verschieden sein: bei Gleichheit wäre ihr gemeinsamer mindestens zweidimensionaler Raum gerade L. Die verschiedenen Schnitte spannen U auf und liegen in T, also U⊂T. Jedes Mitglied enthält daher L oder liegt in T. Gäbe es U mit L⊂U, U nicht in T und V⊂T, L nicht in V, so wäre U∩T=L und dim(U∩V)=dim(L∩V)≤1, Widerspruch. Folglich enthalten entweder alle L oder alle liegen in T. Das ist der verlangte elementare Beweis der Schnittklassifikation.

### 6.3 Beide Alternativen ausgeschlossen

Im zweiten Fall liegen alle v∈D_g in T, gegen M2 (im tatsächlichen Fenster auch direkt gegen Nr. 88, da O(q^(3/2)) gegenüber Ω(q²)). Im ersten Fall sind sämtliche U_v^⊥⊂L^⊥, und L^⊥ hat q⁴ Elemente. Zähle die Inzidenzen (v,f) mit v∈D_g, f∈J_N∩U_v^⊥. M3 verlangt ≥c²q⁵ solche Inzidenzen. Jede dieser Formen trifft v, und sie trifft weniger als N verschiedene Richtungen, weil m(f)≤N(f)<N. Somit gibt es höchstens N q⁴ Inzidenzen. Für q>N/c² widersprechen sich die Schranken. Also exaktes Modell unmöglich. **Nr. 91 richtig im Modell.**

### 6.4 Was bei der Übertragung fehlt (nur Lokalisierung)

Satz A liefert Mengen von Frequenzen mit E₊≥c(C₀)|Λ|³ und hoher Energie, nicht M1. Die Folgerung „hohe additive Energie ⇒ exakt konstante nichtnegative Linienüberschüsse auf genau einem affinen Dreiraum“ fehlt; selbst eine große Teilmenge von Λ in einer Nebenklasse eines Dreiraums im Dualraum ist noch nicht diese Folgerung. Insbesondere gibt es keine erwiesene Aussage über den Fourierträger aller Defekte bzw. deren Sättigung bei q−1. Auch eine robuste Version von M1 muss erst definiert und bewiesen werden. Für die Kreuzung ist gerade der volle Defekt q−1 und die Lokalisierung der w-Linien in B_w wesentlich: eine lediglich positive Ebenenmasse kann auf viele dünne Linien verteilt sein. Mehrere Flachstücke je Richtung erzeugen keine paarweise Schnittbedingung für jeweils einen gewählten Raum. Die Schnittklassifikation greift daher bislang nicht. In Erweiterungskörpern besteht zusätzlich der Unterschied zwischen additiver F_p-Struktur und F_q-linearer Struktur. M3 ist ebenfalls an die noch zu identifizierenden U_v gekoppelt; A allein liefert sie nicht. Keine Lösung oder neuer Ansatz zu §7 versucht.

## 7. Abschluss für Abnahme

Nr. 86–88 zur Belegart B geeignet. Nr. 89 zur Belegart B unter genauer Rang-/Ausnahmebedingung; der Momentdaten-Befund ist separat exakt reproduziert. Nr. 90 als Widerlegung des konkreten Hankel-Nichtverschwindensschritts B, keine allgemeine Unmöglichkeit von Potenzsummenmethoden. Nr. 91 B ausschließlich für M1–M3; kein allgemeiner Modellausschluss aufgrund von A allein. Nr. 85 bleibt offen. Kein Anlass, die Abbruchregel wegen eines irreparablen Schritts auszulösen. Kein neuer Satz, keine Bearbeitung von §7.

## 8. Reproduzierbarer Code und unveränderte Rohausgabe

Ausgeführt mit `python check.py > raw.log`, NumPy als einzige externe Abhängigkeit. Die Ausgabe wurde direkt aus der erzeugten Datei übernommen, nicht rekonstruiert. Die fünf Fälle sind genau die in Teilfrage 3 geforderten Momentkurvenfälle.

### check.py

```python
import itertools as it
import numpy as np

# Field encodings: primes as residues; extensions in polynomial basis.
# GF(8): x^3+x+1; GF(9): x^2+1.
def tables(q):
    p, e, mod = {8:(2,3,[1,1,0]),9:(3,2,[1,0])}.get(q,(q,1,[0]))
    def digits(a): return [(a//p**i)%p for i in range(e)]
    def enc(a): return sum((x%p)*p**i for i,x in enumerate(a))
    def add(a,b): return enc([x+y for x,y in zip(digits(a),digits(b))])
    def mul(a,b):
        c=[0]*(2*e-1)
        for i,x in enumerate(digits(a)):
            for j,y in enumerate(digits(b)): c[i+j]+=x*y
        for i in range(2*e-2,e-1,-1):
            for j in range(e): c[i-e+j]-=c[i]*mod[j]
        return enc(c[:e])
    A=np.array([[add(a,b) for b in range(q)] for a in range(q)],dtype=np.int16)
    M=np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.int16)
    neg=np.array([next(b for b in range(q) if A[a,b]==0) for a in range(q)])
    inv=np.array([0]+[next(b for b in range(1,q) if M[a,b]==1) for a in range(1,q)])
    return A,M,neg,inv

REF={7:(5040,7),8:(5040,8),9:(4680,9),11:(2760,11),13:(2976,1)}
for q,(want_size,want_hit) in REF.items():
    A,M,neg,inv=tables(q)
    def power(x,n):
        y=np.ones_like(x)
        for _ in range(n): y=M[y,x]
        return y
    t=np.arange(q,dtype=np.int16)
    C=np.vstack([np.column_stack([power(t,j) for j in range(1,7)]),[0,0,0,0,0,1]]).astype(np.int16)
    sigma=np.zeros(6,dtype=np.int16)
    for c in C: sigma=A[sigma,c]
    assert tuple(sigma) in map(tuple,C)
    si=next(i for i,c in enumerate(C) if np.array_equal(c,sigma))
    def direction(i,j):
        d=A[C[i],neg[C[j]]]; b=d[np.flatnonzero(d)[0]]
        return tuple(M[d,inv[b]])
    D={direction(i,j) for i,j in it.combinations(range(q+1),2)}
    hits=set(); pairs=set(); forms=good=0
    for leading in range(6):
        tails=it.product(range(q),repeat=5-leading)
        while True:
            batch=list(it.islice(tails,8192))
            if not batch: break
            F=np.zeros((len(batch),6),dtype=np.int16); F[:,leading]=1
            if leading<5: F[:,leading+1:]=np.array(batch,dtype=np.int16)
            forms+=len(F)
            Y=np.zeros((len(F),q+1),dtype=np.int16)
            for j in range(6): Y=A[Y,M[F[:,j,None],C[None,:,j]]]
            # N=1 iff exactly one equality between adjacent sorted values.
            # A triple has at least two such equalities, hence is excluded.
            Z=np.sort(Y,axis=1); mask=np.sum(Z[:,1:]==Z[:,:-1],axis=1)==1
            V=Y[mask]; good+=len(V)
            if not len(V): continue
            fs=np.zeros(len(V),dtype=np.int16)
            for j in range(6): fs=A[fs,M[F[mask,j],sigma[j]]]
            assert np.all(V[:,si]==fs)
            centered=A[V,neg[fs,None]]
            assert np.all(np.sum(centered==0,axis=1)==2)
            for j in range(1,q-1):
                sums=np.zeros(len(V),dtype=np.int16)
                for col in power(centered,j).T: sums=A[sums,col]
                assert np.all(sums==0)
            for row in centered:
                i,j=map(int,np.flatnonzero(row==0)); assert si in (i,j)
                pairs.add((i,j)); hits.add(direction(i,j))
    assert forms==(q**6-1)//(q-1)
    assert good*(q-1)==want_size and len(hits)==want_hit
    print(f'q={q} sigma={tuple(map(int,sigma))} k={len(D)} projective_forms={forms}')
    print(f'  J2_projective={good} J2_size={good*(q-1)} hit={len(hits)}/{len(D)} sigma_pairs={len(pairs)}')
    print('  sigma_rule=PASS power_sums=PASS source_log=PASS')
    if q==13: print('  sole_direction='+str(tuple(map(int,next(iter(hits))))))
print('ALL 5 MOMENT CASES PASSED')
```

### raw.log

```text
q=7 sigma=(0, 0, 0, 0, 0, 0) k=28 projective_forms=19608
  J2_projective=840 J2_size=5040 hit=7/28 sigma_pairs=7
  sigma_rule=PASS power_sums=PASS source_log=PASS
q=8 sigma=(0, 0, 0, 0, 0, 1) k=36 projective_forms=37449
  J2_projective=720 J2_size=5040 hit=8/36 sigma_pairs=8
  sigma_rule=PASS power_sums=PASS source_log=PASS
q=9 sigma=(0, 0, 0, 0, 0, 1) k=45 projective_forms=66430
  J2_projective=585 J2_size=4680 hit=9/45 sigma_pairs=9
  sigma_rule=PASS power_sums=PASS source_log=PASS
q=11 sigma=(0, 0, 0, 0, 0, 1) k=66 projective_forms=177156
  J2_projective=276 J2_size=2760 hit=11/66 sigma_pairs=11
  sigma_rule=PASS power_sums=PASS source_log=PASS
q=13 sigma=(0, 0, 0, 0, 0, 1) k=91 projective_forms=402234
  J2_projective=248 J2_size=2976 hit=1/91 sigma_pairs=1
  sigma_rule=PASS power_sums=PASS source_log=PASS
  sole_direction=(0, 0, 0, 0, 0, 1)
ALL 5 MOMENT CASES PASSED
```
