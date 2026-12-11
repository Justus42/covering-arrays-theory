# Gegenlese KV (Fable) — sieben tragende Stellen

**Ergebnis:** Alle sieben ausdrücklich nummerierten tragenden Stellen sind im jeweiligen vorgesehenen Modell korrekt (bei Rang 4: paarweise unabhängige Spalten). Auch das Scheibenkorollar, Satz Fl und die beiden Implikationen KV-P/KV-2 ⇒ Z sind korrekt. **Aber die anschließende Forschungsdiagnose KV-Q ist falsch, nicht nur offen:** Ein perfekter Hammingcode vereinigt mit einem kleinen Koordinatenteilwürfel hat im billigen Fenster keine Hamminglöcher, aber sogar `Q = Ω(q²b)`. Damit ist die vorgeschlagene universelle Schranke `Q=o(qb)` widerlegt; KV-H selbst bleibt offen. Die unbedingte Behauptung `m_F≤q` ist ebenfalls falsch. Keine dieser Korrekturen betrifft Lemma N oder die Rang-4-Schranke. Außerdem ist der Satz über verschiedene perfekte Codes in §2.5 in seiner wörtlichen Form falsch (sie können sich schneiden).

## 0. Lesestand, Umfang und Prüfverfahren

Repo [`Justus42/covering-arrays-theory`](https://github.com/Justus42/covering-arrays-theory), Branch `claude/synthese-kv`, fixierter Commit [`0748886894c45f49f970265c3b36563317318d66`](https://github.com/Justus42/covering-arrays-theory/commit/0748886894c45f49f970265c3b36563317318d66).

Lesebasis unter `docs/fernziel/` an diesem Commit (Blob-SHAs):

- `AUFTRAG_CHATGPT_GEGENLESE_KV.md`: `226f061343732f77385e16e14e797e9b6270de03`.
- `claude/R3_TQ_KV_FABLE.md`: `52b140601faef316be08d91ddfe9497e21c710ca` (Prüfling).
- `AUFTRAG_FABLE_KV.md`: `6285ccc5a95c0cef5f65f1974de569418634f101`.
- `R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md`: `ea1e252b87195d12c4333d9a9976b7c57e34eb67`.
- `R3_TQ_KV_PILOT_CHATGPT.md`: `8efb8d45672ee1370d7fb51c8b16c192c80cae40` (inklusive exakter Eingabekodierung, Hamming-Kontrollen, Rang-4-Schranke und Rohausgabe).

Ein Durchgang in Teilfragenreihenfolge; kein Rang-5-Pilot, keine Repoänderung. Die früheren Eingaben werden aus der im Pilot enthaltenen verlustfreien Kodierung neu expandiert (q=4 Git-Blob und beide kanonischen FNV1a32-Prüfwerte identisch). Die Originaldateien werden diesmal nicht erneut aus ca-tools geladen. Die Tests zählen die Distanzen der geordneten Paare direkt, die Ballmultiplizitäten aus Geradensummen und die Flächenbelegungen aus 2D-Marginalen. Die Fourierprüfung verwendet sowohl exakte ganzzahlige Charakter-Summen über Distanzklassen als auch eine unabhängige numerische FFT auf `(Z/qZ)^n` mit absoluter Toleranz 0,01 für die aggregierten Spektralquadrate. Die mathematischen Gleichungen werden mit ganzzahligen Zählern und ohne Toleranz geprüft. Für die Konstruktion des Hammingcodes q=4 wird hingegen tatsächlich GF(4) verwendet. Die additive zyklische Gruppe für die Fourierprüfung darf unabhängig davon gewählt werden, da der Hammingabstand nur Gleichheit von Symbolen benutzt.

## 1. Lemma N, Schritte 2–4 und Scheibenkorollar

**Urteil: bestätigt (B).** Setze `n=q+1`, `b=q^(q−1)`, `J=binom(n,2)`, `t=b+s`, `N(x)=|T∩B₁(x)|`, `h=#{x:N(x)=0}`. Schreibe `p_j` für die Zahl ungeordneter Paare in T mit Abstand j. Die Bezeichnung lochfrei bezieht sich hier stets auf die 2-Flächen, nicht auf Hammingbälle.

Jeder Ball hat `1+n(q−1)=q²` Punkte. Deshalb gilt für beliebiges T exakt

`E := Σ_x (N(x)−1)_+ = h+q²s`.

Zwei verschiedene Zentren im Abstand 1 haben genau die gemeinsame Gerade (q Punkte) im Ballschnitt; im Abstand 2 sind die zwei Wörter im Schnitt, die jeweils eine der beiden abweichenden Koordinaten vom anderen Zentrum übernehmen. Bei Abstand ≥3 ist der Schnitt leer. Somit

`Σ_x binom(N(x),2) = q p₁ + 2p₂`.

Eine 2-Fläche enthält ein Paar im Abstand 1 genau dann, wenn dessen eine Differenzkoordinate zu den beiden freien Koordinaten gehört. Es gibt q solche Orientierungen. Ein Abstand-2-Paar liegt in genau einer 2-Fläche. Bei geordneten Paaren sind die Gewichte folglich 2q und 2:

`Σ_F m_F(m_F−1) = 2q p₁ + 2p₂`.

Für ein 2-flächenlochfreies T gilt je Orientierung `Σ_F(m_F−1)=s`, weil es genau b Flächen gibt. Daher global `Σ_F m_F(m_F−1)=Q+Js`. Die Kette

`h+q²s = E ≤ Σ_x binom(N(x),2) ≤ Q+Js`

liefert mit `J−q² = −q(q−1)/2` exakt die behauptete Schranke

`h ≤ Q − q(q−1)s/2`.

Gleichheit in der ersten Ungleichung gilt genau bei `N≤2` überall, in der zweiten genau bei `p₁=0`; Fables Gleichheitsbedingung ist somit ebenfalls korrekt. Es wird keinerlei Annahme `m_F≤q` benötigt.

**Scheibenkorollar: bestätigt (B).** KV1 liefert für jede Farbe und jede gestrichene Koordinate `h_a≥(q−1)b−(2q+1)d−s_a`. Einsetzen in Lemma N gibt

`Q(T_a) ≥ (q−1)b−(2q+1)d−s_a + q(q−1)s_a/2`.

Im globalen Fenster `d≤C₀b/q` ist dies mindestens `(1−O_{C₀}(1/q))qb`; die positive letzte Korrektur muss hierfür nicht einmal benutzt werden. Kein Aufrunden der Untergrenze.

**Code:** Alle drei Ballschnitt-Kontrollen q=3,4,5, drei perfekte Codes, je drei aufeinanderfolgende Zusätze von 1,2,3 Punkten und sämtliche 59 Schichten bestehen die Gleichungen und Ungleichungen, einschließlich der Gleichheitsbedingung und des Scheibenkorollars. Die Hamming-Zusätze sind erwartungsgemäß Hamming-lochfrei; die echten Schichten prüfen positive Lochzahlen. Die Schichten liegen größtenteils nicht im billigen Fenster; keine asymptotische Folgerung aus ihnen.

**Abbruchregel:** kein Fehler in Lemma N selbst; weiter zu Teilfrage 2. Die außerhalb seines Beweises verwendete Obergrenze für m_F wird unten separat korrigiert.

## 2. §2.3, Punkte 2 und 3: Lloyd/Delsarte

**Urteil: bestätigt (B).** Benutze die unnormierte Fouriertransformierte auf einer q-elementigen abelschen Symbolgruppe je Koordinate (z.B. Z/qZ). Setze `V=q^n`, `μ_w = V⁻¹ Σ_{wt χ=w}|T̂(χ)|²`. Dann `Σ μ_w=t`, `μ₀=t²/V`. Der Abstand-1-Adjazenzoperator hat auf Gewichten w den Eigenwert `K₁(w)=n(q−1)−qw=q²−1−qw`. Mit `A₁=2p₁/t` gilt aus Parseval `Σ K₁(w)μ_w=tA₁`. Also

`Σ_w (q−w)μ_w=t(1+A₁)/q`, und `q μ₀=t(1+s/b)/q`.

Ausgliedern von w=0 und w=q+1 liefert

`μ_{q+1}=Σ_{w=1}^{q−1}(q−w)μ_w+t(s/b−A₁)/q`.

Vorzeichen und Normierung stimmen. Die Variablen A₁ und p₁ dürfen nicht verwechselt werden (mittlere Zahl geordneter Nachbarn versus ungeordnete Paare).

Für eine feste Menge U aus n−2=q−1 Koordinaten definiert die Marginale `g_U(y)=#{x∈T:x_U=y}=1+e_y` mit `Σe=s`, `Q_U=Σ e²`. Die Fouriertransformierte der Marginale ist die Restriktion von T̂ auf Charaktere mit Träger in U. Parseval auf U (b Punkte) ergibt nach Abzug des trivialen Charakters

`Σ_{χ≠0,supp χ⊆U}|T̂(χ)|² = b Σ_y g_U(y)² − t² = b Q_U − s²`.

Ein fester Träger der Größe w ist in genau `binom(n−w,2)` derartigen U enthalten: man wählt die zwei ausgelassenen Koordinaten im Komplement. Deshalb

`V Σ_{w=1}^{q−1} binom(q+1−w,2) μ_w = bQ−Js²`.

Die aus Punkt 4 angegebene Obergrenze folgt, indem man `q−w≤binom(q+1−w,2)`, `A₁≥0` und `−Js²≤0` einsetzt:

`μ_{q+1} ≤ Q/q² + ts/(qb)`.

Zusatzkontrolle: Der Radius-1-Operator hat Eigenwerte `q(q−w)`. In `Σ_x (N(x)−1)²` ist der Beitrag des trivialen Charakters `q² s²/b`; für niedrige Gewichte benutzt man `(q−w)²≤2 binom(q+1−w,2)` und für das volle Gewicht obige Schranke. Das ergibt `Σ(N−1)² ≤ 3Q+qs` (die s²-Terme heben sich auf). Fables schwächere Angabe `h≤3Q+O(qs)` ist damit korrekt. Lemma N ist besser. Der perfekte Code besitzt neben der trivialen Masse μ₀ seine gesamte *nichttriviale* Masse auf Gewicht q (kleine Präzisierung der Formulierung in §2.3).

**Code:** `L_w=V μ_w` wird exakt aus den geordneten Distanzzahlen `D_d` berechnet: `L_w=Σ_d D_d K_w(d)`, wobei `K_w(d)=Σ_j (−1)^j(q−1)^(w−j) binom(d,j)binom(n−d,w−j)`. Das folgt aus den Charakter-Summen −1 je abweichender und q−1 je gleicher Koordinate. Diese Zähler werden gegen eine tatsächliche FFT geprüft; zusätzlich wird jede marginale Identität einzeln kontrolliert, nicht bloß die Summe. Alle Objekte bestanden. Die Identitäten sind Beweise; die Tests sind nur Kontrollen.

## 3. Satz Fl und Rang-4-Korollar

**Urteil: bestätigt (B) unter den ausdrücklich im Pilot vorgesehenen Modellannahmen.** Hat jede Fläche höchstens L Punkte, ist `(m_F−1)²≤(L−1)(m_F−1)`. Daher unmittelbar `Q≤(L−1)Js` und

`h ≤ (q/2)[(L−1)(q+1)−(q−1)]s`.

Für L=2 folgt h≤qs; für L=o(q) folgt M=o(q). Dies ist ein bedingter Satz, keine allgemeine Stabilität. Insbesondere wird L≤q nicht automatisch angenommen (siehe Korrektur in §6).

Rang 4: Sei Λ:F_q^(q+1)→F_q^4 surjektiv, die q+1 Spalten seien paarweise unabhängig; T=Λ⁻¹(W) sei 2-flächenlochfrei, `|W|=q²+δ`. Für jede Orientierung i,j ist das Bild der Koordinaten-2-Fläche eine Nebenklasse von `U_ij=span(λ_i,λ_j)`, und Λ ist auf dieser Fläche bijektiv auf die Nebenklasse. Die q² Nebenklassen sind sämtlich getroffen, die nichtnegativen Überschüsse summieren sich je Orientierung zu δ, also `Σ_c e_c²≤δ²`.

Jede solche Nebenklasse hat q² Punkte und ihr Urbild hat q² f Punkte, mit `f=q^(q−3)`. Dieses Urbild zerfällt in genau f Koordinaten-2-Flächen derselben Orientierung, alle mit derselben T-Belegung. Es folgt exakt

`Q(T)=f Q(W)`, `Q(W):=Σ_{i<j}Σ_c (|W∩c|−1)²≤Jδ²`.

Auch `s=δf` und `h=Hf`, denn das Bild der Radius-1-Vereinigung ist `W+∪_j F_q λ_j`, und ihr Urbild ist die gesamte Radius-1-Vereinigung von T. Lemma N dividiert durch f ergibt

`H≤Jδ²−q(q−1)δ/2 = qδ[(q+1)δ−q+1]/2`.

Ausmultipliziert ist das **genau** die Schranke aus dem Pilot: `δ[(δ−1)q²+(δ+1)q]/2`. Bei q=5: δ=1 liefert 5, δ=2 liefert 40. Für beschränktes δ folgt gleichmäßig `H=O(q²)`; somit `h/(qb)=H/q³=O(1/q)`. Für `H≥c q³` und festes c>0 braucht man `δ=Ω(√q)` (keine Aufrundung). Der Rang-4-Pilot ist deshalb unabhängig von den offenen endlichen Solvermaxima als asymptotisches Gegenmodell ausgeschlossen.

**Präzisierung des Modellumfangs:** Fables Satz „Die Schranke braucht keine Lagebedingung an die Spalten“ ist nur *innerhalb* der Klasse paarweise unabhängiger Spalten richtig; es ist keine generische Lagebedingung über diese hinaus nötig. Ohne Paarunabhängigkeit gilt die gegebene Herleitung von `Q(T)=fQ(W)` nicht: eine Fläche kann auf eine Linie abgebildet werden und die Abbildung darauf hat Fasermultiplikität q. Im billigen Rang-4-Fenster ist Paarunabhängigkeit für große q ohnehin erzwungen: ein Rang-≤1-Spaltenpaar hätte mindestens q³ Nebenklassen, die W treffen müsste, obwohl `|W|=q²+O(1)`. Dies repariert die Aussage in ihrem beabsichtigten asymptotischen Sinn. Die gesonderte Kontrolle gegen Satz K4 bleibt eine Skizze, weil hier die Rang-4-Eigenschaft der Scheiben globaler periodischer S nicht geprüft wird. Rang 5 wird nicht untersucht.

## 4. KV-2 ⇒ Z und KV-P ⇒ Z

**Urteil: beide Implikationen bestätigt (B), beide Voraussetzungen bleiben Vermutungen.** Schreibe `B=qb`, `d≤C₀ b/q`, und P für den privaten Kern aus KV1. `z∈P` hat genau eine Farbe und keinen weiteren A-Punkt im Radius-1-Ball. Folglich gilt für a≠a′ tatsächlich `T_{a′}∩P⊆H(T_a)`. Die Größe dieser Menge ist exakt `|T_{a′}|−r_{a′}`, wobei `r_a=|T_a\P|`.

Für d>0 gibt es jeweils weniger als q/3 Farben mit `s_a>3d/q` bzw. `r_a>3(2q+2)d/q`, denn `Σs_a=d` und `Σr_a≤(2q+2)d`. Mehr als q/3 Farben sind in beiden Größen gut; für q≥6 sind mindestens zwei vorhanden. Für d=0 sind alle Farben gut. Wähle zwei verschiedene gute Farben. Es gilt für beide `s≤3C₀b/q²` und `r≤6(q+1)C₀ b/q²`, also

`|T_{a′}∩H(T_a)|≥b−6(q+1)C₀ b/q²=(1−O_{C₀}(1/q))b`.

KV-2 angewandt mit Überschusskonstante 3C₀ liefert für jedes feste C₀ und hinreichend großes q den Widerspruch zu seiner festen positiven Konstante c (die für dieses C₀ gewählt werden darf). Damit Z. Der Code prüft die punktweise Inklusion für alle geordneten unterschiedlichen Farbpaare aller 13 Koordinaten der beiden Arrays und die schärfere Identität `P∩N₁(T_a)=P∩T_a`.

KV-P: Wähle eine Farbe mit `s_a≤d/q`. Die Menge `P\T_a` hat Minimaldistanz mindestens 2, liegt in H(T_a) und hat Größe mindestens

`(q−1)b−(2q+1)d−s_a ≥ [q−1−C₀(2+1/q+1/q²)]b ≥ (q−1−3C₀)b`

für q≥2 (auch bei C₀=0). Setze K=3C₀. KV-P schließt eine solche Menge aus; wieder folgt Z. KV-H impliziert KV-P trivial durch die Größe der Lochmenge.

**Zwei Präzisierungen zu §2.5:** Die Behauptung, KV-2 folge logisch nicht aus KV-H, ist nicht durch den bloßen Größenvergleich bewiesen: Aus `h=o(qb)` *allein als numerischer Schranke* folgt keine konstante Lücke zu b; eine strukturelle Implikation ist damit aber nicht widerlegt. Ebenso ist „nicht stärker“ keine nachgewiesene logische Nichtimplikation. Beide Ziele getrennt als hinreichend führen.

Der wörtliche Satz „Jeder Punkt eines perfekten Codes C′≠C liegt im Abstand genau 1 von C“ ist **falsch**. Gegenbeispiel q=3: C ist der lineare Hammingcode mit Prüfspalten `(1,0),(1,1),(1,2),(0,1)`; C′ entsteht durch Vertauschen der Symbole 1 und 2 in der ersten Koordinate (0 bleibt fest). Es ist wieder perfekt, verschieden von C, aber beide enthalten 0000. Der Code kontrolliert die Verschiedenheit, den gemeinsamen Nullpunkt und die perfekte Überdeckung. Reparatur: jeder Punkt *außerhalb C* hat Abstand genau 1 zu C, jeder Punkt in C Abstand 0. Insbesondere `H(C)=∅`, also folgt der perfekte Spezialfall von KV-2 ohne eine Disjunktheitsannahme. Die Implikation KV-2 ⇒ Z ist hiervon unabhängig.

## 5. q=6

**Urteil: bestätigt (B mit klassischem Nicht-Existenzsatz).** Ein 1-perfekter Code C in [6]^7 hätte `|C|=6^7/36=6^5` und Mindestabstand ≥3. Jede Projektion auf fünf Koordinaten ist injektiv und wegen ihrer Größe bijektiv. Es ist also ein (nicht notwendig linearer) MDS-Code der Distanz 3.

Wähle drei Koordinaten und fixiere ihre Werte. Durch die Bijektivität auf beliebige fünf Koordinaten gibt es genau 6² Wörter in dieser Schicht. Streiche die drei fixierten Koordinaten; die Distanz der verbleibenden Wörter ändert sich nicht. Es entsteht ein `(4,6²,3)`-Code, dessen Projektionen auf jedes Paar Koordinaten bijektiv sind. Verwende die ersten zwei als Zeilen- und Spaltenindizes, die letzten zwei als Einträge zweier lateinischer Quadrate; die Paarbijektionen bedeuten Latein-Eigenschaft und Orthogonalität. Das widerspricht dem Satz von Tarry über die Nicht-Existenz eines Paares orthogonaler lateinischer Quadrate der Ordnung 6. Allgemein sind es q−3 Verkürzungsschritte; für q=6 genau drei. Weder Linearität noch ein Körper der Ordnung 6 wird vorausgesetzt.

Referenzkontrolle: G. Tarry, 1900/1901, Comptes rendus de l’Association française pour l’avancement des sciences (1900, Teil 2, S. 170–203). Für die klassische Nicht-Existenz und eine neuere Beweisvariante siehe [A direct proof of the non-existence of a MOL(6), 2023](https://link.springer.com/article/10.1007/s00022-023-00669-3). Keine eigene Enumeration der lateinischen Quadrate nötig; Tarry ist der ausdrücklich verwendete externe Satz. KV-A als Vergleich gegen perfekte Codes ist bei q=6 nicht informativ; KV-H ist nicht von deren Existenz abhängig. Keine Extrapolation von q=6 auf andere zusammengesetzte Alphabetgrößen.

## 6. Wesentliche Korrektur der Forschungsdiagnose (§2.1, §2.6)

**Urteil: die universelle KV-Q-Aussage ist falsch (analytische Gegenfamilie).** Dies betrifft nicht die sieben geprüften Identitäten, sondern die aus ihnen vorgeschlagene nächste Forschungsrichtung. Die exakten Stellen sind §2.1 „Mit m_F≤q …“, §2.6 „Zwischen erstem und zweitem Moment … steht nichts außer m_F≤q“, „KV-H ist damit … gleichwertig“ und die Empfehlung am Ende „KV-H … in der Form KV-Q führen“.

Erstens ist bei einer beliebigen 2-flächenlochfreien Menge nur `m_F≤q²` garantiert. Selbst im billigen Fenster können ganze 2-Flächen enthalten sein. Der bedingte Satz Fl ist korrekt, die Anwendung ohne eine Zusatzannahme L≤q aber nicht. Die frühere Schranke `h=O(q³s)` aus der Geradenbilanz des KV-Berichts bleibt unabhängig davon korrekt.

Zweitens ist `Q=o(qb)` zwar hinreichend für `h=o(qb)`, aber nicht notwendig als Eigenschaft einer Folge von Mengen. Mehr noch: **die universelle Vermutung KV-Q ist direkt widerlegt.** Für jede Primzahlpotenz q≥5 sei C der perfekte Hammingcode der Länge n=q+1, und D der Koordinatenteilwürfel, in dem die ersten q−3 Koordinaten frei und die übrigen vier gleich 0 sind. Setze `T=C∪D`.

- T trifft alle 2-Flächen, da C sie bereits trifft. `h(T)=0`, weil C perfekt ist.
- `|D|=q^(q−3)=b/q²`; somit `0≤s=|D\C|≤b/q²`. Tatsächlich ist `|C∩D|=q^(q−5)`, weil die auf die q−3 freien Koordinaten eingeschränkte Prüfmatrix Rang 2 hat. Also `s=q^(q−3)−q^(q−5)`.
- Für jede der `binom(q−3,2)` Orientierungen innerhalb der freien Koordinaten enthält D genau `q^(q−5)` vollständige 2-Flächen. Jede trägt `(q²−1)²` zu Q(T) bei. Alle anderen Beiträge sind nichtnegativ. Somit

`Q(T) ≥ binom(q−3,2) q^(q−5) (q²−1)²`.

Division durch `qb=q^q` ergibt

`Q(T)/(qb) ≥ binom(q−3,2) (q²−1)²/q^5 = (1/2+o(1)) q`.

Insbesondere `Q(T)=Ω(q²b)`; KV-Q scheitert schon bei C₀=1 auf einer unendlichen Folge von Primzahlen bzw. Primzahlpotenzen, während KV-H auf dieser Gegenfamilie exakt erfüllt ist. Auch die stärkere vorgeschlagene Schranke `Q≤o(q)·Js` ist widerlegt. Es handelt sich nicht um ein Gegenmodell zu Z, nicht einmal zu KV-H, und nicht um eine Konstruktion eines echten langen Arrays. Der q=5-Spezialfall im unabhängigen Code liefert s=24, h=0, Q=1648, maximale Flächenbelegung 25; die analytische Untergrenze aus den vollständig belegten Flächen ist dort 576. Die asymptotische Widerlegung stammt aus der Rechnung, nicht aus diesem endlichen Beispiel.

Die Diagnose „Q und h bis auf Verunreinigung gleich“ ist daher ohne quantitative Kontrolle der Verunreinigung falsch. Explizit ist der Verlust in Lemma N

`Q−q(q−1)s/2−h = q p₁ + Σ_{x:N(x)≥1} (N(x)−1)(N(x)−2)/2`.

Beide Terme können erheblich sein. Das folgt exakt durch Subtraktion der beiden Ungleichungen aus §1. Insbesondere ist hohe Quadratmasse in einem redundanten Zusatzteil kein Nachweis vieler Hamminglöcher.

**Reparatur:** KV-H als ursprüngliches Ziel belassen, die universelle KV-Q-Vermutung streichen. Als exakt äquivalentes Ziel im Fenster bleibt `E(T)=Σ(N−1)_+=o(qb)`, da `E−h=q²s≤C₀b=o(qb)`. Soll Q weiter als Hilfsmittel dienen, braucht es eine zusätzliche, bewiesene Strukturannahme, etwa eine kontrollierte Reduktion der redundanten Punkte bei Erhaltung der 2-Flächenlochfreiheit. Das ist hier nicht bewiesen und kein neuer Auftrag. Das notwendige Profil aus §2.2 (`h≥cqb` erzwingt `Q≥cqb` und schwere Flächen) bleibt eine gültige *einseitige* Folgerung; es darf nicht umgekehrt werden. Satz Fl und der Rang-4-Ausschluss bleiben gültig. Die Abbruchregel wird eingehalten: keine neue Stabilitätsroute, keine Rang-5-Rechnung.

## 7. Abnahmetabelle

| Stelle | Urteil | Belegart-Vorschlag |
|---|---|---|
| 1. N, Schritte 2–3: Ball- und Flächengewichte | bestätigt | B, direkte Zählung + Code |
| 2. N, Schritt 4: Konstante und Gleichheitsfall | bestätigt | B, exakte Identität + Code |
| 3. §2.3 Punkt 2: Distanzverteilung und μ_{q+1} | bestätigt | B, Parseval + exakte Zähler |
| 4. §2.3 Punkt 3: Marginalen und Mehrfachzählung | bestätigt | B, Parseval + exakte Zähler |
| 5. Rang 4: Q(T)=f Q(W), δ², Schrankenabgleich | bestätigt im vorgesehenen Modell; Spaltenannahme explizit nennen | B |
| 6. KV-2 ⇒ Z, Markov-Wahl | bestätigt | B, KV1 + Code für Inklusion |
| 7. q=6, Verkürzung auf Länge 4 | bestätigt | B, mit Tarry |
| Scheibenkorollar | bestätigt | B, N + KV1 + Code |
| Satz Fl | bestätigt unter L-Annahme | B |
| KV-P ⇒ Z | bestätigt | B |
| K4-Kontrolle | nicht vollständig geprüft (Rang der Scheibe) | Skizze |
| Perfekte Codes C′≠C: Abstand jedes Punkts genau 1 | falsch; Schnitt möglich | falsch, Gegenbeispiel + Code |
| Unbedingtes m_F≤q | falsch | falsch, vollständiger Teilwürfel |
| KV-Q als universelle Form von KV-H | falsch, Q/(qb) unbeschränkt trotz h=0 | falsch, analytische Gegenfamilie + q=5-Kontrolle |
| KV-H, KV-P, KV-2 selbst | offen | Vermutung |

**Empfehlung zur Abnahme:** Lemma N, Scheibenkorollar, Spektralidentitäten, Satz Fl und Rang-4-Korollar als Beweise ablegen; die beiden Mehrfarbimplikationen ebenfalls. Die KV-Q-Forschungsrichtung in der unbedingten Fassung nicht weiterverfolgen. Die wesentliche Differenz zwischen Paar-Kollisionen und tatsächlicher Mehrfachüberdeckung muss in der Synthese explizit stehen. Kein Beweis von Z oder KV-H.

## 8. Vollständiger ausgeführter Code

Aufruf: `OPENBLAS_NUM_THREADS=1 python kv_gegenlese.py > kv_gegenlese_raw.txt 2>&1` (Python/NumPy-Versionen in der Ausgabe).

```python
import sys
from itertools import product, combinations
from math import comb
from hashlib import sha1
import numpy as np

Q4_HEX = '''
0100200000040080820040010028041000010020040080000048080010000002
0408801002014020000200400800100000800100200000041200200100404800
0020040080000001001002004000000848001008001202400004008001002010
1000000200400800020440900100204020080004008001000020040080020001
0820040080080001100000020240080000048010010060802000000400800100
0040080010000002010020000004008082004001002804100001002004008000
1000100202404810040880100001402000020040080010000080010020000004
0004008001002000002004008000000100100200400000084800100800120240
4800100800120240000400800100200000200400800000010010020040000008
2000000400800100022044018000000410080002004008000004008001022010
0001002004088000004008001000001201002000000400808200400100200400
0080010020000004100800020042080004008010020140200002004008001000
0002004008001000008001002000000412080002004208000400801002014020
0010020040000008480000080012024000041080010020000028040080000001
0804008001002000200010040280010000200400800040111000000200480800
8200400100280410000100200400800000400800100000020100200000040080
'''
K5='0144100 0123400 1111100'
R5='0000000 0000023 0000042 0111134 0222204 0333301 0444403 0444412 0132420 0132442 0243031 0304114 0410201 0021313 0214322 0214340 0320433 0431024 0042101 0103210 0103243 0341202 0341221 0341240 0402332 0013444 0124011 0230113 0423120 0423142 0034230 0140304 0201441 0312013'
def parse(s):return [tuple(map(int,x)) for x in s.split()]
def fnv(S):
    h=2166136261
    for a in ''.join(''.join(map(str,p))+'\n' for p in sorted(S)).encode():h=((h^a)*16777619)&0xffffffff
    return f'{h:08x}'
def tensor(S,q,n):
    T=np.zeros((q,)*n,dtype=np.int64); T[tuple(np.array(S).T)]=1;return T
def unpack():
    z=bytes.fromhex(Q4_HEX)
    S4=[tuple(map(int,np.base_repr(i,base=4).zfill(6))) for i in range(4096) if z[i//8]>>(i%8)&1]
    K={tuple(sum(c*b[j] for c,b in zip(cs,parse(K5)))%5 for j in range(7)) for cs in product(range(5),repeat=3)}
    S5=[tuple((x+y)%5 for x,y in zip(r,k)) for r in parse(R5) for k in K]
    raw=''.join(' '.join(map(str,p))+'\n' for p in S4).encode()
    assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='c448e1ce8a39a97db55b48f127800be76d17aec2'
    assert len(S4)==340 and len(S5)==len(set(S5))==4250
    assert fnv(S4)=='5db70234' and fnv(S5)=='c1a300af'
    return [(4,S4),(5,S5)]
def mul(q,a,b):
    if q!=4:return a*b%q
    c=0
    while b:
        if b&1:c^=a
        a<<=1
        if a&4:a^=7
        b>>=1
    return c
def hamming(q):
    C=[]
    for x in product(range(q),repeat=q+1):
        u=v=0
        for i,a in enumerate(x):
            c=a if i<q else 0; d=mul(q,a,i) if i<q else a
            if q==4:u^=c;v^=d
            else:u=(u+c)%q;v=(v+d)%q
        if u==v==0:C.append(x)
    return tensor(C,q,q+1)
def ball_mult(T):
    N=T.copy()
    for j in range(T.ndim): N+=T.sum(axis=j,keepdims=True)-T
    return N
def K(n,q,w,d):
    return sum((-1)**j*(q-1)**(w-j)*comb(d,j)*comb(n-d,w-j)
               for j in range(max(0,w-(n-d)),min(w,d)+1))
def close(a,b):
    assert abs(float(a)-int(b))<0.01,(a,b)
def check(T,name):
    q=T.shape[0]; n=T.ndim; b=q**(n-2); V=q**n; J=comb(n,2); t=int(T.sum()); s=t-b
    N=ball_mult(T); h=int((N==0).sum()); E=int(np.maximum(N-1,0).sum()); pairs=int((N*(N-1)//2).sum())
    pts=np.argwhere(T); D=[0]*(n+1)
    for x in pts:
        dd=np.count_nonzero(pts!=x,axis=1); cc=np.bincount(dd,minlength=n+1)
        D=[a+int(c) for a,c in zip(D,cc)]
    assert D[0]==t and sum(D)==t*t and D[1]%2==D[2]%2==0
    p1,p2=D[1]//2,D[2]//2
    assert pairs==q*p1+2*p2
    F=np.fft.fftn(T); F2=np.abs(F)**2
    weights=np.count_nonzero(np.indices(T.shape),axis=0)
    # exact integer spectral numerators via character sums over ordered differences
    L=[sum(D[d]*K(n,q,w,d) for d in range(n+1)) for w in range(n+1)]
    for w in range(n+1):close(F2[weights==w].sum(),L[w])
    assert sum(L)==V*t
    Q=0; facepairs=0; maxm=0; incidence=0; restricted=0
    for i,j in combinations(range(n),2):
        m=T.sum(axis=(i,j)); assert m.min()>=1
        e=m-1; QU=int((e*e).sum());Q+=QU;maxm=max(maxm,int(m.max()))
        assert int(e.sum())==s
        facepairs+=int((m*(m-1)).sum())
        # exact marginal Parseval numerator, checked against actual cyclic FFT
        z=b*int((m*m).sum())-t*t
        assert z==b*QU-s*s
        ix=[slice(None)]*n;ix[i]=ix[j]=0
        close(F2[tuple(ix)].sum()-t*t,z)
        restricted+=z
    assert facepairs==2*q*p1+2*p2==Q+J*s
    assert E<=pairs<=facepairs and h==E-q*q*s
    bound=Q-q*(q-1)*s//2
    assert h<=bound and ((h==bound)==(p1==0 and N.max()<=2))
    assert restricted==sum(comb(n-w,2)*L[w] for w in range(1,n-1))==b*Q-J*s*s
    # multiply rational identities by denominators (mu_w = L[w]/V, A1=D[1]/t)
    assert sum((q*q-1-q*w)*L[w] for w in range(n+1))==V*D[1]
    assert q*b*(L[n]-sum((q-w)*L[w] for w in range(1,q)))==V*(t*s-b*D[1])
    assert q*q*b*L[n]<=V*(b*Q+q*t*s)
    print(f'{name} t={t} s={s} h={h} E={E} p1={p1} p2={p2} Q={Q} bound={bound} maxm={maxm} Nmax={N.max()} Lfull={L[n]} PASS')
    return h,Q

def main():
    print('Python',sys.version.split()[0],'numpy',np.__version__)
    for q in (3,4,5):
        C=hamming(q); assert C.sum()==q**(q-1) and np.all(ball_mult(C)==1)
        # exhaustive centre-pair checks for each distance, using the origin and a canonical word
        V=np.array(list(product(range(q),repeat=q+1))); B0=np.count_nonzero(V,axis=1)<=1
        sizes=[]
        for d in range(1,q+2):
            v=np.zeros(q+1,dtype=int);v[:d]=1
            sizes.append(int(np.count_nonzero(B0 & (np.count_nonzero(V!=v,axis=1)<=1))))
        assert sizes==[q,2]+[0]*(q-1)
        print('BALL q=',q,'intersections=',sizes)
        check(C,f'HAM q={q}')
        T=C.copy();extra=np.argwhere(C==0)
        for z in range(3):
            T[tuple(extra[z])]=1;check(T,f'HAM+{z+1} q={q}')
        if q==5:
            T=C.copy();T[:,:,:1,:1,:1,:1]=1
            h,Q=check(T,'HAM+subcube q=5');assert h==0 and Q>=576 and int(T.sum())-625==24
        if q==3:
            Cp=C.copy();Cp[[1,2]]=Cp[[2,1]]
            assert not np.array_equal(C,Cp) and Cp[(0,)*4] and np.all(ball_mult(Cp)==1)
            print('distinct perfect codes with common zero PASS')
    count=0
    for q,S in unpack():
        print('ARRAY',q,len(S),'fnv',fnv(S)); A=tensor(S,q,q+2)
        assert all(A.sum(axis=ij).min()>=1 for ij in combinations(range(q+2),2))
        d=len(S)-q**q;b=q**(q-1)
        for i in range(q+2):
            v=np.moveaxis(A,i,0);proj=v.any(axis=0);P=v.sum(axis=0)==1
            for j in range(q+1):P &= proj.sum(axis=j,keepdims=True)==1
            for a,T in enumerate(v):
                h,Q=check(T,f'CA q={q} i={i+1} a={a}');count+=1
                s=int(T.sum())-b;N=ball_mult(T)
                assert np.array_equal(P & (N>0),P & (T>0))
                assert Q >= (q-1)*b-(2*q+1)*d-s+q*(q-1)*s//2
                for a2 in range(q):
                    if a!=a2: assert np.all(N[P & (v[a2]>0)]==0)
    print('all',count,'CA slices PASS')
if __name__=='__main__':main()

```

## 9. Unveränderte Rohausgabe (stdout + stderr)

```text
Python 3.13.5 numpy 2.3.5
BALL q= 3 intersections= [3, 2, 0, 0]
HAM q=3 t=9 s=0 h=0 E=0 p1=0 p2=0 Q=0 bound=0 maxm=1 Nmax=1 Lfull=0 PASS
HAM+1 q=3 t=10 s=1 h=0 E=9 p1=1 p2=3 Q=6 bound=3 maxm=2 Nmax=2 Lfull=16 PASS
HAM+2 q=3 t=11 s=2 h=0 E=18 p1=3 p2=6 Q=18 bound=12 maxm=3 Nmax=3 Lfull=16 PASS
HAM+3 q=3 t=12 s=3 h=0 E=27 p1=4 p2=11 Q=28 bound=19 maxm=4 Nmax=4 Lfull=48 PASS
distinct perfect codes with common zero PASS
BALL q= 4 intersections= [4, 2, 0, 0, 0]
HAM q=4 t=64 s=0 h=0 E=0 p1=0 p2=0 Q=0 bound=0 maxm=1 Nmax=1 Lfull=0 PASS
HAM+1 q=4 t=65 s=1 h=0 E=16 p1=1 p2=6 Q=10 bound=4 maxm=2 Nmax=2 Lfull=243 PASS
HAM+2 q=4 t=66 s=2 h=0 E=32 p1=3 p2=12 Q=28 bound=16 maxm=3 Nmax=3 Lfull=324 PASS
HAM+3 q=4 t=67 s=3 h=0 E=48 p1=6 p2=18 Q=54 bound=36 maxm=4 Nmax=4 Lfull=243 PASS
BALL q= 5 intersections= [5, 2, 0, 0, 0, 0]
HAM q=5 t=625 s=0 h=0 E=0 p1=0 p2=0 Q=0 bound=0 maxm=1 Nmax=1 Lfull=0 PASS
HAM+1 q=5 t=626 s=1 h=0 E=25 p1=1 p2=10 Q=15 bound=5 maxm=2 Nmax=2 Lfull=4096 PASS
HAM+2 q=5 t=627 s=2 h=0 E=50 p1=3 p2=20 Q=40 bound=20 maxm=3 Nmax=3 Lfull=6144 PASS
HAM+3 q=5 t=628 s=3 h=0 E=75 p1=6 p2=30 Q=75 bound=45 maxm=4 Nmax=4 Lfull=6144 PASS
HAM+subcube q=5 t=649 s=24 h=0 E=600 p1=116 p2=424 Q=1648 bound=1408 maxm=25 Nmax=10 Lfull=4096 PASS
ARRAY 4 340 fnv 5db70234
CA q=4 i=1 a=0 t=87 s=23 h=71 E=439 p1=4 p2=233 Q=268 bound=130 maxm=3 Nmax=5 Lfull=16427 PASS
CA q=4 i=1 a=1 t=85 s=21 h=67 E=403 p1=4 p2=211 Q=244 bound=118 maxm=3 Nmax=5 Lfull=14987 PASS
CA q=4 i=1 a=2 t=83 s=19 h=64 E=368 p1=3 p2=189 Q=212 bound=98 maxm=3 Nmax=5 Lfull=13891 PASS
CA q=4 i=1 a=3 t=85 s=21 h=68 E=404 p1=2 p2=215 Q=236 bound=110 maxm=3 Nmax=5 Lfull=15891 PASS
CA q=4 i=2 a=0 t=85 s=21 h=67 E=403 p1=4 p2=212 Q=246 bound=120 maxm=3 Nmax=5 Lfull=15307 PASS
CA q=4 i=2 a=1 t=86 s=22 h=79 E=431 p1=3 p2=230 Q=264 bound=132 maxm=3 Nmax=5 Lfull=16860 PASS
CA q=4 i=2 a=2 t=86 s=22 h=71 E=423 p1=3 p2=229 Q=262 bound=130 maxm=4 Nmax=5 Lfull=16716 PASS
CA q=4 i=2 a=3 t=83 s=19 h=68 E=372 p1=3 p2=191 Q=216 bound=102 maxm=3 Nmax=4 Lfull=14003 PASS
CA q=4 i=3 a=0 t=84 s=20 h=70 E=390 p1=3 p2=202 Q=228 bound=108 maxm=3 Nmax=4 Lfull=14592 PASS
CA q=4 i=3 a=1 t=87 s=23 h=68 E=436 p1=6 p2=229 Q=276 bound=138 maxm=3 Nmax=5 Lfull=15923 PASS
CA q=4 i=3 a=2 t=86 s=22 h=75 E=427 p1=3 p2=230 Q=264 bound=132 maxm=3 Nmax=5 Lfull=16892 PASS
CA q=4 i=3 a=3 t=83 s=19 h=66 E=370 p1=1 p2=194 Q=206 bound=92 maxm=3 Nmax=4 Lfull=14643 PASS
CA q=4 i=4 a=0 t=86 s=22 h=72 E=424 p1=3 p2=227 Q=258 bound=126 maxm=3 Nmax=5 Lfull=16244 PASS
CA q=4 i=4 a=1 t=84 s=20 h=69 E=389 p1=3 p2=203 Q=230 bound=110 maxm=3 Nmax=4 Lfull=15040 PASS
CA q=4 i=4 a=2 t=84 s=20 h=73 E=393 p1=2 p2=207 Q=230 bound=110 maxm=3 Nmax=4 Lfull=15256 PASS
CA q=4 i=4 a=3 t=86 s=22 h=67 E=419 p1=4 p2=225 Q=262 bound=130 maxm=4 Nmax=5 Lfull=15988 PASS
CA q=4 i=5 a=0 t=84 s=20 h=66 E=386 p1=2 p2=202 Q=220 bound=100 maxm=3 Nmax=4 Lfull=14592 PASS
CA q=4 i=5 a=1 t=86 s=22 h=71 E=423 p1=5 p2=220 Q=260 bound=128 maxm=3 Nmax=5 Lfull=15444 PASS
CA q=4 i=5 a=2 t=87 s=23 h=73 E=441 p1=3 p2=243 Q=280 bound=142 maxm=3 Nmax=5 Lfull=17723 PASS
CA q=4 i=5 a=3 t=83 s=19 h=67 E=371 p1=1 p2=197 Q=212 bound=98 maxm=4 Nmax=4 Lfull=14715 PASS
CA q=4 i=6 a=0 t=85 s=21 h=71 E=407 p1=2 p2=221 Q=248 bound=122 maxm=4 Nmax=4 Lfull=16259 PASS
CA q=4 i=6 a=1 t=86 s=22 h=67 E=419 p1=5 p2=221 Q=262 bound=130 maxm=3 Nmax=5 Lfull=15516 PASS
CA q=4 i=6 a=2 t=84 s=20 h=68 E=388 p1=4 p2=199 Q=230 bound=110 maxm=3 Nmax=4 Lfull=14208 PASS
CA q=4 i=6 a=3 t=85 s=21 h=72 E=408 p1=2 p2=218 Q=242 bound=116 maxm=3 Nmax=4 Lfull=15987 PASS
ARRAY 5 4250 fnv c1a300af
CA q=5 i=1 a=0 t=850 s=225 h=1275 E=6900 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=5 Lfull=2686250 PASS
CA q=5 i=1 a=1 t=850 s=225 h=1275 E=6900 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=5 Lfull=2686250 PASS
CA q=5 i=1 a=2 t=850 s=225 h=1275 E=6900 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=5 Lfull=2686250 PASS
CA q=5 i=1 a=3 t=850 s=225 h=1275 E=6900 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=5 Lfull=2686250 PASS
CA q=5 i=1 a=4 t=850 s=225 h=1275 E=6900 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=5 Lfull=2686250 PASS
CA q=5 i=2 a=0 t=850 s=225 h=1250 E=6875 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=4 Lfull=2686250 PASS
CA q=5 i=2 a=1 t=850 s=225 h=1250 E=6875 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=4 Lfull=2686250 PASS
CA q=5 i=2 a=2 t=850 s=225 h=1250 E=6875 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=4 Lfull=2686250 PASS
CA q=5 i=2 a=3 t=850 s=225 h=1250 E=6875 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=4 Lfull=2686250 PASS
CA q=5 i=2 a=4 t=850 s=225 h=1250 E=6875 p1=0 p2=4200 Q=5025 bound=2775 maxm=4 Nmax=4 Lfull=2686250 PASS
CA q=5 i=3 a=0 t=850 s=225 h=1200 E=6825 p1=0 p2=4175 Q=4975 bound=2725 maxm=4 Nmax=5 Lfull=2648750 PASS
CA q=5 i=3 a=1 t=850 s=225 h=1200 E=6825 p1=0 p2=4175 Q=4975 bound=2725 maxm=4 Nmax=5 Lfull=2648750 PASS
CA q=5 i=3 a=2 t=850 s=225 h=1200 E=6825 p1=0 p2=4175 Q=4975 bound=2725 maxm=4 Nmax=5 Lfull=2648750 PASS
CA q=5 i=3 a=3 t=850 s=225 h=1200 E=6825 p1=0 p2=4175 Q=4975 bound=2725 maxm=4 Nmax=5 Lfull=2648750 PASS
CA q=5 i=3 a=4 t=850 s=225 h=1200 E=6825 p1=0 p2=4175 Q=4975 bound=2725 maxm=4 Nmax=5 Lfull=2648750 PASS
CA q=5 i=4 a=0 t=850 s=225 h=1200 E=6825 p1=0 p2=4150 Q=4925 bound=2675 maxm=4 Nmax=4 Lfull=2630000 PASS
CA q=5 i=4 a=1 t=850 s=225 h=1200 E=6825 p1=0 p2=4150 Q=4925 bound=2675 maxm=4 Nmax=4 Lfull=2630000 PASS
CA q=5 i=4 a=2 t=850 s=225 h=1200 E=6825 p1=0 p2=4150 Q=4925 bound=2675 maxm=4 Nmax=4 Lfull=2630000 PASS
CA q=5 i=4 a=3 t=850 s=225 h=1200 E=6825 p1=0 p2=4150 Q=4925 bound=2675 maxm=4 Nmax=4 Lfull=2630000 PASS
CA q=5 i=4 a=4 t=850 s=225 h=1200 E=6825 p1=0 p2=4150 Q=4925 bound=2675 maxm=4 Nmax=4 Lfull=2630000 PASS
CA q=5 i=5 a=0 t=850 s=225 h=1325 E=6950 p1=0 p2=4250 Q=5125 bound=2875 maxm=4 Nmax=4 Lfull=2742500 PASS
CA q=5 i=5 a=1 t=850 s=225 h=1325 E=6950 p1=0 p2=4250 Q=5125 bound=2875 maxm=4 Nmax=4 Lfull=2742500 PASS
CA q=5 i=5 a=2 t=850 s=225 h=1325 E=6950 p1=0 p2=4250 Q=5125 bound=2875 maxm=4 Nmax=4 Lfull=2742500 PASS
CA q=5 i=5 a=3 t=850 s=225 h=1325 E=6950 p1=0 p2=4250 Q=5125 bound=2875 maxm=4 Nmax=4 Lfull=2742500 PASS
CA q=5 i=5 a=4 t=850 s=225 h=1325 E=6950 p1=0 p2=4250 Q=5125 bound=2875 maxm=4 Nmax=4 Lfull=2742500 PASS
CA q=5 i=6 a=0 t=1000 s=375 h=1875 E=11250 p1=0 p2=7875 Q=10125 bound=6375 maxm=4 Nmax=4 Lfull=4593750 PASS
CA q=5 i=6 a=1 t=875 s=250 h=1000 E=7250 p1=0 p2=5125 Q=6500 bound=4000 maxm=3 Nmax=4 Lfull=2718750 PASS
CA q=5 i=6 a=2 t=750 s=125 h=500 E=3625 p1=0 p2=1875 Q=1875 bound=625 maxm=2 Nmax=3 Lfull=1031250 PASS
CA q=5 i=6 a=3 t=625 s=0 h=0 E=0 p1=0 p2=0 Q=0 bound=0 maxm=1 Nmax=1 Lfull=0 PASS
CA q=5 i=6 a=4 t=1000 s=375 h=1500 E=10875 p1=0 p2=7250 Q=8875 bound=5125 maxm=3 Nmax=4 Lfull=3812500 PASS
CA q=5 i=7 a=0 t=875 s=250 h=1000 E=7250 p1=0 p2=3875 Q=4000 bound=1500 maxm=3 Nmax=3 Lfull=2093750 PASS
CA q=5 i=7 a=1 t=875 s=250 h=1000 E=7250 p1=0 p2=5125 Q=6500 bound=4000 maxm=3 Nmax=4 Lfull=2718750 PASS
CA q=5 i=7 a=2 t=875 s=250 h=1000 E=7250 p1=0 p2=5125 Q=6500 bound=4000 maxm=3 Nmax=4 Lfull=2718750 PASS
CA q=5 i=7 a=3 t=875 s=250 h=1000 E=7250 p1=0 p2=5125 Q=6500 bound=4000 maxm=3 Nmax=4 Lfull=2718750 PASS
CA q=5 i=7 a=4 t=750 s=125 h=500 E=3625 p1=0 p2=1875 Q=1875 bound=625 maxm=2 Nmax=3 Lfull=1031250 PASS
all 59 CA slices PASS
```
