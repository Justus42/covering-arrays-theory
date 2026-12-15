Außerhalb der Stufen — unabhängige Gegenlese, kein eigenmächtiger Registerstatus.

# Gegenlese KOPPLUNG-575: CAN(5,7,5) ≥ 3430

**Datum:** 15.12.2026. **Lesestand:** `Justus42/covering-arrays-theory`, `main` bei [`6b8640517f3a88ff6af9954071328ebfc6b87e83`](https://github.com/Justus42/covering-arrays-theory/commit/6b8640517f3a88ff6af9954071328ebfc6b87e83). Sämtliche Repo-Lesezugriffe auf diesen Commit fixiert. Keine Änderung, kein PR, kein Lean-Lauf. Die Datei der Lieferung ist am Lesestand vorhanden; die Merge-Historie von #455 habe ich nicht separat geprüft.

## 0. Urteil

| Prüfpunkt | Urteil | Ergebnis |
|---|---|---|
| 1. Lokale Identität (I₅)/(I′₅), k=0 und k≥8 | **hält** | Vollständiger Handbeweis einschließlich Vorzeichen. |
| 2. Endliche Restprüfung k=1,…,7 | **hält** | Eigener C++-Enumerator abgeschlossen, alle sieben exakten Minima identisch. Beide Vergleichsläufe reproduzieren auch die Rohzahlen und die Zahl der Verletzungen exakt. |
| 2a. Bezeichnung der Aufzählungszahlen | **hält mit Korrektur der Beschreibung** | `sets` in `enum575` zählt auch Kandidaten mit leeren Ebenen vor dem Lochfilter; nicht 31,5 Mio. durchweg lochfreie Mengen. Der Filter ist korrekt, die Aussage bleibt unberührt. |
| 3. Globale Bilanz und Summation | **hält** | 76d = 12500 + Z + G − 5R + H₀, Z + G − 5R ≥ 35d, daher 41d ≥ 12500. |

**Gesamtergebnis:** Die lokale Ungleichung (K5) gilt für sämtliche lochfreien Dreischnitte. Der Schluss auf **CAN(5,7,5) ≥ 3430 für beliebige Arrays** trägt. Keine Klasse-(a)-, Hüllen- oder Geradeneinfachheitsannahme. Die Abbruchregel musste nicht ausgelöst werden; insbesondere sind k=6,7 nicht offen.

**Belegart-Empfehlung:** Nr. 222 von C auf B (analog Nr. 219), als Handbeweis plus exakte endliche Rechnung, unabhängig gegengelesen und reproduziert. Kein formalisiertes Zertifikat. Nicht Gegenstand dieser Abnahme: umfassende Optimalitätsbehauptung §5/Nr. 223, Literaturpriorität, Vorhersage q=6, Kontrollarrays und deren Verifier-Gates. Nr. 224 wurde hier nur in der benötigten Spezialisierung q=5 geprüft.

## 1. Quellen und Abgrenzung der unabhängigen Rechnung

- [R3_TQ_KOPPLUNG_575_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/6b8640517f3a88ff6af9954071328ebfc6b87e83/docs/fernziel/R3_TQ_KOPPLUNG_575_OPUS.md), insbesondere §§1–4 und 6.2; Blob `5d10397d6a059663b922e1f56a79caeb643848dd`.
- [R3_TQ_KOPPLUNG_464_CHATGPT.md](https://github.com/Justus42/covering-arrays-theory/blob/6b8640517f3a88ff6af9954071328ebfc6b87e83/docs/fernziel/R3_TQ_KOPPLUNG_464_CHATGPT.md), §§3–5: methodischer Anschluss an die frühere q=4-Rechnung.
- [R3_TQ_ABNAHME_2_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/6b8640517f3a88ff6af9954071328ebfc6b87e83/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md), Nachtrag 58.
- [Ausgaben der Lieferung](https://github.com/Justus42/covering-arrays-theory/tree/6b8640517f3a88ff6af9954071328ebfc6b87e83/scripts/fernziel/kopplung575/out): `enum_q5_c5.txt`, `enum_q5_c7_minima.txt`, `bf_q5_k4.txt`, `bf_q5_k5_part{0,1,2,3}.txt`.
- [enum575.c](https://github.com/Justus42/covering-arrays-theory/blob/6b8640517f3a88ff6af9954071328ebfc6b87e83/scripts/fernziel/kopplung575/enum575.c) erst **nach** dem erfolgreichen eigenen Minima-Lauf gelesen, um die Semantik der Zähler zu klären. Kein Repo-Code kopiert, eingebunden, kompiliert oder ausgeführt.

Der eigene Code benutzt denselben mathematischen Gewichtsansatz wie §3.1, aber mit selbst hergeleiteter Schranke und expliziter Gruppenwirkung statt Union-Find, eigener Erzeugung sämtlicher Masken, eigener Rekursion über alle fünf Ebenen, eigener Auswertung über Paarprojektionsgrade und Dreieckszählung. Der primäre Lauf (Modus 0) benutzt eine zusätzliche Stabilisatorreduktion auch bei einer zweiten Einzelpunktebene und einen frühen Lochfilter. Erst danach wurden zwei Vergleichsmodi ergänzt, die die Zählkonvention der Lieferung abbilden. Unabhängigkeit bedeutet hier unabhängige Implementierung und Nachprüfung der Reduktionsbeweise, nicht eine völlig andere mathematische Methode. Die angegebenen Minima sind Prüfschwellen, keine ungeprüft als wahr eingesetzten Eingaben.

## 2. Punkt 1 – Handrechnung der lokalen Identität

Sei S ⊆ [5]³ eine Menge von m=5+k Punkten, die sämtliche 15 Koordinatenebenen trifft. Schreibe Z=Z_C, r=r_C und T=T_C=V₃. Die Ebene F enthält s Punkte und hat a,b verschiedene Werte in den beiden freien Richtungen. Dann δ_F=6s−5−ab; die Zahl der leeren Kreuzungen zweier belegter Geraden ist ab−s. Alle Geradenwiederholungen sind Überschüsse (s−1)_+, nicht Paarzahlen.

### 2.1 Zwei exakte Zählungen

Die drei Geradenklassen besitzen zusammen 3m−r belegte Geraden. Jede belegte Gerade mit s Punkten erzeugt 5−s Anschlüsse an Außenpunkte. Über alle Geraden summiert:

$$V_1+2V_2+3T=5(3m-r)-3m=60+12k-5r.\tag{A}$$

Ein Außenpunkt mit j belegten Richtungen erzeugt genau binom(j,2) Kreuzungen, jeweils in der eindeutig bestimmten Ebene der beiden Richtungen. Jede der drei Ebenenklassen hat fünf nichtleere Ebenen und damit Überschuss k. Folglich

$$V_2+3T=\sum_F(ab-s)=15k-Z.\tag{B}$$

Subtrahiere 2(B) von (A) und löse nach Z auf:

$$2Z=18k-60+5r+V_1-3T.\tag{I_5}$$

Mit L=21Z+45T−35r:

$$2(L-105k)=168k-1260+35r+21V_1+27T.\tag{I'_5}$$

Dies ist genau die in §2 gelieferte skalierte Identität. Die Koeffizienten von r,V₁,T sind alle positiv. Für k≥8 ist bereits 168k−1260≥84, also L−105k≥42. Es braucht keine weitere Annahme.

Für k=0 trifft jeder der fünf Punkte in jeder Koordinatenrichtung einen anderen Wert. Somit jede Ebene genau einmal, alle Geraden einfach und Z=r=0. Zwei belegte Geraden verschiedener Richtungen durch einen Außenpunkt würden in ihrer gemeinsamen Ebene zwei verschiedene Punkte erfordern: unmöglich (der einzige Punkt müsste ihr Schnitt sein). Daher T=0, sogar V₂=0. K5 gilt mit Gleichheit.

**Urteil Punkt 1: hält.**

## 3. Punkt 2 – Beweis der Vollständigkeit des eigenen Enumerators

### 3.1 Kostenzerlegung und sicherer Suchbereich

Für eine Ebene mit n Punkten und a,b belegten Koordinatenwerten setze

$$w(F)=6(6n-5-ab)-5(2n-a-b).$$

Die Wiederholungen in ihren beiden Geradenrichtungen addieren sich zu 2n−a−b. Jede Gerade liegt in genau zwei Koordinatenebenen. Summiere w über die drei Ebenenklassen (je fünf Ebenen), deren Kosten W_x,W_y,W_z seien. Dann

$$W_x+W_y+W_z=6Z-10r,\qquad 2L=7(W_x+W_y+W_z)+90T.\tag{W}$$

Bei festem n gilt 1≤a,b≤min(n,5). Erhöht man a um 1, verändert sich w um 5−6b≤−1; analog für b. Daher w≥w_min(n) mit

$$w_{\min}(n)=\begin{cases}6(n-1)(5-n),&1\le n\le5,\\26(n-5),&n>5.\end{cases}$$

Insbesondere w≥0 in jeder nichtleeren Ebene. Alle diese Aussagen sind rein algebraisch; die Extremwerte a=b=min(n,5) müssen für die Schranke nicht gleichzeitig erreichbar sein.

Wähle die Achse x so, dass W_x≤W_y,W_z. Das ist durch eine Achsenpermutation immer möglich und ändert k,L nicht. Da T≥0, folgt aus (W):

$$2L\ge21 W_x.$$

Für die Prüfung eines Kandidatenminimums M genügt also die vollständige Enumeration der Mengen mit W_x≤floor(2M/21), und für die strengere Frage L<M genügt W_x≤floor((2M−1)/21). Im ersten Fall ist die Grenzgleichheit ausdrücklich eingeschlossen. Findet die Enumeration mindestens einen Zeugen mit L=M und keinen kleineren, ist M exakt: Außerhalb des Suchbereichs ist L>M (oder die x-Achse kann getauscht werden). Das beweist zugleich die Vollständigkeit der Pruning-Reduktion E2 der Lieferung.

### 3.2 Symmetrie und Rekursion

1. Die fünf x-Ebenen haben positive Besetzungszahlen n₀≥…≥n₄≥1 mit Summe 5+k. Für k≤7 ist n₀≤8. `parts` durchläuft alle derartigen ganzzahligen Partitionen. Die Reihenfolge erhält man durch eine Permutation der x-Werte.
2. Jede Ebene ist eine 25-Bit-Maske mit Bitnummer 5y+z. `setup` durchläuft alle nichtleeren 25-Bit-Masken mit höchstens acht Bits und berechnet die exakten Kosten. Nur Masken mit w über dem maximal nötigen Budget werden verworfen. Da die Kosten nichtnegativ sind, kann keine solche Maske in einem zulässigen W_x vorkommen.
3. Die Gruppe H=(S₅×S₅)⋊⟨y↔z⟩ hat 28.800 Elemente. Alle werden explizit erzeugt; für jede neue erste Maske markiert der Code sämtliche Bilder. Da in aufsteigender Bitmasken-Reihenfolge gescannt wird und w invariant ist, ist die erste markierte Maske der kleinste Bahnvertreter. Anders als in `enum575` werden keine Generatorgraphen oder Union-Find benutzt. Die globale Wertumbenennung wirkt gleichzeitig auf sämtliche fünf Ebenen.
4. Für die zweite Ebene wird in Modus 0 der explizite Stabilisator der ersten Maske benutzt. Bei gleicher Besetzung von zweiter und weiteren Ebenen darf man zunächst die unter diesem Stabilisator kleinste erreichbare Maske dieser Besetzung an zweite Stelle setzen, dann die übrigen gleich großen Ebenen sortieren. Das ist zulässig, weil eine x-Wertpermutation die erste Ebene fest lassen kann; insbesondere gibt es **keinen** Vergleich der ersten mit der zweiten Maske, selbst wenn ihre Größen gleich sind. Für sämtliche nachfolgenden gleich großen Ebenen genügt nichtfallende Bitmaskenordnung. Diese Regeln können Bahnen mehrfach treffen, verlieren aber keine. Für die Vergleichsmodi 5 und 7 entfällt der Stabilisatorfilter, wenn die zweite Ebene eine Einzelpunktebene ist, wie in der Lieferung.
5. Die Rekursion schneidet ab, wenn die bisherige Kostensumme plus die Summe der noch fehlenden w_min das Budget übersteigt. Dies ist eine untere Schranke für jede Fortsetzung. In Modus 0 wird zusätzlich ein Zweig abgeschnitten, wenn die Anzahl der bisher gesehenen y- oder z-Werte plus die Anzahl der noch zu setzenden Punkte kleiner als fünf ist. Am Blatt müssen beide Vereinigungen alle fünf Werte treffen. Die x-Ebenen sind konstruktiv nichtleer.
6. Am Blatt wird W_x≤W_y,W_z geprüft. Die Wahl der ersten Achse und sämtliche benutzten Symmetrien lassen L invariant. Ein potentieller Gegenbeweis hat somit einen Vertreter unter den geprüften Blättern.

Diese Argumente bestätigen auch E3 der Lieferung. E1 folgt bereits aus §2. Kein Einsatz einer vorgegebenen Liste extremer Mengen, kein Zufall, keine Fließkommazahlen.

### 3.3 Unabhängige Auswertung der Zielfunktion

Schreibe P_x für die y-z-Maske der Ebene x, A_x,B_x für die Mengen belegter y- bzw. z-Werte, U=⋃P_x für die yz-Paarprojektion. Im dreiteiligen Projektionsgraphen sind E_xy=Σ|A_x|, E_xz=Σ|B_x| und E_yz=|U| die Kantenzahlen. Daher

$$r=3m-E_{xy}-E_{xz}-E_{yz}.$$

Für jedes y sei d_x(y)=#{x:y∈A_x}, d_z(y)=#{z:(y,z)∈U}; analog für z. Dann

$$Z=18m-75-\sum_x|A_x||B_x|-\sum_y d_x(y)d_z(y)-\sum_z d_x(z)d_y(z).$$

Das folgt aus der Summe 6s−5−ab über alle 15 Ebenen, wobei Σ_F s=3m. Die Zahl der Dreiecke im Projektionsgraphen ist Σ_x |U∩(A_x×B_x)|. Die m belegten Punkte sind sämtlich Dreiecke; sämtliche übrigen Dreiecke sind genau die dreifach angeschlossenen Außenpunkte. Also

$$T=\sum_x|U\cap(A_x\times B_x)|-m.$$

Der Code berechnet die drei Größen auf diese Weise und prüft zusätzlich die Identität (W) mit `assert` an jedem Blatt mit minimalem W_x. Die direkte Nachzählung der sieben ausgegebenen Zeugen in §4.3 benutzt dagegen weder diese Projektionsformeln noch eine Gewichtsformel.

## 4. Ergebnisse und Zählabgleich

### 4.1 Primärer, eigenständig reduzierter Minima-Lauf (Modus 0)

| k | Budget W_x | Eigene lochfreie Blätter (`full`) | Eigene nach Achsenfilter (`pass`) | Eigene exakte Minima L | Opus-Minima L | Soll 105k | Reserve |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 18 | 82 | 82 | 189 | 189 | 105 | 84 |
| 2 | 24 | 464 | 464 | 252 | 252 | 210 | 42 |
| 3 | 30 | 2158 | 2158 | 315 | 315 | 315 | 0 |
| 4 | 41 | 28485 | 28376 | 432 | 432 | 420 | 12 |
| 5 | 58 | 573078 | 562595 | 618 | 618 | 525 | 93 |
| 6 | 72 | 12065812 | 11594025 | 762 | 762 | 630 | 132 |
| 7 | 82 | 83593001 | 81709541 | 864 | 864 | 735 | 129 |
| **Summe** | — | **96263080** | **93897241** | — | — | — | — |

Alle sieben Zeugen wurden gefunden. Die Anzahl der Blätter mit L≤M ist 64,5,3,2,2,2,1 (Summe 79); alle haben L=M. Das sind keine Zahlen vollständiger Isomorphieklassen. Gleichheit in K5 ist bei positivem k nur bei k=3 möglich. Eine Klassifikation sämtlicher Gleichheitsbahnen als S₂ ist nicht Teil dieser Gegenlese.

### 4.2 Vergleichsmodi mit der Zählkonvention der Lieferung

Die beiden Vergleichsmodi benutzen strenge Schranken L<105k bzw. L<147k; `full` zählt hier sämtliche durch das x-Budget und die Symmetrieregeln erzeugten Blätter **vor** dem Lochfilter, `pass` danach und nach dem Achsenfilter. Im ursprünglichen `enum575.c` wird `nsets` direkt beim Eintritt in `evaluate()` erhöht, also ebenfalls vor der Kontrolle auf leere y-/z-Ebenen. Die Bezeichnung `passedW` entspricht `pass`. Die BF-Zahlen der Lieferung stammen aus einer anderen, nicht kostengefilterten Enumeration mit anderem Stabilisatorgebrauch, sind daher nicht mit `full` gleichzusetzen.

| k | Opus `bf575`: lochfreie reduzierte Mengen | Opus c=5 Rohzahl | Eigene c=5 Rohzahl | Opus c=7 Rohzahl | Eigene c=7 Rohzahl | Opus / eigene c=7: L<147k |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 387 | 0 | 0 | 0 | 0 | 0 / 0 |
| 2 | 73810 | 0 | 0 | 20475 | 20475 | 21 / 21 |
| 3 | 3301709 | 20475 | 20475 | 40950 | 40950 | 631 / 631 |
| 4 | 58390198 | 76050 | 76050 | 391950 | 391950 | 5778 / 5778 |
| 5 | 622849438 | 216450 | 216450 | 4545775 | 4545775 | 691 / 691 |
| 6 | nicht gerechnet | 1967225 | 1967225 | 45510925 | 45510925 | 221 / 221 |
| 7 | nicht gerechnet | 29267975 | 29267975 | 522915312 | 522915312 | 103 / 103 |
| **Summe** | 684615542 (k≤5) | **31548175** | **31548175** | **573425387** | **573425387** | **7445 / 7445** |

Die Opus-Rohzahlen je k sind aus den Profilzeilen der archivierten Ausgaben summiert, nicht geschätzt. `passedW` beträgt beim c=5-Lauf auf beiden Seiten **28533373**, beim c=7-Lauf **360777812**. Auch die Zahl der Gegenbeispiele zum eigentlichen K5 ist in beiden c=5-Läufen **0** für jedes k. Die absichtlich erhöhte Schwelle c=7 liefert auf beiden Seiten für k=2,…,7 exakt dieselben Minima. Für k=1 findet der c=7-Lauf keine Unterschreitung, da das Minimum 189>147 ist; der Modus 0 bestätigt 189 direkt. Der Satz in §3.3 der Lieferung, alle Minima lägen unter 7k in der dortigen unskalierten Einheit, hat genau diese bereits im Folgesatz genannte Ausnahme k=1.

Die Unterschiede der Zählungen in §4.1 versus BF sind keine Inkonsistenz: In §4.1 werden nur potentielle Kandidaten für ein mindestens ebenso gutes Minimum enumeriert und die zweite Ebene wird stärker reduziert. Der separate Vergleichslauf macht darüber hinaus die Zählungen für die Lieferkonvention exakt reproduzierbar.

### 4.3 Zeugen, direkt aus dem 125-Punkte-Würfel nachgezählt

Alle Masken in Hexadezimal, x=0,…,4, Bit 5y+z. Die Werte von Z,r,T,V₁ sind mit einem separaten Python-Durchlauf bestimmt: alle 15 Ebenen, alle 75 Geraden, alle 125 Punkte, keine Projektionstrickformel. Alle Zeugen treffen sämtliche Ebenen; die lokale Identität wurde dabei ebenfalls überprüft.

| k | Fünf Ebenenmasken | Z | r | T | V₁ | L |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `22 1000 80000 800000 1000000` | 9 | 0 | 0 | 60 | 189 |
| 2 | `444 8 10 80000 1000000` | 12 | 0 | 0 | 48 | 252 |
| 3 | `8888 10 4000 80000 1000000` | 15 | 0 | 0 | 36 | 315 |
| 4 | `111110 1 20 400 8000` | 12 | 0 | 4 | 24 | 432 |
| 5 | `108898 1 1 20 400` | 28 | 3 | 3 | 20 | 618 |
| 6 | `10845c 1 1 1 20` | 42 | 6 | 2 | 12 | 762 |
| 7 | `10843e 1 1 1 1` | 54 | 9 | 1 | 0 | 864 |

Der k=3-Zeuge ist besonders einfach: vier Punkte der ersten x-Ebene auf einer partiellen Diagonalen; die übrigen vier x-Ebenen haben je einen Punkt mit z=4, mit verschiedenen y-Werten. Nach direkter Zählung ist Z=15, r=T=0, L=315.

**Urteil Punkt 2: hält, einschließlich k=6,7.** Die einzige nötige Präzisierung betrifft die Beschreibung von `sets` und die Ausnahme k=1 bei c=7; kein Eingriff in den Beweis.

## 5. Punkt 3 – Globale Bilanz (Handrechnung)

Sei A die Menge der unterschiedlichen Zeilen eines beliebigen CA der Stärke 5 mit sieben Spalten über [5], N=3125+d. Identische Zeilen kann man streichen, ohne Überdeckung zu verlieren. Alle 2-Flächen der Umgebung sind nichtleer. Für einen Außenpunkt w sei t(w) die Anzahl seiner belegten Achsgeraden. Setze X=Σ binom(t,2), G=Σ[binom(t,2)−(t−1)_+], H₀=#{t=0}. Insbesondere ist G≥0 und für t≥1 ist sein Summand binom(t−1,2); bei t=0 ist der Summand null.

Es gibt 21 Orientierungen der 2-Flächen mit jeweils 3125 Flächen. In jeder Orientierung summieren sich die Überschüsse m_F−1 zu d. Die freien Kreuzungen zweier belegter Geraden werden genau einmal in ihrer gemeinsamen Fläche gezählt. Daher X=105d−Z. Es gibt 7N−R belegte Geraden, also Σt=5(7N−R)−7N=28N−5R. Die Zahl der Außenpunkte mit t>0 ist 78125−N−H₀. Folglich

$$X-G=28N-5R-(78125-N-H_0)=29N-78125-5R+H_0.$$

Setzt man N=3125+d und X=105d−Z ein, erhält man

$$105d-Z-G=12500+29d-5R+H_0,$$

$$\boxed{76d=12500+Z+G-5R+H_0.}$$

Die Überlappungsvielfachheiten für alle 35·625=21875 Dreischnitte sind:

- Σ_C k_C=35d: jede der binom(7,3)=35 Orientierungen zerlegt A in 625 Dreischnitte, jeder mit wenigstens fünf Punkten.
- Σ_C Z_C=5Z: zu den beiden freien Achsen einer Fläche kommt eine der fünf übrigen Achsen hinzu.
- Σ_C r_C=15R: zu der freien Achse einer Geraden kommen zwei der sechs übrigen hinzu.
- Σ_C T_C=Σ_w binom(t(w),3)≤(7/3)G: der Punkt w wird genau dann als Dreifachanschluss gezählt, wenn die drei freien Achsen belegt sind. Für t≥3 ist binom(t,3)=(t/3)binom(t−1,2) und t≤7, für t≤2 gilt die Abschätzung unmittelbar.

Summiere (K5) geteilt durch 21:

$$5Z+\frac{15}{7}\sum_C T_C-25R\ge175d.$$

Da der Koeffizient von ΣT_C positiv ist, darf dessen obere Schranke eingesetzt werden. Es folgt 5Z+5G−25R≥175d, d.h.

$$\boxed{Z+G-5R\ge35d.}$$

Mit H₀≥0 in der Bilanz: 41d≥12500. Da 41·304=12464 und 41·305=12505, folgt d≥305, also N≥3430. Alle Rundungsschritte exakt. Der Beweis gilt somit auch für Arrays mit identischen Zeilen, da das Streichen die Stärke erhält und die kleinere Zeilenzahl bereits ≥3430 sein muss.

**Urteil Punkt 3: hält.** Nachtrag 58 ist in der benötigten Spezialisierung vollständig bestätigt. Kein zusätzlicher Vorteil durch die Paarform der Summation benötigt.

## 6. Reproduktion und Laufdaten

Eigenständiger C++17-Code, nur Standardbibliothek und GCC-Builtins für Popcount/ctz. GCC 14.2.0, `-O3 -march=native`, ein Prozess, keine Parallelisierung, deterministische Enumeration. Assertions aktiviert (kein `-DNDEBUG`). Gemessene Wandzeiten einschließlich Musteraufbau: Modus 0 **5,64 s**, Modus 5 **1,53 s**, Modus 7 **22,11 s**. Laufzeit hardwareabhängig; kein Zeitversprechen. Alle drei Läufe vollständig beendet, kein Timeout. Der ursprüngliche Minima-Lauf vor Ergänzung der Vergleichsmodi dauerte 5,88 s und gab dieselben Minima und Zahlen. SHA-256 der finalen C++-Quelle: `3d69cc39b3b317155a4761d58c6c2774dc8a39623716d6dd7d9cf040e192cee5`.

```sh
g++ -O3 -march=native -std=c++17 gegenlese575.cpp -o gegenlese575
./gegenlese575 1 7 0 > minima.txt
./gegenlese575 1 7 5 > c5.txt
./gegenlese575 1 7 7 > c7.txt
```

Die Ausgaben der Profile stehen auf stderr. `min=1000000` und Nullmasken sind ausschließlich ein Sentinel für keinen Treffer unter der jeweiligen Schwelle (kein behauptetes Minimum). Die Minima für sämtliche k in Modus 0 sind echte, durch Zeugen erreichte Zahlen. Wegen der unterschiedlichen Zählkonvention ist die `full`-Spalte zwischen Modus 0 und den Vergleichsmodi nicht direkt vergleichbar.

## Anhang A – Vollständiger C++-Code

Die folgende Quelle ist exakt der zuletzt kompilierten Datei entnommen.

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using U=uint32_t; using LL=uint64_t;
int pc(U x){return __builtin_popcount(x);}
constexpr U ALL=(1u<<25)-1;
struct Pat {U mask,rect; int a,b,w;};
vector<Pat> pats[9], firsts[9];
vector<unsigned char> seen(1u<<25);
struct Perm{array<int,25> map;}; vector<Perm> group;
U act(U m,const Perm &p){U r=0;while(m){int i=__builtin_ctz(m);m&=m-1;r|=1u<<p.map[i];}return r;}
Pat make(U m){int a=0,b=0;for(int y=0;y<5;y++){int z=(m>>(5*y))&31;if(z)a|=1<<y;b|=z;}U rec=0;for(int y=0;y<5;y++)if(a>>y&1)rec|=U(b)<<(5*y);int n=pc(m),A=pc(a),B=pc(b);return {m,rec,a,b,6*(6*n-5-A*B)-5*(2*n-A-B)};}
void setup(int cap){array<int,5> a={0,1,2,3,4};do{array<int,5>b={0,1,2,3,4};do{for(int t=0;t<2;t++){Perm p;for(int y=0;y<5;y++)for(int z=0;z<5;z++)p.map[5*y+z]=t?5*b[z]+a[y]:5*a[y]+b[z];group.push_back(p);}}while(next_permutation(b.begin(),b.end()));}while(next_permutation(a.begin(),a.end()));
for(U m=1;m<=ALL;m++){int n=pc(m);if(n>8)continue;Pat p=make(m);assert(p.w>=0);if(p.w<=cap){pats[n].push_back(p);if(!seen[m]){firsts[n].push_back(p);for(auto &g:group)seen[act(m,g)]=1;}}}
for(int n=1;n<=8;n++){sort(pats[n].begin(),pats[n].end(),[](Pat a,Pat b){return a.w<b.w;});fprintf(stderr,"size %d: %zu / %zu\n",n,pats[n].size(),firsts[n].size());}}
// Minimum 6*delta-5*repetition incidence at a fixed plane size.
int low(int n){return n<=5?6*(n-1)*(5-n):26*(n-5);}
int k,limit,budget,sz[5],tail[6],mode;Pat pick[5];LL full,pass,under;int best;array<U,5>witness; vector<int> stab;
void score(U uni,int wx){int ny[5]={},nz[5]={};int sy=0,sz0=0,xy=0,xz=0;for(auto p:pick){xy+=pc(p.a);xz+=pc(p.b);for(int y=0;y<5;y++)ny[y]+=(p.a>>y)&1;for(int z=0;z<5;z++)nz[z]+=(p.b>>z)&1;}int degz[5]={};int yz=pc(uni);for(int y=0;y<5;y++){int row=(uni>>(5*y))&31;sy+=ny[y]*pc(row);for(int z=0;z<5;z++)degz[z]+=(row>>z)&1;}for(int z=0;z<5;z++)sz0+=nz[z]*degz[z];int n=5+k;int wy=6*(6*n-25-sy)-5*(2*n-xy-yz);int wz=6*(6*n-25-sz0)-5*(2*n-xz-yz);if(!mode)full++;if(wx>wy||wx>wz)return;pass++;int T=-n;for(auto p:pick)T+=pc(p.rect&uni);int Z=18*n-75;for(auto p:pick)Z-=pc(p.a)*pc(p.b);Z-=sy+sz0;int r=3*n-xy-xz-yz;int L=21*Z+45*T-35*r;assert(2*L==7*(wx+wy+wz)+90*T);if(mode?L<limit:L<=limit){under++;if(L<best){best=L;for(int i=0;i<5;i++)witness[i]=pick[i].mask;}}}
void dfs(int i,int w,U uni,int a,int b){if(i==5){if(mode)full++;if(a==31&&b==31)score(uni,w);return;}int cap=budget-w-tail[i+1];if(cap<0)return;for(auto &p:pats[sz[i]]){if(p.w>cap)break;if(i>=2&&sz[i]==sz[i-1]&&p.mask<pick[i-1].mask)continue; // first/second not ordered
if(i==1&&(!mode||sz[i]>1)){bool ok=true;for(int g:stab)if(act(p.mask,group[g])<p.mask){ok=false;break;}if(!ok)continue;}
int aa=a|p.a,bb=b|p.b;int rem=0;for(int j=i+1;j<5;j++)rem+=sz[j];if(!mode&&(pc(aa)+rem<5||pc(bb)+rem<5))continue;pick[i]=p;dfs(i+1,w+p.w,uni|p.mask,aa,bb);}}
void profile(){tail[5]=0;for(int i=4;i>=0;i--)tail[i]=tail[i+1]+low(sz[i]);if(tail[0]>budget)return;LL f0=full,p0=pass;for(auto &p:firsts[sz[0]]){if(p.w+tail[1]>budget)continue;stab.clear();for(int g=0;g<(int)group.size();g++)if(act(p.mask,group[g])==p.mask)stab.push_back(g);pick[0]=p;dfs(1,p.w,p.mask,p.a,p.b);}fprintf(stderr,"k=%d profile %d%d%d%d%d full=%llu pass=%llu\n",k,sz[0],sz[1],sz[2],sz[3],sz[4],(unsigned long long)(full-f0),(unsigned long long)(pass-p0));}
void parts(int i,int rem,int maxn){if(i==5){if(!rem)profile();return;}for(int n=1;n<=maxn&&n<=rem-(4-i);n++){sz[i]=n;parts(i+1,rem-n,n);}}
int main(int argc,char**argv){int mins[]={0,189,252,315,432,618,762,864};int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):7;assert(lo>=1&&hi<=7&&lo<=hi);mode=argc>3?atoi(argv[3]):0;assert(mode==0||mode==5||mode==7);int maxcap=0;for(int i=lo;i<=hi;i++)maxcap=max(maxcap,mode?(42*mode*i-1)/21:2*mins[i]/21);setup(maxcap);for(k=lo;k<=hi;k++){limit=mode?21*mode*k:mins[k];budget=(2*limit-(mode!=0))/21;full=pass=under=0;best=1000000;witness.fill(0);parts(0,5+k,8);printf("k=%d limit=%d budget=%d full=%llu pass=%llu under=%llu min=%d witness",k,limit,budget,(unsigned long long)full,(unsigned long long)pass,(unsigned long long)under,best);for(U m:witness)printf(" %08x",m);puts("");fflush(stdout);}}

```

## Anhang B – Rohausgaben (stdout)

### Modus 0: Exakte Minima

```text
k=1 limit=189 budget=18 full=82 pass=82 under=64 min=189 witness 00000022 00001000 00080000 00800000 01000000
k=2 limit=252 budget=24 full=464 pass=464 under=5 min=252 witness 00000444 00000008 00000010 00080000 01000000
k=3 limit=315 budget=30 full=2158 pass=2158 under=3 min=315 witness 00008888 00000010 00004000 00080000 01000000
k=4 limit=432 budget=41 full=28485 pass=28376 under=2 min=432 witness 00111110 00000001 00000020 00000400 00008000
k=5 limit=618 budget=58 full=573078 pass=562595 under=2 min=618 witness 00108898 00000001 00000001 00000020 00000400
k=6 limit=762 budget=72 full=12065812 pass=11594025 under=2 min=762 witness 0010845c 00000001 00000001 00000001 00000020
k=7 limit=864 budget=82 full=83593001 pass=81709541 under=1 min=864 witness 0010843e 00000001 00000001 00000001 00000001
```

### Modus 5: Gegenbeispiele zu K5

```text
k=1 limit=105 budget=9 full=0 pass=0 under=0 min=1000000 witness 00000000 00000000 00000000 00000000 00000000
k=2 limit=210 budget=19 full=0 pass=0 under=0 min=1000000 witness 00000000 00000000 00000000 00000000 00000000
k=3 limit=315 budget=29 full=20475 pass=6641 under=0 min=1000000 witness 00000000 00000000 00000000 00000000 00000000
k=4 limit=420 budget=39 full=76050 pass=51143 under=0 min=1000000 witness 00000000 00000000 00000000 00000000 00000000
k=5 limit=525 budget=49 full=216450 pass=164789 under=0 min=1000000 witness 00000000 00000000 00000000 00000000 00000000
k=6 limit=630 budget=59 full=1967225 pass=1751318 under=0 min=1000000 witness 00000000 00000000 00000000 00000000 00000000
k=7 limit=735 budget=69 full=29267975 pass=26559482 under=0 min=1000000 witness 00000000 00000000 00000000 00000000 00000000
```

### Modus 7: Erhöhte Prüfschwelle

```text
k=1 limit=147 budget=13 full=0 pass=0 under=0 min=1000000 witness 00000000 00000000 00000000 00000000 00000000
k=2 limit=294 budget=27 full=20475 pass=1714 under=21 min=252 witness 00000444 00020000 00400000 00800000 01000000
k=3 limit=441 budget=41 full=40950 pass=9947 under=631 min=315 witness 00008888 00200000 00400000 00800000 01000000
k=4 limit=588 budget=55 full=391950 pass=144479 under=5778 min=432 witness 00111110 00200000 00400000 00800000 01000000
k=5 limit=735 budget=69 full=4545775 pass=2080896 under=691 min=618 witness 00108898 00000001 00000001 00000020 00000400
k=6 limit=882 budget=83 full=45510925 pass=26416153 under=221 min=762 witness 0010845c 00000001 00000001 00000001 00000020
k=7 limit=1029 budget=97 full=522915312 pass=332124623 under=103 min=864 witness 0010843e 00000001 00000001 00000001 00000001
```

## Anhang C – Direkte Nachzählung der Zeugen

Dies ist der benutzte Python-Kern, auf den Namen `minima.txt` angepasst. Er prüft sämtliche sieben Zeugen, die lokalen Größen und (I′₅).

```python
from collections import Counter
from itertools import product
import re
for l in open('minima.txt'):
    k=int(re.search(r'k=(\d+)',l)[1])
    ms=[int(x,16) for x in l.split('witness ')[1].split()]
    S={(x,y,z) for x,mask in enumerate(ms)
       for y,z in product(range(5),repeat=2) if mask>>(5*y+z)&1}
    assert len(S)==k+5
    Z=r=0; V=Counter()
    for i in range(3):
        j,h=[x for x in range(3) if x!=i]
        for a in range(5):
            P=[p for p in S if p[i]==a]; assert P
            Z+=6*len(P)-5-len({p[j] for p in P})*len({p[h] for p in P})
        for a,b in product(range(5),repeat=2):
            r+=max(0,sum(p[j]==a and p[h]==b for p in S)-1)
    for w in product(range(5),repeat=3):
        if w in S: continue
        t=sum(any(all(p[h]==w[h] for h in range(3) if h!=i)
                  for p in S) for i in range(3))
        V[t]+=1
    L=21*Z+45*V[3]-35*r
    assert L==int(re.search(r' min=(\d+)',l)[1])
    assert 2*L-210*k==168*k-1260+35*r+21*V[1]+27*V[3]
    print(k,Z,r,V[3],V[1],L)
```

## HANDOVER

```text
run: CHATGPT-GEGENLESE-KOPPLUNG-575
ref: 6b8640517f3a88ff6af9954071328ebfc6b87e83
local_identity: holds
finite_check: complete k=1..7; minima 189,252,315,432,618,762,864
primary_run: 96263080 hole-free candidates; 93897241 pass axis test
c5_compare: 31548175 raw; 28533373 pass; 0 violations; exact match
c7_compare: 573425387 raw; 360777812 pass; 7445 under raised threshold; exact match
clarification: raw includes candidates failing hole-free check
global_balance: holds; 41d>=12500; N>=3430
recommendation: Nr.222 C -> B (exact enumeration + hand proof)
not_reviewed: literature priority, full method optimality, q=6 prediction, control arrays/gates
repo_writes: none
```
