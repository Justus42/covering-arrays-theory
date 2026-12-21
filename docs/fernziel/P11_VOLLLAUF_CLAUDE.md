# p = 11: Volllauf o ∈ {0, 2} – Zusammenführung

21.12.2026, Claude (Orchestrator). Zusammenführung der Shards 0–3 (PRs #631–#634) mit `scripts/fernziel/p11_zyklisch/volllauf/zusammen.sh`; Auftrag „Zusammenführung“ aus PR #626, ausgeführt in der Abnahme statt in einer eigenen Sitzung. Ausgabe: `volllauf/zusammen.txt`, Lösungen `volllauf/loesungen_o0_2.txt` (leer).

## Ergebnis

**Jedes Netz der Ordnung 11 mit 7 Parallelklassen, das ein zyklisches 3-Teilnetz enthält, ist desarguessch.**

Belegart: Rechnung (B-r). Ein Suchprogramm (`netz.c`). Die gefundenen Netze sind unabhängig geprüft. Die Vollständigkeit folgt aus Satz §1 in [`P11_ZYKLISCH_7NETZ_OPUS.md`](P11_ZYKLISCH_7NETZ_OPUS.md).

## Prüfpunkte aus `zusammen.txt`

1. Alle 4 Shards: `SHA256SUMS ok`, `netz.c`/Plan gleich, Einheiten vollständig.
2. Der Plan ist gleich der unabhängig in Python aufgezählten Einheitenmenge (Transversalen 37 851, Ursprung 3 441, Einheiten o = 0: 1 215, o = 2: 1 097). Jede der 2 312 Einheiten ist genau einmal abgedeckt.
3. Summen:

   | o | Knoten | Lösungen | Verhältnis zur Schätzung |
   |---|---|---|---|
   | 0 | 1,18·10¹⁰ | 0 | 1,001 |
   | 2 | 5,42·10⁹ | 0 | 1,001 |
   | gesamt | 1,72·10¹⁰ | 0 | |

   Das sind 12,6 CPU-h auf 4 Shards zu je 4 Threads, Wanduhr je Shard 43–53 min.
4. Lösungen bei o ∈ {0, 2}: keine.
5. Zusammen mit den Teilen o ≥ 3 aus dem Opus-Lauf gibt es genau 2 Isomorphieklassen. Beide sind desarguessch, haben 35/35 zyklische Tripel und erfüllen den Paarzwang. Es gibt keine Zeile „WARNUNG“, rc = 0.

## Einordnung (Claude)

- **Mit Nr. 343** (zwei zyklische Tripel mit gemeinsamem Paar ⇒ desarguessch ab 7 Klassen) folgt: Jedes Netz der Ordnung 11 mit mindestens 7 Klassen, das ein zyklisches Tripel enthält, ist desarguessch. Der Grund: Sein 7-Teilnetz durch dieses Tripel ist desarguessch, liefert also zwei zyklische Tripel mit gemeinsamem Paar.
- **Folge für einen hypothetischen `(13, 11^t, 14−t)`-Code bei t = 4, 5.** Seine Zweierschnitte haben 11 bzw. 10 Klassen. Kein Zweierschnitt mit einem zyklischen Tripel kann nichtdesarguessch sein. Ob ein desarguesscher Zweierschnitt bei p = 11 schon den Widerspruch liefert, hängt an der Rigiditätsbedingung R(p, d+2) aus Fable 331–335 (vgl. Literaturwache 335). Das ist eigens zu prüfen. Status C.
- **Neuheit:** ungeprüft. Es braucht eine Literaturwache zu Mengen von MOLS(p), die das Cayley-Quadrat von ℤ_p enthalten (Evans, „Orthogonal Latin Squares Based on Groups“, und Nachfolger).

## Reproduktion

`cd scripts/fernziel/p11_zyklisch && sha256sum -c SHA256SUMS && volllauf/zusammen.sh` (7 s nach den Shards). Die Shards selbst: `volllauf/shard.sh k 4`, k = 0…3, je ≈ 1 h auf 4 Threads.
