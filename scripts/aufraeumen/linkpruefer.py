#!/usr/bin/env python3
"""Linkpruefer: meldet tote relative Links in allen .md-Dateien des Repos.

Geprueft werden Inline-Links und Bilder `[text](ziel)`, `![alt](ziel)` und
Referenzdefinitionen `[id]: ziel`. Uebersprungen werden Links mit Schema
(`http:`, `https:`, `mailto:` ...), reine Anker (`#...`), Inhalte von
Codebloecken (``` / ~~~) und Codespannen. Ein Link ist tot, wenn die Zieldatei
bzw. das Zielverzeichnis (ohne `#anker` und `?query`) nicht existiert.

Ebenso uebersprungen: LaTeX-Displaymathe `\\[ ... \\]` und `$$ ... $$`.

Ausnahmen (AUSNAHMEN unten) werden getrennt gezaehlt und nicht als Fehler
gewertet: die beiden eingefrorenen Archivdateien in `docs/history/` (laut
`docs/history/README.md` Byte fuer Byte unveraendert, SHA-256 dort
festgeschrieben; ihre Links zeigen auf die frueheren Orte) und Links auf
Dateien, die nie im Repo lagen.

Aufruf: python3 scripts/aufraeumen/linkpruefer.py [repo_wurzel]
Exit 0 bei null toten Links ausserhalb der Ausnahmen, sonst 1.
Nur Standardbibliothek.
"""
import os
import re
import sys
import subprocess
from urllib.parse import unquote

INLINE = re.compile(r'\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+(?:"[^"]*"|\'[^\']*\'))?\s*\)')
REFDEF = re.compile(r'^\s{0,3}\[[^\]]+\]:\s*(<[^>]*>|\S+)')
SCHEME = re.compile(r'^[A-Za-z][A-Za-z0-9+.-]*:')
FENCE = re.compile(r'^\s{0,3}(```|~~~)')
CODESPAN = re.compile(r'(`+)(.+?)\1')
MATH_AUF = re.compile(r'^\s*(\\\[|\$\$)\s*$')
MATH_ZU = {'\\[': re.compile(r'^\s*\\\]\s*$'), '$$': re.compile(r'^\s*\$\$\s*$')}

# Ausnahmen: ganze Dateien (eingefroren) und einzelne Ziele (nie im Repo).
AUSNAHME_DATEIEN = {
    'docs/history/STATUS_bis_2026-11-29.md': 'eingefroren, SHA-256 in docs/history/README.md',
    'docs/history/RUN_LOG_bis_2026-11-29.md': 'eingefroren, SHA-256 in docs/history/README.md',
}
AUSNAHME_ZIELE = {
    ('docs/fernziel/messung/KORANG4_SUCHE.md',
     '../../../scripts/fernziel/messung/out/korang4_2/korang4_B_highs.log'): 'Log nie im Repo',
    ('docs/fernziel/messung/KORANG4_SUCHE.md',
     '../../../scripts/fernziel/messung/out/korang4_2/korang4_lauf.log'): 'Log nie im Repo',
}


def md_dateien(wurzel):
    out = subprocess.run(['git', '-C', wurzel, 'ls-files', '-co', '--exclude-standard', '*.md'],
                         capture_output=True, text=True, check=True).stdout.split('\n')
    return sorted(p for p in out if p and os.path.exists(os.path.join(wurzel, p)))


def maskiere_code(zeile):
    return CODESPAN.sub(lambda m: m.group(1) + 'x' * len(m.group(2)) + m.group(1), zeile)


def ziele(text):
    """Liefert (zeilennummer, ziel) fuer alle Links ausserhalb von Code."""
    im_block = None
    im_mathe = None
    for nr, zeile in enumerate(text.split('\n'), 1):
        if im_block is None:
            if im_mathe is not None:
                if MATH_ZU[im_mathe].match(zeile):
                    im_mathe = None
                continue
            m = MATH_AUF.match(zeile)
            if m:
                im_mathe = m.group(1)
                continue
        m = FENCE.match(zeile)
        if m:
            if im_block is None:
                im_block = m.group(1)
            elif m.group(1) == im_block:
                im_block = None
            continue
        if im_block is not None:
            continue
        z = maskiere_code(zeile)
        for m in INLINE.finditer(z):
            yield nr, m.group(1)
        m = REFDEF.match(z)
        if m:
            yield nr, m.group(1)


def ist_relativ(ziel):
    return not (ziel.startswith('#') or SCHEME.match(ziel) or ziel.startswith('//'))


def aufloesen(wurzel, datei, ziel):
    if ziel.startswith('<') and ziel.endswith('>'):
        ziel = ziel[1:-1]
    pfad = unquote(ziel.split('#', 1)[0].split('?', 1)[0])
    if not pfad:
        return None
    if pfad.startswith('/'):
        return os.path.normpath(os.path.join(wurzel, pfad.lstrip('/')))
    return os.path.normpath(os.path.join(wurzel, os.path.dirname(datei), pfad))


def main():
    wurzel = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
    dateien = md_dateien(wurzel)
    n_links = 0
    tote = []
    ausgenommen = []
    for datei in dateien:
        with open(os.path.join(wurzel, datei), encoding='utf-8', errors='replace') as f:
            text = f.read()
        for nr, ziel in ziele(text):
            if not ist_relativ(ziel):
                continue
            abs_ziel = aufloesen(wurzel, datei, ziel)
            if abs_ziel is None:
                continue
            n_links += 1
            if not os.path.exists(abs_ziel):
                grund = AUSNAHME_DATEIEN.get(datei) or AUSNAHME_ZIELE.get((datei, ziel))
                if grund:
                    ausgenommen.append((datei, nr, ziel, grund))
                else:
                    tote.append((datei, nr, ziel))
    for datei, nr, ziel in tote:
        print(f'TOT {datei}:{nr}: {ziel}')
    je_datei = {}
    for datei, _, _, grund in ausgenommen:
        je_datei.setdefault((datei, grund), 0)
        je_datei[(datei, grund)] += 1
    for (datei, grund), n in sorted(je_datei.items()):
        print(f'AUSNAHME {datei}: {n} ({grund})')
    print(f'Dateien: {len(dateien)}, relative Links: {n_links}, '
          f'ausgenommen: {len(ausgenommen)}, tote relative Links: {len(tote)}')
    return 0 if not tote else 1


if __name__ == '__main__':
    sys.exit(main())
