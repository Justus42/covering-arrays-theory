# Fremdgegenlese: Stärke 5 – leere Paartabellen und Sternkriterium (Astra)

23.12.2026 · Opus (Claude Code) · Basis `8cf00e7` (main nach Merge #692) · Gelesener Blob von [`STAERKE5_2SAT_ASTRA.md`](STAERKE5_2SAT_ASTRA.md): `8aca9f9d2b7a4fbd6902c8071fd61d5b53fbcbd9`. Zeilenangaben „Z.“ beziehen sich auf diesen Blob.

Grundlage: [THEOREMS](../THEOREMS.md) Nr. 357–359, [Stärke 5](STAERKE5_FABLE.md), [Dreieck](STAERKE5_DREIECK_FABLE.md), [Gegenlese Dot zu Nr. 358](STAERKE5_GEGENLESE_DOT.md), [Gegenlese Dot zu Nr. 359](STAERKE5_DREIECK_GEGENLESE_DOT.md), [Satz A′](R4_MDS_MOONSHOT_FABLE.md#34-satz-a-für-tge5-mit-netzen-der-defizienz-t-3).
Eigener Prüfer: [`scripts/fernziel/staerke5_2sat/gegenlese_opus/`](../../scripts/fernziel/staerke5_2sat/gegenlese_opus/), geschrieben ohne Astras `check.py` zu lesen.

## Teil 1 – Urteil

**§§1–5 tragen. Ich finde keine ergebnisändernde Lücke.** Jede Paartabelle ist leer oder einelementig, der Test über den Oval-Ergänzungspunkt von $B_P(d)$ ist exakt, und das Sternkriterium mit Rekonstruktion ist vollständig bewiesen. Die Code-Aussagen in §4 und das RS-Beispiel in §5 stimmen. Es gibt fünf Präzisierungen (K1–K5), keine davon ändert eine Aussage. Der Code-Ausschluss bleibt offen, wie Astra schreibt.

| Aussage (Astra) | Urteil | Belegart und Bereich |
|---|---|---|
| §1 $B_P(d)$ ist $q$-Bogen, Ergänzungspunkt nur auf den Zusatzgeraden, höchstens einer | trägt | hergeleitet (Bruck $q>4$, Qvist $q$ ungerade); gerechnet $q=5,7$ alle Sterne, $q=11$ zwei Sterne, je alle Kreise $d$ |
| §2 $F(P,U)$ leer oder einelementig; exakte Formel über $s_{P,U}(d)$ | trägt | hergeleitet; gerechnet: Formel = direkte FL-Tabelle an allen geordneten Paaren ($q=5,7$), an zwei Sternen ($q=11$); dazu je $d$ und Klassenpaar „$d$-Teil von FL ⇔ Paar $=s(d)$“ (482 544 Feinprüfungen) |
| §3 Sternkriterium, Rekonstruktion | trägt | hergeleitet; gerechnet: Rekonstruktion = $\omega$ bis auf Umbenennung, $q=5,7$ alle Sterne, $q=11$ zwei |
| §3 Implikationsgraph | trägt, ist aber trivial (K2) | hergeleitet |
| §4 drei Bögen je nicht kollinearem Tripel, paarweiser Schnitt $\{V\}\cup\tau$ | trägt; gilt für jedes $OA(q^5;5,q+2,q)$, ohne $q\ge15$ (K3) | hergeleitet |
| §4 desarguessch: genau zwei Bögen je $\tau$ | trägt | hergeleitet über Segre; gerechnet durch vollständige Aufzählung aller $q$-Bögen der Form in $PG(2,q)$, $q=5,7,11$ |
| §4 Untergrenze $\lceil q^2/2\rceil\,(q^3(q+2)+1)/4$ leerer Tabellen | trägt (Überdeckungsschranke) | hergeleitet aus Sternkriterium, S5, Mantel; Arithmetik gerechnet $q=15,\dots,25$ |
| §5 gleiche Dreispaltenmarginalen, Ovalpunkte auf Gegengeraden | trägt; die Gleichheit der Marginalen gilt in jedem Code (K4) | hergeleitet; gerechnet RS $q=5,7,11,13$ |

Keine Aussage über Neuheit. Kein Tabellenwert, kein CAN-Ausschluss.

### 1. Rahmen und §1 (Z. 21–27)

Für $P$ ist $Z_P$ auf den $q-1$ Erzeugern außerhalb des Erzeugers von $P$ ein $OA(q^2;2,q-1,q)$, also ein Netz der Ordnung $q$ vom Grad $q-1$. Bruck (Defizienz 2, $q>4$, im Original geprüft von Dot) gibt die affine Ebene mit zwei Zusatzklassen. Die duale projektive Ebene $\Pi_P$ hat $1+q(q-1)+2q=q^2+q+1$ Punkte ($V$, die sichtbaren Punkte, die $2q$ Linien der Zusatzklassen) und ebenso viele Geraden ($q^2$ Kreise durch $P$, $q-1$ sichtbare Erzeuger, zwei Zusatzgeraden). Das stimmt mit Z. 23 überein.

$B_P(d)$ ist ein $q$-Bogen: Ein Kreis $z\ni P$ und $d\not\ni P$ haben höchstens zwei gemeinsame Punkte, und keiner liegt auf dem Erzeuger von $P$. Jeder sichtbare Erzeuger trägt $V$ und genau einen Punkt von $d$, die Zusatzgeraden nur $V$. Ein Ergänzungspunkt $R$ liegt nicht auf einem sichtbaren Erzeuger (Sekante durch $V$), also auf einer Zusatzgeraden. Eindeutigkeit: Ein zweiter Punkt $S$ läge auf mindestens $q-1\ge4$ Tangenten des Ovals $B_P(d)\cup\{R\}$, Qvist erlaubt bei ungeradem $q$ höchstens zwei. Das braucht keine Klassenwahl in $N$, wie Z. 27 sagt. Trägt.

### 2. §2 (Z. 29–45): Paartabelle leer oder einelementig

Ich habe jeden Schritt nachgerechnet.

1. **Der Kreis $z$.** Die $\kappa_U$-Linie von $d$ an $U$ überdeckt jeden zu $U$ nicht parallelen Punkt genau einmal, also $P$ genau einmal. Der Kreis $z$ ist von $d$ verschieden und trifft $d$ nur in $U$.
2. **Orientierung.** Ein FL-Vergleich für das Paar $(\kappa_P,\kappa_U)$ ist ein Tripel $(c,c_1,c_2)$ mit $c\ni P,U$, $c_1$ in der $\kappa_P$-Linie von $c$ an $P$ und $c_2\ne c$ in der $\kappa_U$-Linie von $c$ an $U$. Dann gilt $c_2\not\ni P$, denn $c_2$ trifft $c$ nur in $U$. Mit $d:=c_2$ ist $z=c$. Jeder Vergleich kommt also genau einmal bei $d=c_2$ vor. Flachheit ist in $(P,\kappa_P)\leftrightarrow(U,\kappa_U)$ symmetrisch, also genügt eine Orientierung (Z. 45).
3. **Oval.** Die Geraden durch $R$ in $\Pi_P$ sind die Zusatzgerade (trifft den Bogen nur in $V$) und die $q$ Kreise der $\kappa_P$-Linie von $z$. „Kein Kreis der Linie trifft $d$ zweimal“ heißt also „keine Sekante durch $R$“. Das ist gleichwertig damit, dass $R$ den Bogen ergänzt.
4. **Einelementigkeit je $d$.** Hat $B_P(d)$ den Ergänzungspunkt $R^*$, so ist $\kappa_P$ die Zusatzgerade von $R^*$. Die Gerade $R^*U$ geht nicht durch $V$. Sie ist also ein Kreis $z$ durch $P,U$, und weil durch $R^*$ keine Sekante geht, gilt $z\cap d=\{U\}$. Im Bruck-Gitter an $U$ liegen zwei unverbundene Kreise in genau einer gemeinsamen Linie (Linien verschiedener Klassen schneiden sich in genau einem Kreis). Das liefert genau ein $\kappa_U$. Jedes andere $\kappa_U'$ gibt einen Kreis $z'\ne z$ durch $U$, und $z'$ trifft die Zusatzgerade in einem anderen Punkt, weil $U$ nicht auf ihr liegt. Also ist die Menge $S_d$ der für $d$ zulässigen Paare $\{s(d)\}$ oder leer, und $F(P,U)=\bigcap_dS_d$.

Die Formel in Z. 37–43 und die Zeugenbeschreibung in Z. 45 (ein vollständiger $q$-Bogen oder zwei Kreise mit verschiedenem $s$) stimmen. „Vollständig“ ist hier gleichwertig mit „nicht zu einem Oval ergänzbar“, weil nach §1 nur Punkte der Zusatzgeraden in Frage kommen. Trägt.

### 3. §3 (Z. 47–57): Sternkriterium

**Hinrichtung.** Nr. 359, SY (a): Die ω-Klassen sind paarweise flach. Trägt.

**Rückrichtung, gleiche Klasse an $P$.** Sind $P,U,U'$ paarweise nicht parallel, so liegt genau einer der $q$ Kreise durch $U,U'$ auch auf $P$. Es bleibt also ein $d\ni U,U'$ mit $d\not\ni P$. Der Punkt $R^*(d)$ hängt nur von $B_P(d)$ ab, nicht von $U$. Er legt die $\kappa_P$-Komponente von $F(P,U)$ und von $F(P,U')$ fest. Der parallele Fall geht über einen dritten Erzeuger, denn es gibt $q\ge5$ Erzeuger. Trägt.

**Rekonstruktion.** Die $q$ Punkte der gewählten Zusatzgeraden sind die neuen Symbole. Ich prüfe den Kern des Arguments: Ist $U$ nicht parallel zu $P$ und $r$ ein neues Symbol, so sind die Kreise durch $U$ mit Symbol $r$ genau die $\kappa_U$-Linie von $z_r$. Dabei ist $z_r$ der Kreis durch $P,U$ auf der Geraden $rU$. Begründung: Ein $d\ni U$, $d\not\ni P$ liegt in einer $\kappa_U$-Linie $\ell$, und diese enthält genau einen Kreis $z$ durch $P$. Nach §2 ist dann $R^*(d)$ der Punkt von $z$ auf der Zusatzgeraden. Zwei verschiedene Kreise mit zwei gemeinsamen Punkten haben einen gemeinsamen Punkt $U$ außerhalb des Erzeugers von $P$. Haben sie dasselbe Symbol, liegen sie in einer Linie an $U$ und treffen sich nur dort. Widerspruch. Der Rest ist die Farbform von (E), die Dot geprüft hat (Gegenlese Nr. 359, §1). Trägt.

**K1 (niedrig, redaktionell).** Z. 53 „Der Punkt ist unabhängig von der Wahl von $U$“: Der Grund ist, dass $R^*(d)$ allein von $B_P(d)$ abhängt. Ein Halbsatz dazu würde dem Leser helfen.

**K2 (niedrig, Einordnung).** Der Implikationsgraph in Z. 57 ist richtig, aber entartet. Weil jede nicht leere Tabelle einelementig ist, legt sie **beide** Variablen fest. Die SY′-Instanz ist also schon durch Einheitspropagation entschieden: Die Ketten des Implikationsgraphen haben nie mehr als eine Kante Information. „Zwei Pfade der Länge 2 innerhalb derselben Tabelle“ ist das Standardzertifikat einer vollständig verbotenen Tabelle, kein eigener Befund. Für Dots Vorschlag (Gegenlese Nr. 359, Teil 2, Punkt 1) heißt das: Statt 2-SAT auf $2q^2$ Literalen genügt ein Stern, nämlich $q^3-q^2$ Ovaltests zu je $O(q^2)$ Vergleichen in $\Pi_P$. Das sind $O(q^5)$ Vergleiche plus die Bruck-Gitter an den $q^2-q$ Nachbarn, statt $O(q^7)$ für die volle FL-Tabelle.

### 4. §4 (Z. 59–75): drei Außenwortfamilien

- **Bögen.** Die Wörter aus $A_W$ (durch $X,Y$, nicht durch $W$) sind die Kreise von $N(X,Y)$ außerhalb von $W$. $A_X$ und $A_Y$ liefern Bögen in derselben Ebene $\Pi$ über $Z$, denn das Netz $Z$ auf $J$ ist für alle drei Fastebenen dasselbe, und Bruck ist eindeutig (Dot, K2 zu Nr. 358). Zwei Wörter aus verschiedenen Familien teilen genau einen Fixpunkt, also höchstens drei $J$-Stellen. Trägt.
- **Bijektion auf das Komplement.** Zu drei Spalten $T\subset J$ und $\tau\in[q]^3$ gibt Stärke 5 (zwei Fixpunkte plus $T$) genau ein Wort. Es liegt genau dann in $Z$, wenn $\tau$ zur Projektion von $Z$ gehört. Die Projektion von $Z$ ist injektiv, denn zwei Wörter aus $Z$ stimmen auf $J$ höchstens einmal überein. Die kollinearen Tripel sind genau die Geraden außerhalb von $V$, also die Wörter aus $Z$. Trägt.
- **Drei Bögen je $\tau$.** Die drei Wörter über $\tau$ stimmen paarweise genau auf $T$ überein, also schneiden sich ihre Bögen paarweise genau in $\{V\}\cup\tau$. Ein Bogentripel bestimmt $\tau$ und damit $T$, also wird nichts doppelt gezählt. Trägt.

**K3 (niedrig, Bereich).** Die Aussage über die drei Bögen braucht nur ein Index-1-$OA(q^5;5,q+2,q)$ und Bruck ($q\ge5$). Die Einschränkung „ungerades $q\ge15$“ in der Übersichtszeile (Z. 14) ist nicht nötig. Sie stört nicht.

**Desarguesscher Spezialfall (Z. 67).** Einen Kegelschnitt durch $V$ beschreibt man ohne $Y^2$-Term. Die Tangente in $V$ ist $\delta X+\zeta Z=0$, wobei $\delta,\zeta$ die Koeffizienten von $XY$ und $YZ$ sind. Für die Tangente $x=0$ ($\zeta=0$) liegt der sichtbare Teil auf $y=a+bx+c/x$, für die Ferngerade ($\delta=0$) auf $y=a+bx+cx^2$. Die Zuordnung „Tangente $x=0$ ↔ Ergänzung auf der Ferngeraden“ stimmt mit §5 überein. Je Tangente legt ein nicht kollineares $\tau$ den Kegelschnitt fest. Das ergibt zwei Bögen, der Code braucht drei paarweise verschiedene. Das ist die punktweise Form von Satz A′ und trägt. Ich habe das ohne Segre nachgerechnet: In $PG(2,q)$ gibt es für $q=5,7,11$ genau $2(q-1)q^2$ Bögen dieser Form (200, 588, 2420). Es sind genau die Projektionen der beiden RS-Familien, jeder hat genau einen Ergänzungspunkt, und jedes nicht kollineare $\tau$ liegt in genau zwei.

**Untergrenze (Z. 69–75).** Jeder Punkt liegt in einer leeren Tabelle, eine Tabelle deckt zwei Punkte, also mindestens $\lceil q^2/2\rceil$ leere Tabellen je nicht ergänzbare Fastebene. Mit N3 (Mantel) ergibt sich die Formel. Für $q=15$ sind das $113\cdot14\,344=1\,620\,872$, nachgerechnet. Zum Vergleich: Ein Code hat $6\binom{q+2}{4}q^4$ Paartabellen, für $q=15$ sind das $722\,925\,000$. Die Schranke deckt also etwa 0,2 % davon ab. Sie ist richtig, aber weit von einer Zahl entfernt, die eine obere Schranke treffen könnte. Trägt.

### 5. §5 (Z. 77–90): RS-Modell

Die Formen $y=a+bx+cx^2$ und $y=a+bx+c/x$ mit $c\ne0$ habe ich nachgerechnet. Durch $x$ zu teilen ist auf $J=\mathbb F_q^\times$ eine Umbenennung der Symbole je Spalte. Homogen ist die zweite Familie $XY=aXZ+bX^2+cZ^2$. Sie trifft $Z=0$ in $V$ und $[1:b:0]$ und trifft $X=0$ nur in $V$. Damit ist das Oval richtig, ebenso die Gegenrichtung für die Quadratiken. Die Differenz $\pm q^2(q-1)$ stimmt. Mein Prüfer bestimmt die beiden Klassen von $Z$ kombinatorisch (Gitter aus Wortvergleichen) und benennt sie erst danach („gleiches $a_1$“ ↔ $x=0$, „gleiches $a_2$“ ↔ Ferngerade). Trägt.

**K4 (mittel, Einordnung).** Die bedingungslose Gleichheit der Dreispaltenmarginalen ist kein Zufall des RS-Modells. Sie folgt aus der Bijektion in §4 und gilt in jedem Index-1-$OA(q^4;4,q+1,q)$ für beide Familien und in jedem Code für alle drei. Die Marginale jeder Familie ist die Indikatorfunktion des Komplements der $Z$-Projektion, also eine Funktion von $Z$ allein. Auch die gegenläufigen Klassenrichtungen sind allgemein: Sind beide Schichten von $D$ ergänzbar, so erzwingt Lemma NC (Nr. 358, $q\ge15$) sie. Das RS-Modell zeigt nur, dass dieses Bild schon für $q<15$ und ohne NC eintritt. Astras Schlusssatz in Z. 90 bleibt richtig, lässt sich aber schärfer fassen: **Keine Statistik aus Projektionen einzelner Wörter auf höchstens drei $J$-Spalten trägt Information über $Z$ hinaus, in keinem Code.** Ein Argument für Ergänzungspunkte muss die volle Bogenstruktur eines Worts benutzen oder Wörter verschiedener Familien gemeinsam mit den Linien von $Z$.

**K5 (niedrig).** In Z. 7 ist von einer „Stärke-4-Ableitung“ die Rede. Gemeint ist ein $D_X$, also ein $OA(q^4;4,q+1,q)$ mit **zwei** Fixpunkten und zwei Familien, nicht ein Dreierschnitt mit drei Familien. In §5 ist das richtig gesagt, in der Einleitung könnte man es klarer sagen.

### 6. Eigener Prüfer

[`check.py`](../../scripts/fernziel/staerke5_2sat/gegenlese_opus/check.py) nutzt nur die Standardbibliothek. Astras `check.py` habe ich nicht gelesen, nur seine Ausgabe und Prüfsummen. Polynomkoordinaten dienen nur zum Erzeugen der Modelle und als Positivkontrolle.

- **Gitter.** An jedem Punkt wird der Graph „unverbunden“ auf $Z_P$ aus Wortvergleichen gebaut. Geprüft wird, dass er der Turmgraph $q\times q$ ist (genau zwei Klassen, Linien verschiedener Klassen schneiden sich in einem Kreis). Das gilt an allen Punkten für $q=5,7,11$.
- **Ebene $\Pi_P$.** Sie wird explizit als Inzidenzstruktur gebaut und auf die Axiome geprüft (jedes Punktpaar liegt auf genau einer Geraden). Das geschieht an allen Punkten für $q=5,7$ und an einem Punkt für $q=11$.
- **Ovalpunkte.** Für jeden Kreis $d$ außerhalb von $Z_P$ werden **alle** Punkte von $\Pi_P$ außerhalb des Bogens getestet, nicht nur die Zusatzgeraden. Ergebnis: Jeder $B_P(d)$ ist ein Bogen und hat genau einen Ergänzungspunkt, und dieser liegt auf einer Zusatzgeraden.
- **§2.** Für jedes geordnete Paar $(P,U)$ wird die FL-Tabelle direkt aus $(1,1,2)$-Tripeln berechnet und mit $\bigcap_dS_d$ verglichen. Zusätzlich wird für jedes $d$ und jedes der vier Klassenpaare die direkte Bedingung „alle Kreise der $\kappa_P$-Linie von $z(d,\kappa_U)$ treffen $d$ höchstens einmal“ gegen „Paar $=s(d)$“ geprüft. Das testet auch die drei nicht flachen Paare je $d$.
- **§3.** Aus einem Stern wird die neue Spalte rekonstruiert. Geprüft wird die Stärke 3 mit jedem Paar alter Spalten und die Gleichheit mit dem Leitkoeffizienten bis auf Umbenennung. Als Negativkontrolle wird ein Symbol verändert, und die Stärke 3 muss verletzt sein.
- **§§4–5.** Im RS-Modell der Länge $q+1$ werden beide Familien geprüft: Bogen, eindeutiger Ergänzungspunkt, Zusatzgerade und deren Benennung. Für alle Tripel von $J$-Spalten wird die Bijektion auf das Komplement der $Z$-Projektion geprüft, ebenso dass gepaarte Wörter auf allen $q+1$ Spalten genau dreimal übereinstimmen ($q=5,7,11,13$). Für $q=5,7,11$ werden zusätzlich alle $q$-Bögen der Form aufgezählt.

Ausgabe ([`output.txt`](../../scripts/fernziel/staerke5_2sat/gegenlese_opus/output.txt)):

```text
q=5 Fastebene: Sterne=25, Ebenen=25, Boegen=2500, Feinpruefungen=40000, FL-Tabellen direkt=500
q=7 Fastebene: Sterne=49, Ebenen=49, Boegen=14406, Feinpruefungen=345744, FL-Tabellen direkt=2058
q=11 Fastebene: Sterne=2, Ebenen=1, Boegen=2420, Feinpruefungen=96800, FL-Tabellen direkt=220
q=5 RS-Ableitung: Spaltentripel=4, q-Boegen=200
q=7 RS-Ableitung: Spaltentripel=20, q-Boegen=588
q=11 RS-Ableitung: Spaltentripel=120, q-Boegen=2420
q=13 RS-Ableitung: Spaltentripel=220, q-Boegen=nicht aufgezaehlt
q=15: nicht ergaenzbare Fastebenen >= 14344, leere Tabellen >= 1620872, Tabellen insgesamt 722925000
...
OK 0
```

```sh
cd scripts/fernziel/staerke5_2sat/gegenlese_opus
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
```

Ich habe auch Astras Reproduktion ausgeführt (`sha256sum -c` 3/3, `./run_all.sh | diff -u output.txt -` leer, 6,3 s).

**Was die Rechnung nicht prüft.** Der Zweig „$F=\varnothing$“ der Formel in §2 kommt an keinem echten Objekt vor. Bis $q=9$ ist jede Fastebene ergänzbar, und in $PG(2,q)$ hat jeder $q$-Bogen der Form einen Ergänzungspunkt. Für $q=5,7,11$ habe ich das oben durch Aufzählung bestätigt. Er steht also allein auf dem Handbeweis, der eine reine Mengenlogik ist ($\bigcap_d$ von höchstens einelementigen Mengen). Nicht desarguessche Ableitungen, Bruck, Qvist und Segre über die gerechneten $q$ hinaus prüft die Rechnung nicht.

Lauf `STAERKE5-2SAT-GEGENLESE-OPUS`, 23.12.2026. Ziel $CA(q^5;5,q+2,q)$, hier Modellprüfung der Lemmata, kein Suchlauf. Deterministisch, kein Seed. Python 3.13.18, Intel Xeon 2,10 GHz, ein Thread. Erstlauf 7,0 s, Reproduktion 9,3 s (bytegleich), zusammen 16,3 s, mit Astras Reproduktion 22,6 s. Keine Züge, kein Bestwert. Belegart: Modellrechnung (Positivkontrollen, eine Negativkontrolle durch Mutation) und Fremdgegenlese der Handbeweise. Kein Eintrag in RUN_LOG laut Auftrag.

## Teil 2 – Was sich ergibt (vermutet, keine ausgeführten Beweise)

**Gezielte Frage:** Kann die Struktur eines $(q+2,q^5,q-2)_q$-Codes leere Paartabellen in den Fastebenen eines Dreierschnitts verbieten?

**Kurzantwort: nein, nicht in dieser Form.** Der Code **erzwingt** solche Tabellen: Nach S5 ist eine der drei Fastebenen $N(X,Y)$, $N(X,W)$, $N(Y,W)$ nicht ergänzbar. Nach dem Sternkriterium hat dann ihr Stern am dritten Punkt eine leere Tabelle. Alle drei Sterne leer-frei zu beweisen hieße schon, den Code auszuschließen. Erreichbar wäre höchstens, eine **Sorte** von Zeugen zu verbieten. Daran hängen die drei Punkte.

1. **Typenbild eines Dreierschnitts (Skizze aus Sternkriterium, Folgerung 4 und Lemma NC von Nr. 358, $q\ge15$).** Sei $\delta\in\{0,1,2\}$ die Zahl der ergänzbaren Fastebenen am Dreierschnitt und $a,b$ die Zusatzgeraden von $\Pi(Z)$. Eine ergänzte Ebene, etwa $N(X,Y)$ mit ω-Gerade $a$ bei $W$, verbietet über K″ in $D_X$ und $D_Y$ jeden Ergänzungspunkt der Familien $A_X$, $A_Y$ auf $a$. Daraus folgt vermutlich ohne weitere Arbeit:
   - Bei $\delta\ge1$ haben die beiden anderen Sterne nur Zeugen vom Typ ⊥ (vollständiger $q$-Bogen) oder vom Typ $\kappa_U$-Widerspruch (zwei Bögen durch $U$ mit Ergänzungspunkt auf $b$, aber verschiedener Klasse an $U$). Zeugen vom Typ „Mischung von $a$ und $b$“ gibt es dort nicht.
   - Bei $\delta=2$ ist der dritte Stern ganz leer: alle $q(q-1)$ Tabellen, mit $q^2(q-1)$ ⊥-Zeugen.
   - Nur bei $\delta=0$ kommen alle drei Typen vor.

   Ein Verbot müsste also ⊥ **und** $\kappa_U$-Widersprüche ausschließen. Die vorhandenen Hebel K″ und NC wirken nur von schon ergänzten Nachbarn aus und schließen Ergänzungspunkte aus. Sie **erzeugen** ⊥, sie verbieten es nie. Das ist dieselbe Richtung wie in Dreieck §6 und §7: Die Technik kann Konzentration ausschließen, nicht herstellen.

2. **Hindernis ⊥: fehlende Starrheit von Ovalen außerhalb von $PG(2,q)$ (vermutet).** Die Kopplung der drei Familien in §4 ist genau: Über jedem nicht kollinearen $\tau$ schneiden sich drei Bögen paarweise in $\{V\}\cup\tau$, also in vier Punkten, und alle haben dieselben zwei Tangenten in $V$. Sind zwei davon zu Ovalen auf derselben Zusatzgeraden ergänzbar, so haben die beiden Ovale vier gemeinsame Punkte und eine gemeinsame Tangente. In $PG(2,q)$ ist das unmöglich (Kegelschnitt durch fünf Bedingungen). Daher kommt der Ausschluss desarguesscher Dreierschnitte. Dass ⊥ dort nicht vorkommt, ist Segre (jeder $q$-Bogen liegt auf einem Kegelschnitt), für $q\le11$ durch die Rechnung oben bestätigt. In nicht desarguesschen Ebenen gibt es keine solche Starrheit. Nach der [Literaturwache](GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf) gibt es dort vollständige 9-Bögen (Hall, Hughes). Das ist das eigentliche Hindernis gegen ein Verbot von ⊥. Prüfbarer nächster Schritt: In einer nicht desarguesschen Ebene ungerader Ordnung $q\ge15$ (Hall-Ebene der Ordnung 25) für jede Wahl von Punkt $V$ und Geradenpaar $a,b$ durch $V$ und für jedes Tripel $\tau$ alle $q$-Bögen durch $\{V\}\cup\tau$ mit Tangenten $a,b$ zählen. Gesucht ist das Maximum, genauer die Höchstzahl von Bögen, die sich paarweise genau in $\{V\}\cup\tau$ schneiden. Die Aufzählung mit Bitmasken, wie in meinem Prüfer für $q\le11$, ist dort vermutlich machbar. Ist sie bei jeder Wahl höchstens 2, so scheidet diese Ebene als $\Pi(Z)$ eines Codes aus, punktweise wie bei Satz A′. Das ist der lokale Ersatz für „Auftrag 2“ in Satz A′ (Ordnung 9), jetzt im Bereich $q\ge15$.

3. **Hindernis $\kappa_U$-Widerspruch: Er lebt im Viererschnitt (vermutet).** Eine Tabelle $F_{AB}(C,D)$ gehört genau zu einem Viererschnitt $\{A,B,C,D\}$. Die sechs Tabellen eines Viererschnitts bilden einen $K_4$ auf seinen vier Dreierschnitten. Die drei Tabellen an der Ecke $Z(A,B,C)$ kommen genau aus den drei Fastebenen dieses Dreierschnitts. Die $\kappa_P$-Komponente lässt sich in $\Pi(Z(A,B,C))$ allein ablesen, die $\kappa_U$-Komponente nur im Nachbarschnitt $Z(\cdot,\cdot,D)$. Ein Verbot von $\kappa_U$-Widersprüchen müsste also zwei Ebenen $\Pi(Z(A,B,C))$ und $\Pi(Z(A,B,D))$ koppeln. Dafür gibt es bisher kein Werkzeug. Die einzige bekannte Kopplung, Lemma NC, braucht eine volle Ergänzung. Eine lokale Fassung wäre: Zwei nicht leere Tabellen an derselben Ecke legen verschiedene Klassen fest, auch ohne globale Ergänzung. Diese Fassung ist ungeprüft und vielleicht falsch. Wäre sie wahr, hätte jeder Viererschnitt mindestens zwei leere Tabellen unter sechs, insgesamt also mindestens $2\binom{q+2}{4}q^4$. Das ist ein Drittel aller Tabellen und weit mehr als Astras Untergrenze. Dann wäre der Weg „obere Schranke für leere Tabellen“ (Z. 75) der aussichtsreichere. Er bräuchte allerdings eine Zählung, die nicht leere Tabellen von unten beschränkt. Nach Dreieck N1 und §6.3 liefern die bekannten Summen nur obere Schranken.

## HANDOVER

```text
branch: claude/gallant-ritchie-eq0280 (von main 8cf00e7)
commit: siehe PR
target: CA(q^5;5,q+2,q), q ungerade >= 15 (Theorie, Fremdgegenlese STAERKE5_2SAT_ASTRA.md, Blob 8aca9f9)
ergebnis: §§1-5 tragen; F(P,U) leer oder einelementig, Ovaltest exakt, Sternkriterium und Rekonstruktion bewiesen;
  §4 (drei Boegen je tau, desarguessch zwei) und §5 (RS) korrekt; K1-K5 Praezisierungen, keine Aussage geaendert
live_record: keiner
run_log (letzte 3, unveraendert): GEGENLESE-SY | STAERKE5-2SAT | LEMMA-Z-NELSON
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff origin/main -- verifiers/ leer;
  eigener Pruefer OK 0 Fehler, Repro bytegleich; Astra-Repro bytegleich
files: 5 neu (docs/fernziel/STAERKE5_2SAT_GEGENLESE_OPUS.md, gegenlese_opus/{check.py,run_all.sh,output.txt,SHA256SUMS})
  / 0 geaendert / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab);
  Sitzungsbranch; kein Suchlauf; Budget Erstlauf 7,0 s, Repro 9,3 s, Astra-Repro 6,3 s, gesamt 22,6 s;
  q=11 nur zwei Sterne, q=13 nur RS ohne Bogenaufzaehlung; F=leer-Zweig an keinem echten Objekt testbar
unverified: Teil 2 Punkte 1-3 (vermutet, Skizze bzw. offen); Bruck, Qvist, Segre ueber q=5,7,11 hinaus (Literatur);
  Handbeweise §§1-5 jetzt fremd gegengelesen (Belegart C -> B ueber Abnahme zu entscheiden)
repro: cd scripts/fernziel/staerke5_2sat/gegenlese_opus && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): cf0c995fc29ff9f83493eacda76a445213d05d664f7e9a2f2254da69b6ed21a4
decision_question: Was zuerst?
  A: Sternkriterium + §2 als B eintragen (Nr. 360); keine Formel fuer CAN, kein Tabellenwert betroffen.
  B: Teil 2 Punkt 2 rechnen (q-Boegen durch V+tau in Hall(25)); bei Maximum 2: Hall(25) als Pi(Z) ausgeschlossen,
     kein CAN-Wert, Vorhersage keine.
  C: lokale NC-Fassung (Punkt 3) pruefen; bei Erfolg >= 2 leere Tabellen je Viererschnitt; kein Tabellenwert.
```
