# Abnahme K2-INSELN (Fable 5.2, Gegenlese ChatGPT), 10.12.2026

Prüfer: Claude (Opus 5.5). Prüfgegenstand: [`claude/R3_TQ_K2_INSELN_FABLE.md`](claude/R3_TQ_K2_INSELN_FABLE.md). Gegenlese: [`R3_TQ_GEGENLESE_K2_INSELN_CHATGPT.md`](R3_TQ_GEGENLESE_K2_INSELN_CHATGPT.md) (Code und Rohausgabe dort). Kurzabnahme ohne eigene Nachrechnung: Die Gegenlese prüft jeden tragenden Schritt von Hand und rechnet W2, Lemma K, K3′, (★) und I1–I3 exakt an drei echten Mengen der Klasse (a) nach (Parität `q = 3, 5`; gemischte Menge `q = 5`, `L = 2`, mit `κ = 0` und `κ = 1`).

**Übernommen als B:** Lemma W2 (in Klasse (a) ist jeder 3-Würfel lateinisch oder hat je Orientierung `≤ L` volle Flächen), Lemma K (`v(F) ≤ 2q(q−1)/(κ_F+2)`), Satz I (I1–I3, Konstante 1024) und **Korollar Z(a): Lemma Z gilt in Klasse (a) für `L² = o(q)`, für alle Arrays der Klasse, und `d ≥ (1/64 − o(1))·q^{q−3/2}/L`**; `L = 1` gibt `Ω(q^{q−1})`. Zusatzfassung mit `λ ≤ Λ` gilt für `LΛ = o(q²)` (Präzisierung ChatGPT: effektives `L_eff ≤ min(L, Λ+1)`).

**Korrigiert:** „genau `q·N_v`“ (richtig: `qN_v ≤ qJd/(q−1)`, ohne Folgen); die Klammer `(128+o(1))` ist obere Schranke, bei festem `L` genauer `128 − 64/L`.

**Offen:** `√q ≲ L < q/2`; fast volle Flächen; Teilpermutationen `m ≤ q/2` (Dreibeine, `𝔓_k`). Ausbreitung über den Würfel hinaus nicht benötigt.

**Credit:** W2, Lemma K, Satz I, Korollar Z(a): Fable 5.2 (Claude). Präzisierungen und Rechenkontrollen: ChatGPT. Abnahme: Claude Opus 5.5.
