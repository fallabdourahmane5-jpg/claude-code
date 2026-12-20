# -*- coding: utf-8 -*-
"""Assemble la banque de quiz du chapitre 9 de deuxième année (clé 29).

Reprend les conventions de la banque des chapitres 27 et 28 :
  - pour un QCM, `why` ne justifie que les propositions fausses, dans leur
    ordre d'apparition ; pour un QCM à réponses multiples, chaque proposition
    porte sa justification ;
  - la position de la bonne réponse des QCM est répartie entre A, B, C et D
    par `q_base.equilibrer`, qui permute les propositions en bloc et réindexe
    les justifications.
Écrit `quiz_29.json`.
"""
import collections
import io
import json

import don29_quiz_a
import don29_quiz_b
import don29_quiz_c
from don29_sp import SP
from q_base import equilibrer

NIVEAUX = ('connaitre', 'comprendre', 'appliquer', 'raisonner')
TYPES = ('qcm', 'qcmm', 'vf', 'assoc', 'ordre', 'courte')

Q = don29_quiz_a.Q + don29_quiz_b.Q + don29_quiz_c.Q
BORNES = {s['cle']: (s['a'], s['b']) for s in SP['29']}
BLOCS = json.load(io.open('blocs_bruts.json', encoding='utf-8'))['29']

# ------------------------------------------------------- mise aux conventions
for q in Q:
    if q['type'] == 'qcm':
        assert len(q['why']) == len(q['opts']), q['id']
        q['why'] = [w for i, w in enumerate(q['why']) if i != q['ans']]

equilibrer(Q, graine=29)

# ------------------------------------------------------------- vérifications
vus = set()
for q in Q:
    i = q['id']
    assert i not in vus, 'identifiant en double : %s' % i
    vus.add(i)
    assert q['ch'] == 29, i
    assert q['niv'] in NIVEAUX, (i, q['niv'])
    assert q['type'] in TYPES, (i, q['type'])
    assert q['sp'] in BORNES, (i, q['sp'])
    a, b = BORNES[q['sp']]
    assert a <= q['b'] < b, (i, q['b'], a, b)
    assert 0 <= q['b'] < len(BLOCS), (i, q['b'])
    assert len(q['q']) >= 20, i
    assert len(q.get('exp', '')) >= 80, (i, len(q.get('exp', '')))
    if q['type'] == 'qcm':
        assert len(q['opts']) == 4, i
        assert isinstance(q['ans'], int) and 0 <= q['ans'] < 4, i
        assert len(q['why']) == 3, i
        assert len(set(q['opts'])) == 4, i
    elif q['type'] == 'qcmm':
        assert 4 <= len(q['opts']) <= 6, i
        assert isinstance(q['ans'], list) and len(q['ans']) >= 2, i
        assert all(0 <= k < len(q['opts']) for k in q['ans']), i
        assert len(q['why']) == len(q['opts']), i
    elif q['type'] == 'vf':
        assert isinstance(q['ans'], bool), i
    elif q['type'] in ('assoc', 'ordre'):
        assert isinstance(q['ans'], list) and len(q['ans']) >= 2, i
        if q['type'] == 'assoc':
            assert all(len(p) == 2 for p in q['ans']), i
    elif q['type'] == 'courte':
        assert set(q['ans']) == {'modele', 'cles'}, i
        assert len(q['ans']['modele']) >= 300, (i, len(q['ans']['modele']))
        assert len(q['ans']['cles']) >= 3, i
        for c in q['ans']['cles']:
            assert c['f'] and c['l'], i

# énoncés distincts, pour qu'une même série ne répète pas une question
txt = [q['q'] for q in Q]
assert len(set(txt)) == len(txt), 'énoncés en double'

# ------------------------------------------------------------------- rapport
par_sp = collections.Counter(q['sp'] for q in Q)
par_t = collections.Counter(q['type'] for q in Q)
par_n = collections.Counter(q['niv'] for q in Q)
pos = collections.Counter(q['ans'] for q in Q if q['type'] == 'qcm')
nq = sum(pos.values())
vf = collections.Counter(q['ans'] for q in Q if q['type'] == 'vf')

json.dump({'29': Q}, io.open('quiz_29.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

print('chapitre 29 : %d questions · %d sous-parties couvertes sur %d'
      % (len(Q), len([c for c in par_sp if par_sp[c]]), len(SP['29'])))
print('   types   : ' + ' · '.join('%s %d' % kv for kv in sorted(par_t.items())))
print('   niveaux : ' + ' · '.join('%s %d' % kv for kv in sorted(par_n.items())))
print('   bonne réponse : ' + ' · '.join(
    '%s %d (%.0f %%)' % ('ABCD'[i], pos[i], pos[i] / nq * 100) for i in range(4)))
print('   vrai/faux : vrai %d · faux %d' % (vf[True], vf[False]))
print('   par sous-partie : ' + ' · '.join(
    '%s %d' % (s['cle'], par_sp[s['cle']]) for s in SP['29']))
