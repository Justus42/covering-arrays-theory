> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 13:47
> - Batch: Auftrag claude:msgbatch_01Fp6Ssm3tFLHkgTeKujXXCA, abgegeben 09.12.2026, 13:35, fertig 09.12.2026, 13:38
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 208.653 · Ausgabe 8.715 (davon Denken 2.639)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,01 US-$ (Eingabe 208.653 × 4 $/M, Ausgabe inkl. Denken 8.715 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 208.636 Tokens (Ursprung: Eingabe 80.636, Ausgabe 128.000), gemeldet 208.653
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

**Ergebnis.**
- Ich habe kein Argument, das Lemma Z beweist, und keine Bauweise.
- Neu ist eine exakte Paaridentität (II), der Fourier-Zwilling von (I). Sie geht bei `d = Θ(q^{q−2})` wieder in derselben Ordnung auf; die Paarebene allein (Delsarte-LP) entscheidet Lemma Z also nicht.
- (II) macht aus den drei Resttermen `n₀, qP₁, G` eine einzige nichtnegative Spektralgröße `Q̂` und liefert ein scharfes Kriterium dafür, was eine Gegenfolge leisten müsste.
- Drei Ansätze: spektrale Stabilität (robuster Bush), Korang-Leiter mit Polynommethode, Parallelkorrelation in `r`-Schnitten.
- Alles ist Handrechnung aus diesem Durchgang, nicht gegengelesen, kein Code.

## Vorab: die Paaridentität

Notation: `f = 1_S`, `D_i` = Zahl geordneter Paare in `S` mit Hamming-Abstand `i`, `a_k = Σ_{wt(u)=k} |f̂(u)|²`. Für einen Charakter `u` sei `τ(u)` die Zahl seiner Nullkoordinaten (das Gegenstück zum Typ `t(x)`). `M = N(q^n − N)` ist die Spektralmasse ohne `u = 0`.

**Identität (II). Status: Skizze** (MacWilliams, zwei Handkontrollen). Für jede Menge `S ⊆ [q]^{q+2}`, ob echt oder nicht, gilt

`B·(D₁ + D₂) = N·[(q−1)B + C(q+1,2)·d] + Q̂`, mit `Q̂ = Σ_{u≠0} |f̂(u)|²·C(τ(u)−1, 2) ≥ 0`.

- Das Gewicht ist 1 bei `τ = 0`, 0 bei `τ ∈ {1,2}` und `C(τ−1,2)` ab `τ = 3`.
- Grund: Der Eigenwert der Kugel vom Radius 2 ist `λ(τ) = q²·C(τ−1,2) − C(q,2)`. (II) ist also die Hoffman-Bilanz des Abstand-≤2-Graphen mit exaktem Defekt `Q̂`.
- Handkontrollen: K2 (`Q̂ = a_{q+2} = M`) und der ganze Würfel (`Q̂ = 0`) gehen exakt auf.

**Identität (III). Status: Skizze.** Ohne wiederholte Geraden (`D₁ = 0`) ist jede Fläche eine partielle Permutation, also `D₂ = X`. Mit (I) folgt

`n₀ + qP₁ + G = (J+q−1)·d + C(q+1,2)·d²/B + Q̂/B`.

- Am `q = 5`-Array (dort ist `D₁ = 0`): `X = 59 250 = D₂` stimmt (`12 375·2 + 5 250·6 + 250·12`).
- Links steht `0 + 39 375 + 14 125 = 53 500`, rechts `34 200 + Q̂/B`. Also wäre `Q̂/B = 19 300`, das sind `Q̂ ≈ 1,24·qB² ≈ 0,19·M`. Das ist nur ein Konsistenztest des Vorzeichens, keine unabhängige Prüfung.
- Mit wiederholten Geraden kommt links `D₁ + Rep` dazu, mit `Rep = D₂ − X ≥ 0`. Eine Schranke für `Rep` habe ich nicht.

**Typform. Status: Skizze.** Mit `e_T = f_T − 1` (Überschussfunktion der Orientierung `T`) gilt außerdem

`Σ_T Σ_{u⊆T, u≠0} |ê_T(u)|²·2/τ(u) = N·[(q−1)B − (q+1)d] + a_{q+2} + q^{n−1}·D₁`,
`Σ_T Σ_{u⊆T, u≠0} |ê_T(u)|² = B·Σ_F (m_F−1)² − J·d²`.

Das ist K3′ auf der Fourier-Seite: `2/t(x)` wird `2/τ(u)`, `n₀` wird `a_{q+2}`, und `X` wird `Σ(m_F−1)²`.

**Folgen. Status: Skizze, im Fall `D₁ = 0`.**
- Bei `d ≤ Cq^{q−2}` ist `X ≤ qJd`, also `Q̂ ≤ (C/2 − 1 + o(1))·qB²`. Das ist `O(M/q)`.
- Die Masse bei `τ ≥ 2` ist höchstens `B·Σ(m−1)² ≤ B·X`, also auch `O(M/q)`.
- Zusammen: `1_S − q^{-2}` liegt bis auf einen Anteil `O(C/q)` der Spektralmasse auf Charakteren mit genau einer Nullkoordinate. Es ist also fast eine Summe `Σ_i g_i(x_{−i})`.
- Umgekehrt gibt `Q̂ ≥ γ·qB²` die Konstante `d/q^{q−2} ≥ 2(1+γ) − o(1)`. `ω` folgt genau dann, wenn `Q̂/(qB²) → ∞` erzwungen wird.

**Warum das allein nicht kippt. Status: Skizze.** `Q̂` hat natürliche Größe `Θ(qB²)`, dieselbe Ordnung wie die Schwelle. Das Delsarte-LP sieht keine Verletzung: Mit fast aller Masse auf Gewicht `q+1` bleiben alle `D_i ≥ 0` (überschlagen, nicht ausgerechnet). Der Weg über LP auf der Abstandsverteilung ist damit für `ω` geschlossen.

## Ansatz 1: Robuster Bush (Stabilität der Hoffman-Bilanz)

**Kernidee. Status: Vermutung.**
- (II) mit `Q̂ = 0` und `d = 0` wäre ein OA der Stärke `q`; das verbietet Bush.
- Eine Gegenfolge zu `ω` ist eine 0/1-Funktion der Dichte `q^{-2}`, deren Spektrum bis auf den Anteil `O(C/q)` im Raum `V₁` (`τ = 1`) liegt.
- Gesucht ist ein Stabilitätssatz nach Art von Friedgut oder FKN für diesen Eigenraum: „nahe an `V₁` und boolesch ⇒ nahe an einem exakten booleschen Element von `V₁`“.

**Größe zweiter Ordnung.** `Q̂` und die Spektralmasse nach `τ`. Der Schritt darüber hinaus braucht `f² = f`, also dritte oder vierte Momente (Faltungsidentität oder Hyperkontraktivität). Auf Paarebene ist die Aussage ausgeschöpft.

**Was kippen soll.**
- In (II) muss `a_{q+2}` höchstens `(C/2−1)·qB²` sein. Bei gleichmäßiger Verteilung auf die hohen Gewichte wäre es etwa `M/2 ≈ q²B²/2`.
- Die Gegenfolge muss das Vollgewichtsspektrum also um den Faktor `q/(C−2)` unter den generischen Wert drücken.
- Exakte boolesche Elemente von `V₁` haben konstante `q`-Marginale; mit Index 1 gibt es keine.
- Jeder Stabilitätssatz, der weniger als einen Faktor `q` verliert, gäbe `ω`.

**Schwäche.** FKN-artige Sätze sind bei Dichte gegen 0 heikel, und `V₁` ist kein Niedriggradraum. Ich kenne keinen passenden Satz und behaupte keinen.

**Erster Schritt (Rechnung, klein).** An beiden Arrays, an K2 und an Zufallsmengen (`q = 3, 4`):
- Abstandsverteilung `D_i` zählen, `a_k = Σ_i D_i·K_k(i)` exakt ganzzahlig.
- (II), (III) und die Typform prüfen.
- Ausgeben: `Q̂/(qB²)`, `a_{q+2}/M`, Massenanteil bei `τ = 1`, `Rep`.
- Dazu ein Lemma: `Rep + D₁ ≤ c·q²·(nd − P₁)` oder ein Gegenbeispiel.

**Erfolgsaussicht.** Erster Schritt: hoch, weil es eine Identitätsprüfung ist. Für `ω`: gering, weil der Stabilitätsschritt im dünnen Bereich offen ist und auf Paarebene nur Konstanten folgen.

## Ansatz 2: Korang-Leiter mit Polynommethode (zugleich die Bauweisen-Frage)

**Kernidee. Status: Skizze.**
- Periodische Mengen: `Λ: F_q^{q+2} → F_q^s` linear mit Spalten `λ_1,…,λ_{q+2}`, paarweise unabhängig; `S = Λ^{-1}(W)`.
- `S` ist echt genau dann, wenn `W` jede Nebenklasse jeder Ebene `⟨λ_i, λ_j⟩` trifft.
- Dann ist `d = δ·q^{q+2−s}` mit `δ = |W| − q^{s−2}`. `d = O(q^{q−2})` heißt `δ_s(q) = O(q^{s−4})`.
- Nach Fable B2 ist `s ≤ 4` zu teuer. Die erste offene Sprosse ist `s = 5`: `W ⊂ F_q^5` mit `|W| = q³ + O(q)`.
- Lemma Z verlangt `δ_5(q)/q → ∞`. Eine Bauweise müsste `δ_5 = O(q)` liefern.

**Größe zweiter Ordnung.** (II) vererbt sich auf `W`: Es treten nur Charaktere `u = Λᵀv` auf, und `τ(u) = #{i : ⟨v, λ_i⟩ = 0}`. Liegt `Λ` auf der rationalen Normkurve, so ist `v` ein Polynom vom Grad ≤ 4 und `τ` seine Nullstellenzahl auf `P¹(F_q)`. Die Vorgabe für eine Bauweise lautet dann: `Ŵ` muss bis auf den Anteil `O(1/q)` auf Quartiken mit genau einer oder zwei Nullstellen sitzen.

**Was kippen soll.**
- Auf der untersten Sprosse `s = 3` mit `Λ` als Bogen (Hyperoval, `q` gerade) gilt: Die Projektion von `W` längs `λ_i` muss alle Geraden von `AG(2,q)` in allen `q+1` Richtungen treffen. Jamison gibt `|W| ≥ 2q−1`, also `δ_3 ≥ q−1`.
- Zählung gibt dort nur `δ_3 ≥ 1`. Der fehlende Faktor `q` kommt genau aus der Polynommethode.
- Dieselbe Mechanik (Rédei-Polynome, Richtungen, Alon–Füredi) ist für `s = 5` in fester Dimension ansetzbar, wo Zählung `δ_5 ≳ 3q` gibt.

**Schwäche.** Der Fall beliebiger `S` ist `s = q+2`. Ein Beweis je Sprosse ist nicht uniform. Für ungerades `q` gibt es keinen `(q+2)`-Bogen; der Jamison-Schluss braucht dann eine Fassung für Teilmengen der Richtungen.

**Erster Schritt (drei kleine Teile).**
1. Lemma ausschreiben: `δ_3(q) ≥ q−1` für Bögen.
2. Prüfen, ob `CA(4250;5,7,5)` periodisch vom Korang 4 ist. Dafür spricht `4250 = 34·5³`; das ist eine Vermutung. Falls ja: `(W, Λ)` mit `|W| = 34 = q² + 9` herausziehen und `Ŵ` nach `τ(v)` tabellieren.
3. Ganzzahliges Programm für `δ_5(4)` und `δ_5(5)`, mit `Λ` = Rahmen bzw. Normkurve plus Punkt (1 024 bzw. 3 125 Variablen). Ein Wert `δ_5(5) < 45` unterböte nebenbei 4250.

**Erfolgsaussicht.** Mittel: Das Modellproblem ist endlich, scharf gestellt und hat auf der untersten Sprosse einen nachweislichen Faktor `q`; die Übertragung auf alle Koränge ist offen.

## Ansatz 3: Parallelkorrelation des Überschusses (`r`-Schnitte, `r ≥ 4`)

**Kernidee. Status: Vermutung.**
- Behrend schließt nur Argumente im 3-Schnitt aus.
- In einem `r`-Schnitt durch eine reine wertvolle Fläche `F` zerfällt `S` in `q²` Quermengen `S_{αβ} ⊂ [q]^{r−2}`, eine je Zelle der Ebene von `F`.
- Über jeder Typ-2-Gitterzelle meidet `S_{αβ}` die Hamming-Kugel vom Radius 1 um den Fußpunkt, muss aber jede 2-Fläche durch ihn treffen.
- Frage: Erzwingt das Überschuss in Flächen, die zu `F` parallel sind und Querabstand ≤ `r−2` haben? Gesucht ist `κ_r(m)`, der Mindestüberschuss eines `r`-Schnitts mit reiner Fläche der Größe `m`.

**Größe zweiter Ordnung.** `R_T(δ) = Σ_{dist(z,z')=δ} e_T(z)·e_T(z')`, die Paarkorrelation des Überschusses paralleler Flächen. Die Typform oben ist genau eine gewichtete Summe `Σ_δ Φ(δ)·R_T(δ)`, mit `Φ(1) < 0` und `Φ(2) > 0` (überschlagen).

**Was kippen soll.**
- Für vereinzelte Atome ist der Fourier-Wirkungsgrad `≈ 2/e` (Poisson-Verteilung von `τ−2`). Dann verlangt die Typform `Σ(m−1)² ≥ (e/2)(q−1)N`. Das ist eine Konstante, kein Faktor `q`.
- Ein wachsender Faktor entstünde nur, wenn Reinheit positive Korrelation im Abstand 1 erzwingt (Blöcke wie im `q = 5`-Array). Die schiebt Masse zu großem `τ` und senkt den Wirkungsgrad gegen 0.
- Ob Reinheit das erzwingt, weiß ich nicht.

**Schwäche. Status: Skizze.** Für `r ≤ q+1` gibt es exakte OA im Schnitt. Meine Handskizze für `r = 4` endet bei lateinischen Bedingungen: `m` Zeilen und `m` Spalten sind Permutationsmatrizen durch einen gemeinsamen Punkt. Für `μ ≤ 1/2` sehen sie erfüllbar aus. Wenn `κ_4(m) = m−1` gilt, bricht der Ansatz an dieser Stelle; entschieden habe ich es nicht.

**Erster Schritt (Modellrechnung).**
- `κ_4(m)` und `κ_5(m)` für `q = 5, 7` und alle `m` per ganzzahligem Programm (`[q]^4` hat 625 bzw. 2 401 Zellen).
- An beiden Arrays `R_T(1)` und `R_T(2)` messen und den Wirkungsgrad `Σ|ê_T|²·(2/τ) / Σ|ê_T|²` je Orientierung ausgeben.
- Abbruch: Ist `κ_4(m) = κ_5(m) = m−1` für `m ≤ q/2`, den Ansatz schließen.

**Erfolgsaussicht.** Gering: Es spricht mehr dafür, dass die lokale Erzwingung schon bei `r = 4` leer ist, und ohne sie bleibt nur die Konstante `e/2`.

## Reihenfolge

Zuerst die Rechnung aus Ansatz 1: Sie kostet Minuten, prüft die Identitäten (II) und (III), auf denen alle drei Ansätze stehen, und liefert die Spektralvorgabe, an der Ansatz 2 als nächster, aussichtsreichster Schritt hängt.
