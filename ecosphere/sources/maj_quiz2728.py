# -*- coding: utf-8 -*-
"""Ajoute les chapitres 27 et 28 à la banque du quiz (couche v223).

La banque est une charge compacte `var BQ = {...};` placée dans le bloc
<script id="eco-quiz-v223">. On la relit, on y insère les sous-parties et les
questions des deux nouveaux chapitres, puis on la réécrit au format d'origine.
"""

import io
import json
import sys

import don78_sp

SRC = sys.argv[1] if len(sys.argv) > 1 else 'app_v231_visu.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v231_quiz.html'
BANQUE = sys.argv[3] if len(sys.argv) > 3 else 'quiz_2728.json'

s = io.open(SRC, encoding='utf-8').read()

# le moteur énumère les chapitres dans un ordre fixe : sans cette retouche,
# les deux nouveaux chapitres ne sont pas proposés dans les filtres. La liste
# est réécrite d'abord, car la charge BQ est relue ensuite par position.
ORDRE_AV = ("var ORDRE_CH = ['1','2','3','4','5','6','7','8','9','10',\n"
            "                '21','22','23','24','25','26'];")
ORDRE_AP = ("var ORDRE_CH = ['1','2','3','4','5','6','7','8','9','10',\n"
            "                '21','22','23','24','25','26','27','28'];")
i = s.find('<script id="eco-quiz-v223">')
assert i > 0, 'couche du quiz introuvable'
fin = s.find('\n</script>', i)
assert fin > i, 'fin de la couche du quiz introuvable'
bloc = s[i:fin]
assert bloc.count(ORDRE_AV) == 1, \
    'liste ORDRE_CH introuvable dans la couche (%d)' % bloc.count(ORDRE_AV)
s = s[:i] + bloc.replace(ORDRE_AV, ORDRE_AP) + s[fin:]
print('ordre des chapitres du quiz : 16 -> 18')

i = s.find('<script id="eco-quiz-v223">')
j = s.find('var BQ = ', i)
assert j > 0, 'banque BQ introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var BQ = '):].rstrip()
assert brut.endswith(';')
BQ = json.loads(brut[:-1])
assert json.dumps(BQ, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la banque ne se réécrit pas à l’identique'

Q = json.load(io.open(BANQUE, encoding='utf-8'))
assert sorted(Q) == ['27', '28'], sorted(Q)

print('banque lue : v%s · %d chapitres · %d questions'
      % (BQ['v'], len(BQ['sp']), len(BQ['q'])))

for ch in ('27', '28'):
    assert ch not in BQ['sp'], 'chapitre déjà présent : ' + ch
    assert not any(str(q['ch']) == ch for q in BQ['q']), ch

ids = {q['id'] for q in BQ['q']}
avant = len(BQ['q'])

for ch in ('27', '28'):
    sp = [{'cle': x['cle'], 'lib': x['lib'], 'a': x['a'], 'b': x['b'],
           'partie': x['partie']} for x in don78_sp.SP[ch]]
    # les intervalles doivent couvrir le chapitre sans trou ni recouvrement
    assert sp[0]['a'] == 0, ch
    for p, s2 in zip(sp, sp[1:]):
        assert p['b'] == s2['a'], (ch, p['cle'], s2['cle'])
    cles = {x['cle'] for x in sp}
    BQ['sp'][ch] = sp

    lot = Q[ch]
    for q in lot:
        assert str(q['ch']) == ch, (q['id'], q['ch'])
        assert q['id'] not in ids, q['id']
        assert q['sp'] in cles, (q['id'], q['sp'])
        assert q['niv'] in ('connaitre', 'comprendre', 'appliquer', 'raisonner'), q['niv']
        assert q['type'] in ('qcm', 'qcmm', 'vf', 'assoc', 'ordre', 'courte'), q['type']
        ids.add(q['id'])
        BQ['q'].append(q)
    print('  ch.%s : %d sous-parties · %d questions' % (ch, len(sp), len(lot)))

neuf = 'var BQ = ' + json.dumps(BQ, ensure_ascii=False, separators=(',', ':')) + ';'
for interdit in ('</script>', '<script'):
    assert interdit not in neuf, 'la charge contient une balise de script'
s = s[:j] + neuf + s[k:]

io.open(DST, 'w', encoding='utf-8').write(s)
print('banque écrite : %d chapitres · %d questions (%d ajoutées)'
      % (len(BQ['sp']), len(BQ['q']), len(BQ['q']) - avant))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
