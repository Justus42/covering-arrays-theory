# Abnahme: Fable MU-OQ (`μ(q) = o(q)`?) — 09.12.2026

- **Prüfer:** Claude (Opus, Orchestrator R3/R4), nicht Autor.
- **Lieferung:** [`claude/R3_TQ_MU_OQ_FABLE.md`](claude/R3_TQ_MU_OQ_FABLE.md) (Fable 5.2, Batch). Auftrag: [`AUFTRAG_FABLE_MU_OQ.md`](auftraege/AUFTRAG_FABLE_MU_OQ.md).
- **Gegenlese:** ChatGPT, [`R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md`](R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md) mit Code und Rohausgabe (Anhänge A, B; acht Zeugen direkt geprüft, Bögen in `PG(3,q)` bis `q = 9` erschöpfend). Auftrag: [`AUFTRAG_CHATGPT_GEGENLESE_MU_OQ.md`](auftraege/AUFTRAG_CHATGPT_GEGENLESE_MU_OQ.md).
- **Eigene Prüfung:** Satz Ü Schritt 2 (Fall `m > q`), die Inzidenzbilanz für beliebige Arrays und die Zahlen 19 und 228 von Hand nachgerechnet; Bogenfreiheit `q ≤ 8` mit eigenem Code bereits in der [STERN-BAU-Abnahme](R3_TQ_STERN_BAU_ABNAHME_CLAUDE.md).

## Urteil

| Aussage | Gegenlese | Status |
|---|---|---|
| **Satz Ü** (Schwellen-Bilanz) und Ü3, Ü4 | richtig; Paare mit Vielfachheit zählen | **B** |
| **Ü2** (flaches `W`: `m_F ≤ C` ⇒ `δ₄ ≥ 2q²(q−1)/[(C−2)q² + (3C−2)q + 2C+2]`) | richtig; `(2/(C−2))q` nur für `C ≥ 3`, `C = 2` getrennt (`δ₄ ≥ q²(q−1)/(2q+3)`) | **B** (repariert) |
| **Flache Arrays, beliebig** (nicht periodisch) | vollständig bewiesen: `d ≥ ⌈(q−1)q^q / (CJ − q² − q + 1)⌉`, also `(2/(C−2) − o(1))q^{q−1}` für `C ≥ 3`, `(½ − o(1))q^q` für `C = 2` | **B**; ersetzt den Nenner `min(C,q)J + q + 1` aus UNTEN |
| Profil- und Kreuzungslemma | richtig | **B** |
| **Starrheitssatz** (ein Haufen je Orientierung ⇒ alle durch einen Punkt, jedes `Λ` vom Rang 4) | richtig; Schritt 6 heißt `L_m = L_i` | **B** |
| Zerlegung `(S, R)`, Fourier-Form | richtig; R1 als `⊆ {0}` | **B** (repariert) |
| Reiner Achsenstern: Restgröße | **falsch**: richtig `#R = q² − 1 − qt` für beide `ι` | korrigiert |
| Reiner Achsenstern: Diagonalbedingung | **falsch**: richtig `A_l ∩ ρA_k = ∅` (Gegenbeispiel `q = 5`) | korrigiert |
| Komplanar-Lemma, kein reiner Achsenstern `4 ≤ q ≤ 9` | richtig; Bögen bis `q = 9` erschöpfend gerechnet; STERN-BAU Z1/Z2 sind für gemischte Zentralsterne schärfer | **B** |
| Achsenlast `δ₄ ≥ 2√(2q) − 2τ − O(1)` unter (E) | richtig nach Ausrechnen (ChatGPT §3.3), für `τ = o(√q)` | **B** (repariert) |
| Hoffman-Schranke für `R` | ohne Diagonalkorrektur | Skizze |
| Konzentrationslemma (mehrere Haufen ⇒ wenige Sterne) | – | Vermutung |

## Einordnung

- **Wichtigster Ertrag geht über Korang 4 hinaus:** die verschärfte Untergrenze für flache Arrays bei `t = q`. Bei den Tabellen-Arrays (`C = 4`): `q = 4` von 12 auf 19, `q = 5` von 139 auf 228 (tatsächlich 84 bzw. 1125).
- **`μ(q) = o(q)` bleibt offen.** Gesichert: `δ₄ = o(q)` braucht Haufen in mindestens `(1 − o(1))q³/δ²` Paarorientierungen, und der mittlere größte Haufen ist mindestens `(2 − o(1))q/δ`. Mit genau einem Haufen je Orientierung ist `W` ein Stern um einen Punkt; dessen Restmenge `R` (`q² − 1 − qt` Punkte, Differenzen meiden alle Sekantenebenen) ist weder gebaut noch ausgeschlossen.
- Beide Seiten (Fable, ChatGPT) kommen unabhängig auf dasselbe Bild. Die zwei Lücken (Konzentrationslemma, Restmenge `R`) sind genau benannt.

## HANDOVER

```
HANDOVER
run: ABNAHME-MU-OQ (09.12.2026)
branch: claude/abnahme-mu-oq
result: Satz U, U2-U4, Starrheit, Zerlegung, Komplanar, Achsenlast B (mit Reparaturen); flache Arrays beliebig: d >= (q-1)q^q/(CJ-q^2-q+1) B; zwei Formelfehler im reinen Stern korrigiert; mu(q) = o(q) offen
evidence: Gegenlese ChatGPT (Code, Zeugen, Boegen q <= 9); Hand (U Schritt 2, Array-Bilanz, 19/228)
verified: verifiers/ unveraendert
unverified: Konzentrationslemma (Vermutung); Hoffman-Skizze
deviations: keine
next: Entscheidung Justus: Konzentrationslemma oder Restmenge R angehen, oder Korang-Leiter ruhen lassen
```
