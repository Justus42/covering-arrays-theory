Außerhalb der Stufen, Gegenlese (andere Modellfamilie), kein Status.

# Gegenlese Helium: Bestandsaufnahme §§6.2–6.3 (Route A, Korollar 1b′) sowie Nachträge 282 und 286

27.12.2026 · Gemini (Helium, Google) · Lesestand `main @ bf584ef` · Branch `helium/gegenlese-bestandsaufnahme-282-286` (von `main`).
Autoren der geprüften Dokumente: Claude Code / Opus (Anthropic). Modellwechsel eingehalten.
`docs/RUN_LOG.md`, `docs/THEOREMS.md`, `STATUS.md` und `verifiers/` sind **nicht** geändert.

Gegenstand:
- **(A) Vorrang:** [`LEMMA_Z_BESTANDSAUFNAHME_OPUS.md`](LEMMA_Z_BESTANDSAUFNAHME_OPUS.md) §§6.2–6.3 (und Randstelle §6.6 Z. 376), bezogen auf [`LEMMA_Z_LS_NEON.md`](LEMMA_Z_LS_NEON.md) §2, [`GEGENLESE_259_260_OPUS.md`](GEGENLESE_259_260_OPUS.md) A1–A4, [`THEOREMS.md`](../THEOREMS.md) Nr. 283, 285, 393, 404, 406 und [`R3_TQ_GEGENLESE_266_297_GEMINI.md`](R3_TQ_GEGENLESE_266_297_GEMINI.md) K1–K2.
- **(B):** Nachträge 282 und 286 in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md) mit [`LEMMA_Z_GROSS_OPUS.md`](LEMMA_Z_GROSS_OPUS.md) und [`LEMMA_Z_GROSS_PHANTOME.md`](LEMMA_Z_GROSS_PHANTOME.md): Sätze A, C, D (Korollar D), E (Korollar E1), G; Sätze 1, 2, 6 (mit Zusatz), 7 (mit Korollar 7a); Korollar 2a, Korollar 4 (mit Satz 3), Lemma 8.

Prüfskripte: [`scripts/fernziel/gegenlese_282_286_helium/`](../../scripts/fernziel/gegenlese_282_286_helium/) (`run_all.sh`, `output.txt`, `SHA256SUMS`; reine Python-Standardbibliothek).

---

## Teil 1 – Urteil

### Übersicht

| Bereich | Aussage | Urteil | Kernbegründung / Korrektur |
|---|---|---|---|
| **A** | Hilfsschranke `M(T) ≤ C(q,2)·c_T` (Nr. 285 §1) | **hält** | `⌊m/2⌋ ≤ m − 1` für alle `m ≥ 1`; gilt für Abstand `≤ 2` und Abstand `2` bei duplikatfreiem `T` |
| **A** | Schichtenklasse (iv): `Σ_{1 ≤ c_λ < ηQ/q³} M_λ ≤ ηB/(2q)` | **hält** | `q² · (q(q−1)/2) · ηQ/q³ = (1 − 1/q)·ηB/(2q) ≤ ηB/(2q)` |
| **A** | **Korollar 1b′** (`LEMMA_Z_BESTANDSAUFNAHME_OPUS.md` §6.2) | **hält mit Korrektur** | Rechnung & Konstanten (`θ=1/(7(C−2))`, `K=3(C−2)`, `η=1/(21(C−2))`) tragen vollständig; Präzisierung: `S` duplikatfrei (bei geradeneinfach trivial), und Folge (c) für Korang 5 braucht `η ≤ 1` (also `C ≥ 2 + 1/21`, durch Nr. 315 `C > 4` erfüllt) |
| **A** | **Route A** (§6.3, Nr. 283 → 285 mit Summe statt Einzelschranke) | **hält mit Korrektur** | Widerspruch bei `θC + C/(2K) + η/2 < 1/2` (`K=4C, η=1/8 ⇒ θ < 5/(16C)`) trägt; Präzisierung: `h₀ = 0` folgt aus Blockierung von `F_{u,v}(x)`, für nicht geradeneinfache `S` braucht `(St*)` Abstand-`≤ 2`-Konflikte in duplikatfreien Schichten |
| **A** | Nebenbemerkung §6.6 Z. 376 (`θ < 1/(3(2+ε)) − 1/(2K) − η/8`) | **hält mit Korrektur** | Gilt für `c = C = 4 + ε` (dort `η/(2C) = η/(8+2ε) < η/8`, Minimum für kleines `η` bei `c = C`); für `c → 2⁺` ist `η/(2c) → η/4`, nicht `η/8` |
| **A** | **Kernfrage:** Ast „kleiner Überschuss“ (`c_T ≤ q − 3`; Nr. 404, 406) für Lemma Z entbehrlich? | **hält (ja, entbehrlich)** | Weder Korollar 1b′ noch Route A braucht eine Schicht mit `c_λ < ηQ/q³` einzeln; `q − 3 < ηQ/q³` ab `q = 7…9` |
| **B (282)** | **Satz A** (Korang-3-Lift) | **hält mit Korrektur** | Äquivalenz (B)/(G), `c_T = δ′q^{q−3}`, Matchingschranke stimmen; Präzisierung: `q ≥ 3` implizit (Surjektivität von `Λ` und `q^{q−3} ≥ q − 2`) |
| **B (282)** | **Lemma B** (Paarbudget) | **hält** | `Σ x_c(x_c+1)/2 ≤ (δ′)²/2 + δ′/2 = C(δ′+1, 2)` und Doppelzählung exakt |
| **B (282)** | **Satz C** (`Z`-Bogen) | **hält** | `|A|(|A| − |S|)/2 ≤ Σ_{i<j} S_i S_j ≤ N` sauber; `τ_W ≤ 2N/n + 2N/(n−1−2N/n)` exakt |
| **B (282)** | **Korollar D** (Bogen-Spalten) | **hält mit Korrektur** | Segre, `s_*`, Konstanten `1,03 / 2,23 / 2,3 / 18/7` und `q₀ = 62, 212, 462, 798` exakt reproduziert; Präzisierung: `C ≥ 3` implizit (für `q ≥ 72 > 49`); Segre 1955 gilt bereits für alle ungeraden `q` (`q = 3` hat aber `s_* = 0`) |
| **B (282)** | **Satz E** & **Korollar E1** (Fernlinie, Baer) | **hält mit Korrektur** | `|W₀|(n − |W₀|) ≤ N_×`, `|D_ℓ|·C(δ′+1,2)`, Baer-Schwellen `{289, 2809, 11881, 36481}` exakt; Präzisierung: `δ′ ≥ 1` (damit `N_× > 0` und `<` strikt) bzw. `r ≥ 3` implizit |
| **B (282)** | **Satz G** (Zwei-Blatt, Kneser; Lemma G1) | **hält mit Korrektur** | Kneser-Anwendung und `|Y₀| ≥ C(q,2) − q + 2` stimmen; Präzisierung: `B = ∅` trivial vorab abspalten (Kneser verlangt nichtleere Mengen); Text schreibt `|Y₀ + H|` statt `|(Y₀ − y₀) + H|` (gleich groß) |
| **B (286)** | **Satz 1** (Summenpunkt) | **hält** | `Σ_{t ∈ F_q} t = 0` für alle Primpotenzen `q > 2`; `ν(p₀) = ν(c*)` für alle `ν ∈ U_{ij}^⊥` exakt |
| **B (286)** | **Satz 2** (ebenes Modell, `δ′ = 1`) | **hält** | Geraden durch `p₀ ∉ W` schneiden sich nur in `p₀`; `M_W = τ_W = |D_K|` und `2|D_K| ≤ q + 1` exakt |
| **B (286)** | **Korollar 2a** (`F_s`-Linearität, `q` prim) | **hält** | Ball (2003) Theorem 1.1 am Primärtext geprüft: `F_s` ist echter Teilkörper (`s < q` wegen „erzeugend“ ⇒ `s ≤ √q`), `s = 1, 2` widersprechen `2|D_K| ≤ q + 1` |
| **B (286)** | **Satz 3** & **Korollar 4** (Baer-Familie) | **hält mit Korrektur** | `R(H) ∩ F_r^* = {1}` in 3 Zeilen gültig; Raummodell `r = 3…13` unabhängig voll geprüft; Präzisierung: `q₀(C) > (7(C−2)/2)²` (Bertrandsches Postulat) gilt ab `C ≥ 3` (bzw. `2 + 3/7`) |
| **B (286)** | **Lemma 6** & **Satz 6** (`q` prim, 2 reiche Spalten; Zusatz) | **hält mit Korrektur** | Blokhuis (1994) verifiziert, `t₁ ≠ t₂`, `z₀ ∈ Z(K)` und `τ_W ≤ 2δ′` lückenlos; Präzisierung im Zusatz (eine reiche Spalte): Fall `m_max < p/2` sollte über Teilmengensumme in `[p/3, 2p/3]` kurz geschlossen werden |
| **B (286)** | **Satz 7** & **Korollar 7a** (`δ′ < p`, Kegelschnitt) | **hält** | Szőnyi (1997) verifiziert; entscheidend ist, dass `W_k` aus *einer* minimalen blockierenden Menge `B′ ⊆ B_k` unabhängig von `d ∈ D_k` entsteht; `ρ_* = q − 3` direkt auf `PG(2,q)` bestätigt |
| **B (286)** | **Lemma 8** (Korang 4, Normkurve, `δ = 1`) | **hält mit Korrektur** | Fallunterscheidung `n₁ < q` vs. `n₁ = q` lückenlos, `min(q − 1, ⌊q/2⌋) = ⌊q/2⌋ ≥ q/7`; Präzisierung: `q ≥ 4` explizit nennen (Vandermonde, 4 unabhängige Spalten) |

---

### A. Vorrang: `LEMMA_Z_BESTANDSAUFNAHME_OPUS.md` §§6.2–6.3

#### A1. Hilfsschranke `M(T) ≤ C(q,2)·c_T` (Nr. 285 §1) — **hält**
Für eine duplikatfreie blockierende Schicht `T ⊆ [q]^q` (`|T| = Q + c_T`, `Q = q^{q−2}`) ordnet man jede Kante `{x, y}` eines Matchings `M` im Abstand-`≤ 2`-Graphen (insbesondere im Abstand-2-Graphen) **einem** Spaltenpaar `I ⊆ [q]` (`|I| = 2`) zu, das ihren Unterschiedsträger `supp(x, y)` (Größe 1 oder 2) enthält. Für festes `I` liegen die zugeordneten Kanten in Fasern der surjektiven Projektion `π_{[q]\I}: T → [q]^{q−2}`. In jeder Faser der Größe `m_F ≥ 1` sind die Matchingkanten knotendisjunkt, also höchstens `⌊m_F/2⌋ ≤ m_F − 1` Kanten (Gleichheit bei `m_F = 1, 2`; strikt für `m_F ≥ 3`). Die Summe über alle Fasern zu `I` ist `Σ (m_F − 1) = |T| − Q = c_T`, und Summation über alle `C(q, 2)` Paare `I` liefert `|M| ≤ C(q, 2)·c_T`.

- **Kreuzungspunkt mit `M ≤ (Q + c_T)/2`:** Exakt bei `c_T = Q / (q² − q − 1)` (`part_a_bounds.py` A1).
- **Wichtig für Abstand 1:** Eine Abstand-1-Kante passt in `q − 1` Paare `I`, wird aber nur *einem* zugeordnet; die Schranke gilt also identisch für Abstand `≤ 2` und Abstand `2`.

#### A2. Korollar 1b′ (§6.2) und Abgleich mit `LEMMA_Z_LS_NEON.md` §2 & `GEGENLESE_259_260_OPUS.md` A1–A4 — **hält mit Korrektur**
Zerlegung der `q²` Ankerschichten `S_{e_r, λ}` am maximierenden der drei disjunkten Ankerpaare aus R″ (`Σ_λ c_λ = d = cQ = cB/q²`, `qQ = B/q`):
- **(i) `c_λ = 0`:** Beitrag `0` (`M_λ ≤ C(q,2)·0 = 0`, bzw. exaktes OA).
- **(iv) `1 ≤ c_λ < ηQ/q³`:** Es gibt höchstens `q²` solche Schichten. Jede erfüllt `M_λ ≤ C(q,2)·c_λ < (q(q−1)/2)·(ηQ/q³) = (1 − 1/q)·ηQ/(2q)`. Aufsummiert:
  `Σ_{(iv)} M_λ ≤ (1 − 1/q)·ηqQ/2 ≤ ηqQ/2 = η·B/(2q)`.
  *(Exakt; `ηQ/q³ < 1` liefert die leere Summe `0 ≤ ηB/(2q)`.)*
- **(ii) `ηQ/q³ ≤ c_λ ≤ KQ/q`:** Unter `(St_{1/q})` Beitrag `≤ θq·Σ_{(ii)} c_λ ≤ θqd = θcB/q`.
- **(iii) `c_λ > KQ/q`:** Nach Markov weniger als `d/(KQ/q) = cq/K` Schichten, jede mit `M_λ ≤ (Q + c_λ)/2`, zusammen `≤ cB/(2Kq) + cB/(2q²)`.

**Nachrechnung der Konstanten:** Mit `θ = 1/(7(C−2))`, `K = 3(C−2)`, `η = 1/(21(C−2))` gilt:
- `θ + 1/(2K) = 1/(7(C−2)) + 1/(6(C−2)) = 13/(42(C−2))`, gegen `1/(3(c−2)) ≥ 1/(3(C−2)) = 14/(42(C−2))`: Schlupf `1/(42(C−2))`.
- Für `c > 2`: `η/(2c) < η/4 = 1/(84(C−2))`, exakt die Hälfte des Schlupfs! Die andere Hälfte `(1/(84(C−2)))·c·B/q` deckt `c/(2q)·B/q` und das gleichmäßige `−O_C(1/q)·B/q` aus Satz 1(2) für alle `q ≥ q₀(C)`.
- Vergleich bei `c = C`: `C/(3(C−2)) − (θC + C/(2K) + η/2) = (C − 1)/(42(C−2)) > 0` für alle `C > 2` (in `part_a_bounds.py` A2 exakt für `C = 21/10, 5/2, 3, 4, 41/10, 5, 6, 8, 16` sowie über die volle S2a/S2c-Untergrenze bei `q = 2048` geprüft; `min_gap` stets strikt positiv).
- **Fall `c ≤ 2`:** Unberührt (`M_max ≥ B/15 − O(B/q)` gegen oberes `O_C(B/q)`), und durch Nr. 315 für große `q` ohnehin leer.
- **Zahlenbeispiel §6.2 Z. 319:** Für `C = 5, q = 9`: `Q/(21(C−2)q³) = 9⁴/63 = 729/7 ≈ 104,14 > 104 > 6 = q − 3`. Exakt.
- **Abgleich mit `GEGENLESE_259_260_OPUS.md` A1–A4:** Opus' Präzisierung A3(c) („bis zu `q²` Schichten zu je `M ≤ Q/2` ergäben `B/2`“) ist für `c_λ < ηQ/q³` tatsächlich zu grob und durch `M ≤ C(q,2)·c_T` überholt; im Zwischenstück `[ηQ/q³, Q/q²]` greift A3(c) weiterhin zu Recht, aber dieses Zwischenstück liegt **im** Fenster oberhalb von `q − 3`. A1, A2 und A4 bleiben davon unberührt.

**Kleine Präzisierungen:**
1. Stillschweigend wird `S` (und damit jede Schicht `S_{e_r, λ}`) duplikatfrei vorausgesetzt (vgl. `K2` zu Nr. 285); für geradeneinfache `S` gilt das automatisch.
2. Folge (c) („bei Korang 3, 4 und 5 bleibt jedes `δ ≥ 1` im Fenster“): Für Korang `r = 5` heißt `δ·q^{q−5} ≥ η·q^{q−5}` exakt `δ ≥ η`, also „jedes `δ ≥ 1`“ genau dann, wenn `η ≤ 1`, d. h. `C ≥ 2 + 1/21` (durch Nr. 315 `C > 4` automatisch erfüllt; bei `C ∈ (2, 2 + 1/21)` wäre `η > 1`).

#### A3. Route A (§6.3, Nr. 283 → 285, K2 mit Summe statt Einzelschranke) — **hält mit Korrektur**
Fixiere **ein** Ankerpaar `e = {u, v}`. Da `S` jede 2-Fläche `F_{u,v}(x)` trifft, ist **jedes** alte Wort `x ∈ [q]^q` in `S` vertreten (`h₀ = 0`). Eine Vertretermenge `K_rep ⊆ S` (eine Zeile je altem Wort) hat daher Größe `B`. Die Endpunkte eines maximalen Matchings `M` im Konfliktgraphen von `K_rep` (gleiches Ankerpaar, alter Abstand `≤ 2`) bilden eine Knotenüberdeckung der Größe `2|M|`; das Komplement ist ein kollisionsfreier Teilkern `K ⊆ S` der Größe `B − 2|M|`. Nr. 283 (`(q² − 1)h + 2q²d ≥ (q − 1)B`) liefert für `d ≤ CQ`:
`Σ_λ M_λ(S_λ) ≥ |M| ≥ q²/(2(q² − 1)) · (q − 1 − 2C)Q = (1/2 − O_C(1/q))·qQ`.

Oben (duplikatfreies `S`, `Σ_λ c_λ = d ≤ CQ`):
- (i) `c_λ = 0`: `0`.
- (ii) `ηQ/q³ ≤ c_λ ≤ KQ/q`: unter gemitteltem `(St*)` höchstens `θ·q·Σ_λ c_λ ≤ θCqQ`. (Die stärkere Variante mit `Σ_{(ii)} c_λ` auf der rechten Seite wird davon dominiert.)
- (iii) `c_λ > KQ/q`: höchstens `Cq/K` Schichten, Beitrag `≤ (Cq/K)·(Q/2) + d/2 ≤ CqQ/(2K) + CQ/2`.
- (iv) `1 ≤ c_λ < ηQ/q³`: höchstens `q²·C(q,2)·ηQ/q³ ≤ ηqQ/2`.

Summe: `≤ (θC + C/(2K) + η/2 + C/(2q))·qQ`. Widerspruch für `q ≥ q₀(C)`, sobald **`θC + C/(2K) + η/2 < 1/2`**.
- Probe `K = 4C, η = 1/8`: `C/(2K) + η/2 = 1/8 + 1/16 = 3/16`, Rest `5/16`, also `θ < 5/(16C)`. Exakt (`part_a_bounds.py` A3; bei 90 % von `5/(16C)` ist `slack = 1/32`, z. B. `q₀ = 256` für `C = 5`).
- Probe §6.6 Z. 377 (`C = 4`): `5/(16·4) = 5/64 = 0,078125 ≈ 0,078`. Exakt.

**Präzisierung zu Route A:** Für *beliebige* (nicht geradeneinfache) `S` muss `(St*)` duplikatfreie Schichten mit Abstand-`≤ 2`-Konflikten erfassen; für Lemma Z (geradeneinfache Arrays) kommen Abstand-1-Paare in `S_{e,λ}` nicht vor, sodass Abstand 2 genügt.

#### A4. Nebenbemerkung §6.6 Z. 376 (`Route C: θ < 1/(3(2+ε)) − 1/(2K) − η/8`) — **hält mit Korrektur**
Aus `θ + 1/(2K) + η/(2c) < 1/(3(c−2))` folgt am rechten Rand `c = C = 4 + ε` tatsächlich `η/(2C) = η/(8 + 2ε) < η/8`, und für kleines `η` (`η < (2/3)(c/(c−2))²`) wird das Minimum von `1/(3(c−2)) − η/(2c)` bei `c = C` angenommen (`part_a_bounds.py` A3). Für `c → 2⁺` dagegen strebt `η/(2c)` gegen **`η/4`**, nicht gegen `η/8`; `η/8` darf daher nicht als für alle `c ∈ (2, C]` gleichmäßige Ersetzung von `η/(2c)` gelesen werden.

#### A5. Kernfrage: Ist der Ast „kleiner Überschuss“ (`c_T ≤ q − 3`; Nr. 404, 406) für Lemma Z entbehrlich? — **Ja, hält**
Durchgang aller Stellen in Korollar 1b′ und Route A:
1. Nr. 283 arbeitet global auf `S` und einem festen Ankerpaar — keine Bedingung an einzelne `c_λ`.
2. R″ + S2c (Nr. 371, 386) arbeiten global auf `S` und drei disjunkten Ankerpaaren — keine Bedingung an einzelne `c_λ`.
3. Markov für (iii) (`c_λ > KQ/q`) betrifft nur schwere Schichten.
4. Klasse (iv) (`1 ≤ c_λ < ηQ/q³`) nutzt ausschließlich `M_λ ≤ C(q,2)·c_λ` und `|A_small| ≤ q²` — keine einzelne Strukturaussage über Schichten mit kleinem `c_λ`.
5. `q − 3 < ηQ/q³ = ηq^{q−5}` gilt bereits ab `q = 7` (Route A, `η = 1/8`) bzw. `q = 8…9` (Korollar 1b′, `C = 3…16`, `part_a_bounds.py` A4); ebenso liegt `c_T < pq ≤ q²` (Satz G) ab `q = 9…10` strikt darunter.

Damit gibt es **keine** Stelle in Korollar 1b′ oder Route A, die Schichten mit `c_T ≤ q − 3` einzeln braucht. Die Sätze des Astes (Nr. 404, 406) bleiben als Aussagen über kleine Schichten gültig, sind aber für Lemma Z entbehrlich. *(Kleiner Überschuss in Lift-Koordinaten, also `δ′ = 1, 2` im Korang 3 und `δ = 1` im Korang 4, hat `c_T = δ·q^{q−r} ≥ q^{q−4} ≫ Q/q³` und bleibt **im** Fenster.)*

---

### B. Nachträge 282 und 286 (`LEMMA_Z_GROSS_OPUS.md`, `LEMMA_Z_GROSS_PHANTOME.md`)

#### Skript-Reproduktion (eingecheckte Ausgaben)
- `bash scripts/fernziel/lemma_z_gross/run_all.sh`: Exit 0, **`run_all: Ausgabe stimmt mit output.txt ueberein`** (E0–E5 inkl. `SHA256SUMS`, ca. 64 s).
- `bash scripts/fernziel/lemma_z_gross_phantome/run_all.sh` (mit temporär in `/tmp/ortools_venv` installiertem `ortools 9.15.6755`, anschließend gelöscht): Exit 0, **`run_all: Ausgabe identisch mit output.txt`** (E1–E7 inkl. `SHA256SUMS`, ca. 63 s).
- Hinweis: Die CP-SAT-UNSAT-Befunde (E3–E7) sind damit reproduziert, tragen aber weiterhin **kein DRAT-Zertifikat** (wie in `LEMMA_Z_GROSS_PHANTOME.md` §12/HANDOVER ausgewiesen).

#### B1. `LEMMA_Z_GROSS_OPUS.md` (Nachtrag 282)

- **Satz A (Korang-3-Lift) — hält mit Korrektur.**
  Alle vier Punkte geprüft: (1) `Λ(F_I(x)) = Λ(x) + ⟨k_i, k_j⟩ = φ_L⁻¹(φ_L(Λ(x)))`, Surjektivität von `Λ` macht `(B)` exakt äquivalent zum Blockieren; (2) Abstand-1-Differenzen `a e_i` korrespondieren exakt zu Differenzen `a k_i` in `W`; (3) `|ker Λ| = q^{q−3}` liefert `c_T = δ′q^{q−3}`; (4) jede Konfliktkante in `W` hat Richtung `a k_i + b k_j` (`a, b ≠ 0`) und liftet zu einer Bijektion `x ↦ x + λ(a e_i + b e_j)` zwischen disjunkten Fasern der Größe `q^{q−3}`. **Präzisierung:** Implizit `q ≥ 3` voraussetzen (damit `Λ: F_q^q → F_q^3` surjektiv sein kann und `q^{q−3} ≥ q − 2` für `δ′ ≥ 1` gilt).
- **Lemma B (Paarbudget) — hält.**
  Mit `x_c = m_c − 1 ≥ 0`, `Σ x_c = δ′` gilt `Σ C(m_c, 2) = (Σ x_c² + δ′)/2 ≤ ((δ′)² + δ′)/2 = C(δ′+1, 2)`. Jedes Konfliktpaar `w′ − w` liegt nach (G) nicht in `K` und trifft genau `s(⟨w′−w⟩) ≥ s_*` Sekanten.
- **Satz C (`Z`-Bogen) — hält.**
  Kleinster Konfliktgrad `d₀ ≤ 2N/n`; die `|A| = n − 1 − d₀` konfliktfreien Nachbarn von `x` zerfallen nach Richtungen in `Z(K)`. Paare aus verschiedenen Klassen `z ≠ z′` haben Richtung auf `zz′`, verschieden von `z, z′`, also nicht in `Z` (Bogen) und nicht in `K` (G): Konfliktpaare. Mit größter Klasse `S` folgt `|A|(|A| − |S|)/2 = (1/2)Σ_i S_i(|A| − |S|) ≤ (1/2)Σ_i S_i(|A| − S_i) = Σ_{i<j} S_i S_j ≤ N`, also `|A| − |S| ≤ 2N/|A|`, und `{x} ∪ S` ist konfliktfrei.
- **Korollar D (Bogen-Spalten) — hält mit Korrektur.**
  Segre (1955; *Curve razionali normali*): In `PG(2, q)` ist kein `q`-Bogen vollständig; für ungerades `q` liegt er in einem Kegelschnitt `Γ` (`q + 1` Punkte), für gerades `q` in einem Hyperoval `H` (`q + 2` Punkte). Auszählung von `s(u)`: ungerade `u ∉ Γ` liegt auf `(q−1)/2` (äußere) bzw. `(q+1)/2` (innere) Sekanten von `Γ`, höchstens eine davon durch `P`, also `s_* ≥ (q−3)/2`; gerade `u ∉ H` liegt auf `(q+2)/2` Sekanten von `H`, höchstens zwei durch `{P, P′}`, also `s_* ≥ (q−2)/2`. Direkt auf `PG(2, q)` für `q = 5, 7, 8, 9, 11, 13, 16` bestätigt (`part_b_checks.py` B1). Alle Bruchabschätzungen (`71/69 < 1,03`, `1/(1 − 1/72 − 1,03/6) < 1,23`, `1,03·2,23 < 2,3 < 18/7`) sowie `q₀(3..6) = {62, 212, 462, 798}` exakt reproduziert. **Präzisierung:** `C ≥ 3` implizit (damit `18(C−2)(3C−5) ≥ 72 > 49`); bei ungeradem `q = 3` wäre `s_* = 0` und `|Z| > 1`.
- **Satz E & Korollar E1 (Fernlinie, Baer) — hält mit Korrektur.**
  Paare zwischen verschiedenen `λ`-Fasern haben Richtung außerhalb `ℓ ∪ K`, also `s ≥ σ`, Anzahl `≤ N_×`. Wäre die größte Faser `≤ n/2`, gäbe es `≥ n²/4 > N_×` solche Paare. Also `|W₀| > n/2`, `|W₀|(n − |W₀|) ≤ N_×`, `n − |W₀| < 2N_×/n`. Konfliktpaare innerhalb `W₀` haben Richtung `u ∈ D_ℓ`; eine Sekante `L ∋ u` begrenzt ihre Zahl nach Lemma B auf `C(δ′+1, 2)`. Für Baer (`q = r²`): `|Sec| = q + r`, `σ = 1`, `|D_ℓ| = r + 1`, `τ_W/δ′ < (r + 3 + 2/r)(δ′+1)/2`; letzte Ausnahmen `{256, 2401, 11449, 32761}` und Schwellen `{289, 2809, 11881, 36481}` (`r ≤ 400`) exakt reproduziert (`part_b_checks.py` B2). **Präzisierung:** `δ′ ≥ 1` (sonst kann bei `N_× = 0` Gleichheit `0 = 0` stehen) und `r ≥ 3` für `2/r < 1`.
- **Satz G (Zwei-Blatt, Kneser) — hält mit Korrektur.**
  Für lineares `[q, q−2, 3]`-`C` hat `y₀ + C` keinen Vektor vom Gewicht `0` und höchstens einen vom Gewicht `1`, sodass `|Y₀| ≥ C(q,2) − (q − 1) + 1 = C(q,2) − q + 2` (und `|Y₀| = C(q,2)` ohne Gewicht-1-Vektor; exakt geprüft für `q = 3, 4, 5, 7, 8, 9, 11` in `part_b_checks.py` B3). Lemma G1 (`A₂ ⊇ B + Y₀`) und die Kneser-Anwendung mit `X = B`, `Y = Y₀ − y₀`, `H = Stab_C(X + Y)` tragen: für `|H| ≤ q` ist `c_T ≥ |Y + H| − |H| ≥ |Y₀| − q`; also `|H| > q`, und weil `(C, +)` eine `p`-Gruppe ist, `|H| ≥ pq`. `T′ = (C \ (B + H)) ∪ (B + Y₀) ⊆ T` blockiert, `c_{T′} ∈ [0, c_T]` ist durch `|H|` teilbar, also `c_{T′} = 0`, `d_min(T′) ≥ 3`, `M(T) ≤ τ(T) ≤ c_T`. **Präzisierungen:** (1) `B = ∅` trivial vorab abspalten (Knesers Satz setzt nichtleere Mengen voraus); (2) im Text steht `|Y₀ + H|` statt `|(Y₀ − y₀) + H|` (identische Kardinalität); (3) der eingecheckte Test E5 enthielt 0 Fälle mit `B ≠ ∅` im Bereich (G4) — unsere eigene Prüfung in `part_b_checks.py` B3 deckt bei `q = 5` zusätzlich alle 31 1-dim Untergruppen `B = H` (alle `c_T ≥ 35`, `5 ∣ c_T`) sowie `|B| = 1` (`c_T = 9 ≥ 5 = |Y₀| − q`) ab.

#### B2. `LEMMA_Z_GROSS_PHANTOME.md` (Nachtrag 286)

- **Satz 1 (Summenpunkt) — hält.**
  Für `q > 2` gilt `Σ_{t ∈ F_q} t = 0` (über Multiplikation mit `a ∈ F_q \ {0, 1}`; zusätzlich für alle Primpotenzen `3 ≤ q ≤ 49` geprüft). Jedes `ν ∈ U_{ij}^⊥` nimmt auf `F_q^r / U_{ij}` jeden Wert `q^{r−3}`-mal an, sodass `ν(p₀) = ν(c*)`, also `c* = p₀ + U_{ij}`. Für `p₀ ∈ W` ist `{p₀}` eine Knotenüberdeckung; für `p₀ ∉ W` sind die Konfliktpaare exakt die Paare `E_{ij} = W ∩ (p₀ + U_{ij})`.
- **Satz 2 (ebenes Modell, `δ′ = 1`) — hält.**
  In `{w₀ = 0}` ist `U_{ij} ∩ {w₀ = 0} = ⟨d_{ij}⟩`. Für `p₀ ∉ W` schneiden sich die Geraden `p₀ + ⟨d⟩` (`d ∈ D_K`) nur in `p₀ ∉ W`, liefern also `|D_K|` paarweise disjunkte Kanten und `2|D_K| ≤ |W| = q + 1`. Mit Satz A folgt `M(T) = τ(T) = c_T` bzw. `|D_K|·c_T`.
- **Korollar 2a (`F_s`-Linearität, `q` prim) — hält.**
  Wegen `|D_K| ≤ (q+1)/2 < q + 1` existiert eine ungenutzte Richtung, sodass `K` affin Graph einer Funktion `f: F_q → F_q` ist. Der zitierte Satz **Ball (2003), Theorem 1.1** wurde gegen die Primärquelle geprüft: *(i) `s = 1`, `(q+3)/2 ≤ |D_K| ≤ q+1`; (ii) `F_s` ist Teilkörper von `F_q` und `q/s + 1 ≤ |D_K| ≤ (q−1)/(s−1)`; (iii) `s = q`, `|D_K| = 1`; für `s > 2` ist `Graph(f)` `F_s`-linear.* Die Fälle `s = 1`, `s = 2` (`|D_K| ≥ q/2 + 1 > (q+1)/2`) und `s = q` (nicht erzeugend) fallen weg. Da `F_s` echter Teilkörper von `F_q` ist, gilt automatisch `s² ≤ q`, also `3 ≤ s ≤ √q`.
- **Satz 3 & Korollar 4 (Baer-Familie) — hält mit Korrektur.**
  Satz 3: `1 ∈ R(H)` erzwingt `ρ ≠ ρ′`, `ρ′/ρ ∉ R(H)` erzwingt `|X| = 2(b−1)`, `|W| = q + 1`, `0 ∉ W`, und `y − d′x` (`d′ ∈ H`) trifft `0` zweimal und `F_q^*` genau einmal. Korollar 4: `(x^r − y^r)/(x − y) = (x − y)^{r−1}` erzeugt `H = {d : d^{r+1} = 1}`; für `e ∈ H \ {1}` ist `(1 − e)^r = 1 − e⁻¹ = −(1 − e)/e`, also `(1 − e)^{r−1} = −1/e` (in allen Charakteristiken, auch `p = 2`), und `((1 − e)/(1 − e′))^{r−1} = e′/e ≠ 1` für `e ≠ e′`, also `R(H) ∩ F_r^* = {1}`. Für `r ≥ 3` ist `F_r \ {0, 1} ≠ ∅`. Unabhängig im Raummodell für `r = 3, 4, 5, 7, 8, 9, 11, 13` bestätigt (`part_b_checks.py` B4: `R(H) ∩ F_r^* = {1}`, `(B)` auf allen `C(q,2)` Paaren, `Σ W = 0`, exakt `r + 1` disjunkte Konfliktkanten). **Präzisierung:** Die Schranke `q₀(C) > (7(C−2)/2)²` folgt aus dem Bertrandschen Postulat für `C ≥ 3` (bereits ab `C ≥ 2 + 3/7`; geprüft für alle ganzzahligen `C = 3…100`, mit `q₀(3..6) ≥ {50, 170, 362, 730}`).
- **Lemma 6 & Satz 6 (`q = p` prim, zwei reiche Spalten; Zusatz) — hält mit Korrektur.**
  `π_k` ist nach (G) injektiv, `m_k ≤ q − 1` sichert `ℓ_∞ \ D_k ≠ ∅`, `|B_k| = 2q + 1 + δ′ − m_k < 3(q+1)/2` für `2m_k ≥ q + 2δ′`. **Blokhuis (1994)** (jede nichttriviale blockierende Menge in `PG(2, p)` hat mindestens `3(p+1)/2` Punkte) liefert je reicher Spalte eine Gerade `λ_i ≠ ℓ_∞`, zurückgezogen eine Ebene `Π_i` mit Tangente `t_i` (`t_i ∩ K = {k_i}`). Für `k₁ ≠ k₂` ist `t₁ ≠ t₂`, also `g = Π₁ ∩ Π₂` eine Gerade der Richtung `z₀ = t₁ ∩ t₂ ∉ K` mit `|W₁ ∩ W₂| ≥ p − δ′`. Aus `2(p−1) ≥ p + 2δ′` folgt `p ≥ 2δ′ + 2`, also `p − δ′ − 1 > δ′`, womit `z₀` auf keiner Sekante liegen kann (`z₀ ∈ Z(K)`). Also `τ_W ≤ 2δ′` und `M(T) ≤ 2c_T`. **Präzisierung im Zusatz (eine reiche Spalte, Z. 142):** Die Abschätzung `j(p − j) ≤ (p−1)β` mit `j = p − m_max` gilt unmittelbar für `j ≤ p/2`; der Fall `m_max < p/2` sollte durch einen Satz ergänzt werden (Vereinigung von Klassen mit Summe `s ∈ [p/3, 2p/3]` erzwingt `s(p−s) ≥ 2p²/9 > (p−1)β` ab `p > 9β/2`). Ab `p > 2β² + 2β` ist `(β + 1)(p − β − 1) > (p − 1)β` exakt (`part_b_checks.py` B1).
- **Satz 7 & Korollar 7a (`δ′ < p`, Kegelschnitt) — hält.**
  Für reiches `k` und *eine* minimale blockierende Teilmenge `B′ ⊆ B_k` (`|B′| < 3(q+1)/2`) trifft nach **Szőnyi (1997)** jede Gerade `B′` in `1 (mod p)` Punkten (auch falls `B′` eine Gerade ist). Für jedes `d ∈ D_k` liegt `d ∉ B′`, sodass die `q` affinen Geraden der Richtung `d` zusammen `q + p·Σ m_ℓ = |B′ ∩ π_k(W)| ≤ q + δ′ < q + p` erzwingen, also `m_ℓ ≡ 0`. Wesentlich: `W_k := W ∩ π_k⁻¹(B′ ∩ π_k(W))` hängt **nicht** von `d ∈ D_k` ab, hat Größe `q` (`|E_k| = δ′`) und enthält kein Paar mit Richtung auf einer Sekante durch `k`. Jedes Konfliktpaar trifft mindestens `ρ_*` Mengen `E_k`, also mindestens einen Endpunkt in `≥ ρ_*/2` davon; Doppelzählung ergibt `τ_W ≤ 2n_rδ′/ρ_*`. Korollar 7a: Für `K = Γ \ {P}` (`q` ungerade) gilt `m_k = q − 1`, `n_r = q`, `ρ_* = q − 3` (direkt auf `PG(2,q)` für `q = 5, 7, 9, 11, 13` bestätigt), und `q > 6δ′ + 3 ⇒ ⌊2qδ′/(q−3)⌋ = 2δ′`, sowie `18(C−2) + 3 > 14(C−2)` für alle `C > 2`.
- **Lemma 8 (Korang 4, Normkurve, `δ = 1`) — hält mit Korrektur.**
  Nach Satz 1 und Translation o. B. d. A. `p₀ = 0 ∉ W`. Aus der linearen Unabhängigkeit je vierer `v_t = (1, t, t², t³)` folgen `U_{st} ∩ U_{uv} = {0}` und `U_{st} ∩ U_{su} = ⟨v_s⟩` (Vandermonde direkt geprüft für `q = 4, 5, 7, 8, 9` in `part_b_checks.py` B5). Für `s, t ∉ I₁` sind die `C(q − n₁, 2)` Kanten `E_{st}` paarweise und zu allen übrigen Kanten disjunkt. Für `n₁ < q` fixiert man `t₀ ∉ I₁`; die Punkte `x_{st₀}` (`s ∈ I₁`) sind paarweise verschieden, nicht in `{w_{s′}}` und disjunkt zu allen `E_{uv}` (`u, v ∉ I₁`), also `M_W ≥ n₁ + C(q − n₁, 2)`. Das Minimum über `0 ≤ n₁ < q` ist `q − 1` (bei `n₁ = q − 2, q − 1`). Für `n₁ = q` bilden `{w_s}` eine `q`-Clique (`M_W ≥ ⌊q/2⌋`). Insgesamt `M_W ≥ min(q − 1, ⌊q/2⌋) = ⌊q/2⌋`, und `⌊q/2⌋ ≥ q/7` für alle `q ≥ 4` (geprüft bis `q = 199`). **Präzisierung:** `q ≥ 4` als Voraussetzung ausdrücklich angeben.

---

## Teil 2 – Was sich ergibt (vermutet, ohne ausgeführte Beweise)

1. **Umstellung des Beweisbaums auf Route A:** Nach A2–A5 trägt die Umstellung auf Route A (Nr. 283 → 285, bereits **B**, mit Summe statt Einzelschranke) und Zielaussage `(St*)` auf `[ηQ/q³, KQ/q]`. Der Ast „kleiner Überschuss“ (`c_T ≤ q − 3`; Nr. 404, 406) lässt sich für Lemma Z als *entbehrlich* parken; die relative Fassung `(Lin′_rel)` bleibt allenfalls als eigenständige Phantom-Werkzeuglinie (Versicherung) bestehen.
2. **Restmenge in `(St*)_p` für Korang 3:** Durch Korollar 2a und Satz 6 sind über Primzahlen `p` sowohl `δ′ = 1` (ebenes Modell) als auch alle Spaltenmengen mit mindestens zwei reichen Spalten (`2m_k ≥ p + 2δ′`) geschlossen. Damit konzentriert sich der Angriffspunkt Korang 3 primär auf Spaltenmengen mit höchstens einer reichen Spalte (viele 3-Sekanten) sowie ebene Fälle mit `2|D_K| < p + 2δ′` ab `δ′ ≥ 2`.
3. **Rolle von Satz G vs. Korang-4-Phantomen und `(Ph_{s,3})`:** Satz G deckt nur Zwei-Blatt-Schichten bis `c_T < pq` (für große `q` unterhalb von `ηQ/q³`) und scheidet damit als asymptotischer Baustein für `(St*)` aus. Die offenen Phantom-Nahtstellen liegen tatsächlich *im* Fenster: `δ = 1` auf der Normkurve (Lemma 8) sowie `(Ph_{s,3})` (wo ein Zeuge `M/c_T = Θ(q)` für unendlich viele `q = s^h` erzwingen würde und die gemittelte Fassung von Route A aus §6.3 die einzige verbleibende Reserve wäre).

---

## Reproduktion & Integrität

- **Eigene Prüfskripte:** `bash scripts/fernziel/gegenlese_282_286_helium/run_all.sh` (Laufzeit ca. 6 s, Python 3 Standardbibliothek; `output.txt` und `SHA256SUMS` im Verzeichnis).
- **Autorenskripte:**
  - `bash scripts/fernziel/lemma_z_gross/run_all.sh` → identisch mit `output.txt`.
  - `PATH="/tmp/ortools_venv/bin:$PATH" bash scripts/fernziel/lemma_z_gross_phantome/run_all.sh` (`ortools 9.15.6755`) → identisch mit `output.txt`.
- **Verifier-Check:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `git diff main -- verifiers/` leer.
- **Unverändert:** `docs/RUN_LOG.md`, `docs/THEOREMS.md`, `STATUS.md`, `verifiers/`.
