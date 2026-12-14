# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-10.md`)

Stand: 09.12.2026, 15 Uhr. Verfasst von Claude (Opus) im Orchestrator-Chat R3/R4.

- Nachfolger von [`UEBERGABE_R3R4_2026-12-09.md`](UEBERGABE_R3R4_2026-12-09.md).
- Weiter gelten §0 aus [`UEBERGABE_R3R4_2026-12-08.md`](UEBERGABE_R3R4_2026-12-08.md) (Rolle, Arbeitsteilung, Abnahme, Technik) und §0 aus der Übergabe vom 09.12. (Fable über die Bridge, Lesebasis, PR-Reihenfolge).
- §1 bis §4 der Übergabe vom 09.12. sind durch diese Datei überholt.

## 0. Ergänzungen zu Rolle und Technik

- **Gegenlese durch eine andere Modellfamilie.** Was ChatGPT schreibt, liest Fable oder Claude gegen, und umgekehrt (Wunsch von Justus).
- **Fable** läuft immer mit Denkstufe high. Endet die Antwort bei `max_tokens` nur mit Denken, mit `continue_from` und „Liefere die Antwort.“ fortsetzen. Das kostet etwa 1 $; die Freigabe gilt je Anfrage.
- **Gemini Neon** (App, Justus reicht weiter): sehr eng zuschneiden, eine Teilfrage je Schritt, mit OK dazwischen.
- **ChatGPT:** ein Ziel je Auftrag, wenige Teilfragen, eine Abbruchregel. Die Abbruchregel darf die Hauptfrage nicht abwürgen. Bei T′/R war sie zu streng und erzwang einen Restauftrag „jeden Punkt einzeln“.
- **Gates prüfen das Modell, nicht den Löser.** Ein Gate der Form „der Löser findet in x min den bekannten Wert“ ist falsch formuliert; das war der Fehler in KORANG4-SUCHE. Gefragt ist vielmehr: Ist die bekannte Lösung zulässig?
- **Tabellenwerte erst prüfen, dann als Schwelle setzen:** ca-tools ändert sich, bei `q = 4` stand der Wert zuletzt bei 328 statt 340.
- **Eigene Prüfskripte** liegen unter `scripts/fernziel/ideen/`, ihre Ausgaben in `docs/fernziel/ideen/*_AUSGABE.txt`. Gestartet werden sie über das Rechenwerkzeug mit `-I`. Die Arrays sind ca-tools @ `0030f9b` (`table/arrays`, nur lesen).
- **Beantragte Belegart B** heißt: von Hand geprüft und mit eigenem Code nachgerechnet. Mit „Skizze“ markierte Sätze gehen nicht in THEOREMS.

## 1. Stand `t = q`, `k = q + 2` (Einzelheiten: THEOREMS §4, FERNZIEL, ANSAETZE `TQ-*`)

**Konstante.**
- **Satz O** (B) gibt `Δ ≥ 3,01·q^{q−2}` für `q ≥ 48 559`, ab `10⁵` sogar `3,010405`. Die Methode reicht bis etwa 3,0108. Er ersetzt Satz Q mit `3,0008`.
- Bausteine: M (Fall b, `nzh ≤ 4k + R_C`) und N (D3′ `ρ ≥ 1 − 12/q`, D4′ `u ≤ 1/27`).
- Abnahmen: [M/N](fernziel/R3_TQ_M_N_ABNAHME_CLAUDE.md), [O/P](fernziel/R3_TQ_O_P_ABNAHME_CLAUDE.md).

**Ordnungsfrage `Δ = ω(q^{q−2})`**, Arbeitsziel von Justus:
- **Satz T′** (B): `(q−1)B − (q+1)d ≤ X_l + √(2|U∖S|X)`. Dazu gehört **K3′**: `d(q+1+Jv̄) = (q−1)B + n₀ + qP₁`. Die Folgerungen für Schichten und Boxen gelten nur mit `εc ≤ 1` ([Abnahme Satz E](fernziel/R3_TQ_SATZ_E_ABNAHME_CLAUDE.md), korrigiert).
- **Lemma R** (B): Die Aussage ω ist gleichwertig zu Lemma Z. Wertvolle Flächen (`v(F) ≥ εq(m−1)`) dürfen also nur `o(Jd)` tragen.
- **Methoden, die die Frage nicht entscheiden:** Zählungen erster Ordnung, schnittlokale Argumente (Behrend), Astras Komplementlemma, das Delsarte-LP und die Paarebene. Siehe [Komplement global](fernziel/R3_TQ_KOMPLEMENT_GLOBAL_ABNAHME_CLAUDE.md) und [Korrelation/Lemma R](fernziel/R3_TQ_KORRELATION_LEMMA_R_ABNAHME_CLAUDE.md).
- **Fables Paaridentität (II)** ist exakt gemessen, hat formal aber nur den Stand einer Skizze.

**Korang-Leiter (periodische Mengen):** `S = Λ^{-1}(W)`, `Λ: F_q^{q+2} → F_q^s`.
- `S` ist genau dann echt, wenn `W + ⟨λ_i,λ_j⟩ = F_q^s` für alle Paare gilt. Dann ist `d = q^{q+2−s}·δ_s`.
- `s = 3`: `δ₃ ≥ 1` (Bush). Jamisons `q − 1` gilt nur für Bögen.
- **Satz K4** (B): `δ₄ ≥ (√2 − o(1))√q`, also `d ≥ q^{q−3/2}/3`.
- **Das beste bekannte Array `CA(4250;5,7,5)` ist periodisch mit Korang 4.** Dafür gilt `|W| = 34` und `δ₄ = 9`. Fünf seiner sieben Spalten liegen auf einer Geraden, deshalb gibt es nur `2q + 2` verschiedene Bedingungen. Abnahme: [Spektral/Korang](fernziel/R3_TQ_SPEKTRAL_KORANG_ABNAHME_CLAUDE.md).
- **Lücke beim kleinsten `δ₄`:** zwischen `√(2q)` und `9 ≈ 1,8q`. Ein `δ₄ = O(√q)` gäbe `d = O(q^{q−3/2})`. Bei `q = 5` wäre `|W| ≤ 33` ein Tabellenrekord (`N ≤ 4125`).
- Für `s = 5` gibt es kein Ergebnis.

**Endliche Böden:** A3/M6 wie bisher (`CAN ≥ 285 / 3372 / 49410` für `q = 4/5/6`).

## 2. Offene Fragen, nach Priorität

1. **KORANG4-SUCHE abschließen.** Ist 34 bei F0 minimal (untere Schranke des Lösers: 28)? Und wie wächst das kleinste `δ₄` mit `q`? Davon hängt beides ab: Rekordchance und Theorie.
2. **Theorie zu `s = 4` schärfen.** Gibt es eine K4-Schranke mit der Zahl `L(Λ)` der verschiedenen Ebenen statt `J`? Für FA (`L = 2q + 2`) würde die Schranke dann linear in `q` wachsen; das ist eine ungeprüfte Vermutung. Danach `s = 5`. Vorschlag: Fable schreibt, ChatGPT liest gegen.
3. **Ordnungsfrage allgemein** (Lemma Z). Sie ruht, bis die Korang-Leiter zeigt, ob periodische Bauweisen unter `q^{q−1}` kommen.
4. **Konstante über 3,01** ist nachrangig, weil die Methodendecke bei 3,0108 liegt.
5. **Manuskript:** Justus entscheidet, wann. Bestand: Satz O, A3/M6, Satz T/T′, Lemma R, Satz K4, Methodenleiter, Obergrenze `O(q^{q−1})`.

## 3. Laufendes

- **PR #315** (KORANG4-SUCHE, erster Durchgang) ist offen und noch nicht abgenommen. Gate 0 ist nur an der zu strengen Formulierung des Auftrags gescheitert; das Modell ist bestätigt. Laut Lieferung steht die Tabelle für `q = 4` bei 328. Das in der Abnahme gegen ca-tools `e788002` prüfen.
- **Nachtrag** [`AUFTRAG_KORANG4_SUCHE_NACHTRAG.md`](fernziel/auftraege/AUFTRAG_KORANG4_SUCHE_NACHTRAG.md): Er lockert Gate 0, enthält einen Warmstart-Lauf für die Lücke 28 bis 34, die Schwelle `q = 4` von 20 und danach die Suche. Er geht an Claude Code, sobald Justus diesen PR und #315 gemergt hat.
- Sonst ist kein Auftrag offen. Alle früheren Lieferungen sind abgenommen.

## 4. Erste Schritte im neuen Chat

1. Beide Repos klonen. Diese Datei, `STATUS.md` und `docs/THEOREMS.md` §4 lesen (Zeilen Satz O, T′, Lemma R, K4). Dazu die Abnahme Spektral/Korang und `docs/fernziel/messung/KORANG4_SUCHE.md`.
2. Justus in höchstens 8 Zeilen den Stand bestätigen.
3. Je nachdem, was vorliegt:
   - die Abnahme des ersten Durchgangs (#315), mit eigener Nachrechnung;
   - oder, wenn der Nachtrag schon geliefert ist, beide Durchgänge zusammen.
4. Danach Frage 2 aus §2 als nächsten Auftrag vorschlagen. Aufträge erst nach Freigabe schreiben.
