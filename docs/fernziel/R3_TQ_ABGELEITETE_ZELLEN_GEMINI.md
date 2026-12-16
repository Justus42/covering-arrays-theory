# R3 TQ: Abgeleitete Untergrenzen aus CAN(4,6,4) ≥ 293, CAN(5,7,5) ≥ 3430, CAN(6,8,6) ≥ 49942 und Literaturabgleich

**Datum:** 2026-12-16
**Modell:** Gemini 4 Hydrogen, Reasoning: hoch
**Basis-Commit (`main`):** `8294cfb` (nach Merge von #463)
**Ausgangswerte (`docs/THEOREMS.md`, Status B):**
- `CAN(4, 6, 4) ≥ 293` (Nr. 219)
- `CAN(5, 7, 4) ≥ 1172` (abgeleitet via Spaltenfixierung `4 · 293`)
- `CAN(5, 7, 5) ≥ 3430` (Nr. 222)
- `CAN(6, 8, 6) ≥ 49942` (Nr. 225)

**Externe Referenzbasis:**
- Colbourn, Kéri, Rivas Soriano, Schlage-Puchta (2010), *Covering and radius-covering arrays: Constructions and classification*, Discrete Appl. Math. 158 (11), 1158–1180 (im Folgenden **CKRS 2010**; Tabellen für $q \in \{2,\dots,8\}$ und $t \le k \le 10$ in §8).
- `chrispbsmolen/ca-tools` (`coveringarraytools.org/bounds`), Live-Datenstand Commit `443f18bf` (2026-12-15/16, abdeckend $t \in \{2,\dots,6\}$, im Folgenden **ca-tools**).
- Neuere Untergrenzenliteratur (2010–2026), insbesondere Lawrence et al. (2011), Choi–Kim–Oh (2012), Izquierdo-Marquez & Torres-Jimenez (2016, 2018, 2019 / arXiv:1711.10040), Kokkala et al. (2020 / arXiv:1901.03594), Kampel–Hiess–Kotsireas–Simos (2023) und Hiess–Kampel (2025/2026 / arXiv:2510.17596).

---

## Methodik (Teil A): Verwendete Standardungleichungen

Im Suchbereich $t \le 8$, $v \le 8$, $k$ bis zur jeweiligen Tabellengrenze ($k \le 10$ bei CKRS 2010; volle Tabellenbreite in `ca-tools` für $t \le 6$) wurden die folgenden Standardargumente auf die vier Ausgangsschranken angewandt (skriptgestützt auf dem gesamten Gitter ausgewertet):

1. **Spaltenfixierung / Derivation (`R2`, CKRS 2010 Gl. (7)):**
   $$\mathrm{CAN}(t+1, k+1, v) \ge v \cdot \mathrm{CAN}(t, k, v), \quad \text{iteriert: } \mathrm{CAN}(t+a, k+a, v) \ge v^a \cdot \mathrm{CAN}(t, k, v) \quad (a \ge 0).$$
2. **Monotonie in $k$ / Truncation (CKRS 2010 Gl. (2)):**
   $$\mathrm{CAN}(t, k', v) \ge \mathrm{CAN}(t, k, v) \quad (k' \ge k).$$
3. **Monotonie in $t$ / Reduction (CKRS 2010 Gl. (1)):**
   $$\mathrm{CAN}(t', k, v) \ge \mathrm{CAN}(t, k, v) \quad (k \ge t' \ge t).$$
4. **Alphabet-Fusion in $v$ (CKRS 2010 Lemma 3.1, Gl. (4), verallgemeinert aus Colbourn 2008):**
   $$\mathrm{CAN}(t, k, v + m) \ge \mathrm{CAN}(t, k, v) + 2m \quad (t \ge 2,\; k \ge t,\; v \ge 2,\; m \ge 1).$$
5. **Alphabet-Komposition, invertiert (CKRS 2010 Gl. (3)):**
   Aus $\mathrm{CAN}(t, k, v_1 v_2) \le \mathrm{CAN}(t, k, v_1)\,\mathrm{CAN}(t, k, v_2)$ folgt mit einer externen Obergrenze $\mathrm{UB}(t, k, v_2)$:
   $$\mathrm{CAN}(t, k, v_1) \ge \left\lceil \frac{\mathrm{CAN}(t, k, v_1 v_2)}{\mathrm{UB}(t, k, v_2)} \right\rceil.$$
6. **Symbol-Augmentierung (CKRS 2010 Gl. (5)) und Spaltenerweiterung (CKRS 2010 Thm. 3.2 Gl. (8)), invertiert:**
   Für $q \ge 3$ gilt $\mathrm{CAN}(t, k, q) \le f_{q,k}(\mathrm{CAN}(t, k, q-1))$ mit $k$-facher Iteration von $x \mapsto \lceil \frac{q}{q-1}x \rceil$, sowie $\mathrm{CAN}(t, k, v) \le \mathrm{CAN}(t, k-1, v) + v(v-1)\,\mathrm{CAN}(t-2, k-2, v)$.

Nur Regel 1 (Spaltenfixierung) und Regel 2 (Monotonie in $k$) erzeugen Verbesserungen gegenüber bekannten externen Schranken; die Regeln 3–6 bleiben überall unterhalb bekannter Schranken (oft unter $v^t$, siehe Abschnitt 2).

---

## (1) Zellen, in denen unsere Schranke die bekannte externe Schranke schlägt

Insgesamt werden im Bereich $t \le 8, v \le 8$ **21 Zellen** verbessert (**3 Ausgangszellen** aus Nr. 219, 222, 225 sowie **18 durch Standardargumente abgeleitete Zellen**, darunter das bereits benannte `CAN(5,7,4) ≥ 1172`). Alle 21 Zellen liegen in CKRS 2010 (§8); **13 Zellen** ($t \le 6$) liegen zusätzlich in `ca-tools`, die **8 Zellen** mit $t \in \{7, 8\}$ gehen über die $t \le 6$-Grenze von `ca-tools` hinaus und erscheinen extern in CKRS 2010. Keine abgeleitete Untergrenze verletzt eine bekannte Obergrenze in `ca-tools` oder CKRS 2010.

| Zelle | extern | Quelle | unsere | Herleitung |
|---|---:|---|---:|---|
| `CA(4, 6, 4)` | 257 | CKRS 2010 §8 (`q=4`); `ca-tools` (`R13`, Bush 1952) | **293** (+36) | Basiswert (`THEOREMS.md` Nr. 219) |
| `CA(4, 7, 4)` | 257 | CKRS 2010 §8 (`q=4`); `ca-tools` (`R13`, Bush 1952) | **293** (+36) | $k$-Monotonie aus `CAN(4, 6, 4) ≥ 293` |
| `CA(5, 7, 4)` | 1028 | CKRS 2010 §8 (`q=4`); `ca-tools` (`R2`, Bush 1952) | **1172** (+144) | Spaltenfixierung $4 \cdot 293$ aus `CAN(4, 6, 4) ≥ 293` |
| `CA(5, 8, 4)` | 1028 | CKRS 2010 §8 (`q=4`); `ca-tools` (`R2`, Bush 1952) | **1172** (+144) | $k$-Monotonie aus `CAN(5, 7, 4) ≥ 1172` |
| `CA(6, 8, 4)` | 4112 | CKRS 2010 §8 (`q=4`); `ca-tools` (`R2`, Bush 1952) | **4688** (+576) | Spaltenfixierung $4 \cdot 1172$ aus `CAN(5, 7, 4) ≥ 1172` |
| `CA(6, 9, 4)` | 4112 | CKRS 2010 §8 (`q=4`); `ca-tools` (`R2`, Bush 1952) | **4688** (+576) | $k$-Monotonie aus `CAN(6, 8, 4) ≥ 4688` |
| `CA(7, 9, 4)` | 16448 | CKRS 2010 §8 (`q=4`, `R2` ab Bush 1952) | **18752** (+2304) | Spaltenfixierung $4 \cdot 4688$ aus `CAN(6, 8, 4) ≥ 4688` |
| `CA(7, 10, 4)` | 16448 | CKRS 2010 §8 (`q=4`, `R2` ab Bush 1952) | **18752** (+2304) | $k$-Monotonie aus `CAN(7, 9, 4) ≥ 18752` |
| `CA(8, 10, 4)` | 65792 | CKRS 2010 §8 (`q=4`, `R2` ab Bush 1952) | **75008** (+9216) | Spaltenfixierung $4 \cdot 18752$ aus `CAN(7, 9, 4) ≥ 18752` |
| `CA(5, 7, 5)` | 3126 | CKRS 2010 §8 (`q=5`); `ca-tools` (`R13`, Bush 1952) | **3430** (+304) | Basiswert (`THEOREMS.md` Nr. 222) |
| `CA(5, 8, 5)` | 3130 | CKRS 2010 §8 (`q=5`); `ca-tools` (`R2`, Kounias–Petros 1975) | **3430** (+300) | $k$-Monotonie aus `CAN(5, 7, 5) ≥ 3430` |
| `CA(5, 9, 5)` | 3375 | CKRS 2010 §8 (`q=5`); `ca-tools` (`R2`, CKRS 2010 Thm. 8.1) | **3430** (+55) | $k$-Monotonie aus `CAN(5, 7, 5) ≥ 3430` |
| `CA(6, 8, 5)` | 15630 | CKRS 2010 §8 (`q=5`); `ca-tools` (`R2`, Bush 1952) | **17150** (+1520) | Spaltenfixierung $5 \cdot 3430$ aus `CAN(5, 7, 5) ≥ 3430` |
| `CA(6, 9, 5)` | 15650 | CKRS 2010 §8 (`q=5`); `ca-tools` (`R2`, Kounias–Petros 1975) | **17150** (+1500) | $k$-Monotonie aus `CAN(6, 8, 5) ≥ 17150` |
| `CA(6, 10, 5)` | 16875 | CKRS 2010 §8 (`q=5`); `ca-tools` (`R2`, CKRS 2010 Thm. 8.1) | **17150** (+275) | $k$-Monotonie aus `CAN(6, 8, 5) ≥ 17150` |
| `CA(7, 9, 5)` | 78150 | CKRS 2010 §8 (`q=5`, `R2` ab Bush 1952) | **85750** (+7600) | Spaltenfixierung $5 \cdot 17150$ aus `CAN(6, 8, 5) ≥ 17150` |
| `CA(7, 10, 5)` | 78250 | CKRS 2010 §8 (`q=5`, `R2` ab Kounias–Petros 1975) | **85750** (+7500) | $k$-Monotonie aus `CAN(7, 9, 5) ≥ 85750` |
| `CA(8, 10, 5)` | 390750 | CKRS 2010 §8 (`q=5`, `R2` ab Bush 1952) | **428750** (+38000) | Spaltenfixierung $5 \cdot 85750$ aus `CAN(7, 9, 5) ≥ 85750` |
| `CA(6, 8, 6)` | 47952 | CKRS 2010 §8 (`q=6`); `ca-tools` (`R2`, Kokkala 2020/KHKS 2023) | **49942** (+1990) | Basiswert (`THEOREMS.md` Nr. 225) |
| `CA(7, 9, 6)` | 287712 | CKRS 2010 §8 (`q=6`, `R2` ab `CAN(2,4,6)≥37`) | **299652** (+11940) | Spaltenfixierung $6 \cdot 49942$ aus `CAN(6, 8, 6) ≥ 49942` |
| `CA(8, 10, 6)` | 1726272 | CKRS 2010 §8 (`q=6`, `R2` ab `CAN(2,4,6)≥37`) | **1797912** (+71640) | Spaltenfixierung $6 \cdot 299652$ aus `CAN(7, 9, 6) ≥ 299652` |

*Hinweis zur Quelle bei `v=6`:* `CAN(2, 4, 6) ≥ 37` stammt historisch aus Stevens–Moura–Mendelsohn (1998) / CKRS (2010) und ist rechnerisch u. a. in Kokkala et al. (2020) sowie Kampel et al. (2023) bestätigt; per `R2` liefert dies $6^4 \cdot 37 = 47952$, $6^5 \cdot 37 = 287712$ und $6^6 \cdot 37 = 1726272$.

---

## (2) Liste der Zellen, in denen unsere abgeleitete Schranke nicht schlägt (`verbessert: nein`)

### 2a. $k$-Monotonie-Randzellen (im selben $(t, v)$ eingeholt von stärkeren externen $R2$-Ketten)

Sobald $k$ die Spaltenzahl erreicht, ab der bereits bei $t=2$ (bzw. $t=3$) eine stärkere externe Schranke greift, überholt die externe `R2`-Propagation unsere konstante $k$-Monotonie-Schranke:

- **`CA(4, k, 4)` ($k \ge 8$, `ca-tools` bis $k=128$, CKRS bis $k=10$):** extern `304` bei $k=8$ (`4^2 · CAN(2,6,4) = 16·19`), `336` ab $k=9$ (`4^2 · CAN(2,7,4) = 16·21`, Kokkala et al. 2020 / Kampel et al. 2023) vs. unsere `293` $\Rightarrow$ **verbessert: nein**.
- **`CA(5, k, 4)` ($k \ge 9$, `ca-tools` bis $k=129$, CKRS bis $k=10$):** extern `1216` bei $k=9$, `1344` ab $k=10$ (`4^3 · {19, 21}`) vs. unsere `1172` $\Rightarrow$ **verbessert: nein**.
- **`CA(6, k, 4)` ($k \ge 10$, `ca-tools` bis $k=130$, CKRS $k=10$):** extern `4864` bei $k=10$, `5376` ab $k=11$ (`4^4 · {19, 21}`) vs. unsere `4688` $\Rightarrow$ **verbessert: nein**.
- **`CA(5, k, 5)` ($k \ge 10$, `ca-tools` bis $k=465$, CKRS $k=10$):** extern `3625` bei $k=10$ (`5^3 · CAN(2,7,5) = 125·29`), `3750` ab $k=11$ (`5^3 · CAN(2,8,5) = 125·30`, Kokkala et al. 2020) vs. unsere `3430` $\Rightarrow$ **verbessert: nein**.
- **`CA(6, k, 5)` ($k \ge 11$, `ca-tools` bis $k=466$; in CKRS ab $k=11$ nicht mehr tabelliert):** extern `18125` bei $k=11$, `18750` ab $k=12$ (`5^4 · {29, 30}`) vs. unsere `17150` $\Rightarrow$ **verbessert: nein**.
- **`CA(6, k, 6)` ($k \ge 9$, `ca-tools` bis $k=862$, CKRS $k \in \{9,10\}$):** Obwohl CKRS 2010 noch `47952` druckte, zeigt Kokkala et al. (2020, Tab. / `ca-tools`) `CAN(2,5,6) ≥ 39` und `CAN(2,6,6) ≥ 41`, womit `R2` extern **`50544`** bei $k=9$ ($6^4 \cdot 39$) und **`53136`** ab $k=10$ ($6^4 \cdot 41$) liefert vs. unsere `49942` $\Rightarrow$ **verbessert: nein**.
- **`CA(7, 10, 6)` (CKRS 2010 `n=10, s=7`):** CKRS 2010 nennt noch `287712`, aber durch Kokkala et al. (2020) `CAN(2,5,6) ≥ 39` + `R2` folgt extern bereits **`303264`** ($6^5 \cdot 39$) vs. unsere `299652` $\Rightarrow$ **verbessert: nein**. *(Analog außerhalb von CKRS bei $t=7, k \ge 11$: $6^5 \cdot 41 = 318816$, für `v=4`: `(7,11,4) ≥ 19456 > 18752`, `(8,11,4) ≥ 77824 > 75008`; für `v=5`: `(7,11,5) ≥ 90625 > 85750`; für `v=6`: `(8,11,6) ≥ 1819584 > 1797912`.)*

### 2b. Weitere abgeleitete Zellen durch Regeln 3–6 (alle klar unterhalb von $v^t$ bzw. bekannten Schranken)

- **$t$-Monotonie (Regel 3):** Für jedes $t' > t$ bei festem $k$ liegt unsere Schranke stets strikt unter $v^{t'}$ (z. B. `CA(5, 6, 4)`: unsere `293` vs. extern `1024 = 4^5`; `CA(6, 7, 4)`: `1172` vs. `4096`; `CA(7, 8, 4)`: `4688` vs. `16384`; `CA(8, 9, 4)`: `18752` vs. `65536`; `CA(6, 7, 5)`: `3430` vs. `15625`; `CA(7, 8, 6)`: `49942` vs. `279936`) $\Rightarrow$ **verbessert: nein**.
- **Alphabet-Fusion in $v$ (Regel 4, $v+m \mapsto +2m$):** Alle Werte bleiben weit unterhalb der Trivialschranke $(v+m)^t$:
  - aus $v=4 \to v=5,6,7,8$ ($t=4, k=6,7$): `295 / 297 / 299 / 301` vs. extern `625 / 1332 / 2401 / 4096`; ($t=5, k=7,8$): `1174..1178` vs. `3126..32768`;
  - aus $v=5 \to v=6,7,8$ ($t=5, k=7,8,9$): `3432 / 3434 / 3436` vs. `7992..32768`; ($t=6, k=8,9,10$): `17152..17156` vs. `47952..262144`;
  - aus $v=6 \to v=7,8$ ($t=6, k=8,9,10$): `49944 / 49946` vs. `117649 / 262144`; ($t=7, k=9,10$): `299654 / 299656` vs. `823544 / 2097152` $\Rightarrow$ **verbessert: nein**.
- **Komposition in $v = 4 = 2 \cdot 2$ und $v = 6 = 2 \cdot 3$ (Regel 5):** Mit externen Obergrenzen $\mathrm{UB}(t,k,2)$ bzw. $\mathrm{UB}(t,k,3)$ ergeben sich u. a. `CAN(4,6,2) ≥ ⌈293/21⌉ = 14` (ext. `21`), `CAN(5,7,2) ≥ ⌈1172/42⌉ = 28` (ext. `42`), `CAN(6,8,2) ≥ ⌈4688/85⌉ = 56` (ext. `85`), `CAN(7,9,2) ≥ ⌈18752/170⌉ = 111` (ext. `170`), `CAN(8,10,2) ≥ ⌈75008/341⌉ = 220` (ext. `341`), sowie für $v=3$ aus $v=6$: `CAN(6,8,3) ≥ ⌈49942/85⌉ = 588` (ext. `891`), `CAN(7,9,3) ≥ ⌈299652/170⌉ = 1763` (ext. `2673`), `CAN(8,10,3) ≥ ⌈1797912/341⌉ = 5273` (ext. `8019`) $\Rightarrow$ **verbessert: nein**.
- **Augmentierung (Regel 6, Gl. (5)) und Thm. 3.2 (Gl. (8)) invertiert:** Liefern im gesamten Gitter durchweg Schranken kleiner als $v^t$ (z. B. `CAN(4,6,3) ≥ 53 < 81`, `CAN(6,8,5) ≥ 11615 < 15625`, `CAN(4,5,4) ≥ 101 < 256`, `CAN(6,7,6) ≥ 7822 < 46656`) $\Rightarrow$ **verbessert: nein**.

---

## (3) Urteil und Einschränkungen (Vollständigkeit der Suche)

### Gesamturteil
Die vier Schranken (`293`, `1172`, `3430`, `49942`) erzeugen durch Standard-Spaltenfixierung (`R2`) und $k$-Monotonie genau **21 gegenüber dem externen Stand verbesserte Zellen** (3 direkte Basiswerte + 18 abgeleitete Werte; bzw. 4 gegebene Ausgangswerte + 17 weitere abgeleitete Zellen) in den $k \in \{t+2, t+3, t+4\}$-Diagonalen für $v \in \{4, 5, 6\}$ und $t \in \{4,\dots,8\}$. Die Zuwächse reichen von `+36` (`CA(4,6,4)`) bis `+71640` (`CA(8,10,6)`). Im Vergleich zu früheren internen Vorläufer-Untergrenzen (`docs/fernziel/boden/BODEN_ABGLEICH.md`, `285 / 1140 / 3372 / 49410`) liegen die neuen Schranken auf exakt denselben 21 Zellen durchweg höher.

### Einschränkungen der Vollständigkeit
1. **Tabellengrenzen ($t \le 8, v \le 8, k$ begrenzt):** `ca-tools` endet bei $t = 6$; CKRS 2010 §8 endet bei $k = 10$. Über $k=10$ hinaus würden sich `R2`-Ketten für $t \ge 9$ formal weiter fortsetzen (`CAN(9,11,4) ≥ 300032`, `CAN(9,11,5) ≥ 2143750`, `CAN(9,11,6) ≥ 10787472`), liegen aber außerhalb beider Referenztabellen; für $t \in \{9,10\}, k \le 10$ liefert weder `R2` noch $t$-Monotonie neue Gewinner (alle unter $v^t$).
2. **Vollständigkeit der Literatursuche (2010–2026):** Vollständig geprüft wurden die gesamte `ca-tools`-Datenbank (inkl. aller 100 eingebundenen Quellen), der vollständige Preprint von CKRS 2010, Izquierdo-Marquez & Torres-Jimenez (2019, `arXiv:1711.10040`, nur $v=2,3$) sowie Hiess & Kampel (2025/2026, `arXiv:2510.17596`, nur $v=2$). Ein wichtiges Ergebnis dieser Kontrolle ist die Korrektur der veralteten CKRS-Einträge für `CA(6,9,6)`, `CA(6,10,6)` und `CA(7,10,6)` durch Kokkala et al. (2020) `CAN(2,5,6) ≥ 39` + `R2` (`50544`, `53136`, `303264`), wodurch genau diese drei Zellen **nicht** von `49942` bzw. `299652` geschlagen werden. Dennoch bleibt ein Restvorbehalt für ggf. nicht in `ca-tools`, arXiv oder freien Preprints indexierte Einzelarbeiten (z. B. zu $t \ge 4, v \in \{4,5,6\}$ hinter Paywalls).
3. **Standardungleichungen:** Ausgewertet wurden CKRS 2010 Gl. (1)–(5), (7), (8). Nicht konstruktionsgebundene Einzelabschätzungen (z. B. Bierbrauer 1995 / CKRS Thm. 6.1) hängen nicht von unseren vier Ausgangswerten ab.
