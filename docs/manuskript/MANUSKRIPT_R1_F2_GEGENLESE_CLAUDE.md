# Zusammensetzung und Gegenlese Manuskript R1 F2 (`docs/manuskript/MANUSKRIPT_R1_F2_GEGENLESE_CLAUDE.md`)

**Stand:** 07.12.2026, Claude (Opus). Auftrag [`AUFTRAG_MANUSKRIPT_R1_F2.md`](../fernziel/auftraege/AUFTRAG_MANUSKRIPT_R1_F2.md), Lieferungen ChatGPT Pakete A, B, C (je mit Lesebestätigung der Quellen am Commit `37b67ee`). `pdflatex` zweimal: 23 Seiten (vorher 11), 0 Fehler, 0 undefinierte Referenzen, 0 Overfull-Boxen.

| Paket | Urteil | Prüfung |
|---|---|---|
| A (Redaktion, E4, E9, E10) | angenommen, eine Stelle umformuliert | Diff sauber angewandt (`git apply --recount`). Gardiners Ungleichung `(q+1−h)1_ungerade ≤ (4q−2)C(h,3) + q(2h−h²)` nachgerechnet (`h = 0…3` Gleichheit, `h ≥ 4`: rechte Seite `≥ 8(q−1)`). Reinheitsargument im „Scope“ Schritt für Schritt geprüft, trägt. **Umformuliert:** die Begründung „schnittweise Kopplung verliert nur `O(q^{3/2})`“ war mit Wortmassen nicht sauber; jetzt als Voruntersuchung zitiert. Schwelle „ab 65“ gegen `data/r1_untergrenzen.csv` geprüft (07.12.). |
| B (Satz C ab `τ ≥ 100`, Anhang) | angenommen | Alle rationalen Schranken exakt nachgerechnet (Boxen, Zielpunkt, Steigungen `7/3`, `55319/4783`, `178/27`, `366/43`, Kopplung `107/400`); Boxen für `a_i` zusätzlich an allen ungeraden `q` bis 400001; endlicher Teil deckt sich mit der dritten Prüfung vom 07.12. (`pruefung_claude.py`). Anhangstabelle = Bericht §3. |
| C (LIN-2D, U5/U5′) | angenommen | LIN-2D: Lift-Bedingungen, Injektivität der vier Projektionen, Dimensionsargument, `|T| = q² + qs − s` geprüft; Werte `q = 9, 25`: 216, 3000. U5: Graph, Spektrum über Kegelschnitt-Sekanten (`2ν + τ = q + 1`, `τ ≤ 2` in ungerader Charakteristik, Gleichheit bei `[0:1:0]`), Spektralschranke, Faserzählung geprüft. U5′: Farbbudgets, Polynom-Methode, Nullstellenzählung `≤ ℓq + q + 1`, Konstante `6^{−4/3}` geprüft. |

**Von Claude ergänzt:** Prioritätssatz zu Lemma 1 in der Einleitung (CKRS-Schnitt, Gardiners Außenpunktparität, eigener Beitrag: Schnitt mit Überschuss und Kopplung); Satz D in Lean ohne Annahme (oct #72, #73, Läufe 36, 38) im Abschnitt Formalisierung; Lean-Commit auf `main` nach #73 festgelegt; Gardiner mit Zenodo-DOI; Bai (Kor. 5.3) und IRSI-Notiz (Kor. 2, Webseite am 07.12. gelesen) als verwandte Obergrenzen `Δ_q ≤ q(q²−1)/2`.

**Offen:** Zenodo-DOI und endgültiger Daten-Commit (`% TODO`); Seitenzahl 23 statt geplanter 10–12 (Paket B und C sind ausführlich gesetzt; bei Zeitschrift kürzen oder in Anhang verschieben).
