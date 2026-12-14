# Gegenlese Starrheit (Fable), §§1–2 — ChatGPT

**Auftrag:** `docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_STARRHEIT.md`  
**Repo:** Justus42/covering-arrays-theory, `main`, ausschließlich lesend.  
**Fixierter Lesestand:** [`c67051e30dbb73033aec8392c609e98e9807ea70`](https://github.com/Justus42/covering-arrays-theory/commit/c67051e30dbb73033aec8392c609e98e9807ea70).  
**Gegenstand:** Nr. 120–123 aus Nachtrag 23; kein Statuswechsel durch diese Datei selbst.

## 0. Urteil

**Alle vier nummerierten Aussagen tragen. Belegart B empfohlen, für Nr. 122/123 mit den unten präzisierten Reichweiten.** Nr. 120 ist kein stärkeres Lemma als Nr. 33, sondern dessen genaue Spezialisierung mit einer elementaren Lochuntergrenze. Nr. 121 ist gegenüber dem dokumentierten Projektstand für beliebige lateinische Hüllen neu als ausdrücklich formulierte quantitative Folgerung, nicht als neues Beweisprinzip. Die Abbruchregel wird nicht ausgelöst.

| Aussage | Urteil | Vorgeschlagene Belegart |
|---|---|---|
| 120: Schubfachbilanz, untere und obere Seite, Inzidenzidentität | korrekt; unabhängig direkt bewiesen | B |
| 120: Abgleich mit Lemma N | exakt dessen Folgerung mit `h≥(q−1)b−s`; keine Verstärkung | B |
| 121: `s≥2(q−1)b/(q³−q²+2)` für jede lateinische Hülle | korrekt, auch für zusammengesetztes q und nichtlineare Hüllen | B |
| 121: Neuheit gegenüber dokumentiertem Repo-Stand | bisher für beliebige Hüllen nur `s>0` ausdrücklich registriert; keine weltweite Prioritätsbehauptung | B (repo-interner Abgleich) |
| 121: Faktor gegenüber Nr. 78 | wörtlich `1+1/q` falsch; exakt `q(q²−1)/(q³−q²+2)` | B nach Korrektur |
| 122: Multiplizitätskalkül | korrekt für `s>0`, sogar ohne Mindestabstand 2, wenn T jede 2-Fläche trifft | B |
| 122: Konsequenz bei m verborgenen Schichten | untere Schranke für budgetgewichtetes Mittel; schwere Flächen werden aus dieser Schranke bei `m=Ω(q)` erzwungen; keine Nicht-Existenz schwerer Flächen bei kleinem m | B mit Präzisierung |
| 123: Unmöglichkeit von K2 für jedes feste C′ und hinreichend große q ⇒ Lemma Z | korrekt, `C′=24C` genügt | B (Implikation) |
| §2: Lochgeraden-Lemma, beide t-Schranken | korrekt; vollständige Beweise unten | B |
| K2 selbst, Z-T im vollen Rang, Lemma Z, Kriterium B | nicht entschieden | offen |
| „Die Unmöglichkeit steckt erst in Θ(q) Schichten gemeinsam“ | aus den Ergebnissen nicht ableitbar; Forschungsdiagnose, keine bewiesene Notwendigkeit | Einschätzung |

**Lesebasis** (alle eigentlichen Beweisquellen am fixierten Commit):

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/c67051e30dbb73033aec8392c609e98e9807ea70/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_STARRHEIT.md).
- [Starrheit, Fable](https://github.com/Justus42/covering-arrays-theory/blob/c67051e30dbb73033aec8392c609e98e9807ea70/docs/fernziel/claude/R3_TQ_STARRHEIT_FABLE.md), §§1–2.
- [KV, Fable](https://github.com/Justus42/covering-arrays-theory/blob/c67051e30dbb73033aec8392c609e98e9807ea70/docs/fernziel/claude/R3_TQ_KV_FABLE.md), §2.1, Lemma N.
- [Gegenlese KV](https://github.com/Justus42/covering-arrays-theory/blob/c67051e30dbb73033aec8392c609e98e9807ea70/docs/fernziel/R3_TQ_GEGENLESE_KV_CHATGPT.md), §§1, 4, 6.
- [Abnahme Z-T](https://github.com/Justus42/covering-arrays-theory/blob/c67051e30dbb73033aec8392c609e98e9807ea70/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachträge 6, 14, 18, 20, 23 und Nr. 78.
- [Lochschnitt-Kreise, #383](https://github.com/Justus42/covering-arrays-theory/blob/c67051e30dbb73033aec8392c609e98e9807ea70/docs/fernziel/R3_TQ_LOCHSCHNITT_KREISE_CODEX.md), §§1, 3 (Satz 2), 4.

## 1. Direkte Gegenlese der Schubfachbilanz (Nr. 120)

Seien `q≥2` ganz, `n=q+1`, `b=q^(q−1)`, `k=binom(n,2)`. Der Raum sei `[q]^n`, `L` treffe jede Achsengerade genau einmal, `T⊆L` jede Koordinaten-2-Fläche mindestens einmal. Dann `|L|=qb`, L hat Mindestabstand ≥2 und jede 2-Fläche F enthält genau q Punkte aus L: zerlege sie in q parallele Achsengeraden. Für `u_F=|T∩F|`, `E_F=u_F−1`, `s=|T|−b` gelten `0≤E_F≤q−1` und je Orientierung `Σ_F E_F=s`. Schreibe `M₂=Σ_F E_F²` über alle Orientierungen, `h_L=|L\T|=(q−1)b−s`.

### 1.1 Untere Seite (vollständige Kollisionszählung)

Fixiere `p∈L\T` und Koordinate m. Für jedes `j≠m` sind die `u_{F_mj(p)}` T-Punkte der entsprechenden Fläche von p verschieden und unterscheiden sich von p in **beiden** freien Koordinaten, da L keine Abstand-1-Paare enthält. Die q Flächen liefern disjunkte Punktmengen (ihre paarweisen Schnitte sind die m-Gerade durch p, deren einziger L-Punkt p ist). Ihre Gesamtzahl ist

`a(p,m)=q+Σ_{j≠m} E_{F_mj(p)}`.

Gruppiere alle diese Punkte nach ihrem m-Wert. Es gibt höchstens q−1 mögliche Werte, nämlich alle außer p_m. Schreibe die Gruppengrößen `a_v`, einschließlich leerer Gruppen. Jede Gruppe enthält pro j höchstens einen Punkt: zwei mit gleichem m-Wert im selben j-Flach würden sich nur in j unterscheiden. Jedes ungeordnete Paar einer Gruppe ist daher eine echte Kollision zwischen unterschiedlichen j,j′ und hat Abstand genau 2 (Differenzkoordinaten j,j′).

Mit `binom(a_v,2)≥a_v−1` auch für `a_v=0` erhält man mindestens

`Σ_v binom(a_v,2) ≥ a(p,m)−(q−1) = 1+Σ_{j≠m} E_{F_mj(p)}`

Kollisionen. Summiert über m, erscheint jede Orientierung zweimal. Für `n(p)=Σ_o E_{F_o(p)}` sind es mindestens `q+1+2n(p)` pro p. **Kein Mehrfachzählungsfehler**: gezählt werden Tupel aus Loch p, Koordinate m und ungeordnetem T-Paar.

### 1.2 Obere Seite

Fixiere ein ungeordnetes Paar x,y aus T in einer gemeinsamen 2-Fläche. Es hat Abstand 2 und seine Differenzkoordinaten j,j′ bestimmen genau eine solche Fläche. Eine Kollisionskoordinate m muss außerhalb `{j,j′}` liegen, also gibt es q−1 Möglichkeiten.

Für festes m müssen alle Koordinaten des Lochs außerhalb `{m,j,j′}` mit x,y übereinstimmen. Auf j,j′ muss das Loch die zwei gekreuzten Kombinationen der x- und y-Werte haben, denn es soll mit x bzw. y je eine der Flächen F_mj bzw. F_mj′ teilen. Nach Wahl dieser Kombination ist der m-Wert durch die eindeutige L-Ergänzung bestimmt. Von diesen höchstens zwei Kandidaten können manche nicht in `L\T` liegen oder den m-Wert nicht ändern; die Zahl zwei ist jedenfalls eine obere Schranke.

Die Gesamtzahl ungeordneter Paare ist `Σ_F binom(u_F,2)`; Abstand-2-Paare werden dort genau einmal gezählt. Folglich ist die Kollisionszahl höchstens

`2(q−1)Σ_F binom(u_F,2) = (q−1)Σ_F u_F(u_F−1) = (q−1)(M₂+ks)`.

### 1.3 Lochinzidenz und Auflösen

In jeder Fläche F sind `q−u_F=q−1−E_F` Löcher von L. Also

`Σ_{p∈L\T} n(p)=Σ_F E_F(q−1−E_F)=(q−1)ks−M₂`.

Einsetzen beider Seiten in die Kollisionsbilanz ergibt

```
(q+1)((q−1)b−s) + 2((q−1)ks−M₂) ≤ (q−1)(M₂+ks)
(q+1)M₂ ≥ (q²−1)b + ((q−1)k−(q+1))s
M₂ ≥ (q−1)b + ((q+1)(q−2)/2)s.
```

Alle Koeffizienten stimmen (insbesondere ist der Nenner im letzten Schritt q+1, nicht q). Damit besteht Teilfrage 1.

### 1.4 Abgleich mit Nr. 33 (Lemma N)

Sei jetzt `N(x)=|B₁(x)∩T|`, `h=|{x:N(x)=0}|` die Hamminglochzahl im ganzen Raum; dies ist nicht notwendig gleich h_L. Ein Ball hat q² Punkte. Bezeichne p_d die Zahl ungeordneter T-Paare in Abstand d. Exakt gilt

```
Σ_x (N(x)−1)_+ = h+q²s,
Σ_x binom(N(x),2) = q p₁+2p₂,
M₂+ks = Σ_F u_F(u_F−1) = 2q p₁+2p₂.
```

Daraus Lemma N: `h≤M₂−q(q−1)s/2`. Für T⊆L sind p₁=0 und alle Punkte von L\T Hamminglöcher; daher `h≥h_L`. Einsetzen gibt

`M₂ ≥ h+q(q−1)s/2 ≥ (q−1)b + (q(q−1)/2−1)s`,

mit `q(q−1)/2−1=(q+1)(q−2)/2` exakt Nr. 120. **Identisch als spezialisierte numerische Folgerung, nicht identisch im Geltungsbereich:** Lemma N ist allgemein für 2-flächenlochfreies T, kennt die tatsächliche Hamminglochzahl und kann daher strenger sein. Die Schubfachrechnung ist ein direkter, unabhängiger kombinatorischer Beweis dieser Folgerung; sie macht Nr. 33 nicht stärker. Die Kontrollbeispiele in Anhang B haben zum Teil `h>h_L`.

## 2. Untergrenze für beliebige lateinische Hüllen (Nr. 121)

Da `E_F≤q−1` hier tatsächlich gilt (anders als für beliebiges T ohne L), ist `M₂≤(q−1)ks`. Zusammen mit Nr. 120 folgt

```
(q−1)b ≤ [(q−1)k − (q+1)(q−2)/2]s
        = ((q³−q²+2)/2)s.
```

Der Faktor ist für jedes q≥2 positiv. Somit

**`s≥2(q−1)b/(q³−q²+2)`**.

Die Aufrundung ist bei ganzzahligem s zulässig. Keine Körper- oder Gruppenstruktur kommt im Beweis vor. Die Schranke gilt auch für nichtlineare lateinische Hyperwürfel, insbesondere für q ohne endlichen Körper. Sie bedeutet asymptotisch nur `s≥(2−o(1))b/q²` (sogar `s≥2b/q²·[1+2/(q²(q−1))]⁻¹`), nicht `ω(b/q²)`.

### 2.1 Zahlen und Vergleich mit Nr. 78

Anhang A prüft die exakten Brüche und Aufrundungen. q=4 ergibt 192/25=7,68, also s≥8; q=6 ergibt 38880/91, also s≥428. Beide Angaben Fables sind richtig. Für q=5 folgt s≥50 aus dieser allgemeinen Formel. Die spezielleren linearen Schranken (z.B. Nr. 114 für F₄/F₅) werden damit nicht übertroffen.

Der exakte Quotient der neuen reellen Schranke durch die reelle Schranke `2b/(q²+q)` in Nr. 78 ist jedoch

`R(q)=q(q²−1)/(q³−q²+2)=(1+1/q)/(1+2/(q²(q−1)))`.

Er ist für q>2 strikt größer als eins, bei q=2 genau eins, aber stets kleiner als `1+1/q`. Fables wörtlicher Faktor `1+1/q` ist daher zu ersetzen durch die obige Formel oder `1+1/q+O(q^−3)`. Insbesondere q=4: Faktor 6/5 und nicht 5/4. Vergleich der reellen Untergrenzen, nicht der ganzzahligen Rundungen. Der Beweis von Nr. 121 bleibt vollständig unverändert.

### 2.2 Repo-interner Neuheitsabgleich

Nachtrag 6 registriert ausdrücklich `s>0` für jede lateinische Hülle. Die Übergabe `docs/UEBERGABE_R3R4_2026-12-13.md` unterscheidet ebenfalls genau die beiden Stände „jede F_q-lineare Hülle: s≥2b/(q²+q)“ und „jede lateinische Hülle: s>0“. Nr. 78 ist auf F_q-lineare Hüllen beschränkt, die Rangresultate auf weitere Voraussetzungen. Damit ist Nr. 121 gegenüber diesen dokumentierten Ständen eine neue explizite quantitative Folgerung, nicht ein bloßes Wiederholen von Nr. 78. Sie war allerdings schon aus dem vorher abgenommenen Lemma N unmittelbar ableitbar; als solche kennzeichnen.

Ergänzend GitHub-Suche nach `"nichtlineare Hüllen"`, `"lateinische Hülle"` und `"q³−q²+2"` im Repo. Der Suchindex lieferte Treffer am früheren Stand `ded299e` (insbesondere Übergabe, THEOREMS, ANSAETZE, FERNZIEL und Nachtrag 6). Keine frühere ausdrücklich formulierte identische allgemeine Schranke in diesen Treffern. Der Suchindex ist nicht vollständig und nicht auf den neuen Commit fixierbar; die Neuheitsaussage ist daher auf den belegten Projektregisterstand begrenzt. Keine externe Literatur-/Weltprioritätsprüfung beauftragt oder vorgenommen.

### 2.3 Gleichheits- und Schlupfaussage

Gleichheit in der abschließenden Abschätzung verlangt, dass für jede Fläche `u_F∈{1,q}` gilt, nicht dass T buchstäblich in disjunkte volle Flächen zerfällt. Verschiedene volle Flächen können sich überschneiden, und Singleton-Flächen kommen vor. Ferner muss Gleichheit in der Kollisionszählung gelten. Wenn eine Fläche voll ist, kann kein Loch von L auf ihr liegen; dann ist n(p)=0 für alle Löcher. Die untere Kollisionszahl ist dann genau eine je (p,m), wenn alle verwendeten Binomialungleichungen scharf sind. Der behauptete Schlupf C/2 ist als führender asymptotischer Quotient der maximal möglichen oberen und minimalen unteren Kollisionsseite im Fenster `s=Cb/q²` nachvollziehbar: obere Seite `(q−1)qks∼(C/2)q²b`, minimale untere Seite `(q+1)h_L∼q²b`. Für C<2 tritt für große q bereits Widerspruch ein. Die Aussage „nur wenn“ die mittlere Vielfachheit o(q) ist, ist als Exklusivität des Beweiswegs nicht bewiesen. Insbesondere können zusätzliche Kopplungen den Schlupf auch ohne diese Mittelwertschranke schließen. Der Kreuzargument-Verweis auf §4 ist außerhalb des Auftrags; keine Abnahme seiner Skizze.

## 3. Multiplizitätskalkül (Nr. 122)

Sei T nun allgemein 2-flächenlochfrei, `|T|=b+s`, und h die tatsächliche Hamminglochzahl oder eine nachgewiesene Untergrenze dafür. Für `s>0` ist das budgetgewichtete Mittel

`ū=Σ_F u_F(u_F−1)/Σ_F(u_F−1)=(M₂+ks)/(ks)`.

Lemma N liefert `M₂≥h+q(q−1)s/2`, also

`ū≥(h+q²s)/(ks)=2q/(q+1)+2h/[q(q+1)s]`.

Richtig. Mindestabstand 2 ist nicht erforderlich; für die obere Schranke `u_F≤q` dagegen ist er ausreichend. Der Fall s=0 darf nicht dividiert werden: alle u_F=1, M₂=0, Lemma N erzwingt h=0.

Setze `h≥mb`, `0<s≤Cb/q²`, C>0 fest. Exakt folgt

`ū≥(2q/(q+1))(1+m/C)`.

Dies rechtfertigt `≈2+2m/C` als asymptotischen unteren Vergleichswert, nicht als Gleichheit oder obere Schranke. Wenn `m=Θ(q)`, erzwingt dies mindestens eine Fläche mit Ω_C(q) Punkten, da ū ein gewichtetes Mittel der u_F mit Gewichten E_F ist. Unter der zusätzlichen Schranke `u_F≤q` folgt für `ū≥αq`, 0<α≤1, sogar ein positiver Gewichtsanteil auf schweren Flächen: Setze `τ=αq/2`; der Anteil f des Überschussbudgets auf `u_F≥τ` erfüllt `αq≤τ(1−f)+qf`, also `f≥α/(2−α)`. Diese Folgerung benutzt das Maximum q; ohne Mindestabstand 2 kann eine Fläche q² Punkte enthalten.

Bei m=1 ist lediglich eine konstante untere Schranke gegeben. Fables „reichen Flächen mit drei oder vier Punkten“ ist **keine Konstruktion**, und als für jedes C gültiger numerischer Satz falsch: beispielsweise C=1/2 liefert im Grenzwert 6, nicht 3 oder 4. Für C≈1–2 liegt der untere Vergleichswert bei 3–4. Die Zählung erzwingt bei m=o(q) keine Ω(q)-Vielfachheit *durch diese untere Schranke allein*, schließt aber solche schweren Flächen (oder einen Widerspruch durch andere Nebenbedingungen) nicht aus. In echten Arrays ist `h≥mb` ggf. durch `h≥(m−o(m))b` zu ersetzen, wenn m fremde private Schichten je b−o(b) liefern; der exakte Kalkül nimmt die wirkliche Lochuntergrenze entgegen.

Für Z-T ist h≥(q−1)b−s, also m≈q−1 in diesem Sinn. Die Aussage zeigt, warum diese spezielle Bilanz bei vielen fremden Schichten stärker ist. Sie beweist nicht, dass eine Unmöglichkeit mathematisch erst bei Θ(q) Schichten entstehen kann. Die entsprechende strategische Lesart in Nachtrag 23 bitte ausdrücklich als Einschätzung belassen.

## 4. K2 und Lemma Z (Nr. 123)

### 4.1 Herleitung aus #383, Satz 2

Wir zeigen die präzise Implikation, nicht die Existenz oder Unmöglichkeit von K2 selbst. Angenommen, Lemma Z (`d=ω(q^(q−2))`) sei falsch. Dann gibt es ein festes C>0 und unbeschränkt große q mit einem vollständigen Array der Stärke q auf q+2 Spalten, `d≤CB/q²=Cb/q`, B=qb. Doppelte vollständige Zeilen können entfernt werden; dabei sinkt d und die Deckung bleibt erhalten. Die kurzen Schichten T_a treffen alle 2-Flächen, `|T_a|=b+s_a`, `Σ_a s_a=d`. Die Vereinigung A trifft jede Achsengerade, der private Kern P hat einfache Farbfaser und keine weitere A-Projektion auf einer Achsengeraden. Für fremde Farben a≠c gilt daher `P∩T_c⊆[q]^(q+1)\N₁(T_a)`.

Die in #383 §3, Beweis von Satz 2, ausdrücklich gebildeten mindestens q/4 guten Farben unter den verborgenen Farben erfüllen

`s_c≤8Cb/q²`, `r_c=|T_c\P|≤24Cb/q`.

Zur Kontrolle der Markov-Schritte: es gibt mindestens q/2 verborgene Farben, `Σ s_c≤Cb/q`, `Σ r_c≤3Cb`; folglich verletzen höchstens q/8 Farben die erste bzw. die zweite Schranke. Mindestens q/4 bleiben. Für hinreichend große q existieren zwei verschiedene gute Farben a,c. Setze `T=T_a`, `X=P∩T_c`.

- T trifft alle 2-Flächen und `|T|≤b+8Cb/q²`.
- `|X|=b+s_c−r_c≥b−24Cb/q`.
- Für jede Orientierung ist `Σ_F(|X∩F|−1)_+≤Σ_F(|T_c∩F|−1)=s_c≤8Cb/q²`: die Funktion `(u−1)_+` ist monoton, X⊆T_c und T_c trifft jede Fläche.
- Jedes x∈X hat Abstand ≥2 von T, weil x im privaten Kern liegt und seine einzige Farbe c ist. Distanz 0 und 1 sind ausgeschlossen.

Dies ist genau K2 mit `C′=24C` (alle drei Budgets sind schwächer als oder gleich diesem gemeinsamen Budget). Wäre K2(C′) für jedes feste C′>0 ab einem davon abhängigen q₀ unmöglich, entstünde der Widerspruch entlang der unbeschränkten q-Folge. Also Lemma Z. Weder lineare Struktur noch Mindestabstand 3 von X noch die Kreispackung Λ(R) werden für diese Implikation verwendet. Die im Bericht mit „K2 ⇒ Z“ beschriftete Zeile sollte präzise „universeller Ausschluss von K2 ⇒ Z“ heißen. K2 **als existierende Konfiguration** impliziert Z gerade nicht.

### 4.2 Verhältnis zu Kriterium B und KV-2

K2 übernimmt mehr Information über die zweite Schicht als eine bloße große Lochmenge: das Flächenüberschussbudget. Gegenüber dem älteren KV-2 ist der Ausschluss einer solchen stärker eingeschränkten Konfiguration ein hinreichendes, potentiell leichteres Ziel. Gegenüber Kriterium B ist es eine andere Lockerung; #383 behält die Kopplung an die beobachtete Familie und gemeinsame Bedingungen an viele Zweifarbkerne. Die obige Implikation ist bedingungslos korrekt; eine logische Trennung der Erfolgsaussichten der Beweiswege oder ein Gegenmodell wird daraus nicht gewonnen.

## 5. Weitere notwendige Bedingungen aus §2 (Lochgeraden-Lemma)

Hier ausdrücklich Zusatzannahme `d_min(X)≥3`, nicht Bestandteil von K2. Dann jede 2-Fläche enthält höchstens einen X-Punkt und `|X|≤b`. Setze `t=b−|X|≥0`. Je Orientierung gibt es exakt t X-leere Flächen. Sei H(X) die Menge der Punkte im Abstand ≥2 von X. Wegen K2 gilt `T⊆H(X)`.

### 5.1 Lochgeraden-Identität

Sei ℓ eine X-leere Achsengerade mit freier Koordinate m. Die q 2-Flächen durch ℓ entsprechen j≠m. Jede enthält höchstens einen X-Punkt, der, wenn vorhanden, nicht auf ℓ liegt. Er hat genau einen Nachbarn auf ℓ: den Punkt mit demselben m-Wert, dessen übrige Koordinaten mit ℓ übereinstimmen. Umgekehrt ist jeder durch X überdeckte Punkt auf ℓ Nachbar eines X-Punkts in genau einer solchen Fläche. Zwei verschiedene X-Punkte können nicht denselben Nachbarn auf ℓ haben (sonst Abstand ≤2); sie können auch nicht in zwei verschiedenen Flächen denselben X-Punkt darstellen, da deren Schnitt ℓ ist. Also entspricht jede nichtleere 2-Fläche genau einem überdeckten Punkt auf ℓ und umgekehrt. Bei q Punkten und q Flächen ist die Zahl der Löcher auf ℓ exakt die Zahl der leeren Flächen durch ℓ.

### 5.2 Erste Defektschranke

Für p∈H(X) ist jede Achsengerade ℓ_m durch p X-leer. Sie enthält ein Loch (p), folglich mindestens eine X-leere 2-Fläche durch ℓ_m. Jede 2-Flächenorientierung zählt für höchstens zwei Koordinaten m. Also liegt p in mindestens ceil((q+1)/2) X-leeren Flächen. Zähle die Inzidenzen zwischen T und X-leeren Flächen. Die untere Schranke ist `(q+1)|T|/2`. Für jede Orientierung gilt auf den t leeren Flächen

`Σ_{F X-leer}|T∩F|=t+Σ_{F X-leer}E_F(T)≤t+s`.

Summieren über k Orientierungen gibt

`(q+1)(b+s)/2≤k(t+s)` ⇒ **`t≥(b+s)/q−s`**.

Die Aussage bleibt bei T ohne Mindestabstand korrekt, da nur der Flächenüberschuss von T gebraucht wird. Man kann ohne Zusatzkosten die ganzzahlige Inzidenzschranke verwenden und erhält `t≥ceil((q+1)/2)(b+s)/k−s` (für gerades q geringfügig stärker); diese Zusatzbeobachtung ist nicht Voraussetzung der Abnahme.

### 5.3 Perfekter Obercode

Sei X⊆C* für einen perfekten Radius-1-Code C* der Länge q+1, also Mindestabstand ≥3. Für p∈H(X) existiert genau ein C*-Zentrum c in B₁(p), und c∉X. Wenn c=p, sind alle k Flächen durch p X-leer (jede enthält c und keinen zweiten C*-Punkt). Wenn c und p sich in m unterscheiden, sind alle q Flächen durch p, die m als freie Koordinate enthalten, X-leer, weil sie c enthalten. Damit hat jedes p∈T mindestens q leere Flächen. Wie oben

`q(b+s)≤k(t+s)` ⇒ **`t≥2(b+s)/(q+1)−s`**.

Fables Korrektur an sich selbst stimmt: es ist nicht zulässig anzunehmen, dass eine leere Fläche durch einen entfernten C*-Punkt nur von diesem Punkt getroffen werden könnte. T kann sie an anderen Punkten treffen. Beide t-Schranken sind notwendige, keine hinreichenden Bedingungen und beweisen keine allgemeine K2-Unmöglichkeit. Das Zahlenfenster t=O(b/q) ist mit ihnen für hinreichend große C vereinbar; für kleine C können sie selbstverständlich schon Widersprüche liefern. Bei X mit Abstand ≥3 gilt `t≤Cb/q` aus K2; z.B. die erste notwendige Bedingung allein verbietet für festes C<1 und große q den Spezialfall, die zweite für festes C<2. Kein Ausschluss von K2 für jedes C oder von X mit bloß kleinem Flächenüberschuss.

## 6. Reproduktion und Grenzen

Die Beweise oben sind vollständig von Hand geführt. Der beigefügte unabhängige Python-3-Code (nur Standardbibliothek, keine Zufallsstarts) kontrolliert die Zahlen, die einzelnen Kollisionsabschätzungen, die Lochinzidenz, Lemma N, die Folgerungen und das Lochgeraden-Lemma an kleinen Modellen. Die Hüllen bei q=2,3,4 werden zyklisch konstruiert; eine weitere q=4-Hülle entsteht durch eine Symbolpermutation (Isotop, kein Nachweis einer intrinsisch nichtadditiven Familie). Die greedy-Teilmengen dienen nur als Test, nicht als Optimalkonstruktionen. Die X-Tests benutzen Teilmengen eines ternären perfekten Codes; sie prüfen die Lochgeraden-Identität und die stärkere Inzidenzuntergrenze, nicht die Existenz von K2. q=6 wird nur arithmetisch geprüft. Alle Rechnungen sind ganzzahlig oder exakt rational. Kein Solver, kein Repo-Eingriff, keine Untersuchung der §§3–5 des Fable-Berichts. Die Kontrollen ersetzen nicht die allgemeinen Handbeweise. Code und unveränderte Standardausgabe folgen vollständig.


## Anhang A: unabhängiger Prüfcode (`starrheit_pruefcode.py`)

```python
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product


def face(x, o):
    return tuple(a for i, a in enumerate(x) if i not in o)


def ball(x, q):
    yield x
    for i, a in enumerate(x):
        for c in range(q):
            if c != a:
                yield x[:i] + (c,) + x[i+1:]


def check(q, L, T, label):
    n, b = q+1, q**(q-1)
    O = list(combinations(range(n), 2))
    k = len(O)
    s = len(T)-b
    E = {o: Counter(face(x,o) for x in T) for o in O}
    assert len(L) == q*b and T <= L
    for i in range(n):
        assert len({face(x,(i,)) for x in L}) == len(L)
    assert all(len(v)==b and max(v.values())<=q for v in E.values())
    M = sum((u-1)**2 for v in E.values() for u in v.values())
    hL = len(L-T)
    N = Counter(y for x in T for y in ball(x,q))
    h = q**n-len(N)
    nsum = sum(sum(E[o][face(p,o)]-1 for o in O) for p in L-T)
    assert nsum == (q-1)*k*s-M
    C = 0
    for p in L-T:
        np = sum(E[o][face(p,o)]-1 for o in O)
        cp = 0
        for m in range(n):
            a = Counter(x[m] for x in T if sum(xi!=pi for xi,pi in zip(x,p))==2 and x[m]!=p[m])
            cp += sum(u*(u-1)//2 for u in a.values())
        assert cp >= n+2*np
        C += cp
    lo = n*hL+2*nsum
    hi = (q-1)*(M+k*s)
    assert lo <= C <= hi
    assert 2*M >= 2*(q-1)*b+(q+1)*(q-2)*s
    assert 2*h <= 2*M-q*(q-1)*s
    assert h>=hL and M<=(q-1)*k*s
    assert s*(q**3-q**2+2)>=2*(q-1)*b
    assert s>0
    assert Fraction(M+k*s,k*s)>=Fraction(2*q,q+1)+Fraction(2*h,q*(q+1)*s)
    print(f'{label}: q={q} |T|={len(T)} s={s} hL={hL} h={h} M2={M} collisions={C} interval=[{lo},{hi}]')


def cyclic_latin(q, perm=None):
    L = set()
    for x in product(range(q),repeat=q):
        y = (-sum(x))%q
        L.add(x+((perm[y] if perm else y),))
    return L


def greedy(q,L,order):
    O = list(combinations(range(q+1),2))
    T = set(L)
    C = {o:Counter(face(x,o) for x in L) for o in O}
    for x in order:
        if all(C[o][face(x,o)]>1 for o in O):
            T.remove(x)
            for o in O:
                C[o][face(x,o)]-=1
    return T


print('Exact constants (rational lower bound and ceiling):')
for q in range(2,8):
    b=q**(q-1)
    r=Fraction(2*(q-1)*b,q**3-q**2+2)
    r78=Fraction(2*b,q*(q+1))
    ratio=r/r78
    assert ratio==Fraction(q*(q*q-1),q**3-q**2+2)
    assert ratio>=1 and (ratio==1)==(q==2)
    print(f'q={q}: b={b} bound={r} ceil={-(-r.numerator//r.denominator)} ratio_to_78={ratio}')

print('Collision and Lemma N checks:')
for q in (2,3,4):
    L=cyclic_latin(q)
    check(q,L,L,'full cyclic hull')
    T=greedy(q,L,sorted(L))
    check(q,L,T,'greedy cyclic hull')
L=cyclic_latin(4,(1,0,2,3))
check(4,L,greedy(4,L,sorted(L)),'symbol-permuted Z4 hull (isotope)')

print('Hole-plane check on subsets of a ternary perfect code:')
q=3; n=4; b=q**(q-1); O=list(combinations(range(n),2))
V=list(product(range(q),repeat=n))
C={x for x in V if (x[0]+x[1]+x[2])%q==0 and (x[1]+2*x[2]+x[3])%q==0}
assert len(C)==b
assert len({y for x in C for y in ball(x,q)})==q**n
for t in (0,1,2,4):
    X=C-set(sorted(C)[:t])
    H=set(V)-{y for x in X for y in ball(x,q)}
    empty={o:{face(x,o) for x in V}-{face(x,o) for x in X} for o in O}
    assert all(len(e)==t for e in empty.values())
    lines=0
    for m in range(n):
        for key in product(range(q),repeat=n-1):
            line={key[:m]+(c,)+key[m:] for c in range(q)}
            if line & X: continue
            lines+=1
            p=min(line)
            assert len(line&H)==sum(face(p,o) in empty[o] for o in O if m in o)
    assert all(sum(face(p,o) in empty[o] for o in O)>=q for p in H)
    print(f't={t} holes={len(H)} empty_lines={lines} empty_planes_per_orientation={t}')
print('ALL ASSERTIONS PASSED')
```

## Anhang B: unveränderte Rohausgabe (`python starrheit_pruefcode.py`)

```text
Exact constants (rational lower bound and ceiling):
q=2: b=2 bound=2/3 ceil=1 ratio_to_78=1
q=3: b=9 bound=9/5 ceil=2 ratio_to_78=6/5
q=4: b=64 bound=192/25 ceil=8 ratio_to_78=6/5
q=5: b=625 bound=2500/51 ceil=50 ratio_to_78=20/17
q=6: b=7776 bound=38880/91 ceil=428 ratio_to_78=15/13
q=7: b=117649 bound=352947/74 ceil=4770 ratio_to_78=42/37
Collision and Lemma N checks:
full cyclic hull: q=2 |T|=4 s=2 hL=0 h=0 M2=6 collisions=0 interval=[0,12]
greedy cyclic hull: q=2 |T|=3 s=1 hL=1 h=1 M2=3 collisions=3 interval=[3,6]
full cyclic hull: q=3 |T|=27 s=18 hL=0 h=0 M2=216 collisions=0 interval=[0,648]
greedy cyclic hull: q=3 |T|=18 s=9 hL=9 h=11 M2=90 collisions=114 interval=[72,288]
full cyclic hull: q=4 |T|=256 s=192 hL=0 h=0 M2=5760 collisions=0 interval=[0,23040]
greedy cyclic hull: q=4 |T|=163 s=99 hL=93 h=141 M2=2466 collisions=3078 interval=[1473,10368]
symbol-permuted Z4 hull (isotope): q=4 |T|=163 s=99 hL=93 h=141 M2=2466 collisions=3078 interval=[1473,10368]
Hole-plane check on subsets of a ternary perfect code:
t=0 holes=0 empty_lines=72 empty_planes_per_orientation=0
t=1 holes=9 empty_lines=76 empty_planes_per_orientation=1
t=2 holes=18 empty_lines=80 empty_planes_per_orientation=2
t=4 holes=36 empty_lines=88 empty_planes_per_orientation=4
ALL ASSERTIONS PASSED
```
