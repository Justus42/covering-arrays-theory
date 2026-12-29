Außerhalb der Stufen, ungeprüft, kein Status.

# `constantterm/gln`: Werkzeugprüfung für N2M, CA und SIRS

29.12.2026 · OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [`2e2c0bfdd88e`](https://github.com/constantterm/gln/tree/2e2c0bfdd88e), derselbe Inhaltscommit wie bei [Sutherlands MIT-Prüfung](https://math.mit.edu/~drew/gln/). Nur lesend, keine Änderung an fremden oder eigenen Repos. [Ü] übernommen/gelesen, [H] selbst hergeleitet, [N] exakt nachgerechnet, [V] vermutet/Arbeitsvorschlag. Keine Lean-Ausführung dieser Quellen.

## Ergebnis zuerst

| Fund | Belegart | Konkreter Nutzen | Grenze |
|---|---|---|---|
| Flanders-Büschel, simultaner Kern/Bild-Quotient | Ü/H/N | **N2M:** exakte endliche Rangpreis-Ungleichung; im Gleichheitsfall fester Projektivbüschel; ausgebaut zu kurzem Rang-zwei-Struktursatz | Nicht automatisch auf H oder einen bloßen Normalenpreis anwendbar; die Rang-zwei-Klassifikation ist als Literaturresultat älter |
| Basiswechsel, RREF, maximale Minoren, Kompressions- und Ranglattice-API | Ü | **N2M/Lean:** Frobeniusabstieg, E8/Summenschnitt, Bildräume, tatsächliche Basiswahl. Am besten einzeln portieren | Keine neue Ranguntergrenze; eigene Mathlib-Versionen beachten |
| Determinanten-Multilinearität für erlaubte Zeilenmengen | Ü/H/N | **N2M:** gekoppelter Auswahltest für Ω-Kreuzbasis mit zertifiziertem Matroid-Schnitt; polynomial statt Teilmengenlauf in der festen Kandidatenlage | Alle 242 vorgelagerten VIII-Masken bestehen; Farbeigentum und gemeinsame physische Hebung bleiben |
| Projektive Jetmatrix und Vandermonde-Momente | Ü/H/N | **CA:** duale kurze Resttangenten-Zertifikate für L2, explizite Residuengleichung am Knoten und kleine Träger | Keine zusätzliche André-Klasse ausgeschlossen; L2 bleibt vor ausreichender Tiefe leer |
| Lineare Petridis-Wachstumswahl, Rang-Shearer | Ü/H | **N2M/CA:** gemeinsame minimale Wachstumsräume und quotientenweise Rangbilanz; sinnvoll als Bibliothekswerkzeug | Bestehende Kneser- und Fano-Bilanzen nicht automatisch schärfer. Keine Substituierung der Lemma-Z-Hürde |
| Endliche Charakterorthogonalität und Parseval | Ü | **CA/Lean:** MDS-Phasenkopplung/ Fourierträger; drei kleine Theoreme, nur Mathlib-Import | Nicht die noch fehlende Multiplikativitäts-/Existenzaussage |
| SIRS | Ü | Kein substanzieller inhaltlicher Fund | Markov–Kakutani ist kein globaler Stabilitätssatz für unser nichtlineares System |

**Empfehlung:** Für N2M lohnt der erste Block am meisten. Er ist in einem kleinen eigenständigen Lean-Modul formulierbar, betrifft auch zukünftige Breiten und liefert mehr als die alte bloße Halbierung der Restecke. Für CA lohnt die Bibliothek zur projektiven Interpolation und die duale L2-Fassung, aber ich würde dafür noch keinen neuen langen Suchlauf starten. Die große Langlands-Behauptung selbst ist für uns kein notwendiger Eingang.

## 1. Was ich durchsucht habe

[N] Vollständiges Quellarchiv des festgelegten Commits (ohne Ausführung von Fremdcode) lokal entpackt: 129.497 `.lean`-Dateien einschließlich der Challenge, davon 767 unter `ForMathlib` (104.878 Zeilen). Verzeichnisse und Quelltext systematisch auf Rang, Tensor, Koszul, Flanders, Kneser, Frobenius, Minoren, Elimination, Interpolation, Weil, Fourier, Tangenten, Ruzsa, Entropie, Stabilität durchsucht. Treffer nach Signatur und tatsächlicher Definition geprüft; keine Behauptung, alle 18 Millionen Zeilen einzeln gelesen oder die Hauptsätze verifiziert zu haben.

[Ü] MIT-Prüfseite, Stand 15:31 UTC: fünf technische Prüfungen erfolgreich, eine laufend, zwei ohne Verdict wegen Checkergröße. Das ist ausdrücklich keine fachliche Bestätigung sämtlicher selbstdefinierter Begriffe. Ich verwende im Folgenden ausschließlich lokal nachvollziehbare Hilfssätze oder eigene Herleitungen. Der Quellstand verwendet Lean/Mathlib 4.34.1; N2M verwendet am heutigen main Lean 4.36.0, SIRS 4.37.1. Direkte Importe sind daher ungetestet. Apache-2.0-Lizenz beachten, bei Übernahmen Herkunft und Änderungen dokumentieren.

## 2. N2M: Flanders, endlicher Büschelpreis, Rang-zwei-Struktur

### 2.1 Die tatsächliche Quelle

[Ü] `GaussianModel/FormsAsCovers/MainTheorem/Model/Free/Flanders.lean`, [exists_pencil, exists_greatest](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/GaussianModel/FormsAsCovers/MainTheorem/Model/Free/Flanders.lean): Abzählung sukzessiver Kerne von `n • f + g` und gemeinsamer Quotientenrang. `exists_greatest` wählt einen fast optimalen Koeffizienten mit beliebig kleinem Überschuss der Bilder seines Kerns modulo sein Bild. Die Quelle hat hier ausdrücklich `[Algebra ℚ C]`, eine eigene reelle Rangtheorie und spezielle Operatorenkörper. Das ist **nicht** wortgleich über F₂ verwendbar.

[Ü] Der Folgeschritt [`FlandersKernel.lean`, exists_general_map](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/GaussianModel/FormsAsCovers/MainTheorem/Products/SubspaceLattice/FlandersKernel.lean) summiert mehrere solcher Prüfungen über einen gemeinsamen Blockdiagonaloperator. [`CommonDenominators.lean`, flanders_rank_inequality](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/GaussianModel/AllRanks/Variety/CommonDenominators.lean) benutzt ein nilpotentes Matrixeinheitenpaar `t²=0, ut+tu=1`. Die wesentliche Idee ist ein gemeinsames Bild/Kern-Budget statt isolierter Zeilen. Die Dateien ziehen allerdings 815 bzw. 3213 interne Module für Free/Flanders bzw. FlandersKernel nach; kein Grund, diese Konstruktion zu importieren.

### 2.2 Endlicher, gewichteter Büschelpreis FQ

[H] Sei A,B:V→W über einem beliebigen Körper, r=rk A, D=ker A∩B⁻¹(im A), E=B⁻¹(im A). Bezeichne δ=rk(ker A --B→ W/im A), e=rk(V --B→ W/im A), e′=rk(B|ker A). Für eine endliche Menge T verschiedener Skalare t gilt

```
Σ_{t∈T} max(0, r − rk(B+tA) + δ) ≤ r+δ−max(e,e′).   (FQ)
```

Herleitung (Kern-Schritt aus der Quelle, hier endlich und ohne Geometrie): Starte mit S=D und füge nacheinander K_t=ker(B+tA) hinzu. Stets S⊂E. Für einen schon benutzten s≠t ist (B+tA)K_s=(t−s)A K_s; auf D verschwindet A. Daher A(S)⊂(B+tA)(S) und dim(S∩K_t)≤dim(S∩ker A)≤dim D. Der nächste Zuwachs ist mindestens max(0,dim K_t−dim D). Der gesamte Spann hat höchstens dim E. Wegen dim D=dim V−r−δ, dim E=dim V−e ergibt sich FQ mit e. Transponieren liefert dieselbe Ungleichung mit e′. Keine Maximalrangannahme erforderlich.

Insbesondere über F_q mit max rk(B+tA)≤r folgt

```
q δ + Σ_t (r−rk(B+tA)) + max(e,e′)−δ ≤ r.
```

[H] Das enthält die bereits in `chatgpt-rangabschaelung-e11.md` §1 hergeleitete Halbierung für q=2, gibt zusätzlich die Rangverluste aller Farben und beide Außenprojektionen an. Auch die Gleichheit

```
rk [[A,B],[0,A]] = 2r+δ
```

ist über jedem Körper exakt: Löse A in der zweiten Ausgangskomponente, danach bleibt für den oberen Ausgang modulo im A genau B(ker A). Das ist die endlichdimensionale Übersetzung des nilpotenten Blocks. Ein oberer Rang für die ursprüngliche Familie liefert allein **keine** obere Schranke 2r für den verdoppelten Block.

[H] Gleichheitsform: Ist r=qδ>0, sind alle q Ränge r und e=e′=δ. Nach A-Pivot und δ-Pivot in der Restecke kann man mit Zeilen-/Spaltenadditionen, die A festlassen, die Nebenblöcke von B entfernen: e=e′=δ bedeutet gerade, dass sie durch den δ-Block faktorieren. Es bleibt B=diag(P,I_δ,0), A=diag(I_r,0,0). Für jedes t hat P+tI einen mindestens δ-dimensionalen Eigenraum. Die q Eigenräume verschiedener Eigenwerte sind direkt; wegen r=qδ schöpfen sie den ganzen Raum aus. Die Familie ist also bis auf feste Basen der direkte δ-fache Projektivbüschel der q+1 linearen Formen, über F₂ bei r=2 genau diag(a,b,a+b) mit Nullauffüllung. Das ist eine Gleichheitsanalyse, keine neue allgemeine Tensorrangschranke.

[N] `pencil.py`: vollständige B-Aufzählungen für 3×3 r=2, 4×4 r=2/3 über F₂ (darunter 232, 1576, 31424 zulässige B); FQ einschließlich aller Rangverluste. 2400 zusätzliche exakt modulare Tests für p=2,3,5,7 mit unabhängiger Gauß-Elimination und der Blockrangidentität. Gleichheit bei allen vier Primzahlen durch Diagonalbüschel. Damit insbesondere Gegenprobe zur unzulässigen Forderung δ=0 bei binär maximalem Rang zwei.

### 2.3 Ein kurzer selbständiger Rang-zwei-Struktursatz (R2)

[H] Für jede lineare Familie von Matrizen über F₂ mit Maximalrang exakt zwei gilt bis auf gemeinsame Basen mindestens eine der folgenden vier Formen:

1. nur zwei Zeilen;
2. nur zwei Spalten;
3. nur eine Zeile und eine Spalte (Vereinigung der Träger);
4. alle Matrizen sind auf demselben 3×3-Block getragen.

**Literatureinordnung:** Das ist der grobe Teil des wesentlich stärkeren Klassifikationssatzes 3.5 von Clément de Seguins Pazzis, [Primitive spaces of matrices with upper rank two over the field with two elements](https://arxiv.org/pdf/1405.1575), §3, auch Theoreme 3.6 und 1.5. Im Original gelesen. Ich behaupte keine mathematische Neuheit für diese Klassifikation. Der Nutzen ist eine kurze eigenständige Herleitung aus diesem Transfer, ohne dessen vollständige Klassifikation in Lean einzubauen.

*Fall nichtnullige Restecke.* Wähle A maximal, B mit δ>0. §2.2 liefert A,B zum gemeinsamen 3×3-Diagonalbüschel; seine vier Diagonalverschiebungen sind die geraden Diagonalbitmuster D_s. Sei C ein weiteres Element. Alle C+D_s haben Rang≤2. Wäre eine Außenspalte in den ersten drei Zeilen ein nichtnulliger Vektor c, so müsste für jede der vier 3×(3+1)-Matrizen C+D_s eine nichtnullige linke Normale aus der dreielementigen Menge c^⊥\{0} vorliegen. Zwei der Normalen stimmen überein. Da die Differenz der zwei Verschiebungen Diagonalrang zwei hat, ist die gemeinsame Normale ein Einheitsvektor e_i. Die beiden übrigen Verschiebungen haben dieselbe Differenz und auf Zeile i beide gerade den Einheitszeilenvektor e_i: Diese Zeile kann also von ihrer Normalen nicht e_i annulliert werden. Ihre Normalen sind verschieden (sonst wieder e_i) und damit u,u+e_i. Subtrahiert man die beiden Normalengleichungen, entsteht `u(D_t−D_s)+e_i(C+D_t)=0`; an Koordinate i steht links 1, Widerspruch. Keine Außenspalte in den ersten drei Zeilen; transponiert keine Außenzeile in den ersten drei Spalten.

Der mögliche übrige Außenblock muss null sein. Sonst hätten alle vier C_3+D_s Rang≤1. Wäre C_3 null, widersprechen die Rang-zwei-Verschiebungen. Ist C_3 Rang eins, muss sein Bild in jedem der drei Bilder der Rang-zwei-Verschiebungen liegen (Summe zweier Rang-eins-Operatoren); deren Schnitt ist null. Widerspruch.

*Fall alle Restecken null.* Nach Pivot A=diag(I_2,0) schreibe B=[[P,Q],[R,0]]. Die 3×3-Minoren von B+tA mit beiden Pivotzeilen/-spalten, einer Außenzeile und einer Außenspalte sind affin in t. Null bei t=0 und t=1 ⇒ ihre linearen Koeffizienten verschwinden, also `R_B Q_B=0`. Polarisation ergibt `R_B Q_C+R_C Q_B=0` für alle B,C. Falls ein Q rank2 hat, ist das zugehörige R null, und die Polarisation erzwingt R=0 im ganzen Raum; analog für ein R rank2. Falls Q oder R identisch null ist, ebenfalls eine der ersten beiden Formen.

Sonst sind die linearen Q- und R-Räume höchstens Rang eins. Die elementare Rang-eins-Dichotomie besagt: alle Bilder in einer festen Geraden oder alle Zeilen in einer festen Geraden. Hat Q keine feste Bildgerade, schreibe Q_B=v_B α mit fester Rechtsform α, v_B über den ganzen Zweierraum laufend. `R_B v_B=0` plus Polarisation: R_B hängt nur von v_B ab, und jede Koordinate von R_B ist eine lineare alternierende Form in v_B, also ein Vielfaches von (v_{B,2},v_{B,1}). Es gibt somit auch auf der linken Außenseite nur eine feste Bildrichtung. Beide Außenrichtungen kann man zu je einer Koordinate komprimieren: Form 4.

Hat Q eine feste Bildgerade, dann vernichten alle R diese Gerade (für Q_B≠0 direkt, für Q_B=0 per Polarisation). Wähle diese als e₁. Die einzige nicht schon in Zeile 1 oder Spalte 2 liegende Stelle ist P_{21}=ℓ(B). Für Q_B,R_B beide ≠0 muss ℓ(B)=0 gelten (der entsprechende 3×3-Minor). Ist ℓ=0, Form 3. Sonst wird die affine Halbmenge ℓ=1 von ker Q und ker R überdeckt. Da Q,R beide nichtidentisch null sind, kann keine der beiden Schnitte die ganze Halbmenge enthalten (sie spannt den Raum). Jeder ist höchstens halb so groß; beide müssen genau die Hälfte sein. Folglich haben die linearen Abbildungen B↦Q_B und B↦R_B je Rang eins (Schnitt in der affinen Hyperbene, und ein Nullvertreter dort). Auch dann je eine feste Außenrichtung: Form 4. Damit alle Fälle. (Fehlende Außenkoordinaten kann man mit Nullen auffüllen.)

[N] `pencil.py` prüft das kritische Diagonalpencil unabhängig vollständig in 3×3,3×4,4×3,4×4: jeweils genau 104 mögliche einzelne Erweiterungen, keine außerhalb des 3×3-Blocks. Im ganzen 3×3-Rest genügt eine feste Rang-zwei-Matrix A=diag(1,1,0) als Normierung. Das Programm erweitert alle linearen Unterräume sukzessive um eine zulässige Nebenklasse, solange alle Summen Rang≤2 haben. Nur 1+115+1025+876+104+2=2123 solche Unterräume (Dimensionen 1…6). Die zwei sechsdimensionalen Räume sind jeweils auf zwei Zeilen oder Spalten komprimiert. Bei konstantem Nichtnullrang zwei ist die Dimension höchstens vier.

**Folge:** Ist ein binärer Rang-zwei-Raum reduziert (gemeinsames Bild spannt >2 Dimensionen und kein einfacher Kompressionsfall), dann ist der nichtkomprimierbare Rest nur 3×3; bei Rang-eins-Verbot höchstens vierdimensional. Bei Form 3 und Rang-eins-Verbot müssen beide Außenvektorprojektionen injektiv sein; daraus folgen separate Bild-/Zeilenbudgets.

### 2.4 Wo wir das wirklich einsetzen können

[Ü/N] Unser alter 211-Bericht zu E₁₁ hat das Werkzeug bewusst nicht auf den ganzen D-Raum angewandt, weil mindestens 24 der 31 Elemente Rang drei haben. Auch am echten binären 79er ergeben sich für den ausgerichteten konstanten H-Raum Dimension fünf und **31/31 Nichtnullmatrizen Rang drei** (erneute unabhängige Zielspann-/Rangkontrolle in `pencil.py`). Also weder E₁₁ noch der 79er werden durch einen Rang-zwei-Satz trivial.

[V] Richtiger Einsatzpunkt: die *gemeinsamen projizierten Fehlerkanäle* in den noch offenen 14/15-Profilen, falls deren tatsächlicher ganzer linearer Matrixraum oberen Rang zwei hat. `D_N≤2` (Normalendefekt) ist **keine** solche Aussage. Weiterer natürlicher Prüfstein ist der Diagonalkern D_* (Antigravity `antigravity-diagonalkern-messung.md` §4): `PolyD3` hat alternierenden Rang-zwei-Typ über einer Erweiterung, `PolyD5` hingegen generisch Rang drei. Nicht jede solche Familie ist über F₂ definiert; zuerst Koeffizientenabstieg klären. Der neue R2-Baustein ist dann klein genug, um die Oberraumklassifikation von Hand zu formalisieren und nur den 3×3-Endtest als `decide`-Zertifikat zu verwenden. Keine neue Profilzeile heute als ausgeschlossen gezählt.

Für beliebige q und mehr Kanäle gilt FQ über die Blockdiagonalsumme: dann zählen δ,e und Rangverluste additiv. Bei gemeinsam gewähltem Pivot müssen die einzelnen Räume nicht gleichzeitig maximale Ränge haben; FQ bleibt in der max(0, …)-Fassung korrekt. Dies ist der übertragbare Teil des gln-Mehrkanalarguments. Die Anwendung auf eine *echte* Brent-Zerlegung verlangt den passenden Rang-Eingang; eine Erhöhung unserer Steigung ist daraus noch nicht hergeleitet.

## 3. N2M: mögliche Auswahlabkürzung statt Maskenlisten

[Ü] [`ForMathlib/LinearAlgebra/Rank/Basic.lean`, exists_forall_mem_det_ne_zero](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/LinearAlgebra/Rank/Basic.lean): Die Zeile i einer invertierbaren Matrix liegt im Spann der erlaubten Zeilenfamilie S_i (formuliert als Annullatorbedingung). Dann existiert eine Wahl je S_i mit nichtnulliger Determinante. Einfacher Beweis: Multilinearität der Determinante in den Zeilen. Das gilt auch F₂ und ohne generische Annahme. Der Satz ist **keine** Erlaubnis, eine gemeinsame physische Liftvariable mehrfach unabhängig zu wählen.

[H] Konkreter Anschluss an VIII §2/§4: Sind die echten zulässigen aktiven Ω-Schlüssel nach Wahl der Farb- und Punktfasern bekannt, sei v_i die tatsächliche Kreuzklasse. Auf den Kandidaten wirken zwei Matroide: Unabhängigkeit der v_i im Zielquotienten und innerhalb jedes linken Rahmens Unabhängigkeit der Labelvektoren. Bei zwei binären Labeldimensionen, distinct nonzero Labels, ist das zweite genau eine Partition mit Kapazität zwei. Es reicht eine maximale gemeinsame unabhängige Menge. Ein endliches Negativzertifikat besteht aus einer Teilmenge S des Kandidatenregisters mit

```
r_lin(S)+Σ_{Rahmen f} min(2,#(E\S)_f) < Zielrang.
```

Denn jede zulässige unabhängige Auswahl trägt höchstens den ersten Summanden in S und den zweiten außerhalb. Eine gültige Basis ist das Positivzertifikat. Klassischer Matroid-Schnitt; aus gln stammt nur die konkrete Multilinearitäts-Leseidee, nicht der Schnittalgorithmus. Das erspart für feste Kandidatenlisten eine Potenzmengenprüfung der Auswahl. Bei mehr Kanälen kann man die echte Label-Matroidsumme statt einer bloßen Kapazität verwenden.

[N] `matroid.py` arbeitet auf den 242 vorgelagerten LQ8/CQ8-Passformen vor dem geerbten Ausschluss der sieben κ=12-Lagen. Gemeinsamer Maximalrang: 24 neue Formen Ziel5 erreichen5; 54 alte k₂=1 erreichen ihren Zielrang2/4, fünf k₂=2 Ziel4; 159 k₂=0 Ziel2/3/4. **Alle passen**, daher keine neue Streichung. 500 Kleinstfälle gegen Brute Force, zusätzlich bei kleinen realen Masken gegen direkte Teilmengenprüfung. Gegenbeispiel zur getrennten Prüfung: drei unabhängige Kreuzklassen im selben Rahmen, zwei Nullklassen im zweiten Rahmen, Gesamtrang3 und Kapazität4, gemeinsamer Rang nur2. Bei späterer tatsächlicher Farbwahl kann die gekoppelte Auswahl also etwas leisten, die bisherige grobe Maske jedoch nicht weiter ausdünnen.

[V] Einsetzbar nach E8-Lambda- und Normalenlift: Kandidatenlisten aus *den gleichen* Z/ξ, dann eine 17er-Basis im echten Quotienten nach B^E, nicht nur nach S_U+I_max. Die inaktiven Ω werden als frei im Labelmatroid geführt, die aktiven in den Rahmenblöcken. Weitere Paarkopplungen sind kein zweites unabhängiges Matroid und müssen erhalten bleiben. Beispiel zur Grenze: eine gemeinsame binäre Variable x, zwei vorgeschriebene Spalten x e₁ und (1+x)e₂; deren getrennte Spannräume geben eine Basis vor, aber keine gemeinsame Wahl hat Rang zwei. Die Gluing-Hürde aus VIII wird also keinesfalls gestrichen.

## 4. CA: Projektiv-Jets und ein dualer L2-Zertifikatstyp

[Ü] [`ForMathlib/Polynomial/ProjectiveLine/JetMatrix.lean`](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/Polynomial/ProjectiveLine/JetMatrix.lean), `det_jets_ne_zero`, `exists_jointJetMatrix_mul_eq_one`: Für verschiedene projektive Punkte und Gesamtzahl der verlangten Jets ≤ n besitzt die Jet-Auswertungsmatrix auf homogenen Formen in zwei Variablen von Grad n−1 eine rechte Inverse. Die Quelle verwendet keine Charakteristik-null-Annahme dafür. Lokale Faktoren und Dreiecksdeterminante, auch am Fernpunkt. Achtung: `HermiteTrace.lean` im selben Ordner arbeitet dagegen über Zahlkörpern, nicht einfach F_p.

[Ü] [`GaussianModel/SteinbergForms/Cycles/ScalarSections/ReedSolomonCode.lean`](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/GaussianModel/SteinbergForms/Cycles/ScalarSections/ReedSolomonCode.lean), `eq_zero_of_moments`: Vandermonde-Eindeutigkeit für ganzzahlige verschiedene Stützstellen und torsionsfreie Moduln; nicht direkt F_49. Gewöhnliche Vandermonde-Eindeutigkeit über einem Körper mit verschiedenen Stützstellen genügt uns. Die übrigen Codeobjekte dort sind an die spezielle Lin/Rangwelt gekoppelt, nicht MDS-Nichtexistenzsätze.

[H] **Anwendung auf L2** (`STAERKE5_ANDRE12_L2_DOT.md` §2.2). Bei b Baer-Kosetten und k gewöhnlichen Geraden hat die unbekannte monische Resttangente H_i Grad d=16−b. Bekannt sind G_ij≠0 und die am Knoten i verschiedenen Parameter r_ij. Gleichung pro Kante ij:

```
G_ij H_i(r_ij)+G_ji H_j(r_ji)=0.
```

Eine duale Abhängigkeit λ der Koeffizientenzeilen (ohne die führenden monischen Terme) ist genau das folgende lokale Momentensystem:

```
Σ_{j} λ_ij G_ij r_ij^l = 0, l=0,…,d−1   (an jedem i).
```

Auf dem nichtnulligen Kantenträger J_i, s_i=|J_i|, setze Q_i(X)=∏_{j∈J_i}(X−r_ij). Interpolation liefert genau dann die lokale Abhängigkeit, wenn es ein Polynom P_i vom Grad ≤s_i−d−1 gibt mit

```
λ_ij G_ij = P_i(r_ij)/Q_i′(r_ij).
```

Herleitung: Für ein Polynom P vom Grad <s_i ist Σ P(r)/Q_i′(r) gleich seinem Koeffizienten in Grad s_i−1 (Lagrange-Interpolation). Somit liefert die behauptete Gradgrenze die ersten d verschwindenden Momente. Umgekehrt interpoliere P_i aus den s_i Werten λ_ij G_ij Q_i′(r_ij); die Momentengleichungen streichen sukzessive die d höchsten Koeffizienten. Folglich muss jeder nichtisolierte Knoten **mindestens d+1** Stresskanten besitzen. Die Kopplung an Kante ij verlangt den gleichen λ_ij an beiden Enden. Bei minimalem Grad s_i=d+1 ist P_i konstant: nur noch Quotienten- bzw. Kreislaufbedingungen an den Kanten.

Weiter gilt exakt

```
λ·RHS = −Σ_i [X^(s_i−d−1)] P_i.       (DS)
```

weil der monische Beitrag den Moment der Ordnung d bildet, also den letzten in der Gradgrenze erlaubten Koeffizienten. Ein nichtnulliger Wert von (DS) ist eine kurze Inkonsistenzurkunde. Anders als ein erfolgloser RREF-Lauf ist sie direkt mit wenigen Feldoperationen prüfbar. Die Klasse der dualen Zertifikate ist vollständig für die lineare Inkonsistenz, nicht für das Splitten der Wurzeln oder Existenz der Bogenform.

[N] `stress.py`: exakt der André-{1,2}-Negativzeuge aus unserer früheren L2-Datei, 14 Baer- und sechs gewöhnliche Geraden, d=2. Rang/erweiterter Rang 12/13; drei unabhängige duale Richtungen. Vollständige Projektivaufzählung dieser drei Richtungen über F49: kürzester inkonsistenter Zeuge hat 12 von 15 Kanten, vier normalisierte Zeugen dieser Größe. Das Programm gibt die Koeffizienten aller sechs P_i aus; Summe der Leitkoeffizienten ist 38 (Codierung a+7b, i²=3), negativer Wert 18≠0. Kontrollen: nur fünf gewöhnliche Geraden Rang10/10 und keine duale Richtung, der reguläre Kegelschnitt-Kontrollbogen hat vier duale Richtungen, alle mit RHS null. Der Negativzeuge ist bereits aus unserer früheren Arbeit bekannt; DS ist seine alternative Struktururkunde, **keine neue Ausschlussklasse**.

[V] Für den weiteren André-Angriff würde ich nicht mehr alle Präfixe durchlaufen, sondern für vollere gewöhnliche Teilbögen nach kleinen dualen stressgetragenen Untergraphen suchen oder die Gradgrenze per gemeinsamer Normarithmetik erzwingen. In frühen Stufen k−1≤d gibt es weiterhin keinen Stress; das fundamentale Hindernis aus L2 §2.3 bleibt. Für allgemeine Kappenhüllen mit mehrfachen Nullstellen passt die projektive Jetmatrix direkt zur formalisierten Rangschnittkontrolle (auch am Fernpunkt).

## 5. Kleine Lean-Bibliothek mit den besten Anknüpfungen

[Ü] Folgende Quellen habe ich auf Signaturen, Körperbedingungen und Importclosure (nur interne Quellmodule inklusive jeweiliger Datei, nicht Mathlib) angesehen. Die kleinen Bausteine benötigen keine Langlands-Sätze.

| Datei und tragende Namen | Module | Einsatz |
|---|---:|---|
| [BaseChange/Basic.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/LinearAlgebra/BaseChange/Basic.lean): `piBaseChange_inf`, `_iInf`, `_ker`, `_range`, `finrank_piBaseChange`, `mem_piBaseChange_iff_forall_sum_smul_eq_zero` | 12 | **Priorität N2M:** Abstieg F₂→F₂(z), gemeinsame Annullatoren und Koeffizientenvergleich, nicht erneutes dimensionsweises Modellieren. Allgemeiner Körper, endlichdimensionale Koordinatenräume. |
| [Multivariate/Descent.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/Polynomial/Multivariate/Descent.lean): `exists_linearIndependent_eq_sum_smul_map`, `exists_eval_eq_dual` | 7 | Zerlegt Erweiterungskörper-Koeffizienten in Basis; exakter gemeinsamer Polynomraum statt getrennter Spezialisierungen. N2M Frobenius/Keil; CA F49-Koeffizienten. Kein Schluss auf einen F₂-Nullpunkt. |
| [Rank/Basic.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/LinearAlgebra/Rank/Basic.lean), [Rank/Factorisation.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/LinearAlgebra/Rank/Factorisation.lean): `le_rank_iff_exists_submatrix_det_ne_zero`, `exists_leftInverse_of_injOn`, `exists_mul_eq_of_rank_le` | 7/13 | Einheitlicher Rang-/Bildraumtest und linke Inverse auf definiertem Teilraum. |
| [Matrix/Compound/Basic.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/Algebra/Matrix/Compound/Basic.lean): `compound_cauchyBinet`, `compound_mul`, `compound_map` | 2 | Exterior-/Koszul-Minoren, Kompositions- und Körperwechselregeln. Über kommutativem Ring. |
| [Determinant/MaximalMinors.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/LinearAlgebra/Determinant/MaximalMinors.lean): `maximalMinor_mul`, `exists_maximalMinor_eq_smul`, `wedge_smul_add`, `frameMinor_map` | 24 | Konstante Plücker-/Keilklassen bei Basiswechseln; nützlich für die formalen x.3- und Büschel-Beweise, aber einzeln portieren. |
| [Multivariate/TaylorMatrix.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/Polynomial/Multivariate/TaylorMatrix.lean): `det_submatrix_taylorMatrix` | 10 | Jede gleich indizierte Hauptuntermatrix der binomialen Translationsmatrix hat Determinante 1; ideal für charakteristikunabhängigen Taylor-Koeffizientenvergleich. Derivate höherer Ordnung in F₂ nicht durch gewöhnliche Ableitungen ersetzen! |
| [ProjectiveLine/JetMatrix.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/Polynomial/ProjectiveLine/JetMatrix.lean) | 18 | CA Hüllen und Nullstelleneinschränkungen, vgl. §4. |
| [CharacterSums.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Motives/WeilConjectures/Classical/CharacterSums.lean): `sum_addChar_dotProduct`, `sum_norm_sq_fourier` | 1 | CA: Fourierorthogonalität und Parseval über F_q^d, nur `import Mathlib`. **Billigster echte Direktimportkandidat** (Namenskonflikte mit neuer Mathlib prüfen). Phasenidentitäten weiterhin separat. |
| [Lattice.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/GaussianModel/Foundations/LinearAlgebra/Lattice.lean): `RankLattice`, `exc`, `excess_triangle₄`, `excess_sup_sup`, `excess_inf_inf` | 1 | N2M: abstrakte Abweichung `exc(U,V)=dim(U+V)−dim V=dim U−dim(U∩V)`. Gemeinsame Schnitt-/Summenpreise in einer API, alle Körper. Statt reeller allgemeiner RankLattice für N2M gern natürliche Dimensionen. |

[Ü/H] [`Shearer.lean`, le_sum](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/GaussianModel/SteinbergRankThree/GaussPoints/Multiplicity/Shearer.lean) formuliert für eine Ranglattice: Überdeckt eine Familie von Indexmengen jeden Generator mindestens c-mal, dann ist die Summe der entsprechenden Quotientenränge ≥c·gemeinsamer Rang. Beweis über sukzessive Ränge von Summen und abnehmenden Grenzertrag, keine spezielle Langlands-Eigenschaft. Gilt für Vektorräume und für Mengenvereinigung mit Kardinalrank. Damit ließen sich mehrere Fano-Normalenbilanzen oder Überdeckungszählungen als ein generisches Lean-Lemma schreiben. Kein Ersatz der noch fehlenden Kopplungsinformationen. Die Datei selbst zieht 135 Module; Lemma neu formulieren.

[Ü] Bemerkenswert [`LangWeil.lean`, exists_finrank_mul_le](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Motives/WeilConjectures/Classical/LangWeil.lean): in einer kommutativen Algebra, für ρ:V→S und produktive Unterräume B,C, wählt man ein nichtnulliges U⊂V, das `dim(ρ U · B)/dim U` minimiert; dann

```
dim(ρ U · C · B) · dim V ≤ dim(ρ V · B) · dim(ρ V · C).
```

Im Quelltext `[Finite V]`, `[Nontrivial V]` und endlichdimensionale B,C, d.h. direkt bei endlichem Körper und endlichdimensionarem V; über beliebigem Körper kann man das Minimum über ganzzahlige Dimensionspaare realisieren. Der Beweis über den neuen Summanden und seinen Rückschnitt ist die lineare Petridis-Idee. [V] N2M `H P_1,P_2,P_3`: hypothetisch kleine Expansion durch gleichzeitigen Wachstumsminimierer auf einen Teilkern konzentrieren. Aber unsere bestehenden 3er-Square-Unabhängigkeiten liefern so zunächst nur eine schwache Wachstumsuntergrenze; keine neue 45/9- oder 3027/619-Arithmetik. CA separable Symboltransport: dort sind die Paarsummen groß, nicht klein, Ruzsa darf nicht blind drauf angewendet werden. Die anderen Ruzsa-Kapitel der Quelle setzen vielfach eigene Operatorenkörper, unabhängige Sites und asymptotische Längen voraus.

## 6. Was trotz verlockendem Namen nicht hilft

- [Ü] `ForMathlib/AsymptoticSpectrum/Tensor/Classes.lean` definiert `WeightedSamples` mit Setoid-Partitionen und gewichteter Simulation. Nicht das übliche asymptotische Spektrum des Matrixmultiplikationstensors, keine neue Hopcroft–Kerr-Schranke. `ArtinConjecture/.../TensorRank/GroupRingRank.lean` betrifft Ränge von Gruppenringdarstellungen und Stufen, nicht unseren Tensorrang.
- [Ü] `GaussianModel/Foundations/RiemannHypothesisAndCodes.lean` benutzt einen eigenen Begriff von Codes im Kontext von Flows, Idelen und Grenzmodellen. Die Reed–Solomon-Datei liefert brauchbare Momententricks, aber keine allgemeine nichtlineare MDS-Vermutung. Die gefundenen Projektivebenen-Dateien sind vorwiegend p-adische Gruppen-/Hecke-Berechnungen, keine endlichen Hall-Spreizungen.
- [Ü] `Motives/WeilConjectures/Classical/LangWeil.lean` arbeitet mit wachsendem Grad von endlichen Erweiterungen eines festen Grundkörpers und festen Varietäten. Daraus folgt keine neue uniforme kleine Fehlergrenze für unsere in p wachsenden Hüllkurvengrade. Klassische Weil-Schranken sind für uns bereits Eingang.
- [Ü] Für SIRS finden sich Standardhilfslemmata wie Matrixexponential-Stetigkeit und [MarkovKakutani.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/ForMathlib/Analysis/Normed/MarkovKakutani.lean) (gemeinsame Fixpunkte kommutierender stetiger affiner Abbildungen auf kompaktem konvexem Bereich). Nicht der benötigte Konvergenzsatz für nichtlineare Netzwerk-Flüsse, kein neuer Ljapunov-/LaSalle- oder Erneuerungskern-Hebel identifiziert. Ein Import wäre Aufwand ohne erkennbaren Gewinn.

## 7. Nächster konkreter Auftrag an Claude, wenn gewünscht

1. **N2M zuerst:** R2/FQ als kleines unabhängiges Lean-Werkzeug für endlichdimensionale Matrizen aufsetzen, RankLattice/Skalarerweiterung als zweite gemeinsame Schicht. Vor der formalen Arbeit in den offenen Profilen gezielt nach einem *tatsächlich* vom Maximalrang zwei beschränkten gemeinsamen Kanal suchen. Bei zwei Nichtnullfehlern die gesamte lineare Familie mitprüfen. Falls keine passende Familie gefunden wird, R2 nur als Werkzeug notieren, nicht künstlich ein Profil darauf zwingen. Die vollständige ältere R2-Klassifikation kann als Literaturkontrolle dienen; die einfache eigene Ableitung macht einen großen Import unnötig.
2. **CA danach:** DS und `sum_addChar_dotProduct` als kleine selbständige Zertifikatsbibliothek; beim André-Lochtest erst an existierenden konkreten Teilbogenzeugen prüfen. Kein neuer 460-CPU-Stunden-Lauf. Bei MDS obere Kante anschließend die Fourierproduktgleichungen auf Phasen (unser tatsächlicher Engpass) statt nochmal Parseval auszuwerten.
3. **Nicht priorisieren:** Vollimport dieses Langlands-Projekts, neues Langlands-Nebenprojekt oder SIRS-Umstellung. Auch die wichtigsten Behauptungen des Fremdrepos sind nicht als Eingänge für unsere Projekte nötig.

## Reproduzierbarkeit

Begleit-ZIP: `pencil.py`, `matroid.py`, `stress.py`, kleinstmögliche mitgelieferte Eingabe-/Hilfsdateien aus unseren vorigen VIII- und André-Berichten; Referenzausgaben, POSIX-`run.sh`, SHA256SUMS. Keine Fremd-Lean-Bibliothek im ZIP; genaue Quellverweise oben. Tests laufen ohne Netz, auch bei `PYTHONSAFEPATH=1`. Die eigentlichen Langlands-Hauptsätze habe ich nicht gegengelesen und Lean hier nicht ausgeführt.

Vollständiger Referenzvergleich: 3,011 s (Walltime), Rückgabecode 0. Alle drei Ausgaben bytegleich, SHA256SUMS geprüft.
