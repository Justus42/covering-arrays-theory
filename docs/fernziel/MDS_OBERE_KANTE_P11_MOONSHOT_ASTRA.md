# Obere MDS-Kante bei 11 · Gemeinsame Fourierprodukte und ungerade Kreise

**Der $(13,11^9,5)_{11}$-Code bleibt offen.** Im Halbkreuzproblem fällt Anker 3 über dem ungeraden Raum bei Rang 7 vollständig. Bei Rang 8 lassen sich in **allen 99 deckenden Räumen** aus Opus’ Stichprobe Paare und Dreiecke ausschließen, obwohl jedes beteiligte Paar alle 550 Einzeltests besteht. Damit gibt es einen Einstieg in Rang 8. Ein Ausschluss ganzer Rang-8-Räume fehlt.

28.12.2026 · ASTRA · Basis `c15398c` · [Prüfer und Referenz](../../scripts/fernziel/mds_obere_kante_p11_moonshot_astra/) · Gegenlese ausstehend.

| Aussage | Belegart | Reichweite |
|---|---|---|
| Gemeinsames homogenes Gleichungssystem je Summenziel, Regel für feste Paare und Bipartitheit | H, §§1–2 | beliebiger Rang bei 11 |
| Anker 3 fällt in 16 207 Räumen direkt und in 19 nach einer weiteren Paarprüfung | H + R, §3 | alle 16 226 Siebenerräume über $U_{\rm odd}(3)$, ohne Minimalitätsannahme an den Anker |
| In 312 von 319 Hyperebenentypen ist mindestens ein Paar trotz Einzeldeckung unmöglich | H + R, §4 | Existenz von Paarverboten, Suche nach Zeugen begrenzt |
| 99/99 deckende Beispiele mit Paarverbot und je einem verbotenen Dreieck aus anderen Paaren | L + R, §4 | `dichte 3 8 100 3` aus [Opus §5](MDS_OBERE_KANTE_P11_RANG7_OPUS.md) |

H bedeutet Handbeweis, R exakte endliche Rechnung mit einem Prüfer, L übernommener Eingang. Die Zuordnung „deckend für Anker 3“ stammt von Opus. Die neuen Verbote werden auf den veröffentlichten Normalen nachgerechnet. Sie betreffen bei Rang 8 **andere Paare** als das vorgegebene Ankerpaar.

## 1. Ein Produkt für alle 55 Richtungen (H)

In der Notation von [Astra §§1–3](MDS_OBERE_KANTE_P11_ASTRA.md) sei $f$ der Indikator eines additiven Komplements von $\{e_j-e_0\}$ in $H=\{x\in\mathbb F_{11}^{11}:\sum x_i=0\}$. Die Frequenzen sind Formen modulo Konstanten, mit Eintrag null an Stelle 0 dargestellt. Schreibe $c_x=\widehat f(x)$ für die mittelwertnormierten Koeffizienten. Aus der Kachelung folgt für jede aktive Nichtnullfrequenz $x$ die Gleichung $\sum_j\zeta^{x_j}=0$ mit $\zeta=\exp(2\pi i/11)$. Das Kreisteilungspolynom macht $x$ zur Permutation. Galois-Konjugation erhält Aktivität unter jeder Nichtnullskalierung. Insbesondere liegen die aktiven Strahlen in

$$W=\{x:\textstyle\sum x_i=0\}/\langle\mathbf1\rangle,\qquad \dim W=9.$$

Das Skalarprodukt induziert auf $W$ eine nichtausgeartete Form, da der Radikal vor dem Quotientieren genau die Konstanten sind. Jede Permutation ist isotrop, denn die Summe der Quadrate verschwindet modulo 11. Sei $U\le W$ ein Oberraum des aktiven Spanns. Sein Permutationsbestand enthält hier **alle** Skalierungen.

Wähle $w\in U$ mit $w\cdot w\ne0$. Das gilt für $w=a+tb$ bei nichtorthogonalen Permutationen und $t\ne0$, weil $w^2=2t(a\cdot b)$. Für jede ungeordnete Zerlegung $P=\{x,y\}$ von $w$ in zwei Permutationen aus $U$ setze $z_P=c_xc_y$. Es gibt weder Diagonalen noch einen Summanden null. Für $D=e_i-e_j$, $i>j$, und $d=0,\ldots,5$ definiere

$$M_{(D,d),P}=[\,|(x-y)(D)|_{11}=d\,],\qquad |r|_{11}=\min(r,11-r)$$

mit kleinstem nichtnegativen Rest $r$. Dann gilt **$Mz=0$ über $\mathbb C$**.

Für jedes $k\ne0$ ist $f(u)f(u+kD)=0$, weil jede Gerade parallel zu $D$ genau einen Treffer hat. Das folgt durch Summation der Fourierentwicklung, da jede aktive Nichtnullfrequenz auf $D$ nicht verschwindet und $c_0=1/11$. Bei $k=0$ ist das Produkt $f$, dessen Koeffizient bei $w$ ebenfalls verschwindet. Daher für alle elf $k$

$$0=\sum_{x+y=w}c_xc_y\zeta^{k y(D)}.$$

Fourierinversion in $k$ trennt nach $y(D)$. Bei festem $w(D)$ bestimmt die absolute Differenz das ungeordnete Wertepaar. Für $d=0$ kommt überall derselbe Faktor zwei vor, sonst je eine Orientierung pro Wert. Das ergibt genau die behaupteten Zeilensummen. ∎

**Konsequenz.** Ist die Spalte eines Paars außerhalb des Spanns aller anderen, verschwindet sein Produkt. Dieselbe Aussage gilt nach Entfernen bereits unmöglicher Produkte. Eine Zeile mit nur einer Eins ist der einfachste Fall. Für $w=a+tb$ und jeden der 55 Vergleiche prüft die Einzeldeckung, ob eine weitere Spalte dieselbe Eins hat. Wenn $w(D)=0$, ist dies die Differenzbedingung, sonst die gewichtete Summenbedingung nach Normierung. Das zweite Paar liefert auch die projektive Summendeckung, da auf zwei gegebenen Strahlen die Zerlegung von $w$ eindeutig ist. Wir vergleichen mit den **ersten** Einzeltests D, G, S auf dem vollen Paarsystem. Über deren iterierten Fixpunkt folgt daraus nichts.

## 2. Die Wirkung einer Transposition (H)

Sei $s$ eine Stellenvertauschung, die $U$ und $w$ erhält. Sie permutiert die Spalten und die Zeilen von $M$. Bilde pro Bahn einen Vektor $M_P+M_{sP}$, bei einer festen Spalte also $2M_P$. Haben diese Vektoren vollen Spaltenrang, gilt

$$z_{sP}=-z_P.$$

Denn aus $Mz=0$ folgt auch $M(sz)=0$. Der invariante Vektor $z+sz$ im Kern muss nach der Rangbedingung null sein. **Eine Symmetrie des Komplements wird nirgends angenommen.** Insbesondere ist das Paar $\{x,sx\}$ unmöglich, sobald der Test bei $w=x+sx$ gelingt.

Für $s=(i\ j)$ normiere die Permutationsstrahlen an $D=e_i-e_j$ auf denselben Nichtnullwert. Verbinde $x,v$, falls $w=x-v$ nichtisotrop ist und der obige Rangtest gelingt. Hier ist $sw=w$. Der von den aktiven Ecken induzierte Graph ist bipartit. Denn auf einer aktiven Kante folgt aus $P=\{x,-v\}$ und der Realität von $f$

$$R_x\overline{R_v}=-1,\qquad R_x=c_{sx}/c_x.$$

Beide Quotienten sind definiert und ungleich null. Beim Gang über eine Kante wird $R$ durch $-1/\overline R$ ersetzt. Diese Involution hat keinen Fixpunkt. Jeder ungerade Kreis ist daher verboten. ∎

## 3. Rang 7 über dem ungeraden Raum (H + R)

Für Anker 3 nehmen wir $a_i=i$ und $b=(0,1,2,3,4,5,6,8,7,10,9)$. Beide liegen im Fünferraum $U_{\rm odd}(3)$ mit $x_{3+i}+x_{3-i}=2x_3$. Alle Indizes sind modulo 11 zu lesen. Sein Orthogonalraum besteht aus geraden Vektoren $h_{3+i}=h_{3-i}$ mit Summe null modulo Konstanten. Sie annihilieren den Fünferraum durch Paarung und haben Dimension vier. Setze das fünfte Paar durch Konstantenwahl auf null. Die ersten vier Paarwerte sind frei und bestimmen den Mitteleintrag.

Jeder Siebenerraum darüber ist genau $\langle h,g\rangle^\perp$ für einen Zweierraum in diesen vier Koordinaten. `rank7` nimmt zwei projektiv normierte Zeilen in reduzierter Zeilenstufenform. Es entstehen $(11^4-1)(11^4-11)/((11^2-1)(11^2-11))=16\,226$ Räume. Damit sind auch die fünf bei Opus offenen Bahnvertreter mit 5760 Strahlen erfasst.

* Für $t=3,4,5,9,7,8,2,6,1$ werden die Zerlegungen von $a+tb$ einmal im ganzen $W$ gebildet und auf den jeweiligen Raum eingeschränkt. In 16 207 Fällen trennt eine Matrix die Ankerspalte ab.
* In den restlichen 19 Fällen nehmen wir $a,b$ aktiv an. Eine andere Spalte $\{x,y\}$ kann nur beitragen, wenn auch $x,y$ aktiv sind. Für jedes nichtorthogonale Paar aus $\{a,x\},\{a,y\},\{b,x\},\{b,y\},\{x,y\}$ darf man §1 mit allen zehn Gewichten neu anwenden. Ein einziger Ausschluss streicht die Spalte. Danach gelingt die Trennung in allen 19 Fällen. `second` testet zuerst Spalten aus dünn besetzten Ankerzeilen.

**Rangzertifikat.** `kill` stellt die fragliche Spalte zuletzt und eliminiert modulo 251. Ein neuer Pivot allein würde bei vorherigen Abhängigkeiten nicht genügen. Für jede abhängige Vorgängerspalte wird deshalb die mitgeführte Relation nach Multiplikation mit einem Faktor 1 bis 8 zentriert gehoben und ihre Summe in allen 330 Zeilen ganzzahlig geprüft. Der Koeffizient der jeweils jüngsten Spalte ist der Faktor, also ungleich null. Damit stimmen Vorgängerrang über den rationalen Zahlen und modularer Rang überein. Ein letzter Pivot beweist den Rangzuwachs auch über $\mathbb C$. Bei fehlender Hebung oder mehr als 220 Spalten meldet der Test keinen Ausschluss. Für volle Unabhängigkeit der Bahnsummen in §2 reicht direkt der modulare Rang.

## 4. Rang 8 (R, Klassifikation H)

Jede Hyperebene ist $h^\perp$ für eine nichtkonstante Normale der Summe null. Bis auf Stellenpermutation genügen sortierte Multimengen modulo $h\mapsto ah+b\mathbf1$, $a\ne0$. `prepare.py` nimmt das lexikographische Minimum, das stets mit null beginnt. Das gibt 319 Typen.

Mit $s=(5\ 7)$ und $a_i=i$ sucht `rank8` pro Typ die ersten höchstens 300 verschiedenen Anordnungen mit $h_5=h_7$ und $h\cdot a=0$. Das Paar $a,sa$ liegt dann im Raum. Bei $w=a+sa$ prüft das Programm bis zu 110 Bahnsummen auf Unabhängigkeit. Für einen Treffer verlangt es außerdem komplette Einzeldeckung aus §1. Die Referenz nennt Typ, umgeordnete Normale, Bahnzahl und Zahl fester Spalten. Eine Zeile mit Minus gibt die Zahl versuchter Anordnungen an. Ziffer A bedeutet 10.

**312 Treffer.** Ohne Treffer bleiben `0000000001A`, `00000000119`, `00000000128`, `000000011AA`, `0000000129A`, `0000000138A`, `0123456789A`. Der erste Typ erlaubt überhaupt keine Permutationsfrequenz, der letzte keine zwei gleichen Einträge der Normalen. Bei den übrigen fünf gibt diese Rechnung keine Entscheidung über das Paarverbot.

Die 99 deckenden Stichproben von Opus verteilen sich auf 72 getroffene Typen. Die Datei `triangles.txt` enthält zusätzlich je Stichprobenindex eine Stellenanordnung von $h$ und drei an $e_5-e_7$ gleich normierte Permutationen. Gefunden durch Wahl einer Kante bei $w=a+3b$ aus §3 mit $h_5=h_7$ und Probieren einer dritten Ecke. Der Prüfer verwendet nur die Zeugen, vergleicht die Multimengen mit Opus’ Ausgabe und erzeugt alle Zerlegungen durch Permutationen mit Eintrag null an Stelle 0 neu. Alle 297 Kanten bestehen den Bahntest, alle 297 Paare die 550 Einzeltests. Keines der Paare ist projektiv durch eine Stellenvertauschung verbunden. Damit liefert §2 zusätzlich Dreiecksverbote. Ob die einzelnen Kanten auf anderem Weg schon als Paare ausgeschlossen sind, bleibt offen.

## 5. Hürde und Reproduktion

Für einen Rang-8-Ausschluss müsste man zeigen, dass **jede** aufspannende aktive Auswahl in einer Hyperebene ein verbotenes Paar oder einen ungeraden Kreis enthält, oder weitere Regeln ergänzen. Das Vorhandensein solcher Konfigurationen im Permutationsbestand genügt dafür nicht. In Rang 7 fehlen insbesondere Räume ohne den ungeraden Unterraum und andere Anker. Im vollen Rang 9 fehlt die Ausdünnung der Zerlegungen durch $h$. Außerdem setzt die Anwendung auf die doppelte Punktierung die [gruppenaffine Hülle](MDS_OBERE_KANTE_P11_ASTRA.md) voraus. Für den allgemeinen Zielcode fehlen sowohl Konstruktion als auch Ausschluss.

```bash
cd scripts/fernziel/mds_obere_kante_p11_moonshot_astra
sha256sum -c SHA256SUMS
bash run_all.sh
```

C++17 und Python 3 mit Standardbibliotheken. Der Lauf liest zusätzlich die vorhandene `../mds_obere_kante_p11_rang7/ausgabe.txt`. Ein Thread, Xeon Platinum 8573C, etwa 39 Sekunden einschließlich Übersetzung. Die Reproduktion prüft die feste Zeugenliste und vergleicht die gesamte Ausgabe. Lauf-ID MDS-P11-MOONSHOT-ASTRA, Theorie außerhalb der CA-Stufen.
