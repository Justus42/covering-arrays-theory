Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Vermutung (LV): Widerlegung der globalen Form, zwei Zählprofile im Fenster und Verhältnis zu (St)

25.12.2026 · Neon · Lesestand `main @ efa60ea` · Theoriebeitrag (nur neue Datei, keine bestehenden Dateien geändert). Bezug: [`docs/THEOREMS.md`](../THEOREMS.md) Nr. 302, 305, 307, 379, 386, 387; [`GEGENLESE_KD_SPEKTRAL_OPUS.md`](GEGENLESE_KD_SPEKTRAL_OPUS.md) (§2b, §4b, §6, Teil 2); [`LEMMA_Z_GROSSCODE_FABLE.md`](LEMMA_Z_GROSSCODE_FABLE.md) (Nr. 377).

---

## 1. Ergebnis und Urteil

**Antwort auf die Vermutung `(LV)` (Ergebnis (c), mit scharfer Abgrenzung zu (b)):**

1. **Die wörtliche Vermutung `(LV)` ohne Fensterbedingung ist unbedingt falsch (Sätze 1a und 1b).** Es gibt elementare, echte geradeneinfache blockierende Mengen $S \subseteq [q]^{q+2}$ mit $L(S) / (q^2(|S| - B)) = \Theta(q) \to \infty$:
   - **Paritätshyperebene $H \subseteq (\mathbb{Z}/q\mathbb{Z})^{q+2}$** (für **jedes** ganze $q \ge 2$): $|H| = qB$, $d = (q-1)B$, $H_0 = 0$, und exakt $L(H) = \Lambda_3(H) = \frac{q+1}{2} \cdot q^2 d$. Schon bei $q = 3$ ist $L(H)/(q^2 d) = 2 > 0,97$.
   - **Linearer Kern plus zwei Randhyperebenen $S = V_0 \cup W_1 \cup W_2 \subseteq H$** (für **jede** Primzahlpotenz $q \ge 2$): $d = (2 - \frac{3}{q} + \frac{1}{q^2})B < 2B$ und strikt $L(S)/(q^2 d) > \frac{q-1}{2}$.
   *(Die Messung $L \le 0,97\,q^2 d$ aus Opus §6 erfasste nur 53 kleine Arrays/Zeugen mit $q \le 5$, keine dieser Familien.)*

2. **Im Fenster $|S| = B + cQ$ (Fenster-`(LV)`, kurz `(LV)_W`): Zwei vollständige Zählprofile mit $L(S) = \Theta(q \cdot q^2 d) \gg q^2 d$ bestehen alle bekannten Bilanzen (Sätze 2a und 2b).**
   - **Profil I (Loch-Tiefmuldenprofil, verlustfrei $\Lambda_3 = 0$, für jedes $C > 4$):** Alle schweren Flächen haben $m = \lfloor(q+1)/2\rfloor$ (Maximum von `(V)`), $\mathrm{cov} \in \{0, 1, 2\}$ global, $L(S) = H_0 = \frac{C-4}{4C}\,q \cdot q^2 d + O(q^2 d)$. Es erfüllt **alle 25 bekannten Bilanzen gleichzeitig** (exakt in Brüchen geprüft für $q = 65 \dots 65537$, $C = 5, 8, 16$): N14, Flächenform, Lochbilanz, **(V) global**, **(L)** (Flächen, Würfel, Geraden `(G)`, Gesamtraum), **(FE)**, **(E″)** (Gleichheit), `(H)`, `(P)`, `(Q)`, **(LS)** (exakte Gleichheit), `(LSK)`, `(L4)`, F4c, Lemma 5a, F2, die lokale Flächenidentität (Gleichheit $0 = 0$), **Satz S2** (für $P_{KR} = 0$ und $P_{KR} = Jd$) sowie das volle $2\times 2$-Krawtchouk-SDP (**Satz S3**). Die schweren Dreierschnitte sind explizit als geradeneinfache 3-Flügel-Sterne der Größe $(3q-1)/2$ in $[q]^3$ realisierbar; der volle Stern ist nach Nr. 377 §5 lokal erfüllbar.
   - **Profil II ($\Lambda_3$-Tiefmuldenprofil, lochfrei $H_0 = 0$, für jedes $C \ge 4$):** Bei $C = 5$, $m = \lfloor 11q/20 \rfloor$, $\mathrm{cov} \in \{1, 2, 3\}$, $H_0 = 0$ gilt $L(S) = \Lambda_3 = N_3 \approx \frac{3}{40}\,q \cdot q^2 d$ mit exakter Eckeninzidenz $3 N_3 = J h \cdot n_3(F)$, Gleichheit in der lokalen Flächenidentität und Erfüllung aller übrigen Bilanzen (außer der hier nicht anwendbaren Voraussetzung $\mathrm{cov} \le 2$ von `(V)`), inkl. `(L)`, `(FE)`, `(E″)`, Flächenform, `(LS)`, F4c, Satz S2 und Satz S3. An der Kante $C = 4$ liefert $m = q$ mit $\mathrm{cov} \le 4$ analog $L(S) = \Lambda_3 \approx \frac{q}{4} \cdot q^2 d$.
   - **Doppelköpfiges Hindernis gegen Opus Teil 2 Punkt 2:** Die Vermutung, der Verlust sitze bis auf $O(cB)$ allein an Flächen mit $m_F > (q+1)/2$, scheitert auf Ebene aller bekannten Bilanzen an Profil I ($\Lambda_3 = 0$, $m_F \le (q+1)/2$, dennoch $L = H_0 = \Theta(qB)$ für $C > 4$). Umgekehrt zeigt Profil II, dass auch ein Beweis von $H_0 = O(B)$ allein `(LV)_W` nicht liefert.

3. **Verhältnis zwischen `(LV)` und `(St)` (Satz 3, Abgrenzung zu (b)):**
   - Über R″ (Nr. 371) und S2a (Nr. 386) gilt `(St) + (LV)_W ⇒ Lemma Z`; unter `(St)` ist `(LV)_W` also gleichwertig zu Lemma Z selbst.
   - Eine direkte Reduktion `(LV)_W ⇒ (St)` liegt nicht vor: `(LV)_W` betrifft nur $(q+2)$-dimensionale Fensterarrays, und in einer einzelnen Schicht $S_\lambda \subseteq [q]^q$ kann der analoge Flächenverlust $\sum_F (m_F - 1)(m_F - 2)$ identisch $0$ sein ($m_F \in \{1, 2\}$), während $M_\lambda \approx \binom{q}{2} c_\lambda$ `(St)` maximal verletzt (Nr. 379 §3).
   - Eine bilanzbasierte Reduktion `(St) ⇒ (LV)_W` ist ausgeschlossen: In **beiden** Fensterprofilen I und II (z. B. $C = 5$, $\varepsilon = 11/q$ bzw. $\varepsilon = 9/q$) liegen alle Konfliktkanten jeder Ankerschicht in $R \cap S_\lambda$, sodass $M_\lambda \le \frac{1}{2}|R \cap S_\lambda| = O(q \cdot c_\lambda) = o(q^2 c_\lambda)$ **`(St)` um den vollen Faktor $q$ erfüllt**, während $L(S) = \Theta(q \cdot q^2 d)$ **`(LV)` um den vollen Faktor $q$ verletzt**.

4. **Benötigte Zusatzinformation (§5):** Vier konkrete Strukturinformationen jenseits aller bisherigen Bilanzen — darunter die exakte Kugelloch-Monotonie $L(S \cup \{x\}) - L(S) = 2q + 3 + 2 E(x)$ (Satz 4), eine echte Obergrenze an $H_0(S)$, die 5-/6-Spalten-Verriegelung der 3-Flügel-Sterne bzw. Dreifachecken aus Gleichheit in `(LS)`, sowie ein 3-Punkt-/Terwilliger-Argument, das $H_0$ ($g = -1$) von $\Lambda_3$ ($g \ge 2$) trennt und $1_R \le 1_{\mathrm{Hol}}$ sieht.

| Aussage | Status / Belegart | Ergebnis |
|---|---|---|
| **Satz 1a** (Paritätshyperebene $H$) | Handbeweis (echtes $S$), exakt geprüft für $q = 2, 3, 4$ | $d = (q-1)B$, $L(H) = \frac{q+1}{2}\,q^2 d$ (alle $q \ge 2$) |
| **Satz 1b** ($V_0 \cup W_1 \cup W_2 \subseteq H$) | Handbeweis (echtes $S$), exakt geprüft für $q = 2, 3, 4$ | $d < 2B$, $L(S)/(q^2 d) > \frac{q-1}{2}$ (alle Primzahlpotenzen $q$) |
| **Satz 2a** (Profil I: Loch-Tiefmulde) | Zählprofil (kein Array), 25 Bilanzen exakt (Brüche) | $C > 4$, $\Lambda_3 = 0$, **(V) global**, $L = H_0 = \frac{C-4}{4C} q \cdot q^2 d + O(q^2 d)$ |
| **Satz 2b** (Profil II: $\Lambda_3$-Tiefmulde) | Zählprofil (kein Array), alle Bilanzen exakt (Brüche) | $H_0 = 0$, $C = 5$ ($\mathrm{cov} \le 3$): $L = \Lambda_3 \approx \frac{3}{40} q \cdot q^2 d$; $C = 4$ ($\mathrm{cov} \le 4$): $\approx \frac{q}{4} q^2 d$ |
| **Satz 3** (Trennung von `(St)` und `(LV)_W`) | Folgerung aus Profil I/II + R″ + S2a | `(St)` erfüllt mit $M_\lambda = O(q c_\lambda)$, `(LV)` verletzt um Faktor $\Theta(q)$ |
| **Satz 4** (Kugelloch-Monotonie & `(LS)`-Starrheit) | Handbeweis (exakte Identitäten) | $L(S \cup \{x\}) - L(S) = 2q + 3 + 2 E(x)$; Gleichheit in `(LS)` erzwingt 3-Flügel-Sterne |

---

## 2. Notation und Skalierung der Flächenform

Notation wie in Nr. 386 und [`GEGENLESE_KD_SPEKTRAL_OPUS.md`](GEGENLESE_KD_SPEKTRAL_OPUS.md): $n = q + 2$, $B = q^q$, $Q = q^{q-2} = B/q^2$, $J = \binom{q+2}{2} = \frac{(q+2)(q+1)}{2}$. $S \subseteq [q]^n$ ist geradeneinfach (Mindestabstand $\ge 2$) und blockierend ($m_F := |S \cap F| \ge 1$ für jede 2-Fläche $F$), mit $|S| = B + d$ und (im Fenster) $d = cQ$. Mit $H_0 := |\{x \notin S : \mathrm{cov}(x) = 0\}|$ und $\Lambda_3 := \sum_{x \notin S, \mathrm{cov}(x) \ge 1} \binom{\mathrm{cov}(x) - 1}{2}$ gilt exakt:
$$L(S) := H_0 + \Lambda_3 = 2 P_2(S) - (q - 1)B - (q^2 + q - 1)d = \sum_F (m_F - 1)^2 - (q - 1)B - \frac{q^2 - q - 4}{2}\,d \ge 0.$$

Sei $e_F := m_F - 1 \in \{0, 1, \dots, q - 1\}$ (wegen Geradeneinfachheit ist $m_F \le q$) und $\bar{e}_{\mathrm{ex}} := \frac{\sum_F e_F^2}{\sum_F e_F}$ das überschussgewichtete Mittel von $m_F - 1$. Da $\sum_F e_F = J d$, lautet die Flächenform nach Division durch $q^2 d = cB$:
$$\frac{L(S)}{q^2 d} = \frac{1}{2}\!\left(1 + \frac{3}{q} + \frac{2}{q^2}\right)\bar{e}_{\mathrm{ex}} - \frac{q - 1}{c} - \frac{q^2 - q - 4}{2 q^2}. \tag{1}$$

**Triviale Obergrenze und Schärfe von `(LV)_W`:**
- Aus $e_F \le q - 1$ folgt für **jedes** geradeneinfache blockierende $S$ die triviale Schranke $L(S) \le \frac{q^3 + q^2 - 2q + 2}{2} d - (q - 1)B$, also stets $L(S)/(q^2 d) \le \frac{q + 1}{2} + O(1/q)$.
- Im Fenster $d = cQ$ erzwingt N14 ($L \ge 0$) bereits $\bar{e}_{\mathrm{ex}} \ge \frac{2(q-1)}{c} - O(1)$. Die Fenster-Vermutung `(LV)_W` ($L(S) \le \kappa q^2 d$) behauptet nach (1) genau, dass $\bar{e}_{\mathrm{ex}}$ diesen N14-Boden nur um eine **additive Konstante** $2\kappa + O(1)$ überschreiten darf:
  $$\text{(LV)}_W \iff \bar{e}_{\mathrm{ex}} \le \frac{2(q - 1)}{c} + O_C(1).$$
  Jede noch so kleine lineare Anhebung $\bar{e}_{\mathrm{ex}} = \left(\frac{2}{c} + \delta\right) q$ ($\delta > 0$) verletzt `(LV)_W` um den maximal möglichen Faktor $\Theta(q)$.

---

## 3. Widerlegung der wörtlichen Vermutung `(LV)` durch echte Mengen

### Satz 1a (Paritätshyperebene, alle ganzen $q \ge 2$)

Für jedes ganze $q \ge 2$ ist die Paritätshyperebene
$$H := \left\{x \in (\mathbb{Z}/q\mathbb{Z})^{q+2} : \sum_{i=1}^{q+2} x_i \equiv 0 \pmod q\right\}$$
geradeneinfach und blockierend mit $|H| = qB$, $d = (q - 1)B$, $H_0(H) = 0$ und
$$L(H) = \Lambda_3(H) = \frac{q + 1}{2} \cdot q^2(|H| - B).$$

*Beweis.* Zwei Zeilen in $H$ können sich nicht in genau einer Koordinate unterscheiden (sonst wäre ihre Summe verschieden); also ist $H$ geradeneinfach. In jeder 2-Fläche (zwei freie Koordinaten $x_i, x_j$) besitzt $x_i + x_j \equiv c_F \pmod q$ exakt $q$ Lösungen, also $m_F \equiv q \ge 1$. Jeder Punkt $x \notin H$ hat Summe $s \not\equiv 0$ und besitzt in jeder der $q + 2$ Koordinaten genau einen Nachbarn in $H$ (durch Ersetzen von $x_i$ durch $x_i - s$), also $\mathrm{cov}(x) \equiv q + 2$. Da $|[q]^{q+2} \setminus H| = (q - 1)q^{q+1} = q d$, folgt
$$L(H) = q d \cdot \binom{q + 1}{2} = \frac{q + 1}{2} \cdot q^2 d.$$
(Kontrolle über die Flächenform: $J B (q-1)^2 - (q-1)B - \frac{q^2-q-4}{2}(q-1)B = \frac{q^2(q+1)}{2}(q-1)B$.) ∎

*Folgerung:* Die wörtliche Vermutung `(LV)` ist für alle $q \ge 2$ falsch; bereits bei $q = 3$ liefert $H$ den Quotienten $L(H)/(q^2 d) = 972/(9 \cdot 54) = 2 > 0,97$.

### Satz 1b (Echte Gegenbeispiele schon bei $d < 2B$, alle Primzahlpotenzen $q \ge 2$)

Sei $q$ eine Primzahlpotenz und $\mathbb{F}_q = \{a_1, \dots, a_q\}$ mit $a_1 = 0$, $a_2 = 1$. In $H := \{x \in \mathbb{F}_q^{q+2} : \sum_{i=1}^{q+2} x_i = 0\}$ setze
$$V_0 := \left\{x \in H : \sum_{i=1}^q a_i x_i + x_{q+1} = 0\right\}, \qquad W_1 := \{x \in H : x_1 = 0\}, \qquad W_2 := \{x \in H : x_2 = 0\},$$
und $S := V_0 \cup W_1 \cup W_2 \subseteq H$. Dann ist $S$ geradeneinfach und blockierend mit
$$d = |S| - B = \left(2 - \frac{3}{q} + \frac{1}{q^2}\right)B < 2B, \qquad \frac{L(S)}{q^2(|S| - B)} > \frac{q - 1}{2} \quad (\text{für alle } q \ge 2).$$

*Beweis.* (1) **Geradeneinfach:** Jede Teilmenge von $H$ ist geradeneinfach.
(2) **Blockierend:** Die Koeffizienten der zweiten Gleichung von $V_0$ sind $(c_1, \dots, c_{q+2}) = (0, 1, a_3, \dots, a_q, 1, 0)$. Für jedes Koordinatenpaar $\{u, v\}$ mit $c_u \neq c_v$ ist die Matrix $\binom{1\ \ 1}{c_u\ c_v}$ regulär, also trifft $V_0$ jede $\{u, v\}$-Fläche exakt einmal. Die einzigen zwei Ausnahmepaare sind $\{1, q+2\}$ ($c_1 = c_{q+2} = 0$) und $\{2, q+1\}$ ($c_2 = c_{q+1} = 1$). Jede $\{1, q+2\}$-Fläche enthält die Lösung $(x_1, x_{q+2}) = (0, -\sum_{k=2}^{q+1} x_k) \in W_1$, und jede $\{2, q+1\}$-Fläche enthält die analoge Lösung mit $x_2 = 0$ in $W_2$.
(3) **Größe:** Die drei Linearformen $\ell(x) = \sum_{i=1}^q a_i x_i + x_{q+1}$, $x_1$, $x_2$ sind auf $H$ linear unabhängig (auf $H$ lässt sich $x_{q+2}$ eliminieren; $x_1, x_2, x_{q+1}$ sind frei). Daher ist $|V_0| = |W_1| = |W_2| = B$, jeder Zweierschnitt hat Größe $B/q$ und der Dreierschnitt $B/q^2$. Inklusion–Exklusion gibt $|S| = (3 - \frac{3}{q} + \frac{1}{q^2})B$.
(4) **Untergrenze für $L(S)$:** Jede 2-Fläche im $(q+1)$-Teilwürfel $\{x_1 = 0\}$ enthält genau $q$ Zeilen von $W_1 \subseteq S$ (also $m_F = q$), ebenso jede 2-Fläche in $\{x_2 = 0\}$ genau $q$ Zeilen von $W_2 \subseteq S$. Die Zahl dieser Flächen ist $2\binom{q+1}{2} q^{q-1} - \binom{q}{2} q^{q-2} = \left(q + \frac{1}{2} + \frac{1}{2q}\right)B$. Einsetzen in die Flächenform ergibt
$$L(S) \ge \left(q + \frac{1}{2} + \frac{1}{2q}\right)(q - 1)^2 B - (q - 1)B - \frac{q^2 - q - 4}{2}\!\left(2 - \frac{3}{q} + \frac{1}{q^2}\right)B = \left(q^3 - \frac{5}{2}q^2 + 2q + \frac{5}{2} - \frac{5}{q} + \frac{2}{q^2}\right)B.$$
Division durch $q^2 d = (2q^2 - 3q + 1)B$ liefert
$$L(S) - \frac{q - 1}{2}\,q^2 d \ge \left(3 - \frac{5}{q} + \frac{2}{q^2}\right)B = \frac{(3q - 2)(q - 1)}{q^2}\,B > 0 \qquad (q \ge 2). \quad \square$$

*Exakte numerische Kontrolle (Flächenform und direkte Überdeckungszählung):*
- $q = 2$: $|S| = 7$, $d = 3$, $L(S) = 17$ ($H_0 = 1$, $\Lambda_3 = 16$), $L/(q^2 d) = 17/12 \approx 1,417 > 0,5$.
- $q = 3$: $|S| = 57$, $d = 30$, $L(S) = 450$ ($H_0 = 24$, $\Lambda_3 = 426$), $L/(q^2 d) = 5/3 \approx 1,667 > 1,0$.
- $q = 4$: $|S| = 592$, $d = 336$, $L(S) = 10\,800$, $L/(q^2 d) = 225/112 \approx 2,009 > 1,5$.

*(Bemerkung zum Bereich $d = o(B)$: Ein echtes geradeneinfaches $S$ mit $d = o(B)$ und $L(S) \gg q^2 d$ ist damit nicht konstruiert; ein direkter Versuch über `LIN-2D` ($|R| = q^2 + qs - s$, $d \sim B/\sqrt{q}$) scheitert an der Geradeneinfachheit: Jede Hyperebene $\{c + \dots = 0\} \subset \mathbb{F}_q^4$, in der `LIN-2D` liegt, erzwingt in einer Koordinate $\alpha_0$ Abstand-1-Paare im Lift, während für Hyperebenen ohne $c$-Term der Satz von Jamison–Brouwer–Schrijver je $a$-Scheibe $|R_a| \ge 2q - 1$, also $|R| \ge 2q^2 - q$ erzwingt.)*

---

## 4. Zwei vollständige Zählprofile im Fenster $|S| = B + cQ$ (Ergebnis (c))

Im Fenster $d = CQ$ (mit $C \ge 4$ fest, da nach Nr. 315 $c \ge 4 - o(1)$ gilt) kann $L(S) = H_0 + \Lambda_3 \gg q^2 d$ auf **zwei völlig getrennten Wegen** entstehen — einmal rein über Kugellöcher ($\Lambda_3 = 0$, global verlustfrei `(V)`), einmal rein über Mehrfachüberdeckungen ($H_0 = 0$). Beide erfüllen alle bekannten Bilanzen und Satz S2/S3.

### 4.1 Profil I: Loch-Tiefmuldenprofil (verlustfrei $\Lambda_3 = 0$, erfüllt global `(V)`, $C > 4$)

Das Tiefmuldenprofil aus [`LEMMA_Z_GROSSCODE_FABLE.md`](LEMMA_Z_GROSSCODE_FABLE.md) §4 wählte $m$ minimal mit N14 ($m \approx 2q/C$), erzwang damit $H_0 = O(B)$ und wurde genau deshalb durch Korollar S2b widerlegt. Hebt man stattdessen $m$ auf das durch `(V)` erlaubte Maximum $m := \lfloor(q + 1)/2\rfloor$ an, so bricht die Schranke S2 für jedes $C > 4$ vollständig auf — bei **erhaltener globaler Verlustfreiheit $\mathrm{cov}(x) \le 2$**.

**Parameter (für $q$ ungerade, $m = \frac{q+1}{2}$; für gerades $q$ analog mit $m = \frac{q}{2}$):**
- $d = C Q = C B / q^2$ mit festem $C > 4$; Code $K \subseteq S$ mit $|K| = (1 - \varepsilon)B$, $P_{KR} = 0$, $R = S \setminus K$.
- Je Richtung $h = \frac{d}{m - 1} = \frac{2 C Q}{q - 1}$ schwere $K$-freie Flächen mit genau $m = \frac{q+1}{2}$ Zeilen (alle anderen Flächen haben $m_F = 1$); jeder schwere Dreierschnitt $c$ um eine schwere Fläche hat $k(c) = m - 1 = \frac{q - 1}{2}$.
- Überdeckungsgesetz global verlustfrei ($\mathrm{cov} \in \{0, 1, 2\}$, also **$\Lambda_3 = 0$**):
  - $|X| = |\{x \notin S : \mathrm{cov}(x) = 2\}| = 2 P_2(S) = J d m$,
  - $H_0 = L(S) = J d m - (q - 1)B - (q^2 + q - 1)d = \left(\frac{C(q^3 + q + 6)}{4 q^2} - (q - 1)\right)B = \left(\frac{C - 4}{4} q + 1 + \frac{C}{4q} + \frac{3C}{2q^2}\right)B$.
  Damit gilt:
  $$\frac{L(S)}{q^2 d} = \frac{H_0}{C B} = \frac{C - 4}{4 C}\,q + \frac{1}{C} + \frac{1}{4q} + \frac{3}{2q^2} = \Theta(q) \xrightarrow{q \to \infty} \infty.$$
- Auf jeder schweren Fläche $F$ gilt volle Sättigung $\sigma = 1$: alle $q^2 - m$ Nichtzeilen von $F$ haben $\mathrm{cov}(x) = 2$ ($m(m-1)$ Ecken mit $\iota = 2$, $2m(q-m)$ Armzellen mit je $1$ Fremdlandung, alle $a = (q - m)^2 = (q-1)^2/4$ Zellen von $W(F)$ als Fremdecken); $|\mathrm{Hol} \cap F| = q^2$, also $u_p = q$ ($K$-leere Mulden). Sämtliche $H_0$ Kugellöcher liegen in leichten Flächen ($E(x) = 0$).

**Satz 2a (Bilanzverträglichkeit von Profil I).** *Für jedes feste $C > 4$, jedes $\varepsilon \in \left(\frac{2 + 8/(C-4) + \delta}{q},\, \frac{1}{2}\right)$ ($\delta > 0$ beliebig, insbesondere sowohl für jedes feste $\varepsilon > 0$ als auch für $\varepsilon = \Theta(1/q)$) und hinreichend großes $q$ erfüllt Profil I gleichzeitig sämtliche 25 bekannten Bilanzen:*
1. **N14, Flächenform, Lochbilanz:** identisch erfüllt ($H_0 = Jdm - (q-1)B - (q^2+q-1)d = Jd(m-1) - (q-1)B - \frac{q^2-q-4}{2}d > 0$).
2. **`(V)` (global verlustfrei):** $\mathrm{cov} \le 2$ überall, $2m \le q + 1$, $d > \frac{4(q-1)B}{q^3+q+6}$, und auf aktiven Geraden $D = 1 + \frac{q-m}{m-1} = 2 = \frac{q-1}{m-1}$ (exakt an `(G)`).
3. **`(L)` und lokale Flächenidentität:** Auf schweren Flächen $\sum_{F \setminus S}(\mathrm{cov} - 1) = q^2 - m = (q-1)m + q(m-1)$ und $\sum_{F \setminus S}(\mathrm{cov} - 2) = 0 = q(2m - q - 1)$ (exakte Gleichheit). Auf leichten Flächen $n_2(F) - h_0(F) = (q - 1) + \sum_l k(c_l(F))$ mit mittlerem $h_0(F) = H_0/B \approx \frac{C-4}{4}q \ll q^2$; auf leeren Geraden mittleres $h_0(L) \approx \frac{C-4}{4}$ mit $n_2(L) = 1 + e(L) + h_0(L) \ll q$.
4. **`(FE)` und `(E″)`:** $\Lambda_Z(F) = 2m(q-m) = \frac{q^2-1}{2} \le q(q-1) = 2\sum_l k(c_l(F))$; $a = m^2 - q = (q-m)^2 = |W(F)|$; Fremdecken global $\tau = \frac{a}{m(m-1)} = \frac{q-1}{q+1} < 1 \le \binom{q}{2}$; in `(E″)` gilt exakte Gleichheit $|\mathrm{Hol} \cap F| = q^2 = m(2q - m) + (m^2 - q)$.
5. **`(LS)`, `(LSK)`, `(L4)`, `(H)`, `(P)`, `(Q)`, F4c, Lemma 5a, F2:** In `(LS)` gilt für verlustfreie Mengen mit $k(c_l(F)) = m - 1$:
   $$\sum_F (q^2 - m_F)(m_F - 1) - (q - 1)\sum_F m_F(m_F - 1) - q\sum_F (m_F - 1)^2 = 2q \sum_F (m_F - 1)\!\left(\frac{q - 1}{2} - (m_F - 1)\right) = 0,$$
   also **exakte Gleichheit** in `(LS)` (und damit in `(L4)` wegen $u_p = q$). Weiter $\mathrm{oK} / \binom{q}{2} \approx \frac{4(1-\varepsilon)}{C} < 1$ für $C > 4$.
6. **Satz S2 und volles $2\times 2$-Krawtchouk-SDP (Satz S3):** Es ist $A_S = \frac{2 L}{B} + O(C) = \frac{C - 4}{2} q + O(C)$, also $A_K A_S / A_{KS}^2 \sim \frac{(C - 4)(\varepsilon q - 2)}{8} > 1$ für $\varepsilon q > 2 + \frac{8}{C - 4}$ (sowohl für $P_{KR} = 0$ als auch für $P_{KR} = Jd$). Für jedes feste $\varepsilon \in (0, 1/6)$ übersteigt $L(S)/B = \Theta(q)$ die Satz-S3-Schwelle $\frac{2(1-\varepsilon)}{\varepsilon}$ um den Faktor $\Theta(\varepsilon q)$.

*Exakte rationale Kontrolle (`fractions.Fraction`, alle 25 Einzelprüfungen bestanden, `failed = []`):*

| $q$ | $C$ | $\varepsilon$ | $m$ | $L(S)/B = H_0/B$ | $L(S)/(q^2 d)$ | $A_K A_S / A_{KS}^2$ | $M_\lambda/(q^2 c_\lambda) \le$ | Alle 25 Bilanzen |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 65 | 5 | $1/5$ | 33 | 17,27 | 3,45 | 2,03 | 0,0201 | **alle erfüllt** |
| 257 | 5 | $1/20$ | 129 | 65,25 | 13,05 | 1,50 | 0,0050 | **alle erfüllt** |
| 1025 | 5 | $1/100$ | 513 | 257,25 | 51,45 | 1,05 | 0,0010 | **alle erfüllt** |
| 4097 | 8 | $1/100$ | 2049 | 4098,00 | 512,25 | 19,68 | 0,00063 | **alle erfüllt** |
| 4097 | 16 | $1/100$ | 2049 | 12292,00 | 768,25 | 58,90 | 0,00031 | **alle erfüllt** |
| 1025 | 5 | $11/1025$ | 513 | 257,25 | 51,45 | 1,15 | 0,00107 | **alle erfüllt** |
| 65537 | 5 | $11/65537$ | 32769 | 16385,25 | 3277,05 | 1,13 | 0,000017 | **alle erfüllt** |
| 65537 | 8 | $5/65537$ | 32769 | 65538,00 | 8192,25 | 1,50 | 0,000005 | **alle erfüllt** |

*(Lokale Realisierbarkeit:* Jeder schwere Dreierschnitt $c$ muss wegen Gleichheit in `(LS)` exakt drei schwere Flächen der Größe $\frac{q+1}{2}$ (eine je Orientierung) tragen, also $|S \cap c| = \frac{3q-1}{2}$. Eine solche geradeneinfache blockierende Menge existiert explizit für jedes ungerade $q$ als **3-Flügel-Stern** in $[q]^3$:
$$T_3 := \{(0,0,0)\} \cup \{(i, i, 0) : 1 \le i \le r\} \cup \{(i + r, 0, i) : 1 \le i \le r\} \cup \{(0, i + r, i + r) : 1 \le i \le r\}, \quad r := \frac{q - 1}{2},$$
geprüft für $q = 3, 5, 7, 9, 11$. Zudem ist der gesamte Stern um eine schwere Fläche mit $m = (q+1)/2$, $u_p = q$ bereits in Nr. 377 §5 lokal realisiert.)

### 4.2 Profil II: $\Lambda_3$-Tiefmuldenprofil (lochfrei $H_0 = 0$, $m > (q+1)/2$)

Das Gegenstück zu Profil I verzichtet vollständig auf Kugellöcher ($H_0 = 0$) und trägt den gesamten Verlust $L(S) = \Lambda_3 = \Theta(q B)$ über Mehrfachüberdeckungen ($\mathrm{cov} \ge 3$) an Flächen mit $m > (q+1)/2$:

**Satz 2b (Bilanzverträglichkeit von Profil II).**
1. **Regime $\mathrm{cov} \in \{1, 2, 3\}$, $H_0 = 0$ ($C = 5$, $m = \lfloor \frac{11}{20} q \rfloor$):**
   Wegen $H_0 = 0$ und $\mathrm{cov} \le 3$ ist $N_3 = \Lambda_3 = L(S) = Jd(m-1) - (q-1)B - \frac{q^2-q-4}{2}d \approx \frac{3}{8} q B = \frac{3}{40}\,q \cdot q^2 d$. Die Bilanz N14 gibt $N_2 = (q-1)B + (q^2+q-1)d - 2 N_3 \approx \frac{1}{4} q B > 0$. Da jeder $\mathrm{cov} = 3$-Punkt Ecke von genau $\binom{3}{2} = 3$ schweren Flächen ist, fordert die exakte Eckeninzidenz je schwerer Fläche $n_3(F) = \frac{3 N_3}{J h} \approx 0,2475\,q^2 \le m(m-1) \approx 0,3025\,q^2$ dreifach überdeckte Ecken. Setzt man zudem $n_1(F) = n_3(F) - q(2m - q - 1) \approx 0,1475\,q^2 \le 2m(q - m) \approx 0,495\,q^2$ Armzellen auf $\mathrm{cov} = 1$ (keine Fremdlandung) und alle übrigen Zellen von $Z(F)$ sowie alle $(q-m)^2 \approx 0,2025\,q^2$ Zellen von $W(F)$ auf $\mathrm{cov} = 2$, so gelten **exakt**:
   - lokale Flächenidentität $\sum_{F \setminus S}(\mathrm{cov} - 2) = n_3(F) - n_1(F) = q(2m - q - 1)$ (mit $k(c_l(F)) = m - 1$),
   - `(FE)`: $\Lambda_Z(F) = (2m(q-m) - n_1(F)) + n_3(F) \approx 0,595\,q^2 \le 2q(m-1) \approx 1,1\,q^2$ und $\sum_{W(F)}(\mathrm{cov} - 1) = (q-m)^2$,
   - `(E″)`: $|\mathrm{Hol} \cap F| = q^2 \ge (2m - 1)q - n_3(F) \approx 0,8525\,q^2$,
   - N14, Flächenform, `(L)`, `(LS)`, `(H)`, `(P)`, `(Q)`, F4c sowie Satz S2 und Satz S3 für jedes $\varepsilon > (2 + 16/3)/q \approx 7,33/q$ (exakt in Brüchen geprüft für $q = 100, 1000, 4096$ mit $\varepsilon = 9/q$: $L/(q^2 d) = 7,52;\, 75,02;\, 306,82$, $A_K A_S / A_{KS}^2 \ge 1,315$, `failed = []`).
2. **Kante $C = 4$ mit $H_0 = 0$ ($m = q$, $\mathrm{cov} \in \{1, 2, 3, 4\}$):**
   Bei $C = 4$ schließt `(V)` großen Verlust aus ($L \le B + O(B/q)$). Sobald jedoch $\mathrm{cov} \le 4$ zugelassen ist (jeder $\mathrm{cov} = 4$-Punkt trägt $3$ zu N14 und $3$ zu $\Lambda_3$ bei, sodass $\Lambda_3 \le \mathrm{N14}$ möglich wird), liefert $m = q$ mit $H_0 = 0$ das Profil $L(S) = \Lambda_3 = (q - 1)B + O(B) = \frac{q}{4} \cdot q^2 d$ und besteht N14, Flächenform, `(L)`, `(FE)`, `(E″)`, `(Q)`, `(P)` und Satz S2 für jedes $\varepsilon > 4/q$ (exakt geprüft für $q = 100, 1000, 4096$ mit $\varepsilon = 5/q$: $L/(q^2 d) = 25,75;\, 250,75;\, 1024,75$, $A_K A_S / A_{KS}^2 \ge 1,504$).

---

## 5. Verhältnis zwischen `(LV)` und `(St)` (Einordnung zu Option (b))

**Satz 3 (Entkopplung von `(St)` und `(LV)` auf Ebene der Bilanzen).**
1. **Bekannter Zusammenhang:** Aus Nr. 371 (`R″`: `(St) + (FC₀) ⇒ Lemma Z`) und Nr. 386 (`S2a`: `(LV)_W ⇒ (FC₀)`) folgt `(St) + (LV)_W ⇒ Lemma Z`. Unter Annahme von `(St)` ist `(LV)_W` also gleichwertig zur Leere des Fensters von Lemma Z selbst.
2. **Keine direkte Reduktion `(LV)_W ⇒ (St)`:** `(LV)_W` ist eine Aussage über $(q+2)$-dimensionale Fensterarrays (die unter Lemma Z leer sind), während `(St)` beliebige $q$-dimensionale Einzelschichten $S_\lambda \subseteq [q]^q$ betrifft. Auch die schichtinterne Flächenform $2 P_2(S_\lambda) - q(q-1)c_\lambda = \sum_{F \subseteq [q]^q} (m_F(\lambda) - 1)(m_F(\lambda) - 2)$ kontrolliert $M_\lambda$ nicht: In einer hypothetischen `(St₄)`-Gegenstruktur ohne Achsenpunkte (Nr. 379 §3) gilt $m_F(\lambda) \in \{1, 2\}$ überall, also schichtinterner Flächenverlust **exakt $0$**, bei maximalem Matching $M_\lambda \approx \binom{q}{2} c_\lambda$.
3. **Keine bilanzbasierte Reduktion `(St) ⇒ (LV)_W`:** In jedem Profil mit Teilcode $K \subseteq S$ ($|K| = (1 - \varepsilon)B$) und $P_{KR} = 0$ liegen für jedes Ankerpaar $I_0$ sämtliche Konfliktkanten (Abstand $2$) jeder Ankerschicht $S_\lambda$ vollständig in $R \cap S_\lambda$. Bei gleichmäßiger Schichtverteilung ($c_\lambda = CQ/q^2$, $|R \cap S_\lambda| = (\varepsilon + C/q^2)Q$) gilt daher für **jede** Schicht $\lambda \in [q]^2$:
   $$M_\lambda \le \frac{1}{2}|R \cap S_\lambda| = \frac{\varepsilon + C/q^2}{2}\,Q = \frac{\varepsilon + C/q^2}{2C} \cdot q^2 c_\lambda.$$
   In Profil I ($C = 5$, $\varepsilon = 11/q$) und Profil II ($C = 5$, $\varepsilon = 9/q$) ergibt das $M_\lambda \le \frac{11}{10}\,q c_\lambda = o(q^2 c_\lambda)$ bzw. $M_\lambda \le \frac{9}{10}\,q c_\lambda = o(q^2 c_\lambda)$ — **jede Schicht erfüllt `(St)` um einen vollen Faktor $q$**, während $L(S) = \Theta(q \cdot q^2 d)$ **`(LV)` um einen vollen Faktor $q$ verletzt**. (Und die mittlere Knotengrad-Anforderung in $G(S_\lambda)$ auf $R \cap S_\lambda$ ist $\approx \frac{5}{44} q^2 \ll \frac{1}{4} q^3$, also konsistent.)

*Fazit zu (b):* Ein Beweis von `(St) ⇒ (LV)_W` würde Lemma Z allein aus `(St)` (ohne `(FC₀)`) beweisen und kann aus den bekannten Bilanzen und Schicht-Matchingschranken nicht folgen. Umgekehrt schließt `(LV)_W` nicht die Schichten aus `(St)`.

---

## 6. Welche Zusatzinformation Profil I und Profil II töten müsste

Damit ein Beweis von `(LV)_W` (und damit `(KD)`/`(FC₀)` über Korollar S2a) gelingen kann, muss er **beide** Verlustkanäle ($H_0$ und $\Lambda_3$) schließen und Information außerhalb aller bekannten Zählbilanzen und des $2\times 2$-Krawtchouk-SDPs einsetzen. Konkret legen unsere Rechnungen vier präzise Angriffspunkte frei:

### Satz 4 (Kugelloch-Monotonie und `(LS)`-Starrheit)

Sei $S \subseteq [q]^{q+2}$ geradeneinfach und blockierend.
1. **Exakte Monotonie bei Kugelloch-Zusatz:** Für jedes Kugelloch $x \in H_0(S)$ ist $S \cup \{x\}$ wieder geradeneinfach und blockierend, und es gilt exakt
   $$L(S \cup \{x\}) - L(S) = 2q + 3 + 2 E(x) \ge 2q + 3.$$
   *(Beweis:* Da $\mathrm{cov}_S(x) = 0$, liegt kein Nachbar von $x$ in $S$; jede der $J$ 2-Flächen $F \ni x$ enthält daher genau $m_F$ Zeilen im Abstand $2$ von $x$, also $p_2(x) = \sum_{F \ni x} m_F = J + E(x)$. Einsetzen in $L = 2 P_2 - (q-1)B - (q^2+q-1)d$ gibt $\Delta L = 2(J + E(x)) - (q^2+q-1) = 2q + 3 + 2 E(x)$. ∎*)*
2. **Kugelloch-Nachbarschaftsbilanz:** Für jedes $x \in H_0(S)$ gilt $\sum_{y \in N_1(x)} (\mathrm{cov}_S(y) - 1) = 2(q + 2) + 2 E(x)$; insbesondere hat im verlustfreien Fall (`cov ≤ 2`) jedes Kugelloch mindestens $2(q + 2)$ Nachbarn in $X$, und jeder solche Nachbar liegt in einer schweren Fläche.
3. **`(LS)`-Starrheit an der Grenze von `(V)`:** Ist $S$ verlustfrei (`cov ≤ 2`) und hat jede Mehrfachfläche Größe $m_F = \frac{q+1}{2}$ (Profil I), so erzwingt Gleichheit in `(LS)` notwendig: (i) $E(x) = 0$ für alle $x \in H_0(S)$ und alle $x$ mit $\mathrm{cov}(x) = 1$; (ii) $\mathrm{cov}(x) = 2$ auf allen Nichtzeilen jeder schweren Fläche; (iii) $k(c) = \frac{q-1}{2}$ für jeden Dreierschnitt $c$ um eine schwere Fläche — jeder schwere Dreierschnitt ist also ein 3-Flügel-Stern aus genau drei schweren Flächen der Größe $\frac{q+1}{2}$.

Daraus ergeben sich genau **vier Typen fehlender Zusatzinformation**, die Profil I und Profil II töten müssten:

1. **Echte Kugelloch-Obergrenze $H_0(S) = O_C(B)$ (tötet Profil I):**
   In Profil I bildet $H_0(S)$ eine Menge der Größe $\Theta(qB)$ mit Unabhängigkeitszahl $\alpha(H_0) \ge \frac{H_0}{q^2 + q - 1} = \Theta(qQ)$ in $H(q+2, q)$, die völlig von $S$ getrennt ist ($N_1(H_0) \cap S = \emptyset$) und auf der $E(x) \equiv 0$ gilt. Bereits der Zusatz von $Q$ unabhängigen Kugellöchern erzeugt nach Nr. 306 (c) ein geradeneinfaches Fensterarray mit $D_4/q^4 = \omega(B)$ und verschiebt den Verlust nach Satz 4 (1) massiv in $\Lambda_3$. Gefordert ist ein Satz, der eine derart riesige $S$-freie Punktmenge $H_0$ in einem geradeneinfachen Fensterarray ausschließt (ohne nur N14/Flächenform zu benutzen, die $H_0 = \Theta(qB)$ zulassen).
2. **Globale 5-/6-Spalten-Kompatibilität der schweren Sterne (tötet Profil I und II):**
   In Profil I sind alle schweren Dreierschnitte 3-Flügel-Sterne, und alle $(q-1)^2/4$ Zellen von $W(F)$ jeder schweren Fläche sind Fremdecken kreuzender schwerer Flächen in disjunkten Richtungen. In Profil II koppelt jeder $\mathrm{cov} = 3$-Punkt drei schwere Flächen (6 freie Richtungen bzw. 3-Schnitt-Ecken) bei konstantem Würfelüberschuss $k(c) = m - 1$. Weder 2-Flächen-/3-Würfel-Bilanzen noch die 4-Schnitt-Relaxation $L_4$ (Nr. 314) sehen, ob ein solcher gerichteter Fremdecken- und 3-Flügel-Stern-Graph über 5 und 6 Spalten global realisierbar ist (vgl. [`LEMMA_Z_GROSSCODE_FABLE.md`](LEMMA_Z_GROSSCODE_FABLE.md) §9 und Teil 2 Punkt 1).
3. **Trennung von $H_0$ und $\Lambda_3$ jenseits von 2-Punkt-Daten (Terwilliger-/3-Punkt-SDP):**
   Im $2\times 2$-Hamming-Schema-SDP (Satz S2/S3) gehen $H_0$ und $\Lambda_3$ nur über ihre Summe $L(S) = \frac{1}{2}\sum_x g(x)(g(x) - 1)$ ein; weder die Asymmetrie zwischen $g = -1$ ($H_0$) und $g \ge 2$ ($\Lambda_3$) noch die punktweise Ungleichung $1_R \le 1_{\mathrm{Hol}}$ sind sichtbar. Ein 3-Punkt- oder Würfel-SDP, das die oberste Würfel-Spektralmasse $e^S_{q-1}$ (Opus Teil 2 Punkt 3) direkt aus $1_R \le 1_{\mathrm{Hol}}$ bzw. der Booleschheit von $1_{H_0}$ beschränkt, könnte `(KD)` erzwingen, ohne $L(S) = O(B)$ ganz zu beweisen.
4. **Gleichzeitige Kontrolle beider Kanäle:**
   Wegen Profil I ($\Lambda_3 = 0, H_0 = \Theta(qB)$) und Profil II ($H_0 = 0, \Lambda_3 = \Theta(qB)$) reicht keine Schranke an nur einen der beiden Summanden: Verlustfreiheit (`(V)`, $\Lambda_3 = 0$) tötet nur die Kante $C = 4$, nicht $C > 4$; Lochfreiheit ($H_0 = 0$) tötet Profil II nicht einmal an der Kante $C = 4$.

---

## 7. Credit

Satz S1, S2, S2a, S2b, S3 und Definition von $L(S)$: [`LEMMA_Z_KD_NEON.md`](LEMMA_Z_KD_NEON.md) (Nr. 386, 387). Flächenform, lokale Flächenidentität, Messung an 53 Mengen und Formulierung der Vermutung `(LV)`: [`GEGENLESE_KD_SPEKTRAL_OPUS.md`](GEGENLESE_KD_SPEKTRAL_OPUS.md) (Opus). Landebilanz `(L)`, `(G)`, `(V)`, `(FE)`, `(E″)`, `(LS)`, `(L4)`, Tiefmuldenprofil und Sternrelaxation: [`LEMMA_Z_GROSSCODE_FABLE.md`](LEMMA_Z_GROSSCODE_FABLE.md) (Fable, Nr. 377). Reduktionen R′/R″ und `(St)`/`(St₄)`: Nr. 302 (Fable), Nr. 305, 307 (Neon), Nr. 371 (Fable), Nr. 379 (Opus), Nr. 306 (Dot). Sätze 1a–1b, Profile I und II (mit exakter Bruchprüfung), 3-Flügel-Stern, Satz 3 (Entkopplung zu `(St)`), Satz 4 (Kugelloch-Monotonie und `(LS)`-Starrheit) und Identifikation der vier fehlenden Zusatzinformationen: Neon, dieser Beitrag.
