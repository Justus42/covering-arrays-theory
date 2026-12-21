Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: vom Streifenkern zum Fensterausschluss – Urteil und eine doppelte Kernschranke

21. Dezember 2026. Claude Code (Fable), offener Auftrag. Lesestand `main @ 2e85e56`. Keine Gegenlese, kein Lean. Gegenstand: [`LEMMA_Z_STREIFEN_REPARATUR_DOT.md`](LEMMA_Z_STREIFEN_REPARATUR_DOT.md) (Nachtrag 159). Prüfer: [`scripts/fernziel/lemma_z_streifen_fable/`](../../scripts/fernziel/lemma_z_streifen_fable/).

## Teil 1. Ergebnis und Urteil

**Lemma Z ist nicht bewiesen, und es gibt kein Gegenmodell.** Der Streifenhebel schließt das Fenster nicht. Er lässt sich aber verschärfen, und die Verschärfung zeigt, woran er hängt.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| Dots Schritt (1) trägt, ebenso (2) und (3). Der Streifen wird dabei nicht benutzt: (1)–(3) gelten für jeden Code mit Mindestabstand 3 in der Projektion auf `q+1` Spalten. | hergeleitet (eigene Herleitung), nachgerechnet | volles `CA(q^q+d; q, q+2, q)`, auch Multimengen |
| **Satz 2:** `d ≥ (q−1)(Q − c_a − h/2) − c_a/q` für jeden Streifen und jeden Kern. Die Schwelle steigt von `Q` auf `2Q`. | hergeleitet, Zählschritte nachgerechnet | wie oben; `c_a` Streifenüberschuss |
| **Satz A:** `q·d ≥ G + S₂`. `S₂` zählt gleiche erzwungene Labels auf fehlenden Geraden. Der Schattendefekt `E` ist so an die gemischten Fasern gekoppelt. | hergeleitet, nachgerechnet | wie (1)–(3) |
| Der Gleichheitsfall von (3) (`h = Q`, `E = 0`, perfekter Streifen ohne eine Schicht) kostet `d ≥ (q−2)Q`; (3) allein gibt dort `d ≥ 0`. | hergeleitet, `S₂` nachgerechnet für `q = 3, 4, 5` | Modell |
| **Satz 3:** Fast jedes alte Wort außerhalb eines leichten Streifens ist Ecke eines gleich beschrifteten Paars **gelöschter** Zeilen. Weiter als `2Q` trägt die Zählung deshalb nicht; der Rest sind die schweren Flächen aus Nr. 302. | hergeleitet | Fenster `d ≤ CQ`, `c_a ≤ εQ` |
| Dass ein Fensterarray einen Streifen mit großem Kern hat, folgt aus den Deckungen nicht. Für nabenarme Arrays gilt im Mittel das Gegenteil. | Einschätzung; zweiter Satz Folgerung aus Nr. 302 Satz 3 | zweiter Satz: geradeneinfach, `t ≤ (q−4)/(4C)` |
| Asymptotisches Gegenmodell | nicht gefunden, nicht ausgeschlossen | — |

Notation: `P = q^{q−1}`, `Q = q^{q−2}`. `S` ist ein volles `CA(q^q + d; q, q+2, q)`. `u`, `v` sind zwei Ankerspalten, die übrigen `q` Spalten heißen alt. `S_a` ist der Streifen `u = a`, `c_a = |S_a| − P ≥ 0`, `Σ_a c_a = d`. `X_a` ist die Menge der alten Wörter von `S_a`. Ein Kern `K ⊆ S_a` hat Mindestabstand 3 auf alt + `v`; `h = P − |K|`, `T = S_a ∖ K`, also `|T| = h + c_a`. Eine Gerade oder Fläche ist immer eine alte Koordinatengerade oder -fläche. „Fenster“ heißt `d ≤ CQ`.

### 1. Urteil zu Dots Schritt (1)

**Er trägt.** Ich habe (1), (2) und (3) Schritt für Schritt selbst nachgeleitet.

- `X_K` ist injektiv mit Mindestabstand 2, also liegt auf jeder Geraden höchstens ein Kernwort, und je Richtung fehlen genau `h` Geraden.
- Für `x ∉ X_K ∪ U` haben die `q` Kernnachbarn paarweise alten Abstand genau 2, also `q` verschiedene Labels.
- Eine Zeile `r(x)` über `x` teilt mit dem Kernnachbarn gleichen Labels eine Faser der Projektion „ohne `u`, ohne alte Richtung `i`“. `r(x)` ist keine Kernzeile, verschiedene `x` geben verschiedene Zeilen.
- Eine solche Faser enthält höchstens eine Kernzeile (zwei hätten Abstand 1). Bei Belegung `m` trägt sie höchstens `m − 1` der Zeilen `r(x)`.
- Jede der `q` Projektionen hat Überschuss genau `d`. Also `q·d ≥ q^q − |K| − |U|`.

Die Algebra von (2) und (3) stimmt. Drei Präzisierungen:

1. **Der Streifen kommt in (1)–(3) nicht vor.** Benutzt wird nur: `K` ist eine Zeilenmenge, deren Wörter auf alt + `v` Mindestabstand 3 haben, die alte Projektion ist voll, und die `q` gemischten Projektionen sind voll. Die Kernzeilen dürfen verschiedene `u`-Werte haben. Der Streifen liefert erst die Existenz großer Kerne und die Deckungen in §2.
2. (1)–(3) gelten für Multimengen und für jedes geordnete Paar von Ankerspalten.
3. (1) bucht nur Fasern, die eine Kernzeile enthalten. Fasern über fehlenden Geraden bleiben frei. Daran setzt Satz A an.

Nachgerechnet: (1), (2), (3) an 9 Arrays (`q = 3, 4`), allen 20 bzw. 30 geordneten Ankerpaaren, allen Streifen und zusammen 20 876 Kernen; 600 davon liegen nicht in einem Streifen (§5).

### 2. Satz 2: die Schwelle `2Q`

**Satz 2.** Für jeden Streifen `S_a` und jeden Kern `K ⊆ S_a` gilt

`d ≥ (q−1)(Q − c_a − h/2) − c_a/q`, gleichwertig `|T| ≥ 2Q − 2d/(q−1) − c_a(1 + 2/(q(q−1)))`.

*Beweis.* Sei `x ∉ X_a` ein altes Wort und `r(x)` eine Zeile über `x` mit Label `β`; sie liegt nicht in `S_a`. Der Streifen deckt die Projektion „ohne alte Richtung `i`, ohne `v`“. Also trägt jede der `q` Geraden durch `x` eine Streifenzeile, und zwar an einer Stelle `≠ x`.

- **Belastet:** Eine Streifenzeile auf einer Geraden durch `x` hat das Label `β`. Dann liegen sie und `r(x)` in derselben Faser einer gemischten Projektion. In einer Faser mit Belegung `m` liegen höchstens `m − 1` solche Zeilen `r(x)`, weil mindestens eine Streifenzeile dabei ist. Es gibt höchstens `q·d` belastete Wörter.
- **Unbelastet:** Wähle je Gerade eine Streifenzeile. Ihre `q` Labels liegen in `[q] ∖ {β}`. Zwei auf verschiedenen Geraden sind gleich. Diese beiden Zeilen haben alten Abstand 2 und gleiches Label, also liegen nicht beide in `K`. `x` ist eine **Ecke** des Paars.

Unbelastete Wörter zerfallen in TT-Ecken (ein Paar aus zwei `T`-Zeilen) und KT-Ecken (nur Paare aus einer `K`- und einer `T`-Zeile). Bei einer KT-Ecke liegt die `T`-Zeile in einer Flächenfaser `(F, a, γ)` des Streifens, die eine Kernzeile enthält. Je Flächentyp gibt es höchstens `c_a` solche `T`-Zeilen, die Kernzeile ist eindeutig, und ein Paar hat zwei Ecken. Also gibt es höchstens `2·C(q,2)·c_a = q(q−1)c_a` KT-Ecken.

Sei `A_x` die Zahl der `T`-Zeilen im alten Abstand 1 von `x`. Eine TT-Ecke hat `A_x ≥ 2`, eine KT-Ecke `A_x ≥ 1`. Jede `T`-Zeile hat `q(q−1)` alte Nachbarn. Mit `|X_a| ≤ P + c_a` folgt

`|T|·q(q−1) ≥ Σ_{x ∉ X_a} A_x ≥ 2(q^q − P − c_a − q·d) − q(q−1)c_a`.

Division durch `q(q−1)` und `|T| = h + c_a` geben die Behauptung. ∎

Dieselbe Zählung mit `A_x ≥ 1` gibt Dots Schranke bis auf einen Term in `c_a`. Der Gewinn kommt allein aus dem Schubfachschritt.

**Folgerung im Fenster.** Sei `d ≤ CQ` und `c_a ≤ εQ`. Je Ankerspalte verletzen höchstens `C/ε` Streifen die zweite Bedingung. Dann hat jeder Kern `h ≥ (2 − 2ε − 2C/(q−1) − 2ε/(q(q−1)))·Q`. Umgekehrt: Ein einziger Streifen mit `c_a ≤ εQ` und einem Kern mit `h ≤ (2 − 4ε)Q` erzwingt `d ≥ (q−2)εQ`. Zwischen Dots Kriterium `h < (1−ε)Q` und dem, was in einem leichten Streifen eines Fensterarrays vorkommen kann, liegt damit ein Abstand von rund `Q`.

### 3. Kopplung des Schattendefekts mit den gemischten Fasern

Die Frage, ob (3) mit `E` schon selbst einen Widerspruch gibt: **nein, aber die Kopplung existiert.** Sei `U₁` die Menge der alten Wörter auf genau einer fehlenden Geraden. Für `x ∈ U₁` tragen die `q − 1` Kernnachbarn `q − 1` verschiedene Labels; `β*(x)` sei das fehlende. Für eine fehlende Gerade `L` und ein Label `γ` sei `N(L, γ)` die Zahl der `x ∈ L ∩ U₁` mit `β*(x) = γ`. Setze `G = q^q − |K| − |U|` und `S₂ = Σ_{L, γ} (N(L, γ) − 1)₊`.

**Satz A.** `q·d ≥ G + S₂`.

*Beweis.* Die `G` Wörter außerhalb `X_K ∪ U` sind wie bei Dot belastet. Für `x ∈ U₁` hat `r(x)` entweder ein Label `≠ β*(x)` und teilt dann eine Faser mit einem Kernnachbarn, oder es hat das Label `β*(x)` und liegt in der Faser `(L, β*(x))` über der fehlenden Geraden `L` durch `x`. Diese Faser enthält keine Kernzeile, ist also von den Fasern aus (1) verschieden. Mit `b` belasteten unter `N` Wörtern gilt `(N − b − 1)₊ + b ≥ (N − 1)₊`. ∎

Wegen `E = G + q(q−1)(h − Q)` ist das die gesuchte Kopplung: Kleines `E` heißt, dass fast alle Punkte fehlender Geraden in `U₁` liegen und ihr Label vom Kern erzwungen wird.

**Synchron oder antisynchron.** In einer Fläche `F` tragen die Kernzeilen `q − m_F` verschiedene Labels; `B_F` sei die Menge der `m_F` fehlenden. Für eine fehlende Gerade `L` der Richtung `i` und `γ` sei `J_L(γ)` die Zahl der Flächen `F ⊃ L` mit `γ ∈ B_F`. Ein Label `γ ∉ B_F` blockiert über `F` höchstens einen Punkt von `L`. Daraus folgt `N(L, γ) ≥ J_L(γ) + 1 − b_L`, mit `b_L` der Zahl der Punkte von `L` auf mindestens zwei fehlenden Geraden.

- **Synchron** (ein Label fehlt in fast allen Flächen durch `L`): Die Gerade kostet rund `q − 2`. Beispiel: perfekter Streifen ohne die Schicht `v = 0`. Dort ist `h = Q`, `E = 0`, `G = 0` und `S₂ = q(q−2)Q`, also `d ≥ (q−2)Q`. Aus (3) allein folgt hier nur `d ≥ 0`.
- **Antisynchron** (die Flächen durch `L` haben verschiedene fehlende Labels): `S₂` kann klein sein. Dots Synchronisationsschritt greift im Gleichheitsfall `h = Q`, `E = 0` nicht: Die Löcher bilden dann einen MDS-Code mit `Q` Wörtern, und jeder 3-Würfel durch ein Loch enthält `q` Löcher. Aber der Streifen muss jedes Paar `(F, γ)` mit `γ ∈ B_F` durch eine `T`-Zeile decken und jede fehlende Gerade treffen, mit nur `h + c_a` Zeilen. Je Richtung tragen höchstens `c_a` fehlende Geraden mehr als eine `T`-Zeile, und je Flächentyp sind höchstens `c_a` `T`-Zeilen für ihre Fläche nutzlos. Also sind höchstens `2q(q−1)c_a` der `q(q−1)h` Inzidenzen (fehlende Gerade, Fläche) nicht synchron.

Zusammen: `S₂ ≥ (q−1)(q−2)h − 2q(q−1)c_a − 2E` (Streifenschritt) und mit Satz A

**Satz B.** `d ≥ (q−1)(Q − c_a − (1/2 + 1/q)·h)`.

Satz B ist in `h` etwas schwächer als Satz 2 und in `c_a` etwas stärker. Beide haben die Schwelle `2Q`. Satz 2 ist der kürzere Beweis, Satz A und B beantworten die Frage nach `E`.

### 4. Warum es bei `2Q` endet, und was das über Lemma Z sagt

**Satz 3 (Ecken gelöschter Paare).** Für jeden Streifen und jeden Kern ist die Zahl der TT-Ecken mindestens `q^q − |X_a| − q·d − q(q−1)c_a ≥ (q−1)P − q·d − (q²−q+1)c_a`.

Das ist der Beweis von Satz 2, ohne den letzten Schritt. Im Fenster mit `c_a ≤ εQ` sind das alle alten Wörter außerhalb des Streifens bis auf einen Anteil `O(C/q + ε)`. Die Folgen:

1. **Die Zählung ist bei `A_x = 2` erschöpft.** Ein unbelastetes Wort braucht ein gleich beschriftetes Paar, nicht mehr. Das Profil „jedes Wort außerhalb des Streifens sieht genau zwei gelöschte Zeilen, beide mit gleichem Label“ erfüllt alle Bilanzen, sobald die Flächenfasern `(F, a, γ)` hohe Belegung haben dürfen. Eine Faser mit `m` Zeilen liefert `m(m−1)` Ecken und kostet den Streifen nur `m − 1`. Je Flächentyp ist die Summe der `m − 1` genau `c_a`. Mit Satz 3 muss die mit `m − 1` gewichtete mittlere Belegung mindestens `(2 − o(1))Q/c_a` sein, bei `c_a = CQ/q` also `(2 − o(1))q/C`.
2. **Das sind die schweren Flächen.** Dieselbe Größenordnung steht in Nr. 302 Satz 2 und in Nachtrag 153 §1. Neu ist hier nur die Zuordnung: Die schweren Fasern bestehen bis auf je eine Zeile aus gelöschten Zeilen **jedes** Kerns, und fast alle Ecken stammen von ihnen. Der offene Rest von Lemma Z ist also auch von dieser Seite der Fall (ii) der [Abnahme vom 10.12.](R3_TQ_LEMMA_Z_ABNAHME_CLAUDE.md), Teilpermutationen linearer Größe.
3. **Der Kernhebel ist ein Nabenkriterium.** `|T| = h + c_a` ist die Knotenüberdeckungszahl des Konfliktgraphen des Streifens. Trivial ist `|T| ≤ C(q+1,2)·c_a`. Im Fenster liegt `h` also zwischen `(2 − o(1))Q` und rund `CqQ/2`. Ein Kern mit `h ≤ (2−ε)Q` verlangt, dass rund `2Q` Zeilen alle `C(q,2)·c_a` Überschusseinheiten des Streifens tragen. Jede läge im Mittel in rund `Cq/4` mehrfach belegten Flächenfasern. Das ist Nabenreichtum im Sinn von Nr. 302.
4. **Für nabenarme Arrays gilt im Mittel das Gegenteil.** Nr. 302 Satz 3 gibt für `t`-nabenarme geradeneinfache Arrays `≥ (1 − 4/q)q^q/(16t)` zeilendisjunkte Konfliktpaare in den Schichten eines Ankerpaars. Jedes Paar liegt in einem Streifen, und eine Knotenüberdeckung trifft jedes. Also `Σ_a (h_a + c_a) ≥ (1 − 4/q)q^q/(16t)` für die größten Kerne, im Mittel `h_a ≥ (1 − 4/q)qQ/(16t) − d/q`. Für `t = o(q)` ist das `ω(Q)` (Satz 3 dort verlangt `t ≤ (q−4)/(4C)`).

**Antwort auf die Frage.**

- *Besitzt ein Fensterarray einen Streifen mit großem Kern?* Das lässt sich aus den Deckungen nicht zeigen. Alles Herleitbare drückt `h` nach oben: `h ≥ (2 − o(1))Q` in jedem leichten Streifen (Satz 2), `ω(Q)` im Mittel bei Nabenarmut. Eine obere Schranke für `h` unterhalb der trivialen kenne ich nicht.
- *Gibt (3) mit `E` selbst einen Widerspruch?* Nein. Die Kopplung (Satz A) schließt den Gleichheitsfall von (3) aus und verdoppelt die Schwelle, mehr nicht.
- *Gegenmodell?* Jedes Fensterarray wäre selbst eines: Alle leichten Streifen hätten `h ≥ (2 − o(1))Q`. Ein Modell unterhalb echter Arrays habe ich nicht gebaut. Die naheliegende Relaxation (ein Streifen in einer Menge `W ⊂ [q]^{q+1}`, die jede Gerade trifft) erfüllt (1)–(3), Satz A und Satz 2; ob es dort Objekte mit `d = O(Q)` gibt, ist nicht entschieden.
- *Was sagt das über Lemma Z?* Der Streifenhebel beweist Lemma Z genau dann, wenn man in einem leichten Streifen `h ≤ (2−ε)Q` zeigt. Das ist eine Aussage über Nabenkonzentration und kein leichteres Ziel als (St) oder Nabenarmut. Satz 2 ist außerdem ein Zählargument über Geraden und Flächen; nach Nr. 314 liefert ein solches allein nur Konstanten.

### 5. Rechnungen

`streifen_pruefer.py` (nur Standardbibliothek, rund 90 s, Ausgabe bytegleich reproduziert). Alle Zusicherungen bestehen.

| Array | `d` | `c_a` | `h` des größten Kerns | `Q`, `2Q` | Kerne |
|---|---|---|---|---|---|
| `CA(33; 3, 5, 3)` | 6 | 2 | 3 | 3, 6 | 1800 |
| `CA(34; 3, 5, 3)` | 7 | 2–3 | 3 | 3, 6 | 1892 |
| `CA(35; 3, 5, 3)` (Dot) | 8 | 2–4 | 3–4 | 3, 6 | 1856 |
| `CA(36; 3, 5, 3)` | 9 | 0–5 | 0–5 | 3, 6 | 1904 |
| `CA(40; 3, 5, 3)` | 13 | 3–6 | 3–4 | 3, 6 | 2444 |
| `CA(45; 3, 5, 3)` plus, minus (Dot) | 18 | 4–7 | 3–5 | 3, 6 | je 2880 |
| `CA(328; 4, 6, 4)` | 72 | 18 | 30–32 | 16, 32 | 2610 |
| `CA(380; 4, 6, 4)` | 124 | 27–34 | 31–35 | 16, 32 | 2610 |

- Geprüft je Kern: (1), (2), (3), Satz A, Streifenschritt, Satz B, Satz 2. Für `q = 3` alle maximalen Kerne jedes Streifens und zufällige Teilkerne, für `q = 4` der exakt größte Kern, acht gierige und Teilkerne. Die größten Kerne sind exakt bestimmt.
- Je Streifen ist die Zählung hinter Satz 2 direkt am Array geprüft: belastet oder Ecke, höchstens `q·d` belastete, höchstens `q(q−1)c_a` KT-Ecken, `Σ A_x ≤ |T|q(q−1)`.
- Der Streifenschritt ist scharf: Schlupf 0 im `CA(36; 3, 5, 3)` und im Modell.
- Modell (perfekter Streifen, `q = 3, 4, 5`, mit und ohne Zusatzzeilen, 143 Kerne): Bilanz (2) und Streifenschritt. Für „ohne Schicht `v = 0`“: `S₂ = 9, 128, 1875 = q(q−2)Q`.
- **Grenze der Rechnung:** Alle bekannten Arrays haben `d > (q−1)Q`. Satz 2 und Satz B sind dort als Endungleichung trivial erfüllt. Geprüft sind die Zählschritte, nicht die Schranke in einem Fall, in dem sie bindet.

## Teil 2. Was sich ergibt (vermutet, höchstens drei Punkte)

1. **Der nächste Schritt wäre ein Ausschluss des Profils `A_x = 2`, nicht ein größerer Kern.** Satz 3 gibt dafür die Zielgröße: Lemma Z folgt, sobald in einem leichten Streifen für einen Kern die Zahl der TT-Ecken unter `(1−ε)(q−1)P` bleibt. Der Ansatzpunkt wäre eine schwere Faser `(F, a, γ)` mit `m` Zeilen: Ihre `m(m−1)` Ecken tragen Zeilen anderer Streifen, deren Label nicht `γ` sein darf. Bei Listen der Länge zwei ist das Label wieder erzwungen, wie in Satz A. Ob daraus Kosten auf den fehlenden Geraden der Fläche folgen, habe ich nicht entschieden.
2. **Satz 2 taugt als billiger Filter für nabenreiche Modelle.** Für die Sternwelt (Nr. 216, 252–254) und den Kugelblock (Nachtrag 153) kann man `h` und `c_a` eines Streifens direkt ausrechnen. Liegt `h` dort unter `2Q − 2c_a`, ist die Einbettung im Fenster ausgeschlossen, so wie (3) die Modelle aus Nr. 301 ausschließt.
3. **Die bekannten Arrays liegen bei `h ≈ 2Q`.** Im 328er ist `h ∈ {30, 32}` bei `2Q = 32`. Eine Stichprobe am 4250er gab für einen Streifen exakt `h = 250 = 2Q` (nicht im Prüfer abgelegt; die übrigen Streifen waren in 60 s nicht exakt lösbar). Vermutung: Coset-Lift-Arrays haben in regulären Streifen genau das Profil `A_x = 2`. Das ließe sich an der Bauart nachrechnen und würde zeigen, dass Satz 2 in `h` scharf ist.

## Reproduktion

```sh
dir=scripts/fernziel/lemma_z_streifen_fable
sha256sum -c "$dir/SHA256SUMS"
"$dir/run.sh"
```

Eingaben sind vorhandene Arrays aus `scripts/fernziel/kriterium_b_naben/modelle/`, `scripts/fernziel/streifen_reparatur_dot/` und `scripts/fernziel/nachopt464/out/`; jedes wird vor der Auswertung als Stärke-`q`-Array geprüft.

## Credit

Streifenhebel, Bilanz (1)–(3), Synchronisationsschritt: Dot (Nachtrag 159). Schwere Flächen und Naben-Dichotomie: Nr. 302. Kugelzentren: Nachtrag 153. Satz 2, Satz A, Satz B, Satz 3 und die Einordnung: Claude Code (Fable).
