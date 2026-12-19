Außerhalb der Stufen, ungeprüft, kein Status.

# Blinde Ecken III: Würfelweise Deduplizierung und die exakte Punktbilanz

19. Dezember 2026. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Eingänge: [K5](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KOPPLUNG_575_OPUS.md), [K6](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KOPPLUNG_686_OPUS.md), [enum686.c](https://github.com/Justus42/covering-arrays-theory/blob/main/scripts/fernziel/kopplung686/enum686.c), Git-Blob 0ef6f6b5dd032bf1ed3ada817a96cf3943a0d926. Die beigefügte Gegenlese gibt den Anlass zur Deduplizierung; sie ist keine unabhängige Ausführung der Programme.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| CAN(5,7,5) ≥ 3459 statt 3447 | hergeleitet, vollständige lokale Restprüfung | unabhängige Reproduktion |
| CAN(6,8,6) ≥ 50191 statt 50164 | hergeleitet und durch sichere Restprüfung bestätigt | unabhängige Reproduktion |
| Exakte globale Punktbilanz für alle q | hergeleitet | Verteilung im kritischen Fenster kontrollieren |

## 1. Was die Deduplizierung genau zählt

**Hergeleitet.** Eine gute Fläche ist eine partielle Permutation mit 2 bis q−1 Zeilen. Markiert werden die Kreuzungen nicht benutzter Werte. Für den Würfel C zählt A_C je markierter Flächeninzidenz den Fall, dass die innerhalb C senkrechte Achse belegt ist. I_C zählt die verbliebenen lokal unbedienten Punkte **je Punkt nur einmal**, auch wenn mehrere der drei Flächen durch ihn blind sind. Es gilt weiterhin A_C≤V₁(C).

Fixiere einen Außenpunkt w mit t(w) global belegten Achsen. Der Graph G_w auf seinen n−t(w) unbelegten Achsen (n=q+2) hat eine Kante, wenn die zugehörige Zweierfläche w als blind markiert. Schreib e_w für die Zahl der Kanten und F_w für die Zahl der Dreiermengen in diesem Graphen, die mindestens eine Kante enthalten. Die beiden globalen Summen sind exakt

    Σ_C I_C = Σ_w F_w,          Σ_C A_C = Σ_w t(w)e_w.

Denn ein lokaler unbedienter Punkt lebt genau in einem Dreischnitt aus drei unbelegten Achsen, und jede blind markierende Zweierfläche ist pro belegter senkrechter Achse bedient. Insbesondere

    Σ_C[I_C−(q−1)A_C] ≤ C(n,3)H₀ − q Σ_{w:t(w)≥2}(t(w)−1)e_w.

Hier wurden bei t≥1 nur F_w≤(q−t)e_w und bei t=0 nur F_w≤C(n,3) benutzt. Für t=1 kann man die Überlappungsdifferenz (q−1)e_w−F_w zusätzlich behalten. Sind d_v die Graphgrade, gilt (q−t)e_w−F_w ≥ (2/3) Σ_v C(d_v,2), weil ein Dreieck mit b Kanten b−1 zusätzliche Zählungen hat, wenn b≥1. So kann man nicht nur völlig isolierte Punkte, sondern auch Mehrfachmarkierungen an bereits anderweitig erreichten Punkten belasten.

**Grenze.** Ein einzelner isolierter Punkt kann ohne globale Näherungsannahmen wirklich alle C(n,2) Kanten tragen. Um den Ursprung herum setze für jedes Achsenpaar zwei Zeilen, die auf diesem Paar die Werte (1,1) oder (2,2) haben und sonst null sind. Seine Achsen bleiben leer, und jede Zweierfläche durch ihn ist eine blinde Zweierfläche. Der lokale Stern lässt sich sogar so ergänzen, dass alle Dreischnitte durch den Ursprung mit nur q+3 Zeilen lochfrei sind: auf jedem Dreier die gleichwertigen Zeilen (s,s,s), s=3,…,q−1, ergänzen. Das ist kein kleines globales Covering Array und kein Gegenbeispiel zu Lemma Z. Es widerlegt eine punktweise Mehrfachschranke nur aus lokalen Deckungspflichten samt einer konstanten Überschussgrenze pro Würfel.

## 2. Die lokale Rechnung bei q=5

**Übernommen.** S = 84k−630 +(35/2)r +(21/2)V₁ +(27/2)T ist der bisherige K5-Überschuss. Ziel:

    I−4A + (3/5) S ≥ (19/3) k.

Für k=0 ist alles null. Ab k=9 folgt das unmittelbar aus (3/5)S−4A≥(3/5)(84k−630). Für die kleinen k wurden zwei Abschätzungen kombiniert:
(a) I≥0 und A≤M(k), wobei M(k) dreimal das Maximum von Σ_{s∈Part, 2≤s≤q−1} min((q−s)²,q+k−s) über die positiven q-Teilungen von q+k ist;
(b) I−4A+(3/5)S≥(3/5−8/21)S+32k−240.
Eine Ausnahme muss unter beiden ganzzahligen Schwellen liegen.

| k | größtes zu prüfendes S | Anzahl unter der Schwelle | min. 15(I−4A)+9S−95k |
|---:|---:|---:|---:|
| 1 |90|104|136|
| 2 |221|1757|68|
| 3 |391|59178|0|
| 4 |602|993329|268|
| 5 |509|8087170|80|
| 6 |392|619262|312|
| 7 |275|26|220|
| 8 |158|0|–|

Die sieben ausgegebenen K5-Gleichheitsfälle in der Symmetriereduktion von enum686 haben I=27 und A=2. Die frühere Implementierung gibt acht aus; das ist keine globale Orbitzählung.

**Global.** Aus (19/3)·35d ≤ 35H₀ +(3/5)ΣS und 41d−12500 ≥ H₀+ΣS/105 folgt \(d\ge\lceil337500/1012\rceil=334\). Damit N≥3459. Die Deduplizierung ist notwendig: der Koeffizient 35 statt 105 erlaubt es erst, den rechnerisch kleineren lokalen Slack-Multiplikator auszunutzen.

## 3. Die lokale Rechnung bei q=6

**Hergeleitet und gerechnet.** Hier trägt der nachgewiesene Preis \(I-5A+(9/10)S\ge(27/2)k\). Aus K6 gilt \(S=126k-1260+36r+14V_1+21T\). Für k=0 ist der Preis null. Für k=1 gilt A≤15 und S≥168. Für k=2,3 reichen bereits die vollständigen Restprüfungen für den strengeren Multiplikator 3/5: bis S=344 bzw. 592 gab es 7.909 bzw. 456.053 Fälle und keine Verletzung; darüber genügt die Partitionsschranke A≤36 bzw. 63. Für k=9 reicht die alte Reserve 327; ab k=12 ist (9/10)(126k−1260)≥(27/2)k. Außerhalb der verbleibenden Schwellen genügt \(I-5A+(9/10)S\ge(9/10-5/14)S+45k-450\).

| k | größtes zu prüfendes S | verbleibende ausgegebene Fälle | min. 10(I−5A)+9S−135k |
|---:|---:|---:|---:|
| 4 |596|415735|0|
| 5 |538|123782|440|
| 6 |480|603|1398|
| 7 |422|0|–|
| 8 |364|0|–|
| 10 |248|0|–|
| 11 |190|0|–|

Hier nutzt der Lauf zusätzlich eine **zielgerichtete sichere Restkostenabschätzung**. Für einen teilweise gefüllten Würfel seien pro yz-Zelle l₀,l₁,l₂ die Zahlen leerer Punkte in bereits festgelegten x-Ebenen, die dort null, eine bzw. zwei belegte Ebenenachsen haben. Zusätzlich sei b die Zahl in l₀, die zu einer guten festen x-Ebene gehören. Ist die yz-Zelle am Ende in der Projektion, beträgt ihr Beitrag zu der unteren Schranke \(10 I+76V_1+189T\) mindestens \(76l_0+189l_2\), andernfalls \(\,76l_1+10b\). Die b-Punkte mit unbelegter yz-Zelle sind bereits verschiedene Elemente von I (verschiedene x und/oder yz), selbst wenn weitere Flächen dieselben Punkte markieren. Für offene yz-Zellen wird zuerst der zweite Ausdruck genommen und maximal über die Zahl noch einzufügender Zeilen der größte mögliche Abschlag abgezogen. Dazu kommen \(9(126k-1260)+324r_{\rm bisher}\). Diese Rechnung beschränkt den Zielwert für jede Fortsetzung nach unten, da \(A\le V_1\) und sich vorhandene Wiederholungen nicht auflösen. Ein Knoten darf entfallen, sobald der Wert ≥135k ist. Die Tabelle zählt daher nur verbleibende, nicht alle Würfel unter der Schwelle.

**Global.** Aus (27/2)·56d≤56H₀+(9/10)ΣS und 71d−233280≥H₀+ΣS/168 folgt 66d≥233280 und damit d≥3535. Also N≥50191, 27 Zeilen über 50164. Bei q=6 ist 9/10 gesichert; aus den Teilresultaten für 3/5 folgt kein stärkerer Satz.


## 4. Antwort auf die Codefragen der Gegenlese

- **enum575:** Im gelesenen Original hängt die Prüfung am Blattrand und in der Restkostenprüfung von der Schwelle ab; die Patchstellen ändern beide sowie die Vorfiltergrenze. Das kleinere W_x wird nach dem Auszählen von W_y und W_z nochmals geprüft. DUMP läuft pro überlebendem Blatt, getrennt von der Speicherung eines einzelnen besten Zeugen. Die Parameter setzen q=5, cd=1, bd=3 und kmax=5; die Originalschranke für kmax beschneidet diese Vorgabe nicht. Die Patch-Compile-Dump-Kette wurde bereits bei der Erstellung ausgeführt. Die neue Rechnung nimmt den anders implementierten enum686 als Suchkern.
- **enum686:** Der Modus mit Gleichheitszeichen setzt M2=2M und akzeptiert L2≤M2, also L≤M. Kosten- und Identitätspruning verwerfen bei Überschreiten, nicht bei Gleichheit. NMAX skaliert Mustertabellen und deren Indexvektor; die Acht-Byte-Ebenenmasken und Achsfelder betreffen q, nicht die Zahl der Würfelzeilen. Die frühere Erweiterung bis k=11 wurde explizit ausgeführt. Das ist eigener Code-Audit, keine unabhängige Ausführung.

## Anhang: Reproduktion

Die mitgelieferten Patches werden auf eine Kopie des oben genannten Git-Blobs angewandt. Die Tabelle zählt jeweils das Footer-Feld `under`; die zusätzliche Zeile `BLIND` gibt Minimum, Verletzungen und Zeugen aus. `bad=0` ist das Kriterium. Eine fehlende `BLIND`-Zeile ist nur bei `under=0` zulässig.

```sh
patch -o ca-dedup.c enum686.c < ca-dedup.patch
patch -o ca-dedup-nine.c enum686.c < ca-dedup-nine.patch
cc -O3 -march=native ca-dedup.c -o ca-dedup
cc -O3 -march=native ca-dedup-nine.c -o ca-dedup-nine
./ca-dedup 5 1 1 =195
./ca-dedup 5 2 2 =431
./ca-dedup 5 3 3 =706
./ca-dedup 5 4 4 =1022
./ca-dedup 5 5 5 =1034
./ca-dedup 5 6 6 =1022
./ca-dedup 5 7 7 =1010
./ca-dedup 5 8 8 =998
./ca-dedup 6 2 2 =680
./ca-dedup 6 3 3 =1096
./ca-dedup-nine 6 4 4 =1268
./ca-dedup-nine 6 5 5 =1378
./ca-dedup-nine 6 6 6 =1488
./ca-dedup-nine 6 7 7 =1598
./ca-dedup-nine 6 8 8 =1708
./ca-dedup-nine 6 10 10 =1928
./ca-dedup-nine 6 11 11 =2038
```
