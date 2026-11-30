# -*- coding: utf-8 -*-
"""Remplace le moteur et le style de la section « Quiz IA » dans une
application déjà construite, en conservant la banque de questions telle
qu'elle y est posée (elle n'est pas relue depuis le disque).
"""

import re
import sys

SRC = sys.argv[1]
DST = sys.argv[2]
JS = sys.argv[3] if len(sys.argv) > 3 else 'quiz223.js'
CSS = sys.argv[4] if len(sys.argv) > 4 else 'quiz223.css'

s = open(SRC, encoding='utf-8').read()

ouv = '<script id="eco-quiz-v223">\n'
i = s.find(ouv)
assert i > 0, 'couche du quiz introuvable'
j = s.find('\n</script>', i)
assert j > i, 'fin de la couche du quiz introuvable'
ancien = s[i + len(ouv):j]

charge = None
for ligne in ancien.split('\n'):
    if ligne.startswith('var BQ = ') and ligne.endswith(';'):
        charge = ligne
        break
assert charge, 'banque de questions introuvable dans la couche'

js = open(JS, encoding='utf-8').read()
assert '/* __PAYLOAD__ */' in js
js = js.replace('/* __PAYLOAD__ */', charge, 1)
for interdit in ('</script>', '<script'):
    assert interdit not in charge, 'la charge contient une balise de script'

s = s[:i + len(ouv)] + js + s[j:]

ouvs = '<style id="eco-quiz-v223-style">\n'
a = s.find(ouvs)
assert a > 0, 'style du quiz introuvable'
b = s.find('\n</style>', a)
assert b > a, 'fin du style du quiz introuvable'
css = open(CSS, encoding='utf-8').read()
s = s[:a + len(ouvs)] + css + s[b:]

open(DST, 'w', encoding='utf-8').write(s)
print('moteur remplacé : %.0f Ko, style %.0f Ko, banque conservée %.1f Mo'
      % ((len(js.encode()) - len(charge.encode())) / 1024,
         len(css.encode()) / 1024, len(charge.encode()) / 1048576))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode()) / 1048576))
