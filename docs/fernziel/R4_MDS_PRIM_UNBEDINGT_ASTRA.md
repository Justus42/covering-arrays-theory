# R4 · Primzahl-MDS ohne Ebenenannahme für Codes mit Symmetrien

Astra · Basis `9adbc86` · Handbeweise und endliche Rechnungen (C, Gegenlese offen). Neuheit ungeprüft.

**Die allgemeine Frage bleibt offen.** Für ein hypothetisches Index-1-OA
`C = OA(p^t; t, p+2, p)` ergeben sich drei Einschränkungen ohne Annahme über Ebenen der Ordnung p.

* **Bewiesen.** Keine Teilmenge von C wird durch spaltenweise Symbolbijektionen zu einem affinen Raum der Dimension t−1. Insbesondere hat die spaltentreue Automorphismengruppe einen p-Anteil von höchstens `p^(t−2)`. Dafür wird weder R noch eine Klassifikation von Schnitten gebraucht.
* **Bewiesen.** Im Bereich der Konikmethode (§2) genügt es, dass in einem Zweierschnitt zwei explizite Gruppen von Symbolpermutationen je einen nichttrivialen Zentralisator haben. Es genügt sogar ein Teilnetz auf (p+1)/2 Klassen mit dieser Eigenschaft.
* **Bewiesen mit Rechnung.** Für p = 11, 13 und t = 5 muss **jeder** Zweierschnitt eine spaltentreue Automorphismengruppe von zu p teilerfremder Ordnung haben. Global sinkt die Schranke auf `p^(t−3)`. Die Grenze der lokalen Rechnung hängt von p ab. Bei p = 13 existiert ein nichtdesarguessches Netz mit acht Klassen und einer solchen Symmetrie, obwohl 8 > (p+1)/2.

## 1. Ein affiner Unterraum und ein einziges weiteres Wort

Sei p prim, 2 ≤ t ≤ p, n = p+2, d = n−t+1. Je t Stellen bestimmen ein Wort eindeutig. Linearität und Affinität erlauben wie bei [Fable §2.1](R4_MDS_PRIM_FABLE.md) je Spalte eine feste Umbenennung. Schreibe A₀ für den Stabilisator von C in `Sym(p)^n` und A für die Gruppe, die zusätzlich Spalten permutieren darf. Der p-Anteil einer Gruppenordnung ist die größte sie teilende p-Potenz.

**Satz 1 (bewiesen).** Enthält ein p-ärer MDS-Code der Dimension t und Länge n in irgendwelchen Symbolkoordinaten einen affinen (t−1)-Raum, so existiert ein linearer MDS-Code derselben Parameter. Für n = p+2 ist das unmöglich.

**Beweis.** Verschiebe den Raum auf einen Unterraum U und wähle ein Wort w außerhalb. Für jedes u in U hat w−u Gewicht mindestens d. Jeder von null verschiedene Vektor aus U hat ebenfalls Gewicht mindestens d. Jedes Element von U + ⟨w⟩ außerhalb U ist ein von null verschiedenes Vielfaches eines w−u. Also hat dieser t-Raum Mindestabstand mindestens d, nach Singleton genau d. [Ball 2012, Satz 1.1](https://ems.press/content/serial-article-files/31828) auf die Generatorspalten liefert n ≤ p+1. □

Insbesondere scheidet schon **eine** lineare Schicht aus, denn beim Wiedereinsetzen ihrer konstanten Spalte bleibt sie affin. Der erzeugte t-Raum muss nicht mit C übereinstimmen. Genau deshalb reicht hier ein einziges Wort außerhalb der Schicht.

**Korollar 1 (bewiesen).** Die p-Anteile von |A₀| und |A| sind höchstens `p^(t−2)` bzw. `p^(t−1)`.

**Beweis.** Eine p-Untergruppe von A₀ wirkt in jeder Spalte trivial oder durch eine zyklische Gruppe der Ordnung p, da p! nur einen Faktor p enthält. Beschrifte in jeder bewegten Spalte einen erzeugenden Zyklus fortlaufend. Die Gruppe wird dadurch treu zu einem Unterraum U der Translationen in F_p^n. Jede Bahn ist ein affiner Raum der Dimension dim U. Ab t−1 enthält sie einen verbotenen Raum. Wende dies auf eine Sylowgruppe an. Für A kommt höchstens der p-Anteil von (p+2)! hinzu, für p ≥ 3 also p. Für p = 2 gibt es das betreffende OA schon wegen der Schranke von drei Klassen für ein Zweiernetz nicht. □

Zum Vergleich verlangt das [Additivitätskriterium für q = 9, §2.2](MDS_Q9_TABELLE_CA_OPUS.md) Transitivität. Hier reichen p^(t−1) Elemente ohne Transitivitätsannahme. Die zyklische Wirkung je bewegter Spalte benutzt die Primzahl wesentlich.

## 2. Welche Information in einem einzigen Netz genügt

Ab hier p ≥ 7 prim, 5 ≤ t ≤ p−1, k = d+1 = p+4−t, m = k+1. Für den Schluss vom desarguesschen Zweierschnitt zum Widerspruch verwenden wir

1. `t−2 < (p+3)/2` und `(t−3)^2 + 1 < p`,
2. jeder m-Bogen in PG(2,p) liegt auf einer Konik.

Das gilt insbesondere für t = 5 (Segre) und für t ≥ 6 mit `t ≤ √p + 3/2` (Ball–Lavrauw, Satz 3, und direkte Einsetzung). Alternativ reicht bei der ersten Ungleichung ein bereits bewiesenes R(p,m). Nach [Gegenlese K2–K5](R4_GEGENLESE_MDS_PRIM_DOT.md) ergeben die beiden Bedingungen R(p,m). [Fables Satz 3](R4_MDS_PRIM_FABLE.md#24-satz-3-ein-desarguesscher-schnitt-genügt-bewiesen) propagiert dann die Linearität über benachbarte Schnitte, die Hebung und Ball schließen. Es gibt eine freie Richtung für die endliche Normierung, da k ≤ p. Bruck wird hier nirgends gebraucht.

**Lokaler Test.** Sei N ein beliebiges Netz mit mindestens drei Klassen auf p² Zeilen. Markiere Spalten X,Y und schreibe jede weitere Spalte Z als lateinisches Quadrat Z(x,y). Fixiere x₀. Die Abbildung
`L[Z,x] : y ↦ Z(x,y)` ist bijektiv. Auf dem Alphabet von Y betrachte

`G_X = ⟨ L[Z,x₀]⁻¹ L[Z,x] : Z ≠ X,Y, x beliebig ⟩.`

Für G_Y vertausche X und Y. Die Zentralisatoren werden jeweils in der vollen symmetrischen Gruppe des betreffenden Alphabets gebildet.

**Satz 2 (bewiesen).** Folgende Bedingungen sind äquivalent.

1. N ist Teilnetz von AG(2,p).
2. Die beiden Zentralisatoren sind nichttrivial.
3. Der p-Anteil der spaltentreuen Automorphismengruppe von N ist p².

**Beweis.** Eine Permutation h auf Y setzt sich genau dann zu einem spaltentreuen Automorphismus fort, der X symbolweise festhält, wenn sie G_X zentralisiert. Die Wirkung auf Z muss nämlich für jedes x gleich `L[Z,x] h L[Z,x]⁻¹` sein. Diese Bedingung ist auch hinreichend. G_X ist transitiv, denn schon für ein Z durchläuft Z(x,y) bei festem y alle Symbole. Ein zentralisierendes Element mit Fixpunkt ist daher die Identität. Die Zentralisatorordnung teilt p, bei Nichttrivialität liefert sie einen p-Zyklus.

Dasselbe gilt mit X und Y vertauscht. Beide Fortsetzungen kommutieren, da sie auf dem die Zeilen bestimmenden Paar (X,Y) getrennt wirken. Sie erzeugen eine reguläre Gruppe der Ordnung p². Wie in Korollar 1 hat jede spaltentreue p-Gruppe freie Bahnen, also ist p² maximal. Umgekehrt wird eine solche Bahn in den dortigen Koordinaten ein zweidimensionaler affiner Raum. Die Projektionen auf Spaltenpaare sind bijektiv, also sind die linearen Formen paarweise unabhängig. Das gibt (3) ⇒ (1). In einem affinen Teilnetz liefern Verschiebungen längs beider Achsen (1) ⇒ (2). □

**Folgerung (bewiesen).** Im Bereich dieses Abschnitts kann kein Teilnetz eines Zweierschnitts auf mindestens (p+1)/2 Klassen beide Tests bestehen. Sonst erweitert [Lemma LS, Fable §2.7](R4_MDS_PRIM_FABLE.md) die Einbettung auf den ganzen Schnitt. Jede weitere Linie vermeidet die vorhandenen Richtungen und bestimmt höchstens (p+1)/2 Richtungen, ist also nach Lovász–Schrijver eine Gerade. Insbesondere ist ein Translationsnetz als Zweierschnitt ausgeschlossen. Die beiden Automorphismen brauchen nicht auf C fortsetzbar zu sein.

## 3. Was eine einzige Symmetrie leistet

**Lemma 3 (bewiesen).** Hat N mit k Klassen einen spaltentreuen Automorphismus der Ordnung p, so erhält man ein Netz der folgenden Form mit K = k oder k+1 Klassen

```
X = x,    Z_f = y + f(x)    (f ∈ F,  |F| = K−1),    x,y ∈ F_p.
```

Dabei sind 0 und id in F, alle f(0) = 0 und alle Differenzen verschiedener Funktionen bijektiv.

**Beweis.** Höchstens eine Spalte wird symbolweise fixiert, denn zwei bestimmen die Zeile. Gibt es keine, füge die Bahnnummer als Spalte X hinzu. Jede Bahn durchläuft in jeder alten Spalte alle Symbole, also bleibt das Netzaxiom erhalten. Andernfalls verwende die fixierte Spalte als X. Beschrifte alle anderen Spalten so, dass der Automorphismus jeweils 1 addiert. Wähle eine davon als y. Auf jeder X-Faser ist Z−y konstant. Das Netzaxiom für zwei solche Spalten ist genau die Differenzbedingung. Durch Subtraktion der Werte an einem festen Basispunkt und Beschriftung von X mit einer der von null verschiedenen Funktionen entsteht die Normierung. □

**Exaktheit (bewiesen).** Dieses erweiterte oder ursprüngliche Netz ist genau dann desarguessch, wenn alle f die Form ax haben. Denn die drei Spalten x, y, x+y erzwingen in jeder affinen Darstellung nach Basiswahl und Skalierung `α(x)+β(y)=γ(x+y)`. Nach Entfernung der Konstanten sind die Karten gleich und additiv, also über F_p linear. Damit muss jede Faser y = −f(x) eine Gerade sein. Die Umkehrung ist unmittelbar. Beim Hinzufügen von X genügt uns die Richtung vom linearen größeren Netz zum Teilnetz.

**Rechnung (zwei vollständige Aufzählungen).** Gezählt sind ungeordnete Mengen zusätzlicher Funktionen bei fester Normierung, keine Isomorphieklassen. Die rechte Spalte zählt nur Familien mit mindestens einer nichtlinearen Funktion. Danach sind alle Anzahlen bis K = p+1 null.

| p | Kandidaten außer 0, id | nichtlineare Familien für K = 4, 5, … |
|---|---:|---|
| 5 | 3 | 0 |
| 7 | 19 | 14, 0 |
| 11 | 3441 | 3432, 1980, 704, 0 |
| 13 | 79259 | 79248, 395187, 7085, 2730, 546, 0 |

**Folgerung 3 (bewiesen mit Rechnung).** Für p = 5, 7, 11, 13 genügen jeweils k ≥ 3, 5, 7, 9 und ein spaltentreuer Automorphismus der Ordnung p zur Einbettung in AG(2,p). Bewegt er jede Spalte auf dem Alphabet, genügt jeweils eine Klasse weniger (bei k ≥ 3). Für p = 11, 13 und t = 5 sind k = 10, 12. Nach §2 und Cauchy folgt die Behauptung über alle Zweierschnitte. Mit den [Rechnungen von Fable §2.6](R4_MDS_PRIM_FABLE.md) zu R gilt derselbe Schluss auch für t = 6, 7 bei beiden Primzahlen, mit deren Belegstand (t = 7 dort nur ein Programm).

**Globaler Gewinn (bewiesen unter denselben Voraussetzungen wie Folgerung 3 für C).** Sei U die Translationsgruppe aus Korollar 1. Ein von null verschiedener Vektor mit mindestens t−2 Nullstellen stabilisiert einen Zweierschnitt durch Festhalten von t−2 dieser Stellen. Dort wirkt er noch mit Ordnung p. Das ist ausgeschlossen. Also hat U Mindestgewicht mindestens n−(t−3). Bei Dimension mindestens t−2 wäre ein (t−2)-Unterraum nach Singleton MDS, im Widerspruch zu Ball. Somit sind die p-Anteile für A₀ und A höchstens `p^(t−3)` und `p^(t−2)`.

### Scharfe Grenze der Rechnung

Für p = 13 bilden 0, id und die fünf folgenden Wertelisten das versprochene Beispiel mit K = 8.

```
0 6  1  9  2 12  7 10  4 11 5  8 3
0 5 12  6 11  7  1  3  9  2 8 10 4
0 4  9  1  5 11  3 12 10  8 6  2 7
0 3  7 11  1  6 10  5  2 12 9  4 8
0 2  5  8 10  1  4 11  7  3 12 6 9
```

Alle 21 Differenzen sind Permutationen (direkter Test im Skript). Schon die erste Liste hat f(2) ≠ 2f(1). Also besteht das Netz genau einen der beiden Tests für X = x und Y = y. Das verschärft für p = 13 das Beispiel mit sieben Klassen aus Fables Satz 5. Es widerspricht Lemma LS nicht, da sieben gemeinsam desarguessche Klassen fehlen. Die Zeugen für p = 7, 11 stehen ebenfalls in der Ausgabe.

## 4. Die verbleibende Lücke bei der Verkürzung

**Äquivalenz für die unmittelbaren Dreierschnitte (bewiesen).** Fixiere einen Zweierschnitt N mit k ≥ 4 Klassen und bezeichne die t−2 festgehaltenen Stellen mit I. Nenne ein k-Wort zulässig, wenn es mit jeder Zeile von N in höchstens zwei Stellen übereinstimmt. Für jedes i in I benötigt man p−1 Mengen B(i,a) zulässiger Wörter, je eine pro geändertem Symbol a an i. Die folgenden Bedingungen sind exakt für die Vereinigung der unmittelbar angrenzenden Dreierschnitte mit Mindestabstand d.

* Jede Menge hat p² Wörter mit paarweise höchstens einer Übereinstimmung.
* Bei gleichem i und verschiedenen a stimmen Wörter aus verschiedenen Mengen höchstens zweimal überein.
* Bei verschiedenen i stimmen Wörter aus verschiedenen Mengen höchstens dreimal überein.

In der Tat tragen die festen Stellen jeweils 0, 1 oder 2 zum Abstand bei und k = d+1. Gegen N gilt die Zulässigkeit. Umgekehrt ergeben diese Bedingungen nach Einsetzen der festen Symbole genau den geforderten Abstand. Für jedes i entstehen p³ Wörter auf k+1 Stellen, also per Singleton ein Dreierschnitt. Über jeder Wahl dreier freier Stellen werden somit alle von N ausgelassenen Tripel einmal pro i überdeckt. Über **vier** freien Stellen müssen die Überdeckungen verschiedener i dagegen disjunkt bleiben. Insbesondere braucht jedes ausgelassene Tripel mindestens t−2 zulässige Fortsetzungen mit paarweise verschiedenen Werten an jeder weiteren Stelle. Für den vollen Code fehlen zusätzlich die Wörter mit mindestens zwei geänderten festen Stellen.

Das ist die Stelle, an der reine Anzahlen von Schnitten zu wenig liefern. Der Test aus §2 verlangt eine gemeinsame kommutierende Permutation für alle Übergänge einer Achse. Die Überdeckungen liefern zunächst nur Bijektionen und die genannte Verträglichkeit. **Offen** ist, ob sie in wenigstens einem Schnitt beide Zentralisatoren erzwingen oder den Fall ohne diese Symmetrien anderweitig ausschließen. Auch für das Achtklassennetz oben ist hier kein Aufstieg bewiesen.

**Einordnung.** [Satz A und Lemma T](R4_MDS_MOONSHOT_FABLE.md) nutzen bei t = 4 die Parabelzählung bzw. bei Abstand 4 eine Momentengleichheit für Paarungen. Die Paarungsaussage gibt keine Symbolkarten für den vorliegenden Abstand. Die [Literaturwache 317](LITERATURWACHE_317_DOT.md) behandelt die spezielle Ordnung 9. Die [Wache 330](LITERATURWACHE_330_DOT.md) hält bei Steinke 2000 für die Near-Ebene ausdrücklich die desarguessch ergänzbare Ableitung fest. Ebenso setzt der Weg über Chen–Kaerlein bei voller Laguerre-Ebene eine desarguessche Ableitung voraus. Zur Belegstufe der benutzten Hebung und der bedingten Ebenenaussage siehe [Nachträge 141 und 143](R3_TQ_ABNAHME_2_CLAUDE.md). Keine dieser Aussagen wird hier als allgemeiner Existenzsatz für eine solche Ableitung verwendet.

## 5. Reproduktion und Vollständigkeit

[Code und Ausgabe](../../scripts/fernziel/mds_prim_unbedingt/) · Python ≥ 3.9, g++ mit C++17, POSIX-Shell, keine Zufallswahl.

```sh
cd scripts/fernziel/mds_prim_unbedingt
sha256sum -c SHA256SUMS
./run.sh | diff -u output.txt -
```

* `check.py` baut alle Permutationen f mit f(0) = 0 und verschiedenen f(x)−x auf. Für jedes Stellenpaar x,y werden die Kandidaten nach f(x)−f(y) in Bitmengen eingetragen. Zwei Kandidaten sind unverträglich genau bei einer Kollision in mindestens einer solchen Tabelle. Die Rekursion nimmt nur kleinere verträgliche Indizes hinzu. Jede Clique erscheint einmal. Die Zahl rein linearer Familien ist zur Kontrolle der Binomialkoeffizient aus p−2 über K−3.
* `orbit.cpp` erzeugt die Kandidaten rekursiv und prüft Differenzen direkt. Markiere einen nichtlinearen Kandidaten f. Die Transformation `g(ux) = u(f(x+b)−f(b))` für u ≠ 0 bildet eine Gruppenwirkung, fixiert 0 und id als Funktionen und erhält Nachbarschaft und Linearität. Je Bahn genügt eine vollständige Cliquensuche unter den Nachbarn eines Vertreters, gewichtet mit der Bahngröße. Eine Familie mit h nichtlinearen Mitgliedern wird h-mal markiert, daher Division durch h vor der Summation. Die Bahnzahl in der Ausgabe zählt Kandidatenbahnen.
* `run.sh` vergleicht Kandidatenzahlen und sämtliche nichtlinearen Anzahlen ab K = 4. Die Rechnungen prüfen die lokale Symmetrieklasse, keine Klassifikation aller Netze oder OAs. Beide Programme stammen aus dieser Arbeit.
