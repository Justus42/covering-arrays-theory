# Auftrag (ChatGPT, mit Code): HALL-TEST — `H` an echten Arrays messen und die Lift-Konstruktion färben

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/moonshots`): dein Bericht `docs/fernziel/R3_TQ_HALL_TRANSPORT_CHATGPT.md` (H0, H1, Lift §4.3, Farbbedingung §5), deine F4-A-Rechnung `docs/fernziel/R3_TQ_F4A_CHATGPT.md` (Zeugen `q = 3`), deine Messung `docs/fernziel/R3_TQ_LEMMA_E_MESSUNG_CHATGPT.md` (Code). Arrays: ca-tools `0030f9b`, `table/arrays` (nur lesen).

**Hintergrund.** H1 (`V ≤ H + 5E`) verlangt im billigen Fenster einen Hall-Defekt `H ≥ (1 − o(1))qB`. Eine einzelne Projektion kann viel Defekt tragen (Lift). Offen ist, ob alle Projektionen eines gemeinsamen billigen Arrays das **gleichzeitig** können. Fable hat H0/H1/Lift inzwischen bestätigt und zeigt mit Lemma H2, dass `H` bei wenigen Kirschen fast maximal ist (Hall-Route als Hebel geschlossen). Diese Rechnung prüft H2 mit Code und liefert die Prüfsteine.

**Ziel (eines):** Zwei endliche Prüfsteine für die simultane Realisierbarkeit liefern.

## Teilfragen, in dieser Reihenfolge

1. **H-Messung:** `H`, `V`, `E`, `H/(qE)`, `V/(qE)` und die Ungleichung H1 an: Dreibein (`q = 4`, lokal, als Kontrolle von §4.1), den beiden F4-A-Zeugen (`q = 3`, `N = 33`), `CA(340; 4, 6, 4)`, `CA(4250; 5, 7, 5)`. Zusätzlich je Projektion `A_i` den Hall-Defekt getrennt ausgeben. **Neu (Fable, `claude/R3_TQ_M1_HALL_FABLE.md` §2):** an denselben Objekten die Kirschenzahl `K = Σ_p Σ_i binom(deg_p(i), 2)`, die Zahl `T` gleichzeitig löschbarer Zeilen und die Behauptungen von Lemma H2 prüfen: `H = qE − T`, `K/m* ≤ T ≤ K`, `3·Σ_Q e_Q = qE`; dazu die K2-Kontrolle (`H = 0`, `V/E = 2q/(q+2)`). Abweichung = Befund, nicht reparieren.
2. **Farbtest `q = 3`:** Für `q = 3` hat die Lift-Menge `|A| = 33`. Sind die Projektionen `π_{−i}` der F4-A-Zeugen (nach Koordinaten- und Symbolpermutation) Lift-Mengen? Wenn nicht: welche Hall-Defekte tragen sie?
3. **Farbtest `q = 4` (exakt):** Gibt es ein lochfreies `S ⊆ [4]⁶` mit `π_{−i}(S) = A_lift` für ein `i` und `|S| ≤ N₀`? Zuerst `N₀ = |A_lift| = 288` (dann ist `S` in Richtung `i` geradeneinfach), dann, falls UNSAT, das kleinste `N₀ ≤ 328`, für das es eine Lösung gibt, oder „nicht entschieden“. **Gate:** das Modell mit einer bekannten Lösung prüfen (z. B. `π_{−i}` des `CA(340)` als Vorgabe muss SAT sein).

**Abbruchregel:** Ein Durchgang; höchstens 15 Minuten Rechenzeit je Fall; Zeitlimit = „nicht entschieden“, kein Befund. Keine weiteren `q`. **Form:** Deutsch; Tabellen; Status je Aussage (Messung / Beweis / rechnergestützt); endliche Rechnungen nicht verallgemeinern; Code und unveränderte Rohausgabe beilegen.
