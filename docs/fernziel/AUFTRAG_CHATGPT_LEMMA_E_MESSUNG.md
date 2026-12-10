# Auftrag (ChatGPT, mit Code): LEMMA-E-MESSUNG — wie weit sind echte Arrays von der robusten Klasse entfernt?

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): `docs/fernziel/claude/R3_TQ_N0_MECHANISMUS_FABLE.md` (Lemma E, Satz L), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_N0_MECHANISMUS_CHATGPT.md` (Definitionen `D`, `λ`, `s`, `n_j`, Prüfcode), `docs/fernziel/claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` §0 (Klasse `𝔓^rob`). Arrays: ca-tools (`chrispbsmolen/ca-tools`, Stand `0030f9b`, `table/arrays`, nur lesen): das beste `CA(N; 4, 6, 4)` und, falls vorhanden und ohne großen Aufwand, das beste `CA(N; 5, 7, 5)`.

**Hintergrund.** Satz L (B) schließt den starren Bereich (R) für `q ≥ 4` aus. Lemma E gilt in der ganzen robusten Klasse (jede Fläche Singleton oder Teilpermutation, jede leere Gitterzelle einer schweren Fläche hat Typ `≤ 2`). Offen sind (a) schwere Flächen mit `3(m_F − 1) ≤ q − 1` und (b) Arrays außerhalb der robusten Klasse. Bevor Fable den Bereich (a) angreift, brauchen wir Messwerte an echten Arrays.

**Ziel (eines):** Für die genannten Arrays messen, welche Hypothesen der robusten Klasse sie erfüllen oder verletzen, und die Größen aus Lemma E dort zählen, wo sie definiert sind.

## Teilfragen, in dieser Reihenfolge

1. **Tabellenwert prüfen:** Welche Zeilenzahl hat das beste `CA(·; 4, 6, 4)` am Stand `0030f9b`? (Zuletzt 328; nicht als Schwelle annehmen, sondern ablesen.) Gültigkeit als `CA` kurz selbst prüfen; doppelte Zeilen melden.
2. **Hypothesen messen:** Zahl der Geraden mit `≥ 2` Punkten; Verteilung der Flächengrößen `m_F` (und wie viele schwere Flächen keine Teilpermutationen sind); Verteilung der Typen leerer Punkte (`t = 0, 1, 2, ≥ 3`) und speziell der leeren Gitterzellen schwerer Teilpermutationsflächen mit Typ `≥ 3`. Wie viele Flächen erfüllen (R), wie viele liegen darunter?
3. **Lemma-E-Größen:** Auf dem Teil, wo die Definitionen greifen (belegte Geraden mit genau einem Punkt, leere Geraden; nur Teilpermutationsflächen als „schwer“), `D`, `λ`, `s`, `n₀`, `n₁` und die drei Summen `A`, `B₀`, `C` aus deiner Gegenlese zählen; dazu die Verteilung von `D` auf belegten und leeren Geraden. Wo eine Hypothese verletzt ist, nicht reparieren, sondern ausweisen, welcher Term dadurch unbestimmt wird.

**Abbruchregel:** Ein Durchgang; je Array höchstens 15 Minuten Rechenzeit. Keine Suche, keine Optimierung, keine neuen Sätze. **Form:** Deutsch; Tabellen je Array; Status je Aussage (Messung / Beweis); endliche Messungen nicht als allgemeine Aussagen ausgeben; Code und unveränderte Rohausgabe beilegen.
