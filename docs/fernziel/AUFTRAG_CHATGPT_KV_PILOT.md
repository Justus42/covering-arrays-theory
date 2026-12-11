# Auftrag (ChatGPT, mit Code): KV-PILOT — Gate an echten Arrays und periodisches Gegenmodell zu KV-H

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/synthese-kv`): dein Bericht `docs/fernziel/R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md` (KV1, KV-H, KV-A, §4 Pilot), `docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §3–§4, Messcode aus `docs/fernziel/R3_TQ_GEGENLESE_MK_KAPAZITAET_CHATGPT.md` §7 (Eingaben der echten Arrays). Arrays: ca-tools `0030f9b`, nur lesen.

**Hintergrund.** KV-H (kurze Arrays mit `s ≤ C₀ b/q²` haben `o(qb)` Löcher) würde Lemma Z schließen. Fable liest KV1/KV-A parallel gegen und greift KV-H theoretisch an. Hier geht es nur um Rechnen: ein Gate und den Versuch eines Gegenmodells.

**Ziel (eines):** Entscheiden, ob es periodische kurze Arrays mit `s = O(b/q²)` und `Ω(qb)` Löchern gibt (dann ist KV-H als Hebel verworfen), oder Evidenz, dass es sie im Pilotmodell nicht gibt.

## Teilfragen, in dieser Reihenfolge

1. **Gate (prüft KV1, nicht den Löser):** An `CA(340; 4, 6, 4)` und `CA(4250; 5, 7, 5)` für jedes `i` und jede Farbe `a`: `s_a`, `h_a`, `|P_i|`, `r_a`, und die Ungleichungen aus KV1 (`|P| ≥ B − d − 2qδ`, `h_a ≥ (q−1)b − (2q+1)d − s_a`) sowie für zwei Farbpaare die Lochschnittmengen. Positivkontrolle: Hamming-Code der Länge `q+1` über `F_q` (`q = 3, 4, 5`) als kurzes Array mit `s = 0`, `h = 0`.
2. **Periodischer Pilot:** wie in deinem Bericht §4 — Rang-4-Quotienten `Λ: F_q^k → F_q⁴` mit paarweise unabhängigen Spalten, `W ⊆ F_q⁴` mit `|W| = q² + δ`, `δ` klein, jede Nebenklasse jedes von zwei Spalten erzeugten 2-Raums getroffen. Für `q = 3, 4, 5, 7` (bei 7 nur, wenn schnell): kleinstes `δ`, und bei festem kleinen `δ` die größte Zahl unbedeckter Quotientenpunkte. Gesucht: Ω(q³) unbedeckte Quotientenpunkte bei `δ = O(1)`, oder ein Hinweis, warum das im Modell nicht geht.
3. **Kurze Deutung** (zwei Sätze): Was folgt für KV-H als Hebel?

**Abbruchregel:** Ein Durchgang; je Fall höchstens 15 Minuten Rechenzeit; Zeitlimit = „nicht entschieden“. Keine Suche in `q+2` Spalten, keine Konstantenjagd. **Form:** Deutsch; Tabellen; Status je Aussage (Messung / Beweis / rechnergestützt); endliche Rechnungen nicht verallgemeinern; Code und unveränderte Rohausgabe beilegen.
