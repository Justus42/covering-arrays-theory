# Übergabe R3/R4 (`docs/UEBERGABE_R3R4_2026-12-11.md`)

Stand: 10.12.2026, 14:30 Uhr. Verfasst von Claude (Opus 5.5) im Orchestrator-Chat R3/R4.

- Nachfolger von [`UEBERGABE_R3R4_2026-12-10.md`](UEBERGABE_R3R4_2026-12-10.md). Dessen §0 gilt weiter, ebenso §0 der Übergaben vom 08.12. und 09.12. §1–§4 vom 10.12. sind durch diese Datei überholt.
- Alle PRs bis #350 sind gemergt; dieser PR enthält die Abnahme ALPHABET und diese Übergabe.

## 0. Ergänzungen zu Rolle und Arbeitsweise

- **Budget:** Justus' Claude-Wochenbudget ist knapp (85 % am 10.12.; neue Woche ab Sonntag). Deshalb: Gegenlesen an ChatGPT (eigener Code + unveränderte Rohausgabe), Kurzabnahme ohne eigene Nachrechnung, wenn die Gegenlese gründlich ist; Claude-Code-Aufträge mit Modellempfehlung (Opus medium oder Sonnet). Fable kostet nur Bridge-Guthaben (je Runde ~1,3–3,2 $), aber Lesen und Abnehmen kosten Claude-Budget.
- **Abholen von Fable:** mit `batch_job` und `save_to` direkt ins Repo (Branch vorher anlegen und pushen), dann nur Kopf und Ergebnistabelle lesen.
- **Merge-Konflikte** entstehen fast immer in `STATUS.md` (Grenze 4.000 Zeichen) und `docs/RUN_LOG.md` (Zeile ≤ 300 Zeichen). Bei mehreren offenen Lauf-PRs: alle in einen Abnahme-Branch mergen, Konflikte lösen, Justus merged nur diesen.
- **Repo ist öffentlich** (bewusst). Keine Einreichung bei ca-tools bis zu einer späteren Sammel-Einreichung (Entscheidung Justus, 10.12.).
- **ChatGPT Dot** (Justus reicht weiter) liefert Literatur- und Richtungshinweise; Quellen vor Zitat prüfen (eine alphaXiv-ID war keine arXiv-ID).

## 1. Stand Ordnungsfrage `Δ = ω(q^{q−2})` (Lemma Z), alles B

| Klasse | Ergebnis | Abnahme |
|---|---|---|
| flache Arrays (`m_F ≤ C`) | `Θ(q^{q−1})` | MU-OQ |
| wenige schwere Orientierungen | K3 | KOPPLUNG |
| periodisch, Korang 4 | `δ₄ ≥ √(2q)` | K4 |
| (a) voll oder `≤ L` | Lemma Z für `L² = o(q)`, `d ≥ q^{q−3/2}/(64L)` | [K2-INSELN](fernziel/R3_TQ_K2_INSELN_ABNAHME_CLAUDE.md) |
| (a′) fast voll (`δ`) oder `≤ L` | `δL ≤ 1/4`, `L² = o(q)`; `ω` nur bei `δ = o(1)` | [DUAL/FAST-VOLL](fernziel/R3_TQ_DUAL_FASTVOLL_ABNAHME_CLAUDE.md) |

Werkzeuge: W0/W1, Kopplungsidentität (★)/(★°), W2/W2′, Lemma K/K′, Satz I/I′. **Offen:** (i) fast volle Flächen mit `δL ≥ 1` (lokaler Bruch, Konstruktion §1.5 FAST-VOLL), (ii) **Teilpermutationen `m ≤ q/2`** (Dreibein, Kandidat `𝔓_k`), (iii) Schwelle `√q ≲ L < q/2` (hängt an `Σλ² ≤ max λ·Σλ`). VIERWÜRFEL (ChatGPT): keine lokale Hürde in `[q]⁴` (für `m = 2` maximal dichte Struktur möglich); **Gradlemma** `deg_i(G_p)·(m−1) ≤ q − 1` gilt global unter Typ 2, also `k ≤ (q+2)(q−1)/(2(m−1))` in `𝔓_k`. Folgerung: ein Beweis für (ii) muss global zählen.

## 2. Korang-Leiter (`μ(q) = o(q)`?), ruht

Restmenge `M(Λ)`: Drei-Punkt-SDP exakt zertifiziert `M ≤ 11, 23, 32` (`q = 5, 7, 8`), SDP/`q² ≈ 0,46–0,51`; **Satz U**: SDP `≥ q²/12` (Methodengrenze); kein expliziter Dual (Fable DUAL). Literatur (LIT-RESTMENGE): Modell bekannt, Sekantenfamilie und Dual ohne Vorläufer; nächste Arbeit Alderson 2026 §8. Wiederaufnahme nur mit neuer Idee für einen analytischen Dual.

## 3. Hauptsatz / Manuskript (ruht bis mindestens Sonntag)

- ALPHABET: Ziel (Zusatzsymbole ohne Zuschlag je Symbol) nicht erreicht; **Satz S′** (B): in Klasse (H) ist `rg` optimal ([Abnahme](fernziel/R3_TQ_ALPHABET_ABNAHME_CLAUDE.md)). Für die nächste Manuskriptfassung: Satz S′ als Optimalität in der Klasse; Abschnitt „Übergang bei `t = q`: Teilklassen“ (Satz O, flache Arrays, Z(a), Z(a′), K4); Dots Vorschlag: Ausdünnungsresultat (#246) ergänzen.

## 4. Exakte Läufe und Tabelle

- `m₃(3)`: `42–43`, 3 Teilfälle offen (je ≥ 2 h + DRAT) — Kandidat für einen lokalen Lauf auf Justus' Rechner (Ryzen 9800X3D, 32 GB).
- `CAN(2,8,4)`: 21–22 offen; SAT-Kodierung zu schwach, ruht.
- `(4,6,4)`: 285–328; NACHOPT ohne Treffer, Array lokal starr; ruht.

## 5. Nächste Schritte (Vorschlag, Entscheidung Justus)

1. **Teilpermutationen global** (Fable): Gradlemma + Bilanz von `𝔓_k` + Satz-I-Technik; Ziel Lemma Z für eine Klasse mit Teilpermutationen `m ≥ εq`, oder genaue Stelle. Danach Gegenlese ChatGPT.
2. Manuskript ab Sonntag: Abschnitte nach §3.
3. Optional lokal: `m₃(3)`-Rest.

## 6. Start im neuen Chat

Repos per `add_repo`: `Justus42/covering-arrays-theory` (Arbeit, Branch + PR, Justus merged), `Justus42/open-conjecture-targets` (nur lesen). Lies diese Datei, dazu §0 der Übergaben vom 08.12., 09.12. und 10.12., sowie `STATUS.md`. Bestätige den Stand in höchstens 8 Zeilen und schlag den nächsten Schritt vor; beauftragt wird erst nach Freigabe.
