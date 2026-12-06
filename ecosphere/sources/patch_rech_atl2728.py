# -*- coding: utf-8 -*-
"""Recherche : indexation des entrées d'Atlas des chapitres 27 et 28.

L'index de la section « Recherche » porte une copie compacte des entrées de
l'Atlas (`D.atl`). Les entrées ajoutées à l'Atlas doivent y être recopiées,
sans quoi elles ne sont pas trouvables depuis la Recherche.
"""

import io
import json
import sys

import atlas2728

SRC = sys.argv[1] if len(sys.argv) > 1 else 'app_v231_rech.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v231_rech2.html'

s = io.open(SRC, encoding='utf-8').read()

i = s.find('id="eco-recherche-v218"')
assert i > 0, 'bloc Recherche introuvable'
j = s.find('var D = ', i)
assert j > 0, 'charge D introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var D = '):].rstrip()
assert brut.endswith(';')
D = json.loads(brut[:-1])
assert json.dumps(D, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la charge ne se réécrit pas à l’identique'

avant = len(D['atl'])
deja = {(x['c'], x['n'], x['t']) for x in D['atl']}
print('index lu : %d entrées d’Atlas' % avant)

ajout = 0
for x in atlas2728.ENTREES:
    c = str(x['ch'])
    assert c in ('27', '28'), c
    cle = (c, x['n'], x['ti'])
    if cle in deja:
        continue
    D['atl'].append({'c': c, 'n': x['n'], 't': x['ti'], 'd': '',
                     'no': list(x['no'])})
    deja.add(cle)
    ajout += 1

par = {}
for x in D['atl']:
    par[x['c']] = par.get(x['c'], 0) + 1
assert par.get('27') and par.get('28'), par
for c in ('27', '28'):
    for x in D['atl']:
        if x['c'] == c:
            assert x['n'] and x['t'] and x['no'], x

neuf = 'var D = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';'
for interdit in ('</script>', '<script'):
    assert interdit not in neuf, 'la charge contient une balise de script'
s = s[:j] + neuf + s[k:]

io.open(DST, 'w', encoding='utf-8').write(s)
print('index écrit : %d entrées d’Atlas (%d ajoutées)' % (len(D['atl']), ajout))
print('  ch.27 : %d · ch.28 : %d' % (par['27'], par['28']))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
