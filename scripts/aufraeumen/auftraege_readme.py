#!/usr/bin/env python3
"""Erzeugt docs/fernziel/auftraege/README.md aus den Dateikoepfen.

Je Datei eine Zeile: Datum, Empfaenger, Ziel.
- Datum: erstes `TT.MM.JJJJ` bzw. `JJJJ-MM-TT` in den ersten 12 Zeilen; sonst
  Datum des ersten Commits der Datei (`git log --follow`), markiert mit `(git)`.
- Empfaenger: `Auftrag (X)` in der Ueberschrift, sonst `Ausfuehrung:`/`Modell:`/
  `Entwickler:`/`Fuer` im Kopf, sonst Dateiname (ChatGPT, Fable, Claude Code, ...).
- Ziel: Titel der Ueberschrift ohne Praefix `Auftrag ...:` und ohne Pfadangabe.
Nur Standardbibliothek.
"""
import os
import re
import subprocess
import sys

ORDNER = 'docs/fernziel/auftraege'
DATUM = re.compile(r'\b(\d{1,2})\.(\d{1,2})\.(20\d\d)\b|\b(20\d\d)-(\d\d)-(\d\d)\b')
MODELLE = [('CHATGPT', 'ChatGPT'), ('FABLE', 'Fable'), ('CLAUDECODE', 'Claude Code'),
           ('CODEX', 'Codex'), ('GEMINI', 'Gemini'), ('LEAN', 'Claude Code (Lean)')]
KOPFMODELLE = [(r'ChatGPT', 'ChatGPT'), (r'Fable', 'Fable'), (r'Claude Code', 'Claude Code'),
               (r'Codex', 'Codex'), (r'Gemini', 'Gemini'), (r'Neon', 'Neon'),
               (r'Sol\b|gpt-6', 'Sol'), (r'Astra', 'Astra')]


def git_datum(pfad):
    out = subprocess.run(['git', 'log', '--follow', '--format=%ad',
                          '--date=format:%d.%m.%Y', '--', pfad],
                         capture_output=True, text=True, check=True).stdout.split()
    return (out[-1] + ' (git)') if out else '—'


def datum(kopf, pfad):
    m = DATUM.search(kopf)
    if m:
        if m.group(1):
            return f'{int(m.group(1)):02d}.{int(m.group(2)):02d}.{m.group(3)}'
        return f'{m.group(6)}.{m.group(5)}.{m.group(4)}'
    return git_datum(pfad)


def empfaenger(titel, kopf, name):
    k = re.match(r'#\s*Auftrag\b[^:(]*\(([^)]*)\)', titel) or \
        re.match(r'#\s*Auftrag\s+(ChatGPT|Fable|Codex|Gemini|Claude Code)\b', titel)
    if k:
        gef = [n for rx, n in KOPFMODELLE if re.search(rx, k.group(1))]
        if gef:
            return ', '.join(dict.fromkeys(gef))
    m = re.search(r'\b(?:Ausführung|Modell|Entwickler|Gegenleser|Empfänger)\b\**\s*:\**\s*([^.;\n]+)', kopf) or \
        re.search(r'\bFür ([^.;\n]+)', kopf)
    if m:
        text = m.group(1)
        gef = [n for rx, n in KOPFMODELLE if re.search(rx, text)]
        if gef:
            return ', '.join(dict.fromkeys(gef))
    for token, n in MODELLE:
        if token in name:
            return n
    gef = [n for rx, n in KOPFMODELLE if re.search(rx, titel)]
    if gef:
        return ', '.join(dict.fromkeys(gef))
    if m:
        return m.group(1).strip().strip('*').strip()[:60]
    return '—'


def ziel(titel):
    t = re.sub(r'^#\s*', '', titel).strip()
    t = re.sub(r'\s*\(`?docs/[^)]*`?\)\s*$', '', t)
    t = re.sub(r'^Auftrag\b[^:]*:\s*', '', t)
    return t.replace('|', '\\|').strip() or '—'


def main():
    wurzel = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True,
                            text=True, check=True).stdout.strip()
    os.chdir(wurzel)
    namen = sorted(n for n in os.listdir(ORDNER) if n.startswith('AUFTRAG_') and n.endswith('.md'))
    zeilen = []
    for n in namen:
        pfad = os.path.join(ORDNER, n)
        with open(pfad, encoding='utf-8') as f:
            kopfzeilen = f.read().split('\n')[:12]
        titel = next((z for z in kopfzeilen if z.startswith('#')), kopfzeilen[0])
        kopf = '\n'.join(kopfzeilen)
        zeilen.append(f'| [`{n}`]({n}) | {datum(kopf, pfad)} | {empfaenger(titel, kopf, n)} | {ziel(titel)} |')
    text = ['# Archiv der Aufträge (`docs/fernziel/auftraege/`)', '',
            f'Eine Zeile je Auftrag ({len(namen)} Dateien), erzeugt mit '
            '[`scripts/aufraeumen/auftraege_readme.py`](../../../scripts/aufraeumen/auftraege_readme.py) '
            'aus den Dateiköpfen. Datum aus dem Kopf; fehlt es dort, Datum des ersten Commits '
            '(markiert „(git)“). Empfänger aus der Überschrift „Auftrag (X)“, sonst aus der Angabe '
            '„Ausführung“/„Modell“/„Entwickler“/„Für“ im Kopf, sonst aus dem Dateinamen; „—“ = nicht angegeben. Ziel ist die Überschrift ohne Vorsilbe. Die Dateien lagen bis '
            '14.12.2026 direkt in `docs/fernziel/` (Umzug mit `git mv`, Inhalt bis auf Links unverändert).',
            '', '| Datei | Datum | Empfänger | Ziel |', '|---|---|---|---|'] + zeilen + ['']
    with open(os.path.join(ORDNER, 'README.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(text))
    print(f'{len(namen)} Zeilen')


if __name__ == '__main__':
    sys.exit(main())
