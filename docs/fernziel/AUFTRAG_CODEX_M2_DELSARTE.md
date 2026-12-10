# Auftrag (Codex / Astra 6.2): Moonshot M2, Gate — steckt Lemma Δ in der Delsarte-Ebene, und trennt eine bedingte Momentenbedingung?

Arbeite lesend in `Justus42/covering-arrays-theory` (Branch `main`; Commit nennen). Rechnen in einem eigenen Arbeitsordner ist erlaubt; **keine Repo-Änderung**, Ergebnis als eine Markdown-Datei mit Code und unveränderter Rohausgabe.

**Lesebasis:** `docs/fernziel/R3_TQ_BESTANDSAUFNAHME_CHATGPT.md` §3 (M2), `docs/fernziel/claude/R3_TQ_KERN_BELEGUNG_FABLE.md` (Lemma Δ) mit Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_KERN_BELEGUNG_CHATGPT.md` §4–§5 (Herleitung, Prüfcode, zwei Arrays), `docs/THEOREMS.md` §4 (M3, M3+, Satz O, Satz U), `docs/fernziel/R3_TQ_SPEKTRAL_KORANG_ABNAHME_CLAUDE.md`. Arrays: ca-tools (`chrispbsmolen/ca-tools`, Stand `0030f9b`, `table/arrays`), nur lesen.

**Hintergrund.** Die Bestandsaufnahme schlägt als Moonshot M2 eine bedingte Spektral- oder Momentenschranke vor, die bei `d ≤ CB/q²` einen Widerspruch erzeugt, unabhängig von der Flächen-Fallunterscheidung. Vorher ist zu klären, ob Lemma Δ überhaupt mehr enthält als die bereits ausgeschöpfte Delsarte-Ebene.

**Ziel (eines):** Entscheiden, ob es eine einzige zusätzliche, bedingte Momentenbedingung gibt, die ein bekanntes Scheinkonto trennt und echte Arrays erfüllt.

## Teilfragen, in dieser Reihenfolge

1. **Delsarte-Gate:** Ist Lemma Δ (Positivität von `⊗(qI − J)`, alternierende Momente `M_r`) äquivalent zu einer Kombination der Delsarte-/Krawtchouk-Bedingungen für die Distanzverteilung von `S`? Beweis oder präzise Skizze; Kontrolle an den zwei Arrays aus der Gegenlese KERN-BELEGUNG §5.3.
2. **Eine bedingte Bedingung:** Falls ja: Formuliere genau **eine** zusätzliche Positivitätsbedingung für gemeinsam konditionierte Schnitte (z. B. relative Momente benachbarter Gitter mit Projektion und Zelltyp). Prüfe sie an (a) einem M3+-Scheinkonto bzw. Dreibein-Konto aus THEOREMS §4 (muss verletzt werden) und (b) echten Arrays `CA(340; 4, 6, 4)`, `CA(4250; 5, 7, 5)` (müssen erfüllen).
3. **Kurz:** Skaliert die Trennwirkung mit `q` (über eine feste Konstante hinaus), oder ist es wieder nur eine Konstantenverbesserung (Warnsignal Satz U)?

**Abbruchregel:** Ein Durchgang; höchstens 30 Minuten Rechenzeit insgesamt; keine großen SDP- oder Solverläufe, keine Korang-Leiter, kein TB-SDP. Wenn die Bedingung nur ein umgeschriebenes Distanzmoment ist oder Scheinkonten behält: als Befund melden und stoppen. **Form:** Deutsch; Status je Aussage (Beweis / Skizze / Messung); endliche Rechnungen nicht verallgemeinern.
