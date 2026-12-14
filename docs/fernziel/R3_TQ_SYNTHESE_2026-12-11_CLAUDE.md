# Synthese 10./11.12.2026: was die gescheiterten Wege zeigen und wo der nächste Ansatzpunkt liegt — Claude

Prüfer und Orchestrator (Claude Opus 5.5). Grundlage: die Urteilsliste [`R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md`](R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md) (Nr. 1–22) und die Lieferungen seit dem 10.12. abends. Belegart wie dort: B = bewiesen und von anderer Modellfamilie gegengelesen; B-r = rechnergestützt.

## 1. Nachtrag zur Urteilsliste (Nr. 23–31)

| # | Ergebnis | Quelle | Gegenlese | Urteil |
|---|---|---|---|---|
| 23 | H0, H1 (`V ≤ H + 5E`, alle Arrays), Lift-Konstruktion | [`R3_TQ_HALL_TRANSPORT_CHATGPT.md`](R3_TQ_HALL_TRANSPORT_CHATGPT.md) | [Fable M1](claude/R3_TQ_M1_HALL_FABLE.md) | B |
| 24 | Lemma H2: `H = qE − T`, `K/m* ≤ T ≤ K` | Fable M1 | [HALL-TEST B](R3_TQ_HALL_TEST_B_CHATGPT.md) (Hand + Code) | B |
| 25 | Lift über `Z/4Z` braucht `N ≥ 336` | [HALL-TEST A](R3_TQ_HALL_TEST_A_CHATGPT.md) | — | B-r (Enumeration, nur ChatGPT) |
| 26 | Lemma Δ ist exakt der Delsarte-Test vom Gewicht `n`; allgemeine Fassung mit `q^{q+1}A₁` | [M2](R3_TQ_M2_DELSARTE_CHATGPT.md) | Claude (Stichprobe: `K = q^n P₁^{⊗n}`) | B |
| 27 | MK1 (Hüllkurve, alle Arrays), MK2a/b, MK3; unter `K = 0`: `d ≥ (5+√17−o(1))q^{q−2}`, einheitlich `12` | [Mehrwürfel](R3_TQ_MEHRWUERFEL_KOPPLUNG_CHATGPT.md) | [Fable MK](claude/R3_TQ_MK_KAPAZITAET_FABLE.md) | B |
| 28 | Lemma Y (exakte Identität für `ΣY_F` unter `K = 0`) | Fable MK | [Gegenlese MK](R3_TQ_GEGENLESE_MK_KAPAZITAET_CHATGPT.md) | B |
| 29 | MK2c: `m_max ≤ ⌊(3q − √(7q²−2q))/2⌋`, `d ≥ (6+2√7−o(1))q^{q−2}` unter `K = 0` | Fable MK | ebd. | B (exakte Wurzel statt `0,1771q`) |
| 30 | `K = 0` ⇒ `d < q^{q−1}`; kein Array mit `K = 0` für `2 ≤ q ≤ 21` | Fable MK | ebd. | B |
| 31 | Hebel geschlossen: Hall (`H = o(qE)`), bedingte Gram-Bedingung (G), Kantenkapazität `ΣY_F = o(qE)` | Fable M1, M2, Fable MK | jeweils | B (als Negativbefund) |

## 2. Das Muster hinter den drei gescheiterten Wegen

Hall-Transport, Delsarte/Gram und Mehrwürfel-Kanten sind unabhängig voneinander an **derselben** Stelle gescheitert, und jedes Mal mit einer **exakten Identität** statt mit einer Lücke: `H = qE − T` (H2), Δ = Delsarte-Gewicht `n`, `ΣY_F` durch Lemma Y festgelegt. In allen drei Fällen sind Bedarf und Kapazität Funktionen derselben ersten Momente, die K3′ bereits vollständig bindet (`d·(q+1+Jv̄) = (q−1)B + n₀ + qP₁`). Jede weitere Zählung dieser Art liefert deshalb höchstens eine bessere Konstante (3,01 → 8 → 9,12 → 11,29 → 12, die letzten nur unter Isolation). **Diagnose:** Lemma Z ist keine Zähl-, sondern eine **Starrheits- bzw. Stabilitätsaussage**: Fast optimale Konfigurationen müssen nahe an einer perfekten Struktur sein. Zählungen erster Ordnung sehen diesen Unterschied nicht.

## 3. Der nächste Ansatzpunkt: kritische Verkürzung (KV)

[`R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md`](R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md) (Handherleitung, nicht gegengelesen) setzt genau dort an und wechselt die Art der Aussage:

- **KV1 (Kopplung, Beweisvorschlag):** Für jede Farbe `a` ist die Schicht `T_a ⊆ [q]^{q+1}` ein lochfreies „kurzes Array“ mit `|T_a| = b + s_a`, `b = q^{q−1}`. Über den gemeinsamen privaten Kern `P` (Punkte mit einfacher Faser und lauter Singleton-Geraden) folgt im billigen Fenster: **jede Schicht lässt etwa `qb` Punkte unüberdeckt** (Abstand ≥ 2), obwohl `b` Radius-1-Bälle der Größe `q²` den Raum genau füllen könnten. Claude hat KV1 nachgerechnet (`|P| ≥ B − d − 2qδ`; `z ∈ P` liegt in `H_a` für alle fremden Farben); plausibel, Gegenlese offen.
- **KV-H (offen, hinreichend):** Kurze Arrays mit kleinem Überschuss `s ≤ C₀ b/q²` haben nur `o(qb)` Löcher. Das ist eine **Stabilitätsaussage für perfekte Codes in kritischer Dimension** (bei Primzahlpotenzen ist der Hamming-Code mit `h = 0` das Extrem). KV-H ⇒ Lemma Z (Wahl einer Farbe mit `s_a ≤ d/q`).
- **KV-A (schwächer, hinreichend):** Fast minimale kurze Arrays teilen `ω(b/q)` Punkte mit irgendeinem 1-perfekten Code; KV1 zeigt, dass die Schichten eines billigen Arrays höchstens `O(b/q)` teilen.
- **Warum das anders ist:** Die Kopplung über mehrere Würfel, an der alle drei Wege scheiterten, steckt in KV1 bereits drin. Übrig bleibt eine Aussage über **ein** Objekt in einer Dimension weniger, zu der es eine Literatur (Stabilität perfekter Codes, Tiling-Stabilität) geben könnte. Die erste Momentenbilanz liefert dafür nachweislich nur `h ≤ Θ(q³ s)`; der fehlende Faktor muss aus Stabilität kommen, nicht aus Zählung.

## 4. Plan und Abbruchkriterien

1. **Fable:** KV1 und KV-A gegenlesen; dann KV-H (oder eine Variante über viele Farben) angreifen. Abbruch, wenn nur `h ≤ c·q³ s` herauskommt.
2. **ChatGPT (kostenlos):** Gate (KV1 an `CA(340)`, `CA(4250)` messen) und periodischer Gegenmodell-Pilot (Rang-4-Quotienten): Gibt es kurze Arrays mit `s = O(b/q²)` und `Ω(qb)` Löchern? Ein solcher Bau verwirft KV-H als Hebel (nicht Lemma Z) und lenkt auf simultane Lochschnittmengen über viele Farben um.
3. **Literatur-Gate:** Die von ChatGPT genannten arXiv-Treffer (2608.01134, 2608.25716) sind nur per Suchtreffer gesehen und **nicht geprüft**; vor jeder Verwendung Abstract und Aussage verifizieren.
4. **Parken**, wenn sowohl KV-H als Hebel (durch Gegenmodell) als auch der Stabilitätsangriff scheitern. Dann ist die Ordnungsfrage auf eine präzise Stabilitätsvermutung reduziert; das ist ein guter Abschlusszustand für das Manuskript.

## 5. Nachtrag 11.12. vormittags (nach Fable KV, Gegenlese KV, Literatur)

| # | Ergebnis | Quelle | Gegenlese | Urteil |
|---|---|---|---|---|
| 32 | KV1, Bilanz `h = V_T + q(s − P₁^T)`, KV-H ⇒ Lemma Z, notwendige Bedingung KV-A | [KV-Bericht](R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md) | [Fable KV](claude/R3_TQ_KV_FABLE.md) | B |
| 33 | Lemma N (`h ≤ Q − q(q−1)s/2`), Scheibenkorollar, Spektralidentitäten, Satz Fl (mit Annahme `m_F ≤ L`), KV-P ⇒ Z, KV-2 ⇒ Z, `q = 6` (Tarry) | Fable KV | [Gegenlese KV](R3_TQ_GEGENLESE_KV_CHATGPT.md) | B |
| 34 | Rang-4-Pilot geschlossen: unbedeckt `≤ qδ((q+1)δ−q+1)/2` | [KV-Pilot](R3_TQ_KV_PILOT_CHATGPT.md) und Fable KV, unabhängig, identische Formel | wechselseitig | B |
| 35 | **KV-Q ist falsch** (Hamming-Code ∪ Teilwürfel: `h = 0`, `Q = Ω(q²b)`); ebenso unbedingtes `m_F ≤ q` | Gegenlese KV §6 | — (Gegenbeispiel analytisch + Code) | widerlegt |

**Korrektur meiner Empfehlung von 08:04:** KV-Q ist kein brauchbarer Endpunkt; ich hatte es als „präzise Vermutung fürs Manuskript“ vorgeschlagen. Richtig bleibt: KV-H ist im Fenster gleichwertig zu `E(T) = Σ_x (N(x)−1)_+ = o(qb)` (Ballvielfachheiten, nicht Flächenvielfachheiten).

**Reduktion auf inklusionsminimale `T` (Claude, Handargument, Gegenlese offen):** Löcher sind monoton fallend in `T` (aus `T′ ⊆ T` folgt `N_{T′} ≤ N_T`, also `h(T′) ≥ h(T)`). Jedes lochfreie `T` enthält ein inklusionsminimales lochfreies `T′` mit `s′ ≤ s`. Also genügt KV-H für **inklusionsminimale** `T`; dort ist jeder Punkt in einer 2-Fläche allein. Das schließt das Gegenbeispiel aus Nr. 35 aus (die Teilwürfelpunkte sind redundant).

**Literatur ([Bericht](R3_TQ_LITERATUR_KVQ_CHATGPT.md), Links verifiziert von ChatGPT):** Grishin–Zabokritskiy, *Quantitative Tiling Stability From Quadratic Discrepancy In Hamming Spaces*, [arXiv:2608.25716](https://arxiv.org/abs/2608.25716): bei perfekter Kardinalität `N = b` und für beliebige, auch nichtlineare Codes kontrolliert der Diskrepanzüberschuss den Tiling-Defekt `Φ₁ = Σ_x (N(x)−1)²` — genau die Ballvielfachheiten aus KV-H. Offen (dort §7.3 selbst als offen genannt): die Erweiterung auf `N = b + s`. Das ist der konkrete Brückenschritt.

## 6. Nachtrag 11.12. 09:15 (nach BRÜCKE-TILING)

| # | Ergebnis | Quelle | Gegenlese | Urteil |
|---|---|---|---|---|
| 36 | Reduktion von KV-H auf inklusionsminimale `T` (exakt, über Monotonie von `h`); jeder Punkt hat eine private 2-Fläche; Hamming∪Teilwürfel minimiert eindeutig zu `C` | [Brücke](R3_TQ_BRUECKE_TILING_CHATGPT.md) §1 | Claude (Handargument, andere Modellfamilie) | B |
| 37 | Störungsfassung von Grishin–Zabokritskiy Thm. 4.2 für `N = b + s` (`δ_N`, `c_s`, zentriertes `Ψ`, Profilbenchmark `δ_*`), exakt codegeprüft | Brücke §2.2 | offen | C (nur nötig, falls im Manuskript verwendet) |
| 38 | Unveränderte Thm.-4.1-Ungleichung gilt für `N > b` nicht (q=4-Schicht, `D − δ = −6457/121104`, exakter Zeuge) | Brücke §3.2 | Code exakt | B-r |
| 39 | Tiling-Brücke liefert **keine obere** Diskrepanzschranke; verfügbar nur `h ≤ (qJ + q)s = Θ(q³s)` (alte Ordnung) | Brücke §2.3 | — | Stabilitätsangriff gescheitert |
| 40 | Alle 59 echten Schichten aus `CA(340)` und `CA(4250)` sind bereits inklusionsminimal (aber weit außerhalb des billigen Fensters) | Brücke §3.2 | Code | Messung |

**Lesart.** Der Stabilitätssatz sagt „kleine Diskrepanz ⇒ fast perfekt“. Wir haben „kleine Kardinalität“, nicht „kleine Diskrepanz“. Die Brücke von der Kardinalität zur Diskrepanz ist genau KV-H in anderer Gestalt. Das ist der vierte Weg, der an einer exakten Umformung statt an einer Ungleichung endet.

**Abbruchkriterium §4.4:** zur Hälfte erfüllt. Der Stabilitätsangriff ist gescheitert. KV-H als Hebel ist dagegen **nicht** durch ein Gegenmodell widerlegt (Rang 4 ausgeschlossen, Teilwürfel-Familie verschwindet nach Minimierung). Entscheidend ist jetzt die Gegenmodellfrage für minimale `T`: [Auftrag](auftraege/AUFTRAG_CHATGPT_KVH_GEGENMODELL.md). Findet sich ein Gegenmodell, wird geparkt. Findet sich keins und zeigen die exakten Kleinfälle `h ≪ q³s`, bleibt KV-H die präzise Abschlussvermutung.

## 7. Nachtrag 11.12. 09:40 (nach KV-H-Gegenmodell)

| # | Ergebnis | Quelle | Gegenlese | Urteil |
|---|---|---|---|---|
| 41 | `q = 3` exakt, `s = 1…12`: Maxima von `h` mit und ohne Minimalität; im Fenster (`s ≤ 2`) höchstens `h = 6`, `h/s ≤ 3` | [Gegenmodell](R3_TQ_KVH_GEGENMODELL_CHATGPT.md) §1 | Zeugen unabhängig geprüft; Vollständigkeit beruht auf eigenem Branch-and-Bound | C-r |
| 42 | Schnitt-Reparatur-Familie für jede Primzahlpotenz `q ≥ 4`: inklusionsminimal, `s = 2b/q²`, `h = (2q−4)b/q²`, `h/(qb) → 0` | Gegenmodell §2 | Code exakt für `q = 5, 7`; Beweisgegenlese offen | C |
| 43 | Für jede Ersetzung `(C \ R) ∪ A` eines perfekten Codes gilt `h ≤ q²|R|`; ein Gegenmodell braucht also `|R| ≥ c·q·s` (fast größenneutrale Reparatur) | Gegenmodell §2.4 | Claude (Löcher nur in den disjunkten Bällen der entfernten Codepunkte, Ballgröße `q²`) | B |
| 44 | `q = 4`-MILP in 12 s ohne Ergebnis | Gegenmodell §1.3 | — | keine Aussage |

**Stand Abbruchkriterium §4.4:** Ein Gegenmodell wurde nicht gefunden, und alle Befunde (Rang 4, Teilwürfel, Schnitt-Reparatur, `q = 3`) liegen weit unter `q³s`. KV-H ist damit eine gut gestützte, offene Abschlussvermutung. Der Stabilitätsangriff (Tiling) ist gescheitert. Letzter Beweisversuch mit neuem Werkzeug: blockverfeinerte Delsarte-Positivität ([Auftrag](auftraege/AUFTRAG_CHATGPT_SPLIT_LP.md)). Bringt er keinen Gewinn, wird geparkt.

## 8. Nachtrag 11.12. 09:50 (Dot zum Split-LP; Wege 2 und 3)

| # | Ergebnis | Quelle | Gegenlese | Urteil |
|---|---|---|---|---|
| 45 | Das Ziel des Split-LP-Auftrags (`qP₁ + 2P₂ = o(qb)`) ist durch Hamming ∪ Teilwürfel analytisch unerreichbar: `P₂ ≳ (b/q²)·binom(q−3,2)(q−1)² = Θ(q²b)`, die Menge erfüllt alle LP-Bedingungen. Eine LP über Abstandsverteilungen sieht die Minimalität nicht. | Dot (ChatGPT) | Claude (Zählung nachvollzogen) | B; Fehler im Auftragszuschnitt (Claude), gleiche Falle wie KV-Q |

Der laufende Split-LP-Auftrag wird nicht abgebrochen, sein Ergebnis gilt aber vorab als „kein Gewinn“.

**Folgerung:** Jeder Beweis von KV-H muss die Minimalität wesentlich benutzen. Distanz- und Momentenschranken für beliebige `T` reichen nicht. Danach parallel:
- **Weg 2 (Fable):** `Q = o(qb)` für minimale `T` ⇒ KV-H über Lemma N. [Auftrag](auftraege/AUFTRAG_FABLE_KVQ_MIN.md)
- **Weg 3 (ChatGPT):** Nähe zu einem MDS-Code, gemessen an fehlenden Codepunkten `|C \ T|` (nicht `|T Δ C|`). Wegen `h ≤ q²|C \ T|` genügt `|C \ T| = o(b/q)`. [Auftrag](auftraege/AUFTRAG_CHATGPT_MDS_NAEHE.md)

## 9. Nachtrag 11.12. 09:55 (Split-LP, MDS-Nähe)

| # | Ergebnis | Quelle | Gegenlese | Urteil |
|---|---|---|---|---|
| 46 | Lemma II.3 (Kang–Xiong) gilt ohne Linearität und für jedes ganzzahlige `q ≥ 2` (zyklische Charaktere) | [Split-LP](R3_TQ_SPLIT_LP_CHATGPT.md) §0 | — | C (nur gebraucht, falls später verwendet) |
| 47 | Blockverfeinerung bringt bei koordinatensymmetrischen Nebenbedingungen exakt keinen Gewinn (Symmetrisierung über `S_n` einer konvexen LP); Einzel-Fourierschranke ändert das Optimum nicht; LP-Maximum = Flächenkapazitätsschranke | Split-LP §§1.3, 2 | Claude (Symmetrisierungsargument nachvollzogen) | B; rationale LP-Zertifikate B-r |
| 48 | Paarmoment `qP₁ + 2P₂` ist für beliebige lochfreie `T` im Fenster `Θ(q²b)` (Hamming ∪ Teilwürfel + Auffüllung; obere Schranke `2J·L_q(s)`) | Split-LP §4 | bestätigt Dot (Nr. 45) | B |
| 49 | Literatur: kein Stabilitätssatz für fast-OA vom Index 1 ohne Linearität (Martínez u. a. 2406.19516, Potapov 2109.14962, Excess-Coverage-Arrays geprüft) | [MDS-Nähe](R3_TQ_MDS_NAEHE_CHATGPT.md) §1 | — | Literaturbefund, nicht erschöpfend |
| 50 | `q = 3`: Alle 72 perfekten Codes aufgezählt (zwei Wege). Minimale Zeugen verfehlen jeden perfekten Code um 4–7 von 9 Punkten (`s = 2`: `D = 4 > b/q`) | MDS-Nähe §2.1 | Code, doppelte Aufzählung | B-r; nur `q = 3` |
| 51 | Schnitt-Reparatur `q = 5`: `D(T) = b/q²` exakt, Zertifikat über Konfliktmatching (75 disjunkte Abstand-2-Paare) | MDS-Nähe §2.2 | Code | B-r |

**Stand:** Das Split-LP-Gate ist negativ und erledigt; jede Methode über Abstandsverteilungen scheidet für KV-H aus. Weg 3 wird geparkt: Es gibt keine Literatur, und die `q = 3`-Daten sprechen eher gegen eine allgemeine MDS-Nähe. Das ist allerdings nur ein Hinweis, denn das Fenster bei `q = 3` ist winzig. Offen ist nur noch Weg 2 (Fable, läuft). Bringt er keinen Beweis von KV-Q für minimale `T`, wird geparkt.

## 10. Nachtrag 11.12. 10:10 (Fable Weg 2)

| # | Ergebnis | Quelle | Gegenlese | Urteil |
|---|---|---|---|---|
| 52 | Satz A (Sternersetzung): Für jedes `R ⊆ C⁰ = {c ∈ C : c_∞ = 0}` ist `T_R = (C∖R) ∪ {c + e_t : c ∈ R, t ∈ F_q}` lochfrei, inklusionsminimal, `s = h = (q−1)|R|` | [Fable](claude/R3_TQ_KVQ_MIN_FABLE.md) §2 | Claude: Überdeckung, Löcher `c + u·e_∞`, Privatheit der Punkte mit `c_∞ ≠ 0` nachvollzogen; [ChatGPT](R3_TQ_GEGENLESE_KVQ_MIN_CHATGPT.md) alle Stellen B, Code exakt | B |
| 53 | Satz B: minimale Familie im Fenster `C₀ = 1` mit `Q/(qb) → 1/2`, `P₁ = 0`, `m_F = q−2` auf `binom(q−2,2)·b/q³` Flächen; Korollar für alle `C₀` | Fable §§3–4 | ChatGPT: B, Prüfwerte `q = 4, 5, 7` exakt; Wortlaut bei `q = 4` (Flächentypen fallen zusammen) und Verlustidentität §7 (nur über `M(x) ≥ 1`) redaktionell korrigiert | B |
| 54 | **KV-Q ist auch für inklusionsminimale `T` falsch.** Weg 2 geschlossen. | Fable §5 | ChatGPT | B |

**Strukturbefund (für das Manuskript):** Alle Größen zweiter Ordnung (Diskrepanz `D`, `Ψ`, `Φ`, `Q`, `P₂`, Paarmomente) sind als Hebel für KV-H ausgeschlossen. Sie können bei minimalen `T` im Fenster von der Ordnung `qb` sein (Nr. 48, 53), während `h = s` klein bleibt. Ein Beweis von KV-H muss die Größe erster Ordnung `h` bzw. `E = Σ(N−1)₊` direkt kontrollieren. Die beiden bekannten minimalen Familien trennen die Phänomene: Die Schnitt-Reparatur hat Löcher ohne schwere Flächen (`h = (q−2)s`), die Sternersetzung schwere Flächen ohne Löcher (`h = s`).

**Stand Abbruchkriterium §4.4:** Alle Angriffe auf KV-H sind ohne Erfolg (Stabilität, Split-LP, MDS-Nähe, KV-Q-min). Es gibt kein Gegenmodell; alle drei bekannten minimalen Familien haben `h = O(q·s)`. Empfehlung: **parken**. Die Ordnungsfrage ist auf KV-H reduziert, und KV-H ist eine präzise, gut gestützte Vermutung erster Ordnung mit dokumentierten Barrieren. Nicht verfolgt: Weg 4 (alle `q` Farben gemeinsam, Lemma Z ohne KV-H).

## 11. Nachtrag 11.12. 10:40 (Fable Weg 4)

| # | Ergebnis | Quelle | Gegenlese | Urteil |
|---|---|---|---|---|
| 55 | Lemma F (exakte Fehlfarbenbilanz `Σ_a h_a = Σ_y R(y) − q²d`), Lemma W1 (`Σ_a h_a^{(i)} = n₀ + n₁^{(i)}`, über `i` summiert = K3′), Lemma W2 (Leergeraden-Identität ohne `K = 0`) | [Fable Weg 4](claude/R3_TQ_WEG4_FABLE.md) §§1–2 | offen | C |
| 56 | Robuster Bush über alle Farben gibt nur `d ≥ (2 − o(1))·B/q²` (< Satz O); Mittelung mit KV1 höchstens Konstante 1 | Fable §3 | offen | C |
| 57 | Vermutungskette **KV-H ⇒ KV-U ⇒ KV-L ⇒ Z ⟺ Z-D** (Folgerungen bewiesen, Aussagen offen); exakter Spezialfall Z-T | Fable §4 | offen | C |
| 58 | Z-T im periodischen Rang-4-Fall mit komplanaren Spaltenpunkten: `s ≥ (1 − 1/q)·b` (Jamison / Brouwer–Schrijver) | Fable §4.2 | offen | Skizze |

**Lesart.** Weg 4 endet wie die Wege 1–3 an einer exakten Identität. Nimmt man alle Farben zusammen, ist man wieder bei `S` und K3′. Neu und brauchbar ist die Vermutungskette. KV-L ist schwächer als KV-H, betrifft ein einzelnes Objekt (eine Farbklasse in einem fast lateinischen Hyperwürfel) und benutzt genau die Zusatzinformation der Mehrfarbigkeit. Nr. 58 deutet an, dass die Kosten in der lateinischen Hülle sogar von der Ordnung `b` statt `b/q²` sein könnten.

**Entscheidung (Empfehlung Claude): parken.** Abschlussvermutungen fürs Manuskript: KV-H und, schwächer, KV-L. Optionale kostenlose Abrundung über ChatGPT: Gegenlese der Lemmata F, W1, W2 und der Kette ([Auftrag](auftraege/AUFTRAG_CHATGPT_GEGENLESE_WEG4.md)); Z-T exakt für `q = 3, 4` ([Auftrag](auftraege/AUFTRAG_CHATGPT_ZT_EXAKT.md)).

## 12. Nachtrag 11.12. 10:50 (Gegenlese Weg 4, Z-T exakt)

- **Nr. 55–57 → B** ([Gegenlese](R3_TQ_GEGENLESE_WEG4_CHATGPT.md), 6/6 Stellen, exakte Kontrolle an `CA(340)` und einem `q = 3`-Beispiel). Präzisierungen: KV-L wird mit `C₀′ = 3C`, `C₁ = 7C` angewandt; Z-D meint die gewichtete Gitterlast mit festem Abstand; „höchstens Konstante 1“ in §3.3 ist nur die Diagnose für `V₃ = 0`; „schwächer“ heißt bewiesene Implikationsrichtung, nicht strikt. Nr. 58 bleibt Skizze.
- **Nr. 59 (Z-T, Messung):** `q = 3` exakt für alle lateinischen Hyperwürfel (alle 24 sind affin, also isomorph): `s_min = 4 = 4·b/q² = (4/9)·b`. `q = 4` nur Intervalle: `F₄`-Hülle `s ∈ [3, 31]`, `Z/4`-Hülle `s ∈ [24, 40]` (Untergrenze `6·b/q²` aus exakten Schnitt-Teilproblemen). [Z-T](R3_TQ_ZT_EXAKT_CHATGPT.md). Kein asymptotischer Befund. Bei `Z/4` ist die Hülle schon klar teurer als `b/q²`, bei `F₄` ist die Untergrenze noch schwach.
