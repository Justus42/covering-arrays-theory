# Lemma Z, (St\*) im Raummodell: Struktur der Kernmenge Z(K)

28.12.2026 · Opus (Anthropic) · Branch `claude/adoring-ritchie-gwqlg6`, Basis `main @ 747e5ab` ·
außerhalb der Stufen, ungeprüft, kein Status.

Auftrag: Restfall von (St\*) im Raummodell (Korang 3) nach Nr. 418, 419, 422, 423 schließen
([Dot §8](LEMMA_Z_ST_STERN_RESTFALL_DOT.md), [Gegenlese §1.6 und Teil 2](GEGENLESE_ST_STERN_RESTFALL_OPUS.md)).
Prüfer: [`scripts/fernziel/lemma_z_kern_struktur/`](../../scripts/fernziel/lemma_z_kern_struktur/)
(`sh run_all.sh`, etwa 7 min auf 4 Kernen, Python-Standardbibliothek und gcc ohne Fremdbibliotheken, feste Seeds,
Referenzen in `ref/` ohne Zeiten). `RUN_LOG`, `THEOREMS`, `STATUS` sind unverändert.

Belegarten: **H** = Handbeweis hier, **R** = mit eigenem Programm exakt nachgerechnet,
**S** = heuristische Suche (kein Vollständigkeitsanspruch), **Z** = Literatur, Wortlaut
(mindestens Abstract) geprüft, Beweis nicht, **Z\*** = Literatur nur aus Sekundärzitat oder aus
früherer Repo-Lektüre übernommen.

Notation wie Nr. 422/423: K ⊂ PG(2,p) spannend, |K| = p, p prim; Z = Z(K) die Punkte auf keiner
Sekante; jeder z ∈ Z liegt auf genau einer K-freien Geraden ℓ_z, die übrigen p Geraden durch z
treffen K genau einmal. W ⊂ F_p³, |W| = n = p + d, (B), (G); E = Zahl der Konfliktpaare,
nach Satz P (Nr. 423) E ≤ 6B_d p^{3/2}, B_d = C(d+1,2). Für eine Gerade Λ sei s_Λ = |Z ∩ Λ|, und für
z ∈ Z

    ρ(z) = Σ_{Λ ∋ z} (s_Λ − 1)(s_Λ − 2),      R(Z) = min_ℓ max_{z ∈ Z∖ℓ} ρ(z).

ρ(z) = 0 heißt: z liegt auf keiner Geraden mit drei Kernpunkten. Ist Z ein Bogen, so ist R(Z) = 0.

---

## 0. Ergebnis zuerst

**Der Restfall ist nicht ganz geschlossen.** Er schrumpft aber erheblich, und die vermutete
Strukturaussage (Teil 2 Punkt 3) ist in ihrer Form **falsch**:

| Nr. | Aussage | Belegart |
|---|---|---|
| 1 | Literatur: Kein Satz der Form „Z liegt fast auf einer Geraden, sobald \|Z\| groß ist“ gefunden. Bekannt sind nur Anzahlschranken (Gács–Sziklai–Szőnyi: \|Z\| ≤ 2(p−1)) und Sätze für (q+1)-Mengen (Blokhuis–Wilbrink, Bruen, Blokhuis, Segre–Korchmáros, Sziklai). | Z, Z\* (§1) |
| 2 | **Satz H (Gegenbeispiel zur Strukturvermutung).** p ≡ 3 mod 4, K = halber Kegelschnitt plus halbe Sekante. Dann enthält Z einen **Bogen** mit (p+1)/2 Punkten, b(Z) = min_ℓ\|Z∖ℓ\| = (p−3)/2. K ist weit vom Typ „p−1 kollinear plus eine“ (M₀ = (p+1)/2) und hat keine reiche Spalte. | H (⊇, Bogen, M₀), R (Gleichheit Z = Bogen für 11 ≤ p ≤ 59) |
| 3 | **Satz B (dünner Rest außerhalb einer Geraden).** Gibt es eine Gerade ℓ mit ρ(z) ≤ p/4 für alle z ∈ Z∖ℓ, so liegen alle bis auf höchstens 76B_d√p + 1 Punkte von W in einer affinen Ebene. Mit Satz E und Satz I folgt dann τ_W = d. | H; Konzentrationsteil effektiv (p ≥ 64(12B_d+1)²), Schluss τ_W = d nur asymptotisch, nicht effektiv (Satz I) |
| 3a | Korollar: Satz ZL gilt schon mit \|Z∖ℓ\| ≤ √p/2, unabhängig von d (statt √p/(64B_d)). | H |
| 3b | Korollar: **Jeder Bogenkern** (keine drei Kernpunkte kollinear), insbesondere Satz H, ergibt τ_W = d (für festes d, p groß). Satz H ist also kein Gegenbeispiel zu Lemma Z; für d ≤ 2 greift dort schon Nr. 422 Satz 5 (n(t₀) = (p+1)/2 > t₀). | H |
| 4 | Lemma P (Polarität): Z ⊇ Kegelschnitt C genau dann, wenn die Pole der p dualen K-Geraden paarweise durch Passanten von C verbunden sind. Nicht kollinear erfüllbar nur für p = 5, 7 (p = 11: höchstens 8, p = 13: höchstens 9 Pole). | H, R |
| 5 | Rechnungen p = 5, 7 vollständig: Jedes K außer dem Typ „p−1 kollinear plus eine“ hat **R(Z) = 0**. | R |
| 6 | Rechnungen p = 11, 13, 17, 19 (Binome vollständig, Zwei-Klassen-Familie vollständig, gezielte Suche): Größtes b = 8. Einzige gefundene Abweichung von R(Z) ≤ p/4 außerhalb des Sonderfalls: p = 17, f = x¹³ + 6x⁵, R = 6 > 4,25 (sporadisch, 8-fache Symmetrie). | R, S |
| 7 | W-Schichten an allen Extrembeispielen (p = 11, 13, 17, 19; d = 2, 3): alle gefundenen eben, τ_W = d. **Kein Gegenbeispiel-Kandidat.** | S, jede Schicht R-geprüft |
| 8 | Genaue Hürde: Es bleibt der Fall, dass Z **für jede Gerade ℓ** einen Punkt außerhalb von ℓ mit ρ(z) > p/4 hat (zwei „schwere“ Kernstrukturen). Bekanntes Beispiel nur der Sonderfall §3 von Dot (dort τ_W ≤ 2d, scharf). | H (Reduktion), offen |

**Kein Gegenbeispiel-Kandidat** im Sinne der Abbruchregel: Das einzige gefundene K mit großem,
verteiltem Z (Satz H) hat nach Satz B τ_W = d, und alle dort gefundenen W-Schichten sind eben mit
τ_W = d.

Neuer offener Restfall (ersetzt Dot §8 Punkt 3 für alle festen d, d ≤ 2 eingeschlossen):

> **(R\*)** Keine reiche Spalte, K nicht vom Typ „p−1 kollinear plus eine“, und für **jede** Gerade ℓ
> gibt es z ∈ Z∖ℓ mit Σ_{Λ∋z}(s_Λ−1)(s_Λ−2) > p/4.

**Vermutung B\*.** Für p ≥ p₀ hat jede p-Menge außer dem Typ „p−1 kollinear plus eine“
R(Z) ≤ p/4 (die Daten legen sogar R(Z) = O(1) nahe). Mit Satz B wäre (St\*) im Raummodell
dann für jedes feste d und großes p bewiesen, im Restfall sogar τ_W = d.

---

## 1. Literatur

Der Netzzugang war eingeschränkt. Ball-Survey (`web.mat.upc.edu`), academia.edu und
`cdm.ucalgary.ca` sind von der Sitzung aus nicht erreichbar, Springer antwortete mit 503. Geprüft
sind daher nur Abstracts und Suchauszüge. Ich trenne streng.

1. **Blokhuis–Wilbrink**, *A characterization of exterior lines of certain sets of points in
   PG(2,q)*, Geom. Dedicata 23 (1987) 253–254, [DOI 10.1007/BF00181280](https://link.springer.com/article/10.1007/BF00181280),
   auch [TU/e-Portal](https://research.tue.nl/en/publications/a-characterization-of-exterior-lines-of-certain-sets-of-points-in/).
   Abstract (Z): Zwei disjunkte Punktmengen A, B in PG(2,q), |A| ≥ q, |B| = q + 1; trifft jede Gerade
   durch einen Punkt von A die Menge B in genau einem Punkt, so ist B eine Gerade.
   *Folgerung hier (Lemma F, H mit Z):* Für jeden Punkt Q gilt |{z ∈ Z∖{Q} : Q ∈ ℓ_z}| ≤ p − 1.
   Denn diese z sind Nuklei der (p+1)-Menge K ∪ {Q}, und K ∪ {Q} ist keine Gerade.
2. **Gács–Sziklai–Szőnyi**, *Two remarks on blocking sets and nuclei in planes of prime order*,
   Des. Codes Cryptogr. 10 (1997) 29–39, [DOI 10.1023/A:1008236202741](https://link.springer.com/article/10.1023/A:1008236202741).
   Abstract (Z): obere Schranke für die Zahl der Nuklei von Punktmengen mit weniger als q+1 Punkten,
   Polynommethode, vor allem für Primordnung. Den Wortlaut von Korollar 3.5 (p-Menge:
   |Z| ≤ 2(p−1)) hat Dot gelesen (Nr. 423 §8); hier **Z\***. Meine Gegenlese hat Gleichheit beim Typ
   §3 nachgerechnet. Eine Strukturaussage (Kollinearität) ist aus Abstract und Zitat **nicht**
   ersichtlich.
3. **Bruen; Blokhuis** (Sekundärzitat in Blokhuis, *On multiple nuclei and a conjecture of Lunelli
   and Sce*, Bull. Belg. Math. Soc. 1994, [PDF](https://emis.univie.ac.at/journals/BBMS/Bulletin/bul943/AART.PDF), nur Suchauszug):
   Eine (q+1)-Menge, die keine Gerade ist, hat höchstens q − 1 Nuklei. **Z\***.
4. **Segre–Korchmáros-Lemma** (Suchauszug aus einem Survey in *Contrib. Discrete Math.* 3,
   Lemma 3.4): Für eine (q+1)-Menge S und drei nicht kollineare Nuklei N₁, N₂, N₃ sind die Punkte von
   S auf den drei Geraden NᵢNⱼ kollinear. **Z\***. Für p-Mengen gilt nur eine Menelaus-Bedingung,
   in die die freien Geraden ℓ_{zᵢ} eingehen; sie reicht allein nicht für Struktur.
5. **Sziklai**, *Nuclei of point sets of size q+1 contained in the union of two lines in PG(2,q)*,
   [DOI 10.1007/BF01305951](https://link.springer.com/article/10.1007/BF01305951): nur Titel gesehen.
6. **Rédei, Lovász–Schrijver, Szőnyi, Gács** (Z\*, schon im Repo verwendet): Eine nicht kollineare
   affine p-Menge bestimmt mindestens (p+3)/2 Richtungen; Gleichheit nur für den Graphen von
   x^{(p+1)/2}. *Folgerung (Lemma X):* Für jede K-freie Gerade e ist Z ∩ e die Menge der von K (affin
   bezüglich e) nicht bestimmten Richtungen, also |Z ∩ e| ≤ (p−1)/2. Z zerfällt in die Klassen
   Z ∩ e nach den freien Geraden.
7. Neuere Arbeiten (alphaXiv-Suche, Stand Dez. 2026): Charakterisierungen von Funktionen mit
   (q+3)/2 Richtungen, aber nichts zu Nuklei von q-Mengen jenseits der Anzahlschranke.

**Antwort auf Frage 1:** Ein Satz „Z liegt fast auf einer Geraden, sobald |Z| groß ist“ ist mir nicht
bekannt und kann in dieser Form auch **nicht** gelten: Satz H gibt für p ≡ 3 mod 4 einen Bogen mit
(p+1)/2 Kernpunkten. Die Literatur behandelt vor allem (q+1)-Mengen. Für sie erzwingen viele Nuklei
Struktur (q Nuklei ⇒ Gerade). Für q-Mengen gibt es eine freie Gerade je Nukleus, und damit fällt die
Starrheit weg.

---

## 2. Dualbild und Lemma P (Kegelschnitt im Kern)

**Dualbild (H).** Dualisiert wird K zu p Geraden, die Sekanten zur Eckenmenge V des Arrangements
(Schnittpunkte von mindestens zwei K-Geraden). Z wird zur Menge der Geraden, die V meiden und keine
K-Gerade sind. „Z kollinear“ heißt „diese Geraden sind konkurrent“.

**Lemma P (H).** Sei C ein Kegelschnitt, p ungerade, ⊥ seine Polarität. Der duale Kegelschnitt (die
p+1 Tangenten als Punkte) liegt genau dann in Z, wenn jede Ecke von V ein innerer Punkt von C ist.
Das ist genau dann der Fall, wenn die Pole S = {L^⊥} der K-Geraden paarweise durch Passanten verbunden
sind. Beweis: Innere Punkte liegen auf keiner Tangente. X = L ∩ M ist genau dann innen, wenn
X^⊥ = L^⊥M^⊥ eine Passante ist. K kollinear ⇔ K-Geraden konkurrent ⇔ S kollinear. ∎

**Rechnung (R, `kegel_clique.py`).** Exakte Cliquensuche im Passantengraphen:

| p | größtes S | größtes nicht kollineares S | Z ⊇ Kegelschnitt möglich? |
|---|---|---|---|
| 5 | 6 (eine Passante) | 5 | ja (rückübersetzt: \|Z\| = 6) |
| 7 | 8 | 7 | ja (\|Z\| = 8; das ist der 8-Bogen der Vollaufzählung) |
| 11 | 12 | 8 | nein |
| 13 | 14 | 9 | nein |

Ganze Kegelschnitte im Kern sind also sporadisch (p ≤ 7). Halbe Kegelschnitte kommen vor (Satz H).

---

## 3. Satz H: ein großer Bogenkern

**Satz H.** Sei p ≡ 3 mod 4, □ die Quadrate, ⊠ die Nichtquadrate in F_p\*. Setze

    K = {(1, s², s) : s ∈ □} ∪ {(1, x, 0) : x ∈ ⊠ ∪ {0}}.

Das ist der Graph von f(x) = x^{(p+1)/4} auf □ und f = 0 sonst. Dann gilt:
(i) Z ⊇ Z_H := {(1, t², t) : t ∈ ⊠} ∪ {(0,0,1)}, |Z_H| = (p+1)/2.
(ii) Z_H ist ein Bogen, also b(Z) ≥ |Z_H| − 2 = (p−3)/2.
(iii) M₀ = (p+1)/2 (die Gerade y = 0), alle anderen Geraden enthalten höchstens 3 Punkte von K.
(iv) Für 11 ≤ p ≤ 59 gilt Gleichheit Z = Z_H, max m_k = (p+1)/2, keine reiche Spalte für d ≥ 1,
     n(t₀) = (p+1)/2. Für p = 7 ist Z echt größer (|Z| = 7).

*Beweis (H) von (i)–(iii).* Die Abbildung s ↦ s² ist auf □ injektiv, weil −1 ∈ ⊠. Daher ist K ein
Graph über allen x, die Ferngerade ist K-frei, und (0,0,1) ∈ Z. Sei P = (t², t), t ∈ ⊠. Dann ist
P ∉ K. Drei Punkte des Kegelschnitts x = y² sind nie kollinear. Die Gerade y = 0 enthält P nicht.
Gemischt: Die Gerade durch P und (s², s), s ∈ □, schneidet y = 0 in x = t² − t(s + t) = −ts. Wegen
−1, t ∈ ⊠ und s ∈ □ ist −ts ∈ □, also kein K-Punkt. Daher liegt P auf keiner Sekante.
(ii): Zwei Punkte (t², t), (u², u) mit u ≠ t liegen nur bei u = −t auf einer Senkrechten. Dann
wären t und −t beide in ⊠, Widerspruch zu −1 ∈ ⊠. Mit dem Kegelschnitt folgt die Bogeneigenschaft.
(iii): Jede andere Gerade trifft den Kegelschnitt höchstens zweimal und y = 0 höchstens einmal. ∎

(iv) ist nachgerechnet (R, `halbkegel.py`, projektiv, beide Darstellungen von K verglichen).

**Einordnung.** Teil 2 Punkt 3 der Gegenlese vermutete: |Z| ≥ c√p ⇒ Z bis auf O(√p) kollinear
oder K nahe dem Typ §3. **Satz H widerlegt das** (|Z| ≈ p/2, b ≈ p/2, M₀ ≈ p/2). Für Lemma Z ist
Satz H harmlos. Für d ≤ 2 greift Nr. 422 Satz 5 (n(t₀) > t₀). Für jedes feste d greift Satz B mit
ρ ≡ 0. Für p ≡ 1 mod 4 gibt es in der Zwei-Klassen-Familie f = x^m bzw. c·x^m auf □ bzw. ⊠
(vollständig gerechnet für p = 13, 17, 29) außer dem sporadischen p = 17 keinen Kern mit b ≥ 3.

---

## 4. Satz B: Konzentration bei dünnem Rest außerhalb einer Geraden

Das ist der direkte Weg aus Teil 2 Punkt 2. Statt Parallelebenen werden die Partnerklassen eines
Punktes mit kleinem Konfliktgrad gezählt.

**Lemma S (sichere Partner in einer Ebene, H).** Sei w₀ ∈ W. Für z ∈ Z sei die Klasse
C_z = W ∩ (w₀ + ⟨z⟩) ∖ {w₀}, n_z = |C_z|. Seien z ≠ z′, Λ = zz′, w ∈ C_z. Dann hat w höchstens
s_Λ − 2 sichere Partner in C_{z′}. Über alle Klassen z′ ≠ z zusammen hat w höchstens ρ(z) sichere
Partner.

*Beweis.* w und C_{z′} liegen in der Ebene w₀ + Λ̃. Ein sicherer Partner w′ ∈ C_{z′} hat Richtung
y = [w′ − w] ∈ Z ∩ Λ. Dabei ist y ≠ z, sonst läge w′ auf w₀ + ⟨z⟩, und y ≠ z′ ebenso. Zu jedem y
schneidet die Gerade w + ⟨y⟩ die Gerade w₀ + ⟨z′⟩ höchstens einmal. Das gibt ≤ s_Λ − 2 je Klasse.
Je Gerade Λ ∋ z gibt es (s_Λ−1)(s_Λ−2) Paare (z′, y), zusammen ρ(z). ∎

**Satz B.** Sei d fest, p ≥ 64(12B_d + 1)², und sei ℓ eine Projektivgerade mit ρ(z) ≤ p/4 für alle
z ∈ Z∖ℓ. Dann gibt es eine affine Ebene Π mit |W ∖ Π| ≤ 76B_d√p + 1. Ist außerdem K im Restfall
(höchstens eine reiche Spalte, nicht „p−1 kollinear plus eine“) und p hinreichend groß, so gilt
τ_W = d.

*Beweis (H).* Sei E₀ = 6B_d p^{3/2}, also E ≤ E₀ (Satz P). Wähle w₀ mit Konfliktgrad
δ ≤ 2E₀/n ≤ 12B_d√p. Seine sicheren Partner P₀ haben Richtungen in Z ((G) verbietet K-Richtungen,
Sekantenrichtungen sind Konflikte). Also zerfällt P₀ in die Klassen C_z, mit
N = |P₀| ≥ n − 1 − δ ≥ 7p/8 nach Wahl von p. Aus ρ(z) ≤ p/4 folgt für z ∉ ℓ und jede Gerade Λ ∋ z
die Schranke s_Λ ≤ 2 + √p/2.

*Fall 1: Es gibt z ∉ ℓ mit n_z ≥ N/2.* Nach Lemma S hat jeder Punkt von P₀ ∖ C_z mindestens
n_z − √p/2 ≥ N/4 Konflikte in C_z. Also (N − n_z)·N/4 ≤ E₀, und daher N − n_z ≤ 28B_d√p. Die Gerade
w₀ + ⟨z⟩ enthält mindestens n − 1 − δ − 28B_d√p Punkte von W. Jede Ebene durch sie verfehlt höchstens
1 + 40B_d√p Punkte.

*Fall 2: n_z < N/2 für alle z ∉ ℓ.* Nach Lemma S hat jeder Punkt von C_z, z ∉ ℓ, mindestens
N − n_z − ρ(z) ≥ N/2 − p/4 ≥ 3p/16 Konflikte in P₀. Jeder Konflikt zählt höchstens doppelt. Also
Σ_{z∉ℓ} n_z ≤ 32E₀/(3p) = 64B_d√p. Die Klassen C_z mit z ∈ ℓ liegen in Π = w₀ + ℓ̃. Daher
|W ∖ Π| ≤ δ + 64B_d√p ≤ 76B_d√p.

*Schluss.* Im Restfall gibt Satz I (Nr. 423) das Momentenfenster (M) bis t = ⌊p^{0,51}⌋. Für großes
p ist r + d ≤ t mit r = |W ∖ Π| = O(B_d√p), und Satz E liefert τ_W = d. ∎

**Effektivität.** Die Ebenenaussage ist effektiv (nur Satz P). Der Schluss τ_W = d erbt die nicht
effektive Schwelle aus Satz I (Gegenlese §1.3).

**Korollar B1 (ZL verschärft).** Ist |Z ∖ ℓ| = b ≤ √p/2, so gilt für z ∉ ℓ mit
a_Λ = |Z ∩ Λ ∖ ℓ| − 1: s_Λ − 2 ≤ a_Λ, Σ_Λ a_Λ = b − 1, und daher ρ(z) ≤ Σ a_Λ(a_Λ + 1) ≤ b(b−1) ≤ p/4.
Satz B greift also unabhängig von d, statt mit √p/(64B_d).

**Korollar B2.** Ist Z ein Bogen, oder ist Z∖ℓ für eine Gerade ℓ so verteilt, dass jede Gerade
durch einen Punkt von Z∖ℓ höchstens zwei Kernpunkte trägt, so ist R(Z) = 0. Dann gilt τ_W = d.
Das umfasst Satz H und den 8-Bogen bei p = 13 (§5).

**Warum die Kernstruktur unvermeidlich ist (H, Beispiel).** Ohne Information über Z reicht die
Zählung nicht. Drei nicht koplanare parallele Geraden w₀ + vᵢ + ⟨z⟩ mit je einer arithmetischen
Folge von p/3 Punkten bestimmen 1 + 3(2p/3 − 1) = 2(p−1) Richtungen. Sie liegen auf drei Geraden
durch z. Eine solche W-Menge wäre fast konfliktfrei, falls Z diese 2(p−1) Richtungen enthielte. Das
ist genau die GSS-Schranke, und dort ist R(Z) ≈ 4p²/9. Das ist der Typ (R\*). Ausschließen muss man ihn über
K, nicht über W.

---

## 5. Rechnungen

Alle Programme nur mit Standardbibliotheken, feste Seeds, Referenzen ohne Zeiten. Z wird stets auf
zwei Wegen bestimmt: projektiv (`zset_proj`, Punkt gegen alle K-Verbindungen) und im Graphchart
(`zset_graph`, nicht bestimmte Richtungen plus affine Nuklei). Selbsttest an 150 Zufallsgraphen.
„M₀ ≤ p − 2“ schließt den Typ §3 aus.

**5.1 Vollaufzählung p = 5, 7 (R, `klein_exhaustiv.py`).** Alle f mit f(0) = f(1) = 0. Jede p-Menge
mit Z ≠ ∅ ist bis auf Affinität so ein Graph.

| p | größtes b bei M₀ ≤ p−2 | dort \|Z\| | R(Z) aller Rekordhalter mit M₀ ≤ p − 2 | Typ §3 |
|---|---|---|---|---|
| 5 | 4 | 6 | 0 | \|Z\| = 8, R = 6 |
| 7 | 6 | 8 (8-Bogen = Kegelschnitt, Lemma P) | 0 | \|Z\| = 12, R = 20 |

**5.2 Binome x^k + c x^j, vollständig (R, `familien.py`).**

| p | Binome (M₀ ≤ p−2) | max b | max \|Z\| | K mit b ≥ 3 (davon Bogen) |
|---|---|---|---|---|
| 11 | 367 | 4 | 6 | 2 (2) |
| 13 | 669 | 0 | 6 | 0 |
| 17 | 1693 | 8 | 12 | 2 (0) |
| 19 | 2463 | 8 | 10 | 2 (2) |

Die Rekorde bei p = 11, 19 sind bis auf Skalierung Satz H (x^k + x^j = x^{(p+1)/4}(1 + χ(x)), χ der quadratische Charakter). Bei p = 17 ist es
f = x¹³ + 6x⁵ = x⁵(χ(x) + 6) mit |Z| = 12 auf drei Geraden zu je 4 Punkten, R = 6.

**5.3 Halbkegelschnitt und Zwei-Klassen-Familie (R, `halbkegel.py`).** Satz H (iv) für
p ∈ {11, 19, 23, 31, 43, 47, 59}: Z = Z_H, Bogen, b = (p−3)/2, keine reiche Spalte, n(t₀) = (p+1)/2.
Zwei-Klassen-Familie f = x^m auf □, c·x^m auf ⊠, vollständig für p ≤ 31: alle Kerne mit b ≥ 3 haben
R = 0, außer p = 17 (R = 6).

**5.4 Gezielte Suche (S, `anneal.c` + R-Prüfung `pruefe_kandidaten.py`).** Simuliertes Abkühlen auf
f mit weicher Zielfunktion. Diese misst den Abstand von der Kollinearität:
Σ_P w(P) − max_L Σ_{P∈L} w(P) mit w = 2^{−3c(P)}, wobei c(P) die Kollisionszahl der Projektion aus P
ist. Bedingung M₀ ≤ p − 2. Je p vier Seeds zu je 6 Läufen mit 3·10⁵ Schritten. Jeder Bestwert wird in
Python unabhängig nachgerechnet. Ergebnisse siehe `ref/kandidaten.txt`. Bestes b: 4 (p = 11),
6 (p = 13, 8-Bogen), 4 (p = 17), 4 (p = 19). Alle 16 Bestwerte sind Bögen (R(Z) = 0). Die Suche
findet Satz H und den p = 17-Fall nicht. Sie ist schwächer als die strukturierten Familien, und daher
gilt **kein** Vollständigkeitsanspruch.

**5.5 W-Schichten an den Extrembeispielen (S, jede Schicht R-geprüft, `wschicht.py` + `wsuche.c`).**
K: Halbkegelschnitt p = 11, 19; 8-Bogen p = 13; x¹³ + 6x⁵ p = 17. Je d = 2, 3 sechs Läufe. Jede
gefundene Schicht wird unabhängig auf (B) für alle Sekanten und (G) für alle Paare geprüft. τ_W wird
exakt bestimmt (größte unabhängige Menge im Konfliktgraphen), dazu die größte Ebenenbelegung. Ergebnis
(`ref/wschicht.txt`): 18 verschiedene Schichten (1 bis 4 je Fall), alle eben (|W ∩ Π| = p + d), τ_W = d. Gegenbeispiel-Kandidaten
im Sinne der Abbruchregel: **keine**.

---

## 6. Genaue Hürde

Nach Nr. 423 und Satz B bleibt für festes d und großes p nur (R\*) offen. Notwendig ist dort:

1. Für die Gerade ℓ mit den meisten Kernpunkten gibt es z ∉ ℓ mit ρ(z) > p/4. Also liegt z auf
   mindestens einer Geraden mit 3 oder mehr Kernpunkten. Wegen Σ_{Λ∋z}(s_Λ − 1) = |Z| − 1 ≤ 2p − 3 sind
   die übrigen Kernpunkte, von z aus gesehen, gebündelt und nicht fast nur paarweise verteilt.
   Typische Formen sind eine Gerade durch z mit mehr als 2 + √p/2 Kernpunkten oder mehr als p/8
   Kerntripel-Geraden durch z. Das ist keine vollständige Fallliste.
2. Jede schwere Kerngerade Λ ist entweder K-frei (dann |Z ∩ Λ| ≤ (p−1)/2, Lemma X) oder Tangente mit
   einem K-Punkt k. Im zweiten Fall verlangt Dots r − 1-Schranke (Nr. 423 §7) im Graphchart jedes
   Kernpunkts auf Λ eine Berührordnung r(k) > |Z ∩ Λ| − 1. f weicht dann bei k von der Tangente erst
   in hoher Ordnung ab.
3. Nach Lemma F laufen höchstens p − 1 freie Geraden ℓ_z durch einen Punkt.

Der fehlende Schritt ist ein Satz der Art „hat Z zwei schwere Geraden (oder viele Kerntripel durch
einen Punkt), so ist K vom Typ §3“. Mit Punkt 2 hieße das: Hohe Berührordnung an zwei verschiedenen
K-Punkten in zwei Graphcharts erzwingt p − 1 kollineare K-Punkte. Das ist eine Frage über
Permutationspolynome der Form H_{a,c} aus Nr. 423 §7 bei mehreren (a,c) zugleich. Einen Beweis habe
ich nicht. Die Rechnungen (5.1–5.4) zeigen außerhalb des Typs §3 nur das sporadische p = 17 mit
R(Z) > p/4. Vermutung B\* ist daher gut gestützt, aber unbewiesen.

**Vorschlag für den nächsten Schritt.** (a) Vermutung B\* für Tangenten-Schwergeraden: zwei
Kernpunkte z₁, z₂ auf derselben Tangente durch k ∈ K mit hoher Berührordnung, Ansatz über die
Hermite-Bedingungen von H_{a,c} für die Ordnungen 2, …, r. (b) Exhaustive Suche nach K mit R(Z) > p/4
für p = 11, 13 per Rückverfolgung mit vorgegebener schwerer Kerngeraden (lokal, ohne volle
Aufzählung der p^{p−2} Graphen).

---

```
HANDOVER
branch: claude/adoring-ritchie-gwqlg6 (Basis main @ 747e5ab)
target: Lemma Z, (St*) Raummodell, Restfall nach Nr. 423 (Kernstruktur)
files: 1 Doku + scripts/fernziel/lemma_z_kern_struktur/ (kern.py, klein_exhaustiv.py, familien.py, halbkegel.py, kegel_clique.py, anneal.c, pruefe_kandidaten.py, wsuche.c, wschicht.py, run_all.sh, SHA256SUMS, 7 ref) neu / 0 geaendert / geschuetzte Pfade: leer
verdict: Restfall nicht ganz geschlossen; Strukturvermutung (Teil 2.3) widerlegt (Satz H, Bogen mit (p+1)/2 Kernpunkten); neuer Satz B schliesst alle K mit R(Z) <= p/4 (u. a. Boegen, ZL mit b <= sqrt(p)/2); Rest (R*) = zwei schwere Kernstrukturen
counterexample: keiner; alle gefundenen W-Schichten an Extrembeispielen eben, tau_W = d
deviations: keine; RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag); Literatur nur Abstracts/Sekundaerzitate (Netz gesperrt)
unverified: GSS Kor. 3.5, Bruen/Blokhuis q-1, Segre-Korchmaros (Z*); Satz B Schluss tau_W = d nur asymptotisch (Satz I, nicht effektiv); Vermutung B*
repro: sh scripts/fernziel/lemma_z_kern_struktur/run_all.sh (ca. 7 min, 4 Kerne, rc 0, 7/7 Referenzen)
decision_question: Satz H und Satz B als Nachtrag zur Gegenlese geben (andere Modellfamilie), und Vermutung B* als naechsten Auftrag?
```
