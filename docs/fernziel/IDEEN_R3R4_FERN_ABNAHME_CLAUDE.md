# Abnahme: IDEEN-FERN (P5), PR #251, mit Nachtrag

- **Lieferung:** [`IDEEN_R3R4_FERN.md`](IDEEN_R3R4_FERN.md) (Claude Code, Commits `ff1204a`, `572ba9d`), unverändert übernommen. Auftrag: [`AUFTRAG_IDEEN_R3R4_FERN.md`](auftraege/AUFTRAG_IDEEN_R3R4_FERN.md).
- **Prüfer:** Claude (Orchestrator). Autor ist eine andere Sitzung derselben Modellfamilie. Nachvollzogene Beweise heißen hier **C+** (gelesen, kein fremdes Modell).
- **Prüfrechnung, eigener Code:** [`r3r4_abnahme_251.py`](../../scripts/fernziel/ideen/r3r4_abnahme_251.py), Ausgabe [`ideen/r3r4_abnahme_251.txt`](ideen/r3r4_abnahme_251.txt) (unter 1 s).

## Urteil

Angenommen. Der Bericht ist ehrlich und vollständig: Keine der drei Zielfragen (Z1 `t = q`, Z2 Lücke, Z3 alle Alphabete) ist beantwortet. Er liefert ein benanntes Hindernis, zwei Strukturaussagen und mehrere sauber begründete Verwerfungen. Die Budgetüberschreitung bei `FERN-AGL` (75 CPU-Minuten statt 30) ist begründet und folgenlos.

| Teil | Bericht | Prüfung Claude | Status |
|---|---|---|---|
| Satz G1 (Konjugationsdefekt) | C | Beweis Zeile für Zeile nachvollzogen (Injektivität von `σ`, `τ`; eindeutige Darstellungen nur diagonal oder außerhalb `P' ∪ P''`) | C+ |
| Satz G2 (Quadratwurzeln) | C | identisch mit `R3_GRUPPEN_AUSSCHLUSS.md` (B für ungerade Ordnung) | wie dort |
| Satz G3 (abelsche Untergruppe vom Index 2 gibt ≤ `q²/2`) | C | Beweis nachvollzogen (`ψ` Homomorphismus, Nebenklassen von `Im ψ` ganz in `X` oder `Y`, Zählung `N_P`). Rechnung: Diedergruppen `D_3 … D_7`, kleinstes `q` exakt, `2|G| ≤ q_min²` in 5/5 | C+ |
| Satz H1 (robuste Kette) | C | Gerüst gelesen, nicht jede Ungleichung geprüft | C |
| Satz H2, H3, H4 (`C_lin`, Kalibrierung) | C | H2 elementar; H3 nachgerechnet für `q = 3, 5`: `|A| = q^{n−2}`, `E = (q−1)q^{q−1}`, leere Flächen nur in der Orientierung der Doppelspalte; H4 (1) folgt durch Einsetzen | C+ |
| Elliptische Tensor-Codes ≥ 3,47 | Rechnung | nicht wiederholt; die eigene RS-Kontrolle des Berichts trifft die Formel 4/4 | angenommen |
| `AGL(1,s)`: `q_min` = 4, 5, 7, 11 | exakt | `s = 3, 4, 5` mit eigenem Code bestätigt (4, 5, 7); `s = 7` nicht wiederholt | angenommen |
| Satz F | C | gibt nur die triviale Schranke `q² − q + 1` | ohne Wert |

## Einordnung

1. **Rang-Klasse bei `t ≥ q`: auch über Kurven nichts.** Elliptische Codes liegen ab `n = 7` bei mindestens 3,47 und damit über RS und über dem besten Rang-Array. Zusammen mit K4 und RS ist die Klasse ausgereizt.
2. **Satz H ist der wertvollste Teil.** Er beziffert genau, was jedem Beweis von Z1 fehlt: Jede leere Fläche muss mit `c/(q−1)` Punkten bewertet werden statt mit `O(1/q²)`. Der Zeuge `C_lin` ist ganzzahlig und linear. Außerdem muss jedes Argument einen Orientierungsgraphen mit chromatischer Zahl `≥ q + 2` benutzen (H2). Das ist das bisher genaueste Hindernis für die Untergrenze und gehört in jedes spätere Manuskript als Methodengrenze.
3. **Messung an realen Arrays.** Die besten Tabellen-Arrays auf der Diagonale haben keine vollen Geraden und kaum Löcher. Gerade sie liegen bei kleinem `q` weit unter der Rang-Klasse: Mein Tabellenabgleich ergibt Überschüsse von 1,1 bis 1,8 `q^{t−1}` bei `(4,6,3)`, `(4,6,4)`, `(5,7,4)`, `(5,7,5)`, gegen etwa 3,4 für die besten Rang-Arrays. Untergrenzen über volle Geraden (K4) greifen für beliebige Arrays nicht.
4. **Gruppenfärbungen:** G3 schließt alle Gruppen mit abelscher Untergruppe vom Index 2 aus, G2 alle ungerader Ordnung. Übrig bleiben Gruppen gerader Ordnung ohne solche Untergruppe, etwa `SL(2,p)` und `PSL(2,p)`. Asymptotisch zählt aber nur, ob `p(q) ≥ q² − 3q` möglich ist. Die besten Gruppen liegen bei etwa `q²/2`. Das entscheidet der ChatGPT-Auftrag [`AUFTRAG_R3_POLYCHROM_OBEN.md`](auftraege/AUFTRAG_R3_POLYCHROM_OBEN.md), nicht eine größere Gruppensuche.

## Entscheidung zur Frage des Berichts

„Exakte Suche in `SL(2,p)`, `PSL(2,p)` oder zuerst Gegenlese G/H?“ **Beides zurückstellen.**

- Die Gruppensuche ruht bis zur ChatGPT-Lieferung zu `p(q)`. Zeigt diese `p(q) ≤ q² − 3q`, ist der Färbungsweg für die asymptotische Konstante zu, und eine Gruppensuche lohnt nur noch für feste kleine `q`.
- Eine Gegenlese von H durch ein fremdes Modell lohnt erst, wenn ein Manuskript zu R3 ansteht.
- Idee 7 (K4-Schärfe) ist verworfen: Sie erklärt nur die Rang-Klasse.

## HANDOVER

```
HANDOVER
run: ABNAHME-251 (08.12.2026)
branch: claude/abnahme-251-1208 (enthält PR #251 und main @ 7a7cf39)
result: P5 angenommen; Sätze G1, G3, H2–H4 C+; G2 = R3_GRUPPEN_AUSSCHLUSS; H1 C; keine Zielfrage beantwortet
evidence: eigene Rechnung AGL(1,3/4/5) q_min = 4/5/7, Dieder D_3…D_7 (G3), C_lin q = 3, 5 (H3); Beweise gelesen
verified: verifiers/ unverändert (sha256sum -c 3/3, git diff main leer)
unverified: H1 im Detail; elliptische Zahlen und AGL(1,7) nicht wiederholt
deviations: Konflikte RUN_LOG/ANSAETZE/STATUS beim Merge von main gelöst (beide Seiten erhalten, IDEEN-FERN-Zeile neu)
next: ChatGPT-Lieferung R3_POLYCHROM_OBEN abnehmen
```
