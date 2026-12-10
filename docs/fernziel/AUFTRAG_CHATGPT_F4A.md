# Auftrag (ChatGPT, mit Code): F4-A — Kern und Belegung bei `q = 3` exakt

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): `docs/fernziel/claude/R3_TQ_KERN_BELEGUNG_FABLE.md` (§1 Lemma Bel, §2 Lemma W, Korollar W2, Lemma N, **§3 F4-A: Modell und Gate wörtlich übernehmen**), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_KERN_BELEGUNG_CHATGPT.md` (§2 zum bedingten Profil `q = 3`). Array: ca-tools (`chrispbsmolen/ca-tools`, Stand `0030f9b`, `table/arrays`, nur lesen), das `CA(33; 3, 5, 3)`.

**Hintergrund.** Im starren Bereich (R) gilt Lemma Z genau dann, wenn `n₀ = ω(q^{q+1})` (Lemma N, B). Nach Korollar W1 ist `q = 3` (`m = 2`) der einzige kleine Fall, in dem ein F3-Kern eine Belegung in (R) tragen kann. Korollar W2 sagt bei `N = 33` ein starres Profil voraus (`H′ = 6`, 60 Kreuzwürfel, `n₀ = 0`). F4-A prüft erstmals, ob Kern und Belegung ohne Aufpreis verträglich sind.

**Ziel (eines):** Für `q = 3` in `[3]⁵` entscheiden, ob die Klasse aus Fable §3 bei `N = 33` nichtleer ist, und wie sie aussieht.

## Teilfragen, in dieser Reihenfolge

1. **Gate** (prüft das Modell, nicht den Löser), wie in Fable §3: `N ≤ 32` UNSAT; Positivkontrolle des lokalen Würfels `{(0,0,1),(0,1,0),(1,0,2),(2,2,0)}`; Negativkontrolle (Fläche mit drei Punkten scheitert). Scheitert das Gate, angeben woran, und nicht weiterrechnen.
2. **`N = 33`:** (a) nichtleer? Jeden Zeugen am Profil von W2 prüfen (`H′ = 6` je Orientierung, 60 Kreuzwürfel, alle `τ = 0`, `o = 2`, `n₀ = 0`, `n₁ = 90`, `n₂ = 120`; Kern je `i` erfüllt (Q1)/(Q2)). (b) Liegt das ca-tools-`CA(33; 3, 5, 3)` in der Klasse? Wenn nicht: welche Bedingung verletzt es (Gerade doppelt, Fläche mit 3 Punkten, Zellregel)? Hinweis: `CAN(3,5,3)` ist nach ca-tools 33; das ist nur ein Vergleichswert, keine Annahme.
3. **`N = 34, 35`:** gibt es Mitglieder mit `n₀ > 0`? Wenn ja, einen Zeugen und sein Profil (`n₀, n₁, n₂`, `H′`); wenn das schnell geht, auch die Zahl der Zeugen bis auf Symmetrie.

**Abbruchregel:** Ein Durchgang; je Fall höchstens 15 Minuten Rechenzeit; ein Zeitlimit ist „nicht entschieden“, kein Befund. Keine weiteren `q`, kein F4-B. **Form:** Deutsch; Tabelle je `N` (Status, Zeuge, Profil); Zeugen als Wortlisten; Status je Aussage; endliche Rechnungen nicht als allgemeine Aussagen ausgeben; Code und unveränderte Rohausgabe beilegen.
