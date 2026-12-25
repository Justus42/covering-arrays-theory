Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5: bedingter Satz unter Desargues?

25.12.2026 · STAERKE5-DESARGUES · Opus (Claude Code, Cloud-Sitzung) · Basis `main @ 3cef7f5` (nach Merge #748) · Zusammenstellung aus registrierten Nummern; die Zusammenstellung selbst ist **nicht gegengelesen (C)**. Rechnung mit Befehl in §6.

Grundlage: [THEOREMS](../THEOREMS.md) Nr. 320, 323 (nur in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), Nachtrag 131), 335 (ebenda, Nachtrag 143/145), 349, 360, 362–364, 369, 373, 374, 384; Berichte [Moonshot §3.4](R4_MDS_MOONSHOT_FABLE.md#34-satz-a-für-tge5-mit-netzen-der-defizienz-t-3), [Sternkriterium §4](STAERKE5_2SAT_ASTRA.md), [Gegenlese Opus zu Nr. 360](STAERKE5_2SAT_GEGENLESE_OPUS.md), [Ohne (E)](STAERKE5_OHNE_E_FABLE.md), [(SS)](STAERKE5_SS_FABLE.md), [(R) in PG (Neon)](STAERKE5_R_PG_NEON.md), [Gegenlese (R) in PG](GEGENLESE_R_PG_OPUS.md), [Literaturwache 335](LITERATURWACHE_335_DOT.md), [Literaturwache 320/321](LITERATURWACHE_320_321_DOT.md).
Code: [`scripts/fernziel/staerke5_desargues/`](../../scripts/fernziel/staerke5_desargues/), [Ausgabe](../../scripts/fernziel/staerke5_desargues/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_desargues/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** Der Satz folgt, und zwar in stärkerer Form als gefragt: **Ein einziger Dreierschnitt mit desarguesscher Ebene genügt.** Der Beweis braucht weder (R), (PN), (SS) noch (E), keine Verträglichkeit zwischen verschiedenen Ebenen und keine weiteren Lagen. Er ist drei Zeilen lang: Satz L (c) liefert drei Bögen der Form je Tripel τ, Segre in $PG(2,q)$ erlaubt nur zwei.

**Neu ist der Satz nicht, auch nicht im Projekt.** Er steht als Satz A′ ($t=5$) in [Moonshot §3.4](R4_MDS_MOONSHOT_FABLE.md) (20.12., Nr. 323, nur C, nie in THEOREMS), in punktweiser Form als „desarguessch nur zwei“ in Nr. 360 §4 (B, Fremdgegenlese Opus), als Folgerung R.2/R.3 in [Ohne (E)](STAERKE5_OHNE_E_FABLE.md) §4 und für $p=11$ in Nr. 349. Für Primzahlen mit der Annahme „alle Ebenen desarguessch“ ist es Nr. 335 (C). Nach der [Literaturwache 335](LITERATURWACHE_335_DOT.md) ist dieser Fall aus Bruck, Steinke 2000, KKÖ III.6 und Ball 2012 rekonstruierbar, also kein Erstbeweis.

**Kein Gegenstück zu Satz K.** Satz K (Nr. 357) gilt ohne Annahme für alle Laguerre-Ebenen. Das Desargues-Gegenstück bei Stärke 4 ist Nr. 320 (Segre-Abzählung), und das ist bekannt (Chen–Kaerlein 1973 und Dür 1994). Satz D unten ist das Stärke-5-Gegenstück von Nr. 320, nicht von Satz K. Ein echtes Gegenstück zu Satz K wäre (D3) oder (SS) ohne Ebenenannahme, und das ist offen.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Satz D.** In jedem $(q+2,q^5,q-2)_q$-Code ist für **jeden** Dreierschnitt $Z$ die Ebene $\Pi(Z)$ nicht desarguessch. | Kette aus B-Nummern und Literatur (Bruck, Segre); Zusammenstellung C | $q\ge5$ ungerade, Code beliebig |
| **Folgerung D1.** Hat ein solcher Code einen Dreierschnitt mit desarguesscher Ebene, existiert er nicht. Sind alle projektiven Ebenen der Ordnung $q$ desarguessch, gibt es keinen solchen Code; für Stärke $t\ge5$ dann höchstens $q+t-4$ Spalten. | wie Satz D; Verkürzen elementar | wie Satz D |
| **Folgerung D2.** Gleichwertig zu „$\Pi(Z)$ desarguessch“: Das Netz $Z$ ist nach Umbenennung der Symbole je Spalte ein Teilnetz von $AG(2,q)$ („$Z$ linear“). Hinreichend: Ein Zweierschnitt, ein Einfachschnitt oder der Code ist linear. Für $q\ge7$ auch gleichwertig: Die Fastebene $N(X,Y)$ ist punktierte miquelsche Laguerre-Ebene (Steinke 2000). | Handbeweis (C); Steinke nur zweite Hand | $q\ge5$ ungerade; Steinke $q\ge7$ |
| **Quantorenbefund (§1).** Die im Code auftretenden projektiven Ebenen sind genau die $\Pi(Z)$ (bis auf Dualität). Jede Aussage der Kette (D3), (SS), (R), (PN) wird nur für **eine** Lage $(\Pi(Z),V,\{a,b\})$ und deren zwei Fahnen gebraucht. (E) und Aussagen über Paare von Ebenen werden nie gebraucht. | Einordnung (C) | — |
| **Rechnung A.** $PG(2,q)$, $q=5,7,9,11,13$, Standardlage: $N_{\text{Form}}=2q^2(q-1)$, jeder Bogen genau ein Ergänzungspunkt, je Klasse $q^2(q-1)$, jedes nicht kollineare τ in genau zwei Bögen (Klassen $a,b$), jedes kollineare in keinem. Ohne Segre. | Rechnung, vollständig, ein Programm | $q\le13$ |
| **Rechnung B.** Dieselbe Kennzeile in allen 465 Lagen ($q=5$), allen 1596 Lagen ($q=7$), 30 zufälligen Lagen ($q=9$). | Rechnung | wie genannt |
| **Rechnung C.** Positivkontrolle am RS-Code $[q+1,5]_q$, $q=7,11,13$: Die drei Außenfamilien eines Dreierschnitts sind Kegelschnittbögen mit **drei verschiedenen** Tangenten in $V$, je eine verborgene Gerade; sie belegen genau alle $3q^2(q-1)$ nicht vollständigen Bögen der Form. Gleichheitsfall der Abzählung. | Rechnung, vollständig | $q=7,11,13$ |
| **Rechnung D.** Negativkontrolle Hall(9): Dasselbe Programm findet Tripel mit drei Bögen, paarweise genau in τ (40 von 45 Lagen an einem Punkt). | Rechnung; stimmt mit Nr. 363, Befund 9b überein | $q=9$ |
| Unbedingte Folgen: $q=5,7$ (alle Ebenen desarguessch), $q=9$ (über Nr. 363). | alle **bekannt** (KKÖ 2015; Nr. 324, 341, 363) | — |
| $q=11,13$: Satz D gibt genau dann einen Ausschluss, wenn jede Ebene dieser Ordnung desarguessch ist. | offene Vermutung, kein Ansatz bekannt | — |

Keine Aussage über einen Tabellenwert. Nichts davon ist eingetragen.

### 1. Welche Ebenen entstehen, und was die Kette braucht (Frage 1)

$C$ sei ein Index-1-$OA(q^5;5,q+2,q)$, $q\ge5$ ungerade. Schnitte durch Festhalten von Punkten (Spalte, Symbol):

| fest | Objekt | projektive Ebene? |
|---|---|---|
| ein Punkt $X$ | $OA(q^4;4,q+1,q)$ auf $q+1$ Spalten | nein |
| zwei Punkte $X,Y$ (Zweierschnitt) | Laguerre-Fastebene $N(X,Y)=OA(q^3;3,q,q)$ | nein; ihre Ableitung in $W$ ist $Z(X,Y,W)$ |
| drei Punkte $X,Y,W$ (Dreierschnitt) | Netz $Z=OA(q^2;2,q-1,q)$, Defizienz 2 | ja: Bruck ($q>4$) ergänzt eindeutig, $\Pi(Z)$ ist die duale Ebene des Abschlusses |
| vier Punkte | $q$ Wörter auf $q-2$ Spalten | nein |

Es gibt $\binom{q+2}{3}q^3$ Dreierschnitte, also so viele Ebenen $\Pi(Z)$, nicht notwendig paarweise verschieden. Die Ergänzung einer Fastebene $N$ zu einer Laguerre-Ebene $N+\omega$ (nur unter (E)) liefert in alten Punkten wieder $\Pi(Z)$ (Satz T (a) in [Ohne (E)](STAERKE5_OHNE_E_FABLE.md)) und in Punkten der neuen Erzeugenden $\omega$ Ebenen, die im Code nicht vorkommen. Sie werden nirgends gebraucht. „Alle auftretenden Ebenen“ heißt also: alle $\Pi(Z)$. Dualität ändert Desargues nicht.

**Die Lage.** Zu $Z$ gehört genau eine Lage $(\Pi(Z),V,\{a,b\})$: $V$ ist der Punkt, durch den die $q-1$ sichtbaren Geraden (Spalten aus $J$) gehen; $a,b$ sind die beiden Bruck-Zusatzklassen. Die drei Familien $\mathcal A_X,\mathcal A_Y,\mathcal A_W$ liegen in **derselben** Ebene, denn das Netz auf $J$ ist für alle drei dasselbe, und Bruck ist eindeutig (Dot, K2 zu Nr. 358; Gegenlese Opus zu Nr. 360, „Bögen“).

**Quantoren der Kette.**

| Aussage | wie formuliert | was der Code-Ausschluss braucht |
|---|---|---|
| (D3), Nr. 364 | jede Lage jeder Ebene ungerader Ordnung | eine Lage $(\Pi(Z),V,\{a,b\})$ für **einen** Dreierschnitt |
| (SS) ⇒ keine Lokalform | je Lage | dieselbe eine Lage: drei Familien geben $3(q-1)$ paarweise bogenfremde Schichten |
| (R) ∧ (PN) ⇒ (SS), Nr. 373 Satz 3 (c) | (R): jede Schicht jeder Lage; (PN): jede Fahne | (R) für die Schichten dieser Lage, (PN) für die zwei Fahnen $(V,a)$, $(V,b)$ derselben Ebene |
| (E) | jede Fastebene der Ordnung $q$ | nur im Zweig (E) ∧ (PN) ⇒ (D3) (Satz 4) und in Satz T; im Desargues-Zweig nicht |

Kein Schritt vergleicht zwei verschiedene Ebenen. Die Kette ist rein lokal. Der Code liefert Lokalformen auf allen Lagen gleichzeitig, aber ein Widerspruch an einer genügt. Deshalb ist die Annahme „alle Ebenen desarguessch“ unnötig stark.

**Alle Lagen oder eine?** Für $PG(2,q)$ ist das gleich: $PGL(3,q)$ ist transitiv auf Lagen, denn der Stabilisator von $V$ wirkt auf dem Geradenbüschel durch $V$ als $PGL(2,q)$, und das ist 3-fach transitiv. Rechnung B bestätigt das für $q=5,7$ vollständig und für $q=9$ an 30 Lagen.

### 2. Satz D mit Beweis (Frage 2)

**Satz D.** Sei $q\ge5$ ungerade und $C$ ein $(q+2,q^5,q-2)_q$-Code, gleichwertig ein Index-1-$OA(q^5;5,q+2,q)$. Linearität oder Additivität wird nicht vorausgesetzt. Dann ist für jeden Dreierschnitt $Z=Z(X,Y,W)$, wobei $X,Y,W$ Punkte in drei verschiedenen Spalten sind, die projektive Ebene $\Pi(Z)$ nicht desarguessch.

*Beweis als Kette.* Die Kennung in eckigen Klammern ist die Belegart des Schritts.

- **S0** [Literatur; im Repo am Original geprüft, Dot zu Nr. 359] Bruck 1963 (Defizienz 2, $q>4$): $Z$ hat genau eine Ergänzung zur affinen Ebene. $\Pi(Z)$ und die Lage $(\Pi(Z),V,\{a,b\})$ sind wohldefiniert.
- **S1** [B: Nr. 364 Satz L (a), (c); Nr. 360 §4] Jedes Wort aus $\mathcal A_f$ (durch zwei der drei Fixpunkte, nicht durch den dritten), gelesen auf $J$, ist ein Bogen der Form. Zu einem nicht kollinearen τ auf den Spalten $T\subset J$ gibt Stärke 5 mit zwei Fixpunkten und $T$ genau ein Wort. Es liegt nicht in $Z$, weil τ nicht kollinear ist, also in der dritten Familie. Die drei Wörter $c_W,c_X,c_Y$ über τ sind auf $J$ verschieden: Zwei von ihnen teilen genau einen Fixpunkt. Bei gleicher Einschränkung auf $J$ stimmten sie an $(q-1)+1=q\ge5$ Stellen überein, erlaubt sind höchstens 4. **Jedes nicht kollineare τ liegt also in drei verschiedenen Bögen der Form.**
- **S2** [klassisch] Ist $\Pi(Z)$ desarguessch, so wähle Koordinaten mit $V=(0{:}1{:}0)$, $a=[X=0]$, $b=[Z=0]$.
- **S3** [Literatur: Segre 1955, $q$-Bögen in $PG(2,q)$, $q$ ungerade, liegen auf Kegelschnitten; im Repo B als „desarguessch nur zwei“ in Nr. 360 §4, Gegenlese Opus Z. 67, und in Nr. 384 §1] Ein Bogen der Form ist mit $V$ ein $q$-Bogen und liegt auf genau einem Kegelschnitt. Dessen Tangente in $V$ trägt keinen Bogenpunkt, ist also $a$ oder $b$. Zu jeder der beiden Tangenten gibt es genau einen Kegelschnitt durch $V$ und τ: vier Punkte in allgemeiner Lage plus Tangente in einem davon sind fünf unabhängige Bedingungen. **Jedes nicht kollineare τ liegt in genau zwei Bögen der Form.** Für $q=5$ braucht man Segre nicht (fünf Punkte in allgemeiner Lage bestimmen einen Kegelschnitt). Für $q\le13$ bestätigt Rechnung A das ohne Segre.
- **S4** $3>2$, Widerspruch. $\square$

**Wo C steht.** Jeder Baustein ist B oder Literatur. C sind nur (i) die Zusammenstellung in dieser Form und (ii) die Lesart „für jeden Dreierschnitt“. Beides ist kein neues Argument: Nr. 360 §4 sagt dasselbe für ein τ, Satz A′ für die Zählung. Gegenlesebedarf ist entsprechend klein.

**Zwei gleichwertige Wege, zum Vergleich.**

1. **Zählform** (Satz A′, Nr. 323, C; Nr. 364 (S0)): Der Code gibt $3q^2(q-1)$ verschiedene Bögen der Form, $PG(2,q)$ hat $2q^2(q-1)$, das ist (BZ) mit Gleichheit.
2. **Kette über (R) und (PN)** (die im Auftrag genannte): Nr. 384 [B] gibt (R) in $PG(2,q)$, Nr. 373 Satz 5 [B] gibt (PN) in $PG(2,q)$; mit Satz 3 (c) folgt (SS) für die Lage, also höchstens $2(q-1)$ paarweise bogenfremde Schichten. Die Lokalform braucht $3(q-1)$ (Nr. 364 (L-ii)), Widerspruch. Dieser Weg benutzt ebenfalls Segre (in Nr. 384 und Satz 5) und braucht für $q=5$ die Rechnung aus Nr. 374. Er spart keine Annahme und ist länger. Er zeigt aber mehr: In $PG(2,q)$ scheitert schon die Schichtenzahl, nicht nur die Tripelbedingung.

**Folgerung D1.** Hat $C$ einen Dreierschnitt mit desarguesscher Ebene, existiert $C$ nicht. Ist jede projektive Ebene der Ordnung $q$ desarguessch, gibt es keinen $(q+2,q^5,q-2)_q$-Code. Für ein Index-1-$OA(q^t;t,k,q)$ mit $t\ge5$ ergibt Festhalten von $t-5$ Punkten ein $OA(q^5;5,k-t+5,q)$, also unter derselben Annahme $k\le q+t-4$.

**Folgerung D2 (gleichwertige und hinreichende Formen der Annahme).** Für einen Dreierschnitt $Z$:

- (a) $\Pi(Z)$ ist desarguessch genau dann, wenn $Z$ nach Umbenennung der Symbole je Spalte die Menge der Einschränkungen aller Geraden $y=mx+k$ auf $q-1$ Senkrechte $x=p$ ist. „⇒“: Koordinaten wie in S2. „⇐“: Dann ist $Z$ ein Teilnetz von $AG(2,q)$ mit Defizienz 2; die Ergänzung ist eindeutig (S0), also $AG(2,q)$. [C, elementar]
- (b) Hinreichend: $C$ linear; ein Einfachschnitt linear; ein Zweierschnitt linear (dann sind die darin liegenden Dreierschnitte Nebenklassen linearer Codes, also linear im Sinn von (a)). [C, elementar]
- (c) Für $q\ge7$: (a) für einen Dreierschnitt in $N(X,Y)$ ist gleichwertig dazu, dass $N(X,Y)$ eine punktierte miquelsche Laguerre-Ebene ist (Steinke, *Finite Laguerre near-planes of odd order admitting desarguesian derivations*, EJC 21 (2000); Formulierung nach [Literaturwache 335](LITERATURWACHE_335_DOT.md) §1 und Penttila–Van de Voorde Thm. 10; **Original im Repo nicht gelesen**).
- (d) Für $q=p$ prim: Ist $\Pi(Z)$ eine Translationsebene (oder deren Duale), so ist sie desarguessch (Kern $\mathbb F_p$, Spreizung in $V(2,p)$). Ist $Z$ bis auf Umbenennung additiv, so ist $\Pi(Z)$ eine solche Ebene: Die $q^2$ Translationen des Netzes erhalten wegen der Eindeutigkeit von S0 die Menge der zwei Zusatzklassen; eine Gruppe ungerader Ordnung $q^2$ vertauscht zwei Klassen nicht. [C, Skizze] Für $q$ prim ist „additiv“ ohnehin „linear“.

### 3. Ergibt sich Desargues von selbst? (Frage 3)

| $q$ | Ebenen der Ordnung $q$ | Folge aus Satz D | Stand |
|---|---|---|---|
| 5 | nur $PG(2,5)$ (klassisch) | kein $(7,5^5,3)_5$ | **bekannt** (KKÖ 2015, Kor. III.8) |
| 7 | nur $PG(2,7)$ (Hall 1953) | kein $(9,7^5,5)_7$ | **bekannt** (KKÖ 2015; im Repo Nr. 341) |
| 9 | vier Ebenen (Lam–Kolesova–Thiel 1991); Desargues **nicht** automatisch | Satz D allein reicht nicht; Nr. 363 schließt die drei anderen Ebenen als $\Pi(Z)$ aus | kein $(11,9^5,7)_9$: Nr. 324 und Nr. 363 (B-r) |
| 11, 13 | keine nicht desarguessche Ebene bekannt; Klassifikation offen | Ausschluss genau dann, wenn jede Ebene dieser Ordnung desarguessch ist | **offen** (Vermutung „Primordnung ⇒ desarguessch“) |
| $p\ge17$ prim | wie oben | wie oben | offen; als Annahme Nr. 335 |
| 25, 27, 49, … | nicht desarguessche Ebenen existieren | Annahme betrifft wirklich den Code | einzelne Ebenen ausgeschlossen: Hall(25) (Nr. 362), `tw27` (Nr. 369), Hughes(25), Fastkörper-Ebene 25 (Stichprobe, [Ohne (E)](STAERKE5_OHNE_E_FABLE.md) §6) |

**Primzahlen.** „$q$ prim“ allein liefert Desargues nicht; das ist die offene Vermutung über Ebenen von Primordnung. Bekannte Teilaussagen (aus dem Gedächtnis, nicht nachgeschlagen, außer wo ein Repo-Verweis steht): Translationsebenen von Primordnung sind desarguessch (D2 (d)). Ebenen, die von einer planaren Funktion auf $\mathbb F_p$ kommen, sind desarguessch (Gluck; Rónyai–Szőnyi; Hiramine, um 1990). Bei Ordnung 11 ist eine Ebene mit nichttrivialer Elation desarguessch (Nr. 350, mit Literatur). Für einen hypothetischen $(13,11^5,9)_{11}$-Code ist jede Vervollständigung eines Zweierschnitts nicht desarguessch (Nr. 349), und jeder Zweierschnitt hat eine spaltentreue Gruppe mit $11\nmid|G|$ (Nr. 339). Das passt zu Satz D, gibt aber keinen Ausschluss.

**Schwächste Zusatzannahme**, von schwach nach stark. Jede schließt den Code aus:

1. (S2) scheitert in einer Lage $(\Pi(Z),V,\{a,b\})$: ein τ mit höchstens zwei Bögen der Form, die sich paarweise genau in τ schneiden. Gleich stark sind (S0) und (S1) aus Nr. 364 an dieser Lage. Das ist nur noch die Lokalform selbst; schwächer geht es mit diesem Ansatz nicht.
2. Ein Dreierschnitt mit desarguesscher Ebene, gleichwertig ein linearer Dreierschnitt (D2 (a)). **Das ist die natürliche schwächste Form von „Desargues“.**
3. Für $q\ge7$: eine Fastebene $N(X,Y)$ ist punktierte miquelsche Laguerre-Ebene (D2 (c)).
4. Ein linearer Zweierschnitt oder Einfachschnitt; der Code linear (D2 (b)).
5. Alle Ebenen der Ordnung $q$ desarguessch (gilt für $q=5,7$; offen für $11,13$; falsch ab 9 als Aussage über alle Ebenen).

Kleines $q$ hilft nur, wo die Ebenen klassifiziert sind ($q\le9$, alle schon erledigt). Für $q=11,13$ gibt es keine Zusatzbedingung an den Code, die ich aus dem Bestand ohne Ebenenannahme herleiten kann.

### 4. Neuheit und Literatur (Frage 4, nur Hinweise)

- **Im Projekt:** Satz A′ mit $t=5$ ([Moonshot §3.4](R4_MDS_MOONSHOT_FABLE.md), Fable, 20.12.; Nachtrag 131: Nr. 323, C, aus THEOREMS wieder entfernt, weil dort nur B steht). Punktweise Form in Nr. 360 §4 (B). Folgerung R.2/R.3 in [Ohne (E)](STAERKE5_OHNE_E_FABLE.md). Primzahlfall als Nr. 335 (C). Satz D bringt nichts Neues; er macht nur die Quantoren explizit.
- **Literatur (Hinweise aus den Repo-Wachen, keine neue Suche):** Für Primzahlen ist der Fall $t=5$ aus Bruck 1963, Steinke 2000, Kokkala–Krotov–Östergård 2015 (Thm. III.6) und Ball 2012 rekonstruierbar ([Literaturwache 335](LITERATURWACHE_335_DOT.md) §1). Für beliebiges ungerades $q$ mit nur **einem** desarguesschen Dreierschnitt habe ich in den vorhandenen Wachen keine Fundstelle gesehen. Nächste Vorläufer: Penttila–Van de Voorde, *Extending pseudo-arcs in odd characteristic* (Lemma 11, Thm. 10–12; Tangentenargument für Bogenfamilien durch einen Punkt); Alderson–Bruen–Silverman, JCTA 114 (2007); Chen–Kaerlein 1973 (Stärke 4); Steinke 2000. Das Argument ist eine Seite Segre; ich halte es für folklorenah. **Nicht als neu melden.**
- Nichtlineare MDS-Codes der Stärke 5 mit Ebenenargumenten: außer den genannten Arbeiten und der Klassifikationsliteratur für kleine $q$ (KKÖ, Kokkala–Östergård 2016) keine Hinweise in den Repo-Wachen.

### 5. Was das Ergebnis nicht ist

Kein neuer Ausschluss für irgendein $q$. Für $q=5,7,9$ ist alles bekannt; für $q=11,13$ hängt Satz D an der offenen Vermutung über Ebenen von Primordnung; für $q\ge25$ zusammengesetzt hängt er an den Ebenen des hypothetischen Codes. Satz D sagt nichts über nicht desarguessche $\Pi(Z)$, und die Zeugen aus Nr. 363 (Hall(9) usw.: drei Bögen je τ, Rechnung D) zeigen, dass das Tripelargument dort nicht trägt. Der offene Kern bleibt (D3) bzw. (SS) ohne Ebenenannahme.

### 6. Rechnungen und Reproduktion

Lauf `STAERKE5-DESARGUES`, 25.12.2026, Zielzelle $CA(q^5;5,q+2,q)$ (nur Kontrollen, keine Suche, kein Array). Python 3.13.18, nur Standardbibliothek, ein Thread, Intel Xeon @ 2,10 GHz (4 Kerne, einer benutzt). Seed 20261225 nur für die Lagenauswahl bei $q=9$ in Teil B. Kein Zeitlimit erreicht. Laufzeit 99–102 s je Lauf, drei Läufe, `output.txt` bytegleich. Kein Durchsatz in `moves/sec` (keine Suchzüge), kein Bestwert.

| Teil | Was | Ergebnis | Laufzeit |
|---|---|---|---|
| A | $PG(2,q)$, $q=5,7,9,11,13$, Standardlage, alle Bögen der Form per Tiefensuche, alle Tripel | $N_{\text{Form}}=200, 588, 1296, 2420, 4056 = 2q^2(q-1)$; Klassen $a/b$ je Hälfte, keine vollständigen, keine mehrdeutigen; je τ genau 2 (eine je Klasse); kollineare τ: 0 | 12 s |
| B | Lagenunabhängigkeit | $q=5$: 465 Lagen, $q=7$: 1596 Lagen, $q=9$: 30 Lagen; je eine Kennzeile | 27 s |
| C | RS $[q+1,5]_q$, $q=7,11,13$, Dreierschnitt an $x=0,1,2$ mit Symbolen $1,3,4$ | $Z$ sind Geraden; je Familie $q^2(q-1)$ Bögen, Tangente in $V$ ist die verborgene Senkrechte über dem fehlenden Fixpunkt ($x_f$); alle $3q^2(q-1)$ verschieden und gleich der Menge der nicht vollständigen Bögen der Form (dazu 1176, 1210, 2028 vollständige $(q-1)$-Bögen); je τ genau 3, eine je Familie | 58 s |
| D | Hall(9) aus `staerke5_ohne_e/ebenen.py` (nur gelesen), alle 45 Lagen am Punkt 0 | 5 Lagen mit 192 Bögen ohne Dreier, 40 Lagen mit 384 Bögen und 144 Tripeln τ mit drei Bögen paarweise genau in τ (192 Dreier, wie `aaa 96, bbb 96` in `staerke5_ohne_e/output.txt`) | 3 s |

Zu Teil C: Mit drei verborgenen Geraden (Länge $q+1$) verteilt sich jede Familie auf eine eigene Tangente. Beim hypothetischen Code (Länge $q+2$) gibt es nur zwei verborgene Geraden $a,b$ für drei Familien. Das ist der Schubfachschluss von Satz D am lebenden Objekt. $q=5$ ist dort entartet (drei sichtbare Geraden, jede Wahl ist ein Bogen) und deshalb weggelassen.

```bash
cd scripts/fernziel/staerke5_desargues
sha256sum -c SHA256SUMS          # check.py, run_all.sh, output.txt
./run_all.sh                     # schreibt output.txt neu (deterministisch), Laufzeiten nach laufzeit.txt
sha256sum -c SHA256SUMS
```

SHA-256 `output.txt`: `76d223dd95988f47769ad3cd84cfa302710cb4e5762683764885b20210349cc7`.

Integrität: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer. Keine bestehende Datei geändert.

## Teil 2 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Registerpflege, keine neue Mathematik.** Satz D könnte Nr. 323 (Satz A′, $t=5$) und den Desargues-Satz aus Nr. 360 §4 in einer Zeile zusammenfassen, mit „Aussage für Primzahlen bekannt (Lit.-Wache 335), allgemein folklorenah“. Gegenlese aus anderer Modellfamilie nötig, Aufwand klein.
2. **Was ein echter Fortschritt wäre:** eine Code-Eigenschaft, die einen Dreierschnitt linear macht, ohne Ebenenannahme. Kandidaten im Bestand sind die Automorphismenschranken (Nr. 338, 339): Ein $p$-Element, das einen Dreierschnitt fixiert, gäbe für $q=p$ eine Elation bzw. eine Translationsstruktur. Ob das erzwingbar ist, habe ich nicht geprüft.
3. Für die Darstellung nach außen: Satz D als Kontrast zu Satz K benutzen, nicht als Gegenstück. Bei Stärke 4 ist der Abstand zwischen „unter Desargues“ (Nr. 320, bekannt) und „ohne Annahme“ (Satz K) genau der Beitrag des Projekts. Bei Stärke 5 fehlt der zweite Schritt noch.

## Credit

Fable (Satz A′, Satz L, Folgerung R), Codex/Astra und Sol (Nr. 360 §4), Opus (Gegenlese Nr. 360, Nr. 374), Gemini 4 Neon (Nr. 384), ChatGPT/Dot (Literaturwachen 320/321, 335; Bruck im Original). Diese Notiz ordnet nur ein; Rechnung neu.

## HANDOVER

```text
branch: claude/upbeat-knuth-4tb0jd (frisch von main @ 3cef7f5)
commit: siehe PR "Stärke 5: bedingter Satz unter Desargues?"
target: CA(q^5;5,q+2,q), q ungerade; Satz D (Desargues-bedingt), keine Suche
live_record: unverändert; kein Tabellenwert, kein Array
run_log_last3: GEGENLESE-R-PG (B) | STAERKE5-R-HALBKOERPER (C) | STAERKE5-S2 (B-r / C)
gate_status: verifiers 3/3 OK, test_verifiers 23/23, git diff main -- verifiers/ leer
files: 6 neu (Bericht, check.py, run_all.sh, output.txt, laufzeit.txt, SHA256SUMS) / 0 geändert / geschützte Pfade: leer
deviations: kein RUN_LOG-/STATUS-/THEOREMS-Eintrag (Auftrag: keine bestehenden Dateien ändern);
  Rechnung C ohne q=5 (entartet); Literatur nur aus Repo-Wachen, Steinke 2000 nicht im Original;
  Budget: Erstlauf 99 s, zwei Wiederholungen je ~100 s, gesamt ~5 min
unverified: Zusammenstellung Satz D (C, Bausteine B + Bruck/Segre); D2 (a),(b),(d) Handbeweis C;
  D2 (c) Literatur zweite Hand; Teilaussagen zu Primordnung (Gluck u. a.) aus dem Gedächtnis;
  Rechnung A/B/C/D ein Programm (kein Gegenprogramm)
repro: cd scripts/fernziel/staerke5_desargues && ./run_all.sh && sha256sum -c SHA256SUMS
  output.txt 76d223dd95988f47769ad3cd84cfa302710cb4e5762683764885b20210349cc7
decision_question: (1) Satz D mit Nr. 323/360 §4 als eine B-Zeile registrieren (nach Fremdgegenlese)?
  Formel: Pi(Z) desarguessch => 2 Bögen je tau < 3; Vorhersage: kein neuer Tabellenwert; Tabellenwert: unverändert.
  (2) Oder nur als Einordnung belassen; Stärke-5-Arbeit weiter an (D3)/(SS) ohne Ebenenannahme.
```
