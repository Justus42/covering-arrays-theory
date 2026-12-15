# Mittelflächen 2 – Zuordnung zur weniger geteilten Geraden

**Ergebnis (C, Handbeweis zur Gegenlese).** In Klasse (a) gilt Lemma Z für
**`ML = o(q)`**, insbesondere für **`L = o(q)` bei beschränkter
Geradenbesetzung**. Es reicht sogar ein gewichtetes Mittel U statt M (§2).
Für den Überschuss folgt

`d = Ω(q^{q−2} √(q/(LU)))`.

Das ergänzt [MF, Nr. 208/209](R3_TQ_MITTELFLAECHEN_ASTRA.md).
Für beliebiges M bleibt dessen allgemeine Schwelle bestehen.
**Modell (C, §3)** zu Nr. 210. Alle q Würfel durch dieselbe volle Fläche
können zugleich die lokale Größenordnung `P(F) = Θ(qL)` bei
`L ~ q^{2/3}` erreichen, schon mit `M ~ q^{1/3}`. Die globale
Fortsetzung ist offen.

15.12.2026 · R3/R4 · `MITTELFLAECHEN-2` · Codex (GPT-6, Projektname Astra) ·
`CA(q^q+d; q,q+2,q)` · Basis `3753faf`.


> **Korrekturen nach Gegenlese (Claude Opus, [Gegenlese](R3_TQ_GEGENLESE_MF2_OPUS.md), [Nachtrag 54](R3_TQ_ABNAHME_2_CLAUDE.md)):**
> - K1: `D_g` hängt nur von `g` ab, `k` nur von `F`, `e_g = D_g − 1 − k` von beiden.
> - K2: `U = max(1, Σr/(4Jd))` ist höchstens das ungewichtete Mittel von `r` über die Paare `(G, g)` und hängt von `S` ab; „Lemma Z für `LU = o(q)`“ heißt: auf jeder Folge von Arrays der Klasse (a) mit `L·U(S) = o(q)`; als Klassenbedingung genügt `ML = o(q)`.
> - K3: Alle benutzten `g′` liegen quer zu `g`, daher `Σ e_{g′} ≤ E − e_g`; gleichwertig zu (2): `h ≤ [(k+1)(m_G−1) + rE]/D_g`.
> - K4: Explizit `d ≥ q^{q−2}·√(q/(LU))/439` für `q ≥ 8` (`/682` für `q ≥ 4`); `q ≥ 8` wird in (1)–(3) nicht gebraucht.
> - K5: MF2 *ergänzt* MF (als `d`-Schranke nur bei `L² > Mq` stärker). Als Aussage über Lemma Z ist Nr. 209 in Nr. 208 ∪ MF2 enthalten. Stand in Klasse (a): Lemma Z für `L = o(q^{2/3})` oder `LU = o(q)`.

## 1. Vom Test zur Zuordnung

Abgleich mit dem [Register](../THEOREMS.md), Zeilen Satz A/A′, Korollar
Z(a), Lemma R und Nr. 208/209, samt [Gegenlese](R3_TQ_GEGENLESE_MF_OPUS.md).
A/A′ beschränken Naben oder Würfel. Hier gelten genau die Voraussetzungen
von MF. Dessen §2.2 zählt die Schnittpositionen in einem Würfel insgesamt.
Für die globale Lastteilung ist dagegen entscheidend, wie viele Punkte
**pro einzelner Geraden** g nach der Zuordnung bleiben. Ein hoher Teilungsgrad
von g soll diese Zahl um denselben Faktor senken. Damit lässt sich über alle
Richtungen und alle vollen Flächen summieren, ohne die Projektionen verschiedener
Würfel auf F paarweise vergleichen zu müssen.

**Messung vor dem Beweis.** Die sieben Testmengen der Gegenlese bei q = 5
liefern in den Würfeln ohne volle Querfläche keinen einzigen Zusatzpunkt
mit zwei positiven e-Werten (Definition unten). Deshalb Erweiterung auf
vier Geraden in der Bildebene bei q = 11. Die Rechnung prüft auch den Fall
mit Wiederholungen. Bei Wahl des größeren e scheitert die lokale Abschätzung
bereits bei q = 11 (§4).

## 2. Satz MF2 (C)

Sei `S ⊆ [q]^{q+2}` eine Menge von `B+d` Punkten, `B=q^q`, die jede
Koordinaten-2-Fläche trifft. Jede Fläche G ist eine volle Permutation oder
leicht mit `m_G ≤ L`, `1 ≤ L < q/2`, `q ≥ 8`. Setze `J=binom(q+2,2)`.
Dann `Σ_G(m_G−1)=Jd`. Für eine volle Fläche F verwenden wir die Notation
von MF einschließlich K1–K4.

- k zählt die lateinischen Würfel durch F. Für jede der 2q Geraden g in F
  gilt `D_g = 1+k+e_g`, wobei D alle vollen Flächen durch g zählt und e
  die weiteren aus nicht lateinischen Würfeln. Nur e hängt auch von F ab.
  Schreibe `E=Σ_{g in F} e_g`.
- `λ_g=Σ_{G leicht durch g}(m_G−1)`, `P(F)=Σ_{g in F} λ_g/D_g`.
  MF (2) und §2.1 (W2, K2) geben für **jedes** E
  `Σ_F P(F) ≤ 2LJd` (Summe über volle F) und
  `P(F) ≥ E q²/[16(q(k+1)+E)]`.
- Für jede leichte Fläche G mit `m_G ≥ 2` und jede Gerade g darin mit
  `D_g>0` sei `r(G,g)` die größte Besetzung einer zu g quer in G liegenden
  Koordinatengeraden. Setze `U=max(1, Σ_{G,g} r(G,g)/(4Jd))` über diese
  Paare. Wegen höchstens `2m_G ≤ 4(m_G−1)` solcher g pro G gilt
  `1 ≤ U ≤ M ≤ L`, mit M der maximalen Geradenbesetzung. Hier ist d positiv
  nach K3′ und `v(G) ≤ q(m_G−1)`.

### 2.1 Lokale Rechnung

Fixiere F mit freien Richtungen i,j und eine Richtung c, in der es keine
volle Querfläche gibt. Projiziere jeden Punkt von S im Würfel außerhalb F
längs c auf F. Unter den beiden Geraden der Projektion wähle g mit dem
kleineren e (Gleichstand beliebig). Schreibe `h=h(F,g,c)` für die Anzahl
der g zugewiesenen Punkte. Die leichte Fläche `G=g+L_c` enthält genau
einen F-Punkt, also `h ≤ m_G−1`. Für `h>0` gilt

`h e_g ≤ r(G,g) (E−e_g)`.                                           (1)

Denn die Projektionen auf g unterscheiden sich durch die jeweils andere
Gerade g′ in F. Zu jeder solchen g′ gehören höchstens r Punkte auf der
c-Geraden über dem Schnittpunkt, auch wenn dieser in S liegt. Für jede
benutzte g′ ist `e_{g′} ≥ e_g`. Summieren über die verschiedenen g′
beweist (1). Insbesondere gilt auch bei `e_g=0`

`h/(k+1) ≤ (m_G−1)/D_g + r(G,g) E/((k+1)D_g)`.                     (2)

Das folgt durch Multiplikation mit D und `D_g=1+k+e_g`.
Gerade der Faktor `1/D_g` im **zweiten** Summanden erlaubt das Teilen.

### 2.2 Summe und Wertbilanz

Wähle `0 < A ≤ q/4`. Für `k<q/4, E<A` gibt es mindestens
`q−k−E ≥ q/2` Richtungen wie in §2.1. Jede liefert mindestens `q−1`
Punkte, da jede andere parallele Schicht getroffen wird. Daher ist
`Σ_{g,c} h ≥ q²/4`. Nach Lemma K gilt für diese F

`v(F) ≤ 2q(q−1)/(k+2) ≤ 8 Σ_{g,c} h/(k+1)`.

Summiere (2) für diese F und nur positive h. Der erste Term summiert
sich auf höchstens `Σ_F P(F)`, weil G bei gegebenem g die Richtung c
festlegt. Auch im zweiten Term ist bei festem (G,g) das c fest. Es
bleiben höchstens `D_g` Möglichkeiten für F. Mit `E/(k+1) ≤ A`
ist der zweite Term in Summe also höchstens `4AUJd`. Zusammen folgt
für den Wert dieser Gruppe die Schranke `(16L+32AU)Jd`.

Bei `E ≥ A` gibt MF durch Monotonie
`P(F) ≥ Aq/[32(k+1)]`, also `v(F) ≤ 64(q/A)P(F)`.
Für die verbleibenden F mit `k ≥ q/4` reicht `v(F) ≤ 8(q−1)`.
Leichte Flächen haben `v(G) ≤ L(m_G−1)`. Somit über alle Flächen

`Σ_G v(G) ≤ (17L+8+32AU+128qL/A) Jd ≤ 545 √(qLU) Jd`,              (3)

wobei rechts `A=√(qL/U)/4 ≤ q/4` eingesetzt ist.
Mit K3′ und [Lemma R](claude/R3_TQ_SATZ_E_FABLE.md#4-reduktion-e-nur-für-wertvolle-flächen)

`d ≥ (q−1)B / (q+1+545J√(qLU))`,    `η_ε ≤ (545/ε)√(LU/q)`.

Das beweist die Behauptung ohne Fensterannahme. Im Vergleich zu Nr. 209
ersetzt man bei `U=M` die Bedingung `ML⁴=o(q³)` durch `ML=o(q)`,
was oberhalb von `q^{2/3}` mehr erlaubt. Die Schranken aus MF bleiben
daneben gültig. Im Fenster `d ≤ C q^{q−2}` muss nun `U=Ω_C(q/L)`
gelten. Einzelne lange Geraden allein liefern diese Mittelwertbedingung
noch nicht.

## 3. Ein gemeinsames Modell aller Würfel durch F (C)

Für ganzzahliges `s≥3` setze `q=s³, L=s²+1`. Benutze Symbole ab 0.
In der Ebene mit allen Außenkoordinaten null liege `F∩S={(a,a)}`.
Markiere in der ersten Koordinate die Werte `I=[0,s−1]`, in der zweiten
`J₀={0} ∪ [s+1,2s−1]`. Für jeden der 2s markierten Schnitte reserviere
s eigene Außenrichtungen. Die Würfel schneiden sich paarweise genau in F.

1. Im reservierten Würfel zum Schnitt `i=b` füge für jede Schicht
   `t=1,…,q−1` den Punkt `(b,b+t,t)` hinzu (mod q), für `j=b`
   entsprechend `(b+t,b,t)`. Genau der reservierte Querschnitt wird
   voll. Die Gegenschnitte außer beim Wert b bekommen je einen Zusatzpunkt.
2. In jeder der übrigen `q−2s²` Richtungen füge in Schicht t genau
   `(t mod s, J₀[⌊t/s⌋ mod s], t)` hinzu, mit aufsteigender Indizierung
   ab 0. Jede Position im markierten Rechteck kommt s-mal vor, außer
   `(0,0)` mit s−1. Dies ist seine einzige Diagonalposition. Daher
   `M=s` einschließlich F und jede leichte Querfläche hat höchstens
   `1+s²` Punkte. Alle parallelen Schichten außer F sind Singletons.

Somit gilt in jedem dieser Würfel die Flächenbedingung. Es ist `k=0`,
`E=2s²`, mit `D=s+1` auf markierten Geraden und sonst 1.
Setze `V=q−s+s/(s+1)`, die Summe der Kehrwerte je Richtung. Direkt folgt

`P(F) = (q−2s²)·2(q−1)/(s+1) + 2s·(sV−(s−1)−1/(s+1)) ~ 4qL`.

Im zweiten Term fehlt jeweils der Gegenschnitt b, unter den s Werten
genau einmal ein markierter. Außerhalb der markierten Zeilen und Spalten
trifft keine Zusatzprojektion F, also haben dort alle leeren Positionen
Typ 2 und `v(F) ~ q²`. Auch `W ~ L` und `ML ~ q`.
Somit lässt sich aus diesen Würfeln allein keine punktweise Forderung
`P(F) ≫ qL` im Sinne eines divergierenden Quotienten ableiten.
**Grenze des Modells.** Flächen mit zwei freien Außenrichtungen werden
nicht geprüft und können leer sein. Weder ein globales Gegenkonto für
(2) von MF noch ein Gegenbeispiel zu Z folgt daraus.

## 4. Messung und Reproduktion

[check.py](../../scripts/fernziel/mittelflaechen_2/check.py) nutzt die
Konfigurationen aus [check_mf.py](../../scripts/fernziel/mf_gegenlese/check_mf.py).
Für `S=Λ⁻¹(W)` genügt je ein Vertreter unter Translation um `ker Λ`.
Rang 3 und Unabhängigkeit jedes Spaltenpaares werden geprüft. Der Kern wirkt
frei auf Geraden und Flächen, da kein Kernvektor mit höchstens zwei
Trägerstellen außer 0 existiert. Somit haben alle dieselbe Orbitgröße.
Die Schichtindizes werden auch für abhängige Tripel einzeln durchlaufen.
Für q = 11 ist W die Vereinigung der Geraden `a=0, b=0, a+b=1, a−b=3`
in `z=0`. Drei Spaltensätze `(a,b,1)`, jeweils auch mit letzter Spalte
`(1,2,0)`. Jede Fläche wird auf Klasse (a) geprüft.

| q | M | Mengen | Zugewiesene Punkte mit positivem e je Menge (Orbitvertreter, T=1) |
|---|---|---|---|
| 5 | 1 oder 2 | 7 | jeweils 0 |
| 11 | 1 | 3 | 34, 44, 19 |
| 11 | 4 | 3 | 77, 108, 22 |

Geprüft sind Kapazität, (1) und die Summe der normierten Beiträge
`h e_g/(r E D_g)` je G (höchstens `2m_G`), auch eingeschränkt auf
`e_g ≥ T` für T = 2, 3. Negativkontrolle `MF2_NEG=1` beim ersten Befehl
wählt das Maximum und scheitert bei four-0 mit `2·3 > 1·(7−3)`.
[star.py](../../scripts/fernziel/mittelflaechen_2/star.py) zählt die Würfel
aus §3 nach Typ mit Vielfachheit und prüft die exakte Preisformel.
Für s = 3, 4, 5, 8, 12 ergibt sich `P/(qL)` gerundet 2,03 / 2,51 /
2,80 / 3,25 / 3,50. Die Asymptotik folgt nur aus dem Handbeweis.

```sh
python3 -I scripts/fernziel/mittelflaechen_2/check.py
python3 -I scripts/fernziel/mittelflaechen_2/star.py
```

SHA-256 der verketteten Standardausgabe mit LF
`13c54dd163d0a663c3c57a4db24512474368cbf53b280b9437684f9095bfa0ed`.
Python 3.12.14, Standardbibliothek, Seeds 20261215 und 42, Stern deterministisch,
AMD EPYC 9V74, 1 Thread, Kontrolllauf 7,03 s, Wiederholung 6,46 s (identisch). Kein Suchbudget, keine
CA-Kandidatensuche, Durchsatz und Bestwert entfallen.

## 5. Offene Punkte

| Frage | Stand | Fehlender Schritt |
|---|---|---|
| Klasse (a), `LU=o(q)`, insbesondere geradeneinfach bis `L=o(q)` | C | Gegenlese von (1)–(3) |
| Allgemein ab `q^{2/3}`, `LU ≳ q` | Modell C, global offen | Gemeinsame Nutzung über verschiedene F trotz langer Quergeraden begrenzen |
| Lineares L, auch geradeneinfach | offen | Auch leichte Flächen können nach Lemma R wertvoll sein |
| Lochschnitt und allgemeines Z | offen | Kernmengen garantieren weder volle Permutationen noch Treffer jeder Schicht |

[Nachträge 49–52](R3_TQ_ABNAHME_2_CLAUDE.md) trennen den Nabenzweig
(Nr. 202/203) von der Färbungsfrage (Nr. 204–206). Nr. 211 (C) fordert
bei Verletzung von F_M Kernmasse auf linear großen Flächen. MF2 schließt
diese Möglichkeit nicht aus.
