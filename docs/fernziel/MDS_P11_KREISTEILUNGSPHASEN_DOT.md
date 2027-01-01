# Nichtlineare MDS, obere Kante p=11 – ramifizierte Phasen und minimaler Bewertungsrang

**Ergebnis zuerst.** Ein neuer arithmetischer Phasenfilter trifft dort, wo die bisherigen Einzeltests und linearen Fourierprodukt-Matrizen nicht ausreichen. Für echte Fourierkoeffizienten im Kreisteilungskörper kann man gleichzeitig die Bewertung und das quadratische Restvorzeichen am Primideal über p verfolgen. Damit werden aus mehreren Transpositionsgleichungen kurze XOR-Widersprüche. Unter den 297 von Astra als Kanten verbotener Dreiecke verwendeten Paaren der 99 Rang-8-Stichproben lassen sich jetzt 225 einzeln streichen, davon 34 mit dem arithmetischen Vorzeichenfilter (bei 191 schon direkte Transpositionsfortsetzung). Zwei besonders aussagekräftige Beispiele überstehen nachweislich **alle zehn einzelnen** Fourierprodukt-Matrizen und sogar die reine Transpositionsabschluss-Prozedur; der gekoppelte Vorzeichenfilter streicht sie.

Außerdem zwingt ein nichtaffines Komplement zu einer nichtleeren Schicht minimaler p-adischer Bewertung, auf der die Fourierproduktgleichungen auch an aktiven Zielfrequenzen **homogen** werden. Das liefert einen neuen Einzelrichtungsfilter über F_p, ohne Annahme eines aktiven Ankerpaars. Damit fallen 13 ganze Siebenerräume (zwei bereits betrachtete deckende Räume und eine vollständige 12er-Geradenfamilie, eine Überlappung). **Der allgemeine Rang 7, Rang 8 und Rang 9 bleiben offen**. Die Gruppensymmetrie bei Rang8 ist insbesondere für sechs alte schwierige Typen nicht hinreichend. Keine Verwechslung des Halbkreuzausschlusses mit einem vollständigen MDS-Ausschluss.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz PH: Galois-gekoppletes Bewertungs-/Restzeichensystem; homogene Produktzeichenrelationen liefern bei p≡3 mod4 einen XOR-Test auf projektiven Strahlen. | H/N, §2 | beliebiger ungerader Primkörper (zyklische Restlogarithmen mod p−1 allgemein); binärer Test p≡3 mod4 |
| Satz FT: Transpositions-/Zweierzeilen-Abschluss erzwingt echte Aktivität weiterer Strahlen; mehrere Transpositionen dürfen gekoppelt werden. | H/N, §3 | typfrei, kein Komplementsymmetrie-Eingang |
| Satz NC3: eine dreigliedrige Kanten-Orbit-Beziehung mit quadratischen Skalaren ist unter p≡3 mod4 unmöglich, unabhängig von Einzelprodukt-Rängen. | H/N, §4 | beliebige solche Kongruenz- oder Normrelation im Kreisteilungskörper |
| Rang8: 225/297 einzelne Kanten ausgeschlossen (191 direkt, 34 PH); 50 der 99 Dreiecke verlieren alle drei Kanten. | N, §5 | exakt die publizierte Astra-Stichprobe, keine Vollklassifikation |
| 14 erste Paar-Phasenzertifikate, deren monomiale komplexe Gleichungen für sich sogar reelle ±1-Phasen zulassen; zwei mit sämtlichen 10 isolierten Produkt-Matrizen verträglich und reinem Abschluss ohne PH stabil. | H/N, §§4–5 | 20 exakte ganzzahlige Kernelzeugen, nicht numerischer Rang |
| Satz MIN: Bei nichtaffinem F ist die minimale Bewertung kleiner als (r−1)(p−1). Auf ihrer nichtleeren Schicht sind alle scheibengeschnittenen Faltungen Null in F_p, auch für aktive w. Einzelrichtungs-Diagonaltest. | H/N, §6 | beliebige ungerade Primzahl p, beliebiger Fourier-Spannrang |
| 13 vollständige Rang-7-Räume ausgeschlossen: 39076 Strahl-Inzidenzen, alle vom Diagonaltest gestrichen (12er-Geradenfamilie + ein zweiter Raum). | N, §7 | genau die angegebenen Räume, keine Behauptung über alle Rang-7-Räume |
| Sechs schwierige Rang8-Typen: weder PH an den geprüften Paaren noch MIN an den geprüften Strahlen erfolgreich. | N, §8 | Stichprobe, klare negative Kontrolle |
| Rang7/8/9 allgemein, V1, nichtlineare MDS-Gesamtvermutung | V, offen | genaue Resthürde §9 |

Stand: Repo Justus42/covering-arrays-theory, main nach #958, fcf00daa5041d6dce5e2950706c0928484514a7f. Nur gelesen. H=hergeleitet, N=nachgerechnet, Ü=übernommen, V=vermutet/offen. Keine Neuheitsbehauptung, keine Lean-Ausführung, keine Fremdgegenlese. 

## 1. Eingang

[Ü] THEOREMS Nr. 405, 408, 415, 420, 424, 429, 430, 438; MDS_V1_HALBKREUZ_P11_DOT.md, MDS_V1_PHASENKOPPLUNG_P11_DOT.md, MDS_OBERE_KANTE_P11_MOONSHOT_ASTRA.md §§1–5, MDS_OBERE_KANTE_P11_RANG7_ASTRA.md und MDS_OBERE_KANTE_P11_RANG7_OPUS.md. Rang ≤6 ausgeschlossen; Rang7 über ungeraden Räumen sind die dortigen nichtorthogonalen Anker ausgeschieden, aber der gesamte Rang7 ist nicht ausgeschlossen. Rang8: 319 Hyperflächentypen, Astra hatte Paarverbote in 312 und verbotene Dreiecke in 99 Stichproben. Rang9 ebenfalls offen. Keine Rang-Register-Aufzählung in dieser Runde.

[Ü] In der gruppenaffinen Hülle liegt ein Halbkreuzkomplement F in H={x∈F_p^p:Σx_i=0}, Dichte 1/p, F+1=F. Jede Parallelgerade zu D=e_i−e_j trifft F genau einmal. Aktive Nichtnullfrequenzen sind Permutationsvektoren modulo Konstanten, mit sämtlichen Nichtnullskalierungen aktiv. Für p≥5 sind sie in W={Σx_i=0}/⟨1⟩ isotrop, W hat Dimension p−2. Sei U ihr tatsächlicher Spann (r=dim U), V=U^⊥ in H, also volle Periodengruppe. Quotient H/V hat Dimension r, F/V hat p^(r−1) Punkte. Jede D-Linie im Quotienten trifft das Zentrumssystem genau einmal (D ist nicht in V). Wir verwenden unnormierte Koeffizienten

    C_x=Σ_{u∈F/V} ζ^(−x·u), ζ=e^(2πi/p), x∈U.

[H] Die folgenden Arithmetik-Aussagen sind unabhängig von der Annahme, dass a,b (die beiden Erweiterungsfarben) existieren. Wir versuchen zunächst den ganzen Halbkreuztyp zu eliminieren. Dessen Ausschluss würde V1 in der oberen Kante liefern; der weitere Ausschluss aller Codes ohne gruppenaffine Hülle wäre damit nicht automatisch erreicht.

## 2. PH – Kreisteilung und ein binärer Phasentest

[H] In K=Q(ζ) ist π=1−ζ am Primideal über p ein Uniformisierer, Restkörper F_p. Die elementare Begründung: Φ_p(1−π) ist Eisenstein, p ist ein Einheitsvielfaches von π^(p−1); p/π^(p−1) reduziert zu −1. Die Galoisabbildung σ_t(ζ)=ζ^t erfüllt σ_t(π)≡tπ mod π² und induziert die Identität auf dem Restkörper. Für nichtnulliges C definiere v(C)=ν_π(C) und u(C)=C/π^v(C) mod π in F_p*. Damit

    v(C C')=v(C)+v(C'), u(C C')=u(C)u(C'),
    v(σ_t C)=v(C), u(σ_t C)=t^v(C) u(C).               (1)

Für die Fourierkoeffizienten gilt σ_t(C_x)=C_tx. Anders als bei frei gewählten komplexen Phasen müssen also alle Strahlskalierungen arithmetisch gemeinsam behandelt werden. Für p≡3 mod4, insbesondere11, sei ε(C)=0/1 das Legendre-Bit von u(C), so dass ε(−1)=1. Normalisiere jede Permutationsrichtung x_r an Stelle0,1 auf 0,1. Für einen konkreten Vertreter x=t x_r gilt

    v_x mod2 = v_r mod2,
    ε_x = ε_r + χ(t) ν_r   mod2,                     (2)

wobei ν_r=v(C_r) mod2 und χ(t) das Legendre-Bit von t ist. Pro aktivem Strahl also zwei unbekannte Bits (ν_r,ε_r).

Wann immer eine exakt hergeleitete Relation C_x C_y=−C_z C_t zwischen aktiven Produkten vorliegt, gelten

    ν_x+ν_y+ν_z+ν_t=0,
    ε_x+ε_y+ε_z+ε_t=1                            in F₂. (PH)

Alle Skalierungsfaktoren werden mit (2) eingesetzt. In einem System solcher Beziehungen dürfen die Gleichungen XOR-addiert werden. Ergibt sich 0=1, können die vorausgesetzten Strahlen nicht gemeinsam aktiv sein. Die Gleichungen der ν-Bits sind wesentlich (und kosten nur eine zweite Spalte je Strahl). Für beliebiges ungerades p dieselbe Methode mit der diskreten Restlogarithmusklasse in Z/(p−1) und der Bewertung modulo p−1; dann hat −1 Logarithmus (p−1)/2. Kein Anspruch, dass der reine F₂-Test für p≡1 mod4 gleich stark wäre.

Zusatz: Für p≡3 mod4 ist auch der **Normtest** zur quadratischen Teilkörper-Erweiterung L⊂K nützlich. Der quadratische Rest-Galoisuntergruppe hat ungerade Ordnung (p−1)/2. N_{K/L}(C_tx)=N(C_x) für quadratisches t, und N(−1)=−1. Hier reicht eine reine Produktgleichung, wie §4 zeigt. Kein p-adischer Grenzwert wird numerisch ausgewertet.

[N] Unabhängige exakte Ringkontrolle in certcheck.py: Expandieren der ganzzahligen Koeffizienten von Σ n_j(1−π)^j, Reduktion mit Φ_p(1−π) (Grad p−1), Bewertung eines reduzierten Summanden a_kπ^k ist (p−1)v_p(a_k)+k; diese Werte können für verschiedene k nicht gleich sein. Der Rest des minimalen Terms ist a_k/p^v_p(a_k) mal (−1)^v_p(a_k) modulo p. Die Tests verifizieren (1) für p=3,5,7,11 bei Multiplikation, Galoisskalierung und Koeffizienten mit höherer Teilbarkeit. Dies bezieht keine Annahme über reale Phasen ein.

## 3. FT – exakter Paarabschluss (Vorzeichen vs. bloße Existenz)

[Ü/H] Für w∈U mit w²≠0 seien die Spalten P={x,y} der 330-Zeilen-Matrix aus Nr.429 alle ungeordneten Zerlegungen w=x+y durch Permutationen in U. Die Matrixspalte hat genau eine Eins je Wurzel D, und zwar bei d=|x(D)−y(D)|_p. Es gilt Mz=0 mit z_P=C_x C_y. Begründung schon in Astra; auch direkte Ableitung in §6 unten. Keine Null- oder Diagonalprodukte bei w²≠0.

**FT1, Zweierzeile.** Hat eine Zeile genau zwei Produkte P,Q (nach sicheren vorherigen Streichungen), so gilt z_P=−z_Q. Ist P aktiv, müssen beide Strahlen von Q aktiv sein; PH liefert zwei lineare Gleichungen. Eine Einserzeile verbietet das vorausgesetzte Produkt. Keine Wahl eines von mehreren gleichwertigen Zeugen: nur eindeutige Zweierzeilen werden verwendet.

**FT2, Transposition.** Erhalte s sowohl U als auch w. Z_s permutiert die Spalten und Zeilen. Hat die Matrix der Spalten-Orbitsummen M_P+M_{sP} vollen Spaltenrang (bei Fixspalten 2M_P), dann z_{sP}=−z_P für **alle** P. Dies ist genau Astra Nr.429 §2, aber seine weitere Nutzung als Aktivitätsabschluss ist hier entscheidend. Für ein nichtorthogonales Paar normiere x,y; bei s=(i,j) wähle t=−x(D)/y(D) mit D=e_i−e_j; dann w=x+t y invariant und nichtisotrop. Erfolgreicher Orbittest **erzwingt** die Aktivität von sx und sy. Wenn P=sP, ist das Paar direkt unmöglich. Falls eine erzwungene Richtung z zusammen mit sz unmittelbar verboten ist, stirbt das ursprüngliche Paar (FT3, transitive Aktivitätsfortsetzung).

Die wesentliche neue Information entsteht nun aus *mehreren* so erzwungenen Paaren, gegebenenfalls für verschiedene s. Jeder Schritt erhält die Aktivitätsannahme des ursprünglichen Paars. Sobald das PH-System 0=1 enthält, stirbt sie. Die Fortsetzung kann nicht mit "alle Ecken des Raums aktiv" verwechselt werden; sie beginnt mit genau zwei Strahlen. Beim Erreichen eines Caps oder stabilen Abschlusses ohne Widerspruch bleibt das Paar offen. PH kann auch an rationalen Quotienten von Produkten statt nur −1 angewandt werden, sofern die Quotienten aus der exakten linearen Algebra zertifiziert werden; nicht gerechnet.

[N] Prüfer phase.cpp erzeugt Zielzerlegungen durch DFS über konkrete Permutationen: x(0)=y(0)=0, je Stelle noch unbenutzte x- und y-Werte, y=w−x. Vollständigkeit durch die Verzweigung über alle zulässigen Ziffern. Beide H-U-Bedingungen werden geprüft (y folgt aus x,w); Speichern nur x<y. Orbitsummen-Rang modulo 251 ist eine sichere Vollrangbescheinigung in Charakteristik null; Rangdefizit mod251 liefert keinen Ausschluss. Der Mod-2-Rangtest von PH enthält nur Gleichungen akzeptierter Orbit- und Zweierzeilentests. Cap im Pilot: 180 Zieltests, 60 aktive Strahlen. Das ist kein Vollausschluss von P, sondern ein sicherer Paarverbotefilter. 

## 4. NC3 – konkreter 3-Transpositionen-Phasenwiderspruch

[H] Drei Positionen i,j,k seien in den Hyperflächen-Normalen gleich beschriftet, s=(i,j), t=(j,k), r=(i,k) daher echte Symmetrien des Raums. Für ein permutatives x mit Werten A,B,C an diesen Positionen sei x,rx aktiv. Für s- bzw. t-invariantes Summenziel wähle

    λ=−(A−B)/(C−B), λ'=1/λ.

Die beiden Produkttests und der dritte r-Test am transformierten Paar (sx,srx) mit λ' liefern (wenn die drei Orbitsummenmatrizen vollen Rang haben)

    C_x C_(λ rx) = −C_(sx) C_(λ srx)
    C_x C_(λ' rx)= −C_(tx) C_(λ' trx)
    C_(sx) C_(λ' srx)=−C_(trx) C_(λ' tx).               (3)

Die letzte Zeile benutzt r s x=t r x und r s r x=t x. Bei quadratischem λ sind über den Normoperator alle λ/λ'-Skalierungen gleichgesetzt. Die ersten beiden Produkte auf der linken Seite der ersten zwei Gleichungen sind nach Norm dasselbe; die rechten Produkte also gleich, aber nach der dritten Gleichung entgegengesetzt. Nichtnulligkeit und Charakteristik null geben Widerspruch. Das ist eine **neue** Dreiecksregel auf den Paarprodukten über den Galoisstrukturen, nicht ein bloß ungerader Kreis von einzelnen aktiven Fourierstrahlen. Für nonsquare λ folgt aus der Summe der drei PH-Gleichungen immerhin ν_x+ν_rx=1 mod2. Unter den drei möglichen Austauschkanten eines Wertetripels gibt es mindestens eine quadratische Verhältniswahl (Produkt der drei Differenzverhältnisse =1). Wenn die entsprechenden Aktivitäts- und Rangvoraussetzungen für diese Wahl erzwungen werden, fällt somit auch ihr Paar. Diese letzte Voraussetzung muss wirklich noch erbracht werden; keine pauschale S3-Automorphie des Komplements angenommen.

[N] Besonders kurzes Zeugnis im Astra-Raum Nr.72, h=740615556A6, Stellen 5,6,7 (0-basiert). Aus dem angenommenen ersten Astra-Paar und bestätigten Orbitsummen-Rängen werden in acht Gleichungen die notwendigen Strahlen erzwungen. Sechs normierte Richtungen der abschließenden drei Gleichungen sind

    A=01386425A79, B=01386524A79,
    C=01386245A79, D=01386254A79,
    E=01386452A79, F=01386542A79.

(3) konkret: C_A C_(3B)=−C_C C_(3D), C_A C_(4B)=−C_E C_(4F), C_C C_(4D)=−C_F C_(4E). Die Skalare 3,4 sind Quadrate in F11. Die drei PH-Vorzeichenzeilen addieren sich bereits zu 0=1. Alternativ exakt der Normschluss im vorigen Absatz. Die vollständige Kette mit tatsächlichen Summenzielen und Orbit-Rängen wird vom Prüfer aus der Normalen und den ursprünglichen Astra-Eckwerten reproduziert. 

[N] Die 14 in §5 mit dem ersten Paar startenden PH-Zertifikate wurden separat in certcheck.py als XOR-Widersprüche rekonstruiert. Für dieselben monomialen Gleichungen ohne Galois-Bedingung erzeugt der Prüfer jeweils **explizite ±1-Phasen**, die alle Produktzeichen erfüllen, auch unter komplexer Konjugation C_−x=überline(C_x). Dies beweist die begrenzte, aber echte neue Aussage: selbst der vollständige monomiale Vorzeichenanteil allein ist ohne Galois-Kopplung hier konsistent. Die bloßen komplexen Lösungen sind keine Fourierkoeffizienten eines Indikators.

## 5. Rang8: gezielte Rechnung, keine ganze Typenaufzählung

[N] Eingabe triangles_sample.txt exakt die 99 Zeilen aus Astra scripts/fernziel/mds_obere_kante_p11_moonshot_astra/triangles.txt (#958-Lesestand). Diese 99 Fälle waren für den genannten Anker in Opus' Stichprobe deckend; ihre drei Kanten bestanden nach Nr.429 alle 550 Einzeltests und lieferten erst gemeinsam ein verbotenes Dreieck. Die ursprüngliche Antisymmetrie an s=(5,7) wird bei allen drei Kanten durch unabhängige DFS und Vollrangtest bestätigt.

* Einfacher Folgetest: Wenn x und y aktiv und s(x),s(y) durch FT2 erzwungen sind und schon das Paar x,s(x) oder y,s(y) an antisymmetrischer Fixspalte fällt, stirbt das Paar. **142/297** Kanten fallen so direkt.
* Der volle FT2-Abschluss mit **allen** Transpositionen, die die Hyperflächennormale auf den Stellen erhalten, und PH: **225/297** Kanten fallen, davon 191 an einer direkten Fixspalte nach Fortsetzung, 34 an PH. 72 offen (10 Caps, 62 stabile Abschlüsse ohne Widerspruch). Je Dreieck: 50× drei Kanten gefallen, 35× zwei, 5× eine, 9× keine. Die ursprünglichen Dreiecksverbote bleiben selbstverständlich bestehen; bei 90 Dreiecken wird nun schon mindestens eine Kante gestrichen.
* Für die jeweils erste Kante der 99 Dreiecke: 64 direkt, 14 PH, 17 stabil offen, 4 Caps. Für diese 14 PH-Zertifikate erneut derselbe Aktivitätsabschluss **ohne** PH: bei 4 Fällen kommt später eine direkte Fixspalte (Nr.3,40,96,97), bei 8 endet er am Cap; in 2 Fällen (Nr.7,72) schließt er stabil **ohne** Widerspruch und ohne Cap. Gerade diese beiden sind echte Prüfsteine für den zusätzlichen arithmetischen Schritt.
* Für die ersten 20 ersten Kanten wird zusätzlich FT1 in allen Gewichten bis zum Cap aktiviert. Im Rang8 sind die Zweierzeilen auf dieser Stichprobe zu wenig dicht, um den transpositions-/PH-basierten Fortschritt wesentlich zu verbessern. Im Rang7 dagegen löst der Zweierabschluss an den beiden bekannten Opus-Deckungsräumen 28 bzw. 22 eindeutige Zweierzeilen aus, danach eine Einserzeile, bereits nach 11 Zieltests (50 bzw. 43 erzwungene Strahlen). Das ist eine andere, kurze Kaskade für diese vorher schon am Anker ausgeschlossenen Räume.

### 5.1 Individuelle lineare Produktmatrizen wirklich blind (N)

Für genau die beiden stabilen Fälle Nr.7,72 wurde bei jedem t=1,...,10 die volle M-Matrix an w=x+t y dieser ersten Kante rekonstruiert. Die Matrixspalte des angenommenen Produkts liegt in **allen 20** Fällen im rationalen Spann der anderen Spalten. Nicht nur Rangdefizit mod einer kleinen Primzahl: Die beigelegte Datei witnesses.json enthält für jedes System einen ganzzahligen Kernvektor mit nichtnulligem Koeffizienten der Zielspalte. Der Standardprüfer erzeugt die Matrizen aus den Eingangsnormalen neu und prüft jede der 330 Gleichungen mit ganzen Zahlen. Insgesamt 2122 von Null verschiedene ganze Koeffizienten. Die Vektoren wurden offline mit exakter fraction-free Elimination erzeugt (make_witnesses.py, nur für Neuerstellung, nicht für den Standardlauf nötig).

Damit gelten gleichzeitig: vorherige Einzeldeckung, Nichtisolierbarkeit durch **jede einzelne** M-Matrix, und stabiler reiner FT2-Abschluss. Der PH-Widerspruch schließt dennoch das Paar aus. Dies zeigt, was der gemeinsame Einsatz mehrerer Produkte im Kreisteilungskörper tatsächlich hinzufügt. Es wird nicht behauptet, die Paare überstanden jeden früheren denkbaren globalen G-Fixpunkt oder alle Tupelregeln. Insbesondere keine Aussage über die Anzahl aller ausgeschlossenen aktiven Mengen eines Rang8-Raums.

## 6. MIN – minimaler Bewertungsrang, auch für aktive Zielfrequenzen

### 6.1 Nichtleere minimale Schicht (H)

Setze m=min ν_π(C_x) über von Null verschiedene Koeffizienten, einschließlich x=0. C_0=p^(r−1), Bewertung (r−1)(p−1). Für ein nichtaffines F gilt

    m < (r−1)(p−1).                                   (4)

Denn andernfalls wären alle C_x/p^(r−1) algebraische ganze Zahlen (p hat im Kreisteilungskörper nur das Primideal (π), p ist ein Einheitsvielfaches von π^(p−1)). Alle Konjugierten haben absoluten Betrag ≤1, da die Koeffizienten Summen von genau p^(r−1) Einheitswurzeln sind. Ein nichtnulliges solches Element hat ganzzahlige positive absolute Norm, daher alle Konjugierten von Betrag 1. Insbesondere |C_x|=p^(r−1); die Dreiecksungleichung ist Gleichheit, also x ist konstant auf F/V. Eine nichttriviale Frequenz existiert, da f kein konstanter Indikator ist. F/V liegt dann in einer affinen Hyperfläche des Quotienten, und hat deren volle Größe p^(r−1); das wäre affin. Damit (4). 

Definiere α_x=π^(−m) C_x modπ in F_p (Null für höhere Bewertung). Dann α₀=0 und α ist nichtnull. Seine Trägermenge besteht vollständig aus minimal bewerteten aktiven Permutationsstrahlen, α_tx=t^m α_x. Dies ist eine neue **homogene** Ebene: Es ist nicht zulässig, die übrigen aktiven Strahlen als min zu zählen.

### 6.2 Scheibenhomogenität (H)

Die Wurzellinien treffen F/V jeweils genau einmal. Daher f(u)f(u+kD)=0 für k≠0, und für k=0 gleich f(u). Mit Fourierinversion in k ergibt sich für **jedes** w und s∈F_p, nun auch für aktive oder isotrope w:

    Σ_{x+y=w, y(D)=s} C_x C_y = p^(r−1) C_w.          (5)

Die Normierung folgt daraus, dass die Fourierwerte mit Mittelwert normiert C_x/p^r sind; nach Inversion über k ist die rechte Seite 1/p der mittleren Fouriertransformierten von f. Multiplizieren mit p^(2r) ergibt (5). Die Bewertung der rechten Seite ist mindestens (r−1)(p−1)+m>2m für Nichtnull-C_w, andernfalls sowieso Null. Division durch π^(2m) und Reduktion liefern

    Σ_{x+y=w, y(D)=s} α_x α_y = 0 in F_p.              (MIN)

Dies gilt nicht nur für ungerade Kreise, nonisotrope w oder nichtaktive Summen, sondern alle. In modularer Gruppenalgebra bedeutet es, dass alle Scheiben α_(D=s) paarweise Produkt Null haben: für festes w bestimmt der zweite Scheibenindex den ersten. Auch w=0 erhält eine neue notwendige Bedingung, für x_r normiert an D entsprechend Σ_r α_r² · x_r(D)^(-2m)=0 auf der Min-Schicht (gemeinsamer Faktor aus −1^m). Bei p≡3 mod4 genügen daher ein oder zwei minimale Strahlen niemals. Dies allein ist kein neuer Breitentest für große Mengen.

### 6.3 Diagonalfilter (H)

Vorteil für Rangregister: Wähle **eine** mögliche minimale Permutationsrichtung x, w=2x. Ungeordnete Zerlegungen durch verschiedene Permutationsvektoren liefern dieselben 330 Spalten für p=11 wie bei M, nun ergänzt um die Diagonale {x,x}. Keine Nullfrequenz möglich, weil α₀=0. Bei d=0 ist der Faktor für verschiedene Summanden 2 (beide Orientierungen), für die Diagonale 1. Teile die d=0-Zeilen durch 2: Die Diagonalspalte (Eins genau bei allen d=0) hat als Variable α_x²/2, sämtliche anderen Produkte ihre gewöhnlichen Variablen. Für d≠0 liefert jede Paarorientierung einzeln eine Gleichung mit demselben Produkt. Es gilt das so ergänzte **homogene** Matrixgleichungssystem über F_p.

Liegt die Diagonalspalte nicht im F_p-Spann aller anderen, so ist α_x²/2=0 und damit x **nicht minimal**. Rangberechnung direkt über F_p, kein unsicherer Rückschluss von einem fremden Modul auf Q. Dieser Test darf *alle* zulässigen Permutationsrichtungen eines gegebenen Oberraums als andere Spalten verwenden: deren tatsächliche minimale Teilmenge kann nur kleiner sein. Fehlen alle möglichen minimalen Richtungen eines Oberraums, gibt es darin kein nichtaffines F. Hier ist **keine aktive Ankerwahl** nötig. Streichungen minimaler Strahlen (nicht der gewöhnlichen Aktivität) dürfen iteriert werden. In den folgenden Rechnungen reicht schon die erste Stufe.

[N] Positive Kontrolle der strengen Art: Für p=3,5,7,11 konstruiert certcheck.py den echten nichtaffinen Graphen {(t,t²):t∈F_p} in F_p², ein Komplement der vertikalen Richtung, wenn auch keine Halbkreuzkachel. Direkte cyclotomische Expansion liefert m=(p−1)/2, die homogenen Scheibenfaltungen werden an allen p³ Gleichungen bestätigt. Für den linearen Graphen erreicht m exakt p−1, weshalb (4) die nichtaffine Voraussetzung benötigt. Der Gegensatz verhindert eine falsche Verwendung von MIN auf regulären Lösungsformen.

## 7. Vollständige kleine Rang-7-Familie und unabhängige Kontrolle

[N] Für die beiden deckenden Räume aus Opus §5.1:

    06AAA784092, 904893A3A37   (2992 Permutationsrichtungen)
    028336016A5, A1336360968   (3020 Permutationsrichtungen)

werden **sämtliche** Permutationsrichtungen aus x(0)=0,x(1)=1 per Permutationsaufzählung erzeugt. MIN-Diagonalspalte ist in jedem Fall modulo 11 unabhängig; Spaltenzahlen der anderen Produkte 7…37 bzw. 7…46. Also vollständiger Ausschluss jedes nichtaffinen Komplements mit Spann in diesen Räumen, nicht nur Ausschluss des Ankers 3. 

Darüber hinaus gezielt eine ganze Geradenfamilie im dualen Normalenraum: h=06AAA784092, g=904893A3A37, k=61355AA8A53. Die drei Normalen sind orthogonal zu id und Anker3 sowie summenfrei. Zusammen mit 1 haben sie Rang4 (separat geprüft, also modulo Konstanten Rang3). Die zwölf Siebenerräume sind h,g+t k orthogonal, t=0,...,10, sowie h,k orthogonal. Damit ein vollständiges projektives Geradenbüschel der Normalen durch h, keine Zufallsauswahl im fertigen Test. Die dritte Normale k ist ein festes frei gewähltes zulässiges Beispiel, keine angeblich universelle Konstruktion.

| t | zweite Normale | Strahlen | MIN gestrichen | übrige Produktspalten min…max |
|---:|---|---:|---:|---|
|0|904893A3A37|2992|2992|7…37|
|1|4172329098A|3012|3012|7…40|
|2|A2A78188822|2922|2922|6…39|
|3|53212075775|2934|2934|6…35|
|4|04567A62618|3054|3054|4…41|
|5|6580195A560|2968|2968|6…37|
|6|16056847403|3000|3000|6…41|
|7|773A0734356|3068|3068|7…38|
|8|286456212A9|3032|3032|6…42|
|9|8999A519141|2970|2970|7…38|
|10|3A134406094|3008|3008|5…41|
|∞|61355AA8A53|3096|3096|7…37|

In Summe 36056 Strahl-Raum-Inzidenzen davon alle gestrichen, plus 3020 im zweiten Opus-Beispiel, also 39076 Inzidenzen in 13 verschiedenen Räumen. Überlappende Strahlen werden korrekt mehrfach als verschiedene Inzidenzen gezählt. T=0 ist das erste Opus-Beispiel (nicht doppelt zählen). Unabhängiger DFS-Vergleich: zwei einzelne Zielmatrizen durch direkte Brute-Permutationsschleife erzeugt und die gesamte Liste der ungeordneten Zerlegungen verglichen. Rechnung enthält keine Entscheidung auf Grund eines Such-Caps.

## 8. Was weiterhin scheitert, andere Rank-8-Typen

[N] Sechs der schwierigen Normtypen mit keinem Transpositions-Paarverbot in Astras beschränktem Test, bzw. der vollständig verschiedene Typ, wurden ausgewählt:
00000000119, 00000000128, 000000011AA, 0000000129A, 0000000138A, 0123456789A.

* Je Typ eine kanonisch erste nicht im Radikal liegende Permutationsrichtung x und sechs deterministische nichtorthogonale y; alle erhaltenden Transpositionen geprüft. Kein FT2-/PH-Ausschluss in diesen 36 Paaren. Beim vollständig verschiedenen Typ gibt es keine solche Transposition, also ist der Test dort leer. Die anderen fünf haben 21–29 erhaltende Transpositionen, aber in diesen 30 Paaren kein wirksamer Orbitsummenrang.
* Je Typ 51 systematische Strahl-Stichproben per gleichmäßigem Abstand in der lexikographischen Permutationsliste. Keine Diagonalstreichung im MIN-Test; R8 ist wegen größerer Zerlegungssätze deutlich anders als die geprüften Rang7-Büschel. Bei diesen Typen spannen die übrigen Produkte die Diagonalspalte modulo p. Kein Schluss auf Existenz eines Komplements.
* Die beiden echten Opus-Rang7-Beispiele bestehen hingegen jeden kompletten MIN-Ausschlussscan. Damit ist der Bewertungsfilter gerade für Rang7 eine neue, vom Anker unabhängige Angriffsfläche.

## 9. Genaue Resthürden und nächste Schritte

[V] Zwei algebraisch verschiedene Zwischenziele:

1. **Rang7 vollständig**: Auf jedem 7-Raum in W muss die Menge potentieller Minimalstrahlen durch MIN-Diagonal und seine Iteration leer sein, oder deren übriggebliebene Produkte müssen bei (MIN) global widersprüchlich sein. Besonders interessant ist nicht der Volllauf über alle Räume durch Anker3, sondern eine Strukturklassifikation der 2-Normalen-Räume, deren Diagonal *im* F_p-Spann liegt. Das Diagonalproblem lässt sich auch als System der symmetrischen Permutationsperturbationen x±v formulieren: v liegt in U∩x^⊥, v²=0, und 55 Differenzverteilungen müssen die Diagonalspalte darstellen. Diese Gleichungen sind über F_p, ohne komplexe Koeffizienten- oder Ankerwahl. Die 13 vollständigen Ausschlüsse motivieren diese typfreie Form, liefern aber keine allgemeine Rang7-Aussage.
2. **Rang8 und 9**: PH in den Aktivitätsabschluss der bestehenden Paargraph-Methode einbauen und mit der Breite Nr.438 (mindestens r+2 nichtorthogonale aktive Nachbarn außerhalb des Radikals) koppeln. Ein vollständiger signierter Mehrtranspositions-Abschluss auf allen zulässigen Paaren wäre immer noch aufwendig; er lässt sich jedoch auf Galois-Normzyklen (NC3) und kleine Zertifikate komprimieren. Wo der Raum keine oder zu wenige erhaltende Transpositionen trägt, muss ein anderer Produktpreis aus (MIN) oder echte mehrdirektionale Phasenkopplung der beiden Erweiterungsfarben verwendet werden. Die sechs Gegenproben in §8 sind die genaue Grenze dieser Runde.

**Keines der Zwischenziele ist allgemein erreicht.** Die Resultate bleiben Halbkreuzbedingungen in der gruppenaffinen Hülle. Weder V1 noch der ganze nichtlineare MDS-Fall p=11 noch ein Rang8-Typ vollständig als ausgeschlossen beansprucht.

## 10. Reproduktion

ZIP MDS_P11_KREISTEILUNGSPHASEN_DOT_PRUEFER.zip. phase.cpp (C++17) erzeugt alle Zielzerlegungen, die Rang- und PH-Tests, den gezielten Rang7-Pencil, die negativen Rang8-Kontrollen und die unabhängigen DFS-Kontrollen. Die Eingabedatei triangles_sample.txt enthält alle 99 bereits veröffentlichten Astra-Zeugen (Repo, Pfad oben). witnesses.json enthält 20 exakt ganzzahlige Nichtisolierungszeugnisse für die beiden stabilen PH-Fälle. make_witnesses.py ist nur die optionale Neuerzeugung mit SymPy; beim Standardlauf werden die bereitgestellten Zeugnisse **ausschließlich** mit Python-Standardbibliothek und Ganzzahlarithmetik geprüft. certcheck.py überprüft zusätzlich die 14 XOR-Zertifikate und produziert explizite komplexe ±1-Lösungen ohne Galois; cyclotomische Rechenkontrolle, Min-Schicht auf wirklichen kleinen Graphkacheln und Geradenfamilienrang. POSIX-run.sh mit PYTHONSAFEPATH=1 vergleicht Referenzen ohne Zeiten; SHA256SUMS. Keine Seeds mit unbekannten Daten; in der Fresh-Stichprobe LCG mit festem Zustand, keine statistische Extrapolation.

Quellen: die genannten Originalberichte auf dem Lesestand #958 (alle als Eingänge markiert), elementare Eisenstein-/Kreisteilungsarithmetik und Fourierinversion wie in §2 und §6 ausdrücklich hergeleitet. 
