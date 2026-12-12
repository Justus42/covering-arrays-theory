# Gegenlese Satz Z7 – Rang 7, Nr. 92–98

| Nr. | Urteil | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| E1–E4 | richtig; stimmen mit der abgenommenen Lesebasis überein; J_N skalarabgeschlossen, Nullform ausgeschlossen | B (bleibt) | §0 |
| 92 (KL) | richtig, einschließlich Nichtnegativität und Klassenenergie | C → B | §1 |
| 93 (F) | richtig mit den angegebenen Konstanten; Schwellen und Quadrupelzählung präzisiert | C → B | §2 |
| 94 (AX) | richtig, einschließlich q ≥ 121 C₀³ und C_A | C → B | §3 |
| 95 (KR) | Schubfachschluss in Schritt 4 liefert die behauptete Konstante nicht; lokal reparierbar durch c_K = β⁴/(16 C₀⁴) | C → B nach Korrektur | §4 |
| 96 (Z7) | richtig nach dieser Korrektur; der geometrische Abschluss benötigt nur c_K > 0 unabhängig von q | C → B nach Korrektur | §5 |
| 97 | beide abstrakten Gegenmodelle tragen; Skalarabschluss des F_p-Modells hat Ordnung q^{7/2}, nicht q⁴ | C → B in korrigierter Fassung | §6 |
| 98 | quantitative Exponentenangabe nicht abgenommen | Skizze | §7 |

**Gesamturteil:** Kein nicht lokal reparierbarer Fehler gefunden. Die qualitative Aussage Z7 ist nach der Korrektur von KR bewiesen. Insbesondere wird kein inverser additiv-kombinatorischer Satz benötigt. Die Brücke von der Spektralenergie zu schweren Dreiräumen und die Achsenschranke tragen. Die Abbruchregel greift nicht; die einzige für Z7 relevante Korrektur ist eine Verkleinerung einer positiven, nur von C₀ abhängigen Konstante. Keine Aussage über die quantitative Exponentenangabe, allgemeine Hüllen oder Rang ≥ 8 abgenommen.

## Lesestand

Repository `Justus42/covering-arrays-theory`, Zweig `claude/zt-rang7b`, Commit [`c41f08cc2bfc0361d8af298e5f481e82cb7f618a`](https://github.com/Justus42/covering-arrays-theory/commit/c41f08cc2bfc0361d8af298e5f481e82cb7f618a). Dateien über diesen festen Commit nachgefragt. Pfade relativ zu `docs/fernziel/`:

| Datei | Blob-SHA |
|---|---|
| `AUFTRAG_CHATGPT_GEGENLESE_Z7.md` | `a7419de2242525eb8a05b96a5dd3d3019ed1aaca` |
| `claude/R3_TQ_RANG7_STRUKTUR_FABLE.md` (vollständig) | `163cdbe0c4ad6f01ca946025944b11c5da57ce1d` |
| `R3_TQ_GEGENLESE_KOLLISIONEN_CHATGPT.md` (§0, §3) | `5657674a17a00e02863267a26ddd168e35e1720c` |
| `R3_TQ_GEGENLESE_DICHOTOMIE_CHATGPT.md` (§3) | `dde2d4a28110177414dfd1ff16f950d5a934593e` |
| `R3_TQ_ZT_ABNAHME_CLAUDE.md` (Nachtrag 11) | `1784081848c53fc75b10a00f98196fae2e20b169` |
| zusätzlich: `R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` (§1.5, Rückübersetzung) | `f5222a0398547439fde05a6998f585488d8d7dc9` |

Keine Repo-Änderung. Handrechnung; kein Code ausgeführt (siehe §8).

## 0. Eingänge E1–E4

Schreibe C = C₀ für die Fensterkonstante (nicht für die Punktlage). H = F_q⁶, D die deduplizierte Menge projektiver Sekantenrichtungen einer Lage von q+1 verschiedenen Punkten. k = |D|, μ(v) die Paarmultiplizität, m(f) = Anzahl annullierter Richtungen, N(f) = Σ_{v⊂ker f} μ(v), J_N = {f : N(f) < N}. X = |F̂|² für F = 1_W − 1/q. Frequenzsummen unnormiert; E[X] bedeutet q⁻⁶ Σ X. Zulässig heißt hier, dass W jede affine Gerade mit Richtung in D trifft, |W| = q⁵ + δ.

### E1

Für jedes v ∈ D ist E_v(l) = |W ∩ l| − 1 zwischen 0 und q−1, und Σ_l E_v(l) = δ. Auf v^⊥ gilt F̂ = Ê_v, da die Summation entlang einer v-Geraden den Wert E_v liefert. Also T_v = q⁵ Σ_l E_v(l)² ≤ q⁵(q−1)δ. Jede Linearform kollidiert auf mindestens zwei der q+1 Punkte (Schubfach), also m(f) ≥ 1, und somit X(f) ≤ δ² für alle f einschließlich 0. Das stimmt mit Nr. 71 und §0 der Kollisionen-Gegenlese überein.

Ferner S = E[X] = (q−1)q⁴ + (1−2/q)δ, und S ≤ E[mX] ≤ k(1−1/q)δ. Also kδ ≥ q⁵ und insbesondere δ > 0. Im Fenster δ ≤ Cq³ gilt k ≥ q²/C. Wegen k ≤ q(q+1)/2 ist C ≥ 2q/(q+1) > 1 notwendig. C ≤ 1 ist daher bereits ausgeschlossen; unten C ≥ 1 ohne Verlust.

### E2

Verschiedene projektive Punkte sind als Paar linear unabhängig. Ihre Annullierungsindikatoren haben Erwartung 1/q und gemeinsame Erwartung 1/q². Das gilt auch im Quotienten H/a, sofern die Bilder vorher dedupliziert und das Nullbild entfernt werden. Genau das geschieht in AX. Keine höhere Unabhängigkeit verwendet.

### E3, Satz R und N1

Die Gegenlese zu Satz R (§3.1 der Dichotomie-Gegenlese) enthält die beiden normierten Energieschranken (q²−1)δ/(2M) und (q²−1)δ/(2h) für Formen mit einer Richtung der Paarmultiplizität ≥ M bzw. mit m ≥ h. Außerhalb beider Mengen gilt N(f) < hM. Setze h = M = 4C, N = 16C². Damit

```
E[X 1_{J_N}] ≥ (q−1)q⁴ − (q²−1)q³/4
             = (q−1)q³(3q−1)/4.
```

Für e_v = q⁻⁶ Σ_{J_N∩v^⊥} X gilt Σ_v e_v ≥ E[X 1_{J_N}] und e_v ≤ Cq³. Die e_v < q³/2 tragen höchstens q⁴(q+1)/4 bei. Die verbleibende Summe ist mindestens q³(2q²−5q+1)/4. Für q ≥ 5 gibt es somit mindestens q²/(4C) Richtungen mit e_v ≥ q³/2. Unnormiert ist das q⁹/2. Kein Wechsel der Normierung vergessen.

Mit μ₀ = k/q ≥ q/C hat m die Varianz μ₀(1−1/q). Aus m ≤ N(f) folgt für q > 16C³

```
|J_N| ≤ Cq⁵ (1−16C³/q)^(-2).
```

Eine explizite hinreichende Schwelle ist q ≥ 300 C³: Dann ist der letzte Faktor ≤ (75/71)² < 9/8. Die Inzidenzsumme Σ_v |J_N∩v^⊥| ist höchstens N|J_N| ≤ 18 C³q⁵. Richtungen mit |J_N∩v^⊥| > 144 C⁴q³ gibt es daher höchstens q²/(8C). Nach Entfernung solcher Richtungen bleiben g ≥ q²/(8C) mit beiden Eigenschaften von E3. Das entspricht exakt §3.2 der Kollisionen-Gegenlese. Die additive Energie aus Satz A ist unnötig.

Für t ∈ F_q* gilt ker(tf) = ker f und N(tf) = N(f), also J_N skalarabgeschlossen. N(0) = binom(q+1,2) ≥ N für obige Schwelle, daher 0 ∉ J_N. Das ist wichtig, weil eine nichttriviale Skalarklasse genau q−1 Formen enthält. Die Nullform zählt sonst in der FT-Konvention mit.

### E4

Für einen linearen Vierraum U ergibt das bereits abgenommene Lemma S (§3.3 der Kollisionen-Gegenlese) die normierte Schranke E[X 1_{Φ(D∩U)}] ≤ q^{3/2}δ. In J_N wird jede Form von höchstens N Richtungen gezählt; folglich

```
Σ_{v∈D∩U} e_v ≤ N q^{3/2}δ.
```

Für gute Richtungen ist e_v ≥ q³/2, also |G∩U| ≤ 2N q^{3/2}δ/q³ ≤ 32 C³q^{3/2}. E4 stimmt. Die Schranke gilt auch für kleinere lineare Unterräume durch Einbettung in einen Vierraum.

## 1. Nr. 92: Lemma KL

Für f ≠ 0 setze h_a = |W∩f⁻¹(a)|−q⁴. Die Hyperebene enthält q⁵ Punkte, und f annulliert ein v ∈ D; sie zerfällt in genau q⁴ v-Geraden. Daher h_a ist die Summe ihrer E_v, insbesondere h_a ≥ 0. Die Gesamtsumme ist δ.

Für einen beliebigen festen nichttrivialen additiven Charakter χ von F_q gilt F̂(tf) = Σ_a h_a χ(ta) (oder die komplex konjugierte Konvention, ohne Änderung von X). Die Orthogonalität Σ_t χ(t(a−b)) = q·1_{a=b} gilt auch in Erweiterungskörpern: bei a ≠ b permutiert Multiplikation mit a−b den Körper. Somit

```
Σ_{t∈F_q} X(tf) = q Σ_a h_a²,
X(0) = δ²,
Y(f) = q Σ_a h_a² − δ².
```

Wegen Σ h_a² ≤ (max h_a)δ folgt max h_a ≥ (Y(f)+δ²)/(qδ). Gilt für jede nichttriviale Form. Keine Annahme über Primkörper oder Charakteristik. **KL richtig.**

## 2. Nr. 93: Satz F

Fixiere v ∈ G und schreibe E = E_v auf H/v ≅ F_q⁵. Konstanten unverändert:

```
τ = q⁷/(600 C⁴),        η = 1/(600 C⁵),
c_P = η⁴/(20 C⁵),      β = c_P/(290 C⁴),
c_Ψ = c_P β/(4C).
```

### 2.1 Klassen und schwere Hyperebenen

Für q ≥ 145 gilt 144 C⁴ q³/(q−1) ≤ 145 C⁴q². Wegen 0 ∉ J_N und Skalarabgeschlossenheit ist das eine Klassenzahlschranke. Klassen mit Y < τ tragen zusammen höchstens (145/600)q⁹ < q⁹/4. Die übrigen Klassen Φ_v tragen damit mindestens q⁹/4. Aus Y ≤ (q−1)δ² ≤ C²q⁷ folgt |Φ_v| ≥ q²/(4C²).

KL liefert pro Klasse eine Hyperebene mit Überschuss mindestens τ/(qδ) ≥ ηq³. Im Quotienten ist die Urbild-Hyperebene eine affine Vierdimensionsebene M_f und ihr E-Gewicht ist exakt der Hyperebenenüberschuss. Verschiedene Skalarklassen liefern verschiedene Normalenrichtungen, also nichtparallele Hyperebenen. Die Wahl eines schweren M_f pro Klasse genügt. Bis hierher alle Konstanten richtig.

### 2.2 Quadrupelzählung (Schritt 3)

Gewicht eines geordneten Quadrupels ist das Produkt der vier E-Werte, Wiederholungen erlaubt. Die Summe S₄ = Σ_{[f]∈Φ_v} E(M_f)⁴ zählt dieses Gewicht mit der Zahl der gewählten M_f, die alle vier Punkte enthalten.

* Affiner Rang 3: Der Annullator des zugehörigen Richtungsdreiraums im fünfdimensionalen Quotienten hat Dimension 2, also q+1 projektive Punkte. Je Normalenrichtung höchstens ein M_f. Gesamtbeitrag ≤ (q+1)δ⁴.
* Affiner Rang ≤ 1: Sind nicht alle vier Punkte gleich, kann man eines von sechs Indexpaaren mit verschiedenen Punkten wählen. Die übrigen beiden liegen auf ihrer eindeutig bestimmten Geraden, deren Masse ≤ q(q−1) ist. Die gewichtete Summe ist daher ≤ 6δ²[q(q−1)]². Die vollständig gleichen Quadrupel liefern Σ_y E(y)⁴ ≤ (q−1)³δ. Zusammen ≤ 7q⁴δ² (δ ≥ 1). Multiplizität höchstens 145 C⁴q². Das schließt auch die vielfach wiederholten Punkte ein.
* Affiner Rang 2: Mindestens drei der vier Punkte sind affininvariant unabhängig (nicht kollinear). Es gibt vier Möglichkeiten, den verbleibenden Index auszulassen. Sind die drei Punkte im M_f gewählt, liegt der vierte auf der von ihnen erzeugten affinen Ebene Π ⊂ M_f; seine Gewichtssumme ist ≤ P_f = max_{Π⊂M_f, dim Π=2} E(Π). Die Summe der Tripelgewichte ist ≤ E(M_f)³. Insgesamt pro M_f höchstens 4E(M_f)³P_f. Dass manche Quadrupel mehrfach erfasst werden, ist hier zulässig.

Es gibt keine weitere Rangklasse, weil vier Punkte höchstens affinen Rang 3 haben. Die in der Lieferung angegebenen Faktoren 7 und 4 sind damit begründet.

### 2.3 Untergrenze für Σ P_f (Schritt 4)

Die Untergrenze ist S₄ ≥ η⁴q¹⁴/(4C²). Die beiden Fehlerbeiträge der Ränge 3 und ≤1 sind insgesamt höchstens

```
(q+1) C⁴q¹² + 1015 C⁶q¹²
≤ (2 C⁴ + 1015 C⁶) q¹³.
```

Für die tatsächlich angegebene Konstante c_P genügt es, diesen Fehler auf ein Fünftel der Untergrenze zu beschränken, nicht bloß auf die Hälfte. Wähle beispielsweise

```
q ≥ 20 C² (2 C⁴ + 1015 C⁶)/η⁴.
```

Dann tragen die Rang-2-Quadrupel mindestens η⁴q¹⁴/(5C²). Andererseits ist ihr Beitrag ≤ 4δ³ Σ P_f ≤ 4 C³q⁹ Σ P_f. Daher exakt

```
Σ P_f ≥ η⁴ q⁵/(20 C⁵) = c_P q⁵.
```

Das füllt die asymptotische Konstantenstelle der Lieferung aus; kein Verlust nötig.

### 2.4 Schwere Ebenen und Schubfach (Schritte 5–7)

Der Beitrag der Klassen mit P_f < βq³ ist höchstens 145 C⁴q² βq³ = c_P q⁵/2. Jede Ebene enthält q² Punkte und E ≤ q−1, somit P_f ≤ q²(q−1) < q³. Also gibt es mindestens c_P q²/2 Klassen mit P_f ≥ βq³ (die strikte Version folgt ebenfalls). Für jede solche Klasse wähle eine maximierende Ebene.

Die behauptete Schranke für die Zahl aller schweren affinen Ebenen benötigt eine kurze Präzisierung. Zwei *verschiedene* affine Ebenen schneiden sich in höchstens q Punkten (auch disjunkt möglich). Sei L = floor(2C/β)+1. Existierten L schwere Ebenen, wäre die Masse ihrer Vereinigung nach der ersten Bonferroni-Ungleichung mindestens

```
L β q³ − binom(L,2) q(q−1) ≥ L β q³/2 > Cq³,
```

sobald q ≥ (L−1)/β. Widerspruch. Das Argument wählt nur eine feste Teilfamilie; es darf nicht unkontrolliert über sämtliche Paare einer möglicherweise q-abhängig großen Familie summieren. Damit höchstens 2C/β schwere Ebenen.

Eine Ebene Π_v wird folglich von mindestens (c_P q²/2)/(2C/β) = c_Ψ q² der Klassen gewählt. Ihr Urbild B_v ist ein affiner Dreiraum x_v+U_v, v ⊂ U_v. Es besteht aus q² v-Geraden, also |W∩B_v|−q² = E(Π_v) ≥ βq³. Jede zugewiesene Klasse liegt in J_N∩U_v^⊥ und hat Y ≥ τ. Da mindestens eine solche Klasse existiert, gilt |D∩U_v| ≤ m(f) ≤ N(f) < N. **Satz F mit allen angegebenen Konstanten richtig.** Mehrere schwere Ebenen sind ausdrücklich zugelassen und die Auswahl erfolgt erst nach der Zählung.

## 3. Nr. 94: Lemma AX

Sei a ein projektiver Punkt von H; Z die deduplizierten nichtnull projektiven Bilder von D∖{a} in H/a, z = |Z|.

### 3.1 Überdeckung und Energie

Für f ∈ a^⊥ existiert w ∈ D mit f(w)=0. Falls w=a, kommt a^⊥ selbst als Überdeckungsstück vor, und a∈D liefert T_a ≤ q⁵(q−1)δ. Falls w≠a, liegt f in ⟨a,w⟩^⊥ ⊂ w^⊥. Je Bild in Z genügt ein Repräsentant w; derselbe Quotientenpunkt bedeutet derselbe zweidimensionale Spannraum mit a. Nichtnegative Energie erlaubt Überzählung. Insgesamt

```
Σ_{a^⊥} X ≤ (z+1) q⁵(q−1)δ.
```

Für a∉D kann das +1 entfallen; für a∈D ist die Aussage sogar direkt aus T_a richtig. Der Fall a∈D ist also kein Loch. Nullform mitgezählt und unschädlich.

### 3.2 Chebyshev im Quotienten

Für gleichverteiltes f∈a^⊥ definiere L(f) als Anzahl annullierter Punkte von Z. Wegen E2 gilt E L=z/q, Var L=(z/q)(1−1/q). Jeder annullierte Bildpunkt hat wenigstens eine annullierte ursprüngliche Richtung; daher L(f) ≤ m(f) ≤ N(f), auch falls a∈D. Für z>2Nq ist J_N∩a^⊥ ⊂ {L<N}, und Chebyshev ergibt

```
|J_N∩a^⊥| ≤ q⁵ [(z/q)(1−1/q)]/(z/q−N)² ≤ 4q⁶/z.
```

Die Dimension von a^⊥ ist 5, nicht 6; der zusätzliche Faktor q kommt aus Chebyshev. Genau wie in der Lieferung.

### 3.3 Konstanten und Achsenzahl

Ist z ≤ 2Nq = 32 C²q, so gibt die Überdeckung höchstens 33 C³q¹⁰. Für q ≥ 121 C³ ist das ≤ 3 C^{3/2} q^{21/2}.

Andernfalls kombinieren wir die Überdeckung mit der Zählschranke und X ≤ δ². Für z>32C²q ist

```
Σ_{J_N∩a^⊥} X ≤ min{(z+1)q⁶δ, 4q⁶δ²/z}
               ≤ 2 sqrt(1+1/z) q⁶δ^{3/2}
               ≤ 2.01 C^{3/2} q^{21/2}
               ≤ 3 C^{3/2} q^{21/2}.
```

Die numerische Schranke 2.01 gilt unter der genannten Schwelle sicher, da z>32C²q≥3872. Die Achsenfolgerung zählt Paare (v, [f]) mit v∈G_a und einer der mindestens c_Ψ q² zugewiesenen Klassen. Alle diese Klassen liegen in J_N∩a^⊥ und jede Klasse kann höchstens N Richtungen bedienen, denn ihre Vertreter haben m(f) ≤ N(f)<N. Klassenenergie Y≥τ und disjunkte Skalarklassen geben

```
|G_a| c_Ψ q² τ ≤ N Σ_{J_N∩a^⊥} X.
```

Somit |G_a| ≤ (28800 C^{15/2}/c_Ψ) q^{3/2}. Der Faktor q^{3/2} entsteht aus 21/2 − (2+7), nicht aus einer Zählung einzelner Formen. **AX richtig einschließlich C_A.**

## 4. Nr. 95: Satz KR – einzige für Z7 nötige Korrektur

Fixiere w∈D, I=G∖{w}, n=|I|≥g−1, und β₂=β²/(2C). Die Lieferung wählt c_K=β²/(4C²). Der Beweis bis unmittelbar vor dem letzten Schubfachschluss trägt; für den Schluss ist eine kleinere Konstante ausreichend.

### 4.1 Massenübertrag (Schritt 1)

Für v∈I sind v und w verschieden, also spannen sie einen Zweiraum. B_v+⟨w⟩ ist eine Vereinigung affiner Ebenen dieser Richtung. Jede solche Ebene zerfällt sowohl in q v-Geraden als auch in q w-Geraden. Die beiden Summen der Geradenüberschüsse sind jeweils |W∩π|−q. Somit E_w((B_v+w)/w) = E_v((B_v+w)/v) ≥ E_v(B_v/v) ≥ βq³. Die Ungleichung benutzt die Nichtnegativität, keine vollen Geraden. Ist w⊂U_v, dann ist B_v+w=B_v und F_v=(B_v+w)/w eine affine Ebene; sonst ist F_v ein affiner Dreiraum. Beide Fälle erfasst.

### 4.2 Cauchy–Schwarz und Paarzahl (Schritt 2)

Setze L(y)=Σ_{v∈I}1_{F_v}(y). Gewichtetes Cauchy–Schwarz gibt

```
Σ_{v,v′∈I} E_w(F_v∩F_v′) = Σ_y E_w(y)L(y)²
  ≥ (Σ_v E_w(F_v))²/δ ≥ n²β²q³/C.
```

Bezeichne die Zahl der geordneten Paare mit Schnittmasse ≥ β₂q³ durch H₀. Alle Schnittmassen sind ≤ δ ≤ Cq³. Somit

```
n² β² q³/C ≤ H₀ Cq³ + n² β₂q³,
H₀ ≥ n² β²/(2C²) ≥ (g−1)² β²/(2C²).
```

Das ist eine Untergrenze als reelle Zahl; keine Aufrundung verwendet.

### 4.3 Schnittfälle und Mehrfachstücke (Schritt 3)

Für q ≥ 1/β₂ ist β₂q³ ≥ q² > q(q−1). Ein schwerer Schnitt hat also Dimension ≥2. Ziehe höchstens g Diagonalpaare ab. Ist der Schnitt dreidimensional, so sind die beiden F_v gleiche affine Dreiräume. Ihre Urbilder im H sind gleiche affine Vierraumstücke B_v+w, insbesondere v′⊂U_v+⟨w⟩. E4 liefert höchstens 32 C³q^{3/2} mögliche v′ je v; insgesamt höchstens 32 C³q^{3/2}g solcher geordneten Paare. Falls beide F_v affine Ebenen sind und gleich, ist ihr Schnitt gerade eine Ebene, nicht dieser Ausnahmefall. Ebenso für Ebene in Dreiraum. Alle übrigen schweren Schnitte sind affine Ebenen P mit E_w(P) ≥ β₂q³.

Das Bonferroni-Argument aus §2.4 mit β₂ statt β ergibt höchstens M=2C/β₂ schwere Ebenen im ganzen H/w, sofern q ≥ floor(2C/β₂)/β₂. Es werden nicht nur die Ebenen eines einzelnen F_v gezählt. Sei n_P=#{v∈I : P⊂F_v}. Jedes verbleibende Paar trägt zu mindestens einem n_P² bei. Daher

```
Σ_P n_P² ≥ (g−1)² β²/(2C²) − g − 32 C³q^{3/2}g.
```

Für g≥8 gilt (g−1)² ≥ 3g²/4. Wegen g≥q²/(8C) reicht beispielsweise

```
sqrt(q) ≥ 64 C³(1+32 C³)/β²
```

zusammen mit g≥8, um g+32 C³q^{3/2}g ≤ β²g²/(8C²) sicherzustellen. Dann tatsächlich Σ_P n_P² ≥ β²g²/(4C²). Bis hierhin ist Schritt 4 der Lieferung korrekt.

### 4.4 Reparatur des Schubfachschlusses

**Fehlerstelle:** Aus Σ_P n_P² ≥ β²g²/(4C²) folgt ohne weitere Begründung nicht, dass ein n_P ≥ β²g/(4C²) ist. Dazu würde beispielsweise Σ_P n_P ≤ g genügen. Diese Disjunktheit liegt nicht vor: Ein F_v kann mehrere schwere Ebenen enthalten, und der Beweis erlaubt das ausdrücklich. Die behauptete Konstante ist somit an dieser Stelle nicht gerechtfertigt (nicht als falsch für alle zulässigen W nachgewiesen).

**Lokale Reparatur (drei Zeilen):** Da n_P ≤ g und höchstens 2C/β₂ Ebenen vorliegen,

```
Σ_P n_P ≤ (2C/β₂)g,
Σ_P n_P² ≤ (max_P n_P)(2C/β₂)g,
max_P n_P ≥ (β²/(4C²))(β₂/(2C))g = β⁴g/(16C⁴).
```

Ersetze daher in Satz KR und §5 durchgängig

```
c_K := β⁴/(16 C⁴) > 0.
```

Keine Änderung an β₂, F oder AX. Die Originalkonstante ist für den qualitativen Abschluss nicht erforderlich.

Wähle eine Ebene P_w mit n_{P_w}≥c_K g. Ihr Urbild hat einen dreidimensionalen Richtungsraum A_w, der w enthält. Für alle v∈V_w={v∈I : P_w⊂F_v} gilt A_w⊂U_v+⟨w⟩. Dann dim(A_w∩U_v)≥3+3−4=2, weil dim(U_v+⟨w⟩)≤4. Falls w⊂U_v, erhält man sogar A_w=U_v. Somit trägt die einseitige Kreuzung vollständig mit der korrigierten Konstante. **KR ist lokal repariert, auch bei mehreren Flachstücken pro Richtung.**

## 5. Nr. 96: Zusammensetzen zu Z7

In diesem Abschnitt bezeichnet c_K die korrigierte Konstante aus §4.4. Verwende KR nur für w∈G. Für jedes v∈G sei d_v die Zahl der w∈G mit v∈V_w. Es gilt Σ_v d_v≥c_K g². Also

```
Σ_{w₁,w₂∈G}|V_{w₁}∩V_{w₂}| = Σ_v d_v² ≥ c_K² g³.
```

Sind H₁ Paare mit Schnittzahl ≥ c_K²g/2, liefert die triviale obere Schranke g pro Paar

```
c_K²g³ ≤ H₁ g + g² c_K²g/2,
H₁ ≥ c_K²g²/2.
```

Das ist wieder eine untere reelle Schranke; Diagonalen sind zugelassen.

Sei ein solches Paar fest und A_i=A_{w_i}. Für v im gemeinsamen V gilt dim(U_v∩A_i)≥2. Schreibe P_i=U_v∩A_i. Im Dreiraum U_v schneiden sich P₁,P₂ nichttrivial.

* dim(A₁∩A₂)=0: unmöglich.
* dim(A₁∩A₂)=1: Der gemeinsame projektive Punkt a liegt in U_v. AX beschränkt die gemeinsamen v auf C_A q^{3/2}.
* dim(A₁∩A₂)=2: Schreibe L=A₁∩A₂, T=A₁+A₂, dim T=4. Falls P₁+P₂ mindestens Dimension 3 hat, ist U_v=P₁+P₂⊂T, also v∈G∩T. Sonst P₁=P₂=L⊂U_v; ein beliebiger, vor der Wahl von v fixierter projektiver Punkt a∈L genügt für AX. E4 und AX liefern zusammen höchstens (32 C³+C_A)q^{3/2} gemeinsame v. Das gilt auch, wenn P_i selbst dreidimensional ist.
* dim(A₁∩A₂)=3: A₁=A₂.

Für q mit sqrt(q) > 16 C(32 C³+C_A)/c_K² gilt wegen g≥q²/(8C)

```
(32 C³+C_A)q^{3/2} < c_K²g/2.
```

Daher können alle H₁ schweren Paare nur A₁=A₂ haben. Weil w_i⊂A_i, liegen die zu einem festen w₁ möglichen w₂ dann im Dreiraum A₁. E4 (Einbettung in einen Vierraum) beschränkt die Zahl aller solchen Paare auf 32 C³q^{3/2}g < c_K²g²/2. Widerspruch zur unteren Paarzahl. Die Konstantenverkleinerung in KR beeinflusst nur die Schwelle, nicht diesen Schluss.

### Schwellenbuchhaltung und Rückübersetzung

Sämtliche Bedingungen sind endlich viele untere Schranken für q, deren rechte Seiten nur von C abhängen:

- E3/Skalarklassen: q ≥ 300 C³ und q ≥ 145;
- Satz F: q ≥ 20 C²(2 C⁴+1015 C⁶)/η⁴ sowie q ≥ floor(2C/β)/β;
- AX: q ≥ 121 C³;
- KR: q ≥ 1/β₂, q ≥ floor(2C/β₂)/β₂, q² ≥ 64 C (g≥8) und sqrt(q) ≥ 64 C³(1+32 C³)/β²;
- Schluss: sqrt(q) > 16 C(32 C³+C_A)/c_K².

Man wähle q₀(C) größer als alle benötigten Schwellen. Hier wird weder eine untere Schranke aufgerundet noch eine von q abhängige Konstante als absolut ausgegeben. Die Konstanten η, c_P, β, c_Ψ, C_A, β₂, c_K hängen ausschließlich von C ab. Sie sind unabhängig von der Sekantenlage, vom Charakter und von der Charakteristik.

Damit für jedes feste C₀ und alle hinreichend großen Primzahlpotenzen q: kein zulässiges W mit δ≤C₀q³. Die FT-Rückübersetzung (§1.5) lautet für kurze Arrays b=q^{q−1}, s=q^{q+1−r}δ, also s/(b/q²)=δ/q^{r−4}. Für r=7 ist das δ/q³. Falls normalisierte Spalten gleich sind, erzwingt die Paarebenenbedingung ohnehin W=H, also δ=q⁶−q⁵; dieser entartete Fall ist außerhalb des Fensters. Folglich Z-T im angegebenen periodischen Rang-7-Fall. Es ist keine Aussage über beliebige Ausreißer außerhalb einer Hülle.

**Nr. 96: C → B nach Einfügung der lokalen KR-Korrektur empfohlen.**

## 6. Nr. 97: Gegenmodelle (kurz)

Diese betreffen abstrakte nichtnegative Defektfunktionen auf F_q⁵, nicht die Realisierbarkeit als E_v eines W. Unter „großem Spektrum“ muss beim Bohr-Kasten eine feste positive relative Fourierbetragschwelle verstanden werden, nicht der gesamte nichtverschwindende Fourierträger.

**Bohr-Kasten.** Wähle drei linear unabhängige a,b,c und L=floor(q^{2/3}) für Primzahlen q. Der Kasten B hat L³=Θ(q²) Punkte, E=(q−1)1_B Masse Θ(q³). Im dreidimensionalen Spannraum schränkt mindestens eine der Koordinaten die Punkte einer affinen Ebene durch eine nichttriviale lineare Gleichung ein. Nach Fixierung der anderen beiden Kastenkoordinaten gibt es höchstens einen Wert der dritten; also |Π∩B|≤L² und E(Π)=O(q^{7/3})=o(q³). Kleinere Schnittdimensionen sind eingeschlossen. Die Fouriertransformierte ist ein Produkt dreier geometrischer Summen der Länge L. Für Frequenzkoordinaten mit ganzzahligen Repräsentanten |u_i|≤c q/L (c kleine feste positive Konstante) bleiben die Phasen in einem kurzen Kreisbogen, sodass alle drei Summen Betrag ≥c′L haben. Umgekehrt erzwingt eine feste relative Schwelle |u_i|=O(q/L) durch die geometrische Summenformel. Die beiden restlichen Koordinaten sind frei. Also hat das große Spektrum Θ((q/L)³ q²)=Θ(q³) Formen. Ein kleiner darin enthaltener Kasten mal F_q² hat eine Summenmenge von Größe O(q³), daher per Cauchy–Schwarz additive Energie Ω(q⁹). Das reicht für den behaupteten Gegenmodellcharakter.

Der Skalarabschluss dieses großen Spektrums hat Θ(q⁴) Formen: obere Schranke durch Multiplikation mit q−1; untere durch die Θ((q/L)³)=Θ(q) primitiven positiven Tripel im kleinen Frequenzkasten. (Der Anteil nichtprimitiver Tripel ist höchstens Σ_{d≥2} d⁻³<1.) Zwei solche Tripel können modulo q nur dann proportional sein, wenn sie rational proportional sind: ihre Kreuzprodukte haben Betrag O(q^{2/3})<q. Als primitive positive Tripel sind sie dann gleich. Ihre disjunkten nichtnull Skalarorbits in den ersten drei Koordinaten geben Θ(q²) Tripel, und die zwei freien Koordinaten liefern q². Die erste Gegenfamilie stimmt in dieser Lesart.

**F_p-Unterraum.** Für q=p² sei B=F_p⁴×{0} in F_q⁵. Masse (q−1)p⁴=Θ(q³). Die Schnittmenge einer affinen F_q-Ebene mit B ist leer oder eine affine F_p-Menge der Dimension höchstens 2: F_p-linear unabhängige Vektoren aus F_p⁴ bleiben über F_q unabhängig (Rang eines F_p-Matrixminors unverändert). Daher höchstens p²=q Punkte, also Ebenenmasse O(q²). Für einen nichttrivialen Charakter via Spur besteht der Fourierträger aus Λ=L₀⁴×F_q, wobei L₀ eine eindimensionale F_p-Linie in F_q ist (Spurpaarungsannullator von F_p, ggf. skaliert). |Λ|=p⁴q=q³. Alle Fourierbeträge dort gleich der Masse; Λ ist additive Untergruppe, E₊(Λ)=|Λ|³.

**Korrektur:** Die Skalarmultiplikationen von L₀ laufen über genau p+1 verschiedene F_p-Linien in F_q. Die zugehörigen vierten Potenzen schneiden sich paarweise nur in 0. Somit hat der Skalarabschluss exakt

```
q [1+(p+1)(p⁴−1)] = Θ(q^{7/2}),
```

nicht Θ(q⁴). Auch das ist asymptotisch größer als 144 C⁴q³. Dieser Fehler berührt §1–5 nicht. Präzisierung zu beiden Modellen: Die Größe des Skalarabschlusses des *ganzen* großen Spektrums allein sagt noch nicht, dass keine kleinere skalarabgeschlossene Teilmenge die in E3 geforderte Energie tragen könnte. Der tatsächliche Ausschluss erfolgt durch Satz F unter E3, nicht durch diese bloße Größenbemerkung. Die abstrakten Gegenmodelle widerlegen die unqualifizierte Brücke „große additive Energie ⇒ schwere affine Ebene der Defekte“; sie sind keine Gegenmodelle zu Z7.

Die Literaturangaben zu inversen Sätzen wurden nicht verifiziert, da nicht verwendet und nur kurze Einordnung beauftragt war.

## 7. Nr. 98 und Grenzen (§7–8 der Lieferung)

Die expliziten Schwellen sind polynomial in C (einschließlich der korrigierten KR-Konstante); das ist konsistent mit der Skizze einer kleinen positiven Exponentenverbesserung. Die konkrete Fable-Buchhaltung C₀^{367} und ε₀≈1/370 habe ich nicht geprüft; sie darf insbesondere nicht ohne erneute Rechnung der korrigierten Konstante übernommen werden. Kein neuer quantitativer Satz in dieser Gegenlese.

Die qualitative Rückübersetzung bis Rang 7 trägt. Die Sättigungsskala in §8 ist rangabhängig; aus diesem Beweis folgt kein Ausschluss für Rang ≥8, keine Aussage zum allgemeinen vollen Rang, zu nichtlinearen Hüllen oder KV-L. Keine dieser offenen Richtungen hier weiter bearbeitet.

## 8. Code / Rohausgabe

Kein Code ausgeführt. Die Prüfschritte sind exakte Handrechnungen (Orthogonalität, gewichtete Zählung, Bonferroni, Cauchy–Schwarz, lineare Dimensionsformel); ein Test bei kleinen q würde insbesondere den asymptotischen Schubfachschluss oder die korrigierte Schwelle nicht bestätigen. Es gibt deshalb keine Rohausgabe. Nicht als rechnerisch getesteter oder Lean-formalisierter Beweis ausgeben.

## Abnahmeempfehlung

1. Nr. 92–94: B, mit den oben ausgeschriebenen Präzisierungen.
2. Nr. 95–96: B nach Einfügung der Reparatur §4.4 und durchgängiger Ersetzung von c_K in §5 der Fable-Lieferung.
3. Nr. 97: B als abstrakte Gegenmodelle, Skalarabschluss des F_p-Beispiels korrigieren; keine Realisierbarkeit behaupten.
4. Nr. 98: Skizze; konkrete Exponenten nicht abnehmen.

**Entscheidung:** Z7 qualitativ geschlossen nach der lokalen Korrektur. Es bleibt kein offener Beweisschritt innerhalb der hier geprüften periodischen Rang-7-Aussage. Das ist eine mathematische Gegenlese, keine Repo-Abnahmehandlung.
