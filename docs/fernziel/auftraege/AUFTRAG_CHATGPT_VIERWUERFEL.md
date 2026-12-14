# Auftrag (ChatGPT, mit Code): VIERWÜRFEL — gibt es eine lokale Hürde für Teilpermutations-Arrays (`𝔓_k`) in `[q]⁴`?

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `main`): `docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md` §2–§3 (Dreibein, Kandidat `𝔓_k`), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md` §3–§4, `docs/fernziel/R3_TQ_DUAL_FASTVOLL_ABNAHME_CLAUDE.md` (Bruchstelle `δL ≥ 1`).

**Hintergrund.** Lemma Z ist für volle und fast volle Flächen bewiesen. Offen bleibt der Fall, in dem schwere Flächen Teilpermutationen mit `m ≤ q/2` sind: Im 3-Würfel kostet die Kopplung dort nichts (Dreibein). Frage ist, ob schon ein **4-dimensionaler Ausschnitt** eines Arrays solche Strukturen ausschließt oder stark einschränkt.

**Ziel (eines):** Für kleine `q` exakt bestimmen, welche Mengen `S ⊆ [q]⁴` die lokalen Bedingungen unten erfüllen, und wie viel schwere Struktur sie tragen können.

## Modell (lokale notwendige Bedingungen eines `𝔓_k`-Arrays in einem 4-Ausschnitt)

- **(L1)** `S` trifft jede 2-Fläche des Ausschnitts (zwei der vier Koordinaten fest), d. h. `S` ist ein `CA(|S|; 2, 4, q)`.
- **(L2)** Keine zwei Punkte unterscheiden sich in genau einer Koordinate (keine Gerade doppelt belegt). Daraus folgt: jede Fläche mit `≥ 2` Punkten ist eine Teilpermutation.
- **(L3)** Alle Flächen mit `≥ 2` Punkten haben dieselbe Größe `m` (`2 ≤ m ≤ q`).
- **(L4)** Jede leere Gitterzelle einer solchen Fläche hat im Ausschnitt genau Typ 2 (die beiden anderen Richtungsgeraden durch sie sind leer).

Prüfe zuerst kurz, dass (L1)–(L4) aus den `𝔓_k`-Bedingungen folgen (globaler Typ ≥ lokaler Typ). Keine weiteren Bedingungen erfinden; insbesondere das Dreibein nicht per Annahme ausschließen.

## Teilfragen, in dieser Reihenfolge

1. **Positivkontrolle:** Dots 19-Zeilen-Menge (`q = 4`) — `0033 0121 0130 0211 0302 1001 1010 1122 1233 1323 2021 2113 2200 2232 2310 3012 3103 3220 3331` — auf (L1)–(L4) prüfen (L3, L4 können scheitern; dann angeben woran).
2. **Exakte Suche** (SAT oder CP-SAT, frei wählbar) für `q = 4, 5, 6` und `2 ≤ m ≤ ⌊q/2⌋`: größtes und kleinstes `|S|` unter (L1)–(L4); größte Zahl schwerer Flächen je Orientierung; größte mittlere Zahl schwerer Flächen je Punkt. Bei `q = 6` Zeitgrenze je Fall angeben.
3. **Deutung in zwei Sätzen:** Gibt es eine lokale Hürde (z. B. „jeder Punkt in höchstens `x` schweren Flächen“), oder ist der Ausschnitt mit dichter schwerer Struktur verträglich?

**Abbruchregel:** Ein Durchgang; Teilfrage 2 je Fall höchstens 10 Minuten Rechenzeit; `q = 7` nicht. **Form:** Deutsch, Tabelle je `(q, m)`, Zeugen als Wortlisten, Code und unveränderte Rohausgabe beilegen.
