# Abnahme: Auftrag G (Projektionsmengen-Kopplung M3P), ChatGPT 08.12.2026

- **Lieferung** (unverändert): [`R3_TQ_PROJEKTION_CHATGPT.md`](R3_TQ_PROJEKTION_CHATGPT.md). Auftrag: [G](auftraege/AUFTRAG_R3_TQ_PROJEKTION.md). Lesestand der Lieferung `65d6ed0`.
- **Prüfer:** Claude (Orchestrator), fremd zur Autorschaft.
- **Eigener Code:** [`r3r4_tq_g_abnahme.py`](../../scripts/fernziel/ideen/r3r4_tq_g_abnahme.py), Ausgabe [`ideen/r3r4_tq_g_abnahme.txt`](ideen/r3r4_tq_g_abnahme.txt). Die OOO-Bauart aus §2.2 ist neu implementiert. Der Code der Lieferung (§4.1) lief außerdem unverändert und gab den Rohoutput §4.2 zeichengleich wieder (2,5 s).

## Urteil

| Teil | Aussage | Prüfung | Status |
|---|---|---|---|
| §1 Vorlemma | M3P legt für jede Koordinatengerade fest, ob sie leer ist (`e(L)`). Ein Singleton ist global ein fester Punkt | von Hand: Projektion einer 2-Fläche auf eine Achse = Menge der nichtleeren Geraden der anderen Richtung; Kette über gemeinsame Flächen. `m = 1` mit beiden Projektionen bestimmt den Punkt | **B** |
| §2.1 G1 (Blocklemma) | Kopien des unveränderten `P` sind unter M3P unmöglich, sobald `h ≥ 5` | von Hand: Mit zwei leeren Geraden durch einen Punkt ist die dritte leer. Daraus folgt `V ∩ F = R_i × R_j`, die Komponenten sind Produktblöcke `r^h`, ihr Abstand ist ≥ 3. Packung `3^{h−2}(1+2h) r^h ≤ q^h` ⇔ `1+2h ≤ 9`. Rechnung: Leerrelation in `P` für `q = 9, 15, 21` (nie genau 2 leere) | B |
| §2.2 neue OOO-Bauart | Summenregel `Q(s) = {u : s+u ≢ 0 mod 3}` auf beiden Achsen; lochfreier Zeuge mit Ebenen `(q+1, 2r, 2r)`, Grade `r+1 / r−1 / r` | eigene Neuimplementierung `q = 9, 15, 21`: für alle `s` und alle `3q` Ebenen 0 Abweichungen. Genau 2 leere Geraden kommen vor, also greift G1 nicht | B |
| §2.3 OOA-Ankerebenen | Passen zur Summenregel. Sonderprojektion 1 genau bei `f(s+u) = 2` | Code der Lieferung `q = 9, 15` (asserts) reproduziert. Die Bauart ist die aus C §2.1 (dort abgenommen), nur mit anderem `H` | B (reproduziert) |
| §3 G3 (Hauptsatz) | Die Flächentabelle C ist unter M3P unmöglich, für jedes `f` und jede Ankermenge, auch bei beliebigen dichten OOO-Profilen | von Hand Schritt für Schritt. Prämissen gegen C §3 (Tabelle) abgeglichen: OO inaktiv ⇒ Singleton, OA mit zwei Anker-Sonderwerten ist eine Zweierfläche mit Sonderprojektion nach `f(s)`, AA mit Summe ≠ `a` ist ein Singleton. Schritt I (Anker erzwungen), II(a), II(b) (Singleton-Weitergabe über den Wechsel der freien Sonderachse) und III (Zeuge `p` aus allen Werten außer `−a`; Fallunterscheidung `p ∈ U_z` ja/nein) sind lückenlos. Endliche Fallabdeckung der Lieferung `q = 9, 15` reproduziert | **B** |
| §3.3 Reichweite | F-Mischkonto, Dreibein und allgemeine dichte Konten sind nicht erfasst | zutreffend und vorsichtig: G3 braucht an einem Anker die C-Struktur aus Zweier- und Singletonflächen | — |
| Kontrollen | K2 und eine Zufallsmenge in `[q]^4` erfüllen M3P | reproduziert | — |

## Bewertung

Das ist eine starke und saubere Lieferung. Der Kern ist G3: Unter M3P scheitert das C-Konto an jeder einzelnen Anker-Stelle. Das hängt nicht an `f` und nicht an der dichten Bauart. Die Ursache liegt in der dünnen Sonderachsen-Architektur: Zweierflächen, deren Nachbarflächen Singletons sind. Zusammen mit N5 (Dreibein) gilt jetzt: **Unter M3P ist kein Gegenkonto mehr bekannt.** Die beweisbare Konstante bleibt `3 + 10⁻⁷` aus M3+. Die Leiter steht damit so:

| Kopplung | beweisbar | bekannte Grenze der Methode |
|---|---|---|
| M3 | 3 | 3 |
| M3+ | `3 + 10⁻⁷` | 4 (Dreibein) |
| M3P | `3 + 10⁻⁷` | **keine** (Dreibein und C ausgeschlossen; F ungeprüft) |

Einschränkungen: Das F-Mischkonto (Konstante 9) ist nicht geprüft. Hält es an einem Anker die C-Struktur, fällt es mit G3. Für die neue OOO-Bauart aus §2.2 gibt es noch kein volles Konto; die OA-, AA- und Inaktiv-Projektionsregeln fehlen.

## Nächster Schritt (Vorschlag, nicht beauftragt)

Die Frage ist jetzt zweiseitig offen. Daher zwei kleine Aufträge parallel:
- **H-Ja:** ein M3P-Gegenkonto mit neuer Sonderachsen-Architektur, die die Fortpflanzung aus G3 umgeht (Frage am Ende von G §5).
- **H-Nein:** G3 verallgemeinern zu „aktive Zweierfläche neben Singletons pflanzt Anker fort“ als Hindernis für alle Konten mit `ρ̄ ≤ λ < 3`.

## HANDOVER

```
HANDOVER
run: ABNAHME-TQ-G (08.12.2026)
branch: claude/tq-rho-exakt-abnahme-1208
result: G1 (P-Kopien unter M3P unmoeglich, h >= 5) B; neue OOO-Bauart mit Summenregel B; G3 (C-Flaechentabelle unter M3P unmoeglich, jedes f, jede Ankermenge) B; unter M3P kein Gegenkonto mehr bekannt, beweisbar weiter 3 + 10^-7
evidence: scripts/fernziel/ideen/r3r4_tq_g_abnahme.py (q = 9/15/21); Liefercode reproduziert (q = 9/15); G3 von Hand gegen C §3
verified: verifiers/ unveraendert (sha256sum -c 3/3, git diff main leer)
unverified: F-Mischkonto unter M3P; §2.3 nur reproduziert, nicht neu implementiert
deviations: keine
next: Auftraege H-Ja / H-Nein (nach Freigabe)
```
