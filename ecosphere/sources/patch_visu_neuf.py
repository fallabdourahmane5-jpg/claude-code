# -*- coding: utf-8 -*-
"""Ajoute les nouvelles « Visualisations stratégiques » à l'application.

Les thèmes déjà présents ne sont pas modifiés : la charge VZ est relue, les
nouvelles visualisations lui sont ajoutées, et la charge est réécrite au même
endroit. Les catégories, la recherche de la section et les compteurs sont
calculés par le moteur à partir de cette charge : ils se mettent donc à jour
d'eux-mêmes.
"""

import io
import json
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v232.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v233.html'
NEUF = sys.argv[3] if len(sys.argv) > 3 else 'vz_neuf.json'

s = io.open(SRC, encoding='utf-8').read()

i = s.find('id="v215-visu-engine"')
assert i > 0, 'bloc des visualisations introuvable'
j = s.find('var VZ = ', i)
assert j > 0, 'charge VZ introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var VZ = '):].rstrip()
assert brut.endswith(';')
VZ = json.loads(brut[:-1])
assert json.dumps(VZ, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la charge ne se réécrit pas à l’identique'
print('visualisations lues : %d' % len(VZ))

N = json.load(io.open(NEUF, encoding='utf-8'))
cles = {v['cle'] for v in VZ}
for x in N:
    assert x['cle'] not in cles, 'clé déjà présente : ' + x['cle']
    cles.add(x['cle'])

# même forme que les thèmes existants : on le vérifie champ par champ plutôt
# que de s'en remettre au rendu
CHAMPS = set(VZ[0].keys())
CHN = set(VZ[0]['noeuds'][0].keys())
for x in N:
    assert set(x.keys()) == CHAMPS, (x['cle'], set(x.keys()) ^ CHAMPS)
    for n in x['noeuds']:
        assert set(n.keys()) == CHN, (x['cle'], n['id'], set(n.keys()) ^ CHN)

VZ = VZ + N
neuf = 'var VZ = ' + json.dumps(VZ, ensure_ascii=False, separators=(',', ':')) + ';'
s = s[:j] + neuf + s[k:]
io.open(DST, 'w', encoding='utf-8').write(s)

fam = {}
for v in VZ:
    f = v.get('fam') or ''
    fam[f] = fam.get(f, 0) + 1
chs = set()
for v in VZ:
    for c in (v.get('chapitres') or []):
        chs.add(str(c['k']))

print('visualisations ajoutées : %d' % len(N))
for x in N:
    print('   %-26s %-9s %s' % (x['cle'], x['type'], x['titre'][:52]))
print('total : %d thèmes · %d éléments · %d liens expliqués · %d chapitres reliés'
      % (len(VZ), sum(len(v['noeuds']) for v in VZ),
         sum(len(v['liens']) for v in VZ), len(chs)))
print('catégories :')
for f, n in fam.items():
    print('   %-42s %d' % (f, n))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576))
