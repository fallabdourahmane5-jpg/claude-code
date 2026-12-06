# -*- coding: utf-8 -*-
"""Section « Chiffres à retenir » : ajout des chapitres 7 et 8 de deuxième année.

La section porte sa charge dans `var D = {...};` au sein du bloc
<script id="eco-chiffres">. On la relit, on y ajoute les deux chapitres avec
leurs chiffres prioritaires et complémentaires, puis on la réécrit au format
d'origine.
"""

import json
import sys

import chif_f
import titres_ch2728

SRC = sys.argv[1] if len(sys.argv) > 1 else 'app_v231_visu.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v231_chif.html'

LIB = {'27': '2ᵉ année — Chapitre 7', '28': '2ᵉ année — Chapitre 8'}
TITRES = {'27': 'L’évolution du système monétaire international depuis le XIXe siècle',
          '28': 'Constitution et fonctionnement du marché mondial des capitaux'}

s = open(SRC, encoding='utf-8').read()

i = s.find('id="eco-chiffres"')
assert i > 0, 'section « Chiffres à retenir » introuvable'
j = s.find('var D = ', i)
assert j > 0, 'charge D introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var D = '):].rstrip()
assert brut.endswith(';')
D = json.loads(brut[:-1])
assert json.dumps(D, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la charge ne se réécrit pas à l’identique'

assert '27' not in D['ch'] and '28' not in D['ch'], 'chapitre déjà présent'
avant = sum(len(v['p']) + len(v['c']) for v in D['ch'].values())
print('chiffres lus : %d sur %d chapitres' % (avant, len(D['ch'])))

T = titres_ch2728.T
ajoutes = 0
for c in ('27', '28'):
    src = chif_f.CH[c]
    bloc = {'p': [], 'c': []}
    for imp, liste in (('p', src['prio']), ('c', src['comp'])):
        for rang, x in enumerate(liste, 1):
            cle = '%s%s%d' % (c, imp, rang)
            titre = T.get(cle)
            assert titre, ('titre manquant', cle)
            assert ' : ' in titre, ('titre sans valeur annoncée', cle)
            y = {'v': x['v'], 'u': x['u'], 'nat': x['nat'], 'z': x['z'],
                 'p': x['p'], 's': x['s'], 'd': x['d'], 'q': x['q'],
                 'k': list(x['k']), 't': titre}
            bloc[imp].append(y)
            ajoutes += 1
    D['ch'][c] = bloc
    D['lib'][c] = LIB[c]
    D['titres'][c] = TITRES[c]
    assert c not in D['ordre']
    D['ordre'].append(c)

# tous les titres fournis doivent avoir servi : aucun chiffre oublié
attendus = set()
for c in ('27', '28'):
    for imp, liste in (('p', chif_f.CH[c]['prio']), ('c', chif_f.CH[c]['comp'])):
        for rang in range(1, len(liste) + 1):
            attendus.add('%s%s%d' % (c, imp, rang))
inutiles = sorted(set(T) - attendus)
assert not inutiles, 'titres sans chiffre correspondant : %s' % inutiles

neuf = 'var D = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';'
s = s[:j] + neuf + s[k:]

open(DST, 'w', encoding='utf-8').write(s)
total = sum(len(v['p']) + len(v['c']) for v in D['ch'].values())
print('chiffres écrits : %d sur %d chapitres (%d ajoutés)'
      % (total, len(D['ch']), ajoutes))
print('  ch.27 : %d prioritaires, %d complémentaires'
      % (len(D['ch']['27']['p']), len(D['ch']['27']['c'])))
print('  ch.28 : %d prioritaires, %d complémentaires'
      % (len(D['ch']['28']['p']), len(D['ch']['28']['c'])))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s) / 1048576))
