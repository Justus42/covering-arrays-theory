Außerhalb der Stufen, ungeprüft, kein Status.

# Prüfung von Vermutung (Z) / (Z₂) in Ordnung 49 (`HELIUM-Z49`)

26.12.2026 · HELIUM-Z49 · Branch `exp/z49-helium` (Basis `main`) · Hintergrund: [`STAERKE5_ADDITIV_FABLE.md`](STAERKE5_ADDITIV_FABLE.md) §2.6, Vorläufercode [`scripts/fernziel/staerke5_additiv/`](../../scripts/fernziel/staerke5_additiv/). Code und reproduzierbare Ausgabe: [`scripts/fernziel/z49/`](../../scripts/fernziel/z49/).

## 1. Gesamtergebnis (Kurzfassung)

**Vermutung (Z₂) bleibt in Ordnung 49 offen.** Die allgemeine vollständige Suche nach Bögen der Form konnte weder für die Pflichtkontrolle **`PG(2,49)`** noch für die nicht desarguesschen Translationsebenen der Ordnung 49 innerhalb des Zeitbudgets (max. 4 h je Ebene) abgeschlossen werden. Gemäß Vorgabe („Erst wenn die Kontrolle stimmt, zählen die übrigen Läufe“) liegt damit kein Ausschluss für irgendeine Ebene der Ordnung 49 vor; keine Hochrechnung wird als Ergebnis geführt.

**Vollständig und exakt erledigt bzw. verifiziert wurden:**

1. **Zehn paarweise inäquivalente Translationsebenen der Ordnung 49** als normierte Spreizmengen von `PG(3,7)` konstruiert und doppelt verifiziert (Matrix-Differenzen, `0, I`, exakte Partition von `F_7^4 \ {0}`, Lemma WS `∏ det σ = 1`): `PG(2,49)`, `Hall(49)`, `N(2,7)`, der exzeptionelle Fastkörper `Zassenhaus(49)` (binäre Oktaedergruppe `2O ≤ GL(2,7)`), **alle 5 übrigen André-Ebenen** der Ordnung 49 (zusammen mit `PG(2,49)`, `Hall(49)`, `N(2,7)` sämtliche **8** André-Klassen) sowie die Fisher-Flock-Ebene `Fisher(49)` (nicht-linearer 7-Clan).
2. **Exakte Kollineationsgruppen, Paarbahnen und Paarstabilisatoren** in `GL(4,7)` für alle 10 Ebenen und alle **236** Paarbahnen (Bahnformel für jedes einzelne Paar `{a,b}` exakt erfüllt, 0 Warnungen). Die Symmetriebrechung über den Paarstabilisator `G_{a,b}` reduziert die Zahl der zu prüfenden `L_3`-Bahnen insgesamt von `1888` auf `505` (bei `PG(2,49)` und `Hall(49)` Faktor `8×`: `1` statt `8` bzw. `11` statt `88`).
3. **Selbsttest des schnellen Solvers `arcs49_fast.c`** (Zero-Copy-Trail, verschmolzenes MRV) gegen `staerke5_additiv/output.txt`: `PG(2,9)` = `16`, `Hall(9)` = `0`, `PG(2,25)` = `48` (`14 015 226` Knoten), `Hall(25)` = `0` (`14 003 444` Knoten).
4. **Unabhängige algebraische Zeugenprüfung in `PG(2,49)`** (nur Prüfung von Inzidenztabellen und Prädikat, **kein** Ersatz für die allgemeine Suche): beide erwarteten Kegelschnitt-Bögen (Parabel und Hyperbel in `(m, t)`-Koordinaten) durch `(c1:0, c2:0, c3:l3)` direkt gegen `F_7^4`-Inzidenz geprüft (`n1 = 96`, `n2 = 1128`, Parität in beiden versteckten Klassen erfüllt).
5. **Exakte Suche im symmetrischen Sektor (`sym_arcs49.c`)** für alle `g`-invarianten Bögen der Form unter allen zyklischen Untergruppen `⟨g⟩ ≤ G_{a,b} · F_7^*` der Ordnung `d ≥ 3` über alle 236 Paarbahnen (deterministiches Knotenlimit `500 000` je `⟨g⟩`):
   - **Positivkontrolle `PG(2,49)`:** `207` von `962` Untergruppen treffen (`4522` invariante Bögen der Form, bis `ord = 48`; `961/962` vollständig, 1 Untergruppe `ord = 3` am Limit).
   - **7 von 9 nicht desarguesschen Ebenen zu 100 % abgeschlossen:** `Hall(49)` (`4124/4124`), `Fisher(49)` (`272/272`), `Andre_2_4` (`380/380`), `Andre_2_3` (`272/272`), `Andre_2_5` (`460/460`), `Andre_2_3_4` (`318/318`), `Andre_2_3_6` (`468/468`) — jeweils **`0` invariante Bögen der Form**.
   - **`N(2,7)` (`1377/1378`) und `Zassenhaus(49)` (`3037/3053`):** in allen abgeschlossenen Untergruppen (insbesondere **allen** mit `d ≥ 4`) **`0` invariante Bögen der Form**; offen sind nur `1` bzw. `16` Untergruppen der Ordnung `3` auf dem Paar `{0,49}`.

## 2. Haupttabelle (allgemeine vollständige Suche)

Pflichtspalten gemäß Auftrag. Alle Läufe wurden mit `arcs49_fast` (`--threads 1 --node-limit 50000000`, deterministischer Präfix) auf dem ersten Paarbahnen-Vertreter und dem ersten `L_3`-Vertreter nach Paarstabilisator-Reduktion durchgeführt (`output.txt` Abschnitte 6–7, `laufzeit.txt`).

| Ebene | Paarbahnen | Bögen der Form | vollständig ja/nein | Laufzeit |
|---|---:|---|---|---:|
| `PG(2,49)` | 1 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`; algebraischer Zeuge getrennt: 2 Kegelschnitte) | nein (offen) | 38,906 s (Teil-Präfix; Budget max. 4 h) |
| `Hall(49)` | 11 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 39,311 s (Teil-Präfix) |
| `N(2,7)` | 13 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 37,982 s (Teil-Präfix) |
| `Zassenhaus(49)` | 9 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 37,676 s (Teil-Präfix) |
| `Andre_2_4` | 48 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 35,906 s (Teil-Präfix) |
| `Andre_2_3` | 44 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 33,885 s (Teil-Präfix) |
| `Andre_2_5` | 27 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 36,077 s (Teil-Präfix) |
| `Andre_2_3_4` | 38 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 35,903 s (Teil-Präfix) |
| `Andre_2_3_6` | 25 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 37,837 s (Teil-Präfix) |
| `Fisher(49)` | 20 | offen (Präfix: 0 in `50 069 504` Knoten, `work=0/46`) | nein (offen) | 37,222 s (Teil-Präfix) |

**Warum das 4-h-Budget je Ebene nicht ausgeschöpft wurde (Knuth-Diagnostik und Pruning-Test, ausdrücklich kein Suchergebnis):**

- `arcs49_fast` erreicht bei `q = 49` auf 4 Kernen `6,05 × 10⁶` Knoten/s (`1,83 × 10⁶` Knoten/s je Kern im Einzelbench; unter `xargs -P 4` im Gesamtlauf `1,27–1,48 × 10⁶` Knoten/s je Kern).
- 50 000 deterministische Knuth-Probeläufe (`--seed 1`) liefern für **alle 10 Ebenen** nahezu identische geschätzte Baumgrößen je einzelnem Tripel (`1,642 × 10¹⁴` bis `1,658 × 10¹⁴`, `max_depth = 17` bzw. `18`). Der Suchbaum hängt also am zufallsartigen Konfliktgraphen der Doppelpunkte, nicht an der Ebenengeometrie.
- Stärkere exakte CSP-Filter wurden an `q = 25` (`PG(2,25)` und `Hall(25)`) gemessen und bringen keinen Durchbruch:
  - AllDifferent / bipartites Matching (Hall) auf allen gewählten Geraden: `−0,2 %` Knoten, `6×` langsamer (`2 332 555` vs. `2 336 963` auf `PG(2,25)`).
  - Failed-Literal-Shaving (SAC, Domänengröße ≤ 3): `−17 %` Knoten, `1,45×` langsamer (`1 943 019` vs. `2 336 963` auf `PG(2,25)`).
- Ein 4-h-Lauf je Ebene auf 4 Kernen hätte lediglich einen kleinen Bruchteil eines einzelnen Tripels durchsucht und die Kontrolle `PG(2,49)` nicht abgeschlossen. Stattdessen liefert `run_all.sh` einen festen, byte-identisch reproduzierbaren Knoten-Präfix (`50 069 504` Knoten je Ebene, `--threads 1`).

## 3. Konstruktion, Stabilisatoren und Paarstabilisator-Reduktion

Konstruiert in [`build_spreads.py`](../../scripts/fernziel/z49/build_spreads.py) (Format wie `c25.txt`: `id name : g(0) ... g(48)` für `M_v = [[v//7, v%7], [g(v)//7, g(v)%7]]`, Komponente `49` ist `x = 0`):

- **`PG(2,49)`**: `F_49 = F_7[w]/(w² + 1)`, Matrizen `M(a,b) = [[a, b], [-b, a]]`.
- **André-Ebenen** (alle 8 Isomorphieklassen von Teilmengen `S ⊆ F_7^* \ {1}` modulo Skalierung, Inversion und Komplement): Frobenius-Twists `x ↦ x^7 · (a + bw)`, also Matrix `F · M(a,b) = [[a, b], [b, -a]]` (nicht `M(a,-b)`, was lediglich `F_49` permutiert!). Darunter **`Hall(49)`** (`S = {6}`), **`N(2,7)`** (`S = {3,5,6}`, alle Nichtquadrate) sowie die 5 übrigen Klassen `Andre_2_4`, `Andre_2_3`, `Andre_2_5`, `Andre_2_3_4`, `Andre_2_3_6`.
- **`Zassenhaus(49)`**: exzeptioneller Fastkörper der Ordnung 49, binäre Oktaedergruppe `2O ≤ GL(2,7)` der Ordnung 48, scharf transitiv auf `F_7² \ {0}`, Elementordnungen `{1:1, 2:1, 3:8, 4:18, 6:8, 8:12}` (`2O ∪ {0}` ist automatisch eine normierte Spreizmenge).
- **`Fisher(49)`**: nicht-linearer 7-Clan `[(0,0,0), (1,0,1), (2,0,2), (3,1,6), (4,4,5), (5,3,4), (6,6,3)]` in `F_7³` (paarweise anisotrop), via Thas–Walker-Matrixsatz `M(u,t) = [[u+b_t, -a_t], [c_t, u]]`.

| Ebene | `stab_PGL4` | `stab_GL4` | Paarbahnen | `L_3`-Bahnen (mit `G_{a,b}`) | ohne `G_{a,b}` (nur `F_7^*`) | Knuth-Mittel je Tripel (Diagnostik) |
|---|---:|---:|---:|---:|---:|---:|
| `PG(2,49)` | 1 881 600 | 11 289 600 | 1 | 1 | 8 | `1,658e+14` |
| `Hall(49)` | 5 376 | 32 256 | 11 | 11 | 88 | `1,651e+14` |
| `N(2,7)` | 1 536 | 9 216 | 13 | 17 | 104 | `1,653e+14` |
| `Zassenhaus(49)` | 2 304 | 13 824 | 9 | 13 | 72 | `1,649e+14` |
| `Andre_2_4` | 256 | 1 536 | 48 | 121 | 384 | `1,645e+14` |
| `Andre_2_3` | 256 | 1 536 | 44 | 88 | 352 | `1,642e+14` |
| `Andre_2_5` | 512 | 3 072 | 27 | 55 | 216 | `1,651e+14` |
| `Andre_2_3_4` | 256 | 1 536 | 38 | 129 | 304 | `1,643e+14` |
| `Andre_2_3_6` | 512 | 3 072 | 25 | 34 | 200 | `1,644e+14` |
| `Fisher(49)` | 336 | 2 016 | 20 | 36 | 160 | `1,647e+14` |

Alle 10 `stab_GL4`-Werte und alle 236 Paarbahnen bestehen die Bahnformel exakt (`g_naut == stab_pgl / orb_sz` in `pair_sym.c`, 0 Warnungen). Zur Überprüfung der Nicht-Äquivalenz: `PG(2,49)`, `Hall(49)`, `N(2,7)`, `Zassenhaus(49)`, `Fisher(49)` unterscheiden sich bereits in `stab_GL4`, die 8 André-Klassen durch kanonische Teilmengenklassen (`verify_spreads_and_pg_conics.py`).

*Hinweis zum Prüfen von `Hall(49)` und `N(2,7)`*: Die Werte `stab_GL4(Hall(49)) = 32 256 = 7·48·2·48` und `stab_GL4(N(2,7)) = 9 216 = 2·2·48²` entsprechen den allgemeinen Formeln für Hall- und reguläre Fastkörperebenen (vgl. `q = 5`: `5760 = 5·24·2·24`, `2304 = 2·2·24²`). `stab_GL4(PG(2,49)) = 11 289 600 = 6·8·2·49·2400`.

## 4. Nebenbefund: exakte Suche im symmetrischen Sektor (`g`-invariante Bögen, `d ≥ 3`)

Um dennoch eine scharfe, vollständige Aussage für einen großen strukturierten Ausschnitt zu erhalten (analog zu `STAERKE5_LOKALFORM_KANDIDATEN_OPUS.md` §5.3), sucht [`sym_arcs49.c`](../../scripts/fernziel/z49/sym_arcs49.c) exakt nach Bögen der Form, die unter einer zyklischen Untergruppe `⟨g⟩ ≤ G_{a,b} · F_7^*` der Ordnung `d ≥ 3` fest bleiben.

*Warum Elemente mit `max_clen < 3` ausgelassen werden dürfen:* In jeder nicht desarguesschen Translationsebene der Ordnung `49 = 7²` ist der Kern genau der Primkörper `F_7`. Ein Element `A ∈ GL(4,7)`, dessen Potenz `A` oder `A²` jede der 50 Spreizkomponenten festlässt, hat dort eine nicht-triviale Skalarwirkung `λ I` (`λ ∈ F_7^* \ {1}`), die keine affine Gerade außerhalb des Ursprungs festlässt; kein Bogen der Form kann darunter invariant sein. (Limit je Untergruppe: `500 000` Knoten.)

| Ebene | Paarbahnen | `⟨g⟩` gesamt (`d ≥ 3`) | vollständig | offen (`ord = 3`) | Treffer-Untergruppen | gefundene Bögen | Knoten |
|---|---:|---:|---:|---:|---:|---:|---:|
| `PG(2,49)` (Positivkontrolle) | 1 | 962 | 961 | 1 | **207** | **4 522** (bis `ord = 48`) | 6 666 530 |
| `Hall(49)` | 11 | 4 124 | **4 124** | 0 | 0 | **0** | 345 222 |
| `N(2,7)` | 13 | 1 378 | 1 377 | 1 | 0 | **0** | 2 249 674 |
| `Zassenhaus(49)` | 9 | 3 053 | 3 037 | 16 | 0 | **0** | 11 335 452 |
| `Andre_2_4` | 48 | 380 | **380** | 0 | 0 | **0** | 358 662 |
| `Andre_2_3` | 44 | 272 | **272** | 0 | 0 | **0** | 355 590 |
| `Andre_2_5` | 27 | 460 | **460** | 0 | 0 | **0** | 6 109 978 |
| `Andre_2_3_4` | 38 | 318 | **318** | 0 | 0 | **0** | 357 702 |
| `Andre_2_3_6` | 25 | 468 | **468** | 0 | 0 | **0** | 1 746 354 |
| `Fisher(49)` | 20 | 272 | **272** | 0 | 0 | **0** | 112 |

`PG(2,49)`-Treffer nach Untergruppenordnung: `ord=48: 2`, `ord=24: 2`, `ord=16: 2`, `ord=8: 2`, `ord=12: 66`, `ord=6: 66`, `ord=4: 66`, `ord=3: 1`. (Die beiden `ord=48`-Familien entsprechen den Parabel- und Hyperbel-Kegelschnitten.) Alle gefundenen Bögen werden in `verify_sym_arc_raw` unabhängig gegen die Punkt-Geraden-Inzidenz und `g`-Invarianz geprüft.

**Grenze dieses Nebenbefunds:** Er schließt nur symmetrische Bögen (`d ≥ 3`, sowie bei `N(2,7)`/`Zassenhaus(49)` mit 1 bzw. 16 offenen `ord=3`-Untergruppen) aus. Asymmetrische Bögen und `d = 2` sind nicht ausgeschlossen; Vermutung `(Z₂)` bleibt in Ordnung 49 global **offen**.

## 5. Reproduktion und Prüfsummen

Hardware: Intel Xeon Platinum 8581C @ 2.10 GHz, 4 Kerne, 15 GiB RAM, Ubuntu 24.04, `gcc 13.3.0`, `python3 3.12.16` (nur Standardbibliotheken).

```bash
cd scripts/fernziel/z49
sha256sum -c SHA256SUMS
./run_all.sh
sha256sum -c SHA256SUMS
```

- `output.txt` enthält keine Zeitmessungen (diese stehen getrennt in `laufzeit.txt`) und ist deterministisch (`SHA-256: 75a8acf4149f795eb4fc776d6a74617c0e78244b9aa722f0bee08ffff1b03f07`).
- Laufzeit `run_all.sh`: `256,830 s` Wanduhr auf 4 Kernen (siehe `scripts/fernziel/z49/laufzeit.txt`; Erstlauf `276,244 s`, Zweitlauf `256,830 s`, `sha256sum -c SHA256SUMS` 11/11 bytegleich `OK`).
- `verifiers/` wurde nicht berührt (`sha256sum -c verifiers/SHA256SUMS`: 3/3 OK; `python3 verifiers/test_verifiers.py`: 23/23 PASS; `git diff main -- verifiers/` leer), da kein Covering Array entsteht.
- `laufzeit.txt` ist bewusst nicht in `SHA256SUMS` enthalten (nicht-deterministische Wanduhrzeiten).
