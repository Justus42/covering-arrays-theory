# Auftrag R1-PRIORITAET: Prioritätsprüfung vor Zenodo (`docs/fernziel/AUFTRAG_R1_PRIORITAET.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: ChatGPT mit Websuche (Entscheidung Justus E6: Claude oder ChatGPT, nicht Gemini, wegen GitHub). Anlass: Gardiner (GitHub, 25.10.2026) hatte Lemma 2 vor uns; der Gemini-Abgleich vom 06.12. hat das nicht gefunden.
- Lieferung: Antwort als `docs/fernziel/R1_PRIORITAET_CHATGPT.md`, Gegenlese durch Claude (jeder Treffer im Original geöffnet).

## Prompt (kopierbar, ein Durchgang)

```
Prioritätsprüfung für ein Mathematik-Manuskript. Bitte mit Websuche, gründlich, auch außerhalb klassischer Zeitschriften: GitHub (Code und Markdown, auch KI-gestützte Repos), Zenodo, arXiv, OpenReview, Mathoverflow, Dissertationen. Antworte auf Deutsch.

Gegenstand: Covering Arrays CA(N; 3, k, q) mit k = q + 2 Spalten und ungeradem q (Bush 1952: kein orthogonales Array mit Index 1). Δ_q = CAN(3, q+2, q) − q³.

Prüfe für jede Aussage, ob sie (auch in anderer Sprache, als Spezialfall oder in dualer Form, z. B. für Überdeckungsdesigns C(v,k,t), Transversal Covers, MDS-Codes, Bögen) schon vor dem 06.12.2026 öffentlich war:
1. Δ_q wächst mit q; insbesondere Δ_q ≥ c·q^{3/2} oder jede andere unbeschränkte Untergrenze für alle ungeraden q. (Bekannt: Δ_q ≥ 12, Colbourn–Kéri–Rivas Soriano–Schlage-Puchta 2010.)
2. Ein Paritätsargument in Symbolschnitten: Für eine Zeile r und ein Symbol σ ≠ r_j bilden die Zeilen mit Symbol σ in Spalte j zusammen mit q+1 Spaltenblöcken eine Paarüberdeckung von q²+q+1 Punkten; daraus Ungleichungen für Tripel-Überschüsse ("H + S/2 ≥ (q−1)(q²−1)/(4q)").
3. Höhere Stärke: CAN(t, k, q) − q^t > q^{t−3/2}/3 für k ≥ q + t − 1.
4. Kleine q: Δ_q ≥ min{2q, ⌈q²(q−1)L/(C(q+1,3) − L)⌉}, L = ⌈q/4⌉, also linear in q. (Bekannt: Rob Gardiner, GitHub renidrag/covering, 25.10.2026, Lemma "(q+2) Punkte in jeder projektiven Ebene ungerader Ordnung haben ≥ ⌈q/4⌉ kollineare Tripel" für Überdeckungsdesigns. Gesucht: Anwendung auf Covering Arrays oder frühere Quellen des Lemmas.)
5. Obergrenzen: Δ_q ≤ 3q² + 3q − 1 für q = 2^h − 1 (Hyperoval-Fusion); Δ_q ≤ q^{5/2} − q^{3/2} für Quadrate q = s² (Baer-artige lineare Konstruktion).
6. Untergrenze für Covering Arrays mit vollem Reed–Solomon-Kern: Δ ≥ q(q−1)²/(q+1).

Gib für jeden Treffer: Fundstelle mit URL, Datum, genauer Wortlaut der Aussage (kurzes Zitat), Verhältnis zu unserer Aussage (gleich / schwächer / stärker / verwandt). Trenne "gelesen" von "nur Abstract/Snippet". Wenn du nichts findest, nenne die Suchanfragen, die du benutzt hast. Erfinde keine Quellen.
```
