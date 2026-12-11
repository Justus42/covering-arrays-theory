# Lemma Z: Angriff über kritische Verkürzung und gemeinsame Hamming-Löcher

Stand 11.12.2026. Ausgangsbasis: `Justus42/covering-arrays-theory`, `claude/mehrwuerfel @ 93684d9358aa65b30753e39f57e91f030c37a07c`, insbesondere Fables MK-KAPAZITAET und die Gegenlese im vorangegangenen Auftrag; `ANSAETZE.md`, Abschnitt TQ-PROJ; SATZ_E und IDEEN_KORRELATION_SICHTUNG. Keine Repoänderung. Neue Handherleitungen unten, nicht unabhängig gegengelesen. Kein Beweis von Z, keine vollständige Neuheitsprüfung.

## 1. Gemeinsamer privater Kern (Beweisvorschlag KV1)

Sei S ⊆ [q]^(q+2) lochfrei bezüglich aller 2-Flächen, B=q^q, d=|S|−B, b=B/q=q^(q−1), k=q+1. Fixiere i. Setze A=π_{−i}(S), |A|=B+δ, 0≤δ≤d. A trifft jede Koordinatengerade, denn deren Urbild ist eine 2-Fläche von S. Für jede der k Geradenorientierungen gilt Σ_ℓ(|A∩ℓ|−1)=δ.

Definiere P⊆A als Menge der Punkte z, deren Faser in S genau einen Punkt enthält und deren sämtliche k Koordinatengeraden in A Singletons sind. P ist eine unabhängige Menge im Hamminggraphen (Minimaldistanz mindestens 2). Die Zahl der A-Punkte auf Nichtsingleton-Geraden ist höchstens 2kδ, da m≤2(m−1) für m≥2. Die Zahl mehrfacher Fasern ist höchstens d−δ. Also

**|P| ≥ B+δ−2kδ−(d−δ) = B−d−2qδ ≥ B−(2q+1)d.**

Schreibe T_a={π_{−i}(p): p∈S, p_i=a}. Jedes T_a ist lochfrei bezüglich aller 2-Flächen in [q]^k und |T_a|=b+s_a, s_a≥0, Σ_a s_a=d. Der Radius-1-Hammingball in dieser kritischen Dimension hat genau 1+k(q−1)=q² Punkte. Setze H_a=[q]^k \ N_1(T_a), h_a=|H_a|.

Für z∈P besitzt der Radius-1-Ball genau einen Punkt aus A: z selbst. Somit liegt z für alle Farben außer seiner eindeutigen Farbe in H_a. Für jede Farbenmenge C⊆[q] folgt

**|∩_{a∈C} H_a| ≥ |P|−Σ_{a∈C}|T_a| ≥ (q−|C|)b−(2q+1)d−Σ_{a∈C}s_a.**

Insbesondere h_a≥(q−1)b−(2q+1)d−s_a, für jede Farbe und jede gestrichene Koordinate. Bei d≤C₀ B/q²=C₀ b/q gilt h_a≥(1−O_{C₀}(1/q))qb. Für jede feste Fraktion 0<α<1 und jede Wahl von höchstens αq Farben ist der gemeinsame Lochkern mindestens (1−α−O_{C₀}(1/q))B groß. Keine Geradeneinfachheit, kein K=0, keine Körperstruktur. Das sind notwendige Bedingungen, keine Existenzbehauptung.

## 2. Skalierungsziel KV-H (offen)

**Für jedes feste C₀ gilt für alle 2-flächenlochfreien T⊆[q]^(q+1) mit |T|=b+s, 0≤s≤C₀ b/q²: |[q]^(q+1)\N₁(T)|=o(qb), gleichmäßig über T.**

KV-H würde das billige Fenster und damit Lemma Z schließen: Wähle in KV1 eine Farbe mit s_a≤d/q≤C₀ b/q². Ihre Lochzahl ist ≥(1−o(1))qb, im Widerspruch zu KV-H. Für jedes feste C₀ genügt derselbe Widerspruch; damit d=ω(B/q²). KV-H ist eine stärkere hinreichende Aussage über die kürzere Klasse und könnte auch falsch sein, ohne Z zu widerlegen.

Quantitativ: Falls für alle verkürzten T eine Schranke h(T)≤M(q)q²s gilt, ergibt KV1 mit einer minimalen Farbe

**d ≥ (q−1)b/[q M(q)+2q+1+1/q].**

M(q)=o(q) würde einen skalierenden Gewinn bringen; M=O(1) gäbe Ω(B/q); M=O(q^(1−η)) gäbe Ω(q^η B/q²) für 0<η≤1. Falls die Abschätzung nur im billigen Fenster gilt, ist die Folgerung auf dieses Fenster zu beschränken.

### Warum die bisherige Rechnung nicht genügt

Für T in kritischer Dimension sei P₁^T = Anzahl belegter Geraden − k b. Es gilt 0≤P₁^T≤ks, da jede Geradenorientierung mindestens b Geraden trifft und höchstens |T|. Sei t(x) die Zahl belegter Richtungen durch x∉T, V_T=Σ_{x∉T}(t(x)−1)_+. Aus Σ t=q(kb+P₁^T)−k(b+s), |T^c|=(q²−1)b−s und k=q+1 folgt exakt

h(T)=V_T+q(s−P₁^T).

Mit V_T≤Σ_F(a_F b_F−m_F)≤q binom(k,2)s folgt nur h≤(q binom(k,2)+q)s=Θ(q³s). Der fehlende Faktor ist also nicht aus der ersten Momentenbilanz zu bekommen. KV-H verlangt eine echte Stabilitätseigenschaft im kritischen Hammingraum, nicht bloß eine Umformulierung dieser Bilanz. Die kurze Klasse enthält bei Primzahlpotenzen exakte OA/1-perfekte Codes, bei denen h=0.

## 3. Alternative: KV-A (Beweisvorschlag für notwendige Bedingung, Stabilität offen)

Sei C eine beliebige 1-perfekte Menge in [q]^k, also eine Partition des Raumes in Radius-1-Bälle; |C|=b. Ein Ball um z∈P trifft P nur in z; ein Ball um z∉P trifft P höchstens k-mal, da pro Richtung höchstens ein P-Punkt auf derselben Geraden liegen kann. Mit I=|C∩P| gilt deshalb |P|≤I+k(b−I), somit

**|C∩P|≤[kb−|P|]/(k−1)≤[b+(2q+1)d]/q.**

Definiere r_a=|T_a\P|. Weil jede P-Faser genau einen Punkt trägt, Σ_a r_a=|S|−|P|≤(2q+2)d. Es gibt eine gemeinsame Farbe a mit s_a≤3d/q und r_a≤3(2q+2)d/q (Markov, beide schlechten Mengen je < bzw. ≤q/3; d=0 trivial gesondert). Damit bei d≤C₀ b/q:

**s_a≤3C₀ b/q² und sup_{C 1-perfekt}|C∩T_a|=O_{C₀}(b/q).**

Diese obere Schranke gilt gleichzeitig gegen sämtliche 1-perfekten Mengen, nicht nur gegen lineare Codes. Wenn es keine 1-perfekte Menge für q gibt, ist das Vergleichskriterium nicht informativ; KV-H bleibt ohne solche Existenzannahme gültig. Für Primzahlpotenzen ist der Vergleich nicht leer (Hammingcode mit allen q+1 projektiven Richtungen in F_q²).

**Offenes hinreichendes Stabilitätsziel KV-A:** Für jede Folge fast minimaler kurzer Arrays s≤C₀ b/q² existiert ein 1-perfekter Code mit |T∩C|=ω(b/q). Schon diese schwache Übereinstimmung würde den billigen globalen Bau auf den entsprechenden Alphabetgrößen ausschließen. Eine Konstante mal b wäre weit mehr als nötig. Nicht behauptet, dass ein solcher Stabilitätssatz bekannt oder wahr ist.

Eine stärkere, aber einfache hinreichende Variante: Wenn |C\T|=o(b/q), dann h(T)≤q²|C\T|=o(qb), da jeder Lochpunkt von einem fehlenden C-Zentrum überdeckt werden müsste. Eine Edit-Stabilität |C\T|≤o(q)·s genügt also für KV-H bei Primzahlpotenzen. Sie ist nicht als Voraussetzung für KV-A nötig.

## 4. Forschungsaufträge: frühes Gate, keine weitere Konstantenjagd

**Fable (Theorie):** KV1 und KV-A gegenlesen. Danach KV-H oder KV-A für beliebige kurze Arrays mit s≤C₀ b/q² angreifen; zunächst keine Isolation, keine gleiche Flächengröße. Versuchen, die gemeinsame Lochstruktur über viele Farben zu nutzen, wenn KV-H für einzelne T zu stark ist. Als konkretes Gegen-Ziel ein kurzes Array mit s=O(b/q²), h=Ω(qb) suchen. Ein solcher Bau widerlegt KV-H als Hebel, nicht Z. Kein weiterer Beweis von h≤c q³s als Erfolg werten.

**Astra/Codex (Gegenkonstruktion, periodischer Pilot):** Für Primzahlpotenzen und kritische Länge k=q+1 rank-4-Quotienten Λ:F_q^k→F_q⁴ mit paarweise unabhängigen Spalten betrachten. W⊆F_q⁴, |W|=q²+δ, δ≤C₀, muss jede Nebenklasse jedes von zwei Spalten erzeugten 2-Raums treffen. T=Λ⁻¹(W) hat s=δ q^(q−3), genau die geforderte Überschussskala (q≥3, Rang 4 möglich). Die Lochzahl ist q^(q−3)|F_q⁴\(W+∪_j F_q λ_j)|. Ziel ist eine Familie mit Ω(q³) unbedeckten Quotientenpunkten oder ein Beweis, dass dies bei δ=O(1) unmöglich ist. Positive Kontrolle δ=0, wenn realisierbar: dann h=0 (alle 2-Flächen haben genau einen Punkt ⇒ Minimaldistanz 3 ⇒ die q² großen Bälle partitionieren den Raum). Negative Kontrolle: ein beliebiger nicht fast-minimaler Bau muss nicht das Ziel erfüllen. Kleine q nur als Gate, nicht als Asymptotik.

**Claude Code (Messung):** An den beiden vorhandenen globalen Arrays je i,a die Werte s_a, h_a, |P_i|, r_a und Lochschnittmengen für Farbenpaare ermitteln; KV1 und KV-A (letzteres zunächst gegen konkrete Hammingcodes) prüfen. Anschließend separate kurze Arrays aus perfekten Codes und bekannten Switching-/Trade-Bauten mit kleinem Überschuss als unabhängige Kontrollen. Keine neue Konstantensuche in q+2.

**Literatur-Gate:** Der Begriff near-MDS im üblichen Sinn setzt Minimaldistanz voraus und ist hier nicht automatisch passend. Ein erster Web-Scan fand die Arbeiten *Perfect codes as exact minimizers of quadratic discrepancy in q-ary Hamming spaces* (arXiv:2608.01134) und *Quantitative tiling stability from quadratic discrepancy in Hamming spaces* (arXiv:2608.25716). Nur Abstract-/Suchtreffer geprüft. Zu prüfen ist, ob deren Diskrepanz aus dem nichtnegativen 2-Flächenüberschuss kontrollierbar ist; ohne diesen Brückenschritt folgt KV-H nicht. Keine Literaturpriorität behauptet.

## 5. Status

KV1 und die notwendige Bedingung in KV-A: Handbeweise zur Gegenlese. KV-H und die Übereinstimmungsstabilität KV-A: offen. Der periodische Pilot ist ein konkreter falsifizierbarer Modelltest. Kein asymptotischer Beweis, keine durchgeführte Solverrechnung, keine Änderung des Repos. Die frühe Abbruchregel lautet: Wenn ein kurzes Array mit konstantem normiertem Überschuss und Lochzahl Ω(qb) gebaut wird, den Einzelarray-Satz KV-H verwerfen und auf die simultanen Lochschnittmengen zurückgehen. Keine Aussage über die Existenz eines globalen Gegenbeispiels zu Z aus einem kurzen Bau allein.
