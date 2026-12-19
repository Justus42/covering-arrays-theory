Außerhalb der Stufen, ungeprüft, kein Status.

# CA: Stabilität eines Austauschs mit wenigen Steuerkoordinaten

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Eigenständiger Prosabeweis mit klassischem Geometrie-Eingang. Keine Repo-Änderung, kein Lean und keine unabhängig gegengelesene Herleitung. Anschluss: [Zwei-Anker-Schichtrechnung, §1](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md).

| Aussage | Belegart | Grenze |
|---|---|---|
| In einer Zwei-Anker-Schicht, aus ganzen Nebenklassen eines gemeinsamen Prüfmodells mit r Steuerkoordinaten gebaut, gilt für 2≤r<√q die Löschschranke τ≤[rq/(√q−r)+r+1+binom(r,2)]c. | hergeleitet, mit Bruen | Gemeinsames exaktes Nebenklassenmodell vorausgesetzt. |
| Für r=o(√q) ist dies τ=o(qc). Bei nur einer Steuerkoordinate gilt im relevanten Fenster c=O(q^(q−3)) sogar τ≤2c für hinreichend großes q. | hergeleitet | Kein Ausschluss nichtaffiner oder nur approximativ passender Modelle. |
| Lemma Z allgemein. | offen | Es fehlt ein Übergang von einer beliebigen teuren Schicht zu einer geeigneten Struktur oder ein strukturfremder Zeuge. |

## Modell

Sei q eine Primzahlpotenz. Nach Fixieren der zwei äußeren Anker betrachten wir eine Schicht S auf **q alten Koordinaten**, Stärke q−2, mit q^(q−2)+c Zeilen. Unterteile diese alten Koordinaten in r Steuerkoordinaten a und n=q−r übrige Koordinaten x. Die Modellannahme ist, dass für jedes a die erlaubten x aus ganzen Nebenklassen derselben Matrix H∈F_q^(2×n) bestehen:
\[
 S=\{(a,x): Hx\in T_a\},\qquad T_a\subset\mathbb F_q^2,
\]
wobei die Spalten h_j von H paarweise unabhängige Richtungen sind. Es sei n≥2. Jede Kombination (a,s), s∈T_a, steht für einen ganzen Block von F=q^(n−2) Zeilen. Mindestabstand innerhalb dieser Klasse ist mindestens 3. Es gibt q^r+e solcher Blöcke mit c=eF. Jedes T_a ist nichtleer, weil das Weglassen zweier x-Koordinaten die Deckung verlangt.

## Der geometrische Schritt

Fixiere r−1 Steuerwerte und variiere den verbleibenden Steuerwert. Der entstehende Streifen besitzt q+e_s Blöcke; in jeder festen Steuerrichtung summiert sich e_s zu e. Sein Syndrombestand U_s, als Menge ohne Vielfachheiten, schneidet jede affine Gerade in jeder der n Richtungen ⟨h_j⟩. Denn Deckung nach Weglassen der beweglichen Steuerkoordinate und einer x-Koordinate j verlangt, dass für jeden Rest-x-Wert ein Syndrom in der zugehörigen Nebenklasse modulo ⟨h_j⟩ auftritt. Der Rest-x-Wert erzeugt alle q Nebenklassen, da nach Löschen von j wenigstens eine zu h_j unabhängige Spalte bleibt.

Füge zu U_s die r+1 Fernpunkte der **nicht** getesteten Richtungen hinzu. Damit entsteht eine projektive Blockierungsmenge: Geraden der getesteten Richtungen trifft U_s, sonst trifft sie der Fernpunkt; die Ferngerade ist ebenfalls getroffen. Nach [Bruens Blockierungsungleichung](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/52A3802B5E2B5420E92F8E446BE5460F/S0008414X0005330Xa.pdf/partial-spreads-and-replaceable-nets.pdf) hat eine Blockierungsmenge ohne vollständige Gerade mindestens q+√q+1 Punkte. Gilt e_s<√q−r, liegt unsere Größe höchstens bei q+e_s+r+1<q+√q+1. Es gibt daher eine volle projektive Gerade. Sie ist nicht die Ferngerade, da dort nur r+1 Punkte gewählt sind. Ihre affine Gerade L_s hat q Syndrompunkte in U_s, und ihre Richtung ist eine ungetestete. Außerhalb L_s liegen höchstens e_s Blöcke, mit Vielfachheit gezählt.

## Löschrechnung für r≥2

1. **Schlechte Streifen vollständig streichen.** Je Steuerrichtung gibt es höchstens e/(√q−r) Streifen mit e_s≥√q−r. Sie kosten insgesamt höchstens q e/(√q−r)+Σ_schlecht e_s Blöcke. In den übrigen Streifen streiche die Blöcke außerhalb L_s, was höchstens Σ_gut e_s kostet. Insgesamt über r Richtungen höchstens rq e/(√q−r)+r e.
2. **Je Steuerwort höchstens einen Block behalten.** Das kostet höchstens e weitere Blöcke, da anfangs jedes der q^r Wörter belegt war.
3. **Syndromwiederholungen in jeder Steuerebene entfernen.** Fixiere alle Steuerwerte außer zwei. Die Projektion nach Weglassen genau dieser zwei Steuerkoordinaten verlangt, dass in jeder solchen Ebene alle q² Syndrome auftreten. Pro Paar von Steuerrichtungen gibt es deshalb, über seine Ebenen addiert, im Ausgangsbestand genau e wiederholte Blöcke. Auch nach den bisherigen Löschungen kostet es höchstens e Blöcke, diese Wiederholungen zu beseitigen. Über die Paare kostet das höchstens binom(r,2)e.

Jetzt haben alle verbliebenen Zeilen Abstand mindestens 3. Bei gleichen Steuerwerten liegen sie in genau einer alten Abstand-3-Klasse. Bei einem Unterschied in genau einer Steuerposition liegen ihre verschiedenen Syndrome auf einer ungetesteten Geraden, also müssen mindestens zwei x-Positionen verschieden sein. Bei genau zwei unterschiedlichen Steuerpositionen sind die Syndrome verschieden (Schritt 3), also muss mindestens eine x-Position verschieden sein. Drei Steuerunterschiede genügen direkt. Multiplizieren der Zahl gelöschter Blöcke mit F liefert die angegebene Schranke.

Falls r=o(√q), gehen die Koeffizienten geteilt durch q gegen null. Das schließt die ganze exakte Modellklasse als Zeuge gegen die gewünschte lokale Löschstabilität aus.

## Eine Steuerkoordinate

Bei c=O(q^(q−3)) ist e=O(1); der einzige Streifen ist für große q gut. Wähle eine Vorkommnis jedes der q Syndrome auf seiner Geraden. Man hat damit e Blöcke verworfen. Da ursprünglich alle q Steuerwerte vertreten waren, können höchstens e Steuerwerte nun fehlen. Behält man anschließend nur einen gewählten Block je noch vorkommendem Steuerwert, gehen höchstens nochmals e Blöcke verloren. Die Syndrome sind weiterhin verschieden und liegen auf einer ungetesteten Geraden. Daraus folgt wie oben Mindestabstand 3 und τ≤2c.

## Wo als Nächstes suchen?

Diese Familie erlaubt echte Austausche von vielen Zeilen, nicht bloß das Hinzufügen zu einem unveränderten OA. Trotzdem kann sie die geforderte Löschzahl Ω(qc) nicht erzeugen. Einen Zeugen würde ich nun entweder mit unterschiedlichen Prüfräumen in den Fasern oder mit nur teilweiser Besetzung der Nebenklassen suchen. Die andere Richtung ist ein fehlertoleranter Ersatz für den Blockierungsschritt: fehlen Richtungsgeraden, ist Bruen nicht unmittelbar anwendbar, und das Auffüllen je Richtung kann dieselben Ausreißer mehrfach berechnen. Keine Aussage über beliebige Schichten und kein Beweis von Lemma Z.

