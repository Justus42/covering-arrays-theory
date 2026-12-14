#!/usr/bin/env python3
"""Verschiebt Dateien mit `git mv` und zieht alle Links in .md-Dateien nach.

Aufruf:
  python3 scripts/aufraeumen/verschiebe_und_verlinke.py ZIELORDNER DATEI...
  python3 scripts/aufraeumen/verschiebe_und_verlinke.py --nur-sha ALT NEU

Modus 1: jede DATEI (Repo-Pfad) wird nach ZIELORDNER verschoben. Danach wird in
jeder .md-Datei des Repos jedes relative Linkziel neu berechnet, wenn die Datei
selbst oder ihr Ziel verschoben wurde (Anker und Query bleiben). Absolute Links
`github.com/Justus42/covering-arrays-theory/(blob|tree|raw)/main/<pfad>` und
`raw.githubusercontent.com/Justus42/covering-arrays-theory/main/<pfad>` auf
verschobene Dateien bekommen den neuen Pfad. Links an einen festen Commit
bleiben unveraendert (sie bleiben gueltig).

Modus 2 (--nur-sha): ersetzt in Linkzielen das Praefix
`.../blob/ALT/` durch `.../blob/NEU/` (z. B. Branch -> Commit-SHA).

Nur Linkziele ausserhalb von Codebloecken und Codespannen werden geaendert.
Ausgabe: Zahl der geaenderten Links je Datei und gesamt. Nur Standardbibliothek.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import linkpruefer as lp  # noqa: E402

REPO_URL = re.compile(
    r'^(https?://(?:www\.)?github\.com/Justus42/covering-arrays-theory/(?:blob|tree|raw)/main/'
    r'|https?://raw\.githubusercontent\.com/Justus42/covering-arrays-theory/main/)([^#?]*)(.*)$',
    re.IGNORECASE)


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, check=True).stdout


def neues_ziel(ziel, datei_alt, datei_neu, umzug):
    """Gibt das neue Linkziel zurueck oder None, wenn nichts zu aendern ist."""
    m = REPO_URL.match(ziel)
    if m:
        pfad = m.group(2)
        if pfad in umzug:
            return m.group(1) + umzug[pfad] + m.group(3)
        return None
    if not lp.ist_relativ(ziel):
        return None
    eckig = ziel.startswith('<') and ziel.endswith('>')
    roh = ziel[1:-1] if eckig else ziel
    pfadteil = re.split(r'[#?]', roh, maxsplit=1)[0]
    rest = roh[len(pfadteil):]
    if not pfadteil:
        return None
    if pfadteil.startswith('/'):
        alt_abs = os.path.normpath(pfadteil.lstrip('/'))
    else:
        alt_abs = os.path.normpath(os.path.join(os.path.dirname(datei_alt), pfadteil))
    neu_abs = umzug.get(alt_abs, alt_abs)
    if neu_abs == alt_abs and datei_neu == datei_alt:
        return None
    if pfadteil.startswith('/'):
        neu = '/' + neu_abs
    else:
        neu = os.path.relpath(neu_abs, os.path.dirname(datei_neu) or '.')
        if pfadteil.endswith('/') and not neu.endswith('/'):
            neu += '/'
    neu = neu + rest
    if neu == roh:
        return None
    return '<' + neu + '>' if eckig else neu


def umschreiben(text, ersetze):
    """Ersetzt Linkziele zeilenweise; ersetze(ziel) -> neues Ziel oder None."""
    zeilen = text.split('\n')
    n = 0
    code_zeilen = set()
    im_block = None
    for i, zeile in enumerate(zeilen):
        m = lp.FENCE.match(zeile)
        if m:
            if im_block is None:
                im_block = m.group(1)
            elif m.group(1) == im_block:
                im_block = None
            code_zeilen.add(i)
            continue
        if im_block is not None:
            code_zeilen.add(i)
    for i, zeile in enumerate(zeilen):
        if i in code_zeilen:
            continue
        maske = lp.maskiere_code(zeile)
        treffer = [(m.start(1), m.end(1)) for m in lp.INLINE.finditer(maske)]
        m = lp.REFDEF.match(maske)
        if m:
            treffer.append((m.start(1), m.end(1)))
        for a, b in sorted(treffer, reverse=True):
            neu = ersetze(zeile[a:b])
            if neu is not None:
                zeile = zeile[:a] + neu + zeile[b:]
                n += 1
        zeilen[i] = zeile
    return '\n'.join(zeilen), n


def main():
    args = sys.argv[1:]
    wurzel = git('rev-parse', '--show-toplevel').strip()
    os.chdir(wurzel)
    if args and args[0] == '--nur-sha':
        alt, neu = args[1], args[2]
        praefix_alt = f'github.com/Justus42/covering-arrays-theory/blob/{alt}/'
        praefix_neu = f'github.com/Justus42/covering-arrays-theory/blob/{neu}/'
        ersetze = lambda z: z.replace(praefix_alt, praefix_neu) if praefix_alt in z else None  # noqa: E731
        umzug, rueck = {}, {}
    else:
        zielordner = args[0].rstrip('/')
        quellen = [os.path.normpath(p) for p in args[1:]]
        umzug = {q: os.path.join(zielordner, os.path.basename(q)) for q in quellen}
        os.makedirs(zielordner, exist_ok=True)
        for q, z in umzug.items():
            git('mv', q, z)
        rueck = {z: q for q, z in umzug.items()}
        ersetze = None
    gesamt = 0
    for datei in lp.md_dateien(wurzel):
        with open(datei, encoding='utf-8') as f:
            text = f.read()
        if ersetze is None:
            datei_alt = rueck.get(datei, datei)
            text_neu, n = umschreiben(text, lambda z: neues_ziel(z, datei_alt, datei, umzug))
        else:
            text_neu, n = umschreiben(text, ersetze)
        if n:
            with open(datei, 'w', encoding='utf-8') as f:
                f.write(text_neu)
            print(f'{n:4d}  {datei}')
            gesamt += n
    print(f'verschoben: {len(umzug)}, geaenderte Links: {gesamt}')


if __name__ == '__main__':
    main()
