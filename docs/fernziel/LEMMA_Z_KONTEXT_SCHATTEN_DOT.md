# Lemma Z – Methodenpilot: Kontextualität, Schatten und Blockparitätsmodelle

**Urteil zuerst.** Die nächste Ideenrunde liefert einen neuen typfreien Test für die Häufung am Rand 4 und ein neues Gegenmodell gegen mehrere vermeintlich hinreichende Bedingungen. Die Spektralbedingung auf den schweren Zweiflächen, fast überall zwei Nachbartreffer in ihren Projektionen, die richtige Dichte und sogar **exakte gemeinsame Überschussmarginalen aller Achsenpaare** sind zusammen in einer Modellfamilie realisierbar. Der Ausschluss dieser Familie läuft nicht über mehr Spektralmomente, sondern über die injektiven Symbolports aller Dreierschnitte: Die Familie braucht fast q Ports auf nur √q Symbolen. Das lässt sich zu einem allgemeinen Lokalitätsverbot für ihre Kopplung ausbauen. Außerdem ist der beste signierte Geradentest als Gram-Zertifikat formulierbar; ich kann an einem echten projizierten Wortmodell zeigen, dass selbst dieses Optimum gegen null gehen kann.

Kein fester Abstand zu 4 folgt bisher. Das neue Gegenmodell ist **kein blockierendes Array S**, und insbesondere erfüllt es die Konzentrationsabschätzung von Nr. 457 nicht. Die Unterscheidung ist wesentlich.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| SH: Paarweiser Schattensatz, jede positive Teilwahl der regulären Projektionsgeraden erzwingt divergierendes Treffermoment | H/Ü | Rand 4, alle Alphabete |
| GR: optimales signiertes Geradenzertifikat als ganzzahlig bestimmte Gram-Matrix | H, N | beliebige endliche Geradensysteme |
| RC: neue Zeilenladung: Häufung von Doppelprojektionen entweder auf echten Restlücken regulärer Würfel oder gewichtetem Abstand-zwei-Konflikt hochgradiger besetzter Geraden | H/Ü | Rand 4 |
| BP: Blockpermutation × innere Parität, Top-Spektralverlust ≤ 1/s, gewöhnliche Nachbartreffer nahezu immer 2; Normdichte durch Überlagerung | H, N | isolierte Projektionen, q=s², s→∞ |
| KM: positive, exakt kompatible Überschussmarginalen auf allen q+2 Achsen, mit nahezu regulärem Dreiwürfelregister und kleinem Spektralverlust | H, N | gewichtetes Modell, q=s², **kein S**; seltene Überlagerungsduplikate |
| LP: allgemein kurze Wiederherstellung grober Symbole verhindert interne injektive Porttransporte; KM verliert 1−O(1/s) seiner internen Ports | H, N | beliebige Modellfamilien; KM als Gegenprobe |
| CF: nahe maximale Kontextualität echter Rand-4-Überschussmarginalen; Negativitätsuntergrenze für signierte Erweiterungen | H/Ü, N | alle Alphabete; exakte Modellrechnung |
| PK: Permutationskarte hat isoliert Spektralverlust 1/2+o(1); nichtnegative Kreuzkorrelation widerlegt; abgeschwächte konkrete Permanentenschranke als nächster Hebel | H, N/V | beliebig viele Karten bei kleinem Duplikatmoment unter V |

**Stand:** 31.12.2026; [main, cdc3fe9d](https://github.com/Justus42/covering-arrays-theory/commit/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119), THEOREMS bis Nr. 458. Nur lesend, keine Repo-Änderung. H = eigene Herleitung, N = eigene Nachrechnung, Ü = übernommener Eingang, V = Vermutung. Aussage und Programme sind noch nicht fremd gegengelesen. Lean nicht ausgeführt.

## 1. Neue Quellen und übertragbare Methode [Ü/H]

- Krotov–Özbudak–Potapov, [Generalizing the Bierbrauer–Friedman bound](https://arxiv.org/html/2411.16559v3), DCC 93 (2025), 4937–4950, Original Einleitung, Lemma 6, Satz 7 und den Anschluss über vollständig reguläre Codes gelesen. Der Einsatz von Hamming-Eigenräumen und die Charakterisierung exakter Gleichheit durch vollständig reguläre Codes motivieren, nicht nur den ersten Treffermittelwert, sondern die **verschiedenen Nachbartypen** und ihre lokale Spektralwirkung zu kontrollieren. Die allgemeine BF-Schranke ist hier keine neue Schranke für blockierende Arrays. In §4 unten wird die Übertragung gerade durch einen nicht vollständig regulären, aber nahezu regulären Code geprüft.
- Abramsky–Brandenburger, [The Sheaf-Theoretic Structure of Non-Locality and Contextuality](https://arxiv.org/html/1102.0264) (2011, Original Definitionen und §§4.1, 4.3, Sätze 5.4/5.5/5.9), und Abramsky–Barbosa–Mansfield, [The Contextual Fraction as a Measure of Contextuality](https://arxiv.org/html/1705.07918) (2017, Original Definition und Auszüge aus dem LP-Beweis zu Theorem 1). Kompatible Marginalen können ohne positive Gesamterweiterung existieren, während eine signierte Erweiterung möglich ist. Das ist bei Lemma Z nicht nur eine Analogie: die Marginalen des *Überschusses* sind exakt kompatibel, und die signierte Erweiterung ist 1_S−1/q². §7 macht den konkreten Transfer und dessen Grenze explizit. Kein physikalischer Satz über Quanten wird benutzt.
- [mathlib4/InformationTheory/Hamming.lean](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/InformationTheory/Hamming.lean), Quelltext `hammingDist`, Symmetrie, Dreiecksungleichung und Kardinalitätsschranke gelesen; [teorth/pfr/ForMathlib/Entropy/Measure.lean](https://github.com/teorth/pfr/blob/master/PFR/ForMathlib/Entropy/Measure.lean), Quelltext insbesondere `measureEntropy_eq_sum` und `measureEntropy_le_log_card_of_mem` gelesen. Geeignete Infrastruktur für Distanz- bzw. Entropiezählungen. Der vorliegende Pilot braucht jedoch weder Maßtheorie noch eine große neue Bibliothek: endliche Summen, kommutierende Mittelungen, Cauchy–Schwarz und Injektivität genügen. Kein erfolgreicher Lean-Build behauptet.
- Zur letzten Idee PK: Recherche nach gemischten Permanenten und mehrfach stochastischen Matrizen. Child–Wanless, [Multidimensional permanents of polystochastic matrices](https://research.monash.edu/en/publications/multidimensional-permanents-of-polystochastic-matrices/) (Titel/Abstract via Suchergebnis; kein Satz übernommen), zeigt, dass multidimensionale permanente Zählungen auch Nullwerte haben können; klassische van-der-Waerden-Garantien sind nicht ohne Weiteres übertragbar. PK unten ist eine eigene konkrete Vermutung, nicht ein übernommener Permanentsatz. (Die Suchrunde rechtfertigt keine Prioritätsbehauptung.)

## 2. SH und GR: paarweiser Spektralschatten [H/Ü]

Eingang aus Nr. 455/457, insbesondere [RAND4, §3](https://github.com/Justus42/covering-arrays-theory/blob/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119/docs/fernziel/LEMMA_Z_RAND4_ASTRA.md): n=q+2, B=q^q, Q=B/q², V=q²B. S geradeneinfach und blockierend, |S|=B+(4+o(1))Q. Behalte die schweren Flächen (H insgesamt=(4+o(1))B/q) wie dort, mit nur o(B) verlorenen regulären Flächen-Würfel-Inzidenzen. Für ein Achsenpaar ab sei H_ab ihr Punktregister im projizierten Raum X_ab=[q]^q (jedes Wort außerhalb a,b bestimmt eine Fläche), u_ab dessen Indikator. E_k sei die Mittelung in Koordinate k. Setze P=∏_{k∉{a,b}}(1−E_k), die orthogonale Projektion auf die in *jeder* festen Koordinate vollständig zentrierte Komponente.

Die zweite Aussage von (2) in RAND4 lautet Σ_ab ||p_ab−u_ab/2||²=o(qB) auf [q]^n, und p_ab liegt im Bild P nach Löschen von a,b. Aus Division durch q² und dem Bestapproximationsprinzip folgt

    δ = Σ_ab ||(1−P)u_ab||²_X = o(B/q) = o(H).               (S)

Auch nach Weglassen der verworfenen schweren Flächen gilt (S), weil die Quadratsumme der Differenz ihrer Indikatoren lediglich o(H) ist.

Wähle nun beliebig, auch datenabhängig und je Paar verschieden, Projektionsgeraden ℒ_ab. Eine solche Gerade bedeutet: ein dritter freier Index k, ein regulärer abk-Würfel mit genau einer behaltenen ab-Fläche. Im projizierten Raum enthält die Gerade **genau einen Punkt aus H_ab**. Die Gesamtliste hat (1+o(1))qH Geraden (Nr. 455 §2). Sei W_ab(x)=Anzahl gewählter Geraden durch x. Für r_ab=(1−P)u_ab ist auf jeder gewählten Gerade L

    Σ_{x∈L} r_ab(x) = 1,

weil P u_ab auf jeder Koordinatengeraden Summe null hat. Also für jede Auswahl von Ω(qH)=Ω(B) Geraden

    (Σ_ab |ℒ_ab|)² = (Σ_ab ⟨r_ab,W_ab⟩)²
                    ≤ δ Σ_ab ||W_ab||².                    (SH)

Insbesondere Σ_ab ||W_ab||²=ω(q²H)=ω(qB). Auf H_ab selbst besteht die triviale Schranke W≤q; dort kostet die Summe höchstens q²H. Außerhalb H_ab und bei W≤K fest kostet sie höchstens KΣ W≤KqΣ|ℒ_ab|=O_K(qB). Die divergierende Masse muss also auf **projizierten Nichtzentren mit unbeschränkt vielen Richtungen** liegen. Das ist nicht die frühere Aussage über leere Originalgeraden; die Überlagerungen liegen hier im q-dimensionalen Raum je *festem Paar*, und verbinden parallele schwere Flächen.

Die Aussage gilt sogar einzeln für massentypische Paare: Für δ_ab=||(1−P)u_ab||², H_ab>0 und |ℒ_ab|≥c qH_ab folgt ||W_ab||²≥c²q² H_ab²/δ_ab. Bis auf o(H) Zentren insgesamt ist δ_ab/H_ab=o(1), nach Markov mit langsam fallender Toleranz. Genauso sind die verlorenen regulären Erweiterungen je Zentrum o(q) für fast alle Zentren im Massensinn. Keine ungewichtete Uniformität in jedem Paar verlangt.

### GR – signierter, optimaler Zertifikatstest

Für eine beliebige solche Liste sei M die Punkt-Geraden-Inzidenzmatrix. Ihre Gram-Matrix G=MᵗM hat Diagonale q, sonst Eintrag 1 bei Schnitt und 0 bei disjunkten Geraden. Mᵗr=1. Für *beliebige reelle, auch negative* Geradengewichte w gilt

    ||r||² ≥ (1ᵗw)²/(wᵗG w).                               (GR1)

Wenn der Nenner null ist, ist 1ᵗw=0. Das Optimum der rechten Seite ist 1ᵗG⁺1, wobei G⁺ das Pseudoinverse auf dem Bild ist. Denn die orthogonale Projektion von r auf Bild M ist M G⁺1 und besitzt gerade dieses Normquadrat. Für eine Lean-Fassung braucht man kein Pseudoinverses: ein einziges rationales w mit 1ᵗw≠0 und wᵗG w≤c(1ᵗw)²/H_ab reicht als Zertifikat gegen (S), falls das für eine positive Portmasse uniform geschieht. Der Gram-Test ist exakt endlich und lässt sich mit Summen über Schnitte formulieren. Man kann zusätzliche Geraden ohne Zentrum mit rechter Seite 0 hinzunehmen; über *alle* Geraden ergibt sich der volle Spektralrest. Es ist daher wichtig, nicht aus einem schlechten All-Einser-Vektor auf das Scheitern jedes signierten Tests zu schließen. §4 liefert ein Modell, in dem selbst der optimale Test auf allen Zentrumslinien klein bleibt.

## 3. RC – was müsste sich an solchen Projektionspunkten tatsächlich häufen? [H/Ü]

Der folgende Test benutzt jetzt die echte Wortmenge S, nicht bloß ein Flächenregister. Die regulären abk-Würfel haben außer ihrer schweren ab-Fläche zwei weitere schwere Flächen, mit freien Koordinaten ak und bk. Der ab-Würfel enthält in der k-Richtung q zweidimensionale Scheiben. Für jede gewählte Projektionsgerade und jedes x darauf, das nicht ihre schwere Mitte ist, sei der Beitrag **D** (Doppelloch), wenn das k-Symbol von x in *keiner* der k-Projektionen dieser beiden anderen schweren Flächen liegt. Andernfalls liegt in der ab-Scheibe F(x) ein echtes Wort z von S, in mindestens einer der beiden anderen schweren Flächen. Ein solches Wort kann als Ladung für den Richtungsbeitrag k gewählt werden (eindeutig nach beliebiger fester Reihenfolge).

Für alle gewählten Geraden gilt Σ_ab,x D_ab(x)=o(qB): pro regulärem Würfel / Orientierung sind die beiden Projektionen bis auf o(q) Werte komplementär, laut Nr.455 §2. Das ist eine L1-, keine L2-Aussage. D ist eine wesentlich speziellere Ausnahme als ein beliebiger irregulärer Würfel.

Schreibe a_L für die Zahl behaltener schwerer Flächen durch eine **besetzte Originalgerade** L. Setze b_L=(a_L−2)_+, und für F(x) mit den freien Achsen a,b

    E_ab(x) = Σ_{z∈S∩F(x)} (b_{L_a(z)}+b_{L_b(z)}),
    m_ab(x)=|S∩F(x)|.

Jede nicht als D klassifizierte Ladung im vorigen Absatz benutzt eine schwere ak- oder bk-Fläche am betreffenden besetzten Linienport. Für ein festes z, a bzw. b und eine feste solche Fläche gibt es nur eine Richtung k. (Mehrfaches Treffen in beiden Partnerflächen wird durch Auswahl nur einer Ladung entfernt.) Folglich auf Nichtzentren:

    W_ab(x) ≤ D_ab(x) + 4 m_ab(x) + E_ab(x).                (RC1)

Die m²-Summe auf W>0 ist O(qB): Zahl der Punkte dort ≤ΣW=O(qB), und je Fläche m²=1+2e+e², Σe=Jd=O(B), e≤q−1, Σe²≤qΣe=O(qB). Nach SH und Dreiecksungleichung folgt für jede positive Gesamtteilwahl

    Σ_{ab, x∉H_ab} (D_ab(x)+E_ab(x))²=ω(qB).                (RC2)

Auch ΣE=o(qB), weil jede besetzte Gerade durch ihr einziges Wort in q+1 Achsenpaaren erscheint, und Σ b_L≤Σ_{a_L≥3} a_L=o(B) (Nr.457 mit den behaltenen Flächen).

Das E-Moment hat eine noch präzisere Form. Setze für z∈S und Achsenpaar ab das Gewicht b_ab(z)=b_{L_a(z)}+b_{L_b(z)}. Expansion über Paare von Wörtern in derselben ab-Fläche ergibt

    Σ_ab,x E_ab(x)² = Σ_{z∈S} Σ_ab b_ab(z)²
                       + 2 Σ_{{z,z'}⊆S, dist(z,z')=2} b_ab(z)b_ab(z'),       (RC3)

wobei ab im zweiten Term genau das Differenzpaar ist (Geradeneinfachheit). Der Diagonalterm ist ≤2(q+1)Σ_{besetzt L} b_L²=o(qB), nach der Konzentrationsabschätzung in RAND4 §2 für behaltene Flächen. Also entweder divergiert das Doppellochmoment ΣD²/(qB), oder der **gewichtete Abstand-zwei-Preis** im zweiten Term von (RC3) divergiert auf einer Teilfolge; allgemeiner ist die Summe beider Preise ω(qB). Eine Schranke O(qB) für *beide* Preise würde Rand 4 ausschließen. Die Aussage lässt auch ein Wechseln zwischen den Alternativen zu. Die Hürde ist gerade die Korrelation der belasteten Zeilen über eine gemeinsame ab-Fläche, nicht die bereits bekannte Kontrolle einzelner besetzter Geraden. Kein Rundungs- oder Modellargument für diese zwei O(qB)-Schranken behauptet.

## 4. BP – ein exaktes Hindernis für den isolierten Spektral- und Zweiertreffertest [H/N]

Sei s≥2, q=s², m=q. Alphabet A=[s]×Z/s; schreibe Zeichen als (a,b). Teile die m Koordinaten in s Blöcke der Größe s. Definiere C auf [q]^m durch:

1. in jedem Block ist der äußere Buchstabe a eine Permutation der s Symbole;
2. Σ_i b_i=0 mod s.

H₀=|C|=(s!)^s s^{q−1}. C ist geradeneinfach: eine einzelne Koordinate wird durch fehlendes äußeres Symbol und innere Summe bestimmt. Ändert man an einem Zentrum eine Koordinate, gibt es genau zwei Typen:

- äußeres Symbol geändert (q−s Möglichkeiten): ein Symbol fehlt in diesem Block, eines ist doppelt; genau die zwei doppelten Stellen sind korrigierbar, jeweils mit eindeutigem innerem Symbol. Das äußere Wort anderer Blöcke erzwingt, dass keine andere Stelle eine weitere Korrektur erlaubt. Der neue Punkt hat **genau zwei** Nachbarzentren.
- äußeres Symbol unverändert, inneres geändert (s−1 Möglichkeiten): alle äußeren Permutationen bleiben, innere Summe falsch; **alle q** Stellen korrigierbar.

Also sind exakt qH₀(q−s)/2 externe Punkte vom Grad 2 und H₀(s−1) vom Grad q (wenn die Gradwerte zusammenfallen, addiert man). Anteil des zweiten Typs an den gerichteten Zentrum-Nachbar-Inzidenzen (s−1)/(q−1)→0. Seine Quadratsumme ist jedoch q²H₀(s−1), also divergiert sie in der Skalierung von SH. Anders als bei einer bloßen Mischung von Permutationskarten entsteht die Ausnahme **systematisch in jeder Komponente**.

### Volles Spektrum [H]

Schreibe h(a,b)=G(a)·1_{Σb=0}. Zerlege mit den s Charakteren von Z/s:

    h = (1/s) G(a) Σ_{t=0}^{s−1} exp(2π i t Σb/s).

Die s Terme sind orthogonal und haben gleiche Energie. Jeder t≠0 ist vollständig zentriert in *jeder vollen Koordinate*, weil bei Mittelung über ihr inneres Symbol die Summe null ist, unabhängig vom äußeren Buchstaben. Somit δ₀=||(1−P)h||²≤H₀/s. Exakt für einen gewöhnlichen Block von Länge s ist der gehaltene äußere Top-Anteil

    A_s = Σ_{k=0}^s (−1)^k (s)_k/s^k.

Denn nach Löschen von k Symbolpositionen einer Permutation gibt es k! Ergänzungen; Inklusion–Exklusion der Mittelungsoperatoren liefert die Formel. Über die s Blöcke multiplizieren sich die Anteile; folglich δ₀/H₀=(1−A_s^s)/s. Für einen Block, in dem nur t≤s Stellen sichtbar bleiben, ersetzt man A_s durch Σ_k (−1)^k C(t,k)(s−t+k)_k/s^k. Diese Formeln werden durch exakte ganzzahlige Anwendung von ∏(qI−Σ_k)/q^m geprüft.

Der Gram-Test GR auf **allen** Geraden durch C ist ebenfalls exakt entscheidbar: H₀m Geraden, jede enthält genau ein Zentrum. Jede Gram-Zeilensumme ist m+2(q−s)+m(s−1)=ms+2(q−s), weil jeder Punkt auf der Geraden außer dem Zentrum genau die obigen Nachbargrade hat. Damit ist 1 Eigenvektor und das optimale signierte Zertifikat, dividiert durch H₀, ist m/[ms+2(q−s)]. Für m=q geht es wie 1/s gegen null. Das ist nicht nur ein Gegenbeispiel zur Wahl konstanter Gewichte; **jede signierte Kombination dieser ganzen Geraden** hat zu wenig Preis für einen konstanten Ausschluss. Der volle Spektralverlust geht ebenfalls gegen null.

### Die natürliche Dichte [H]

Setze B=q^q und K=⌊8B/(q³H₀)⌋, unabhängig je Koordinate und Kopie gleichverteilt zyklisch verschoben (jede Umbenennung kommutiert mit E_k). Dann KH₀∼8B/q³. Diese Skalierung ist die mittlere Zahl schwerer Flächen pro Paar am Rand 4. Stirling gibt log K=q+o(q). Zunächst rohe Multimenge h*=Σ h_c. Der Erwartungswert von ||(1−P)h*||² ist höchstens KH₀/s+K(K−1)H₀²/B: die Kreuzterme unabhängiger Verschiebungen sind das Produkt ihrer konstanten Mittelwerte. Das ist o(KH₀).

Die erwartete Zahl kopienübergreifender Mittelpunktpaare mit Abstand ≤1 ist ≤C(K,2)H₀²(1+q(q−1))/B=O(KH₀/q). Durch Entfernen der doppelten und kollidierenden Zentren (beide Enden der Paare entfernen) entsteht eine geradeneinfache Menge mit (1−o(1))KH₀ Zentren; der quadratische Unterschied zur rohen Multimenge ist o(KH₀) im Mittel (Mehrfachheit r≥2: r²≤2r(r−1)). Der Top-Verlust bleibt o(KH₀). Die kaputten Grad-2-Inzidenzen durch Fremdkopien kosten ebenfalls nur O(1/q) ihres Erwartungsanteils: für einen gegebenen Nachbarpunkt hat jede fremde Kopie erwartete Kugellast H₀(1+q(q−1))/B. Entfernte Zentren kosten höchstens q(q−1) alte Nachbarinzidenzen je Zentrum und nochmals die gleiche Anzahl am jeweils anderen Ende. Markov mit langsam fallenden Toleranzen sichert alle Aussagen zugleich für eine deterministische Wahl der Kopien. Die hohen inneren Paritätsfehler widersprechen den hohen *ursprünglichen* besetzten Liniengraden nicht, denn hier gibt es gar kein ursprüngliches S. BP ist ein echtes Wortmodell nur im projizierten Raum.

## 5. KM – kompatible Überschussmarginalen über sämtliche Achsen [H/N]

Die vorige Einzelprojektion lässt sich überraschend weit koppeln. Wieder q=s², n=q+2. Teile die ersten q Achsen in s Blöcke à s. Die zwei zusätzlichen Achsen haben äußeres Symbol fest 0. Für jedes fehlende Paar E={i,j} definiere U_E⊆[q]^{[n]\E} durch:

- in jedem gewöhnlichen Block sind die sichtbar gebliebenen äußeren Symbole paarweise verschieden;
- an den sichtbar gebliebenen Zusatzachsen ist das äußere Symbol 0;
- die **Summe aller q sichtbaren inneren Symbole** ist 0 mod s.

Sei w_E=2, wenn E in einem gewöhnlichen Block liegt, sonst 1. Dann |U_E|=H₀/w_E. Die vollständige äußere Verteilung (unabhängige uniforme Blockpermutationen, feste Zusatzsymbole) hat als Projektion genau die uniforme Verteilung auf dem sichtbaren äußeren Träger. Die innere Verteilung je E ist uniform über den Paritätsträger. Löscht man mindestens eine weitere Koordinate, wird sie uniform ohne Bedingung, denn für jede Wahl der anderen Werte gibt es genau eine Ergänzung der letzten fehlenden Stelle. Daher sind die Maße

    μ_E = w_E · 1_{U_E}/H₀                                 (KM1)

**exakt verträglich auf allen gemeinsamen Ausschnitten**, nicht nur auf einem festen T. Insbesondere stimmen für jeden Dreierwürfel ijk die drei Summen der Gewichte der paarweise fehlenden Koordinaten überein. Das ist exakt die Überschussbilanz der Würfelhierarchie (Nr.449 Satz K), hier als positive kompatible Marginalfamilie. Die Zahl q+2 ist wirklich verwendet, nicht durch q ersetzt.

Für einen Block mit mindestens zwei gelöschten Stellen gibt es pro weiterer äußerer Stelle mehr als eine Ergänzung, doch nur O(s) gewöhnliche Richtungen sind von den höchstens zwei unvollständigen Blöcken betroffen. Für eine typische Fläche: i,j gewöhnlich in verschiedenen Blöcken, und für k gewöhnlich außerhalb dieser beiden Blöcke (q−2s Möglichkeiten) gibt es genau einen zulässigen festen Symbolwert in jeder der drei Orientierungen des ijk-Würfels. Das äußere Symbol folgt aus der einen fehlenden Blockmarke, das innere aus Parität. Die drei Gewichte sind je 1. Also gibt es hier **drei eindeutige schwere Flächen**, wie im regulären Würfelregister. Dies definiert Register, nicht tatsächliche S-Zeilen oder besetzte Geraden.

Der volle Paar-Fouriertest aus §4 gilt unverändert mit δ≤H_E/s, auch wenn zwei Stellen fest auf äußeres Symbol 0 gesetzt sind. In der Einzelprojektion U_E haben alle unverletzten Blöcke die gewöhnlichen Grad-2-Nachbartreffer aus BP; die beiden unvollständigen Blöcke und Zusatzachsen betreffen höchstens 2s+2 Richtungen. Die verletzten inneren Symbole haben wieder q korrigierbare **Richtungen** (in unvollständigen Blöcken kann es mehr als einen Korrekturpunkt je Richtung geben). Daher sind (1−O(1/s)) der ursprünglichen Zentrum-Nachbar-Inzidenzen echte Zweiertreffer und die Ausnahmen klein im L1-Sinn. Für diese globale Variante wird nicht behauptet, jede projizierte Linie sei geradeneinfach: unvollständige Blöcke können drei Kandidaten liefern, aber nur O(s) Farben pro Zentrum sind davon betroffen.

### Dichte und gleichzeitige Marginalen durch gemeinsame Umbenennungen [H]

Multipliziere μ_E mit d₀=eH₀, e=⌊q/2⌋−1. Dann sind die Gewichtstabellen ganzzahlig mit Einträgen e oder 2e, beide ≤q−2, Summen alle d₀. Der Name „Kontext“ ist hier nicht nötig: es sind gewöhnliche nichtnegative Tabellen auf den Zweiflächen. Wähle K=⌊4B/(q²d₀)⌋ Kopien wie in §4, **jede Kopie mit derselben Symbolumbenennung je Achse in allen Paaren**. Die Summe der Tabellen bleibt exakt kompatibel und hat jede Paarsumme d=K d₀=(4+o(1))Q. Typische Paare haben zur ersten Ordnung KH₀∼8B/q³ schwere Mittelpunkte. Paare in einem Block sind nur O(1/s) der Paare; ihre Gewichte 2e sind nicht das Randprofil q/2, ihre gesamte Masse ist aber o(B) in der Flächenüberschusssumme. Bei zufälligen Kopien sind Überlagerungsduplikate im gesamten Register o(H), und ihr quadratischer Vielfachheitenpreis ist o(H), anhand desselben Paarkollisionsarguments wie in BP; die Gewichte 2 vergrößern den Preis um höchstens 4. Die rohe Summe behält die Kompatibilität *genau*. Auf seltenen Duplikaten kann die Summe die tatsächliche Flächengrenze q−1 überschreiten; diese werden nicht als gültige echte Flächen ausgegeben. Ein Entfernen solcher Duplikate zum Spektraltest kostet o(H), würde aber die exakte Kompatibilität möglicherweise zerstören; wir unterscheiden bewusst die zwei Fassungen.

Die Summe der Spektralreste ist o(H), wie BP (auch für die ungewichteten Träger, weil w_E=2 nur ein o(1)-Anteil ist). Beim Regulierungsregister gehen durch Fremdkopien nur o(B) der ursprünglichen Flächen-Würfel-Inzidenzen verloren: für einen festen Würfel gibt es je Orientierung q mögliche Ebenen, erwartete fremde Anzahl O(q K H₀/B)=O(1/q²), für alle drei zusammen ebenfalls O(1/q²). Über die ursprünglichen eindeutigen Dreierwürfel mitteln, dann Markov. Ähnlich kostet die Fremdkopie bei Zentrum-Nachbar-Inzidenzen nur O(1/q). Es werden keine echten belegten Halbfelder oder Quellenrichtungen behauptet.

Auch die Wächtertests aus meiner letzten Lieferung U sind für das Projektionsregister keine alleinige Lösung. Für r festgelegte Koordinaten in einem Paarträger, r_g davon in Block g, haben die projizierten Symbolwerte pro Kopie uniforme Dichte auf einem Träger der relativen Größe

    p_R = s^{−a} ∏_g (s)_{r_g}/s^{r_g},

wobei a≤2 die festgelegten Zusatzachsen zählt. Die innere Parität hat auf einem echten Teil der q Koordinaten uniforme Randverteilung. Wegen des Vergleichs der fallenden Logarithmensumme mit ihrem Integral gilt (s)_r/s^r≥e^{−r}, also p_R≥s^{−2}e^{−r}. Für jedes α<1 und r≤αq ist Kp_R≥exp((1−α)q−o(q)). Zufällige Verschiebungen geben für jeden Wächter und jede feste Symbolbelegung eine Binomialzahl mit diesem Erwartungswert. Konzentration und Union über höchstens exp(O(q log q)) Tests geben zugleich relative Abweichung o(1) auf allen solchen Projektionen (für die rohen, gewichteten Kopien). Nach Weglassen von Duplikaten bleibt der Totalvariationsfehler global o(1); keine relative Einzelwertgenauigkeit nach Löschung behauptet.

**KM erfüllt also bei der natürlichen Dichte mehrere starke bisherige Tests gemeinsam:** Spektrum, echte kompatible Marginalen, fast jede Erweiterung mit drei eindeutigen Ebenen und in jeder Paarprojektion fast ausschließlich gewöhnliche Zweiertreffer. Es verletzt dennoch die globale Geometrie, und zwar an einer exakt berechenbaren Stelle.

## 6. LP – Lokalität der Symbolrekonstruktion hat einen echten Portpreis [H/N]

Für eine typische Fläche F_{ij} aus einer einzelnen KM-Karte ist beim Übergang zum Partner F_{ik} durch einen regulären Würfel ijk das j-Symbol festgelegt. Für k in einem dritten gewöhnlichen Block ist sein äußeres Symbol genau das einzige in j's Block fehlende. Sein inneres Symbol ist gleich dem zuvor in F_{ij} bei k festen inneren Symbol, weil die Summe der q festen inneren Buchstaben auf beiden Flächen 0 ist. Somit sind für festes F_{ij} **alle q−2s Anschlüsse auf höchstens s verschiedene j-Symbole angewiesen**, und entsprechend für i. Auch bei mehreren Kopien gilt dies für die innerhalb einer Karte gebliebenen Anschlüsse. Im echten Rand 4 sollten dagegen die q−o(q) Anschlüsse in beiden Richtungen verschiedene Symbole benutzen, auf Geraden vom Grad genau zwei.

Für jede solche typische KM-Fläche muss man daher mindestens q−3s ihrer eigenen Anschlüsse in jeder Richtung entfernen, selbst wenn man die anderen Anschlüsse beliebig umetikettiert. Genauer: Von den q−2s betrachteten Anschlüssen liegen höchstens s auf Geraden, die innerhalb dieser Karte nur ein einziges solches Paar tragen. Wenn die Anschlüsse auf derselben Gerade zu zwei verschiedenen Zusatzachsen gehen, liegen dort mindestens drei Flächen. Also gehen mindestens q−3s reguläre Paarinzidenzen an hochgradige Geraden. Summiert über die (1−o(1)) typischen Flächen und beide Richtungen ergibt sich in der Überlagerung R_*≥(1−o(1))qH, bis auf konstante Zählfaktoren für die beiden Endflächen. Das ist Θ(B), entgegen R_*=o(B) aus Nr.457. Keine Behauptung, dass man lediglich einzelne Symbole korrigieren müsste, denn ein globales Reparaturverfahren könnte die Kartenstruktur ändern.

Das Argument lässt sich unabhängig von KM formulieren.

**Satz LP (Rekonstruktionslokalität).** Eine Modellkarte ν bestehe aus einem Träger C_ν von vollen groben Symbolwörtern. Pro Achse i gibt es eine feste, beliebige grobe Abbildung χ_i:[q]→A_i. Die Karte darf für jede Zweifläche eine beliebige Teilmenge der Wörter benutzen, deren außerhalb der zwei freien Stellen sichtbare χ-Werte zu C_ν ergänzbar sind. Für eine solche Fläche F_{ij} nehme an: Eine Wächtermengenwahl R⊆[n]\{i,j}, |R|=r, dürfe von F abhängen, so dass jedes c∈C_ν mit c_R=χ(F_R) am freien j höchstens grobe Werte aus einer Menge D_j benutzt. Es seien b=|χ_j^{-1}(D_j)| die insgesamt erlaubten feinen Symbole. Dann gibt es **höchstens r+b symbolinjektive, k-markierte reguläre Anschlüsse** von F_{ij} an eine Partnerfläche F_{ik} derselben Karte.

Herleitung: Für k∉R bewahrt der Kontakt die auf R festen Werte. Der Partner F_{ik} legt j fest und besitzt laut Annahme eine Ergänzung in C_ν, also ist sein j-Wert in χ_j^{-1}(D_j). Injektiv sind höchstens b solcher Ports möglich. Für k∈R sind höchstens r weitere möglich, da je Zusatzfarbe höchstens ein Port erlaubt ist. Fertig. Der Beweis setzt kein gemeinsames lineares Modell, keine Primzahl und keine Unabhängigkeit von R voraus.

**Folgen.** Für eine Modellfamilie mit r+b=o(q) kann ein positiver interner Portanteil bei Rand 4 nicht aus solchen Rekonstruktionen stammen. Wenn die schweren Flächen mehreren Karten zugeordnet werden, müssen nahezu sämtliche gültigen Ports zwischen Karten wechseln, *sofern* die jeweilige Karte kurze grobe Rekonstruktion hat. Die Zahl der Karten spielt dabei keine Rolle. Wenn man eine überlagerte Familie benutzen will, in der fast alle Dreierwürfel intern bleiben, ist die ganze Familie ausgeschlossen. Anders als mein voriger Wächtertest U (feste gemeinsame Achsenauswahl) ist LP auch anwendbar, wenn die kleinen Rekonstruktionsmengen von Fläche zu Fläche variieren. Für KM ist R der übrige Teil des j-Blocks mit r=s−1, b=s. Über beliebige Symbolumbenennungen oder weitere Bedingungen auf den feinen Symbolen bleibt LP richtig.

Eine allgemeine Folgerung für *alle* Rand-4-Arrays würde nun eine strukturelle Alternative erfordern: entweder solche Rekonstruktionen und interne Ports, oder einen anderen Preis. Dieser noch fehlende Strukturzwang wird nicht aus der hohen Portdichte allein behauptet (siehe schon TW/R im vorigen Agreement-Pilot).

## 7. CF – Kontextualität des Überschusses [H/Ü/N]

Hier ist der eigentliche Transfer aus der quantenmathematischen Marginalmethode. Für ein echtes blockierendes S mit d>0 setze für E={i,j}

    μ_E(x)=(m_E(x)−1)/d.

Es sind Wahrscheinlichkeitsmaße, deren gemeinsame Randverteilungen exakt stimmen: auf einem Dreierwürfel hat jede Orientierung Summe |S∩U|−q, und entsprechend für größere Würfel. Eine gemeinsame **signierte** Verteilung ist

    λ(x)=(1_S(x)−1/q²)/d.

Ihre Masse ist 1, und ihre Zweiflächenprojektionen sind μ_E. Der Ansatz, statt λ eine positive Wahrscheinlichkeitsverteilung oder einen großen positiven gemeinsamen Teil zu konstruieren, hat eine strenge Grenze.

Sei G_E das Register der behaltenen schweren Flächen, die wenigstens (1−η)q reguläre Erweiterungen mit getrennten Symbolports und Grad-zwei-Schnittgeraden in beiden Richtungen besitzen. Nach Nr.455/457 und Markov kann η→0 so langsam gewählt werden, dass

    ε = (1/J)Σ_E μ_E(G_E^c) = o(1), J=C(n,2).

Denn e_F≈q/2 auf schweren Flächen, die verworfenen Flächen und die fehlenden Paarinzidenzen haben o(B/q) bzw. o(B) Umfang. Für ein beliebiges volles Wort x sei J_x die Menge der Paare E, unter denen x eine Fläche aus G_E projiziert. Fixiere i. Wenn ein Paar ij in J_x liegt, dann existieren bei mindestens (1−η)q Zusatzachsen k eindeutige reguläre Partnerschaften. Unter diesen k kann **höchstens eines** auch das Paar ik in J_x haben: die in den eindeutigen schweren ik-Flächen festen j-Symbole sind alle verschieden, während x_j fest ist. Für die anderen k gibt es nur ηq Möglichkeiten. Also besitzt jeder Stern im Graphen J_x höchstens 2+ηq Kanten. Über i summiert:

    |J_x|/J ≤ γ=(2+ηq)/(q+1) = o(1).                       (CF1)

**Positive gemeinsame Teilmasse.** Sei ν≥0 ein beliebiges Submaß auf vollen Wörtern, dessen Projektionen in *jeder* Koordinatentabelle ≤μ_E sind. Für seine Masse t gilt

    (1−γ)t ≤ (1/J)Σ_E ν_E(G_E^c) ≤ ε.

Damit ist t=o(1). In der Terminologie der Kontextualitätsarbeit geht der Kontextualitätsanteil gegen 1. Das ist eine typfreie notwendige Eigenschaft des echten Rand-4-Überschusses. Es wird hier keine Unverträglichkeit der Marginalen behauptet: sie sind exakt verträglich, aber nur eine sehr kleine gemeinsame Masse lässt sich positiv einpassen. Auch bei approximativer positiver, normierter Erweiterung folgt eine mittlere TV-Abweichung ≥1−ε−γ: die legitimen G_E können gleichzeitig nur mit sehr kleiner Wahrscheinlichkeit getroffen werden.

**Signierte gemeinsame Masse.** Für eine beliebige signierte Erweiterung λ mit Masse 1 seien λ⁺, λ⁻ ihre Jordan-Teile, t=λ⁻(X). Dann

    1−ε = (1/J)Σ_E μ_E(G_E) ≤ (1/J)Σ_E λ⁺_E(G_E) ≤ γ(1+t),

also t≥(1−ε)/γ−1. Bei exakten vollständigen Ports und ganz schweren Marginalen ist γ=2/(q+1), also t≥(q−1)/2. Für die echten λ aus S und d~4Q ist die verfügbare negative Masse (V−|S|)/(q²d)~q²/4, also deutlich größer. CF allein schließt Rand 4 gerade nicht aus. Man müsste die **spezielle gleichmäßige negative Baseline und ganzzahlige Linienbelegung** ausnutzen und nicht nur beliebige signierte Maße. Es gibt zudem eine Grenze selbst für die schärfste punktweise Version dieses gleichgewichteten CF-Tests: Ein regulärer Würfel mit drei guten Flächen (solche gibt es, die verworfenen Inzidenzen sind o(B)) hat deren gemeinsamen Mittelpunkt. Dort ist |J_x|≥3. Die bestmögliche universelle Konstante γ in (CF1) ist daher mindestens 3/J, und der reine Test (1−ε)/γ−1 kann höchstens J/3∼q²/6 liefern, immer noch weniger als die tatsächlich zur Verfügung stehende negative Masse q²/4. Man müsste also andere Gewichte oder die gleichmäßige negative Baseline und echte Zeilenbedingungen einbauen. Das ist eine konkrete Hürde, keine Behauptung einer prinzipiellen Unmöglichkeit der Methode.

**Exakter Modellvergleich.** Für eine einzelne KM-Karte aus §5 beträgt die größte positive gemeinsame Teilmasse genau s^{2−q}. Eine volle Belegung, die auf allen Paaren im Träger liegt, hat gleiche innere Symbole: vergleicht man die Summe nach Löschen von {i,j} und {i,k}, folgt b_j=b_k, für alle j,k. Umgekehrt erfüllen konstante innere Wörter alle Paritätsbedingungen (q=s² ist durch s teilbar), zu jedem vollen äußeren Blockpermutationswort. In jedem Kontext enthält der erlaubte konstante Träger s statt s^{q−1} innerer Wörter, also ist jede gemeinsame positive Teilmasse ≤s^{2−q}. Die gleichverteilte äußere Vollverteilung, gekoppelt mit uniformem konstantem innerem Symbol und skaliert auf diese Masse, erreicht den Wert: ihre Projektionen werden exakt von μ_E dominiert. Für s=2 ergibt sich 1/4; alle 4^6 vollen Wörter und alle Kontextprojektionen sind im Prüfer exakt überprüft. Die hohe Kontextualität ist also auch in einem Modell ohne gültigen injektiven Porttransport erreichbar. Mehr von dieser einen Zahl allein reicht nicht.

## 8. PK – ein neuer, fokussierter Angriff auf die vollständigen Permutationskarten [H/N/V]

Die Blöcke in KM haben kurze äußere Rekonstruktion, weshalb sie fallen. Ein wesentlich schwierigeres Modell der letzten Runde sind vollständige **relablete Permutationskarten** in [q]^q, mit q verschiedenen Symbolen auf den q festen Achsen. Sei C eine Karte, c=1_C, H_P=q!, P wieder die volle zentrierte Projektion.

Der oben hergeleitete Wert A_q ist genau ||Pc||²/H_P. Er besitzt die Integralformel

    A_q = ∫_0^∞ e^(−t) (1−t/q)^q dt,

per Ausmultiplizieren und ∫ e^(−t)t^r dt=r!. Auf 0≤t≤q ist der Integrand ≤e^(−2t), und konvergiert gegen e^(−2t). Der absolute Schwanz ab q ist e^(−q)q!/q^q→0. Damit A_q→1/2. Eine einzelne Karte verliert tatsächlich (1/2+o(1))H_P im Spektrum, anders als BP. Ein zufälliger Zusammenschluss verliert im Mittel mindestens diesen Betrag pro Karte, aber für einen *gezielten* Zusammenschluss könnten Kreuzterme negativ sein.

### Die Kreuzterme exakt rechnen

Schreibe eine zweite Karte D nach normierter erster Karte als die Menge der Wörter (π_i(σ(i))) mit σ∈S_q. Für ein Wort y seien m_a seine Symbolhäufigkeiten. Mit e_k(m) den elementarsymmetrischen Summen der q Häufigkeiten ergibt Inklusion–Exklusion der Mittelungen

    (Pc)(y)=Σ_{k=0}^q (−1)^(q−k) e_k(m)(q−k)!/q^(q−k).   (PK1)

Begründung: Für eine Teilmenge von k festgehaltenen Koordinaten gibt es (q−k)! Ergänzungen, wenn die k festgehaltenen Symbole verschieden sind, sonst 0. Die Zahl solcher Teilmengen ist e_k(m). Daraus folgt für das Kreuzglied

    K(C,D)=⟨c,(1−P)1_D⟩=Σ_{y∈D}(1_C(y)−(Pc)(y)).        (PK2)

Äquivalent ist der Projektionskern zwischen zwei Wörtern x,y im Abstand d_H(x,y) gleich (−1)^d (q−1)^(q−d)/q^q. Das liefert eine unabhängige Kontrollrechnung. Wenn nur r Achsen umbenannt sind, hängt die Symbolhäufigkeit nur von den r verschiedenen ursprünglichen Werten dort ab; jeder Auswahl entsprechen (q−r)! Permutationen. So kann man PK2 auch für größere q bei kleinen r genau berechnen, ohne q!-Liste.

**Die naheliegende Vermutung K≥0 ist widerlegt.** Vollständige Normalisierung für q=2,3,4 (erste Umbenennung durch gemeinsame Symbolpermutation auf Identität gesetzt) ergibt Minima 1, 1/3, 3/4. Die erste Stichprobe mit zyklischer Umbenennung π_i(x)=x+i mod q liefert aber q=5: K=−29/125; q=7: −111845/16807. q=9 dieselbe Probe positiv. Die q=5-Rechnung ist zusätzlich über alle 120² Wortpaare mit dem Abstandskern kontrolliert. Stichproben mit 1–4 veränderten Achsen bei q=6,8,10,12,16 ergaben in den angegebenen Tests keine negative Zahl. Keine vollständige Prüfung dort. Das ist ein wichtiger Unterschied zu einer voreiligen Behauptung von Positivität aus kleinen q.

### Die schwächere, wirklich benötigte Zielschranke [V]

Für eine Union von K≈8B/(q³H_P) vollständigen Permutationskarten, deren Mehrfachheitsquadratsumme ∑_x c_mult(x)(c_mult(x)−1)=o(KH_P) ist, genügte bereits **uniform** für jedes Kartenpaar C,D

    K(C,D) ≥ − C₀ q² (q!)²/q^q                               (PK-V)

mit absolutem C₀. Denn die Summe aller negativen Kreuzbeiträge wäre dann O(K² q² H_P²/B)=O(KH_P/q), während die Diagonalterme (1/2+o(1))KH_P betragen. Der Wechsel vom Multiplizitätsindikator zur Vereinigung kostet im L2-Normquadrat o(KH_P), sodass auch die echte Vereinigung einen konstanten Spektralrestanteil hätte. Eine solche Modellfamilie wäre gegen (S) unabhängig von der Anzahl ihrer Karten ausgeschlossen. Der gleiche Schluss gilt mit einem beliebigen Faktor o(q³) statt C₀q². Die Normierung (q!)²/q^q ist die mittlere Schnittzahl zweier unabhängiger Karten. Die beiden zyklischen negativen Beispiele liegen in dieser Normierung bei −29/576 und −22369/103680; **sie widerlegen PK-V nicht**.

Das ist ein wesentlich konkreterer Permanent-/Kreuzkorrelationshebel als „Packungsstarrheit“ im Allgemeinen: die Eingänge sind nur q Permutationen, der Zielausdruck (PK1)/(PK2) ist explizit und das nötige Fehlerfenster polynomial. Ob die Schranke trägt, habe ich nicht gezeigt; es kann große negative Kreuzterme in gezielt gewählten Systemen geben. Selbst ein Erfolg würde nur vollständige Permutationskarten mit kleinem Duplikatmoment erfassen, nicht alle typfreien Portsysteme. Ein zweiter denkbarer Hebel wäre, PK-V mit einer Kontrolle der durch überlappende Karten nicht doppelt zählbaren Portinjektivität zu verbinden.

## 9. Prüfer und Status [N]

`check.py`: vollständige Wort- und Nachbarenumeration s=2, zwei Blöcke; s=3, zwei Blöcke (verkürzt auf sechs gewöhnliche Achsen), s=4, ein Block. Exakte Spektralprojektion durch ganzzahlige Tensor-Mittelung, Gegenrechnung mittels Blockformel. Exakte Gram-Zeilensumme an jeder Zentrumslinie. Für die globale Variante vollständige Marginal- und Würfelkontrollen s=2 mit zwei und drei Blöcken (n=6,8), s=3 mit zwei Blöcken (n=8). s=2, n=6: 512 gemeinsame Marginalschlüssel, 384 eindeutige und 128 nicht eindeutige Würfel, 1392 verschiedene Symbolports unter 2304 Anschlussinzidenzen. n=8: 12032 Schlüssel, 9728 eindeutige Würfel, 6144 typische intakte Drittblock-Orientierungen vollständig nachgerechnet. s=3 verkürzt: 344088 Schlüssel, 209952 eindeutige Würfel. Alle drei Gewichtsprojektionen jedes Dreierschnitts exakt gleich. Zusätzlich exakte kontextuelle Teilmasse 1/4 und eine Mutation, die die Gesamtmasse bewahrt, aber die Marginalkompatibilität verletzt und zuverlässig erkannt wird.

`ports.py`: zweiter, direkter Vollwort-Mitgliedschaftstest mit s=3,4,5,8,12 bei der tatsächlichen Länge q+2. Für fünf feste deterministische Stichproben je s werden alle möglichen feineren Füllsymbole in den betroffenen Portorientierungen durchprobiert. Für s=12: 172800 Fülltests, 120 verschiedene Ports bei 1200 Anschlussinzidenzen (1080 Wiederholungen). Vollständige echte Permutationskarten q=4,5 haben dagegen alle q verschiedenen Portsymbole, Gegenprobe bestanden. Das sind Stichproben im vollen Parameter, keine vollständige Aufzählung aller KM-Flächen für q=9 und größer.

`rowcharge.py`: unabhängiger direkter Test von RC1 und der exakten Expansion RC3 an drei echten geradeneinfachen Wortmengen (q=3,4,5, n=5), durch vollständige Zählung der Flächen, Geraden, eindeutigen Dreierwürfel, Doppellöcher und Ladungen. Diese Mengen sind Stichproben ohne Blockierungsanspruch.

`perm.py`: vollständige kleine Kreuzkorrelationen q≤4, zyklische Gegenzeugen q=5/7, unabhängiger Distanztest q=5, q=9 Kontrollfall, Stichproben mit wenigen veränderten Achsen. Die Zufallsüberlagerungs- und asymptotischen Aussagen in §§4–6 beruhen auf den angegebenen analytischen Erwartungs- und Konzentrationsrechnungen, **nicht** auf simulierten exponentiell großen Wortregistern.

Alle Programme nutzen nur Python-Standardbibliothek, feste Saaten, keine laufzeitabhängigen Ausgaben. `run.sh`: POSIX-sh, SHA256SUMS, Vergleich aller drei Referenzdateien. In einer gesonderten Extraktion bei gesetztem PYTHONSAFEPATH=1 ausgeführt (Lieferprüfung).

**Was sich ergibt:**

1. [H/Ü] Ich würde die isolierte spektrale Zweiertrefferroute nicht weiter verfolgen, ohne die paarübergreifende Symbolinjektivität einzubauen. KM hat gerade diese isolierten und gemeinsamen linearen Eigenschaften in richtiger Skala. Die tatsächliche neue typfreie Herleitung ist SH/RC; das sinnvolle globale Ziel ist jetzt die Doppellochkonzentration bzw. der gewichtete Konfliktpreis aus RC3.
2. [H/V] Kurze grobe Rekonstruktion und interne Ports sind unvereinbar (LP). Ein guter typfreier nächster Hebel wäre eine Strukturzerlegung, die erzwingt, dass entweder solche kurzen Rekonstruktionen vorliegen oder eine ausreichend große Permutationskomponente entsteht. Ohne eine Kontrolle, wie die Karten wechseln, genügt LP nicht.
3. [V] Für die zweite Alternative kann man PK-V direkt angreifen: quantitative untere Schranke für die Kreuzkorrelation zweier relableter Permutationskarten, nicht die schon widerlegte Nichtnegativität. Ein Erfolg wäre ein echter, wenn auch modellbedingter Packungsstarrheitssatz. CF macht klar, warum bloße positive Überschusserweiterung nicht das gewünschte Zwischenziel sein sollte.
