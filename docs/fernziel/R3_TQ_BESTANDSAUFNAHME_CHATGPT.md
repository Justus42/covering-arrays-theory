# R3/R4 – Bestandsaufnahme und zwei Moonshots

**Stand:** 10.12.2026 · `Justus42/covering-arrays-theory`, `claude/fable-teilperm-global` · gelesener [Commit `3ee3fc22c649fe35d2c11772904f723d19276429`](https://github.com/Justus42/covering-arrays-theory/commit/3ee3fc22c649fe35d2c11772904f723d19276429).

**Urteil:** Die Preisformel ist nicht der noch fehlende Durchbruch. Ihre allgemeine Version steckt bereits in K3′. Gesucht ist ein neuer, globaler Realisierbarkeitssatz, nicht eine weitere Bilanz für eine immer kleinere Unterklasse.

## 1. Architektur

- **B:** Echte Überdeckungen entsprechen lochfreien Mengen `S ⊆ [q]^(q+2)`; `B = q^q`, `d = |S|−B`, `J = binom(q+2,2)`. Jede Orientierung hat Überschuss `d`.
- **B:** M3 ist asymptotisch bei Konstante 3 ausgereizt; M3+ erreicht die Ordnung ebenfalls nicht (Dreibein-Gegenkonten).
- **B:** Satz O liefert für echte Arrays `Δ ≥ 3,01 q^(q−2)` ab `q ≥ 48559`; kein Ordnungsgewinn.
- **B:** K3′ erfasst den tatsächlichen Wert `v(F)` der Gitter; Lemma R macht `ω(q^(q−2))` äquivalent zu Lemma Z: wertvolle Flächen tragen bei beschränktem normiertem Überschuss asymptotisch keinen positiven Überschussanteil.
- **B:** Z für flache Arrays, wenige schwere Orientierungen, periodische Arrays von Korang ≤ 4 (Primzahlpotenzen) und Klasse (a) mit `L²=o(q)`; Klasse (a′) unter `δL≤1/4`, `L²=o(q)`, `δ=o(1)`.
- **B:** Satz L erledigt den starren Bereich (R) für `q≥4` durch Nichtexistenz; die robuste Bilanz mit Leitkonstante 4 allein tat dies nicht.
- **B:** Satz P/F liefert die exakte Fensterreduktion für geradeneinfache Arrays; D2 nur in der reparierten Maximum-Fassung.
- **O:** Fensterleere; bereits Typ 2 unterhalb von (R), ferner gemischte Typen und Partnergrößen, sowie nicht geradeneinfache Arrays.
- **O:** (i) fast volle Flächen ab `δL≈1`, (iii) Schwelle `√q≲L<q/2`; die drei Morgenfälle sind weiterhin nützliche Testregime, aber keine disjunkte oder nachweislich erschöpfende Fallpartition.
- **Einordnung:** Die heutige Abnahmeliste Nr. 1–22 ist maßgeblich; die ältere Übergabe und die Register sind bei Teilpermutationen noch nicht nachgezogen. B-r Nr. 5, 10, 14 bleiben endliche Rechnerbefunde mit offener unabhängiger Zweitprüfung, nicht asymptotische Sätze.

## 2. Gemeinsamer Kern

### Das allgemeine Fenster ist praktisch schon da

In SATZ_E §1–2 (B nach Gegenlese) steht für **beliebige** echte Mengen bereits die Preisidentität

`d = ((q−1)B + n₀ + qP₁)/(q+1+J v̄)`,

mit `P₁ = Zahl belegter Geraden − (q+2)B`, `v̄ = V/(Jd)`, `V = Σ_{x∉S}(t(x)−1)_+`. Hier bezeichnet `t(x)` die Zahl belegter Achsengeraden durch den leeren Punkt `x`. Für die tatsächlichen Projektionsgitter gilt außerdem `X = Σ_F(a_F b_F−m_F) = Σ_x binom(t(x),2)`.

**Lesart der vorhandenen B-Identitäten (kein neues Lemma):** Der geradeneinfache Quotient `2m̃/T̄` aus P ist genau `v̄`. Als allgemeine Ersatzgrößen bieten sich `m_eff = X/(Jd)` und `T̄ = 2X/V` an; sie benutzen Projektionsgitter statt Teilpermutationen. K3′ berücksichtigt den Verlust durch mehrfach belegte Geraden bereits über `P₁`. Es gilt `0≤P₁≤(q+2)d`; bei Geradeneinfachheit ist die obere Grenze erreicht. Zudem ist `m_eff≤q`, wie in SATZ_E §3–4 verwendet.

Damit lautet das natürliche **allgemeine Fenster** in der Sprache der vorhandenen Bilanz:

- `v̄ = Ω(q)` (äquivalent zur Kombination `m_eff = Ω(q)`, `T̄ = O(1)`);
- `n₀ = O(qB)`.

Der Term `qP₁` ist bei kleinem `d` automatisch `O(B)`. Die Größenordnungen der K3′-Identität entsprechen genau `d=O(B/q²)`; das Fenster ist als Umformulierung des bestehenden Ziels zu verstehen, nicht als zusätzlicher bewiesener Struktursatz. Das Problem ist seine **Leere**, nicht seine Formulierung. Für ein Manuskript wäre die allgemeine Fassung kurz gesondert gegenzulesen. Keine neue Herleitung in diesem Auftrag.

### Was wirklich fehlt

Alle offenen Regime teilen denselben Konflikt: Viele große, wertvolle Projektionsgitter müssen mit überwiegend niedrigem Zelltyp gleichzeitig in einem gemeinsamen globalen Array liegen. Lemma T′ zeigt, dass ihre Träger für genügend kleines festes `ε` nicht zu stark konzentriert sein dürfen; sie müssen in einem billigen Array auf der Skala `qB` verstreut sein. Hohe Überlappung zerstört den Wert, aber geringe Überlappung allein ist noch kein Widerspruch. Das Dreibein demonstriert lokale Verträglichkeit, nicht globale Existenz.

- **Doppelgeraden/Nicht-Teilpermutationen:** P mit `m_F(m_F−1)` und C1* sind nicht universell. Projektionsgitter retten die Bilanz, nicht die E*-Injektion und L*-Struktur. Wenige Doppelgeraden global sind keine Garantie, dass ihre gewichtete Wirkung auf wertvolle Flächen klein ist.
- **Teilpermutationen:** L* hat außer dem Typterm zwei eigenständige Strukturterme `Θ_part`, `Θ_D`. Hohe Typen können den reinen Typterm sogar verschärfen; fehlende Partnergleichheit und `D≠2` bleiben das Problem. Selbst `T̄=2` erzwingt (R) nicht. Bei beliebigem festen `C` kann die erzwungene mittlere Flächengröße weit unter `q/3` liegen.
- **Leichte/fast volle Flächen:** Bei `δL≈1` bricht das lokale Verunreinigungsargument; bei `L≈√q` verliert die Abschätzung des zweiten Moments durch das Maximum den benötigten Faktor. Leichte Flächen sind als Träger der Außeninzidenzen relevant, auch wenn sie selbst wenig Wert liefern.

**Diagnose:** Ein globales Budget darf nicht nur zählen, *wie viele* Fremdinzidenzen auftreten. Es muss kontrollieren, *wo* sie relativ zu den Gittern anderer wertvoller Flächen auftreten. Die Arbeit vom 10.12. hat genau diese Abhängigkeit freigelegt; weitere erste Momente werden wahrscheinlich wieder nur Konstanten liefern.

## 3. Moonshots

### M1 – Globaler Korrelationssatz für Gitter und Fremdrichtungen (Priorität 1)

**Zielaussage (offen, bewusst stark):** Für feste `C, ε>0` existiert `f_{C,ε}(q)→0`, sodass bei `d≤CB/q²` die Summe der Gitterwerte aller Flächen mit `v(F)≥εq(m_F−1)` höchstens `f_{C,ε}(q) qJd` beträgt. Der neue Hebel soll ein schnittübergreifender Inzidenztransport sein: Außeninzidenzen einer wertvollen Fläche werden über gemeinsam fixierte Koordinaten und weitere Achsen zu Gitterinzidenzen anderer Flächen verfolgt. Gesucht ist ein Überschuss an erzwungener Verunreinigung oder Typ-0-Punkten, nicht bloß eine Umzählung von V.

**Reichweite:** Würde Lemma Z ohne Fallpartition schließen. Als Zwischenziel eine gewichtete Überlastungsungleichung für die Fremdrichtungsinzidenzen, deren Kapazitätsseite nicht durch Dreibein-Konten sättigbar ist. Keine globale Typ-2-, Partner- oder Geradeneinfachheitsannahme. Ein Teilresultat nur in diesen Klassen wäre kein Moonshot-Erfolg.

**Bearbeiter:** Fable als Beweiser. Ausgangspunkte T′, Satz-I-Kopplung, E* und die genaue Stelle in L*. Nicht die komplette Teilperm-Kette erneut lesen lassen.

**Erster billiger Test:** Auf Papier die bisher zulässigen Dreibein-, Doppel-Dreibein- und lokalen FAST-VOLL-Profile durch das vorgeschlagene Transportgesetz schicken. Für den entscheidenden Schritt ausdrücklich benennen, welche gemeinsame Koordinatenbelegung benötigt wird, die ein isolierter 3-/4-Würfel nicht erfasst. Wenn ein einziger lokaler Ansatz als „global“ ausgegeben wird, ist der Test verfehlt.

**Frühes Scheitern:** Wenn Bedarf und Kapazität beide wieder nur `Θ(qB)` sind, alle bisherigen Gegenprofile das neue Gesetz erfüllen oder das Argument punktweise `D≤2` beziehungsweise gleich große Partner zurückfordert. Dann sofort stoppen. Das vorgeschlagene Transportgesetz ist noch nicht vorhanden; die Zielaussage selbst ist eine Fassung von Z, kein Fortschritt durch Umbenennung.

### M2 – Bedingte Spektral-/Momentenschranke statt Flächenfallanalyse (Priorität 2)

**Zielaussage (offen):** Ein für alle echten Arrays gültiges, asymptotisch skalierendes Zertifikat, das bei `d≤CB/q²` einen Widerspruch erzeugt. Ausgangspunkt Lemma Δ: Positivität von `⊗(qI−J)` koppelt alle Würfeldimensionen über alternierende quadratische Überschussmomente `M_r`. Ziel ist nicht bloß ein weiteres Paar-LP, sondern eine Positivitätsbedingung für *gemeinsam konditionierte* Schnitte, etwa relative Momente von benachbarten Gittern mit tatsächlicher Projektion und Zelltyp. Ein Zertifikat für beliebiges festes `C` würde Z umgehen und unmittelbar die Ordnung liefern.

**Reichweite:** Unabhängig von der Einteilung in leichte, volle und Teilpermutationsflächen. Lemma Δ selbst ist nur geradeneinfach formuliert; der Beitrag mehrfach belegter Geraden muss vor einer allgemeinen Anwendung korrekt bilanziert werden. Die alternierende Reihe ohne Kontrolle höherer Momente reicht nicht.

**Bearbeiter:** Astra/Codex zur gezielten Modellanalyse, erst nach einem erfolgreichen Gate Fable für ein analytisches Zertifikat. Kein großer Solverlauf als erster Schritt.

**Erster billiger Test:** Prüfen, ob Lemma Δ als Paar-Kern vollständig in der bereits ausgeschöpften Delsarte-Ebene steckt. Dann eine einzige zusätzliche bedingte Momentenbedingung identifizieren und an einem bekannten M3+-Scheinkonto auf echte Trennwirkung prüfen. Positivkontrolle: echte Arrays aus der Messung. Das ist ein Vorschlag für einen Folgeauftrag; hier keine Rechnung.

**Frühes Scheitern:** Die Bedingung ist nur ein umgeschriebenes Distanzmoment, die Relaxation behält billige Scheinkonten oder die Verbesserung bleibt bei festem `C₀`. Der Korang-4-Drei-Punkt-SDP-Befund (Satz U) ist eine Warnung vor reinen numerischen Konstantenverbesserungen, kein Unmöglichkeitssatz für diesen allgemeinen Ansatz. Ohne neue Bedingung nicht erneut TB-SDP oder die Korang-Leiter starten.

## 4. Empfehlung

Lemma Z als **Zielformulierung** behalten, nicht als Verpflichtung zur bisherigen Fallstrategie. M1 einmal mit harter Abbruchregel an Fable geben; M2 als unabhängigen, kleinen Modelltest an Astra/Codex. Kein weiteres flächenspezifisches Lemma, außer es liefert nachweislich eine der fehlenden globalen Kapazitätsschranken. Keine bloße Verbesserung der Konstante 3,01 als neues Fernziel.

Die Manuskriptlinie davon entkoppeln: Satz O, Z(a)/(a′), flache Arrays, K4 und die neue Kette L/P/F sind bereits eigenständige Resultate bzw. präzise Reduktionen. Ihr Geltungsbereich ist enger als das Gesamtziel; nicht als allgemeines ω-Resultat ausgeben. Ein Scheitern beider Moonshots wäre ein sinnvoller Anlass, die Ordnungsfrage zu parken und die bewiesenen Teile zu bündeln, nicht zehn neue Unterfälle zu eröffnen.

**Lesebasis / Grenzen:** [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/3ee3fc22c649fe35d2c11772904f723d19276429/docs/fernziel/AUFTRAG_CHATGPT_BESTANDSAUFNAHME.md); `docs/UEBERGABE_R3R4_2026-12-11.md`, `STATUS.md`, R3/R4-relevante Einträge in `docs/ANSAETZE.md`, `docs/THEOREMS.md` §4, `docs/FELD.md` (Überblick), zentral `docs/fernziel/R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md` (Nr. 1–22). Gezielt nachgelesen: `docs/fernziel/claude/R3_TQ_GERADENEINFACH_FABLE.md` §§0–3, `R3_TQ_KERN_BELEGUNG_FABLE.md` §2.3–2.4 und `R3_TQ_SATZ_E_FABLE.md` §§1–6. B bezeichnet den übernommenen Abnahmestatus, keine erneute Verifikation. Moonshots sind Vorschläge, keine Beweise oder getesteten Verfahren. Ein Durchgang, keine mathematische Rechnung, kein Prüfcode, keine Repo-Änderung.
