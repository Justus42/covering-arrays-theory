# R3/R4 — Mehrwürfelkopplung durch Hüllkurven und exklusive Geradenplätze

**Stand:** 10.12.2026. **Ergebnis:** zwei Mehrwürfel-Ungleichungen (eigene Handherleitung, unabhängige Gegenlese offen). Die erste gilt für sämtliche echten Arrays; die zweite verschärft die bedingten Isolationsschranken. Lemma Z und die Ordnungsfrage bleiben offen. Keine Repoänderung, kein neuer Solverlauf, keine Prioritätsbehauptung.

## 0. Lesestand

Repo `Justus42/covering-arrays-theory`:

- [`main @ 8d9f77a4a691c32737122c92a19f4cc58f522675`](https://github.com/Justus42/covering-arrays-theory/commit/8d9f77a4a691c32737122c92a19f4cc58f522675): STATUS, `R3_TQ_M2_DELSARTE_CHATGPT.md` (Urteil und §§1–3), VIERWUERFEL, GEGENLESE_TEILPERM, J-MESSUNG- und DICHOTOMIE-Abnahme.
- [`claude/moonshots @ 29c3339d6c0af60adce9490761dffd2056a3acf0`](https://github.com/Justus42/covering-arrays-theory/commit/29c3339d6c0af60adce9490761dffd2056a3acf0): `AUFTRAG_CHATGPT_HALL_TEST.md`, `claude/R3_TQ_M1_HALL_FABLE.md` (H0/H1/H2), `R3_TQ_HALL_TRANSPORT_CHATGPT.md` (H0/H1/Lift). H2 macht deutlich: H ist bei wenigen Kirschen nahezu maximal; Hall allein kann den Isolationszweig nicht ausschließen.
- Vorherige Lesebasis: `claude/fable-teilperm-global @ 3ee3fc22c649fe35d2c11772904f723d19276429` (K3′, Lemma R/Z, Satz L/F, Dreibein, robuste Teilpermutationen).

M2 ist negativ: Δ ist bereits der letzte Delsarte-Test, die konditionierte Gram-Bedingung trennt das Dreibein nicht. Die aktuellen Hall-Test-Ergebnisse sind nicht vollständig in den hier gelesenen Repo-Dateien enthalten; die folgenden Beweise verwenden sie nicht. Insbesondere keine Berufung auf einen nicht nachgelesenen Lift-Solverbefund.

## 1. Mehrwürfel-Hüllkurvensatz MK1 (allgemein)

**Status: hergeleitet, Gegenlese offen.** Sei `S ⊆ [q]^n`, `n=q+2`, eine echte lochfreie Menge. Setze für jede r-Fläche `R` mit r≥2 `e_R=|S∩R|−q^(r−2)`. Alle e sind nichtnegativ. In jeder Orientierung der 2-Flächen innerhalb R beträgt ihre Überschusssumme e_R. Das gilt auch für eine Partition eines r-Würfels in parallele s-Würfel, s≥2.

Fixiere eine 2-Fläche F der Richtungen i,j und einen nichtleeren Satz A von äußeren Richtungen c. Schreibe `Q_c=F+L_c` und `R_A=F+Σ_(c∈A)L_c`. Für β∈[q] sei `ℓ_β` die i-Gerade von F bei j=β. Setze

`w_c(β)=e_(ℓ_β+L_c)`.

Dies sind die tatsächlichen Überschüsse der {i,c}-Flächen in Q_c; folglich `Σ_β w_c(β)=e_Qc`. Dann gilt

**(MK1) `e_RA ≥ Σ_β max_(c∈A) w_c(β)`.**

Beweis: Die j=β-Schicht von R_A ist ein (|A|+1)-Würfel. Er enthält für jedes c∈A die betreffende 2-Fläche `ℓ_β+L_c`. Sein Überschuss ist mindestens deren Überschuss (partitioniere ihn in parallele 2-Flächen). Also mindestens das Maximum. Summiere über β. ∎

Auch die Fassung mit i und j vertauscht gilt. Für zwei äußere Richtungen c,d ist dies der konkrete Vierwürfelsatz

**(MK1.2) `e_Rcd ≥ e_Qc+e_Qd−Σ_β min(w_c(β),w_d(β))`.**

Der Abzug ist nicht frei: Er muss auf denselben tatsächlichen Schnittgeraden von F stattfinden. Das ist eine gemeinsame Positionsbedingung, keine getrennte Momentenbedingung in Q_c und Q_d. Bei disjunkten Trägern addieren sich die beiden Überschüsse vollständig. Für beliebige A ist die Hüllkurve die punktweise Vereinigungsmasse; alle Überlappungen können über die Schwellmengen `{c:w_c(β)≥h}` exakt erfasst werden.

**Grenze:** Wenn alle w_c auf denselben Geraden sitzen, kann die Hüllkurve bloß e_F liefern. MK1 allein ist keine Ordnungsverbesserung. Es ist nicht gezeigt, dass dieser Satz gegenüber sämtlichen früheren positionsgetreuen Relaxationen neu oder strikt stärker ist.

### 1.1 Echter Mehrwürfelgewinn in der reinen Teilpermutationsklasse

**Status: hergeleitet, bedingt.** Annahmen: geradeneinfach; alle leeren Punkte haben Typ ≤2; jede Nichtsingleton-Fläche hat dieselbe Größe m≥2. Keine Regelmäßigkeit der Punktgrade, keine Isolation, kein Bereich (R) vorausgesetzt.

Auf jeder Gerade ℓ gilt die bekannte Kapazität `D(ℓ)(m−1)≤q−1`, auch auf leeren Geraden (C1). Setze `Dmax=floor((q−1)/(m−1))`. Für eine schwere F enthält ℓ_β bereits F. Es können also höchstens Dmax−1 der q Zahlen w_c(β) positiv sein. (Wenn Dmax≤1, gibt es wegen e_Qc≥m−1 keine schwere F.)

Für höchstens `q binom(Dmax−1,2)` der `binom(q,2)` äußeren Richtungspaare können die beiden w-Träger überhaupt überlappen: jede der q Geraden erzeugt höchstens so viele Paare. Somit gilt für jede schwere F außerhalb dieser Ausnahmemenge

**`e_Rcd ≥ e_Qc+e_Qd ≥ 2(m−1)`.**

Bei m≥εq (festes ε>0) ist Dmax=O_ε(1). Der Anteil der Ausnahmen ist O_ε(1/q). Dies ist ein gemeinsames Verträglichkeitsgesetz für die q Nachbarwürfel, nicht eine Aussage über einen einzeln realisierten Dreibein-Würfel.

Noch ohne Ausnahmenzählung: `Σ_(c<d) min(w_c(β),w_d(β)) ≤ (Dmax−2)Σ_c w_c(β)/2`, denn bei r positiven Gewichten zählt jedes Gewicht r−1-mal und `min(a,b)≤(a+b)/2`. Daher

`Σ_(c<d) e_Rcd ≥ (q−1−(Dmax−2)/2) Σ_c e_Qc ≥ q(2q−Dmax)(m−1)/2`.

### 1.2 Vierwürfelmoment (eine messbare Konsequenz)

In der einheitlichen Klasse sei `h_R=e_R/(m−1)` für 4-Würfel R. Jede der sechs Orientierungen enthält genau h_R schwere Flächen. Setze H_F für die Gesamtzahl schwerer 2-Flächen und `E=Jd=(m−1)H_F`, `J=binom(n,2)`.

Jede schwere F liegt in `binom(q,2)` Vierwürfeln. Jeder Vierwürfel enthält 6h_R schwere F. Also `6Σ_R h_R=H_F binom(q,2)`. Bei h_R=1 zählt der obige Ausnahmebefund jede Inzidenz (F,R). Mit `A0=q binom(Dmax−1,2)`:

`6Σ_(R:h_R=1) h_R ≤ H_F A0`.

Da h_R ganzzahlig ist und h_R²≥2h_R für h_R≥2, folgt

`M4=Σ_R e_R² ≥ (m−1) E (2 binom(q,2)−A0)/6`.

Bei m≥εq verdoppelt dies asymptotisch die triviale Untergrenze `(m−1)E binom(q,2)/6` aus h_R²≥h_R. Das ist eine Momentenverschärfung, noch keine Untergrenze für d mit wachsendem Vorfaktor. Die Bedingung lässt h_R≥2 zu. Insbesondere behaupten wir nicht, dass die bisherigen Vierwürfelzeugen widerlegt sind.

## 2. Exklusive Schnittgeradenplätze: MK2 (robuste Geradenform)

**Status: hergeleitet, Gegenlese offen.** Zunächst nur geradeneinfach. Somit ist jede Fläche eine Teilpermutation; schreibe m_F=|S∩F|, e_F=m_F−1. Für einen S-Punkt p sei D_p(a) die Zahl schwerer Flächen durch die a-Gerade von p. Für schwere F der Richtungen i,j definiere `r_F^j = #{p∈S∩F : D_p(j)=1}`, `b_F^j=m_F−r_F^j`. Definiere r_F nur für schwere F, sonst 0. Für x∉S sei t(x) die Zahl belegter Richtungen und für leere ℓ `θ(ℓ)=Σ_(x∈ℓ)(t(x)−2)_+`.

Für jede leere i-Gerade ℓ gilt

**(MK2a) `Σ_(G⊃ℓ) e_G + Σ_(G⊃ℓ schwer) r_G^(andere Richtung) ≤ q−1+θ(ℓ)`.**

Beweis: Für jedes schwere G={i,j} durch ℓ und jeden seiner r_G^j Punkte p projiziere p längs j auf ℓ. Das Bild x ist leer und hat belegte j-Gerade. Es kann keine weitere belegte Richtung besitzen: i ist leer; eine andere Richtung k würde mit p eine weitere schwere {j,k}-Fläche erzeugen, gegen D_p(j)=1. Die markierten Stellen sind für verschiedene p innerhalb G wegen Teilpermutationslage verschieden und für verschiedene G wegen Typ 1 ebenfalls verschieden. Die Zahl der markierten Stellen ist also exakt die zweite Summe links. Wegen Geradeneinfachheit und leerer ℓ zählt `Σ_(G⊃ℓ) m_G=Σ_(x∈ℓ)t(x)`. Diese Summe ist höchstens 2q minus die Zahl markierter Stellen plus θ(ℓ). Die q+1 Flächen durch ℓ sind alle nichtleer; Subtraktion von q+1 ergibt MK2a. ∎

### 2.1 Summation über alle q Nachbarwürfel einer Fläche

Fixiere schweres F und die Orientierung i,j, m=m_F. Definiere

`U_F^i = Σ_(ℓ⊂F, ℓ∥i, ℓ belegt) Σ_(G⊃ℓ,G≠F) e_G`.

Die zweite Summe läuft über alle anderen 2-Flächen durch ℓ. Für jede leere i-Gerade von F setze `B_ℓ=Σ_(G⊃ℓ,G≠F schwer) b_G^(andere Richtung)`.

**(MK2b) `q(2m−1) ≤ (q−m)(q−2m) + 3U_F^i + (q−m)b_F^j + Σ_(ℓ⊂F,ℓ∥i,ℓ leer)(θ(ℓ)+B_ℓ)`.**

Beweis: Jede andere Fläche G durch eine i-Gerade von F hat Orientierung {i,c} für genau eine äußere Richtung c. Für jedes c ist die Summe ihrer e_G im Q_c gleich e_Qc≥m−1. Über alle leeren i-Geraden von F ist daher die Partnersumme mindestens `q(m−1)−U_F^i`. Zudem gibt es dort mindestens `q−U_F^i` schwere Partner: jede Richtung c hat mindestens einen schweren Partner; wenn keiner auf einer leeren i-Geraden liegt, zählt ein positiver Überschuss zu U_F^i. Diese Untergrenze bleibt gültig, wenn sie negativ ist.

MK2a auf einer leeren ℓ, nach Abzug von F, ergibt

`Σ_(G≠F schwer)(2e_G+1) ≤ q−2m+b_F^j+θ(ℓ)+B_ℓ`,

weil `e_G+r_G=2e_G+1−b_G`. Summiere über die q−m leeren i-Geraden. Links steht mindestens `2q(m−1)−2U_F^i + q−U_F^i`. Umstellen liefert MK2b. ∎

Diese Fassung benennt die Fehlergrößen explizit: Überschuss an belegten Schnittgeraden, nichtisolierte Punktinzidenzen auf F und ihren Partnern, und Hochtypmasse auf den leeren Schnittgeraden. Sie ist nicht als Mittelwertsatz aus kleinen Kirschensummen bereits bewiesen. Insbesondere ist für K=o(qE) keine Vernachlässigbarkeit dieser Fehler behauptet.

## 3. Konsequenz unter vollständiger Isolation K=0

**Status: hergeleitet, bedingt.** Sei K die Kirschenzahl aus Fables H2. K=0 erzwingt Geradeneinfachheit (eine Doppelgerade läge in mehreren schweren Flächen mit gemeinsamer Richtung) und t(x)≤2 für jeden leeren x (drei belegte Richtungen erzeugen zwei schwere Flächen mit gemeinsamer Richtung an einem ihrer S-Punkte). An jedem S-Punkt sind die schweren Orientierungen paarweise disjunkt.

Damit sind U,b,θ sämtlich null, r_F=m_F. Aus MK2a folgt für jede leere Gerade

`Σ_(G⊃ℓ schwer)(2m_G−1)≤q−1`.

Aus MK2b folgt für **jede** schwere Fläche, auch bei schwankenden m_F:

`q(2m−1) ≤ (q−m)(q−2m)`.

Äquivalent `2m²−5qm+q²+q≥0`. Da m≤q, liegt m unter der kleineren Wurzel:

`m≤(5q−sqrt(17q²−8q))/4 = ((5−sqrt(17))/4)q+O(1)`.

Der Gitterwert jeder schweren F ist `m_F(m_F−1)`, da jede leere Gitterzelle Typ 2 hat. Mit `V≤m_max E` und K3′ in der geradeneinfachen Form `V=(q−1)B+(q²+q−1)d+n0` ergibt sich

**`d ≥ (5+sqrt(17)−o(1))q^(q−2) ≈ (9,1231−o(1))q^(q−2)`**

unter K=0. Dies ist stärker als die bedingte Konstante 8 aus J2, allerdings weiterhin nur eine Konstante und ausschließlich für echte vollständig isolierte Arrays. Kein allgemeiner Satz über CAN behauptet.

### 3.1 Einheitliche Flächengröße (K=0 und m_F∈{1,m})

Jeder der q Nachbarwürfel Q_c von F hat einen schweren Partner der Orientierung {i,c}. Alle diese Partner schneiden F in leeren i-Geraden. Es gibt nur q−m solche Geraden. Also enthält mindestens eine davon F und wenigstens zwei verschiedene Partner, insgesamt mindestens drei schwere Flächen. MK2a liefert `3(2m−1)≤q−1`, also `m≤(q+2)/6`. Über dieselbe Wertbilanz folgt

**`d≥(12−o(1))q^(q−2)`**.

Auch hier weder k-Regelmäßigkeit noch Körperstruktur. Die Schranke benutzt die gleichzeitige Verteilung aller q Nachbarwürfel auf dieselben q−m leeren Geraden; aus einem einzelnen Dreibein folgt sie nicht. Sie schließt nicht den Bereich m≈q/7 oder kleiner aus.

## 4. Zusätzliche Vierwürfelkopplung durch fremde Typ-2-Zellen

**Status: hergeleitet, bedingt durch K=0.** Für eine schwere F, m=m_F, sei Y_F die Zahl der Typ-2-Punkte in F außerhalb ihres eigenen Gitters. Jeder solche Punkt liegt außerhalb beider Projektionsstreifen: wäre eine innere Richtung belegt, würde die andere belegte äußere Richtung eine Kirsche am zugehörigen S-Punkt von F erzeugen. Daher gehören seine beiden belegten Richtungen zu einer anderen schweren Fläche H mit zu F disjunktem Richtungenpaar. Diese H ist eindeutig; x ist ihre leere Gitterzelle. F und H liegen im selben eindeutig bestimmten 4-Würfel und treffen sich in x.

Auf jeder leeren i-Gerade ℓ von F gilt bei K=0 exakt `n2(ℓ)−n0(ℓ)=1+Σ_(G⊃ℓ)e_G` (C1). Die q−m leeren i-Geraden von F tragen zusammen mindestens `(q−m)m+q(m−1)` solche Punkte: Basis 1+e_F=m je Gerade, und alle q Nachbarwürfel verlangen mindestens e_F Partnerüberschuss auf leeren Schnittgeraden. Jeder dieser Punkte liegt außerhalb beider Projektionsstreifen; auf den leeren i-Geraden wird er genau einmal gezählt. Folglich

**(MK3) `Y_F ≥ (q−m)m+q(m−1)`.**

Definiere gerichtete Kante F→H für jeden solchen fremden Typ-2-Punkt. Zwei gegenüberliegende Flächen im selben 4-Würfel können höchstens eine gerichtete Kante (in höchstens einer Richtung) bilden: sie schneiden sich in höchstens einem Punkt, der nicht zugleich innerer Typ-2-Punkt beider disjunkter Orientierungen sein kann.

Bei einheitlichem m und h_R=e_R/(m−1) folgt daher `Σ_F Y_F ≤ 3 Σ_R h_R²`. In Kombination:

`M4 ≥ (m−1)E [(q−m)m+q(m−1)]/3`.

Ein Vierwürfel mit h_R=1 kann sogar keine dieser Kanten tragen: in jeder Koordinatenrichtung besitzt genau eine Symbolschicht positiven Überschuss, da die einmalige schwere Fläche jeder diese Koordinate fixierenden Orientierung denselben Schichtüberschuss marginalisieren muss. Die sechs schweren Flächen gehen damit durch denselben Mittelpunkt z. Ist z eine Gitterzelle einer davon, etwa H={c,d}, so liegt der S-Punkt auf der c-Geraden von z auch in einer anderen schweren Fläche {i,c}, eine Kirsche. Widerspruch. Somit darf in der Kanten-Obergrenze die Summe auf h_R≥2 eingeschränkt werden. Diese Kopplung benutzt gegenüberliegende, nicht nur benachbarte Flächen und tatsächliche 4-Würfel-Belegungen.

## 5. Was fehlt zur Ordnungsfrage?

MK1 liefert ein allgemeines, positionsgetreues Gesetz für beliebig viele Nachbarwürfel. MK2 und MK3 liefern zusätzliche Beziehungen unter (teilweiser bzw. vollständiger) Isolation. Sie lösen aber den entscheidenden Engpass noch nicht:

1. Bei gemischten Größen können viele kleine Partnerüberschüsse auf denselben Schnittgeraden liegen. MK1 zählt dann nur ihr Maximum; ein Verlustabschlag durch Kleinflächen muss global und wertgewichtet kontrolliert werden.
2. In MK2b sind die Fehler nicht allein durch das Hall-Kriterium K=o(qE) beherrscht. Selbst K=0 schließt bisher nur einen festen Bereich großer m/q aus.
3. Die unteren Schranken für M4 sind mit der bisherigen oberen Kontrolle des Überschusses nicht widersprüchlich. Ein 4-Würfel darf zwei oder mehr schwere Flächen je Orientierung haben. Ohne eine unabhängige Schranke für deren globale gemeinsame Verteilung folgt kein wachsender Vorfaktor.

**Konkreter nächste Angriff:** Die von MK3 erzwungenen gerichteten Kanten zwischen orthogonalen schweren Flächen in *allen* 4-Würfeln koppeln. Gesucht wäre eine Schranke `Σ_(F wertvoll) Y_F=o(qE)` oder ein Fehlerausgleich, der bei einer positiven wertvollen Masse einen Widerspruch liefert. Die pure Isolationsrechnung gibt dagegen `Σ Y_F=Ω(qE)` für schwere Flächen linearer Größe. Eine bloße M4-Quadratmomentenschranke reicht nicht; man braucht eine gemeinsame Kanten-/Inzidenzkapazität über mehrere 4-Würfel (etwa gemeinsame 5-Würfel oder eine globale Trägerstruktur). Die Existenz einer solchen Schranke ist hier offen.

**Gegenlese-Vorschlag:** Erst MK1 und die Ausnahmenzählung prüfen, dann MK2a/b und die Konstanten, schließlich MK3 samt h_R=1-Ausschluss. Als günstigen Test die 19er- und weiteren Vierwürfelzeugen (nur für ihre tatsächlich erfüllten Voraussetzungen), das Dreibein (nur 3D) und die beiden echten Tabellenarrays für MK1 messen. Bei den gemischten Arrays die vier Fehlergrößen von MK2b getrennt ausgeben. Kein Solver nötig für die hier behaupteten Handherleitungen; keine endliche Messung als Beweis der Ordnungsfrage verwenden.
