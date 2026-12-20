# Literaturwache zu Nr. 317: Ordnung 9 unter dem Namen Laguerre-Ebene

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Recherchestand: 20. Dezember 2026. Nur gelesen; keine Repo-Änderung.

| Punkt | Urteil | Maßgebliche Fundstelle |
|---|---|---|
| 1. Kein beliebiger \((11,9^4,8)_9\)-MDS-Code, also kein \(\mathrm{OA}(6561;4,11,9)\) mit Index 1. | **Bekannt als direkte Folgerung zweier publizierter Sätze.** Keine frühere wörtliche Formulierung in dieser OA-/Code-Notation festgestellt. | Steinke 1992, Satz C, und Dür 1994 für den projektiven RS-Code \([10,3,8]_9\); Herleitung §3. |
| 2. Alle \((10,9^3,8)_9\)-MDS-Codes sind zum projektiven RS-Code äquivalent. | **Bekannt.** Das ist genau Steinkes Klassifikation der Laguerre-Ebenen der Ordnung 9. | Steinke 1992, Satz C, S. 259; Äquivalenz der beiden Beschreibungen §1. |
| 3. Überdeckungsradius des projektiven RS-Codes \([10,3,8]_9\). | **Bekannt:** \(\rho=6\). Die Aussage \(\rho=q-k\) für projektive RS-Codes der Länge \(q+1\) ist bei Dür keine voraussetzungslose Formel für alle \(q,k\). | Dür 1994, Discrete Math. 126, S. 99–105; genaue Bedingungen und zweite Fundstelle §2. |

**Konsequenz:** Nr. 317 bestätigt einen alten Befund in OA-Sprache. Nicht mehr „kleinster offener Fall“ oder „erster neu gelöster Fall“ schreiben. Ein eigener Beitrag kann die dokumentierte Reproduktion, der direkt in Codekoordinaten formulierte Prüfer oder eine spätere Formalisierung sein, nicht die Priorität der Klassifikations- und Nichtexistenzaussagen.

## 1. Der übersehene Prioritätstreffer: Steinke 1992

Günter F. Steinke, *A Remark on Benz Planes of Order 9*, **Ars Combinatoria 34 (1992), 257–267**, [Verlag](https://combinatorialpress.com/ars-articles/volume-034-ars-articles/a-remark-on-benz-planes-of-order-9/), [Originalscan, S. 259](https://combinatorialpress.com/article/ars/Volume%20034/volume-34-paper-26.pdf#page=3). Im Scan steht in **Theorem C**:

> “A Möbius plane or a Laguerre plane of order 9 is miquelian.”

Satz A auf derselben Seite schließt ausdrücklich Hall-, duale Hall- und Hughes-Ebene als abgeleitete projektive Ebenen einer Laguerre-Ebene der Ordnung 9 aus. Das ist keine Klassifikation nur der additiven oder elation-Laguerre-Ebenen. Die in Steinkes Abstract genannte zusätzliche Minkowski-Ebene ist **keine** Laguerre-Ebene. Steinke stützt sich auf die Klassifikation der Ovale in den nichtdesarguesschen Ebenen; die Rechnung im Repo nutzt damit einen geometrisch verwandten Zugang.

**Warum das genau Punkt 2 ist.** Aus einem Index-1-OA mit Stärke 3, \(q+1\) Spalten und \(q^3\) Zeilen werden Punkte \((j,a)\) (Spalte \(j\), Symbol \(a\)); die Punkte einer Spalte bilden eine Parallelklasse. Jede Zeile ist ein Kreis und trifft jede Parallelklasse genau einmal. Das OA-Axiom bedeutet, dass drei Punkte aus verschiedenen Klassen auf genau einem Kreis liegen. Für die Tangentialbedingung in Steinkes Axiom (B2), S. 257, sei \(p\) auf einem Kreis \(K\) und \(x\) außerhalb von \(K\) in einer anderen Klasse. Es gibt \(q\) Kreise durch \(p,x\). Genau \(q-1\) davon treffen \(K\) noch einmal, je einer für die \(q-1\) übrigen Parallelklassen. Diese Kreise sind verschieden, denn zwei verschiedene Kreise können keine drei Punkte teilen. Der verbleibende Kreis ist der eindeutige Tangentialkreis. Vier nichtparallele, nicht gemeinsam auf einem Kreis liegende Punkte erhält man, indem man nach drei Punkten in der vierten Klasse einen vom erzwungenen Kreis abweichenden Punkt wählt. Die Konstruktion ist umkehrbar. Inzidenzisomorphien entsprechen genau der Permutation der Spalten und der unabhängigen Umbenennung der Symbole.

**Welcher Code entsteht?** In der miquelianischen Ebene über \(\mathbb F_9\) ist das Modell der Kegel \(Y^2=XZ\) in \(\mathrm{PG}(3,9)\) ohne Spitze \([0:0:0:1]\); Kreise sind Schnitte mit Ebenen, die die Spitze nicht enthalten. Die Generatoren sind über \(t\in\mathbb F_9\) durch \([1:t:t^2:y]\) und für \(t=\infty\) durch \([0:0:1:y]\) beschrieben. Die Ebene mit Gleichung \(W=aX+bY+cZ\) erzeugt daher die Zeile \(((a+bt+ct^2)_{t\in\mathbb F_9},\,c)\). Das ist genau \(\mathrm{PRS}(10,3)\), nicht der bei Länge 10 punktierte oder auf nur neun endliche Stellen beschränkte Code.

## 2. Dürs Radius und Geltungsbereich

Arne Dür, *On the covering radius of Reed—Solomon codes*, **Discrete Mathematics 126 (1994), 99–105**, [DOI und Verlagsabstract](https://doi.org/10.1016/0012-365X(94)90256-9). Die allgemeine Aussage in anderer Notation: Für einen doppelt erweiterten RS-Code der Länge \(q+1\), Dimension \(k\) und Mindestdistanz \(d=q+2-k\) ist der Überdeckungsradius \(d-1\) oder \(d-2\). Für \(3\le d\le q\) gilt \(\rho=d-2\) genau dann, wenn der \((q+1)\)-Bogen der normalen rationalen Kurve in \(\mathrm{PG}(d-2,q)\) vollständig ist. Gemeint ist die projektive Dimension \(d-2=q-k\) der **Prüfmatrixgeometrie**, nicht die Dimension \(k-1\) der Erzeugermatrixgeometrie.

Den expliziten numerischen Geltungsbereich geben [Jun Zhang und Daqing Wan, *On Deep Holes of Projective Reed-Solomon Codes*, Prop. I.4](https://arxiv.org/html/1605.02423#S1.SS1), mit Referenz [9] auf Dür, wie folgt wieder: Für ungerades \(q\) gilt \(\rho(\mathrm{PRS}(q+1,k))=q-k\), falls
\[
 2\le k<\frac{\sqrt q}{4}+\frac{39}{16}
 \quad\text{oder}\quad
 6\sqrt{q\ln q}-2\le k\le q-2.
\]
Insbesondere \(q=9,k=3\): \(3<51/16\), somit \(\rho=9-3=6\). **Zweite publizierte Begründung:** Zhang–Wan, Satz I.5(2), beweist dieselbe Formel für \(q=p^2\) bei ungeradem \(p\) und \(2\le k\le2p-3\). Für \(p=3,k=3\) greift dieser Satz direkt. Die allgemeine geometrische Aussage wurde im Originalabstract Dürs geprüft; die numerischen Schranken und das strikte Ungleichheitszeichen entstammen der gesetzten Fassung bei Zhang–Wan. Dürs nummerierte Volltext-Satzstelle konnte ich nicht verlässlich einsehen; keine Satznummer ergänzt.

## 3. Punkt 1 ist eine unmittelbare Folgerung

Angenommen, es gebe einen beliebigen \((11,9^4,8)_9\)-Code \(D\). Fixiere in einer Koordinate ein Symbol und streiche danach diese Koordinate. Index 1 ergibt eine Verkürzung mit \(9^3=729\) Wörtern, Länge 10 und Abstand 8. Nach §1 ist sie äquivalent zu \(\mathrm{PRS}(10,3)\). Wähle ein Wort aus einer anderen Symbolschicht des ursprünglichen Codes; solche Schichten sind wegen des OA-Axioms nichtleer. Auf den verbleibenden zehn Koordinaten hat es von **jedem** Wort der fixierten Schicht Abstand mindestens sieben: In der entfernten Koordinate konnten sie höchstens einen Abstandspunkt verlieren. Diese Aussage überlebt die Koordinaten- und Symbolpermutationen, da sie Hamming-Isometrien sind. Sie widerspricht \(\rho=6\).

Damit ist die Nichtexistenz nicht auf lineare oder additive Codes beschränkt. \(\mathrm{CAN}(4,11,9)\ge6562\) folgt ebenfalls sofort: Bei 6.561 Zeilen muss jede der \(9^4\) Belegungen jeder Viererprojektion genau einmal vorkommen. Für dieses Argument wird keine Annahme über GF(9)-Struktur des hypothetischen längeren Codes benötigt.

## 4. Abgrenzung und Einreichung

Gelesene Projektquellen: [Opus-Bericht](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_4_11_9_OPUS.md), [Abnahme 2, Nachtrag 126](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md) und [MDS-Lage](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_LAGE_CLAUDE.md). In Nachtrag 126 ist der Übergang von Länge 10 auf 7-MOLS eine **einmalige** Verkürzung (zweimal ab Länge 11). Das ist redaktionell zu präzisieren, unabhängig vom Prioritätsbefund.

Die engere Suche unter den Code-Begriffen hatte u. a. [Kokkala–Östergård 2016, Einleitung](https://arxiv.org/pdf/1504.06982) (unbeschränkte Klassifikationen für \(q\le8\); die dort erwähnte Ordnung 9 betrifft Zweidimensionales), [Ball–Gamboa–Lavrauw, Tabelle 3](https://arxiv.org/pdf/2012.06183) (**additive** Eindeutigkeit bei Länge 10 und Dimension 3) und [Alderson 2026, v3](https://arxiv.org/abs/2604.03784v3) (Gleichheitsfall einer anderen Längenschranke; bei \(s=0,k=4,q=9\) wäre das Länge 12, nicht 11) ergeben. Das Fehlen in dieser engeren Suche war kein Offenheitsbeleg. Sobald der exakte Steinke-Treffer vorlag, habe ich die weitere Prioritätssuche zu Punkten 1 und 2 beendet und nur die Fundstelle, die Übersetzung und den Radius verifiziert. Die Obergrenze von 15 Quellen wurde nicht erreicht.

**Vorgeschlagener Text für eine Einreichung oder Projektnotiz:**

> Als Reproduktionsfall betrachten wir \(\mathrm{OA}(729;3,10,9)\) mit Index 1. Seine Eindeutigkeit ist äquivalent zu Steinkes Klassifikation der Laguerre-Ebenen der Ordnung 9 (1992, Satz C); das miquelianische Modell ist \(\mathrm{PRS}(10,3)\). Dessen Überdeckungsradius 6 ist nach Dür (1994) bekannt. Zusammen schließen diese Ergebnisse \(\mathrm{OA}(6561;4,11,9)\) auch ohne Linearitätsannahme aus. Unser Rechenlauf reproduziert die Klassifikation und den Radius direkt in Codekoordinaten.

Als eigenständige **neue** mathematische Einreichung zu Nr. 317 würde ich das nicht verwenden. Für eine methodische Einreichung müsste ein zusätzlicher Beitrag klar ausgewiesen werden, etwa ein wiederverwendbares zertifiziertes Verfahren oder eine damit tatsächlich neue Zelle. Die beiden Offenheitsbehauptungen in der Lageanalyse sollten zurückgenommen werden.
