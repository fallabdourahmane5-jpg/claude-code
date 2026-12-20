# -*- coding: utf-8 -*-
"""Frise : ajout des repères du chapitre 9 de deuxième année (clé 29).

Le tableau `var ITEMS = [...]` de la section est relu, complété puis réécrit.
Les repères déjà présents reçoivent le chapitre 29 ; les nouveaux sont ajoutés
avec les familles et les types déjà employés, puis l'ensemble est retrié.
"""

import io
import json
import re
import sys

import don29_frise

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v238.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238_frise.html'

s = io.open(SRC, encoding='utf-8').read()

m = re.search(r'var ITEMS = (\[.*?\]);', s, re.S)
assert m, 'tableau ITEMS de la frise introuvable'
ITEMS = json.loads(m.group(1))
par_id = {x['id']: x for x in ITEMS}
FAMILLES = {x['fam'] for x in ITEMS}
TYPES = {x['type'] for x in ITEMS}
CLES = set(ITEMS[0])
avant = len(ITEMS)
maj = 0

for idn, titre in don29_frise.MAJ.items():
    x = par_id.get(idn)
    assert x is not None, 'repère de frise absent : ' + idn
    assert x['titre'] == titre, (idn, x['titre'], titre)
    ch = [int(c) for c in (x.get('ch') or [])]
    if 29 not in ch:
        ch.append(29)
        x['ch'] = sorted(ch)
        maj += 1

for x in don29_frise.NOUVEAUX:
    assert x['id'] not in par_id, x['id']
    assert x['fam'] in FAMILLES, (x['id'], x['fam'])
    assert x['type'] in TYPES, (x['id'], x['type'])
    assert x['ch'] == [29], (x['id'], x['ch'])
    assert x['titre'] and x['resume'] and x['portee'], x['id']
    manquantes = CLES - set(x)
    # les champs propres aux auteurs ne concernent pas les autres types
    assert manquantes <= {'fin', 'vivant', 'oeuvres'}, (x['id'], manquantes)
    ITEMS.append(x)
    par_id[x['id']] = x

ITEMS.sort(key=lambda x: (x['an'], x['type'], x['titre']))
s = s[:m.start(1)] + json.dumps(ITEMS, ensure_ascii=False,
                               separators=(',', ':')) + s[m.end(1):]
io.open(DST, 'w', encoding='utf-8').write(s)

n29 = sum(1 for x in ITEMS if 29 in [int(c) for c in (x.get('ch') or [])])
print('frise : %d repères -> %d (%d rattachés au chapitre 9, %d nouveaux)'
      % (avant, len(ITEMS), maj, len(don29_frise.NOUVEAUX)))
print('  repères liés au chapitre 9 : %d' % n29)
print('%s -> %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
