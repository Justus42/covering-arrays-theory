# Auftrag (ChatGPT): Ordnung auf der Diagonale `t = q` bei kleinem Überschuss

**Ziel (eines):** `Δ(q, q+2, q) = ω(q^{q−2})`. Gleichwertig: Für jede feste Konstante `K` gibt es für hinreichend großes `q` kein Array mit `d ≤ K q^{q−2}`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in `docs/fernziel/R3_TQ_KOPPLUNG_CHATGPT.md`.

Lesebasis:
- `R3_TQ_UNTEN_CHATGPT.md`, vollständig
- `R3_TQ_KOPPLUNG_CHATGPT.md`, vollständig
- `R3_TQ_KOPPLUNG_ABNAHME_CLAUDE.md`
- `IDEEN_R3R4_FERN.md` §4.2 (Satz H)

Keine Literaturrecherche, keine Repo-Änderung. Ein paralleler Auftrag behandelt die Konstante über 2; nicht darauf warten, nicht darauf verweisen.

**Präzise Fassung.** Es genügt jede der beiden Aussagen, jeweils für alle echten Arrays mit `d ≤ K q^{q−2}` und `K` fest:
- (i) es gibt ein `L = o(q)` mit `R_L = o(q^q)`;
- (ii) die Zahl `s` der schweren Orientierungen ist `o(q²)`.

Mit der Schwanzungleichung (S) bzw. mit (5) folgt daraus das Ziel. Bekannt ist (6): Unter dieser Annahme gilt `s ≥ (1/K − o(1)) q²`, der gesamte Überschuss liegt auf schweren Flächen, und in jeder Orientierung ist `r_p ≤ d`.

**Was ein Beweis benutzen muss.**
- **Die Kleinheit von `d`.** Der Paritätszeuge (K2) hat alle Strukturmerkmale, nur ein großes `d`. Eine universelle Fassung ist dadurch widerlegt.
- **Alle Orientierungen mit `E = 0`.** Nach Satz H reicht eine Orientierungsmenge mit chromatischer Zahl `≤ q + 1` nicht (`C_lin`).
- **Ganzzahligkeit.** Fraktionale Relaxierungen enden bei B2.

**Teilfragen.**
1. **Hauptziel:** Beweise (i) oder (ii).
2. **Falls 1 nicht gelingt:** Beweise das Ziel für Arrays, deren Mehrfachflächen alle volle Permutationsmuster sind, mit kleinem `d`. Das ist die Fassung von Zwischenziel (b), die der Paritätszeuge nicht widerlegt.
3. **Falls beides nicht gelingt:** Beschreibe einen expliziten Kandidaten für die Struktur eines hypothetischen Arrays mit `d = O(q^{q−2})`, das (6) erfüllt, oder begründe, warum es keinen geben kann.

**Lieferung.** Eine Markdown-Datei `R3_TQ_ORDNUNG_CHATGPT.md`. Jede Aussage bekommt einen Status: Beweis, Skizze oder Vermutung. Prüfe jede Ungleichung an `C_lin`, am Paritätszeugen und an den Messwerten aus der Abnahme. Am Ende ein Satz: Welche Teilfrage ist beantwortet?

**Abbruchregel.** Ein Durchgang. Steht nach Teilfrage 2 kein Beweis, liefere Teilfrage 3 und höre auf.
