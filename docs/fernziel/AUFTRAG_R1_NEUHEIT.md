# Auftrag R1-NEUHEIT: Neuheitsabgleich der R1-Ergebnisse (`docs/fernziel/AUFTRAG_R1_NEUHEIT.md`)

- Datum 06.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: Gemini Deep Research (in der Gemini-App, von Justus gestartet), ersatzweise ChatGPT mit Websuche. **Volltexte liest Claude gegen**; Berichte der Recherche sind nur Wegweiser. Runde R1, Punkt 5. Keine kostenpflichtige Anfrage über die Gemini Bridge.
- Ablage: Berichte als PDF unter `docs/fernziel/GEMINI_NEUHEIT_R1_<n>_2026-12-xx.pdf`, Abnahme als Nachtrag in [`NEUHEIT_ABNAHME_CLAUDE.md`](NEUHEIT_ABNAHME_CLAUDE.md).

## Zu prüfende Aussagen (alle: `t = 3`, `k = q + 2`, `q` ungerade, beliebiges Covering Array)

| ID | Aussage | Stand im Repo |
|---|---|---|
| N1 | Jede `(q+2)`-Punktmenge der Ebene hat mindestens `⌈q/4⌉` kollineare Tripel in Sekanten ungerader Länge; daraus `Δ ≥ (3q−1)/2` | als Verschärfung von CKRS Thm. 8.1 geführt; offen, ob das Lemma bei Balister–Bollobás–Füredi–Thompson 2014 oder Ball–Csajbók 2020 steht |
| N2 | Paritätslemma je Symbolschnitt und Kopplung aller Schnitte einer Spalte: `H(r) ≥ A_q − S(r)/2` je Zeile | nicht abgeglichen |
| N3 | Superlineare Untergrenze `Δ > q^{3/2}/3` (`q ≥ 101`), überhaupt jede mit `q` wachsende Untergrenze für `CAN(3, q+2, q) − q³` | K3 (`q^{7/5}`) 04.12. „nicht gefunden“; K4 nicht abgeglichen |
| N4 | Korollar `Δ(t, k, q) > q^{t−3/2}/3` für `k ≥ q + t − 1` | nicht abgeglichen |
| N5 | Obergrenzen `Δ ≤ 3q² + 3q` (Fusion), `q^{5/2}` (LIN-2D) | Standardbauarten, nur Herkunft klären |

## Literaturfelder (Pflicht)

1. Ball–Csajbók 2020 (Punktmengen mit wenigen ungeraden Sekanten), Balister–Bollobás–Füredi–Thompson 2014 (Mindestzahl ungerader Sekanten), Vorläufer und Nachfolger.
2. MDS-Vermutung, nichtlineare MDS-Codes, Bögen in `PG(2, q)` für ungerades `q`: Segre, Bose (keine `(q+2)`-Bögen), Ball (MDS-Vermutung für Primzahlen, Lemma der Tangenten), Alderson, Bruen–Silverman, Paritätsargumente über Sekanten.
3. Covering Arrays knapp über orthogonalen Arrays: CKRS 2010 und alle, die es zitieren und Untergrenzen beweisen; neuere allgemeine CA-Untergrenzen (2015–2026), einschließlich Turán-artiger Formulierungen und Bai 2026.
4. Fraktionale oder LP-Schranken für Covering Arrays (zur Einordnung der Methodengrenze; kein Neuheitsanspruch dort).

## Form der Antwort

Je Aussage N1–N5: bekannt / teilweise bekannt / nicht gefunden, mit genauer Fundstelle (Satz-, Lemma- oder Gleichungsnummer, Seite) und Link zum Volltext oder Vermerk „nur Abstract“. Keine Zahlenangaben ohne Fundstelle. Am Ende: die drei Arbeiten, die Claude im Volltext lesen muss, mit Begründung.

## Ablauf (wegen Abbruchgefahr in zwei Anfragen)

- **Anfrage 1:** N1, N2, Felder 1 und 2 (Geometrie und Codes).
- **Anfrage 2:** N3, N4, N5, Felder 3 und 4 (Covering Arrays).

Jede Anfrage steht für sich; Justus startet die zweite nach Eingang der ersten.

## Prompt (für beide Anfragen, Teil einsetzen)

> Recherchiere den Forschungsstand zu folgenden Aussagen über Covering Arrays `CA(N; 3, q+2, q)` mit ungeradem `q` (Stärke 3, `q+2` Spalten, Alphabet der Größe `q`), `Δ = N − q³`: [Aussagen aus der Tabelle einsetzen]. Durchsuche [Literaturfelder einsetzen]. Gib je Aussage an: bekannt, teilweise bekannt oder nicht gefunden, mit Satznummer, Seite und Link zum Volltext. Unterscheide Volltext gelesen von Abstract. Erfinde keine Fundstellen; wenn du unsicher bist, schreibe „unsicher“. Nenne am Ende die drei Arbeiten, die man im Volltext prüfen muss.

## Abnahme

Claude liest mindestens die drei genannten Arbeiten und Ball–Csajbók 2020 sowie BBFT 2014 im Volltext (PDFs bei Paywall von Justus). Ergebnis: je Aussage eine Zeile in `NEUHEIT_ABNAHME_CLAUDE.md` und eine Formulierung für das Manuskript („nach unserer Kenntnis neu“ nur mit dieser Abnahme).
