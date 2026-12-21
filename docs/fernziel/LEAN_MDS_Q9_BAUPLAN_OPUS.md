# Lean-Bauplan Stufe 0: nichtlineare MDS-Vermutung für `q = 9`

21.12.2026 · Opus · Branch `claude/lean-mds-q9-bauplan` · Messpilot: `Justus42/combinatorics-lean`, Branch `claude/lean-mds-q9-pilot` (Commit `6ed4e57`), Ordner `mds-q9-pilot/` · Hilfsrechnungen: [`scripts/fernziel/lean_mds_q9_bauplan/`](../../scripts/fernziel/lean_mds_q9_bauplan/)

Grundlage: [`LITERATURWACHE_330_DOT.md`](LITERATURWACHE_330_DOT.md), [`MDS_Q9_T7_OPUS.md`](MDS_Q9_T7_OPUS.md), [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md), [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md), [`MDS_Q9_TABELLE_CA_OPUS.md`](MDS_Q9_TABELLE_CA_OPUS.md), Nachträge 126–144 in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md). THEOREMS, RUN_LOG, STATUS, FERNZIEL sind nicht geändert (Auftrag).

## Ergebnis in Kürze

**Urteil: (b).** Ein Lean-Beweis mit **einer** benannten Voraussetzung ist machbar. Die Vertrauensbasis ist dann der Lean-Kernel mit den drei Standardaxiomen, ohne `native_decide`. Die Voraussetzung lautet:

> **H4:** Jedes System von vier paarweise orthogonalen lateinischen Quadraten der Ordnung 9 ist (als `(6, 9², 5)`-Code) äquivalent zu einem der 96 Spezies-Vertreter, die aus den Daten von Egan–Wanless gebildet werden.

- Alle anderen externen Eingänge lassen sich durch eigene, in Lean geprüfte Rechnungen oder Handbeweise ersetzen, auch Lam–Kolesova–Thiel (die vier Ebenen), Bruck 1963, die EW-Liste der 5-MOLS und Steinke/Dür (`t = 4`), siehe §3.
- `t = 3` (Bush) ist für ungerades `q ≥ 3` schon in Lean bewiesen, als `theoremD` in `combinatorics-lean/bush-excess` (`N ≥ q³ + dBound q`, `dBound 9 = 17`).
- `t = 8` folgt aus einem kurzen Paritätsargument, `t ≥ 9` aus der Kugelpackungsschranke, `t = 2` aus der MOLS-Schranke. Das sind drei Handlemmata.
- (a), also ganz ohne H4, ist nicht in Reichweite. Man müsste die Aufzählung von Egan–Wanless über alle MOLS(9) in Lean wiederholen.
- (c) trifft nicht zu. Der einzige Schritt mit echtem Risiko ist Stufe 2 → 3 von `t = 7` (1,32·10⁸ DLX-Knoten). Hochgerechnet aus dem Pilot kostet er im Kernel etwa 0,5–5 CPU-Tage. Diese Zahl ist geschätzt (C), denn ein DLX-Knoten im Kernel ist noch nicht gemessen.

**Messpilot (in Lean geprüft, kein `sorry`, kein `native_decide`, Axiome nur `propext`, `Classical.choice`, `Quot.sound`):**
- Satz `prs_10_6_radius_le_three`: Jedes Wort aus `GF(9)^10` hat Abstand höchstens 3 vom Code `PRS(10,6)_9`. Das ist der Endschritt von `t = 7`.
- Beweisweg: ein generischer, bewiesener Checker und ein Zertifikat aus 6561 Nebenklassenvertretern.
- Kernelprüfung **39 s**, Spitzenspeicher **6,8 GiB**, ganzer Build 54 s.
- Skalierungsmessung mit einem schnellen Tabellen-Checker (Korrektheitsbeweis steht noch aus): Der Endschritt von `t = 5`, also `PRS(10,4)_9` mit 531 441 Nebenklassen und Radius ≤ 5, besteht im Kernel in **438–514 s** (zwei Läufe). Er ist auf 729 Sätze in 9 Dateien verteilt, der Spitzenspeicher liegt bei **3,2 GiB** je Datei.
- Wichtigste Lehre: Eine einzelne Kernel-Deklaration verträgt nur etwa 10⁴ Einträge, danach läuft der Speicher über (über 12 GiB, Abbruch).

**Aufwand:** rund 9–13 Agentenwochen, dazu 1–6 CPU-Tage Kernelrechnung, zu 80 % in Stufe 5 (§5). Bis H4 gilt der Gesamtsatz in Lean als „bedingt“.

## 1. Abhängigkeitsgraph der Kette

### 1.1 Gesamtbild

```
E: kein (n, 9^k, n−k+1)-Code mit k ≥ 2, d ≥ 3, n ≥ 11          [Endaussage, beliebiges 9-Alphabet]
 └─ R0  MDS ⇔ OA Index 1; Punktieren auf Länge 11 (k ≤ 8) bzw. k+2 (k ≥ 9)   [Hand]
     ├─ t = 2   kein 9-MOLS(9)                                       [Hand: MOLS-Schranke]
     ├─ t = 3   kein OA(9³; 3, 11, 9)                                [Hand, in Lean vorhanden: bush-excess theoremD]
     ├─ t = 4   kein (11, 9⁴, 8)   ← Kette K4 über 7-MOLS(9)          [Rechnung]
     ├─ t = 5   kein (11, 9⁵, 7)   ← Kette K5 über 6-MOLS(9)          [Rechnung]
     ├─ t = 6   kein (11, 9⁶, 6)   ← Kette K6 über 5-MOLS(9)          [Rechnung]
     ├─ t = 7   kein (11, 9⁷, 5)   ← Kette K7 über 4-MOLS(9)          [Rechnung]
     ├─ t = 8   kein (11, 9⁸, 4)                                     [Hand: Parität, Bespalov / Nr. 316]
     └─ t ≥ 9   kein (k+2, 9^k, 3)                                   [Hand: Kugelpackung 1 + 8(k+2) > 81]
Basis der Ketten:
  4-MOLS(9): 96 Spezies  ── H4 (EW, Voraussetzung)
  5-MOLS(9): 56 = 20 + 36 ← heute: LKT + EW maxMOLS9.5;   im Plan: aus H4 durch Erweitern  [Rechnung]
  6-MOLS(9): 15           ← heute: Bruck + LKT;           im Plan: aus 5-MOLS durch Erweitern
  7-MOLS(9): Netze mit Defizienz 1 ← heute: Netzvervollständigung + LKT; im Plan: aus 6-MOLS
  8-MOLS(9): 7 affine Ebenen ← heute: LKT;                im Plan: aus 7-MOLS
```

### 1.2 Bausteine

Alle Ketten benutzen dieselben Bausteine.
- **Schichtlemma (Hand):** Ein `(k+1, 9^t, k−t+2)`-Code zerfällt nach der letzten Spalte in 9 Schichten. Jede Schicht ist ein `(k, 9^{t−1}, k−t+2)`-Code, und jedes Wort einer anderen Schicht stimmt mit jedem Schichtwort in höchstens `t−1` Stellen überein.
- **Invarianzlemma (Hand):** Äquivalenz (Spaltenpermutation, Symbolpermutation je Spalte) erhält Abstand, Index 1 und Schichtstruktur. Deshalb darf die feste Schicht ein Klassenvertreter sein.
- **Schichtschritt (Rechnung):** Er hat drei Teile:
  1. Kandidatenmenge, das sind alle Wörter mit höchstens `t−1` Übereinstimmungen;
  2. exakte Überdeckung der von `X` nicht getroffenen `t`-Muster durch Kandidaten;
  3. Zerlegung der Vereinigung in 8 Schichten (Färbung).
- **Klassen:** Für die Endaussage zählt nur die **Vollständigkeit**: Jede gefundene Lösung ist zu einem Vertreter der Liste äquivalent. Die Nicht-Äquivalenz der Vertreter untereinander und `|Aut|` braucht der Beweis nicht. Das spart in Lean Traces/nauty ganz ein. Statt einer kanonischen Form genügt ein explizites Isomorphiezertifikat je Lösung.

### 1.3 Schritte mit Art, Eingang und Größe

Belegart der Zahlen: aus den Läufen von Nr. 317, 324/325, 330 (`output.txt`), sonst markiert.

| # | Schritt | Art | Eingang | Größe |
|---|---|---|---|---|
| R0 | MDS ⇔ OA; Punktieren; `t ≥ 9` | Hand | – | – |
| T2 | kein 9-MOLS(9) | Hand | – | – |
| T3 | kein `OA(9³;3,11,9)` | Hand, in Lean vorhanden | `bush-excess` `theoremD` | – |
| T8 | kein `(11, 9⁸, 4)` | Hand (Parität: ein Wort im Abstand 2 paart die 11 Koordinaten, 11 ist ungerade) | Bespalov 2022 / Nr. 316 | – |
| B5–B8 | 5-, 6-, 7-, 8-MOLS(9) aus 4-MOLS(9) | Rechnung (im Plan neu) | H4 | 96 Spezies, je Erweiterung um eine Spalte; geschätzt klein (C) |
| K4.1 | 7-MOLS(9) → `(10, 9³, 8)` | Rechnung | 11 Fahnenbahnen der 4 Ebenen | Kandidaten 648 (desarg.) bzw. ≤ 216; DFS ≈ 4,4·10⁴ Knoten je Spezies; 1 Überdeckung (649 Knoten), 1 Färbung |
| K4.2 | Radius `PRS(10,3)_9 ≤ 6` | Rechnung | – | 9⁷ = 4 782 969 Nebenklassen |
| K5.1 | 6-MOLS(9) → `(9, 9³, 7)` | Rechnung | 15 Spezies | 14 von 15 mit weniger Kandidaten als 648 (Zählbeleg); DFS ≈ 4,4·10⁴ je Spezies |
| K5.2 | → `(10, 9⁴, 7)` | Rechnung | 1 Klasse | 5832 Kandidaten = benötigt (erzwungen), 734 832 Muster |
| K5.3 | Radius `PRS(10,4)_9 ≤ 5` | Rechnung | – | 9⁶ = 531 441 Nebenklassen (**im Pilot gemessen**) |
| K6.1–3 | 5-MOLS(9) → `(8,9³,6)` → `(9,9⁴,6)` → `(10,9⁵,6)` | Rechnung | 56 Spezies | 56 → 5 → 3 → 3 Klassen; zusammen ≈ 1,2·10⁷ Knoten, größter Einzellauf 3,4·10⁶; Kandidaten ≤ 52 488 |
| K6.4 | Endschritt `(10, 9⁵, 6)`: 0 Kandidaten | Rechnung | 3 Klassen | 2 linear: Radius ≤ 4 über je 9⁵ = 59 049 Nebenklassen; 1 nichtlinear: Kandidatensuche (DFS ≈ 6·10⁵ Knoten) |
| K7.1 | 4-MOLS(9) → `(7, 9³, 5)` | Rechnung | 96 Spezies (H4) | Kandidaten 17 010–23 328 je Spezies (Summe 1 770 378); 12 960 Muster; **1,32·10⁸ DLX-Knoten mit Wurzel-Symmetrie** (ohne: Schätzung 3,6·10⁸, gemessen 1,4–2,3-mal mehr); 8 Spezies mit Lösungen, `ΣL_X = 107` |
| K7.2 | → `(8, 9⁴, 5)` | Rechnung | 6 Klassen | Kandidaten ≤ 46 656; 204 120 Muster; Knoten ≈ Zeilen (erzwungen) |
| K7.3 | → `(9, 9⁵, 5)` | Rechnung | 6 Klassen | Kandidaten ≤ 104 976; 2,94·10⁶ Muster; erzwungen |
| K7.4 | → `(10, 9⁶, 5)` | Rechnung | 3 Klassen | 472 392 Kandidaten = benötigt; 3,97·10⁷ Muster; erzwungen |
| K7.5 | Radius `PRS(10,6)_9 ≤ 3` | Rechnung | 1 Klasse | 9⁴ = 6561 Nebenklassen (**im Pilot in Lean bewiesen**) |

Zwei Größenbeobachtungen, die den Plan bestimmen:
1. Ab Stufe 3 sind alle Überdeckungen **erzwungen**: Die Knotenzahl ist gleich der Zeilenzahl, oder die Kandidatenzahl ist gleich der benötigten. Dort braucht der Checker keinen Suchbaum. Es genügt „Kandidatenmenge vollständig, `|Kand.| = benötigt` ⇒ `U` = alle Kandidaten“ und danach die Prüfung der Färbung.
2. Der ganze Suchaufwand steckt in **K7.1** (96 Spezies, 12 960 Muster, je rund 20 000 Zeilen, Bäume bis 4·10⁷ Knoten je Spezies). Ein trivialer Unmöglichkeitsbeleg existiert dort nicht. Ich habe nachgezählt (`pat_test.py`): In keiner der 96 Spezies gibt es ein offenes Muster ohne Kandidaten oder mit genau einem Kandidaten.

## 2. Lean-Route je Schritt und Vertrauensbasis

### 2.1 Drei Arten der Prüfung

| Weg | Vertrauensbasis | Geschwindigkeit (Pilot) | Bewertung |
|---|---|---|---|
| **Kernel-`decide`** (`decide +kernel`) | Lean-Kernel, Axiome `propext` (und `Classical.choice`, `Quot.sound` aus Mathlib) | ≈ 10–20 µs je primitiver `Nat`-Operation; Speicher wächst je Deklaration mit der Schrittzahl | **Empfohlen.** Im Pilot bestanden. Zulässig in `combinatorics-lean` (CI verbietet `native_decide`) und nach dem Palomar-Profil. |
| `native_decide` | zusätzlich Compiler, Laufzeit, Axiom `Lean.ofReduceBool` | grob 10²–10³-mal schneller (nicht gemessen) | Nicht zulässig: Die CI von `combinatorics-lean` bricht ab. Höchstens als Vorab-Test in einem Wegwerfzweig. |
| LRAT-Zertifikat | (i) `bv_decide`-Checker: in Lean bewiesen, läuft aber nativ (`ofReduceBool`), also Vertrauen wie `native_decide`; (ii) Mathlibs `lrat_proof`: Kernel, gedacht für kleine Beweise; (iii) `cake_lpr` (CakeML): verifiziert, aber außerhalb von Lean, also eine benannte Voraussetzung „CNF `φ` unerfüllbar“ mit SHA-256 | Größe der LRAT-Beweise für K7.1 unbekannt, vermutlich GB-Bereich | Nur Rückfallweg für K7.1, falls der Kernel nicht reicht. Gibt eine zweite benannte Voraussetzung. |

Empfehlung: **ausschließlich Kernel-`decide`**, mit Zertifikaten, die die Kernelarbeit klein halten, verteilt auf viele kleine Deklarationen. Erzeugte Daten (Tabellen, Suchhinweise) dürfen von beliebigen Programmen stammen, solange der Kernel sie prüft. Sie ändern die Vertrauensbasis dann nicht (§6.3).

### 2.2 Route je Schritt

| Schritt | Route | Zertifikat / Checker | Aufwand (geschätzt) |
|---|---|---|---|
| R0, T2, `t ≥ 9` | Handbeweis | – | klein (Tage) |
| T8 | Handbeweis (Paritätsargument) | – | mittel (1 Woche) |
| T3 | Übernahme `theoremD` aus `bush-excess`; Projekte importieren einander nicht, also **kopieren mit SHA-Prüfung** wie bei `can464-source.sha256`, dazu eine Brücke `OA ⇒ CA` | – | klein |
| B5–B8 | Rechnung | Erweiterungssuche (gemeinsame Transversalen, exakte Überdeckung von 81 Wörtern) + Isomorphiezertifikate | mittel; Rechnung geschätzt Minuten (C) |
| Kandidatenmengen (alle Stufen) | Zertifikat + Checker | Liste der Kandidaten; Checker zählt alle Wörter durch (Projektionstabellen wie `cand2`) und vergleicht mit der Liste | Infrastruktur 1 Woche; Rechnung Minuten bis Stunden |
| K4.1, K5.1/5.2, K6.1–3 | Zertifikat + Checker | Zählbeleg (`|Kand.| < benötigt`), sonst Suchbaum-Hinweise (gewählte Spalte je Knoten) + Färbungen + Isomorphiezertifikate (Spaltenpermutation, Symbolpermutationen) | 1–2 Wochen; Rechnung Stunden (K6: ≈ 1,2·10⁷ Knoten) |
| K7.2–K7.4 | Zertifikat + Checker | erzwungen: Kandidaten vollständig und `|Kand.| = benötigt`, oder Propagation ohne Verzweigung; Färbung; Isomorphiezertifikat | 1 Woche; K7.4: OA-Prüfung über 3,97·10⁷ Muster, besser Linearität per Erzeugermatrix + 210 Determinanten |
| Radien K4.2, K5.3, K6.4 (linear), K7.5 | Zertifikat + Checker | Nebenklassenvertreter nach Syndrom geordnet (Pilot) | **K7.5 fertig (Pilot)**; Rest 1 Woche |
| K6.4 nichtlinear | Zertifikat + Checker | Kandidatensuche mit 0 Treffern (DFS-Checker) | in Kandidaten-Infrastruktur |
| **K7.1** | Zertifikat + Checker | Suchbaum-Checker über Bitmengen (§4.4); optional Wurzel-Symmetrie mit Erzeugern von `Aut(X)` als geprüften Permutationen | **2–4 Wochen + 0,5–5 CPU-Tage; Hauptrisiko** |
| Basis 4-MOLS(9) | **benannte Voraussetzung H4** | Lean prüft nur, dass die 96 Vertreter gültige 4-MOLS sind | klein |

### 2.3 Form der Voraussetzung

H4 wird **nicht** als `axiom` gesetzt, das Axiom-Gate der CI schlägt sonst an. Sie steht als Hypothese im Hauptsatz:

```lean
theorem mds_q9 (hH4 : ∀ C : Fin 81 → Fin 6 → Fin 9, IsMDS C 5 → ∃ i : Fin 96, Equiv C (rep96 i)) :
    ∀ n k (C : Finset (Fin n → Fin 9)), 2 ≤ k → C.card = 9 ^ k → minDist C = n - k + 1 → 3 ≤ n - k + 1 → n ≤ 10
```

`rep96` ist eine mit SHA-256 festgeschriebene Datenliste. Sie wird aus `maxMOLS9.4.txt`/`maxMOLS9.5.txt` (EW) und den Netzen der Ebenen erzeugt. Weil die Liste über H4 Teil der Aussage wird, gehört sie in die Aussagedatei bzw. in ein Datenmodul, das der Vergleicher sieht (§6). Für Palomar ist das eine bedingte Aussage, siehe §6.4.

### 2.4 Kurze Zertifikate für K7.1?

Geprüft, ohne Erfolg:
- **Triviale Belege** (Muster ohne Kandidat, erzwungene Zeile): 0 von 96 Spezies (`pat_test.py`, `pat_test_output.txt`).
- **LP-Relaxation** (ein Farkas-Vektor wäre ein Beleg mit etwa 13 000 rationalen Zahlen je Spezies): Für `EWmax5:16/-3` (17 847 Variablen, 12 960 Gleichungen) ist HiGHS-IPM nach 900 s nicht fertig (`lp2_output.txt`). Keine Aussage. Ob die Relaxation überhaupt unzulässig ist, bleibt offen.

Ein Schnittebenen- oder Farkas-Ansatz wäre der einzige Weg, K7.1 um Größenordnungen zu verkleinern. Er ist ein eigener kleiner Erkundungsauftrag (Stufe 5a, §5) und muss vor dem Bau des Suchbaum-Checkers geklärt sein.

## 3. Externe Eingänge: ersetzen oder verkleinern

| Eingang | heute gebraucht für | ersetzbar? | wie |
|---|---|---|---|
| Steinke 1992 / Dür 1994 (`t = 4`) | nur Literatur | **ja, schon jetzt** | Eigene Kette K4 (Nr. 317, dreifach reproduziert) mit Radiuszertifikat K4.2. Dür (Radius 6) wird zum Zertifikat mit 4,8·10⁶ Nebenklassen. |
| Lam–Kolesova–Thiel 1991 (4 Ebenen) | Basis K4, K5, die 20 einbettbaren Spezies in K6 | **ja, aus H4** | Jedes 8-MOLS enthält ein 4-MOLS, also folgen die Ebenen durch viermaliges Erweitern der 96 Vertreter (B5–B8). |
| Netzvervollständigung (Defizienz 1) | K4 | ja | Handlemma (klassisch, kurz) oder ebenfalls aus B8 |
| Bruck 1963 (Defizienz 2) | K5 (6-MOLS = Netze in Ebenen) | **ja, aus H4** | B6 statt Bruck |
| EW `maxMOLS9.5` (36 maximale 5-MOLS) | K6 | **ja, aus H4** | B5: Erweitern der 96 um eine Spalte, maximale fallen als „keine Fortsetzung“ an |
| EW `maxMOLS9.4` + 74 nicht maximale (96 Spezies) | K7 | **nein** | Das ist H4. Ersatz hieße, die EW-Aufzählung aller MOLS(9) zu wiederholen (vermutlich über alle Hauptklassen lateinischer Quadrate der Ordnung 9, Größenordnung 10¹⁰; C, Methode von EW im Original nicht nachgelesen). |
| Bush 1952 (`t = 3`) | T3 | **ja, schon in Lean** | `bush-excess` `theoremD` |
| Bespalov 2022 (`t = 8`) | T8 | ja | Handbeweis (Parität) |
| nauty/Traces | Klassen, `Aut(X)` für die Wurzel-Symmetrie | ja | Isomorphiezertifikate; Erzeuger von `Aut(X)` als Permutationen, im Kernel als Automorphismen geprüft |

**Minimal bleibt H4 stehen.** Verkleinern lässt sie sich nicht weiter, ohne eine EW-artige Aufzählung zu wiederholen. Eine Liste der 3-MOLS(9) wäre um Größenordnungen länger. H4 ist eine einzige, klar formulierte, endliche Aussage über eine Liste mit 96 Einträgen. EW haben sie doppelt gerechnet, und `96 = 74 + 22` stimmt mit unserer Zählung überein. Damit ruht der ganze Satz auf einer einzigen externen Rechnung.

Nebenbefund für den Plan: Mit H4 ist auch `t = 4` unabhängig von LKT. Das Projekt reproduziert dann Steinke/Dür in Lean, ohne sie vorauszusetzen.

## 4. Messpilot

### 4.1 Gegenstand

- **Kettenschritt K7.5 (Endschritt `t = 7`):** `PRS(10,6)_9` hat Überdeckungsradius ≤ 3.
- **Code:** Kern der Prüfmatrix mit den Spalten `(1, t, t², t³)`, `t ∈ GF(9)`, und `(0,0,0,1)` (Normkurve), also ein `[10,6,5]_9`-Code, monomial äquivalent zum Vertreter `t6c1d2b903cac`.
- **`GF(9)`:** `Z₃[i]`, `i² = −1`, als `ZMod 3 × ZMod 3`.

```lean
theorem prs_10_6_radius_le_three : ∀ x : Fin 10 → F9, ∃ c ∈ code 4, hammingDist x c ≤ 3
```

- **Beweis:**
  - `covering_of_check` ist generisch in Zeilenzahl `m`, Gewicht `w` und Zertifikatliste. Wer den Checker besteht, hat jedes Wort im Abstand ≤ `w` vom Code.
  - Dazu: Syndrom additiv; Fehlervektor als Summe von `Pi.single`, sein Träger hat höchstens `w` Stellen; Ziffernlemma für den Syndrom-Index.
  - Die Zahlarithmetik ist gegen `GF(9)` per `decide` geprüft (81 Fälle).
  - `cert6_ok : checkAll 4 3 0 cert6 = true` per `decide +kernel`.
  - Das Zertifikat `cert6` hat 6561 Einträge und wurde von `tools/gen_cert.py` erzeugt. Die Breitensuche zeigt dabei auch den Radius genau 3: Nach Gewicht 2 sind erst 2961 Syndrome erreicht.
- **Axiom-Gate:** `#print axioms` zeigt für `cert6_ok` nur `propext`, für die Sätze `propext`, `Classical.choice`, `Quot.sound`. `Lean.ofReduceBool` kommt nicht vor.

### 4.2 Messwerte

Rechner: Cloud-Container, 4 Threads Intel Xeon 2,1 GHz, 15 GiB, Lean v4.35.0, Mathlib v4.35.0. Speicher: Spitzen-RSS des Lean-Prozesses (inklusive Mathlib-Import ≈ 0,8 GiB).

| Messung | Einträge | Kernelzeit | Spitzen-RSS | Beleg |
|---|---|---|---|---|
| K7.5, bewiesener generischer Checker, eine Deklaration | 6 561 | **39 s** (Build `Prs106`); Build gesamt 54 s | **6,8 GiB** | Build-Log `lauf1` |
| dasselbe, Präfixe 729 / 2187 / 6561 in je einer Deklaration | | 3,9 / 17,2 / 62 s | bis 9,0 GiB | Mikromessung (Profiler) |
| K7.5, schneller Tabellen-Checker (gepackte Tabellen, nur `Nat`-Primitive), ohne Korrektheitsbeweis | 6 561 | **2,6 s** | 5,2 GiB | Mikromessung |
| K5.3 (`PRS(10,4)_9`, Radius ≤ 5), schneller Checker, **eine** Deklaration mit 59 049 Einträgen | 59 049 | Abbruch | **> 12 GiB, Speichermangel** | Mikromessung |
| K5.3, schneller Checker, 729 Sätze à 729 Einträge in 9 Dateien | **531 441** | **514 s** bzw. 438 s gesamt (zwei Läufe; ≈ 50 s je Datei, ≈ 0,8 ms je Eintrag inkl. Import) | **3,2 GiB** je Datei | `LAUFPROTOKOLL.md` Lauf 2 |
| Bitmengen-Operationen (`land`/`xor`/`lor` auf 20 000-Bit-Zahlen) | 64 Schritte à 4 Op. | 4,8 ms (≈ 20 µs je Op.) | – | Mikromessung |
| `Nat.log2` auf 20 000-Bit-Zahlen | 8 | 15 s | – | nicht beschleunigt, meiden |

Lehren:
1. **Der Speicher begrenzt, nicht die Zeit.** Der Kernel-Cache wächst je Deklaration mit der Schrittzahl. Grob 0,1–1 MB je Zertifikatseintrag; der genaue Wert hängt an der Checkerform. Abhilfe: Je Deklaration ≤ 10³–10⁴ Einträge, viele Sätze, Dateien parallel bauen. Damit bleibt der Speicher bei 3 GiB je Datei.
2. **Die Checkerform zählt Faktor 20:** Mathlib-Instanzen (`/`, `%`, `^` über `Monoid.npow`) und strukturelle Rekursion mit Zwischenlisten gegen gepackte Tabellen und direkte `Nat.add/mul/div/land/shiftRight`. Bewährt hat sich ein schneller Checker auf `Nat`-Primitiven plus ein einmaliger Korrektheitsbeweis, dass er die mathematische Definition berechnet. Seine Tabellen werden selbst per `decide` gegen die Definition geprüft.
3. Lange Listenliterale brauchen `maxRecDepth`. Bei großen Zertifikaten besser gepackte Blöcke (eine große Zahl je 729 Einträge).
4. Faule Akkumulatoren führen zu „deep recursion“ im Kernel. Checker so schreiben, dass jeder Schritt über `&&` sofort ausgewertet wird.

### 4.3 Hochrechnung auf die Radien

Zeiten für den schnellen Checker mit Korrektheitsbeweis (Stufe 2); der bewiesene generische Checker ist etwa 15- bis 20-mal langsamer.

| Schritt | Nebenklassen | geschätzt (Kernel, 4 Kerne) |
|---|---|---|
| K7.5 | 6 561 | 3 s (gemessen; generisch 39 s, fertig) |
| K6.4 linear (2 Codes) | 2 × 59 049 | ≈ 1–2 min |
| K5.3 | 531 441 | 8,6 min (gemessen) |
| K4.2 (`w = 6`, `m = 7`) | 4 782 969 | ≈ 80–100 min CPU, ≈ 25 min Wanduhr auf 4 Kernen |

### 4.4 Hochrechnung auf die Schichtschritte

**K7.1 (Stufe 2 → 3, `t = 7`).** Modell eines Suchbaum-Checkers:
- Die Zeilenmenge ist eine 20 000-Bit-Zahl `R`.
- Je Knoten liefert ein Hinweis aus dem Zertifikat die Spalte. Der Checker bildet `R ∧ Spaltenmaske` und vergleicht mit der Hinweisliste der Zweigzeilen (ein `lor` von Einzelbits, kein `log2`). Je Zweig zieht er die Konfliktmenge ab (`R ∧ ¬Konflikt(r)`).
- Das sind etwa 10–30 Bitmengen-Operationen je Knoten, bei ≈ 20 µs je Operation also 0,2–0,6 ms je Knoten. Mit Tabellenzugriff und Verwaltung schätze ich **0,3–1 ms**.
- Mit Wurzel-Symmetrie (1,32·10⁸ Knoten): **11–37 CPU-Stunden**, auf 4 Kernen 3–9 h.
- Ohne Symmetrie (≈ 5–8·10⁸ Knoten): **2–9 CPU-Tage**.
- Unsicherheit: Faktor 3–10. Ein echter DLX-Knoten im Kernel ist nicht gemessen; das ist der erste Messpunkt von Stufe 5.
- Je Deklaration ≤ ~10⁴ Knoten, also ≈ 10⁴–10⁵ Teilbaum-Sätze.
- **Tabellen** (Spaltenmasken 12 960 × 20 000 Bit ≈ 32 MB je Spezies, über 96 Spezies rund 3 GB) können nicht ins Repo. Sie werden beim Build erzeugt und im Kernel geprüft:
  - Für jede Zeile `r` und jedes ihrer 20 Muster `p` ist Bit `r` in `Maske[p]` gesetzt.
  - `Σ_p Maske[p] = 20·(2^N − 1)` als ganze Zahl. Daraus folgt, dass kein Bit zu viel gesetzt ist.
  - Das sind ≈ 4·10⁵ Bitoperationen, also ≈ 10 s je Spezies.
- Die Suchhinweise (≈ 1,3·10⁸ Knoten, je 2 Byte) erzeugt ein ungeprüfter nativer Löser beim Build. Sie beeinflussen nur die Laufzeit, nicht die Korrektheit.

**Kandidatenmengen.** Je Spezies sind 9⁶ = 531 441 Wörter der Länge 6 durchzuzählen. Bei etwa 15 Tabellenzugriffen je Wort sind das ≈ 10⁷ Operationen, also ≈ 2–3 min. Über alle 96 Spezies ≈ 4 h CPU. Mit einem DFS-Checker wie `cand2` deutlich weniger.

**K7.4 (erzwungen, 3,97·10⁷ Muster).** Der Weg über die Musterprüfung kostet ≈ 10⁸ Operationen, also ≈ 1 Tag. Besser:
- `U` = alle Kandidaten (Zählung);
- die Färbung über die Projektionsgruppen (je 8 Wörter, nur Propagation);
- das Ergebnis über Erzeugermatrix und 210 Determinanten als linear erkennen;
- ein Isomorphiezertifikat zum Vertreter.

Das sind ≈ 10⁶ Operationen.

**K6 (1,2·10⁷ Knoten), K4, K5:** zusammen < 10 CPU-Stunden, unkritisch.

## 5. Gesamturteil und Stufenplan

**Urteil (b): Lean-Kern mit der benannten Voraussetzung H4 ist machbar.**
- **(a)** ist ausgeschlossen, solange H4 nicht in Lean nachgerechnet werden kann. Das sehe ich nicht.
- **(c)** trifft nicht zu: Alle Schritte außer K7.1 sind nach dem Pilot klar im Rahmen. Bei K7.1 liegt die Hochrechnung bei Tagen, nicht Monaten.
- **Restrisiko:** Gelingt der Suchbaum-Checker für K7.1 nicht mit vertretbarem Speicher und vertretbarer Zeit, bleibt als Rückfall ein externer verifizierter LRAT-Checker (`cake_lpr`). Dann kommt eine zweite benannte Voraussetzung dazu: „die 96 bzw. 550 Wurzel-CNFs sind unerfüllbar“. Das Urteil bliebe (b), aber mit größerer Vertrauensbasis.

Aufwand in Agentenwochen (Claude-Code-Sitzungen mit Gegenlese), geschätzt (C):

| Stufe | Inhalt | Ergebnis | Aufwand | Rechenzeit |
|---|---|---|---|---|
| **1** | Projekt `mds-q9/` anlegen (§6). Definitionen (Code über `Fin 9`, MDS, OA Index 1, Äquivalenz, Schichten), Aussagedatei. R0, T2, `t ≥ 9`, T8 (Parität), T3 (Kopie `theoremD` mit SHA, Brücke OA → CA). | Satz: „E ⇐ kein `(11, 9^t, 12−t)` für `t = 4…7`“ | 2–3 | – |
| **2** | Radius-Checker: schneller Tabellen-Checker mit Korrektheitsbeweis (Pilot verallgemeinern). K7.5, K6.4 linear, K5.3, K4.2. | vier Radiussätze | 1–1,5 | < 2 h |
| **3** | Schichtschritt-Infrastruktur: Schichtlemma, Invarianz, Kandidaten-Checker, Suchbaum-Checker (Bitmengen) mit Beweis, Färbungs-Checker, Isomorphiezertifikate. Export-Pipeline (§6.2). Anwendung auf K4 und K5. | `t = 4`, `t = 5` bedingt auf die Basen 7-/6-MOLS | 3–4 | Stunden |
| **4** | B5–B8 aus H4 (Erweiterung der 96). K6 vollständig, K7.2–K7.4. | `t = 4, 5, 6` unter H4; `t = 7` ab Stufe 3 | 2 | < 1 Tag |
| **5a** | Erkundung K7.1: einen echten DLX-Teilbaum im Kernel messen; LP/Farkas für einige Spezies zu Ende rechnen (ohne Zeitgrenze); Entscheidung Symmetrie ja/nein. | Go/No-go für 5b | 0,5 | Stunden |
| **5b** | K7.1 vollständig (96 Spezies), mit Hinweis-Erzeugung beim Build. | `t = 7` unter H4 | 2–3 | 0,5–5 CPU-Tage |
| **6** | Zusammenbau, Axiom- und Sorry-Gates, Vergleich der Aussage, `formalization.yaml`, Palomar-Vorabprüfung; Gegenlese durch ein anderes Modell. | Einreichungsfähiges Projekt | 1 | – |

Summe ≈ 9–13 Agentenwochen. Kritischer Pfad: 1 → 3 → 5a → 5b. Stufe 2 kann parallel zu 1 laufen. Abbruchkriterium nach 5a: Kostet ein gemessener Teilbaum im Kernel mehr als 5 ms je Knoten oder mehr als 1 MB Cache je Knoten, wird K7.1 nicht im Kernel gebaut. Dann entscheidet Justus zwischen LRAT-Rückfall und Einreichung ohne `t = 7`.

## 6. Ablage in `combinatorics-lean`

Ab diesem Auftrag gilt: Der Lean-Teil liegt in `Justus42/combinatorics-lean`, dem Palomar-Einreichungsrepo, nicht in `covering-arrays-theory`. Das weicht von `RULES.md` §7 („Lean bleibt in `open-conjecture-targets`“) ab. Bei Gelegenheit sollte §7 angepasst werden; dieser PR ändert RULES nicht.

### 6.1 Ordnerstruktur

Nach den Konventionen des Repos: je Projekt ein eigenständiges Lake-Projekt, kein Projekt importiert ein anderes, je Projekt eigene Toolchain und Aussagedatei. `bush-excess/` bleibt unberührt.

```
combinatorics-lean/
├── bush-excess/                 # unverändert
├── mds-q9-pilot/                # dieser Auftrag (Messung); wird nach Stufe 2 in mds-q9/ aufgehen und gelöscht
└── mds-q9/                      # ab Stufe 1: MDS q = 9 (R4), eigener Registereintrag
    ├── lean-toolchain           # wie bush-excess: leanprover/lean4:v4.35.0 (Mathlib v4.35.0); Wechsel nur projektweit
    ├── lakefile.toml            # autoImplicit = false; Bibliotheken MdsQ9, Challenge, Solution, Additional, Checks
    ├── lake-manifest.json
    ├── Challenge.lean           # Aussage (nur Mathlib + Definitionen); H4 als Hypothese, Datenmodul der 96 Vertreter
    ├── Solution.lean  Checks.lean  Additional.lean
    ├── comparator.json  formalization.yaml  README.md
    ├── MdsQ9/
    │   ├── Defs.lean            # Code, Abstand, OA Index 1, Äquivalenz, Schichten
    │   ├── Reduction/           # R0, T2, T8, Kugelpackung, T3 (Kopie theoremD + Brücke)
    │   ├── Checker/             # generische Checker + Korrektheitsbeweise (Radius, Kandidaten, Suche, Färbung, Iso)
    │   ├── Chain/               # T4.lean … T7.lean, Basis (B5–B8)
    │   └── Cert/                # erzeugte Zertifikatsmodule (nur kleine eingecheckt, s. 6.3)
    ├── certs/
    │   ├── MANIFEST.json        # je Datei: Pfad, SHA-256, Quell-Repo + Commit, Erzeugerbefehl, SHA des Erzeugers
    │   └── *.txt.gz             # Rohdaten < 50 MB je Datei
    └── tools/
        ├── import_certs.py      # holt, prüft SHA, erzeugt .lean deterministisch
        ├── gen_*.py             # Erzeuger, die beim Build laufen (große Daten)
        └── bush-excess-source.sha256   # SHA der kopierten theoremD-Dateien
```

- Später folgen weitere R3/R4-Projekte als eigene Geschwisterordner, z. B. `r3-…/`, mit derselben Struktur.
- Die CI-Matrix in `.github/workflows/lean.yml` (heute `[bush-excess]`) bekommt `mds-q9` erst in dem PR, der das Projekt anlegt.
- Der Pilot ist dort bewusst nicht eingetragen: Er hat keine `comparator.json`. Die Quellregeln (`module`-Kopf, ≤ 10 000 Zeilen) erfüllt er. `native_decide` kommt nicht vor.

### 6.2 Weg der Zertifikate

Keine Handkopien. Der Weg hat drei Schritte:
1. **Export in `covering-arrays-theory`:**
   - `scripts/fernziel/lean_export/export.py <schritt>` erzeugt aus den Kettenprogrammen deterministische Rohdateien: Kandidatenlisten, Hinweise, Isomorphiezertifikate, Nebenklassenvertreter.
   - Dazu kommt `MANIFEST.json` mit SHA-256 je Datei, Quell-Commit (`git rev-parse HEAD`, Arbeitsbaum sauber), Erzeugerbefehl und SHA-256 des Erzeugers.
   - Export und Manifest werden in `covering-arrays-theory` committet. Bei Daten über 50 MB nur das Manifest, siehe 6.3.
2. **Import in `combinatorics-lean`:**
   - `tools/import_certs.py --repo Justus42/covering-arrays-theory --commit <SHA>` holt die Dateien zu genau diesem Commit (Raw-URL mit Commit-Hash, nicht mit Branchnamen).
   - Es prüft jede SHA-256 gegen das Manifest, erzeugt die `.lean`-Module deterministisch und schreibt `certs/MANIFEST.json` mit beiden Commits.
3. **CI:** Ein Schritt erzeugt die Module aus `certs/` neu und prüft Byte-Gleichheit. So kann niemand ein Zertifikatsmodul von Hand ändern. Vorbild ist der Schritt „Copied can-464 sources are unchanged“.

### 6.3 Große Zertifikate (GitHub: 100 MB je Datei hart, Warnung ab 50 MB)

| Größe | Weg | Folge für die Vertrauensbasis |
|---|---|---|
| < 50 MB | `.txt.gz` in `certs/`, `.lean` beim Build erzeugt oder eingecheckt | keine |
| 50 MB – einige GB (K7.1-Tabellen und -Hinweise, K4.2 mit 4,8·10⁶ Einträgen ≈ 40 MB roh) | **Erzeugung beim Build** durch einen deterministischen Erzeuger in `tools/`; im Repo nur Erzeuger, Eingabe (klein) und erwartete SHA-256 der Ausgabe | **keine**, solange der Kernel jedes erzeugte Datum prüft: Tabellen gegen die Definition, Hinweise nur als Suchsteuerung. Die SHA hält fest, welches Zertifikat geprüft wurde. |
| alternativ | Aufteilung in Teile < 50 MB (`split`) mit SHA je Teil, oder Release-Asset mit SHA | keine; Releases sind aber nicht Teil des Commits, für Palomar ungeeignet |
| **nicht** erlaubt | erzeugte Daten, die als **Voraussetzung** in die Aussage eingehen | Die 96 Vertreter von H4 stehen fest im Repo (klein, ≈ 50 KB), mit SHA und Herleitung aus den EW-Dateien. |

Zu prüfen bleibt, ob Palomars Prüfer beim Build Python-Erzeuger ausführen darf. Andernfalls erzeugt Lean selbst die Daten (`#eval` bzw. ein Elaborator) oder sie liegen in Teilen < 50 MB im Repo. Bei K7.1 (Hinweise ≈ 0,3 GB gepackt) wäre das unhandlich. Klären in Stufe 1.

Rechenzeit in der CI: Die Matrix-Jobs haben `timeout-minutes: 90` und GitHub-Runner 4 Kerne / 16 GB. K4.2 passt knapp, K7.1 passt nicht. K7.1 braucht einen eigenen Workflow, der in Teilen läuft (Sharding nach Spezies), oder einen Selbst-Runner. Klären in Stufe 5a.

### 6.4 Palomar

- **Palomar nimmt je Repo nur eine Einreichung gleichzeitig an.** `bush-excess` ist der laufende Eintrag (Vorabprüfung `palomar-preflight.yml` auf `bush-excess/comparator.json`). Ein Eintrag `mds-q9` kann erst eingereicht werden, wenn `bush-excess` abgeschlossen ist (angenommen oder zurückgezogen). Die Stufen 1–5 laufen davon unberührt; nur Stufe 6 (Einreichung) wartet.
- Die Aussage ist **bedingt** (H4 als Hypothese). Ob Palomar bedingte Aussagen mit eingebetteter Datenliste annimmt, ist vor Stufe 6 zu klären. Unbedingt (ohne H4) sind nur R0, T2, T3, T8, `t ≥ 9` und die Radiussätze. `t = 4, 5, 6` hängen im Plan ebenfalls an H4, sonst an LKT, Bruck und EW-5-MOLS (§3). Mögliche Alternative: die unbedingten Teile als eigenen Eintrag, den bedingten Hauptsatz unter `Additional`.
- Die Pflicht zur KI-Transparenz (`RULES.md` §8) gilt auch für `formalization.yaml`.

## 7. Offene Punkte

- K7.1: echter Kernel-Messpunkt für den Suchbaum-Checker (Stufe 5a); LP/Farkas ohne Zeitgrenze.
- B5–B8: Größe der Erweiterungsrechnungen ist geschätzt, nicht gemessen.
- Palomar: bedingte Aussagen, Erzeuger beim Build, Rechenzeit der Prüfung.
- `RULES.md` §7 (Lean-Ort) an die Entscheidung anpassen.
- Bespalovs bzw. Nr. 316s Paritätsargument im Wortlaut für `q = 9`, `n = 11` ausschreiben (Vorlage für T8).

## HANDOVER

```
branch: claude/lean-mds-q9-bauplan (covering-arrays-theory); claude/lean-mds-q9-pilot (combinatorics-lean, mds-q9-pilot/)
commit: siehe PRs
target: Lean-Bauplan nichtlineare MDS-Vermutung q = 9 (Stufe 0), Pilot K7.5
ergebnis: Urteil (b), eine Voraussetzung H4 (96 Spezies 4-MOLS(9), EW); Pilot PRS(10,6)_9 Radius <= 3 in Lean bewiesen
  (Kernel 39 s, 6,8 GiB, Axiome propext/choice/Quot.sound); t = 5-Radius (531 441 Nebenkl.) im Kernel 514 s, 3,2 GiB/Datei
live_record: keiner
run_log (letzte 3, unverändert): nicht geändert (Auftrag)
gate_status: verifiers SHA 3/3 OK, git diff origin/main -- verifiers/ leer; kein Array
files: neu docs/fernziel/LEAN_MDS_Q9_BAUPLAN_OPUS.md, scripts/fernziel/lean_mds_q9_bauplan/ (6 Dateien) /
  geaendert keine / geschuetzte Pfade: leer; combinatorics-lean: neu mds-q9-pilot/ (bush-excess, CI unverändert)
deviations: Pilot-Ordner mds-q9-pilot nicht in CI-Matrix (kein comparator); t = 5-Skalierung mit schnellem Checker
  ohne Korrektheitsbeweis (nur Messung, Dateien erzeugt, nicht eingecheckt); LP-Test nach 900 s abgebrochen;
  RULES §7 (Lean-Ort) nicht angepasst; Budget ca. 3 h Wanduhr, davon ca. 1 h Rechnung
unverified: Hochrechnung K7.1 (0,5-5 CPU-Tage, Faktor 3-10, C); Größe B5-B8 (C); T8-Paritätsbeweis nicht
  ausgeschrieben (Vorlage Nr. 316, B); Aufwandsschätzungen in Agentenwochen (C); EW-Aufwand für Ersatz von H4 (C)
repro: cd combinatorics-lean/mds-q9-pilot && lake exe cache get && lake build   (build.txt SHA in LAUFPROTOKOLL.md)
decision_question: (1) H4 als einzige Voraussetzung akzeptieren? (2) Stufe 1 + 2 jetzt beauftragen (3-4,5 Agentenwochen,
  Vorhersage: Satz "E <= t = 4..7" und vier Radiussätze); (3) Stufe 5a vor 3 vorziehen, um K7.1 früh zu entscheiden?
```
