# Auftrag J1 (ChatGPT): Satz T plus K4a — neue Konstante für echte Arrays (`t = q`)

**Ziel (eines):** Satz T (Fable) mit dem exakten Konto K4a und der M3-Schwelle L4 verbinden. Daraus eine Untergrenze `Δ(q, q+2, q) ≥ c·q^{q−2}` für **echte** Arrays gewinnen, mit möglichst großem `c > 3`. Echte Arrays erfüllen M3P, also gilt Satz T für sie.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in der Lesebasis. Keine Literaturrecherche, keine Repo-Änderung. Lesebasis unter `docs/fernziel/`:
- `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`: §2, L0, L1, Satz T, K1–K3
- `R3_TQ_M3P_GEGENKONTO_FABLE_ABNAHME_CLAUDE.md`: Urteil, Satz T ist B
- `R3_TQ_GERADEN_CHATGPT.md` und `R3_TQ_M3_ABSCHLUSS_CHATGPT.md`: K4a, `ρ`, L4 (`Δ ≥ (3 − o(1)) q^{q−2}`)
- `R3_TQ_STABILITAET_CHATGPT.md` (B3): `3 + 10⁻⁷`

**Lage.** Die beiden Schranken verwerten verschiedene Information:
- M3 und L4 verwerten die Flächenzahlen in 3-Schnitten und ergeben 3.
- Satz T verwertet die echten Richtungsmengen: Gitter `G_F`, Typen `t(p)`, die Menge `A` der voll belegten Punkte. Allein ergibt er nur `2 − o(1)`.

Billige 3-Schnitte nahe `ρ = 1` haben schwere Flächen, deren Gitter `a_F b_F` groß sind. Satz T bestraft genau große `Σ a_F b_F` nicht, sondern belohnt sie. Zu prüfen ist, ob K4a die Gitter klein halten muss, damit `ρ` klein bleibt, und ob beides zusammen über 3 hinaus trägt.

**Teilfragen (zwei):**
1. **Kopplung.** Drücke den Term `Σ_{F ∈ 𝒩} a_F b_F` (oder eine geeignete Zerlegung `𝒩^d ⊔ 𝒩^l`) durch die Größen aus K4a bzw. die lokalen `X_S`, `Z_S`, `T_S` aus. Leite eine gemeinsame Ungleichung her. Hinweis: `X_S = Σ (ab − m)` über die Ebenen eines Schnitts.
2. **Konstante.** Optimiere die Kombination und gib `c` mit Beweis an, oder zeige, dass die Kombination nicht über 3 kommt. Im zweiten Fall: Gib ein Konto an, das beide Ungleichungen mit Konstante ≤ 3 erfüllt, als Grenze der Methode.

**Prüfpflicht.** Die neue Ungleichung an echten lochfreien Mengen prüfen: K2, Zufallsmengen und, wenn möglich, eine fast optimale Menge in `[4]^6` oder `[5]^7`. Ist das Ergebnis eine endliche Schranke, dazu die Werte für `q = 5, 6, 7`. Eigener Code, Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Ist Teil 1 nicht gelungen, liefere die beste Teilungleichung und das Hindernis in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_SATZ_T_KONSTANTE_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: neue Konstante `c` (Wert) für echte Arrays, oder Grenze der Kombination.
