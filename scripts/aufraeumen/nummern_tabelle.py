#!/usr/bin/env python3
"""Liest die Urteilsnummern Nr. 1-170 aus den drei Abnahmedateien und gibt
eine Markdown-Tabelle `Nr. | Nachtrag (Abschnitt) | Datei` aus.

Quellen (Pfade relativ zu docs/fernziel/):
- R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md  (Nr. 1-22, Urteilsliste)
- R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md     (Nr. 23-59, Abschnitte 1, 5-12)
- R3_TQ_ZT_ABNAHME_CLAUDE.md              (Nr. 58, 60-170, Kopf und Nachtrag 1-38)
Gezaehlt wird jede Tabellenzeile, deren erste Spalte eine Nummer traegt
(auch `61a`, `137′`, `R3 (Nr. 60)`), sowie Aufzaehlungspunkte, die mit
`**Nr. X` bzw. `**Nr. X–Y` beginnen. Nur Standardbibliothek.
"""
import os
import re
import sys
from collections import OrderedDict

BASIS = 'docs/fernziel'
QUELLEN = ['R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md', 'R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md',
           'R3_TQ_ZT_ABNAHME_CLAUDE.md']
ZEILE = re.compile(r'^\|\s*(?:\S+ \(Nr\. )?(\d+)([a-z]?′?)\)?\s*\|')
PROSA = re.compile(r'^\s*[-*]\s*\*\*Nr\. (\d+)(?:–(\d+))?')


def abschnitt(datei, kopf, nachtrag_zaehler):
    if datei.startswith('R3_TQ_ABNAHME_TEILPERM'):
        return 'Urteilsliste'
    if datei.startswith('R3_TQ_SYNTHESE'):
        m = re.match(r'##\s+(\d+)\.', kopf)
        return f'§{m.group(1)}' if m else kopf
    m = re.match(r'##\s+Nachtrag (\d+),', kopf)
    if m:
        return f'Nachtrag {m.group(1)}'
    if re.match(r'##\s+Nachtrag 11\.12\.', kopf):
        return 'Nachtrag 1'
    if re.match(r'##\s+Urteile', kopf):
        return 'Kopf (Urteile)'
    return kopf.lstrip('# ').strip()


def main():
    os.chdir(sys.argv[1] if len(sys.argv) > 1 else '.')
    fund = OrderedDict()   # label -> [(datei, abschnitt)]
    for datei in QUELLEN:
        kopf = ''
        with open(os.path.join(BASIS, datei), encoding='utf-8') as f:
            for zeile in f:
                if zeile.startswith('## '):
                    kopf = zeile.strip()
                    continue
                labels = []
                m = ZEILE.match(zeile)
                if m:
                    labels.append(m.group(1) + m.group(2))
                m = PROSA.match(zeile)
                if m:
                    a = int(m.group(1))
                    b = int(m.group(2) or a)
                    labels += [str(x) for x in range(a, b + 1)]
                for lab in labels:
                    if not 1 <= int(re.match(r'\d+', lab).group()) <= 170:
                        continue
                    eintrag = (datei, abschnitt(datei, kopf, None))
                    fund.setdefault(lab, [])
                    if eintrag not in fund[lab]:
                        fund[lab].append(eintrag)

    def schluessel(lab):
        m = re.match(r'(\d+)(.*)', lab)
        return (int(m.group(1)), m.group(2))

    fehlend = [n for n in range(1, 171) if str(n) not in fund]
    print('| Nr. | Nachtrag bzw. Abschnitt | Datei |')
    print('|---|---|---|')
    for lab in sorted(fund, key=schluessel):
        je_datei = OrderedDict()
        for datei, ab in fund[lab]:
            je_datei.setdefault(datei, []).append(ab)
        orte = '; '.join(', '.join(abs_) for abs_ in je_datei.values())
        dateien = ', '.join(f'[`{d}`]({d})' for d in je_datei)
        print(f'| {lab} | {orte} | {dateien} |')
    print(f'\nFEHLEND: {fehlend}', file=sys.stderr)


if __name__ == '__main__':
    main()
