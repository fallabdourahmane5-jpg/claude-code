# -*- coding: utf-8 -*-
"""Pose la section « Assistant IA » entièrement hors ligne.

La couche ne contient que du code : la base de connaissances est reconstruite
dans la page à partir de ce que l'application contient déjà, donc le fichier
ne grossit pas des contenus qu'il porte en double. Seule exception, la table
des titres de chaque chapitre : le rang d'un titre dans la page donne le
numéro du bloc à viser, et c'est ce qui permet aux renvois de tomber juste.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, '..')

SRCF = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SRC, '..', 'versions',
                                                          'app_v234.html')
DST = sys.argv[2] if len(sys.argv) > 2 else os.path.join(SRC, '..', 'versions',
                                                         'app_v236.html')

s = open(SRCF, encoding='utf-8').read()
assert '<script id="eco-assistant-hors-ligne"' not in s, 'la couche est déjà posée'
assert '<script id="eco-assistant-ia"' not in s, \
    'la couche en ligne est présente : partir de app_v234.html'

blocs = json.load(open(os.path.join(SRC, 'blocs_bruts.json'), encoding='utf-8'))
HEAD = {ch: [i for i, b in enumerate(bl) if b.get('g') in ('h2', 'h3', 'h4')]
        for ch, bl in blocs.items()}

css = open(os.path.join(ICI, 'ia2_front.css'), encoding='utf-8').read()
morceaux = ['ia2_noyau.js', 'ia2_analyse.js', 'ia2_redaction.js',
            'ia2_moteur.js', 'ia2_front.js']
js = '\n'.join(open(os.path.join(ICI, m), encoding='utf-8').read()
               for m in morceaux)

couche = (
    '\n<style id="eco-assistant-hors-ligne-style">\n' + css + '\n</style>\n'
    '<script id="eco-assistant-hors-ligne">\n'
    '(function(){\n'
    'window.__ECO_IA_HEAD = ' + json.dumps(HEAD, separators=(',', ':')) + ';\n'
    + js + '\n})();\n</script>\n'
)

i = s.rfind('</body>')
assert i > 0, '</body> introuvable'
s = s[:i] + couche + s[i:]

open(DST, 'w', encoding='utf-8').write(s)
print('titres indexés : %d sur %d chapitres'
      % (sum(len(v) for v in HEAD.values()), len(HEAD)))
print('couche ajoutée : %.1f Ko (dont %.1f Ko de code)'
      % (len(couche) / 1024, (len(css) + len(js)) / 1024))
print('%s → %s (%.1f Mo)' % (os.path.basename(SRCF), os.path.basename(DST),
                             os.path.getsize(DST) / 1048576))
