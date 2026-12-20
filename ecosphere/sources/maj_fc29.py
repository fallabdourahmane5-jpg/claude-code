# -*- coding: utf-8 -*-
"""Remplace la banque de flashcards par celle qui comprend le chapitre 9 de
deuxième année (clé 29).

Seule la charge `var FX = {...};` de la couche v227 est réécrite : le moteur
et le style de la section restent ceux qui sont déjà posés.
"""

import io
import json
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v238.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238_fc.html'
BANQUE = sys.argv[3] if len(sys.argv) > 3 else 'flashcards.json'

TITRE29 = 'L’intégration européenne'

s = io.open(SRC, encoding='utf-8').read()

i = s.find('<script id="eco-flashcards-v227">')
assert i > 0, 'couche des flashcards introuvable'
j = s.find('var FX = ', i)
assert j > 0, 'banque FX introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var FX = '):].rstrip()
assert brut.endswith(';')
FX = json.loads(brut[:-1])
assert json.dumps(FX, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la banque ne se réécrit pas à l’identique'

avant = {}
for c in FX['cartes']:
    avant[str(c['ch'])] = avant.get(str(c['ch']), 0) + 1
print('banque lue : %d cartes · %d chapitres' % (len(FX['cartes']), len(avant)))
assert '29' not in avant, 'chapitre 29 déjà présent'

B = json.load(io.open(BANQUE, encoding='utf-8'))
apres = {}
for c in B['cartes']:
    apres[str(c['ch'])] = apres.get(str(c['ch']), 0) + 1

# aucun chapitre déjà posé ne doit perdre de carte
for ch, n in sorted(avant.items(), key=lambda x: int(x[0])):
    assert ch in apres, 'chapitre perdu : ' + ch
    assert apres[ch] >= n, (ch, n, apres[ch])
assert apres.get('29', 0) >= 150, apres.get('29', 0)

an = {}
for c in B['cartes']:
    an[c['ch']] = c['an']
titres = dict(FX['titres'])
titres['29'] = TITRE29
for ch in apres:
    assert ch in titres, 'titre manquant : ' + ch

charge = {'cartes': B['cartes'], 'an': an, 'titres': titres,
          'bilans': B.get('bilans') or []}
neuf = 'var FX = ' + json.dumps(charge, ensure_ascii=False,
                                separators=(',', ':')) + ';'
for interdit in ('</script>', '<script'):
    assert interdit not in neuf, 'la charge contient une balise de script'
assert json.loads(neuf[len('var FX = '):-1]) == charge

s = s[:j] + neuf + s[k:]
io.open(DST, 'w', encoding='utf-8').write(s)

print('banque écrite : %d cartes · %d chapitres (%+d cartes)'
      % (len(B['cartes']), len(apres), len(B['cartes']) - len(FX['cartes'])))
print('  ch.29 : %d cartes · année %s' % (apres['29'], an['29']))
print('%s -> %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
