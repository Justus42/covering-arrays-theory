# Auftrag Fable: Weg 4 – Lemma Z über alle Farben gemeinsam, ohne KV-H

**Lesebasis (mitgeschickt):** `docs/THEOREMS.md` (Satz O, L, K4, MK-Zeilen), `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` (alle §§, besonders 2, 3, 10), `R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md` (KV1), `claude/R3_TQ_MK_KAPAZITAET_FABLE.md` (gescheiterte Mehrwürfelroute), `claude/R3_TQ_KVQ_MIN_FABLE.md` (Sternersetzung, Barrieren).

**Ziel (eins):** Lemma Z, also `d = ω(B/q²)` für lochfreie `S ⊆ [q]^{q+2}`, `|S| = B + d`, `B = q^q`, ohne KV-H beweisen. Benutzt werden soll, dass alle `q` Schichten aus **demselben** `S` stammen. Satz O liefert `d ≥ 3,01·B/q²` mit Methodengrenze `3,0108`; gesucht ist `d/(B/q²) → ∞`, oder die genaue Stelle, an der es scheitert.

## Ausgangslage (Claude, bitte prüfen)

Fixiere eine Koordinate `i`. Dann ist `A = π_{−i}(S) ⊆ [q]^{q+1}` und `T_a` die Schicht der Farbe `a`.

1. **A ist fast ein lateinischer Hyperwürfel.** `A` trifft jede Gerade. Je Orientierung gilt `Σ_ℓ(|A ∩ ℓ| − 1) = δ ≤ d`. Im Fenster `d ≤ C₀B/q²` sind also alle bis auf `O(qd) = O(B/q)` Geraden Singletons (KV1: privater Kern `|P| ≥ B − (2q+1)d`).
2. **Regenbogenbedingung.** Eine generische 2-Fläche enthält genau `q` Punkte von `A`, ein Permutationsmuster. Lochfreiheit von `S` verlangt, dass sie alle `q` Farben tragen. Im exakten Fall (`d = 0`) ist das eine Fortsetzung eines MDS-Codes `[q+1, q, 2]` auf Länge `q+2` mit Abstand 3; nach Bush (Index 1, `t = q`, `k ≤ t+1`) ist das unmöglich. Lemma Z ist also eine **quantitative Bush-Stabilität**.
3. **Fehlfarbenbilanz (erste Ordnung).** Ein Punkt `x ∉ A` mit lauter Singleton-Geraden hat genau `q+1` Nachbarn in `A`, einen je Richtung. `x` ist Loch der Farbe `a` genau dann, wenn kein Nachbar die Farbe `a` hat. Also `Σ_a h_a = (q−1)|A| + Σ_{x∉A} (q − #Farben unter den Nachbarn von x)` plus Korrekturen durch Nichtsingleton-Geraden.

## Was nicht geht (Barrieren, nicht wiederholen)

- Größen zweiter Ordnung (Diskrepanz, `Q`, `Φ`, `P₂`, Paar- und Flächenmomente) sind als Hebel tot, auch unter Minimalität (Synthese §10).
- Methoden über Abstandsverteilungen (Delsarte, Split-LP) sehen die Struktur nicht (Nr. 45–48).
- Die Mehrwürfelkopplung und Hall-Transport endeten an exakten Identitäten mit Konstanten (Synthese §2). Ein neuer Ansatz muss sagen, was er anders macht.

## Teilfragen

1. Prüfe 1–3 und mache die Korrekturen durch Nichtsingleton-Geraden explizit.
2. Finde ein Argument erster Ordnung, das die Regenbogenbedingung auf **allen** 2-Flächen mit der fast lateinischen Struktur von `A` koppelt und `d/(B/q²) → ∞` liefert. Mögliche Ansätze: Bushs Zählbeweis robust machen und dabei **alle** gestrichenen Koordinaten `i` gleichzeitig benutzen; Farbklassen als fast-Transversalen des lateinischen Hyperwürfels behandeln; die Fehlfarbenbilanz über alle `i` mitteln.
3. Wenn es scheitert: Welche zusätzliche, präzise formulierbare Aussage (schwächer als KV-H oder davon unabhängig) würde genügen?

## Regeln

- Keine Linearität, kein festes Primzahlpotenz-`q`, außer ausdrücklich gekennzeichnet.
- **Abbruch:** Wenn nur eine Konstante herauskommt (`d ≥ c·B/q²`, auch `c > 3,01`): Konstante nennen, genaue Hürde benennen, aufhören. Keine Konstantenjagd.
- Status je Aussage: Beweis / Skizze / offen. Datei: `claude/R3_TQ_WEG4_FABLE.md`.
