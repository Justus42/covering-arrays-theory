# Stärke 5: volle Lokalform an den bekannten Schicht-Kandidaten (Halbkörper-Ebene 27, Coulter–Matthews 81)

23.12.2026 · Opus (Claude Code) · Basis `0af0b48` (main nach Merge #716; Auftrag auf Stand `1bc2fe9`) · Lauf `STAERKE5-LOKALFORM-OPUS`

Grundlage: [THEOREMS](../THEOREMS.md) Nr. 364 (Satz L, Lokalform L3, Reduktion (D3)), Nr. 367 (PG(2,8): Zählstufen ohne Lokalform), Nr. 368 (Schichten außerhalb von PG(2,q)); [Schicht (Fable)](STAERKE5_SCHICHT_FABLE.md) (Satz E, H, P, Schichtenkarte), [BZ (Fable)](STAERKE5_BZ_FABLE.md) (Netze, Familien, Lokalformen), [ohne (E)](STAERKE5_OHNE_E_FABLE.md) §2 (Begriffe, Folgerung S).
Code: [`scripts/fernziel/staerke5_lokalform/`](../../scripts/fernziel/staerke5_lokalform/), [Ausgabe](../../scripts/fernziel/staerke5_lokalform/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_lokalform/SHA256SUMS).

## Ergebnis

**Keiner der Kandidaten trägt eine Lokalform, aber nicht an der erwarteten Stelle.** In der Halbkörper-Ebene `tw27` fehlt nicht erst die dritte Familie, sondern schon die erste. Jede der 27 Lagen mit Schicht hat genau 1458 Bögen der Form und genau zwei Schichten. Die beiden sind verträglich, also eine Teilfamilie der Größe 2; eine Familie bräuchte 26 Schichten, eine Lokalform 78. Dasselbe gilt in der dualen Ebene `tw27d`. In der Coulter–Matthews-Ebene der Ordnung 81 ist die volle Aufzählung nicht machbar: Der Schätzer gibt etwa $2{,}4\cdot10^{25}$ Suchknoten für die Bögen durch **ein** Punktpaar. Ich habe deshalb einen begründeten Ausschnitt $\mathcal A$ vollständig gerechnet: eine Ansatzklasse, die in $PG(2,q)$ alle Bögen der Form enthält, dazu alle Bögen mit Symmetrie unter Untergruppen der Ordnung 4, 5 oder mehr der Skalierungen und unter dem Frobenius. In $\mathcal A$ gibt es 6642 Bögen und genau **eine** Schicht (die aus Satz P), also wieder keine Familie.

**Wo es scheitert.** Die Positivkontrollen $PG(2,q)$, $q=5,7,9,27$, scheitern so, wie der Auftrag es für `tw27` erwartet hat: Es gibt genau zwei Familien, sie sind verträglich, und die dritte fehlt. $PG(2,8)$ scheitert ebenfalls an der dritten Familie, aber mit zehn Familien und 5950 Schichten (Nr. 367 bestätigt). In allen Kandidaten **ungerader** Ordnung gilt etwas Stärkeres, und das ist die gemeinsame Stelle: Es gibt höchstens $2(q-1)$ Schichten, sie sind paarweise bogenfremd, und ihr Verträglichkeitsgraph zerfällt in höchstens zwei Cliquen. Eine Lokalform verlangt $3(q-1)$ paarweise bogenfremde Schichten. Ein allgemeiner Beweis könnte also an einer **Schichtschranke** ansetzen (§6):

> **(SS)** In einer Lage einer projektiven Ebene ungerader Ordnung $q$ gibt es höchstens $2(q-1)$ paarweise bogenfremde Schichten.

(BZ) ⇒ (SS) ⇒ (D3). (SS) ist schwächer als (BZ), weil nur Bögen in Schichten zählen, und $PG(2,8)$ mit 70 paarweise bogenfremden Schichten zeigt, dass ein Beweis die Ungeradheit benutzen muss. (SS) ist eine Vermutung, gestützt durch die Rechnungen hier; in der Coulter–Matthews-Ebene nur am Ausschnitt.

| Aussage | Belegart | Bereich |
|---|---|---|
| Positivkontrolle: Bögen der Form, Schichten, Familien, Familienpaare, Lokalformen in $PG(2,q)$: $q=5$: 200, 8, 2, 1, 0; $q=7$: 588, 12, 2, 1, 0; $q=9$: 1296, 16, 2, 1, 0; $q=27$: 37 908, 52, 2, 1, 0 | Rechnung, vollständig (eigene Programme; $q=27$ über ein Punktpaar und $E_V$, Regularität geprüft) | eine Lage; in $PG(2,q)$ sind alle Lagen gleichwertig |
| Positivkontrolle Nr. 367: $PG(2,8)$ hat 4480 Bögen, 5950 Schichten, 10 Familien, genau ein verträgliches Familienpaar, keine Lokalform | Rechnung, vollständig; stimmt mit Nr. 367 (B-r) überein | $q=8$ |
| `tw27`, `tw27d`: Die 27 Lagen $((\infty),\{\ell_\infty,[x=c]\})$ bilden eine Bahn unter den Elationen mit Achse $\ell_\infty$ | Rechnung (702 Elationen aus der Geradenliste) | $q=27$ |
| `tw27`, `tw27d`, jede dieser 27 Lagen: durch das Punktpaar (Gerade 0, Pos. 0), (Gerade 1, Pos. 0) genau 2 Bögen; $\lvert E_V\rvert=729$ wirkt regulär auf den Paaren der Geraden 0, 1; also $N_{\rm Form}=1458$ | Rechnung, vollständig ($2{,}73\cdot10^8$ Suchknoten; $E_V$ aus der Geradenliste) | $q=27$ |
| `tw27`, `tw27d`: genau 2 Schichten, verträglich, bogenfremd; größte Teilfamilie 2 (Familie braucht 26); keine Familie, keine Lokalform. Jedes Punktpaar in genau 2 Bögen (Lokalform braucht 78) | Rechnung, vollständig (exakte Suche aller Schichten, jede direkt geprüft) | $q=27$ |
| `tw27`, übrige 286 119 Lagen: keine Schicht, also keine Lokalform | übernommen aus der Schichtenkarte Nr. 368 (B-r), hier nicht nachgerechnet | $q=27$ |
| Coulter–Matthews-Ebene $\Pi(x^{14})$, $q=81$: die 81 Lagen $((\infty),\{\ell_\infty,[x=c]\})$ bilden eine Bahn unter $(x,y)\mapsto(x+s,y)$ | Rechnung (vier Erzeuger an der Geradenliste geprüft) | $q=81$ |
| Volle Aufzählung in Ordnung 81 nicht machbar: etwa $2{,}4\cdot10^{25}$ Suchknoten je Punktpaar (ebenso in $PG(2,81)$) | Schätzung (Knuth-Schätzer, 3000 Abstiege; an `tw27` geprüft: geschätzt $2{,}73\cdot10^8$, gezählt $2{,}726\cdot10^8$) | $q=81$ |
| Ansatzklasse $K$: $g(x)=\kappa f(x-a)+\lambda x^e+b$. In $PG(2,q)$, $q=5,7,9$, ist $K$ gleich der Menge aller Bögen der Form; in $PG(2,81)$ enthält $K$ genau $2q^2(q-1)$ Bögen | Rechnung, vollständig (gegen die volle Liste bzw. Zählung in $K$) | $q=5,7,9,81$ |
| In $\Pi(x^{14})$ liefert $K$ genau 6642 Bögen: die 6561 Bögen $-f(x-a)+b$ aus Satz P und die 81 Konstanten $y=b$. Insbesondere ist $\kappa f(x-a)+b$ für $\kappa\notin\{0,1\}$ nur bei $\kappa=-1$ ein Bogen, und $f(x-a)+\lambda/x+b$ (Gegenstück der zweiten Familie von $PG(2,q)$) für kein $\lambda\ne0$ | Rechnung, vollständig in $K$ ($4{,}15\cdot10^7$ Funktionen); „insbesondere“: Argument über Polynomgrade (§5.2) | $q=81$ |
| In $\Pi(x^{14})$: Bögen der Form, die unter einer Skalierung $(x,y)\mapsto(ux,u^{14}y)$ der Ordnung $d\in\{4,5,8,10,16,20,40,80\}$ fest bleiben: genau 2 ($-f$ und $0$); unter dem Frobenius $(x,y)\mapsto(x^3,y^3)$: genau 12, alle in $K$ (Konstanten und $-f(x-a)+b$ mit $a,b\in GF(3)$) | Rechnung, vollständige Suche für diese Untergruppen; $d=2$ und $x\mapsto x^9$ nicht gerechnet (Schätzung $10^{15}$ bzw. $5\cdot10^{13}$ Knoten) | $q=81$ |
| Ausschnitt $\mathcal A$ (Hülle aller gefundenen Bögen unter Verschiebung in $y$, Skalierung, Frobenius): 6642 Bögen, genau 1 Schicht, größte Teilfamilie 1, keine Familie; jedes Punktpaar in 1 oder 2 Bögen von $\mathcal A$ (Lokalform braucht 240) | Rechnung, vollständig in $\mathcal A$; **global offen** | $q=81$ |
| Gemeinsame Stelle: In allen Kandidaten ungerader Ordnung höchstens $2(q-1)$ Schichten, paarweise bogenfremd, Verträglichkeitsgraph höchstens zwei Cliquen | Zusammenfassung der Rechnungen; für Ordnung 81 nur in $\mathcal A$ | $q=5,7,9,27$, `tw27`, `tw27d`, $\mathcal A$ |
| (SS) ⇒ (D3); (BZ) ⇒ (SS); (SS) gilt nicht für $q=8$ (70 bogenfremde Schichten) | Argument (§6, drei Zeilen); $q=8$ Rechnung | — |
| (SS) für ungerades $q$ | Vermutung (C), gestützt durch die Rechnungen | offen |

Keine Aussage über Neuheit. Kein Tabellenwert, kein CAN-Wert. Laut Auftrag kein Eintrag in THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE.

**Was das Ergebnis nicht ist.** Kein Ausschluss eines Codes und kein Beweis von (D3), (SS) oder (BZ). Für die Coulter–Matthews-Ebene ist nur gezeigt, dass der Ausschnitt $\mathcal A$ keine Familie enthält; Bögen ohne Symmetrie außerhalb von $K$ sind nicht ausgeschlossen. Die optionale Halbkörper-Ebene der Ordnung 81 oder 125 ist nicht gerechnet (§5.4).

## 1. Fragestellung und Stufen

Begriffe wie in [ohne (E)](STAERKE5_OHNE_E_FABLE.md) §2 und [BZ](STAERKE5_BZ_FABLE.md) (`bz.py`, `zaehlung`): Eine **Lage** ist $(\Pi,V,\{A,B\})$; die übrigen $q-1$ Geraden durch $V$ sind sichtbar. Ein **Bogen der Form** wählt auf jeder sichtbaren Geraden einen Punkt $\ne V$, keine drei kollinear. Eine **Schicht** sind $q^2$ Bögen, je zwei mit höchstens einem gemeinsamen Punkt; zwei Schichten sind **verträglich**, wenn Bögen aus beiden höchstens zwei Punkte teilen; eine **Familie** sind $q-1$ paarweise verträgliche Schichten; ein **verträgliches Familienpaar** teilt über Kreuz höchstens drei Punkte; eine **Lokalform** L3 sind drei paarweise verträgliche Familien.

Die Prüfung läuft in Stufen; jede ist notwendig für die nächste:

| Stufe | Inhalt | Lokalform verlangt |
|---|---|---|
| S0 | $N_{\rm Form}$ | $\ge 3q^2(q-1)$ |
| S1 | Zahl der Schichten (alle, exakt) | $\ge 3(q-1)$, davon $3(q-1)$ paarweise bogenfremd |
| S2 | größte Teilfamilie (Clique im Verträglichkeitsgraphen); Zahl der Familien | $q-1$; mindestens 3 Familien |
| S3 | verträgliche Familienpaare | mindestens 3 (ein Dreieck) |
| S4 | Lokalformen (Dreiecke im Graphen der Familien) | mindestens 1 |

Zusätzlich gibt das Programm die Bögen je Punktpaar aus (Folgerung S1 aus Nr. 364: in einer Lokalform mindestens $3(q-1)$).

## 2. Verfahren

Alle Programme sind neu geschrieben und nicht aus `paarboegen.c`, `ueberdeckung.c`, `bz.py` oder `zentral.py` abgeleitet. Nur die Ebenen `tw27`, `tw27d` kommen unverändert aus [`staerke5_ohne_e/ebenen.py`](../../scripts/fernziel/staerke5_ohne_e/ebenen.py), damit es dieselbe Ebene wie in Nr. 368 ist; $PG(2,q)$ und $\Pi(x^{14})$ baut `ebenen_lf.py` mit eigener Körperarithmetik. Jede Ebene wird vollständig auf die Axiome geprüft.

- **`lagenboegen.c`**: Tiefensuche über die sichtbaren Geraden mit 128-Bit-Masken der erlaubten Punkte, Verzweigung an der Geraden mit der kleinsten Auswahl. Modi: alle Bögen einer Lage; alle durch ein Punktpaar; Knuth-Schätzer (zufällige Abstiege, Mittel der Produkte der Verzweigungsgrade); alle Bögen, die unter einer gegebenen Kollineation als Menge fest bleiben (gewählt wird je Schritt die ganze Bahn eines Punkts; die Permutation wird vorher an allen Geraden geprüft).
- **`elationen.py`**: baut jede Elation mit Zentrum $C$ und Achse $\ell$ aus einem Punktpaar $P\mapsto P'$ und prüft sie an allen Geraden. Damit: $E_V$ (alle Achsen durch $V$), Regularität auf den Paaren der sichtbaren Geraden 0 und 1, Ausrollen der Bögen durch ein festes Paar zu allen Bögen der Lage; Lagenbahnen.
- **`stufen.c`**: prüft jedes Wort an der Geradenliste als Bogen der Form, sucht **alle** Schichten exakt (Variablen: die $q^2$ Punktpaare auf den Geraden 0 und 1; ein Bogen ist wählbar, solange keines seiner Punktpaare belegt ist; ein unbelegtes Paar ohne wählbaren Bogen beendet den Zweig), prüft jede gefundene Schicht direkt (jedes Punktpaar genau einmal), bestimmt Verträglichkeit (Bitmengen der Bögen mit $\ge3$ bzw. $\ge4$ gemeinsamen Punkten), alle Familien und die größte Teilfamilie (Cliquensuche), die verträglichen Familienpaare und die Dreiecke.
- **`klasse.c`**: prüft in $\Pi(f)$ alle Funktionen $g(x)=\kappa f(x-a)+\lambda x^e+b$ ($\kappa,\lambda,a\in GF(q)$, $1\le e\le q-1$) auf $x\ne0$ als Bogen der Form; da $(x,y)\mapsto(x,y+t)$ die Lage festhält, nur $b=0$, dann $b$ frei.
- **`huelle.py`**: Hülle einer Bogenliste unter $(x,y)\mapsto(x,y+t)$, $(ux,u^{14}y)$, $(x^3,y^3)$.

**Warum Ausrollen über $E_V$ vollständig ist.** Jeder Bogen der Form trifft die sichtbaren Geraden 0 und 1 in genau einem Paar. Wirkt $E_V$ regulär auf diesen $q^2$ Paaren, so ist jeder Bogen Bild genau eines Bogens durch das feste Paar. Geprüft: $\lvert E_V\rvert=q^2$, Bahn des Paares hat $q^2$ Elemente, Zahl der Bilder $=q^2\cdot$(Bögen durch das Paar).

## 3. Positivkontrollen

| Ebene | $N_{\rm Form}$ (verlangt) | Schichten (verlangt) | Grade im Verträglichkeitsgraphen | größte Teilfamilie | Familien | verträgl. Paare | Lokalformen |
|---|---|---|---|---|---|---|---|
| $PG(2,5)$ | 200 (300) | 8 (12) | 3 (×8) | 4 | 2 | 1 | 0 |
| $PG(2,7)$ | 588 (882) | 12 (18) | 5 (×12) | 6 | 2 | 1 | 0 |
| $PG(2,8)$ | 4480 (1344) | 5950 (21) | 0 (×5880), 6 (×70) | 7 | 10 | 1 | 0 |
| $PG(2,9)$ | 1296 (1944) | 16 (24) | 7 (×16) | 8 | 2 | 1 | 0 |
| $PG(2,27)$ | 37 908 (56 862) | 52 (78) | 25 (×52) | 26 | 2 | 1 | 0 |

Das stimmt mit Nr. 367 ($PG(2,8)$: 5950 Netze, 10 Familien, ein verträgliches Paar) und mit `bz.py` ($PG(2,7)$, $PG(2,9)$: 2 Familien, 1 Paar) überein, ebenso die Bogenzahlen mit der Schichtenkarte in Nr. 368 ($2q^2(q-1)$ für ungerades $q$). In $\Pi(x^2)\cong PG(2,q)$, $q$ ungerade, sind die Bögen der Form die Kegelschnitte durch $V$ mit Tangente $A$ bzw. $B$, ohne $V$ und den zweiten Punkt auf der anderen Zusatzgeraden: $\kappa f(x-a)+b$ ($\kappa\ne0,1$) mit $\lambda x+b$, und $f(x-a)+\lambda/x+b$ (Argument; dass $K$ genau diese Bögen enthält und sie alle Bögen sind, ist für $q=5,7,9$ gerechnet). Die beiden Familien sind nach der Bogenzahl diese zwei Typen; die Zuordnung der Familien zu den Typen ist nicht eigens ausgegeben. Die Ansatzklasse $K$ ist in $PG(2,5)$, $PG(2,7)$, $PG(2,9)$ gleich der vollen Liste und liefert in $PG(2,81)$ genau $2q^2(q-1)=1\,049\,760$ Bögen.

## 4. Halbkörper-Ebene `tw27` (und dual)

Lage wie in der Schichtenkarte (Nr. 368, Bahn 5): $V$ = Punkt 756, Zusatzgeraden 756 (Translationsgerade) und 1 bzw. 729 in `tw27d`. Die 702 Elationen mit Achse 756 und Zentrum auf ihr bewegen die zweite Zusatzgerade durch alle 27 Geraden; alle 27 Lagen sind also gleichwertig, gerechnet ist eine.

| | `tw27` | `tw27d` |
|---|---|---|
| Bögen durch das feste Paar (Suchknoten) | 2 ($2{,}726\cdot10^8$) | 2 ($2{,}726\cdot10^8$) |
| $\lvert E_V\rvert$ aus der Geradenliste, regulär auf Paaren | 729, ja | 729, ja |
| $N_{\rm Form}$ (S0, verlangt 56 862) | 1458 | 1458 |
| Bögen je Punktpaar (verlangt $\ge78$) | genau 2 | genau 2 |
| Schichten (S1, verlangt 78) | 2, bogenfremd, jeder Bogen in genau einer | ebenso |
| verträgliche Schichtpaare; größte Teilfamilie (S2, verlangt 26) | 1; 2 | 1; 2 |
| Familien, Paare, Lokalformen | 0, 0, 0 | 0, 0, 0 |

**Stufe des Scheiterns.** S0, S1 und S2 scheitern; schon eine Familie fehlt (2 von 26 Schichten). Die Erwartung des Auftrags („die dritte Familie fehlt“) trifft auf `tw27` nicht zu; sie trifft auf $PG(2,q)$ zu. Das Ergebnis deckt sich mit Nr. 368 (1458 Bögen, zwei Schichten, beide Elationsbahnen), ist aber mit anderen Programmen und anderem Weg gerechnet (Ausrollen über $E_V$ statt Satz E und Formel).

In den übrigen 286 119 Lagen von `tw27` gibt es nach der Schichtenkarte (Nr. 368) ein Punktpaar ohne Bogen, also keine Schicht; dort scheitert die Lokalform an S1 mit 0 Schichten. Das ist übernommen, nicht nachgerechnet.

## 5. Coulter–Matthews-Ebene der Ordnung 81

$\Pi(f)$ mit $f(x)=x^{14}$ über $GF(81)$ (eigener Bau): Geraden $y=f(x-a)+b$, $x=c$, $\ell_\infty$. Lage $((\infty),\{\ell_\infty,[x=0]\})$; die Verschiebungen $(x,y)\mapsto(x+s,y)$, $s\in\{1,3,9,27\}$ (eine $GF(3)$-Basis), sind Kollineationen, halten $V$ und $\ell_\infty$ fest und bewegen $[x=0]$ durch alle 81 senkrechten Geraden. Die 81 Lagen mit Schicht sind also eine Bahn. Nach Nr. 368 ist $\lvert E_V\rvert=81$ (hier nicht nachgerechnet).

### 5.1 Volle Aufzählung: zu teuer

Der Knuth-Schätzer gibt für die Bögen durch ein Punktpaar etwa $2{,}4\cdot10^{25}$ Suchknoten, in $\Pi(x^{14})$ wie in $PG(2,81)$. Bei rund $5\cdot10^5$ Knoten/s sind das etwa $10^{12}$ Jahre. An `tw27` ist der Schätzer geprüft: geschätzt $2{,}73\cdot10^8$, tatsächlich $272\,618\,381$. Da $\lvert E_V\rvert=81<q^2$, reicht hier auch nicht ein Paar; man bräuchte $q$ Paare. Die Bogenzahl $N_{\rm Form}$ und die Schichtzahl der Lage sind also **nicht bestimmt**.

### 5.2 Ansatzklasse $K$

Begründung: $K$ enthält in $PG(2,q)$ beide Familien (§3) und die Schicht aus Satz P ($\kappa=-1$), und $K$ ist unter den bekannten Kollineationen der Lage abgeschlossen ($(x,y)\mapsto(x,y+t)$; $(ux,u^{14}y)$ bildet $\kappa f(x-a)+\lambda x^e$ auf $\kappa f(x-ua)+\lambda u^{14-e}x^e$ ab; Frobenius). Geprüft wurden alle $41\,484\,881$ Funktionen mit $b=0$ (ohne Doppelungen durch $\lambda=0$, $\kappa=0$).

Ergebnis: 82 Bögen bis auf $b$, also 6642 Bögen. 81 davon sind $-f(x-a)+b$ (Satz P), einer ist die Konstante; $y=b$ ist ein Bogen, weil $x^{14}$ auf $GF(81)^*$ genau zwei zu eins ist. Weitere Bögen hat $K$ nicht. Daraus folgt: $\kappa f(x-a)+b$ mit $\kappa\notin\{0,1,-1\}$ ist kein Bogen, und $f(x-a)+\lambda/x+b$ mit $\lambda\ne0$ auch nicht. (Ein solcher Bogen wäre unter den 82 Normalformen; er stimmte dann auf $GF(81)^*$ mit $-f(x-a')+c$ oder einer Konstanten überein, nach Multiplikation mit $x$ also ein von Null verschiedenes Polynom vom Grad höchstens 15 mit 80 Nullstellen. Argument.) Nicht jede Kombination ist ausgeschlossen: $f(x)+x^{14}=-f(x)$ in Charakteristik 3. Das Gegenstück der ersten Familie von $PG(2,q)$ schrumpft also auf eine Schicht, das der zweiten fehlt.

### 5.3 Bögen mit Symmetrie

Die Skalierungen $\sigma_u:(x,y)\mapsto(ux,u^{14}y)$ bilden eine zyklische Gruppe $S$ der Ordnung 80, die die Lage festhält. Ein Bogen, der unter $\sigma_u$ fest bleibt, ist durch seine Werte auf den Bahnen von $\langle u\rangle$ auf $GF(81)^*$ bestimmt; die Suche wird dadurch kurz. Gerechnet (vollständig) für alle Untergruppen der Ordnung $d\in\{80,40,20,16,10,8,5,4\}$ und für den Frobenius $(x,y)\mapsto(x^3,y^3)$ (Ordnung 4):

| Untergruppe | Bögen | Suchknoten |
|---|---|---|
| $d=80,40,20,16,10,8$ | je 2 | 3 bis 2500 |
| $d=5$ | 2 | 1 138 193 |
| $d=4$ (drei Teilläufe) | 2 | 39 942 147 |
| Frobenius $x\mapsto x^3$ | 12 (alle in $K$) | 6 397 573 |

Die zwei Bögen der Skalierungssuchen sind $-f$ und $0$; die zwölf der Frobeniussuche sind die Konstanten $y=b$ und die Bögen $-f(x-a)+b$ mit $a,b\in GF(3)$. Alle liegen in $K$. Damit ist jeder Bogen der Form erfasst, dessen Stabilisator in $T\rtimes S$ ($T$ die Verschiebungen in $y$) ein Element der Ordnung 4 oder 5 enthält: Ein solches Element $(x,y)\mapsto(ux,u^{14}y+t)$ hat $u^{14}\ne1$ und ist durch eine Verschiebung in $y$ zu $\sigma_u$ konjugiert; der verschobene Bogen ist gefunden, der Bogen selbst liegt in der Hülle (5.4). Nicht erfasst: Stabilisator genau der Ordnung 2 (Schätzung $10^{15}$ Knoten) und Symmetrie nur unter $x\mapsto x^9$ ($5\cdot10^{13}$). Kontrolle in $PG(2,81)$: Die Suche zu $d=5$ findet 80 Bögen (1 067 521 Knoten), alle in $K$; erwartet sind die 80 Bögen $\kappa x^2$, $\kappa\ne1$ (die zweite Familie hat keine unter $\sigma_u$ festen Bögen, da $u^3\ne1$).

### 5.4 Stufen am Ausschnitt $\mathcal A$

$\mathcal A$ ist die Hülle von $K$ und allen Bögen aus 5.3 unter $\langle(x,y+t),\sigma_u,\text{Frobenius}\rangle$: 6642 Bögen in 3 Bahnen. `stufen` gibt: S0 6642 (verlangt 1 574 640); Bögen je Punktpaar 1 oder 2 (verlangt 240); S1 genau 1 Schicht (die aus Satz P); größte Teilfamilie 1 (verlangt 80); keine Familie.

**Stufe des Scheiterns im Ausschnitt.** Wie `tw27`: S0, S1, S2. Ob die volle Lage weitere Schichten trägt, ist offen. Wer das entscheiden will, braucht ein Verfahren, das nicht über Bögen durch ein Paar geht, etwa eine Schranke für Schichten (§6) oder eine Klassifikation der Ovale durch $(\infty)$ in $\Pi(x^{14})$.

**Optional (Halbkörper-Ebene 81 oder 125): nicht gerechnet.** Die volle Aufzählung ist dort ebenso unmöglich ($q\ge81$). Die Schichten aus Satz H ($(x\circ\mu)\circ x$, $\mu$ im Mittelkern) liegen nicht in $K$; ein Ausschnitt bräuchte eine eigene Klasse. Aus Zeitgründen weggelassen.

## 6. Einordnung: an welcher Stelle es scheitert

| Kandidat | S0 | S1 | S2 | S3 | S4 | erste fehlende Stufe | strukturell |
|---|---|---|---|---|---|---|---|
| $PG(2,q)$, $q=5,7,9,27$ | $2q^2(q-1)$ | $2(q-1)$ | 2 Familien | 1 | 0 | S0 | dritte Familie fehlt |
| $PG(2,8)$ | 4480 ✓ | 5950 ✓ | 10 Familien | 1 | 0 | S4 | dritte Familie fehlt |
| `tw27`, `tw27d` | 1458 | 2 | Teilfamilie 2 | — | — | S0 | erste Familie fehlt |
| CM 81, Ausschnitt $\mathcal A$ | 6642 | 1 | Teilfamilie 1 | — | — | S0 | erste Familie fehlt |

Die Lokalform scheitert **nicht** in allen Kandidaten an derselben Stufe der Leiter: $PG(2,q)$ hat zwei vollständige, verträgliche Familien, `tw27` und der Ausschnitt in Ordnung 81 nicht einmal eine. Was alle Kandidaten **ungerader** Ordnung gemeinsam haben, ist eine Eigenschaft der Schichten:

1. höchstens $2(q-1)$ Schichten je Lage ($PG$: genau $2(q-1)$; `tw27`: 2; $\mathcal A$: 1);
2. die Schichten sind paarweise bogenfremd (jeder Bogen in höchstens einer Schicht);
3. der Verträglichkeitsgraph der Schichten ist eine disjunkte Vereinigung von höchstens zwei Cliquen ($PG$: zwei $K_{q-1}$; `tw27`: ein $K_2$; $\mathcal A$: ein $K_1$).

Eine Lokalform braucht drei bogenfremde Cliquen $K_{q-1}$, also $3(q-1)$ bogenfremde Schichten. Die gemeinsame Stelle ist damit die Stufe S1 in der Form „zu wenige bogenfremde Schichten“, und die naheliegende Formulierung ist (SS) aus dem Ergebnisteil.

**Argument für die Kette.** (SS) ⇒ (D3): Die drei Familien einer Lokalform sind disjunkt (Nr. 364, aus (L-ii) und $q-1\ge4$), und Schichten einer Familie teilen keinen Bogen (ein gemeinsamer Bogen teilt mit sich $q-1\ge3$ Punkte); also sind die $3(q-1)$ Schichten paarweise bogenfremd. (BZ) ⇒ (SS): $k$ bogenfremde Schichten enthalten $kq^2$ Bögen, also $kq^2\le N_{\rm Form}\le2q^2(q-1)$. (SS) gilt nicht für $q=8$: Die 70 Schichten in den 10 Familien von $PG(2,8)$ überdecken $70\cdot64=4480$ verschiedene Bögen (Rechnung, `stufen`), sind also paarweise bogenfremd; $70>2(q-1)=14$. Es sind die 70 „reinen Netze“ von Nr. 367.

**Was daran für einen Beweis spricht.** In allen gerechneten Fällen ungerader Ordnung ist jede Schicht eine Bahn einer Gruppe der Ordnung $q^2$ (Satz E, Satz P, Frage (T′) in Nr. 368). Ein Beweis von (SS) könnte versuchen, (a) jede Schicht einer solchen Gruppe zuzuordnen, (b) zu zeigen, dass zwei bogenfremde, nicht verträgliche Schichten verschiedenen „Typen“ (Tangente in $V$ an $A$ oder an $B$, wie die beiden Familien in $PG(2,q)$) angehören müssen, und (c) je Typ höchstens $q-1$ Schichten zuzulassen. Für (c) ist in $PG(2,q)$ Segres Satz zuständig, in den anderen Ebenen gibt es kein Werkzeug. Das ist ein Vorschlag, keine Beweisskizze.

**Was dagegen spricht.** Die Stütze ist dünn: drei Ebenen ungerader Ordnung mit Schicht überhaupt ($PG$, Halbkörper 27, Coulter–Matthews 81), und in Ordnung 81 nur ein Ausschnitt. In `tw27` und $\mathcal A$ ist (SS) sehr weit erfüllt (2 bzw. 1 statt $2(q-1)$); dort ist schon die Bogenzahl klein, und (SS) wird von (BZ) mitgetragen. An einem Translationspunkt ($\lvert E_V\rvert=q^2$) sind (SS) und (BZ) sogar gleichwertig: Nach Satz E (Nr. 368) ist dort die $E_V$-Bahn jedes Bogens eine Schicht, die Bahnen sind bogenfremd und überdecken alle $N_{\rm Form}$ Bögen (Argument aus Satz E, Belegart C). Echt schwächer ist (SS) nur an Lagen ohne Translationspunkt, etwa in der Coulter–Matthews-Ebene. Ob (SS) leichter zu beweisen ist als (BZ), ist offen.

## 7. Reproduktion

```sh
cd scripts/fernziel/staerke5_lokalform
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
```

`run_all.sh` (bash) übersetzt `lagenboegen.c`, `stufen.c`, `klasse.c` in ein temporäres Verzeichnis und ruft `ebenen_lf.py`, `elationen.py`, `huelle.py` auf. Nur C- und Python-Standardbibliothek, deterministisch (feste Startwerte der Schätzer); parallele Teile schreiben in Dateien, die Ausgabe enthält keine Zeiten.

Lauf `STAERKE5-LOKALFORM-OPUS`, 23.12.2026. Zielzelle $CA(q^5;5,q+2,q)$ (Lokalform nach Nr. 364), hier $q=5,7,8,9,27,81$; Modellrechnung, kein Suchlauf. Python 3.13.18, gcc 13.3.0, Intel Xeon 2,10 GHz, 4 Threads. Keine Einzelrechnung über 1 h: längste die Paarsuchen in Ordnung 27 (je 581 s allein) und die Teilläufe zu $d=4$ (je 954–1013 s, drei parallel). Durchsatz der Bogensuche etwa $4{,}7\cdot10^5$ Knoten/s (Ordnung 27) bzw. $1{,}3\cdot10^4$ Knoten/s (Symmetriesuche Ordnung 81) je Thread. Gesamtlauf `run_all.sh` 2024 s (34 min), Exit 0. Alle Einzelergebnisse waren vorher getrennt gerechnet worden (Paarsuchen `tw27`, `tw27d` je 581 s; Symmetriesuchen; Klasse) und stimmen mit `output.txt` überein; ein zweiter Gesamtlauf wurde nicht gemacht. Budget: Erstläufe etwa 75 min CPU-Wandzeit, Gesamtlauf 34 min. Kein Bestwert. Belegart: vollständige Rechnung für $PG(2,q)$ und `tw27`/`tw27d`; für Ordnung 81 vollständige Rechnung im Ausschnitt $\mathcal A$ und Schätzung für die volle Lage. Laut Auftrag kein Eintrag in RUN_LOG, STATUS, THEOREMS, FERNZIEL, ANSAETZE.

## HANDOVER

```text
branch: claude/adoring-hopper-7ks7sf (von main 0af0b48; Auftrag auf Stand 1bc2fe9)
commit: siehe PR
target: CA(q^5;5,q+2,q), Lokalform L3 (Nr. 364) an tw27, tw27d (q=27) und Coulter-Matthews 81; Modellrechnung, kein Suchlauf
ergebnis: tw27, tw27d (27 Lagen, eine Bahn): N_Form 1458, 2 Schichten, Teilfamilie 2 < 26, keine Familie (S0, S1, S2);
  CM81 (81 Lagen, eine Bahn): volle Aufzaehlung ~2.4e25 Knoten je Paar; Ausschnitt A: 6642 Boegen, 1 Schicht, keine Familie;
  PG(2,q), q=5,7,9,27: 2 Familien, 1 vertraegliches Paar, 0 Lokalformen; PG(2,8): 5950/10/1/0 (= Nr. 367);
  gemeinsam bei ungeradem q: <= 2(q-1) bogenfremde Schichten -> Vermutung (SS), (BZ) => (SS) => (D3)
live_record: keiner
run_log (letzte 3, unveraendert): DASZKO-TRANSFER | LEMMA-Z-KOPPLUNG | GEGENLESE-ECKE
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff origin/main -- verifiers/ leer; run_all.sh Exit 0;
  jede Schicht direkt geprueft, jedes Wort an der Geradenliste als Bogen geprueft
files: 10 neu (docs/fernziel/STAERKE5_LOKALFORM_KANDIDATEN_OPUS.md, scripts/fernziel/staerke5_lokalform/{lagenboegen.c,
  stufen.c,klasse.c,ebenen_lf.py,elationen.py,huelle.py,run_all.sh,output.txt,SHA256SUMS}) / 0 geaendert / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL, ANSAETZE laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab);
  CM81 nur Ausschnitt; Stabilisator genau Ordnung 2 und x -> x^9 nicht gerechnet (1e15 / 5e13 Knoten);
  Teil 3 (Halbkoerper 81/125) nicht gemacht; Erwartung "dritte Familie fehlt" nur fuer PG(2,q) bestaetigt;
  kein zweiter Gesamtlauf (Einzelergebnisse vorher getrennt gerechnet, gleich); Budget Erstlaeufe ca. 75 min, Gesamtlauf 2024 s
unverified: (SS) Vermutung (C); (SS) <=> (BZ) am Translationspunkt (Argument aus Satz E, C); Polynomgrad-Argument 5.2 (C);
  |E_V| = 81 in CM81 und Schichtenkarte der uebrigen tw27-Lagen aus Nr. 368 (B-r) uebernommen; Familien = Kegelschnitt-Typen in PG (Argument)
repro: cd scripts/fernziel/staerke5_lokalform && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): 4b1e6f9e55929103e240936a89a8c6484557ee9b0725c6da394458b71a7c9b2a
decision_question: Was zuerst? (kein Tabellenwert in allen Optionen)
  A: Beweisversuch (SS) an Translationspunkten, dort gleich (BZ): N_Form <= 2 q^2 (q-1) bei |E_V| = q^2; Vorhersage: schwer, Werkzeug fehlt.
  B: Teil 3 nachholen: Halbkoerper 81/125 mit Klasse (x o mu) o x + ...; Vorhersage |N_m| - 1 Schichten (8 bzw. 4) plus E_V-Bahnen, keine Familie.
  C: Ovale durch (unendlich) in Pi(x^14) klassifizieren (Literatur), um N_Form der CM81-Lage exakt zu machen; Vorhersage offen.
```
