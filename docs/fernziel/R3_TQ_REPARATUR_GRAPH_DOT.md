Außerhalb der Stufen, ungeprüft, kein Status.

# Rücktransfer n2m → CA: Konfliktgraph für gemeinsame Reparaturzeilen

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Eine über alle betrachteten Projektionsfamilien gemeinsame Reparatur kostet genau die chromatische Zahl des Loch-Konfliktgraphen. | C, elementarer Beweis | Gegenlesung; die Formel allein ist keine neue CAN-Untergrenze. |
| Es gibt einen Viererschnitt mit zwei statt einer Reparaturzeile, obwohl die gemischten Projektionen und die letzte Projektion getrennt je nur eine brauchen. | C / exakte Aufzählung | Kein globales Fensterarray. |
| Auf jeder Alphabetgröße \(q=3^h\) gibt es einen Viererschnitt mit genau \(q^2\) Ausgangszeilen, in dem \(b\le q^2/9\) Blöcke einen gemeinsamen Reparaturbedarf von exakt \(4b\) erzwingen, statt \(3b\) für die gemischten Prüfungen und \(2b\) für die letzte Prüfung allein. | C / Zeuge und elementares Zertifikat | Nicht aus den windschiefen Marken eines echten Arrays hergeleitet; kein Beweis von Lemma Z. |
| Für beliebige CA mit \(q+2\) Spalten lässt sich der Überschuss \(\Delta\) exakt als minimaler Reparaturpreis eines Kerns mit \(q^q\) Zeilen ausdrücken. Für einen festen Kern ist der Reparaturpreis in disjunkten Viererschnitten additiv als Untergrenze nutzbar. | C, elementarer Beweis | Eine unbeschränkte Summe pro \(q^{q-2}\) erzwingen. |
| Unter (V) bezeugt jede windschiefe Marke bei zur Marke passenden Ankerspalten mindestens eine Zeile außerhalb des Kerns. | C, direkt aus der gemeinsamen Endfläche | Ein fester Kern, mehrere wirklich unverträgliche Löcher, quantitative Faserschranke. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [Justus42/covering-arrays-theory, main dfc9f652237b81684b02359fe745e921de4126ef](https://github.com/Justus42/covering-arrays-theory/commit/dfc9f652237b81684b02359fe745e921de4126ef). Anschlüsse: [Nr. 261–265](https://github.com/Justus42/covering-arrays-theory/blob/dfc9f652237b81684b02359fe745e921de4126ef/docs/fernziel/R3_TQ_LEERE_ECKEN_DOT.md), [Nr. 268–271, Nachträge 81–84](https://github.com/Justus42/covering-arrays-theory/blob/dfc9f652237b81684b02359fe745e921de4126ef/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md), [Syndromraster und Prüfsummenmodell](https://github.com/Justus42/covering-arrays-theory/blob/dfc9f652237b81684b02359fe745e921de4126ef/docs/fernziel/R3_TQ_WINDSCHIEF_LETZTE_SPALTEN_DOT.md). Nur Prosaarbeit und kleine exakte Rechnungen, keine Repo-Änderung, kein Lean. C bedeutet hier Beweisvorschlag ohne unabhängige Gegenlesung.

**Hergeleitet (Motivation).** Aus n2m übernehmen wir die Buchungsfrage: Was können mehrere Prüfungen mit denselben Zeilen bezahlen, und wo sind die Anforderungen an eine gemeinsame Zeile unverträglich? Es wird kein n2m-Rangsatz auf CA übertragen.

## 1. Exaktes Reparaturproblem

**C.** Ein Loch einer vorhandenen Zeilenmenge \(T\) ist eine bislang ungetroffene Teilbelegung der in der betrachteten Projektion fixierten Spalten. Bilde den Konfliktgraphen \(G(T)\): Seine Knoten sind die verlangten Löcher, zwei Löcher sind benachbart, wenn sie in einer gemeinsam fixierten Spalte verschiedene Werte verlangen. Jede Zusatzzeile trifft eine unabhängige Knotenmenge. Umgekehrt sind die Teilbelegungen in einer unabhängigen Knotenmenge auf allen Überschneidungen konsistent; sie vereinigen sich zu einer Teilbelegung und lassen sich beliebig zu einer Zeile ergänzen. Damit ist die minimale Zahl von Reparaturzeilen genau \(\chi(G(T))\), mit Wert null für keinen Knoten. Das gilt für frei wählbare Zusatzzeilen, nicht für zusätzlich vorgeschriebene Geradeneinfachheit oder andere Zulässigkeitsbedingungen. Als Untergrenze gilt es auch dann.

**C.** Beim Viererschnitt schreiben wir die freien Koordinaten als \(i,j,u,v\), wobei \(u,v\) die Zusatzspalten sind. Bei festem Wort \(w\) in den übrigen \(q-2\) Spalten sind die sechs Anforderungen die Paarprojektionen \((i,j),(i,u),(i,v),(j,u),(j,v),(u,v)\). Das jeweils genannte Paar ist **fixiert**, die komplementären zwei Achsen sind frei. Die vier gemischten Anforderungen sind \(iu,iv,ju,jv\); \((u,v)\) ist die Zusatzprüfung am Schluss. Die alte Paarprojektion \((i,j)\) ist in allen nachstehenden Beispielen vollständig. Alle Beispiele sind Aussagen in diesem Viererschnitt, keine Exemplare eines globalen Arrays unter (V).

## 2. Erste Kontrollbeispiele

**C.** Auf \(q\) alten Koordinaten \(x\) und zwei weiteren \(u,v\) nehme für \(q\) eine Primzahlpotenz die Menge
\[
  \sum_i x_i=0,\qquad \sum_i a_i x_i=u+v,\quad \{a_i\}=\mathbb F_q .
\]
Sie hat \(q^q\) Zeilen. Die beiden Prüfsummenspalten zu \(u,v\) sind proportional; jede andere Paarwahl der freien Spalten hat zwei unabhängige Prüfsummenspalten. Also werden alle 2-Flächen mit freiem Paar ungleich \(uv\) genau einmal getroffen. Beim freien Paar \(uv\) werden nur \(q^{q-1}\) der \(q^q\) alten Wörter getroffen. Für \(q=3,5\) wurden die Projektionsgrößen im Chat vollständig ausgezählt: \(27/9\) bzw. \(3125/625\) für vollständige Projektion / tatsächlich erreichte Wörter im \(uv\)-Test. Das ist ein Kontrollzeugnis für die Notwendigkeit des letzten Tests, noch kein Preis für die gemeinsame Reparatur.

**C / gerechnet.** Auf vier ternären Spalten in Reihenfolge \(i,j,u,v\) nehme
\[
 T_{11}=\{0000,0111,0112,0221,1002,1120,1202,2012,2020,2101,2210\}.
\]
Es fehlen genau \(11\) in \((i,u)\), \(11\) in \((i,v)\), \(01\) in \((j,v)\), \(22\) in \((u,v)\). Die ersten drei Löcher erzwingen für eine Ein-Zeilen-Reparatur \(1011\); das vierte verlangt \(0022\) oder eine andere Zeile mit \(u=v=2\). Beide Tests getrennt kosten je eins, gemeinsam exakt zwei. Für \(q=3^h\) kann man dieses Beispiel in die neun Unterkörperzeilen des orthogonalen Arrays \((i,j,i+j,i+2j)\) einsetzen: Jede seiner Paarabbildungen ist invertierbar über \(\mathbb F_3\) und respektiert den Unterkörper. Außerhalb des betroffenen Paarblocks bleibt alles unverändert. Dieses erste Beispiel beginnt bei \(q^2+2\) Zeilen.

## 3. Verstärkung: kein Ausgangsüberschuss und additiver Konfliktpreis

**C / gerechnet.** Verwende statt \(T_{11}\) den folgenden Neun-Zeilen-Kern:
\[
 T_9=\{0001,0112,0200,1012,1121,1202,2022,2101,2210\}.
\]

| Fixiertes Paar | Fehlende Werte |
|---|---|
| \(i,j\) | keine |
| \(i,u\) | 02 |
| \(i,v\) | 10 |
| \(j,u\) | 22 |
| \(j,v\) | 00, 10, 21 |
| \(u,v\) | 11, 20 |

**C.** Die gemischten Projektionen allein brauchen mindestens drei Zeilen wegen der drei verschiedenen Löcher auf \(jv\), und \(\{0221,1100,0020\}\) reicht. Der letzte \(uv\)-Test allein braucht zwei, etwa \(\{0011,0020\}\). Gemeinsam bilden \(jv=00,\ jv=10,\ ju=22,\ uv=11\) eine Viererclique: Die beiden ersten widersprechen sich in \(j\), sie widersprechen \(ju=22\) in \(j\) und \(uv=11\) in \(v\); \(ju=22\) und \(uv=11\) widersprechen sich in \(u\). Also mindestens vier. Die vier Zeilen \(\{0211,0220,1100,0020\}\) treffen alle Löcher.

**C.** Sei \(q=3^h\) und wähle eine additive Zerlegung \(\mathbb F_q=\mathbb F_3\oplus W\). Im vollständigen Array \((i,j,i+j,i+2j)\) sind die \(q^2/9\) Blöcke nach den \(W\)-Anteilen \(a,b\) von \(i,j\) gruppiert. Jeder Block enthält die neun Zeilen mit \(W\)-Tupel \((a,b,a+b,a+2b)\); ihre Unterkörperanteile laufen durch das kleine orthogonale Array. Für jede Paarprojektion bilden zwei verschiedene Blöcke auf disjunkte Paarkosets ab. Ersetze in beliebig vielen \(b_0\le q^2/9\) Blöcken die neun Zeilen durch die übersetzte Kopie von \(T_9\). Der Ausgangsbestand hat weiter exakt \(q^2\) Zeilen, und die fehlenden Paare sind exakt die übersetzten Lochlisten aus der Tabelle.

**C.** Die vier oben ausgezeichneten Lochfamilien sind auch **blockübergreifend** paarweise unverträglich: Innerhalb derselben Projektionsfamilie sind die verlangten Paare verschieden. Zwischen den Familien widersprechen sich die \(\mathbb F_3\)-Anteile wie im kleinen Beispiel, weil alle Übersetzungen in \(W\) liegen. Also gibt es eine Clique der Größe \(4b_0\). Die expliziten Ergänzungen aus dem kleinen Beispiel pro Block liefern zugleich die Obergrenzen. Damit sind die drei Preise genau \(3b_0,\ 2b_0,\ 4b_0\). Dies ist kein Verbot weiterer Konstruktionen; es ist ein exakter Reparaturpreis für diesen festgehaltenen Ausgangsbestand.

## 4. Globaler Budgetbezug und genauer offener Schritt für Lemma Z

**C.** Für ein echtes CA \(S\subseteq[q]^{q+2}\) nenne zwei beliebige Spalten \(u,v\) die Ankerspalten. Da jede \(uv\)-Fläche getroffen wird, kann man für jedes alte Wort \(x\in[q]^q\) genau eine Vertreterzeile aus \(S\) behalten. Der Kern \(T\) ist der Graph zweier Funktionen \(u(x),v(x)\), hat genau \(q^q\) Zeilen, und \(|S\setminus T|=d=|S|-q^q\). Alle Löcher von \(T\) werden also von diesen \(d\) Zeilen getroffen. Umgekehrt gibt jede Konfliktgraphfärbung eines solchen Kerns eine Ergänzung zu einem allgemeinen CA. Für festes Ankerpaar gilt daher exakt
\[
 \Delta(q,q+2,q)=\min_{u(\cdot),\,v(\cdot)}\chi\!\left(G(\operatorname{Graph}(u,v))\right).
\]
Diese Gleichheit ist feld- und linearitätsfrei und ohne Forderung nach Geradeneinfachheit. Sie ist eine Reformulierung, keine neue Schranke.

**C.** Halte in einem solchen Kern \(T\) zwei alte Achsen \(i,j\) neben \(u,v\) frei. Verschiedene Fixierungen \(w\) der übrigen \(q-2\) alten Koordinaten geben disjunkte Viererschnitte. Sei \(G_{i,j,w}\) der lokale Konfliktgraph der dort fehlenden Paarprojektionen. Jede Zusatzzeile gehört für dieses gewählte \(i,j\) zu genau einem \(w\). Also
\[
 d\ge\sum_w\chi(G_{i,j,w}).
\]
Dies gilt für jedes feste Paar \(i,j\); über verschiedene Paare darf man nicht addieren, weil dieselbe Zusatzzeile dann mehrfach vorkommt. Ein im Fenster \(d\le Cq^{q-2}\) hinreichendes Ziel wäre, für ein einziges Paar eine über \(w\) unbeschränkt wachsende mittlere Clique oder chromatische Zahl zu erzwingen.

**C.** Für die Anwendung auf die windschiefen Marken gilt der Rahmen (V1–V6) und die Auswahl aus Nr. 263; im Vergleich mit Nr. 268–270 zusätzlich \(h^2T=o(q^2)\), sofern der gleichstufige Anteil ausgesondert wird. In einer Marke mit Blattrichtungen \(i,j\) liegen die beiden Endpunkte in derselben \(ij\)-Fläche; sie unterscheiden sich tatsächlich in beiden Koordinaten. Werden **genau diese** \(i,j\) als Ankerspalten gewählt, gehören die Endpunkte zum selben alten Wort, und höchstens einer ist ein Vertreter. Also bezeugt jede solche Marke mindestens eine tatsächliche Zeile in \(S\setminus T\). Bei wechselndem Paar \(i,j\) wechselt dieser Kern. Bei festem Paar können viele Marken denselben Endpunkt beziehungsweise dieselbe Zusatzzeile bezeugen.

**Offen.** Was fehlt, ist ein Rückschluss von Marken auf **Löcher des fest gewählten Kerns**, deren Teilbelegungen sich innerhalb disjunkter Viererschnitte widersprechen. Eine leere Ecke, ein Fehlwert in einer Ursprungsfläche und ein ungetroffener Projektionswert des Kerns sind verschiedene Objekte. Dass ein Endpunkt gelöscht wurde, erzwingt beispielsweise nur dann ein bestimmtes Loch, wenn sein Projektionswert keine andere Vertreterzeile hat. Weder Nr. 270 noch die künstlichen Reparaturblöcke geben dafür ein globales Häufigkeitsbudget. Nr. 271 bleibt der separate bedingte Nachweis für einen gemeinsamen Syndromkern. Der sinnvolle nächste Versuch ist eine feste Wahl des Ankerpaars und eine quantitative Faserabschätzung: Wie viele windschiefe Marken können dieselben Projektionspflichten derselben ausgesonderten Zeile bezeugen? Kein weiterer lokaler Beispielbau und kein Anspruch auf einen Beweis von Lemma Z.

