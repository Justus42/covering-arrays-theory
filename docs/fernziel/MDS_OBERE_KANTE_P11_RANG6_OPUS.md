# Obere MDS-Kante p = 11 – Rang 6 im Halbkreuzproblem über Dreierrahmen

27.12.2026 · Opus · Branch `claude/gifted-mendel-euhksg` (Basis `main @ f349059`) · Theorie außerhalb der Stufen, **Gegenlese aus anderer Modellfamilie ausstehend**.
[Programme, Referenzausgabe, Laufzeiten](../../scripts/fernziel/mds_obere_kante_p11_rang6/) · Vorgänger: [Rang 5](MDS_OBERE_KANTE_P11_RANG5_OPUS.md) (Nachtrag 309), [Gegenlese Dot](GEGENLESE_RANG5_DDMAX_DOT.md) (Nachtrag 312)

Belegarten: **H** = Handbeweis in diesem Bericht, **R** = Rechnung mit eigenem Programm, **L** = Eingang aus Literatur oder fremdem Bericht, hier nicht geprüft.

## Ergebnis zuerst

{{ERGEBNIS}}

## 0. Vorab: Korrektur am Rang-5-Ordner (Nachtrag 312, A.4)

In `rang5.c` stand die Löschschleife des Gradfilters außerhalb von `if (rule_k)`. Jetzt stehen Gradberechnung und Löschung im selben Block. `run_all.sh` lief neu (43 min Wandzeit, 3 278 CPU-s im Rang-5-Teil). Die Abschnitte 0–6 der Referenzausgabe sind byteweise gleich der alten, Abschnitt 7 ist korrigiert (R):

| Regeln am Kandidatenraum von Anker 3 | Ergebnis |
|---|---|
| D allein | Anker bleibt, 68 741 Restpaare |
| G allein | **Anker fällt** |
| S allein | Anker bleibt, 68 841 Restpaare |
| D, S, Grad (ohne G) | Anker bleibt, 68 741 Restpaare |
| alle | Anker fällt |

Das sind genau Dots Zahlen. §5.1 des Rang-5-Berichts ist berichtigt, Referenzausgabe, Laufzeit und `SHA256SUMS` sind erneuert. Das Rang-5-Ergebnis hängt an G allein und bleibt bestehen.

## 1. Rahmen und Bezeichnungen

Wie im [Rang-5-Bericht](MDS_OBERE_KANTE_P11_RANG5_OPUS.md) §1: W = summenfreie Formen auf Z₁₁ modulo Konstanten, dim W = 9, mit der nichtausgearteten Form ⟨λ, μ⟩ = Σλᵢμᵢ. A ist die Menge der aktiven projektiven Permutationsrichtungen, U = ⟨A⟩, r = dim U. Alle Permutationen sind isotrop. Regeln (Astra §3, gegengelesen): Differenzregel (D), gewichtete Summen (G), Summenregel (S), Breitenlemma. Aus dem Rang-5-Bericht übernommen und von Dot gegengelesen (Nachtrag 312, „hält“): Lemma W (ab r ≥ 5 gibt es ein nichtorthogonales aktives Paar), Lemma B⁺ (starke Breite), Lemma F (550 Forderungen eines nichtorthogonalen Paares mit geschlossener Formel).

Anker: Ein nichtorthogonales aktives Paar kleinster Bahnnummer k, normiert zu X = id, y = Vertreter von k, L = ⟨X, y⟩. Kandidaten wie bei Rang 5: z ⊥ X oder Bahn(X, z) ≥ k, ebenso für y; Kandidatenpaare: orthogonal oder Bahn ≥ k.

## 2. Was der Witt-Index und die Paare zusätzlich erzwingen

### 2.1 Lemma R1: Ersatzpaare sind nichtorthogonal

**Lemma R1.** Sei (a, b) ein nichtorthogonales aktives Paar und (u, v) ein Paar, das eine Forderung (D, m) von (a, b) im Sinn von Lemma F erfüllt. Dann gilt für die D-normierten Vertreter u_D·v_D = a_D·b_D ≠ 0. Insbesondere ist (u, v) nichtorthogonal, und als aktives Paar hat es eine Bahnnummer ≥ k.

*Beweis (H).* Die Konstanten liegen im Radikal der Form auf den summenfreien Formen, also ist Q(w) = w·w auf W wohldefiniert, und alle Permutationen sind isotrop. Gewichtete Summe: (1−σ)u_D + σv_D = (1−σ)a_D + σb_D mit σ ≠ 0, 1. Anwenden von Q gibt 2σ(1−σ)·u_D·v_D = 2σ(1−σ)·a_D·b_D. Differenz: u_D − v_D = ±(a_D − b_D) gibt −2u_D·v_D = −2a_D·b_D. ∎

Das Paar, das eine Forderung erfüllt, ist also selbst ein nichtorthogonales aktives Paar, mit eigenen 550 Forderungen. Hier setzt Dots Vorschlag an (Gegenlese Teil 2, Punkt 1).

### 2.2 Lemma R2: der Dreierrahmen

Sei (u, v) ein aktives Paar, das eine Forderung (D₀, m₀) des Ankers erfüllt. Dann liegen u, v außerhalb von L, in derselben Gruppe modulo L, und v ∈ π := ⟨X, y, u⟩ (Lemma F a). π ist dreidimensional, projektiv eine Ebene.

**Lemma R2.** (a) X, y, u, v sind vier Punkte von π, keine drei auf einer Geraden. (b) Entweder ist die Form auf π nichtausgeartet; dann liegen die vier Punkte auf dem Kegelschnitt der isotropen Punkte von π, und **alle sechs Paare sind nichtorthogonal**. Oder π hat ein Radikal ⟨w⟩ mit w isotrop; dann sind die isotropen Punkte von π die beiden Geraden ⟨X, w⟩ und ⟨y, w⟩, u und v liegen auf verschiedenen dieser Geraden, und **genau vier der sechs Paare sind nichtorthogonal** ({X, y}, {u, v} und die beiden „Kreuzpaare“).

*Beweis (H).* (a) u ∉ L. Läge v auf der Geraden Xu, so wäre die Gerade uv gleich Xu und träfe L in X. Die Gerade uv trifft L aber in m₀ ≠ X, y. Ebenso für yu, Xv, yv. (b) L ist eine hyperbolische Gerade, denn X·y ≠ 0. Also π = L ⊥ ⟨w⟩ mit w ∈ π ∩ L^⊥. Es ist Q(αX + βy + γw) = 2αβ(X·y) + γ²Q(w). Für Q(w) ≠ 0 ist π nichtausgeartet; der Witt-Index eines nichtausgearteten dreidimensionalen Raums ist 1, also sind zwei verschiedene isotrope Punkte nie orthogonal. Für Q(w) = 0 ist w das Radikal, und die isotropen Punkte sind αβ = 0, also die Geraden ⟨X, w⟩, ⟨y, w⟩; beide sind total isotrop. Lägen u, v auf derselben, so träfe uv die Gerade L in X oder y. Mit u = X + sw, v = y + tw gilt X·u = 0, y·v = 0, X·v = y·u = X·y ≠ 0, u·v = X·y ≠ 0. ∎

R: Im Selbsttest (30 zufällige Rahmen) kommen beide Fälle vor, 19 mit sechs und 11 mit vier nichtorthogonalen Paaren. Im vollen Lauf ist die Verteilung in `ausgabe.txt` je Anker angegeben.

**Was der Witt-Index bei Rang 6 sonst liefert.** U^⊥ ∩ W hat Dimension 3, das Radikal von U also Dimension ≤ 3, und total isotrope Teilräume von U haben Dimension ≤ 4. Über Lemma W hinaus habe ich daraus keine weitere Einschränkung gewonnen, die die Erzeugung verkürzt. Der Hebel ist R1 mit R2: Ein Rahmen trägt vier oder sechs nichtorthogonale aktive Paare, also 2 200 bzw. 3 300 Forderungen statt 550.

### 2.3 Lemma F′: Rahmenformel

Für ein nichtorthogonales Rahmenpaar (a, b), einen der zehn Punkte m ∈ ab \ {a, b} und ein D verlangt Lemma F ein weiteres aktives Paar (u′, v′) ≠ {a, b}, dessen Gerade durch m geht. Entweder liegen u′, v′ beide in π, oder beide außerhalb, mit demselben Bild modulo π (die Kombination liegt in π).

**Lemma F′.** Schreibe m = αa + βb = γu′ + δv′ mit festen Vektorvertretern. (u′, v′) erfüllt die Forderung (D, m) von (a, b) in einer seiner beiden Ordnungen genau dann, wenn

  β·b(D) = γ·u′(D)  oder  β·b(D) = δ·v′(D).

*Beweis (H).* Fall m(D) ≠ 0: m_D = m/m(D) = (1−σ)a_D + σb_D mit σ = βb(D)/m(D), und ebenso m_D = (1−τ)u′_D + τv′_D mit τ = δv′(D)/m(D), 1−τ = γu′(D)/m(D). Die Ordnung (u′, v′) passt bei τ = σ, die Ordnung (v′, u′) bei 1−τ = σ. Fall m(D) = 0: dann αa(D) = −βb(D) und γu′(D) = −δv′(D), also m = αa(D)(a_D − b_D) = γu′(D)(u′_D − v′_D). Verlangt ist u′_D − v′_D = ±(a_D − b_D), also γu′(D) = ±αa(D). Das Vorzeichen + heißt γu′(D) = −βb(D), d.h. δv′(D) = βb(D); das Vorzeichen − heißt γu′(D) = βb(D). ∎

Für das Ankerpaar (a, b) = (X, y) und Paare derselben Gruppe modulo L ist das die Formel aus Rang 5, Lemma F b. R: `rang6 selbsttest` vergleicht F′ mit der direkten Regelrechnung (alle σ, beide Ordnungen, Differenzen, alle 55 D, alle nichtorthogonalen Rahmenpaare): **12 000/12 000** äußere Paare, **188/188** innere Paare, **6 000/6 000** Paare gegen die Rang-5-Formel, Zerlegung modulo π für alle 362 880 Permutationen in 30 Rahmen richtig.

## 3. Erzeugung und ihre Vollständigkeit

Angenommen, r = 6 (bzw. r = 5 für die Kontrolle). Nach Lemma W gibt es nichtorthogonale aktive Paare; normiere eines kleinster Bahn k zu (X, y).

1. **Stufe 1 (Ankerforderung).** Für jedes Kandidatenpaar derselben Gruppe modulo L berechnet `pair_mask` (Lemma F b, exakt) die erfüllten Ankerforderungen. r₀ sei die Forderung mit den **wenigsten erfüllenden Kandidatenpaaren**. Ein tatsächliches aktives Paar (u, v) erfüllt r₀ (Lemma F a). Es besteht aus Kandidaten, liegt in derselben Gruppe modulo L und ist nach R1 nichtorthogonal mit Bahn ≥ k, also ein zulässiges Kandidatenpaar. Die Schleife läuft über **alle** Kandidatenpaare, die r₀ erfüllen. Gegenüber Rang 5 wird hier über ein Paar, nicht über eine Gruppe verzweigt.
2. **Symmetrie.** Sei Stab die Untergruppe der Stellenpermutationen, die {X, y} projektiv festhält (bis zu 20 Elemente, meist 1, 2 oder 4). Kandidaten, Kandidatenpaare, Forderungen, Regeln und die Breitenschranke sind unter Stab äquivariant. Ein Rahmen F wird übersprungen, wenn ein s ∈ Stab ihn auf einen Rahmen der Liste mit kleinerem Schlüssel abbildet. Die Suche an s(F) findet genau die Bilder der Räume der Suche an F, also mit demselben Prüfergebnis. Eine Kette solcher Verweise endet bei einem bearbeiteten Rahmen, weil die Schlüssel fallen.
3. **Stufe 2 (Rahmen).** π = ⟨X, y, u⟩ ⊆ U, mit den aktiven Punkten X, y, u, v. Für jedes nichtorthogonale Rahmenpaar und jede seiner 550 Forderungen gibt es ein erfüllendes aktives Paar (Lemma F a für dieses Paar). Liegt es in π, so ist es ein Paar aus Kandidaten in π. Forderungen, die ein solches Kandidatenpaar in π erfüllt, werden gestrichen (das schwächt nur). Die übrigen Forderungen REQ müssen von Paaren außerhalb π in derselben Gruppe modulo π erfüllt werden. Gruppen sind die Bilder in P(W/π) ≅ PG(5, 11). Die Maske einer Gruppe ist die Menge der REQ-Forderungen, die ein Kandidatenpaar der Gruppe nach F′ erfüllt (Obermenge der wahren Erfüllung). Hat eine Forderung keine Gruppe, ist der Rahmen erledigt („sofort tot“).
4. **Stufe 3 (Quotient).** U/π ist bei Rang 6 eine Ebene Π, bei Rang 5 eine Gerade in PG(5, 11). Π enthält für jede Forderung aus REQ eine Gruppe mit dieser Forderung.
   - r₀′ sei die REQ-Forderung mit den wenigsten Gruppen; Π enthält eine Gruppe a aus deren Pool, die Schleife läuft über alle.
   - **Rang 5:** Deckt a alles, ist ⟨π, a⟩ eine Hyperebene von U mit dem aktiven Punkt X; nach B⁺ liegen ≥ 6 aktive Punkte außerhalb, alle in derselben Klasse modulo ⟨π, a⟩. Jede Klasse mit ≥ 6 Kandidaten liefert einen Raum. Sonst läuft die Endstufe (unten) über die Geraden durch a.
   - **Rang 6:** Deckt a alles, bricht das Programm mit Meldung ab (nicht behandelt; im Lauf **{{AFULL}}** Mal). Sonst sei r₁ die seltenste von a nicht gedeckte Forderung; Π enthält eine Gruppe b ≠ a aus deren Pool. Die Vereinigung der Masken auf der Geraden ab hängt nur von der Geraden ab, also wird jede Gerade einmal besucht. Deckt die Gerade alles, ist ⟨π, a, b⟩ eine Hyperebene von U mit X; B⁺ liefert wie oben die Klassen mit ≥ 6 Kandidaten. Sonst läuft die Endstufe über die Ebenen durch ab.
   - **Endstufe (exakt).** Gegeben ein Unterraum R des Quotienten (Punkt a oder Gerade ab) mit Maskenvereinigung u, gesucht sind alle c mit ⟨R, c⟩ deckt REQ. Für jede von u nicht gedeckte Forderung r muss eine Gruppe aus pool(r) in ⟨R, c⟩ \ R liegen, also denselben Schlüssel modulo R haben wie c. Das Programm schneidet die Schlüsselmengen der seltensten fehlenden Forderungen, solange das billiger ist als die Einzelprüfung. Danach prüft es jeden verbliebenen Schlüssel einzeln über alle noch fehlenden Forderungen und zur Sicherheit über die volle Maskenvereinigung. Weil Π ⊇ R alles deckt, ist Π unter den gefundenen Räumen.
5. **Prüfung.** P = alle Permutationen von U (aus π und den Gruppen von Π), Ecken = X, y und Kandidaten in U. Fixpunkt wie bei Rang 5 (D, G alle 55 D, S, Grad ≥ 9). Fällt X, y oder das Paar (X, y), ist der Raum erledigt; das Programm bricht dann sofort ab (früher Abbruch, sonst gleicher Fixpunkt). Sonst müssen alle sechs Paare aus {X, y, u, v} überleben (alle vier sind aktiv), danach Rang 6 und volle Breite der Überlebenden. Das Ergebnis je Raum wird je Anker zwischengespeichert, weil der Fixpunkt nicht vom Rahmen abhängt.

Damit liegt jeder mögliche aktive Spann vom Rang 6 bis auf Symmetrie in der Erzeugung, und jeder erzeugte Raum wird vollständig geprüft. Die Kandidatenauswahl schwächt keinen Test, weil P die volle Permutationsmenge ist.

## 4. Größenabschätzung vor der Rechnung

Zuerst Einzelanker, dann jede 40. nichtorthogonale Bahn (`rang6 stichprobe 6 40`, nur Erzeugung, ein Kern, Xeon 2,8 GHz):

| Fassung | Stichprobe | Hochrechnung |
|---|---:|---:|
| 1. Fassung: Ebenen ⟨a, b, c⟩ wie bei Rang 5, je 121 Maskenzugriffe | 1 040 s | **41 600 CPU-s ≈ 11,6 CPU-h** (über der Grenze) |
| 2. Fassung: Endstufe über Schlüsselschnitte, Tabellen statt Schleifen | – | Anker 1: 150 s statt 252 s |
| 3. Fassung: zusätzlich Symmetrie Stab({X, y}) | 467 s | **18 700 CPU-s ≈ 5,2 CPU-h** |

Dazu kommen die Raumprüfungen. Die Stichprobe enthielt keinen Kandidatenraum. An Anker 3 (nicht in der Stichprobe) gibt es eine bekannte Familie: Rahmen im ungeraden Raum U_odd erzeugen alle Rang-6-Räume über U_odd mit einer Klasse von ≥ 6 Kandidaten. Ein Vorlauf am Rahmen (25213, 6788) ergab 291 solche Räume, 277 davon in 1 237 s geprüft (≈ 4,5 s je Raum), alle „Anker fällt“. Schätzung gesamt ≈ 5,6 CPU-h, also **unter 8 CPU-h**: Die volle Rechnung lief. Mit der 1. Fassung hätte ich nach der Abbruchregel nicht voll gerechnet.

Die Rang-5-Kontrolle mit derselben Erzeugung: Hochrechnung 7 480 CPU-s.

## 5. Rechnung und Ergebnis

{{RECHNUNG}}

## 6. Kontrollen

| Kontrolle | Ergebnis | Belegart |
|---|---|---|
| Selbsttest Zerlegung modulo π (30 Rahmen × alle Permutationen) | 10 886 400/10 886 400 | R |
| Selbsttest Rahmenformel F′ gegen direkte Regelrechnung | außen 12 000/12 000, innen 188/188, Ankerblock gegen Rang-5-Formel 6 000/6 000 | R |
| Gepflanzt, Rang 6: Forderungen := Vereinigung der Masken einer zufälligen Ebene im Quotienten | Anker 600: 10/10, Anker 300: 5/5 direkt gefunden | R |
| Gepflanzt, Rang 6, Zweig „Gerade deckt alles“ | 10/10 über diesen Zweig | R |
| Gepflanzt, Rang 6, Zweig „Gruppe deckt alles“ | 10/10 erkannt | R |
| Gepflanzt, Rang 5: Gerade; Zweig „Gruppe deckt alles“ (Hyperebene) | 10/10 und 5/5 bzw. 10/10 | R |
{{KONTROLLEN}}

## 7. Einordnung und nächste Schritte

{{EINORDNUNG}}

## 8. Reproduktion

```bash
cd scripts/fernziel/mds_obere_kante_p11_rang6
sha256sum -c SHA256SUMS
bash run_all.sh            # zwei Prozesse; NPROC=4 bash run_all.sh fuer vier, gleiche Ausgabe
RANG6=0 bash run_all.sh    # nur Selbsttest, Kontrollen, Rang-5-Kontrolle
```

C99 (gnu99) und Python 3, nur Standardbibliotheken, kein Solver, feste Seeds (Selbsttest 20261228, Kontrollen 1–7). Die Ausgabe ist deterministisch, enthält keine Zeiten und hängt nicht von der Prozesszahl ab (`zusammenfassung.py` sortiert die Blöcke je Anker). Einzelanker: `rang6 anker 6 k`, nur Erzeugung: `rang6 schaetz 6 k`, Hochrechnung: `rang6 stichprobe 6 40`, einzelner Rahmen mit Prüfung: `rang6 raum 6 k u v`. Umgebungsvariablen: `FORTSCHRITT=1` (Fortschritt auf stderr), `REGELN=DGSK` (Regelauswahl), `PERMLISTE=1` (Permutationslisten der Räume).

## 9. Offene Punkte für die Gegenlese

{{OFFEN}}

## HANDOVER

```text
{{HANDOVER}}
```
