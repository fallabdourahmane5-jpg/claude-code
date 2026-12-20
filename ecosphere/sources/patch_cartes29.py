# -*- coding: utf-8 -*-
"""Ajoute le chapitre 9 de deuxième année à la section « Cartes » (v232).

La couche de la section est déjà posée : elle embarque ses données sous la
forme « var CM = {...}; ». On remplace exactement cette charge par celle que
cm_monter.py vient de régénérer, sans toucher au moteur ni au style.
"""

import io
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v238.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238b.html'
DATA = sys.argv[3] if len(sys.argv) > 3 else 'cm_data.json'

s = io.open(os.path.join(ICI, SRC), encoding='utf-8').read()

i = s.find('id="eco-cartes-v232"')
assert i > 0, 'couche Cartes introuvable'
j = s.find('var CM = ', i)
assert j > 0, 'charge CM introuvable'
k = s.find('var CH = CM.ch', j)
assert k > j, 'fin de la charge introuvable'
ancienne = s[j:k].rstrip()
assert ancienne.endswith('};'), repr(ancienne[-40:])

avant = json.loads(ancienne[len('var CM = '):-1])
assert '29' not in avant['ch'], 'le chapitre 29 est déjà posé'

D = json.load(io.open(os.path.join(ICI, DATA), encoding='utf-8'))
assert '29' in D['ch'], 'le chapitre 29 manque dans les données régénérées'
assert D['ord'][-1] == '29', D['ord'][-1]
# les chapitres déjà posés ne doivent pas changer
for c, v in avant['ch'].items():
    assert D['ch'].get(c) == v, 'le chapitre %s a été modifié' % c

charge = 'var CM = ' + json.dumps(D, ensure_ascii=False,
                                  separators=(',', ':')) + ';'
for mot in ('</script>', '<script'):
    assert mot not in charge, 'la charge contient une balise de script'
assert json.loads(charge[len('var CM = '):-1]) == D

s = s[:j] + charge + s[j:][len(ancienne):]
io.open(os.path.join(ICI, DST), 'w', encoding='utf-8').write(s)

c9 = D['ch']['29']
print('chapitre 29 ajouté : %d branches · %d sous-branches · %d schémas'
      % (len(c9['br']), sum(len(b.get('e') or []) for b in c9['br']), len(c9['sc'])))
print('charge : %.0f Ko -> %.0f Ko'
      % (len(ancienne.encode()) / 1024, len(charge.encode()) / 1024))
print('%s -> %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
