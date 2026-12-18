# -*- coding: utf-8 -*-
"""Ajoute la section « Assistant IA » à l'application.

La couche injectée contient la feuille de style, le moteur du chat, et la
table des titres de chaque chapitre : le rang d'un titre dans la page donne
le numéro du bloc à viser, ce qui permet au bouton « Demander à l'IA » placé
sur un titre de transmettre le passage exact.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, '..')

SRCF = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SRC, '..', 'versions',
                                                          'app_v234.html')
DST = sys.argv[2] if len(sys.argv) > 2 else os.path.join(SRC, '..', 'versions',
                                                         'app_v235.html')

s = open(SRCF, encoding='utf-8').read()
assert '<script id="eco-assistant-ia"' not in s, 'la couche est déjà posée'

blocs = json.load(open(os.path.join(SRC, 'blocs_bruts.json'), encoding='utf-8'))
rech = json.load(open(os.path.join(ICI, 'rech.json'), encoding='utf-8'))

HEAD = {ch: [i for i, b in enumerate(bl) if b.get('g') in ('h2', 'h3', 'h4')]
        for ch, bl in blocs.items()}
LIBCH = {k: v['l'] for k, v in rech['ch'].items()}

css = open(os.path.join(ICI, 'ia_front.css'), encoding='utf-8').read()
js = open(os.path.join(ICI, 'ia_front.js'), encoding='utf-8').read()

couche = (
    '\n<style id="eco-assistant-ia-style">\n' + css + '\n</style>\n'
    '<script id="eco-assistant-ia">\n'
    'window.__ECO_IA_HEAD = ' + json.dumps(HEAD, separators=(',', ':')) + ';\n'
    'window.__ECO_IA_LIBCH = ' + json.dumps(LIBCH, ensure_ascii=False,
                                            separators=(',', ':')) + ';\n'
    + js + '\n</script>\n'
)

i = s.rfind('</body>')
assert i > 0, '</body> introuvable'
s = s[:i] + couche + s[i:]

open(DST, 'w', encoding='utf-8').write(s)
print('titres indexés : %d sur %d chapitres'
      % (sum(len(v) for v in HEAD.values()), len(HEAD)))
print('couche ajoutée : %.1f Ko' % (len(couche) / 1024))
print('%s → %s (%.1f Mo)' % (os.path.basename(SRCF), os.path.basename(DST),
                             os.path.getsize(DST) / 1048576))
