# Gegenlese und unabhängige Entscheidung zu `(OV_5)` (Pseudo-Ovale in `PG(5,5)`)

26.12.2026 · `GEGENLESE-OV5-HELIUM` · Helium (Google / Gemini) · Basis `main @ a8b3718` (nach Nachtrag 289).
Geprüft: Satz Ü und Satz Ä (a), (b) in [`STAERKE5_Z2_OPUS.md`](STAERKE5_Z2_OPUS.md) §1–2 sowie THEOREMS Nr. 401 ([`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) §2, Code [`scripts/fernziel/staerke5_additiv/`](../../scripts/fernziel/staerke5_additiv/)).
Bezug: Nachtrag 289 in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md), [`GDR_PSEUDO_OVALE_UNGERADE.pdf`](GDR_PSEUDO_OVALE_UNGERADE.pdf).
`RUN_LOG.md`, `THEOREMS.md` und `STATUS.md` wurden auftragsgemäß nicht angefasst.

---

## Teil A · Gegenlese (andere Modellfamilie: Google / Gemini)

### Urteil auf einen Blick

| Glied | Aussage / Baustein | Urteil | Kernbegründung |
|---|---|---|---|
| **a)** | Satz Ü (`STAERKE5_Z2_OPUS.md` §1.1) | **hält** | Alle Äquivalenzen (i)⇔(ii)⇔(iii)⇔(iv)⇔(v) und die Umkehrung stimmen. Zwei kleine Präzisierungshinweise (ungerades `p` für `F_p`-Linearität der Bruck-Ergänzung; Basis-/Transpositions-Fixierung). |
| **b)** | Satz Ä (a): `(Z₂) ⇒ (Z₂^add) ⇒ (Z₂^ext)` | **hält** | Beide Implikationen gelten sogar punktweise für festes `(S, {a,b})` mit `a ≠ b`. Aus einem Pseudo-Oval `O` bei `A_W` entsteht die **duale** Quotienten-Spreizung `S_W = Δ_W^⊥` (nicht i. A. `Δ_W`) mit `a = τ_W^⊥` und beliebigem `b = S_k` (`k ≠ W`); „alle Ebenen, alle Paare“ deckt dies vollständig ab. |
| **c)** | Satz Ä (b): `(Z₂^ext)(p) ⇔ (OV_p)` über Casse–Thas–Wild | **hält mit Korrektur** | Sachlich korrekt; zwei Präzisierungen nötig: (1) Selbstdualität der Regularität von 1-Spreads in `PG(3,p)` (`S_W` regulär ⇔ `Δ_W = S_W^⊥` regulär) explizit machen; (2) Zitatnummer in der veröffentlichten MDPI-Fassung von Hirschfeld–Thas (2025) ist **Theorem 26** (nicht Thm. 7.2, was der arXiv-Fassung entspricht). Casse–Thas–Wild (1985) nur sekundär geprüft. |
| **d)** | Nr. 401 für `p = 5` als Input zu b) | **hält** | `spreads.c`, `classify.c`, `stab.c`, `arcs.c` und `output.txt` decken alle 21 Translationsebenen der Ordnung 25 und alle 325 Klassenpaare je Ebene (237 Bahnen) ab. Belegtiefe in Nr. 401 ohne DRAT und mit Stichproben-Zweitprüfern — für `(OV_5)` durch Teil B hier unabhängig vollständig geschlossen. |
| **e)** | Gesamturteil: Folgt `(OV_5)`? | **ja** | Folgt sowohl über `(Nr. 401) + Satz Ä (a),(b) + CTW` als auch unabhängig und ohne CTW/Bögen der Form direkt aus **Teil B**. Damit ist jedes TGQ der Ordnung `(25,25)` isomorph zu `Q(4,25)` und jede Elations-Laguerre-Ebene der Ordnung 25 miquelsch (vorbehaltlich Primärquellenprüfung zu Payne–Thas / Joswig und Literaturwache zur Neuheit). |

---

### Detailprüfung

#### a) Satz Ü (duale Fassung) — **hält**

Geprüft an `STAERKE5_Z2_OPUS.md` lines 38–48 für ungerades `p`, `q = p²`, `V = F_p²` (Zeilenvektoren), `Z = V × V`, `a = {x=0}`, `b = {y=0}`, `S_σ = {(x, xσ)}` (`σ ∈ Σ*`, `|Σ*| = q − 1`):

- **Normalform (1.1):** `Z = b ⊕ a`; jede weitere Komponente ist Komplement von `a` und `b`, also eindeutig Graph `{(x, xσ)}` mit `σ ∈ GL₂(F_p)` und `σ − τ ∈ GL₂(F_p)` für `σ ≠ τ`. Korrekt.
- **(i) ⇔ (ii):** Drei Geraden `L_σ, L_τ, L_ρ` durch `(x,y)` ⇔ `φ_x(σ) = φ_x(τ) = φ_x(ρ)`. Korrekt.
- **(ii) ⇔ (iii):** Da `x` Zeilenvektor ist, löst `x(σ − τ) = c_τ − c_σ` eindeutig zu `x = (c_τ − c_σ)(σ − τ)⁻¹ = D(σ,τ)` (Rechtsmultiplikation korrekt). Auf `L_σ` bestimmt `x` den Schnittpunkt eindeutig. Korrekt.
- **(ii) ⇔ (iv):** `ψ(x,y,t) = (y − xσ − tc_σ)_{σ∈Σ*}`. Für `t = 0`, `(x,y) ≠ 0` höchstens 1 Nullstelle (Spreizung); für `t ≠ 0` o. B. d. A. `t = 1`, höchstens 2 Nullstellen ⇔ (ii). Da `|Σ*| = p² − 1 ≥ 8 > 2`, ist `ψ` injektiv und `dim C_c = 5`. Korrekt.
- **(iv) ⇔ (v):** `ev_σ: C_c → V` surjektiv ⇒ `dim K_σ = 3`, `dim ℓ_σ = 2` (Gerade in `PG(4,p)`). `dim Z = 4` ⇒ `O = Z^⊥` ist Punkt. `O ∈ ℓ_σ ⇔ K_σ ⊆ Z`, unmöglich wegen `dim(K_σ ∩ Z) = dim S_σ = 2 < 3`. `⟨O, ℓ_σ, ℓ_τ⟩ = U ⇔ S_σ ∩ S_τ = 0` (erzwingt insbesondere Windschiefheit von `ℓ_σ, ℓ_τ`, da `1 + 2 + 2 = 5`). Keine drei `ℓ_σ` in einer Hyperebene ⇔ `K_σ ∩ K_τ ∩ K_ρ = 0`. Korrekt.
- **Umkehrung:** `S_σ = Z ∩ K_σ` ist eine partielle 1-Spreizung von `PG(Z) ≅ PG(3,p)` mit Defizienz 2.
  - *Präzisierung 1:* Brucks Eindeutigkeitssatz für Netze der Defizienz `d = 2` gilt für `q > 4` (Shrikhande 1961 / Bruck 1963), also für alle ungeraden `p ≥ 3` (`q = p² ≥ 9`). Dass die zwei fehlenden Parallelklassen `a, b` tatsächlich `F_p`-Teilräume (Geraden von `PG(Z)`) sind, folgt erst aus dem Argument ungerader Ordnung (Translationen haben Ordnung `p`, fixieren die eindeutige Vervollständigung und jede Netzklasse, können `a, b` also nicht tauschen). Opus verweist auf „Fable, Lemma 1“, wo genau dieser Schritt steht; im Satz-Ü-Beweis selbst wäre ein Halbsatz klarer.
  - *Präzisierung 2:* „Eindeutig bis auf Translationen und Homothetien“ gilt relativ zur festen Vervollständigung und zur kanonischen Identifikation `C/K_σ ≅ Z/S_σ ≅ V` über `(x,y) ↦ y − xσ`. Das Ersetzen `λ ↦ kλ + z₀` (`k ∈ F_p*`, `z₀ ∈ Z`) transformiert `c_σ ↦ kc_σ + (y₀ − x₀σ)`, also Homothetie + Translation. Korrekt.
  - *Präzisierung 3:* Die Projektion von `O` nach `PG(U/O) = PG(Z*)` liefert `S_σ^⊥`, also die **duale** (transponierte) Spreizung `S^⊥`, die zu `A(S)` i. A. **nicht** isomorph ist. Der Klammerzusatz „(dualisiert)“ in Satz Ü ist genau richtig.

#### b) Satz Ä (a) — **hält**

- **`(Z₂) ⇒ (Z₂^add)`:** Gilt für jede feste Spreizung `S` und jedes feste Paar `{a, b}`: Aus einem 6-dim. Raum `N ⊃ T` (`dim T = 4`) wählt man beliebig `λ ∈ N \ T`; dann hat `(T ⊕ F_p λ) \ T ⊆ N \ T` höchstens 2 Nullstellen auf `Σ*`. Nach `(Z₂)` ist `S` regulär. Lückenlos.
- **`(Z₂^add) ⇒ (Z₂^ext)`:** Gilt ebenfalls punktweise für jedes Paar `{a, b}` mit `b ≠ a`: Ist `N ⊃ T` ein `ext`-Raum auf `Σ = Σ* ∪ {0}` (nur `a` verborgen), streicht man die Koordinate `b` (z. B. `b = {y=0}`, also Matrix `0`). Die Einschränkung `π: N → V^{Σ*}` ist injektiv, weil jedes `w ∈ N \ {0}` auf `Σ` höchstens 2 Nullstellen hat (für `w ∈ T \ {0}` sogar höchstens 1), während `|Σ*| = p² − 1 ≥ 8 ≥ 3`. Also bleibt `dim π(N) = 6`, `dim π(T) = 4`, und jedes Wort in `π(N) \ π(T)` hat höchstens 2 Nullstellen auf `Σ*`. Nach `(Z₂^add)` ist `S` regulär. Lückenlos.
- **Welche Translationsebene und welches Klassenpaar entsteht aus einem Pseudo-Oval `O = {A₀, …, A_q}` in `PG(5,p) = PG(U)`?**
  - Man wählt ein beliebiges Element `A_W ∈ O` und setzt `C = U*`, `K_i = A_i^⊥` (`dim 4`), `Z = K_W = A_W^⊥` (`dim 4`).
  - Die `q` Unterräume `S_j = Z ∩ K_j = (A_W ⊕ A_j)^⊥` (`j ≠ W`) bilden eine partielle 1-Spreizung von `PG(Z) ≅ PG(3,p)` der Defizienz 1. Ihre eindeutige Ergänzungsgerade in `PG(Z)` ist `a = τ_W^⊥` (`τ_W ⊃ A_W` der eindeutige Tangentialraum in `A_W`, denn `τ_W ∩ A_j = 0 ⇒ τ_W^⊥ ∩ A_j^⊥ = 0`, und `A_W ⊂ τ_W ⇒ τ_W^⊥ ⊂ Z`).
  - Die entstehende Spreizung `S_W = {S_j : j ≠ W} ∪ {τ_W^⊥}` in `PG(Z)` ist exakt der **Annihilator `Δ_W^⊥`** des Quotienten-Spreads `Δ_W = {(A_W + A_j)/A_W : j ≠ W} ∪ {τ_W/A_W}` in `PG(U/A_W)`. (Wichtig: `Δ_W^⊥` entspricht der transponierten Matrix-Spreizmenge `Σ^T`, die zu `A(Δ_W)` i. A. nicht isomorph ist — und **nicht** `Δ_W* = {τ_W ∩ τ_j : j ≠ W} ∪ {A_W}`, das vielmehr dual zum Quotienten der Translationsdualität `O*` bei `τ_W^⊥` ist.)
  - Das entstehende Klassenpaar in `A(S_W)` ist **`{a, b} = {τ_W^⊥, S_k}`** für eine **beliebig** wählbare zweite Komponente `k ≠ W`. (Unabhängig geprüft in [`check_teil_a.py`](../../scripts/fernziel/ov5_helium/check_teil_a.py) für `p = 3, 5`.)
- **Deckt „`(Z₂)` für alle Translationsebenen der Ordnung `p²` und alle Paare“ das genau ab?**
  - **Ja.** Da `p` prim ist, enthält der Kern **jeder** Translationsebene der Ordnung `p²` automatisch den Primkörper `F_p`, und `ΓL(4,p) = GL(4,p)`. Deshalb entspricht jede Translationsebene der Ordnung `p²` (bis auf Isomorphie) einer `GL(4,p)`-Bahn von 1-Spreads in `PG(3,p)`. Insbesondere liegen **sowohl** `A(Δ_W)` als auch die transponierte Ebene `A(S_W) = A(Δ_W^⊥)` in der Gesamtheit aller Translationsebenen der Ordnung `p²`, und `{τ_W^⊥, S_k}` ist eines ihrer Klassenpaare. (Man bräuchte für `(OV_p)` sogar nicht alle Paare, sondern nur alle 26 Linien `a` mit jeweils *einem* Partner `b ≠ a`.)

#### c) Satz Ä (b) und Casse–Thas–Wild — **hält mit Korrektur**

- **Wo Casse–Thas–Wild (CTW) eingeht:**
  - Nur in der Richtung `(Z₂^ext)(p) ⇒ (OV_p)` (Zeile 80): Aus `(Z₂^ext)` folgt, dass die Spreizung `S_W` in `PG(Z)` regulär ist. CTW besagt (Hirschfeld–Thas 2025, MDPI *Mathematics* 13(9), 1489, **Theorem 26**): Für ungerades `q` ist ein Pseudo-Oval `O` in `PG(3n−1, q)` genau dann regulär (d. h. ein Pseudo-Kegelschnitt), wenn mindestens einer der `(n−1)`-Spreads `Δ_i, Δ_i*` regulär ist.
  - Die Rückrichtung `(OV_p) ⇒ (Z₂^ext)` nutzt nur die leichte Richtung (Feldreduktion eines Kegelschnitts liefert reguläre Quotienten) und die Dualität `N*` (`dim 6`, `q+1` Geraden `A_i = K_i^⊥`, je drei spannen `PG(5,p)`). Sie stimmt vollständig.
- **Prüfung der Voraussetzungen von CTW:**
  1. `q_CTW = p` ungerade (`p ≥ 3`, hier `p = 5`): **erfüllt**.
  2. `n_CTW = 2`, Umgebungsraum `PG(3n−1, q) = PG(5, p)`, Elemente sind Geraden, Anzahl `p² + 1`: **erfüllt**.
  3. Je drei Elemente spannen `PG(5,p)`: **erfüllt** (in `(⇒)` Voraussetzung, in `(⇐)` wegen höchstens 2 Nullstellen je Wort `≠ 0` in `N`).
  4. `Δ_W` ist ein **voller** 1-Spread (nicht nur partiell): **erfüllt** — die fehlende Komponente `a = τ_W^⊥` ist eindeutig (Defizienz 1; siehe auch den 3-Zeilen-Elementarbeweis in Teil B), und `(S_W)^⊥ = Δ_W`.
- **Nötige Präzisierungen / Korrekturen:**
  1. **Explizite Selbstdualität der Regularität:** `(Z₂^ext)` liefert Regularität von `S_W`, CTW erwartet Regularität von `Δ_W = S_W^⊥`. Dass ein 1-Spread in `PG(3,p)` genau dann regulär ist, wenn sein Dual regulär ist (Polarität von `PG(3,p)` bildet Reguli auf Reguli ab; Spurdualität erhält `F_{p²}`-Linearität), gilt tatsächlich, sollte aber explizit im Beweis stehen.
  2. **Zitatangabe & Primärquelle:** `STAERKE5_Z2_OPUS.md` zitiert „Hirschfeld–Thas, Thm. 7.2“ (arXiv-Nummerierung `arXiv:2503.06243`). In der veröffentlichten MDPI-Fassung (*Mathematics* 13(9), 2025, 1489) ist es **Theorem 26**. Die Originalarbeit Casse–Thas–Wild (*Simon Stevin* 59, 1985, 21–42) lag auch hier **nicht im Volltext** vor; geprüft wurde der exakte Wortlaut über Hirschfeld–Thas (2025, MDPI, live abgerufen), Ball–Gamboa–Lavrauw (2023) und Adriaensen–Ball (2023).

#### d) Deckt Nr. 401 die Aussage für `p = 5` vollständig ab? — **hält**

Geprüft an [`scripts/fernziel/staerke5_additiv/{spreads,classify,stab,arcs}.c`](../../scripts/fernziel/staerke5_additiv/) und `output.txt`:

1. **Vollständigkeit der 21 Spread-Klassen:** `spreads.c` zählt alle normierten Spreizmengen (`g(0) = 0`, `g((1,0)) = (0,1)`) aus `M₂(F₅)` auf (`451 480`, `6 773 404` Knoten). `classify.c` teilt sie fehlerfrei (`bad=0`) in 21 `GL(4,5)`-Klassen. `stab.c` zählt für jede Klasse unabhängig `|Stab_{GL(4,5)}(S)|` über alle `26·25·24 = 15 600` geordneten Tripel und alle `480` Matrizen in `GL(2,5)`; in allen 21 Zeilen gilt `size · stab = 7 488 000 = |GL(2,5)| · 15 600` (`OK`). Da `sum(size) = 451 480`, ist keine Bahn unvollständig und keine Klasse übersehen. In Teil B wurde dies über eine unabhängige `Q⁺(5,5)`-Ovoid-Aufzählung bestätigt ([`cmp_fable.c`](../../scripts/fernziel/ov5_helium/cmp_fable.c): exakte `21/21`-Bijektion mit identischen Größen und Stabilisatorordnungen).
2. **Vollständigkeit der Klassenpaare in `arcs.c`:**
   - In allen 21 Klassen gilt `total=325 = C(26, 2)` (`output.txt` Zeilen 56–321).
   - `canon_pair` wendet explizite `GL(4,5)`-Transformationen an (beide Reihenfolgen `(A,B)`/`(B,A)`, Normierung `(A,B) ↦ (∞,0)`, drittes Element `C ↦ I`, Konjugation mit `PGL(2,5)`). Identische Normalform garantiert einen Stabilisator-Automorphismus zwischen beiden Paaren (weil `p = 5` prim ist, gilt `ΓL(4,5) = GL(4,5)`).
   - Die Homothetiereduktion auf `l3` mit `u1 = 1` oder `(u1, u2) = (0, 1)` ist exakt: `(x,y) ↦ (λx, λy)` (`λ ∈ F₅*`) fixiert alle Parallelklassen und die Geraden `l1, l2` durch `0`, skaliert den Parameter von `l3 ≠ l3o` mit `λ`.
   - Ergebnis: in allen 20 nicht desarguesschen Klassen (236 Paarbahnen) ist `sum=0 min=0 max=0`; in `PG(2,25)` (Klasse 83, 1 Paarbahn) ist `sum=48 min=2 max=2`.
3. **Hinweis zur Belegtiefe:** Nr. 401 selbst besitzt kein DRAT-Zertifikat, und die Zweitprüfer (`check2.c`: 4/237 Bahnen; `arcz2.c`/`z2add.c`: je 1 Paar `{25,0}` in allen 21 Klassen) prüften nur Teilmengen der 236 nicht desarguesschen Bahnen (Fables `NOORBIT=1`-Läufe zu Klassen 1 und 8495 sind nicht in `run_all.sh`). Für `(OV_5)` ist diese Restlücke durch den vollständigen Doppel-Check in **Teil B** vollständig geschlossen.

#### e) Gesamturteil

**Ja, `(OV_5)` folgt** — sowohl über die Kette `Nr. 401 + Satz Ä (a),(b) + CTW` (mit den Präzisierungen aus a)–c)) als auch **unabhängig** und noch direkter durch **Teil B**, das weder Bögen der Form noch Casse–Thas–Wild benötigt.

Was daraus folgt (soweit die zitierten Standardäquivalenzen gelten — die Primärquellen Payne–Thas, Steinke 1991, Löwen 1994, Joswig 1999 wurden hier **nicht im Original** geprüft, sondern über `GDR_PSEUDO_OVALE_UNGERADE.pdf` S. 4, 8–9 übernommen):
- **Pseudo-Ovale in `PG(5,5)`:** Jedes Pseudo-Oval aus 26 Geraden in `PG(5,5)` ist bis auf `PGL(6,5)` ein Pseudo-Kegelschnitt (elementar).
- **Additive MDS-Codes über `F₂₅`:** Jeder `F₅`-lineare additive `(26, 25³, 24)_{25}`-MDS-Code ist `F₅`-äquivalent zu einem `F₂₅`-linearen Code (3-dim. Reed–Solomon-Code).
- **TGQ der Ordnung `(25,25)`:** Nach Payne–Thas (*FGQ*, Thm. 8.7.1) hat jedes TGQ der Ordnung `(25,25)` eine elementar-abelsche Translationsgruppe der Ordnung `5⁶` und einen Körper-Kern `K` mit `F₅ ⊆ K ⊆ F₂₅`, entspricht also einem Pseudo-Oval in `PG(5,5)`. Folglich ist jedes TGQ der Ordnung `(25,25)` isomorph zum klassischen `T₂(Kegelschnitt) ≅ Q(4,25)`.
- **Elations-Laguerre-Ebenen der Ordnung 25:** Nach Steinke (1991), Löwen (1994) und Joswig (1999, Thm. 2.10, 5.3) entsprechen endliche Elations-Laguerre-Ebenen der Ordnung `p²` (`p` ungerade prim) 1-zu-1 dualen Pseudo-Ovalen in `PG(5,p)` (und bei ungeradem `q` wieder Pseudo-Ovalen). Folglich ist jede Elations-Laguerre-Ebene der Ordnung 25 ovoidal und nach Segre miquelsch.

### Was sich ergibt

1. **Maßgebliche Literaturwache (ChatGPT) vor jeder Außenmeldung:** Klären, ob `(OV_5)` bzw. die Eindeutigkeit von TGQ der Ordnung `(25,25)` / Elations-Laguerre-Ebenen der Ordnung 25 wirklich in keinem Paper oder Preprint bis Dezember 2026 steht (insbesondere Prüfung von Ball–Gamboa–Lavrauw 2023 §8 und allen Zitaten darauf).
2. **Primärquellenprüfung im Original:** Casse–Thas–Wild (1985), Payne–Thas (2009, Thm. 8.7.1) und Joswig (1999, Thm. 2.10, 5.3) vor einer Einreichung im Original gegenlesen; die Präzisierungen zu Satz Ü/Ä (Selbstdualität `S_W ↔ Δ_W`, `Theorem 26` MDPI) übernehmen.
3. **Verallgemeinerung der Methode von Teil B auf `p = 7` prüfen:** Da `q5_ovoids` + `pv5_direct` für `p = 5` nur 44 s brauchen (statt 34 min bei Fables Bögen der Form), lohnt bei `p = 7` eine Abschätzung, ob Symmetriebrechung über die Bahnen auf Tiefe 3–4 (oder die Einschränkung auf die 1347 bekannten Spreads von `PG(3,7)`) die Lücke in `z2add` signifikant drückt — ohne vorab zu hochzurechnen.

---

## Teil B · Unabhängige direkte Entscheidung in `PG(5,5)`

### Methode (unabhängig von Fables Bögen der Form und ohne Casse–Thas–Wild)

1. **Elementare Tangentenlinie in `PG(3,p)` (deficiency 1):** Sei `O = {A₀, …, A_q}` ein Pseudo-Oval in `PG(5,p) = PG(F_p⁶)`, `q = p²`. Mappe `A₀` via `GL(6,p)` auf `{(0,0,y)}`. Die Projektionen `Ā_i` (`i = 1, …, q`) in `PG(F_p⁶/A₀) = PG(3,p)` sind `q` paarweise windschiefe Geraden und überdecken `q(p+1)` der `(q+1)(p+1)` Punkte. Die Restmenge `R` (`|R| = p+1`) bildet stets eine eindeutige Gerade `ℓ`: Jede Ebene `π` durch ein `Ā_i` trifft die anderen `q−1` Geraden in je einem Punkt, sodass `|π ∩ R| = (p²+p+1) − (p+1) − (p²−1) = 1`; jede Ebene durch zwei Punkte `P, Q ∈ R` enthält daher kein `Ā_i`, trifft also alle `q` Geraden in je einem Punkt und enthält ganz `R` — folglich `R ⊆ ⋂_{π ⊃ PQ} π = PQ`, also `R = PQ`. Somit ergänzt sich `{Ā₁, …, Ā_q}` eindeutig zu einem **vollen 1-Spread `S`** von `PG(3,p)` mit ausgezeichneter Linie `a_∞ = R`. (Das entspricht Thas 1971, Thm. 23(iii), hier rein elementar.)
2. **Unabhängige Klassifikation aller 1-Spreads über die Klein-Quadrik `Q⁺(5,p)` ([`q5_ovoids.c`](../../scripts/fernziel/ov5_helium/q5_ovoids.c)):** Geraden werden als Plücker-6-Vektoren auf `Q⁺(5,p)` (`p₀₁p₂₃ − p₀₂p₁₃ + p₀₃p₁₂ = 0`) mit Klein-Bilinearform `B(u,v) ≠ 0` (windschief) dargestellt. Normierung dreier windschiefer Geraden auf `u₀ = (1,0,0,0,0,0)`, `u₁ = (0,0,0,0,0,1)`, `u₂ = (1,0,1,-1,0,1)` liefert `q−2` Buckets (`27` Kandidaten für `p = 3`, `365` für `p = 5`). Nach Union-Find-Klassifikation unter `GL(4,p)` wird für jede Klasse unabhängig `|Stab_{GL(4,p)}(S)|` gezählt (Bahnformel), die Regularität direkt über den Regulus-Abschluss (Ebenenschnitt in Plücker-Koordinaten, `p+1` Punkte je Tripel) bestimmt, und die `Stab_{GL(4,p)}(S)`-Bahnen der `q+1` Geraden `a_∞ ∈ S` berechnet.
3. **Direkte Normalform in `PG(5,p)`:** Mit `a_∞ = {x=0}`, `b₀ = {t=0}`, `c₀ = {t=x}` schreibt sich jede der übrigen `q` Geraden eindeutig als `A_k = {(x, xσ_k, xC_k) : x ∈ F_p²}` (`σ₀ = 0`, `σ₁ = I`, `C_k ∈ M₂(F_p)`). Die Untergruppe `(x,t,y) ↦ (x, t, yg + xM₁ + tM₂)` (`g ∈ GL₂(F_p)`, `M₁, M₂ ∈ M₂(F_p)`) fixiert `A₀` und `S` punktweise und erzwingt eindeutig `C₀ = 0`, `C₁ = 0` sowie (da `C₂` durch `(A₀', A₁', A₂')` invertierbar erzwungen wird) **`C₂ = I`**.
4. **Zwei völlig unabhängige C-Solver auf allen 21 Klassen und allen 49 Linienbahnen (`546 = 21·26` Paare `(S, a_∞)`):**
   - **[`pv5_direct.c`](../../scripts/fernziel/ov5_helium/pv5_direct.c):** Nutzt die exakte Äquivalenz `det([[I,σ_i,C_i],[I,σ_j,C_j],[I,σ_k,C_k]]) ≠ 0 ⇔ det(C_k − (C_j + (σ_k−σ_j)(σ_i−σ_j)⁻¹(C_i−C_j))) ≠ 0` mit vorberechneter Bitmaske `gl_mask[F]` (10 `uint64_t` für `p = 5`). Vor jedem Lauf Selbsttest gegen volle `6×6`-Determinanten; jede gefundene Lösung wird über alle `C(q+1, 3)` vollen `6×6`-Determinanten mod `p` geprüft (`120` bzw. `2 600` Tripel).
   - **[`pv5_check2.c`](../../scripts/fernziel/ov5_helium/pv5_check2.c):** Unabhängiger zweiter Solver als **additiver `(q+1, q³, q−1)_q`-MDS-Code** (Generatorblöcke `[0;0;I]` und `[I;σ_k;C_k]`, prüft `hit[r][x] ≤ 2` über alle `R = (p+1)p²` projektiven Zeilen `(y, t)` mit `allow_mask[yt][w]`, **ohne** `gl_mask` oder `ratio[]`, umgekehrter MRV-Tie-Break; Linksmultiplikations-Konvention `x + tσ_k + yC_k = 0` entspricht den transponierten Spreizmengen `Σ^T`, die alle 20 nicht regulären Klassen und die reguläre Klasse 1-zu-1 abdecken). Jede gefundene Lösung wird über alle `(p⁶−1)/(p−1)` projektiven Codewörter geprüft (`3 906` für `p = 5`).
   - **Hinweis:** Da auch die **reguläre** Spreizung (`cls=10`, `PG(2,25)`) direkt durchgerechnet wird und genau 1 normierte Lösung (den Pseudo-Kegelschnitt `C(σ) = (σ²−σ)(σ₂²−σ₂)⁻¹`, `quad=1`) liefert, hängt `(OV_5)` in Teil B **nicht** an Casse–Thas–Wild.
5. **DRAT-Prüfung ([`pv5_drat.c`](../../scripts/fernziel/ov5_helium/pv5_drat.c)):** Erzeugt DIMACS-CNF (sequentielle Zähler für `AtMost(2 − fhits)` auf `z[r,x,k]`) und binäre DRAT-Beweise mit Löschzeilen (`d`) direkt aus dem Suchbaum.
   - **Positivkontrolle `Hall(9)` (`p = 3`):** `2 776` Variablen, `6 174` Klauseln, `31` Lemmas (`214 B` binäres DRAT) → `drat-trim -f`: **`s VERIFIED` in `0.070 s`** (`29/32` Lemmas im Kern, `0` RAT-Lemmas).
   - **Grenze `Hall(25)` (`p = 5`, `cls=4 orb=0`):** `204 765` Variablen, `1 217 512` Klauseln (`18 MB` CNF), `2 772 134` Lemmas (`25 MB` binäres DRAT); `drat-trim -f` lief nach > 9 min ins Zeitlimit (nicht abgeschlossen). Daher ist die `p = 5`-UNSAT-Aussage durch zwei unabhängige C-Solver + `cmp_fable` + `verify_all.py` belegt, nicht durch `drat-trim`.

### Statustabelle Teil B

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| `Q⁺(5,3)`: 12 Ovoids, 2 `GL(4,3)`-Klassen (1 regulär, 1 nicht regulär), `bad=0`, Bahnformel `prod = 34 560` OK; 2 Linienbahnen | Rechnung (`q5_ovoids 3`), vollständig; unabhängige Python-Prüfung (`verify_all.py`) | `PG(3,3)` |
| `PG(5,3)` (`p = 3` Positivkontrolle): Hall(9) `0` Lösungen (`max_depth=4`, `15` Knoten); regulär genau `1` normierte Lösung (`quad=1`, `max_depth=9`, `30` Knoten); Pseudo-Kegelschnitt `120/120` volle `6×6`-Determinanten ≠ 0 | Rechnung (`pv5_direct`, `pv5_check2`, identisch); `verify_all.py`; `Hall(9)` zusätzlich **DRAT `s VERIFIED`** (`drat-trim -f`, `0.070 s`) | `PG(5,3)` vollständig (jedes Pseudo-Oval ist Pseudo-Kegelschnitt) |
| `Q⁺(5,5)`: 451 480 Ovoids, 21 `GL(4,5)`-Klassen (1 regulär, 20 nicht regulär), `bad=0`, alle 21 Bahnformeln `prod = 7 488 000` OK; 49 Linienbahnen (48 nicht regulär, 1 regulär; Summe `546 = 21·26`) | Rechnung (`q5_ovoids 5`), vollständig; unabhängige Bijektion `21/21` zu Fables `c25.txt` und unabhängige Bestätigung aller 21 Stabilisatoren & Linienbahnen (`cmp_fable.c`) | `PG(3,5)` |
| Pseudo-Kegelschnitt in `PG(5,5)` (Positivkontrolle): reguläre Klasse `cls=10` (`orbesz=26`): genau `1` normierte Lösung (`quad=1`, `pv5_direct`: `2 985 777` Knoten, `pv5_check2`: `2 985 892` Knoten); alle `2 600/2 600` vollen `6×6`-Determinanten ≠ 0 | Rechnung (`pv5_direct`, `pv5_check2`) + unabhängige Verifikation (`verify_all.py`, `check_teil_a.py`) | `PG(5,5)`, regulärer Quotient (entspricht `PG(2,25)`) |
| **Keine nicht elementaren Pseudo-Ovale in `PG(5,5)`:** in allen 20 nicht regulären Klassen / 48 Linienbahnen (`520` Paare `(S, a_∞)`) `sols = 0` (`max_depth = 8` bei `Hall(25)` Bahn 1, sonst `7`); zusammen mit `cls=10` gilt `(OV_5)` bedingungslos | Rechnung, vollständig, **zwei unabhängige Implementierungen** (`pv5_direct`: `40 126 988` Knoten in `29 s`; `pv5_check2`: `40 134 152` Knoten in `238 s`; `49/49` Bahnen übereinstimmend); **kein** `drat-trim`-Zertifikat für `p = 5` (Timeout auf `Hall(25)`) | `PG(5,5)` vollständig (alle 26-Geraden-Pseudo-Ovale; äquiv. alle `F₅`-linearen additiven `(26, 25³, 24)_{25}`-MDS-Codes) |
| DRAT für `Hall(25)` (`cls=4 orb=0`, `18 MB` CNF, `25 MB` bin. DRAT, `2 772 134` Lemmas) | **nicht abgeschlossen** (`drat-trim -f` Timeout nach > 9 min) | nur Einzelbahn `cls=4 orb=0` getestet |

### Reproduktion, Laufzeit und Prüfsummen

```bash
cd scripts/fernziel/ov5_helium
sha256sum -c SHA256SUMS
./run_all.sh                 # baut alle 5 C-Programme, schreibt output.txt und laufzeit.txt (deterministisch)
sha256sum -c SHA256SUMS
```

Umgebung: `gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0`, `Python 3.12.16`, Intel Xeon Platinum 8581C @ 2,10 GHz, 4 Kerne (`-O3 -march=native`, nur Standardbibliotheken; optional `drat-trim` auf `PATH` für Schritt `[9]`).

Einzellaufzeiten aus `output.txt` / `laufzeit.txt` (Gesamtlaufzeit `run_all.sh`: **305 s**):
- `[2]` `q5_ovoids 3`: `0 s`
- `[4]` `q5_ovoids 5`: `15 s`
- `[5]` `cmp_fable`: `18 s`
- `[6]` `pv5_direct` (alle 49 Bahnen, 4 Kerne): `29 s` (`40 126 988` Knoten ≈ `1,38·10⁶` Knoten/s gesamt)
- `[7]` `pv5_check2` (alle 49 Bahnen, 4 Kerne): `238 s` (`40 134 152` Knoten ≈ `1,69·10⁵` Knoten/s gesamt)
- `[9]` `pv5_drat` + `drat-trim -f` (`Hall(9)`): `0.070 s`, `s VERIFIED`

Wichtige SHA-256-Werte (vollständige Liste in [`scripts/fernziel/ov5_helium/SHA256SUMS`](../../scripts/fernziel/ov5_helium/SHA256SUMS)):
- `output.txt`: `ff8374a3aee3f518395398b1277159dcafe318a26d500721d8f6ee8b34bfa83f`
- `cls5.txt`: `d77c278a6615a4c0749078c6fe615cf1f9077e25c6563bbe95070061ec06ce14`
- `pv5_direct_out5.txt`: `ad92a73a6da67d7404293efbe40161e7f66d3d78e20490e1b47be68cacddb021`
- `pv5_check2_out5.txt`: `123a266fee230cfa50f12ba1e9077db82868bbae7658791cc071f436dcdca2c5`
- `laufzeit.txt`: `977d08528034edb95514723db675aede9dff985b5769179ee7f444d64da65325`

Nicht ausgeführt: `verifiers/ca_verify` und `verify_independent.py`, da kein Covering Array erzeugt wird. Integritätscheck `verifiers/`: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer.

## Credit

Opus (Satz Ü, Satz Ä, Lemma DD), Fable (Nr. 401, Spread-Aufzählung Ordnung 25, Lemma 1/2), Gemini Deep Research (`GDR_PSEUDO_OVALE_UNGERADE.pdf`). Neu hier (Helium / Gemini): Fremdgegenlese Teil A, Klein-Quadrik-Klassifikation `q5_ovoids.c`, direkte `PG(5,5)`-Klassifikation `pv5_direct.c` und unabhängiger additiver MDS-Code-Solver `pv5_check2.c`, Linienorbit-Gegenprüfer `cmp_fable.c`, `verify_all.py` und DRAT-Test `pv5_drat.c`.

## HANDOVER

```text
branch: helium/gegenlese-ov5
commit: siehe PR
target: Gegenlese (OV_5)-Kette (Satz Ue, Satz Ae a/b, Nr. 401) + unabhaengige direkte Entscheidung PG(5,5)
live_record: keiner
run_log: unveraendert (auftragsgemaess)
gate_status: verifiers/SHA256SUMS 3/3 OK, git diff main -- verifiers/ leer, test_verifiers nicht geaendert, ov5_helium SHA256SUMS 14/14 OK
files: 16 neu (docs/fernziel/GEGENLESE_OV5_HELIUM.md + 15 Dateien unter scripts/fernziel/ov5_helium/) / 0 geaendert / geschuetzte Pfade: leer
deviations: RUN_LOG/THEOREMS/STATUS auftragsgemaess unberuehrt; drat-trim auf p=5 Hall(25) Timeout (>9 min, 25 MB bin. DRAT, 2.77M Lemmas); Budget: Erstlauf+Entwicklung ~20 min, Repro run_all.sh 305 s (4 Kerne)
unverified: Casse-Thas-Wild (1985), Payne-Thas (2009, Thm. 8.7.1), Steinke (1991), Loewen (1994), Joswig (1999) nur aus Sekundaerquellen; Neuheit von (OV_5) nicht geprueft; p=5 ohne DRAT-Zertifikat (zwei unabhaengige C-Solver)
repro: cd scripts/fernziel/ov5_helium && ./run_all.sh && sha256sum -c SHA256SUMS (output.txt ff8374a3aee3f518395398b1277159dcafe318a26d500721d8f6ee8b34bfa83f)
decision_question: (1) Literaturwache (ChatGPT) zu (OV_5)/TGQ(25,25): Vorhersage offen oder bereits bewiesen, kein Tabellenwert. (2) Primaerquellen CTW/PT/Joswig gegenlesen vor Eintrag/Meldung. (3) Symmetriebrechung p=7 testen: Vorhersage nur PG(2,49), kein Tabellenwert.
```
