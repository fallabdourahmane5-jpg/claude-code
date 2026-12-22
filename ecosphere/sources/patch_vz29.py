# -*- coding: utf-8 -*-
"""Remplace dans l'application les sept visualisations récentes par leur
version enrichie du chapitre 9 de 2ᵉ année.

Les vingt thèmes antérieurs ne sont pas touchés. Les catégories, la recherche
de la section et les compteurs sont calculés par le moteur à partir de la
charge : ils se mettent à jour d'eux-mêmes.
"""

import io
import json
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v238.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238_vz.html'
NEUF = sys.argv[3] if len(sys.argv) > 3 else 'vz_neuf29.json'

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

N = {x['cle']: x for x in json.load(io.open(NEUF, encoding='utf-8'))}
par_cle = {x['cle']: n for n, x in enumerate(VZ)}
for cle in N:
    assert cle in par_cle, 'visualisation absente de l’application : ' + cle

# même forme que les thèmes existants, champ par champ
temoin = VZ[0]
CHAMPS = set(temoin.keys())
CHN = set(temoin['noeuds'][0].keys())
for x in N.values():
    assert set(x.keys()) == CHAMPS, (x['cle'], set(x.keys()) ^ CHAMPS)
    for n in x['noeuds']:
        assert set(n.keys()) == CHN, (x['cle'], n['id'], set(n.keys()) ^ CHN)

avant = {}
for cle, x in N.items():
    p = par_cle[cle]
    avant[cle] = (len(VZ[p]['noeuds']), len(VZ[p]['liens']), len(VZ[p]['lecture']))
    VZ[p] = x

neuf = 'var VZ = ' + json.dumps(VZ, ensure_ascii=False, separators=(',', ':')) + ';'
for interdit in ('</script>', '<script'):
    assert interdit not in neuf, 'la charge contient une balise de script'
s = s[:j] + neuf + s[k:]
io.open(DST, 'w', encoding='utf-8').write(s)

print('thèmes remplacés : %d' % len(N))
for cle, x in N.items():
    a = avant[cle]
    print('   %-26s nœuds %2d → %2d · liens %2d → %2d · clés de lecture %d → %d'
          % (cle, a[0], len(x['noeuds']), a[1], len(x['liens']), a[2], len(x['lecture'])))

fam = {}
for v in VZ:
    f = v.get('fam') or ''
    fam[f] = fam.get(f, 0) + 1
chs = set()
for v in VZ:
    for c in (v.get('chapitres') or []):
        chs.add(str(c['k']))
print('total : %d thèmes · %d nœuds · %d liens expliqués · %d chapitres reliés'
      % (len(VZ), sum(len(v['noeuds']) for v in VZ),
         sum(len(v['liens']) for v in VZ), len(chs)))
print('familles : ' + ' · '.join('%s %d' % kv for kv in sorted(fam.items())))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
