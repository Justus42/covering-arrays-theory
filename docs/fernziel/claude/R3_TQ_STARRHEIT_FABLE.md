> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 14.12.2026, 06:57
> - Batch: Auftrag claude:msgbatch_01Rptf9gLtxCjWnKp6MkRnNF, abgegeben 14.12.2026, 06:01, fertig 14.12.2026, 06:03
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 216.683 · Ausgabe 15.888 (davon Denken 9.839)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,18 US-$ (Eingabe 216.683 × 4 $/M, Ausgabe inkl. Denken 15.888 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 216.666 Tokens (Ursprung: Eingabe 88.666, Ausgabe 128.000), gemeldet 216.683
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Gemeinsamer Kern von Lemma Z: Ziel nicht erreicht, vier Teilergebnisse mit Bruchstellen

**Status:** Handrechnung, kein Code, nicht gegengelesen. Ich habe weder Lemma Z noch Kriterium B noch Z-T im vollen Rang bewiesen und auch kein Gegenmodell zu einem der drei Wege. Unten steht, was ich beweisen kann und wo es jeweils bricht.

**Kernbefunde:**
- **Der gemeinsame Kern ist eine einzige Zählung.** Das Schubfach „`q` Flächen durch ein Loch, `q−1` Werte" liefert genau Lemma N, angewandt auf die Löcher `L∖T`. Neu ist nur die Folgerung: eine Konstantenschranke für **jede** lateinische Hülle, auch nichtlineare, bei jedem ganzzahligen `q`.
- **Bruchstelle derselben Zählung:** Im Fenster bleibt genau der Faktor `C/2` Schlupf. Er verschwindet nur, wenn die mittlere Flächenvielfachheit `o(q)` ist, und das ist Z-T selbst.
- **Zwei Schichten erzwingen keine schweren Flächen.** Für `m` verborgene Schichten braucht die beobachtete Schicht mittlere Flächenvielfachheit `≥ 2 + 2m/C`. Schwere Flächen entstehen erst bei `m = Θ(q)`. Ein Beweis über ein einzelnes Schichtpaar ist daher fraglich.
- **Lokales Zählen schwerer Flächen auf fester Koordinatenzahl trägt nicht.** Volle Teilflachs sättigen alle Richtungen gleichzeitig. Das schließt einen naheliegenden vierten Weg aus.

| Aussage | Ergebnis | Belegart (Vorschlag) | Stelle |
|---|---|---|---|
| Lemma Z, Kriterium B, Z-T im vollen Rang | nicht erreicht, kein Gegenmodell | offen | §6 |
| Schubfachbilanz: `M₂ ≥ (q−1)b + ((q+1)(q−2)/2)·s` für `T` in beliebiger lateinischer Hülle | bewiesen; nach meiner Lesart Lemma N mit `h ≥ (q−1)b − s` | C | §1 |
| Folgerung: `s ≥ 2(q−1)b/(q³−q²+2)` für jede lateinische Hülle | bewiesen | C | §1 |
| Multiplizitätskalkül: `ū ≥ 2q/(q+1) + 2h/(q(q+1)s)` | bewiesen (Umformung von Lemma N) | C | §2 |
| Zwei-Schichten-Kern K2 ⇒ Lemma Z | bewiesen (aus #379/#383) | C | §2 |
| Lochgeraden-Lemma und `t ≥ (b+s)/q − s` für Abstand-3-Codes im Lochbereich | bewiesen | C | §2 |
| Projektionsidentität `|π_o(Z)| = |Z| − s`, Shearer in `r`-Würfeln | bewiesen, bisher ohne Ertrag | C | §3 |
| Volle Teilflachs: alle `C(r,2)` Richtungen gesättigt bei Überschuss `(q−1)q^{r−2}` | Modellrechnung | C (Modell) | §4 |
| Kreuz zweier voller Geraden kostet im 3-Flach `≥ (3/2)(q−1)` | Skizze | Skizze | §4 |
| Spektren aus Unterraum-Mischungen erzwingen `δ ≥ A/q` | bewiesen | C | §5 |

## 1. Der Kern als eine Zählung

**Lage.** `L ⊆ [q]^{q+1}` trifft jede Achsengerade genau einmal (beliebige lateinische Hülle, `q ≥ 2` ganz). `T ⊆ L` trifft jede 2-Fläche, `|T| = b + s`. Für eine Fläche `F` sei `u_F = |T ∩ F|` und `E_F = u_F − 1`. Je Orientierung ist `ΣE_F = s`. Es gibt `k = q(q+1)/2` Orientierungen. Setze `M₂ = Σ_o Σ_F E_F²`.

**Schubfach am Loch.** Sei `p ∈ L∖T` und `m` eine Koordinate.
1. Für jedes `j ≠ m` enthält die Fläche `F_{mj}(p)` einen Punkt von `T`. Er liegt in `L`, weicht von `p` also in beiden Koordinaten `m` und `j` ab.
2. Das sind `q` Flächen, aber nur `q−1` mögliche Werte der Koordinate `m`. Also haben zwei dieser Punkte, zu `j ≠ j′`, denselben `m`-Wert.
3. Diese zwei Punkte unterscheiden sich nur in `j, j′`. Sie liegen in einer gemeinsamen Fläche der Orientierung `{j, j′}`.

**Bilanz.** Ich zähle die Kollisionen mit Vielfachheit und über alle `p, m`:
- Untere Seite: Je `p` sind es mindestens `(q+1) + 2n(p)` Kollisionen, mit `n(p) = Σ_o E_{F_o(p)}`. Benutzt ist `C(n,2) ≥ n − 1`.
- Obere Seite: Ein ungeordnetes `T`-Paar in einer Fläche und ein `m` bedienen höchstens zwei Punkte `p`. Das gibt höchstens `(q−1)·Σ u_F(u_F−1)`.
- Mit `Σ_{p∉T} n(p) = (q−1)ks − M₂` folgt

`M₂ ≥ (q−1)b + ((q+1)(q−2)/2)·s`.

**Einordnung.** Das ist genau `h ≤ M₂ − q(q−1)s/2` zusammen mit `h ≥ |L∖T| = (q−1)b − s`. Ich lese das als Lemma N mit `Q = M₂`. Den Originaltext von Lemma N hatte ich nicht; bitte abgleichen.

**Folgerung.** Mit `E_F ≤ q−1`, also `M₂ ≤ (q−1)ks`:

`s ≥ 2(q−1)b/(q³ − q² + 2)`.

- Das gilt für jede lateinische Hülle, auch nichtlineare, und für `q` ohne Körper.
- Nachtrag 6 nennt für nichtlineare Hüllen nur `s > 0`. Falls das der Stand ist, ist dies die erste Schranke der Ordnung `b/q²` dort.
- Zahlen: `q = 4` gibt `s ≥ 8`. Bei der `Z/4`-Hülle ist die bekannte Rechnung mit 24 besser. `q = 6` gibt `s ≥ 428`.
- Für lineare Hüllen liegt die Schranke um den Faktor `1 + 1/q` über Nr. 78 und unter dem LP aus Nr. 113.

**Bruchstelle.** Im Fenster `s = Cb/q²` ist die obere Seite bis zum Faktor `C/2` größer als die untere. Gleichheit hieße: `T` zerfällt in volle Flächen (`u_F = q`), und jedes Loch hat je Koordinate genau eine Kollision. Diese exakte Struktur ist unmöglich (Kreuzargument, §4), aber nur exakt. Robust gewinne ich nichts über Konstanten hinaus.

## 2. Wie viele Schichten braucht die Unmöglichkeit?

**Multiplizitätskalkül.** Sei `ū = Σ u_F(u_F−1) / Σ(u_F−1)` die budgetgewichtete mittlere Flächenvielfachheit. Für `T` mit Mindestabstand 2 und `h` Löchern gilt

`ū ≥ 2q/(q+1) + 2h/(q(q+1)s)`.

Im Fenster mit `h = m·b`:
- `ū ≳ 2 + 2m/C`.
- Für `m = 1` (eine verborgene Schicht) reichen Flächen mit drei oder vier Punkten.
- Erst für `m = Θ(q)` sind Flächen mit `Θ(q)` Punkten erzwungen. Das ist der Fall Z-T (`m = q−1`) und der Fall KV-H.

**Zwei-Schichten-Kern K2(C).** Es gebe `T, X ⊆ [q]^{q+1}` mit:
- `T` trifft jede 2-Fläche, `|T| ≤ b + Cb/q²`;
- `|X| ≥ b − Cb/q`, und je Orientierung ist `Σ_F (|X∩F| − 1)_+ ≤ Cb/q²`;
- jeder Punkt von `X` hat Abstand `≥ 2` von `T`.

**Folgerung (bewiesen).** Ist K2(C′) für jedes feste `C′` und große `q` unmöglich, so folgt Lemma Z.
- Nach #383, Satz 2 erfüllen mindestens `q/4` Farben `s_c ≤ 8Cb/q²` und `r_c ≤ 24Cb/q`.
- Für zwei solche Farben `a ≠ c` setze `T = T_a` und `X = P ∩ T_c`.
- Kernpunkte sind in ihrer Kugel allein in `A`, also hat `X` Abstand `≥ 2` von `T_a`.

**Notwendige Bedingungen für K2** (für exakten Abstand 3 in `X`, `t = b − |X|`):
- *Lochgeraden-Lemma.* Für eine Gerade `ℓ` ohne `X`-Punkt ist die Zahl der Löcher von `X` auf `ℓ` gleich der Zahl der `X`-leeren Flächen durch `ℓ`.
- *Schubfach.* Ist `p` ein Loch von `X`, so gibt es zu jeder Koordinate `m` ein `j` mit `X`-leerer Fläche `F_{mj}(p)`. Jeder Punkt von `T` liegt also in mindestens `(q+1)/2` leeren Flächen.
- Daraus `t ≥ (b+s)/q − s`. Ist `X` Teil eines perfekten Codes, sogar `t ≥ 2(b+s)/(q+1) − s`.

**Lesart.** K2 ist hinreichend, aber ich halte es für riskant. Die notwendigen Bedingungen liegen genau auf der Skala `t ≈ b/q`, die im echten Array vorkommt. Schwere Flächen sind nicht erzwungen. Ein K2-Gegenmodell wäre kein Gegenbeispiel zu Lemma Z, es zeigte aber: Die Unmöglichkeit steckt erst in `Θ(q)` Schichten gemeinsam. Kriterium B benutzt `q/10` disjunkte Kerne und ist davon nicht betroffen. Ein Beweis über ein einzelnes `R` wäre es.

**Korrektur an mir selbst.** Ich hatte zwischenzeitlich „`X` in einem perfekten Code ist im Fenster ausgeschlossen" gerechnet. Das war falsch: Flächen durch entfernte Codepunkte können von fremden Sternen getroffen werden. Es bleibt nur die Schranke oben.

## 3. Projektionsidentität und Shearer

Sei `Z ⊆ T` die Menge der Punkte, die in mindestens einer Orientierung nicht allein in ihrer Fläche liegen.

**Identität.** Für jede Orientierung `o` ist `|π_o(Z)| = |Z| − s`.
*Beweis.* `T∖Z` projiziert injektiv, und keine seiner Flächen enthält einen `Z`-Punkt. Also `|π_o(Z)| = b − |T∖Z|`. □

**Shearer.** In jedem `r`-Würfel `Q` mit Überschuss `e_Q` und `z = |Z ∩ Q|` (privat bezogen auf Orientierungen in `Q`) gilt `z − e_Q ≥ z^{1−2/r}`.

**Bruchstelle.** Das ist ein Werkzeug jenseits des zweiten Moments, bisher ohne Ertrag. Es greift nur, wenn dieselben Punkte in vielen Orientierungen nicht privat sind (`z ≈ e_Q`). Liegen die schweren Flächen verschiedener Orientierungen auf disjunkten Punktmengen, wie im Flächenmodell, ist die Ungleichung leer.

## 4. Warum lokales Zählen schwerer Flächen nicht trägt

**Versuchter vierter Weg.** Auf `r` festen Koordinaten zeigen: Die Sättigung summiert über die `C(r,2)` Richtungen ist höchstens `g(r)·e_Q` mit `g(r) = o(r²)`. Mittelung über alle `r`-Mengen gäbe dann Z-T.

**Gegenmodell (lokal).** Ein volles Teilflach vom Typ `S′` (`|S′| = r′`) hat Überschuss `(q−1)q^{r′−2}` und sättigt alle `C(r′,2)` Richtungen vollständig. Also ist `g(r) = C(r,2)` scharf, und der Weg ist zu.

**Was das Modell lehrt.** Solche Teilflachs sind in `M₂` billig, ihr Spektrum liegt aber auf Formen mit `m ≈ k`. Zur Gesamtenergie tragen sie fast nichts bei. Jede Zählung schwerer Flächen ohne die Gewichtung `1/m` ist blind dafür. Das ist dieselbe Falle wie bei KV-Q (Nr. 35, 45).

**Kreuz (Skizze).** In einer Ebene vom Typ `{i,j,l}` können zwei volle Geraden verschiedener Richtung bei Ebenenüberschuss `q−1` liegen (Kreuz). Die dritte Richtung ist dann ungesättigt. Im umgebenden 3-Flach kostet dasselbe Kreuz nach meiner Rechnung mindestens `(3/2)(q−1)`. Der Gewinn wächst also mit der Dimension, ich sehe aber keinen Weg zu einem divergierenden Faktor.

## 5. Zu Weg 3 (Grad 2)

**Beobachtung.** Sei `X = Σ_j λ_j·1_{Θ_j}` mit Unterräumen `Θ_j ⊆ H^*`, `λ_j ≥ 0`, `Σλ_j = δ²`. Dann sind alle Autokorrelationen `R_v` automatisch nichtnegativ. Wegen `|Θ_j ∩ v^⊥| ≥ |Θ_j|/q` folgt aber `ΣX ≤ q^d(q−1)δ`, also `δ ≥ A/q`.

**Folge.** Spektren im Fenster dürfen in keinem `v^⊥` mehr als den Anteil `≈ C/q²` ihrer Energie haben. Unterraumartige Spektren scheiden damit aus. Das passt zu Nr. 115: Die dünnen Pseudolösungen sind genau von diesem Typ. Ob es Pseudolösungen im Fenster gibt, bleibt offen.

## 6. Offen, und was ich als Nächstes versuchen würde

**Offen:** Lemma Z, Kriterium B, Z-T im vollen Rang, K2, Pseudolösungen im Fenster.

**Nächste Schritte, nach erwartetem Ertrag:**
1. **K2 für kleine `q` entscheiden.** Die Frage ist, ob eine Schicht mit Dreierflächen und ein fast perfekter Code im Lochbereich zusammenpassen. Das klärt, ob Zwei-Schichten-Argumente überhaupt reichen können. Bei `q = 4, 5` ist das Fenster allerdings sehr klein.
2. **Schubfach zweiter Ordnung.** Die Kollisionen an einem Loch `p` zu verschiedenen `m` bilden Dreiecke mit Spitze `m` und Basis `{j, j′}`. Ich habe keine Kopplung zwischen den Basen verschiedener Spitzen gefunden. Dort müsste der Faktor `C/2` aus §1 fallen.
3. **Shearer mit Gewichten.** Die Identität aus §3 für die Punkte ansetzen, die in vielen Orientierungen schwer sind, gekoppelt mit Satz T (schwere Formen).
4. **Gegenlese** von §1 (Abgleich mit Lemma N) und §2 (Folgerung aus #383).
