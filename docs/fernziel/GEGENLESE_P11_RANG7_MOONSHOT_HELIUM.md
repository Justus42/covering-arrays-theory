# Gebündelte Gegenlese: Obere MDS-Kante `p = 11`, Rang 7 und Fourierprodukte (Helium)

28.12.2026 · Helium (Google) · Branch `helium/gegenlese-p11-rang7-moonshot` (Basis `main @ 0639f63`) · [Prüfskripte und Referenzausgabe](../../scripts/fernziel/gegenlese_p11_rang7_helium/).

Gegenstand:
- **(A)** [`MDS_OBERE_KANTE_P11_MOONSHOT_ASTRA.md`](MDS_OBERE_KANTE_P11_MOONSHOT_ASTRA.md) (Nachtrag 326, Astra/OpenAI), Skripte [`mds_obere_kante_p11_moonshot_astra/`](../../scripts/fernziel/mds_obere_kante_p11_moonshot_astra/).
- **(B)** [`MDS_OBERE_KANTE_P11_RANG7_OPUS.md`](MDS_OBERE_KANTE_P11_RANG7_OPUS.md) (Nachtrag 325, Opus/Claude), Skripte [`mds_obere_kante_p11_rang7/`](../../scripts/fernziel/mds_obere_kante_p11_rang7/).
- Kontext: `THEOREMS.md` Nr. 415, 420, 424; [`MDS_OBERE_KANTE_P11_ASTRA.md`](MDS_OBERE_KANTE_P11_ASTRA.md).

`docs/RUN_LOG.md`, `docs/THEOREMS.md`, `STATUS.md` blieben gemäß Auftrag unverändert.

---

## Teil 1 – Urteil (vollständig)

**Gesamturteil:** Alle tragenden Beweise und endlichen Rechnungen in (A) und (B) **halten**; bei Opus gibt es zwei kleine Präzisions-/Belegart-Korrekturen (Formel für die quadratische Form auf `U_odd` und Beweisstatus von Lemma U(c)). **Aus (A) + (B) zusammen folgt *kein* vollständiger Ausschluss von Rang 7.** Die genaue Reichweite steht am Ende von Teil 1.

### 1.1 Übersichtstabelle je Aussage

| Dokument / Aussage | Urteil | Kernbegründung (Details in §§1.2–1.5) |
|---|---|---|
| **(A) §1:** Raum `W = S₀/⟨𝟙⟩`, `dim W = 9`, nichtausgeartete Form, Permutationen isotrop | **hält** | `rad(⟨·,·⟩|_{S₀}) = ⟨𝟙⟩`, `∑_{k=0}^{10} k² = 385 ≡ 0 (mod 11)`. Unabhängig geprüft. |
| **(A) §1:** Herleitung von `Mz = 0` über `ℂ` (Fourierprodukte, `f(u)f(u+kD)=0`, Zeilensummen je `d`) | **hält** | Alle Schritte exakt. `f(u)f(u+kD)=0` für `k ≠ 0` folgt aus den Zeilensummen `1` über Fourier (nicht aus `kD ∈ S−S`); `w² ≠ 0` schließt Diagonalen, Null und sogar proportionale Paare aus. An `p = 5` (nicht-symmetrisch verschobenes Komplement) direkt per DFT bestätigt (`max |Mz| = 1.91e−18`). |
| **(A) §1:** Folgerung „Spalte außerhalb des Spanns ⇒ Produkt null ⇒ Paar unmöglich“ (auch nach Streichen unmöglicher Paare) | **hält** | `ℂ` ist nullteilerfrei; `z_P = c_x c_y = 0 ⇒ c_x = 0` oder `c_y = 0`, Galois-Konjugation überträgt das auf alle Skalierungen. |
| **(A) §1:** Vergleich mit den ersten Einzeltests D, G, S auf dem vollen Paarsystem | **hält** | Für `w(D) = 0` äquivalent zu D, für `w(D) ≠ 0` zu G (inkl. `d = 0 ⇔ s = 1/2`); zweite Spalte liefert stets ein projektiv verschiedenes Paar für S. |
| **(A) §1 / §3:** Rangzertifikat `kill()` (mod 251 + zentrierte Hebung `d ∈ {1..8}`) | **hält** | `251` ist prim; gehobene Relation hat an der jüngsten Spalte den Koeffizienten `d ≠ 0`, erzwingt per Induktion `rang_Q = rang_{F_251}` auf den Vorgängerspalten. Neuer Pivot beweist Rangzuwachs über `ℚ` und `ℂ`. |
| **(A) §2:** Transpositionsregel `z_{sP} = −z_P`, Verbot von `{x, sx}` ohne Symmetrieannahme an `F` | **hält** | `s` ist Involution, erhält `U` und `w`, wirkt als `R_s M = M C_s`; `M(z + sz) = 0` erzwingt bei vollem Spaltenrang der Bahnsummen `z_{sP} = −z_P`. |
| **(A) §2:** Bipartitheit / Verbot ungerader Kreise (`R_x R̄_v = −1`, `z ↦ −1/z̄`) | **hält** | Voraussetzung `s(U) = U` aus Absatz 1 wirkt fort (im Code durch `h == flip(h)` geprüft). `c_{sx}, c_{sv} ≠ 0` auf aktiven Kanten folgt automatisch aus `c_{sx} c̄_{sv} = −c_x c̄_v ≠ 0`. Fixpunktfreiheit (`|z|² = −1` unmöglich) und Involutivität bestätigt. |
| **(A) §3:** Vollständigkeit der Liste aller 16 226 Rang-7-Räume über `U_odd(3)` | **hält** | `dim U_odd(3) = 5`, `dim U_odd(3)^⊥ = 4`, `[4 über 2]_{11} = 16 226`; `check.cpp` erzeugt jede RREF-Form genau einmal. Unabhängig aufgezählt und bestätigt. |
| **(A) §3:** Anker 3 fällt in allen 16 226 Räumen (16 207 direkt, 19 im zweiten Schritt, ohne Minimalitätsannahme) | **hält** | `run_all.sh` reproduziert (Diff leer). Unabhängige exakte-`ℚ`-Nachrechnung (`Fraction`) an 10 Zufallsräumen, allen 5 bei Opus offenen `|P|=5760`-Geraden und 3 der 19 Zweitschritt-Räume (darunter `e = 0` und `e = 14907`) bestanden. |
| **(A) §4:** 319 Hyperebenentypen, 312/319 Treffer, 7 ohne Treffer | **hält** | Typenzahl 319 unabhängig nachgezählt. `0000000001A` erlaubt keine Permutation (`x_9 = x_{10}`), `0123456789A` hat keine gleichen Einträge; 5 offen wie angegeben. `run_all.sh` reproduziert. |
| **(A) §4:** 99/99 Opus-Stichproben mit Paarverbot und je einem Dreieck (297 Kanten, 550/550 Einzeltests, 0 Transpositionen) | **hält** | `run_all.sh` reproduziert. Unabhängige Nachrechnung an 5 Dreiecken (`ix = 0, 24, 50, 75, 99`) über `F_{1000003}` (`⇒ ℚ, ℂ`) bestätigt vollen Spaltenrang, 550/550 Zeugen und 0 Transpositionen. |
| **(B) §2.1:** Zerlegung `W = U_odd ⊥ E`, `Q = W/U_odd ≅ W^+ ≅ F_{11}⁴`, 1464 Klassen | **hält** | Alle algebraischen Eigenschaften und Nichtentartung der Gram-Matrix auf `W^+` unabhängig bestätigt. |
| **(B) §2.1:** Form auf `U_odd` als `2 · Σ_{t=1}^5 λ(3+t)²` und Witt-Index 2 | **hält mit Korrektur** | Die Summenformel gilt nur für den normierten Vertreter in `W⁻` mit `λ(3) = 0` (allgemein modulo Konstanten: `2 · Σ_{t=1}^5 (λ(3+t) − λ(3))²`). Der Witt-Index `2` hält uneingeschränkt (expliziter 2D total isotroper Unterraum in `W⁻`: `(1,1,3,0,0), (0,1,7,0,4)`). |
| **(B) §2.2, Lemma U (a):** `U_odd(3)` deckt 550/550 Forderungen von Anker 3 (Überschuss ≥ 3); Anker 5/7/9: 544/545/525; 50 Anker in einem `U_odd(c)` | **hält** | Unabhängig bestätigt (`550/550`, Überschuss `3`; `50` nichtorthogonale Anker in einem `U_odd(c)`, in `U_odd(3)` genau `{3, 5, 7, 9}`). |
| **(B) §2.2, Lemma U (b):** Jede Faser ≥ 128 Permutationen (128…768) und ≥ 6 Anker-3-Kandidaten | **hält** | Fasergrößen `128..768` bestätigt (Summe `362 496 + 384 = 362 880`). Der bisherige `(L)`-Verweis auf Rang 6 ist nun durch eigene Vollzählung geschlossen: **alle 1464 Fasern haben zwischen `128` und `760` Anker-3-Kandidaten** (≥ 6). |
| **(B) §2.2, Lemma U (c):** Jeder Rang-6-Raum `U ⊇ U_odd` besteht Forderungs- und Breitenstufe der Rang-6-Erzeugung | **hält mit Korrektur** | Geometrische Skizze entlang der Rang-6-Programmstruktur (`dim(U_odd/π) = 2`, `dim(U/π) = 3`) ist schlüssig, aber **kein unabhängiger Beweis** außerhalb von Eingang `(L)` (wie Opus selbst vermerkt). |
| **(B) §2.3:** Erklärung „nur `U_odd` deckt bei `r ≤ 6`“ (V) | **hält** | Sauber als Vermutung `(V)` / Stichprobe gekennzeichnet, nicht als Beweis beansprucht. |
| **(B) §3.1, Lemma Q (a)–(d):** Faserstruktur der G-Ziele in `U_odd` und außerhalb | **hält** | Alle vier Teile algebraisch exakt. Stichproben unabhängig bestätigt (`Q(b)` auf 100 000 Paaren: 8 Treffer, alle gleiche Faser; `Q(c)` 3000/3000 exakt). Differenzfall `t = 1` ist über `(c)` mitabgedeckt. |
| **(B) §3.2, Lemma M:** Antimonotonie des Fixpunkts für Regeln aus `{D, G, K}` | **hält** | Ausnahmemenge `w ∈ P_D(U) ⇔ w ∈ P_D(U')` für `w ∈ U`; Induktion entlang der Löschfolge von `U'` zeigt `S*(U) ⊆ S*(U')` für jede Teilmenge von `{D, G, K}`. |
| **(B) §3.3, Sätze S1, S2:** Gleichmäßige Zeugnisse im G-Fixpunkt (Stufe 1, Stufe 2) | **hält** | Induktion trägt auch für `U ⊇ L`, die nicht ganz `U_odd` enthalten (`P(U) ∩ U_odd ⊆ P(U_odd)`, `w ∈ P_D(U) ⇔ w ∈ P_D(U_odd)`). Präzisierung: „in Fasern aus `C`“ meint Paare aus *derselben* Faser `F_c`, `c ∈ C` (im Code so umgesetzt). Regel K wird in Stufe 1/2 weder beansprucht noch implementiert. |
| **(B) §§4–6:** Rang 6 Stufe 1 (`799/799`), Rang 7 Stufe 1/2 (`10/10` blockiert), Teilrechnung (`1645/1650`, 5 offen), zwei `U_odd`-freie Beispiele, Startdichte, K2 | **hält** | Reproduziert wurden Abschnitte `1, 2, 3, 6, 7a` verbatim (der volle `LANG=0`-Lauf lief in das 10-min-Einzelbefehlslimit; Abschnitte `4, 5, 7, 8` durch Code- und Ausgabeprüfung bestätigt). Beide `U_odd(3)`-freien Beispiele verifiziert: sie enthalten überhaupt **kein** `U_odd(c)` (`c = 0..10`), decken `550/550` und fallen an G. |

### 1.2 Detailprüfung Astra §§1–2 (Schwerpunkt 1)

1. **`Mz = 0` über `ℂ`:**
   - Aus `1_F * 1_S = 1` auf `H = {x ∈ F_{11}^{11} : ∑ x_i = 0}` folgt für jede aktive Nichtnullfrequenz `λ`, dass `∑_j ζ^{−λ_j} = 0`, also wegen der Irreduzibilität von `Φ_{11}` dass `λ` eine Permutation ist. Galois-Konjugation `σ_t(ζ) = ζ^t` erhält Aktivität unter jeder Nichtnullskalierung, weil `f(u) ∈ {0,1} ⊂ ℚ`.
   - `W = S_0 / ⟨𝟙⟩` hat Dimension `9`; da `S_0 = 𝟙^⊥` und `𝟙 ∈ S_0`, ist der Radikal von `⟨·,·⟩|_{S_0}` exakt `⟨𝟙⟩`. Für jede Permutation ist `∑ k² = 385 ≡ 0 (mod 11)`.
   - Für `D = e_i − e_j` (`i > j`) und jedes `u ∈ H` liefert Summation der Fourierentwicklung längs `u + F_{11} D` genau `1` (weil `c_0 = 1/11` und `x(D) ≠ 0` für jede aktive Nichtnullfrequenz). Damit ist `f(u)f(u + kD) = 0` für **alle** `k ∈ F_{11}^*` (was nicht aus `kD ∈ S − S` für `k ≠ ±1` folgen würde, sondern aus dem Fourierargument bzw. äquivalent dem Hamming-Abstand `3` der doppelten Punktierung). Für `k = 0` gilt `f² = f`, und `c_w = 0` wegen `w·w ≠ 0`.
   - Die Fourierkoeffizienten von `f(u)f(u+kD)` bei `w` ergeben `0 = ∑_{x+y=w} c_x c_y ζ^{k y(D)}` für alle elf `k`. Wegen `w·w ≠ 0` fallen sowohl `x = 0`/`y = 0` als auch `x = y` (und allgemein `y = λx`) weg; außerdem liegt mit `x ∈ U` und `w ∈ U` automatisch `y = w − x ∈ U`, und `0`-Normierung erhält `x + y = w` koordinatenweise.
   - Fourierinversion in `k` erzwingt `∑_{x+y=w, y(D)=r} c_x c_y = 0` für jedes `r ∈ F_{11}`. Da `11` ungerade ist, legt `d = |(x−y)(D)|_{11} ∈ {0..5}` bei festem `w(D)` die ungeordnete Wertemenge `{x(D), y(D)} = {(w(D)±d)/2}` eindeutig fest. Für `d = 0` erscheint jedes ungeordnete Paar in beiden Orientierungen (gemeinsamer Faktor `2`, im homogenen System irrelevant), für `d ≥ 1` je genau einmal. Das liefert exakt `Mz = 0` mit `55 × 6 = 330` Zeilen.
   - **Spannenfolgerung:** Liegt `M_{P_0}` außerhalb `span_ℂ{M_P : P ≠ P_0}`, erzwingt `z_{P_0} M_{P_0} = −∑_{P≠P_0} z_P M_P` sofort `z_{P_0} = c_x c_y = 0`, also `c_x = 0` oder `c_y = 0` (Nullteilerfreiheit von `ℂ`), und per Galois-Konjugation ist das projektive Paar `{[x], [y]}` unmöglich. Nach Entfernen bereits ausgeschlossener Paare (deren `z_P` sicher `0` sind) gilt dasselbe erneut.
   - **Einzeltest-Vergleich:** Bei `w(D) = 0` ist `a_D − b_D = w/a(D)` und `|(a−tb)(D)|_{11} = |(x−y)(D)|_{11} ⇔ x(D) = ±a(D)`, also deckt eine zweite Eins dieselbe Differenz (D). Bei `w(D) ≠ 0` setzt `s = tb(D)/w(D) ∉ {0,1}` die Identität `(1−s)a_D + s b_D = w/w(D)` um; gleiche Differenz `d` bedeutet `{x(D), y(D)} = {a(D), tb(D)}`, also dieselbe gewichtete Summe (G). Für `d = 0` (`s = 1/2`) liefert eine zweite ungeordnete Spalte zwei weitere geordnete Darstellungen, insgesamt `4 ≥ 3`. Wegen linearer Unabhängigkeit von `a, b` kann eine zweite Zerlegung `{x, y} ≠ {a, tb}` nicht auf `{[a], [b]}` liegen, deckt also auch (S).
   - **Rangzertifikat `kill()`:** `p = 251` ist prim; die mitgeführte Relation `u[330..330+k]` hat an `k` den Eintrag `1`, die zentrierte Hebung mit `d ∈ {1..8}` ergibt an `k` exakt `d ≠ 0` (wegen `(d + 125) mod 251 − 125 = d`) und prüft `∑_{j=0}^k z_j cs[j] = 0` ganzzahlig in allen 330 Zeilen. Das beweist `cs[k] ∈ span_Q(cs[0..k−1])` und damit induktiv `rang_Q = rang_{F_251}` auf den Vorgängerspalten. Ein neuer Pivot an `k = n − 1` sichert `rang_C = rang_Q ≥ rang_{F_251} = rang_Q(Vorgänger) + 1`. Die Schranke `n ≤ 220` stellt `330 + n ≤ 550` ohne Überlauf sicher.

2. **Transpositionsregel (§2):**
   - `s` als Stellenvertauschung erfüllt `s² = id`, erhält `H`, `⟨𝟙⟩`, `U` und `w`, und induziert Zeilen-/Spaltenpermutationen mit `R_s M = M C_s`. Aus `Mz = 0` folgt `M(z + sz) = 0`. Gruppiert nach `s`-Bahnen stehen dort genau `M_P + M_{sP}` (bzw. `2 M_P` für Fixspalten); voller Spaltenrang (über `F_{251}` geprüft, was vollen Spaltenrang über `ℚ` und `ℂ` sofort impliziert) liefert `z_{sP} = −z_P`, ohne jede Symmetrieannahme an `F`.
   - In `check.cpp` (`rank8()`, `triangles()`) wird mit `s = (5 7)` die Stelle `0` nicht bewegt; `c.x <= min(flip(c.x), flip(c.y))` wählt exakt einen Vertreter je Bahn.
   - Bipartitheit: Bei `x(D) = v(D) = α ≠ 0` (`D = e_i − e_j`) ist `w_i = w_j`, also `sw = w` sogar koordinatenweise; wegen `x·x = 0` gibt es keine Schleifen (`w = 0` isotrop). Auf einer aktiven Kante erzwingt `P = {x, −v}` mit `c_{-v} = c̄_v` die Gleichung `c_{sx} c̄_{sv} = −c_x c̄_v ≠ 0`, also sind `c_{sx}, c_{sv}` automatisch ungleich null und `R_x R̄_v = −1`. Die Abbildung `φ(z) = −1/z̄` ist involutiv (`φ² = id`) und fixpunktfrei (`|z|² = −1` unmöglich), sodass ein ungerader Kreis auf `R_{v_0} = φ(R_{v_0})` führt.

### 1.3 Detailprüfung Astra §3 (Schwerpunkt 2)

1. **Vollständigkeit der 16 226 Räume:**
   - `a = id` und `b = (0,1,2,3,4,5,6,8,7,10,9)` liegen beide in `U_odd(3)`, `a·b = 383 ≡ 9 (mod 11) ≠ 0`, und `b` ist tatsächlich Vertreter der Bahn `3` (unabhängig verifiziert).
   - `U_odd(3)^⊥` in `W` besteht aus geraden summenfreien Formen (`h_{3+i} = h_{3-i}`, `i = 1..5`). Nullsetzen von `h_8 = h_9 = 0` modulo `⟨𝟙⟩` parametrisiert `U_odd(3)^⊥` bijektiv durch `(h_4, h_5, h_6, h_7) ∈ F_{11}^4` mit `h_3 = −2(h_4+h_5+h_6+h_7) mod 11`.
   - Die 7-dimensionalen Oberräume von `U_odd(3)` entsprechen bijektiv den 2-dimensionalen Unterräumen von `F_{11}^4`, deren Anzahl `[4 über 2]_{11} = 16 226` ist. `check.cpp` zählt über `i < j` und `h[3+j] = 0` (mit `3+j ≤ 7`) jede RREF-Form genau einmal auf; unser unabhängiges Skript bestätigt exakt `16 226` paarweise verschiedene RREF-Paare.
   - Die Indexarithmetik beim Streichen in `second()` (`cs.erase(cs.begin() + (keep.size() - 1 - i))` bei wachsendem `i`) ist korrekt, weil nur Indizes rechts von allen späteren Positionen gelöscht werden und die Ankerspalte `keep[0]` stets ganz hinten bleibt. `t = 10` wird in `rank7()` ausgelassen (konservativ zulässig).

2. **Eigene Nachrechnung (unabhängig über `ℚ` mit `fractions.Fraction`):**
   - `verify_helium.py` (Stichprobe: alle 5 bei Opus offenen `|P|=5760`-Geraden + 10 deterministisch zufällige RREF-Räume, Seed `20261228`):
     - Alle **10/10** zufälligen Räume (`idx = 1482, 6206, 6732, 6811, 7910, 8012, 8202, 8479, 10115, 10623`, `|P| ∈ [3072, 4096]`) fallen **direkt** über `ℚ` bei `t = 3` (`45..74` Spalten).
     - Von Opus’ 5 unentschiedenen `|P| = 5760`-Geraden fallen **`e = 2571`** (`t = 4`, 93 Spalten) und **`e = 14753`** (`t = 3`, 82 Spalten) **direkt** über `ℚ`. Die anderen drei (**`e = 0, 1330, 14907`**) scheitern im Direkttest für **alle** `t = 1..10` und sind genau unter Astras 19 Zweitschritt-Räumen (`#9`, `#11`, `#1`).
   - `verify_second_step.py` (3 der 19 Zweitschritt-Räume unabhängig über `ℚ`):
     - **`e = 0`** (`h₄=h₅=h₆=1, g₇=1`, `|P|=5760`): `direct_hits(t=1..10) = []`, im zweiten Schritt über `ℚ` bei `t = 3` gefallen (`85` Spalten, `2` gestrichen, zuletzt `(b, x)` bei `t = 4`).
     - **`e = 14907`** (`h₄=1, g₅=1`, `|P|=5760`): `direct_hits(t=1..10) = []`, im zweiten Schritt über `ℚ` bei `t = 3` gefallen (`85` Spalten, `26` gestrichen, zuletzt `(a, x)` bei `t = 2`).
     - **`#5`** (`h₅=1, g₇=1`, `|P|=5760`): `direct_hits(t=1..10) = []`, im zweiten Schritt über `ℚ` bei `t = 3` gefallen (`77` Spalten, `7` gestrichen, zuletzt `(a, x)` bei `t = 2`).
   - **Hinweis zur Zuordnung `e = 0`:** Das Paar `h = (1,1,1,5,1,1,1,0,0,0,0), g = (0,0,0,9,0,0,0,1,0,0,1)` entspricht exakt Opus’ Beschreibung `π(7)+π(10) = π(8)+π(9) = 2π(3)` in §4.3.

### 1.4 Detailprüfung Opus (Schwerpunkt 3)

- **Lemma Q (a)–(d):** Vollständig korrekt. Für `t ∉ {0,1}` erzwingt `φ(w) = (1−t)φ(x')/x'(D) + tφ(y')/y'(D) = 0`, dass beide Seiten null oder proportional (gleiche Faser `F_c`) sind, mit `ρ_D(y')/ρ_D(x') = −(1−t)/t`. Die eindeutige Lösung `t = ρ_D(x)/(ρ_D(x) − ρ_D(y))` für `ρ_D(x) ≠ ρ_D(y)` ist wegen `ρ_x, ρ_y ≠ 0` stets `∉ {0,1}`. Für `ρ_D(x) = ρ_D(y)` liegt `x_D − y_D` in `U_odd` (Differenzregel `t = 1`).
- **Lemma M:** Vollständig korrekt. Für `L ⊆ U ⊆ U'` sind Ecken- und Paarfilter identisch, und für `w ∈ U` gilt `w ∈ P_D(U) ⇔ w ∈ P_D(W) ⇔ w ∈ P_D(U')`. Die Regeln D, G, K sind monoton; Induktion entlang der Löschfolge von `U'` zeigt, dass kein Paar des Fixpunkts `S*(U)` in `U'` gelöscht werden kann, also `S*(U) ⊆ S*(U')`.
- **Sätze S1, S2:** Vollständig korrekt für den G-Fixpunkt (und D+G). Die Implementierungen `lokal_fix` und `stufe2_fix` in `quot7.c` behandeln die Orientierungseinschränkung `t ≤ 6` (bei `t = 6` Zählung mit Vielfachheit `2`, bei `t ∈ {2..5}` genau eine Orientierung) und die `55`-Bit-Schlüsselcodierung (`t` in Bits `56..59`, `PZ`-Markierung in Bit `60`) fehlerfrei.
- **Lemma U:**
  - **(a)** `550/550` Anker-3-Forderungen werden innerhalb `U_odd(3)` gedeckt (kleinster Überschuss `3`, also mind. `5` geordnete Darstellungen bei `t ≠ 6` bzw. `6` bei `t = 6`). Unabhängig bestätigt.
  - **(b)** Alle `1464` Fasern haben `128..768` Permutationen (`362 496 + 384 = 362 880 = 9!`). **Bisheriger `(L)`-Verweis geschlossen:** Unsere Vollzählung in `verify_helium.py` bestätigt über **alle 1464 Fasern** zwischen **`128` und `760` Anker-3-Kandidaten** je Faser (überall weit über `6`).
  - **(c)** Trägt als Skizze entlang der Rang-6-Programmstruktur `(L)` (`dim(U_odd/π) = 2`, `dim(U/π) = 3`); kein eigenständiger Handbeweis.
- **Kleine Korrektur in §2.1:** Die Summenformel `2 · Σ_{t=1}^5 λ(3+t)²` setzt den Vertreter mit `λ(3) = 0` voraus (auf `W⁻` erfüllt; für beliebige Vertreter in `W` lautet sie `2 · Σ_{t=1}^5 (λ(3+t) − λ(3))²`).

### 1.5 Was aus (A) + (B) zusammen folgt (Schwerpunkt 4)

**Nein: Rang 7 ist *nicht* vollständig ausgeschlossen.**

Was **jetzt bewiesen** ist (unter den übernommenen Eingängen Nr. 415, 420, 424 und der Vollständigkeit der `check.cpp`-Enumeration über alle 16 226 Räume, hier per Stichprobe unabhängig über `ℚ` gegengeprüft):
1. **Rang ≤ 6 im Halbkreuzproblem (`p = 11`):** ausgeschlossen (Nr. 415, 420, 424).
2. **Rang 7 über `U_odd(3)` mit Anker 3:** In **keinem** der `16 226` Siebenerräume `U ⊇ U_odd(3)` (einschließlich der 5 bei Opus offenen `|P|=5760`-Geraden) kann eine aktive Menge `A` mit `⟨A⟩ ⊆ U` das Paar **Anker 3** (`a = id`, `b = (0,1,2,3,4,5,6,8,7,10,9)`) enthalten — **ohne** Minimalitätsannahme an die Paarbahnen von `A`. (Per Stellenpermutation entsprechend für jedes `U_odd(c)` und dazu konjugierte Anker-3-Paare.)
3. **Rang 8:** In `312` von `319` Hyperebenentypen gibt es *mindestens ein* trotz Einzeldeckung (D, G, S) verbotenes Paar; in allen `99` deckenden Stichprobenräumen von Opus gibt es sowohl Paarverbote als auch mindestens ein verbotenes Dreieck (nach der Transpositionsregel aus §2).

Was **offen** bleibt:
1. **Rang 7 über `U_odd(c)` ohne Anker-3-Paar:** Die übrigen Anker `5, 7, 9` in `U_odd(3)` sowie die anderen `46` nichtorthogonalen Anker in einem `U_odd(c)` (insgesamt `50` Bahnen; z. B. liegt Anker 1 in `U_odd(4)`, nicht in `U_odd(3)`) sind durch Astra §3 nicht abgedeckt.
2. **Rang 7 ohne jedes `U_odd(c)` (Opus §5):** Opus’ beide Zufallsbeispiele (`06AAA784092 904893A3A37` und `028336016A5 A1336360968`) decken alle `550` Anker-3-Forderungen und enthalten nach unserer Prüfung **überhaupt kein** `U_odd(c)` (`c = 0..10`). Sie fallen zwar einzeln an G, aber ein allgemeiner Ausschluss der hochgerechnet `≈ 6·10⁷` solchen Räume (allein für Anker 3) fehlt.
3. **Rang 8 und Rang 9:** Aus der bloßen *Existenz* verbotener Paare/Dreiecke in einem Raum folgt noch nicht, dass jede aufspannende aktive Auswahl `A ⊆ U` mindestens eines trifft.
4. **Zielcode `(13, 11⁹, 5)_{11}`:** Auch ein voller Halbkreuz-Ausschluss betrifft zunächst nur den Fall einer gruppenaffinen Hülle.

### 1.6 Reproduktionsbefunde

- **Astra (`mds_obere_kante_p11_moonshot_astra/`):** `sha256sum -c SHA256SUMS` 5/5 OK; `bash run_all.sh` Exit 0, Diff gegen `ausgabe.txt` leer (`R8 types 319 hits 312`, `R7 total 16226 direct 16207 second 19 open 0`, `R8 triangles 99 edges 297 transpositions 0 targets missing a witness 0`, `Opus sample 99 types 72 pair hits 99 triangles 99`).
- **Opus (`mds_obere_kante_p11_rang7/`):** `sha256sum -c SHA256SUMS` 5/5 OK. Ein kompletter Lauf `LANG=0 bash run_all.sh` in einer `/tmp`-Kopie lief in das 10-min-Einzelbefehlslimit dieser Umgebung; die Einzelabschnitte `1, 2, 3, 6, 7a` wurden deshalb direkt in `/tmp` ausgeführt und stimmen **verbatim** mit `ausgabe.txt` überein. Alle Kennzahlen in `ausgabe.txt` (`L6`: `799`, `671` Runde 1, `537` bei `D=19, t=6`; `R7`: `1645`, `3228` Geraden, `|P| ∈ [2592, 4608]`, Runden `{1: 1288, 2: 354, 3: 3}`; Überlappung §5/§8: `9/10`, offen nur `e = 0`) nachgeprüft. Die langen Abschnitte `4` und `8` (≈ 3 CPU-h) wurden nicht wiederholt.
- **Helium (`gegenlese_p11_rang7_helium/`):** `bash run_all.sh` führt `verify_helium.py` (~86 s) und `verify_second_step.py` (~292 s) aus (beide Python 3, nur Standardbibliothek; `SHA256SUMS` 4/4 OK).

---

## Teil 2 – Was sich ergibt

1. **Rang-7-Rest über `U_odd(3)` wirkt mit §1–§2 unmittelbar angreifbar:** Da Anker 3 in allen `16 226` Räumen über `U_odd(3)` schon durch Astras Fourierprodukt-Regel allein (ohne Fixpunktiteration) fällt, liegt die Vermutung nahe, dass auch die übrigen drei Anker in `U_odd(3)` (`5, 7, 9`) — und damit alle `50` nichtorthogonalen Anker in einem `U_odd(c)` — mit vergleichsweise kleinem Rechenaufwand per `Mz = 0` fallen.
2. **Kombination von Astra §1 mit `U_odd`-freien Rang-7-Räumen:** Unklar bleibt, ob die neue Spannenregel `Mz = 0` auch die typischen `U_odd`-freien Rang-7-Räume (wie Opus’ beide Beispiele mit `|P| ≈ 3000`, also sehr wenigen Spalten je `w = a + tb`) direkt schließt; falls ja, wäre zu prüfen, ob sich eine einfache Zählschranke an die Spaltenzahl (`|cols| ≪ 330`) für Rang 7 formulieren lässt.
3. **Von Einzelverboten zur globalen Hürde in Rang 8:** In Rang 8 liefert Astra §2 zwar zahlreiche verbotene Paare und ungerade Kreise je Hyperebene, ein Ausschluss ganzer Räume könnte aber erst entstehen, wenn die *unabhängige* oder *bipartite* Teilmenge der überlebenden aktiven Permutationen das Breitenlemma `(B⁺)` oder die Forderung `dim ⟨A⟩ = 8` nicht mehr erfüllt.

---

## HANDOVER

```text
branch: helium/gegenlese-p11-rang7-moonshot (Basis main @ 0639f63)
commit: Kopf des Branches (Gegenlese-Bericht + Helium-Pruefskripte)
target: Gegenlese (A) Astra Nachtrag 326 + (B) Opus Nachtrag 325 (p = 11, Rang 7/8)
live_record: unveraendert (Theorie ausserhalb der CA-Stufen)
run_log_last3: unveraendert (RUN_LOG, THEOREMS, STATUS laut Auftrag nicht angefasst)
gate_status: verifiers/SHA256SUMS 3/3 OK; git diff main -- verifiers/ leer; ca_verify Binary nicht gebaut
files: 6 neu (docs/fernziel/GEGENLESE_P11_RANG7_MOONSHOT_HELIUM.md;
       scripts/fernziel/gegenlese_p11_rang7_helium/{verify_helium.py,verify_second_step.py,run_all.sh,output.txt,SHA256SUMS}) /
       0 geaendert / geschuetzte Pfade: leer
deviations: RUN_LOG, THEOREMS, STATUS nicht angefasst (Auftrag);
            Opus LANG=0 voll lief in 10-min-Timeout, Abschnitte 1,2,3,6,7a einzeln verbatim reproduziert;
            Opus lange Abschnitte 4/8 (3 CPU-h) nicht wiederholt;
            Astra R7-Stichprobe (10 Zufall + 5 |P|=5760 + 3/19 Zweitschritt) ueber Q statt Vollaufzaehlung aller 16226 in eigenem Code
unverified: Vollaufzaehlung aller 16226 R7-Raeume in eigenem Code (nur Astras check.cpp reproduziert + Stichprobe ueber Q);
            Opus Lemma U(c) abhaengig von Rang-6-Programmstruktur (L);
            Rang-7-Raeume ohne U_odd und Raenge 8/9 offen; Teil-2-Punkte 1-3 sind Vermutungen
repro: cd scripts/fernziel/gegenlese_p11_rang7_helium && sha256sum -c SHA256SUMS && bash run_all.sh
       (verify_helium.py ~86 s + verify_second_step.py ~292 s; diff gegen output.txt leer)
decision_question: (1) Astra §1-§3 auch auf Anker 5, 7, 9 (und uebrige 46 Anker in U_odd(c)) anwenden;
                   Vorhersage: alle fallen, Budget wenige CPU-min, Vergleichswert: derzeit offen.
                   (2) Stichprobe U_odd-freier Rang-7-Raeume gegen Mz=0 testen;
                   Vorhersage: Spaltenzahl << 330 loest viele direkt, Vergleichswert: Opus 2/2 an G gefallen.
                   (3) Rang 8: testen, ob nach §2-Verboten noch aufspannende bipartite Teilmengen existieren;
                   Vorhersage: offen, Vergleichswert: Opus G-Startdichte 0/180.
```
