# Abnahme: Gegenlese Satz T′ und Lemma R (ChatGPT) — 09.12.2026

- **Lieferung:** [`R3_TQ_GEGENLESE_T_STRICH_R_CHATGPT.md`](R3_TQ_GEGENLESE_T_STRICH_R_CHATGPT.md), unverändert, SHA-256 `6b4f1b37fbe0a807…`, liest `main` @ `8b8a940`.
- **Prüfer:** Claude (Orchestrator).
- **Prüfung:** Den Einwand habe ich von Hand nachgerechnet. Die Zahlen an K2 (`v̄ = 6/5`, `4/3`) decken sich mit meiner Ausgabe [`ideen/ABNAHME_SATZ_E_AUSGABE.txt`](ideen/ABNAHME_SATZ_E_AUSGABE.txt). Liefercode nicht ausgeführt.

| Prüfpunkt | Urteil ChatGPT | Mein Abgleich |
|---|---|---|
| 1 (I), K3′ | korrekt | gleich |
| 2 `v(F)`, `Σ v = X − G` | korrekt; `x ∈ G_F` genau dann, wenn beide Geraden `i`, `j` belegt sind | gleich |
| 3 Satz T′ | korrekt, auch in der stärkeren Fassung mit `Σ(t−1)_+` | gleich |
| 4 Korollar E′ | Hauptungleichung korrekt (exakt: `1 − 1/q − c(q+1)/q³ ≤ rεc/2 + √(rθc)`, `r = 2J/q²`). **Die Schichtfolgerung `c ≳ q²/(4λ)` ist ohne Zusatzbedingung nicht belegt**; Korrektur `c ≥ (q²/λ)·[(…)/r − εc/2]²_+` | **Einwand berechtigt**, von Hand nachgerechnet. Bei festem `ε` gilt nur `c ≥ (1−o(1))·min{1/ε, q²/(4λ)}`. Gegenprobe `ε = 1/2`, `c = 4`, `θ = 1/q²` erfüllt die Hauptungleichung. Dasselbe betrifft die Boxschwelle. **Mein Fehler in der Abnahme Satz E**: Dort hatte ich das Korollar samt Folgerungen als B geführt |
| 5 Lemma R | nicht geprüft (Abbruchregel) | offen |
| 6 Naben, Handwerte | nicht geprüft (Abbruchregel) | offen |

**Urteil:** Die Gegenlese ist gründlich und der Einwand richtig. Die Abbruchregel stammt von mir und war für eine Gegenlese mehrerer unabhängiger Aussagen zu streng gewählt. Deshalb sind Lemma R und §5 noch nicht unabhängig geprüft.

**Stand danach:**
- **Satz T′** und die exakte Bilanz K3′ sind von einer anderen Modellfamilie bestätigt und stehen als B in THEOREMS.
- **Korollar E′:** Die Hauptungleichung und die qualitative Trägeraussage (`o(qB)`) sind B. Die quantitativen Schicht- und Boxfolgerungen gelten nur mit der Zusatzbedingung `εc ≤ 1` bzw. in der Form (4.3).
- **Lemma R** und **§5** bleiben B nach Prüfung Claude, ohne Gegenlese durch eine andere Familie.

## HANDOVER

```
HANDOVER
run: ABNAHME-GEGENLESE-T-STRICH-R (09.12.2026)
branch: claude/abnahme-gegenlese-t-strich-1209
result: T' und K3' gegengelesen (ChatGPT), B in THEOREMS; E' Hauptform B, Schicht-/Boxfolgerung nur mit Zusatzbedingung (Korrektur 4.3); Lemma R, §5 ungeprueft (Abbruchregel zu streng)
evidence: Einwand von Hand nachgerechnet; K2-Werte gleich mit eigener Ausgabe
verified: verifiers/ unveraendert
unverified: Lemma R und §5 durch andere Modellfamilie
deviations: keine
next: kleine Restgegenlese Lemma R + §5 (ohne Abbruch nach erstem Fund); KORRELATION-MESSUNG ausstehend
```
