# Vermutung K: Gegenkonstruktion durch Alphabetreduktion eines Hamming-Codes

**Außerhalb der Stufen, ungeprüft, kein Status.** Handbeweis; unabhängige Gegenlese empfohlen. 14.12.2026.

Repository: `Justus42/covering-arrays-theory`, `main`, Lesestand [`e43087eca9b51a018dc68860f6f22aea9648d275`](https://github.com/Justus42/covering-arrays-theory/commit/e43087eca9b51a018dc68860f6f22aea9648d275). Keine Repo-Änderung. Vorgesehener Ablagepfad: `docs/fernziel/R3_TQ_VERMUTUNG_K_CHATGPT.md`.

## 1. Ergebnis und Abbruch

**Vermutung K ist in der formulierten Allgemeinheit falsch.** Für jede Primzahlpotenz Q ≥ 4, mit q = Q − 1, gilt

```
A_q(q+2,3) ≥ ceil(q^(q+2)/(q+1)^2).
```

Insbesondere gilt für diese q

```
0 ≤ (q^q − A_q(q+2,3))/q^(q−1)
  ≤ q(2q+1)/(q+1)^2 < 2.
```

Die Folge Q = 2^r, r ≥ 2, liefert unbeschränkt viele ungerade q = 2^r − 1. Damit scheitert die geforderte ω-Aussage bereits auf ungeraden Alphabetgrößen. Eine Beschränkung auf q, die selbst Primzahlpotenzen sind, wäre dagegen eine andere Fragestellung; diese wird durch die vorliegende Folge nicht entschieden.

Die Konstruktion benutzt die klassischen nichtbinären Hamming-Codes mit Redundanz 2 und ein elementares Alphabetreduktionsargument. Der Hamming-Code ist Literaturstandard; die genaue Anwendung auf K wird hier selbst hergeleitet, nicht als bereits publizierter Spezialfall beansprucht. Die Abbruchregel wird dem mathematischen Zweck entsprechend angewandt: kein LP, kein SDP und keine vollständige Wertetabelle nach dem Gegenbeweis.

## 2. Vollständiger Beweis (direkt, ohne Zufall)

Sei Q eine Primzahlpotenz, F = GF(Q), q = Q − 1, n = Q + 1 = q + 2. Verwende als Alphabet F* = F \\ {0} der Größe q. Die Koordinaten seien durch F ∪ {∞} indiziert.

Definiere die lineare Abbildung H: F^n → F² durch die Spalten h_t = (1,t)^T für t ∈ F und h_∞ = (0,1)^T. Explizit:

```
H(x) = (sum_{t in F} x_t, sum_{t in F} t*x_t + x_inf).
```

Jede Spalte ist ungleich null und je zwei verschiedene Spalten sind linear unabhängig. Daher hat ker H Mindestabstand mindestens 3: Ein von null verschiedener Vektor mit höchstens zwei von null verschiedenen Einträgen kann nicht in ker H liegen. Tatsächlich ist dies der klassische [Q+1,Q−1,3]_Q-Hamming-Code (Redundanz 2).

Für s ∈ F² setze

```
C_s = {x in (F*)^n : H(x) = s}.
```

Jede nichtleere Faser C_s ist ein q-närer Code der Länge n und des Mindestabstands mindestens 3. Denn für verschiedene x,y in C_s ist H(x−y)=0, und das Hamming-Gewicht von x−y ist der Hamming-Abstand von x und y. Die Differenz muss nicht selbst in (F*)^n liegen; das ist für den Beweis irrelevant. Die Q² Fasern partitionieren (F*)^n. Also

```
sum_s |C_s| = q^n,
max_s |C_s| ≥ ceil(q^n/Q²).
```

Dies beweist die behauptete untere Schranke. Ein fest gewähltes s maximaler Fasergröße definiert den Code deterministisch (bei Gleichstand etwa das erste in einer festgelegten Ordnung). Es handelt sich nicht um das bloße Entfernen einer Koordinate und nicht um einen linearen Code über einem Körper mit q Elementen.

Die Singleton-Schranke |C| ≤ q^(n−2) = q^q folgt durch Löschen zweier Koordinaten, da die Projektion injektiv bleibt. Daher folgt

```
0 ≤ q^q − A_q(q+2,3)
  ≤ q^q − q^(q+2)/(q+1)^2
  = q^q (2q+1)/(q+1)^2
  < 2 q^(q−1).
```

Das letzte strikte Zeichen folgt aus q(2q+1) < 2(q+1)^2. Die ω-Aussage ist widerlegt. □

## 3. Einordnung: Lemma 5a und Kriterium B

Die Konstruktion widerspricht Lemma 5a nicht. Auf der genannten Teilfolge ergeben sich zusammen mit dessen oberer Schranke (hier nur übernommen, nicht eigens gegengelesen) die Grenzen

```
q^(q+2)/(q+1)^2 ≤ A_q(q+2,3) ≤ q^(q+1)/(q+1),
q/(q+1) ≤ (q^q − A_q(q+2,3))/q^(q−1) < 2.
```

Damit ist das Defizit auf dieser Folge sogar Θ(q^(q−1)), sofern Lemma 5a gilt. Schon die bekannte Kugelpackungsschranke liefert dort dieselbe Größenordnung von unten.

Für Fables Satz 5, μ + (2q+1)d ≥ q^q − A_q(q+2,3), entfällt die erhoffte universelle asymptotische Verstärkung über K: Die rechte Seite kann entlang der genannten Folge kleiner als 2b sein, b = q^(q−1). Dies ist **kein** Gegenmodell zu Lemma Z oder Kriterium B. Insbesondere konstruieren die Codes keine Covering Arrays, keine beobachteten Schichten, keine reine Nabenlage in einem echten Array und keine zulässige Familie für KV-H. Der tatsächliche Kern eines solchen Arrays unterliegt zusätzlichen Überdeckungsbedingungen.

Empfehlung: K als eigenständige allgemeine Codevermutung schließen (widerlegt); falls die Codeidee weiterverfolgt wird, zusätzliche Struktur echter CA-Kerne nutzen. Eine Einschränkung auf Primzahlpotenzen q oder andere Teilfolgen wäre eine neue, hier nicht entschiedene Vermutung und würde allein nicht das allgemeine CA-Ziel lösen.

## 4. Literatur und interne Lesebasis

- H. C. A. van Tilborg, *Handbook of Algebra* (1996), Definition 2.14 (Hamming code): projektive Prüfmatrix, Parameter [(Q^r−1)/(Q−1), (Q^r−1)/(Q−1)−r, 3]. [ScienceDirect, Auszug aus der Definition](https://www.sciencedirect.com/topics/mathematics/hamming-code). Verwendet wird r=2.
- A. E. Brouwer, [Table of general quaternary codes](https://aeb.win.tue.nl/codes/quaternary-1.html), Zeile n=6, d=3: 164 ≤ A_4(6,3) ≤ 176 (kein gesicherter Gleichheitswert 164 in dieser Tabelle).
- B. Litjens, S. Polak, A. Schrijver, *Semidefinite bounds for nonbinary codes based on quadruples*, Designs, Codes and Cryptography 84 (2017), 87–100. [DOI 10.1007/s10623-016-0216-5](https://doi.org/10.1007/s10623-016-0216-5). Quelle der oberen Schranke 176; nicht für den Gegenbeweis benötigt.
- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/AUFTRAG_CHATGPT_VERMUTUNG_K.md).
- [Fables Kriterium B, §5–6](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/claude/R3_TQ_KRITERIUM_B_FABLE.md).
- [Abnahme, Nachtrag 26](https://github.com/Justus42/covering-arrays-theory/blob/e43087eca9b51a018dc68860f6f22aea9648d275/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md).

## 5. Code und Rohausgabe

Keine numerische Rechnung, kein Solver, kein Suchlauf. Der Beweis besteht ausschließlich aus exakter symbolischer Argumentation und gilt für unbeschränkt viele q. Daher gibt es keinen ausgeführten Rechencode und keine Rohausgabe. Gemäß Abbruchregel wurden die LP/SDP-Rechnungen nicht gestartet. Die vor dem Gegenbeweis bereits gesichtete Korrektur zu q=4 ist in §4 dokumentiert; die übrigen Tabellenwerte wurden nicht abschließend geprüft.
