Außerhalb der Stufen, ungeprüft, kein Status.

# CA / Lemma Z: Gegenlese zu Nr. 307 (Packungsseite von (St))

20. Dezember 2026 · OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Satz | Urteil | Belegart | Geltungsbereich |
|---|---|---|---|
| **3a**: Faser- und Scheibenbilanz, reine Mehrfachphantome | **Trägt**; Reichweite des Ausschlusses präzisieren (K1) | unabhängig nachgeleiteter Prosabeweis | Feldfrei. Reines Phantom bzw. für die lokalen Aussagen ein Zentrum von \(P'\) ohne andere Zentren bis Abstand 3; \(q\ge5\), einfach ab \(q\ge4\). |
| **4a**: \(M=O(c_0^{3/2}q^{3/2})\) | **Trägt** | unabhängig nachgeleitete Folgerung aus Nr. 287 und 3b | Unbedingt für \(1\le c\le c_0\) und \(q\ge\max(5,c_0+\lfloor\log_2 c_0\rfloor+2)\). Für \(c=1\) ab \(q=4\). |
| **4b**: \(M\le\tau\le qc\) bei Zentrenabstand \(\ge4\) | **Trägt** | unabhängig nachgeleiteter Prosabeweis; Schärfebeispiel nachgerechnet | **Mit \(P\)**; Abstand der verschiedenen Zentren im **abgeschälten** \(P'\). \(q\ge5\); bei einfachen Zentren \((q-1)c\), ab \(q\ge4\). |
| **2b**: Kugelradius | **Trägt mit Korrektur** (K2, K3) | unabhängig nachgeleiteter Prosabeweis; Konstanten rational nachgerechnet | Ohne \(P\), aber relativ zu einem **gegebenen exakten OA**. Jedes feste \(\alpha<\alpha^*\approx0{,}4174777922\); keine Aussage am Endpunkt mit unveränderter Konstante. |
| **1**: Struktur großer Matchings | **Trägt** | unabhängig nachgeleiteter Prosabeweis | Jede Schicht, feldfrei, ohne \(P\). Im Schnittargument ist der Anteil der **Überschussmasse**, nicht die Zahl der Schnitte, beschränkt. |
| **3b**: Master-Ungleichung | **Trägt**; redaktionelle Klarstellungen (K4) | unabhängig nachgeleiteter Prosabeweis | Nur **mit** \(P\), \(q\ge5\), Vielfachheiten erlaubt; Schranke für \(M\), nicht in derselben Form für \(\tau\). |
| **2a, 2c, 4c**: ergänzende Aussagen | **Tragen**; Zufallsvergleich in 4c korrigieren (K5) | Prosabeweise | 2a/2c relativ zu einem gegebenen OA; in 2c für kleine positive Komponentenüberschüsse lokales \(P_\ell\) über Nr. 287. 4c benötigt globales \(P\). |
| **§6**: Negativkontrollen und Hängestellen | **Trägt mit Korrektur** (K3, K5–K8); kein Fensterausschluss | Theorie in den genannten Sonderfällen; ansonsten Reproduktion/Heuristik | Kein Gegenbeispiel zu (St) und kein Beweis von (St). Kleine Rechnungen belegen nur die tatsächlich geprüften Modelle. |

Gegenstand: [Nr. 307, R3_TQ_ST_PACKUNG_GEMINI.md](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/docs/fernziel/R3_TQ_ST_PACKUNG_GEMINI.md), [Nachtrag 113](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md) und [Prüfskript](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/scripts/fernziel/st_packung/check.py), fest auf Commit 42dc8da7b78310ad2ca47ccd6859aad84cb3ba47. Verwendete Eingänge: [Nr. 287](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/docs/fernziel/R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md), [Nr. 299 (1)](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/docs/fernziel/R3_TQ_SCHICHTSTABILITAET_ASTRA.md), [Nr. 301](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/docs/fernziel/R3_TQ_BTERM_ASYMPTOTISCH_ASTRA.md), [Nr. 305](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/docs/fernziel/R3_TQ_KLEINE_DEFEKTE_GEMINI.md) mit [Gegenlese](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/docs/fernziel/R3_TQ_GEGENLESE_305_DOT.md) sowie [Nr. 302, Korollare 4–5](https://github.com/Justus42/covering-arrays-theory/blob/42dc8da7b78310ad2ca47ccd6859aad84cb3ba47/docs/fernziel/claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md). Keine Repo-Änderung, kein Lean-Nachweis.

## Teil 1: Urteil

### Satz 3a: Die Faser- und Scheibenrechnung trägt

Abschälen ist zulässig: Man löscht genau eine vorhandene Zeile je reellem Trägerpunkt und zugleich genau eine entsprechende Kopie aus \(P\). Das reduziert sämtliche Projektionsbelegungen im Gleichschritt. Auch ein mehrfacher ehemaliger Realpunkt kann danach als Phantom mit Restvielfachheit verbleiben. Der Verlust bei Matching und Knotenüberdeckung ist jeweils höchstens die Zahl der gelöschten Zeilen.

In (1) zerfällt die Faser über dem Zentrum disjunkt in die beiden einzelnen Achsen und \(B_{ij}\), weil das Zentrum selbst nach Abschälen fehlt. In (2) zählt jedes Nachbarzentrum im Abstand 1 genau \(q-1\) Mal, im Abstand 2 einmal. Für (3) fixiert man \(x_i=a\ne0\); die Zweiergruppen \(B_{ij}\) und \(B_{ik}\) erscheinen in derselben Querfaser. Sind \(t\) Gruppen nicht leer, verbrauchen ihre ersten Vertreter \(\binom t2\) Überschusseinheiten. Jeder weitere Vertreter verbraucht eine Einheit in jeder der \(q-2\) Paarungen seiner Gruppe. Das trägt auch für \(t=0,1\); im ersten Fall ist \(r-1=-1\). Die Beiträge eines anderen Zentrums mit passendem \(i\)-Symbol betragen exakt \(\binom{q-1}{2},q-2,1\) je nach Abstand 1, 2, 3. Damit folgen (3) und (4), ohne eine algebraische Struktur des Alphabets zu benötigen.

Für \(m=2r\) unterschreitet \(n_i\le r-1\) die kombinierte Untergrenze aus (2)/(4) um mindestens \(q/2-2>0\). Für \(m=2r+1\) beträgt die entsprechende Differenz \(q-3>0\). Im ungeraden Fall erzwingt ein \(n_i=r\) insgesamt mindestens \((r+1)q-1\) Achsenpunkte; die Paarobergrenze schließt gleichzeitig ein \(n_j\ge r+2\) aus. Also gibt es höchstens eine Achse mit \(n_i=r\). Beides ergibt aus (1) \(|B_{ij}|\le1\). Zwei Gewicht-2-Punkte verschiedener Träger sind nur dann im Konflikt, wenn sie sich auf einer gemeinsamen Achse mit demselben Nichtnullsymbol treffen. Diese Querfaser ist bei einem isolierten Zentrum einfach belegt. Also genügt die Menge der Achsenpunkte als Knotenüberdeckung des reinen Phantoms. Bei \(m=1\) ergibt sich entweder die isolierte \(K_q\) mit \(\tau=q-1\), oder genau eine leere Achse und \(M=\tau=q-1\) (untere Schranke aus Nr. 305, Satz 1). Eine zusätzliche globale Existenzbehauptung steckt darin nicht.

**K1 (§1 und Kurzergebnis).** Ausgeschlossen sind isolierte einfache Phantome mit **mindestens zwei leeren Achsen** und bei Mehrfachphantomen der für (St) nötige große Matchingbeitrag, **nicht** die Existenz isolierter Mehrfachphantome als solche. Im Quellenabriss ist der Viererschnitt bei \(q=6\) eine ausdrückliche **Ausnahme**: lokal existiert er, diagonal nicht (Nr. 288/290). Die widersprüchliche Aufnahme von \(6\) in die Liste der lokal ausgeschlossenen Fälle streichen.

### Satz 4a: „Unbedingt“ ist hier gerechtfertigt

Für den angegebenen \(q\)-Bereich liefert Nr. 287 \(P\) für **jede** solche Schicht, nicht nur für eine Modellklasse. Daher sind in der Anwendung von 3b beide Paarzahlsummen höchstens \(c_0^2\): \(\sum_{s\le2}\widetilde E_s\le(c')^2\) und \(\sum_{s\le3}\widehat E_s\le |P'_0|c'\). Das gibt \(D_{\rm II}\le2qc_0^2\) und für die beiden übrigen Paarterme zusammen \(\le qc_0^2\). Der Wurzelterm ist also höchstens \((\sqrt2/2)c_0^{3/2}q^{3/2}\); die beiden linearen Beiträge sind genau wie angegeben. Weil \(q\ge c_0\), absorbiert die behauptete Ordnung auch \(3c_0^2q\). Das ist kein asymptotischer Befund im Fenster \(c\asymp Q/q^2\). Bei \(c=1\) und Realzentrum ist \(M=1\): eine Knotenlöschung genügt, und jede Projektion enthält einen Doppelwert. Andernfalls gilt der obige reine Phantomfall. Die drei möglichen Werte sind **Alternativen**, nicht drei Existenzsätze für jedes \(q\).

### Satz 4b: Die lokale Starrheit bleibt bei Abstand \(\ge4\) verwendbar

Bei jedem Zentrum verschwinden \(d_1,d_2,d_3\) und alle lokalen \(c_{ij}\). Das braucht keine Isolierung von ganzen Konfliktkomponenten. Für eine Abstand-1-Kante in Richtung \(i\) besitzt jede Faser mit freiem Paar \(\{i,j\}\) mindestens ein Zentrum. Zentren für zwei solche Fasern unterscheiden sich in höchstens drei Koordinaten und müssen daher gleich sein. Dieses eine Zentrum liegt auf der \(i\)-Geraden. Bei Abstand 2 hat die Konfliktfaser genau ein Zentrum; \(|B_{ij}|\le1\) erzwingt einen Achsenendpunkt. Damit ist die Vereinigung der Achsenmengen eine Knotenüberdeckung, auch wenn sie nicht als disjunkt vorausgesetzt wird.

Für ein einfaches Zentrum ohne leere Achsen ist jedes \(B_{ij}\) leer. Hätte seine \(K_q\) eine nach außen laufende Kante, müsste deren verantwortliches Zentrum im Abstand \(\le 2+1=3\) vom ursprünglichen liegen oder mit ihm identisch sein; Letzteres lässt keinen Außenendpunkt zu. Also kann ein Knoten dieser Clique bei der Überdeckung entfallen. Bei einer leeren Achse gibt es ohnehin nur \(q-1\) Achsenpunkte. Die Wiederaufnahme der abgeschälten Zeilen in die Überdeckungsmenge kostet \(c-c'\), nicht mehr. Der \(q=4\)-Zeuge mit Zentrenabstand 4 und \(M=\tau=6\) ist nachgerechnet.

### Satz 2b: Das Kontraktionsargument trägt, die Darstellung braucht zwei Korrekturen

In \((\star)\) werden nur Paare außerhalb des Trägers einer entfernten Zeile gewählt. Gewicht \(w+1\) kann von höchstens einem entfernten Wort stammen, weil die Radius-1-Kugeln des OA disjunkt sind; für Gewicht \(w+2\) legt jedes Paar der neu belegten Achsen das entfernte Wort fest. In \((\star\star)\) zählt man genau die Ersetzungen durch OA-Wörter höheren Gewichts oder bucht eine verbliebene OA-Zeile als Kostenanteil. Die Summe der über die Gewichte gebuchten Kosten ist \(\binom q2c_\ell\), einschließlich der Überdeckungsanteile, die nur ihrem Projektionsgewicht zugeschlagen werden. Auch das getrennte Buchen der Gewichte \(>R_0+2\) trägt.

Die beiden Koeffizienten nach Umsortierung stimmen. Die führenden Terme sind zugleich positiv, wenn \(\lambda\) echt zwischen den beiden angegebenen Quotienten liegt. Das ist äquivalent zu \((1-\alpha)^4-\alpha^2(2\alpha-\alpha^2)>0\). Auf \([0,1/2]\) fällt der erste Term strikt und der zweite wächst; so erhält man die eindeutige Nullstelle ohne fehleranfällige Ableitungsfaktorisierung.

**K2 (§3, Beweis zu 2, Ableitung und explizite Konstanten).** Die faktorisierte Ableitung im Bericht ist falsch; ihr Vorzeichen und die Nullstelle sind richtig. Zudem testet der Originalprüfer nur ausgewählte \(q\) und mit \(\lambda=2\) reichen die Koeffizienten für \(C(1/3)=9\) etwa bei \(q=42,45\) nicht. Das widerlegt nicht den Satz. Mit \(\lambda=7/4\) steht die Aussage **für alle \(q\ge40\)**; die beiden anderen Konstanten bleiben mit \(\lambda=3/2\) bzw. \(19/10\) unverändert. Genauer: Für \(z=\alpha q\), \(b(x)=x(x-1)/2\) genügen die folgenden drei Untergrenzen für die Koeffizienten:
\[
 \lambda b(q-z)-z(q-z)-b(z),\qquad
 b(q-z-1)-\lambda(q-z-1)-\lambda b(z+1),\qquad
 b(q-z-2)-\lambda b(z+2).
\]
Für \(\gamma_r\) folgt dies aus \((\lambda+1)b(q-k)-b(q)\), für \(\gamma_a\) aus der monoton fallenden Ersetzung \(b(q-k)-\lambda(q-k)-\lambda b(k)\) bis \(R_0+1\), und separat \(b(q-k)-\lambda b(k)\) am letzten Index. Die beiden monotonen Ausdrücke fallen auf dem jeweiligen Intervall bereits als reelle Polynome. Nach Subtraktion von \(b(q)/C\) sind jeweils alle drei Koeffizienten in \(q-q_0\) positiv; der Anhang prüft das exakt rational (neun quadratische Polynome). Damit sind die expliziten \(C,q_0\) Aussagen und nicht bloß Stichproben.

**K3 (Kurzergebnis, §3 nach Satz 2, §6.2.1, Nachtrag 113).** Korrekte Fassung: **Für jedes feste** \(\alpha<\alpha^*\) liegen bei hinreichend großem \(q\) bis auf einen Anteil \(O_\alpha(1/(\kappa q^2))\) die Matchingkanten in Komponenten mit \(\operatorname{rad}_H(R_\ell)>\alpha q\). Das meint die eindeutige Zuordnung über einen Endpunkt in \(A_\ell\), nicht zwingend zwei Endpunkte in \(Z_\ell\). Eine Schwelle \(>\alpha^*q\) folgt nicht. Ebenso folgt aus dem kleinen **Mittelwert** von \(k(a)\) nur Markov: Für festes \(L\) ist der Anteil mit \(k(a)>L\) höchstens \(1/(2\kappa L)\), nicht allgemein \(o(1)\). Und \(C_0\) muss existieren: Ohne exaktes OA liefert 2b keine absolute Aussage über die Schicht.

Ergänzend **2a und 2c:** 2a trägt, da eine Faser eine Clique ist und damit nur eine Defektkomponente schneidet. Die lokale Deckung bleibt nach Ersetzung in nur einer Komponente erhalten; die Kostenidentität folgt durch Zählen der Paare \((a,I)\). In 2c tragen Stützgrößeninduktion und der Punkt maximaler Entfernung: Die beiden weggelassenen Koordinaten können in der Übereinstimmungsmenge gewählt werden. Für kleine positive \(c_\ell\) wird **lokal** \(P_\ell\) aus Nr. 287 benutzt. Beim Zurückholen eines entfernten künstlichen Punktes ins tatsächliche \(Z_\ell\) verliert man höchstens eine der \(q-1\) Differenzkoordinaten (bei Abstand \(q\) höchstens zwei); daher \(q-2\), nicht generell \(q-1\). „Rein löschbar“ in 2c bedeutet dort ausdrücklich \(R_\ell=\varnothing\) relativ zum gewählten \(C_0\); das ist nicht die allgemeine Definition von Löschbarkeit.

### Satz 1: Die drei Budgets stimmen

Eine Abstand-1-Kante verbraucht ein Faserbudget in \(q-1\) Richtungen, eine Abstand-2-Kante in genau einer; pro Faser passen in ein Matching höchstens \(m_I-1\) Kanten. Für den Richtungsgrad ist \(m_I\le2(m_I-1)\) in jeder nichttrivialen Faser die richtige Rechnung. Bei unabhängigem \(E\) mit \(|E|=c\) verschwindet genau eine Projektionsklasse pro entferntem Singleton, während das Entfernen eines Vertreters einer Mehrfachfaser kein Loch erzeugt. Somit greift Nr. 299 (1) wie angegeben (und liefert vor der Vereinfachung die stärkere Konstante \(\binom q2+1-\kappa q^2\)). Schnitt und Matching werden kompatibel eingeschränkt: Ein Abstand-2-Paar überlebt mit Wahrscheinlichkeit \(\binom s2/\binom q2\), ein Abstand-1-Paar mit mindestens derselben Wahrscheinlichkeit. Die Obergrenzen in löschbaren bzw. nicht löschbaren Schnitten ergeben daraufhin genau die ausgewiesene **gewichtete** Schranke. Für die Wahl eines festen \(s=O_\kappa(1)\) ist natürlich \(q\ge s\) nötig.

### Satz 3b: Die Master-Ungleichung trägt

- **Abstand 1 und Typ I.** Das erste Budget bleibt auch nach Abschälen gültig. Für Typ I bucht man jede Masse \(m'(p)\) gegen mindestens ein anderes Zentrum derselben Faser. Es werden geordnete gewichtete Paare gezählt; die Faktoren \(q-1,1\) für die zwei möglichen Abstände sind korrekt.
- **Typ IIa.** Die Achsenpunkte am Zentrum begrenzen die Matchingzahl ohne Zusatzfaktor; Mehrfachverwendung eines Punktes in der oberen Schranke ist erlaubt. Aus (2) folgt der angegebene Beitrag \(qc'+\widehat E_1+\widehat E_2/(q-1)\).
- **Typ IIb.** Für eine Ein-Zentrum-Faser fehlen sowohl \(c_{ij}\) als auch die Abstand-1-Nachbarn auf beiden beteiligten Achsen. Trotzdem darf \(d_1(p)\) im globalen Achsenbudget von (2) nicht entfallen; genau dieser Term bleibt in (5) korrekt erhalten. Einsetzen von (2)/(4) ergibt nach Wegfall von \(m\) die linke Seite \((q-2)(|B_{ij}|-2)+2|S'_2|/(q-1)-2\). Mit \(|S'_2|\ge2Y\), Achsengrad \(\le q-1\) und \(\sum_i d_{s,i}=s d_s\) folgt (6). Die analytischen Koeffizientenabschätzungen folgen schon aus \(2Y\le q(q-1)\) und \(q\ge5\); das quadratische Minimum liegt bei \(-(q-1)/(4(q-2))\ge-1/3\). Schließlich \((q-1)/2+1/3<q/2\), und Cauchy–Schwarz liefert den Wurzelterm. Zusammen mit Abschälen stimmt (Master).

**K4 (zwischen (6) und (7), Abgrenzung).** Wenn \(\operatorname{err}^{\rm II}_i\) über *alle* \(i\) summiert wird, dort ausdrücklich als \((q-2)d_{2,i}+d_{3,i}\) **für jede Achse** definieren. Mit dem ursprünglichen \(\operatorname{err}_i\) stimmt die Summenidentität nicht. Die Herleitung meint eindeutig die reduzierte Größe. Für \(c'=0\) ist \(S'\) ein OA und es bleibt nur die Abschälrechnung. Aus (Master) folgt 4c mit den angegebenen algebraischen Konstanten; daraus folgt keine Master-Schranke für \(\tau\).

### §6: Was die Negativkontrollen leisten und was nicht

**K5 (§5, 4c und §6.2.2, Zufallsbenchmark).** Bei *einfachen*, gleichmäßig zufälligen Zentren der Dichte \(K/q^4\) sind die erwarteten Abstandsgrade bei \(r=1,2,3\) von Größenordnung \(K/q^2,\ K,\ Kq^2\). Die \(\Omega(q)\)-Schwelle für Abstand 1 liegt somit nominell um \(\Omega(q^3)\), **nicht** um \(\Omega(q^4)\) darüber. Für Abstand 2 liegt bereits die schwächere Alternative um \(\Omega(q)\) höher. Die Aussagen über gewichtete Paare im Satz selbst bleiben richtig; der Benchmark ist keine Aussage über beliebige Vielfachheiten. Selbst \(K<\kappa^2/32\) schließt nur die *typische Zufallsskala mit dieser Konstante* als ausreichende Erklärung aus. Der Nachtrag sollte nicht sagen, darunter „reicht“ die Schranke zum Ausschluss von (St)-Gegenbeispielen. Die Paarzahlen könnten überzufällig sein; ein \(P\) ist im Fenster außerdem nicht garantiert.

**K6 (§6.1 Nr. 3, Zweinebenklassen).** Aus der einseitig notierten Expanderabschätzung folgt \(O(qc)\) nicht unmittelbar für \(|B|\), wenn \(|R|\) fast \(Q\) ist. Das lässt sich reparieren, ohne die Spektralaussage zu verstärken: Wähle als Referenz die Nebenklasse, aus der höchstens \(Q/2\) Zeilen fehlen; das geht, weil die Summe der beiden Fehlbestände \(Q-c\) ist. Schreibe \(\alpha=|R|/Q\), \(\beta=|B|/Q=\alpha+c/Q\) für diese Orientierung und \(\rho=\sigma_2/D\). Es gibt keine Kante zwischen \(R\) und der **fehlenden** Menge der anderen Nebenklasse. Die übliche zentrierte Bilinearform auf ihren Indikatoren gibt \(\alpha(1-\beta)\le \rho^2(1-\alpha)\beta\) (Randfälle direkt). Folglich \(c/Q\ge (1-\rho^2)\alpha(1-\alpha)\), also \(\alpha=O(qc/Q)\) für die notierte Lücke. Beide Nebenklassen sind je unabhängig; daher \(M\le\beta Q=O(qc)\) in der gewählten Orientierung. Das Spektrum ist hier nur für die konkret gerechneten Graphen und \(q=3,4,5,7\) geprüft; im Programm für Primzahlen mit numerischen Charakterwerten und Toleranz \(10^{-9}\), für \(\mathbb F_4\) mit ganzzahligen Summen. Kein Beweis der allgemeinen Spektralformel und kein asymptotischer Ausschluss für beliebige \(q\) allein aus diesen vier Werten.

**K7 (§6.1 Nr. 4, Korang 4).** Den \(\delta=1\)-Basisaustausch kann man präzisieren: Jede aus den Spalten gewählte Viererbasis gibt denselben Korrekturüberschuss in jedem Quotienten nach einem Paar aus dieser Basis. Zwei benachbarte Basen haben drei gemeinsame unabhängige Spalten; die drei Paarspannen daraus haben trivialen gemeinsamen Schnitt, also stimmen die Korrekturpunkte überein. Der Basisgraph ist zusammenhängend, und jedes unabhängige Paar lässt sich zu einer Basis ergänzen. Das setzt Rang 4 und alle verlangten Quotientenüberdeckungen voraus. Keine drei Spalten abhängig impliziert Mindestabstand \(\ge4\) in der Liftfaser; genau dann übernimmt 4b. Im \(\delta=2\)-Test ist \(M=20\) korrekt: Jede Quotientenkante zwischen zwei Fasern hebt sich zu einem perfekten Matching zwischen ihnen, und die Knotenüberdeckung der Größe 4 hebt sich mit Faktor 5. Geprüft werden aber nur die zusätzlichen Richtungen **für das fest gewählte \(W\)**, nicht alle \(W\) der Größe 27.

**K8 (§6.1 Nr. 1–2, Reichweite der Modelltests).** Die Sternbeispiele illustrieren die Identitäten und die flexible Komponentenbilanz; sie sind keine Prüfung des asymptotischen Fensters. Teil A erhält die exakten \(M\)-Werte aus einem erreichten Matching und der Obergrenze \(|A|\); Teil C bestimmt die Knotenüberdeckung der konkreten kleinen Zeugen. Singleton ist eine **obere** Schranke für Abstand-4-Codes, kein Existenzbeweis. Für Primzahlpotenzen liefert die Auswertung von Polynomen vom Grad \(\le q-4\) an \(q\) Körperpunkten die angegebene Größe \(Q/q\). Der feldfreie Satz 4b braucht diese Existenz nicht. Die Rede vom notwendigen Radius und von „fast allen“ Punkten mit beschränktem Restgrad ist in §6 nach K3 zu ersetzen.

**Empfehlung zur Ablage.** 3a, 4a, 4b, 1, 3b sowie 2a/2c und die Ungleichungen von 4c als gegengelesene **Prosabeweise** mit den Geltungsbereichen in der Tabelle. 2b ebenso nach K2/K3. Die §6-Numerik getrennt als reproduzierte Modellrechnung ausweisen; der Fensterbefund bleibt offen.

## Teil 2: Was sich ergeben könnte (Einschätzung, keine neuen Beweise)

1. **Zufallsdichte ist kein Indiz, dass (St) falsch ist.** Sie sagt, dass getrennte Budgets pro Zentrum bei Abstand 3 quantitativ nicht genügen. Ein zufälliger Satz von Zentren realisiert weder das Korrekturmultiset eines echten Arrays noch genügend zeilendisjunkte Konflikte. Wenn es einen Gegenzeugen gibt, würde ich ihn eher in einer koordinierten Realisierung derselben Paarmasse suchen als in der bloßen Anzahl naher Zentren.
2. **Kleineres \(K\) allein ist kein Ausweg über Nr. 302.** Korollar 4 garantiert konkret \(K=4C/\mu\) und \(\kappa=\mu^2/(8C)\) (für festes \(t\), mit \(\mu=(1-4/q)/(16t)\)); seine gröberen Konstanten in Korollar 5 ändern das Verhältnis nicht zum Vorteil der Zufallsschwelle. Man darf die Obergrenze für \(c_\lambda\) nicht beliebig absenken und dieselbe Matchinggarantie behalten. Selbst ein verbessertes Fenster mit \(K<\kappa^2/32\) würde ohne zusätzliche Paarobergrenze und ohne \(P\) das Problem nicht entscheiden.
3. **Der aussichtsreichste nächste Test wäre feldfrei und ohne \(P\):** In kleinen, aus Satz 1 erzwungenen Schnitten messen, welcher Teil der *Überschussmasse* tatsächlich von nicht löschbaren Schnitten kommt und ob diese Konflikte beim Überlappen dieselben Zeilen verbrauchen. Das würde eine globale Kompatibilitätsfrage testen, statt eine Zufallskonstante zu optimieren. Für allgemeines \(\kappa\) braucht man womöglich mehr als vier freie Spalten.

## Anhang: Reproduktion und kleiner Zusatzprüfer

Am genannten Commit stimmen beide SHA256-Prüfsummen; die komplette Ausgabe von `check.py` stimmt mit `out.txt` überein. Reproduziert: vier \(q=5\)-Sternbeispiele mit \(M=5,10,25,50\); \(q=4,c=2\) mit \(M=\tau=4,6\) für die beiden Zentrenabstände; Koeffizientenchecks bis \(q=1000\); vier konkrete Spektrallücken; der Quotiententest \(2/152\). Der folgende zusätzlich ausgeführte Python-3-Prüfer prüft K2 unabhängig vom Stichprobenlauf, exakt in \(\mathbb Q\). Er bestätigt auch die beiden ausgelassenen Problemwerte für die alte Wahl \(\lambda=2\).

~~~python
from fractions import Fraction as F

def b(x):
    return F(x) * (x - 1) / 2

def coefficients_at(q, z, lam):
    return (
        lam*b(q-z) - z*(q-z) - b(z),
        b(q-z-1) - lam*(q-z-1) - lam*b(z+1),
        b(q-z-2) - lam*b(z+2),
    )

for q in (42, 45):
    assert min(coefficients_at(q, q//3, F(2))) < b(q)/9

for alpha, lam, q0, C in [
    (F(1,4), F(3,2), 16, 6),
    (F(1,3), F(7,4), 40, 9),
    (F(2,5), F(19,10), 200, 34),
]:
    for j in range(3):
        v0, v1, v2 = [
            coefficients_at(q, alpha*q, lam)[j] - b(q)/C
            for q in range(q0, q0+3)
        ]
        a2 = (v2-2*v1+v0)/2
        a1 = v1-v0-a2
        assert min(v0, a1, a2) > 0
    print(alpha, lam, q0, C, "OK")
~~~

