# -*- coding: utf-8 -*-
"""Remplace la banque de flashcards de la couche v227 par la banque
reconstruite, qui comprend les chapitres 27 et 28.

Seule la charge `var FX = {...};` est réécrite : le moteur et le style de la
section restent ceux qui sont déjà posés dans l'application.
"""

import io
import json
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else 'app_v231_quiz.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v231_fc.html'
BANQUE = sys.argv[3] if len(sys.argv) > 3 else 'flashcards.json'

TITRES_NEUFS = {
    '27': 'L’évolution du système monétaire international depuis le XIXe siècle',
    '28': 'Constitution et fonctionnement du marché mondial des capitaux',
}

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
assert '27' not in avant and '28' not in avant, 'chapitres déjà présents'

B = json.load(io.open(BANQUE, encoding='utf-8'))
apres = {}
for c in B['cartes']:
    apres[str(c['ch'])] = apres.get(str(c['ch']), 0) + 1

# la banque reconstruite doit contenir tous les chapitres déjà posés, sans en
# perdre aucune carte, et les deux nouveaux chapitres
for ch, n in sorted(avant.items(), key=lambda x: int(x[0])):
    assert ch in apres, 'chapitre perdu : ' + ch
    assert apres[ch] >= n, (ch, n, apres[ch])
for ch in ('27', '28'):
    assert apres.get(ch, 0) >= 150, (ch, apres.get(ch, 0))

an = {}
for c in B['cartes']:
    an[c['ch']] = c['an']
titres = dict(FX['titres'])
titres.update(TITRES_NEUFS)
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
for ch in ('27', '28'):
    print('  ch.%s : %d cartes · année %s' % (ch, apres[ch], an[ch]))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
