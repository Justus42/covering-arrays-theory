#!/usr/bin/env python3
"""Auswertung des Katalogs (nur Standardbibliothek).
Aufruf: auswertung.py <arbeitsverzeichnis> [sekunden_je_klasse]
Liest m_<id>.txt (Markierungsklassen, marken2) und z_<id>.txt (Ziel 41, z41f) fuer alle 1338 IDs.
Ausgabe (deterministisch, ohne Zeiten, ausser der Hochrechnung bei angegebenem Sekundenwert):
Kopf, Summenzeilen, Liste ERLEDIGT (alle Klassen ohne Auswahl der Groesse 41), Liste REST."""
import json, re, sys
from pathlib import Path
W = Path(sys.argv[1]); sek = float(sys.argv[2]) if len(sys.argv) > 2 else None
K = Path(__file__).resolve().parent.parent / 'katalog_spreizungen_49_dot'
ex = {'973', '972', '965', '967', '971', '969', '950', '970', '954'}
meta = [json.loads(l) for l in open(K / 'metadata.jsonl')]
ids = [r['id'] for r in meta if r['id'] not in ex]
G = {r['id']: int(r['group']) for r in meta}
klassen, erledigt, rest, positiv, fehlt_m = {}, [], [], [], []
knoten = 0; nz = 0
for i in ids:
    m = W / f'm_{i}.txt'
    if not m.exists(): fehlt_m.append(i); continue
    head = m.read_text().splitlines()[0]
    k = int(re.search(r'(\d+) Klassen', head).group(1)); klassen[i] = k
    z = W / f'z_{i}.txt'
    if z.exists():
        lines = z.read_text().splitlines()
        cl = [l for l in lines if ' klasse ' in l and ' ziel 41: ' in l]
        neg = sum(1 for l in cl if l.endswith(tuple('0123456789')) and ': keine,' in l)
        pos = sum(1 for l in cl if ': AUSWAHL,' in l)
        if pos: positiv.append(i)
        if len(cl) == k and neg == k: erledigt.append(i); knoten += sum(int(l.rsplit(' ', 1)[1]) for l in cl); nz += k
        else: rest.append(i)
    else: rest.append(i)
print(f'Katalog ohne die neun Typen: {len(ids)} Spreizungen; Klassen berechnet fuer {len(klassen)}; fehlend {len(fehlt_m)}')
print(f'Markierungsklassen gesamt: {sum(klassen.values())} (Untergrenze 2450/G summiert: {sum(2450 / G[i] for i in ids):.0f})')
print(f'Spreizungen mit trivialem Stabilisator: {sum(1 for i in ids if G[i] == 1)}, deren Klassen: {sum(klassen.get(i, 0) for i in ids if G[i] == 1)}')
print(f'Ziel 41 vollstaendig entschieden: {len(erledigt)} Spreizungen, {nz} Klassen, alle ohne Auswahl; Knoten {knoten}')
print(f'Positive Klassen (Auswahl der Groesse 41 gefunden): {len(positiv)} {" ".join(positiv)}')
rk = sum(klassen.get(i, 0) for i in rest)
print(f'Rest: {len(rest)} Spreizungen, {rk} Klassen')
hist = {}
for i in rest: hist[G[i]] = hist.get(G[i], 0) + 1
print('Rest nach Stabilisatorordnung G (G:Anzahl): ' + ' '.join(f'{g}:{n}' for g, n in sorted(hist.items())))
if sek is not None:
    print(f'Hochrechnung Rest bei {sek:.3f} s je Klasse: {rk * sek / 3600:.1f} CPU-Stunden')
print('ERLEDIGT (Royle-ID:Klassen):')
for n in range(0, len(erledigt), 12): print('  ' + ' '.join(f'{i}:{klassen[i]}' for i in erledigt[n:n + 12]))
print('REST (Royle-ID:Klassen):')
for n in range(0, len(rest), 12): print('  ' + ' '.join(f'{i}:{klassen.get(i, "?")}' for i in rest[n:n + 12]))
